<!-- source: pdf/ref05-circi-2023.pdf; pages: 6; converter: pdftotext -layout -->

# ref05-circi-2023

<!-- page 1 -->

TYPE Mini Review
                                                                                                                             PUBLISHED 10 May 2023
                                                                                                                             DOI 10.3389/feduc.2023.858273

                                                    Automatic item generation:
OPEN ACCESS                                         foundations and machine
                                                    learning-based approaches for
EDITED BY
April Lynne Zenisky,
University of Massachusetts Amherst,
United States

REVIEWED BY
                                                    assessments
Mark Gierl,
University of Alberta, Canada
                                                    Ruhan Circi 1*, Juanita Hicks 1 and Emmanuel Sikali 2
*CORRESPONDENCE
Ruhan Circi                                         American Institutes for Research, Arlington, VA, United States, 2 National Center for Education Statistics,
                                                    1

  rcirci@air.org                                    Washington, DC, United States

RECEIVED 19 January 2022
ACCEPTED 06 April 2023
                                                    This mini review summarizes the current state of knowledge about automatic
PUBLISHED 10 May 2023
                                                    item generation in the context of educational assessment and discusses key
CITATION
Circi R, Hicks J and Sikali E (2023) Automatic
                                                    points in the item generation pipeline. Assessment is critical in all learning
item generation: foundations and machine            systems and digitalized assessments have shown significant growth over the last
learning-based approaches for assessments.          decade. This leads to an urgent need to generate more items in a fast and efficient
Front. Educ. 8:858273.
doi: 10.3389/feduc.2023.858273
                                                    manner. Continuous improvements in computational power and advancements
                                                    in methodological approaches, specifically in the field of natural language
COPYRIGHT
© 2023 Circi, Hicks and Sikali. This is an open-    processing, provide new opportunities as well as new challenges in automatic
access article distributed under the terms of       generation of items for educational assessment. This mini review asserts the need
the Creative Commons Attribution License            for more work across a wide variety of areas for the scaled implementation of AIG.
(CC BY). The use, distribution or reproduction
in other forums is permitted, provided the
original author(s) and the copyright owner(s)       KEYWORDS
are credited and that the original publication in
this journal is cited, in accordance with           digital assessments, automatic item generation, item models, machine learning
accepted academic practice. No use,                 approaches, NLP
distribution or reproduction is permitted which
does not comply with these terms.

                                                    Introduction
                                                         Due to the increase in large-scale summative (e.g., national assessments, re/certification
                                                    assessments) and formative assessments (e.g., practice tests/assignments, feedback preparation),
                                                    items need to be created at a higher pace than ever before to keep up with continuous testing
                                                    (Attali, 2018; Kurdi et al., 2019). This new era of continuous testing presents a challenge to the
                                                    traditional methods of item creation and item stability, as it is labor intensive and costly to create
                                                    items individually, and it is difficult to keep a “healthy” item bank where items are not
                                                    overexposed, especially for computer adaptive testing. In addition to traditional items and
                                                    methods of item development, more attention has been given to innovative item types, which
                                                    are needed to measure newer skills that have emerged in the 21st century (e.g., collaborative
                                                    skills). These innovative and interactive items are even more labor intensive and costly to create.
                                                         A potential solution to these issues is to generate items automatically. Automatic/automated
                                                    item generation (AIG) and automated question generation (AQG) are used synonymously to
                                                    broadly refer to the process of generating items/questions from various inputs, including models,
                                                    templates, or schemas. In research papers, the terms AIG and AQG are used interchangeably.
                                                    However, automatic item generation is mostly used in the education domain; therefore, AIG will
                                                    be used in the continuation of this review.
                                                         Historically, AIG was first described by John Bormuth in the 1960’s (Bormuth, 1969) but
                                                    was not developed until much later. Through the years, item generation techniques evolved from
                                                    using traditional instructional objectives to semi-automated means (Roid and Haladyna, 1978).
                                                    In 2006, Drasgow et al. (2006) established the base for the theoretical framework and methods

Frontiers in Education                                                       01                                                                 frontiersin.org

<!-- page 2 -->

