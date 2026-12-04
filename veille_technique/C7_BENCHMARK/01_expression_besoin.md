# 01 — Expression du besoin fonctionnel

## 1. Contexte du projet

Le projet porte sur l'analyse temporelle des trajectoires d'objets dans les flux vidéo par l'intelligence artificielle. Il s'inscrit dans la thématique A3 :

**« Analyse temporelle des trajectoires d’objets dans les flux vidéo par l’intelligence artificielle : suivi multi-objets, extraction de caractéristiques spatio-temporelles et prédiction de mouvement ».**

Dans ce contexte, l'objectif est d'identifier et d'évaluer des solutions d'intelligence artificielle préexistantes capables d'exploiter les trajectoires d'objets observées dans une séquence vidéo, d'analyser leur évolution dans le temps et de prédire leurs déplacements futurs.

Le benchmark porte principalement sur les fonctionnalités d'analyse temporelle et de prédiction de mouvement. Le suivi multi-objets constitue une étape préalable permettant d'obtenir les trajectoires nécessaires à ces traitements.

## 2. Besoin fonctionnel

Le besoin consiste à disposer de solutions capables d'exploiter des trajectoires d'objets extraites de séquences vidéo afin de :

- analyser l'évolution de la position des objets au fil des images ;
- extraire des caractéristiques spatio-temporelles, notamment la position, la vitesse, l'accélération et la direction du mouvement ;
- prendre en compte, lorsque cela est pertinent, les relations et interactions entre plusieurs objets ;
- exploiter l'historique des déplacements pour estimer les positions futures ;
- produire une ou plusieurs trajectoires prédites sur un horizon temporel défini ;
- permettre l'évaluation quantitative de la qualité des prédictions.

Le système recherché doit donc dépasser la simple détection ou localisation des objets : il doit exploiter leur évolution temporelle pour caractériser et anticiper leur mouvement.

## 3. Fonctionnalités attendues

| Fonctionnalité | Description |
|---|---|
| Analyse temporelle | Exploiter une séquence de positions successives d'un objet |
| Extraction de caractéristiques | Calculer ou exploiter des informations spatio-temporelles |
| Analyse des interactions | Prendre en compte les relations entre plusieurs trajectoires, si le modèle le permet |
| Prédiction de mouvement | Estimer les positions futures à partir de l'historique observé |
| Évaluation | Comparer les trajectoires prédites aux trajectoires Ground Truth |

## 4. Sources de données

Le projet s'appuie sur une base de données PostgreSQL regroupant plusieurs jeux de données annotés pour le suivi multi-objets.

D'après l'état de la base relevé le 16 novembre 2026, les données disponibles sont les suivantes :

| Jeu de données | Nombre de séquences | Annotations GT |
|---|---:|---:|
| DanceTrack | 65 | 574 078 |
| KITTI Tracking | 50 | 47 262 |
| MOT17 | 7 | 204 701 |
| MOT20 | 4 | 1 336 920 |
| VisDrone-MOT | 7 | 118 127 |
| **Total** | **133** | **2 281 088** |

Les annotations Ground Truth (GT) constituent la source principale pour reconstruire les trajectoires réelles des objets et préparer les données d'entraînement, de validation et de test.

La base contient également 891 359 détections, associées à MOT17 et MOT20 dans l'état observé. Ces détections pourront être exploitées dans une expérimentation complémentaire fondée sur des trajectoires issues du suivi.

La sélection définitive des jeux de données pour chaque modèle sera réalisée après vérification de leur compatibilité avec les formats d'entrée, les classes d'objets et les contraintes temporelles des solutions étudiées.

## 5. Système de suivi existant : VIDETICS Tracker

Le projet s'appuie sur la structure d'un système de suivi multi-objets existant au sein de la plateforme VIDETICS. Cette structure a été largement modifiée et enrichie dans le cadre du travail réalisé pendant l'alternance.

Les évolutions apportées comprennent notamment :

