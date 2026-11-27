<!-- source: pdf/2023-beurer-kellner-lmql.pdf; pages: 27; converter: pdftotext -layout -->

# 2023-beurer-kellner-lmql

<!-- page 1 -->

Prompting Is Programming: A Query Language for Large Language Models                                                    1

                                         Prompting Is Programming: A Query Language for
                                         Large Language Models
                                         LUCA BEURER-KELLNER, MARC FISCHER, and MARTIN VECHEV, ETH Zurich, Switzerland

arXiv:2212.06094v3 [cs.CL] 30 May 2023
                                         Large language models have demonstrated outstanding performance on a wide range of tasks such as question
                                         answering and code generation. On a high level, given an input, a language model can be used to automatically
                                         complete the sequence in a statistically-likely way. Based on this, users prompt these models with language
                                         instructions or examples, to implement a variety of downstream tasks. Advanced prompting methods can even
                                         imply interaction between the language model, a user, and external tools such as calculators. However, to obtain
                                         state-of-the-art performance or adapt language models for specific tasks, complex task- and model-specific
                                         programs have to be implemented, which may still require ad-hoc interaction.
                                            Based on this, we present the novel idea of Language Model Programming (LMP). LMP generalizes language
                                         model prompting from pure text prompts to an intuitive combination of text prompting and scripting. Addi-
                                         tionally, LMP allows constraints to be specified over the language model output. This enables easy adaption to
                                         many tasks while abstracting language model internals and providing high-level semantics.
                                            To enable LMP, we implement LMQL (short for Language Model Query Language), which leverages the
                                         constraints and control flow from an LMP prompt to generate an efficient inference procedure that minimizes
                                         the number of expensive calls to the underlying language model.
                                            We show that LMQL can capture a wide range of state-of-the-art prompting methods in an intuitive way,
                                         especially facilitating interactive flows that are challenging to implement with existing high-level APIs. Our
                                         evaluation shows that we retain or increase the accuracy on several downstream tasks, while also significantly
                                         reducing the required amount of computation or cost in the case of pay-to-use APIs (26-85% cost savings).
                                         CCS Concepts: • Software and its engineering → Context specific languages; • Computing method-
                                         ologies → Natural language processing; Machine learning.
                                         Additional Key Words and Phrases: language model programming, prompt programming

                                         1   INTRODUCTION
                                         Large Language Models (Large LMs - LLMs) [4, 9, 19, 26] have proven successful at various language-
                                         based tasks such as machine translation, text summarization, question answering, reasoning, code
                                         generation from text and many more. Due to these results, LMs have become popular beyond the
                                         machine learning community and are slowly being integrated into many applications.
                                            (Large) Language Models. Internally, language models operate on tokens, which are different
                                         from how humans perceive language. Given the tokenized version of some input, called the prompt,
                                         a large language model predicts the next token. That is, over a large vocabulary of tokens it assigns
                                         each a score or probability. A decoding procedure is then used, which by invoking the LM multiple
                                         times, computes a completion of the prompt. Commonly, the goal is to determine (or approximate)
                                         the highest probability continuation, however, as producing a particular token might lower the
                                         probability, before a subsequent token increases it, decoding sometimes requires expensive search
                                         or backtracking strategies. Nonetheless, LM-based text completion has shown to be very powerful
                                         and can be leveraged for a wide range of downstream applications.

                                         Authors’ address: Luca Beurer-Kellner, luca.beurer-kellner@inf.ethz.ch; Marc Fischer, marc.fischer@inf.ethz.ch; Martin
                                         Vechev, ETH Zurich, Switzerland, martin.vechev@inf.ethz.ch.

                                         © 2023 Copyright held by the owner/author(s).
                                         This is an extended version of our paper with the same title originally published in Proceedings of the ACM on Programming
                                         Languages, https://doi.org/10.1145/3591300.

<!-- page 2 -->

2                                                         Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

beam(n=3)                                                 1 argmax
    "A list of good dad jokes. A indicates the "          2    "A list of things not to forget when "
    "punchline \n"                                        3    "travelling:\n"
    "Q: How does a penguin build its house? \n"           4    things = []
    "A: Igloos it together. END \n"                       5    for i in range(2):
    "Q: Which knight invented King Arthur's Round"        6      "- [THING]\n"
    "Table? \n"                                           7      things.append(THING)
    "A: Sir Cumference. END \n"                           8    "The most important of these is [ITEM]."
    "Q: [JOKE] \n"                                        9 from "EleutherAI/gpt-j-6B"
    "A: [PUNCHLINE] \n"                                   10 where
from "gpt2-medium"                                        11    THING in ["passport",
where                                                     12               "phone",
    STOPS_AT(JOKE, "?") and STOPS_AT(PUNCHLINE, "END")    13               "keys", ...] // a longer list
    and len(words(JOKE)) < 20                             14    and len(words(THING)) <= 2
    and len(characters(PUNCHLINE)) > 10

          (a) LMQL query to generate a joke.                   (b) LMQL query utilizing a python list.

Fig. 1. Two LMQL programs that demonstrate core features like scripted prompting, eager output constraining
and validation, and prompting with control flow.

   Key Challenges in Using Language Models. While the newer generation of language models can
be prompted with examples or instructions in a conceptually simple manner, making the best use
of these models and keeping up as new models are released requires a deep understanding of their
internals, as well as the use of vendor-specific libraries and implementations. For example, as LMs
operate on tokens, it can be hard to constrain the decoding procedure to a set of legal words or
phrases. Further, many prompting techniques can require back-and-forth interaction between the
LM and the user (e.g. chatbots like ChatGPT [16]) or very task-specific interfaces (e.g. to perform
arithmetic calculations with external control logic). To implement these prompts, a lot of manual
work and interaction with a model’s decoding procedure is required, which restricts the generality
of the resulting implementations. Lastly, as an LM only produces one (sub-word) token at a time,
completing a sequence may require many calls. Also, decoding becomes increasingly expensive
as the prefix, the prompt, and the so-far generated response grow. Because of these factors, and
as language models are typically very large neural networks, practical inference demands high
computational costs and significant latency. In the case of pay-to-use APIs, such as OpenAI’s GPT
models, this results in high usage costs per query answered.
   This work: Language Model Programming via LMQL. In this work, we propose the idea of language model programming, extending on natural language prompting by additionally allowing
lightweight scripting and constraining of outputs. This facilitates a front-end/back-end separation
for LM prompting, i.e. allows a user to specify complex interactions, control flow, and constraints
without requiring knowledge of an LM’s internals such as tokenization, implementation, and
architecture. Further, the constructed programs remain agnostic concerning the underlying LM,
greatly improving portability. Overall, Language Model Programming (LMP) retains the simple
natural-language-driven interface to LMs but additionally enables precise constraining, scripting,
and efficient decoding, which, as of now, is not possible with existing high-level APIs.
   To enable LMP, we present a novel language and runtime called the Language Model Query
Language (LMQL). LMQL is a high-level language with declarative SQL-like elements and an
imperative syntax for scripting. The underlying runtime is compatible with existing LMs and can
be supported easily, requiring only a simple change in the decoder logic. LMQL can be used to
express a wide variety of existing prompting methods [8, 21, 23, 24, 29, 33] using simple, concise,

<!-- page 3 -->

Prompting Is Programming: A Query Language for Large Language Models                                           3

and vendor-agnostic code. Further, purpose-designed evaluation semantics with support for partial
evaluation and lookahead, enable us to optimize query execution end-to-end: LMQL leverages user
constraints and scripted prompts to prune the search space of an LM by masking, resulting in an up
to 80% reduction of inference cost. We showcase two examples of simple LMQL programs in Fig. 1.

    Main Contributions. Our core contributions are:
      • We introduce the novel paradigm of language model programming, formulating and address-
        ing several challenges that arise with recent LM prompting techniques (§2).
      • LMQL, an efficient, high-level query language for LMs with support for scripted prompting
        and output constraining. (§3 and §4).
      • A formal model of eager, partial evaluation semantics based on so-called final and follow
        abstractions. Using these, we can automatically generate model-specific token masks for LM
        decoding, given just a set of high-level constraints (§5).
      • A comprehensive evaluation of LMQL that shows how to express a wide range of common and
        advanced prompting techniques as simple and concise LMQL programs, which also execute
        more efficiently, as LMQL reduces inference cost and latency by 26-80% while retaining or
        slightly improving on task accuracy. (§6).

2     OVERVIEW: LANGUAGE MODEL PROGRAMMING
In this section we first review how modern language models (LMs) are utilized and the challenges
that arise from this. Then, based on examples, we show how Language Model Programming (LMP)
can overcome or simplify these challenges and outline the rest of the paper. While our goal with
LMP is to improve the usage of state-of-the-art large language models (LLMs), e.g. GPT [19] variants,
the size of the model does not change how LMP is employed, we thus utilize the acronym LM
rather than the more common LLM in the remainder of this text.

2.1    Background: (Large) Language Models
Current language models [4, 19, 26] operate on a vocabu- "She sells seashells by the seashore."
lary Vof (sub-word) tokens. Fig. 2 shows this for a simple ["She", " sells", " seas", "hell", "s",
example, where we see that common words have their " by", " the", " se", "ash", "ore", "."]
own token (even with a space in front), while more rare
                                                                     Fig. 2. Tokenization of a sentence.
words are split into multiple tokens. Similar to formal
languages we let V ∗ denote all possible sequences of tokens over V. Given an input sequence
of words 𝒘 1, . . . 𝒘𝑡 , a tokenizer then first maps the sequence of words to a sequence of tokens
𝒕 1, . . . , 𝒕𝑘 , and then a language model 𝒇 : V 𝑘 → R | V | predicts a score 𝒛 = 𝒇 (𝒕 1, . . . , 𝒕𝑘 ) for every
possible next token. We treat the implementation of 𝒇 as a black box (it does not need to be a neural
network), yet in practice most such models are variants of the Transformer architecture [26]. Via
the softmax function, the resulting scores 𝒛 can then be turned into a probability distribution over
the vocabulary V:
                                                        exp(𝑧𝑖 )
                                        softmax(𝒛)𝑖 := Í             .
                                                         𝑗 exp(𝑧 𝑗 )

    Decoding. Based on this, the language model 𝒇 is applied multiple times to produce a sequence
𝒕 1, . . . , 𝒕𝐾 for 𝐾 > 𝑘. When we want to pick the (𝑖 + 1)-th token, softmax(𝒇 (𝒕 1, . . . , 𝒕𝑖 )) gives a
probability distribution over this next token. Several ways of picking from this distribution have
been discussed in the literature. Below we review a selection of the most popular ones. Each method
is iterated until a special end-of-sequence-token eos is predicted or another stopping criterion is

<!-- page 4 -->

4                                                      Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

met. This can be seen as sampling from a distribution over V ∗ , and thus, some of these methods
can return multiple possible decodings:
    • Greedy decoding (or Argmax decoding) picks the token with the highest probability at
      each turn and feeds it back into the model to predict the next one (this corresponds to a
      depth-first search of all possible decodings). Importantly, this decoding does not necessarily
      (and in practice very rarely) correspond to the decoding with the highest overall probability
      (obtained by multiplying all individual probabilities of selected tokens). As this determines
      just the most probable decoding. Overall, only one decoding is returned.
    • Sampling, treats the output softmax distribution as a categorical distribution from which a
      next token can be sampled. With sampling, it is common to decode multiple, e.g., 𝑛, outputs.
    • Full decoding enumerates all possible sequences to the end and picks the one with the
      highest probability. This corresponds to a breadth-first search of all possible decodings.
      However, such enumeration (even with optimizations) is prohibitively expensive.
    • Beam search picks the middle ground between greedy and full decoding. It maintains a set
      of 𝑛 beams at all times, each corresponding to a predicted sequence. For each sequence, it
      predicts a possible next token and again picks the top 𝑛 from the resulting 𝑛|V | sequences.
      In the end, the top sequence from the 𝑛 resulting beams is picked.
For beam search and sampling, an additional parameter, the temperature 𝜏 ∈ R>0 , can be used to
control the diversity of the output, by using softmax(𝒛/𝜏) rather than softmax(𝒛). A higher 𝜏 leads
to more diverse outputs, while a lower 𝜏 leads to more likely outputs.
   Masked Decoding. A particular case of decoding is if we can already rule out certain tokens at
