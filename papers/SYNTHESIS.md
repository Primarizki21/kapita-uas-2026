# Synthesis: what the corpus establishes

Purpose: the fixed knowledge base for this study. Every claim below is traceable to `papers/md/<id>.md`; page references use the page markers in those files. If a statement is not here, treat it as unestablished. `papers/LITERATURE.md` handles access, citation status, and file names; this file handles what the papers actually say.

This file supersedes the analytical conclusions in `docs/research/` (dated 2026-11-23). Those notes remain as working history, including candidate datasets that were not used.

`refNN` means entry NN in `docs/REFERENCES.md`; its local file name is in `papers/LITERATURE.md`.

Status labels: **established** = replicated or directly measured in the cited work; **single study** = one dataset or experiment; **inference** = our reading, not a result in the paper.

## 1. The study in one page

We adapt the three-module prompt chain of SocioMathLLM (contextualization, personalization, socialization) from 2-D geometry word problems to collaborative debugging tasks built from ITSP student C programs. Twenty items are generated with `deepseek-v4.1-flash`; each item is checked with `gcc` and the bundled tests; one LLM judge scores four social dimensions on a 1-5 scale. The unit of analysis is the generated task, not student behavior.

Settled: the chain runs end to end, 14 of 20 items satisfy fail-to-pass, and judge output parses for 20 of 20 (`experiments/EXP-001/metrics.json`).
Not settled: whether the tasks improve learning, whether they elicit the four behaviors in real pairs, or whether the scores match human raters.

## 2. Decision ledger

Each row is a design commitment that must not drift mid-course.

| Decision | Evidence | What we do | What we do not claim |
|---|---|---|---|
| Artifact: collaborative C debugging task, not a math word problem | SocioMathLLM's three modules are defined by prompt role, not by discipline; the paper calls for extending the framework to broader domains [ref01, pp. 3-5, 13]. LLMs generate programming exercises with solutions and tests [2022-sarsa-exercise-generation, p. 1] | Replace images and diagrams with statement, buggy code, correct code, tests | Not a replication; no claim that debugging tasks are pedagogically better than MWPs |
| Data: ITSP, 20 of 661 items | ITSP pairs a buggy and a correct program from the same student with input/output tests [2017-yi-itsp-repair, p. 1]; 60% of its programs fail more than half the tests [2017-yi-itsp-repair, p. 1] | Use the pinned commit, select 20 with one seed, keep the raw archive immutable | Not a representative sample; not a rate estimate for ITSP |
| Item validity: fail-to-pass before generation is trusted | SWE-bench admits an instance only when at least one test changes from fail to pass [2024-jimenez-swebench, p. 2]; student code often does not compile [2017-yi-itsp-repair, p. 1] | Require both variants to compile and buggy to pass fewer tests than correct | Pass count is not semantic correctness; no hidden tests, so a passing item can still be wrong |
| Generation: three sequential prompts, no fine-tuning | SocioMathLLM generates five candidates, selects one with a rationale, then rewrites for four competencies [ref01, pp. 3-6]; chaining prompts with control flow is a designed artifact, not ad hoc text [2023-beurer-kellner-lmql, p. 1]; step-by-step exemplars improve multi-step reasoning [2022-wei-chain-of-thought, p. 1] | Keep the three calls in the same order and log every prompt and response | We do not use LMQL, and we do not test whether the chain beats a single prompt |
| Personalization: hypothetical pair profile | SocioMathLLM conditions on group background [ref01, pp. 4-5]; no public corpus pairs programmers with social labels (see §7) | Fixed profile: one stronger and one weaker C student, differing patience for traces | Not real student profiles, not a measured pairing effect |
| Social constructs: four debugging behaviors | Collaboration, cooperation, negotiation, ideas-sharing are SocioMathLLM's target competencies [ref01, pp. 1, 4-6]; group work is shaped by classroom social ecologies, status, and positional identity [ref23, p. 1] | Restate each as a debugging behavior and ask for one labeled section per behavior | Cue presence in text is not observed behavior; no construct validation |
| Evaluation: execution tests plus one LLM judge | Execution-based tests are the standard validity check for code benchmarks [2024-jimenez-swebench, p. 2; 2024-liu-debugbench, p. 1]; LLM judges can approach human scores on some code tasks [2025-wang-llm-judge-se, p. 1] but misjudge often [2025-crupi-llm-judge-code, p. 1] and carry length, position, and self-preference biases [ref19, pp. 1, 39-40] | Report compile counts, pass counts, fail-to-pass, and per-dimension judge means separately | Judge scores are ordinal and model-bound; they are not human ratings and not learning outcomes |
| No BLEU/METEOR/ROUGE/BLEURT/BERT | They need reference texts; we have no human-written target task, and lexical metrics are weak proxies for code-related quality [2025-crupi-llm-judge-code, p. 1; ref19, p. 1] | Measure execution and rubric dimensions only | Do not claim the generated text is linguistically better or worse than any reference |
| Scale: pilot of 20 items, one seed, one model | Hwang used 100 evaluation cases and five teachers [ref01, pp. 6-7]; our run is smaller and has no human panel | State n, seed, run_id, and model in every result | No statistical generalization, no cross-model validation, no zero-shot ablation |
| Human validation: none | Hwang's rubric was applied by five experienced teachers with calibration and ICC [ref01, pp. 6-7]; ICC requires a defined form and reporting [ref22, p. 1] | Report the absence explicitly | No ICC, no inter-rater agreement, no expert validation of our rubric |
| Reporting: traceable artifacts | Low replicability and transparency are documented problems in LLM-for-education work [ref14, p. 1] | Log prompts, responses, events, config hash, data hash, and run_id | A clone still needs an API key and network for a full rerun |

