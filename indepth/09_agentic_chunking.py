"""Attribute playground for the two tools behind 09_agentic_chunking.py's
decide/run/inspect loop: SentenceChunker and TokenChunker.

The original lab's lesson is the decision loop itself, so that part isn't
reproduced here. This file isolates the two tools it chooses between, so you
can see how each one's own knobs change what "longest chunk" the loop would
see, independent of the decision logic.

Change one knob at a time and rerun to see its isolated effect:
  size_limit                      -> chunk_size passed to both tools.
  sentence_chunk_overlap          -> SentenceChunker's chunk_overlap.
  sentence_min_sentences          -> SentenceChunker's min_sentences_per_chunk.
  sentence_min_characters         -> SentenceChunker's min_characters_per_sentence.
  fixed_chunk_overlap              -> TokenChunker's chunk_overlap.
"""

from chonkie import SentenceChunker, TokenChunker

samples = [
    "The garden gate is open. The roses are in bloom.",
    "The librarian opens the wooden library door before breakfast.",
]

size_limit = 32
sentence_chunk_overlap = 0
sentence_min_sentences = 1
sentence_min_characters = 12
fixed_chunk_overlap = 0

tools = {
    "sentence": SentenceChunker(
        tokenizer="character",
        chunk_size=size_limit,
        chunk_overlap=sentence_chunk_overlap,
        min_sentences_per_chunk=sentence_min_sentences,
        min_characters_per_sentence=sentence_min_characters,
    ),
    "fixed": TokenChunker(
        tokenizer="character",
        chunk_size=size_limit,
        chunk_overlap=fixed_chunk_overlap,
    ),
}

for text in samples:
    print(f"Input: {text}")
    for name, tool in tools.items():
        chunks = tool(text)
        longest = max(chunk.token_count for chunk in chunks)
        print(f"  {name} tool | longest chunk: {longest} characters")
        for chunk in chunks:
            print(f"    {chunk.token_count} characters | {chunk.text!r}")
