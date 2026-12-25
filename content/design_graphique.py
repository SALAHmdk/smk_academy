"""Contenu de la formation « Design graphique avec Canva et Figma » (SMK Academy).

Fil rouge : Malik, chargé de communication de « Les Jardins de Loire », association de jardins partagés
à Tours. Il réalise affiches, visuels pour les réseaux sociaux, flyers, présentations, et la maquette
d'une petite application d'inscription. Les interfaces de Canva et Figma évoluent : la formation enseigne
des principes de design durables et des démarches valables quelle que soit la version des outils.
`scripts/build_seed.py --content design_graphique --json` produit content/build/design-graphique.json.
"""

COURSE = {
    "slug": "design-graphique",
    "title": "Design graphique avec Canva et Figma",
    "subtitle": "Créer des visuels professionnels.",
    "description": (
        "Apprenez les règles du design graphique et créez des visuels professionnels : composition, "
        "hiérarchie, couleurs, typographie et images, puis réalisation de supports avec Canva (affiches, "
        "réseaux sociaux, présentations) et maquettes d'interface avec Figma. Vous suivez Malik, chargé de "
        "communication d'une association. Chaque leçon propose des exercices corrigés et chaque module se "
        "termine par un quiz noté sur 20."
    ),
    "category": "Design et création",
    "category_slug": "design-creation",
    "topic": "Design",
    "cover_label": "Design",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Appliquer les règles de composition et de hiérarchie visuelle",
        "Choisir des couleurs, des typographies et des images adaptées",
        "Créer des visuels avec Canva dans le respect d'une charte",
        "Maquetter une interface avec Figma",
        "Préparer et exporter ses fichiers selon les usages",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 88,
}

M1_L1 = r"""
## Qu'est-ce que le design graphique ?

Le **design graphique** consiste à organiser des éléments visuels (textes, images, formes, couleurs) pour **communiquer un message** de façon claire, efficace et esthétique. Ce n'est pas seulement « faire joli » : un bon visuel est d'abord un visuel qui **fonctionne**.

Malik doit réaliser l'affiche de la fête annuelle des Jardins de Loire. Son objectif : que les passants comprennent en trois secondes **quoi**, **quand**, **où**, et aient envie de venir.

## Les questions à se poser avant de commencer

| Question | Pour l'affiche de la fête |
|---|---|
| **Objectif** | Faire venir les habitants à la fête |
| **Public** | Familles du quartier, curieux, adhérents |
| **Message principal** | Fête des jardins, samedi 14 juin, entrée libre |
| **Support** | Affiche A3 imprimée, version pour les réseaux sociaux |
| **Contexte de lecture** | Vue de loin, en passant, sur un panneau chargé |
| **Contraintes** | Logo de la ville (partenaire), budget d'impression, délai |
| **Ton** | Chaleureux, familial, nature |

Ces réponses constituent le **brief**. Sans brief, on risque de produire un visuel joli mais inefficace.

## Les principes fondamentaux

Le design graphique repose sur quelques principes que l'on retrouve dans tous les supports :

- **la hiérarchie** : guider l'œil du plus important au moins important ;
- **l'alignement** : organiser les éléments selon des lignes invisibles ;
- **la proximité** : regrouper ce qui va ensemble ;
- **le contraste** : différencier pour attirer l'attention et assurer la lisibilité ;
- **la répétition** : créer une cohérence (mêmes couleurs, mêmes polices) ;
- **l'espace** : laisser respirer les éléments.

Ces principes sont détaillés dans les leçons suivantes.

## Les outils

| Outil | Usage principal | Points forts |
|---|---|---|
| **Canva** | Affiches, réseaux sociaux, présentations, documents | Très accessible, nombreux modèles, travail en équipe, kit de marque |
| **Figma** | Interfaces (applications, sites), prototypes, design systems | Collaboration en temps réel, composants, prototypage |
| **Adobe Illustrator / InDesign / Photoshop** | Création professionnelle (logos, mise en page, retouche) | Très complets, standards de l'industrie |
| Alternatives libres (Inkscape, GIMP, Penpot…) | Vectoriel, retouche, interfaces | Gratuits, open source |

Malik utilise **Canva** pour la communication de l'association et **Figma** pour maquetter la future application d'inscription aux parcelles.

## Le droit d'auteur

Les images, polices, icônes et illustrations sont protégées par le **droit d'auteur**. On utilise uniquement des éléments dont on a le droit de se servir : ses propres créations, des ressources sous licence adaptée (en vérifiant les conditions d'usage commercial), les bibliothèques incluses dans les outils selon leurs conditions. On ne reproduit pas le logo, les personnages ou la charte d'une autre marque.

## À retenir

- Le design graphique organise des éléments visuels pour communiquer un message efficacement.
- Le brief (objectif, public, message, support, contexte, contraintes, ton) précède toute création.
- Hiérarchie, alignement, proximité, contraste, répétition et espace sont les principes fondamentaux.
- Canva pour les supports de communication, Figma pour les interfaces ; on respecte le droit d'auteur.

## Exercices

### Exercice 1 — Rédiger un brief

Rédigez le brief d'un visuel Instagram annonçant un atelier de compostage gratuit organisé par l'association.

```solution-text
Objectif : obtenir des inscriptions à l'atelier de compostage.
Public : habitants du quartier intéressés par l'écologie, débutants.
Message principal : atelier gratuit « Bien composter chez soi », samedi 5 avril, 10 h, Jardin des Tilleuls,
inscription via le lien en bio.
Support : publication carrée 1080 x 1080 px et story verticale.
Contexte : vu rapidement sur un téléphone, dans un fil chargé.
Contraintes : charte de l'association (couleurs, logo), photo réelle d'un composteur du jardin.
Ton : accessible, positif, concret.
```
"""

M1_L2 = r"""
## La composition et la hiérarchie

La **composition** est l'organisation des éléments dans l'espace. Une bonne composition guide le regard et rend le message **compréhensible immédiatement**.

## La hiérarchie visuelle

Tous les éléments n'ont pas la même importance. On crée une **hiérarchie** pour que l'œil lise d'abord l'essentiel :

```text
Niveau 1 : « Fête des Jardins » – très grand, contrasté
Niveau 2 : « Samedi 14 juin – 14 h à 19 h » – grand
Niveau 3 : « Jardin des Tilleuls, Tours – entrée libre » – moyen
Niveau 4 : programme (ateliers, musique, goûter) – plus petit
Niveau 5 : logos des partenaires, mentions – petit, en bas
```

Les leviers de la hiérarchie : **taille**, **graisse** (gras, normal), **couleur**, **contraste**, **position** (le haut et le centre attirent l'œil), **espace** autour d'un élément.

Une erreur fréquente : vouloir tout mettre en valeur. Si tout est grand et en couleur, plus rien ne ressort.

## Le sens de lecture

En Occident, l'œil parcourt souvent une page en **Z** (de gauche à droite, puis en diagonale) pour les visuels simples, ou en **F** pour les pages chargées de texte. On place l'information principale là où le regard arrive en premier.

## La règle des tiers

Diviser le visuel en trois parties égales horizontalement et verticalement crée une grille de neuf cases. Placer les éléments importants sur les **lignes** ou à leurs **intersections** donne une composition plus dynamique qu'un centrage systématique.

## L'alignement et la grille

Aligner les éléments sur des **lignes communes** donne une impression d'ordre et de professionnalisme. Une **grille** (colonnes et marges) structure la mise en page :

- des **marges** régulières autour du visuel (aucun élément important collé au bord) ;
- des éléments alignés à gauche, au centre ou à droite, mais pas un mélange aléatoire ;
- des espacements **constants** entre les blocs.

Canva et Figma affichent des **repères** d'alignement et permettent de créer des grilles.

## La proximité

Les éléments qui vont ensemble sont **rapprochés**, ceux qui sont différents sont **séparés**. La date, l'heure et le lieu forment un bloc d'informations pratiques ; le programme forme un autre bloc. Le lecteur comprend ainsi l'organisation de l'information sans effort.

## L'espace blanc

L'**espace blanc** (ou espace négatif) est l'espace vide autour et entre les éléments. Il n'est pas perdu : il **met en valeur**, aère et facilite la lecture. Un visuel surchargé fatigue et se lit mal, surtout de loin ou sur un téléphone.

## À retenir

- La hiérarchie guide l'œil de l'essentiel au détail, grâce à la taille, la graisse, la couleur, le contraste et la position.
- Si tout est mis en valeur, plus rien ne ressort.
- Règle des tiers, alignement sur une grille et marges régulières structurent la composition.
- La proximité regroupe ce qui va ensemble ; l'espace blanc aère et met en valeur.

## Exercices

### Exercice 1 — Hiérarchiser une information

Classez par niveau d'importance les éléments d'un flyer pour une bourse aux plants : titre « Bourse aux plants », date et heure, lieu, « gratuit et ouvert à tous », liste des variétés échangées, logo de l'association, logo de la mairie, site web.

```solution-text
Niveau 1 : « Bourse aux plants ».
Niveau 2 : date et heure.
Niveau 3 : lieu et « gratuit et ouvert à tous ».
Niveau 4 : liste des variétés échangées.
Niveau 5 : site web, logos de l'association et de la mairie (en bas, plus petits).
La hiérarchie se traduit par des tailles et des graisses décroissantes et des blocs bien séparés.
```
"""

