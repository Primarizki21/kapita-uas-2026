# Literature index

Quick path for agents: read this file first, then open `md/<id>.md` for the part you need. Page markers `<!-- page N -->` let you cite `md/<id>.md, p. N`.

Layout: `pdf/<id>.pdf` is the downloaded copy, `md/<id>.md` is `pdftotext -layout` output. Regenerate all Markdown with `uv run python papers/scripts/pdf_to_md.py`. Only open-access copies are stored here; no paywalled PDF is redistributed. Downloaded 2026-11-28.

## Fast lookup

| ID | Cite as | Venue | DOI | What it gives this study |
|---|---|---|---|---|
| 2017-yi-itsp-repair | Yi et al. (2017) | ESEC/FSE | 10.1145/3106237.3106262 | Origin and composition of the ITSP data: 661 student C programs, buggy/correct pairs, test suites |
| 2017-discourses-debugging-task | Rodrigo (2017) | ICCE | none | Pairs debugging small programs; discourse differs little between high and low performers |
| 2022-sarsa-exercise-generation | Sarsa et al. (2022) | ICER | 10.1145/3501385.3543957 | Codex generates exercises with solutions and tests; most output novel and sensible, oversight still needed |
| 2022-wei-chain-of-thought | Wei et al. (2022) | NeurIPS | 10.48550/arXiv.2201.11903 | Evidence that step-by-step exemplars improve multi-step reasoning; basis for the selection module |
| 2023-beurer-kellner-lmql | Beurer-Kellner et al. (2023) | PLDI | 10.1145/3591300 | Prompts as programs with constraints; supports chaining modules instead of one prompt |
| 2023-whalley-think-aloud-debugging | Whalley et al. (2023) | ACM TOCE | 10.1145/3589004 | What novice debugging looks like: comprehension, evidence use, workflow |
| 2024-jimenez-swebench | Jimenez et al. (2024) | ICLR | 10.48550/arXiv.2310.06770 | Defines fail-to-pass tests as the criterion that a patch changes behavior |
| 2024-liu-debugbench | Tian et al. (2024) | ACL Findings | 10.18653/v1/2024.findings-acl.247 | Debugging benchmark: 4,253 instances, 4 categories, 18 bug types, C++/Java/Python |
| 2025-wang-llm-judge-se | Wang et al. (2025) | PACMSE (ISSTA) | 10.1145/3728963 | LLM judges align with humans on code tasks (Pearson 81.32/68.51), beating ChrF++ |
| 2025-crupi-llm-judge-code | Crupi et al. (2025) | IEEE TSE | 10.1109/TSE.2025.3586082 | LLM judges for code correctness and summaries; even the best model misjudges often |

## Failure / gap evidence

| Claim in our paper | Supported by | Limit |
|---|---|---|
| Student programs are often too broken for test-based checks | 2017-yi-itsp-repair, p. 1-2: 60% of programs fail more than half the tests; only ~30% repaired out of the box | Our 6/20 non-fail-to-pass items are consistent with this but are a pilot, not a rate estimate |
| A valid debugging item needs a behavior change | 2024-jimenez-swebench, p. 2: instances must have at least one fail-to-pass test | SWE-bench requires gold-patch resolution; we only require buggy < correct pass count |
| LLM-generated exercises need filtering | 2022-sarsa-exercise-generation, p. 1: majority novel and sensible, but oversight needed | Codex-era result, not DeepSeek; no human review in our run |
| Prompt chaining is a designed artifact, not ad hoc text | 2023-beurer-kellner-lmql, p. 1: prompts plus control flow and output constraints | We do not use LMQL; the three calls are plain HTTP, so only the concept transfers |
| Judge scores need a validity caveat | 2025-wang-llm-judge-se, p. 1; 2025-crupi-llm-judge-code, p. 1 | Our rubric has no published 1-5 anchors and one rater, so scores are ordinal only |
| Social cues in debugging discourse are subtle | 2017-discourses-debugging-task, p. 1: high/low performers differed only in discrepancy and sadness words | 180 students, chat transcripts, no LLM; supports caution, not our rubric |
| Debugging is hard to teach and under-specified | 2023-whalley-think-aloud-debugging, p. 1: no clear guidance on what to teach; 3-student case study | Qualitative n=3; use for framing only |

## Still missing

- No paper evaluates LLM-generated *collaborative debugging tasks*; the closest are exercise generation (Sarsa et al.) and debugging benchmarks (Tian et al., Jimenez et al.). State this as a gap, not as evidence for our design.
- No public dataset carries peer-peer debugging dialogue with social labels; pair-discourse work (Rodrigo) is chat-only and small.
- SocioMathLLM (10.1109/TLT.2026.3677266) has no open-access PDF. Read the local extract `knowledge/SOCIOM~1.md` and cite it directly.
- `docs/REFERENCES.md` lists 25 manuscript references; only the ten above have local copies. Items 22-25 (collaboration assessment) are paywalled, so their claims must come from abstracts and the citation record, not from a local full text.