certain positions. This means we can simply ignore these tokens and perform decoding over the
remaining set. In such a case, we assume that we are given a mask 𝒎 ∈ {0, 1} | V | , where a 1 denotes
a viable token and a 0 denotes a discarded one. We can apply the decoding methods discussed above
on 𝒎 ⊙ softmax(𝒛), where ⊙ denotes element-wise multiplication.
                                                        Í             (Note that, to obtain correct
probabilities again this vector needs to be scaled by 1/ 𝑖 (𝒎 × softmax(𝒛))𝑖 .) An extreme case of
this occurs when asking the model yes/no questions or classification tasks (e.g., to "positive" or
"negative"). There we only allow the model to respond with the respective word and thereby the
corresponding tokens. Another case where this is applied, is when decoding a formal language
such as in code completion or synthesis, where only a subset of possible tokens can form a legal
program according to a grammar.
   Few-Shot Prompting. Few-shot prompting [4] refers to Translate English to French:
the idea that language models do not need to be specifically sea otter => loutre de mer
trained for a downstream task (e.g. classification, question peppermint => menthe poivrée
                                                               plush giraffe => girafe peluche
answering, etc.). Rather, it is sufficient to train them on
                                                               cheese =>
broad text-sequence prediction datasets (e.g., the pile [12])
and to provide context in the form of examples when in- Fig. 3. Example of few-shot prompting;
voking them. We show an example of this in Fig. 3, where originally presented in Brown et al. [4].
our goal is to translate "cheese" from English to French. To this end we provide several examples of
successful translation pairs and then ask the LM to complete the pair for "cheese" in the same syntax,
where we expect the model to predict the tokens forming fromage followed by the end-of-sequence
token. In this way, translation and other tasks can be reframed as simple sequence completion
tasks, which makes LMs powerful multi-task reasoners.
   Multi-Part Prompting. Due to their powerful reasoning capabilities, LMs are no longer just
used for simple prompt completion, but also as compositional reasoning engines integrated into
larger programs. Recent work explores a range of LM programming schemes, including Iterated

<!-- page 5 -->

Prompting Is Programming: A Query Language for Large Language Models                                                     5

(a) Manual Prompt                                                     (b) GPT-2 completions after Prompt 1 :
What is the circumference of the earth?
                                                                      • a physicist
I believe the best person to answer this question is              .
                                                                      • an astronomer
Indeed,                 addressed this question:                      • a geologist
                                                                      • Neal deGrasse Tyson
Prompt 1                  LM completion                Prompt 2       • William O’Malley, who has a PhD in Geodesy and
                                                                        is a professor at Colorado State University.
(c) LMQL query                                                        • the person having the knowledge and answer will
What is the circumference of the earth? I believe                       probably have to refer to the relevant geophysics
the best person to answer this question is [EXPERT]                     book and equations derived from that theory.
Indeed, {EXPERT} addressed this question: [ANSWER]                    • a physicist, like Thomas Kugler at UC Irvine or one
                                                                        of the other physicists working with NASA . . .
(d) LMQL constraint                                                   • a man named David
len(words(EXPERT)) <= 3 and stop_at(EXPERT, ".")
                                                                      • actually Mother Earth herself?

Fig. 4. Example of a meta prompt for the circumference of the earth and its scripted prompting counterpart.

Decompositions [20], meta prompting [21], and tool use [22, 33]. Other projects, like langchain
[6] are more focused on the composition of multiple prompts that are used in sequence. Similarly,
LM cascades [11] frame compositional LM use in a probabilistic programming context.

2.2    Key Challenges
In this section we identify three key challenges in LM utilization, before outlining in §2.3 how
Language Model Programming and LMQL can be used to overcome them.
   Interaction. LM interaction during the decoding process still remains a challenge. Consider for
example the approach from Reynolds and McDonell [21], which discusses the idea of meta prompts,
where in order to obtain the answer to a particular question, a language model is first asked to
expand the prompt, which is then fed again to the same model in order to obtain an answer. We
show an example of this in Fig. 4 (a). There, the goal is to find an answer to the question "What is
the circumference of the earth?". In meta prompting, we first ask the language model for the name
of an expert regarding this question, and then ask how this expert would answer the question.
With current LM interfaces, one would input the first part of the prompt, manually invoke the LM
to complete the sequence with the expert name, then extract the expert name from the LM output,
enter it manually into the rest of the template, and again feed it to the LM to obtain the actual
answer. This current approach requires a large amount of manual interaction via an API, or even
a human in the loop (HITL). Once a value is fixed, e.g., the expert name, the decoding algorithm
will assume it to be a fixed part of the prompt and will not optimize it jointly with the rest of the
answer. In the HITL setting this enables the user to manually try multiple expert names and pick
their favorite respective query completions. However, it precludes automated joint optimization of
all template parameters to maximize the overall likelihood, which may yield better results.
   Constraints & Token Representation. Another issue of the example query in Fig. 4 arises when we
consider the completions as shown in Fig. 4 (b). Sometimes, LMs will digress during generation
and produce long ongoing sequences of text. While some answers work well for substitution in
the next part of the prompt, others produce awkward and clumsy sentences at least and wrong
sentences at worst. This is particularly problematic, if the result of an LM should be processed
by another computer system, which may only be able to handle a very specific output format.
In practice this means that users actually have constraints regarding the generated text, which
sometimes are violated, as the LM does not adhere to them naturally. Ideally, these constraints

<!-- page 6 -->

6                                                      Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

should be expressible in terms of human understandable concepts and logic, since users will reason
in terms of words, sentences and entities, not on a token level like the LM. However, practical
methods of constraining LMs in this way [18, 24] still involve a lot of manual implementation effort
and model-level understanding of the decoding procedures, tokenization and vocabulary of the LM.
   Efficiency and Cost. Lastly, efficiency and performance remain big challenges. While a lot of work
went into making the inference step in modern LMs more efficient, they still require expensive,
high-end GPUs to be run with reasonable performance. Because of this, many practical users resort
to hosted models running in the cloud, some of which are even guarded behind paid APIs. For this
reason, LM querying can become very expensive, both in a computational and a financial sense.
When relying on Language Model Programming and constraints however, new opportunities for
optimization arise, as predefined behavior and a limitation of the search space can be exploited to
reduce the number of times an LM has to be invoked. In this setting, the cost of validation, parsing
and mask generation is negligible compared to the vast cost of even just a single LM call.

2.3   Language Model Programming in LMQL
Now we consider Language Model Programming instantiated via our implementation LMQL, and
how it can help overcome these challenges. Shown in Fig. 4 (c), we write the same query as before in
LMQL syntax (formally defined in §3). Here, when we encounter the construction [VAR], everything
before the variable is fed to the LM and the answer found via decoding is then assigned to the
variable VAR, while a variable name in braces just recalls previously defined variables. This greatly
simplifies the prompt and removes the need for manual interaction. Additionally, it enables the use
of decoding procedures that consider both the expert name and answer jointly (as discussed in §4).
   Further, to address the issue of long on-running sentences, LMQL allows constraints on the
variable parts of the LM interaction on an intuitive level, e.g. words and phrases. Fig. 4 (d) shows
the intuitive LMQL syntax for this, also discussed formally later on. Here, the constraints enforce
that the decoded tokens for EXPERT are at most three words and that decoding stops if the sequence
ends in a ".". While it is possible to specify a maximum length with current query APIs, they
usually work directly on the (model-specific) token level and thus cannot be mapped 1-to-1 to
longer sequences. In contrast, LMQL supports declarative high-level constraints that are eagerly
enforced during decoding, using token level inference masks and partial evaluation semantics (§5).
   Overall, Language Model Programming generalizes and automates many multi-part prompting
approaches as discussed in §2.1. It improves over the manual interaction setting outlined in §2.2
in multiple ways: In contrast to a user having to manually try multiple values for EXPERT and then
selecting the best one, LMQL allows users to constrain the set of considered experts or impose other
restrictions ahead-of-time, fully automating this selection process. Once developed and tested, an
LMQL query (and constraints) can then be applied to many different inputs in an unsupervised
way, not requiring any HITL. LMQL constraints enforce that the output fits the prompt template
and avoid failure cases such as running-on (e.g. Fig. 4). However, more generally, constraints can
also force a model to generate text, that unconstrained it would have never explored. When used
correctly, this can even lead to an improvement of the observed downstream task accuracy. Lastly,
LMQL can also be notably more efficient than manual interaction, as often, constraints and scripting
can be applied eagerly during decoding, not requiring multiple LM calls.

<!-- page 7 -->

Prompting Is Programming: A Query Language for Large Language Models                                                  7

                          ⟨ decoder ⟩ ::= argmax | beam(n= ⟨ int ⟩ ) | sample(n= ⟨ int ⟩ )
    LMQL Program
                          ⟨ query ⟩ ::=   ⟨ python_statement ⟩ +
⟨ decoder ⟩ ⟨ query ⟩     ⟨ cond ⟩ ::=  ⟨ cond ⟩ and ⟨ cond ⟩ | ⟨ cond ⟩ or ⟨ cond ⟩ | not ⟨ cond ⟩ | ⟨ cond_term ⟩
from ⟨ model ⟩                       |  ⟨ cond_term ⟩ ⟨ cond_op ⟩ ⟨ cond_term ⟩
[where ⟨ cond ⟩ ]         ⟨ cond term ⟩ ::= ⟨ python_expression ⟩
                                _
[distribute ⟨ dist ⟩ ]    ⟨ cond_op ⟩ ::= < | > | = | in
                          ⟨ dist ⟩ ::= ⟨ var ⟩ over ⟨ python_expression ⟩

       Fig. 5. Syntax of LMQL. Brackets denote optional elements. Syntax is generally python based.

3   THE LMQL LANGUAGE
Here we provide a high-level explanation of the syn- A list of things not to forget when travelling:
tax of LMQL, before discussing the runtime and lan- -- sun         screen
                                                               beach towel
guage semantics next. For concrete examples, con- The most important of these is sun screen.
sider the LMQL programs given in Fig. 1.                                (a) With argmax decoding.
   The grammar of LMQL is shown in Fig. 5. An
LMQL program has 5 parts: the decoder, the actual
query, the from clause specifying the queried model, -A keys   list of things not to forget when travelling:

the where clause specifying constraints, and lastly          - passport
                                                             The most important of these is sun screen.
a distribution instruction. The decoder and model
are both specified by strings, while query and con- A list of things not to forget when travelling:
straints are given in python syntax. We now explain -- watch   hat
these components in detail:                                  The most important of these is keys.

   The ⟨query⟩ block models the interaction with the                 (b) With sample(n=2) decoding.
model. Informally it can be thought of as the body
of a python function subject to some restrictions Fig. 6. The interaction trace for the query from
and additions: i) We do not allow the declaration Fig. 1b for different decoding methods.
of inner functions (however, imports can be made),
and ii) Each top-level string is treated as a direct query to an LM. These query strings allow for
two specially escaped subfields, similar to python f-strings1 : 1) "{varname}" recalls the value of a
variable from the current scope. And 2.), "[varname]" represents a phrase that will be generated by
the LM, also called hole. When the language model generates values for these holes, they will be
subject to the constraints defined in the where clause of the query. Under these constraints, the
decoding procedure specified by ⟨decoder⟩ (disussed next) will be used. Once decoding finishes, a
corresponding variable will be created in the scope of the query program and assigned this value.
If a variable with the same name already exists, it will be overwritten.
   ⟨decoder⟩ denotes the decoding procedure employed by the LMQL runtime when solving the
query. The presented version of LMQL enables argmax, sample and beam. argmax and sample work as
discussed in §2.1. beam however, denotes a novel procedure called scripted beam search which
performs beam search jointly over all holes and control flow. We discuss this further in §4. Once
completed, the result of a query program is comprised of a number of things: It contains the
interaction trace, that is, the whole text transcript of the LMQL query with the answers of the LM in
the holes substituted. Further, the set of all hole variables is accessible, allowing clients to directly
access specific parts of the LM response. In case of sample and beam, the parameter 𝑛 specifies the
number of samples or beams respectively. In this case, 𝑛 interaction traces with the respective
1 https://peps.python.org/pep-0498

<!-- page 8 -->

8                                                                      Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

variables will be returned. In practice, we allow further parameters to the decoder to be specified,
e.g. the temperature 𝜏, but omit them here in favor of readability.
   To illustrate queries and decoding, consider Fig. 1a which utilizes a query purely made from
strings, and Fig. 1b which utilizes a combination of strings and control flow. An corresponding
interaction trace is shown in Fig. 6. Note how in the program on the right, THING is reassigned on
each iteration of the loop, which is in line with the semantics of python.
   from ⟨model⟩ denotes which LM to use. In the presented implementation, ⟨model⟩ denotes a
