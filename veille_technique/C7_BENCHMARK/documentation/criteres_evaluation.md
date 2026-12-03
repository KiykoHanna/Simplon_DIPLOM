# C7 – Critères d'évaluation du benchmark

## 1. Objectif

Ce document définit les critères et les métriques utilisés pour comparer les méthodes étudiées dans le cadre du sujet A3 :

« Analyse temporelle des trajectoires d’objets dans les flux vidéo par l’intelligence artificielle : suivi multi-objets, extraction de caractéristiques spatio-temporelles et prédiction de mouvement ».

Les critères sont adaptés aux objectifs spécifiques de chaque axe. Les métriques issues de tâches différentes ne sont pas directement comparables.

## 2. Critères transversaux

Les méthodes sont étudiées selon les critères suivants :

- **Précision :** qualité des résultats obtenus pour la tâche considérée.
- **Robustesse :** capacité à fonctionner dans des conditions complexes, notamment en présence d'occultations, de mouvements rapides ou de changements d'apparence.
- **Temps de calcul :** durée nécessaire au traitement des données.
- **Ressources matérielles :** consommation de mémoire et besoins en ressources de calcul.
- **Reproductibilité :** disponibilité du code, des données et des protocoles expérimentaux.
- **Applicabilité :** adéquation avec les contraintes d'utilisation du projet.

## 3. Évaluation du suivi multi-objets

Le suivi multi-objets est évalué à partir de métriques mesurant la qualité de détection, l'association des objets et la stabilité de leurs identifiants.

| Métrique | Signification |
|---|---|
| HOTA | Évalue conjointement la détection et l'association des identités |
| MOTA | Mesure les erreurs de détection, les fausses détections et les changements d'identité |
| IDF1 | Évalue la précision de l'identification des objets suivis |
| ID Switches (IDSW) | Nombre de changements d'identité au cours du suivi |
| FPS | Nombre d'images traitées par seconde |

HOTA, MOTA et IDF1 permettent d'étudier différents aspects de la qualité du suivi. Le nombre d'ID Switches complète cette analyse en mettant en évidence les pertes de continuité des identités.

## 4. Évaluation de l'extraction de caractéristiques spatio-temporelles

L'évaluation porte sur la qualité des caractéristiques extraites à partir des trajectoires et leur capacité à représenter les mouvements des objets.

Les critères étudiés comprennent :

- **Erreur de position :** différence entre les positions estimées et les positions de référence ;
- **Erreur de vitesse :** différence entre les vitesses estimées et les vitesses de référence ;
- **Erreur de direction :** écart angulaire entre la direction estimée et la direction réelle ;
- **Erreur d'accélération :** différence entre les accélérations estimées et les valeurs de référence ;
- **Continuité temporelle :** capacité à produire des caractéristiques cohérentes au cours du temps ;
- **Qualité des interactions :** capacité à représenter les relations spatiales et temporelles entre plusieurs objets.

Lorsque des données de référence sont disponibles, les erreurs peuvent être quantifiées à l'aide de métriques telles que MAE et RMSE.

## 5. Évaluation de la prédiction de mouvement

La prédiction de mouvement est évaluée en comparant les positions ou les trajectoires prédites avec les trajectoires réellement observées.

| Métrique | Signification |
|---|---|
| ADE (Average Displacement Error) | Erreur moyenne de distance entre les positions prédites et réelles |
| FDE (Final Displacement Error) | Erreur de distance à la dernière position de l'horizon de prédiction |
| RMSE | Racine de l'erreur quadratique moyenne des positions prédites |
| Miss Rate | Proportion de prédictions dépassant un seuil d'erreur défini |

L'horizon temporel de prédiction, le nombre de trajectoires prédites et les conditions expérimentales doivent également être pris en compte.

## 6. Comparaison des performances techniques

En complément de la qualité des résultats, les méthodes sont étudiées selon leurs contraintes d'exécution :

- Temps d'inférence ;
- Débit de traitement en FPS, lorsque cette mesure est pertinente ;
- Consommation de mémoire ;
- Utilisation du CPU et du GPU ;
- Complexité de mise en œuvre ;
- Disponibilité des modèles pré-entraînés et des dépendances.

## 7. Précautions d'interprétation

Les résultats expérimentaux sont interprétés en tenant compte des conditions dans lesquelles ils ont été obtenus.

Une comparaison directe nécessite notamment des jeux de données, des protocoles d'évaluation et des configurations matérielles comparables.

Les métriques spécifiques à un axe ne doivent pas être utilisées pour établir un classement global entre des méthodes qui réalisent des tâches différentes.

Lorsque certaines métriques ne sont pas disponibles, cette absence est indiquée dans l'analyse plutôt que remplacée par une estimation.