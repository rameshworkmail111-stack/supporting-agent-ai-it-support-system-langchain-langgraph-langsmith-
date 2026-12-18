
# Phase 3 - Task 7: Test Retriever

from app.rag.retriever import retrieve_documents

# Employee query
query = "My laptop cannot connect to the office Wi-Fi."

# Retrieve relevant documents
results = retrieve_documents(query, top_k=2)

print("Employee Query:", query)
print("Retrieved Documents:", len(results))

for index, document in enumerate(results, start=1):
    print(f"\nResult {index}")

    print(
        "Similarity Score:",
        round(document.metadata["similarity_score"], 4)
    )

    print("Source:", document.metadata["source"])
    print("Chunk Index:", document.metadata["chunk_index"])

    print("\nRetrieved Content:")
    print(document.page_content)

    print("-" * 60)
