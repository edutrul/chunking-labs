"""Attribute playground for RecursiveChunker, companion to 05_recursive_chunking.py.

Change one knob at a time and rerun to see its isolated effect:
  tokenizer                 -> how tokens are counted ("character" by default).
  chunk_size                -> target tokens per chunk; a level is only tried
                                when the piece from the level before is still
                                too long.
  min_characters_per_chunk  -> a piece shorter than this is not split further,
                                even if a finer level is still available.
  rules                     -> the ordered list of levels it tries, each with
                                its own delimiters (see the custom_rules
                                example below). The default is five levels:
                                paragraph breaks, sentence breaks, punctuation
                                pauses, word breaks, then a raw character split.
"""

from chonkie import RecursiveChunker
from chonkie.types import RecursiveLevel, RecursiveRules

text = (
    "Basil grows well in warm weather. Mint spreads fast.\n\n"
    "Bread needs time to rise. The oven is hot."
)

tokenizer = "character"
chunk_size = 56
min_characters_per_chunk = 1

# Leave as None to use the five-level default. Swap in custom_rules to try a
# narrower hierarchy — here, only sentence breaks, then a word-level fallback.
custom_rules = RecursiveRules(
    levels=[
        RecursiveLevel(delimiters=[". ", "! ", "? "]),
        RecursiveLevel(delimiters=None, whitespace=True),
    ]
)
rules = None  # try: rules = custom_rules

chunker = RecursiveChunker(
    tokenizer=tokenizer,
    chunk_size=chunk_size,
    min_characters_per_chunk=min_characters_per_chunk,
    **({"rules": rules} if rules is not None else {}),
)

for chunk in chunker(text):
    print(f"{chunk.token_count} characters | {chunk.text!r}")
