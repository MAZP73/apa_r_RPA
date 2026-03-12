from pydantic import BaseModel
from typing import List, Optional


class PDFRequest(BaseModel):

    pdf_url: str


class PDFMetadata(BaseModel):

    title: Optional[str] = None
    authors: Optional[List[str]] = None
    year: Optional[str] = None
    url: Optional[str] = None

class PDFResponse(BaseModel):

    metadata: PDFMetadata
    apa_reference: Optional[str] = None