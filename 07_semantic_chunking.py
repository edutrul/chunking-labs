"""Group nearby sentences using an embedding model."""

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

# Task: try a similarity window of 3. Check where the boundary moves.
boundaries = [chunk.end_index for chunk in chunks[:-1]]
topic_switch = text.index("Passenger trains")
assert "".join(chunk.text for chunk in chunks) == text
print(f"Boundaries with similarity window {similarity_window}: {boundaries}")
print(f"Topic switch at {topic_switch} | split here: {topic_switch in boundaries}")
