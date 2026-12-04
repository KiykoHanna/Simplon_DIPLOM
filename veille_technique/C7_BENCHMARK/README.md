# C7 — Benchmark des modèles de prédiction de trajectoires

## 1. Présentation

Ce dossier présente la démarche de benchmark réalisée dans le cadre du projet A3 :

**« Analyse temporelle des trajectoires d’objets dans les flux vidéo par l’intelligence artificielle : suivi multi-objets, extraction de caractéristiques spatio-temporelles et prédiction de mouvement ».**

L'objectif du C7 est d'identifier et de comparer des modèles d'intelligence artificielle existants capables d'exploiter les trajectoires observées pour analyser le mouvement et prédire les positions futures des objets.

Le benchmark prend en compte les performances, la compatibilité des données, les ressources nécessaires, la reproductibilité et les possibilités d'intégration.

## 2. Organisation du dossier

```text
C7_BENCHMARK/
│
├── README.md
│
├── 01_expression_besoin.md
│
├── 02_methodologie_benchmark.md
│
├── 03_protocole_experimental.md
│
├── 04_resultats_benchmark.md
│
├── 05_recommandations.md
│
├── fiches_modeles/
│   ├── agentformer.md
│   ├── singulartrajectory.md
│   ├── mtp_stg.md
│   └── kalman_baseline.md
│
└── annexes/
    ├── architecture_donnees.md
    └── metriques_evaluation.md
```

## 3. Documents principaux

| Document | Contenu |
|---|---|
| `01_expression_besoin.md` | Définition du besoin fonctionnel et du périmètre |
| `02_methodologie_benchmark.md` | Critères et méthode de comparaison |
| `03_protocole_experimental.md` | Étapes de préparation, d'exécution et d'évaluation |
| `04_resultats_benchmark.md` | Résultats expérimentaux et analyse comparative |
| `05_recommandations.md` | Sélection finale et recommandations |

## 4. Fiches des modèles

| Fiche | Description |
|---|---|
| `agentformer.md` | Transformer pour la prédiction temporelle et les interactions entre agents |
| `singulartrajectory.md` | Modèle de diffusion pour la prédiction de trajectoires multimodales |
| `mtp_stg.md` | Approche fondée sur un graphe spatio-temporel, étudiée sur le plan documentaire |
| `kalman_baseline.md` | Méthode classique déjà intégrée au tracker VIDETICS |

AgentFormer et SingularTrajectory sont les candidats principaux prévus pour le benchmark expérimental.

MTP-STG est conservé comme référence exploratoire, car la reproductibilité de son implémentation n'a pas été établie.

Le filtre de Kalman constitue un baseline existant. Il ne nécessite ni nouvelle implémentation ni expérience indépendante.

## 5. Annexes

- `architecture_donnees.md` : sources de données, construction des trajectoires et scénarios expérimentaux.
- `metriques_evaluation.md` : définition des métriques ADE, FDE, minADE_K et minFDE_K, ainsi que des indicateurs de performance.

## 6. Démarche générale

Le benchmark suit la démarche suivante :

1. Définir le besoin fonctionnel.
2. Identifier les modèles existants.
3. Étudier leurs caractéristiques et leurs contraintes.
4. Préparer les trajectoires à partir des annotations GT.
5. Évaluer les modèles sur un protocole commun.
6. Réaliser une évaluation complémentaire à partir des trajectoires du tracker VIDETICS.
7. Comparer les résultats et formaliser les recommandations.

## 7. Sources de données

L'étude s'appuie sur les jeux de données présents dans la base PostgreSQL du projet :

- DanceTrack ;
- KITTI Tracking ;
- MOT17 ;
- MOT20 ;
- VisDrone-MOT.

Les statistiques détaillées sont présentées dans `annexes/architecture_donnees.md`. Elles correspondent à l'état de la base observé le 16 novembre 2026.

Deux sources de trajectoires sont distinguées :
- les annotations de référence (*Ground Truth*) ;
- les résultats du tracker VIDETICS.

## 8. Principe de comparaison

Le benchmark distingue deux scénarios :

- **Scénario A :** prédiction à partir des trajectoires GT, afin d'évaluer les capacités intrinsèques des modèles.
- **Scénario B :** prédiction à partir des trajectoires du tracker, afin d'étudier leur robustesse face aux imperfections du suivi.

Les métriques principales sont ADE et FDE. Les métriques multimodales et les indicateurs de performance d'exécution seront ajoutés lorsque cela est pertinent.

## 9. État d'avancement

Les documents de cadrage, les fiches documentaires des modèles, le protocole et les annexes méthodologiques constituent la base du benchmark.

Les expérimentations, les mesures comparatives et les recommandations définitives restent à réaliser et à documenter.

Les résultats ne seront considérés comme validés qu'après leur obtention et leur analyse dans l'environnement expérimental du projet.