"""Attribute playground for TokenChunker, companion to 01_token_chunking.py.

TokenChunker only has three constructor knobs. Change one at a time and
rerun to see its isolated effect:
  tokenizer     -> "character" counts every character as one token (the
                   labs' default); a real tokenizer name groups characters
                   differently, so the same chunk_size produces different
                   splits.
  chunk_size    -> target token count per chunk.
  chunk_overlap -> tokens repeated at the start of the next chunk; an int is
                   an exact count, a float like 0.5 is a fraction of
                   chunk_size (see chonkie/chunker/token.py).
"""

from chonkie import TokenChunker

text = (
    "Chunking splits a document into smaller pieces. "
    "A search system can retrieve the pieces relevant to a question. "
    "Small chunks contain less context. Large chunks contain more context."
)

tokenizer = "character"
chunk_size = 60
chunk_overlap = 0

chunker = TokenChunker(
    tokenizer=tokenizer,
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
)

for chunk in chunker(text):
    print(f"{chunk.token_count} tokens | {chunk.text!r}")
