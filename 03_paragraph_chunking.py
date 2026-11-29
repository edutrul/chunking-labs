"""Group each paragraph's lines into a single chunk using plain Python.

A paragraph chunker does not use a model or a character count; it splits on
a structural cue already in the text. Here, a blank line is that cue: two
paragraphs are separated by an empty line, while the lines inside one
paragraph are separated by a single newline.

The starter code below splits every line into its own piece, which breaks
each paragraph apart. The TODO asks you to split on blank lines instead, so
each paragraph's lines stay together as one chunk.
"""

text = """The garden gate is open.
The roses are in bloom.

The kitchen is warm.
Bread is in the oven.

The library is quiet.
One window is open."""

# TODO: replace this line-based split with a split at the blank lines.
paragraphs = text.splitlines()

for number, paragraph in enumerate(paragraphs, start=1):
    print(f"{number}. {paragraph!r}")

if len(paragraphs) == 3 and "\n\n".join(paragraphs) == text:
    print("Check passed. All three paragraphs are intact.")
else:
    print("Try again. Aim for three chunks, each with both lines of its paragraph.")
