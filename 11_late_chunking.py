"""Compare chunk embeddings produced with and without the surrounding document.

Verified in chonkie/chunker/late.py: LateChunker is a RecursiveChunker
subclass, so it decides chunk boundaries with that same
paragraph/sentence/punctuation/word hierarchy (lab 5) before doing anything
with embeddings. Only after that does it embed the full document's tokens
with a transformer model, so each token's vector reflects its context, then
pool (mean) the token vectors that fall inside each chunk's boundaries.
This differs from embedding each chunk's text in isolation, which never
sees the rest of the document.

This two-sentence, two-paragraph sample lets you compare both approaches
directly. The TODO at the bottom asks you to re-embed just the second
chunk's text alone and compare its vector to the one produced with the full
document present.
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

chunker = LateChunker(
    embedding_model="nomic-ai/modernbert-embed-base",
    chunk_size=18,
    min_characters_per_chunk=1,
)
chunks = chunker(text)

for chunk in chunks:
    vector = np.asarray(chunk.embedding)
    print(f"{chunk.text!r} | vector shape: {vector.shape}")
    assert vector.ndim == 1 and vector.size > 0 and np.isfinite(vector).all()

assert len(chunks) >= 2
assert "".join(chunk.text for chunk in chunks) == text

# TODO: select the chunk that starts with "It also". Pass only its exact text to
# the same chunker to get an isolated embedding. Compare the two vectors.
# Check that their shapes match and use np.allclose to see whether they differ.
