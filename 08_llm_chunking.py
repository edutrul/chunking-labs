"""Compare a RecursiveChunker baseline with LLM-proposed chunk boundaries.

SlumberChunker asks a language model (a "genie") to judge where one chunk
should end and the next begin, instead of relying on a fixed rule. It still
respects candidate_size and chunk_size as limits on how far it looks and how
large a chunk may grow, but the model decides the actual split point.

This sample changes topic twice, from basil to trains to baking. Without
--live, the script falls back to the same RecursiveChunker baseline as
lab 5. Run `.venv/bin/python 08_llm_chunking.py --live` with OPENAI_API_KEY
and CHUNKING_LABS_LLM_MODEL set to compare its boundaries against the
baseline's.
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
chunk_size = 120

if "--live" in sys.argv:
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("CHUNKING_LABS_LLM_MODEL")
    if not api_key or not model:
        raise SystemExit("Set OPENAI_API_KEY and CHUNKING_LABS_LLM_MODEL before running live.")

    genie = OpenAIGenie(model=model, api_key=api_key)
    chunker = SlumberChunker(
        genie=genie,
        tokenizer="character",
        chunk_size=chunk_size,
        candidate_size=48,
        min_characters_per_chunk=1,
        verbose=False,
    )
else:
    print("Recursive baseline. See the README to run the LLM comparison.")
    chunker = RecursiveChunker(
        tokenizer="character",
        chunk_size=chunk_size,
        min_characters_per_chunk=1,
    )

chunks = chunker(text)

for chunk in chunks:
    print(f"End at {chunk.end_index} | {chunk.text!r}")

assert "".join(chunk.text for chunk in chunks) == text
assert all(0 < chunk.token_count <= chunk_size for chunk in chunks)
print("Check passed. The chunks preserve the source and fit the size limit.")
