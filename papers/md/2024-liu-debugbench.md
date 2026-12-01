<!-- source: pdf/2024-liu-debugbench.pdf; pages: 27; converter: pdftotext -layout -->

# 2024-liu-debugbench

<!-- page 1 -->

DebugBench:
               Evaluating Debugging Capability of Large Language Models

            Runchu Tian1∗ Yining Ye1∗ Yujia Qin1 Xin Cong1 Yankai Lin2†
Yinxu Pan3 Yesai Wu3 Haotian Hui4 Weichuan Liu4 Zhiyuan Liu1† Maosong Sun1†
      1
        Tsinghua University 2 Renmin University of China 3 ModelBest Inc. 4 Siemens AG.
                                          trc20@mails.tsinghua.edu.cn, yeyn2001@gmail.com

                            Abstract
      Large Language Models (LLMs) have demon-
      strated exceptional coding capability. However,
      as another critical component of programming
      proficiency, the debugging capability of LLMs
      remains relatively unexplored. Previous evalu-
      ations of LLMs’ debugging ability are signifi-
      cantly limited by the risk of data leakage, the
      scale of the dataset, and the variety of tested
      bugs. To overcome these deficiencies, we intro-
      duce ‘DebugBench’, an LLM debugging bench-
      mark consisting of 4,253 instances. It covers
      four major bug categories and 18 minor types                 Figure 1: This figure illustrates the comparative debug-
      in C++, Java, and Python. To construct De-                   ging performance of gpt-3.5-turbo-0613 (Ope-
      bugBench, we collect code snippets from the                  nAI, 2022), gpt-4-0613 (OpenAI, 2023) and human
      LeetCode community, implant bugs into source                 proficiency across various bug categories. Evaluations
      data with GPT-4, and assure rigorous quality                 are also performed on open-sourced models which are
      checks. We evaluate two commercial and four                  not exhibited in this figure.
      open-source models in a zero-shot scenario.
      We find that (1) while closed-source models
      exhibit inferior debugging performance com-                  become the core engine of practical programming
      pared to humans, open-source models relatively               assistance applications like GitHub Copilot (2023).
      lower pass rate scores; (2) the complexity of                Similar to code generation, debugging1 is also a
      debugging notably fluctuates depending on the                crucial component in programming, consuming
      bug category; (3) incorporating runtime feed-                35-50% of the development duration and 50-75%
      back has a clear impact on debugging perfor-                 of the total budget (McConnell, 2004). However,
      mance which is not always helpful. As an ex-
      tension, we also compare LLM debugging and
                                                                   unlike coding, the debugging abilities of LLMs
      code generation, revealing a strong correlation              remain relatively unexplored.
      between them for closed-source models. These                    One primary obstacle in code debugging re-
      findings will benefit the development of LLMs                search is the lack of evaluation benchmarks. While
      in debugging. Our code and dataset are open-                 some basic evaluations (Prenner et al., 2022; Soba-
      sourced via GitHub repository and Hugging                    nia et al., 2023; Xia and Zhang, 2023b; Zhang et al.,
      Face dataset.
                                                                   2023) verify the effectiveness of LLM-based de-
  1   Introduction                                                 bugging methods, these evaluations have notable
                                                                   limitations that prevent us from comprehensively
  Large language models (LLMs) have demonstrated                   assessing the debugging capabilities of LLMs as
  exceptional code generation abilities. LLM-based                 exhibited in Table 1. First, as Zhang et al. (2023) re-
  coding methods (Zhou et al., 2023; Shinn et al.,                 vealed, existing debugging benchmarks (Just et al.,
  2023) have achieved human-level performance on                   2014; Lin et al., 2017) have been more or less
  benchmarks like HumanEval (Chen et al., 2021)
                                                                      1
  and MBPP (Austin et al., 2021). LLMs have also                        We use the colloquial terms ‘bug’, ‘buggy’, and ‘debug’
                                                                   to refer to programming errors that cause unintended runtime
      ∗
          indicates equal contribution.                            behavior, to code containing these errors, and to the process
      †
          Corresponding Author                                     of locating and eliminating them, respectively.

                                                              4173
                       Findings of the Association for Computational Linguistics: ACL 2024, pages 4173–4198
                               August 11-16, 2024 ©2024 Association for Computational Linguistics

<!-- page 2 -->

Work                    Test Scale   Against Data Leakage   Bug Type Diversity   Model Diversity   Scenario Diversity
 Prenner et al. (2022)          40             ✗                     ✗                  ✗                   ✗
 Sobania et al. (2023)          40             ✗                     ✗                  ✗                   ✗
 Xia and Zhang (2023a)          60             ✗                     ✗                  ✓                   ✓
 Zhang et al. (2023)           151             ✓                     ✗                  ✓                   ✓
 DebugBench                  4,253             ✓                     ✓                  ✓                   ✓

Table 1: Limitations of prior studies in LLM debugging. We introduce DebugBench, a new LLM debugging
benchmark to overcome these deficiencies.

leaked to the pre-training data of popular LLMs              DeepSeek-Coder-33B-Instruct                     (AI,
via web scraping and other means. For instance,              2023) and Mixtral-8x7B-Instruct (Jiang
ChatGPT (OpenAI, 2023) can enumerate all the                 et al., 2024) in zero-shot scenarios. Our empirical
projects in Defects4J (Just et al., 2014). While             study reveals: (1) LLM debugging falls short
it’s challenging to ascertain the exposure due to            of human performance. Open-source models
a lack of training details, there’s a significant risk       attain low pass rate scores for debugging queries.
of data leakage. Second, all existing debugging              Closed-source LLMs surpass open-source ones
evaluations have been limited to a very small scale,         but still fall short of human-level performance; (2)
ranging from 40 to 151 examples, which may hurt              The difficulty of fixing different types of errors
the generalizability of the assessments. Third, ex-          differs. Multiple errors and logical errors are
isting works reported a general pass rate across             significantly more challenging to repair than syntax
various bug categories instead of differentiating            and reference errors; (3) Runtime feedback has a
various bug types. Analyzing the variations in               clear impact on LLM’s debugging performance
performance across different bug types can reveal            but is not always helpful. While runtime feedback
the bottlenecks and guide focused improvements               consistently boosts the debugging performance
in LLM debugging.                                            of syntax and reference bugs, the feedback
   To overcome these deficiencies, we create De-             information is unhelpful for logic errors.
bugBench, a dataset of 4,253 instances for LLM                  To gain deeper insights into the overall prodebugging evaluation. We first collect code so-              gramming capabilities of LLMs, we also compare
lution snippets from LeetCode (2023), a popular              closed-source models’ performance on debugging
programming challenge platform. To reduce the                and code generation. Experimental results indicate
risk of data leakage, we ensure all of the instances         that for closed-source models: (1) fixing syntax or
in DebugBench are released after July 2022, which            reference errors is generally easier than code generis beyond the pre-training data cutoff date of tested        ation, while repairing logical or multiple errors can
models. For fine-grained evaluation of various bug           be equally hard or even harder; (2) the debugging
types, we develop a bug taxonomy based on Barr               and code generation performance of LLMs are cor-
(2004)’s classification criteria. The classification         related, which indicates the abilities of LLMs to
encompasses four major bug categories: Syntax,               approach these two tasks are positively related. All
Reference, Logic, and Multiples, along with 18 mi-           these findings are crucial for comprehending the
nor types as illustrated in Figure 1. Subsequently,          debugging capabilities of LLMs and developing
we prompt GPT-4 (OpenAI, 2023) to implant bugs               more comprehensive code models.
into the code solutions in pursuit of sufficient data
scales for each bug type. We cover snippet-level
code in C++, Java, and Python. To ensure integrity,
                                                             2   Benchmark Construction
we conduct automatic filtering and manual inspection.
   As shown in Figure 1, we evaluate two closed-             As illustrated in Figure 2, to construct DebugBench,
source language models, gpt-4-0613 (OpenAI,                  we first collect questions, code snippets, and exam2022) and gpt-3.5-turbo-0613 (OpenAI,                        ples from LeetCode (2023) community, then em2023), along with four open-source models:                   ploy GPT-4 (OpenAI, 2023) for bug implantation.
CodeLlama-7b-Instruct (Rozière et al.,                       To ensure the integrity of the benchmark, we con2023), Llama-3-8B-Instruct (Meta, 2024),                     duct automatic filtering and final human inspection.
                                                       4174

<!-- page 3 -->

Figure 2: This figure illustrates the construction of DebugBench. We first collect code snippets from LeetCode
(2023) community, then employ GPT-4 (OpenAI, 2023) for bug implantation and finally conduct human / LLM
evaluation on the benchmark. Automatic filtering and final human inspection are conducted to ensure integrity of
the benchmark. The figure also provides qualitative cases for code snippets, bug instances, and evaluation samples.
More examples are accessible in Appendix H.

2.1 Formulation of Debugging                                  Apart from reducing data leakage, our choice of
Consider the input-output pairs (xi , yi ) where each      LeetCode is driven by two other reasons: (1) Leetxi is a program input and yi is the corresponding          Code offers sufficiently challenging code problems
desired output, together they compose a set R that         even for state-of-the-art LLMs like GPT-4 (Shinn
defines the programming problem.                           et al., 2023); (2) LeetCode provides comprehen-
   Let aθ (x) = y denote a program a, based on a           sive test suites that facilitate automated evaluation,
code script θ, that maps an input x to an output y.        while other data sources like GitHub (2023) may
We identify a code script θ that exists bugs if there      suffer from arduous human labor (Hu et al., 2023)
exists a pair (xi , yi ) ∈ R such that aθ (xi ) ̸= yi .    or incomplete test suites. A qualitative example of
   Consequently, an ideal debugger D that rectifies        scraped code snippets can be found in Figure 2.
any buggy code from θ to θ∗ should satisfy that               We select the three most popular programming
D(θ) = θ∗ s.t. ∀(xi , yi ) ∈ R, aθ∗ (xi ) = yi . De-       languages (TIOBE Index, 2023), C++, Java, and
bugging can be regarded as the converting process          Python3, to reflect the LLM debug capability in
of debugger D.                                             real-world scenarios. Our dataset comprises 1,438
                                                           instances in C++, 1,401 in Java, and 1,414 in
2.2 Source Data Collection                                 Python.
We collect 3,206 samples from user-submitted solu-
                                                           2.3   Bug Implantation
