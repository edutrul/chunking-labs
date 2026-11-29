"""Group whole sentences into chunks using Chonkie's SentenceChunker.

Like TokenChunker, this uses the character tokenizer by default, so
chunk_size counts characters. SentenceChunker never splits a sentence to
make it fit; it only decides which complete sentences travel together in
the same chunk.

A "sentence" here is found by scanning for a fixed list of delimiter
substrings, by default [". ", "! ", "? ", "\\n"] (verified in
chonkie/chunker/sentence.py) — plain string matching, not grammar-aware
sentence detection. That is a heuristic, not true NLP: text like "Mr. Smith
left." would get wrongly split after "Mr." too, since that is also a period
followed by a space. This sample avoids that case, so it has no effect here.

For this sample (three sentences totaling 77 characters: 25 + 24 + 28), try
these sizes and compare the output:
  32 -> three chunks: each sentence is too long to pair with its neighbor.
  55 -> two chunks: the first two sentences (49 characters) now fit together.
"""

from chonkie import SentenceChunker

text = "The garden gate is open. The roses are in bloom. The kitchen smells of bread."
chunk_size = 32
chunker = SentenceChunker(tokenizer="character", chunk_size=chunk_size)
chunks = chunker(text)

for chunk in chunks:
    print(f"{chunk.token_count} characters | {chunk.text!r}")

assert "".join(chunk.text for chunk in chunks) == text
assert all(chunk.text.rstrip().endswith(".") for chunk in chunks)
assert all(chunk.token_count <= chunk_size for chunk in chunks)
print("Check passed. The text is intact and every chunk ends at a sentence boundary.")
