"""Split text using Chonkie's RecursiveChunker, broad break points first.

Its default rules (verified in chonkie/types/recursive.py) define five
levels, each tried only when the piece from the level before is still too
long: paragraph breaks ("\\n\\n", "\\r\\n", "\\n", "\\r"), sentence breaks
(". ", "! ", "? "), punctuation pauses (quotes, brackets, colons, commas,
dashes, "...", and similar), word breaks (whitespace), and finally a raw
character split as a last resort. It never drops to a finer level than it
needs to.

For this 96-character sample (two sentences, a blank line, two more
sentences), try these sizes and compare the output:
  56 -> two chunks, split only at the paragraph break (the blank line).
  36 -> four chunks, now also split at sentence boundaries.
  18 -> seven chunks, now also split between words.
This sample has no quotes, commas, or other pause punctuation, so these
three runs never reach the punctuation-pause level.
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
