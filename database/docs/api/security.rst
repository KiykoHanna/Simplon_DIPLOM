
Sécurité de l'API
=================

Authentification et contrôle d'accès
-------------------------------------

Les endpoints de données nécessitent une authentification JWT.

Les endpoints suivants sont publics :

* ``POST /auth/register``
* ``POST /auth/login``
* ``GET /health``

Les autres endpoints nécessitent un jeton Bearer valide.

Protection des mots de passe
----------------------------

Les mots de passe sont hachés avec Argon2 via ``pwdlib``.
Aucun mot de passe en clair n'est stocké dans la base de données.

Rate Limiting
-------------

Les endpoints d'authentification sont limités à cinq requêtes
par minute et par adresse IP :

* ``POST /auth/register``
* ``POST /auth/login``

En cas de dépassement, l'API retourne ``429 Too Many Requests``.

Sécurité HTTP
-------------

L'application utilise plusieurs en-têtes HTTP de sécurité :

* ``X-Content-Type-Options: nosniff``
* ``X-Frame-Options: DENY``
* ``Referrer-Policy: no-referrer``
* ``Permissions-Policy`` : désactivation de la caméra,
  du microphone et de la géolocalisation.

Trusted Host
------------

Le middleware ``TrustedHostMiddleware`` limite les noms d'hôtes
autorisés à ceux configurés dans ``DB_ALLOWED_HOSTS``.

Validation des données
----------------------

Les schémas Pydantic valident les données entrantes.
Les paramètres de pagination et les identifiants sont également
validés.

Les requêtes SQL sont exécutées avec SQLAlchemy et des paramètres
liés afin de limiter les risques d'injection SQL.

Configuration sensible
----------------------

Les paramètres de connexion à la base de données et la clé secrète
JWT sont fournis par des variables d'environnement.

Le fichier ``.env`` n'est pas versionné dans Git.

Limites et précautions de déploiement
-------------------------------------

Le rate limiting actuel utilise un stockage en mémoire.
Les compteurs ne sont donc pas partagés entre plusieurs processus
ou instances de l'application.

Pour un déploiement multi-instance, un stockage partagé tel que
Redis devra être configuré.

L'environnement de développement utilise HTTP local.
Un déploiement exposé sur Internet devra être protégé par HTTPS.

Les origines CORS ne sont pas ouvertes par défaut.
Elles devront être configurées explicitement si un frontend externe
doit accéder à l'API.
