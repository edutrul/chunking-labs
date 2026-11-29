# chonkie.chunker class hierarchy

Every chunker shares `BaseChunker`'s `__call__`/`chunk_batch` dispatch; each
subclass supplies its own `chunk()`.

```mermaid
classDiagram
    class BaseChunker {
      +chunk(text) list~Chunk~
      +__call__(text)
      +chunk_batch(texts)
    }
    class SentenceChunker
    class TokenChunker
    class RecursiveChunker
    class SemanticChunker
    class NeuralChunker
    class CodeChunker
    class TableChunker
    class FastChunker
    class TeraflopAIChunker
    class SlumberChunker
    class LateChunker

    BaseChunker <|-- SentenceChunker
    BaseChunker <|-- TokenChunker
    BaseChunker <|-- RecursiveChunker
    BaseChunker <|-- SemanticChunker
    BaseChunker <|-- NeuralChunker
    BaseChunker <|-- CodeChunker
    BaseChunker <|-- TableChunker
    BaseChunker <|-- FastChunker
    BaseChunker <|-- TeraflopAIChunker
    BaseChunker <|-- SlumberChunker
    RecursiveChunker <|-- LateChunker
```

`LateChunker` is the one exception — it extends `RecursiveChunker` directly
rather than `BaseChunker`, so it inherits `RecursiveChunker`'s own `chunk()`
logic in addition to the shared dispatch from the base class. Everything else
subclasses `BaseChunker` directly.
