# 13 · Exercice 14 : Collecte multi-robots en entrepôt

**Énoncé + code** · Prioritaire

Collecte et dépôt avec contraintes de mouvement, capacité et absence de collisions.

## Fichiers disponibles directement dans GitHub

- [Énoncé Markdown original](code/pdm4ar-ex14/docs/14-multiagent_collection.md).
- [Agent Python à compléter](code/pdm4ar-ex14/src/pdm4ar/exercises/ex14/agent.py).
- [Simulateur, fonctions de score et cas de test](code/pdm4ar-ex14/src/pdm4ar/exercises_def/ex14/).
- [Licence et provenance](code/pdm4ar-ex14/README-CATALOGUE.md) (GPL-3.0).
- Utiliser le sous-module complet pour l’exécution avec les dépendances.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 13 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`enonce-original.html`](materials/enonce-original.html) | [Énoncé et score](https://pdm4ar.github.io/exercises/14-multiagent_collection.html) | Principal |
| [`config_0.yaml`](materials/config_0.yaml) | [Configuration publique 0](https://raw.githubusercontent.com/PDM4AR/exercises/eeee5d3d266067d7ebb5df888add24fba814fe63/src/pdm4ar/exercises_def/ex14/test_cases/config_0.yaml) | Complément |
| [`config_1.yaml`](materials/config_1.yaml) | [Configuration publique 1](https://raw.githubusercontent.com/PDM4AR/exercises/eeee5d3d266067d7ebb5df888add24fba814fe63/src/pdm4ar/exercises_def/ex14/test_cases/config_1.yaml) | Principal |
| [`config_2.yaml`](materials/config_2.yaml) | [Configuration publique 2](https://raw.githubusercontent.com/PDM4AR/exercises/eeee5d3d266067d7ebb5df888add24fba814fe63/src/pdm4ar/exercises_def/ex14/test_cases/config_2.yaml) | Principal |
| [`config_3.yaml`](materials/config_3.yaml) | [Configuration publique 3](https://raw.githubusercontent.com/PDM4AR/exercises/eeee5d3d266067d7ebb5df888add24fba814fe63/src/pdm4ar/exercises_def/ex14/test_cases/config_3.yaml) | Complément |

**Fichiers redistribuables inclus :** [data/](data/) avec attribution et licence.

**Code externe (sous-modules à révision fixe)** :

```bash
git submodule update --init -- resources/pdm4ar
```

- [resources/pdm4ar](../../resources/pdm4ar)

## Liens complémentaires

- [Score officiel](https://pdm4ar.github.io/exercises/14-multiagent_collection.html#score-function)
- [Starter officiel](https://github.com/PDM4AR/exercises/tree/eeee5d3d266067d7ebb5df888add24fba814fe63)

## Ce qui est fourni et ce qui manque

Commencer en mono-robot, puis multirobots. Le score complet ne se réduit pas au temps, et les scores publiés concernent les cas privés. Code à compléter : src/pdm4ar/exercises/ex14/agent.py.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
