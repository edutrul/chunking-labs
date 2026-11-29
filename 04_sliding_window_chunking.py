"""Reuse some text from the previous window using Chonkie."""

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

# Task: try an overlap of two characters. Predict how far each window moves.
if overlap == 2:
    for previous, current in zip(chunks, chunks[1:]):
        assert previous.text[-overlap:] == current.text[:overlap]
        assert current.start_index - previous.start_index == window_size - overlap
    assert len(chunks) == 5 and chunks[-1].end_index == len(text)
    print("Check passed. Neighboring windows share two characters.")
else:
    print("This is the zero-overlap baseline. Try the task to check sliding windows.")
