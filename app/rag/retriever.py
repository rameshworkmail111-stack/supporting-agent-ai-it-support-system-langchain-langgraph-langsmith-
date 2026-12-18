
# Phase 3 - Task 9.1: Retriever with Relevance Filtering

from langchain_core.documents import Document

from app.rag.embedding_service import embed_query
from app.rag.vector_store import similarity_search


DEFAULT_MIN_SIMILARITY = 0.65


def retrieve_documents(
    query: str,
    top_k: int = 3,
    min_similarity: float = DEFAULT_MIN_SIMILARITY,
) -> list[Document]:
    """Retrieve relevant documents and filter weak matches."""

    if not query or not query.strip():
        raise ValueError("Employee query cannot be empty.")

    if not 0 <= min_similarity <= 1:
        raise ValueError("Minimum similarity must be between 0 and 1.")

    # Generate employee query embedding
    query_vector = embed_query(query.strip())

    # Search the vector store
    search_results = similarity_search(
        query_embedding=query_vector,
        top_k=top_k,
    )

    # Keep only sufficiently relevant results
    relevant_results = [
        (document, score)
        for document, score in search_results
        if score >= min_similarity
    ]

    return [
        Document(
            page_content=document.page_content,
            metadata={
                **document.metadata,
                "similarity_score": score,
            },
        )
        for document, score in relevant_results
    ]
