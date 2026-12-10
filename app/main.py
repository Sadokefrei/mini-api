from fastapi import FastAPI, HTTPException

from app.outils.texte import est_palindrome

app = FastAPI(title="Mini API")


@app.get(
    "/texte/est_palindrome",
    responses={400: {"description": "Texte absent ou sans caractère alphanumérique."}},
)
def route_est_palindrome(texte: str | None = None) -> dict[str, bool]:
    try:
        return {"palindrome": est_palindrome(texte or "")}
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur
