
# Phase 3 - Task 6: NumPy Vector Store

import json
from pathlib import Path

import numpy as np
from langchain_core.documents import Document


VECTOR_DIRECTORY = Path("app/knowledge_base/processed")
VECTOR_FILE = VECTOR_DIRECTORY / "vector_store.npz"
METADATA_FILE = VECTOR_DIRECTORY / "vector_metadata.json"


def save_vector_store(
    documents: list[Document],
    embeddings: list[list[float]],
) -> None:
    """Save document embeddings and metadata locally."""

    if len(documents) != len(embeddings):
        raise ValueError(
            "Number of documents must match number of embeddings."
        )

    if not documents:
        raise ValueError("No documents provided for vector storage.")

    vectors = np.asarray(embeddings, dtype=np.float32)

    if vectors.ndim != 2 or vectors.shape[1] == 0:
        raise ValueError("Embeddings must be a non-empty 2D array.")

    if not np.isfinite(vectors).all():
        raise ValueError("Embeddings contain invalid numerical values.")

    VECTOR_DIRECTORY.mkdir(parents=True, exist_ok=True)

    metadata = [
        {
            "page_content": document.page_content,
            "metadata": document.metadata,
        }
        for document in documents
    ]

    np.savez_compressed(VECTOR_FILE, embeddings=vectors)

    METADATA_FILE.write_text(
        json.dumps(metadata, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )


def load_vector_store() -> tuple[np.ndarray, list[Document]]:
    """Load stored vectors and their corresponding documents."""

    if not VECTOR_FILE.exists() or not METADATA_FILE.exists():
        raise FileNotFoundError(
            "Vector store not found. Generate and save embeddings first."
        )

    with np.load(VECTOR_FILE, allow_pickle=False) as stored:
        vectors = stored["embeddings"].copy()

    metadata = json.loads(
        METADATA_FILE.read_text(encoding="utf-8")
    )

    if len(vectors) != len(metadata):
        raise ValueError(
            "Stored vectors and document metadata are inconsistent."
        )

    documents = [
        Document(
            page_content=item["page_content"],
            metadata=item["metadata"],
        )
        for item in metadata
    ]

    return vectors, documents


def similarity_search(
    query_embedding: list[float],
    top_k: int = 3,
) -> list[tuple[Document, float]]:
    """Retrieve the most similar documents using cosine similarity."""

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    vectors, documents = load_vector_store()

    query_vector = np.asarray(query_embedding, dtype=np.float32)

    if query_vector.ndim != 1:
        raise ValueError("Query embedding must be a one-dimensional vector.")

    if query_vector.shape[0] != vectors.shape[1]:
        raise ValueError(
            "Query and document embedding dimensions do not match."
        )

    if not np.isfinite(query_vector).all():
        raise ValueError("Query embedding contains invalid values.")

    vector_norms = np.linalg.norm(vectors, axis=1)
    query_norm = np.linalg.norm(query_vector)

    if query_norm == 0 or np.any(vector_norms == 0):
        raise ValueError("Cannot calculate cosine similarity for zero vectors.")

    similarities = (
        vectors @ query_vector
    ) / (vector_norms * query_norm)

    ranked_indices = np.argsort(similarities)[::-1][:top_k]

    return [
        (documents[index], float(similarities[index]))
        for index in ranked_indices
    ]
