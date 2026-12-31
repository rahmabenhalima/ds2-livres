"""Programme principal : menu de la bibliothèque personnelle."""

from api_livres import ErreurAPI, chercher_livres
from gestion_fichier import ErreurFichier, charger, enregistrer

MENU = """
=== MA BIBLIOTHÈQUE ===
1. Afficher ma collection
2. Ajouter un livre (recherche en ligne)
3. Rechercher dans ma collection
4. Marquer un livre comme lu / non lu
5. Supprimer un livre
6. Statistiques
0. Quitter"""


def afficher(livres):
    """Affiche une liste de livres numérotée à partir de 1, triée par année."""
    if not livres:3

    
        print("Aucun livre à afficher.")
        return

    livres_tries = sorted(
        livres,
        key=lambda livre: (
            livre.get("annee") is None or livre.get("annee") == "",
            str(livre.get("annee") or ""),
        ),
    )

    for numero, livre in enumerate(livres_tries, start=1):
        annee = livre["annee"] or "année inconnue"
        etat = "lu" if livre["lu"] else "à lire"
        print(f"{numero}. {livre['titre']} - {livre['auteur']} ({annee}) [{etat}]")

def choisir(livres):
    """Demande un numéro et renvoie le livre choisi, ou None."""
    afficher(livres)
    if not livres:
        return None
    saisie = input("Numéro du livre (0 pour annuler) : ")
    try:
        numero = int(saisie)
    except ValueError:
        print("Saisie invalide : il faut un nombre.")
        return None
    if numero == 0:
        return None
    if numero < 1 or numero > len(livres):
        print("Ce numéro n'existe pas.")
        return None
    return livres[numero - 1]


def ajouter(collection):
    """Cherche un livre avec l'API et l'ajoute à la collection."""
    texte = input("Titre ou auteur : ").strip()
    if not texte:
        print("Saisie invalide : le texte est vide.")
        return
    print("Recherche en cours...")
    try:
        resultats = chercher_livres(texte)
    except ErreurAPI as erreur:
        print("Erreur :", erreur)
        return
    livre = choisir(resultats)
    if livre is None:
        return
    if livre["id"] in [existant["id"] for existant in collection]:
        print("Ce livre est déjà dans la collection.")
        return
    collection.append(livre)
    enregistrer(collection)
    print("Livre ajouté :", livre["titre"])


def rechercher(collection):
    """Affiche les livres dont le titre ou l'auteur contient le texte."""
    texte = input("Texte à chercher : ").strip().lower()
    trouves = []
    for livre in collection:
        if texte in livre["titre"].lower() or texte in livre["auteur"].lower():
            trouves.append(livre)
    afficher(trouves)


def changer_lecture(collection):
    """Inverse l'état lu / à lire d'un livre."""
    livre = choisir(collection)
    if livre is not None:
        livre["lu"] = not livre["lu"]
        enregistrer(collection)
        print("État modifié.")


def supprimer(collection):
    """Retire un livre de la collection."""
    livre = choisir(collection)
    if livre is not None:
        collection.remove(livre)
        enregistrer(collection)
        print("Livre supprimé :", livre["titre"])


def statistiques(collection):
    """Compte les livres : total, lus, à lire, et le plus ancien."""
    lus = len([livre for livre in collection if livre["lu"]])
    print("Total :", len(collection))
    print("Lus :", lus)
    print("À lire :", len(collection) - lus)
    dates = [livre for livre in collection if livre["annee"]]
    if dates:
        ancien = min(dates, key=lambda livre: livre["annee"])
        print(f"Le plus ancien : {ancien['titre']} ({ancien['annee']})")


def main():
    try:
        collection = charger()
    except ErreurFichier as erreur:
        # On s'arrête pour ne pas écraser un fichier abîmé mais réparable.
        print("Erreur :", erreur)
        print("Corrigez ou renommez ce fichier, puis relancez le programme.")
        return
    print(len(collection), "livre(s) chargé(s).")

    actions = {
        "1": afficher,
        "2": ajouter,
        "3": rechercher,
        "4": changer_lecture,
        "5": supprimer,
        "6": statistiques,
    }
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
        if choix == "0":
            break
        if choix not in actions:
            print("Choix invalide.")
            continue
        try:
            actions[choix](collection)
        except ErreurFichier as erreur:
            print("Erreur :", erreur)
    print("Au revoir !")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):  # Ctrl+C ou Ctrl+Z
        print("\nProgramme interrompu.")
