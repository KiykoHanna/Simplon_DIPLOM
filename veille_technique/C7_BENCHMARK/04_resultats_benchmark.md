# Résultats du benchmark des modèles de prédiction de trajectoires

## 1. Objectif

Ce document présente les résultats du benchmark expérimental réalisé dans le cadre du projet A3.

L'évaluation porte sur la capacité des modèles à analyser les historiques de déplacement et à prédire les positions futures des objets.

Les résultats sont organisés selon les deux scénarios définis dans le protocole expérimental :

- Scénario A : prédiction à partir des annotations Ground Truth (GT).
- Scénario B : prédiction à partir des trajectoires produites par le tracker VIDETICS.

Aucun résultat n'est renseigné avant l'exécution effective des expériences.

## 2. Environnement expérimental

Les conditions d'exécution doivent être documentées afin de garantir la traçabilité et la reproductibilité des résultats.

| Élément | Valeur |
|---|---|
| Système d'exploitation | À renseigner |
| Processeur (CPU) | À renseigner |
| Carte graphique (GPU) | À renseigner |
| Mémoire RAM | À renseigner |
| Mémoire GPU (VRAM) | À renseigner |
| Version Python | À renseigner |
| Version PyTorch | À renseigner |
| Version CUDA | À renseigner |
| Date des expériences | À renseigner |

## 3. Configuration des expériences

| Paramètre | Valeur |
|---|---|
| Datasets utilisés | À renseigner |
| Séquences de test | À renseigner |
| Classes d'objets | À renseigner |
| Durée d'observation | À définir |
| Horizon de prédiction | À définir |
| Fréquence d'images | Selon les séquences |
| Nombre de trajectoires évaluées | À renseigner |
| Coordonnées utilisées | Centres des bounding boxes |
| Unité des métriques | À préciser |

Les configurations exactes seront conservées avec les résultats afin de permettre leur reproduction.

## 4. Résultats — Scénario A : trajectoires GT

Ce scénario mesure les capacités de prédiction des modèles à partir de trajectoires de référence.

### 4.1. Comparaison des modèles

| Modèle | ADE | FDE | minADE_K | minFDE_K | Latence (ms) | FPS |
|---|---:|---:|---:|---:|---:|---:|
| AgentFormer | À mesurer | À mesurer | À mesurer | À mesurer | À mesurer | À mesurer |
| SingularTrajectory | À mesurer | À mesurer | À mesurer | À mesurer | À mesurer | À mesurer |
| Kalman Filter* | À vérifier | À vérifier | — | — | À vérifier | À vérifier |

*Le filtre de Kalman est déjà intégré au tracker VIDETICS. Ses résultats existants ne seront reportés ici que si les conditions expérimentales permettent une comparaison cohérente.*

### 4.2. Résultats par dataset

| Dataset | Modèle | Nombre de trajectoires | ADE | FDE |
|---|---|---:|---:|---:|
| DanceTrack | À renseigner | À renseigner | À mesurer | À mesurer |
| KITTI Tracking | À renseigner | À renseigner | À mesurer | À mesurer |
| MOT17 | À renseigner | À renseigner | À mesurer | À mesurer |
| MOT20 | À renseigner | À renseigner | À mesurer | À mesurer |
| VisDrone-MOT | À renseigner | À renseigner | À mesurer | À mesurer |

Les lignes seront conservées uniquement pour les datasets effectivement utilisés et compatibles avec les modèles évalués.

## 5. Résultats — Scénario B : trajectoires du tracker VIDETICS

Ce scénario évalue les modèles à partir de trajectoires issues du suivi vidéo.

Il permet d'étudier l'influence des erreurs de suivi sur la qualité des prédictions futures.

### 5.1. Comparaison des modèles

| Modèle | ADE | FDE | Latence (ms) | FPS |
|---|---:|---:|---:|---:|
| AgentFormer | À mesurer | À mesurer | À mesurer | À mesurer |
| SingularTrajectory | À mesurer | À mesurer | À mesurer | À mesurer |
| Kalman Filter* | À vérifier | À vérifier | À vérifier | À vérifier |

*Les résultats existants du filtre de Kalman seront utilisés uniquement si les données et les conditions d'évaluation sont compatibles.*

### 5.2. Analyse de l'influence du suivi

Les points suivants seront étudiés :
- influence des interruptions de trajectoire ;
- sensibilité aux erreurs de localisation ;
- impact des changements ou pertes d'identité ;
- influence de la longueur de l'historique disponible ;
- différences de précision par rapport au scénario GT.

## 6. Consommation des ressources

| Modèle | RAM (Go) | VRAM (Go) | Taille du modèle | Temps d'inférence |
|---|---:|---:|---:|---:|
| AgentFormer | À mesurer | À mesurer | À renseigner | À mesurer |
| SingularTrajectory | À mesurer | À mesurer | À renseigner | À mesurer |

Les mesures doivent être réalisées dans des conditions documentées : matériel, taille du batch, nombre de trajectoires et configuration d'exécution.

## 7. Analyse comparative

Cette section sera complétée après les expériences.

L'analyse portera notamment sur :

### 7.1. Précision des prédictions

Comparer les valeurs ADE et FDE afin d'identifier les modèles qui produisent les trajectoires les plus proches des positions réelles.

### 7.2. Prise en compte des interactions

Étudier la capacité des modèles à prendre en compte les interactions entre plusieurs objets et les dépendances spatio-temporelles.

### 7.3. Robustesse

Comparer les résultats obtenus à partir des trajectoires GT et de celles du tracker VIDETICS.

### 7.4. Performance d'exécution

Analyser la latence, le débit en FPS et la consommation des ressources matérielles.

### 7.5. Limites

Documenter les problèmes rencontrés :
- incompatibilités de données ;
- dépendances logicielles ;
- difficultés d'entraînement ;
- indisponibilité de poids préentraînés ;
- contraintes matérielles ;
- différences entre les protocoles des modèles.

## 8. Synthèse des résultats

Cette section présentera les principaux enseignements du benchmark après validation des mesures.

| Critère | Modèle le plus performant | Justification |
|---|---|---|
| Précision moyenne (ADE) | À déterminer | À compléter |
| Précision finale (FDE) | À déterminer | À compléter |
| Robustesse aux imperfections du suivi | À déterminer | À compléter |
| Rapidité d'inférence | À déterminer | À compléter |
| Consommation des ressources | À déterminer | À compléter |
| Facilité d'intégration | À déterminer | À compléter |

Il est possible qu'aucun modèle ne soit optimal sur tous les critères. Les compromis devront être explicités.

## 9. Limites de l'évaluation

Les résultats seront interprétés en tenant compte :
- du nombre de séquences et de trajectoires évaluées ;
- de la diversité des scènes ;
- des classes d'objets disponibles ;
- des conditions d'entraînement et de test ;
- des différences éventuelles entre les architectures ;
- des contraintes de reproductibilité.

Les performances rapportées dans les publications scientifiques seront distinguées des mesures réalisées dans le cadre du projet DIPLOME.

## 10. Conclusion

La conclusion du benchmark sera rédigée après l'analyse des résultats expérimentaux.

Elle devra identifier les modèles les plus adaptés au besoin fonctionnel, justifier les choix retenus et préciser les conditions nécessaires à une éventuelle intégration dans une architecture de vidéo-analyse.

Les recommandations finales seront présentées dans le document `05_recommandations.md`.