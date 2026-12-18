
# Phase 3 - Task 2: Document Loading

from pathlib import Path

from docx import Document as DocxDocument
from langchain_core.documents import Document
from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt", ".md"}


def load_pdf(file_path: Path) -> list[Document]:
    """Load a PDF and preserve its page number."""
    reader = PdfReader(str(file_path))
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": str(file_path),
                        "file_name": file_path.name,
                        "file_type": "pdf",
                        "page": page_number,
                    },
                )
            )

    return documents


def load_docx(file_path: Path) -> list[Document]:
    """Load a Word document."""
    doc = DocxDocument(str(file_path))

    text = "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    if not text.strip():
        return []

    return [
        Document(
            page_content=text,
            metadata={
                "source": str(file_path),
                "file_name": file_path.name,
                "file_type": "docx",
            },
        )
    ]


def load_text(file_path: Path) -> list[Document]:
    """Load TXT or Markdown documents."""
    text = file_path.read_text(encoding="utf-8")

    if not text.strip():
        return []

    return [
        Document(
            page_content=text,
            metadata={
                "source": str(file_path),
                "file_name": file_path.name,
                "file_type": file_path.suffix.lstrip("."),
            },
        )
    ]


def load_documents(directory: str | Path) -> list[Document]:
    """Load all supported documents recursively."""
    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(
            f"Knowledge base directory not found: {directory}"
        )

    documents = []

    for file_path in directory.rglob("*"):
        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        extension = file_path.suffix.lower()

        if extension == ".pdf":
            documents.extend(load_pdf(file_path))
        elif extension == ".docx":
            documents.extend(load_docx(file_path))
        elif extension in {".txt", ".md"}:
            documents.extend(load_text(file_path))

    return documents
