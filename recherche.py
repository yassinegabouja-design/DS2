"""Membre 4 MALEK BEN AHMED HAMED : afficher, rechercher, compter."""


def afficher(livres):
    if not livres:
        print("Aucun livre.")
        return
    for i, l in enumerate(livres, start=1):
        print(f"{i}. {l['titre']} - {l['auteur']} ({l['annee']})")


def rechercher(livres, mot):
    """Cherche le mot dans le titre ou l'auteur."""
    mot = mot.lower()
    return [l for l in livres
            if mot in l["titre"].lower() or mot in l["auteur"].lower()]


def compter(livres):
    return len(livres)

