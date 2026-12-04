# Architecture des données et préparation des trajectoires

## 1. Objectif

Cette annexe décrit la préparation des données nécessaires à l'évaluation des modèles de prédiction de trajectoires dans le cadre du benchmark C7.

L'objectif est de transformer les annotations et les résultats de suivi disponibles dans PostgreSQL en séries temporelles exploitables par les modèles de prédiction.

Deux sources de trajectoires sont distinguées :
- les annotations de référence (*Ground Truth* ou GT) ;
- les trajectoires produites par le tracker VIDETICS.

Cette séparation permet d'évaluer les modèles dans des conditions contrôlées, puis dans des conditions plus proches d'une utilisation réelle.

## 2. Sources de données disponibles

L'état de la base PostgreSQL observé le 16 novembre 2026 présentait les jeux de données suivants :

| Dataset | Séquences | Annotations GT | Détections enregistrées |
|---|---:|---:|---:|
| DanceTrack | 65 | 574 078 | 0 |
| KITTI Tracking | 50 | 47 262 | 0 |
| MOT17 | 7 | 204 701 | 230 216 |
| MOT20 | 4 | 1 336 920 | 661 143 |
| VisDrone-MOT | 7 | 118 127 | 0 |
| **Total** | **133** | **2 281 088** | **891 359** |

Les cinq jeux de données disposent d'annotations GT dans cet état de la base. Les détections enregistrées sont présentes uniquement pour MOT17 et MOT20.

L'absence de détections enregistrées pour les autres jeux de données ne signifie pas l'absence d'annotations GT. Elle indique uniquement que les résultats de détection correspondants n'étaient pas enregistrés dans cette base au moment de l'observation.

Ces chiffres constituent un instantané de la base au 16 novembre 2026 et ne doivent pas être considérés comme des statistiques actualisées en temps réel.

## 3. Sources de trajectoires

### 3.1. Trajectoires issues des annotations GT

Les annotations GT représentent les positions de référence des objets dans chaque frame.

Elles constituent la source principale pour le premier scénario expérimental.

Les informations nécessaires comprennent notamment :
- l'identifiant de la séquence ;
- l'identifiant de l'objet (*track_id*) ;
- le numéro de frame ;
- les coordonnées de la bounding box ;
- les dimensions de la bounding box ;
- la classe de l'objet ;
- les éventuelles informations de visibilité ou de validité.

Les noms et types exacts des colonnes devront être vérifiés dans le schéma réel de la base avant l'implémentation.

### 3.2. Trajectoires issues du tracker VIDETICS

Les résultats du tracker VIDETICS représentent les trajectoires obtenues à partir des détections et de leur association au fil des frames.

Ils constituent une source complémentaire pour le second scénario expérimental.

Ces trajectoires peuvent contenir des imperfections absentes des annotations GT :
- bruit de localisation ;
- interruptions ;
- changements ou pertes d'identité ;
- associations incorrectes ;
- variations du nombre d'observations disponibles.

L'utilisation de ces données permet d'étudier l'influence de la qualité du suivi sur la prédiction du mouvement.

## 4. Construction des trajectoires

Pour chaque objet, une trajectoire est constituée d'une série de positions ordonnées dans le temps.

Lorsque les annotations contiennent les coordonnées d'une bounding box :

- `bbox_left` : coordonnée horizontale du coin supérieur gauche ;
- `bbox_top` : coordonnée verticale du coin supérieur gauche ;
- `bbox_width` : largeur ;
- `bbox_height` : hauteur.

Le centre de la bounding box est calculé ainsi :

\[
x_c = bbox\_left + \frac{bbox\_width}{2}
\]

\[
y_c = bbox\_top + \frac{bbox\_height}{2}
\]

La trajectoire d'un objet peut alors être représentée par :

\[
T_i = [(x_1,y_1), (x_2,y_2), \ldots, (x_n,y_n)]
\]

Chaque position doit être associée à son numéro de frame et à la fréquence d'images de la séquence.

Cette représentation fournit une entrée commune aux modèles de prédiction fondés sur les coordonnées historiques.

## 5. Préparation et contrôle des données

Avant l'entraînement ou l'évaluation, les données doivent faire l'objet de plusieurs vérifications :

1. Vérifier la cohérence des identifiants de séquence et d'objet.
2. Trier les observations par numéro de frame.
3. Détecter les doublons et les coordonnées invalides.
4. Identifier les trajectoires trop courtes pour les fenêtres temporelles retenues.
5. Mesurer les interruptions et les écarts entre observations.
6. Vérifier la fréquence d'images de chaque séquence.
7. Filtrer les classes d'objets compatibles avec les modèles étudiés.
8. Convertir les coordonnées dans un format commun.

