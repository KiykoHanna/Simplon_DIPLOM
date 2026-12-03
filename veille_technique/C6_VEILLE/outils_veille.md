# C6 – Choix des outils de veille

## 1. Outil d'agrégation des informations

**Feedly**

Feedly est utilisé comme outil d'agrégation des flux d'informations scientifiques, techniques et réglementaires.

Il permet de centraliser les publications issues de différentes sources et de les organiser dans des collections thématiques.

Deux collections principales sont utilisées :

- **Computer Vision et MOT** : publications scientifiques relatives au suivi multi-objets, à l'extraction de caractéristiques spatio-temporelles et à la prédiction de mouvement ;
- **Réglementation et RGPD** : informations relatives à la protection des données personnelles, à la vidéosurveillance et à la réglementation de l'intelligence artificielle.

## 2. Outils d'automatisation et de traitement

**Python**

Python est utilisé pour automatiser les différentes étapes de la veille : collecte, extraction, filtrage, classification et préparation des publications pour leur analyse.

Des scripts dédiés permettent notamment de traiter les articles scientifiques et les informations réglementaires.

**Playwright**

Playwright permet d'automatiser la navigation dans Feedly et l'extraction des liens et des titres des publications à partir de l'interface web.

**uv**

uv est utilisé pour gérer l'environnement Python du projet ainsi que ses dépendances. Il facilite l'installation des bibliothèques et l'exécution des scripts dans un environnement reproductible.

**Loguru**

Loguru est utilisé pour assurer la journalisation de l'application. Il permet d'enregistrer les événements importants, les erreurs et les informations nécessaires au suivi de l'exécution des scripts.

**Ollama**

Ollama permet d'exécuter localement un modèle de langage utilisé pour analyser les publications collectées.

Le modèle est sollicité pour produire des résumés en français et en russe, évaluer la pertinence des publications et identifier leurs contributions aux trois axes du sujet A3.

Cette approche permet de réaliser une première analyse automatisée tout en conservant la possibilité d'une validation humaine.

## 3. Outil de communication et de partage

**Google Meet**

Google Meet est utilisé pour les échanges avec les collaborateurs de Videtics.

Les réunions hebdomadaires du jeudi permettent de présenter les informations pertinentes, de discuter des évolutions technologiques et de partager les conclusions de la veille.

## 4. Organisation documentaire et stockage

Les informations collectées, les résultats des analyses et les documents de synthèse sont conservés dans le répertoire documentaire du projet DIPLOME.

Les résultats automatisés sont notamment enregistrés dans des fichiers JSON afin de faciliter leur consultation, leur mise à jour et leur exploitation ultérieure.

Un fichier d'historique permet également de conserver les liens des publications déjà traitées et d'éviter leur analyse répétée lors des exécutions suivantes.

## 5. Justification des choix

Cette organisation s'appuie sur des outils existants et adaptés aux pratiques de travail de l'équipe.

Elle permet d'automatiser les tâches répétitives, de centraliser les informations, de faciliter leur analyse et de structurer les résultats selon les trois axes du sujet A3.

L'utilisation d'un modèle de langage exécuté localement permet d'assister l'analyse documentaire sans transmettre systématiquement les contenus à un service externe.

Cette solution limite le recours à une infrastructure supplémentaire et facilite la continuité, la traçabilité et l'évolution de la veille technologique.