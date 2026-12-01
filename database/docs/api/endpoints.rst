
API Endpoints
=============

Vue générale
------------

L'API expose des endpoints REST permettant de consulter les données
des expériences de tracking.

Les opérations de consultation utilisent la méthode HTTP ``GET``.
Les opérations d'inscription et d'authentification utilisent ``POST``.

Authentification
----------------

* ``POST /auth/register`` : création d'un compte utilisateur.
* ``POST /auth/login`` : authentification et obtention d'un jeton JWT.

Annotations
-----------

* ``GET /annotations`` : liste des annotations.
* ``GET /annotations/by-sequence/{sequence_id}`` : annotations
  associées à une séquence.
* ``GET /annotations/{annotation_id}`` : détail d'une annotation.

Datasets
--------

* ``GET /datasets`` : liste des datasets.
* ``GET /datasets/{dataset_id}`` : détail d'un dataset.

Sequences
---------

* ``GET /sequences`` : liste des séquences.
* ``GET /sequences/by-dataset/{dataset_id}`` : séquences d'un dataset.

Detections
----------

* ``GET /detections`` : liste des détections.
* ``GET /detections/{detection_id}`` : détail d'une détection.
* ``GET /detection-sets/by-sequence/{sequence_id}`` :
  ensembles de détections d'une séquence.
* ``GET /detection-sets/{detection_set_id}/detections`` :
  détections d'un ensemble.

Tracking Results
----------------

* ``GET /tracking-results`` : liste des résultats de tracking.
* ``GET /tracking-results/{result_id}`` : détail d'un résultat.
* ``GET /tracking-results/by-experiment/{experiment_id}`` :
  résultats d'une expérience.
* ``GET /tracking-results/by-sequence/{sequence_id}`` :
  résultats d'une séquence.
* ``GET /tracking-results/by-experiment/{experiment_id}/track/{track_id}`` :
  trajectoire d'un track dans une expérience.

Experiments
-----------

* ``GET /experiments`` : liste des expériences.
* ``GET /experiments/by-tracker/{tracker_id}`` :
  expériences associées à un tracker.
* ``GET /experiments/by-dataset/{dataset_id}`` :
  expériences associées à un dataset.
* ``GET /experiments/by-sequence/{sequence_id}`` :
  expériences associées à une séquence.
* ``GET /experiments/{experiment_id}`` : détail d'une expérience.

Trackers
--------

* ``GET /trackers`` : liste des trackers.
* ``GET /trackers/{tracker_id}`` : détail d'un tracker.

Evaluations
-----------

* ``GET /evaluation-runs`` : liste des exécutions d'évaluation.
* ``GET /evaluation-runs/{run_id}`` : détail d'une exécution.
* ``GET /experiments/{experiment_id}/evaluation-runs`` :
  évaluations d'une expérience.
* ``GET /evaluation-runs/{run_id}/metrics`` :
  métriques d'une exécution d'évaluation.

Benchmarks
----------

* ``GET /benchmark-trackers`` : liste des trackers évalués.
* ``GET /benchmark-trackers/{tracker_id}`` : détail d'un tracker.
* ``GET /benchmark-results`` : liste des résultats de benchmark.
* ``GET /benchmark-trackers/{tracker_id}/results`` :
  résultats d'un tracker.
* ``GET /benchmark-results/by-benchmark/{benchmark_name}`` :
  résultats par benchmark.
* ``GET /benchmark-results/by-dataset/{dataset_name}`` :
  résultats par dataset.
* ``GET /benchmark-results/by-metric/{metric_name}`` :
  résultats par métrique.

Health Check
------------

* ``GET /health`` : vérification de la disponibilité de l'API
  et de sa connexion à la base de données.

Documentation interactive
-------------------------

La spécification OpenAPI est accessible depuis :

* Swagger UI : ``/docs``
* ReDoc : ``/redoc``
* OpenAPI JSON : ``/openapi.json``
