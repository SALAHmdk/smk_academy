"""Contenu de la formation « Marketing digital : les fondamentaux » (SMK Academy).

Fil rouge : Yanis lance la communication en ligne de « Grain d'Or », une boulangerie artisanale
lyonnaise qui ouvre un service de commande en ligne et de livraison de plateaux pour les entreprises.
Blocs ```text pour les exemples, ```solution-text pour les corrections.
`scripts/build_seed.py --content marketing_digital --json` produit content/build/marketing-digital.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("marketing_digital_m3_m5", _Path(__file__).with_name("marketing_digital_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "marketing-digital",
    "title": "Marketing digital : les fondamentaux",
    "subtitle": "Attirer, convertir, fidéliser.",
    "description": (
        "Découvrez les bases du marketing en ligne : connaître sa cible, se positionner, choisir ses "
        "canaux, créer des contenus, lancer une publicité et mesurer les résultats. Vous suivez Yanis, "
        "qui développe la clientèle en ligne d'une boulangerie artisanale proposant des plateaux pour "
        "les entreprises. Chaque leçon propose des exercices corrigés et chaque module se termine par "
        "un quiz noté sur 20."
    ),
    "category": "Marketing digital",
    "category_slug": "marketing-digital",
    "topic": "Marketing",
    "cover_label": "Mktg",
    "level": "debutant",
    "duration_minutes": 480,
    "objectives": [
        "Définir une cible, des personas et un positionnement",
        "Construire un parcours client et un tunnel de conversion",
        "Choisir ses canaux : site, SEO, réseaux sociaux, emailing, publicité",
        "Lancer et piloter une petite campagne publicitaire",
        "Mesurer les résultats avec les bons indicateurs",
    ],
    "prerequisites": ["Aucun prérequis", "Savoir utiliser un navigateur et un réseau social"],
    "status": "published",
    "is_premium": True,
    "position": 74,
}

# ---------------------------------------------------------------------------
# Module 1 — Les bases du marketing digital
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Le marketing, c'est d'abord comprendre

Le marketing ne consiste pas à « faire de la pub ». C'est l'ensemble des actions qui permettent de **comprendre un besoin**, d'y répondre par une offre adaptée et de la faire connaître aux bonnes personnes. Le **marketing digital** applique cette démarche aux canaux numériques : site web, moteurs de recherche, réseaux sociaux, emails, publicité en ligne, applications.

Yanis rejoint Grain d'Or, une boulangerie de quartier à Lyon qui veut vendre des **plateaux petit-déjeuner et déjeuner aux entreprises**. Le produit est excellent ; personne ne le connaît. Sa mission : trouver des clients en ligne, avec un budget modeste.

## Pourquoi le digital change la donne

| Marketing traditionnel | Marketing digital |
|---|---|
| Message diffusé à tous (affiche, radio) | Message ciblé (âge, métier, zone, centres d'intérêt) |
| Résultats difficiles à mesurer | Chaque clic, visite et achat est mesurable |
| Budget d'entrée élevé | Possible avec quelques dizaines d'euros |
| Campagne figée une fois lancée | Ajustable chaque jour |

Le digital permet aussi le **dialogue** : un client peut commenter, noter, poser une question. C'est une opportunité et une responsabilité.

## Les trois grandes familles de canaux

On distingue classiquement :

- les **médias possédés** (*owned media*) : ce qui vous appartient, comme votre site, votre blog, votre liste d'emails ;
- les **médias payés** (*paid media*) : la publicité (Google Ads, Meta Ads, LinkedIn Ads) ;
- les **médias gagnés** (*earned media*) : ce que les autres disent de vous, comme les avis clients, partages, articles de presse.

Une stratégie solide combine les trois. Les médias payés apportent vite de la visibilité, les médias possédés construisent la relation dans la durée, les médias gagnés apportent la confiance.

## La démarche en cinq étapes

1. **Analyser** : marché, concurrents, clients.
2. **Cibler et se positionner** : à qui parle-t-on, avec quelle promesse ?
3. **Choisir les canaux** et les messages.
4. **Agir** : créer, publier, diffuser.
5. **Mesurer et ajuster**.

Cette formation suit exactement ces étapes avec Yanis.

## À retenir

- Le marketing part du besoin du client, pas du produit.
- Le digital permet de cibler, mesurer et ajuster en continu, même avec un petit budget.
- On combine médias possédés, payés et gagnés.
- La démarche : analyser, cibler, choisir les canaux, agir, mesurer.

## Exercices

### Exercice 1 — Classer les médias

Classez pour Grain d'Or chaque élément en média possédé, payé ou gagné : (a) le site grain-dor.fr ; (b) une publicité Instagram ; (c) un avis cinq étoiles sur Google ; (d) la newsletter mensuelle ; (e) un article dans un journal local.

```solution-text
(a) possédé ; (b) payé ; (c) gagné ; (d) possédé (la liste d'emails appartient à la boulangerie) ;
(e) gagné (sauf s'il s'agit d'un publireportage payé, qui serait alors un média payé).
```
"""

M1_L2 = r"""
## Connaître sa cible

On ne peut pas parler à tout le monde. La **cible** est le groupe de personnes que l'on veut toucher en priorité. Pour Grain d'Or, deux cibles se dessinent :

- **les assistantes et assistants de direction** et les **office managers** qui commandent pour les réunions ;
- **les responsables RH** qui organisent des événements internes (séminaires, pots d'arrivée).

Ce sont des clients **professionnels** : on parle de marketing **B2B** (*business to business*), par opposition au **B2C** (vente aux particuliers). En B2B, la décision est souvent rationnelle et partagée : prix, fiabilité de la livraison, facture conforme.

## Le persona

Un **persona** est un portrait fictif mais réaliste d'un client type, construit à partir d'informations réelles (entretiens, avis, données de ventes).

```text
Persona : Claire, 34 ans, office manager dans une agence de 40 salariés à Lyon.
Missions : organiser réunions et événements, gérer les fournisseurs.
Besoins : commander vite, être livrée à l'heure, une facture claire.
Freins : peur d'un retard le jour d'un rendez-vous client, budget validé par sa direction.
Où la trouver : LinkedIn, Google (« plateau petit déjeuner entreprise Lyon »), bouche-à-oreille.
Phrase type : « Je n'ai pas le temps de comparer dix traiteurs, je veux quelqu'un de fiable. »
```

Le persona sert à **prendre des décisions** : quel message, quel canal, quel ton. Deux ou trois personas suffisent ; au-delà, on se disperse.

## Le parcours client

Avant d'acheter, Claire passe par plusieurs étapes. Un modèle simple :

| Étape | Ce que vit Claire | Ce que fait Grain d'Or |
|---|---|---|
| Découverte | Elle cherche une solution pour la réunion de jeudi | Être visible sur Google et LinkedIn |
| Considération | Elle compare deux ou trois offres | Afficher prix, avis, zone de livraison |
| Décision | Elle commande | Commande en ligne simple, paiement sur facture |
| Fidélisation | Elle recommande si tout s'est bien passé | Email de remerciement, offre pour la prochaine commande |

Chaque étape a ses propres actions. Une erreur fréquente : investir uniquement dans la découverte alors que le site ne convertit pas.

## Où trouver l'information sur ses clients ?

- **Interroger** cinq à dix clients actuels (15 minutes chacun suffisent).
- Lire les **avis** reçus et ceux des concurrents : ce qui est apprécié, ce qui énerve.
- Observer les **recherches** sur Google (suggestions de la barre de recherche).
- Analyser les **ventes** : quels produits, quels jours, quels montants.

## À retenir

- La cible est le groupe prioritaire ; en B2B la décision est rationnelle et souvent partagée.
- Un persona est un portrait réaliste qui guide les décisions marketing.
- Le parcours client va de la découverte à la fidélisation ; chaque étape demande des actions.
- Les informations viennent d'entretiens, d'avis, de recherches et des ventes.

## Exercices

### Exercice 1 — Un second persona

Rédigez le persona d'un responsable RH qui organise le séminaire annuel de son entreprise, en reprenant les rubriques de l'exemple de Claire.

```solution-text
Exemple : Marc, 45 ans, responsable RH dans une PME industrielle de 120 salariés près de Lyon.
Missions : séminaire annuel, accueil des nouveaux, événements internes.
Besoins : un prestataire capable de servir 120 personnes, des options végétariennes et sans gluten,
un devis clair à faire valider.
Freins : capacité du fournisseur pour un gros volume, délai de validation interne.
Où le trouver : LinkedIn, salons RH, recommandations entre collègues.
Phrase type : « Il me faut un devis complet en 48 heures, sinon je reste avec mon traiteur habituel. »
```
"""

M1_L3 = r"""
## Analyser la concurrence

Avant de parler, Yanis regarde ce que font les concurrents : traiteurs d'entreprise, boulangeries qui livrent, plateformes de commande. Il note pour chacun :

| Critère | Concurrent A (traiteur) | Concurrent B (plateforme) | Grain d'Or |
|---|---|---|---|
| Prix d'un plateau petit-déjeuner pour 10 | 95 € | 70 € | 85 € |
| Délai de commande | 48 h | 24 h | 24 h |
| Fait maison, local | Oui | Non | Oui, boulanger artisan |
| Avis Google | 4,2 (80 avis) | 3,9 (1 200 avis) | 4,8 (35 avis) |
| Présence LinkedIn | Faible | Forte | Aucune |

Ce tableau fait apparaître un **espace libre** : la qualité artisanale avec un délai court, mais une notoriété faible.

## Le positionnement

Le **positionnement** est la place que l'on veut occuper dans l'esprit du client par rapport aux concurrents. Il se résume en une phrase :

```text
Pour les entreprises lyonnaises qui veulent faire plaisir à leurs équipes et à leurs clients,
Grain d'Or est le boulanger artisan qui livre des plateaux faits maison en 24 heures,
contrairement aux plateformes industrielles.
```

La structure : **pour** (cible), **qui** (besoin), **nous sommes** (catégorie), **qui** (bénéfice principal), **contrairement à** (alternative).

## La proposition de valeur

La **proposition de valeur** traduit le positionnement en promesse concrète, visible en haut du site et dans les publicités :

- un **titre** qui dit le bénéfice : « Des plateaux artisanaux livrés demain matin dans votre entreprise » ;
- trois **preuves** : « Fait maison chaque nuit », « Livraison à heure fixe dans tout Lyon », « Facture adaptée aux entreprises » ;
- un **appel à l'action** : « Composer mon plateau ».

Une bonne proposition de valeur se comprend en **cinq secondes**.

## L'analyse SWOT

Pour prendre du recul, Yanis complète une matrice **SWOT** (forces, faiblesses, opportunités, menaces) :

| Forces | Faiblesses |
|---|---|
| Qualité artisanale, avis excellents | Notoriété faible, pas de site de commande |
| **Opportunités** | **Menaces** |
| Retour des réunions en présentiel | Plateformes avec gros budgets publicitaires |

Les forces et faiblesses sont **internes** ; les opportunités et menaces sont **externes**.

## À retenir

- Un tableau comparatif des concurrents révèle un espace où se distinguer.
- Le positionnement se formule en une phrase : pour, qui, nous sommes, qui, contrairement à.
- La proposition de valeur se lit en cinq secondes : bénéfice, preuves, appel à l'action.
- La SWOT distingue facteurs internes (forces, faiblesses) et externes (opportunités, menaces).

## Exercices

### Exercice 1 — Rédiger une proposition de valeur

À partir du positionnement de Grain d'Or, rédigez un titre, trois preuves et un appel à l'action pour une publicité destinée aux responsables RH qui organisent des séminaires.

```solution-text
Titre : « Un séminaire réussi commence par un vrai petit-déjeuner »
Preuves : « Viennoiseries cuites la nuit même » ; « Jusqu'à 200 personnes, options sans gluten
et végétariennes » ; « Devis sous 24 heures ».
Appel à l'action : « Demander mon devis ».
Le message s'adresse au besoin du RH (volume, options, devis rapide) tout en gardant la promesse artisanale.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Site web et référencement
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le site, centre de la stratégie

Tous les canaux (réseaux sociaux, publicité, emails) renvoient vers un même endroit : le **site web**. C'est le seul espace que l'entreprise maîtrise totalement, contrairement à un compte sur un réseau social dont les règles peuvent changer du jour au lendemain.

Le site de Grain d'Or a un objectif principal : **transformer les visiteurs professionnels en commandes**. On parle de **conversion**. Une conversion peut être un achat, mais aussi une demande de devis, une inscription à la newsletter ou un appel.

## La page d'atterrissage

Une **page d'atterrissage** (*landing page*) est une page conçue pour une seule action. Celle de Grain d'Or pour les entreprises contient, dans l'ordre :

1. la **proposition de valeur** et un bouton « Composer mon plateau » visible sans faire défiler ;
2. des **photos réelles** des plateaux, avec les prix ;
3. les **preuves** : avis clients, logos d'entreprises clientes (avec leur accord), chiffres (« 1 200 plateaux livrés ») ;
4. les **réponses aux freins** : zone de livraison, délai, paiement sur facture, allergènes ;
5. un **second bouton** d'action en bas de page.

Tout élément qui ne sert pas l'action est retiré : pas de menu complet, pas de lien vers l'histoire de la boulangerie au milieu de la page.

## L'expérience mobile

Plus de la moitié des visites se font sur téléphone, y compris en B2B quand Claire consulte entre deux réunions. Vérifiez sur votre propre téléphone :

- le texte est-il lisible sans zoomer ?
- les boutons sont-ils assez grands pour le pouce ?
- la page s'affiche-t-elle en moins de trois secondes ?
- le formulaire demande-t-il seulement l'essentiel ?

Chaque champ de formulaire en trop fait perdre des visiteurs. Grain d'Or a réduit son formulaire de devis de 11 à 5 champs : nom, entreprise, email, date, nombre de personnes.

## Les obligations légales essentielles

Un site professionnel en France doit afficher des **mentions légales** (identité de l'entreprise, hébergeur), une **politique de confidentialité** (RGPD) et recueillir le **consentement** avant de déposer des cookies publicitaires ou de mesure non exemptés. Un site marchand affiche aussi ses **conditions générales de vente**. La CNIL publie des fiches pratiques sur les cookies.

## À retenir

- Le site est le centre vers lequel tous les canaux renvoient ; c'est un média possédé.
- Une conversion est l'action visée : achat, devis, inscription, appel.
- Une page d'atterrissage sert une seule action : promesse, preuves, réponses aux freins, boutons.
- Le site doit être rapide et lisible sur mobile et respecter les obligations légales.

## Exercices

### Exercice 1 — Corriger une page

La page d'accueil actuelle de Grain d'Or commence par « Bienvenue chez Grain d'Or, boulangerie fondée en 1987 par la famille Morel » suivie de l'histoire de la famille, puis du menu des pains. Le bouton de commande entreprise est en bas de page. Proposez trois corrections.

```solution-text
1. Remplacer l'accroche par la proposition de valeur orientée client entreprise, avec le bouton
   « Composer mon plateau » visible immédiatement.
2. Déplacer l'histoire de la famille vers une page « À propos » (elle reste utile comme preuve
   d'authenticité, mais ne doit pas retarder l'action).
3. Ajouter des preuves (avis, nombre de plateaux livrés) et les réponses aux freins (zone, délai,
   facture) avant le second bouton d'action.
```
"""