string identifying a text generation model from the popular Hugging Face Model repository [15]
or a model available via the OpenAI API [4], like the GPT [4] family. However, this can also be
extended to other local models or API backends.
   where ⟨condition⟩ places constraints on the [varname] hole variables, thereby constraining the
language model in what it can generate. Constraints can be an arbitary conjunction or disjunction
of ⟨cond_expr⟩ which allow comparison (<, >, =) and membership (in) checks between standard
python expressions. Note that, as hole variables are added to the scope of the query program, they
can also be referenced there. We allow any deterministic pure python function along with constants.
We distinguish, for reasons discussed in §5 , built-in functions (discussed next) and user-defined
functions, which also includes standard python built-ins. If we invoke the LM multiple times for
the same variable, i.e., THING in Fig. 1b, the constraints apply to all intermediate values.
   Lastly, distribute ⟨var⟩ in ⟨python_expression⟩ is an optional instruction that can be added to
augment the returned result. Here, ⟨var⟩ must refer to the last variable in the query and the python
expression to a set (or other iterable). We will refer to this set as the support of the distribution.

   For queries with distribution clause, the inter- A list of things not to forget when travelling:
                                                         - sun screen
action trace will only be evaluated up to prior to - beach towel                    
the last hole according to the specified decoding The most important of these is sun screen 65% .
                                                                                      beach towel 35%
method. In addition to the holes decoded so far
and the interaction trace, the last variable is not de- Fig. 7. Continuation of the example from
coded, but rather the probability distribution over Fig. 1b and Fig. 6a when appending
support. Thus, for every value in the support the distribute ITEM over things to the query.
likelihood of this output is evaluated. Fig. 7 shows this for the example from Fig. 1b. In this case,
the interaction trace up to the brace is produced, as well as the distribution over the possible values
after. This is particularly useful to encode classification tasks such as sentiment analysis, where the
downstream user is interested in the probability distribution over e.g. {POSITIVE, NEGATIVE}.

3.1    Built-in Functions
In the where clause, we support a set     [𝑤1 , . . . 𝑤𝑘 ] ← words( ⟨ var ⟩ )     //splits ⟨ var ⟩ into words 𝑤1 , . . . 𝑤𝑘
of built-in functions in addition to 𝑏[𝑠←   1 , . . . 𝑠𝑘 ] ← sentences( ⟨ var ⟩ )
                                                         _
                                                  stop at( ⟨ var ⟩ , t)
                                                                                  //splits ⟨ var ⟩ into sentences 𝑠 1 , . . . 𝑠𝑘
                                                                                  //indicates if ⟨ var ⟩ ends in token or string 𝑡
standard python code. For instance,                            Fig. 8. Built-in functions of LMQL.
we implement the functions words,
sentences that, given a string or token representation, convert it to the desired representation.
To enable users to explicitly define stopping criteria, we also provide stops_at, which can be used
to provide constraints within the where clause. stops\_at( ⟨var⟩ , ⟨str⟩ ) expresses that when the
variable ⟨var⟩ is decoded it should stop decoding of the variable when the specified phrase is
encountered. For similar purposes we provide len (not shown), which overloads its default python
counterpart with the comparable functionality – it returns the length of a string (or iterable). For
these designated, built-in functions, we implement additional semantics, required for the efficient
output validation and the generation of decoding masks, as discussed in §5. We provide further
implementation details in App. A.

<!-- page 9 -->

Prompting Is Programming: A Query Language for Large Language Models                                                  9

4   THE LMQL RUNTIME: QUERY EXECUTION & DECODING
We now discuss how the LMQL run-                Algorithm 1: Evaluation of a top-level string 𝑠
time executes a query. To this end we            Input: string 𝑠, trace 𝑢, scope 𝜎, language model 𝒇
consider the execution of the ⟨query⟩ 1 if 𝑠 contains [⟨<varname>⟩] then
as a python program. In this execu- 2                𝑠 pre, varname, 𝑠 post ← unpack(𝑠)
tion we assume that, i) functions are                             // e.g. "a [b] c" → "a ", "b", " c"
pure and do not cause side effects, ii) 3           𝑢 ← 𝑢𝑠 pre                         // append to trace
functions are deterministic. Ignoring 4              𝑣 ← 𝑑𝑒𝑐𝑜𝑑𝑒 (𝒇,u)          // use the LM for the hole
the constraints in where for now, the 5              𝜎 [varname] ← 𝑣                     // updated scope
⟨query⟩ is executed line-by-line like a 6           𝑢 ← 𝑢𝑣                             // append to trace
regular python function with one dif- 7 else if 𝑠 contains {⟨varname⟩} then
ference: At the beginning of the exe- 8              varname ← unpack(𝑠)             // e.g. "{b}" → "b"

cution, the interaction trace 𝑢 ← 𝜖            9     𝑣  ←    𝜎 [varname]    //  retrieve value from scope

is initialized to the empty string 𝜖.         10     𝑠  ←   subs(𝑠, varname,   𝑣)  // replace placeholder

Whenever a top-level string 𝑠 is en-                   with     value

countered in the program execution, 11              𝑢 ← 𝑢𝑠                             // append to trace
                                              12 else
the procedure in Alg. 1 is evoked. If a
                                              13    𝑢 ← 𝑢𝑠                             // append to trace
hole [ ⟨varname⟩ ] is encountered, the
                                              14 end
string 𝑠 is split into the text preceeding
the hole 𝑠 pre , the variable name and the text after the hole 𝑠 post . 𝑠 pre is directly appended to 𝑢 2 ,
which is then used to 𝑑𝑒𝑐𝑜𝑑𝑒 a sequence 𝑣 to fill the hole from the LM 𝒇 . This string is then assigned
to ⟨varname⟩ in the scope 𝜎 of the python program. If {⟨varname⟩} is encountered, the value of
⟨varname⟩ is retrieved from scope 𝜎 and the placeholder is replaced with the value. In all cases the
string 𝑠 (with the decoded or substituted text replaced) is added to 𝑢. Note that, for simplicity in
Alg. 1 we assume that there is at most one hole or placeholder in a string 𝑠. In practice we allow
multiple. Formally this can be thought of as splitting 𝑠 into a list of strings and then applying Alg. 1
to each resulting string. We illustrate this execution model in Fig. 9 where we list the evaluation
steps of the first 7 lines of Fig. 1b. The first two lines are directly appended to the interaction trace
𝑢, while the next two lines (emitted inside the for loop) contain holes, which invokes the 𝑑𝑒𝑐𝑜𝑑𝑒
function, discussed next.
  Decoding Algorithm. When 𝑑𝑒𝑐𝑜𝑑𝑒 is invoked, the decoding procedure declared at the top of the
LMQL program is utilized to generate a value for the placeholder. Decoding is usually stopped i)
when an end-of-sequence token is produced, or ii) when no more tokens can be produced due to
the given constraints (discussed in §5). For decoding algorithms that just output a single possible
sequence, such as argmax or sample(n=1) the straightforward combination of Alg. 1 and standard
decoding function denotes the full end-to-end decoding procedure. However, a particular case
occurs if multiple results are produced, e.g., sample(n= ⟨int⟩ ) produces 𝑛 possible interaction traces 𝑢.
  In this case, we track 𝑛 parallel execution of the query program, where 𝑑𝑒𝑐𝑜𝑑𝑒 acts nondeterministically. In practice, we execute all calls in lockstep, such that we can batch calls to
the underlying model 𝒇 and therefore improve efficiency. In Alg. 1 we assume that 𝑑𝑒𝑐𝑜𝑑𝑒 returns
an already de-tokenized string 𝑣, not a sequence of tokens.
  Scripted Beam Search. With the decoder beam(n= ⟨int⟩ ), the query is executed similarly: When
the first hole in the interaction is encountered, 𝑛 beams (with their estimated probabilities)
are created and retained. Each beam then corresponds to an interaction trace 𝑢, for which the
query function is executed independently. Note that each 𝑢 might cause different control flow.
2 As is common we use multiplication to denote string concatenation and write 𝑢𝑣 to denote the concatenation of 𝑢 and 𝑣.

<!-- page 10 -->

10                                                                   Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

         line                             update                                      state after update
                                                                𝑢 =𝜖
     1
                                                                𝑔 = {}

                    𝑠 ← "A list of things not to forget when"   𝑢 ="A list of things not to forget when"
     2
                    𝑢 ← 𝑢𝑠                                      𝑔 = {}

                    𝑠 ← "travelling: \n"                        𝑢 ="A list of things not to forget when travelling \n"
     3
                    𝑢 ← 𝑢𝑠                                      𝑔 = {}

                    𝑠 ← "- [THING]\n"
                    𝑠 pre , varname, 𝑠 post ← "- ", THING, \n   𝑢 ="A list of things not to forget when travelling \n
                    𝑢 ← 𝑢𝑠 pre                                     - sun screen\n"
     4, 𝑖 = 0
                    𝑣 ← "sun screen" = decode(𝒇 , 𝑢 )           𝑔 = {𝑖 = 0, THING = "sun screen",
                    𝑢 ← 𝑢𝑣𝑠 post                                    things = [ "sun screen" ] }
                    𝑔[ varname ] ← 𝑣

                    𝑠 ← "- [THING]\n"
                                                                𝑢 ="A list of things not to forget when travelling \n
                    𝑠 pre , varname, 𝑠 post ← "- ", THING, \n
                                                                    - sun screen\n
                    𝑢 ← 𝑢𝑠 pre
     4, 𝑖 = 1                                                       - beach towel\n"
                    𝑣 ← "beach towel" = decode(𝒇 , 𝑢 )
                                                                𝑔 = {𝑖 = 1, THING = "beach towel",
                    𝑢 ← 𝑢𝑣𝑠 post
                                                                    things = [ "sun screen", "beach towel" ] }
                    𝑔[ varname ] ← 𝑣

                Fig. 9. Example execution of the first 7 lines in Fig. 1b. Text generated by the LM 𝒇 in blue.

   Further, since we only consider the top 𝑛 beams at each                       Algorithm 2: Decoding
step, we also only continue query execution for the top 𝑛                         Input: trace 𝑢, scope 𝜎, LM 𝑓
beams. Interaction traces that are discarded along the way,                       Output: decoded sequence 𝑣
are pruned and not extended further. On termination, the                        1 𝑣 ←𝜖

overall query result corresponds to final top 𝑛 interaction                     2 while True do

traces.                                                                         3    𝒎 ← compute_mask(𝑢, 𝜎, 𝑣)
                                                                                        Ó
                                                                                4    if 𝑖 (𝑚𝑖 = 0) then break
   Language Model Integration. As shown in our decoding                         5    𝒛 ← 1/𝑍 · 𝒎 ⊙ softmax(𝒇 (𝑢𝑣))
algorithm, we do not impose any restrictions on language                        6    𝑡 ← pick(𝑧)
model 𝒇 , apart from being able to access the resulting dis-                    7    if 𝑡 = eos then break
tribution over vocabulary tokens. As, fundamentally, this is                    8    𝑣 ← 𝑣𝑡
the core interface of most language models, we can easily                       9 end

integrate them without further changes. In fact, we implement Alg. 2 based on the generate() function from the HuggingFace transformers [30] package.
Because of this, LMQL already supports the large number of LMs available in the HuggingFace
Model repository [15].

   Performance Considerations. For large 𝑛 the execution of query code for multiple samples or
beams can potentially be expensive, especially if compute-intensive functions are invoked on top of
the LM output. However, as we assume functions to be pure and deterministic, results can be cached
based on the function arguments, therefore greatly decreasing the total number of required function
invocations. We also note that LMQL can evaluate constraints, control flow and compute token
masks in parallel with the LM predicting its next token distribution. Only then, token masks need to
be applied to continue text generation. This means that the LMQL runtime can run in lock-step with
the LM, without incurring additional latency. One exception from this is if query execution itself
entails blocking and interactive behavior such as web requests. In these cases, however, the latency
is inherent due to the dependency on external systems, not a property of LMQL. In case the LM

<!-- page 11 -->

Prompting Is Programming: A Query Language for Large Language Models                                 11

runs remotely on a different machine, LMQL additionally employs speculative LM prediction with
asynchronous token masking, which helps to lower latency induced by network communication.
   Decoding Internals. Alg. 2 shows the internals of a decoding procedure (decode in Alg. 1) for a
