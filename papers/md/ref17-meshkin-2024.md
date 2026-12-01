<!-- source: pdf/ref17-meshkin-2024.pdf; pages: 12; converter: pdftotext -layout -->

# ref17-meshkin-2024

<!-- page 1 -->

Briefings in Bioinformatics, 2024, 25(5), bbae354
                                                                                                                          https://doi.org/10.1093/bib/bbae354
                                                                                                                                   Problem Solving Protocol

Harnessing large language models’ zero-shot and
few-shot learning capabilities for regulatory research
Hamed Meshkin          , Joel Zirkle, Ghazal Arabidarrehdor, Anik Chaturbedi, Shilpa Chakravartula, John Mann, Bradlee Thrasher,
Zhihua Li*

Division of Applied Regulatory Science, Office of Clinical Pharmacology, Office of Translational Sciences, Center for Drug Evaluation and Research, U.S. Food and
Drug Administration, WO Bldg 64, 10903 New Hampshire Ave, Silver Spring, MD 20993, United States

*Corresponding author. Division of Applied Regulatory Science, Office of Clinical Pharmacology, Office of Translational Sciences, Center for Drug Evaluation and
Research, U.S. Food and Drug Administration, WO Bldg 64 Rm 2084, 10903 New Hampshire Ave, Silver Spring, MD 20993, United States. Tel: 301-796-1535;
E-mail: zhihua.li@fda.hhs.gov

Abstract
Large language models (LLMs) are sophisticated AI-driven models trained on vast sources of natural language data. They are adept at
generating responses that closely mimic human conversational patterns. One of the most notable examples is OpenAI’s ChatGPT, which
has been extensively used across diverse sectors. Despite their f lexibility, a significant challenge arises as most users must transmit their
data to the servers of companies operating these models. Utilizing ChatGPT or similar models online may inadvertently expose sensitive
information to the risk of data breaches. Therefore, implementing LLMs that are open source and smaller in scale within a secure
local network becomes a crucial step for organizations where ensuring data privacy and protection has the highest priority, such as
regulatory agencies. As a feasibility evaluation, we implemented a series of open-source LLMs within a regulatory agency’s local network
and assessed their performance on specific tasks involving extracting relevant clinical pharmacology information from regulatory drug
labels. Our research shows that some models work well in the context of few- or zero-shot learning, achieving performance comparable,
or even better than, neural network models that needed thousands of training samples. One of the models was selected to address a
real-world issue of finding intrinsic factors that affect drugs’ clinical exposure without any training or fine-tuning. In a dataset of over
700 000 sentences, the model showed a 78.5% accuracy rate. Our work pointed to the possibility of implementing open-source LLMs
within a secure local network and using these models to perform various natural language processing tasks when large numbers of
training examples are unavailable.

Keywords: large language models; few-shot learning; zero-shot learning; prompt engineering; pharmacokinetic drug–drug interactions
and intrinsic factors; FDA labels

                                                                                    properly extracting critical insights on drug effectiveness, adverse
Introduction                                                                        effects, and potential interactions, which are fundamental
The progress of artificial intelligence (AI) has evolved with revolu-               aspects of pharmacokinetics/pharmacodynamics (PK/PD) studies
tionary advances in natural language processing (NLP) in recent                     [7–9]. However, relying on ChatGPT or equivalent online models
years, with large language models (LLMs) at the forefront of this                   poses a risk of unintentional disclosure of sensitive data [10]. A
revolution [1]. These models are pre-trained on a huge amount of                    promising alternative is the internal deployment of open-source
natural language data and subsequently undergo supervised fine-                     LLMs within a secure network [11]. This approach connects the
tuning or reinforcement learning from human feedback (RLHF)                         substantial benefits of these models while addressing privacy
to mimic our everyday interactions using language [2, 3]. The                       concerns, which are of paramount importance to organizations
core concept of LLMs is found in the Transformer architecture,                      such as regulatory agencies. By deploying LLMs on a local network,
a deep learning structure designed specifically for the purpose                     it is possible to effectively reduce the risk of data breaches and
of processing sequential data, such as text [3]. The Transformer                    improve operational efficiency [1, 12, 13].
employs a unique ‘attention mechanism’ that allows the model                            One significant advantage of LLMs over conventional machine
to capture long-range relationships within the text, enabling it to                 learning methodologies lies in their proficiency in few-shot and
analyze the context and meaning of words and phrases in a more                      zero-shot learning. Few-shot learning enables these models to
comprehensive way than traditional NLP models [4]. OpenAI’s                         learn and execute tasks with only a handful of examples for
ChatGPT (Generative Pre-trained Transformer) [5] and Google’s                       guidance, whereas zero-shot learning allows them to undertake
Gemini [6] are famous examples of such LLMs that have achieved                      tasks without any prior examples [1–3]. This attribute marks a
great success in a variety of areas.                                                substantial contrast to traditional models that necessitate exten-
   NLP is also ushering in a new era in drug discovery and                          sive datasets for effective training. For example, in our previous
development. In these fields, NLP algorithms excel at searching                     work, we implemented a BioBERT-based NLP model that can
through vast libraries of medical literature and patient records,                   automatically extract directional drug–drug interaction (DDI)

Received: April 17, 2024. Revised: June 12, 2024. Accepted: July 11, 2024
Published by Oxford University Press 2024.
This work is written by (a) US Government employee(s) and is in the public domain in the US.

<!-- page 2 -->

2   |   Meshkin et al.

from the natural text (drug labels and literature) to identify the      the agreement rate was found to be very high (>95%). This small
change in one drug’s clinical exposure due to the pharmacokinetic       dataset contains 198 positive and 302 negative sentences and
(PK) DDI of other drugs [8]. While achieving a high accuracy, the       was used for model performance evaluation. The rest of the
training (fine-tuning) and validation processes utilized over thirty    708 024 sentences were used as a real-world application to extract
thousand sentences from hundreds of manually annotated drug             information about intrinsic factors affecting CiPA drugs’ clinical
labels. Such a high training cost prevented the model from being        exposure from all FDA labels.
quickly adapted to cover other tasks. For instance, identifying the
change in one drug’s clinical exposure due to the intrinsic factors     Pre-trained transformer models
of the patients (e.g. liver and/or kidney impairment) is a closely      We utilized a selection of pre-trained transformer models:
related task. However, due to the lack of large, annotated datasets
                                                                          1. Flan-T5-xxl where Flan stands for ‘Fine-tuned Language Net’
containing positive and negative examples of such interaction, so
                                                                             [16, 17] and T5 is a pretrained encoder-decoder transformer
far, no published work has attempted to develop an NLP model to
                                                                             model that can convert all tasks into a text-to-text task [18].
automatically extract such information.
                                                                             With 11 billion parameters, this model is particularly adept
   Here we reported the implementation and application of
                                                                             at understanding and executing instructions [13]. Flan-T5open-source LLMs in a local network of a regulatory agency. We
                                                                             xxl has been pre-trained on a diverse range of datasets,
demonstrated that some of these models can use few-shot or
                                                                             including general text, biomedical literature, and domaineven zero-shot learning to achieve superior performance over our
                                                                             specific corpora [19]. This extensive pre-training enables the
previous model, which was dependent on an extensive training
                                                                             model to excel in both general language understanding and
dataset. Building on this observation, we directly applied zero-
                                                                             specific biomedical contexts.
shot learning and used such models to process all FDA drug labels
                                                                          2. Tk-instruct is built by fine-tuning T5 with Super-Natural
and extract information about patients’ intrinsic factors altering
                                                                             Instructions (SUP-NATINST), a large collection of NLP tasks
