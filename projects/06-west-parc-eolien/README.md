# 06 · West : Implantation de parc éolien

**Rapport** · Prioritaire

Maximiser la production sous contraintes d’espacement ; pattern search et recuit simulé.

## Démarrer

Depuis la racine du dépôt :

```bash
python tools/fetch_project.py 06 --with-code
```

Les fichiers sont directement accessibles dans [`materials/`](materials/) avec un reçu de téléchargement et les empreintes SHA-256. Les compléments sont facultatifs (`--include-optional`). Les pages HTML restent des copies de lecture : ouvrir le lien original pour les figures ou les composants externes.

## Documents, code et données

| Fichier | Source | Rôle |
|---|---|---|
| [`rapport-original.pdf`](materials/rapport-original.pdf) | [Rapport original AA222](https://aa222.stanford.edu/wp-content/uploads/2019/04/JRWEST_AA222_final_report.pdf) | Principal |
| [`benchmark-independant.zip`](materials/benchmark-independant.zip) | [Benchmark indépendant (code et résultats)](https://codeload.github.com/jaredthomas68/thomas2022-8-opt-algs-wflop/zip/41d7290b8cc9bf3d90b25d844312f4790037806d) | Complément |

## Liens complémentaires

- [Benchmark indépendant](https://github.com/jaredthomas68/thomas2022-8-opt-algs-wflop/tree/41d7290b8cc9bf3d90b25d844312f4790037806d)
- [FLOWFarm (complément)](https://flow.byu.edu/FLOWFarm.jl/Tutorial/)

## Ce qui est fourni et ce qui manque

Code MATLAB dans l’annexe du rapport ; coordonnées finales exactes non identifiées. Le benchmark indépendant compare huit méthodes sur une autre instance, pas la reproduction de West.

Aucune solution n'est fournie par ce dossier. Lire les sources avant toute nouvelle implémentation, citer les auteurs et respecter les licences et conditions de réutilisation des matériaux externes. Les fichiers locaux ne prouvent pas que les modèles ont été reproduits.

[Manifeste exploitable par les agents](sources.json) · [Retour aux projets](../README.md)
