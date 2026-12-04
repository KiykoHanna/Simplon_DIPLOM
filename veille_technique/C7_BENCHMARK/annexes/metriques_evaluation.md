# Métriques et protocole d'évaluation des trajectoires

## 1. Objectif

Cette annexe définit les métriques utilisées pour évaluer les modèles de prédiction de trajectoires dans le cadre du benchmark C7.

L'évaluation porte principalement sur la capacité d'un modèle à prévoir les positions futures d'un objet à partir de son historique de déplacement.

Les métriques doivent permettre :
- de mesurer la précision spatiale des prédictions ;
- de comparer les modèles dans des conditions identiques ;
- d'étudier l'évolution de l'erreur selon l'horizon de prédiction ;
- de compléter l'analyse de précision par des mesures de performance d'exécution.

## 2. ADE — Average Displacement Error

L'ADE mesure l'erreur moyenne entre les positions prédites et les positions réelles sur l'ensemble de l'horizon de prédiction.

Pour une trajectoire contenant \(T\) positions futures :

\[
ADE = \frac{1}{T}
\sum_{t=1}^{T}
\left\|\hat{p}_t-p_t\right\|_2
\]

Avec :

- \(p_t\) : position réelle à l'instant \(t\) ;
- \(\hat{p}_t\) : position prédite ;
- \(T\) : nombre de positions futures ;
- \(\|\cdot\|_2\) : distance euclidienne.

Une valeur ADE plus faible indique une meilleure précision moyenne sur l'ensemble de la trajectoire prédite.

## 3. FDE — Final Displacement Error

La FDE mesure l'erreur entre la dernière position prédite et la dernière position réelle de l'horizon étudié.

\[
FDE = \left\|\hat{p}_T-p_T\right\|_2
\]

Cette métrique permet d'évaluer la précision de la position finale prévue.

Une valeur FDE plus faible indique une meilleure précision à la fin de l'horizon de prédiction.

## 4. Comparaison des prédictions multimodales

Certains modèles, notamment les modèles probabilistes ou fondés sur la diffusion, peuvent produire plusieurs trajectoires futures plausibles pour un même historique.

Dans ce cas, plusieurs prédictions sont disponibles :

\[
\hat{P} =
\{\hat{P}^{(1)}, \hat{P}^{(2)}, \ldots,
\hat{P}^{(K)}\}
\]

Une métrique de type *minimum over K* peut être utilisée :

\[
minADE_K =
\min_{k \in \{1,\ldots,K\}}
ADE(\hat{P}^{(k)},P)
\]

\[
minFDE_K =
\min_{k \in \{1,\ldots,K\}}
FDE(\hat{P}^{(k)},P)
\]

Ces métriques mesurent la qualité de la meilleure trajectoire parmi les \(K\) hypothèses générées.

**Précaution :** le nombre de trajectoires candidates \(K\) doit être identique pour tous les modèles comparés. Les résultats minADE et minFDE doivent être distingués des métriques calculées sur une seule prédiction.

## 5. Unités et système de coordonnées

Les métriques ADE et FDE dépendent directement du système de coordonnées utilisé.

Dans les datasets de suivi vidéo, les coordonnées sont souvent exprimées en pixels. Dans d'autres contextes, elles peuvent être exprimées en mètres ou dans un système normalisé.

Pour chaque expérimentation, il faut préciser :
- le système de coordonnées ;
- l'unité utilisée ;
- l'éventuelle normalisation appliquée ;
- la méthode de conversion des prédictions vers le système de référence.

Les résultats obtenus dans des systèmes différents ne doivent pas être comparés directement sans conversion appropriée.

Les valeurs calculées en pixels seront présentées comme des erreurs en pixels, et non comme des distances physiques.

## 6. Historique et horizon de prédiction

La comparaison doit utiliser les mêmes durées d'observation et de prédiction pour tous les modèles.

Deux paramètres doivent être définis :

- **Observation horizon :** durée de l'historique fourni au modèle.
- **Prediction horizon :** durée future à prédire.

Ces durées doivent être exprimées en secondes lorsque les fréquences d'images des séquences sont différentes.

Le nombre de frames correspondant est calculé à partir de la fréquence d'images :

