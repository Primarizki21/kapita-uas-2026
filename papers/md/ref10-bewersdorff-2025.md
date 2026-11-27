<!-- source: pdf/ref10-bewersdorff-2025.pdf; pages: 22; converter: pdftotext -layout -->

# ref10-bewersdorff-2025

<!-- page 1 -->

Taking the Next Step with Generative Artificial Intelligence:
                                         The Transformative Role of Multimodal Large Language Models in
                                         Science Education
                                         ARNE BEWERSDORFF1∗ , CHRISTIAN HARTMANN1 , MARIE HORNBERGER1 , KATHRIN
                                         SESSLER1 , MARIA BANNERT1 , ENKELEJDA KASNECI1 , GJERGJI KASNECI1 , XIAOMING
                                         ZHAI2 , and CLAUDIA NERDEL1 ,
                                         1 TUM School of Social Sciences and Technology, Technical University of Munich, Germany and
                                         2 AI4STEM Education Center & Department of Mathematics, Science, and Social Studies Education, University of

arXiv:2401.00832v3 [cs.AI] 19 Sep 2024
                                         Georgia, USA
                                         The integration of Artificial Intelligence (AI), particularly Large Language Model (LLM)-based systems, in education has shown
                                         promise in enhancing teaching and learning experiences. However, the advent of Multimodal Large Language Models (MLLMs) like
                                         GPT-4 with vision (GPT-4V), capable of processing multimodal data including text, sound, and visual inputs, opens a new era of
                                         enriched, personalized, and interactive learning landscapes in education. This paper derives a theoretical framework for integrating
                                         MLLMs into Multimodal Learning. This framework serves to explore the transformative role of MLLMs in central aspects of
                                         science education by presenting exemplary innovative learning scenarios. Possible applications for MLLMs range from content
                                         creation to tailored support for learning, fostering engagement in scientific practices, and providing assessments and feedback.
                                         These applications are not limited to text-based and uni-modal formats but can be multimodal, thus increasing personalization,
                                         accessibility, and potential learning effectiveness. Despite the many opportunities, challenges such as data protection and ethical
                                         considerations become salient, calling for robust frameworks to ensure responsible integration. This paper underscores the necessity
                                         for a balanced approach in implementing MLLMs, where the technology complements rather than supplants the educators’ roles,
                                         ensuring an effective and ethical use of AI in science education. It calls for further research to explore the nuanced implications of
                                         MLLMs for educators and to extend the discourse beyond science education to other disciplines. Through developing a theoretical
                                         framework for the integration of MLLMs into Multimodal Learning and exploring the associated potentials, challenges, and future
                                         implications, this paper contributes to a preliminary examination of the transformative role of MLLMs in science education and
                                         beyond.

                                         Keywords: Artificial Intelligence, Large Language Models (LLMs), ChatGPT, Multimodal Learning, Cognitive Theory of
                                         Multimedia Learning, Science Education

                                         1   INTRODUCTION
                                         Science education encompasses a broad spectrum of activities, from acquiring scientific knowledge and engaging
                                         in scientific practices to effective communication about scientific findings and ideas (US: NRC [2012]). These
                                         activities are essential to prepare students for the complex, multifaceted challenges they will encounter in their
                                         future lives [OECD 2018] and, therefore, contribute to the 21st-century competencies (e.g., Kay and Dardis
                                         [2016]; for science education: McComas [2014]). The essence of science learning is inherently multimodal, which
                                         requires students to engage in science and engineering practices with different modalities: reading and writing
                                         scientific explanations or arguments, interpreting diagrams, drawing models, flowcharts, diagrams, analyzing and
                                         visualizing data, and designing solutions. These activities facilitate the understanding of scientific knowledge and
                                         improve domain-specific competencies [Doran et al. 2021; Lemke 1998; Van Leeuwen and Kress 1990]. Additionally,
                                         engaging in these activities requires students to seamlessly shift between different modes. Representations such
                                         as images, graphics, tables, technical symbols, formulas, equations, process workflows, graphs, videos, and audio
                                         data are essential learning modes in the learning process. This multimodal nature of science learning demands

                                         ∗ Corresponding author. Email: arne.bewersdorff@tum.de

<!-- page 2 -->

2   • Bewersdorff et al., 2024

science educators to facilitate learning with multimodal materials and provide students with opportunities to
engage in multimodal activities.
   Aligned with the multimodal nature of science itself, research has documented evidence regarding the effectiveness of multimodal learning for fostering learning outcomes in science education. "Multimodal learning" (as
defined and used herein) has a cognitive foundation based on the multimedia learning theory (CTML) posited
by Mayer (e.g., Mayer [1997, 2021]). Combining multimodal representations like text and images can enhance
knowledge acquisition, improving hence the knowledge pieces into a coherent multi-faceted mental model.
In alignment with findings from [Mayer 1997], Schnotz and Bannert [2003] provided strong evidence that
multimodal approaches are effective in promoting (science) learning. This is because, human beings learn via
different information channels and each channel can bear certain amount of working load. Learners struggle
when information is intensified and provided in a single modality. Multimodal learning offers opportunities for
learners to reduce the cognitive load for each channel. Despite this potential, researchers found that students
seldom have the opportunity to engage in high-quality multimodal learning due to the shortage of materials that
teachers could generate and provide.
   With the latest advances in Artificial Intelligence (AI), specifically in generative AI, Multimodal Large Language
Models (MLLMs) have shown great potential to address this gap. MLLMs are a subset of AI models focusing on
processing and generating human-like text, images, videos, audio, etc., enabling thus a wide range of applications
from content creation to problem-solving [Bommasani et al. 2021]. They can also transform unstructured data
into structured content and vice versa [Borisov et al. 2022b]. MLLMs such as GPT-4 or Gemini enable educators
to generate learning resources (e.g., lesson plans (Lee et al., 2024)), understand scoring rubrics, and assign scores
to students’ written responses or drawn models, meeting the needs of multimodality in science education [Lee
and Zhai 2023].
   In this article, we articulate the potentials and challenges of MLLMs in reshaping the science learning processes
and environments. Building upon Mayer’s CTML, we first develop an AI-enhanced multimodal learning framework
and then present a series of exemplary scenarios where MLLMs are used to increase the modalities of learning,
including instructional strategies and design, student engagement, assessment, and feedback. We also demonstrate
the capacity of MLLMs to provide adaptive multimodal learning support to students with diverse needs. At last,
we discuss the challenges related to implementing and applying MLLMs in the classroom, such as data protection
and ethical concerns, which have become increasingly pressing with MLLMs

2 REVIEW OF THE LITERATURE
2.1 Core Elements of Science Education
Science education is crucial in preparing informed citizens capable of navigating an increasingly complex world
[OECD 2018]. This education involves imparting a comprehensive understanding of core scientific concepts and
crosscutting ideas essential for building a solid foundation in science [NRC 2012]. Alongside this robust content
knowledge, the development of scientific thinking and practical skills is critical. Engaging students in scientific
inquiry and hands-on investigations not only cultivates their critical thinking but also equips them with practical
abilities essential for scientific practices [Bybee 1997; Flick 1993]. Moreover, such an approach may also foster
their creativity, enabling them to devise effective solutions for ill-structured problems [Hathcock et al. 2015].
Central to science education is also the emphasis on effective communication skills. Students should be able to
articulate and communicate complex scientific ideas with clarity and precision [NRC 2012].
   Central tasks for educators are creating engaging content and empowering students’ learning. In science
education, the latter involves not only fostering the acquisition of content knowledge but also encouraging
engagement in scientific practices and the communication of scientific findings, insights, and ideas. Assessment

<!-- page 3 -->

Taking the Next Step with Generative Artificial Intelligence:
                                      The Transformative Role of Multimodal Large Language Models in Science Education • 3

and providing effective feedback are crucial tasks for educators. These three central aspects of science education
will guide the presentation of the exemplary potentials of MLLMs in Chapter 3.

2.2   Large Generative AI Models
Large Language Models. LLMs are a subset of AI models focusing on processing and generating human-like
text, enabling thus a wide range of applications from content creation to problem-solving [Brown et al. 2020].
Those deep learning architectures are characterized by their capacity to process and interpret context, generate
coherent responses, and provide textual content in real time.
   Incorporating human feedback through the training of reward models and applying reinforcement learning in
the fine-tuning step [Lee et al. 2023b; Ouyang et al. 2022] has significantly enhanced the generation of human-like
language that is aligned with social norms and goals and has led to the success of today’s popular language
models by OpenAI, ChatGPT and GPT-4 [OpenAI 2023]. The PaLM models [Anil et al. 2023; Chowdhery et al.
2022] from Google are setting a focus on a smaller and denser architecture, achieving similar performance. Also,
in the open-source landscape, there are strong competitors like Meta’s LLaMA model [Touvron et al. 2023a,b],
and the Falcon-40B architecture [Penedo et al. 2023]. These models have sparked further development, with
researchers fine-tuning them and creating open-source variants like Vicuna [Zheng et al. 2023] and Alpaca [Taori
et al. 2023].
   The impact of these LLMs has been profound and led to novel advances across various industries. They have
enabled innovative approaches in areas such as healthcare [Chintagunta et al. 2021; Enarvi et al. 2020], finance
[Dowling and Lucey 2023], journalism [Pavlik 2023], creative writing [Yuan et al. 2022], and even in scientific
discovery [Romera-Paredes et al. 2023], demonstrating the strength and versatility of LLMs. The advances in the
generation of human-like texts have opened up new opportunities and challenges in different domains [Kaddour
et al. 2023]. This includes a meaningful and constructive application in educational contexts, considering remaining issues like correct mathematical reasoning [Imani et al. 2023a], or possible hallucinations in the output [Ji
et al. 2023a]. Research continues to address these challenges while also improving their explainability to increase
trust and reliability in the model outputs [Wu et al. 2023c]. While LLMs have the potential to significantly impact
text-based learning (e.g., Bewersdorff et al. [2023a]; Küchemann et al. [2023]; Seßler et al. [2023]), the advent of
MLLMs promises to extend these benefits to include visual, auditory, and other sensory data modalities.