M1_L3 = r"""
## Contraste, équilibre et cohérence

Au-delà de la hiérarchie et de l'alignement, trois notions rendent un visuel efficace et agréable : le **contraste**, l'**équilibre** et la **cohérence**.

## Le contraste

Le **contraste** crée une différence visible entre les éléments. Il attire l'attention et garantit la **lisibilité**.

| Type de contraste | Exemple |
|---|---|
| **Taille** | Un grand titre et un petit texte |
| **Couleur / luminosité** | Texte foncé sur fond clair |
| **Graisse** | Gras pour le titre, normal pour le texte |
| **Forme** | Un cercle parmi des rectangles |
| **Style** | Une police manuscrite pour un mot, une police simple pour le reste |

Un contraste **faible** (texte gris clair sur fond blanc, texte jaune sur fond blanc) rend la lecture difficile, en particulier pour les personnes malvoyantes et sur les écrans en plein soleil.

## L'accessibilité des contrastes

Les recommandations d'accessibilité du web (WCAG) préconisent un **rapport de contraste** d'au moins **4,5:1** entre le texte et le fond pour un texte de taille normale, et **3:1** pour les grands textes. Des outils gratuits de vérification de contraste (et des extensions intégrées à Figma ou Canva selon les versions) permettent de le mesurer. Malik vérifie systématiquement les couleurs de ses textes.

## L'équilibre

L'**équilibre** est la répartition du « poids visuel » dans la composition. Les éléments grands, foncés ou colorés pèsent plus lourd.

- **Équilibre symétrique** : les éléments se répartissent de façon identique de part et d'autre d'un axe ; il donne une impression de stabilité, de formalité.
- **Équilibre asymétrique** : des éléments différents s'équilibrent (une grande photo à gauche, un bloc de texte et un petit élément coloré à droite) ; il est plus dynamique.

Un visuel déséquilibré (tout concentré dans un coin) semble maladroit, sauf si c'est un choix délibéré.

## La répétition et la cohérence

La **répétition** de mêmes couleurs, polices, formes et styles crée une **cohérence** :

- à l'intérieur d'un visuel (tous les sous-titres dans la même police et la même couleur) ;
- entre les supports (affiche, flyer, publications, site) : on reconnaît immédiatement l'association.

Cette cohérence est formalisée dans une **charte graphique** (module 3).

## Le point focal

Chaque visuel a besoin d'un **point focal** : l'élément qui attire l'œil en premier (une photo forte, un titre, une illustration). Sans point focal, le regard se perd. Avec plusieurs points focaux en concurrence, le message se brouille.

## La simplicité

« Moins, c'est mieux » : un visuel efficace contient **peu d'éléments**, bien organisés. Malik retire tout ce qui n'aide pas à transmettre le message : décorations superflues, troisième police, effets inutiles (ombres portées, contours, dégradés excessifs).

## À retenir

- Le contraste (taille, couleur, graisse, forme, style) attire l'attention et assure la lisibilité.
- On vise un rapport de contraste d'au moins 4,5:1 pour le texte courant (recommandations WCAG).
- L'équilibre, symétrique ou asymétrique, répartit le poids visuel.
- La répétition crée la cohérence ; un point focal unique et la simplicité rendent le message clair.

## Exercices

### Exercice 1 — Diagnostiquer un visuel

Un visuel présente un texte vert clair sur une photo de feuillage, trois polices différentes, des ombres portées sur tous les textes et deux photos de même taille qui se font concurrence. Proposez quatre corrections.

```solution-text
1. Améliorer le contraste du texte : texte blanc ou foncé selon la photo, sur un bandeau ou un voile
   coloré semi-opaque, et vérifier le rapport de contraste.
2. Limiter les polices à deux (une pour les titres, une pour le texte).
3. Supprimer les ombres portées, inutiles avec un bon contraste.
4. Choisir une photo principale comme point focal (plus grande) et réduire ou supprimer la seconde.
```
"""

M2_L1 = r"""
## Les couleurs

La **couleur** attire l'attention, transmet des émotions et renforce l'identité d'une marque. Elle doit être choisie avec intention, pas au hasard.

## Les notions de base

- La **teinte** : la couleur elle-même (rouge, bleu, vert).
- La **saturation** : l'intensité (vive ou terne).
- La **luminosité** : du clair au foncé.

Sur un **écran**, les couleurs sont produites en **RVB** (rouge, vert, bleu) et souvent notées en **hexadécimal** (#2E7D32). Pour l'**impression**, on utilise le **CMJN** (cyan, magenta, jaune, noir). Une couleur vive à l'écran peut paraître plus terne une fois imprimée.

## Le cercle chromatique et les harmonies

Le **cercle chromatique** aide à composer des palettes harmonieuses :

| Harmonie | Principe | Effet |
|---|---|---|
| **Monochrome** | Une teinte en plusieurs luminosités | Sobre, élégant |
| **Analogue** | Teintes voisines sur le cercle (vert, vert-jaune, jaune) | Douce, naturelle |
| **Complémentaire** | Teintes opposées (vert et rouge-orangé) | Dynamique, contrastée |
| **Triadique** | Trois teintes réparties à égale distance | Vivante, équilibrée |

## La psychologie des couleurs

Les couleurs évoquent des associations, qui varient selon les **cultures** et les contextes :

- le **vert** évoque souvent la nature, l'écologie, la santé ;
- le **bleu**, la confiance, le calme, le sérieux ;
- le **rouge**, l'énergie, l'urgence, la passion ;
- le **jaune** et l'**orange**, la chaleur, la joie, l'optimisme ;
- le **noir**, l'élégance, la sobriété.

Ces associations sont des tendances, pas des règles absolues.

## La palette des Jardins de Loire

```text
Couleur principale : vert feuillage   #2E7D32 (identité, titres)
Couleur secondaire : jaune soleil     #F9A825 (accents, boutons, éléments à mettre en avant)
Couleur d'accent   : terracotta       #C75B39 (avec parcimonie)
Neutres            : crème #FAF7F0 (fonds), gris anthracite #263238 (textes)
```

## La règle 60-30-10

Une règle pratique pour équilibrer une palette : environ **60 %** de couleur dominante (souvent un neutre ou la couleur principale en fond), **30 %** de couleur secondaire, **10 %** de couleur d'accent pour les éléments à mettre en valeur.

## Les couleurs et l'accessibilité

- Ne jamais transmettre une information **uniquement par la couleur** (une légende « en rouge = complet » est illisible pour les personnes daltoniennes) : ajouter un texte, une icône ou un motif.
- Vérifier le **contraste** des textes.
- Tester son visuel en niveaux de gris : la hiérarchie doit rester lisible.

## Trouver l'inspiration

Malik s'inspire de photos des jardins (il extrait les couleurs d'une photo avec les outils de Canva ou un générateur de palettes), de sites d'inspiration et des créations qu'il aime, sans copier.

## À retenir

- Une couleur se définit par sa teinte, sa saturation et sa luminosité ; RVB et hexadécimal pour l'écran, CMJN pour l'impression.
- Le cercle chromatique permet des harmonies monochromes, analogues, complémentaires ou triadiques.
- Les couleurs évoquent des associations culturelles ; la règle 60-30-10 équilibre la palette.
- On ne transmet jamais une information uniquement par la couleur et on vérifie les contrastes.

## Exercices

### Exercice 1 — Construire une palette

Proposez une palette de cinq couleurs (avec leur rôle) pour une épicerie bio de quartier qui veut une image chaleureuse et naturelle.

```solution-text
Principale : vert olive (identité, titres) – par exemple #6B7F3A.
Secondaire : beige lin pour les fonds – #F2EBDD.
Accent : orange potiron pour les promotions et boutons, avec parcimonie – #E07B39.
Texte : brun foncé ou anthracite pour une bonne lisibilité – #3B2F2A.
Complémentaire : vert sauge clair pour les encadrés – #CFD8C2.
Répartition indicative 60 % fonds clairs et vert, 30 % secondaire, 10 % accent ; vérification du
contraste des textes.
```
"""

