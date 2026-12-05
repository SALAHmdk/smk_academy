"""Contenu de la formation « RAG : recherche augmentée » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content rag`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (Python 3.13,
NumPy 2.x, pandas 3.x, scikit-learn 1.9), ```solution-python / ```solution-text pour les corrections
(affichées repliées). Chaque bloc est autonome : il écrit lui-même son petit corpus de documents
internes d'une entreprise fictive (Ventoria), n'effectue aucun téléchargement et n'appelle aucun
service. Les plongements sont approchés par TF-IDF, LSA (TruncatedSVD) ou des vecteurs construits à la
main ; la génération par un LLM est SIMULÉE par une fonction locale, signalée comme telle.
Le bloc SQL pgvector (module 3) n'est pas exécuté et le texte le signale.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("rag_m3_m5", _Path(__file__).with_name("rag_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "rag",
    "title": "RAG : recherche augmentée",
    "subtitle": "Connecter un LLM à vos propres documents.",
    "description": (
        "Cette formation vous apprend à construire un système de génération augmentée par la recherche (RAG) : "
        "un assistant qui répond à partir de vos propres documents, en citant ses sources et en refusant de "
        "répondre quand l'information manque. Vous mettrez en place toute la chaîne en Python : ingestion et "
        "nettoyage, découpage, recherche lexicale (BM25) et vectorielle, index approximatifs, bases vectorielles, "
        "recherche hybride, reclassement, filtres de droits d'accès et prompt ancré. Vous apprendrez surtout à "
        "mesurer la qualité de la recherche et des réponses, jusqu'à un mini-projet complet sur la documentation "
        "interne d'une entreprise fictive."
    ),
    "category": "Intelligence artificielle",
    "category_slug": "intelligence-artificielle",
    "topic": "RAG",
    "cover_label": "RAG",
    "level": "avance",
    "duration_minutes": 420,
    "objectives": [
        "Découper et indexer des documents",
        "Utiliser une base vectorielle",
        "Évaluer les réponses",
    ],
    "prerequisites": [
        "Grands modèles de langage (LLM)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 37,
}

# ---------------------------------------------------------------------------
# Module 1 — Comprendre le RAG
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Ce qu'un LLM seul ne peut pas faire

Un grand modèle de langage (LLM, *large language model*) a appris sur une énorme quantité de textes, jusqu'à une certaine date. Il rédige très bien, résume, reformule. Mais demandez-lui « Combien de jours de télétravail sont autorisés chez nous ? » : il ne peut pas le savoir. Trois limites apparaissent aussitôt.

1. **Il ne connaît pas vos documents privés.** Le règlement intérieur, les procédures, les tickets du support, les contrats ne faisaient pas partie de ses données d'entraînement.
2. **Ses connaissances sont figées.** Une politique modifiée la semaine dernière lui est inconnue.
3. **Il ne cite pas de source vérifiable.** Lorsqu'il ne sait pas, il peut produire une réponse plausible mais fausse : on parle d'**hallucination**. L'utilisateur n'a aucun moyen de contrôler d'où vient l'information.

La formation « Grands modèles de langage (LLM) » vous a appris à rédiger des prompts, à appeler un modèle par API et à obtenir des sorties structurées. Nous partons de là, sans y revenir : ici, la question est **quoi mettre dans le prompt** pour que le modèle réponde à partir de vos documents.

## L'idée du RAG

Le **RAG** (*Retrieval-Augmented Generation*, génération augmentée par la recherche) ajoute une étape de **recherche** avant la génération :

1. on cherche, dans vos documents, les **passages** les plus utiles pour la question ;
2. on les place dans le prompt, avec la consigne de répondre **uniquement** à partir d'eux et de **citer** leur source ;
3. le LLM rédige la réponse.

Le modèle ne « sait » donc rien de plus : il **lit** au moment de répondre, comme un collègue à qui l'on tend les bonnes pages du classeur. Toute la difficulté, et l'essentiel de cette formation, consiste à trouver ces bonnes pages.

## Trois promesses

| Promesse | Comment le RAG la tient | Condition |
|---|---|---|
| Connaissances **privées** | les documents restent chez vous et sont lus à la demande | la recherche ne doit renvoyer que les documents que l'utilisateur a le droit de lire (module 3) |
| Connaissances **à jour** | modifier un document suffit : il est réindexé, sans réentraîner de modèle | l'index doit suivre les mises à jour et écarter les versions obsolètes |
| Réponses **citables** | chaque affirmation renvoie à un passage identifié | le prompt doit exiger les citations, et l'on vérifie qu'elles existent (module 4) |

> Le RAG réduit les hallucinations, il ne les supprime pas. Un modèle peut mal lire un passage, mélanger deux sources ou répondre alors que le passage ne contient pas l'information. C'est pourquoi le module 5 est entièrement consacré à l'évaluation.

## RAG ou ajustement fin ?

L'autre façon d'adapter un modèle est l'**ajustement fin** (*fine-tuning*) : on poursuit son entraînement sur vos propres exemples. Les deux approches ne répondent pas au même besoin.

| Critère | RAG | Ajustement fin |
|---|---|---|
| Ce qui change | le **contenu du prompt** | les **poids** du modèle |
| Ajouter ou corriger une information | réindexer un document (minutes) | refaire un entraînement |
| Traçabilité | citations vers les passages | aucune source identifiable |
| Droits d'accès par utilisateur | possibles (filtre à la recherche) | impossibles : ce qui est appris est accessible à tous |
| Bon usage | répondre à partir de **connaissances** qui évoluent | imposer un **style**, un format, un vocabulaire métier, une tâche répétitive |
| Données nécessaires | les documents eux-mêmes | des centaines d'exemples question → réponse de qualité |

Retenez une règle simple : **le RAG apporte des connaissances, l'ajustement fin apporte un savoir-faire**. Les deux se combinent : un modèle ajusté pour adopter le ton de l'entreprise peut tout à fait être alimenté par un RAG.

Une troisième option existe quand le corpus est petit : tout placer dans le prompt. Les modèles récents acceptent des contextes longs, mais chaque requête paie alors la lecture de tout le corpus (coût et temps de réponse), et les modèles exploitent souvent moins bien une information noyée dans un très long contexte. Dès que le corpus dépasse quelques dizaines de pages ou que les droits d'accès diffèrent selon les utilisateurs, la recherche redevient indispensable.

## Un premier RAG en quelques lignes

Voici l'idée réduite à l'essentiel, sur trois documents internes de Ventoria, une entreprise **fictive** qui servira d'exemple dans toute la formation. La « recherche » compte simplement les mots communs entre la question et chaque document ; le prompt est ensuite assemblé, prêt à être envoyé à un LLM.

```python
import re

documents = {
    "rh-conges": "Chaque salarié dispose de 25 jours ouvrés de congés payés par an. "
                 "Les demandes se font dans l'outil RH au moins deux semaines à l'avance.",
    "rh-teletravail": "Le télétravail est possible jusqu'à deux jours par semaine, "
                      "après accord du responsable d'équipe.",
    "it-mots-de-passe": "Le mot de passe doit être changé tous les 90 jours "
                        "et comporter au moins 12 caractères.",
}

def mots(texte):
    return set(re.findall(r"\w+", texte.lower()))

def rechercher(question):
    scores = {doc_id: len(mots(question) & mots(texte)) for doc_id, texte in documents.items()}
    return max(scores, key=scores.get), scores

question = "Combien de jours de congés ai-je par an ?"
doc_id, scores = rechercher(question)
print("Scores :", scores)
prompt = (
    "Réponds uniquement à partir du document ci-dessous et cite sa source entre crochets.\n"
    f"[{doc_id}] {documents[doc_id]}\n\n"
    f"Question : {question}"
)
print(prompt)
```

```text
Scores : {'rh-conges': 5, 'rh-teletravail': 2, 'it-mots-de-passe': 2}
Réponds uniquement à partir du document ci-dessous et cite sa source entre crochets.
[rh-conges] Chaque salarié dispose de 25 jours ouvrés de congés payés par an. Les demandes se font dans l'outil RH au moins deux semaines à l'avance.

Question : Combien de jours de congés ai-je par an ?
```

Le bon document est trouvé, et le prompt contient tout ce dont le modèle a besoin : la consigne, le passage identifié et la question. Un LLM répondrait alors « 25 jours ouvrés par an [rh-conges] ».

Remarquez pourtant la fragilité de cette recherche : les deux autres documents obtiennent des points grâce à des mots sans intérêt comme « de », « par » ou « jours ». Une question formulée avec « vacances » au lieu de « congés » échouerait. Les modules 2 à 4 remplacent ce comptage naïf par de vraies méthodes de recherche.

## Quand le RAG n'est pas la bonne réponse

- La question porte sur des **données structurées** (« chiffre d'affaires de mars ») : une requête SQL sur la base de données est plus fiable qu'une recherche dans des textes.
- La tâche ne demande **aucune connaissance externe** (reformuler un courriel, traduire) : un prompt simple suffit.
- Les documents sont **peu nombreux et stables** : les placer directement dans le prompt peut suffire.
- Les documents sont **de mauvaise qualité** (contradictoires, obsolètes) : le RAG les citera fidèlement. Il faut d'abord assainir la source.

## À retenir

- Un LLM seul ignore vos documents privés, ne suit pas leurs mises à jour et ne cite pas de source vérifiable.
- Le RAG **cherche** des passages pertinents, les **place dans le prompt** et demande au modèle de répondre **uniquement** à partir d'eux, en les citant.
- Le RAG apporte des connaissances qui évoluent ; l'ajustement fin apporte un style ou un savoir-faire.
- La qualité d'un RAG dépend d'abord de la qualité de sa **recherche** et de ses **documents**.
- Le RAG réduit les hallucinations sans les supprimer : il faut l'évaluer.

## Exercices

### Exercice 1 — RAG ou ajustement fin ?

Pour chaque besoin, choisissez RAG, ajustement fin ou ni l'un ni l'autre, et justifiez en une phrase : (a) un assistant qui répond aux questions sur les conditions générales de vente, modifiées chaque trimestre ; (b) un modèle qui doit toujours rédiger ses comptes rendus selon le gabarit maison ; (c) « Combien de commandes avons-nous reçues hier ? ».

```solution-text
(a) RAG : l'information est documentaire et change régulièrement ; il suffit de réindexer
    les nouvelles conditions, et les réponses peuvent citer l'article concerné.
(b) Ajustement fin (ou simplement un bon prompt avec le gabarit et un exemple) : il s'agit
    d'un format, pas d'une connaissance.
(c) Ni l'un ni l'autre : c'est une donnée chiffrée et structurée. Une requête SQL sur la base
    des commandes donne la réponse exacte ; un LLM peut éventuellement servir à formuler la
    requête ou à présenter le résultat.
```

### Exercice 2 — Les limites du comptage de mots

Reprenez le premier exemple et posez la question « Combien de vacances par an ? ». Quel document est choisi, et pourquoi ? Que faudrait-il pour que la recherche réussisse ?

```solution-python
import re

documents = {
    "rh-conges": "Chaque salarié dispose de 25 jours ouvrés de congés payés par an. "
                 "Les demandes se font dans l'outil RH au moins deux semaines à l'avance.",
    "rh-teletravail": "Le télétravail est possible jusqu'à deux jours par semaine, "
                      "après accord du responsable d'équipe.",
    "it-mots-de-passe": "Le mot de passe doit être changé tous les 90 jours "
                        "et comporter au moins 12 caractères.",
}

def mots(texte):
    return set(re.findall(r"\w+", texte.lower()))

question = "Combien de vacances par an ?"
print({d: sorted(mots(question) & mots(t)) for d, t in documents.items()})
# rh-conges gagne ici, mais seulement grâce à « de », « par » et « an » :
# « vacances » n'apparaît nulle part. Avec une autre formulation, le hasard des
# petits mots pourrait désigner un autre document. Il faut une recherche qui
# pondère les mots (BM25, module 2) et qui rapproche les synonymes (plongements).
```
"""

M1_L2 = r"""
## Deux phases : indexer, puis répondre

Un système RAG fonctionne en deux temps bien séparés.

- **L'indexation**, faite à l'avance (*hors ligne*) et à chaque mise à jour des documents : on prépare les documents pour qu'ils soient faciles à retrouver.
- **La réponse**, faite à chaque question (*en ligne*), en une ou quelques secondes : on cherche les passages, on construit le prompt, on génère.

```text
INDEXATION (à l'avance)
  documents ─► ingestion ─► nettoyage ─► découpage ─► plongements ─► index
                                                                     │
RÉPONSE (à chaque question)                                          ▼
  question ─► plongement ─► recherche (top k) ─► [reclassement] ─► prompt ─► LLM ─► réponse + citations
```

## Les étapes une par une

| Étape | Rôle | Où l'approfondir |
|---|---|---|
| **Ingestion** | récupérer les documents (fichiers, wiki, tickets) avec leurs **métadonnées** : source, date, auteur, droits | leçon 3 |
| **Nettoyage** | extraire le texte utile, retirer menus, en-têtes répétés, doublons | leçon 3 |
| **Découpage** (*chunking*) | couper les documents en **passages** (*chunks*) de taille raisonnable | module 2 |
| **Plongements** (*embeddings*) | transformer chaque passage en vecteur de nombres | module 2 |
| **Index** | ranger les vecteurs (et les mots) pour une recherche rapide | module 3 |
| **Recherche** | trouver les *k* passages les plus proches de la question | modules 2 à 4 |
| **Reclassement** (*reranking*) | réordonner finement les meilleurs candidats | module 4 |
| **Construction du prompt** | consignes + passages numérotés + question | module 4 |
| **Génération** | le LLM rédige la réponse | formation LLM |
| **Citations** | relier chaque affirmation à un passage, et le vérifier | modules 4 et 5 |

Chaque étape peut faire échouer la suivante : un PDF mal extrait donne des passages illisibles, un découpage maladroit sépare une règle de son exception, une recherche ratée prive le LLM de l'information. Quand une réponse est fausse, la première question à se poser est donc : **le bon passage figurait-il dans le prompt ?**

## Toute la chaîne en un seul programme

Le programme suivant enchaîne toutes les étapes sur un tout petit corpus. Les outils sont volontairement simples :

- découpage par phrase ;
- vecteurs **TF-IDF** (vus dans la formation NLP) à la place des plongements ;
- **génération simulée** : la fonction `llm_simule` n'est **pas** un modèle de langage. Elle se contente de recopier le passage le mieux classé, avec sa citation, pour que le programme tourne sans réseau. Dans un vrai système, c'est ici que le prompt affiché serait envoyé à l'API du LLM.

```python
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Ingestion : documents et métadonnées
documents = [
    {"id": "rh-conges", "texte": "Chaque salarié dispose de 25 jours ouvrés de congés payés par an. "
                                 "Les demandes se font dans l'outil RH deux semaines à l'avance."},
    {"id": "rh-teletravail", "texte": "Le télétravail est possible deux jours par semaine. "
                                      "Il nécessite l'accord du responsable d'équipe."},
    {"id": "it-materiel", "texte": "Un ordinateur portable est remis à chaque arrivée. "
                                   "Une panne se signale au support informatique par un ticket."},
]

# 2-3. Nettoyage et découpage : une phrase = un passage
passages = []
for doc in documents:
    for i, phrase in enumerate(re.split(r"(?<=\.)\s+", doc["texte"].strip())):
        passages.append({"id": f"{doc['id']}#{i}", "texte": phrase})

# 4-5. « Plongements » TF-IDF et index (une simple matrice)
vectoriseur = TfidfVectorizer()
index = vectoriseur.fit_transform([p["texte"] for p in passages])

# 6. Recherche des k meilleurs passages
def rechercher(question, k=2):
    scores = cosine_similarity(vectoriseur.transform([question]), index)[0]
    ordre = scores.argsort()[::-1][:k]
    return [(passages[i], round(float(scores[i]), 2)) for i in ordre]

# 7. Construction du prompt
def construire_prompt(question, resultats):
    contexte = "\n".join(f"[{p['id']}] {p['texte']}" for p, _ in resultats)
    return ("Réponds uniquement à partir des passages ci-dessous et cite-les entre crochets.\n"
            "Si l'information n'y figure pas, réponds : « Je ne sais pas. »\n\n"
            f"{contexte}\n\nQuestion : {question}")

# 8-9. Génération SIMULÉE (aucun LLM ici) et citation
def llm_simule(resultats, seuil=0.1):
    passage, score = resultats[0]
    if score < seuil:
        return "Je ne sais pas."
    return f"{passage['texte']} [{passage['id']}]"

question = "Le télétravail nécessite-t-il un accord ?"
resultats = rechercher(question)
print(construire_prompt(question, resultats))
print("---")
print("Réponse :", llm_simule(resultats))
print("Scores :", [s for _, s in resultats])
```

```text
Réponds uniquement à partir des passages ci-dessous et cite-les entre crochets.
Si l'information n'y figure pas, réponds : « Je ne sais pas. »

[rh-teletravail#1] Il nécessite l'accord du responsable d'équipe.
[rh-teletravail#0] Le télétravail est possible deux jours par semaine.

Question : Le télétravail nécessite-t-il un accord ?
---
Réponse : Il nécessite l'accord du responsable d'équipe. [rh-teletravail#1]
Scores : [0.51, 0.33]
```

Lisez le résultat dans l'ordre de la chaîne : la recherche a trouvé les deux phrases du document sur le télétravail, le prompt les présente avec leur identifiant, et la réponse cite sa source. Le passage décisif (« accord du responsable d'équipe ») est classé premier : un vrai LLM, qui lit les deux passages, pourrait répondre « Oui, il faut l'accord du responsable d'équipe [rh-teletravail#1] ».

Remarquez aussi la réponse simulée : « Il nécessite l'accord… ». Isolé, ce passage ne dit pas de quoi « il » parle. Découper phrase par phrase fait perdre du contexte ; le module 2 montre comment l'éviter.

## Une question sans réponse dans les documents

Que se passe-t-il si l'on demande quelque chose que les documents ne couvrent pas ? Le même programme, avec une autre question :

```python
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

textes = ["Chaque salarié dispose de 25 jours ouvrés de congés payés par an.",
          "Le télétravail est possible deux jours par semaine.",
          "Une panne se signale au support informatique par un ticket."]
mots_vides = ["au", "de", "est", "la", "le", "par", "quel", "comment", "se", "un", "une"]
vectoriseur = TfidfVectorizer(stop_words=mots_vides)
index = vectoriseur.fit_transform(textes)

for question in ["Quel est le montant de la prime de fin d'année ?",
                 "Comment signaler une panne ?"]:
    scores = cosine_similarity(vectoriseur.transform([question]), index)[0]
    meilleur = scores.argmax()
    decision = "répondre" if scores[meilleur] >= 0.1 else "refuser"
    print(f"{question} -> meilleur score {scores[meilleur]:.2f} : {decision}")
```

```text
Quel est le montant de la prime de fin d'année ? -> meilleur score 0.00 : refuser
Comment signaler une panne ? -> meilleur score 0.45 : répondre
```

Les **mots vides** (« de », « est », « le »…) sont retirés : sans cette précaution, la question sur la prime ressemblerait aux passages grâce à « de » et « est », et le score ne voudrait plus rien dire. Aucun passage ne parle de prime : le meilleur score est nul et le système refuse de répondre au lieu d'inventer. Ce **seuil** est une première protection, simple et efficace ; le prompt de génération en ajoute une seconde en demandant au modèle de dire « Je ne sais pas » si l'information manque (module 4).

> Un score faible ne prouve pas que la réponse est absente : la recherche peut aussi avoir échoué (synonymes, faute de frappe). Le seuil se règle sur un jeu de questions annotées, jamais au jugé.

## Ce que l'on règle dans une chaîne RAG

| Réglage | Effet si trop petit | Effet si trop grand |
|---|---|---|
| Taille des passages | contexte coupé, information incomplète | passages flous, prompt coûteux |
| Nombre *k* de passages | le bon passage manque | bruit, coût et temps de réponse accrus |
| Seuil de refus | réponses inventées sur des questions hors sujet | refus injustifiés |

Ces réglages ne se devinent pas : ils se **mesurent**. C'est l'objet du module 5.

## À retenir

- Un RAG a deux phases : l'**indexation** (à l'avance) et la **réponse** (à chaque question).
- La chaîne complète : ingestion, nettoyage, découpage, plongements, index, recherche, reclassement, prompt, génération, citations.
- Chaque étape conditionne la suivante ; une mauvaise réponse vient souvent d'une mauvaise recherche.
- Un **seuil** sur le score de recherche permet de refuser au lieu d'inventer.
- Taille des passages, *k* et seuil se règlent par la mesure, pas au jugé.

## Exercices

### Exercice 1 — Diagnostiquer une erreur

Un utilisateur demande « Combien de jours de télétravail ? » et le système répond « 25 jours [rh-conges#0] ». À quelle étape de la chaîne l'erreur s'est-elle probablement produite ? Comment le vérifier ?

```solution-text
La génération a fidèlement recopié un passage, mais ce n'était pas le bon : l'erreur vient de la
recherche (ou du découpage). « jours » apparaît dans les deux documents et le passage sur les congés
a été classé premier.
Vérification : afficher les passages renvoyés et leurs scores pour cette question, et regarder si le
passage sur le télétravail figure dans le top k. S'il y figure mais n'est pas utilisé, le problème est
dans le prompt ou la génération ; s'il n'y figure pas, il faut améliorer la recherche
(pondération des mots, plongements, recherche hybride, reclassement).
```

### Exercice 2 — Ajouter un document

Ajoutez au corpus du premier programme un document `rh-mutuelle` : « L'adhésion à la mutuelle d'entreprise est obligatoire. La carte de mutuelle est envoyée par courrier. » Que faut-il refaire pour que la question « Comment recevoir ma carte de mutuelle ? » trouve ce document ? Écrivez le code.

```solution-python
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    {"id": "rh-conges", "texte": "Chaque salarié dispose de 25 jours ouvrés de congés payés par an."},
    {"id": "rh-teletravail", "texte": "Le télétravail est possible deux jours par semaine."},
    {"id": "rh-mutuelle", "texte": "L'adhésion à la mutuelle d'entreprise est obligatoire. "
                                   "La carte de mutuelle est envoyée par courrier."},
]
passages = [{"id": f"{d['id']}#{i}", "texte": s}
            for d in documents
            for i, s in enumerate(re.split(r"(?<=\.)\s+", d["texte"]))]
# Il faut refaire le découpage ET l'indexation : le vocabulaire TF-IDF doit apprendre
# les nouveaux mots (« mutuelle », « carte »), sinon transform les ignorerait.
vectoriseur = TfidfVectorizer()
index = vectoriseur.fit_transform([p["texte"] for p in passages])
scores = cosine_similarity(vectoriseur.transform(["Comment recevoir ma carte de mutuelle ?"]), index)[0]
print(passages[scores.argmax()]["id"])   # rh-mutuelle#1
```
"""

M1_L3 = r"""
## La qualité commence à l'ingestion

L'adage « déchets en entrée, déchets en sortie » s'applique pleinement au RAG. Un LLM ne peut pas citer correctement un passage pollué par un menu de navigation, une page coupée au milieu d'un tableau ou trois copies du même document dans des versions différentes. L'**ingestion** consiste à récupérer les documents et leur texte ; le **nettoyage** consiste à ne garder que le contenu utile.

## D'où viennent les documents ?

| Source | Difficulté principale |
|---|---|
| Pages web, wiki interne (HTML) | menus, pieds de page, scripts mêlés au contenu |
| PDF | ordre de lecture (colonnes), en-têtes et numéros de page répétés, tableaux, PDF scannés (images sans texte) |
| Traitement de texte, présentations | structure (titres) à conserver, commentaires à écarter |
| Tickets, courriels | citations des messages précédents, signatures, données personnelles |
| Tableurs | une ligne de tableau n'a de sens qu'avec ses en-têtes de colonnes |

Pour chaque format, des bibliothèques d'extraction existent ; leurs résultats varient beaucoup selon les documents. **Regardez toujours le texte extrait** de quelques documents représentatifs avant d'indexer quoi que ce soit : c'est le contrôle le plus rentable de tout le projet.

> Un PDF scanné ne contient qu'une image : sans reconnaissance de caractères (OCR), son texte extrait est vide. Repérez ces documents (texte extrait très court pour un fichier volumineux) au lieu de les indexer silencieusement.

## Extraire le texte d'une page HTML

La bibliothèque standard de Python fournit `html.parser`. On ignore le contenu des balises de navigation et de script, et l'on repère les titres pour conserver la structure du document.

```python
from html.parser import HTMLParser

page = ("<html><head><title>Télétravail</title><script>suivi();</script></head>"
        "<body><nav>Accueil | RH | Informatique</nav>"
        "<h1>Politique de télétravail</h1>"
        "<p>Le télétravail est possible <b>deux jours</b> par semaine.</p>"
        "<h2>Demande</h2><p>La demande se fait   dans l'outil RH.</p>"
        "<footer>© Ventoria - Intranet</footer></body></html>")

class Extracteur(HTMLParser):
    IGNORER = {"script", "style", "nav", "footer", "head"}
    def __init__(self):
        super().__init__()
        self.pile, self.blocs = [], []
    def handle_starttag(self, tag, attrs):
        self.pile.append(tag)
        if tag in {"h1", "h2", "h3", "p", "li"}:
            self.blocs.append([tag, ""])
    def handle_endtag(self, tag):
        if self.pile and self.pile[-1] == tag:
            self.pile.pop()
    def handle_data(self, data):
        if self.IGNORER & set(self.pile) or not self.blocs:
            return
        self.blocs[-1][1] += data

ex = Extracteur()
ex.feed(page)
for balise, texte in ex.blocs:
    texte = " ".join(texte.split())
    prefixe = {"h1": "# ", "h2": "## "}.get(balise, "")
    print(prefixe + texte)
```

```text
# Politique de télétravail
Le télétravail est possible deux jours par semaine.
## Demande
La demande se fait dans l'outil RH.
```

Le menu, le script et le pied de page ont disparu ; les titres sont conservés sous forme Markdown (`#`, `##`), ce qui servira au découpage par structure (module 2) ; les espaces multiples sont réduits. Le mot en gras « deux jours » est resté dans sa phrase : on ne perd pas d'information en retirant la mise en forme.

## Normaliser le texte

Le même mot peut être encodé de plusieurs façons en Unicode : « é » peut être un seul caractère ou un « e » suivi d'un accent combinant. Les deux s'affichent pareil, mais ne sont pas égaux pour un programme. On normalise donc en forme **NFC**, et l'on remplace les espaces spéciales (espace insécable, retours à la ligne au milieu des phrases issus des PDF).

```python
import unicodedata

a = "télétravail"                     # é précomposé
b = "télétravail"         # e + accent aigu combinant
print(a == b, len(a), len(b))

def normaliser(texte):
    texte = unicodedata.normalize("NFC", texte)
    texte = texte.replace(" ", " ").replace(" ", " ")
    texte = texte.replace("-\n", "")          # mot coupé en fin de ligne (PDF)
    return " ".join(texte.split())

print(normaliser(a) == normaliser(b))
print(normaliser("Le télé-\ntravail est possible : deux jours\npar semaine."))
```

```text
False 11 13
True
Le télétravail est possible : deux jours par semaine.
```

> Ne normalisez pas trop : contrairement à la classification de textes, un RAG doit pouvoir **citer** le texte d'origine. Gardez la casse, les accents et la ponctuation dans le texte stocké ; les transformations plus agressives (minuscules, suppression des accents) se font au moment de la recherche lexicale, sur une copie.

## Retirer les lignes répétées

Les PDF répètent souvent un en-tête ou un pied de page sur chaque page (« Ventoria — Document interne — Page 3 »). Indexées, ces lignes polluent tous les passages. Une méthode simple : repérer les lignes présentes sur la majorité des pages, en ignorant les chiffres.

```python
import re
from collections import Counter

pages = [
    "Ventoria - Document interne - Page 1\nNotes de frais\nLes repas sont remboursés sur justificatif.",
    "Ventoria - Document interne - Page 2\nLe plafond dépend de la ville du déplacement.",
    "Ventoria - Document interne - Page 3\nLes frais de taxi nécessitent une autorisation.",
]

def gabarit(ligne):
    return re.sub(r"\d+", "#", ligne.strip())

compte = Counter(gabarit(l) for p in pages for l in set(p.splitlines()))
repetees = {g for g, n in compte.items() if n >= 0.6 * len(pages)}
print("Lignes répétées :", repetees)
propre = "\n".join(l for p in pages for l in p.splitlines() if gabarit(l) not in repetees)
print(propre)
```

```text
Lignes répétées : {'Ventoria - Document interne - Page #'}
Notes de frais
Les repas sont remboursés sur justificatif.
Le plafond dépend de la ville du déplacement.
Les frais de taxi nécessitent une autorisation.
```

## Supprimer les doublons

Une même procédure existe souvent en plusieurs exemplaires (copie dans un autre dossier, export PDF d'une page du wiki). Les doublons exacts se repèrent avec une **empreinte** (*hash*) du texte normalisé : deux textes identiques ont la même empreinte.

```python
import hashlib

documents = [
    {"source": "wiki/rh/teletravail", "texte": "Le télétravail est possible deux jours par semaine."},
    {"source": "partage/RH/teletravail.pdf", "texte": "Le  télétravail est possible deux jours par semaine. "},
    {"source": "wiki/it/materiel", "texte": "Une panne se signale au support informatique."},
]

def empreinte(texte):
    normalise = " ".join(texte.lower().split())
    return hashlib.sha256(normalise.encode("utf-8")).hexdigest()[:12]

vus, gardes = {}, []
for doc in documents:
    h = empreinte(doc["texte"])
    if h in vus:
        print(f"Doublon : {doc['source']} = {vus[h]}")
        continue
    vus[h] = doc["source"]
    gardes.append(doc)
print(len(gardes), "documents gardés")
```

```text
Doublon : partage/RH/teletravail.pdf = wiki/rh/teletravail
2 documents gardés
```

Les quasi-doublons (une phrase modifiée, une version plus récente) ne sont pas détectés par une empreinte exacte. On les repère avec une similarité élevée entre vecteurs (formation NLP), puis l'on décide lequel garder grâce aux **métadonnées** : la date de mise à jour et le statut (en vigueur, archivé).

## Conserver les métadonnées

Chaque document indexé doit garder ses **métadonnées** : elles servent à citer, à filtrer et à protéger.

| Métadonnée | Usage |
|---|---|
| identifiant, titre, URL ou chemin | citer la source, permettre à l'utilisateur de vérifier |
| date de mise à jour, version, statut | écarter les documents obsolètes, privilégier les récents |
| service, type de document, langue | filtrer la recherche (« seulement les procédures RH ») |
| groupes autorisés | n'afficher que ce que l'utilisateur a le droit de lire (module 3) |
| empreinte du contenu | savoir si le document a changé depuis la dernière indexation |

> Les droits d'accès doivent être récupérés **dès l'ingestion**, depuis le système d'origine (intranet, partage de fichiers). Un index qui a perdu cette information ne pourra plus protéger les documents confidentiels.

## À retenir

- La qualité d'un RAG se joue d'abord à l'ingestion : vérifiez à l'œil le texte extrait.
- Retirez menus, scripts, en-têtes et pieds de page répétés ; gardez les titres pour la structure.
- Normalisez l'Unicode (NFC) et les espaces, sans dénaturer le texte qui sera cité.
- Éliminez les doublons exacts par empreinte et traitez les versions grâce aux métadonnées.
- Conservez avec chaque document : source, date, statut et droits d'accès.

## Exercices

### Exercice 1 — Nettoyer une page de wiki

Adaptez l'extracteur HTML pour qu'il ignore aussi le contenu des balises `<aside>` (encadrés « Voir aussi ») et qu'il traite les éléments de liste `<li>` en les préfixant par « - ». Testez-le sur : `<h1>Matériel</h1><aside>Voir aussi : FAQ</aside><ul><li>Ordinateur portable</li><li>Casque</li></ul>`.

```solution-python
from html.parser import HTMLParser

class Extracteur(HTMLParser):
    IGNORER = {"script", "style", "nav", "footer", "head", "aside"}
    def __init__(self):
        super().__init__()
        self.pile, self.blocs = [], []
    def handle_starttag(self, tag, attrs):
        self.pile.append(tag)
        if tag in {"h1", "h2", "h3", "p", "li"}:
            self.blocs.append([tag, ""])
    def handle_endtag(self, tag):
        if self.pile and self.pile[-1] == tag:
            self.pile.pop()
    def handle_data(self, data):
        if self.IGNORER & set(self.pile) or not self.blocs:
            return
        self.blocs[-1][1] += data

ex = Extracteur()
ex.feed("<h1>Matériel</h1><aside>Voir aussi : FAQ</aside>"
        "<ul><li>Ordinateur portable</li><li>Casque</li></ul>")
for balise, texte in ex.blocs:
    prefixe = {"h1": "# ", "h2": "## ", "li": "- "}.get(balise, "")
    print(prefixe + " ".join(texte.split()))
# # Matériel
# - Ordinateur portable
# - Casque
```

### Exercice 2 — Quelles métadonnées ?

Vous indexez les comptes rendus des comités de direction (accès réservé aux directeurs) et le guide d'accueil des nouveaux arrivants (accès à tous). Listez les métadonnées indispensables pour chaque document et expliquez à quoi servira chacune.

```solution-text
Pour les deux : identifiant et titre (citation), URL ou chemin (vérification par l'utilisateur),
date de mise à jour et statut (fraîcheur, exclusion des versions archivées), empreinte du contenu
(réindexation incrémentale), type de document (filtre « comptes rendus » / « guides »).
Droits d'accès : groupes autorisés = ["direction"] pour les comptes rendus,
["tous"] pour le guide d'accueil. Ce champ servira à filtrer la recherche AVANT de construire le
prompt : un salarié qui n'est pas directeur ne doit jamais voir un passage de compte rendu, même
cité partiellement.
Pour les comptes rendus, la date de la réunion est aussi utile pour répondre aux questions datées.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Découper et représenter
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi découper ?

On n'indexe pas des documents entiers, mais des **passages** (*chunks*) de quelques phrases à quelques paragraphes. Trois raisons :

1. **La précision de la recherche.** Le vecteur d'un document de vingt pages mélange tous ses sujets : il ressemble un peu à tout et beaucoup à rien. Un passage court traite d'un sujet, et son vecteur le représente bien.
2. **La taille du prompt.** Le contexte d'un LLM est limité, et chaque token envoyé coûte du temps et de l'argent. Mieux vaut cinq passages ciblés que trois documents complets.
3. **La citation.** Citer « page 12, section Plafonds » est plus utile que citer un manuel entier.

Mais un passage trop court perd son contexte : « Ce délai est porté à un mois. » ne veut rien dire sans la phrase précédente. Tout l'art du découpage consiste à trouver le compromis.

## Découpage à taille fixe

La méthode la plus simple coupe le texte tous les *n* mots (ou tokens, ou caractères), sans regarder son contenu.

```python
texte = ("Les congés payés se posent dans l'outil RH. La demande doit être faite deux semaines "
         "à l'avance. Pendant la période estivale, ce délai est porté à un mois. Le responsable "
         "valide la demande sous cinq jours ouvrés.")

def decouper_fixe(texte, taille):
    mots = texte.split()
    return [" ".join(mots[i:i + taille]) for i in range(0, len(mots), taille)]

for i, passage in enumerate(decouper_fixe(texte, 12)):
    print(i, passage)
```

```text
0 Les congés payés se posent dans l'outil RH. La demande doit être
1 faite deux semaines à l'avance. Pendant la période estivale, ce délai est
2 porté à un mois. Le responsable valide la demande sous cinq jours
3 ouvrés.
```

C'est rapide et prévisible, mais les coupures tombent n'importe où : la règle « La demande doit être faite deux semaines à l'avance » est coupée entre les passages 0 et 1, et l'exception estivale (« ce délai est porté à un mois ») entre les passages 1 et 2. Aucun passage ne contient l'une ou l'autre en entier.

## Le chevauchement

Pour limiter les dégâts, on fait **chevaucher** les passages : chacun reprend les derniers mots du précédent (*overlap*). Une information située près d'une coupure se retrouve ainsi entière dans au moins un passage.

```python
texte = ("Les congés payés se posent dans l'outil RH. La demande doit être faite deux semaines "
         "à l'avance. Pendant la période estivale, ce délai est porté à un mois. Le responsable "
         "valide la demande sous cinq jours ouvrés.")

def decouper_chevauchement(texte, taille, chevauchement):
    mots = texte.split()
    pas = taille - chevauchement
    passages = []
    for debut in range(0, len(mots), pas):
        passages.append(" ".join(mots[debut:debut + taille]))
        if debut + taille >= len(mots):
            break
    return passages

for i, passage in enumerate(decouper_chevauchement(texte, 16, 6)):
    print(i, passage)
```

```text
0 Les congés payés se posent dans l'outil RH. La demande doit être faite deux semaines à
1 doit être faite deux semaines à l'avance. Pendant la période estivale, ce délai est porté à
2 estivale, ce délai est porté à un mois. Le responsable valide la demande sous cinq jours
3 valide la demande sous cinq jours ouvrés.
```

Cette fois, le passage 1 contient « deux semaines à l'avance » en entier et le passage 2 contient « ce délai est porté à un mois » en entier. Le prix à payer : plus de passages à indexer (le texte est en partie stocké deux fois) et des doublons partiels dans les résultats de recherche. Un chevauchement de 10 à 20 % de la taille du passage est un point de départ courant, à valider par la mesure.

## Découper en respectant les phrases

Mieux vaut ne jamais couper une phrase. On découpe d'abord en phrases, puis on **regroupe** des phrases consécutives tant que la taille maximale n'est pas atteinte. On peut aussi reprendre la dernière phrase du passage précédent comme chevauchement.

```python
import re

texte = ("Les congés payés se posent dans l'outil RH. La demande doit être faite deux semaines "
         "à l'avance. Pendant la période estivale, ce délai est porté à un mois. Le responsable "
         "valide la demande sous cinq jours ouvrés.")

def decouper_phrases(texte, max_mots, reprise=1):
    phrases = re.split(r"(?<=[.!?])\s+", texte.strip())
    passages, courant = [], []
    for phrase in phrases:
        if courant and len(" ".join(courant + [phrase]).split()) > max_mots:
            passages.append(" ".join(courant))
            courant = courant[-reprise:] if reprise else []
        courant.append(phrase)
    if courant:
        passages.append(" ".join(courant))
    return passages

for i, passage in enumerate(decouper_phrases(texte, 25)):
    print(i, passage)
```

```text
0 Les congés payés se posent dans l'outil RH. La demande doit être faite deux semaines à l'avance.
1 La demande doit être faite deux semaines à l'avance. Pendant la période estivale, ce délai est porté à un mois.
2 Pendant la période estivale, ce délai est porté à un mois. Le responsable valide la demande sous cinq jours ouvrés.
```

Chaque passage est fait de phrases complètes, et la phrase « La demande doit être faite deux semaines à l'avance. » accompagne son exception estivale dans le passage 1. Le découpage en phrases par expression régulière reste approximatif (abréviations comme « M. Dupont », nombres décimaux) ; il suffit pour des documents internes bien rédigés.

## Découper selon la structure

Les documents bien structurés (wiki, Markdown, documents avec titres) offrent les meilleures coupures : les **sections**. Chaque section traite d'un sujet, et son titre résume son contenu. On ajoute en plus le **chemin des titres** au début de chaque passage, pour qu'il garde son contexte une fois isolé.

```python
doc = "\n".join([
    "# Notes de frais",
    "## Repas",
    "Les repas en déplacement sont remboursés sur justificatif.",
    "Le plafond dépend de la ville.",
    "## Transports",
    "Le train est remboursé en seconde classe.",
    "### Taxi",
    "Le taxi nécessite l'accord préalable du responsable.",
])

def decouper_structure(doc):
    chemin, passages, lignes = [], [], []
    def fermer():
        if lignes:
            passages.append(" > ".join(chemin) + " : " + " ".join(lignes))
            lignes.clear()
    for ligne in doc.splitlines():
        if ligne.startswith("#"):
            fermer()
            niveau = len(ligne) - len(ligne.lstrip("#"))
            chemin[:] = chemin[:niveau - 1] + [ligne.lstrip("# ").strip()]
        elif ligne.strip():
            lignes.append(ligne.strip())
    fermer()
    return passages

for p in decouper_structure(doc):
    print(p)
```

```text
Notes de frais > Repas : Les repas en déplacement sont remboursés sur justificatif. Le plafond dépend de la ville.
Notes de frais > Transports : Le train est remboursé en seconde classe.
Notes de frais > Transports > Taxi : Le taxi nécessite l'accord préalable du responsable.
```

Le passage « Le taxi nécessite l'accord préalable du responsable. » commence maintenant par « Notes de frais > Transports > Taxi » : une recherche sur « remboursement taxi note de frais » le trouvera, ce qui serait bien moins sûr avec la phrase seule. Si une section est trop longue, on la redécoupe en phrases ; si elle est trop courte, on peut la fusionner avec la suivante.

## Choisir une stratégie

| Stratégie | Avantages | Inconvénients | Quand l'utiliser |
|---|---|---|---|
| Taille fixe | simple, rapide, taille garantie | coupe phrases et idées | textes sans structure, premier prototype |
| Taille fixe + chevauchement | moins d'informations coupées | index plus gros, doublons partiels | idem, en production |
| Par phrases regroupées | phrases intactes | taille variable | textes rédigés (procédures, articles) |
| Par structure (titres) | passages cohérents, contexte du titre | dépend de la qualité des titres | wiki, Markdown, documentation |

Quelques repères pour la **taille** :

- des passages **courts** (une à trois phrases) rendent la recherche précise mais obligent à en récupérer davantage ;
- des passages **longs** (plusieurs paragraphes) gardent le contexte mais diluent le vecteur et alourdissent le prompt ;
- les modèles de plongement ont une **longueur maximale** d'entrée : un texte plus long est tronqué sans prévenir, consultez la documentation du modèle utilisé.

> Une astuce répandue : indexer des passages **courts** pour une recherche précise, mais envoyer au LLM le passage **élargi** (avec ses voisins ou toute sa section). Il suffit de garder dans les métadonnées l'identifiant du document et la position du passage.

## À retenir

- On indexe des **passages**, pas des documents entiers : la recherche est plus précise et le prompt plus léger.
- Le découpage à taille fixe coupe n'importe où ; le **chevauchement** limite les informations perdues.
- Regrouper des **phrases complètes** évite de couper une règle au milieu.
- Le découpage **par structure** donne les passages les plus cohérents ; préfixez-les par leur chemin de titres.
- La bonne taille dépend des documents et des questions : elle se mesure (module 5).

## Exercices

### Exercice 1 — Compter les passages

Un document de 1 000 mots est découpé en passages de 200 mots avec un chevauchement de 50 mots, avec la fonction `decouper_chevauchement`. Combien de passages obtient-on ? Vérifiez en Python.

```solution-python
def decouper_chevauchement(texte, taille, chevauchement):
    mots = texte.split()
    pas = taille - chevauchement
    passages = []
    for debut in range(0, len(mots), pas):
        passages.append(" ".join(mots[debut:debut + taille]))
        if debut + taille >= len(mots):
            break
    return passages

texte = " ".join(f"mot{i}" for i in range(1000))
passages = decouper_chevauchement(texte, 200, 50)
print(len(passages))   # 7 : débuts 0, 150, 300, 450, 600, 750, 900 (le dernier va jusqu'à 1000)
```

### Exercice 2 — Une section trop longue

Modifiez `decouper_structure` pour que toute section de plus de `max_mots` mots soit redécoupée en morceaux de phrases (sans chevauchement), chaque morceau gardant le chemin des titres.

```solution-python
import re

def decouper_structure(doc, max_mots=12):
    chemin, passages, lignes = [], [], []
    def fermer():
        if not lignes:
            return
        phrases = re.split(r"(?<=[.!?])\s+", " ".join(lignes))
        courant = []
        for phrase in phrases:
            if courant and len(" ".join(courant + [phrase]).split()) > max_mots:
                passages.append(" > ".join(chemin) + " : " + " ".join(courant))
                courant = []
            courant.append(phrase)
        passages.append(" > ".join(chemin) + " : " + " ".join(courant))
        lignes.clear()
    for ligne in doc.splitlines():
        if ligne.startswith("#"):
            fermer()
            niveau = len(ligne) - len(ligne.lstrip("#"))
            chemin[:] = chemin[:niveau - 1] + [ligne.lstrip("# ").strip()]
        elif ligne.strip():
            lignes.append(ligne.strip())
    fermer()
    return passages

doc = ("# Repas\nLes repas sont remboursés sur justificatif. Le plafond dépend de la ville. "
       "Les boissons alcoolisées ne sont pas remboursées.")
for p in decouper_structure(doc):
    print(p)
# Repas : Les repas sont remboursés sur justificatif. Le plafond dépend de la ville.
# Repas : Les boissons alcoolisées ne sont pas remboursées.
```
"""

M2_L2 = r"""
## La recherche lexicale

La **recherche lexicale** trouve les passages qui contiennent **les mots de la question**. C'est le principe des moteurs de recherche classiques. Elle a été longtemps la seule méthode disponible et reste aujourd'hui indispensable dans un RAG, car elle excelle là où les plongements peinent :

- les **identifiants** : codes d'erreur (`ERR-504`), références de produits, numéros de procédure ;
- les **noms propres** et le jargon interne (« Kairos », le nom d'un logiciel maison) ;
- les **termes exacts** qu'un utilisateur recopie depuis un document.

Son point faible est symétrique : elle ignore les **synonymes**. « Vacances » ne trouve pas « congés ».

## Rappel : TF-IDF

La formation NLP a présenté la pondération **TF-IDF** : un mot pèse d'autant plus qu'il est fréquent dans le passage (TF) et rare dans le corpus (IDF). Les passages et la question deviennent des vecteurs, comparés par similarité cosinus. C'est déjà une recherche lexicale correcte. Les moteurs de recherche utilisent cependant le plus souvent une variante mieux adaptée : **BM25**.

## La formule BM25

BM25 (*Best Matching 25*) attribue à chaque passage *D* un score pour la question *Q* en additionnant la contribution de chaque mot *q* de la question :

score(D, Q) = Σ idf(q) × f(q, D) × (k1 + 1) / (f(q, D) + k1 × (1 − b + b × |D| / longueur_moyenne))

- `f(q, D)` : nombre d'occurrences du mot dans le passage ;
- `|D|` : longueur du passage (en mots) ; `longueur_moyenne` : longueur moyenne des passages ;
- `idf(q) = ln(1 + (N − n(q) + 0,5) / (n(q) + 0,5))`, avec *N* passages dont *n(q)* contiennent le mot ;
- `k1` (souvent entre 1,2 et 2) règle la **saturation** : la 2ᵉ occurrence d'un mot rapporte moins que la 1ʳᵉ, la 10ᵉ presque rien ;
- `b` (souvent 0,75) règle la **normalisation par la longueur** : un mot présent dans un passage court compte plus que dans un passage long.

Deux idées distinguent BM25 de TF-IDF brut : la **saturation** (répéter un mot dix fois ne rend pas un passage dix fois plus pertinent) et la **normalisation de longueur** réglable. Plusieurs variantes de la formule existent selon les moteurs ; elles partagent ces deux idées.

## BM25 en NumPy

Programmons BM25 nous-mêmes, sur des passages de la documentation de Ventoria.

```python
import re
import numpy as np

passages = [
    "Les congés payés se posent dans l'outil RH deux semaines à l'avance.",
    "Le télétravail est possible deux jours par semaine avec l'accord du responsable.",
    "Erreur ERR-504 dans Kairos : la connexion au serveur a expiré, relancez la synchronisation.",
    "Kairos est le logiciel de gestion des temps : chaque salarié y saisit ses heures.",
    "Une panne d'ordinateur se signale au support informatique par un ticket.",
    "Le support informatique répond aux tickets sous un jour ouvré.",
]

MOTS_VIDES = {"à", "au", "d", "de", "des", "du", "dans", "est", "l", "la", "le", "les",
              "par", "se", "sous", "sur", "un", "une", "y"}

def tokens(texte):
    return [m for m in re.findall(r"\w+(?:-\w+)*", texte.lower()) if m not in MOTS_VIDES]

class BM25:
    def __init__(self, textes, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.docs = [tokens(t) for t in textes]
        self.longueurs = np.array([len(d) for d in self.docs])
        self.moyenne = self.longueurs.mean()
        N = len(self.docs)
        df = {}
        for d in self.docs:
            for mot in set(d):
                df[mot] = df.get(mot, 0) + 1
        self.idf = {m: np.log(1 + (N - n + 0.5) / (n + 0.5)) for m, n in df.items()}

    def scores(self, question):
        s = np.zeros(len(self.docs))
        for q in set(tokens(question)):
            if q not in self.idf:
                continue
            f = np.array([d.count(q) for d in self.docs])
            norme = self.k1 * (1 - self.b + self.b * self.longueurs / self.moyenne)
            s += self.idf[q] * f * (self.k1 + 1) / (f + norme)
        return s

bm25 = BM25(passages)
for question in ["ERR-504", "Kairos saisie des heures", "délai de réponse du support"]:
    s = bm25.scores(question)
    ordre = s.argsort()[::-1][:2]
    print(question, "->", [(int(i), round(float(s[i]), 2)) for i in ordre])
```

```text
ERR-504 -> [(2, 1.44), (5, 0.0)]
Kairos saisie des heures -> [(3, 2.41), (2, 0.96)]
délai de réponse du support -> [(4, 1.15), (5, 1.08)]
```

- `ERR-504` est trouvé sans hésitation : le tokeniseur garde le code entier (le motif accepte les tirets entre caractères alphanumériques), et ce mot rare reçoit une IDF élevée.
- « Kairos saisie des heures » : le passage 3 contient « Kairos », « saisit » et « heures » ; le passage 2 ne partage que « Kairos » et arrive second. Notez que « saisie » et « saisit » sont des mots différents pour BM25 : seuls « kairos » et « heures » comptent.
- « délai de réponse du support » : seul « support » est commun avec la question, et il figure dans les passages 4 et 5. Le passage 4 (la panne) l'emporte de peu parce qu'il est un peu plus **court** une fois les mots vides retirés : avec `b = 0,75`, le même mot pèse plus dans un passage court. « délai » et « réponse » n'apparaissent nulle part (le passage 5 dit « répond », un autre mot pour BM25).

Ce dernier exemple montre la limite de la recherche lexicale : le passage qui répond vraiment (« répond aux tickets sous un jour ouvré ») n'arrive que second, et seulement grâce au mot « support », pas grâce au sens de la question.

Remarquez enfin la liste `MOTS_VIDES` : sans elle, « de » et « du » rapprochaient la dernière question du passage sur le télétravail (« l'accord du responsable »), qui sortait premier. Retirer les mots vides est un prétraitement important pour la recherche lexicale.

## L'effet des paramètres k1 et b

```python
import numpy as np

def contribution(f, longueur, moyenne=10, idf=1.0, k1=1.5, b=0.75):
    return idf * f * (k1 + 1) / (f + k1 * (1 - b + b * longueur / moyenne))

print("Saturation (k1 = 1.5, passage de longueur moyenne) :")
for f in [1, 2, 3, 5, 10]:
    print(f"  {f:2d} occurrence(s) -> {contribution(f, 10):.2f}")
print("Longueur du passage (1 occurrence) :")
for longueur in [5, 10, 20, 40]:
    print(f"  {longueur:2d} mots : b=0.75 -> {contribution(1, longueur):.2f}"
          f" | b=0 -> {contribution(1, longueur, b=0):.2f}")
```

```text
Saturation (k1 = 1.5, passage de longueur moyenne) :
   1 occurrence(s) -> 1.00
   2 occurrence(s) -> 1.43
   3 occurrence(s) -> 1.67
   5 occurrence(s) -> 1.92
  10 occurrence(s) -> 2.17
Longueur du passage (1 occurrence) :
   5 mots : b=0.75 -> 1.29 | b=0 -> 1.00
  10 mots : b=0.75 -> 1.00 | b=0 -> 1.00
  20 mots : b=0.75 -> 0.69 | b=0 -> 1.00
  40 mots : b=0.75 -> 0.43 | b=0 -> 1.00
```

La contribution d'un mot plafonne à `idf × (k1 + 1)`, soit 2,5 ici : passer de 5 à 10 occurrences ne rapporte presque plus rien. Avec `b = 0`, la longueur du passage est ignorée ; avec `b = 0,75`, une occurrence dans un passage de 5 mots vaut trois fois plus que dans un passage de 40 mots. Les valeurs par défaut conviennent dans la plupart des cas ; on ne les modifie qu'après mesure.

## TF-IDF ou BM25 ?

| | TF-IDF + cosinus | BM25 |
|---|---|---|
| Répétition d'un mot | proportionnelle (ou logarithmique avec `sublinear_tf`) | saturée, réglable par `k1` |
| Longueur du passage | normalisation complète du vecteur | normalisation réglable par `b` |
| Score | entre 0 et 1 | positif, sans maximum fixe |
| Usage | prototypes, petits corpus | standard des moteurs de recherche |

Sur de petits corpus, les deux méthodes donnent souvent des classements proches. Le score de BM25 n'est pas borné : on ne peut pas le comparer directement à une similarité cosinus, ce qui posera problème au moment de combiner les deux types de recherche (module 4).

> Le prétraitement compte autant que la formule : mettre en minuscules, garder les codes avec tirets, éventuellement retirer les accents ou raciniser (formation NLP). Appliquez **exactement** le même traitement aux passages et aux questions.

## À retenir

- La recherche lexicale trouve les mots exacts : idéale pour les codes, noms propres et termes techniques.
- Elle ignore les synonymes et les reformulations.
- BM25 ajoute à l'idée de TF-IDF la **saturation** (`k1`) et une normalisation de **longueur** réglable (`b`).
- Les scores BM25 ne sont pas bornés : ils ne se comparent pas directement à des similarités cosinus.
- Le même prétraitement doit s'appliquer aux passages et aux questions.

## Exercices

### Exercice 1 — Calcul à la main

Avec k1 = 1,5 et b = 0,75, un mot d'IDF 2 apparaît 2 fois dans un passage dont la longueur est égale à la longueur moyenne. Calculez sa contribution, puis vérifiez avec Python.

```solution-python
idf, f, k1, b = 2.0, 2, 1.5, 0.75
# Longueur = moyenne : 1 - b + b * 1 = 1, donc le dénominateur vaut f + k1 = 3.5
contribution = idf * f * (k1 + 1) / (f + k1 * (1 - b + b * 1))
print(round(contribution, 3))   # 2 * 2 * 2.5 / 3.5 = 2.857
```

### Exercice 2 — Le problème des accents

Un utilisateur tape « conges payes » sans accents. Que renvoie la classe `BM25` de la leçon ? Proposez une correction du tokeniseur et vérifiez qu'elle fonctionne.

```solution-python
import re
import unicodedata

def sans_accents(texte):
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")

def tokens(texte):
    return re.findall(r"\w+(?:-\w+)*", sans_accents(texte.lower()))

print(tokens("Les congés payés"))   # ['les', 'conges', 'payes']
print(tokens("conges payes"))       # ['conges', 'payes']
# Avec le tokeniseur d'origine, « conges » et « congés » sont des mots différents :
# aucun passage ne contient « conges », le score est nul partout.
# Retirer les accents des passages ET des questions résout le problème ; le texte stocké
# pour la citation, lui, garde ses accents.
```
"""

M2_L3 = r"""
## Au-delà des mots exacts

La recherche lexicale échoue dès que la question et le passage n'emploient pas les mêmes mots : « Combien de vacances puis-je prendre ? » face à « Chaque salarié dispose de 25 jours de congés ». Les **plongements** (*embeddings*) résolvent ce problème : ils représentent chaque texte par un **vecteur dense** (quelques centaines à quelques milliers de nombres, presque tous non nuls) construit de telle sorte que **deux textes de sens proche aient des vecteurs proches**, même sans mot commun.

La recherche devient alors **vectorielle** (ou *sémantique*) : on calcule le plongement de la question et l'on cherche les passages dont le plongement est le plus proche, en général au sens de la **similarité cosinus**.

## D'où viennent les plongements ?

Dans un vrai système, ils sont produits par un **modèle de plongement** : un réseau de neurones, de la famille des transformers (formation NLP, module 5), entraîné sur de grandes quantités de paires de textes pour rapprocher ceux qui se correspondent (une question et sa réponse, deux paraphrases) et éloigner les autres. On l'utilise soit localement (modèles ouverts), soit par l'API d'un fournisseur.

Cet environnement de formation n'a pas accès au réseau et ne peut pas télécharger de modèle. Nous allons donc **approcher** les plongements de deux façons, qui illustrent fidèlement le principe :

1. des vecteurs **construits à la main**, pour voir ce qu'est un espace sémantique ;
2. la **LSA** (analyse sémantique latente), une méthode statistique classique qui compresse la matrice TF-IDF.

> Les modèles de plongement réels donnent de bien meilleurs résultats que ces approximations : ils ont appris le sens des mots sur des milliards de phrases, gèrent les fautes, les tournures et souvent plusieurs langues. Le code de recherche, lui, reste exactement le même : seule la fonction qui transforme un texte en vecteur change.

## Un espace sémantique construit à la main

Imaginons un espace à quatre dimensions, chacune associée à un thème : absences, informatique, argent, lieu de travail. Chaque mot reçoit un vecteur selon ses thèmes ; un texte est représenté par la moyenne des vecteurs de ses mots connus.

```python
import numpy as np

#                     absences  informatique  argent  lieu
vecteurs = {
    "congés":         [1.0,     0.0,          0.0,    0.0],
    "vacances":       [0.9,     0.0,          0.1,    0.0],
    "absence":        [0.8,     0.0,          0.0,    0.1],
    "ordinateur":     [0.0,     1.0,          0.0,    0.0],
    "panne":          [0.0,     0.9,          0.0,    0.0],
    "remboursement":  [0.0,     0.0,          1.0,    0.0],
    "frais":          [0.0,     0.0,          0.9,    0.1],
    "télétravail":    [0.2,     0.1,          0.0,    1.0],
    "domicile":       [0.0,     0.0,          0.0,    0.9],
}

def plonger(texte):
    connus = [vecteurs[m] for m in texte.lower().split() if m in vecteurs]
    v = np.mean(connus, axis=0)
    return v / np.linalg.norm(v)

passages = ["solde de congés annuel", "panne de mon ordinateur",
            "remboursement des frais", "jours de télétravail"]
P = np.array([plonger(p) for p in passages])

for question in ["mes vacances", "travailler depuis mon domicile"]:
    scores = P @ plonger(question)
    print(question, "->", passages[scores.argmax()], scores.round(2))
```

```text
mes vacances -> solde de congés annuel [0.99 0.   0.11 0.19]
travailler depuis mon domicile -> jours de télétravail [0.   0.   0.05 0.98]
```

« mes vacances » trouve « solde de congés annuel » sans aucun mot commun : les deux vecteurs pointent dans la même direction (le thème « absences »). Comme les vecteurs sont **normalisés** (longueur 1), la similarité cosinus se réduit à un simple produit scalaire `P @ q`, ce qui rend le calcul très rapide.

Un vrai modèle fait la même chose, mais avec des centaines de dimensions qui ne correspondent à aucun thème nommé, et apprises plutôt qu'écrites à la main.

## La LSA : des thèmes appris à partir des cooccurrences

La **LSA** (*Latent Semantic Analysis*) applique une décomposition en valeurs singulières tronquée (`TruncatedSVD` dans scikit-learn) à la matrice TF-IDF. Elle résume les milliers de colonnes (une par mot) en quelques **dimensions latentes**. Des mots qui apparaissent souvent dans les mêmes passages (« congés » et « vacances ») se retrouvent proches dans cet espace réduit : un passage peut alors ressembler à une question sans partager ses mots.

```python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize

passages = [
    "Les congés payés se posent dans l'outil RH deux semaines à l'avance.",
    "Pendant les vacances scolaires, les congés sont validés par le responsable.",
    "Vacances d'été : posez vos congés avant le 31 mars.",
    "Le télétravail est possible deux jours par semaine.",
    "Le télétravail depuis l'étranger nécessite un accord écrit.",
    "Une panne d'ordinateur se signale au support informatique.",
    "Le support informatique remplace l'ordinateur sous 48 heures.",
    "Les frais de repas sont remboursés sur justificatif.",
    "Les frais de train sont remboursés avec la note de frais.",
]
tfidf = TfidfVectorizer()
X = tfidf.fit_transform(passages)
svd = TruncatedSVD(n_components=4, random_state=0)
Z = normalize(svd.fit_transform(X))          # plongements LSA normalisés

question = "vacances"
q_tfidf = tfidf.transform([question])
q_lsa = normalize(svd.transform(q_tfidf))
print("TF-IDF :", (X @ q_tfidf.T).toarray().ravel().round(2))
print("LSA    :", (Z @ q_lsa.T).ravel().round(2))
```

```text
TF-IDF : [0.   0.29 0.31 0.   0.   0.   0.   0.   0.  ]
LSA    : [ 0.96  0.91  0.99  0.34 -0.1  -0.04 -0.06  0.05 -0.01]
```

Avec TF-IDF, le passage 0 (« Les congés payés se posent… ») obtient un score nul : il ne contient pas le mot « vacances ». Avec la LSA, il obtient l'un des meilleurs scores, car « congés » et « vacances » apparaissent ensemble dans les passages 1 et 2 : la décomposition les a placés sur la même dimension latente. Les passages sur l'informatique et les frais restent proches de zéro.

Notez aussi que les scores LSA peuvent être **négatifs** : contrairement aux vecteurs TF-IDF, les plongements denses ont des composantes de signe quelconque, et le cosinus varie entre −1 et 1.

> La LSA a besoin d'un corpus assez riche pour apprendre des cooccurrences fiables ; sur neuf phrases, elle fonctionne parce que l'exemple a été construit pour cela. Elle sert ici à illustrer l'idée ; en production, utilisez un modèle de plongement.

## Les règles d'or des plongements

1. **Le même modèle pour les passages et pour les questions.** Deux modèles différents produisent des espaces incompatibles : comparer leurs vecteurs n'a aucun sens.
2. **Changer de modèle oblige à tout réindexer.** Conservez dans l'index le nom et la version du modèle utilisé.
3. **Normalisez les vecteurs** si la base de données utilise le produit scalaire : le cosinus et le produit scalaire deviennent alors équivalents.
4. **Respectez la longueur maximale** d'entrée du modèle : au-delà, le texte est tronqué.
5. **Lisez la documentation du modèle** : certains attendent un préfixe différent pour les questions et pour les passages, ou fonctionnent mieux dans certaines langues.

## Lexical ou vectoriel ?

| | Recherche lexicale (BM25) | Recherche vectorielle (plongements) |
|---|---|---|
| Synonymes, reformulations | non | oui |
| Codes, noms propres, termes rares | excellent | souvent médiocre |
| Explicabilité | on voit quels mots ont compté | difficile à expliquer |
| Coût d'indexation | faible | calcul d'un plongement par passage |
| Dépendance à un modèle | aucune | oui (réindexer si l'on change) |

Les deux approches sont **complémentaires** : la recherche hybride (module 4) les combine pour profiter des forces de chacune.

## À retenir

- Un plongement est un vecteur dense ; deux textes de sens proche ont des plongements proches.
- La recherche vectorielle trouve les reformulations et les synonymes que la recherche lexicale manque.
- Avec des vecteurs normalisés, la similarité cosinus est un simple produit scalaire.
- La LSA (TF-IDF + `TruncatedSVD`) illustre l'idée ; les modèles de plongement réels sont bien meilleurs.
- Le même modèle doit servir aux passages et aux questions ; changer de modèle impose de réindexer.

## Exercices

### Exercice 1 — Compléter l'espace

Dans l'espace construit à la main, ajoutez les mots « justificatif » (thème argent) et « écran » (thème informatique), puis vérifiez que « écran cassé » trouve le passage sur la panne d'ordinateur.

```solution-python
import numpy as np

vecteurs = {
    "congés": [1.0, 0.0, 0.0, 0.0], "ordinateur": [0.0, 1.0, 0.0, 0.0],
    "panne": [0.0, 0.9, 0.0, 0.0], "remboursement": [0.0, 0.0, 1.0, 0.0],
    "frais": [0.0, 0.0, 0.9, 0.1], "télétravail": [0.2, 0.1, 0.0, 1.0],
    "justificatif": [0.0, 0.0, 0.8, 0.0], "écran": [0.0, 0.9, 0.0, 0.0],
}

def plonger(texte):
    v = np.mean([vecteurs[m] for m in texte.lower().split() if m in vecteurs], axis=0)
    return v / np.linalg.norm(v)

passages = ["solde de congés annuel", "panne de mon ordinateur",
            "remboursement des frais", "jours de télétravail"]
P = np.array([plonger(p) for p in passages])
print(passages[(P @ plonger("écran cassé")).argmax()])   # panne de mon ordinateur
# « cassé » est inconnu et simplement ignoré ; si AUCUN mot n'était connu,
# np.mean d'une liste vide produirait un vecteur invalide : un vrai modèle n'a pas ce problème.
```

### Exercice 2 — Pourquoi pas deux modèles ?

Un collègue propose d'indexer les passages avec un modèle de plongement A (le plus précis) et d'encoder les questions avec un modèle B (le moins cher). Expliquez pourquoi cela ne fonctionne pas.

```solution-text
Chaque modèle construit son propre espace vectoriel : la dimension 17 du modèle A n'a aucun rapport
avec la dimension 17 du modèle B (les deux modèles n'ont souvent même pas le même nombre de
dimensions). La similarité cosinus entre un vecteur de A et un vecteur de B ne mesure donc rien.
Pour réduire les coûts, il faut choisir UN modèle pour les deux usages, ou bien utiliser un modèle
moins cher pour tout (et réindexer), puis mesurer la perte de qualité sur le jeu d'évaluation.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Que signifie l'acronyme RAG ?", None,
     ["Recherche automatique de graphes", "Génération augmentée par la recherche (Retrieval-Augmented Generation)",
      "Réseau d'apprentissage génératif", "Requête assistée par grammaire"], [1],
     "RAG signifie Retrieval-Augmented Generation : on recherche des passages pertinents dans vos documents, puis on les donne au modèle pour qu'il génère sa réponse à partir d'eux."),
    ("multiple", "Quelles limites d'un LLM seul le RAG permet-il de compenser ?", None,
     ["Il ignore les documents privés de l'entreprise", "Ses connaissances sont figées à sa date d'entraînement",
      "Il ne fournit pas de source vérifiable", "Il ne sait pas rédiger en français"], [0, 1, 2],
     "Le RAG fournit au modèle des passages de vos documents, à jour et identifiés, ce qui lui permet de répondre sur des connaissances privées et récentes en citant ses sources. La rédaction en français n'est pas une limite que le RAG cherche à corriger."),
    ("single", "Une politique interne change chaque mois. Quelle approche permet au système d'en tenir compte le plus simplement ?", None,
     ["Réentraîner le modèle chaque mois", "Un ajustement fin sur la nouvelle politique",
      "Un RAG : réindexer le document modifié", "Augmenter la température du modèle"], [2],
     "Avec un RAG, mettre à jour une connaissance revient à réindexer le document concerné, en quelques minutes. L'ajustement fin modifie les poids et demanderait un nouvel entraînement à chaque changement."),
    ("true_false", "Un RAG bien construit supprime totalement les hallucinations.", None,
     ["Vrai", "Faux"], [1],
     "Le RAG les réduit fortement, mais le modèle peut encore mal lire un passage, mélanger deux sources ou répondre alors que l'information est absente du contexte. Il faut évaluer la fidélité des réponses."),
    ("single", "Quel besoin relève plutôt de l'ajustement fin que du RAG ?", None,
     ["Répondre sur le règlement intérieur", "Imposer un style de rédaction et un format de compte rendu maison",
      "Citer la procédure exacte appliquée", "Répondre selon les droits d'accès de chaque utilisateur"], [1],
     "L'ajustement fin apporte un savoir-faire (style, format, vocabulaire) ; le RAG apporte des connaissances citables et filtrables par utilisateur. Un format maison relève donc de l'ajustement fin, ou simplement d'un bon prompt."),
    ("single", "Quelle étape fait partie de la phase d'indexation (et non de la phase de réponse) ?", None,
     ["Le découpage des documents en passages", "La construction du prompt",
      "La génération par le LLM", "La vérification des citations de la réponse"], [0],
     "Le découpage, comme l'ingestion, le nettoyage et le calcul des plongements des passages, est fait à l'avance. Le prompt, la génération et la vérification des citations ont lieu à chaque question."),
    ("single", "Une réponse est fausse. Quelle est la première chose à vérifier ?", None,
     ["La température du modèle", "Si le bon passage figurait dans le prompt",
      "La longueur de la réponse", "La langue de la question"], [1],
     "Si le passage contenant l'information n'a pas été retrouvé, aucun modèle ne peut répondre correctement : l'erreur vient alors de la recherche ou du découpage, pas de la génération."),
    ("multiple", "Lors du nettoyage, que faut-il retirer du texte d'une page d'intranet avant de l'indexer ?", None,
     ["Le menu de navigation", "Les titres de sections", "Le pied de page répété", "Les scripts"], [0, 2, 3],
     "Menus, pieds de page et scripts n'apportent aucune information et polluent les passages. Les titres, eux, résument les sections : on les garde pour le découpage par structure et pour le contexte des passages."),
    ("single", "Pourquoi normaliser le texte en forme Unicode NFC ?", None,
     ["Pour retirer les accents", "Pour qu'un même caractère accentué ait toujours le même encodage",
      "Pour mettre le texte en minuscules", "Pour réduire la taille des fichiers PDF"], [1],
     "« é » peut être codé en un caractère ou en « e » + accent combinant : ils s'affichent pareil mais ne sont pas égaux. NFC unifie l'encodage sans modifier le texte visible, ce qui est important pour un texte destiné à être cité."),
    ("true_false", "Les droits d'accès d'un document doivent être récupérés dès l'ingestion et conservés dans ses métadonnées.", None,
     ["Vrai", "Faux"], [0],
     "Ils proviennent du système d'origine (intranet, partage de fichiers). Un index qui ne les a pas conservés ne peut plus filtrer la recherche selon l'utilisateur, et risque de divulguer des passages confidentiels."),
]

QUIZ_M2 = [
    ("multiple", "Pourquoi découpe-t-on les documents en passages avant de les indexer ?", None,
     ["Pour que chaque vecteur représente un sujet précis", "Pour limiter la taille du prompt envoyé au LLM",
      "Pour pouvoir citer une partie précise du document", "Parce que les LLM ne lisent pas les documents longs"], [0, 1, 2],
     "Un passage court a un vecteur plus représentatif, coûte moins de tokens et se cite précisément. Les LLM peuvent lire des textes longs, mais les envoyer entiers serait coûteux et moins précis."),
    ("single", "À quoi sert le chevauchement entre passages ?", None,
     ["À réduire la taille de l'index", "À garder entière, dans au moins un passage, une information située près d'une coupure",
      "À supprimer les doublons", "À accélérer le calcul des plongements"], [1],
     "Chaque passage reprend la fin du précédent : une phrase coupée à la frontière se retrouve complète dans le passage suivant. Le prix est un index plus gros, pas plus petit."),
    ("single", "Un document de 600 mots est découpé en passages de 200 mots, avec un chevauchement de 50 mots (pas de 150). Combien de passages obtient-on avec la fonction de la leçon ?", None,
     ["3", "4", "5", "6"], [1],
     "Les passages commencent aux mots 0, 150, 300 et 450 ; le dernier (450 à 600) atteint la fin du texte, la boucle s'arrête : 4 passages."),
    ("single", "Pourquoi préfixer un passage par son chemin de titres (« Notes de frais > Transports > Taxi ») ?", None,
     ["Pour rendre le passage plus court", "Pour qu'un passage isolé garde son contexte, ce qui améliore la recherche",
      "Pour éviter de stocker les métadonnées", "Parce que BM25 ignore le texte sans titre"], [1],
     "Une phrase comme « Il nécessite l'accord préalable du responsable » ne dit pas de quoi elle parle. Le chemin de titres lui redonne son contexte, et la recherche peut la relier à une question sur les notes de frais."),
    ("multiple", "Dans quels cas la recherche lexicale (BM25) est-elle particulièrement efficace ?", None,
     ["Un code d'erreur comme ERR-504", "Le nom d'un logiciel interne",
      "Une question formulée avec des synonymes des mots du document", "Une référence de produit recopiée"], [0, 1, 3],
     "BM25 trouve les mots exacts, d'autant mieux qu'ils sont rares : codes, noms propres, références. Il échoue en revanche sur les synonymes, puisqu'il ne compare que les mots."),
    ("single", "Dans BM25, quel est le rôle du paramètre k1 ?", None,
     ["Il règle la saturation : les occurrences répétées d'un mot rapportent de moins en moins",
      "Il fixe le nombre de passages renvoyés", "Il règle la normalisation par la longueur", "Il fixe la taille du vocabulaire"], [0],
     "La contribution d'un mot plafonne à idf × (k1 + 1) : la deuxième occurrence rapporte moins que la première, la dixième presque rien. La normalisation par la longueur est réglée par b."),
    ("true_false", "Avec b = 0 dans BM25, la longueur des passages n'a plus d'influence sur le score.", None,
     ["Vrai", "Faux"], [0],
     "Avec b = 0, le terme 1 − b + b × |D| / moyenne vaut 1 quel que soit |D| : la longueur du passage disparaît de la formule."),
    ("single", "Quelle propriété définit un bon plongement pour la recherche ?", None,
     ["Il contient surtout des zéros", "Deux textes de sens proche ont des vecteurs proches",
      "Il a autant de dimensions que de mots dans le vocabulaire", "Il est identique pour tous les textes d'une même langue"], [1],
     "Un plongement est un vecteur dense construit pour que la proximité géométrique reflète la proximité de sens. C'est ce qui permet de trouver un passage sans mot commun avec la question."),
    ("single", "Que vaut la similarité cosinus entre deux vecteurs normalisés a et b ?", None,
     ["a + b", "Leur produit scalaire a · b", "La norme de a − b", "Toujours 1"], [1],
     "cos(a, b) = a · b / (‖a‖ ‖b‖). Avec ‖a‖ = ‖b‖ = 1, il reste a · b : c'est pourquoi on normalise souvent les plongements avant de les indexer."),
    ("multiple", "Vous changez de modèle de plongement. Que devez-vous faire ?", None,
     ["Recalculer les plongements de tous les passages", "Encoder les questions avec le nouveau modèle",
      "Garder les anciens plongements des passages pour gagner du temps", "Réévaluer la recherche sur le jeu de questions annotées"], [0, 1, 3],
     "Les deux modèles produisent des espaces incompatibles : passages et questions doivent être encodés par le même modèle, donc tout réindexer. Il faut ensuite mesurer que le changement améliore bien la recherche."),
]

MODULES = [
    {
        "position": 1,
        "title": "Comprendre le RAG",
        "description": "Pourquoi connecter un LLM à vos documents, la chaîne complète d'un RAG, l'ingestion et le nettoyage.",
        "status": "published",
        "lessons": [
            ("pourquoi-le-rag", "Pourquoi le RAG ?",
             "Limites d'un LLM seul, principe du RAG, comparaison avec l'ajustement fin.", M1_L1, 25),
            ("chaine-rag", "La chaîne RAG de bout en bout",
             "Indexation et réponse, toutes les étapes dans un premier programme complet.", M1_L2, 30),
            ("ingestion-nettoyage", "Ingestion et nettoyage des documents",
             "Extraire le texte, normaliser, retirer répétitions et doublons, garder les métadonnées.", M1_L3, 25),
        ],
        "quiz": ("Quiz — Comprendre le RAG", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Découper et représenter",
        "description": "Stratégies de découpage, recherche lexicale avec BM25 et plongements pour la recherche sémantique.",
        "status": "published",
        "lessons": [
            ("decoupage", "Découper les documents en passages",
             "Taille fixe, chevauchement, phrases regroupées et découpage par structure.", M2_L1, 30),
            ("recherche-lexicale-bm25", "Recherche lexicale : TF-IDF et BM25",
             "Implémenter BM25, comprendre la saturation et la normalisation de longueur.", M2_L2, 30),
            ("plongements", "Plongements et recherche sémantique",
             "Vecteurs denses, espace sémantique, LSA, règles d'usage des modèles de plongement.", M2_L3, 30),
        ],
        "quiz": ("Quiz — Découper et représenter", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Recherche vectorielle et bases vectorielles",
        "description": "Recherche exacte et approximative, index IVF et HNSW, bases vectorielles, métadonnées, droits d'accès et fraîcheur.",
        "status": "published",
        "lessons": [
            ("recherche-exacte-approximative", "Recherche exacte et approximative",
             "Force brute, index IVF et graphes de type HNSW, compromis rappel/vitesse.", _m35.M3_L1, 30),
            ("bases-vectorielles", "Bases vectorielles et filtres",
             "Rôle d'une base vectorielle, exemple pgvector, filtres sur les métadonnées.", _m35.M3_L2, 25),
            ("droits-fraicheur", "Droits d'accès et documents à jour",
             "Filtrer selon l'utilisateur, versions, documents obsolètes, réindexation incrémentale.", _m35.M3_L3, 25),
        ],
        "quiz": ("Quiz — Recherche vectorielle et bases vectorielles", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Combiner, reclasser et générer",
        "description": "Recherche hybride et fusion de rangs, reclassement, prompt ancré avec citations, refus et défense contre l'injection.",
        "status": "published",
        "lessons": [
            ("recherche-hybride-rrf", "Recherche hybride et fusion de rangs",
             "Combiner BM25 et plongements, normalisation des scores, RRF.", _m35.M4_L1, 25),
            ("reclassement", "Reclassement et diversité",
             "Deux étages de recherche, reclasseur, MMR et budget de contexte.", _m35.M4_L2, 25),
            ("prompt-ancre-citations", "Prompt ancré, citations et refus",
             "Construire le prompt, exiger des citations, refuser, se protéger de l'injection.", _m35.M4_L3, 30),
        ],
        "quiz": ("Quiz — Combiner, reclasser et générer", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Évaluer et mettre en production",
        "description": "Mesurer la recherche (rappel@k, MRR), évaluer fidélité et pertinence des réponses, maîtriser coûts et latence, mini-projet.",
        "status": "published",
        "lessons": [
            ("evaluer-recherche", "Évaluer la recherche",
             "Jeu de questions annoté, rappel@k, précision@k et MRR.", _m35.M5_L1, 30),
            ("evaluer-reponses", "Évaluer les réponses, coûts et latence",
             "Fidélité, pertinence, évaluation humaine et automatique, coûts et temps de réponse.", _m35.M5_L2, 30),
            ("mini-projet-rag", "Mini-projet : l'assistant documentaire de Ventoria",
             "Un RAG complet sur la documentation interne, avec droits d'accès et évaluation.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — Évaluer et mettre en production", _m35.QUIZ_M5),
    },
]
