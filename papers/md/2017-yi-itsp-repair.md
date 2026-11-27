<!-- source: pdf/2017-yi-itsp-repair.pdf; pages: 12; converter: pdftotext -layout -->

# 2017-yi-itsp-repair

<!-- page 1 -->

A Feasibility Study of Using Automated Program Repair for
                Introductory Programming Assignments
                     Jooyong Yi∗                                                Umair Z. Ahmed                            Amey Karkare
                 Innopolis University                           Indian Institute of Technology Kanpur         Indian Institute of Technology Kanpur
                   j.yi@innopolis.ru                                     umair@cse.iitk.ac.in                         karkare@cse.iitk.ac.in

                                                Shin Hwei Tan                                Abhik Roychoudhury
                                     National University of Singapore                    National University of Singapore
                                       shinhwei@comp.nus.edu.sg                              abhik@comp.nus.edu.sg

ABSTRACT                                                                                automatically generate personalized feedback, without requiring
Despite the fact an intelligent tutoring system for programming                         additional help from the instructor. Despite this difficulty, with the
(ITSP) education has long attracted interest, its widespread use has                    advent of Massive Open Online Course (MOOC) and increasing
been hindered by the difficulty of generating personalized feedback                     interest in end-user programming, the need for an effective ITSP
automatically. Meanwhile, automated program repair (APR) is an                          has never been greater. With the technological advances made
emerging new technology that automatically fixes software bugs,                         during the last more than three decades since an early prototype
and it has been shown that APR can fix the bugs of large real-world                     system Meno-II [39] was introduced, it may now be possible to
software. In this paper, we study the feasibility of marrying intelli-                  realize the widespread use of ITSP.
gent programming tutoring and APR. We perform our feasibility                              Automated program repair (APR) is an emerging new technology
study with four state-of-the-art APR tools (GenProg, AE, Angelix,                       that has recently been actively researched [8, 10, 16, 20, 21, 23, 24,
and Prophet), and 661 programs written by the students taking                           28, 31, 41, 44]. An APR system fixes software bugs automatically,
an introductory programming course. We found that when APR                              only requiring a test suite that can drive repair process. Failing tests
tools are used out of the box, only about 30% of the programs in                        in the test suite pass after repair, which manifests bug fix. APR was
our dataset are repaired. This low repair rate is largely due to the                    originally developed to fix large size professionally developed softstudent programs often being significantly incorrect — in contrast,                     ware, and an APR tool, Angelix, recently reported and automated
professional software for which APR was successfully applied typ-                       fix of the Heartbleed bug [24]. In this paper, we seek to study the
ically fails only a small portion of tests. To bridge this gap, we                      inter-play between automated program repair and ITSP.
adopt in APR a new repair policy akin to the hint generation policy                        Given that programs of novice students are much simpler than
employed in the existing ITSP. This new repair policy admits par-                       professionally developed software, applying APR to student protial repairs that address part of failing tests, which results in 84%                   grams may seem achievable. However, when we applied four stateimprovement of repair rate. We also performed a user study with                         of-the-art APR tools, namely, GenProg [19], AE [41], Angelix [24],
more than 250 novice students and 35 graders, and identified an                         and Prophet [21] to 661 programs written by the students taking
understudied problem; novice students do not seem to know how                           an introductory programming course conducted by one of the auto effectively make use of generated repairs as hints, unlike graders                   thors, repairs are generated only for 31% of these programs. The
who seem to gain benefits from repairs.                                                 remaining about 70% of the student programs in our dataset are
                                                                                        not repaired by any of the four tools.
CCS CONCEPTS                                                                               One of the main reasons for a low repair rate is that student
                                                                                        programs are often severely incorrect, and fail the majority of the
•Applied computing →Computer-assisted instruction; •Soft-
                                                                                        tests. In our dataset, 60% of the programs fail more than half of
ware and its engineering →Software testing and debugging;
                                                                                        the available tests. This is in contrast to the fact that professional
                                                                                        software for which APR was successfully applied typically fails
1     INTRODUCTION                                                                      only a small portion of tests. To rectify an incorrect program that
Developing and using intelligent tutoring system for novice pro-                        fails the majority of tests, it is often necessary to make sizable
grammers has gained renewed attention recently [7, 9, 11, 12, 14,                       changes to the program. Indeed, about half of the programs in our
34, 36, 37]. The typical goal of an intelligent tutoring system for                     dataset require more than one hunk of changes to reach the correct
programming (ITSP) is to find bugs in student programs and pro-                         programs (our dataset contains a corresponding correct program
vide proper feedback for the students to help them correct their                        for each incorrect program). However, the current APR tools can
programs. An ITSP can also be used to help human tutors deal                            fix only a small number of lines; most successful repairs reported in
with many different student programs efficiently. While an ITSP                         the literature change a small number of lines, and some tools such
for novice programmers has already existed since at least early                         as SPR [20] and Prophet [21] even restrict the change to a single
80s [39], it has not been widely adopted in the education field. The                    line. Given these discrepancies, it seems infeasible to use APR tools
main difficulty of building an effective ITSP is in the high degree                     for the purpose of tutoring programming.
of variations of student programs, which makes it challenging to                        Difference between Bug Fixing and Program Tutoring. While
∗ The first author did part of this work at National University of Singapore.           we report in this paper APR tools’ weak capability to fix novice

<!-- page 2 -->

student programs, showing a correct program to a student is not               perform a user study with over two hundred students taking an
necessarily the best way to provide students with feedback. In fact,          introductory C programming course and 35 teaching assistants
experienced human tutors show an answer only selectively when                 (TAs) of the same course, part of whose duty is to grade student
students make simple errors such as syntactic errors [27]. For more           assignments. In our user study, students’ problem solving time
complex errors such as semantic errors, human tutors, in general,             increases when generated repairs are provided as hints, whereas
do not directly correct the error; instead, they give students hints.         TAs’ grading performance improves. This difference seems to be
That way, tutors can help students move toward a correct answer.              due to that repairs generated by APR tools overfit the provided
Partial Repairs as Hints. Considering this difference between                 test-suite, which is the well-known problem in APR [38]. While
bug fixing and program tutoring, we explore the possibility of                TAs can, in general, spot the problems of the incorrect student
using APR tools for the purpose of generating hints, for the sake             program based on suggested repairs, novice students are likely to
of teaching programming to students. When student programs                    be distracted by the overly specialized suggestions. To transform
fail multiple tests, we change the repair policy of APR tools as              automatically generated repairs into feedback that can actually
follows. Given an incorrect student program P , a repair candidate            help students, post-processing of generated repairs seems necesP 0 is returned as a repair if (1) all previously passing tests still         sary, while answering the question about which form of feedback
pass with P 0 , and (2) at least one of previously failing tests passes       is beneficial for students remains a future challenge. Note that even
with P 0 . We call such as repair a partial repair, distinguishing it         if the ideal correct repair for a given student program is available,
from the complete repair that passes all tests following the original         post-processing is still necessary to give the student a hint, not a
repair policy of APR. By comparing a generated partial repair with            solution.
the incorrect program, students can see when a particular test                Our Contributions. Overall, we perform in this paper a feasibilfails or passes, which can help a student understand why his or               ity study of using APR for introductory programming assignments.
her program fails the test addressed by the partial repair. Since a           We found that:
generated partial repair R is specialized for the tests addressed by          • The current state-of-the-art APR tools more often than not fail
R , the expected usage of partial repairs is to encourage students               to generate a repair.
to modify their own incorrect program by taking account of the                • However, they can, more often than not, generate partial repairs
partial repair, rather than blindly accepting it.                                that pass part of previously failing tests. Generating partial
    We note that our partial repair is conceptually similar to the               repairs are analogous to that human tutors guide the students
