from unicodedata import category, normalize


def est_palindrome(texte: str) -> bool:
    """Compare les caractères alphanumériques sans tenir compte de la casse."""
    caracteres = []
    accent_rattache = False
    for caractere in normalize("NFC", texte.casefold()):
        if caractere.isalnum():
            caracteres.append(caractere)
            accent_rattache = True
        elif accent_rattache and category(caractere).startswith("M"):
            # Un accent sans forme précomposée reste rattaché à sa lettre.
            caracteres[-1] += caractere
        else:
            accent_rattache = False

    if not caracteres:
        raise ValueError("Le paramètre texte doit contenir un caractère alphanumérique.")
    return caracteres == caracteres[::-1]
