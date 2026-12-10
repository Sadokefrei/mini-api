from fastapi import FastAPI, HTTPException

from app.outils.texte import compter_voyelles, est_palindrome, inverser

app = FastAPI(title="Mini API")


@app.get("/sante")
def route_sante() -> dict[str, str]:
    return {"statut": "ok"}


@app.get(
    "/texte/est_palindrome",
    responses={400: {"description": "Texte absent ou sans caractère alphanumérique."}},
)
def route_est_palindrome(texte: str | None = None) -> dict[str, bool]:
    try:
        return {"palindrome": est_palindrome(texte or "")}
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@app.get(
    "/texte/compter_voyelles",
    responses={400: {"description": "Texte absent, vide ou composé uniquement d’espaces."}},
)
def route_compter_voyelles(texte: str | None = None) -> dict[str, int]:
    try:
        return {"voyelles": compter_voyelles(texte or "")}
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@app.get(
    "/texte/inverser",
    responses={400: {"description": "Texte absent, vide ou composé uniquement d’espaces."}},
)
def route_inverser(texte: str | None = None) -> dict[str, str]:
    try:
        return {"texte_inverse": inverser(texte or "")}
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur
