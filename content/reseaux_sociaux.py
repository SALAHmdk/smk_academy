"""Contenu de la formation « Réseaux sociaux pour les pros » (SMK Academy).

Fil rouge : Clara, fondatrice de « Pousse & Co », jardinerie urbaine et atelier de plantes d'intérieur à
Nantes, qui vend aussi en ligne. Elle veut développer sa visibilité sur Instagram, TikTok et LinkedIn
avec un temps et un budget limités. Les fonctionnalités et les algorithmes des plateformes évoluent
souvent : la formation enseigne des principes durables et invite à vérifier les règles en vigueur.
`scripts/build_seed.py --content reseaux_sociaux --json` produit content/build/reseaux-sociaux.json.
"""

COURSE = {
    "slug": "reseaux-sociaux",
    "title": "Réseaux sociaux pour les pros",
    "subtitle": "TikTok, Instagram et LinkedIn.",
    "description": (
        "Utilisez les réseaux sociaux pour développer votre activité : définir vos objectifs et votre "
        "cible, choisir vos plateformes, bâtir une ligne éditoriale, créer des contenus courts efficaces, "
        "publier régulièrement, animer une communauté, collaborer avec des créateurs, lancer de petites "
        "campagnes payantes et analyser vos statistiques. Vous suivez Clara, fondatrice d'une jardinerie "
        "urbaine. Chaque leçon propose des exercices corrigés et chaque module se termine par un quiz noté "
        "sur 20."
    ),
    "category": "Marketing digital",
    "category_slug": "marketing-digital",
    "topic": "Réseaux sociaux",
    "cover_label": "Social",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Définir une stratégie social media alignée sur ses objectifs",
        "Bâtir une ligne éditoriale et un calendrier de publication",
        "Créer des contenus courts adaptés à chaque plateforme",
        "Animer une communauté et collaborer avec des créateurs",
        "Analyser ses statistiques et améliorer ses résultats",
    ],
    "prerequisites": ["Savoir utiliser un smartphone et une application de réseau social"],
    "status": "published",
    "is_premium": True,
    "position": 75,
}

M1_L1 = r"""
## Pourquoi les réseaux sociaux ?

Pour une petite entreprise, les réseaux sociaux sont un moyen accessible de se faire connaître, de créer une relation avec ses clients et de vendre. Clara a ouvert Pousse & Co il y a deux ans : sa boutique attire les habitants du quartier, mais elle veut toucher davantage de Nantais et développer sa boutique en ligne et ses ateliers de rempotage.

## Les objectifs possibles

Avant de publier, il faut savoir **pourquoi** on publie. Les objectifs courants :

| Objectif | Exemple pour Pousse & Co | Indicateurs |
|---|---|---|
| **Notoriété** | Être connue des amateurs de plantes à Nantes | Portée, impressions, abonnés |
| **Engagement** | Créer une communauté de passionnés | Commentaires, partages, enregistrements |
| **Trafic** | Amener des visiteurs sur la boutique en ligne | Clics sur le lien, visites du site |
| **Conversion** | Vendre des plantes et des places d'atelier | Ventes, réservations attribuées aux réseaux |
| **Fidélisation** | Faire revenir les clients | Clients récurrents, messages, avis |
| **Recrutement / image employeur** | Attirer de futurs collaborateurs | Candidatures |

Clara choisit deux objectifs prioritaires pour les six prochains mois : **la notoriété locale** et **le remplissage des ateliers**.

## Des objectifs SMART

Un objectif utile est **précis, mesurable, atteignable, réaliste et daté** :

```text
Vague : « Avoir plus d'abonnés. »
SMART : « Remplir au moins 80 % des places des ateliers mensuels d'ici juin, dont un tiers des
réservations provenant d'Instagram, mesuré grâce à un lien suivi et à la question
« Comment nous avez-vous connus ? » lors de la réservation. »
```

## Le temps et les moyens

Les réseaux sociaux prennent du **temps** : créer, publier, répondre, analyser. Clara dispose de quatre heures par semaine et d'un petit budget publicitaire. Elle construit une stratégie **réaliste** : mieux vaut deux plateformes bien tenues que cinq abandonnées.

## Les réseaux sociaux ne remplacent pas le reste

Les réseaux sociaux appartiennent à des entreprises qui peuvent changer leurs règles, leurs algorithmes ou suspendre un compte. Clara ne dépend pas uniquement d'eux : elle développe aussi son **site**, sa **fiche d'établissement** sur les moteurs de recherche et une **liste d'abonnés à sa newsletter**, qu'elle maîtrise.

## Les règles à connaître

- Respecter les **conditions d'utilisation** de chaque plateforme.
- Respecter le **droit à l'image** (accord écrit des personnes filmées ou photographiées, en particulier pour les mineurs, pour lesquels l'autorisation des parents est requise) et le **droit d'auteur** (musiques, photos, vidéos).
- Signaler clairement les **contenus commerciaux** et les partenariats rémunérés.
- Respecter le **RGPD** lorsqu'on collecte des données (concours, formulaires).

## À retenir

- Les réseaux sociaux servent la notoriété, l'engagement, le trafic, la conversion, la fidélisation ou l'image employeur.
- On choisit un ou deux objectifs prioritaires et on les formule de façon SMART.
- La stratégie doit être réaliste par rapport au temps et au budget disponibles.
- On ne dépend pas uniquement des plateformes et on respecte les règles juridiques.

## Exercices

### Exercice 1 — Formuler un objectif SMART

Une boulangerie veut « être plus présente sur Instagram ». Proposez un objectif SMART et deux indicateurs.

```solution-text
Objectif : « Faire connaître la nouvelle gamme de pains au levain auprès des habitants du quartier en
publiant trois contenus par semaine pendant trois mois, pour atteindre 20 % des ventes de cette gamme
réalisées par des clients venus grâce à Instagram d'ici fin juin. »
Indicateurs : portée locale des publications et nombre de clients répondant « Instagram » à la question
« Comment nous avez-vous connus ? » (ou utilisation d'un code promotionnel dédié).
```
"""

M1_L2 = r"""
## Connaître sa cible

On ne parle pas à tout le monde de la même façon. Pour créer des contenus qui intéressent, il faut connaître sa **cible** : ses besoins, ses habitudes, ses plateformes.

## Les personas

Un **persona** est un portrait fictif mais réaliste d'un client type, construit à partir de données réelles (clients, échanges, statistiques). Clara en définit trois :

```text
Persona 1 – Léa, 28 ans, cadre, appartement sans balcon à Nantes
Besoin : des plantes faciles qui survivent à son rythme
Frein : elle a déjà « tué » plusieurs plantes et manque de confiance
Plateformes : Instagram, TikTok, le soir et le week-end
Contenus attendus : conseils simples, plantes faciles, avant/après

Persona 2 – Marc, 45 ans, responsable des services généraux d'une entreprise
Besoin : végétaliser les bureaux, améliorer le bien-être des salariés
Plateformes : LinkedIn
Contenus attendus : réalisations, bénéfices, devis simple

Persona 3 – Jeanne, 62 ans, passionnée de jardinage
Besoin : des variétés originales, des échanges avec d'autres passionnés
Plateformes : Facebook (groupes), Instagram
Contenus attendus : nouveautés, astuces avancées, ateliers
```

## Comprendre les besoins

Pour construire ses personas, Clara :

- écoute les **questions** de ses clients en boutique (« Pourquoi les feuilles jaunissent ? ») ;
- lit les **commentaires** et les messages reçus ;
- observe les **statistiques** de ses comptes (âge, ville, horaires de connexion) ;
- regarde ce qui fonctionne chez des **comptes similaires** ;
- interroge quelques clients avec un court **questionnaire**.

Les questions récurrentes deviennent des **idées de contenus**.

## Le parcours client

Une personne passe par plusieurs étapes avant d'acheter. Les contenus s'adaptent à chacune :

| Étape | État d'esprit | Contenus |
|---|---|---|
| Découverte | Elle ne connaît pas Pousse & Co | Vidéos courtes divertissantes ou utiles, collaborations |
| Considération | Elle s'intéresse | Conseils détaillés, coulisses, présentation des ateliers |
| Décision | Elle hésite à acheter | Avis clients, offre, informations pratiques, réponse aux objections |
| Fidélité | Elle est cliente | Conseils d'entretien, communauté, nouveautés en avant-première |

## La proposition de valeur

Clara formule ce qui la distingue, en une phrase utilisée partout (biographie, contenus) :

```text
« Des plantes faciles à vivre et des conseils simples pour réussir sa jungle urbaine, à Nantes. »
```

## À retenir

- Connaître sa cible permet de créer des contenus utiles et pertinents.
- Les personas, construits à partir de données réelles, décrivent besoins, freins et plateformes.
- Les questions des clients sont une source inépuisable d'idées de contenus.
- Les contenus s'adaptent aux étapes du parcours client ; une proposition de valeur claire guide la communication.

## Exercices

### Exercice 1 — Construire un persona

Construisez le persona principal d'un salon de coiffure spécialisé dans les cheveux bouclés et indiquez trois contenus qui l'intéresseraient.

```solution-text
Persona : Inès, 30 ans, cheveux bouclés, fatiguée des coiffeurs qui lissent ou coupent mal ses boucles ;
cherche des conseils de routine et un salon qui comprend ses cheveux ; utilise Instagram et TikTok.
Freins : peur d'une mauvaise coupe, prix.
Contenus : routine de soin en trois étapes selon le type de boucles ; avant/après de coupes adaptées avec
explications ; réponses aux questions fréquentes (« Faut-il se laver les cheveux tous les jours ? »).
```
"""

