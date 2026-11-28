"""Checks for the prompt parsing and execution rules added in EXP-001."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import exp001
from exp001 import (
    added_lines,
    generation_for_item,
    judge_prompt,
    leakage_signals,
    pair_profile,
    parse_candidates,
    parse_scores,
    parse_selection,
    tests_brief,
    transitions,
)


class ParsingTest(unittest.TestCase):
    def test_candidates_split_on_labels(self) -> None:
        text = "CANDIDATE 1: find the off-by-one.\nline two\nCANDIDATE 2: check scanf."
        blocks = parse_candidates(text)
        self.assertEqual(sorted(blocks), [1, 2])
        self.assertIn("off-by-one", blocks[1])
        self.assertIn("line two", blocks[1])
        self.assertEqual(blocks[2], "check scanf.")

    def test_candidates_accept_markdown_labels(self) -> None:
        blocks = parse_candidates("**CANDIDATE 1:** fix the loop.\n**CANDIDATE 2:** check input.")
        self.assertEqual(sorted(blocks), [1, 2])
        self.assertIn("fix the loop", blocks[1])

    def test_selection_reads_number(self) -> None:
        self.assertEqual(parse_selection("Selected: 4 because it fits."), 4)
        self.assertEqual(parse_selection("**SELECTED:** 3"), 3)
        self.assertIsNone(parse_selection("no choice here"))

    def test_scores_accept_colon_and_hyphen(self) -> None:
        text = "collaboration: 4\ncooperation - 3\nideas_sharing: 5"
        scores = parse_scores(text, ["collaboration", "cooperation", "ideas_sharing", "negotiation"])
        self.assertEqual(scores, {"collaboration": 4, "cooperation": 3, "ideas_sharing": 5})

    def test_transitions_separate_fix_from_regression(self) -> None:
        buggy = {"outcomes": [False, True, False]}
        correct = {"outcomes": [True, False, False]}
        fail_to_pass, pass_to_fail = transitions(buggy, correct)
        self.assertEqual(fail_to_pass, [0])
        self.assertEqual(pass_to_fail, [1])


class PromptTest(unittest.TestCase):
    def test_profile_changes_with_item(self) -> None:
        first = {"difficulty_proxy": 3, "tests": [1], "buggy_code": "a\nb"}
        second = {"difficulty_proxy": 11, "tests": [1, 2, 3], "buggy_code": "a\nb\nc"}
        self.assertNotEqual(pair_profile(first), pair_profile(second))

    def test_judge_prompt_contains_every_anchor(self) -> None:
        cfg = {"judge": {"rubric": {
            "collaboration": {"definition": "joint work", "low": "alone",
                              "mid": "assent", "high": "shared evidence"},
            "ideas_sharing": {"definition": "justify", "low": "none",
                              "mid": "claim", "high": "quoted line"},
        }}}
        prompt = judge_prompt(cfg, "task text", "profile text")
        for fragment in ("joint work", "alone", "shared evidence", "quoted line", "task text"):
            self.assertIn(fragment, prompt)


class LeakageAuditTest(unittest.TestCase):
    def test_flags_copied_fix_and_diagnosis(self) -> None:
        buggy = "int x = 0;\nreturn x;"
        correct = "int x = 1;\nreturn x;"
        task = "The bug is in the assignment. Change `int x = 1;` to match."
        self.assertEqual(added_lines(buggy, correct), ["int x = 1;"])
        signals = leakage_signals(task, buggy, correct)
        self.assertEqual(signals["copied_fixed_lines"], ["int x = 1;"])
        self.assertTrue(signals["diagnosis_terms"])
        self.assertFalse(signals["full_correct_program"])

    def test_symptom_only_task_is_clean(self) -> None:
        signals = leakage_signals(
            "For input 1 the program prints 0, expected 1. Make the tests pass.",
            "int x = 0;\nreturn x;", "int x = 1;\nreturn x;",
        )
        self.assertEqual(signals["copied_fixed_lines"], [])
        self.assertEqual(signals["diagnosis_terms"], [])

    def test_social_section_root_cause_is_not_a_diagnosis(self) -> None:
        signals = leakage_signals(
            "For input 1 the program prints 0, expected 1.\n"
            "COLLABORATION: state your suspected root cause.",
            "int x = 0;\nreturn x;", "int x = 1;\nreturn x;",
        )
        self.assertEqual(signals["diagnosis_terms"], [])

    def test_tests_brief_states_input_and_expected_output(self) -> None:
        item = {"tests": [["2\n", "4\n"], ["3\n", "9\n"]]}
        text = tests_brief(item)
        self.assertIn("input '2' -> expected '4'", text)
        self.assertIn("input '3' -> expected '9'", text)


class AblationTest(unittest.TestCase):
    def setUp(self) -> None:
        self.item = {
            "item_id": "Lab-1-1-1", "difficulty_proxy": 1,
            "statement": "STATEMENT_SENTINEL", "buggy_code": "int main(){}",
            "tests": [["1", "2"]],
        }
        self.cfg = {
            "model": {},
            "judge": {"rubric": {
                name: {"definition": f"{name} definition"}
                for name in ("collaboration", "cooperation", "negotiation", "ideas_sharing")
            }},
        }
        self.prompts = []
        self.modules = []

    def fake_call(self, cfg, messages, session, trace, module, **kwargs):
        self.prompts.append(messages[0]["content"])
        self.modules.append(module)
        if module == "candidates":
            return "\n".join(f"CANDIDATE {i}: symptom {i}" for i in range(1, 6))
        if module == "selection":
            return "SELECTED: 2"
        if module.startswith("social-"):
            return f"{module[7:].upper()}: do the pair thing"
        raise AssertionError(module)

    def run_arm(self, arm: str) -> dict:
        with patch.object(exp001, "call_llm_traced", self.fake_call):
            return generation_for_item(
                self.item, self.cfg, "session", object(), arm=arm
            )

    def test_no_context_withholds_statement(self) -> None:
        record = self.run_arm("no_context")
        self.assertNotIn("STATEMENT_SENTINEL", self.prompts[0])
        self.assertIn("withheld", self.prompts[0])
        self.assertEqual(record["final_task"].splitlines()[0], "symptom 2")

    def test_no_personalization_skips_selection_and_profile(self) -> None:
        record = self.run_arm("no_personalization")
        self.assertNotIn("selection", self.modules)
        self.assertFalse(any("Pair profile" in prompt for prompt in self.prompts[1:]))
        self.assertEqual(record["selection"], "candidate 1 (personalization ablated)")

    def test_no_socialization_skips_social_calls(self) -> None:
        record = self.run_arm("no_socialization")
        self.assertFalse(any(module.startswith("social-") for module in self.modules))
        self.assertEqual(record["final_task"], "symptom 2")
        self.assertEqual(record["sections"], {})


class AdmissionCacheTest(unittest.TestCase):
    def test_cached_pool_is_reused_without_compiling(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "experiments" / "EXP-001").mkdir(parents=True)
            counts = {"n_candidates": 2, "admitted": 1}
            (root / "experiments" / "EXP-001" / "admission.json").write_text(json.dumps({
                "key": "sha:fake", "counts": counts, "item_ids": ["a"],
            }), encoding="utf-8")
            cfg = {"experiment": "EXP-001", "data": {"sha256": "sha"},
                   "evaluation": {"gcc": "gcc"}}

            class Trace:
                events = []

                def event(self, *args, **kwargs):
                    self.events.append(args[0] if args else None)

            with patch.object(exp001, "ROOT", root), \
                    patch.object(exp001, "gcc_version", return_value="fake"):
                admitted, loaded = exp001.admitted_items(
                    [{"item_id": "a"}, {"item_id": "b"}], cfg, Trace()
                )
            self.assertEqual([item["item_id"] for item in admitted], ["a"])
            self.assertEqual(loaded, counts)


if __name__ == "__main__":
    unittest.main()