Circi et al.                                                                                                                          10.3389/feduc.2023.858273

of AIG that are widely used in education today. By 2012, with the                     Types of generated items
increase in the number of assessments and the increase in software
and computer resources, AIG had become a unique research area with                         In this review, it was found that multiple choice items are the most
rapid and continuing growth. At this time, there was enough research                  frequently generated type of questions in the large-scale educational
to provide analysis of both the theoretical concepts and practical                    assessment context as they are the main item type in most large-scale
applications of AIG (Gierl and Haladyna, 2012). For the last two                      assessments. In addition to the item stem, distractors can also
decades, research on AIG has addressed the current challenges of test/                be generated. While using AIG to generate distractors was a challenge
assessment development by generating items on a large scale efficiently               (e.g., Embretson and Kingston, 2018), there have been improvement
(e.g., Gierl et al., 2021).                                                           in the methods used to create efficient distractors for multiple choice
      The main promises of AIG for test/assessment development                        items over time (Lai et al., 2016; Gierl et al., 2021). For other types of
include: (1) reduced item generation time, (2) reduced cost to create                 assessments, open ended factual questions (i.e., who, where, when,
items, (3) support for continuous and rapid item development for                      etc.) are the most common item type to be generated; in comparison,
large item pools, and (4) support for learning by tailoring items for                 there are fewer studies that are attempting to create open ended
customized measurement and learning needs. In the educational                         questions (e.g., Fridenfalk, 2013; Zhou and Huang, 2019).
context, the goal of AIG is defined as creating more items in an
efficient and fast manner, such that the items target the same construct
but appear unique to test takers (e.g., Pugh et al., 2016). Despite these             Input type and approaches to
promises, there is still not enough application of AIG in educational                 generate items
assessment. Therefore, it is critical to understand AIG regarding its
feasibility, applicability, and item quality.                                              In this review, commonly used input types for item generation can
      The following review covers over 40 papers, two multimedia                      be divided into two groups: (a) structured inputs, such as item model
sources, and one systematic literature review published in the field of               templates (e.g., Gierl et al., 2012, 2016; Latifi et al., 2013; Colvin et al.,
automated/automatic item generation for educational purposes. Three                   2016; Attali, 2018; Blum and Holling, 2018), and (b) unstructured inputs
data bases (i.e., ACM, IEEE, ERIC), google scholar, AERA and NCME                     such as available written material (e.g., Khodeir et al., 2018; Wang et al.,
programs, and google searches with selected key words (e.g.,                          2018; von Davier, 2019; Zhou and Huang, 2019; Attali et al., 2022). A
“automated item generation,” “automated question generation,”                         third input type can be described as a combination of both structured
“machine learning and item generation”) were used to extract                          and unstructured inputs (e.g., Atapattu et al., 2012; Wang et al., 2018).
foundational studies and the most recent work related to AIG to shed                       In the educational context, item models are commonly used (Gierl
light on the most recent developments in this field. For the purpose of               et al., 2008; Gierl and Lai, 2013; Blum and Holling, 2018; Embretson
this mini review, we scanned and extracted papers to make a finalized                 and Kingston, 2018; Pugh et al., 2020). An item model is defined as
list to perform an in-depth review of each selected paper. Our review                 “… a template that specifies the features in an item that can
focuses on the following key points:                                                  be manipulated” (LaDuca et al., 1986; Bejar et al., 2003). There are
                                                                                      multiple approaches to generate an item model (Drasgow et al., 2006)
   • Purpose of AIG in the reviewed material.                                         and they include: (a) weak theory [e.g., generate item sets that are
   • Type of items generated.                                                         derived from a parent item but look different from one another
   • Input type and approaches to generate items.                                     (Geerlings et al., 2011)], (b) cognitive theory/strong theory [e.g.,
   • Methods used to evaluate generated items.                                        systematic variations of the parts in an item supported by an
                                                                                      underlying theory (e.g., Gierl and Lai, 2013)], and (c) automatic
    The following section summarizes the results of the review with a                 min-max [e.g., introduction of the construct to be measured into the
specific focus on the previous key points to show the diversity of                    item development process (Arendasy and Sommer, 2012)]. The most
thought regarding the topic of automated/automatic item generation                    applied approach, in an educational context, for generating item
and to highlight areas of improvement.                                                models is the cognitive theory/strong theory approach. The main steps
                                                                                      in this approach are (a) highlighting the skills and knowledge required
                                                                                      for the problem to be solved, (b) subject matter experts (SME)
