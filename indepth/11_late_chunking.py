"""Attribute playground for LateChunker, companion to 11_late_chunking.py.

Requires the same install as the original lab:
  .venv/bin/python -m pip install "chonkie[st]==1.7.0"

LateChunker is a RecursiveChunker subclass (lab 5), so it takes the same
boundary knobs, plus its own embedding model. Change one knob at a time and
rerun to see its isolated effect:
  embedding_model            -> which transformer model embeds the full
                                 document's tokens before pooling them into
                                 each chunk's vector.
  chunk_size                 -> target tokens per chunk, used by the
                                 RecursiveChunker boundary logic underneath.
  min_characters_per_chunk   -> floor on a chunk's size; a piece shorter than
                                 this is not split further.
  rules                      -> the RecursiveRules hierarchy for boundaries
                                 (None uses the five-level default — see lab
                                 5's playground for a custom example).
"""

from importlib.util import find_spec

import numpy as np
from chonkie import LateChunker

text = (
    "The city library lends books and offers a quiet room for studying.\n\n"
    "It also stays open late on Thursdays to welcome evening visitors."
)

if find_spec("sentence_transformers") is None:
    raise SystemExit('Run .venv/bin/python -m pip install "chonkie[st]==1.7.0".')

embedding_model = "nomic-ai/modernbert-embed-base"
chunk_size = 18
min_characters_per_chunk = 1
rules = None

chunker = LateChunker(
    embedding_model=embedding_model,
    chunk_size=chunk_size,
    min_characters_per_chunk=min_characters_per_chunk,
    **({"rules": rules} if rules is not None else {}),
)

for chunk in chunker(text):
    vector = np.asarray(chunk.embedding)
    print(f"{chunk.text!r} | vector shape: {vector.shape}")
