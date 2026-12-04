# 02 — Méthodologie du benchmark

## 1. Objectif de la méthodologie

Cette méthodologie définit les critères utilisés pour identifier, sélectionner et comparer des solutions d'intelligence artificielle préexistantes répondant au besoin fonctionnel décrit dans le document `01_expression_besoin.md`.

Le benchmark porte sur l'analyse temporelle des trajectoires d'objets, l'extraction de caractéristiques spatio-temporelles et la prédiction de mouvement.

L'objectif est d'évaluer la pertinence fonctionnelle et technique des solutions candidates, puis de formaliser des recommandations adaptées aux données et aux contraintes du projet.

## 2. Périmètre des solutions étudiées

Trois modèles d'intelligence artificielle sont initialement retenus :

- **AgentFormer** : modèle de type Transformer destiné à la prédiction de trajectoires en tenant compte des interactions entre agents.
- **SingularTrajectory** : approche fondée sur la diffusion pour la génération et la prédiction de trajectoires.
- **MTP-STG** : approche spatio-temporelle fondée sur les graphes, à étudier pour l'analyse des relations et du mouvement.

Le filtre de Kalman est conservé comme baseline classique. Il ne fait pas partie des modèles d'intelligence artificielle à sélectionner et ne nécessite pas de nouvelle implémentation.

La sélection définitive des candidats dépendra de la vérification de leur disponibilité, de leur documentation, de leurs conditions d'utilisation et de leur compatibilité avec les données du projet.

## 3. Critères de sélection des modèles

Les solutions seront étudiées selon les critères suivants.

### 3.1 Pertinence fonctionnelle

- Capacité à exploiter des observations temporelles successives.
- Capacité à analyser des trajectoires d'objets.
- Prise en compte éventuelle des interactions entre plusieurs objets.
- Capacité à prédire des positions ou des trajectoires futures.
- Compatibilité avec les objectifs de la thématique A3.

### 3.2 Disponibilité et maturité technique

- Existence d'une publication scientifique ou d'une documentation technique.
- Disponibilité d'un dépôt de code officiel ou d'une implémentation de référence.
- Présence éventuelle de poids préentraînés.
- Disponibilité des scripts d'entraînement et d'évaluation.
- Reproductibilité des expériences décrites par les auteurs.
- Activité et état de maintenance du projet, lorsque ces informations sont disponibles.

### 3.3 Compatibilité des données

- Format des trajectoires attendu en entrée.
- Nombre d'observations historiques nécessaires.
- Horizon de prédiction pris en charge.
- Types d'objets et de scènes compatibles.
- Besoin éventuel d'informations supplémentaires : images, apparence, catégories ou relations entre objets.
- Possibilité d'utiliser les annotations GT disponibles dans PostgreSQL.

### 3.4 Contraintes matérielles et logicielles

- Langage et bibliothèques nécessaires.
- Version de Python et des principales dépendances.
- Besoin d'un GPU et de mémoire vidéo.
- Temps et ressources nécessaires à l'entraînement.
- Temps d'inférence et possibilités d'exécution sur le matériel disponible.

### 3.5 Conditions d'utilisation

- Type de licence du code source.
- Conditions de réutilisation des poids préentraînés.
- Restrictions éventuelles liées aux données et aux modèles.
- Possibilité d'une utilisation dans le cadre du projet.

## 4. Critères de comparaison expérimentale

Lorsque les modèles sont techniquement exploitables, leur comparaison repose sur un protocole commun.

| Critère | Indicateur ou méthode | Objectif |
|---|---|---|
| Précision des trajectoires | ADE | Mesurer l'erreur moyenne sur les positions prédites |
| Précision finale | FDE | Mesurer l'erreur sur la dernière position prédite |
| Temps d'inférence | Latence | Mesurer le temps nécessaire à une prédiction |
| Débit de traitement | FPS ou trajectoires/s | Évaluer la capacité de traitement |
| Ressources matérielles | RAM, VRAM, utilisation CPU/GPU | Estimer le coût d'exécution |
| Faisabilité d'intégration | Analyse technique | Évaluer les adaptations nécessaires |

Les métriques ADE et FDE seront calculées sur des horizons temporels identiques et dans un même système de coordonnées afin de garantir la comparabilité des résultats.

Les conditions de mesure, notamment le matériel utilisé, la taille des séquences et le nombre d'objets traités, seront documentées.

## 5. Rôle du baseline

Le filtre de Kalman, déjà intégré dans VIDETICS Tracker, constitue le point de référence classique.

Ses résultats existants pourront être utilisés pour situer les performances des modèles d'intelligence artificielle par rapport à une méthode traditionnelle.

La comparaison devra tenir compte des conditions dans lesquelles ces résultats ont été obtenus. Si les données, les horizons temporels ou les métriques diffèrent, les résultats ne seront pas considérés comme directement comparables sans adaptation ou nouvelle mesure documentée.

Aucune nouvelle implémentation du filtre de Kalman n'est prévue.

## 6. Stratégie de comparaison des données

La base PostgreSQL contient des annotations Ground Truth provenant de plusieurs jeux de données : DanceTrack, KITTI Tracking, MOT17, MOT20 et VisDrone-MOT.

La méthodologie prévoit :

- de vérifier la compatibilité des annotations avec chaque modèle ;
- de reconstruire les trajectoires à partir des identifiants, des numéros d'image et des boîtes englobantes ;
- d'harmoniser les formats et les unités de coordonnées ;
- de tenir compte de la fréquence d'images et des éventuels écarts temporels ;
- de séparer les données d'entraînement, de validation et de test au niveau des séquences vidéo ;
- d'éviter qu'une même séquence soit présente dans plusieurs ensembles.

Les jeux de données effectivement utilisés seront précisés dans le protocole expérimental.

## 7. Analyse et décision

La sélection finale ne reposera pas uniquement sur les performances numériques.

Chaque solution sera analysée selon trois dimensions complémentaires :

1. **Adéquation fonctionnelle** : capacité à répondre au besoin d'analyse temporelle et de prédiction de mouvement.
2. **Performance technique** : qualité des prédictions, temps d'exécution et ressources nécessaires.
3. **Faisabilité** : disponibilité du code, compatibilité des données, reproductibilité et conditions d'utilisation.

Une solution présentant de bons résultats théoriques, mais impossible à reproduire ou à adapter aux données disponibles, ne sera pas automatiquement considérée comme la meilleure recommandation.

Les conclusions seront formalisées dans le rapport de benchmark et le document de recommandations.