M1_L3 = r"""
## Choisir ses plateformes

Chaque réseau social a son public, ses formats et ses codes. Il vaut mieux être **présent là où se trouve sa cible** et où l'on peut créer des contenus adaptés.

## Panorama des principales plateformes

| Plateforme | Formats phares | Public et usages | Intérêt pour les pros |
|---|---|---|---|
| **Instagram** | Reels (vidéos courtes), carrousels, stories, publications | Large, visuel, lifestyle | Commerces, mode, décoration, alimentation, artisans |
| **TikTok** | Vidéos courtes verticales | Divertissement, découverte, tendances ; public large, notamment jeune | Forte portée possible sans beaucoup d'abonnés |
| **LinkedIn** | Posts texte, carrousels (documents), vidéos, articles | Professionnel | B2B, expertise, recrutement, image employeur |
| **Facebook** | Publications, groupes, événements, Marketplace | Large, souvent plus âgé, communautés locales | Commerces de proximité, événements, groupes |
| **YouTube** | Vidéos longues, Shorts | Recherche, tutoriels | Contenus éducatifs durables |
| **Pinterest** | Épingles visuelles | Inspiration, projets (décoration, cuisine, mariage) | Trafic vers un site sur la durée |

Les audiences évoluent : Clara consulte des études récentes et, surtout, ses propres statistiques.

## Le choix de Clara

- **Instagram** : sa plateforme principale, très visuelle, adaptée aux plantes et à sa cible.
- **TikTok** : pour la découverte, avec des vidéos courtes de conseils et de coulisses.
- **LinkedIn** : pour l'offre aux entreprises (végétalisation de bureaux), avec un post par semaine.
- **Facebook** : maintenu de façon légère pour les événements et les groupes du quartier.

## Optimiser son profil

Le profil est la **vitrine** du compte. Un visiteur décide en quelques secondes de s'abonner ou non.

```text
Checklist du profil Instagram de Pousse & Co
- Nom et identifiant cohérents et faciles à trouver : @pousseandco_nantes
- Photo de profil : logo lisible en petit format
- Biographie : proposition de valeur + localisation + appel à l'action
  « Plantes faciles & conseils simples pour votre jungle urbaine 🌿 Nantes centre
   Ateliers rempotage chaque mois ↓ »
- Lien : vers une page qui regroupe boutique, ateliers et newsletter
- Compte professionnel : accès aux statistiques, boutons de contact
- Stories à la une : Ateliers, Conseils, Avis clients, Infos pratiques
```

## Le compte professionnel

Passer en **compte professionnel** (selon les plateformes : compte professionnel, compte entreprise, page) donne accès aux statistiques, aux outils publicitaires et aux boutons de contact. Sur LinkedIn, Clara utilise à la fois une **page entreprise** et son **profil personnel** : les publications des personnes obtiennent souvent davantage de visibilité que celles des pages.

## La cohérence de marque

Sur toutes les plateformes, Clara garde une **identité** cohérente : logo, couleurs, ton, proposition de valeur. Les formats s'adaptent, mais la marque reste reconnaissable.

## À retenir

- On choisit les plateformes où se trouve sa cible et où l'on peut produire des contenus adaptés.
- Chaque plateforme a ses formats et ses codes : Instagram, TikTok, LinkedIn, Facebook, YouTube, Pinterest.
- Le profil est une vitrine : nom clair, biographie avec proposition de valeur, lien utile, compte professionnel.
- L'identité de marque reste cohérente d'une plateforme à l'autre.

## Exercices

### Exercice 1 — Choisir des plateformes

Un cabinet d'expertise comptable qui s'adresse aux créateurs d'entreprise veut développer sa visibilité. Quelles plateformes recommander et pourquoi ?

```solution-text
LinkedIn en priorité : les créateurs et dirigeants y cherchent de l'expertise ; posts de conseils,
carrousels pédagogiques et publications des associés à titre personnel.
En complément : YouTube (tutoriels durables sur la création d'entreprise, la TVA, les statuts) ou des
vidéos courtes sur Instagram ou TikTok si le cabinet cible de jeunes créateurs et peut produire des
contenus vidéo réguliers. Mieux vaut une ou deux plateformes bien tenues.
```
"""

M2_L1 = r"""
## La ligne éditoriale

La **ligne éditoriale** définit **ce dont on parle**, **comment** on en parle et **pourquoi**. Elle garantit la cohérence des contenus et facilite la création : on ne part plus de zéro à chaque publication.

## Les piliers de contenu

Les **piliers** sont les grandes thématiques récurrentes du compte. Clara en définit quatre :

| Pilier | Objectif | Exemples | Part |
|---|---|---|---|
| **Conseils** | Être utile, montrer l'expertise | « 3 plantes qui supportent l'oubli », « Pourquoi les feuilles jaunissent » | 40 % |
| **Coulisses** | Créer de la proximité | Arrivage des plantes, préparation d'un atelier, journée type | 25 % |
| **Communauté** | Engager, valoriser les clients | Photos de clients, questions, avant/après | 20 % |
| **Offre** | Vendre | Ateliers, nouveautés, promotions | 15 % |

La majorité des contenus apporte de la **valeur** (utilité, divertissement, inspiration) ; une minorité est directement **promotionnelle**. Un compte qui ne fait que de la publicité lasse vite.

## Le ton et la personnalité

Clara définit le ton de la marque :

```text
Pousse & Co, c'est :
- Bienveillant : on ne culpabilise jamais quelqu'un qui a « tué » une plante
- Simple : pas de jargon botanique sans explication
- Joyeux : touches d'humour, emojis végétaux avec modération
- Expert : conseils fiables, vérifiés
Tutoiement sur Instagram et TikTok, vouvoiement sur LinkedIn
```

## L'identité visuelle

Pour être reconnaissable dans un fil d'actualité :

- une **palette de couleurs** (vert sauge, terracotta, blanc cassé) ;
- deux **polices** pour les textes sur les visuels ;
- un **style photo** (lumière naturelle, fonds clairs) ;
- des **modèles** réutilisables pour les carrousels et les couvertures de vidéos.

## Les formats récurrents

Des **séries** récurrentes fidélisent et simplifient la création :

- « La plante facile du lundi » ;
- « SOS plante » : réponse à une question d'abonné ;
- « Avant / après rempotage » ;
- « Une journée à la boutique ».

## La charte éditoriale

Clara rassemble tout dans une **charte** de deux pages : objectifs, personas, piliers, ton, identité visuelle, formats, règles (ce qu'on ne publie pas : sujets polémiques, photos de clients sans accord). Si elle recrute un jour quelqu'un pour l'aider, la charte permettra de garder la même cohérence.

## À retenir

- La ligne éditoriale définit les sujets, le ton et les objectifs des contenus.
- Les piliers de contenu structurent les publications ; la majorité apporte de la valeur, une minorité vend.
- Ton, personnalité et identité visuelle rendent la marque reconnaissable.
- Des formats récurrents fidélisent ; la charte éditoriale rassemble les règles.

## Exercices

### Exercice 1 — Définir des piliers

Proposez quatre piliers de contenu pour un food truck de cuisine mexicaine, avec un exemple de contenu pour chacun.

```solution-text
1. Recettes et savoir-faire : « Comment on prépare nos tortillas maison chaque matin. »
2. Coulisses et équipe : « Notre installation à 10 h avant le service du midi. »
3. Communauté : « Le burrito préféré de nos habitués » ou repartage de photos de clients (avec accord).
4. Offre et infos pratiques : « Où nous trouver cette semaine » et « Le plat du mois ».
Répartition indicative : 35 %, 25 %, 20 %, 20 %.
```
"""

M2_L2 = r"""
## Le calendrier éditorial

Le **calendrier éditorial** planifie les publications à l'avance. Il évite le stress du « Qu'est-ce que je publie aujourd'hui ? », assure la régularité et équilibre les piliers.

## La fréquence

La **régularité** compte plus que la quantité. Il vaut mieux publier trois fois par semaine pendant un an que tous les jours pendant un mois puis abandonner. Clara fixe un rythme tenable :

| Plateforme | Rythme |
|---|---|
| Instagram | 3 publications par semaine (2 Reels, 1 carrousel) + stories régulières |
| TikTok | 2 à 3 vidéos par semaine (souvent les mêmes vidéos que les Reels, adaptées) |
| LinkedIn | 1 post par semaine |
| Facebook | Événements et partage des contenus principaux |

## Le temps fort et la saisonnalité

Clara anticipe les **temps forts** de son activité :

```text
Janvier : bonnes résolutions vertes, plantes faciles
Mars-avril : printemps, rempotage (pic des ateliers)
Mai : fête des mères
Été : arrosage pendant les vacances
Octobre-novembre : plantes d'intérieur pour l'hiver
Décembre : idées cadeaux, sapins et compositions
+ événements locaux (marchés, journées du patrimoine)
```

## Un exemple de semaine

```text
Lundi    – Reel « La plante facile du lundi » (pilier Conseils)
Mercredi – Carrousel « 5 erreurs d'arrosage » (Conseils)
Vendredi – Reel coulisses « Arrivage du jour » (Coulisses)
Samedi   – Stories : boutique en direct, sondage « Quelle plante pour la semaine prochaine ? »
Jeudi    – Post LinkedIn « Végétaliser un open space : notre réalisation chez… » (Offre B2B)
```

## L'outil de planification

Un simple **tableur** suffit : date, plateforme, format, pilier, sujet, texte, visuel, statut (idée, en cours, prêt, publié). Des outils de planification (dont les outils intégrés des plateformes) permettent de **programmer** les publications à l'avance.

## La banque d'idées

Clara alimente en continu une **banque d'idées** : questions des clients, tendances repérées, idées en se promenant. Le jour de la planification, elle pioche dedans.

## La production par lots

Pour gagner du temps, Clara produit **par lots** : une demi-journée par semaine, elle tourne plusieurs vidéos, prend des photos et rédige les textes de la semaine suivante. Le reste du temps est consacré à l'animation (réponses, stories spontanées).

## La souplesse

Le calendrier n'est pas figé : Clara garde de la place pour l'**actualité** (une plante rare qui arrive, une tendance qui émerge, un événement local). Les stories servent aux contenus spontanés.

## À retenir

- Le calendrier éditorial planifie les publications et équilibre les piliers.
- La régularité compte plus que la quantité ; on fixe un rythme tenable.
- On anticipe les temps forts et la saisonnalité de l'activité.
- Banque d'idées, production par lots et outils de programmation font gagner du temps ; on garde de la souplesse.

## Exercices

### Exercice 1 — Planifier un mois

Planifiez les temps forts de décembre pour Pousse & Co sur Instagram (au moins quatre contenus clés).

```solution-text
Semaine 1 : carrousel « 10 idées de cadeaux végétaux à moins de 30 € » (Offre).
Semaine 2 : Reel tutoriel « Composer un centre de table de Noël avec des végétaux » (Conseils) et
annonce de l'atelier couronnes (Offre).
Semaine 3 : Reel coulisses « La boutique se prépare pour les fêtes » (Coulisses) et stories avec sondage
sur les plantes à offrir.
Semaine 4 : publication « Prendre soin de son sapin et de ses plantes pendant les fêtes » (Conseils) et
remerciements à la communauté pour l'année (Communauté).
```
"""

M2_L3 = r"""
## Rédiger pour les réseaux sociaux

Même sur des plateformes très visuelles, le **texte** compte : l'accroche, la légende, les sous-titres, l'appel à l'action. Bien rédigé, il retient l'attention et provoque l'action.

## L'accroche

Les premiers mots (ou les premières secondes d'une vidéo) décident si la personne continue. Une bonne accroche :

- pose une **question** qui concerne la cible (« Votre monstera a des feuilles jaunes ? ») ;
- promet un **bénéfice** concret (« 3 plantes qui survivent même si vous oubliez de les arroser ») ;
- crée la **curiosité** (« L'erreur que font 9 personnes sur 10 en rempotant ») ;
- utilise un **chiffre** ou une **liste** ;
- montre un **résultat** (avant/après).

On évite les promesses exagérées ou trompeuses (« Cette plante va changer votre vie »), qui déçoivent et nuisent à la crédibilité.

## La légende

La légende complète le visuel :

```text
Votre pothos perd ses feuilles ? 🌿
Pas de panique, voici les 3 causes les plus fréquentes :
1️⃣ Trop d'eau : la terre reste humide plusieurs jours
2️⃣ Pas assez de lumière : placez-le près d'une fenêtre, sans soleil direct brûlant
3️⃣ Le choc d'un déménagement : laissez-lui deux semaines pour s'adapter
👉 Enregistrez ce post pour vous en souvenir
Et vous, quelle plante vous donne du fil à retordre ? Dites-le en commentaire 👇
#plantesdinterieur #nantes #jungleurbaine
```

Structure : accroche → contenu utile → appel à l'action → question pour engager → mots-clés.

## L'appel à l'action

Chaque contenu peut inviter à une **action** précise, adaptée à l'objectif :

- engagement : « Dites-moi en commentaire… », « Enregistrez ce post » ;
- partage : « Envoyez-le à un ami qui a la main verte » ;
- trafic : « Lien dans la bio pour réserver votre atelier » ;
- conversion : « Plus que 3 places pour samedi ».

## Les hashtags et mots-clés

Les plateformes utilisent de plus en plus les **mots-clés** dans les textes, les sous-titres et la voix pour comprendre et recommander les contenus, et pour la recherche. Clara :

- emploie les mots que sa cible **recherche** (« plantes d'intérieur faciles », « rempotage ») dans le texte et les sous-titres ;
- ajoute quelques **hashtags** pertinents (locaux, thématiques, de marque) plutôt qu'une longue liste générique.

## Adapter à chaque plateforme

- **Instagram** : légende aérée, emojis avec modération, appel à l'action.
- **TikTok** : texte court, accroche dans la vidéo elle-même, ton direct.
- **LinkedIn** : première phrase forte (seules les premières lignes s'affichent), paragraphes courts, angle professionnel (bénéfices pour les entreprises), pas ou peu d'emojis.

```text
LinkedIn : « Des plantes dans un open space, est-ce vraiment utile ?
Chez [client], nous avons installé 40 plantes l'an dernier. Six mois après, voici ce que nous a dit
l'équipe… »
```

## L'accessibilité

Clara rend ses contenus accessibles : **sous-titres** sur toutes les vidéos (beaucoup sont regardées sans le son), **texte alternatif** pour les images quand la plateforme le permet, contrastes suffisants sur les visuels, emojis non utilisés à la place des mots.

## À retenir

- L'accroche décide de l'attention : question, bénéfice, curiosité, chiffre, résultat, sans promesse trompeuse.
- Une légende efficace suit : accroche, contenu utile, appel à l'action, question, mots-clés.
- Les mots-clés dans les textes et sous-titres aident la recommandation et la recherche.
- On adapte le texte à chaque plateforme et on soigne l'accessibilité.

## Exercices

### Exercice 1 — Écrire des accroches

Proposez trois accroches différentes pour une vidéo montrant comment bouturer un pothos.

```solution-text
1. Bénéfice : « Multipliez vos plantes gratuitement en 30 secondes. »
2. Question : « Vous saviez qu'un seul pothos peut vous donner dix plantes ? »
3. Curiosité / erreur : « L'erreur qui fait pourrir vos boutures (et comment l'éviter). »
```
"""

M3_L1 = r"""
## La vidéo courte

La **vidéo courte verticale** (Reels sur Instagram et Facebook, TikTok, Shorts sur YouTube) est devenue le format le plus mis en avant par les plateformes. Elle permet de toucher des personnes qui ne suivent pas encore le compte.

## Les ingrédients d'une vidéo courte efficace

1. **Une accroche immédiate** : les premières secondes montrent le sujet ou le résultat (« Voilà ma plante avant… et après le rempotage »).
2. **Un rythme soutenu** : plans courts, pas de temps mort.
3. **Une seule idée** par vidéo.
4. **De la valeur** : apprendre, rire, être inspiré ou ému.
5. **Des sous-titres** et du texte à l'écran.
6. **Une fin** qui donne envie de revoir ou d'agir (appel à l'action, boucle).

## Les formats qui fonctionnent pour une petite entreprise

| Format | Exemple chez Pousse & Co |
|---|---|
| **Tutoriel rapide** | « Rempoter une plante en 4 étapes » |
| **Avant / après** | Une plante fatiguée transformée |
| **Liste** | « 3 plantes pour une salle de bain sans fenêtre » |
| **Coulisses** | Le déballage d'un arrivage de plantes |
| **Réponse à une question** | Répondre en vidéo au commentaire d'une abonnée |
| **Mythe ou réalité** | « Faut-il parler à ses plantes ? » |
| **Une journée type** | Une journée à la boutique en 30 secondes |
| **Tendance adaptée** | Reprendre un format ou une musique en vogue, avec un angle plantes |

## Tourner avec un smartphone

Pas besoin de matériel coûteux :

- filmer en **vertical** (format 9:16), en bonne résolution ;
- privilégier la **lumière naturelle** (face à une fenêtre) ;
- **stabiliser** (poser le téléphone, petit trépied) ;
- soigner le **son** si on parle (endroit calme, micro-cravate simple si besoin) ;
- nettoyer l'objectif ;
- prévoir plusieurs **plans** (vue d'ensemble, gros plan sur les mains et les racines).

## Monter simplement

Les applications de montage des plateformes ou des applications dédiées permettent de couper, d'ajouter du texte, des sous-titres automatiques (à relire !), de la musique et des transitions. Clara utilise des **modèles** pour garder un style cohérent.

## La musique et les droits

Les plateformes proposent des bibliothèques de **musiques autorisées**. Pour un compte professionnel, certaines musiques populaires peuvent ne pas être disponibles pour un usage commercial : Clara utilise les bibliothèques prévues pour les entreprises ou des musiques libres de droits. Elle ne reprend pas de vidéos d'autres créateurs sans autorisation.

## Les tendances

Suivre les **tendances** (formats, sons, défis) peut augmenter la visibilité, à condition de les **adapter** à sa marque et à sa cible. Une tendance sans rapport avec l'activité attire des vues mais pas des clients.

## À retenir

- La vidéo courte verticale est le format le plus mis en avant pour toucher de nouvelles personnes.
- Accroche immédiate, rythme, une idée, de la valeur, sous-titres et une fin efficace.
- Tutoriels, avant/après, listes, coulisses et réponses aux questions conviennent bien aux petites entreprises.
- Un smartphone suffit avec de la lumière, de la stabilité et un bon son ; on respecte les droits musicaux.

## Exercices

### Exercice 1 — Scénariser une vidéo courte

Écrivez le déroulé (plans et textes) d'une vidéo de 20 secondes : « 3 plantes qui supportent l'oubli ».

```solution-text
0-2 s : gros plan sur Clara qui tient un arrosoir vide ; texte : « Vous oubliez d'arroser ? Ces 3 plantes
vous pardonnent. »
2-7 s : plan sur la plante 1 (zamioculcas) ; texte : « Zamioculcas – un arrosage toutes les 3 semaines ».
7-12 s : plante 2 (sansevieria) ; texte : « Sansevieria – supporte la sécheresse ».
12-17 s : plante 3 (pothos) ; texte : « Pothos – ses feuilles tombent quand il a soif, puis repartent ».
17-20 s : les trois plantes ensemble ; texte : « Disponibles à la boutique – enregistrez pour plus tard ».
Sous-titres sur toute la vidéo, musique de la bibliothèque commerciale.
```
"""