Multimodal Large Language Models. Building upon the foundation of LLMs, MLLMs are a further advancement
considering their ability to process and generate content across various data types, including text, images, audio,
and video [Bommasani et al. 2021]. However, these models are built to understand, interpret, and respond to
multiple modalities, enriching context information beyond merely text-based capabilities. Much initial research
focuses on the combination of visual and textual understanding as a multimodal input, yet they predominantly
generate output in text form only [Alayrac et al. 2022; Huang et al. 2023; Ye et al. 2023; Zhu et al. 2023]. To
accomplish this joint understanding of textual and visual input, developers often integrate existing image
encoders with pre-trained LLMs. They enable this combination by incorporating additional modules that project
the different data forms into a shared embedding space [Li et al. 2023b; Liu et al. 2023; Zhang et al. 2023c].
   However, the capabilities of MLLMs are not limited to images and text; they can also process combinations of
text and video data [Li et al. 2023b; Maaz et al. 2023]. For example, this can be achieved by dissecting video into
audio and a series of images, then encoding and embedding each element separately to capture the context of the
video format [Zhang et al. 2023c]. Taking a more comprehensive approach, multimodal inputs can also move
beyond mere dual-modality and include additional sensor data [Driess et al. 2023] or speech [Chen et al. 2023].
An example of this advancement is PandasGPT [Su et al. 2023], which integrates six different modalities as input
for LLMs.

<!-- page 4 -->

4 •    Bewersdorff et al., 2024

   Despite the proficiency of LLMs in processing multimodal context, they are currently mostly designed to
output information solely in textual format. By combining visual foundation models [Wu et al. 2023a], audio
foundation models [Huang et al. 2023], or both [Shen et al. 2023], LLMs can act as a sophisticated ’controller’
between data types. This allows them to intelligently invoke specific AI models as needed, marking a preliminary
step toward generating multimodal outputs.
   Enhancements in multimodal capabilities, such as more advanced structures for audio processing [Zhang
et al. 2023a], have the potential to significantly boost performance. The concept of a singular model capable of
handling text, images, audio, and video for both input and output is still relatively nascent. Recently, Wu et al.
published NExT-GPT as a general-purpose any-to-any open-source MLLM [Wu et al. 2023b] and OpenAI released
GPT-4 Vision [OpenAI 2023] and GPT-4 Turbo1 , marking an important further development in this research.
Also, Google announced an new LLM-based AI system they named Gemini, which is, according to Google
"built from the ground up for multimodality - reasoning seamlessly across text, images, video, audio, and code"
[DeepMind 2023]. This kind of reasoning in combination with other types of deep learning and explainability
approaches [Borisov et al. 2022a; Rombach et al. 2022; Wu et al. 2020] has the potential to advance science [Wong
et al. 2023] and education. Often, these AI systems are labeled Multimodal Foundation Models [Li et al. 2023a].
Following Fu et al. [2023], we will use the term ’Multimodal Large Language Models’ in our paper.

2.3    Adaptive Multimodal Learning
Information processing occurs through various channels, each handling different forms of information, such as
spoken or written language or images. The dual nature of information (verbal vs. non-verbal) and the associated
(specific) processing of different information types is called multimodality. The empirically well-supported idea
that combining multiple modalities can enhance knowledge acquisition is documented in Mayer’s theory of
multimedia learning [Mayer 1997, 2021] as well as in Schnotz & Author’s theory of text-picture integration
[Schnotz and Bannert 2003]. Based on cognitive models of information processing, such as Paivio’s Dual Coding
Theory [Paivio 1991], the so-called multimedia effect is the well-supported hypothesis that active processing of
both verbal (textual) and non-verbal (visual) information enhances integration into a coherent mental model
(for a recent meta-analysis of the multimedia effect, see Hu et al. [2021]). Knowledge acquisition becomes more
complete and less ambiguous and, thus, more effective when learners construct mental models from different
modalities. Different representations can complement each other or even lead to a better overall understanding.
For example, an image of a human skeleton or the depiction of an enzymatic reaction could be more effective and
easier to understand than a written description, particularly when considering the time required to process the
information. In summary, combining textual and pictorial information can effectively support learning. This can
be further specified by the Cognitive Theory of Multimedia Learning (CTML).
   According to CTML, multimodal representation enables the selection, organization, and integration of learning
content into a coherent mental model [Mayer 2021]. Learners first select relevant information from the presented
material to focus their attention on. The selected information is then organized in the learner’s mind into coherent
structures, and finally, learners integrate the organized information with their existing knowledge to make sense
of it. For instance, according to the signaling principle (cf. van Gog [2014]), learners often have difficulty selecting
important information in learning materials, so they need to be supported in their search to avoid unnecessary
cognitive load, especially in text-image relations (for a meta-analysis of different studies on the signaling principle,
see Richter et al. [2016]). Previous research has shown that signaling, i.e., separate selection aids, can hinder
learning, especially for learners with at least sufficient prior knowledge (e.g., Richter and Scheiter [2019]).
   Second, learners have to organize their learning materials, i.e., text and images, according to their needs to keep
their cognitive demands as low as necessary for efficient learning processes to take place [Mayer and Moreno 2003].
1 https://chatopenai.de/gpt-4-turbo/

<!-- page 5 -->

Taking the Next Step with Generative Artificial Intelligence:
                                      The Transformative Role of Multimodal Large Language Models in Science Education • 5

Third, according to Mayer [2021], the integration of multimodal representations requires generative activities on
the part of the learner. It is, therefore, essential that multimodal representations are actively transformed into
coherent mental models by the student.
   If we summarise the processes of selection, organization, and integration and discuss them in the context of
MLLM, the potential for adaptivity becomes clear. In multimedia presentations, visual and textual information is
usually statically embedded in a media presentation (e.g., a textbook or a graph). However, neither text nor visual
information can be easily adapted to the learner’s needs in real-time. This changes with MLLMs as they allow
the learner to convert textual information into images and vice versa with simple prompts. For example, it is
possible to convert text from MLLMs into mind maps, graphical illustrations, or to extract terms from a complex
representation of scientific processes, making it much easier for the learner to select, organise and integrate
information into complete mental models. In other words, MLLM offer a promising way of "representational
scaffolding" [Fischer et al. 2022] to extract terms from complex scientific representations, helping learners to
select and organize, i.e., the adaptation of representational modalities to learners’ needs.
   As will be discussed below in relation to specific science education contexts, MLLMs offer a potential added
value to this three-step process by enabling learners and educators to adapt multimodal representations themselves.
As the CTML refers to the processing of multimodal information in the context of teaching-learning processes
(cf. [Mayer 2021]), it provides a suitable conceptual framework for the following discussion of the potential of
MLLMs in (science) education.

3   FRAMEWORK OF INTEGRATING MLLM INTO MULTIMODAL LEARNING
Rooted in the Theory of Multimedia Learning (cf. 2.3) and considering the capabilities of MLLMs (cf. 2.2), we
propose a framework that integrates MLLMs into multimodal learning. Positioned between the verbal (textual)
and non-verbal (visual) channels (refer to Section 2.3 and Dual Coding Theory [Paivio 1991]), the MLLM operates
as an essential processing unit that bridges these channels. In our framework, the MLLM processes visual or
textual input based on the user’s requirements for adaptiveness and personalization, producing textual and/or
visual outputs. The MLLM has two key functionalities (cf. Figure 1):
A. Transforming content from text to image or vice versa: MLLMs facilitate the shift between textual and visual
   representations. For instance, in science education, converting tabular data into visual diagrams can provide
   further insights. In Figure 1, this example would be represented by the path from textual input through the
   MLLM to the visual output.
B. Shifting from uni- to multimodality by adding a modality: As each channel has a limited capacity for processing
   information at any given time, adding a modality —supplementing text with visuals or vice versa—aims to
   reduce this cognitive load. Knowledge acquisition becomes more complete, less ambiguous, and thus more
   effective when learners construct mental models using various modalities (see 2.3). In science education, one
   example could be to augment the structure of an insect’s eye given in an illustration by textual information.
   In Figure 1, this example would be represented by both the path from the visual input through the MLLM to
   the textual output as well as the path from the visual input right to the visual output.
   Depending on the setting, the user of the MLLM can be either the educator or the learner itself. With the
MLLM, the user can generate adaptive and personalized multimodal representations. When the educator operates
the MLLM, they must provide information such as competencies, student needs, and individual difficulties to the
MLLM. If the student operates the MLLM on their own, information to ensure adaptivity and personalization
must be provided beforehand by the educator, the student themselves, or the MLLM may indirectly retrieve this
information through interaction. Adaptability ensures that the transformation and augmentation of modalities
are tailored to meet the learner’s needs and competencies. It is crucial for the MLLMs to inherently apply effective
multimedia design principles [Mayer 2024], e.g., arising from the signaling principle [van Gog 2014]. This

<!-- page 6 -->

6   • Bewersdorff et al., 2024

                                 Fig. 1. Framework of Integrating MLLM into Multimodal Learning

proposed framework represents an initial draft, laying the groundwork for further development and refinement
in integrating multimodal learning with advanced capabilities of MLLMs.

4     APPLICATIONS OF MULTIMODAL LLMS FOR SCIENCE EDUCATION
The following section is structured by central aspects of science education (see 2.1). It aims to present exemplary
potentials of MLLMs in science teaching and learning, focusing specifically on adaptive, multimodal learning.
The given examples will be discusses in the light of our derived framework (see 3.). The examples discussed in
the remainder of this section are succinctly represented in Table 1.

4.1    MLLMs for Content Creation
The development of learning materials is a central task for educators. These materials should be designed to
meet the learners’ needs while keeping the learning goal(s) in mind. Multiple representations can foster student
motivation, interest, and conceptual understanding [Treagust 2008]. For example, a diagram can provide learners
with a way of visualizing the concept and hence developing a mental model [Gabel 1998]. The creation of effective
learning materials, therefore, often entails a shift in the modality - especially when the educator has to cater
materials to diverse learning groups. MLLMs can help educators create tailored, multimodal learning materials to
meet the diverse needs of the students.

