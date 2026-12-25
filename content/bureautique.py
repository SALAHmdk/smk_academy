"""Contenu de la formation « Word, PowerPoint et Google Workspace » (SMK Academy).

Formation gratuite. Fil rouge : Nadia, assistante administrative dans un cabinet d'architectes de
douze personnes, qui produit rapports, présentations et documents partagés.
Les menus cités sont ceux des versions récentes de Microsoft 365 et de Google Workspace ; leur
emplacement peut légèrement varier selon la version.
`scripts/build_seed.py --content bureautique --json` produit content/build/bureautique.json.
"""

COURSE = {
    "slug": "bureautique",
    "title": "Word, PowerPoint et Google Workspace",
    "subtitle": "Les outils du quotidien, maîtrisés.",
    "description": (
        "Produisez des documents propres, des présentations claires et travaillez à plusieurs en ligne. "
        "Styles et documents longs dans Word, conception et présentation avec PowerPoint, collaboration "
        "avec Google Docs, Sheets et Drive, et organisation de vos fichiers et emails. Vous suivez Nadia, "
        "assistante dans un cabinet d'architectes. Chaque leçon propose des exercices corrigés et chaque "
        "module se termine par un quiz noté sur 20."
    ),
    "category": "Bureautique et IA au travail",
    "category_slug": "bureautique-ia",
    "topic": "Bureautique",
    "cover_label": "Office",
    "level": "debutant",
    "duration_minutes": 300,
    "objectives": [
        "Mettre en forme un document avec les styles",
        "Produire un document long : table des matières, sections, publipostage",
        "Concevoir et présenter un diaporama clair",
        "Collaborer en ligne avec Google Docs, Sheets et Drive",
        "Organiser ses fichiers, ses emails et gagner du temps avec les raccourcis",
    ],
    "prerequisites": ["Savoir utiliser un ordinateur et un navigateur"],
    "status": "published",
    "is_premium": False,
    "position": 71,
}

M1_L1 = r"""
## Le texte d'abord, la forme ensuite

Le réflexe des débutants : mettre en forme en même temps qu'ils écrivent, en changeant la police et la taille à la main pour chaque titre. Résultat : des titres incohérents et des heures perdues à chaque modification. La méthode professionnelle consiste à **écrire d'abord** puis à **appliquer des styles**.

Nadia doit produire le compte rendu de chantier d'une maison individuelle. Elle commence par taper le texte brut, sans se soucier de l'apparence.

## Les bases de la saisie

- La touche **Entrée** crée un nouveau **paragraphe** ; on ne l'utilise pas pour faire des espaces entre les paragraphes (c'est le rôle de l'espacement, réglé dans le style).
- **Maj + Entrée** crée un saut de ligne sans nouveau paragraphe.
- **Ctrl + Entrée** insère un **saut de page** : on n'enchaîne jamais des dizaines d'Entrée pour passer à la page suivante.
- La touche **Tab** ou les **retraits** décalent le texte ; on n'aligne pas avec des espaces.

Afficher les **marques de mise en forme** (bouton ¶ dans l'onglet Accueil) montre les espaces, tabulations et sauts : c'est l'outil idéal pour comprendre pourquoi un document « se décale ».

## La mise en forme des caractères et des paragraphes

| Niveau | Exemples |
|---|---|
| Caractères | Police, taille, gras, italique, couleur |
| Paragraphes | Alignement, retraits, interligne, espacement avant et après |

Pour un document professionnel lisible : une police sobre (Calibri, Arial, Aptos…), une taille de 11 ou 12 points pour le corps du texte, un interligne de 1,15 environ, un texte **aligné à gauche** ou justifié avec la césure activée, et de l'**espace après les paragraphes** plutôt que des lignes vides.

## Copier, coller et reproduire

- **Ctrl + C**, **Ctrl + X**, **Ctrl + V** : copier, couper, coller.
- Pour coller un texte venant d'un site web sans sa mise en forme, utilisez l'option de collage **Conserver uniquement le texte** (dans Google Docs : **Ctrl + Maj + V**).
- Le **pinceau** (Reproduire la mise en forme) copie l'apparence d'un texte vers un autre.
- **Ctrl + Z** annule, **Ctrl + Y** rétablit.

## Enregistrer et nommer

Un fichier bien nommé se retrouve facilement : `2026-03-12_CR-chantier_Maison-Duval_v2.docx`. La date au format année-mois-jour permet un tri chronologique automatique. **Ctrl + S** enregistre ; activez l'enregistrement automatique si votre fichier est stocké en ligne.

## À retenir

- Écrire d'abord, mettre en forme ensuite avec des styles.
- Entrée pour un paragraphe, Ctrl + Entrée pour un saut de page, jamais d'espaces pour aligner.
- Les marques de mise en forme expliquent les décalages.
- Coller sans mise en forme, reproduire avec le pinceau, nommer les fichiers avec une date inversée.

## Exercices

### Exercice 1 — Corriger les mauvaises habitudes

Le document d'un collègue contient : des titres mis en gras et en taille 16 à la main, des lignes vides entre chaque paragraphe, quinze appuis sur Entrée pour passer à la page suivante, et des espaces pour centrer le titre. Proposez la bonne pratique pour chaque point.

```solution-text
Titres : appliquer les styles Titre 1 et Titre 2. Lignes vides : supprimer et régler l'espacement après
les paragraphes dans le style Normal. Passage de page : un saut de page (Ctrl + Entrée). Centrage : utiliser
l'alignement centré du paragraphe. Les marques de mise en forme (¶) permettent de repérer ces problèmes.
```
"""

M1_L2 = r"""
## Pourquoi les styles changent tout

Un **style** est un ensemble de réglages (police, taille, couleur, espacements) enregistré sous un nom : Normal, Titre 1, Titre 2, Citation… En appliquant le style **Titre 1** à tous les titres principaux, Nadia obtient :

- une **cohérence** parfaite, sans effort ;
- une **modification globale** : changer la couleur du style Titre 1 modifie tous les titres d'un coup ;
- une **table des matières automatique** (module 2) ;
- un **volet de navigation** qui permet de sauter d'une partie à l'autre ;
- un document **accessible** : les lecteurs d'écran utilisés par les personnes aveugles s'appuient sur les titres.

## Appliquer et modifier un style

Dans Word, la galerie des styles se trouve dans l'onglet **Accueil**. On place le curseur dans le paragraphe et on clique sur le style voulu. Pour le modifier : clic droit sur le style, puis **Modifier**, ou mettre un titre en forme à la main puis clic droit sur le style et **Mettre à jour pour correspondre à la sélection**.

```text
Style Normal  : Aptos 11 pt, interligne 1,15, espace après 8 pt
Style Titre 1 : Aptos 16 pt, gras, bleu foncé, espace avant 18 pt, après 6 pt
Style Titre 2 : Aptos 13 pt, gras, bleu foncé, espace avant 12 pt, après 4 pt
```

## La hiérarchie des titres

Les titres forment un **plan** : Titre 1 pour les grandes parties, Titre 2 pour les sous-parties, Titre 3 pour un niveau plus fin. On ne saute pas de niveau (pas de Titre 3 directement sous un Titre 1). Le **volet de navigation** (onglet Affichage) montre ce plan et permet même de déplacer une partie entière par glisser-déposer.

## Les listes

Les listes à **puces** (éléments sans ordre) et **numérotées** (étapes, classement) s'appliquent en un clic. Pour un sous-niveau, appuyez sur **Tab** en début d'élément ; **Maj + Tab** pour remonter. On évite de taper « 1. » à la main : la numérotation automatique se met à jour si l'on insère un élément.

## Les thèmes

Un **thème** (onglet Création) définit en une fois les couleurs et polices de tout le document. Un cabinet peut créer un thème à ses couleurs pour que tous les documents aient la même identité.

## Les modèles

Un **modèle** (fichier .dotx) contient les styles, le logo, l'en-tête et la mise en page de l'entreprise. Nadia crée un modèle « Compte rendu de chantier » : chaque nouveau compte rendu part de ce modèle, déjà conforme, et elle n'a plus qu'à écrire.

## À retenir

- Un style regroupe des réglages sous un nom ; le modifier change tous les textes qui l'utilisent.
- Les styles de titres créent le plan, la navigation, la table des matières et l'accessibilité.
- On respecte la hiérarchie des titres et on utilise les listes automatiques.
- Thèmes et modèles donnent une identité commune à tous les documents.

## Exercices

### Exercice 1 — Plan avec styles

Le compte rendu de chantier contient : « Avancement des travaux », « Gros œuvre », « Charpente », « Points à traiter », « Réserves de l'entreprise X », « Prochaine réunion ». Attribuez un style de titre à chaque élément.

```solution-text
Titre 1 : Avancement des travaux ; Points à traiter ; Prochaine réunion.
Titre 2 : Gros œuvre et Charpente (sous Avancement des travaux) ; Réserves de l'entreprise X (sous Points
à traiter). Le volet de navigation affichera ce plan et la table des matières pourra être générée.
```
"""

