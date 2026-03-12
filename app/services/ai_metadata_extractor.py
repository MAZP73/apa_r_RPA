import json
import re
from transformers import pipeline
from app.utils.author_utils import filter_authors
from app.utils.title_utils import detect_title

generator = pipeline(
    "text-generation",
    model="google/flan-t5-base"
)

def extract_metadata_ai(text):

    first_page = text.split("\f")[0]

    first_page = first_page[:600]

    prompt = f"""
Extract ONLY the following metadata from this academic document.
Return ONLY valid JSON.

JSON structure:
{{
 "title": "",
 "authors": [],
 "year": "",
 "url": ""
}}

Document:
{first_page}
"""

    result = generator(
        prompt,
        max_new_tokens=256,
        temperature=0.01
    )

    response = result[0]["generated_text"]

    match = re.search(r"\{.*?\}", response, re.DOTALL)
    if match:
        json_text = match.group()
    else:
        json_text = "{}"

    try:
        metadata = json.loads(json_text)

        metadata.setdefault("title", None)
        metadata.setdefault("authors", [])
        metadata.setdefault("year", None)
        metadata.setdefault("url", None)

        metadata["authors"] = filter_authors(metadata.get("authors", []))

        if metadata["title"]:
            metadata["title"] = detect_title(metadata["title"])

    except json.JSONDecodeError:
        metadata = {"title": None, "authors": [], "year": None, "url": None}

    return metadata