single sample or beam. Here, the goal is to build up the string 𝑣, initialized to the empty string
𝜖 in line 2, by appending tokens 𝑡 to it. For each new token we compute a mask 𝒎 over the
vocabulary, which only allows tokens that result in legal sequences,Ó      e.g., those that satisfy our
where constraints. If we can not produce any further tokens (i.e.,    𝑖 𝑚𝑖 = 0) we stop the decoding
procedure. Otherwise, we re-normalize 𝒎 ⊙     Í𝒛 into a probability distribution, i.e. a vector where
entries add up to 1, by dividing it by 𝑍 = 𝑖 (𝒎 ⊙ 𝒛)𝑖 . The function pick depends on the exact
decoding algorithm (e.g. argmax, sample, beam) and is used to pick a token 𝑡 from the distribution. If
we obtain an end-of-sequence eos token we stop. If we return early because no legal tokens are
available, we are unable to find a response to the query that fulfils the constraints. If we return
at eos, we found a legal decoding. Next, we discuss how to compute the mask 𝒎, such that the
specified constraints can be enforced during decoding.

5   VALIDATION AND CONSTRAINT DECODING
In this section we show how our decoding procedure can be extended to handle validation and
constrained decoding. In particular, we discuss how the constraints from the where clause can
be used to automatically and efficiently find decoding masks for each step of decoding. Our
main contribution to this end is a purpose-designed, eager execution model that supports partial
evaluation and lookahead. To motivate this, we first discuss a naive solution and then introduce the
idea of final semantics and FollowMaps, the two abstractions at the core of our evaluation model.
   Naive Approach. We first consider a naive         Algorithm 3: Naive Decoding with Constraints
approach to constrained decoding, outlined in
                                                      Input: trace 𝑢, scope 𝜎, language model 𝑓
Alg. 3. Here, similar to Alg. 2, we start with an     Output: decoded sequence 𝑣
empty string 𝑣 and append tokens. However, 1 Function decode_step(𝑓 , 𝑢, 𝑣)
we don’t assume a function compute_mask 2                 𝒛 ← softmax(𝒇 (𝑢𝑣))
and thus apply a backtracking-based approach, 3           𝒎 ← 1| V |
where we generate sequences up to the eos 4               do
token and then check if 𝑢𝑣 satisfies our con- 5               𝑡 ← pick( 1/𝑍 · 𝒎 ⊙ 𝒛)
straints. Checking the constraints, denoted as 6              if 𝑡 ≠ eos then decode_step(𝑢, 𝑣, 𝑣𝑡)
𝑐ℎ𝑒𝑐𝑘, is easy as it just amounts to the evalua- 7            else if 𝑡 = eos ∧ check(𝑢, 𝑣𝑡) then
tion of an expression.                                          return 𝑣
   Note that here we assume that 𝑢𝑣 is sufficient 8           else 𝒎[𝑡] ← 0
                                                                  Ô
to check the constraints, at least up to the hole 9       while 𝑖 𝑚𝑖 = 1
corresponding to 𝑣. If this is not possible, we 10 decode_step(𝑓 , 𝑢, 𝜖)
would need to perform the generation sequence
for the sequence of all holes, advancing to the next one, once eos is produced, but potentially
backtracking over all, if validation fails at some point later on.
   This strategy leads to multiple problems: First, navigating the search space of sequences using
backtracking is computationally expensive, especially when considering that the search space of
LMs (even when trained well), is still a combinatorial explosion due to the many likely continuations
of any given sequence. Second, querying the LM can be very expensive. State-of-the-art models
often require high-end GPUs or are only available as API-gated, paid services. Thus, every token
that is generated and later dismissed incurs a significant computational or financial cost.
   With this in mind, we implement eager, partial evaluation semantics that model not only whether
or not an expression holds, but also whether the expression can be guaranteed to never hold for

<!-- page 12 -->

12                                                                   Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

                     Table 1. Evaluation rules for Final semantics for the core operators of LMQL.
                    expression        Final [ · ; 𝜎 ]                    expression        Final [· ; 𝜎 ]
                      ⟨ const ⟩       fin                                                          if J𝑣𝑎𝑟 K𝜎 .endswith (𝑠 )
                                                                                            fin
                                                                                           
                                                                                           
      python variable ⟨ pyvar ⟩       var
                                                                                           
                                                                    stop_at(var, 𝑠 )                ∧ Final [𝑣𝑎𝑟 ] = inc
          previous hole ⟨ var ⟩       fin                                                  
                                                                                            var else
            current var ⟨ var ⟩       inc
                                                                                           
                                                                                            fin if 𝑥 in 𝑠 ∧ Final [𝑥 ] = fin
                                                                                           
            future hole ⟨ var ⟩       inc
                                                                                           
                                                                               𝑥 in 𝑠      
                                                                                                    ∧ Final [𝑠 ] = inc
                                                                      for strings 𝑥, 𝑠     
                                                                                            var else
                       words(𝑣 )      Final [𝑣 ]                                           
                 sentences(𝑣 )        Final [𝑣 ]                                           
                                                                                            fin if 𝑖 ∈ 𝑙 • 𝑖 .startswith(e)
                                                                                           
                                                                                                    ∧ Final [𝑥 ] ∈ { inc, fin }
                                                                                           
                          len(𝑣 )     Final [𝑣 ]                                𝑒 in 𝑙     
                                                                                           
                                                                    for string 𝑒 , set 𝑙   
                                                                                                   ∧ Final [𝑙 ] = fin
                                       fin if Final [𝑛] = fin
                                                                                          
                                                                                            var else
                                      
                                                                                          
      number equality 𝑛 == 𝑚                 ∧ Final [𝑚] = fin
                                                                                            fin if x<y∧Final [𝑥 ] ∈ { dec, fin }
                                                                                           
                                                                                           
                                      
                                       var else                                           
                                                                                𝑥<𝑦                ∧ Final [𝑦 ] ∈ { inc, fin }
                                      
                                       fin if Final [𝑥 ] = fin                            
                                                                                            var else
                                                                                           
                                      
                                             ∧ Final [𝑦 ] = fin
                                                                                            fin if ∃𝑣 ∈ {𝑎, 𝑏 } • J𝑣 K𝜎 = fin (⊥)
                                      
                                                                                                                      𝐹
                                      
                                                                                          
                                                                                           
                                       fin ∃𝑖 • 𝑥 [𝑖 ] ≠ 𝑦 [𝑖 ]
                                      
                                                                              𝑎 and 𝑏       fin if ∀𝑣 ∈ {𝑎, 𝑏 } • J𝑣 K𝜎 = fin (⊤)
                                                                                                                        𝐹
        string equality 𝑥 == 𝑦
                                      
                                            ∧ Final [𝑥 ] ≠ var                            
                                                                                            var else
                                                                                           
                                      
                                            ∧ Final [𝑦 ] ≠ var
                                                                                            fin if ∃𝑣 ∈ {𝑎, 𝑏 } • J𝑣 K𝜎 = fin (⊤)
                                      
                                                                                                                      𝐹
                                                                                          
                                                                                           
                                        var else
                                      
                                      
                                              Ó                                𝑎 or 𝑏       fin if ∀𝑣 ∈ {𝑎, 𝑏 } • J𝑣 K𝜎𝐹 = fin (⊥)
                                        fin if 𝑘𝑖=1 𝑎 (𝜏𝑖 ) = fin                          
                                                                                            var else
      function fn(𝜏1 , . . . , 𝜏𝑘 )                                                        
                                        var else                               not 𝑎       Final [𝑎]

any possible continuation of the currently-generated sequence. This allows us to terminate early if
validation already provides a definitive result. Further, our semantics enable us to automatically
compute a subset of next tokens that are guaranteed to violate the expression. Using this token set,
we can effectively prune the search space of an LM and prevent the costly generation of invalid
sequences before they are even generated.

5.1     Partial Evaluation
Given some expression 𝑒 occurring in the where condition, some interaction trace 𝑢 and some global
scope 𝜎, we define the evaluation semantics of J𝑒K𝜎 on multiple levels:
  Value Semantics. First, we interpret 𝑒 on a value level, meaning we define J𝑒K𝜎 as the value of
evaluating 𝑒 as a python expression, given the variable values assigned in 𝜎.
   Final Semantics. In addition to value semantics, we define so-called final semantics as a function Final[𝑒; 𝜎]. The function Final annotates each computed value with one of the annotators
A = {fin, var, inc, dec}. Depending on the annotator, the value of an expression 𝑒, as decoding
progresses is either considered fin (it will retain a fixed value), var (its value may still change), inc
(its value will monotonically increase) or dec (its value will monotonically decrease). For the latter
two, we consider monotonicity both in a numerical sense and in a set theoretic sense (e.g. growing
sets, append-only strings). Based on this, Final can be computed by applying it recursively to the
intermediate results of a top-level expression 𝑒, as defined by the rules in Table 1.
  Notation. In the following, we use the short-hand notation Final[𝑒] instead of Final[𝑒; 𝜎], as we
assume that the scope is always the global scope. Further, we will sometimes refer to value and final
semantics jointly, i.e., we will denote the value of an expression 𝑒 as J𝑒K𝜎 = 𝑣 and Final[𝑒] = fin,
simply as J𝑣K𝜎𝐹 = fin(𝑣). For boolean expressions we let ⊤ denote True and ⊥ False.
   Application. Using Final, we can evaluate where constraints, even on outputs that are only partially
available, i.e. a currently generating sequence. For this, we evaluate all (sub-)expressions, as far as
possible. For expressions that depend on future hole values, we set their result to None and define
all other operators to be tolerant of that. For instance, given some validation constraints 𝑎 ∧ 𝑏,

<!-- page 13 -->

Prompting Is Programming: A Query Language for Large Language Models                                13

where 𝑏 cannot be determined yet, we can evaluate 𝑎 and return False if 𝑎 evaluates to fin(⊥).
This is possible, as fin indicates that no matter the value of 𝑏, 𝑎 will always evaluate to ⊥, even as
more tokens of the generated sequence are revealed.
   Eager Validation. Final semantics provide an abstraction that enables us to implement more
aggressive short-circuiting over validation conditions. These can be executed on each new token
rather than waiting for the entire sequence to be generated. Using this, validation can be applied
more eagerly, detecting invalid sequences before they are completed. However, final semantics
do not help us to mask any next tokens in the decoding function. To enable this, we additionally
introduce a third level of evaluation semantics, which we call follow semantics, discussed next.

5.2   Generating Token Masks using FollowMaps
Provided that we can now evaluate where conditions eagerly on every new token, the task that
remains is to construct a token mask, that allows us to soundly identify tokens that are guaranteed
to violate the condition when chosen next by the 𝑑𝑒𝑐𝑜𝑑𝑒 function. To this end, we introduce a novel
abstraction called FollowMaps.
   Follow Maps. A follow map is a function FollowMap(𝑢, 𝑡) that takes a partial interaction trace
𝑢 and a token 𝑡 as input, and approximates the future value of some expression during validation,
given 𝑢𝑡 is validated next. We implement FollowMaps for all supported operators in LMQL, and
show a subset of the rules in Table 2. As shown, per operation, only a few rules are required.
Note that a FollowMap always also produces a final annotator, but we only show them if the
standard rules from Table 1 do not apply. Based on this, we define a recursive Follow[⟨expr⟩] (𝑢, 𝑡)
operator that automatically constructs the FollowMap for a provided expression, considering
the definitions in Table 2 as its base cases. This is implemented by recursively applying case-wise
composition to the follow maps of the respective sub-expressions. Using Follow, we obtain an
all-encompassing follow map for the entire validation expression. By inspecting the sub-cases of
the resulting FollowMap, we then identify tokens that are guaranteed to violate the expression,
which allows us to generate a decoding mask.
  Example. Assume that we have the constraint TEXT in ["Stephen Hawking"] and that we are currently