M1_L3 = r"""
## La mise en page

La **mise en page** (onglet Mise en page) règle le cadre du document :

- **Marges** : 2 à 2,5 cm conviennent à la plupart des documents ;
- **Orientation** : portrait (vertical) ou paysage (horizontal) ;
- **Taille** du papier : A4 en France ;
- **Colonnes** : pour une lettre d'information.

## Les en-têtes et pieds de page

L'**en-tête** et le **pied de page** se répètent sur chaque page. Nadia y place le logo du cabinet, le nom du projet et les **numéros de page** (Insertion, Numéro de page). On les modifie en double-cliquant dans la zone haute ou basse de la page. L'option **Première page différente** permet une page de garde sans numéro.

## Les tableaux

Un tableau organise des informations en lignes et colonnes (Insertion, Tableau). Bonnes pratiques :

- une **ligne d'en-tête** distincte, répétée sur chaque page si le tableau est long (Propriétés du tableau, Répéter en tant que ligne d'en-tête) ;
- un style de tableau sobre ;
- pas de cellules fusionnées inutiles, qui compliquent la lecture et l'accessibilité ;
- on n'utilise pas un tableau pour aligner du texte de mise en page : on utilise les retraits ou les tabulations.

```text
| Lot           | Entreprise      | Avancement | Remarque                |
| Gros œuvre    | Bâti Nord       | 100 %      | Réception le 10/03      |
| Charpente     | Bois & Toit     | 60 %       | Retard livraison bois   |
```

## Les images

On insère une image par Insertion, Images. Pour la positionner, l'option d'**habillage** définit comment le texte s'enroule autour (aligné sur le texte, carré, haut et bas). Pour un document professionnel :

- compresser les images lourdes (Format de l'image, Compresser) pour garder un fichier léger ;
- ajouter un **texte de remplacement** (clic droit, Afficher le texte de remplacement) qui décrit l'image pour les personnes malvoyantes ;
- ajouter une **légende** (Références, Insérer une légende) pour les figures numérotées.

## Vérifier avant d'envoyer

1. La **vérification orthographique** (F7 ou onglet Révision) : elle ne remplace pas une relecture.
2. L'**aperçu avant impression** (Ctrl + P) pour voir le rendu réel des pages.
3. Le **vérificateur d'accessibilité** (Révision, Vérifier l'accessibilité).
4. L'**export en PDF** (Fichier, Enregistrer sous, PDF) pour un document qui ne doit plus être modifié et s'affichera partout à l'identique.

## À retenir

- Marges, orientation et taille se règlent dans la mise en page.
- En-têtes et pieds de page portent logo, titre et numéros de page.
- Tableaux sobres avec ligne d'en-tête répétée ; images compressées avec texte de remplacement.
- Orthographe, aperçu, accessibilité et export PDF avant l'envoi.

## Exercices

### Exercice 1 — Préparer un document à l'envoi

Nadia doit envoyer à un client un compte rendu de 8 pages, avec 6 photos de chantier très lourdes. Listez les étapes avant l'envoi.

```solution-text
1. Compresser les photos pour alléger le fichier et leur ajouter un texte de remplacement.
2. Vérifier l'en-tête (logo, projet) et les numéros de page, page de garde sans numéro.
3. Lancer la vérification orthographique puis relire.
4. Contrôler l'aperçu avant impression et le vérificateur d'accessibilité.
5. Exporter en PDF avec un nom clair (date inversée, projet, version) et envoyer le PDF.
```
"""

M2_L1 = r"""
## La table des matières automatique

Grâce aux styles de titres, Word construit une **table des matières** en deux clics : onglet **Références**, **Table des matières**. Elle reprend les titres et leurs numéros de page, avec des liens cliquables.

Quand le document change, on ne retape rien : clic droit sur la table, **Mettre à jour les champs**, puis **Mettre à jour toute la table**. Si un titre n'apparaît pas, c'est presque toujours qu'il a été mis en forme à la main au lieu de recevoir un style de titre.

## Les sections

Une **section** est une partie du document qui peut avoir sa propre mise en page. On l'insère par Mise en page, **Sauts**, Saut de section (page suivante). Elle permet :

- une page en **paysage** au milieu d'un document en portrait (pour un grand tableau ou un plan) ;
- des **en-têtes différents** selon les parties (option « Lier au précédent » à désactiver) ;
- une **numérotation** qui recommence ou change de format (i, ii, iii pour l'introduction, puis 1, 2, 3).

## Les notes et références

- **Notes de bas de page** (Références, Insérer une note de bas de page) : pour une précision ou une source, numérotées automatiquement.
- **Renvois** (Insertion, Renvoi) : « voir la figure 3 page 12 », mis à jour automatiquement si la figure change de place.
- **Bibliographie** : Word peut gérer des sources et générer une bibliographie selon une norme.

## La page de garde

Une page de garde présente le titre, le sous-titre, la date, l'auteur et le logo. Word propose des modèles (Insertion, Page de garde), ou l'on crée la sienne dans le modèle de l'entreprise.

## Naviguer dans un long document

- **Ctrl + F** ouvre la recherche et le volet de navigation.
- **Ctrl + H** ouvre Rechercher et remplacer : remplacer « M. Durand » par « Mme Durand » dans tout le document en une fois.
- **Ctrl + Début** et **Ctrl + Fin** vont au début et à la fin du document.
- Le **mode Plan** (onglet Affichage) permet de réorganiser les parties.

## À retenir

- La table des matières s'appuie sur les styles de titres et se met à jour en un clic.
- Les sections permettent une page en paysage, des en-têtes et une numérotation différents.
- Notes de bas de page et renvois se mettent à jour automatiquement.
- Ctrl + F, Ctrl + H et le mode Plan facilitent la navigation dans un long document.

## Exercices

### Exercice 1 — Diagnostiquer une table des matières

Dans le rapport de Nadia, la partie « Budget prévisionnel » n'apparaît pas dans la table des matières, et la page 14 (un grand tableau) doit être en paysage alors que le reste est en portrait. Que fait-elle ?

```solution-text
1. Le titre « Budget prévisionnel » a probablement été mis en forme à la main : elle lui applique le style
   Titre 1, puis met à jour toute la table des matières.
2. Pour la page 14, elle insère un saut de section (page suivante) avant et après le tableau, puis passe
   uniquement cette section en orientation paysage.
```
"""

M2_L2 = r"""
## Le publipostage

Le **publipostage** produit automatiquement des documents personnalisés à partir d'un modèle et d'une liste de données : lettres, invitations, étiquettes, attestations. Nadia doit inviter 80 clients à l'inauguration des nouveaux locaux du cabinet.

## Les deux éléments

1. **La source de données** : un tableau (Excel ou Google Sheets) avec une ligne par destinataire et une colonne par information.

```text
| Civilité | Prénom | Nom     | Adresse            | Code postal | Ville  |
| Mme      | Claire | Duval   | 12 rue des Arts    | 59000       | Lille  |
| M.       | Paul   | Martin  | 3 place du Marché  | 59800       | Lille  |
```

2. **Le document principal** : la lettre type, avec des **champs de fusion** à la place des informations variables.

```text
« Civilité » « Prénom » « Nom »
« Adresse »
« Code postal » « Ville »

Chère cliente, cher client,
Nous avons le plaisir de vous inviter à l'inauguration de nos nouveaux locaux…
```

## Les étapes dans Word

Onglet **Publipostage** :

1. **Démarrer la fusion et le publipostage** : choisir le type (lettres, étiquettes, enveloppes, messages électroniques).
2. **Sélection des destinataires** : choisir le fichier de données ; on peut filtrer (par exemple, uniquement les clients de Lille).
3. **Insérer un champ de fusion** à chaque endroit voulu.
4. **Aperçu des résultats** pour vérifier plusieurs destinataires.
5. **Terminer et fusionner** : imprimer, créer un document avec toutes les lettres, ou envoyer par email.

## Les pièges fréquents

- Une source de données **mal structurée** (cellules fusionnées, lignes vides, titres sur plusieurs lignes) : la première ligne doit contenir les noms de colonnes, une ligne par personne.
- Des **formats** de nombres ou de dates qui changent à la fusion (un code postal qui perd son zéro initial : le stocker au format texte).
- Des formules d'appel non adaptées : on peut utiliser une règle **Si… Alors… Sinon** (« Chère » si Mme, « Cher » sinon).

## Respecter les données personnelles

Une liste de clients contient des données personnelles soumises au **RGPD**. On ne l'utilise que pour les finalités prévues, on la stocke dans un espace sécurisé, et on ne la transmet pas à des tiers sans base légale. Pour un envoi d'emails commerciaux, les règles de consentement s'appliquent.

## À retenir

- Le publipostage combine une source de données et un document principal avec des champs de fusion.
- Étapes : démarrer, sélectionner les destinataires, insérer les champs, aperçu, terminer.
- La source doit être bien structurée ; attention aux formats et aux formules d'appel.
- Les listes de contacts sont des données personnelles soumises au RGPD.

## Exercices

### Exercice 1 — Préparer une source de données

Le fichier de clients de Nadia contient une ligne de titre « Liste clients 2026 » au-dessus des noms de colonnes, des lignes vides entre les villes et des codes postaux comme 06000 affichés 6000. Que corrige-t-elle avant le publipostage ?

```solution-text
Elle supprime la ligne de titre pour que la première ligne contienne les noms de colonnes, supprime les
lignes vides, et met la colonne des codes postaux au format texte (en ressaisissant les zéros initiaux).
Elle vérifie qu'il y a une seule ligne par destinataire et une colonne par information.
```
"""

