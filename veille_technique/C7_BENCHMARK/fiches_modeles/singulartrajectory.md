# Fiche technique — SingularTrajectory

## 1. Identification

- **Nom :** SingularTrajectory
- **Titre :** SingularTrajectory: Universal Trajectory Predictor Using Diffusion Model
- **Auteurs :** Inhwan Bae, Young-Jae Park, Hae-Gon Jeon
- **Publication :** IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2024
- **Catégorie :** modèle d'intelligence artificielle fondé sur la diffusion
- **Domaine :** prédiction de trajectoires humaines et multi-agents

**Sources officielles :**
- Publication : https://openaccess.thecvf.com/content/CVPR2024/html/Bae_SingularTrajectory_Universal_Trajectory_Predictor_Using_Diffusion_Model_CVPR_2024_paper.html
- Dépôt officiel : https://github.com/InhwanBae/SingularTrajectory
- Article scientifique : https://arxiv.org/abs/2403.18452

## 2. Objectif et fonctionnalités

SingularTrajectory est un modèle de prédiction de trajectoires fondé sur les modèles de diffusion (*Diffusion Models*).

Il vise à proposer une approche unifiée pour plusieurs types de tâches de prédiction de mouvement, en tenant compte des différences de longueur des observations, des protocoles de données et des conditions d'apprentissage.

Le modèle étudie cinq scénarios :

- prédiction déterministe ;
- prédiction stochastique ;
- adaptation de domaine ;
- prédiction à partir d'observations momentanées ;
- apprentissage avec peu de données (*few-shot learning*).

Son objectif est de représenter les dynamiques générales du mouvement humain et de générer des trajectoires futures plausibles.

## 3. Approche technique

L'architecture repose sur trois éléments principaux.

### 3.1 Singular Space

Le modèle construit un espace de représentation commun, appelé *Singular Space*, destiné à représenter les principaux motifs de mouvement.

Cette représentation est construite à partir de composantes obtenues par décomposition en valeurs singulières (SVD) des trajectoires d'entraînement.

### 3.2 Adaptive Anchor

Le mécanisme *Adaptive Anchor* ajuste les trajectoires prototypes en tenant compte du contexte environnemental.

Il permet de corriger les trajectoires initiales qui ne correspondent pas aux conditions de déplacement de la scène.

### 3.3 Diffusion Model

Le prédicteur utilise un processus de diffusion avec débruitage progressif.

À partir des trajectoires historiques, des interactions entre agents et des informations environnementales, il affine les trajectoires prototypes afin de générer des déplacements futurs plausibles.

Le modèle peut produire plusieurs hypothèses de trajectoires futures.

## 4. Données d'entrée et de sortie

### Entrées

Le modèle utilise notamment :

- les coordonnées historiques des agents ;
- les informations relatives aux interactions entre agents ;
- les informations environnementales de la scène, notamment une représentation visuelle ou une carte de traversabilité.

Les coordonnées historiques sont représentées sous forme de séquences temporelles de positions bidimensionnelles.

### Sorties

Le modèle génère des trajectoires futures pour les agents considérés.

Il peut produire plusieurs hypothèses de déplacement afin de représenter différents comportements futurs possibles.

## 5. Données et benchmarks d'origine

Les auteurs présentent des expérimentations sur cinq types de tâches de prédiction.

Le dépôt officiel fournit des données ETH et UCY prétraitées ainsi que des configurations et des scripts permettant de reproduire les expériences.

Les jeux de données d'origine comprennent cinq scènes de déplacement de piétons : ETH, Hotel, Univ, Zara1 et Zara2.

Les données MOT17, MOT20, DanceTrack, KITTI Tracking et VisDrone-MOT présentes dans la base du projet ne sont pas directement fournies dans le format d'origine du modèle.

Une adaptation du format des trajectoires et une préparation des informations environnementales seront donc nécessaires.

## 6. Disponibilité technique