<!-- page 7 -->

Taking the Next Step with Generative Artificial Intelligence:
                                        The Transformative Role of Multimodal Large Language Models in Science Education • 7

    Subsection               Exemplary Aspects
    3.1 MLLMs for Content - Tailoring multimodal learning materials to diverse student needs
    Creation                 - Organizing content effectively to reduce cognitive load
                             - Promoting active engagement through generative activities
                             - Flexible adaptation of visual representations for easier recognition (signaling)
                             - MLLM-based code and content generation for virtual reality environments
                             - Comprehensive integration of MLLMs into virtual reality settings via APIs
    3.2 MLLMs for Support- 3.2.1 Fostering Scientific Content Knowledge
    ing and Empowering - Transforming/supplementing text with visuals
    Learning                 3.2.2 Fostering the Uses of Scientific Language
                             - Assisting in understanding and using scientific language
                             - Simplifying technical language and explaining technical terms
                             3.2.3 Supporting Engagement in Scientific Practices
                             - Assisting in formulating research questions and hypotheses
                             - Visualizing and interpreting raw data
                             - Providing contextual explanations alongside visual representations.
                             3.2.4 Supporting Scientific Communication & Presentation
                             - Converting data structures for effective communication
                             - Generating image-based storyboards from analogies of scientific phenomena
    3.3 MLLMs for Assess- 3.3.1 Visual Assessment
    ment and Feedback        - Personalized assessment of text and visual content in students’ reports
                             - Enhancing quality and objectivity of assessments
                             3.3.2 Multimodal Feedback
                             - Providing elaborated feedback with visual aids
                             - Instant feedback on various modalities like texts and drawings
              Table 1. Exemplary aspects of the proposed framework for science education using MLLMs.

   While more skilled students might work on plain tabular data, others might be served better with a diagram or
even (additional) textual or auditive explanations. The educator could provide accompanying visual information
to otherwise text-only knowledge representations. For example, this could be done to map certain habitats, give
images of listed laboratory equipment, provide images of certain mammals or plants as well as provide structural
visualisations of atoms and molecules. Using MLLMs, images can be flexibly adapted to make it easier for learners
to directly recognize essential aspects of the visual representation (cf. signaling).
   In addition, MLLMs can help organize learning content effectively, thereby reducing cognitive load, as Mayer and
Moreno [2003] suggested. The organization is crucial for creating materials that are accessible and understandable
to a wide range of learners. For example teaching complex organic chemistry reactions, like the mechanism of SN 1
and SN 2 reactions, can be challenging due to their abstract nature. MLLMs could generate detailed, step-by-step
visualizations of these mechanisms. Due to the adaptive nature of MLLMs, students can manipulate variables and
see the effects on the reaction process.
   Fostering engagement with such learning materials via MLLMs through generative activities, integrating
multimodal representations [Mayer 2021], could even go further, shifting traditional content creation partially
from the educator to the student: The student adaptively creates (organizes) his own learning materials based on
an initial impulse, such as a textual description of the mechanism of SN 1 and SN 2 reactions - this can range from
figures and diagrams to animations, or even synthetic datasets to investigate the chemical reaction.
   Viewing the examples through the lens of the framework introduced in section 3, all the provided examples
perform a shift from uni- to multimodality by adding a modality. One existing modality is extended with a second

<!-- page 8 -->

8   • Bewersdorff et al., 2024

modality, potentially reducing cognitive load. In the examples given, the user of the MLLM is either the educator
or the student themselves. Both can create adaptive learning materials.
   Moreover, MLLM-based learning content can be integrated into innovative, immersive virtual-reality learning
environments. The ability of MLLMs to reason about spatial relationships, coupled with their ability to generate
relevant code and visual elements, facilitates their use in the design, creation, and extension of virtual environments. In addition, well-defined application programming interfaces (APIs) to MLLMs allow for a comprehensive
integration of MLLMs into these virtual settings (see Hartmann et al. [2023]).

4.2    MLLMs for Supporting and Empowering Learning
4.2.1 Fostering Scientific Content Knowledge Construction. Engagement in real-world science materials is key
to an authentic learning experience. Authentic learning can help boost motivation [Banas and York 2014] and
science understanding [Nathan and Sawyer 2014]. Learning with real-world materials, like research papers
or even Wikipedia articles, implies they were not originally designed (primarily) for learning; many original
scientific sources are predominantly text-based.
   MLLMs can enhance these materials by supplementing textual information with visual models (see Chapter 3),
thereby aiding students in visualizing complex scientific concepts and increasing the accessibility of original
sources. This gives students the opportunity to engage with real-world materials of their choice. For example,
students try to understand the function of an insect’s compound eye based on an image they found on Wikipedia.
MLLMs could help students to adaptively interact with these materials and complement text-based information
(Figure 2) based on their background and prior knowledge. As exemplarily depicted in Figure 2, the MLLM is
capable of analyzing the image and providing adaptive information tailored to the competency of the learner (i.e.,
grade 5 and grade 12 student).
   It is well known in previous works in education research that learners often face difficulties in understanding
and interpreting diagrams [Henderson 1999]. Therefore, it is crucial to keep learners’ cognitive demands as low
as necessary for efficient learning processes to take place [Mayer and Moreno 2003] and further to keep the
text and image information understandable for the learner (cf. “pretraining principle”; e.g., Jung et al. [2019]). In
this context, MLLMs could assist in the reception and understanding of diagrams, making complex data more
accessible. This could be achieved by augmenting the diagram with textual explanations on the level of the
diagram itself, like the explanation of the labels of the axis or even textualizing the presented data.
   Both examples, when viewed through the framework introduced in Section 3, demonstrate a shift from
unimodality to multimodality by incorporating an additional modality. The visual modality, which includes a
graphical representation of an insect’s eye or a diagram, is augmented with textual information. The user of the
MLLM can be in both examples either the learner or the educator.

4.2.2 Fostering the Uses of Scientific Language. Learning scientific language is a major aspect of science education
[Nielsen 2012; Wellington and Osborne 2001]. But non-scientists, like students, often find scientific language to
be severely limiting and difficult [Gardner 2012]. From the perspective of multimedia learning, it is essential that
the text and image information is understandable to the learner [Jung et al. 2019]. MLLMs could be used in this
context to help students recall and remember scientific terms in images or diagrams. Using MLLMs, learners can
adaptively augment textual information like technical language, or have technical terms explained on the fly, for
example, from a scientific podcast. Previous unimodal learning material, visuals such as images or diagrams, are
supplemented by a second modality, textual information like technical language (cf. Section 3).

4.2.3 Supporting Engagement in Scientific Practices . Engaging in scientific practices, such as modeling or planning
and executing experiments, are central components of science curricula in Germany [KMK 2004] and around the
world (e.g., US: NRC [2012], UK: Department for Education [2013], and globally: OECD [2018]). MLLMs have

<!-- page 9 -->

Taking the Next Step with Generative Artificial Intelligence:
                                        The Transformative Role of Multimodal Large Language Models in Science Education • 9

Fig. 2. Example of fostering scientific content knowledge: Graphical representation of an insect’s eye uploaded to an MLLM
(ChatGPT with GPT4-Vision, [OpenAI 2023]) asking for explanatory information for a 5th as well as a 12th grade student.

the potential to assist students in various scientific practices, from generating ideas and models to interpreting
diagrams and guiding investigations.
   When confronted with a scientific problem, students often struggle to formulate adequate research questions
eligible for scientific investigation [Hofstein et al. 2005; Neber and Anton 2008]. MLLMs can inspire students
to think about potential scientific questions and help in the process of formulating adequate hypotheses. For
example, an educator could provide an image of an eclipse, asking students to formulate questions they want to
investigate. If some students struggle to develop adequate hypotheses on their own, the educator has to provide
appropriate scaffolds like providing more images, some complementary textual information, or motion graphics
like videos and animations of the eclipse to prevent stagnation in the students’ scientific investigation. MLLMs
could help generate appropriate scaffolds in different modalities on-the-fly. Equipped with tailored scaffolds, it
still remains up to the educator to choose the appropriate degree of guidance.
   Furthermore, visualizing and interpreting raw, unstructured data often challenges many students (e.g., Setiawan
and Sukoco [2021]; von Kotzebue et al. [2014]). MLLMs have the capability to render raw data into diagrams.
Furthermore, MLLMs could significantly enhance understanding by explaining the key properties of the visualized
data. These properties might include information about the x- and y-axes, underlying mathematical functions, or
special points of interest within the data. MLLMs can provide tailored support by potentially shifting or adding
another modality to the mathematical or data level, facilitating thus a deeper understanding. Moreover, they can
assist in interpreting the data or drawing conclusions, thereby aiding in a comprehensive understanding of the

<!-- page 10 -->

10 •   Bewersdorff et al., 2024

data’s significance. By providing contextual explanations alongside visual representations, MLLMs can bridge
the gap between raw data and meaningful interpretation, aiding not only in comprehension but also in deriving
interpretations and conclusions from the data.
   Engaging with specialized laboratory equipment is an essential aspect of students’ scientific inquiry processes,
but instructions often refer to laboratory equipment in technical terms. Additionally, students sometimes also
have difficulties with properly handling measuring and laboratory equipment [Kechel 2016]. In this context,
MLLMs can offer images of unknown instruments, preventing thus misuse and confusion. Beyond the static
augmentation of names of laboratory equipment by explanatory images, MLLMs hold the potential to guide
students during the use of laboratory equipment. By capturing photos of laboratory equipment with devices like
smartphones or tablets and detailing the issues faced during operation, MLLMs can effectively guide students
through the process, adapting responsively to their needs (see Figure 3).

Fig. 3. Example of fostering scientific practices: Students can ask about which steps to perform in an inquiry by uploading
the given material (here, ChatGPT with GPT4-V [OpenAI 2023] was used).

<!-- page 11 -->

Taking the Next Step with Generative Artificial Intelligence:
                                     The Transformative Role of Multimodal Large Language Models in Science Education • 11

   Note-taking is crucial for the success of scientific inquiry, yet it can be a complex task. To be successful,
