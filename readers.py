from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PdfReadError


def read_txt_file(file_path: Path) -> str:
    text = file_path.read_text(encoding="utf-8")

    if not text.strip():
        raise ValueError("The complaint file is empty.")

    return text


def read_pdf_file(file_path: Path) -> str:
    try:
        reader = PdfReader(file_path)
    except PdfReadError as error:
        raise ValueError(f"The PDF could not be read: {error}") from error

    pages_text = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        pages_text.append(page_text)

    text = "\n".join(pages_text)

    if not text.strip():
        raise ValueError("No readable text was found in the PDF.")

    return text


def read_document(file_path: Path) -> str:
    extension = file_path.suffix.lower()

    if extension == ".txt":
        return read_txt_file(file_path)

    if extension == ".pdf":
        return read_pdf_file(file_path)

    raise ValueError(f"Unsupported file type: {extension}")