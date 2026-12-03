# Synthèse scientifique de la veille technologique et réglementaire – A3

**Périmètre :** publications scientifiques et ressources réglementaires présentes dans
`analyses_veille.json` (version transmise le 2 décembre 2026).

## 1. Objet et périmètre

La veille porte sur le thème officiel du projet A3 :

**Analyse temporelle des trajectoires d’objets dans les flux vidéo par
l’intelligence artificielle : suivi multi-objets, extraction de caractéristiques
spatio-temporelles et prédiction de mouvement.**

L’analyse est organisée autour de trois axes techniques :

1. **Suivi multi-objets (MOT)** : maintien des identités et des trajectoires de
   plusieurs objets au fil des images, association des détections et gestion
   des observations partielles.
2. **Extraction de caractéristiques spatio-temporelles** : représentation et
   exploitation de la position, de la vitesse, de la direction, des déplacements
   relatifs et des interactions au cours du temps.
3. **Prédiction de mouvement** : estimation des positions, poses ou trajectoires
   futures à partir des observations disponibles.

Une veille réglementaire complémentaire porte sur la protection des données,
la sécurité des systèmes et les conditions de déploiement responsable de l’IA.

Cette synthèse repose sur les titres, résumés (abstracts ou contenus CNIL) et
analyses automatisées contenus dans le fichier transmis. Elle constitue une
analyse documentaire de premier niveau : les articles complets et leurs
protocoles expérimentaux n’ont pas tous été examinés. Les résultats rapportés
ci-dessous sont ceux décrits dans les résumés, et non une reproduction
indépendante des expériences.

## 2. Vue d’ensemble du corpus

Le fichier contient **18 entrées** :
- **15 publications scientifiques** issues du flux technique ;
- **3 ressources CNIL** issues de la veille réglementaire.

Les publications scientifiques couvrent principalement la prédiction de
mouvement. Le corpus comprend également des travaux sur le suivi distribué
multi-objets, le suivi visuel d’un objet unique, la segmentation vidéo et des
méthodes de représentation du mouvement.

La répartition initiale des catégories automatiques ne doit pas être interprétée
comme une validation définitive. La vérification des résumés révèle notamment
des erreurs de classement entre le suivi d’un objet unique (SOT) et le suivi
multi-objets (MOT), ainsi que des articles dont le lien avec A3 est indirect.

## 3. Synthèse par axe technique

### 3.1. Suivi multi-objets (MOT)

La publication **« Labelled Multi-Object Fusion for Distributed Tracking in
Partially Observable Heterogeneous Sensor Networks »** traite explicitement
du suivi distribué de plusieurs objets. Elle propose une fusion d’états et
d’identités provenant de capteurs hétérogènes, dans un contexte où le nombre
d’objets peut varier, où l’observation est partielle et où les ressources de
communication et de calcul sont limitées.

La fusion est formulée comme un problème d’affectation multidimensionnelle.
Les auteurs décrivent une génération d’hypothèses exploitant la parcimonie
géométrique, puis une formulation en programmation linéaire en nombres
entiers afin de réduire l’espace de recherche. Le résumé rapporte une
amélioration de la précision des trajectoires fusionnées et de la cohérence
des identités, tout en maintenant une complexité de communication et de
calcul jugée maîtrisable.

**Intérêt pour A3 :** cette approche éclaire les problèmes d’association,
de cohérence des identités et de continuité des trajectoires lorsque plusieurs
sources d’observation sont disponibles.

**Limite de transférabilité :** le travail porte sur des réseaux de capteurs
distribués et non spécifiquement sur le suivi d’objets dans un flux vidéo
monocaméra. Son application directe dépendrait de l’architecture d’acquisition
et de la disponibilité de plusieurs sources.

#### Travaux connexes à ne pas confondre avec le MOT

Deux publications classées automatiquement comme « Multi-Object Tracking »
concernent en réalité le **suivi visuel d’un objet unique (Single-Object
Tracking, SOT)** :

