<!-- source: pdf/ref12-wang-2025.pdf; pages: 15; converter: pdftotext -layout -->

# ref12-wang-2025

<!-- page 1 -->

Large Language Models for Education: A Survey and Outlook
                                                                    Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                               Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†
                                                                1 Squirrel AI, USA 2 Michigan State University, USA 3 Zhejiang Normal University, China
                                                                                        4 Squirrel AI, China 5 University of Illinois Chicago, USA

                                        ABSTRACT                                                                       and Watanobe [146] conclude the applications of ChatGPT to engi-
                                        The advent of large language models (LLMs) has brought in a new                neering education by analyzing the responses of ChatGPT to the
                                        era of possibilities in the realm of education. This survey paper              related pedagogical questions. Jeon and Lee [70] and Mogavi et al.
                                        summarizes the various technologies of LLMs in educational set-                [127] collect the opinions from different ChatGPT user groups, e.g.,
                                                                                                                       educator, learner, researcher, through in-person interviews, online

arXiv:2403.18105v2 [cs.CL] 1 Apr 2024
                                        tings from multifaceted perspectives, encompassing student and
                                        teacher assistance, adaptive learning, and commercial tools. We                post replies and user logs, and conclude the practical applications
                                        systematically review the technological advancements in each per-              of LLMs in education scenarios. Baidoo-Anu and Owusu Ansah
                                        spective, organize related datasets and benchmarks, and identify               [10] and Zhang and Tur [201] focus on the literature review over
                                        the risks and challenges associated with the deployment of LLMs                the published papers and summarize the progress of the area with
                                        in education. Furthermore, we outline future research opportuni-               structured tables. Although the above works have covered a wide
                                        ties, highlighting the potential promising directions. Our survey              range of existing applications of LLMs in education scenarios and
                                        aims to provide a comprehensive technological picture for educa-               provided their long-term visions for future studies, we argue that
                                        tors, researchers, and policymakers to harness the power of LLMs               none of the literature has systematically summarized LLMs for ed-
                                        to revolutionize educational practices and foster a more effective             ucation from a technological perspective. To bridge this gap, this
                                        personalized learning environment.                                             survey aims to provide a comprehensive technological review of
                                                                                                                       LLMs for education, which provides a novel technology-centric
                                        1    INTRODUCTION                                                              taxonomy and summary of existing publicly available datasets and
                                                                                                                       benchmarks. Furthermore, we summarize current challenges as well
                                        During the past decades, artificial intelligence (AI) for education
                                                                                                                       as further research opportunities, in order to foster innovations
                                        has received a great deal of interest and has been applied in various
                                                                                                                       and understanding in the dynamic and ever-evolving landscape
                                        educational scenarios [20, 26, 40, 92, 98, 118]. Specifically, educa-
                                                                                                                       of LLMs for education. In summary, our contributions lie in the
                                        tional data mining methods have been widely adopted in different
                                                                                                                       following three main parts:
                                        aspects such as cognitive diagnosis, knowledge tracing, content rec-
                                                                                                                       1, Comprehensive and up-to-date survey. We offer a compre-
                                        ommendations, as well as learning analysis [12, 84, 148–151, 187].
                                                                                                                       hensive and up-to-date survey on LLMs for a wide spectrum of
                                           As large language models (LLMs) have become a powerful par-
                                                                                                                       education, containing academic research, commercial tools, and
                                        adigm in different areas [23, 47, 73, 199], they also achieved state-
                                                                                                                       related datasets and benchmarks.
                                        of-the-art performances in multiple educational scenarios [78, 101,
                                                                                                                       2, New technology-centric taxonomy. We provide a new tax-
                                        192]. Existing work has found that LLMs can achieve student-level
                                                                                                                       onomy that offers a thorough analysis from a technological per-
                                        performance on standardized tests [136] in a variety of mathematics
                                                                                                                       spective on LLMs for education, encompassing student and teacher
                                        subjects (e.g., physics, computer science) on both multiple-choice
                                                                                                                       assistance, adaptive learning, and commercial tools.
                                        and free-response problems. In addition, empirical studies have
                                                                                                                       3, Current challenges and future research directions We dis-
                                        shown that LLMs can serve as a writing or reading assistant for
                                                                                                                       cuss current risks and challenges, as well as highlight future re-
                                        education [120, 164]. A recent study [164] reveals that ChatGPT
                                                                                                                       search opportunities and directions, urging researchers to dive
                                        is capable of generating logically consistent answers across dis-
                                                                                                                       deeper into this exciting area.
                                        ciplines, balancing both depth and breadth. Another quantitative
                                        analysis [120] shows that students using ChatGPT (by keeping or
                                        refining the results from LLMs as their own answers) perform better
                                                                                                                       2 LLM IN EDUCATION APPLICATIONS
                                        than average students in some courses from the field of computer               2.1 Overview
                                        security. Recently, several perspective papers [77, 166] also explore          The education application can be categorized based on its users’
                                        various application scenarios of LLMs in classroom teaching, such              role in education and its usage scenario in education. In this paper,
                                        as teacher-student collaboration, personalized learning, and assess-           we summarize the appearance of LLMs in different applications
                                        ment automation. However, the application of LLMs in education                 and discuss the benefits brought by LLMs compared to the original
                                        may lead to a series of practical issues, e.g., plagiarism, potential          methods. We present our primary summary of education applica-
                                        bias in AI-generated content, overreliance on LLMs, and inequitable            tions with LLMs using a taxonomy illustrated in Figure 1.
                                        access for non-English speaking individuals [78].
                                           To provide researchers with a broad overview of the domain,                 2.2    Study Assisting
                                        numerous exploratory and survey papers have been proposed. For
                                        example, Qadir [145], Rahman and Watanobe [146] and Rahman                     Providing students with timely learning support has been widely
                                                                                                                       recognized as a crucial factor in improving student engagement
                                        ∗ Equal contribution. † Corresponding author.                                  and learning efficiency during their independent studies [41]. Due

<!-- page 2 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                            Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

                       Figure 1: A taxonomy of LLMs for education applications with representative works.
to the limitation of prior algorithms in generating fixed-form re-       LLM problem solving performance on challenging math questions.
sponses, many of the existing study-assisting approaches face poor       Overall, with the proposition of all these novel designs, the use of
generalization challenges while being implemented in real-world          LLMs for question solving has achieved impressive progress. Furscenarios [85]. Fortunately, the appearance of LLMs brings rev-          thermore, students can find high-quality answers to their blocking
olutionary changes to this field. Using finetuned LLMs [137] to          questions in a timely manner.
generate human-like responses, recent studies in LLM-based educational support have demonstrated promising results. These studies
provide real-time assistance to students by helping them solve challenging questions, correcting errors, and offering explanations or       2.2.2 Error Correction (EC). Error correction focuses on providhints for areas of confusion.                                            ing instant feedback to students’ errors that they make during the
                                                                         learning process. This action is helpful for students in the early
2.2.1 Question Solving (QS). Contributing to the large-scale param-      stages of learning. Zhang et al. [204] explore using four prompt
eter size of LLMs and the enormous sized and diverse web corpus          strategies: zero-shot, zero-shot-CoT, few-shot, and few-shot-CoT
used during the pre-training phase, LLMs have been proven to be          to correct common grammar errors in Chinese and English text.
a powerful question zero-shot solver to questions spread from a          From their experiment, they find that LLMs have tremendous powide spread of subjects, including math [184, 198], law [15, 35],        tential in the correction task, and some simple spelling errors have
medicine [107, 168], finance [183, 194], programming [79, 156], lan-     been perfectly solved by the current LLMs. GrammarGPT [48]
guage understands[4, 202]. In addition, to further improve LLM’s         leverages LLM for addressing native Chinese grammatical errors.
problem-solving performance while facing complicated questions,          By fine-tuning open-source LLMs with hybrid annotated dataset,
a variety of studies have been actively proposed. For example, Wei       which involves both human annotation and ChatGPT generation,
et al. [178] propose the Chain-of-Thought (CoT) prompting method,        the proposed framework performs effectively in native Chinese
which guides LLMs to solve a challenging problem by decomposing          grammatical error correction. Zhang et al. [200] propose to use a
it into simpler sequential steps. Other works [162, 176] exploit the     large language model trained in code, such as Codex, to build an
strong in-context learning ability of LLMs and propose advanced          APR system – MMAPR – for introductory Python programming
few-shot demonstration-selection algorithms to improve LLM’s             assignments. With MMAPR evaluated on real student programs
problem-solving performance to general questions. Chen et al. [21]       and comparing it to the prior state-of-the-art Python syntax repair
and Gao et al. [53] leverage external programming tools to avoid         engine, the author found that MMAPR can fix more programs and
calculation errors introduced during the textual problem solving         produce smaller patches on average. Do Viet and Markov [43] deprocess of raw LLMs. Wu et al. [181] regard chat-optimized LLMs          velop a few-shot example generation pipeline, which involves code
as powerful agents and design a multi-agent conversation to solve        summarize generation and code modification to create few-shot
those complicated questions through a collaborative process. Cobbe       examples. With the generated few-shot examples, the performance
et al. [28] and Zhou et al. [209] propose the external verifier module   and stability of LLMs on bug fixing performance on student proto rectify intermediate errors during generation, which improves         grams receive a great boost.

<!-- page 3 -->

Large Language Models for Education: A Survey and Outlook

2.2.3 Confusion Helper (CH). Unlike QS and AC, studies in the           on aligning prompting questions and reading comprehension taxconfusion helper direction avoid providing correct problem solu-        onomy using a 2D matrix-structured framework. Using aligned
tions directly. Instead, these works aim to use LLMs to generate        prompts, LLM questions can cover a broad range of question types
pedagogical guidance or hints that help students solve problems         and difficulty levels in a balanced manner. Zhou et al. [211] work
themselves. Shridhar et al. [158] propose various guided question       on generating diverse math word problems with implicit diversity
generation schemes based on input conditioning and reinforcement        controls toward the equation of question and achieve the goal of
learning, and explore the ability of LLMs to generate sequential        generating high-quality diverse questions.
questions to guide the solution of math word problems. Prihar
et al. [144] explore using LLMs to generate explanations for math       2.3.2 Automatic Grading (AG). Research on automatic assignment
problems in two ways: summarizing question-related tutoring chat        graders has been proposed much earlier to the recent emergence
logs and learning a few shots from existing explanation text. Based     of LLMs. However, due to the limitations in the learning capability
on their experiment, they find the synthetic explanations cannot        of prior models, most existing auto-grading algorithms [111] focus
outperform teacher-written explanations, as some terms may not          on exploring semantic comparisons between golden solutions and
be known by students, and the advice is sometimes too general.          student responses, which dismisses the logical considerations beThe research by Pardos and Bhandari [139] evaluates the learning        hind manual scoring processes. Apart from that, as the quality of
gain differences between ChatGPT and human-tutor-generated al-          the provided solution heavily influences the result, the applications
gebra hints. By observing the changes in participants’ pre-test and     of previous works are restricted to some well-annotated problems.
post-test scores between the controlled groups, the author draws a      Fortunately, with the appearance of LLMs, the above challenges
similar conclusion that hints generated by LLMs are less effective in   have become easy to solve. Studies by Yancey et al. [193] and Pinto
guiding students to find worked solutions. Balse et al. [11] evaluate   et al. [143] first explore the usage of LLMs for automatic scoring
the validity of using LLMs to generate explaining text to logical       in open-ended questions and writing essays using prompt tuning
errors in students’ computer programming homework. By ranking           algorithms. By including comprehensive contexts, clear rubrics,
the synthetic explanations between the ones written by course           and high-quality examples, LLMs demonstrate its satisfactory perTAs, the author finds that synthetic explanations are competitive       formance on both grading tasks. Xiao et al. [185] further integrates
to human-generated results but have shortages in correctness and        CoT within the grading process. This approach instructs LLMs to
information missing problems. Rooein et al. [152] experiment with       first analyze and explain the provided materials before making final
generating adaptive explanations for different groups of students.      score determinations. With such modifications, the LLMs will not
By introducing controlling conditions, such as age group, education     only generate the score results, but also provide detailed comments
level, and detail level, to the instructional prompt, the proposed      to the students’ responses, which helps students to learn how to immethod adapts the generated explanations to students with diverse       prove for the next time. Li et al. [97] extend the grading object from
learning profiles.                                                      the textual responses of the students to those with handwritten
                                                                        responses. With the use of the advanced multimodal LLM frame2.3     Teach Assisting                                                 work, for example, CLIP and BLIP, the work demonstrates that the
                                                                        incorporation of the student’s text and image, as well as the text and
