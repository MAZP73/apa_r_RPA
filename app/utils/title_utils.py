import re

INVALID_WORDS = [
    "facultad", "universidad", "programa", "decana",
    "director", "distancia", "estudios", "departamento", "instituto"
]

def clean_line(line: str) -> str:

    return re.sub(r'[“”"\'—–]', '', line).strip()

def detect_title(text: str) -> str | None:
    """
    Detecta el título completo de un documento académico.
    Une líneas consecutivas largas que no contienen palabras institucionales.
    """
    lines = [clean_line(l) for l in text.split("\n") if l.strip()]
    candidate_lines = []

    for line in lines[:15]:

        if any(word in line.lower() for word in INVALID_WORDS):
            continue

        if len(line.split()) < 3:
            continue
        candidate_lines.append(line)

    if candidate_lines:
        full_title = " ".join(candidate_lines)
        return full_title.title()

    return None