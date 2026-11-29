"""Split a Markdown document into sections at its "##" headings.

Document-structure chunking uses the document's own markup as the boundary,
not a character count or a model. Each "## " line starts a new section; the
heading becomes that chunk's metadata, and every line until the next
heading (including any blank lines) becomes its body.

The TODO below asks you to implement split_sections so it returns one
dictionary per heading, each with "heading" and "text" keys.
"""

document = """## Watering
Water the soil before it dries out.

Check small pots daily.

## Light
Keep basil near a sunny window."""


def split_sections(markdown):
    sections = []

    # TODO: loop over the lines. A line starting with "## " starts a section.
    # Keep its title and collect body lines until the next heading.
    # Add both sections, including the last one, as dictionaries with
    # "heading" and "text" keys. Keep blank lines inside a section's body.
    return sections


sections = split_sections(document)

for section in sections:
    print(section["heading"], repr(section["text"]))

if len(sections) == 2:
    assert [section["heading"] for section in sections] == ["Watering", "Light"]
    assert "Check small pots daily." in sections[0]["text"]
    assert "\n\n" in sections[0]["text"]
    assert "sunny window" not in sections[0]["text"]
    assert sections[1]["text"].strip() == "Keep basil near a sunny window."
    print("Check passed. The headings and their bodies stayed together.")
else:
    print("Aim for two sections, one per heading.")
