"""First exercise: see where fixed-size chunks split a short text."""

from chonkie import TokenChunker

text = (
    "Chunking splits a document into smaller pieces. "
    "A search system can retrieve the pieces relevant to a question. "
    "Small chunks contain less context. Large chunks contain more context."
)

# The character tokenizer counts each character, including spaces, as one token.
# This is a learning simplification. Language models use different tokenizers.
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

# Task: predict what will change, then try chunk_size = 100 and compare the runs.
assert "".join(chunk.text for chunk in chunks) == text
assert all(0 < chunk.token_count <= chunk_size for chunk in chunks)
assert all(chunk.token_count == chunk_size for chunk in chunks[:-1])
print("Check passed. The chunks fit the size limit and rebuild the original text.")
