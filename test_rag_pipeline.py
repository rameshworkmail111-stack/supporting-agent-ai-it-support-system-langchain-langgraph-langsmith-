
# Phase 3 - Task 8: Test Complete RAG Pipeline

from app.rag.rag_pipeline import generate_rag_response


# Employee question
query = "Should I share my MFA code with IT?"

# Execute complete RAG pipeline
result = generate_rag_response(
    query=query,
    top_k=2,
)

print("=" * 70)
print("SUPPORTING AGENT - RAG RESPONSE")
print("=" * 70)

print("\nEmployee Query:")
print(result["query"])

print("\nAI-Generated Answer:")
print(result["answer"])

print("\nRetrieved Sources:")

for index, source in enumerate(result["sources"], start=1):
    print(f"\nSource {index}")
    print("File:", source["source"])
    print("Chunk:", source["chunk_index"])
    print("Similarity:", round(source["similarity_score"], 4))

print("\n" + "=" * 70)
print("RAG PIPELINE EXECUTION COMPLETED")
print("=" * 70)
