"""Accès à l'API Open Library (gratuite, sans clé)."""

import requests

URL = "https://openlibrary.org/search.json"


class ErreurAPI(Exception):
    """Levée quand l'API ne donne pas de réponse utilisable."""


def chercher_livres(texte, limite=5):
    """Renvoie une liste de livres (dictionnaires) correspondant au texte."""
    parametres = {
        "q": texte,
        "limit": limite,
        "fields": "key,title,author_name,first_publish_year",
    }
    try:
        reponse = requests.get(URL, params=parametres, timeout=15)
        reponse.raise_for_status()  # erreur si le code HTTP est 4xx ou 5xx
        donnees = reponse.json()
    except requests.exceptions.Timeout:
        raise ErreurAPI("l'API met trop de temps à répondre.")
    except requests.exceptions.ConnectionError:
        raise ErreurAPI("pas de connexion au réseau.")
    except requests.exceptions.RequestException as erreur:
        raise ErreurAPI(f"réponse invalide de l'API ({erreur}).")

    return [simplifier(resultat) for resultat in donnees.get("docs", [])]


def simplifier(resultat):
    """Garde seulement les informations utiles d'un résultat de l'API."""
    return {
        "id": resultat["key"],
        "titre": resultat.get("title", "Sans titre"),
        "auteur": ", ".join(resultat.get("author_name", ["Auteur inconnu"])),
        "annee": resultat.get("first_publish_year"),  # None si inconnue
        "lu": False,
    }