Purpose of AIG in the reviewed                                                        developing cognitive models, (c) creating item models based on the
material                                                                              cognitive models that specify the features that can be manipulated,
                                                                                      and (d) finally manipulating item models using computer-based
    With regard to the purpose of AIG in the current review, most                     algorithms (e.g., software called IGOR).
studies focus on using AIG for assessment purposes, either for large                       The approaches used for question/item generation from available
scale assessments (e.g., Gierl et al., 2008; Pugh et al., 2016; Attali et al.,        written text have been gradually developed and are more diverse than
2022), opinion questions (e.g., Baghaee, 2017), classroom/formative                   item models. In the field of educational assessment (i.e., large scale),
assessment purposes such as exam questions (e.g., Fridenfalk, 2013),                  there is a limited amount of work using available written text for
and practice questions (e.g., Attali, 2018). There are other studies that             automatic item generation (e.g., Attali et al., 2022). Hence, most of the
also use AIG to focus on generating personality items (von Davier,                    examples in this review are from different assessment domains such
2018; Hommel et al., 2022). AIG can also be used to expand past the                   as practice quiz generation, factual question generation (e.g., Fattoh
generation of items to more complex tasks for assessments, such as                    et al., 2015; Baghaee, 2017; Wang et al., 2018; Kumar et al., 2019;
stories and passages (e.g., Harrison et al., 2021; Attali et al., 2022)               Blšták and Rozinajová, 2022), personality item generation (e.g., von
which is a critical next step in assessment development (Burke, 2020).                Davier, 2018; Hommel et al., 2022).

Frontiers in Education                                                           02                                                                 frontiersin.org

<!-- page 3 -->

Circi et al.                                                                                                                     10.3389/feduc.2023.858273

      The approaches include use of machine learning/deep learning                 difficulty, discrimination, and differential item functioning, for
architectures (e.g., RNN and variants of RNNs as in Kim et al., 2019),             operational use (e.g., Haladyna and Rodriguez, 2013). The main
natural language processing (NLP) based models (as in Wang et al.,                 promise of AIG is to reduce one-by-one item production and produce
2018; Blšták and Rozinajová, 2022), and large pre-trained language                 items in large quantities. Yet, another time-consuming part of item
models (e.g., GTP2, GPT3, BERT as in Attali et al., 2022). The focus               generation is reviewing and approving items for use in operational
of neural/deep networks, some have even integrated Natural Language                settings. Specifically, evaluation of the psychometric characteristics of
Processing (NLP) based approaches into their models (e.g., Zhou                    automatically generated items is critical for the operational use in large
et al., 2017; Wang et al., 2018), is to train models on large data sets and        scale educational settings. Therefore, it is important to have a
they have the potential to learn implicit rules from the data itself, e.g.,        systematic and automated evaluation of items generated by AIG.
GPT-2 fine-tuned using the International Personality Item Pool in                       The item model approach provides a more comprehensive method
Hommel et al. (2022); free medical articles on GPT-2 in von Davier                 for the evaluation of AIG generated items. Those approaches include
(2019); Stanford Question Answering Dataset (SQuAD) in Kumar                       both qualitative and empirical methods. One qualitative approach is
et al. (2019); Dolphin18K in Zhou and Huang (2019); Amazon                         to mix the AIG items, traditional items, and then ask content experts
Question/Answer data set in Baghaee (2017); Wikipedia in Harrison                  to review the items to examine if the items are differentiable (e.g., Gierl
et al. (2021). For example, SQuAD (Rajpurkar et al., 2016) consists of             and Lai, 2018; Pugh et al., 2020). Empirical methods include
more than 100,000 questions from more than 500 articles. It is critical            examination of psychometric properties of the items using classical
to note that for the existing data sets which include question-answer              test theory, item response theory measures (e.g., Gierl et al., 2016;
pairs, none are tailored for educational assessment subjects. Research             Attali, 2018; Blum and Holling, 2018; Embretson and Kingston, 2018),
in automated item generation for education assessments can benefit                 and similarity metrics (e.g., Gierl and Lai, 2013; Latifi et al., 2013).
from the availability of targeted resources (e.g., science subject specific        Among these methods, the evaluation of psychometric properties for
input data) to take advantage of emerging approaches.                              multiple choice items is more established compared to other item
      Among others utilizing deep learning technology, sequence-to-                types [e.g., most of the items in Attali (2018); Latifi et al. (2013)].
