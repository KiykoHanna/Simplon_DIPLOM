# C7 – Benchmark de la prédiction de mouvement

## 1. Objectif

Ce document présente l'étude comparative des méthodes de prédiction de mouvement et de trajectoires d'objets dans les flux vidéo.

L'objectif est d'étudier les approches permettant d'estimer les positions futures des objets à partir de leurs trajectoires passées, de leurs caractéristiques spatio-temporelles et, lorsque cela est pertinent, des interactions avec les autres objets.

Cette étude constitue le troisième axe technique du sujet A3.

## 2. Approches étudiées

Les méthodes sont regroupées selon leur principe de fonctionnement :

- **Modèles cinématiques :** extrapolation du mouvement à partir de la position, de la vitesse et de l'accélération ;
- **Modèles statistiques :** estimation des déplacements futurs à partir de modèles probabilistes ;
- **Réseaux récurrents :** utilisation de séquences temporelles pour apprendre l'évolution des trajectoires ;
- **Réseaux convolutifs et modèles spatio-temporels :** extraction de représentations permettant de prédire les déplacements ;
- **Modèles basés sur les interactions :** prise en compte des relations entre objets pour anticiper leurs mouvements ;
- **Transformers :** modélisation des dépendances temporelles et des interactions à partir de mécanismes d'attention.

## 3. Informations utilisées pour la prédiction

Les méthodes peuvent exploiter différentes informations :

- Positions précédentes des objets ;
- Vitesses et directions de déplacement ;
- Accélérations ;
- Historique des trajectoires ;
- Caractéristiques de l'environnement ;
- Interactions et distances relatives entre objets.

L'étude