M2_L2 = r"""
## Le référencement naturel (SEO)

Le **SEO** (*search engine optimization*) regroupe les techniques pour apparaître dans les résultats **non payants** de Google et des autres moteurs. Le **SEA** (*search engine advertising*) désigne au contraire les annonces payantes affichées au-dessus de ces résultats.

Le SEO demande du temps (souvent plusieurs mois) mais apporte un trafic durable et gratuit. Pour Grain d'Or, apparaître sur « plateau petit déjeuner entreprise Lyon » vaut de l'or : la personne qui tape cette recherche a exactement le besoin.

## Les mots-clés

Un **mot-clé** est la requête tapée par l'internaute. On distingue :

| Type | Exemple | Volume | Intention |
|---|---|---|---|
| Générique | « boulangerie » | Très élevé | Floue |
| Moyen | « plateau petit déjeuner » | Moyen | Assez claire |
| Longue traîne | « plateau petit déjeuner entreprise livraison Lyon » | Faible | Très précise |

Les mots-clés de **longue traîne** sont moins recherchés mais beaucoup plus faciles à atteindre et convertissent mieux. Pour les trouver : suggestions de Google, rubrique « Autres questions posées », outils comme Google Search Console (gratuit) ou des outils spécialisés.

## Optimiser une page

Chaque page cible **un sujet principal**. Pour la page « plateaux entreprise » :

- la **balise titre** (le titre bleu dans Google) : « Plateaux petit-déjeuner pour entreprises à Lyon | Grain d'Or » ;
- la **méta-description** (le texte sous le titre) : une phrase incitative avec le bénéfice ;
- un **titre principal** (H1) unique, puis des sous-titres (H2) logiques ;
- un **texte utile** qui répond vraiment aux questions (délai, zone, prix, allergènes) ;
- des **images** légères avec un texte alternatif descriptif ;
- une **adresse de page** lisible : grain-dor.fr/plateaux-entreprise.

Google privilégie les contenus **utiles et fiables**, écrits pour les humains. Répéter vingt fois le mot-clé est inutile et contre-productif.

## Le référencement local

Pour un commerce, la **fiche d'établissement Google** (Google Business Profile) est souvent plus importante que le site. Elle apparaît sur Google Maps et dans les résultats locaux. Il faut la compléter (horaires, photos, catégories, zone de livraison), publier des actualités et **répondre à tous les avis**, positifs comme négatifs.

## À retenir

- Le SEO vise les résultats naturels, le SEA les annonces payantes.
- Les mots-clés de longue traîne sont précis, accessibles et convertissent bien.
- Une page optimisée a un sujet, une balise titre, un H1, un texte utile et une adresse lisible.
- La fiche d'établissement Google et les avis sont essentiels en référencement local.

## Exercices

### Exercice 1 — Balise titre et méta-description

Rédigez la balise titre (60 caractères environ) et la méta-description (150 caractères environ) de la page « Plateaux pour séminaires » de Grain d'Or.

```solution-text
Titre : « Plateaux repas pour séminaires à Lyon | Grain d'Or » (52 caractères)
Méta-description : « Petits-déjeuners et déjeuners artisanaux pour vos séminaires, jusqu'à 200 personnes.
Livraison à heure fixe dans tout Lyon. Devis en 24 h. » (environ 140 caractères)
Le titre contient le sujet et la ville ; la description donne le bénéfice et une raison de cliquer.
```
"""

