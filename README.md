# Projets d’optimisation

**ENSA Tanger · GSR1 & GINF1 · 2026–2027**

[![PDF](https://img.shields.io/badge/Catalogue-PDF-6F42C1?style=flat-square&logo=adobeacrobatreader&logoColor=white)](Projets-optimisation-selection.pdf) ![Projets](https://img.shields.io/badge/Projets-13-24292f?style=flat-square) ![Prioritaires (11)](https://img.shields.io/badge/Prioritaires-11-eab308?style=flat-square) ![Classes](https://img.shields.io/badge/GSR1%20%26%20GINF1-2026--2027-2563eb?style=flat-square) [![GitHub](https://img.shields.io/badge/FYI88-GitHub-6F42C1?style=flat-square&logo=github&logoColor=white)](https://github.com/FYI88)

Répertoire de rapports étudiants, d’énoncés et de ressources pour le module d’optimisation. Les **11 sujets prioritaires** sont marqués en jaune dans le PDF. Les huit rapports AA222 sont des études réalisées par des étudiants, pas des énoncés de cours.

> **[Consulter le PDF](Projets-optimisation-selection.pdf)** · Compilation : [Chetaine Younes](https://github.com/FYI88) · 23 décembre 2026

## Démarrer un projet

Les **[13 dossiers de travail](projects/README.md)** regroupent les consignes, les sources originales, les jeux de données disponibles, les liens de code et un manifeste JSON lisible par les agents. Les [ressources téléchargées et les codes redistribués](projects/FICHIERS.md) sont présents dans les dossiers `materials/`, `code/` et `data/`, et inclus dans le ZIP standard de GitHub. Les jeux de données déjà inclus : les [données UCI de Messien](projects/02-messien-classification-floue/data/) et les [configurations ETH](projects/13-eth-collecte-robots/data/).

```bash
git clone https://github.com/FYI88/OPTIMISATION-PROJECTS-GSR1-GINF1-26-27.git
cd OPTIMISATION-PROJECTS-GSR1-GINF1-26-27
python tools/fetch_project.py --list
python tools/fetch_project.py 12 --with-code
```

Remplacer `12` par le numéro choisi. Le script (Python 3.9+, sans paquet externe) télécharge directement les documents et fichiers publics dans `projects/<projet>/materials/`. Avec `--with-code`, il initialise uniquement les sous-modules utiles, si le dépôt a été cloné avec Git. Ajouter `--include-optional` pour les compléments. Les ressources téléchargées sont incluses dans `projects/<projet>/materials/` avec leur reçu et leurs empreintes ; les copies autorisées sont dans `data/` et `code/`. Le script ne lance aucun code ou binaire téléchargé et n'extrait pas les archives. Dans un ZIP GitHub, les ressources de `materials/`, `data/` et `code/` sont déjà présentes ; cloner avec Git pour obtenir les sous-modules complets.

**Pour les agents :** lire [AGENTS.md](AGENTS.md) et le manifeste `sources.json` du projet. Toute donnée ou source originale manquante est signalée dans les fiches. Ne pas remplacer un document absent par une fausse source.

## Sommaire

- [Dossiers de travail](projects/README.md)
- [Stanford University · AA222](#stanford-university--aa222)
- [Georgia Tech · SMDO Group / AE6310](#georgia-tech--smdo-group--ae6310)
- [Warsaw University of Technology · OPTYM](#warsaw-university-of-technology--optym)
- [ETH Zürich · PDM4AR](#eth-zürich--pdm4ar)
- [Codes et données](#codes-et-données)
- [Utilisation et attribution](#utilisation-et-attribution)

## Catalogue

**Légende :** 🟨 Prioritaire · non marqué : autre sujet retenu.

### Stanford University · AA222

[Archive AA222](https://aa222.stanford.edu/projects/past-final-projects/). Les rapports récents nécessitant un compte Stanford ne figurent pas dans cette sélection.

| N° | Projet | Type | Objectif / méthode | Ressources |
|--:|---|---|---|---|
| 01 | 🟨 **[Cox : Retards aéroportuaires](projects/01-cox-retards-aeroportuaires/README.md)** | Rapport | Planification des vols sous incertitude de capacité ; programmation entière stochastique. | [Source](https://aa222.stanford.edu/wp-content/uploads/2019/04/cox.pdf) · [Rapport inclus](projects/01-cox-retards-aeroportuaires/materials/rapport-original.pdf) |
| 02 | 🟨 **[Messien : Classification floue](projects/02-messien-classification-floue/README.md)** | Rapport | Optimisation de règles et paramètres par algorithme génétique. | [Source](https://aa222.stanford.edu/wp-content/uploads/2019/04/messien.pdf) · [Rapport inclus](projects/02-messien-classification-floue/materials/rapport-original.pdf) · [Données UCI incluses](projects/02-messien-classification-floue/materials/wisconsin-original.zip) |
| 03 | 🟨 **[Wheeler : Suivi de trajectoire automobile](projects/03-wheeler-suivi-automobile/README.md)** | Rapport | LQR, MPC et commande à gains programmés ; suivi d’une trajectoire donnée, pas minimisation du temps au tour. | [Source](https://timallanwheeler.com/data/writeups/AA222_final_wheeler.pdf) · [Rapport inclus](projects/03-wheeler-suivi-automobile/materials/rapport-original.pdf) |
| 04 | 🟨 **[Wang : Transport coopératif par robots](projects/04-wang-transport-cooperatif/README.md)** | Rapport | Commande prédictive et programmation quadratique pour déplacer une charge en groupe. | [Source](https://aa222.stanford.edu/wp-content/uploads/2019/04/wang.pdf) · [Rapport inclus](projects/04-wang-transport-cooperatif/materials/rapport-original.pdf) |
| 05 | 🟨 **[Sunberg et Mast : Régimes Medicare Advantage](projects/05-sunberg-mast-assurance/README.md)** | Rapport | Programmation dynamique pour la conception de régimes d’assurance. | [Source](https://aa222.stanford.edu/wp-content/uploads/2019/04/sunberg.pdf) · [Rapport inclus](projects/05-sunberg-mast-assurance/materials/rapport-original.pdf) |
| 06 | 🟨 **[West : Implantation de parc éolien](projects/06-west-parc-eolien/README.md)** | Rapport | Maximiser la production sous contraintes d’espacement ; pattern search et recuit simulé. | [Source](https://aa222.stanford.edu/wp-content/uploads/2019/04/JRWEST_AA222_final_report.pdf) · [Benchmark indépendant](https://github.com/jaredthomas68/thomas2022-8-opt-algs-wflop) · [FLOWFarm](https://flow.byu.edu/FLOWFarm.jl/Tutorial/) · [Rapport inclus](projects/06-west-parc-eolien/materials/rapport-original.pdf) · [Benchmark inclus](projects/06-west-parc-eolien/materials/benchmark-independant.zip) |
| 07 | 🟨 **[Corso : Modélisation du blackout RF](projects/07-corso-blackout-rf/README.md)** | Rapport | Optimisation d’un critère électrostatique ; pas une mesure directe de la réception radio. | [Source](https://aa222.stanford.edu/wp-content/uploads/2019/04/Corso_AA222_FinalReport.pdf) · [Rapport inclus](projects/07-corso-blackout-rf/materials/rapport-original.pdf) |
| 08 | 🟨 **[Briere et Salazar : Réseau de capteurs sismiques](projects/08-briere-salazar-capteurs/README.md)** | Rapport | Placement de capteurs d’étude de faille ; ne constitue pas une prédiction validée des séismes. | [Source](https://web.stanford.edu/class/aa222/cgi-bin/wordpress/wp-content/uploads/2019/04/briere_salazar.pdf) · [Rapport inclus](projects/08-briere-salazar-capteurs/materials/rapport-original.pdf) |
| 09 | **[AA222 Project 2 : Comparaison d’optimiseurs](projects/09-aa222-comparaison-optimiseurs/README.md)** | Énoncé + code | Algorithmes sous contraintes ; cas de test Python et Julia. | [Source](https://github.com/sisl/AA222Project2) · [Starter inclus](projects/09-aa222-comparaison-optimiseurs/materials/starter-AA222Project2.zip) |

### Georgia Tech · SMDO Group / AE6310

| N° | Projet | Type | Objectif / méthode | Ressources |
|--:|---|---|---|---|
| 10 | 🟨 **[2026 : Temps minimal au tour automobile](projects/10-georgia-tech-temps-au-tour/README.md)** | Énoncé | Optimisation simultanée de la trajectoire et des commandes sous contraintes physiques. | [Source](https://smdogroup.github.io/ae6310/jupyter/2026_project/race_car_problem.html#assignment) · [Modèle Dymos](https://openmdao.github.io/dymos/examples/racecar/racecar.html) · [Circuit Berlin CSV](https://raw.githubusercontent.com/TUMFTM/global_racetrajectory_optimization/a9995e2f5407f22eb7fb9dceac2b71a35276bb41/inputs/tracks/berlin_2018.csv) · [Énoncé inclus](projects/10-georgia-tech-temps-au-tour/materials/enonce-original.html) · [Circuit Berlin inclus](projects/10-georgia-tech-temps-au-tour/materials/berlin_2018.csv) · [Circuits F1 inclus](projects/10-georgia-tech-temps-au-tour/materials/f1-circuits.zip) · [Exemple Dymos inclus](projects/10-georgia-tech-temps-au-tour/materials/exemple-dymos.html) |
| 11 | **[2025 : Temps minimal de montée](projects/11-georgia-tech-temps-de-montee/README.md)** | Énoncé | Projet de commande optimale d’un avion. | [Source](https://smdogroup.github.io/ae6310/jupyter/2025_project/Class_Project_Description.html) · [Énoncé inclus](projects/11-georgia-tech-temps-de-montee/materials/enonce-original.html) · [Atmosphère incluse](projects/11-georgia-tech-temps-de-montee/materials/atmos_1976.py) |

### Warsaw University of Technology · OPTYM

| N° | Projet | Type | Objectif / méthode | Ressources |
|--:|---|---|---|---|
| 12 | 🟨 **[Projet 2 : Optimisation géométrique d’un profil NACA](projects/12-varsovie-profil-naca/README.md)** | Énoncé + code | Gradient et pénalités : portance, traînée, moment et épaisseur. XFOIL produit les coefficients numériques ; pas de jeu de mesures fourni avec le projet. | [Source](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/Project_No2.pdf) · [Exercice 3 : NACA 2412](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/Project_No2.pdf#page=4) · [OptoFoil C++ / XFOIL](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/OptoFoil.zip) · [Dossier P2](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/) · [Énoncé inclus](projects/12-varsovie-profil-naca/materials/enonce-original.pdf) · [Archive OptoFoil incluse](projects/12-varsovie-profil-naca/materials/OptoFoil.zip) |

### ETH Zürich · PDM4AR

| N° | Projet | Type | Objectif / méthode | Ressources |
|--:|---|---|---|---|
| 13 | 🟨 **[Exercice 14 : Collecte multi-robots en entrepôt](projects/13-eth-collecte-robots/README.md)** | Énoncé + code | Collecte et dépôt avec contraintes de mouvement, capacité et absence de collisions. | [Source](https://pdm4ar.github.io/exercises/14-multiagent_collection.html) · [Starter Python](https://github.com/PDM4AR/exercises) · [Carte scénario 2](https://raw.githubusercontent.com/PDM4AR/exercises/eeee5d3d266067d7ebb5df888add24fba814fe63/src/pdm4ar/exercises_def/ex14/test_cases/config_2.yaml) · [Carte scénario 1](https://raw.githubusercontent.com/PDM4AR/exercises/eeee5d3d266067d7ebb5df888add24fba814fe63/src/pdm4ar/exercises_def/ex14/test_cases/config_1.yaml) · [Énoncé inclus](projects/13-eth-collecte-robots/materials/enonce-original.html) · [Config 0](projects/13-eth-collecte-robots/materials/config_0.yaml) · [Config 1](projects/13-eth-collecte-robots/materials/config_1.yaml) · [Config 2](projects/13-eth-collecte-robots/materials/config_2.yaml) · [Config 3](projects/13-eth-collecte-robots/materials/config_3.yaml) |

## Codes et données

Les [fichiers sources par projet](projects/FICHIERS.md) donnent accès aux copies de code directement consultables. Les liens ci-dessous donnent accès aux dépôts et fichiers d’origine. Dymos, TUMFTM et PDM4AR sont également référencés dans `resources/` comme sous-modules Git, à une révision précise. Les bibliothèques de simulation et les benchmarks complémentaires ne sont pas les solutions des rapports AA222.

| Ressource | Contenu | Licence / statut |
|---|---|---|
| [AA222 Project 2](https://github.com/sisl/AA222Project2) | Starter Python / Julia et cas de test | Licence de redistribution non identifiée ; lien vers l’original |
| [Dymos](https://github.com/OpenMDAO/dymos) · [exemple automobile](https://openmdao.github.io/dymos/examples/racecar/racecar.html) | Simulation d’un temps au tour et bibliothèque de commande optimale | Apache-2.0 ; [source automobile](projects/10-georgia-tech-temps-au-tour/code/dymos-racecar/) et [atmosphère](projects/11-georgia-tech-temps-de-montee/code/dymos-atmosphere/) incluses |
| [TUMFTM](https://github.com/TUMFTM/global_racetrajectory_optimization) · [Berlin CSV](https://raw.githubusercontent.com/TUMFTM/global_racetrajectory_optimization/a9995e2f5407f22eb7fb9dceac2b71a35276bb41/inputs/tracks/berlin_2018.csv) | Optimisation de la trajectoire automobile et fichiers de circuits | LGPL-3.0 ; [code Python et paramètres](projects/10-georgia-tech-temps-au-tour/code/tum-racetrajectory/) inclus, données de circuit via l’original |
| [OptoFoil](https://itlims-zsis.meil.pw.edu.pl/pomoce/OPTYM/2023/Projects/P2/OptoFoil.zip) | Archive pédagogique C++ et XFOIL | Redistribution de l’archive non vérifiée ; [code XFOIL distinct, GPL](projects/12-varsovie-profil-naca/code/xfoil-6.996/) inclus |
| [ETH PDM4AR](https://github.com/PDM4AR/exercises) | Starter Python et scénarios | GPL-3.0 ; [énoncé et starter ex14](projects/13-eth-collecte-robots/code/pdm4ar-ex14/) inclus |
| [Benchmark éolien](https://github.com/jaredthomas68/thomas2022-8-opt-algs-wflop) | Code, configurations, résultats de huit méthodes | Licence de redistribution non identifiée ; lien vers l’original |

### Récupérer les codes

Récupérer le catalogue **avec les trois dépôts de code** en une commande (les sources sont téléchargées depuis leurs dépôts officiels) :

```bash
git clone --recurse-submodules https://github.com/FYI88/OPTIMISATION-PROJECTS-GSR1-GINF1-26-27.git
```

Si le catalogue est déjà cloné : `git submodule update --init`. Les sous-modules ne sont pas inclus dans le ZIP GitHub standard.

| Sous-module | Révision fixée |
|---|---|
| [resources/dymos](resources/dymos) | [`daeee14`](https://github.com/OpenMDAO/dymos/commit/daeee14c451694fc29f0f510457e2d5eac967efc) |
| [resources/racetrajectory](resources/racetrajectory) | [`a9995e2`](https://github.com/TUMFTM/global_racetrajectory_optimization/commit/a9995e2f5407f22eb7fb9dceac2b71a35276bb41) |
| [resources/pdm4ar](resources/pdm4ar) | [`eeee5d3`](https://github.com/PDM4AR/exercises/commit/eeee5d3d266067d7ebb5df888add24fba814fe63) |

Pour AA222 Project 2, le starter est inclus dans [`projects/09-aa222-comparaison-optimiseurs/materials/starter-AA222Project2.zip`](projects/09-aa222-comparaison-optimiseurs/materials/starter-AA222Project2.zip) ; consulter aussi le [dépôt officiel](https://github.com/sisl/AA222Project2).

Pour Varsovie, l’[archive OptoFoil](projects/12-varsovie-profil-naca/materials/OptoFoil.zip) est incluse dans `materials/`. Les données de PDM4AR et de Berlin sont également accessibles dans le tableau du catalogue et dans les dossiers `materials/` des projets. Les dépendances et instructions d’installation sont propres à chaque dépôt.

## Utilisation et attribution

1. Choisir un projet et lire son rapport ou son énoncé original.
2. Reproduire le cas de référence et définir la fonction objectif, les variables et les contraintes.
3. Comparer une amélioration à la méthode de référence en conservant les mêmes données et contraintes.

Les documents, codes et données externes restent attribués à leurs auteurs et soumis à leurs propres conditions. Ce dépôt contient une compilation des références, des copies de code et de données autorisées avec attribution, ainsi que des liens Git vers les dépôts complets. Il ne contient pas de solutions. L’accès public à une ressource ne garantit pas son droit de redistribution.

