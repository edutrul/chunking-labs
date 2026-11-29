"""Write one self-contained fact per chunk and keep its source sentence."""

source = {
    1: "The Oak Library opened in 1998 and has two reading rooms.",
    2: "It closes at 6 p.m. on Sundays.",
}
for sentence_id, sentence in source.items():
    print(f"Source {sentence_id}: {sentence}")

propositions = [
    # TODO: add three dictionaries. Give each a "source_id" and a "text" key.
    # Write one fact per entry and replace pronouns with the name they refer to.
]

for item in propositions:
    print(f"From sentence {item['source_id']}: {item['text']}")

if len(propositions) == 3:
    assert sorted(item["source_id"] for item in propositions) == [1, 1, 2]
    assert len({item["text"].strip() for item in propositions}) == 3
    assert all(item["text"].startswith("The Oak Library ") for item in propositions)
    print("Format check passed. Verify the facts against the two source sentences.")
else:
    print("Aim for three standalone facts with their source IDs.")