decoding hole variable TEXT. So far it has been assigned the value "Steph". Using the rules in Table 2,
we can construct a FollowMap:
                                                              (
                                                                fin(⊤) if 𝑡 = "en Hawking"
       Follow[TEXT in ["Stephen Hawking"]] ( "Steph", 𝑡) =
                                                                fin(⊥) else
The FollowMap returns fin(⊤) if the following sequences matches "en Hawking" and fin(⊥)
otherwise. During decoding, this can be translated into a token mask, as we know that tokens other
than prefixes of "en Hawking" will definitively (fin) violate our constraint. To enforce this, we
derive a mask vector 𝒎 that only allows possible first tokens of "en Hawking" to be generated.
   Subtokenization. To determine the set of valid sub-tokens that align with a follow continuation
like "en Hawking", we have to consider that most sub-word vocabularies allow for more than one
factorization of a provided string into subtokens. This means, to determine the set of valid prefixes,
we have to scan the entire vocabulary for possible prefix tokens and include all of them in the token
mask, to maintain full expressiveness when it comes to the concrete choice of sub-word tokens that
are used to encode a valid continuation. Here, we can assume that Follow is only ever applied
to program states, where all model-generated values align with sub-token boundaries, because
validation is performed eagerly on each new token, enabling this kind of prefix matching.

<!-- page 14 -->

14                                                                               Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

Table 2. FollowMap for the core set of operators supported in LMQL. Whenever the final semantics of follow
values do not align with standard behavior, we explicitly include final annotations. 𝑣 denotes the currently
generated stream of tokens directly or as included as suffix in other computed values. J · K𝜎 [𝑣←𝑣𝑡 ] denotes
evaluation under an updated scope, where 𝑣 is extended by 𝑡.
          expression       Follow [ · ] (𝑢, 𝑡 )                                           expression          Follow [·] (𝑢, 𝑡 )

             ⟨ const ⟩     J ⟨ const ⟩ K𝜎                                              fn(𝜏1 , . . . , 𝜏𝑘 )   fn(J𝜏1 K𝜎 [𝑣←𝑣𝑡 ] , . . . , J𝜏𝑘 K𝜎 [𝑣←𝑣𝑡 ] )
     python variable
                           JpyvarK𝜎 [𝑣←𝑣𝑡 ]                                                                   
                                                                                                                fin (𝑏 ) if 𝑏 ∧ Final [𝑣𝑎𝑟 ] = inc
            ⟨ pyvar ⟩
 previous hole ⟨ var ⟩     J ⟨ var ⟩ K𝜎                                             stop_at(𝑣𝑎𝑟 , s)            var (𝑙 ) else
                           
                             fin (𝑣)        if 𝑡 = eos                                                        where 𝑏 = J𝑣𝑎𝑟 K𝜎 .endswith (𝑠 )
         current var 𝑣                                                                         x in 𝑠
                             inc (𝑣𝑡 )      else
                                                                                                              
                                                                                                                ⊤ if x in s ∨ x in 𝑡
     future hole ⟨ var ⟩   None                                                           for string 𝑠
                                                                                       and constant 𝑥           ⊥ else
                                                                                                                fin (⊤)     if t in l
                            fin (𝑤1 , . . . , 𝑤𝑘 ) if 𝑡 = eos
                                                                                                             
                                                                                                              
                                                                                                             
                           
                                                                                                 x in 𝑙        var (⊥)
                                                                                                              
                                                                                                                            if ∃𝑒 ∈ 𝑙•
                             inc (𝑤1 , . . . , 𝑤𝑘 )       if 𝑡 = ␣
                                                                                                              
             words(𝑣 )                                                           for constant list/set 𝑙                      e.startswith(𝑣𝑡 )
                           
                            inc (𝑤 , . . . , 𝑤 𝑡 ) else
                                     1             𝑘
                                                                                                              
                                                                                                              
                                                                                                             
                                                                                                              ⊥
                              where 𝑤1 , . . . , 𝑤𝑘 ← Jwords(𝑣 )K𝜎                                                        else
                                                                                                  x < y
                            fin (𝑠 1 , . . . , 𝑠𝑘 )     if 𝑡 = eos
                           
                                                                                                             J𝑥 K𝜎 [𝑣←𝑣𝑡 ] < J𝑦 K𝜎 [𝑣←𝑣𝑡 ]
                           
                             inc (𝑠 1 , . . . , 𝑠𝑘 , 𝑡 ) if 𝑠𝑘 .endswith(".")                                  fin (⊤) if 𝑣𝑡 = a
                                                                                                              
                                                                                                              
        sentences(𝑣 )                                                                                         
                                                                                 string comp. a == 𝑣            var (⊥) if a.startswith(𝑣𝑡 )
                           
                            inc (𝑠 , . . . , 𝑠 𝑡 ) else
                                   1            𝑘                                                            
                                                                                                              ⊥
                            where 𝑠 1 , . . . , 𝑠𝑘 ← Jsentences(𝑣 )K𝜎                                                    else
                            len (𝑣)              if 𝑡 = eos                     number comp. x == y           J𝑥 K𝜎 [𝑣←𝑣𝑡 ] = J𝑦 K𝜎 [𝑣←𝑣𝑡 ]
                len(𝑣 )
                            len (𝑣) + 1 else                                                   a and b        J𝑥 K𝜎 [𝑣←𝑣𝑡 ] and J𝑦 K𝜎 [𝑣←𝑣𝑡 ]
                len(𝑙 )                                                                          a or b       J𝑥 K𝜎 [𝑣←𝑣𝑡 ] or J𝑦 K𝜎 [𝑣←𝑣𝑡 ]
                           𝑙𝑒𝑛 ( J𝑙 K𝜎 [𝑣←𝑣𝑡 ] )
             over list 𝑙                                                                          not a       not J𝑥 K𝜎 [𝑣←𝑣𝑡 ]

   Soundness. While a perfect next-token validator is desirable, this can be hard to achieve, especially
with constraints that rely on forward references. For this reason, we do not require Follow to
return FollowMaps that mask out all tokens that will violate our constraints (i.e. completeness).
Instead, we focus on sound approximation: Given some boolean where condition 𝑒 and the currently
decoded hole variable 𝑣 (cf. Alg. 1), we consider the Follow operator to be sound if and only if:

                           ∀𝑡 ∈ V • (Follow[𝑒]) (𝑢, 𝑡) = fin(⊥) ⇒ J𝑒K𝜎 [𝑣←𝑢𝑡 ] = fin(⊥)                                                                 (1)

In other words, if the returned FollowMap indicates that the next token 𝑡 is guaranteed to violate
the condition 𝑒, then the condition 𝑒 must evaluate to fin(⊥) when 𝑡 is picked in the next decoding
step. While this potentially over-approximates the set of valid tokens, it guarantees that we will
never mask out any tokens that may actually be valid. Note also, how we rely on final semantics,
i.e. fin(⊥), to express that a token will lead to a definitive violation of our constraints, and not
just a temporary one during generation. While over-approximation enables soundness, it also
implies that some constraints cannot be enforced eagerly. In these cases, LMQL has to resort to
backtracking to find a valid sequence. This limitation is in line with theoretical results, as token
masking using follow maps is comparable to context-free parsing.

  Brzozowski derivatives. To provide another perspective on FollowMap soundness, consider
Brzozowski derivatives [5]: For a language 𝑆 ∈ Σ∗ , i.e. a set of strings over the alphabet Σ, and
prefix 𝑢 ∈ Σ∗ the Brzozowski derivative 𝑢 −1𝑆 = {𝑣 ∈ Σ∗ | 𝑢𝑣 ∈ 𝑆 } denotes the set of postfixes such
that the concatenation 𝑢𝑣 ∈ 𝑆. In our case we are interested in the possible sequences over the
token vocabulary V ∗ . In particular, given some query Q, we are interested in the subset 𝐿 Q ⊆ V∗,
which we do not necessarily have in closed form, that contains all interaction traces that fulfill the
constraints specified in where Q . If during an execution of Q we have a partial interaction trace 𝑢,
then 𝑢 −1 𝐿 Q denotes all possible legal postfixes completing this interaction trace. Using this, we
define the set of Brzozowski-admissible tokens 𝑇 Q = {𝑡 ∈ V | (𝑢𝑡) −1 𝐿 Q ) ≠ ∅}, which can be decoded

<!-- page 15 -->

Prompting Is Programming: A Query Language for Large Language Models                                 15

in the next step such that legal continuations in 𝐿 Q exist , i.e. 𝑇 Q describes the set of legal tokens
for the next decoding step, thus forming a decoding mask 𝑀.
   Given these definitions, the FollowMap and the Follow operator satisfy the following theorem:
   Theorem 5.1. (Brzozowski Soundness) Given a query Q, partial interaction trace 𝑢, and the corresponding set of allowed tokens 𝑀 := {𝑡 ∈ V | Follow[where Q ] (𝑢, 𝑡) ≠ fin(⊥)}, it holds that
𝑇 Q ⊆ 𝑀, where 𝑇 Q is the set of Brzozowski-admissible tokens.
    Proof. (Brzozowski Soundness)
    (1) By definition, we get the following:
      (a) 𝑇 Q ⊆ V, since we operate with limited vocabulary V.
      (b) Inverting the masking condition, we get 𝑀 = V \ 𝑀 −1 with the set of disallowed tokens
          𝑀 −1 = {𝑡 ∈ V | Follow[ where Q ] (𝑢, 𝑡) = fin(⊥)}
      (c) Now, if we establish 𝑇 Q ∩ 𝑀 −1 = ∅ (∗), we can derive Brzozowski soundness as follows:
                                   (∗)            (𝑎)            (𝑏 )
                               𝑇 Q = 𝑇 Q \ 𝑀 −1 ⊆ V \ 𝑀 −1 = 𝑀 i.e. 𝑇 Q ⊆ 𝑀
      (d) For 𝑇 Q ⊆ 𝑀, it thus suffices to show (∗), i.e. that no disallowed token in 𝑀 −1 is in 𝑇 Q :
          ∀𝑡 ∈ V • 𝑡 ∈ 𝑀 −1 =⇒ 𝑡 ∉ 𝑇 Q .
    (2) Now we prove (∗): For any disallowed 𝑡 we know that Follow[where Q ] (𝑢, 𝑡) = fin(⊥):
        • Thus, for the current hole variable 𝑣, it holds that: Jwhere Q K𝜎 [𝑣←𝑢𝑡 ] = fin(⊥).
        • By final semantics, this means that there is no 𝑝 ∈ V ∗ such that Jwhere Q K𝜎 [𝑣←𝑢𝑡𝑝 ] ≠ ⊥.
        • By definition we know that 𝐿 Q := {𝑠 ∈ Σ∗ | Jwhere Q K𝜎 [parse(𝑠 ) ] = ⊤}, where 𝜎 [parse(𝑠)]
          refers to the variable store, with variables set according to Q and interaction trace 𝑠.
        • Therefore, we know that 𝑢𝑡𝑝 ∉ 𝐿 Q , which means that 𝑡𝑝 ∉ 𝑢 −1 𝐿 Q , i.e. 𝑡 ∉ 𝑇 Q .
    (3) Overall, we therefore have shown that (∗) holds, which implies via (1) that 𝑇 Q ⊆ 𝑀.         □

  This result is in line with Eq. (1), and implies that FollowMaps will always allow, i.e. not mask
out, any tokens that could still yield a legal decoding.

6    EVALUATION
Here, we evaluate the effectiveness of LMQL as a language as well as a tool for prompt engineers. We
evaluate LMQL in three different case studies, encompassing a wide range of prompting scenarios.
    Research Questions and Setup. We focus our evaluation on three core questions:
     • Expressiveness Can we easily implement common and advanced prompting techniques
       with simple and concise query logic, especially in the case of interactive prompting?
     • Performance Can LMQL be used to effectively lower the required number of model queries
       and thereby lower the implied computational or API-related cost of using LMs?
     • Accuracy Does LMQL’s constrained decoding affect task accuracy of LMs when evaluated
       on standard benchmarks?
   Baseline. LMQL provides a comparatively high-level interface, close to natural language prompting. Therefore, we evaluate LMQL mainly as an alternative to other, existing high-level, text-based
interfaces for Python, that are typically used to interact with LMs. More specifically, our baseline is a simple generate() API as e.g. provided by the HuggingFace Transformers package [14].
generate() takes a string as input, for which it then generates a likely continuation sequence
using a specified language models. This is a very accessible interface, but it does not support token
level validation. We consider this as a reasonable baseline for LMQL, as it reflects the current state
of comparatively high-level LM APIs. For instance, generate() in the Transformers package does
not support any token-level control beyond simple filter lists. The OpenAI API does allow logit

<!-- page 16 -->

16                                                      Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

masking, however, masks cannot be applied on a token-level, but only to the complete sequence.
These mechanisms are not capable of token-level validation and users have to handle parsing,
validation and tokenization themselves. To reflect this, our generate() baseline is restricted to
generating output chunk-wise, and doing parsing and validation manually. Multi-token constraints
like THING in ["tube of sunscreen", "beach towel"] or character-level length constraints cannot be enforced, as this requires token-level control. To enable stopping phrases, text is generated chunk-wise
and when a stopping phrase is found, the output is truncated.
   Datasets and Models. Our case studies address tasks relating to general and date understanding
