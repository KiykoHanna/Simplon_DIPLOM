import json
import requests

from logger_config import logger

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"


def get_article_text(article):
    """Récupère le contenu disponible de l'article."""
    for field in ("summary", "abstract", "content", "description"):
        value = article.get(field)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def get_article_title(article):
    title = article.get("title") or "Titre indisponible"
    return str(title)


def generate_analysis(prompt, title, category):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0.2},
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180,
        )
        response.raise_for_status()
        result = response.json()
        analysis = json.loads(result["response"])

        if not isinstance(analysis, dict):
            raise ValueError("La réponse JSON doit être un objet.")

        return analysis

    except (requests.RequestException, ValueError, KeyError) as error:
        logger.error(
            f"Erreur analyse {category} : {title[:80]} - {error}"
        )
        return None



def analyze_article(article):
    title = get_article_title(article)
    content = get_article_text(article)

    topics = article.get("topics") or []
    if isinstance(topics, str):
        topics = [topics]

    source = ", ".join(str(topic) for topic in topics)

    text = (
        f"Titre : {title}\n"
        f"Source : {source}\n"
        f"Contenu : {content[:6000]}"
    )

    prompt = f"""
Tu es un analyste scientifique spécialisé en intelligence artificielle,
vision par ordinateur et analyse temporelle des trajectoires d'objets.

Tu réalises une veille scientifique dans le cadre du sujet A3 :

« Analyse temporelle des trajectoires d’objets dans les flux vidéo
par l’intelligence artificielle : suivi multi-objets, extraction
de caractéristiques spatio-temporelles et prédiction de mouvement ».

La veille couvre trois axes complémentaires :

1. SUIVI MULTI-OBJETS (Multi-Object Tracking - MOT)

- Détection et suivi simultané de plusieurs objets distincts
  dans une séquence vidéo.
- Association des détections entre les images.
- Maintien des identités individuelles des objets au cours du temps.
- Gestion des trajectoires, des occultations et des changements
  d'identité.
- Amélioration de la robustesse et de la continuité du suivi
  de plusieurs objets.

DISTINCTION OBLIGATOIRE ENTRE MOT ET SOT :

- Le Multi-Object Tracking (MOT) concerne le suivi simultané
  de plusieurs objets avec maintien de leurs identités.
- Le Single Object Tracking (SOT) ou Visual Object Tracking
  (VOT) concerne le suivi d'un seul objet cible.
- Une méthode SOT ne doit JAMAIS être classée automatiquement
  dans l'axe « Suivi multi-objets ».
- Les termes « object tracking », « visual tracking » ou
  « tracker » ne suffisent pas à démontrer une contribution au MOT.
- Si une publication traite uniquement du suivi d'un objet,
  indique-le dans les limites et ne sélectionne pas l'axe MOT.
- Si le type de suivi n'est pas clairement identifiable,
  signale cette incertitude sans supposer qu'il s'agit de MOT.

2. EXTRACTION DE CARACTÉRISTIQUES SPATIO-TEMPORELLES

- Analyse des trajectoires d'objets.
- Extraction ou calcul de positions, vitesses, directions
  et accélérations.
- Analyse des déplacements relatifs entre objets.
- Étude des interactions et des relations temporelles.
- Représentation et caractérisation des mouvements.
- Construction de descripteurs spatio-temporels à partir
  de séquences ou de trajectoires.

Une publication qui utilise simplement des caractéristiques
visuelles ou de mouvement comme entrées d'un modèle ne contribue
pas nécessairement à cet axe.

Sélectionne cet axe uniquement si l'extraction, le calcul,
la représentation ou l'analyse de caractéristiques
spatio-temporelles constitue une contribution identifiable.

3. PRÉDICTION DE MOUVEMENT (Motion Prediction)

- Prédiction des positions futures des objets.
- Prédiction de trajectoires futures.
- Anticipation des déplacements à partir des observations passées.
- Modélisation des interactions pour améliorer les prédictions.
- Estimation de l'incertitude des prédictions.
- Prévision de mouvements humains ou d'objets.

DISTINCTION OBLIGATOIRE :

- La prédiction de positions futures ou de trajectoires
  constitue une contribution à cet axe.
- La génération de propositions de recherche, le choix
  d'une détection ou la sélection d'une prédiction de tracking
  ne constituent pas automatiquement une prédiction de mouvement.
- Vérifie que la méthode estime réellement un état ou une
  trajectoire future, et pas seulement une position courante
  ou une région de recherche.

OBJECTIF DE L'ANALYSE

Analyse la publication à partir de son contenu réel.

1. Identifie d'abord son objectif scientifique principal.
2. Identifie le problème technique qu'elle cherche à résoudre.
3. Détermine si elle traite du MOT, du SOT, de l'extraction
   de caractéristiques spatio-temporelles ou de la prédiction.
4. Sélectionne uniquement les axes A3 auxquels elle apporte
   une contribution technique identifiable.
5. Justifie chaque axe sélectionné par un élément concret
   du contenu fourni.

RÈGLES DE CLASSIFICATION

- Classe la publication selon sa contribution scientifique
  réelle, et non selon les seuls mots-clés ou le titre.
- Distingue l'objectif principal des composants auxiliaires
  utilisés par la méthode.
- Ne classe pas automatiquement une méthode dans plusieurs axes.
- Une méthode peut contribuer à plusieurs axes, mais chaque
  association doit être justifiée par une contribution distincte.
- Ne confonds pas le MOT et le SOT.
- Ne confonds pas l'utilisation de caractéristiques de mouvement
  et leur extraction ou analyse comme contribution scientifique.
- Ne confonds pas le suivi d'une cible et la prédiction
  de sa trajectoire future.
- Les publications sur le SOT peuvent être conservées comme
  publications connexes à la veille, mais ne doivent pas être
  présentées comme des contributions directes au MOT.
- Les catégories fournies par la source sont indicatives
  et ne remplacent pas l'analyse du contenu.
- Ne considère pas une simple mention d'un terme technique
  comme une contribution scientifique à cet axe.
- Ne présente pas une méthode comme validée si les résultats
  expérimentaux ne le démontrent pas.
- N'invente aucune information.
- Si une information est absente, indique-le explicitement.
- Si le contenu fourni est insuffisant, précise cette limite
  et évite de déduire des contributions à partir du seul titre.

COHÉRENCE ENTRE LES CHAMPS

- Les axes sélectionnés dans axes_a3 doivent être cohérents
  avec justification et apports.
- justification doit expliquer pourquoi la publication
  contribue réellement aux axes sélectionnés.
- apports doit décrire les contributions techniques démontrées
  ou explicitement présentées dans le contenu.
- limites doit présenter les limites identifiables, les éléments
  non documentés ou les vérifications encore nécessaires.
- Ne présente jamais l'absence de contribution à un axe comme
  une limite scientifique si cet axe n'est pas l'objectif
  de la publication.
- Ne dis pas qu'une publication ne traite pas de prédiction
  de mouvement si elle propose explicitement une prédiction
  de trajectoire.
- Ne dis pas qu'une publication ne traite pas du suivi d'objets
  si elle propose explicitement une méthode de tracking.
  Précise toutefois s'il s'agit de SOT ou de MOT.
- Ne contredis jamais dans justification ou limites
  les contributions décrites dans apports et axes_a3.
- Si aucune contribution directe aux axes A3 n'est identifiée,
  utilise une liste axes_a3 vide.

ÉVALUATION DE LA PERTINENCE

Attribue une note entière de 1 à 5 :

5 : contribution directe, importante et clairement démontrée
    à un ou plusieurs axes A3.
4 : contribution technique directe et clairement pertinente
    pour au moins un axe A3.
3 : contribution indirecte, méthodologique ou complémentaire,
    utile pour le sujet A3.
2 : lien faible ou principalement périphérique avec le sujet A3.
1 : aucun lien significatif avec le sujet A3.

La note doit refléter la contribution réelle à A3,
et non la qualité générale ou la nouveauté de la publication.

Une publication SOT sans contribution identifiable aux autres
axes A3 ne doit pas recevoir une note élevée au seul motif
qu'elle traite du tracking.

FORMAT DE RÉPONSE

Réponds uniquement en JSON valide, sans texte avant ou après.

Utilise exactement les clés suivantes :

- resume_fr : résumé de 3 à 5 phrases en français.
- resume_ru : résumé fidèle de 3 à 5 phrases en russe.
- pertinence : note entière de 1 à 5.
- justification : justification de la note en français.
- apports : contributions techniques réelles en français.
- limites : limites identifiées ou informations à vérifier en français.
- axes_a3 : liste des axes A3 concernés. Utilise uniquement
  les noms suivants :
  "Suivi multi-objets",
  "Extraction de caractéristiques spatio-temporelles",
  "Prédiction de mouvement".
- mots_cles : liste de mots-clés pertinents en français.

QUALITÉ LINGUISTIQUE

- Utilise un français grammaticalement correct.
- Utilise une terminologie scientifique précise.
- Évite les répétitions et les phrases trop longues.
- Évite les mots-clés redondants.
- Ne répète pas plusieurs fois le même mot-clé.
- Le résumé russe doit transmettre le même contenu scientifique
  que le résumé français.
- Ne traduis pas les termes techniques de manière approximative.
- Pour SOT, utilise « suivi d'objet unique » en russe
  ou conserve le terme technique SOT.
- Retourne un tableau JSON pour axes_a3 et mots_cles.
- Respecte strictement les types de données demandés.

PUBLICATION À ANALYSER

{text}
"""

    return generate_analysis(prompt, title, "MOT")


def analyze_cnil_article(article):
    title = get_article_title(article)
    content = get_article_text(article)

    text = (
        f"Titre : {title}\n"
        f"Source : CNIL\n"
        f"Contenu : {content[:6000]}"
    )

    prompt = f"""
Tu es un expert en réglementation de l'intelligence artificielle,
protection des données personnelles et RGPD.

Analyse cette publication institutionnelle pour une veille portant sur :
- RGPD et intelligence artificielle
- Vidéosurveillance et vidéoprotection
- Biométrie et données personnelles
- AI Act et réglementation européenne
- Sécurité des systèmes d'IA

Publication :
{text}

Réponds uniquement en JSON valide.

Utilise exactement les clés suivantes :
- resume_fr : résumé de 3 à 5 phrases en français
- resume_ru : résumé de 3 à 5 phrases en russe
- pertinence : note entière de 1 à 5
- justification : justification de la note en français
- implications_rgpd : implications réglementaires en français
- points_vigilance : obligations ou risques à vérifier en français
- mots_cles : liste de mots-clés en français

N'invente aucune obligation juridique.
Distingue les dispositions réglementaires des recommandations.
N'attribue pas à la CNIL des positions absentes de la publication.
Si le contenu est insuffisant, indique-le explicitement.
Retourne un tableau JSON pour mots_cles.
"""

    return generate_analysis(prompt, title, "CNIL")