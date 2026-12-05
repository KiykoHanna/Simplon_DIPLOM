# C7 – Benchmark du suivi multi-objets

## 1. Objectif

Ce document présente l'étude comparative des méthodes de suivi multi-objets (Multi-Object Tracking – MOT) dans les flux vidéo.

L'objectif est d'identifier les approches permettant de détecter plusieurs objets, d'associer leurs détections entre les images et de maintenir leurs identités au cours du temps.

Cette étude constitue le premier axe technique du sujet A3.

## 2. Méthodes étudiées

Les méthodes sont regroupées selon leur approche technique :

- **Tracking-by-detection :** association temporelle des détections produites par un détecteur d'objets ;
- **Méthodes basées sur le mouvement :** utilisation de modèles de déplacement pour estimer les positions des objets ;
- **Méthodes basées sur l'apparence :** utilisation de caractéristiques visuelles pour distinguer les objets ;
- **Méthodes combinées :** association des informations de mouvement, d'apparence et de détection ;
- **Approches fondées sur l'apprentissage profond :** utilisation de réseaux neuronaux pour améliorer la détection et l'association des objets.

## 3. Critères de comparaison

Les méthodes sont étudiées selon les critères suivants :

- Précision du suivi ;
- Stabilité des identifiants ;
- Gestion des occultations ;
- Robustesse face aux changements d'apparence ;
- Temps de traitement ;
- Besoins en ressources matérielles ;
- Disponibilité du code et reproductibilité des résultats.

Les métriques principales sont HOTA, MOTA, IDF1, ID Switches et FPS, lorsque ces données sont disponibles.

## 4. Jeux de données et protocoles expérimentaux

L'étude prend en compte les jeux de données utilisés dans les publications scientifiques, notamment :

- MOT17 ;
- MOT20 ;
- DanceTrack ;
- KITTI Tracking.

Les résultats sont interprétés en fonction des caractéristiques des séquences, des protocoles d'évaluation et des conditions expérimentales.

## 5. Tableau comparatif

| Méthode | Approche | Dataset | HOTA | MOTA | IDF1 | FPS | Source |
|---|---|---|---|---|---|---|---|
| À compléter | À compléter | À compléter | — | — | — | — | — |

Les valeurs sont renseignées à partir des publications ou des expérimentations documentées. Les données non disponibles sont indiquées comme telles.

## 6. Analyse comparative

L'analyse vise à identifier :

- Les avantages et les limites de chaque approche ;
- Les compromis entre précision et vitesse de traitement ;
- Les performances en présence d'occultations et de mouvements complexes ;
- Les conditions dans lesquelles chaque méthode est la plus adaptée.

## 7. Conclusion

Les résultats de cette étude permettront d'identifier les approches de suivi multi-objets les plus pertinentes pour le projet A3.

Les méthodes retenues pourront ensuite être étudiées plus en détail dans le cadre du paramétrage et de l'intégration technique de C8.