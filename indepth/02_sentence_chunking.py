"""Attribute playground for SentenceChunker, companion to 02_sentence_chunking.py.

Change one knob at a time and rerun to see its isolated effect:
  tokenizer                    -> how tokens are counted ("character" by default).
  chunk_size                   -> target tokens per chunk.
  chunk_overlap                -> tokens repeated at the start of the next chunk.
  min_sentences_per_chunk      -> floor on how many sentences a chunk must hold,
                                   even if that pushes it over chunk_size.
  min_characters_per_sentence  -> a split shorter than this fuses onto the
                                   neighboring sentence instead of standing alone
                                   (try it on a sample with an abbreviation like
                                   "Mr. Smith" to see a false split fuse away).
  delim                        -> substrings that mark a sentence ending.
  include_delim                -> "prev" keeps the delimiter on the sentence
                                   before it, "next" moves it onto the one after.
"""

from chonkie import SentenceChunker

text = "The garden gate is open. The roses are in bloom. The kitchen smells of bread."

tokenizer = "character"
chunk_size = 32
chunk_overlap = 0
min_sentences_per_chunk = 1
min_characters_per_sentence = 12
delim = [". ", "! ", "? ", "\n"]
include_delim = "prev"

chunker = SentenceChunker(
    tokenizer=tokenizer,
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
    min_sentences_per_chunk=min_sentences_per_chunk,
    min_characters_per_sentence=min_characters_per_sentence,
    delim=delim,
    include_delim=include_delim,
)

for chunk in chunker(text):
    print(f"{chunk.token_count} characters | {chunk.text!r}")