- **« Where to Search? Generative Search Center Prediction Enhancing Visual
  Object Tracking Under Fast Motion »** propose WhereTrack. Le système génère
  plusieurs centres de recherche candidats pour un objet suivi, puis choisit
  un centre à l’aide de caractéristiques visuelles et de mouvement. Le résumé
  rapporte des gains d’AUC allant jusqu’à 7,28 % sur les évaluations décrites.
  Le jeu FMD comprend 178 séquences et 48 catégories d’objets. Cette méthode
  est intéressante pour la robustesse au mouvement rapide, mais elle ne
  constitue pas une méthode MOT : elle ne traite pas simultanément plusieurs
  identités d’objets. La génération de centres de recherche futurs ne doit
  pas non plus être assimilée automatiquement à une prédiction complète de
  trajectoire.
- **« PARMA: PARallel Memory Arbitration Policies for SAM-Based Visual Object
  Tracking »** combine plusieurs politiques de mémoire de suivi et apprend
  à sélectionner leurs prédictions. Le résumé rapporte des résultats sur
  LaSOT, LaSOT-ext, UAV123, NFS et TNL2K. Il s’agit également de suivi visuel
  d’objet unique, et non de MOT. La gestion de mémoire et la limitation de
  la propagation d’erreurs peuvent néanmoins fournir des pistes
  méthodologiques pour des systèmes de suivi.

**Bilan de l’axe :** dans le corpus transmis, une publication traite directement
du suivi distribué multi-objets. Les deux travaux SOT sont à conserver comme
références méthodologiques périphériques, mais à exclure des résultats
spécifiques au MOT.

### 3.2. Extraction de caractéristiques spatio-temporelles

La publication **« Direction-Aware Kinematics-Conditioned Graph Hypernetwork
for Human Trajectory Prediction »** présente la contribution la plus
directement alignée sur cet axe. Elle utilise des caractéristiques cinématiques
relatives entre agents : vitesse, alignement, direction et temps estimé avant
le point de rapprochement le plus proche. Ces informations conditionnent les
messages échangés dans un graphe d’interactions.

L’objectif est de construire des relations entre agents davantage fondées
sur leur mouvement réel que sur la seule proximité géométrique ou sur des
poids d’attention appris. Le résumé indique que cette représentation permet
de modéliser des interactions dépendantes du contexte, avec une connectivité
plus parcimonieuse et une réduction du calcul inutile.

**Intérêt pour A3 :** ce travail illustre comment enrichir une trajectoire
avec des variables cinématiques et des relations entre objets. Il soutient
l’intérêt de calculer des caractéristiques telles que la vitesse, la direction,
le mouvement relatif et les interactions temporelles.

**Limite :** les caractéristiques sont exploitées dans un modèle de prédiction
de trajectoire humaine. Le résumé ne décrit pas un système autonome
d’extraction de trajectoires à partir de détections vidéo.

D’autres travaux apportent des éléments plus indirects :

- **« Evidence-Driven Failure Diagnosis and Recovery for Video Object
  Segmentation »** utilise un détecteur séquentiel de défaillances fondé sur
  l’accumulation d’indices issus des dynamiques temporelles. Le sujet principal
  est la détection et la correction des erreurs de segmentation vidéo,
  notamment en présence d’occclusions, de changements d’apparence et de
  distracteurs. Le résumé ne décrit pas une extraction explicite de
  caractéristiques de trajectoire telles que la vitesse ou la direction.
  Cette publication est donc connexe à l’analyse temporelle et à la fiabilité
  du suivi, mais ne constitue pas une contribution directe à l’extraction
  spatio-temporelle définie pour A3.
- **« FIDO the Robot Dog: Learning Dynamics Models via In-the-Wild Fetch »**
  étudie la collecte de données de dynamique d’objets à partir d’interactions
  réelles avec un robot quadrupède. Les observations comprennent notamment
  les trajectoires de balles et les effets de la gravité. Le travail est
  surtout pertinent pour la constitution de données et l’apprentissage de
  modèles de dynamique ; il ne décrit pas un module d’extraction de
  caractéristiques spatio-temporelles pour le suivi vidéo.

**Bilan de l’axe :** l’exploitation de caractéristiques cinématiques et
relationnelles apparaît comme une piste pertinente pour enrichir les
trajectoires. Le corpus contient toutefois peu de travaux portant directement
sur l’extraction de ces caractéristiques à partir de flux vidéo suivis.

### 3.3. Prédiction de mouvement

La prédiction de mouvement est l’axe le plus représenté dans le corpus.
Les publications couvrent plusieurs familles de méthodes et plusieurs domaines
d’application.