## 3. What the literature establishes, by strand

### 3.1 Automatic item and exercise generation

- AQG for education is a mature line with a dominant template-based approach; a review of 93 papers (2015 to early 2019) finds most systems generate assessment questions and few control difficulty or generate feedback [ref03, Abstract; Conclusion]. Evaluation across studies is heterogeneous, which makes systems hard to compare [ref03, Conclusion]. **Established** as a field-level pattern.
- Templates buy control and difficulty modeling: probability word problems generated from templates fit a Rasch model and item difficulty is explained by an LLTM in N = 146 German university students [ref04, p. 1]. **Single study.**
- Procedural generation with templates plus a text-realization pipeline saved 56% of content-creation time and produced problems judged sensible and solvable by experts [ref08, pp. 1, 15-16]. The paper itself notes the trade-off: templates are controllable but repetitive; neural generation is varied but hard to control [ref08, pp. 3-4]. **Single study.**
- Neural and LLM generation shifts the problem from producing items to filtering them: a fine-tuned transformer produced personality items where about two-thirds had good psychometric properties and one-third matched curated human items, but expert oversight was still required [ref06, p. 1]. **Single study.**
- A mini review of AIG concludes that item models plus NLP/ML are promising but scaled implementation still needs work across many areas [ref05, p. 1]. **Review.**
- LLM-generated QA pairs were evaluated with automated metrics, teacher ratings, and a real course evaluation across three datasets; teachers judged the pairs useful, with room for improvement in coverage [ref07, p. 1]. **Single study.**

Implication: our contribution cannot be "LLMs can generate items"; that is established. It is whether the SocioMathLLM chain transfers to debugging artifacts and whether generated tasks survive execution checks.

### 3.2 LLM-generated programming exercises

- Codex generated exercises with sample solutions and tests; most were novel and sensible, but few were ready to use unchanged, and tests were sometimes missing or faulty. Explanations covered about 90% of the code, with 67.2% of explanation lines correct [2022-sarsa-exercise-generation, pp. 1, 13-14]. **Single study, small sample.**
- The same paper reports that topic and theme are easy to steer with keywords, which supports prompt-level control but not quality control [2022-sarsa-exercise-generation, p. 1].

Implication: generation quality must be gated by an external check. Our gate is compilation plus fail-to-pass, not teacher review.