“next-step hint” advocated in the education field [2, 6, 29, 32, 33,             gradually toward the answer by giving them hints.
35]. By looking at a next-step hint, students can make forward                • Failure of APR is often due to a few common reasons such as the
progress toward an answer. In contrast, recent automated feedback                weak ability of APR tools to change the output string.
generation techniques appeared in the software engineering and                • Automatically generated repairs seem to help TAs grade student
programming languages fields [14, 36, 37] are evaluated under a                  programs more efficiently.
restricted assumption that student programs are almost correct.               • However, novice students do not seem to know how to effectively
    To facilitate the use of partial repairs as hints, our modified re-          make use of suggested repairs to correct their programs.
pair strategy generates one of the following two forms of repairs.
                                                                                 Overall, it seems feasible to use APR tools for the purpose of
The first kind of a partial repair is: if (E) { S }, where S is a modi-
                                                                              tutoring introductory programming, given that repairs can be genfied/added/deleted statement and E is the guard expression for S.
                                                                              erated more often than not after tailoring APR tools, and further
When such a form of a repair is generated, the student can obtain a
                                                                              improvement seems possible by addressing a few common reasons
hint about a data-flow change by observing the modification/addi-
                                                                              for repair failure.
tion/deletion of S, along with an additional hint about when that
data-flow change is necessary by observing the guard E. The sec-
                                                                              2   AUTOMATED PROGRAM REPAIR
ond kind of a partial repair modifies only conditional expressions,
which gives students a hint about control-flow changes.                       We perform a feasibility study with the following four state-of-
                                                                              the-art APR tools: GenProg [19], AE [41], Prophet [21], and AnImproved Feedback Rate. After changing the repair policy (al-                 gelix [24]. These four tools, similar to the majority of APR tools,
lowing partial repairs) and the repair strategy, feedback rate (repair        are test-driven, meaning that a modified program P 0 is considered
generation rate) significantly improves, showing 84% improvement.             repaired if P 0 passes all tests in the provided test suite. GenProg
In about 60% of the programs in our dataset, either complete or               repeatedly modifies the program using genetic programming [17]
partial repairs are generated. By analyzing the remaining cases               until it finds a repair or time budget is exhausted. In contrast to
where repairs are not generated, we identify a few common reasons             GenProg where the program is modified in a stochastic fashion (the
for repair failure — the two most common reasons being the need               program is modified differently at each run of the tool), AE modifies
for output string modification and array modification for which               the program in a deterministic way (the program is modified in the
the current APR tools are not specialized. It would be most cost              same way at each run) by applying mutation operators to the proeffective to strengthen repair operators that can manipulate strings          gram. Prophet first searches for a transformation schema that can
and arrays in future APR tools.                                               be used to repair the program, and in the next step, it instantiates
User Study. A high feedback rate is only one necessary condition              the transformation schema to generate a repair. In the second step
for using APR for programming tutoring. To see whether auto-                  of schema instantiation, Prophet uses a repair model learned from
matically generated repairs actually help students and graders, we            successful human patches to prioritize the instantiation similar to
                                                                          2

<!-- page 3 -->

Table 1: Characteristics of our dataset                          Table 2: The result of our initial experiment in which the
                                                                              existing APR tools are used out of the box. The overall repair
    Lab      # Prog   Topic                                                   rate is 31%.
    Lab 3    63       Simple Expressions, printf, scanf
                                                                                     Lab       # Programs      # Fixed   Repair Rate     Time
    Lab 4    117      Conditionals
    Lab 5    82       Loops, Nested Loops                                            Lab 3     63              3         5%              6s
    Lab 6    79       Integer Arrays                                                 Lab 4     117             30        26 %            20 s
    Lab 7    71       Character Arrays (Strings) and Functions                       Lab 5     82              27        33 %            89 s
    Lab 8    33       Multi-dimensional Arrays (Matrices)                            Lab 6     79              32        41 %            50 s
    Lab 9    48       Recursion                                                      Lab 7     71              17        24 %            75 s
    Lab 10   53       Pointers                                                       Lab 8     33              16        48 %            139 s
    Lab 11   55       Algorithms (sorting, permutations, puzzles)                    Lab 9     48              15        31 %            46 s
    Lab 12   60       Structures (User-Defined data-types)                           Lab 10    53              24        45 %            24 s
                                                                                     Lab 11    55              26        47 %            83 s
                                                                                     Lab 12    60              18        30 %            38 s
human patches. Angelix first searches for a set of angelic values
                                                                                     Total     661             208       31 %            59 s
for potentially buggy expressions E; when these angelic values substitute E, all tests are passed. In the next step, Angelix synthesizes
patch expressions that return the angelic values found in the first           fail to generate a repair within a time limit (15 minutes). We use the
step. These aforedescribed four APR tools, while sharing the goal of          default configuration of each APR tool with slight modifications
generating repairs that pass all tests, internally use different repair       for Prophet to extend the search space of repair [22]. Our experialgorithms and repair operators. We include these different APR               ment was performed on Intel Xeon E5-2660 2.60Ghz processor with
tools in our study to gain holistic understanding of the feasibility          Ubuntu 14.04 64-bit operating system and 62GB of memory.
of using APR tools for programming tutoring.
                                                                              4.1    Results of Initial Experiment
