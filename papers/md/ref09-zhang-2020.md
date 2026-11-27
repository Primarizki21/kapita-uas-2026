<!-- source: pdf/ref09-zhang-2020.pdf; pages: 19; converter: pdftotext -layout -->

# ref09-zhang-2020

<!-- page 1 -->

1

                                         The Gap of Semantic Parsing: A Survey on Automatic
                                                     Math Word Problem Solvers
                                                                  Dongxiang Zhang, Lei Wang, Luming Zhang, Bing Tian Dai and Heng Tao Shen

                                               Abstract—Solving mathematical word problems (MWPs) automatically is challenging, primarily due to the semantic gap between human-readable
                                               words and machine-understandable logics. Despite the long history dated back to the 1960s, MWPs have regained intensive attention in the past few
                                               years with the advancement of Artificial Intelligence (AI). Solving MWPs successfully is considered as a milestone towards general AI. Many systems
                                               have claimed promising results in self-crafted and small-scale datasets. However, when applied on large and diverse datasets, none of the proposed

arXiv:1808.07290v2 [cs.CL] 29 Apr 2019
                                               methods in the literature achieves high precision, revealing that current MWP solvers still have much room for improvement. This motivated us to
                                               present a comprehensive survey to deliver a clear and complete picture of automatic math problem solvers. In this survey, we emphasize on algebraic
                                               word problems, summarize their extracted features and proposed techniques to bridge the semantic gap, and compare their performance in the
                                               publicly accessible datasets. We also cover automatic solvers for other types of math problems such as geometric problems that require the
                                               understanding of diagrams. Finally, we identify several emerging research directions for the readers with interests in MWPs.

                                               Index Terms—math word problem, semantic parser, reasoning, survey, natural language processing, machine learning

                                                                                                                       ✦

                                         1    I NTRODUCTION                                                                                                 Semantic
                                         Designing an automatic solver for mathematical word problems                                                        Parsing
                                         (MWPs) has a long history dated back to the 1960s [1], [2],
                                         [3], and continues to attract intensive research attention. In the                                                 Feature
                                                                                                                                                          Engineering
                                         past three years, more than 40 publications on this topic have
                                         emerged in the premier venues of artificial intelligence. The
                                                                                                                                        Rule-based                          Deep Learning
                                         problem is particularly challenging because there remains a wide                                                   Statistical
                                                                                                                                        Matching            Learning        Reinforcement
                                         semantic gap to parse the human-readable words into machine-
                                                                                                                                                                              Learning
                                         understandable logics so as to facilitate quantitative reasoning.
                                         Hence, MWPs solvers are broadly considered as good test beds                                   1960-2010          2011-2017            2017-2019
                                         to evaluate the intelligence level of agents in terms of natural
                                                                                                                           Fig. 1. Technology evolving trend in solving MWPs.
                                         language understanding [4], [5] and the successful solving of
                                         MWPs would constitute a milestone towards general AI.
                                             We categorize the evolution of MWP solvers into three major
                                                                                                                           from problem statements into structured logic representations so
                                         stages according to the technologies behind them, as depicted
                                                                                                                           as to facilitate quantitative reasoning. It has regained considerable
                                         in Figure 1. In the first pioneering stage, roughly from the year
                                                                                                                           interests from the academic community, and a booming number
                                         1960 to 2010, systems such as STUDENT [1], DEDUCOM [6],
                                                                                                                           of methods have been proposed in the past years. These methods
                                         WORDPRO [7] and ROBUST [8], manually craft rules and
                                                                                                                           leveraged various strategies of feature engineering and statistical
                                         schemas for pattern matchings. Thereupon, these solvers heavily
                                                                                                                           learning for performance boosting. The authors of these methods
                                         rely on human interventions and can only resolve a limited number
                                                                                                                           also claimed promising results in their public or manually
                                         of scenarios that are defined in advance. Those early efforts
                                                                                                                           harvested datasets. In this paper, one of our tasks is to present a
                                         for automatic understanding of natural language mathematical
                                                                                                                           comprehensive review on the proposed methods in this stage. The
                                         problems have been thoroughly reviewed in [9]. We exclude
                                                                                                                           methods will be initially organized according to the sub-tasks of
                                         them from the scope of this survey paper and focus on the
                                                                                                                           MWPs which they were designed to solve, such as arithmetic word
                                         recent technology developments that have not been covered in
                                                                                                                           problem (in Section 2), equation set word problem (in Section 3)
                                         the previous survey [9].
                                                                                                                           and geometric word problem (in Section 5). We then examine
                                             In the second stage, MWP solvers made use of semantic
                                                                                                                           the proposed techniques in each sub-task with a clear technical
                                         parsing [10], [11], with the objective of mapping the sentences
                                                                                                                           organization and accountable experimental evaluations.
                                                                                                                               MWP solvers in the third stage were originated from an
                                         •   D. Zhang and L. Zhang are with the College of Computer Science
                                             and Technology, Zhejiang University, China. Emails: {zhangdongxi-
                                                                                                                           empirical work [12]. Its experimental results on a large-scale
                                             ang37,zglumg}@gmail.com;                                                      and diversified dataset showed that the status of MWP solvers
                                         •   L. Wang and H. T. Shen are with the Center for Future Media and               was not as optimistic as they claimed to be. In fact, the
                                             School of Computer Science and Engineering, University of Electronic          accuracies of many approaches dropped sharply and there is a
                                             Science and Technology of China. Emails: demolei@outlook.com;
                                             shenhengtao@hotmail.com                                                       great room for improvement in this research area. To design
                                         •   B. T. Dai is with School of Information Systems, Singapore Management         more accurate and robust solutions, the subsequent publications
                                             University. Email:btdai@smu.edu.sg                                            are forked into two directions. One is to continue refining
                                         •   Corresponding Author: Heng Tao Shen.
                                                                                                                           the technology of semantic parsing. For instance, Huang et al.

<!-- page 2 -->

2

proposed a new type of semantic representation to conduct fine-       2   A RITHMETIC W ORD P ROBLEM S OLVER
grained inference [13]. The other direction attempts to exploit the
                                                                      The arithmetic word problems are targeted for elementary
advantages of deep learning models, with the availability of large-
                                                                      school students. The input is the text description for the
scale training datasets. This is an emerging research direction
                                                                      math problem, represented in the form of a sequence of k
for MWP solvers and we observed multiple instances, including
                                                                      words hw0 , w1 , . . . , wk i. There are n quantities q1 , q2 , . . . , qn
Deep Neural Solver [14], Seq2SeqET [15], StackDecoder [16],
                                                                      mentioned in the text and an unknown variable x whose value is to
MathDQN [17], CASS [18], T-RNN [19]. These models represent
                                                                      be resolved. Our goal is to extract the relevant quantities and map
a new technology trend in the research topic of MWP solvers and
                                                                      this problem into an arithmetic expression E whose evaluation
will be paid special attention in the survey.
                                                                      value provides the solution to the problem. There are only four
    To sum up, we present a comprehensive survey to review            types of fundamental operators O = {+, −, ×, ÷} involved in the
the MWP solvers proposed in recent years. Researchers in the          expression E.
community can benefit from this survey in the following ways:             An example of arithmetic word problem is illustrated in
 1) We provide a wide coverage on the math word problems,             Figure 2. The relevant quantities to be extracted from the text
    including arithmetic word problem, equation set problem,          include 17, 7 and 80. The number of hours spent on the bike is
    geometry word problem and miscellaneous sub-tasks related         the unknown variable x. To solve the problem, we need to identify
    to automatic math solvers. The practitioners can easily           the correct operators between the quantities and their operation
    identify all relevant approaches for performance evaluations.     order such that we can obtain the final equation 17 + 7x = 80 or
    We observed that the unawareness of relevant competitors          expression x = (80 − 17) ÷ 7 and return 9 as the solution to this
    occurs occasionally in the past literature. We are positive       problem.
    that the availability of our survey can help avoid such
    unawareness.
 2) The solvers designed for arithmetic word problems (AWP)
    with only one unknown variable and equation set problems
    (ESP) with multiple unknown variables are often not differ-
    entiated by previous works. In fact, the methods proposed for
    ESP are more general and can be used to solve AWP. In this
    survey, we clearly identify the difference and organize them
    in separate sections.
 3) Feature engineering plays a vital role to bridge the gap
    of semantic parsing. Almost all MWP solvers state their
    strategies of crafting effective features, resulting in a very
    diversified group of features, and there is a lack of clear
    organization among these features. In this survey, we will be
    the first to summarize all these proposed features in Table 5.
                                                                      Fig. 2. An example of arithmetic word problem.
 4) As for the fairness on performance evaluations, ideally, there
    should be a benchmark dataset well accepted and widely
                                                                          In this section, we consider feature extraction as a black
    adopted by the MWP research community, just like Ima-
                                                                      box and focus on the high-level algorithms and models. The
    geNet [20] for visual object recognition and VQA [21], [22]
                                                                      details of feature extraction will be comprehensively present in
    for visual question answering. Unfortunately, we observed
                                                                      Section 4. We classify existing algebra word problem solvers into
    that many approaches tend to compile their own datasets
                                                                      three categories: rule-based, statistic-based, tree-based and deep
    to verify their superiorities, resulting in missing of relevant
                                                                      learning (DL)-based methods.
    competitors as mentioned above. Tables 2 and 3 integrate
    the results of the existing methods on all public datasets.
    After collecting the accuracies that have been reported in        2.1 Rule-based Methods
    the past literature, we observed many empty cells in the
                                                                      The early approaches to math word problems are rule-based
    table. Each empty cell refers to a missing experiment on a
                                                                      systems based on hand engineering. Published in 1985, WORD-
    particular algorithm and dataset. In this survey, we make our
                                                                      PRO [7] solves one-step arithmetic problems. It predefines four
    best efforts to fill the missing results by conducting a number
                                                                      types of schemas, including change-in, change-out, combine
    of additional experiments, that allow us to provide a more
                                                                      and compare. The problem text is transformed into a set of
    comprehensive comparison and explicit analysis.
                                                                      propositions and the answer is derived with simple reasoning
     The remainder of the paper is organized as follows. We           based on the propositions. Another system ROBUST, developed
first review the arithmetic word problem solvers in Section 2,        by Bakman [8], could understand free-format multi-step arithfollowed by equation set problem solvers in Section 3. Since          metic word problems. It further expands the change schema of
feature engineering deserves special attention, we summarize          WORDPRO [7] into six distinct categories. The problem text is
the extracted features as well as the associated pre-processing       split into sentences and each sentence is mapped to a proposition.
techniques in Section 4. The geometric word problem solvers are       Yun et al. also proposed to use schema for multi-step math
reviewed in Section 5. We also cover miscellaneous automatic          problem solving [23]. However, the implementation details are
solvers related to math problems in Section 6. We conclude the        not explicitly revealed. Since these systems have been out of date,
paper and point out several future directions in MWPs that are        we only provide such a brief overview to cover the representative
worth examination in the final section.                               ones. Readers can refer to [9] for a comprehensive survey of

<!-- page 3 -->

3

early rule-driven systems for automatic understanding of natural          datasets. Second, these methods are essentially based on a set
language math problems.                                                   of pre-defined templates, which are brittle and rigid. It will take
                                                                          great efforts to extend the templates to support other operators
2.2 Statistic-based Methods                                               like multiplication and division. It is also not robust to diversified
The statistic-based methods leverage traditional machine learning         datasets. In the following, we will introduce the tree-based
models to identify the entities, quantities and operators from the        solutions, which are widely adopted and become the mainproblem text and yield the numeric answer with simple logic               streaming solutions to arithmetic word problems.
inference procedure. The scheme of quantity entailment proposed
in [24] can be used to solve arithmetic problems with only one
                                                                          2.3 Tree-Based Methods
operator. It involves three types of classifiers to detect different
properties of the word problem. The quantity pair classifier is           The arithmetic expression can be naturally represented as a binary
trained to determine which pair of quantities would be used               tree structure such that the operators with higher priority are
to derive the answer. The operator classifier picks the operator          placed in the lower level and the root of the tree contains
op ∈ {+, −, ×, ÷} with the highest probability. The order classifier      the operator with the lowest priority. The idea of tree-based
is relevant only for problems involving subtraction or division           approaches [30], [31], [32], [17] is to transform the derivation
because the order of operands matters for these two types of              of the arithmetic expression to constructing an equivalent tree
operators. With the inferred expression, it is straightforward to         structure step by step in a bottom-up manner. One of the
calculate the numeric answer for the simple math problem.                 advantages is that there is no need for additional annotations such
     To solve math problems with multi-step arithmetic expression,        as equation template, tags or logic forms. Figure 3 shows two tree
the statistic-based methods require more advanced logic templates.        examples derived from the math word problem in Figure 2. One
This usually incurs additional overhead to annotate the text              is called expression tree that is used in [30], [32], [17] and the
problems and associate them with the introduced template. As              other is called equation tree [31]. These two types of trees are
an early attempt, ARIS [25] defines a logic template named                essentially equivalent and result in the same solution, except that
state that consists of a set of entities, their containers, attributes,   equation tree contains a node for the unknown variable x.
quantities and relations. For example, “Liz has 9 black kittens”
initializes the number of kitten (referring to an entity) with                                                                        =
black color (referring to an attribute) and belonging to Liz                                       ÷
(referring to a container). The solution splits the problem text
                                                                                                                              +                80
into fragments and tracks the update of the states by verb
categorization. More specifically, the verbs are classified into                             -            7

seven categories: observation, positive, negative, positive transfer,                                                   17            ×
negative transfer, construct and destroy. To train such a classifier,
                                                                                       80          17
we need to annotate each split fragment in the training dataset
                                                                                                                               7               x
with the associated verb category. Another drawback of ARIS
is that it only supports addition and subtraction. [26] follows a                       Expression Tree                        Equation Tree
similar processing logic to ARIS. It predefines a corpus of logic
representation named schema, inspired by [8]. The sentences in the        Fig. 3. Examples of expression tree and equation tree for Figure 2.
text problem are examined sequentially until the sentence matches
a schema, triggering an update operation to modify the number                 The overall algorithmic framework among the tree-based
associated with the entities.                                             approaches consists of two processing stages. In the first stage,
     Mitra et al. proposed a new logic template named formula [27].       the quantities are extracted from the text and form the bottom
