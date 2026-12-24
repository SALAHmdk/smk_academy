"""Contenu de la formation « L'IA au travail » (SMK Academy).

Formation gratuite, sans prérequis technique. Fil rouge : Inès, assistante de gestion dans une PME,
utilise un assistant d'IA générative (ChatGPT, Claude, Gemini, Copilot…) pour son travail quotidien.
Blocs ```text pour les consignes et les réponses, ```solution-text pour les corrections.
`scripts/build_seed.py --content ia_au_travail --json` produit content/build/ia-au-travail.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("ia_au_travail_m3_m5", _Path(__file__).with_name("ia_au_travail_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "ia-au-travail",
    "title": "L'IA au travail",
    "subtitle": "ChatGPT, Claude et les outils IA au quotidien.",
    "description": (
        "Apprenez à utiliser l'IA générative pour rédiger, résumer, analyser et organiser votre travail, "
        "avec méthode et esprit critique. Vous suivez Inès, assistante de gestion dans une PME, qui gagne "
        "chaque jour du temps grâce à un assistant d'IA, sans jamais lui confier aveuglément ses décisions "
        "ni ses données sensibles. Chaque leçon propose des exercices corrigés et chaque module se termine "
        "par un quiz noté sur 20."
    ),
    "category": "Bureautique et IA au travail",
    "category_slug": "bureautique-ia",
    "topic": "IA",
    "cover_label": "IA",
    "level": "debutant",
    "duration_minutes": 300,
    "objectives": [
        "Comprendre ce qu'une IA générative sait faire et ses limites",
        "Rédiger des consignes claires qui donnent des résultats utilisables",
        "Rédiger, résumer et traduire plus vite des documents professionnels",
        "Analyser des données simples et préparer réunions et projets",
        "Vérifier les réponses et protéger les données de l'entreprise",
    ],
    "prerequisites": ["Savoir utiliser un navigateur web", "Aucune connaissance technique"],
    "status": "published",
    "is_premium": False,
    "position": 70,
}

# ---------------------------------------------------------------------------
# Module 1 — Comprendre l'IA générative
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Une IA qui produit du texte

Une **IA générative** est un programme capable de produire du contenu nouveau (texte, image, son, code) à partir d'une demande écrite en langage courant, appelée **consigne** ou *prompt*. Les assistants les plus connus (ChatGPT, Claude, Gemini, Microsoft Copilot, Mistral Le Chat…) reposent sur des **grands modèles de langage** : des modèles entraînés sur d'immenses quantités de textes pour prédire, mot après mot, la suite la plus probable d'un texte.

Retenez cette idée simple : l'assistant **ne cherche pas la vérité**, il produit la réponse **la plus plausible**. Le plus souvent, plausible et vrai coïncident. Parfois non.

## Ce qu'elle fait très bien

| Tâche | Exemple pour Inès |
|---|---|
| Rédiger un premier jet | Un email de relance à un client en retard de paiement |
| Reformuler | Rendre plus courtois un message trop sec |
| Résumer | Dix lignes à partir d'un compte rendu de quatre pages |
| Structurer | Transformer des notes en vrac en plan clair |
| Traduire et adapter | Un message en anglais pour un fournisseur |
| Proposer des idées | Dix idées de thèmes pour la newsletter interne |

Dans toutes ces tâches, l'IA fait gagner du temps sur la **mise en forme**, tandis que vous gardez la responsabilité du **fond**.

## Ce qu'elle fait mal

- **Les faits précis** : chiffres, dates, citations, références juridiques. Elle peut inventer avec aplomb une source qui n'existe pas : on parle d'**hallucination**.
- **L'actualité** : ses connaissances s'arrêtent à une date ; certains assistants peuvent chercher sur le web, mais ce n'est pas systématique.
- **Les calculs longs** : elle peut se tromper sur une addition de vingt lignes si elle ne passe pas par un outil de calcul.
- **Votre contexte** : elle ne connaît ni vos clients, ni vos procédures, ni vos priorités, sauf si vous les lui donnez.

> L'IA est un **stagiaire très rapide et très cultivé**, mais qui n'a jamais mis les pieds dans votre entreprise et qui n'ose jamais dire « je ne sais pas ». Vous relisez tout.

## À retenir

- Une IA générative produit la réponse la plus plausible, pas forcément la vraie.
- Elle excelle pour rédiger, reformuler, résumer, structurer et traduire.
- Elle se trompe sur les faits précis, l'actualité, les calculs longs et votre contexte.
- Vous gardez la responsabilité du fond : relisez tout.

## Exercices

### Exercice 1 — Classer les tâches

Pour chaque tâche, indiquez si l'IA est un bon outil (B), un outil à utiliser avec vérification stricte (V) ou un mauvais outil (M) :

1. Proposer trois formulations d'une annonce de poste.
2. Donner le montant exact du SMIC horaire en vigueur aujourd'hui.
3. Résumer un rapport que vous lui collez.
4. Décider seule de la personne à recruter.

```solution-text
1. B : reformuler et proposer des variantes est son point fort.
2. V : un chiffre réglementaire change régulièrement ; vérifiez sur un site officiel (service-public.fr).
3. B : elle travaille sur le texte fourni ; relisez quand même le résumé.
4. M : une décision qui engage une personne reste humaine, et la loi encadre les décisions automatisées.
```
"""

M1_L2 = r"""
## Plusieurs assistants, des usages proches

Les grands assistants se ressemblent : une zone de saisie, une conversation, la possibilité de joindre un fichier. Les différences portent surtout sur :

- **l'accès au web** (pour des informations récentes) ;
- **les fichiers acceptés** (PDF, tableurs, images) ;
- **l'intégration** à vos outils (Copilot dans Microsoft 365, Gemini dans Google Workspace) ;
- **les conditions d'utilisation des données**, très différentes entre une version gratuite grand public et une offre professionnelle.

Le bon outil est d'abord **celui que votre entreprise autorise**. Beaucoup d'organisations ont une charte qui précise quels assistants utiliser et pour quoi.

## La règle d'or : ce que vous collez peut sortir de l'entreprise

Avec une version grand public, vos conversations peuvent être conservées et, selon les réglages, servir à améliorer le modèle. Ne collez donc jamais :

- des **données personnelles** de clients ou de salariés (noms associés à des salaires, à la santé, adresses, numéros de sécurité sociale) ;
- des **secrets d'affaires** (prix négociés, projets confidentiels, code source non public) ;
- des **identifiants** (mots de passe, clés d'accès).

Les offres professionnelles prévoient en général que vos données ne servent pas à l'entraînement, mais la charte interne reste la référence.

## Anonymiser avant de demander

Inès doit répondre à une réclamation. Plutôt que de coller le dossier complet, elle remplace les éléments identifiants :

```text
Avant : Mme Sophie Martin, 12 rue des Lilas à Lyon, cliente n° 45 812, conteste
la facture F-2026-318 de 1 240 € pour retard de livraison.

Après : Une cliente conteste une facture d'environ 1 200 € pour retard de livraison
de trois semaines. Elle est cliente depuis cinq ans.
```

La réponse de l'IA sera tout aussi utile : le ton, la structure et les arguments ne dépendent pas du nom de la cliente. Inès complète ensuite les informations exactes elle-même.

## Réglages à connaître

- **Historique** : la plupart des assistants permettent de désactiver l'historique ou de supprimer une conversation.
- **Mémoire** : certains retiennent des informations d'une conversation à l'autre ; vérifiez ce qu'ils ont mémorisé.
- **Partage** : un lien de partage de conversation peut rendre son contenu accessible à quiconque possède le lien.

## À retenir

- Utilisez d'abord les outils autorisés par la charte de l'entreprise.
- Ne collez ni données personnelles, ni secrets d'affaires, ni identifiants dans un outil grand public.
- Anonymisez : la tâche fonctionne aussi bien sans les noms et les numéros.
- Vérifiez l'historique, la mémoire et les liens de partage de vos conversations.

## Exercices

### Exercice 2 — Anonymiser un message

Anonymisez ce message avant de le confier à une IA pour en améliorer le ton : « Karim Haddad (salaire 2 850 € brut) est en arrêt maladie depuis le 3 mars ; il faut prévenir le client Durand SA que la mission est décalée. »

```solution-text
Proposition : « Un membre de l'équipe est absent pour plusieurs semaines ; il faut prévenir
un client que la mission prévue est décalée. Rédige un message courtois et rassurant. »
Le salaire, l'état de santé et les noms sont inutiles pour la tâche et ne doivent pas sortir
de l'entreprise (la santé est une donnée sensible au sens du RGPD).
```
"""

