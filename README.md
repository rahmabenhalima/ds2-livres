# Ma bibliothèque

Programme en console pour gérer une collection de livres. Les livres sont
cherchés avec l'API [Open Library](https://openlibrary.org/dev/docs/api/search)
(gratuite, sans clé) et enregistrés dans un fichier JSON.

## Équipe

- rahma ben halima , saja sayedi, adem salhi , oussama zammeli

## Installation et lancement

Il faut Python 3 et une connexion Internet (seulement pour ajouter un livre).

```
pip install -r requirements.txt
python main.py
```

À lancer depuis le dossier du projet, car `livres.json` y est lu et écrit.

## Fonctionnalités

- Afficher la collection
- Chercher un livre en ligne et l'ajouter
- Rechercher par titre ou auteur dans la collection
- Marquer un livre comme lu ou non lu
- Supprimer un livre
- Statistiques : total, lus, à lire, livre le plus ancien

## Organisation

| Fichier | Rôle |
|---|---|
| `main.py` | menu et actions de l'utilisateur |
| `api_livres.py` | requête à l'API |
| `gestion_fichier.py` | lecture et écriture du fichier |
| `livres.json` | collection (données d'exemple fournies) |

## Erreurs gérées

- Pas de réseau, API trop lente ou en erreur
- Livre introuvable ou déjà présent
- Choix de menu ou numéro invalide
- Fichier absent (collection vide) ou abîmé (message, fichier non écrasé)