M2_L2 = r"""
## La typographie

La **typographie** est l'art de choisir et d'agencer les caractères. Elle influence fortement la **lisibilité** et la **personnalité** d'un visuel.

## Les familles de polices

| Famille | Caractéristiques | Usage et impression |
|---|---|---|
| **Avec empattements (serif)** | Petits traits aux extrémités des lettres | Classique, élégante, sérieuse ; textes imprimés |
| **Sans empattements (sans serif)** | Lettres sans traits aux extrémités | Moderne, claire ; très lisible à l'écran |
| **Manuscrites (script)** | Imitent l'écriture | Chaleureuses, personnelles ; à réserver aux titres courts |
| **Décoratives (display)** | Très stylisées | Fortes personnalités ; titres uniquement |
| **Chasse fixe (monospace)** | Toutes les lettres ont la même largeur | Code, effet technique |

## Combiner les polices

Une règle simple : **deux polices maximum** par support, parfois trois.

- Une police pour les **titres** (avec du caractère).
- Une police pour le **texte** (très lisible).

Les combinaisons efficaces associent souvent une police à empattements et une police sans empattements, ou plusieurs **graisses** d'une même famille (light, regular, bold). On évite deux polices trop proches (l'effet ressemble à une erreur) ou deux polices très décoratives.

```text
Charte typographique des Jardins de Loire
Titres : une police sans empattements arrondie, en gras (chaleureuse, lisible de loin)
Texte : une police sans empattements neutre, en regular
Accent : une police manuscrite, uniquement pour un mot ou une courte signature
```

## La lisibilité

- **Taille** suffisante : sur une affiche vue de loin, le titre doit être très grand ; sur mobile, un texte trop petit est illisible.
- **Interlignage** (espace entre les lignes) confortable, souvent autour de 1,3 à 1,5 fois la taille du texte pour les paragraphes.
- **Longueur de ligne** raisonnable (souvent 45 à 75 caractères pour un texte courant).
- Éviter les longs textes **en majuscules**, plus difficiles à lire.
- Éviter le texte **justifié** qui crée des espaces irréguliers (« rivières »), surtout sur des colonnes étroites.
- Aligner le texte courant **à gauche** (en français), réserver le centrage aux titres et textes courts.

## La hiérarchie typographique

On crée une hiérarchie claire grâce à la **taille**, la **graisse**, la **couleur** et l'**espacement** :

```text
Titre : 48 pt, gras
Sous-titre : 24 pt, semi-gras
Texte : 12 pt, regular
Légende : 9 pt, regular, gris
```

(Tailles à adapter au support.)

## Les licences des polices

Les polices sont des logiciels protégés : on utilise des polices dont la **licence** autorise l'usage prévu (impression, web, usage commercial). Les polices des bibliothèques comme Google Fonts sont généralement sous licences libres ; les polices intégrées à Canva et Figma s'utilisent selon les conditions de ces outils.

## À retenir

- Polices à empattements, sans empattements, manuscrites, décoratives et à chasse fixe ont des usages différents.
- Deux polices maximum : une pour les titres, une pour le texte, bien contrastées.
- La lisibilité dépend de la taille, de l'interlignage, de la longueur de ligne et de l'alignement.
- La hiérarchie typographique joue sur la taille, la graisse, la couleur et l'espacement ; on respecte les licences.

## Exercices

### Exercice 1 — Corriger une typographie

Un flyer utilise quatre polices, un paragraphe entier en majuscules manuscrites, un texte justifié sur une colonne étroite et un corps de texte de 7 pt. Proposez des corrections.

```solution-text
1. Réduire à deux polices : une police de titre et une police de texte lisible.
2. Remplacer le paragraphe en majuscules manuscrites par la police de texte en minuscules ; réserver la
   police manuscrite à un mot ou à une courte signature.
3. Aligner le texte à gauche plutôt que justifié sur une colonne étroite.
4. Augmenter le corps du texte (au moins 9 à 10 pt pour un flyer imprimé) et l'interlignage, quitte à
   raccourcir le texte.
```
"""

M2_L3 = r"""
## Les images, icônes et illustrations

Les **visuels** (photos, icônes, illustrations) attirent l'attention et transmettent des émotions plus vite que le texte. Ils doivent être **pertinents**, de **qualité** et **libres de droits** pour l'usage prévu.

## Choisir les bonnes images

- **Pertinentes** : elles illustrent le message (une photo de la fête de l'année précédente plutôt qu'une image générique de jardin).
- **Authentiques** : les vraies personnes et les vrais lieux de l'association créent plus de lien que des photos de banque d'images trop lisses.
- **De qualité** : nettes, bien exposées, en résolution suffisante.
- **Cohérentes** entre elles : même style, même lumière, même traitement.

## Les sources d'images

| Source | Points d'attention |
|---|---|
| Photos réalisées soi-même | Droit à l'image des personnes photographiées (accord écrit, autorisation des parents pour les mineurs) |
| Banques d'images gratuites | Vérifier la licence (usage commercial, attribution, modification) |
| Banques d'images payantes | Licence selon l'usage et le support |
| Bibliothèques intégrées (Canva, Figma) | Conditions d'utilisation de l'outil et de l'offre souscrite |
| Images générées par IA | Conditions de l'outil, pas d'imitation de personnes réelles ou d'œuvres protégées, mention si nécessaire |

Une image trouvée sur un moteur de recherche **n'est pas libre de droits** par défaut.

## La résolution

- Pour l'**écran**, une image à la taille d'affichage suffit (par exemple 1080 px de large pour une publication sur les réseaux).
- Pour l'**impression**, on vise en général **300 ppp** (pixels par pouce) à la taille d'impression. Une image de 1080 px de large imprimée en A3 sera floue.

```text
Affiche A3 (29,7 x 42 cm) à 300 ppp : environ 3 508 x 4 961 pixels nécessaires
```

## Les formats d'image

| Format | Usage |
|---|---|
| **JPEG / JPG** | Photos ; fichiers légers, pas de transparence |
| **PNG** | Logos, images avec transparence, captures d'écran |
| **SVG** | Images vectorielles (logos, icônes), agrandissables sans perte |
| **WebP / AVIF** | Formats web modernes, légers |
| **PDF** | Documents à imprimer ou à partager |

## Les images vectorielles et matricielles

- Une image **matricielle** (photo, JPEG, PNG) est composée de pixels : agrandie, elle devient floue.
- Une image **vectorielle** (SVG, PDF vectoriel, fichiers Illustrator) est décrite par des formes mathématiques : elle s'agrandit sans perte. Les **logos** doivent toujours exister en version vectorielle.

## Les icônes et illustrations

Les **icônes** facilitent la lecture (horloge pour l'horaire, pictogramme de lieu pour l'adresse). On choisit un **style unique** (contour ou plein, même épaisseur de trait) pour toutes les icônes d'un support. Les **illustrations** donnent une personnalité forte et peuvent remplacer les photos.

## Le traitement des images

Canva et Figma permettent de recadrer, ajuster la luminosité et le contraste, appliquer un filtre, détourer (supprimer l'arrière-plan selon les fonctionnalités disponibles). Malik applique le **même traitement** à toutes les photos d'un support pour la cohérence. Il place les textes sur une zone calme de la photo ou sur un **voile** coloré pour garantir le contraste.

## À retenir

- Les images doivent être pertinentes, authentiques, de qualité et cohérentes.
- On vérifie toujours les droits : licence, droit à l'image, conditions des outils ; une image trouvée en ligne n'est pas libre par défaut.
- Résolution adaptée au support (300 ppp pour l'impression) et format adapté (JPEG, PNG, SVG, PDF).
- Les logos existent en vectoriel ; les icônes suivent un style unique ; le texte sur photo reste lisible.

## Exercices

### Exercice 1 — Choisir un format

Indiquez le format le plus adapté : (a) le logo de l'association pour une banderole de 3 mètres ; (b) une photo pour une publication Instagram ; (c) le flyer à envoyer à l'imprimeur ; (d) une icône à placer sur un fond coloré dans Canva.

```solution-text
(a) Un fichier vectoriel (SVG, PDF vectoriel ou format source vectoriel) : il s'agrandit sans perte.
(b) JPEG (ou PNG), à la taille d'affichage (par exemple 1080 px de large).
(c) PDF pour impression, en haute résolution (300 ppp), avec fonds perdus si demandés par l'imprimeur.
(d) PNG avec fond transparent ou SVG.
```
"""

M3_L1 = r"""
## Prendre en main Canva

**Canva** est un outil de création graphique en ligne, accessible depuis un navigateur ou une application. Il permet de créer rapidement des visuels professionnels grâce à des **modèles**, des éléments graphiques et des fonctions de travail en équipe. Une version gratuite existe, ainsi que des offres payantes et des offres pour les associations et l'enseignement, sous conditions.

## L'interface

- La **page d'accueil** : créer un design, accéder aux modèles et aux projets.
- L'**éditeur** :
  - la **zone de travail** au centre ;
  - le **panneau latéral** : modèles, éléments (formes, icônes, illustrations), texte, photos, importations, applications ;
  - la **barre d'outils** contextuelle en haut, qui change selon l'élément sélectionné (police, couleur, effets, transparence, position) ;
  - les **pages** du document en bas (pour les présentations ou documents de plusieurs pages).

## Créer un design

1. Choisir le **format** : affiche, publication Instagram, story, présentation, flyer, ou des **dimensions personnalisées**.
2. Partir d'un **modèle** ou d'une page vierge.
3. Remplacer les textes et les images, adapter les couleurs et les polices à sa charte.
4. **Organiser** les éléments : aligner, grouper, gérer les plans (premier plan, arrière-plan).
5. **Télécharger** ou partager.

## Bien utiliser les modèles

Les modèles font gagner beaucoup de temps, mais attention :

- un modèle utilisé tel quel ressemble à des milliers d'autres visuels ;
- il peut contenir trop d'éléments ou des polices qui ne correspondent pas à la charte.

Malik les utilise comme **point de départ** : il conserve la structure, remplace les couleurs et les polices par celles de la charte, simplifie et utilise ses propres photos.

## Les fonctions utiles

| Fonction | Usage |
|---|---|
| **Alignement et repères** | Aligner les éléments, répartir les espacements |
| **Grouper** | Déplacer plusieurs éléments ensemble |
| **Verrouiller** | Empêcher de déplacer un élément par erreur |
| **Transparence** | Créer un voile sur une photo pour rendre le texte lisible |
| **Cadres et grilles** | Insérer des photos dans des formes |
| **Redimensionner** (selon l'offre) | Adapter un design à d'autres formats |
| **Calques / position** | Gérer l'ordre des éléments |
| **Raccourcis clavier** | Gagner du temps (copier, dupliquer, aligner) |

## Le travail en équipe

Canva permet de **partager** un design avec des collègues (modification ou simple lecture), de laisser des **commentaires**, et de travailler dans des **dossiers** partagés. Les bénévoles des Jardins de Loire peuvent ainsi créer des visuels à partir des modèles préparés par Malik.

## Les fonctions d'IA

Canva propose des fonctions d'intelligence artificielle (génération de textes, d'images, suppression d'arrière-plan, suggestions de design, selon les offres). Malik les utilise comme **assistance**, en vérifiant le résultat, la cohérence avec la charte et le respect des droits.

## À retenir

- Canva permet de créer des visuels professionnels grâce aux modèles, éléments et outils d'édition.
- On choisit le format, on part d'un modèle ou d'une page vierge, on adapte à sa charte, on organise et on exporte.
- Les modèles sont un point de départ à personnaliser, pas une solution clé en main.
- Alignement, groupes, verrouillage, transparence et travail en équipe facilitent la production ; l'IA assiste sans remplacer le jugement.

## Exercices

### Exercice 1 — Personnaliser un modèle

Malik a choisi un modèle d'affiche de fête avec quatre polices, des couleurs violettes et une photo de feux d'artifice. Listez les étapes pour l'adapter à la fête des Jardins de Loire.

```solution-text
1. Remplacer les couleurs violettes par la palette de la charte (vert, jaune, crème, terracotta en accent).
2. Remplacer les quatre polices par les deux polices de la charte (titres et texte).
3. Remplacer la photo de feux d'artifice par une photo réelle d'une précédente fête au jardin (avec
   accord des personnes visibles).
4. Remplacer les textes par les informations de la fête et reconstruire la hiérarchie (titre, date,
   lieu, programme, logos).
5. Simplifier : supprimer les éléments décoratifs inutiles, aligner, vérifier les marges et le contraste.
```
"""

M3_L2 = r"""
## Créer pour les réseaux sociaux et l'impression

Chaque support a ses **formats**, ses **contraintes** et ses **usages**. Un même message se décline différemment selon qu'il est vu sur un téléphone ou affiché sur un panneau.

## Les formats des réseaux sociaux

| Format | Dimensions courantes (en pixels) |
|---|---|
| Publication carrée | 1080 x 1080 |
| Publication portrait (Instagram) | 1080 x 1350 |
| Story, Reel, TikTok | 1080 x 1920 (vertical 9:16) |
| Publication LinkedIn / Facebook (paysage) | 1200 x 627 (variable selon la plateforme) |
| Bannière de profil | Variable selon la plateforme |

Les plateformes modifient régulièrement leurs recommandations : Malik vérifie les formats en vigueur, et les modèles Canva sont généralement à jour.

## Les règles pour les réseaux sociaux

- **Lisibilité sur petit écran** : peu de texte, grandes tailles, contraste fort.
- **Message immédiat** : le visuel doit être compris en une seconde dans un fil qui défile.
- **Zones de sécurité** : dans les stories et les vidéos, les éléments d'interface de l'application (nom du compte, boutons, légende) recouvrent le haut et le bas : on garde les textes importants au centre.
- **Cohérence** entre les publications pour une identité reconnaissable.
- **Carrousels** : une idée par diapositive, une première diapositive accrocheuse.

## Les supports imprimés

Pour l'impression, d'autres règles s'appliquent :

- **Dimensions** réelles du support (A4, A3, A5 pour un flyer, carte de visite 85 x 55 mm).
- **Résolution** de 300 ppp pour les images.
- **Couleurs** : les couleurs à l'écran (RVB) peuvent rendre différemment à l'impression (CMJN) ; un bon à tirer ou un test d'impression permet de vérifier.
- **Fonds perdus** : si un fond ou une image va jusqu'au bord, on le prolonge de quelques millimètres au-delà du format final (souvent 3 mm), car le massicot de l'imprimeur n'est jamais parfaitement précis.
- **Marges de sécurité** : on garde les textes et éléments importants à quelques millimètres à l'intérieur du format.
- **Export** en PDF pour impression, selon les consignes de l'imprimeur.

```text
Flyer A5 (148 x 210 mm)
Fonds perdus : 3 mm de chaque côté → document de 154 x 216 mm
Zone de sécurité : textes à au moins 5 mm du bord final
Export : PDF pour impression, avec traits de coupe et fonds perdus si demandés
```

## Décliner un visuel

Malik crée d'abord l'**affiche** de la fête, puis la décline :

- **publication carrée** : titre, date, photo, logo ;
- **story** : visuel vertical avec texte centré et invitation à cliquer sur le lien ;
- **flyer A5** : affiche simplifiée au recto, programme détaillé au verso ;
- **bannière** pour l'événement Facebook.

La hiérarchie et les éléments graphiques restent identiques : on reconnaît la même campagne partout. Les outils de redimensionnement accélèrent ce travail, mais chaque déclinaison est **vérifiée et ajustée** (un texte bien placé sur une affiche peut être trop petit sur une story).

## À retenir

- Chaque réseau social a ses formats ; on vérifie les dimensions en vigueur.
- Sur les réseaux : peu de texte, contraste fort, message immédiat, zones de sécurité.
- Pour l'impression : dimensions réelles, 300 ppp, attention au rendu des couleurs, fonds perdus et marges de sécurité, export PDF.
- On décline un visuel en gardant la même hiérarchie et on ajuste chaque format.

## Exercices

### Exercice 1 — Préparer une impression

Malik prépare une carte de visite pour l'association (85 x 55 mm) avec un fond vert qui va jusqu'au bord. Quelles dimensions donner au document et quelles précautions prendre ?

```solution-text
Document de 91 x 61 mm (85 + 2 x 3 mm et 55 + 2 x 3 mm) pour intégrer 3 mm de fonds perdus de chaque
côté (à confirmer avec l'imprimeur). Le fond vert déborde jusqu'au bord du document. Les textes et le
logo restent dans la zone de sécurité, à au moins 3 à 5 mm du bord final. Les images et le logo sont en
haute résolution (vectoriel pour le logo). Export en PDF pour impression avec fonds perdus et, si
demandé, traits de coupe. Malik vérifie le rendu du vert sur un bon à tirer.
```
"""

M3_L3 = r"""
## La charte graphique et le kit de marque

La **charte graphique** rassemble les règles visuelles d'une organisation : logo, couleurs, typographies, styles d'images, éléments graphiques et exemples d'utilisation. Elle garantit la **cohérence** de tous les supports, même lorsqu'ils sont créés par plusieurs personnes.

## Le contenu d'une charte

```text
1. Le logo
   - Versions : principale, horizontale, monochrome (noir, blanc), icône seule
   - Zone de protection (espace minimal autour du logo)
   - Taille minimale
   - Interdits : déformer, changer les couleurs, ajouter une ombre, placer sur un fond peu contrasté
2. Les couleurs : codes hexadécimaux (écran), CMJN (impression), rôle de chaque couleur
3. Les typographies : polices des titres et du texte, tailles et graisses recommandées
4. Les images : style des photos (lumière naturelle, vraies personnes), traitement, illustrations
5. Les éléments graphiques : formes, motifs, icônes (style unique)
6. Le ton : quelques principes rédactionnels
7. Les exemples : affiche, publication, flyer, présentation, signature d'email
```

## Le logo

Le **logo** est l'élément central de l'identité visuelle. Un bon logo est **simple**, **reconnaissable**, **lisible en petit** comme en grand, et fonctionne en **une seule couleur**. On le conserve en **vectoriel** (SVG, PDF vectoriel, fichier source) et dans des formats d'usage courant (PNG avec fond transparent).

Créer un logo est un travail spécifique, souvent confié à un graphiste. Malik utilise le logo existant de l'association et veille à son bon usage. Il ne reprend jamais d'éléments du logo d'une autre organisation.

## Le kit de marque dans Canva

Canva permet (selon les offres) de créer un **kit de marque** : logos, couleurs et polices de l'organisation, disponibles en un clic dans tous les designs. Malik y ajoute :

- les **logos** dans toutes leurs versions ;
- la **palette** de couleurs ;
- les **polices** des titres et du texte ;
- des **modèles** de marque verrouillés partiellement (les bénévoles peuvent changer le texte et la photo, mais pas la structure ni les couleurs).

Les bénévoles créent ainsi des visuels cohérents sans connaissances en design.

## Les modèles de marque

Malik prépare une petite bibliothèque de modèles :

- publication « annonce d'atelier » ;
- story « rappel d'événement » ;
- affiche A3 « événement » ;
- présentation pour l'assemblée générale ;
- fiche pratique A4 (conseils de jardinage).

Chaque modèle respecte la hiérarchie, la grille et la charte.

## Faire vivre la charte

La charte est un document **vivant** : Malik la partage avec les bénévoles et les partenaires (en version PDF courte et dans le kit de marque), la met à jour quand de nouveaux usages apparaissent, et vérifie régulièrement que les supports la respectent.

## À retenir

- La charte graphique rassemble les règles visuelles : logo, couleurs, typographies, images, éléments, ton, exemples.
- Le logo est simple, lisible en petit, utilisable en une couleur, conservé en vectoriel, avec des règles d'usage.
- Le kit de marque et des modèles verrouillés permettent à toute une équipe de créer des visuels cohérents.
- La charte est partagée, mise à jour et appliquée.

## Exercices

### Exercice 1 — Rédiger les règles d'usage du logo

Rédigez cinq règles d'usage du logo des Jardins de Loire.

```solution-text
1. Utiliser uniquement les fichiers officiels du kit de marque (vectoriel ou PNG transparent).
2. Respecter une zone de protection autour du logo égale à la hauteur de la lettre « J » du logo.
3. Ne pas descendre sous une largeur de 25 mm à l'impression ou 100 px à l'écran.
4. Sur fond foncé ou sur photo, utiliser la version blanche ; sur fond clair, la version couleur.
5. Ne jamais déformer, recolorer, incliner, ajouter d'ombre ni de contour au logo.
```
"""

