# MTP-STG — Spatio-Temporal Graph Transformer Networks for Multiple Future Trajectory Prediction in Crowds

## 1. Identification du modèle

- **Nom :** MTP-STG
- **Titre de la publication :** *MTP-STG: Spatio-Temporal Graph Transformer Networks for Multiple Future Trajectory Prediction in Crowds*
- **Auteurs :** Zichen Zhang, Xingwen Cao, Yi Song, Wenjie Gong, Liyu Zhang, Yanzhen Zhang, Yingxiang Li et Haoran Zhang.
- **Publication :** Sensors, volume 25, numéro 24, article 7466.
- **Date de publication :** 8 décembre 2025.
- **DOI :** https://doi.org/10.3390/s25247466
- **Article :** https://www.mdpi.com/1424-8220/25/24/7466
- **Domaine :** prédiction multimodale de trajectoires de piétons dans les scènes de foule.

MTP-STG est une approche récente qui associe le suivi multi-objets et la prédiction de plusieurs trajectoires futures. Elle cherche à prendre en compte les interactions entre piétons, le contexte spatial de la scène et la cohérence temporelle des trajectoires prédites.

## 2. Objectif et fonctionnement

Le modèle vise à prédire plusieurs trajectoires futures plausibles pour chaque piéton à partir de son historique de déplacement et des informations concernant son environnement.

L'architecture proposée comprend quatre modules principaux :

1. **Simulation Data Generation Module :** génération de trajectoires de piétons à partir du simulateur CARLA, avec plusieurs points de vue et des informations sémantiques sur la scène.
2. **Simulation Data Enhancement Module :** augmentation des données par sélection de points de vue difficiles, perturbations adversariales et combinaison des trajectoires.
3. **Pedestrian Detection and Tracking Module :** détection et suivi des piétons à l'aide de MOTR afin de constituer leurs historiques de déplacement.
4. **Pedestrian Multifuture Trajectory Prediction Module :** prédiction de plusieurs trajectoires futures à l'aide d'un Spatio-Temporal Graph Transformer.

Le modèle utilise notamment :
- les coordonnées historiques des piétons ;
- les interactions spatiales entre les personnes ;
- les caractéristiques sémantiques de l'environnement ;
- un graphe spatial à plusieurs échelles ;
- un module mémoire destiné à améliorer la continuité et la cohérence temporelle des trajectoires.

Le graphe à plusieurs échelles permet de représenter les interactions locales entre piétons ainsi que des informations contextuelles plus éloignées dans la scène.

## 3. Adéquation avec le sujet A3

MTP-STG présente une forte correspondance avec les axes techniques du sujet A3.

| Axe A3 | Apport de MTP-STG |
|---|---|
| Suivi multi-objets | Intégration de MOTR pour détecter et suivre plusieurs piétons |
| Extraction de caractéristiques spatio-temporelles | Modélisation des relations spatiales, des interactions entre piétons et des dépendances temporelles |
| Prédiction de mouvement | Génération de plusieurs trajectoires futures plausibles |

Le modèle est particulièrement intéressant pour étudier les interactions entre plusieurs objets et l'influence du contexte de la scène sur leurs déplacements futurs.

Il s'agit toutefois d'une approche spécialisée dans la prédiction des trajectoires de piétons, et non d'un modèle généraliste de prédiction du mouvement de tous les types d'objets.

## 4. Données et prérequis

Les auteurs décrivent un dispositif d'entraînement reposant sur des trajectoires simulées avec CARLA et des données issues de VIRAT/ActEV.

Le dispositif utilise notamment :
- des séquences vidéo ;
- des annotations de détection et de suivi ;
- des trajectoires de piétons ;
- des informations de segmentation sémantique ;
- plusieurs représentations de la scène selon différents points de vue.

La segmentation sémantique est notamment réalisée avec DeepLabv3 entraîné sur Cityscapes.

**Conséquence pour le projet DIPLOME :**

Les annotations de trajectoires disponibles dans la base PostgreSQL ne suffisent pas, à elles seules, à reproduire l'ensemble du pipeline décrit dans l'article. Il faudrait également disposer des séquences vidéo correspondantes et préparer les caractéristiques sémantiques de l'environnement.

Une adaptation à un benchmark fondé uniquement sur les coordonnées historiques nécessiterait donc une modification de l'architecture ou de son pipeline d'entrée.