M2_L3 = r"""
## Relire et commenter à plusieurs

Un document professionnel passe souvent par plusieurs relecteurs. Word offre deux outils complémentaires dans l'onglet **Révision**.

## Les commentaires

Un **commentaire** (Nouveau commentaire, ou **Ctrl + Alt + M**) pose une question ou fait une suggestion sans modifier le texte : « Peux-tu vérifier la date de livraison du bois ? ». On peut y **répondre**, mentionner une personne avec @ pour la prévenir, puis le **résoudre** une fois traité.

## Le suivi des modifications

Le **suivi des modifications** enregistre chaque ajout, suppression ou changement de mise en forme, avec le nom de l'auteur. Les ajouts apparaissent soulignés en couleur, les suppressions barrées ou en marge.

1. Activer **Suivi des modifications** avant de relire.
2. Le relecteur modifie normalement : tout est tracé.
3. L'auteur parcourt les modifications et clique sur **Accepter** ou **Refuser** pour chacune.
4. Avant l'envoi final, vérifier qu'**aucune modification ni commentaire** ne reste dans le document.

Le mode d'affichage **Toutes les marques** montre tout ; **Aucune marque** montre le résultat final si tout était accepté.

## Le piège de la version finale

Envoyer à un client un document contenant encore des modifications suivies ou des commentaires internes (« ce client paie toujours en retard… ») est une erreur fréquente et parfois grave. Avant l'envoi :

- accepter ou refuser toutes les modifications ;
- supprimer tous les commentaires ;
- utiliser l'**inspecteur de document** (Fichier, Informations, Vérifier l'absence de problèmes) qui détecte commentaires, modifications et métadonnées cachées ;
- exporter en **PDF**.

## Comparer deux versions

Si un relecteur a modifié le document sans activer le suivi, la fonction **Comparer** (Révision, Comparer) affiche toutes les différences entre deux versions comme des modifications suivies.

## Travailler en ligne

Avec un document stocké sur OneDrive ou SharePoint, plusieurs personnes peuvent écrire **en même temps**, et l'**historique des versions** permet de revenir à un état antérieur. C'est la même logique que Google Docs (module 4), qui évite l'enfer des fichiers « rapport_final_v3_corrigé_DEF.docx » envoyés par email.

## À retenir

- Les commentaires posent des questions sans modifier le texte ; on les résout une fois traités.
- Le suivi des modifications trace les changements, que l'auteur accepte ou refuse.
- Avant l'envoi : plus aucune modification ni commentaire, inspecteur de document, PDF.
- Comparer retrouve les différences ; l'édition en ligne évite les versions multiples.

## Exercices

### Exercice 1 — Finaliser un document relu

Le rapport de Nadia revient de chez deux relecteurs avec 25 modifications suivies et 8 commentaires, dont un commentaire interne sur les retards de paiement du client. Quelles sont les étapes avant de l'envoyer au client ?

```solution-text
1. Parcourir les 25 modifications et accepter ou refuser chacune.
2. Traiter les 8 commentaires, puis tous les supprimer (en particulier le commentaire interne).
3. Afficher « Aucune marque » pour relire la version finale.
4. Lancer l'inspecteur de document pour détecter tout élément caché.
5. Exporter en PDF et envoyer le PDF.
```
"""

M3_L1 = r"""
## Une présentation n'est pas un document

Une **présentation** accompagne une prise de parole : elle aide le public à comprendre et à retenir. Le piège le plus courant consiste à copier un document dans des diapositives, avec des paragraphes entiers que l'orateur lit. Le public lit plus vite que l'orateur ne parle, et décroche.

Nadia prépare la présentation du projet de rénovation d'une école pour la mairie : 15 minutes, devant des élus.

## Construire le message avant les diapositives

Avant d'ouvrir PowerPoint, Nadia répond à trois questions :

1. **Qui** est le public et que sait-il déjà ? (des élus, non spécialistes du bâtiment)
2. **Quel est le message principal** en une phrase ? (« La rénovation réduit de 40 % la facture d'énergie de l'école pour un coût maîtrisé »)
3. **Qu'attend-on** du public à la fin ? (valider le budget en conseil municipal)

Puis elle écrit le **plan** sur papier ou en mode Plan : une idée par diapositive.

```text
1. Titre
2. L'école aujourd'hui : un bâtiment énergivore
3. Notre proposition en trois axes
4. Isolation et fenêtres
5. Chauffage et ventilation
6. Résultats attendus : -40 % d'énergie
7. Budget et calendrier
8. Ce que nous vous demandons aujourd'hui
```

## Une idée par diapositive

Chaque diapositive porte **un message**, idéalement formulé dans le titre lui-même :

| Titre faible | Titre-message |
|---|---|
| « Consommation » | « L'école consomme deux fois plus que la moyenne » |
| « Budget » | « Un budget de 850 000 € financé à 60 % par des aides » |

Le public comprend l'idée même s'il ne lit que les titres.

## Peu de texte, plus de visuels

- Quelques mots-clés plutôt que des phrases (une règle souvent citée : pas plus de six lignes).
- Une **image**, un **schéma** ou un **graphique** remplace souvent un paragraphe.
- Les détails vont dans les **notes du présentateur** ou dans un document remis après la présentation.

## Le mode Plan et les dispositions

Dans PowerPoint, les **dispositions** (Accueil, Disposition) proposent des structures prêtes : titre, titre et contenu, deux contenus, comparaison. Utiliser les zones prévues plutôt que des zones de texte ajoutées à la main garantit la cohérence et permet au mode Plan et aux outils d'accessibilité de fonctionner.

## À retenir

- Une présentation accompagne une prise de parole ; ce n'est pas un document à lire.
- Définir le public, le message principal et l'action attendue avant d'ouvrir le logiciel.
- Une idée par diapositive, exprimée dans un titre-message.
- Peu de texte, des visuels, les détails dans les notes ; utiliser les dispositions.

## Exercices

### Exercice 1 — Réécrire des titres

Transformez ces titres en titres-messages pour la présentation de la rénovation : (a) « Calendrier » ; (b) « Aides financières » ; (c) « Confort des élèves ».

```solution-text
(a) « Des travaux en deux étés, sans fermeture de l'école »
(b) « 60 % du coût couvert par l'État et la région »
(c) « Des classes à 20 °C l'hiver et moins de chaleur en juin »
Chaque titre exprime l'idée que le public doit retenir.
```
"""

