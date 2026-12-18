
# Phase 3 - Task 6: Test NumPy Vector Store

from app.rag.document_loader import load_documents
from app.rag.text_cleaner import clean_documents
from app.rag.text_chunker import chunk_documents
from app.rag.embedding_service import embed_documents, embed_query
from app.rag.vector_store import (
    save_vector_store,
    load_vector_store,
    similarity_search,
)

# Step 1: Load, clean and chunk documents
documents = load_documents("app/knowledge_base/documents")
cleaned_documents = clean_documents(documents)
chunks = chunk_documents(cleaned_documents)

# Step 2: Generate embeddings
texts = [chunk.page_content for chunk in chunks]
document_vectors = embed_documents(texts)

# Step 3: Save vectors and metadata
save_vector_store(chunks, document_vectors)

print("Vector store saved successfully!")

# Step 4: Load stored vectors
stored_vectors, stored_documents = load_vector_store()

print("Stored vector shape:", stored_vectors.shape)
print("Stored document count:", len(stored_documents))

# Step 5: Search using an employee query
query = "My laptop cannot connect to the office Wi-Fi."
query_vector = embed_query(query)

results = similarity_search(query_vector, top_k=2)

print("\nEmployee Query:", query)
print("\nRetrieved Results:")

for rank, (document, score) in enumerate(results, start=1):
    print(f"\nResult {rank}")
    print("Similarity Score:", round(score, 4))
    print("Source:", document.metadata["source"])
    print("Chunk Index:", document.metadata["chunk_index"])
    print("Content:")
    print(document.page_content)
    print("-" * 60)