students first need a basic understanding of what and how to write down their notes [MacNeil and Falconer 2010],
which draws attention and ultimatively cognitive load during the process of scientific inquiry. MLLMs can help
by transcribing spoken words into text summaries, which aids in note-taking without drawing any attention and
cognitive capacities away from the scientific inquiry. Educators must always carefully consider how to provide
scaffolding in their teaching without leading students to, at worst, mindlessly follow procedures and outsource
the actual thinking to the MLLM. Reducing cognitive load can be especially beneficial for introductory science
courses.
   All these examples demonstrate the variety of how MLLMs can be employed in scientific practices, always
aligning with basic multi-modal learning theories: multimodal aids can help students grasp complex scientific
concepts and formulate relevant questions, which aligns with Mayer [2021] and Schnotz and Bannert [2003]
theories on the integration of text and images, facilitating the construction of mental models from different
representations. In our framework (Section 3), this process relates to augmenting one modality with a second
modality. The user can be either the educator or the student. Based on information provided by the user, the
MLLM offers adaptive learning materials in a second modality.

4.2.4 Supporting Scientific Communication & Presentation. Communication of scientific results and ideas is
a central aspect in science curricula [Department for Education 2013; KMK 2004; NRC 2012]. For students to
proficiently convey and articulate scientific concepts, they must generate new content. Therefore, it is important
that they actively integrate new information with their pre-existing knowledge to make sense of and create
their content [Mayer 2021]. This integration of multimodal representations requires generative activities like
creating diagrams from data by the student. MLLMs can assist in this process by converting data structures, such
as tabular data, into diagrams, animations, or graphics, and transforming graphics into text, thereby supporting
the process of creating content for scientific communication. One example is provided in Figure 4 where a shift
from tabular data to a diagram and, finally, textual data is demonstrated.
   Another example is the adaptive generation of complete image-based storyboards building on given analogies
of scientific phenomena, as demonstrated by Cao et al. [2023] (example: ibidem). In this process, firstly, abstract
scientific concepts are translated into relatable text-based analogies to simplify understanding; secondly, these
analogies are further converted into static visual representations to enhance conceptual clarity; and finally, these
static visuals are evolved into dynamic visual analogies, offering dynamic representations.
   In our framework (Section 3), the creation of diagrams and then generating explanatory text based on tabular
data relates to transforming content from one modality to a second modality as well as augmenting one modality
with another. Tabular data (textual) is transformed into a visual representation (diagram). This shift in modalities
provides further insights into the data. In the second step, the diagram is augmented by textual information
describing the diagram. Based on information provided by the user, the MLLM offers adaptive learning materials
in a second modality.

4.3   MLLMs for Assessment and Feedback
4.3.1 Visual Assessment. Assessment is crucial for successful learning trajectories [Hattie 2008; Hattie and
Timperley 2007]. Especially forms of (computer-based) ‘rapid formative assessment’ have shown to be highly
effective [Yeh 2010].
   Visual representations in science education encompass a wide variety of elements, including, but not limited
to, mathematical graphs, diagrams, figures illustrating models and processes, as well as students’ sketches from
experiments. They serve as various channels to convey and assimilate scientific ideas. However, there is a
noticeable lack of using the full potential of assessing these visual representations. This primarily stems from the

<!-- page 12 -->

12 •   Bewersdorff et al., 2024

Fig. 4. Example of supporting students’ scientific presentations: Students can adaptively use their tabular data to create
diagrams and then generate explanatory text based on these diagrams.

substantial time and effort required on the part of educators to evaluate these often very complex, incomplete, or
even contradictory visual constructs.
  There are already many tools that use LLMs to provide assessment in science education, e.g., Bewersdorff et al.
[2023a]; Latif and Zhai [2024]; Zhai [2023]. All of these mentioned assessment tools provide textual information
based on textual input; they are uni-modal. Therefore, the ways of assessment are limited, especially in science

<!-- page 13 -->

Taking the Next Step with Generative Artificial Intelligence:
                                     The Transformative Role of Multimodal Large Language Models in Science Education • 13

education, with their predominant multimodal representations. MLLMs can deliver on any modality, enhancing
the possibilities of assessment.
  Students often create written reports on an experiment, including drawings of their experimental setup. MLLMs,
with their capability to assess text and visual content like graphs and diagrams, could provide a comprehensive,
personalized assessment of their written reports, ultimately providing a deeper understanding of students’
cognitive processes and their skill in conveying complex science in both written and visual modes. Besides
analyzing students’ cognitive processes by using MLLMs for assessment, educators could potentially save time
and enhance both the quality and objectivity of assessments. Lee and Zhai [2023] demonstrated an AI system
assessing drawn models of scientific phenomena, pioneering new ways of visual assessment. For visual assessment,
the visual input, such as a student’s drawing, is transformed into a textual representation, such as written feedback
or a written assessment (cf. section 3).

4.3.2 Multimodal Feedback. Feedback, especially if elaborated and not only providing the correct answer, has
been shown to be highly effective for students’ learning [Van der Kleij et al. 2015]. Building on successful uni- or
multimodal assessment, feedback can make student learning more effective. As with assessment, current feedback
tools are mostly text-based e.g., Seßler et al. [2023] and, therefore, might not use their full potential to provide
effective feedback in science education. With regard to CTML [Mayer 2021], multimodal feedback, combining
visual and textual elements, engages ideally dual-channel cognitive processing of learners. This integration not
only balances cognitive load but also enhances comprehension and retention, ultimately fostering understanding.
   Students could receive feedback complemented by visual aids for their textual work. For example, visual
representations like models of atoms, molecules, and their reactions could be provided to students describing a
chemical reaction, helping them clarify misconceptions. Due to the responsiveness of MLLMs, these figures do
not have to be stored and manually annotated to the particular misconceptions as in common, non-MLLM-based
feedback tools.
   The design of feedback should always be considered in relation to subsequent related tasks [Henderson et al.
2019]. MLLMs possess the capability to provide almost instant feedback, not only on student texts but also
on other modalities like their drawings. This immediate response enables students to promptly adjust their
work, thereby preventing them from pursuing ineffective approaches that could halt their learning process. For
multimodal feedback, traditional textual feedback can be augmented with an additional visual modality like a
diagram. The user of the MLLM can be either the educator or the student, as feedback may be directed to the
student for personal reflection or to the educator for further refinement or validation. Regardless of the recipient,
feedback can always be personalized and adaptive by the MLLM (cf. section 3).

5   CHALLENGES AND RISKS OF MLLMS IN SCIENCE EDUCATION
While the adaptability of MLLMs in science education is promising, it is essential to approach their potential with
caution. The allure of providing students with extensive flexibility in choosing the desired modalities within their
learning environment can be strong. However, evidence suggests that minimal guidance in science education may
not always yield optimal learning outcomes [Kirschner et al. 2006; Sweller et al. 2007]. Learners might require
guidance in selecting the most appropriate modality to enhance their educational experience effectively. An
abundance of options can not only serve as a distraction, but can also elevate the overall cognitive load, potentially
hindering the learning process. This is especially true for students with low self-regulation capabilities [Lan 1998;
Ley and Young 1998]. Consequently, the roles of educators remain pivotal in guiding the learning process [Ley
and Young 2001]. They play a critical role in facilitating the effective use of these advanced tools, ensuring that
the technology enhances, rather than impedes, the learning experience. In this context, the nuanced integration
of MLLMs calls for a balanced approach, where the technology is leveraged thoughtfully to complement and
augment traditional educational practices rather than replace them outright.

<!-- page 14 -->

14 •   Bewersdorff et al., 2024

   Students should engage in scientific practices in problem-based learning and open inquiries [NRC 2012]. But
as minimal guidance can hinder effective learning in science education [Kirschner et al. 2006; Sweller et al. 2007]
MLLMs should be designed to be adjustable by the educator to the individual student’s competency level. In this
way, MLLMs would be able to provide degrees of guidance or scaffolding rather than acting as a personalized,
adaptive, and multimodal agent that provides immediate answers and solutions. This mediated approach could
encourage students to engage in critical thinking and problem-solving, fostering a deeper understanding and
promoting self-directed learning without overexerting the student. The MLLMs should be aligned with educational
and instructional strategies that prioritize the development of students’ analytical skills in tandem with their
knowledge acquisition.
   Ethical considerations encompass the moral and ethical implications of using MLLMs, including issues of
bias, privacy, consent, and the overall impact on the quality and equity of education. In the few examples we
provided, the MLLMs worked quite satisfactorily, potentially improving in the future. However, it is important
to acknowledge that MLLMs sometimes still generate biased [Venkit et al. 2023] incorrect, faulty or fabricated
content (often referred to as hallucinations) [Azamfirei et al. 2023; Ji et al. 2023b; Manakul et al. 2023; Zhang et al.
2023b], particularly in the context of logical and mathematical reasoning [Imani et al. 2023b]. Therefore, it is
crucial for researchers to empirically examine the potential bias that may contaminate assessment validity [Zhai
and Nehm 2023]. Research has already shown evidence that AI has the potential to enlarge the score divergence
by gender or English language proficiency [Latif et al. 2023]. Educators need to be aware of these limitations,
as well as over-blow of AI bias (e.g., pseudo AI bias, see [Zhai and Krajcik 2022]). Moreover, if students are
encouraged to use MLLMs independently, it is essential that educators communicate these types of potential
flaws to them. Fostering a culture of ethical data handling among educational stakeholders, alongside creating
awareness about the potential risks and safeguards among the student populace, is crucial to ensure a secure and
responsible utilization of MLLMs in educational settings.
   With AI becoming an increasingly integral part of our daily lives, policymakers have begun to implement