M3_L2 = r"""
## Images, carrousels et stories

En plus de la vidéo, les **images**, les **carrousels** et les **stories** restent des formats essentiels, chacun avec son rôle.

## Les carrousels

Un **carrousel** est une publication composée de plusieurs images (ou d'un document sur LinkedIn) que l'on fait défiler. Il est idéal pour les contenus **pédagogiques** et souvent **enregistré** par les utilisateurs, ce qui favorise sa diffusion.

```text
Carrousel « 5 erreurs d'arrosage »
Diapo 1 : titre accrocheur + visuel (« Vous arrosez peut-être mal votre plante 😬 »)
Diapo 2 : erreur 1 – arroser à heure fixe sans vérifier la terre
Diapo 3 : erreur 2 – laisser l'eau stagner dans le cache-pot
Diapo 4 : erreur 3 – utiliser de l'eau très froide
Diapo 5 : erreur 4 – arroser par petites quantités tous les jours
Diapo 6 : erreur 5 – arroser autant en hiver qu'en été
Diapo 7 : récapitulatif + appel à l'action (« Enregistrez et partagez à un ami »)
```

Bonnes pratiques : un message par diapositive, texte lisible sur mobile, première diapositive très accrocheuse, identité visuelle cohérente.

## Les photos

Pour des photos professionnelles avec un smartphone :

- **lumière naturelle** douce ;
- **fond simple** qui met le sujet en valeur ;
- **composition** : règle des tiers, sujet net, cadrage aéré ;
- **cohérence** : même style de retouche sur toutes les photos ;
- de vraies **personnes** et de vrais lieux plutôt que des images génériques.

## Les stories

Les **stories** sont des contenus éphémères (24 heures) affichés en haut de l'application. Elles sont parfaites pour :

- le **quotidien** et la spontanéité (arrivage du matin, ambiance de la boutique) ;
- l'**interaction** : sondages, quiz, questions, curseurs ;
- les **annonces** courtes (« Plus que 2 places pour l'atelier de samedi ») ;
- les **liens** vers le site ou la réservation.

Les meilleures stories sont rassemblées dans les **stories à la une** du profil (Ateliers, Conseils, Avis).

## Les outils de création

Des outils de création graphique en ligne proposent des modèles adaptés à chaque format. Clara crée ses propres **modèles** aux couleurs de Pousse & Co pour gagner du temps et rester cohérente.

## Les contenus générés avec l'IA

Les outils d'IA peuvent aider à trouver des idées, rédiger des légendes ou créer des visuels. Clara les utilise comme **assistants**, en relisant et en personnalisant : les contenus doivent rester **authentiques**, exacts (conseils botaniques vérifiés) et fidèles à sa voix. Certaines plateformes demandent d'**indiquer** les contenus réalistes générés ou fortement modifiés par l'IA : elle respecte ces règles.

## Les directs

Les **lives** (vidéos en direct) créent une relation forte : questions-réponses, démonstration d'un rempotage, présentation des nouveautés. Clara annonce ses lives à l'avance et prévoit un fil conducteur.

## À retenir

- Les carrousels sont idéaux pour les contenus pédagogiques et souvent enregistrés.
- Les photos réussies reposent sur la lumière, un fond simple, la composition et la cohérence.
- Les stories servent le quotidien, l'interaction, les annonces et les liens ; les meilleures vont à la une.
- L'IA assiste la création sans remplacer l'authenticité ; les lives renforcent la relation.

## Exercices

### Exercice 1 — Concevoir des stories interactives

Proposez une séquence de quatre stories pour promouvoir l'atelier de rempotage du samedi.

```solution-text
Story 1 : vidéo de l'atelier précédent avec des participants souriants (avec leur accord) ; texte
« Samedi, on rempote ensemble ! ».
Story 2 : sondage « Vous avez déjà rempoté une plante ? Oui / Jamais osé ».
Story 3 : informations pratiques (date, heure, durée, prix, ce qui est fourni) et question « Une question
sur l'atelier ? ».
Story 4 : compte à rebours ou « Plus que 4 places » avec lien de réservation.
Puis ajout de la séquence aux stories à la une « Ateliers ».
```
"""

M3_L3 = r"""
## Comprendre les algorithmes

Les plateformes ne montrent pas tous les contenus à tout le monde : des **algorithmes de recommandation** choisissent ce que chaque utilisateur voit, en fonction de ce qui est susceptible de l'intéresser.

## Les grands principes

Les algorithmes évoluent en permanence et leurs détails ne sont pas publics, mais les plateformes communiquent sur des principes généraux. Ils s'appuient notamment sur :

- l'**intérêt de l'utilisateur** : ses interactions passées, les sujets qu'il consulte ;
- l'**engagement** suscité par le contenu : temps de visionnage, vidéos regardées jusqu'au bout ou revues, commentaires, partages, enregistrements ;
- la **relation** entre l'utilisateur et le compte : messages, interactions régulières ;
- la **pertinence** du contenu : sujet, mots-clés, texte, sous-titres ;
- la **fraîcheur** : les contenus récents sont souvent favorisés.

Sur les formats de découverte (vidéos courtes), un contenu peut être montré à des personnes qui ne suivent pas le compte : sa diffusion dépend de leurs réactions.

## Ce qui aide vraiment

Plutôt que de chercher des « astuces », Clara se concentre sur ce qui est durable :

- créer des contenus qui **retiennent l'attention** jusqu'au bout ;
- provoquer des **interactions sincères** (questions ouvertes, contenus utiles à enregistrer ou à partager) ;
- publier **régulièrement** ;
- utiliser les **formats** mis en avant par chaque plateforme ;
- **répondre** aux commentaires ;
- rester **cohérente** dans ses sujets pour que la plateforme comprenne à qui montrer ses contenus.

## Les pratiques à éviter

- **Acheter des abonnés** ou des interactions : contraire aux règles des plateformes, ces faux comptes faussent les statistiques et dégradent la diffusion.
- Les **pods d'engagement** artificiels et les commentaires automatiques.
- Les accroches trompeuses (« appâts à clics ») qui déçoivent.
- Demander explicitement des interactions sans contrepartie de valeur (« Likez si… »).
- Reprendre des contenus d'autres créateurs sans autorisation.

Ces pratiques peuvent conduire à une **réduction de visibilité**, voire à la suspension du compte.

## Les règles communautaires

Chaque plateforme publie des **règles communautaires** (contenus interdits, droits d'auteur, contenus commerciaux, santé). Un contenu qui les enfreint peut être supprimé ou moins diffusé. Clara évite par exemple les affirmations de santé non prouvées (« cette plante purifie l'air de votre appartement » doit être nuancé selon les connaissances disponibles).

## Tester et apprendre

Puisque les algorithmes évoluent, la meilleure méthode est l'**expérimentation** : Clara teste différents formats, accroches, longueurs et horaires, et observe ses statistiques. Elle change **un élément à la fois** pour savoir ce qui fait la différence.

## À retenir

- Les algorithmes recommandent les contenus selon l'intérêt de l'utilisateur, l'engagement, la relation, la pertinence et la fraîcheur.
- Ce qui aide durablement : contenus captivants, interactions sincères, régularité, formats adaptés, cohérence.
- Achat d'abonnés, faux engagement et appâts à clics sont à proscrire.
- On respecte les règles communautaires et on teste en changeant un élément à la fois.

## Exercices

### Exercice 1 — Analyser une vidéo peu diffusée

Une vidéo de Clara a été vue 300 fois alors que ses vidéos atteignent habituellement 3 000 vues. Les statistiques montrent que 70 % des spectateurs ont quitté la vidéo dans les 2 premières secondes. Que conclure et que changer ?

```solution-text
Le problème vient de l'accroche : les spectateurs ne sont pas retenus au début, donc la plateforme diffuse
peu la vidéo. Clara doit montrer immédiatement le sujet ou le résultat (avant/après dès la première
seconde), ajouter un texte accrocheur à l'écran, supprimer une introduction trop lente (« Bonjour à tous,
aujourd'hui… ») et retester une nouvelle version, en ne changeant que l'accroche pour mesurer l'effet.
```
"""