Three types of formulas are defined, including part whole, change         level of the tree. The candidate trees that are syntactically valid,
and comparison, to solve problems with addition and subtraction           but with different structures and internal nodes, are enumerated.
operators. For example, the text problem “Dan grew 42 turnips             In the second stage, a scoring function is defined to pick the best
and 38 cantelopes. Jessica grew 47 turnips. How many turnips              matching candidate tree, which will be used to derive the final
did they grow in total?” is annotated with the part-whole template:       solution. A common strategy among these algorithms is to build
hwhole : x, parts : {42, 47}i. To solve a math problem, the first         a local classifier to determine the likelihood of an operator being
step connects the assertions to the formulas. In the second step,         selected as the internal node. Such local likelihood is taken into
the most probable formula is identified using the log-linear model        account in the global scoring function to determine the likelihood
with learned parameters and converted into an algebraic equation.         of the entire tree.
     Another type of annotation is introduced in [28], [29] to                Roy et al. [30] proposed the first algorithmic approach that
facilitate solving a math problem. A group of logic forms are             leverages the concept of expression tree to solve arithmetic
predefined and the problem text is converted into the logic form          word problems. Its first strategy to reduce the search space is
representation by certain mapping rules. For instance, the sentence       training a binary classifier to determine whether an extracted
“Fred picks 36 limes” will be transformed into verb(v1 , pick)            quantity is relevant or not. Only the relevant ones are used for
& nsubj(v1 , Fred) & dobj(v1 , n1 ) & head(n1 , lime) &                   tree construction and placed in the bottom level. The irrelevant
nummod(n1, 36). Finally, logic inference is performed on the              quantities are discarded. The tree construction procedure is
derived logic statements to obtain the answer.                            mapped to a collection of simple prediction problems, each
     To sum up, these statistical-based methods have two draw-            determining the lowest common ancestor operation between a
backs that limit their usability. First, it requires additional an-       pair of quantities mentioned in the problem. The global scoring
notation overhead that prevents them from handling large-scale            function for an enumerated tree takes into account two terms. The

<!-- page 4 -->

4

first one, denoted by φ(q), is the likelihood of quantity q being         edge classifier predicts the type of relationship between any pair of
irrelevant, i.e., q is not used in creating the expression tree. In the   quantity nodes. Given a valid unit dependency graph G generated
ideal case, all the irrelevant quantities are correctly predicted with    by the classifiers, its likelihood is defined as
high confidence, resulting in a large value for the sum of φ(q).                                        X                     X
The other term, denoted by φ(op), is the likelihood of selecting                    φ(G) =                           P(v) + λ    P(e)       (2)
                                                                                             v∈G∧LABEL(v)=rate              e∈G
op as the operator for an internal tree node. With these two factors,
Score(E) is formally defined as                                           In other words, we sum up the prediction probability for the
                                 X             X                          RATE nodes and all the edges. The new scoring function for an
             Score(E) = w1            φ(q) +        φ(op)           (1)
                                                                          expression tree extends Equation 1 by incorporating φ(G). Rules
                             q∈I (E)         op∈N
                                                                          are defined to enforce the rate consistence between an expression
where I (E) is the group of irrelevant quantities that are not            tree T and a candidate graph G. For example, if vi is the only node
included in expression E, and N refers to the set of internal             in the tree that is labeled RATE and it appears in the question,
tree nodes. To further reduce the tree enumeration space, beam            there should not exist a path from the leaf node to the root which
search is applied in [30]. To generate the next state T ′ from            only contains operators of addition and subtraction. Finally, the
the current partial tree, the algorithm avoids choosing all the           candidate graph G with the highest likelihood and rate-consistent
possible pairs of terms and determining their operator. Instead,          with T is used to calculate the total score of T .
only top-k candidates with the highest partial scores are retained.
Experimental results with k = 200 show that the strategy achieves
                                                                          2.4 DL-based Methods
a good balance between accuracy and running time. The service is
also published as a web tool [33] and it can respond promptly to a        In recent years, deep learning (DL) has witnessed great success
math word problem.                                                        in a wide spectrum of “smart” applications, such as visual
     ALGES [31] differs from [30] in two major ways. First, it            question answering [35], [36], video captioning [37], [38], [39],
adopts a more brutal-force manner to exploit all the possible             [40], personal interest inference [41], [42], [43] and smart
equation trees. More specifically, ALGES does not discard                 transportation [44]. The main advantage is that with sufficient
irrevalent quantities, but enumerates all the syntactically valid         amount of training data, DL is able to learn an effective
trees. Integer Linear Programming (ILP) is applied as it can help         feature representation in a data-driven manner without human
enforce the constraints such as syntactic validity, type consistence      intervention. It is not surprising to notice that several efforts have
and domain specific simplicity considerations. Consequently, its          been attempted to apply DL for math word problem solving.
computation cost is dozens of times higher than that in [30],             Deep Neural Solver (DNS) [14] is a pioneering work designed for
according to an efficiency evaluation in [17]. Second, its scoring        equation set problems, which will be introduced in more details
function is different from Equation 1. There is no need for the           in the next section. Following DNS, there have emerged multiple
term φ(q) because ALGES does not build a classifier to check              DL-based solvers for arithmetic word problems. Seq2SeqET [15]
the quantity relevance. Besides the monotonic aggregation of the          extended the idea of DNS by using expression tree as the output
likelihood from local operator classifiers, the scoring function          sequence. In other words, it applied seq2seq model to convert
incorporates a new term φ(P) = θT fp to assign a coherence score          the problem text into an expression tree, which can be viewed as
for the tree instance. Here, fP is the global feature extracted from      a template. Given the output of an expression tree or template,
a problem text P, and θ refers to the parameter vector.                   we can easily infer the numeric answer. To reduce the template
     The goal of [34] is also to build an equation tree by parsing the    space, equation normalization was proposed in Seq2SeqET so
problem text. It makes two assumptions that can simplify the tree         that duplicate representation of expression trees can be unified.
construction, but also limit its applicability. First, the final output   StackDecoder [16] is also based on seq2seq model. Its encoder
equation form is restricted to have at most two variables. Second,        extracts semantic meanings of quantities in the question text and
each quantity mentioned in the sentence can be used at most once          the decoder is equipped with a stack to facilitate tracking the
in the final equation. The tree construction procedure consists           semantic meanings of operands. T-RNN [19] can be viewed as
of a pipeline of predictors that identify irrelevant quantities,          an improvement of Seq2SeqET, in terms of quantity encoding,
recognize grounded variables, and generate the final equation tree.       template representation and tree construction. First, an effective
With customized feature selection and SVM based classifier, the           embedding network with Bi-LSTM and self attention is used
relevant quantities and variables are extracted and used as the leaf      to vectorize the quantities. Second, the detailed operators in
nodes of the equation tree. The tree is built in a bottom-up manner.      the templates are encapsulated to further reduce the number of
It is worth noting that to reduce the search space and simplify the       template space. For example, n1 + n2 , n1 − n2 , n1 × n2 , and
tree construction, only adjacent nodes are combined to generate           n1 ÷ n2 are mapped to the same template n1 hopin2. Third, a
their parent node.                                                        recursive neural network is applied to infer the unknown variables
     UnitDep [32] can be viewed as an extension work of [30] by           in the expression tree in a recursive manner.
the same authors. An important concept, named Unit Dependency                 Wang et al. made the first attempt of applying deep reGraph (UDG), is proposed to enhance the scoring function. The             inforcement learning to solve arithmetic word problems [17].
vertices in UDG consist of the extracted quantities. If the quantity      The motivation is that deep Q-network has witnessed success
correspond to a rate (e.g., 8 dollars per hour), the vertex is marked     in solving various problems with big search space such as
as RATE. There are six types of edge relations to be considered,          playing text-based games [45], information extraction [46], text
such as whether two quantities are associated with the same unit.         generation [47] and object detection in images [48]. To fit
Building the UDG requires additional annotation overhead as we            the math problem scenario, they formulate the expression tree
need to train two classifiers for the nodes and edges. The node           construction as a Markov Decision Process and propose the
classifier determines whether a node is associated with a rate. The       MathDQN that is customized from the general deep reinforcement

<!-- page 5 -->

5

learning framework. Technically, they tailor the definitions of                                             TABLE 1
states, actions, and reward functions which are key components in                       Statistics of arithmetic word problem datasets.
the reinforcement learning framework. By using a two-layer feed-
                                                                             Dataset      # problems     # single-op     # multi-op       operators O
forward neural network as the deep Q-network to approximate
                                                                              MA1             134            112             22             {+, −}
the Q-value function, the framework learns model parameters
                                                                               IXL            140            119             21             {+, −}
from the reward feedback of the environment. Compared to the                  MA2             121             96             25             {+, −}
aforementioned approaches, MathDQN iteratively picks the best                  AI2            395            327             68             {+, −}
operator for two selected quantities. This procedure can be viewed              IL            562            562              0           {+, −, ×, ÷}
as beam search with k = 1 when exploiting candidate expression                 CC             600             0             600           {+, −, ×, ÷}
                                                                            SingleEQ          508            390            118           {+, −, ×, ÷}
trees. Its deep Q-network acts as the operator classifier and                AllArith         831            634            197           {+, −, ×, ÷}
guides the model to select the most promising operator for tree             MAWPS-S          2,373          1,311          1,062          {+, −, ×, ÷}
construction.                                                               Dolphin-S        7,070           115           6,955          {+, −, ×, ÷}
                                                                            Math23K         23,162          3,131          20,031         {+, −, ×, ÷}

2.5 Dataset Repository and Performance Analysis
The accuracy of arithmetic word problems is evaluated on the              4) SingleEQ [31]. The dataset contains both single-step and
datasets that are manually harvested and annotated from online               multi-step arithmetic problems and is a mixture of probwebsites. These datasets are small-scale and contain hundreds                lems from a number of sources, including math-aids.com,
of math problems. In this subsection, we make a summary on                   k5learning.com, ixl.com and a subset of the data from
the datasets that have been used in the aforementioned papers.               AI2. Each problem involves operators of multiplication,
Moreover, we organize the performance results on these datasets              division, subtraction, and addition over non-negative rational
into one unified table. We also make our best efforts to conduct             numbers.
additional experiments. The new results are highlighted in blue           5) AllArith [32]. The dataset is a mixture of the data from
color. In this way, readers can easily identify the best performers          AI2, IL, CC and SingleEQ. All mentions of quantities are
in each dataset.                                                             normalized into digit representation. To capture how well the
                                                                             automatic solvers can distinguish between different problem
                                                                             types, near-duplicate problems (with over 80% match of
2.5.1 Datasets
                                                                             unigrams and bigrams) are removed. Finally, there remain
There have been a number of datasets collected for the arithmetic            831 math problems.
word problems. We present their descriptions in the following and         6) MAWPS [49] is another testbed for arithmetic word probsummarize the statistics of the datasets in Table 1.                         lems with one unknown variable in the question. Its objective
 1) AI2 [25]. There are 395 single-step or multi-step arithmetic             is to compile a dataset of varying complexity from different
    word problems for the third, fourth, and fifth graders. It               websites. Operationally, it combines the published word
    involves problems that can be solved with only addition                  problem datasets used in [25], [50], [31], [30]. There are
    and subtraction. The dataset is harvested from two websites:             2, 373 questions in the harvested dataset.
    math-aids.com and ixl.com and comprises three subsets:                7) Dolphin-S. This is a subset of Dolphin18K [12] which
    MA1 (from math-aids.com), IXL (from ixl.com) and                         originally contains 18, 460 problems and 5, 871 templates
    MA2 (from math-aids.com). Among them, IXL and MA2                        with one or multiple equations. The problems whose template
    are more challenging than MA1 because IXL contains                       is associated with only one problem are extracted as the
    more information gaps and MA2 includes more irrelevant                   dataset of Dolphin-S. It contains 115 problems with single
    information in its math problems.                                        operator and 6, 955 problems with multiple operators.
 2) IL [30]. The problems are collected from websites                     8) Math23K [14]. The dataset contains Chinese math word
    k5learning.com and dadsworksheets.com. The problems                      problems for elementary school students and is crawled
    that require background knowledge (e.g., “apple is fruit”                from multiple online education websites. Initially, 60, 000
    and “a week comprises 7 days”) are pruned. To improve the                problems with only one unknown variable are collected. The
    diversity, the problems are clustered by textual similarity.             equation templates are extracted in a rule-based manner. To
    For each cluster, at most 5 problems are retained. Finally, the          ensure high precision, a large number of problems that do
    dataset contains 562 single-step word problems with only                 not fit the rules are discarded. Finally, 23, 161 math problems
    one operator, including addition, subtraction, multiplication,           with 2, 187 templates remain.
    and division.
 3) CC [30]. The dataset is designed for mult-step math prob-            2.5.2 Performance Analysis
    lems. It contains 600 multi-step problems without irrelevant         Given the aforementioned datasets, we merge the experimental
    quantities, harvested from commoncoresheets.com. The                 results reported from previous works into one table. Such a unified
    dataset involves various combinations of four basic operators,       organization can facilitate readers in identifying the methods with
    including (a) addition followed by subtraction; (b) subtraction      superior performance in each dataset. As shown in Table 2, the
    followed by addition; (c) addition and multiplication; (d)           rows refer to the corpus of datasets and the columns are the
    addition and division; (e) subtraction and multiplication; and       statistic-based and tree-based methods. The cells are filled with the
    (f) subtraction and division. It is worth noting that this dataset   accuracies of these algorithms when solving math word problems
    does not incorporate irrelevant quantities in the problem text.      in different datasets. We conduct additional experiments to cover
    Hence, there is no need to apply the quantity relevance              all the cells by the tree-based solutions. These new experiment
    classifier for the algorithms containing this component.             results are highlighted in blue color. Those with missing value

<!-- page 6 -->

