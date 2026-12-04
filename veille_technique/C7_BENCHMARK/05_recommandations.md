# Recommandations — Sélection des modèles de prédiction de trajectoires

## 1. Objectif

Ce document formalise les recommandations issues du benchmark des modèles de prédiction de trajectoires réalisé dans le cadre du projet A3.

L'objectif est d'identifier les solutions les plus adaptées au besoin fonctionnel :

**Analyser l'évolution temporelle du mouvement des objets dans les flux vidéo et prédire leurs positions ou trajectoires futures à partir de leurs déplacements observés.**

La recommandation prend en compte les trois axes techniques du sujet A3 :
- suivi multi-objets ;
- extraction de caractéristiques spatio-temporelles ;
- prédiction de mouvement.

Les conclusions définitives seront formulées après l'exécution et l'analyse des expériences.

## 2. Besoin fonctionnel

Le système recherché doit pouvoir exploiter des trajectoires issues du suivi vidéo afin de :

- analyser les positions successives des objets ;
- caractériser leur évolution temporelle ;
- exploiter les informations de vitesse, de direction et de déplacement ;
- prendre en compte, lorsque cela est possible, les interactions entre plusieurs objets ;
- prédire les positions futures ;
- fournir des résultats exploitables dans une architecture de vidéo-analyse.

La solution doit également présenter un niveau de performance compatible avec les contraintes d'exécution et d'intégration.

## 3. Solutions étudiées

| Solution | Type | Rôle dans le projet |
|---|---|---|
| AgentFormer | Transformer temporel et multi-agents | Candidat principal |
| SingularTrajectory | Modèle de diffusion pour la prédiction de trajectoires | Candidat principal |
| Kalman Filter | Méthode classique | Baseline existant dans le tracker VIDETICS |
| MTP-STG | Spatio-Temporal Graph Transformer | Référence documentaire exploratoire |

AgentFormer et SingularTrajectory constituent les candidats prévus pour le benchmark expérimental.

Le filtre de Kalman est déjà intégré au tracker VIDETICS et sera utilisé comme référence lorsque les conditions de comparaison le permettent.

MTP-STG reste une référence scientifique exploratoire, car sa reproductibilité expérimentale n'a pas été établie.

## 4. Critères de recommandation

La sélection finale repose sur les critères suivants :

| Critère | Importance | Éléments à analyser |
|---|---|---|
| Précision | Élevée | ADE, FDE et métriques multimodales |
| Analyse temporelle | Élevée | Exploitation de l'historique des déplacements |
| Interactions spatiales | Élevée | Prise en compte des relations entre objets |
| Robustesse | Élevée | Comportement face aux trajectoires imparfaites |
| Rapidité | Élevée | Latence et FPS |
| Ressources matérielles | Moyenne à élevée | RAM et VRAM |
| Compatibilité | Élevée | Formats et caractéristiques des données |
| Reproductibilité | Élevée | Code, poids, dépendances et documentation |
| Licence | Élevée | Conditions d'utilisation et d'intégration |
| Complexité d'intégration | Moyenne à élevée | Adaptation à l'architecture existante |

L'importance relative des critères pourra être ajustée selon les contraintes du besoin fonctionnel.

## 5. Résultats à prendre en compte

La recommandation finale devra s'appuyer sur les éléments suivants :

- résultats du scénario A à partir des annotations GT ;
- résultats du scénario B à partir des trajectoires du tracker ;
- comparaison des erreurs ADE et FDE ;
- performances d'exécution ;
- consommation des ressources ;
- compatibilité des entrées ;
- disponibilité des modèles et de leurs poids ;
- conditions de licence ;
- difficultés rencontrées pendant l'expérimentation.

Les résultats publiés par les auteurs serviront de références documentaires, mais ne remplaceront pas les mesures réalisées dans le protocole commun du projet.

## 6. Comparaison avec le tracker VIDETICS et le baseline Kalman

Le tracker VIDETICS constitue une infrastructure de production de trajectoires et un outil d'évaluation complémentaire.

Sa structure existante a été substantiellement modifiée et enrichie dans le cadre de l'alternance, notamment par l'intégration du filtre de Kalman, de l'association hongroise, du gating et du ReID.

Le filtre de Kalman déjà intégré constitue une référence classique pour situer les performances des modèles d'intelligence artificielle.

Il ne fait pas l'objet d'une nouvelle implémentation ni d'un benchmark indépendant.

Les recommandations devront distinguer :
- la qualité des trajectoires produites par le suivi ;
- la qualité de l'analyse temporelle ;
- la précision de la prédiction des positions futures.

Cette distinction permet de ne pas attribuer automatiquement au modèle prédictif les erreurs provenant du suivi.

## 7. Tableau de décision finale

Ce tableau sera complété après les expérimentations.

| Critère | AgentFormer | SingularTrajectory | Kalman Filter |
|---|---|---|---|
| ADE | À mesurer | À mesurer | À vérifier |
| FDE | À mesurer | À mesurer | À vérifier |
| Analyse temporelle | À évaluer | À évaluer | Modèle classique |
| Interactions entre objets | À évaluer | À évaluer | Non modélisées explicitement |
| Latence | À mesurer | À mesurer | Résultats existants à vérifier |
| Consommation des ressources | À mesurer | À mesurer | Résultats existants à vérifier |
| Reproductibilité | À vérifier dans l'environnement | À vérifier dans l'environnement | Implémentation existante |
| Intégration | À évaluer | À évaluer | Déjà intégré au tracker |

MTP-STG fera l'objet d'une appréciation documentaire séparée tant que son implémentation reproductible n'est pas disponible.

## 8. Recommandations envisagées

Les recommandations définitives devront répondre aux questions suivantes :

1. Quel modèle présente le meilleur compromis entre précision et coût de calcul ?
2. Quel modèle exploite le mieux les dépendances temporelles et les interactions entre objets ?
3. Quel modèle reste le plus robuste lorsque les trajectoires proviennent du tracker ?
4. Quelle solution est la plus compatible avec les données et l'architecture existantes ?
5. Quelles contraintes de licence ou de ressources limitent une intégration professionnelle ?

Une recommandation pourra privilégier un modèle différent selon le scénario d'utilisation.

Par exemple, une solution peut être adaptée à une analyse approfondie hors ligne, tandis qu'une autre peut être plus pertinente pour une prédiction avec des contraintes de latence.

Ces choix ne seront confirmés qu'à partir des résultats effectivement obtenus.

## 9. Limites et perspectives

Les recommandations devront tenir compte :
- de la diversité limitée ou inégale des datasets disponibles ;
- des différences entre les domaines de prise de vue ;
- des contraintes de disponibilité des poids et des données ;
- de la dépendance de certains modèles aux informations visuelles de la scène ;
- de la différence entre les résultats expérimentaux et les conditions réelles de production.

Les perspectives pourront inclure :
- l'amélioration de la préparation des trajectoires ;
- l'intégration de caractéristiques spatio-temporelles supplémentaires ;
- l'étude des interactions entre objets ;
- l'évaluation sur de nouvelles séquences ;
- l'intégration progressive du modèle retenu dans un pipeline de vidéo-analyse.

## 10. Conclusion

La recommandation finale identifiera la ou les solutions les plus adaptées au besoin fonctionnel, en tenant compte des performances mesurées, de la reproductibilité, des contraintes techniques et des possibilités d'intégration.

Elle devra également préciser les limites des expérimentations et les conditions dans lesquelles les conclusions peuvent être généralisées.

Le choix final ne reposera pas uniquement sur la précision des prédictions, mais sur un compromis entre qualité, robustesse, rapidité, ressources et faisabilité d'intégration.