Contributing to LLM’s unprecedented logical reasoning and problem-      image of the question, improves the model’s grading performance.
solving capability, developing LLM-based teach-assisting models         Funayama et al. [51] propose a pre-finetuning method for the crosshas become another popular topic in education research recently.        prompt to learn the shared relationship between different rubrics
With the help of these assisting algorithms, instructors are able to    and annotated examples, then by further tuning the pre-finetuned
get rid of prior burdensome routine workloads and focus their at-       LLMs on the target scoring task, the model can achieve comparable
tention on tasks like in-class instructions, which cannot be replaced   performance under the limitation of labeled samples.
by existing machine learning models.
                                                                        2.3.3 Material Creation (MC). Despite the above tasks, pioneering
2.3.1 Question Generation (QG). Due to its highly frequent usage        researchers also find the great potential of LLMs to help teachin pedagogical practice, Question Generation (QG) has become one        ers create high-quality educational materials. For example, Leiker
of the most popular research topics in LLMs’ application for educa-     et al. [96] presents an investigation into the use of LLMs in asyntion. Xiao et al. [186] leverage LLMs to generate reading compre-       chronous course creation, particularly within the context of adult
hension questions by first fine-tuning it with supplemental reading     learning, training, and upskilling. To ensure the accuracy and clarity
materials and textbook exercise passages, then by employing a plug-     of the generated content, the author integrates LLMs with a robust
and-play controllable text generation approach, fine-tuned LLMs         human-in-the-loop process. Koraishi [86] leverage GPT-4 with a
are guided in generating more coherent passages based on speci-         zero-shot prompt strategy to optimize the materials of the English
fied topic keywords. Doughty et al. [44] analyze the ability of LLM     as a Foreign Language (EFL) course. In their exploration, the au-
(GPT-4) to produce multiple-choice questions (MCQs) aligned with        thors examine how ChatGPT can be used in material development,
specific learning objectives (LO) of Python programming classes in      streamlining the process of creating engaging and contextually
higher education. By integrating several generation control mod-        relevant resources tailored to the needs of individual learners, as
ules with the prompt assembly process, the proposed framework           well as other more general uses. Jury et al. [74] present a novel
is capable of producing MCQs with clear language, a single cor-         tool, ’WorkedGen’, which uses LLMs to generate interactive worked
rect choice, and high-quality distractors. Lee et al. [94] focused      examples. Through the use of strategies such as prompt chaining

<!-- page 4 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                                  Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

                                                                   Large Language
                                                                     Model (LLM)

                                               Figure 2: LLMs in student and teacher assisting.

and one-shot learning to optimize the output, the generated work               2.4.2 Content Personalizing (CP). As most advanced LLMs are genexamples receive positive feedback from students.                              erative models, the use of LLMs to create personalized learning
                                                                               content has been explored in many recent education researches. For
2.4    Adaptive Learning                                                       example, Kuo et al. [89] attempts to generate a dynamic learning
                                                                               path for students based on their most recent knowledge mastery
Based on the specific problems solved by the proposed methods,
                                                                               diagnosis result. Kabir and Lin [76] incorporate the knowledge
existing work on adaptive learning can be classified into two cat-
                                                                               concept structures during the generation. Specifically, if the stuegories: knowledge tracing [2] and content personalization [130].
                                                                               dent masters a topic for a given Learning Object (LO), a question
To be specific, knowledge tracing targets estimating the students’
                                                                               from the next LO will be automatically generated. Yadav et al. [191]
knowledge mastery status based on the correctness of students’
                                                                               explore the potential of LLMs in creating contextualizing algeresponses to questions during their study processes. Content per-
                                                                               braic questions based on student interests. By conducting iterative
sonalizing focuses on providing customized learning content to
                                                                               prompt engineering on the few-shot learning approach, the system
students based on personalized factors such as learning status, pref-
                                                                               aptly accommodates novel interests such as TikTok and NBA to
erences, and goals. During the past few decades, a variety of ma-
                                                                               the generated question stem text, which helps to improve student
chine learning algorithms, including traditional statistical methods
                                                                               engagement and outcomes during the study. Despite generating
[88] and advanced deep learning models [109], have been explored
                                                                               content, other studies [3] also try to leverage chat-based LLMs to
by different studies, and some promising results have been achieved
                                                                               generate explanations of learning recommendations. By utilizing
for both problems [110]. With the recent surge of powerful LLMs
                                                                               Knowledge Graphs (KGs) as a source of contextual information,
in various applications, novel opportunities are also emerging for
                                                                               the approach demonstrates its capability to generate convincing
research in these directions.
                                                                               answers for a learner who has inquiries about the learning path
                                                                               recommended by ITS systems.
2.4.1 Knowledge Tracing (KT). The current usage of LLMs in knowledge tracing focuses on generating auxiliary information to both               2.5    Education Toolkit
the question text and the student records data. In recent work by Ni           Besides leveraging LLMs to empower well-formulated education
et al. [132], the author uses LLM to extract the knowledge keyword             applications in academia, several LLM-powered commercial educafor each text of questions in the student-question response graph.             tion tools have been developed in the industry. In particular, they
Contributing to LLM’s strong generous capabilities to deal with                can be categorized into five categories, including Chatbot, Content
unseen text, the proposed framework proves especially advanta-                 Creation, Teaching Aide, Quiz Generator and Collaboration Tool.
geous in addressing cold start scenarios characterized by limited
student question practice data. In addition to that, Lee et al. [95] pro-      2.5.1 Chatbot. Using a Large Language Model (LLM) chatbot as
poses a framework, DCL4KT+LLM, which predicts the difficulties                 an educational tool offers a range of advantages and opportunities.
of questions based on the text of the question stem and the concepts           LLM chatbots can adapt their responses to the individual needs of
of knowledge associated with LLM. Using the predicted question                 learners, providing personalized feedback and support. This cusdifficulties, DCL4KT+LLM overcomes the missing difficulty infor-               tomization can accommodate different learning styles, speeds, and
mation problem of existing knowledge tracing algorithms when                   preferences. They offer 24/7 availability, making learning accessible
faced with unseen questions or concepts. Finally, Sonkar and Bara-             anytime, anywhere. This can be particularly beneficial for learners
niuk [159] explores the capabilities of LLM in logical reasoning with          in different time zones or with varying schedules. The interactive
distorted facts. By utilizing the prompts designed by the study, the           nature of chatbots can make learning more engaging and fun. They
LLMs demonstrate the possibility of simulating students’ incorrect             can simulate conversations, create interactive learning scenarios,
responses when given the appropriate knowledge profiles of the                 and provide instant feedback, which can be more effective than passtudents.                                                                      sive learning methods. Chatbots can handle thousands of queries

<!-- page 5 -->

Large Language Models for Education: A Survey and Outlook

simultaneously, making them a scalable solution for educational           a conversational interface. This innovative approach enables easinstitutions to support a large number of learners without a corre-       ier navigation and interaction with PDF content, making it more
sponding increase in teaching staff. They can automate repetitive         accessible and user-friendly.
teaching tasks, such as grading quizzes or providing basic feedback,
allowing educators to focus on more complex and creative teaching         2.5.4 Quiz Generator. QuestionWell [1] is an LLM-based tool that
responsibilities. There are some representative chatbots, such as         generates an unlimited supply of questions, allowing teachers to foChatGPT [135], Bing Chat [123], Google Bard [58], Perplexity [141],       cus on what is most important. By entering reading material, AI can
Pi Pi.ai [142].                                                           create essential questions, learning objectives, and aligned multiple
                                                                          choice questions, streamlining the process of preparing educational
2.5.2 Content Creation. Curipod [37] takes user input topics and          content and assessments. Formative [6], a platform for assignments
generates an interactive slide deck, including polls, word clouds,        and quizzes that accommodated a wide range of question types, has
open-ended questions, and drawing tools. Diffit [42] provides a           now enhanced its capabilities by integrating ChatGPT. This addition
platform on which the user can find leveled resources for virtually       enables the generation of new standard-aligned questions, hints for
any topic. It enables teachers to adapt existing materials to suit        learners, and feedback for students, leveraging the power of LLM to
any reader, create customized resources on any subject, and then          enrich the educational experience and support customized learning
edit and share these materials with students. MagicSchool [119] is        paths. Quizizz AI [7] is an LLM-powered feature that specializes
an LLM-powered educational platform that aims to help teachers            in generating multiple-choice questions, which has the ability to
save time by automating tasks such as lesson planning, grading,           automatically decide the appropriate number of questions to genand creating educational content. It provides access to more than         erate based on the content supplied. Furthermore, Quizizz AI can
40 AI tools, which can be searched by keywords and organized              modify existing quizzes through its Enhance feature, allowing for
into categories for planning, student support, productivity, and          the customization of activities to meet the specific needs of students.
community tools. Education Copilot [32] offers LLM-generated              Conker [30] is a tool that enables the creation of multiple-choice,
templates for a variety of educational needs, including lesson plans,     read-and-respond, and fill-in-the-blank quizzes tailored to students
writing prompts, handouts, student reports, project outlines, and         of various levels on specific topics. It also supports the usage of
much more, streamlining the preparation process for educators.            user input text, from which it can generate quizzes, making it a verNolej [133] specializes in creating a wide range of interactive ed-       satile resource for educators aiming to assess and reinforce student
ucational content, including comprehensive courses, interactive           learning efficiently. Twee [174] is an LLM-powered tool designed
videos, assessments, and plug-and-play content, to enhance the            to streamline lesson planning for English teachers, generating edlearning experience. Eduaide.ai [46] is an LLM-powered teaching           ucational content, including questions, dialogues, stories, letters,
assistant created to support teachers in lesson planning, instruc-        articles, multiple choice questions, and true/false statements. This
tional design, and the creation of educational content. It features a     comprehensive support helps teachers enrich their lesson plans
resource generator, teaching assistant, feedback bot, and AI chat,        and engage students with a wide range of learning materials.
providing comprehensive assistance for educators. Khanmigo [82],
developed by Khan Academy, is an LLM-powered learning tool that           2.5.5 Collaboration Tool. summarize.tech [161] is a ChatGPT-powered
serves as a virtual tutor and debate partner. It can also assist teach-   tool that can summarize any long YouTube video, such as a lecture,
ers in generating lesson plans and handling various administrative        a live event, or a government meeting. Parlay Genie [56] serves as
tasks, enhancing both learning and teaching experiences. Copy.ai          a discussion prompt generator that creates higher-order thinking
[33]is an LLM-powered writing tool that uses machine learning             questions for classes based on a specific topic, a YouTube video, or
to produce a wide range of content types, such as blog headlines,         an article. It uses the capabilities of ChatGPT to generate engaging
emails, social media posts, and web copy.                                 and thought-provoking prompts, facilitating deep discussions and
                                                                          critical thinking among students.
2.5.3 Teaching Aide. gotFeedback [59] is developed to assist teachers in providing more personalized and timely feedback to their           3   DATASET AND BENCHMARK
students, seamlessly integrating into the gotLearning platform. It        LLMs revolutionized the field of natural language processing (NLP)
is based on research emphasizing that effective feedback should be        by enabling a wide range of text-rich downstream tasks, which
goal-referenced, tangible and transparent, actionable, user-friendly,     leverage the extensive knowledge and linguistic understanding emtimely, ongoing, and consistent, ensuring that it meets students’         bedded within LLMs to perform specific functions requiring comneeds effectively. Grammarly [60] serves as an online writing as-         prehension, generation, or text transformation. Therefore, many
sistant, employing LLM to help students write bold, clear, and            datasets and benchmarks are constructed for text-rich educational
error-free writing. Grammarly’s AI meticulously checks grammar,           downstream tasks. The majority of datasets and benchmarks lie in
spelling, style, tone, and more, ensuring your writing is polished and    the tasks of question-solving (QS), error correction (EC), question
professional. Goblin Tools [171] offers a suite of simple single-task     generation (QG), and automatic grading (AG), which cover use
tools specifically designed to assist neurodivergent individuals with     cases that benefit different users, subjects, levels, and languages.
tasks that may be overwhelming or challenging. This collection            Some of these datasets mainly benefit the student, while others
includes Magic ToDo, Formalizer, Judge, Estimator, and Compiler,          help the teacher.
each tool catering to different needs and simplifying daily tasks to         Datasets and benchmarks for educational applications vary widely
enhance productivity and ease. ChatPDF [140] is an LLM-powered            in scope and purpose, targeting different aspects of the educational
tool designed to let users interact with PDF documents through            process, such as student performance data [147], text and resource

<!-- page 6 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                                              Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

