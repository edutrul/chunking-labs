# Python chunking labs with Chonkie

A **chunk** is a piece of a larger text. Each numbered Python file contains a small
sample, instructions, and a way to check your work. Read the sample, run the starter,
make a prediction, then try the task. Lines marked `TODO` are yours to complete.

## PDF reference

[Chunking for RAG with Chonkie](docs/chunking-for-rag-with-chonkie.pdf) follows a
library question through retrieval. It includes a four-line Chonkie example, four
chunkers compared on the same text, the settings that matter, a retrieval checklist,
a guide for choosing a technique, and a reference to all 12 techniques with links to
each lab.

## Chunker class hierarchy

[Class diagram](docs/chunker-class-diagram.md) shows how every Chonkie chunker
shares `BaseChunker`'s `__call__`/`chunk_batch` dispatch, with each subclass
supplying its own `chunk()`.

## Run a file in VS Code

Open this folder in VS Code. In the Command Palette, use **Python: Select Interpreter**
to choose `.venv/bin/python` if VS Code asks. Open a numbered file and use
**Run Python File in Terminal**, or use **Terminal → New Terminal** and run it explicitly.

```bash
.venv/bin/python 01_token_chunking.py
```

Chonkie 1.7.0 was installed and exercise 1 was run successfully in this folder's
Python 3.14 virtual environment. To reinstall the base dependencies, run
`.venv/bin/python -m pip install -r requirements.txt`. [Chonkie OSS Quick Start](https://docs.chonkie.ai/oss/quick-start)

## Basic

### 1. Fixed-size Chunking

[01_token_chunking.py](01_token_chunking.py) uses Chonkie's `TokenChunker` directly.
The sample is a short passage about chunking. With the character tokenizer, one
character, including a space or punctuation mark, counts as one token.

- **Task.** Run at size 60 and inspect the chunks. Predict how changing the size to
  100 will affect the number of chunks and where the first one ends. Change that
  value, save, and compare the output with your prediction.
- **Check.** Every chunk except the last fills the size limit. Putting all the chunk
  text back together must recreate the input. The script checks both properties.

### 2. Sentence-based Chunking

[02_sentence_chunking.py](02_sentence_chunking.py) uses Chonkie's `SentenceChunker`
directly on three short sentences.

- **Task.** Change the size from 32 to 55 and identify which sentences now share a chunk.
- **Check.** Compare both runs. Each chunk must end at a sentence boundary, fit the
  limit for this sample, and contribute its text in the original order.

### 3. Paragraph-based Chunking (no Chonkie)

[03_paragraph_chunking.py](03_paragraph_chunking.py) uses plain Python on three
two-line paragraphs.

- **Task.** Change the split so a blank line ends a paragraph. Keep the single
  newline between the two lines inside each paragraph.
- **Check.** The script expects three chunks that recreate the original text when
  joined with a blank line.

### 4. Sliding Window Chunking

[04_sliding_window_chunking.py](04_sliding_window_chunking.py) uses Chonkie's
`TokenChunker` directly on twelve letters.

- **Task.** Keep the window at four characters and set overlap to two. Predict how
  far each window will move before rerunning.
- **Check.** The script checks the shared text, the distance between starts, and
  whether the final chunk reaches the end.

## Intermediate

### 5. Recursive Chunking

[05_recursive_chunking.py](05_recursive_chunking.py) uses Chonkie's
`RecursiveChunker` directly on two short paragraphs. Its default rules try larger
breaks first and use finer breaks when a piece is too long.

- **Task.** Run with sizes 56, 36, and 18. Identify an example of a paragraph,
  sentence, and word boundary across the runs.
- **Check.** Each run checks the size limit and reconstructs the original text.
  Use the printed text to see which boundaries changed.

### 6. Document Structure-based Chunking (no Chonkie)

[06_document_structure_chunking.py](06_document_structure_chunking.py) uses plain
Python on a small Markdown document with two `##` headings.

- **Task.** Complete `split_sections` so each chunk stores a heading and its body.
  Keep both paragraphs in the first section together.
- **Check.** The script checks for two sections, their heading order, and the
  placement of the body text. The parser in this exercise handles this sample's
  flat heading structure.

## Advanced

### 7. Semantic Chunking

[07_semantic_chunking.py](07_semantic_chunking.py) uses Chonkie's `SemanticChunker`
with a local embedding model. The input starts with gardening and switches to trains.
An embedding represents text as numbers that can be compared for similarity.

- **Setup.** Run `.venv/bin/python -m pip install "chonkie[semantic]==1.7.0"`.
  The first model run downloads `minishlab/potion-base-32M` from Hugging Face.
- **Task.** Compare the boundaries with `similarity_window` set to 1 and 3. This
  changes how many sentences Chonkie considers when calculating similarity.
  Note which run places a split at the topic change.
- **Check.** The script verifies that the chunks recreate the text and prints
  the topic switch position alongside the actual split positions. [Semantic Chunker](https://docs.chonkie.ai/oss/chunkers/semantic-chunker)

### 8. LLM-based Chunking

[08_llm_chunking.py](08_llm_chunking.py) gives you a local `RecursiveChunker` baseline
and a Chonkie `SlumberChunker` comparison using a large language model (LLM).
The sample moves from gardening to trains to baking.

- **Setup for the live run.** Install `"chonkie[openai]==1.7.0"` using
  `.venv/bin/python -m pip install`. Set `OPENAI_API_KEY` and
  `CHUNKING_LABS_LLM_MODEL` in your terminal environment. Use a chat model available
  to your API account that supports structured output. The command
  `.venv/bin/python 08_llm_chunking.py --live` sends the sample text to OpenAI.
- **Task.** Compare the ends of the chunks in the baseline and live runs. Check
  which boundaries land where the topic changes.
- **Check.** Both runs verify text reconstruction and the size limit. Compare the
  printed boundaries by eye because model choices can vary. [Slumber Chunker](https://docs.chonkie.ai/oss/chunkers/slumber-chunker)

### 9. Agentic Chunking

[09_agentic_chunking.py](09_agentic_chunking.py) uses a custom Python feedback loop
with `SentenceChunker` and `TokenChunker` as tools. It starts with sentence chunking
and inspects the result before deciding whether to retry. A small Python decision
function stands in for a model choosing actions, so the lab runs without one.
For an LLM-driven version, replace that decision function with a model call
that selects from the same allowed actions while keeping the attempt limit.

- **Task.** Complete the decision rule so an overlong sentence triggers a retry
  with fixed-size chunking before the result is accepted.
- **Check.** The short sample uses one tool and the long sample uses both. The
  accepted chunks must fit the limit and reproduce the input.

### 10. Hierarchical Chunking

[10_hierarchical_chunking.py](10_hierarchical_chunking.py) uses custom Python to
store a parent-child hierarchy and Chonkie's `SentenceChunker` to create child
chunks. The two sample paragraphs are the parents.

- **Task.** Create children from each paragraph and store their parent IDs. Use
  a child's parent ID to retrieve the full paragraph.
- **Check.** Expect four children, two for each parent. Each pair must reconstruct
  its own paragraph in order.

## Specialized

### 11. Late Chunking

[11_late_chunking.py](11_late_chunking.py) uses Chonkie's `LateChunker` on a short
passage about a library. The model encodes the document's tokens with surrounding
context. Chonkie averages the token vectors that belong to each chunk.

- **Setup.** Run `.venv/bin/python -m pip install "chonkie[st]==1.7.0"`. The first
  model run downloads `nomic-ai/modernbert-embed-base` from Hugging Face.
- **Task.** Compare the vector for the chunk beginning with “It also” when embedded
  with the document and when embedded alone. Keep the text and model the same.
- **Check.** The script checks for finite, nonempty vectors and text reconstruction.
  For your comparison, verify that both vectors have the same shape and check
  whether their values differ. [Late Chunker](https://docs.chonkie.ai/oss/chunkers/late-chunker)

### 12. Proposition-based Chunking (no Chonkie)

[12_proposition_chunking.py](12_proposition_chunking.py) uses custom Python to store
standalone facts from two sentences. You write the facts by hand in this lab.
An automated version would need an extraction model or custom extraction rules
and a check against the source.

- **Task.** Write three one-fact chunks with their original sentence IDs. Resolve
  the pronoun so every fact makes sense on its own.
- **Check.** The script checks the count, sentence IDs, and format. Confirm by eye
  that each fact follows from its cited sentence and that all source facts are
  covered. [Dense X Retrieval paper](https://arxiv.org/abs/2312.06648)

## Going deeper

The numbered labs above are fixed, since they're the ones the PDF reference walks
through. [indepth/](indepth/) is a separate, un-numbered sandbox for practicing
further: one file per lab that uses a Chonkie chunker directly, each exposing
*every* constructor knob for that chunker as a named variable instead of just the
one or two the matching lab demonstrates. Change a knob, rerun, compare.

- [indepth/01_token_chunking.py](indepth/01_token_chunking.py) — every `TokenChunker` knob
- [indepth/02_sentence_chunking.py](indepth/02_sentence_chunking.py) — every `SentenceChunker` knob
- [indepth/04_sliding_window_chunking.py](indepth/04_sliding_window_chunking.py) — `TokenChunker` as a sliding window
- [indepth/05_recursive_chunking.py](indepth/05_recursive_chunking.py) — every `RecursiveChunker` knob, including custom `rules`
- [indepth/07_semantic_chunking.py](indepth/07_semantic_chunking.py) — every `SemanticChunker` knob
- [indepth/08_llm_chunking.py](indepth/08_llm_chunking.py) — every `SlumberChunker` knob (`--live`) and its `RecursiveChunker` baseline
- [indepth/09_agentic_chunking.py](indepth/09_agentic_chunking.py) — the `SentenceChunker`/`TokenChunker` tools in isolation from the decision loop
- [indepth/10_hierarchical_chunking.py](indepth/10_hierarchical_chunking.py) — every `SentenceChunker` knob inside the parent/child split
- [indepth/11_late_chunking.py](indepth/11_late_chunking.py) — every `LateChunker` knob

Labs 3, 6, and 12 use plain Python instead of a Chonkie chunker class, so there's
no constructor to explore further — they aren't included here. [00_basic_chunking.py](00_basic_chunking.py)
already serves this same purpose for `SentenceChunker` and isn't duplicated either.
