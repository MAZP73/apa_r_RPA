import re
import spacy
from app.utils.regex_patterns import YEAR_PATTERN, DOI_PATTERN, URL_PATTERN
from app.utils.text_cleaner import clean_text
from app.utils.author_utils import filter_authors, INVALID_WORDS
from app.utils.title_utils import detect_title
from app.services.ai_metadata_extractor import extract_metadata_ai

def extract_metadata(text):

    text = clean_text(text)

    first_page = text.split("\f")[0]
    first_page = first_page[:600]

    metadata = {"title": None, "authors": [], "year": None, "url": None}

    match_year = YEAR_PATTERN.search(first_page)
    if match_year:
        metadata["year"] = match_year.group()

    match_url = URL_PATTERN.search(first_page)
    if match_url:
        metadata["url"] = match_url.group()

    metadata["title"] = detect_title(first_page)

    nlp = spacy.load("en_core_web_sm")
    doc = nlp(first_page)
    authors = []
    candidate_titles = []

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text.strip()
            if len(name.split()) >= 2 and not any(word in name.lower() for word in INVALID_WORDS):
                authors.append(name)
        elif ent.label_ in ["WORK_OF_ART", "ORG"]:
            candidate_titles.append(ent.text.strip())

    metadata["authors"] = filter_authors(list(set(authors)))

    if not metadata["title"] and candidate_titles:
        metadata["title"] = detect_title(" ".join(candidate_titles))

    if not metadata["title"] or not metadata["authors"] or not metadata["url"]:
        ai_metadata = extract_metadata_ai(first_page)
        if ai_metadata:
            metadata["title"] = metadata["title"] or detect_title(ai_metadata.get("title", ""))
            metadata["authors"] = metadata["authors"] or filter_authors(ai_metadata.get("authors", []))
            metadata["year"] = metadata["year"] or ai_metadata.get("year")
            metadata["url"] = metadata["url"] or ai_metadata.get("url")

    return metadata
