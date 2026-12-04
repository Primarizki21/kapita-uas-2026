#!/usr/bin/env python3
"""EXP-001: LLM framework for collaborative debugging task generation.

Three modes:
  --prepare-only  verify data and compute execution metrics, no network, no API key
  --audit-only    recompute the lexical leakage audit from recorded generations
  (default)       run the three prompt modules plus the LLM judge

The chain follows SocioMathLLM (ref01): five candidates, a step-by-step
personalization pass, and four separate socialization prompts (p. 5-6). The
judge is instructed with explicit criteria and anchors, repeated three times,
as the paper repeats each prompt three times for consistency (p. 6-7). Program
validity is measured by the execution gate, not by the judge, because LLM
judges frequently misjudge code correctness (2025-crupi-llm-judge-code, p. 1).
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import random
import re
import subprocess
import tarfile
import tempfile
import threading
import time
import urllib.error
import urllib.request
import uuid
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean, pstdev

import yaml
from importlib.metadata import PackageNotFoundError, version
from time import monotonic

from experiment_trace import ConfigChangedError, RunLog, capture_terminal, sha256_text

ROOT = Path(__file__).resolve().parents[1]


def load_dotenv() -> None:
    """Load ROOT/.env into os.environ without overriding existing values."""
    path = ROOT / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def gcc_version(cfg: dict) -> str | None:
    try:
        cp = subprocess.run(
            [cfg["evaluation"]["gcc"], "--version"],
            capture_output=True, text=True, timeout=5, check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return cp.stdout.splitlines()[0] if cp.stdout.strip() else None


def package_version(name: str) -> str | None:
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def load_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def dataset_root(cfg: dict) -> Path:
    archive = ROOT / cfg["data"]["archive"]
    assert archive.is_file(), f"missing archive: {archive}"
    assert sha256(archive) == cfg["data"]["sha256"], "archive SHA-256 mismatch"
    target = ROOT / "data" / "raw" / f"ITSP-{cfg['data']['commit']}"
    if not target.is_dir():
        with tarfile.open(archive) as tf:
            tf.extractall(target, filter="data")
    roots = list(target.glob("*/dataset"))
    assert len(roots) == 1, f"expected one dataset dir, got {roots}"
    return roots[0]


def statement_from_main(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    head = text.split("#include", 1)[0]
    lines = []
    for line in head.splitlines():
        line = line.strip().lstrip("*").strip()
        if line in ("/**", "/*", "*/", ""):
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def load_items(cfg: dict) -> list[dict]:
    data = dataset_root(cfg)
    items: list[dict] = []
    for main in sorted(data.glob("Lab-*/*/Main.c")):
        lab, prob_id = main.parent.parent.name, main.parent.name
        tests = []
        for inp in sorted(
            (data / "test").glob(f"in.{prob_id}.*.txt"),
            key=lambda p: int(p.name.split(".")[-2]),
        ):
            idx = inp.name.split(".")[-2]
            out = data / "test" / f"out.{prob_id}.{idx}.txt"
            if out.is_file():
                tests.append((inp.read_text(encoding="utf-8", errors="replace"),
                              out.read_text(encoding="utf-8", errors="replace")))
        for buggy in sorted(main.parent.glob("*_buggy.c")):
            student = buggy.name.removesuffix("_buggy.c")
            correct = main.parent / f"{student}_correct.c"
            if not correct.is_file() or not tests:
                continue
            items.append({
                "item_id": f"{lab}-{prob_id}-{student}",
                "lab": lab,
                "difficulty_proxy": int(lab.split("-")[-1]),
                "statement": statement_from_main(main),
                "buggy_code": buggy.read_text(encoding="utf-8", errors="replace"),
                "correct_code": correct.read_text(encoding="utf-8", errors="replace"),
                "tests": tests,
            })
    return items


def normalized(out: str) -> list[str]:
    return [line.rstrip() for line in out.replace("\r\n", "\n").strip().splitlines() if line.strip()]


def compile_and_run(
    code: str, tests: list, work: Path, cfg: dict,
    trace: RunLog, variant: str, item_id: str,
) -> dict:
    src = work / "prog.c"
    binary = work / "prog"
    src.write_text(code, encoding="utf-8")
    cp = subprocess.run(
        [cfg["evaluation"]["gcc"], "-std=gnu99", "-O0", "-w", str(src), "-o", str(binary)],
        capture_output=True, timeout=cfg["evaluation"]["compile_timeout_s"],
    )
    if cp.returncode != 0:
        reference = trace.artifact(
            f"{item_id}-{variant}-gcc.stderr", cp.stderr.decode(errors="replace")
        )
        trace.event(
            "compile_failed", variant=variant, error_class="CompileError",
            returncode=cp.returncode, output_ref=reference,
        )
        return {"compiled": False, "passed": 0, "total": len(tests),
                "outcomes": [False] * len(tests)}
    outcomes = []
    for stdin, expected in tests:
        try:
            run = subprocess.run(
                [str(binary)], input=stdin.encode(), capture_output=True,
                timeout=cfg["evaluation"]["run_timeout_s"],
            )
            outcomes.append(
                run.returncode == 0
                and normalized(run.stdout.decode(errors="replace")) == normalized(expected)
            )
        except subprocess.TimeoutExpired:
            trace.event("run_timeout", variant=variant, error_class="TimeoutExpired")
            outcomes.append(False)
    return {"compiled": True, "passed": sum(outcomes), "total": len(tests),
            "outcomes": outcomes}


def transitions(buggy: dict, correct: dict) -> tuple[list[int], list[int]]:
    """Test indices that move fail-to-pass and pass-to-fail (ITSP partial repair)."""
    fail_to_pass = [
        i for i, (before, after) in enumerate(zip(buggy["outcomes"], correct["outcomes"]))
        if not before and after
    ]
    pass_to_fail = [
        i for i, (before, after) in enumerate(zip(buggy["outcomes"], correct["outcomes"]))
        if before and not after
    ]
    return fail_to_pass, pass_to_fail


def execution_metrics(items: list[dict], cfg: dict, trace: RunLog) -> tuple[list[dict], dict]:
    results = []
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        for item in items:
            item_id = item["item_id"]
            with trace.item(item_id):
                buggy = compile_and_run(
                    item["buggy_code"], item["tests"], work, cfg, trace, "buggy", item_id
                )
                correct = compile_and_run(
                    item["correct_code"], item["tests"], work, cfg, trace, "correct", item_id
                )
                fail_to_pass, pass_to_fail = transitions(buggy, correct)
                for variant, result in (("buggy", buggy), ("correct", correct)):
                    trace.event(
                        "item_executed", variant=variant, compiled=result["compiled"],
                        passed=result["passed"], total=result["total"],
                    )
                trace.event(
                    "item_compiled",
                    buggy_compiled=buggy["compiled"], correct_compiled=correct["compiled"],
                    buggy_passed=buggy["passed"], correct_passed=correct["passed"],
                    total=buggy["total"], fail_to_pass_tests=len(fail_to_pass),
                    pass_to_fail_tests=len(pass_to_fail),
                )
            results.append({
                "item_id": item_id, "buggy": buggy, "correct": correct,
                "fail_to_pass_tests": fail_to_pass,
                "pass_to_fail_tests": pass_to_fail,
            })
    n = len(results)
    fail_to_pass = sum(
        1 for r in results
        if r["fail_to_pass_tests"] and not r["pass_to_fail_tests"]
    )
    return results, {
        "n_items": n,
        "buggy_compiled": sum(r["buggy"]["compiled"] for r in results),
        "correct_compiled": sum(r["correct"]["compiled"] for r in results),
        "fail_to_pass_items": fail_to_pass,
        "fail_to_pass_rate": round(fail_to_pass / n, 4) if n else 0.0,
        "regression_items": sum(1 for r in results if r["pass_to_fail_tests"]),
        "items_failing_half_tests": sum(
            1 for r in results if r["buggy"]["passed"] * 2 < r["buggy"]["total"]
        ),
    }


def admitted_items(items: list[dict], cfg: dict, trace: RunLog) -> tuple[list[dict], dict]:
    """Keep only pairs that satisfy ITSP's dataset definition.

    ITSP excludes a buggy submission that fails to compile and defines the
    correct version as the one passing every bundled test
    (2017-yi-itsp-repair, p. 3). Running tests on the correct version here also
    implements the readiness check of 2022-sarsa-exercise-generation, p. 8.

    The decision is cached in experiments/<id>/admission.json because a
    borderline program can time out under load, which would change the pool
    and therefore the sampled items between two runs of the same seed.
    """
    manifest_path = ROOT / "experiments" / cfg["experiment"] / "admission.json"
    key = f"{cfg['data']['sha256']}:{gcc_version(cfg)}"
    if manifest_path.is_file():
        cached = json.loads(manifest_path.read_text(encoding="utf-8"))
        if cached.get("key") == key:
            admitted_ids = set(cached["item_ids"])
            admitted = [item for item in items if item["item_id"] in admitted_ids]
            trace.event(
                "admission_cached", key=key, admitted=len(admitted),
                n_candidates=len(items),
            )
            return admitted, cached["counts"]

    admitted = []
    counts = {
        "n_candidates": len(items),
        "buggy_compile": 0,
        "correct_compile": 0,
        "correct_all_tests": 0,
        "admitted": 0,
    }
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        for item in items:
            item_id = item["item_id"]
            with trace.item(item_id):
                buggy = compile_and_run(
                    item["buggy_code"], [], work, cfg, trace, "buggy", item_id
                )
                correct = compile_and_run(
                    item["correct_code"], item["tests"], work, cfg, trace, "correct", item_id
                )
                counts["buggy_compile"] += buggy["compiled"]
                counts["correct_compile"] += correct["compiled"]
                complete = correct["compiled"] and correct["passed"] == correct["total"]
                counts["correct_all_tests"] += complete
                keep = buggy["compiled"] and complete
                trace.event(
                    "item_admitted", admitted=keep, buggy_compiled=buggy["compiled"],
                    correct_compiled=correct["compiled"],
                    correct_passed=correct["passed"], total=correct["total"],
                )
            if keep:
                admitted.append(item)
    counts["admitted"] = len(admitted)
    manifest_path.write_text(json.dumps({
        "key": key,
        "counts": counts,
        "item_ids": [item["item_id"] for item in admitted],
    }, indent=2) + "\n", encoding="utf-8")
    trace.event("admission_summary", **counts)
    return admitted, counts


def _retry_delay(exc: urllib.error.HTTPError, attempt: int) -> float:
    header = exc.headers.get("Retry-After") if exc.headers else None
    if header:
        try:
            return min(120.0, float(header))
        except ValueError:
            pass
    return min(60.0, 2 ** (attempt + 1)) + random.uniform(0, 0.5)


def call_llm(
    cfg: dict, messages: list[dict], session: str, *, temperature: float | None = None,
    max_tokens: int | None = None,
) -> tuple[str, dict]:
    key = os.environ.get(cfg["model"]["api_key_env"])
    if not key:
        raise SystemExit(
            f"Missing {cfg['model']['api_key_env']}. Set it in your shell before running "
            "the generation mode, or use --prepare-only."
        )
    url = cfg["model"]["base_url"].rstrip("/") + cfg["model"]["chat_path"]
    payload = {
        "model": cfg["model"]["name"],
        "messages": messages,
        "temperature": cfg["model"]["temperature"] if temperature is None else temperature,
        "max_tokens": cfg["model"]["max_tokens"] if max_tokens is None else max_tokens,
    }
    for key_name in ("top_p", "frequency_penalty", "presence_penalty"):
        if key_name in cfg["model"]:
            payload[key_name] = cfg["model"][key_name]
    if cfg["model"].get("thinking"):
        payload["thinking"] = {"type": cfg["model"]["thinking"]}
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), method="POST",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": cfg["model"]["user_agent"],
            cfg["model"]["session_header"]: session,
        },
    )
    retry_errors: list[dict] = []
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=cfg["model"]["timeout_s"]) as resp:
                body = json.loads(resp.read().decode())
                return body["choices"][0]["message"].get("content") or "", {
                    "usage": body.get("usage") or {},
                    "log_id": resp.headers.get("x-opencode-log-id"),
                    "attempts": attempt + 1,
                    "retry_errors": retry_errors,
                    "max_tokens": payload["max_tokens"],
                }
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 5:
                raise
            retry_errors.append({"attempt": attempt + 1, "error": f"HTTP {exc.code}"})
            time.sleep(_retry_delay(exc, attempt))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            if attempt == 5:
                raise
            retry_errors.append({"attempt": attempt + 1, "error": type(exc).__name__})
            time.sleep(min(60.0, 2 ** (attempt + 1)) + random.uniform(0, 0.5))
    raise RuntimeError("unreachable")


def call_llm_traced(
    cfg: dict, messages: list[dict], session: str,
    trace: RunLog, module: str, *, temperature: float | None = None,
    max_tokens: int | None = None,
) -> str:
    prompt = messages[0]["content"]
    prompt_ref = trace.artifact(f"prompt-{module}-{sha256_text(prompt)[:12]}.txt", prompt)
    began = monotonic()
    try:
        response, meta = call_llm(
            cfg, messages, session, temperature=temperature, max_tokens=max_tokens
        )
    except Exception as exc:
        trace.event(
            "item_prompted", module=module, status="failed",
            prompt_sha256=prompt_ref["sha256"], prompt_bytes=prompt_ref["bytes"],
            error_class=type(exc).__name__, latency_s=round(monotonic() - began, 3),
        )
        raise
    response_ref = trace.artifact(
        f"response-{module}-{sha256_text(response)[:12]}.txt", response
    )
    trace.event(
        "item_prompted", module=module, status="ok",
        prompt_sha256=prompt_ref["sha256"], prompt_bytes=prompt_ref["bytes"],
        response_sha256=response_ref["sha256"], response_bytes=response_ref["bytes"],
        latency_s=round(monotonic() - began, 3),
        usage=meta["usage"], log_id=meta.get("log_id"), attempts=meta.get("attempts", 1),
        retry_errors=meta.get("retry_errors") or [],
        max_tokens=meta.get("max_tokens"),
    )
    return response


def role(content: str) -> dict:
    return {"role": "user", "content": content}


SOCIAL_HINTS = {
    "collaboration": (
        "Before editing, each partner names the test output they trust and why.",
        "Point to the first line or variable where the observed value differs from the expected value.",
    ),
    "cooperation": (
        "One partner runs the failing test and reads the output aloud while the other traces the variables, then swap.",
        "Agree who edits first and who checks the next run, and say when the roles rotate.",
    ),
    "negotiation": (
        "When you disagree, each of you writes one line of evidence from the compiler or the trace.",
        "Choose the explanation that fits both observations and state why the other one fails.",
    ),
    "ideas_sharing": (
        "State your hypothesis in one sentence, then quote the exact line or output that supports it.",
        "Ask your partner to restate the hypothesis before either of you changes the code.",
    ),
}

CANDIDATE_RE = re.compile(
    r"CANDIDATE\s+(\d+)\s*:\s*\**\s*(.*?)(?=CANDIDATE\s+\d+\s*:\s*\**\s*|$)",
    re.DOTALL | re.IGNORECASE,
)


def parse_candidates(text: str) -> dict[int, str]:
    return {
        int(number): body.strip().strip("*").strip()
        for number, body in CANDIDATE_RE.findall(text)
    }


def parse_selection(text: str) -> int | None:
    match = re.search(r"SELECTED\s*:\s*\**\s*(\d+)", text, re.IGNORECASE)
    return int(match.group(1)) if match else None


def parse_scores(text: str, dimensions: list[str]) -> dict[str, int]:
    scores = {}
    for dimension in dimensions:
        match = re.search(
            rf"\b{re.escape(dimension)}\b\s*\**\s*[:\-]\s*\**\s*([1-5])",
            text, re.IGNORECASE,
        )
        if match:
            scores[dimension] = int(match.group(1))
    return scores


def pair_profile(item: dict) -> str:
    """Item-bound profile: the paper conditions personalization on a group profile (ref01, p. 5)."""
    return (
        f"Pair profile for this item: lab {item['difficulty_proxy']} "
        f"(the course's weekly difficulty index), {len(item['tests'])} bundled tests, "
        f"{len(item['buggy_code'].splitlines())} lines of buggy C.\n"
        "Student A: more C practice, reads gcc diagnostics without help, low patience for long traces.\n"
        "Student B: less C practice, needs the compiler message quoted before acting, higher persistence."
    )


def tests_brief(item: dict, limit: int = 4) -> str:
    """Observable behaviour only: the failing input and the expected output."""
    return "\n".join(
        f"input {stdin.strip()!r} -> expected {expected.strip()!r}"
        for stdin, expected in item["tests"][:limit]
    )


def judge_prompt(cfg: dict, task: str, profile: str) -> str:
    rows = []
    for name, spec in cfg["judge"]["rubric"].items():
        rows.append(
            f"- {name}: {spec['definition']}\n"
            f"  1 = {spec['low']}\n  3 = {spec['mid']}\n  5 = {spec['high']}"
        )
    return (
        "You are scoring one generated collaborative debugging task for introductory C students.\n"
        f"Pair profile:\n{profile}\n\nTask:\n{task}\n\n"
        "Score each dimension on an integer 1-5 scale using these anchors:\n"
        + "\n".join(rows)
        + "\nReply with one line per dimension in the form 'name: score'.\n"
    )


def judge_task(
    cfg: dict, task: str, profile: str, session: str, trace: RunLog, tag: str
) -> dict:
    dimensions = list(cfg["judge"]["rubric"])
    prompt = judge_prompt(cfg, task, profile)
    raws, samples = [], []
    for index in range(int(cfg["judge"]["samples"])):
        raw = call_llm_traced(
            cfg, [role(prompt)], session, trace, f"{tag}-judge-{index + 1}",
            temperature=cfg["judge"]["temperature"],
        )
        scores = parse_scores(raw, dimensions)
        raws.append(raw)
        samples.append(scores)
        trace.event(
            "judge_parse", tag=tag, sample=index + 1,
            parse_ok=len(scores) == len(dimensions),
            parsed=len(scores), expected=len(dimensions),
        )
    parse_ok = all(len(scores) == len(dimensions) for scores in samples)
    if not parse_ok:
        return {"judge_raw": raws, "judge_scores": {}, "judge_sd": {},
                "judge_parse_ok": False}
    return {
        "judge_raw": raws,
        "judge_scores": {
            dimension: round(mean(s[dimension] for s in samples), 3)
            for dimension in dimensions
        },
        "judge_sd": {
            dimension: round(pstdev(s[dimension] for s in samples), 3)
            for dimension in dimensions
        },
        "judge_parse_ok": True,
    }


def generation_for_item(
    item: dict, cfg: dict, session: str, trace: RunLog, arm: str = "full"
) -> dict:
    statement = item["statement"]
    buggy = item["buggy_code"]
    profile = pair_profile(item)
    context_block = (
        f"Authentic problem statement:\n{statement}\n\n"
        if arm != "no_context"
        else "The original problem statement is withheld; infer the goal from the code and tests.\n\n"
    )

    context_prompt = (
        "You are designing a debugging exercise for introductory C programmers.\n"
        f"{context_block}"
        f"Buggy student code:\n{buggy}\n\n"
        f"Bundled tests (stdin -> expected stdout):\n{tests_brief(item)}\n\n"
        "Produce five distinct candidate exercises. Use exactly five blocks starting "
        "with 'CANDIDATE 1:' through 'CANDIDATE 5:'. Each block has three parts: "
        "(a) one observable symptom, such as a failing input with the expected and actual "
        "output or a compiler message; (b) the pair's goal, which is to make the program "
        "pass the bundled tests; (c) one constraint that leaves the repair open.\n"
        "Do not name the faulty line, function, variable, operator, or root cause. "
        "Do not state, quote, or imply the correction, and do not paste corrected code. "
        "Avoid phrases such as 'the bug is', 'the problem is', and 'change X to Y'.\n"
    )
    candidates, blocks = "", {}
    for attempt in range(2):
        candidates = call_llm_traced(cfg, [role(context_prompt)], session, trace, "candidates")
        blocks = parse_candidates(candidates)
        if len(blocks) == 5:
            break
        trace.event(
            "candidates_parse_failed", attempt=attempt + 1,
            error_class="CandidateParseError", found=len(blocks), expected=5,
        )
    if len(blocks) != 5:
        return {"item_id": item["item_id"], "candidates": candidates, "selection": "",
                "final_task": "", "judge_raw": [], "judge_scores": {}, "judge_sd": {},
                "judge_parse_ok": False, "error": "candidates"}

    if arm == "no_personalization":
        selection, chosen = "candidate 1 (personalization ablated)", blocks.get(1)
    else:
        persona = (
            f"{profile}\n\nReview these five candidates:\n{candidates}\n\n"
            "First reject every candidate that names the faulty line, function, variable, "
            "operator, or root cause, or that states or implies the correction. "
            "Then evaluate the remaining candidates step by step against four criteria: "
            "(1) answerability, (2) structure and clarity, "
            "(3) support for multiple solution strategies, "
            "(4) alignment with the pair profile above. "
            "Reply with 'SELECTED: <number>' and a two-sentence justification. "
            "If every candidate leaks, reply 'SELECTED: none'.\n"
        )
        selection, chosen = "", None
        for attempt in range(2):
            # 2048 truncated 7/554 selection replies before the SELECTED line.
            selection = call_llm_traced(
                cfg, [role(persona)], session, trace, "selection", max_tokens=4096
            )
            number = parse_selection(selection)
            chosen = blocks.get(number) if number else None
            if chosen:
                break
            trace.event(
                "selection_parse_failed", attempt=attempt + 1,
                error_class="SelectionParseError", selected=number,
            )
    if chosen is None:
        return {"item_id": item["item_id"], "candidates": candidates, "selection": selection,
                "final_task": "", "judge_raw": [], "judge_scores": {}, "judge_sd": {},
                "judge_parse_ok": False, "error": "selection"}

    sections = {}
    if arm != "no_socialization":
        profile_block = (
            f"Pair profile:\n{profile}\n\n" if arm != "no_personalization" else ""
        )
        for name, hints in SOCIAL_HINTS.items():
            definition = cfg["judge"]["rubric"][name]["definition"]
            section_prompt = (
                "You are writing one section of a collaborative debugging task for introductory C students.\n"
                f"Selected task:\n{chosen}\n\n{profile_block}"
                f"Competency: {name}.\nDefinition: {definition}\n"
                "Examples of the interaction hint to write:\n"
                + "\n".join(f"- {hint}" for hint in hints)
                + f"\n\nRewrite the task so it elicits {name}. Keep the observable symptom, "
                "the bundled tests, and the constraint. If the selected task names the faulty "
                "line, function, variable, operator, or root cause, remove that diagnosis. "
                "Do not state, quote, or imply the correction, and do not apply it. "
                f"Reply with one section starting '{name.upper()}:' followed by the instruction for the pair."
            )
            section = call_llm_traced(
                cfg, [role(section_prompt)], session, trace, f"social-{name}"
            )
            sections[name] = re.sub(
                rf"^\s*{name.upper()}\s*:\s*", "", section, flags=re.IGNORECASE
            ).strip()

    final_task = chosen if arm == "no_socialization" else (
        chosen + "\n\n" + "\n\n".join(
            f"{name.upper()}: {sections[name]}" for name in SOCIAL_HINTS
        )
    )
    return {
        "item_id": item["item_id"],
        "arm": arm,
        "profile": profile,
        "candidates": candidates,
        "selection": selection,
        "selected_task": chosen,
        "sections": sections,
        "final_task": final_task,
    }


def zero_shot_for_item(
    item: dict, cfg: dict, session: str, trace: RunLog
) -> dict:
    profile = pair_profile(item)
    prompt = (
        "You are designing a collaborative debugging exercise for introductory C programmers.\n"
        f"Pair profile:\n{profile}\n"
        f"Authentic problem statement:\n{item['statement']}\n\n"
        f"Buggy student code:\n{item['buggy_code']}\n\n"
        f"Bundled tests (stdin -> expected stdout):\n{tests_brief(item)}\n\n"
        "Produce one exercise: a short symptom description and the goal of making the program "
        "pass the bundled tests. Do not name the faulty line, function, variable, operator, or "
        "root cause. Do not state, quote, or imply the correction, and do not paste corrected code."
    )
    task = call_llm_traced(cfg, [role(prompt)], session, trace, "zero-shot")
    return {"item_id": item["item_id"], "profile": profile, "final_task": task}


def judge_summary(records: list[dict], dimensions: list[str]) -> dict:
    parsed = [record for record in records if record.get("judge_parse_ok")]
    return {
        "n_items": len(records),
        "judge_parseable": len(parsed),
        "mean_by_dimension": {
            dimension: round(mean(r["judge_scores"][dimension] for r in parsed), 4)
            if parsed else None
            for dimension in dimensions
        },
        "mean_within_item_sd": {
            dimension: round(mean(r["judge_sd"][dimension] for r in parsed), 4)
            if parsed else None
            for dimension in dimensions
        },
    }


LEAK_RE = re.compile(
    r"(?i)(?:the (?:bug|error|fault|problem) (?:is|lies)|the fix is|fix by|"
    r"off[- ]by[- ]one|uninitiali[sz]ed|out[- ]of[- ]bounds|divide by zero|"
    r"assignment instead of comparison|wrong (?:format|condition|loop bound))"
)
SECTION_RE = re.compile(
    r"(?im)^\s*(?:COLLABORATION|COOPERATION|NEGOTIATION|IDEAS_SHARING)\s*:"
)


def added_lines(buggy: str, correct: str) -> list[str]:
    return [
        text
        for line in difflib.ndiff(buggy.splitlines(), correct.splitlines())
        if line.startswith("+ ")
        for text in [line[2:].strip()]
        if len(text) >= 8 and text not in ("{", "}", "};")
    ]


def leakage_signals(task: str, buggy: str, correct: str) -> dict:
    """Lexical signals, not a verdict: a human still decides whether the task leaks.

    Diagnosis terms are searched only before the first social section, because
    the negotiation cue legitimately asks the pair to discuss a root cause.
    """
    task_flat = " ".join(task.split())
    plain_task = "".join(task.split())
    lead = SECTION_RE.split(task, maxsplit=1)[0]
    copied = [line for line in added_lines(buggy, correct)
              if " ".join(line.split()) in task_flat]
    return {
        "copied_fixed_lines": copied,
        "full_correct_program": "".join(correct.split()) in plain_task,
        "diagnosis_terms": sorted({m.group(0).lower() for m in LEAK_RE.finditer(lead)}),
    }


def leakage_summary(records: list[dict], items: list[dict]) -> dict:
    by_id = {item["item_id"]: item for item in items}
    audited = []
    for record in records:
        item = by_id[record["item_id"]]
        audited.append({
            "item_id": record["item_id"],
            **leakage_signals(record.get("final_task", ""),
                              item["buggy_code"], item["correct_code"]),
        })
    return {
        "counts": {
            "n_tasks": len(audited),
            "copied_fixed_line": sum(bool(row["copied_fixed_lines"]) for row in audited),
            "full_correct_program": sum(row["full_correct_program"] for row in audited),
            "diagnosis_term": sum(bool(row["diagnosis_terms"]) for row in audited),
            "any_signal": sum(
                bool(row["copied_fixed_lines"] or row["full_correct_program"]
                     or row["diagnosis_terms"])
                for row in audited
            ),
        },
        "items": audited,
    }


def audit_only(cfg: dict) -> dict:
    """Recompute the lexical audit from recorded generations, without network calls."""
    exp_dir = ROOT / "experiments" / cfg["experiment"]
    derived = ROOT / "data" / "processed" / cfg["experiment"]

    def read(name: str) -> list[dict]:
        return [json.loads(line) for line in
                (derived / name).read_text(encoding="utf-8").splitlines() if line.strip()]

    items = read("items.jsonl")
    metrics_path = exp_dir / "metrics.json"
    metrics = json.loads(metrics_path.read_text(encoding="utf-8")) \
        if metrics_path.is_file() else {}
    leakage = {
        "run_id": metrics.get("run_id"),
        "chain": leakage_summary(read("generations.jsonl"), items),
        "zero_shot": leakage_summary(read("zero_shot.jsonl"), items),
    }
    (exp_dir / "leakage.json").write_text(
        json.dumps(leakage, indent=2) + "\n", encoding="utf-8"
    )
    if metrics.get("generation"):
        metrics["generation"]["leakage"] = {
            arm: leakage[arm]["counts"] for arm in ("chain", "zero_shot")
        }
        metrics_path.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    return leakage


def read_jsonl(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def merge_records(path: Path) -> list[dict]:
    latest = {record["item_id"]: record for record in read_jsonl(path)}
    merged = [latest[item_id] for item_id in sorted(latest)]
    path.write_text(
        "\n".join(json.dumps(record, ensure_ascii=False) for record in merged) + "\n",
        encoding="utf-8",
    )
    return merged


def judged(record: dict | None) -> bool:
    return bool(record and record.get("judge_parse_ok"))


def usage_summary(events_path: Path) -> dict:
    keys = ("calls", "prompt_tokens", "completion_tokens", "reasoning_tokens",
            "cached_tokens", "list_cost", "allowance", "retries")
    totals = dict.fromkeys(keys, 0)
    by_module: dict[str, dict] = {}
    for event in read_jsonl(events_path):
        if event.get("event") != "item_prompted" or event.get("status") != "ok":
            continue
        usage = event.get("usage") or {}
        opencode = usage.get("opencode") or {}
        row = {
            "calls": 1,
            "prompt_tokens": int(usage.get("prompt_tokens") or 0),
            "completion_tokens": int(usage.get("completion_tokens") or 0),
            "reasoning_tokens": int(
                (usage.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
            ),
            "cached_tokens": int(
                (usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0
            ),
            "list_cost": float(opencode.get("list_cost") or 0.0),
            "allowance": float(opencode.get("allowance") or 0.0),
            "retries": max(0, int(event.get("attempts") or 1) - 1),
        }
        for target in (totals, by_module.setdefault(event.get("module", "?"),
                                                   dict.fromkeys(keys, 0))):
            for key, value in row.items():
                if isinstance(value, float):
                    target[key] = round(target[key] + value, 9)
                else:
                    target[key] += value
    return {"totals": totals, "by_module": by_module}


def plan_usage(cfg: dict) -> dict:
    key = os.environ.get(cfg["model"]["api_key_env"])
    if not key:
        return {"error": "missing key"}
    req = urllib.request.Request(
        cfg["model"]["base_url"].rstrip("/") + "/v1/usage",
        headers={"Authorization": f"Bearer {key}",
                 "User-Agent": cfg["model"]["user_agent"]},
    )
    try:
        with urllib.request.urlopen(req, timeout=cfg["model"]["timeout_s"]) as resp:
            return json.loads(resp.read().decode()).get("usage", {})
    except Exception as exc:
        return {"error": type(exc).__name__}


def judge_by_lab(records: list[dict], items: list[dict], dimensions: list[str]) -> dict:
    labs = {item["item_id"]: item["lab"] for item in items}
    groups: dict[str, list[dict]] = defaultdict(list)
    for record in records:
        if record.get("judge_parse_ok"):
            groups[labs[record["item_id"]]].append(record)
    return {
        lab: {
            "n_items": len(rows),
            "mean_by_dimension": {
                dimension: round(mean(row["judge_scores"][dimension] for row in rows), 4)
                for dimension in dimensions
            },
        }
        for lab, rows in sorted(groups.items())
    }


def run(cfg: dict, args: argparse.Namespace, trace: RunLog, config_sha: str) -> None:
    mode = "prepare" if args.prepare_only else "full"
    workers = max(1, int(getattr(args, "workers", None)
                         or cfg.get("run", {}).get("workers", 1)))
    exp_dir = ROOT / "experiments" / cfg["experiment"]
    trace.start(mode=mode, config_sha256=config_sha, data_sha256=cfg["data"]["sha256"])

    with trace.stage("verify_data"):
        all_items = load_items(cfg)
    with trace.stage("admission"):
        admitted, admission = admitted_items(all_items, cfg, trace)
    with trace.stage("sampling"):
        rng = random.Random(cfg["seed"])
        items = rng.sample(admitted, min(cfg["data"]["n_items"], len(admitted)))
        items.sort(key=lambda x: x["item_id"])
    with trace.stage("compile"):
        exec_results, execution = execution_metrics(items, cfg, trace)

    derived = ROOT / "data" / "processed" / cfg["experiment"]
    derived.mkdir(parents=True, exist_ok=True)
    (derived / "items.jsonl").write_text(
        "\n".join(json.dumps(i, ensure_ascii=False) for i in items) + "\n", encoding="utf-8"
    )

    generation = None
    usage = None
    if not args.prepare_only:
        dimensions = list(cfg["judge"]["rubric"])
        session = str(uuid.uuid5(uuid.NAMESPACE_URL, cfg["experiment"] + cfg["data"]["commit"]))
        gen_path = derived / "generations.jsonl"
        zero_path = derived / "zero_shot.jsonl"
        chain_done = {record["item_id"]: record for record in read_jsonl(gen_path)}
        zero_done = {record["item_id"]: record for record in read_jsonl(zero_path)}
        pending = [
            item for item in items
            if not judged(chain_done.get(item["item_id"]))
            or not judged(zero_done.get(item["item_id"]))
        ]
        trace.event("resume", selected=len(items), pending=len(pending),
                    completed=len(items) - len(pending))
        write_lock = threading.Lock()
        plan_start = plan_usage(cfg)

        def process(item: dict) -> tuple[dict, dict]:
            with trace.item(item["item_id"]), trace.stage("generation"):
                try:
                    record = generation_for_item(item, cfg, session, trace)
                except Exception as exc:
                    trace.event("generation_failed", stage="proposed",
                                error_class=type(exc).__name__)
                    record = {"item_id": item["item_id"], "final_task": "",
                              "profile": pair_profile(item)}
                try:
                    zero = zero_shot_for_item(item, cfg, session, trace)
                except Exception as exc:
                    trace.event("generation_failed", stage="zero_shot",
                                error_class=type(exc).__name__)
                    zero = {"item_id": item["item_id"], "final_task": "",
                            "profile": pair_profile(item)}
                for row, tag in ((record, "proposed"), (zero, "zero-shot")):
                    if not row["final_task"]:
                        row.update({"judge_raw": [], "judge_scores": {}, "judge_sd": {},
                                    "judge_parse_ok": False})
                        continue
                    with trace.stage("judge"):
                        try:
                            row.update(judge_task(
                                cfg, row["final_task"], row["profile"], session, trace, tag
                            ))
                        except Exception as exc:
                            trace.event("judge_failed", tag=tag,
                                        error_class=type(exc).__name__)
                            row.update({"judge_raw": [], "judge_scores": {}, "judge_sd": {},
                                        "judge_parse_ok": False})
            return record, zero

        def checkpoint(record: dict, zero: dict) -> None:
            with write_lock:
                for path, row in ((gen_path, record), (zero_path, zero)):
                    with path.open("a", encoding="utf-8") as fh:
                        fh.write(json.dumps(row, ensure_ascii=False) + "\n")

        def report(done: int) -> None:
            if done % 25 == 0 or done == len(pending):
                print(f"[generation] {done}/{len(pending)} items", flush=True)

        done = 0
        if workers == 1:
            for item in pending:
                checkpoint(*process(item))
                done += 1
                report(done)
        else:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futures = {pool.submit(process, item): item for item in pending}
                for future in as_completed(futures):
                    item = futures[future]
                    try:
                        record, zero = future.result()
                    except Exception as exc:
                        trace.event("item_failed", error_class=type(exc).__name__)
                        record = {"item_id": item["item_id"], "final_task": "",
                                  "profile": pair_profile(item)}
                        zero = {"item_id": item["item_id"], "final_task": "",
                                "profile": pair_profile(item)}
                    checkpoint(record, zero)
                    done += 1
                    report(done)

        records = merge_records(gen_path)
        zero_shot_records = merge_records(zero_path)
        chain_summary = judge_summary(records, dimensions)
        chain_summary["by_lab"] = judge_by_lab(records, items, dimensions)
        zero_summary = judge_summary(zero_shot_records, dimensions)
        zero_summary["by_lab"] = judge_by_lab(zero_shot_records, items, dimensions)
        generation = {
            **chain_summary,
            "samples_per_item": int(cfg["judge"]["samples"]),
            "zero_shot": {
                **zero_summary,
                "samples_per_item": int(cfg["judge"]["samples"]),
            },
        }
        leakage = {
            "run_id": trace.run_id,
            "chain": leakage_summary(records, items),
            "zero_shot": leakage_summary(zero_shot_records, items),
        }
        (exp_dir / "leakage.json").write_text(
            json.dumps(leakage, indent=2) + "\n", encoding="utf-8"
        )
        generation["leakage"] = {
            arm: arm_data["counts"] for arm, arm_data in leakage.items()
            if arm != "run_id"
        }
        usage = usage_summary(exp_dir / "events.jsonl")
        usage.update({
            "experiment": cfg["experiment"],
            "run_id": trace.run_id,
            "model": cfg["model"]["name"],
            "plan": {"start": plan_start, "end": plan_usage(cfg)},
        })
        (exp_dir / "usage-summary.json").write_text(
            json.dumps(usage, indent=2) + "\n", encoding="utf-8"
        )

    metrics = {
        "experiment": cfg["experiment"],
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "config_sha256": config_sha,
        "seed": cfg["seed"],
        "run_id": trace.run_id,
        "attempt": trace.attempt,
        "events_path": str((exp_dir / "events.jsonl").relative_to(ROOT)),
        "data": {
            "name": cfg["data"]["name"],
            "commit": cfg["data"]["commit"],
            "archive_sha256": cfg["data"]["sha256"],
            "n_items_available": len(all_items),
            "n_items_admitted": len(admitted),
            "n_items_selected": len(items),
            "admission": admission,
        },
        "model": None if args.prepare_only else {
            "name": cfg["model"]["name"],
            "base_url": cfg["model"]["base_url"],
            "temperature": cfg["model"]["temperature"],
        },
        "execution": execution,
        "generation": generation,
        "usage": usage["totals"] if usage else None,
        "execution_per_item": exec_results,
    }
    (exp_dir / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    (exp_dir / "data-manifest.json").write_text(json.dumps({
        "source": cfg["data"]["url"],
        "commit": cfg["data"]["commit"],
        "sha256": cfg["data"]["sha256"],
        "license": cfg["data"]["license"],
        "download_date": "2026-11-23",
        "local_archive": cfg["data"]["archive"],
        "n_items_available": len(all_items),
        "n_items_admitted": len(admitted),
    }, indent=2) + "\n", encoding="utf-8")
    trace.write_provenance(
        data_sha256=cfg["data"]["sha256"],
        gcc=gcc_version(cfg),
        pyyaml=package_version("PyYAML"),
        model=None if args.prepare_only else cfg["model"]["name"],
        gateway=None if args.prepare_only else cfg["model"]["base_url"],
        n_items=len(items),
        n_items_admitted=len(admitted),
        judge_samples=None if args.prepare_only else cfg["judge"]["samples"],
        workers=workers,
    )
    with (ROOT / "experiments/LEDGER.md").open("a", encoding="utf-8") as fh:
        fh.write(
            f"| {datetime.now(timezone.utc).date()} | {cfg['experiment']} | "
            f"structured prompts elicit collaborative debugging | seed={cfg['seed']}, "
            f"n={len(items)}, admitted={len(admitted)}, mode={mode}, "
            f"workers={workers}, run_id={trace.run_id} | "
            f"fail_to_pass={execution['fail_to_pass_rate']} | "
            f"{'data verified only' if args.prepare_only else 'generation recorded'} |\n"
        )
    trace.finish(mode=mode, n_items=len(items), fail_to_pass_rate=execution["fail_to_pass_rate"])
    print(json.dumps({
        "mode": mode,
        "run_id": trace.run_id,
        "attempt": trace.attempt,
        "n_items": len(items),
        "execution": execution,
        "generation": generation,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(ROOT / "experiments/EXP-001/config.yaml"))
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--audit-only", action="store_true")
    parser.add_argument("--workers", type=int, default=None)
    args = parser.parse_args()
    load_dotenv()

    cfg = load_config(Path(args.config))
    if args.audit_only:
        print(json.dumps(audit_only(cfg), indent=2))
        return
    config_sha = sha256(Path(args.config))
    try:
        trace = RunLog(
            cfg["experiment"],
            run_dir=ROOT / "experiments" / cfg["experiment"],
            local_dir=ROOT / "experiments" / "outputs" / cfg["experiment"],
            config=cfg,
            repo=ROOT,
            config_sha256=config_sha,
        )
    except ConfigChangedError as exc:
        print(f"refusing to run: {exc}")
        raise SystemExit(2) from None

    with trace, capture_terminal(trace):
        run(cfg, args, trace, config_sha)


if __name__ == "__main__":
    main()