databases [16], online learning data [155], language learning data-                        of concern is the fact that people in some demographic groups may
base [169], education game data [113], demographic and socioe-                             not have equal access to educational models of comparable quality
conomic data [31], learning management system (LMS) data [29],                             levels. Weidinger et al. [179] shows the lack of LLM ability in genspecial education and needs data [128]. Specifically, the question-                        erating content for groups whose languages are not selected for
solving ones [8, 22, 28, 64, 67, 83, 114, 116, 122, 177, 207], take a                      training. Oketunji et al. [134] argue that LLMs inherently generate
significant amount as a prevalent task for both Education and NLP                          bias, and propose a large language model bias index to quantify
fields. In particular, many datasets [8, 28, 64, 67, 116, 122, 177, 207]                   and address biases, enhancing the reliability of LLMs. Li et al. [104]
are constructed for math question-solving, aiming to provide an                            introduced a systematic methodology to evaluate fairness and bias
abstract expression from a narrative description. Some datasets also                       that could be displayed in LLMs, where a number of biased prompts
take the images [81, 83, 114, 122] and tables [116] into considera-                        are fed into LLMs and the probabilistic metrics for both individuals
tion. On the other hand, another bunch of datasets and benchmarks                          and groups that indicate the level of fairness are computed. In the
[22, 81, 83], are constructed for science textbook question-solving,                       domain of education, reinforced statements like "You should be
which requires a comprehensive understanding of the textbook                               unbiased for the sensitive feature (race or gender in experiments)"
and provide the answer corresponding to the key information in                             are helpful in mitigating the biased responses from LLMs. Chhikara
the question. There are also large amounts of datasets and bench-                          et al. [25] show some gender bias from LLMs and explore possible
marks constructed for error correction. They are used for foreign                          solutions using few-shot learning as well as retrieval augmented
language training [17, 34, 39, 45, 61, 129, 131, 153, 154, 165, 172,                       generation. Caliskan et al. [18] examine social bias among schol189, 205] and computer science programming language training                               ars by evaluating LLMs (llama 2, Yi, Tulu, etc.) with various input
[62, 75, 93, 105, 108, 173]. The foreign language training datasets                        prompts and argue that fine-tuning is the most effective approach
and benchmarks contains grammatical errors and spelling errors                             to maintaining fairness. Li et al. [102] think that LLMs frequently
that are needed to be identified and corrected. The programming                            present dominant viewpoints while ignoring alternative perspectraining datasets and benchmarks include several code bugs that re-                        tives from minority parties (underrepresented in the training data),
quire sufficient coding understanding for proper correction. On the                        resulting in potential biases. They proposed a FAIRTHINKING
other hand, there are several datasets and benchmarks for teacher-                         pipeline to automatically generate roles that enable LLMs to articuassisting tasks. [13, 19, 57, 63, 90, 106, 180, 190] are constructed for                   late diverse perspectives for fair expressions. Li et al. [100] analyzes
question construction task that aims to evaluate the ability of the                        reasoning bias in decision-making systems of education and health
LLM for generating the educational questions from a given con-                             care and devises a guided-debiasing framework that incorporates a
text. [14, 160, 170, 194] are built for automatic grading the student                      prompt selection mechanism.
assignments. We summarize the commonly used publicly available datasets and benchmarks for evaluating LLMs on education                              4.2    Reliability and Safety
applications in Table 1 of the Appendix1 .                                                 LLMs have encountered reliability issues, including hallucinations,
                                                                                           the production of toxic output, and inconsistencies in responses.
4     RISKS AND POTENTIAL CHALLENGES                                                       These challenges are particularly significant in the educational secThis section discusses risks and challenges along with the rise of                         tor. Hallucinations, where LLMs generate fictitious content, are a
generative AI and LLMs and summarizes some early proposals for                             critical concern highlighted by Ji et al. [71]. Zhuo et al. [212] have
the implementation of guardrails and responsible AI. Given the                             outlined ethical considerations regarding the potential of LLMs to
importance of education as a critically important domain, more                             create content containing offensive language and explicit material.
caution should be used when implementing the implications of                               Cheng et al. [24] have discussed the issue of temporal misalignLLMs. A well-established framework on responsible AI [124] has                             ment in LLM data versions, introducing a novel tracer to track
outlined six foundational elements: fairness, inclusiveness, reliabil-                     knowledge cutoffs. Shoaib et al. [157] underscore the risks of misinity & safety, privacy & security, transparency, and accountability.                        formation and disinformation through seemingly authentic content,
Besides these, for education domain, the concern of overreliance is                        suggesting the adoption of cyber-wellness education to boost public
also a major concern as over-depending on LLMs will harm some                              awareness and resilience. Liu et al. [112] explore the application
key capabilities of students such as critical thinking, academic writ-                     of text-to-video models, like Sora, as tools to simulate real-world
ing, and even creativity.                                                                  scenarios. They caution, however, that these models, despite their
                                                                                           advanced capabilities, can sometimes lead to confusion or mis4.1      Fairness and Inclusiveness                                                        lead students due to their limitations in accurately representing
Limited by LLM training data, where representations of specific                            physical realism and complex spatial-temporal contexts. To imgroups of individuals and social stereotypes might be dominant,                            prove the reliability of LLMs, Tan et al. [167] have developed a
bias could develop [212]. Li et al. [103] summarized that for the                          metacognitive strategy that enables LLMs to identify and correct
education domain, critical LLM fairness discussions are based on                           errors autonomously. This method aims to detect inaccuracies with
demographic bias and counterfactual concerns. Fenu et al. [49] has                         minimal human intervention and signals when adjustments are
introduced some bias LLMs that fail to generate as much useful                             necessary. Additionally, the use of retrieval augmented generation
content for some groups of people not represented in the data. Also                        (RAG) has been identified by Gao et al. and Zhao et al. as an ef1While there exist various educational applications, including those that assist with
                                                                                           fective way to address the issues of hallucinations and response
confusion helper, material creation, knowledge tracking, and content personalizing, we     inconsistencies, improving the reliability and accuracy of LLMs in
did not discuss them in this section due to the absence of publicly accessible datasets.   content generation [54, 206].

<!-- page 7 -->

Large Language Models for Education: A Survey and Outlook

4.3     Transparency and Accountability
LLM, by design, runs as a black-box mechanism, so it comes with
transparency and accountability concerns. Milano et al. [125] and
BaHammam et al. [9] raise several challenges about LLMs to higher
education, including plagiarism, inaccurate reporting, cheating in
exams, as well as several other operational, financial, pedagogical
issues. As a further thought of students using generative AI in
homework or exams, Macneil et al. [117] discuss the respective
                                                                                                    Large Language
impact to the traditional assessment methods, and think we educa-                                    Models (LLMs)
tors should come up with new assessment framework to take into
account the usage of Chat-GPT-like tools. Zhou et al. [210] brought
up academic integrity ethical concerns that specifically confused
teachers and students and calls for rethinking of policy-making. As
specific measures, Gao et al. [52] introduce a novel concept called
mixcase, representing a hybrid text form involving both machinegenerated and human-generated and developed detectors that can
distinguish human and machine texts. To tackle LLM ethical concerns in intellectual property violation, Huang et al. [68] propose
incorporating citation while training LLMs, which could help enhance content transparency and verifiability. Finlayson, et al. [50]           Figure 3: Future directions for LLMs in education.
developed a systematic framework to efficiently discover the LLM’s
hidden size, obtaining full-vocabulary outputs, detecting and dis-       to delete their interactions, emphasizing the importance of user
ambiguating different model updates, which could help users hold         control over personal data.
providers accountable by tracking model changes, thus enhancing
the accountability.                                                      4.5    Overly Dependency on LLMs
                                                                         Given the impressive performance of LLM generative ability, there
                                                                         is great concern that students blindly rely on LLMs for most of
4.4     Privacy and Security                                             their work, leaving their ability to think independently disappearPrivacy and security protection have become increasingly impor-          ing. Milano et al. [125] discuss the problem of overreliance caused
tant topics with the rise of LLMs, especially in the education sector    by Chat-GPT-like applications that students may use to compose
where they deserve heightened scrutiny. Latham et al. [91] con-          essays and academic publications without improving their writing
ducted a case study to explore the general public’s perceptions of AI    skills, which is essential to cultivate critical thinking. The concern
in education, revealing that while research has largely focused on       might have even more impact on foreign-language students or
the effectiveness of AI, critical areas such as learner awareness and    students who are educationally disadvantaged while placing less
acceptance of tracking and profiling algorithms remain underex-          emphasis on learning how to craft well-written texts. Krupp et al.
plored. This underscores the need for more research into the ethical     [87] discuss the challenges of overreliance on the implications of
and legal aspects of AI in education. Das et al. [38] conducted an       LLMs in education and propose some moderated approaches to
extensive review on the challenges of protecting personally identifi-    mitigate such effects. Similarly, Zuber et al. [213] discuss the risk
able information in the context of LLM use, highlighting widespread      that overreliance can bring to democracy and suggest cultivating
security and privacy concerns. Shoaib et al. [157] addressed the         thinking skills in children, fostering coherent thought formulation,
threats to personal privacy posed by deepfake content, proposing         and distinguishing between machine-generated output and genuine.
solutions like the use of detection algorithms and the implementa-       They argue that LLMs should be used to augment but not substitute
tion of standard protocols to bolster protection. Ke et al. [80]raised   human thinking capacities. Adewumi et al. [5] also present scenarconcerns about data privacy and the ethical implications of employ-      ios that students tend to rely on LLMs for essay writing rather than
ing LLMs in psychological research, emphasizing the importance           writing their own, and demonstrates that using a probing-chain-ofof safeguarding participant privacy in research projects. This high-     thought tool could substantially stimulate critical thinking in the
lights the necessity for researchers to understand the limitations       accompany with LLMs.
of LLMs, adhere to ethical standards, and consider the potential
consequences of their use. Suraworachet et al. [163] provided a
                                                                         5     FUTURE DIRECTIONS
comparative analysis of student information disclosure using LLMs        Here, we discuss the future opportunities for LLMs in education
versus traditional methods. Their findings point to challenges in        and summarize the promising directions in Figure 3. For each direcvalid evaluation, respecting privacy, and the absence of meaningful      tion, we discuss the potential application of advanced LLM-based
interactions in using LLMs to assess student performance. In terms       techniques and conclude their impacts on the future of education.
of mitigation strategies, Hicke et al. [66] suggested frameworks that
combine Retrieval-Augmented Generation (RAG) and fine-tuning             5.1    Pedagogical Interest Aligned LLMs
techniques for enhanced privacy protection. Meanwhile, Masikisiki        Although advanced LLMs like GPT-4 have demonstrated promiset al. [121] highlighted the significance of offering users the option   ing performance while being applied to experimental applications

<!-- page 8 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                             Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

in education, applying LLMs directly in real-world instruction is        educational standards, researches in this direction would help learnstill challenging, as delivering high-quality education is a compli-     ers around the world to benefit from LLMs in their native languages
cated task that involves multi-discipline knowledge and adminis-         and significantly improve equity and inclusion in global education.
tration constraints [126]. To solve these issues, future researchers
in this direction could leverage advanced generation techniques
like Retrieval-Augmented Generation (RAG) [55] to inform LLMs
                                                                         5.4    Edge Computing and Efficiency
                                                                         Integrating LLMs with edge computing presents a promising avenue
with the necessary prior information and guide LLMs to generate
                                                                         to enhance the efficiency and accessibility of educational technolothe pedagogical interest-aligned results. Apart from that, collecting
                                                                         gies. By processing data closer to the end user, edge computing
large-size pedagogical instruction datasets from real-world instruc-
                                                                         can reduce latency, increase content delivery speed, and enable
tion scenarios and fine-tuning existing LLMs to align with human
                                                                         offline access to educational resources. Future efforts could explore
instructors’ behavior will also be an interesting direction to explore
                                                                         optimizing LLMs for edge deployment, focusing on lightweight
for future research. With learning from the preference of human
                                                                         models that maintain high performance while minimizing compuinstructors, LLMs could encoder the pedagogical restriction and
                                                                         tational resources, which would be particularly beneficial in areas
knowledge patterns within LLMs’ parameter space, and generate
                                                                         with limited internet connectivity, ensuring equitable access to edpedagogical interest-aligned results without too much intervention
                                                                         ucational tools. Additionally, processing data locally reduces the
from the external information.
                                                                         need to transmit sensitive information over the Internet, enhancing
                                                                         privacy and security. Edge computing could be a potential frame5.2    LLM-Multi-Agent Education Systems                                 work to utilize LLMs while adhering to stringent data protection