M2_L3 = r"""
## Le marketing de contenu

Le **marketing de contenu** consiste à publier des contenus utiles pour attirer et convaincre, plutôt que de seulement vanter son produit. Il nourrit à la fois le SEO, les réseaux sociaux et l'emailing.

Pour Grain d'Or, des contenus utiles pour Claire et Marc :

- « Comment organiser un petit-déjeuner d'équipe réussi pour 20 personnes » (guide) ;
- « Combien prévoir de viennoiseries par personne ? » (réponse à une question fréquente) ;
- « Notre fournil la nuit : les coulisses en photos » (preuve d'authenticité) ;
- « Check-list pour l'accueil d'un nouveau salarié » (contenu RH qui touche la cible).

## Choisir ses sujets

Un bon sujet est à l'intersection de trois cercles :

1. ce que la **cible cherche** (questions, problèmes) ;
2. ce sur quoi l'entreprise est **légitime** ;
3. ce qui peut mener à l'**offre**.

Le guide « organiser un petit-déjeuner d'équipe » coche les trois cases. Un article sur l'histoire du pain en Mésopotamie est intéressant mais ne mène pas à une commande de plateaux.

## Formats

| Format | Intérêt |
|---|---|
| Article de blog | SEO, réponse détaillée |
| Vidéo courte | Réseaux sociaux, montrer le produit |
| Infographie | Partage facile, chiffres clés |
| Guide téléchargeable | Collecte d'emails en échange |
| Témoignage client | Preuve sociale |

Un même sujet peut être **décliné** : l'article devient trois publications LinkedIn, une vidéo de 30 secondes et un paragraphe de newsletter.

## Le calendrier éditorial

La régularité compte plus que le volume. Yanis prévoit dans un tableau partagé :

```text
Semaine | Sujet                            | Format        | Canal          | Objectif
1       | Combien de viennoiseries prévoir ? | Article       | Site + LinkedIn | SEO
2       | Coulisses du fournil               | Vidéo 30 s    | Instagram       | Notoriété
3       | Témoignage agence Lumen            | Post + photo  | LinkedIn        | Preuve
4       | Offre rentrée -10 %                | Email         | Newsletter      | Conversion
```

Chaque contenu a un **objectif** : notoriété, preuve, trafic ou conversion. Un calendrier réaliste vaut mieux qu'un plan ambitieux abandonné au bout de deux semaines.

## À retenir

- Le marketing de contenu attire par l'utilité et nourrit SEO, réseaux et emailing.
- Un bon sujet répond à une question de la cible, sur un domaine légitime, et mène à l'offre.
- Un même sujet se décline en plusieurs formats.
- Un calendrier éditorial régulier, avec un objectif par contenu, vaut mieux qu'un gros volume ponctuel.

## Exercices

### Exercice 1 — Trouver des sujets

Proposez trois sujets de contenus pour Grain d'Or destinés à Marc (responsable RH), en précisant pour chacun le format et l'objectif.

```solution-text
1. « 7 idées pour un séminaire d'équipe convivial et pas cher » : article de blog, objectif SEO et trafic.
2. « Témoignage : comment l'entreprise Novalis a nourri 150 personnes à son séminaire » : post
   LinkedIn avec photo, objectif preuve.
3. « Modèle de budget pour un événement interne » : guide téléchargeable contre l'email,
   objectif collecte de contacts qualifiés.
```
"""