[25], question answering [32] and arithmetic math [8]. With respect to the models, we rely on the
publicly available open source model GPT-J 6B [27] (6 billion parameters) and the more recent OPT30B [34] (30 billion parameters) model. Where GPT-J or OPT exceed our computational abilities, we
rely on gpt2-xl3 , a 1.5B parameter version of GPT-2 [19]. We choose these models for evaluation
as they are publicly available. This is crucial, because the LMQL runtime requires integration with
the decoding loop of a language model, which cannot be implemented efficiently with only limited
high-level access. The OpenAI API does not provide this kind of access, and we therefore evaluate
on GPT-3 only in a limited fashion.
  Metrics. To quantify performance, cost and usability characteristics of LMQL, we consider a
number of metrics:
      • LOC As a measure of conciseness we count the number of functional lines of code (LOC), i.e.
        excluding comments, empty lines, and fixed prompt parts (e.g. few-shot samples).
      • Number of Model Queries We count the number of times the model 𝒇 is invoked for next-
        token prediction. This metric directly measures the computational cost of using a self-hosted
        LM, however, abstracts the computational cost of running the model itself.
      • Number of Decoder Calls We also count the number of times a new decoding loop is
        started (a call to generate() in our baselines or an instance of the decoding Alg. 2 in LMQL).
        We also count one Decoder Call per scored distribution value, as this requires a new decoding
        loop to be started (in LMQL and with generate()). This metric illustrates the API costs of an
        LM, as each decoder call will incur a cost, e.g. in terms of billing or latency.
      • Billable Tokens Lastly, to model closely how API-gated models are billed, we count the
        number of tokens per Decoder Call, that are processed by the model as part of the prompt,
        plus the number of tokens that are generated. This metric is based on the billing mechanics
        of API-gated models like GPT-3. Based on Billable Tokens, we will make cost estimates, given
        the current token pricing of $0.02/1𝐾 tokens of the GPT-3 davinci model4 . This highlights
        the potential savings if LMQL could be used in place of standard high-level APIs.
We motivate this choice of performance metrics over pure runtime by the reality of using LMs in
practice. Any reduction in the number of processed tokens will directly translate to a saving in
cost, both with API-based models and when running a language model locally.
   Experimental Setup. All language models are instantiated via the HuggingFace transformers
library [30] with pytorch on the backend, using Nvidia A100 GPU with 40GB/80GB VRAM.

6.1    Case Study 1: Chain-of-Thought Prompting
We first consider multiple-choice question answering tasks: A LM is presented with a question 𝑄
and a set of options O = {𝑂 1, . . . , 𝑂𝑛 }. While direct prompting of a model to obtain the result as
3 https://huggingface.co/gpt2-xl
4 https://openai.com/api/pricing/

<!-- page 17 -->

Prompting Is Programming: A Query Language for Large Language Models                                    17

argmax
    "Pick the odd word out: skirt, dress, pen, jacket.\n"
    "skirt is clothing, dress is clothing, pen is an object, jacket is clothing.\n"
    "So the odd one is pen.\n\n"
    "Pick the odd word out: Spain, France, German, England, Singapore.\n"
    "Spain is a country, France is a country, German is a language, ...\n"
    "So the odd one is German.\n\n"
    "Pick the odd word out: {OPTIONS}\n"
    "[REASONING]"
    "[RESULT]"
from "EleutherAI/gpt-j-6B"
where
    not "\n" in REASONING and not "Pick" in REASONING and
    stops_at(REASONING, "Pick the odd word") and stops_at(REASONING, "\n") and
    stops_at(REASONING, "So the odd one") and stops_at(REASONING, ".") and len(WORDS(REASONING)) < 40
distribute
    RESULT over OPTIONS.split(", ")

Fig. 10. LMQL query implementing chain-of-thought prompting for the Odd One Out classification task.

𝑎𝑟𝑔𝑚𝑎𝑥 O 𝑃 (𝑂𝑖 |𝑄) is possible, it is often not enough to reach good levels of performance. Further,
the model’s reasoning may not be clear and the resulting answers can appear quite arbitrary. Chainof-thought prompting [29] aims to address this, by preceding the actual question with few-shot
samples that demonstrate how to arrive at a correct answer through a multi-step reasoning process.
By priming the model in this way, it is more likely to produce a similar chain of thoughts, eventually
leading up to the correct answer for a new question. For this case study we implement queries for
two task: The general knowledge reasoning task Odd One Out and the Date Understanding task,
both included in the recent BIG benchmark collection [25].

  Query and Results. We implement chain-of-thought reasoning in LMQL as shown in Fig. 10.
The prompt clause contains two few-shot examples with reasoning steps. We provide the commaseparated list of words of the Odd One Out task as query argument OPTIONS when iterating over
the dataset. The first hole variable generated by the model is REASONING. We constrain the REASONING
variable in multiple ways, including a maximum number of words and several stopping conditions.
Further, we disallow the use of "Pick" and the newline character, to prevent the model from
digressing or skipping the reasoning steps alltogether. For decoding, we rely on argmax which
provides us with the greedily-determined most likely answer.
  Lastly, we use the distribute clause, to compute a probability distribution over the set of possible
answers in O, i.e. 𝑃 (·| " ⟨p⟩⟨q⟩⟨r⟩ "), which is conditioned on the concatenation of the few-shot
samples ⟨p⟩, the question ⟨q⟩ and the generated reasoning steps ⟨r⟩.
  Analogously to our LMQL query, we implement the same prompting behavior with a generate()-
based python program. As discussed, the baseline program employs similar stopping conditions for
REASONING but does not encode token level constraints. We evaluate both programs on Odd One
Out and Date Understanding with GPT-J/OPT-30B, and document the results in Table 3.

   Results. Overall, we observe the same or improved accuracy for (constrained) LMQL decoding
when compared to Standard Decoding. Manual inspection reveals that the accuracy improvements
on Odd One Out can be traced back to the REASONING variable: In LMQL, the constraints shown in
Fig. 10 (e.g. word limit and disallowing e.g. "Pick") guide the model when generating REASONING. In
Standard Decoding, these constraints cannot be enforced due to the limitations of the generate()

<!-- page 18 -->

18                                                             Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

Table 3. Average performance statistics (over queries) for constrained LMQL chain-of-thought decoding
compared with standard chunk-wise decoding for the Odd One Out and Date Understanding datasets.
                                    GPT-J-6B[27]                                   OPT-30B [34]
                      Standard                          Est. Cost     Standard                         Est. Cost
                                    LMQL           Δ                               LMQL           Δ
                      Decoding                          Savings       Decoding                         Savings

 Odd One Out
 Accuracy                33.33%    34.52%       1.19%                   34.52%    34.52%       0.00%
 Decoder Calls              7.96      5.96    -25.11%                      7.96      5.96    -25.11%
 Model Queries            73.04     41.51     -43.16%                     73.04    40.70     -44.27%
 Billable Tokens        1178.71    861.32     -26.93%   0.63¢/query     1173.21   856.17     -27.02%   0.63¢/query
 Date Understanding
 Accuracy               22.89%      22.89%      0.00%                   29.16%     29.16%      0.00%
 Decoder Calls             9.84        6.84   -30.47%                      9.84       6.84   -30.47%
 Model Queries           103.38      57.26    -44.61%                    103.38     57.00    -44.86%
 Billable Tokens        4131.28    2844.90    -31.14%   2.57¢/query     4129.55   2842.93    -31.16%   2.57¢/query

API, leading to a different REASONING output. As in chain-of-though, the final answer RESULT is conditioned on the generated REASONING steps (cf. task demonstrations in Fig. 10), LMQL constraints lead
to a different final answer and therefore impact accuracy. With regards to efficiency, LMQL reduces
model queries and the number of billable tokens by up to 41% and 31% respectively. Overall, we
observe a significant reduction in cost/compute, especially when considering that the LMQL-based
constrained decoding can achieve the same or better accuracy. We find that LMQL reduces program
size in LOC to 26% (34% resp.) of the corresponding baseline implementation.

   OpenAI GPT-3.5. As a control experiment, we also run both Standard Decoding and the LMQL
queries on the GPT-3.5 model text-davinci-003 (a limited integration of the OpenAI API is
possible in LMQL). There, we also observe maintained accuracy for Odd One Out (42.86%) and
slightly improved performance on Date Understanding (Standard Decoding: 85.29%, LMQL 86.10%).

6.2   Case Study 2: Interactive Prompting
Chain-of-thought prompting is an effective method to improve model understanding [29]. It can
be used to extract knowledge from a model or generate new insights by multi-step reasoning.
However, in some cases a model may not know about the required context information and
external sources have to be consulted. For instance, for question answering the prompting scheme
ReAct [33] proposes to augment chain-of-thought-based prompting with the ability for the model
to interactively query external sources such as Wikipedia. As LMQL supports loops, branches, and
function calls in its prompt clause, it lends itself well to implementing these kinds of interactive
prompting scenarios. By relying on control flow in the prompting clause of a query, we can interpret
model results step-by-step and inject information from external sources.

   Query. To invoke external actions like Wikipedia lookups, ReAct relies on designated action
phrases such as Search and Finish, that the LM can produce as needed. To implement this interactive behavior in LMQL, we rely on a basic interpretation loop as shown in Fig. 11. The loop
iterates over the model’s output and interprets actions when applicable. Wikipedia lookups are
implemented as calls to an external python utility. During branching and beam search with multiple
hypotheses, the loop and corresponding lookup operations will automatically be issued as required
during decoding. The loop terminates when the model generates a Finish action, storing the
overall results of the query in the SUBJECT variable. To further guide the generation process, we

<!-- page 19 -->

Prompting Is Programming: A Query Language for Large Language Models                                            19

import wikipedia_utils
sample(no_repeat_ngram_size=3)
    "What is the elevation range for the area that the eastern sector of the Colorado orogeny extends into?"
    "Tho 1: I need to search Colorado orogeny, find the area that the eastern sector of the Colorado ...\n"
    "Act 2: Search 'Colorado orogeny'\n"
    "Obs 2: The Colorado orogeny was an episode of mountain building (an orogeny) ...\n"
    "Tho 3: It does not mention the eastern sector.   So I need to look up eastern sector.\n"
    ...
    "Tho 4: High Plains rise in elevation from around 1,800 to 7,000 ft, so the answer is 1,800 to 7,000 ft."
    "Act 5: Finish '1,800 to 7,000 ft'"
    "Where is Apple Computers headquartered?\n"
   for i in range(1024):
          "[MODE] {i}:"
          if MODE == "Tho":
              "[THOUGHT] "
          elif MODE == "Act":
              " [ACTION] '[SUBJECT]\n"
             if ACTION == "Search":
                 result = wikipedia_utils.search(SUBJECT[:-1]) # cutting of the consumed '
                 "Obs {i}: {result}\n"
             else:
                 break # action must be FINISH
from "gpt2-xl"
where
   MODE in ["Tho", "Act"] and stops_at(THOUGHT, "\n") and
   ACTION in ["Search", "Finish"] and len(words(THOUGHT)) > 2 and
   stops_at(SUBJECT, "'") and not "Tho" in THOUGHT

           Fig. 11. LMQL code for interactive ReAct [33] prompting scheme for question answering.

constrain MODE to be in {Tho, Act}. Further, we implement simple stopping conditions for THOUGHT
and SUBJECT to prevent the model from violating the ReAct reasoning pattern.
  Python Baseline. As a baseline for scripted interpretation, we implement a python program that
supports the same ReAct prompting as the query in Fig. 11. To implement LMQL’s declarative
parsing of THOUGHT, SUBJECT, and ACTION, we rely on built-in python functionality to parse and
process the chunk-wise produced output. For this, we note that we have to resort to hand-crafted
parsing logic, whereas in LMQL we can simply rely on declarative predicates like STOPS_AT and
validation conditions in the where clause of the query. We note that the baseline implementation
can only support sample and argmax decoding. Deeper integration, e.g. with beam search, is not
easily realizably in python, as the prompting program must be capable of branching into multiple
execution heads in accordance with the branching of decoding. In contrast, LMQL supports this
out-of-the-box. Lastly, in our baseline implementation, we have to invoke the model multiple times,
each time generating a new chunk of output, parsing, and evaluating potential action phrases. For
this, we have to choose the chunk size appropriately. We overview the implications of different
choices for this parameter in Fig. 12. For our comparison with LMQL, we choose standard decoding
with chunk size of 30, which minimizes the number of billable tokens, while not issuing exceedingly
many model queries.
  Results. To assess LMQL performance benefits with interactive prompting workloads, we apply
