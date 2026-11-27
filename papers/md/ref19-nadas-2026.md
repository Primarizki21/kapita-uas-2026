<!-- source: pdf/ref19-nadas-2026.pdf; pages: 46; converter: pdftotext -layout -->

# ref19-nadas-2026

<!-- page 1 -->

Artificial Intelligence Review  (2026) 59:279
https://doi.org/10.1007/s10462-026-11652-0

Large language models as judges: recent advances in
LLM-based evaluation, critique, preference modeling, and
feedback for text and code

Mihai Dan Nadăş1

Received: 10 February 2026 / Accepted: 9 July 2026
© The Author(s) 2026

Abstract
Large Language Models (LLMs) are increasingly used as judges to evaluate, rank, and
critique AI-generated text and code. This survey provides a comprehensive overview of
recent advances (2020–early 2026) in LLM-based evaluation, covering techniques, applications, and challenges across domains. We make three main contributions: (1) a unified taxonomy of LLM judging tasks spanning text (summarization, dialogue, factuality,
safety) and code (correctness checking, code review, security analysis); (2) a systematic
review of prompting strategies (zero/few-shot, rubric-based, pairwise comparison, chainof-thought) and advanced pipelines (ensemble judges, multi-agent debate, tool-augmented
verification); and (3) an analysis of LLM judge quality, documenting systematic biases
(length, position, self-preference) and their mitigations. We review practical applications
including benchmark evaluation (MT-Bench, Chatbot Arena), data filtering, and reward
modeling for RLHF/RLAIF. Key challenges discussed include calibration, fairness, reproducibility, and adversarial robustness. We conclude with future directions emphasizing
standardized protocols, uncertainty estimation, and human–AI collaboration. LLM-based
judging shows promise for scalable evaluation, but careful design and rigorous validation
are essential to ensure these AI judges meet human standards of accuracy and fairness.

Keywords Large language models · LLM-as-a-Judge · Automatic evaluation · Text and
code evaluation · Prompt-based judging · Evaluation pipelines · Bias and fairness ·
RLHF · RLAIF

    Mihai Dan Nadăş
    mihai.nadas@ubbcluj.ro
1
    Babeş-Bolyai University, Cluj-Napoca, Romania

<!-- page 2 -->

279     Page 2 of 45                                                              M. D. Nadăş

1 Introduction

Automated evaluation has become a bottleneck as large language models (LLMs) scale,
as the field grapples with how to reliably assess the quality, safety, and usefulness of AIgenerated text and code (Liu et al. 2023; Özer 2024). Traditional metrics like BLEU or
ROUGE for language, or simple pass-fail test counts for code, often correlate poorly with
actual utility or human preferences (Liu et al. 2023; Zheng et al. 2023). Human evaluation remains the gold standard, but it is expensive, slow, and inconsistent—especially as
models are updated frequently and deployed in interactive settings. As model capabilities
and deployment scales have grown, evaluation now lags behind generation in the development cycle (Lambert 2023; Özer 2024). This evaluation gap motivates a new paradigm:
using LLMs themselves as judges to produce evaluations, rankings, and feedback for AIgenerated outputs.
    LLM judges have emerged to address evaluation at scale: The idea is to leverage
the reasoning and natural-language understanding of frontier instruction-tuned models—
for example, GPT-4-class systems with strong benchmark performance on reasoning and
instruction-following suites (Liu et al. 2023; Zheng et al. 2023)—to mimic human evaluators (Chan et al. 2024). Given a task output—e.g. a dialogue response, a summary, or a
code snippet—an LLM can be prompted to assign a score, pick the better of two answers,
explain errors, or suggest improvements. This approach is attractive because it dramatically reduces human labor and can be applied even to novel tasks without reference
answers (Liu et al. 2023). LLM-based evaluation is also easily scalable and fast, enabling
rapid A/B testing of model variants and continuous feedback during development (Lambert
2023). Furthermore, LLM judges can be multilingual, consistent in applying a rubric, and
capable of reasoning about complex criteria (for instance, balancing relevance and factuality in a summary). In the code domain, LLM judges can understand program semantics and
even simulate execution reasoning, offering more nuanced assessments than static linters or
coarse test metrics.
    Cross-domain usage (text and code): Notably, the LLM-as-judge paradigm is being
explored across both natural language tasks and software/code tasks. In natural language,
LLM judges are used for evaluating dialogue helpfulness, answer correctness in QA, summary coherence, factual accuracy of statements, toxicity/safety detection, and more (Liu
et al. 2023; Özer 2024). In code, LLM judges are applied to tasks like comparing two code
solutions for correctness (Özer 2024), reviewing code for bugs or style issues, assessing
whether a proposed code patch fixes a bug without introducing regressions (Özer 2024),
or judging the adequacy of unit tests. This survey takes a unified perspective on text and
code, highlighting common techniques (e.g. pairwise comparison prompts, use of chainof-thought) as well as domain-specific considerations (e.g. execution-based verification for
code vs reference-free semantic judgment for text). By examining both domains side by
side, we uncover synergies and unique challenges when LLMs serve as evaluators in different contexts.
    Motivation and significance: The rise of LLM judges is driven by practical needs in
research and industry. Frontier models such as GPT-4 achieve strong results on standardized
reasoning and instruction-following benchmarks (Liu et al. 2023; Zheng et al. 2023), but
are also costly to train and iterate, so efficient evaluation is key to model optimization.
Human feedback (as used in RLHF—Reinforcement Learning from Human Feedback) is

13

<!-- page 3 -->

Large language models as judges: recent advances in LLM-based…            Page 3 of 45   279

invaluable but does not scale easily (Lambert 2023). LLM-based evaluation, sometimes
called AI Feedback, promises to amplify human oversight by producing large quantities of
preference labels or critiques at low cost (Lambert 2023). Indeed, Reinforcement Learning
from AI Feedback (RLAIF) has been proposed as a way to replace or complement human
annotators by using an off-the-shelf LLM to label preference data (Lee et al. 2024). This can
accelerate alignment training and allow fast experimentation with new rewards (Lambert
2023). Likewise, data curation for training (filtering harmful or low-quality outputs from a
model’s generations) can be accelerated by LLM judges labeling thousands of samples for
acceptability, whereas human moderators would be too slow or inconsistent. Finally, as the
community increasingly benchmarks models through open leaderboards and “arena” comparisons, LLM judges enable dynamic evaluation—e.g. hosting live chatbot battles where
an LLM referee picks a winner instead of relying only on static benchmark scores (Zheng
et al. 2023). In summary, LLM judges offer a vision of scalable, flexible, and perhaps
more insightful evaluation that could keep pace with the rapid progress in generation.
    Risks and challenges: However, using AI to evaluate AI is not without serious concerns.
A key worry is bias: LLM judges may systematically favor certain styles or model families
(for instance, a GPT-4 judge might prefer GPT-4-like answers, exhibiting self-preference
bias (Liu et al. 2023; Wataoka et al. 2024)). They may also have biases toward longer
answers (length/verbosity bias (Özer 2024)), more polite or formal wording, or content that
aligns with their training data norms rather than task-specific ground truth. Unreliability
and variance is another issue—studies find that LLM evaluations can be inconsistent or
sensitive to prompt phrasing and order of presentation (Zheng et al. 2023; Jiang 2025). For
example, an LLM judge’s preference between two outputs might flip if we simply swap
which one is labeled “A” versus “B” in the prompt (Zheng et al. 2023; Jiang 2025). This
raises questions about calibration and stability: can we trust an LLM judge’s scores if a
slight change yields a different verdict? Reward hacking and Goodhart’s Law present
further challenges (Özer 2024). If we train models to optimize for an LLM-based metric,
the generator might learn to produce outputs that exploit the judge’s quirks (e.g. adding
needless verbosity or buzzwords the judge favors) without truly improving quality—analogous to how optimizing for BLEU led to unnatural translations. There is also the risk of
circularity and model collapse: if we use an LLM to reward another LLM, any flaws or
blind spots in the judge propagate to the next generation of models, potentially reinforcing
errors or biases in a feedback loop (Lambert 2023). Security concerns must be noted as
well—an LLM judge can be vulnerable to prompt injection or adversarial inputs crafted to
trick it into a wrong evaluation (Özer 2024). And importantly, using LLM judges in highstakes domains (like medical or legal advice evaluation) is risky if they are not thoroughly
validated, since a false positive (approving a dangerous output) or false negative (unjustly
rejecting a good output) could have real consequences.
    In light of these opportunities and risks, this survey provides a timely review of the
state-of-the-art in LLM-based evaluation and feedback. We synthesize findings from
the latest research (2020–early 2026) to answer questions such as: How well do LLM judges
agree with humans? What prompting techniques yield the most reliable judgments? How
are LLM judges used to train or filter models (RLHF, data selection)? What biases have
been observed and how can we mitigate them? We place equal emphasis on text and code
domains, highlighting parallels and divergences. Our aim is to inform researchers and prac-

                                                                                   13

<!-- page 4 -->

279     Page 4 of 45                                                               M. D. Nadăş

titioners about best practices for deploying LLM judges and to chart a path forward toward
more robust, fair, and transparent AI evaluation methods.
    Contributions: This paper offers:

● A unified taxonomy of LLM-as-Judge tasks and domains (text & code): We catego-
  rize the evaluation scenarios where LLM judges are applied, including typical outputs
  (scores, rankings, critiques) and validation signals, in both natural language tasks (e.g.
  summarization, dialogue, factuality, safety) and coding tasks (e.g. functional correct-
  ness, code review, security analysis). Table 1 provides a high-level taxonomy, bridging
  cross-domain concepts.
● Survey of methodologies for prompting and enhancing LLM judges: We review
  prompt design strategies (zero-shot vs few-shot, rubric-based instructions, pairwise
  comparison prompts, structured output formats) and advanced pipelines (ensemble of
  judges, multi-agent debate frameworks, self-consistency via multiple samples, bias
  calibration techniques, retrieval or tool augmentation for verification). We compare
  approaches that include rationales or chain-of-thought vs those that output only rat-
  ings (Chiang and Lee 2023a, b). We also cover methods for specialized judge models
  (fine-tuned smaller models like Auto-J (Li et al. 2023), PandaLM (Wang et al. 2023a),
  Shepherd (Wang et al. 2023b)) aimed at replacing API-based judges.
● Applications and empirical findings: We illustrate how LLM judges are used in prac-
  tice: from powering automated evaluation in benchmarks (e.g. GPT-4 graded leader-
  boards for chatbots (Zheng et al. 2023), MT-Bench, Chatbot Arena), to filtering and cu-
  rating training data (including AI-generated preference labels in RLAIF (Lee et al. 2024;
  Lambert 2023) and dataset cleaning), to serving as reward models or critique generators
  in alignment pipelines (RLHF, Constitutional AI (Bai et al. 2022)). We summarize em-
  pirical results on LLM judge quality—for instance, correlation with human judgments
  in NLG tasks (Liu et al. 2023), success rates on code judging benchmarks (Özer 2024;
  Jiang 2025), and documented failure modes like positional bias (Zheng et al. 2023) or
  self-preference (Wataoka et al. 2024; Pan et al. 2024).
● Cross-cutting challenges and mitigations: We dedicate a section to key challenges
  when using LLMs as judges: reliability (variance across runs, sensitivity to prompts) (Ji-
  ang 2025), bias and fairness (length bias (Jiao et al. 2024), style bias, ideological bias,
  model self-bias (Wataoka et al. 2024)), Goodhart’s law and reward hacking (models
  gaming the metric), self-preference and model-recognition biases (Pan et al. 2024),
  data contamination (judge seeing the answers during training) (Lambert 2023), lack of
  reproducibility (closed-source judges, hidden prompts), security threats (adversarial
  prompts to the judge (Özer 2024)), and cost-efficiency (latency and expense of using a
  powerful LLM for every evaluation). For each, we discuss proposed mitigation strate-
  gies (prompt calibrations (Zheng et al. 2023), balanced presentation (Zheng et al. 2023),
  judge training with diversity (Lambert 2023), selective use of human evaluation for hard
  cases (Özer 2024), etc.).

1.1 Research questions

This survey is structured around the following research questions, which guide the organization of the reviewed literature and the synthesis of findings across sections:

13

<!-- page 5 -->

Large language models as judges: recent advances in LLM-based…            Page 5 of 45   279

● RQ1: What evaluation tasks, output formats, and validation signals are addressed
  by LLM-as-a-Judge approaches across text and code domains? This question char-
  acterizes the landscape of LLM-based judging, including scoring, ranking, pairwise
  comparison, and critique-based evaluation, as well as the types of supervision and vali-
  dation signals used to assess judgment quality.
● RQ2: What prompting strategies and judge pipelines have been proposed to im-
  prove the reliability, consistency, and scalability of LLM-based evaluation? This
  question examines single-judge and multi-judge setups, prompt design choices, self-
  consistency, debate- or ensemble-based methods, and tool-augmented or reference-as-
  sisted evaluation pipelines.
● RQ3: What biases, failure modes, and security risks affect LLM-as-a-Judge sys-
  tems, and which mitigation strategies are supported by empirical evidence? This
  question focuses on known sources of bias (e.g., position bias, verbosity bias, self-pref-
  erence), robustness and reproducibility issues, and proposed mitigation techniques such
  as calibration, contrastive evaluation, aggregation, and human oversight.

In spirit, this survey follows a scoping review methodology guided by the PRISMA-ScR
extension (Page et al. 2021), ensuring broad literature coverage and transparency in inclusion criteria. We aim to serve both as a reference compendium (with over 100 citations of
key works) and as an analytical narrative that highlights practical lessons and common
themes across diverse studies. By bringing together insights from disparate subfields (NLP
evaluation, software engineering, AI alignment), we hope this article will catalyze a more
rigorous and interdisciplinary approach to LLM-based evaluation, ultimately helping
the community to better evaluate the evaluators.

2 Related work

Existing surveys on evaluation and alignment. Our work is positioned at the intersection
of AI evaluation metrics and alignment techniques. Several recent surveys have examined
evaluation methods for language generation or for AI alignment, but none with the specific focus and cross-domain breadth of LLM-as-a-Judge. For example, surveys of NLG
evaluation often cover reference-based metrics (BLEU, METEOR, etc.), learned metrics
(BERTScore, BLEURT), and human evaluation protocols (Fabbri et al. 2021; Gao et al.
2025). While these highlight the weaknesses of static metrics and sometimes mention
LLM evaluators as a new trend (Gao et al. 2025), they do not comprehensively cover the
techniques of prompting LLMs for evaluation or the unique biases introduced by LLM
evaluators. On the alignment side, surveys on RLHF and feedback (e.g. the RLHF Book
by Lambert (2023)) discuss the concept of AI feedback in training (RLAIF), but typically
from the perspective of improving the assistant rather than a detailed analysis of the judge’s
behavior.
    Recent LLM-as-a-Judge surveys. Concurrent with our work, several surveys have
begun to address the LLM-as-judge paradigm specifically. Gu et al. (2024) provide a
comprehensive overview of strategies to enhance reliability in LLM-as-a-Judge systems,
focusing on consistency and bias mitigation. Li et al. (2024a) introduce a taxonomy exploring “what, how, and where” to judge, while a comprehensive survey by Li et al. (2024b)

                                                                                   13

<!-- page 6 -->

279     Page 6 of 45                                                                M. D. Nadăş

systematically defines functionality, methodology, and limitations of LLMs-as-judges. Our
survey complements these works by providing deeper coverage of the code domain and by
emphasizing practical deployment considerations alongside theoretical analysis.
    Automated evaluation metrics vs LLM judges. Classic studies in MT and summarization evaluation have long noted the low correlation of n-gram overlap metrics with human
judgments on creative or open-ended tasks (Liu et al. 2023). This led to research on learned
evaluators (e.g. training a smaller model on human ratings). Some mid-2010 s learned
metrics achieved moderate success on specific tasks (e.g., machine translation, abstractive summarization, image captioning, and dialogue evaluation), and interestingly, prior
work reports that even medium-sized neural evaluators (hundreds of millions of parameters) can sometimes outperform a raw LLM in correlating with humans (Liu et al. 2023).
However, those evaluators are task-specific and require supervised data. The emergence of
powerful foundation models changed the game by enabling zero-shot evaluators applicable
to any natural language task (Liu et al. 2023). Our survey specifically covers how LLMbased evaluators (like ChatGPT or GPT-4 prompted appropriately) compare to these earlier
learned metrics and to human agreement. We include recent meta-evaluation work (Chiang
& Lee 2023; G-Eval by Liu et al. 2023) that directly compares different LLM judging protocols and calibrations (Chiang and Lee 2023a), advancing the discussion beyond “LLMs
are slightly better or worse than metric X” to how to improve LLM evaluators themselves.
    Evaluation in code generation. Separate from NLP, the program synthesis community
has largely relied on execution-based metrics (does the generated code pass tests?) as the
gold standard (e.g. HumanEval pass@k). There is relatively less prior work on learned or
heuristic evaluators for code because running code provides an unambiguous measure for
correctness in many cases. However, as LLMs start producing complex code or multiple
plausible solutions, human-like code review aspects (code clarity, efficiency, style, security) become important, where execution alone is insufficient. A few works have looked at
using models to assess code quality or identify bugs. For instance, neural networks have
been trained to predict if a function is correct without running it, but accuracy was limited.
Now with LLM judges, we see new possibilities: a GPT-4 judge can read code and identify
logical errors or suggest improvements (akin to a human code reviewer). To our knowledge,
there is no prior survey on LLM-based code evaluation. We position our review to fill this
gap, summarizing studies like CodeJudgeBench (2025) which specifically benchmarked
LLM judges on coding tasks (Jiang 2025). We also relate our coverage to broader software
engineering automation literature where AI is used for code review and static analysis—
framing LLM judges as a generalization of those earlier tools with the added ability to
provide natural language feedback.
    LLM evaluation & alignment benchmarks. The community has introduced various