#### Prédiction de trajectoires et prise en compte des interactions

- **« Direction-Aware Kinematics-Conditioned Graph Hypernetwork for Human
  Trajectory Prediction »** conditionne les interactions entre piétons par
  leurs caractéristiques cinématiques relatives. Le résumé rapporte des
  résultats compétitifs par rapport à des méthodes graphes, attention et
  transformers, avec une réduction du coût de calcul grâce à une connectivité
  parcimonieuse.
- **« CiPAL: Scaling Probabilistic Learning Under Algebraic Constraints »**
  propose des couches probabilistes différentiables qui imposent des
  contraintes aux sorties prédictives. Les trajectoires peuvent ainsi
  respecter des contraintes telles que l’évitement d’obstacles ou des lois
  physiques. Le résumé rapporte des résultats améliorés sur des applications
  de prédiction de trajectoires et d’ingénierie optique, selon des métriques
  probabilistes et ponctuelles.
- **« Robust vessel trajectory prediction under long missing gaps »** propose
  DIDAM-Net pour prédire des trajectoires de navires à partir de données AIS
  comportant de longues séquences manquantes. Le mécanisme d’attention
  réduit l’influence des observations imputées jugées peu fiables. Le résumé
  indique une réduction des erreurs et une meilleure robustesse lorsque les
  données sont très clairsemées.
- **« Hamilton-Jacobi Networks: Unifying Conserved-Quantity Discovery and
  Symplectic Trajectory Prediction »** apprend une représentation des
  dynamiques hamiltoniennes afin de prédire des segments de trajectoire à
  partir d’une observation. La contribution est principalement théorique
  et concerne des systèmes dynamiques physiques. Elle est utile comme
  référence sur la modélisation des trajectoires, mais son transfert vers
  des objets détectés dans des vidéos n’est pas établi par le résumé.

#### Prédiction du mouvement humain et des poses

- **« CRISP: Skeleton-Aware Conformal Regions for Reliable Human Motion
  Prediction »** ajoute une quantification calibrée de l’incertitude à un
  prédicteur de mouvement humain 3D. La méthode construit des régions de
  prédiction en tenant compte des dépendances entre articulations et entre
  horizons temporels. Le résumé rapporte une couverture empirique proche
  du niveau cible et des régions plus compactes que celles de méthodes
  conformes de référence. L’intérêt pour A3 réside dans la possibilité
  d’accompagner une prédiction d’une estimation de sa fiabilité.
- **« Less Noise, More Motion: Revisiting Human Motion Diffusion »** compare
  plusieurs représentations du mouvement, cibles de prédiction et fonctions
  de perte pour les modèles de diffusion et de flow matching. Les auteurs
  mettent en avant la prédiction du mouvement propre à partir des positions
  articulaires brutes. Le résumé rapporte une réduction du FID de 40 % par
  rapport à des méthodes antérieures de diffusion du mouvement brut, avec
  moins d’évaluations du réseau dans les conditions étudiées.
- **« Semantic-Skeleton: Canonizing Quadruped Skeletons for Cross-Skeletal
  Pose Forecasting »** propose une représentation canonique permettant
  de prédire des poses 3D de quadrupèdes malgré des structures squelettiques
  différentes. Le résumé rapporte des améliorations de MPJPE et de PCP,
  y compris sur des animaux non vus pendant l’apprentissage. La méthode
  concerne la prédiction de poses animales ; son intérêt pour A3 est
  méthodologique et son transfert à des objets ou piétons n’est pas direct.

#### Anticipation du mouvement dans les scènes et la robotique

- **« Flow2Act: Learning to Act through Geometrically Grounded Motion
  Anticipation »** anticipe le déplacement de points de scène à partir
  d’observations visuelles et d’informations géométriques, puis utilise
  ces représentations pour conditionner la génération d’actions robotiques.
  Le travail montre l’intérêt d’associer géométrie, observations passées
  et anticipation du mouvement. Son objectif final est le contrôle robotique,
  et non le suivi multi-objets dans une vidéo.
