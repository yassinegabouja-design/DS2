"""Membre 3 YASSINE GABOUJA : menu principal."""
from api import chercher_livres
from stockage import charger, sauvegarder
from recherche import afficher, rechercher, compter
from erreurs import saisir_texte, saisir_nombre


def ajouter(livres):
    resultats = chercher_livres(saisir_texte("Titre ou mot-clé : "))
    if resultats is None:
        print("Erreur : pas de réseau ou API indisponible.")
        return
    if not resultats:
        print("Élément introuvable.")
        return
    afficher(resultats)
    choix = saisir_nombre("Numéro à ajouter (0 = annuler) : ", len(resultats))
    if choix == 0:
        return
    livre = resultats[choix - 1]
    if livre in livres:
        print("Ce livre est déjà dans la collection.")
        return
    livres.append(livre)
    sauvegarder(livres)
    print("Livre ajouté.")


def main():
    livres = charger()
    while True:
        print(f"\n--- Ma bibliothèque ({compter(livres)} livres) ---")
        print("1. Afficher\n2. Ajouter\n3. Rechercher\n0. Quitter")
        choix = saisir_nombre("Choix : ", 3)
        if choix == 0:
            break
        elif choix == 1:
            afficher(livres)
        elif choix == 2:
            ajouter(livres)
        else:
            afficher(rechercher(livres, saisir_texte("Mot : ")))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
        
