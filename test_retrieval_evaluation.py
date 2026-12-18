
# Phase 3 - Task 9.1: Evaluate Retrieval with Relevance Filtering

from app.rag.retriever import (
    retrieve_documents,
    DEFAULT_MIN_SIMILARITY,
)


TEST_QUERIES = [
    {
        "category": "Relevant Wi-Fi query",
        "query": "My laptop cannot connect to Wi-Fi.",
    },
    {
        "category": "Paraphrased Wi-Fi query",
        "query": "How do I reconnect to the office network?",
    },
    {
        "category": "Security query",
        "query": "Should I share my MFA code with IT?",
    },
    {
        "category": "Missing knowledge",
        "query": "My office printer is not working.",
    },
    {
        "category": "Out-of-scope query",
        "query": "How do I request salary reimbursement?",
    },
]


print("Minimum Similarity Threshold:", DEFAULT_MIN_SIMILARITY)

for test_number, test in enumerate(TEST_QUERIES, start=1):

    print("\n" + "=" * 70)
    print(f"TEST {test_number}: {test['category']}")
    print("=" * 70)

    print("Query:", test["query"])

    results = retrieve_documents(
        query=test["query"],
        top_k=2,
    )

    if not results:
        print("No sufficiently relevant documents found.")
        print("Recommended Action: Contact IT Support.")
        continue

    print("Relevant Documents:", len(results))

    for rank, document in enumerate(results, start=1):

        print(f"\nResult {rank}")
        print(
            "Similarity:",
            round(document.metadata["similarity_score"], 4),
        )
        print("Source:", document.metadata["source"])
        print("Content:", document.page_content[:180])

    print("-" * 70)
