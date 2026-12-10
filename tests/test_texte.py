import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
ROUTE = "/texte/est_palindrome"
ROUTE_COMPTER_VOYELLES = "/texte/compter_voyelles"
ROUTE_INVERSER = "/texte/inverser"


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


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("Bonjour", 3),
        ("BCDF 123 !", 0),
        ("ÀéÎöÙÿ", 6),
        ("E\u0301y\u0308", 2),
    ],
)
def test_compter_voyelles(texte, attendu):
    reponse = client.get(ROUTE_COMPTER_VOYELLES, params={"texte": texte})

    assert reponse.status_code == 200
    assert reponse.json() == {"voyelles": attendu}


@pytest.mark.parametrize("parametres", [{}, {"texte": ""}, {"texte": "   "}])
def test_compter_voyelles_refuse_un_texte_invalide(parametres):
    reponse = client.get(ROUTE_COMPTER_VOYELLES, params=parametres)

    assert reponse.status_code == 400


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("Bonjour", "ruojnoB"),
        ("é", "é"),
        ("Été !", "! étÉ"),
        ("E\u0301té !", "! étE\u0301"),
        ("  a! ", " !a  "),
    ],
)
def test_inverser(texte, attendu):
    reponse = client.get(ROUTE_INVERSER, params={"texte": texte})

    assert reponse.status_code == 200
    assert reponse.json() == {"texte_inverse": attendu}


@pytest.mark.parametrize("parametres", [{}, {"texte": ""}, {"texte": "   "}])
def test_inverser_refuse_un_texte_invalide(parametres):
    reponse = client.get(ROUTE_INVERSER, params=parametres)

    assert reponse.status_code == 400
