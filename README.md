# Gestion de bibliothèque

Projet fil rouge du module d'ingénierie logicielle.

Application Python permettant de gérer un catalogue de livres.
Prérequis : Python 3.9 ou supérieur.

## Auteurs
- ALAE HAIDA
- LAMIAE HAMDI

## Exécution
python -m bibliotheque.main

## Fonctionnalités
- Ajout et recherche de livres
- Recherche par titre, auteur et ISBN
- Suppression d'un livre par ISBN
- Sauvegarde et chargement du catalogue au format JSON

## Contribuer
Consultez [CONTRIBUTING.md](CONTRIBUTING.md) avant d'ouvrir une pull request.
## Installation

Depuis un paquet construit (`make build`) :

```bash
pip install dist/gestion_bibliotheque-0.1.0-py3-none-any.whl
```

Pour développer (installation « éditable ») :

```bash
pip install -e ".[dev]"
```

## Utilisation

```bash
bibliotheque --version
bibliotheque ajouter 978-2-07-036822-8 "La Peste" "Albert Camus"
bibliotheque lister
```

## Développement

Pour vérifier la qualité du code et lancer les tests :

```bash
make check
make dist-check
```

## Versions

Le projet suit le versionnement sémantique. Le numéro est défini à un seul endroit, `bibliotheque/__init__.py`. Chaque version est marquée par un tag annoté `vX.Y.Z`.