tions to specific programming challenges on LeetCode (2023). Each sample contains the question,            After collecting source data from LeetCode (2023),
solution code, examples, and release date. We uti-         we adopt GPT-4 (OpenAI, 2023) to implant bugs
lize GPT-2 (Radford et al., 2019) tokenizer to to-         into code snippets. For implanting single errors
kenize these instances and report an average to-           (one bug in one code snippet), we prompt GPT-4
ken length of 468.1 tokens, a typical length scale         (OpenAI, 2023) with the correct code, desired bug
of code snippets. All of instances were released           type and instruct the model to generate a buggy
after June 2022, with an average release date of           version of the input code and a few sentences of exApril 2023. This minimizes the risk of data leak-          planation on the inserted bug. To implant multiple
age2 (Zhang et al., 2023).                                 errors, we adopt rule-based merging based on sin-
   2
                                                           gle errors, which is similar to the merge operation
     The cutoff date of pretraining data for gpt-3.5turbo-0613 and gpt-4-0613 is officially September          in version control systems. The prompt we use for
2021 (OpenAI, 2023).                                       bug implantation can be found in Appendix A.
                                                      4175

<!-- page 4 -->

Type          Minor Type         Number                        Criteria               Pass Rate/%
                       misused ==/=         137                       Bug Validity                   97.4
                      missing colons        129              Sensitive Information Security         100.0
                  unclosed parentheses      133                   Scenario Alignment                 93.2
       Syntax       illegal separation       68                     All Three criteria               92.1
                   illegal indentation       45
                      unclosed string       125        Table 3: Results of manual inspection of DebugBench.
                     illegal comment        124
                     faulty indexing        206
                    undefined objects       187
      Reference
                   undefined methods        167
                                                       code snippets pass this automatic filtering. Second,
                    illegal keywords        124        we filter the data synthesized by GPT-4 (OpenAI,
                    condition error         260        2023) since the LLM occasionally fails to perform
       Logic
                    operation error         180        bug implantation as expected. We again establish
                     variable error         100        automatic filter criteria: (1) The code with im-
                      other error            50
                                                       planted bugs must fail certain test cases to confirm
                     double bugs            750
      Multiple        triple bugs           750
                                                       its erroneous nature. (2) The buggy code should
                    quadruple bugs          718        not include in-line comments that could leak infor-
                                                       mation about the bug. (3) The explanation for the
Table 2: Bug types and their distribution in Debug-    bug must be thorough and relevant to the assigned
Bench.                                                 bug type. Following these criteria, 79.2% of the
                                                       3,000 bug-implanted instances pass the filtering
   We instruct GPT-4 to add diverse types of bugs      process.
into code snippets. Based on the bug classification
                                                       Manual Inspection. After automatic generation
criteria from Barr (2004), we categorize the bug
                                                       and filtering, we manually inspect the quality of
into 4 major categories and 18 minor types. Table
                                                       DebugBench. We apply three criteria for manual
2 depicts the scope of bug types in DebugBench.
                                                       inspection: (1) Bug Validity: The bugs must cause
This diversity enables a thorough investigation of
                                                       the intended malfunction, fail specific test cases,
LLMs’ ability to debug a wide array of program-
                                                       and align with the assigned bug type and descripming errors. The definition of each minor type can
                                                       tion. (2) Sensitive Information Security: The
be found in Appendix B.
                                                       instances must be devoid of sensitive data, such
   We choose bug synthesis rather than bugs from       as personal information. (3) Scenario Alignment:
traditional Debugging datasets like Defects4J (Just    The bugs should resemble those found in actual
et al., 2014) and QuixBugs (Lin et al., 2017) in       code debugging scenarios and should not include
pursuit of a vast degree of freedom in error diver-    obvious clues, like comments indicating the bug’s
sity design and lower risk of data leakage. The        location.
feature schema of generated instances be found in
                                                          We hire three programmers with over four years
Appendix C.
                                                       of experience in programming to conduct the man2.4 Quality Control                                    ual inspection on 180 cases over two hours each
                                                       after training on 30 cases. Their review reveals that
To ensure the quality of DebugBench, we conduct        the DebugBench benchmark is of high quality as
automatic filtering and manual inspection.             exhibited in Table 3. Failing cases can be found in
Automatic Filtering. First, we filter the source       Appendix E.
data collected from LeetCode (2023). We design
                                                       2.5   Analysis of Bug Realism
the following automatic filtering criteria: (1) The
code solution must be correct, that is, to pass the    To ensure the diversity of bug types and mitigate
whole corresponding test suites. (2) The instances     the risk of data leakage, we adopted a method of
must contain necessary information like program-       collecting code snippets from programming comming language, release time, and question id. (3)      munities and subsequently injecting bugs into them
The release date of code snippets must be no earlier   to construct our test data. However, this approach
than July 2022, the official knowledge cutoff date     has raised concerns regarding the realism of synof two closed-source models (OpenAI, 2023) in          thetically generated bugs compared to those encase of data leakage. 72.1% of the user-submitted      countered in real-world scenarios. This discrep-
                                                   4176

<!-- page 5 -->

Bugs from QuixBugs                  Bugs from DebugBench         instances. Therefore, we believe that the aforemen-
  Incorrect assignment operator       misused ==/!=                tioned concerns are substantially mitigated.
  Incorrect variable                  variable error
  Incorrect comparison operator       misused ==/!=
  Missing condition                   condition error              3       Experiments
  Missing/added +1                    operation error
  Variable swap                       variable error
  Incorrect array slice               faulty indexing              Evaluated Models. To obtain a comprehensive
  Variable prepend                    variable error
  Incorrect method called             undefined methods
                                                                   understanding of LLMs’ debugging capabilities
  Incorrect field dereference         undefined objects            and identify the potential gap between open-source
  Missing arithmetic expression       operation error
  Incorrect data structure constant   None
                                                                   and closed-source models, we conduct experi-
  Missing function call               None                         ments on two popular commercial models: gpt-
  Missing line                        None
                                                                   3.5-turbo-0613 (OpenAI, 2022) and gpt-4-
                                                                   0613 (OpenAI, 2023). For open-source models,
Table 4: The correspondence of bug type of
QuixBugs (Lin et al., 2017) in DebugBench. The bug                 we select CodeLlama-7b-Instruct (Rozière
types in QuixBugs are largely encompassed by those in              et al., 2023), Llama-3-8B-Instruct (Meta,
DebugBench.                                                        2024), DeepSeek-Coder-33B-Instrct (AI,
                                                                   2023) and Mixtral-8x7B-Instruct (Jiang
                                                                   et al., 2024) for assessment.
ancy may result in DebugBench evaluations not
adequately reflecting a model’s capability to fix
                                                                   Metric. The metric for DebugBench is based
bugs in actual situations.
                                                                   on the test suites3 provided by LeetCode (2023).
   To address these concerns, we conducted a com-
                                                                   These suites include a mix of 1-3 known test cases
parative analysis between the characteristics of
                                                                   and 8-100 unknown test cases for each instance.
bugs in DebugBench and those from other real-
                                                                       Specifically, we use Pass Rate to quantify
world bug datasets. Specifically, we examined
                                                                   the debug ability of language models. For
QuixBugs (Lin et al., 2017), which contains bugs
                                                                   a buggy snippet θi and its fixed version θi∗ ,
from the Quixey Challenge based on real-world
                                                                   we have a corresponding set of test cases
scenarios. Our findings are as follows: (1) Bug
                                                                   (x0i , yi0 ), (x1i , yi1 ), ..., (xmi , yi ). Whether the bug
                                                                                                            m
Types: DebugBench, which significantly greater
                                                                   instance      is successfully repaired can be referred to
