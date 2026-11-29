"""Practice a decide, run, inspect, and retry loop with two Chonkie tools.

Agentic chunking treats chunking as a sequence of tool calls guided by
feedback, rather than one fixed method. Here, choose_next_tool stands in for
that decision step: it looks at the previous tool and the longest chunk
produced so far, then picks the next action from "sentence", "fixed", or
"accept". The TODO asks you to make it switch to the fixed tool when the
sentence tool leaves a chunk longer than size_limit, instead of accepting
right away.

The "sentence" tool finds boundaries by scanning for delimiter substrings
like ". " (verified in chonkie/chunker/sentence.py), so a sentence with no
such delimiter inside it, like the long one below, cannot be split by it at
all — only the "fixed" tool, which cuts at an exact character count, can
bring it under size_limit.
"""

from chonkie import SentenceChunker, TokenChunker

size_limit = 32
samples = [
    "The garden gate is open. The roses are in bloom.",
    "The librarian opens the wooden library door before breakfast.",
]
tools = {
    "sentence": SentenceChunker(tokenizer="character", chunk_size=size_limit),
    "fixed": TokenChunker(tokenizer="character", chunk_size=size_limit),
}


def choose_next_tool(previous_tool, longest_chunk):
    """A Python stand-in for the decision a model could make from tool feedback."""
    if previous_tool is None:
        return "sentence"

    # TODO: after the sentence tool, choose the fixed tool if a chunk is too long.
    return "accept"


def chunk_with_feedback(text):
    chunks = []
    history = []
    previous_tool = None
    longest_chunk = 0

    # Allow an initial attempt, one retry, and a final acceptance decision.
    for _ in range(3):
        action = choose_next_tool(previous_tool, longest_chunk)
        if action == "accept":
            return chunks, history

        chunks = tools[action](text)
        longest_chunk = max(chunk.token_count for chunk in chunks)
        history.append(action)
        previous_tool = action
        print(f"{action} tool | longest chunk: {longest_chunk} characters")

    raise RuntimeError("The decision loop ran out of attempts.")


for text, expected_history in zip(samples, [["sentence"], ["sentence", "fixed"]]):
    print(f"Input: {text}")
    chunks, history = chunk_with_feedback(text)
    assert "".join(chunk.text for chunk in chunks) == text
    if history == expected_history and all(chunk.token_count <= size_limit for chunk in chunks):
        print("Check passed. The accepted chunks fit the limit.")
    else:
        print("Try again. The long sentence should trigger a tool change before acceptance.")