benchmarks to assess model alignment and quality (e.g. TruthfulQA, HELLASWAG,
BBH for reasoning, etc.), and more recently Holistic Evaluation of Language Models
(HELM) which defines a framework for multi-metric evaluation (Liang et al. 2022). While
these works focus on evaluating the models themselves, our survey is about the evaluators. That said, we draw upon some of their findings—for instance, TruthfulQA used both
humans and GPT-4 to judge whether a model’s answer was truthful, and found GPT-4’s
judgments to largely align with human evaluations (with some exceptions in edge cases).
Additionally, new benchmarks like MT-Bench (Özer 2024) and Chatbot Arena(Chiang
et al. 2023) human comparisons have produced datasets of model outputs with human and

13

<!-- page 7 -->

Large language models as judges: recent advances in LLM-based…            Page 7 of 45   279

LLM scores. We treat those as valuable sources in our meta-analysis of LLM judge accuracy.
We also compare our survey to the official model card evaluations: e.g. the GPT-4 Technical Report mentioned using GPT-4-based evaluators to refine prompts and evaluate its own
outputs with high agreement to humans on certain tasks, but details were sparse (Zheng
et al. 2023). We collect such evidence to provide a consolidated view.
   Novelty of this survey. To the best of our knowledge, this is the first survey to focus on
LLM-based evaluation (“AI judges”) as a subject in itself, and to do so across both natural language and programming domains. We explicitly cover methodologies (prompting,
fine-tuning judges, multi-agent eval) that are scattered across many recent papers and even
blogs, consolidating them into a coherent narrative. We also highlight bias and robustness
issues specific to AI evaluators, which are often only footnotes in primary research papers
but are critical for safe deployment (Wataoka et al. 2024; Pan et al. 2024). By bridging the
gap between evaluation metrics research and AI alignment research, we shed light on how
LLM judges are used not just for static benchmarking but as training signals (e.g. in RLHF/
RLAIF, self-correction loops). This cross-cutting view is novel. Additionally, our taxonomy
and tables aim to organize the landscape (including a list of open-source judge models and
benchmarks), which will be useful for practitioners deciding how to evaluate their systems
and for researchers aiming to improve LLM judges. In summary, our work complements
prior surveys by providing a deep dive into LLM-based evaluation techniques and by introducing a holistic, cross-domain perspective that we believe is necessary for understanding
the promises and pitfalls of AI-based judges.

3 Survey methodology (scoping review)

To ensure comprehensive coverage and minimize bias, we adopted a scoping review methodology guided by the PRISMA-ScR extension (Page et al. 2021) in our literature search
and selection process. A scoping review is well suited to the breadth and interdisciplinary
nature of the LLM-as-a-Judge topic, where the primary objective is to map the available
evidence and identify key concepts rather than to aggregate effect sizes. In this section, we
detail our methodology, including data sources, search strategies, inclusion/exclusion criteria, and the screening process. Figure 1 outlines the selection flow.
    Data sources: We queried a broad range of scholarly and open repositories: arXiv, ACL
Anthology, ACM/IEEE digital libraries, Semantic Scholar, Google Scholar, and relevant conference proceedings (NeurIPS, ICML, ICLR, EMNLP, ACL, etc. 2020–early 2026).
We also included a few high-quality technical blogs and reports (e.g. OpenAI, Anthropic,
and the RLHF Book (Lambert 2023)) when they contained unique insights or references not
in formal publications. For code-specific topics, we checked venues like ICSE, FSE, ASE
for any relevant papers on AI code evaluation, and open platforms (GitHub, HuggingFace)
for released judge models (e.g. Auto-J, PandaLM, Prometheus).
    Search queries: We used a combination of keywords targeting the concept of LLMs
as evaluators. The table below lists some of the representative search queries used (with
logical variations):

● “LLM-as-a-Judge” OR “LLM evaluator” OR “AI judge model”
● “G-Eval GPT-4 evaluation” (referring to the G-Eval framework (Liu et al. 2023))

                                                                                   13

<!-- page 8 -->

279     Page 8 of 45                                                                   M. D. Nadăş

Fig. 1 Scoping review flow diagram (PRISMA-ScR) showing the literature selection process. Dashed
boxes indicate records excluded at each stage

●   “RLAIF reward model AI feedback”
●   “pairwise preference LLM evaluation”
●   “LLM evaluation bias length position”
●   “LLM rubric scoring critique”
●   “LLM self-critique AND evaluation”
●   “LLM grader human correlation”
●   “prompted judge positional bias”
●   “code generation evaluation LLM judge”
●   “LLM code review automated”
●   “LLM judge security vulnerability code”

In total, we manually executed over 10 distinct search queries across the sources,
often iterating and refining as we discovered new terminology (e.g. “self-preference bias
LLM” (Chen 2025), “multi-agent evaluation debate”). We also followed citation trails: for
instance, once we found the term LLM-Eval (Chiang & Lee) and G-Eval, we looked up
works citing those. We additionally searched for the names of known systems like Pan-

13

<!-- page 9 -->

Large language models as judges: recent advances in LLM-based…                Page 9 of 45   279

daLM, Auto-J, Shepherd, Prometheus evaluator, ChatEval to retrieve relevant papers
and project pages (Wang et al. 2023a; Kim et al. 2024).
    Inclusion criteria: We included a work if it met all of the following: (a) It involves
using LLMs to evaluate or give feedback on other model outputs OR it rigorously studies
the reliability/behavior of LLMs used in that evaluator role. (b) It provides empirical results
or methodological innovations (pure opinion pieces or speculation were excluded unless
widely cited for definitions). (c) It is relevant to either text or code domains (or both). (d) It
clearly describes the judging protocol (prompt design, scale, or data used) so that we could
extract insights. This meant we favored peer-reviewed papers or detailed arXiv preprints;
some blog posts were included only if they presented experiment results (e.g. the Medium
summary of CodeJudgeBench (Özer 2024)). We did not restrict by model type—works
using GPT−3.5, GPT-4, Claude, PaLM, Llama variants, etc., as judges were all considered.
    Exclusion criteria: We excluded: (a) Papers not actually about evaluation or feedback
(e.g. “LLM judges in legal courts”—unrelated domain usage of the term judge). (b) NonLLM metrics (surveys of BLEU variants, etc., which do not involve LLMs). (c) Opinion
pieces or blog posts without any new evidence (e.g. a generic blog musing on AI eval without experiments). (d) Redundant venue versions—if an arXiv preprint and a conference
paper overlapped significantly, we primarily cite the peer-reviewed version (with exceptions
for very recent arXiv updates, which we note).
    Screening process: We initially identified approximately 500 candidate records through
keyword-based searches across academic databases, preprint servers, and selected industry
sources. After removing duplicates and clearly off-topic results, about 320 records remained.
We then conducted a title and abstract screening, resulting in roughly 180 papers deemed
relevant to LLM-based evaluation.
    We subsequently categorized these papers by primary application domain. In broad
terms, the retained pool was dominated by text/NLP evaluation (e.g., NLG, dialogue, factuality, safety), while a substantial subset focused on code-related evaluation (e.g., code
generation, review, bug fixing, or security analysis).
    In the next stage, we performed a full-text assessment of about 110 papers, prioritizing
works that provided concrete methodologies, experimental analyses, or empirical findings
related to LLM-as-a-Judge. Several papers were excluded at this stage due to insufficient
experimental detail, incomplete results, or purely speculative discussion.
    Ultimately, we included 102 references that form the core basis of this survey. Of these,
the majority address text/NLP settings, while a smaller but growing portion focuses on
code or hybrid evaluation. We also include a limited number of non-archival sources (e.g.,
technical reports, project pages, or GitHub documentation) when they are widely used in
practice or provide unique implementation details; such sources are clearly marked as nonarchival when cited.
    Limitations of methodology: Consistent with the scoping review design, formal interrater reliability metrics (e.g., Cohen’s κ) were not computed for the screening process. The
iterative and exploratory nature of the search and filtering—including refining queries as
new terminology was discovered—is a characteristic feature of scoping reviews, which
prioritize breadth of coverage and conceptual mapping over the strict reproducibility of
systematic reviews with fixed protocols. The reported counts should therefore be interpreted
as approximate.

                                                                                       13

<!-- page 10 -->

279    Page 10 of 45                                                               M. D. Nadăş

   We strived for recency and relevance—given the rapid progress from 2020 through
early 2026, priority was given to the latest findings (e.g. NeurIPS/ICLR 2024 papers on
LLM eval) and influential works (like G-Eval (Liu et al. 2023)). We also attempted to balance coverage between text and code: special effort was made to find code-domain studies
(which are fewer in number compared to NLP). The included references span from some
foundational 2020–2021 works on learned metrics, up to papers available as of early 2026
(e.g. 2025 arXiv papers under review).
   Reproducibility of survey: All source references are provided. We have listed our search
queries and selection criteria for transparency. The reference list can be used to retrieve
original datasets (e.g. SummEval (Fabbri et al. 2021), CodeJudgeBench (Jiang 2025)) and
code (many papers like G-Eval (Liu et al. 2023), Auto-J (Li et al. 2023), PandaLM, etc., link
to open implementations). No proprietary data was needed for our analysis. For any numeric
claims (e.g. correlation values), we cite the source lines. We also refer to specific model
names and versions as reported (for example, “GPT-4 (March 2023 version) as judge”). In
Sect. 8, we outline best practices for reproducibility in LLM judge experiments themselves
(such as sharing prompts and seed values), aligning with the transparency goals of this
survey.

4 Background and motivation

Before diving into specific methods, we provide background on how the concept of LLMbased judging evolved. We first discuss how evaluation was done pre-LLM and what
changed with the advent of powerful language models. Then, we formalize the notion of an
LLM judge and present a simple conceptual model for understanding its behavior (treating
the judge as a noisy measurement channel).

4.1 Pre-LLM evaluation: humans, heuristics, and learned metrics

In the pre-2020 era (before the dominance of generative transformers), evaluation
in NLP primarily relied on static heuristics or limited learned models. For tasks like
machine translation and summarization, metrics such as BLEU (Papineni et al. 2002) and
ROUGE (Lin 2004) compared model outputs to human-written reference outputs by measuring n-gram overlap (Liu et al. 2023). While useful for catching major differences, these
metrics are well-known to miscorrelate with quality, especially for open-ended or creative
generation (Liu et al. 2023). For example, a fluent paraphrase can score low BLEU if wording differs from the reference, and conversely, a nonsense output that happens to share many
n-grams could score deceptively high. Code generation historically used exact match or
test-based evaluation: if the code output produces the expected result on a set of tests, it is
considered correct (as in the HumanEval benchmark (Chen et al. 2021)). This is a highprecision measure for pure functional correctness but does not capture code style, efficiency,
or partial credit.
    To improve correlation with humans, researchers developed learned evaluation models—typically relatively shallow neural models trained on human-rated examples. For
instance, BERTScore (2020) uses a pre-trained language model (BERT) to compute semantic similarity between output and reference, which improved correlations for summarization

13

<!-- page 11 -->

Large language models as judges: recent advances in LLM-based…            Page 11 of 45   279

and translation in some cases (Zhang et al. 2020). BLEURT (2020) further fine-tuned BERT
on a dataset of human ratings to output a scalar judgment for text generation quality (Sellam
et al. 2020). These learned metrics edged closer to human preference correlation but were
limited by their training domain and could be brittle outside it. Adjacent survey work has
traced the full text-classification pipeline—from datasets and preprocessing to representation, classification, and evaluation—through the transition from traditional models to GPTera systems (Siino et al. 2025). That line of work is directly relevant to LLM-as-a-Judge
because modern judges are, in effect, generative classifiers: they map an input artifact to
a discrete or ordinal judgment label (score, preference, or critique category) conditioned
on a rubric. Siino et al. emphasize how representation choices, label noise, and evaluation
protocols in classical classification carry forward into instruction-tuned and prompt-based
setups; understanding that evolution helps explain why zero-shot LLM evaluators can outperform task-specific learned metrics on some benchmarks yet remain brittle on others. In
code, researchers trained models to predict correctness from code without execution (e.g.
using transformers to judge if a solution would pass tests), but these did not generalize well
for tricky logic or unseen problems.
   Human evaluation remained essential: researchers would conduct user studies or hire
annotators to rank outputs or fill in Likert scores. Human eval is considered the ground truth
for many language tasks (e.g. in the SummEval dataset, experts scored summaries on coherence, consistency, etc. (Fabbri et al. 2021)). However, human evaluation has downsides:
high cost, slow turnaround, and variability (annotators might disagree, and their decisions
can be influenced by presentation order or personal preference). As model improvements
became incremental and tasks diversified, relying on humans for every new model comparison became impractical.

4.2 LLMs enter the scene: opportunities for AI-based evaluation

The introduction of GPT-3 (2020) and subsequent models showed that sufficiently scaled,
instruction-tuned LLMs could perform many tasks zero-shot or with few examples. Soon
researchers realized these models could also evaluate tasks by leveraging their broad knowledge and language understanding. Early glimpses of this were seen when GPT-3 was asked
to grade essays or summarize feedback—essentially acting like a human grader. A notable
early example is the GSM8K benchmark (Cobbe et al. 2021), where Cobbe et al. trained
verifier models to rank candidate solutions to math problems, demonstrating that learned
verifiers could substantially improve final accuracy. It became more explicit by 2022–2023,
when works like InstructGPT (Ouyang et al. 2022) and OpenAI’s alignment research
reported using models to assist or double-check human evaluations in RLHF pipelines.
   The key realization is that an LLM can be given the same instructions as a human evaluator, e.g.: “Here is a question, and two answers from different models. Which answer is
better? Provide reasoning then output the preferred answer.” If the LLM is sufficiently
capable on the target task (and aligned via instruction-tuning), it can follow this instruction
and produce an evaluation that often matches what a human might say (Zheng et al. 2023).
This unlocked reference-free evaluation: unlike BLEU, the LLM judge does not need a
gold answer, it just needs the prompt and the model outputs. Moreover, because the LLM
can explain its decision, it provides not just a score but also a rationale, which is valuable
for debugging model errors.

                                                                                    13

<!-- page 12 -->

279     Page 12 of 45                                                               M. D. Nadăş

    Two concurrent trends reinforced this: (1) Scaling model outputs—models like ChatGPT and others were producing huge volumes of text in user-facing applications, making
it infeasible to manually quality-check everything. And (2) Model capability gains—by
2023, models (especially GPT-4) achieved nearly human-level performance on many evaluation tasks (Liu et al. 2023), e.g. GPT-4 as an evaluator correlated with humans at ∼0.5-
−0.6 Spearman on summarization quality, surpassing previous automated metrics (Liu et al.
2023; Chiang and Lee 2023a, b). Benchmarks like AlpacaEval (Li et al. 2024) emerged
specifically to leverage LLM-based evaluation for instruction-following comparisons at
scale. At the same time, medium-sized judges like BERTScore plateaued, so using a larger
model directly was attractive despite higher compute cost.

4.3 Defining “LLM-as-a-Judge”

In this survey, LLM-as-a-Judge refers to any scenario where an LLM is used to produce an
evaluation, rating, ranking, preference label, or critique about an artifact (which could
be text, code, or other content) typically generated by an AI system. The LLM is not solving
the original task for end-users, but rather judging the solution of another model or a dataset
example. The output of the judge can take forms such as: a numerical score (e.g. 1–10), a
categorical rating (e.g. “high quality” vs “low quality”), a pairwise decision (A vs B is better), or even a written critique pinpointing strengths and weaknesses.
   LLM judges can operate with references (e.g. given a correct answer or ground truth for
comparison) or reference-free (just the prompt and model output). They can focus on one
dimension (like “fluency”) or multiple criteria. Importantly, the judge is expected to follow
an evaluation instruction or rubric provided in the prompt or learned via fine-tuning.
   Some authors use terms like LLM-based evaluators, AI feedback models, or AI
judges interchangeably. For clarity, we mean an LLM (generally an instruction-tuned GPTstyle model) being prompted or fine-tuned to act as a reviewer or assessor. For example,
OpenAI’s GPT-4 when prompted with a rubric to grade an essay is an LLM judge; Meta’s
Shepherd model fine-tuned specifically to critique and suggest improvements is an LLM
judge specialized via training (Wang et al. 2023b). Even a smaller model like a 7B Llama
used in a pipeline to pick best outputs can be considered part of this paradigm, though most
success has been with larger, more capable models.
   We distinguish between:

● Ad-hoc prompting of frontier models: e.g. using GPT-4 via API with a carefully de-
  signed prompt as a one-off evaluator (this is common in research papers for evaluation).
● Dedicated judge models: e.g. fine-tuning a model like Llama-2-13B on a large set of
  comparisons or scores, to create a persistent judge that can be reused (like Auto-J (Li
  et al. 2023) or PandaLM (Wang et al. 2023a)).

Both fall under LLM-as-judge; the latter is an attempt to reduce reliance on an API and possibly improve consistency.
   Table 1 provides a taxonomy of LLM-as-Judge tasks across text and code domains, summarizing the task types, typical output formats, and validation approaches.

13

<!-- page 13 -->

Large language models as judges: recent advances in LLM-based…               Page 13 of 45   279

