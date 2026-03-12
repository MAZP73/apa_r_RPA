INVALID_WORDS = [
    "facultad", "universidad", "programa", "decana",
    "director", "distancia", "estudios", "departamento", "instituto"
]

def filter_authors(authors):

    valid_authors = []
    for name in authors:
        parts = name.strip().split()

        if len(parts) < 2:
            continue

        if not all(p.isalpha() and p[0].isupper() for p in parts):
            continue

        if any(word.lower() in INVALID_WORDS for word in parts):
            continue
        valid_authors.append(name.strip())
    return valid_authors
