"""Contenu de la formation « Créer et monter des vidéos courtes » (SMK Academy).

Fil rouge : Yanis, 26 ans, gère la communication de « Atelier Pâte & Four », boulangerie-pâtisserie de
Lille qui propose aussi des cours de pâtisserie. Il crée des Reels, TikTok et Shorts avec son smartphone.
Les applications et leurs fonctionnalités évoluent : la formation enseigne des principes de narration,
de tournage et de montage valables quels que soient les outils.
`scripts/build_seed.py --content video_courte --json` produit content/build/video-courte.json.
"""

COURSE = {
    "slug": "video-courte",
    "title": "Créer et monter des vidéos courtes",
    "subtitle": "Reels, TikTok et Shorts.",
    "description": (
        "Réalisez des vidéos courtes efficaces avec votre smartphone : comprendre les formats verticaux, "
        "trouver des idées, écrire une accroche et un scénario, filmer avec une bonne lumière et un bon son, "
        "monter, sous-titrer, ajouter musique et effets dans le respect des droits, publier et analyser vos "
        "résultats. Vous suivez Yanis, qui gère la communication d'une boulangerie-pâtisserie. Chaque leçon "
        "propose des exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Design et création",
    "category_slug": "design-creation",
    "topic": "Vidéo",
    "cover_label": "Vidéo",
    "level": "debutant",
    "duration_minutes": 300,
    "objectives": [
        "Comprendre les codes des vidéos courtes verticales",
        "Trouver des idées et scénariser une vidéo courte",
        "Filmer avec un téléphone : cadrage, lumière et son",
        "Monter, sous-titrer et habiller une vidéo",
        "Publier, analyser et améliorer ses vidéos",
    ],
    "prerequisites": ["Disposer d'un smartphone récent"],
    "status": "published",
    "is_premium": True,
    "position": 89,
}

M1_L1 = r"""
## Le format vidéo court

Les **vidéos courtes verticales** sont devenues l'un des formats les plus regardés sur les réseaux sociaux : **Reels** sur Instagram et Facebook, vidéos **TikTok**, **Shorts** sur YouTube. Elles durent généralement de quelques secondes à quelques minutes, mais les plus efficaces vont souvent droit au but.

Pour Atelier Pâte & Four, elles permettent de montrer ce qui donne envie : la pâte qui lève, les croissants qui dorent, le glaçage qui coule, l'ambiance des cours de pâtisserie.

## Pourquoi ce format fonctionne

- Les plateformes le **mettent en avant** et le montrent à des personnes qui ne suivent pas encore le compte.
- Il se regarde **sur téléphone**, en quelques secondes, dans les moments creux.
- Il est **immersif** : plein écran, son, mouvement.
- Il favorise l'**authenticité** : pas besoin de production coûteuse, une vidéo sincère filmée au téléphone peut très bien fonctionner.

## Les caractéristiques techniques

| Élément | Valeur courante |
|---|---|
| **Format** | Vertical 9:16 |
| **Résolution** | 1080 x 1920 pixels (Full HD vertical) ou plus |
| **Fréquence d'images** | 25 ou 30 images par seconde (60 pour des ralentis) |
| **Durée** | Variable selon les plateformes ; les durées maximales autorisées évoluent |
| **Son** | Essentiel : beaucoup de vidéos sont regardées avec le son, mais une part importante sans |

Les durées maximales et les recommandations changent régulièrement : Yanis vérifie les règles de chaque plateforme.

## Les grandes familles de vidéos courtes

| Famille | Exemple pour la boulangerie |
|---|---|
| **Éducative** (tutoriel, astuce) | « 3 erreurs qui font retomber vos macarons » |
| **Coulisses** | « 4 h du matin : la préparation des croissants » |
| **Divertissante** | Un moment drôle en cuisine, une tendance adaptée |
| **Satisfaisante** (ASMR, gestes précis) | Le feuilletage qui craque, la découpe d'un fraisier |
| **Storytelling** | L'histoire de la recette de la grand-mère du pâtissier |
| **Promotionnelle** | Annonce du cours de pâtisserie du samedi |

Une majorité de vidéos qui **apportent quelque chose** (apprendre, être ému, se divertir) et une minorité de vidéos directement promotionnelles : c'est ce qui fait revenir le public.

## Le matériel minimum

- Un **smartphone** récent (la qualité vidéo des téléphones actuels est excellente).
- De la **lumière** (une fenêtre suffit souvent).
- Un **trépied** ou un support pour stabiliser.
- Un **micro** simple (micro-cravate sans fil) si l'on parle face caméra.
- Une **application de montage**.

## À retenir

- Les vidéos courtes verticales (Reels, TikTok, Shorts) sont mises en avant et se regardent sur téléphone.
- Format vertical 9:16, résolution 1080 x 1920, son soigné ; les durées maximales évoluent.
- Éducatives, coulisses, divertissantes, satisfaisantes, storytelling, promotionnelles : on privilégie la valeur.
- Un smartphone, de la lumière, un trépied, un micro simple et une application de montage suffisent.

## Exercices

### Exercice 1 — Classer des idées

Classez ces idées de vidéos par famille : (a) « Comment réussir une pâte à choux » ; (b) le chef qui goûte et réagit à une nouvelle recette ratée ; (c) le glaçage miroir versé sur un entremets ; (d) « Inscrivez-vous au cours de pâtisserie de samedi ».

```solution-text
(a) Éducative (tutoriel).
(b) Divertissante (et coulisses).
(c) Satisfaisante (geste précis et visuel).
(d) Promotionnelle.
```
"""

M1_L2 = r"""
## Trouver des idées

Le plus difficile n'est souvent pas de filmer, mais de **trouver quoi filmer** régulièrement. Yanis s'organise pour ne jamais manquer d'idées.

## Les sources d'idées

- **Les questions des clients** : « Comment garder un pain frais plus longtemps ? », « Pourquoi mes cookies s'étalent ? ».
- **Le quotidien** de l'entreprise : fournées, livraisons de farine, nouvelle recette, préparation d'une commande spéciale.
- **Les temps forts** : galette des rois, Pâques, fête des mères, Noël, rentrée.
- **Les tendances** : formats, sons, défis du moment, à adapter à son univers.
- **Les commentaires** sous les vidéos précédentes.
- **Les vidéos qui ont bien fonctionné** : en faire des suites ou des variantes.
- **L'observation** d'autres créateurs, sans copier.

## Les piliers de contenu

Yanis définit trois piliers récurrents, pour garder une ligne cohérente :

```text
1. Savoir-faire : gestes, techniques, astuces de pâtissier (40 %)
2. Coulisses et équipe : la vie de l'atelier, les personnes (35 %)
3. Offre : produits du moment, cours de pâtisserie, événements (25 %)
```

## Les séries

Les **séries** récurrentes fidélisent et facilitent la production :

- « L'erreur de la semaine » : une erreur fréquente en pâtisserie et sa solution ;
- « 4 h du mat' » : les coulisses de la première fournée ;
- « Avant / après » : de la pâte crue au produit fini ;
- « Vos questions » : réponse en vidéo à un commentaire.

## La banque d'idées

Yanis tient une **banque d'idées** dans son téléphone (application de notes ou tableur) qu'il enrichit dès qu'une idée surgit. Chaque idée comporte : le sujet, le pilier, l'accroche possible, le format, les plans à filmer.

```text
Idée : pourquoi les croissants sont feuilletés
Pilier : savoir-faire
Accroche : « Voici pourquoi votre croissant a 27 couches »
Format : explication rapide + gros plans du tourage
Plans : beurre, pliage, coupe d'un croissant en gros plan
```

## Adapter une tendance

Une tendance (un son, un format) peut donner de la visibilité, à condition de l'**adapter** :

- vérifier qu'elle convient à la marque et au public ;
- y apporter son **angle** propre (la tendance « une journée dans ma vie » devient « une journée dans la vie d'un pâtissier ») ;
- agir **vite**, car les tendances passent ;
- vérifier que le son est **autorisé** pour un compte professionnel.

## Le calendrier

Yanis planifie ses publications sur un **calendrier** mensuel : un rythme réaliste (trois vidéos par semaine), les temps forts anticipés, de la place pour l'actualité. Il produit **par lots** : une matinée de tournage par semaine pour plusieurs vidéos.

## À retenir

- Les idées viennent des questions des clients, du quotidien, des temps forts, des tendances et des commentaires.
- Des piliers de contenu et des séries récurrentes donnent une ligne cohérente et fidélisent.
- Une banque d'idées toujours alimentée évite la page blanche.
- Les tendances s'adaptent à sa marque ; un calendrier réaliste et la production par lots organisent le travail.

## Exercices

### Exercice 1 — Proposer une série

Proposez une série récurrente pour une fleuriste et décrivez trois épisodes.

```solution-text
Série : « Le bouquet de la semaine en 30 secondes ».
Épisode 1 : composition d'un bouquet de tulipes de saison, avec une astuce pour qu'elles durent plus
longtemps.
Épisode 2 : bouquet champêtre pour un anniversaire, du choix des fleurs au papier d'emballage.
Épisode 3 : bouquet réalisé à partir de la question d'un abonné (« Que choisir pour une fête des mères à
moins de 30 € ? »).
Chaque épisode suit la même structure : accroche, composition accélérée, résultat final, astuce.
```
"""

M1_L3 = r"""
## L'accroche et la structure

Dans un fil de vidéos qui défile, le spectateur décide **en une ou deux secondes** s'il continue à regarder. L'**accroche** est donc décisive. Ensuite, la **structure** doit retenir son attention jusqu'à la fin.

## Les types d'accroches

| Type | Exemple |
|---|---|
| **Le résultat d'abord** | Montrer le fraisier terminé, puis « Voici comment je l'ai fait » |
| **La question** | « Pourquoi votre pain n'est jamais aussi croustillant qu'en boulangerie ? » |
| **L'erreur** | « Arrêtez de mettre vos croissants au réfrigérateur » |
| **La promesse** | « Une pâte à crêpes sans grumeaux en 30 secondes » |
| **Le chiffre** | « 3 secrets de pâtissier pour des choux qui gonflent » |
| **La curiosité** | « Ce que personne ne vous dit sur le beurre » |
| **Le mouvement fort** | Un geste spectaculaire dès la première image |

L'accroche combine souvent **l'image**, le **texte à l'écran** et la **voix**. Elle doit être **honnête** : promettre ce que la vidéo tient réellement.

## La structure d'une vidéo courte

```text
1. Accroche (0-2 s) : capter l'attention
2. Contexte (2-5 s) : pourquoi regarder (le problème, l'enjeu)
3. Développement : les étapes, l'explication, l'histoire, avec un rythme soutenu
4. Résultat ou révélation : la satisfaction attendue
5. Fin : appel à l'action ou boucle
```

## Le rythme

- **Couper** tous les temps morts : un plan dure rarement plus de deux ou trois secondes.
- Varier les **plans** (large, moyen, gros plan).
- Garder **une seule idée** par vidéo.
- Créer une **tension** : le spectateur veut voir le résultat final.

## La fin

- Un **appel à l'action** naturel : « Enregistrez la recette », « Dites-moi en commentaire votre viennoiserie préférée », « Le cours de samedi est dans la bio ».
- Une **boucle** : la fin s'enchaîne avec le début, ce qui incite à revoir la vidéo (et augmente le temps de visionnage).
- Éviter les fins trop longues (logo pendant cinq secondes) : le spectateur décroche.

## La durée idéale

Il n'existe pas de durée parfaite : une vidéo doit durer **le temps nécessaire et pas plus**. Une astuce tient en 15 secondes, un tutoriel peut demander une minute ou plus. Ce qui compte : que le spectateur regarde **jusqu'au bout**. Yanis teste plusieurs durées et observe le taux de rétention.

## L'exemple de Yanis

```text
Vidéo : « Pourquoi vos choux ne gonflent pas »
0-2 s : gros plan sur des choux ratés et plats → texte « Vos choux ressemblent à ça ? »
2-5 s : le pâtissier face caméra : « C'est presque toujours à cause d'une de ces 3 erreurs. »
5-20 s : erreur 1 (pâte trop liquide), erreur 2 (four ouvert trop tôt), erreur 3 (température), avec
         plans rapides de démonstration
20-25 s : une plaque de choux parfaitement gonflés sort du four
25-28 s : « Enregistrez pour votre prochaine fournée » + réponse dans les commentaires
```

## À retenir

- L'accroche décide en une ou deux secondes : résultat d'abord, question, erreur, promesse, chiffre, curiosité, mouvement.
- Structure : accroche, contexte, développement, résultat, fin.
- Le rythme repose sur des plans courts et variés, une seule idée et une tension vers le résultat.
- La fin propose un appel à l'action ou une boucle ; la vidéo dure le temps nécessaire, pas plus.

## Exercices

### Exercice 1 — Écrire trois accroches

Proposez trois accroches différentes pour une vidéo montrant comment faire une brioche moelleuse.

```solution-text
1. Résultat d'abord : la brioche dorée qu'on déchire, filante et moelleuse, avec le texte « La brioche la
   plus moelleuse de ma vie (et elle est facile) ».
2. Erreur : « Si votre brioche est sèche, c'est sûrement à cause de cette étape. »
3. Chiffre : « 3 secrets de boulanger pour une brioche qui file. »
```
"""

M2_L1 = r"""
## Écrire le scénario

Même pour une vidéo de 30 secondes, un **scénario** fait gagner du temps au tournage et au montage. Il évite d'oublier des plans et garantit une vidéo structurée.

## Le scénario simplifié

Pour les vidéos courtes, Yanis utilise un format en **trois colonnes** : temps, image, son et texte.

```text
Vidéo : « La galette des rois en 30 secondes »
Temps   | Image                                   | Son / texte à l'écran
0-2 s   | Gros plan : couteau qui coupe la galette | Texte : « 48 heures de travail pour ça »
2-6 s   | Pâte feuilletée qu'on étale              | Voix : « Tout commence par la pâte feuilletée »
6-12 s  | Tourage du beurre, pliages               | Texte : « 6 tours, 729 couches »
12-18 s | Frangipane étalée, fève déposée          | Voix : « La frangipane maison »
18-24 s | Dorure, motif au couteau                 | Musique qui monte
24-28 s | Sortie du four, galette dorée            | Son du feuilletage qui craque
28-30 s | Logo discret + « En boutique jusqu'au 31 » | Texte
```

## La liste des plans

À partir du scénario, Yanis dresse la **liste des plans** (shot list) à tourner, regroupés par lieu et par moment pour tourner efficacement :

```text
Plans plan de travail (lumière fenêtre, matin)
1. Gros plan : pâte qu'on étale au rouleau (vue de dessus)
2. Plan moyen : pliage de la pâte
3. Gros plan : frangipane étalée
4. Très gros plan : fève déposée
5. Gros plan : dorure au pinceau
Plans four
6. Plan moyen : enfournement
7. Gros plan : galette qui dore (à travers la vitre)
8. Plan moyen : sortie du four
Plans finaux
9. Gros plan : découpe (son du feuilletage)
```

## Écrire pour la voix off

Si la vidéo comporte une **voix off** ou une prise de parole face caméra :

- phrases **courtes**, langage parlé ;
- un message clair par phrase ;
- lire le texte à voix haute pour vérifier la durée (en moyenne, on prononce environ deux à trois mots par seconde) ;
- garder un ton naturel : apprendre les idées plutôt que réciter mot à mot.

## Les vidéos sans scénario précis

Les vidéos de **coulisses** ou spontanées n'ont pas besoin d'un scénario détaillé, mais d'une **intention** claire (« montrer l'ambiance de 4 h du matin ») et de quelques plans prévus (l'arrivée, le pétrin, le four, les premières baguettes). Yanis filme ensuite largement et construit l'histoire au montage.

## Penser au son

Le scénario indique aussi le **son** : voix, musique, sons naturels (le craquement du pain, le bruit du batteur). Les sons naturels rendent les vidéos de cuisine particulièrement vivantes.

## Penser aux personnes filmées

Si des salariés ou des clients apparaissent, Yanis recueille leur **accord écrit** (droit à l'image), et celui des **parents** pour les enfants filmés pendant un cours de pâtisserie.

## À retenir

- Un scénario, même court, fait gagner du temps et structure la vidéo.
- Le format temps / image / son et texte suffit pour les vidéos courtes ; la liste des plans organise le tournage.
- La voix off utilise des phrases courtes et un langage parlé ; on vérifie la durée à voix haute.
- Les vidéos spontanées nécessitent une intention et quelques plans prévus ; on prévoit le son et le droit à l'image.

## Exercices

### Exercice 1 — Rédiger une liste de plans

Rédigez la liste de six plans pour une vidéo « Une journée au cours de pâtisserie du samedi ».

```solution-text
1. Plan large : les participants qui arrivent et mettent leur tablier (avec leur accord écrit).
2. Plan moyen : le chef qui explique la recette.
3. Gros plan : les mains d'un participant qui pochent la pâte à choux.
4. Gros plan : les choux qui gonflent dans le four.
5. Plan moyen : la dégustation, les sourires.
6. Plan final : les participants qui montrent leurs créations, avec le texte « Prochain cours : samedi
   15 mars, lien dans la bio ».
```
"""

M2_L2 = r"""
## Le cadrage et les plans

Le **cadrage** détermine ce que le spectateur voit et comment il le perçoit. Varier les plans rend la vidéo dynamique et claire.

## Filmer en vertical

Pour les vidéos courtes, on filme **en vertical** (téléphone tenu debout), au format 9:16. Recadrer une vidéo horizontale en vertical fait perdre de la qualité et coupe souvent le sujet.

## Les valeurs de plan

| Plan | Ce qu'il montre | Usage |
|---|---|---|
| **Plan large** | L'environnement entier | Situer la scène (la boutique, l'atelier) |
| **Plan moyen** | Une personne en entier ou à mi-corps | Une action, une personne qui parle |
| **Gros plan** | Un visage, des mains, un objet | L'émotion, le détail d'un geste |
| **Très gros plan** | Un détail | La texture d'une pâte, une goutte de caramel |

En vertical, les **gros plans** et les **plans moyens** fonctionnent particulièrement bien : l'écran du téléphone est petit, les détails doivent être visibles.

## Les angles

- **À hauteur des yeux** : neutre, naturel, pour parler face caméra.
- **Vue de dessus** (plongée verticale) : idéale pour les recettes (les mains qui travaillent sur le plan de travail).
- **Contre-plongée** (caméra en dessous) : donne de la grandeur (une pièce montée).
- **Plan subjectif** (point de vue) : comme si le spectateur faisait le geste lui-même.

## La composition

- Appliquer la **règle des tiers** (activer la grille de l'appareil photo) : placer le sujet sur une ligne ou une intersection.
- Laisser de l'**espace** dans la direction du regard ou du mouvement.
- Garder un **arrière-plan** propre et cohérent (ranger le plan de travail, éviter les objets qui distraient).
- Penser aux **zones de l'interface** : en haut et en bas de l'écran, les noms, légendes et boutons des applications masquent une partie de l'image ; on garde l'essentiel au centre.

## Les mouvements de caméra

- **Plan fixe** sur trépied : stable, idéal pour les gestes et les prises de parole.
- **Panoramique** lent (la caméra pivote) : découvrir un étalage.
- **Travelling** (la caméra se déplace) : avancer vers le four.
- **Révélation** : partir d'un détail ou d'un objet au premier plan pour révéler le sujet.

Les mouvements doivent être **lents** et **fluides**. La stabilisation intégrée des téléphones aide, mais un **stabilisateur** (gimbal) ou des mouvements maîtrisés donnent un résultat plus professionnel.

## Filmer pour le montage

- Filmer chaque plan **quelques secondes de plus** que nécessaire, avant et après l'action, pour avoir de la marge au montage.
- Filmer des **plans de coupe** (détails, ambiance) pour dynamiser et masquer les coupes.
- Garder une **cohérence** de direction et de lumière entre les plans d'une même séquence.

## À retenir

- On filme en vertical au format 9:16.
- Plans larges, moyens, gros plans et très gros plans ; en vertical, les plans serrés fonctionnent bien.
- Vue de dessus pour les recettes, règle des tiers, arrière-plan propre et sujet loin des zones d'interface.
- Mouvements lents et fluides ; on filme avec de la marge et des plans de coupe.

## Exercices

### Exercice 1 — Choisir les plans

Pour une vidéo montrant la décoration d'un gâteau d'anniversaire, proposez un plan pour chaque étape : présentation de la pâtissière, étalage de la crème, pose des fruits, écriture du prénom, résultat final.

```solution-text
Présentation : plan moyen face caméra, à hauteur des yeux.
Étalage de la crème : vue de dessus sur le gâteau, plan fixe sur trépied.
Pose des fruits : gros plan sur les mains et les fruits.
Écriture du prénom : très gros plan sur la poche à douille.
Résultat final : léger mouvement de révélation ou contre-plongée sur le gâteau terminé, puis plan moyen de
la pâtissière qui le présente.
```
"""

M2_L3 = r"""
## La lumière

La **lumière** est l'élément qui fait le plus de différence entre une vidéo amateur et une vidéo professionnelle. Un smartphone filme très bien… à condition d'avoir suffisamment de lumière, et de la bonne lumière.

## La lumière naturelle

La **lumière du jour** est gratuite et flatteuse :

- se placer **face à une fenêtre** (le sujet regarde la fenêtre) pour une lumière douce sur le visage ;
- éviter le **soleil direct**, qui crée des ombres dures et des zones brûlées ; un voilage ou un rideau fin diffuse la lumière ;
- éviter le **contre-jour** (fenêtre derrière le sujet) qui rend le sujet sombre, sauf effet voulu ;
- tourner aux heures où la lumière est **stable** pour garder une cohérence entre les plans.

## La lumière artificielle

Quand la lumière naturelle ne suffit pas (atelier à 4 h du matin, hiver) :

- un **panneau LED** ou un **anneau lumineux** (ring light) apporte une lumière contrôlée ;
- une **lumière douce** (diffusée) est plus flatteuse qu'une lumière dure ;
- attention au **mélange** de lumières de couleurs différentes (néons bleutés, ampoules jaunes, fenêtre) qui donne des teintes incohérentes ; on choisit une source dominante et on ajuste la température de couleur si possible.

## L'éclairage en trois points

Le schéma classique de l'éclairage :

```text
1. Lumière principale (key light) : la source la plus forte, de côté-face
2. Lumière d'appoint (fill light) : de l'autre côté, plus faible, pour adoucir les ombres
   (un simple réflecteur blanc ou un carton peut suffire)
3. Contre-jour (back light) : derrière le sujet, pour le détacher du fond (facultatif)
```

Pour les vidéos de recettes en vue de dessus, une source douce sur le côté et un réflecteur de l'autre côté suffisent souvent.

## Les réglages du téléphone

- **Nettoyer l'objectif** (les traces de doigts rendent l'image floue et laiteuse, fréquent en cuisine).
- **Verrouiller la mise au point et l'exposition** (appui long sur le sujet sur la plupart des téléphones) pour éviter les variations pendant le plan.
- Ajuster l'**exposition** si l'image est trop claire ou trop sombre.
- Choisir une **résolution** et une **fréquence d'images** cohérentes (par exemple 1080p ou 4K à 30 images par seconde ; 60 images par seconde pour des ralentis).
- Éviter le **zoom numérique** qui dégrade l'image : se rapprocher plutôt.
- Utiliser l'**objectif principal** du téléphone, souvent le meilleur, plutôt que la caméra frontale pour les plans importants (selon les modèles).

## Mettre en valeur les produits

Pour la nourriture, la lumière de côté ou de trois-quarts arrière fait ressortir les **textures** (le feuilletage, le brillant d'un glaçage). Yanis évite la lumière trop dure qui écrase les volumes, et filme les produits encore chauds pour capter la vapeur.

## À retenir

- La lumière fait la différence : face à une fenêtre, sans soleil direct ni contre-jour subi.
- Panneau LED ou anneau lumineux complètent ; on évite le mélange de lumières de couleurs différentes.
- L'éclairage en trois points : lumière principale, appoint (réflecteur), contre-jour.
- Objectif propre, mise au point et exposition verrouillées, pas de zoom numérique ; lumière de côté pour les textures.

## Exercices

### Exercice 1 — Corriger un tournage

Yanis filme le chef face caméra devant une grande fenêtre ensoleillée : le visage est sombre et le fond complètement blanc. Que doit-il changer ?

```solution-text
Le chef est en contre-jour. Yanis le place face à la fenêtre (ou de trois-quarts face à elle), de façon
que la lumière éclaire son visage, avec un fond sans fenêtre. Si le soleil est direct, il le diffuse avec
un voilage. Il peut ajouter un réflecteur blanc de l'autre côté pour adoucir les ombres, puis verrouiller
la mise au point et l'exposition sur le visage du chef.
```
"""

M3_L1 = r"""
## Le son

Le spectateur pardonne une image moyenne, mais beaucoup moins un **son** de mauvaise qualité : voix inaudible, écho, bruit de fond. Le son est la moitié de la vidéo.

## Les sources de son

- **La voix** (face caméra ou voix off).
- **Les sons naturels** (ambiance) : le craquement du pain, le batteur, le four qui s'ouvre. Ils rendent les vidéos culinaires immersives.
- **La musique**.
- **Les effets sonores** (avec modération).

## Bien enregistrer la voix

- Se placer dans un endroit **calme** : couper les machines bruyantes si possible (hotte, batteur, radio) pendant la prise de parole.
- Éviter les pièces vides et carrelées qui créent de l'**écho** ; les tissus, rideaux et meubles absorbent le son.
- Rapprocher le micro de la bouche : le micro du téléphone placé à deux mètres capte surtout la pièce.
- Utiliser un **micro-cravate** (filaire ou sans fil, compatible avec le téléphone) pour une voix claire et constante.
- Faire un **test** et écouter au casque avant de tourner toute la séquence.
- Garder un niveau sonore **constant** : parler sans crier, à distance régulière du micro.

## La voix off

La **voix off** est enregistrée séparément, puis placée sur les images au montage. Avantages : on peut réenregistrer jusqu'à obtenir une bonne prise, sans refaire les images. Yanis l'enregistre dans un endroit calme (une voiture à l'arrêt ou un placard rempli de vêtements font d'excellentes « cabines »), téléphone ou micro à une vingtaine de centimètres.

## Les sons naturels

Yanis enregistre des **sons d'ambiance** et des sons de détail en plus des images : quelques secondes de silence de l'atelier (utile au montage), le croustillant d'une baguette qu'on casse micro tout proche. Ces sons sont souvent plus percutants que la musique pour les vidéos de cuisine.

## Le son et l'accessibilité

Une part importante des vidéos est regardée **sans le son** (transports, bureau) ; certaines personnes sont sourdes ou malentendantes. Les **sous-titres** et le texte à l'écran sont donc indispensables (module suivant).

## Les problèmes fréquents

| Problème | Solution |
|---|---|
| Voix trop faible | Rapprocher le micro, micro-cravate |
| Écho | Pièce moins vide, tissus, micro plus proche |
| Bruit de fond (hotte, rue) | Couper la source, changer de lieu, réduire le bruit au montage avec modération |
| Vent en extérieur | Bonnette (protection en mousse ou fourrure) sur le micro |
| Saturation (son qui grésille) | Parler moins fort ou éloigner légèrement le micro |

## À retenir

- Le son compte autant que l'image : voix claire, sons naturels, musique, effets avec modération.
- Pour la voix : lieu calme, sans écho, micro proche (micro-cravate), test au casque.
- La voix off et les sons naturels enregistrés à part enrichissent le montage.
- Les sous-titres sont indispensables pour les visionnages sans son et l'accessibilité.

## Exercices

### Exercice 1 — Résoudre un problème de son

Lors d'un tournage au cours de pâtisserie, la voix du chef est couverte par le bruit des batteurs et résonne dans la cuisine carrelée. Proposez trois solutions.

```solution-text
1. Équiper le chef d'un micro-cravate sans fil, proche de la bouche, pour capter sa voix plutôt que la
   pièce.
2. Demander une courte pause des batteurs pendant les explications importantes, et filmer les gestes
   avec les batteurs à un autre moment.
3. Enregistrer les explications en voix off dans un endroit calme après le cours et les placer sur les
   images au montage, en conservant le son des batteurs en fond, à faible volume, comme ambiance.
```
"""

M3_L2 = r"""
## Le montage

Le **montage** transforme les plans bruts en une vidéo rythmée et cohérente. C'est souvent là que la vidéo prend vie.

## Les outils de montage

| Type | Exemples | Usage |
|---|---|---|
| **Éditeurs intégrés** des plateformes | Éditeurs d'Instagram, TikTok, YouTube | Montages simples, accès direct aux sons et effets de la plateforme |
| **Applications mobiles** de montage | CapCut, InShot, VN et d'autres | Montage complet sur téléphone, sous-titres automatiques, modèles |
| **Logiciels sur ordinateur** | DaVinci Resolve (version gratuite), Adobe Premiere Pro, Final Cut Pro | Montages plus avancés, étalonnage, son |

Yanis monte la plupart de ses vidéos sur une application mobile, et ses vidéos plus élaborées sur ordinateur. Il vérifie les **conditions d'utilisation** des applications (droits sur les contenus, utilisation commerciale des modèles, sons et effets).

## Les étapes du montage

```text
1. Importer et trier les plans (supprimer les ratés)
2. Construire la trame selon le scénario (le « bout à bout »)
3. Couper : garder uniquement les meilleurs moments, supprimer les temps morts
4. Ajuster le rythme (durée de chaque plan, coupes sur le mouvement ou le temps fort de la musique)
5. Ajouter les textes et les sous-titres
6. Travailler le son (voix, sons naturels, musique, niveaux)
7. Ajuster les couleurs (étalonnage léger)
8. Relire, corriger, exporter
```

## Couper efficacement

- **Couper dans le mouvement** : passer d'un plan à l'autre pendant un geste donne une impression de continuité.
- **Couper les respirations** et les hésitations dans une prise de parole (« jump cuts » acceptés dans les vidéos courtes).
- **Commencer fort** : la première image est la plus importante.
- **Accélérer** les étapes longues (pétrissage, cuisson) en accéléré (timelapse) ou en ne gardant que des extraits.
- Utiliser des **ralentis** pour les moments satisfaisants (le chocolat qui coule).

## Les transitions

La transition la plus utilisée est la **coupe franche** (passage direct d'un plan à l'autre). Les transitions spectaculaires (tourbillons, glissements) sont à utiliser avec **parcimonie** : elles peuvent paraître datées et distraire. Les transitions **créatives** filmées (la main qui passe devant l'objectif, un objet qui sort du cadre et entre dans le suivant) sont souvent plus élégantes.

## Le rythme et la musique

Caler les coupes sur le **rythme** de la musique (les temps forts) rend la vidéo plus dynamique. Le rythme s'adapte au contenu : rapide pour une vidéo énergique, plus posé pour un tutoriel où il faut comprendre les gestes.

## L'étalonnage

L'**étalonnage** (correction des couleurs) harmonise les plans : luminosité, contraste, saturation, température de couleur. Pour la nourriture, on garde des couleurs **fidèles** et appétissantes, sans saturation excessive ni filtre qui dénature les produits.

## Revoir avant d'exporter

Yanis revoit sa vidéo **sur téléphone**, au moins une fois avec le son et une fois sans, en se demandant : l'accroche est-elle forte ? Y a-t-il des longueurs ? Les textes sont-ils lisibles et sans faute ? Il fait parfois relire par un collègue.

## À retenir

- Éditeurs intégrés, applications mobiles ou logiciels sur ordinateur selon le niveau de complexité.
- Étapes : trier, construire la trame, couper, rythmer, textes, son, couleurs, relecture.
- On coupe dans le mouvement, on supprime les temps morts, on commence fort, on accélère les étapes longues.
- Coupes franches et transitions créatives plutôt qu'effets spectaculaires ; étalonnage fidèle ; relecture sur téléphone.

## Exercices

### Exercice 1 — Monter une séquence

Yanis dispose de 4 minutes de rushes sur la fabrication de pains au chocolat. Il veut une vidéo de 30 secondes. Décrivez son approche de montage.

```solution-text
1. Trier les rushes et repérer les meilleurs moments : tourage, découpe, roulage avec les barres de
   chocolat, dorure, sortie du four, pain au chocolat coupé qui fume.
2. Commencer par le résultat (pain au chocolat coupé, chocolat fondant) comme accroche.
3. Enchaîner les étapes en plans de 1 à 2 secondes, avec des coupes dans le mouvement ; accélérer le
   tourage et la cuisson.
4. Ajouter les textes clés (« 3 jours de préparation », « 27 couches de feuilletage ») et les sous-titres
   de la voix éventuelle.
5. Caler les coupes sur la musique, garder les sons naturels du feuilletage.
6. Finir sur un appel à l'action (« Dispo dès 7 h en boutique ») ou une boucle avec l'image du début.
7. Revoir sur téléphone avec et sans son, puis exporter.
```
"""

M3_L3 = r"""
## Sous-titres, textes et musique

L'**habillage** de la vidéo (textes, sous-titres, musique, effets) renforce le message et l'accessibilité, à condition de rester lisible et de respecter les droits.

## Les sous-titres

Les **sous-titres** sont indispensables :

- une part importante des vidéos est regardée **sans le son** ;
- ils rendent la vidéo **accessible** aux personnes sourdes ou malentendantes ;
- ils aident à **retenir** l'attention et la compréhension ;
- les plateformes peuvent analyser le texte affiché et les sous-titres pour comprendre le sujet.

Les applications de montage et les plateformes proposent des **sous-titres automatiques** : pratiques, mais à **relire systématiquement** (erreurs de transcription, noms propres, termes techniques comme « frangipane » ou « tourage »).

Règles de lisibilité :

- **taille** suffisante et police lisible ;
- **contraste** fort (texte blanc avec contour ou fond sombre) ;
- **une ou deux lignes** à la fois, phrases découpées logiquement ;
- placement au **centre** de l'écran, hors des zones recouvertes par l'interface de l'application ;
- **synchronisation** précise avec la voix.

## Le texte à l'écran

En plus des sous-titres, des **textes** courts structurent la vidéo :

- l'**accroche** écrite dans les premières secondes ;
- les **étapes** (« Étape 1 : le tourage ») ;
- les **chiffres clés** ;
- l'**appel à l'action** final.

Un texte doit rester affiché **assez longtemps** pour être lu (règle pratique : environ une seconde pour trois à quatre mots, au minimum).

## La musique

La musique crée l'**ambiance** et le rythme. Mais elle est protégée par le **droit d'auteur** :

- les plateformes proposent des **bibliothèques** de musiques, mais pour les **comptes professionnels**, l'accès aux musiques commerciales populaires peut être limité ; on utilise alors les bibliothèques prévues pour un usage commercial ;
- les musiques **libres de droits** ou sous licence (achetées pour un usage commercial) peuvent être utilisées selon les conditions de leur licence ;
- utiliser une musique sans droits peut entraîner la **suppression** de la vidéo, la coupure du son ou des sanctions sur le compte.

Le **volume** de la musique doit rester **inférieur** à celui de la voix : la musique accompagne, elle ne couvre pas.

## Les effets et autocollants

Émojis, autocollants, effets sonores, filtres : ils peuvent apporter de l'humour ou souligner un moment, mais leur excès fait perdre en crédibilité. Yanis les utilise avec **parcimonie**, en cohérence avec l'image de la boulangerie.

## La cohérence de marque

Yanis définit un **style** récurrent : mêmes polices pour les textes, mêmes couleurs (celles de la boulangerie), même style de sous-titres, éventuellement un court élément d'identité (logo discret, signature sonore). Ses vidéos sont reconnaissables au premier coup d'œil.

## Les couvertures

La **couverture** (miniature) apparaît sur le profil : Yanis choisit une image attractive avec un titre court, dans un style cohérent pour que son profil soit harmonieux.

## À retenir

- Les sous-titres sont indispensables ; les sous-titres automatiques se relisent toujours.
- Sous-titres et textes : taille suffisante, contraste fort, une ou deux lignes, centre de l'écran, durée de lecture suffisante.
- La musique est protégée : bibliothèques autorisées pour les comptes professionnels ou licences commerciales ; volume inférieur à la voix.
- Effets avec parcimonie, style de marque cohérent et couvertures soignées.

## Exercices

### Exercice 1 — Corriger un habillage

Une vidéo de Yanis comporte des sous-titres automatiques non relus (« la franche le pane » au lieu de « la frangipane »), un texte jaune fin sur fond clair placé tout en bas de l'écran et une chanson populaire non autorisée pour les comptes professionnels. Que corriger ?

```solution-text
1. Relire et corriger les sous-titres (« la frangipane »), en vérifiant les termes techniques et la
   synchronisation.
2. Remplacer le texte jaune fin par un texte blanc plus épais avec contour ou fond sombre, et le placer
   au centre de l'écran, hors des zones recouvertes par l'interface.
3. Remplacer la chanson par une musique de la bibliothèque autorisée pour un usage commercial ou par une
   musique sous licence, avec un volume inférieur à celui de la voix.
```
"""

M4_L1 = r"""
## Publier sa vidéo

Une bonne vidéo mérite une publication soignée : texte d'accompagnement, couverture, réglages, moment de publication.

## L'export

Les réglages d'export courants pour une vidéo courte :

```text
Format : vertical 9:16, 1080 x 1920 pixels (ou 4K si l'application et la plateforme le permettent)
Fréquence d'images : identique à celle du tournage (25, 30 ou 60 i/s)
Format de fichier : MP4 (codec H.264 le plus souvent compatible)
Débit : élevé pour préserver la qualité (les plateformes recompressent la vidéo)
```

Yanis conserve une copie **sans filigrane** de chaque vidéo : certaines plateformes réduisent la visibilité des vidéos portant le logo d'une application concurrente.

## La légende

La légende accompagne la vidéo :

- une **première phrase** qui donne envie (souvent seule visible avant « plus ») ;
- le **contexte** ou une information utile (la recette, l'astuce, l'horaire) ;
- un **appel à l'action** (« Enregistrez la recette », « Réservez votre cours, lien dans la bio ») ;
- quelques **mots-clés** et hashtags pertinents (pâtisserie, Lille, recette).

```text
Vos choux ne gonflent jamais ? 😩
Voici les 3 erreurs les plus fréquentes (et comment les éviter) 👇
1. Une pâte trop liquide
2. Un four ouvert trop tôt
3. Une température trop basse
📌 Enregistrez pour votre prochaine fournée
Cours de pâtisserie spécial choux le 22 mars, places limitées → lien en bio
#patisserie #recettefacile #lille
```

## La couverture

La **couverture** est l'image affichée sur le profil (et parfois dans les recherches). Yanis choisit un **moment fort** de la vidéo ou une image dédiée, avec un **titre court** lisible, dans un style cohérent avec ses autres vidéos.

## Les réglages

- **Identifier** les personnes ou comptes concernés (avec leur accord).
- Ajouter le **lieu** (utile pour une boulangerie locale).
- Mentionner clairement les **partenariats commerciaux** (fonction « partenariat rémunéré » ou mention « collaboration commerciale »), conformément aux règles des plateformes et à la loi française sur l'influence commerciale.
- Indiquer les contenus **générés ou fortement modifiés par l'IA** quand la plateforme le demande pour les contenus réalistes.
- Vérifier les paramètres de **commentaires** et de partage.

## Le moment de publication

Il n'y a pas d'horaire magique universel. Yanis consulte les **statistiques** de son compte (moments où son audience est connectée), teste différents horaires et garde ceux qui fonctionnent. La **régularité** compte plus qu'un horaire parfait.

## Publier sur plusieurs plateformes

Une même vidéo peut être publiée sur TikTok, Instagram et YouTube Shorts, en **adaptant** : légende, hashtags, sons propres à chaque plateforme, texte à l'écran placé en tenant compte des interfaces différentes. Yanis publie à partir de son fichier original sans filigrane.

## Les premières heures

Après la publication, Yanis reste disponible pour **répondre aux commentaires** : les interactions des premières heures encouragent la diffusion et créent la relation avec la communauté.

## À retenir

- Export en 9:16, 1080 x 1920 ou plus, MP4, débit élevé, copie sans filigrane conservée.
- La légende associe une première phrase forte, une information utile, un appel à l'action et quelques mots-clés.
- Couverture attractive et cohérente ; réglages : identifications, lieu, mentions de partenariat et d'IA.
- On teste les horaires selon ses statistiques, on adapte la vidéo à chaque plateforme et on répond aux commentaires.

## Exercices

### Exercice 1 — Rédiger une légende

Rédigez la légende d'une vidéo montrant la préparation de la galette des rois, disponible en boutique jusqu'au 31 janvier.

```solution-text
« 48 heures de travail pour une seule galette 👑
Pâte feuilletée maison, 729 couches de beurre et une frangipane aux amandes de Provence.
La fève de cette année a été dessinée par notre apprentie Léa 🎨
📍 Disponible en boutique jusqu'au 31 janvier, à partir de 4 parts
Et vous, team frangipane ou team brioche ? Dites-le en commentaire 👇
#galettedesrois #patisserie #lille »
```
"""

M4_L2 = r"""
## Analyser les performances

Les **statistiques** des plateformes indiquent ce qui fonctionne. Les analyser permet de progresser vidéo après vidéo au lieu de publier au hasard.

## Les indicateurs clés

| Indicateur | Ce qu'il indique |
|---|---|
| **Vues** | Nombre de lectures (la définition d'une « vue » varie selon les plateformes) |
| **Comptes touchés / portée** | Nombre de personnes différentes ayant vu la vidéo |
| **Durée moyenne de visionnage** | Temps moyen passé sur la vidéo |
| **Taux de rétention** | Part de la vidéo regardée ; courbe qui montre où les spectateurs décrochent |
| **Vidéos regardées en entier / revues** | Capacité à captiver et à donner envie de revoir |
| **J'aime, commentaires, partages, enregistrements** | Engagement ; les partages et enregistrements signalent une forte valeur |
| **Abonnés gagnés** | Capacité à convertir les spectateurs en abonnés |
| **Clics sur le lien / visites du profil** | Intérêt pour l'offre |
| **Sources de trafic** | Recommandations, abonnés, recherche, profil |

## La courbe de rétention

La **courbe de rétention** est l'outil le plus précieux pour améliorer ses vidéos :

```text
Vidéo « Pourquoi vos choux ne gonflent pas »
0 s : 100 % des spectateurs
2 s : 62 % → 38 % sont partis dès l'accroche
10 s : 48 %
20 s : 41 %
28 s (fin) : 35 %
Remontée à la fin : certains revoient le moment des choux qui sortent du four
```

- Une **chute forte au début** signale une accroche à améliorer.
- Une **chute au milieu** révèle une longueur ou un passage confus.
- Une **remontée** montre un moment que les spectateurs revoient : un point fort à réutiliser.

## Comparer ses vidéos

Yanis compare ses vidéos **entre elles** (pas avec celles des grands créateurs) dans un tableau mensuel :

```text
Vidéo                         Vues    Rétention moy.  Partages  Enregistr.  Abonnés
Choux qui ne gonflent pas     12 400  58 %            210       890         +140
Galette en 30 s                8 100  64 %            95        120         +60
Annonce cours de pâtisserie    1 900  31 %            8         15          +5
Une nuit à la boulangerie     15 800  71 %            340       150         +220
```

Enseignements : les coulisses et les astuces fonctionnent très bien ; l'annonce purement promotionnelle beaucoup moins. Yanis intègre désormais l'annonce des cours à la fin de vidéos utiles.

## Relier aux objectifs

Les vues ne sont pas une fin en soi. Pour la boulangerie, les objectifs sont la **fréquentation** de la boutique et les **inscriptions** aux cours. Yanis suit les clics vers la page des cours, utilise un code promotionnel spécifique et demande en boutique « Comment nous avez-vous connus ? ».

## Expérimenter

Yanis teste **un élément à la fois** : deux accroches différentes pour un sujet proche, une durée plus courte, un horaire de publication, un format. Il note les résultats et garde ce qui fonctionne. Les résultats d'une seule vidéo peuvent être dus au hasard : il observe les **tendances** sur plusieurs vidéos.

## À retenir

- Vues, portée, durée de visionnage, rétention, interactions, abonnés et clics mesurent la performance.
- La courbe de rétention révèle les accroches faibles, les longueurs et les moments forts.
- On compare ses vidéos entre elles et on relie les statistiques aux objectifs réels.
- On expérimente en changeant un élément à la fois et on observe les tendances sur plusieurs vidéos.

## Exercices

### Exercice 1 — Interpréter une courbe

Une vidéo de 40 secondes garde 75 % des spectateurs à 3 secondes, mais chute à 30 % entre la 15e et la 20e seconde, où le pâtissier explique longuement la température du four. Que conclure et que faire ?

```solution-text
L'accroche fonctionne (75 % de rétention à 3 secondes), mais le passage explicatif sur la température
est trop long ou trop statique et fait décrocher les spectateurs. Yanis doit raccourcir cette explication
(une phrase et un texte à l'écran avec la température), l'illustrer avec des plans dynamiques (le
thermomètre, le four) et garder le rythme. Pour les prochaines vidéos, il limite les passages explicatifs
à quelques secondes ou les place dans la légende.
```
"""

M4_L3 = r"""
## Éthique, droits et sécurité

Créer des vidéos pour une entreprise implique des **responsabilités** : respecter les personnes, les droits des autres créateurs, la loi et sa communauté.

## Le droit à l'image

Toute personne a un droit sur son image. Pour filmer et diffuser :

- obtenir l'**accord écrit** des salariés, clients ou participants filmés de façon reconnaissable, en précisant l'usage (réseaux sociaux de l'entreprise, durée) ;
- pour les **mineurs**, l'autorisation des **parents** (ou représentants légaux) est nécessaire ; Yanis est particulièrement prudent avec les enfants des cours de pâtisserie (cadrages sur les mains, pas de prénom ni d'information permettant de les localiser) ;
- respecter le **refus** de quelqu'un d'apparaître, y compris en arrière-plan ;
- permettre à une personne de demander le **retrait** d'une vidéo.

## Le droit d'auteur

- Musiques : uniquement des musiques autorisées pour l'usage commercial.
- Vidéos et images d'autres créateurs : pas de reprise sans autorisation.
- Les fonctions de **duo** ou de **réponse vidéo** des plateformes permettent de réagir à une vidéo dans le cadre prévu par les règles de la plateforme.
- Les **recettes** : citer l'inspiration quand une recette est empruntée à un autre chef, et ne pas reprendre mot pour mot un livre de cuisine.

## Les règles des plateformes

Chaque plateforme publie des **règles communautaires** : contenus dangereux, trompeurs, haineux, nudité, droits d'auteur, contenus commerciaux. Les vidéos qui les enfreignent peuvent être supprimées ou moins diffusées, et le compte sanctionné. Yanis évite par exemple les défis dangereux et les allégations de santé non prouvées.

## La loyauté envers le public

- Ne pas tromper : un produit montré doit correspondre au produit vendu (pas de gâteau retouché à l'extrême pour un produit vendu en boutique).
- Signaler clairement les **partenariats** (loi française sur l'influence commerciale).
- Indiquer les contenus **générés ou modifiés par l'IA** de façon réaliste quand les règles l'exigent.
- Ne pas acheter de vues, d'abonnés ou de commentaires : c'est contraire aux règles et cela fausse les statistiques.

## La sécurité du compte

- Mot de passe **robuste** et unique, **double authentification** activée.
- Accès partagés via les **fonctions de gestion** des plateformes plutôt qu'en partageant le mot de passe.
- Méfiance face aux **messages frauduleux** (faux avertissements de violation de droits, fausses offres de partenariat) qui cherchent à voler les identifiants.

## Prendre soin de soi

Créer régulièrement du contenu peut devenir **épuisant** : pression des chiffres, commentaires négatifs, sollicitations permanentes. Yanis se fixe un **rythme tenable**, produit par lots, se déconnecte en dehors des heures prévues, et ne mesure pas sa valeur au nombre de vues d'une vidéo. Il modère les commentaires insultants et ne répond pas aux provocations.

## À retenir

- Le droit à l'image impose l'accord écrit des personnes filmées et celui des parents pour les mineurs.
- On respecte le droit d'auteur (musiques, vidéos, recettes) et les règles communautaires.
- On reste loyal envers le public : produits fidèles, partenariats signalés, contenus IA indiqués, pas de faux engagement.
- On sécurise son compte et on adopte un rythme de création tenable.

## Exercices

### Exercice 1 — Préparer un tournage avec du public

Yanis veut filmer le cours de pâtisserie pour enfants de mercredi. Quelles précautions prend-il ?

```solution-text
1. Prévenir les familles à l'avance et recueillir l'autorisation écrite des parents, en précisant
   l'usage (réseaux sociaux de la boulangerie) et la durée de diffusion.
2. Ne filmer de façon reconnaissable que les enfants dont les parents ont donné leur accord ; pour les
   autres, cadrer sur les mains et les réalisations.
3. Ne pas mentionner de prénoms, d'école ou d'informations permettant de localiser les enfants.
4. Montrer la vidéo aux parents qui le souhaitent avant publication et retirer une vidéo sur simple
   demande.
```
"""

M5_L1 = r"""
## Se filmer face caméra

Les vidéos où une personne **parle face caméra** créent un lien fort avec le public : on voit qui se cache derrière l'entreprise. Mais l'exercice intimide souvent. Quelques techniques aident à être naturel et convaincant.

## Préparer sa prise de parole

- Savoir **ce que l'on veut dire** : un message principal, deux ou trois points maximum.
- Préparer des **mots-clés** plutôt qu'un texte à réciter : le texte appris par cœur sonne faux.
- Commencer par l'**accroche**, sans introduction (« Bonjour à tous, aujourd'hui je vais vous parler de… » fait partir les spectateurs).
- Répéter **à voix haute** une ou deux fois.

## Le cadrage face caméra

- Téléphone sur **trépied**, objectif à **hauteur des yeux**.
- Regarder **l'objectif**, pas l'écran (c'est l'objectif qui crée le contact visuel avec le spectateur).
- Cadrage en **plan poitrine** (de la poitrine au-dessus de la tête), avec un peu d'espace au-dessus de la tête.
- **Lumière** face à soi (fenêtre ou panneau LED), arrière-plan rangé et cohérent (la boutique, l'atelier).
- **Micro-cravate** pour une voix claire.

## La posture et la voix

- Se tenir **droit**, épaules détendues.
- **Sourire** (cela s'entend dans la voix).
- Parler **plus lentement** et articuler davantage qu'au quotidien.
- Varier l'**intonation** pour éviter la monotonie.
- Utiliser des **gestes** naturels, dans le cadre.
- Montrer de l'**énergie** : à l'écran, l'énergie paraît atténuée ; il faut donc en mettre un peu plus que dans une conversation.

## Les techniques de tournage

- Tourner en **plusieurs prises courtes** : une phrase ou une idée par prise. On assemble au montage (les coupes rapides sont acceptées dans les vidéos courtes).
- Recommencer sans stress : personne ne réussit du premier coup.
- Filmer des **plans de coupe** (gestes de pâtisserie, produits) pour illustrer les propos et dynamiser.
- Utiliser éventuellement un **téléprompteur** (applications qui font défiler le texte près de l'objectif), en gardant un ton naturel.

## Dépasser le trac

- Commencer par des vidéos **courtes** et des sujets que l'on maîtrise parfaitement (son métier).
- S'imaginer parler à **un client précis** plutôt qu'à une foule.
- Accepter l'**imperfection** : l'authenticité compte plus que la perfection.
- Regarder ses vidéos pour progresser, sans se juger trop sévèrement.

## Faire parler d'autres personnes

Le chef pâtissier, l'apprentie, une cliente fidèle (avec son accord) : varier les visages enrichit la chaîne. Yanis les prépare en leur posant des **questions** simples plutôt qu'en leur demandant de réciter un texte (« Quel est ton geste préféré dans la journée ? »).

## À retenir

- On prépare un message principal et des mots-clés, et on commence directement par l'accroche.
- Trépied à hauteur des yeux, regard vers l'objectif, plan poitrine, lumière de face, micro-cravate.
- Posture droite, sourire, débit lent, intonation variée et un peu plus d'énergie qu'au quotidien.
- Prises courtes, plans de coupe, acceptation de l'imperfection ; on peut faire parler d'autres personnes en les interrogeant.

## Exercices

### Exercice 1 — Préparer une prise de parole

Préparez les mots-clés d'une vidéo face caméra de 30 secondes dans laquelle le chef présente le cours de pâtisserie « spécial choux ».

```solution-text
Accroche : « Les choux, c'est la pâtisserie qui fait peur à tout le monde. »
Point 1 : « En 2 heures, vous apprenez la pâte à choux, la cuisson et le garnissage. »
Point 2 : « Petits groupes de 8, tout le matériel est fourni. »
Point 3 : « Vous repartez avec votre boîte de choux. »
Appel à l'action : « Samedi 22 mars, il reste 4 places, le lien est dans la bio. »
Plans de coupe : pâte à choux pochée, choux qui gonflent, participants souriants (avec accord).
```
"""

M5_L2 = r"""
## Une stratégie vidéo durable

Publier une vidéo de temps en temps ne suffit pas : pour obtenir des résultats, il faut une **stratégie** et une **organisation** durables.

## Les objectifs

Yanis relie ses vidéos aux objectifs de la boulangerie :

- **notoriété** locale : être connu des Lillois amateurs de pâtisserie ;
- **fréquentation** de la boutique ;
- **remplissage** des cours de pâtisserie ;
- **image employeur** : attirer des apprentis.

Chaque vidéo sert au moins un objectif, et les indicateurs suivis correspondent à ces objectifs.

## Le rythme de publication

Yanis choisit un rythme **tenable** sur la durée : trois vidéos par semaine plutôt qu'une par jour pendant un mois puis plus rien. La **régularité** aide l'audience à prendre l'habitude de ses contenus.

## L'organisation hebdomadaire

```text
Lundi : planification (idées, scénarios, listes de plans) – 1 h
Mardi matin : tournage par lots (3 à 4 vidéos) pendant la production – 2 h
Mercredi : montage – 2 h
Publication : mardi, jeudi, samedi
Chaque jour : réponses aux commentaires – 15 min
Fin de mois : analyse des statistiques et ajustements – 1 h
```

## Réutiliser les contenus

Un même tournage peut nourrir plusieurs contenus :

- une **vidéo courte** principale ;
- une **version** différente pour une autre plateforme ;
- des **extraits** pour les stories ;
- des **photos** tirées des plans pour les publications ;
- une **compilation** mensuelle ;
- une **vidéo plus longue** pour YouTube (le tutoriel complet).

## Travailler en équipe

Yanis implique l'équipe : le chef propose des idées de gestes à montrer, l'apprentie participe aux tournages, les vendeuses notent les questions des clients. Il prévoit un **groupe** pour partager les idées et une **charte** simple (style, musique autorisée, règles de droit à l'image).

## Les vidéos et l'IA

Les outils d'IA peuvent aider à trouver des idées, rédiger des scripts, générer des sous-titres, traduire ou proposer des montages automatiques. Yanis les utilise comme **assistants**, en vérifiant le résultat, en gardant sa voix et l'authenticité de la boulangerie, et en respectant les règles d'indication des contenus générés par IA.

## La collaboration avec des créateurs

Collaborer avec des **créateurs de contenu** locaux (gastronomie, bonnes adresses lilloises) peut faire découvrir la boulangerie à de nouvelles personnes. Yanis respecte les règles de la loi sur l'influence commerciale : mention claire de la collaboration, contrat écrit au-delà des seuils prévus, liberté créative du créateur.

## Évaluer et ajuster

Chaque trimestre, Yanis fait le point : quels piliers et formats fonctionnent ? Les objectifs progressent-ils ? Le rythme est-il tenable ? Il ajuste sa stratégie en conséquence.

## À retenir

- Chaque vidéo sert un objectif (notoriété, fréquentation, inscriptions, image employeur).
- Un rythme régulier et tenable, une organisation hebdomadaire et la production par lots rendent la démarche durable.
- Un tournage nourrit plusieurs contenus ; l'équipe participe avec une charte simple.
- L'IA assiste sans remplacer l'authenticité ; les collaborations respectent la loi ; on évalue et on ajuste chaque trimestre.

## Exercices

### Exercice 1 — Réutiliser un tournage

Yanis a filmé une matinée de préparation de la bûche de Noël. Proposez cinq contenus différents à partir de ce tournage.

```solution-text
1. Une vidéo courte « La bûche de Noël en 30 secondes » pour Instagram et TikTok.
2. Un Short YouTube centré sur le geste le plus spectaculaire (le glaçage ou la décoration).
3. Des stories avec un sondage « Bûche chocolat ou bûche fruits rouges ? » et le lien de précommande.
4. Une publication photo avec la bûche terminée et les informations de précommande.
5. Un tutoriel plus long pour YouTube expliquant la recette simplifiée pour la faire à la maison, ou une
   vidéo face caméra du chef racontant l'histoire de cette bûche.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez concevoir, tourner, monter et publier (ou préparer à la publication) **une vidéo courte complète** pour Atelier Pâte & Four ou pour votre propre activité, puis planifier un mois de vidéos. Comptez deux à trois heures.

## Étape 1 : l'idée et l'objectif

- Choisissez un sujet et un **pilier** de contenu.
- Précisez l'**objectif** de la vidéo et l'indicateur qui permettra de mesurer son succès.

## Étape 2 : l'accroche et le scénario

- Écrivez **trois accroches** et choisissez la meilleure.
- Rédigez le **scénario** en trois colonnes (temps, image, son et texte) pour 20 à 40 secondes.
- Dressez la **liste des plans**.

## Étape 3 : le tournage

- Préparez le lieu : **lumière**, arrière-plan, son.
- Filmez en **vertical**, avec des plans variés, de la marge avant et après chaque action et des plans de coupe.
- Recueillez les **autorisations** de droit à l'image si des personnes apparaissent.

## Étape 4 : le montage

- Montez la vidéo : accroche forte, coupes dans le mouvement, rythme, sons naturels.
- Ajoutez et **relisez** les sous-titres et textes (lisibilité, zones de sécurité).
- Ajoutez une **musique autorisée** pour un usage commercial, à un volume inférieur à la voix.
- Revoyez sur téléphone avec et sans son.

## Étape 5 : la publication

- Rédigez la **légende** et choisissez la **couverture**.
- Indiquez les réglages (lieu, identifications, mentions éventuelles).

## Étape 6 : l'analyse et le plan

- Après publication, relevez les statistiques à 48 heures et analysez la **courbe de rétention**.
- Planifiez **un mois de vidéos** (12 idées réparties sur vos piliers, avec le rythme et l'organisation de production).

## À retenir

- Une vidéo réussie part d'une idée, d'un objectif et d'une accroche forte.
- Scénario, liste de plans, lumière, son, montage rythmé et sous-titres relus font la qualité.
- L'analyse des statistiques guide les vidéos suivantes.

## Corrigé indicatif

```solution-text
Un projet réussi présente : un objectif clair et mesurable ; une accroche visible dès la première seconde
(résultat, question ou erreur) ; un scénario structuré (accroche, contexte, développement, résultat, fin) ;
des plans variés filmés en vertical avec une bonne lumière et un son clair ; un montage sans temps mort,
avec des coupes dans le mouvement ; des sous-titres relus, lisibles et placés au centre ; une musique
autorisée à faible volume ; une légende avec appel à l'action ; une analyse de la rétention qui identifie
au moins une amélioration ; un plan mensuel réaliste réparti sur les piliers et organisé en tournage par
lots. Erreurs fréquentes : introduction trop longue, son inaudible, sous-titres automatiques non relus,
musique non autorisée, rythme intenable.
```

Bravo : vous savez créer, monter et publier des vidéos courtes efficaces avec votre smartphone.
"""

QUIZ_M1 = [
    ("single", "Quel format utiliser pour les vidéos courtes ?", None,
     ["Horizontal 16:9", "Vertical 9:16", "Carré obligatoire", "4:3"], [1],
     "Reels, TikTok et Shorts se regardent en plein écran vertical sur téléphone."),
    ("single", "Pourquoi les vidéos courtes sont-elles intéressantes pour une petite entreprise ?", None,
     ["Elles sont réservées aux grandes marques", "Elles peuvent être montrées à des personnes qui ne suivent pas encore le compte", "Elles ne demandent aucune idée", "Elles sont toujours payantes"], [1],
     "Les plateformes mettent en avant ce format de découverte."),
    ("multiple", "Quel matériel minimum suffit pour démarrer ?", None,
     ["Un smartphone récent", "De la lumière", "Un trépied", "Une caméra de cinéma"], [0, 1, 2],
     "Un micro simple et une application de montage complètent l'équipement."),
    ("single", "Quelle part des vidéos devrait être directement promotionnelle ?", None,
     ["La totalité", "Une minorité", "Aucune", "La moitié exactement"], [1],
     "Les vidéos qui apportent de la valeur font revenir le public."),
    ("single", "Quelle est une excellente source d'idées ?", None,
     ["Les questions des clients", "Copier un autre créateur", "Le hasard", "Les publicités télévisées"], [0],
     "Les questions récurrentes correspondent à de vrais besoins."),
    ("single", "À quoi servent les séries récurrentes ?", None,
     ["À lasser l'audience", "À fidéliser et faciliter la production", "À tromper l'algorithme", "À rien"], [1],
     "Elles créent un rendez-vous et une structure réutilisable."),
    ("single", "Comment utiliser une tendance ?", None,
     ["La copier telle quelle", "L'adapter à sa marque avec son propre angle, vite et avec un son autorisé", "L'ignorer toujours", "Attendre un an"], [1],
     "Une tendance sans rapport avec l'activité attire des vues mais pas des clients."),
    ("single", "En combien de temps le spectateur décide-t-il de continuer à regarder ?", None,
     ["Une minute", "Une ou deux secondes", "Dix secondes", "À la fin de la vidéo"], [1],
     "L'accroche des premières secondes est donc décisive."),
    ("single", "Qu'est-ce qu'une fin en boucle ?", None,
     ["Une fin très longue", "Une fin qui s'enchaîne avec le début et incite à revoir", "Un logo de cinq secondes", "Une fin sans son"], [1],
     "Elle augmente le temps de visionnage."),
    ("true_false", "La durée idéale d'une vidéo courte est le temps nécessaire pour transmettre son idée, sans longueur.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : ce qui compte est que le spectateur regarde jusqu'au bout."),
]

QUIZ_M2 = [
    ("single", "Quel format de scénario convient aux vidéos courtes ?", None,
     ["Un roman", "Trois colonnes : temps, image, son et texte", "Aucun scénario", "Un tableur financier"], [1],
     "Il évite d'oublier des plans et structure la vidéo."),
    ("single", "À quoi sert la liste des plans ?", None,
     ["À facturer le client", "À organiser le tournage en regroupant les plans par lieu et moment", "À écrire la légende", "À choisir la musique"], [1],
     "Elle fait gagner beaucoup de temps le jour du tournage."),
    ("single", "Combien de mots prononce-t-on en moyenne par seconde ?", None,
     ["Environ deux à trois", "Environ dix", "Un mot toutes les cinq secondes", "Cinquante"], [0],
     "Lire le texte à voix haute permet de vérifier la durée."),
    ("single", "Quel plan convient le mieux pour montrer les mains qui travaillent une recette ?", None,
     ["Plan très large", "Vue de dessus", "Contre-plongée lointaine", "Plan de la rue"], [1],
     "La vue de dessus est idéale pour les recettes."),
    ("single", "Pourquoi garder le sujet au centre de l'écran en vertical ?", None,
     ["Par habitude", "Le haut et le bas sont recouverts par l'interface de l'application", "Pour économiser de la batterie", "Par obligation légale"], [1],
     "Noms, légendes et boutons masquent une partie de l'image."),
    ("single", "Comment doivent être les mouvements de caméra ?", None,
     ["Rapides et saccadés", "Lents et fluides", "Inexistants", "Toujours circulaires"], [1],
     "La stabilisation ou un stabilisateur améliorent le rendu."),
    ("multiple", "Comment filmer pour faciliter le montage ?", None,
     ["Filmer quelques secondes avant et après l'action", "Filmer des plans de coupe", "Garder une cohérence de lumière", "Filmer uniquement en horizontal"], [0, 1, 2],
     "On filme en vertical pour les vidéos courtes."),
    ("single", "Où placer le sujet par rapport à une fenêtre ?", None,
     ["Dos à la fenêtre", "Face à la fenêtre", "Dans le noir", "Sous le soleil direct"], [1],
     "Le contre-jour rend le sujet sombre."),
    ("single", "Pourquoi éviter le zoom numérique ?", None,
     ["Il est interdit", "Il dégrade l'image ; mieux vaut se rapprocher", "Il consomme du son", "Il change les couleurs"], [1],
     "On utilise de préférence l'objectif principal du téléphone."),
    ("true_false", "Un objectif de téléphone sale peut rendre l'image floue et laiteuse.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : on le nettoie avant chaque tournage, surtout en cuisine."),
]

QUIZ_M3 = [
    ("single", "Quel est le meilleur moyen d'obtenir une voix claire ?", None,
     ["Le micro du téléphone à deux mètres", "Un micro-cravate proche de la bouche", "Crier", "Filmer à côté de la hotte"], [1],
     "Un micro proche capte la voix plutôt que la pièce."),
    ("single", "Qu'est-ce qui provoque de l'écho ?", None,
     ["Une pièce remplie de tissus", "Une pièce vide et carrelée", "Un micro-cravate", "Une voiture à l'arrêt"], [1],
     "Les tissus et les meubles absorbent le son."),
    ("single", "Pourquoi enregistrer des sons naturels ?", None,
     ["Ils sont obligatoires", "Ils rendent les vidéos immersives, en particulier en cuisine", "Ils remplacent les sous-titres", "Ils accélèrent le montage"], [1],
     "Le croustillant du pain est souvent plus percutant que la musique."),
    ("single", "Quelle est la transition la plus utilisée ?", None,
     ["Le tourbillon", "La coupe franche", "Le fondu de 5 secondes", "L'explosion"], [1],
     "Les transitions spectaculaires s'utilisent avec parcimonie."),
    ("single", "Que signifie « couper dans le mouvement » ?", None,
     ["Couper la vidéo en deux", "Passer d'un plan à l'autre pendant un geste pour donner une impression de continuité", "Supprimer le mouvement", "Accélérer la vidéo"], [1],
     "C'est une technique de montage fluide et dynamique."),
    ("single", "Que faire des étapes longues comme le pétrissage ?", None,
     ["Les montrer en entier", "Les accélérer ou n'en garder que des extraits", "Les supprimer toujours", "Les ralentir"], [1],
     "Le rythme doit rester soutenu."),
    ("single", "Que faire des sous-titres automatiques ?", None,
     ["Les publier sans relire", "Les relire et corriger systématiquement", "Les supprimer", "Les traduire en anglais"], [1],
     "Les noms propres et termes techniques sont souvent mal transcrits."),
    ("multiple", "Quelles règles pour des sous-titres lisibles ?", None,
     ["Contraste fort", "Une ou deux lignes à la fois", "Placement au centre de l'écran", "Texte jaune fin sur fond clair"], [0, 1, 2],
     "La synchronisation avec la voix doit aussi être précise."),
    ("single", "Quelle musique utiliser sur un compte professionnel ?", None,
     ["N'importe quel morceau populaire", "Une musique autorisée pour un usage commercial ou sous licence", "La radio enregistrée", "Aucune règle"], [1],
     "Une musique non autorisée peut entraîner la suppression de la vidéo."),
    ("true_false", "La musique doit être plus forte que la voix pour captiver le spectateur.", None,
     ["Vrai", "Faux"], [1],
     "Faux : la musique accompagne et reste à un volume inférieur à celui de la voix."),
]

QUIZ_M4 = [
    ("single", "Quel format de fichier exporter le plus souvent ?", None,
     ["MP4", "DOCX", "PNG", "TXT"], [0],
     "Le MP4 avec le codec H.264 est largement compatible."),
    ("single", "Pourquoi conserver une version sans filigrane ?", None,
     ["Par esthétique uniquement", "Certaines plateformes réduisent la visibilité des vidéos portant le logo d'une application concurrente", "Par obligation légale", "Pour réduire la taille"], [1],
     "On publie ainsi sur chaque plateforme à partir du fichier original."),
    ("multiple", "Que contient une bonne légende ?", None,
     ["Une première phrase qui donne envie", "Une information utile", "Un appel à l'action", "Trente hashtags génériques"], [0, 1, 2],
     "Quelques mots-clés pertinents suffisent."),
    ("single", "Comment signaler un partenariat rémunéré ?", None,
     ["Ne rien dire", "Avec la fonction dédiée ou la mention claire « collaboration commerciale »", "En petits caractères à la fin", "Dans un commentaire"], [1],
     "La loi française sur l'influence commerciale l'impose."),
    ("single", "Quel horaire de publication choisir ?", None,
     ["Toujours 12 h", "Celui que révèlent ses statistiques et ses tests", "Minuit obligatoire", "Peu importe la régularité"], [1],
     "La régularité compte plus qu'un horaire parfait."),
    ("single", "Que révèle une forte chute de rétention dans les deux premières secondes ?", None,
     ["Une fin trop longue", "Une accroche à améliorer", "Une musique trop forte", "Une bonne vidéo"], [1],
     "Une chute au milieu révèlerait plutôt une longueur."),
    ("single", "À qui comparer ses vidéos ?", None,
     ["Aux plus grands créateurs mondiaux", "À ses propres vidéos précédentes", "À la télévision", "À personne"], [1],
     "La comparaison avec ses propres résultats révèle les progrès et les formats efficaces."),
    ("single", "Comment expérimenter efficacement ?", None,
     ["Changer tout à la fois", "Changer un élément à la fois et observer sur plusieurs vidéos", "Ne jamais rien changer", "Supprimer les vidéos qui marchent"], [1],
     "Le résultat d'une seule vidéo peut être dû au hasard."),
    ("single", "Que faut-il pour filmer des enfants lors d'un cours ?", None,
     ["Rien", "L'autorisation écrite de leurs parents", "L'accord oral des enfants seulement", "Un abonnement payant"], [1],
     "On évite aussi toute information permettant de les localiser."),
    ("true_false", "Acheter des vues et des abonnés est une bonne façon de lancer un compte professionnel.", None,
     ["Vrai", "Faux"], [1],
     "Faux : c'est contraire aux règles des plateformes et cela fausse les statistiques."),
]

QUIZ_M5 = [
    ("single", "Où regarder quand on parle face caméra ?", None,
     ["L'écran", "L'objectif", "Le sol", "La personne qui filme"], [1],
     "C'est l'objectif qui crée le contact visuel avec le spectateur."),
    ("single", "Comment préparer sa prise de parole ?", None,
     ["Apprendre un long texte par cœur", "Préparer un message principal et des mots-clés", "Improviser sans aucune idée", "Lire un document à l'écran"], [1],
     "Un texte récité sonne souvent faux."),
    ("single", "Comment commencer une vidéo face caméra ?", None,
     ["« Bonjour à tous, aujourd'hui je vais vous parler de… »", "Directement par l'accroche", "Par le logo pendant cinq secondes", "Par un silence"], [1],
     "Les introductions longues font partir les spectateurs."),
    ("multiple", "Qu'est-ce qui améliore une prise de parole à l'écran ?", None,
     ["Un débit plus lent", "Une intonation variée", "Un peu plus d'énergie qu'au quotidien", "Une voix monotone"], [0, 1, 2],
     "Le sourire s'entend aussi dans la voix."),
    ("single", "Comment tourner une prise de parole sans stress ?", None,
     ["En une seule prise parfaite", "En plusieurs prises courtes assemblées au montage", "Sans répéter", "En direct uniquement"], [1],
     "Les coupes rapides sont acceptées dans les vidéos courtes."),
    ("single", "Quel rythme de publication choisir ?", None,
     ["Une vidéo par heure", "Un rythme régulier et tenable sur la durée", "Au hasard", "Une fois par an"], [1],
     "La régularité aide l'audience à prendre l'habitude des contenus."),
    ("single", "Comment tirer le meilleur parti d'un tournage ?", None,
     ["Ne publier qu'une seule vidéo", "Décliner plusieurs contenus : vidéo courte, stories, photos, version longue", "Supprimer les rushes", "Le garder secret"], [1],
     "Un tournage peut nourrir plusieurs plateformes et formats."),
    ("single", "Comment utiliser l'IA dans la création vidéo ?", None,
     ["Pour tout produire sans vérifier", "Comme assistant, en vérifiant et en gardant l'authenticité", "Jamais", "Pour copier d'autres créateurs"], [1],
     "Les règles d'indication des contenus générés par IA s'appliquent."),
    ("single", "Pourquoi relier les vidéos à des objectifs ?", None,
     ["Pour rien", "Pour mesurer leur utilité réelle pour l'entreprise", "Par obligation légale", "Pour avoir plus de hashtags"], [1],
     "Notoriété, fréquentation et inscriptions guident le choix des indicateurs."),
    ("true_false", "Se fixer un rythme tenable et se déconnecter aide à éviter l'épuisement lié à la création de contenu.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : la création régulière peut devenir épuisante sans organisation."),
]

MODULES = [
    {"position": 1, "title": "Comprendre la vidéo courte", "status": "published",
     "description": "Codes du format, idées et accroches.",
     "lessons": [
         ("format", "Le format vidéo court", "Plateformes, familles, matériel.", M1_L1, 20),
         ("idees", "Trouver des idées", "Piliers, séries, tendances, calendrier.", M1_L2, 20),
         ("accroche", "L'accroche et la structure", "Accroches, rythme, fin, durée.", M1_L3, 20),
     ], "quiz": ("Quiz — Comprendre la vidéo courte", QUIZ_M1)},
    {"position": 2, "title": "Préparer et filmer", "status": "published",
     "description": "Scénario, cadrage et lumière.",
     "lessons": [
         ("scenario", "Écrire le scénario", "Trois colonnes, liste des plans, voix off.", M2_L1, 20),
         ("cadrage", "Le cadrage et les plans", "Valeurs de plan, angles, mouvements.", M2_L2, 20),
         ("lumiere", "La lumière", "Naturelle, artificielle, réglages.", M2_L3, 20),
     ], "quiz": ("Quiz — Préparer et filmer", QUIZ_M2)},
    {"position": 3, "title": "Son et montage", "status": "published",
     "description": "Prise de son, montage et habillage.",
     "lessons": [
         ("son", "Le son", "Voix, voix off, sons naturels.", M3_L1, 20),
         ("montage", "Le montage", "Outils, étapes, coupes, rythme.", M3_L2, 25),
         ("habillage", "Sous-titres, textes et musique", "Lisibilité, droits, cohérence.", M3_L3, 20),
     ], "quiz": ("Quiz — Son et montage", QUIZ_M3)},
    {"position": 4, "title": "Publier et analyser", "status": "published",
     "description": "Publication, statistiques, éthique et droits.",
     "lessons": [
         ("publier", "Publier sa vidéo", "Export, légende, couverture, réglages.", M4_L1, 20),
         ("analyser", "Analyser les performances", "Indicateurs, rétention, tests.", M4_L2, 20),
         ("ethique", "Éthique, droits et sécurité", "Droit à l'image, droits d'auteur, loyauté.", M4_L3, 20),
     ], "quiz": ("Quiz — Publier et analyser", QUIZ_M4)},
    {"position": 5, "title": "Aller plus loin", "status": "published",
     "description": "Face caméra, stratégie et mini-projet.",
     "lessons": [
         ("face-camera", "Se filmer face caméra", "Préparation, cadrage, posture, trac.", M5_L1, 20),
         ("strategie", "Une stratégie vidéo durable", "Objectifs, rythme, réutilisation.", M5_L2, 20),
         ("mini-projet", "Mini-projet : votre vidéo courte", "De l'idée à l'analyse.", M5_L3, 35),
     ], "quiz": ("Quiz — Aller plus loin", QUIZ_M5)},
]
