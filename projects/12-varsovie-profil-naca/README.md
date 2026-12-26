# 12 · Projet 2 : Optimisation géométrique d’un profil NACA

**Énoncé + code** · Prioritaire

Gradient et pénalités : portance, traînée, moment et épaisseur. XFOIL produit les coefficients numériques ; pas de jeu de mesures fourni avec le projet.

## Fichiers disponibles directement dans GitHub

- [XFOIL 6.996, sources Fortran du moteur](code/xfoil-6.996/src/) (GPL-2.0-or-later), version complémentaire distincte du binaire du cours.
- Le C++ OptoFoil et son énoncé d’origine restent dans l’archive et le PDF à télécharger : la licence de redistribution de ces deux éléments n’a pas été établie.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 12 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`enonce-original.pdf`](materials/enonce-original.pdf) | [Énoncé original](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/Project_No2.pdf) | Principal |
| [`OptoFoil.zip`](materials/OptoFoil.zip) | [Archive originale C++/XFOIL](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/OptoFoil.zip) | Principal |

## Liens complémentaires

- [Dossier P2](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/)
- [Exercice 3](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/Project_No2.pdf#page=4)

## Ce qui est fourni et ce qui manque

Archive originale : OptoFoil.cpp, Post.cmd et Xfoil.exe. Vérifier les logiciels avant exécution ; le téléchargeur ne lance ni n’extrait les exécutables. Coefficients générés par XFOIL, pas de mesures fournies.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
