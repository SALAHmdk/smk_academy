"""Contenu de la formation « Vente et négociation » (SMK Academy).

Fil rouge : Samir, commercial junior chez Caisseo, une PME qui vend des logiciels de caisse et de
gestion aux commerçants (boulangeries, épiceries fines, salons de coiffure).
`scripts/build_seed.py --content vente_negociation --json` produit content/build/vente-negociation.json.
"""

COURSE = {
    "slug": "vente-negociation",
    "title": "Vente et négociation",
    "subtitle": "Convaincre et conclure.",
    "description": (
        "Apprenez les étapes d'une vente réussie : préparer, découvrir le besoin, argumenter, traiter "
        "les objections, conclure et fidéliser, puis négocier sans brader. Vous suivez Samir, commercial "
        "junior qui vend des logiciels de caisse aux commerçants. Chaque leçon propose des exercices "
        "corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Business et entrepreneuriat",
    "category_slug": "business-entrepreneuriat",
    "topic": "Vente",
    "cover_label": "Vente",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Préparer un rendez-vous et prospecter avec méthode",
        "Mener un entretien de découverte et reformuler le besoin",
        "Argumenter en bénéfices et traiter les objections",
        "Conclure une vente et fidéliser le client",
        "Négocier en préservant sa marge",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 80,
}

M1_L1 = r"""
## La vente, un métier d'écoute

On imagine souvent le vendeur comme quelqu'un qui parle beaucoup. Les meilleurs commerciaux font l'inverse : ils **écoutent** et posent des questions. Vendre, c'est aider un client à prendre une bonne décision pour lui, en lui montrant comment votre solution répond à son problème.

Samir vient d'intégrer Caisseo. Son produit : un logiciel de caisse avec gestion des stocks et fidélité client, vendu sous forme d'abonnement mensuel aux commerçants indépendants. Sa responsable lui confie un portefeuille de boulangeries et d'épiceries fines.

## Les étapes d'une vente

| Étape | Objectif |
|---|---|
| Préparation | Connaître le prospect et fixer l'objectif du rendez-vous |
| Prise de contact | Créer un climat de confiance dès les premières secondes |
| Découverte | Comprendre la situation, les problèmes, les enjeux |
| Argumentation | Montrer comment la solution répond au besoin exprimé |
| Traitement des objections | Lever les doutes |
| Conclusion | Obtenir l'engagement |
| Suivi et fidélisation | Faire réussir le client et développer la relation |

Les débutants sautent souvent la **découverte** pour passer directement à l'argumentation : ils présentent toutes les fonctions du produit, alors que le client ne s'intéresse qu'à deux d'entre elles.

## B2B et B2C

Samir vend aux **professionnels** (B2B). La décision y est plus rationnelle et réfléchie : retour sur investissement, fiabilité, accompagnement. Elle peut impliquer plusieurs personnes (le gérant, son associé, son comptable). En vente aux particuliers (B2C), la décision est souvent plus rapide et plus émotionnelle. Les principes de cette formation valent pour les deux, avec des adaptations.

## L'état d'esprit du commercial

- **Curiosité** : s'intéresser vraiment au métier du client.
- **Honnêteté** : ne jamais promettre ce que le produit ne fait pas. Une vente obtenue par une promesse fausse se transforme en résiliation et en mauvais avis.
- **Persévérance** : beaucoup de « non » précèdent un « oui ». Ce n'est pas un rejet personnel.
- **Rigueur** : noter chaque échange dans l'outil de gestion de la relation client (CRM).

## À retenir

- Vendre, c'est aider le client à décider, en écoutant plus qu'en parlant.
- Les étapes : préparation, contact, découverte, argumentation, objections, conclusion, suivi.
- La découverte est l'étape la plus souvent négligée.
- Honnêteté, curiosité, persévérance et rigueur sont les qualités clés.

## Exercices

### Exercice 1 — Identifier l'erreur

Samir arrive chez une boulangère et présente pendant vingt minutes les quinze fonctions du logiciel. Elle répond : « C'est très bien, je vais réfléchir. » Quelle étape a-t-il négligée et que devait-il faire ?

```solution-text
Il a sauté la découverte. Il aurait dû commencer par des questions : comment elle encaisse aujourd'hui,
ce qui lui fait perdre du temps, ses difficultés (stocks, fidélité, comptabilité). Il aurait ensuite
présenté uniquement les deux ou trois fonctions qui répondent à ses problèmes. « Je vais réfléchir »
signale souvent qu'aucun besoin précis n'a été relié à la solution.
```
"""

M1_L2 = r"""
## Préparer un rendez-vous

Un rendez-vous se gagne souvent **avant** d'y aller. Samir consacre quinze minutes à chaque préparation :

- **Le prospect** : type de commerce, taille, emplacement, avis en ligne, présence sur les réseaux.
- **L'historique** : a-t-il déjà été contacté ? Par qui ? Qu'a-t-il dit ? (le CRM le dit)
- **Les hypothèses de besoin** : une boulangerie avec une longue file le samedi a probablement un problème de rapidité d'encaissement.
- **L'objectif du rendez-vous** : pas forcément signer. Pour un premier rendez-vous, l'objectif peut être d'obtenir une démonstration avec l'associé.

## Fixer un objectif réaliste

Un objectif de rendez-vous doit être **précis et atteignable** :

```text
Flou : « Présenter Caisseo. »
Précis : « Comprendre ses trois principales difficultés et obtenir un essai gratuit
de 14 jours démarrant la semaine prochaine. »
```

Préparer aussi un **objectif de repli** : si l'essai n'est pas possible, obtenir un second rendez-vous avec la personne qui gère la comptabilité.

## Prospecter

Prospecter, c'est trouver de nouveaux clients potentiels. Les canaux de Samir :

| Canal | Exemple |
|---|---|
| Visite terrain | Passer dans une rue commerçante en dehors des heures de pointe |
| Téléphone | Appeler pour obtenir un rendez-vous de 20 minutes |
| Email et LinkedIn | Message personnalisé avec un bénéfice concret |
| Recommandation | Demander à un client satisfait trois commerçants à contacter |
| Salons professionnels | Salons de la boulangerie, de l'alimentation fine |

La **recommandation** est le canal le plus efficace : un prospect recommandé accorde plus facilement sa confiance.

## Le pitch d'introduction

En quelques secondes, il faut donner une raison d'écouter. Samir prépare une accroche centrée sur le client :

```text
« Bonjour, je suis Samir de Caisseo. Nous aidons les boulangeries à réduire l'attente
en caisse le samedi matin et à savoir chaque soir ce qu'il reste en stock. Auriez-vous
dix minutes en fin de matinée pour que je comprenne votre organisation ? »
```

On évite de parler d'abord de soi (« Caisseo est une entreprise fondée en… ») : le prospect veut savoir ce que cela lui apporte.

## À retenir

- Un rendez-vous se prépare : prospect, historique, hypothèses de besoin.
- L'objectif est précis et réaliste, avec un objectif de repli.
- Visite, téléphone, messages, recommandation et salons sont les canaux de prospection.
- L'accroche parle d'un bénéfice pour le client, pas de l'entreprise.

## Exercices

### Exercice 1 — Préparer un rendez-vous

Samir rencontre jeudi le gérant d'une épicerie fine qui vend aussi en ligne et propose des paniers garnis à Noël. Formulez deux hypothèses de besoin, un objectif principal et un objectif de repli.

```solution-text
Hypothèses : (1) difficulté à synchroniser les stocks entre la boutique et le site en ligne ;
(2) pic d'activité à Noël avec beaucoup de paniers garnis à préparer et à encaisser.
Objectif principal : valider ces difficultés et obtenir une démonstration de la synchronisation des stocks
avec ses données réelles la semaine suivante.
Objectif de repli : obtenir l'accord pour envoyer une étude de cas d'une épicerie similaire et un rappel
après Noël.
```
"""

M1_L3 = r"""
## Les premières secondes

L'impression se forme très vite. Quelques règles simples :

- **Être ponctuel**, voire légèrement en avance.
- **Respecter le contexte** : ne pas arriver chez un boulanger à 7 h 30 un samedi.
- **Se présenter clairement** : nom, entreprise, raison de la visite.
- **Remercier** pour le temps accordé et **annoncer le déroulé** : « Je vous propose de vous poser quelques questions sur votre organisation, puis, si c'est pertinent, de vous montrer comment d'autres boulangeries ont réglé ce problème. Cela vous convient ? »

Annoncer le déroulé rassure et donne au client le sentiment de garder la main.

## Créer la confiance

La confiance naît de signaux concrets :

- **l'écoute** réelle (prendre des notes, ne pas couper la parole) ;
- **la connaissance du métier** du client (vocabulaire, contraintes du fournil, rythme de la journée) ;
- **la transparence** (« Notre logiciel ne gère pas la paie, mais il exporte les données vers votre comptable ») ;
- **les preuves** (clients comparables, témoignages).

## Communication verbale et non verbale

Une grande partie du message passe par le ton et l'attitude. Samir veille à :

- un ton posé et un débit modéré ;
- un regard franc, une posture ouverte ;
- des mots simples, sans jargon technique (« synchronisation API » devient « vos ventes en ligne se mettent à jour toutes seules dans votre stock ») ;
- s'adapter au rythme du client : un gérant pressé veut l'essentiel, un autre aime prendre le temps.

## Le rendez-vous à distance

De plus en plus de rendez-vous se font en visioconférence. Bonnes pratiques : tester sa connexion, cadrer la caméra à hauteur des yeux, un fond neutre, partager uniquement la fenêtre utile, envoyer le lien et l'ordre du jour à l'avance, et regarder la caméra quand on parle.

## La synthèse et la prochaine étape

Chaque rendez-vous se termine par une **prochaine étape datée** : un essai, une démonstration, un devis, un rappel. Le jour même, Samir envoie un email de synthèse :

```text
Objet : Suite à notre échange - Boulangerie Les Blés d'Or
Merci pour votre accueil ce matin. Je retiens trois points : l'attente en caisse le samedi,
les invendus difficiles à suivre, et le souhait de fidéliser les clients du quartier.
Comme convenu, je reviens mardi 10 h avec la tablette de démonstration et vos produits
déjà saisis. Bonne journée, Samir
```

## À retenir

- Ponctualité, respect du contexte, présentation claire et annonce du déroulé.
- La confiance vient de l'écoute, de la connaissance du métier, de la transparence et des preuves.
- Ton, posture et vocabulaire simple comptent autant que le contenu.
- Chaque rendez-vous finit par une prochaine étape datée et un email de synthèse.

## Exercices

### Exercice 1 — Email de synthèse

Après un rendez-vous avec la gérante d'un salon de coiffure, Samir retient : rendez-vous notés sur un cahier, oublis de clientes, envie de vendre plus de produits de soin. Prochaine étape : démonstration du module de prise de rendez-vous lundi 14 h. Rédigez l'email.

```solution-text
« Objet : Suite à notre rencontre - Salon Hair'Monie
Bonjour Madame Diallo, merci pour votre accueil. Je retiens trois priorités : remplacer le cahier de
rendez-vous, réduire les oublis grâce aux rappels par SMS, et développer la vente de vos produits de soin.
Comme convenu, je vous présente lundi à 14 h le module de prise de rendez-vous, avec un exemple de rappel
automatique. Bonne journée, Samir »
```
"""

M2_L1 = r"""
## Le cœur de la vente : la découverte

La **découverte** consiste à comprendre la situation du client, ses problèmes et ce qu'ils lui coûtent. C'est l'étape qui fait la différence : un client qui a lui-même exprimé son problème est déjà à moitié convaincu.

## Questions ouvertes et fermées

| Type | Exemple | Usage |
|---|---|---|
| Ouverte | « Comment se passe l'encaissement le samedi matin ? » | Faire parler, explorer |
| Fermée | « Utilisez-vous une caisse enregistreuse ? » | Vérifier un fait |
| Alternative | « Préférez-vous un essai cette semaine ou la suivante ? » | Faire choisir |

On commence large avec des questions **ouvertes**, puis on précise.

## La méthode SPIN

Une méthode classique de vente consultative structure les questions en quatre familles :

- **Situation** : « Combien de clients servez-vous le samedi ? Comment suivez-vous vos stocks ? »
- **Problème** : « Qu'est-ce qui vous fait perdre du temps ? Qu'est-ce qui vous agace ? »
- **Implication** : « Que se passe-t-il quand la file s'allonge ? Combien de clients repartent ? Combien d'invendus jetez-vous chaque semaine ? »
- **Need-payoff** (bénéfice attendu) : « Si l'encaissement était deux fois plus rapide, qu'est-ce que cela changerait pour vous ? »

Les questions d'**implication** sont les plus puissantes : elles font prendre conscience du **coût** du problème. Une boulangère qui réalise qu'elle jette 40 € d'invendus par jour, soit plus de 1 000 € par mois, regarde le logiciel autrement.

## Écouter activement

- Laisser des **silences** : le client complète souvent sa pensée.
- **Prendre des notes** avec les mots du client.
- **Relancer** : « C'est-à-dire ? », « Pouvez-vous me donner un exemple ? »
- Ne pas interrompre pour argumenter dès qu'un problème apparaît : on garde ses arguments pour plus tard.

## Identifier le processus de décision

Avant de finir la découverte, Samir vérifie trois choses :

1. **Qui décide ?** (le gérant seul, avec un associé, avec le comptable)
2. **Quand ?** (urgence, contraintes de calendrier, fin de contrat avec l'ancien fournisseur)
3. **Avec quel budget ?** (même approximatif)

## À retenir

- La découverte fait exprimer au client ses problèmes et leur coût.
- On commence par des questions ouvertes, puis on précise.
- SPIN : situation, problème, implication, bénéfice attendu ; l'implication révèle le coût du problème.
- Écoute active et identification du décideur, du calendrier et du budget.

## Exercices

### Exercice 1 — Questions SPIN

Pour une épicerie fine qui vend en boutique et en ligne, rédigez une question de chaque type SPIN.

```solution-text
Situation : « Comment mettez-vous à jour le stock de votre site quand vous vendez en boutique ? »
Problème : « Vous est-il arrivé de vendre en ligne un produit qui n'était plus en stock ? »
Implication : « Que se passe-t-il dans ce cas ? Combien de temps passez-vous à prévenir et rembourser
le client, et quel effet sur vos avis ? »
Bénéfice attendu : « Si le stock se mettait à jour tout seul entre la boutique et le site, que
feriez-vous du temps gagné ? »
```
"""

M2_L2 = r"""
## Reformuler pour valider

Après la découverte, Samir **reformule** ce qu'il a compris. C'est une étape courte mais décisive :

```text
« Si je résume : le samedi, la file s'allonge et certains clients repartent ; vous jetez
environ 40 € d'invendus par jour parce que vous ne savez pas précisément ce qui se vend
selon les jours ; et vous aimeriez récompenser les habitués du quartier. Est-ce bien cela ?
Ai-je oublié quelque chose ? »
```

La reformulation montre que l'on a écouté, permet au client de corriger, et obtient un premier **« oui »**. La dernière question (« Ai-je oublié quelque chose ? ») fait souvent émerger un besoin caché.

## Hiérarchiser les besoins

Tous les besoins n'ont pas le même poids. Samir demande : « Parmi ces trois points, lequel est le plus important pour vous ? » Il construira son argumentation autour de la priorité du client, pas autour de la fonction préférée de Caisseo.

## Les motivations d'achat

Au-delà du besoin rationnel, les décisions sont influencées par des **motivations** personnelles. Une grille souvent utilisée en formation commerciale, **SONCAS**, en distingue six :

| Motivation | Ce que le client recherche | Exemple d'argument |
|---|---|---|
| Sécurité | Éviter les risques | « Vos données sont sauvegardées chaque nuit » |
| Orgueil | Être reconnu, à la pointe | « Les meilleures boulangeries du quartier l'utilisent » |
| Nouveauté | La modernité | « La dernière version intègre le paiement sans contact » |
| Confort | La simplicité | « Vos vendeuses le maîtrisent en une matinée » |
| Argent | Gagner ou économiser | « Moins d'invendus : le logiciel se rembourse en un mois » |
| Sympathie | La relation humaine | « Votre conseiller vous rend visite chaque trimestre » |

Repérer les motivations dominantes (par les mots employés, les questions posées) aide à choisir les arguments qui toucheront.

## Le besoin non exprimé

Parfois, le client ne voit pas un problème. Samir peut le faire émerger avec une question ou un exemple : « Certaines boulangeries ont découvert qu'elles perdaient 5 % de chiffre d'affaires à cause des erreurs de rendu de monnaie. Comment gérez-vous les écarts de caisse ? » On reste honnête : on ne crée pas un faux problème.

## À retenir

- La reformulation valide la compréhension, obtient un premier accord et révèle des besoins cachés.
- On fait hiérarchiser les besoins et on argumente sur la priorité du client.
- SONCAS : sécurité, orgueil, nouveauté, confort, argent, sympathie.
- On peut faire émerger un besoin non exprimé, sans jamais inventer un faux problème.

## Exercices

### Exercice 1 — Reformuler

Pendant la découverte, une gérante de salon de coiffure dit : « Je perds un temps fou au téléphone pour les rendez-vous, j'ai deux ou trois clientes par semaine qui oublient de venir, et je n'arrive pas à vendre mes shampoings. » Rédigez la reformulation de Samir.

```solution-text
« Si je comprends bien : les appels pour prendre rendez-vous vous interrompent pendant vos prestations,
deux ou trois rendez-vous non honorés par semaine vous font perdre du chiffre d'affaires, et vous aimeriez
développer la vente de vos produits de soin. C'est bien cela ? Lequel de ces points est le plus
important pour vous ? Ai-je oublié quelque chose ? »
```
"""

M2_L3 = r"""
## Du besoin à la solution

Une fois le besoin validé, Samir construit sa **proposition** : il ne présente que ce qui répond aux besoins exprimés, dans l'ordre de priorité du client. Les autres fonctions pourront être découvertes plus tard.

## Caractéristique, avantage, bénéfice

La méthode **CAB** transforme une caractéristique technique en bénéfice pour le client :

| Caractéristique (ce que c'est) | Avantage (ce que ça permet) | Bénéfice (ce que ça apporte au client) |
|---|---|---|
| Écran tactile avec boutons produits | Encaissement en deux touches | Une file qui avance deux fois plus vite le samedi |
| Rapport des ventes par heure | Savoir ce qui se vend et quand | Moins d'invendus, environ 1 000 € économisés par mois |
| Carte de fidélité intégrée | Récompenser automatiquement | Des habitués qui reviennent plus souvent |

Le client achète des **bénéfices**, pas des caractéristiques. « Écran 15 pouces » ne dit rien ; « vos vendeuses servent plus vite » parle immédiatement.

## Relier chaque argument au besoin

La formule la plus efficace reprend les mots du client :

```text
« Vous m'avez dit que des clients repartaient le samedi à cause de l'attente.
Avec les boutons produits, une vente se fait en deux touches : la boulangerie
Au Fournil a réduit son temps d'attente de moitié. »
```

Structure : **rappel du besoin, réponse, preuve**.

## Les preuves

Un argument sans preuve reste une promesse. Les preuves possibles :

- une **démonstration** sur les produits réels du client ;
- un **témoignage** ou une étude de cas d'un client comparable ;
- des **chiffres** vérifiables ;
- un **essai gratuit** ;
- des garanties (sans engagement, accompagnement à l'installation).

## La démonstration

La démonstration est un moment clé. Samir prépare les produits du client à l'avance, fait **manipuler** le client lui-même (« Essayez d'encaisser une baguette et deux croissants »), et ne montre que les fonctions utiles. Un client qui a touché l'outil se projette beaucoup plus facilement.

## À retenir

- On ne présente que ce qui répond aux besoins exprimés, par ordre de priorité.
- CAB : caractéristique, avantage, bénéfice ; le client achète des bénéfices.
- Un argument efficace rappelle le besoin, y répond et apporte une preuve.
- Démonstration personnalisée et manipulation par le client renforcent la conviction.

## Exercices

### Exercice 1 — Transformer en bénéfices

Transformez en bénéfices pour une épicerie fine ces deux caractéristiques : (a) synchronisation automatique du stock avec le site en ligne ; (b) export comptable mensuel.

```solution-text
(a) Avantage : le stock du site se met à jour à chaque vente en boutique. Bénéfice : vous ne vendez plus
en ligne un produit épuisé, vous évitez remboursements et avis négatifs, et vous gagnez le temps des
mises à jour manuelles.
(b) Avantage : les ventes du mois sont envoyées au comptable en un clic. Bénéfice : vous ne passez plus
vos dimanches à ressaisir les tickets et vous réduisez les erreurs et les frais de comptabilité.
```
"""

M3_L1 = r"""
## L'objection, un signe d'intérêt

Une **objection** est une réserve exprimée par le client : prix, timing, doute sur le produit, habitude. Ce n'est pas un refus : un client qui objecte s'intéresse encore. Le vrai danger, c'est le client poli qui ne dit rien et ne rappelle jamais.

## Les objections les plus fréquentes

| Objection | Ce qu'elle cache souvent |
|---|---|
| « C'est trop cher. » | La valeur n'est pas encore perçue, ou un vrai problème de budget |
| « Je n'ai pas le temps de changer. » | Peur de la complexité, du changement |
| « J'ai déjà un fournisseur. » | Habitude, peur de perdre ce qui fonctionne |
| « Je dois en parler à mon associé. » | Un autre décideur, ou un moyen poli de différer |
| « Je vais réfléchir. » | Un doute non exprimé |

## La méthode en quatre temps

1. **Écouter** jusqu'au bout, sans interrompre.
2. **Accueillir** : « Je comprends, c'est une question importante. » On ne contredit pas frontalement.
3. **Questionner** pour comprendre la vraie raison : « Trop cher par rapport à quoi ? »
4. **Répondre** avec un argument ou une preuve adaptés, puis **vérifier** : « Est-ce que cela répond à votre question ? »

```text
Client : « Je n'ai pas le temps de changer de caisse. »
Samir : « Je comprends, vous êtes déjà très pris. Qu'est-ce qui vous inquiète le plus :
la saisie des produits ou la formation de vos vendeuses ? »
Client : « La saisie, j'ai 150 produits. »
Samir : « Nous saisissons vos 150 produits pour vous à partir de votre ancienne caisse,
et la formation dure une matinée. Cela vous rassure-t-il ? »
```

## Anticiper

Les objections reviennent souvent. Samir tient une **liste des objections** rencontrées et des meilleures réponses, enrichie avec ses collègues. Il peut aussi traiter une objection prévisible **avant** qu'elle surgisse : « Vous vous demandez peut-être combien de temps prend l'installation… »

## L'objection « Je vais réfléchir »

Elle signale un doute non exprimé. Réponse possible : « Bien sûr, c'est une décision importante. Pour vous aider à réfléchir, qu'est-ce qui vous fait encore hésiter : le prix, l'installation ou autre chose ? » Si le client souhaite réellement du temps, on convient d'une **date de rappel** précise.

## À retenir

- Une objection est un signe d'intérêt, pas un refus.
- Écouter, accueillir, questionner, répondre, puis vérifier.
- On cherche la vraie raison derrière l'objection.
- Une liste partagée d'objections et de réponses prépare aux situations fréquentes.

## Exercices

### Exercice 1 — Traiter une objection

Un client dit : « J'ai déjà un fournisseur de caisse depuis dix ans, il marche très bien. » Rédigez la réponse de Samir en appliquant la méthode.

```solution-text
« Je comprends, dix ans de confiance, c'est précieux, et je ne vous propose pas de changer pour changer.
Qu'est-ce que votre caisse actuelle ne vous permet pas de faire aujourd'hui ? Par exemple, savez-vous
facilement quels produits restent invendus selon les jours ? » Si un manque apparaît, Samir montre la
réponse correspondante avec une preuve, puis demande si cela répond à la préoccupation.
Si aucun manque n'apparaît, il laisse une porte ouverte (rappel dans six mois) sans insister.
```
"""

M3_L2 = r"""
## L'objection prix

« C'est trop cher » est l'objection la plus fréquente. Elle mérite une méthode particulière, car la tentation est grande de baisser immédiatement le prix, ce qui détruit la marge et la crédibilité.

## Comprendre avant de répondre

« Trop cher » peut signifier :

- **par rapport au concurrent** : il faut alors comparer ce qui est comparable ;
- **par rapport à la valeur perçue** : la découverte ou l'argumentation n'ont pas montré assez de bénéfices ;
- **par rapport au budget disponible** : il faut adapter l'offre ou l'échéancier.

La question clé : « Trop cher par rapport à quoi ? »

## Raisonner en valeur et en retour sur investissement

Samir ramène la discussion à ce que le client gagne :

```text
Abonnement Caisseo : 69 € par mois.
Invendus réduits de 25 % sur 40 € par jour : 10 € par jour, soit environ 300 € par mois.
Clients qui ne repartent plus le samedi : au moins quelques ventes supplémentaires.
Le logiciel coûte 69 € et en rapporte plus de 300 : il est rentable dès le premier mois.
```

Les chiffres viennent de la **découverte** : ce sont ceux du client, pas des moyennes inventées.

## Fractionner et comparer

- **Ramener à l'unité** : « 69 € par mois, c'est un peu plus de 2 € par jour, moins qu'une baguette et un croissant. »
- **Comparer au coût du problème** : « Vous jetez 40 € d'invendus par jour. »
- **Comparer le total** et non seulement le prix : installation, formation, assistance, mises à jour incluses ou non.

## Adapter l'offre plutôt que baisser le prix

Si le budget est vraiment le frein, Samir propose de **modifier le contenu** plutôt que de brader :

| Option | Prix | Contenu |
|---|---|---|
| Essentielle | 49 € par mois | Caisse et stocks |
| Complète | 69 € par mois | Caisse, stocks et fidélité |

Le client choisit, la marge est préservée, et une montée en gamme reste possible plus tard.

## Ne pas s'excuser de son prix

Annoncer son prix avec assurance, sans formule d'excuse (« je sais que c'est un peu cher, mais… »), puis se taire et laisser le client réagir. Le silence après l'annonce du prix est souvent inconfortable, mais il est utile.

## À retenir

- Ne jamais baisser le prix immédiatement : comprendre d'abord « trop cher par rapport à quoi ».
- Raisonner en valeur et en retour sur investissement, avec les chiffres du client.
- Fractionner, comparer au coût du problème et au coût total.
- Adapter le contenu de l'offre plutôt que brader ; annoncer son prix avec assurance.

## Exercices

### Exercice 1 — Calculer un retour sur investissement

Un salon de coiffure perd trois rendez-vous non honorés par semaine, à 35 € en moyenne. Le module de rappels par SMS coûte 25 € par mois et réduit les oublis des deux tiers. Calculez le gain mensuel et rédigez l'argument de Samir.

```solution-text
Pertes actuelles : 3 x 35 € x 4 semaines = 420 € par mois. Réduction des deux tiers : 280 € récupérés.
Gain net : 280 - 25 = 255 € par mois.
Argument : « Vous m'avez dit perdre environ trois rendez-vous par semaine. Avec les rappels automatiques,
les salons comme le vôtre en récupèrent deux sur trois, soit environ 280 € par mois pour un module à 25 €.
Il se rembourse dès la première semaine. »
```
"""

M3_L3 = r"""
## Conclure : demander l'engagement

Beaucoup de ventes échouent simplement parce que le commercial **n'ose pas demander**. Conclure, c'est proposer clairement au client de passer à l'étape suivante : signer, démarrer un essai, fixer la date d'installation.

## Repérer les signaux d'achat

Le client envoie souvent des signaux :

- des questions pratiques : « Combien de temps pour l'installation ? », « Et si j'ai un problème le dimanche ? » ;
- une projection : « Mes vendeuses vont adorer », « On pourrait le mettre près de la vitrine » ;
- des signes non verbaux : il manipule la tablette, se penche, hoche la tête.

Quand ces signaux apparaissent, il est temps de conclure, sans continuer à argumenter.

## Les techniques de conclusion

| Technique | Exemple |
|---|---|
| Question directe | « On démarre l'installation lundi prochain ? » |
| Alternative | « Préférez-vous l'installation lundi ou mardi ? » |
| Récapitulatif | « Vous gagnez du temps en caisse, réduisez les invendus et fidélisez vos clients : on lance la mise en place ? » |
| Essai | « Je vous propose de l'essayer gratuitement 14 jours. » |

La technique de l'**alternative** fonctionne bien : le client choisit entre deux options positives.

## Les techniques à éviter

Certaines techniques sont **manipulatrices** et dangereuses pour la relation et, parfois, illégales : fausse urgence (« offre valable seulement aujourd'hui » si c'est faux), pression insistante, informations trompeuses sur le produit. Le Code de la consommation sanctionne les pratiques commerciales trompeuses ou agressives. Une vente forcée se transforme en résiliation et en mauvaise réputation.

## Après le « oui »

Une fois l'accord obtenu :

1. **Remercier** et confirmer ce qui a été décidé.
2. **Formaliser** rapidement : bon de commande, contrat, signature électronique.
3. **Expliquer la suite** : installation, formation, interlocuteur.
4. **Ne pas réargumenter** : continuer à vendre après le oui fait parfois naître des doutes.

## Accepter un « non »

Un refus clair est une information. Samir demande : « Qu'est-ce qui vous a fait choisir de ne pas avancer ? » Il note la réponse dans le CRM, remercie, et propose de garder le contact. Un « non » aujourd'hui peut devenir un « oui » dans six mois, si la relation est restée bonne.

## À retenir

- Conclure, c'est oser demander clairement l'étape suivante.
- Questions pratiques et projection sont des signaux d'achat.
- Question directe, alternative, récapitulatif ou essai ; jamais de manipulation.
- Après le oui : remercier, formaliser, expliquer la suite ; un non se comprend et se respecte.

## Exercices

### Exercice 1 — Repérer et conclure

Pendant la démonstration, la boulangère demande : « Et si la tablette tombe en panne un samedi ? » puis : « On pourrait la mettre à côté de la vitrine des gâteaux. » Que fait Samir ?

```solution-text
Ce sont deux signaux d'achat (question pratique et projection). Samir répond à la question (assistance
téléphonique le samedi et remplacement du matériel sous 24 heures, si c'est bien prévu par l'offre),
puis conclut sans réargumenter : « Préférez-vous que nous installions la caisse lundi ou mardi matin,
avant l'ouverture ? »
```
"""

M4_L1 = r"""
## Qu'est-ce que négocier ?

**Négocier**, c'est rechercher un accord entre deux parties qui ont des intérêts en partie différents. En vente, la négociation porte sur le prix, mais aussi sur les délais, la durée d'engagement, les services inclus, les conditions de paiement.

Samir négocie avec le gérant d'une chaîne de trois boulangeries, qui veut équiper ses trois boutiques et demande une remise importante.

## Position et intérêt

La distinction la plus utile de la négociation : la **position** (ce que l'on demande) et l'**intérêt** (pourquoi on le demande).

```text
Position du client : « Je veux 30 % de remise. »
Intérêts possibles : maîtriser son budget cette année, obtenir un traitement de grand compte,
être sûr que le logiciel convient avant de s'engager sur trois boutiques.
```

En travaillant sur les intérêts, on trouve des solutions que la simple bataille de positions ne permet pas : par exemple, un tarif progressif (une boutique d'abord, puis les deux autres), ou un engagement plus long contre une remise modérée.

## Préparer sa négociation

Samir prépare quatre éléments :

1. **Son objectif** : le résultat idéal réaliste (par exemple, 10 % de remise pour un engagement de 24 mois).
2. **Son point de rupture** : la limite en dessous de laquelle il ne signe pas (validée avec sa responsable).
3. **Sa meilleure solution de rechange** (souvent appelée MESORE ou BATNA en anglais) : que se passe-t-il si l'accord échoue ? Plus elle est bonne, plus on négocie sereinement.
4. **Ses monnaies d'échange** : ce qu'il peut concéder qui coûte peu à Caisseo mais a de la valeur pour le client (formation supplémentaire, installation offerte, matériel en prêt).

## La zone d'accord possible

Si le client est prêt à payer au maximum 190 € par mois pour trois boutiques et que Caisseo accepte au minimum 170 €, la **zone d'accord** se situe entre 170 et 190 €. Si le minimum du vendeur dépasse le maximum de l'acheteur, aucun accord n'est possible sans changer le contenu de l'offre.

## À retenir

- Négocier, c'est trouver un accord sur le prix, mais aussi sur les délais, services et conditions.
- Derrière chaque position se cache un intérêt ; travailler sur les intérêts ouvre des solutions.
- Préparer : objectif, point de rupture, solution de rechange, monnaies d'échange.
- La zone d'accord se situe entre le minimum du vendeur et le maximum de l'acheteur.

## Exercices

### Exercice 1 — Préparer une négociation

Le gérant des trois boulangeries demande 30 % de remise. Listez trois intérêts possibles derrière cette position et trois monnaies d'échange que Samir peut proposer.

```solution-text
Intérêts possibles : tenir le budget d'investissement de l'année ; être traité comme un client important ;
limiter le risque si le logiciel ne convient pas dans les trois boutiques.
Monnaies d'échange : installation et formation offertes dans les trois boutiques ; un démarrage dans une
boutique pilote avant d'étendre ; un engagement de 24 mois contre une remise modérée ; un interlocuteur
dédié. Chacune coûte peu à Caisseo mais répond à un intérêt du client.
```
"""

M4_L2 = r"""
## La règle d'or : ne rien donner sans contrepartie

Chaque concession doit être **échangée** contre quelque chose. Sinon, le client apprend qu'il suffit de demander pour obtenir, et il redemandera.

```text
« Je peux vous accorder l'installation offerte dans les trois boutiques, si vous vous
engagez sur 24 mois au lieu de 12. »
```

La formule « **si vous… alors je…** » rend l'échange explicite.

## Concéder lentement et de moins en moins

Les concessions doivent être :

- **petites** et **décroissantes** (5 %, puis 2 %, puis 1 %) : le client comprend qu'on approche de la limite ;
- **justifiées** : chaque concession a une raison (volume, durée, paiement anticipé) ;
- **conditionnelles** : elles ne valent que si l'accord est conclu dans son ensemble.

Une grosse remise accordée d'emblée laisse croire qu'il y avait beaucoup de marge, et le client en demandera davantage.

## Ancrer la discussion

Le premier chiffre posé sur la table influence toute la négociation : c'est l'**ancrage**. Samir présente d'abord l'offre complète à son prix normal, avec sa valeur, avant toute discussion de remise. S'il commençait par « on peut faire un geste », il ancrerait la discussion sur une remise.

## Gérer les tactiques de l'acheteur

| Tactique | Réponse |
|---|---|
| « Votre concurrent est 30 % moins cher. » | Comparer le contenu réel des deux offres, ligne par ligne |
| Ultimatum (« c'est oui maintenant ou jamais ») | Garder son calme, rappeler son point de rupture, accepter de perdre la vente si nécessaire |
| Grignotage en fin de négociation (« et vous m'offrez aussi… ») | « Je peux l'ajouter si… » ou rappeler que l'accord est équilibré |
| Silence prolongé | Ne pas combler le silence par une nouvelle concession |

## Conclure la négociation

Quand un accord se dessine, Samir **récapitule** tous les points (prix, durée, services, dates) et les fait valider, puis les formalise par écrit. Un accord oral flou crée des malentendus. Une négociation réussie laisse les deux parties satisfaites : le client a obtenu des avantages, Caisseo a préservé sa marge et gagné un client durable.

## À retenir

- Ne rien concéder sans contrepartie : « si vous… alors je… ».
- Concessions petites, décroissantes, justifiées et conditionnelles.
- Le premier chiffre ancre la négociation : présentez la valeur avant toute remise.
- Répondre calmement aux tactiques de l'acheteur et récapituler l'accord par écrit.

## Exercices

### Exercice 1 — Formuler une contrepartie

Le client demande en fin de négociation : « Et vous m'offrez aussi le deuxième écran pour la boutique principale ? » Rédigez la réponse de Samir.

```solution-text
« Je comprends que ce deuxième écran vous serait utile pour les jours d'affluence. Je peux vous l'inclure
si nous fixons ensemble l'installation des trois boutiques avant la fin du mois. Sinon, je vous propose
de garder l'accord tel que nous l'avons construit, qui inclut déjà l'installation et la formation offertes. »
La concession est échangée contre une contrepartie (calendrier), ou refusée calmement.
```
"""

M4_L3 = r"""
## Une relation, pas une transaction

La vente ne s'arrête pas à la signature. Pour un abonnement comme Caisseo, le client peut résilier : la **satisfaction** après la vente conditionne le chiffre d'affaires sur la durée. Un client fidèle coûte bien moins cher à conserver qu'un nouveau client à conquérir, et il recommande.

## Réussir le démarrage

Les premières semaines sont décisives :

1. **Installation** à la date promise, sans mauvaise surprise.
2. **Formation** adaptée aux vendeuses, sur leurs vrais produits.
3. **Appel à J+7** : « Comment se passent vos premiers jours ? Une question ? »
4. **Bilan à J+30** : les premiers résultats (temps d'attente, invendus) comparés aux objectifs exprimés en découverte.

Rappeler au client les problèmes qu'il avait et les résultats obtenus renforce sa satisfaction.

## Gérer une réclamation

Un problème bien traité peut renforcer la fidélité. La méthode :

- **écouter** sans se justifier ;
- **s'excuser** pour la gêne ;
- **agir** vite et tenir le client informé ;
- **vérifier** ensuite que le problème est résolu.

## Développer le compte

Un client satisfait peut avoir d'autres besoins : un module supplémentaire, une deuxième boutique. On parle de **vente additionnelle** (ajouter un produit complémentaire, en anglais *cross-selling*) et de **montée en gamme** (passer à une offre supérieure, *upselling*). Ces propositions doivent répondre à un vrai besoin : proposer la fidélité à une boulangère qui l'a demandée en découverte est utile, pas insistant.

## La recommandation

Le meilleur moment pour demander une recommandation est après un résultat positif :

```text
« Je suis ravi que vos invendus aient baissé ce mois-ci. Connaissez-vous deux ou trois
commerçants du quartier qui pourraient avoir le même besoin ? Puis-je leur dire
que je viens de votre part ? »
```

## Suivre son activité

Samir suit chaque semaine ses indicateurs : nombre de rendez-vous, taux de transformation (rendez-vous vers signatures), panier moyen, taux de résiliation de ses clients. Ces chiffres montrent où progresser : beaucoup de rendez-vous et peu de signatures signalent un problème de découverte ou de conclusion.

## À retenir

- La satisfaction après la vente conditionne le chiffre d'affaires et la recommandation.
- Installation, formation, appel à J+7 et bilan à J+30 réussissent le démarrage.
- Une réclamation se traite par l'écoute, les excuses, l'action rapide et la vérification.
- Vente additionnelle et recommandation reposent sur de vrais besoins et des résultats obtenus.

## Exercices

### Exercice 1 — Bilan à J+30

En découverte, la boulangère avait dit : attente trop longue le samedi, 40 € d'invendus par jour, envie de fidéliser. Après un mois, l'attente a baissé de moitié et les invendus sont passés à 28 € par jour. Rédigez les trois phrases clés du bilan de Samir.

```solution-text
« Il y a un mois, vous m'aviez parlé de l'attente du samedi et de 40 € d'invendus par jour. Aujourd'hui,
l'attente a été divisée par deux et vos invendus sont à 28 € par jour, soit environ 360 € économisés ce
mois-ci. Vous m'aviez aussi parlé de fidéliser vos habitués : voulez-vous que nous activions la carte de
fidélité le mois prochain ? »
```
"""

M5_L1 = r"""
## Le téléphone, un outil puissant

Malgré les emails et les réseaux, le **téléphone** reste très efficace pour obtenir un rendez-vous ou relancer un devis. Il permet un vrai échange, rapide et personnel. Beaucoup de débutants le redoutent : une bonne préparation change tout.

## Structure d'un appel de prise de rendez-vous

```text
1. Présentation : « Bonjour, Samir de Caisseo. »
2. Vérifier la disponibilité : « Vous avez deux minutes ? »
3. Accroche : « Nous aidons les boulangeries à réduire l'attente en caisse le samedi et les invendus. »
4. Question : « Comment gérez-vous vos encaissements le samedi matin ? »
5. Proposition : « Je passe dans votre quartier jeudi. Je vous propose 20 minutes à 11 h ou 15 h ? »
6. Confirmation : date, heure, envoi d'un SMS de confirmation.
```

L'objectif de l'appel est le **rendez-vous**, pas la vente. Vouloir tout expliquer au téléphone fait perdre l'occasion.

## Le barrage

Souvent, une autre personne répond (vendeuse, assistante). On la respecte : on se présente, on explique brièvement la raison de l'appel et on demande le meilleur moment pour joindre le gérant. Être courtois avec la personne qui répond est aussi une question de respect, et elle peut devenir une alliée.

## Les objections au téléphone

| Objection | Réponse |
|---|---|
| « Je n'ai pas le temps. » | « Je comprends. Quel serait le meilleur moment pour vous rappeler deux minutes ? » |
| « Envoyez-moi une documentation. » | « Avec plaisir. Pour vous envoyer ce qui vous concerne, une question : … » |
| « Ça ne m'intéresse pas. » | « Je comprends. Puis-je vous demander comment vous gérez aujourd'hui… ? » puis respecter un refus clair |

## Respecter les règles

Le démarchage téléphonique est encadré. Vers les **particuliers**, il faut notamment respecter la liste d'opposition **Bloctel** et des jours et horaires autorisés. Vers les **professionnels**, les règles sont plus souples, mais il faut rester respectueux, ne pas harceler et respecter une demande de ne plus être appelé. Vérifiez les règles en vigueur sur service-public.fr ou economie.gouv.fr.

## Gérer son énergie

Samir regroupe ses appels sur des plages de 45 minutes, se lève pour parler (la voix est plus dynamique), sourit (cela s'entend), et note chaque appel dans le CRM. Il suit son ratio appels vers rendez-vous pour mesurer ses progrès.

## À retenir

- Le téléphone sert à obtenir un rendez-vous, pas à tout vendre.
- Structure : présentation, disponibilité, accroche, question, proposition, confirmation.
- La personne qui répond se respecte et peut devenir une alliée.
- Le démarchage est encadré, notamment vers les particuliers (Bloctel, horaires).

## Exercices

### Exercice 1 — Préparer un script d'appel

Rédigez le script d'un appel de Samir à la gérante d'un salon de coiffure pour obtenir une démonstration du module de prise de rendez-vous en ligne.

```solution-text
« Bonjour, Samir de Caisseo. Je vous appelle à un mauvais moment ? (si non) Nous aidons les salons de
coiffure à recevoir leurs rendez-vous en ligne et à réduire les oublis grâce à des rappels par SMS.
Comment prenez-vous vos rendez-vous aujourd'hui ? (écoute) Je vous propose de vous montrer en 20 minutes
comment fonctionne la prise de rendez-vous en ligne : lundi 14 h ou mardi 10 h, qu'est-ce qui vous arrange ?
Parfait, je vous envoie une confirmation par SMS. »
```
"""

M5_L2 = r"""
## L'outil de gestion de la relation client

Le **CRM** (*customer relationship management*) centralise les informations sur les prospects et clients : coordonnées, historique des échanges, rendez-vous, devis, besoins exprimés, prochaine action. Même un tableur bien tenu peut faire office de CRM au début.

Samir y note après chaque échange : la date, ce qui a été dit, les besoins identifiés, la prochaine étape et sa date. Ainsi, s'il est absent, un collègue peut reprendre le dossier sans rien redemander au client.

## Le pipeline des ventes

Le **pipeline** (ou tunnel de vente) montre où en est chaque opportunité :

| Étape | Nombre d'opportunités | Montant potentiel |
|---|---|---|
| Premier contact | 40 | — |
| Rendez-vous réalisé | 18 | — |
| Démonstration | 10 | 8 280 € par an |
| Devis envoyé | 6 | 4 968 € par an |
| Signé | 3 | 2 484 € par an |

Ce tableau permet de **prévoir** les ventes et de repérer les blocages : ici, beaucoup de premiers contacts mais seulement 45 % deviennent des rendez-vous.

## Organiser sa semaine

Samir structure sa semaine :

- **lundi matin** : revue du pipeline et planification ;
- **mardi à jeudi** : rendez-vous terrain regroupés par quartier ;
- **fins de matinée** : appels de prospection ;
- **vendredi** : relances de devis, mises à jour du CRM, préparation de la semaine suivante.

## Relancer un devis

Un devis sans relance est souvent un devis perdu. Samir relance à J+3 par téléphone (« Avez-vous pu le parcourir ? Des questions ? »), puis à J+8 si besoin. Il rappelle les bénéfices exprimés par le client et propose une prochaine étape concrète.

## Les données personnelles

Un CRM contient des données personnelles : il est soumis au **RGPD**. Ne collecter que ce qui est utile, sécuriser l'accès, ne pas noter de commentaires désobligeants ou sensibles, et supprimer les données des prospects inactifs au bout d'une durée raisonnable (la CNIL recommande en général trois ans après le dernier contact pour un prospect).

## À retenir

- Le CRM centralise l'historique et la prochaine action de chaque prospect.
- Le pipeline permet de prévoir les ventes et de repérer les étapes bloquantes.
- Une semaine organisée regroupe rendez-vous, appels, relances et mises à jour.
- Un devis se relance ; le CRM respecte le RGPD.

## Exercices

### Exercice 1 — Analyser un pipeline

Le pipeline de Samir sur un mois : 50 premiers contacts, 10 rendez-vous, 8 démonstrations, 7 devis, 2 signatures. Où se situe le principal blocage et que lui conseillez-vous ?

```solution-text
Deux points faibles : le passage du premier contact au rendez-vous (20 % seulement) et la conversion des
devis en signatures (2 sur 7). Priorité : retravailler l'accroche et l'appel de prise de rendez-vous, et
mettre en place une relance systématique des devis à J+3 et J+8, en vérifiant que la découverte a bien
chiffré le coût du problème avant d'envoyer un devis.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez préparer et simuler **une vente complète**, de la préparation à la conclusion. Choisissez un produit ou service que vous connaissez (votre entreprise, un projet personnel, ou Caisseo). Si possible, faites la simulation à deux, l'un jouant le client. Prévoyez environ une heure et demie.

## Étape 1 : préparation

- Décrivez le prospect (activité, taille, situation).
- Formulez deux hypothèses de besoin.
- Fixez un objectif principal et un objectif de repli.
- Rédigez votre accroche en deux phrases.

## Étape 2 : guide de découverte

Préparez au moins huit questions selon la méthode SPIN (deux par famille), dont au moins deux questions d'implication qui chiffrent le coût du problème.

## Étape 3 : argumentation

Préparez trois arguments au format **rappel du besoin, réponse, preuve**, en transformant chaque caractéristique en bénéfice (méthode CAB).

## Étape 4 : objections

Listez les quatre objections les plus probables (dont le prix) et vos réponses en quatre temps (écouter, accueillir, questionner, répondre). Pour le prix, préparez un calcul de retour sur investissement.

## Étape 5 : conclusion et négociation

- Choisissez votre technique de conclusion.
- Préparez votre négociation : objectif, point de rupture, solution de rechange, trois monnaies d'échange.

## Étape 6 : simulation et auto-évaluation

Après la simulation, évaluez-vous sur dix points : préparation, accroche, part de parole du client, questions d'implication, reformulation, arguments en bénéfices, traitement des objections, demande d'engagement, absence de concession gratuite, prochaine étape datée.

## À retenir

- Une vente se prépare entièrement : prospect, objectifs, découverte, arguments, objections, conclusion.
- La simulation à deux est le meilleur entraînement.
- L'auto-évaluation sur dix critères montre où progresser.

## Corrigé indicatif

```solution-text
Une préparation réussie contient : un prospect décrit précisément ; des objectifs principal et de repli
réalistes ; une accroche centrée sur un bénéfice ; huit questions SPIN dont deux qui chiffrent le coût du
problème ; trois arguments CAB avec preuve ; quatre objections traitées, dont un calcul de retour sur
investissement pour le prix ; une conclusion par alternative ; une préparation de négociation avec monnaies
d'échange. Pendant la simulation, le client doit parler la majorité du temps pendant la découverte, et
l'entretien doit finir par une prochaine étape datée.
```

Bravo : vous maîtrisez maintenant les étapes d'une vente et d'une négociation réussies.
"""

QUIZ_M1 = [
    ("single", "Que font avant tout les meilleurs commerciaux ?", None,
     ["Ils parlent beaucoup", "Ils écoutent et posent des questions", "Ils baissent leurs prix", "Ils insistent"], [1],
     "Vendre, c'est aider le client à décider : cela passe d'abord par l'écoute et les questions."),
    ("single", "Quelle étape les débutants sautent-ils le plus souvent ?", None,
     ["La préparation", "La découverte", "La conclusion", "Le suivi"], [1],
     "Ils passent directement à l'argumentation et présentent toutes les fonctions au lieu de comprendre le besoin."),
    ("multiple", "Quelles qualités sont essentielles au commercial ?", None,
     ["Curiosité", "Honnêteté", "Persévérance", "Promettre ce que le produit ne fait pas"], [0, 1, 2],
     "Une promesse fausse se transforme en résiliation et en mauvaise réputation."),
    ("single", "Quel est un objectif de rendez-vous bien formulé ?", None,
     ["Présenter l'entreprise", "Obtenir un essai de 14 jours démarrant la semaine prochaine", "Faire bonne impression",
      "Parler du produit"], [1],
     "Un objectif précis et réaliste guide l'entretien ; on prévoit aussi un objectif de repli."),
    ("single", "Quel canal de prospection est généralement le plus efficace ?", None,
     ["L'annuaire", "La recommandation d'un client satisfait", "Le courrier non ciblé", "La publicité radio"], [1],
     "Un prospect recommandé accorde plus facilement sa confiance."),
    ("single", "Une bonne accroche parle d'abord :", None,
     ["De l'histoire de l'entreprise", "D'un bénéfice pour le client", "Du prix", "Des concurrents"], [1],
     "Le prospect veut savoir ce que cela lui apporte avant de s'intéresser à l'entreprise."),
    ("single", "Pourquoi annoncer le déroulé du rendez-vous ?", None,
     ["Pour gagner du temps", "Pour rassurer et laisser au client le sentiment de garder la main", "Par obligation légale",
      "Pour éviter les questions"], [1],
     "Annoncer le déroulé et demander l'accord installe un climat de confiance."),
    ("multiple", "Qu'est-ce qui crée la confiance ?", None,
     ["L'écoute réelle", "La connaissance du métier du client", "La transparence sur les limites du produit", "Le jargon technique"], [0, 1, 2],
     "Le jargon éloigne le client ; l'écoute, la connaissance du métier et la transparence rapprochent."),
    ("single", "Comment se termine chaque rendez-vous ?", None,
     ["Par une poignée de main seulement", "Par une prochaine étape datée", "Par une remise", "Par une documentation"], [1],
     "Une prochaine étape datée et un email de synthèse maintiennent la dynamique."),
    ("true_false", "En B2B, la décision peut impliquer plusieurs personnes.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : gérant, associé ou comptable peuvent participer ; il faut identifier tous les décideurs."),
]

QUIZ_M2 = [
    ("single", "Quel est le but de la découverte ?", None,
     ["Présenter le produit", "Faire exprimer au client ses problèmes et leur coût", "Annoncer le prix", "Signer"], [1],
     "Un client qui a exprimé son problème et son coût est déjà à moitié convaincu."),
    ("single", "« Comment se passe l'encaissement le samedi ? » est une question :", None,
     ["Fermée", "Ouverte", "Alternative", "Rhétorique"], [1],
     "Une question ouverte fait parler le client et explore sa situation."),
    ("single", "Dans SPIN, que font les questions d'implication ?", None,
     ["Décrire la situation", "Faire prendre conscience du coût du problème", "Annoncer le prix", "Conclure"], [1],
     "Elles chiffrent les conséquences du problème : clients perdus, invendus, temps."),
    ("multiple", "Que faut-il identifier avant de finir la découverte ?", None,
     ["Qui décide", "Le calendrier", "Le budget approximatif", "La couleur préférée du client"], [0, 1, 2],
     "Décideur, calendrier et budget évitent les mauvaises surprises au moment de conclure."),
    ("single", "À quoi sert la reformulation ?", None,
     ["À gagner du temps", "À valider la compréhension et obtenir un premier accord", "À contredire le client", "À annoncer le prix"], [1],
     "Elle montre l'écoute, permet de corriger et fait souvent émerger un besoin caché."),
    ("single", "Que signifie le A de SONCAS ?", None,
     ["Attention", "Argent", "Autorité", "Ambition"], [1],
     "SONCAS : sécurité, orgueil, nouveauté, confort, argent, sympathie."),
    ("single", "Faire émerger un besoin non exprimé est acceptable si :", None,
     ["On invente un faux problème", "Le problème existe réellement", "Le client est pressé", "On vend plus cher"], [1],
     "On peut révéler un vrai problème que le client ne voyait pas, jamais en inventer un."),
    ("single", "Dans la méthode CAB, que représente le B ?", None,
     ["Le budget", "Le bénéfice pour le client", "Le besoin du vendeur", "La boutique"], [1],
     "Caractéristique, avantage, bénéfice : le client achète des bénéfices."),
    ("single", "Quelle est la structure d'un argument efficace ?", None,
     ["Prix, remise, signature", "Rappel du besoin, réponse, preuve", "Histoire, chiffres, slogan", "Question, silence, départ"], [1],
     "On reprend les mots du client, on y répond et on apporte une preuve."),
    ("true_false", "Pendant une démonstration, il vaut mieux montrer toutes les fonctions du produit.", None,
     ["Vrai", "Faux"], [1],
     "Faux : on montre uniquement les fonctions utiles, sur les données du client, en le faisant manipuler."),
]

QUIZ_M3 = [
    ("single", "Que signale une objection ?", None,
     ["Un refus définitif", "Un intérêt encore présent", "Une impolitesse", "Une fin d'entretien"], [1],
     "Un client qui objecte s'intéresse encore ; le silence poli est plus inquiétant."),
    ("single", "Quelle est la première étape du traitement d'une objection ?", None,
     ["Contredire", "Écouter jusqu'au bout", "Baisser le prix", "Changer de sujet"], [1],
     "On écoute sans interrompre, puis on accueille, questionne, répond et vérifie."),
    ("single", "Face à « C'est trop cher », quelle question poser ?", None,
     ["« Combien voulez-vous ? »", "« Trop cher par rapport à quoi ? »", "« Vous plaisantez ? »", "« On fait 30 % ? »"], [1],
     "Comprendre la comparaison (concurrent, valeur perçue, budget) oriente la bonne réponse."),
    ("single", "Abonnement 69 €/mois, économies de 300 €/mois : quel argument utiliser ?", None,
     ["Le prix est bas", "Le retour sur investissement dès le premier mois", "La couleur de l'écran", "L'ancienneté de l'entreprise"], [1],
     "Le logiciel rapporte plus qu'il ne coûte : on raisonne en valeur avec les chiffres du client."),
    ("single", "Si le budget est vraiment insuffisant, que faire ?", None,
     ["Brader immédiatement", "Adapter le contenu de l'offre", "Abandonner le client", "Mentir sur le prix"], [1],
     "Une offre allégée préserve la marge et laisse une montée en gamme possible plus tard."),
    ("multiple", "Quels sont des signaux d'achat ?", None,
     ["« Combien de temps pour l'installation ? »", "« Mes vendeuses vont adorer »", "Le client manipule le produit",
      "Le client regarde sa montre et se lève"], [0, 1, 2],
     "Questions pratiques, projection et manipulation montrent que le client se voit déjà utiliser la solution."),
    ("single", "« Préférez-vous l'installation lundi ou mardi ? » est une conclusion par :", None,
     ["Question directe", "Alternative", "Récapitulatif", "Ultimatum"], [1],
     "L'alternative fait choisir entre deux options positives."),
    ("true_false", "Une fausse urgence (« offre valable aujourd'hui seulement », si c'est faux) est une bonne technique de conclusion.", None,
     ["Vrai", "Faux"], [1],
     "Faux : c'est une pratique trompeuse, qui détruit la confiance et peut être sanctionnée."),
    ("single", "Après le « oui » du client, que faut-il éviter ?", None,
     ["Remercier", "Formaliser", "Réargumenter longuement", "Expliquer la suite"], [2],
     "Continuer à vendre après l'accord peut faire naître des doutes."),
    ("single", "Face à un refus clair, que fait le commercial ?", None,
     ["Il insiste", "Il demande la raison, la note et garde le contact", "Il se fâche", "Il supprime le contact"], [1],
     "Un refus est une information ; un non aujourd'hui peut devenir un oui plus tard."),
]

QUIZ_M4 = [
    ("single", "Sur quoi porte une négociation commerciale ?", None,
     ["Uniquement le prix", "Le prix, mais aussi les délais, services, durée et conditions", "La couleur du logo", "Le salaire du vendeur"], [1],
     "Tous ces éléments sont des leviers pour construire un accord équilibré."),
    ("single", "Quelle est la différence entre position et intérêt ?", None,
     ["Aucune", "La position est ce qu'on demande, l'intérêt est pourquoi on le demande", "L'intérêt est le taux bancaire",
      "La position est l'emplacement du magasin"], [1],
     "Travailler sur les intérêts ouvre des solutions que la bataille de positions empêche."),
    ("multiple", "Que faut-il préparer avant une négociation ?", None,
     ["Son objectif", "Son point de rupture", "Ses monnaies d'échange", "Une remise maximale annoncée d'emblée"], [0, 1, 2],
     "On prépare objectif, limite, solution de rechange et concessions possibles, sans les dévoiler d'emblée."),
    ("single", "Qu'est-ce qu'une monnaie d'échange ?", None,
     ["Une devise étrangère", "Une concession qui coûte peu au vendeur mais a de la valeur pour le client",
      "Un pourboire", "Une pénalité"], [1],
     "Formation, installation offerte ou interlocuteur dédié sont des exemples."),
    ("single", "Le vendeur accepte au minimum 170 €, l'acheteur paie au maximum 190 €. La zone d'accord est :", None,
     ["Inexistante", "Entre 170 et 190 €", "Au-dessus de 190 €", "En dessous de 170 €"], [1],
     "La zone d'accord se situe entre le minimum du vendeur et le maximum de l'acheteur."),
    ("single", "Quelle est la règle d'or des concessions ?", None,
     ["Tout accorder vite", "Ne rien donner sans contrepartie", "Ne jamais rien concéder", "Concéder plus à chaque fois"], [1],
     "La formule « si vous… alors je… » rend l'échange explicite."),
    ("single", "Comment doivent évoluer les concessions ?", None,
     ["De plus en plus grandes", "Petites et décroissantes", "Toutes identiques", "Aléatoires"], [1],
     "Des concessions décroissantes signalent qu'on approche de la limite."),
    ("single", "Qu'est-ce que l'ancrage ?", None,
     ["Le premier chiffre posé, qui influence la suite", "Un contrat long", "Une clause de résiliation", "Un salon professionnel"], [0],
     "Présenter d'abord l'offre à son prix normal avec sa valeur évite d'ancrer la discussion sur une remise."),
    ("single", "Face au grignotage en fin de négociation, que répondre ?", None,
     ["Accepter tout", "« Je peux l'ajouter si… » ou rappeler l'équilibre de l'accord", "Rompre immédiatement", "Ignorer"], [1],
     "On échange la demande contre une contrepartie ou on la refuse calmement."),
    ("multiple", "Que comprend un bon démarrage après la vente ?", None,
     ["Installation à la date promise", "Appel à J+7", "Bilan à J+30 avec les résultats", "Disparaître jusqu'au renouvellement"], [0, 1, 2],
     "Le suivi des premières semaines conditionne la satisfaction et la fidélité."),
]

QUIZ_M5 = [
    ("single", "Quel est l'objectif d'un appel de prospection ?", None,
     ["Signer au téléphone", "Obtenir un rendez-vous", "Lire la documentation", "Annoncer le prix"], [1],
     "Vouloir tout expliquer au téléphone fait perdre l'occasion du rendez-vous."),
    ("single", "Comment traiter la personne qui répond à la place du gérant ?", None,
     ["L'ignorer", "Avec respect : se présenter et demander le meilleur moment", "Insister pour passer", "Raccrocher"], [1],
     "La personne qui répond se respecte et peut devenir une alliée."),
    ("single", "Vers les particuliers, quelle liste d'opposition au démarchage faut-il respecter ?", None,
     ["Bloctel", "Le RCS", "Le cadastre", "Le registre des marques"], [0],
     "Bloctel recense les consommateurs qui refusent le démarchage téléphonique."),
    ("single", "Qu'est-ce qu'un CRM ?", None,
     ["Un logiciel de dessin", "Un outil qui centralise les informations et l'historique des clients", "Un contrat", "Une remise"], [1],
     "Il permet à chacun de reprendre un dossier sans redemander les informations au client."),
    ("single", "À quoi sert le pipeline des ventes ?", None,
     ["À décorer le bureau", "À prévoir les ventes et repérer les étapes bloquantes", "À calculer les impôts", "À recruter"], [1],
     "Le nombre d'opportunités par étape montre où les prospects se perdent."),
    ("single", "Quand relancer un devis ?", None,
     ["Jamais", "Vers J+3 puis J+8", "Après six mois", "Toutes les heures"], [1],
     "Un devis sans relance est souvent un devis perdu ; deux relances courtoises sont raisonnables."),
    ("multiple", "Quelles règles RGPD s'appliquent à un CRM ?", None,
     ["Ne collecter que l'utile", "Sécuriser l'accès", "Supprimer les prospects inactifs après une durée raisonnable",
      "Noter des commentaires désobligeants"], [0, 1, 2],
     "Minimisation, sécurité et durée de conservation limitée ; aucun commentaire désobligeant ou sensible."),
    ("single", "Beaucoup de rendez-vous mais peu de signatures indique surtout :", None,
     ["Un problème de prospection", "Un problème de découverte ou de conclusion", "Un prix trop bas", "Trop de clients"], [1],
     "Le taux de transformation mesure la qualité de l'entretien de vente lui-même."),
    ("true_false", "Se lever et sourire pendant un appel rend la voix plus dynamique.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : la posture et le sourire s'entendent dans la voix."),
    ("single", "Dans l'auto-évaluation d'une simulation, quel critère concerne la découverte ?", None,
     ["Les questions d'implication", "La couleur de la présentation", "La longueur du devis", "Le nombre d'emails"], [0],
     "Les questions d'implication chiffrent le coût du problème, cœur de la découverte."),
]

MODULES = [
    {"position": 1, "title": "Les fondamentaux de la vente", "status": "published",
     "description": "Les étapes d'une vente, la préparation et la prise de contact.",
     "lessons": [
         ("etapes-vente", "Les étapes d'une vente", "Écoute, étapes, état d'esprit.", M1_L1, 20),
         ("preparer-prospecter", "Préparer et prospecter", "Objectifs, canaux, accroche.", M1_L2, 25),
         ("premier-contact", "Le premier contact", "Confiance, communication, synthèse.", M1_L3, 20),
     ], "quiz": ("Quiz — Les fondamentaux de la vente", QUIZ_M1)},
    {"position": 2, "title": "Découvrir et argumenter", "status": "published",
     "description": "Questions, reformulation, motivations et argumentation en bénéfices.",
     "lessons": [
         ("decouverte", "La découverte", "Questions ouvertes, méthode SPIN.", M2_L1, 25),
         ("reformuler", "Reformuler et comprendre les motivations", "Reformulation, SONCAS.", M2_L2, 20),
         ("argumenter", "Argumenter en bénéfices", "CAB, preuves, démonstration.", M2_L3, 25),
     ], "quiz": ("Quiz — Découvrir et argumenter", QUIZ_M2)},
    {"position": 3, "title": "Objections et conclusion", "status": "published",
     "description": "Traiter les objections, l'objection prix, conclure la vente.",
     "lessons": [
         ("objections", "Traiter les objections", "Méthode en quatre temps.", M3_L1, 20),
         ("objection-prix", "L'objection prix", "Valeur, retour sur investissement, offre adaptée.", M3_L2, 25),
         ("conclure", "Conclure la vente", "Signaux d'achat, techniques, après le oui.", M3_L3, 20),
     ], "quiz": ("Quiz — Objections et conclusion", QUIZ_M3)},
    {"position": 4, "title": "Négocier et fidéliser", "status": "published",
     "description": "Préparer une négociation, concéder avec méthode, développer la relation.",
     "lessons": [
         ("preparer-negociation", "Préparer une négociation", "Positions, intérêts, zone d'accord.", M4_L1, 25),
         ("concessions", "Concessions et tactiques", "Contreparties, ancrage, tactiques.", M4_L2, 25),
         ("fideliser", "Fidéliser et développer", "Démarrage, réclamations, recommandation.", M4_L3, 20),
     ], "quiz": ("Quiz — Négocier et fidéliser", QUIZ_M4)},
    {"position": 5, "title": "Outils et mise en pratique", "status": "published",
     "description": "Téléphone, CRM, pipeline et simulation de vente complète.",
     "lessons": [
         ("telephone", "Vendre au téléphone", "Prise de rendez-vous, objections, règles.", M5_L1, 20),
         ("crm-pipeline", "CRM et pipeline", "Organisation, relances, RGPD.", M5_L2, 20),
         ("mini-projet", "Mini-projet : une vente complète", "Préparer et simuler une vente.", M5_L3, 40),
     ], "quiz": ("Quiz — Outils et mise en pratique", QUIZ_M5)},
]
