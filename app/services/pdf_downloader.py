import requests


def download_pdf(url: str) -> bytes:

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Error descargando el PDF")

    if "application/pdf" not in response.headers.get("Content-Type", ""):
        raise Exception("El archivo no es un PDF")

    return response.content