M4_L1 = r"""
## Découvrir Figma

**Figma** est un outil de conception d'**interfaces** (applications, sites web) qui fonctionne dans le navigateur ou en application. Il est très utilisé par les équipes de design et de développement pour concevoir, prototyper et collaborer en temps réel. Une offre gratuite existe, avec des limites, ainsi que des offres payantes et des offres pour l'enseignement.

Les Jardins de Loire veulent une petite application pour que les habitants s'inscrivent à une parcelle et réservent des ateliers. Avant de faire appel à un développeur, Malik réalise une **maquette** dans Figma.

## Les étapes de conception d'une interface

```text
1. Comprendre les besoins des utilisateurs (qui, pour faire quoi)
2. Définir les parcours (les étapes pour accomplir une tâche)
3. Réaliser des wireframes (maquettes basse fidélité, en noir et blanc)
4. Concevoir les maquettes haute fidélité (couleurs, typographies, images)
5. Créer un prototype cliquable
6. Tester auprès d'utilisateurs et améliorer
7. Transmettre aux développeurs
```

## L'interface de Figma

- Les **fichiers** et les **pages** (un fichier peut contenir plusieurs pages : wireframes, maquettes, composants).
- La **zone de travail** (canvas), infinie.
- Le **panneau des calques** à gauche : la hiérarchie des éléments.
- Le **panneau des propriétés** à droite : position, dimensions, couleurs, typographie, effets, mise en page automatique.
- La **barre d'outils** : cadres, formes, plume, texte, commentaires.
- Le mode **prototype** pour relier les écrans.

## Les cadres (frames)

Un **cadre** (frame) représente un écran ou un conteneur. On choisit un format prédéfini (téléphone, tablette, ordinateur) : par exemple un cadre de **390 x 844** points pour un téléphone récent (les dimensions varient selon les appareils). Les cadres peuvent être imbriqués : un écran contient une barre de navigation, des cartes, des boutons.

## Les wireframes

Les **wireframes** sont des maquettes simplifiées, en niveaux de gris, qui organisent les contenus **sans s'occuper de l'esthétique**. Ils permettent de discuter de la structure et des parcours rapidement, avant d'investir du temps dans le design.

```text
Wireframe – écran « Ateliers à venir »
[En-tête : logo + titre « Ateliers »]
[Filtres : Tous / Jardinage / Compost / Enfants]
[Carte atelier : image | titre | date | places restantes | bouton « Réserver »]
[Carte atelier …]
[Barre de navigation : Accueil | Ateliers | Ma parcelle | Profil]
```

## La collaboration

Plusieurs personnes peuvent travailler en même temps sur le même fichier, laisser des **commentaires** directement sur la maquette et consulter l'historique des versions. Le bureau de l'association commente les wireframes de Malik avant qu'il ne passe aux maquettes détaillées.

## À retenir

- Figma sert à concevoir des interfaces, à prototyper et à collaborer en temps réel.
- La conception suit des étapes : besoins, parcours, wireframes, maquettes, prototype, tests, transmission.
- Les cadres représentent les écrans ; le panneau des calques et celui des propriétés organisent le travail.
- Les wireframes valident la structure avant le design détaillé ; les commentaires facilitent la collaboration.

## Exercices

### Exercice 1 — Définir un parcours

Décrivez les étapes du parcours « Réserver un atelier » dans l'application et les écrans nécessaires.

```solution-text
1. Écran « Ateliers » : liste des ateliers à venir avec filtres.
2. Écran « Détail de l'atelier » : description, date, lieu, places restantes, bouton « Réserver ».
3. Écran « Connexion ou inscription » (si l'utilisateur n'est pas connecté).
4. Écran « Confirmation de réservation » : récapitulatif et bouton « Confirmer ».
5. Écran « Réservation confirmée » : message, ajout au calendrier, retour aux ateliers.
6. Écran « Mes réservations » (dans le profil) pour consulter ou annuler.
```
"""

M4_L2 = r"""
## Concevoir des maquettes avec Figma

Une fois les wireframes validés, Malik conçoit les **maquettes haute fidélité** : l'apparence finale de l'application, avec les couleurs, les typographies, les images et les composants.

## L'auto layout

L'**auto layout** (mise en page automatique) est une fonction clé de Figma : les éléments d'un cadre s'organisent automatiquement en ligne ou en colonne, avec des **espacements** et des **marges intérieures** définis. Si le texte d'un bouton s'allonge, le bouton s'agrandit tout seul ; si on ajoute une carte dans une liste, les autres se décalent.

```text
Bouton « Réserver » en auto layout
Direction : horizontale
Marges intérieures : 12 px en haut et en bas, 24 px à gauche et à droite
Espacement entre l'icône et le texte : 8 px
Coins arrondis : 8 px
```

## Les composants

Un **composant** est un élément réutilisable (bouton, carte, champ de formulaire, barre de navigation). On le crée une fois et on en place des **instances** partout. Modifier le composant principal met à jour toutes les instances.

Les **variantes** regroupent les différents états d'un composant : bouton principal, secondaire, désactivé, au survol.

## Les styles et les variables

Figma permet de définir des **styles** (couleurs, typographies, effets) et des **variables** (couleurs, espacements, valeurs) réutilisables. Ils traduisent la charte graphique dans l'outil : si la couleur principale change, il suffit de modifier le style ou la variable.

## Le design system

L'ensemble des composants, styles et règles forme un **design system**. Même pour une petite application, Malik crée une page « Composants » avec :

- la palette de couleurs ;
- les styles de texte (titre, sous-titre, texte, légende) ;
- les boutons et leurs variantes ;
- les champs de formulaire ;
- les cartes d'atelier ;
- la barre de navigation ;
- les icônes.

## Les règles d'une bonne interface

- **Cohérence** : les mêmes éléments ont toujours le même aspect et le même comportement.
- **Clarté** : une action principale par écran, mise en valeur (bouton coloré).
- **Hiérarchie** : titres, sous-titres et textes bien différenciés.
- **Espacement** régulier, souvent basé sur une échelle (multiples de 4 ou 8 pixels).
- **Zones tactiles** suffisamment grandes sur mobile (les recommandations des plateformes préconisent souvent au moins 44 à 48 points ou pixels).
- **Retours visuels** : indiquer clairement les erreurs, les chargements, les confirmations.
- **Accessibilité** : contrastes suffisants, textes lisibles, informations pas seulement transmises par la couleur, libellés explicites.

## Les états et les cas particuliers

Une maquette complète prévoit les **états** : liste vide (« Aucun atelier prévu pour le moment »), chargement, erreur (« Connexion impossible, réessayez »), atelier complet (bouton désactivé et mention « Complet »), message de confirmation.

## À retenir

- L'auto layout organise automatiquement les éléments avec des espacements et marges définis.
- Les composants réutilisables et leurs variantes garantissent la cohérence ; les styles et variables traduisent la charte.
- Un design system rassemble composants, styles et règles.
- Une bonne interface est cohérente, claire, accessible, avec des zones tactiles suffisantes et des états prévus.

## Exercices

### Exercice 1 — Concevoir un composant

Décrivez le composant « Carte atelier » avec ses éléments et ses variantes.

```solution-text
Éléments (en auto layout vertical) : image de l'atelier, catégorie (étiquette colorée), titre, date et
heure (avec icône), lieu (avec icône), nombre de places restantes, bouton « Réserver ».
Variantes : « Disponible » (bouton principal actif), « Presque complet » (mention « Plus que 2 places »
en couleur d'accent avec texte explicite), « Complet » (bouton désactivé et mention « Complet »),
« Réservé » (badge « Vous êtes inscrit » et bouton « Voir ma réservation »).
Styles : couleurs, typographies et coins arrondis issus du design system ; contraste vérifié.
```
"""