- **« M-WAM: Motion-Centric World Action Model »** prédit des trajectoires
  3D de points de scène alignés sur les pixels, organisées sous forme de
  cartes de mouvement. Le mouvement 3D sert de signal de supervision pour
  l’apprentissage de politiques robotiques. Le résumé rapporte des gains
  de réussite dans plusieurs environnements de manipulation. Cette approche
  est pertinente pour la représentation dense du mouvement, mais son
  intégration à un système de suivi vidéo reste à étudier.
- **« FIDO the Robot Dog: Learning Dynamics Models via In-the-Wild Fetch »**
  apprend un modèle de dynamique à partir de trajectoires de balles observées
  dans des interactions réelles. Le résumé rapporte des gains de 29,1 %
  pour la prédiction de trajectoires de volant de badminton et de 26,8 %
  pour celles de balles de baseball par rapport à une référence VLM
  pré-entraînée, dans les tâches décrites. Le domaine est différent de la
  vidéosurveillance, mais le travail souligne l’importance de données
  variées et ancrées dans la dynamique réelle.

#### Travaux de portée plus indirecte

- **« Hodge Spectral Concentration in Simplicial Complex Neural Networks »**
  étudie la propagation des caractéristiques dans des réseaux neuronaux
  simpliciaux à l’aide de la décomposition de Hodge. Le résumé mentionne
  une validation comprenant la prédiction de trajectoires de dériveurs
  océaniques. La contribution principale porte néanmoins sur les propriétés
  spectrales des réseaux et non sur une méthode directement exploitable de
  prédiction de trajectoires vidéo. Elle est à considérer comme une référence
  théorique périphérique.

**Bilan de l’axe :** les travaux recensés montrent plusieurs orientations :
modèles relationnels fondés sur la cinématique, modèles probabilistes
respectant des contraintes, prédiction avec données manquantes, modèles
de mouvement humain et représentations géométriques ou 3D. Ils soulignent
également l’importance de la fiabilité des prédictions, de la qualité des
données et du choix de la représentation du mouvement.

## 4. Synthèse comparative

| Famille d’approches | Apport principal observé | Limite ou point de vigilance |
|---|---|---|
| Association et fusion multi-objets | Cohérence des identités et fusion de trajectoires | Dépendance au contexte multi-capteurs ; transfert vidéo à valider |
| Caractéristiques cinématiques et relationnelles | Vitesse, direction, alignement, mouvement relatif et interactions | Peu de travaux du corpus décrivent leur extraction directe depuis les flux vidéo |
| Prédiction probabiliste sous contraintes | Prédictions compatibles avec des contraintes physiques ou géométriques | Définition des contraintes et coût de calcul à examiner |
| Prédiction avec observations manquantes | Maintien de la continuité malgré des données incomplètes | Dépendance à la qualité de l’imputation et au type de données |
| Prédiction de pose et de mouvement humain | Modélisation temporelle et estimation de l’incertitude | Domaine parfois différent du suivi d’objets génériques |
| Représentations géométriques et 3D | Anticipation des déplacements de points ou de scènes | Applications principalement robotiques ; transfert à la vidéosurveillance non démontré |
| Suivi visuel à mémoire ou recherche adaptative | Robustesse aux changements d’apparence et aux mouvements rapides | Plusieurs travaux concernent le SOT et non le MOT |

Les résultats numériques mentionnés dans les résumés ne sont pas directement
comparables : les jeux de données, les tâches, les métriques et les protocoles
diffèrent. Ils ne permettent donc pas d’établir un classement global des
méthodes.

## 5. Veille réglementaire et protection des données

Trois ressources CNIL figurent dans le corpus.

### 5.1. Guide CNIL-HAS sur l’IA en contexte de soins

La CNIL et la Haute Autorité de santé ont publié un guide destiné à accompagner
le déploiement et l’utilisation responsables des systèmes d’IA dans le secteur
de la santé. Le guide couvre le cycle de vie du système : gouvernance,
acquisition, formation et habilitation, information des personnes, consentement,
supervision humaine, traçabilité, gestion de la qualité et fin de vie.

**Lien avec A3 :** cette ressource fournit des principes généraux de gouvernance,
de supervision et de traçabilité des systèmes d’IA. Son contexte est celui
des soins ; elle ne constitue pas une règle spécifique à la vidéosurveillance.

### 5.2. Présence de la CNIL au Salon des maires et des collectivités locales