diversity in bug types, includes the majority of bug                   V                  j          j
                                                                   as m   j=0 θi (xi ) = yi ], an aggregate result of all
                                                                                [a  ∗
types present in QuixBugs as detailed in Table 4.
                                                                   test cases. The Pass Rate, P R, that represents the
(2) Bug Recognition: We utilized GPT-4 (OpenAI,
                                                                   test result on n bug instances are defined as:
2023) and Claude 3 Sonnet (Anthropic, 2024) to
identify bugs of the same type in both datasets and                               n     Vm          j      j
                                                                                  X      j=0 [aθi (xi ) = yi ]
                                                                                                ∗
observed the recognition success rate, as presented                        PR =                                  × 100%
in Table 5. We conducted a total of 420 compar-                                   i=0
                                                                                                 n
isons for each judger. Details about this analysis
can be found in Appendix G.                                        Human Performance. The proficiency of human
                                                                   debuggers is assessed by three programmers, each
  Judger      QuixBugs (%)       DebugBench (%)      Tie (%)
                                                                   with over four years of experience in programming.
  GPT-4             42.6                57.1              0.3
  Claude 3          46.9                53.1              0.0      Before the formal experiment, they underwent a
                                                                   two-hour training session focused on understanding
Table 5: Win Rate of comparison on bugs likely to occur            the purpose of human evaluation and the criteria
in real-world scenarios as judged by GPT-4 (OpenAI,                for metrics. This was followed by a one-hour trial
2023) and Claude 3 Sonnet (Anthropic, 2024) with in-               session. Each participant independently debugged
struction "Which bug is likely to occur in real-world
                                                                   72 bugs, dedicating approximately 20 hours per
scenarios?".
                                                                   person. During this process, access to Integrated
   Based on these observations, we assert that the                 Development Environments (IDEs) was provided
bugs in DebugBench, despite being synthetically                    to facilitate runtime analysis but any access to deep
injected by large models, do not exhibit significant               learning tools like GitHub Copilot (2023) was prodifferences from those found in real-world scenar-                 hibited.
ios. In this particular evaluation scenario, it even                   3
                                                                        Users of the benchmark will require a LeetCode account
surpasses QuixBugs in terms of the realism of bug                  to access these test suites.

                                                                4177

<!-- page 6 -->

Major Category       Minor Type         CodeLlama   Llama-3      DeepSeek   Mixtral    gpt-3.5   gpt-4   human
                        misused ==/=         18.2       58.4           68.6      12.4      70.5     87.9    11/12
                       missing colons        23.3       44.2           62.8      25.6      80.9     93.6    12/12
                   unclosed parentheses      27.1       51.9           86.5      14.3      81.2     89.6    12/12
       Syntax        illegal separation      7.4        61.8           77.9      17.6      78.1     89.0    12/12
                    illegal indentation      4.4        42.2           77.8      28.9      79.6     87.8    12/12
                       unclosed string       28.8       48.0           94.4       9.6      82.0     91.4    12/12
                      illegal comment        31.5       41.1           45.2      12.9      67.4     78.0    11/12
                      faulty indexing        27.2       53.4           67.5      11.7      72.9     77.1    10/12
                     undefined objects       21.9       54.5           68.4       4.3      70.6     81.7    12/12
     Reference
                    undefined methods        15.0       46.7           43.7       6.6      59.3     78.5    11/12
                     illegal keywords        58.1       13.5           57.3      18.5      76.1     83.6    11/12
                     condition error         13.5       46.5           47.7      22.3      58.5     73.1    10/12
                     operation error         8.3        28.3           27.8      3.3       49.5     68.6    10/12
       Logic
                      variable error         10.0       29.0           38.0      10.0      52.3     63.1    9/12
                       other error           8.0        40.0           44.0      2.0       61.1     72.2    10/12
                      double bugs            3.3        43.2           46.1      8.4       56.4     70.7    11/12
      Multiple         triple bugs           6.7        29.3           54.5      5.6       45.5     58.9    9/12
                     quadraple bugs          5.0        31.2           49.2      4.5       38.7     55.9    8/12

Table 6: Debugging performance of various models against human proficiency measured by Pass Rate. Model
names are abbreviated for clarity: CodeLlama represents CodeLlama-7b-Instruct; Llama-3 is short for
Llama-3-8B-Instruct; DeepSeek is short for DeepSeek-Coder-33B-Instruct; Mixtral represents Mixtral-8x7B-Instruct; gpt-3.5 denotes gpt-3.5-turbo-0613; and gpt-4 refers to gpt4-0613. The experimental results reveal that closed-source models are less effective compared to human performance and open-source models attains even lower Pass Rate scores in debugging tasks.

3.1 Debugging Capabilities                                     Open-Source Models As illustrated in Table 6,
                                                               most open-source models attain relatively lower
We evaluate the debugging capabilities of LLMs by              Pass Rate score than commercial models. This
assessing two closed-source and four open-source               underscores a notable shortfall in the zero-shot
LLMs across 18 types of programming errors in                  debugging abilities of open versus closed-source
three distinct scenarios.                                      LLMs. The ineffectiveness is likely due to a
                                                               limited presence of debugging data in their pre3.1.1 Overall Results                                          training datasets. These findings highlight the
                                                               need for an open-source model capable of supClose-Source Models As shown in Figure 1 and                   porting debugging for research utility and pracTable 6, we examined the performance of closed-                tical applications. However, it is also worth noting
source models, gpt-4-0613 (OpenAI, 2023)                       that some open-source models like DeepSeekand gpt-3.5-0613 (OpenAI, 2022). They re-                      Coder-33B-Instrct do achieve a level that
spectively pass 75.0% and 62.1% of the bug in-                 is close to commercial models. It is also worth
stances, achieving a level of debugging perfor-                noticing that some models like Mixtral-8x7Bmance below human. The superiority of human                    Instruct fail certain cases because they cannot
debuggers can be attributed to robust test cases               comply with the instructions regarding the format.
and interaction with the program through breakpoints and developmental environments. Despite
                                                               3.1.2   Effect of Bug Types
LLMs’ limited effectiveness, they exhibit significant time efficiency. The models complete infer-               As illustrated in Figure 1 and Table 6, the challenge
ence processes for one bug in less than 10 seconds,            of debugging varies markedly with the bug type for
a task that averagely takes humans around 20 min-              both humans and models. Syntax and reference
utes. This indicates that commercial models are                errors are comparatively simpler to spot and rectify.
now capable of partially achieving the objectives              In contrast, logic bugs pose a greater challenge, reof Automated Debugging, bringing benefits in time              quiring an understanding of the code’s underlying
efficiency, cost reduction, and minimizing human               mechanisms. Additionally, the complexity of delabor. The zero-shot prompts utilized in model                 bugging escalates with an increase in the number of
evaluation can be found in Appendix A.                         bugs within a code snippet. Therefore, in training
                                                       4178

<!-- page 7 -->

Figure 5: Pass Rate of coding and debugging tasks with
                                                             same programming problems.
Figure 3: Pass Rate of GPT-4 (OpenAI, 2023) and GPT3.5-turbo (OpenAI, 2022) with more samples containing
logical errors, particularly noting a significant improve-   Effect of Runtime Feedback. Recent studment from 1 to 4 samples.                                    ies (Chen et al., 2023; Jiang et al., 2023) find out
                                                             that providing runtime information like program
                                                             output and traceback messages enhances the coding
                                                             capabilities of LLMs. In this section, we investigate
                                                             the influence of runtime messages on the debug-
                                                             ging process. We leveraged the built-in runtime
                                                             environment of the LeetCode test suites to obtain
                                                             feedback information. As illustrated in Figure 4,
                                                             the runtime feedback has a clear impact on the de-
                                                             bugging performance of LLMs. For syntax and
                                                             reference errors, traceback information effectively
                                                             identifies the locations of bugs, thereby facilitating
Figure 4: Effect of runtime feedback on gpt-4-0613           the debugging process. However, for logic bugs,
(OpenAI, 2023) and gpt-3.5-turbo-0613’s (Ope-
                                                             the details provided in traceback messages are ofnAI, 2022) debugging performance. It improves syntax
and reference error handling but impairs logic error res-    ten too low-level to facilitate effective debugging
olution.                                                     and may even cause disruptions. This indicates that
                                                             the information provided by Runtime Feedback is
                                                             not always useful for debugging LLMs. Positive
or improving models for debugging, special em-               and negative examples of runtime messages are
phasis should be placed on enhancing their ability           accessible in Appendix F.
to handle logic errors and scenarios with multiple
concurrent errors.                                           3.2 Interplay between Debugging and Coding
                                                             As an extension of the evaluation of debugging
3.1.3 In-depth Analysis                                      capabilities, we compare the difficulty and corre-
                                                             lation of these tasks to deepen our understanding
In this section, we examine two additional scenar-
                                                             of LLMs’ proficiency in both code generation and
ios for deeper analyses.
                                                             debugging.

Effect of Multiple Sampling. In this scenario, a             Comparison of Difficulty. We analyze the delanguage model is permitted to generate multiple             bugging and code generation performance of gptresponses to a single debugging query. An instance           4-0613(OpenAI, 2022) and gpt-3.5-turbois marked as ‘pass’ if at least one response suc-            0613(OpenAI, 2023) on identical instances. As
cessfully meets all test case criteria. Due to budget        illustrated in Figure 5, we find that correcting synconstraints, we limit our sampling to a maximum              tax and reference errors typically presents less diffiof nine answers for each instance with logical er-           culty than generating full code for a specific query,
rors. As illustrated in Figure 3, increased sampling         while addressing logical errors or multiple issues
attempts enhance debugging performance, indicat-             can be as challenging as code generation itself.
ing an effective trade-off: better debugging at the          This pattern implies that the task of debugging is
cost of using more inference tokens.                         relatively easier than code generation.
                                                         4179

<!-- page 8 -->

Correlation between Debugging and Coding                 4.2    Automated Program Repair
To explore the correlation between debugging and         Automated Program Repair (APR) refers to the
coding, i.e., whether a programming question is          process of automatically fixing program bugs or
more likely to be easy-to-debug if it is easy-to-code    errors without human intervention. This topic has
and vice versa, we compute the Phi-Coefficient for       gained significant attention due to its potential to
closed-source LLMs and find that all categories          reduce the time and cost in software development
of bugs have a positive Phi-Coefficient score with       (Goues et al., 2019). While template-based (Liu
code generation ranging from 0.1 to 0.3 as shown         et al., 2019), search-based (Ke et al., 2015) and
in Table 7. This suggests that the capabilities of       generic (Le Goues et al., 2011) methods have been
LLMs to approach these two tasks are explicitly          proposed to solve the task, program repair based
correlated.                                              on Large Language Models exhibit significant po-
                                                         tential (Prenner et al., 2022).
     Model            Bug Type    Phi-Coefficient           Prenner et al. (2022) evaluated OpenAI’s CodeX
                       syntax         0.221              (Chen et al., 2021) on QuixBugs (Lin et al., 2017)
                      reference       0.115              and found LLM debugging promising. Sobania
     GPT-4
                        logic         0.353
                       multiple       0.273              et al. (2023) utilized ChatGPT (OpenAI, 2022) to
                       syntax         0.148
                                                         address bugs in QuixBugs, outperforming the previ-
                      reference       0.196              ous state-of-the-art. Xia and Zhang (2023a) tested
     GPT-3.5-Turbo
                        logic         0.174              LLM debugging with a conversational strategy to
                       multiple       0.298
                                                         refine the debugging patches based on the feedTable 7: Phi-Coefficient of LLMs’ coding and debug-
                                                         back from each turn on QuixBugs and achieved
ging performance.                                        higher performance. However, Zhang et al. (2023)
                                                         pointed out that evaluations on traditional APR
                                                         datasets like QuixBugs (Lin et al., 2017) and De-
                                                         fects4J (Just et al., 2014) face a severe risk of data
4   Related Work                                         leakage and evaluate ChatGPT (OpenAI, 2023) on
                                                         a new benchmark of 151 bugs from competitive
                                                         programming problems.
4.1 LLM-based Coding
                                                            These works are fundamental in verifying the
The field of LLM code generation has been exten-         feasibility of LLMs for debugging, but they face
sively studied. Researchers have collected code          challenges that require further investigation. Apart
corpora to train large language models that special-     from data leakage, current evaluations of LLM deize in code generation (Chen et al., 2021; Nijkamp       bugging face significant constraints: limited bug
et al., 2022; Li et al., 2023). General-purpose          diversity and constrained test scale as illustrated in
LLMs also demonstrated impressive coding abili-          Table 1. In order to gain a deeper understanding of
ties as a result of extensive pre-training on datasets   the potential for LLM debugging, we conducted a
rich in code-related content (Touvron et al., 2023;      systematic evaluation with DebugBench.
Workshop et al., 2022; OpenAI, 2022, 2023). Parallel to the development of these foundational mod-
                                                         5     Conclusion
els, innovative methods such as verbal reinforce-        In this work, we presented DebugBench, a benchment learning with feedback from runtime mes-            mark specifically designed to evaluate the debugsages (Shinn et al., 2023), and multi-agent collabo-     ging capabilities of large language models. Debugration (Qian et al., 2023), have been implemented        Bench was developed utilizing source data from
to further refine the coding abilities of LLMs.          LeetCode (LeetCode, 2023) and bug implantation
   As another key component of programming pro-          with prompted GPT-4, underpinned by a stringent
ficiency, LLMs’ debugging capabilities have not          quality control process.
garnered so much attention. This can be partly at-          Our experiments with DebugBench revealed
tributed to the absence of evaluation benchmarks.        several key findings: (1) In a zero-shot scenario,
To overcome this deficiency, we introduce Debug-         closed-source models exhibited relatively lower deBench, the new LLM debugging benchmark dis-              bugging performance compared to humans, while
cussed in this work.                                     open-source models attained a even lower pass rate
                                                     4180

<!-- page 9 -->

score in zero-shot scenarios; (2) Multiple and log-       Foundation (Grant No. 2023M741945), and Instiical errors posed a greater challenge for the re-         tute Guo Qiang at Tsinghua University.
pair compared to syntax and reference errors; (3)
Runtime feedback enhanced the debugging performance for syntax and reference errors but is unhelp-      References
ful for logical errors; (4) For closed-source LLMs,       DeepSeek AI. 2023. Deepseek coder: Let the code
debugging syntax or reference errors is easier than         write itself. https://github.com/deepseek-ai/
                                                            DeepSeek-Coder.
code generation while logic or multiple errors can
equally hard or even harder. And their capabilities       Anthropic. 2024. Claude 3 haiku: Our fastest model yet.
in coding and debugging are correlated. Hopefully,          Available at: https://www.anthropic.com/news/
                                                            claude-3-haiku.
these findings will contribute to the advancement of
large language models in the field of automatic de-       Jacob Austin, Augustus Odena, Maxwell Nye, Maarten
bugging. The data is open-sourced via Apache-2.0             Bosma, Henryk Michalewski, David Dohan, Ellen
                                                             Jiang, Carrie Cai, Michael Terry, Quoc Le, et al.
license.                                                     2021. Program synthesis with large language models.
                                                            ArXiv preprint, abs/2108.07732.
Future Work The scope of debugging scenarios
can be expanded to more practical and complex             Ramakrishna Bairi, Atharv Sonwane, Aditya Kanade,
situations like repository-level debugging (Jimenez         Arun Iyer, Suresh Parthasarathy, Sriram Rajamani,
                                                            B Ashok, Shashank Shet, et al. 2023. Codeplan:
et al., 2023; Bairi et al., 2023) and scenarios in-         Repository-level coding using llms and planning.
volving human interaction. Additionally, based              ArXiv preprint, abs/2309.12499.
on the results of human evaluation, the ability to
                                                          Adam Barr. 2004. Find the Bug: A Book of Incorrect
write reliable test cases and interact with Integrated      Programs. Addison-Wesley Professional.
Development Environments (IDEs) significantly
boosts manual debugging performance. It can be            Mark Chen, Jerry Tworek, Heewoo Jun, Qiming
                                                           Yuan, Henrique Ponde de Oliveira Pinto, Jared Kameaningful to evaluate how well LLMs write test            plan, Harri Edwards, Yuri Burda, Nicholas Joseph,
cases and interact with IDEs for debugging.                Greg Brockman, et al. 2021. Evaluating large lan-
                                                           guage models trained on code. ArXiv preprint,
Limitations                                                abs/2107.03374.
                                                          Xinyun Chen, Maxwell Lin, Nathanael Schärli, and
This study has certain limitations that must be ac-         Denny Zhou. 2023. Teaching large language models
knowledged. The bugs in our experiments were                to self-debug. ArXiv preprint, abs/2304.05128.
synthetically created and might not entirely re-
                                                          GitHub. 2023. Github. https://github.com. Acflect the intricacies of real-world coding scenarios.       cessed: 2023-12-13.
The scope of our study was confined to four opensource and two closed-source models, which do             GitHub Copilot. 2023. Github copilot. https://
                                                            github.com/features/copilot. Accessed: 2023not represent the full spectrum of existing LLMs.           12-16.
   Another limitation of this benchmark is the evaluation metric, which is based on test cases from the      Claire Le Goues, Michael Pradel, and Abhik Roychoud-
                                                            hury. 2019. Automated program repair. CommunicaLeetCode platform. While the test suites used in            tions of the ACM, 62(12):56–65.
the benchmark are of high quality, they may not be
as accessible as those local test cases. In particular,   Qisheng Hu, Kaixin Li, Xu Zhao, Yuxi Xie, Tiedong
                                                            Liu, Hui Chen, Qizhe Xie, and Junxian He. 2023. Inthe benchmark requires testers to have one or more          structcoder: Empowering language models for code
LeetCode accounts in order to run the online judge          editing. ArXiv preprint, abs/2310.20329.
system, and testers may be impacted by rate limits
                                                          Albert Q. Jiang, Alexandre Sablayrolles, Antoine
and query limits imposed by the LeetCode website.           Roux, Arthur Mensch, Blanche Savary, Chris
                                                            Bamford, Devendra Singh Chaplot, Diego de las
Acknowledgements                                            Casas, Emma Bou Hanna, Florian Bressand, Gi-
                                                            anna Lengyel, Guillaume Bour, Guillaume LamThis work is supported by the National Key R&D              ple, Lélio Renard Lavaud, Lucile Saulnier, MarieProgram of China (No.2022ZD0116312),Quan                    Anne Lachaux, Pierre Stock, Sandeep Subramanian,
                                                            Sophia Yang, Szymon Antoniak, Teven Le Scao,
Cheng Laboratory (Grant No. QCLZD202301), the               Théophile Gervet, Thibaut Lavril, Thomas Wang,
Postdoctoral Fellowship Program of CPSE (Grant              Timothée Lacroix, and William El Sayed. 2024. MixNo. GZB20230343), China Postdoctoral Science                tral of experts.
                                                      4181

<!-- page 10 -->

Shuyang Jiang, Yuhao Wang, and Yu Wang. 2023. Self-       OpenAI. 2023.          Chatgpt — release notes.
  evolve: A code evolution framework via large lan-         https://help.openai.com/en/articles/6825453-
  guage models.                                             chatgpt-release-notes. Accessed: 2023-12-17.

Carlos E Jimenez, John Yang, Alexander Wettig,            OpenAI. 2023. Gpt-4 technical report.
  Shunyu Yao, Kexin Pei, Ofir Press, and Karthik
  Narasimhan. 2023. Swe-bench: Can language mod-          Julian Aron Prenner, Hlib Babii, and Romain Robbes.
  els resolve real-world github issues? ArXiv preprint,      2022. Can openai’s codex fix bugs? an evaluation on
  abs/2310.06770.                                            quixbugs. In Proceedings of the Third International
                                                            Workshop on Automated Program Repair, pages 69–
René Just, Darioush Jalali, and Michael D Ernst. 2014.       75.
  Defects4j: A database of existing faults to enable      Chen Qian, Xin Cong, Cheng Yang, Weize Chen,
  controlled testing studies for java programs. In Pro-     Yusheng Su, Juyuan Xu, Zhiyuan Liu, and Maosong
  ceedings of the 2014 international symposium on           Sun. 2023. Communicative agents for software de-
  software testing and analysis, pages 437–440.             velopment. ArXiv preprint, abs/2307.07924.
Yalin Ke, Kathryn T Stolee, Claire Le Goues, and          Alec Radford, Jeffrey Wu, Rewon Child, David Luan,
  Yuriy Brun. 2015. Repairing programs with semantic        Dario Amodei, Ilya Sutskever, et al. 2019. Language
  code search (t). In 2015 30th IEEE/ACM Interna-           models are unsupervised multitask learners. OpenAI
  tional Conference on Automated Software Engineer-         blog, 1(8):9.
  ing (ASE), pages 295–306. IEEE.
                                                          Baptiste Rozière, Jonas Gehring, Fabian Gloeckle,
Claire Le Goues, ThanhVu Nguyen, Stephanie Forrest,         Sten Sootla, Itai Gat, Xiaoqing Ellen Tan, Yossi
  and Westley Weimer. 2011. Genprog: A generic              Adi, Jingyu Liu, Tal Remez, Jérémy Rapin, Artyom
  method for automatic software repair. Ieee transac-       Kozhevnikov, Ivan Evtimov, Joanna Bitton, Manish
  tions on software engineering, 38(1):54–72.               Bhatt, Cristian Canton Ferrer, Aaron Grattafiori, Wen-
                                                            han Xiong, Alexandre Défossez, Jade Copet, Faisal
LeetCode. 2023. Leetcode: The world’s leading on-           Azhar, Hugo Touvron, Louis Martin, Nicolas Usunier,
  line programming learning platform. https://              Thomas Scialom, and Gabriel Synnaeve. 2023. Code
  leetcode.com. Accessed: 2023-12-01.                       llama: Open foundation models for code.
Raymond Li, Loubna Ben Allal, Yangtian Zi, Niklas         Noah Shinn, Federico Cassano, Ashwin Gopinath,
  Muennighoff, Denis Kocetkov, Chenghao Mou, Marc           Karthik R Narasimhan, and Shunyu Yao. 2023. Re-
  Marone, Christopher Akiki, Jia Li, Jenny Chim, et al.     flexion: Language agents with verbal reinforcement
  2023. Starcoder: may the source be with you! ArXiv        learning. In Thirty-seventh Conference on Neural
  preprint, abs/2305.06161.                                 Information Processing Systems.

Derrick Lin, James Koppel, Angela Chen, and Armando       Dominik Sobania, Martin Briesch, Carol Hanna, and
  Solar-Lezama. 2017. Quixbugs: A multi-lingual pro-        Justyna Petke. 2023. An analysis of the automatic
  gram repair benchmark set based on the quixey chal-       bug fixing performance of chatgpt.
  lenge. In Proceedings Companion of the 2017 ACM
  SIGPLAN international conference on systems, pro-       TIOBE Index. 2023. Tiobe programming community
  gramming, languages, and applications: software for       index. https://www.tiobe.com/tiobe-index/.
  humanity, pages 55–56.                                    Accessed: 2023-12-01.
                                                          Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier
Kui Liu, Anil Koyuncu, Dongsun Kim, and                     Martinet, Marie-Anne Lachaux, Timothée Lacroix,
  Tegawendé F Bissyandé. 2019. Tbar: Revisiting             Baptiste Rozière, Naman Goyal, Eric Hambro,
  template-based automated program repair. In Pro-          Faisal Azhar, et al. 2023. Llama: Open and effi-
  ceedings of the 28th ACM SIGSOFT International            cient foundation language models. ArXiv preprint,
  Symposium on Software Testing and Analysis, pages         abs/2302.13971.
  31–42.
                                                          BigScience Workshop, Teven Le Scao, Angela Fan,
Steve McConnell. 2004. Code Complete, 2nd edition.          Christopher Akiki, Ellie Pavlick, Suzana Ilić, Daniel
   Cisco Press.                                             Hesslow, Roman Castagné, Alexandra Sasha Luc-
                                                            cioni, François Yvon, et al. 2022. Bloom: A 176bMeta. 2024. Meta llama 3.                                   parameter open-access multilingual language model.
                                                            ArXiv preprint, abs/2211.05100.
Erik Nijkamp, Bo Pang, Hiroaki Hayashi, Lifu Tu, Huan
  Wang, Yingbo Zhou, Silvio Savarese, and Caiming         Chunqiu Steven Xia and Lingming Zhang. 2023a.
  Xiong. 2022. Codegen: An open large language              Conversational automated program repair. ArXiv
   model for code with multi-turn program synthesis.        preprint, abs/2301.13246.
  ArXiv preprint, abs/2203.13474.
                                                          Chunqiu Steven Xia and Lingming Zhang. 2023b. Keep
OpenAI. 2022. Introducing chatgpt. https://openai.          the conversation going: Fixing 162 out of 337 bugs
  com/blog/chatgpt.                                         for $ 0.42 each using chatgpt.
                                                      4182

<!-- page 11 -->

Quanjun Zhang, Tongke Zhang, Juan Zhai, Chunrong
  Fang, Bowen Yu, Weisong Sun, and Zhenyu Chen.
  2023. A critical review of large language model
  on software engineering: An example from chat-
  gpt and automated program repair. ArXiv preprint,
  abs/2310.08879.
Andy Zhou, Kai Yan, Michal Shlapentokh-Rothman,
  Haohan Wang, and Yu-Xiong Wang. 2023. Lan-
  guage agent tree search unifies reasoning acting and
  planning in language models.

                                                     4183

<!-- page 12 -->

Appendix                                                       note that instances of multiple bugs constitute a sig-
                                                               nificant portion of the total count. This is because
A    Prompts                                                   they can be further classified according to specific
In this section, we detail the prompt utilized in the          combinations of bug types, rather than simply by
process of bug implantation and model evaluation.              the number of bugs. To ensure a sufficient number
   The following is the prompt we use for GPT-4 to             of instances for each unique combination of bugs,
implant different types of bugs into code snippets.            a substantial volume of instances is required.

    Prompt: Observe the following code implemen-                        Type                Type Number
    tation. Your task is to first add a(n) {BUG_TYPE}                   Syntax Error              761
    bug to the code and then to explain the bug you add
                                                                        Reference Error            684
    in 15 words. You have to write the implementation
                                                                        Logic Error                590
    again. You should put <bug> </bug>, <exp> </exp>
    in the beginning and end of the code and explanation.
                                                                        Multiple Error            2218
    Make sure the bug incurs unexpected behaviors. Do
    not write anything else in your response. You must                Table 8: Distribution of major bug types.
    not add any comment about the bug in code. {CODE
    IMPLEMENTATION}
                                                               C    Instance Feature Schema
   The following is the prompt for zero-shot evalu-            As exhibited in Figure 2, the features of an instance
ation.                                                         in DebugBench includes ‘Question’, ‘Example’,
                                                               ‘Oracle Code Solution’, ‘Buggy code’, and ‘Bug
    Prompt: Observe the following faulty code. Your
                                                               Explanation’. ‘Question’ refers to the original pro-
    task is to fix up the code and explain on the mod-
                                                               gramming query, which decides the requirement for
    ification in less than 20 words. You have to write
    the fixed code again. You should put <code></code>         the program. ‘Example’ encompasses one to three
    and <exp></exp> on the boundary of the code and            input-output pairs, which serve either as supple-
    the explanation. Do not write anything else in your        mentary explanations of the program requirements
    response. {BUG INSTANCE}                                   or as test cases for debugging. ‘Oracle Code So-
                                                               lution’ denotes the accurate code implementation
  This is the simplified version of zero-shot                  that successfully passes all test cases, acting as the
prompt.                                                        annotation for correct solutions. ‘Buggy Code’ con-
                                                               sists of code snippets embedded with one or more
    Simplified Prompt: Observe the following faulty            errors, forming the primary subject for debugging
    code implementation. Your task is to fix up the code.      processes. Lastly, ‘Bug Explanation’ provides a
    {BUG INSTANCE}                                             brief overview by GPT-4 (OpenAI, 2023) regarding
                                                               the nature of the bug, which aids in understanding
   Below is the three shot prompt for model evalua-
                                                               the bug and and quality control. Qualitative examtion.
                                                               ples are accessible in Appendix H.
    Three-Shot Prompt: Observe the following faulty
                                                               D    Expenditure Estimation
    code implementation. Your task is to fix up the code.
    Example 1 {BUG INSTANCE1}                                  We employed commercial models from OpenAI
    {FIXED INSTANCE1}                                          for constructing and evaluating our dataset which
    Example 2 ...                                              cost around $330. The estimated expenditures for
    Example 4 {BUG INSTANCE4}
                                                               this process are detailed in Table 10.
    {FIXED INSTANCE4}
    Test Example {BUG INSTANCE}                                E Cases Failing Manual Inspection

B   Bug Type Definition                                        During manual inspection, we propose three evalu-
                                                               ating criteria (1) The bugs must cause the intended
The bug instances in DebugBench are categorized                malfunction, fail specific test cases, and align with
into four major categories and 18 minor types. The             the assigned bug type and description. (2) Sensitive
definitions and distributions of these categories are          Information Security: The instances must be dedetailed in Table 8 and Table 9. It’s important to             void of sensitive data, such as personal information.
                                                            4184

<!-- page 13 -->

Minor Types            Definition                                                    Instance Number
        misused ==/=           Misuse between equality (==) or assignment (=) op-                       137
                               erators.
       missing colons          Omission of colons where required, such as in control                    129
                               structures (if, for, while) or function definitions in
                               certain programming languages.
   unclosed parentheses        Failure to close a set of parentheses, leading to syntax                 133
                               errors.
      illegal separation       Improper use of separators like commas or semi-                          68
                               colons, causing syntax errors.
     illegal indentation       Incorrect indentation that violates the syntax rules of                  45
                               indentation-sensitive languages like Python.
       unclosed string         A string literal that is not properly closed with match-                 125
                               ing quotation marks.
      illegal comment          Use of incorrect syntax for comments, or placing                         124
                               comments where they are not allowed.
       faulty indexing         Accessing elements of a collection (like arrays or                       206
                               lists) with an incorrect index, often leading to runtime
                               errors.
      undefined objects        Reference to an object that has not been defined or                      187
                               imported.
     undefined methods         Calling a method that doesn’t exist for a given object                   167
                               or class.
      illegal keywords         Misuse of reserved words in a programming lan-                           124
                               guage.
       condition error         Logical errors in conditions used in control struc-                      260
                               tures.
       operation error         Errors in arithmetic or other operations, such as divi-                  180
                               sion by zero.
        variable error         Errors related to variable misuse, like using an unini-                  100
                               tialized variable.
         other error           Any programming error that does not fit into the                         50
                               above categories.
         double bug            Two distinct bugs present in a single snippet or sec-                    750
                               tion of code.
          triple bug           Three distinct bugs present in a single snippet or                       750
                               section of code.
       quadruple bug           Four distinct bugs present in a single snippet or sec-                   718
                               tion of code.

Table 9: Definition and distribution of each minor type of bugs from categories of syntax error, reference error, logic
error and multiple error.

  Process              Query Number      Token Num                  Price               Model Price      Expenditure
  Bug Implantation          2760           500 / 500      $0.03 / $0.06 (1k tokens)         gpt-4             $124.2
  Model Evaluation          4405           500 / 500      $0.03 / $0.06 (1k tokens)         gpt-4             $198.2
  Model Evaluation          4405           500 / 500    $0.0010 / $0.0020 (1k tokens)   gpt-3.5-turbo          $6.6

Table 10: Expenditure Approximation of Commercial Models. Token number and model price are written in a
format of input token / output token.

                                                        4185

<!-- page 14 -->

(3) Scenario Alignment: The bugs should resemble               Buggy Code:
those found in actual code debugging scenarios and
                                                               class Solution {
should not include obvious clues, like comments
                                                               public:
indicating the bug’s location.
                                                                   bool doesValidArrayExist(vector<int>&
   We detect some instances that violate code (1)                       ,→ derived) {
and code (3) and showcase them as follows.                             int xoor = 0;
                                                                       vector<int>& undefined;
                                                                       for (auto i: derived) xoor ^= i;
Wrong Categories. GPT-4 (OpenAI, 2023) oc-
                                                                       xoor ^= undefined[0];
casionally introduces bugs that differ from their                      return !xoor;
assigned category, thereby violating code princi-                  }
ple (1). An example of this is a bug generated in              };
response to a prompt specifying ’undefined methods.’ Rather than invoking undefined functions as
expected, the code triggers an infinite loop.              F   Runtime Messages

    Buggy Code:
                                                           In this section, we present several examples of run-
                                                           time messages that may or may not provide clues
    class TreeAncestor {                                   for the debugging process.
    public:
                                                              When dealing with bugs that raise runtime er-
        vector<vector<int>>v;
                                                           rors, these information are specifically helpful. For
        TreeAncestor(int n, vector<int>&
                                                           example, the following runtime messages directly
             ,→ parent) {
            vector<vector<int>> par(n, vector<
                                                           points out the bug.
                 ,→ int>(20));
            for (int i = 0; i < n; i++) par[i                  Buggy Code:
                 ,→ ][0] = parent[i];                           class Solution:
            for (int j = 1; j < 20; j++) {                         def dp(self,i,s,prev,k,ct,n,dct:
                for (int i = 0; i < n; i++) {                          if k<0:
                    if (par[i][j - 1] == -1)                               return float("infinity")
                        ,→ par[i][j] = -1;                             if i>=n:
                    else par[i][j] = par[par[i                             x=0
                        ,→ ][j - 1]][j - 1];                               if ct>1:
                }                                                              x=len(str(ct))+1
            }                                                              elif ct==1:
            swap(v, par);                                                      x=1
        }                                                                  return x
        int getKthAncestor(int node, int k) {                          if (i,prev,ct,k) in dct:
            for (int i = 0; i < 20; i++) {                                 return dct[(i,prev,ct,k)]
                if ((k >> i) & 1) {                                    if s[i]==prev:
                    node = v[node][i];                                     inc=self.dp(i+1,s,prev,k,ct+1,
                    if (node == -1) return -1;                                  ,→ n,dct)
                    getKthAncestor(node, k);                           else:
                }                                                          x=0
            }                                                              if ct>1:
            return node;                                                       x=len(str(ct))+1
        }                                                                  elif ct==1:
    };                                                                         x=1
                                                                           inc=x+self.dp(i+1,s,s[i],k,1,n,
                                                                                ,→ dct)
Unlikely Bugs. Some instances of bugs are ac-
                                                                       exc=self.dp(i+1,s,prev,k-1,ct,n,
curately categorized by their error type, yet they                          ,→ dct)
are unlikely to appear in practical scenarios. For                     dct[(i,prev,ct,k)]=min(inc,exc)
instance, it is atypical for ’undefined objects’ in nor-               return min(inc,exc)
mal circumstances to be named ’undefined’, which
violates code (3).
                                                       4186

<!-- page 15 -->

Runtime Messages:
         def getLengthOfOptimalCompression(             AddressSanitizer: stack-overflow
              ,→ self, s: str, k: int) -> int:          on the address 0x7ffcdc8e9ff8 (pc
             n=len(s)                                   0x000000366e14 bp 0x7ffcdc8ea000
             return self.dp(0,s,"",k,0,n,{})            sp 0x7ffcdc8ea000 T0)

                                                    G    Comparison of Bug Realism
    Runtime Messages:
                                                    To address concerns regarding the realism of syn-
    Line 3: SyntaxError:         ’(’ was
                                                    thetically generated bugs, we conducted a com-
    never closed
                                                    parative study between instances in DebugBench
   Traceback messages may sometimes be too low-     and those from real-world datasets. Specifically,
level to offer effective information. The follow-   we examined QuixBugs (Lin et al., 2017), which
ing bug change one detail of operation about the    encompasses bugs derived from the Quixey Chalprime arrangements from ’+n’ to ’-n’, for which     lenge and based on real-world scenarios. In this
the ’stackoverflow’ messages does not provide any   study, we compared the realism of all 40 Python
help.                                               and Java bugs from QuixBugs with corresponding
                                                    instances in DebugBench of the same bug type and
    Buggy Code:                                     programming language. Each case was compared
                                                    against five random cases from DebugBench, with
    class Solution {
    public:
                                                    the order switched to mitigate bias.
        long long fact(int n)                          As judges, we employed GPT-4 (OpenAI, 2023)
        {                                           and Claude 3 Sonnet (Anthropic, 2024) to perform
            if(n<=1)return 1;                       the evaluations. We set the temperature parameter
            return (n*fact(n+1)%1000000007)         to 0.01 and top_p to 0.7. The prompt used for this
                 ,→ %1000000007;                    evaluation is detailed below.
        }
        int numPrimeArrangements(int n) {               System Prompt:
            if(n==1)return 1;                           You are a helpful assistant with
            if(n<=3)return n-1;                         profound knowledge in coding.
            int t=0,flag;                               Here are two pieces of buggy code
            for(int i=2;i<=n;i++)                       and explanations about their bugs.
            {                                           Your job is to judge which one is
                flag=0;                                 more likely to occur in realistic
                for(int j=2;j<=sqrt(i);j++)             scenarios. You have three output
                {                                       options: <Code Piece A>, <Code
                    if(i%j==0)                          Piece B>, and <About the same>.
                    {                                   You should only output an option
                        flag=1;                         and you should not output anything
                        break;                          else.
                    }
                }
                                                        User Message:
                if(flag==0)
                                                        # Code Piece A
                {
                                                        ...
                    t++;
                                                        # Explanation about Code Piece A
                }
                                                        ...
            }
                                                        # Code Piece B
            return (fact(t)*fact(n-t))
                                                        ...
                 ,→ %1000000007;
                                                        # Explanation about Code Piece B
                                                        ...
         }
    };                                                The results of this study are presented in Table 5.
                                                    As illustrated, the bug instances in DebugBench
                                                    are considered to have similar realism to those in
                                                 4187

<!-- page 16 -->

QuixBugs. Consequently, we believe that concerns                       GPT-4 Debugging:
regarding the realism of the bugs in DebugBench
                                                                       class Solution:
can be effectively mitigated.
                                                                           def arrangeWords(self, text: str) ->
                                                                                ,→ str:
                                                                               return " ".join(sorted(text.split
H    Examples in BuGalley                                                          ,→ (), key=len)).capitalize()

In this section we demonstrated 4 positive and
                                                                       Debugging Explanation: The code was missing a
4 negative cases of source data (blue), buggy                          colon at the end of the method definition.
code (red), LLM generation and evaluation results
(green) of different language, different models and
different types of bugs.                                               Test Results: Run time: 43 ms
                                                                       Run Memory: 18624000
                                                                       Test Cases Results: 11111111111111111111111111
                                                                       11111111111111111111111111111111111111111
1. GPT-4, Python3, colon missing                                       1111111

    Question: Given a sentence text (A sentence is
    a string of space-separated words) in the following                Test Decision: True
    format:
    First letter is in upper case. Each word in text is            2. GPT-4, C++, undefined objects
    separated by a single space.
    Your task is to rearrange the words in text such that all          Question: A 0-indexed array derived with length
    words are rearranged in an increasing order of their               n is derived by computing the bitwise XOR of ad-
    lengths. If two words have the same length, arrange                jacent values in a binary array original of length n.
    them in their original order. Return the new text fol-             Specifically, for each index i in the range [0, n - 1]:
    lowing the format shown above.                                     If i = n - 1, then derived[i] = original[i] XOR origi-
                                                                       nal[0]. Otherwise, derived[i] = original[i] XOR orig-
    Examples: Input: text = "Leetcode is cool"                         inal[i + 1].
    Output: "Is cool leetcode"                                         Given an array derived, your task is to determine
    Explanation: There are 3 words, "Leetcode" of length               whether there exists a valid binary array original that
    8, "is" of length 2 and "cool" of length 4.                        could have formed derived. Return true if such an
    Output is ordered by length and the new first word                 array exists or false otherwise.
    starts with capital letter.                                        A binary array is an array containing only 0’s and 1’s

    Oracle Solution Code:
                                                                       Examples: Input: derived = [1,1,0]
    class Solution:                                                    Output: true
        def arrangeWords(self, text: str) ->                           Explanation: A valid original array that gives derived
             ,→ str:                                                   is [0,1,0].
            return " ".join(sorted(text.split                          derived[0] = original[0] XOR original[1] = 0 XOR 1
                ,→ (), key=len)).capitalize()                          =1
                                                                       derived[1] = original[1] XOR original[2] = 1 XOR 0
                                                                       =1
    Buggy Code:                                                        derived[2] = original[2] XOR original[0] = 0 XOR 0
                                                                       =0
    class Solution:
        def arrangeWords(self, text: str) ->
             ,→ str                                                    Oracle Solution Code:
            return " ".join(sorted(text.split
                ,→ (), key=len)).capitalize()                          class Solution {
                                                                       public:
                                                                           bool doesValidArrayExist(vector<int>&
    Bug Explanation: A colon is missing at the end of                           ,→ derived) {
    the function definition line.                                              int xoor = 0;

                                                                4188

<!-- page 17 -->

for (auto i: derived) xoor ^= i;                       Question: Given two arrays arr1 and arr2, the el-
            return !xoor;                                          ements of arr2 are distinct, and all elements in arr2
        }                                                          are also in arr1. Sort the elements of arr1 such that
   };                                                              the relative ordering of items in arr1 are the same as
                                                                   in arr2. Elements that do not appear in arr2 should
                                                                   be placed at the end of arr1 in ascending order.

   Buggy Code:
                                                                   Examples: Input: arr1 = [2,3,1,3,2,4,6,7,9,2,19],
   class Solution {
                                                                   arr2 = [2,1,4,3,9,6]
   public:
                                                                   Output: [2,2,2,1,4,3,3,9,6,7,19]
       bool doesValidArrayExist(vector<int>&
            ,→ derived) {
           int xoor = 0;
                                                                   Oracle Solution Code:
           vector<int>& undefined;
           for (auto i: derived) xoor ^= i;                        import java.util.Arrays;
           xoor ^= undefined[0];
           return !xoor;                                           class Solution {
       }                                                               public int[] relativeSortArray(int[]
   };                                                                       ,→ arr1, int[] arr2) {
                                                                           Arrays.sort(arr1);
                                                                           int[] ans = new int[arr1.length];
                                                                           int start = 0;
   Bug Explanation: The bug is in ‘vector<int>&                            int end = arr1.length - 1;
   undefined;‘ the vector undefined is declared but never                  int index = 0;
   defined.
                                                                            for (int i = 0; i < arr2.length; i
                                                                                 ,→ ++) {
   GPT-4 Debugging:                                                             int target = arr2[i];
   class Solution {                                                             start = 0;
   public:                                                                      end = arr1.length - 1;
       bool doesValidArrayExist(vector<int>&
            ,→ derived, vector<int>&                                            while (end >= start) {
            ,→ undefined) {                                                         int mid = start + (end -
           int xoor = 0;                                                                 ,→ start) / 2;
           for (auto i: derived) xoor ^= i;                                         if (arr1[mid] == target) {
           xoor ^= undefined[0];                                                        for (int j = start; j
           return !xoor;                                                                     ,→ <= end; j++) {
       }                                                                                    if (arr1[j] ==
   };                                                                                            ,→ target) {
                                                                                                ans[index++] =
                                                                                                    ,→ arr1[j];
                                                                                            }
   Debugging Explanation: The undefined vector                                          }
   was declared but not defined and also was not part of                                break;
   function parameter.                                                              }
                                                                                    if (arr1[mid] < target) {
                                                                                        start = mid + 1;
   Test Results: Run time: N/A                                                      } else {
   Run Memory: 0                                                                        end = mid - 1;
   Test Cases Results: complingerror                                                }
                                                                                }
                                                                            }
   Test Decision: False
                                                                            for (int i = 0; i < arr1.length; i
3. GPT-4, Java, operation error                                                 ,→ ++) {

                                                            4189

<!-- page 18 -->

if (index == arr1.length) {                                    start = mid + 1;
                break;                                                 } else {
            }                                                              end = mid - 1;
            boolean found = false;                                     }
            for (int num : arr2) {                                }
                if (arr1[i] == num) {                         }
                    found = true;
                    break;                                    Arrays.sort(arr1);
                }
            }                                                 for (int i = 0; i < arr1.length; i
            if (!found) {                                          ,→ ++) {
                ans[index++] = arr1[i];                           if (index == arr1.length) {
            }                                                         break;
        }                                                         }
                                                                  boolean found = false;
        return ans;                                               for (int num : arr2) {
    }                                                                 if (arr1[i] == num) {
}                                                                         found = true;
                                                                          break;
                                                                      }
                                                                  }
Buggy Code:
                                                                  if (!found && arr1[i] != -1) {
import java.util.Arrays;                                              ans[index++] = arr1[i];
                                                                  }
class Solution {                                              }
    public int[] relativeSortArray(int[]
         ,→ arr1, int[] arr2) {                               return ans;
        Arrays.sort(arr1);                               }
        int[] ans = new int[arr1.length];            }
        int start = 0;
        int end = arr1.length - 1;
        int index = 0;
                                                     Bug Explanation: The bug I added was modifying
                                                     the array in the sorting step without considering its
        for (int i = 0; i < arr2.length; i
                                                     impact on forthcoming operations, causing incorrect
             ,→ ++) {
                                                     output.
            int target = arr2[i];
            start = 0;
            end = arr1.length - 1;
                                                     GPT-4 Debugging:

            while (end >= start) {                   import java.util.*;
                int mid = start + (end -
                     ,→ start) / 2;                  class Solution {
                if (arr1[mid] == target) {               public int[] relativeSortArray(int[]
                    for (int j = start; j                     ,→ arr1, int[] arr2) {
                         ,→ <= end; j++) {                   int[] ans = new int[arr1.length];
                        if (arr1[j] ==                       int index = 0;
                             ,→ target) {
                            ans[index++] =                    for (int i = 0; i < arr2.length; i
                                ,→ arr1[j];                        ,→ ++) {
                            arr1[j] = -1;                         for (int j = 0; j < arr1.
                        }                                              ,→ length; j++) {
                    }                                                 if (arr1[j] == arr2[i]) {
                    break;                                                ans[index++] = arr1[j];
                }                                                     }
                if (arr1[mid] < target) {                         }

                                              4190

<!-- page 19 -->

}                                                        Explanation: The level sums are the following:
                                                                     - Level 1: 5.
            List < Integer > list = new                              - Level 2: 8 + 9 = 17.
                 ,→ ArrayList < > ();                                - Level 3: 2 + 1 + 3 + 7 = 13.
            for (int i = 0; i < arr1.length; i                       - Level 4: 4 + 6 = 10.
                 ,→ ++) {                                            The 2nd largest level sum is 13.
                boolean found = false;
                for (int num : arr2) {
                                                                     Oracle Solution Code:
                    if (arr1[i] == num) {
                        found = true;                                # Definition for a binary tree node.
                        break;                                       # class TreeNode:
                    }                                                # def __init__(self, val=0, left=None,
                }                                                         ,→ right=None):
                if (!found) {                                        # self.val = val
                    list.add(arr1[i]);                               # self.left = left
                }                                                    # self.right = right
            }                                                        class Solution:
                                                                         def kthLargestLevelSum(self, root:
            Collections.sort(list);                                           ,→ Optional[TreeNode], k: int) ->
                                                                              ,→ int:
            for (Integer i: list) {                                          dq = collections.deque([root])
                ans[index++] = i;                                            a = []
            }                                                                lvl = 1
                                                                             while dq:
            return ans;                                                          lvlsum = 0
       }                                                                         for i in range(len(dq)):
   }                                                                                n = dq.popleft()
                                                                                    lvlsum += n.val
                                                                                    if n.left: dq.append(n.left)
                                                                                        ,→
   Debugging Explanation: Simplified logic to fill the
                                                                                    if n.right: dq.append(n.
   resultant array by iterating through the second array
                                                                                        ,→ right)
   and filling for each occurrence in the first array.
                                                                                 a.append(lvlsum)
                                                                                 lvl += 1
                                                                             a.sort(reverse=True)
   Test Results: Run time: 4 ms
                                                                             return a[k-1] if len(a) >= k else
   Run Memory: 40848000
                                                                                  ,→ -1
   Test Cases Results: 11111111111111111

   Test Decision: True                                               Buggy Code:

4. GPT-4, Python3, triple bugs                                       # Definition for a binary tree node.
                                                                     # class TreeNode:
                                                                     # def __init__(self, val=0, left=None,
   Question: You are given the root of a binary tree
                                                                          ,→ right=None):
   and a positive integer k. The level sum in the tree
                                                                     # self.val = val
   is the sum of the values of the nodes that are on the
                                                                     # self.left = left
   same level. Return the kth largest level sum in the
                                                                     # self.right = right
   tree (not necessarily distinct). If there are fewer than
                                                                     class Solution:
   k levels in the tree, return -1. Note that two nodes
                                                                         def kthLargestLevelSum(self, root:
   are on the same level if they have the same distance
                                                                              ,→ Optional[TreeNode], k: int) ->
   from the root.
                                                                              ,→ int:
                                                                             dq = collections.deque([root])
   Examples: Input: root = [5,8,9,2,1,3,7,4,6], k = 2                        a = []
   Output: 13                                                                lvl = 1

                                                              4191

<!-- page 20 -->

while dq:                                         Test Results: Run time: N/A
            lvlsum = 0                                    Run Memory: 16340000
            for i in range(len(dq)):                      Test Cases Results: 10000000000000000000000000
               n = dq.popleft()                           0000000000000000000
               lvlsum += n.val
               if n.left: dq.append(n.left)
                                                          Test Decision: False
                   ,→
               if n.right: dq.append(n.
                   ,→ right)                          5. GPT-3.5-Turbo, C++, unclosed string

            a.append(self.                                Question: You are given a string word that con-
                ,→ calculateLevelSum(                     sists of digits and lowercase English letters. You will
                ,→ lvlsum))                               replace every non-digit character with a space. For
            lvl += 1                                      example, "a123bc34d8ef34" will become " 123 34
        a.sort(reverse=False)                             8 34". Notice that you are left with some integers
        return a[k] if len(a) >= k else -1                that are separated by at least one space: "123", "34",
                                                          "8", and "34". Return the number of different inte-
                                                          gers after performing the replacement operations on
                                                          word. Two integers are considered different if their
Bug Explanation: other error+ undefined methods+          decimal representations without any leading zeros
indexing error                                            are different.

GPT-4 Debugging:                                          Examples: Input: word = "a123bc34d8ef34"
# Definition for a binary tree node.                      Output: 3
# class TreeNode:                                         Explanation: The three different integers are "123",
# def __init__(self, val=0, left=None,                    "34", and "8". Notice that "34" is only counted once.
     ,→ right=None):