### 3.3 Data and debugging benchmarks

- ITSP: 661 introductory C programs, each with a buggy and a correct version and tests. Out of the box, four APR tools repaired 31% of programs; 60% of programs fail more than half the tests; accepting partial repairs raised the repair rate by 84%. In a user study with more than 250 students and 35 graders, students did not use generated repairs as hints effectively [2017-yi-itsp-repair, p. 1]. **Established for this dataset.**
- SWE-bench: 2,294 real GitHub issues from 12 Python repositories. An instance counts only if at least one fail-to-pass test exists, and 40% have at least two. The best model resolved 1.96% [2024-jimenez-swebench, pp. 1-2]. Execution tests are necessary but not sufficient for reliable evaluation [2024-jimenez-swebench, Limitations]. **Established.**
- DebugBench: 4,253 bug instances across four categories and 18 bug types in C++, Java, and Python, built by implanting GPT-4 bugs into LeetCode solutions. Closed models debug below human level; runtime feedback helps syntax and reference errors but not logical errors [2024-liu-debugbench, pp. 1, 9]. Bugs are synthetic, which limits ecological validity [2024-liu-debugbench, Limitations]. **Single benchmark.**
- MWP solver surveys document a persistent semantic gap and note that no method achieves high precision on large, diverse datasets [ref09, p. 1]. **Review.**

Implication: execution-based validity is the right gate for our artifact, and the literature already warns that passing tests is not proof of correctness.

### 3.4 Debugging and collaboration

- A think-aloud case study of three novices finds comprehension, evidence-based activity, and workflow practices distinguish effective debugging; lack of sustained effort and method hurt. The study is explicitly small, single-institution, and all-male [2023-whalley-think-aloud-debugging, pp. 1, 29-30]. **Single case study.**
- In 180 students working in pairs on 12 debugging tasks, high and low performers differed only in words implying discrepancy and sadness; the authors note translation loss and that LIWC is not task-specific [2017-discourses-debugging-task, p. 1 and Limitations]. **Single study.**
- Cooperative mathematics learning research argues that equitable group work depends on classroom social ecologies, status, and positional identities; identity processes matter as much as content [ref23, p. 1]. **Review.**
- A collaborative problem-solving assessment for STEM uses eight modules and the OECD matrix (shared understanding, appropriate action, team organization) with 222 junior-high students; collaboration is with a computer agent, not a human partner [ref24, p. 1]. **Single study.**
- A small field experiment with 20 children finds that a social robot changes which teaching actions a teacher directs at the pair, from didactic scaffolding of both players to socially oriented support of the tutor [ref25, p. 1]. **Single study.**
- Pair-programming benefits are cited as background in the discourse study, not re-measured there [2017-discourses-debugging-task, p. 1]. **Secondary citation.**

Implication: the social constructs have theoretical support but no direct measurement in our setting. Our four sections are cues, and the paper must say so.

### 3.5 Prompting and multi-stage generation

- Chain-of-thought prompting raises PaLM 540B on GSM8K from 17.9 to 56.9 with eight exemplars; the effect is emergent with scale [2022-wei-chain-of-thought, p. 1 and Table 2, p. 20]. It does not guarantee correct reasoning [2022-wei-chain-of-thought, Limitations]. **Established.**
- Language Model Programming treats prompts as programs with control flow and output constraints; LMQL reports 26-85% cost savings on pay-per-call APIs [2023-beurer-kellner-lmql, p. 1]. **Single system paper.**
- A clinical tutorial documents zero-shot, one-shot, few-shot, chain-of-thought, self-consistency, generated-knowledge, and meta-prompting, and stresses iterative refinement [ref16, p. 1]. **Tutorial, not an experiment.**
- Local open-source models in a secure network reached 78.5% accuracy on more than 700,000 sentences in a zero/few-shot extraction task, and a more detailed prompt improved performance [ref17, p. 1]. **Single study.**

Implication: our three-call structure is defensible as prompt engineering, not as a novel prompting technique. We should describe it as an adaptation of SocioMathLLM's chain.