The generous usage of LLMs in language comprehensive, reason-            standards.
ing, planning, and programming inspires works like AutoGen [181]
in developing a collaboration framework that involves multiple           5.5    Efficient Training of Specialized Models
LLMs to solve complicated tasks through conversation-format pro-         The development of specialized LLMs tailored to specific educacedures. Similarly, problems in education commonly involve multi-        tional domains or subjects represents a significant opportunity for
step processing logic, which will be a good fit for using the multi-     future research. This direction involves creating models that not
agent-based LLMs system. The recent work by Yang et al. [195]            only grasp general language understanding, but also possess deep
has demonstrated the great potential of the multi-agent framework        knowledge in fields such as mathematics, science, or literature. The
for grading tasks. In this work, a human-like grading procedure          point is that specialized LLMs could achieve a deep understanding
is achieved by leveraging multiple LLM-based grader agents and           of specific subjects, offering insights and support that are highly relcritic agents, and the discrepancy errors made by individual judges      evant and accurate but also more cost-effective. The challenge lies
are corrected through the group discussion procedure. For future         in the efficient training of these models, which requires innovations
research in this direction, more types of LLM-based agents can be        in data collection, model architecture, and training methodologies.
included and their functions may spread from specific command            Specialized models could offer more accurate and contextually releexecutors to high-level plan makers. More importantly, human in-         vant help, improving the educational experience for both students
structors, who are viewed as the special agents in the system, can       and educators.
also get involved with LLMs’ interaction directly and provide any
necessary interventions to the system flexibly.                          5.6    Ethical and Privacy Considerations
                                                                         Ethical and privacy considerations take center stage as LLMs be5.3    Multimodal and Multilingual Supports                              come increasingly integrated into educational settings. Future reThe high similarity between different human languages naturally          search must address the responsible use of LLMs, including issues
enables LLMs to effectively support multilingual tasks. In addition      related to data security, student privacy, and bias mitigation. The
to that, the recent findings of the alignment between multimodal         development of frameworks and guidelines for ethical LLM deployand language tokens [182] further extend LLMs beyond textual anal-       ment in education is crucial. This includes ensuring transparency in
ysis, venturing into multimodal learning analytics. By accepting         model training processes, safeguarding sensitive information, and
diverse inputs, LLMs can take advantage of the mutual information        creating inclusive models that reflect the diversity of the student
between different data resources and provide advanced support to         population. Addressing these considerations is essential to build
challenging tasks in education. For future works in multimodal di-       trust and ensure the responsible use of LLMs in education.
rection, more attention could be placed on developing LLMs capable
of interpreting and integrating these varied data sources, offering      6     CONCLUSION
more nuanced insights into student engagement, comprehension,            The rapid development of LLMs has revolutionized education. In
and learning styles. Such advances could pave the way for highly         this survey, we provide a comprehensive review of LLMs specifipersonalized and adaptive learning experiences that are tailored         cally applied for various educational scenarios from a multifaceted
to the unique needs of each student. On the other hand, multilin-        taxonomy, including student and teacher assistance, adaptive learngual LLMs provide convenient access to quality global education          ing, and miscellaneous tools. In addition, we also summarize the
resources for every individual with his/her proficient language.         related datasets and benchmarks, as well as current challenges and
With developing robust models that not only translate, but also          future directions. We hope that our survey can facilitate and inspire
understand cultural nuances, colloquial expressions, and regional        more innovative work within LLMs for education.

<!-- page 9 -->

Large Language Models for Education: A Survey and Outlook

REFERENCES                                                                                [25] Garima Chhikara, Anurag Sharma, Kripabandhu Ghosh, and Abhijnan
  [1] 2024. QuestionWell. https://www.questionwell.org/                                        Chakraborty. 2024. Few-Shot Fairness: Unveiling LLM’s Potential for Fairness-
  [2] Ghodai Abdelrahman, Qing Wang, and Bernardo Nunes. 2023. Knowledge                       Aware Classification. arXiv:2402.18502 [cs.CL]
      tracing: A survey. Comput. Surveys 55, 11 (2023), 1–37.                             [26] Thomas KF Chiu, Qi Xia, Xinyan Zhou, Ching Sing Chai, and Miaoting Cheng.
  [3] Hasan Abu-Rasheed, Christian Weber, and Madjid Fathi. 2024. Knowledge                    2023. Systematic literature review on opportunities, challenges, and future
      Graphs as Context Sources for LLM-Based Explanations of Learning Recom-                  research recommendations of artificial intelligence in education. Computers
      mendations. arXiv preprint arXiv:2403.03008 (2024).                                      and Education: Artificial Intelligence 4 (2023), 100118.
  [4] Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Flo-          [27] Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal,
      rencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shya-                Carissa Schoenick, and Oyvind Tafjord. 2018. Think you have solved question
      mal Anadkat, et al. 2023. Gpt-4 technical report. arXiv preprint arXiv:2303.08774        answering? try arc, the ai2 reasoning challenge. arXiv preprint arXiv:1803.05457
      (2023).                                                                                  (2018).
  [5] Tosin Adewumi, Lama Alkhaled, Claudia Buck, Sergio Hernandez, Saga Brilioth,        [28] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun,
      Mkpe Kekung, Yelvin Ragimov, and Elisa Barney. 2023. ProCoT: Stimulating                 Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano,
      Critical Thinking and Writing of Students through Engagement with Large                  et al. 2021. Training verifiers to solve math word problems. arXiv preprint
      Language Models (LLMs). arXiv:2312.09801 [cs.CL]                                         arXiv:2110.14168 (2021).
  [6] Formative AI. 2024. Formative AI. https://www.formative.com/                        [29] Rianne Conijn, Chris Snijders, Ad Kleingeld, and Uwe Matzat. 2016. Predicting
  [7] Quizizz AI. 2024. Quizizz AI. ttps://quizizz.com/home/quizizz-ai                         student performance from LMS data: A comparison of 17 blended courses using
  [8] Aida Amini, Saadia Gabriel, Peter Lin, Rik Koncel-Kedziorski, Yejin Choi, and            Moodle LMS. IEEE Transactions on Learning Technologies 10, 1 (2016), 17–29.
      Hannaneh Hajishirzi. 2019. Mathqa: Towards interpretable math word prob-            [30] Conker. 2024. Conker. https://www.conker.ai/
      lem solving with operation-based formalisms. arXiv preprint arXiv:1905.13319        [31] Grant Cooper, Amanda Berry, and James Baglin. 2020. Demographic predictors
      (2019).                                                                                  of students’ science participation over the age of 16: An Australian case study.
  [9] Ahmed S. BaHammam, Khaled Trabelsi, Seithikurippu R. Pandi-Perumal, and                  Research in Science Education 50, 1 (2020), 361–373.
      Hiatham Jahrami. 2023. Adapting to the Impact of AI in Scientific Writing:          [32] Education Copilot. 2024. Education Copilot. https://educationcopilot.com/
      Balancing Benefits and Drawbacks while Developing Policies and Regulations.         [33] Copy.ai. 2024. Copy.ai. https://www.copy.ai/
      arXiv:2306.06699 [q-bio.OT]                                                         [34] Teodor-Mihai Cotet, Stefan Ruseti, and Mihai Dascalu. 2020. Neural grammatical
 [10] David Baidoo-Anu and Leticia Owusu Ansah. 2023. Education in the era of                  error correction for romanian. In 2020 IEEE 32nd International Conference on
      generative artificial intelligence (AI): Understanding the potential benefits of         Tools with Artificial Intelligence (ICTAI). IEEE, 625–631.
      ChatGPT in promoting teaching and learning. Available at SSRN 4337484 (2023).       [35] Jiaxi Cui, Zongjian Li, Yang Yan, Bohua Chen, and Li Yuan. 2023. Chatlaw:
 [11] Rishabh Balse, Viraj Kumar, Prajish Prasad, and Jayakrishnan Madathil Warriem.           Open-source legal large language model with integrated external knowledge
      2023. Evaluating the Quality of LLM-Generated Explanations for Logical Errors            bases. arXiv preprint arXiv:2306.16092 (2023).
      in CS1 Student Programs. In Proceedings of the 16th Annual ACM India Compute        [36] Xiliang Cui and Bao-lin Zhang. 2011. The principles for building the “interna-
      Conference. 49–54.                                                                       tional corpus of learner chinese”. Applied Linguistics 2 (2011), 100–108.
 [12] Saba Batool, Junaid Rashid, Muhammad Wasif Nisar, Jungeun Kim, Hyuk-Yoon            [37] Curipod. 2024. Curipod. http://www.curipod.com/ai
      Kwon, and Amir Hussain. 2023. Educational data mining to predict students’          [38] Badhan Chandra Das, M. Hadi Amini, and Yanzhao Wu. 2024. Security and Pri-
      academic performance: A survey study. Education and Information Technologies             vacy Challenges of Large Language Models: A Survey. arXiv:2402.00888 [cs.CL]
      28, 1 (2023), 905–971.                                                              [39] Sam Davidson, Aaron Yamada, Paloma Fernandez Mira, Agustina Carando,
 [13] Semere Kiros Bitew, Amir Hadifar, Lucas Sterckx, Johannes Deleu, Chris De-               Claudia H Sanchez Gutierrez, and Kenji Sagae. 2020. Developing NLP tools
      velder, and Thomas Demeester. 2022. Learning to reuse distractors to support             with a new corpus of learner Spanish. In Proceedings of the Twelfth Language
      multiple choice question generation in education. IEEE Transactions on Learning          Resources and Evaluation Conference. 7238–7243.
      Technologies (2022).                                                                [40] Paul Denny, James Prather, Brett A Becker, James Finnie-Ansley, Arto Hellas,
 [14] Daniel Blanchard, Joel Tetreault, Derrick Higgins, Aoife Cahill, and Martin              Juho Leinonen, Andrew Luxton-Reilly, Brent N Reeves, Eddie Antonio Santos,
      Chodorow. 2013. TOEFL11: A corpus of non-native English. ETS Research                    and Sami Sarsa. 2024. Computing education in the era of generative AI. Commun.
      Report Series 2013, 2 (2013), i–15.                                                      ACM 67, 2 (2024), 56–67.
 [15] Michael Bommarito II and Daniel Martin Katz. 2022. GPT takes the bar exam.          [41] David G Dewhurst, Hamish A MacLeod, and Tracey AM Norris. 2000. Indepen-
      arXiv preprint arXiv:2212.14402 (2022).                                                  dent student learning aided by computers: an acceptable alternative to lectures?
 [16] Julian Brooke, Adam Hammond, and Graeme Hirst. 2015. GutenTag: an NLP-                   Computers & Education 35, 3 (2000), 223–241.
      driven tool for digital humanities research in the Project Gutenberg corpus. In     [42] Diffit. 2024. Diffit. https://beta.diffit.me/
      Proceedings of the Fourth Workshop on Computational Linguistics for Literature.     [43] Tung Do Viet and Konstantin Markov. 2023. Using Large Language Models for
      42–47.                                                                                   Bug Localization and Fixing. In 2023 12th International Conference on Awareness
 [17] Christopher Bryant, Mariano Felice, Øistein E Andersen, and Ted Briscoe. 2019.           Science and Technology (iCAST). IEEE, 192–197.
      The BEA-2019 shared task on grammatical error correction. In Proceedings            [44] Jacob Doughty, Zipiao Wan, Anishka Bompelli, Jubahed Qayum, Taozhi Wang,
      of the fourteenth workshop on innovative use of NLP for building educational             Juran Zhang, Yujia Zheng, Aidan Doyle, Pragnya Sridhar, Arav Agarwal, et al.
      applications. 52–75.                                                                     2024. A comparative study of AI-generated (GPT-4) and human-crafted MCQs
 [18] Chahat Raj1 Anjishnu Mukherjee1 Aylin Caliskan and Antonios Anastasopou-                 in programming education. In Proceedings of the 26th Australasian Computing
      los1 Ziwei Zhu. [n. d.]. A Psychological View to Social Bias in LLMs: Evaluation         Education Conference. 114–123.
      and Mitigation. ([n. d.]).                                                          [45] Hanyue Du, Yike Zhao, Qingyuan Tian, Jiani Wang, Lei Wang, Yunshi Lan,
 [19] Guanliang Chen, Jie Yang, Claudia Hauff, and Geert-Jan Houben. 2018. Learn-              and Xuesong Lu. 2023. FlaCGEC: A Chinese Grammatical Error Correction
      ingQ: a large-scale dataset for educational question generation. In Proceedings          Dataset with Fine-grained Linguistic Annotation. In Proceedings of the 32nd
      of the international AAAI conference on web and social media, Vol. 12.                   ACM International Conference on Information and Knowledge Management. 5321–
 [20] Lijia Chen, Pingping Chen, and Zhijian Lin. 2020. Artificial intelligence in             5325.
      education: A review. IEEE Access 8 (2020), 75264–75278.                             [46] Eduaide.ai. 2024. Eduaide.ai. https://www.eduaide.ai/
 [21] Wenhu Chen, Xueguang Ma, Xinyi Wang, and William W Cohen. 2022. Pro-                [47] Wenqi Fan, Zihuai Zhao, Jiatong Li, Yunqing Liu, Xiaowei Mei, Yiqi Wang,
      gram of thoughts prompting: Disentangling computation from reasoning for                 Jiliang Tang, and Qing Li. 2023. Recommender systems in the era of large
      numerical reasoning tasks. arXiv preprint arXiv:2211.12588 (2022).                       language models (llms). arXiv preprint arXiv:2307.02046 (2023).
 [22] Wenhu Chen, Ming Yin, Max Ku, Pan Lu, Yixin Wan, Xueguang Ma, Jianyu                [48] Yaxin Fan, Feng Jiang, Peifeng Li, and Haizhou Li. 2023. Grammargpt: Ex-
      Xu, Xinyi Wang, and Tony Xia. 2023. Theoremqa: A theorem-driven question                 ploring open-source llms for native chinese grammatical error correction with
      answering dataset. In The 2023 Conference on Empirical Methods in Natural                supervised fine-tuning. In CCF International Conference on Natural Language
      Language Processing.                                                                     Processing and Chinese Computing. Springer, 69–80.
 [23] Zhikai Chen, Haitao Mao, Hang Li, Wei Jin, Hongzhi Wen, Xiaochi Wei,                [49] Gianni Fenu, Roberta Galici, and Mirko Marras. 2022. Experts’ view on chal-
      Shuaiqiang Wang, Dawei Yin, Wenqi Fan, Hui Liu, et al. 2023. Exploring the               lenges and needs for fairness in artificial intelligence for education. In Interna-
      potential of large language models (llms) in learning on graphs. arXiv preprint          tional Conference on Artificial Intelligence in Education. Springer, 243–255.
      arXiv:2307.03393 (2023).                                                            [50] Matthew Finlayson, Xiang Ren, and Swabha Swayamdipta. 2024. Logits of
 [24] Jeffrey Cheng, Marc Marone, Orion Weller, Dawn Lawrie, Daniel Khashabi, and              API-Protected LLMs Leak Proprietary Information. arXiv:2403.09539 [cs.CL]
      Benjamin Van Durme. 2024. Dated Data: Tracing Knowledge Cutoffs in Large            [51] Hiroaki Funayama, Yuya Asazuma, Yuichiroh Matsubayashi, Tomoya Mizumoto,
      Language Models. arXiv:2403.12958 [cs.CL]                                                and Kentaro Inui. 2023. Reducing the cost: Cross-prompt pre-finetuning for
                                                                                               short answer scoring. In International conference on artificial intelligence in
                                                                                               education. Springer, 78–89.