La publication présente les actions d’accompagnement de la CNIL auprès des
collectivités territoriales et rappelle plusieurs thèmes de protection des
données : définition des finalités, transparence, droits des personnes,
cybersécurité et analyse d’impact.

**Lien avec A3 :** cette ressource constitue un point d’entrée vers les
recommandations destinées aux organismes publics. Son contenu est principalement
informatif et événementiel ; il apporte peu d’éléments techniques ou juridiques
spécifiques à l’analyse de trajectoires vidéo.

### 5.3. Sanctions CNIL relatives à la cybersécurité des collectivités

La CNIL rapporte dix sanctions simplifiées concernant des manquements à la
sécurité des systèmes d’information de collectivités territoriales et d’un
établissement public. Les points relevés comprennent notamment l’authentification
insuffisante, les accès permanents de prestataires, l’exploitation insuffisante
des journaux, le cloisonnement réseau insuffisant et l’utilisation de systèmes
obsolètes.

La publication mentionne également l’absence d’analyse d’impact préalable
pour certains dispositifs de vidéoprotection installés sur la voie publique,
qualifiés de surveillance systématique à grande échelle d’une zone accessible
au public. Elle renvoie notamment à l’article 32 du RGPD relatif à la sécurité
et à l’article 90 de la loi Informatique et Libertés concernant l’analyse
d’impact.

**Lien avec A3 :** cette ressource est directement pertinente pour les systèmes
de vidéoprotection. Elle rappelle l’importance de la sécurité technique,
de la journalisation, du contrôle des accès et de l’analyse d’impact lorsque
celle-ci est requise.

## 6. Enseignements pour le projet A3

La veille fait ressortir les orientations suivantes pour la suite du projet :

1. **Conserver une séparation nette entre détection, suivi et prédiction.**
   Une méthode de suivi visuel d’un objet unique ne doit pas être présentée
   comme une méthode MOT. La prédiction d’un centre de recherche ne constitue
   pas nécessairement une prédiction complète de trajectoire.
2. **Enrichir les trajectoires par des caractéristiques cinématiques.**
   La vitesse, la direction, le déplacement relatif et les interactions
   temporelles peuvent compléter les positions et aider à caractériser
   le comportement des objets.
3. **Évaluer la continuité et la fiabilité des trajectoires.**
   Les travaux sur la fusion d’identités, les observations manquantes,
   la mémoire de suivi et l’incertitude montrent que la qualité d’une
   trajectoire ne dépend pas uniquement de la précision de détection.
4. **Comparer les méthodes sur des protocoles cohérents.**
   Les métriques et jeux de données doivent être adaptés à chaque axe.
   Les résultats issus de domaines différents ne doivent pas être comparés
   directement.
5. **Prendre en compte les contraintes de déploiement.**
   La complexité de calcul, la latence, la robustesse et la traçabilité
   doivent être considérées en plus des performances prédictives.
6. **Intégrer les exigences de protection des données dès la conception.**
   Les finalités, les droits des personnes, la sécurité, la journalisation
   et la nécessité éventuelle d’une AIPD doivent être examinés selon le
   contexte réel de déploiement.

## 7. Orientations proposées pour le benchmark C7

À partir de cette veille, le benchmark pourra examiner :

- pour le **MOT** : la cohérence des identités, la continuité des trajectoires,
  les changements d’identité, la robustesse aux occultations et les coûts
  de calcul ;
- pour les **caractéristiques spatio-temporelles** : la stabilité des
  positions, la qualité des vitesses et directions estimées, la pertinence
  des relations entre objets et la sensibilité au bruit ;
- pour la **prédiction de mouvement** : les erreurs de prédiction à différents
  horizons, la robustesse aux observations manquantes, la prise en compte
  des interactions et la calibration de l’incertitude ;
- pour l’intégration : la latence, les ressources nécessaires, la facilité
  de paramétrage et les possibilités de journalisation.

Ces critères constituent des pistes à formaliser dans la méthodologie C7.
La sélection finale des méthodes devra tenir compte des besoins fonctionnels
et des contraintes techniques du projet.

## 8. Limites de la veille

Cette synthèse est fondée sur le corpus transmis et sur les résumés disponibles.
Elle présente plusieurs limites :

- l’analyse des articles complets n’a pas été réalisée pour chaque publication ;
- les résultats expérimentaux sont rapportés tels que présentés dans les
  résumés et n’ont pas été reproduits ;
