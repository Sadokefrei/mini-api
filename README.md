# Mini API Python

## Installation et lancement

Depuis le dossier mini-api, avec Python 3.11 ou supérieur sous Windows.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
~~~

La documentation interactive est disponible sur [Swagger](http://127.0.0.1:8000/docs).

## Palindrome

La route GET /texte/est_palindrome prend le paramètre de requête texte. Elle ignore la casse, les espaces et la ponctuation, tout en conservant les accents.

~~~powershell
curl.exe --get "http://127.0.0.1:8000/texte/est_palindrome" --data-urlencode "texte=Radar"
~~~

La réponse est {"palindrome":true}. Un texte absent, vide ou sans caractère alphanumérique produit une réponse HTTP 400.

## Tests

~~~powershell
.\.venv\Scripts\python.exe -m pytest -q
~~~
