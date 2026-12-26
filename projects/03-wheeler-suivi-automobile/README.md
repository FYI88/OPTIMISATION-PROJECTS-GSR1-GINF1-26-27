# 03 · Wheeler : Suivi de trajectoire automobile

**Rapport** · Prioritaire

LQR, MPC et commande à gains programmés ; suivi d’une trajectoire donnée, pas minimisation du temps au tour.

## Fichiers disponibles directement dans GitHub

Complément commun : [modèle automobile Dymos](../10-georgia-tech-temps-au-tour/code/dymos-racecar/dymos/examples/racecar/), disponible directement dans le dépôt. Il ne s’agit pas du code original de Wheeler.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 03 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`rapport-original.pdf`](materials/rapport-original.pdf) | [Rapport original AA222](https://timallanwheeler.com/data/writeups/AA222_final_wheeler.pdf) | Principal |

## Ce qui est fourni et ce qui manque

Suivi d’une trajectoire imposée, pas minimisation du temps au tour. Code et fichiers exacts non identifiés.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