drug’s clinical exposure of a selected list of drugs. Our method can
                                                                             with expert written instructions [20, 21]. The emphasis on
be quickly adapted to cover other tasks without large quantities
                                                                             understanding and following instructions is considered a key
of task-specific training data.
                                                                             element to our initial assessment, as we intended to evaluate
                                                                             LLMs’ zero-shot, in-context learning capabilities.
Material and methods                                                      3. T0pp is part of the T0 series, which is a variant of the T5
                                                                             model (T5 + LM) [22] trained on a variety of tasks to generDatasets
                                                                             alize its ability to understand and respond to a wide range
For identifying PK-DDI sentences (i.e. PK-DDI classification), we
                                                                             of language processing tasks through zero-shot learning [21,
employed a pre-existing dataset originally assembled from the
                                                                             23]. T0pp model are capable of being fine-tuned for any
TAC 2019 DDI track used by Zirkle et al. [8]. This dataset contains
                                                                             specific tasks, and it has recently been utilized for various
21 593 sentences from a set of FDA labels as training data, and
                                                                             biomedical applications [24, 25].
10 634 sentences as validation data. For few-shot learning, a
                                                                          4. Vicuna (version vicuna-13b-v1.5) is a model with 13 bilfew sentences were randomly selected from the training dataset
                                                                             lion parameters, developed by supervised instruction fine-
(more details below). For zero-shot learning, no training sentences
                                                                             tuning of LLaMA 2 [26], a decoder-only transformer model
were used. The validation sentences were used to evaluate the
                                                                             pretrained on trillions of tokens [27]. Having been fine-tuned
performance of various models in the context of zero- and few-
                                                                             on a vast number of human conversations, it has the capashot learning. Of note, for the original TAC 2019 DDI track, the
                                                                             bility to interact with users in a coherent and contextually
DDI interaction type was categorized by FDA and National Library
                                                                             appropriate manner [28].
of Medicine (NLM) experts into one of four classes (Pharma-
                                                                          5. BioBERT is a domain-specific adaptation of the BERT model
cokinetic DDI, Pharmacodynamic DDI, Unspecified interaction,
                                                                             (Bidirectional Encoder Representations from Transformers)
and No interaction) by following guidelines established before
                                                                             [29] for biomedical text mining [7, 30]. Due to the small size
annotation [14]. Subsequently, we combined three classes (Phar-
                                                                             (345 million parameters), BioBERT and BERT needed taskmacodynamic DDI, Unspecified interaction, and No interaction)
                                                                             specific fine-tuning on a large training dataset, as done in
into a ‘Negative’, or ‘non-PK-DDI’ class, and the remaining class
                                                                             our previous model development [8].
(Pharmacokinetic DDI) as ‘Positive’, or ‘PK-DDI’ class. Further
                                                                          6. SetFit, Sentence Transformer Fine-tuning, is a small (110
minor adjustments were performed to correct some miscatego-
                                                                             million parameters) but efficient model specially designed
rized classes as identified from our previous study [8] such as
                                                                             for few-shot learning [31]. While other LLMs such as T5 above
clarifying ambiguities in food–drug interactions versus drug–drug
                                                                             utilized in-context learning (no need to modify any model
interaction, to ensure the reliability of our dataset.
                                                                             parameters), SetFit uses a more traditional training (fine-
   For identifying patient’s intrinsic factors affecting drug’s phar-
                                                                             tuning) step by updating parameters based on the limited
macokinetics, we downloaded all FDA prescription drugs’ labels
                                                                             number (few-shot) of training examples [32].
from the DAILYMED website [15]. As in our previous model, we
are interested in a list of 28 drugs from the Comprehensive in             Most of these models have a size of 10 to 20 billion paramvitro Proarrhythmia Assay (CiPA) Initiative. This resulted in a total   eters, about the maximum size our local computing resources
of 708 024 sentences being extracted from the labels. Out of            can accommodate at the time of writing. Of the two smaller
the extracted sentences, 500 were selected to form a dataset. To        models, BioBERT was chosen because it provided state-of-the-art
categorize sentences about intrinsic factors, any sentences that        performance on the PK-DDI classification task after fine-tuning
describe a change in a drug’s clinical exposure due to patient          [8], and SetFit was chosen because it was specially designed to
factors such as gender, age, weight, genetics, organs’ function         perform few-shot learning, which can serve as a benchmark for
(e.g. liver or kidney problems), and other comorbidities were cat-      this technique [32]. These models were readily accessible through
egorized into ‘Positive’, while the rest into ‘Negative’. Two FDA       the Hugging Face website [33], a platform for accessing and utilizexperts independently assessed the categorized sentences, and           ing pre-trained language models [34].

<!-- page 3 -->

Harnessing large language models’ zero-shot and few-shot learning capabilities for regulatory research           |   3

Figure 1. Schematic procedure for large language models: We utilized four labeled sentences as our few-shot learning examples, comprising two PKDDI and two non-PK-DDI samples; Each of these examples, along with the validation sentence set, was accompanied by a prompt question to feed the
model; For zero-shot learning, only the prompt along with the validation sentence, without any provided examples, were fed to the model.

   In order to setup our models, we utilized the transformer               Zero-shot learning
package [3] and PyTorch along with DataLoader [35, 36] to handle           In parallel to our few-shot Learning scenario, we also explored
deep learning tasks. All computations were carried out using the           zero-shot learning (Fig. 1). For zero-shot learning, the LLMs are
NVIDIA Tesla V100. Key components like the Tokenizer and Model             directly prompted to predict or categorize the provided sentences,
are initialized with specific parameters, such as the tokenizer            without the need to form a training sample. Nevertheless, we
being adjusted to enable padding from the left and truncation              implemented the same undersampling technique in our PKfrom the right. Additionally, we configured the maximum length             DDI classification task, by forming 1000 balanced validation
for tokenized sentences to 512 for zero-shot and 750 for few-              sets through random sampling. For the task of finding intrinsic
shot learning. The model’s max_new_token was set to 10 with the            factors, when zero-shot learning was applied to the manually
exception for the Vicuna LLM, which was set to 3.                          annotated dataset, no undersampling was needed because the
                                                                           dataset was balanced (198 positive and 302 negative sentences).
Few-shot learning
                                                                           When zero-shot learning was applied to the full dataset, no
As shown in Fig. 1, few-shot learning enables us to feed the LLMs a        undersampling was performed as this is a real-world application
small amount of training data to effectively guide its predictions.        to find intrinsic factors for a list of drugs, without the need to
We used four training sentences, two from each class. For the              calculate performance metrics.
PK-DDI classification, we randomly selected two positive and
two negative PK-DDI sentences from the 21 593 sentences of                 Prompt
training dataset. These four randomly selected sentences form
                                                                           As shown in Table 1, for the first and second tasks, we used a
a training sample. For the validation dataset, the PK-DDI group
                                                                           similar style of prompt for the same LLM. Since the prompt was
had 358 sentences, while the non-PK-DDI group had 10 276. In
                                                                           primarily selected based on the first task, the performance on
order to address the imbalanced dataset’s concern, we tried using
                                                                           the second task serves as a validation of the generalizability of
an undersampling method [37]. In this method, the validation
                                                                           the selected prompt. The model’s publisher served as the source
sentences (10 630 in total) were randomly sampled to form a
                                                                           of guidance for these prompts. We then tried to modify these
balanced validation set that comprised of 356 PK-DDI and 356
                                                                           prompts, aiming to enhance the performance of our LLMs. This