our ReAct implementations to a question answering task from the HotpotQA [32] dataset. We
observe a significant reduction of decoder calls of up to 80% when using LMQL over standard
decoding. This can be attributed to LMQL’s ability to decode the whole sequence in one run,
validating on-the-fly. Standard Decoding on the other hand has to decode the whole sequence in
chunks, invoking generate() at least as many times as interactions are required. Regarding the total
number of model queries, we observe a reduction of at least 30%. For Billable Tokens, we observe

<!-- page 20 -->

20                                                                  Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

              Model Queries                 Decoder Calls                     Billable Tokens
300
                                   6                             4,000
200                                                              3,000
                                   4                                                                  Standard Decoding
                                                                 2,000                                LMQL Decoding
100                                2
                                                                 1,000
     0                             0                                0
         20    30      40     50       20    30     40      50           20     30     40       50
                Chunk Size                   Chunk Size                         Chunk Size

Fig. 12. Comparing different chunk sizes used for the baseline implementation as compared to LMQL, which
does not require chunk-wise decoding. All results were measured for interactive ReAct prompting.

an even stronger effect, where LMQL saves up to 76% of the tokens, leading to a significant saving
in costs, i.e. 76% fewer tokens or 5.2¢. Considering program size last, we implement ReAct in just
22 LOC of LMQL, which is 63% fewer lines than in our python-based implementation.

6.3       Case Study 3: Arithmetic Reasoning
Lastly, we consider arithmetic reasoning. Existing work Table 4. Lines of Code (LOC) required to imshows that LMs struggle with evaluating arithmetic ex- plement the baseline implementations and
pressions correctly [29]. While reasoning might be cor- corresponding LMQL queries.
rect, mistakes in the concrete arithmetic calculations lead
to an incorrect result [8, 29]. This is exacerbated by the                       Python
open-ended nature of math problems, where the result is Task                    Baseline
                                                                                           LMQL

not picked from a limited set of options, but can be any
                                                            Odd One Out            34        9
valid number. Recent works [1, 8, 29] augment LMs with      Date Understanding     38        13
the ability to externally evaluate arithmetic expressions Arithmetic Reasoning     59        22
during generation.                                          ReAct                  78        18

  Query. In Fig. 13a we demonstrate arithmetic evaluation in LMQL, relying on scripted prompting
and constraints. The query decodes reasoning and calculations steps from the model, scanning for
occurrences of "<<". Once it encounters such a sequence, it queries the model for the to-be-evaluated
expression (e.g. 1+2=?), evaluates it using an external utility function, and passes back the result.

   Results. We applied our query, as well as a baseline program, to an arithmetic reasoning problem
from the GSM8K dataset [8]. As shown by the interaction trace in Fig. 13b, our LMQL query detects
and processes arithmetic expressions, as they occur in the model’s output, leading up to the answer.
The necessary query logic is comparatively basic, only requiring some text processing and a simple
interpretation loop. Finally, by applying an int constraint on RESULT, we can enforce the final model’s
output to always be a valid integer. In this case, GPT-J 6B is not able to solve the problem correctly.
However, the example still demonstrates that LMQL can be used to implement on-the-fly arithmetic
evaluation, aiding the model in solving the task. Collecting query statistics, we compare the two
implementations in Table 5. For the baseline implementation (standard decoding), the number
of decoder calls is determined by the number of arithmetic expressions in the model’s output.
For LMQL, this has no impact, as arithmetic expressions is done on-the-fly. Overall this means
that LMQL only requires one decoder call, where the standard approach requires 7. Further, we
observe a significant reduction of 65% in model queries and 85% in billable tokens (saving 6.2¢ per
query with GPT-3 davinci). The LMQL implementation of arithmetic evaluation requires 18 LOC,
compared to 78 LOC required for the python-based baseline.

<!-- page 21 -->

Prompting Is Programming: A Query Language for Large Language Models                                                          21

Table 5. LMQL constrained decoding compared to Standard Decoding in an interactive prompting scenario.
                                                 Standard Decoding     LMQL               Δ     Est. Cost Savings
          ReAct (Case Study 2)
          Decoder Calls                                          5          1      -80%
          Model Queries                                        150         95   -36.67%
          Billable Tokens                                    3,404        807   -76.29%                 5.2¢/query
          Arithmetic Evaluation (Case Study 3)
          Decoder Calls                                          7          1   -85.71%
          Model Queries                                        210         71   -66.19%
          Billable Tokens                                    3,649        550   -84.93%                 6.2¢/query

argmax(distribution_batch_size=1, max_length=2048)
      " ⟨ few-shot examples ⟩ "
      "Q: {QUESTION}\n"                                          Q: Noah is a painter. He paints pictures and
      "A: Let's think step by step.\n"                           sells them at the park. He charges $60 for
      for i in range(1024):                                      a large painting and $30 for a small painting.

          "[REASON_OR_CALC]"                                     Last month he sold eight large paintings and
                                                                 four small paintings. If he sold twice as much
          if REASON_OR_CALC.endswith("<<"):
                                                                 this month, how much is his sales for this month?
               " [EXPR] "
                                                                 A: Let's think step by step.
               result = calculator.run(EXPR)
                                                                     He sold 8 large paintings and 4 small
              " {result} >> "
                                                                     paintings last month.
          elif REASON_OR_CALC.endswith("So the answer"):
                                                                     He sold twice as many this month.
               break
                                                                     8 large paintings x $60 = << 8*60= 480           >> 480
      " is [RESULT]"
from "EleutherAI/gpt-j-6B"                                           4 small paintings x $30 = << 4*30= 120          >> 120
where                                                                So the answer   is   480
      int(RESULT) and
      stops_at(REASON_OR_CALC, "<<") and
      stops_at(EXPR, "=") and
      stops_at(REASON_OR_CALC, "So the answer")

        (a) LMQL query for arithmetic reasoning.                                 (b) Interaction Trace.

Fig. 13. An LMQL query implementing on-the-fly evaluation of arithmetic expressions generated by the LM
during problem solving steps, addressing a task from GSMK8 [8]. Text in the output, that corresponds to
 REASON_OR_CALC , EXPR , calculation results and RESULT is marked in color.

6.4     Discussion
Our three case studies show that: i) LMQL allows great expressiveness, i.e. several approaches
from current state-of-the-art methods can be directly encoded in a straightforward scripting style,
requiring much fewer lines of code than corresponding python-based implementations (cf. Table 4);
ii) LMQL drastically reduces the number of model queries and thereby both efficiency and run
time. This is enabled by LMQLs support for token level validation, which enables us to enforce
constraints on-the-fly rather than with chunk-wise decoding and backtracking. And, iii) that LMQL
does not impact the accuracy achieved by the model. In fact, in some cases, the enforced constraints
even yield slightly improved accuracy. In addition to all this, we have shown that when used in the
context of paid, API-gated models, LMQL would enable significant monetary savings, given the
reduction in billable tokens that we observe. Lastly, we note that our case studies cannot replace
a full user study of LMQL, assessing its impact and usability together with real-world prompt
engineers. We therefore note that the lack of such a study poses a threat to the validity of our
claims with respect to usability.

<!-- page 22 -->

22                                                       Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

7    RELATED WORK
   Language Model Programming (LMP). Recent work has proposed a variety of different prompting
techniques: chain-of-thought prompting [29], interactive question answering [33], aggregationbased schemes like self-consistency [28], ThinkSum [17], and Iterated Decomposition [20]. Recently,
a program-aided version of chain-of-thought [7, 13] with access to a language interpreter was
proposed. There, the code output of an LM is fed to an interpreter in order to obtain the answer
to e.g. arithmetic tasks by code execution. We consider all these works as instances of LMP (also
discussed under the term of prompt programming [21, 35]), where the goal is to compose and
interact with language models to achieve a specific task. A few select works have identified this
trend, and propose novel LM-focused programming systems: PromptChainer [31], langchain [6],
OpenPrompt [10] and PromptSource [2] provide integrated development environments or libraries
for LM interaction. The latter two even support a simple templating language akin to LMQL toplevel string semantics. However, none of these projects implement constraints or control flow like
LMQL does. Finally, Dohan et al. [11] discuss the idea of language model cascades, relating LM
querying to probabilistic programming, which opens up interesting avenues for future work, also
in the more general context of language model programming and LMQL.
   Constraining Language Models. The idea of constraining LMs has been applied across a range of
fields. Shin et al. [24] constrain a model’s output to a more easily-interpretable subset of the English
language. More specifically, they handcraft custom next-token prediction programs to implement
specific semantic parsing tasks using LMs. Poesia et al. [18] and Scholak et al. [23] on the other
hand, are concerned with the task of generating source code. In this setting, syntactic and semantic
validity is crucial. To realize this, they integrate existing parsers and validation methods. LMQL
on the other hand provides a generic interface to facilitate constrained decoding by providing
high-level constructs. Still, our set of operators can easily be extended by the user, allowing for the
integration of grammar-based parsers, semantic code validation or other methods.

8    CONCLUSION
In this work, we introduce the concept of Language Model Programming, a novel way to interact
with (large) language models. We presented LMQL, a high-level query language, offering a concise
and intuitive syntax. LMQL implements purpose-designed evaluation semantics, which enable
efficient query execution. We have substantiated this claim in a series of case studies, where we
demonstrate that complex, state-of-the-art prompting techniques can be implemented as intuitive,
concise and efficient LMQL programs that reduce (compute) costs by up to 80%.

FURTHER RESOURCES
With this paper we release our evaluated artifact [3], our up-to-date codebase at https://github.
com/eth-sri/lmql, an extended updated version at https://arxiv.org/abs/2212.06094 and a project
webpage, including live demonstration, at https://lmql.ai.

ACKNOWLEDGEMENTS
We thank our colleague Mark Müller for his thoughtful comments and proofreading, and our
reviewers and shepard for their service, thoughtful feedback and comments.
  This work has received funding from the Swiss State Secretariat for Education, Research and
Innovation (SERI) (SERI-funded ERC Consolidator Grant).

<!-- page 23 -->

Prompting Is Programming: A Query Language for Large Language Models                                                   23

REFERENCES
 [1] Daniel Andor, Luheng He, Kenton Lee, and Emily Pitler. 2019. Giving BERT a Calculator: Finding Operations and
     Arguments with Reading Comprehension. In Proc. of EMNLP. https://doi.org/10.18653/v1/D19-1609
 [2] Stephen Bach, Victor Sanh, Zheng Xin Yong, Albert Webson, Colin Raffel, Nihal V. Nayak, Abheesht Sharma, Taewoon
     Kim, M Saiful Bari, Thibault Fevry, Zaid Alyafeai, Manan Dey, Andrea Santilli, Zhiqing Sun, Srulik Ben-david, Canwen
     Xu, Gunjan Chhablani, Han Wang, Jason Fries, Maged Al-shaibani, Shanya Sharma, Urmish Thakker, Khalid Almubarak,
     Xiangru Tang, Dragomir Radev, Mike Tian-jian Jiang, and Alexander Rush. 2022. PromptSource: An Integrated
     Development Environment and Repository for Natural Language Prompts. In Proc. of ACL. https://doi.org/10.18653/
     v1/2022.acl-demo.9
 [3] Luca Beurer-Kellner, Marc Fischer, and Martin Vechev. 2023. PLDI’23 Research Artifacts v0.7 for Programming Large
     Language Models. https://doi.org/10.5281/zenodo.7711823
 [4] Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind Neelakantan,
     Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan,
     Rewon Child, Aditya Ramesh, Daniel M. Ziegler, Jeffrey Wu, Clemens Winter, Christopher Hesse, Mark Chen, Eric
     Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford,
     Ilya Sutskever, and Dario Amodei. 2020. Language Models are Few-Shot Learners. In Advances in Neural Information
     Processing Systems 33: Annual Conference on Neural Information Processing Systems 2020, NeurIPS 2020, December 6-12,
     2020, virtual.
 [5] Janusz A Brzozowski. 1964. Derivatives of regular expressions. Journal of the ACM (JACM) 11, 4 (1964).
 [6] Harrison Chase. 2023. langchain. https://github.com/hwchase17/langchain.
 [7] Wenhu Chen, Xueguang Ma, Xinyi Wang, and William W. Cohen. 2022. Program of Thoughts Prompting: Disentangling
     Computation from Reasoning for Numerical Reasoning Tasks. (2022). arXiv:2211.12588 [cs.CL]
 [8] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry
     Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman. 2021. Training Verifiers to Solve
     Math Word Problems. (2021). arXiv:2110.14168 [cs.LG]
 [9] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT: Pre-training of Deep Bidirectional
     Transformers for Language Understanding. In Proc. of NAACL-HLT. https://doi.org/10.18653/v1/N19-1423