policies to regulate and safeguard AI development and its use in education [Schiff et al. 2020]. E.g., the currently
presented so-called European AI Act (European Union [2023]) requires generative AI systems, such as MLLMs, to
disclose when content is AI-generated, design models to prevent the generation of illegal content, and publish
summaries of copyrighted data used for training. The use of such AI systems, and therefore MLLMs, in education
will be classified as high-risk applications and will require registration in an EU database. On every level of
deploying MLLMs, all stakeholders, such as developers, educators, administrators, and policymakers, as well as
the corresponding governance framework, have to prioritize ethical and regulatory considerations.
   Educators and learners have a variety of pre- and misconceptions, fears, and hopes about AI [Bewersdorff et al.
2023b], which might lead to general skepticism toward AI systems in the classroom among stakeholders [Douali
et al. 2022], ultimately hindering its effective implementation. For effective implementation, policymakers do not
only have to ensure that all learners and educators have access to these potentially powerful tools for learning -
they have to provide them with knowledge about AI (AI literacy: Hornberger et al. [2023]; Long and Magerko
[2020]) and the competencies they need to successfully employ these AI systems.
   Looking forward, there are also risks associated with proprietary MLLMs, such as unknown ethical considerations and implementations. Hence, the decision between open-source and proprietary MLLMs becomes pivotal in
the long term. While proprietary models may offer robust data security and professional support, they often come
with limitations in terms of accessibility, customization, and cost. This could hinder collaborative learning and
innovation, as proprietary MLLMs might not be as adaptable or transparent as their open-source counterparts.
Moreover, through restrictions in the ability to tailor proprietary models to specific educational contexts, such
models might not always align with the diverse needs of educators, learners, researchers, or other stakeholders.
As technology advances, the choice between open-source and proprietary MLLMs may not only be decisive for

<!-- page 15 -->

Taking the Next Step with Generative Artificial Intelligence:
                                     The Transformative Role of Multimodal Large Language Models in Science Education • 15

the trajectory of adoption of generative AI in education but also the realization of an inclusive, digitally advanced
educational landscape.

6   DISCUSSION
LLMs have emerged as a transformative force in the field of education [Abdelghani et al. 2023; Ji et al. 2023a;
MacNeil et al. 2022]. The integration of MLLMs in science educational settings holds the promise of personalized
and adaptive learning experiences, matching the needs of learners by delivering content that is both accessible
and engaging.
   MLLMs are characterized by their ability to analyze and interpret data from different sources, such as spoken
language, written text, or images. A key advantage of MLLMs over static sources of information, such as
textbook representations, is the adaptive nature of these models. Both educators and students can use MLLMs to
independently transform information into other modalities, such as textual information on the evolution of ant
populations, into visual representations. This capability of MLLMs can be called "adaptive transformation." It
allows knowledge representations to alter form flexibly, especially between text and images, but also within a
modality, for example, to simplify complex images or make difficult text more understandable. This shows that
MLLMs can change and adapt knowledge representations with great efficiency. One central question arising is
how MLLMs can be used to foster knowledge acquisition and scientific competencies. To guide this question,
we proposed a framework that is rooted in the Theory of Multimedia Learning and integrates MLLMs into
multimodal learning (cf. section 3): Given visual or textual input and the user’s requirements for adaptiveness
and personalization, the MLLM produces textual and/or visual outputs. The MLLM does this by transforming
content from text to image or vice versa or shifting from uni- to multimodality by adding a modality. Depending
on the setting, the user of the MLLM can be either the educator or the learner itself. The framework introduced
in this paper proved beneficial in describing and analyzing various scenarios of applying MLLM in (science)
education, including content creation, fostering student learning in diverse contexts, and providing assessment
and feedback.
   Whereas in the past, support had to be provided by the learning material or the educator, it is now possible for
learners to generate such support adaptively. For example, with MLLMs it is possible for learners to summarize
texts, highlight important text passages, or display similarities between related texts and images as key points.
In addition, an adaptive use of MLLMs would allow learners to integrate selection aids into multimodal representations only when they need them. This would make it possible to avoid expertise reversal effects [Kalyuga
2007].
   A problem with employing MLLMs for (self-directed) learning might be that learners require a high degree of
self-regulatory skills (e.g., Bannert et al. [2014]) in order to effectively and constructively use MLLMs for learning
purposes. As mentioned earlier, learners can effectively use MLLMs to integrate multimodal learning materials,
as MLLMs allow learners to select, organize, and integrate learning materials according to their needs from
multimodal sources. This improves the overall access to as well as the preparation of the learning material. In
addition, multimodal representations have the potential to help learners better grasp the concepts to be learned.
For example, if learners are unable to understand complex texts or associate complex schematic representations,
MLLMs can be used to adapt learning materials so that integration is possible. It is necessary to use MLLMs in a
way that the generative activities are not completely absorbed by the AI, but proportionally also by the learners.
Regulating this balance seems to be a central pedagogical challenge when using MLLMs in education.
   Science learning is multimodal, requiring students to engage with a variety of information formats like
diagrams, tabular data, natural-language texts, images, and animations and synthesize information as well as shift
across various formats [Doran et al. 2021; Van Leeuwen and Kress 1990]. A lack of representational competency
can hinder science learning [Nitz et al. 2014]. With the emergence of MLLMs, educators now have new potential

<!-- page 16 -->

16 •   Bewersdorff et al., 2024

tools to address the necessity for multimodality in science education. MLLMs are equipped to process and
generate multimodal content for different levels of competency. This capability is crucial in a discipline where
understanding often hinges on the ability to interpret complex diagrams, analyze diverse datasets, and synthesize
information from multiple sources. With MLLMs, there is potential for enhanced guidance and support in both
mastering individual modalities and transitioning fluidly between them.
   In summary, MLLMs can support learners in exploiting the potential of multimodal learning materials and
presentations. In particular, through adaptive design options, either by the learners themselves or by the educators
in advance, it is possible to support learners in the selection, organization and integration of information contained
in text, images or other modalities. This adaptivity makes learning processes potentially more effective. For
example, learners with a lot of prior knowledge on a specific topic can choose more complex representations,
while learners with fewer skills can adapt learning materials to their needs. However, this also highlights the
difficulty of regulating the effective use of MLLMs, either by the learners themselves or by the scripted use of
AI-based applications to enable generative learning processes on the part of the learners. These issues provide an
area for future research and numerous potential applications.

7   FUTURE IMPLICATIONS
MLLMs could take the advantages of multimodal learning environments to the next level. Unlike conventional
settings, such as hypertext environments, MLLMs offer a superior degree of interactivity, enabling thus a more
dynamic and engaging learning experience.
   One of the most notable advantages of MLLMs is their ability to swiftly transition between different modes
upon request, a feature not typically feasible in traditional multimedia learning environments. This capability
paves the way for highly individualized learning experiences, tailored to the unique needs and preferences of
each learner. By combining the strengths of LLMs — such as interactivity and real-time generation of content
— with the efficiency of multimodal learning in optimizing cognitive resource usage, MLLMs offer new ways
to support learning. Furthermore, MLLMs facilitate a seamless transition between learning modes, potentially
enhancing thus the representational competencies of learners, which are crucial for a deep understanding of
scientific concepts [Nitz et al. 2014]. This seamless integration of different modalities can significantly improve
the learning process.
   The potential shift towards more responsive and personalized learning environments, as facilitated by MLLMs,
represents a significant advancement in educational technology. This shift could lead to learning environments
that are more attuned to the individual needs of students, thereby enhancing the overall learning experience.
   As MLLMs are still in their infancy, there is a need for further research, which should not only investigate the
various potentials from personalized learning to inclusiveness and the ones mentioned in this article. It is also
crucial to focus on the potential (further) shift of the educator’s role. As AI systems become multimodal, they
potentially become more advanced, making it relevant to re-think and continuously re-evaluate the educator’s
role. It is crucial to understand that MLLMs, like any other AI system, should not replace the educator or, worse,
be seen as competitors, but that MLLMs may alter the educators’ role in the learning process [Burbules et al. 2020;
Schiff 2020]. The educators’ role changes depending on the degree of automation. Different modes and degrees
of implementation of AI systems are imaginable [Molenaar 2022]. However, the impact of MLLMs will not be
limited to science education; for other disciplines, there seem to be analogous opportunities and challenges (cf.
Lee et al. [2023a]).
   In light of these considerations, it becomes evident that the integration of MLLMs into educational frameworks
across various disciplines necessitates a thoughtful and collaborative approach, where the evolving role of educators is recognized and supported, ensuring that these advanced technologies enhance, rather than overshadow,
the human-centric aspect of teaching and learning.

<!-- page 17 -->

Taking the Next Step with Generative Artificial Intelligence:
                                                  The Transformative Role of Multimodal Large Language Models in Science Education • 17

8    DECLARATION OF AI AND AI-ASSISTED TECHNOLOGIES IN THE WRITING PROCESS
During the preparation of this work, the authors used ChatGPT (www.chat.openai.com; GPT-3.5 and GPT-4)
and Grammarly (www.grammarly.com) in order to improve the readability and language of single sentences.
After using these tools, the authors reviewed and edited the content as needed and take full responsibility for the
content of the publication.

9    DECLARATION OF COMPETING INTEREST
The authors declare that they have no known competing financial interests or personal relationships that could
have appeared to influence the work reported in this paper.

REFERENCES
Abdelghani, R., Wang, Y.-H., Yuan, X., Wang, T., Lucas, P., Sauzéon, H., and Oudeyer, P.-Y. (2023). Gpt-3-driven pedagogical agents to train
   children’s curious question-asking skills. International Journal of Artificial Intelligence in Education.
Alayrac, J.-B., Donahue, J., Luc, P., Miech, A., Barr, I., Hasson, Y., Lenc, K., Mensch, A., Millican, K., Reynolds, M., Ring, R., Rutherford, E.,
   Cabi, S., Han, T., Gong, Z., Samangooei, S., Monteiro, M., Menick, J., Borgeaud, S., Brock, A., Nematzadeh, A., Sharifzadeh, S., Binkowski,
   M., Barreira, R., Vinyals, O., Zisserman, A., and Simonyan, K. (2022). Flamingo: a visual language model for few-shot learning.
