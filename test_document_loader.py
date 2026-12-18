
# Phase 3 - Task 2: Test Document Loading

from app.rag.document_loader import load_documents

documents = load_documents(
    "app/knowledge_base/documents"
)

print("Total documents loaded:", len(documents))

for index, document in enumerate(documents, start=1):
    print(f"\nDocument {index}")
    print("Source:", document.metadata["source"])
    print("Type:", document.metadata["file_type"])
    print("Content preview:", document.page_content[:200])
    print("-" * 50)
