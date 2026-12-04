#!/usr/bin/env python3
"""EXP-001 P2: leave-one-out ablations on the same items.

Three arms remove one input or module at a time:
  no_context          original problem statement withheld
  no_personalization  candidate 1 used, profile removed from social prompts
  no_socialization    four social sections omitted

Run after the full pipeline has written items.jsonl and metrics.json.
Writes experiments/<id>/ablations.json; raw prompts and events stay local.
Completed items are appended to data/processed/<id>/ablation-<arm>.jsonl, so a
restart skips them instead of paying for the same generations twice.
"""
from __future__ import annotations

import argparse
import json
import sys
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import exp001

ROOT = exp001.ROOT
ARMS = ("no_context", "no_personalization", "no_socialization")


class Trace:
    """Minimal prompt/event sink; the main run keeps the committed trace."""

    def __init__(self, out: Path) -> None:
        out.mkdir(parents=True, exist_ok=True)
        self.out = out
        self.events = (out / "ablation-events.jsonl").open("a", encoding="utf-8")
        self.lock = threading.Lock()

    def artifact(self, name: str, text: str) -> dict:
        with self.lock:
            (self.out / name).write_text(text, encoding="utf-8")
        return {"artifact": name, "sha256": exp001.sha256_text(text),
                "bytes": len(text.encode())}

    def event(self, event: str, **fields) -> None:
        line = json.dumps({"event": event, **fields}, ensure_ascii=False) + "\n"
        with self.lock:
            self.events.write(line)
            self.events.flush()

    def close(self) -> None:
        self.events.close()


def empty_record(item: dict, arm: str, error: str) -> dict:
    return {
        "item_id": item["item_id"], "arm": arm,
        "profile": exp001.pair_profile(item), "final_task": "",
        "judge_raw": [], "judge_scores": {}, "judge_sd": {},
        "judge_parse_ok": False, "error": error,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(ROOT / "experiments/EXP-001/config.yaml"))
    parser.add_argument("--workers", type=int, default=None)
    args = parser.parse_args()
    exp001.load_dotenv()
    cfg = exp001.load_config(Path(args.config))
    exp_dir = ROOT / "experiments" / cfg["experiment"]
    derived = ROOT / "data" / "processed" / cfg["experiment"]
    workers = max(1, int(args.workers or cfg.get("run", {}).get("workers", 1)))

    items = exp001.read_jsonl(derived / "items.jsonl")
    metrics = json.loads((exp_dir / "metrics.json").read_text(encoding="utf-8"))
    source_run = metrics["run_id"]
    dimensions = list(cfg["judge"]["rubric"])
    trace = Trace(ROOT / "experiments" / "outputs" / cfg["experiment"] / "ablation")
    arms = {}

    for arm in ARMS:
        session = str(uuid.uuid5(
            uuid.NAMESPACE_URL, cfg["experiment"] + arm + cfg["data"]["commit"]
        ))
        path = derived / f"ablation-{arm}.jsonl"
        done = {record["item_id"]: record
                for record in exp001.read_jsonl(path) if record.get("judge_parse_ok")}
        pending = [item for item in items if item["item_id"] not in done]
        trace.event("ablation_resume", arm=arm, selected=len(items),
                    pending=len(pending), completed=len(done))
        write_lock = threading.Lock()

        def process(item: dict) -> dict:
            try:
                record = exp001.generation_for_item(item, cfg, session, trace, arm=arm)
                if record.get("final_task"):
                    record.update(exp001.judge_task(
                        cfg, record["final_task"], record["profile"], session, trace,
                        f"ablation-{arm}",
                    ))
                else:
                    record.update({"judge_raw": [], "judge_scores": {}, "judge_sd": {},
                                   "judge_parse_ok": False})
            except Exception as exc:
                trace.event("ablation_failed", arm=arm, item_id=item["item_id"],
                            error_class=type(exc).__name__)
                record = empty_record(item, arm, type(exc).__name__)
            with write_lock:
                with path.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(record, ensure_ascii=False) + "\n")
            return record

        if workers == 1:
            for index, item in enumerate(pending, 1):
                process(item)
                if index % 25 == 0 or index == len(pending):
                    print(f"[{arm}] {index}/{len(pending)} items", flush=True)
        else:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futures = [pool.submit(process, item) for item in pending]
                for index, future in enumerate(as_completed(futures), 1):
                    future.result()
                    if index % 25 == 0 or index == len(pending):
                        print(f"[{arm}] {index}/{len(pending)} items", flush=True)

        records = exp001.merge_records(path)
        arms[arm] = {
            **exp001.judge_summary(records, dimensions),
            "leakage": exp001.leakage_summary(records, items)["counts"],
            "samples_per_item": int(cfg["judge"]["samples"]),
        }
        print(arm, json.dumps(arms[arm]["mean_by_dimension"]))

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_run_id": source_run,
        "config_sha256": exp001.sha256(Path(args.config)),
        "model": cfg["model"]["name"],
        "seed": cfg["seed"],
        "n_items": len(items),
        "workers": workers,
        "usage": exp001.usage_summary(
            ROOT / "experiments" / "outputs" / cfg["experiment"] / "ablation"
            / "ablation-events.jsonl"
        ),
        "arms": arms,
    }
    (exp_dir / "ablations.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    with (ROOT / "experiments/LEDGER.md").open("a", encoding="utf-8") as fh:
        fh.write(
            f"| {datetime.now(timezone.utc).date()} | {cfg['experiment']} | "
            f"leave-one-out ablation | seed={cfg['seed']}, n={len(items)}, arms=3, "
            f"workers={workers}, source_run={source_run} | - | generation recorded |\n"
        )
    trace.close()
    print(json.dumps({"source_run_id": source_run, "arms": list(arms)}, indent=2))


if __name__ == "__main__":
    main()
