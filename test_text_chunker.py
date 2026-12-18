
# Phase 3 - Task 4: Test Text Chunking

from app.rag.document_loader import load_documents
from app.rag.text_cleaner import clean_documents
from app.rag.text_chunker import chunk_documents

# Load and clean documents
documents = load_documents("app/knowledge_base/documents")
cleaned_documents = clean_documents(documents)

# Generate chunks
chunks = chunk_documents(cleaned_documents)

print("Original documents:", len(documents))
print("Cleaned documents:", len(cleaned_documents))
print("Generated chunks:", len(chunks))

for chunk in chunks:
    print(f"\nChunk Index: {chunk.metadata['chunk_index']}")
    print("Source:", chunk.metadata["source"])
    print("Chunk Length:", len(chunk.page_content))
    print("Content:")
    print(chunk.page_content)
    print("-" * 60)
