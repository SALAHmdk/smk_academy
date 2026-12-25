"""Contenu de la formation « Lancer une boutique en ligne » (SMK Academy).

Fil rouge : Inès, céramiste à Marseille, crée « Terre d'Inès », une boutique en ligne de vaisselle
artisanale (bols, tasses, assiettes). Elle part de zéro : offre, plateforme, catalogue, paiement,
livraison, premières ventes. Les règles juridiques et fiscales évoluent : la formation renvoie vers
service-public.fr, economie.gouv.fr (DGCCRF) et la CNIL.
`scripts/build_seed.py --content e_commerce --json` produit content/build/e-commerce.json.
"""

COURSE = {
    "slug": "e-commerce",
    "title": "Lancer une boutique en ligne",
    "subtitle": "Du produit à la première vente.",
    "description": (
        "Lancez votre boutique en ligne étape par étape : valider son offre, choisir sa plateforme, "
        "construire un catalogue attractif, rédiger des fiches produits qui convertissent, encaisser les "
        "paiements, organiser la livraison et les retours, respecter les obligations légales, attirer ses "
        "premiers clients et piloter ses ventes. Vous suivez Inès, céramiste qui crée sa boutique. Chaque "
        "leçon propose des exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Marketing digital",
    "category_slug": "marketing-digital",
    "topic": "E-commerce",
    "cover_label": "Shop",
    "level": "debutant",
    "duration_minutes": 480,
    "objectives": [
        "Valider son offre et choisir sa plateforme e-commerce",
        "Construire un catalogue et des fiches produits efficaces",
        "Gérer paiements, livraisons et retours",
        "Respecter les obligations légales de la vente en ligne",
        "Générer ses premières ventes et piloter sa boutique",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 77,
}

M1_L1 = r"""
## Le e-commerce aujourd'hui

Le **commerce en ligne** (e-commerce) permet de vendre des produits ou des services sur Internet, à des clients de toute la France ou du monde, 24 heures sur 24. Pour une artisane comme Inès, c'est l'occasion de toucher bien plus de clients que ceux qui passent dans son atelier.

## Les modèles de vente en ligne

| Modèle | Principe | Exemple |
|---|---|---|
| **Boutique en propre** | Son propre site de vente | Terre d'Inès sur une plateforme e-commerce |
| **Place de marché** | Vendre sur une plateforme qui rassemble de nombreux vendeurs | Plateformes généralistes ou spécialisées dans l'artisanat |
| **Réseaux sociaux** | Vendre via les fonctionnalités boutique des réseaux | Boutique Instagram |
| **Dropshipping** | Vendre des produits expédiés directement par un fournisseur, sans stock | Peu adapté à l'artisanat, marges faibles, contrôle qualité difficile |
| **Abonnement** | Livraisons régulières | Box mensuelle |

Inès combine une **boutique en propre** (son image, ses marges, ses clients) et une **place de marché spécialisée** dans l'artisanat pour gagner en visibilité au démarrage.

## Les avantages et les défis

**Avantages** : accès à un large marché, ouverture permanente, coûts de démarrage limités par rapport à une boutique physique, données sur les clients.

**Défis** :

- **attirer** des visiteurs : un site sans trafic ne vend pas ;
- **convaincre** sans que le client puisse toucher le produit ;
- **gérer la logistique** : emballage, expédition, retours (la vaisselle est fragile) ;
- **respecter** de nombreuses obligations légales ;
- **la concurrence** : de grandes plateformes et des milliers de boutiques.

## Les métiers du e-commerce

Lancer une boutique, c'est cumuler plusieurs rôles : créer le produit, photographier, rédiger, gérer le site, faire du marketing, préparer les commandes, répondre aux clients, tenir la comptabilité. Inès identifie ce qu'elle fera elle-même et ce qu'elle pourra déléguer plus tard (photos professionnelles, comptabilité).

## Le statut et les démarches

Vendre en ligne de façon régulière est une **activité professionnelle** : il faut un statut (micro-entreprise, entreprise individuelle ou société), s'immatriculer et déclarer ses revenus. Les sites **entreprendre.service-public.fr** et **bpifrance-creation.fr** détaillent les démarches. Inès crée une micro-entreprise artisanale.

## Les étapes du lancement

```text
1. Valider l'offre et le positionnement
2. Choisir sa plateforme
3. Construire le catalogue et les fiches produits
4. Configurer paiement, livraison et retours
5. Mettre en conformité (mentions, CGV, données personnelles)
6. Lancer et attirer les premiers clients
7. Mesurer, améliorer, fidéliser
```

## À retenir

- Le e-commerce permet de vendre à un large public, en permanence.
- Boutique en propre, place de marché, réseaux sociaux, dropshipping, abonnement : plusieurs modèles se combinent.
- Les principaux défis : attirer, convaincre, la logistique, la conformité et la concurrence.
- Vendre régulièrement en ligne est une activité professionnelle qui nécessite un statut.

## Exercices

### Exercice 1 — Choisir ses canaux

Un torréfacteur artisanal veut vendre ses cafés en ligne. Proposez une combinaison de canaux et justifiez.

```solution-text
Une boutique en propre pour maîtriser l'image, les marges et la relation client, avec une offre
d'abonnement (livraison mensuelle) adaptée à un produit de consommation régulière. En complément, une
présence sur une place de marché spécialisée dans l'épicerie fine pour la visibilité au démarrage, et
les réseaux sociaux pour raconter l'origine des cafés et la torréfaction. Le dropshipping est peu adapté :
la valeur repose sur la fraîcheur et le savoir-faire du torréfacteur.
```
"""

M1_L2 = r"""
## Valider son offre

Avant d'investir du temps et de l'argent dans une boutique, il faut vérifier qu'il existe une **demande** pour ses produits, à un prix qui permet de gagner sa vie.

## La cible et le positionnement

Inès définit :

- sa **cible** : des personnes de 28 à 55 ans, sensibles à l'artisanat, à la décoration et aux objets durables, qui achètent pour elles ou pour offrir ;
- son **positionnement** : vaisselle artisanale colorée, fabriquée à la main à Marseille, utilisable au quotidien (lave-vaisselle), prix accessibles pour de l'artisanat ;
- sa **proposition de valeur** :

```text
« Une vaisselle artisanale colorée, tournée à la main à Marseille, pensée pour le quotidien. »
```

## L'étude de la concurrence

Inès étudie une dizaine de boutiques de céramique en ligne : prix, gammes, photos, frais de livraison, délais, avis clients, réseaux sociaux. Elle identifie ce qui la distingue (couleurs méditerranéennes, compatibilité lave-vaisselle, pièces assorties) et les attentes des clients (photos du produit en situation, emballage soigné).

## Tester la demande

Plusieurs méthodes peu coûteuses :

- **vendre** sur des marchés de créateurs et observer les produits qui partent ;
- publier ses créations sur les **réseaux sociaux** et mesurer l'intérêt (questions, messages, demandes de prix) ;
- ouvrir une **précommande** pour une collection ;
- démarrer sur une **place de marché** avant de créer son site.

Les tasses colorées et les bols à ramen sont les plus demandés : ils deviennent le cœur de la première collection.

## Fixer ses prix

Le prix doit couvrir tous les coûts et dégager une marge :

```text
Bol à ramen
Matières (argile, émail) et cuisson (électricité du four) : 6,50 €
Temps de fabrication : 1 h 15 à 20 € de l'heure : 25 €
Emballage : 2 €
Frais de la plateforme et de paiement (environ 5 % du prix) : 2,25 €
Coût total : 35,75 €
Prix de vente : 45 € TTC (Inès est en franchise de TVA)
Marge : environ 9 €
```

Inès compare avec les prix du marché : son prix est cohérent pour de la céramique artisanale. Elle n'oublie pas sa **rémunération** : sous-évaluer son temps est l'erreur la plus fréquente des créateurs.

## La rentabilité globale

Inès estime ses ventes mensuelles et ses charges fixes (abonnement à la plateforme, photos, publicité, cotisations sociales) pour vérifier que l'activité peut être viable. Elle se fixe un objectif réaliste pour la première année.

## À retenir

- On valide la demande avant d'investir : cible, positionnement, proposition de valeur.
- L'étude de la concurrence révèle les prix, les attentes des clients et les opportunités de différenciation.
- Marchés, réseaux sociaux, précommandes et places de marché permettent de tester à faible coût.
- Le prix couvre matières, temps, emballage et frais, avec une marge ; on ne sous-évalue pas son temps.

## Exercices

### Exercice 1 — Calculer un prix

Une créatrice de bijoux fabrique un collier : matières 8 €, temps 40 minutes à 18 € de l'heure, emballage 1,50 €, frais de plateforme et de paiement estimés à 3 €. Elle veut une marge d'environ 10 €. Quel prix proposer ?

```solution-text
Temps : 40 minutes = 2/3 d'heure x 18 € = 12 €.
Coût total = 8 + 12 + 1,50 + 3 = 24,50 €.
Prix avec marge de 10 € ≈ 34,50 €, arrondi par exemple à 35 € (si elle est en franchise de TVA ; sinon,
il faut ajouter la TVA). Elle vérifie ensuite que ce prix est cohérent avec ceux du marché.
```
"""

M1_L3 = r"""
## Choisir sa plateforme

Pour créer sa boutique en propre, Inès doit choisir une **solution e-commerce**. Le choix dépend de son budget, de ses compétences techniques, de la taille de son catalogue et de ses ambitions.

## Les grandes familles de solutions

| Type | Exemples | Avantages | Inconvénients |
|---|---|---|---|
| **Solution hébergée (SaaS)** | Shopify, Wix, Squarespace et d'autres | Simple, rapide, hébergement et sécurité inclus, thèmes et applications | Abonnement mensuel, commissions éventuelles, dépendance à la plateforme |
| **Solution open source** | WooCommerce (WordPress), PrestaShop | Grande liberté, nombreuses extensions | Hébergement, mises à jour et sécurité à gérer, compétences techniques |
| **Place de marché** | Plateformes généralistes ou d'artisanat | Trafic existant, démarrage immédiat | Commissions, concurrence directe, peu de contrôle sur l'image et la relation client |
| **Solution sur mesure** | Développement spécifique | Totalement adaptée | Coûteuse, réservée aux projets importants |

## Les critères de choix

- **Coût total** : abonnement, commissions sur les ventes, frais de paiement, thème, applications payantes, hébergement.
- **Facilité** d'utilisation sans compétences techniques.
- **Fonctionnalités** : variantes de produits, gestion des stocks, codes promotionnels, modes de livraison, multilingue.
- **Paiement** : solutions proposées et frais.
- **Design** : thèmes adaptés mobile, personnalisation.
- **SEO** : contrôle des titres, des URL, des descriptions.
- **Évolutivité** : la solution suivra-t-elle la croissance ?
- **Assistance** en français.
- **Données** : possibilité d'exporter ses produits et ses clients en cas de changement de solution.

## Le choix d'Inès

Inès n'a pas de compétences techniques et veut se concentrer sur la céramique : elle choisit une **solution hébergée**. Elle teste deux plateformes pendant leur période d'essai, compare les coûts pour 30 ventes par mois et choisit celle dont les thèmes mettent le mieux en valeur les photos.

```text
Comparaison pour 30 ventes de 45 € par mois (chiffres d'exemple, à vérifier sur les grilles tarifaires)
Plateforme A : abonnement 29 € + frais de paiement environ 2 % → environ 56 € par mois
Plateforme B : abonnement 20 € + commission 2 % + frais de paiement environ 2 % → environ 74 € par mois
```

## Le nom de domaine

Inès achète un **nom de domaine** à son nom de marque (terredines.fr), plus professionnel qu'une adresse fournie par la plateforme. Elle vérifie qu'il n'enfreint pas une marque existante et envisage de **déposer sa marque** auprès de l'INPI pour la protéger.

## L'identité de la boutique

- Un **logo** simple et lisible.
- Une **palette** de couleurs et des polices cohérentes avec ses créations.
- Un **thème** adapté au mobile (la majorité des visites e-commerce se font sur smartphone), qui met les photos en valeur.
- Une page **« À propos »** qui raconte son histoire et son atelier : un atout majeur pour l'artisanat.

## À retenir

- Solutions hébergées, open source, places de marché ou sur mesure : chacune a ses avantages et ses contraintes.
- On choisit selon le coût total, la facilité, les fonctionnalités, le paiement, le design, le SEO, l'évolutivité et la portabilité des données.
- Un nom de domaine à son nom de marque renforce le professionnalisme ; on vérifie les droits de marque.
- L'identité visuelle et l'histoire de la marque différencient la boutique.

## Exercices

### Exercice 1 — Recommander une solution

Un passionné d'informatique veut vendre 2 000 pièces détachées de vélos anciens, avec de nombreuses caractéristiques techniques et un budget serré. Quelle famille de solution lui conseiller ?

```solution-text
Une solution open source (par exemple WooCommerce ou PrestaShop) peut convenir : il a les compétences
techniques pour gérer l'hébergement, les mises à jour et la sécurité, la solution gère bien de grands
catalogues avec de nombreuses caractéristiques, et le coût d'abonnement est faible. Il doit toutefois
prévoir le coût de l'hébergement, des extensions éventuelles et le temps de maintenance. Une place de
marché spécialisée peut compléter pour la visibilité.
```
"""

M2_L1 = r"""
## Construire son catalogue

Le **catalogue** est l'ensemble des produits proposés. Il doit être **clair**, **organisé** et facile à parcourir pour que le client trouve rapidement ce qu'il cherche.

## Organiser les catégories

Inès organise sa boutique selon la façon dont ses clients **cherchent** :

```text
Boutique
├── Bols (bols à ramen, bols à céréales, petits bols)
├── Tasses et mugs
├── Assiettes (plates, creuses, à dessert)
├── Services complets
├── Idées cadeaux (moins de 30 €, coffrets)
└── Collections (Calanques, Soleil, Nuit marine)
```

Un même produit peut apparaître dans plusieurs catégories (un bol de la collection Calanques apparaît dans « Bols » et « Collections »).

## Les variantes

Un produit peut exister en plusieurs **variantes** (couleur, taille). Plutôt que de créer un produit par couleur, Inès crée un produit « Tasse Soleil » avec des variantes de couleur, chacune avec sa photo et son stock.

## La gestion des stocks

Pour des pièces artisanales produites en petites séries :

- Inès renseigne le **stock exact** de chaque variante ;
- elle active l'affichage « **plus que 2 en stock** » quand c'est vrai (jamais de fausse rareté, qui serait une pratique commerciale trompeuse) ;
- pour les pièces sur commande, elle indique clairement le **délai de fabrication** avant expédition ;
- elle synchronise ses stocks si elle vend aussi sur une place de marché ou sur les marchés de créateurs, pour éviter de vendre une pièce déjà partie.

## Les pièces uniques

Chaque pièce artisanale présente de légères **variations** (émail, forme). Inès l'indique clairement dans ses fiches (« Chaque pièce est unique : de légères variations font son charme ») et précise si la photo montre exactement la pièce vendue ou un modèle représentatif.

## La largeur de l'offre au démarrage

Mieux vaut **peu de produits bien présentés** qu'un catalogue immense mal photographié. Inès démarre avec 25 produits, avec des photos et des descriptions soignées, puis enrichit le catalogue au fil des collections.

## Les collections et les nouveautés

Des **collections** saisonnières ou thématiques donnent envie de revenir et créent des occasions de communication (lancement, précommande). Inès planifie deux collections par an et des éditions limitées.

## La navigation

- Un **menu** clair avec peu d'entrées principales.
- Une **recherche** interne efficace.
- Des **filtres** utiles (couleur, prix, type).
- Des produits **associés** (« Complétez votre service avec… »).

## À retenir

- Le catalogue s'organise selon la façon dont les clients cherchent ; un produit peut figurer dans plusieurs catégories.
- Les variantes regroupent couleurs et tailles ; le stock est exact et la rareté jamais inventée.
- Les variations des pièces artisanales et les délais de fabrication sont clairement indiqués.
- Peu de produits bien présentés au départ, des collections régulières et une navigation simple.

## Exercices

### Exercice 1 — Organiser un catalogue

Proposez les catégories principales d'une boutique en ligne de cosmétiques naturels faits main (savons, shampoings solides, baumes, coffrets).

```solution-text
Catégories : Visage, Corps (savons, baumes), Cheveux (shampoings et après-shampoings solides), Coffrets et
idées cadeaux, Accessoires (porte-savons, pochettes). Filtres utiles : type de peau, parfum, sans huile
essentielle, prix. Collections saisonnières possibles (coffrets de Noël, été). Chaque catégorie avec un
texte d'introduction utile, et des produits associés (shampoing + porte-savon).
```
"""

M2_L2 = r"""
## Rédiger des fiches produits qui convertissent

La **fiche produit** remplace le vendeur et la possibilité de toucher l'objet. Elle doit donner envie d'acheter et répondre à toutes les questions du client.

## Les éléments d'une fiche produit

```text
1. Titre clair : « Bol à ramen artisanal – collection Calanques – bleu »
2. Prix TTC et frais de livraison indiqués ou accessibles facilement
3. Photos de qualité (plusieurs angles, en situation, détail, échelle)
4. Description : bénéfices et histoire
5. Caractéristiques : dimensions, contenance, poids, matière, entretien
6. Disponibilité et délai d'expédition
7. Bouton « Ajouter au panier » visible
8. Avis clients
9. Informations rassurantes : livraison, retours, paiement sécurisé
10. Produits associés
```

## La description : bénéfices et émotions

Une bonne description ne se limite pas aux caractéristiques : elle parle des **bénéfices** et fait **imaginer** l'usage.

```text
Caractéristique seule : « Bol en grès émaillé, 16 cm, 900 ml. »

Description complète :
« Grand et généreux, ce bol à ramen accueille vos soupes, poke bowls et salades composées.
Tourné à la main dans mon atelier marseillais, il porte un émail bleu profond inspiré des Calanques,
qui change subtilement de nuance selon la lumière.
Pensé pour le quotidien : il passe au lave-vaisselle et au micro-ondes.
Chaque pièce est unique : de légères variations d'émail font son charme. »
```

## Les caractéristiques précises

Le client a besoin d'informations concrètes : **dimensions** (diamètre, hauteur), **contenance**, **poids**, **matière**, **compatibilité** (lave-vaisselle, micro-ondes, four), **entretien**, **origine**. Un client qui reçoit un bol plus petit qu'il ne l'imaginait le retournera.

## Les informations obligatoires

Le Code de la consommation impose notamment d'informer clairement le consommateur, avant l'achat, des **caractéristiques essentielles** du produit, de son **prix TTC**, des **frais de livraison**, des **délais de livraison** et des conditions de garantie et de rétractation. Certains produits ont des obligations spécifiques (cosmétiques, jouets, alimentaire, textile). Pour la vaisselle, les matériaux destinés au contact alimentaire doivent respecter la réglementation applicable : Inès vérifie que ses émaux conviennent à cet usage.

## Le ton

Inès écrit comme elle parle à ses clients sur les marchés : chaleureuse, sincère, à la première personne. Ce ton cohérent sur toute la boutique renforce son image d'artisane.

## Le SEO de la fiche

- Un **titre** qui contient les mots recherchés (« bol à ramen artisanal »).
- Une description **originale** (jamais copiée).
- Des textes **alternatifs** pour les images.
- Une **URL** lisible.

## Les avis clients

Les **avis** rassurent fortement. Inès invite ses clients à laisser un avis après réception. Elle publie tous les avis authentiques, y compris les moins bons, et y répond. En France, les règles sur les avis en ligne imposent notamment d'indiquer s'ils sont vérifiés et comment ils sont contrôlés ; les faux avis sont interdits.

## À retenir

- La fiche produit remplace le vendeur : titre, prix, photos, description, caractéristiques, disponibilité, avis.
- La description associe bénéfices, usage et histoire, en plus des caractéristiques.
- Les caractéristiques précises et les informations obligatoires évitent déceptions et retours.
- Un ton cohérent, un SEO soigné et des avis authentiques renforcent la confiance.

## Exercices

### Exercice 1 — Améliorer une fiche

Réécrivez cette description : « Tasse en céramique. Jolie couleur. 250 ml. »

```solution-text
« Pour votre café du matin ou votre thé de l'après-midi, cette tasse tient chaleureusement dans la main.
Tournée à la main dans mon atelier de Marseille, elle est recouverte d'un émail jaune soleil qui apporte
de la lumière à votre table.
Contenance : 250 ml – Hauteur : 9 cm – Diamètre : 8 cm – Grès émaillé.
Compatible lave-vaisselle et micro-ondes.
Pièce unique : l'émail varie légèrement d'une tasse à l'autre. »
```
"""

M2_L3 = r"""
## Des photos qui font vendre

En ligne, la photo est **le premier argument de vente** : le client ne peut ni toucher ni voir l'objet en vrai. Des photos de qualité augmentent la confiance et réduisent les retours.

## Les types de photos

| Type | Rôle | Exemple pour Inès |
|---|---|---|
| **Fond neutre** | Montrer clairement le produit | Le bol sur fond blanc ou beige uni |
| **En situation** | Faire imaginer l'usage | Le bol rempli de ramen sur une table dressée |
| **Détail** | Montrer la qualité et la texture | Gros plan sur l'émail et la trace du tour |
| **Échelle** | Donner une idée de la taille | Le bol tenu dans les mains ou à côté d'une cuillère |
| **Variantes** | Montrer chaque couleur | Une photo par couleur |
| **Coulisses** | Raconter la fabrication | Inès au tour, dans l'atelier |

## Photographier avec un smartphone

Inès réalise ses photos elle-même avec un smartphone récent :

- **lumière naturelle** douce, près d'une fenêtre, sans soleil direct (un voilage diffuse la lumière) ;
- un **réflecteur** (carton blanc) pour déboucher les ombres ;
- un **fond** simple et cohérent ;
- le téléphone **stable** (trépied) ;
- une **composition** soignée, des accessoires sobres qui ne volent pas la vedette ;
- plusieurs **angles** : face, dessus, trois-quarts, intérieur.

## La fidélité des couleurs

Pour de la céramique, la **couleur** est essentielle. Inès évite les filtres qui modifient les teintes, vérifie que la photo correspond à la réalité et le précise : « Les couleurs peuvent légèrement varier selon votre écran. » Une couleur trompeuse entraîne des retours et des avis négatifs.

## La cohérence visuelle

Toutes les photos de la boutique suivent le même **style** : même fond, même lumière, même format (carré par exemple), même retouche. Le catalogue paraît ainsi professionnel et harmonieux.

## L'optimisation technique

- Des images **compressées** et redimensionnées (la plupart des plateformes le font en partie automatiquement) pour un chargement rapide sur mobile.
- Des **noms de fichiers** descriptifs et des **textes alternatifs** (« Bol à ramen bleu en grès tourné à la main »).
- Un format permettant le **zoom**.

## La vidéo

Une courte **vidéo** (le produit qu'on tourne entre les mains, la fabrication) apporte une information précieuse sur le volume, la texture et le savoir-faire. Elle peut aussi servir sur les réseaux sociaux.

## Les images générées par IA

Les outils d'IA peuvent aider à créer des **mises en scène** ou des fonds, mais le produit montré doit rester **fidèle** à la réalité : présenter un produit sous un aspect qu'il n'a pas serait trompeur. Inès utilise uniquement des photos réelles de ses pièces.

## À retenir

- La photo est le premier argument de vente en ligne.
- Fond neutre, situation, détail, échelle, variantes et coulisses répondent à des besoins différents.
- Lumière naturelle, fond simple, stabilité et composition suffisent avec un smartphone.
- Couleurs fidèles, cohérence visuelle, optimisation technique ; pas d'image trompeuse sur le produit.

## Exercices

### Exercice 1 — Planifier une séance photo

Listez les photos à réaliser pour la fiche d'une théière artisanale.

```solution-text
1. La théière sur fond neutre, de face.
2. Vue de trois-quarts et vue de dessus (couvercle).
3. En situation : thé servi dans des tasses assorties, sur une table.
4. Détail : bec verseur, texture de l'émail, anse.
5. Échelle : la théière tenue en main ou à côté d'une tasse.
6. Intérieur : filtre éventuel.
7. Courte vidéo du service du thé (écoulement du bec).
Toutes avec la même lumière naturelle, sans filtre qui modifie la couleur.
```
"""

M3_L1 = r"""
## Encaisser les paiements

Pour vendre en ligne, il faut proposer des moyens de paiement **simples**, **sécurisés** et adaptés aux habitudes des clients.

## Les solutions de paiement

| Solution | Principe |
|---|---|
| **Solution intégrée à la plateforme** | La plateforme e-commerce propose son propre module de paiement |
| **Prestataire de paiement** | Des services spécialisés (comme Stripe, PayPal, Mollie ou les solutions des banques) traitent les paiements par carte et autres moyens |
| **Paiement par carte** | Visa, Mastercard, CB : le moyen le plus utilisé en France |
| **Portefeuilles électroniques** | Apple Pay, Google Pay, PayPal : rapides sur mobile |
| **Paiement en plusieurs fois** | Proposé par certains prestataires pour les paniers importants |
| **Virement** | Pour certaines commandes importantes ou professionnelles |

Inès propose la carte bancaire, les portefeuilles électroniques et PayPal, via le module de sa plateforme.

## Les frais

Chaque transaction entraîne des **frais** : un pourcentage du montant et parfois un montant fixe par transaction, variables selon les prestataires, les cartes et l'origine des clients. Inès les intègre dans le calcul de ses prix.

## La sécurité des paiements

- Inès ne stocke **jamais** elle-même les numéros de carte : le prestataire de paiement s'en charge, dans le respect des normes de sécurité de l'industrie des cartes (PCI DSS).
- Le site est en **HTTPS**.
- L'**authentification forte** du client (par exemple la validation dans l'application bancaire, 3D Secure), imposée par la réglementation européenne sur les services de paiement (DSP2) pour de nombreux paiements, réduit la fraude.

## La fraude

Les commandes frauduleuses (carte volée) entraînent des **contestations** (rétrofacturations) : le commerçant perd la marchandise et le montant. Signaux d'alerte : adresse de livraison très différente de celle de facturation, commandes multiples inhabituelles, articles chers en grande quantité. Les prestataires proposent des outils de détection ; Inès vérifie les commandes suspectes avant de les expédier.

## Le tunnel de commande

Le **tunnel de commande** (panier → informations → livraison → paiement → confirmation) doit être le plus **simple** possible. Chaque étape inutile fait perdre des clients :

- permettre la commande **sans créer de compte** (avec possibilité de le créer ensuite) ;
- limiter les champs à remplir ;
- afficher clairement le **coût total** (produits, livraison) avant le paiement ;
- indiquer les moyens de paiement acceptés et les logos de sécurité ;
- envoyer un **email de confirmation** immédiat récapitulant la commande.

Les frais de livraison découverts au dernier moment sont l'une des principales causes d'**abandon de panier**.

## Le bouton de commande

La réglementation impose que le bouton qui valide la commande indique clairement l'**obligation de paiement**, par exemple « Commander avec obligation de paiement » ou une formule sans ambiguïté équivalente.

## À retenir

- On propose des moyens de paiement simples et sécurisés : carte, portefeuilles électroniques, PayPal.
- Les frais de transaction s'intègrent dans les prix.
- Le prestataire gère les données de carte ; HTTPS et authentification forte limitent la fraude.
- Un tunnel de commande simple, transparent sur le coût total, réduit les abandons de panier.

## Exercices

### Exercice 1 — Réduire les abandons de panier

70 % des visiteurs qui ajoutent un produit au panier n'achètent pas sur la boutique d'Inès. Elle constate que la création d'un compte est obligatoire et que les frais de livraison n'apparaissent qu'à l'étape de paiement. Proposez trois actions.

```solution-text
1. Permettre la commande en tant qu'invité, avec proposition de créer un compte après l'achat.
2. Afficher les frais de livraison dès la fiche produit et le panier (ou un simulateur), et le seuil de
   livraison offerte.
3. Simplifier le formulaire (champs indispensables seulement) et afficher les moyens de paiement et les
   garanties (retours, paiement sécurisé). Elle peut aussi activer un email de relance de panier
   abandonné, dans le respect des règles de consentement.
```
"""

M3_L2 = r"""
## La livraison

La **livraison** est un moment clé de l'expérience client : délai, coût, état du colis. Pour de la vaisselle fragile, elle demande une attention particulière.

## Les modes de livraison

| Mode | Avantages | Points d'attention |
|---|---|---|
| **Point relais** | Moins cher, pratique pour le client | Le client se déplace |
| **Domicile** | Confort | Plus cher, absences |
| **Domicile contre signature** | Sécurisé pour les colis de valeur | Coût, disponibilité du client |
| **Retrait à l'atelier** | Gratuit, contact direct | Clients locaux uniquement |
| **International** | Nouveaux marchés | Coûts, délais, formalités douanières hors UE |

Inès propose le point relais, la livraison à domicile et le retrait à l'atelier de Marseille.

## Les frais de livraison

Plusieurs stratégies :

- faire **payer le coût réel** au client ;
- proposer un **forfait** unique ;
- offrir la livraison **au-delà d'un montant** (seuil) : Inès offre la livraison dès 70 €, ce qui incite à ajouter une tasse au panier ;
- intégrer la livraison dans le prix des produits.

La livraison offerte a un coût réel, qui doit être intégré dans les marges.

## L'emballage des produits fragiles

```text
Protocole d'emballage de Terre d'Inès
1. Envelopper chaque pièce dans du papier de soie puis du papier bulle (ou un calage en papier froissé
   ou carton alvéolé, plus écologique)
2. Remplir l'intérieur des bols et des tasses
3. Placer les pièces dans une première boîte bien calée
4. Placer cette boîte dans un carton plus grand, avec au moins 5 cm de calage tout autour
   (méthode « double boîte »)
5. Secouer le colis : rien ne doit bouger
6. Ajouter un mot manuscrit et la carte d'entretien
7. Étiquette « Fragile »
```

Inès privilégie des emballages **recyclables** et réutilise les cartons quand c'est possible. L'emballage soigné participe aussi à l'**expérience de déballage**, souvent partagée sur les réseaux sociaux.

## Les transporteurs

Inès compare les transporteurs (postaux, express, réseaux de points relais) selon le prix, les délais, la fiabilité, le suivi, l'assurance et les conditions en cas de casse. Elle utilise un **outil d'expédition** ou l'intégration de sa plateforme pour générer les étiquettes et transmettre automatiquement le **numéro de suivi** au client.

## Le délai de livraison

Inès indique clairement le délai de **préparation** (1 à 3 jours ouvrés, ou plus pour les pièces sur commande) et le délai de **transport**. En l'absence de délai indiqué, la réglementation prévoit que le professionnel livre au plus tard 30 jours après la conclusion du contrat. En cas de retard, le consommateur peut, sous conditions, annuler la commande.

## La casse et la perte

Le professionnel est **responsable** de la bonne livraison du produit au consommateur : le risque de perte ou d'endommagement pendant le transport est à sa charge jusqu'à la remise au client (lorsque c'est le vendeur qui choisit le transporteur). En cas de casse, Inès rembourse ou remplace la pièce, puis se retourne vers le transporteur ou son assurance. Elle demande au client des **photos** du colis et de la pièce cassée.

## À retenir

- Point relais, domicile, signature, retrait sur place, international : chaque mode a son coût et ses contraintes.
- Les frais de livraison se fixent selon une stratégie ; la livraison offerte doit être intégrée aux marges.
- Les produits fragiles exigent un emballage rigoureux (double boîte), de préférence recyclable.
- Les délais sont annoncés clairement ; le vendeur est responsable de la livraison jusqu'à la remise au client.

## Exercices

### Exercice 1 — Fixer une politique de livraison

Le panier moyen d'Inès est de 55 €. La livraison lui coûte en moyenne 7 €. Faut-il offrir la livraison à partir de 50 €, 70 € ou 100 € ? Justifiez.

```solution-text
70 € semble pertinent : légèrement au-dessus du panier moyen (55 €), le seuil incite à ajouter un petit
article (une tasse) pour bénéficier de la livraison offerte, ce qui augmente le panier moyen. À 50 €, la
majorité des commandes seraient livrées gratuitement sans effet incitatif, avec un coût important pour
Inès. À 100 €, le seuil serait trop éloigné pour motiver la plupart des clients. Inès vérifie que la marge
supplémentaire couvre le coût de la livraison offerte.
```
"""

M3_L3 = r"""
## Les retours et le service client

Les **retours** et le **service client** font partie de l'expérience d'achat. Bien gérés, ils rassurent les clients et les fidélisent.

## Le droit de rétractation

Pour un achat à distance, le consommateur dispose en règle générale d'un **délai de 14 jours** à compter de la réception du produit pour se **rétracter**, sans avoir à se justifier. Le professionnel doit :

- l'**informer** de ce droit avant la commande (avec un formulaire type de rétractation) ;
- le **rembourser** dans les 14 jours suivant la rétractation, y compris les frais de livraison initiaux (à hauteur du mode de livraison standard le moins cher proposé) ;
- il peut **différer** le remboursement jusqu'à la récupération du produit ou la preuve de son expédition.

Les **frais de retour** sont à la charge du client si le professionnel l'en a informé avant l'achat ; sinon, ils sont à la charge du professionnel. Des **exceptions** existent, notamment pour les biens confectionnés selon les spécifications du consommateur ou nettement personnalisés (une vaisselle gravée au prénom du client, par exemple).

Si le professionnel n'informe pas le client de son droit de rétractation, le délai est prolongé de 12 mois.

## Les garanties légales

En plus de la rétractation, le consommateur bénéficie de garanties légales :

- la **garantie légale de conformité** : pendant deux ans à compter de la livraison pour un bien neuf, le vendeur doit réparer ou remplacer un bien non conforme (défaut, produit différent de la description) ;
- la **garantie des vices cachés**, prévue par le Code civil.

Ces garanties doivent être mentionnées dans les conditions générales de vente.

## La politique de retour d'Inès

```text
- Rétractation : 14 jours à compter de la réception, sans justification
- Frais de retour : à la charge du client (sauf produit défectueux ou erreur de notre part)
- Produit cassé à la réception : signalement sous 48 heures avec photos, remplacement ou remboursement
  sans frais
- Remboursement sous 14 jours maximum
- Pièces personnalisées (gravure) : non soumises au droit de rétractation (information claire avant achat)
```

Une politique **claire** et **généreuse** (dans la limite du raisonnable) est un argument de vente.

## Le service client

- Répondre **rapidement** aux messages (dans les 24 heures ouvrées).
- Être **joignable** : email, formulaire de contact, messagerie, téléphone selon les moyens.
- Une **FAQ** qui répond aux questions fréquentes (délais, entretien, livraison, retours).
- Un ton **chaleureux** et des solutions concrètes.
- Transformer un problème en **occasion de fidéliser** : une casse bien gérée peut créer un client fidèle.

```text
« Bonjour Julie, je suis vraiment désolée que votre tasse soit arrivée cassée. Merci pour les photos.
Je vous en renvoie une nouvelle dès demain, sans frais, avec un emballage renforcé. Vous n'avez pas
besoin de me retourner la tasse cassée. Belle journée, Inès »
```

## La médiation

Le professionnel doit permettre au consommateur de recourir gratuitement à un **médiateur de la consommation** en cas de litige, et indiquer ses coordonnées (sur le site, dans les CGV). Inès adhère à un dispositif de médiation adapté à son activité.

## À retenir

- Le consommateur dispose en général de 14 jours pour se rétracter d'un achat à distance ; le remboursement intervient sous 14 jours.
- Les frais de retour sont à la charge du client seulement s'il en a été informé ; des exceptions existent pour les biens personnalisés.
- Les garanties légales de conformité (deux ans) et des vices cachés s'appliquent.
- Un service client rapide et chaleureux fidélise ; la médiation de la consommation est obligatoire.

## Exercices

### Exercice 1 — Appliquer le droit de rétractation

Un client a reçu un service d'assiettes le 3 mars. Il demande à se rétracter le 15 mars. Inès n'avait pas indiqué que les frais de retour seraient à sa charge. Que doit-elle faire ?

```solution-text
La demande est dans le délai de 14 jours à compter de la réception : la rétractation est valable. Comme
Inès n'a pas informé le client que les frais de retour seraient à sa charge, c'est elle qui doit les
supporter. Elle rembourse le prix des assiettes et les frais de livraison initiaux (mode standard) dans
les 14 jours, en pouvant attendre la réception des assiettes ou la preuve de leur expédition. Elle met
ensuite à jour ses conditions générales de vente pour préciser la prise en charge des frais de retour.
```
"""

M4_L1 = r"""
## Les obligations légales de la boutique

Une boutique en ligne doit respecter de nombreuses obligations. Les ignorer expose à des sanctions (notamment de la DGCCRF et de la CNIL) et nuit à la confiance des clients.

## Les mentions légales

Tout site professionnel doit afficher des **mentions légales** accessibles, comprenant notamment :

- l'identité du professionnel (nom ou dénomination, forme juridique, adresse) ;
- le numéro d'immatriculation (SIREN, registre) ;
- les coordonnées (email, téléphone) ;
- le numéro de TVA intracommunautaire si applicable ;
- le nom de l'hébergeur du site et ses coordonnées ;
- le directeur de la publication.

## Les conditions générales de vente

Les **CGV** encadrent la relation avec les clients. Elles doivent être accessibles et acceptées avant la commande. Elles précisent notamment :

- les prix et modalités de paiement ;
- les modalités et délais de livraison ;
- le droit de rétractation, ses conditions et le formulaire type ;
- les garanties légales (conformité, vices cachés) ;
- les modalités de traitement des réclamations ;
- les coordonnées du médiateur de la consommation.

Inès s'appuie sur des modèles fiables et les adapte à son activité ; en cas de doute, un professionnel du droit peut les relire.

## L'information précontractuelle

Avant la commande, le consommateur doit recevoir de façon claire et compréhensible les informations essentielles : caractéristiques du produit, prix TTC, frais, délais, identité du vendeur, droit de rétractation, garanties. Après la commande, il reçoit une **confirmation** sur un support durable (email).

## Les prix et les promotions

- Les prix sont affichés **TTC** pour les consommateurs.
- Pour une **réduction de prix**, la réglementation impose d'indiquer le **prix de référence**, qui correspond en principe au prix le plus bas pratiqué au cours des 30 derniers jours précédant la réduction.
- Les fausses promotions, la fausse rareté (« plus que 2 ! » si c'est faux) ou les comptes à rebours trompeurs sont des **pratiques commerciales trompeuses**.

## Les données personnelles et le RGPD

La boutique collecte des données (noms, adresses, emails, commandes). Le **RGPD** impose notamment :

- une **politique de confidentialité** claire (données collectées, finalités, durées de conservation, droits des personnes, destinataires) ;
- de ne collecter que les données **nécessaires** ;
- de **sécuriser** les données ;
- de respecter les **droits** des personnes (accès, rectification, effacement, opposition) ;
- de recueillir le **consentement** pour la prospection commerciale par email auprès des particuliers (avec des exceptions pour les clients existants concernant des produits analogues, avec possibilité de s'opposer simplement).

## Les cookies

Les cookies non essentiels (mesure d'audience non exemptée, publicité, réseaux sociaux) nécessitent le **consentement** préalable de l'utilisateur, avec la possibilité de **refuser aussi facilement que d'accepter**, conformément aux recommandations de la CNIL.

## L'accessibilité et les autres obligations

Selon leur taille et leur activité, les sites de commerce en ligne peuvent être soumis à des obligations d'**accessibilité numérique** renforcées depuis 2025 (les très petites entreprises bénéficient d'exemptions). D'autres obligations peuvent s'appliquer selon les produits (réglementations sectorielles, responsabilité élargie du producteur pour les emballages, information sur la recyclabilité).

## À retenir

- Mentions légales, CGV et politique de confidentialité sont obligatoires et accessibles.
- Les informations précontractuelles sont fournies clairement, puis confirmées par email.
- Prix TTC, prix de référence pour les réductions, aucune fausse promotion ni fausse rareté.
- RGPD et cookies : données minimales, sécurisées, consentement pour la prospection et les cookies non essentiels.

## Exercices

### Exercice 1 — Contrôler une promotion

Inès a vendu un bol 45 € pendant tout l'été. Le 1er septembre, elle veut annoncer « Prix barré 60 €, maintenant 45 € ». Est-ce conforme ?

```solution-text
Non. Le prix de référence d'une réduction doit être, en principe, le prix le plus bas pratiqué au cours
des 30 jours précédant la réduction : ici 45 €. Afficher un prix barré de 60 € serait une pratique
commerciale trompeuse. Si Inès veut faire une promotion, elle doit partir du prix de référence de 45 €
(par exemple 45 € barré, 38 € pendant la promotion).
```
"""

M4_L2 = r"""
## La TVA, la comptabilité et la fiscalité

Vendre en ligne entraîne des obligations **fiscales** et **comptables**. Les connaître évite les mauvaises surprises.

## Le statut et le régime fiscal

Inès a créé une **micro-entreprise**. Ce régime offre :

- des formalités simplifiées ;
- des **cotisations sociales** calculées en pourcentage du chiffre d'affaires encaissé ;
- un régime d'imposition simplifié (avec, sous conditions, l'option pour le versement libératoire de l'impôt sur le revenu) ;
- des **plafonds** de chiffre d'affaires au-delà desquels le régime ne s'applique plus.

Les taux et les plafonds évoluent : Inès les vérifie sur **urssaf.fr** et **entreprendre.service-public.fr**.

## La TVA

- En dessous de certains **seuils** de chiffre d'affaires, l'entreprise peut bénéficier de la **franchise en base de TVA** : elle ne facture pas de TVA (mention « TVA non applicable, article 293 B du CGI » sur les factures) et ne la récupère pas sur ses achats.
- Au-delà, elle facture la TVA (20 % pour la vaisselle) et la reverse à l'État.
- Pour les ventes à distance à des **particuliers d'autres pays de l'Union européenne**, la TVA du pays du client s'applique au-delà d'un seuil annuel européen de ventes ; le **guichet unique** (OSS) permet de déclarer cette TVA en France.

Les seuils de franchise ont fait l'objet de réformes récentes : Inès vérifie les règles en vigueur avec son expert-comptable ou sur impots.gouv.fr.

## Les factures

Pour chaque vente, une **facture** (ou un justificatif de vente) est établie avec les mentions obligatoires : identité du vendeur et du client, date, numéro unique, désignation des produits, prix, TVA ou mention d'exonération, conditions de paiement. Les plateformes e-commerce génèrent généralement ces documents automatiquement ; Inès vérifie qu'ils contiennent toutes les mentions. La généralisation progressive de la **facturation électronique** entre entreprises concerne aussi les petites entreprises selon un calendrier fixé par la loi.

## La tenue des comptes

En micro-entreprise, Inès tient au minimum :

- un **livre des recettes** (date, client, montant, mode de paiement, justificatif) ;
- un **registre des achats** si elle vend des marchandises ;
- un compte bancaire **dédié** à l'activité (obligatoire au-delà d'un certain chiffre d'affaires pendant deux années consécutives, et toujours recommandé).

Elle utilise un outil de comptabilité simple connecté à sa banque et exporte chaque mois les ventes de sa plateforme.

## Les places de marché et les déclarations

Les plateformes de vente en ligne transmettent à l'administration fiscale certaines informations sur les revenus de leurs vendeurs (obligations de déclaration des plateformes). Inès déclare l'intégralité de son chiffre d'affaires, qu'il provienne de son site, d'une place de marché ou des marchés de créateurs.

## Les cotisations et les déclarations

Inès déclare son chiffre d'affaires (mensuellement ou trimestriellement) sur le site de l'URSSAF et paie ses cotisations. Elle met de côté chaque mois le montant des cotisations pour éviter les difficultés de trésorerie.

## À retenir

- La micro-entreprise offre des formalités et des cotisations simplifiées, dans la limite de plafonds.
- Franchise de TVA sous certains seuils ; au-delà, facturation de la TVA ; règles spécifiques pour les ventes dans l'UE (OSS).
- Factures avec mentions obligatoires, livre des recettes, compte bancaire dédié.
- Tout le chiffre d'affaires est déclaré, quels que soient les canaux ; on met de côté les cotisations.

## Exercices

### Exercice 1 — Préparer sa déclaration

Ce trimestre, Inès a encaissé 4 200 € sur son site, 1 300 € sur une place de marché (dont 160 € de commissions prélevées par la plateforme) et 900 € sur les marchés de créateurs. Quel chiffre d'affaires déclare-t-elle ?

```solution-text
Elle déclare l'intégralité des ventes encaissées : 4 200 + 1 300 + 900 = 6 400 €. En micro-entreprise,
les cotisations sont calculées sur le chiffre d'affaires et non sur le bénéfice : les commissions de la
place de marché (160 €) ne se déduisent pas du chiffre d'affaires déclaré, ce sont des charges que la
micro-entreprise ne peut pas déduire.
```
"""

M4_L3 = r"""
## La sécurité et la confiance

Un client achète en ligne s'il a **confiance** : dans le site, dans le vendeur, dans le paiement et dans la livraison. La sécurité de la boutique protège à la fois les clients et l'entreprise.

## Les éléments de réassurance

Inès affiche clairement, sur sa boutique :

- les **moyens de paiement** sécurisés ;
- les conditions de **livraison** et le seuil de livraison offerte ;
- la politique de **retour** ;
- les **avis clients** authentiques ;
- ses **coordonnées** et la possibilité de la contacter ;
- son **histoire** et des photos de l'atelier : une vraie personne derrière la boutique ;
- les éventuels labels ou garanties reconnus.

```text
Bandeau de réassurance
🎁 Livraison offerte dès 70 € | 📦 Emballage renforcé | ↩️ Retours sous 14 jours | 🔒 Paiement sécurisé
```

## La sécurité technique

- **HTTPS** sur tout le site.
- Mots de passe **robustes** et **double authentification** sur les comptes d'administration (plateforme, email, paiement, nom de domaine).
- **Mises à jour** régulières (thème, extensions) pour les solutions open source.
- Limiter les **accès** aux personnes nécessaires, avec des droits adaptés.
- **Sauvegardes** régulières (incluses dans la plupart des solutions hébergées, à vérifier).
- Méfiance face au **phishing** : faux emails de la plateforme, du transporteur ou de la banque qui demandent de se connecter ou de payer.

## Protéger les clients

- Ne demander que les données **nécessaires**.
- Ne jamais envoyer de données sensibles par email.
- Informer clairement et respecter le **RGPD**.
- En cas de **violation de données** (piratage), le RGPD impose, selon le risque, de notifier la CNIL dans les 72 heures et, si le risque est élevé, d'informer les personnes concernées.

## Les arnaques visant les vendeurs

Inès reste vigilante face aux arnaques courantes :

- faux acheteurs qui proposent de payer plus que le prix et demandent le remboursement de la différence ;
- demandes d'expédition vers une autre adresse avant paiement confirmé ;
- faux services de « référencement garanti » ou de certification ;
- usurpation de son identité sur les réseaux sociaux.

Elle n'expédie une commande qu'après confirmation du paiement par sa plateforme.

## La réputation en ligne

Inès surveille ce qui se dit de sa boutique (avis, réseaux sociaux) et répond avec professionnalisme. Une réputation construite sur l'honnêteté (photos fidèles, délais tenus, problèmes réglés) est le meilleur actif d'une petite boutique.

## À retenir

- La confiance repose sur des éléments de réassurance clairs : paiement, livraison, retours, avis, contact, histoire.
- HTTPS, double authentification, mises à jour, accès limités et sauvegardes sécurisent la boutique.
- On protège les données des clients et on réagit selon le RGPD en cas de violation.
- On reste vigilant face aux arnaques et on construit une réputation fondée sur l'honnêteté.

## Exercices

### Exercice 1 — Repérer une arnaque

Inès reçoit un message : « Je veux acheter 20 services de vaisselle pour mon restaurant à l'étranger. Mon transporteur passera les chercher. Je vous envoie un chèque de banque de 6 000 € au lieu de 4 500 €, vous me rembourserez la différence par virement. » Que faire ?

```solution-text
C'est une arnaque classique au trop-perçu : le chèque est généralement faux ou volé et sera rejeté
après que la différence aura été remboursée par virement. Inès refuse ce mode de paiement, propose un
paiement sécurisé par la boutique ou un virement confirmé sur son compte avant toute préparation, et ne
rembourse jamais de « trop-perçu ». Elle peut signaler le message sur la plateforme officielle de
signalement des arnaques.
```
"""

M5_L1 = r"""
## Attirer ses premiers clients

Une boutique en ligne sans visiteurs ne vend pas. Au lancement, Inès combine plusieurs **canaux d'acquisition** pour attirer ses premiers clients.

## Le réseau proche et les clients existants

Les premiers clients viennent souvent du **réseau** : amis, famille, clients des marchés de créateurs, abonnés des réseaux sociaux. Inès :

- prépare une **liste d'inscrits** avant le lancement (formulaire sur les marchés et les réseaux, avec consentement) ;
- envoie un email de **lancement** avec une petite offre de bienvenue ;
- distribue des **cartes** avec l'adresse de la boutique sur ses stands.

## Les réseaux sociaux

Inès montre son travail sur Instagram et TikTok : vidéos du tour, émaillage, ouverture du four, mises en scène de la vaisselle. Les contenus qui montrent le **savoir-faire** et les **coulisses** attirent beaucoup d'intérêt. Elle relie ses produits à sa boutique grâce aux fonctionnalités d'achat des plateformes.

## Le référencement naturel

À moyen terme, le **SEO** apporte un trafic durable : fiches produits optimisées (« bol à ramen artisanal »), pages de catégories utiles, quelques articles (« Comment entretenir sa vaisselle en grès »), fiche d'établissement pour l'atelier.

## L'emailing

La **newsletter** est un canal précieux, car Inès en est propriétaire :

- email de **bienvenue** aux nouveaux inscrits ;
- annonce des **nouvelles collections** et des éditions limitées ;
- coulisses de l'atelier ;
- offres pour les **fêtes**.

Elle respecte les règles du consentement et propose un lien de **désinscription** dans chaque email.

## La publicité payante

Avec un petit budget, Inès teste :

- des publicités sur les **réseaux sociaux** ciblant les personnes intéressées par la décoration et l'artisanat ;
- des annonces **Shopping** sur les moteurs de recherche, qui affichent ses produits avec photo et prix.

Elle commence petit, mesure le **coût par vente** et le compare à sa marge.

## Les partenariats et les relations presse

- **Boutiques** de créateurs et concept stores (dépôt-vente ou revente).
- **Créateurs de contenu** de décoration ou de cuisine (avec mention claire des partenariats, conformément à la loi sur l'influence commerciale).
- **Presse** locale et blogs (portrait d'artisane, sélection de cadeaux).
- **Restaurants** qui utilisent sa vaisselle et la mentionnent.

## Les places de marché

La place de marché spécialisée dans l'artisanat apporte des ventes dès le lancement, grâce à son trafic. Inès glisse dans ses colis une carte qui invite à découvrir sa propre boutique (dans le respect des règles de la plateforme).

## À retenir

- Les premiers clients viennent souvent du réseau proche et d'une liste d'inscrits constituée avant le lancement.
- Réseaux sociaux (savoir-faire, coulisses), SEO et newsletter construisent un trafic durable.
- La publicité payante se teste avec un petit budget en mesurant le coût par vente.
- Partenariats, presse et places de marché complètent l'acquisition.

## Exercices

### Exercice 1 — Plan de lancement

Proposez un plan de lancement sur quatre semaines pour la boutique d'Inès.

```solution-text
Semaine -2 : vidéos des coulisses de la collection sur les réseaux ; formulaire d'inscription pour être
prévenu du lancement (avec consentement) ; contact de deux créateurs de contenu locaux.
Semaine -1 : teaser des pièces phares ; email aux inscrits annonçant la date ; préparation des cartes pour
les marchés.
Semaine 1 (lancement) : email de lancement avec offre de bienvenue limitée ; live d'ouverture du four ;
publication des collaborations (mention « collaboration commerciale »).
Semaine 2 : petite campagne publicitaire ciblée (Marseille et amateurs d'artisanat) ; demande d'avis aux
premiers clients ; mesure des ventes par canal.
```
"""

M5_L2 = r"""
## Convertir et fidéliser

Attirer des visiteurs ne suffit pas : il faut les **convertir** en clients, puis les **fidéliser**. Il coûte en général bien moins cher de faire revenir un client que d'en conquérir un nouveau.

## Le taux de conversion

```text
Taux de conversion = commandes / visites x 100
Mars : 2 400 visites, 48 commandes → 2 %
```

Le taux de conversion moyen d'une boutique en ligne se situe souvent entre 1 et 3 %, avec de fortes variations selon les secteurs et les sources de trafic.

## Améliorer la conversion

- **Photos** et descriptions de qualité.
- **Réassurance** visible (livraison, retours, paiement, avis).
- **Vitesse** du site, notamment sur mobile.
- **Tunnel de commande** simple.
- **Appels à l'action** clairs.
- **Produits associés** et ventes complémentaires (« Complétez avec les assiettes assorties »).
- **Relance** des paniers abandonnés par email (dans le respect des règles de consentement).

Inès teste une amélioration à la fois et mesure son effet.

## Le panier moyen

```text
Panier moyen = chiffre d'affaires / nombre de commandes
Mars : 2 640 € / 48 commandes = 55 €
```

Pour l'augmenter : seuil de livraison offerte, lots (« le duo de tasses »), coffrets cadeaux, produits complémentaires.

## La fidélisation

Inès cultive la relation après l'achat :

- un **emballage** soigné et un mot manuscrit ;
- un email de **suivi** après la livraison (conseils d'entretien, demande d'avis) ;
- une **newsletter** avec les nouvelles collections en avant-première ;
- un petit **avantage fidélité** (accès anticipé aux éditions limitées, réduction sur la deuxième commande) ;
- une attention lors des **fêtes** ;
- un service client attentif.

## Les avis et le bouche-à-oreille

Les clients satisfaits sont les meilleurs ambassadeurs. Inès les invite à laisser un **avis**, à partager une photo de leur table avec un hashtag, et à **parrainer** des amis (avec un avantage pour les deux).

## La valeur client

La **valeur vie client** (customer lifetime value) estime ce qu'un client rapporte sur toute la durée de sa relation avec la boutique :

```text
Panier moyen 55 € x 2,5 commandes en moyenne sur trois ans = 137,50 € de chiffre d'affaires par client
```

Connaître cette valeur aide à décider combien investir pour acquérir un nouveau client.

## À retenir

- Le taux de conversion mesure la part des visites qui aboutissent à une commande.
- Photos, réassurance, vitesse, tunnel simple et relances améliorent la conversion.
- Seuil de livraison, lots et coffrets augmentent le panier moyen.
- La fidélisation (suivi, newsletter, avantages, parrainage) augmente la valeur vie client.

## Exercices

### Exercice 1 — Calculer des indicateurs

En avril, la boutique d'Inès a reçu 3 000 visites et enregistré 54 commandes pour un chiffre d'affaires de 3 240 €. Calculez le taux de conversion et le panier moyen. Si le taux de conversion passait à 2,5 % avec le même panier moyen, quel serait le chiffre d'affaires ?

```solution-text
Taux de conversion = 54 / 3 000 x 100 = 1,8 %.
Panier moyen = 3 240 / 54 = 60 €.
Avec 2,5 % : 3 000 x 0,025 = 75 commandes x 60 € = 4 500 €, soit 1 260 € de plus pour le même trafic.
```
"""

M5_L3 = r"""
## Piloter sa boutique

Pour faire grandir sa boutique, Inès suit ses **indicateurs** chaque mois, analyse ce qui fonctionne et ajuste ses actions.

## Le tableau de bord

```text
Avril – Terre d'Inès
Visites : 3 000 (réseaux sociaux 45 %, recherche naturelle 20 %, email 15 %, direct 12 %, publicité 8 %)
Taux de conversion : 1,8 %
Commandes : 54 ; panier moyen : 60 € ; chiffre d'affaires : 3 240 €
Clients récurrents : 22 % des commandes
Taux de retour : 3 % (dont 1 % de casse)
Coût d'acquisition via la publicité : 18 € par commande
Avis : 4,8/5 (12 nouveaux avis)
Produits les plus vendus : bol à ramen Calanques, tasse Soleil, duo de tasses
```

## Analyser par canal

Chaque canal d'acquisition a une **efficacité** différente. Inès compare le taux de conversion et le chiffre d'affaires par source (grâce aux liens suivis et à l'outil d'analyse) : l'email convertit très bien (clients déjà conquis), les réseaux sociaux apportent beaucoup de visites mais convertissent moins, la publicité doit rester rentable par rapport à la marge.

## La rentabilité

Inès calcule régulièrement sa **marge** réelle par produit et sur l'ensemble de l'activité, en intégrant tous les coûts : matières, temps, emballage, livraison offerte, frais de plateforme et de paiement, publicité, cotisations. Elle repère les produits peu rentables (une petite coupelle dont l'emballage coûte presque autant que la marge) et ajuste prix ou offre.

## Les décisions

Les données guident ses choix :

- **développer** les produits phares (nouvelles couleurs du bol à ramen) ;
- **ajuster** les prix ou les lots des produits peu rentables ;
- **investir** davantage dans les canaux rentables ;
- **améliorer** les points faibles (casse : nouvel emballage) ;
- **planifier** le stock et la production avant les périodes fortes (fête des mères, Noël).

## La saisonnalité

Les ventes de vaisselle artisanale augmentent fortement avant **Noël**. Inès anticipe dès septembre : production, photos des coffrets, calendrier de communication, dates limites de commande pour une livraison avant le 24 décembre.

## Faire grandir l'activité

Une fois la boutique stabilisée, Inès envisage plusieurs voies : vente à des **professionnels** (restaurants, concept stores), ventes à l'**international** (en vérifiant les coûts de livraison et les règles fiscales), **ateliers** de céramique réservables en ligne, collaborations. Chaque développement se prépare comme un projet, avec ses coûts et ses risques. Elle anticipe aussi le dépassement éventuel des **plafonds** de la micro-entreprise et des seuils de TVA.

## À retenir

- Un tableau de bord mensuel suit visites, conversion, panier moyen, fidélité, retours, coûts d'acquisition et avis.
- L'analyse par canal et par produit révèle ce qui est rentable.
- Les données guident les décisions : développer, ajuster, investir, améliorer, planifier.
- La saisonnalité s'anticipe ; la croissance se prépare comme un projet.

## Exercices

### Exercice 1 — Mini-projet de synthèse

Préparez le plan de lancement complet d'une boutique en ligne pour un produit de votre choix (ou pour Terre d'Inès) : proposition de valeur, choix de la plateforme, organisation du catalogue, une fiche produit complète, politique de livraison et de retour, liste des documents légaux, plan d'acquisition sur un mois et tableau de bord de six indicateurs.

```solution-text
Un plan réussi contient : une proposition de valeur claire et une cible précise ; un choix de plateforme
justifié par le coût total et les besoins ; un catalogue restreint et bien organisé ; une fiche produit
avec titre explicite, photos variées et fidèles, description orientée bénéfices et caractéristiques
précises ; une politique de livraison (modes, seuil de livraison offerte justifié par le panier moyen,
emballage adapté) et de retour conforme (14 jours, frais de retour annoncés, exceptions) ; les mentions
légales, CGV, politique de confidentialité et gestion des cookies ; un plan d'acquisition combinant
réseau, réseaux sociaux, email et un petit test publicitaire ; un tableau de bord avec visites par
canal, taux de conversion, panier moyen, part de clients récurrents, taux de retour et coût d'acquisition.
```

Bravo : vous avez toutes les clés pour lancer votre boutique en ligne et réaliser vos premières ventes.
"""

QUIZ_M1 = [
    ("multiple", "Quels sont des modèles de vente en ligne ?", None,
     ["La boutique en propre", "La place de marché", "La vente via les réseaux sociaux", "La vente uniquement par courrier postal"], [0, 1, 2],
     "Plusieurs modèles peuvent se combiner pour une même activité."),
    ("single", "Quel est l'un des principaux défis d'une nouvelle boutique en ligne ?", None,
     ["Il n'y en a aucun", "Attirer des visiteurs", "Trouver un nom de domaine", "Choisir une couleur"], [1],
     "Un site sans trafic ne vend pas."),
    ("single", "Vendre régulièrement en ligne nécessite-t-il un statut professionnel ?", None,
     ["Non, jamais", "Oui, c'est une activité professionnelle à déclarer", "Seulement au-delà de 1 million d'euros", "Seulement à l'étranger"], [1],
     "Il faut choisir un statut, s'immatriculer et déclarer ses revenus."),
    ("single", "Que faire avant d'investir dans une boutique ?", None,
     ["Acheter un grand stock", "Valider la demande à faible coût", "Payer une publicité nationale", "Rien"], [1],
     "Marchés, réseaux sociaux et précommandes permettent de tester."),
    ("single", "Quelle est l'erreur de prix la plus fréquente chez les créateurs ?", None,
     ["Surévaluer les matières", "Sous-évaluer leur temps de travail", "Oublier la couleur", "Arrondir les prix"], [1],
     "Le temps de fabrication doit être rémunéré dans le prix."),
    ("single", "Quel est l'avantage principal d'une solution e-commerce hébergée ?", None,
     ["Aucun coût", "Simplicité, hébergement et sécurité inclus", "Contrôle total du code", "Pas besoin d'Internet"], [1],
     "Elle convient bien aux personnes sans compétences techniques."),
    ("single", "Quel est l'inconvénient d'une place de marché ?", None,
     ["Pas de trafic", "Commissions et peu de contrôle sur l'image et la relation client", "Elle est illégale", "Elle ne gère pas les paiements"], [1],
     "Elle apporte en revanche une visibilité immédiate."),
    ("multiple", "Quels critères pour choisir sa plateforme ?", None,
     ["Le coût total", "Les fonctionnalités", "La possibilité d'exporter ses données", "La couleur du logo de la plateforme"], [0, 1, 2],
     "Facilité, paiement, design, SEO et évolutivité comptent aussi."),
    ("single", "Pourquoi acheter un nom de domaine à son nom de marque ?", None,
     ["Par obligation légale", "Pour un site plus professionnel et une marque mieux identifiée", "Pour payer moins de TVA", "Pour bloquer les concurrents"], [1],
     "On vérifie qu'il n'enfreint pas une marque existante."),
    ("true_false", "Le dropshipping est particulièrement adapté à la vente de créations artisanales.", None,
     ["Vrai", "Faux"], [1],
     "Faux : la valeur de l'artisanat repose sur le savoir-faire et le contrôle de la qualité par l'artisan."),
]

QUIZ_M2 = [
    ("single", "Comment organiser les catégories d'une boutique ?", None,
     ["Selon l'ordre de fabrication", "Selon la façon dont les clients cherchent", "Par ordre alphabétique uniquement", "Au hasard"], [1],
     "Un produit peut figurer dans plusieurs catégories."),
    ("single", "Afficher « plus que 2 en stock » alors que c'est faux est :", None,
     ["Une bonne technique", "Une pratique commerciale trompeuse", "Obligatoire", "Sans conséquence"], [1],
     "La rareté affichée doit correspondre à la réalité."),
    ("single", "Au démarrage, que vaut-il mieux proposer ?", None,
     ["Un catalogue immense mal présenté", "Peu de produits bien présentés", "Un seul produit sans photo", "Tous les produits possibles"], [1],
     "On enrichit le catalogue au fil des collections."),
    ("multiple", "Que doit contenir une fiche produit ?", None,
     ["Un titre clair", "Des photos de qualité", "Des caractéristiques précises", "Les coordonnées bancaires du vendeur"], [0, 1, 2],
     "Prix, disponibilité, avis et réassurance complètent la fiche."),
    ("single", "Qu'apporte une description orientée bénéfices ?", None,
     ["Rien", "Elle fait imaginer l'usage et donne envie d'acheter", "Elle remplace le prix", "Elle supprime les photos"], [1],
     "Elle complète les caractéristiques techniques indispensables."),
    ("single", "Pourquoi indiquer les dimensions et la contenance précises ?", None,
     ["Par décoration", "Pour éviter les déceptions et les retours", "Par habitude", "Pour allonger la page"], [1],
     "Un client qui imaginait un objet plus grand le retournera."),
    ("single", "Que faire des avis négatifs authentiques ?", None,
     ["Les supprimer", "Les publier et y répondre", "Les cacher", "Les remplacer par des avis positifs"], [1],
     "Les faux avis sont interdits et la transparence rassure."),
    ("single", "Quelle lumière privilégier pour photographier des produits ?", None,
     ["Le flash direct", "La lumière naturelle douce", "Le néon coloré", "L'obscurité"], [1],
     "Un réflecteur blanc permet de déboucher les ombres."),
    ("single", "Pourquoi éviter les filtres qui modifient les couleurs ?", None,
     ["Ils sont payants", "Une couleur trompeuse entraîne des retours et des avis négatifs", "Ils ralentissent le site", "Ils sont interdits par la loi dans tous les cas"], [1],
     "La photo doit correspondre fidèlement au produit."),
    ("true_false", "Une photo montrant le produit tenu en main aide le client à percevoir sa taille.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : les photos d'échelle réduisent les mauvaises surprises."),
]

QUIZ_M3 = [
    ("single", "Qui doit stocker les numéros de carte bancaire des clients ?", None,
     ["Le commerçant dans un tableur", "Le prestataire de paiement, selon les normes de sécurité", "Personne ne les utilise", "Le transporteur"], [1],
     "Le commerçant ne stocke jamais lui-même les numéros de carte."),
    ("single", "Qu'est-ce que l'authentification forte du client ?", None,
     ["Un mot de passe court", "Une validation supplémentaire, par exemple dans l'application bancaire", "Une signature manuscrite", "Un appel téléphonique obligatoire"], [1],
     "Elle est imposée par la réglementation européenne pour de nombreux paiements."),
    ("single", "Quelle est l'une des principales causes d'abandon de panier ?", None,
     ["Des photos trop belles", "Des frais de livraison découverts au dernier moment", "Un site rapide", "Un paiement sécurisé"], [1],
     "Le coût total doit être visible avant le paiement."),
    ("single", "Que doit indiquer le bouton qui valide la commande ?", None,
     ["« OK »", "L'obligation de paiement, sans ambiguïté", "« Suivant »", "Rien de particulier"], [1],
     "Par exemple « Commander avec obligation de paiement »."),
    ("single", "Pourquoi fixer un seuil de livraison offerte au-dessus du panier moyen ?", None,
     ["Pour décourager les clients", "Pour inciter à ajouter un article et augmenter le panier moyen", "Par obligation légale", "Pour réduire les ventes"], [1],
     "La livraison offerte doit rester couverte par la marge."),
    ("multiple", "Quelles pratiques protègent un envoi de vaisselle fragile ?", None,
     ["La méthode de la double boîte", "Remplir l'intérieur des bols et des tasses", "Vérifier que rien ne bouge en secouant le colis", "Envoyer les pièces sans calage pour alléger le colis"], [0, 1, 2],
     "Un calage rigoureux et la double boîte limitent fortement la casse."),
    ("single", "Sans délai de livraison indiqué, dans quel délai le professionnel doit-il livrer ?", None,
     ["7 jours", "Au plus tard 30 jours après la conclusion du contrat", "6 mois", "Aucun délai"], [1],
     "En cas de retard, le consommateur peut, sous conditions, annuler la commande."),
    ("single", "De quel délai dispose en général le consommateur pour se rétracter ?", None,
     ["48 heures", "14 jours à compter de la réception", "1 mois", "1 an"], [1],
     "Le délai est prolongé de 12 mois si le professionnel n'a pas informé de ce droit."),
    ("single", "Qui paie les frais de retour si le client n'en a pas été informé avant l'achat ?", None,
     ["Le client", "Le professionnel", "Le transporteur", "Personne"], [1],
     "Les CGV doivent préciser qui supporte ces frais."),
    ("true_false", "Le professionnel doit permettre au consommateur de recourir gratuitement à un médiateur de la consommation.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : ses coordonnées doivent figurer sur le site et dans les CGV."),
]

QUIZ_M4 = [
    ("multiple", "Quels documents sont obligatoires sur une boutique en ligne ?", None,
     ["Les mentions légales", "Les conditions générales de vente", "La politique de confidentialité", "Le bilan comptable de l'année"], [0, 1, 2],
     "Ils doivent être accessibles depuis toutes les pages."),
    ("single", "Comment les prix doivent-ils être affichés pour les consommateurs ?", None,
     ["Hors taxes", "Toutes taxes comprises", "Sans prix", "En dollars"], [1],
     "Les frais de livraison doivent aussi être indiqués clairement."),
    ("single", "Quel est en principe le prix de référence d'une réduction ?", None,
     ["Le prix le plus élevé jamais pratiqué", "Le prix le plus bas pratiqué au cours des 30 derniers jours", "Un prix inventé", "Le prix du concurrent"], [1],
     "Un faux prix barré est une pratique commerciale trompeuse."),
    ("single", "Que faut-il pour envoyer une newsletter commerciale à des particuliers prospects ?", None,
     ["Rien", "Leur consentement, avec un lien de désinscription", "Leur numéro de téléphone", "Un accord de la mairie"], [1],
     "Des exceptions existent pour les clients existants concernant des produits analogues."),
    ("single", "Comment gérer les cookies non essentiels ?", None,
     ["Les déposer sans rien dire", "Recueillir le consentement, avec un refus aussi simple que l'acceptation", "Les interdire tous", "Les cacher"], [1],
     "La CNIL publie des recommandations sur ce point."),
    ("single", "Que signifie la franchise en base de TVA ?", None,
     ["L'entreprise ne paie aucun impôt", "L'entreprise ne facture pas de TVA et ne la récupère pas, sous certains seuils", "La TVA est doublée", "Les clients ne paient rien"], [1],
     "La mention « TVA non applicable, article 293 B du CGI » figure alors sur les factures."),
    ("single", "En micro-entreprise, sur quoi sont calculées les cotisations sociales ?", None,
     ["Sur le bénéfice", "Sur le chiffre d'affaires encaissé", "Sur le stock", "Sur le nombre de clients"], [1],
     "Les charges ne sont pas déductibles du chiffre d'affaires déclaré."),
    ("single", "Faut-il déclarer les ventes réalisées sur une place de marché ?", None,
     ["Non", "Oui, tout le chiffre d'affaires est déclaré, quel que soit le canal", "Seulement au-delà de 10 000 €", "Seulement à l'étranger"], [1],
     "Les plateformes transmettent aussi des informations à l'administration fiscale."),
    ("single", "Que faire en cas de violation de données présentant un risque ?", None,
     ["L'ignorer", "Notifier la CNIL dans les 72 heures et, si le risque est élevé, informer les personnes", "Supprimer le site", "Attendre un an"], [1],
     "Le RGPD encadre la gestion des violations de données."),
    ("true_false", "Il est prudent d'expédier une commande seulement après confirmation du paiement par la plateforme.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : cela protège contre de nombreuses arnaques visant les vendeurs."),
]

QUIZ_M5 = [
    ("single", "D'où viennent souvent les premiers clients d'une nouvelle boutique ?", None,
     ["De la télévision", "Du réseau proche et d'une liste d'inscrits constituée avant le lancement", "Du hasard", "Des concurrents"], [1],
     "Un email de lancement avec une offre de bienvenue est efficace."),
    ("single", "Pourquoi la newsletter est-elle un canal précieux ?", None,
     ["Elle est obligatoire", "L'entreprise en est propriétaire et elle convertit bien", "Elle est gratuite à l'infini", "Elle remplace le site"], [1],
     "Contrairement aux réseaux sociaux, la liste d'abonnés appartient à l'entreprise."),
    ("single", "Comment tester la publicité payante ?", None,
     ["Avec tout son budget dès le premier jour", "Avec un petit budget, en mesurant le coût par vente", "Sans mesurer", "En ciblant le monde entier"], [1],
     "Le coût par vente doit rester inférieur à la marge."),
    ("single", "2 400 visites et 48 commandes : quel taux de conversion ?", None,
     ["0,5 %", "2 %", "5 %", "20 %"], [1],
     "Commandes divisées par visites : 48 / 2 400 x 100 = 2 %."),
    ("multiple", "Comment améliorer le taux de conversion ?", None,
     ["Améliorer les photos", "Afficher la réassurance", "Simplifier le tunnel de commande", "Cacher les frais de livraison"], [0, 1, 2],
     "Des frais cachés augmentent au contraire les abandons de panier."),
    ("single", "Comment augmenter le panier moyen ?", None,
     ["Supprimer les lots", "Proposer lots, coffrets et produits complémentaires", "Augmenter les frais de livraison", "Réduire le catalogue à un produit"], [1],
     "Le seuil de livraison offerte agit aussi sur le panier moyen."),
    ("single", "Pourquoi fidéliser ses clients ?", None,
     ["C'est inutile", "Il coûte en général moins cher de faire revenir un client que d'en conquérir un nouveau", "Par obligation légale", "Pour réduire les ventes"], [1],
     "La fidélisation augmente la valeur vie client."),
    ("single", "Que mesure la valeur vie client ?", None,
     ["Le prix d'un produit", "Ce qu'un client rapporte sur toute la durée de sa relation avec la boutique", "Le nombre de visites", "Le coût de la livraison"], [1],
     "Elle aide à décider combien investir pour acquérir un client."),
    ("single", "Pourquoi analyser les ventes par canal ?", None,
     ["Par curiosité", "Pour investir dans les canaux rentables et ajuster les autres", "Par obligation fiscale", "Pour changer de logo"], [1],
     "Chaque canal a une efficacité différente."),
    ("true_false", "Les ventes de Noël se préparent dès le début de l'automne.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : production, photos, communication et dates limites de commande s'anticipent."),
]

MODULES = [
    {"position": 1, "title": "Préparer son projet", "status": "published",
     "description": "Modèles de vente, validation de l'offre et choix de la plateforme.",
     "lessons": [
         ("ecommerce", "Le e-commerce aujourd'hui", "Modèles, défis, étapes.", M1_L1, 30),
         ("offre", "Valider son offre", "Cible, positionnement, prix.", M1_L2, 30),
         ("plateforme", "Choisir sa plateforme", "Solutions, critères, identité.", M1_L3, 35),
     ], "quiz": ("Quiz — Préparer son projet", QUIZ_M1)},
    {"position": 2, "title": "Construire sa vitrine", "status": "published",
     "description": "Catalogue, fiches produits et photos.",
     "lessons": [
         ("catalogue", "Construire son catalogue", "Catégories, variantes, stocks.", M2_L1, 30),
         ("fiches", "Des fiches produits qui convertissent", "Description, caractéristiques, avis.", M2_L2, 35),
         ("photos", "Des photos qui font vendre", "Types, prise de vue, fidélité.", M2_L3, 30),
     ], "quiz": ("Quiz — Construire sa vitrine", QUIZ_M2)},
    {"position": 3, "title": "Paiement, livraison et retours", "status": "published",
     "description": "Encaisser, expédier et gérer l'après-vente.",
     "lessons": [
         ("paiement", "Encaisser les paiements", "Solutions, sécurité, tunnel de commande.", M3_L1, 30),
         ("livraison", "La livraison", "Modes, frais, emballage, responsabilité.", M3_L2, 35),
         ("retours", "Retours et service client", "Rétractation, garanties, médiation.", M3_L3, 35),
     ], "quiz": ("Quiz — Paiement, livraison et retours", QUIZ_M3)},
    {"position": 4, "title": "Le cadre légal", "status": "published",
     "description": "Obligations légales, fiscalité et sécurité.",
     "lessons": [
         ("obligations", "Les obligations légales", "Mentions, CGV, prix, RGPD, cookies.", M4_L1, 35),
         ("fiscalite", "TVA, comptabilité et fiscalité", "Micro-entreprise, TVA, factures.", M4_L2, 30),
         ("confiance", "Sécurité et confiance", "Réassurance, sécurité, arnaques.", M4_L3, 30),
     ], "quiz": ("Quiz — Le cadre légal", QUIZ_M4)},
    {"position": 5, "title": "Vendre et grandir", "status": "published",
     "description": "Acquisition, conversion, fidélisation et pilotage.",
     "lessons": [
         ("acquisition", "Attirer ses premiers clients", "Réseau, réseaux sociaux, SEO, email, publicité.", M5_L1, 35),
         ("conversion", "Convertir et fidéliser", "Conversion, panier moyen, fidélité.", M5_L2, 30),
         ("piloter", "Piloter sa boutique et mini-projet", "Tableau de bord, rentabilité, croissance.", M5_L3, 40),
     ], "quiz": ("Quiz — Vendre et grandir", QUIZ_M5)},
]
