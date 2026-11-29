"""Group sentences by meaning using Chonkie's SemanticChunker.

An embedding model turns text into a vector; text about similar topics
produces similar vectors. Verified in chonkie/chunker/semantic.py, this
chunker does not just compare each sentence to its immediate neighbor: for
every sentence, it embeds a window of similarity_window sentences ending
just before it, embeds that next sentence on its own, and compares the two
vectors. That produces one similarity score per sentence position. It then
smooths that whole curve (a Savitzky-Golay filter) and splits at the dips
(local minima) that pass threshold, instead of at a fixed character count
or the single lowest-similarity point.

This sample switches topics partway through, from basil to trains. Compare
the boundaries with similarity_window set to 1 and then to 3, and check
which setting places a split right at that topic change.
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

similarity_window = 1
chunker = SemanticChunker(
    embedding_model="minishlab/potion-base-32M",
    similarity_window=similarity_window,
)
chunks = chunker(text)

for number, chunk in enumerate(chunks, start=1):
    print(f"{number}. {chunk.text!r}")

boundaries = [chunk.end_index for chunk in chunks[:-1]]
topic_switch = text.index("Passenger trains")
assert "".join(chunk.text for chunk in chunks) == text
print(f"Boundaries with similarity window {similarity_window}: {boundaries}")
print(f"Topic switch at {topic_switch} | split here: {topic_switch in boundaries}")