M3_L2 = r"""
## La cohérence visuelle

Une présentation professionnelle est **cohérente** : mêmes couleurs, mêmes polices, mêmes positions d'une diapositive à l'autre. L'outil pour cela : le **masque des diapositives** (Affichage, Masque des diapositives). Ce qu'on y règle (logo, polices, couleurs, positions des titres) s'applique à toutes les diapositives.

Le cabinet de Nadia dispose d'un **modèle** PowerPoint à ses couleurs : chaque présentation part de ce modèle.

## Les règles de mise en page

- **Contraste** suffisant entre texte et fond (texte sombre sur fond clair, ou l'inverse).
- **Taille** de texte lisible au fond de la salle : 24 points minimum pour le texte, plus pour les titres.
- **Alignement** : les éléments sont alignés entre eux (les guides intelligents de PowerPoint aident).
- **Espace** : ne pas remplir chaque centimètre ; l'espace vide met en valeur l'essentiel.
- **Deux polices** au maximum, **trois ou quatre couleurs** au maximum.

## Les images

- Des images **nettes**, en bonne résolution, et **libres de droits** ou dont on détient les droits (photos du cabinet, banques d'images avec licence, images sous licence libre en respectant ses conditions).
- Pas d'image étirée ou déformée : on redimensionne depuis un coin en gardant les proportions.
- Une grande image plein écran avec un titre court est souvent plus marquante que plusieurs petites images.

## Les graphiques

Un graphique doit être **lisible en quelques secondes** :

| Pour montrer… | Utiliser |
|---|---|
| Une évolution dans le temps | Courbe |
| Une comparaison entre catégories | Barres |
| Une répartition (peu de parts) | Barres empilées ou secteurs (5 parts maximum) |

On supprime le superflu (quadrillage dense, effets 3D, légendes inutiles), on met en valeur la donnée clé (une couleur vive pour l'école, du gris pour la moyenne) et on écrit le message dans le titre.

## SmartArt et icônes

Les **SmartArt** (Insertion, SmartArt) transforment une liste en schéma (processus, cycle, hiérarchie). Les **icônes** (Insertion, Icônes) illustrent simplement une idée. À utiliser avec modération et de manière cohérente.

## Animations et transitions

Les animations doivent **servir le propos** : faire apparaître les éléments au fur et à mesure du discours, par exemple. Les effets spectaculaires (rotations, rebonds, sons) distraient. Une transition sobre et identique pour toutes les diapositives suffit.

## À retenir

- Le masque des diapositives et le modèle de l'entreprise garantissent la cohérence.
- Contraste, taille lisible, alignement, espace, peu de polices et de couleurs.
- Images nettes et utilisables légalement ; graphiques simples avec la donnée clé mise en valeur.
- SmartArt, icônes et animations avec sobriété, au service du message.

## Exercices

### Exercice 1 — Améliorer une diapositive

Une diapositive contient un titre « Consommation », un graphique en secteurs 3D à 9 parts, un fond photo chargé et un texte de 12 lignes en taille 14. Proposez quatre améliorations.

```solution-text
1. Titre-message : « L'école consomme deux fois plus que la moyenne ».
2. Remplacer le secteur 3D à 9 parts par un graphique en barres simple comparant l'école à la moyenne,
   avec l'école en couleur vive et la moyenne en gris.
3. Fond uni ou très clair pour le contraste.
4. Réduire le texte à deux ou trois mots-clés en 24 points minimum ; le détail passe dans les notes.
```
"""

M3_L3 = r"""
## Préparer la présentation orale

Une bonne présentation se **répète**. Nadia répète à voix haute au moins deux fois, chronomètre en main : 15 minutes pour 8 diapositives, soit environ deux minutes par diapositive.

## Les notes du présentateur

Sous chaque diapositive, la zone de **notes** contient ce que l'orateur veut dire : chiffres précis, exemples, transitions. Pendant la présentation, le **mode Présentateur** affiche à l'orateur ses notes, la diapositive suivante et un chronomètre, tandis que le public ne voit que la diapositive.

## Les commandes utiles

| Action | Raccourci |
|---|---|
| Lancer le diaporama depuis le début | F5 |
| Lancer depuis la diapositive en cours | Maj + F5 |
| Diapositive suivante / précédente | Flèches, Espace, Page suivante |
| Aller à une diapositive précise | Taper son numéro puis Entrée |
| Écran noir (capter l'attention) | B |
| Quitter le diaporama | Échap |

L'écran noir (touche B) est très utile pour répondre à une question sans que la diapositive distraie le public.

## Pendant la présentation

- **Commencer fort** : une question, un chiffre marquant (« Cette école dépense chaque année l'équivalent du salaire de deux enseignants en chauffage »).
- **Regarder le public**, pas l'écran.
- **Parler** au lieu de lire : les diapositives soutiennent le discours.
- **Annoncer le plan** au début et faire des transitions entre les parties.
- **Conclure** par le message principal et l'action attendue.

## La présentation à distance

En visioconférence : partager uniquement la fenêtre du diaporama, tester le partage avant, avoir ses notes sur un second écran si possible, et regarder la caméra. Prévoir une version **PDF** de secours si le partage échoue.

## Après la présentation

Les diapositives, conçues pour accompagner l'oral, sont souvent trop pauvres pour être lues seules. Nadia envoie aux élus un **document de synthèse** de deux pages (ou une version des diapositives avec les notes) plutôt que les diapositives brutes.

## L'accessibilité

Le **vérificateur d'accessibilité** (Révision) signale les images sans texte de remplacement, les contrastes insuffisants et l'ordre de lecture incorrect. Des **sous-titres** en direct peuvent être activés pendant le diaporama dans les versions récentes de PowerPoint.

## À retenir

- Répéter à voix haute, chronomètre en main.
- Les notes et le mode Présentateur aident l'orateur ; F5, Maj + F5, B et Échap sont essentiels.
- Commencer fort, regarder le public, parler sans lire, conclure par l'action attendue.
- Prévoir un PDF de secours, envoyer une synthèse après, vérifier l'accessibilité.

## Exercices

### Exercice 1 — Préparer l'oral

Nadia dispose de 10 minutes pour présenter 6 diapositives à un client en visioconférence. Listez cinq préparations.

```solution-text
1. Répéter deux fois à voix haute avec un chronomètre (environ 1 minute 30 par diapositive).
2. Rédiger les notes du présentateur avec les chiffres clés et les transitions.
3. Tester le partage de la fenêtre du diaporama et le mode Présentateur avant la réunion.
4. Préparer une phrase d'ouverture marquante et une conclusion avec l'action attendue.
5. Avoir un PDF de secours et préparer la synthèse à envoyer après la réunion.
```
"""

M4_L1 = r"""
## Google Workspace en bref

**Google Workspace** regroupe des outils en ligne : Gmail, Agenda, **Drive** (stockage), **Docs** (traitement de texte), **Sheets** (tableur), **Slides** (présentations), Meet (visioconférence), Forms (questionnaires). Tout fonctionne dans le navigateur, sans installation, et les documents s'enregistrent automatiquement.

Le cabinet de Nadia utilise Google Workspace pour travailler avec ses partenaires (bureaux d'études, entreprises) : chacun accède aux mêmes documents, à jour.

## Google Docs, l'essentiel

Docs reprend les principes de Word :

- les **styles** (menu déroulant « Texte normal », « Titre 1 »…) ;
- le **plan du document** (Affichage, Afficher le plan) généré à partir des titres ;
- la **table des matières** (Insertion, Table des matières) ;
- les en-têtes, pieds de page et numéros de page (Insertion).

La différence majeure : la **collaboration en temps réel**. Plusieurs personnes écrivent simultanément ; on voit leur curseur et leur nom.

## Les trois modes d'édition

En haut à droite, Docs propose :

| Mode | Usage |
|---|---|
| **Modification** | Écrire directement |
| **Suggestion** | Proposer des modifications, que l'auteur accepte ou refuse (équivalent du suivi des modifications) |
| **Lecture** | Consulter sans risque de modifier |

Nadia demande à ses relecteurs de travailler en mode **Suggestion**.

## Commentaires et attributions

Un **commentaire** (Ctrl + Alt + M) peut mentionner une personne avec **+** ou **@** suivi de son adresse : elle reçoit un email. En cochant **Attribuer à**, le commentaire devient une **tâche** pour cette personne. Une fois traité, on le **résout**.

## L'historique des versions

Fichier, **Historique des versions** affiche toutes les versions successives, qui a modifié quoi et quand. On peut **nommer une version** (« Version envoyée au client le 12/03 ») et **restaurer** une version antérieure. Fini les fichiers « v3_final_DEF ».

## Compatibilité avec Word

Docs ouvre et modifie des fichiers Word, et exporte en .docx ou en PDF (Fichier, Télécharger). Les mises en forme complexes peuvent légèrement changer à la conversion : vérifiez le rendu avant d'envoyer.

## À retenir

- Google Workspace regroupe Drive, Docs, Sheets, Slides, Gmail, Agenda et Meet, en ligne.
- Docs reprend styles, plan et table des matières, avec la collaboration en temps réel.
- Modes Modification, Suggestion et Lecture ; commentaires avec mentions et attributions.
- L'historique des versions permet de nommer et restaurer des versions.

## Exercices

### Exercice 1 — Organiser une relecture

Nadia veut faire relire un dossier de candidature par deux architectes et un partenaire extérieur, sans perdre le texte d'origine. Comment organise-t-elle la relecture dans Google Docs ?

```solution-text
Elle nomme d'abord la version actuelle dans l'historique (« Avant relecture »). Elle partage le document
avec les trois personnes en droit « Commentateur » (ou « Éditeur » en leur demandant le mode Suggestion).
Les relecteurs proposent leurs modifications en mode Suggestion et posent leurs questions en commentaires,
en attribuant les tâches si besoin. Nadia accepte ou refuse chaque suggestion et résout les commentaires.
```
"""

