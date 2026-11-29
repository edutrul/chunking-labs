"""Split a short passage into fixed-size chunks using Chonkie's TokenChunker.

TokenChunker's character tokenizer counts every character, including spaces
and punctuation, as one token: its tokenize() just returns list(text)
(verified in chonkie/tokenizer.py). This is a learning simplification; real
language model tokenizers group characters differently. chunk_overlap=0
means each chunk starts exactly where the previous one ended, so a split can
land in the middle of a word.

For this sample (181 characters total), try these sizes and compare the output:
  60  -> four chunks: three full chunks of 60 characters and a final chunk of 1.
  100 -> two chunks: 100 characters, then the remaining 81.
"""

from chonkie import TokenChunker

text = (
    "Chunking splits a document into smaller pieces. "
    "A search system can retrieve the pieces relevant to a question. "
    "Small chunks contain less context. Large chunks contain more context."
)

chunk_size = 60
chunker = TokenChunker(tokenizer="character", chunk_size=chunk_size, chunk_overlap=0)
chunks = chunker(text)

print(f"Original text ({len(text)} characters):\n{text}\n")
print(f"Chunk size: {chunk_size} characters\n")

for number, chunk in enumerate(chunks, start=1):
    print(f"Chunk {number} | token count: {chunk.token_count}")
    # repr() makes spaces at the boundaries visible.
    print(repr(chunk.text))
    print()

assert "".join(chunk.text for chunk in chunks) == text
assert all(0 < chunk.token_count <= chunk_size for chunk in chunks)
assert all(chunk.token_count == chunk_size for chunk in chunks[:-1])
print("Check passed. The chunks fit the size limit and rebuild the original text.")
