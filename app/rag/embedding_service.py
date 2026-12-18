
# Phase 3 - Task 5: Embedding Generation

from langchain_google_genai import GoogleGenerativeAIEmbeddings

from app.core.config import settings


EMBEDDING_DIMENSIONS = 768


def get_embedding_model() -> GoogleGenerativeAIEmbeddings:
    """Initialize the Gemini embedding model."""

    if not settings.GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Configure it in your .env file."
        )

    return GoogleGenerativeAIEmbeddings(
        model=settings.GEMINI_EMBEDDING_MODEL,
        google_api_key=settings.GOOGLE_API_KEY,
        output_dimensionality=EMBEDDING_DIMENSIONS,
    )


def embed_documents(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for document chunks."""

    model = get_embedding_model()

    return model.embed_documents(
        texts,
        task_type="RETRIEVAL_DOCUMENT",
        output_dimensionality=EMBEDDING_DIMENSIONS,
    )


def embed_query(text: str) -> list[float]:
    """Generate an embedding for an employee's search query."""

    model = get_embedding_model()

    return model.embed_query(
        text,
        task_type="RETRIEVAL_QUERY",
        output_dimensionality=EMBEDDING_DIMENSIONS,
    )
