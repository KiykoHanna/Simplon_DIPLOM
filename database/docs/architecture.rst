
Architecture de l'application
=============================

Vue d'ensemble
--------------

Le projet DIPLOME utilise une architecture en couches basée sur
FastAPI et SQLAlchemy.

L'API REST reçoit les requêtes HTTP, valide les données entrantes,
applique les règles d'accès et communique avec la base de données
PostgreSQL.

Composants principaux
---------------------

**API REST (FastAPI)**
   Point d'entrée HTTP de l'application. Gère les routes, les requêtes
   et les réponses.

**Routers**
   Organisent les endpoints par domaine fonctionnel :
   utilisateurs, datasets, séquences, détections, tracking,
   évaluations, benchmarks et annotations.

**Schemas (Pydantic)**
   Définissent les structures des données entrantes et sortantes
   et assurent leur validation.

**Dependencies**
   Fournissent les dépendances communes aux endpoints, notamment
   les sessions de base de données et l'utilisateur authentifié.

**CRUD**
   Regroupe les opérations d'accès aux données :
   création, lecture, modification et suppression.

**Models (SQLAlchemy)**
   Représentent les tables de la base de données sous forme
   de classes Python.

**Database**
   PostgreSQL constitue le système central de stockage des données.

Flux de traitement d'une requête
--------------------------------

1. Le client envoie une requête HTTP à l'API.
2. FastAPI identifie le endpoint correspondant.
3. Les données entrantes sont validées par Pydantic.
4. Les dépendances vérifient l'authentification et fournissent
   une session de base de données.
5. Le CRUD exécute les opérations nécessaires.
6. SQLAlchemy communique avec PostgreSQL.
7. L'API retourne une réponse HTTP au client.

Environnement de test
---------------------

Les tests automatisés utilisent SQLite en mémoire afin de ne pas
dépendre d'une instance PostgreSQL externe.

Les dépendances de base de données sont remplacées pendant les tests
par une session dédiée à l'environnement de test.