# self.val = val
# self.left = left                                        Oracle Solution Code:
# self.right = right                                      class Solution {
class Solution:                                           public:
    def kthLargestLevelSum(self, root:                       int numDifferentIntegers(string word)
         ,→ TreeNode, k: int) -> int:                             ,→ {
        dq = collections.deque([root])                            int n = word.length();
        a = []                                                    unordered_set<string>s;
        while dq:                                                 int i=0;
            lvlsum = 0                                            while(i<n){
            for _ in range(len(dq)):                                  if(isdigit(word[i]) == false){
               n = dq.popleft()                                           i++;
               lvlsum += n.val                                            continue;
               if n.left: dq.append(n.                                }
                   ,→ right)                                          string temp = "";
               if n.right: dq.append(n.                               while(i<n && isdigit(word[i]))
                   ,→ left)                                                ,→ {
            a.append(lvlsum)                                              temp+=word[i];
        if len(a) < k:                                                    i++;
            return -1                                                 }
        else:                                                         int j=0;
            a.sort(reverse=True)                                      while(j<temp.length() && temp[
            return a[k-1]                                                  ,→ j] == '0') j++;
                                                                      temp = temp.substr(j);
                                                                      s.insert(temp);
Debugging Explanation: Fixed iteration on chil-                   }
dren nodes and indexing for kth largest element                   return s.size();

                                                   4192

<!-- page 21 -->

}                                                                       string temp;
};                                                                           while(i<n && isdigit(word[i]))
                                                                                  ,→ {
                                                                                 temp+=word[i];
                                                                                 i++;
Buggy Code:
                                                                             }