6

                                                                                TABLE 2
                                           Accuracy of statistic-based and tree-based methods in solving arithmetic problems.

                                                       AI2          IL            CC          SingleEQ       AllArith       Dolphin-S     MAWPS-S         Math23K
                    # problems                         395         562            600            508            831           7,070          2,373         23,162
                    operators O                       {+, −}   {+, −, ×, ÷}   {+, −, ×, ÷}   {+, −, ×, ÷}   {+, −, ×, ÷}   {+, −, ×, ÷}   {+, −, ×, ÷}   {+, −, ×, ÷}
                         ARIS [25]            2014     77.7          -              -             48             -              -              -              -
                        Schema [26]           2015    88.64          -              -              -             -              -              -              -
  Statistic-based
                        Formula [27]          2016    86.07          -              -              -             -              -              -              -
                    LogicForm [28], [29]      2016     84.8        80.1           53.5             -             -              -              -              -
                        ALGES [31]            2015     52.4        72.9            65             72            60.4            -              -              -
   Tree-based       ExpressionTree [30]       2015      72         73.9           45.2          66.38           79.4          26.11            -              -
                       UNITDEP [32]           2017     56.2        71.0           53.5          72.25           81.7          28.78            -              -
                       MathDQN [17]           2018     78.5        73.3           75.5          52.96          72.68          30.06          60.25            -
                      Seq2SeqET [15]          2018       -           -              -              -             -              -              -             66.7
    DL-based
                        T-RNN [19]            2019       -           -              -              -             -             39.1           66.8           66.9
                     StackDecoder [16]        2019       -           -              -              -             -              -              -             65.8

are indicated by “-” and it means that there was no experiment                        well in AI2 because this dataset only involves operators + and
conducted for the algorithm in the particular dataset. The main                       − and the unit dependency graph does not take effect. Moreover,
reason is that they require particular efforts on logic templates                     its proposed context feature poses a negative impact on the AI2
and annotations, which are very non-trivial and cumbersome for                        dataset. After removing this feature from the input vector fed to
experiment reproduction. There is no algorithm comparison for                         the classifier, the accuracy in AI2 increases from 56.2% to 74.7%,
the dataset Math23K because the problem text is in Chinese and                        but the result in CC drops from the current accuracy of 53.5% to
the feature extraction technologies proposed in the statistic-based                   47.3%. Such an observation implies the limitation of hand-crafted
and tree-based approaches are not applicable. From the results in                     features in UNITDEP. Among the three datasets AI2, IL and CC,
Table 2, we derive the following observations worth noting and                        MathDQN [17] achieves leading or comparable performance. In
provide reasonings to explain the results.                                            the CC dataset, which contains only multi-step problems and
    First, the statistic-based methods with advanced logic rep-                       is considered as the most challenging one, MathDQN yields
resentation, such as Schema [26], Formula [27] and Logic-                             remarkable improvement and boosts the accuracy from 65%
Form [28], [29], achieve dominating performance in the AI2                            (derived by ALGES) to 75.5%. This is because MathDQN models
dataset. Their superiority is primarily owned to the additional                       the tree construction as Markov Decision Process and leverage the
efforts on annotating the text problem with more advanced logic                       strengths of deep Q-network (DQN). By using a two-layer feedrepresentation. These annotations allow them to conduct fine-                         forward neural network as the deep Q-network to approximate the
grained reasoning. In contrast, ARIS [25] does not work as                            Q-value function, the framework learns model parameters from
good because it focuses on “change” schema of quantities and                          the reward feedback of the environment. Consequently, the RL
does not fully exploit other schemas like “compare” [26]. Since                       framework demonstrates higher generality and robustness than the
there are only hundreds of math problems in the datasets, it is                       other tree-based methods when handling complicated scenarios. In
feasible to make an exhaustive scan on the math problems and                          the IL dataset, its performance is not superior to ExpressionTree
manually define the templates to fit these datasets. For instance,                    as IL only contains one-step math problems. There is no need
all quantities and the main-goal are first identified by rules in                     for hierarchical tree construction and cannot expose the strength
LogicForm [28], [29] and explicitly associated with their role-                       of Markov Decision Process in MathDQN or the exhaustive
tags. Thus, with sufficient human intervention, the accuracy of                       enumeration strategy in ALGES.
statistic-baesd methods in AI2 can boost to 88.64%, much higher                            As to the datasets of SingleEQ and AllArith, UNITDEP is
than that of tree-based methods. Nevertheless, these statistic-based                  a winner in both datasets, owning to the effectiveness of the
methods are considered as brittle and rigid [12] and not scalable                     proposed unit dependency graph (UDG). In the math problems
to handle large and diversified datasets, primarily due to the heavy                  with operators {×, ÷}, the unit and rate are important clues
annotation cost to train an accurate mapping between the text and                     to determine the correct quantities and operators in the math
the logic representation.                                                             expression. The UDG poses constraints on unit compatibility to
    Second, the results of tree-based methods in AI2, IL and CC                       filter the false candidates in the expression tree construction. It
are collected from [17] where the same experimental setting of 3-                     can alleviate the brittleness of the unit extraction system, even
fold cross validation is applied. It is interesting to observe that                   though it requires additional annotation overhead in order to
ALGES [31], ExpressionTree [30] and UNITDEP [32] cannot                               induce UDGs.
perform equally well on the three datasets. ALGES works poorly                            Last but not the least, these experiments were conducted on
in AI2 because irrelevant quantities exist in its math problems                       small-scale datasets and their performances on larger and more
and ALGES is not trained with a classifier to get rid of them.                        diversified datasets remain unclear. Recently, Huang et al. have
However, it outperforms ExpressionTree and UNITDEP by a wide                          noticed the gap and released Dolphin18K [12] which contains
margin in the CC dataset because CC does not involve irrelevant                       18, 460 problems and 5, 871 templates with one or multiple
quantities. In addition, this dataset only contains multi-step math                   equations. The findings in [12] are astonishing. The accuracies
problems. ALGES exploits the whole search space to enumerate                          of existing approaches for equation set problems, which will be
all the possible trees, whereas ExpressionTree and ALGES use                          introduced in the next section, degrade sharply to less than 25%.
beam search for efficiency concern. UNITDEP does not work                             These methods cannot even perform better than a simple baseline

<!-- page 7 -->

7

that first uses text similarity to find the most similar text problem in   Since the objective is no longer to build an equation tree, a
the training dataset and then fills the number slots in its associated     meaning representation language called DOL is designed as the
equation template. Math23K is another large-scale dataset which            structural semantic representation of natural language text. The
contains Chinese math word problems. The results are shown in              core component is a semantic parser that transforms the textual
the last three columns of Table 2. We can see that T-RNN is                sentences into DOL trees. The parsing algorithm is based on
state-of-the-art method in the two largest datasets Dolphin-S and          context-free grammar (CFG) [52], [53], a popular mathematical
Math23K.                                                                   system for modeling constituent structure in natural languages.
                                                                           For every DOL node type, the lexicon and grammar rules are
3 E QUATION S ET S OLVER                                                   constructed in a semi-supervised manner. The association between
The equation set problems are much more challenging because                math-related concepts and their grammar rules is manually
they involve multiple unknown variables to resolve and require             constructed. Finally, the CFG parser is built on top of 9, 600
to formulate a set of equations to obtain the final solution. The          grammar rules. During the parsing, a score is calculated for each
aforementioned arithmetic math problem can be viewed as a                  DOL node and the derivation of the DOL trees with the highest
simplified variant of equation set problem with only one unknown           score is selected to obtain the answer via a reasoning module.
variable. Hence, the methods introduced in this section can also
be applied to solve the problems in Section 2.                             3.2 Similarity-Based Methods
    Figure 4 shows an example of equation set problem. There
                                                                           The work of [12] plays an important role in the research
are two unknown variables, including the acres of corn and
                                                                           line of automatic math problem solvers because it rectifies the
the acres of wheat, to be inferred from the text description.
                                                                           understanding of technology development in this area. It, for the
A standard solution to this problem is to use variables x and
                                                                           first time, examines the performance of previous approaches in a
y to represent the number of corn and wheat, respectively.
                                                                           large and diversified dataset and derives astonishing experimental
From the text understanding, we can formulate two equations
                                                                           findings. The methods that claimed to achieve an accuracy higher
42x + 30y = 18600 and x + y = 500. Finally, the values of x and
                                                                           than 70% in a small-scale and self-collected dataset exhibit very
y can be inferred.
                                                                           poor performance in the new dataset. In other words, none of the
    Compared to the arithmetic problem, the equation set problem
                                                                           methods proposed before [12] is really general and robust. Hence,
contains more numbers of unknown variables and numbers in the
                                                                           the authors reach a conclusion that the math word problems still
text, resulting in a much larger search space to enumerate valid
                                                                           have much room for improvement.
candidate equations. Hence, the methods designed for arithmetic
                                                                                A new baseline method based on text similarity, named SIM, is
problems can be hardly applied to solve equation set problems.
                                                                           proposed in [12]. In the first step, the problem text is converted into
For instance, the tree-based methods assume that the objective is
                                                                           a word vector whose values are the associated TF-IDF scores [54].
to construct a single tree to maximize a scoring function. They
                                                                           The similarity between two problems (one is the query problem
require substantial revision to adjust the objective to building
                                                                           to solve and the other is a candidate in the training dataset with
multiple trees which has exponentially higher search space. This
                                                                           known solutions) is calculated by the Jaccard similarity between
would be likely to degrade the performance. In the following, we
                                                                           their converted vectors. The problem with the highest similarity
will review the existing methods, categorize them into four groups
                                                                           score is identified and its equation template is used to help solve
from the technical perspective, and examine how they overcome
                                                                           the query math problem. In the second step, the unknown slots
the challenge.
                                                                           in the template are filled. With the availability of a large training
                                                                           dataset, the number filling is conducted in a simple and effective
                                                                           way. It finds an instance in the training dataset associated with
                                                                           the same target template and the minimum edit-distance to the
                                                                           query problem, and aligns the numbers in these two problems
                                                                           with ordered and one-to-one mapping. It is considered a failure if
                                                                           these two problems do not contain the same number of quantities.

                                                                           3.3 Template Based Methods
                                                                           There are two methods [50], [55] that pre-define a collection of
                                                                           equation set templates. Each template contains a set of number
                                                                           slots and unknown slots. The number slots are filled by the
                                                                           numbers extracted from the text and the unknown slots are aligned
                                                                           to the nouns. An example of template may look like
                                                                                                        u1 + u2 − n 1     =   0
                                                                                            n 2 × u1 + n 3 × u2 − n 4     =   0

Fig. 4. An example of equation set problem.                                where ni is a number slot and ui represents an unknown variable.
                                                                               To solve an equation set problem, these approaches first
                                                                           identify a candidate template from the corpus of pre-defined
3.1 Parsing-Based Methods                                                  templates. The next task is to fill the number slots and unknown
The work of [51] can be viewed as an extension of tree-based               slots with the information extracted from the text. Finally, the
approaches to solve a math problem with multiple equations.                instance with the highest probability is returned. This step often

<!-- page 8 -->

8

involves a scoring function or a rank-aware classifier such as          fragment represents a sub-tree rooted at an internal node. The
RankSVM [56]. A widely-adopted practice is to define the                main objective and challenge in [13] are learning an accurate
probability of each instance of derivation y based on the feature       mapping between textual information and template fragments.
representation x for a text problem and a parameter vector θ, as        For instance, a text piece “20% discount” can be mapped to
in [34], [50], [55]:                                                    a template fragment 1 − n1 with n1 = 0.2. Such mappings are
                                    eθ·φ(x,y)                           extracted in a semi-supervised way from training datasets and
                  p(y|x; θ) = P            θ·φ(x,y ′ )
                                                                        stored as part of the sketch for templates. The proposed solution
                                  y ′ ∈Y e                              to a math problem consists of two stages. First, RankSVM
With the optimal derivation instance yopt , we can obtain the final     model [56] is trained to select top-k templates. The features used
solution.                                                               for the training incorporate textual features, quantity features and
    The objective of the work from Kushman et al. [50] is to            solution features. It is worth noting that the proposed template
maximize the total probabilities of y that leads to the correct         fragment is applied in the feature selection for the classifier.
answer. The latent variables θ are learned by directly optimizing       The textual features preserve one dimension to indicate whether
the marginal data log-likelihood. More specifically, L-BFGS [57]        the problem text contains textual expressions in each template
is used to optimize the parameters. The search space is exponential     fragment. In the second stage, the alignment is conducted for the
to the number of slots because each number in the text can be           k templates and the one with the highest probability is used to
mapped to any number slot and the nouns are also candidates for         solve the problem. The features and rank-based classifier used to
the unknown slots. In practice, the search space is too huge to find    select the best alignment are similar to those used in the first
the optimal θ and beam search inference procedure is adopted            stage. Compared to the previous template-based methods, FGto prevent enumerating all the possible y leading to the correct        Expression also significantly reduces the search space because
answer. For the completion of each template, the next slot to be        only top-k templates are examined whereas previous methods
considered is selected according to a pre-defined canonicalized         align numbers for all the templates in the training dataset.
ordering and only top-k partial derivations are maintained.
    Zhou et al. proposed an enhanced algorithm for the template-
                                                                        3.4 DL-Based Methods
based learning framework [55]. First, they only consider assigning
the number slots with numbers extracted from the text. The              Deep Neural Solver (DNS) [14] is the first deep learning based
underlying logic is that when the number slots have been                algorithm that does not rely on hand-crafted features. This
processed, it would be an easy task to fill the unknown slots.          is a milestone contribution because all the previous methods
In this way, the hypothesis space can be significantly reduced.         (including MathDQN) require human intelligence to help extract
Second, the authors argue that the beam search used in [50] does        features that are effective. The deep model used in DNS is a
not exploit all the training samples, and its resulting model may be    typical sequence to sequence (seq2seq) model [61], [62], [63].
sub-optimal. To resolve the issue, the max-margin objective [58]        The words in the problem are vectorized into features through
is used to train the log-linear model. The training process is turned   word embedding techniques [64], [65]. In the encoding layer,
into a QP problem that can be efficiently solved with the constraint    GRU [66] is used as the Recurrent Neural Network (RNN)
generation algorithm [59].                                              to capture word dependency because compared to LSTM [67],
    Since the annotation of equation templates is expensive, a key      GRU has fewer parameters in the model and is less likely to