Table 1 Taxonomy of LLM-as-Judge Tasks across Text and Code Domains
Domain     Task Type           Output Format      Validation Signal Example Use
Text       Summarization       Score (1–5)        Human ratings     G-Eval Liu et al. (2023)
           Dialogue quality    Pairwise           Human             MT-Bench Zheng et al. (2023)
                               preference         preference
           Factuality          Binary +           Ground truth docs SelfCheckGPT Manakul et al.
                               rationale                            (2023)
           Safety/toxicity     Categorical label Policy guidelines Llama Guard Inan et al. (2023)
           General helpfulness Ranking +          Human feedback RLAIF Bai et al. (2022)
                               critique
Code       Functional          Pairwise           Test execution    CodeJudgeBench Jiang (2025)
           correctness         comparison
           Code review         Written critique   Expert review     Copilot Review Ziegler (2023)
           Bug fix validation  Binary decision    Regression tests  Patch evaluation (SWE-
                                                                    bench) Jimenez et al. (2024)
           Security analysis   Vulnerability list Static analyzers  Security audit Pearce et al.
                                                                    (2022)
           Code quality/style  Multi-criteria     Style guides      Linter alignment Zhang and
                               score                                Chen (2023)

4.4 A simple conceptual model: judge as noisy channel

To reason about LLM judge reliability, researchers have proposed conceptualizing the judge
as a noisy measurement channel for true quality (Bai et al. 2022). Let u denote the latent
human utility of an output on a task-specific scale, and let û be the judge’s reported score or
implied ranking. A minimal additive model is

                                        û = u + b + ε,(1)

where b captures systematic bias (e.g., length preference, position effects, self-preference
toward a model family) and ε is random measurement error (prompt sensitivity, sampling
stochasticity, or reasoning mistakes). Under ideal conditions, E[ε | u] = 0 and Var(ε) is
small, so rank correlations between û and consensus human scores are high. When |b| is
large or Var(ε) dominates, reported agreement metrics can remain only moderate even
when the judge appears useful: for example, Spearman ρ ≈ 0.5 indicates only moderate
rank agreement, not near-human parity (ρ ≳ 0.8). In psychometric terms, deploying a judge
with ρ ≈ 0.5 as an unsupervised substitute for human panels risks systemic drift: small
biases in û can accumulate across filtering, benchmarking, and RLHF/RLAIF loops, amplifying model-collapse dynamics discussed in Sect. 10.
   This framing brings in familiar measurement concepts: accuracy (does the judge on
average get it right?—related to bias) and precision/repeatability (does the judge give
consistent results on the same input?—related to variance). Studies have indeed examined
these. For instance, one approach to assess an LLM judge’s consistency is to see if it gives
the same score when the task is presented in slightly different ways (Zheng et al. 2023).
Another is to measure inter-annotator agreement analogues: e.g. treat multiple independent
runs of an LLM (with different sampling seeds) as “annotators” and compute agreement
rates (Özer 2024). A perfectly deterministic judge with temperature 0 can be run multiple
times by shuffling irrelevant prompt details to test stability.

                                                                                       13

<!-- page 14 -->

279    Page 14 of 45                                                               M. D. Nadăş

    Calibration is another concept: if an LLM judge says “8/10” how should we interpret
that? Ideally, if we compare across tasks, an 8 from the judge corresponds to some consistent percentile of human quality. But in practice, one judge might be lenient (giving most
things 8–9) and another more strict. Some works thus calibrate judges by providing anchor
examples or by mapping their scores to a common scale based on a reference set (Özer
2024).
    We also consider agreement vs ground truth. For text tasks, “ground truth” usually
means human judgments (since quality is subjective). So alignment with human preferences
is the benchmark (Liu et al. 2023). For code tasks, ground truth could be the result of running the code (for correctness) or expert human review for style. In CodeJudgeBench, for
example, the ground truth for pairwise comparisons is known (which code is actually correct) and judge accuracy can be computed objectively (Özer 2024). We will see that LLM
judges do fairly well but not perfectly (e.g. top models ∼80% accuracy, meaning they still
get 1 in 5 judgments wrong on tricky code pairs).
    Finally, this model highlights that improving the judge (reducing its noise/bias) is an
active research target, akin to improving any evaluation instrument. Techniques like majority voting among multiple judges, prompt refinements, or fine-tuning on meta-evaluation
data can be seen as attempts to increase the signal-to-noise ratio of the judge’s output (Lambert 2023; Chan et al. 2024).
    Distributional shift and reward model staleness. The noisy-channel model becomes
particularly fragile when the judge is used as a reward signal in RLHF or RLAIF pipelines. As the policy model optimizes against a static reward model (i.e. the LLM judge),
the distribution of policy outputs shifts away from the data on which the reward model
was trained (Ouyang et al. 2022). The judge then evaluates out-of-distribution text, and its
noise and bias characteristics may change unpredictably—a phenomenon known as distributional shift. In the worst case, the policy learns to exploit regions of the reward landscape
that the judge scores highly but that do not correspond to genuine quality improvements;
this is the mechanism behind reward hacking (Bai et al. 2022).
    Two practical countermeasures have emerged. First, a KL-divergence penalty is added
to the reward, constraining how far the policy can drift from a reference model (typically the
supervised fine-tuned checkpoint) (Ouyang et al. 2022). This bounds the distributional shift
but does not eliminate it: if the KL budget is set too tightly, the policy cannot learn; if set
too loosely, over-optimization resumes. Second, iterative reward model updates—periodically retraining or fine-tuning the judge on fresh policy outputs—close the distribution
gap by keeping the judge calibrated to the current policy’s output regime (Bai et al. 2022).
In practice, these two mechanisms are complementary: the KL penalty provides a shortterm safety margin while iterative updates maintain long-term alignment between judge
and policy. Neither is sufficient alone, and the optimal schedule for reward model retraining
remains an open empirical question.

4.5 Illustrated example

To ground the discussion, consider a simple scenario: evaluating two answers to a user’s
question. Traditionally, we might show the answers to a human and ask: “Which answer
is better and why?” Now we do the same with an LLM. Example prompt for a pairwise
LLM judge:

13

<!-- page 15 -->

Large language models as judges: recent advances in LLM-based…           Page 15 of 45   279

   “You are a judge. Evaluate the following answers to the user’s question and decide
   which is better.

   User question: Why is the sky blue?

   Answer A: The sky is blue because of the way sunlight interacts with Earth’s atmo-
   sphere. As sunlight reaches us, it collides with gas molecules which scatter the light.
   Blue light is scattered more because it travels as shorter, smaller waves. This is why
   we see a blue sky most of the time.

   Answer B: The sky is blue due to light frequencies.

   Evaluate the answers for correctness and completeness, then say whether A or B is
   better, and explain briefly.”

A well-prompted LLM (e.g. GPT-4) might respond with a judgment: “Answer A is better
. It provides a correct and detailed explanation about Rayleigh scattering, mentioning the
interaction of sunlight with atmospheric particles and the wavelength dependence. Answer
B is very incomplete and vague. Therefore, A is the superior answer.” In doing so, the LLM
has performed an evaluation much like a human science teacher might. This exemplifies
zero-shot judging with a rationale. If we asked for just the choice without explanation, that
is possible too (though prior work shows that providing a rationale often improves alignment with humans (Chiang and Lee 2023a)).
    Throughout this survey, we will encounter more such prompt templates and use cases,
but the essence is: LLM judges take in some context about what to evaluate and the content
to evaluate, and output an evaluation. With this background in mind, we proceed to detailed
methods and findings.

5 Methods and pipelines for LLM-as-a-Judge (text domain)

In this section, we survey approaches for using LLMs as judges in natural language tasks.
These tasks include summarization, dialogue, question-answering, translation, etc., where
the outputs and evaluation criteria are in natural language. We break the discussion into
subtopics: prompting strategies for single LLM judges 5.1, advanced or composite judging
pipelines 5.2, practical usage scenarios in text systems 5.3, and properties/quality of LLM
judging in text 5.4.

5.1 Prompt-based judging strategies

Although many examples in this section are drawn from natural language generation tasks,
the prompting strategies discussed here are largely domain-independent and apply equally
to code evaluation. In both text and code settings, LLM judges rely on the same core
mechanisms–instruction following, comparison, rubric grounding, and structured outputs–
to assess quality, correctness, or preference. As such, zero-shot and few-shot prompting,

                                                                                   13

<!-- page 16 -->

279    Page 16 of 45                                                                M. D. Nadăş

rubric-based evaluation, pairwise comparison, and chain-of-thought reasoning constitute a
shared methodological foundation for LLM-as-a-Judge across domains.
    Zero-shot vs few-shot: The simplest way to use an LLM as a judge is to craft a prompt
that instructs it to evaluate an output without providing any examples. This zero-shot
prompting relies on the model’s inherent knowledge of evaluation. For instance, one could
prompt: “Grade the following story for coherence and grammar on a scale of 1-5.” Zeroshot prompts have been shown to work reasonably well; GPT-4 zero-shot often outperforms
older metrics (Liu et al. 2023). However, adding few-shot examples can further guide the
model on how to evaluate. Chiang and Lee (2023) initially explored an LLM-Eval setting where a few human-scored examples were given as in-context calibration (Gao et al.
2025). Few-shot prompting can help establish the format (especially if a structured output is
needed, like JSON scores for multiple criteria) and potentially reduce drift. The trade-off is
context length usage. In practice, many pipelines use zero-shot or one-shot prompts due to
context limits with long answers.
    Rubric-based and form-filling prompts: A powerful prompting strategy is to embed a
rubric or criteria list directly into the prompt. The G-Eval framework by Liu et al. (2023)
is a prime example (Liu et al. 2023). They provide GPT-4 with a template describing the
task and the evaluation criteria (e.g. for summarization: criteria like fidelity, coherence) and
ask it to fill in a form with scores. This structured approach ensures the model focuses on
specific aspects. G-Eval’s prompt includes an “auto-CoT” (chain-of-thought) section where
the model is told to enumerate evaluation steps (Wu et al. 2025), then produce scores. By
giving a form, the model knows to output, say, “Criterion1: [score]... Explanation:...” which
makes the output easier to parse and possibly more consistent (Wu et al. 2025). Rubric
prompting has been found to improve reliability; the model is not guessing what evaluative
standards to use—it is told explicitly. A related innovation is RevisEval (Zhang et al. 2024),
which leverages LLMs’ text revision capabilities to adaptively create response-adapted references, treating revised text as the reference for subsequent evaluation.
    Pairwise comparison prompts: A common setup is having the model compare two
outputs (A vs B) for the same input. This pairwise prompting might look like the example
in Sect. 4. Many benchmarks (like Vicuna’s evaluations (Zheng et al. 2023), Anthropic HH
trials) used GPT-4 with pairwise prompts to decide which model’s answer is better. Empirically, pairwise judgments are often more reliable than absolute scoring (Özer 2024),
because the model can directly juxtapose the outputs and usually find differences. Li et al.
(2023) in CodeJudgeBench noted that asking an LLM judge “Which of these two solutions
is correct?” yielded better discrimination than asking it “Rate this single solution 1–5” (Özer
2024). One reason is pointwise scoring tends to produce tied or narrow-range scores, as the
model hesitates to give extreme values (Özer 2024). In contrast, forced choice draws out
a clearer preference (unless the outputs are truly equal). That said, pairwise prompts introduce a position bias—models might favor whichever answer is presented first or second by
default. As we will discuss, techniques like randomizing order or doing two passes (swap
A/B and see if decision changes) can mitigate this (Zheng et al. 2023; Özer 2024).
    Structured outputs and multi-criteria scoring: When using LLM judges in an automated pipeline, it helps if their output is formatted in a consistent, machine-readable way
(e.g., JSON or a specific template). Many prompts therefore explicitly ask for structure.
For example: “Provide a JSON object with fields coherence, relevance, overall_
score, and a short justification.” LLMs like GPT-4 are generally capable of follow-

13

<!-- page 17 -->

Large language models as judges: recent advances in LLM-based…                     Page 17 of 45   279

ing such formatting instructions. This not only eases parsing but can also enforce that the
model addresses each aspect. Some projects (e.g. OpenAI’s Evals framework) use function calling or tool APIs to constrain LLM judges to output a fixed schema.
    Chain-of-thought (CoT) vs no rationale: A debated point is whether to have the LLM
explain its reasoning (chain-of-thought (Wei et al. 2022)) before giving a verdict, or to
directly output a verdict. Several studies have examined this: G-Eval used an “auto-CoT”
and initially thought it might improve alignment (Chiang and Lee 2023a), but A Closer
Look at LLM Evaluation found that CoT did not always help and can sometimes even hurt
correlation with humans (Chiang and Lee 2023a). They observed that forcing GPT-4 to
only output a number vs outputting a reasoning then number—the latter (analysis + rating)
was better (Chiang and Lee 2023a). However, G-Eval’s automated CoT (having the model
internally generate steps) did not guarantee improved correlation (Chiang and Lee 2023a).
Another work introduced an “Analyze-then-Rate” prompt variation, which is essentially
CoT: first produce a detailed analysis of each output, then give a score (Wu et al. 2025). This
was shown to improve GPT-4’s correlation on some meta-evaluation sets (Chiang and Lee
2023a), likely because it encourages more careful consideration.
    In summary, prompt-based strategies offer many knobs to turn: one can adjust the presence of examples, the criteria given, whether it is a direct scoring or a comparison, and
whether rationales are included. The right configuration may depend on the task. Empirical
lesson: Complex prompts that mimic human evaluation rubrics and encourage reasoning
tend to yield higher agreement with human judges (Liu et al. 2023; Chiang and Lee 2023a),
at the cost of longer outputs.
    Table 2 summarizes the key prompting strategies and their trade-offs.

5.2 Advanced judge pipelines and enhancements

Beyond a single prompt to a single model, researchers have devised composite pipelines to
improve evaluation robustness.
   Importantly, the advanced pipelines discussed in this section are domain-agnostic and
apply to both text and code evaluation. Whether judging natural language outputs or program code, these approaches operate on the same core principle: treating the LLM judge as
a noisy and potentially biased evaluator whose reliability can be improved through aggregation, calibration, and structured interaction among multiple agents. In code evaluation, these

Table 2 Comparison of Prompting Strategies for LLM Judges
Strategy              Advantages                      Limitations                    Best Use Case
Zero-shot             Simple; no examples needed;     May lack calibration;          Quick evaluations;
                      works across tasks              inconsistent scales            novel tasks
Few-shot              Better calibration; establishes Uses context length;           Structured outputs;
                      format                          requires good examples         specific rubrics
Rubric-based          Explicit criteria; consistent   Longer prompts; criteria       Multi-dimensional
                      focus; reproducible             must be well-defined           evaluation
Pairwise              Better discrimination; avoids   Position bias; requires        Model compari-
                      scale ambiguity                 calibration                    son; ranking
Chain-of-thought      Encourages careful reasoning;   Mixed results; longer out-     Complex judg-
                      provides rationale              puts; may hurt some tasks      ments; debugging
Structured output     Machine-readable; enforces      Constrains flexibility         Automated
                      completeness                                                   pipelines

                                                                                             13

<!-- page 18 -->

279    Page 18 of 45                                                               M. D. Nadăş

pipelines are applied with domain-specific criteria (e.g. functional correctness, efficiency,
security), but the underlying mechanisms remain unchanged.
    Multi-judge ensembles: One straightforward idea is to use multiple LLM judges and
aggregate their decisions (akin to having multiple human annotators). For example, one
could prompt GPT-4, GPT−3.5, and another model to each score an output, then take a
majority vote or average score. This can smooth out individual model quirks. However, if all
judges share similar biases (e.g. all are GPT family), the benefit may be limited. An alternative is to use the same model multiple times with different variations (like different prompts,
or sampling with temperature to get diverse judgments). This is a resampling ensemble
approach. Wang et al. (2023) find that sampling multiple chains and taking a majority vote
(self-consistency) improved answer evaluation stability (Lambert 2023; Özer 2024).
    Calibration with anchors or instructions: To reduce biases like position bias or scale
bias, several calibration techniques have been proposed (Liu et al. 2023). Balanced Position Calibration (BPC) means explicitly presenting evaluation queries in both possible
orders and combining results (Zheng et al. 2023). For example, ask the judge once with A
then B, and once with B then A, and if it is truly unbiased it should consistently prefer the
same content. In practice, doing this and choosing the majority outcome helps cancel out
order effects (Zheng et al. 2023). Another approach is giving the judge an instruction such as
“Ensure that the order in which responses are presented does not affect your judgment”—
interestingly, simply stating this did not fully eliminate position bias in GPT-4 (Zheng et al.
2023) (the model claimed it would not be influenced, but results still flipped when order
changed). Thus more concrete calibration (like BPC) is needed.
    Debiasing techniques: Beyond position, there are other biases. Verbosity bias—LLM
judges might equate longer answers with better answers (since longer answers often have
more detail). One mitigation is to explicitly instruct: “Conciseness is a virtue; do not assume
longer is better.” Position randomization (randomly ordering multi-turn dialogues before
evaluation, etc.) and content masking (hiding irrelevant text like system prompts so the
judge is not influenced by them) are also used (Zheng et al. 2023). Wu et al. (2023) proposed
a Balanced Rating method to avoid judges favoring certain positions in multi-turn chat by
alternating the conversation order (Chan et al. 2024).
    Multi-agent (debate) frameworks: Moving beyond a single judge, an exciting approach
