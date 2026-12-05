# Synthèse de veille technologique n° 1

## 1. Référence de la publication

- **Titre :** PI-MOT: Prior-Informed Interaction Regularization for Multi-Object Tracking
- **Auteurs :** Shukun Jia, Shiyu Hu, Yipei Wang, Ximeng Cheng, Xin Zhao et Xiaobo Lu
- **Source :** arXiv, catégorie cs.CV
- **Date de publication :** 26 novembre 2026
- **Identifiant :** arXiv:2611.35479
- **Lien :** https://arxiv.org/abs/2611.35479

*Remarque : il s'agit d'un préprint scientifique disponible sur arXiv, et non d'une publication dont l'évaluation par les pairs est confirmée.*

## 2. Sujet et objectif

L'article porte sur l'amélioration du suivi multi-objets (Multi-Object Tracking – MOT), en particulier sur la fiabilité de l'association entre les détections et les trajectoires existantes.

Les auteurs cherchent à réduire les erreurs d'identification lorsque les observations sont ambiguës, notamment en présence d'interactions entre objets ou de changements de position.

## 3. Approche technique

Les auteurs proposent PI-MOT, une architecture fondée sur le paradigme *Tracking-by-Query*.

La méthode introduit des informations a priori dans les interactions entre les requêtes représentant les détections et celles représentant les trajectoires.

Trois mécanismes principaux sont présentés :

- **Proximity-Guided Logit Modulation (PLM) :** intègre la cohérence spatiale dans le calcul des affinités entre détections et trajectoires.
- **Quasi-Bijective Attentional Alignment (QBAA) :** renforce la cohérence des associations réciproques afin de limiter les ambiguïtés.
- **Reliability-Guided Memory Compensation (RMC) :** adapte les mises à jour des trajectoires et de la mémoire historique selon la fiabilité des observations.

L'objectif est de mieux combiner les observations actuelles et les informations historiques.

## 4. Résultats annoncés

Les auteurs rapportent les résultats suivants en HOTA :

| Benchmark | HOTA |
|---|---:|
| DanceTrack | 70,7 |
| SportsMOT | 77,0 |
| MOT20 | 62,5 |

Ils indiquent également une convergence plus rapide et une meilleure efficacité d'apprentissage. Sur DanceTrack, l'utilisation de 25 % des données d'entraînement permettrait de conserver plus de 95 % des performances obtenues avec l'ensemble des données.

Ces résultats sont ceux rapportés par les auteurs et restent à vérifier dans des conditions expérimentales indépendantes.

## 5. Intérêt pour le projet

Cette publication présente un intérêt pour l'amélioration des systèmes de suivi multi-objets appliqués à l'analyse vidéo.

Les mécanismes étudiés peuvent notamment alimenter une réflexion sur :

- la fiabilité de l'association entre les détections et les identités des objets ;
- l'utilisation des informations spatiales et temporelles ;
- la gestion des observations ambiguës ;
- la conservation et la mise à jour de l'historique des trajectoires.

Ces principes peuvent être rapprochés des problématiques rencontrées lors de l'évaluation et de l'amélioration d'un tracker, notamment à travers la métrique HOTA.

## 6. Conclusion et pistes à explorer

PI-MOT illustre une évolution des méthodes MOT vers des architectures qui combinent association par apprentissage, cohérence spatiale et mémoire temporelle.

Une piste intéressante consiste à étudier l'apport de ces mécanismes pour améliorer la robustesse de l'association des identités dans les séquences vidéo.

Une expérimentation comparative serait nécessaire avant d'envisager leur utilisation dans un système existant.