M4_L2 = r"""
## Google Sheets, le tableur en ligne

**Google Sheets** fonctionne comme Excel : des cellules organisées en lignes (1, 2, 3…) et colonnes (A, B, C…), des formules et des graphiques. Son atout : plusieurs personnes remplissent le même tableau en même temps.

Nadia crée un tableau de suivi des chantiers partagé avec les architectes.

## Les bases

```text
| A          | B           | C         | D        | E          |
| Chantier   | Responsable | Budget    | Dépensé  | Reste      |
| Maison Duval | Karim     | 180 000   | 120 000  | =C2-D2     |
| École Jaurès | Sophie    | 850 000   | 310 000  | =C3-D3     |
```

- Une formule commence par **=** : `=C2-D2` calcule le reste.
- On recopie une formule en tirant la **poignée** en bas à droite de la cellule : les références s'adaptent (C3-D3, C4-D4…).
- Les fonctions usuelles : `=SOMME(C2:C10)`, `=MOYENNE(D2:D10)`, `=MAX()`, `=MIN()`, `=NB()`.

## Rendre un tableau lisible et fiable

- **Figer la première ligne** (Affichage, Figer, 1 ligne) pour garder les titres visibles en faisant défiler.
- **Mettre en forme les nombres** (Format, Nombre, Devise) pour afficher 180 000 €.
- **Filtrer** (Données, Créer un filtre) pour n'afficher que les chantiers de Karim.
- La **mise en forme conditionnelle** (Format, Mise en forme conditionnelle) colore automatiquement en rouge les chantiers dont le reste est négatif.
- La **validation des données** (Données, Validation des données) impose une liste déroulante (« En cours », « Terminé », « Suspendu ») pour éviter les saisies incohérentes.

## Protéger les formules

Dans un tableau partagé, un collègue peut effacer une formule par erreur. **Données, Plages protégées** empêche la modification de certaines cellules (les formules), tout en laissant les autres modifiables.

## Les questionnaires Google Forms

**Google Forms** crée un questionnaire en ligne (inscription, satisfaction, sondage) dont les réponses arrivent automatiquement dans une feuille Sheets. Nadia l'utilise pour recueillir les inscriptions à l'inauguration. Si le questionnaire collecte des données personnelles, on informe les répondants de leur usage (RGPD).

## Pour aller plus loin

La formation **Excel** de SMK Academy (gratuite) approfondit les formules, les tableaux croisés dynamiques et les graphiques ; ses principes s'appliquent aussi à Google Sheets.

## À retenir

- Sheets est un tableur collaboratif : cellules, formules commençant par =, recopie par la poignée.
- Figer la ligne de titre, formater les nombres, filtrer, colorer avec la mise en forme conditionnelle.
- Validation des données et plages protégées fiabilisent un tableau partagé.
- Forms alimente automatiquement une feuille Sheets.

## Exercices

### Exercice 1 — Fiabiliser un tableau partagé

Dans le tableau de suivi des chantiers, des collègues écrivent le statut de façons différentes (« en cours », « En Cours », « EC ») et une formule de la colonne Reste a été effacée. Que met en place Nadia ?

```solution-text
1. Une validation des données sur la colonne Statut avec une liste déroulante fixe (En cours, Terminé,
   Suspendu), puis correction des anciennes saisies.
2. Restaurer la formule (ou utiliser l'historique des versions) et la recopier sur toute la colonne.
3. Protéger la colonne Reste avec une plage protégée pour que seules certaines personnes puissent la modifier.
4. Figer la ligne de titres et ajouter une mise en forme conditionnelle pour les restes négatifs.
```
"""

M4_L3 = r"""
## Organiser Google Drive

**Drive** stocke les fichiers en ligne. Sans organisation, il devient vite un fourre-tout. Nadia applique une arborescence simple, identique pour chaque projet :

```text
Cabinet - Projets/
  2026-Maison-Duval/
    01-Contrat-et-devis/
    02-Plans/
    03-Comptes-rendus/
    04-Photos-chantier/
  2026-Ecole-Jaures/
    ...
Cabinet - Administratif/
Cabinet - Modèles/
```

Numéroter les dossiers impose un ordre logique. Les **Drive partagés** (selon l'abonnement) appartiennent à l'équipe et non à une personne : les fichiers restent quand un salarié part.

## Partager avec les bons droits

Bouton **Partager** : on ajoute des personnes ou des groupes, avec un rôle :

| Rôle | Droits |
|---|---|
| **Lecteur** | Consulter |
| **Commentateur** | Consulter et commenter |
| **Éditeur** | Modifier, et selon les réglages partager |

Le **partage par lien** (« Tous les utilisateurs disposant du lien ») est pratique mais risqué : quiconque obtient le lien accède au document. Pour des documents confidentiels (contrats, données personnelles), on partage **nommément**, avec le rôle minimal nécessaire.

## Bonnes pratiques de partage

- **Partager le lien** du document plutôt que d'envoyer une pièce jointe : tout le monde travaille sur la même version.
- Définir une **date d'expiration** de l'accès pour un partenaire temporaire (selon l'abonnement).
- **Vérifier régulièrement** qui a accès aux dossiers sensibles et retirer les accès inutiles (anciens prestataires).
- Empêcher le téléchargement ou l'impression pour les lecteurs si nécessaire (paramètres de partage).

## Rechercher

La barre de recherche de Drive trouve un fichier par son nom, mais aussi par son **contenu** (y compris le texte dans les PDF et parfois les images), son type ou son propriétaire. Des noms de fichiers clairs restent la meilleure aide.

## Travailler hors connexion

Docs, Sheets et Slides peuvent être utilisés **hors connexion** (option à activer dans les paramètres de Drive, avec le navigateur Chrome) : les modifications se synchronisent au retour de la connexion. **Drive pour ordinateur** synchronise des dossiers avec l'ordinateur.

## À retenir

- Une arborescence numérotée et identique par projet ; les Drive partagés appartiennent à l'équipe.
- Lecteur, commentateur, éditeur : partager avec le rôle minimal nécessaire.
- Le partage par lien est risqué pour les documents confidentiels ; préférez le partage nommé.
- Partager des liens plutôt que des pièces jointes, revoir régulièrement les accès.

## Exercices

### Exercice 1 — Choisir les bons droits

Pour le projet Maison Duval, Nadia doit partager : (a) les plans avec le client, qui doit pouvoir poser des questions ; (b) les comptes rendus avec le bureau d'études qui les complète ; (c) le contrat signé avec le comptable du cabinet. Quels rôles attribue-t-elle et comment partage-t-elle ?

```solution-text
(a) Client : rôle Commentateur sur le dossier Plans, partage nommé avec son adresse email.
(b) Bureau d'études : rôle Éditeur sur le dossier Comptes rendus, partage nommé, avec une date
    d'expiration à la fin du chantier si l'abonnement le permet.
(c) Comptable : rôle Lecteur sur le contrat, partage nommé (jamais par lien public, document confidentiel).
```
"""