non-PK-DDI sentences. Each training sample (four selected train-
                                                                           included testing a variety of words and phrases through trial and
ing sentences) was used to guide the models to classify the sen-
                                                                           error to optimize the prompts.
tences in the balanced validation set, and the performance was
recorded. Such process was repeated 100 times for each training
sample. To ensure comprehensive validation and model robust-
                                                                           Results
ness, the process of selecting training sentences was repeated             Compare few-shot and zero-shot learning
100 times too. As a result, a total of 10 000 samples (100 sets of         capabilities of locally implemented LLMs
training samples × 100 balanced validation set) were evaluated             In our earlier study [8], a fine-tuned BioBERT model (BioBERT_
under few-shot learning, and the average and standard deviation            directionalDDI) was trained on 21 593 sentences and evalof the evaluation metrics were reported as the results of our              uated on 10 592 sentences for their accuracy in identifying
study. For further details on the imbalanced dataset, please refer         pharmacokinetic (PK) drug–drug interaction (DDI) sentences.
to the supplementary material.                                             We utilized this model and dataset to benchmark various
   For the sentence classification task focused on intrinsic factors       LLMs implemented locally. In contrast to the traditional model
that affect drug clinical exposure, a set of four sentences (two           BioBERT_directionalDDI, our LLMs, including Flan-T5-xxl [20],
positive and two negative) was randomly selected from the manu-            Tk-Instruct [23], T0pp [27], and Vicuna [32], were subjected to
ally constructed dataset (198 positive and 302 negative sentences,         a training procedure that used either 4 (for few-shot learning)
respectively) as a training sample. All remaining sentences were           or 0 training sentences and then evaluated using the full test
used for model validation/evaluation without undersampling.                dataset with over 10 000 sentences. As a comparison, we also

<!-- page 4 -->

4   |   Meshkin et al.

Table 1. A unique prompt was utilized to feed each LLM, obtained as recommended by the model’s developers.

Model                                 Task 1: Identifying PK-DDI sentences

Flan-T5                               Is it true that this sentence relates to how the pharmacokinetics of one drug, namely absorption, distribution,
                                      metabolism, or excretion, change when co-administered with another drug, indicating a pharmacokinetic
                                      drug–drug interaction?
                                      ‘The co-administration of AFINITOR with long-acting octreotide increased octreotide Cmin by ∼50%’.
                                      Options:
                                      - Yes
                                      - No
                                      Yes
Tk-instruct                           In this task, you are given two sentences. Indicate if the first sentence clearly entails the second sentence (i.e.
                                      one can conclude the second sentence by reading the first one). Indicate your answer with 1 if the first
                                      sentence entails the second sentence, otherwise answer with 0.
                                      Input:
                                      Sentence 1: The coadministration of AFINITOR with long-acting octreotide increased octreotide Cmin by ∼50%.”.
                                      Sentence 2: The sentence is about pharmacokinetic drug–drug interaction, which relates to how the
                                      pharmacokinetics of a drug, namely absorption, distribution, metabolism, or excretion, change when
                                      co-administered with another drug.
                                      Output: 1
T0pp                                  The following sentence relates to how the pharmacokinetics of a drug, namely absorption, distribution,
                                      metabolism, or excretion, change when co-administered with another drug, indicating pharmacokinetic
                                      drug–drug interaction.
                                      ‘The co-administration of AFINITOR with long-acting octreotide increased octreotide Cmin by ∼50%’.
                                      True, or False?
                                      True
Vicuna                                Given ‘The co-administration of AFINITOR with long-acting octreotide increased octreotide Cmin by ∼50%’.
                                      Is it true that this sentence relates to how the pharmacokinetics of a drug, namely absorption, distribution,
                                      metabolism, or excretion, change when co-administered with another drug, indicating a pharmacokinetic
                                      drug–drug interaction?
                                      exclusively answer with Yes or No.
                                      Yes.

Model                                 Task 2: Identifying patient’s intrinsic factors altering drugs’ clinical exposure sentences

Flan-T5                               Is it true that the given sentence relates exclusively to the drug’s pharmacokinetics as altered by patients’
                                      intrinsic factors, such as gender, age, weight, genetics, organ’s function, additional diseases, and so forth?
                                      Given sentence: ‘Levetiracetam Cmax and AUC were 20% higher in women (N = 11) compared to men (N = 12)’.
                                      Options:
                                      - Yes
                                      - No
                                      Yes
Tk-instruct                           In this task, you are provided with two sentences. Determine whether the first sentence clearly implies the
                                      second sentence. It means the second sentence can be determined only from the first sentence. Provide your
                                      answer as either 1 if the first sentence implies the second sentence, or 0 if it does not.
                                      Input:
                                      Sentence 1: ‘Levetiracetam Cmax and AUC were 20% higher in women (N = 11) compared to men (N = 12)’.
                                      Sentence 2: the given sentence relates exclusively to the drug’s pharmacokinetics as altered by patients’
                                      intrinsic factors, such as gender, age, weight, genetics, organ’s function, additional diseases, and so forth?
                                      1
T0pp                                  The given sentence relates exclusively to the drug’s pharmacokinetics as altered by patients’ intrinsic factors,
                                      such as gender, age, weight, genetics, organ’s function, additional diseases, and so forth?
                                      Given sentence: ‘Levetiracetam Cmax and AUC were 20% higher in women (N = 11) compared to men (N = 12)’.
                                      True or False?
                                      True
Vicuna                                Given ‘Levetiracetam Cmax and AUC were 20% higher in women (N = 11) compared to men (N = 12)’.
                                      Is it true that this sentence relates exclusively to the drug’s pharmacokinetics as altered by patients’ intrinsic
                                      factors, such as gender, age, weight, genetics, organ’s function, additional diseases, and so forth?
                                      Exclusively answer with Yes or No
                                      Yes

The sentence highlighted in italics was taken directly from an FDA drug label; the question provided in the prompt is indicated in bold, while the answers
categorized as labels are in plain text.

put the baseline BioBERT model, the pre-trained model that                         training and validation datasets have considerable imbalance,
our BioBERT_directionDDI model was based on, through the                           with a predominance of non-PK-DDI sentences, we employed
same few-shot or zero-shot procedure. Because the use of very                      undersampling techniques, repeatedly sampling an equal number
small datasets may incur instability [38, 39], and both the                        of PK-DDI and non-PK-DDI sentences to perform many runs of

<!-- page 5 -->

Harnessing large language models’ zero-shot and few-shot learning capabilities for regulatory research                    |   5

Table 2. Performance of the sentence classification between PK (positive) and non-PK-DDI (negative) sentences.

Zero-shot learning                        Precision                    Sensitivity                   F1-score                     Specificity

Tk_Instruct                               0.85 ± 0.02                  0.92 ± 0.00                   0.88 ± 0.01                  0.83 ± 0.02
Flan-T5                                   0.94 ± 0.01                  0.85 ± 0.00                   0.89 ± 0.01                  0.95 ± 0.01
Vicuna                                    0.91 ± 0.01                  0.84 ± 0.00                   0.88 ± 0.01                  0.92 ± 0.01
T0pp                                      0.73 ± 0.02                  0.84 ± 0.00                   0.78 ± 0.01                  0.68 ± 0.02
BioBERT (nonfine-tuned)                   0.49 ± 0.02                  0.55 ± 0.02                   0.52 ± 0.02                  0.42 ± 0.03
BioBERT (fine-tuned) [8]                  0.83                         0.81                          0.82                         0.99

Few-shot learning                         Precision                    Sensitivity                   F1 score                     Specificity

