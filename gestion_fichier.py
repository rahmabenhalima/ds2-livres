"""Lecture et écriture de la collection dans un fichier JSON."""

import json
import os

FICHIER = "livres.json"


class ErreurFichier(Exception):
    """Levée quand le fichier ne peut pas être lu ou écrit."""


def charger(chemin=FICHIER):
    """Renvoie la liste des livres enregistrés (vide si pas de fichier)."""
    if not os.path.exists(chemin):
        return []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            livres = json.load(fichier)
    except (OSError, ValueError) as erreur:  # ValueError : JSON mal formé
        raise ErreurFichier(f"impossible de lire {chemin} ({erreur}).")
    if not isinstance(livres, list):
        raise ErreurFichier(f"{chemin} ne contient pas une liste de livres.")
    return livres


def enregistrer(livres, chemin=FICHIER):
    """Écrit toute la collection dans le fichier."""
    try:
        with open(chemin, "w", encoding="utf-8") as fichier:
            json.dump(livres, fichier, ensure_ascii=False, indent=2)
    except OSError as erreur:
        raise ErreurFichier(f"impossible d'écrire {chemin} ({erreur}).")
