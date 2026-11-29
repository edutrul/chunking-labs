"""Attribute playground for the SentenceChunker behind 10_hierarchical_chunking.py.

The original lab's TODO is solved here (children are generated) so you can
freely explore how SentenceChunker's knobs change the parent/child split,
without that being blocked on writing the loop yourself first.

Change one knob at a time and rerun to see its isolated effect:
  chunk_size                   -> target characters per child chunk.
  chunk_overlap                -> characters repeated at the start of the
                                   next child.
  min_sentences_per_chunk      -> floor on sentences per child.
  min_characters_per_sentence  -> a split shorter than this fuses onto the
                                   neighboring sentence.
  delim / include_delim        -> same sentence-splitting knobs as lab 2.
"""

from chonkie import SentenceChunker

text = (
    "The garden gate is open. The roses are in bloom.\n\n"
    "The kitchen oven is hot. The bread is almost ready."
)

chunk_size = 32
chunk_overlap = 0
min_sentences_per_chunk = 1
min_characters_per_sentence = 12
delim = [". ", "! ", "? ", "\n"]
include_delim = "prev"

sentence_chunker = SentenceChunker(
    tokenizer="character",
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
    min_sentences_per_chunk=min_sentences_per_chunk,
    min_characters_per_sentence=min_characters_per_sentence,
    delim=delim,
    include_delim=include_delim,
)

parents = {}
for parent_id, paragraph in enumerate(text.split("\n\n"), start=1):
    parents[parent_id] = paragraph

children = []
for parent_id, paragraph in parents.items():
    for sentence_chunk in sentence_chunker(paragraph):
        children.append({"parent_id": parent_id, "text": sentence_chunk.text})

for child in children:
    parent_text = parents[child["parent_id"]]
    print(f"Child: {child['text']!r} | Parent context: {parent_text!r}")