M4_L1 = r"""
## Animer sa communauté

Publier ne suffit pas : les réseaux sociaux sont des espaces d'**échange**. Une communauté active et fidèle naît des interactions.

## Répondre aux commentaires et messages

- Répondre **rapidement** (dans la journée si possible), en particulier dans les premières heures après une publication.
- **Personnaliser** : utiliser le prénom, reprendre la question.
- **Poser une question** en retour pour prolonger l'échange.
- Remercier les compliments, répondre aux questions avec précision.
- Orienter les demandes complexes vers les **messages privés** ou le téléphone.

```text
Commentaire : « Ma calathea a les feuilles qui s'enroulent, une idée ? »
Réponse : « Bonjour Sophie ! Les feuilles qui s'enroulent sont souvent un signe de soif ou d'air trop sec
🌿 Elle est près d'un radiateur ? Si oui, éloignez-la et brumisez un peu ses feuilles. Vous pouvez aussi
m'envoyer une photo en message, je regarderai ! »
```

## Créer de l'interaction

- Poser des **questions** ouvertes dans les publications.
- Utiliser les outils interactifs des **stories** (sondages, quiz, questions).
- Organiser des **sessions de questions-réponses** ou des lives.
- **Valoriser** les clients : repartager leurs photos (avec leur accord), créer un hashtag de marque (#mapousseandco).
- Proposer des **défis** simples (« Montrez-nous votre coin plantes »).

## Les concours

Un **concours** peut générer de la visibilité, mais il faut respecter :

- les **règles de la plateforme** (beaucoup interdisent d'obliger à partager le contenu sur son propre profil ou à identifier des amis de façon trompeuse ; vérifier les règles en vigueur) ;
- la **réglementation** : en France, les jeux et concours doivent respecter le principe de gratuité et des règles de loyauté, avec un **règlement** accessible précisant notamment l'organisateur, les conditions de participation, les dotations, les modalités de désignation des gagnants et le traitement des données ;
- le **RGPD** pour les données des participants.

Clara privilégie les concours qui attirent sa **cible** (gagner un atelier ou une plante), plutôt que des chasseurs de cadeaux.

## Les commentaires négatifs

Une critique publique est une occasion de montrer son sérieux :

1. Ne pas répondre à chaud ; ne jamais supprimer une critique légitime.
2. Remercier et reconnaître le problème.
3. Proposer une solution, puis poursuivre en message privé.
4. Rester courtois en toutes circonstances.

```text
« Bonjour Thomas, merci pour votre retour et désolée que votre ficus ait perdu ses feuilles après l'achat.
C'est parfois un stress lié au changement d'environnement, mais nous voulons vérifier avec vous :
je vous écris en message pour trouver une solution. »
```

## Les trolls et contenus inacceptables

Les insultes, propos haineux, spams et contenus illégaux peuvent être **masqués, supprimés et signalés**, et leurs auteurs bloqués. Clara définit une **charte de modération** simple, affichée si besoin.

## À retenir

- On répond rapidement, de façon personnalisée, et on prolonge l'échange.
- Questions, outils interactifs, lives, valorisation des clients et défis créent de l'interaction.
- Les concours respectent les règles des plateformes, la réglementation et le RGPD.
- Les critiques légitimes reçoivent une réponse courtoise et une solution ; les contenus inacceptables sont modérés.

## Exercices

### Exercice 1 — Répondre à une critique

Une cliente commente : « Atelier trop cher pour ce que c'est, on était beaucoup trop nombreux. » Rédigez la réponse de Clara.

```solution-text
« Bonjour Camille, merci d'avoir pris le temps de nous faire ce retour, et je suis désolée que l'atelier
n'ait pas été à la hauteur de vos attentes. Vous avez raison sur le nombre de participants : nous allons
limiter les prochains ateliers à 10 personnes pour que chacun soit bien accompagné. Je vous envoie un
message pour en parler et vous proposer de revenir à un prochain atelier. »
```
"""

M4_L2 = r"""
## Collaborer avec des créateurs

Les **créateurs de contenu** (influenceurs) disposent d'une audience qui leur fait confiance. Collaborer avec eux permet de toucher de nouvelles personnes de façon authentique.

## Micro et nano-influenceurs

Pour une petite entreprise, les créateurs avec une audience **modeste mais engagée et ciblée** sont souvent plus pertinents que les célébrités :

| Type | Taille d'audience (ordre de grandeur) | Intérêt |
|---|---|---|
| Nano | Quelques milliers d'abonnés | Grande proximité, coûts faibles, souvent locaux |
| Micro | Quelques dizaines de milliers | Expertise reconnue dans une niche, bon engagement |
| Macro et célébrités | Centaines de milliers et plus | Grande portée, coûts élevés, audience moins ciblée |

Clara cherche des créateurs **nantais** qui parlent de décoration, de plantes ou de vie locale.

## Choisir les bons créateurs

Les critères :

- **adéquation** de l'audience avec sa cible (lieu, centres d'intérêt) ;
- **valeurs** et ton compatibles avec sa marque ;
- **engagement** réel (commentaires authentiques, pas seulement un nombre d'abonnés) ;
- **qualité** des contenus ;
- **transparence** sur les partenariats passés ;
- absence d'**audience artificielle** (croissance brutale suspecte, commentaires génériques).

## Les formes de collaboration

- **Envoi de produit** (sans obligation de publication, le créateur reste libre de son avis).
- **Partenariat rémunéré** : contenu créé contre rémunération.
- **Échange** : atelier offert contre un contenu.
- **Codes promotionnels** ou liens d'affiliation pour mesurer les ventes.
- **Co-création** : atelier animé ensemble, live commun.

## Le cadre légal en France

La loi de 2023 encadrant l'**influence commerciale** impose notamment :

- que la nature commerciale d'un contenu soit **clairement indiquée** (« publicité » ou « collaboration commerciale »), de façon explicite et lisible pendant toute la durée du contenu ;
- un **contrat écrit** au-delà de certains seuils de rémunération ou d'avantages, avec des mentions obligatoires ;
- l'**interdiction** de promouvoir certains produits ou pratiques (par exemple certains actes de chirurgie esthétique, les abstentions thérapeutiques) et l'encadrement d'autres secteurs ;
- l'indication des images **retouchées** ou générées par IA dans certains cas.

L'annonceur et le créateur peuvent être tenus **responsables** ensemble. Clara vérifie les règles à jour sur les sites officiels (economie.gouv.fr) avant chaque partenariat.

## Le brief

```text
Brief – collaboration avec @nantes_deco
Objectif : faire connaître les ateliers de rempotage auprès des Nantais de 25-40 ans
Livrables : 1 Reel et 3 stories pendant l'atelier du 15 mars
Messages clés : atelier convivial, accessible aux débutants, on repart avec sa plante
Liberté créative : ton et format libres, avis sincère
Mentions obligatoires : « Collaboration commerciale avec @pousseandco_nantes »
Contrepartie : atelier offert + 150 € de rémunération (contrat écrit)
Mesure : code ATELIER10 et lien suivi
```

## Mesurer les résultats

Clara compare le coût de chaque collaboration à ses résultats : portée, nouveaux abonnés, utilisations du code, réservations. Elle construit des **relations durables** avec les créateurs qui fonctionnent.

## À retenir

- Les nano et micro-créateurs ciblés et engagés conviennent souvent mieux aux petites entreprises.
- On les choisit selon l'adéquation de l'audience, les valeurs, l'engagement réel et la qualité.
- La loi sur l'influence commerciale impose la mention claire des partenariats, des contrats écrits et des interdictions.
- Un brief clair, la liberté créative et la mesure des résultats font une collaboration réussie.

## Exercices

### Exercice 1 — Évaluer un créateur

Un créateur propose une collaboration : 80 000 abonnés, mais une dizaine de commentaires par publication, souvent des emojis génériques, et une audience majoritairement à l'étranger. Faut-il accepter pour Pousse & Co ?

```solution-text
Non, probablement pas : l'engagement est très faible par rapport à la taille de l'audience, les
commentaires génériques peuvent signaler une audience artificielle, et l'audience étrangère ne
correspond pas à la cible nantaise de Clara. Un créateur local de quelques milliers d'abonnés très
engagés serait plus pertinent et moins coûteux.
```
"""

M4_L3 = r"""
## La publicité sur les réseaux sociaux

La portée **organique** (gratuite) est souvent limitée. La **publicité** permet de toucher précisément sa cible, même avec un petit budget, et d'accélérer les résultats.

## Les avantages de la publicité sociale

- **Ciblage précis** : zone géographique (rayon autour de la boutique), âge, centres d'intérêt, comportements, audiences personnalisées (visiteurs du site, clients).
- **Budget maîtrisé** : quelques euros par jour suffisent pour tester.
- **Objectifs variés** : notoriété, trafic, interactions, prospects, ventes.
- **Mesure** précise des résultats.

## Les objectifs de campagne

Les plateformes publicitaires (par exemple le gestionnaire de publicités de Meta pour Instagram et Facebook, TikTok Ads, LinkedIn Ads) proposent de choisir un **objectif**, qui oriente la diffusion :

| Objectif | Usage pour Pousse & Co |
|---|---|
| Notoriété / couverture | Faire connaître la boutique dans un rayon de 10 km |
| Trafic | Amener des visiteurs sur la page des ateliers |
| Interactions | Augmenter l'engagement sur un contenu |
| Prospects | Recueillir des inscriptions (formulaire) |
| Ventes | Générer des achats sur la boutique en ligne |

## La structure d'une campagne

```text
Campagne : objectif (ex. trafic vers la page ateliers)
  └─ Ensemble de publicités : audience, emplacements, budget, calendrier
       └─ Publicités : visuels ou vidéos, textes, appel à l'action, lien
```

## Le ciblage

Clara teste deux audiences :

- **Audience A** : personnes de 25 à 45 ans dans un rayon de 10 km autour de Nantes, intéressées par la décoration intérieure et les plantes.
- **Audience B** : audience **similaire** à ses clients et à ses abonnés les plus engagés (selon les outils disponibles et dans le respect des règles de confidentialité).

## Booster une publication

L'option la plus simple consiste à **booster** une publication qui fonctionne déjà bien en organique : un Reel qui a beaucoup plu est mis en avant auprès d'une audience choisie. Pour des objectifs précis (ventes), le gestionnaire de publicités offre plus de contrôle.

## Le budget et le test

Clara commence avec un budget modeste (par exemple 5 € par jour pendant deux semaines), teste plusieurs **visuels** et **messages**, puis concentre le budget sur ce qui fonctionne. Elle laisse aux campagnes le temps de se stabiliser avant de juger.

## Mesurer les résultats

Les indicateurs clés : **coût par mille impressions** (CPM), **taux de clic** (CTR), **coût par clic** (CPC), **coût par résultat** (par réservation), et surtout le **retour sur investissement** :

```text
Budget : 140 € sur deux semaines
Réservations d'ateliers attribuées à la campagne : 9 à 35 € = 315 €
Coût par réservation : 140 / 9 ≈ 15,60 €
```

Pour mesurer les conversions sur son site, Clara utilise les outils de suivi des plateformes (pixel, API de conversion) dans le respect du **consentement** aux cookies.

## Les règles publicitaires

Les publicités doivent respecter les **politiques publicitaires** des plateformes (contenus interdits, catégories restreintes) et le droit de la consommation (pas de pratiques commerciales trompeuses).

## À retenir

- La publicité sociale offre un ciblage précis, un budget maîtrisé et une mesure fine.
- On choisit un objectif de campagne aligné sur l'objectif business.
- Une campagne se structure en campagne, ensembles de publicités et publicités ; booster est la solution la plus simple.
- On teste avec un petit budget, on mesure le coût par résultat et le retour sur investissement, dans le respect des règles.

## Exercices

### Exercice 1 — Calculer des indicateurs

Une campagne a coûté 200 €, généré 40 000 impressions, 800 clics et 12 ventes de 45 € en moyenne. Calculez le CPM, le CTR, le CPC, le coût par vente et le chiffre d'affaires généré.

```solution-text
CPM = 200 / 40 000 x 1 000 = 5 €.
CTR = 800 / 40 000 = 2 %.
CPC = 200 / 800 = 0,25 €.
Coût par vente = 200 / 12 ≈ 16,67 €.
Chiffre d'affaires = 12 x 45 = 540 €. La rentabilité dépend ensuite de la marge sur ces ventes.
```
"""