### 3.6 Evaluation: execution, rubrics, judges

- Human and LLM evaluation in SocioMathLLM: five mathematics teachers scored 100 cases on a 5-point rubric after calibration; ICC was computed; an LLM judge used the same criteria. Automatic scores report precision 0.906, recall 0.943, F1 0.925 [ref01, pp. 1, 6-7]. **Single study.**
- LLM judges in software engineering can align with humans on some tasks: output-based methods reach Pearson 81.32 and 68.51 on code translation and generation, versus 34.23 and 64.92 for ChrF++; performance is task-dependent and worse in pairwise comparisons [2025-wang-llm-judge-se, pp. 1, 19]. **Single study.**
- For code generation and summarization, even the best judge (GPT-4-turbo) frequently misjudges correctness and summary quality; smaller models cannot judge reliably; using tests as a correctness proxy is a construct limitation [2025-crupi-llm-judge-code, pp. 1, 15-16]. **Single study.**
- A survey of more than 100 studies (2020 to early 2026) reports moderate agreement with humans (Spearman around 0.5 on summarization, about 80% pairwise accuracy on some code comparisons) against human panels above 0.8, plus length, position, and self-preference biases [ref19, pp. 1, 39-40]. **Review.**
- ICC has ten forms with different assumptions; values below 0.5, 0.5-0.75, 0.75-0.9, and above 0.9 indicate poor, moderate, good, and excellent reliability [ref22, p. 1]. **Methodological guideline.**

Implication: we may report judge means but must not call them reliable. A human panel would be needed for ICC, and we do not have one.

### 3.7 LLMs in education: opportunity and risk

- Position and survey work converges on the same list: personalized content, feedback, and assessment support, against bias, hallucination, over-reliance, privacy, and the need for human oversight [ref13, p. 1; ref12, p. 1].
- A scoping review of 118 papers finds 53 use cases in nine categories and flags low technological readiness, poor replicability and transparency, and insufficient privacy and beneficence consideration [ref14, p. 1].
- A conceptual framework for multimodal LLMs in science education maps applications from content creation to assessment, and calls for a balanced approach where the model complements the teacher [ref10, p. 1]. **Conceptual, not empirical.**
- LLaVA-Docent, an instruction-tuned multimodal tutor for art appreciation, is a design-and-development study; it reports benchmark comparisons, not learning gains [ref11, p. 1]. **Single system.**
- A 16-week quasi-experiment with 120 college students reports large gains in four digital competencies for an MLLM-supported platform, with effect sizes from 1.12 to 2.42, limited to one Chinese university [ref15, p. 1 and Conclusion]. **Single study.**
- A survey of LLMs for education organizes student assistance, teacher assistance, adaptive learning, and commercial tools, and lists datasets, risks, and open directions [ref12, p. 1]. **Survey.**

Implication: the field-level opportunity is established; our study cannot add a learning-effect claim without a student study.

## 4. Cross-paper tensions

| Tension | Position A | Position B | Resolution for this study |
|---|---|---|---|
| Can an LLM judge replace humans? | Output-based judges near human correlation on code translation and generation [2025-wang-llm-judge-se] | Even the best judge frequently misjudges code correctness and summaries [2025-crupi-llm-judge-code]; biases are systematic [ref19] | Use the judge as a screening and description tool, never as ground truth |
| Are generated exercises usable? | Majority novel and sensible; topics steerable [2022-sarsa-exercise-generation] | Few ready without edits; tests missing or faulty [2022-sarsa-exercise-generation, p. 13] | External gate (compile + fail-to-pass), not model self-report |
| Does pair work produce learning? | Cooperative learning has theoretical support and a CPS assessment framework built on team organization [ref23; ref24] | High and low performers differed little in discourse [2017-discourses-debugging-task]; no peer-peer debugging corpus with labels | Claim only that tasks contain cues, not that pairs learn |
| Are tests enough to validate code? | Fail-to-pass is the admission rule for SWE-bench [2024-jimenez-swebench] | Execution tests are necessary but not sufficient [2024-jimenez-swebench, Limitations]; student code often fails to compile [2017-yi-itsp-repair] | Report compile and pass counts; do not claim semantic correctness |
| Templates or LLMs? | Templates give control and difficulty modeling [ref04; ref08] | LLMs give novelty and steerability but need filtering [ref06; 2022-sarsa-exercise-generation] | LLM generation with a deterministic execution gate |
| Is the rubric valid? | SocioMathLLM's rubric was applied by five calibrated teachers [ref01] | No validation of our adapted rubric; cue presence is not behavior [2017-discourses-debugging-task; ref23] | Report scores as ordinal descriptions with explicit limits |