- l'intégration d'un filtre de Kalman pour l'estimation et la prédiction de l'état des objets ;
- l'utilisation de l'algorithme hongrois (*Hungarian Algorithm*) pour l'association entre les détections et les trajectoires ;
- l'ajout de mécanismes de *gating* pour contraindre les associations possibles ;
- l'intégration de mécanismes de ré-identification (*Re-Identification – ReID*).

Ce système permet de suivre les objets au fil des images et de produire des trajectoires exploitables pour les analyses ultérieures.

Dans le cadre du présent benchmark, VIDETICS Tracker n'est pas l'objet principal de la comparaison. Il constitue un outil existant de génération et d'exploitation des trajectoires observées, ainsi qu'un moyen complémentaire de validation des modèles de prédiction de mouvement.

Les détails internes de l'implémentation et le code source ne sont pas présentés dans ce document.

## 6. Baseline de référence : filtre de Kalman

Le filtre de Kalman a déjà été implémenté et intégré au système de suivi multi-objets dans le cadre de l'alternance.

Il constitue une méthode classique de référence (*baseline*) pour l'estimation de l'état et la prédiction de la position des objets.

Il ne sera pas considéré comme un modèle d'intelligence artificielle à benchmarker ni comme une nouvelle solution à implémenter. Ses résultats existants serviront de point de comparaison avec les modèles d'intelligence artificielle étudiés.

Aucune réimplémentation ni expérimentation indépendante du filtre de Kalman n'est prévue dans le cadre de ce travail.

## 7. Solutions d'intelligence artificielle à étudier

Le benchmark porte sur des modèles préexistants susceptibles de répondre au besoin fonctionnel.

Les solutions initialement retenues pour l'étude sont :

| Modèle | Approche | Fonction principale étudiée |
|---|---|---|
| AgentFormer | Transformer | Analyse temporelle des trajectoires et prédiction tenant compte des interactions entre agents |
| SingularTrajectory | Modèle de diffusion | Génération et prédiction de trajectoires futures |
| MTP-STG | Modèle spatio-temporel fondé sur les graphes | Analyse des relations spatio-temporelles et prédiction de mouvement |

Cette sélection constitue une liste initiale de candidats. Leur disponibilité réelle, leurs prérequis techniques, leurs données d'entrée, leurs poids préentraînés, leurs licences et leur reproductibilité devront être vérifiés avant toute intégration expérimentale.

## 8. Périmètre du benchmark

Le travail comprend les activités suivantes :

1. Identifier des modèles d'intelligence artificielle préexistants répondant au besoin fonctionnel.
2. Étudier leurs caractéristiques techniques et leurs conditions d'utilisation.
3. Vérifier leur compatibilité avec les trajectoires disponibles dans la base de données.
4. Définir un protocole commun de préparation des données et d'évaluation.
5. Réaliser des expérimentations sur les modèles retenus, sous réserve de leur faisabilité technique.
6. Comparer les résultats obtenus avec le baseline existant.
7. Formaliser des recommandations argumentées sur les solutions les plus adaptées au besoin.

Le benchmark ne vise pas à développer un nouveau système de suivi multi-objets ni à réimplémenter les composants déjà intégrés dans VIDETICS Tracker.

## 9. Résultat attendu

Le résultat attendu est une comparaison documentée de solutions d'intelligence artificielle capables d'analyser l'évolution temporelle des trajectoires et de prédire les déplacements futurs des objets.

Cette comparaison devra permettre de formuler une ou plusieurs recommandations en tenant compte :

- de la pertinence fonctionnelle des modèles ;
- de la qualité des prédictions ;
- de la compatibilité avec les données disponibles ;
- des performances d'exécution ;
- des ressources matérielles nécessaires ;
- de la complexité d'intégration et des conditions de réutilisation.

Les recommandations finales seront fondées sur les caractéristiques vérifiées des solutions et sur les résultats expérimentaux effectivement obtenus.