sequence models have come a long way from its inception (e.g., Kurdi                    Neural net/deep learning approaches have more variety in relation
et al., 2019; Pan et al., 2019), which aims to produce plausible                   to the evaluation of generated items; however, these evaluation
questions with minimal human intervention. From the baseline                       procedures are still in their early stages and are less standardized. In
barebones sequence-to-sequence model Du et al. (2017) come up with                 addition to human evaluation of generated items, some studies use
a model which uses an encoder to take sentence level and paragraph                 machine transformation evaluation metrics, such as Bilingual
level information and convert it to hidden vectors. Then the decoder               Evaluation Understudy (BLEU) or Metric for Evaluation of Translation
takes the vectors from the encoder and creates hidden vectors to                   with Explicit ORdering (METEOR) and text summary measures such
predict the next word. This approach is used to generate questions                 as Recall-Oriented Understudy for Gisting Evaluation (ROUGE) to
from text passages to measure reading comprehension. In this work,                 compare their approach with other AIG methods (e.g., Baghaee, 2017;
the authors realized that generated questions also included parts of the           Wang et al., 2018; Zhou and Huang, 2019). One study by von Davier
answer. To address this issue, Zhao et al. (2018) and Kim et al. (2019)            (2018) used factor analysis, as an evaluation method, to show that
proposed various sequence-to-sequence models that are answer aware                 dimensionality is the same for generated items. Another study, Fattoh
(i.e., which takes an answer as additional information) and position               et al. (2015) used confusion matrix measures (i.e., precision, recall,
aware (i.e., using distance between the context words and the answer).             f-measure) to evaluate the prediction of item types (i.e., who, what,
Similarly, Sun et al. (2018) addressed issues of unmatching words and              when etc. types), not the actual item created using AIG.
unrelated copied context words using complex model.
      Methods utilizing RNNs as sequence-to-sequence models to
generate questions from sentences or passages (Du et al., 2017; Kim                Conclusion
et al., 2019) are most common. However, RNN models suffer from
long context/sequences, that is, performance of the models decreases                    In this mini review, we have shown that there are various
when they are applied to paragraph level context. Chan and Fan                     approaches for item generation for assessment purposes. Similar to
(2019) showed that pre-trained language models can also be efficiently             Kurdi et al. (2019) our review of the literature suggests that almost all
used to generate questions. By altering the architecture of one                    the work conducted using AIG is experimental, not operational.
language model (i.e., BERT) to allow sequential generation of words,               However, it is hard to conclude that AIG is not commonly used in
the authors demonstrated the ability of those models to produce                    operational settings, as there is limited access to the methods used by
appropriate questions from a paragraph context.                                    testing organizations due to the privacy and confidentiality policies.
                                                                                   There are a few well-known testing organizations that mention the use
                                                                                   of AIG to produce operational items (e.g., Bo et al., 2020). We observed
Methods used to evaluate generated                                                 that most of the work specific to AIG in large scale assessments uses
items                                                                              template or rule-based approaches as the primary method for creating
                                                                                   item models from which to generate items (e.g., Gierl and Lai, 2018).
     Development of test specifications and producing items are the                They provide an advantage of creating items aligned well with the
first steps of item development for operational purposes. Traditionally,           intended constructs. Yet, they are mostly used in subjects (e.g., math,
items go through a very rigorous review process including multiple                 medical assessments) where question types are more conventional
rounds of review and editing, they are also pilot tested, and their                (e.g., multiple choice, fill-in-blanks). There are a few exceptions where
psychometric characteristics are evaluated, which include item                     data driven methods such as deep learning and natural language