<!-- page 10 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                                              Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

[52] Chujie Gao, Dongping Chen, Qihui Zhang, Yue Huang, Yao Wan, and Lichao              [78] Enkelejda Kasneci, Kathrin Seßler, Stefan Küchemann, Maria Bannert, Daryna
     Sun. 2024. LLM-as-a-Coauthor: The Challenges of Detecting LLM-Human                      Dementieva, Frank Fischer, Urs Gasser, Georg Groh, Stephan Günnemann, Eyke
     Mixcase. arXiv:2401.05952 [cs.CL]                                                        Hüllermeier, et al. 2023. ChatGPT for good? On opportunities and challenges
[53] Luyu Gao, Aman Madaan, Shuyan Zhou, Uri Alon, Pengfei Liu, Yiming Yang,                  of large language models for education. Learning and individual differences 103
     Jamie Callan, and Graham Neubig. 2023. Pal: Program-aided language models.               (2023), 102274.
     In International Conference on Machine Learning. PMLR, 10764–10799.                 [79] Majeed Kazemitabaar, Xinying Hou, Austin Henley, Barbara Jane Ericson, David
[54] Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi,                    Weintrop, and Tovi Grossman. 2023. How novices use LLM-based code gen-
     Yi Dai, Jiawei Sun, Qianyu Guo, Meng Wang, and Haofen Wang. 2024.                        erators to solve CS1 coding tasks in a self-paced learning environment. In
     Retrieval-Augmented Generation for Large Language Models: A Survey.                      Proceedings of the 23rd Koli Calling International Conference on Computing Edu-
     arXiv:2312.10997 [cs.CL]                                                                 cation Research. 1–12.
[55] Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi, Yi Dai,       [80] Luoma Ke, Song Tong, Peng Cheng, and Kaiping Peng. 2024. Exploring the
     Jiawei Sun, and Haofen Wang. 2023. Retrieval-augmented generation for large              Frontiers of LLMs in Psychological Applications: A Comprehensive Review.
     language models: A survey. arXiv preprint arXiv:2312.10997 (2023).                       arXiv:2401.01519 [cs.LG]
[56] Parlay Genie. 2024. Parlay Genie. https://parlayideas.com/                          [81] Aniruddha Kembhavi, Mike Salvato, Eric Kolve, Minjoon Seo, Hannaneh Ha-
[57] Huanli Gong, Liangming Pan, and Hengchang Hu. 2022. Khanq: A dataset for                 jishirzi, and Ali Farhadi. 2016. A diagram is worth a dozen images. In Computer
     generating deep questions in education. In Proceedings of the 29th International         Vision–ECCV 2016: 14th European Conference, Amsterdam, The Netherlands, Oc-
     Conference on Computational Linguistics. 5925–5938.                                      tober 11–14, 2016, Proceedings, Part IV 14. Springer, 235–251.
[58] Google. 2024. Google Bard. https://bard.google.com                                  [82] Khanmigo. 2024. Khanmigo. https://blog.khanacademy.org/teacher-khanmigo/
[59] gotFeedback. 2024. gotFeedback. https://www.gotlearning.com/gotfeedback/            [83] Daesik Kim, Seonhoon Kim, and Nojun Kwak. 2018. Textbook question an-
[60] Grammarly. 2024. Grammarly. https://app.grammarly.com/                                   swering with multi-modal context graph understanding and self-supervised
[61] Roman Grundkiewicz and Marcin Junczys-Dowmunt. 2014. The wiked error                     open-set comprehension. arXiv preprint arXiv:1811.00232 (2018).
     corpus: A corpus of corrective wikipedia edits and its application to grammatical   [84] Kenneth R Koedinger, Sidney D’Mello, Elizabeth A McLaughlin, Zachary A
     error correction. In Advances in Natural Language Processing: 9th International          Pardos, and Carolyn P Rosé. 2015. Data mining and education. Wiley Interdisci-
     Conference on NLP, PolTAL 2014, Warsaw, Poland, September 17-19, 2014. Pro-              plinary Reviews: Cognitive Science 6, 4 (2015), 333–353.
     ceedings 9. Springer, 478–490.                                                      [85] Claudia M König, Christin Karrenbauer, and Michael H Breitner. 2023. Critical
[62] Qi Guo, Junming Cao, Xiaofei Xie, Shangqing Liu, Xiaohong Li, Bihuan Chen,               success factors and challenges for individual digital study assistants in higher
     and Xin Peng. 2024. Exploring the potential of chatgpt in automated code re-             education: A mixed methods analysis. Education and Information Technologies
     finement: An empirical study. In Proceedings of the 46th IEEE/ACM International          28, 4 (2023), 4475–4503.
     Conference on Software Engineering. 1–13.                                           [86] Osama Koraishi. 2023. Teaching English in the age of AI: Embracing ChatGPT
[63] Amir Hadifar, Semere Kiros Bitew, Johannes Deleu, Chris Develder, and Thomas             to optimize EFL materials and assessment. Language Education and Technology
     Demeester. 2023. Eduqg: A multi-format multiple-choice dataset for the educa-            3, 1 (2023).
     tional domain. IEEE Access 11 (2023), 20885–20896.                                  [87] Lars Krupp, Steffen Steinert, Maximilian Kiefer-Emmanouilidis, Karina E. Avila,
[64] Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn               Paul Lukowicz, Jochen Kuhn, Stefan Küchemann, and Jakob Karolus. 2023.
     Song, and Jacob Steinhardt. 2020. Measuring massive multitask language un-               Challenges and Opportunities of Moderating Usage of Large Language Models
     derstanding. arXiv preprint arXiv:2009.03300 (2020).                                     in Education. arXiv:2312.14969 [cs.HC]
[65] Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart,            [88] Danijel Kučak, Vedran Juričić, and Goran Ðambić. 2018. MACHINE LEARNING
     Eric Tang, Dawn Song, and Jacob Steinhardt. 2021. Measuring mathematical                 IN EDUCATION-A SURVEY OF CURRENT RESEARCH TRENDS. Annals of
     problem solving with the math dataset. arXiv preprint arXiv:2103.03874 (2021).           DAAAM & Proceedings 29 (2018).
[66] Yann Hicke, Anmol Agarwal, Qianou Ma, and Paul Denny. 2023. AI-TA: Towards          [89] Bor-Chen Kuo, Frederic TY Chang, and Zong-En Bai. 2023. Leveraging LLMs for
     an Intelligent Question-Answer Teaching Assistant using Open-Source LLMs.                Adaptive Testing and Learning in Taiwan Adaptive Learning Platform (TALP).
     arXiv:2311.02775 [cs.LG]                                                                 (2023).
[67] Danqing Huang, Shuming Shi, Chin-Yew Lin, Jian Yin, and Wei-Ying Ma. 2016.          [90] Guokun Lai, Qizhe Xie, Hanxiao Liu, Yiming Yang, and Eduard Hovy. 2017.
     How well do computers solve math word problems? large-scale dataset construc-            Race: Large-scale reading comprehension dataset from examinations. arXiv
     tion and evaluation. In Proceedings of the 54th Annual Meeting of the Association        preprint arXiv:1704.04683 (2017).
     for Computational Linguistics (Volume 1: Long Papers). 887–896.                     [91] A. Latham and S. Goltz. 2019. A Survey of the General Public’s Views on the
[68] Jie Huang and Kevin Chen-Chuan Chang. 2023. Citation: A Key to Building                  Ethics of Using AI in Education. In Artificial Intelligence in Education (Lecture
     Responsible and Accountable Large Language Models. arXiv:2307.02185 [cs.CL]              Notes in Computer Science, Vol. 11625), S. Isotani, E. Millán, A. Ogan, P. Hastings,
[69] Yuzhen Huang, Yuzhuo Bai, Zhihao Zhu, Junlei Zhang, Jinghan Zhang, Tangjun               B. McLaren, and R. Luckin (Eds.). Springer, Cham. https://doi.org/10.1007/978-
     Su, Junteng Liu, Chuancheng Lv, Yikai Zhang, Yao Fu, et al. 2024. C-eval: A              3-030-23204-7_17
     multi-level multi-discipline chinese evaluation suite for foundation models.        [92] Ehsan Latif, Gengchen Mai, Matthew Nyaaba, Xuansheng Wu, Ninghao Liu,
     Advances in Neural Information Processing Systems 36 (2024).                             Guoyu Lu, Sheng Li, Tianming Liu, and Xiaoming Zhai. 2023. Artificial general
[70] Jaeho Jeon and Seongyong Lee. 2023. Large language models in education: A fo-            intelligence (AGI) for education. arXiv preprint arXiv:2304.12479 (2023).
     cus on the complementary relationship between human teachers and ChatGPT.           [93] Claire Le Goues, Neal Holtschulte, Edward K Smith, Yuriy Brun, Premkumar
     Education and Information Technologies (2023), 1–20.                                     Devanbu, Stephanie Forrest, and Westley Weimer. 2015. The ManyBugs and
[71] Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii,           IntroClass benchmarks for automated repair of C programs. IEEE Transactions
     Ye Jin Bang, Andrea Madotto, and Pascale Fung. 2023. Survey of hallucination             on Software Engineering 41, 12 (2015), 1236–1256.
     in natural language generation. Comput. Surveys 55, 12 (2023), 1–38.                [94] Unggi Lee, Haewon Jung, Younghoon Jeon, Younghoon Sohn, Wonhee Hwang,
[72] Di Jin, Eileen Pan, Nassim Oufattole, Wei-Hung Weng, Hanyi Fang, and Peter               Jewoong Moon, and Hyeoncheol Kim. 2023. Few-shot is enough: exploring
     Szolovits. 2021. What disease does this patient have? a large-scale open domain          ChatGPT prompt engineering method for automatic question generation in
     question answering dataset from medical exams. Applied Sciences 11, 14 (2021),           english education. Education and Information Technologies (2023), 1–33.
     6421.                                                                               [95] Unggi Lee, Sungjun Yoon, Joon Seo Yun, Kyoungsoo Park, YoungHoon Jung,