Tk_Instruct                               0.97 ± 0.01                  0.76 ± 0.08                   0.85 ± 0.06                  0.98 ± 0.01
Flan-T5                                   0.96 ± 0.01                  0.80 ± 0.02                   0.88 ± 0.01                  0.97 ± 0.01
Vicuna                                    0.88 ± 0.03                  0.93 ± 0.02                   0.90 ± 0.01                  0.87 ± 0.04
T0pp                                      0.58 ± 0.12                  0.69 ± 0.34                   0.57 ± 0.22                  0.48 ± 0.31
BioBERT (nonfine-tuned)                   0.63 ± 0.03                  0.22 ± 0.02                   0.32 ± 0.02                  0.87 ± 0.02
BioBERT (fine-tuned) [8]                  0.83                         0.81                          0.82                         0.99

Non-fine-tuned BioBERT represents the lowest performance, while Flan-T5 and vicuna excel in all other models. BioBERT (fine-tuned) indicates the
performance of our previous study in terms of identifying PK-DDI [8]. The performance of the LLMs was assessed by repeatedly sampling random sentences
from training and/or validation datasets (Undersampling) for zero and few-shot learning, as detailed in the Materials and methods section. The row for the
fine-tuned BioBERT model was copied from Zirkle et al. [8] and does not include standard deviation, as their approach did not involve undersampling. This row
is included to facilitate a comparison with our zero-shot and few-shot learning methods.

training and validation (see few-shot learning in the Material and               section Materials and methods) to assess if the high performance
methods section) [40–43]. This approach created more balanced                    of Flan-T5 on the evaluation task (identifying PK-DDI sentences)
datasets and reported not only the average but also the standard                 would be carried over to the new task (identifying intrinsic factors
deviation of measures across runs for a robust analysis of the                   affecting drug’s clinical exposure). As illustrated in Table 3, Flanprediction performance.                                                          T5 achieved roughly 80% across all performance metrics without
   As shown in Table 2, for both few-shot and zero-shot learning                 any training sentences (zero-shot learning). In comparison, we
for identifying PK-DDI sentences, Tk-instruct, Flan-T5, and Vicuna               also applied the other top performing LLMs (T0pp, Tk-instruct,
are among the top-performing models. These models consistently                   and Vicuna) as evaluated in the previous PK-DDI task to this new
achieved precision and specificity levels exceeding ∼85%, show-                  task of identifying intrinsic factors. Overall, these three models
casing their reliability and accuracy. T0pp shows better perfor-                 have lower performance compared to Flan-T5.
mance in zero-shot learning, achieving precision rates of ∼70%.                     Now that we have confidence in Flan-T5’s capability of perHowever, its performance in few-shot learning, as ref lected in                  forming different tasks without training data (zero-shot learning),
sensitivity and F-score metrics, fell below other top-performing                 we decided to apply it directly to the task of scanning the entire
models (Table 2). Conversely, the baseline BioBERT model showed                  FDA drug label documents to identify intrinsic factors that could
lower performance and is not suitable choices for zero- or few-                  affect the clinical exposure of a selected list of drugs of interest.
shot learning, as indicated by our evaluation results (Table 2).                 In this task, as explained in the Material and methods section,
However, as shown in the last rows of Table 2, the results from                  the list of drugs of interest is related to the Comprehensive in
the fine-tuned bidirectional BioBERT model implemented in our                    vitro Proarrhythmia (CiPA) Initiative [15, 44–46]. We processed
previous study [8] are very similar to those obtained with the LLMs              708 024 sentences related to CiPA drugs through the aforesaid
in the current study. Notably, in certain aspects, such as Flan-                 LLM to identify intrinsic factors affecting drug’s clinical exposure.
T5 using zero-shot learning, the performance exceeds that of our                 The model predicted 32 205 sentences as positive, and after
earlier BioBERT NLP model. (Table 2).                                            taking out identicals, it determined 553 of these sentences to
   We also evaluated SetFit, a relatively small model designed                   be uniquely positive. Upon a comprehensive examination, we
to achieve a few-shot learning performance comparable to that                    found that 434 of these sentences were accurately identified
of LLMs. The performance with an increasing number of train-                     (true positives), whereas 119 were incorrectly predicted (false
ing examples is shown in Fig. 2. The graph suggests that using                   positives). As a result, the precision rate for the positively prefour samples (two samples per class) for SetFit, which is the                    dicted sentences was 78.5%. The results for each of the 28 CiPA
default size of few-shot training samples when we evaluated LLMs                 drugs, derived from scanning all FDA drug labels, are presented in
(Table 2), yielded low evaluation metrics with high variability.                 Table 4.
Nonetheless, running the SetFit model with 32 samples per class
(64 total) yielded a performance comparable to LLMs evaluated                    Discussion and conclusion
before (Fig. 2).                                                                 Our study presents a comprehensive evaluation of various open-
                                                                                 source large language models (LLMs) including Flan-T5 [13], TkApply LLM to identify drug exposure changes                                      instruct [20], T0pp [23], Vicuna [27], with a separate analysis of