M1_L3 = r"""
## Une conversation, pas une recherche Google

Avec un moteur de recherche, on tape trois mots-clés. Avec un assistant, on **écrit comme à un collègue** : une phrase complète, du contexte, une demande précise. Et si la première réponse ne convient pas, on **continue la conversation** au lieu de tout recommencer.

```text
Consigne trop courte :
email relance facture

Consigne utile :
Je suis assistante de gestion dans une PME de matériel de bureau. Rédige un email de
relance pour une facture impayée depuis 30 jours, à un client fidèle. Ton cordial mais
ferme, 8 lignes maximum, avec un objet.
```

La seconde consigne prend vingt secondes de plus à écrire, mais donne un texte presque prêt à l'envoi.

## Affiner en plusieurs tours

Inès obtient un premier email. Elle l'améliore sans tout réécrire :

```text
- Plus court, 5 lignes.
- Ajoute la possibilité d'un échéancier en deux fois.
- Supprime « nous nous permettons de », trop lourd.
- Propose deux variantes d'objet.
```

Chaque instruction modifie la réponse précédente. Trois ou quatre allers-retours suffisent en général. Si la conversation part dans une mauvaise direction, mieux vaut **ouvrir une nouvelle conversation** avec une consigne plus complète : l'assistant s'appuie sur tout l'historique, y compris les erreurs.

## Demander ce que l'on veut vraiment

Quelques demandes qui changent tout :

- « **Pose-moi des questions** avant de répondre si des informations te manquent. »
- « Donne **trois versions** différentes. »
- « Présente le résultat **sous forme de tableau**. »
- « **Explique ton raisonnement** en une phrase par étape. »
- « Si tu n'es pas sûr d'une information, **dis-le** explicitement. »

Cette dernière demande ne supprime pas les erreurs, mais elle augmente les signaux d'alerte.

## Relire avant d'utiliser

Avant d'envoyer un texte produit par l'IA, Inès vérifie trois points :

1. **Exactitude** : montants, dates, noms, engagements pris au nom de l'entreprise.
2. **Ton** : adapté à la relation avec le destinataire ?
3. **Naturel** : supprimer les formules trop génériques (« Je reste à votre entière disposition pour toute information complémentaire » à chaque email finit par sonner faux).

## À retenir

- Écrivez comme à un collègue : contexte, demande précise, format.
- Affinez en plusieurs tours plutôt que de tout recommencer.
- Repartez d'une nouvelle conversation si l'échange s'est égaré.
- Relisez l'exactitude, le ton et le naturel avant d'utiliser le texte.

## Exercices

### Exercice 3 — Réécrire une consigne

Réécrivez cette consigne pour obtenir un résultat utilisable : « fais un post linkedin sur notre entreprise ».

```solution-text
Exemple : « Je travaille dans une PME de 25 personnes qui vend du matériel de bureau
reconditionné à Lyon. Rédige un post LinkedIn pour annoncer que nous avons reconditionné
notre 10 000e ordinateur. Public : responsables achats de PME. Ton fier mais simple,
120 mots maximum, une question finale pour susciter des commentaires, pas d'emojis. »
On y trouve le contexte, l'objectif, le public, le ton, la longueur et les contraintes.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Rédiger des consignes efficaces
# ---------------------------------------------------------------------------
M2_L1 = r"""
## La méthode RCTF