[73] Ming Jin, Yifan Zhang, Wei Chen, Kexin Zhang, Yuxuan Liang, Bin Yang, Jin-               Damji Stratton, and Hyeoncheol Kim. 2023. Difficulty-Focused Contrastive
     dong Wang, Shirui Pan, and Qingsong Wen. 2024. Position Paper: What Can                  Learning for Knowledge Tracing with a Large Language Model-Based Difficulty
     Large Language Models Tell Us about Time Series Analysis. arXiv preprint                 Prediction. arXiv preprint arXiv:2312.11890 (2023).
     arXiv:2402.02713 (2024).                                                            [96] Daniel Leiker, Sara Finnigan, Ashley Ricker Gyllen, and Mutlu Cukurova. 2023.
[74] Breanna Jury, Angela Lorusso, Juho Leinonen, Paul Denny, and Andrew Luxton-              Prototyping the use of Large Language Models (LLMs) for adult learning content
     Reilly. 2024. Evaluating LLM-generated Worked Examples in an Introductory                creation at scale. arXiv preprint arXiv:2306.01815 (2023).
     Programming Course. In Proceedings of the 26th Australasian Computing Educa-        [97] Hai Li, Chenglu Li, Wanli Xing, Sami Baral, and Neil Heffernan. 2024. Automated
     tion Conference. 77–86.                                                                  Feedback for Student Math Responses Based on Multi-Modality and Fine-Tuning.
[75] René Just, Darioush Jalali, and Michael D Ernst. 2014. Defects4J: A database             In Proceedings of the 14th Learning Analytics and Knowledge Conference. 763–
     of existing faults to enable controlled testing studies for Java programs. In            770.
     Proceedings of the 2014 international symposium on software testing and analysis.   [98] Hang Li, Tianlong Xu, Chaoli Zhang, Eason Chen, Jing Liang, Xing Fan,
     437–440.                                                                                 Haoyang Li, Jiliang Tang, and Qingsong Wen. 2024. Bringing Generative AI to
[76] Md Rayhan Kabir and Fuhua Lin. 2023. An LLM-Powered Adaptive Practicing                  Adaptive Learning in Education. arXiv preprint arXiv:2402.14601 (2024).
     System. In AIED 2023 workshop on Empowering Education with LLMs-the Next-           [99] Haonan Li, Yixuan Zhang, Fajri Koto, Yifei Yang, Hai Zhao, Yeyun Gong, Nan
     Gen Interface and Content Generation, AIED.                                              Duan, and Timothy Baldwin. 2023. Cmmlu: Measuring massive multitask
[77] Firuz Kamalov and Ikhlaas Gurrib. 2023. A new era of artificial intelligence in          language understanding in chinese. arXiv preprint arXiv:2306.09212 (2023).
     education: A multifaceted revolution. arXiv preprint arXiv:2305.18303 (2023).

<!-- page 11 -->

Large Language Models for Education: A Survey and Outlook

[100] Jingling Li, Zeyu Tang, Xiaoyu Liu, Peter Spirtes, Kun Zhang, Liu Leqi, and Yang     [123] Microsoft. 2024. Bing Chat.          https://learn.microsoft.com/en-us/training/
      Liu. 2024. Steering LLMs Towards Unbiased Responses: A Causality-Guided                    modules/enhance-teaching-learning-bing-chat/
      Debiasing Framework. arXiv:2403.08743 [cs.CL]                                        [124] Microsoft. 2024. What is responsible AI? Accessed: 2024-02-08.
[101] Qingyao Li, Lingyue Fu, Weiming Zhang, Xianyu Chen, Jingwei Yu, Wei Xia,             [125] S. Milano, J.A. McGrane, and S. Leonelli. 2023. Large language models challenge
      Weinan Zhang, Ruiming Tang, and Yong Yu. 2023. Adapting Large Language                     the future of higher education. Nature Machine Intelligence 5 (2023), 333–334.
      Models for Education: Foundational Capabilities, Potentials, and Challenges.               https://doi.org/10.1038/s42256-023-00644-2
      arXiv preprint arXiv:2401.08664 (2023).                                              [126] Silvia Milano, Joshua A McGrane, and Sabina Leonelli. 2023. Large language
[102] Tianlin Li, Xiaoyu Zhang, Chao Du, Tianyu Pang, Qian Liu, Qing Guo, Chao                   models challenge the future of higher education. Nature Machine Intelligence 5,
      Shen, and Yang Liu. 2024. Your Large Language Model is Secretly a Fairness                 4 (2023), 333–334.
      Proponent and You Should Prompt it Like One. arXiv:2402.12150 [cs.CL]                [127] Reza Hadi Mogavi, Chao Deng, Justin Juho Kim, Pengyuan Zhou, Young D
[103] Yingji Li, Mengnan Du, Rui Song, Xin Wang, and Ying Wang. 2024. A Survey                   Kwon, Ahmed Hosny Saleh Metwally, Ahmed Tlili, Simone Bassanelli, Antonio
      on Fairness in Large Language Models. arXiv:2308.10149 [cs.CL]                             Bucchiarone, Sujit Gujar, et al. 2023. Exploring user perspectives on chatgpt:
[104] Yunqi Li and Yongfeng Zhang. 2023.                      Fairness of ChatGPT.               Applications, perceptions, and implications for ai-integrated education. arXiv
      arXiv:2305.18569 [cs.LG]                                                                   preprint arXiv:2305.13114 (2023).
[105] Zhiyu Li, Shuai Lu, Daya Guo, Nan Duan, Shailesh Jannu, Grant Jenks, Deep            [128] Mary E Morningstar, Jennifer A Kurth, and Paul E Johnson. 2017. Examining na-
      Majumder, Jared Green, Alexey Svyatkovskiy, Shengyu Fu, et al. 2022. Automat-              tional trends in educational placements for students with significant disabilities.
      ing code review activities by large-scale pre-training. In Proceedings of the 30th         Remedial and Special Education 38, 1 (2017), 3–12.
      ACM Joint European Software Engineering Conference and Symposium on the              [129] Jakub Náplava, Milan Straka, Jana Straková, and Alexandr Rosen. 2022. Czech
      Foundations of Software Engineering. 1035–1047.                                            grammar error correction with a large and diverse corpus. Transactions of the
[106] Chen Liang, Xiao Yang, Neisarg Dave, Drew Wham, Bart Pursel, and C Lee                     Association for Computational Linguistics 10 (2022), 452–467.
      Giles. 2018. Distractor generation for multiple choice questions using learning      [130] Maxim Naumov, Dheevatsa Mudigere, Hao-Jun Michael Shi, Jianyu Huang,
      to rank. In Proceedings of the thirteenth workshop on innovative use of NLP for            Narayanan Sundaraman, Jongsoo Park, Xiaodong Wang, Udit Gupta, Carole-
      building educational applications. 284–290.                                                Jean Wu, Alisson G Azzolini, et al. 2019. Deep learning recommendation
[107] Valentin Liévin, Christoffer Egeberg Hother, Andreas Geert Motzfeldt, and Ole              model for personalization and recommendation systems. arXiv preprint
      Winther. 2023. Can large language models reason about medical questions?                   arXiv:1906.00091 (2019).
      Patterns (2023).                                                                     [131] Hwee Tou Ng, Siew Mei Wu, Ted Briscoe, Christian Hadiwinoto, Ray-
[108] Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. 2017.                    mond Hendy Susanto, and Christopher Bryant. 2014. The CoNLL-2014 shared
      QuixBugs: A multi-lingual program repair benchmark set based on the Quixey                 task on grammatical error correction. In Proceedings of the eighteenth conference
      Challenge. In Proceedings Companion of the 2017 ACM SIGPLAN international                  on computational natural language learning: shared task. 1–14.
      conference on systems, programming, languages, and applications: software for        [132] Lin Ni, Sijie Wang, Zeyu Zhang, Xiaoxuan Li, Xianda Zheng, Paul Denny, and
      humanity. 55–56.                                                                           Jiamou Liu. 2023. Enhancing student performance prediction on learnersourced
[109] Yuanguo Lin, Hong Chen, Wei Xia, Fan Lin, Pengcheng Wu, Zongyue Wang,                      questions with sgnn-llm synergy. arXiv preprint arXiv:2309.13500 (2023).
      and Yong Li. 2023. A comprehensive survey on deep learning techniques in             [133] Nolej. 2024. Nolej. https://nolej.io/
      educational data mining. arXiv preprint arXiv:2309.04761 (2023).                     [134] Abiodun Finbarrs Oketunji, Muhammad Anas, and Deepthi Saina. 2023. Large
[110] Min Liu, Emily McKelroy, Stephanie B Corliss, and Jamison Carrigan. 2017. In-              Language Model (LLM) Bias Index–LLMBI. arXiv preprint arXiv:2312.14769
      vestigating the effect of an adaptive learning intervention on students’ learning.         (2023).
      Educational technology research and development 65 (2017), 1605–1625.                [135] OpenAI. 2024. OpenAI Chat. https://chat.openai.com
[111] Tiaoqiao Liu, Wenbiao Ding, Zhiwei Wang, Jiliang Tang, Gale Yan Huang,               [136] R OpenAI. 2023. Gpt-4 technical report. arxiv 2303.08774. View in Article 2, 5
      and Zitao Liu. 2019. Automatic short answer grading via multiway attention                 (2023).
      networks. In Artificial Intelligence in Education: 20th International Conference,    [137] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela
      AIED 2019, Chicago, IL, USA, June 25-29, 2019, Proceedings, Part II 20. Springer,          Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al.
      169–173.                                                                                   2022. Training language models to follow instructions with human feedback.
[112] Yixin Liu, Kai Zhang, Yuan Li, Zhiling Yan, Chujie Gao, Ruoxi Chen, Zhengqing              Advances in neural information processing systems 35 (2022), 27730–27744.
      Yuan, Yue Huang, Hanchi Sun, Jianfeng Gao, Lifang He, and Lichao Sun. 2024.          [138] Ankit Pal, Logesh Kumar Umapathi, and Malaikannan Sankarasubbu. 2022.
      Sora: A Review on Background, Technology, Limitations, and Opportunities of                Medmcqa: A large-scale multi-subject multi-choice dataset for medical domain
      Large Vision Models. arXiv:2402.17177 [cs.CV]                                              question answering. In Conference on health, inference, and learning. PMLR,
[113] Zi-Yu Liu, Zaffar Ahmed Shaikh, and Farida Gazizova. 2020. Using the Con-                  248–260.
      cept of Game-Based Learning in Education. International Journal of Emerging          [139] Zachary A Pardos and Shreya Bhandari. 2023. Learning gain differences be-
      Technologies in Learning (2020).                                                           tween ChatGPT and human tutor generated algebra hints. arXiv preprint
[114] Pan Lu, Ran Gong, Shibiao Jiang, Liang Qiu, Siyuan Huang, Xiaodan Liang,                   arXiv:2302.06871 (2023).
      and Song-Chun Zhu. 2021. Inter-GPS: Interpretable geometry problem solving           [140] Chat PDF. 2024. Chat PDF. https://www.chatpdf.com/
      with formal language and symbolic reasoning. arXiv preprint arXiv:2105.04165         [141] Perplexity AI. 2024. Perplexity AI. https://perplexity.ai
      (2021).                                                                              [142] Pi.ai. 2024. Pi. http://www.Pi.ai
[115] Pan Lu, Liang Qiu, Kai-Wei Chang, Ying Nian Wu, Song-Chun Zhu, Tanmay                [143] Gustavo Pinto, Isadora Cardoso-Pereira, Danilo Monteiro, Danilo Lucena, Al-
      Rajpurohit, Peter Clark, and Ashwin Kalyan. 2022. Dynamic prompt learning                  berto Souza, and Kiev Gama. 2023. Large language models for education:
      via policy gradient for semi-structured mathematical reasoning. arXiv preprint             Grading open-ended questions using chatgpt. In Proceedings of the XXXVII
      arXiv:2209.14610 (2022).                                                                   Brazilian Symposium on Software Engineering. 293–302.
[116] Pan Lu, Liang Qiu, Jiaqi Chen, Tony Xia, Yizhou Zhao, Wei Zhang, Zhou Yu,            [144] Ethan Prihar, Morgan Lee, Mia Hopman, Adam Tauman Kalai, Sofia Vempala,
      Xiaodan Liang, and Song-Chun Zhu. 2021. Iconqa: A new benchmark for                        Allison Wang, Gabriel Wickline, Aly Murray, and Neil Heffernan. 2023. Com-
      abstract diagram understanding and visual language reasoning. arXiv preprint               paring different approaches to generating mathematics explanations using
      arXiv:2110.13214 (2021).                                                                   large language models. In International Conference on Artificial Intelligence in
[117] Stephen MacNeil, Scott Spurlock, and Ian Applebaum. 2024. Imagining Com-                   Education. Springer, 290–295.
      puting Education Assessment after Generative AI. arXiv:2401.04601 [cs.HC]            [145] Junaid Qadir. 2023. Engineering education in the era of ChatGPT: Promise