Anil, R., Dai, A. M., Firat, O., Johnson, M., Lepikhin, D., Passos, A., Shakeri, S., Taropa, E., Bailey, P., Chen, Z., Chu, E., Clark, J. H., Shafey, L. E.,
   Huang, Y., Meier-Hellstern, K., Mishra, G., Moreira, E., Omernick, M., Robinson, K., Ruder, S., Tay, Y., Xiao, K., Xu, Y., Zhang, Y., Abrego,
   G. H., Ahn, J., Austin, J., Barham, P., Botha, J., Bradbury, J., Brahma, S., Brooks, K., Catasta, M., Cheng, Y., Cherry, C., Choquette-Choo,
   C. A., Chowdhery, A., Crepy, C., Dave, S., Dehghani, M., Dev, S., Devlin, J., Díaz, M., Du, N., Dyer, E., Feinberg, V., Feng, F., Fienber, V.,
   Freitag, M., Garcia, X., Gehrmann, S., Gonzalez, L., Gur-Ari, G., Hand, S., Hashemi, H., Hou, L., Howland, J., Hu, A., Hui, J., Hurwitz, J.,
   Isard, M., Ittycheriah, A., Jagielski, M., Jia, W., Kenealy, K., Krikun, M., Kudugunta, S., Lan, C., Lee, K., Lee, B., Li, E., Li, M., Li, W., Li, Y., Li,
   J., Lim, H., Lin, H., Liu, Z., Liu, F., Maggioni, M., Mahendru, A., Maynez, J., Misra, V., Moussalem, M., Nado, Z., Nham, J., Ni, E., Nystrom,
   A., Parrish, A., Pellat, M., Polacek, M., Polozov, A., Pope, R., Qiao, S., Reif, E., Richter, B., Riley, P., Ros, A. C., Roy, A., Saeta, B., Samuel, R.,
   Shelby, R., Slone, A., Smilkov, D., So, D. R., Sohn, D., Tokumine, S., Valter, D., Vasudevan, V., Vodrahalli, K., Wang, X., Wang, P., Wang, Z.,
  Wang, T., Wieting, J., Wu, Y., Xu, K., Xu, Y., Xue, L., Yin, P., Yu, J., Zhang, Q., Zheng, S., Zheng, C., Zhou, W., Zhou, D., Petrov, S., and Wu, Y.
   (2023). Palm 2 technical report.
Azamfirei, R., Kudchadkar, S. R., and Fackler, J. (2023). Large language models and the perils of their hallucinations. Critical Care, 27(1):1–2.
Banas, J. R. and York, C. S. (2014). Authentic learning exercises as a means to influence preservice teachers’ technology integration self-efficacy
   and intentions to integrate technology. Australasian Journal of Educational Technology, 30(6).
Bannert, M., Reimann, P., and Sonnenberg, C. (2014). Process mining techniques for analysing patterns and strategies in students’ self-regulated
   learning. Metacognition and Learning, 9(2):161–185.
Bewersdorff, A., Seßler, K., Baur, A., Kasneci, E., and Nerdel, C. (2023a). Assessing student errors in experimentation using artificial intelligence
   and large language models: A comparative study with human raters. Computers and Education: Artificial Intelligence, 5:100177.
Bewersdorff, A., Zhai, X., Roberts, J., and Nerdel, C. (2023b). Myths, mis- and preconceptions of artificial intelligence: A review of the literature.
   Computers and Education: Artificial Intelligence, 4:100143.
Bommasani, R., Hudson, D. A., Adeli, E., Altman, R., Arora, S., von Arx, S., Bernstein, M. S., Bohg, J., Bosselut, A., Brunskill, E., Brynjolfsson,
   E., Buch, S., Card, D., Castellon, R., Chatterji, N., Chen, A., Creel, K., Davis, J. Q., Demszky, D., Donahue, C., Doumbouya, M., Durmus,
   E., Ermon, S., Etchemendy, J., Ethayarajh, K., Fei-Fei, L., Finn, C., Gale, T., Gillespie, L., Goel, K., Goodman, N., Grossman, S., Guha, N.,
   Hashimoto, T., Henderson, P., Hewitt, J., Ho, D. E., Hong, J., Hsu, K., Huang, J., Icard, T., Jain, S., Jurafsky, D., Kalluri, P., Karamcheti, S.,
   Keeling, G., Khani, F., Khattab, O., Koh, P. W., Krass, M., Krishna, R., Kuditipudi, R., Kumar, A., Ladhak, F., Lee, M., Lee, T., Leskovec, J.,
   Levent, I., Li, X. L., Li, X., Ma, T., Malik, A., Manning, C. D., Mirchandani, S., Mitchell, E., Munyikwa, Z., Nair, S., Narayan, A., Narayanan,
   D., Newman, B., Nie, A., Niebles, J. C., Nilforoshan, H., Nyarko, J., Ogut, G., Orr, L., Papadimitriou, I., Park, J. S., Piech, C., Portelance, E.,
   Potts, C., Raghunathan, A., Reich, R., Ren, H., Rong, F., Roohani, Y., Ruiz, C., Ryan, J., Ré, C., Sadigh, D., Sagawa, S., Santhanam, K., Shih, A.,
   Srinivasan, K., Tamkin, A., Taori, R., Thomas, A. W., Tramèr, F., Wang, R. E., Wang, W., Wu, B., Wu, J., Wu, Y., Xie, S. M., Yasunaga, M.,
   You, J., Zaharia, M., Zhang, M., Zhang, T., Zhang, X., Zhang, Y., Zheng, L., Zhou, K., and Liang, P. (2021). On the opportunities and risks of
   foundation models.
Borisov, V., Leemann, T., Seßler, K., Haug, J., Pawelczyk, M., and Kasneci, G. (2022a). Deep neural networks and tabular data: A survey. IEEE
   transactions on neural networks and learning systems.
Borisov, V., Seßler, K., Leemann, T., Pawelczyk, M., and Kasneci, G. (2022b). Language models are realistic tabular data generators. arXiv
   preprint arXiv:2210.06280.

<!-- page 18 -->

18 •    Bewersdorff et al., 2024

Brown, T. B., Mann, B., Ryder, N., Subbiah, M., Kaplan, J., Dhariwal, P., Neelakantan, A., Shyam, P., Sastry, G., Askell, A., Agarwal, S.,
    Herbert-Voss, A., Krueger, G., Henighan, T., Child, R., Ramesh, A., Ziegler, D. M., Wu, J., Winter, C., Hesse, C., Chen, M., Sigler, E., Litwin,
    M., Gray, S., Chess, B., Clark, J., Berner, C., McCandlish, S., Radford, A., Sutskever, I., and Amodei, D. (2020). Language models are few-shot
    learners.
Burbules, N. C., Fan, G., and Repp, P. (2020). Five trends of education and technology in a sustainable future. Geography and Sustainability,
   1(2):93–97.
Bybee, R. W. (1997). Achieving scientific literacy. Heinemann, Portsmouth, NH. Includes bibliographical references (p. 233-254) and index.
Cao, C., Ding, Z., Lee, G.-G., Jiao, J., Lin, J., and Zhai, X. (2023). Elucidating stem concepts through generative ai: A multi-modal exploration
    of analogical reasoning. arXiv preprint arXiv:2308.10454.
Chen, F., Han, M., Zhao, H., Zhang, Q., Shi, J., Xu, S., and Xu, B. (2023). X-llm: Bootstrapping advanced large language models by treating
    multi-modalities as foreign languages.
Chintagunta, B., Katariya, N., Amatriain, X., and Kannan, A. (2021). Medically aware gpt-3 as a data generator for medical dialogue
    summarization. In Proceedings of the Second Workshop on Natural Language Processing for Medical Conversations. Association for
    Computational Linguistics.
Chowdhery, A., Narang, S., Devlin, J., Bosma, M., Mishra, G., Roberts, A., Barham, P., Chung, H. W., Sutton, C., Gehrmann, S., Schuh, P.,
    Shi, K., Tsvyashchenko, S., Maynez, J., Rao, A., Barnes, P., Tay, Y., Shazeer, N., Prabhakaran, V., Reif, E., Du, N., Hutchinson, B., Pope, R.,
    Bradbury, J., Austin, J., Isard, M., Gur-Ari, G., Yin, P., Duke, T., Levskaya, A., Ghemawat, S., Dev, S., Michalewski, H., Garcia, X., Misra, V.,
    Robinson, K., Fedus, L., Zhou, D., Ippolito, D., Luan, D., Lim, H., Zoph, B., Spiridonov, A., Sepassi, R., Dohan, D., Agrawal, S., Omernick, M.,
    Dai, A. M., Pillai, T. S., Pellat, M., Lewkowycz, A., Moreira, E., Child, R., Polozov, O., Lee, K., Zhou, Z., Wang, X., Saeta, B., Diaz, M., Firat, O.,
    Catasta, M., Wei, J., Meier-Hellstern, K., Eck, D., Dean, J., Petrov, S., and Fiedel, N. (2022). Palm: Scaling language modeling with pathways.
DeepMind, G. (2023). Welcome to the Gemini era.
Department for Education (2013). The national curriculum in England: key stages 3 and 4 framework document (2014). Department for
    Education.
Doran, Y., Maton, K., and Martin, J. (2021). The teaching of science: New insights into knowledge, language and pedagogy. In Teaching
    Science, pages 1–19. Routledge.
Douali, L., Selmaoui, S., and Bouab, W. (2022). Artificial intelligence in education: Fears and faiths. International Journal of Information and
    Education Technology, 12(7):650–657.
Dowling, M. and Lucey, B. (2023). Chatgpt for (finance) research: The bananarama conjecture. Finance Research Letters, 53:103662.
Driess, D., Xia, F., Sajjadi, M. S. M., Lynch, C., Chowdhery, A., Ichter, B., Wahid, A., Tompson, J., Vuong, Q., Yu, T., Huang, W., Chebotar,
   Y., Sermanet, P., Duckworth, D., Levine, S., Vanhoucke, V., Hausman, K., Toussaint, M., Greff, K., Zeng, A., Mordatch, I., and Florence, P.
   (2023). Palm-e: An embodied multimodal language model.
Enarvi, S., Amoia, M., Del-Agua Teba, M., Delaney, B., Diehl, F., Hahn, S., Harris, K., McGrath, L., Pan, Y., Pinto, J., Rubini, L., Ruiz, M., Singh,
    G., Stemmer, F., Sun, W., Vozila, P., Lin, T., and Ramamurthy, R. (2020). Generating medical reports from patient-doctor conversations using
    sequence-to-sequence models. In Proceedings of the First Workshop on Natural Language Processing for Medical Conversations. Association
    for Computational Linguistics.