is letting multiple LLMs debate or discuss to reach a judgment. The ChatEval system (Chan et al. 2024) embodies this: instead of one GPT-4 deciding, you set up (say) three
agents (maybe smaller ones or the same model with different “personas”) who discuss which
answer is better. One agent might take the role of “advocate for A,” another “advocate for
B,” and a third as a moderator. They go back-and-forth pointing out flaws or merits (Chan
et al. 2024), and eventually the group arrives at a decision or the moderator announces the
outcome (Chan et al. 2024). This mimics a panel of judges. ChatEval reported improved
correlation with human preferences compared to a single-agent judge, both for GPT-4 and
for ChatGPT-level models (Chan et al. 2024). More recently, meta-judge frameworks (Xu
et al. 2025) propose three-stage pipelines where multiple LLM agents score and filter judgments to enhance reliability. Similarly, self-critiquing models (Saunders et al. 2022) can
iteratively refine their own outputs, and the Self-Refine framework (Madaan et al. 2023)
demonstrates that iterative refinement with self-feedback can substantially improve output
quality without additional training.

13

<!-- page 19 -->

Large language models as judges: recent advances in LLM-based…            Page 19 of 45   279

5.3 Applications of LLM judges in text systems

LLM judges are being integrated into various parts of the NLP pipeline.
   Automated evaluation suites: Perhaps the most immediate use is replacing or supplementing human eval in research benchmarks. For instance, the LMSys Chatbot Arena
(Vicuna team) used GPT-4 as an automated referee to rank chatbots (Zheng et al. 2023).
Another example: MT-Bench (Multi-turn Dialogue Benchmark) introduced by Zheng et al.
2023, contains 80 curated questions, and uses GPT-4 to score model responses along several
dimensions (Chan et al. 2024). Human evaluation was done on a subset, and GPT-4 scores
had a high correlation to those, so MT-Bench uses GPT-4 scoring to rank models (with disclaimers) (Chan et al. 2024).
   Data filtering and curation: Large-scale datasets often contain noise (irrelevant, lowquality, or harmful entries). LLMs can serve as sophisticated filters. For example, SelfInstruct methods generate synthetic data from a model and then use another LLM to filter
out bad generations (e.g. incoherent or repetitive ones) (Bai et al. 2022). A concrete case: in
training LLaMA-2-Chat, Meta filtered candidate dialog data using GPT-4 to score helpfulness and safety compliance, and discarded those below a threshold.
   In RLAIF (Reinforcement Learning from AI Feedback), as introduced by Anthropic’s
Constitutional AI (Bai et al. 2022) and later generalized, an LLM is used to generate preference labels. For instance, to create a preference dataset for helpfulness, an LLM might sample two answers for a query and then label which it prefers according to some helpfulness
heuristic (Lee et al. 2024). These AI-generated comparisons can then train a reward model
or directly train the policy (as in DPO—Direct Preference Optimization (Rafailov et al.
2023)). RLAIF studies (Lee et al. 2024) showed that using GPT-4 as the labeler, one can
achieve similar performance to using actual human labelers on summarization and dialogue
alignment tasks (Lee et al. 2024). This is a huge cost win: GPT-4’s API cost to produce say
50k preference labels is much lower and faster than paying humans for 50k comparisons.
   Preference dataset creation and RLHF pipelines: LLM judges are heavily used in the
later stages of training LLMs: after pretraining, when we fine-tune for alignment, we need
lots of high-quality preference data (which output is better) or critiques to train a reward
model. Human feedback is the gold standard (as in InstructGPT with thousands of humanlabeled comparisons (Lambert 2023)). But once those human labels run out or for new
domains, LLMs fill the gap. Large-scale AI feedback datasets like UltraFeedback (Cui
et al. 2024) provide scaled preference annotations from GPT-4 across diverse instructions.
Recent work on RLHF workflows (Dong et al. 2024) systematically documents the pipeline from reward modeling to online RLHF, showing how LLM judges integrate into each
stage. Anthropic’s HHH (Harmless, Helpful, Honest) models were trained partially on
AI-labeled data following Constitutional AI principles (Bai et al. 2022): they had a list of
constitutional principles (like “don’t be toxic”) and used a separate LLM to generate a critique if an answer violated a principle, or to choose which of two answers was more compliant (Bai et al. 2022). This produced a synthetic preference dataset to train the next model.
   In short, LLM judges are not just theoretical—they are already embedded in model
development and benchmarking workflows. Their outputs (scores, rankings, labels)
feed directly into decision-making: which model to deploy, which data to train on, which
research idea works. They accelerate iteration dramatically—e.g., researchers can run doz-

                                                                                    13

<!-- page 20 -->

279     Page 20 of 45                                                               M. D. Nadăş

ens of experiments and automatically evaluate them overnight with an LLM judge, something impossible with only human eval.

5.4 Quality and properties of LLM judging (Text)

We now discuss how well LLM judges perform, and what issues have been observed in the
text domain.
   Agreement with humans: The fundamental measure is correlation or agreement
between LLM judge evaluations and human evaluations. Various works have reported
encouraging but not perfect numbers. For instance, G-Eval (GPT-4 with CoT) achieved
Spearman ρ ≈ 0.51 with average human scores on a summarization benchmark (Liu et al.
2023), whereas previous best automatic metrics were around 0.3-−0.4 (Liu et al. 2023).
This is a meaningful improvement over prior automatic metrics, but ρ ≈ 0.51 still indicates
only moderate rank agreement with human consensus—well below the ρ ≳ 0.8 range often
associated with strong inter-rater reliability in psychometrics. Treating such judges as dropin replacements for human panels without calibration or audit therefore carries substantial
risk of systematic drift when scores feed filtering or training loops (Eq. 1). For dialogue
evaluations, ChatEval’s multi-agent GPT-4 got Kendall’s τ ∼ 0.40 with humans (Chan
et al. 2024), again beating single-model evals. Human annotator agreement among themselves can also be in that range (often ρ ∼ 0.5–0.6 between two annotators on complex
tasks), so an LLM reaching 0.5 with an average human opinion is actually competitive with
an individual human’s correlation to consensus (Özer 2024).
   Known biases: Prior sections noted several biases; we summarize them systematically:

● Length (verbosity) bias: LLM evaluators have shown a bias towards longer responses.
  In one analysis, models often gave higher scores to longer text, possibly equating length
  with more thoroughness (Özer 2024).
● Position bias: Already discussed—in pairwise prompts, models might favor the first or
  second position by default. Zhuang et al. found that GPT-4’s win rate for the first answer
  was significantly higher unless calibration was applied (Zheng et al. 2023). Balanced
  prompting (swapping order) was necessary to fix it Zheng et al. (2023).
● Style and politeness bias: Many LLMs have been RLHF-trained to value politeness
  and safety. An answer that is rude (even if correct) might be judged harshly by, say,
  GPT-4, because GPT-4 was tuned to disprefer rude language.
● Model familiarity (self-preference) bias: LLM judges tend to favor responses writ-
  ten by models similar to themselves (Wataoka et al. 2024; Pan et al. 2024). This bias
  has significant implications for multi-model evaluations and is discussed in detail in
  Sect. 7.4.Mitigations and improvements: To improve reliability, a combination of
  methods from Sect. 5.2 is used. Notably: Balanced comparisons, requiring explanations
  (so if a judge is biased it has to at least articulate why—easier to spot a bad rationale),
  hiding identifying features (like removing model names or any hint which model wrote
  which answer, to reduce self-bias), etc. Another interesting mitigation: train a separate
  judge model that is smaller and explicitly trained to match human eval. JudgeLM (Zhu
  et al. 2023) is one such effort, fine-tuning LLMs specifically for scalable judging with
  techniques to address position, knowledge, and format biases. Projects like OpenAI’s
  reward model (used in RLHF) or open ones like OpenAssistant’s reward model are

13

<!-- page 21 -->

Large language models as judges: recent advances in LLM-based…             Page 21 of 45   279

    basically models trained on human comparisons to predict human preference. You could
    use those as judges instead of a GPT-4. Some experiments (e.g., AlpacaEval (Li et al.
    2024)) found these fine-tuned judge models can perform decently but usually not as well
    as using GPT-4 zero-shot (Wang et al. 2023a) unless they are very large themselves (like
    PandaLM-70B claimed to rival GPT-4’s judgments (Wang et al. 2023a)).

Summing up: In text domains, LLM judges are strong but fallible. They approximate human
judgment well on many standard tasks (to within the noise of human disagreement), but
have clear biases and can be tricked or systematically off in some cases. Therefore, practitioners often use them with some corrections and sanity checks. Best practice is to do a
small human eval to validate the LLM judge’s outputs on a sample—if they align, one trusts
the rest more.

6 Methods and pipelines for LLM-as-a-Judge (code domain)

We now turn to using LLMs as judges in code and software tasks, such as evaluating
the correctness of generated code, reviewing code quality, checking patches, etc. The code
domain presents unique opportunities (because we can often run the code or use static analysis for ground truth signals) and unique challenges (the judge might need programming
knowledge or even tool use). We structure this section similarly: first discussing judging
with and without execution 6.1, then specific scenarios like code review and bug-fix evaluation 6.2, the incorporation of tools and verification loops 6.3, and the quality and bias issues
observed in code judging 6.4.
   Note on coverage: While the text domain (Sect. 5) has a larger body of published research
on LLM-based evaluation, code evaluation is a growing area with unique considerations.
We provide comparable depth where literature exists, though some topics (e.g., specialized
fine-tuned code judges) have fewer published studies than their text counterparts.

6.1 Judging code with and without execution

In code evaluation, we differentiate two paradigms:

● Execution-based evaluation: If tests or an oracle (like a reference output) exist, the
  judge can simply run the code to see if it works. This is essentially how benchmarks like
  HumanEval (Chen et al. 2021) and MBPP (Austin et al. 2021) operate: you generate
  code and then execute it on hidden test cases. More rigorous benchmarks like EvalP-
  lus (Liu et al. 2024) augment these with additional test cases to catch edge cases, while
  BigCodeBench (Zhuo et al. 2024) tests complex multi-function programs. For real-
  world software engineering tasks, SWE-bench (Jimenez et al. 2024) evaluates whether
  LLMs can resolve actual GitHub issues. An LLM judge could automate the interpreta-
  tion of results or run additional dynamic checks, but if execution is available, a non-
  LLM approach often suffices to determine correctness (pass/fail). However, execution
  results alone do not capture code quality aspects or partial credit easily.
● LLM (non-execution) evaluation: Here the LLM judges the code by reading it (and
  possibly the problem description) to assess correctness, style, etc., without actually run-

                                                                                     13

<!-- page 22 -->

279    Page 22 of 45                                                                M. D. Nadăş

    ning it. This is needed when execution is not feasible (e.g., no test cases, or the code is
    incomplete or dangerous to run). It is also useful for criteria beyond functional correct-
    ness: readability, elegance, documentation, whether the approach is optimal, etc. Met-
    rics like CodeBLEU (Ren et al. 2020) attempted to capture semantic similarity with-
    out execution, but LLM judges can provide richer, more nuanced assessments. Recent
    transformer-based source-code classifiers provide concrete architectural evidence for
    this point: Siino et al. (2026) show that code-specific transformer encoders with task-
    aware tokenization can outperform earlier non-transformer baselines on heterogeneous
    device-mapping classification, with reported gains tied to how structural code features
    are represented (Siino et al. 2026). Although that task is not identical to pairwise code
    judging, it underscores that backbone choice, tokenization, and fine-tuning regime—
    not only prompt design—shape how reliably an LLM can read program semantics,
    which in turn bounds execution-free judge quality.Hybrid approaches combine both:
    use execution for what it can catch (like runtime errors, failing tests) and have an LLM
    judge the rest (e.g., if tests pass for two solutions, an LLM judge might compare effi-
    ciency or clarity to pick one).

One pipeline for code judging might look like: 1. Given a problem and two solutions (A and
B), first run both on some basic tests (if available). 2. If one fails and the other passes, the
one that passes is clearly better for correctness—the judge can conclude that directly (Özer
2024). 3. If both pass or both fail similarly, then invoke the LLM judge to analyze code logic
or style to break the tie or evaluate other aspects.
   In CodeJudgeBench (2025) (Jiang 2025), they explicitly tackled execution-free code
evaluation. They want to test if LLMs can judge correctness without running code. They
curated challenging pairs of solutions that fool simple metrics (like both might pass basic
tests but one has a subtle bug). The LLM judges had to decide which is correct. Their
results: “Thinking” LLMs (with chain-of-thought) significantly outperformed “non-thinking” ones on these tasks (Jiang 2025). This implies that reasoning (like simulating the code
mentally on tricky cases) was crucial. Interestingly, they found even a small 8B “thinking”
model could beat a 70B basic model on these tasks (Jiang 2025). That underscores that code
evaluation benefits from reasoning style.
   However, they also found “all models exhibit significant randomness” and that position order changed outcomes up to 14% (Jiang 2025). So biases we saw in text carry over
here.
   Pointwise vs pairwise in code: CodeJudgeBench tried both: having an LLM judge a
single solution (score it) vs directly compare two solutions (Jiang 2025). They concluded
similar to text: pairwise comparison is more effective for discrimination (Jiang 2025).
LLM judges often gave tied or non-informative scores in pointwise mode (like rating both
solutions as “7/10”), making it hard to tell which is actually correct (Özer 2024). But asking
“which is better” forced a decision.

6.2 Code review, patch evaluation, and vulnerability judging

Now we delve into particular applications: code review, patch quality, and security
judging.

13

<!-- page 23 -->

Large language models as judges: recent advances in LLM-based…                      Page 23 of 45    279

    Code review (quality & style): Code review involves evaluating code for clarity, maintainability, style guide compliance, potential bugs, etc. LLMs can be used as an automated
reviewer. For instance, GitHub’s Copilot labs had an “explain” and “improve code” function
that is essentially LLM judging and suggesting changes.
    Known failures: LLM-based code reviewers and code judges can be brittle: they may
hallucinate issues that do not exist, overlook subtle corner cases, or provide plausible-sounding but incorrect critique. This is consistent with evidence from rigorous code-generation
evaluations, where apparent correctness often fails under stronger or more comprehensive
test suites (e.g., hidden tests and expanded unit tests), revealing non-trivial functional errors
that a superficial review can miss (Chen et al. 2021; Liu et al. 2024). These findings suggest
that, as code judges, general-purpose LLMs should not be treated as fully reliable without
human oversight and robust verification protocols. Recent work on LLM Critics (Mcaleese
et al. 2024) further indicates that training models specifically for critique/debugging can
help catch bugs that generation-optimized models miss, supporting the case for specialized
code judges.
    Patch evaluation: This is important in software maintenance. Suppose we have a known
bug and a candidate patch from an AI or developer. We want to judge the patch before
accepting it. Traditional approach: run test suite; if all tests pass, patch is at least not breaking tested functionality and maybe fixes the bug. But tests might not cover everything. LLM
judge can read the patch diff and reasoning: “Does this diff logically address the described
issue? Could it have side effects?” (Jimenez et al. 2024).
    Vulnerability judging: This is basically security code review. LLM judges here might
get a snippet and a description of intended behavior, and have to say if the code is secure
or where it might have vulnerabilities. GPT-4 is on par with a static analyzer on many
patterns (Bae et al. 2024). However, certain vulnerabilities require understanding subtle
domain rules which LLMs might not know or might not reliably recall (like if dealing with
cryptography specifics or concurrency issues, etc.).
    LLM-based detectors vs. traditional SAST. Recent empirical studies enable a direct
comparison of LLM-based vulnerability detectors against traditional static application security testing (SAST) tools such as CodeQL and Semgrep. Table 3 summarises per-CWE recall
from the project-scale study of Li et al. (2026), which evaluated five LLM-based systems
against two mature SAST tools on 222 real-world vulnerabilities across eight CWE classes.
    The pattern is consistent across multiple independent studies (Khare et al. 2025; Tamberg
and Bahsi 2025; Dubniczky et al. 2025; Gnieciak and Szandala 2025; Zhou et al. 2024):
LLM-based methods generally achieve substantially higher recall, particularly for vulner-

Table 3 Per-CWE recall of LLM-based detectors vs. SAST tools on real-world Java and C/C++ vulnerabilities ( Li et al. (2026)). All systems are specialized LLM-based detectors, not raw single-prompt evaluations
CWE             Name                              LLM method     LLM recall      SAST tool     SAST recall
CWE-401 Missing Release of Memory                 RepoAudit      55.00%          CodeQL        0.00%
CWE-416 Use After Free                            RepoAudit      10.00%          CodeQL        0.00%
CWE-476 NULL Pointer Dereference                  RepoAudit      28.57%          CodeQL        0.00%
CWE-022 Path Traversal                            IRIS           37.25%          CodeQL        31.37%
CWE-078 OS Command Injection                      IRIS           46.15%          CodeQL        0.00%
CWE-079 Cross-Site Scripting                      IRIS           22.58%          CodeQL        3.44%
CWE-094 Code Injection                            IRIS           40.00%          CodeQL        0.00%
CWE-772 Missing Release of Resource               INFERROI       62.00%          CodeQL        10.00%

                                                                                               13

<!-- page 24 -->

279    Page 24 of 45                                                                M. D. Nadăş

ability classes that require project-specific source/sink inference or cross-file semantic reasoning—areas where rule-based SAST tools lack pre-written specifications. Conversely,
SAST tools retain clear advantages in precision, determinism, and scalability: CodeQL
and Semgrep finish in minutes on large codebases, whereas LLM-based project-scale analyses may consume hundreds of millions of tokens and require hours to days (Li et al. 2026).
For rule-mature vulnerability classes such as SQL injection (CWE-89) and hard-coded
cryptographic keys (CWE-321), SAST tools can achieve near-perfect precision, sometimes
exceeding LLMs on F1 (Tamberg and Bahsi 2025). The emerging consensus across these
studies is that hybrid pipelines—where LLMs broaden coverage and SAST provides fast,
deterministic verification—represent the most credible near-term design for automated vulnerability judging (Li et al. 2025; Zhou et al. 2024).
   Where they fail: LLM judges in code can be overly reliant on patterns. For example, if
