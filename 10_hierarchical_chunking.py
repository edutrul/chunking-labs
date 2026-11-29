"""Store broad parent chunks and link each smaller child chunk to its parent.

Hierarchical chunking keeps two levels at once: a large parent chunk that
holds context, and smaller child chunks, indexed and searched directly, that
each carry a reference back to their parent. Here, every paragraph is a
parent identified by parent_id, and SentenceChunker will produce two child
sentences per paragraph.

The TODO asks you to call sentence_chunker on each parent's paragraph and
store every resulting sentence as a dictionary with "parent_id" and "text"
keys, so a child's full paragraph can be recovered through its parent_id.

SentenceChunker finds each sentence boundary by scanning for a delimiter
substring like ". " (verified in chonkie/chunker/sentence.py), which is why
each paragraph below splits cleanly into exactly two children.
"""

from chonkie import SentenceChunker

text = (
    "The garden gate is open. The roses are in bloom.\n\n"
    "The kitchen oven is hot. The bread is almost ready."
)
sentence_chunker = SentenceChunker(tokenizer="character", chunk_size=32)

parents = {}
for parent_id, paragraph in enumerate(text.split("\n\n"), start=1):
    parents[parent_id] = paragraph

children = []
# TODO: for each parent, call sentence_chunker on its paragraph.
# Store each child as a dictionary with "parent_id" and "text" keys.

for child in children:
    parent_text = parents[child["parent_id"]]
    print(f"Child: {child['text']!r} | Parent context: {parent_text!r}")

if len(children) == 4:
    for parent_id, paragraph in parents.items():
        child_texts = [child["text"] for child in children if child["parent_id"] == parent_id]
        assert len(child_texts) == 2
        assert "".join(child_texts) == paragraph
    print("Check passed. Both parents can be recovered from their child links.")
else:
    print("Aim for four children, two linked to each parent.")
