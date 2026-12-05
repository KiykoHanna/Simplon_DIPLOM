# Documentation de l'automatisation de la veille

## 1. Objectif

Cette automatisation a pour objectif de faciliter la veille technologique et scientifique sur le thème suivant :

**Analyse temporelle des trajectoires d’objets dans les flux vidéo par l’intelligence artificielle : suivi multi-objets, extraction de caractéristiques spatio-temporelles et prédiction de mouvement.**

La veille couvre trois axes techniques complémentaires :

- **Multi-Object Tracking (MOT)** : suivi de plusieurs objets et association des identités entre les images.
- **Temporal Analysis et Temporal Features** : analyse des trajectoires, des caractéristiques spatio-temporelles et des dynamiques de mouvement.
- **Motion Prediction** : prédiction des déplacements et des trajectoires futures.

Elle comprend également une veille réglementaire sur le RGPD, l'intelligence artificielle, la vidéosurveillance et la biométrie.

## 2. Outils et technologies

| Outil | Utilisation |
|---|---|
| Feedly | Agrégation des publications |
| Python | Automatisation du traitement |
| Playwright | Collecte des liens depuis Feedly |
| Requests | Récupération des pages web |
| BeautifulSoup | Extraction du contenu HTML |
| Ollama | Exécution locale du modèle IA |
| Qwen 2.5:3b | Analyse des publications |
| Loguru | Journalisation |
| uv | Gestion de l'environnement et des dépendances |

## 3. Organisation des flux de veille

Deux flux Feedly sont configurés :

- **MOT** : publications scientifiques relatives au suivi multi-objets, au suivi visuel, à l'analyse temporelle des trajectoires et à la prédiction de mouvement.
- **RGPD** : publications réglementaires, notamment celles provenant de la CNIL.

Les publications collectées sont regroupées dans un fichier JSON.

## 4. Architecture de l'automatisation

### 4.1. Collecte des publications

Le script `feedly_scraper.py` utilise Playwright pour accéder aux deux collections Feedly.

Il récupère les titres et les liens des publications, élimine les doublons et enregistre les résultats dans `articles_feedly.json`.

Pour le flux MOT, les liens sont limités aux publications arXiv. Pour le flux RGPD, les liens externes à Feedly sont conservés.

### 4.2. Extraction et filtrage des publications scientifiques

Le script `process_feedly.py` traite uniquement les publications de la catégorie MOT.

Il utilise Requests et BeautifulSoup pour récupérer le titre et le résumé scientifique (abstract) des publications arXiv.

Après extraction, un filtrage thématique est effectué à partir de mots-clés répartis en trois catégories :

- Multi-Object Tracking ;
- Temporal Analysis et Temporal Features ;
- Motion Prediction.

La classification examine à la fois le titre et le résumé scientifique de chaque publication.

Une publication peut être associée à plusieurs catégories si elle contient des mots-clés correspondant à plusieurs axes.

Les résultats sont enregistrés dans :

- `articles_enriched.json` : publications enrichies avec les informations extraites et les catégories identifiées ;
- `articles_relevant.json` : publications retenues après filtrage thématique.

### 4.3. Traitement des publications réglementaires

Le module `process_cnil.py` traite les publications de la catégorie RGPD.

Il récupère le contenu des pages web, extrait les informations principales et applique un filtrage fondé sur des mots-clés relatifs à l'intelligence artificielle, à la vidéosurveillance, à la biométrie et à la réglementation.

Les publications retenues sont transmises à l'étape d'analyse.

### 4.4. Analyse par intelligence artificielle

Le module `analyzer.py` utilise Ollama pour exécuter localement le modèle Qwen 2.5:3b.

Deux types d'analyse sont prévus :

- analyse des publications scientifiques ;
- analyse des publications réglementaires.

Les résultats structurés comprennent notamment des résumés

## Résultats de la vérification du filtrage scientifique

### 1. Résultats quantitatifs

Après correction de l'extraction des résumés arXiv, le traitement a été exécuté sur 20 publications issues du flux Feedly consacré au suivi d'objets et à l'analyse du mouvement.

Les résultats obtenus sont les suivants :

| Indicateur | Résultat |
|---|---:|
| Publications traitées | 20 |
| Publications retenues | 15 |
| Publications exclues | 5 |
| Taux de sélection | 75 % |

### 2. Répartition thématique

Les publications retenues sont classées selon trois axes :

| Axe thématique | Nombre d'affectations |
|---|---:|
| Multi-Object Tracking | 4 |
| Temporal Analysis et Temporal Features | 1 |
| Motion Prediction | 11 |

Une publication peut appartenir à plusieurs catégories. C'est le cas de l'article *Evidence-Driven Failure Diagnosis and Recovery for Video Object Segmentation*, classé dans les catégories Multi-Object Tracking et Temporal Analysis et Temporal Features.

Le nombre total d'affectations thématiques est donc supérieur au nombre de publications retenues.

### 3. Évaluation qualitative

Une vérification manuelle des titres et des résumés a permis de distinguer trois niveaux de pertinence :

- **Publications prioritaires** : travaux directement liés au suivi visuel des objets, à la fiabilité du tracking et à la prédiction de leur position.
- **Publications méthodologiquement utiles** : travaux portant sur la fusion multi-objets, les trajectoires spatio-temporelles, la prédiction du mouvement et l'estimation de l'incertitude.
- **Publications connexes** : recherches sur la prédiction de trajectoires dans d'autres domaines, conservées pour leur intérêt scientifique potentiel.

Cette distinction permet de conserver une veille suffisamment large tout en identifiant les publications directement exploitables pour les travaux de benchmark.

### 4. Correction technique et limites

La vérification a révélé une incohérence entre le nom du champ utilisé pour stocker le résumé (`summary`) et celui utilisé par la fonction de classification (`abstract`).

La correction a consisté à harmoniser le champ de sortie de la fonction `extract_article()` avec celui attendu par `classify_article()`.

La classification repose désormais sur la recherche de mots-clés dans le titre et le résumé de chaque publication.

Cette méthode reste heuristique : elle permet une présélection automatique, mais ne remplace pas l'évaluation humaine de la pertinence scientifique.

Les résultats de cette exécution constituent un indicateur de fonctionnement du filtre sur l'échantillon traité. Ils ne représentent pas une mesure générale de sa précision sur l'ensemble de la littérature scientifique.