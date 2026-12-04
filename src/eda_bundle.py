#!/usr/bin/env python3
"""Build the compact EDA bundle for one experiment.

The pipeline keeps full prompts, responses, student code, and tests outside git.
The notebook only needs a small publishable slice, so this script writes:

- items.csv: item metadata, code lengths, execution counts.
- judge.csv: per-item judge scores for every arm.
- exemplars.jsonl: one median-length task per arm.
- manifest.json: row counts, columns, and source hashes.

Run after a full experiment:
    uv run python src/eda_bundle.py --experiment EXP-002
"""
from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]

DIMENSIONS = [
    "authenticity",
    "clarity",
    "profile_fit",
    "no_leakage",
    "collaboration",
    "cooperation",
    "negotiation",
    "ideas_sharing",
]

ARM_FILES = [
    ("full", "generations.jsonl"),
    ("zero_shot", "zero_shot.jsonl"),
    ("no_context", "ablation-no_context.jsonl"),
    ("no_personalization", "ablation-no_personalization.jsonl"),
    ("no_socialization", "ablation-no_socialization.jsonl"),
]

ITEM_FIELDS = [
    "item_id",
    "lab",
    "difficulty_proxy",
    "n_tests",
    "statement_chars",
    "buggy_chars",
    "buggy_lines",
    "correct_chars",
    "correct_lines",
    "changed_lines",
    "buggy_passed",
    "buggy_total",
    "correct_passed",
    "correct_total",
    "fail_to_pass",
    "pass_to_fail",
]

JUDGE_FIELDS = (
    ["item_id", "arm", "judge_parse_ok"]
    + DIMENSIONS
    + [f"{dimension}_sd" for dimension in DIMENSIONS]
    + ["final_task_chars"]
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def changed_lines(buggy: str, correct: str) -> int:
    diff = difflib.unified_diff(buggy.splitlines(), correct.splitlines(), lineterm="")
    return sum(
        1 for line in diff if line[:1] in "+-" and not line.startswith(("+++", "---"))
    )


def write_csv(path: Path, fields: list[str], rows: Iterable[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def item_rows(
    items: list[dict[str, Any]], metrics: dict[str, Any]
) -> list[dict[str, Any]]:
    execution = {row["item_id"]: row for row in metrics["execution_per_item"]}
    rows = []
    for item in items:
        result = execution.get(item["item_id"], {})
        buggy = result.get("buggy", {})
        correct = result.get("correct", {})
        rows.append(
            {
                "item_id": item["item_id"],
                "lab": item["lab"],
                "difficulty_proxy": item["difficulty_proxy"],
                "n_tests": len(item["tests"]),
                "statement_chars": len(item["statement"]),
                "buggy_chars": len(item["buggy_code"]),
                "buggy_lines": len(item["buggy_code"].splitlines()),
                "correct_chars": len(item["correct_code"]),
                "correct_lines": len(item["correct_code"].splitlines()),
                "changed_lines": changed_lines(item["buggy_code"], item["correct_code"]),
                "buggy_passed": buggy.get("passed"),
                "buggy_total": buggy.get("total"),
                "correct_passed": correct.get("passed"),
                "correct_total": correct.get("total"),
                "fail_to_pass": len(result.get("fail_to_pass_tests", [])),
                "pass_to_fail": len(result.get("pass_to_fail_tests", [])),
            }
        )
    return rows


def judge_rows(processed: Path) -> list[dict[str, Any]]:
    rows = []
    for arm, filename in ARM_FILES:
        path = processed / filename
        if not path.is_file():
            raise FileNotFoundError(path)
        for record in read_jsonl(path):
            scores = record.get("judge_scores") or {}
            spread = record.get("judge_sd") or {}
            row = {
                "item_id": record["item_id"],
                "arm": arm,
                "judge_parse_ok": bool(record.get("judge_parse_ok")),
                "final_task_chars": len(record.get("final_task") or ""),
            }
            for dimension in DIMENSIONS:
                row[dimension] = scores.get(dimension)
                row[f"{dimension}_sd"] = spread.get(dimension)
            rows.append(row)
    return sorted(rows, key=lambda row: (row["arm"], row["item_id"]))


def exemplar_rows(processed: Path) -> list[dict[str, Any]]:
    rows = []
    for arm, filename in ARM_FILES:
        records = [
            record
            for record in read_jsonl(processed / filename)
            if record.get("judge_parse_ok") and record.get("final_task")
        ]
        if not records:
            raise ValueError(f"no parseable task for {arm}")
        records.sort(key=lambda record: len(record["final_task"]))
        record = records[len(records) // 2]
        rows.append(
            {
                "arm": arm,
                "item_id": record["item_id"],
                "final_task": record["final_task"],
            }
        )
    return rows


def build_bundle(experiment: Path, processed: Path, out: Path) -> dict[str, Any]:
    metrics = json.loads((experiment / "metrics.json").read_text(encoding="utf-8"))
    items = read_jsonl(processed / "items.jsonl")

    out.mkdir(parents=True, exist_ok=True)
    items_table = item_rows(items, metrics)
    judge_table = judge_rows(processed)
    exemplars = exemplar_rows(processed)

    write_csv(out / "items.csv", ITEM_FIELDS, items_table)
    write_csv(out / "judge.csv", JUDGE_FIELDS, judge_table)
    (out / "exemplars.jsonl").write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in exemplars) + "\n",
        encoding="utf-8",
    )

    sources = [
        processed / "items.jsonl",
        *(processed / filename for _, filename in ARM_FILES),
        experiment / "metrics.json",
        experiment / "ablations.json",
        experiment / "leakage.json",
        experiment / "usage-summary.json",
    ]
    manifest = {
        "experiment": experiment.name,
        "source_run_id": metrics["run_id"],
        "config_sha256": metrics["config_sha256"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "n_items": len(items),
        "rows": {
            "items": len(items_table),
            "judge": len(judge_table),
            "exemplars": len(exemplars),
        },
        "columns": {"items": ITEM_FIELDS, "judge": JUDGE_FIELDS},
        "sources": {
            str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path): {
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            }
            for path in sources
        },
    }
    (out / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment", default="EXP-002")
    parser.add_argument("--processed", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    experiment = ROOT / "experiments" / args.experiment
    processed = args.processed or ROOT / "data" / "processed" / args.experiment
    out = args.out or experiment / "eda"
    manifest = build_bundle(experiment, processed, out)
    print(json.dumps({"out": str(out), "rows": manifest["rows"]}, indent=2))


if __name__ == "__main__":
    main()