Frontiers in Education                                                        03                                                               frontiersin.org

<!-- page 4 -->

Circi et al.                                                                                                                                                    10.3389/feduc.2023.858273

processing are employed (von Davier, 2019; Burke, 2020; Attali et al.,                                understood. Thus, this summary review suggests that the topic of
2022). These models aim to generate questions/items with minimal                                      automated/automatic item generation is wide and varied with its
human involvement, in the realm of neural networks and large                                          unique strengths and limitations as an assessment tool.
pre-trained models. The use of neural-based models dominates state
of the art question generation in various domains. In the last few years,
pretrained large models significantly increased performance gains on                                  Author contributions
many tasks. Researchers now leverage existing models to generate
semantically coherent and fluent questions, which is critical in the                                      RC and JH: wrote the original draft, reviewed, and edited. All
context of educational assessments as digitalization in education                                     authors contributed to the article and approved the submitted version.
continues to grow. However, it is important to reiterate that
non-template data driven models still have a long way to meet the
standards of quality expected in operational testing situations.                                      Funding
     Automated/automatic item generation is a process, therefore the
steps used in AIG are very important. While terminology is not                                            Research in this working paper was developed with funding from
common across fields or papers, it is helpful to understand two main                                  NCES under Contract No. ED-IES-12-D-0002/0004. The views,
stages of AIG (different approaches differ in the number stages): (1)                                 thoughts, and opinions expressed in the paper belong solely to the
the input stage (or encoder), and (2) the transformation stage                                        author(s) and do not reflect NCES position or endorsement.
(generation or decoder). Algorithmic generation approaches lead to
scalable item development and produce large numbers of items.
However, with the abundance of items, the next challenge becomes                                      Acknowledgments
differentiation of high quality items. Evaluation of generated items was
not provided in all the studies; however, for studies that did provide                                    We would like to thank our colleagues, Fusun Sahin, Tiago Calico,
item evaluation there was high variation in evaluation approaches.                                    and Xiaying Zheng, for their contributions to the original literature
Some of the evaluation approaches include: (1) blind review of both                                   review referenced in this work. We also would like to thank Emmanuel
AIG items and traditionally developed items by expert panels (e.g.,                                   Sikali, Senior Research Scientist/Mathematical Statistician at NCES,
Khodeir et al., 2018; Pugh et al., 2020), (2) factor analysis to examine                              for his support to expand the original work.
the internal structure (e.g., von Davier, 2018), (3) comparison of
psychometric properties of AIG items with operational items (e.g.,
Attali, 2018; Embretson and Kingston, 2018), (4) examination of the                                   Conflict of interest
similarity of generated items (using cosine similarity index, e.g., Gierl
and Lai, 2013; Latifi et al., 2013; Kaliski et al., 2020), and (5)                                        The authors declare that the research was conducted in the
comparison of different models with the original text or human                                        absence of any commercial or financial relationships that could
judgement using machine translation indices together with or without                                  be construed as a potential conflict of interest.
human evaluation (e.g., Wang et al., 2018; Chan and Fan, 2019; Zhou
and Huang, 2019). The variety of AIG evaluation approaches included
in the literature suggests that there is a clear need for more research in                            Publisher’s note
this area.
     Over the years, increasing item demands have led to multiple                                         All claims expressed in this article are solely those of the authors
approaches to automatically generate items. Various researchers and                                   and do not necessarily represent those of their affiliated organizations,
practitioners have helped AIG to be more consistent and established,                                  or those of the publisher, the editors and the reviewers. Any product
but at the same time have increased its complexity. All approaches                                    that may be evaluated in this article, or claim that may be made by its
used for AIG still need to be thoroughly tested to become well                                        manufacturer, is not guaranteed or endorsed by the publisher.

References
  Arendasy, M., and Sommer, M. (2012). Using automatic item generation to meet the                      Baghaee, T. (2017). Automatic neural question generation using community-based
