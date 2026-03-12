from fastapi import APIRouter

from app.models.pdf_models import PDFRequest, PDFResponse
from app.services.pdf_downloader import download_pdf
from app.services.pdf_extractor import extract_text
from app.services.nlp_processor import extract_metadata
from app.services.apa_formatter import generate_apa


router = APIRouter()


@router.post("/process-pdf", response_model=PDFResponse)
def process_pdf(request: PDFRequest):

    pdf_bytes = download_pdf(request.pdf_url)

    text = extract_text(pdf_bytes)

    metadata = extract_metadata(text)

    metadata["url"] = request.pdf_url

    apa_reference = generate_apa(metadata)

    return {
        "metadata": metadata,
        "apa_reference": apa_reference
    }