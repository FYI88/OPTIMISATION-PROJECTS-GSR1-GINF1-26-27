# 02 · Messien : Classification floue

**Rapport** · Prioritaire

Optimisation de règles et paramètres par algorithme génétique.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 02 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`rapport-original.pdf`](materials/rapport-original.pdf) | [Rapport original AA222](https://aa222.stanford.edu/wp-content/uploads/2019/04/messien.pdf) | Principal |
| [`wisconsin-original.zip`](materials/wisconsin-original.zip) | [Données UCI Original](https://archive.ics.uci.edu/static/public/15/breast+cancer+wisconsin+original.zip) | Principal |

**Fichiers redistribuables inclus :** [data/](data/) avec attribution et licence.

## Liens complémentaires

- [UCI WBCD : documentation et licence](https://archive.ics.uci.edu/dataset/15/breast%2Bcancer%2Bwisconsin%2Boriginal)

## Ce qui est fourni et ce qui manque

Base UCI originale : 699 lignes, neuf variables ; le rapport écarte 16 observations manquantes. Code MATLAB original non identifié. Résultats d’apprentissage à distinguer d’un test indépendant. Usage éducatif, pas un outil de diagnostic. Le fichier de données sous licence CC BY 4.0 est inclus dans data/. Voir l’attribution et le DOI.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
