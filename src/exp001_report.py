#!/usr/bin/env python3
"""Plot EXP-001 trace artifacts. Missing data is reported, never invented."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import yaml

from experiment_report import load_events, summarize
ROOT = Path(__file__).resolve().parents[1]
EXP_DIR = ROOT / "experiments" / "EXP-001"
OUT_DIR = ROOT / "experiments" / "outputs" / "EXP-001" / "figures"
TITLE = "EXP-001"


def plot_stage_timeline(summary: dict) -> None:
    rows = [
        (f'{s["stage"]} [a{s["attempt"]}]', s["t_s"], s["duration_s"])
        for s in summary["stages"] if s["duration_s"] is not None
    ]
    if not rows:
        print("[skip] stage timeline: no completed stages")
        return
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.barh([r[0] for r in rows], [r[2] for r in rows], left=[r[1] for r in rows])
    ax.set_xlabel("seconds since run start")
    ax.set_title(f"{TITLE} stage timeline")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "stage_timeline.png", dpi=150)
    plt.close(fig)


def plot_pass_rates(metrics: dict) -> None:
    rows = metrics.get("execution_per_item") or []
    if not rows:
        print("[skip] pass rate per item: no execution records")
        return
    buggy = [r["buggy"]["passed"] / r["buggy"]["total"] if r["buggy"]["total"] else 0.0 for r in rows]
    correct = [r["correct"]["passed"] / r["correct"]["total"] if r["correct"]["total"] else 0.0 for r in rows]
    fig, ax = plt.subplots(figsize=(10, 3.5))
    ax.plot(range(len(rows)), buggy, "o-", markersize=3, label="buggy")
    ax.plot(range(len(rows)), correct, "s-", markersize=3, label="correct")
    ax.set_ylim(-0.05, 1.05)
    ax.set_xlabel("item order")
    ax.set_ylabel("pass rate")
    ax.set_title(f"{TITLE} pass rate per item")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT_DIR / "pass_rate_per_item.png", dpi=150)
    plt.close(fig)


def plot_judge(metrics: dict) -> None:
    generation = metrics.get("generation") or {}
    means = generation.get("mean_by_dimension") or {}
    zero_shot = (generation.get("zero_shot") or {}).get("mean_by_dimension") or {}
    if not means or all(value is None for value in means.values()):
        print("[skip] judge scores: full run not recorded")
        return
    config = yaml.safe_load((EXP_DIR / "config.yaml").read_text(encoding="utf-8"))
    scale = config["judge"]["scale_max"]
    dimensions = list(means)
    fig, ax = plt.subplots(figsize=(9, 3.8))
    width = 0.38
    positions = range(len(dimensions))
    ax.bar([p - width / 2 for p in positions], [means[d] for d in dimensions],
           width=width, label="SocioMathLLM chain")
    if zero_shot and all(value is not None for value in zero_shot.values()):
        ax.bar([p + width / 2 for p in positions], [zero_shot[d] for d in dimensions],
               width=width, label="zero-shot", hatch="//", edgecolor="black")
    ax.set_xticks(list(positions), dimensions, rotation=20, ha="right")
    ax.set_ylim(0, scale)
    ax.set_ylabel(f"mean score (1-{scale})")
    ax.set_title(f"{TITLE} judge scores")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT_DIR / "judge_scores.png", dpi=150)
    plt.close(fig)


def plot_ablations(metrics: dict) -> None:
    path = EXP_DIR / "ablations.json"
    if not path.is_file():
        print("[skip] ablation scores: ablations.json not found")
        return
    payload = json.loads(path.read_text(encoding="utf-8"))
    full = (metrics.get("generation") or {}).get("mean_by_dimension") or {}
    arms = {"full": full}
    arms.update({name: data["mean_by_dimension"] for name, data in payload["arms"].items()})
    dimensions = [d for d in full if all(d in scores for scores in arms.values())]
    if not dimensions:
        print("[skip] ablation scores: no shared dimensions")
        return
    config = yaml.safe_load((EXP_DIR / "config.yaml").read_text(encoding="utf-8"))
    scale = config["judge"]["scale_max"]
    width = 0.2
    positions = range(len(dimensions))
    fig, ax = plt.subplots(figsize=(10, 4))
    for index, (name, scores) in enumerate(arms.items()):
        offset = (index - (len(arms) - 1) / 2) * width
        ax.bar([p + offset for p in positions], [scores[d] for d in dimensions],
               width=width, label=name)
    ax.set_xticks(list(positions), dimensions, rotation=20, ha="right")
    ax.set_ylim(0, scale)
    ax.set_ylabel(f"mean score (1-{scale})")
    ax.set_title(f"{TITLE} leave-one-out ablations")
    ax.legend(ncol=4, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "ablation_scores.png", dpi=150)
    plt.close(fig)


def plot_failures(summary: dict, metrics: dict) -> None:
    compile_failures = sum(
        1 for row in metrics.get("execution_per_item", [])
        if not row["buggy"]["compiled"] or not row["correct"]["compiled"]
    )
    runtime_failures = len(summary["errors"])
    if not compile_failures and not runtime_failures:
        print("[skip] failure breakdown: no failures recorded")
        return
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.bar(["compile failed", "run failed"], [compile_failures, runtime_failures])
    ax.set_ylabel("count")
    ax.set_title(f"{TITLE} failure breakdown")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "failure_breakdown.png", dpi=150)
    plt.close(fig)


def main() -> None:
    global EXP_DIR, OUT_DIR, TITLE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment", default="EXP-001")
    args = parser.parse_args()
    EXP_DIR = ROOT / "experiments" / args.experiment
    OUT_DIR = ROOT / "experiments" / "outputs" / args.experiment / "figures"
    TITLE = args.experiment
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    plt.style.use("grayscale")
    summary = summarize(load_events(EXP_DIR / "events.jsonl"))
    metrics = json.loads((EXP_DIR / "metrics.json").read_text(encoding="utf-8"))
    plot_stage_timeline(summary)
    plot_pass_rates(metrics)
    plot_judge(metrics)
    plot_ablations(metrics)
    plot_failures(summary, metrics)
    print(f"figures: {OUT_DIR}")


if __name__ == "__main__":
    main()
