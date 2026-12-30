"""Membre 2 WADII BOUAZIZI : lecture et écriture du fichier JSON."""
import json
import os

FICHIER = "livres.json"


def charger():
    """Relit la collection au démarrage."""
    if not os.path.exists(FICHIER):
        return []
    try:
        with open(FICHIER, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        # On garde une copie pour ne pas perdre le fichier abîmé
        print("Fichier illisible : copie dans livres.json.bak")
        os.replace(FICHIER, FICHIER + ".bak")
        return []


def sauvegarder(livres):
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(livres, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Erreur : impossible d'enregistrer.")
        
