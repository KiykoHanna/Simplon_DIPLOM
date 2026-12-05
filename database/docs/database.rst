
Accès à la base de données
==========================

Système de gestion
------------------

Le projet DIPLOME utilise PostgreSQL comme système central
de gestion de base de données.

L'accès aux données depuis l'API est assuré par SQLAlchemy ORM
et le pilote ``psycopg``.

Configuration de connexion
--------------------------

Les paramètres de connexion sont configurés à l'aide de variables
d'environnement préfixées par ``DB_``.

Paramètres disponibles :

* ``DB_HOST`` : adresse du serveur PostgreSQL.
* ``DB_PORT`` : port PostgreSQL (5432 par défaut).
* ``DB_NAME`` : nom de la base de données.
* ``DB_USER`` : utilisateur PostgreSQL.
* ``DB_PASSWORD`` : mot de passe PostgreSQL.

Le fichier ``.env`` permet de définir ces paramètres localement.
Il ne doit pas être ajouté au dépôt Git.

Connexion SQLAlchemy
--------------------

La connexion est centralisée dans ``database.connection``.

Les composants principaux sont :

* ``engine`` : moteur de connexion SQLAlchemy.
* ``SessionLocal`` : fabrique de sessions de base de données.
* ``Base`` : classe déclarative commune aux modèles ORM.

Le paramètre ``pool_pre_ping=True`` permet de vérifier
la validité des connexions avant leur utilisation.

Gestion des sessions
--------------------

Les endpoints utilisent la dépendance ``get_db`` pour obtenir
une session SQLAlchemy.

Chaque session est fermée après le traitement de la requête,
y compris en cas d'erreur.

Modèles et opérations CRUD
--------------------------

Les modèles SQLAlchemy représentent les tables PostgreSQL.

La couche CRUD centralise les opérations de lecture et d'écriture
afin de séparer la logique d'accès aux données de la logique HTTP.

Vérification de disponibilité
-----------------------------

L'endpoint ``GET /health`` exécute la requête SQL suivante :

.. code-block:: sql

   SELECT 1;

Si la connexion à la base de données est disponible, l'API retourne
``200 OK``.

Si la base de données est inaccessible, l'API retourne
``503 Service Unavailable``.

Environnement de test
---------------------

Les tests automatisés utilisent une base SQLite en mémoire.
Cette configuration permet d'exécuter les tests sans dépendre
du serveur PostgreSQL de développement.

L'accès à PostgreSQL en environnement de développement reste
configuré séparément de l'environnement de test.

Schéma relationnel
------------------

Le schéma relationnel de la base de données DIPLOME
est disponible sur dbdiagram.io.

Consulter le schéma interactif :
`Schéma relationnel de la base de données DIPLOME
<https://dbdiagram.io/d/Schema-relationnel-de-la-base-de-donnees-KIYKO-Trakers-6b11346c0fc18105d070b0ee>`_.