increasing item demands of high-stakes assessment. Learn. Individ. Differ. 22, 112–117.               question answering systems. Unpublished master’s thesis. University of Lethbridge.
doi: 10.1016/j.lindif.2011.11.005                                                                       Bejar, I. I., Lawless, R. R., Morley, M. E., Wagner, M. E., Bennett, R. E., and Revuelta, J.
   Atapattu, T., Falkner, K., and Falkner, N. (2012). “Automated extraction of semantic               (2003). A feasibility study of on-the-fly item generation in adaptive testing. J. Technol.
concepts from semi structured data: supporting computer-based education through the                   Learn. Assess. 2, 1–32.
analysis of lecture notes,” in Database and Expert Systems Applications. DEXA 2012. eds.                Blšták, M., and Rozinajová, V. (2022). Automatic question generation based on
S. W. Liddle, K. D. Schewe, A. M. Tjoa and X. Zhou, Lecture Notes in Computer Science                 sentence structure analysis using machine learning approach. Nat. Lang. Eng. 28,
(Berlin, Heidelberg: Springer).                                                                       487–517. doi: 10.1017/S1351324921000139
  Attali, Y. (2018). “Automatic item generation unleashed: an evaluation of a large-                    Blum, D., and Holling, H. (2018). Automatic generation of figural analogies
scale deployment of item models,” in Artificial intelligence in education: 19th                       with the IMak package. Front. Psychol. 9, 1–13. doi: 10.3389/fpsyg.2018.
International Conference, eds C. P. Rosé, R. Martínez-Maldonado, H. U. Hoppe,                         01286
R. Luckin, M. Mavrikis, K. Porayska-Pomsta, B. McLaren, and B. du Boulay (Cham:
Springer), 17–29.                                                                                        Bo, E., He, W., Javurel, A., Miller, S., Scheuring, M. S., and Simpson, M. A. (2020).
                                                                                                      Items and item models: AIG traditional and modern. In P. Kaliski (Chair), Challenges
  Attali, Y., Runge, A., LaFlair, G. T., Yancey, K., Goodwin, S., Park, Y., et al. (2022). The        with automatic item generation implementation: Research, strategies, and lessons learned
interactive reading task: transformer-based automatic item generation. Front. Artif.                  [virtual symposium]. Annual meeting of the National Council on measurement
Intell. 5:903077. doi: 10.3389/frai.2022.903077                                                       in education.

Frontiers in Education                                                                           04                                                                              frontiersin.org

<!-- page 5 -->

Circi et al.                                                                                                                                                   10.3389/feduc.2023.858273

 Bormuth, J. (1969). On a Theory of Achievement Test Items. Chicago, IL: University of                  Khodeir, N. A., Elazhary, H., and Wanas, N. (2018). Generating story problems via
Chicago Press.                                                                                        controlled parameters in a web-based intelligent tutoring system. Int. J. Inf. Learn.
                                                                                                      Technol. 35, 199–216. doi: 10.1108/IJILT-09-2017-0085
  Burke, A. (Host). (2020). Creating test items with automated item generation: AIG,
AIGL, & POE (no.7) [audio podcast episode]. In ACT next navigator. Available at:                        Kim, Y., Lee, H., Shin, J., and Jung, K. (2019). Improving neural question generation
https://www.youtube.com/watch?v=XUSGAIdfVsg                                                           using answer separation. Proc. AAAI Conf. Artif. Intell. 33, 6602–6609. doi: 10.1609/aaai.
                                                                                                      v33i01.33016602
  Chan, Y.-H., and Fan, Y.-C. (2019). A recurrent BERT-based model for question
generation. In Proceedings of the 2nd Workshop on Machine Reading for Question                          Kumar, V., Muneeswaran, S., Ramakrisnan, G., and Li, Y.-G.. (2019). ParaQG: a system
Answering. Association for Computational Linguistics.                                                 for generating questions and answers from paragraphs. arXiv [Epub ahead of preprint]:
  Colvin, K. F., Keller, L. A., and Robin, F. (2016). Effect of imprecise parameter                   1–6.
