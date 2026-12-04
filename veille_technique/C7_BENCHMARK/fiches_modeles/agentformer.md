# Fiche technique — AgentFormer

## 1. Identification

- **Nom :** AgentFormer
- **Titre :** AgentFormer: Agent-Aware Transformers for Socio-Temporal Multi-Agent Forecasting
- **Auteurs :** Ye Yuan, Xinshuo Weng, Yanglan Ou, Kris Kitani
- **Publication :** ICCV 2021
- **Catégorie :** modèle d'intelligence artificielle fondé sur l'architecture Transformer
- **Domaine :** prédiction de trajectoires multi-agents

**Sources officielles :**
- Publication : https://openaccess.thecvf.com/content/ICCV2021/papers/Yuan_AgentFormer_Agent-Aware_Transformers_for_Socio-Temporal_Multi-Agent_Forecasting_ICCV_2021_paper.pdf
- Dépôt officiel : https://github.com/Khrylx/AgentFormer
- Site du projet : https://ye-yuan.com/agentformer/

## 2. Objectif et fonctionnalités

AgentFormer est un modèle conçu pour prédire les trajectoires futures de plusieurs agents à partir de leurs trajectoires passées.

Il prend en compte deux dimensions complémentaires :

- **Dimension temporelle :** évolution des positions des agents au fil des observations.
- **Dimension sociale :** influence des interactions entre les différents agents sur leurs déplacements futurs.

Le modèle utilise un mécanisme d'attention spécifique (*agent-aware attention*) afin de préserver les informations relatives à l'identité des agents et à leurs relations dans la séquence temporelle.

Il permet de produire plusieurs hypothèses de trajectoires futures afin de représenter l'incertitude des comportements possibles.

## 3. Approche technique

AgentFormer repose sur une architecture Transformer adaptée aux séquences de trajectoires multi-agents.

Les principales caractéristiques sont :

- représentation séquentielle des trajectoires ;
- encodage temporel des observations ;
- mécanisme d'attention tenant compte de l'identité des agents ;
- modélisation conjointe des dépendances temporelles et des interactions ;
- génération de trajectoires futures à partir des observations passées.

L'approche utilise également un mécanisme probabiliste fondé sur un Conditional Variational Autoencoder (CVAE) et un échantillonneur de trajectoires afin de générer différentes prédictions possibles.

## 4. Données d'entrée et de sortie

### Entrées

Le modèle exploite des séquences de trajectoires multi-agents comprenant notamment :

- les positions des agents aux instants observés ;
- les identifiants des agents ;
- les informations temporelles associées aux observations ;
- éventuellement des informations contextuelles supplémentaires, selon la configuration.

Les positions sont représentées sous forme de coordonnées spatiales. Le modèle peut également exploiter des informations de vitesse et d'orientation selon les données disponibles.

### Sorties

Le modèle produit des trajectoires futures prédites pour les agents considérés.

Plusieurs hypothèses de trajectoires peuvent être générées pour représenter les différentes évolutions possibles du mouvement.

## 5. Données et benchmarks d'origine

Les auteurs évaluent AgentFormer sur :

- ETH/UCY : prédiction de trajectoires de piétons ;
- nuScenes : prédiction de trajectoires dans des scènes de conduite autonome.

Les protocoles publiés utilisent des observations historiques et des horizons de prédiction définis selon le jeu de données.

Les résultats sont évalués notamment avec les métriques ADE et FDE.

Les données MOT17, MOT20, DanceTrack, KITTI Tracking et VisDrone-MOT présentes dans la base du projet ne sont pas directement identifiées comme des jeux de données pris en charge par la configuration d'origine du dépôt.

Une adaptation du format des données et du protocole expérimental sera donc nécessaire.

## 6. Disponibilité technique

D'après la documentation du dépôt officiel :

| Élément | Information |
|---|---|
| Langage | Python |
| Framework | PyTorch |
| Version Python indiquée | ≥ 3.7 |
| Version PyTorch indiquée | 1.8.0 |
| Systèmes testés | macOS et Linux |
| Code source | Disponible |
| Scripts d'entraînement | Disponibles |
| Scripts d'évaluation | Disponibles |
| Poids préentraînés | Disponibles |
| Licence du dépôt | MIT |

Les versions des dépendances, de CUDA et les contraintes matérielles devront être vérifiées dans l'environnement retenu pour l'expérimentation.

## 7. Points de vigilance

Le dépôt officiel signale une erreur de normalisation identifiée dans le code. Après correction, les performances obtenues sont différentes des résultats initialement publiés dans la version ICCV.

Il faudra donc :

- identifier la version du code utilisée ;
- prendre en compte la correction signalée par les auteurs ;
- distinguer les résultats publiés des résultats reproduits ;
- vérifier la compatibilité des dépendances avec l'environnement disponible ;
- adapter les données GT du projet au format attendu par le modèle ;
- vérifier la gestion des trajectoires incomplètes et des observations manquantes.

## 8. Pertinence pour le projet A3

AgentFormer présente un intérêt direct pour le projet en raison de sa capacité à modéliser simultanément l'évolution temporelle des trajectoires et les interactions entre plusieurs objets.

Il correspond notamment aux besoins suivants :

- analyse des dépendances temporelles ;
- prise en compte des interactions entre objets ;
- prédiction de trajectoires futures ;
- génération de plusieurs hypothèses de mouvement.

Son utilisation sur les jeux de données disponibles dans PostgreSQL nécessitera toutefois une adaptation et une validation expérimentale.

## 9. Évaluation de son intégration dans le projet

| Critère | État |
|---|---|
| Pertinence fonctionnelle | Forte |
| Code officiel disponible | Oui |
| Poids préentraînés | Oui |
| Entraînement possible | Oui |
| Compatibilité directe avec les données PostgreSQL | À adapter |
| Compatibilité avec MOT17/MOT20 | À vérifier expérimentalement |
| Reproductibilité | À vérifier, notamment à cause du correctif de normalisation |
| Intégration dans le projet | À étudier |

## 10. Conclusion provisoire

AgentFormer constitue un candidat pertinent pour le benchmark des modèles d'intelligence artificielle consacrés à la prédiction de trajectoires multi-agents.

Sa capacité à prendre en compte simultanément les dépendances temporelles et les interactions entre objets correspond aux objectifs fonctionnels du projet A3.

La disponibilité du code, des scripts d'entraînement et des poids préentraînés constitue un avantage pour son étude.

Sa sélection définitive dépendra de la faisabilité de l'adaptation aux annotations GT disponibles, de la reproductibilité des résultats et des performances obtenues sur le protocole expérimental du projet.