QUIZ_M1 = [
    ("single", "Quel est le point de départ du marketing ?", None,
     ["Le budget publicitaire", "Le besoin du client", "Le logo", "Le choix d'un réseau social"], [1],
     "Le marketing part de la compréhension d'un besoin pour y répondre par une offre adaptée, puis la faire connaître."),
    ("multiple", "Quels sont les avantages du marketing digital ?", None,
     ["Un ciblage précis", "Des résultats mesurables", "Des ajustements en continu", "Une visibilité garantie sans effort"], [0, 1, 2],
     "Le digital permet de cibler, mesurer et ajuster ; la visibilité demande néanmoins du travail ou du budget."),
    ("single", "Un avis client sur Google est un média :", None,
     ["possédé", "payé", "gagné", "traditionnel"], [2],
     "Les médias gagnés sont ce que les autres disent de vous : avis, partages, articles de presse."),
    ("single", "Que signifie B2B ?", None,
     ["Vente aux particuliers", "Vente entre entreprises", "Vente en boutique", "Vente à l'international"], [1],
     "B2B (business to business) désigne la vente aux entreprises ; B2C désigne la vente aux particuliers."),
    ("single", "Qu'est-ce qu'un persona ?", None,
     ["Un client réel nommé dans une publicité", "Un portrait fictif mais réaliste d'un client type",
      "Un influenceur", "Un concurrent direct"], [1],
     "Le persona est un portrait construit à partir de données réelles, qui guide les choix de message et de canal."),
    ("single", "Dans le parcours client, à quelle étape compare-t-on plusieurs offres ?", None,
     ["Découverte", "Considération", "Décision", "Fidélisation"], [1],
     "À l'étape de considération, le client compare : prix, avis et conditions doivent être visibles."),
    ("single", "Que permet un tableau comparatif des concurrents ?", None,
     ["Copier leurs prix", "Repérer un espace où se distinguer", "Supprimer la concurrence", "Fixer le budget publicitaire"], [1],
     "Comparer les concurrents sur des critères clés fait apparaître un positionnement libre et crédible."),
    ("multiple", "Que contient une phrase de positionnement ?", None,
     ["La cible", "Le bénéfice principal", "L'alternative à laquelle on se compare", "Le numéro de SIRET"], [0, 1, 2],
     "Structure : pour (cible), qui (besoin), nous sommes (catégorie), qui (bénéfice), contrairement à (alternative)."),
    ("single", "Une bonne proposition de valeur doit se comprendre en :", None,
     ["5 secondes", "2 minutes", "une page entière", "une vidéo de 10 minutes"], [0],
     "Le visiteur doit saisir le bénéfice, les preuves et l'action attendue en quelques secondes."),
    ("single", "Dans une SWOT, la notoriété faible de Grain d'Or est :", None,
     ["une force", "une faiblesse", "une opportunité", "une menace"], [1],
     "La notoriété est un facteur interne et défavorable : c'est une faiblesse."),
]