Une bonne consigne répond à quatre questions. Retenez **RCTF** :

| Lettre | Question | Exemple |
|---|---|---|
| **R**ôle | Qui doit répondre ? | « Tu es responsable du service client. » |
| **C**ontexte | Quelle est la situation ? | « Un client attend sa commande depuis 15 jours. » |
| **T**âche | Que faut-il produire ? | « Rédige une réponse à son email. » |
| **F**ormat | Sous quelle forme ? | « 6 lignes, ton empathique, sans promesse de date. » |

Le **rôle** oriente le vocabulaire et le niveau d'expertise. Le **contexte** est l'élément le plus souvent oublié, et c'est lui qui fait la différence. La **tâche** commence par un verbe d'action : rédige, résume, compare, classe, propose. Le **format** évite de devoir tout remettre en forme : longueur, structure, ton, langue.

## Exemple complet

```text
Tu es assistante de direction expérimentée.
Contexte : notre PME organise son séminaire annuel le 12 juin pour 40 salariés.
Le budget est de 6 000 € et le lieu doit être à moins d'une heure de Lyon.
Tâche : propose un programme de journée et une liste des tâches d'organisation.
Format : un tableau horaire pour le programme, puis une liste à cocher classée
par échéance (J-60, J-30, J-7, jour J).
```

Une telle consigne produit un document directement exploitable. Sans le budget ni la distance, l'IA aurait proposé un château à trois heures de route.

## Donner le contexte sans tout raconter

Le bon contexte contient **ce qui change la réponse** :

- le **public** (client, direction, collègues, grand public) ;
- l'**objectif** (informer, convaincre, rassurer, obtenir une réponse) ;
- les **contraintes** (budget, délai, longueur, mots à éviter) ;
- l'**historique** utile (premier contact, troisième relance, client mécontent).

Inutile en revanche de raconter l'histoire de l'entreprise si la tâche est de corriger l'orthographe d'un paragraphe.

## À retenir

- RCTF : rôle, contexte, tâche, format.
- Le contexte est l'élément le plus souvent oublié et le plus décisif.
- La tâche commence par un verbe d'action.
- Le format fixe la longueur, la structure, le ton et la langue.

## Exercices

### Exercice 1 — Compléter une consigne

Identifiez le rôle, le contexte, la tâche et le format manquants dans : « Résume ce document. » Proposez une version complète pour un compte rendu de réunion destiné à la direction.

```solution-text
Manquent : le rôle, le contexte (quel document, pour qui), et le format (longueur, structure).
Version complète : « Tu es assistante de direction. Voici le compte rendu de la réunion
commerciale de lundi. Résume-le pour la directrice, qui n'y était pas : 5 puces maximum
sur les décisions prises, puis un tableau des actions (qui, quoi, pour quand). »
```
"""

M2_L2 = r"""
## Montrer un exemple

Pour obtenir un style précis, **un exemple vaut mieux qu'une longue description**. C'est la technique de l'exemple (en anglais *few-shot*) :

```text
Voici le style de nos messages de confirmation :
« Bonjour Paul, votre rendez-vous est confirmé le mardi 4 à 10 h. À très vite ! L'équipe SMK »

Rédige sur le même modèle la confirmation pour Léa, jeudi 6 à 14 h 30.
```

L'assistant reprend la longueur, le ton, la ponctuation et la signature. Avec deux ou trois exemples variés, il comprend même les règles implicites.

## Poser des contraintes claires

Les contraintes chiffrées sont mieux respectées que les adjectifs :

| Flou | Précis |
|---|---|
| « court » | « 80 mots maximum » |
| « simple » | « niveau collège, phrases de 15 mots maximum » |
| « professionnel » | « vouvoiement, sans emoji, sans familiarité » |
| « structuré » | « trois parties avec un titre chacune » |