## 5. Implémentation et reproductibilité

À la date de cette analyse :

- l'article scientifique est accessible publiquement ;
- la publication ne fournit pas de lien vers un dépôt GitHub officiel dans son texte ;
- aucun dépôt public correspondant précisément à MTP-STG n'a été identifié lors de la recherche ;
- les auteurs indiquent que les données utilisées pour l'étude peuvent être obtenues auprès de l'auteur correspondant sur demande raisonnable ;
- la disponibilité publique des poids préentraînés n'a pas été confirmée.

Il faut distinguer MTP-STG d'un autre modèle nommé **STAR — Spatio-Temporal Graph Transformer Networks for Pedestrian Trajectory Prediction**, publié à ECCV 2020. STAR dispose d'un dépôt de code public, mais il s'agit d'une architecture différente. Son implémentation ne permet pas de reproduire directement MTP-STG.

Liens concernant STAR :
- Article : https://arxiv.org/abs/2005.08514
- Dépôt : https://github.com/cunjunyu/STAR

## 6. Performances annoncées par les auteurs

Les auteurs rapportent les performances suivantes pour MTP-STG :

| Indicateur | Résultat annoncé |
|---|---:|
| Temps d'inférence | 38,4 ms par frame |
| Vitesse | environ 26 FPS |
| Complexité | environ 15,6 GFLOPs par frame |

Les expériences de performance ont été réalisées sur une station équipée d'un GPU NVIDIA GeForce RTX A6000 et d'un processeur Intel Xeon.

Ces résultats sont ceux rapportés dans la publication. Ils ne constituent pas des résultats mesurés dans l'environnement du projet DIPLOME et ne sont donc pas directement comparables aux performances des autres modèles.

## 7. Limites et contraintes

Plusieurs contraintes doivent être prises en compte :

- **Disponibilité du code :** absence de dépôt public identifié pour reproduire directement le modèle.
- **Disponibilité des données :** données expérimentales accessibles sur demande auprès des auteurs.
- **Complexité de l'intégration :** le modèle associe plusieurs modules, dont MOTR, CARLA et la segmentation sémantique.
- **Compatibilité des entrées :** les trajectoires seules ne représentent pas l'ensemble des informations exploitées par le modèle.
- **Ressources matérielles :** les performances publiées ont été obtenues sur une station équipée d'un GPU haut de gamme.
- **Reproductibilité :** sans code, poids et données accessibles, une comparaison expérimentale rigoureuse ne peut pas être garantie.

## 8. Évaluation pour le benchmark C7

| Critère | Évaluation |
|---|---|
| Pertinence scientifique pour A3 | Élevée |
| Prise en compte des interactions entre objets | Oui |
| Analyse spatio-temporelle | Oui |
| Prédiction de trajectoires futures | Oui, multimodale |
| Utilisation de données de suivi | Oui |
| Compatibilité directe avec les trajectoires PostgreSQL | Partielle |
| Code public identifié | Non |
| Poids préentraînés accessibles | Non confirmé |
| Reproductibilité dans le cadre actuel | Non établie |

## 9. Décision provisoire

**Statut : candidat étudié sur le plan documentaire, non retenu pour le benchmark expérimental principal à ce stade.**

MTP-STG est pertinent pour le sujet A3 en raison de sa capacité à modéliser les interactions spatiales et temporelles et à produire plusieurs trajectoires futures.

Cependant, l'absence de code public identifié et les exigences spécifiques en matière de données et de caractéristiques visuelles ne permettent pas, à ce stade, de garantir une expérimentation reproductible dans le cadre du projet.

Le modèle est donc conservé comme référence scientifique et comme piste d'évolution possible. Sa réintégration dans le benchmark pourra être envisagée si les auteurs mettent à disposition le code, les poids et les données nécessaires, ou si une adaptation reproductible de son architecture devient possible.

## 10. Sources

- Zhang et al. (2025), *MTP-STG: Spatio-Temporal Graph Transformer Networks for Multiple Future Trajectory Prediction in Crowds*, Sensors, 25(24), 7466. https://doi.org/10.3390/s25247466
- Article en texte intégral : https://www.mdpi.com/1424-8220/25/24/7466
- STAR (ECCV 2020), modèle distinct utilisé uniquement pour la comparaison documentaire : https://github.com/cunjunyu/STAR