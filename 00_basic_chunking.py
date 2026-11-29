"""Group complete sentences into chunks using a target character count.

SentenceChunker uses the character tokenizer by default: spaces and punctuation
count too. chunk_size controls how many characters it tries to group together;
it does not split a sentence just to make it fit that target.

It finds where one sentence ends by scanning for a fixed list of delimiter
substrings, by default [". ", "! ", "? ", "\\n"] (chonkie/chunker/sentence.py)
— plain string matching, not grammar-aware sentence detection. The delimiter
stays attached to the sentence before it, which is why each printed chunk
below ends with its period and trailing space.

For this sample, the first sentence has 26 characters (including its trailing
space) and the second has 24. Try these sizes and compare the output:
  10 -> two chunks: each sentence stays whole even though it exceeds the target.
  30 -> two chunks: each sentence fits, but together they exceed the target.
  50 -> one chunk: both sentences fit together in exactly 50 characters.
"""

from chonkie import SentenceChunker

text = "Sunday hours end at four. The drop box stays open."
chunker = SentenceChunker(chunk_size=50)
print([chunk.text for chunk in chunker(text)])
