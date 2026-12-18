
# Phase 3 - Task 8: Complete RAG Pipeline

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

from app.core.config import settings
from app.rag.retriever import retrieve_documents


SYSTEM_PROMPT = """
You are Supporting Agent, an AI-powered IT employee support assistant.

Your responsibility is to help employees resolve IT-related issues
using the approved knowledge-base context provided to you.

Rules:
1. Answer using only the supplied knowledge-base context.
2. Do not invent troubleshooting steps, policies, or procedures.
3. Give clear, numbered steps when troubleshooting is required.
4. Use simple language that non-technical employees can understand.
5. Never request passwords, MFA codes, or other authentication secrets.
6. Do not recommend destructive or privileged actions.
7. If the context does not contain enough information, clearly say so
   and recommend contacting the IT Support team.
8. Do not claim that an issue is resolved unless the employee confirms it.
9. If the issue suggests a security incident, recommend immediate
   escalation to the IT Support/Security team.

Keep your response helpful, concise, and professional.
"""


def get_generation_model() -> ChatGoogleGenerativeAI:
    """Initialize the Gemini generation model."""

    if not settings.GOOGLE_API_KEY:
        raise ValueError("GOOGLE_API_KEY is not configured.")

    model_name = settings.GEMINI_MODEL or "gemini-3.8-flash"

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=settings.GOOGLE_API_KEY,
    )


def generate_rag_response(
    query: str,
    top_k: int = 3,
) -> dict:
    """Retrieve knowledge and generate a grounded IT support answer."""

    if not query or not query.strip():
        raise ValueError("Employee query cannot be empty.")

    # Step 1: Retrieve relevant documents
    retrieved_documents = retrieve_documents(
        query=query,
        top_k=top_k,
    )

    if not retrieved_documents:
        return {
            "query": query,
            "answer": (
                "I could not find relevant information in the "
                "IT knowledge base. Please contact the IT Support team."
            ),
            "sources": [],
        }

    # Step 2: Prepare retrieved context
    context_parts = []

    for index, document in enumerate(retrieved_documents, start=1):
        context_parts.append(
            f"""
Context {index}
Source: {document.metadata.get("source", "Unknown")}
Content:
{document.page_content}
"""
        )

    context = "\n".join(context_parts)

    # Step 3: Construct the prompt
    human_prompt = f"""
Employee Question:
{query}

Retrieved Knowledge-Base Context:
{context}

Provide an answer based only on the retrieved context.
If the context does not answer the question, say so clearly.
"""

    # Step 4: Generate the answer
    model = get_generation_model()

    response = model.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=human_prompt),
        ]
    )

    # Step 5: Collect source information
    sources = [
        {
            "source": document.metadata.get("source"),
            "chunk_index": document.metadata.get("chunk_index"),
            "similarity_score": document.metadata.get("similarity_score"),
        }
        for document in retrieved_documents
    ]

    # Extract readable text from Gemini response

    if isinstance(response.content, str):
        answer = response.content.strip()
    else:
        text_blocks = []

        for block in response.content:
            if isinstance(block, str):
                text_blocks.append(block)

            elif isinstance(block, dict) and block.get("type") == "text":
                text_blocks.append(block.get("text", ""))

        answer = "\n".join(text_blocks).strip()

    return {
        "query": query,
        "answer": answer,
        "sources": sources,
    }