QUIZ_M2 = [
    ("single", "Pourquoi le site est-il au centre de la stratégie ?", None,
     ["Il est gratuit", "C'est un espace que l'entreprise maîtrise totalement", "Il remplace la publicité",
      "Google l'impose"], [1],
     "Contrairement à un réseau social, le site est un média possédé dont l'entreprise contrôle les règles."),
    ("single", "Qu'est-ce qu'une conversion ?", None,
     ["Une visite", "L'action visée réalisée par le visiteur", "Un changement de logo", "Une traduction"], [1],
     "Une conversion est l'action recherchée : achat, demande de devis, inscription, appel."),
    ("multiple", "Que doit contenir une bonne page d'atterrissage ?", None,
     ["La proposition de valeur et un bouton visible", "Des preuves", "Les réponses aux freins",
      "Le menu complet du site au centre de la page"], [0, 1, 2],
     "Une page d'atterrissage sert une seule action : tout ce qui en détourne est retiré."),
    ("true_false", "Réduire le nombre de champs d'un formulaire augmente souvent les conversions.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : chaque champ superflu décourage une partie des visiteurs ; on ne demande que l'essentiel."),
    ("single", "Quelle est la différence entre SEO et SEA ?", None,
     ["Aucune", "SEO : résultats naturels ; SEA : annonces payantes", "SEO : réseaux sociaux ; SEA : emails",
      "SEO : payant ; SEA : gratuit"], [1],
     "Le SEO vise les résultats non payants, le SEA les annonces payantes affichées au-dessus."),
    ("single", "Qu'est-ce qu'un mot-clé de longue traîne ?", None,
     ["Un mot très recherché", "Une requête précise, peu recherchée mais qui convertit bien",
      "Un mot étranger", "Un slogan"], [1],
     "La longue traîne regroupe des requêtes précises, plus faciles à atteindre et à forte intention."),
    ("multiple", "Quels éléments optimisent une page pour le SEO ?", None,
     ["Une balise titre claire", "Un H1 unique", "Un texte utile", "La répétition du mot-clé vingt fois"], [0, 1, 2],
     "Google privilégie les contenus utiles ; le bourrage de mots-clés est inutile et contre-productif."),
    ("single", "Quel outil est essentiel au référencement local d'un commerce ?", None,
     ["Un compte TikTok", "La fiche d'établissement Google", "Une imprimante", "Un podcast"], [1],
     "La fiche Google Business Profile apparaît sur Maps et dans les résultats locaux ; il faut la compléter et répondre aux avis."),
    ("single", "Un bon sujet de contenu se trouve à l'intersection de :", None,
     ["ce que la cible cherche, la légitimité de l'entreprise et le lien avec l'offre",
      "l'actualité, l'humour et les tendances", "le budget, le logo et la couleur", "les concurrents uniquement"], [0],
     "Les trois cercles : besoin de la cible, légitimité, chemin vers l'offre."),
    ("single", "Dans un calendrier éditorial, qu'est-ce qui compte le plus ?", None,
     ["Le volume maximal", "La régularité et un objectif par contenu", "Publier sur tous les réseaux", "Les emojis"], [1],
     "Un rythme tenable et un objectif clair pour chaque contenu donnent de meilleurs résultats qu'un pic de publications."),
]

