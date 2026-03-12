import re

YEAR_PATTERN = re.compile(r"(19|20)\d{2}")

DOI_PATTERN = re.compile(r"10.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)

URL_PATTERN = re.compile(r"https?://\S+")

KEYWORDS_PATTERN = re.compile(r"keywords?:\s*(.*)", re.I)