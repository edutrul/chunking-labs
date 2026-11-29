"""Slide a fixed-size window over text, reusing part of the previous window.

TokenChunker's chunk_overlap controls how many characters a window repeats
from the one before it: each window advances chunk_size - overlap
characters (verified in chonkie/chunker/token.py:
range(0, len(tokens), chunk_size - chunk_overlap)), so a bigger overlap
moves the window a shorter distance.

For this 12-character sample, try an overlap of 2 and compare the output:
  0 -> three windows of 4, each starting right where the last one ended.
  2 -> five windows of 4, each advancing only 2 characters: ABCD, CDEF,
       EFGH, GHIJ, IJKL.
"""

from chonkie import TokenChunker

text = "ABCDEFGHIJKL"
window_size = 4
overlap = 0
chunker = TokenChunker(
    tokenizer="character",
    chunk_size=window_size,
    chunk_overlap=overlap,
)
chunks = chunker(text)

for chunk in chunks:
    print(f"Start {chunk.start_index} | {chunk.text}")

if overlap == 2:
    for previous, current in zip(chunks, chunks[1:]):
        assert previous.text[-overlap:] == current.text[:overlap]
        assert current.start_index - previous.start_index == window_size - overlap
    assert len(chunks) == 5 and chunks[-1].end_index == len(text)
    print("Check passed. Neighboring windows share two characters.")
else:
    print("This is the zero-overlap baseline. Try the task to check sliding windows.")