Formulez de préférence ce qu'il **faut faire** plutôt que ce qu'il ne faut pas faire : « écris en phrases complètes » fonctionne mieux que « n'utilise pas de liste ».

## Découper les tâches complexes

Une demande trop chargée donne une réponse moyenne sur chaque point. Inès doit préparer une note sur le passage au télétravail partiel. Elle procède **par étapes** :

```text
1. Liste les questions qu'une PME doit se poser avant d'ouvrir le télétravail.
2. Pour chaque question, propose deux options avec leurs avantages et inconvénients.
3. À partir de nos choix (2 jours par semaine, matériel fourni), rédige la note
   aux salariés, une page.
```

Entre chaque étape, elle relit et corrige. Le résultat final est plus juste qu'une seule demande « écris la note sur le télétravail ».

## Itérer avec méthode

Quand la réponse ne convient pas, demandez-vous **quoi** ne va pas :

- trop long ou trop court : précisez la longueur ;
- mauvais ton : décrivez le destinataire ;
- hors sujet : ajoutez du contexte ;
- trop générique : donnez un exemple ou des détails concrets.

## À retenir

- Un exemple fait reproduire un style mieux qu'une description.
- Les contraintes chiffrées sont mieux respectées que les adjectifs.
- Découpez une tâche complexe en étapes, avec relecture entre chacune.
- Identifiez ce qui ne va pas (longueur, ton, contexte, généralité) avant de corriger.

## Exercices

### Exercice 2 — Consigne avec exemple

Inès veut des descriptions produits homogènes pour le site. Écrivez une consigne qui utilise un exemple et deux contraintes chiffrées.

```solution-text
« Voici une description de notre site : "Écran 24 pouces reconditionné, garanti 2 ans.
Image nette, réglable en hauteur, idéal pour le télétravail. 89 €."
Rédige sur le même modèle les descriptions de : clavier sans fil (25 €), fauteuil
ergonomique (149 €). Chaque description : 25 mots maximum, une phrase sur l'usage. »
```
"""

M2_L3 = r"""
## Se constituer une bibliothèque de consignes

Les mêmes tâches reviennent chaque semaine : relances, comptes rendus, annonces, réponses types. Plutôt que de réécrire la consigne à chaque fois, Inès garde ses meilleures consignes dans un document, avec des **zones à remplir** entre crochets :

```text
RELANCE FACTURE
Tu es assistante de gestion. Rédige un email de relance pour la facture [numéro]
de [montant] €, impayée depuis [nombre] jours. C'est la [première/deuxième] relance.
Relation : [client fidèle / nouveau client]. Ton cordial et ferme, 6 lignes, avec objet.
```

Certains assistants proposent d'enregistrer des instructions permanentes ou de créer des assistants personnalisés : l'idée est la même.

## Cinq modèles utiles

```text
RÉSUMÉ : Résume le texte ci-dessous pour [public] en [nombre] puces, en commençant
par la décision ou l'information la plus importante.

REFORMULATION : Réécris ce message pour qu'il soit [plus courtois / plus direct /
plus court], sans changer les informations. Propose deux versions.

PLAN : Propose le plan d'un [document] sur [sujet] pour [public], en [nombre] parties
avec deux sous-parties chacune.

CRITIQUE : Relis ce texte comme un [destinataire] exigeant. Liste les 5 points
faibles les plus importants et propose une correction pour chacun.

QUESTIONS : Avant de répondre, pose-moi les 5 questions qui t'aideraient le plus
à faire un bon travail sur [tâche].
```

Le modèle **CRITIQUE** est souvent sous-estimé : demander à l'IA de relire votre propre texte avec un regard extérieur fait émerger des oublis.

## Mesurer le temps gagné

Pour savoir si l'IA est vraiment utile, Inès note pendant une semaine le temps passé sur trois tâches, avec et sans IA, en incluant la **relecture**. Exemple de résultat :