M4_L3 = r"""
## Prototyper et tester

Un **prototype** est une simulation interactive de l'application : on peut cliquer sur les boutons et passer d'un écran à l'autre, comme dans la vraie application. Il permet de **tester** les parcours avant tout développement, quand les modifications coûtent encore peu.

## Créer un prototype dans Figma

En mode **Prototype**, Malik relie les éléments aux écrans :

```text
Bouton « Réserver » (écran Détail) → au clic → écran « Confirmation »
Transition : glissement vers la gauche
Bouton « Retour » → au clic → écran précédent
Barre de navigation « Ateliers » → au clic → écran « Ateliers »
```

Figma propose différentes **interactions** (clic, survol, glisser), des **transitions** (instantanée, fondu, glissement) et des **animations intelligentes** entre écrans. Le prototype se lance en mode **présentation** sur l'ordinateur ou sur un téléphone via l'application ou un lien partagé.

## Préparer un test utilisateur

Malik organise des tests avec **cinq habitants** représentatifs (un adhérent âgé, une jeune maman, un étudiant…). Quelques tests suffisent souvent pour révéler les principaux problèmes d'ergonomie.

```text
Scénarios de test
1. « Vous souhaitez participer à un atelier compost avec vos enfants. Réservez-le. »
2. « Vous ne pouvez finalement plus venir. Annulez votre réservation. »
3. « Trouvez les horaires d'ouverture du jardin des Tilleuls. »
```

## Conduire le test

- Expliquer que c'est l'**application** qui est testée, pas la personne.
- Demander à la personne de **penser à voix haute**.
- **Observer** sans aider ni orienter (« Que feriez-vous ici ? » plutôt que « Cliquez sur le bouton vert »).
- Noter les **hésitations**, les erreurs, les commentaires.
- Mesurer si la tâche est **réussie** et en combien de temps.

## Analyser et améliorer

Malik regroupe les observations :

| Problème observé | Fréquence | Amélioration |
|---|---|---|
| Le filtre « Enfants » n'est pas vu | 3/5 | Rendre les filtres plus visibles en haut de la liste |
| L'annulation est introuvable | 4/5 | Ajouter « Mes réservations » dans la barre de navigation |
| Le texte gris clair est difficile à lire | 2/5 | Augmenter le contraste |

Il corrige les maquettes, puis reteste si nécessaire.

## Transmettre aux développeurs

Figma facilite la **transmission** : les développeurs consultent les dimensions, couleurs, typographies et espacements de chaque élément, et exportent les ressources (icônes, images). Malik organise le fichier proprement (pages nommées, calques nommés, composants documentés) et annote les comportements particuliers (que se passe-t-il quand un atelier est complet ?).

## Concevoir pour tous

Les tests doivent inclure des personnes aux profils variés, y compris des personnes peu à l'aise avec le numérique ou en situation de handicap. Une interface simple et accessible profite à tous.

## À retenir

- Un prototype interactif permet de tester les parcours avant le développement.
- Quelques tests avec des utilisateurs représentatifs révèlent les principaux problèmes.
- On observe sans aider, on fait penser à voix haute, on note hésitations et erreurs.
- On analyse, on corrige, on reteste ; on transmet un fichier organisé et annoté aux développeurs.

## Exercices

### Exercice 1 — Rédiger un scénario de test

Rédigez deux scénarios de test pour l'écran « Ma parcelle » (qui permet de consulter sa parcelle et de signaler un problème d'arrosage).

```solution-text
Scénario 1 : « Vous voulez vérifier le numéro et l'emplacement de votre parcelle avant d'aller au jardin
ce week-end. Trouvez ces informations. »
Scénario 2 : « Le robinet près de votre parcelle fuit. Signalez le problème à l'association. »
Indicateurs : tâche réussie ou non, temps nécessaire, hésitations et commentaires. Les scénarios décrivent
un objectif sans indiquer le chemin à suivre ni les mots exacts de l'interface.
```
"""

M5_L1 = r"""
## Concevoir une présentation

Les **présentations** (assemblée générale, réunion avec la mairie, atelier pédagogique) sont des supports de communication à part entière. Une présentation efficace **soutient** l'orateur sans le remplacer.

## Les principes d'une bonne présentation

- **Une idée par diapositive**, exprimée par un titre informatif (« Les adhésions ont augmenté de 20 % » plutôt que « Adhésions »).
- **Peu de texte** : quelques mots-clés, pas de paragraphes à lire.
- **Des visuels forts** : photos, schémas, graphiques simples.
- **Une hiérarchie claire** et une **grille** cohérente.
- **Une charte** respectée (couleurs, polices, logo).
- **Lisible au fond de la salle** : grandes tailles de police, contraste fort.

## La structure

```text
1. Titre (événement, date)
2. Ordre du jour
3. Une partie par grand thème, avec une diapositive de transition
4. Les chiffres clés (un graphique par message)
5. Les projets et les besoins
6. Conclusion et appel à l'action (« Rejoignez la commission jardin »)
7. Remerciements et contacts
```

## Les graphiques

Pour présenter des chiffres :

- choisir le bon **type** : barres pour comparer, courbe pour une évolution, camembert seulement pour quelques parts d'un tout ;
- **simplifier** : supprimer les quadrillages inutiles, les effets 3D, les légendes superflues ;
- **mettre en valeur** la donnée importante (une couleur d'accent pour la barre de cette année, les autres en gris) ;
- donner un **titre** qui énonce la conclusion ;
- indiquer la **source** et l'unité.

## Les modèles de présentation

Malik crée un **modèle** de présentation pour l'association dans Canva (ou dans un outil de présentation) : diapositive de titre, de section, de contenu avec image, de chiffres clés, de citation, de conclusion. Tous les bénévoles utilisent ce modèle pour leurs présentations.

## Le partage et l'impression

- Pour une projection, vérifier le **format** de l'écran (16:9 le plus souvent).
- Pour un envoi après la réunion, exporter en **PDF**, éventuellement avec des notes plus détaillées.
- Pour une présentation en ligne, tester le partage d'écran et la lisibilité.

## L'accessibilité des présentations

Des contrastes suffisants, des tailles de police généreuses, des textes alternatifs pour les images dans les versions numériques partagées, et une structure de titres claire rendent la présentation accessible à tous.

## À retenir

- Une présentation soutient l'orateur : une idée par diapositive, peu de texte, des visuels forts.
- Les titres sont informatifs et la structure claire, avec une conclusion et un appel à l'action.
- Les graphiques sont simples, adaptés aux données et mettent en valeur le message.
- Un modèle de présentation garantit la cohérence ; on adapte le format au mode de diffusion.

## Exercices

### Exercice 1 — Améliorer une diapositive

Une diapositive intitulée « Bilan » contient huit lignes de texte, un camembert 3D à neuf parts et le logo répété trois fois. Proposez une version améliorée.

```solution-text
Titre informatif : « 2026 : 48 nouveaux adhérents et 12 ateliers organisés ».
Contenu : deux ou trois chiffres clés en grand avec une icône chacun (adhérents, ateliers, kilos de
légumes récoltés), ou un graphique en barres simple montrant l'évolution des adhérents sur trois ans, avec
l'année 2026 mise en valeur. Les détails passent à l'oral ou dans le document envoyé après la réunion.
Logo une seule fois, à l'emplacement prévu par le modèle.
```
"""

M5_L2 = r"""
## Exporter, partager et organiser ses fichiers

La dernière étape d'un projet graphique est souvent négligée : **exporter** dans le bon format, **partager** correctement et **organiser** ses fichiers pour les retrouver.

## Choisir le format d'export

| Usage | Format recommandé |
|---|---|
| Publication sur les réseaux sociaux | PNG ou JPG, aux dimensions du format |
| Vidéo ou animation courte | MP4 (ou GIF pour une animation très simple) |
| Envoi à un imprimeur | PDF pour impression, haute résolution, fonds perdus et traits de coupe si demandés |
| Document à partager par email | PDF standard (léger) |
| Logo ou icône pour un site | SVG ou PNG transparent |
| Image pour un site web | WebP, JPG ou PNG optimisés |
| Maquette à transmettre à un développeur | Lien de partage Figma avec accès en lecture ou mode développeur |

## Le contrôle avant export

Avant chaque export, Malik vérifie une **check-list** :

```text
[ ] Orthographe et informations (date, heure, lieu, prix) relues par une seconde personne
[ ] Logos et mentions obligatoires présents (partenaires, crédits photo)
[ ] Contraste et lisibilité vérifiés (en petit pour les réseaux, de loin pour l'affiche)
[ ] Alignements et marges réguliers
[ ] Images en résolution suffisante
[ ] Droits des images et des polices vérifiés
[ ] Format et dimensions conformes au support
[ ] Fonds perdus et zone de sécurité pour l'impression
```

Une faute dans la date d'un événement imprimé à 500 exemplaires coûte cher : la relecture est essentielle.

## Partager et collaborer

- **Partager** un lien avec les bons droits : lecture seule pour validation, modification pour les collaborateurs.
- Utiliser les **commentaires** pour les retours plutôt que des échanges d'emails dispersés.
- Organiser des **validations** claires : qui valide, avant quelle date.

## Organiser ses fichiers

Malik adopte une organisation simple :

```text
Communication Jardins de Loire
├── 00_Charte (logos, polices, palette, charte PDF)
├── 01_Modèles
├── 2027
│   ├── 2027-06_Fete-des-jardins
│   │   ├── Affiche_A3_v3_VALIDEE.pdf
│   │   ├── Flyer_A5_recto-verso_v2.pdf
│   │   ├── Post_Instagram_carre.png
│   │   └── Story_rappel.png
│   └── 2027-04_Atelier-compost
└── Photos (classées par événement, avec autorisations de droit à l'image)
```

Des **noms de fichiers** explicites (date, événement, support, version) évitent les confusions du type « affiche_finale_FINAL2.pdf ».

## Archiver et réutiliser

Les visuels réussis deviennent des **références** et les structures efficaces des **modèles**. Malik conserve aussi les **autorisations de droit à l'image** associées aux photos.

## À retenir

- Le format d'export dépend de l'usage : PNG/JPG pour les réseaux, PDF pour l'impression, SVG pour les logos.
- Une check-list avant export évite les erreurs coûteuses ; la relecture par une seconde personne est essentielle.
- On partage avec les bons droits et on centralise les retours dans les commentaires.
- Une arborescence et des noms de fichiers explicites facilitent l'organisation et la réutilisation.

## Exercices

### Exercice 1 — Nommer et ranger

Proposez un nom de fichier et un emplacement pour : la troisième version validée de l'affiche de la bourse aux plants de mars 2027 au format A3, destinée à l'imprimeur.

```solution-text
Emplacement : Communication Jardins de Loire / 2027 / 2027-03_Bourse-aux-plants /
Nom : 2027-03_Bourse-aux-plants_Affiche-A3_v3_VALIDEE_impression.pdf
Le nom indique la date, l'événement, le support, la version, le statut et l'usage, ce qui évite d'envoyer
une ancienne version à l'imprimeur.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez réaliser la **campagne visuelle** d'un événement pour les Jardins de Loire (ou pour une organisation de votre choix) et maquetter un écran d'application. Comptez trois heures environ.

## Étape 1 : le brief

Rédigez le brief de l'événement : objectif, public, message principal, supports, contexte de lecture, contraintes, ton.

## Étape 2 : la charte

Définissez ou reprenez une mini-charte : palette de quatre à cinq couleurs (codes hexadécimaux), deux polices, style d'images, règles d'usage du logo.

## Étape 3 : l'affiche

Créez dans Canva une **affiche A3** :

- hiérarchie claire en cinq niveaux ;
- grille, marges et alignements réguliers ;
- un point focal ;
- contraste vérifié ;
- fonds perdus si l'affiche est imprimée.

## Étape 4 : les déclinaisons

Déclinez l'affiche en une **publication carrée** et une **story**, en adaptant la quantité de texte et en respectant les zones de sécurité.

## Étape 5 : l'écran d'application

Dans Figma, réalisez le **wireframe** puis la **maquette** de l'écran d'inscription à l'événement, avec au moins deux composants (bouton et carte ou champ de formulaire) et leurs variantes, puis un mini-prototype de deux écrans.

## Étape 6 : le contrôle et l'export

Appliquez la check-list avant export et exportez chaque support dans le bon format, avec des noms de fichiers explicites.

## À retenir

- Une campagne visuelle part d'un brief et d'une charte.
- Les principes de composition, de couleur et de typographie s'appliquent à tous les supports.
- Les déclinaisons gardent la même identité ; les maquettes d'interface suivent les mêmes principes.

## Corrigé indicatif

```solution-text
Un projet réussi présente : un brief précis ; une palette cohérente avec des rôles définis et deux
polices bien contrastées ; une affiche où le titre, la date et le lieu se lisent en trois secondes, avec
un point focal unique, des alignements réguliers, un contraste suffisant et des logos discrets en bas ;
des déclinaisons qui conservent l'identité tout en réduisant le texte et en respectant les zones de
sécurité ; un wireframe puis une maquette Figma avec auto layout, composants et variantes (bouton actif,
désactivé ; carte disponible, complète), états prévus et contraste accessible ; un prototype reliant
deux écrans ; des exports dans les bons formats (PDF impression, PNG réseaux) avec des noms explicites.
Erreurs fréquentes : trop de polices, hiérarchie absente, texte illisible sur photo, oubli des fonds
perdus, droits des images non vérifiés.
```

Bravo : vous maîtrisez les bases du design graphique et savez créer des visuels et des maquettes professionnels.
"""