M5_L1 = r"""
## Gérer ses emails

La boîte de réception déborde vite. Quelques règles permettent de garder le contrôle, avec Outlook comme avec Gmail.

## Écrire un email efficace

- Un **objet précis** : « Maison Duval - validation des menuiseries avant vendredi » plutôt que « Question ».
- **Une demande par email**, formulée dès les premières lignes.
- Des paragraphes courts, une formule de politesse adaptée.
- **À** pour les personnes qui doivent agir, **Cc** pour celles qui sont simplement informées, **Cci** pour masquer les adresses lors d'un envoi à plusieurs personnes externes qui ne se connaissent pas (obligatoire pour ne pas divulguer les adresses de clients entre eux).
- Vérifier les **pièces jointes** et les **destinataires** avant d'envoyer.

## Traiter sa boîte de réception

Une méthode simple : à la lecture, chaque email reçoit une décision immédiate.

| Situation | Action |
|---|---|
| Moins de deux minutes | Traiter tout de suite |
| Demande plus longue | Transformer en tâche avec une date |
| À déléguer | Transférer avec une consigne claire |
| Pour information | Archiver |
| Inutile | Supprimer ou se désabonner |

L'objectif : une boîte de réception qui ne contient que ce qui reste à traiter.

## Dossiers, libellés et règles

- **Outlook** utilise des dossiers et des catégories de couleur ; **Gmail** des libellés (un email peut en avoir plusieurs).
- Les **règles** (Outlook) ou **filtres** (Gmail) classent automatiquement : tous les emails du bureau d'études Structura vont dans le dossier du projet, les newsletters dans un dossier « À lire ».
- La **recherche** est souvent plus rapide que le classement fin : `from:structura` ou `has:attachment` dans Gmail.

## Les emails et la sécurité

L'email est le premier vecteur d'attaques. Méfiez-vous de :

- un expéditeur inhabituel ou une adresse légèrement différente (`smk-academv.fr`) ;
- une urgence inhabituelle (« virement à faire aujourd'hui, confidentiel ») ;
- un lien ou une pièce jointe inattendus.

En cas de doute, vérifiez par **un autre canal** (téléphone au numéro habituel) et signalez l'email au service informatique. Une demande de changement de coordonnées bancaires par email doit toujours être vérifiée par téléphone : c'est une fraude très répandue.

## À retenir

- Objet précis, une demande par email, À pour agir, Cc pour informer, Cci pour masquer les adresses.
- Chaque email reçoit une décision : traiter, planifier, déléguer, archiver, supprimer.
- Dossiers, libellés et règles classent automatiquement ; la recherche fait gagner du temps.
- Méfiance face aux expéditeurs suspects, à l'urgence et aux demandes de virement : vérifier par un autre canal.

## Exercices

### Exercice 1 — Rédiger un email

Nadia doit demander à trois entreprises du chantier de l'école leurs attestations d'assurance avant le 20 mars, sans que chaque entreprise voie les adresses des autres. Rédigez l'objet et indiquez comment elle remplit les destinataires.

```solution-text
Objet : « École Jaurès - attestation d'assurance à transmettre avant le 20 mars ».
Elle met sa propre adresse (ou celle du cabinet) dans le champ À et les trois entreprises en Cci, pour
qu'aucune ne voie les adresses des autres. Le message commence par la demande et la date limite, puis
précise le format attendu (PDF) et le contact en cas de question.
```
"""

M5_L2 = r"""
## L'agenda, outil d'organisation

Outlook et Google Agenda permettent de planifier des réunions, mais aussi de **bloquer du temps** pour les tâches importantes. Nadia réserve chaque matin une plage de 9 h à 10 h 30 sans réunion pour rédiger les comptes rendus.

## Planifier une réunion efficace

- Vérifier les **disponibilités** des participants (l'assistant de planification d'Outlook, « Trouver un horaire » dans Google Agenda).
- Indiquer un **objet clair** et un **ordre du jour** dans l'invitation.
- Ajouter le **lien de visioconférence** (Teams, Meet) et le lieu.
- Joindre ou lier les **documents** à lire avant.
- Prévoir des réunions plus courtes (25 ou 50 minutes) pour laisser une pause entre deux rendez-vous.

## Partager son agenda

On peut partager son agenda avec ses collègues : en **disponibilité seulement** (occupé ou libre) ou avec le **détail** des rendez-vous. Pour une assistante qui gère l'agenda d'un associé, une **délégation** permet de créer et modifier des rendez-vous en son nom.

## Les raccourcis qui font gagner du temps

| Action | Windows | Mac |
|---|---|---|
| Copier / coller | Ctrl + C / Ctrl + V | Cmd + C / Cmd + V |
| Annuler | Ctrl + Z | Cmd + Z |
| Enregistrer | Ctrl + S | Cmd + S |
| Rechercher | Ctrl + F | Cmd + F |
| Changer de fenêtre | Alt + Tab | Cmd + Tab |
| Verrouiller l'ordinateur | Windows + L | Ctrl + Cmd + Q |
| Capture d'une zone d'écran | Windows + Maj + S | Cmd + Maj + 4 |
| Rouvrir un onglet fermé du navigateur | Ctrl + Maj + T | Cmd + Maj + T |

Verrouiller son poste dès qu'on s'absente (Windows + L) est un réflexe de sécurité simple et important.

## Sauvegarder et protéger ses fichiers

- Les fichiers stockés **en ligne** (OneDrive, Drive, SharePoint) sont sauvegardés et accessibles partout ; un fichier uniquement sur le bureau de l'ordinateur peut être perdu en cas de panne ou de vol.
- Utiliser des **mots de passe** forts et différents, idéalement avec un gestionnaire de mots de passe, et activer la **double authentification**.
- Ne jamais stocker de données sensibles sur une clé USB non chiffrée.
- Respecter la politique de l'entreprise sur les outils autorisés.

## L'IA dans les outils bureautiques

Microsoft 365 et Google Workspace intègrent désormais des assistants d'IA (Copilot, Gemini) qui peuvent résumer un document, proposer un brouillon ou analyser un tableau. Ils s'utilisent avec les mêmes précautions que tout assistant d'IA : relecture, vérification des faits et respect des données. La formation gratuite **L'IA au travail** de SMK Academy détaille ces bonnes pratiques.

## À retenir

- L'agenda sert aussi à bloquer du temps pour les tâches importantes.
- Une invitation contient objet, ordre du jour, lien, lieu et documents ; des réunions plus courtes.
- Les raccourcis font gagner du temps ; verrouiller son poste en s'absentant.
- Stocker en ligne, mots de passe forts, double authentification ; IA intégrée utilisée avec précaution.

## Exercices

### Exercice 1 — Préparer une invitation

Nadia organise une réunion de 45 minutes avec le client Duval, un architecte et le bureau d'études pour valider les menuiseries. Rédigez le contenu de l'invitation.

```solution-text
Objet : « Maison Duval - validation des menuiseries ».
Durée : 45 minutes (avec visioconférence Teams ou Meet si besoin, et adresse du cabinet).
Ordre du jour : 1) présentation des trois options de menuiseries (15 min) ; 2) questions du client (15 min) ;
3) décision et calendrier de commande (15 min).
À lire avant : lien vers le comparatif des menuiseries dans le dossier Drive du projet.
Participants vérifiés avec l'outil de recherche de disponibilités.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez produire le **dossier complet d'un petit projet** avec les outils vus dans la formation. Choisissez un projet réel (événement, projet professionnel, association) ou celui de Nadia : l'inauguration des nouveaux locaux du cabinet. Comptez environ deux heures.

## Étape 1 : le document Word ou Docs

Rédigez un dossier de présentation de trois à cinq pages :

- page de garde ;
- styles de titres (Titre 1, Titre 2) appliqués partout ;
- table des matières automatique ;
- un tableau (programme ou budget) avec ligne d'en-tête ;
- en-tête avec le nom du projet et pied de page avec numéros de page ;
- export final en PDF.

## Étape 2 : le publipostage

Préparez une source de données de cinq invités (civilité, prénom, nom, adresse) et une lettre d'invitation avec champs de fusion. Vérifiez l'aperçu des résultats.

## Étape 3 : la présentation

Créez une présentation de cinq diapositives :

- titres-messages ;
- un graphique ou un schéma ;
- notes du présentateur ;
- cohérence grâce au masque ou au modèle.

## Étape 4 : la collaboration

Dans Google Drive :

- créez l'arborescence du projet avec des dossiers numérotés ;
- partagez le document avec un relecteur en mode Suggestion ;
- créez un tableau Sheets de suivi des tâches avec une liste déroulante de statuts et une ligne figée ;
- nommez une version dans l'historique.

## Étape 5 : l'organisation

Rédigez l'email d'invitation à une réunion de préparation (objet précis, ordre du jour, lien vers les documents) et listez trois règles de sécurité que vous appliquerez.

## À retenir

- Un dossier professionnel combine document structuré, publipostage, présentation et collaboration.
- Les styles, modèles et outils de partage font gagner du temps et évitent les erreurs.
- L'organisation des fichiers et des emails complète la maîtrise des outils.

## Corrigé indicatif

```solution-text
Un dossier réussi contient : un document avec styles de titres cohérents, table des matières à jour,
tableau avec ligne d'en-tête, en-tête et numéros de page, exporté en PDF ; une fusion qui produit cinq
lettres correctes (formule d'appel adaptée, codes postaux intacts) ; cinq diapositives avec titres-messages,
peu de texte, un visuel et des notes ; une arborescence Drive numérotée, un partage nommé avec le bon rôle,
un tableau Sheets fiabilisé (liste déroulante, ligne figée) et une version nommée ; un email d'invitation
complet. Erreurs fréquentes : titres mis en forme à la main, partage par lien public, diapositives trop chargées.
```

Bravo : vous maîtrisez maintenant les outils bureautiques essentiels du travail quotidien.
"""

