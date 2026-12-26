# 11 · 2025 : Temps minimal de montée

**Énoncé** · Autre sujet retenu

Projet de commande optimale d’un avion.

## Fichiers disponibles directement dans GitHub

- [Composant atmosphérique Dymos : atmos_1976.py](code/dymos-atmosphere/dymos/models/atmosphere/atmos_1976.py) (Apache-2.0), composant complémentaire autorisé par l’énoncé. Ne pas confondre avec un solveur autorisé.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 11 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`enonce-original.html`](materials/enonce-original.html) | [Énoncé, tableaux et paramètres](https://smdogroup.github.io/ae6310/jupyter/2025_project/Class_Project_Description.html) | Principal |
| [`atmos_1976.py`](materials/atmos_1976.py) | [Composant atmosphérique proposé dans l’énoncé](https://raw.githubusercontent.com/OpenMDAO/dymos/daeee14c451694fc29f0f510457e2d5eac967efc/dymos/models/atmosphere/atmos_1976.py) | Principal |

## Liens complémentaires

- [Consignes](https://smdogroup.github.io/ae6310/jupyter/2025_project/Class_Project_Description.html#assignment)
- [Atmospheric Calculator](https://www.digitaldutch.com/atmoscalc/)

## Ce qui est fourni et ce qui manque

Le sujet original contient les tables et conditions. L’énoncé impose un travail individuel et interdit le partage des solutions ainsi que Dymos comme solveur ; le composant atmosphérique est explicitement permis.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