D'après la documentation du dépôt officiel :

| Élément | Information |
|---|---|
| Langage | Python |
| Framework | PyTorch |
| Système testé | Ubuntu 20.04 |
| Version Python | 3.8 |
| Version PyTorch | 2.0.1 |
| Version CUDA | 11.7 |
| Code source | Disponible |
| Scripts d'entraînement | Disponibles |
| Scripts d'évaluation | Disponibles |
| Poids préentraînés | 80 modèles annoncés |
| Jeux de données fournis | ETH et UCY |

Les auteurs indiquent avoir réalisé leurs expérimentations sur un GPU NVIDIA A6000. La durée d'entraînement rapportée est d'environ une heure par scène dans leur configuration expérimentale.

Ces caractéristiques correspondent à l'environnement des auteurs et ne garantissent pas les mêmes performances sur le matériel du projet.

## 7. Licence et conditions d'utilisation

Le dépôt officiel contient une licence Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0).

Cette licence impose notamment des conditions d'attribution et limite les utilisations commerciales du matériel couvert.

Son adéquation avec une éventuelle intégration dans un environnement professionnel ou commercial doit donc être examinée avant toute réutilisation.

Les licences des composants tiers, des poids préentraînés et des jeux de données devront également être vérifiées séparément.

## 8. Points de vigilance

Plusieurs aspects nécessitent une attention particulière :

- adaptation des annotations GT au format d'entrée du modèle ;
- disponibilité des images originales associées aux annotations ;
- préparation des informations environnementales et des cartes de traversabilité ;
- compatibilité des classes et des types de trajectoires ;
- vérification des versions logicielles et des ressources GPU ;
- prise en compte des conditions de licence ;
- reproductibilité des résultats sur les données du projet.

Les annotations GT seules ne garantissent pas la disponibilité de toutes les informations nécessaires au fonctionnement complet du modèle.

## 9. Pertinence pour le projet A3

SingularTrajectory présente un intérêt pour le projet grâce à sa capacité à modéliser les dynamiques de mouvement et à produire plusieurs hypothèses de trajectoires futures.

Il correspond notamment aux besoins suivants :

- exploitation des observations temporelles ;
- représentation de motifs de mouvement ;
- prise en compte des interactions entre agents ;
- prise en compte du contexte environnemental ;
- prédiction multimodale des trajectoires futures.

Cependant, son utilisation sur les jeux de données disponibles dans PostgreSQL nécessitera une adaptation des données et une vérification de la disponibilité des informations environnementales.

La licence non commerciale constitue également une contrainte à prendre en compte dans l'analyse de faisabilité.

## 10. Évaluation de son intégration dans le projet

| Critère | État |
|---|---|
| Pertinence fonctionnelle | Forte |
| Code officiel disponible | Oui |
| Scripts d'entraînement | Disponibles |
| Poids préentraînés | Disponibles |
| Compatibilité directe avec PostgreSQL | À adapter |
| Besoin d'informations environnementales | Oui |
| Compatibilité avec MOT17/MOT20 | À vérifier expérimentalement |
| Ressources GPU | À évaluer |
| Licence commerciale | Restriction non commerciale |
| Intégration dans le projet | À étudier |

## 11. Conclusion provisoire

SingularTrajectory constitue un candidat intéressant pour l'étude de la prédiction de trajectoires futures grâce à son architecture fondée sur la diffusion et sa capacité à représenter plusieurs hypothèses de mouvement.

La disponibilité du code, des scripts d'entraînement et des poids préentraînés facilite son étude expérimentale.

Toutefois, l'utilisation du modèle sur les données du projet nécessite une adaptation des trajectoires et la préparation du contexte environnemental. De plus, la licence CC BY-NC 4.0 doit être prise en compte avant toute utilisation dans un contexte commercial.

Sa sélection définitive dépendra donc de la faisabilité technique, de la compatibilité des données et des conditions de réutilisation.