| Tâche | Sans IA | Avec IA (relecture comprise) |
|---|---|---|
| Compte rendu de réunion | 40 min | 15 min |
| Relance client | 10 min | 4 min |
| Note juridique sur un contrat | 30 min | 35 min |

La note juridique prend plus de temps avec l'IA, car il faut tout vérifier. C'est normal : l'IA n'est pas rentable sur toutes les tâches.

## À retenir

- Conservez vos meilleures consignes dans une bibliothèque, avec des zones entre crochets.
- Les modèles RÉSUMÉ, REFORMULATION, PLAN, CRITIQUE et QUESTIONS couvrent la plupart des besoins.
- Mesurez le temps gagné relecture comprise.
- L'IA n'est pas rentable sur toutes les tâches, et c'est normal.

## Exercices

### Exercice 3 — Créer un modèle

Transformez cette demande ponctuelle en modèle réutilisable : « Rédige l'annonce de la réunion d'équipe de lundi 9 h sur le planning des congés d'été. »

```solution-text
« ANNONCE RÉUNION : Rédige un message d'invitation à une réunion [type de réunion] le
[jour] à [heure], en [lieu ou lien visio], sur [sujet]. Indique ce que chacun doit
préparer : [préparation]. Ton convivial, 5 lignes maximum, objet inclus. »
Les crochets remplacent tout ce qui change d'une fois sur l'autre.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices corrects], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Comment fonctionne un grand modèle de langage ?", None,
     ["Il consulte une base de données de faits vérifiés", "Il prédit la suite la plus probable d'un texte",
      "Il recopie la page web la plus pertinente", "Il raisonne comme un expert humain"], [1],
     "Un grand modèle de langage produit, mot après mot, la suite la plus plausible ; plausible ne veut pas toujours dire vrai."),
    ("single", "Qu'appelle-t-on une hallucination ?", None,
     ["Une réponse trop longue", "Une information inventée présentée comme vraie",
      "Un refus de répondre", "Une réponse dans une autre langue"], [1],
     "Une hallucination est un contenu faux (source, chiffre, citation) présenté avec assurance : d'où la nécessité de vérifier."),
    ("multiple", "Quelles tâches l'IA générative réalise-t-elle généralement bien ?", None,
     ["Reformuler un message", "Résumer un texte fourni", "Garantir un chiffre réglementaire à jour",
      "Proposer un premier jet d'email"], [0, 1, 3],
     "Reformuler, résumer et rédiger un premier jet sont ses points forts ; un chiffre réglementaire doit être vérifié à la source."),
    ("true_false", "Un assistant d'IA connaît automatiquement les procédures internes de votre entreprise.", None,
     ["Vrai", "Faux"], [1],
     "Faux : il ne connaît votre contexte que si vous le lui donnez dans la consigne ou dans les documents fournis."),
    ("multiple", "Quelles informations ne faut-il jamais coller dans une IA grand public ?", None,
     ["Un mot de passe", "Le salaire nominatif d'un salarié", "Un texte public à reformuler",
      "Des prix négociés confidentiels"], [0, 1, 3],
     "Identifiants, données personnelles et secrets d'affaires ne doivent pas sortir de l'entreprise ; un texte public ne pose pas de problème."),
    ("single", "Quel outil faut-il privilégier en entreprise ?", None,
     ["Le plus récent", "Celui que l'entreprise autorise dans sa charte", "Le plus populaire sur les réseaux",
      "Le moins cher"], [1],
     "La charte interne fixe les outils autorisés et les usages permis, notamment pour la protection des données."),
    ("single", "Que signifie anonymiser une demande ?", None,
     ["La traduire en anglais", "Retirer les éléments permettant d'identifier des personnes ou des clients",
      "Supprimer la conversation", "Utiliser un pseudonyme pour se connecter"], [1],
     "Anonymiser, c'est remplacer noms, adresses ou numéros par des descriptions générales qui suffisent à la tâche."),
    ("single", "La première réponse ne convient pas. Que faire en priorité ?", None,
     ["Abandonner l'outil", "Préciser la demande dans la même conversation",
      "Poser exactement la même question", "Changer d'assistant immédiatement"], [1],
     "On affine en plusieurs tours : plus court, autre ton, information ajoutée ; l'assistant modifie sa réponse précédente."),
    ("multiple", "Quels éléments rendent une consigne plus utile ?", None,
     ["Le contexte de la demande", "Le public visé", "La longueur souhaitée", "Des mots-clés sans phrase"], [0, 1, 2],
     "Contexte, public et format guident la réponse ; trois mots-clés comme dans un moteur de recherche donnent un résultat générique."),
    ("true_false", "Demander à l'IA de signaler ses incertitudes supprime toutes les erreurs.", None,
     ["Vrai", "Faux"], [1],
     "Faux : cela augmente les signaux d'alerte, mais l'IA peut se tromper sans le savoir ; la relecture reste indispensable."),
]

QUIZ_M2 = [
    ("single", "Que signifie le C de la méthode RCTF ?", None,
     ["Conclusion", "Contexte", "Contrainte", "Calcul"], [1],
     "RCTF : Rôle, Contexte, Tâche, Format ; le contexte est l'élément le plus souvent oublié et le plus décisif."),
    ("single", "Par quoi commence idéalement la tâche dans une consigne ?", None,
     ["Un verbe d'action", "Une question rhétorique", "Une formule de politesse", "Un mot-clé"], [0],
     "Un verbe d'action (rédige, résume, compare, classe) indique clairement ce que l'IA doit produire."),
    ("single", "Quelle contrainte sera le mieux respectée ?", None,
     ["« Fais court »", "« 80 mots maximum »", "« Pas trop long »", "« Comme d'habitude »"], [1],
     "Une contrainte chiffrée est précise et vérifiable ; un adjectif comme « court » laisse l'IA interpréter."),
    ("single", "À quoi sert la technique de l'exemple (few-shot) ?", None,
     ["À accélérer la réponse", "À faire reproduire un style ou une structure précise",
      "À vérifier les faits", "À traduire automatiquement"], [1],
     "Montrer un ou plusieurs exemples permet à l'IA d'en reprendre la longueur, le ton et la structure."),
    ("multiple", "Que doit contenir un bon contexte ?", None,
     ["Le public visé", "L'objectif du document", "Les contraintes (budget, délai)", "L'histoire complète de l'entreprise"], [0, 1, 2],
     "Le contexte utile est ce qui change la réponse : public, objectif, contraintes et historique pertinent."),
    ("true_false", "Pour une tâche complexe, il vaut mieux tout demander dans une seule consigne très longue.", None,
     ["Vrai", "Faux"], [1],
     "Faux : découper en étapes, avec relecture entre chacune, donne un résultat plus juste qu'une demande unique surchargée."),
    ("single", "La réponse est trop générique. Quelle correction est la plus efficace ?", None,
     ["Répéter la consigne", "Ajouter des détails concrets ou un exemple", "Demander une réponse plus longue",
      "Écrire en majuscules"], [1],
     "Une réponse générique traduit un manque d'information ; des détails concrets ou un exemple la rendent spécifique."),
    ("single", "À quoi servent les crochets dans une consigne modèle ?", None,
     ["À mettre en valeur un mot", "À signaler les zones à compléter à chaque utilisation",
      "À indiquer du code", "À masquer des données"], [1],
     "Les crochets marquent ce qui change d'une fois sur l'autre (montant, date, destinataire) dans une consigne réutilisable."),
    ("single", "Quel est l'intérêt du modèle « CRITIQUE » ?", None,
     ["Faire rédiger un texte de zéro", "Obtenir un regard extérieur qui repère les points faibles d'un texte",
      "Traduire un texte", "Compter les mots"], [1],
     "Demander à l'IA de relire comme un destinataire exigeant fait émerger les oublis et les maladresses."),
    ("multiple", "Comment mesurer honnêtement le temps gagné grâce à l'IA ?", None,
     ["Inclure le temps de relecture", "Comparer avec et sans IA sur les mêmes tâches",
      "Ne compter que le temps de génération", "Noter les tâches où l'IA fait perdre du temps"], [0, 1, 3],
     "Une mesure honnête inclut la relecture et la vérification, et accepte que l'IA ne soit pas rentable sur toutes les tâches."),
]

MODULES = [
    {
        "position": 1,
        "title": "Comprendre l'IA générative",
        "description": "Ce qu'elle sait faire, ses limites, la protection des données et les premiers échanges.",
        "status": "published",
        "lessons": [
            ("forces-et-limites", "Forces et limites de l'IA générative",
             "Prédiction de texte, tâches adaptées, hallucinations.", M1_L1, 20),
            ("outils-et-donnees", "Choisir son outil et protéger ses données",
             "Charte interne, données sensibles, anonymisation.", M1_L2, 20),
            ("premiers-echanges", "Des premiers échanges efficaces",
             "Écrire comme à un collègue, affiner, relire.", M1_L3, 20),
        ],
        "quiz": ("Quiz — Comprendre l'IA générative", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Rédiger des consignes efficaces",
        "description": "La méthode RCTF, les exemples, les contraintes et une bibliothèque de consignes.",
        "status": "published",
        "lessons": [
            ("methode-rctf", "La méthode RCTF",
             "Rôle, contexte, tâche, format.", M2_L1, 20),
            ("exemples-contraintes", "Exemples, contraintes et étapes",
             "Montrer un modèle, chiffrer les contraintes, découper.", M2_L2, 20),
            ("bibliotheque-consignes", "Votre bibliothèque de consignes",
             "Modèles réutilisables et mesure du temps gagné.", M2_L3, 20),
        ],
        "quiz": ("Quiz — Rédiger des consignes efficaces", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Écrire et communiquer avec l'IA",
        "description": "Emails, résumés, traductions et adaptation du ton.",
        "status": "published",
        "lessons": [
            ("emails-courriers", "Emails et courriers professionnels",
             "Premier jet, relances, réponses délicates.", _m35.M3_L1, 20),
            ("resumer-synthetiser", "Résumer et synthétiser",
             "Comptes rendus, documents longs, points clés.", _m35.M3_L2, 20),
            ("traduire-adapter", "Traduire et adapter le ton",
             "Langues étrangères, niveaux de langue, publics.", _m35.M3_L3, 20),
        ],
        "quiz": ("Quiz — Écrire et communiquer avec l'IA", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Analyser et organiser",
        "description": "Tableaux, idées, plans, réunions et projets.",
        "status": "published",
        "lessons": [
            ("tableaux-donnees", "Travailler sur des tableaux et des données",
             "Classer, calculer avec prudence, formules de tableur.", _m35.M4_L1, 20),
            ("idees-plans", "Trouver des idées et construire un plan",
             "Brainstorming, structure, arbitrages.", _m35.M4_L2, 20),
            ("reunions-projets", "Préparer réunions et projets",
             "Ordre du jour, comptes rendus, rétroplanning.", _m35.M4_L3, 20),
        ],
        "quiz": ("Quiz — Analyser et organiser", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Une IA fiable et responsable",
        "description": "Vérifier, respecter le droit et mini-projet.",
        "status": "published",
        "lessons": [
            ("verifier-reponses", "Vérifier les réponses",
             "Sources, chiffres, recoupements.", _m35.M5_L1, 20),
            ("cadre-legal", "Éthique, RGPD et droit d'auteur",
             "Règles essentielles et règlement européen sur l'IA.", _m35.M5_L2, 20),
            ("mini-projet", "Mini-projet : une semaine avec l'IA",
             "Organiser son travail de la semaine avec un assistant.", _m35.M5_L3, 30),
        ],
        "quiz": ("Quiz — Une IA fiable et responsable", _m35.QUIZ_M5),
    },
]
