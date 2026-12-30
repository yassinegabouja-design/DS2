"""Membre 5 EYAA BARHOUMI : contrôle des saisies."""


def saisir_texte(message):
    """Redemande tant que la saisie est vide."""
    while True:
        texte = input(message).strip()
        if texte:
            return texte
        print("Saisie vide.")


def saisir_nombre(message, maximum):
    """Retourne un entier entre 0 et maximum."""
    while True:
        try:
            n = int(input(message))
            if 0 <= n <= maximum:
                return n
        except ValueError:
            pass
        print(f"Entrez un nombre entre 0 et {maximum}.")