[10] Ning Ding, Shengding Hu, Weilin Zhao, Yulin Chen, Zhiyuan Liu, Haitao Zheng, and Maosong Sun. 2022. OpenPrompt:
     An Open-source Framework for Prompt-learning. In Proc. of ACL. https://doi.org/10.18653/v1/2022.acl-demo.10
[11] David Dohan, Winnie Xu, Aitor Lewkowycz, Jacob Austin, David Bieber, Raphael Gontijo Lopes, Yuhuai Wu, Henryk
     Michalewski, Rif A. Saurous, Jascha Sohl-dickstein, Kevin Murphy, and Charles Sutton. 2022. Language Model Cascades.
     (2022). arXiv:2207.10342 [cs.CL]
[12] Leo Gao, Stella Biderman, Sid Black, Laurence Golding, Travis Hoppe, Charles Foster, Jason Phang, Horace He, Anish
     Thite, Noa Nabeshima, Shawn Presser, and Connor Leahy. 2020. The Pile: An 800GB Dataset of Diverse Text for
     Language Modeling. (2020). arXiv:2101.00027 [cs.CL]
[13] Luyu Gao, Aman Madaan, Shuyan Zhou, Uri Alon, Pengfei Liu, Yiming Yang, Jamie Callan, and Graham Neubig. 2023.
     PAL: Program-aided Language Models. (2023). arXiv:2211.10435 [cs.CL]
[14] HuggingFace. 2023. Generation. https://huggingface.co/docs/transformers/v4.18.0/en/main_classes/text_generation#
     transformers.generation_utils.GenerationMixin.generate.
[15] HuggingFace. 2023. Model Repository. https://huggingface.co/models.
[16] OpenAI. 2022. ChatGPT: Optimizing Language Models for Dialogue — openai.com. https://openai.com/blog/chatgpt/.
[17] Batu Ozturkler, Nikolay Malkin, Zhen Wang, and Nebojsa Jojic. 2022. ThinkSum: Probabilistic reasoning over sets
     using large language models. (2022). arXiv:2210.01293 [cs.CL]
[18] Gabriel Poesia, Oleksandr Polozov, Vu Le, Ashish Tiwari, Gustavo Soares, Christopher Meek, and Sumit Gulwani. 2022.
     Synchromesh: Reliable code generation from pre-trained language models. arXiv:2201.11227 [cs.LG]
[19] Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever, et al. 2019. Language models are un-
     supervised multitask learners. https://cdn.openai.com/better-language-models/language_models_are_unsupervised_
     multitask_learners.pdf. OpenAI Blog (2019).
[20] Justin Reppert, Ben Rachbach, Charlie George, Luke Stebbing, Jungwon Byun, Maggie Appleton, and An-
     dreas Stuhlmüller. 2023. Iterated Decomposition: Improving Scienc Q&A by Supervising Reasoning Processes.
     arXiv:2301.01751 [cs.CL]
[21] Laria Reynolds and Kyle McDonell. 2021. Prompt Programming for Large Language Models: Beyond the Few-Shot
     Paradigm. In CHI ’21: CHI Conference on Human Factors in Computing Systems, Virtual Event / Yokohama Japan, May
     8-13, 2021, Extended Abstracts. https://doi.org/10.1145/3411763.3451760
[22] Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Can-
     cedda, and Thomas Scialom. 2023. Toolformer: Language Models Can Teach Themselves to Use Tools. (2023).
     arXiv:2302.04761 [cs.CL]

<!-- page 24 -->

24                                                                  Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

[23] Torsten Scholak, Nathan Schucher, and Dzmitry Bahdanau. 2021. PICARD: Parsing Incrementally for Constrained
     Auto-Regressive Decoding from Language Models. In Proc. of EMNLP. https://doi.org/10.18653/v1/2021.emnlp-main.779
[24] Richard Shin, Christopher Lin, Sam Thomson, Charles Chen, Subhro Roy, Emmanouil Antonios Platanios, Adam Pauls,
     Dan Klein, Jason Eisner, and Benjamin Van Durme. 2021. Constrained Language Models Yield Few-Shot Semantic
     Parsers. In Proc. of EMNLP. https://doi.org/10.18653/v1/2021.emnlp-main.608
[25] Aarohi Srivastava, Abhinav Rastogi, Abhishek Rao, Abu Awal Md Shoeb, Abubakar Abid, Adam Fisch, Adam R
     Brown, Adam Santoro, Aditya Gupta, Adrià Garriga-Alonso, et al. 2022. Beyond the Imitation Game: Quantifying and
     extrapolating the capabilities of language models. (2022). arXiv:2206.04615 [cs.CL]
[26] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and
     Illia Polosukhin. 2017. Attention is All you Need. In Advances in Neural Information Processing Systems 30: Annual
     Conference on Neural Information Processing Systems 2017, December 4-9, 2017, Long Beach, CA, USA.
[27] Ben Wang and Aran Komatsuzaki. 2021. GPT-J-6B: A 6 Billion Parameter Autoregressive Language Model. https:
     //github.com/kingoflolz/mesh-transformer-jax.
[28] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang, Aakanksha Chowdhery, and Denny Zhou.
     2023. Self-Consistency Improves Chain of Thought Reasoning in Language Models. (2023). arXiv:2203.11171 [cs.CL]
[29] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed Chi, Quoc Le, and Denny Zhou.
     2023. Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. (2023). arXiv:2201.11903 [cs.CL]
[30] Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric Cistac, Tim
     Rault, Remi Louf, Morgan Funtowicz, Joe Davison, Sam Shleifer, Patrick von Platen, Clara Ma, Yacine Jernite, Julien Plu,
     Canwen Xu, Teven Le Scao, Sylvain Gugger, Mariama Drame, Quentin Lhoest, and Alexander Rush. 2020. Transformers:
     State-of-the-Art Natural Language Processing. In Proc. of EMNLP. https://doi.org/10.18653/v1/2020.emnlp-demos.6
[31] Tongshuang Wu, Ellen Jiang, Aaron Donsbach, Jeff Gray, Alejandra Molina, Michael Terry, and Carrie J. Cai. 2022.
     PromptChainer: Chaining Large Language Model Prompts through Visual Programming. In CHI ’22: CHI Conference
     on Human Factors in Computing Systems, New Orleans, LA, USA, 29 April 2022 - 5 May 2022, Extended Abstracts.
     https://doi.org/10.1145/3491101.3519729
[32] Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov, and Christopher D.
     Manning. 2018. HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering. In Proc. of EMNLP.
     https://doi.org/10.18653/v1/D18-1259
[33] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing
     Reasoning and Acting in Language Models. (2023). arXiv:2210.03629 [cs.CL]
[34] Susan Zhang, Stephen Roller, Naman Goyal, Mikel Artetxe, Moya Chen, Shuohui Chen, Christopher Dewan, Mona
     Diab, Xian Li, Xi Victoria Lin, Todor Mihaylov, Myle Ott, Sam Shleifer, Kurt Shuster, Daniel Simig, Punit Singh Koura,
     Anjali Sridhar, Tianlu Wang, and Luke Zettlemoyer. 2022. OPT: Open Pre-trained Transformer Language Models.
     (2022). arXiv:2205.01068 [cs.CL]
[35] Yongchao Zhou, Andrei Ioan Muresanu, Ziwen Han, Keiran Paster, Silviu Pitis, Harris Chan, and Jimmy Ba. 2023.
     Large Language Models Are Human-Level Prompt Engineers. (2023). arXiv:2211.01910 [cs.LG]

<!-- page 25 -->

Prompting Is Programming: A Query Language for Large Language Models                             25

A     IMPLEMENTATION
In this section, we discuss a number of technical aspects of our LMQL implementation, as can be
found at https://github.com/eth-sri/lmql.

A.1    Language Runtime
   Parser and Python Compatibility. We implement LMQL as a superset of python. This also manifests
in our implementation, where we rely on the python tokenizer and parser to process LMQL code.
Subexpressions in an LMQL query, such as in the where clause, are parsed as standard python. After
some basic program transformations, we emit a python function that interacts with the LMQL
runtime, and allows for interrupted execution by leveraging yield and async semantics. This allows
us to implement LMQL as a regular python library, which can be used in any python environment.
  Eager Evaluation Semantics. To implement our evaluation semantics, we transform the abstract
syntax tree as returned by the python parser into a runtime representation of a computational
graph, modelling dependencies among operations explicitly. Users can easily extend LMQL with
custom operators, by implementing a simple class interface with forward, final and follow functions,
similar to the integration of custom operators in the popular pytorch library. Custom operators can
easily be registered with the runtime, and the compiler will automatically generate the necessary
code to integrate them into the LMQL computational graph.

A.2    Model Integration
  Inference API. To enable quick turnaround times during development, LMQL relies on a clientserver-architecture. The server is responsible for inference, loading and managing the model. In
our current implementation, it is configured to use a specific HuggingFace Transformers model.
Users then interact with the LMQL client, which is a simple python library. The client parses the
user-provided LMQL code, constructs the computational graph, and also runs the decoding loop.
Only the forward pass of the underlying model is outsourced to the server. This naturally aligns
with settings in which inference is run on some remote server with capable hardware, while the
user interacts with the model via a fast, local client with quick startup times.
  Inference as a Service. The underlying client-server architecture of LMQL also allows for a
separation of the LMQL client and inference as a service. In principle, vendors of API-gated LMs
may therefore support LMQL by providing just the necessary inference API. Alternatively, vendors
could accept to-be-executed LMQL code directly, which would offer customers more control over
the decoding process than with current standard APIs. In this context, we consider LMQL a
proposal for the standardization of language model interaction across different vendor-specific
APIs. Implementing LMQL support would allow users to write prompting code once, and run it
on any LM platform, without having to change their code. In such a setting, however, we advise
for sandboxing of the executed LMQL queries (like in serverless computing), as LMQL allows for
arbitrary code to be executed.
   Decoding Loop. LMQL only requires a small change to existing decoder implementations. For a
practical demonstration, see our implementation as published with this paper, in which we adapt
the existing HuggingFace Transformers decoding loop to be LMQL-compatible. In general, LMQL
scripted prompting and output constraining both compile down to token level prediction masks.
This is typically already implemented with existing decoders and just needs an additional hook,
to call the LMQL runtime after each produced token. Using this simple interface, LMQL can be
integrated into any decoder implementation, without requiring any changes or retraining of the
underlying model.

<!-- page 26 -->

26                                                    Luca Beurer-Kellner, Marc Fischer, and Martin Vechev

              Fig. 14. Screenshot of the LMQL visual debugger in the LMQL Playground.

A.3   Playground and Visual Debugger
Apart from command-line tooling, the LMQL runtime also includes a web-based playground, helpful
in constructing and debugging LMQL programs. A screenshot of the visual debugger is shown in
Fig. 14. A hosted version can also be found at https://lmql.ai/playground.
  Editor and Compiler. The visual debugger provides an editor window for constructing LMQL
queries. After a query is executed, users can view the compiler output, i.e. the resulting python
code, including the code that constructs the computational graph and executes the prompt.
   Decoder Graph. Users can track the different decoding branches of the currently active decoding
method in real-time. This includes simple parallel decoding when sampling more than one sequence,
but also multi-branch decoding like beam search. The debugger visualizes (sub-)tokens, and at each
decoder step, users can inspect the current interaction trace, the value of prompt variables as well
as the current state of where clause validation.
  Validation and Masking. Lastly, the computational graph of the where clause can be visualized and
users can track the current value of the expression. In addition to the regular value semantics and
partial evaluation, this includes support for both Final and Follow semantics. Different shades of
green and red indicate final and non-final True and False values, respectively. The FollowMap at
each operation can also be inspected, allowing for a detailed analysis of the current state of the
computational graph. This can be helpful when developing new LMQL operators, as it allows for a
quick and easy debugging of the underlying semantics.