estimation on ability estimation in a multistage test in an automatic item generation                   Kurdi, G., Leo, J., Parsia, B., Sattler, U., and Al-Emari, S. (2019). A systematic review
context. J. Comput. Adapt. Test. 4, 1–18. doi: 10.7333/1608-040101                                    of automatic question generation for educational purposes. Int. J. Artif. Intell. Educ. 30,
  Drasgow, F., Luecht, R. M., and Bennett, R. E. (2006). “Technology and testing,” in                 121–204. doi: 10.1007/s40593-019-00186-y
Educational Measurement. ed. R. L. Brennan (Westport, CT: Praeger Publishers),                          LaDuca, A., Staples, W. I., Templeton, B., and Holzman, G. B. (1986). Item modeling
471–516.                                                                                              procedures for constructing content-equivalent multiple-choice questions. Med. Educ.
  Du, X., Shao, J., and Cardie, C. (2017). Learning to ask: Neural question generation                20, 53–56. doi: 10.1111/j.1365-2923.1986.tb01042.x
for reading comprehension. ArXiv:1705.00106 [Cs] [Epub ahead of preprint].                              Lai, H., Gierl, M. J., Touchie, C., Pugh, D., Boulais, A., and De Champlain, A. (2016).
   Embretson, S., and Kingston, N. M. (2018). Automatic item generation: a more                       Using automatic item generation to improve the quality of MCQ distractors. Teach.
efficient process for developing mathematics achievement items? J. Educ. Meas. 55,                    Learn. Med. 28, 166–173. doi: 10.1080/10401334.2016.1146608
112–131. doi: 10.1111/jedm.12166                                                                        Latifi, S., Gierl, M. J., Lai, H., and Fung, K. (2013) Establishing item uniqueness for
  Fattoh, I. E., Aboutabl, A. E., and Haggag, M. H. (2015). Semantic question generation using        automatic item generation [Paper presentation]. Annual Meeting of the National
artificial immunity. Int. J. Mod. Educ. Comput. Sci. 7, 1–8. doi: 10.5815/ijmecs.2015.01.01           Council on Measurement in Education, San Francisco, CA.

  Fridenfalk, M. (2013). “System for automatic generation of examination papers in                      Pan, L., Lei, W., Chua, T. S., and Kan, M. Y. (2019). Recent advances in neural question
discrete mathematics,” in Proceedings of IADIS International Conference on e-Learning                 generation. arXiv [Epub ahead of preprint].
2013 IADIS Multi Conference on Computer Science and Information Systems, 365–368.                       Pugh, D., De Champlain, A., Gierl, M. J., Lai, H., and Touchie, C. (2016). Using
   Geerlings, H., Glas, C. A. W., and van der Linden, W. J. (2011). Modeling rule-based               cognitive models to develop quality multiple-choice questions. Med. Teach. 38, 838–843.
item generation. Psychometrika 76, 337–359. doi: 10.1007/S 11336-011-9204-X                           doi: 10.3109/0142159X.2016.1150989

  Gierl, M. J., and Haladyna, T. M. (Eds.). (2012). Automatic Item Generation: Theory                   Pugh, D., De Champlain, A., Gierl, M. J., Lai, H., and Touchie, C. (2020). Can
and Practice (1st). England: Routledge.                                                               automated item generation be used to develop high quality MCQs that assess application
                                                                                                      of knowledge? Res. Pract. Technol. Enhanc. Learn. 15, 1–13. doi: 10.1186/
   Gierl, M. J., and Lai, H. (2013). Instructional topics in educational measurement                  s41039-020-00134-8
(items) module: using automated processes to generate test items. Educ. Meas. Issues
Pract. 32, 36–50. doi: 10.1111/emip.12018                                                               Rajpurkar, P., Zhang, J., Lopyrev, K., and Liang, P. (2016). Squad: 100,000+ questions
                                                                                                      for machine comprehension of text. arXiv [Epub ahead of preprint].
  Gierl, M. J., and Lai, H. (2018). Using automatic item generation to create solutions
and rationales for computerized formative testing. Appl. Psychol. Meas. 42, 42–57. doi:                 Roid, G. H., and Haladyna, T. M. (1978). A comparison of objective-based and
10.1177/0146621617726788                                                                              modified-Bormuth item writing techniques. Educ. Psychol. Meas. 38, 19–28. doi:
                                                                                                      10.1177/001316447803800104
   Gierl, M. J., Lai, H., Pugh, D., Touchie, C., Boulais, A.-P., and De Champlain, A.