\[
N = durée \times FPS
\]

La fréquence d'images doit donc être connue pour chaque séquence.

Si les modèles imposent des fenêtres temporelles différentes, une adaptation documentée sera nécessaire.

## 7. Agrégation des résultats

Les métriques seront d'abord calculées pour chaque trajectoire valide.

Les résultats pourront ensuite être agrégés :
- par séquence vidéo ;
- par dataset ;
- sur l'ensemble du jeu de test.

L'agrégation doit éviter qu'une séquence contenant beaucoup plus de trajectoires domine automatiquement le résultat global.

Il est recommandé de présenter :
- la moyenne ;
- la médiane lorsque la distribution des erreurs est asymétrique ;
- le nombre de trajectoires évaluées ;
- la dispersion des résultats, si elle est disponible.

Les résultats par dataset doivent rester visibles afin d'identifier les différences liées aux domaines et aux conditions de prise de vue.

## 8. Performance d'exécution

La précision ne suffit pas à déterminer si un modèle est adapté à une utilisation opérationnelle.

Les indicateurs complémentaires sont :

| Indicateur | Description |
|---|---|
| Latence | Temps nécessaire pour produire une prédiction |
| FPS | Nombre de prédictions traitées par seconde |
| RAM | Mémoire système utilisée |
| VRAM | Mémoire GPU utilisée |
| Paramètres | Taille du modèle, lorsque disponible |
| Complexité | Coût de calcul annoncé ou mesuré |

Les mesures doivent préciser le matériel, le nombre de trajectoires traitées, la taille du batch et les conditions d'exécution.

Il faut distinguer le temps d'inférence du modèle du temps total du pipeline comprenant le suivi, le prétraitement et la prédiction.

## 9. Comparaison avec le baseline Kalman

Les résultats existants du filtre de Kalman intégré au tracker VIDETICS pourront servir de référence classique.

La comparaison avec les modèles d'IA sera effectuée uniquement si les conditions suivantes sont compatibles :

- historique d'observation comparable ;
- même horizon de prédiction ;
- mêmes trajectoires de référence ;
- mêmes unités et coordonnées ;
- même définition des métriques.

Dans le cas contraire, les résultats seront présentés séparément avec une explication des différences expérimentales.

Aucune nouvelle implémentation du filtre de Kalman ni expérience indépendante n'est prévue dans le cadre de ce benchmark.

## 10. Tableau récapitulatif des métriques

| Catégorie | Métrique | Objectif | Sens favorable |
|---|---|---|---|
| Précision spatiale | ADE | Erreur moyenne sur l'horizon | Plus faible |
| Précision finale | FDE | Erreur à la dernière position | Plus faible |
| Prédiction multimodale | minADE_K | Meilleure erreur moyenne parmi K hypothèses | Plus faible |
| Prédiction multimodale | minFDE_K | Meilleure erreur finale parmi K hypothèses | Plus faible |
| Rapidité | Latence | Temps de prédiction | Plus faible |
| Débit | FPS | Vitesse de traitement | Plus élevé |
| Ressources | RAM / VRAM | Consommation mémoire | À minimiser selon le contexte |

## 11. Règles de validité des comparaisons

Une comparaison entre deux modèles est considérée comme valide uniquement si les conditions expérimentales sont suffisamment proches.

Les points suivants doivent être documentés :
1. mêmes séquences de test ou protocole de séparation équivalent ;
2. mêmes durées d'observation et de prédiction ;
3. mêmes unités et coordonnées ;
4. même nombre d'hypothèses pour les métriques multimodales ;
5. même méthode d'agrégation ;
6. conditions matérielles précisées pour les performances d'exécution.

Les métriques rapportées dans les publications scientifiques ne seront pas mélangées directement avec les résultats expérimentaux obtenus dans le projet DIPLOME.

Elles serviront de références documentaires, tandis que le classement principal reposera sur les mesures réalisées dans un protocole commun.

## 12. Sources méthodologiques

- ADE et FDE : métriques couramment utilisées dans la littérature sur la prédiction de trajectoires.
- AgentFormer : https://github.com/Khrylx/AgentFormer
- SingularTrajectory : https://github.com/InhwanBae/SingularTrajectory