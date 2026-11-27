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

## Manuscript reference inventory

`docs/REFERENCES.md` lists 25 entries. Status on 2026-11-28: 11 have a local text, 11 are open access but block scripted downloads (a browser works), 3 are paywalled. A dash in `Local` means the claim must currently come from the abstract or citation record.

| # | Reference | DOI | Access | Local |
|---|---|---|---|---|
| 1 | Hwang & Utami 2026, SocioMathLLM | 10.1109/TLT.2026.3677266 | paywalled (IEEE) | knowledge/SOCIOM~1.md |
| 2 | Das et al. 2021, AQG survey | 10.1186/s41039-021-00151-1 | OA, bot-blocked (SpringerOpen) | - |
| 3 | Kurdi et al. 2020, AQG review | 10.1007/s40593-019-00186-y | OA, bot-blocked (Springer) | - |
| 4 | Holling et al. 2009, probability items | 10.1016/j.stueduc.2009.10.004 | paywalled (Elsevier) | - |
| 5 | Circi et al. 2023, AIG foundations | 10.3389/feduc.2023.858273 | local | ref05-circi-2023 |
| 6 | Hommel et al. 2022, transformer AIG | 10.1007/s11336-021-09823-9 | OA, bot-blocked (PMC9166894) | - |
| 7 | Ling & Afzaal 2024, LLM Q/A pairs | 10.1016/j.caeai.2024.100252 | OA, bot-blocked (Elsevier) | - |
| 8 | Xu et al. 2021, procedural problems | 10.17083/ijsg.v8i2.396 | local | ref08-xu-2021 |
| 9 | Zhang et al. 2020, MWP solver survey | 10.1109/TPAMI.2019.2914054 | local, arXiv version | ref09-zhang-2020 |
| 10 | Bewersdorff et al. 2025, MLLM in science | 10.1016/j.lindif.2024.102601 | local, arXiv 2401.00832 | ref10-bewersdorff-2025 |
| 11 | Lee et al. 2024, LLaVA-docent | 10.1016/j.caeai.2024.100297 | local, arXiv 2402.06264 | ref11-lee-2024 |
| 12 | Wang et al. 2025, LLM for education | 10.1109/MSP.2025.3594309 | local, arXiv 2403.18105 | ref12-wang-2025 |
| 13 | Kasneci et al. 2023, ChatGPT for good | 10.1016/j.lindif.2023.102274 | local, LMU accepted copy | ref13-kasneci-2023 |
| 14 | Yan et al. 2024, LLM challenges review | 10.1111/bjet.13370 | local, arXiv 2303.13379 | ref14-yan-2024 |
| 15 | Li et al. 2026, core competencies | 10.1007/s10791-026-10542-x | OA, bot-blocked (Springer) | - |
| 16 | Liu et al. 2025, prompt engineering tutorial | 10.2196/72644 | OA, bot-blocked (JMIR, PMC12439060) | - |
| 17 | Meshkin et al. 2024, zero/few-shot | 10.1093/bib/bbae354 | OA, bot-blocked (OUP, PMC11342240) | - |
| 18 | Beurer-Kellner et al. 2023, LMQL | 10.1145/3591300 | local, arXiv extended | 2023-beurer-kellner-lmql |
| 19 | Nadas 2026, LLM judges survey | 10.1007/s10462-026-11652-0 | OA, bot-blocked (Springer) | - |
| 20 | Crupi et al. 2025, judge for code | 10.1109/TSE.2025.3586082 | local, arXiv 2507.16587 | 2025-crupi-llm-judge-code |
| 21 | Wang et al. 2025, judge vs human | 10.1145/3728963 | local, arXiv 2502.06193 | 2025-wang-llm-judge-se |
| 22 | Koo & Li 2016, ICC guideline | 10.1016/j.jcm.2016.02.012 | OA, bot-blocked (PMC4913118) | - |
| 23 | Esmonde 2009, cooperative learning | 10.3102/0034654309332562 | paywalled (SAGE) | - |
| 24 | Lin et al. 2015, collaborative assessment | 10.1007/s40692-015-0038-x | OA, bot-blocked (Springer) | - |
| 25 | Ekstrom et al. 2024, social robot math | 10.1007/s10639-024-12926-2 | OA, bot-blocked (Springer) | - |

**Preprint caveat.** Local files for #9, #10, #11, #12, #14, #18, #20, #21 are author or arXiv versions, so page numbers differ from the published article. Cite the DOI, and cite a page only after checking the published PDF (or the local page marker for arXiv-only claims).

## Manual download checklist

Save each file under the exact name below, then run `uv run python papers/scripts/pdf_to_md.py`. Do not rename after conversion; the index keys on the stem.

| Save as | Open this |
|---|---|
| `ref01-hwang-2026.pdf` | https://doi.org/10.1109/TLT.2026.3677266 (institution login) |
| `ref02-das-2021.pdf` | https://doi.org/10.1186/s41039-021-00151-1 |
| `ref03-kurdi-2020.pdf` | https://doi.org/10.1007/s40593-019-00186-y |
| `ref04-holling-2009.pdf` | https://doi.org/10.1016/j.stueduc.2009.10.004 (institution login) |
| `ref06-hommel-2022.pdf` | https://pmc.ncbi.nlm.nih.gov/articles/PMC9166894/ |
| `ref07-ling-2024.pdf` | https://doi.org/10.1016/j.caeai.2024.100252 |
| `ref15-li-2026.pdf` | https://doi.org/10.1007/s10791-026-10542-x |
| `ref16-liu-2025.pdf` | https://pmc.ncbi.nlm.nih.gov/articles/PMC12439060/ |
| `ref17-meshkin-2024.pdf` | https://pmc.ncbi.nlm.nih.gov/articles/PMC11342240/ |
| `ref19-nadas-2026.pdf` | https://doi.org/10.1007/s10462-026-11652-0 |
| `ref22-koo-2016.pdf` | https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/ |
| `ref23-esmonde-2009.pdf` | https://doi.org/10.3102/0034654309332562 (institution login) |
| `ref24-lin-2015.pdf` | https://doi.org/10.1007/s40692-015-0038-x |
| `ref25-ekstrom-2024.pdf` | https://doi.org/10.1007/s10639-024-12926-2 |

The 11 "bot-blocked" items above returned a JavaScript challenge to `curl`; the DOI or PMC page succeeds in a normal browser. The three paywalled items need an institutional session.

## Still missing

- No paper evaluates LLM-generated *collaborative debugging tasks*; the closest are exercise generation (Sarsa et al.) and debugging benchmarks (Tian et al., Jimenez et al.). State this as a gap, not as evidence for our design.
- No public dataset carries peer-peer debugging dialogue with social labels; pair-discourse work (Rodrigo) is chat-only and small.
- SocioMathLLM (10.1109/TLT.2026.3677266) has no open-access PDF. Until an institutional copy is saved as `ref01-hwang-2026.pdf`, read `knowledge/SOCIOM~1.md`, which is a local extract of the published article.

