
# Phase 3 - Task 3: Text Cleaning

import re

from langchain_core.documents import Document


def clean_text(text: str) -> str:
    """Clean extracted text while preserving its technical meaning."""

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Remove unnecessary spaces within each line
    lines = [re.sub(r"[ ]+", " ", line).strip() for line in text.split("\n")]

    # Remove excessive blank lines
    cleaned_lines = []
    previous_blank = False

    for line in lines:
        if not line:
            if not previous_blank:
                cleaned_lines.append("")
            previous_blank = True
        else:
            cleaned_lines.append(line)
            previous_blank = False

    return "\n".join(cleaned_lines).strip()


def clean_documents(documents: list[Document]) -> list[Document]:
    """Clean document content while preserving metadata."""

    cleaned_documents = []

    for document in documents:
        cleaned_content = clean_text(document.page_content)

        if cleaned_content:
            cleaned_documents.append(
                Document(
                    page_content=cleaned_content,
                    metadata=document.metadata.copy(),
                )
            )

    return cleaned_documents
