
# Phase 3 - Task 3: Test Text Cleaning

from app.rag.document_loader import load_documents
from app.rag.text_cleaner import clean_documents

# Load original documents
documents = load_documents("app/knowledge_base/documents")

# Clean documents
cleaned_documents = clean_documents(documents)

print("Original document count:", len(documents))
print("Cleaned document count:", len(cleaned_documents))

for index, document in enumerate(cleaned_documents, start=1):
    print(f"\nCleaned Document {index}")
    print("Source:", document.metadata["source"])
    print("Content:")
    print(document.page_content)
    print("-" * 60)
