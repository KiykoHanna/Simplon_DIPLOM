# Kalman Filter — baseline classique existant

## 1. Identification

- **Méthode :** filtre de Kalman
- **Type :** méthode classique d'estimation et de prédiction d'état
- **Rôle dans le projet :** baseline de référence pour la prédiction de mouvement
- **Intégration :** tracker VIDETICS existant, substantiellement modifié et enrichi dans le cadre de l'alternance.

Le filtre de Kalman est déjà intégré dans le tracker VIDETICS. Son utilisation dans le projet DIPLOME ne nécessite donc ni nouvelle implémentation ni développement d'un module indépendant.

## 2. Principe de fonctionnement

Le filtre de Kalman estime l'état d'un objet à partir de ses observations successives.

Dans le contexte du suivi vidéo, l'état peut notamment contenir :
- la position de l'objet ;
- sa vitesse ;
- éventuellement d'autres paramètres décrivant son mouvement.

Le fonctionnement repose sur deux étapes :

1. **Prédiction :** estimation de l'état suivant à partir de l'état précédent et du modèle de mouvement.
2. **Correction :** mise à jour de cette estimation à partir de la nouvelle observation disponible.

Cette approche permet de maintenir une estimation du mouvement même lorsque les observations sont bruitées ou temporairement imprécises.

## 3. Rôle dans le tracker VIDETICS

Le tracker VIDETICS repose sur une structure existante qui a été substantiellement modifiée et enrichie dans le cadre de l'alternance.

Les évolutions intégrées comprennent notamment :
- le filtre de Kalman pour l'estimation de l'état et du mouvement ;
- l'algorithme hongrois pour l'association des détections aux trajectoires ;
- le mécanisme de gating pour limiter les associations incompatibles ;
- le ReID pour contribuer à la réidentification des objets.

Le tracker constitue ainsi un outil permettant de produire des trajectoires à partir des détections vidéo.

Dans le cadre du C7, son rôle principal est de fournir des trajectoires observées et de permettre une évaluation complémentaire des modèles de prédiction dans des conditions proches de l'utilisation réelle.

Le tracker VIDETICS n'est pas le sujet central du benchmark : l'étude porte principalement sur les modèles capables d'analyser les trajectoires et de prédire les positions futures.

## 4. Rôle du filtre de Kalman dans le benchmark

Le filtre de Kalman est utilisé comme **baseline classique**, afin de disposer d'un point de comparaison avec les modèles d'intelligence artificielle étudiés.

Il permet de situer les performances des approches plus complexes par rapport à une méthode d'estimation et de prédiction fondée sur un modèle de mouvement classique.

Les résultats déjà disponibles dans le tracker pourront être exploités comme référence, sous réserve de vérifier la compatibilité des conditions d'évaluation :
- mêmes séquences ou données comparables ;
- même historique disponible en entrée ;
- même horizon de prédiction ;
- mêmes unités et système de coordonnées ;
- mêmes métriques d'évaluation.

Si ces conditions ne sont pas réunies, les résultats seront présentés séparément et aucune comparaison directe ne sera revendiquée.

## 5. Limites

Le filtre de Kalman repose sur un modèle mathématique de l'évolution de l'état. Dans sa forme classique, il ne modélise pas directement :
- les interactions complexes entre plusieurs objets ;
- les changements brusques de comportement ;
- les intentions ou objectifs des personnes ;
- les contraintes sémantiques de l'environnement ;
- plusieurs futurs possibles pour une même trajectoire.

Ces limites justifient l'étude de modèles d'intelligence artificielle capables d'exploiter des dépendances temporelles et des interactions spatio-temporelles plus complexes.

## 6. Décision pour le C7

**Statut : baseline classique existant, conservé comme référence de comparaison.**

Le filtre de Kalman est déjà intégré au tracker VIDETICS. Aucune nouvelle implémentation et aucun benchmark indépendant supplémentaire ne sont prévus pour cette méthode.

Les résultats existants seront utilisés comme point de référence lorsque les conditions expérimentales permettront une comparaison cohérente avec les modèles de prédiction étudiés.

## 7. Références

- Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems*. Journal of Basic Engineering, 82(1), 35–45.
- Welch, G., & Bishop, G. *An Introduction to the Kalman Filter*. University of North Carolina at Chapel Hill.