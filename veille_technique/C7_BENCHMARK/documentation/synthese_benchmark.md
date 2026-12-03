# C7 – Synthèse du benchmark

## 1. Objectif

Cette synthèse regroupe les résultats de l'étude comparative des méthodes d'intelligence artificielle appliquées à l'analyse temporelle des trajectoires d'objets dans les flux vidéo.

Elle s'inscrit dans le cadre du sujet A3 :

« Analyse temporelle des trajectoires d’objets dans les flux vidéo par l’intelligence artificielle : suivi multi-objets, extraction de caractéristiques spatio-temporelles et prédiction de mouvement ».

Le benchmark couvre les trois axes techniques :

- Suivi multi-objets ;
- Extraction de caractéristiques spatio-temporelles ;
- Prédiction de mouvement.

## 2. Synthèse des trois axes

### 2.1. Suivi multi-objets

L'étude du suivi multi-objets porte sur les méthodes permettant de détecter plusieurs objets, d'associer leurs détections entre les images et de maintenir leurs identités au cours du temps.

Les principaux critères de comparaison sont HOTA, MOTA, IDF1, ID Switches et FPS.

**Résultats du benchmark :**
À compléter après l'analyse comparative des méthodes étudiées.

### 2.2. Extraction de caractéristiques spatio-temporelles

L'étude porte sur les méthodes permettant de transformer les trajectoires en informations exploitables, notamment les positions, les vitesses, les directions, les accélérations et les interactions entre objets.

Les critères de comparaison concernent la précision des caractéristiques extraites, leur stabilité temporelle et leur capacité à représenter les relations entre objets.

**Résultats du benchmark :**
À compléter après l'analyse comparative des méthodes étudiées.

### 2.3. Prédiction de mouvement

L'étude porte sur les méthodes permettant d'estimer les positions et les trajectoires futures des objets à partir de leur historique de déplacement.

Les principaux critères de comparaison sont ADE, FDE, RMSE et Miss Rate, en tenant compte de l'horizon de prédiction.

**Résultats du benchmark :**
À compléter après l'analyse comparative des méthodes étudiées.

## 3. Complémentarité des trois axes

Les trois axes sont complémentaires et interviennent dans une chaîne d'analyse temporelle :

1. Le suivi multi-objets fournit les identités et les trajectoires des objets dans les séquences vidéo.
2. L'extraction de caractéristiques spatio-temporelles transforme ces trajectoires en informations décrivant les déplacements et les interactions.
3. La prédiction de mouvement exploite les informations historiques pour estimer les déplacements futurs.

Cette complémentarité permet d'envisager une approche globale de l'analyse temporelle des trajectoires d'objets.

## 4. Tableau de synthèse

| Axe | Objectif principal | Métriques principales | Méthodes retenues |
|---|---|---|---|
| Suivi multi-objets | Maintenir les identités et les trajectoires | HOTA, MOTA, IDF1 | À compléter |
| Extraction spatio-temporelle | Caractériser les déplacements et interactions | MAE, RMSE, erreur angulaire | À compléter |
| Prédiction de mouvement | Estimer les déplacements futurs | ADE, FDE, Miss Rate | À compléter |

## 5. Critères de sélection des solutions

Le choix des méthodes pour la suite du projet repose sur plusieurs critères :

- Pertinence par rapport aux objectifs du sujet A3 ;
- Qualité des résultats expérimentaux ;
- Robustesse dans différentes conditions vidéo ;
- Temps de calcul et ressources nécessaires ;
- Disponibilité des implémentations ;
- Facilité de paramétrage et d'intégration ;
- Compatibilité avec les autres composants de la chaîne de traitement.

Les résultats sont interprétés en tenant compte des différences entre les jeux de données et les protocoles expérimentaux.

## 6. Limites du benchmark

Les comparaisons peuvent être limitées par :

- Les différences entre les jeux de données ;
- Les protocoles d'évaluation propres à chaque publication ;
- Les configurations matérielles utilisées ;
- L'absence de code ou de données expérimentales accessibles ;
- L'utilisation de métriques différentes selon les tâches.

Les résultats publiés ne sont donc pas systématiquement directement comparables.

## 7. Exploitation des résultats dans C8

Les conclusions du benchmark servent de base aux choix techniques réalisés dans le cadre de C8.

Elles permettent notamment de justifier :

- Les méthodes de suivi multi-objets à étudier ou à intégrer ;
- Les caractéristiques spatio-temporelles à extraire ;
- Les approches de prédiction de mouvement à envisager ;
- Les paramètres et les contraintes de performance à prendre en compte.

Les méthodes effectivement retenues seront précisées à partir des résultats du benchmark et des contraintes du projet.

## 8. Conclusion générale

Le benchmark permet de structurer l'étude des méthodes existantes selon les trois axes du sujet A3.

Il met en évidence leur complémentarité et fournit une base méthodologique pour orienter les choix techniques du projet.

Les conclusions définitives seront établies après la comparaison documentée des méthodes et l'analyse de leur adéquation avec les objectifs et les contraintes de mise en œuvre.