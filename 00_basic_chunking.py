from chonkie import SentenceChunker
text = "Sunday hours end at four. The drop box stays open."
chunker = SentenceChunker(chunk_size=30)
print([chunk.text for chunk in chunker(text)])