European Union (2023). EU AI Act: first regulation on artificial intelligence. https://www.europarl.europa.eu/news/en/headlines/society/
    20230601STO93804/eu-ai-act-first-regulation-on-artificial-intelligence.
Fischer, F., Bauer, E., Seidel, T., Schmidmaier, R., Radkowitsch, A., Neuhaus, B. J., Hofer, S. I., Sommerhoff, D., Ufer, S., Kuhn, J., et al. (2022).
    Representational scaffolding in digital simulations–learning professional practices in higher education. Information and Learning Sciences,
   123(11/12):645–665.
Flick, L. B. (1993). The meanings of hands-on science. Journal of Science Teacher Education, 4(1):1–8.
Fu, C., Chen, P., Shen, Y., Qin, Y., Zhang, M., Lin, X., Yang, J., Zheng, X., Li, K., Sun, X., et al. (2023). Mme: A comprehensive evaluation
    benchmark for multimodal large language models. arXiv preprint arXiv:2306.13394.
Gabel, D. (1998). The Complexity of Chemistry and Implications for Teaching, pages 233–248. Springer Netherlands.
Gardner, M. (2012). Scientific language. LEARN Journal: Language Education and Acquisition Research Network, 2:13–32.
Hartmann, C., Orli-Idrissi, Y., Pflieger, L. C. J., and Bannert, M. (2023). Imagine & immerse yourself: Does visuospatial imagery moderate
    learning in virtual reality? Computers & Education, 207:104909.
Hathcock, S. J., Dickerson, D. L., Eckhoff, A., and Katsioloudis, P. (2015). Scaffolding for creative product possibilities in a design-based stem
    activity. Research in science education, 45:727–748.
Hattie, J. (2008). Visible Learning. Routledge.
Hattie, J. and Timperley, H. (2007). The power of feedback. Review of Educational Research, 77(1):81–112.
Henderson, G. (1999). Learning with diagrams. Australian Science Teachers Journal, 45(2):17.
Henderson, M., Phillips, M., Ryan, T., Boud, D., Dawson, P., Molloy, E., and Mahoney, P. (2019). Conditions that enable effective feedback.
    Higher Education Research & Development, 38(7):1401–1416.

<!-- page 19 -->

Taking the Next Step with Generative Artificial Intelligence:
                                               The Transformative Role of Multimodal Large Language Models in Science Education • 19

Hofstein, A., Navon, O., Kipnis, M., and Mamlok-Naaman, R. (2005). Developing students’ ability to ask more and better questions resulting
    from inquiry-type chemistry laboratories. Journal of Research in Science Teaching, 42(7):791–806.
Hornberger, M., Bewersdorff, A., and Nerdel, C. (2023). What do university students know about artificial intelligence? development and
    validation of an ai literacy test. Computers and Education: Artificial Intelligence, 5:100165.
Hu, L., Chen, G., Li, P., and Huang, J. (2021). Multimedia effect in problem solving: A meta-analysis. Educational Psychology Review,
    33(4):1717–1747.
Huang, R., Li, M., Yang, D., Shi, J., Chang, X., Ye, Z., Wu, Y., Hong, Z., Huang, J., Liu, J., Ren, Y., Zhao, Z., and Watanabe, S. (2023). Audiogpt:
    Understanding and generating speech, music, sound, and talking head.
Imani, S., Du, L., and Shrivastava, H. (2023a). Mathprompter: Mathematical reasoning using large language models.
Imani, S., Du, L., and Shrivastava, H. (2023b). Mathprompter: Mathematical reasoning using large language models. arXiv preprint
    arXiv:2303.05398.
Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., and Fung, P. (2023a). Survey of hallucination in natural
    language generation. ACM Computing Surveys, 55(12):1–38.
Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., and Fung, P. (2023b). Survey of hallucination in natural
    language generation. ACM Computing Surveys, 55(12):1–38.
Jung, J., Shin, Y., and Zumbach, J. (2019). The effects of pre-training types on cognitive load, collaborative knowledge construction and deep
    learning in a computer-supported collaborative learning environment. Interactive Learning Environments, 29(7):1163–1175.
Kaddour, J., Harris, J., Mozes, M., Bradley, H., Raileanu, R., and McHardy, R. (2023). Challenges and applications of large language models.
Kalyuga, S. (2007). Expertise reversal effect and its implications for learner-tailored instruction. Educational Psychology Review, 19(4):509–539.
Kay, K. and Dardis, D. (2016). Framework for 21st century learning. Partnership for 21st centuryskills,(11.10. 2015) Retrieved from http://www.
    p21.org/our-work/p21-framework.
Kechel, J.-H. (2016). Schülerschwierigkeiten beim eigenständigen experimentieren. Description based on publisher supplied metadata and
    other sources.
Kirschner, P. A., Sweller, J., and Clark, R. E. (2006). Why minimal guidance during instruction does not work: An analysis of the failure of
    constructivist, discovery, problem-based, experiential, and inquiry-based teaching. Educational Psychologist, 41(2):75–86.
KMK (2004). Beschlüsse der Kultusministerkonferenz: Bildungsstandards im Fach Biologie für den Mittleren Schulabschluss. München.
Küchemann, S., Steinert, S., Revenga, N., Schweinberger, M., Dinc, Y., Avila, K. E., and Kuhn, J. (2023). Physics task development of prospective
    physics teachers using chatgpt. Physical Review Physics Education Research, 19(2):020128.
Lan, W. (1998). self-monitoring skills in statistics. In D. Schunk, & B. Zimmerman (Eds.), Developing Self-Regulated Learners: From Teaching to
    Self-Reflective Practice. Guilford.
Latif, E. and Zhai, X. (2024). Fine-tuning chatgpt for automatic scoring. Computers and Education: Artificial Intelligence, 6:100210.
Latif, E., Zhai, X., and Liu, L. (2023). Ai gender bias, disparities, and fairness: Does training data matter? arXiv preprint arXiv:2312.10833.
Lee, G.-G., Shi, L., Latif, E., Gao, Y., Bewersdorf, A., Nyaaba, M., Guo, S., Wu, Z., Liu, Z., Wang, H., et al. (2023a). Multimodality of ai for
    education: Towards artificial general intelligence. arXiv preprint arXiv:2312.06037.
Lee, G.-G. and Zhai, X. (2023). Nerif: Gpt-4v for automatic scoring of drawn models. arXiv preprint arXiv:2311.12990.
Lee, H., Phatale, S., Mansoor, H., Lu, K., Mesnard, T., Bishop, C., Carbune, V., and Rastogi, A. (2023b). Rlaif: Scaling reinforcement learning
    from human feedback with ai feedback. arXiv preprint arXiv:2309.00267.
Lemke, J. L. (1998). Teaching all the languages of science: Words, symbols, images, and actions.
Ley, K. and Young, D. B. (1998). Self-regulation behaviors in underprepared (developmental) and regular admission college students.
    Contemporary Educational Psychology, 23(1):42–64.
Ley, K. and Young, D. B. (2001). Instructional principles for self-regulation. Educational Technology Research and Development, 49(2):93–103.
Li, C., Gan, Z., Yang, Z., Yang, J., Li, L., Wang, L., and Gao, J. (2023a). Multimodal foundation models: From specialists to general-purpose
    assistants. arXiv preprint arXiv:2309.10020, 1(2):2.
Li, K., He, Y., Wang, Y., Li, Y., Wang, W., Luo, P., Wang, Y., Wang, L., and Qiao, Y. (2023b). Videochat: Chat-centric video understanding.
Liu, H., Li, C., Wu, Q., and Lee, Y. J. (2023). Visual instruction tuning.
Long, D. and Magerko, B. (2020). What is ai literacy? competencies and design considerations. In Proceedings of the 2020 CHI Conference on
    Human Factors in Computing Systems, CHI ’20. ACM.
Maaz, M., Rasheed, H., Khan, S., and Khan, F. S. (2023). Video-chatgpt: Towards detailed video understanding via large vision and language
    models.
MacNeil, J. and Falconer, R. (2010). When learning the hard way makes learning easy: Building better lab note-taking skills. Journal of
    Chemical Education, 87(7):703–704.
MacNeil, S., Tran, A., Mogil, D., Bernstein, S., Ross, E., and Huang, Z. (2022). Generating diverse code explanations using the gpt-3 large
    language model. In Proceedings of the 2022 ACM Conference on International Computing Education Research - Volume 2, ICER 2022. ACM.
Manakul, P., Liusie, A., and Gales, M. J. (2023). Selfcheckgpt: Zero-resource black-box hallucination detection for generative large language
    models. arXiv preprint arXiv:2303.08896.

<!-- page 20 -->

20   • Bewersdorff et al., 2024

Mayer, R. E. (1997). Multimedia learning: Are we asking the right questions? Educational Psychologist, 32(1):1–19.
Mayer, R. E. (2021). Multimedia learning. Title from publisher’s bibliographic system (viewed on 29 Jun 2020).
Mayer, R. E. (2024). The past, present, and future of the cognitive theory of multimedia learning. Educational Psychology Review, 36(1):8.
Mayer, R. E. and Moreno, R. (2003). Nine ways to reduce cognitive load in multimedia learning. Educational Psychologist, 38(1):43–52.
McComas, W. F. (2014). “21st-Century Skills”, pages 1–1. SensePublishers.
Molenaar, I. (2022). Towards hybrid human-ai learning technologies. European Journal of Education, 57(4):632–645.
Nathan, M. J. and Sawyer, R. K. (2014). Foundations of the learning sciences. In The Cambridge handbook of the learning sciences, pages 21–43.
Neber, H. and Anton, M. (2008). Promoting pre-experimental activities in high-school chemistry: Focusing on the role of students’ epistemic
   questions. International Journal of Science Education, 30(13):1801–1821.