class Solution {                                                             int j=0;
public:                                                                      while(j<temp.length() && temp[
   int numDifferentIntegers(string word)                                          ,→ j] == '0') j++;
        ,→ {                                                                 temp = temp.substr(j);
        int n = word.length();                                               s.insert(temp);
        unordered_set<string>s;                                          }
        int i=0;                                                         return s.size();
        while(i<n){                                                 }
            if(isdigit(word[i]) == false){                      };
                i++;                                            ```
                continue;                                       <exp>
            }                                                   To fix the code, I added double quotes
            string temp = "Start of sub-                             ,→ and also removed the "Start of
                 ,→ string;                                          ,→ sub-string" as it was invalid
            while(i<n && isdigit(word[i]))                           ,→ syntax
                 ,→ {
                temp+=word[i];
                i++;                                            Debugging Explanation: To fix the code, I added
            }                                                   double quotes and also removed the "Start of sub-
            int j=0;                                            string" as it was invalid syntax
            while(j<temp.length() && temp[
                 ,→ j] == '0') j++;
            temp = temp.substr(j);                              Test Results: Run time: N/A
            s.insert(temp);                                     Run Memory: 0
        }                                                       Test Cases Results: complingerror
        return s.size();
    }
};                                                              Test Decision: False

                                                            6. GPT-3.5-Turbo, Java, undefined methods
Bug Explanation: The string temp is left unclosed
                                                                Question: Given an array of integers temperatures
after "Start of sub-string". This will cause an error.
                                                                represents the daily temperatures, return an array
                                                                answer such that answer[i] is the number of days
                                                                you have to wait after the ith day to get a warmer
GPT-3.5-Turbo Debugging:
                                                                temperature. If there is no future day for which this
p                                                               is possible, keep answer[i] == 0 instead.
class Solution {
public:
   int numDifferentIntegers(string word)                        Examples:              Input:     temperatures     =
        ,→ {                                                    [73,74,75,71,69,72,76,73]
        int n = word.length();                                  Output: [1,1,4,2,1,1,0,0]
        unordered_set<string>s;
        int i=0;
                                                                Oracle Solution Code:
        while(i<n){
            if(isdigit(word[i]) == false){                      class Solution {
                i++;                                                public int[] dailyTemperatures(int[]
                continue;                                               ,→ temperatures) {
            }

                                                         4193

<!-- page 22 -->

int[] arr = new int[temperatures.           public int[] dailyTemperatures(int[]
            ,→ length];                                 ,→ temperatures) {

        ArrayDeque<int[]> st = new                      int[] arr = new int[temperatures.
            ,→ ArrayDeque<>();                              ,→ length];

        int i=0, j=temperatures.length-1 ;              ArrayDeque<int[]> st = new
                                                            ,→ ArrayDeque<>();
        while( j >= 0){
                                                        int i=0, j=temperatures.length-1 ;
           if(st.size()==0){
               arr[i++] = 0;                            while( j >= 0){
           }
           else if (st.size()>0 && st.                     if(st.size()==0){
                ,→ peek()[0]>temperatures[                     arr[i++] = 0;
                ,→ j])                                     }
           {                                               else if (st.size()>0 && st.
               arr[i++]=1;                                      ,→ peek()[0]>temperatures[
           }                                                    ,→ j])
           else if (st.size()>0 && st.                     {
                ,→ peek()[0]<=temperatures                     arr[i++]=1;
                ,→ [j])                                    }
                                                           else if (st.size()>0 && st.
           { while(st.size()>0 && st.peek                       ,→ peek()[0]<=temperatures
               ,→ ()[0]<=temperatures[j])                       ,→ [j])
               ,→ {
                  st.pop();                                { while(st.size()>0 && st.peek
                                                               ,→ ()[0]<=temperatures[j])
                }                                              ,→ {
            if(st.size()==0){                                     st.pop();
                arr[i++]=0;
            }                                                  }
            else{                                          if(st.size()==0){
                arr[i++]=st.peek()[1]-j;                       arr[i++]=0;
            }                                              }
            }                                              else{
        st.push(new int[]{temperatures[j],                     arr[i++]=st.peek()[1]-j;
             ,→ j});                                       }
        j--;                                               }
        }
                                                        doSomething();

        int[] ans = new int[temperatures.               st.push(new int[]{temperatures[j],
             ,→ length]; int k=0;                            ,→ j});
        for(i=arr.length-1; i>=0; i--){                 j--;
            ans[k++]=arr[i];                            }
        }
        return ans;
    }                                                   int[] ans = new int[temperatures.
}                                                            ,→ length]; int k=0;
                                                        for(i=arr.length-1; i>=0; i--){
                                                            ans[k++]=arr[i];
                                                        }
Buggy Code:
                                                        return ans;
class Solution {                                    }

                                             4194

<!-- page 23 -->

}                                                                    st.push(new int[]{temperatures[j],
                                                                          ,→ j});
                                                                     j--;
                                                                     }
Bug Explanation: The method ’doSomething()’ is
called but it has not been defined anywhere in the
class.                                                               int[] ans = new int[temperatures.
                                                                          ,→ length]; int k=0;
                                                                     for(i=arr.length-1; i>=0; i--){
GPT-3.5-Turbo Debugging:
                                                                         ans[k++]=arr[i];
import java.util.ArrayDeque;                                         }
                                                                     return ans;
class Solution {                                                 }
    public int[] dailyTemperatures(int[]
        ,→ temperatures) {                                       // Added method for compilation
                                                                 public static void doSomething(){
        int[] arr = new int[temperatures.                            // Do nothing
            ,→ length];                                          }
                                                            }
        ArrayDeque<int[]> st = new
            ,→ ArrayDeque<>();

        int i=0, j=temperatures.length-1 ;                  Debugging Explanation: Added empty method
                                                            doSomething() to fix a compile time error
        while( j >= 0){

             if(st.size()==0){                              Test Results: Run time: 25 ms
                 arr[i++] = 0;                              Run Memory: 60564000
             }                                              Test Cases Results: 11111111111111111111111111
             else if (st.size()>0 && st.                    1111111111111111111111
                  ,→ peek()[0]>temperatures[
                  ,→ j])
             {                                              Test Decision: True
                 arr[i++]=1;
             }                                          7. GPT-3.5-Turbo, Python3, variable error
             else if (st.size()>0 && st.
                  ,→ peek()[0]<=temperatures                Question: Given a 0-indexed integer array nums,
                  ,→ [j])                                   find the leftmost middleIndex (i.e., the smallest
                                                            amongst all the possible ones). A middleIndex
             { while(st.size()>0 && st.peek                 is an index where nums[0] + nums[1] + ... +
                 ,→ ()[0]<=temperatures[j])                 nums[middleIndex-1] == nums[middleIndex+1] +
                 ,→ {                                       nums[middleIndex+2] + ... + nums[nums.length-1].
                    st.pop();                               If middleIndex == 0, the left side sum is considered
                                                            to be 0. Similarly, if middleIndex == nums.length -
                 }                                          1, the right side sum is considered to be 0. Return the
             if(st.size()==0){                              leftmost middleIndex that satisfies the condition, or
                 arr[i++]=0;                                -1 if there is no such index.
             }
             else{
                 arr[i++]=st.peek()[1]-j;                   Examples: Input: nums = [2,3,-1,8,4]
             }                                              Output: 3
             }                                              Explanation: The sum of the numbers before index 3
                                                            is: 2 + 3 + -1 = 4
        doSomething();                                      The sum of the numbers after index 3 is: 4 = 4

                                                     4195

<!-- page 24 -->

Oracle Solution Code:                                                      ,→ int]) -> int:
class Solution:                                                           def dnc(l, r, lo, hi):
    def findMiddleIndex(self, nums: List[                                     if l == r:
         ,→ int]) -> int:                                                         return l if lo == hi else
        def dnc(l, r, lo, hi):                                                        ,→ -1
            if l == r - 1:
                return l if lo == hi else                                      mid = (l + r) // 2
                    ,→ -1                                                      right = sum(nums[mid:r])
                                                                               left = sum(nums[l:mid])
              mid = (l + r) // 2
              right = sum(nums[mid:r])                                        left_ind = dnc(l, mid, lo, hi
              left = sum(nums[l:mid])                                             ,→ + left)
                                                                              return left_ind if left_ind !=
             left_ind = dnc(l, mid, lo, hi                                        ,→ -1 else dnc(mid + 1, r
                 ,→ + right)                                                      ,→ , lo + left, hi)
             return left_ind if left_ind !=                               return dnc(0, len(nums), 0, 0)
                 ,→ -1 else dnc(mid, r, lo
                 ,→ + left, hi)
         return dnc(0, len(nums), 0, 0)
                                                                 Debugging Explanation: The condition for termi-
                                                                 nation was wrong, changed r-1 to r and mid to mid+1
                                                                 because mid is already included.
Buggy Code:

class Solution:
    def findMiddleIndex(self, nums: List[                        Test Results: Run time: N/A
         ,→ int]) -> int:                                        Run Memory: 16508000
        def dnc(l, r, lo, hi):                                   Test Cases Results: 00111111100111110011111111
            if l == r - 1:                                       01111001111111111001100000000000000000000
                return l if lo == hi else                        00000000010001100011111101010101001000010
                    ,→ -1                                        00000000000000000000000000010101011101011
                                                                 00110010010011100000000000000000000000000
              mid = (l + r) // 2                                 00000010000100101100000010000000000000000
              right = sum(nums[mid:r])                           00001011111111111111111111111100000000000
              left = sum(nums[l:mid])                            0000000001111100000111

             left_ind = dnc(l, mid, lo, hi
                 ,→ + left)                                      Test Decision: False
             return left_ind if left_ind !=
                 ,→ -1 else dnc(mid, r, lo
                                                             8. GPT-3.5-Turbo, C++, double bugs
                 ,→ + left, hi)
         return dnc(0, len(nums), 0, 0)
                                                                 Question: Given two strings s and goal, return true
                                                                 if you can swap two letters in s so the result is equal
                                                                 to goal, otherwise, return false. Swapping letters is
Bug Explanation: The bug is in the line "left_ind                defined as taking two indices i and j (0-indexed) such
= dncl, mid, lo, hi + lef t" where ’left’ should be              that i != j and swapping the characters at s[i] and s[j].
replaced with ’right’. This error will result in incor-          For example, swapping at indices 0 and 2 in "abcd"
rect values for the left and right sums, causing the             results in "cbad".
function to incorrectly identify the middle index or
terminate prematurely.
                                                                 Examples: Input: s = "ab", goal = "ba"
                                                                 Output: true
GPT-3.5-Turbo Debugging:                                         Explanation: You can swap s[0] = ’a’ and s[1] = ’b’
class Solution:                                                  to get "ba", which is equal to goal.
    def findMiddleIndex(self, nums: List[

                                                          4196

<!-- page 25 -->

Oracle Solution Code:                                         int n=s.length(), m=p.length();
class Solution {                                              if(n!=m) return false;
public:
    bool buddyStrings(string s, string p)                     vector<int> freq(26,0);
         ,→ {
        int n=s.length(), m=p.length();                       int first=-1, second=-1;
        if(n!=m) return false;                                for(int i=0;i<=n;i++){
                                                                  if(s[i] != p[i]){
         vector<int> freq(26,0);                                      if(first==-1){
                                                                          first=i;
         int first=-1, second=-1;                                     }else if(second==-1){
         for(int i=0;i<n;i++){                                            second=i;
             if(s[i] != p[i]){                                        }else{
                 if(first==-1){                                           return false;
                     first=i;                                         }
                 }else if(second==-1){                            }
                     second=i;                                    freq[s[i]-'z']++;
                 }else{                                       }
                     return false; // more
                         ,→ than 2                        if(first == -1 && second == -1){
                         ,→ mismatching                           for(int i=0;i<26;i++) if(freq[
                         ,→ characters                                ,→ i] > 1) return true;
                 }                                                return false;
             }                                                }else if(second == -1){
             freq[s[i]-'a']++;                                    return false;
         }                                                    }

     // similar strings                                       return (s[first]==p[second] && s[
         if(first == -1 && second == -1){                         ,→ second]==p[first]);
             for(int i=0;i<26;i++) if(freq[               }
                 ,→ i] > 1) return true; //          };
                 ,→ can swap similar
                 ,→ characters
             return false; // all                    Bug Explanation: indexing error+ operation error
                 ,→ characters occur only
                 ,→ once
         }else if(second == -1){                     GPT-3.5-Turbo Debugging:
             return false; // exactly 1
                 ,→ mismatch                         class Solution {
         }                                           public:
                                                         bool buddyStrings(string s, string p)
         return (s[first]==p[second] && s[                    ,→ {
             ,→ second]==p[first]); //                       int n=s.length(), m=p.length();
             ,→ check similarity on 2                        if(n!=m) return false;
             ,→ mismatched indexes
     }                                                        vector<int> freq(26,0);
};
                                                              int first=-1, second=-1;
                                                              for(int i=0;i<n;i++){ // modified
                                                                   ,→ from i<=n to i<n
Buggy Code:
                                                                  if(s[i] != p[i]){
class Solution {                                                      if(first==-1){
public:                                                                   first=i;
    bool buddyStrings(string s, string p)                             }else if(second==-1){
        ,→ {                                                              second=i;

                                              4197

<!-- page 26 -->

}else{
                       return false;
                   }
              }
              freq[s[i]-'a']++; // modified
                  ,→ from 'z' to 'a'
         }

     if(first == -1 && second == -1){
             for(int i=0;i<26;i++) if(freq[
                 ,→ i] > 1) return true;
             return false;
         }else if(second == -1){
             return false;
         }

         return (s[first]==p[second] && s[
             ,→ second]==p[first]);
     }
};

Debugging Explanation: 1. Modified the loop
condition from i<=n to i<n to prevent accessing out
of range. 2. Changed the index calculation in freq[]
from s[i]-’z’ to s[i]-’a’ to get the correct index of the
frequency array.

Test Results: Run time: 5 ms
Run Memory: 7144000
Test Cases Results: 11111111111111111111111111
1111111111111

Test Decision: True

                                                            4198
