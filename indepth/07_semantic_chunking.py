"""Attribute playground for SemanticChunker, companion to 07_semantic_chunking.py.

Requires the same install as the original lab:
  .venv/bin/python -m pip install "chonkie[semantic]==1.7.0"

Change one knob at a time and rerun to see its isolated effect:
  embedding_model               -> which model turns sentences into vectors.
  threshold                     -> how deep a similarity dip must be to count
                                     as a boundary; lower splits more often.
  chunk_size                    -> a hard cap in tokens that can still force a
                                     split even without a similarity dip.
  similarity_window             -> how many preceding sentences are embedded
                                     together before comparing to the next one.
  min_sentences_per_chunk       -> floor on sentences per chunk.
  min_characters_per_sentence   -> a split shorter than this fuses onto its
                                     neighbor before any embedding happens.
  delim / include_delim         -> same sentence-splitting knobs as
                                     SentenceChunker (lab 2).
  skip_window                   -> how many boundary candidates near a chosen
                                     split are skipped before considering the
                                     next one.
  filter_window / filter_polyorder / filter_tolerance
                                 -> control the Savitzky-Golay smoothing
                                     applied to the similarity curve before
                                     picking local minima as boundaries.
"""

from importlib.util import find_spec

from chonkie import SemanticChunker

text = (
    "Basil grows best in warm soil. "
    "Basil seedlings need steady moisture. "
    "Pinching basil leaves encourages new growth. "
    "Fresh basil can be picked throughout summer. "
    "Passenger trains run between the cities. "
    "The morning train departs from platform two. "
    "Passengers can buy train tickets online. "
    "The railway adds more trains on weekends."
)

if find_spec("model2vec") is None:
    raise SystemExit('Run .venv/bin/python -m pip install "chonkie[semantic]==1.7.0".')

embedding_model = "minishlab/potion-base-32M"
threshold = 0.8
chunk_size = 2048
similarity_window = 1
min_sentences_per_chunk = 1
min_characters_per_sentence = 24
delim = [". ", "! ", "? ", "\n"]
include_delim = "prev"
skip_window = 0
filter_window = 5
filter_polyorder = 3
filter_tolerance = 0.2

chunker = SemanticChunker(
    embedding_model=embedding_model,
    threshold=threshold,
    chunk_size=chunk_size,
    similarity_window=similarity_window,
    min_sentences_per_chunk=min_sentences_per_chunk,
    min_characters_per_sentence=min_characters_per_sentence,
    delim=delim,
    include_delim=include_delim,
    skip_window=skip_window,
    filter_window=filter_window,
    filter_polyorder=filter_polyorder,
    filter_tolerance=filter_tolerance,
)

for number, chunk in enumerate(chunker(text), start=1):
    print(f"{number}. {chunk.text!r}")