- le corpus est hétérogène : vidéos, données AIS, mouvement humain, robotique,
  capteurs distribués et systèmes dynamiques ;
- certaines publications sont des références périphériques et ne répondent
  pas directement au besoin de suivi de trajectoires d’objets dans des flux
  vidéo ;
- la classification automatique initiale comporte des erreurs, notamment
  la confusion entre SOT et MOT ; une validation humaine est nécessaire.

La veille doit donc être actualisée et complétée par la lecture approfondie
des publications qui seront retenues pour le benchmark.

## 9. Conclusion

Le corpus étudié met principalement en avant les progrès de la prédiction
de mouvement : prise en compte des interactions, contraintes physiques,
données manquantes, incertitude et représentations géométriques ou 3D.
Il fournit également une référence directement consacrée au suivi distribué
multi-objets et plusieurs pistes méthodologiques issues du suivi visuel
d’objet unique.

Pour le projet A3, l’enseignement central est la nécessité de traiter la
trajectoire comme une information temporelle construite à partir d’un suivi
fiable, enrichie par des caractéristiques cinématiques et éventuellement
utilisée pour anticiper les déplacements futurs. Les travaux recensés
constituent une base de réflexion pour le benchmark C7, mais leur pertinence
opérationnelle devra être confirmée sur des données et des contraintes
proches du cas d’usage visé.

---

## Annexe – Publications scientifiques du corpus

1. [Direction-Aware Kinematics-Conditioned Graph Hypernetwork for Human
   Trajectory Prediction](https://arxiv.org/abs/2611.41838v1)
2. [CRISP: Skeleton-Aware Conformal Regions for Reliable Human Motion
   Prediction](https://arxiv.org/abs/2611.41122v1)
3. [Hamilton-Jacobi Networks: Unifying Conserved-Quantity Discovery and
   Symplectic Trajectory Prediction](https://arxiv.org/abs/2611.40029v1)
4. [Flow2Act: Learning to Act through Geometrically Grounded Motion
   Anticipation](https://arxiv.org/abs/2611.39834v1)
5. [Where to Search? Generative Search Center Prediction Enhancing Visual
   Object Tracking Under Fast Motion](https://arxiv.org/abs/2611.38586v1)
6. [Robust vessel trajectory prediction under long missing gaps](https://arxiv.org/abs/2611.37036v1)
7. [Semantic-Skeleton: Canonizing Quadruped Skeletons for Cross-Skeletal
   Pose Forecasting](https://arxiv.org/abs/2611.38100v1)
8. [PARMA: PARallel Memory Arbitration Policies for SAM-Based Visual Object
   Tracking](https://arxiv.org/abs/2611.38094v1)
9. [Hodge Spectral Concentration in Simplicial Complex Neural Networks](https://arxiv.org/abs/2611.41894v1)
10. [Labelled Multi-Object Fusion for Distributed Tracking in Partially
    Observable Heterogeneous Sensor Networks](https://arxiv.org/abs/2611.39539v1)
11. [Evidence-Driven Failure Diagnosis and Recovery for Video Object
    Segmentation](https://arxiv.org/abs/2611.38601v1)
12. [Less Noise, More Motion: Revisiting Human Motion Diffusion](https://arxiv.org/abs/2611.38246v1)
13. [CiPAL: Scaling Probabilistic Learning Under Algebraic Constraints](https://arxiv.org/abs/2611.37861v1)
14. [M-WAM: Motion-Centric World Action Model](https://arxiv.org/abs/2611.37674v1)
15. [FIDO the Robot Dog: Learning Dynamics Models via In-the-Wild Fetch](https://arxiv.org/abs/2611.37297v1)

## Annexe – Ressources réglementaires du corpus

- [IA en contexte de soins : accompagner le bon usage avec le guide CNIL et HAS](https://www.cnil.fr/fr/ia-en-soins-guide-has-cnil)
- [La CNIL sera présente au Salon des maires et des collectivités locales 2026](https://www.cnil.fr/fr/salon-maires-collectivites-2026)
- [Cybersécurité des collectivités territoriales : la CNIL prononce dix sanctions](https://www.cnil.fr/fr/sanctions-cybersecurite-collectivites-territoriales)
