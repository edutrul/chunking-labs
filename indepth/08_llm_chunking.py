"""Attribute playground for SlumberChunker, companion to 08_llm_chunking.py.

Requires the same setup as the original lab:
  .venv/bin/python indepth/08_llm_chunking.py --live
with OPENAI_API_KEY and CHUNKING_LABS_LLM_MODEL set. Without --live, this
falls back to the RecursiveChunker baseline so you can still try its knobs
without an API key.

Change one knob at a time and rerun to see its isolated effect:
  tokenizer                  -> how tokens are counted ("character" by default).
  chunk_size                 -> tokens worth of candidates grouped into one
                                 block of context sent to the model at once.
  candidate_size              -> max tokens per candidate passage produced by
                                 the RecursiveChunker pre-split, before the
                                 model ever sees them.
  min_characters_per_chunk   -> floor on a final chunk's size.
  rules                      -> the RecursiveRules hierarchy used for the
                                 candidate pre-split (None uses the five-level
                                 default — see lab 5's playground).
  extract_mode                -> how the model's boundary answer is parsed:
                                 "text", "json", or "auto".
  max_retries                 -> how many times a bad/unparseable model
                                 response is retried before giving up.
  verbose                     -> print SlumberChunker's own progress logs.
"""

import os
import sys

from chonkie import RecursiveChunker, SlumberChunker
from chonkie.genie import OpenAIGenie

text = (
    "Basil grows best in warm soil. Pinch basil leaves to encourage new growth. "
    "Passenger trains link the two cities. Tickets can be booked online. "
    "To bake bread, give the dough time to rise. Preheat the oven before baking."
)

tokenizer = "character"
chunk_size = 120
candidate_size = 48
min_characters_per_chunk = 1
rules = None
extract_mode = "auto"
max_retries = 3
verbose = False

if "--live" in sys.argv:
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("CHUNKING_LABS_LLM_MODEL")
    if not api_key or not model:
        raise SystemExit("Set OPENAI_API_KEY and CHUNKING_LABS_LLM_MODEL before running live.")

    genie = OpenAIGenie(model=model, api_key=api_key)
    chunker = SlumberChunker(
        genie=genie,
        tokenizer=tokenizer,
        chunk_size=chunk_size,
        candidate_size=candidate_size,
        min_characters_per_chunk=min_characters_per_chunk,
        extract_mode=extract_mode,
        max_retries=max_retries,
        verbose=verbose,
        **({"rules": rules} if rules is not None else {}),
    )
else:
    print("Recursive baseline (no API key needed). Add --live to use SlumberChunker itself.")
    chunker = RecursiveChunker(
        tokenizer=tokenizer,
        chunk_size=chunk_size,
        min_characters_per_chunk=min_characters_per_chunk,
        **({"rules": rules} if rules is not None else {}),
    )

for chunk in chunker(text):
    print(f"End at {chunk.end_index} | {chunk.text!r}")