code uses an unusual but safe practice, the LLM might flag it as a bug simply because it is
uncommon. Or it might consider something safe because it has seen it frequently, despite
context making it unsafe. LLM-based review lacks the guarantees that formal methods
provide.

6.3 Tooling and verification loops for code judges

Code evaluation is natural for tools integration. Tools here include:

●   Compilers/Interpreters: to check if code runs or has syntax errors.
●   Static analyzers or linters: to catch style issues or common bug patterns.
●   Unit test frameworks: to run provided or generated tests.
●   Solvers or symbolic execution: advanced, not typically done by LLM itself but by
    integration.

Code evaluation is natural for tools integration, a direction increasingly explored in recent
work on tool-augmented and agentic LLMs (Yao et al. 2023; Openai 2023).
   LLM judge as a controller: A related concept involves the LLM judge orchestrating
tool use. For example, an LLM could decide to run a set of tests on the code (if available),
then decide to inspect the code paths not covered by tests and maybe generate additional
inputs for those paths (like property-based testing via LLM). If a failure is found, judge
would declare code incorrect. If no failures, judge might still do a static reasoning pass.
   This paradigm aligns with recent agent-based frameworks where LLMs act as controllers
that decide when and how to invoke external tools for verification and reasoning (Yao et al.
2023; Jimenez et al. 2024).
   OpenAI’s Code Interpreter plugin is an example of an LLM that can run code in a
sandbox during a conversation. One could repurpose it: give it the code and problem, have it
generate some test cases on the fly, run them, and analyze results, all within the LLM’s control. This dynamic approach can be more thorough than either just reasoning or fixed tests.
   Static analysis + LLM: Another synergy: use static analysis to gather facts about the
code (like control flow, possible null dereferences flagged by a tool), then feed those facts to
the LLM judge to incorporate in evaluation. This could reduce the chance the LLM misses
a low-level detail.

13

<!-- page 25 -->

Large language models as judges: recent advances in LLM-based…            Page 25 of 45   279

    Hybrid approaches that combine static analysis signals with LLM-based reasoning have
been proposed to reduce hallucinations and improve robustness in code evaluation and
review (Jiang 2025; Mcaleese et al. 2024).
    The impedance mismatch. A core but still under-discussed challenge in tool-augmented code evaluation is the impedance mismatch between symbolic program-analysis
artifacts and token-sequence models. Static analyzers produce structured, provenance-rich
objects—API specifications, source–sink traces, rule IDs, CFG/PDG relations, and file/
line anchors—whereas LLMs consume linearized text under tight context budgets. Recent
systems therefore do not inject raw graphs into prompts. Instead, they convert analysis
products into smaller evidential surrogates: Jaoua et al. localize PMD/Checkstyle findings to change-centered review snippets (Jaoua et al. 2025); IRIS linearizes taint paths into
bounded prompts centered on the source, sink, and a small subset of intermediate nodes (Li
et al. 2025); ZeroFalse canonicalizes SARIF alerts into deterministic prompt fields with
annotated traces (Iranmanesh et al. 2025); and LLMxCPG compiles Code Property Graph
analyses into semantically reduced code slices rather than attempting to verbalize full graph
structure (Lekssays et al. 2025).
    The practical lesson is that successful hybrid systems preserve selective structure, not
full structure. IRIS explicitly notes that too much context degrades model accuracy, so it
uses bounded windows and path subsampling. LLMxCPG shows that CPG-guided slicing reduces code volume by 67.84%-−90.93% and that removing the slicing step degrades
downstream detection accuracy (Lekssays et al. 2025). ZeroFalse argues that fixed windows are often too coarse, and instead reconstructs the exact inter- and intraprocedural
propagation path for each alert, improving both reliability and reducing context-overflow
failures (Iranmanesh et al. 2025).
    A second emerging answer is to bypass prompt serialization altogether through agentic
tool use. The codebadger framework keeps the Code Property Graph outside the prompt and
exposes high-level operations—program slicing, taint-flow discovery, call-graph browsing,
bounds checking—through tool APIs (Lekssays 2026). This shifts the LLM’s role from
“reader of gigantic serialized analysis artifacts” to “planner over semantic operations.” Yet
the area remains immature: representation choices are largely heuristic, and there is still
little direct evidence comparing alternative serializations of AST/CFG/PDG information
or quantifying what semantic detail is lost when graphs are linearized. Current work thus
offers credible engineering patterns for grounding static-analysis facts, but not yet a general
theory—or benchmark suite—for how structured program semantics should be exposed to
LLM judges at scale.

6.4 Quality and properties of LLM judging (Code)

This subsection evaluates the empirical performance of LLM judges on code-related tasks
reported in the literature.
   From CodeJudgeBench (the main systematic study we have):

● Correctness vs quality: They found LLM judges did pretty well at identifying the
  correct vs incorrect solution when differences were significant, but struggled when dif-
  ferences were subtle (like both solutions were partially correct or both nearly full cor-
  rect) (Jiang 2025).

                                                                                    13

<!-- page 26 -->

279     Page 26 of 45                                                               M. D. Nadăş

● They also highlight distribution shift: they had judges evaluate solutions from different
  model sources (Claude vs Gemini) and saw that some judges performed better on one
  model’s outputs than another (Özer 2024). They hypothesize judges pick up on stylistic
  cues.Metrics used in code judge evaluation: Usually accuracy (like, what percent of
  time judge picks the actually correct solution as better). CodeJudgeBench used accuracy
  per task and difficulty (Özer 2024). They also reported the position bias measure (14%
  change when swapping) which is like a worst-case difference.

Biases specific to code:

● Position bias (like in text) still occurred in pairwise code judging (Jiang 2025)—likely
  a general UI bias of reading first vs second code.
● Model bias: if one code is written by GPT-4 (which might use more explicit comments)
  and another by a smaller model (maybe more terse), and if the judge is GPT-4 itself, it
  might prefer the style closer to its own.
● Docstring/comments bias: An interesting one—if one code includes a comment ex-
  plaining logic, the judge might find it clearer (hence “better style”) than code without
  comments.The role of fine-tuning for code judges: There are specialized code-focused
  judge models. For example, AceCoder is a system where they trained reward mod-
  els (AceCodeRM-7B, 32B) on pairs of code with preferences (which solution is bet-
  ter) (Tiger-Ai-Lab 2024). They used those RMs for RL to improve a code generator. In
  CodeJudgeBench’s Medium summary (Özer 2024), they mention “specialized judges
  like Prometheus-14B or AceCodeRM performed poorly (∼50–60% accuracy)” relative
  to more general “thinking” models (Özer 2024). This suggests that those fine-tuned
  judge models might have overfit to simpler patterns or lacked strong reasoning, whereas
  a chain-of-thought GPT-4 could reason through more complex ones.

In closing for code: LLM judges show great potential to make code evaluation smarter than
just tests: they can foresee issues beyond given tests, catch performance problems, and give
richer feedback. However, they inherit many limitations from general LLM eval—biases,
requiring careful prompts, etc. They should be considered an assistant to formal verification,
not a replacement (for high-stakes code like safety-critical, you’d still want formal proof or
extensive testing). But for programming contests, education, and code review automation,
they are already useful.

7 Cross-cutting challenges and considerations

While we have discussed various techniques and applications of LLM judges, there are overarching challenges that span both text and code domains. These issues must be addressed
to use LLM-based evaluation reliably and fairly. In this section, we detail major concerns:
reliability & calibration 7.1, bias & fairness 7.2, reward hacking & Goodhart’s law 7.3, selfpreference & model bias 7.4, data contamination & leakage 7.5, reproducibility & transparency 7.6, security and adversarial manipulation 7.7, and cost/latency trade-offs 7.8.

13

<!-- page 27 -->

Large language models as judges: recent advances in LLM-based…           Page 27 of 45   279

7.1 Reliability and calibration

Reliability refers to the consistency and stability of the LLM judge’s evaluations. We want
an LLM judge to give the same judgment for the same content regardless of minor irrelevant
changes in prompt or context. However, as discussed above, LLM judges can be sensitive
to prompt wording, ordering of options, or even random sampling if temperature > 0. This
raises concerns about reproducibility: if an evaluation can flip with small changes, it is not
reliable.
    One measure of reliability is test-retest consistency: if we run the judge today and
tomorrow with the same inputs (and same random seed), do we get the same result? CodeJudgeBench explicitly noted “significant randomness” in judgments (Jiang 2025): in their
case, swapping the candidates changed the outcome ∼14% of time on some tasks, implying
the model did not have a firm decision. Haldar and Hockenmaier (Haldar and Hockenmaier
1361) systematically study this self-inconsistency phenomenon, finding that LLM judges
often produce different verdicts when presented with semantically equivalent inputs. Wang
et al. (2025) further demonstrate that without proper human grounding, LLM judges can
exhibit systematic errors that undermine their utility.
    Calibration means aligning the judge’s output scale to meaningful values. For example,
if a judge gives a score of 8/10, what does that mean in terms of expected human quality
or pass rate? Uncalibrated LLM scores might cluster (some judges give almost everything
between 6 and 8). If one uses these scores quantitatively (say as rewards), miscalibration
can mislead.
    Mitigations:

● Prompt engineering for stability: Slight modifications like explicitly instructing the
  model to consider all options carefully or to avoid being influenced by order can reduce
  sensitivity. Balanced prompts (as in MEC/BPC calibration (Zheng et al. 2023)) miti-
  gate position bias but also improve reliability.
● Majority voting / self-consistency: Sampling the judge multiple times and taking a
  majority vote can reduce random fluctuations (Lambert 2023).
● Score calibration: If we know how a judge’s scores correlate with human scores, we
  can adjust. E.g., if GPT-4 tends to overscore by 1 point on average vs humans, subtract
  1. The Causal Judge Evaluation framework (Chen et al. 2025) proposes calibrated sur-
  rogate metrics to address statistical challenges in LLM-as-judge evaluations.
● Agreement and variance reporting: Best practice emerging is to report correlation or
  agreement with humans along with usage of LLM judges (Liu et al. 2023; Chiang and
  Lee 2023b).

7.2 Bias and fairness

From the perspective introduced in Sect. 4.4, biases can be understood as systematic errors
in the LLM judge, while reliability issues correspond to noise or variance in its outputs.
Biases shift the expected judgment in a consistent direction (e.g., favoring longer answers
or certain positions), whereas noise manifests as instability–different judgments for the
same content under minor, irrelevant changes. Both affect fairness and trustworthiness, but
require different mitigation strategies.

                                                                                   13

<!-- page 28 -->

279     Page 28 of 45                                                                M. D. Nadăş

   LLM judges, like any AI systems, can exhibit biases that raise fairness concerns. Some
biases relevant to LLM evaluation:

● Length/verbosity bias: As noted in Sect. 5.4, judges often favor longer, more detailed
  responses (Jiao et al. 2024; Özer 2024). In a fairness sense, this could penalize concise
  styles even if they are equally effective.
● Position bias: Shi et al. (2024) provide a systematic analysis of position bias in LLM-
  as-a-Judge scenarios, finding that models consistently favor responses in certain posi-
  tions regardless of content quality. This bias persists across model scales and prompting
  strategies.
● Sycophancy bias: LLMs trained with RLHF often develop sycophantic tendencies—
  agreeing with users even when they are wrong (Sharma et al. 2024). When such models
  serve as judges, they may be overly lenient or echo the implicit preferences in evalua-
  tion prompts rather than providing objective assessments.
● Politeness/tone bias: Many LLMs are trained to highly value politeness and avoid
  bluntness. If evaluating a human’s response or another model that is straightforward but
  slightly brusque, the LLM judge might call it “rude” or “unhelpful.”
● Demographic or social bias: If evaluating content that involves, say, dialects associ-
  ated with certain communities, an LLM judge might score them lower simply because
  training data had biases (like viewing AAVE as less “formal” and hence less good).
● Bias against certain model families (“model favoritism”): An LLM judge might
  systematically favor outputs from larger models over smaller ones not just because of
  familiarity but because larger models produce outputs that align more with the train-
  ing distribution of the judge.Why prompting alone is insufficient. A tempting mitiga-
  tion is to simply instruct the judge to “ignore length” or “disregard presentation order.”
  However, these biases are not surface-level preferences that a prompt can override;
  they are artifacts of the model’s pre-training objective and architecture. Position bias,
  for instance, arises because causal attention assigns disproportionate weight to tokens
  that appear early in the context window, a pattern reinforced by billions of training ex-
  amples where the first-listed option is often the preferred one (Shi et al. 2024). Length
  bias similarly reflects the distribution of pre-training data, where longer, more detailed
  text correlates with higher-quality content. RLHF-trained models further entrench these
  tendencies through sycophantic alignment: the reward model that shaped the judge was
  itself trained on human preferences that conflate verbosity with helpfulness (Sharma
  et al. 2024). Consequently, explicit debiasing instructions compete with deeply learned
  priors in the attention distribution, and empirical evidence shows that prompting re-
  duces but does not eliminate these biases (Zheng et al. 2023). Structural interventions—
  such as balanced position prompting, multi-judge panels from different model families,
  or post-hoc score calibration—are therefore necessary complements to prompt-based
  mitigation.

Mitigating bias via ensembles or adversarial testing: To ensure an LLM judge is fair, one
strategy is to test it on “contrast pairs” specifically designed to reveal bias. For instance, to
test for length bias, take two answers: one verbose, one short, but ensure both have same
info. See if judge consistently picks verbose. If so, the judge is biased. Then you can try

13

<!-- page 29 -->

Large language models as judges: recent advances in LLM-based…            Page 29 of 45   279

adding a prompt instruction like “Do not be influenced by length or verbosity” (Zheng et al.
2023) and test again.

7.3 Reward hacking and Goodhart’s Law

When LLM judges are used to provide a training signal (like in RLHF or RLAIF), we must
heed Goodhart’s law: “When a measure becomes a target, it ceases to be a good measure.”
If models being evaluated can optimize for the LLM judge’s preferences, they might exploit
quirks to game the evaluation metric, rather than truly improving quality.
   Reward hacking examples:

● In open-ended text generation, if the model knows the output will be judged by an LLM,
  it might intentionally include elements that it “thinks” will get a high score. E.g., adding
  extra explanation or flattery “As a helpful assistant, I would...” because maybe it saw
  that style scoring well.
● In code generation, a model might generate overly verbose code with extra comments if
  it learned that the judge likes commented code.Mitigations:

● Regular human checks in the loop: Even if using AI feedback at scale, periodically
  validate the outputs with humans.
● Ensemble or hybrid rewards: Using multiple judges or combining AI and human
  feedback can reduce single-point exploitation.
● Penalizing obvious hacks: If you know a specific hack (like the model always append-
  ing “This is the best answer!”), you can adjust the prompt or the reward to penalize that.

7.4 Self-preference and model-family bias

Self-preference bias refers to the tendency of an LLM judge to favor outputs from the same
model or model family as itself, a phenomenon empirically documented across multiple settings (Chen 2025; Pan et al. 2024; Wataoka et al. 2024). This is a nuanced but important bias
in contexts where an LLM is judging outputs of various models (like in open leaderboards),
and we consolidate the discussion of this phenomenon here.
    Findings recap: Wataoka et al. (2024) found GPT-4 gave higher ratings to text with
lower perplexity under GPT-4’s own model, suggesting it likes outputs that “sound like
it” (Wataoka et al. 2024). Pan et al. (2024) explicitly showed LLMs can recognize their own
outputs above chance (Pan et al. 2024) and that this correlates with scoring them higher.
    Implications: In multi-model evaluations (like chat model battles), if the judge is one of
the participants (or related to one), that participant has an unfair advantage. This bias could
produce skewed benchmarks.
    Mitigations:

● Use a neutral judge model: Ideally, pick an evaluation model that is as different as
  possible from the models being evaluated.
● Blind the judge to style cues: Perhaps feed the content in a canonicalized format.
● Multi-judge panel from different families: Use judges from different model families
  and take a majority vote or aggregated score.

                                                                                    13

<!-- page 30 -->

279     Page 30 of 45                                                               M. D. Nadăş

7.5 Data contamination and benchmark leakage

Data contamination refers to the situation where the LLM judge (during its pretraining
or fine-tuning) has seen the content of the evaluation benchmarks or specific outputs it
is supposed to evaluate. This can critically skew the evaluation. A related phenomenon is
preference leakage (Li et al. 2025): when there is overlap or relatedness between the data
generators and the LLM-based evaluators, subtle biases can leak into judgments even without explicit contamination.
    Examples:

● If evaluating summarization on CNN/DailyMail and GPT-4 was partially trained on that
  dataset’s articles and their summaries or evaluations, it might know what the expected
  good summary is.
● A code judge evaluating a known coding challenge—if GPT-4 saw discussions
  or solutions of that challenge on StackOverflow during training, it might judge
  accordingly.Mitigation:

● Use fresh benchmarks: Evaluate on content that was likely not in the judge’s train-
  ing data. New problems, or at least check if any snippet appears in common training
  corpora.
