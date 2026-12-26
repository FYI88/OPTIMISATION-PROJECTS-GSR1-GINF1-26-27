# 10 · 2026 : Temps minimal au tour automobile

**Énoncé** · Prioritaire

Optimisation simultanée de la trajectoire et des commandes sous contraintes physiques.

## Fichiers disponibles directement dans GitHub

- [Dymos : code Python de simulation d’un temps au tour](code/dymos-racecar/dymos/examples/racecar/) (Apache-2.0).
- [TUM : code de trajectoire, optimisation du temps et paramètres](code/tum-racetrajectory/) (LGPL-3.0).
- Les deux sont des compléments, pas le starter Georgia Tech. Les données de circuit externes restent téléchargeables ; le sous-module complet permet de récupérer les dépendances et données de l’amont.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 10 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`enonce-original.html`](materials/enonce-original.html) | [Énoncé original et paramètres](https://smdogroup.github.io/ae6310/jupyter/2026_project/race_car_problem.html) | Principal |
| [`berlin_2018.csv`](materials/berlin_2018.csv) | [Circuit Berlin, version fixée](https://raw.githubusercontent.com/TUMFTM/global_racetrajectory_optimization/a9995e2f5407f22eb7fb9dceac2b71a35276bb41/inputs/tracks/berlin_2018.csv) | Principal |
| [`f1-circuits.zip`](materials/f1-circuits.zip) | [Base des circuits du second tracé](https://codeload.github.com/bacinger/f1-circuits/zip/fda4a2f74728fa033c81ba8d3b628966a4a095d2) | Principal |
| [`exemple-dymos.html`](materials/exemple-dymos.html) | [Exemple Dymos](https://openmdao.github.io/dymos/examples/racecar/racecar.html) | Complément |

**Code externe (sous-modules à révision fixe)** :

```bash
git submodule update --init -- resources/dymos resources/racetrajectory
```

- [resources/dymos](../../resources/dymos)
- [resources/racetrajectory](../../resources/racetrajectory)

## Liens complémentaires

- [Partie Assignment](https://smdogroup.github.io/ae6310/jupyter/2026_project/race_car_problem.html#assignment)
- [Amigo](https://smdogroup.github.io/amigo/)
- [Circuits F1](https://github.com/bacinger/f1-circuits/tree/fda4a2f74728fa033c81ba8d3b628966a4a095d2)

## Ce qui est fourni et ce qui manque

Le devoir demande Berlin plus un second circuit et le traitement des courbures. Dymos est un exemple ovale, pas la solution du devoir. Le starter Amigo et le script de préparation annoncés ne sont pas identifiés publiquement.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
