# Protocole expérimental — Benchmark des modèles de prédiction de trajectoires

## 1. Objectif

Ce protocole définit les étapes nécessaires à l'évaluation expérimentale des modèles de prédiction de trajectoires dans le cadre du projet A3.

L'objectif est de comparer des approches existantes capables d'exploiter l'historique des déplacements d'objets et de prédire leurs positions futures.

Le benchmark porte principalement sur deux modèles d'intelligence artificielle :
- AgentFormer ;
- SingularTrajectory.

Le filtre de Kalman déjà intégré au tracker VIDETICS constitue une référence classique complémentaire. MTP-STG reste une solution étudiée sur le plan documentaire, dont la reproductibilité expérimentale n'est pas établie.

## 2. Périmètre expérimental

L'expérimentation est organisée en deux scénarios.

### Scénario A — Prédiction à partir des annotations GT

Ce scénario constitue le benchmark principal.

Les modèles reçoivent des trajectoires construites à partir des annotations de référence. Cela permet d'évaluer leurs capacités de prédiction sans introduire directement les erreurs du suivi.

### Scénario B — Prédiction à partir des trajectoires du tracker

Ce scénario constitue une évaluation complémentaire.

Les modèles reçoivent les trajectoires produites par le tracker VIDETICS. L'objectif est d'étudier leur comportement lorsque les historiques de déplacement contiennent des imperfections issues du suivi.

Les deux scénarios seront analysés séparément.

## 3. Modèles étudiés

| Méthode | Type | Rôle |
|---|---|---|
| AgentFormer | Transformer temporel et multi-agents | Modèle IA principal |
| SingularTrajectory | Prédiction fondée sur la diffusion | Modèle IA principal |
| Kalman Filter | Filtre classique | Baseline existant |
| MTP-STG | Spatio-Temporal Graph Transformer | Référence documentaire exploratoire |

La disponibilité du code, des poids et des dépendances sera vérifiée avant toute intégration expérimentale.

## 4. Préparation de l'environnement

Les étapes préalables comprennent :

1. Vérifier la structure réelle des tables PostgreSQL.
2. Identifier les colonnes nécessaires aux trajectoires.
3. Vérifier les fréquences d'images des séquences.
4. Identifier les classes d'objets compatibles avec les modèles.
5. Vérifier les formats de données attendus par AgentFormer et SingularTrajectory.
6. Préparer un environnement Python isolé.
7. Installer les dépendances nécessaires.
8. Vérifier la disponibilité des poids préentraînés et les conditions de licence.

Les environnements des modèles peuvent nécessiter des versions différentes de Python, PyTorch et CUDA. Ils doivent être isolés si leurs dépendances sont incompatibles.

## 5. Préparation des données

### 5.1. Extraction

Les annotations GT seront extraites de PostgreSQL avec les informations nécessaires à la reconstruction des trajectoires.

Les résultats du tracker seront extraits séparément pour le scénario B.

### 5.2. Construction des trajectoires

Les bounding boxes seront converties en coordonnées centrales :

\[
x_c = x + \frac{w}{2}
\]

\[
y_c = y + \frac{h}{2}
\]

Les positions seront regroupées par séquence et par identifiant d'objet, puis triées chronologiquement.

### 5.3. Contrôle qualité

Les contrôles porteront notamment sur :
- les identifiants manquants ou incohérents ;
- les frames dupliquées ;
- les coordonnées invalides ;
- les trajectoires trop courtes ;
- les interruptions temporelles ;
- les différences de fréquence d'images.

Les règles de filtrage seront documentées et appliquées de manière cohérente.

## 6. Définition des fenêtres temporelles

Pour chaque trajectoire, une partie historique sera utilisée comme entrée et une partie future comme référence.

Les durées d'observation et de prédiction seront définies en secondes.

Le nombre de frames correspondant sera déterminé selon la fréquence d'images de chaque séquence.

Les mêmes durées devront être utilisées pour les modèles comparés, dans la mesure où leurs architectures le permettent.