challenge to KAZB and ZDC is the lack of sufficient annotated           be over-fitting in small datasets. This seq2seq model translates
data. To resolve the issue, Upadhyay et al. attempted to exploit        math word problems to equation templates, followed by a number
the large number of algebra word problems that have been posted         mapping step to fill the slots in the equation with the quantities
and discussed in online forums [60]. These data are not explicitly      extracted from the text. To ensure that the output equations by
annotated with equation templates but their numeric answers are         the model are syntactically correct, five rules are pre-defined as
extracted with little or no manual effort. The goal of [60] is to       validity constraints. For example, if the ith character in the output
improve a strong solver trained by fully annotated data with a large    sequence is an operator in {+, −, ×, ÷}, then the model cannot
number of math problems with noisy and implicit supervision             result in c ∈ {+, −, ×, ÷, ), =} for the (i + 1)th character.
signals. The proposed MixedSP algorithm makes use of both                   To further improve the accuracy, DNS enhances the model
explicit and implicit supervised examples mixed at the training         in two ways. First, it builds a LSTM-based binary classification
stage and learns the parameters jointly. With the learned model to      model to determine whether a number is relevant. This is
formulate the mapping between an algebra word problem and an            similar to the relevance model trained in ExpressionTree [30]
equation template, the math problem solving strategy is similar to      and UNITDEP [32]. The difference is that DNS uses LSTM
KAZB and ZDC. All the templates in the training set have to be          as the classifier with unsupervised word-embedding features
exploited to find the best alignment strategy.                          whereas ExpressionTree and UNITDEP use SVM with hand-
    The aforementioned template-based methods suffer from two           crafted features. Second, the seq2seq model is integrated with
drawbacks [13]. First, the math concept is expressed as an entire       a similarity-based method [12] introduced in Section 3.2. Given
template and may fail to work well when the training instances          a pre-defined threshold, the similarity-based retrieval strategy is
are sparse. Second, the learning process relies on lexical and          selected as the solver if the maximal similarity score is higher
syntactic features such as the dependency path between two              than the threshold. Otherwise, the seq2seq model is used to
slots in a template. Such a huge and sparse feature space may           solve the problem. Another follow-up of DNS was proposed
play a negative impact on effective feature learning. Based on          recently in [68]. Instead of using GRU and LSTM, the math
these two arguments, FG-Expression [13] parses an equation              solver examines the performance of other seq2seq models when
template into fine-grained units, called template fragment. Each        applied in mapping the problem text to equation templates. In
template is represented in a tree structure as in Figure 3 and each     particular, two models including BiLSTM [67] and structured

<!-- page 9 -->

9

                                                                          TABLE 3
                                                     Statistics of datasets for equation set problems.

                                                                             # of problems
           Datasets       Proposed in   # of problems     # of templates     # of templates   # of single-eq problems   # of words   # of sentences
         ALG514           KAZB [50]           514                28             18.36                     91              1.62k          19.3k
        Dolphin1878       DOL [51]           1,878             1,183             1.59                     712             3.30k          41.4k
         DRAW1K          MixedSP [60]        1,000              232              4.31                     255             1.38k          13.8k
        Dolphin18K         SIM [12]         18,460             5,871             3.14                    8,333            49.9k          604k

self-attention [69], were examined respectively for the equation                    efforts. The procedure consists of four stages: removing
template classification task. Results show that both models achieve                 irrelevant problems, cleaning problem text, extracting gold
comparable performance. CASS [18] is an extension of seq2seq                        answers and constructing equation system annotations. The
model. It adjusts the output sequence generation process by                         harvested dataset is so far the largest one, with 18, 460
incorporating the copy and alignment mechanism. Reinforcement                       problems and 5, 871 equation templates. Since the dataset
learning (RL) technique is adopted and the model is trained using                   is collected from online forum, there could exist errors in
policy gradient. Results show that the model trained by RL is more                  the annotations and answers. The quality may not as high
accurate than using maximum likelihood estimation (MLE) as the                      as those crawled from professional websites or constructed
objective function.                                                                 by paid crowd workers. Nevertheless, the large volume and
                                                                                    high diversify make Dolphin18K a challenging dataset that is
3.5 Dataset Repository and Performance Analysis                                     useful to examine the generality and robustness of a MWP
                                                                                    solver. It has become a popular dataset as a number of MWP
Similar to the organization of Section 2, we summarize the dataset
                                                                                    solvers used it for experimental evaluation.
repository and performance analysis for the equation set solvers.
                                                                                 5) AQuA [49] is a large-scale dataset published by DeepMind.
3.5.1 Benchmark Datasets
                                                                                    The authors first collected 34,202 multi-choice math ques-
                                                                                    tions covering a broad range of topics and difficulty levels.
There have been four datasets specifically collected for the
                                                                                    The dataset is rather challenging because many problems are
equation set problems that involve multiple unknown variables.
                                                                                    from GMAT (Graduate Management Admission Test) and
We present their descriptions in the following and summarize the
                                                                                    GRE (General Test). In contrast, most of the aforementioned
statistics of the datasets in Table 3. We use ## of
                                                  of problems
                                                               to report
                                                     templates                      MWP datasets are targeted for elementary school students.
the average number of problems associated with each template.
                                                                                    Moreover, crowd workers are also involved in the dataset
We noticed that in each dataset, a small fraction of problems are
                                                                                    construction of AQuA, contributing 70,318 additional quesassociated with one unknown variable in the template. Thus, we
                                                                                    tions. In total, the dataset contains around 100, 000 annotated
also report the number of single-equation problems in each dataset.
                                                                                    math problems.
  1) ALG514 [50]. The dataset is crawled from Algebra.com,
      a crowd-sourced tutoring website. The problems are posted                3.5.2 Performance Analysis
      by students. The problems with information gap or require
      explicit background knowledge are discarded. Consequently,               The performances of the equation set solvers on the existing
      a set of 1024 questions is collected and cleaned by crowd-               datasets are reported in Table 4. From the experimental results,
      workers in Amazon Mechanical Turk. These problems are                    we derive the following observations and discussions.
      further filtered as the authors require each equation template               First, there are many empty cells in the table. In the ideal case,
      to appear for at least 6 times. Finally, 514 problems are left           the algorithms should be conducted on all the available benchmark
      in the dataset.                                                          datasets and compared with all the previous competitors. The
  2) Dolphin1878 [51]. Its math problems are crawled from two                  reasons are multi-fold, such as limitation of the implementation
      websites: albegra.com and answers.yahoo.com. For math                    (e.g., as Upadhyay stated in [60], they could not run ZDC on
      problems in answers.yahoo.com, the math equations and                    DRAW1K because ZDC can only handle limited types of equation
      answers are manually added by human annotators. Finally,                 systems), delayed release of the dataset (e.g., the Dolphin18K
      the dataset combined from the two sources contains 1, 878                dataset has not been released when the work of DNS is published)
      math problems with 1183 equation templates.                              or unfitness in certain scenarios (e.g., the experiments of FG-
  3) DRAW1K [70]. The authors of DRAW1K argued that                            Expression [13] were only conducted on Dolphin18K because
      Dolphin1878 has limited textual variations and lacks nar-                the authors considered that the previous datasets are not suitable
      rative. This motivated them to construct a new dataset that              due to their limitation in scalability and diversity). It is noticeable
      is diversified in both vocabularies and equation systems.                that such an incomplete picture brings difficulty to judge the
      With these two objectives, they constructed DRAW1K with                  performance and may miss certain insightful findings.
      exactly 1, 000 linear equation problems that are crawled and                 Second, ALG514 is the smallest dataset and also the most
      filtered from algebra.com.                                               widely adopted dataset for performance evaluation. Among the
  4) Dolphin18K [12]. The dataset is collected and rectified                   template-based methods, MixedSP outperforms KAZB and ZDC
      mainly from the math category of Yahoo! Answers1 . The                   because it benefits from the mined implicit supervision from an
      problems, equation system annotations, and answers are ex-               external source of additional 2, 000 samples. As reported in [60],
      tracted semi-automatically, with great intervention of human             if only the explicit dataset (i.e., the problems in ALG514) is used,
                                                                               its performance is slightly inferior to ZDC. A possible reason to
  1. https://answers.yahoo.com/                                                explain this is that ZDC uses a richer set of features based on POS

<!-- page 10 -->

10

                                                                      TABLE 4
                                           Accuracies of equation set problem solvers on existing datasets.

                                                                        ALG514       Dolphin1878      DRAW1K     Dolphin18K
                                      # of problems                       514           1,878          1,000       18,460
                                      # of templates                       28           1,183           232         5,871
                      Statistic-based         DOL [51]         2015                      60.2
                     Similarity-based         SIM [12]         2016       70.1            29              25.5      18.4
                                             KAZB [50]         2014       68.7                            43.2
                                              ZDC [55]         2015       79.7                                      17.9
                     Template-based
                                            MixedSP [60]       2016       83.0                            59.5
                                         FG-Expression [13]    2017                                                 28.4
                                              DNS [14]         2017       70.1           28.29            31        21.6
                        DL-based
                                             CASS [18]         2018       82.5           29.7              -        29.0

tags, coreference and dependency parses. In contrast, MixedSP               sufficient training data, the methodology can automatically learn
only uses features based on POS tags. It is also interesting to             the effective latent feature representation for the classification or
see that SIM and DNS obtain the same accuracy on ALG514.                    prediction tasks. Hence, it can help replace the manual feature
This is the dataset is too small to train an effective deep learning        engineering process, which is non-trivial and labor-intensive.
model. The reported accuracy of seq2seq model is only 16.1%                     In the area of automatic math problem solver, as reviewed
in ALG514. DNS is a hybrid approach that combines a seq2seq                 in the previous sections, the only DL-based approach without
model and similarity retrieval model. It means the deep learning            feature engineering is DSN [14]. It applies word embedding to
model does not take any effect when handling problems in                    vectorize the text information and encodes these vectors by GRU
ALG514.                                                                     network for automatic feature extraction. The limitation is that
    Finally, the datasets of Dolphin1878 and DRAW1K are                     a large amount of labeled training data is required to make the
released for the approaches of DOL and MixedSP, respectively.               model effective. Before the appearance of DSN, most of the math
In the experimental settings, simple baselines such as SIM based            problem solvers were designed with the availability of small-scale
on textual similarity or KAZB which is the earliest template-based          datasets. Thus, feature engineering plays an important role in these
method, are selected. It is not surprising to see that Dolphin1878          works to help achieve a high accuracy. In this section, we provide
and DRAW1K outperform their competitors by a large margin.                  a comprehensive review on the features engineering process in
Nevertheless, the research for equation set solvers has shifted to          the literature and show how they help bridge the gap between
proposing methods that can work well in a large and diversified             textual/visual information and the semantic/logical representation.
dataset such as Dolphin18K. We implemented our own version
of DNS and evaluated its performance on the large dataset.
Unfortunately, we did not observe a higher accuracy derived from            4.1 Preprocessing
DNS. The reasons could be two-fold. First, our implementation               Before we review the feature space defined in various MWP
may not be optimized and the model parameters may not be                    solvers, we first present the preliminary background on the prewell tuned. Second, there are thousands of templates in the                 processing steps that have been commonly adopted to facilitate
datasets, which may bring challenges for the classification task.           the subsequent feature extraction.
CASS further improved the accuracy on Dolphin18K to 29%,
verifying the effectiveness of their proposed copy and alignment            4.1.1 Syntactic Parsing
mechanism, as well as the optimization based on policy gradient.
                                                                            Syntactic parsing focuses on organizing the lexical units and
                                                                            their semantic dependency in a tree structure, which serves as
4   F EATURE E XTRACTION                                                    a useful resource for effective feature selection. Sorts of parsers
Before moving to the third class of math word problems (namely,             have been developed, among which the Stanford parser works
geometry problems), we take a detour to discuss feature extraction,         as the most comprehensive and widely-adopted one. It is a
which plays a vital component in all systems (except DSN)                   package consisting of different probabilistic natural language
discussed in sections 2 and 3. Effective feature construction, in           parsers. To be more specific, its neural-network parser [79] is a
an either supervised or semi-supervised manner, can significantly           transition-based dependency parser that uses high-order features
boost the accuracy. For instance, SIFT [71], [72] and other                 to achieve high speed and good accuracy; the Compositional
local descriptors [73], [74], [75] have been intensively used in            Vector Grammar parser [80] can be seen as factoring discrete
the domain of object recognition and image retrieval [76], [77],            and continuous parsing in one model; and the (English) Stanford
[78] for decades as they are invariant to scaling, orientation and          Dependencies representation [81] is an automatic system to
illumination changes. Consequently, a large amount of research              extract typed dependency parses from phrase structure parses,
efforts have been devoted to design effective features to facilitate        where a dependency parse represents dependencies between
ML tasks. Such a discipline was partially changed by the                    individual words and a phrase structure parse represents nesting of
emergence of deep learning. In the past years, deep learning                multi-word constituents. Besides Stanford parser, there exist other
has transformed the world of artificial intelligence, due to the            effective dependency parsers with their own traits. For example,
increasing processing power afforded by graphical processing                [82] presents an easy-fist parsing algorithm that iteratively selects
units (GPUs), the enormous amount of available data, and the                the best pair of neighbors in the tree structure to connect at each
development of more advanced algorithms. With well-annotated                parsing step.

<!-- page 11 -->

11

    Those parsers account in WMP solvers. For instance, the               identify its related MWP solvers, and provide necessary examples
