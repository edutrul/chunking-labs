"""Attribute playground for TokenChunker as a sliding window, companion to
04_sliding_window_chunking.py.

Change one knob at a time and rerun to see its isolated effect:
  tokenizer     -> how tokens are counted ("character" by default).
  window_size   -> chunk_size: how many tokens each window holds.
  overlap       -> chunk_overlap: how many tokens repeat in the next window.
                   Each window advances (window_size - overlap) tokens, so a
                   bigger overlap moves the window a shorter distance.
"""

from chonkie import TokenChunker

text = "ABCDEFGHIJKL"

tokenizer = "character"
window_size = 4
overlap = 0

chunker = TokenChunker(
    tokenizer=tokenizer,
    chunk_size=window_size,
    chunk_overlap=overlap,
)

for chunk in chunker(text):
    print(f"Start {chunk.start_index} | {chunk.text}")
