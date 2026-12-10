from fastapi import HTTPException


def erreur_requete_invalide(message: str) -> HTTPException:
    return HTTPException(status_code=400, detail=message)