neural-network parser [79] is adopted in [83] for coreference             to explain features that are not straightforward to figure out.
resolution, which is another pre-processing step for MWP solvers.
UnitDep [32] automatically generates features from a given                4.2.1 Quantity-related Features
math problem by analyzing its derived parser tree using the               The basic units in an arithmetic expression or an equation set
Compositional Vector Grammar parser [80]. Additionally, the               consist of quantities, unknown variables and operators. Hence, a
Stanford Dependencies representation [81] has been applied in             natural idea is to extract quantity-related features to help identify
multitple solvers. We observed its occurrence in Formula [27]             the relevant operands and their associated operators. As shown in
and ARIS [25] to extract attributes of entities (the subject, verb,       Table 5, a binary indicator to determine whether a quantity refers
object, preposition and temporal information), in KAZB [50]               to a rate is adopted in many solvers [30] [32] [17] [55] [60]. It
to generate part-of-speech tags, lematizations, and dependency            signals a strong connection between the quantity and operators
parses to compute features, and in ALGES [31] to obtain                   of {×, ÷}. The value of the quantity is also useful for operator
syntactic information used for grounding and feature computation.         classifier or quantity relevance classifier. For instance, a quantity
ExpressionTree [30] is an exceptional case without using Stanford         whose value is a real number between [0, 1] is likely to be
Parser. Instead, it uses the easy-fist parsing algorithm [82] to detect   associated with multiplication or division operators [55], [60]. It is
the verb associated with each quantity.                                   also observed that quantities in the text format of “one” or “two”
                                                                          are unlikely to be relevant with the solution [50] [55], [60], [13].
4.1.2 Coreference Resolution                                              Examples include “if one airplane averages 400 miles per hour,...”
Co-reference resolution involves the identification and clustering        and “the difference between two numbers is 36”.
of noun phrases mentions that refer to the same real-world entity.
                                                                          4.2.2 Context-related Features
The MWP solvers use it as a pre-processing step to ensure
the correct arithmetic operations or value update on the same             The information embedded in the text window centered at a
entity. [84] is an early deterministic approach which is driven           particular quantity can also provide important clues for solving
entirely by the syntactic and semantic compatibility learned from         math word problems. To differentiate two quantities both in
a large, unlabeled corpus. It allows proper and nominal mentions          the numeric format, we can leverage the word lemmas, part of
to only corefer with antecedents that have the same head, but             speech (POS) tags and dependence types within the window as
pronominal mentions to corefer with any antecedent. On top                the features. In this manner, quantities associated with the same
of [84], Raghunathan et al. [85] proposed an architecture based on        operators would to likely to share similar context information. A
tiers of deterministic coreference models. The tiers are processed        trivial trick used in [30] [32] [17] is to examine whether there
from the highest to the lowest precision and the entity output of         exists comparative adverbs. For example, terms “more”, “less”
a tier is forwarded to the next tier for further processing. [86]         and “than” indicate operators of {+, −}.
is another model that integrates a collection of deterministic co-
                                                                          4.2.3 Quantity-pair Features
reference resolution models. Targeting at exploring rich feature
space, [87] proposed a simple classification model for coreference        The relationship between two quantities is helpful to determine
resolution with a well-designed set of features. NECo is proposed         their associated operator. A straightforward example is that if two
in [88] and capable of solving both named entity linking and              quantities are associated with the same unit, they can be applied
co-reference resolution jointly.                                          with addition and subtraction [30] [32] [17] [55]. If one quantity
     As to applying coreference resolvers in MWP sovers, the              is related to a rate and the other is associated with a unit that
Illinois Coreference Resolver [87] [89] is used in [24] to identify       is part of the rate, their operator is likely to be multiplication or
pronoun referents and facilitate semantic labeling. Alternatively, a      division [30] [31] [32] [17].
rule function Coref(A, B), which is true when A and B represent                Numeric relation and context similarity are two types of
the same entity, is derived in [83] as a component of the declarative     quantity-pair features proposed in [55] [60]. The former obtains
rules to determine the math operators. Given a pair of sentences,         two sets of nouns located within the same sentence as the two
each containing a quantity, ZDC [55] takes into account the               quantities and sorts them by the distance in the dependency tree.
existence of coreference relationship between these two sentences         Then, a scoring function is defined to measure the similarity
for feature exploitation. Meanwhile, ARIS [25] adopts the [85]            between these two sorted noun lists. Higher similarity implies that
for coreference resolution and uses the predicted coreference             the two quantities are more likely to be connected by addition
relationships to replace pronouns with their coreferenent links.          or subtraction operators. The latter extracts features for equation
                                                                          template classifier. It is observed that the contextual information
                                                                          between two numbers is similar, they are likely to be located
4.2 Common Features                                                       within in a template with symmetric number slots. For example,
There have been various types of features proposed in the past            given a template n1 × u1 + n2 × u2 , “n1 ” and “n2 ” are symmetric.
literature. We separate them into common features and unique              The context similarity is measured by the Jaccard similarity on
features, according to the number of solvers that have adopted            two sets of words among the context windows. Given a problem
a particular type of feature. The unique features were proposed           text “A plum costs 2 dollars and a peach costs 1 dollars”, “2” and
once and not reused in another work, implying that their effect           “1” are two quantities with similar context.
could be limited. The common features are considered to be more                Two types of quantity-pair features were both adopted in the
general and effective, and they are the focus of this survey.             template-based solutions to equation set problems [50] [55]. The
     In Table 5, we categorize the common features according to           first type is the dependency path between a pair of quantities. Their
their syntactic sources for feature extraction, such as quantities,       similarity may be helpful to determine the corresponding positions
questions, verbs, etc. For each type of proposed feature, we              (or number slots) in the equation template. For example, given

<!-- page 12 -->

12

                                                                      TABLE 5
                                                                   Common Features.

Feature Type       Description                                 Used In                    Remark
                   Whether the quantity refers to a rate       [30] [32] [17] [55] [60]   For “each ride cost 5 tickets”, the quantity “5” is a rate
Quantity-related
                   Is between 0 and 1                          [55] [60]
Features
                   Is equal to one or two                      [50] [55] [60] [13]
                   Word lemma                                  [50] [55] [60]             For “Connie has 41.0 red markers.”, the word lemmas around the
Context-related                                                                           quantity “41.0” are {Connie, have, red, marker}.
Features           POS tags                                    [32] [50] [55] [60] [24]   For “A chef needs to cook 16.0 potatoes.”, the POS tags within
                                                                                          a window of size 2 centered at the quantity “16.0” are {TO, VB,
                                                                                          NNS}.
                   Dependence type                             [50] [55] [60]             For “Ned bought 14.0 boxes of chocolates candy.”, we can detect
                                                                                          multiple dependencies within the window of size 2 around the
                                                                                          “14.0”: (boxes, 14.0) → (num), (boxes, of)→ (prep), (bought,
                                                                                          Ned) → (nsubj). The dependence root is “bought”.
                   Comparative adverbs                         [30] [32] [17]             For “If she drank 25 of them and then bought 30 more.”, “more”
                                                                                          is a comparative term in the window of quantity “30”.
                   Whether both quantities have the same       [30] [32] [17] [55]        For “Student tickets cost 4 dollars and general admission tickets
                   unit                                                                   cost 6 dollars”, quantities “4” and “6” have the same unit.
                   If one quantity is related to a rate and    [30] [31] [32] [17]        For “each box has 9 pieces” and “Paul bought 6 boxes of chocolate
Quantity-pair
                   the other is associated with a unit that                               candy”, “9” is related to a rate ( i.e., pieces/box) and “6” is
Features
                   is part of the rate                                                    associated to the unit “box”.
                   Numeric relation of two quantities          [55] [60]                  For each quantity, the nouns around it are extracted and sorted by
                                                                                          the distance in the dependency tree. Then, a scoring function is
                                                                                          defined on the two sorted lists to measure the numeric relation.
                   Context similarity between two quanti-      [55] [60]                  The context is represented by the set of words around the quantity.
                   ties
                   Dependency path between two quanti-         [50] [55]                  For “2 footballs and 3 soccer balls cost 220 dollars”, the
                   ties.                                                                  dependency path for the quantity pair (2, 3) is num(footballs,2)
                                                                                          – conj(footballs, balls) – num(balls, 3).
                   Whether both quantities appear in the       [50] [55]
                   same sentence
                   Whether the value of the first quantity     [30] [32] [17] [50]
                   is greater than the other                   [55] [60]
                   Whether the unit or related noun phrase     [24] [30] [31] [32] [17]
                   of a quantity appears in the question       [50]
                   Whether the unit or related noun phrase     [30] [32] [17]             For the question “How many apples are left in the box?” and a
Question-related
                   of a quantity has the highest number of                                quantity 77 that appears in “77 apples in a box”, there are two
Features
                   match tokens with the question text                                    matching tokens (”apples” and “box”).
                   Number of quantities which happen to        [30] [32] [17]             For “Rose have 9 apples and 12 erasers. ... 3 friends. How many
                   have the maximum number of matching                                    apples dose each friend get?”, the number of matching tokens for
                   tokens with the question                                               quantities 9, 12 and 3 is 1, 0 and 1. Hence, there are two quantities
                                                                                          with the maximum matching token number.
                   Whether any component of the rate is        [30] [32] [17]             Given a question “How many blocks does George have?” and a
                   present in the question                                                quantity 6 associated with rate “blocks/box”, the feature indicator
                                                                                          is set to 1 since block appears in the question.
                   Whether the question contains terms         [30] [32] [17]
                   like “each” or “per”
                   Whether     the    question      contains   [30] [32] [17]
                   comparison-related terms like “more”
                   or “less”
                   Whether the question contains terms         [50] [55] [60] [13]        It implies that the solution is positive.
                   like “how many”
                   Dependent verb of a quantity                [30] [31] [32] [17]        the verb closest to the quantity in the dependency tree
Verb-related       Distance vector between the dependent       [25] [28] [31]
Features           verb and a small collection of pre-
                   defined verbs that are useful for
                   arithmetic operator classification
                   Whether two quantities have the same        [30] [32] [17]             For “In the first round she scored 40 points and in the second
                   dependent verbs                                                        round she scored 50 points”, the quantities “40” and “50” both
                                                                                          have the same verb “scored”. Note that “scored” appeared twice
                                                                                          in the sentence.
                   Whether both dependent verbs refer to       [30] [32] [17]             For “She baked 4 cupcakes and 29 cookies.”, the quantities “4” and
                   the same verb mention                                                  “29” both shared the verb “baked”. Note that “baked” appeared
                                                                                          only once in the sentence.
                   Number of quantities mentioned in text      [30] [32] [17]
                   Unigrams and bigrams of sentences in        [24] [50]
Global Features
                   the problem text

<!-- page 13 -->

13

a sentence “2 footballs and 3 soccer balls cost 220 dollars”, the       proposed in [91] to generate qualitative spatial descriptions from
dependency paths between two quantity pairs (2, 220) and (3, 220)       line diagrams. After that, the visual elements can be formulated
are identical, implying that 2 and 3 refer to similar types of number   through a two-level representation architecture. This work was
slots in the template. The other feature is whether two quantities      also applied to the repetition and symmetry detection model in
appear in the same sentence. If so, they are likely to appear in        MAGI [92]. Inspired by human cognitive process of reading
the same equation of the template. Finally, a popular quantity-pair     juxtaposition diagrams, MAGI detects repetition by aligning visual
feature used in [30] [32] [17] [50] [55] [60] examines whether          and conceptual relational structure to analyze repetition-based
the value of one quantity is greater than the other, which is helpful   diagrams.
to determine the correct operands for subtraction operator.                 The problem of rectangle and parallelogram detection in
                                                                        diagram understanding has also received a considerable amount
4.2.4 Question-related Features                                         of interest. The proposed techniques fall into two main categories,
Distinguishing features can also be derived from questions. It is       either based on primitive or Hough transform [93]. The primitivestraightforward to figure out that the unknown variable can be          based methods combine line segments or curves to form possible
inferred from the question and if a quantity whose unit appears         edges of a quadrangle. For examples, Lin and Nevatia [94] proin the question, this quantity is likely to be relevant. The remain     posed the approach of parallelogram detection from a single aerial
question-related features presented in Table 5 were proposed by         image by linear feature extraction and formation of hypothesis
Roy et al. [30], [32] and followed by MathDQN [17]. Their               following certain geometric constraints. Similarly, Lagunovsky
feature design leverages the number of matching tokens between          and Ablameyko [95] studied the problem of rectangular detection
the related noun phrase of a quantity and the question text.            based on line primitives. As to the Hough transform based
The quantities with the highest number of matching tokens are           techniques, [96] presented an approach for automatic rectangular
considered as useful clues. They also check whether the question        particle detection in cryo-electron microscopy through Hough
contains rate indicators such as “each” and “per”, or comparison        transform, but this method can only work well when all rectangles
indicators such as “more” or “less”. The former is related to {×, ÷}    have the same dimensions and the dimensions must be aware in
and the latter is related to {+, −}. Moreover, if the question text     advance. Jung et.al. [97] proposed a window Hough transform
contains “how many”, it implies that the solution is a positive         algorithm to tackle the problem of rectangle detection with varying
number.                                                                 dimensions and orientations.
                                                                            Geometry theorem proving (GTP) [98], [99] was initially
4.2.5 Verb-related Features                                             viewed as an artificial intelligence problem that was expected
Verbs are important indicators for correct operator determination.      to be easily tackled by machines. The difficulties of solving
For example, “lose” is a verb indicating quantity loss for an entity    GTP problems lie in the visual reasoning in geometry and the
and related to the subtraction operator. Given a quantity, we call      generation of elegant and concise geometry proofs. Moreover,
the verb closest to it in the dependency tree as its dependent          completing the proof requires the ingenuity and insights to the
verb. [30] [31] [32] [17] directly use dependent verb as one            problem. The first automated GTP was developed by Gelernter
of the features. Another widely-adopted verb-related feature is a       [98], which used the diagram as pruning heuristic. The system
vector capturing the distance between the dependent verb and a          rejects geometry goals that fail to satisfy the diagram. Whereas
small pre-defined collection of verbs that are found to be useful in    the limitation of the method is the true sub-goal may be pruned
categorizing arithmetic operations. Again, the remaining features       erroneously due to the insufficient precise arithmetic applied to
come from the works [30], [32], [17]. The features indicate             the diagram. Fleuriot et. al. [99] studied Newton’s geometric
whether two quantities have the same dependent verbs or whether         reasoning procedures in his work Principia and presented theorem
their dependent verbs refer to the same verb mention. As we can         prover Isabelle to formalize and generate the style of reasoning
see from the examples in Table 5, the difference between these          performed by Newton. By combining the existing geometry
two types of features is the occurrence number of the dependent         theorem proving techniques and the concepts of Nonstandard
verb in the sentence.                                                   Analysis, the prover Isabelle can produce proofs of lemmas and
                                                                        theorem in Principia. Readers can refer to the book chapter [99]