3     DATASET                                                                 Table 2 shows the results of our initial experiment. Each column repThe dataset on which we perform and report our analysis was                   resents (from left to right) the lab for which the incorrect programs
obtained from an Introductory C Programming (CS-101) course                   were submitted (Lab), the number of incorrect programs submitted
offered at the author’s institute. This course was credited by 400+           to the lab (# Programs), the number of incorrect programs in the lab
first year undergraduate students. One of the major grading com-              that are fixed by the APR tools we apply (# Fixed), repair rate, i.e., (#
ponent was weekly programming assignments (termed Lab). The                   Fixed)/(# Programs) in percentage (Repair Rate), and average time
assignments were designed around a specific topic every week, as              taken to successfully generate repairs (Time), respectively. In our
described in Table 1, so as to test the concepts learned so far. The          experiments, repairs are generated only in 31% of the programs in
labs were conducted in an environment where we recorded the                   our benchmark, and repair rate is below 50% across each individual
sequence of submissions made by students towards the goal of pass-            lab. Meanwhile, the average time taken when repairs are found is
ing as many pre-defined test-cases as possible. Multiple attempts             about 1 minute. Our initial experimental result suggests that a low
were allowed, with only the last submission being graded. For each            repair rate is a severe concern.
of these labs, we pick a random sample of (Pb , Pc ) program pairs as
our dataset, where Pb is a version of student program which fails             4.2    Reasons for Low Repair Rate
on one or more test-cases, and Pc is a later version of the attempt           Despite the fact that student programs are simpler than programs
by the same student which passes all the provided test-cases. We              written by professional developers for which APR tools are deexclude the instances of Pb from our dataset if Pb fails to be com-           veloped, the state-of-the-art APR tools fail to generate repairs for
piled. The second column of Table 1 shows the number of programs              the majority of the incorrect program in our benchmark. Our refor each lab we include in our dataset.                                       sult suggests that fixing short student programs is not easier than
                                                                              fixing developer programs. What makes automatic fix of student
4     INITIAL FEASIBILITY STUDY                                               programs difficult? Answering this question may help us adjust
                                                                              APR to new challenge posed by student programs. We observe in
How often can the state-of-the-art APR tools fix incorrect student
                                                                              our dataset that the following two properties of student programs
programs? A high repair rate of APR is a prerequisite to using
                                                                              are likely to make automatic fix of student programs difficult: (1)
APR tools for feedback generation. As the first step of our feasibil-
                                                                              student programs often fail in majority of the tests, and (2) student
ity study, we investigate how well four state-of-the-art APR tools
                                                                              programs often require complex fixes. We describe them in more
(i.e., GenProg, AE, Prophet, and Angelix) fix the incorrect student
                                                                              detail in the following sections.
programs in our dataset. For each incorrect program, a repair is
considered found if one of the four APR tools successfully generates              4.2.1 High test failure rate. Student programs are often signifia repair — that is, a generated repair passes all provided tests of the       cantly incorrect, and fail the majority of the tests. In our dataset,
program. We run the four APR tools in parallel until either (a) one           60% of the programs fail more than half of the available tests. This
of the APR tools successfully generates a repair or (b) all APR tools         is in contrast to the fact that professional software for which APR
                                                                          3

<!-- page 4 -->

Group       High failure rate    Low failure rate
                                                                                                         One big difference between fixing a bug and tutoring program-
                                                                                                     ming is in the different degrees of their interactiveness with the
                                                                                                     users. Tutoring is a highly interactive process between a tutor and
 75                                                                                                  a student. To complete a program, a student takes multiple steps
                                                                                                     of actions, and at each step, the tutor provides feedback. The tutor
                                                                                                     offers a confirmatory feedback if the student follows the right track
 50                                                                                                  toward a correct solution. Meanwhile, if the student goes astray,
                                                                                                     the tutor provides a hint for the student to get the student back
                                                                                                     on track. In this highly interactive tutoring process, the tutor does
 25
                                                                                                     not simply show a correct program all at once. Instead, the tutor
                                                                                                     provides for the student a series of feedback to help the student
                                                                                                     stay on track toward a correct solution. This behavior of human
                                                                                                     programming tutors is recorded in detail in [27]. Intelligent tu-
    0
                                                                                                     toring systems expected to mimic human tutors should provide
        Lab 3   Lab 4   Lab 5   Lab 6   Lab 7    Lab 8      Lab 9 Lab 10 Lab 11 Lab 12   Total
                                                                                                     interactive feedback for the students where each feedback should
Figure 1: This plot shows the repair rate of two different                                           help the students move to the next step toward a correct solution.
groups (Y axis) across each individual lab (X axis). The “High                                       In contrast, the ideal of APR is to synthesize a correct bug fix at
failure rate” group consists of the cases in which more than                                         once, without involving a long feedback loop with the developer.
half of the tests fail the given program, whereas the “Low                                           Given this difference between bug fixing and programming tutorfailure rate” group consists of the cases in which at least half                                     ing, we believe APR can be used for intelligent tutoring only after
of tests pass the given program. Repair rate is significantly                                        it is tailored to the new needs of programming tutoring.
lower in the high failure rate group to which 60% of the programs in our dataset belong.                                                                         6    FROM BUG FIXING TOWARD TUTORING
                                                                                                     Bug fixing and programming tutoring, while similar to each other,
                                                                                                     have different goals. For tutoring in which the goal is student’s
was successfully applied typically fails only a small portion of tests.                              learning, providing progressive and iterative feedback is educaHigh test failure rate is likely to make automated program repair                                    tionally important, whereas in the current research on APR, the
difficult. Figure 1 compares the repair rate between the following                                   objective has been to minimize developer’s intervention by autotwo groups of our benchmark programs: the high test failure group                                    matically generating a bug patch. The problem of APR and the
in which more than half of the tests fail the given program and the                                  problem of IPT can be described differently as follows.
low test failure group where at least half of tests pass the given
program. While about half (48%) of the programs of the low failure                                      Definition 6.1 (Automated Program Repair (APR)). Given a prorate group are successfully repaired, the repair rate of the high                                    gram P and its specification S , the following holds true initially,
failure rate group is only 20%.                                                                      reflecting the fact that P is buggy: P 0 S. The problem of APR is to
                                                                                                     generate an alternative program P 0 that satisfies P 0 ` S.
   4.2.2 Complex fixes. The majority of bugs reported to be successfully repaired by APR tools are cosmetically simple, mostly                                          Definition 6.2 (Intelligent Programming Tutoring (IPT)). Given a
restricted to one-line changes of the given buggy program. Still,                                    program P and its specification S where P 0 S, the problem of IPT is
the promise of APR is that it can save developers from manual                                        to generate a series of alternative programs, P10, P20, . . . , Pk0 , Pk0 +1, . . . ,
search for a simple fix in large software. To investigate the dis-                                   Pn0 , Pn+1
                                                                                                             0   that satisfies the following, through an iterative interaction
tribution between simple fixes (one-hunk changes) and complex                                        with the student.
fixes (multiple-chunk changes) of our dataset, we compare each                                       (1) For all odd numbers k , Pk0 is an automatically generated proincorrect program in our dataset with its correct version. Recall                                          gram by the tutoring system, and Pk0 +1 is a program constructed
that our dataset contains both an incorrect program and its correct                                        by the student, using Pk0 as a hint.
version written by the same student. In our dataset, about half of                                   (2) ∀1 ≤ i ≤ n : Pi0  Pi0+1 , where Pi0  P j0 denotes that program P j0
the incorrect programs (46%) are fixed by adding more than 1 hunk                                          is closer to the specification S than Pi0 (one definition of  will
of changes. For these programs requiring complex fixes, the repair                                         be described later).
rate is shown to be 26%, lower than the repair rate for the rest of                                  (3) ∀1 ≤ i ≤ n : Pi0 0 S
the programs (36%).                                                                                  (4) Pn+10    `S

                                                                                                         Notice that in IPT, the final correct version of the program (Pn+1
                                                                                                                                                                        0 )
5       TUTORING PROGRAMMING                                                                         is sought for through a series of feedback generation (represented by
Repair rate of the current APR tools for novice student programs is                                  Pk0 for all odd numbers k ), interspersed with student programming
prohibitively low, as revealed in our experiment (Section 4). Does                                   (represented by Pk0 +1 for all odd numbers k ).
this imply that it is infeasible to use APR for intelligent program-                                     We describe in the following how we tailor APR to IPT. In particming tutoring (IPT)? Or, given that APR was originally not de-                                       ular, we tailor test-driven APR, given that the majority of APR tools
veloped for IPT, is it possible to tune up APR for the purpose of                                    use a test suite as the specification for repair. In test-driven APR, a
IPT?                                                                                                 test suite is used as the specification of the program. That is, given
                                                                                                 4

<!-- page 5 -->

a test suite T and a buggy program P where P 0 T , test-driven APR                  6.2     Tailoring Repair Strategy
generates a repaired program P 0 satisfying P 0 ` T , which denotes                 Partial repairs are generated as hints, not as solutions. Typical hints
P 0 passes all tests in T .                                                         partial repairs can provide are as follows.
                                                                                    (1) Control-flow hints. Students can see that a test can pass by
6.1     Tailoring Repair Policy                                                         changing the control flow of the program — which includes
In IPT described in Def. 6.2, the final version of the program is not                   changing the direction of an if-conditional, skipping over a
reached at once. Instead, a series of intermediate programs are                         loop, and exiting a loop at a different iteration than before.
constructed through iterative interactions between the tutoring
                                                                                    (2) Data-flow hints. Students can see that a test can pass by
system and the student. These intermediate programs Pk0 , while
                                                                                        adding or deleting statements which affects the data flow of
gradually approaching the final version satisfying specification
                                                                                        the program.
S , do not satisfy S (Pk0 0 S ). Similarly, in the test-driven approach
where S is replaced with a test suite T , intermediate programs Pk0 do              (3) Conditional data-flow hints. It is often the case that the datanot pass all tests in T (Pk0 0 T ), while they are gradually approaching                 flow of the program should be changed only under a certain
the final version that passes all tests.                                                 circumstance. In this case, statement addition/deletion can
    In test-driven APR, the partial relation  used in Def. 6.2 can be                   be guarded with a condition. The deleted/added statements
naturally defined as follows. We say Pk0  Pk0 +1 if all tests passed in                 provide data-flow hints, while the guard conditions provide
Pk0 also pass in Pk0 +1 . Similar to test-driven development (TDD), the                  control-flow hints. Note that a data-flow hint can be viewed as
progression of the student can be achieved by gradually passing                          a special case of a conditional data-flow hint where a statement
more tests. While the number of tests may not be a precise measure                       S is guarded with either false (suggesting the deletion of S) or
of student progression, its practicality is high, given that tests are                   true (suggesting the addition of S).
widely used in evaluating student programs. Related but orthogonal                      To facilitate the use of partial repairs as hints, we tailor the reissues are how to construct an effective test suite for the purpose of              pair strategy of APR, following Algorithm 1. Our repair strategy
intelligent tutoring, and in which order each test should be satisfied              searches for a control-flow hint and a conditional data-flow hint
by the program; for instance, given m failing tests and an incomplete               in parallel (a data-flow hint is the special case of a conditional
program, which tests among the m tests should be addressed first?                   data-flow hint). This parallel use of tools is shown in Line 2 of the
These orthogonal issues are not addressed in this initial feasibility               algorithm: controlFix(Pb ,Tp ,Tn ) | | condDataFix(Pb ,Tp ,Tn ), where
study.                                                                              Pb ,Tp , and Tn represent an input buggy program, positive tests
    To implement progressive program construction (P10  P20                       (passing tests), and negative tests (failing tests), respectively. Func-
. . .  Pn0 ), we modify the repair policy of APR as follows. Taking                tion controlFix and condDataFix search for a partial repair that can
as input a student program Pk0 , we generate Pk0 +1 that satisfies Pk0 ≺            be used as a control-flow hint and a (conditional) data-flow hint,
Pk0 +1 . Note that it is not required for Pk0 +1 to pass all tests, unlike in       respectively. Parallel search for a partial repair stops when either a
the original APR. This different repair policy can be implemented                   repair is found or time budget is exhausted.
in an APR tool in a straightforward way by generating a partial                         In function controlFix by which a control-flow hint is searched
repair defined as follows.                                                          for, we invoke in parallel two APR tools, Angelix and Prophet,
                                                                                    both of which have repair operators that can modify the condi-
   Definition 6.3 (Partial Repair). Given n positive tests, where n ≥ 0,
                                                                                    tional expressions of the if/loop statements. We restrict the repair
and m negative tests, where m > 0, a partial repair P 0 satisfies the
                                                                                    space only to conditional expression changes when looking for a
following:
                                                                                    control-flow hint. Meanwhile, in function condDataFix by which a
(1) P 0 passes all n positive tests, and
                                                                                    conditional data-flow hint is searched for, we use a two-step repair
(2) P 0 passes at least one of m negative tests.
                                                                                    process. In the first step, we modify the data-flow of the program
   In comparison, we define a complete repair generated in the                      by adding/deleting/modifying statements such that one of negative
original APR as follows.                                                            tests becomes positive after the modification. At this step, we do
                                                                                    not preserve positive tests; that is, the modified program P 0 may fail
   Definition 6.4 (Complete Repair). Given n positive tests, where
                                                                                    some/all of positive tests. However, in the second step, we refine
n ≥ 0, and m negative tests, where m > 0, a complete repair P 0
                                                                                    P 0 such that the refined program P 00 passes all positive tests. Our
satisfies the following:
                                                                                    refinement process takes place as follows. Given a statement S that
(1) P 0 passes all n positive tests, and
                                                                                    is added or deleted in the first step, we transform S into “if (true)
(2) P 0 passes all m negative tests.
                                                                                    { S }” or “if (false) { S }”, respectively. Similarly, if a statement S is
   The expected usage of partial repairs is to encourage students                   modified into S 0 in the first step, we prepare “if (true) { S’ } else { S }”.
to modify their own incorrect program by taking into account the                    The refined program P 00 is obtained by replacing the tautological
partial repair as a hint. In fact, a partial repair is specialized for the          conditions (true or false) guarding the added/deleted/modified statetests it addresses (the tests that turn from negative to positive after             ment with different expressions with which P 00 passes all positive
the partial repair), the student needs to generalize the partial solu-              tests and the negative tests addressed in the first step. We invoke
tion shown to him or her. By comparing a generated partial repair                   multiple APR tools in parallel in the two-step repair process of findwith the incorrect program, students can see when a particular test                 ing a conditional data-flow hint. In the first step, we invoke four
fails or passes, which can help a student understand why his or her                 tools, that is, GenProg, AE, Prophet, and Angelix (for Prophet and
program fails the test addressed by the partial repair.                             Angelix, we turn off the options that allow conditional expression
                                                                                5

<!-- page 6 -->

Algorithm 1 Partial Repair Generation Using Our Repair Strategy                         found. A repair obtained through the incremental repair approach
Input: buggy program Pb , test suite T                                                  can be useful for graders to whom showing as many changes as
Output: partially repaired program Pr                                                   possible can provide hints about why the student program is wrong.

      . Run Pb with T to find out positive tests Tp and negative tests Tn .             7     EVALUATION
 1: (Tp , Tn ) ← run(Pb , T )
    . Parallel call. Successful termination of one function (termination with
                                                                                        We evaluate the feasibility of using our partial repair algorithm
    a non-NULL value) kills the remaining function.                                     for introductory programming assignments. The following are our
 2: Pr ← controlFix(Pb ,Tp , Tn ) | | condDataFix(Pb ,Tp , Tn )                         research questions.
                                                                                        RQ1 How often are repairs generated when our partial repair
    . Function controlFix searches for a partial repair changing the
    control-flow of the program, using Angelix and Prophet. If a partial
                                                                                        algorithm is employed in addition to the complete repair algorithm
    repair is not found, NULL is returned.                                              of the existing APR tools? A high repair rate is a prerequisite for
 3: function controlFix(Pb ,Tp ,Tn )                                                    using APR for introductory programming assignments. The current
     . Set the repair configuration such that a partial repair changing the             state-of-the-art APR tools fail to generate repairs more often than
    control-flow of the program is searched for.                                        not, as shown in Section 4. How significantly does a new repair
 4:    C ← {cont r ol, par t ial }                                                      strategy allowing both complete and partial repairs improve repair
 5:    return runAngelix(C,Pb ,Tp ,Tn ) | | runProphet(C,Pb ,Tp ,Tn )                   rate?
 6: end function                                                                        RQ2 When are repairs not generated even after employing our
                                                                                        partial repair algorithm? If there are common reasons for those
    . Function condDataFix searches for a partial repair changing the
                                                                                        cases of repair failure, they should be addressed in future tools.
    data-flow and/or the control-flow of the program. If a partial repair is
    not found, NULL is returned.
                                                                                        RQ3 Do tool-generated partial repairs help students in finding a
 7: function condDataFix(Pb ,Tp ,Tn )                                                   solution more efficiently than when repairs are not shown?
     . Set the repair configuration such that a partial repair changing the             RQ4 Similarly, do tool-generated repairs help graders in grad-
    data-flow of the program is searched for.                                           ing student programs more efficiently than when repairs are not
 8:    C ← {dat a, par t ial }                                                          shown?
        . Search for a program Pi that makes at least one of the tests in
    Tn pass, while ignoring Tp . Ti represents a set of tests in Tn that pass              To investigate our research questions, we conduct a tool experi-
    with Pi .                                                                           ment (to address RQ1 regarding repair rate), repair failure analysis
 9:     (Pi , Ti ) ← runGenProg(C,Pb ,Tn ) | | runAE(C,Pb ,Tn ) | | runAn-              (to address RQ2), and user study (to address RQ3 and RQ4).
    gelix(C,Pb ,Tn ) | | runProphet(C,Pb ,Tn )
        . If Pi is found (i.e., Pi != NULL), refine Pi such that all the tests in       7.1    Tool Experiment
    Tp pass.
                                                                                        We developed a tool that implements our partial repair algorithm
10:     if Pi != NULL then
11:          C ← {cont r ol, compl et e }                                               on top of the same four existing APR tools as used in our initial
12:          Pr ← RunAngelix(C,Pi ,Tp ∪ Ti )                                            experiment. We apply our tool to the same dataset as used in
13:     end if                                                                          our initial experiment modulo the incorrect programs for which
14:                                                                                     complete repairs are already generated in the initial experiment.
       . If refinement with Angelix fails (i.e., Pr == NULL), try with                  Recall that the purpose of this tool experiment is to investigate
    Prophet.                                                                            how significantly a new repair strategy allowing both complete and
15:    if Pi != NULL && Pr == NULL then                                                 partial repairs improves repair rate. The experiment was performed
16:        C ← {cont r ol, compl et e }                                                 on the same environment as used for the initial experiment (Intel
17:        Pr ← RunProphet(C,Pi ,Tp ∪ Ti )
                                                                                        Xeon E5-2660 2.60Ghz processor with Ubuntu 14.04 64-bit operating
18:    end if
                                                                                        system and 62GB of memory).
19:    return Pr
20: end function
                                                                                           Table 3 shows the results of our tool experiment. As compared
                                                                                        to our initial experiment that does not allow partial repairs, the
                                                                                        overall repair rate increases from 31% to 57%, showing about 84% of
changes). In the second step where guards are modified, we invoke                       improvement. Repair rate increases significantly across all labs, as
only Prophet and Angelix, since GenProg and AE do not support                           shown in Figure 2. Meanwhile, the average successful repair time
expression-level modifications.                                                         stays as low as 58 seconds.

6.3      Incremental Repair                                                             7.2    Repair Failure Analysis
Our overall repair algorithm optionally allows incremental repair,                      Despite the increase of repair rate after allowing partial repairs,
that is, generating a series of partial repairs incrementally. More                     neither complete repair nor partial repair was generated in 43% of
specifically, a new partial repair Pi+1 is generated based on the                       our subject programs. We compare these 43% of programs with
previous partial repair Pi generated at the i-th iteration. The number                  their correct versions to look for common reasons for repair failure.
of passing tests grows as the iteration proceeds, and the tests passed                  Specifically, for each defect represented by the buggy version Pb
by Pi are also passed by Pi+1 . The iteration proceeds until either                     and the correct version Pc , we obtain the AST differences between
there is no remaining negative (failing) test or a partial repair is not                Pb and Pc using Gumtree [5], an AST differencing tool. We first
                                                                                    6

<!-- page 7 -->

Table 3: The result of an experiment in which partial repairs                                     Table 4: This table shows the distribution of the difference
are sought for in case a complete repair is not found out. The                                    characteristics of the programs (i.e., Pcor r ect − Pbuддy ) for
overall repair rate is about 60%.                                                                 which neither complete nor partial repair is generated by
                                                                                                  the APR tools.
        Lab           # Programs           # Fixed          Repair Rate      Time
                                                                                                           Pcor r ect − Pbuддy         # Instances   Portion
        Lab 3         63                   14               22 %             3s
        Lab 4         117                  61               52 %             27 s                          String                              125   40 %
        Lab 5         82                   52               63 %             85 s                          Array                                44   14 %
        Lab 6         79                   49               62 %             69 s                          Missing Function                     38   12 %
        Lab 7         71                   44               62 %             51 s                          Complex Control                      35   11 %
        Lab 8         33                   28               85 %             99 s                          Unsupported                          30   10 %
        Lab 9         48                   26               54 %             70 s                          Others                               16   5%
        Lab 10        53                   36               68 %             35 s                          Empty Implementation                 12   4%
        Lab 11        55                   33               60 %             77 s                          Wrong Parameters                      6   2%
        Lab 12        60                   35               58 %             52 s                          Wrong Usage                           6   2%
        Total         661                  378              57 %             58 s
                                                                                                  space or a new line. It is observed that this category takes the most
                              Policy    Complete       Partial+Complete
                                                                                                  number of instances of repair failure (40%).
 80
                                                                                                  Array This corresponds to the case where δ involves changes
                                                                                                  in arrays that include array index changes, array size changes,
                                                                                                  adding/deleting array access expressions, and using array lengths
 60                                                                                               in the program.
                                                                                                  Missing Function This corresponds to the case where δ involves
                                                                                                  adding a function call.
 40                                                                                               Complex Control This corresponds to the case where δ involves
                                                                                                  complex control-flow changes that include control-flow changes
                                                                                                  in a nested loop and control-flow changes in multiple conditionals.
 20
                                                                                                  While Angelix and Prophet can change conditional expressions,
                                                                                                  they do not exhaustively consider all possible control-flow changes.
                                                                                                  Unsupported This corresponds to the case where Pc requires
  0
                                                                                                  expressions that cannot be synthesized by the current APR tools
      Lab 3   Lab 4   Lab 5   Lab 6    Lab 7   Lab 8     Lab 9 Lab 10 Lab 11 Lab 12   Total
                                                                                                  such as the expressions involving the modular operator and nonFigure 2: This plot shows the repair rate in percentage                                           linear expressions.
(Y axis) across each individual lab (X axis). The “Com-                                           Empty Implementation This corresponds to the case where the
plete” represents the cases in which only complete repairs                                        main function of Pb is empty or contains only a return statement.
are counted, whereas the “Partial+Complete” represents the                                        We do not label other characteristics for the programs belonging to
cases in which partial repairs are also allowed in case a com-                                    this category.
plete repair does not exist.                                                                      Wrong Parameters This corresponds to the case where δ involves
                                                                                                  changing multiple parameters of a function call expression. While
                                                                                                  Angelix can change multiple expressions, it does not exhaustively
perform manual inspection of the AST differences to derive a set of                               consider all possible combinations.
common characteristics observed in the differences between Pb and                                 Wrong Usage This corresponds to the case where students use
Pc . Then, we detect other such instances in our dataset, using our                               language constructs in a semantically wrong way. This includes misextension of Gumtree where we encode the AST difference patterns                                  takenly adding a semicolon before a for-loop body (i.e., using for(…);
corresponding to the common characteristics we identified. We                                      {…} instead of for(…) {…}), using scanf(…,x) instead of scanf(…,&x)
repeat this process until all programs for which repairs are not                                  where x represents a variable, using ++x when x+1 is required, using
generated are covered. Note that some programs are labeled with                                   ‘x’ when x is required, and using *x when x is required.
multiple characteristics in this process.                                                         Others This covers the rest of the characteristics.
    Table 4 shows our analysis result. The first column categorizes
the characteristics of the differences between the buggy program                                     The fact that the portions of the top two categories (String and
(Pb ) and its corrected version (Pc ). The second and third column                                Array) take more than 50% suggests that it would be most cost
show the number of instances and portion of each category, respec-                                effective to strengthen repair operators that can manipulate strings
tively, by which the table is sorted. The following describes each                                and arrays in future APR tools.
category for Pc − Pb which we represent as δ :
String This corresponds to the case where δ involves changing                                     7.3    User Study
the string constants used in the program, such as adding a missing                                We perform a user study with novice students and graders to see
                                                                                              7

<!-- page 8 -->

(a) Programming Experience       (b) Skill Level for C Programming
                                     On a scale from 1 (Novice) to 5 (Expert)

          Figure 3: Background of Teaching Assistants

(1) whether automatically generated feedback can help students
    solve the problem on their own with the help of these pieces of                       Figure 4: Time taken by students for bug fix task
    feedback.
(2) whether automatically generated feedback can help teaching
    assistants (TAs) to grade submissions efficiently (faster grading)
    and effectively (only small variation in the marks for similar
    submissions.)

   For student study, we selected 5 problems for which had buggy
submissions and the partial repairs generated by our algorithm. We
divided the students into the experimental group for whom the
generated repairs are presented and the control group for whom
the repairs are not presented. Repairs are presented in the form of
a comment around the repaired lines of the buggy submission. We
asked each student to fix one randomly chosen buggy submission.
The study was unannounced, that is, the task was provided as a
bonus question along with other regular assignment problems. The                                 Figure 5: Time for the grading by TAs
weight of the fix-task was kept low so that it does not impact the
overall grade of the students in the course. The participation was                  Table 5: Analysis of TA Grading Time. “Yes” TAs correspond
voluntary, and in total 263 students submitted their completed pro-                 to those who answered in the post-study survey that repairs
grams (140 students in the without-repair group, and 123 students                   were useful, while “No” TAs answered conversely.
in the with-repair group).                                                          Grading     All TAs                  “Yes” TAs              “No” TAs
   Similarly, to estimate the impact of repairs on the grading task,                Time    Without     With          Without    With        Without    With
we did a study of 35 TAs. Figure 3 summarizes the background of                     (sec)    Repair Repair             Repair Repair          Repair Repair
these TAs, which we collected using a pre-study survey. For the                     Average   173.76   135.41           155.08   124.83        191.40  145.39
study, we randomly collected 43 buggy submissions from the subset                   Median    150.95   133.68           120.70   126.90        166.87  144.85
of our dataset for which our algorithm successfully generates either                Stdev      96.70    40.88            99.98    40.30         92.82    39.96
complete or partial repairs. These 43 buggy submissions correspond
to 8 different programming problems. We asked the TAs to grade                      repairs are shown, the students tend to solve the problems more
these submissions. The TAs were divided into two groups. The first                  slowly, while the TAs tend to grade the problems more quickly. We
group was given 22 tasks (set A) without repair, and 21 tasks (set                  conjecture that these opposite trends between novice students and
B) with repairs, while the second group was conversely given set A                  TAs are due to their different levels of expertise and the format
with repairs, and set B without repairs. We compared the time taken                 of feedback. In our post-study survey, we asked TAs (1) how do
and marks assigned by the TAs for these task. The reference marks                   you categorize the errors of the program based on the suggested
for these submissions were provided by the instructor who did                       repair? and (2) what kind of modifications are necessary in the
not participate in the study, and did not have access to the repairs.               suggested repair to obtain a correct solution? The results are shown
With TAs, we also conducted a post-study survey to understand                       in Figure 6. In the first question, the majority of TAs identified the
the experience of TAs with repairs.                                                 errors in loops/conditionals (see Figure 6(a)), while in the second
   Figure 4 and Figure 5 respectively show the distribution of time                 question, the most number of answers were given to the changes in
taken by the students for the solving task, and time taken by the                   loops/conditionals (see Figure 6(b)). These results suggest that TAs
TAs for the grading task. In both figures, time is shown in seconds.                are capable of generalizing suggested repairs that are overly speIn both figures, the X axis shows the problem IDs and Y axis the                    cialized to the tests. It is likely that this generalization capability of
time taken. We found that repairs affect novice students and TAs                    TAs helps them finish the grading tasks more efficiently. However,
differently. While the problem solving time of the students tends to                novice students do not seem to know how to effectively make use
increase in the group where repairs are shown, the grading time of                  of suggested repairs, unlike TAs. Post-processing of repairs would
the TAs tends to decrease when repairs are shown. That is, when                     be necessary for novice students.
                                                                                8

<!-- page 9 -->

ID   Description
                                                                    CR1 Floating Point Operations
                                                                    CR2 Array Accesses
                                                                    CR3 Library Functions
                                                                    CR4 User defined Functions
                                                                    CR5 Missing Character
                                                                    CR6 Loops
                                                                    CR7 Conditionals
                                                                    CR8 Missing Whitespace in the Output
                                                                    CR9 Missing Values in the Output
                                                                    CR10 String Modifications
                                                                    CR11 Others
                                                     (a) Error categories identified by TAs

                                                                    ID Description
                                                                    CH1 Fix Constants
                                                                    CH2 Fix Operators
                                                                    CH3 Fix condition for Conditionals or Loops
                                                                    CH4 Fix Array Indices
                                                                    CH5 Insert/Delete Character (e.g., ;, &)
                                                                    CH6 Formatting the Output (whitespaces)
                                                                    CH7 Others
                                                        (b) Changes suggested by TAs

                                           Figure 6: Results of the post-study survey for TAs

                                                                            not useful (the No group). Given that the average grading time is
                                                                            smaller in the Yes group, high performers tend to feel more strongly
                                                                            that the suggested repairs are useful. In both groups, the average
                                                                            grading time decreases when repairs are shown. Also notably, the
                                                                            standard deviation decreases in both groups, indicating that the gap
                                                                            between high performers and low performers becomes narrower
                                                                            when repairs are shown.
                                                                               Figure 7 shows the marks awarded by the TAs for 15 randomly
                                                                            picked submissions out of 43 tasks for which reference marks were
                                                                            provided by the instructor who did not participate in the study,
                                                                            without looking at the generated repairs used in the study. In the
                                                                            graph, the X-axis and Y-axis show, respectively, the problem IDs and
                                                                            marks awarded (between 0 and 20). The overall trends are similar
                                                                            among the group for whom repairs are presented (experimental
                                                                            group), the group for whom repairs are not presented (control
                                                                            group), and the independent instructor. In majority of the cases
                                                                            the absolute difference between the experimental group and the
      Figure 7: Distribution of marks assigned by TAs                       control group is not much: ≤ 1 for 22/43 cases and ≤ 2 for 30/43
                                                                            cases. Meanwhile, in our student study, most of the students fix
   Table 5 shows a closer look at the grading performance of TAs.           the buggy submissions correctly, regardless of whether the repairs
The first column (All TAs) shows the performance statistics for all         are shown or not (94% of correct answer rate when repairs are not
TAs (both without repair and with repair), and the second column            shown, and 95% when repairs are shown).
(“Yes” TAs) and the third column (“No” TAs) show the statistics for
                                                                            8   THREATS TO VALIDITY
those who said in the post-study survey that the suggested repairs
are useful and not useful, respectively. Half of the TAs answered the       In our tool experiments, one of APR tools, GenProg, uses a random
repairs are useful (the Yes group) and the rest of the half answered        algorithm (genetic programming), which can produce different re-
                                                                            sults for each run. To mitigate this threat, we applied the same seed
                                                                        9

<!-- page 10 -->

to GenProg in our initial experiment (Section 4) and the second                (similar, but not identical, changes made in many program locatool experiment (Section 7.1). Also, the fact that the rest of the APR         tions) are learned from the past program changes. Meanwhile,
tools employed for our experiments (AE, Prophet, and Angelix) use              DeepFix applies deep learning to the correction of syntactic errors
deterministic repair algorithm further mitigates this threat. Our              that cause compilation failure. While learning-based approaches
repair failure analysis (Section 7.2) may be restricted by the differ-         can complement the existing approaches when the previous subence categories to which our analysis tool categorizes. To mitigate            missions of a programming assignment are available (e.g., an APR
this threat, we manually inspected the differences and added new               tool, Prophet [21], used in our study also learns a repair model from
categories when the previously used categories were not sufficient.            human patches), their applicability and effectiveness are restricted
Our dataset, while collected from the actual novice students tak-              by the availability and the quality of the previous submissions.
ing an introductory program course, may not be representative                     Automated program repair (APR) is fully automatic unlike some
of all student programs. Similarly, in our user study, participating           approaches requiring additional input from the instructor, such
students and TAs may not represent all novice students and graders.            as an error model and multiple reference programs from multiple
                                                                               clusters. In APR, it is sufficient to provide a student program and a
9   RELATED WORK                                                               test suite. Although generated repairs can be imperfect and overly
Many different techniques have been applied to automated feed-                 specialized to the provided test suite [38], this issue is gradually
back generation, and each technique has different advantages and               addressed in recent work of APR [4, 18, 21, 23, 42]. Meanwhile,
disadvantages. Program equivalence checking is used in [14] where              fault localization can also be used to provide hints to students, as
behavioral difference between a student program and its reference              suggested in [3]. In fact, APR also performs fault localization in
program (differences in input-output relations) is reported to the stu-        the sense that APR performs fault localization before synthesizing
dent as feedback. Since program equivalence checking is generally              a fix. Furthermore, students can also see how a previously failing
undecidable, [14] performs equivalence checking in a constrained               test passes after fix, which provides an additional hint.
manner — that is, a reference program that is structurally similar to             There have been several user studies in the area of program
the given student program is used when checking the equivalence.               debugging and repair [15, 30, 40]. Unlike these user studies conThis reference program can be obtained either manually (the in-                cerning the productivity of professional developers, our study is
structor prepares a reference program that is structurally similar to          conducted with different target of users, that is, novice students
the student program) or semi-automatically (the instructor selects             and graders. Overall, our study provides holistic information about
one of correct student programs that are grouped into the same                 the feasibility of using APR for introductory programming assigncluster). Since this approach based on program equivalence uses a              ments, including how often repairs are generated, why repairs are
reference program as a specification, it can generate feedback even            failed to be generated, and how useful generated repairs are for
when there is no failing test manifesting the error. However, this             students and graders.
approach requires a reference program that is structurally similar
to the given student program. While such a structurally similar
program can be searched for among student programs that pass all
tests, it is non-trivial for the instructor to validate the correctness        10    CONCLUSION
of a program, and a validation mistake causes the tool to generate             In this paper, we have explored the possibility of using APR as
false feedback to the students.                                                a feedback generation engine of intelligent tutoring systems for
   A model-based approach is used in [37] where an instructor-                 introductory programming. We have performed a feasibility study
given error model describing possible student errors defines how               with four state-of-the-art APR tools (GenProg, AE, Prophet, and
the given incorrect program is allowed to be modified. To search for           Angelix) and real student programs collected from a course on introa correct modification efficiently, program synthesis technique is             ductory programming. Although out-of-the-box application of APR
employed. While an error model can capture some common student                 tools seems infeasible due to the low repair rate, we have shown
errors and hence can guide feedback generation, it also restricts              that repair rate can be boosted by tailoring the repair policy and
the search for feedback only to the common errors described in                 strategy of APR to the needs of intelligent tutoring. Most notably,
the error model. The fact that an error model should be prepared               adopting a partial repair policy akin to the next-step hint generbeforehand by the instructor is another disadvantage.                          ation advocated in the education field seems effective in terms of
   Static analysis is used in [1, 43] where dependence graphs ex-              improving feedback generation rate. We have also shown through a
tracted from a student program and a reference program are com-                repair failure analysis that repair failures are often caused by a few
pared to each other, in order to identify a statement of the student           common reasons. Further improvement of feedback generation rate
program that can potentially cause semantic difference from the                is expected by strengthening repair operators manipulating strings
reference program. As usual in conservative static analysis, these             and arrays in future APR tools. Lastly, we have shown our user
approaches can guarantee not to miss a semantic error, while as                study results performed with novice students and graders (TAs).
a flip side, an error can be falsely reported. In [6], ASTs (abstract          In contrast to the TAs who use the suggested repairs as hints to
syntax trees) are used as analysis representation. Program transfor-           efficiently complete the grading tasks, the novice students do not
mation rules are extracted by analyzing necessary AST changes.                 seem to know how to effectively make efficient use of suggested
   A learning-based approach is used in Refazer [36] and Deep-                 repairs to correct their programs. We leave as future work a study
Fix [13]. Refazer learns programs transformation rules from the                of effective post-processing of repairs to transform them to hints
past program changes, similar to [25, 26] where systematic edits               more comprehensible to novice students.
                                                                          10

<!-- page 11 -->

REFERENCES                                                                                   [22] Fan Long and Martin C. Rinard. 2016. An analysis of the search spaces for
 [1] Anne Adam and Jean-Pierre H. Laurent. 1980. LAURA, A System to Debug                         generate and validate patch generation systems. In ICSE. 702–713.
     Student Programs. Artif. Intell. 15, 1-2 (1980), 75–122.                                [23] Sergey Mechtaev, Jooyong Yi, and Abhik Roychoudhury. 2015. DirectFix: Looking
 [2] Tiffany Barnes and John C. Stamper. 2008. Toward Automatic Hint Generation                   for Simple Program Repairs. In ICSE. 448–458.
     for Logic Proof Tutoring Using Historical Student Data. In Intelligent Tutoring         [24] Sergey Mechtaev, Jooyong Yi, and Abhik Roychoudhury. 2016. Angelix: scalable
     Systems. 373–382.                                                                            multiline program patch synthesis via symbolic analysis. In ICSE. 691–701.
 [3] Geoff Birch, Bernd Fischer, and Michael Poppleton. 2016. Using Fast Model-              [25] Na Meng, Miryung Kim, and Kathryn S. McKinley. 2011. Systematic editing:
     Based Fault Localisation to Aid Students in Self-Guided Program Repair and to                generating program transformations from an example. In PLDI. 329–342.
     Improve Assessment. In Proceedings of the 2016 ACM Conference on Innovation             [26] Na Meng, Miryung Kim, and Kathryn S. McKinley. 2013. LASE: locating and
     and Technology in Computer Science Education, ITiCSE 2016. 168–173.                          applying systematic edits by learning from examples. In ICSE. 502–511.
 [4] Loris D’Antoni, Roopsha Samanta, and Rishabh Singh. 2016. Qlose: Program                [27] Douglas C. Merrill, Brian J. Reiser, Shannon K. Merrill, and Shari Landes. 1995.
     Repair with Quantitative Objectives. In CAV. 383–401.                                        Tutoring: Guided Learning by Doing. Cognition and Instruction 13, 3 (1995),
 [5] Jean-Rémy Falleri, Floréal Morandat, Xavier Blanc, Matias Martinez, and Martin             315–372.
     Monperrus. 2014. Fine-grained and accurate source code differencing. In ASE.            [28] Hoang Duong Thien Nguyen, Dawei Qi, Abhik Roychoudhury, and Satish Chan-
     313–324.                                                                                     dra. 2013. SemFix: program repair via semantic analysis. In ICSE. 772–781.
 [6] Elena L. Glassman, Jeremy Scott, Rishabh Singh, Philip J. Guo, and Robert C.            [29] Luc Paquette, Jean-François Lebeau, Gabriel Beaulieu, and André Mayers. 2012.
     Miller. 2015. Data-Driven Hint Generation in Vast Solution Spaces: a Self-                   Automating Next-Step Hints Generation Using ASTUS. In Intelligent Tutoring
                                                                                                  Systems. 201–211.
     Improving Python Programming Tutor. International Journal of Artificial Intelli-
                                                                                             [30] Chris Parnin and Alessandro Orso. 2011. Are automated debugging techniques
     gence in Education 27, 1 (2015), 37–64.
                                                                                                  actually helping programmers?. In ISSTA. 199–209.
 [7] Elena L. Glassman, Jeremy Scott, Rishabh Singh, Philip J. Guo, and Robert C.
                                                                                             [31] Yu Pei, C.A. Furia, M. Nordio, Yi Wei, B. Meyer, and A. Zeller. 2014. Automated
     Miller. 2015. OverCode: Visualizing Variation in Student Solutions to Pro-
                                                                                                  Fixing of Programs with Contracts. IEEE Transactions on Software Engineering
     gramming Problems at Scale. ACM Trans. Comput.-Hum. Interact. 22, 2 (2015),
                                                                                                  40, 5 (May 2014), 427–449.
     7:1–7:35.
                                                                                             [32] Chris Piech, Mehran Sahami, Jonathan Huang, and Leonidas Guibas. 2015. Au-
 [8] Claire Le Goues, Michael Dewey-Vogt, Stephanie Forrest, and Westley Weimer.
                                                                                                  tonomously Generating Hints by Inferring Problem Solving Policies. In Proceed-
     2012. A systematic study of automated program repair: Fixing 55 out of 105 bugs
                                                                                                  ings of the Second ACM Conference on Learning @ Scale. 195–204.
     for $8 each. In ICSE. 3–13.
                                                                                             [33] Leena M. Razzaq, Neil T. Heffernan, and Robert W. Lindeman. 2007. What Level
 [9] Sebastian Gross, Bassam Mokbel, Benjamin Paaßen, Barbara Hammer, and Niels
                                                                                                  of Tutor Interaction is Best?. In Artificial Intelligence in Education. 222–229.
     Pinkwart. 2014. Example-based feedback provision using structured solution
                                                                                             [34] Kelly Rivers and Kenneth R. Koedinger. 2013. Automatic Generation of Program-
     spaces. IJLT 9, 3 (2014), 248–280.
                                                                                                  ming Feedback; A Data-Driven Approach. In Proceedings of the Workshops at the
[10] Zhongxian Gu, Earl T. Barr, David J. Hamilton, and Zhendong Su. 2010. Has
                                                                                                  16th International Conference on Artificial Intelligence in Education AIED 2013,
     the Bug Really Been Fixed?. In Proceedings of the 32Nd ACM/IEEE International
                                                                                                  Memphis, USA, July 9-13, 2013.
     Conference on Software Engineering - Volume 1 (ICSE ’10). 55–64.
                                                                                             [35] Kelly Rivers and Kenneth R. Koedinger. 2014. Automating Hint Generation with
[11] Sumit Gulwani, Ivan Radicek, and Florian Zuleger. 2014. Feedback generation for
                                                                                                  Solution Space Path Construction. In Intelligent Tutoring Systems. 329–339.
     performance problems in introductory programming assignments. In Proceedings
                                                                                             [36] Reudismam Rolim, Gustavo Soares, Loris D’Antoni, Oleksandr Polozov, Sumit
     of the 22nd ACM SIGSOFT International Symposium on Foundations of Software
                                                                                                  Gulwani, Rohit Gheyi, Ryo Suzuki, and Bjoern Hartmann. 2017. Learning Syn-
     Engineering, (FSE-22), Hong Kong, China, November 16 - 22, 2014. 41–51.
                                                                                                  tactic Program Transformations from Examples. In ICSE. To appear.
[12] Philip J. Guo. 2015. Codeopticon: Real-Time, One-To-Many Human Tutoring for
                                                                                             [37] Rishabh Singh, Sumit Gulwani, and Armando Solar-Lezama. 2013. Automated
     Computer Programming. In Proceedings of the 28th Annual ACM Symposium on
                                                                                                  feedback generation for introductory programming assignments. In PLDI. 15–26.
     User Interface Software & Technology, UIST 2015, Charlotte, NC, USA, November
                                                                                             [38] Edward K. Smith, Earl T. Barr, Claire Le Goues, and Yuriy Brun. 2015. Is the cure
     8-11, 2015. 599–608.
                                                                                                  worse than the disease? overfitting in automated program repair. In ESEC/FSE.
[13] Rahul Gupta, Soham Pal, Aditya Kanade, and Shirish Shevade. DeepFix: Fixing
                                                                                                  532–543.
     Common C Language Errors by Deep Learning. In AAAI 2017. To appear.
                                                                                             [39] Elliot Soloway, Beverly Park Woolf, Eric Rubin, and Paul Barth. 1981. Meno-II:
[14] Shalini Kaleeswaran, Anirudh Santhiar, Aditya Kanade, and Sumit Gulwani. 2016.
                                                                                                  An Intelligent Tutoring System for Novice Programmers. In IJCAI. 975–977.
     Semi-supervised verified feedback generation. In FSE. 739–750.
                                                                                             [40] Yida Tao, Jindae Kim, Sunghun Kim, and Chang Xu. 2014. Automatically gener-
[15] Shalini Kaleeswaran, Varun Tulsian, Aditya Kanade, and Alessandro Orso. 2014.
                                                                                                  ated patches as debugging aids: a human study. In FSE. 64–74.
     MintHint: automated synthesis of repair hints. In ICSE. 266–276.
                                                                                             [41] Westley Weimer, Zachary P. Fry, and Stephanie Forrest. 2013. Leveraging pro-
[16] Dongsun Kim, Jaechang Nam, Jaewoo Song, and Sunghun Kim. 2013. Automatic
                                                                                                  gram equivalence for adaptive program repair: Models and first results. In ASE.
     Patch Generation Learned from Human-written Patches. In Proceedings of the
                                                                                                  356–366.
     2013 International Conference on Software Engineering (ICSE ’13). 802–811.
                                                                                             [42] Yingfei Xiong, Jie Wang, Runfa Yan, Jiachen Zhang, Shi Han, Gang Huang, and
[17] John R. Koza. 1993. Genetic programming - on the programming of computers by
                                                                                                  Lu Zhang. 2017. Precise Condition Synthesis for Program Repair. In ICSE. To
     means of natural selection. MIT Press.
                                                                                                  appear.
[18] Xuan-Bach D. Le, David Lo, and Claire Le Goues. 2016. History Driven Program
                                                                                             [43] Songwen Xu and Yam San Chee. 2003. Transformation-Based Diagnosis of
     Repair. In SANER. 213–224.
                                                                                                  Student Programs for Programming Tutoring Systems. IEEE Trans. Software Eng.
[19] C. Le Goues, ThanhVu Nguyen, S. Forrest, and W. Weimer. 2012. GenProg: A
                                                                                                  29, 4 (2003), 360–384.
     Generic Method for Automatic Software Repair. IEEE Transactions on Software
                                                                                             [44] Jifeng Xuan, Matias Martinez, Favio Demarco, Maxime Clement, Sebastian
     Engineering 38, 1 (Jan 2012), 54–72.
                                                                                                  R. Lamelas Marcote, Thomas Durieux, Daniel Le Berre, and Martin Monper-
[20] Fan Long and Martin Rinard. 2015. Staged program repair with condition syn-
                                                                                                  rus. 2017. Nopol: Automatic Repair of Conditional Statement Bugs in Java
     thesis. In ESEC/FSE. 166–178.
                                                                                                  Programs. IEEE Trans. Software Eng. 43, 1 (2017), 34–55.
[21] Fan Long and Martin Rinard. 2016. Automatic patch generation by learning
     correct code. In POPL. 298–312.

                                                                                        11