QUIZ_M1 = [
    ("single", "Quelle est la méthode professionnelle pour mettre en forme un document ?", None,
     ["Mettre en forme chaque titre à la main", "Écrire d'abord puis appliquer des styles", "Utiliser des espaces pour aligner",
      "Changer de police à chaque paragraphe"], [1],
     "Les styles garantissent la cohérence et permettent des modifications globales."),
    ("single", "Quel raccourci insère un saut de page dans Word ?", None,
     ["Entrée", "Ctrl + Entrée", "Maj + Tab", "Ctrl + P"], [1],
     "Ctrl + Entrée insère un saut de page ; on n'enchaîne jamais des Entrée pour changer de page."),
    ("single", "À quoi sert l'affichage des marques de mise en forme (¶) ?", None,
     ["Imprimer plus vite", "Voir espaces, tabulations et sauts pour comprendre les décalages", "Changer de police", "Compter les mots"], [1],
     "Les marques révèlent les caractères invisibles responsables des problèmes de mise en page."),
    ("single", "Que se passe-t-il quand on modifie le style Titre 1 ?", None,
     ["Seul le titre sélectionné change", "Tous les titres utilisant ce style changent", "Le document est supprimé", "Rien"], [1],
     "C'est l'intérêt principal des styles : une modification globale en une fois."),
    ("multiple", "Que permettent les styles de titres ?", None,
     ["Une table des matières automatique", "Le volet de navigation", "Une meilleure accessibilité", "Une impression en couleur"], [0, 1, 2],
     "Les styles de titres créent le plan du document, utilisé par la navigation, la table et les lecteurs d'écran."),
    ("single", "Comment ajouter un sous-niveau dans une liste à puces ?", None,
     ["Appuyer sur Tab en début d'élément", "Taper des espaces", "Changer de police", "Appuyer sur Échap"], [0],
     "Tab crée un sous-niveau, Maj + Tab remonte d'un niveau."),
    ("single", "Qu'est-ce qu'un modèle Word (.dotx) ?", None,
     ["Une police", "Un fichier de départ avec les styles, le logo et la mise en page de l'entreprise",
      "Une image", "Un raccourci clavier"], [1],
     "Partir d'un modèle garantit des documents conformes à l'identité de l'entreprise."),
    ("single", "Pourquoi ajouter un texte de remplacement à une image ?", None,
     ["Pour l'agrandir", "Pour la décrire aux personnes utilisant un lecteur d'écran", "Pour la compresser", "Pour la recadrer"], [1],
     "Le texte de remplacement rend l'image accessible aux personnes malvoyantes."),
    ("single", "Pourquoi exporter un document en PDF avant de l'envoyer ?", None,
     ["Pour qu'il soit modifiable par tous", "Pour un rendu identique partout et un document figé", "Pour le rendre plus lourd", "Par obligation légale"], [1],
     "Le PDF s'affiche à l'identique sur tous les appareils et décourage les modifications."),
    ("true_false", "Il faut répéter la ligne d'en-tête d'un long tableau sur chaque page.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : la ligne d'en-tête répétée permet de comprendre les colonnes sur chaque page."),
]

QUIZ_M2 = [
    ("single", "Sur quoi s'appuie la table des matières automatique ?", None,
     ["Les styles de titres", "Les images", "Les commentaires", "La police"], [0],
     "Un titre mis en forme à la main sans style de titre n'apparaît pas dans la table."),
    ("single", "Comment mettre à jour une table des matières ?", None,
     ["La retaper", "Clic droit, Mettre à jour les champs, toute la table", "Fermer le document", "Changer de police"], [1],
     "La mise à jour reprend les titres et les numéros de page actuels."),
    ("single", "Comment mettre une seule page en paysage dans un document en portrait ?", None,
     ["Impossible", "Avec des sauts de section avant et après", "Avec un saut de ligne", "Avec des espaces"], [1],
     "Chaque section peut avoir sa propre orientation."),
    ("single", "À quoi sert Ctrl + H ?", None,
     ["Imprimer", "Rechercher et remplacer", "Mettre en gras", "Insérer une image"], [1],
     "Rechercher et remplacer modifie un mot ou une expression dans tout le document en une fois."),
    ("multiple", "Que faut-il pour un publipostage ?", None,
     ["Une source de données", "Un document principal avec champs de fusion", "Un aperçu des résultats", "Une imprimante couleur obligatoire"], [0, 1, 2],
     "On combine données et document principal, on vérifie l'aperçu, puis on fusionne."),
    ("single", "Que doit contenir la première ligne d'une source de données ?", None,
     ["Un titre décoratif", "Les noms des colonnes", "Une ligne vide", "La date"], [1],
     "Les noms de colonnes deviennent les champs de fusion ; une ligne de titre au-dessus perturbe la fusion."),
    ("single", "Comment éviter qu'un code postal 06000 devienne 6000 ?", None,
     ["Le taper en gras", "Le stocker au format texte", "L'écrire en lettres", "Supprimer la colonne"], [1],
     "Au format texte, le zéro initial est conservé."),
    ("single", "À quoi sert le suivi des modifications ?", None,
     ["À protéger par mot de passe", "À tracer chaque modification que l'auteur accepte ou refuse", "À compter les mots", "À traduire"], [1],
     "Chaque ajout ou suppression est enregistré avec son auteur."),
    ("single", "Avant d'envoyer un document relu à un client, il faut :", None,
     ["Laisser les commentaires", "Accepter ou refuser toutes les modifications et supprimer les commentaires",
      "Masquer les marques sans les traiter", "Changer le nom du fichier seulement"], [1],
     "Masquer n'est pas supprimer : modifications et commentaires restent dans le fichier."),
    ("single", "Un relecteur a modifié le document sans suivi. Quelle fonction retrouve les différences ?", None,
     ["Comparer", "Imprimer", "Publipostage", "Table des matières"], [0],
     "Comparer affiche les différences entre deux versions comme des modifications suivies."),
]

QUIZ_M3 = [
    ("single", "Quelle est l'erreur la plus courante dans une présentation ?", None,
     ["Utiliser des images", "Copier un document avec des paragraphes que l'orateur lit", "Mettre un titre", "Répéter"], [1],
     "Le public lit plus vite que l'orateur ne parle et décroche."),
    ("single", "Que faut-il définir avant d'ouvrir PowerPoint ?", None,
     ["La police", "Le public, le message principal et l'action attendue", "Les animations", "La couleur du fond"], [1],
     "Le message se construit avant les diapositives."),
    ("single", "Qu'est-ce qu'un titre-message ?", None,
     ["Un titre en majuscules", "Un titre qui exprime l'idée à retenir", "Un titre animé", "Un titre en bas de page"], [1],
     "Le public comprend l'idée même s'il ne lit que les titres."),
    ("single", "Où placer les détails que l'orateur veut dire ?", None,
     ["Sur la diapositive en petit", "Dans les notes du présentateur", "Dans le titre", "Nulle part"], [1],
     "Les notes sont visibles par l'orateur en mode Présentateur, pas par le public."),
    ("single", "À quoi sert le masque des diapositives ?", None,
     ["À cacher des diapositives", "À appliquer logo, polices et couleurs à toutes les diapositives", "À imprimer", "À ajouter du son"], [1],
     "Le masque garantit la cohérence visuelle de la présentation."),
    ("single", "Quel graphique montre une évolution dans le temps ?", None,
     ["Secteurs", "Courbe", "Nuage de mots", "Tableau"], [1],
     "La courbe est la forme naturelle d'une évolution ; les barres comparent des catégories."),
    ("multiple", "Quelles règles de mise en page appliquer ?", None,
     ["Contraste suffisant", "Texte d'au moins 24 points", "Deux polices au maximum", "Remplir chaque centimètre"], [0, 1, 2],
     "L'espace vide met en valeur l'essentiel ; contraste et taille assurent la lisibilité."),
    ("single", "Quelle touche lance le diaporama depuis la diapositive en cours ?", None,
     ["F5", "Maj + F5", "Échap", "B"], [1],
     "F5 lance depuis le début, Maj + F5 depuis la diapositive en cours."),
    ("single", "À quoi sert la touche B pendant un diaporama ?", None,
     ["Quitter", "Afficher un écran noir", "Revenir au début", "Mettre en gras"], [1],
     "L'écran noir recentre l'attention sur l'orateur, par exemple pendant une question."),
    ("true_false", "Il est préférable d'envoyer après la présentation un document de synthèse plutôt que les diapositives brutes.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : les diapositives conçues pour l'oral sont souvent incompréhensibles seules."),
]