4.2.6 Global Features                                                   for the survey of early development of GTP.
There are certain types of global features in the document-level            In this survey, we are more interested to examine the math
proposed by existing solvers. [30], [32], [17] use the number of        problems that are required to consider visual diagram and textual
quantities in the problem text as part of feature space. Unigrams       mentions simultaneously. As illustrated in Figure 5, a typical
and bigrams are also applied in [24] [50]. They may play certain        geometry word problem contains text descriptions or attribute
effect in determining the quantities and their order. Note that the     values of geometric objects. The visual diagram may contain
unigrams and bigrams are defined in the word level rather than the      essential information that are absent from the text. For instance,
character level.                                                        points O, B and C are located on the same line segment
                                                                        and there is a circle passing points A, B, C and D. To well
                                                                        solve geometry word problems, three main challenges need to
5 G EOMETRIC W ORD P ROBLEM (GWP) S OLVER                               be tackled: 1) diagram parsing requires the detection of visual
Geometry solvers have been studied for a long history. Visual di-       mentions, geometric characteristics, the spatial information and
agram understanding is a sub-domain that has attracted significant      the co-reference with text; 2) deriving visual semantics which
attention. As an early work for understanding line drawings, [90]       refer to the textual information related to visual analogue involves
presented an efficient characteristic pattern detection method by       the semantic and syntactic interpretation to the text; and 3) the
scanning the distribution of black pixels and generating feature        inherent ambiguities lie in the task of mapping visual mentions in
points graph. A structure mapping engine named GeoRep was               the diagram to the concepts in real world.

<!-- page 14 -->

14

                                                                        to represent the key information of the text and diagram as well as
                                                                        the confidence scores, and 2) addressing the optimization problem
                                                                        by aligning the satisfiability of the derived logical expression
                                              C                         in a numerical method that requires manually defining indicator
                                                                        function for each predicate. It is noticeable that G-ALINGER
                                      x
                                                                        is applied in GEOS [104] for primitive detection. Despite the
                              B           y
                                                                        superiority of automated solving process, the performance of
                          o       A               D                     the system would be undermined if the answer choices are
                                                                        unavailable in a geometry problem and the deductive reasoning
                                                                        based on geometric axiom is not used in this method. A subsequent
                                                                        improver of GEOS is presented in [108]. It harvests an axiomatic
                                                                        knowledge from 20 publicly available math textbooks and builds
                                                                        a more powerful reasoning engine that leverages the structured
                                                                        axiomatic knowledge for logical inference.
                                                                            GeoShader [109], as the first tool to automatically handle
                                                                        geometry problem with shaded area, presents an interesting
                                                                        reasoning technique based on analysis hypergraph. The nodes
                                                                        in the graph represent intermediate facts extracted from the
                                                                        diagram and the directed edges indicate the relationship of
                                                                        deductibility between two facts. The calculation of the shaded
                                                                        area is represented as the target node in the graph and the problem
                                                                        is formulated as finding a path in the hypergraph that can reach
                                                                        the target node.
Fig. 5. An example of geometric problem.

                                                                        6   M ISCELLANEOUS M ATH TASKS
5.1 Text-Aligned Diagram Understanding                                  6.1 Word Problems in Related Domains
The very early computer program, BEATRIX [100], [101], parses           Apart from geometric problems, there are also assorted variants
the English text and diagram components of the elementary               of math problems that AI system focuses on. Aristo [110] is
physics problems together by establishing the coreference between       able to solve non-diagram multiple-choice questions through
the text and diagram. Watanabe et al. proposed a framework              five parallel solvers, one for pure text, two for statistic and
to combine layout information and natural language to analyze           two for inference. Finally, the combiner of Aristo outputs a
the pictorial book of flora diagrams [102]. An overview of the          comprehensive score of each option based on scores from
research on integration of visual and linguistic information was        the five solvers. A similar work on multiple-choice questions
provided in the survey paper by Srihar [103]. However, these            is [111], which takes Wikipedia as a knowledge base. After
early approaches rely on written rules or manual regulations,           ranking and filtering relevant pages retrieved from Wikipedia,
i.e., the visual elements needed to be recognized with human            it presents a new scoring function to pick the best answer
intervention and their performances were usually dependent on           from the candidates. Another vairant is targeted at solving IQ
specified diagrams.                                                     test and a noticeable number of computer models have been
     G-ALINGER [104] is an algorithmic work that addresses              proposed in [112], [113]. Taking [113] for example, it proposed
the geometry understanding and text understanding simultane-            a framework for solving verbal IQ questions, which classifies
ously. To detect primitives from a geometric diagram, Hough             questions into several categories and each group of questions are
transform [105] is first applied to initialize lines and circles        solved by a specific solver respectively. Furthermore, logic puzzles
segments. An objective function that incorporates pixel coverage,       are addressed in [114] by transforming robust natural language
visual coherence and textual-visual alignment. The function is          to precise semantics. For other forms of math problems, [115]
sub-modular and a greedy algorithm is designed to pick the              solves probability problems automatically by a two-step approach,
primitive with the maximum gain in each iteration. The algorithm        namely first formulating questions in a declarative language and
stops when no positive gain can be obtained according to the            then computing the answer through a solver implemented in
objective function. In [106], the problem of visual understanding       ProbLog [116]. And algebraic word problems are solved by
is addressed in the context of science diagrams. The objective is to    generating answer rationales written in natural language in [117]
identify the graphic representation for the visual entities and their   through a sequence-to-sequence model.
relations such as temporal transitions, phase transformations and
inter object dependencies. An LSTM-based network is proposed
                                                                        6.2 Math Problem Solver in Other Languages
for syntactic parsing of diagrams and learns the graphic structure.
                                                                        Solving math word problems in other languages also attracts
                                                                        research attention. Yu et al. addressed the equation set problem
5.2 GWP Solvers                                                         solver in Chinese [118], [119]. Syntax-semantics (S2 ) model was
GEOS [107] can be considered as the first work to tackle                proposed to extract quantity relations from a given problem.
a complete geometric word problem as shown in Figure 5.                 Each model contains information about keyword structure, pattern
The method consists of two main steps: 1) parsing text and              of POS and quantity relation. Compared with solutions that
diagram respectively by generating a piece of logical expression        map sentences into pre-defined templates, the works show that

<!-- page 15 -->

15

they can use fewer number of models in the semantic parsing.           and conducted accountable experimental analysis. Moreover, we
The experiments were conducted on a very small-scale dataset           took a close examination on the subject of feature engineering
with 104 problems. Recently, there has been the first attempt          proposed for MWP solvers and summarized the diversified
to solve Arabic arithmetic word problems [120]. Its test dataset       proposal of syntactic features.
was collected by translating the AI2 dataset [25] from English             Overall speaking, the current status of MWP solvers still has
to Arabic. The proposed techniques also rely on the verb               great room for improvement. There is no doubt that the topic
categorization, similar to those proposed in [25], except that         would continue to attract more and more research attention in the
customization for the Arabic language needs to be made for             next few years, especially after the public release of large-scale
the tasks of syntactic parser and named entity recognition. To         datasets such as Dolphin18K and Math23K. In the following, we
conclude, the math word problem solvers in other languages than        present a number of possible future directions that may be of
English are still at a very early stage. The datasets used are         interest to the community.
neither large-scale nor challenging and the proposed techniques            Firstly, DNS [14] was the first attempt that used deep learning
are obsolete. This research area has great room for improvement        models in MWP solvers so as to avoid non-trivial feature
and calls for more efforts to be involved.                             engineering. This work shed light on the feasibility of designing
                                                                       end-to-end models to enhance the accuracy and reduce human
6.3 Math Problem Generator                                             intervention. We observed that there have been a number of
                                                                       publications following this direction. For example, T-RNN is a
We also review automatic math word problem generators that
                                                                       recent work which uses Bi-LSTM and self-attention to generate
can efficiently produce a large, diverse and configurable corpus
                                                                       quantity representation and applies recursive neural networks to
of question-answer database. The topics covered in this survey
                                                                       infer the unknown variables in the expression tree.
include algebra word problems with basic operators {+, −, ×, ÷}
                                                                           Secondly, aligning visual understanding with text mention
and geometry problems.
                                                                       is an emerging direction that is particularly important to solve
    In [121], Wang et al. leveraged the concept of expression
                                                                       geometry word problems. However, this challenging problem has
tree to generate a math word problem. The tree structure can
                                                                       only been evaluated in self-collected and small-scale datasets,
provide the skeleton of the story, and meanwhile allow the story
                                                                       similar to those early efforts on evaluating the accuracy of solving
to be constructed recursively from the sub-stories. Each sub-story
                                                                       algebra word problem. There is a chance that these proposed
can be seen as a text template with value slots to be filled.
                                                                       aligning methods fail to work well in a large and diversified
These sub-stories will be concatenated into an entire narrative.
                                                                       dataset. Hence, it calls for a new round of evaluation for generality
Different from [121], the work of [122] rewrites a given math
                                                                       and robustness with a better benchmark dataset for geometry
word problem to fit a particular theme such as Star War. In
                                                                       problems.
this way, students may stay more engaged with their homework
                                                                           Thirdly, interpretability plays a key role in measuring the
assignments. The candidate are scored with the coherence in
                                                                       usability of MWP solvers in the application of online tutoring,
multiple factors (e.g., syntactic, semantic and thematic). [123]
                                                                       but may pose new challenges for the deep learning based
generates math word problems that match the personal interest
                                                                       solvers [113]. For instance, AlphaGo [129] and AlphaZero [130]
of students. The generator uses Answer Set Programming [124],
                                                                       have achieved astonishing superiority over human players, but
in which programs are composed of facts and rules in a first-order
                                                                       their near-optimal actions could be difficult for human to interpret.
logic representation, to satisfy a collection of pedagogical and
                                                                       Similarly, for MWP solvers, domain knowledge and reasoning
narrative requirements. Its objective is to produce coherent and
                                                                       capability are useful and they are friendly for interpretation. It
personalized story problems that meet pedagogical requirements.
                                                                       may be interesting to combine the merits of DL models, domain
    In the branch of geometry problem generator, GeoTutor [125],
                                                                       knowledge and reasoning capability to develop more powerful
[126] is designed to generate geometry proof problems for high
                                                                       MWP solvers.
school students. The input contains a figure and a set of geometry
                                                                           Last but not the least, solving math word problems in English
axioms. The output is a pair (I, G), where I refers to the
                                                                       plays a dominating role in the literature. We only observed a
assumptions for the figure and goals in G are sets of explicit facts
                                                                       very rare number of math solvers proposed to cope with other
to be inferred. Singhal et al. also tackled the automated generation
                                                                       languages. This research topic may grow into a direction with
of geometry questions for high school students [127], [128]. Its
                                                                       significant impact. To our knowledge, many companies in China
input interface allows users to select geometric objects, concepts
                                                                       have harvested an enormous number of word problems in K12
and theorems. Compared with [125], [126], its geometric figure
                                                                       education. As reported in 20152, Zuoyebang, a spin off from
is generated by the algorithm rather than specified by the user.
                                                                       Baidu, has collected 950 million questions and solutions in its
Based on the figure, the next step of generating facts and solutions
                                                                       database. When coupled with deep learning models, this is an
is similar to that in [125], [126]. It requires pre-knowledge on
                                                                       area with immense imagination and exciting achievements can be
axioms and theorems and results in the formation capturing the
                                                                       expected.
relationships between its objects.

                                                                       R EFERENCES
7 C ONCLUSIONS AND F UTURE D IRECTIONS
                                                                       [1]   D. Bobrow, “Natural language input for a computer problem solving
In this paper, we present a comprehensive survey to review the               system,” in Semantic information processing, M. Minsky, Ed. MIT
development of math word problem solvers in recent years. The                Press, 1964, pp. 146–226.
topics discussed in this survey cover arithmetic word problems,        [2]   E. A. Feigenbaum and J. Feldman, Computers and Thought. New
                                                                             York, NY, USA: McGraw-Hill, Inc., 1963.
equation set problems, geometry word problems and miscellaneous others related to math. We compared the techniques               2. http://www.marketing-interactive.com/baidus-zuoyebang-attractsproposed for each math task, provided a rational categorization,       outside-investors/

<!-- page 16 -->

16

[3]    E. Charniak, “Computer solution of calculus word problems,” in IJCAI,      [31]   R. Koncel-Kedziorski, H. Hajishirzi, A. Sabharwal, O. Etzioni, and
       1969, pp. 303–316.                                                                S. D. Ang, “Parsing algebraic word problems into equations,” TACL,
[4]    P. Clark, “Elementary school science and math tests as a driver for AI:           vol. 3, pp. 585–597, 2015.
       take the aristo challenge!” in AAAI, 2015, pp. 4019–4021.                  [32]   S. Roy and D. Roth, “Unit dependency graph and its application to
[5]    P. Clark and O. Etzioni, “My computer is an honor student - but how               arithmetic word problem solving,” in AAAI. AAAI Press, 2017, pp.
       intelligent is it? standardized tests as a measure of AI,” AI Magazine,           3082–3088.
       vol. 37, no. 1, pp. 5–12, 2016.                                            [33]   ——, “Illinois math solver: Math reasoning on the web,” in NAACL,
[6]    J. R. Slagle, “Experiments with a deductive question-answering                    2016.
       program,” Commun. ACM, vol. 8, no. 12, pp. 792–798, Dec. 1965.             [34]   S. Roy, S. Upadhyay, and D. Roth, “Equation parsing : Mapping