Les séquences ne doivent pas être mélangées sans tenir compte de leurs fréquences d'images et de leurs systèmes de coordonnées.

Les fenêtres temporelles d'entrée et de prédiction devront être définies de manière cohérente pour tous les modèles comparés.

## 6. Deux scénarios expérimentaux

### Scénario A — Prédiction à partir des annotations GT

**Objectif :** évaluer les capacités intrinsèques des modèles de prédiction de trajectoires à partir d'historiques de déplacement de référence.

Pipeline :

1. Charger les annotations GT.
2. Construire les trajectoires à partir des centres des bounding boxes.
3. Sélectionner des historiques de longueur définie.
4. Utiliser les positions historiques comme entrées.
5. Prédire les positions futures.
6. Comparer les prédictions aux positions GT correspondantes.
7. Calculer les métriques ADE et FDE.

Ce scénario limite l'influence des erreurs de détection et de suivi.

Il constitue le scénario principal du benchmark.

### Scénario B — Prédiction à partir des trajectoires du tracker

**Objectif :** évaluer les modèles dans des conditions plus proches d'un fonctionnement opérationnel.

Pipeline :

1. Charger les trajectoires produites par le tracker VIDETICS.
2. Vérifier la continuité et la qualité des trajectoires.
3. Construire les historiques de positions disponibles.
4. Générer les prédictions futures.
5. Associer les trajectoires prédites aux références GT correspondantes.
6. Calculer les métriques lorsque l'association et l'alignement temporel sont suffisamment fiables.

Ce scénario permet d'étudier la sensibilité des modèles aux imperfections du suivi.

L'association entre les identifiants du tracker et ceux de la GT doit être traitée explicitement : les identifiants ne sont pas nécessairement identiques.

## 7. Séparation des données

La séparation entre les ensembles d'entraînement, de validation et de test doit être réalisée au niveau des séquences vidéo, et non au niveau de frames choisies aléatoirement.

Cette méthode limite les fuites de données entre les ensembles.

Les séquences utilisées pour tester un modèle ne doivent pas avoir servi à son entraînement ou à sa validation.

Lorsque les jeux de données sont combinés, leur répartition et leur domaine doivent être documentés.

## 8. Compatibilité des modèles

Les modèles sélectionnés ne présentent pas nécessairement les mêmes exigences en matière d'entrées.

| Modèle | Entrées principales | Adaptation nécessaire |
|---|---|---|
| AgentFormer | Historiques de trajectoires et interactions entre agents | Préparation des séquences et des interactions |
| SingularTrajectory | Historiques de trajectoires et informations contextuelles de scène selon la configuration | Adaptation des données et préparation éventuelle du contexte visuel |
| MTP-STG | Trajectoires, suivi et caractéristiques sémantiques de la scène | Pipeline spécifique ; reproductibilité non établie |
| Kalman Filter | État estimé à partir des observations précédentes | Résultats existants du tracker, sans nouvelle implémentation |

Les comparaisons directes ne seront réalisées que lorsque les entrées, les horizons de prédiction et les conditions d'évaluation seront compatibles.

## 9. Architecture générale

Le traitement des données suit le schéma conceptuel suivant :

```text
                    PostgreSQL
                         |
             +-----------+-----------+
             |                       |
        Annotations GT        Résultats Tracker
             |                       |
      Construction des       Contrôle qualité et
       trajectoires GT        construction des
             |                 trajectoires
             |                       |
             +-----------+-----------+
                         |
               Préparation commune
             (coordonnées, temps, fenêtres)
                         |
               +---------+---------+
               |                   |
        Scénario A : GT      Scénario B : Tracker
               |                   |
        Modèles prédictifs   Modèles prédictifs
               |                   |
               +---------+---------+
                         |
                  Évaluation
                 ADE / FDE
                         |
              Analyse comparative
```

## 10. Limites et précautions

- Les statistiques de la base correspondent à un instantané daté.
- Le schéma exact des tables et les noms de colonnes doivent être confirmés avant le développement.
- Les différents datasets peuvent présenter des classes, des fréquences d'images et des caractéristiques de scène différentes.
- Les trajectoires GT et celles du tracker ne doivent pas être confondues.
- L'association des identités entre tracker et GT nécessite une méthode fiable.
- Les modèles utilisant des images ou des cartes sémantiques peuvent nécessiter des données supplémentaires.
- Les résultats obtenus sur les trajectoires GT et les trajectoires du tracker doivent être présentés séparément.

Cette architecture permet de distinguer la qualité intrinsèque de la prédiction de trajectoires de sa robustesse face aux imperfections du suivi multi-objets.