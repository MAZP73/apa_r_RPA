import fitz  # PyMuPDF
import io


def extract_pdf_metadata(pdf_bytes):

    metadata = {}

    with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:

        meta = doc.metadata

        metadata["title"] = meta.get("title")
        metadata["authors"] = meta.get("author")
        metadata["publisher"] = meta.get("producer")

    return metadata


def extract_text(pdf_bytes):

    text = ""

    with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:

        for page in doc:
            text += page.get_text()

    return text