[7]    C. R. Fletcher, “Understanding and solving arithmetic word problems:              sentences to grounded equations,” in EMNLP, 2016, pp. 1088–1097.
       A computer simulation,” Behavior Research Methods, Instruments, &          [35]   S. Antol, A. Agrawal, J. Lu, M. Mitchell, D. Batra, C. L. Zitnick, and
       Computers, vol. 17, no. 5, pp. 565–571, Sep 1985.                                 D. Parikh, “VQA: visual question answering,” in ICCV, 2015, pp. 2425–
[8]    Y. Bakman, “Robust Understanding of Word Problems with Extraneous                 2433.
       Information,” ArXiv Mathematics e-prints, 2007.                            [36]   D. Zhang, R. Cao, and S. Wu, “Information fusion in visual question
[9]    A. Mukherjee and U. Garain, “A review of methods for automatic                    answering: A survey,” Information Fusion, vol. 52, pp. 268 – 280, 2019.
       understanding of natural language mathematical problems,” Artif. Intell.   [37]   J. Song, Y. Guo, L. Gao, X. Li, A. Hanjalic, and H. T. Shen,
       Rev., vol. 29, no. 2, pp. 93–122, Apr. 2008.                                      “From deterministic to generative: Multimodal stochastic rnns for video
[10]   D. Goldwasser and D. Roth, “Learning from natural instructions,” in               captioning,” IEEE Transactions on Neural Networks and Learning
       IJCAI, 2011, pp. 1794–1800.                                                       Systems, 2018.
[11]   T. Kwiatkowski, E. Choi, Y. Artzi, and L. S. Zettlemoyer, “Scaling         [38]   Y. Bin, Y. Yang, F. Shen, N. Xie, H. T. Shen, and X. Li, “Describing
       semantic parsers with on-the-fly ontology matching,” in EMNLP, 2013,              video with attention based bidirectional lstm,” IEEE Transactions on
       pp. 1545–1556.                                                                    Cybernetics, 2018.
[12]   D. Huang, S. Shi, C. Lin, J. Yin, and W. Ma, “How well do                  [39]   Y. Yang, J. Zhou, J. Ai, Y. Bin, A. Hanjalic, and H. T. Shen,
       computers solve math word problems? large-scale dataset construction              “Video captioning by adversarial lstm,” IEEE Transactions on Image
       and evaluation,” in ACL, 2016.                                                    Processing, 2018.
[13]   D. Huang, S. Shi, J. Yin, and C.-Y. Lin, “Learning fine-grained            [40]   L. Gao, Z. Guo, H. Zhang, X. Xu, and H. T. Shen, “Video captioning
       expressions to solve math word problems,” in EMNLP, 2017, pp. 805–                with attention-based LSTM and semantic consistency,” IEEE Trans.
       814.                                                                              Multimedia, vol. 19, no. 9, pp. 2045–2055, 2017.
[14]   Y. Wang, X. Liu, and S. Shi, “Deep neural solver for math word             [41]   L. Guo, D. Zhang, Y. Wang, H. Wu, B. Cui, and K. Tan, “Co2 : Inferring
       problems,” in EMNLP, 2017, pp. 845–854.                                           personal interests from raw footprints by connecting the offline world
[15]   L. Wang, Y. Wang, D. Cai, D. Zhang, and X. Liu, “Translating                      with the online world,” ACM Trans. Inf. Syst., vol. 36, no. 3, pp. 31:1–
       math word problem to expression tree,” in EMNLP. Association for                  31:29, 2018.
       Computational Linguistics, 2018, pp. 1064–1069.                            [42]   S. Wu, W. Ren, C. Yu, G. Chen, D. Zhang, and J. Zhu, “Personal
[16]   T. Chiang and Y. Chen, “Semantically-aligned equation generation                  recommendation using deep recurrent neural networks in netease,” in
       for solving and reasoning math word problems,” CoRR, vol.                         ICDE. IEEE Computer Society, 2016, pp. 1218–1229.
       abs/1811.00720, 2018.
                                                                                  [43]   X. Wang, L. Nie, X. Song, D. Zhang, and T. Chua, “Unifying virtual and
[17]   L. Wang, D. Zhang, L. Gao, J. Song, L. Guo, and H. T. Shen, “Mathdqn:             physical worlds: Learning toward local and global consistency,” ACM
       Solving arithmetic word problems via deep reinforcement learning,” in             Trans. Inf. Syst., vol. 36, no. 1, pp. 4:1–4:26, 2017.
       AAAI. AAAI Press, 2018.
                                                                                  [44]   Y. Wang, D. Zhang, Y. Liu, B. Dai, and L. H. Lee, “Enhancing
[18]   D. Huang, J. Liu, C. Lin, and J. Yin, “Neural math word problem solver
                                                                                         transportation systems via deep learning: A survey,” Transportation
       with reinforcement learning,” in COLING, 2018, pp. 213–223.
                                                                                         Research Part C: Emerging Technologies, vol. 99, pp. 144 – 163, 2019.
[19]   L. Wang, D. Zhang, J. Zhang, X. Xu, L. Gao, B. Dai, and H. T.
                                                                                  [45]   K. Narasimhan, T. D. Kulkarni, and R. Barzilay, “Language
       Shen, “Template-based mathword problem solvers with recursive neural
                                                                                         understanding for text-based games using deep reinforcement learning,”
       networks,” in AAAI. AAAI Press, 2019.
                                                                                         in EMNLP, 2015, pp. 1–11.
[20]   J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei, “ImageNet:
                                                                                  [46]   K. Narasimhan, A. Yala, and R. Barzilay, “Improving information
       A Large-Scale Hierarchical Image Database,” in CVPR09, 2009.
                                                                                         extraction by acquiring external evidence with reinforcement learning,”
[21]   S. Antol, A. Agrawal, J. Lu, M. Mitchell, D. Batra, C. L. Zitnick, and
                                                                                         in EMNLP, 2016, pp. 2355–2365.
       D. Parikh, “Vqa: Visual question answering,” in ICCV, Dec 2015, pp.
       2425–2433.                                                                 [47]   H. Guo, “Generating Text with Deep Reinforcement Learning,” ArXiv
                                                                                         e-prints, Oct. 2015.
[22]   Y. Goyal, T. Khot, D. Summers-Stay, D. Batra, and D. Parikh, “Making
       the V in VQA matter: Elevating the role of image understanding in          [48]   J. C. Caicedo and S. Lazebnik, “Active object localization with deep
       visual question answering,” in CVPR, 2017, pp. 6325–6334.                         reinforcement learning,” in ICCV, 2015, pp. 2488–2496.
[23]   R. Yun, M. Yuhui, C. Guangzuo, H. Ronghuai, and                            [49]   R. Koncel-Kedziorski, S. Roy, A. Amini, N. Kushman, and
       Z. Ying, “Frame-based calculus of solving arithmetic multi-                       H. Hajishirzi, “MAWPS: A math word problem repository,” in NAACL,
       step addition and subtraction word problems,” in Education                        2016, pp. 1152–1157.
       Technology and Computer Science, International Workshop                    [50]   N. Kushman, L. Zettlemoyer, R. Barzilay, and Y. Artzi, “Learning to
       on(ETCS), vol. 02, 03 2010, pp. 476–479. [Online]. Available:                     automatically solve algebra word problems,” in ACL, 2014, pp. 271–
       doi.ieeecomputersociety.org/10.1109/ETCS.2010.316                                 281.
[24]   S. Roy, T. Vieira, and D. Roth, “Reasoning about quantities in natural     [51]   S. Shi, Y. Wang, C. Lin, X. Liu, and Y. Rui, “Automatically solving
       language,” TACL, vol. 3, pp. 1–13, 2015.                                          number word problems by semantic parsing and reasoning,” in EMNLP,
[25]   M. J. Hosseini, H. Hajishirzi, O. Etzioni, and N. Kushman, “Learning to           2015, pp. 1132–1142.
       solve arithmetic word problems with verb categorization,” in EMNLP,        [52]   D. E. Knuth, “Semantics of context-free languages.” Mathematical
       2014, pp. 523–533.                                                                Systems Theory, vol. 2, no. 2, pp. 127–145, 1968.
[26]   S. S. Sundaram and D. Khemani, “Natural language processing for            [53]   J. Earley, “An efficient context-free parsing algorithm,” Commun. ACM,
       solving simple word problems,” in Proceedings of the 12th International           vol. 13, no. 2, pp. 94–102, 1970.
       Conference on Natural Language Processing. Trivandrum, India: NLP          [54]   D. Zhang, L. Nie, H. Luan, K. Tan, T. Chua, and H. T. Shen, “Compact
       Association of India, December 2015, pp. 394–402.                                 indexing and judicious searching for billion-scale microblog retrieval,”
[27]   A. Mitra and C. Baral, “Learning to use formulas to solve simple                  ACM Trans. Inf. Syst., vol. 35, no. 3, pp. 27:1–27:24, 2017.
       arithmetic problems,” in ACL, 2016.                                        [55]   L. Zhou, S. Dai, and L. Chen, “Learn to solve algebra word problems
[28]   C.-C. Liang, K.-Y. Hsu, C.-T. Huang, C.-M. Li, S.-Y. Miao, and K.-Y.              using quadratic programming,” in EMNLP, 2015, pp. 817–822.
       Su, “A tag-based english math word problem solver with understanding,      [56]   R. Herbrich, T. Graepel, and K. Obermayer, “Large margin rank
       reasoning and explanation,” in NAACL, 2016.                                       boundaries for ordinal regression,” in Advances in Large Margin
[29]   C. Liang, K. Hsu, C. Huang, C. Li, S. Miao, and K. Su, “A tag-                    Classifiers, P. J. Bartlett, B. Schölkopf, D. Schuurmans, and A. J. Smola,
       based statistical english math word problem solver with understanding,            Eds. MIT Press, 2000, pp. 115–132.
       reasoning and explanation,” in IJCAI, 2016, pp. 4254–4255.                 [57]   J. Nocedal and S. J. Wright, Numerical Optimization, 2nd ed. New
[30]   S. Roy and D. Roth, “Solving general arithmetic word problems,” in                York: Springer, 2006.
       EMNLP, 2015, pp. 1743–1752.                                                [58]   V. Vapnik, The Nature of Statistical Learning Theory.

<!-- page 17 -->

17

[59]   D. Koller and N. Friedman, Probabilistic Graphical Models: Principles        [86]  H. Lee, Y. Peirsman, A. X. Chang, N. Chambers, M. Surdeanu, and
       and Techniques - Adaptive Computation and Machine Learning. The                    D. Jurafsky, “Stanford’s multi-pass sieve coreference resolution system
       MIT Press, 2009.                                                                   at the conll-2011 shared task,” in CoNLL, 2011, pp. 28–34.
[60]   S. Upadhyay, M. Chang, K. Chang, and W. Yih, “Learning from explicit         [87] E. Bengtson and D. Roth, “Understanding the value of features for
       and implicit supervision jointly for algebra word problems,” in EMNLP,             coreference resolution,” in Proceedings of the Conference on Empirical
       2016, pp. 297–306.                                                                 Methods in Natural Language Processing, ser. EMNLP ’08, 2008, pp.
[61]   I. Sutskever, O. Vinyals, and Q. V. Le, “Sequence to sequence learning             294–303.
       with neural networks,” in NIPS, 2014, pp. 3104–3112.                         [88] H. Hajishirzi, L. Zilles, D. S. Weld, and L. S. Zettlemoyer, “Joint
[62]   M. Luong, Q. V. Le, I. Sutskever, O. Vinyals, and L. Kaiser, “Multi-task           coreference resolution and named-entity linking with multi-pass sieves,”
       sequence to sequence learning,” CoRR, vol. abs/1511.06114, 2015.                   in EMNLP, 2013, pp. 289–299.
[63]   S. Wiseman and A. M. Rush, “Sequence-to-sequence learning as beam-           [89] K.-W. Chang, R. Samdani, and D. Roth, “A Constrained Latent Variable
       search optimization,” in EMNLP, 2016, pp. 1296–1306.                               Model for Coreference Resolution,” in EMNLP, 2013.
[64]   T. Mikolov, I. Sutskever, K. Chen, G. S. Corrado, and J. Dean,               [90] X. Lin, S. Shimotsuji, M. Minoh, and T. Sakai, “Efficient diagram
       “Distributed representations of words and phrases and their                        understanding with characteristic pattern detection,” Computer Vision,
       compositionality,” in NIPS, 2013, pp. 3111–3119.                                   Graphics, and Image Processing, vol. 30, no. 1, pp. 84–106, 1985.
[65]   J. Pennington, R. Socher, and C. D. Manning, “Glove: Global vectors          [91] R. W. Ferguson and K. D. Forbus, “Georep: A flexible tool for spatial
       for word representation,” in EMNLP, 2014, pp. 1532–1543.                           representation of line drawings,” in AAAI, 2000, pp. 510–516.
[66]   K. Cho, B. van Merrienboer, Ç. Gülçehre, F. Bougares, H. Schwenk,            [92] ——, “Telling juxtapositions: Using repetition and alignable difference
       and Y. Bengio, “Learning phrase representations using RNN encoder-                 in diagram understanding,” 1998.
       decoder for statistical machine translation,” CoRR, vol. abs/1406.1078,      [93] R. O. Duda and P. E. Hart, “Use of the hough transformation to detect
       2014.                                                                              lines and curves in pictures,” Commun. ACM, vol. 15, no. 1, pp. 11–15,
[67]   S. Hochreiter and J. Schmidhuber, “Long short-term memory,” Neural                 1972.
       Computation, vol. 9, no. 8, pp. 1735–1780, 1997.                             [94] C. Lin and R. Nevatia, “Building detection and description from a single
[68]   B. Robaidek, R. Koncel-Kedziorski, and H. Hajishirzi, “Data-Driven                 intensity image,” Computer Vision and Image Understanding, vol. 72,
       Methods for Solving Algebra Word Problems,” ArXiv e-prints, Apr.                   no. 2, pp. 101–121, 1998.
       2018.                                                                        [95] D. Lagunovsky and S. Ablameyko, “Straight-line-based primitive
