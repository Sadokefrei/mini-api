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


def compter_voyelles(texte: str) -> int:
    """Compte les voyelles sans tenir compte de la casse ni des accents."""
    if not texte.strip():
        raise ValueError("Le paramètre texte ne doit pas être vide.")

    texte_decompose = normalize("NFD", texte.lower())
    return sum(caractere in "aeiouy" for caractere in texte_decompose)


def inverser(texte: str) -> str:
    """Inverse le texte en gardant les accents combinés avec leur caractère."""
    if not texte.strip():
        raise ValueError("Le paramètre texte ne doit pas être vide.")

    caracteres = []
    for caractere in texte:
        if caracteres and category(caractere).startswith("M"):
            caracteres[-1] += caractere
        else:
            caracteres.append(caractere)
    return "".join(reversed(caracteres))