MODULES = [
    {
        "position": 1, "title": "Les bases du marketing digital",
        "description": "Canaux, cible, personas, parcours client et positionnement.", "status": "published",
        "lessons": [
            ("pourquoi-le-digital", "Pourquoi le marketing digital", "Démarche, canaux possédés, payés et gagnés.", M1_L1, 25),
            ("cible-personas", "Cible, personas et parcours client", "Connaître ses clients et leur parcours.", M1_L2, 30),
            ("positionnement", "Concurrence et positionnement", "Se distinguer, proposition de valeur, SWOT.", M1_L3, 30),
        ],
        "quiz": ("Quiz — Les bases du marketing digital", QUIZ_M1),
    },
    {
        "position": 2, "title": "Site web, SEO et contenus",
        "description": "Conversion, page d'atterrissage, référencement naturel et marketing de contenu.", "status": "published",
        "lessons": [
            ("site-conversion", "Un site qui convertit", "Page d'atterrissage, mobile, obligations légales.", M2_L1, 30),
            ("seo-bases", "Les bases du référencement naturel", "Mots-clés, optimisation, référencement local.", M2_L2, 30),
            ("contenus", "Le marketing de contenu", "Sujets, formats, calendrier éditorial.", M2_L3, 30),
        ],
        "quiz": ("Quiz — Site web, SEO et contenus", QUIZ_M2),
    },
    {
        "position": 3, "title": "Réseaux sociaux et emailing",
        "description": "Choisir ses réseaux, créer de l'engagement, construire et animer une liste d'emails.", "status": "published",
        "lessons": [
            ("choisir-reseaux", "Choisir ses réseaux sociaux", "Où est la cible, ligne éditoriale.", _m35.M3_L1, 30),
            ("engagement", "Créer de l'engagement", "Formats, communauté, avis.", _m35.M3_L2, 30),
            ("emailing", "L'emailing", "Liste, consentement, newsletter et automatisations.", _m35.M3_L3, 30),
        ],
        "quiz": ("Quiz — Réseaux sociaux et emailing", _m35.QUIZ_M3),
    },
    {
        "position": 4, "title": "La publicité en ligne",
        "description": "Search, réseaux sociaux, budget, ciblage et annonces.", "status": "published",
        "lessons": [
            ("search-ads", "La publicité sur les moteurs de recherche", "Enchères, mots-clés, annonces.", _m35.M4_L1, 30),
            ("social-ads", "La publicité sur les réseaux sociaux", "Ciblage, formats, objectifs.", _m35.M4_L2, 30),
            ("budget-campagne", "Budget et pilotage d'une campagne", "Coût par acquisition, tests A/B.", _m35.M4_L3, 30),
        ],
        "quiz": ("Quiz — La publicité en ligne", _m35.QUIZ_M4),
    },
    {
        "position": 5, "title": "Mesurer et piloter",
        "description": "Indicateurs, analyse, éthique et mini-projet de plan marketing.", "status": "published",
        "lessons": [
            ("indicateurs", "Les indicateurs clés", "Trafic, conversion, CAC, valeur client.", _m35.M5_L1, 30),
            ("analyser-ajuster", "Analyser et ajuster", "Tunnel, cohortes, décisions.", _m35.M5_L2, 30),
            ("mini-projet", "Mini-projet : votre plan marketing", "Un plan sur 90 jours pour Grain d'Or.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Mesurer et piloter", _m35.QUIZ_M5),
    },
]