Nielsen, K. H. (2012). Scientific communication and the nature of science. Science & Education, 22(9):2067–2086.
Nitz, S., Ainsworth, S. E., Nerdel, C., and Prechtl, H. (2014). Do student perceptions of teaching predict the development of representational
   competence and biological knowledge? Learning and Instruction, 31:13–22.
NRC (2012). Framework for K-12 Science Education Practices, Crosscutting Concepts, and Core Ideas. National Academies Press.
OECD (2018). The Future of Education and Skills: Education 2023.
OpenAI (2023). Gpt-4 technical report.
OpenAI (2023). Gpt-4v(ision) system card. Technical report, OpenAI.
Ouyang, L., Wu, J., Jiang, X., Almeida, D., Wainwright, C. L., Mishkin, P., Zhang, C., Agarwal, S., Slama, K., Ray, A., Schulman, J., Hilton, J.,
   Kelton, F., Miller, L., Simens, M., Askell, A., Welinder, P., Christiano, P., Leike, J., and Lowe, R. (2022). Training language models to follow
   instructions with human feedback.
Paivio, A. (1991). Dual coding theory: Retrospect and current status. Canadian Journal of Psychology / Revue canadienne de psychologie,
   45(3):255–287.
Pavlik, J. V. (2023). Collaborating with chatgpt: Considering the implications of generative artificial intelligence for journalism and media
   education. Journalism & Mass Communication Educator, 78(1):84–93.
Penedo, G., Malartic, Q., Hesslow, D., Cojocaru, R., Cappelli, A., Alobeidli, H., Pannier, B., Almazrouei, E., and Launay, J. (2023). The refinedweb
   dataset for falcon llm: Outperforming curated corpora with web data, and web data only.
Richter, J. and Scheiter, K. (2019). Studying the expertise reversal of the multimedia signaling effect at a process level: evidence from eye
   tracking. Instructional Science, 47(6):627–658.
Richter, J., Scheiter, K., and Eitel, A. (2016). Signaling text-picture relations in multimedia learning: A comprehensive meta-analysis. Educational
   Research Review, 17:19–36.
Rombach, R., Blattmann, A., Lorenz, D., Esser, P., and Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. In
   Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 10684–10695.
Romera-Paredes, B., Barekatain, M., Novikov, A., Balog, M., Kumar, M. P., Dupont, E., Ruiz, F. J., Ellenberg, J. S., Wang, P., Fawzi, O., et al.
   (2023). Mathematical discoveries from program search with large language models. Nature, pages 1–3.
Schiff, D. (2020). Out of the laboratory and into the classroom: the future of artificial intelligence in education. AI &amp; SOCIETY,
   36(1):331–348.
Schiff, D., Biddle, J., Borenstein, J., and Laas, K. (2020). What’s next for ai ethics, policy, and governance? a global overview. In Proceedings of
   the AAAI/ACM Conference on AI, Ethics, and Society, pages 153–158.
Schnotz, W. and Bannert, M. (2003). Construction and interference in learning from multiple representation. Learning and instruction,
   13(2):141–156.
Setiawan, E. P. and Sukoco, H. (2021). Exploring first year university students’ statistical literacy: A case on describing and visualizing data.
   Journal on Mathematics Education, 12(3):427–448.
Seßler, K., Xiang, T., Bogenrieder, L., and Kasneci, E. (2023). PEER: Empowering Writing with Large Language Models, pages 755–761. Springer
   Nature Switzerland.
Shen, Y., Song, K., Tan, X., Li, D., Lu, W., and Zhuang, Y. (2023). Hugginggpt: Solving ai tasks with chatgpt and its friends in hugging face.
Su, Y., Lan, T., Li, H., Xu, J., Wang, Y., and Cai, D. (2023). Pandagpt: One model to instruction-follow them all.
Sweller, J., Kirschner, P. A., and Clark, R. E. (2007). Why minimally guided teaching techniques do not work: A reply to commentaries.
   Educational Psychologist, 42(2):115–121.
Taori, R., Gulrajani, I., Zhang, T., Dubois, Y., Li, X., Guestrin, C., Liang, P., and Hashimoto, T. B. (2023). Stanford alpaca: An instruction-following
   llama model. https://github.com/tatsu-lab/stanford_alpaca.
Touvron, H., Lavril, T., Izacard, G., Martinet, X., Lachaux, M.-A., Lacroix, T., Rozière, B., Goyal, N., Hambro, E., Azhar, F., Rodriguez, A., Joulin,
   A., Grave, E., and Lample, G. (2023a). Llama: Open and efficient foundation language models.
Touvron, H., Martin, L., Stone, K., Albert, P., Almahairi, A., Babaei, Y., Bashlykov, N., Batra, S., Bhargava, P., Bhosale, S., Bikel, D., Blecher,
   L., Ferrer, C. C., Chen, M., Cucurull, G., Esiobu, D., Fernandes, J., Fu, J., Fu, W., Fuller, B., Gao, C., Goswami, V., Goyal, N., Hartshorn, A.,
   Hosseini, S., Hou, R., Inan, H., Kardas, M., Kerkez, V., Khabsa, M., Kloumann, I., Korenev, A., Koura, P. S., Lachaux, M.-A., Lavril, T., Lee, J.,
   Liskovich, D., Lu, Y., Mao, Y., Martinet, X., Mihaylov, T., Mishra, P., Molybog, I., Nie, Y., Poulton, A., Reizenstein, J., Rungta, R., Saladi, K.,

<!-- page 21 -->

Taking the Next Step with Generative Artificial Intelligence:
                                                 The Transformative Role of Multimodal Large Language Models in Science Education • 21

   Schelten, A., Silva, R., Smith, E. M., Subramanian, R., Tan, X. E., Tang, B., Taylor, R., Williams, A., Kuan, J. X., Xu, P., Yan, Z., Zarov, I.,
   Zhang, Y., Fan, A., Kambadur, M., Narang, S., Rodriguez, A., Stojnic, R., Edunov, S., and Scialom, T. (2023b). Llama 2: Open foundation and
   fine-tuned chat models.
Treagust, D. F. (2008). The Role of Multiple Representations in Learning Science: Enhancing Students’ Conceptual Understanding and Motivation,
   pages 7–23. BRILL.
Van der Kleij, F. M., Feskens, R. C. W., and Eggen, T. J. H. M. (2015). Effects of feedback in a computer-based learning environment on students’
   learning outcomes: A meta-analysis. Review of Educational Research, 85(4):475–511.
van Gog, T. (2014). The Signaling (or Cueing) Principle in Multimedia Learning, pages 263–278. Cambridge University Press.
Van Leeuwen, T. and Kress, G. (1990). Reading images. Deakin University.
Venkit, P. N., Gautam, S., Panchanadikar, R., Wilson, S., et al. (2023). Nationality bias in text generation. arXiv preprint arXiv:2302.02463.
von Kotzebue, L., Gerstl, M., and Nerdel, C. (2014). Common mistakes in the construction of diagrams in biological contexts. Research in
   Science Education, 45(2):193–213.
Wellington, J. and Osborne, J. (2001). Language and literacy in science education.
Wong, F., Zheng, E. J., Valeri, J. A., Donghia, N. M., Anahtar, M. N., Omori, S., Li, A., Cubillos-Ruiz, A., Krishnan, A., Jin, W., et al. (2023).
   Discovery of a structural class of antibiotics with explainable deep learning. Nature, pages 1–9.
Wu, C., Yin, S., Qi, W., Wang, X., Tang, Z., and Duan, N. (2023a). Visual chatgpt: Talking, drawing and editing with visual foundation models.
Wu, S., Fei, H., Qu, L., Ji, W., and Chua, T.-S. (2023b). Next-gpt: Any-to-any multimodal llm.
Wu, Y., Henriksson, A., Duneld, M., and Nouri, J. (2023c). Towards Improving the Reliability and Transparency of ChatGPT for Educational
   Question Answering, pages 475–488. Springer Nature Switzerland.
Wu, Z., Pan, S., Chen, F., Long, G., Zhang, C., and Philip, S. Y. (2020). A comprehensive survey on graph neural networks. IEEE transactions on
   neural networks and learning systems, 32(1):4–24.
Ye, Q., Xu, H., Xu, G., Ye, J., Yan, M., Zhou, Y., Wang, J., Hu, A., Shi, P., Shi, Y., Li, C., Xu, Y., Chen, H., Tian, J., Qi, Q., Zhang, J., and Huang, F.
   (2023). mplug-owl: Modularization empowers large language models with multimodality.
Yeh, S. S. (2010). Understanding and addressing the achievement gap through individualized instruction and formative assessment. Assessment
   in Education: Principles, Policy & Practice, 17(2):169–182.
Yuan, A., Coenen, A., Reif, E., and Ippolito, D. (2022). Wordcraft: Story writing with large language models. In 27th International Conference
   on Intelligent User Interfaces, IUI ’22. ACM.
Zhai, X. (2023). Ai and machine learning for next generation science assessment.
Zhai, X. and Krajcik, J. (2022). Pseudo ai bias. arXiv preprint arXiv:2210.08141.
Zhai, X. and Nehm, R. H. (2023). Ai and formative assessment: The train has left the station. Journal of Research in Science Teaching,
   60(6):1390–1398.
Zhang, D., Li, S., Zhang, X., Zhan, J., Wang, P., Zhou, Y., and Qiu, X. (2023a). Speechgpt: Empowering large language models with intrinsic
   cross-modal conversational abilities.
Zhang, Y., Li, Y., Cui, L., Cai, D., Liu, L., Fu, T., Huang, X., Zhao, E., Zhang, Y., Chen, Y., et al. (2023b). Siren’s song in the ai ocean: A survey on
   hallucination in large language models. arXiv preprint arXiv:2309.01219.
Zhang, Z., Zhang, A., Li, M., Zhao, H., Karypis, G., and Smola, A. (2023c). Multimodal chain-of-thought reasoning in language models.
Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., and Stoica, I.
   (2023). Judging llm-as-a-judge with mt-bench and chatbot arena.
Zhu, D., Chen, J., Shen, X., Li, X., and Elhoseiny, M. (2023). Minigpt-4: Enhancing vision-language understanding with advanced large
   language models.
