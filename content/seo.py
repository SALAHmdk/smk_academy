"""Contenu de la formation « Référencement naturel (SEO) » (SMK Academy).

Fil rouge : Hugo, responsable marketing de « Vélo Atelier Lyon », réparateur et vendeur de vélos à Lyon
avec un site vitrine et une petite boutique en ligne d'accessoires. Il veut être mieux trouvé sur Google.
Les moteurs de recherche et leurs fonctionnalités (dont les réponses générées par l'IA) évoluent : la
formation s'appuie sur les recommandations publiques de Google et des principes durables.
`scripts/build_seed.py --content seo --json` produit content/build/seo.json.
"""

COURSE = {
    "slug": "seo",
    "title": "Référencement naturel (SEO)",
    "subtitle": "Être trouvé sur Google.",
    "description": (
        "Améliorez la visibilité de votre site dans les moteurs de recherche : comprendre le "
        "fonctionnement de Google, choisir ses mots-clés, optimiser ses pages, créer des contenus utiles, "
        "soigner la technique, développer sa popularité, réussir son référencement local et suivre ses "
        "positions. Vous suivez Hugo, responsable marketing d'un atelier de vélos. Chaque leçon propose des "
        "exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Marketing digital",
    "category_slug": "marketing-digital",
    "topic": "SEO",
    "cover_label": "SEO",
    "level": "intermediaire",
    "duration_minutes": 480,
    "objectives": [
        "Comprendre le fonctionnement des moteurs de recherche",
        "Choisir ses mots-clés selon l'intention de recherche",
        "Optimiser une page et créer des contenus utiles",
        "Corriger les problèmes techniques et développer sa popularité",
        "Réussir son référencement local et suivre son positionnement",
    ],
    "prerequisites": ["Savoir modifier le contenu d'un site (CMS comme WordPress, Shopify ou équivalent)"],
    "status": "published",
    "is_premium": True,
    "position": 76,
}

M1_L1 = r"""
## Qu'est-ce que le SEO ?

Le **SEO** (Search Engine Optimization), ou **référencement naturel**, regroupe les techniques qui permettent d'améliorer la position d'un site dans les **résultats non payants** des moteurs de recherche. Il se distingue du **SEA** (Search Engine Advertising), c'est-à-dire les annonces payantes affichées dans les résultats.

| | SEO | SEA |
|---|---|---|
| Coût | Pas de paiement au clic, mais du temps et des compétences | Paiement au clic |
| Délai | Résultats progressifs, souvent plusieurs mois | Visibilité immédiate |
| Durée | Effets durables | S'arrête quand le budget s'arrête |
| Confiance | Les résultats naturels inspirent souvent confiance | Annonces identifiées comme telles |

Les deux sont complémentaires. Hugo veut d'abord construire une visibilité **durable** grâce au SEO.

## Comment fonctionne un moteur de recherche

Google (et les autres moteurs) suit trois grandes étapes :

1. **L'exploration (crawl)** : des robots (Googlebot) parcourent le web en suivant les liens et découvrent les pages.
2. **L'indexation** : les pages sont analysées (texte, images, structure) et stockées dans un immense index.
3. **Le classement** : pour chaque recherche, l'algorithme sélectionne et ordonne les pages les plus **pertinentes** et **utiles**, en fonction de très nombreux signaux.

Une page qui n'est pas explorée ou pas indexée ne peut pas apparaître dans les résultats.

## Les grands piliers du SEO

- **La technique** : le site doit être accessible, rapide, explorable et indexable.
- **Le contenu** : des pages utiles qui répondent aux recherches des internautes.
- **La popularité** : des liens et des mentions provenant d'autres sites, signe de confiance.
- **L'expérience utilisateur** : un site agréable, lisible et rapide sur mobile.

## La page de résultats

Les résultats de recherche ne sont plus une simple liste de dix liens. On y trouve : annonces, résultats naturels, **carte et fiches d'établissements** (pour les recherches locales), images, vidéos, questions associées, extraits enrichis et, de plus en plus, des **réponses générées par l'IA** (comme les aperçus IA de Google) qui résument et citent des sources.

Pour Hugo, cela signifie : être présent dans les résultats locaux, proposer des contenus clairs et fiables susceptibles d'être cités, et viser les recherches où les internautes cliquent vers un site (réserver une réparation, acheter un vélo).

## Les recommandations de Google

Google publie des **consignes** (Google Search Essentials) et des recommandations : créer des contenus **utiles, fiables et conçus pour les personnes** plutôt que pour les moteurs, et éviter les pratiques manipulatrices (contenus copiés, bourrage de mots-clés, liens achetés, contenus générés en masse sans valeur ajoutée). Hugo s'appuie sur ces recommandations plutôt que sur des « astuces ».

## À retenir

- Le SEO améliore la visibilité dans les résultats naturels ; le SEA concerne les annonces payantes.
- Un moteur explore, indexe puis classe les pages selon leur pertinence et leur utilité.
- Les piliers du SEO : technique, contenu, popularité et expérience utilisateur.
- Les résultats intègrent cartes, extraits et réponses générées par l'IA ; on suit les recommandations officielles.

## Exercices

### Exercice 1 — SEO ou SEA ?

Hugo lance une offre de révision à prix réduit valable deux semaines et veut aussi être durablement visible sur « réparation vélo Lyon ». Que lui conseiller ?

```solution-text
Pour l'offre limitée de deux semaines : des annonces payantes (SEA), qui donnent une visibilité immédiate
pendant la durée de l'offre.
Pour « réparation vélo Lyon » : le SEO (page de service optimisée, fiche d'établissement, avis,
contenus utiles), dont les effets sont plus lents mais durables. Les deux approches se complètent.
```
"""

M1_L2 = r"""
## Comprendre l'intention de recherche

Derrière chaque recherche se cache une **intention** : ce que l'internaute veut vraiment obtenir. Le SEO consiste à proposer la page qui répond le mieux à cette intention.

## Les principaux types d'intention

| Intention | Ce que veut l'internaute | Exemple | Page adaptée |
|---|---|---|---|
| **Informationnelle** | Apprendre, comprendre | « comment régler ses freins de vélo » | Guide, tutoriel |
| **Navigationnelle** | Trouver un site précis | « vélo atelier lyon » | Page d'accueil |
| **Commerciale** | Comparer avant d'acheter | « meilleur vélo électrique pour aller au travail » | Comparatif, guide d'achat |
| **Transactionnelle** | Acheter ou réserver | « acheter antivol vélo » | Fiche produit, page de réservation |
| **Locale** | Trouver un service à proximité | « réparation vélo près de moi » | Fiche d'établissement, page locale |

## Observer les résultats

La meilleure façon de comprendre l'intention : **taper la requête** et observer ce que Google affiche déjà en première page. Si les résultats sont des guides, Google estime que l'intention est informationnelle ; si ce sont des fiches produits, elle est transactionnelle.

```text
Requête : « crevaison vélo »
Résultats observés : tutoriels « comment réparer une crevaison », vidéos, quelques kits de réparation
→ intention majoritairement informationnelle : un guide avec vidéo est adapté,
  avec un lien vers les kits de réparation et le service de réparation
```

## Une page, une intention principale

Chaque page vise une **intention principale** et un groupe de mots-clés proches. Hugo évite de créer plusieurs pages qui répondent à la même intention (elles se concurrenceraient : on parle de **cannibalisation**) et évite de mélanger sur une même page des intentions très différentes.

## Le parcours de recherche

Un même client passe souvent par plusieurs intentions :

```text
1. « pourquoi mon vélo grince » (informationnelle) → guide d'Hugo
2. « révision vélo prix » (commerciale) → page tarifs
3. « réparation vélo lyon 7 » (locale et transactionnelle) → fiche d'établissement et page de réservation
```

Un site bien construit couvre ces différentes étapes et relie les pages entre elles.

## Penser aux questions des clients

Les questions posées en boutique, au téléphone ou par email sont une mine d'or : « Combien coûte une révision ? », « Faut-il prendre rendez-vous ? », « Réparez-vous les vélos électriques ? ». Elles correspondent souvent à de vraies recherches et peuvent devenir des pages ou des sections de foire aux questions.

## À retenir

- Chaque recherche a une intention : informationnelle, navigationnelle, commerciale, transactionnelle ou locale.
- Observer la première page de résultats révèle l'intention perçue par Google.
- Une page vise une intention principale ; on évite la cannibalisation entre pages.
- Le site couvre les étapes du parcours de recherche ; les questions des clients inspirent les contenus.

## Exercices

### Exercice 1 — Identifier l'intention

Classez chaque requête et proposez le type de page adapté : (a) « vélo cargo occasion lyon » ; (b) « comment choisir la taille de son vélo » ; (c) « vélo atelier lyon horaires » ; (d) « vélo électrique ou vélo musculaire pour 10 km ».

```solution-text
(a) Transactionnelle et locale : page catalogue des vélos cargo d'occasion disponibles en boutique.
(b) Informationnelle : guide avec tableau des tailles et lien vers les vélos en vente.
(c) Navigationnelle et locale : fiche d'établissement à jour et page contact avec horaires.
(d) Commerciale : comparatif argumenté, avec lien vers les vélos et la possibilité d'essai en boutique.
```
"""

M1_L3 = r"""
## La recherche de mots-clés

Un **mot-clé** (ou requête) est l'expression tapée par l'internaute. La recherche de mots-clés consiste à identifier les requêtes **pertinentes** pour son activité, avec un **volume** de recherche suffisant et une **concurrence** accessible.

## Trouver des idées

- **Brainstorming** à partir de l'activité : services, produits, problèmes résolus, lieux.
- **Questions des clients**.
- **Suggestions de Google** : la saisie semi-automatique, les « autres questions posées » et les recherches associées en bas de page.
- **Outils** : le planificateur de mots-clés de Google Ads (gratuit avec un compte), la Search Console (requêtes qui génèrent déjà des impressions), et des outils spécialisés (payants ou en version limitée).
- **Concurrents** : sur quels mots-clés apparaissent-ils ?

## Les critères de sélection

| Critère | Question |
|---|---|
| **Pertinence** | Le mot-clé correspond-il à mon offre et à ma cible ? |
| **Volume** | Combien de recherches par mois (ordre de grandeur) ? |
| **Difficulté** | Les pages déjà classées sont-elles très puissantes ? |
| **Intention** | Correspond-elle à une page que je peux proposer ? |
| **Valeur** | Ce mot-clé peut-il amener des clients ? |

## La longue traîne

Les requêtes **générales** (« vélo ») ont un gros volume mais une concurrence très forte et une intention floue. Les requêtes **longues et précises** (« réparation vélo électrique Lyon 7 sans rendez-vous ») ont moins de volume, mais elles sont plus faciles à atteindre et convertissent souvent mieux. C'est la **longue traîne** : additionnées, ces nombreuses requêtes précises représentent une part importante du trafic.

## Le tableau de mots-clés d'Hugo

```text
Mot-clé                           Volume*   Difficulté  Intention         Page cible
réparation vélo lyon              moyen     moyenne     locale/transact.  /reparation-velo-lyon
révision vélo prix                faible    faible      commerciale       /tarifs
réparation vélo électrique lyon   faible    faible      locale/transact.  /reparation-velo-electrique
comment régler dérailleur         moyen     moyenne     informationnelle  /guides/regler-derailleur
vélo cargo occasion lyon          faible    faible      transactionnelle  /velos-cargo-occasion
* ordres de grandeur issus des outils, à recouper
```

Les volumes indiqués par les outils sont des **estimations** : Hugo les utilise pour comparer, pas comme des chiffres exacts.

## Regrouper les mots-clés

Les mots-clés proches (synonymes, variantes, singulier/pluriel) sont **regroupés** autour d'une même page : « réparation vélo Lyon », « réparateur vélo Lyon », « atelier réparation vélo Lyon » visent la même page. Les moteurs comprennent les synonymes et le sens des requêtes : inutile de créer une page par variante.

## Prioriser

Hugo commence par les mots-clés à **forte valeur** (ceux qui amènent des clients) et **accessibles** : les pages de services locales. Il construit ensuite les contenus informationnels qui renforcent son expertise.

## À retenir

- La recherche de mots-clés identifie des requêtes pertinentes, avec du volume et une concurrence accessible.
- Idées : activité, questions des clients, suggestions de Google, outils, concurrents.
- La longue traîne regroupe des requêtes précises, plus faciles et qui convertissent souvent mieux.
- On regroupe les variantes autour d'une page et on priorise les mots-clés à forte valeur et accessibles.

## Exercices

### Exercice 1 — Construire une liste

Proposez cinq mots-clés de longue traîne pour une boulangerie artisanale du quartier de la Croix-Rousse à Lyon, avec l'intention de chacun.

```solution-text
1. « boulangerie croix rousse pain au levain » – locale/transactionnelle.
2. « commander gâteau anniversaire croix rousse » – transactionnelle et locale.
3. « boulangerie ouverte le lundi croix rousse » – locale.
4. « pain sans gluten lyon 4 » – locale/transactionnelle (si la boulangerie en propose).
5. « comment conserver le pain au levain » – informationnelle (guide qui renforce l'expertise).
```
"""

M2_L1 = r"""
## Optimiser une page

L'**optimisation on-page** consiste à structurer et rédiger chaque page pour qu'elle réponde clairement à une intention et que les moteurs comprennent son sujet.

## La balise title

La **balise title** est le titre de la page affiché dans l'onglet du navigateur et, souvent, comme titre cliquable dans les résultats. C'est un élément important :

- contenir le **mot-clé principal**, de préférence au début ;
- être **unique** pour chaque page ;
- être **attractive** pour donner envie de cliquer ;
- rester assez **courte** pour ne pas être tronquée (en pratique, souvent autour de 50 à 60 caractères).

```html
<title>Réparation vélo à Lyon 7 – Révision en 48 h | Vélo Atelier Lyon</title>
```

## La méta-description

La **méta-description** est le court texte qui peut apparaître sous le titre dans les résultats. Elle n'est pas un facteur de classement direct, mais elle influence le **taux de clic**. Google peut choisir d'afficher un autre extrait de la page.

```html
<meta name="description" content="Atelier de réparation vélo à Lyon 7 : révision complète,
crevaison, freins, vélos électriques. Réparation en 48 h, devis gratuit. Prenez rendez-vous en ligne.">
```

## Les titres de la page (Hn)

La structure des titres organise le contenu :

```text
H1 : Réparation de vélos à Lyon 7 (un seul H1, qui résume le sujet)
  H2 : Nos services de réparation
    H3 : Révision complète
    H3 : Réparation de crevaison
    H3 : Vélos électriques
  H2 : Nos tarifs
  H2 : Comment prendre rendez-vous
  H2 : Questions fréquentes
```

Une structure claire aide les lecteurs à parcourir la page et les moteurs à comprendre ses sections.

## Le contenu

- Répondre **complètement** à l'intention : services, prix, délais, zone, prise de rendez-vous.
- Utiliser naturellement le mot-clé principal, ses **variantes** et le vocabulaire du sujet, sans **bourrage** (répétition artificielle).
- Écrire pour les **personnes** : phrases claires, paragraphes courts, listes, tableaux.
- Apporter des éléments **uniques** : photos de l'atelier, expérience, avis clients, informations précises.

## L'URL

Une URL courte, lisible et descriptive :

```text
Bonne : https://veloatelierlyon.fr/reparation-velo-electrique
À éviter : https://veloatelierlyon.fr/page.php?id=127&cat=3
```

Changer l'URL d'une page existante nécessite une **redirection 301** vers la nouvelle adresse, pour ne pas perdre le trafic et les liens.

## Les images

- Des **noms de fichiers** descriptifs (`atelier-reparation-velo-lyon.jpg`).
- Un **texte alternatif** (attribut alt) qui décrit l'image, utile pour l'accessibilité et la compréhension par les moteurs.
- Des images **compressées** et à la bonne taille pour ne pas ralentir la page.

## Les liens internes

Relier les pages entre elles aide les visiteurs et les moteurs : le guide « régler ses freins » renvoie vers la page « réparation de freins » avec un texte de lien explicite (« notre service de réparation de freins à Lyon »).

## À retenir

- La balise title, unique et attractive, contient le mot-clé principal ; la méta-description influence le clic.
- Un seul H1 et une structure de titres claire organisent la page.
- Le contenu répond complètement à l'intention, sans bourrage de mots-clés, avec des éléments uniques.
- URL lisibles (redirection 301 si changement), images optimisées et liens internes explicites.

## Exercices

### Exercice 1 — Rédiger title et méta-description

Rédigez la balise title et la méta-description de la page qui présente les vélos cargo d'occasion vendus par l'atelier.

```solution-text
Title : « Vélo cargo d'occasion à Lyon – Révisés et garantis | Vélo Atelier Lyon »
Méta-description : « Vélos cargo d'occasion révisés par nos mécaniciens à Lyon 7 : biporteurs,
triporteurs, électriques. Garantie 6 mois, essai en boutique. Découvrez les modèles disponibles. »
(Les éléments de garantie et de modèles doivent correspondre à l'offre réelle.)
```
"""

M2_L2 = r"""
## Créer des contenus utiles

Les moteurs de recherche cherchent à mettre en avant les contenus **utiles, fiables et conçus pour les personnes**. Créer de tels contenus est la base d'un SEO durable.

## Ce qu'est un contenu utile

Google invite à se poser des questions comme :

- Le contenu apporte-t-il des **informations originales**, une analyse, une expérience ?
- Répond-il **complètement** à la question ?
- Est-il rédigé par quelqu'un qui **connaît** le sujet ?
- Le lecteur repart-il **satisfait**, sans avoir besoin de chercher ailleurs ?
- A-t-il été créé d'abord pour aider les personnes, ou surtout pour attirer du trafic ?

## L'expérience et l'expertise

Les consignes d'évaluation de Google mettent en avant des notions résumées par **E-E-A-T** : **expérience**, **expertise**, **autorité** et **fiabilité** (trust). Pour Hugo, cela se traduit par :

- des guides écrits par les **mécaniciens** de l'atelier, avec leur nom et leur expérience ;
- des **photos** et vidéos réelles des réparations ;
- des **conseils concrets** issus de la pratique (« Sur les vélos électriques, nous voyons souvent… ») ;
- des informations **exactes** et à jour ;
- des pages « À propos », « Contact » et des mentions légales complètes.

## Structurer un guide

```text
Guide : « Comment réparer une crevaison de vélo »
1. Introduction : en combien de temps, avec quel matériel (réponse rapide d'emblée)
2. Le matériel nécessaire (liste)
3. Les étapes (numérotées, avec photos ou vidéo)
4. Les erreurs à éviter
5. Quand faire appel à un professionnel (lien vers le service de réparation)
6. Questions fréquentes
Auteur : Karim, mécanicien depuis 12 ans à l'atelier
```

## Répondre vite, puis approfondir

Les lecteurs veulent souvent une **réponse rapide**. Donner l'essentiel en début de page, puis détailler, satisfait à la fois ceux qui sont pressés et ceux qui veulent approfondir. Cette structure facilite aussi l'affichage dans les extraits et les réponses générées par l'IA.

## Mettre à jour les contenus

Les contenus vieillissent : prix, modèles, réglementations. Hugo planifie une **mise à jour** régulière de ses pages importantes et indique la date de mise à jour quand c'est pertinent.

## L'IA et la création de contenu

Google indique que l'usage de l'IA pour créer du contenu n'est pas en soi pénalisé ; ce qui compte est la **qualité** et l'**utilité**. En revanche, produire en masse des pages sans valeur ajoutée pour manipuler le classement est contraire à ses règles. Hugo utilise l'IA pour l'aider (plan, reformulation, idées), mais chaque contenu est **relu, vérifié et enrichi** par l'expérience de l'atelier.

## Les contenus à éviter

- Les contenus **copiés** d'autres sites (ou les descriptions de fabricants reprises telles quelles).
- Les pages **creuses** créées uniquement pour viser un mot-clé.
- Les **multiples pages quasi identiques** (une page par quartier avec le même texte).

## À retenir

- Un contenu utile apporte des informations originales, complètes et fiables, d'abord pour les personnes.
- Expérience, expertise, autorité et fiabilité se démontrent par des auteurs réels, des exemples concrets et des informations exactes.
- On répond vite puis on approfondit, et on met à jour les contenus importants.
- L'IA peut aider si chaque contenu est relu et enrichi ; on évite contenus copiés, creux ou dupliqués.

## Exercices

### Exercice 1 — Améliorer un contenu

La page « Entretien vélo » d'Hugo contient 200 mots génériques copiés en partie d'un fabricant. Proposez cinq améliorations.

```solution-text
1. Réécrire entièrement le contenu avec l'expérience de l'atelier (fréquence d'entretien conseillée selon
   l'usage, erreurs vues en atelier).
2. Ajouter une réponse rapide en introduction et une structure claire (H2 par élément : chaîne, freins,
   pneus, transmission).
3. Ajouter des photos et une courte vidéo réalisées à l'atelier, avec textes alternatifs.
4. Indiquer l'auteur (mécanicien, expérience) et la date de mise à jour.
5. Ajouter une FAQ et des liens vers les pages de révision et de prise de rendez-vous.
```
"""

M2_L3 = r"""
## L'architecture du site

L'**architecture** d'un site désigne l'organisation de ses pages et des liens entre elles. Une bonne architecture aide les visiteurs à trouver l'information et les moteurs à explorer et comprendre le site.

## Une structure logique

```text
Accueil
├── Réparation
│   ├── Réparation vélo à Lyon (page pilier)
│   ├── Réparation vélo électrique
│   ├── Réparation vélo cargo
│   └── Tarifs
├── Vélos
│   ├── Vélos d'occasion
│   ├── Vélos cargo d'occasion
│   └── Vélos électriques
├── Boutique (accessoires)
│   ├── Antivols
│   ├── Éclairages
│   └── Sacoches
├── Guides
│   ├── Entretien
│   └── Réparations soi-même
└── L'atelier (à propos, équipe, contact)
```

Les pages importantes sont accessibles en **peu de clics** depuis l'accueil.

## Les pages piliers et les clusters

Une approche efficace consiste à organiser les contenus en **clusters thématiques** :

- une **page pilier** qui traite un sujet large (« Entretien de vélo : le guide complet ») ;
- des **pages satellites** qui approfondissent des sous-sujets (« régler ses freins », « graisser sa chaîne », « gonfler ses pneus ») ;
- des **liens** de la page pilier vers chaque satellite et des satellites vers la page pilier.

Cette organisation montre la **profondeur** de l'expertise sur un sujet.

## Le maillage interne

Le **maillage interne** consiste à relier les pages du site entre elles :

- liens dans le **contenu**, avec des textes de lien explicites ;
- **menu** de navigation clair ;
- **fil d'Ariane** (Accueil > Réparation > Réparation vélo électrique) ;
- liens vers les **contenus associés** en bas de page.

Les pages qui reçoivent beaucoup de liens internes sont perçues comme plus importantes. Hugo vérifie qu'aucune page importante n'est **orpheline** (sans aucun lien interne vers elle).

## Les pages locales

Si l'atelier intervient dans plusieurs zones, des pages locales peuvent être utiles, à condition d'apporter un **contenu réellement spécifique** (service à domicile dans tel secteur, points de retrait, délais). Des pages identiques où seul le nom de la ville change sont considérées comme de faible qualité.

## Le site e-commerce

Pour la boutique d'accessoires :

- des **catégories** claires avec un texte d'introduction utile ;
- des **fiches produits** avec descriptions originales (pas celles du fabricant), photos, avis ;
- une gestion des **filtres** (couleur, taille) qui évite de créer des milliers de pages indexables inutiles (paramétrage avec l'aide du CMS ou d'un développeur) ;
- une gestion des produits **épuisés** (page conservée avec alternatives, ou redirection si le produit est définitivement retiré).

## À retenir

- Une architecture logique rend les pages importantes accessibles en peu de clics.
- Les clusters thématiques (page pilier et pages satellites reliées) montrent la profondeur de l'expertise.
- Le maillage interne relie les pages avec des textes de lien explicites ; aucune page importante ne doit être orpheline.
- Les pages locales doivent être réellement spécifiques ; les sites e-commerce soignent catégories, fiches et filtres.

## Exercices

### Exercice 1 — Construire un cluster

Proposez une page pilier et cinq pages satellites sur le thème « vélo électrique » pour le site d'Hugo.

```solution-text
Page pilier : « Vélo électrique : guide complet pour bien choisir, entretenir et réparer ».
Pages satellites :
1. « Comment choisir son vélo électrique pour aller au travail »
2. « Entretenir la batterie de son vélo électrique : nos conseils de mécanicien »
3. « Réparation de vélo électrique à Lyon » (page de service)
4. « Vélo électrique d'occasion : les points à vérifier avant d'acheter »
5. « Aides à l'achat d'un vélo électrique : où se renseigner » (renvoyant vers les sources officielles)
Chaque satellite renvoie vers la page pilier, qui renvoie vers chacun d'eux.
```
"""

M3_L1 = r"""
## Le SEO technique

Le **SEO technique** garantit que les moteurs peuvent **explorer**, **indexer** et **afficher** correctement les pages du site. Sans bonnes bases techniques, même un excellent contenu peut rester invisible.

## La Google Search Console

La **Google Search Console** est l'outil gratuit indispensable. Elle permet notamment de :

- vérifier quelles pages sont **indexées** et pourquoi certaines ne le sont pas ;
- voir les **requêtes** qui génèrent des impressions et des clics, avec la position moyenne ;
- soumettre un **sitemap** ;
- inspecter une URL et demander son indexation ;
- être alerté des **problèmes** (erreurs d'exploration, problèmes d'ergonomie, actions manuelles, sécurité) ;
- suivre les **signaux Web essentiels** (Core Web Vitals).

Hugo l'installe en priorité (vérification du site via son CMS ou son registraire de domaine).

## Le fichier robots.txt

Le fichier **robots.txt**, placé à la racine du site, indique aux robots les zones qu'ils ne doivent pas explorer (pages d'administration, panier, résultats de recherche interne).

```text
User-agent: *
Disallow: /admin/
Disallow: /panier/
Sitemap: https://veloatelierlyon.fr/sitemap.xml
```

Attention : une erreur dans ce fichier peut **bloquer** l'exploration de tout le site. Le robots.txt n'empêche pas à lui seul l'indexation d'une page : pour exclure une page de l'index, on utilise la balise **noindex**.

## Le sitemap XML

Le **sitemap** est un fichier qui liste les pages importantes du site pour faciliter leur découverte. La plupart des CMS le génèrent automatiquement. Hugo le soumet dans la Search Console.

## L'indexation

- La balise **meta robots noindex** exclut une page de l'index (mentions légales peu utiles, pages de remerciement, pages de test).
- La balise **canonical** indique l'URL de référence quand plusieurs URL affichent un contenu identique ou très proche (par exemple un produit accessible depuis plusieurs catégories).

```html
<meta name="robots" content="noindex">
<link rel="canonical" href="https://veloatelierlyon.fr/antivol-u-securise">
```

## Les codes HTTP et les redirections

| Code | Signification | Action |
|---|---|---|
| 200 | Page accessible | — |
| 301 | Redirection permanente | À utiliser quand une page change définitivement d'URL |
| 302 | Redirection temporaire | Pour un déplacement provisoire |
| 404 | Page introuvable | Corriger les liens internes, rediriger si une page équivalente existe |
| 410 | Page supprimée définitivement | Pour un contenu retiré sans remplacement |
| 5xx | Erreur serveur | À corriger rapidement avec l'hébergeur |

Lors d'une **refonte** de site, un plan de redirections de toutes les anciennes URL vers les nouvelles est indispensable pour ne pas perdre le trafic acquis.

## HTTPS

Le site doit être servi en **HTTPS** (connexion sécurisée), un signal de confiance pour les visiteurs et pris en compte par Google. Toutes les versions (http, avec ou sans www) redirigent vers une version unique.

## Les sites en JavaScript

Les sites qui génèrent leur contenu avec beaucoup de JavaScript peuvent poser des difficultés d'exploration. Les contenus importants doivent être accessibles dans le HTML rendu ; on vérifie avec l'outil d'inspection d'URL de la Search Console.

## À retenir

- La Search Console est indispensable pour suivre l'indexation, les requêtes et les problèmes.
- Le robots.txt bloque l'exploration de zones ; le noindex exclut une page de l'index ; le sitemap facilite la découverte.
- La balise canonical indique l'URL de référence en cas de contenus similaires.
- Redirections 301 lors des changements d'URL, HTTPS obligatoire et vérification des sites en JavaScript.

## Exercices

### Exercice 1 — Diagnostiquer une page non indexée

La Search Console indique que la page « Réparation vélo électrique » est « Exclue par la balise noindex ». Que s'est-il probablement passé et que faire ?

```solution-text
La page contient une balise meta robots « noindex », souvent ajoutée par erreur (option du CMS cochée
lors de la création, page restée en mode brouillon ou thème mal configuré). Hugo retire la balise noindex
(ou décoche l'option dans le CMS), vérifie que la page n'est pas bloquée dans le robots.txt, puis utilise
l'outil d'inspection d'URL pour demander une nouvelle indexation. Il vérifie ensuite les autres pages
pour s'assurer que le problème n'est pas généralisé.
```
"""

M3_L2 = r"""
## Performance et expérience mobile

Un site **rapide** et **agréable sur mobile** satisfait les visiteurs et fait partie des signaux pris en compte par Google. La majorité des recherches locales se font sur smartphone.

## L'indexation mobile d'abord

Google utilise principalement la **version mobile** des pages pour l'indexation et le classement. Le site doit donc offrir sur mobile le **même contenu** que sur ordinateur, dans une mise en page **responsive** (qui s'adapte à la taille de l'écran).

## Les signaux Web essentiels

Les **Core Web Vitals** mesurent l'expérience réelle des utilisateurs :

| Indicateur | Ce qu'il mesure | Repère « bon » (selon Google) |
|---|---|---|
| **LCP** (Largest Contentful Paint) | Temps d'affichage du plus grand élément visible | 2,5 secondes ou moins |
| **INP** (Interaction to Next Paint) | Réactivité aux interactions (clic, saisie) | 200 millisecondes ou moins |
| **CLS** (Cumulative Layout Shift) | Stabilité visuelle (éléments qui bougent pendant le chargement) | 0,1 ou moins |

On les consulte dans la Search Console (données réelles) et avec des outils comme **PageSpeed Insights** (données réelles et tests de laboratoire).

## Améliorer la vitesse

Les causes fréquentes de lenteur et leurs remèdes :

- **Images trop lourdes** : les compresser, les redimensionner, utiliser des formats modernes (WebP, AVIF), le chargement différé (lazy loading) pour les images hors de l'écran ;
- **trop de scripts** (extensions, outils de suivi, widgets) : supprimer ceux qui sont inutiles ;
- **hébergement** lent : choisir un hébergement adapté, utiliser un réseau de diffusion de contenu (CDN) ;
- **absence de cache** : activer la mise en cache ;
- **polices** nombreuses : limiter le nombre de polices et de graisses.

```text
Audit de la page d'accueil d'Hugo
LCP : 4,8 s (à améliorer) → cause : photo d'en-tête de 3 Mo
Action : image redimensionnée et convertie en WebP (180 Ko) → LCP : 2,1 s
CLS : 0,25 → cause : bandeau promotionnel qui s'insère après le chargement
Action : espace réservé au bandeau → CLS : 0,02
```

## L'ergonomie mobile

- Texte **lisible** sans zoomer.
- Boutons et liens **assez grands** et espacés pour être touchés facilement.
- Pas de **fenêtres intrusives** qui masquent le contenu dès l'arrivée (hors obligations légales comme le consentement aux cookies).
- Numéro de téléphone **cliquable**, bouton de réservation visible.

## L'accessibilité

Un site accessible aux personnes en situation de handicap (contrastes suffisants, textes alternatifs, navigation au clavier, titres structurés) offre aussi une meilleure expérience à tous et facilite la compréhension par les moteurs. En France, des obligations d'accessibilité numérique s'appliquent à de nombreux services, dont certaines entreprises privées depuis l'entrée en vigueur des règles européennes d'accessibilité en 2025.

## À retenir

- Google indexe principalement la version mobile : le site doit être responsive avec le même contenu.
- Les Core Web Vitals (LCP, INP, CLS) mesurent chargement, réactivité et stabilité visuelle.
- Images optimisées, scripts limités, bon hébergement et cache améliorent la vitesse.
- L'ergonomie mobile et l'accessibilité améliorent l'expérience et la compréhension par les moteurs.

## Exercices

### Exercice 1 — Prioriser des corrections

PageSpeed Insights signale sur la fiche d'un vélo : images de 2 à 4 Mo, sept extensions de suivi dont trois inutilisées, et un CLS élevé dû à des avis clients chargés tardivement. Classez les actions par priorité.

```solution-text
1. Optimiser les images (redimensionner, compresser, format WebP, chargement différé hors écran) : impact
   majeur sur le LCP et facile à faire.
2. Réserver l'espace des avis clients (hauteur minimale) pour supprimer le décalage de mise en page (CLS).
3. Supprimer les trois extensions de suivi inutilisées et vérifier l'utilité des autres.
Puis remesurer avec PageSpeed Insights et surveiller les données réelles dans la Search Console.
```
"""

M3_L3 = r"""
## Les données structurées

Les **données structurées** sont un code ajouté aux pages pour décrire leur contenu de façon standardisée (vocabulaire **Schema.org**, généralement au format **JSON-LD**). Elles aident les moteurs à comprendre précisément les informations et peuvent permettre des **résultats enrichis** (étoiles d'avis, prix, disponibilité, horaires).

## Les types utiles pour Hugo

| Type | Usage | Résultat enrichi possible |
|---|---|---|
| **LocalBusiness** (ou un sous-type comme BikeStore) | Informations sur l'atelier : adresse, horaires, téléphone | Informations d'entreprise |
| **Product** et **Offer** | Fiches produits : prix, disponibilité, avis | Prix, disponibilité, notes |
| **Article** | Guides et articles | Meilleure compréhension de l'article |
| **BreadcrumbList** | Fil d'Ariane | Chemin affiché dans les résultats |
| **Organization** | Logo, réseaux sociaux | Informations sur l'entreprise |

Les types de résultats enrichis proposés par Google évoluent : Hugo consulte la documentation officielle (Google Search Central) pour connaître ceux qui sont pris en charge.

## Exemple en JSON-LD

```json
{
  "@context": "https://schema.org",
  "@type": "BikeStore",
  "name": "Vélo Atelier Lyon",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 rue de l'Exemple",
    "addressLocality": "Lyon",
    "postalCode": "69007",
    "addressCountry": "FR"
  },
  "telephone": "+33 4 00 00 00 00",
  "openingHours": ["Tu-Fr 09:00-19:00", "Sa 09:00-18:00"],
  "url": "https://veloatelierlyon.fr"
}
```

(Adresse et téléphone fictifs pour l'exemple.)

## Les mettre en place

- De nombreux **CMS** et extensions SEO génèrent automatiquement certaines données structurées (produits, fil d'Ariane, articles).
- Pour les autres, on ajoute le code JSON-LD dans la page.
- On **teste** avec l'outil de test des résultats enrichis de Google et on surveille les rapports correspondants dans la Search Console.

## Les règles à respecter

- Les données structurées doivent **correspondre au contenu visible** de la page : indiquer des avis qui n'existent pas ou un prix différent est contraire aux règles et peut entraîner une action manuelle.
- Elles ne garantissent pas l'affichage d'un résultat enrichi : Google décide.
- Elles ne remplacent pas un contenu de qualité.

## Les données structurées et l'IA

Des informations claires et structurées (horaires, prix, caractéristiques) facilitent aussi la compréhension des pages par les systèmes qui génèrent des réponses, comme les aperçus IA des moteurs. Hugo veille surtout à ce que les informations essentielles soient **exactes et cohérentes** partout : site, fiche d'établissement, annuaires.

## À retenir

- Les données structurées (Schema.org, JSON-LD) décrivent le contenu de façon standardisée.
- Elles peuvent permettre des résultats enrichis : prix, disponibilité, avis, informations d'entreprise.
- On les génère via le CMS ou on les ajoute, puis on les teste avec les outils de Google.
- Elles doivent correspondre au contenu visible et ne garantissent pas l'affichage enrichi.

## Exercices

### Exercice 1 — Vérifier la conformité

Un prestataire propose d'ajouter des données structurées affichant une note de 4,9 étoiles sur toutes les pages du site d'Hugo, alors que les avis sont uniquement sur la fiche Google. Est-ce une bonne idée ?

```solution-text
Non. Les données structurées d'avis doivent correspondre à des avis visibles sur la page concernée et
respecter les règles de Google (par exemple, les avis sur sa propre entreprise affichés sur son site
font l'objet de restrictions). Ajouter une note non visible ou artificielle est contraire aux consignes
et peut entraîner une action manuelle. Hugo privilégie des données structurées exactes (LocalBusiness,
Product avec de vrais avis produits s'ils existent sur la page) et encourage les avis sur sa fiche
d'établissement.
```
"""

M4_L1 = r"""
## La popularité et les liens

Les **liens** provenant d'autres sites (backlinks) sont un signal important : ils indiquent que d'autres jugent un contenu digne d'intérêt. Mais la **qualité** compte bien plus que la quantité.

## Qu'est-ce qu'un bon lien ?

| Critère | Bon lien | Lien faible ou risqué |
|---|---|---|
| Pertinence | Site lié au vélo, à la mobilité, à Lyon | Site sans rapport (casino, annuaire généraliste douteux) |
| Fiabilité | Site reconnu, avec un vrai public | Site créé uniquement pour vendre des liens |
| Contexte | Lien dans un contenu, recommandation naturelle | Lien caché, en pied de page de centaines de sites |
| Origine | Obtenu grâce à la qualité ou à une relation réelle | Acheté pour manipuler le classement |

## Les liens artificiels

Les consignes de Google interdisent les **pratiques de liens manipulatrices** : achat ou vente de liens destinés à transmettre de la popularité, échanges de liens excessifs, réseaux de sites créés pour faire des liens, liens automatisés. Ces pratiques exposent à une baisse de visibilité ou à une **action manuelle**.

Les liens **sponsorisés** ou publicitaires doivent porter l'attribut `rel="sponsored"` (ou `nofollow`) ; les liens dans les contenus générés par les utilisateurs (commentaires, forums), l'attribut `rel="ugc"`.

## Obtenir des liens de façon légitime

Pour Hugo, les meilleures sources :

- **Partenaires locaux** : associations cyclistes, clubs, commerçants du quartier, événements (« Fête du vélo »), qui mentionnent l'atelier sur leur site.
- **Presse locale** et blogs : une initiative originale (atelier de réparation gratuit pour les étudiants, recyclage de vélos abandonnés) intéresse les journalistes.
- **Contenus de référence** : un guide très complet (« Les pistes cyclables pour traverser Lyon en sécurité ») ou une étude (« Ce que nous avons appris de 2 000 réparations ») que d'autres sites citent naturellement.
- **Annuaires** et plateformes de qualité liés à l'activité (chambre de métiers, annuaires professionnels reconnus, réseaux de réparateurs).
- **Fournisseurs et marques** distribuées, qui listent leurs revendeurs.
- **Interventions** : conférences, témoignages, interviews.

## Les mentions de la marque

Même sans lien, les **mentions** de l'entreprise (dans la presse, sur des sites, dans des avis) contribuent à sa notoriété et à la cohérence de son image en ligne.

## Analyser ses liens

La Search Console indique les **sites qui renvoient** vers le site et les pages les plus liées. Des outils spécialisés offrent des analyses plus poussées, notamment pour étudier les liens des **concurrents** et trouver des opportunités.

## Le désaveu

L'outil de **désaveu** de liens de Google sert à indiquer des liens à ne pas prendre en compte. Google précise qu'il est rarement nécessaire et réservé à des cas particuliers (liens artificiels créés par le passé, notamment après une action manuelle). Hugo ne l'utilise pas sans raison sérieuse.

## À retenir

- Les liens sont un signal de confiance ; la qualité et la pertinence comptent plus que la quantité.
- L'achat de liens et les réseaux artificiels sont contraires aux consignes et risqués.
- Partenaires locaux, presse, contenus de référence, annuaires de qualité et fournisseurs sont des sources légitimes.
- La Search Console permet d'analyser ses liens ; le désaveu est rarement nécessaire.

## Exercices

### Exercice 1 — Évaluer des propositions

Hugo reçoit trois propositions : (a) 500 liens pour 49 € depuis des « sites à forte autorité » ; (b) l'association Lyon Vélo Solidaire propose de mentionner l'atelier comme partenaire de ses ateliers de réparation ; (c) un blog de voyage propose un article sponsorisé avec un lien. Que faire ?

```solution-text
(a) Refuser : ces liens achetés en masse sont artificiels, contraires aux consignes de Google et
    risquent une action manuelle.
(b) Accepter : partenariat local réel et pertinent, lien naturel et utile pour les visiteurs.
(c) Possible si l'audience est pertinente (cyclotourisme), mais le lien doit être signalé comme
    sponsorisé (rel="sponsored") et l'article identifié comme publicitaire ; c'est une action de
    visibilité, pas une technique pour transmettre de la popularité.
```
"""

M4_L2 = r"""
## Le référencement local

Pour un commerce de proximité comme l'atelier d'Hugo, le **référencement local** est prioritaire : apparaître quand quelqu'un cherche « réparation vélo Lyon » ou « réparateur vélo près de moi », notamment dans la **carte** et les fiches d'établissements.

## La fiche d'établissement Google

La **fiche Google Business Profile** (anciennement Google My Business) est l'élément central du référencement local. Elle s'affiche dans la recherche et dans Google Maps.

```text
Checklist de la fiche de Vélo Atelier Lyon
- Nom réel de l'entreprise (sans ajout de mots-clés, contraire aux règles)
- Catégorie principale précise (« Réparateur de vélos ») et catégories secondaires (« Magasin de vélos »)
- Adresse exacte, zone desservie si interventions à domicile
- Horaires à jour, y compris horaires exceptionnels (jours fériés, vacances)
- Téléphone et site web (lien vers la page de service la plus pertinente)
- Description claire des services
- Services et produits renseignés, avec prix si possible
- Photos réelles : façade, atelier, équipe, réparations
- Attributs (accessibilité, paiement, etc.)
- Posts réguliers : offres, actualités, événements
- Questions et réponses
```

## Les facteurs du classement local

Google indique que les résultats locaux reposent principalement sur :

- la **pertinence** : la fiche correspond-elle à la recherche ? (catégories, services, description) ;
- la **distance** : proximité entre l'établissement et l'internaute ou le lieu recherché ;
- la **notoriété** (proéminence) : avis, liens, mentions, présence en ligne.

On ne peut pas changer la distance, mais on peut travailler la pertinence et la notoriété.

## Les avis clients

Les **avis** influencent à la fois le classement local et la décision des clients :

- **demander** des avis aux clients satisfaits (lien court ou QR code au comptoir, email après la réparation) ;
- **répondre** à tous les avis, positifs comme négatifs, de façon personnalisée et professionnelle ;
- ne **jamais** acheter de faux avis, en rédiger soi-même ou offrir une contrepartie conditionnée à un avis positif : c'est interdit par les règles de Google et, en France, les faux avis constituent une **pratique commerciale trompeuse**.

```text
Réponse à un avis négatif :
« Bonjour Julien, merci pour votre retour. Nous sommes désolés que la réparation ait pris plus de temps
qu'annoncé : une pièce était en rupture chez notre fournisseur, et nous aurions dû vous prévenir plus tôt.
Nous avons revu notre façon d'informer les clients. N'hésitez pas à nous appeler pour en parler. Hugo »
```

## La cohérence des informations (NAP)

Le **nom**, l'**adresse** et le **téléphone** (NAP : Name, Address, Phone) doivent être **identiques** partout : site, fiche Google, annuaires, réseaux sociaux, Pages Jaunes, plateformes de réservation. Des informations contradictoires sèment le doute chez les moteurs et les clients.

## La page locale du site

La page « Réparation vélo à Lyon » du site renforce la fiche : adresse, plan, horaires, services, tarifs, photos de l'atelier, avis, accès (transports, stationnement vélos), quartier desservi.

## Les autres plateformes

Selon l'activité, d'autres plateformes comptent : Apple Plans, Bing Places, annuaires spécialisés, plateformes de réservation. Hugo y vérifie la présence et l'exactitude de ses informations.

## À retenir

- Le référencement local est prioritaire pour un commerce de proximité.
- La fiche Google Business Profile complète et à jour est l'élément central.
- Les résultats locaux reposent sur la pertinence, la distance et la notoriété.
- Avis sollicités et traités (jamais de faux avis), informations NAP cohérentes et page locale renforcent la visibilité.

## Exercices

### Exercice 1 — Optimiser une fiche

La fiche d'Hugo s'appelle « Vélo Atelier Lyon – réparation vélo pas cher Lyon 7 », a des horaires non mis à jour pour l'été et seulement trois photos. Proposez des corrections.

```solution-text
1. Renommer la fiche avec le nom réel de l'entreprise, « Vélo Atelier Lyon » : ajouter des mots-clés au
   nom est contraire aux règles et peut entraîner une suspension.
2. Mettre à jour les horaires, y compris les horaires exceptionnels de l'été.
3. Ajouter des photos réelles et récentes : façade, atelier, équipe, réparations, vélos en vente.
4. Compléter catégories, services, prix, description et attributs.
5. Mettre en place une demande d'avis systématique après chaque réparation et répondre à tous les avis.
```
"""

M4_L3 = r"""
## Le SEO et la recherche par IA

Les moteurs de recherche intègrent de plus en plus l'**intelligence artificielle** : réponses générées en haut des résultats (comme les aperçus IA de Google), modes de recherche conversationnels, et assistants d'IA qui recherchent sur le web et citent des sources. Ces évolutions changent la façon dont les internautes trouvent l'information.

## Ce qui change

- Pour certaines questions simples, l'internaute obtient une **réponse directe** sans cliquer : le trafic sur ces requêtes informationnelles peut diminuer.
- Les réponses générées **citent** souvent des sources : être cité apporte visibilité et crédibilité.
- Les recherches deviennent plus **longues** et **conversationnelles** (« Quel atelier à Lyon répare les vélos cargo électriques le samedi ? »).
- Les requêtes **transactionnelles** et **locales** (réserver, acheter, trouver un commerce) continuent de mener vers les sites et les fiches.

## Ce qui ne change pas

Google indique que les bonnes pratiques SEO restent valables pour ses fonctionnalités d'IA : il n'existe pas d'optimisation spéciale obligatoire. Les fondamentaux comptent toujours :

- des pages **explorables et indexables** ;
- des contenus **utiles, originaux et fiables**, fondés sur une expérience réelle ;
- des informations **claires, structurées et exactes** ;
- une **réputation** solide (avis, mentions, liens) ;
- une bonne **expérience** sur la page.

## Les bonnes pratiques renforcées

Hugo adapte ses contenus :

- **répondre clairement** aux questions précises, avec des formulations directes (une question en titre, la réponse juste en dessous) ;
- apporter ce que l'IA ne peut pas inventer : **expérience propre**, données issues de l'atelier, photos, avis, prix réels, informations locales ;
- maintenir des informations **cohérentes** et à jour sur le site, la fiche d'établissement et les annuaires (horaires, services, prix), car les systèmes d'IA s'appuient sur ces sources ;
- soigner la **marque** : une entreprise connue et recommandée est plus souvent citée.

## Mesurer dans ce nouveau contexte

Hugo observe dans la Search Console l'évolution des **impressions** et des **clics** (les impressions issues des fonctionnalités d'IA sont incluses dans les rapports de performance). Il suit aussi les indicateurs **business** (réservations, appels, ventes), plus importants que le trafic brut, et note quand des clients disent avoir trouvé l'atelier via un assistant d'IA.

## Contrôler l'usage de ses contenus

Les éditeurs peuvent indiquer, via le robots.txt, certaines préférences concernant les robots d'IA (par exemple des agents distincts utilisés pour l'entraînement de modèles). Ces options évoluent et ont des conséquences différentes selon les robots : Hugo s'informe auprès des documentations officielles avant de bloquer un robot, pour ne pas réduire involontairement sa visibilité.

## À retenir

- Les réponses générées par l'IA modifient la recherche, surtout pour les questions informationnelles simples.
- Les requêtes locales et transactionnelles continuent de mener vers les sites et les fiches.
- Les fondamentaux SEO restent valables : contenus utiles et fiables, informations claires, réputation.
- On répond clairement aux questions, on apporte de l'expérience propre, on garde des informations cohérentes et on mesure l'impact business.

## Exercices

### Exercice 1 — Adapter un contenu

Hugo constate que son guide « Quelle pression pour les pneus de vélo ? » reçoit beaucoup d'impressions mais moins de clics qu'avant. Que peut-il faire ?

```solution-text
Cette question simple reçoit probablement une réponse directe dans les résultats. Hugo garde une réponse
claire en début de page (pour être cité), mais enrichit le guide avec ce qui donne envie de cliquer et
que l'IA ne peut pas fournir : tableau détaillé par type de vélo et de poids, conseils issus de l'atelier,
vidéo de démonstration, erreurs fréquentes observées. Il ajoute des liens vers le contrôle gratuit de la
pression en boutique et la vente de pompes. Il évalue surtout la page sur les actions qu'elle génère
(visites en boutique, ventes) plutôt que sur le seul trafic.
```
"""

M5_L1 = r"""
## Suivre son positionnement

Le SEO est un travail de long terme : il faut **mesurer** régulièrement les résultats pour savoir ce qui fonctionne et ajuster sa stratégie.

## Les rapports de la Search Console

Le rapport **Performances** de la Search Console fournit pour chaque requête et chaque page :

| Indicateur | Définition |
|---|---|
| **Impressions** | Nombre de fois où une page du site est apparue dans les résultats |
| **Clics** | Nombre de clics vers le site depuis les résultats |
| **CTR** (taux de clic) | Clics / impressions |
| **Position moyenne** | Position moyenne du site dans les résultats pour la requête |

```text
Requête « réparation vélo lyon » – 3 derniers mois
Impressions : 4 800 ; clics : 290 ; CTR : 6 % ; position moyenne : 7,2
```

## Interpréter les données

- **Beaucoup d'impressions, peu de clics** : la page apparaît mais n'attire pas ; améliorer la balise title et la méta-description, ou vérifier si l'intention correspond.
- **Position entre 8 et 20** : des pages « presque » en première page, sur lesquelles une amélioration du contenu et des liens internes peut avoir un effet rapide.
- **Baisse soudaine** : problème technique (pages désindexées), mise à jour de l'algorithme, nouveau concurrent, saisonnalité.

## Les outils de suivi de positions

Des outils spécialisés suivent quotidiennement les positions sur une liste de mots-clés, y compris en **local** (la position varie selon l'endroit d'où l'on cherche). Les positions affichées sont des **indications** : les résultats sont personnalisés et varient selon l'appareil, le lieu et le moment.

## L'analyse du trafic

Un outil d'**analyse d'audience** (Google Analytics ou une alternative respectueuse de la vie privée) mesure ce que font les visiteurs venus de la recherche naturelle :

- nombre de **visites** issues de la recherche organique ;
- pages d'**entrée** les plus visitées ;
- **engagement** (temps passé, pages vues) ;
- **conversions** : réservations, formulaires de contact, appels, ventes.

L'installation de ces outils doit respecter les règles sur les **cookies** et le **consentement** (recommandations de la CNIL).

## Les indicateurs business

Les positions et le trafic ne sont que des moyens. Les vrais indicateurs pour Hugo :

- nombre de **réservations** de réparations depuis le site et la fiche ;
- **appels** depuis la fiche d'établissement ;
- demandes d'**itinéraire** vers l'atelier ;
- **ventes** en ligne d'accessoires issues de la recherche organique.

## Le tableau de bord mensuel

```text
Avril – SEO Vélo Atelier Lyon
Clics organiques (Search Console) : 1 840 (+12 % vs mars)
Requêtes en top 3 : 14 (+3)
Pages de service : 6 sur 8 en première page sur leur requête principale
Fiche Google : 410 appels, 620 itinéraires, 95 clics vers le site
Réservations en ligne issues de la recherche : 62
Actions du mois : optimisation des titles de 5 pages, 2 nouveaux guides, 4 nouveaux avis
```

## À retenir

- La Search Console mesure impressions, clics, CTR et position moyenne par requête et par page.
- On interprète : beaucoup d'impressions et peu de clics, pages proches de la première page, baisses soudaines.
- L'analyse d'audience mesure le comportement et les conversions, dans le respect du consentement.
- Les indicateurs business (réservations, appels, ventes) priment sur les positions.

## Exercices

### Exercice 1 — Trouver des opportunités

Dans la Search Console, Hugo voit : « réparation vélo cargo lyon » – 900 impressions, 9 clics, position moyenne 11. Que conclure et que faire ?

```solution-text
La page est proche de la première page (position 11) mais génère très peu de clics (CTR de 1 %),
probablement parce qu'elle apparaît en deuxième page. C'est une opportunité : enrichir la page dédiée
(ou en créer une si elle n'existe pas) avec des informations précises sur la réparation des vélos cargo
(services, délais, tarifs, photos), améliorer la balise title et la méta-description, ajouter des liens
internes depuis les pages vélo cargo et réparation, et obtenir éventuellement un lien d'une association
de familles à vélo. Puis suivre l'évolution sur deux à trois mois.
```
"""

M5_L2 = r"""
## L'audit SEO

Un **audit SEO** fait le point sur l'état d'un site : technique, contenus, popularité, local. Il permet d'identifier les problèmes et de prioriser les actions.

## La démarche

```text
1. Collecter les données : Search Console, outil d'analyse, exploration du site avec un crawler
   (outil qui parcourt le site comme un robot), PageSpeed Insights, fiche d'établissement
2. Analyser chaque domaine avec une check-list
3. Lister les problèmes avec leur impact estimé
4. Prioriser selon l'impact et l'effort
5. Construire un plan d'action daté avec des responsables
6. Mesurer les résultats et recommencer périodiquement
```

## La check-list technique

- Le site est-il en **HTTPS**, avec une version unique (redirections) ?
- Les pages importantes sont-elles **indexées** ? Y a-t-il des noindex ou des blocages robots.txt involontaires ?
- Le **sitemap** est-il à jour et soumis ?
- Y a-t-il des **erreurs 404** ou des chaînes de redirections ?
- Les **Core Web Vitals** sont-ils bons sur mobile ?
- Y a-t-il des **contenus dupliqués** (URL multiples pour un même contenu) ?

## La check-list contenus

- Chaque page importante a-t-elle une **balise title** unique et pertinente, une **méta-description**, un **H1** ?
- Les pages répondent-elles à une **intention** claire, sans cannibalisation ?
- Y a-t-il des pages **pauvres** ou obsolètes à enrichir, fusionner ou supprimer ?
- Les **images** sont-elles optimisées avec des textes alternatifs ?
- Le **maillage interne** est-il cohérent ? Y a-t-il des pages orphelines ?

## La check-list popularité et local

- Quels sites renvoient vers le site ? Y a-t-il des liens suspects ?
- La **fiche d'établissement** est-elle complète, à jour, avec des avis récents et des réponses ?
- Les informations **NAP** sont-elles cohérentes partout ?

## La priorisation

Hugo classe les actions dans une matrice **impact / effort** :

| Action | Impact | Effort | Priorité |
|---|---|---|---|
| Retirer le noindex de 4 pages de service | Fort | Faible | Immédiate |
| Optimiser les titles des 10 pages principales | Fort | Faible | Haute |
| Compresser les images du site | Moyen | Faible | Haute |
| Créer un cluster « vélo électrique » | Fort | Élevé | Planifiée |
| Refondre la boutique en ligne | Moyen | Très élevé | À étudier |

Les **gains rapides** (fort impact, faible effort) passent en premier.

## La veille

Le SEO évolue : mises à jour des algorithmes, nouvelles fonctionnalités, nouvelles recommandations. Hugo suit les annonces officielles de Google (Google Search Central, blog et documentation) et quelques sources spécialisées fiables, en se méfiant des rumeurs et des promesses de résultats garantis.

## Travailler avec un prestataire

Si Hugo fait appel à une agence ou un consultant, il se méfie des promesses de « première position garantie » (personne ne peut la garantir), demande des **rapports clairs** sur les actions menées et les résultats, garde l'**accès** à ses outils (Search Console, analyse, fiche d'établissement) et refuse les pratiques contraires aux consignes (achat de liens, contenus générés en masse).

## À retenir

- Un audit SEO examine technique, contenus, popularité et local à l'aide d'outils et de check-lists.
- On liste les problèmes, on priorise selon l'impact et l'effort, on planifie et on mesure.
- Les gains rapides passent en premier.
- On fait une veille sur les sources officielles et on choisit des prestataires transparents.

## Exercices

### Exercice 1 — Prioriser un audit

L'audit révèle : (a) la page d'accueil met 6 secondes à charger sur mobile ; (b) 30 fiches produits reprennent la description du fabricant ; (c) les horaires de la fiche Google sont faux ; (d) le blog n'a pas été alimenté depuis un an. Classez ces actions par priorité et justifiez.

```solution-text
1. (c) Corriger les horaires de la fiche Google : effort très faible, impact immédiat sur les clients et
   la confiance.
2. (a) Accélérer la page d'accueil (images, scripts) : impact important sur l'expérience mobile et les
   conversions, effort souvent modéré.
3. (b) Réécrire les descriptions des fiches produits, en commençant par les produits les plus vendus :
   impact réel, effort plus important, à étaler.
4. (d) Relancer le blog avec un plan de contenus utiles (clusters) : important à moyen terme, mais après
   les corrections prioritaires.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez réaliser un **plan SEO sur six mois** pour Vélo Atelier Lyon, pour votre propre site ou pour le site d'une entreprise que vous connaissez. Comptez deux à trois heures.

## Étape 1 : objectifs

- Définissez deux objectifs **business** (réservations, ventes, demandes de devis) et les indicateurs SEO associés.

## Étape 2 : mots-clés

- Construisez un tableau d'au moins **15 mots-clés** : intention, volume estimé, difficulté, page cible.
- Regroupez-les par page.

## Étape 3 : architecture et contenus

- Proposez l'**arborescence** du site.
- Définissez un **cluster** thématique (une page pilier et quatre satellites).
- Rédigez la balise **title**, la **méta-description** et la structure **Hn** de la page de service principale.

## Étape 4 : technique

- Réalisez un mini-audit technique (outils gratuits : Search Console si vous y avez accès, PageSpeed Insights, outil de test des résultats enrichis) et listez trois corrections prioritaires.

## Étape 5 : popularité et local

- Proposez cinq actions de **popularité** légitimes.
- Rédigez la checklist d'optimisation de la **fiche d'établissement** et une procédure de demande et de réponse aux **avis**.

## Étape 6 : plan et mesure

- Construisez le **calendrier** sur six mois (actions, responsables).
- Proposez le **tableau de bord** mensuel.

## À retenir

- Un plan SEO relie objectifs business, mots-clés, architecture, contenus, technique, popularité et local.
- Il est priorisé, planifié et mesuré.
- Le SEO est un travail de long terme qui demande régularité et patience.

## Corrigé indicatif

```solution-text
Un plan réussi contient : des objectifs business mesurables (par exemple +30 % de réservations issues de
la recherche en six mois) ; des mots-clés classés par intention et regroupés par page, avec une majorité
de requêtes locales et de longue traîne accessibles ; une arborescence claire avec pages de service,
cluster thématique et pages utiles ; des titles uniques et attractifs ; trois corrections techniques
prioritaires (indexation, vitesse mobile, redirections) ; des actions de popularité légitimes
(partenariats locaux, presse, contenus de référence) sans achat de liens ; une fiche d'établissement
complète et une procédure d'avis conforme (jamais de faux avis) ; un calendrier réaliste et un tableau
de bord combinant indicateurs SEO (clics, positions) et business (réservations, appels, ventes).
```

Bravo : vous savez construire et piloter une stratégie de référencement naturel durable.
"""

QUIZ_M1 = [
    ("single", "Que désigne le SEO ?", None,
     ["Les annonces payantes", "Le référencement naturel dans les résultats non payants", "Les réseaux sociaux", "L'emailing"], [1],
     "Le SEA concerne les annonces payantes des moteurs de recherche."),
    ("single", "Quelles sont les trois grandes étapes d'un moteur de recherche ?", None,
     ["Écrire, publier, vendre", "Explorer, indexer, classer", "Acheter, cliquer, payer", "Traduire, résumer, afficher"], [1],
     "Une page non explorée ou non indexée ne peut pas apparaître dans les résultats."),
    ("multiple", "Quels sont les piliers du SEO ?", None,
     ["La technique", "Le contenu", "La popularité", "Le prix des produits"], [0, 1, 2],
     "L'expérience utilisateur complète ces piliers."),
    ("single", "Que recommande Google pour les contenus ?", None,
     ["Les écrire pour les robots", "Créer des contenus utiles, fiables et conçus pour les personnes", "Répéter les mots-clés", "Copier les meilleurs sites"], [1],
     "Les pratiques manipulatrices sont contraires à ses consignes."),
    ("single", "« Comment régler ses freins de vélo » relève d'une intention :", None,
     ["Transactionnelle", "Informationnelle", "Navigationnelle", "Locale"], [1],
     "L'internaute veut apprendre : un guide ou un tutoriel est adapté."),
    ("single", "Comment comprendre l'intention perçue par Google pour une requête ?", None,
     ["Deviner", "Observer la première page de résultats", "Demander à un concurrent", "Regarder le nombre de mots"], [1],
     "Le type de pages affichées révèle l'intention dominante."),
    ("single", "Qu'est-ce que la cannibalisation ?", None,
     ["Un piratage", "Plusieurs pages du même site qui visent la même intention et se concurrencent", "Un lien cassé", "Une page lente"], [1],
     "Une page doit viser une intention principale."),
    ("single", "Qu'est-ce que la longue traîne ?", None,
     ["Les mots-clés très généraux", "Les requêtes longues et précises, plus faciles et qui convertissent souvent mieux", "Les pages lentes", "Les liens payants"], [1],
     "Additionnées, ces requêtes représentent une part importante du trafic."),
    ("single", "Comment utiliser les volumes de recherche des outils ?", None,
     ["Comme des chiffres exacts", "Comme des estimations pour comparer", "Les ignorer complètement", "Les publier"], [1],
     "On les recoupe et on les utilise pour prioriser."),
    ("true_false", "Il faut créer une page différente pour chaque variante d'un mot-clé (singulier, pluriel, synonyme).", None,
     ["Vrai", "Faux"], [1],
     "Faux : les moteurs comprennent les synonymes ; on regroupe les variantes autour d'une page."),
]

QUIZ_M2 = [
    ("single", "Quelles qualités doit avoir une balise title ?", None,
     ["Identique sur toutes les pages", "Unique, attractive, avec le mot-clé principal et assez courte", "Très longue", "Sans mot-clé"], [1],
     "Elle sert souvent de titre cliquable dans les résultats."),
    ("single", "Quel est le rôle principal de la méta-description ?", None,
     ["Un facteur de classement direct majeur", "Influencer le taux de clic dans les résultats", "Remplacer le contenu", "Bloquer les robots"], [1],
     "Google peut aussi choisir d'afficher un autre extrait de la page."),
    ("single", "Combien de H1 recommander par page ?", None,
     ["Aucun", "Un seul, qui résume le sujet", "Dix", "Autant que de paragraphes"], [1],
     "Une structure de titres claire aide lecteurs et moteurs."),
    ("single", "Que faire quand on change l'URL d'une page ?", None,
     ["Rien", "Mettre en place une redirection 301", "Supprimer l'ancienne page sans redirection", "Ajouter un noindex"], [1],
     "La redirection préserve le trafic et les liens acquis."),
    ("single", "À quoi sert le texte alternatif d'une image ?", None,
     ["À la décorer", "À décrire l'image pour l'accessibilité et la compréhension par les moteurs", "À l'agrandir", "À la masquer"], [1],
     "Les images doivent aussi être compressées."),
    ("multiple", "Que recouvre la notion E-E-A-T ?", None,
     ["Expérience", "Expertise", "Fiabilité", "Extravagance"], [0, 1, 2],
     "L'autorité complète ces critères des consignes d'évaluation de Google."),
    ("single", "Comment Google considère-t-il le contenu créé avec l'aide de l'IA ?", None,
     ["Toujours pénalisé", "Évalué sur sa qualité et son utilité ; la production en masse sans valeur est contraire aux règles", "Toujours favorisé", "Interdit"], [1],
     "Chaque contenu doit être relu, vérifié et enrichi."),
    ("single", "Qu'est-ce qu'une page pilier ?", None,
     ["Une page d'erreur", "Une page qui traite un sujet large et renvoie vers des pages satellites", "Une page publicitaire", "Le pied de page"], [1],
     "Les clusters montrent la profondeur de l'expertise."),
    ("single", "Qu'est-ce qu'une page orpheline ?", None,
     ["Une page sans image", "Une page qui ne reçoit aucun lien interne", "Une page en anglais", "Une page très visitée"], [1],
     "Elle est difficile à découvrir pour les visiteurs et les moteurs."),
    ("true_false", "Des pages locales identiques où seul le nom de la ville change sont considérées comme de bonne qualité.", None,
     ["Vrai", "Faux"], [1],
     "Faux : les pages locales doivent apporter un contenu réellement spécifique."),
]

QUIZ_M3 = [
    ("single", "Quel outil gratuit est indispensable pour suivre l'indexation et les requêtes ?", None,
     ["Un tableur", "La Google Search Console", "Un logiciel de retouche", "Une messagerie"], [1],
     "Elle signale aussi les problèmes techniques et de sécurité."),
    ("single", "Que fait le fichier robots.txt ?", None,
     ["Il indexe les pages", "Il indique aux robots les zones à ne pas explorer", "Il accélère le site", "Il crée des liens"], [1],
     "Pour exclure une page de l'index, on utilise la balise noindex."),
    ("single", "À quoi sert la balise canonical ?", None,
     ["À bloquer une page", "À indiquer l'URL de référence en cas de contenus similaires", "À ajouter une image", "À traduire la page"], [1],
     "Elle aide à gérer les contenus dupliqués."),
    ("single", "Que signifie le code HTTP 404 ?", None,
     ["Redirection permanente", "Page introuvable", "Succès", "Erreur du serveur"], [1],
     "On corrige les liens internes ou on redirige vers une page équivalente."),
    ("single", "Quelle version des pages Google utilise-t-il principalement pour l'indexation ?", None,
     ["La version ordinateur", "La version mobile", "La version imprimée", "La version PDF"], [1],
     "Le site doit offrir le même contenu sur mobile, en responsive."),
    ("single", "Que mesure le LCP ?", None,
     ["La stabilité visuelle", "Le temps d'affichage du plus grand élément visible", "Le nombre de liens", "La réactivité aux clics"], [1],
     "Un LCP de 2,5 secondes ou moins est considéré comme bon."),
    ("single", "Que mesure le CLS ?", None,
     ["La vitesse du serveur", "La stabilité visuelle pendant le chargement", "Le taux de clic", "Le nombre de pages"], [1],
     "Des éléments qui bougent pendant le chargement dégradent l'expérience."),
    ("multiple", "Comment améliorer la vitesse d'un site ?", None,
     ["Compresser les images", "Supprimer les scripts inutiles", "Activer le cache", "Ajouter des vidéos lourdes en lecture automatique"], [0, 1, 2],
     "Un bon hébergement et un CDN aident aussi."),
    ("single", "Que sont les données structurées ?", None,
     ["Des mots-clés cachés", "Un code standardisé (Schema.org) qui décrit le contenu de la page", "Un fichier de mots de passe", "Des liens payants"], [1],
     "Elles peuvent permettre des résultats enrichis."),
    ("true_false", "Les données structurées peuvent indiquer des avis ou des prix qui ne figurent pas sur la page.", None,
     ["Vrai", "Faux"], [1],
     "Faux : elles doivent correspondre au contenu visible, sinon une action manuelle est possible."),
]

QUIZ_M4 = [
    ("single", "Qu'est-ce qu'un bon lien entrant ?", None,
     ["Un lien acheté en masse", "Un lien pertinent, issu d'un site fiable, dans un contenu", "Un lien caché", "Un lien depuis un site sans rapport"], [1],
     "La qualité compte bien plus que la quantité."),
    ("single", "Que risque-t-on en achetant des liens pour manipuler le classement ?", None,
     ["Rien", "Une baisse de visibilité ou une action manuelle", "Une première position garantie", "Une réduction d'impôt"], [1],
     "C'est contraire aux consignes de Google."),
    ("single", "Quel attribut pour un lien sponsorisé ?", None,
     ["rel=\"friend\"", "rel=\"sponsored\"", "rel=\"seo\"", "Aucun"], [1],
     "Les liens dans les contenus d'utilisateurs portent rel=\"ugc\"."),
    ("multiple", "Quelles sont des sources de liens légitimes pour un commerce local ?", None,
     ["Partenaires et associations locales", "Presse locale", "Contenus de référence", "Réseaux de sites créés pour faire des liens"], [0, 1, 2],
     "Les réseaux artificiels sont contraires aux consignes."),
    ("single", "Quel est l'élément central du référencement local ?", None,
     ["Le logo", "La fiche Google Business Profile", "Le nombre de pages du site", "La couleur du site"], [1],
     "Elle s'affiche dans la recherche et dans Google Maps."),
    ("single", "Sur quels critères reposent principalement les résultats locaux ?", None,
     ["Prix, couleur, âge", "Pertinence, distance, notoriété", "Taille de l'entreprise uniquement", "Nombre de salariés"], [1],
     "On travaille la pertinence et la notoriété ; la distance ne se change pas."),
    ("single", "Peut-on ajouter des mots-clés au nom de sa fiche d'établissement ?", None,
     ["Oui, c'est recommandé", "Non, c'est contraire aux règles et peut entraîner une suspension", "Seulement le week-end", "Seulement avec un abonnement"], [1],
     "La fiche doit porter le nom réel de l'entreprise."),
    ("single", "Que signifie NAP ?", None,
     ["Nom, adresse, téléphone", "Nombre d'avis positifs", "Nouvelle annonce payante", "Navigation, accessibilité, performance"], [0],
     "Ces informations doivent être identiques partout en ligne."),
    ("single", "Que faire face aux avis clients ?", None,
     ["Acheter des avis positifs", "Les solliciter honnêtement et répondre à tous", "Supprimer les négatifs", "Rédiger soi-même des avis"], [1],
     "Les faux avis sont interdits et constituent une pratique commerciale trompeuse en France."),
    ("single", "Que recommande Google pour apparaître dans ses fonctionnalités d'IA ?", None,
     ["Une optimisation secrète obligatoire", "Appliquer les bonnes pratiques SEO habituelles", "Bloquer tous les robots", "Acheter des mentions"], [1],
     "Contenus utiles, informations claires et réputation restent les fondamentaux."),
]

QUIZ_M5 = [
    ("single", "Que mesure le CTR dans la Search Console ?", None,
     ["La vitesse", "Le rapport entre clics et impressions", "Le nombre de liens", "La position"], [1],
     "Un CTR faible peut révéler un title ou une méta-description peu attractifs."),
    ("single", "Une page en position moyenne 11 représente :", None,
     ["Un échec définitif", "Une opportunité proche de la première page", "Une page non indexée", "Une erreur technique"], [1],
     "Améliorer contenu et liens internes peut avoir un effet rapide."),
    ("single", "Que vérifier en cas de baisse soudaine de trafic ?", None,
     ["Rien", "Problèmes techniques, mises à jour, concurrence, saisonnalité", "Uniquement la couleur du site", "Le nombre d'employés"], [1],
     "La Search Console aide à repérer une désindexation ou une action manuelle."),
    ("single", "Quels sont les indicateurs les plus importants pour un commerce ?", None,
     ["Les positions uniquement", "Les indicateurs business : réservations, appels, ventes", "Le nombre de pages", "Le nombre de mots"], [1],
     "Les positions et le trafic ne sont que des moyens."),
    ("single", "Que faut-il respecter en installant un outil d'analyse d'audience ?", None,
     ["Rien", "Les règles sur les cookies et le consentement", "Le nombre de visiteurs", "La couleur des graphiques"], [1],
     "La CNIL publie des recommandations à ce sujet."),
    ("single", "Comment prioriser les actions d'un audit SEO ?", None,
     ["Au hasard", "Selon l'impact et l'effort, gains rapides d'abord", "Par ordre alphabétique", "Les plus coûteuses d'abord"], [1],
     "La matrice impact / effort aide à planifier."),
    ("multiple", "Que contient une check-list technique d'audit ?", None,
     ["HTTPS et redirections", "Indexation et sitemap", "Core Web Vitals", "Le prix des concurrents"], [0, 1, 2],
     "Les erreurs 404 et les contenus dupliqués en font aussi partie."),
    ("single", "Qu'est-ce qu'un crawler ?", None,
     ["Un concurrent", "Un outil qui parcourt le site comme un robot pour l'analyser", "Un type de lien", "Une publicité"], [1],
     "Il révèle erreurs, redirections et balises manquantes."),
    ("single", "Que penser d'un prestataire qui garantit la première position ?", None,
     ["C'est un gage de sérieux", "Il faut s'en méfier : personne ne peut la garantir", "C'est obligatoire", "C'est gratuit"], [1],
     "On exige des rapports clairs et des pratiques conformes."),
    ("true_false", "Le SEO produit généralement des résultats progressifs, sur plusieurs mois.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : c'est un travail de long terme qui demande régularité et patience."),
]

MODULES = [
    {"position": 1, "title": "Comprendre la recherche", "status": "published",
     "description": "Fonctionnement des moteurs, intention de recherche et mots-clés.",
     "lessons": [
         ("moteurs", "Qu'est-ce que le SEO ?", "Exploration, indexation, classement.", M1_L1, 30),
         ("intention", "L'intention de recherche", "Types d'intention, parcours, questions.", M1_L2, 30),
         ("mots-cles", "La recherche de mots-clés", "Idées, critères, longue traîne.", M1_L3, 35),
     ], "quiz": ("Quiz — Comprendre la recherche", QUIZ_M1)},
    {"position": 2, "title": "Contenus et pages", "status": "published",
     "description": "Optimisation on-page, contenus utiles et architecture.",
     "lessons": [
         ("on-page", "Optimiser une page", "Title, méta-description, Hn, images, liens.", M2_L1, 35),
         ("contenus", "Créer des contenus utiles", "E-E-A-T, structure, mise à jour, IA.", M2_L2, 30),
         ("architecture", "L'architecture du site", "Clusters, maillage, pages locales.", M2_L3, 30),
     ], "quiz": ("Quiz — Contenus et pages", QUIZ_M2)},
    {"position": 3, "title": "SEO technique", "status": "published",
     "description": "Indexation, performance, mobile et données structurées.",
     "lessons": [
         ("technique", "Les bases techniques", "Search Console, robots.txt, redirections.", M3_L1, 35),
         ("performance", "Performance et mobile", "Core Web Vitals, vitesse, accessibilité.", M3_L2, 30),
         ("donnees-structurees", "Les données structurées", "Schema.org, JSON-LD, règles.", M3_L3, 30),
     ], "quiz": ("Quiz — SEO technique", QUIZ_M3)},
    {"position": 4, "title": "Popularité et local", "status": "published",
     "description": "Liens, référencement local et recherche par IA.",
     "lessons": [
         ("liens", "La popularité et les liens", "Bons liens, pratiques interdites.", M4_L1, 30),
         ("local", "Le référencement local", "Fiche d'établissement, avis, NAP.", M4_L2, 35),
         ("ia", "SEO et recherche par IA", "Ce qui change, ce qui reste.", M4_L3, 30),
     ], "quiz": ("Quiz — Popularité et local", QUIZ_M4)},
    {"position": 5, "title": "Mesurer et piloter", "status": "published",
     "description": "Suivi, audit et mini-projet.",
     "lessons": [
         ("suivi", "Suivre son positionnement", "Search Console, analyse, indicateurs.", M5_L1, 30),
         ("audit", "L'audit SEO", "Check-lists, priorisation, veille.", M5_L2, 30),
         ("mini-projet", "Mini-projet : votre plan SEO", "Six mois de référencement.", M5_L3, 50),
     ], "quiz": ("Quiz — Mesurer et piloter", QUIZ_M5)},
]