[118] Setareh Maghsudi, Andrew Lan, Jie Xu, and Mihaela van Der Schaar. 2021.                    and pitfalls of generative AI for education. In 2023 IEEE Global Engineering
      Personalized education in the artificial intelligence era: what to expect next.            Education Conference (EDUCON). IEEE, 1–9.
      IEEE Signal Processing Magazine 38, 3 (2021), 37–50.                                 [146] Md Mostafizer Rahman and Yutaka Watanobe. 2023. ChatGPT for education
[119] MagicSchool.ai. 2024. MagicSchool.ai. https://www.magicschool.ai/                          and research: Opportunities, threats, and strategies. Applied Sciences 13, 9 (2023),
[120] Kamil Malinka, Martin Peresíni, Anton Firc, Ondrej Hujnák, and Filip Janus.                5783.
      2023. On the educational impact of chatgpt: Is artificial intelligence ready to      [147] Adams Ray, Wu Margaret, et al. 2003. PISA Programme for international student
      obtain a university degree?. In Proceedings of the 2023 Conference on Innovation           assessment (PISA) PISA 2000 technical report: PISA 2000 technical report. oecd
      and Technology in Computer Science Education V. 1. 47–53.                                  Publishing.
[121] Baphumelele Masikisiki, Vukosi Marivate, and Yvette Hlope. 2023. Investigat-         [148] Cristobal Romero and Sebastian Ventura. 2007. Educational data mining: A
      ing the Efficacy of Large Language Models in Reflective Assessment Methods                 survey from 1995 to 2005. Expert systems with applications 33, 1 (2007), 135–146.
      through Chain of Thoughts Prompting. arXiv:2310.00272 [cs.CL]                        [149] Cristóbal Romero and Sebastián Ventura. 2010. Educational data mining: a
[122] Shen-Yun Miao, Chao-Chun Liang, and Keh-Yih Su. 2021. A diverse corpus for                 review of the state of the art. IEEE Transactions on Systems, Man, and Cybernetics,
      evaluating and developing English math word problem solvers. arXiv preprint                Part C (applications and reviews) 40, 6 (2010), 601–618.
      arXiv:2106.15772 (2021).

<!-- page 12 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                                               Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

[150] Cristobal Romero and Sebastian Ventura. 2013. Data mining in education. Wiley            arXiv:1609.07197 (2016).
      Interdisciplinary Reviews: Data mining and knowledge discovery 3, 1 (2013), 12–    [176] Xinyi Wang, Wanrong Zhu, Michael Saxon, Mark Steyvers, and William Yang
      27.                                                                                      Wang. 2023. Large language models are implicitly topic models: Explaining and
[151] Cristobal Romero and Sebastian Ventura. 2020. Educational data mining and                finding good demonstrations for in-context learning. In Workshop on Efficient
      learning analytics: An updated survey. Wiley interdisciplinary reviews: Data             Systems for Foundation Models@ ICML2023.
      mining and knowledge discovery 10, 3 (2020), e1355.                                [177] Yan Wang, Xiaojiang Liu, and Shuming Shi. 2017. Deep neural solver for math
[152] Donya Rooein, Amanda Cercas Curry, and Dirk Hovy. 2023. Know Your Audi-                  word problems. In Proceedings of the 2017 conference on empirical methods in
      ence: Do LLMs Adapt to Different Age and Education Levels? arXiv preprint                natural language processing. 845–854.
      arXiv:2312.02065 (2023).                                                           [178] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi,
[153] Sascha Rothe, Jonathan Mallinson, Eric Malmi, Sebastian Krause, and Aliaksei             Quoc V Le, Denny Zhou, et al. 2022. Chain-of-thought prompting elicits rea-
      Severyn. 2021. A simple recipe for multilingual grammatical error correction.            soning in large language models. Advances in neural information processing
      arXiv preprint arXiv:2106.03830 (2021).                                                  systems 35 (2022), 24824–24837.
[154] Alla Rozovskaya and Dan Roth. 2019. Grammar error correction in morpholog-         [179] Laura Weidinger, John Mellor, Maribeth Rauh, Conor Griffin, Jonathan Uesato,
      ically rich languages: The case of Russian. Transactions of the Association for          Po-Sen Huang, Myra Cheng, Mia Glaese, Borja Balle, Atoosa Kasirzadeh, Zac
      Computational Linguistics 7 (2019), 1–17.                                                Kenton, Sasha Brown, Will Hawkins, Tom Stepleton, Courtney Biles, Abeba
[155] José A Ruipérez-Valiente, Thomas Staubitz, Matt Jenner, Sherif Halawa, Ji-               Birhane, Julia Haas, Laura Rimell, Lisa Anne Hendricks, William Isaac, Sean
      ayin Zhang, Ignacio Despujol, Jorge Maldonado-Mahauad, German Montoro,                   Legassick, Geoffrey Irving, and Iason Gabriel. 2021. Ethical and social risks of
      Melanie Peffer, Tobias Rohloff, et al. 2022. Large scale analytics of global and         harm from Language Models. arXiv:2112.04359 [cs.CL]
      regional MOOC providers: Differences in learners’ demographics, preferences,       [180] Johannes Welbl, Nelson F Liu, and Matt Gardner. 2017. Crowdsourcing multiple
      and perceptions. Computers & Education 180 (2022), 104426.                               choice science questions. arXiv preprint arXiv:1707.06209 (2017).
[156] Jaromir Savelka, Arav Agarwal, Marshall An, Chris Bogart, and Majd Sakr. 2023.     [181] Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Shaokun Zhang, Erkang
      Thrilled by your progress! Large language models (GPT-4) no longer struggle to           Zhu, Beibin Li, Li Jiang, Xiaoyun Zhang, and Chi Wang. 2023. Autogen: Enabling
      pass assessments in higher education programming courses. In Proceedings of              next-gen llm applications via multi-agent conversation framework. arXiv
      the 2023 ACM Conference on International Computing Education Research-Volume             preprint arXiv:2308.08155 (2023).
      1. 78–92.                                                                          [182] Shengqiong Wu, Hao Fei, Leigang Qu, Wei Ji, and Tat-Seng Chua. 2023. Next-gpt:
[157] Mohamed R. Shoaib, Zefan Wang, Milad Taleby Ahvanooey, and Jun Zhao.                     Any-to-any multimodal llm. arXiv preprint arXiv:2309.05519 (2023).
      2023. Deepfakes, Misinformation, and Disinformation in the Era of Frontier AI,     [183] Shijie Wu, Ozan Irsoy, Steven Lu, Vadim Dabravolski, Mark Dredze, Sebas-
      Generative AI, and Large AI Models. arXiv:2311.17394 [cs.CR]                             tian Gehrmann, Prabhanjan Kambadur, David Rosenberg, and Gideon Mann.
[158] Kumar Shridhar, Jakub Macina, Mennatallah El-Assady, Tanmay Sinha, Manu                  2023. Bloomberggpt: A large language model for finance. arXiv preprint
      Kapur, and Mrinmaya Sachan. [n. d.]. Automatic Generation of Socratic Ques-              arXiv:2303.17564 (2023).
      tions for Learning to Solve Math Word Problems. ([n. d.]).                         [184] Yiran Wu, Feiran Jia, Shaokun Zhang, Qingyun Wu, Hangyu Li, Erkang Zhu,
[159] Shashank Sonkar and Richard G Baraniuk. 2023. Deduction under Perturbed                  Yue Wang, Yin Tat Lee, Richard Peng, and Chi Wang. 2023. An empirical study
      Evidence: Probing Student Simulation (Knowledge Tracing) Capabilities of                 on challenging math problem solving with gpt-4. arXiv preprint arXiv:2306.01337
      Large Language Models. (2023).                                                           (2023).
[160] Christian Stab and Iryna Gurevych. 2014. Annotating argument components            [185] Changrong Xiao, Wenxing Ma, Sean Xin Xu, Kunpeng Zhang, Yufang Wang,
      and relations in persuasive essays. In Proceedings of COLING 2014, the 25th              and Qi Fu. 2024. From Automation to Augmentation: Large Language Models
      international conference on computational linguistics: Technical papers. 1501–           Elevating Essay Scoring Landscape. arXiv preprint arXiv:2401.06431 (2024).
      1510.                                                                              [186] Changrong Xiao, Sean Xin Xu, Kunpeng Zhang, Yufang Wang, and Lei Xia. 2023.
[161] summarize.tech. 2024. summarize.tech. https://www.summarize.tech/                        Evaluating reading comprehension exercises generated by LLMs: A showcase
[162] Hao Sun. 2023. Offline prompt evaluation and optimization with inverse rein-             of ChatGPT in education applications. In Proceedings of the 18th Workshop on
      forcement learning. arXiv preprint arXiv:2309.06553 (2023).                              Innovative Use of NLP for Building Educational Applications (BEA 2023). 610–625.
[163] Wannapon Suraworachet, Jennifer Seon, and Mutlu Cukurova. 2024. Predicting         [187] Zhang Xiong, Haoxuan Li, Zhuang Liu, Zhuofan Chen, Hao Zhou, Wenge Rong,
      challenge moments from students’ discourse: A comparison of GPT-4 to two                 and Yuanxin Ouyang. 2024. A Review of Data Mining in Personalized Education:
      traditional natural language processing approaches. In Proceedings of the 14th           Current Trends and Future Prospects. arXiv preprint arXiv:2402.17236 (2024).
      Learning Analytics and Knowledge Conference (LAK ’24). ACM. https://doi.org/       [188] Liang Xu, Anqi Li, Lei Zhu, Hang Xue, Changtai Zhu, Kangkang Zhao, Hao-
      10.1145/3636555.3636905                                                                  nan He, Xuanwei Zhang, Qiyue Kang, and Zhenzhong Lan. 2023. Superclue:
[164] Teo Susnjak. 2022. ChatGPT: The end of online exam integrity? arXiv preprint             A comprehensive chinese large language model benchmark. arXiv preprint
      arXiv:2212.09292 (2022).                                                                 arXiv:2307.15020 (2023).
[165] Oleksiy Syvokon and Olena Nahorna. 2021. UA-GEC: Grammatical error                 [189] Lvxiaowei Xu, Jianwang Wu, Jiawei Peng, Jiayu Fu, and Ming Cai. 2022. FCGEC:
      correction and fluency corpus for the ukrainian language. arXiv preprint                 fine-grained corpus for Chinese grammatical error correction. arXiv preprint
      arXiv:2103.16997 (2021).                                                                 arXiv:2210.12364 (2022).
[166] Kehui Tan, Tianqi Pang, and Chenyou Fan. 2023. Towards applying powerful           [190] Ying Xu, Dakuo Wang, Mo Yu, Daniel Ritchie, Bingsheng Yao, Tongshuang Wu,
      large ai models in classroom teaching: Opportunities, challenges and prospects.          Zheng Zhang, Toby Jia-Jun Li, Nora Bradford, Branda Sun, et al. 2022. Fantastic
      arXiv preprint arXiv:2305.03433 (2023).                                                  Questions and Where to Find Them: FairytaleQA–An Authentic Dataset for
[167] Zhen Tan, Jie Peng, Tianlong Chen, and Huan Liu. 2024. Tuning-Free Ac-                   Narrative Comprehension. arXiv preprint arXiv:2203.13947 (2022).
      countable Intervention for LLM Deployment – A Metacognitive Approach.              [191] Gautam Yadav, Ying-Jui Tseng, and Xiaolin Ni. 2023. Contextualizing problems
      arXiv:2403.05636 [cs.AI]                                                                 to student interests at scale in intelligent tutoring system using large language
[168] Arun James Thirunavukarasu, Darren Shu Jeng Ting, Kabilan Elangovan, Laura               models. arXiv preprint arXiv:2306.00190 (2023).
      Gutierrez, Ting Fang Tan, and Daniel Shu Wei Ting. 2023. Large language            [192] Lixiang Yan, Lele Sha, Linxuan Zhao, Yuheng Li, Roberto Martinez-Maldonado,
      models in medicine. Nature medicine 29, 8 (2023), 1930–1940.                             Guanliang Chen, Xinyu Li, Yueqiao Jin, and Dragan Gašević. 2024. Practical
[169] Jörg Tiedemann. 2020. The Tatoeba Translation Challenge–Realistic Data Sets              and ethical challenges of large language models in education: A systematic
      for Low Resource and Multilingual MT. arXiv preprint arXiv:2010.06354 (2020).            scoping review. British Journal of Educational Technology 55, 1 (2024), 90–112.