[69]   Z. Lin, M. Feng, C. Nogueira dos Santos, M. Yu, B. Xiang, B. Zhou, and             extraction in grey-scale object recognition,” Pattern Recognition Letters,
       Y. Bengio, “A Structured Self-attentive Sentence Embedding,” ArXiv e-              vol. 20, no. 10, pp. 1005–1014, 1999.
       prints, Mar. 2017.                                                           [96] Y. Zhu, B. Carragher, F. Mouche, and C. S. Potter, “Automatic
[70]   S. Upadhyay and M. Chang, “Annotating derivations: A new evaluation                particle detection through efficient hough transforms,” IEEE Trans.
       strategy and dataset for algebra word problems,” in EACL, 2017, pp.                Med. Imaging, vol. 22, no. 9, pp. 1053–1062, 2003.
       494–504.                                                                     [97] C. R. Jung and R. Schramm, “Rectangle detection based on a windowed
[71]   D. G. Lowe, “Object recognition from local scale-invariant features,” in           hough transform,” in SIBGRAPI, 2004, pp. 113–120.
       ICCV, 1999, pp. 1150–1157.                                                   [98] H. Gelernter, “Computers &amp; thought,” E. A. Feigenbaum and
[72]   ——, “Distinctive image features from scale-invariant keypoints,”                   J. Feldman, Eds. MIT Press, 1995, ch. Realization of a Geometry-
       International Journal of Computer Vision, vol. 60, no. 2, pp. 91–110,              theorem Proving Machine, pp. 134–152.
       2004.                                                                        [99] J. Fleuriot, Geometry Theorem Proving. London: Springer London,
[73]   N. Dalal and B. Triggs, “Histograms of oriented gradients for human                2001, pp. 11–30.
       detection,” in CVPR, 2005, pp. 886–893.                                      [100] W. C. Bulko, “Understanding text with an accompanying diagram,” in
[74]   H. Bay, A. Ess, T. Tuytelaars, and L. J. V. Gool, “Speeded-up robust               IEA/AIE (Vol. 2), 1988, pp. 894–898.
       features (SURF),” Computer Vision and Image Understanding, vol. 110,         [101] G. S. Novak and W. C. Bulko, “Understanding natural language with
       no. 3, pp. 346–359, 2008.                                                          diagrams,” in Proceedings of the 8th National Conference on Artificial
[75]   G. Mori, S. J. Belongie, and J. Malik, “Efficient shape matching using             Intelligence. Boston, Massachusetts, July 29 - August 3, 1990, 2
       shape contexts,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 27, no. 11,         Volumes., 1990, pp. 465–470.
       pp. 1832–1837, 2005.                                                         [102] Y. Watanabe and M. Nagao, “Diagram understanding using integration
[76]   D. Zhang, D. Agrawal, G. Chen, and A. K. H. Tung, “Hashfile:                       of layout information and textual information,” in COLING-ACL, 1998,
       An efficient index structure for multimedia data,” in ICDE. IEEE                   pp. 1374–1380.
       Computer Society, 2011, pp. 1103–1114.                                       [103] R. K. Srihari, “Computational models for integrating linguistic and
[77]   X. Xu, F. Shen, Y. Yang, H. T. Shen, and X. Li, “Learning discriminative           visual information: A survey,” Artif. Intell. Rev., vol. 8, no. 5-6, pp.
       binary codes for large-scale cross-modal retrieval,” IEEE Trans. Image             349–369, 1994.
       Processing, vol. 26, no. 5, pp. 2494–2507, 2017.                             [104] M. J. Seo, H. Hajishirzi, A. Farhadi, and O. Etzioni, “Diagram
[78]   F. Shen, Y. Xu, L. Liu, Y. Yang, Z. Huang, and H. T. Shen,                         understanding in geometry questions,” in AAAI, 2014, pp. 2831–2838.
       “Unsupervised deep hashing with similarity-adaptive and discrete             [105] L. G. Shapiro and G. C. Stockman, Computer Vision. Prentice Hall,
       optimization,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 40, no. 12,           2001.
       pp. 3034–3044, 2018.                                                         [106] A. Kembhavi, M. Salvato, E. Kolve, M. J. Seo, H. Hajishirzi, and
[79]   D. Chen and C. D. Manning, “A fast and accurate dependency parser                  A. Farhadi, “A diagram is worth a dozen images,” in ECCV, 2016,
       using neural networks,” in ACL, 2014, pp. 740–750.                                 pp. 235–251.
[80]   R. Socher, J. Bauer, C. D. Manning, and A. Y. Ng, “Parsing with              [107] M. J. Seo, H. Hajishirzi, A. Farhadi, O. Etzioni, and C. Malcolm, “Solv-
       compositional vector grammars,” in ACL, 2013, pp. 455–465.                         ing geometry problems: Combining text and diagram interpretation,” in
[81]   M. de Marneffe, B. MacCartney, and C. D. Manning, “Generating typed                EMNLP, 2015, pp. 1466–1476.
       dependency parses from phrase structure parses,” in LREC, 2006, pp.          [108] M. Sachan, A. Dubey, and E. P. Xing, “From textbooks to knowledge: A
       449–454.                                                                           case study in harvesting axiomatic knowledge from textbooks to solve
[82]   Y. Goldberg and M. Elhadad, “An efficient algorithm for easy-first non-            geometry problems,” in EMNLP, 2017, pp. 784–795.
       directional dependency parsing,” in Human Language Technologies: the         [109] C. Alvin, S. Gulwani, R. Majumdar, and S. Mukhopadhyay, “Synthesis
       2010 Conference of the North American Chapter of the Association for               of problems for shaded area geometry reasoning,” in AIED, 2017, pp.
       Computational Linguistics, 2010, pp. 742–750.                                      455–458.
[83]   S. Roy and D. Roth, “Mapping to Declarative Knowledge for Word               [110] P. Clark, O. Etzioni, T. Khot, A. Sabharwal, O. Tafjord, P. D. Turney,
       Problem Solving,” ArXiv e-prints, dec 2017.                                        and D. Khashabi, “Combining retrieval, statistics, and inference to
[84]   A. Haghighi and D. Klein, “Simple coreference resolution with rich                 answer elementary science questions,” in AAAI, 2016, pp. 2580–2586.
       syntactic and semantic features,” in Proceedings of the 2009 Conference      [111] G. Cheng, W. Zhu, Z. Wang, J. Chen, and Y. Qu, “Taking up the
       on Empirical Methods in Natural Language Processing: Volume 3-                     gaokao challenge: An information retrieval approach,” in IJCAI, 2016,
       Volume 3. Association for Computational Linguistics, 2009, pp. 1152–               pp. 2479–2485.
       1161.                                                                        [112] J. Hernández-Orallo, F. Martínez-Plumed, U. Schmid, M. Siebers, and
[85]   K. Raghunathan, H. Lee, S. Rangarajan, N. Chambers, M. Surdeanu,                   D. L. Dowe, “Computer models solving intelligence test problems:
       D. Jurafsky, and C. D. Manning, “A multi-pass sieve for coreference                Progress and implications (extended abstract),” in IJCAI, 2017, pp.
       resolution,” in EMNLP, 2010, pp. 492–501.                                          5005–5009.

<!-- page 18 -->

18

[113] H. Wang, F. Tian, B. Gao, C. Zhu, J. Bian, and T. Liu, “Solving                                        Lei Wang is currently a graduate student in the
      verbal questions in IQ test by knowledge-powered word embedding,”                                      University of Electronic Science and Technology of
      in EMNLP, 2016, pp. 541–550.                                                                           China. He has been a research intern in Tencent AI
[114] I. Lev, B. MacCartney, C. D. Manning, and R. Levy, “Solving logic                                      Lab, Singapore Management University, and Afanti
      puzzles: From robust processing to precise semantics,” in TextMean,                                    Research. His research interests mainly focus on
      2004, pp. 9–16.                                                                                        nature language processing, reinforcement learning
[115] A. Dries, A. Kimmig, J. Davis, V. Belle, and L. D. Raedt, “Solving                                     and machine learning.
      probability problems in natural language,” in IJCAI, 2017, pp. 3981–
      3987.
[116] L. De Raedt, A. Kimmig, and H. Toivonen, “Problog: A probabilistic
      prolog and its application in link discovery,” in Proceedings of the 20th
      International Joint Conference on Artifical Intelligence, ser. IJCAI’07,
      2007, pp. 2468–2473.
[117] W. Ling, D. Yogatama, C. Dyer, and P. Blunsom, “Program induction
      by rationale generation: Learning to solve and explain algebraic word
      problems,” in ACL, 2017, pp. 158–167.
[118] X. Yu, M. Wang, Z. Zeng, and J. Fan, “Solving directly-stated arithmetic
      word problems in chinese,” in EITT, Oct 2015, pp. 51–55.                                               Luming Zhang (M’14) is a researcher at Zhejiang
[119] X. Yu, P. Jian, M. Wang, and S. Wu, “Extraction of implicit quantity                                   University, China. His research interests include im-
      relations for arithmetic word problems in chinese,” in EITT, Sept 2016,                                age enhancement and pattern recognition. He has
      pp. 242–245.                                                                                           authored/co-authored more than 70 scientific arti-
[120] B. Siyam, A. A. Saa, O. Alqaryouti, and K. Shaalan, “Arabic arithmetic                                 cles at top venues including IEEE T-IP, T-MM, T-
      word problems solver,” in ACLING, 2017, pp. 153–160.                                                   CYB, CVPR ACM MM, IJCAI and AAAI. He was
[121] K. Wang and Z. Su, “Dimensionally guided synthesis of mathematical                                     the program committee member/organizer of many
      word problems,” in IJCAI, 2016, pp. 2661–2668.                                                         international conferences, such as MMM, PCM, ACM
[122] R. Koncel-Kedziorski, I. Konstas, L. Zettlemoyer, and H. Hajishirzi,                                   Multimedia. He is/was the associate editor of many
      “A theme-rewriting approach for generating algebra word problems,” in                                  international journals like Neurocomputing and KSII
      EMNLP, 2016, pp. 1617–1628.                                                                            Transactions on Internet and Information Systems.
[123] O. Polozov, E. O’Rourke, A. M. Smith, L. Zettlemoyer, S. Gulwani, and
      Z. Popovic, “Personalized mathematical word problem generation,” in
      IJCAI, 2015, pp. 381–388.
[124] M. Gebser, R. Kaminski, B. Kaufmann, and T. Schaub, Answer Set
      Solving in Practice, ser. Synthesis Lectures on Artificial Intelligence
      and Machine Learning. Morgan & Claypool Publishers, 2012.
[125] C. Alvin, S. Gulwani, R. Majumdar, and S. Mukhopadhyay, “Synthesis
      of geometry proof problems,” in AAAI, 2014, pp. 245–252.
[126] ——, “Automatic synthesis of geometry problems for an intelligent                                       Bing Tian Dai is currently an assistant professor at
      tutoring system,” CoRR, vol. abs/1510.08525, 2015.                                                     the School of Information Systems, Singapore Man-
[127] R. Singhal, M. Henz, and K. McGee, “Automated generation of high                                       agement University. He is also the director of MITB
      school geometric questions involving implicit construction,” in CSEDU,                                 (Artificial Intelligence) Programme. Bing Tian received
      2014, pp. 467–472.                                                                                     his PhD from National University of Singapore in 2011
[128] ——, “Automated generation of geometry questions for high school                                        with research works on applying machine learning
      mathematics,” in CSEDU, 2014, pp. 14–25.                                                               techniques to solve database problems for data min-
[129] D. Silver, A. Huang, C. J. Maddison, A. Guez, L. Sifre, G. van den                                     ing applications. Prior to his faculty position, he was a
      Driessche, J. Schrittwieser, I. Antonoglou, V. Panneershelvam,                                         research scientist at Living Analytics Research Cen-
      M. Lanctot, S. Dieleman, D. Grewe, J. Nham, N. Kalchbrenner,                                           tre, working on graph mining and machine learning
      I. Sutskever, T. Lillicrap, M. Leach, K. Kavukcuoglu, T. Graepel, and                                  problems on social media and social networks.
      D. Hassabis, “Mastering the game of go with deep neural networks and
      tree search,” 2016.
[130] D. Silver, J. Schrittwieser, K. Simonyan, I. Antonoglou, A. Huang,
      A. Guez, T. Hubert, L. Baker, M. Lai, and A. Bolton, “Mastering the
      game of go without human knowledge.” Nature, vol. 550, no. 7676, p.
      354, 2017.

                                                                                                              Heng Tao Shen is currently a Professor of National
                                                                                                              “Thousand Talents Plan”, the Dean of School of Com-
                                                                                                              puter Science and Engineering, and the Director of
                                                                                                              Center for Future Media at the University of Electronic
                                                                                                              Science and Technology of China. He is also an
                                                                                                              Honorary Professor at the University of Queensland.
                                                                                                              He obtained his BSc with 1st class Honours and
                                                                                                              PhD from Department of Computer Science, National
                                                                                                              University of Singapore in 2000 and 2004 respectively.
                         Dongxiang Zhang is a research in Zhejiang Univer-                                    He then joined the University of Queensland as a
                         sity, China. He received the B.Sc. degree from Fudan                                 Lecturer, Senior Lecturer, Reader, and became a
                         University, China in 2006 and the PhD degree from         Professor in late 2011. His research interests mainly include Multimedia Search,
                         National University of Singapore in 2012. He worked       Computer Vision, Artificial Intelligence, and Big Data Management. He has
                         as a research fellow at the NeXT research center in       published 200+ peer-reviewed papers, most of which appeared in top ranked
                         Singapore from 2012 to 2014, and he was promoted          publication venues, such as ACM Multimedia, CVPR, ICCV, AAAI, IJCAI,
                         to senior research fellow in 2015. His current research   SIGMOD, VLDB, ICDE, TOIS, TIP, TPAMI, TKDE, VLDB Journal, etc. He has
                         interests include smart education and natural lan-        received 6 Best Paper Awards from international conferences, including the Best
                         guage processing.                                         Paper Award from ACM Multimedia 2017 and Best Paper Award - Honorable
                                                                                   Mention from ACM SIGIR 2017. He has served as a PC Co-Chair for ACM
                                                                                   Multimedia 2015 and currently is an Associate Editor of IEEE Transactions on
                                                                                   Knowledge and Data Engineering.