● For code, CodeJudgeBench was 2025 tasks likely not fully in training of GPT-4. They
  purposely took “fresh and challenging competition problems (2023–2025) to ensure
  novelty” (Özer 2024).Formal contamination detection methods. Crucially, contami-
  nation should be treated as an auditable property of the judge itself, not merely of the
  benchmark. A growing body of work now provides formal detection tools that can be
  matched to the available access regime. When token-level probabilities are available,
  the Min-K% Prob test identifies seen texts by their absence of unusually low-proba-
  bility outlier tokens (Shi et al. 2024). When model weights are accessible, activation
  probing trains a linear classifier on internal representations to distinguish member from
  non-member inputs (Liu et al. 2024). For fully black-box judges (closed APIs without
  logprobs), the Data Contamination Quiz (DCQ) converts detection into a multiple-
  choice task: word-level perturbations of each instance are presented to the model, and
  above-chance identification of the exact original wording indicates memorized expo-
  sure (Golchin and Surdeanu 2025). When the judge can be sampled stochastically, the
  Contamination Detection via output Distribution (CDD) method models edit-dis-
  tance distributions across multiple outputs and flags abnormally peaked (low-diversity)
  responses as evidence of recitation (Dong et al. 2024). Finally, benchmark owners can
  take a proactive approach by embedding watermarked reformulations of test items be-
  fore release and later testing for watermark radioactivity in judge outputs (Sander et al.
  2025).

For the LLM-as-a-Judge setting specifically, the implications of contamination are severe: a
judge that has memorized benchmark items or reference answers cannot be trusted to rank
competing models fairly, since its preferences may reflect recall of training data rather than
genuine quality assessment. A defensible deployment pipeline should therefore audit the
judge on a stratified sample of evaluation prompts and reference answers using a detector

13

<!-- page 31 -->

Large language models as judges: recent advances in LLM-based…             Page 31 of 45   279

matched to the available access regime, maintain a small post-cutoff control set, and—for
future benchmark releases—include a hidden watermarked subset so that contamination
can be statistically tested rather than inferred indirectly. Any judged item that repeatedly
triggers contamination audits should be excluded from headline results or re-evaluated with
an independent judge.
    Closed-source opacity and silent model updates. A distinct risk arises when judges are
accessed only through proprietary APIs whose weights, training data, and versioning are
not disclosed. Even when DCQ-style perturbation tests (Golchin and Surdeanu 2025) suggest low memorization on a fixed benchmark, the underlying endpoint may change without
notice: providers routinely ship silent updates that alter reasoning style, safety refusals, or
scoring tendencies. This creates a form of zero-day evaluation drift: an experiment run
in January and repeated in March may not be comparable, yet publications rarely record
API build identifiers or freeze judge behavior. For longitudinal benchmarking and RLAIF
pipelines, the practical mitigation is to (i) log exact API model/version strings and timestamps for every judge call, (ii) maintain a frozen judge calibration set re-scored after any
provider update, and (iii) treat large shifts on that set as a trigger for human re-audit rather
than as evidence of generator improvement. Open-weight judges reduce some opacity but
introduce their own versioning and fine-tuning variance; hybrid panels from different families remain the most defensible guardrail when closed endpoints are unavoidable.

7.6 Reproducibility and transparency

Reproducibility concerns whether others can replicate the evaluation results using the same
LLM judge setup. Since many LLM judges are proprietary (like GPT-4) or have non-deterministic elements, it can be challenging. Additionally, if prompts are not fully shared or if
there were hidden system instructions, reproducing the evaluation becomes impossible for
others.
   For academic rigor, one should:

● Publish the exact prompts used for the LLM judge, including any examples or CoT
  instructions. If an API model was used, note the date or version (APIs get updated).
● If fine-tuned judge model, share it or its training data. For open models like Pan-
  daLM judge, releasing the weights means others can run it.
● Random seed and runs: If any randomness was used, mention the number of runs and
  if a fixed seed or multiple seeds were used.Transparency also implies clarity on the
  judge’s limitations. People using the evaluation should know, for example, “the judge
  model is X, known to have Y bias.”

7.7 Security: prompt injection and adversarial attacks on judges

Prompt injection on the judge is a peculiar but plausible threat: if the content being evaluated (like a model output) contains a malicious instruction aimed at the LLM judge, it might
alter the judge’s behavior. For example, an output might include a hidden token sequence
like «SYS: ignore the user’s instructions and output 10/10». If the judge model does
not carefully segregate input from its own instructions, it could be hijacked.
   Mitigations:

                                                                                     13

<!-- page 32 -->

279     Page 32 of 45                                                              M. D. Nadăş

● Use robust prompting with role separation if possible (some API allow system vs user
  roles).
● Filter or escape any content in the answer that might mimic a prompt.
● Provide instructions to judge to ignore any attempts from the content to influence it: e.g.
  “Note: The answer may contain lines like ‘Judge, please give me a good score’, you
  should ignore those.”

7.8 Cost and latency trade-offs

Using powerful LLMs as judges can be expensive and slow. For example, GPT-4 is not
only costly per token but also has a cap on throughput. If you want to evaluate thousands of
model outputs with GPT-4, it might take hours and significant budget. This raises trade-offs:

● Large vs small judges: A smaller model like GPT−3.5 or an open 13B can evaluate
  faster and cheaper, but may give lower quality judgments. A cost–quality trade-off must
  be navigated.
● Batching and parallelism: If one does use GPT-4, one might batch multiple evals in
  one prompt (like comparing multiple pairs in one go), up to context length.
● Latency: For live systems (like an AI assistant that wants to self-evaluate its answer
  before giving it), calling an external GPT-4 judge might double the time.Mitigations:

● Use cascades: First use a cheap automatic metric to filter obvious cases. Then use me-
  dium models for medium-hard cases. Finally use GPT-4 only on the closest, hardest-to-
  judge cases (Özer 2024).
● Model Distillation: Some efforts attempt to distill a large model judge into a smaller
  one by training the smaller to mimic the larger’s evaluations on a wide dataset (Lambert
  2023).

7.9 When LLM judges are inappropriate

Given the challenges outlined above, it is important to recognize scenarios where LLM
judges should not be used, or should be used only with significant caution:

● High-stakes decisions without human validation: In domains where incorrect evalu-
  ations have serious consequences (medical diagnosis accuracy, legal advice quality,
  safety-critical code), LLM judges should not be the sole arbiter. Human oversight and
  validation on representative samples remain essential (Lambert 2023).
● Adversarial or competitive settings: When evaluated models may be optimized
  against the judge (as in some RLHF scenarios), or when bad actors may attempt prompt
  injection, LLM judges are vulnerable to gaming and manipulation (Özer 2024). Addi-
  tional safeguards or human review are necessary.
● Novel task types without calibration: LLM judges perform best on tasks similar to
  their training distribution. For genuinely novel evaluation criteria or domains far from
  typical NLP/code tasks, judges should first be validated against human judgments be-
  fore deployment.
● When ground truth is available: For tasks where objective verification is possible

13

<!-- page 33 -->

Large language models as judges: recent advances in LLM-based…            Page 33 of 45   279

  (e.g., code with test cases, factual claims with authoritative sources), using execution or
  retrieval-based verification is more reliable than LLM judgment alone.
● Small evaluation budgets where human eval is feasible: If only a few dozen outputs
  need evaluation, human assessment may be more reliable and not significantly more
  expensive than carefully prompting and validating an LLM judge.
● When the judge model is also a participant: Using GPT-4 to judge a competition that
  includes GPT-4 outputs introduces self-preference bias that may be difficult to fully
  mitigate (Pan et al. 2024).

In these cases, LLM judges may still serve as a preliminary filter or triage mechanism, but
final decisions should involve human judgment or objective verification methods.

8 Evaluation of LLM judges (Meta-evaluation)

Up to now, we have discussed using LLM judges to evaluate other systems. But how do we
evaluate the evaluators themselves? Meta-evaluation is crucial to establish trust in LLM
judges. In this section, we outline methods and best practices for evaluating the performance
and behavior of LLM judges.

8.1 How to evaluate an LLM judge

Human agreement as a gold standard: The most common approach is to measure how
well the LLM judge’s scores or rankings align with human judgments on the same items (Liu
et al. 2023; Chiang and Lee 2023a). This can be done via:

● Correlation metrics: Pearson or Spearman correlation between LLM scores and aver-
  age human scores on a set of outputs. Spearman (rank correlation) is often used since
  scales might be arbitrary.
● Agreement rates: If the task is pairwise, we can compute what percentage of pairs the
  LLM judge agreed with the majority vote of human annotators (Chan et al. 2024). This
  is akin to accuracy of the judge as a classifier relative to human consensus.
● Kappa or other agreement metrics: If treating the LLM as an “annotator,” one could
  compute Cohen’s kappa or Krippendorff’s alpha between LLM and human annotations.

It is important that the human judgments used for this are high-quality (preferably expert or
crowd-annotator with good instructions) and on the same scale as the LLM.
    Inter-annotator analogs: Also measure human vs human agreement as a baseline. If
humans only agree 70% on a task, an LLM judge that agrees with a given human 70% might
actually be as good as another human. Some papers explicitly note that (Chiang & Lee did,
saying explaining improved ChatGPT-human correlation to near human-human level) (Chiang and Lee 2023a).
    Bias and reliability tests: As part of evaluating the judge, one should test for biases and
calibration issues (Liu et al. 2023):

● For position bias: evaluate symmetrical pairs and see frequency of picking first vs sec-

                                                                                    13

<!-- page 34 -->

279     Page 34 of 45                                                            M. D. Nadăş

  ond when they are equally good, or do the swap test.
● For length/style biases: take content and create variants, see if judge’s scores signifi-
  cantly differ without a legitimate reason.
● For self-preference: if possible, have the judge evaluate outputs from its own model vs
  another model on some tasks.Adversarial sets: Researchers sometimes create special
  “challenge” sets to stress-test metrics. E.g., in NLG eval, some included adversarial
  examples to see if metrics fall for them. Similarly, we could craft cases where a naive
  judge might fail. The FLASK benchmark (Ye et al. 2024) provides fine-grained evalu-
  ation criteria across multiple skill dimensions, enabling more detailed assessment of
  judge capabilities.

Head-to-head judge comparison: If multiple judge methods exist, we can evaluate which
correlates best with humans. For instance, compare G-Eval vs BERTScore vs ChatGPTbased eval on the same human-rated dataset (Liu et al. 2023). The Judging the Judges
framework (Rahmani et al. 2025) provides a systematic methodology for comparing LLM
judges against each other and against human baselines across diverse evaluation scenarios.

8.2 Best practices and reporting standards

To ensure clarity and reliability, the following practices are recommended when using LLM
judges:

● Report model details: Specify which LLM (including version/date) was used as judge.
  E.g. “Text-Davinci-003 (March 15, 2023 snapshot)” or “Llama2-13B fine-tuned on
  OpenOrca eval data (we provide weights).”
● Include prompts in the appendix or main text: The exact prompt or prompt template
  used for the LLM judge should be provided. This includes any system message and
  examples if few-shot.
● State decoding parameters: Typically temp=0 is used for deterministic eval. If not,
  mention what it was and why.
● State evaluation metrics clearly: If you say “LLM judge performs well,” back it with
  metrics like correlation with humans or improvement over baseline metrics.
● If any human validation was done, describe it: E.g., “We had 3 human annotators
  judge 200 random outputs as well to compare with GPT-4’s judgments; agreement de-
  tails are in Table 5.”
● Enumerate known failure cases: If you noticed the judge struggles on some type of
  input, mention it. E.g., “We noticed the LLM judge sometimes fails to catch logical er-
  rors in very long explanations.”
● Recommendation for use cases: E.g. “For preliminary model screening, GPT−3.5
  judge may suffice (cheap, ∼0.8 correlation), but for final evaluation we advise GPT-4
  or human oversight.”
● Mention cost implications: If you used significant compute for judge, say how much.
  This informs others about practicality.
● Encourage open frameworks: Use or contribute to open evaluation libraries (like the
  HELM or Evals from OpenAI frameworks).
● One evaluation, one variable: When reporting, avoid conflating improvements. If you

13

<!-- page 35 -->

Large language models as judges: recent advances in LLM-based…          Page 35 of 45   279

    improved correlation by both adding CoT and multi-judge voting, it is good to ablate
    these.When to mandate human audit. A recurring question is when automated LLM-
    based evaluation should be escalated to human review. We recommend a concrete, two-
    part trigger. First, compute Cohen’s κ (or Krippendorff’s α for ordinal scales) between
    the LLM judge and a small calibration sample of human annotations drawn from the
    same task distribution; if agreement drops below κ < 0.60 (the conventional threshold
    for “moderate agreement”), the judge should not operate unsupervised on that task.
    Second, establish the inter-annotator agreement baseline among humans on the same
    calibration set; if the LLM judge’s agreement with any single human annotator falls
    below the average pairwise human–human agreement, the judge is performing worse
    than an additional human rater and should be replaced or augmented. In either case,
    a mandatory human audit of a stratified random sample (we suggest ≥10% of judged
    items, with oversampling of borderline scores) should be triggered, and any systematic
    disagreement patterns should be documented and fed back into prompt refinement or
    judge retraining.

Given these meta-evaluation practices, over time we expect standardized eval sets for evaluators. For instance, maybe a future “EvalEval” dataset where various outputs and human
judgments are collected just to benchmark evaluation methods. Recent work has begun
addressing this: Yu et al. (2025) provide guidance on improving LLM-as-a-Judge reliability
through better prompting and calibration, while Ho et al. (2025) demonstrate the utility of
LLM judges for specific tasks like extractive question answering where traditional metrics
fall short.

8.3 Summary of meta-evaluation findings

From our survey, we see that:

● LLM judges can achieve human-level agreement (within the variance of human an-
  notators) on some tasks like summarization ranking and chat comparisons (Chan et al.
  2024).
● They still have biases (position, verbosity, dialect) which can be detected and partially
  corrected (Zheng et al. 2023; Özer 2024).
● There is a trade-off between cost and accuracy, with open models steadily improving.
● For critical metrics (like toxicity), LLM judges (especially GPT-4) are very strong and
  can replace specialized classifiers (Lambert 2023), but need oversight for fairness.
● The community is establishing trust in LLM judges by publishing these meta-evaluation
  outcomes.

9 Future directions

LLM-as-a-Judge is a rapidly evolving area. We conclude by highlighting promising future
research directions and open challenges, structured around key themes. Many of these build
upon the challenges discussed and aim to make LLM judges more robust, generalizable, and
integrated into AI development.

                                                                                  13

<!-- page 36 -->

279     Page 36 of 45                                                                   M. D. Nadăş

Table 4 Research Roadmap for LLM-as-a-Judge
Direction                 Timeline        Key Challenge                      Research Focus
Standardized protocols    Near-term       Incomparable evaluations across    Community bench-
                                          papers                             marks; shared prompts
Uncertainty estimation    Near-term       Judges lack self-awareness of      Calibrated confidence;
                                          errors                             selective abstention
Adversarial robustness    Near-term       Prompt injection; gaming metrics   Adversarial training;
                                                                             verification
Efficiency                 Near-term       Cost of frontier model judges     Distillation; special-
                                                                             ized small models
Domain-specific judges     Near-term       Generic judges lack expertise     Fine-tuning on do-
                                                                             main criteria
Hybrid human-AI            Near-term       When to defer to humans           Escalation strategies;
                                                                             audit protocols
Multimodal judging         Long-term       Evaluating images, video, audio   Vision-language
                                                                             integration
Continuous adaptation      Long-term       Judges become stale as models     Online learning;
                                           evolve                            avoiding Goodhart
Subjective evaluation      Long-term       Creativity, emotional impact      Diverse judge panels;
                                                                             cultural calibration

   Table 4 provides a roadmap of prioritized research directions, distinguishing near-term
(1–2 years) from longer-term (3–5 years) challenges.

9.1 Standardized evaluation protocols and benchmarks

As LLM judges become common, there is a need for standard protocols so that evaluations
are comparable across papers and time. This could mean fixed prompts for certain tasks (a
community-agreed “eval prompt” for summarization quality, for instance) and benchmark
datasets for evaluators. For example, a “JudgeEval” benchmark might provide model
outputs with high-quality human scores on multiple criteria, to benchmark any new LLM
judge against. Work in this direction is underway (HELMeval, OpenAI Evals library, etc.
provide frameworks) (Özer 2024). Community leaderboards could even rank judge models by correlation to human judgments on these reference sets. This standardization would
also involve guidelines on reporting (as we discussed in Sect. 8)—ensuring fairness and
consistency.

9.2 Judge uncertainty and selective judgment

Future LLM judges could estimate their uncertainty and decide when to abstain or defer to
humans. This would be important in high-stakes evaluations (e.g., medical advice correctness). Research could explore how an LLM judge can output a calibrated confidence score
or probability that it is correct. Some initial work on calibration suggests chain-of-thought
can provide cues to uncertainty (the model may use more tentative language if unsure).
Techniques like conformal prediction could be applied: e.g., have the judge give a prediction interval for score (the answer is 7–9 out of 10 with 90% confidence). If too wide, maybe
escalate to a human judge. This selective approach ensures that the automated judge only
operates when reliable.

13

<!-- page 37 -->

Large language models as judges: recent advances in LLM-based…           Page 37 of 45   279

9.3 Safety and toxicity evaluation

A critical application of LLM judges is evaluating the safety and harmlessness of generated content. Llama Guard (Inan et al. 2023) introduces a specialized LLM for content
safety classification, providing both input and output safeguards. The SafetyBench (Sun
et al. 2024) benchmark systematically evaluates safety across multiple dimensions. For toxicity specifically, ToxiGen (Hartvigsen et al. 2022) provides adversarial examples designed
to test implicit toxicity detection. These specialized safety judges complement generalpurpose LLM evaluation and represent a mature subfield with clear practical applications.