QUIZ_M1 = [
    ("single", "Quel est l'objectif principal du design graphique ?", None,
     ["Faire joli avant tout", "Communiquer un message de façon claire et efficace", "Utiliser beaucoup de couleurs", "Remplir l'espace"], [1],
     "Un bon visuel est d'abord un visuel qui fonctionne."),
    ("single", "Que faut-il rédiger avant de créer un visuel ?", None,
     ["Le bilan comptable", "Un brief : objectif, public, message, support, contraintes", "Un contrat", "Rien"], [1],
     "Sans brief, on risque un visuel joli mais inefficace."),
    ("multiple", "Quels sont des principes fondamentaux du design ?", None,
     ["La hiérarchie", "L'alignement", "Le contraste", "Le remplissage maximal de l'espace"], [0, 1, 2],
     "La proximité, la répétition et l'espace blanc complètent ces principes."),
    ("single", "Quel outil est principalement conçu pour les interfaces d'applications ?", None,
     ["Canva", "Figma", "Un tableur", "Une messagerie"], [1],
     "Canva sert surtout aux supports de communication."),
    ("single", "Une image trouvée sur un moteur de recherche est :", None,
     ["Libre de droits", "Protégée par défaut, sauf licence contraire", "Toujours gratuite", "Utilisable pour tout usage"], [1],
     "On vérifie toujours la licence avant d'utiliser une image."),
    ("single", "Que se passe-t-il si tout est mis en valeur sur un visuel ?", None,
     ["Le message est plus clair", "Plus rien ne ressort", "Le visuel est plus lisible", "La hiérarchie est parfaite"], [1],
     "La hiérarchie suppose de choisir ce qui est le plus important."),
    ("single", "À quoi sert la règle des tiers ?", None,
     ["À calculer les prix", "À placer les éléments importants sur des lignes ou intersections pour une composition dynamique", "À choisir les couleurs", "À compter les mots"], [1],
     "Elle offre une alternative au centrage systématique."),
    ("single", "Que signifie le principe de proximité ?", None,
     ["Coller tous les éléments", "Regrouper ce qui va ensemble et séparer ce qui est différent", "Placer le logo près du bord", "Rapprocher le visuel du lecteur"], [1],
     "Le lecteur comprend l'organisation de l'information sans effort."),
    ("single", "Quel rapport de contraste minimal recommande les WCAG pour un texte courant ?", None,
     ["1,5:1", "4,5:1", "10:1", "Aucun"], [1],
     "Pour les grands textes, le seuil recommandé est de 3:1."),
    ("true_false", "L'espace blanc est un espace perdu qu'il faut remplir.", None,
     ["Vrai", "Faux"], [1],
     "Faux : il met en valeur les éléments, aère et facilite la lecture."),
]

QUIZ_M2 = [
    ("single", "Quel mode colorimétrique utilise-t-on pour l'impression ?", None,
     ["RVB", "CMJN", "Hexadécimal", "HTML"], [1],
     "RVB et hexadécimal servent pour les écrans."),
    ("single", "Qu'est-ce qu'une harmonie complémentaire ?", None,
     ["Des teintes voisines", "Des teintes opposées sur le cercle chromatique", "Une seule teinte", "Des gris uniquement"], [1],
     "Elle produit un effet dynamique et contrasté."),
    ("single", "Que propose la règle 60-30-10 ?", None,
     ["60 couleurs différentes", "Une répartition entre couleur dominante, secondaire et d'accent", "60 % de texte", "Un format d'image"], [1],
     "Elle aide à équilibrer une palette."),
    ("single", "Pourquoi ne pas transmettre une information uniquement par la couleur ?", None,
     ["C'est trop coloré", "Les personnes daltoniennes ne pourraient pas la percevoir", "C'est interdit par la loi", "Les imprimantes ne le permettent pas"], [1],
     "On ajoute un texte, une icône ou un motif."),
    ("single", "Combien de polices utiliser au maximum sur un support, en règle générale ?", None,
     ["Une seule obligatoirement", "Deux, parfois trois", "Cinq", "Autant que possible"], [1],
     "Une pour les titres, une pour le texte."),
    ("single", "Pour quel usage réserver une police manuscrite ?", None,
     ["Les longs paragraphes", "Les titres courts ou un mot mis en valeur", "Les mentions légales", "Les tableaux"], [1],
     "En texte long, elle devient difficile à lire."),
    ("multiple", "Qu'est-ce qui améliore la lisibilité d'un texte ?", None,
     ["Une taille suffisante", "Un interlignage confortable", "Un alignement à gauche pour le texte courant", "Un long paragraphe en majuscules"], [0, 1, 2],
     "Les longs textes en majuscules sont plus difficiles à lire."),
    ("single", "Quelle résolution viser pour une image imprimée ?", None,
     ["72 ppp", "300 ppp à la taille d'impression", "10 ppp", "La résolution n'a pas d'importance"], [1],
     "Une image prévue pour l'écran sera floue une fois imprimée en grand."),
    ("single", "Quel format permet d'agrandir un logo sans perte de qualité ?", None,
     ["JPEG", "SVG (vectoriel)", "GIF", "BMP"], [1],
     "Les logos doivent toujours exister en version vectorielle."),
    ("true_false", "Photographier des personnes pour un support de communication nécessite leur accord.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : le droit à l'image s'applique, avec l'autorisation des parents pour les mineurs."),
]

QUIZ_M3 = [
    ("single", "Comment bien utiliser un modèle Canva ?", None,
     ["Le publier tel quel", "Comme point de départ à adapter à sa charte", "Ne jamais en utiliser", "En changer uniquement le titre"], [1],
     "Un modèle utilisé tel quel ressemble à des milliers d'autres visuels."),
    ("single", "À quoi sert la transparence sur un rectangle placé sur une photo ?", None,
     ["À cacher la photo", "À créer un voile qui rend le texte lisible", "À réduire la taille du fichier", "À imprimer plus vite"], [1],
     "Le voile améliore le contraste entre le texte et l'image."),
    ("single", "Quelles dimensions pour une story verticale ?", None,
     ["1080 x 1080 px", "1080 x 1920 px", "800 x 600 px", "A4"], [1],
     "Le format vertical 9:16 est utilisé pour les stories et vidéos courtes."),
    ("single", "Que sont les zones de sécurité dans une story ?", None,
     ["Des zones protégées par mot de passe", "Les zones à éviter pour les textes importants car recouvertes par l'interface", "Des zones payantes", "Les bords colorés"], [1],
     "Le nom du compte et les boutons recouvrent le haut et le bas."),
    ("single", "À quoi servent les fonds perdus ?", None,
     ["À économiser de l'encre", "À éviter un liseré blanc lors de la découpe", "À réduire les marges", "À ajouter du texte"], [1],
     "On prolonge le fond de quelques millimètres au-delà du format final."),
    ("single", "Quel format envoyer à un imprimeur ?", None,
     ["Une capture d'écran", "Un PDF pour impression en haute résolution", "Un GIF", "Un lien de réseau social"], [1],
     "On suit aussi les consignes spécifiques de l'imprimeur."),
    ("multiple", "Que contient une charte graphique ?", None,
     ["Les règles d'usage du logo", "La palette de couleurs", "Les typographies", "Les salaires de l'équipe"], [0, 1, 2],
     "Styles d'images, éléments graphiques et exemples la complètent."),
    ("single", "Qu'est-ce qu'un bon logo ?", None,
     ["Très détaillé et coloré", "Simple, reconnaissable, lisible en petit et utilisable en une couleur", "Différent sur chaque support", "Uniquement en JPEG"], [1],
     "Il doit être conservé en format vectoriel."),
    ("single", "À quoi sert le kit de marque dans Canva ?", None,
     ["À payer moins cher", "À rendre logos, couleurs et polices disponibles en un clic pour tous", "À supprimer les modèles", "À traduire les designs"], [1],
     "Il aide toute une équipe à produire des visuels cohérents."),
    ("true_false", "Il est acceptable de déformer ou de recolorer librement le logo d'une organisation.", None,
     ["Vrai", "Faux"], [1],
     "Faux : la charte précise les versions et les usages autorisés du logo."),
]

