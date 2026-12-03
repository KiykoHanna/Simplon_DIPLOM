# C7 – Benchmark de l'extraction de caractéristiques spatio-temporelles

## 1. Objectif

Ce document présente l'étude comparative des méthodes d'extraction et d'analyse des caractéristiques spatio-temporelles des objets dans les flux vidéo.

L'objectif est d'étudier comment les informations issues des trajectoires permettent de caractériser les déplacements, les comportements et les interactions entre objets.

Cette étude constitue le deuxième axe technique du sujet A3.

## 2. Caractéristiques étudiées

L'analyse porte notamment sur les caractéristiques suivantes :

- **Position :** coordonnées spatiales des objets dans les images ou dans un repère de référence ;
- **Vitesse :** évolution de la position d'un objet au cours du temps ;
- **Direction :** orientation du déplacement ;
- **Accélération :** variation de la vitesse au cours du temps ;
- **Distance relative :** distance entre plusieurs objets ;
- **Déplacement relatif :** évolution de la position d'un objet par rapport à un autre ;
- **Interactions temporelles :** relations entre les déplacements de plusieurs objets au cours du temps.

## 3. Méthodes étudiées

Les approches sont regroupées selon les techniques utilisées :

- **Calcul géométrique :** extraction des caractéristiques à partir des coordonnées des objets et de leurs trajectoires ;
- **Différences temporelles :** estimation des vitesses et accélérations à partir des variations de position ;
- **Analyse des trajectoires :** étude des séquences de positions et des profils de déplacement ;
- **Analyse des relations entre objets :** calcul des distances, déplacements relatifs et interactions ;
- **Approches fondées sur l'apprentissage profond :** extraction automatique de représentations spatio-temporelles à partir des séquences vidéo.

## 4. Critères de comparaison

Les méthodes sont étudiées selon les critères suivants :

- Précision des positions estimées ;
- Fiabilité des vitesses et des directions calculées ;
- Stabilité temporelle des caractéristiques ;
- Capacité à représenter les interactions entre objets ;
- Sensibilité au bruit et aux erreurs de détection ;
- Coût de calcul ;
- Facilité d'intégration dans une chaîne de traitement vidéo.

Lorsque des données de référence sont disponibles, les erreurs de position, de vitesse et de direction peuvent être évaluées à l'aide de MAE, RMSE ou d'erreurs angulaires adaptées.

## 5. Jeux de données et protocoles expérimentaux

L'étude prend en compte les jeux de données permettant d'observer les déplacements et les interactions des objets, notamment :

- MOT17 et MOT20 pour les trajectoires d'objets dans des scènes de foule ;
- DanceTrack pour les déplacements complexes et les interactions ;
- ETH et UCY pour l'étude des trajectoires et des interactions entre piétons.

Les caractéristiques des jeux de données, la fréquence d'échantillonnage et les systèmes de coordonnées sont pris en compte lors de l'interprétation des résultats.

## 6. Tableau comparatif

| Méthode | Caractéristiques extraites | Dataset | Métriques | Résultats | Source |
|---|---|---|---|---|---|
| À compléter | À compléter | À compléter | À compléter | — | — |

Les résultats sont renseignés à partir des publications scientifiques ou des expérimentations documentées. Les informations indisponibles ne sont pas estimées.

## 7. Analyse comparative

L'analyse vise à identifier :

- Les méthodes les plus adaptées à l'extraction des caractéristiques de mouvement ;
- La précision et la stabilité des mesures dans le temps ;
- La capacité à représenter les relations entre plusieurs objets ;
- La sensibilité aux erreurs de suivi et aux variations de fréquence vidéo ;
- Les compromis entre précision, complexité et temps de calcul.

## 8. Conclusion

Les résultats de cette étude permettront d'identifier les méthodes pertinentes pour transformer les trajectoires d'objets en caractéristiques spatio-temporelles exploitables.

Ces caractéristiques constituent une base pour l'analyse temporelle des déplacements et peuvent également servir d'entrée aux méthodes de prédiction de mouvement étudiées dans le troisième axe A3.