Les éventuelles adaptations nécessaires seront documentées.

## 7. Séparation des ensembles

Les séquences vidéo seront réparties en ensembles :
- entraînement ;
- validation ;
- test.

La séparation sera effectuée au niveau des séquences et non par tirage aléatoire de frames.

Cette organisation vise à éviter qu'un même contexte vidéo soit présent simultanément dans les ensembles d'entraînement et de test.

Les proportions et les séquences affectées à chaque ensemble seront enregistrées dans la configuration expérimentale.

## 8. Entraînement et adaptation

Pour chaque modèle, deux possibilités seront étudiées :

- utilisation des poids préentraînés disponibles ;
- adaptation ou réentraînement lorsque les données et les ressources le permettent.

La stratégie retenue dépendra des conditions de licence, des formats d'entrée et des ressources matérielles.

Les paramètres d'entraînement, les versions des bibliothèques et les poids utilisés seront documentés afin de permettre la reproductibilité.

Aucun résultat ne sera présenté comme expérimental avant l'exécution effective du protocole.

## 9. Évaluation

Chaque modèle sera évalué sur les mêmes séquences de test et avec les mêmes fenêtres temporelles lorsque cela est possible.

Les métriques principales seront :
- ADE ;
- FDE.

Pour les modèles multimodaux, minADE_K et minFDE_K pourront être ajoutées avec un nombre d'hypothèses identique.

Les performances d'exécution seront également mesurées :
- latence ;
- FPS ;
- RAM ;
- VRAM.

Les résultats seront présentés séparément pour les scénarios A et B.

## 10. Comparaison avec le baseline Kalman

Les résultats existants du filtre de Kalman intégré au tracker VIDETICS seront examinés afin de déterminer s'ils peuvent servir de référence quantitative.

Aucune nouvelle implémentation ni expérience indépendante ne sera réalisée.

La comparaison sera effectuée uniquement si les données, l'historique, l'horizon et les métriques sont compatibles.

Dans le cas contraire, le baseline sera présenté comme une référence complémentaire, sans classement direct.

## 11. Analyse des résultats

L'analyse portera sur :
- la précision moyenne des prédictions ;
- l'erreur sur la position finale ;
- la stabilité des résultats selon les séquences ;
- la sensibilité aux interruptions de trajectoire ;
- la capacité à prendre en compte les interactions entre objets ;
- le coût de calcul ;
- les contraintes d'intégration.

Les écarts entre les scénarios GT et Tracker permettront d'étudier l'influence de la qualité du suivi sur la prédiction.

## 12. Critères de sélection finale

La recommandation finale prendra en compte plusieurs dimensions :

| Critère | Question évaluée |
|---|---|
| Précision | Le modèle prédit-il correctement les positions futures ? |
| Robustesse | Le modèle reste-t-il performant lorsque les trajectoires sont imparfaites ? |
| Rapidité | Le temps d'inférence est-il compatible avec le besoin ? |
| Ressources | Les besoins matériels sont-ils acceptables ? |
| Compatibilité | Le modèle peut-il exploiter les données disponibles ? |
| Reproductibilité | Le code, les poids et les dépendances sont-ils accessibles ? |
| Licence | Les conditions d'utilisation sont-elles compatibles avec le contexte ? |
| Intégration | Le modèle peut-il être intégré dans une architecture existante ? |

La recommandation devra être justifiée par les résultats expérimentaux réellement obtenus et par les contraintes techniques identifiées.

## 13. Livrables expérimentaux

Les livrables prévus sont :

- les scripts d'extraction et de préparation des trajectoires ;
- les configurations des modèles ;
- les scripts d'évaluation ;
- les résultats bruts et agrégés ;
- les tableaux comparatifs ;
- les informations sur l'environnement d'exécution ;
- l'analyse des limites ;
- les recommandations finales.

Ce protocole constitue le cadre de référence pour conduire un benchmark reproductible et cohérent avec les trois axes techniques du sujet A3.