M5_L1 = r"""
## Analyser ses statistiques

Les **statistiques** (insights, analytics) des plateformes montrent ce qui fonctionne et ce qui ne fonctionne pas. Les analyser régulièrement permet d'améliorer sa stratégie au lieu de publier au hasard.

## Les principaux indicateurs

| Indicateur | Définition | Ce qu'il indique |
|---|---|---|
| **Portée / couverture** | Nombre de comptes différents ayant vu le contenu | Visibilité |
| **Impressions / vues** | Nombre total d'affichages | Visibilité, répétition |
| **Taux d'engagement** | Interactions / portée (ou / abonnés selon les méthodes) | Intérêt suscité |
| **Commentaires, partages, enregistrements** | Interactions de qualité | Valeur perçue du contenu |
| **Durée de visionnage, taux de rétention** | Part de la vidéo regardée | Capacité à retenir l'attention |
| **Abonnés gagnés** | Nouveaux abonnés | Croissance de l'audience |
| **Clics sur le lien, visites du profil** | Actions vers le site ou le profil | Trafic |
| **Conversions** | Ventes, réservations attribuées | Impact business |

## Le taux d'engagement

```text
Taux d'engagement (sur la portée) = (j'aime + commentaires + partages + enregistrements) / portée x 100
Reel « 3 plantes qui supportent l'oubli » : 4 200 de portée, 380 interactions → 9 %
```

Les méthodes de calcul varient : Clara utilise toujours la **même** pour comparer ses contenus entre eux.

## Les indicateurs de vanité

Le nombre d'abonnés ou de « j'aime » est flatteur mais ne dit pas tout. Clara relie ses statistiques à ses **objectifs** : pour remplir ses ateliers, les indicateurs importants sont les clics vers la page de réservation et les réservations attribuées à Instagram.

## Mesurer l'impact sur l'activité

Pour relier les réseaux sociaux aux ventes, Clara utilise :

- des **liens suivis** (avec paramètres UTM) vers son site, analysés dans son outil d'analyse web ;
- des **codes promotionnels** spécifiques ;
- la question « **Comment nous avez-vous connus ?** » en boutique et lors des réservations ;
- les outils de **boutique** intégrés aux plateformes, le cas échéant.

```text
Lien suivi :
https://pousseandco.fr/ateliers?utm_source=instagram&utm_medium=social&utm_campaign=atelier_mars
```

## Le tableau de bord mensuel

Chaque mois, Clara remplit un tableau simple :

```text
Mars – Instagram
Abonnés : 2 450 (+180)
Portée moyenne des Reels : 3 100 ; des carrousels : 1 400
Taux d'engagement moyen : 6,5 %
Clics sur le lien : 310
Réservations d'ateliers attribuées : 14 (sur 32)
Top 3 des contenus : « 3 plantes qui supportent l'oubli », « Avant/après rempotage », « 5 erreurs d'arrosage »
Moins bon contenu : publication promotionnelle sans conseil
```

## Tirer des enseignements

L'analyse débouche sur des **décisions** :

- quels **sujets** et **formats** fonctionnent le mieux ? En faire davantage ;
- quels **horaires** donnent les meilleurs résultats ?
- quels contenus génèrent des **actions** (clics, réservations) et pas seulement des vues ?
- que tester le mois prochain ?

## À retenir

- Les statistiques montrent ce qui fonctionne : portée, engagement, rétention, abonnés, clics, conversions.
- On calcule le taux d'engagement toujours avec la même méthode pour comparer.
- On relie les statistiques aux objectifs et on se méfie des indicateurs de vanité.
- Liens suivis, codes et question « comment nous avez-vous connus ? » mesurent l'impact business ; l'analyse débouche sur des décisions.

## Exercices

### Exercice 1 — Interpréter des statistiques

Ce mois-ci, les Reels de Clara ont une forte portée (5 000 en moyenne) mais génèrent peu de clics vers la page des ateliers, alors que ses carrousels touchent moins de monde (1 500) mais génèrent davantage de réservations. Que conclure et que faire ?

```solution-text
Les Reels sont efficaces pour la notoriété (découverte par de nouvelles personnes) ; les carrousels
convainquent davantage une audience déjà intéressée. Clara garde les deux : Reels pour attirer, carrousels
et stories pour convertir. Elle peut aussi ajouter aux Reels un appel à l'action plus clair vers les
ateliers, renvoyer vers un carrousel détaillé, et booster le carrousel qui convertit le mieux.
```
"""

M5_L2 = r"""
## Gérer une crise et protéger son compte

Une publication mal comprise, un client mécontent très suivi, un piratage : une **crise** peut survenir sur les réseaux sociaux. Une bonne préparation limite les dégâts.

## Les types de crise

- **Critique virale** : un avis négatif ou une vidéo critique largement partagée.
- **Erreur de communication** : une publication maladroite, une information fausse.
- **Problème produit ou service** : une plante malade vendue à de nombreux clients, un atelier annulé.
- **Piratage** du compte.
- **Usurpation** : un faux compte qui imite la marque (arnaque à un faux concours, par exemple).

## Réagir à une crise

1. **Évaluer** rapidement : que se passe-t-il ? Quelle ampleur ? La critique est-elle fondée ?
2. **Ne pas réagir à chaud**, mais ne pas tarder non plus : le silence peut être interprété comme du mépris.
3. **Reconnaître** les faits si l'erreur est réelle, s'excuser sincèrement.
4. **Expliquer** les mesures prises pour corriger.
5. Répondre de façon **cohérente** sur toutes les plateformes.
6. Poursuivre en **privé** avec les personnes concernées.
7. **Tirer les leçons** : qu'est-ce qui doit changer ?

```text
« Plusieurs d'entre vous nous ont signalé des moucherons dans les terreaux vendus la semaine dernière.
Merci de nous avoir prévenus et toutes nos excuses. Nous avons retiré ce lot de la vente et changé
de fournisseur. Si vous avez acheté du terreau entre le 3 et le 9 mars, passez en boutique ou écrivez-nous :
nous vous l'échangeons ou vous remboursons. »
```

## Ce qu'il ne faut pas faire

- Supprimer les critiques légitimes.
- Se justifier agressivement ou accuser les clients.
- Publier une réponse sans l'avoir relue à tête reposée.
- Continuer à publier des contenus promotionnels comme si de rien n'était pendant la crise.

## Sécuriser son compte

- **Mot de passe** robuste et unique, stocké dans un gestionnaire de mots de passe.
- **Double authentification** activée (de préférence avec une application d'authentification).
- Adresse email du compte **sécurisée** elle aussi.
- **Accès partagés** via les outils de gestion des plateformes (rôles, accès délégués) plutôt qu'en partageant le mot de passe.
- Méfiance face aux **messages frauduleux** (faux avertissement de violation des droits d'auteur, fausse offre de certification) qui cherchent à voler les identifiants.
- **Retirer** les accès des prestataires ou collaborateurs qui ne travaillent plus avec l'entreprise.

## En cas de piratage

Utiliser immédiatement les procédures de **récupération** de la plateforme, changer les mots de passe (compte et email), prévenir sa communauté par les autres canaux, et signaler les publications frauduleuses.

## Les faux comptes

Clara surveille les comptes qui imitent Pousse & Co, les **signale** à la plateforme et prévient sa communauté (« Nous n'organisons aucun concours demandant vos coordonnées bancaires »).

## À retenir

- Crises possibles : critique virale, erreur de communication, problème produit, piratage, usurpation.
- On évalue, on reconnaît, on explique les mesures, on répond de façon cohérente et on tire les leçons.
- On ne supprime pas les critiques légitimes et on n'attaque jamais les clients.
- Mot de passe robuste, double authentification, accès délégués et vigilance face aux arnaques sécurisent le compte.

## Exercices

### Exercice 1 — Préparer une réponse

Une vidéo d'un client affirmant que les plantes de Pousse & Co « meurent en une semaine » circule largement. Après vérification, il s'agit d'un cas isolé lié à un arrosage excessif. Comment Clara réagit-elle ?

```solution-text
Elle répond rapidement, calmement et sans accuser le client : elle le remercie, se dit désolée pour sa
plante, propose de l'aider en message (diagnostic, remplacement si un défaut est avéré) et partage, sans
polémique, une ressource utile sur l'arrosage. Elle peut publier un contenu pédagogique sur les causes
fréquentes de dépérissement après un achat, et rappeler sa politique de conseil et de garantie. Elle
reste courtoise même si les commentaires sont vifs et modère uniquement les propos injurieux.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez construire la **stratégie social media sur trois mois** d'une entreprise : Pousse & Co, votre propre activité ou une entreprise que vous connaissez. Comptez deux à trois heures.

## Étape 1 : objectifs et cible

- Définissez deux objectifs **SMART** et leurs indicateurs.
- Construisez deux **personas**.
- Formulez la **proposition de valeur** en une phrase.

## Étape 2 : plateformes et profil

- Choisissez une à trois plateformes et justifiez.
- Rédigez la **biographie** du profil principal et la liste des stories à la une.

## Étape 3 : ligne éditoriale

- Définissez trois ou quatre **piliers** avec leur répartition.
- Décrivez le **ton** et l'identité visuelle.
- Proposez deux **formats récurrents**.

## Étape 4 : calendrier et contenus

- Construisez le **calendrier** d'un mois (rythme réaliste, temps forts).
- Rédigez **trois contenus complets** : le scénario d'une vidéo courte, un carrousel (texte de chaque diapositive) et une légende avec appel à l'action.

## Étape 5 : communauté et partenariats

- Rédigez des règles d'**animation** et de **modération**.
- Proposez une **collaboration** avec un créateur (brief, mentions légales).

## Étape 6 : publicité et mesure

- Proposez une petite **campagne** (objectif, audience, budget, indicateurs).
- Construisez le **tableau de bord mensuel**.

## À retenir

- Une stratégie relie objectifs, cible, plateformes, ligne éditoriale, contenus, communauté et mesure.
- Elle doit être réaliste par rapport au temps et au budget disponibles.
- La mesure régulière permet de l'ajuster.

## Corrigé indicatif

```solution-text
Une stratégie réussie contient : des objectifs SMART reliés à l'activité (réservations, ventes, demandes
de devis) et non seulement aux abonnés ; des personas fondés sur des données réelles ; un choix de
plateformes justifié par la cible ; un profil optimisé ; des piliers où la valeur domine la promotion ;
un ton défini ; un calendrier tenable avec les temps forts ; des contenus avec accroche forte, sous-titres
et appel à l'action ; des règles de réponse et de modération ; une collaboration conforme à la loi sur
l'influence commerciale (mention claire, contrat) ; une campagne test à petit budget avec coût par
résultat ; un tableau de bord relié aux objectifs.
Erreurs fréquentes : trop de plateformes, rythme intenable, contenus uniquement promotionnels, absence de
mesure de l'impact business.
```

Bravo : vous savez utiliser les réseaux sociaux de façon stratégique pour développer votre activité.
"""

