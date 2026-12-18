
# Phase 3 - Task 5: Test Embedding Generation

from app.rag.document_loader import load_documents
from app.rag.text_cleaner import clean_documents
from app.rag.text_chunker import chunk_documents
from app.rag.embedding_service import embed_documents, embed_query

# Load, clean and chunk documents
documents = load_documents("app/knowledge_base/documents")
cleaned_documents = clean_documents(documents)
chunks = chunk_documents(cleaned_documents)

# Generate document embeddings
texts = [chunk.page_content for chunk in chunks]
document_vectors = embed_documents(texts)

print("Total chunks:", len(chunks))
print("Total document embeddings:", len(document_vectors))

if document_vectors:
    print("Document vector dimensions:", len(document_vectors[0]))

# Generate employee query embedding
query = "My laptop cannot connect to the office Wi-Fi."

query_vector = embed_query(query)

print("\nEmployee query:", query)
print("Query vector dimensions:", len(query_vector))

print("\nEmbedding generation successful!")