QUIZ_M4 = [
    ("single", "Quel est l'atout principal de Google Docs ?", None,
     ["Il fonctionne sans Internet uniquement", "La collaboration en temps réel", "Il n'a pas de styles", "Il est réservé aux Mac"], [1],
     "Plusieurs personnes écrivent simultanément dans le même document, toujours à jour."),
    ("single", "Quel mode de Docs équivaut au suivi des modifications ?", None,
     ["Modification", "Suggestion", "Lecture", "Plan"], [1],
     "En mode Suggestion, les modifications sont proposées et l'auteur les accepte ou les refuse."),
    ("single", "Que permet l'historique des versions ?", None,
     ["Supprimer le document", "Voir, nommer et restaurer les versions antérieures", "Changer de langue", "Imprimer"], [1],
     "Il remplace les fichiers « v3_final_DEF » et permet de revenir en arrière."),
    ("single", "Par quel caractère commence une formule dans Sheets ?", None,
     ["#", "=", "@", "$"], [1],
     "Une formule commence toujours par le signe égal."),
    ("single", "Que calcule =SOMME(C2:C10) ?", None,
     ["La moyenne", "La somme des cellules C2 à C10", "Le maximum", "Le nombre de cellules"], [1],
     "SOMME additionne les valeurs de la plage indiquée."),
    ("multiple", "Comment fiabiliser un tableau partagé ?", None,
     ["Validation des données (listes déroulantes)", "Plages protégées pour les formules", "Figer la ligne de titres",
      "Laisser chacun écrire comme il veut"], [0, 1, 2],
     "Listes déroulantes, protection des formules et ligne figée évitent erreurs et incohérences."),
    ("single", "Où arrivent les réponses d'un Google Forms ?", None,
     ["Dans un email uniquement", "Dans une feuille Google Sheets", "Sur papier", "Nulle part"], [1],
     "Forms alimente automatiquement une feuille Sheets."),
    ("single", "Pour un document confidentiel, comment partager ?", None,
     ["Par lien public", "Nommément, avec le rôle minimal nécessaire", "Sur un réseau social", "Par clé USB non chiffrée"], [1],
     "Le partage par lien donne accès à quiconque obtient le lien."),
    ("single", "Quel rôle permet de consulter et commenter sans modifier ?", None,
     ["Lecteur", "Commentateur", "Éditeur", "Propriétaire"], [1],
     "Le commentateur peut ajouter des commentaires sans modifier le contenu."),
    ("single", "Pourquoi utiliser un Drive partagé d'équipe ?", None,
     ["Pour payer moins", "Les fichiers appartiennent à l'équipe et restent quand un salarié part",
      "Pour supprimer l'historique", "Pour travailler sans Internet"], [1],
     "Dans un Drive personnel, les fichiers dépendent de leur propriétaire."),
]

QUIZ_M5 = [
    ("single", "À quoi sert le champ Cci ?", None,
     ["À mettre en copie visible", "À masquer les adresses des destinataires entre eux", "À signer l'email", "À programmer l'envoi"], [1],
     "Cci évite de divulguer les adresses de destinataires externes qui ne se connaissent pas."),
    ("single", "Un email demande moins de deux minutes de travail. Que faire ?", None,
     ["Le traiter tout de suite", "Le garder dans la boîte de réception", "Le transférer à tous", "L'imprimer"], [0],
     "Traiter immédiatement ce qui est court évite l'accumulation."),
    ("multiple", "Quels signaux doivent alerter dans un email ?", None,
     ["Une adresse d'expéditeur légèrement différente", "Une urgence inhabituelle", "Un lien ou une pièce jointe inattendus",
      "Un objet précis d'un collègue connu"], [0, 1, 2],
     "Ces signaux sont typiques des tentatives d'hameçonnage."),
    ("single", "Une demande de changement de coordonnées bancaires arrive par email. Que faire ?", None,
     ["L'appliquer immédiatement", "Vérifier par téléphone au numéro habituel", "Répondre à l'email pour confirmer", "L'ignorer sans prévenir"], [1],
     "C'est une fraude répandue : on vérifie toujours par un autre canal connu."),
    ("single", "À quoi sert une règle (Outlook) ou un filtre (Gmail) ?", None,
     ["À supprimer la boîte", "À classer automatiquement les emails", "À écrire plus vite", "À changer de mot de passe"], [1],
     "Les règles trient les emails entrants selon leur expéditeur ou leur contenu."),
    ("single", "Quel raccourci verrouille un ordinateur Windows ?", None,
     ["Windows + L", "Ctrl + S", "Alt + F4", "Ctrl + Z"], [0],
     "Verrouiller son poste dès qu'on s'absente est un réflexe de sécurité essentiel."),
    ("single", "Que doit contenir une invitation à une réunion ?", None,
     ["Uniquement l'heure", "Objet, ordre du jour, lien ou lieu et documents", "Un long historique", "Rien de particulier"], [1],
     "Une invitation complète permet aux participants de préparer la réunion."),
    ("single", "Pourquoi stocker ses fichiers en ligne plutôt que sur le bureau de l'ordinateur ?", None,
     ["Ils sont sauvegardés et accessibles partout", "C'est plus lent", "C'est interdit", "Pour économiser l'écran"], [0],
     "Un fichier uniquement local peut être perdu en cas de panne ou de vol."),
    ("single", "Quel raccourci rouvre un onglet fermé dans le navigateur (Windows) ?", None,
     ["Ctrl + Maj + T", "Ctrl + W", "Alt + Tab", "Ctrl + N"], [0],
     "Ctrl + Maj + T rouvre le dernier onglet fermé."),
    ("true_false", "Les assistants d'IA intégrés aux outils bureautiques dispensent de relire les documents produits.", None,
     ["Vrai", "Faux"], [1],
     "Faux : relecture, vérification des faits et respect des données restent indispensables."),
]

MODULES = [
    {"position": 1, "title": "Word : les fondamentaux", "status": "published",
     "description": "Saisie, styles et mise en page d'un document professionnel.",
     "lessons": [
         ("bases-word", "Les bonnes bases", "Saisie, mise en forme, copier-coller, nommage.", M1_L1, 20),
         ("styles", "Les styles", "Titres, listes, thèmes et modèles.", M1_L2, 20),
         ("mise-en-page", "Mise en page, tableaux et images", "En-têtes, tableaux, images, vérifications.", M1_L3, 20),
     ], "quiz": ("Quiz — Word : les fondamentaux", QUIZ_M1)},
    {"position": 2, "title": "Word : documents longs et collaboration", "status": "published",
     "description": "Table des matières, sections, publipostage, révision.",
     "lessons": [
         ("documents-longs", "Les documents longs", "Table des matières, sections, notes, navigation.", M2_L1, 20),
         ("publipostage", "Le publipostage", "Lettres personnalisées à partir d'une liste.", M2_L2, 20),
         ("revision", "Relire et finaliser", "Commentaires, suivi des modifications, version finale.", M2_L3, 20),
     ], "quiz": ("Quiz — Word : documents longs et collaboration", QUIZ_M2)},
    {"position": 3, "title": "PowerPoint", "status": "published",
     "description": "Construire le message, concevoir les diapositives et présenter.",
     "lessons": [
         ("construire-presentation", "Construire sa présentation", "Message, plan, titres-messages.", M3_L1, 20),
         ("concevoir-diapositives", "Concevoir les diapositives", "Masque, mise en page, images, graphiques.", M3_L2, 20),
         ("presenter", "Présenter", "Notes, mode Présentateur, oral, accessibilité.", M3_L3, 20),
     ], "quiz": ("Quiz — PowerPoint", QUIZ_M3)},
    {"position": 4, "title": "Google Workspace", "status": "published",
     "description": "Docs, Sheets, Forms et Drive pour travailler à plusieurs.",
     "lessons": [
         ("google-docs", "Google Docs", "Collaboration, suggestions, historique.", M4_L1, 20),
         ("google-sheets", "Google Sheets et Forms", "Formules, filtres, validation, questionnaires.", M4_L2, 20),
         ("google-drive", "Google Drive et le partage", "Arborescence, rôles, sécurité.", M4_L3, 20),
     ], "quiz": ("Quiz — Google Workspace", QUIZ_M4)},
    {"position": 5, "title": "Organisation et productivité", "status": "published",
     "description": "Emails, agenda, raccourcis, sécurité et mini-projet.",
     "lessons": [
         ("emails", "Maîtriser ses emails", "Rédaction, tri, règles, sécurité.", M5_L1, 20),
         ("agenda-raccourcis", "Agenda, raccourcis et sécurité", "Réunions, raccourcis, sauvegarde, IA intégrée.", M5_L2, 20),
         ("mini-projet", "Mini-projet : le dossier d'un projet", "Document, publipostage, présentation, partage.", M5_L3, 40),
     ], "quiz": ("Quiz — Organisation et productivité", QUIZ_M5)},
]
