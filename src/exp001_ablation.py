#!/usr/bin/env python3
"""EXP-001 P2: leave-one-out ablations on the same 20 items.

Three arms remove one input or module at a time:
  no_context          original problem statement withheld
  no_personalization  candidate 1 used, profile removed from social prompts
  no_socialization    four social sections omitted

Run after the full pipeline has written items.jsonl and metrics.json.
Writes experiments/EXP-001/ablations.json; raw prompts and events stay local.
"""
from __future__ import annotations

import argparse
import json
import sys
import uuid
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

    def artifact(self, name: str, text: str) -> dict:
        (self.out / name).write_text(text, encoding="utf-8")
        return {"artifact": name, "sha256": exp001.sha256_text(text),
                "bytes": len(text.encode())}

    def event(self, event: str, **fields) -> None:
        self.events.write(json.dumps({"event": event, **fields}, ensure_ascii=False) + "\n")
        self.events.flush()

    def close(self) -> None:
        self.events.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(ROOT / "experiments/EXP-001/config.yaml"))
    args = parser.parse_args()
    exp001.load_dotenv()
    cfg = exp001.load_config(Path(args.config))
    exp_dir = ROOT / "experiments" / cfg["experiment"]
    derived = ROOT / "data" / "processed" / cfg["experiment"]

    def read(name: str) -> list[dict]:
        return [json.loads(line) for line in
                (derived / name).read_text(encoding="utf-8").splitlines() if line.strip()]

    items = read("items.jsonl")
    metrics = json.loads((exp_dir / "metrics.json").read_text(encoding="utf-8"))
    source_run = metrics["run_id"]
    dimensions = list(cfg["judge"]["rubric"])
    trace = Trace(ROOT / "experiments" / "outputs" / cfg["experiment"] / "ablation")
    arms = {}

    for arm in ARMS:
        session = str(uuid.uuid5(
            uuid.NAMESPACE_URL, cfg["experiment"] + arm + cfg["data"]["commit"]
        ))
        records = []
        for item in items:
            try:
                record = exp001.generation_for_item(item, cfg, session, trace, arm=arm)
                if record.get("final_task"):
                    record.update(exp001.judge_task(
                        cfg, record["final_task"], record["profile"], session, trace,
                        f"ablation-{arm}",
                    ))
                records.append(record)
            except Exception as exc:
                trace.event("ablation_failed", arm=arm, item_id=item["item_id"],
                            error_class=type(exc).__name__)
                records.append({
                    "item_id": item["item_id"], "arm": arm,
                    "profile": exp001.pair_profile(item), "final_task": "",
                    "judge_raw": [], "judge_scores": {}, "judge_sd": {},
                    "judge_parse_ok": False, "error": type(exc).__name__,
                })
        (derived / f"ablation-{arm}.jsonl").write_text(
            "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
            encoding="utf-8",
        )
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
        "arms": arms,
    }
    (exp_dir / "ablations.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    with (ROOT / "experiments/LEDGER.md").open("a", encoding="utf-8") as fh:
        fh.write(
            f"| {datetime.now(timezone.utc).date()} | {cfg['experiment']} | "
            f"leave-one-out ablation | seed={cfg['seed']}, n={len(items)}, arms=3, "
            f"source_run={source_run} | - | generation recorded |\n"
        )
    trace.close()
    print(json.dumps({"source_run_id": source_run, "arms": list(arms)}, indent=2))


if __name__ == "__main__":
    main()
