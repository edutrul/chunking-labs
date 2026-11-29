"""Split text using Chonkie's RecursiveChunker, broad break points first.

RecursiveChunker tries paragraph breaks, then sentence breaks, then word
breaks, falling back to a finer level only when a piece still exceeds
chunk_size. It never splits inside a word unless nothing smaller fits.

For this 96-character sample (two sentences, a blank line, two more
sentences), try these sizes and compare the output:
  56 -> two chunks, split only at the paragraph break (the blank line).
  36 -> four chunks, now also split at sentence boundaries.
  18 -> seven chunks, now also split between words.
"""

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

assert "".join(chunk.text for chunk in chunks) == text
assert all(0 < chunk.token_count <= chunk_size for chunk in chunks)
print(f"Check passed. {len(chunks)} chunks preserve the text and fit the size limit.")