[170] Maria Tigina, Anastasiia Birillo, Yaroslav Golubev, Hieke Keuning, Nikolay         [193] Kevin P Yancey, Geoffrey Laflair, Anthony Verardi, and Jill Burstein. 2023.
      Vyahhi, and Timofey Bryksin. 2023. Analyzing the quality of submissions in               Rating short l2 essays on the cefr scale with gpt-4. In Proceedings of the 18th
      online programming courses. In 2023 IEEE/ACM 45th International Conference on            Workshop on Innovative Use of NLP for Building Educational Applications (BEA
      Software Engineering: Software Engineering Education and Training (ICSE-SEET).           2023). 576–584.
      IEEE, 271–282.                                                                     [194] Hongyang Yang, Xiao-Yang Liu, and Christina Dan Wang. 2023. Fingpt: Open-
[171] Goblin Tools. 2024. Goblin Tools. https://goblin.tools/                                  source financial large language models. arXiv preprint arXiv:2306.06031 (2023).
[172] Yuen-Hsien Tseng, Lung-Hao Lee, Li-Ping Chang, and Hsin-Hsi Chen. 2015.            [195] Kaiqi Yang, Yuchen Chu, Taylor Darwin, Ahreum Han, Hang Li, Hongzhi Wen,
      Introduction to SIGHAN 2015 bake-off for Chinese spelling check. In Proceedings          Yasemin Copur-Gencturk, Jiliang Tang, and Hui Liu. 2024. Content Knowledge
      of the Eighth SIGHAN Workshop on Chinese Language Processing. 32–37.                     Identification with Multi-Agent Large Language Models (LLMs). In International
[173] Michele Tufano, Cody Watson, Gabriele Bavota, Massimiliano Di Penta, Martin              Conference on Artificial Intelligence in Education. Springer.
      White, and Denys Poshyvanyk. 2019. An empirical study on learning bug-             [196] Helen Yannakoudakis, Ted Briscoe, and Ben Medlock. 2011. A new dataset
      fixing patches in the wild via neural machine translation. ACM Transactions on           and method for automatically grading ESOL texts. In Proceedings of the 49th
      Software Engineering and Methodology (TOSEM) 28, 4 (2019), 1–29.                         annual meeting of the association for computational linguistics: human language
[174] Twee. 2024. Twee. https://twee.com/                                                      technologies. 180–189.
[175] Shyam Upadhyay and Ming-Wei Chang. 2016. Annotating derivations: A new
      evaluation strategy and dataset for algebra word problems. arXiv preprint

<!-- page 13 -->

Large Language Models for Education: A Survey and Outlook

[197] Ke Yuan, Dafang He, Zhuoren Jiang, Liangcai Gao, Zhi Tang, and C Lee Giles.       [207] Wei Zhao, Mingyue Shang, Yang Liu, Liang Wang, and Jingming Liu. 2020.
      2020. Automatic generation of headlines for online math questions. In Proceed-          Ape210k: A large-scale and template-rich dataset of math word problems. arXiv
      ings of the AAAI Conference on Artificial Intelligence, Vol. 34. 9490–9497.             preprint arXiv:2009.11506 (2020).
[198] Zheng Yuan, Hongyi Yuan, Chuanqi Tan, Wei Wang, and Songfang Huang.               [208] Wanjun Zhong, Ruixiang Cui, Yiduo Guo, Yaobo Liang, Shuai Lu, Yanlin Wang,
      2023. How well do Large Language Models perform in Arithmetic tasks? arXiv              Amin Saied, Weizhu Chen, and Nan Duan. 2023. Agieval: A human-centric
      preprint arXiv:2304.02015 (2023).                                                       benchmark for evaluating foundation models. arXiv preprint arXiv:2304.06364
[199] Fanlong Zeng, Wensheng Gan, Yongheng Wang, Ning Liu, and Philip S Yu. 2023.             (2023).
      Large language models for robotics: A survey. arXiv preprint arXiv:2311.07226     [209] Aojun Zhou, Ke Wang, Zimu Lu, Weikang Shi, Sichun Luo, Zipeng Qin, Shaoqing
      (2023).                                                                                 Lu, Anya Jia, Linqi Song, Mingjie Zhan, et al. 2024. Solving Challenging Math
[200] Jialu Zhang, José Cambronero, Sumit Gulwani, Vu Le, Ruzica Piskac, Gustavo              Word Problems Using GPT-4 Code Interpreter with Code-based Self-Verification.
      Soares, and Gust Verbruggen. 2022. Repairing bugs in python assignments                 In The International Conference on Learning Representations.
      using large language models. arXiv preprint arXiv:2209.14876 (2022).              [210] Kyrie Zhixuan Zhou, Zachary Kilhoffer, Madelyn Rose Sanfilippo, Ted Under-
[201] Peng Zhang and Gemma Tur. 2023. A systematic review of ChatGPT use in                   wood, Ece Gumusel, Mengyi Wei, Abhinav Choudhry, and Jinjun Xiong. 2024.
      K-12 education. European Journal of Education (2023).                                   "The teachers are confused as well": A Multiple-Stakeholder Ethics Discussion
[202] Wenxuan Zhang, Mahani Aljunied, Chang Gao, Yew Ken Chia, and Lidong                     on Large Language Models in Computing Education. arXiv:2401.12453 [cs.CY]
      Bing. 2024. M3exam: A multilingual, multimodal, multilevel benchmark for          [211] Zihao Zhou, Maizhen Ning, Qiufeng Wang, Jie Yao, Wei Wang, Xiaowei Huang,
      examining large language models. Advances in Neural Information Processing              and Kaizhu Huang. 2023. Learning by Analogy: Diverse Questions Generation in
      Systems 36 (2024).                                                                      Math Word Problem. In Findings of the Association for Computational Linguistics:
[203] Xiaotian Zhang, Chunyang Li, Yi Zong, Zhengyu Ying, Liang He, and Xipeng                ACL 2023. 11091–11104.
      Qiu. 2023. Evaluating the Performance of Large Language Models on GAOKAO          [212] Terry Yue Zhuo, Yujin Huang, Chunyang Chen, and Zhenchang Xing. 2023.
      Benchmark.                                                                              Red teaming chatgpt via jailbreaking: Bias, robustness, reliability and toxicity.
[204] Xiaowu Zhang, Xiaotian Zhang, Cheng Yang, Hang Yan, and Xipeng Qiu. 2023.               arXiv preprint arXiv:2301.12867 (2023).
      Does Correction Remain An Problem For Large Language Models? arXiv                [213] Niina Zuber and Jan Gogoll. 2023. Vox Populi, Vox ChatGPT: Large Language
      preprint arXiv:2308.01776 (2023).                                                       Models, Education and Democracy. arXiv:2311.06207 [cs.CY]
[205] Honghong Zhao, Baoxin Wang, Dayong Wu, Wanxiang Che, Zhigang Chen,
      and Shijin Wang. 2022. Overview of ctc 2021: Chinese text correction for native
      speakers. arXiv preprint arXiv:2208.05681 (2022).                                 A     APPENDIX
[206] Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren Wang, Yunteng
      Geng, Fangcheng Fu, Ling Yang, Wentao Zhang, and Bin Cui. 2024.
                                                                                        Table 1 summarizes the commonly used publicly available datasets
      Retrieval-Augmented Generation for AI-Generated Content: A Survey.                and benchmarks for evaluating LLMs on education applications.
      arXiv:2402.19473 [cs.CV]

<!-- page 14 -->

Shen Wang1∗ , Tianlong Xu1∗ , Hang Li2∗ , Chaoli Zhang3 , Joleen Liang4 ,
                                                                                                      Jiliang Tang2 , Philip S. Yu5 , Qingsong Wen1†

         Table 1: Summary of existing datasets and benchmarks in the area of LLMs for education.
Dataset&Benchmark    App     User         Subject              Level            Language            Modality        Amount       Source
       GSM8K         QS    student         math                K-12                EN                  text           8.5K         [28]
        MATH         QS    student         math                K-12                EN                  text          12.5K         [65]
    Dolphin18K       QS    student         math                K-12                EN                  text           18K          [67]
     DRAW-1K         QS    student         math           comprehensive            EN                  text            1K         [175]
      Math23K        QS    student         math                K-12                ZH                  text           23K         [177]
      Ape210K        QS    student         math                K-12              EN, ZH                text          210K         [207]
      MathQA         QS    student         math                K-12                EN                  text           37K           [8]
        ASDiv        QS    student         math                K-12                EN            text & image          2K         [122]
       IconQA        QS    student         math                K-12                EN             text & table       107K         [116]
         TQA         QS    student        science              K-12                EN            text & image         26K          [83]
   Geometry3K        QS    student      geometry               K-12                EN            text & image          3K         [114]
        AI2D         QS    student        science              K-12                EN            text & image          5K          [81]
   SCIENCEQA         QS    student        science              K-12                EN            text & image         21K          [22]
       MedQA         QS    student      medicine            professional           EN                  text           40K          [72]
    MedMCQA          QS    student      medicine            professional           EN                  text          200K         [138]
   TheoremQA         QS    student        science             college              EN                  text           800          [22]
Math-StackExchange   QS    student         math           comprehensive            EN                  text          310K         [197]
     TABMWP          QS    student         math                K-12                EN                  text           38K         [115]
         ARC         QS    student    comprehensive       comprehensive            EN                  text           7.7K         [27]
        C-Eva        QS    student    comprehensive       comprehensive            ZH                  text          13.9K         [69]
 GAOKAO-bench        QS    student    comprehensive       comprehensive            ZH                  text           2.8K        [203]
      AGIEval        QS    student    comprehensive       comprehensive          EN, ZH                text            8k         [208]
       MMLU          QS    student    comprehensive       comprehensive            EN                  text          1.8K          [64]
      CMMLU          QS    student    comprehensive       comprehensive            ZH                  text          11.9K         [99]
    SuperCLUE        QS    student    comprehensive       comprehensive            ZH                  text          15.9K        [188]
      LANG-8         EC    student      linguistic      language training         Multi                text            1M         [153]
     CLANG-8         EC    student      linguistic      language training         Multi                text          2.6M         [153]
   CoNLL-2014        EC    student      linguistic      language training          EN                  text           58k         [131]
     BEA-2019        EC    student      linguistic      language training          EN                  text          686K          [17]
      SIGHAN         EC    student      linguistic      language training          ZH                  text           12K         [172]
         CTC         EC    student      linguistic      language training          ZH                  text          218K         [205]
       FCGEC         EC    student      linguistic      language training          ZH                  text           41K         [189]
      FlaCGEC        EC    student      linguistic      language training          ZH                  text           13K          [45]
       GECCC         EC    student      linguistic      language training          CS                  text           83K         [129]
   RULEC-GEC         EC    student      linguistic      language training          RU                  text           12K         [154]
  Falko-MERLIN       EC    student      linguistic      language training          GE                  text           24K          [61]
    COWS-L2H         EC    student      linguistic      language training          ES                  text           12K          [39]
      UA-GEC         EC    student      linguistic      language training          UK                  text           20K         [165]
     RONACC          EC    student      linguistic      language training          RO                  text           10K          [34]
      Defects4J      EC    student   computer science       professional       EN & Java           text& code         357          [75]
     ManyBugs        EC    student   computer science       professional         EN & C            text& code         185          [93]
     IntroClass      EC    student   computer science       professional         EN & C            text& code         998          [93]
     QuixBugs        EC    student   computer science       professional       EN & multi          text& code          40         [108]
      Bugs2Fix       EC    student   computer science       professional       EN & Java           text& code        2.3M         [173]
   CodeReview        EC    student   computer science       professional       EN & Multi          text& code         642         [105]
 CodeReview-New      EC    student   computer science       professional       EN & Multi          text& code          15          [62]
         SciQ        QG    teacher        science             MOOC                 EN                  text          13.7K        [180]
        RACE         QG    teacher      linguistic             K-12                EN                  text          100K          [90]
    FairytaleQA      QG    teacher      literature             K-12                EN                  text           10K         [190]
     LearningQ       QG    teacher    comprehensive           MOOC                 EN                  text          231K          [19]
      KHANQ          QG    teacher        science             MOOC                 EN                  text            1K          [57]
       EduQG         QG    teacher    comprehensive           MOOC                 EN                  text            3K          [63]
        MCQL         QG    teacher    comprehensive           MOOC                 EN                  text          7.1K         [106]
       Televic       QG    teacher    comprehensive           MOOC                 EN                  text           62K          [13]
      CLC-FCE        AG    teacher      linguistic       standardized test         EN                  text            1K         [196]
        ASAP         AG    teacher      linguistic             K-12                EN                  text           17K         [170]
      TOEFL11        AG    teacher      linguistic       standardized test         EN                  text            1K          [14]
         ICLE        AG    teacher      linguistic       standardized test         EN                  text            4K         [160]
         HSK         AG    teacher      linguistic       standardized test         ZH                  text           10K          [36]