(2016). Evaluating the psychometric characteristics of generated multiple-choice test                   Sun, X., Liu, J., Lyu, Y., He, W., Ma, Y., and Wang, S. (2018). Answer-focused and
items. Appl. Meas. Educ. 29, 196–210. doi: 10.1080/08957347.2016.1171768                              position-aware neural question generation. In Proceedings of the 2018 Conference on
                                                                                                      Empirical Methods in Natural Language Processing, pp. 3930–3939.
   Gierl, M. J., Lai, H., and Tanygin, V. (Eds.). (2021). Advanced Methods in Automatic
Item Generation (1st). England: Routledge.                                                              von Davier, M. (2018). Automated item generation with recurrent neural networks.
                                                                                                      Psychometrika 83, 847–857. doi: 10.1007/s11336-018-9608-y
 Gierl, M. J., Lai, H., and Turner, S. R. (2012). Using automatic item generation to create
multiple-choice test items. Med. Educ. J. 46, 757–765. doi: 10.1111/j.1365-2923.2012.04289.x             von Davier, M. (2019). Training optimus prime, M.D.: generating medical certification
                                                                                                      items by fine tuning OpenAI’s gpt2 transformer model. arXiv [Epub ahead of preprint],
  Gierl, M. J., Zhou, J., and Alves, C. (2008). Developing a taxonomy of item model types             pp. 1–19.
to promote assessment engineering. J. Technol. Learn. Assess. 7, 1–51.
                                                                                                         Wang, Z., Lan, A. S., Nie, W., Waters, A. E., Grimaldi, P. J., and Baraniuk, R. G. (2018).
  Haladyna, T., and Rodriguez, M. (2013). “Developing the test item,” in Developing and               QG net: a data driven question generation model for educational content. In Proceedings
Validating Test Items. eds. T. Haladyna and M. Rodriguez (New York, NY: Routledge),                   of the Fifth Annual ACM Conference on Learning at Scale, pp. 1–10.
17–27.
                                                                                                        Wang, H., Zhang, X., Ma, S., Sun, X., Wang, H., and Wang, M. (2018). A neural
  Harrison, B., Purdy, C., and Riedl, M. (2021). Toward automated story generation with
                                                                                                      question answering model based on semi-structured tables. In Proceedings of the 27th
markov chain Monte Carlo methods and deep neural networks. In Proceedings of the
                                                                                                      International Conference on Computational Linguistics, pp. 1941–1951.
AAAI Conference on Artificial Intelligence and Interactive Digital Entertainment,
pp. 191–197.                                                                                            Zhao, Y., Ni, X., Ding, Y., and Ke, Q. (2018). Paragraph-level neural question
                                                                                                      generation with maxout pointer and gated self-attention networks. In Proceedings
   Hommel, B. E., Wollang, F.-J. M., Kotova, V., Zacher, H., and Schmukle, S. C. (2022).
                                                                                                      of the 2018 Conference on Empirical Methods in Natural Language Processing,
Transformer-based deep neural language modeling for construct-specific automatic
                                                                                                      pp. 3901–3910.
item generation. Psychometrika 87, 749–772. doi: 10.1007/s11336-021-09823-9
                                                                                                        Zhou, Q., and Huang, D. (2019). Towards generating math word problems from
  Kaliski, P., Clauser, J., and Burke, M. (2020). Exploring the utility of semantic
                                                                                                      equations and topics. In Proceedings of the 12th international conference on natural
similarity indices for automated item generation. In P. Kaliski (Chair), Challenges with
                                                                                                      language generation, pp. 494–503.
automatic item generation implementation: Research, strategies, and lessons learned
[virtual symposium]. Annual meeting of the National Council on measurement                              Zhou, Q., Yang, N., Wei, F., Tan, C., Bao, H., and Zhou, M. (2017). Neural question
in education.                                                                                         generation from text: a preliminary study. arXiv [Epub ahead of preprint].

Frontiers in Education                                                                           05                                                                              frontiersin.org
