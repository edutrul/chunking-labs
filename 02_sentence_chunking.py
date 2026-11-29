"""Group whole sentences into chunks using Chonkie."""

from chonkie import SentenceChunker

text = "The garden gate is open. The roses are in bloom. The kitchen smells of bread."
chunk_size = 32
chunker = SentenceChunker(tokenizer="character", chunk_size=chunk_size)
chunks = chunker(text)

for chunk in chunks:
    print(f"{chunk.token_count} characters | {chunk.text!r}")

# Task: try a size of 55. Look at which sentences now fit in the same chunk.
assert "".join(chunk.text for chunk in chunks) == text
assert all(chunk.text.rstrip().endswith(".") for chunk in chunks)
assert all(chunk.token_count <= chunk_size for chunk in chunks)
print("Check passed. The text is intact and every chunk ends at a sentence boundary.")
