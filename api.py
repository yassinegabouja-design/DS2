"""Membre 1 OMYMA MAAMOUN : accès à l'API Open Library."""
import requests

URL = "https://openlibrary.org/search.json"


def chercher_livres(mot):
    """Retourne une liste de livres, ou None si l'API est inaccessible."""
    try:
        r = requests.get(URL, params={"q": mot, "limit": 5}, timeout=10)
        r.raise_for_status()
        docs = r.json()["docs"]
    except (requests.RequestException, ValueError, KeyError):
        return None

    livres = []
    for d in docs:
        livres.append({
            "titre": d.get("title", "Inconnu"),
            "auteur": ", ".join(d.get("author_name", ["Inconnu"])),
            "annee": d.get("first_publish_year", "?"),
        })
    return livres