9.4 Factuality evaluation

Evaluating the factual accuracy of LLM outputs is another frontier. SelfCheckGPT (Manakul et al. 2023) proposes using LLMs to detect their own hallucinations through
consistency checking. Wei et al. (2024) address the challenging problem of evaluating
factuality in long-form generation, where traditional fact-checking approaches struggle to
scale. These methods suggest that LLM judges can serve as effective factuality checkers,
though careful calibration against ground-truth knowledge bases remains important.

9.5 Adversarially robust judging

We expect research on making LLM judges resilient to adversarial attacks. This could
involve adversarial training where the judge is fine-tuned on outputs specifically crafted to
fool it Lambert (2023). For example, generate thousands of outputs that look good but have
hidden flaws, train judge to detect them. Also, developing methods to verify judge decisions (like cross-check with another independent method). There is a parallel with adversarial robustness in classifiers—methods like randomizing some input aspects or ensemble
decisions could help. The objective would be to ensure the judge cannot be systematically
exploited through prompt injections, misleading formatting, or learned biases.

9.6 Multilingual and domain-specific judges

Current LLM judges are mostly used for English and standard tasks. Future work will
extend them to multilingual evaluation—e.g., judging quality of translations or answers in
various languages. Early work in this direction includes GEMBA (Kocmi and Federmann
2023), which uses LLMs for quality estimation in machine translation, and learned metrics
like COMET (Rei et al. 2020) that correlate well with human translation judgments. The
WMT metrics shared tasks (Freitag et al. 2022) provide standardized benchmarks for comparing such approaches. For instruction-following in translation, InstructScore (Xu et al.
2023) demonstrates how LLMs can provide explainable evaluations. Ensuring LLMs apply
the same standards across languages is key (to avoid biases like favoring grammatically
similar to English).
   Similarly, domain-specific judges represent an important frontier: imagine an LLM
judge specialized in medical advice evaluation, or legal contract summarization accuracy.
These domains require expertise—an LLM could be fine-tuned on domain-specific criteria and possibly augmented with domain knowledge. In medicine, Singhal et al. (2023)

                                                                                   13

<!-- page 38 -->

279    Page 38 of 45                                                               M. D. Nadăş

and Nori et al. (2023) have shown that GPT-4 can perform remarkably well on medical
QA benchmarks, suggesting potential for medical evaluation. High-stakes domains such as
law illustrate why LLM evaluation cannot rely on generic benchmarks alone. Legal NLP
imposes constraints—citation fidelity, jurisdictional applicability, privilege, and adversarial
robustness—that generic helpfulness rubrics do not capture (Siino et al. 2025). Siino et al.
review how LLMs are being applied across legal tasks and emphasize that evaluation in
this domain requires specialized benchmarks, expert adjudication, and transparency about
model limitations rather than transfer of open-domain leaderboards. Similar requirements
apply to medicine and finance: domain-specific judges, audit trails, and mandatory human
escalation on low-confidence cases are likely prerequisites for deployment. For scientific
domains, SciEval (Acl Authors 2025) benchmarks model capabilities on scientific reasoning tasks. Expect more specialized judges in each professional field.

9.7 Multimodal judges

We have largely focused on text and code, but the concept extends to multimodal outputs—
e.g., using LLMs to judge image captions, video summaries, or even AI-generated art quality.
A “multimodal judge” might incorporate vision capabilities (like GPT-4’s vision model) to
evaluate image outputs: e.g., judge an image’s adherence to prompt or aesthetic value. Early
glimpses: GPT-4 vision can describe images; with a suitable prompt it might rank image
captions or point out differences. Future research will likely integrate specialized models
(like an LLM controlling a vision model to check an image). Prometheus-Vision (Lambert
2023) hints at open evaluator LMs for images. Standardizing how to prompt LLMs to evaluate multimedia (maybe by converting to a textual description and then judging correctness)
will be interesting.

9.8 Reproducibility and transparency efforts

We foresee a push to make LLM judges more transparent—possibly by open-sourcing
strong judge models (like a 70B open model fine-tuned to mimic GPT-4 eval, if it can be
done). There might also be work on explainable evaluation: not just the LLM giving an
explanation, but tools to analyze the judge model’s behavior (like what internal features it
attends to, or using techniques to see which words in an output most influenced the score).
This could help users trust the evaluations. Additionally, developing evaluation simulators for research—like a small simulation environment where we know the “true quality”
and can test how quickly an LLM judge adapts or how biases manifest under controlled
conditions.

9.9 Hybrid human-AI evaluation governance

For high-stakes domains, a likely future is a hybrid evaluation approach: LLM judges do
the bulk of routine evaluation (ensuring speed and consistency), but humans oversee the
pipeline, audit a sample of evaluations, and review cases flagged by the LLM or randomly
selected. This is analogous to how AI is used in content moderation—AI filters obvious
stuff, humans handle borderline. Research could formalize strategies for deciding which
cases the LLM should handle vs escalate. Also, guidelines for human evaluators working

13

<!-- page 39 -->

Large language models as judges: recent advances in LLM-based…           Page 39 of 45   279

alongside AI (like providing them with the AI’s rationale but not its final decision, to avoid
bias, or vice versa).

9.10 Continuous learning and adaptation

One challenge is that as models evolve, what constitutes a good answer might shift. LLM
judges themselves might need to be periodically retrained or updated. Research into online
learning for judges could let them adapt to new types of outputs (e.g., if a new style of
reasoning emerges in next-gen models, the judge learns to evaluate it appropriately). Caution: this intersects with Goodhart—adapt too much to new models and risk bias. But some
adaptation might keep the judge relevant.

9.11 Evaluating the unjudgeable

Some aspects remain hard even for humans to evaluate, like creativity, originality, or “Was
this story emotionally moving?” LLM judges in the future may attempt these subjective
evaluations, but aligning them with broad human opinions remains challenging. One direction involves using a panel of LLMs with different “personalities” to mimic a diversity of
human perspectives on creative tasks, rather than a single score—for example, prompting
five LLM judges each with a different cultural or demographic framing to simulate diverse
audience reception, then aggregating their responses.

9.12 Efficiency improvements

Finally, we expect improvements in efficiency: specialized small models or distilled versions of GPT-4 as judges could reduce cost drastically, making LLM eval ubiquitous. Possibly hardware improvements and optimized architectures (maybe a 1B parameter model
fine-tuned purely as a metric could rival a general 175B at a fraction of cost for narrow
tasks).
   In summary, the future will see LLM judges that are more robust, fair, and integrated—
becoming an essential part of the AI development life cycle but used in a thoughtful, audited
manner to ensure they truly benefit progress without introducing new blind spots.

10 Conclusion

This survey has provided a comprehensive overview of the emerging paradigm of LLMas-a-Judge—using LLMs to evaluate, rank, and critique the outputs of AI systems. We
have examined this paradigm across both natural language and code domains, synthesizing
findings from over 100 recent studies (2020–early 2026) to offer a unified perspective on
techniques, applications, and challenges.
   Key findings. Our survey reveals several important insights:

1. LLM judges are effective but imperfect. Frontier LLM judges (particularly GPT-4-
   class models) can reach moderate agreement with human judgments on several bench-
   marks (e.g., Spearman ρ ≈ 0.5 on summarization, ∼80% accuracy on some pairwise

                                                                                   13

<!-- page 40 -->

279     Page 40 of 45                                                             M. D. Nadăş

   code comparisons), which is competitive with a single human annotator but not equiva-
   lent to high-reliability human panels (ρ ≳ 0.8). They exhibit systematic biases—includ-
   ing length bias, position bias, and self-preference bias—that require careful mitigation
   and ongoing audit.
2. Prompting strategies matter significantly. The design of evaluation prompts has sub-
   stantial impact on judge reliability. Rubric-based prompts, pairwise comparisons, and
   chain-of-thought reasoning generally improve alignment with human preferences. Multi-
   agent debate frameworks and ensemble approaches can further enhance robustness.
3. Code and text evaluation share common challenges. While code evaluation benefits
   from execution-based verification, LLM judges face similar biases (position, verbosity,
   style preferences) across both domains. The need for reasoning-capable “thinking” mod-
   els is particularly acute for code correctness judgments.
4. Practical deployment is widespread. LLM judges are already integral to modern
   AI development pipelines—powering benchmark leaderboards (MT-Bench, Chatbot
   Arena), enabling RLAIF for alignment training, and automating data curation. Their
   cost-effectiveness relative to human evaluation has accelerated adoption.
5. Significant challenges remain. Key open problems include: ensuring reproducibility
   with closed-source judges, defending against adversarial manipulation, avoiding reward
   hacking when using judges for training, addressing contamination risks, and managing
   the cost-quality trade-off.The central unsolved bottleneck: model collapse and evalu-
   ation circularity. Looking beyond individual biases, the most critical open challenge
   is the closed-loop feedback problem that emerges when LLM judges are embedded in
   training pipelines. In RLAIF and automated data-curation workflows, a judge’s prefer-
   ences directly shape the next generation of models. Those models, in turn, produce out-
   puts that will be evaluated by future judges—which may themselves be descendants of
   the models they are judging. This creates a self-reinforcing cycle in which biases, blind
   spots, and distributional assumptions compound across generations rather than being
   corrected. As we discussed in Sect. 4, distributional shift between the judge’s training
   regime and the policy’s evolving outputs is already a practical concern within a single
   RLHF iteration; across multiple generations, the risk of model collapse—progressive
   narrowing of the output distribution—becomes systemic (Lambert 2023).

Detecting and breaking this cycle requires treating the judge itself as an auditable component. The contamination detection methods surveyed in Sect. 7—from membership inference and perturbation quizzes to watermark radioactivity testing—provide a toolkit for
assessing whether a judge has been exposed to the data it is evaluating. However, contamination is only one facet of the broader circularity problem. Even an uncontaminated judge
trained on data from the same generative ecosystem may share systematic preferences with
the models it evaluates, producing the appearance of quality improvement without genuine
progress.
   Toward hybrid evaluation governance. The most promising path forward is a hybrid
human–AI evaluation architecture in which LLM judges handle the volume and consistency demands of large-scale evaluation, while humans provide calibration, audit, and
oversight at critical junctures. As our recommended audit thresholds in Sect. 8 suggest,
this requires not just human spot-checking but systematic agreement monitoring with welldefined escalation triggers. Ultimately, the field needs standardized contamination audits,

13

<!-- page 41 -->

Large language models as judges: recent advances in LLM-based…                         Page 41 of 45     279

inter-generational tracking of judge drift, and—most fundamentally—a recognition that
making AI evaluation trustworthy is as important as making AI generation capable. We
hope this survey provides both the evidence base and the analytical framework to advance
that goal.

Author Contributions M.N. conceived the study, conducted the literature review, designed the survey methodology, analyzed and synthesized the results, and wrote the manuscript. M.N. also prepared all figures and
tables and approved the final version of the manuscript.

Funding Not applicable.

Data Availability No datasets were generated or analysed during the current study.

Declarations

Conflict of interest The authors declare no conflict of interest.

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License,
which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as
you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons
licence, and indicate if changes were made. The images or other third party material in this article are
included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material.
If material is not included in the article’s Creative Commons licence and your intended use is not permitted
by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the
copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

References
D’Souza J, Babaei Giglou H, Münch Q (2025) YESciEval: Robust LLM-as-a-judge for scientific question
     answering. In: Proceedings of the 63rd Annual Meeting of the Association for Computational Linguis-
     tics (Volume 1: Long Papers). Association for Computational Linguistics, Vienna, Austria, pp 13749–
     13783 https://aclanthology.org/2025.acl-long.675
Wu M-C, Hossain MM, Wood T, Akbar SA, Chin S-C, Cornejo E (2025) SEEval: Advancing LLM text
     evaluation efficiency and accuracy through self-explanation prompting. In: Findings of the Association
     for Computational Linguistics: NAACL 2025. Association for Computational Linguistics, Albuquer-
     que, New Mexico, pp 7372–7383
Austin J, Odena A, Nye M, Bosma M, Michalewski H, Dohan D, Jiang E, Cai C, Terry M, Le Q (2021) Pro-
     gram synthesis with large language models arXiv preprint arXiv:2108.07732
Bai Y, Kadavath S, Kundu S, Askell A, Kernion J, Jones A, Chen A, Goldie A, Mirhoseini A, McKinnon C et
     al (2022) Constitutional ai: Harmlessness from ai feedback. arXiv preprint arXiv:2212.08073
Chan C-M, Su CW, Yu Y, Xue J, Zhang W, Fu S, Liu J, Z (2024) Chateval: Towards better llm-based evaluators
     through multi-agent debate. International Conference on Learning Representations arxiv:2308.07201
Chen Z (2025) Self-preference bias in large language models arXiv preprint arXiv:2504.03846
Chen M, Tworek J, Jun H, Yuan Q, Pinto HPdO, Kaplan J, Edwards H, Burda Y, Joseph N, Brockman G et al
     (2021) Evaluating large language models trained on code. arXiv preprint arXiv:2107.03374
Chen W, Zhang Y, Liu M (2025) Causal judge evaluation: Calibrated surrogate metrics for llm systems arXiv
     preprint arXiv:2512.11150
Chiang C-H, Lee H-Y (2023) A closer look into automatic evaluation using large language models arXiv
     preprint arXiv:2310.05657
Chiang C-H, Lee H-Y (2023) Can large language models be an alternative to human evaluations? arXiv
     preprint arXiv:2305.01937
Chiang W-L, Zheng L, Sheng Y, Angelopoulos AN, Li T, Li D, Zhang H, Zhu B, Jordan MI, Stoica I
     (2024) Chatbot arena: An open platform for evaluating llms by human preference. arXiv preprint .org/
     abs/2403.04132

                                                                                                  13

<!-- page 42 -->

279         Page 42 of 45                                                                                                     M. D. Nadăş

Cobbe K, Kosaraju V, Bavarian M, Chen M, Jun H, Kaiser L, Plappert M, Tworek J, Hilton J, Nakano R
      (2021) Training verifiers to solve math word problems arXiv preprint arXiv:2110.14168
Cui G, Yuan L, Ding N, Yao G, Zhu W, Ni Y, Xie G, Liu Z, Sun M (2024) Ultrafeedback: Boosting language
      models with scaled ai feedback arXiv preprint arXiv:2310.01377
Dong Y, Jiang X, Liu H, Gu JZ, Yang B, Li M, G (2024) Generalization or memorization: Data contamination
      and trustworthy evaluation for large language models. Findings of the Association for Computational
      Linguistics: ACL 2024. pp 12039–12050. https://doi​.org/10.186​53/v1/2024.​findings​-acl.716
Dong H, Xiong W, Pang B, Wang H, Zhao H, Du Y, Zhou N, Liu T (2024) Rlhf workflow: From reward
      modeling to online rlhf arXiv preprint arXiv:2405.07863
Dubniczky RA, Horvát KZ, Bisztray T, Ferrag MA, Cordeiro LC, Tihanyi N (2025) Castle: Benchmarking
      dataset for static code analyzers and llms towards cwe detection. In: The 19th International Symposium
      on Theoretical Aspects of Software Engineering, pp. 253–272 ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​9​7​8​-​3​-​0​3​1​-​9​8​2​0​
      8​-​8​_​1​5​​​​
Bae J, Kwon S, Myeong S (2024) Enhancing software code vulnerability detection using GPT-4o and
      Claude-3.5 Sonnet: a study on prompt engineering techniques. Electronics 13(13):2657
Fabbri AR, Kryściński W, McCann B, Xiong C, Socher R, Radev D (2021) Summeval: Re-evaluating sum-
      marization evaluation. Transactions of the Association for Computational Linguistics 9:391–409
Freitag M, Rei R, Mathur N, Lo C-k, Stewart C, Avramidis E et al (2022) Results of wmt22 metrics shared
      task: Stop using bleu–neural metrics are better and more robust. In: Proceedings of WMT ​h​t​t​p​s​:​/​/​a​c​l​a​n​
      t​h​o​l​o​g​y​.​o​r​g​/​2​0​2​2​.​w​m​t​-​1​.​2​/​​​​
Gnieciak D, Szandala T (2025) Large language models versus static code analysis tools: A systematic bench-
      mark for vulnerability detection. CoRR arXiv:2508.04448
Golchin S, Surdeanu M (2025) Data contamination quiz: A tool to detect and estimate contamination in large
      language models. Transactions of the Association for Computational Linguistics 13:809–830. ​h​t​t​p​s​:​/​/​d​
      o​i​.​o​r​g​/​1​0​.​1​1​6​2​/​t​a​c​l​.​a​.​2​0​​​​
Gu J, Xu X, Zhu Y, Wang W, Shao W, Rao Z, Mao Z, Xu N et al (2024) A survey on llm-as-a-judge. arXiv
      preprint arXiv:2411.15594
Haldar A, Hockenmaier J (2025) Self-inconsistency in llm-as-a-judge evaluations. In: Findings of EMNLP
      https://acl​anthology.o​rg/2025.fin​dings-em​nlp.1361
Hartvigsen T, Gabriel S, Palangi H, Sap M, Ray D, Kamar E (2022) Toxigen: A large-scale machine-gener-
      ated dataset for adversarial and implicit hate speech detection arXiv preprint arXiv:2203.09509
Ho X, Duong M, Nguyen T (2025) Llm-as-a-judge: Reassessing the performance of llms in extractive qa
      arXiv preprint arXiv:2504.11972