QUIZ_M1 = [
    ("single", "Que faut-il définir avant de publier ?", None,
     ["La couleur du logo", "Ses objectifs", "Le nombre d'emojis", "Un concours"], [1],
     "Les objectifs orientent les plateformes, les contenus et les indicateurs."),
    ("single", "Quel objectif est formulé de façon SMART ?", None,
     ["« Avoir plus d'abonnés »", "« Remplir 80 % des ateliers d'ici juin, dont un tiers via Instagram »", "« Être connu »", "« Publier souvent »"], [1],
     "Un objectif SMART est précis, mesurable, atteignable, réaliste et daté."),
    ("single", "Pourquoi ne pas dépendre uniquement des réseaux sociaux ?", None,
     ["Ils sont gratuits", "Les plateformes peuvent changer leurs règles ou suspendre un compte", "Ils sont interdits", "Ils n'ont pas de public"], [1],
     "Site, fiche d'établissement et newsletter sont des canaux que l'entreprise maîtrise."),
    ("single", "Qu'est-ce qu'un persona ?", None,
     ["Un faux compte", "Le portrait réaliste d'un client type construit à partir de données", "Un influenceur", "Un logo"], [1],
     "Il décrit besoins, freins, plateformes et contenus attendus."),
    ("single", "Quelle est une excellente source d'idées de contenus ?", None,
     ["Les questions récurrentes des clients", "Les contenus des concurrents copiés", "Le hasard", "Les publicités télévisées"], [0],
     "Répondre aux questions réelles crée des contenus utiles."),
    ("single", "À l'étape de décision du parcours client, quels contenus proposer ?", None,
     ["Uniquement du divertissement", "Avis clients, offre, informations pratiques", "Aucun contenu", "Des contenus sans rapport"], [1],
     "La personne hésite : on répond à ses objections et on facilite l'action."),
    ("single", "Quelle plateforme privilégier pour une offre B2B ?", None,
     ["TikTok uniquement", "LinkedIn", "Pinterest uniquement", "Aucune"], [1],
     "LinkedIn est le réseau professionnel par excellence."),
    ("single", "Pourquoi passer en compte professionnel ?", None,
     ["Pour payer moins d'impôts", "Pour accéder aux statistiques, à la publicité et aux boutons de contact", "Pour avoir plus d'abonnés automatiquement", "Par obligation légale"], [1],
     "Les statistiques sont indispensables pour piloter sa stratégie."),
    ("multiple", "Que doit contenir une bonne biographie de profil ?", None,
     ["La proposition de valeur", "La localisation si utile", "Un appel à l'action", "Le numéro de carte bancaire"], [0, 1, 2],
     "Le visiteur doit comprendre en quelques secondes ce que propose le compte."),
    ("true_false", "Filmer ou photographier une personne pour une publication commerciale nécessite son accord.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : le droit à l'image s'applique, avec l'autorisation des parents pour les mineurs."),
]

QUIZ_M2 = [
    ("single", "Que définit la ligne éditoriale ?", None,
     ["Le budget publicitaire", "Les sujets, le ton et les objectifs des contenus", "Le mot de passe", "Les horaires d'ouverture"], [1],
     "Elle garantit la cohérence et facilite la création."),
    ("single", "Quelle part des contenus devrait être directement promotionnelle ?", None,
     ["La totalité", "Une minorité", "Aucune", "La moitié exactement"], [1],
     "La majorité apporte de la valeur : utilité, divertissement, inspiration."),
    ("single", "À quoi servent les formats récurrents ?", None,
     ["À lasser l'audience", "À fidéliser et simplifier la création", "À contourner l'algorithme", "À rien"], [1],
     "« La plante facile du lundi » crée un rendez-vous."),
    ("single", "Qu'est-ce qui compte le plus pour la fréquence de publication ?", None,
     ["Publier dix fois par jour", "La régularité sur la durée", "Publier uniquement le dimanche", "Publier au hasard"], [1],
     "Un rythme tenable vaut mieux qu'un effort intense abandonné."),
    ("single", "Qu'est-ce que la production par lots ?", None,
     ["Acheter des contenus", "Produire plusieurs contenus en une session", "Publier tout en même temps", "Supprimer d'anciens contenus"], [1],
     "Elle fait gagner du temps et libère du temps pour l'animation."),
    ("multiple", "Qu'est-ce qui fait une bonne accroche ?", None,
     ["Une question qui concerne la cible", "Un bénéfice concret", "La curiosité", "Une promesse exagérée"], [0, 1, 2],
     "Les promesses trompeuses déçoivent et nuisent à la crédibilité."),
    ("single", "Quelle est la structure d'une légende efficace ?", None,
     ["Mots-clés seuls", "Accroche, contenu utile, appel à l'action, question, mots-clés", "Un long paragraphe sans saut de ligne", "Uniquement des emojis"], [1],
     "Elle guide le lecteur jusqu'à l'action."),
    ("single", "Pourquoi utiliser des mots-clés dans les textes et sous-titres ?", None,
     ["Par décoration", "Ils aident les plateformes à comprendre, recommander et rendre trouvables les contenus", "Par obligation légale", "Pour allonger le texte"], [1],
     "Quelques hashtags pertinents valent mieux qu'une longue liste générique."),
    ("single", "Sur LinkedIn, pourquoi soigner la première phrase ?", None,
     ["Elle est en gras", "Seules les premières lignes s'affichent avant « voir plus »", "Elle est traduite", "Elle est obligatoire"], [1],
     "Une première phrase forte donne envie de lire la suite."),
    ("true_false", "Ajouter des sous-titres aux vidéos les rend accessibles et adaptées au visionnage sans le son.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : beaucoup de vidéos sont regardées sans le son."),
]

QUIZ_M3 = [
    ("single", "Quel format est le plus mis en avant pour toucher de nouvelles personnes ?", None,
     ["Le texte long", "La vidéo courte verticale", "Le PDF", "L'email"], [1],
     "Reels, TikTok et Shorts peuvent être montrés à des non-abonnés."),
    ("single", "Que doivent montrer les premières secondes d'une vidéo courte ?", None,
     ["Le logo pendant 5 secondes", "Le sujet ou le résultat", "Une longue introduction", "Un écran noir"], [1],
     "L'accroche immédiate retient l'attention."),
    ("multiple", "Que faut-il pour tourner avec un smartphone ?", None,
     ["Filmer en vertical", "De la lumière naturelle", "Stabiliser le téléphone", "Une caméra de cinéma"], [0, 1, 2],
     "Un smartphone suffit avec de bonnes conditions de tournage."),
    ("single", "Quelle musique utiliser pour un compte professionnel ?", None,
     ["N'importe quel morceau célèbre", "Les bibliothèques prévues pour un usage commercial ou des musiques libres de droits", "La radio", "Aucune règle"], [1],
     "Certaines musiques populaires ne sont pas autorisées pour un usage commercial."),
    ("single", "Pourquoi les carrousels pédagogiques fonctionnent-ils bien ?", None,
     ["Ils sont courts", "Ils sont souvent enregistrés, ce qui favorise leur diffusion", "Ils sont gratuits", "Ils sont obligatoires"], [1],
     "Un message par diapositive et une première diapositive accrocheuse."),
    ("single", "À quoi servent particulièrement les stories ?", None,
     ["Aux contenus permanents uniquement", "Au quotidien, à l'interaction et aux annonces", "Aux contrats", "À la facturation"], [1],
     "Sondages, quiz et questions favorisent l'interaction."),
    ("single", "Comment utiliser l'IA pour créer des contenus ?", None,
     ["En publiant sans relire", "Comme assistant, en relisant et en personnalisant", "Jamais", "Pour copier d'autres comptes"], [1],
     "Les contenus doivent rester authentiques et exacts."),
    ("single", "Sur quoi s'appuient notamment les algorithmes de recommandation ?", None,
     ["Le prix des produits", "L'intérêt de l'utilisateur et l'engagement suscité", "La taille de l'entreprise", "Le hasard total"], [1],
     "La relation, la pertinence et la fraîcheur comptent aussi."),
    ("single", "Pourquoi ne pas acheter d'abonnés ?", None,
     ["C'est trop cher", "C'est contraire aux règles et fausse les statistiques et la diffusion", "C'est obligatoire", "Les abonnés achetés achètent beaucoup"], [1],
     "Les faux comptes n'interagissent pas et dégradent la visibilité."),
    ("true_false", "Pour savoir ce qui améliore les résultats, il vaut mieux changer un seul élément à la fois.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : sinon, on ne sait pas quel changement a fait la différence."),
]

