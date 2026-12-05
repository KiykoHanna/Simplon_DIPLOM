
Authentification
================

Vue générale
------------

L'API utilise une authentification basée sur des jetons JWT
(JSON Web Token).

L'inscription et la connexion sont accessibles sans authentification.
Les autres routes de données nécessitent un jeton d'accès valide.

Inscription
-----------

**Endpoint :** ``POST /auth/register``

Permet de créer un compte utilisateur.

Données attendues :

* ``username`` : nom d'utilisateur.
* ``email`` : adresse e-mail valide.
* ``password`` : mot de passe.

Le mot de passe est haché avec Argon2 avant son stockage.
Le mot de passe en clair n'est jamais enregistré dans la base de données.

Réponse en cas de succès : ``201 Created``.

Connexion
---------

**Endpoint :** ``POST /auth/login``

Permet à un utilisateur de s'authentifier.

Données attendues :

* ``username`` : nom d'utilisateur.
* ``password`` : mot de passe.

En cas de succès, l'API retourne un jeton JWT.

Réponse en cas de succès : ``200 OK``.

Utilisation du jeton JWT
------------------------

Les routes protégées nécessitent un en-tête HTTP :

.. code-block:: text

   Authorization: Bearer <access_token>

Le jeton contient notamment :

* ``sub`` : identifiant de l'utilisateur.
* ``exp`` : date et heure d'expiration.

La durée de validité du jeton est configurable.
La valeur actuelle par défaut est de 30 minutes.

Gestion des mots de passe
-------------------------

Les mots de passe sont hachés avec Argon2 via la bibliothèque
``pwdlib``.

Les mots de passe en clair ne sont jamais retournés par l'API.

Gestion des erreurs
-------------------

* ``401 Unauthorized`` : identifiants incorrects ou jeton invalide.
* ``403 Forbidden`` : compte utilisateur inactif.
* ``409 Conflict`` : nom d'utilisateur ou adresse e-mail déjà utilisé.
* ``422 Unprocessable Entity`` : données invalides.
* ``429 Too Many Requests`` : limite de requêtes dépassée.