QUIZ_M4 = [
    ("single", "Qu'est-ce qu'un wireframe ?", None,
     ["Une maquette finale en couleurs", "Une maquette simplifiée en niveaux de gris qui organise les contenus", "Un câble", "Un logo"], [1],
     "Il valide la structure avant le design détaillé."),
    ("single", "Que représente un cadre (frame) dans Figma ?", None,
     ["Une photo", "Un écran ou un conteneur", "Une police", "Un commentaire"], [1],
     "Les cadres peuvent être imbriqués."),
    ("single", "À quoi sert l'auto layout ?", None,
     ["À dessiner à main levée", "À organiser automatiquement les éléments avec des espacements définis", "À exporter en PDF", "À traduire l'interface"], [1],
     "Un bouton s'agrandit automatiquement si son texte s'allonge."),
    ("single", "Qu'est-ce qu'un composant ?", None,
     ["Un élément unique non réutilisable", "Un élément réutilisable dont les instances se mettent à jour ensemble", "Un fichier PDF", "Une couleur"], [1],
     "Les variantes regroupent ses différents états."),
    ("multiple", "Quelles sont des règles d'une bonne interface ?", None,
     ["La cohérence", "Une action principale claire par écran", "Des zones tactiles suffisantes", "Des textes très petits pour tout faire tenir"], [0, 1, 2],
     "L'accessibilité et les retours visuels comptent aussi."),
    ("single", "Pourquoi prévoir les états vide, chargement et erreur ?", None,
     ["Par décoration", "Pour que l'interface reste compréhensible dans toutes les situations", "Par obligation légale", "Pour allonger le projet"], [1],
     "Une maquette complète couvre aussi les cas particuliers."),
    ("single", "À quoi sert un prototype ?", None,
     ["À remplacer le développement", "À simuler l'application pour tester les parcours avant de développer", "À imprimer des affiches", "À créer des logos"], [1],
     "Les modifications coûtent encore peu à ce stade."),
    ("single", "Lors d'un test utilisateur, que faut-il faire ?", None,
     ["Aider la personne dès qu'elle hésite", "Observer sans orienter et la faire penser à voix haute", "Lui expliquer chaque bouton", "Tester uniquement avec son équipe"], [1],
     "C'est l'application qui est testée, pas la personne."),
    ("single", "Combien de testeurs suffisent souvent pour révéler les principaux problèmes ?", None,
     ["Un seul", "Environ cinq personnes représentatives", "Mille", "Aucun"], [1],
     "Quelques tests bien menés révèlent l'essentiel des difficultés."),
    ("true_false", "Un fichier Figma bien organisé et annoté facilite le travail des développeurs.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : pages et calques nommés, composants documentés et comportements annotés."),
]

QUIZ_M5 = [
    ("single", "Quel est le bon principe pour une diapositive ?", None,
     ["Le maximum de texte", "Une idée par diapositive avec un titre informatif", "Plusieurs graphiques 3D", "Aucun titre"], [1],
     "La présentation soutient l'orateur sans le remplacer."),
    ("single", "Quel type de graphique pour montrer une évolution dans le temps ?", None,
     ["Le camembert", "La courbe", "Le nuage de mots", "Aucun"], [1],
     "Les barres servent plutôt à comparer des valeurs."),
    ("single", "Comment mettre en valeur la donnée importante d'un graphique ?", None,
     ["Avec un effet 3D", "Avec une couleur d'accent, les autres données en gris", "En la supprimant", "Avec beaucoup de quadrillage"], [1],
     "Le titre énonce aussi la conclusion."),
    ("single", "Quel format pour publier un visuel sur les réseaux sociaux ?", None,
     ["PDF pour impression", "PNG ou JPG aux dimensions du format", "Fichier source Figma", "Document texte"], [1],
     "Le format d'export dépend toujours de l'usage."),
    ("multiple", "Que vérifier avant d'exporter un visuel ?", None,
     ["L'orthographe et les informations", "Les droits des images et polices", "Le contraste et les marges", "Le nombre d'abonnés"], [0, 1, 2],
     "Une relecture par une seconde personne évite les erreurs coûteuses."),
    ("single", "Pourquoi faire relire un visuel par une seconde personne ?", None,
     ["Par politesse", "Pour repérer les erreurs (date, lieu, orthographe) avant diffusion ou impression", "Par obligation légale", "Pour changer les couleurs"], [1],
     "Une erreur sur un document imprimé en grand nombre coûte cher."),
    ("single", "Comment partager une maquette pour validation ?", None,
     ["En envoyant le mot de passe", "Avec un lien en lecture seule et des commentaires centralisés", "Par capture d'écran floue", "En imprimant tout"], [1],
     "On définit aussi qui valide et avant quelle date."),
    ("single", "Lequel est un nom de fichier explicite ?", None,
     ["affiche_finale_FINAL2.pdf", "2027-06_Fete-des-jardins_Affiche-A3_v3_VALIDEE.pdf", "doc1.pdf", "nouveau.png"], [1],
     "Date, événement, support, version et statut évitent les confusions."),
    ("single", "Quel ratio d'écran utiliser le plus souvent pour une présentation projetée ?", None,
     ["4:3 obligatoirement", "16:9 le plus souvent", "1:1", "9:16"], [1],
     "On vérifie toutefois le format de l'écran utilisé."),
    ("true_false", "Il est utile de conserver les autorisations de droit à l'image avec les photos d'un événement.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : elles prouvent l'accord des personnes photographiées pour les réutilisations."),
]

MODULES = [
    {"position": 1, "title": "Les bases du design", "status": "published",
     "description": "Brief, composition, hiérarchie, contraste et équilibre.",
     "lessons": [
         ("design", "Qu'est-ce que le design graphique ?", "Brief, principes, outils, droits.", M1_L1, 20),
         ("composition", "Composition et hiérarchie", "Hiérarchie, grille, proximité, espace.", M1_L2, 25),
         ("contraste", "Contraste, équilibre et cohérence", "Contraste, accessibilité, point focal.", M1_L3, 25),
     ], "quiz": ("Quiz — Les bases du design", QUIZ_M1)},
    {"position": 2, "title": "Couleurs, typographie et images", "status": "published",
     "description": "Palettes, polices et visuels.",
     "lessons": [
         ("couleurs", "Les couleurs", "Harmonies, palette, accessibilité.", M2_L1, 25),
         ("typographie", "La typographie", "Familles, combinaisons, lisibilité.", M2_L2, 25),
         ("images", "Images, icônes et illustrations", "Sources, droits, résolution, formats.", M2_L3, 25),
     ], "quiz": ("Quiz — Couleurs, typographie et images", QUIZ_M2)},
    {"position": 3, "title": "Créer avec Canva", "status": "published",
     "description": "Prise en main, formats et charte graphique.",
     "lessons": [
         ("canva", "Prendre en main Canva", "Interface, modèles, fonctions.", M3_L1, 20),
         ("formats", "Réseaux sociaux et impression", "Formats, zones de sécurité, fonds perdus.", M3_L2, 25),
         ("charte", "Charte graphique et kit de marque", "Logo, règles, modèles.", M3_L3, 25),
     ], "quiz": ("Quiz — Créer avec Canva", QUIZ_M3)},
    {"position": 4, "title": "Maquetter avec Figma", "status": "published",
     "description": "Wireframes, composants, prototypes et tests.",
     "lessons": [
         ("figma", "Découvrir Figma", "Étapes, interface, cadres, wireframes.", M4_L1, 25),
         ("maquettes", "Concevoir des maquettes", "Auto layout, composants, design system.", M4_L2, 25),
         ("prototype", "Prototyper et tester", "Prototype, tests, transmission.", M4_L3, 25),
     ], "quiz": ("Quiz — Maquetter avec Figma", QUIZ_M4)},
    {"position": 5, "title": "Finaliser ses projets", "status": "published",
     "description": "Présentations, export, organisation et mini-projet.",
     "lessons": [
         ("presentations", "Concevoir une présentation", "Structure, graphiques, modèles.", M5_L1, 20),
         ("export", "Exporter et organiser", "Formats, check-list, fichiers.", M5_L2, 20),
         ("mini-projet", "Mini-projet : une campagne visuelle", "Affiche, déclinaisons, maquette.", M5_L3, 40),
     ], "quiz": ("Quiz — Finaliser ses projets", QUIZ_M5)},
]
