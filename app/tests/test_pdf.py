from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_pdf_endpoint():

    response = client.post(
        "/process-pdf",
        json={
            "pdf_url": "https://www.unipamplona.edu.co/unipamplona/portalIG/home_109/recursos/octubre2014/administraciondeempresas/semestre1/11092015/teoriagralsistemas.pdf"
        }
    )

    assert response.status_code == 200