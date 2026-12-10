import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
ROUTE = "/texte/est_palindrome"


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("Engage le jeu que je le gagne !", True),
        ("7", True),
        ("Été", True),
        ("E\u0301té", True),
        ("éte", False),
        ("q\u0301q", False),
        ("Bonjour", False),
    ],
)
def test_est_palindrome(texte, attendu):
    reponse = client.get(ROUTE, params={"texte": texte})

    assert reponse.status_code == 200
    assert reponse.json() == {"palindrome": attendu}


@pytest.mark.parametrize("parametres", [{}, {"texte": ""}, {"texte": " …!? "}, {"texte": "\u0301"}])
def test_est_palindrome_refuse_un_texte_invalide(parametres):
    reponse = client.get(ROUTE, params=parametres)

    assert reponse.status_code == 400
    assert "alphanumérique" in reponse.json()["detail"]