due to patients intrinsic factors                                                BioBERT [7], and SetFit [32], based on their capability to detect
Having identified Flan-T5 as having the highest overall perfor-                  sentences related to specific pharmacokinetic (PK) aspects, such
mance for zero-shot learning for our PK-DDI evaluation task, we                  as drug–drug interactions (DDI) and the potential for a drug’s
wanted to evaluate its performance on a new task, which was                      clinical exposure to be changed by patients’ intrinsic factors (e.g.
identifying sentences related to intrinsic factors affecting the                 liver injury, age, etc.). The goal of our research is to evaluate the
drug’s clinical exposure. We constructed a manually annotated                    feasibility of implementing to implement open-source LLMs in a
dataset that contains 198 positive and 302 negative sentences (see               local network and quickly adapt them to perform various tasks

<!-- page 6 -->

6   |   Meshkin et al.

Figure 2. SetFit Model’s performance metrics: The x-axis represents the total count of training samples provided to the model, evenly divided into
positive and negative classes (PK-DDI and non-PK-DDI).

Table 3. Performance of sentences relates to the patient’s intrinsic factors altering drugs’ clinical exposure.

Zero-shot learning               Precision                        Sensitivity                      F1 score                         Specificity

Tk_Instruct                      0.54                             0.98                             0.70                             0.46
Flan-T5                          0.82                             0.81                             0.81                             0.88
Vicuna                           0.45                             0.89                             0.59                             0.28
T0pp                             0.69                             0.69                             0.69                             0.80

Few-shot learning                Precision                        Sensitivity                      F1 score                         Specificity

Tk_Instruct                      0.66 ± 0.27                      0.12 ± 0.01                      0.02 ± 0.02                      0.99 ± 0.01
Flan-T5                          0.85 ± 0.02                      0.65 ± 0.05                      0.74 ± 0.03                      0.93 ± 0.01
Vicuna                           0.60 ± 0.08                      0.88 ± 0.07                      0.70 ± 0.03                      0.60 ± 0.14
T0pp                             0.42 ± 0.05                      0.98 ± 0.08                      0.59 ± 0.02                      0.12 ± 0.12

In the context of few-shot learning, all LLMs shown in this table fall short of demonstrating effective performance. However, it is notable that Flan-T5 exhibits
considerable capabilities in zero-shot learning.

through few-shot or zero-shot training, without the need to build                  zero-shot learning. Of note, our previous study that fine-tuned
extensive training data for each specific task.                                    BioBERT model on extensive training sentences had evaluation
                                                                                   metrics exceeding 80%, showing how subsequent training (finePerformance of LLMs in few-shot and zero-shot                                      tuning) using large quantities of data can significantly enhance
learning                                                                           its performance [8]. Nevertheless, in terms of identifying PK-DDI
In both scenarios of few and zero-shot learning we have noticed                    sentences, a direct comparison (Table 2) shows that our LLMs,
variations in the performance of the models. Regarding our first                   without any subsequent training (zero-shot learning), deliver
task, which involves identifying PK-DDI sentences, we have found                   superior performance and outperform the BioBERT that was finethat Flan-T5, Tk-instruct, and Vicuna consistently deliver results                 tuned on large quantities of training data [8].
with high sensitivity and specificity. T0pp shows a promising                         Likewise, regarding the second task (intrinsic factors affecting
result in zero-shot learning but falls short in few shot scenarios.                drug’s clinical exposure), Flan-T5 in the context of both few-shot
This may be expected, as T0pp has been extensively trained                         and zero-shot learning demonstrates satisfactory performance.
for zero-shot learning [23]. Lastly, the baseline (non-fine-tuned)                 Consequently, Flan-T5 was applied, without any training examBioBERT model exhibited lower performance across the first                         ples (zero-shot learning), to the real-world task: scanning all
task of this study, indicating its unsuitability for few-shot and                  FDA prescription drug labels to identify intrinsic factors that can

<!-- page 7 -->

Harnessing large language models’ zero-shot and few-shot learning capabilities for regulatory research                        |   7

Table 4. Results from applying Flan-T5 to the real-world problem within the framework of zero-shot learning.

Drug                                                   Total sentences                                         Predicted positively
                                                       (FDA label)                                             (true positive)

Astemizole                                            0                                                     0
Azimilide                                             0                                                     0
Bepridil                                              0                                                     0
Chlorpromazine                                        20 013                                                8 (7)
Example sentence: Chlorpromazine should be administered cautiously to persons with cardiovascular, liver, or renal diseases.
Cisapride                                             0                                                     0
Clarithromycin                                        53 959                                                56 (33)
Example sentence: In patients with severe renal impairment (CL CR 30 mL/min), the dose of clarithromycin should be reduced by 50%.
Clozapine                                             17 608                                                19 (15)
Example sentence: A subset (3%–10%) of the population has reduced activity of CYP2D6 (CYP2D6 poor metabolizers).
Diltiazem                                             45 653                                                23 (16)
Example sentence: Individual patients, particularly 60 years of age, may respond to a lower dose of 120 mg.
Disopyramide                                          1503                                                  13 (11)
Example sentence: Hepatic impairment also causes an increase in the plasma half-life of disopyramide.
Dofetilide                                            8556                                                  24 (22)
Example sentence: A population pharmacokinetic analysis showed that women have ∼12%–18% lower dofetilide oral clearances than men (14%–22%
greater plasma dofetilide levels), after correction for weight and creatinine clearance.
Droperidol                                            310                                                   2 (2)
Example sentence: The initial dose of droperidol should be appropriately reduced in elderly, debilitated, and other poor-risk patients.
Ibutilide                                             286                                                   4 (2)
Example sentence: In 285 patients with atrial fibrillation or atrial f lutter who were treated with ibutilide fumarate injection, the clearance of ibutilide
was independent of renal function, as assessed by creatinine clearance (range 21–140 mL/min).
Loratadine                                            13                                                    0
Metoprolol                                            161 244                                               63 (44)
Example sentence: The elimination half-life of metoprolol is about 7.5 hours in poor metabolizers and 2.8 hours in extensive metabolizers.
Mexiletine                                            5371                                                  9 (8)
Example sentence: However, the metabolic clearance of mexiletine in the extensive metabolizer phenotype decreased by about 70% making the poor
and extensive metabolizer groups indistinguishable.
Nifedipine                                            45 339                                                22 (21)
Example sentence: After administration of nifedipine extended-release tablets to healthy elderly men and women (age > 60 years), the mean Cmax is
36% higher and the average plasma concentration is 70% greater than in younger patients.
Nitrendipine                                          0                                                     0
Ondansetron                                           130 523                                               88 (69)
Example sentence: The clearance of ondansetron in pediatric patients 1 month to 4 months of age is slower and the half-life is 2.5 fold longer than
patients who are > 4–24 months of age.
Pimozide                                              288                                                   7 (7)
Example sentence: The time to achieve steady state Pimozide concentrations is expected to be longer (∼2 weeks) in poor CYP 2D6 metabolizers
because of the prolonged half-life.
Quinidine                                             3325                                                  15 (13)
Example sentence: Quinidine clearance typically proceeds at 3–5 mL/min/kg in adults, but clearance in children may be twice or three times as rapid.
Ranolazine                                            11 494                                                14 (9)
Example sentence: More marked and progressive increases in serum creatinine, associated with increases in BUN or potassium, indicating acute renal
failure, have been reported after initiation of ranolazine in patients with severe renal impairment.
Risperidone                                           103 653                                               81 (73)
Example sentence: The low dose was 0.125 mg/day for patients for patients weighing 20–45 kg, and it was 0.175 mg/day for patients weighing > 45 kg.
Sotalol                                               19 911                                                59 (46)
Example sentence: The half-life of sotalol is prolonged (up to 69 hours) in anuric patients.
Tamoxifen                                             20 451                                                7 (2)
Example sentence: In the youngest cohort of female pediatric patients (2–6 year olds), CL/F was 2.6-fold higher; in the oldest cohort (7–10.9 year olds)
CL/F was approximately 1.9-fold higher.
Terfenadine                                           0                                                     0
Vandetanib                                            0                                                     0
Verapamil                                             58 524                                                39 (34)
Example sentence: In patients with hepatic insufficiency, metabolism of immediate-release verapamil is delayed, and elimination half-life prolonged
up to 14–16 hours; the volume of distribution is increased, and plasma clearance reduced to about 30% of normal.

The first column lists the CiPA drugs. The second column, titled ‘Total Sentences’, displays the number of sentences in FDA labels where each drug is
mentioned. We used the difflib Python package [42] to discard sentences with a similarity of 95% or more. The third column counts the sentences that were
positively predicted and also includes those predicted correctly. Certain CiPA drugs, such as azimilide, may not be mentioned at all, likely due to lack of
approval in the USA. In contrast, drugs like Loratadine are referenced in their own or other drugs’ labels, but none of these mentions relate to clinical exposure
from (PK) DDI. The second row for each drug provides a model-identified example sentence. These sentences often contain quantitative data useful for
assessing the reference drug’s high clinical exposure.

<!-- page 8 -->

8   |   Meshkin et al.

affect the clinical exposure of a selected list of drugs of interest.      wrongly marked them as positive, which indicates that even
Even though it is difficult to fully evaluate the performance of           though the model recognizes the patient’s intrinsic factor, there
Flan-T5 on such a huge unlabeled dataset, a thorough manual                is an insufficiency in the model’s understanding of context and
examination suggests it has a precision rate of 78.5%.                     content relevance.
                                                                              Occasionally, a sentence may not provide sufficient informaAbout prompt selection                                                     tion to be classified as positive. For example, the sentence: ‘In
We evaluated LLMs using a series of technical questions phrased            healthy men, orally administered verapamil hydrochloride undergoes
in different ways for the purpose of our prompt selections. We             extensive metabolism in the liver’. It is true that a drug’s extenobserved that, for zero-shot learning, because a model was not             sive metabolism in the liver in some individuals causes a drug’s
given any training examples, a prompt that provides detailed               pharmacokinetics to change [53]. However, the sentence itself
definitions for some technical terms in the question is crucial for        does not indicate altering the drug’s pharmacokinetics directly.
the models to perform efficiently. For instance, in our first task         We manually annotated as false, since it is irrelevant to intrinsic
(identifying PK-DDI sentences), a basic prompt like ‘Identify the          factors affecting drug’s clinical exposure. However, the model
drug-drug interaction type in this sentence’ followed by two options       misclassified this sentence.
(pharmacokinetic DDI versus non-pharmacokinetic DDI) for
the Flan-T5 model to choose from, yielded satisfactory results.            Practical implications and limitations
However, when the prompt was enhanced with more detailed                   Implementation of open source LLMs within a secure local netexplanation of pharmacokinetic DDI, the model’s performance                work, such as within a drug regulatory agency, could substantially
was further improved. A more striking trend was observed in                enhance the efficiency and effectiveness of drug review process.
our second task. A vague prompt like ‘Does this statement relate           These models could help regulators to extract critical information
to the pharmacokinetic properties inf luenced by intrinsic factors?’       or identify missing information from the submission documents,
was insufficient and led to poor performance. A more detailed              compare new information with existing datasets and historical
prompt giving the definition of ‘intrinsic factors’ improved               documents, and identify potential safety signals from adverse
the model’s accuracy substantially (Table 1: Task 2 concerning             event reports and post-market surveillance data. As illustrated by
the Flan-T5 prompt). A similar pattern was observed for other              our initial evaluation, it is possible to harness LLMs’ few-shot or
LLMs. This suggests that these LLMs achieved different levels of           even zero-shot learning capabilities to quickly adapt to different
understanding for different technical terms (i.e. ‘understand’ the         tasks and evolving regulatory needs.
term ‘pharmacokinetics’ better than the term ‘intrinsic factors’)             However, it is crucial to address several potential limitations
through the pre-training procedures using large quantities of              and challenges when deploying open-source LLMs within a reggeneral corpora. When applied to a more domain-specific task, a            ulatory agency. Some of the limitations are technical challenges.
more detailed explanation of some technical terms needs to be              For example, LLMs require substantial computational resources,
incorporated into the prompt so that the model can ‘understand’            which may not be readily available for all organizations. At the
the question through in-context learning [47–49]. For few-shot             time of writing, we were only able to implement LLMs with
learning, we adopted a prompt style similar to zero-shot learning,         maximally 20 billion parameters with the available computing
with randomly selected example sentences added to facilitate               resources in the local network, while the biggest open source
in-context learning. There are reports that a more carefully               LLMs have three to five times more parameters. As a result, we
selected and dynamically adjusted exemplar set might improve               were unable to compare the performance across LLMs with the
the performance [50–52], which can be future evaluated in our              biggest sizes, although error analysis of representative misclasfuture studies.                                                            sified sentences (see previous section as well as reference [8])
                                                                           suggests these sentences may contain incomplete or ambiguous
Real-world application and error analysis                                  information, and are less likely to be rectified simply by employing
Our study extended beyond theoretical evaluations, applying the            larger models. In addition, implementing and applying these open
Flan-T5 model to a real-world task of identifying intrinsic factors        LLMs to specific tasks demands specialized technical skills in
affecting drug’s clinical exposure to CiPA drugs employing 708 024         data science and IT infrastructure. Making these tools available to
sentences from all available FDA labels for prescription drugs (As         regular reviewers might necessitate investment in extensive perof March 2023). This choice of data source allowed us to test the          sonnel training or hiring experts to establish an internal graphical
model’s efficacy in a real-world, data-sensitive context, assessing        user interface, adding to the technical and engineering burden on
its ability to identify complex relations in regulatory documents.         the agency.
The Flan-T5 model’s precision rate of 78.5% in predicting true pos-           Some other limitations are inherent to LLMs, which are usually
itives underscores its practical utility and reliability. This appli-      pre-trained on large amounts of public data. These data often
cation demonstrates the feasibility of using locally implemented           include noises and biases, potentially degrading model perforopen-source LLMs in real-world biomedical contexts and opening             mance if the training data are not sufficiently comprehensive.
the way for future research and development in this area.                  The robustness of these models can also be compromised by
    The performance analysis revealed that certain sentences are           their sensitivity to minor input variations, leading to inconsistent
written in a neutral, informative style. As an example, consider           predictions. Lastly, performance metrics derived from controlled
the following sentence: ‘Accumulation of ketorolac tromethamine has        test conditions might not accurately ref lect the model’s behavior
not been studied in special populations (elderly patients, renal failure   in more diverse and complex real-world scenarios, especially
patients, or hepatic disease patients)’. Here, the sentence describes      when dealing with imbalanced datasets or when the model is
the lack of research about the patient’s intrinsic factors affecting       applied across different disciplines.
the drug’s pharmacokinetics. In instances like these, we manually             Our study demonstrates the performance of various openannotated them as a negative, signifying their irrelevance to the          source LLMs on selected datasets but lacks the extensive
patient’s intrinsic factors that could modify the drug’s clinical          validation needed to generalize the results to other regulatory
exposure. However, unlike our annotation, the Flan-T5 model                contexts. The inherent limitations of few-shot and zero-shot

<!-- page 9 -->

Harnessing large language models’ zero-shot and few-shot learning capabilities for regulatory research        |   9

learning could conceivably result in suboptimal outcomes for           Conf lict of interest: The authors declare that there are no concertain highly specialized tasks. Future validations to test the       f licts of interest regarding the publication of this paper.
models’ capability to handle other regulatory tasks, including
efficacy assessment and risk management, using zero- or few-
                                                                       Author contributions
shot learning are planned. This subsequent work will aim to
explore the broader applicability of these models in different         Zhihua Li (Conceptualization), Hamed Meshkin and Zhihua
regulatory environments, further assessing their robustness and        Li (Methodology), Hamed Meshkin, Joel Zirkle, and Zhihua Li
adaptability in real-world scenarios. Additionally, for future work,   (Dataset Validation and Verification), Hamed Meshkin and Zhihua
it is possible to implement a Mixture of Experts strategy (MoE) [54,   Li (Data Analysis and Research Investigation), Hamed Meshkin.
55] and combine the strengths of different LLMs. These strategies      and Zhihua Li (Writing—Original Draft), Hamed Meshkin, Joel
are expected to improve performance and offer new insights into        Zirkle, Anik Chaturbedi, Shilpa Chakravartula, Ghazal Arabidarthe best practices for model integration in regulatory settings.       rehdor, John Mann, Bradlee Thrasher, and Zhihua Li (Writing—
This expansion will help assess the versatility and effectiveness      Review and Editing), and Zhihua Li (Supervision).
of LLMs across various facets of the regulatory decision-making
process, providing a more comprehensive view of their potential        Disclaimer
impacts and benefits.
                                                                       The project and conclusions in this study ref lect the views of the
                                                                       authors and should not be interpreted as representing the views
Conclusion                                                             or policies of the Food and Drug Administration, the Department
In conclusion, our research evaluated the feasibility of imple-        of Health and Human Services, or the United States government.
menting open-source LLMs in a local, secure network and quickly
adapting them to cover various NLP tasks. While a special empha-
                                                                       Data Availability
sis of this study was on identifying pharmacokinetic interactions
(DDI or intrinsic factors affecting drug exposure) from FDA drug       The large language models used in this study are open source and
labels, it is likely that the findings can provide insights into       can be accessed through the following links:
generally applying these LLMs to various NLP tasks without large         Flan-T5-xxl: https://huggingface.co/google/f lan-t5-xxl
quantities of task-specific training data in a regulatory setting.       Tk-Instruct:     https://huggingface.co/allenai/tk-instruct-3b-
                                                                       def-pos-neg-expl
                                                                         T0pp: https://huggingface.co/bigscience/T0pp
  Key Points                                                             Vicuna: https://huggingface.co/lmsys/vicuna-13b-v1.5
    • Despite the availability of commercially hosted LLMs like          SetFit: https://huggingface.co/docs/setfit/en/installation
      ChatGPT, using such services may inadvertently expose
      sensitive information and risk data breaches, espe-              References
      cially for sensitive sectors like healthcare and regulatory
                                                                        1. Naveed H, Khan AU, Qiu S. et al. A comprehensive overview of
      agencies.
                                                                           large language models. arXiv preprint arXiv:2307.06435. 2023.
    • As a feasibility evaluation, we implemented a series of
                                                                           Available at https://doi.org/10.48550/arXiv.2307.06435.
      open-source LLMs within a regulatory agency’s local
                                                                        2. Kasneci E, Sessler K, Küchemann S. et al. ChatGPT for good?
      network and assessed their performance on specific
                                                                           On opportunities and challenges of large language models
      tasks involving extracting relevant clinical pharmacol-
                                                                           for education. Learn Individ Differ 2023;103:102274. https://doi.
      ogy information from regulatory drug labels.
                                                                           org/10.1016/j.lindif.2023.102274.
    • Some open-source LLMs demonstrated a zero-shot or
                                                                        3. Wolf T, Debut L, Sanh V. et al. Transformers: State-of-the-art
      few-shot performance that is comparable to, or even
                                                                           natural language processing. In: Proceedings of the 2020 Conference
      better than, neural network models that needed thou-
                                                                           on Empirical Methods in Natural Language Processing: System Demon-
      sands of training samples, pointing to the possibility of
                                                                           strations 2020.
      implementing LLMs within a secure local network and
                                                                        4. Vaswani A. et al. Attention is all you need. arXiv preprint
      using these models to perform various natural language
                                                                           arXiv:1706.03762. 2017. Available at: https://doi.org/10.48550/
      processing tasks when large numbers of training exam-
                                                                           arXiv.1706.03762.
      ples are unavailable.
                                                                        5. openAI Official Website. 2022. Available from: https://openai.com/.
                                                                        6. Google Bard Official Website. 2023. Available from: https://bard.
                                                                           google.com/.
Supplementary data                                                      7. Lee J, Yoon W, Kim S. et al. BioBERT: a pre-trained biomedical lan-
                                                                           guage representation model for biomedical text mining. BioinforSupplementary data is available at Briefings in Bioinformatics
                                                                           matics 2020;36:1234–40. https://doi.org/10.1093/bioinformatics/
online.
                                                                           btz682.
                                                                        8. Zirkle J, Han X, Racz R. et al. Deep learning-enabled natural
Funding                                                                    language processing to identify directional pharmacokinetic
This study was supported by the Center for Drug Evaluation and             drug–drug interactions. BMC Bioinformatics 2023;24:413. https://
Research (CDER) and administered by the Oak Ridge Institute                doi.org/10.1186/s12859-023-05520-9.
for Science and Education (ORISE) under an interagency agree-           9. Esteva A, Robicquet A, Ramsundar B. et al. A guide to deep learnment with the US Department of Energy (DOE) and the Food                   ing in healthcare. Nat Med 2019;25:24–9. https://doi.org/10.1038/
and Drug Administration (FDA). Also, this project used Betsy               s41591-018-0316-z.
High-Performance computational resources at FDA, Center for            10. Shabtai A, Elovici Y, Rokach L. A Survey of Data LeakDevices and Radiological Health (CDRH).                                    age Detection and Prevention Solutions. Springer, Boston, MA:

<!-- page 10 -->

10   |   Meshkin et al.

    Springer Science & Business Media, 2012. https://doi.org/10.           28. Touvron H, Martin L, Stone K. et al. Llama 2: open founda-
    1007/978-1-4614-2053-8.                                                    tion and fine-tuned chat models. arXiv preprint arXiv:2307.
11. Liang Y, Zhang R, Zhang L. et al. DrugChat: towards enabling               09288. 2023. Avaialable at: https://doi.org/10.48550/arXiv.2307.
    ChatGPT-like capabilities on drug molecule graphs. arXiv                   09288.
    preprint arXiv:2309.03907. 2023. Available at: https://doi.org/10.     29. Devlin J, Chang M-W, Lee K. et al. Bert: pre-training of
    48550/arXiv.2309.03907.                                                    deep bidirectional transformers for language understanding.
12. Rahman S, Khan S, Porikli F. A unified approach for conventional           arXiv preprint arXiv:1810.04805. 2018. Available at: https://doi.
    zero-shot, generalized zero-shot, and few-shot learning. IEEE              org/10.48550/arXiv.1810.04805.
    Trans Image Process 2018;27:5652–67. https://doi.org/10.1109/          30. Li F, Jin Y, Liu W. et al. Fine-tuning bidirectional encoder
    TIP.2018.2861573.                                                          representations from transformers (BERT)–based models
13. Chung HW, Hou Le, Zoph B. et al. Scaling instruction-finetuned             on large-scale electronic health record notes: an empirical
    language models. arXiv preprint arXiv:2210.11416. 2022. Avial-             study. JMIR Med Inform 2019;7:e14830. https://doi.org/10.2196/
    able at: https://doi.org/10.48550/arXiv.2210.11416.                        14830.
14. Goodwin TR, Demner-Fushman D, Fung KW. et al. Overview of the          31. Wasserblat M. Sentence Transformer Fine-Tuning (SetFit): Outper-
    TAC 2019 Track on Drug-Drug Interaction Extraction from Drug Labels.       forming GPT-3 on few-shot Text-Classification While Being 1600
    TAC, Gaithersburg, MD, USA, 2019.                                          Times Smaller 2021. Available from: https://towardsdatascience.
15. Han X, Samieegohar M, Ridder BJ. et al. A general procedure                com/sentence-transformer-fine-tuning-setfit-outperforms-
    to select calibration drugs for lab-specific validation and cal-           gpt-3-on-few-shot-text-classification-while-d9a3788f0b4e.
    ibration of proarrhythmia risk prediction models: an illustra-         32. Tunstall L, Reimers N, Jo UES. et al. Efficient few-shot learning
    tive example using the CiPA model. J Pharmacol Toxicol Methods             without prompts. arXiv preprint arXiv:2209.11055. 2022. Avaial-
    2020;105:106890. https://doi.org/10.1016/j.vascn.2020.106890.              able at: https://doi.org/10.48550/arXiv.2209.11055.
16. Maarten Bosma JW. Introducing FLAN: More Generalizable Language        33. huggingface Oficial Website. Available from: https://huggingface.
    Models with Instruction Fine-Tuning. Google Research, 2021. Avail-         co/.
    able at: https://research.google/blog/introducing-flan-more-           34. Jain SM. Hugging face. In: Introduction to Transformers for NLP:
    generalizable-language-models-with-instruction-fine-tuning/.               With the Hugging Face Library and Models to Solve Problems.
17. Wei J, Bosma M, Zhao VY. et al. Finetuned language models                  Berkeley, CA: Springer, 2022. 51–67. https://doi.org/10.1007/978-
    are zero-shot learners. arXiv preprint arXiv:2109.01652. 2021.             1-4842-8844-3_4.
    Available at: https://doi.org/10.48550/arXiv.2109.01652.               35. Paszke A, Gross S, Massa F. et al. Pytorch: an imperative
18. Raffel C, Shazeer N, Roberts A. et al. Exploring the limits of             style, high-performance deep learning library. arXive preprint.
    transfer learning with a unified text-to-text transformer. J Mach          arXiv:1912.01703. Available at: https://doi.org/10.48550/arXiv.
    Learn Res 2020;21:5485–551.                                                1912.01703.
19. Hernandez E, Mahajan D, Wulff J. et al. Do we still need clinical      36. Paszke A. et al. Automatic Differentiation in Pytorch. 31st Confer-
    language models? in Conference on Health, Inference, and Learning.         ence on Neural Information Processing Systems (NIPS), Long Beach,
    PMLR, 2023.                                                                CA, USA, 2017.
20. Wang Y, Mishra S, Alipoormolabashi P. et al. Super-                    37. Shelke MS, Deshmukh PR, Shandilya VK. A review on imbal-
    naturalinstructions: generalization via declarative instructions           anced data handling using undersampling and oversampling
    on 1600+ nlp tasks. arXiv preprint arXiv:2204.07705. 2022.                 technique. Int J Recent Trends Eng Res 2017;3:444–9.
    Avaialable at: https://doi.org/10.48550/arXiv.2204.07705.              38. Dodge J, Ilharco G, Schwartz R. et al. Fine-tuning pretrained
21. Honovich O, Scialom T, Levy O. et al. Unnatural instruc-                   language models: weight initializations, data orders, and early
    tions: tuning language models with (almost) no human labor.                stopping. arXiv preprint arXiv:2002.06305. 2020. Available at:
    arXiv preprint arXiv:2212.09689. 2022. Avaialable at: https://doi.         https://doi.org/10.48550/arXiv.2002.06305.
    org/10.48550/arXiv.2212.09689.                                         39. Zhang T, Wu F, Katiyar A. et al. Revisiting few-sample BERT
22. Lester B, Al-Rfou R, Constant N. The power of scale for                    fine-tuning. arXiv preprint arXiv:2006.05987. 2020. Available at:
    parameter-efficient prompt tuning. arXiv preprint arXiv:                   https://doi.org/10.48550/arXiv.2006.05987.
    2104.08691. 2021. Avaialable at: https://doi.org/10.48550/arXiv.       40. Nurrohman A, Abdullah S, Murfi H. Parkinson’s disease subtype
    2104.08691.                                                                classification: Application of decision tree, logistic regression
23. Sanh V, Webson A, Raffel C. et al. Multitask prompted                      and logit leaf model. In: AIP Conference Proceedings. AIP Publish-
    training enables zero-shot task generalization. arXiv preprint             ing, 2020.
    arXiv:2110.08207. 2021. Available at: https://doi.org/10.48550/        41. Shabbir S, Asif MS, Alam TM. et al. Early prediction of
    arXiv.2110.08207.                                                          malignant mesothelioma: an approach towards non-invasive
24. Li Z, Wei Q, Huang LC. et al. Ensemble pretrained language                 method. Curr Bioinforma 2021;16:1257–77. https://doi.org/10.
    models to extract biomedical knowledge from literature. J                  2174/1574893616666210616121023.
    Am Med Inform Assoc 2024;00:ocae061. https://doi.org/10.1093/          42. Wołk K, Marasek K. A sentence meaning based alignment
    jamia/ocae061.                                                             method for parallel text corpora preparation. In: New Perspectives
25. Attal K, Ondov B, Demner-Fushman D. A dataset for plain lan-               in Information Systems and Technologies. Springer, 2014;1:229–37.
    guage adaptation of biomedical abstracts. Sci Data 2023;10:8.          43. Cloutier NA, Japkowicz N. Fine-tuned generative LLM oversam-
    https://doi.org/10.1038/s41597-022-01920-3.                                pling can improve performance over traditional techniques on
26. Touvron H, Lavril T, Izacard G. et al. Llama: open and efficient           multiclass imbalanced text classification. In: 2023 IEEE Interna-
    foundation language models. arXiv preprint arXiv:2302.13971.               tional Conference on Big Data (BigData). IEEE, 2023.
    2023. Avaialable at: https://doi.org/10.48550/arXiv.2302.13971.        44. Li Z, Ridder BJ, Han X. et al. Assessment of an in silico mech27. Zheng L, Chiang W-L, Sheng Y. et al. Judging LLM-as-a-judge with           anistic model for proarrhythmia risk prediction under the ci
    MT-bench and Chatbot arena. arXiv preprint arXiv:2306.05685.               pa initiative. Clin Pharmacol Ther 2019;105:466–75. https://doi.
    2023. Available at: https://doi.org/10.48550/arXiv.2306.05685.             org/10.1002/cpt.1184.

<!-- page 11 -->

Harnessing large language models’ zero-shot and few-shot learning capabilities for regulatory research         |   11

45. Vicente J, Zusterzeel R, Johannesen L. et al. Mechanistic model-   50. Lin J, Guo J, Sun S. et al. LayoutPrompter: awaken the design abil-
    informed proarrhythmic risk assessment of drugs: review of             ity of large language models. arXive preprint. arXiv:2311.06495.
    the “CiPA” initiative and design of a prospective clinical val-        Available at: https://doi.org/10.48550/arXiv.2311.06495.
    idation study. Clin Pharmacol Ther 2018;103:54–66. https://doi.    51. Amplayo RK, Webster K, Collins M. et al. Query refine-
    org/10.1002/cpt.896.                                                   ment prompts for closed-book long-form question answering.
46. Ridder BJ, Leishman DJ, Bridgland-Taylor M. et al. A sys-              arXiv preprint arXiv:2210.17525. 2022. Available at: https://doi.
    tematic strategy for estimating hERG block potency and its             org/10.48550/arXiv.2210.17525.
    implications in a new cardiac safety paradigm. Toxicol Appl        52. Bai H. Crowdsourcing-based automated essay scoring framework.
    Pharmacol 2020;394:114961. https://doi.org/10.1016/j.taap.2020.        Master’s thesis, Nanyang Technological University, Singapore.
    114961.                                                                2022. Available at: https://hdl.handle.net/10356/164525.
47. Brown T, Mann B, Ryder N. et al. Language models are few-shot      53. Vaja R, Rana M. Drugs and the liver. Anaesth Intensive Care
    learners. Adv Neural Inf Proces Syst 2020;33:1877–901.                 2020;21:517–23. https://doi.org/10.1016/j.mpaic.2020.07.001.
48. Olsson C, Elhage N, Nanda N. et al. In-context learning and        54. Sukhbaatar S, Golovneva O, Sharma V. et al. Branch-train-MiX:
    induction heads. arXiv preprint arXiv:2209.11895. 2022. Avaial-        mixing expert LLMs into a mixture-of-experts LLMarXiv preprint
    able at: https://doi.org/10.48550/arXiv.2209.11895.                    arXiv:2403.07816. 2024. Available at: https://doi.org/10.48550/
49. Min S, Lyu X, Holtzman A. et al. Rethinking the role of demon-         arXiv.2403.07816.
    strations: what makes in-context learning work? arXiv preprint     55. Lin B, Tang Z, Ye Y. et al. Moe-llava: mixture of experts for
    arXiv:2202.12837. 2022. Available at: https://doi.org/10.48550/        large vision-language modelsarXiv preprint arXiv:2401.15947.
    arXiv.2202.12837.                                                      2024. Available at: https://doi.org/10.48550/arXiv.2401.15947.