QUIZ_M4 = [
    ("single", "Comment répondre aux commentaires ?", None,
     ["Jamais", "Rapidement, de façon personnalisée, en prolongeant l'échange", "Avec un message identique pour tous", "Uniquement aux compliments"], [1],
     "Les réponses créent la relation et la communauté."),
    ("single", "Que faire face à une critique légitime ?", None,
     ["La supprimer", "Remercier, reconnaître, proposer une solution, poursuivre en privé", "Attaquer le client", "L'ignorer"], [1],
     "Une critique bien traitée montre le sérieux de l'entreprise."),
    ("single", "Que faut-il pour un concours conforme ?", None,
     ["Rien", "Respecter les règles de la plateforme, un règlement et le RGPD", "Obliger à partager sur son profil", "Demander des coordonnées bancaires"], [1],
     "Les règles des plateformes et la réglementation encadrent les concours."),
    ("single", "Pourquoi les micro-créateurs conviennent-ils souvent aux petites entreprises ?", None,
     ["Ils sont toujours gratuits", "Leur audience est ciblée et engagée, et les coûts sont plus faibles", "Ils ont des millions d'abonnés", "Ils n'ont pas besoin de contrat"], [1],
     "L'adéquation avec la cible compte plus que la taille."),
    ("single", "Quel signal peut indiquer une audience artificielle ?", None,
     ["Des commentaires précis et variés", "Beaucoup d'abonnés mais très peu de commentaires génériques", "Une audience locale", "Des contenus soignés"], [1],
     "On vérifie l'engagement réel avant toute collaboration."),
    ("single", "Que prévoit la loi française sur l'influence commerciale ?", None,
     ["Aucune règle", "Une mention claire de la nature commerciale du contenu, entre autres obligations", "L'interdiction de toute collaboration", "Le paiement en espèces"], [1],
     "Des contrats écrits et des interdictions sectorielles s'appliquent aussi."),
    ("single", "Qu'est-ce que booster une publication ?", None,
     ["La supprimer", "La mettre en avant contre paiement auprès d'une audience choisie", "La republier", "La traduire"], [1],
     "C'est l'option publicitaire la plus simple."),
    ("single", "Budget 200 €, 800 clics : quel coût par clic ?", None,
     ["0,25 €", "4 €", "2,50 €", "0,40 €"], [0],
     "Le coût par clic se calcule ainsi : CPC = 200 / 800 = 0,25 €."),
    ("single", "Comment démarrer la publicité avec un petit budget ?", None,
     ["Tout dépenser le premier jour", "Tester plusieurs visuels et messages, puis concentrer le budget sur ce qui fonctionne", "Ne jamais mesurer", "Cibler le monde entier"], [1],
     "On laisse aussi aux campagnes le temps de se stabiliser."),
    ("multiple", "Quels éléments structurent une campagne publicitaire ?", None,
     ["La campagne et son objectif", "Les ensembles de publicités (audience, budget)", "Les publicités (visuels, textes)", "Le mot de passe du compte"], [0, 1, 2],
     "Cette structure permet de tester audiences et créations."),
]

QUIZ_M5 = [
    ("single", "Que mesure la portée ?", None,
     ["Le nombre de ventes", "Le nombre de comptes différents ayant vu le contenu", "Le nombre de commentaires", "Le chiffre d'affaires"], [1],
     "Les impressions comptent, elles, tous les affichages."),
    ("single", "380 interactions pour 4 200 de portée : quel taux d'engagement ?", None,
     ["Environ 9 %", "38 %", "4,2 %", "0,9 %"], [0],
     "Interactions divisées par la portée : 380 / 4 200 x 100 ≈ 9 %."),
    ("single", "Qu'est-ce qu'un indicateur de vanité ?", None,
     ["Un indicateur flatteur mais peu relié aux objectifs", "Le chiffre d'affaires", "Le taux de conversion", "Le coût par réservation"], [0],
     "Le nombre d'abonnés seul ne dit pas si l'activité progresse."),
    ("multiple", "Comment relier les réseaux sociaux aux ventes ?", None,
     ["Des liens suivis (UTM)", "Des codes promotionnels dédiés", "La question « Comment nous avez-vous connus ? »", "Le nombre d'emojis"], [0, 1, 2],
     "Ces outils mesurent l'impact business réel."),
    ("single", "Que faire après l'analyse mensuelle ?", None,
     ["Rien", "Prendre des décisions : formats, sujets, horaires à développer et tests à mener", "Supprimer le compte", "Acheter des abonnés"], [1],
     "L'analyse n'a de valeur que si elle débouche sur des actions."),
    ("single", "Lors d'une crise, quelle attitude adopter ?", None,
     ["Le silence total", "Évaluer, reconnaître si l'erreur est réelle, expliquer les mesures", "Accuser les clients", "Supprimer toutes les critiques"], [1],
     "Une réponse rapide, sincère et cohérente limite les dégâts."),
    ("single", "Que faut-il éviter pendant une crise ?", None,
     ["Répondre en privé aux personnes concernées", "Continuer les publications promotionnelles comme si de rien n'était", "Tirer les leçons", "Être cohérent"], [1],
     "Cela donne une impression d'indifférence."),
    ("single", "Comment partager l'accès à un compte avec un prestataire ?", None,
     ["Envoyer le mot de passe par email", "Utiliser les rôles et accès délégués des plateformes", "Publier le mot de passe", "Créer un compte au nom du prestataire"], [1],
     "On retire ces accès quand la collaboration prend fin."),
    ("single", "Qu'est-ce qui renforce le plus la sécurité d'un compte ?", None,
     ["Un mot de passe court", "La double authentification et un mot de passe unique", "Partager le mot de passe", "Désactiver les notifications"], [1],
     "L'email associé au compte doit aussi être sécurisé."),
    ("true_false", "Un message annonçant une violation de droits d'auteur et demandant de se reconnecter via un lien peut être une tentative de vol d'identifiants.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : on vérifie toujours directement dans l'application officielle."),
]

MODULES = [
    {"position": 1, "title": "Stratégie et cible", "status": "published",
     "description": "Objectifs, personas, plateformes et profils.",
     "lessons": [
         ("objectifs", "Pourquoi les réseaux sociaux ?", "Objectifs SMART, moyens, règles.", M1_L1, 20),
         ("cible", "Connaître sa cible", "Personas, parcours client, proposition de valeur.", M1_L2, 25),
         ("plateformes", "Choisir ses plateformes", "Panorama, profil optimisé, cohérence.", M1_L3, 25),
     ], "quiz": ("Quiz — Stratégie et cible", QUIZ_M1)},
    {"position": 2, "title": "Ligne éditoriale", "status": "published",
     "description": "Piliers, calendrier et rédaction.",
     "lessons": [
         ("ligne-editoriale", "Bâtir sa ligne éditoriale", "Piliers, ton, identité, charte.", M2_L1, 25),
         ("calendrier", "Le calendrier éditorial", "Rythme, temps forts, production par lots.", M2_L2, 20),
         ("rediger", "Rédiger pour les réseaux", "Accroches, légendes, appels à l'action.", M2_L3, 25),
     ], "quiz": ("Quiz — Ligne éditoriale", QUIZ_M2)},
    {"position": 3, "title": "Créer des contenus", "status": "published",
     "description": "Vidéo courte, carrousels, stories et algorithmes.",
     "lessons": [
         ("video-courte", "La vidéo courte", "Formats, tournage, montage, musique.", M3_L1, 25),
         ("visuels", "Images, carrousels et stories", "Carrousels, photos, stories, lives.", M3_L2, 25),
         ("algorithmes", "Comprendre les algorithmes", "Principes, bonnes et mauvaises pratiques.", M3_L3, 20),
     ], "quiz": ("Quiz — Créer des contenus", QUIZ_M3)},
    {"position": 4, "title": "Communauté et visibilité", "status": "published",
     "description": "Animation, créateurs et publicité.",
     "lessons": [
         ("communaute", "Animer sa communauté", "Réponses, interactions, concours, critiques.", M4_L1, 25),
         ("createurs", "Collaborer avec des créateurs", "Choix, cadre légal, brief.", M4_L2, 25),
         ("publicite", "La publicité sociale", "Objectifs, ciblage, budget, mesure.", M4_L3, 25),
     ], "quiz": ("Quiz — Communauté et visibilité", QUIZ_M4)},
    {"position": 5, "title": "Mesurer et progresser", "status": "published",
     "description": "Statistiques, crises, sécurité et mini-projet.",
     "lessons": [
         ("statistiques", "Analyser ses statistiques", "Indicateurs, impact business, décisions.", M5_L1, 25),
         ("crise", "Crises et sécurité du compte", "Réagir, protéger, prévenir.", M5_L2, 20),
         ("mini-projet", "Mini-projet : votre stratégie", "Trois mois de stratégie social media.", M5_L3, 40),
     ], "quiz": ("Quiz — Mesurer et progresser", QUIZ_M5)},
]
