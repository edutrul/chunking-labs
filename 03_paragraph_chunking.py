"""Keep the lines of each paragraph together using plain Python."""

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
