import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.eda_bundle import DIMENSIONS, build_bundle


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text(
        "\n".join(json.dumps(row) for row in rows) + "\n", encoding="utf-8"
    )


class EdaBundleTest(unittest.TestCase):
    def test_bundle_keeps_scores_and_drops_raw_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            experiment = root / "experiments" / "EXP-002"
            processed = root / "data" / "processed" / "EXP-002"
            out = experiment / "eda"
            experiment.mkdir(parents=True)
            processed.mkdir(parents=True)

            items = [
                {
                    "item_id": f"Lab-3-{index}",
                    "lab": "Lab-3",
                    "difficulty_proxy": 3,
                    "statement": "Repair the program.",
                    "buggy_code": "int main(void) { return 1; }\n",
                    "correct_code": "int main(void) { return 0; }\n",
                    "tests": [("", "")],
                }
                for index in range(2)
            ]
            metrics = {
                "run_id": "run",
                "config_sha256": "config",
                "execution_per_item": [
                    {
                        "item_id": item["item_id"],
                        "buggy": {"passed": 0, "total": 1},
                        "correct": {"passed": 1, "total": 1},
                        "fail_to_pass_tests": [0],
                        "pass_to_fail_tests": [],
                    }
                    for item in items
                ],
            }
            write_jsonl(processed / "items.jsonl", items)
            (experiment / "metrics.json").write_text(json.dumps(metrics), encoding="utf-8")
            for name in ("ablations.json", "leakage.json", "usage-summary.json"):
                (experiment / name).write_text("{}", encoding="utf-8")

            arms = {
                "generations.jsonl": "full",
                "zero_shot.jsonl": "zero_shot",
                "ablation-no_context.jsonl": "no_context",
                "ablation-no_personalization.jsonl": "no_personalization",
                "ablation-no_socialization.jsonl": "no_socialization",
            }
            for filename, arm in arms.items():
                write_jsonl(
                    processed / filename,
                    [
                        {
                            "item_id": item["item_id"],
                            "arm": arm,
                            "judge_parse_ok": True,
                            "final_task": f"task {item['item_id']}",
                            "judge_scores": {dimension: 4.0 for dimension in DIMENSIONS},
                            "judge_sd": {dimension: 0.1 for dimension in DIMENSIONS},
                        }
                        for item in items
                    ],
                )

            manifest = build_bundle(experiment, processed, out)

            self.assertEqual(manifest["rows"], {"items": 2, "judge": 10, "exemplars": 5})
            with (out / "items.csv").open(encoding="utf-8") as handle:
                header = next(csv.reader(handle))
            self.assertNotIn("buggy_code", header)
            self.assertIn("changed_lines", header)
            with (out / "judge.csv").open(encoding="utf-8") as handle:
                self.assertEqual(len(list(csv.DictReader(handle))), 10)
            self.assertEqual(len((out / "exemplars.jsonl").read_text().splitlines()), 5)


if __name__ == "__main__":
    unittest.main()