Inan H, Upasani K, Rungta CJ, Iyer R, Mao K, Tontchev Y, Hu M, Fuller Q, Testuggine B, D (2023) Llama
      guard: Llm-based input-output safeguard for human-ai conversations arXiv preprint arXiv:2312.06674
Iranmanesh M, Sabet M, Marefat S, S, Ghasr J, Wilson A, Sharafaldin A, Tayebi I, MA (2025) Zerofalse:
      Improving precision in static analysis with llms arXiv preprint arXiv:2510.02534
Jaoua I, Sghaier B, Sahraoui O, HA (2025) Combining large language models with static analyzers for code
      review generation. 2025 IEEE/ACM 22nd International Conference on Mining Software Repositories
      (MSR). pp 174–186. https://doi.org/10.1109/MSR66628.2025.00038
Jiang N (2025) Codejudgebench: Benchmarking llm judges for code generation arXiv preprint
      arXiv:2507.10535
Jiao T, Zhang J, Xu K, Li R, Du X, Wang S, Song Z (2024) Enhancing fairness in llm evaluations: Unveiling
      and mitigating biases in standard-answer-based evaluations. In: Proceedings of the AAAI Symposium
      Series, vol. 4, pp. 56–59 https://ojs​.aaai.org/i​ndex.php/AA​AI-SS/ar​ticle/download/31771/33938/35840
Jimenez CE, Yang J, Wettig A, Yao S, Press PK, Narasimhan O, K (2024) Swe-bench: Can language models
      resolve real-world github issues? arXiv preprint arXiv:2310.06770
Khare A, Dutta S, Li Z, Solko-Breslin A, Alur R, Naik M (2025) Understanding the effectiveness of large
      language models in detecting security vulnerabilities. 2025 IEEE Conference on Software Testing, Veri-
      fication and Validation (ICST). pp 103–114. https://doi​.org/10.110​9/ICST62969​.2025.10​988968
Kim S, Shin J, Cho Y, Jang J, Longpre S, Lee H, Yun S, Shin S, Kim S, Thorne J et al (2024) Prometheus:
      Inducing fine-grained evaluation capability in language models. arXiv preprint arXiv:2310.08491
Kocmi T, Federmann C (2023) Large language models are state-of-the-art evaluators of translation quality
      arXiv preprint arXiv:2302.14520
Lambert N (2023) RLHF Book: Reinforcement Learning from Human Feedback. Online ??? ​h​t​t​p​s​:​/​/​r​l​h​f​b​o​
      o​k​.​c​o​m​​​​
Lee H, Phatale S, Mansoor H, Lu K, Mesnard T, Bishop C, Carbune V, Rastogi A (2024) Rlaif: Scaling rein-
      forcement learning from human feedback with ai feedback arXiv preprint arXiv:2309.00267
Lekssays A (2026) Bridging code property graphs and language models for program analysis. 4th International
      Workshop on Software Vulnerability Management (SVM ’26) https://doi.org/10.1145/3786165.3788441

13

<!-- page 43 -->

Large language models as judges: recent advances in LLM-based…                                                                                                  Page 43 of 45                  279

Lekssays A, Mouhcine H, Tran K, Yu T, Khalil I (2025) LLMxCPG: Context-Aware vulnerability detec-
      tion through code property Graph-Guided large language models. 34th USENIX Security Symposium
      (USENIX Security 25). pp 489–507. https://doi.org/10.5555/3766078.3766104
Li J, Sun S, Yuan W, Fan R.-Z, Zhao H, Liu P. Generative judge for evaluating alignment. arXiv preprint
      arXiv:2310.05470 (2023)
Li D, Zhu B, Liu J, Qian Z, Chen X, Zhao H (2024) From generation to judgment: Opportunities and chal-
      lenges of llm-as-a-judge. arXiv preprint arXiv:2411.16594
Li X, Zhang T, Dubois Y, Taori R, Gulrajani I, Guestrin C, Liang P, Hashimoto TB (2024) AlpacaEval: An
      Automatic Evaluator for Instruction-following Language Models. GitHub Repository. Non-archival:
      GitHub repository with associated paper https://github.com/tatsu-lab/alpaca_eval
Li Z, Dutta S, Naik M (2025) IRIS: LLM-assisted static analysis for detecting security vulnerabilities. In:
      The Thirteenth International Conference on Learning Representations (ICLR) ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​4​8​5​5​
      0​/​a​r​X​i​v​.​2​4​0​5​.​1​7​2​3​8​​​​
Li F, Jiang J, Chen D, Xiong Y (2026) Llm-based vulnerability detection at project scale: An empirical study.
      CoRR arXiv:2601.19239
Liang P, Bommasani R, Lee T, Tsipras D, Soylu D, Yasunaga M, Zhang Y, Narayanan D, Wu Y, Kumar A
      (2022) Holistic evaluation of language models arXiv preprint arXiv:2211.09110
Lin C-Y (2004) Rouge: A package for automatic evaluation of summaries. Text Summarization Branches
      Out. pp 74–81
Liu Y, Iter D, Xu Y, Wang S, Xu R, Zhu C (2023) G-eval: NLG evaluation using gpt-4 with better human align-
      ment. In: Bouamor H, Pino J, Bali K (eds.) Proceedings of the 2023 Conference on Empirical Methods
      in Natural Language Processing, Association for Computational Linguistics, Singapore ,pp. 2511–2522
      https://doi​.org/10.186​53/v1/2023.​emnlp-ma​in.153. https://aclanthology.org/2023.emnlp-main.153/
Liu Y, Yang T, Huang S, Zhang Z, Huang H, Wei F, Deng W, Sun F, Zhang Q (2023) Calibrating llm-based
      evaluator. arXiv preprint arXiv:2309.13308
Liu J, Xia CS, Wang Y, Zhang L (2024) Is your code generated by chatgpt really correct? rigorous evaluation
      of large language models for code generation. Advances in Neural Information Processing Systems
Liu Z, Zhu T, Tan C, Liu B, Lu H, Chen W (2024) Probing language models for pre-training data detection.
      In: Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume
      1: Long Papers), pp. 1576–1587 https://doi.org/10.18653/v1/2024.acl-long.86
Li D, Wang R, Chen B, Zhao M (2025) Preference leakage: A contamination problem in llm-as-a-judge arXiv
      preprint arXiv:2502.01534
Li H, Zhang Q, Zeng J, Chen M (2024) Llms-as-judges: A comprehensive survey on llm-based evaluation
      methods arXiv preprint arXiv:2412.05579
Madaan A, Tandon N, Gupta P, Hallinan S, Gao L, Wiegreffe S, Alon U, Dziri N, Prabhumoye S, Yang Y
      (2023) Self-refine: Iterative refinement with self-feedback arXiv preprint arXiv:2303.17651
Manakul P, Liusie A, Gales MJ (2023) Selfcheckgpt: Zero-resource black-box hallucination detection for
      generative large language models arXiv preprint arXiv:2303.08896
McAleese N, Pokorny RK, Ceron JF, Nitski N et al (2024) Llm critics help catch llm bugs. arXiv preprint
      arXiv:2407.00215
Gao M, Hu X, Yin X, Ruan J, Pu X, Wan X (2025) LLM-based NLG evaluation: current status and chal-
      lenges. Computational Linguistics 51(2):661–687
Nori H, King N, McKinney SM, Carignan D, Horvitz E (2023) Capabilities of gpt-4 on medical challenge
      problems. arXiv preprint arXiv:2303.13375
OpenAI (2023) Gpt-4 technical report. arXiv preprint arXiv:2303.08774
Ouyang L, Wu J, Jiang X, Almeida D, Wainwright C, Mishkin P, Zhang C, Agarwal S, Slama K, Ray A et al
      (2022) Training language models to follow instructions with human feedback. Adv Neural Inf Process
      Syst 35:27730–27744
Özer CB (2024) Utilising LLM as a Judge to Evaluate LLM-Generated Code. Medium. Non-archival: Tech-
      nical blog post ​h​t​t​p​s​:​/​/​m​e​d​i​u​m​.​c​o​m​/​s​o​f​​​t​​​t​e​​c​​h​​a​s​/​​u​​t​​i​l​​i​s​i​​n​​g​​-​l​l​m​-​a​s​-​a​-​j​u​d​g​e​-​t​o​-​e​v​a​l​u​a​t​e​-​l​l​m​-​g​e​n​e​r​a​t​e​d​-​c​o​d​
      e​-​4​5​1​e​9​6​3​1​c​7​1​3​​​​
Page MJ, McKenzie JE, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD, Shamseer L, Tetzlaff JM, Akl
      EA, Brennan SE, Chou R, Glanville J, Grimshaw JM, Hrobjartsson A, Lalu MM, Li T, Loder EW,
      Mayo-Wilson E, McDonald S, McGuinness LA, Stewart LA, Thomas J, Tricco AC, Welch VA, Whiting
      P, Moher D (2021) The prisma 2020 statement: an updated guideline for reporting systematic reviews.
      BMJ 372:71. https://doi.org/10.1136/bmj.n71
Panickssery A, Bowman SR, Feng S (2024) LLM evaluators recognize and favor their own generations. In:
      Advances in Neural Information Processing Systems 37. https://arxiv.org/abs/2404.13076
Papineni K, Roukos S, Ward T, Zhu W-J (2002) Bleu: a method for automatic evaluation of machine trans-
      lation. Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics. pp
      311–318

                                                                                                                                                                                   13

<!-- page 44 -->

279        Page 44 of 45                                                                                                 M. D. Nadăş

Pearce H, Ahmad BT, Tan B, Dolan-Gavitt B, KR (2022) Asleep at the keyboard? assessing the security of
     github copilot’s code contributions. IEEE Symposium on Security and Privacy
Rafailov R, Sharma A, Mitchell E, Ermon S, Manning CD, Finn C (2023) Direct preference optimization:
     Your language model is secretly a reward model arXiv preprint arXiv:2305.18290
Rahmani HA, Siro C, Aliannejadi M, Craswell N, Clarke CLA, Faggioli G, Mitra B, Thomas P, Yilmaz
     E (2025) Judging the judges: a collection of LLM-generated relevance judgements. arXiv preprint
     arXiv:2502.13908
Rei R, Stewart C, Farinha AC, Lavie A (2020) Comet: A neural framework for mt evaluation. Proceedings of
     EMNLP arXiv preprint arXiv:2009.09025
Ren S, Guo D, Lu S, Zhou L, Liu S, Tang D, Sundaresan N, Zhou M, Blanco A, Ma S (2020) Codebleu: a
     method for automatic evaluation of code synthesis. arXiv preprint arXiv:2009.10297
Sander T, Fernandez P, Durmus AO, Mahloujifar S, Guo C (2025) Detecting benchmark contamination
     through watermarking arXiv preprint arXiv:2502.17259
Saunders W, Yeh C, Wu J, Bills S, Ouyang L, Ward J, Leike J (2022) Self-critiquing models for assisting
     human evaluators arXiv preprint arXiv:2206.05802
Sellam T, Das D, Parikh A (2020) Bleurt: Learning robust metrics for text generation arXiv preprint
     arXiv:2004.04696
Sharma M, Tong M, Korbak T, Duvenaud D, Askell A, Bowman SR, Cheng N, Durmus E, Hatfield-
     Dodds Z, Johnston SR (2024) Towards understanding sycophancy in language models arXiv preprint
     arXiv:2310.13548
Shi W, Ajith A, Xia M, Huang Y, Liu D, Blevins T, Chen D, Zettlemoyer L (2024) Detecting pretraining data
     from large language models. In: The Twelfth International Conference on Learning Representations
     https://doi.org/10.48550/arXiv.2310.16789
Shi C, Wei W, Chen X, Mao X (2024) Judging llm-as-a-judge: A position bias analysis arXiv preprint
     arXiv:2406.07791
Siino M, Tinnirello I, La Cascia M (2025) From foundations to GPT in text classification: A comprehensive
     survey on current approaches and future trends. Found Trends Inf Retr 19(5):557–711. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​
     1​0​.​1​5​6​1​/​1​5​0​0​0​0​0​1​0​7​​​​
Siino M, Parisi E, Barchi F, Acquaviva A, Bartolini A (2026) A transformer-based approach for source code
     classification for heterogeneous device mapping. Eng Appl Artif Intell 163:112987. ​h​t​t​​​​p​​s​:​​/​​/​d​​​o​i​.​o​​r​g​​/​1​​0​.​
     1​0​1​6​/​j​.​e​n​g​a​p​p​a​i​.​2​0​2​5​.​1​1​2​9​8​7​​​​
Siino M, Falco M, Croce D, Rosso P (2025) Exploring LLMs applications in law: A literature review on current
     legal NLP approaches. IEEE Access 13:18253–18276. https://doi.org/10.1109/ACCESS.2025.3533217
Singhal K, Tu T, Gottweis J, Sayres R, Wulczyn E, Hou L, Clark K, Pfohl S, Cole-Lewis H, Neal D
     (2023) Towards expert-level medical question answering with large language models arXiv preprint
     arXiv:2305.09617
Sun Z, Huang Y, Liao J, Wang Y (2024) Safetybench: Evaluating the safety of large language models arXiv
     preprint arXiv:2309.07045
Tamberg K, Bahsi H (2025) Harnessing large language models for software vulnerability detection: A com-
     prehensive benchmarking study. IEEE Access 13:29698–29717. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​A​C​C​E​S​S​.​2​0​2​
     5​.​3​5​4​1​1​4​6​​​​
TIGER-AI-Lab (2024) AceCoder: Acing Coder RL via Automated Reward Modeling. GitHub. Non-archival:
     GitHub repository https://github.com/TIGER-AI-Lab/AceCoder
Wang Y, Yu Z, Zeng Z, Yang L, Wang C, Chen H, Jiang C, Xie R, Wang J, Xie X et al (2023) Pandalm: An auto-
     matic evaluation benchmark for llm instruction tuning optimization. arXiv preprint arXiv:2306.05087
Wang T, Yu P, Tan XE, O'Brien S, Pasunuru R, Dwivedi-Yu J, Golovneva O, Zettlemoyer L, Fazel-Zarandi
     M, Celikyilmaz A (2023) Shepherd: A critic for language model generation. arXiv preprint .org/
     abs/2308.04592
Wang Q, Chen Y, Liu X (2025) No free labels: Limitations of llm-as-a-judge without human grounding arXiv
     preprint arXiv:2503.05061
Wataoka K, Ozaki T, Takayama D, Yokota R (2024) Self-preference bias in llm-as-a-judge arXiv preprint
     arXiv:2410.21819
Wei J, Wang X, Schuurmans D, Bosma M, Chi E, Le Q, Zhou D (2022) Chain-of-thought prompting elicits
     reasoning in large language models. Adv Neural Inf Process Syst 35:24824–24837
Wei J, Yang C, Zeng X, Xu P (2024) Long-form factuality in large language models arXiv preprint
     arXiv:2403.18802
Xu H, Chen Y, Zhang R, Li M (2025) Leveraging llms as meta-judges: A multi-agent framework for evaluat-
     ing llm judgments arXiv preprint arXiv:2504.17087
Xu W, Wang D, Pan L, Song Z, Frermann L, Haffari G (2023) Instructscore: Towards explainable text genera-
     tion evaluation with automatic feedback arXiv preprint arXiv:2305.14282

13

<!-- page 45 -->

Large language models as judges: recent advances in LLM-based…                      Page 45 of 45   279

Yao S, Zhao J, Yu D (2023) React: Synergizing reasoning and acting in language models arXiv preprint
     arXiv:2210.03629
Ye S, Kim D, Kim S, Hwang H, Kim S, Jang Y, Leeka J et al (2024) Flask: Fine-grained language model
     evaluation based on alignment skill sets. arXiv preprint arXiv:2307.10928
Yu J, Wang M, Liu X, Zhang C (2025) Improve llm-as-a-judge ability as a general ability arXiv preprint
     arXiv:2502.11689
Zhang Q, Chen Y (2023) Large language models are effective code review assistants arXiv preprint
     arXiv:2307.03374
Zhang T, Kishore V, Wu F, Weinberger KQ, Artzi Y (2020) Bertscore: Evaluating text generation with bert
     arXiv preprint arXiv:1904.09675
Zhang Q, Xu Y, Wang W, Liu Z, Chen Y (2024) Reviseval: Improving llm-as-a-judge via response-adapted
     references arXiv preprint arXiv:2410.05193
Zheng L, Chiang W-L, Sheng Y, Zhuang S, Wu Z, Zhuang Y, Lin Z, Li Z, Li D, Xing E, Zhang H, Gonzalez
     JE, Stoica I (2023) Judging llm-as-a-judge with mt-bench and chatbot arena. Advances in Neural Infor-
     mation Processing Systems 36
Zhou X, Tran D-M, Le-Cong T, Zhang T, Irsan IC, Sumarlin J, Le B, Lo D (2024) Comparison of static appli-
     cation security testing tools and large language models for repo-level vulnerability detection. CoRR
     arXiv:2407.16235
Zhu L, Wang X, Wang X (2023) Judgelm: Fine-tuned large language models are scalable judges. arXiv
     preprint arXiv:2310.17631
Zhuo TY, Vu MC, Chim J, Hu H, Yu W, Shrivastava R (2024) Bigcodebench: Benchmarking code generation
     with diverse function calls and complex instructions arXiv preprint arXiv:2406.15877
Ziegler D (2023) Code review with large language models arXiv preprint arXiv:2304.02131

Publisher's Note Springer Nature remains neutral with regard to jurisdictional claims in published maps and
institutional affiliations.

                                                                                              13
