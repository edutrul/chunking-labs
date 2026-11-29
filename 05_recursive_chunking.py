"""Try broad break points first, then finer ones for long chunks."""

from chonkie import RecursiveChunker

text = (
    "Basil grows well in warm weather. Mint spreads fast.\n\n"
    "Bread needs time to rise. The oven is hot."
)
chunk_size = 56
chunker = RecursiveChunker(
    tokenizer="character",
    chunk_size=chunk_size,
    min_characters_per_chunk=1,
)
chunks = chunker(text)

for chunk in chunks:
    print(f"{chunk.token_count} characters | {chunk.text!r}")

# Task: run again at 36, then at 18. Look for paragraph, sentence, and word breaks.
assert "".join(chunk.text for chunk in chunks) == text
assert all(0 < chunk.token_count <= chunk_size for chunk in chunks)
print(f"Check passed. {len(chunks)} chunks preserve the text and fit the size limit.")
