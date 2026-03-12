# --- Función para formatear autores en estilo APA ---
def format_authors(authors):
    formatted_authors = []
    for author in authors:
        parts = author.split()
        if len(parts) >= 2:
            last_name = parts[-1]
            initials = "".join([f"{name[0].upper()}. " for name in parts[:-1]])
            formatted_authors.append(f"{last_name}, {initials.strip()}")
    return ", ".join(formatted_authors)


# --- Función para generar referencia APA ---
def generate_apa(metadata):
    authors = metadata.get("authors", [])
    year = metadata.get("year") or "s.f."
    title = metadata.get("title") or "(Sin título)"
    url = metadata.get("url") or "(Sin URL)"   # usar solo URL

    authors_formatted = format_authors(authors)

    return f"Autor(es): {authors_formatted}\nFecha: {year}\nTítulo: {title}\nURL: {url}"