## 5. Operational definitions

These are the definitions the paper and code must use consistently.

- **Collaborative debugging task**: a C program with a planted or authentic defect, a failing test signal, and instruction for two students to locate and fix the defect together. Our generated artifact adds four labeled interaction cues.
- **Collaboration (debugging)**: joint fault localization; both partners contribute evidence about where the failure originates.
- **Cooperation (debugging)**: role split between driver and navigator, including who runs tests and who reads code.
- **Negotiation (debugging)**: disagreement about root cause or patch, followed by a decision.
- **Ideas sharing (debugging)**: explaining a hypothesis and justifying it with compiler output or code structure.
- **Fail-to-pass (our operational rule)**: both variants compile, and the buggy variant passes strictly fewer tests than the correct variant. This is weaker than SWE-bench's gold-patch rule [2024-jimenez-swebench, p. 2]; say so.
- **Judge score**: integer 1-5 per dimension from one model at temperature 0.7, with no published anchors. Ordinal, model-bound, not inter-rater reliable.
- **Item**: one ITSP program pair plus its statement and tests, identified by `Lab-<lab>-<problem>-<student>`.

## 6. What we cannot claim

1. That the generated tasks improve debugging skill or social interaction. No student study.
2. That the judge agrees with teachers. No human panel, no ICC.
3. That the four cues cause collaboration. Cue presence is measured, behavior is not.
4. That results generalize beyond 20 items, one seed, one model, one gateway.
5. That an item is semantically correct because its tests pass. No hidden tests, and 6 of 20 items fail even our weak rule.
6. That the pipeline beats zero-shot or a single prompt. No ablation.
7. That the framework is validated across models. One model only.
8. That the adaptation is distinct enough from other groups. The 20% overlap check was not run.

## 7. Evidence gaps

- No study evaluates LLM-generated collaborative debugging tasks. The nearest work is exercise generation [2022-sarsa-exercise-generation] and debugging benchmarks [2024-liu-debugbench; 2024-jimenez-swebench].
- No public corpus contains peer-peer debugging dialogue with social labels; the closest is chat-discourse analysis of 180 students [2017-discourses-debugging-task].
- No study measures whether four labeled cues in a task description change pair behavior.
- No validated rubric exists for debugging-specific social competencies.
- No benchmark pairs a buggy and correct program with an independent semantic oracle; tests are the only oracle.

## 8. Where each source belongs in the manuscript

| Manuscript part | Sources |
|---|---|
| Introduction | ref13, ref14, ref12, ref01, 2017-yi-itsp-repair |
| Related work: item generation | ref03, ref02, ref04, ref05, ref06, ref08, ref07 |
| Related work: LLM in education | ref10, ref11, ref12, ref13, ref14, ref15 |
| Related work: debugging and collaboration | 2017-yi-itsp-repair, 2024-liu-debugbench, 2024-jimenez-swebench, 2023-whalley-think-aloud-debugging, 2017-discourses-debugging-task, ref23, ref24, ref25 |
| Method: prompts | ref01, 2022-wei-chain-of-thought, 2023-beurer-kellner-lmql, ref16, ref17 |
| Method: validation | 2024-jimenez-swebench, 2017-yi-itsp-repair |
| Results | experiments/EXP-001, 2024-liu-debugbench for context |
| Discussion and limitations | 2025-wang-llm-judge-se, 2025-crupi-llm-judge-code, ref19, ref22, ref14 |
