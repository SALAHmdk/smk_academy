"""Modules 3 à 5 de « Power BI » (importé par content/power_bi.py).

Formules DAX et M relues, non exécutées (Power BI indisponible ici) ; résultats chiffrés
recalculés avec pandas (voir content/reports/power-bi.md).
"""

# ---------------------------------------------------------------------------
# Module 3 — Modéliser les données
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi un modèle ?

À la fin du module 2, vous disposez de trois requêtes propres : `Produits` (7 lignes), `Clients` (6 lignes) et `Ventes` (24 lignes, avec la colonne `Montant`). Une tentation naturelle, héritée d'Excel, serait de tout fusionner en **une seule grande table** : chaque vente avec le nom du client, sa ville, sa région, le nom du produit, sa catégorie, son coût…

Cette table « plate » fonctionne pour 24 lignes, mais elle pose vite des problèmes :

- **répétitions** : « Brasserie du Port », « Marseille » et « Sud » sont recopiés sur chacune des 4 ventes de ce client ; avec des millions de ventes, le fichier enfle ;
- **incohérences** : si le client déménage, il faut modifier toutes ses lignes ;
- **analyses impossibles** : le produit P07, jamais vendu, n'apparaît dans aucune ligne de vente, donc nulle part ; et il est impossible d'ajouter proprement une deuxième table de faits (les objectifs) sans tout recopier.

Power BI est conçu pour un autre schéma : le **modèle en étoile** (*star schema*).

## Faits et dimensions

Un modèle en étoile distingue deux sortes de tables.

| | Table de **faits** | Table de **dimension** |
|---|---|---|
| Contenu | des **événements** mesurables : ventes, commandes, appels, passages en caisse | des **descriptions** : qui, quoi, où, quand |
| Colonnes typiques | des **clés** vers les dimensions et des **nombres** à agréger (quantité, montant) | une **clé unique** et des attributs textuels (nom, catégorie, région) |
| Nombre de lignes | élevé, et il grandit chaque jour | modéré et assez stable |
| Usage dans le rapport | ce que l'on **additionne, compte, moyenne** | ce par quoi on **filtre et regroupe** (axes, segments, lignes d'une matrice) |
| Lumen Café | `Ventes` | `Produits`, `Clients`, et bientôt `Dates` |

La table de faits occupe le centre, les dimensions l'entourent, chacune reliée au centre par une clé : d'où l'image de l'étoile.

```text
                 Produits
                 (IdProduit)
                     |
                     |
  Clients ------- Ventes ------- Dates
 (IdClient)   IdVente, Date,    (Date)
              IdClient, IdProduit,
              Quantité, Prix unitaire,
              Montant
```

> Une bonne façon de classer une colonne : demandez-vous si vous allez **l'additionner** (fait) ou **filtrer par elle** (dimension). « Quantité » s'additionne ; « Catégorie » sert à filtrer. Une colonne numérique n'est pas forcément un fait : le code postal ou l'année ne s'additionnent jamais.

## La granularité

La **granularité** (*grain*) d'une table de faits décrit ce que représente **une ligne**. Pour `Ventes`, une ligne = une vente d'un produit à un client à une date. C'est la question la plus importante de la modélisation, car elle détermine ce que l'on pourra analyser :

- au grain « vente », on peut tout analyser : par jour, par client, par produit ;
- une table déjà regroupée par mois et par région (comme la table `Objectifs` du module 2) ne permettra jamais de descendre au niveau du client ou du jour.

Deux tables de faits de granularités différentes (ventes au jour et par client, objectifs au mois et par région) peuvent cohabiter dans le même modèle, à condition de partager des dimensions **à un niveau commun** (la région, le mois). C'est une technique plus avancée que vous croiserez dans les projets réels ; le mini-projet de cette formation se concentre sur `Ventes`.

## Les clés

Chaque dimension possède une **clé** : une colonne dont la valeur est **unique** et **non vide** pour chaque ligne (`IdProduit`, `IdClient`). Dans la table de faits, la même colonne apparaît autant de fois que nécessaire : `C02` figure sur 4 ventes. C'est ce lien « une ligne d'un côté, plusieurs lignes de l'autre » que vous transformerez en **relation** à la leçon suivante.

Quelques conseils :

- vérifiez l'unicité de la clé dans Power Query (**Distribution de colonne** : autant de valeurs distinctes que de lignes) ;
- donnez aux clés le même **type** des deux côtés (texte et texte, entier et entier) ;
- les clés **entières** sont légèrement plus compactes que les clés texte dans les grands modèles, mais des codes comme `P01` conviennent très bien.

## Étoile ou flocon ?

Si les catégories de produits avaient leur propre table (`Catégories`, reliée à `Produits`, elle-même reliée à `Ventes`), le schéma prendrait la forme d'un **flocon** (*snowflake*). Power BI sait le gérer, mais un modèle en étoile est plus simple à lire pour les utilisateurs et souvent plus efficace : dans ce cas, on **fusionne** `Catégories` dans `Produits` avec Power Query (module 2) pour aplatir la dimension.

## Pourquoi c'est aussi plus rapide

En mode Importer, le moteur de Power BI stocke les données **par colonne** et les compresse. Une colonne qui contient peu de valeurs différentes (Région : 3 valeurs) se compresse très bien ; une colonne aux valeurs presque toutes différentes (un identifiant de transaction, une date et heure à la seconde) beaucoup moins. Le modèle en étoile aide le moteur : les textes longs et répétitifs restent dans les petites dimensions, et la table de faits ne garde que des clés et des nombres.

> Règle d'hygiène : ne chargez que les colonnes utiles. Une colonne « Commentaire » ou un horodatage à la seconde dans une table de faits de plusieurs millions de lignes peut, à lui seul, alourdir sensiblement le modèle.

## La forme finale des tables

| Table | Rôle | Colonnes chargées |
|---|---|---|
| `Ventes` | faits | IdVente, Date, IdClient, IdProduit, Quantité, Prix unitaire, Montant |
| `Produits` | dimension | IdProduit, Produit, Catégorie, Prix, Coût |
| `Clients` | dimension | IdClient, Client, Ville, Région |
| `Dates` | dimension (leçon 3) | Date, Année, Mois… |

Les requêtes `Ventes 2025`, `Ventes 2026` et la fusion d'essai du module 2 ont leur chargement désactivé.

## À retenir

- Un **modèle en étoile** place une **table de faits** au centre et des **dimensions** autour, reliées par des **clés**.
- Les faits contiennent des **événements** et des **nombres à agréger** ; les dimensions contiennent ce par quoi on **filtre et regroupe**.
- La **granularité** (ce que représente une ligne de faits) détermine le niveau de détail possible des analyses.
- La clé d'une dimension est **unique** et **non vide** ; elle a le même type que la colonne correspondante de la table de faits.
- On préfère l'étoile au flocon, et une table plate unique est à éviter : répétitions, incohérences, modèle plus lourd.

## Exercices

### Exercice 1 — Fait ou dimension ?

Classez ces colonnes d'une chaîne de magasins : Montant du ticket, Nom du magasin, Date d'achat, Nombre d'articles, Rayon, Code postal du magasin, Remise accordée.

```solution-text
À agréger (faits) : Montant du ticket, Nombre d'articles, Remise accordée.
À filtrer / regrouper (dimensions) : Nom du magasin, Rayon, Code postal du magasin
(numérique mais jamais additionné), Date d'achat (dimension Dates).
```

### Exercice 2 — Granularité

Une table contient une ligne par mois, par produit et par magasin avec le total vendu. Pouvez-vous répondre aux questions suivantes : a) les ventes du mardi ? b) les ventes du rayon Boissons en mars ? c) le nombre de clients différents ?

```solution-text
a) Non : le grain est le mois, le jour de la semaine a disparu.
b) Oui : le produit permet de retrouver le rayon (via la dimension Produits) et le mois est présent.
c) Non : la table ne contient aucune information sur les clients.
```

### Exercice 3 — Mesurer la répétition

Dans une table plate qui recopierait les colonnes Client, Ville et Région sur chaque vente de Lumen Café, combien de fois le texte « Sud » serait-il écrit ? Et dans le modèle en étoile ?

```solution-text
Les clients du Sud sont C02 (4 ventes : V002, V008, V014, V018) et C05
(4 ventes : V005, V011, V017, V023) : « Sud » serait écrit 8 fois dans la table plate.
Dans le modèle en étoile, il est écrit 2 fois, sur les lignes C02 et C05 de la table Clients.
```
"""

M3_L2 = r"""
## Créer les relations

Une **relation** indique à Power BI comment deux tables sont liées. Ouvrez la vue **Modèle** (troisième icône de la barre de gauche) : chaque table y apparaît comme une boîte listant ses colonnes.

Pour relier `Ventes` à `Produits` :

1. faites glisser la colonne **IdProduit** de la boîte `Ventes` et déposez-la sur **IdProduit** dans la boîte `Produits` ;
2. une fenêtre de propriétés s'ouvre (ou la relation est créée directement selon la version) : vérifiez les deux colonnes, la **cardinalité** et la **direction du filtrage croisé** ;
3. validez. Un trait relie les deux boîtes, avec un **1** côté `Produits` et un **\*** côté `Ventes`.

Faites de même pour `Ventes[IdClient]` → `Clients[IdClient]`. La commande **Modélisation > Gérer les relations** (ou **Accueil > Gérer les relations**) liste toutes les relations et permet d'en créer, modifier ou supprimer.

> Au chargement, Power BI peut **détecter automatiquement** des relations à partir des noms de colonnes. Vérifiez-les toujours dans **Gérer les relations** : une relation devinée sur une mauvaise colonne donne des chiffres faux sans aucun message d'erreur.

Dans les formules, une colonne se note `Table[Colonne]`, par exemple `Ventes[IdProduit]` : c'est la notation utilisée dans toute la suite.

## La cardinalité

La **cardinalité** décrit combien de lignes de chaque côté peuvent se correspondre.

| Cardinalité | Notation | Exemple | Fréquence |
|---|---|---|---|
| **Plusieurs-à-un** | \* : 1 | plusieurs ventes pour un produit | la règle dans un modèle en étoile |
| **Un-à-un** | 1 : 1 | une fiche client et ses informations complémentaires | rare : on fusionne souvent les deux tables |
| **Plusieurs-à-plusieurs** | \* : \* | des objectifs par région reliés à une table de clients (plusieurs clients par région) | à réserver aux cas maîtrisés |

Pour une relation plusieurs-à-un, le côté **1** doit contenir des valeurs **uniques**. Si la table `Clients` contenait encore le doublon C04 du module 1, Power BI refuserait la cardinalité \* : 1 (ou proposerait plusieurs-à-plusieurs) : c'est un excellent détecteur de doublons oubliés.

## La propagation des filtres

Voici le cœur du fonctionnement de Power BI : **un filtre posé sur une dimension se propage le long de la relation, du côté 1 vers le côté \*.**

Prenons un segment sur `Clients[Région]` et un visuel qui affiche le chiffre d'affaires (la somme de `Ventes[Montant]`) :

1. vous cochez **Sud** dans le segment ;
2. la table `Clients` est filtrée : il reste C02 et C05 ;
3. le filtre suit la relation vers `Ventes` : il ne reste que les ventes de C02 et C05, soit 8 ventes ;
4. la somme des montants de ces ventes est calculée : **3 537 €** (1 752 € en 2025 et 1 785 € en 2026).

C'est ce mécanisme qui permet à une matrice de répartir le chiffre d'affaires par catégorie de produit alors que la catégorie ne figure pas dans la table des ventes.

## La direction du filtrage croisé

La flèche dessinée au milieu de chaque relation montre dans quel sens les filtres circulent.

- **Unique** (*single*) : le filtre va de la dimension vers les faits. C'est le réglage par défaut et le bon choix dans un modèle en étoile.
- **Les deux** (*both*, bidirectionnel) : le filtre circule aussi des faits vers la dimension.

Exemple concret. Vous placez un segment **Catégorie** et un segment **Client** sur la page, et vous cochez **Thé**.

- La table `Ventes` est filtrée sur les 6 ventes de thé (954 €).
- Le segment **Client**, lui, affiche toujours les **6 clients** : en filtrage unique, le filtre ne remonte pas de `Ventes` vers `Clients`. Or Brasserie du Port n'a jamais acheté de thé.
- Une **table** qui affiche `Clients[Client]` et le chiffre d'affaires ne montre en revanche que 5 clients : Power BI masque les lignes dont la mesure est vide. On y lit Le Petit Comptoir 180 €, Café des Arts 150 €, La Tasse Bleue 120 €, Soleil Gourmand 210 € et L'Escale 294 €.

Passer la relation Ventes–Clients en **Les deux** réduirait le segment Client à ces 5 clients. C'est tentant, mais le bidirectionnel a des coûts : calculs plus lents, risques d'**ambiguïté** (plusieurs chemins possibles entre deux tables, que Power BI refuse ou résout de façon peu intuitive) et résultats parfois surprenants. Alternatives recommandées :

- filtrer le **segment** lui-même : sélectionnez-le, puis dans le volet **Filtres**, ajoutez la mesure de chiffre d'affaires en filtre de niveau visuel avec la condition « n'est pas vide » ;
- activer le bidirectionnel **dans une seule mesure** avec la fonction DAX `CROSSFILTER` (module 4) plutôt que dans tout le modèle.

> Règle de conduite : relations **plusieurs-à-un**, filtrage **unique**, de la dimension vers les faits. Toute exception doit être justifiée.

## Relations actives et inactives

Entre deux tables, il ne peut exister qu'**une seule relation active** à la fois. Imaginons que `Ventes` ait aussi une colonne `DateLivraison`. Vous pouvez la relier à `Dates[Date]`, mais cette seconde relation sera **inactive** : elle apparaît en **pointillés** dans la vue Modèle et n'est pas utilisée par défaut.

Une mesure peut l'activer ponctuellement avec `USERELATIONSHIP`, à l'intérieur de `CALCULATE` (que vous découvrirez au module 4) :

```dax
CA par date de livraison =
CALCULATE(
    SUM(Ventes[Montant]),
    USERELATIONSHIP(Ventes[DateLivraison], Dates[Date])
)
```

## Les clés orphelines et la ligne « vide »

Si une vente contenait `IdClient = C07` alors qu'aucun client C07 n'existe, Power BI ne perdrait pas la vente : il la rattacherait à une ligne **(Vide)** ajoutée automatiquement à la dimension. Dans une matrice par région, une ligne « (Vide) » apparaîtrait avec le montant de cette vente. Ne la masquez pas : c'est un **signal de qualité** à corriger à la source ou dans Power Query (une jointure anti gauche Ventes → Clients liste les ventes orphelines).

## Masquer les clés techniques

Une fois les relations créées, les colonnes `Ventes[IdClient]` et `Ventes[IdProduit]` ne devraient plus servir dans les visuels : on filtre par `Clients[Client]` ou `Produits[Catégorie]`. Masquez-les : clic droit sur la colonne dans le volet **Données** ou dans la vue Modèle > **Masquer dans la vue rapport**. Le modèle devient plus clair pour les personnes qui construiront des visuels.

## À retenir

- Une relation se crée par glisser-déposer dans la vue **Modèle** ou via **Gérer les relations** ; vérifiez toujours les relations détectées automatiquement.
- Dans un modèle en étoile, les relations sont **plusieurs-à-un** : le côté 1 (la dimension) a une clé **unique**.
- Un filtre se **propage** de la dimension (côté 1) vers les faits (côté \*) ; c'est ce qui fait fonctionner segments et matrices.
- Préférez le filtrage croisé **unique** ; le **bidirectionnel** ralentit et peut créer des ambiguïtés.
- Une seule relation **active** entre deux tables ; `USERELATIONSHIP` active une relation inactive dans une mesure.
- Une ligne **(Vide)** signale des clés orphelines dans la table de faits.

## Exercices

### Exercice 1 — Suivre un filtre

Un segment sur `Produits[Catégorie]` est réglé sur **Accessoires**. Quelles ventes restent visibles ? Quel est leur montant total ? Quels clients sont concernés ?

```solution-text
Accessoires = P05 (Moulin manuel) et P06 (Lot de 6 tasses).
Ventes : V005 (180), V007 (150), V012 (135), V015 (180), V018 (225), V022 (120) → 6 ventes.
Total : 180 + 150 + 135 + 180 + 225 + 120 = 990 €.
Clients : C05, C01, C06, C03, C02, C04 → les 6 clients ont acheté au moins un accessoire.
```

### Exercice 2 — Cardinalité refusée

En créant la relation `Ventes[IdProduit]` → `Produits[IdProduit]`, Power BI propose une cardinalité plusieurs-à-plusieurs au lieu de plusieurs-à-un. Que soupçonnez-vous et comment le vérifier ?

```solution-text
La colonne Produits[IdProduit] n'est pas unique : un produit figure deux fois (doublon, ou
deux codes identiques après suppression des espaces). Vérification dans Power Query :
Affichage > Distribution de colonne sur IdProduit (valeurs distinctes < nombre de lignes),
ou Regrouper par IdProduit avec un comptage des lignes et un filtre « > 1 ».
Corriger la dimension, puis recréer la relation en plusieurs-à-un.
```

### Exercice 3 — Une ligne (Vide)

Une matrice par `Clients[Région]` affiche Nord, Ouest, Sud et une ligne **(Vide)** de 96 €. Expliquez l'origine de cette ligne et proposez une démarche de correction.

```solution-text
Une ou plusieurs ventes portent un IdClient absent de la table Clients (client oublié,
faute de frappe, espace en trop). Power BI les rattache à une ligne (Vide) de la dimension.
Démarche : dans Power Query, fusion Ventes → Clients en Anti gauche sur IdClient pour lister
les ventes orphelines ; puis corriger la clé (nettoyage) ou ajouter le client manquant à la
source. Ne pas masquer la ligne : elle révèle un vrai problème de données.
```
"""

M3_L3 = r"""
## Pourquoi une table de dates ?

La colonne `Ventes[Date]` suffit pour afficher des ventes jour par jour, mais un vrai modèle a besoin d'une **table de dates** dédiée, aussi appelée **calendrier** :

- pour **regrouper** par année, trimestre, mois ou jour de la semaine, avec des libellés et un ordre maîtrisés ;
- pour les fonctions d'**intelligence temporelle** du module 4 (cumul annuel, comparaison avec l'année précédente), qui exigent une table de dates **continue**, sans jour manquant ;
- pour **partager** un même filtre de période entre plusieurs tables de faits (ventes, objectifs, dépenses…).

Pourquoi ne pas utiliser les dates des ventes ? Parce qu'il n'y a pas de vente tous les jours : le 1er janvier 2025 ou tout le mois de juin manquent. Une table de dates contient **tous les jours**, qu'il y ait eu une vente ou non.

## Désactiver la date/heure automatique

Par défaut, Power BI crée en coulisses une petite table de dates **cachée** pour chaque colonne de type date du modèle. C'est ce qui fait apparaître automatiquement une hiérarchie Année > Trimestre > Mois > Jour quand vous glissez une date dans un visuel. Pratique pour un essai, ce mécanisme alourdit le modèle et ne permet pas de partager un filtre entre tables.

Avec une table de dates dédiée, désactivez-le : **Fichier > Options et paramètres > Options**, puis, dans la section **Fichier actif**, **Chargement des données** et décochez **Date/heure automatique** (section *Time intelligence* / intelligence temporelle). Le réglage existe aussi dans la section **Global** pour les futurs fichiers.

## Créer la table avec DAX

**DAX** (*Data Analysis Expressions*) est le langage de formules du modèle Power BI ; vous l'étudierez en détail au module 4. Il permet aussi de créer des tables. Choisissez **Modélisation > Nouvelle table** et saisissez :

```dax
Dates =
ADDCOLUMNS(
    CALENDAR(DATE(2025, 1, 1), DATE(2026, 12, 31)),
    "Année", YEAR([Date]),
    "Numéro mois", MONTH([Date]),
    "Mois", FORMAT([Date], "mmm"),
    "Trimestre", "T" & ROUNDUP(MONTH([Date]) / 3, 0),
    "Année-Mois", FORMAT([Date], "yyyy-mm")
)
```

Lecture :

- `CALENDAR(début, fin)` renvoie une table d'une seule colonne nommée `Date`, avec **un jour par ligne** entre les deux bornes incluses. Du 1er janvier 2025 au 31 décembre 2026, cela fait **730 lignes** (365 + 365).
- `ADDCOLUMNS(table, "nom", expression, …)` ajoute des colonnes calculées pour chaque ligne.
- `YEAR` et `MONTH` extraient l'année et le numéro du mois ; `ROUNDUP(MONTH / 3, 0)` donne le trimestre (mois 1 à 3 → 1, mois 4 à 6 → 2…).
- `FORMAT([Date], "mmm")` produit l'abréviation du mois ; la langue du résultat dépend des **paramètres régionaux du modèle** (en français, vous obtiendrez des abréviations comme « janv. » ou « févr. »).

> Contrairement à Excel, les fonctions DAX gardent leur **nom anglais** dans la version française de Power BI (`YEAR` et non `ANNEE`). Par défaut, les arguments sont séparés par des **virgules** et les décimales s'écrivent avec un **point** ; selon les versions, une option des paramètres régionaux permet d'adopter les séparateurs locaux.

Les bornes sont écrites en dur. Pour qu'elles suivent les données, vous pouvez les calculer à partir des ventes, en couvrant des **années complètes** :

```dax
CALENDAR(
    DATE(YEAR(MIN(Ventes[Date])), 1, 1),
    DATE(YEAR(MAX(Ventes[Date])), 12, 31)
)
```

`CALENDARAUTO()` existe aussi : elle parcourt toutes les colonnes de dates du modèle et couvre automatiquement des années complètes. Méfiez-vous si le modèle contient des dates lointaines (une date de naissance, une date « 31/12/9999 » utilisée comme « sans fin ») : le calendrier s'étendrait sur des siècles.

La table de dates peut aussi être construite dans **Power Query** (avec la fonction M `List.Dates`) ou provenir d'un entrepôt de données. L'essentiel est le résultat : une ligne par jour, sans trou, sur des années complètes.

## Trier les mois dans le bon ordre

Placez `Dates[Mois]` sur l'axe d'un graphique : les mois apparaissent par ordre **alphabétique** (« avr. », « déc. », « févr. »…). Pour corriger :

1. sélectionnez la colonne **Mois** dans le volet **Données** ;
2. dans l'onglet contextuel **Outils de colonne**, cliquez sur **Trier par colonne** et choisissez **Numéro mois**.

Le même principe s'applique à tout libellé qui a un ordre logique (jours de la semaine, tranches « Petite / Moyenne / Grande »). La colonne `Année-Mois` au format `2026-01` se trie correctement d'elle-même.

## Marquer comme table de dates et relier

1. Sélectionnez la table `Dates`, puis **Outils de table > Marquer comme table de dates** et choisissez la colonne **Date**. Power BI vérifie que la colonne est de type date, sans doublon ni valeur vide.
2. Dans la vue **Modèle**, reliez `Dates[Date]` (côté 1) à `Ventes[Date]` (côté \*), en filtrage unique.
3. Masquez `Ventes[Date]` dans la vue rapport : on filtre désormais par la table `Dates`.

> Les deux colonnes doivent être de type **Date**. Si `Ventes[Date]` contenait des heures (Date/heure : 07/01/2026 14:32), la valeur ne correspondrait à aucune ligne de `Dates`, dont les heures valent minuit. Convertissez la colonne en **Date** dans Power Query avant le chargement.

## Une hiérarchie pour explorer

Dans le volet **Données**, faites un clic droit sur `Dates[Année]` > **Créer une hiérarchie**, puis ajoutez `Trimestre` et `Mois` à cette hiérarchie (clic droit sur chaque colonne > **Ajouter à la hiérarchie**). Glissée sur l'axe d'un graphique, la hiérarchie permet d'**explorer** (*drill down*) de l'année vers le trimestre puis le mois, comme vous le verrez au module 5.

## À retenir

- Une **table de dates** contient **tous les jours**, sans trou, sur des **années complètes** ; elle est indispensable à l'intelligence temporelle.
- Désactivez la **Date/heure automatique** quand vous utilisez votre propre table de dates.
- `CALENDAR(début, fin)` crée une ligne par jour ; `ADDCOLUMNS` y ajoute année, mois, trimestre…
- Les fonctions DAX gardent leur **nom anglais** ; les arguments sont séparés par des virgules par défaut.
- **Trier par colonne** remet les mois dans l'ordre ; **Marquer comme table de dates** puis une relation `Dates[Date]` 1 → \* `Ventes[Date]` complètent le modèle.

## Exercices

### Exercice 1 — Compter les jours

Combien de lignes contient `CALENDAR(DATE(2024, 1, 1), DATE(2024, 12, 31))` ? Et la table `Dates` de la leçon si l'on remplace la date de fin par le 30 avril 2026 ? Pourquoi cette seconde version est-elle déconseillée ?

```solution-text
2024 est bissextile : 366 lignes.
Du 01/01/2025 au 30/04/2026 : 365 jours (2025) + 120 jours (janvier 31 + février 28
+ mars 31 + avril 30) = 485 lignes.
Déconseillé : l'année 2026 est incomplète. Les fonctions d'intelligence temporelle
attendent des années complètes ; les comparaisons sur l'année entière et certains cumuls
donneraient des résultats trompeurs.
```

### Exercice 2 — Le trimestre

Avec la formule `"T" & ROUNDUP(MONTH([Date]) / 3, 0)`, quel trimestre obtient-on pour les ventes V010 (02/04/2025) et V021 (25/03/2026) ?

```solution-text
V010 : mois 4 → 4 / 3 = 1,33 → arrondi supérieur 2 → « T2 ».
V021 : mois 3 → 3 / 3 = 1 → « T1 ».
```

### Exercice 3 — Mois en toutes lettres

Vous voulez des noms de mois en français, complets et indépendants des paramètres régionaux. Écrivez l'expression de la colonne `Mois complet` avec la fonction `SWITCH`, qui renvoie la valeur associée au premier cas égal à l'expression testée.

```solution-dax
"Mois complet",
SWITCH(
    MONTH([Date]),
    1, "Janvier", 2, "Février", 3, "Mars", 4, "Avril",
    5, "Mai", 6, "Juin", 7, "Juillet", 8, "Août",
    9, "Septembre", 10, "Octobre", 11, "Novembre", 12, "Décembre"
)
-- À ajouter dans ADDCOLUMNS, puis : Trier par colonne > Numéro mois.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Calculer avec DAX
# ---------------------------------------------------------------------------
M4_L1 = r"""
## DAX en deux mots

**DAX** (*Data Analysis Expressions*) est le langage de formules du modèle Power BI. Il ressemble aux formules d'Excel (même signe `=`, fonctions `SUM`, `AVERAGE`, `IF`…), mais il ne travaille pas sur des **cellules** : il travaille sur des **tables** et des **colonnes** du modèle. On l'utilise pour créer trois choses : des **colonnes calculées**, des **mesures** et des **tables** (comme la table `Dates`).

> Les formules DAX de cette formation ont été relues avec soin mais n'ont pas pu être exécutées dans Power BI au moment de la rédaction ; tous les résultats chiffrés annoncés ont, eux, été recalculés à partir des données de la leçon 1 du module 1. Saisissez les formules dans votre fichier et comparez vos résultats.

## La colonne calculée : un calcul par ligne

Une **colonne calculée** ajoute une colonne à une table. Sa formule est évaluée **ligne par ligne**, au moment de l'actualisation, et le résultat est **stocké** dans le modèle. Pendant le calcul, DAX connaît la ligne en cours : c'est le **contexte de ligne**.

Exemple : le coût de chaque vente. Le coût unitaire est dans `Produits`, la quantité dans `Ventes`. Sélectionnez la table `Ventes`, puis **Modélisation > Nouvelle colonne** :

```dax
Coût = Ventes[Quantité] * RELATED(Produits[Coût])
```

`RELATED` suit la relation plusieurs-à-un depuis la ligne de vente vers **son** produit et en rapporte une valeur. Pour la vente V001 (20 × P01), `RELATED(Produits[Coût])` vaut 14 et la colonne vaut 280. `RELATED` fonctionne dans le sens faits → dimension (du côté \* vers le côté 1) ; la fonction `RELATEDTABLE` parcourt le sens inverse.

## La mesure : un calcul selon les filtres

Une **mesure** n'est pas stockée : elle est calculée **à la demande**, pour **chaque cellule** de chaque visuel, en tenant compte de tous les filtres qui s'appliquent à cette cellule (ligne et colonne de la matrice, segments, volet Filtres). C'est le **contexte de filtre**, que la leçon suivante approfondit.

Créez une mesure avec **Accueil > Nouvelle mesure** (ou **Modélisation > Nouvelle mesure**). Elle s'enregistre dans la table sélectionnée ; vous pourrez la déplacer avec **Outils de mesure > Table d'accueil**.

```dax
CA = SUM(Ventes[Montant])
```

La même formule donne 3 651 € dans la cellule 2025 d'une matrice, 4 473 € dans la cellule 2026, et 8 124 € dans la ligne Total : la mesure ne change pas, c'est le contexte qui change.

| | Colonne calculée | Mesure |
|---|---|---|
| Calculée | à l'actualisation, ligne par ligne | à l'affichage, pour chaque cellule |
| Stockée | oui (occupe de la mémoire) | non |
| Réagit aux segments | non (la valeur d'une ligne est fixe) | oui |
| Usage typique | une valeur à **filtrer ou regrouper** (tranche de montant, coût d'une ligne) | un **résultat** à afficher (total, moyenne, ratio) |
| Notation conseillée | `Table[Colonne]` | `[Mesure]`, sans nom de table |

> En cas de doute, écrivez une **mesure**. Une colonne calculée ne se justifie que si vous devez **filtrer, regrouper ou trier** par son résultat, ou si le calcul ne peut se faire qu'avant l'agrégation. Et quand le calcul est simple et ligne à ligne, Power Query est souvent un meilleur endroit (comme pour `Montant` au module 2).

## Les fonctions d'agrégation essentielles

Voici les mesures de base de Lumen Café :

```dax
CA = SUM(Ventes[Montant])
Quantité vendue = SUM(Ventes[Quantité])
Nb ventes = COUNTROWS(Ventes)
Panier moyen = AVERAGE(Ventes[Montant])
Clients actifs = DISTINCTCOUNT(Ventes[IdClient])
Coût total = SUM(Ventes[Coût])
Marge = [CA] - [Coût total]
Taux de marge = DIVIDE([Marge], [CA])
```

| Fonction | Rôle |
|---|---|
| `SUM(colonne)` | somme des valeurs |
| `AVERAGE(colonne)` | moyenne arithmétique |
| `COUNTROWS(table)` | nombre de lignes de la table (après filtres) |
| `DISTINCTCOUNT(colonne)` | nombre de valeurs **différentes** |
| `DIVIDE(numérateur, dénominateur [, valeur_alternative])` | division sûre : renvoie une valeur vide (ou la valeur alternative) si le dénominateur est nul ou vide |

Une mesure peut en réutiliser d'autres (`[CA] - [Coût total]`) : écrivez des briques simples, puis combinez-les.

Résultat dans une matrice avec `Dates[Année]` en lignes (format des mesures réglé dans **Outils de mesure** : devise pour les montants, pourcentage pour le taux) :

| Année | CA | Quantité vendue | Nb ventes | Panier moyen | Clients actifs | Coût total | Marge | Taux de marge |
|---|---|---|---|---|---|---|---|---|
| 2025 | 3 651 € | 170 | 12 | 304,25 € | 6 | 2 077 € | 1 574 € | 43,11 % |
| 2026 | 4 473 € | 211 | 12 | 372,75 € | 6 | 2 535 € | 1 938 € | 43,33 % |
| **Total** | **8 124 €** | **381** | **24** | **338,50 €** | **6** | **4 612 €** | **3 512 €** | **43,23 %** |

Observez deux points importants :

1. **Clients actifs** vaut 6 en 2025, 6 en 2026… et **6** au total, pas 12. La ligne Total n'est pas la somme des lignes : la mesure est **recalculée** sur l'ensemble des ventes, et les mêmes 6 clients ont acheté les deux années. C'est exactement ce que l'on veut.
2. Le **taux de marge total** (43,23 %) n'est pas la moyenne des deux taux : c'est 3 512 / 8 124. Les ratios se calculent toujours à partir des totaux, jamais en moyennant des pourcentages.

## DIVIDE plutôt que la barre oblique

`[Marge] / [CA]` fonctionne, mais si le chiffre d'affaires est nul pour une cellule, l'opérateur `/` peut produire une valeur infinie ou une erreur. `DIVIDE([Marge], [CA])` renvoie simplement une **valeur vide**, que les visuels n'affichent pas. Le troisième argument facultatif fixe une autre valeur de repli : `DIVIDE([Marge], [CA], 0)`.

## Mesures implicites et mesures explicites

Si vous glissez la colonne `Ventes[Montant]` directement dans un visuel, Power BI crée une **mesure implicite** (« Somme de Montant »). C'est rapide, mais déconseillé : impossible de la réutiliser dans une autre formule, son nom est peu parlant et certaines fonctionnalités l'ignorent. Prenez l'habitude des **mesures explicites**, et masquez les colonnes numériques brutes de la table de faits une fois vos mesures écrites.

> Astuce d'organisation : créez une table vide nommée `Mesures` (**Accueil > Entrer des données**, puis supprimez la colonne inutile après y avoir déplacé vos mesures) pour regrouper toutes les mesures au même endroit dans le volet **Données**.

## À retenir

- Une **colonne calculée** est évaluée **ligne par ligne** à l'actualisation et stockée ; une **mesure** est calculée **à l'affichage**, selon les filtres de chaque cellule.
- `RELATED` rapporte, depuis une ligne de faits, une valeur de la dimension reliée.
- Les mesures de base : `SUM`, `AVERAGE`, `COUNTROWS`, `DISTINCTCOUNT` ; `DIVIDE` pour les ratios.
- Le total d'une mesure est **recalculé**, pas additionné : un comptage distinct ou un ratio total n'est pas la somme ou la moyenne des lignes.
- Préférez les **mesures explicites** aux mesures implicites.

## Exercices

### Exercice 1 — La région Sud en 2026

Avec un segment Région = Sud et un segment Année = 2026, quelles valeurs affichent les mesures `CA`, `Nb ventes`, `Clients actifs` et `Panier moyen` ?

```solution-text
Ventes du Sud en 2026 : V014 (C02, 630), V017 (C05, 210), V018 (C02, 225), V023 (C05, 720).
CA = 630 + 210 + 225 + 720 = 1 785 €
Nb ventes = 4
Clients actifs = 2 (C02 et C05, chacun deux fois)
Panier moyen = 1 785 / 4 = 446,25 €
```

### Exercice 2 — Colonne ou mesure ?

Pour chaque besoin, choisissez colonne calculée ou mesure : a) le nombre moyen d'articles par vente ; b) une tranche « Petite / Moyenne / Grande » utilisée comme axe d'un graphique ; c) le pourcentage de marge par catégorie.

```solution-text
a) Mesure : Articles par vente = DIVIDE([Quantité vendue], [Nb ventes]).
   Résultat global : 381 / 24 = 15,875.
b) Colonne (calculée en DAX ou, mieux, conditionnelle dans Power Query) : on doit
   regrouper par sa valeur, elle sert d'axe.
c) Mesure : un ratio doit être recalculé pour chaque catégorie et pour le total
   (Taux de marge = DIVIDE([Marge], [CA])).
```

### Exercice 3 — Quantité moyenne

Écrivez une mesure `Quantité moyenne` qui renvoie la quantité moyenne par vente, de deux façons différentes. Donnez sa valeur pour 2025.

```solution-dax
Quantité moyenne = AVERAGE(Ventes[Quantité])
-- ou
Quantité moyenne = DIVIDE([Quantité vendue], [Nb ventes])
-- 2025 : 170 / 12 = 14,17 (arrondi à deux décimales)
```
"""

M4_L2 = r"""
## Le contexte de filtre

Chaque cellule d'un visuel est calculée dans un **contexte de filtre** : l'ensemble des filtres qui s'appliquent à elle. Dans une matrice avec `Produits[Catégorie]` en lignes et `Dates[Année]` en colonnes, la cellule « Café / 2026 » est calculée avec deux filtres : Catégorie = Café **et** Année = 2026. S'y ajoutent les segments de la page et les filtres du volet **Filtres**.

| Catégorie | 2025 | 2026 | Total |
|---|---|---|---|
| Accessoires | 465 € | 525 € | 990 € |
| Café | 2 772 € | 3 408 € | 6 180 € |
| Thé | 414 € | 540 € | 954 € |
| **Total** | **3 651 €** | **4 473 €** | **8 124 €** |

La mesure `[CA]` ne sait rien de tout cela : elle additionne simplement les ventes **visibles** dans le contexte de la cellule. Pour qu'une mesure calcule **autre chose** que ce que le contexte impose, il faut **modifier** ce contexte : c'est le rôle de `CALCULATE`.

## CALCULATE : modifier les filtres

```dax
CALCULATE(<expression>, <filtre1>, <filtre2>, …)
```

`CALCULATE` évalue l'expression dans un contexte de filtre **modifié** par les arguments suivants. Exemple :

```dax
CA Café = CALCULATE([CA], Produits[Catégorie] = "Café")
```

Le filtre `Produits[Catégorie] = "Café"` **remplace** tout filtre existant sur la colonne Catégorie. Dans la matrice par catégorie (colonne Total) :

| Catégorie | CA | CA Café |
|---|---|---|
| Accessoires | 990 € | 6 180 € |
| Café | 6 180 € | 6 180 € |
| Épicerie | | 6 180 € |
| Thé | 954 € | 6 180 € |
| **Total** | **8 124 €** | **6 180 €** |

Deux remarques :

- sur chaque ligne, `CA Café` ignore la catégorie de la ligne puisqu'il la remplace par « Café » ; les **autres** filtres (l'année, un segment de région) sont en revanche **conservés** ;
- la ligne **Épicerie** apparaît ! Le produit P07 n'a aucune vente, donc `[CA]` est vide, mais `CA Café` ne l'est pas : la matrice affiche une ligne dès qu'**une** mesure est non vide.

> Pour **combiner** le filtre avec celui de la ligne au lieu de le remplacer, entourez-le de `KEEPFILTERS` : `CALCULATE([CA], KEEPFILTERS(Produits[Catégorie] = "Café"))` donne 6 180 € sur la ligne Café et une valeur vide sur les autres.

## ALL : retirer des filtres

`ALL(table)` ou `ALL(colonne)`, utilisé comme filtre de `CALCULATE`, **retire** les filtres sur la table ou la colonne. C'est la clé des calculs de **part du total** :

```dax
CA toutes catégories = CALCULATE([CA], ALL(Produits))
Part du CA = DIVIDE([CA], [CA toutes catégories])
```

| Catégorie | CA | CA toutes catégories | Part du CA |
|---|---|---|---|
| Accessoires | 990 € | 8 124 € | 12,19 % |
| Café | 6 180 € | 8 124 € | 76,07 % |
| Épicerie | | 8 124 € | |
| Thé | 954 € | 8 124 € | 11,74 % |
| **Total** | **8 124 €** | **8 124 €** | **100,00 %** |

Ajoutez un segment Année = 2026 : `ALL(Produits)` ne retire **que** les filtres sur `Produits` ; le filtre sur l'année reste actif. Le dénominateur devient 4 473 € et les parts deviennent Accessoires 11,74 %, Café 76,19 %, Thé 12,07 %.

La fonction `REMOVEFILTERS` a le même effet que `ALL` employé comme filtre de `CALCULATE`, avec un nom plus explicite. Et `ALLSELECTED` retire les filtres du visuel mais **garde** ceux des segments : pratique pour une « part du total visible ».

## FILTER : un filtre sur mesure

Les filtres simples (`Colonne = valeur`, `Colonne >= nombre`) couvrent la plupart des besoins. Quand la condition est plus complexe, notamment quand elle porte sur une **mesure**, on utilise `FILTER(table, condition)`, qui parcourt la table ligne par ligne et renvoie les lignes qui vérifient la condition.

Le chiffre d'affaires des « grandes ventes » (au moins 500 €) peut s'écrire de deux façons :

```dax
CA grandes ventes = CALCULATE([CA], Ventes[Montant] >= 500)
CA grandes ventes (FILTER) = CALCULATE([CA], FILTER(Ventes, Ventes[Montant] >= 500))
```

Toutes deux donnent 1 140 € en 2025, 2 478 € en 2026 et 3 618 € au total. Préférez la première : filtrer une colonne est plus efficace que parcourir une table de faits entière. Réservez `FILTER` aux conditions impossibles à écrire autrement, comme celle-ci : combien de clients dépassent 1 000 € de chiffre d'affaires ?

```dax
Clients > 1000 € = COUNTROWS(FILTER(Clients, [CA] > 1000))
```

`FILTER` parcourt les 6 clients et, **pour chacun**, évalue `[CA]`. Lorsqu'une mesure est appelée ainsi pendant le parcours d'une table, DAX transforme la ligne en cours en filtre (on parle de **transition de contexte**) : `[CA]` est donc le chiffre d'affaires **de ce client**, dans le contexte de la cellule. Résultats : 5 clients sur la période totale (seule L'Escale, 957 €, reste sous le seuil), 1 client en 2025 (Brasserie du Port, 1 140 €) et une valeur **vide** en 2026, où aucun client n'atteint 1 000 € (`COUNTROWS` d'une table vide renvoie une valeur vide, pas zéro).

## Les itérateurs et RELATED

`SUM` additionne une colonne existante. Les fonctions **itératrices** comme `SUMX(table, expression)` calculent une expression **pour chaque ligne**, puis additionnent. Avec `RELATED`, elles rendent la colonne calculée `Coût` de la leçon précédente inutile :

```dax
Coût total = SUMX(Ventes, Ventes[Quantité] * RELATED(Produits[Coût]))
```

Résultat identique : 2 077 € en 2025, 2 535 € en 2026, 4 612 € au total, sans colonne stockée. `AVERAGEX`, `MINX`, `MAXX` et `COUNTX` fonctionnent sur le même principe.

## Les variables : VAR et RETURN

Une mesure longue devient lisible avec des **variables** :

```dax
Taux de marge =
VAR ca = [CA]
VAR cout = SUMX(Ventes, Ventes[Quantité] * RELATED(Produits[Coût]))
RETURN
    DIVIDE(ca - cout, ca)
```

- `VAR nom = expression` calcule une valeur **une seule fois** et lui donne un nom ;
- `RETURN` indique le résultat de la mesure ;
- le code est plus clair, plus facile à déboguer (renvoyez temporairement une variable après `RETURN` pour vérifier sa valeur) et souvent plus rapide, car une expression utilisée deux fois n'est calculée qu'une fois.

Résultats : 43,11 % en 2025, 43,33 % en 2026, 43,23 % au total, comme à la leçon précédente.

> Piège classique : une variable est calculée **là où elle est définie**, puis figée. `VAR ca = [CA] RETURN CALCULATE(ca, Produits[Catégorie] = "Café")` renvoie le chiffre d'affaires **de toutes les catégories** : `CALCULATE` ne peut plus modifier une valeur déjà calculée. Écrivez `CALCULATE([CA], …)` directement.

## À retenir

- Chaque cellule est calculée dans un **contexte de filtre** : lignes, colonnes, segments, volet Filtres.
- `CALCULATE(expression, filtres…)` modifie ce contexte ; un filtre sur une colonne **remplace** le filtre existant sur cette colonne (`KEEPFILTERS` pour combiner).
- `ALL` / `REMOVEFILTERS` retirent des filtres : base des calculs de **part du total**.
- `FILTER` parcourt une table ; réservez-le aux conditions complexes, par exemple sur une mesure (**transition de contexte**).
- `SUMX` et les autres itérateurs, avec `RELATED`, calculent ligne par ligne puis agrègent.
- `VAR … RETURN` rend les mesures lisibles ; une variable est calculée une fois, puis figée.

## Exercices

### Exercice 1 — Part de chaque région en 2026

Écrivez une mesure `Part région` qui donne la part de chaque région dans le chiffre d'affaires, puis donnez ses valeurs avec un segment Année = 2026.

```solution-dax
Part région =
DIVIDE([CA], CALCULATE([CA], ALL(Clients[Région])))
-- Année 2026 (total 4 473 €) :
-- Nord 1 380 / 4 473 = 30,85 %
-- Ouest 1 308 / 4 473 = 29,24 %
-- Sud 1 785 / 4 473 = 39,91 %
-- (ALL(Clients) conviendrait aussi ; le segment Année n'est pas retiré.)
```

### Exercice 2 — Trouver l'erreur

Cette mesure devait donner le chiffre d'affaires de la région Nord ; elle affiche pourtant le chiffre d'affaires de toutes les régions. Pourquoi ? Corrigez-la et donnez sa valeur sur la période totale.

```dax
CA Nord =
VAR total = [CA]
RETURN CALCULATE(total, Clients[Région] = "Nord")
```

```solution-dax
CA Nord = CALCULATE([CA], Clients[Région] = "Nord")
-- La variable total est calculée AVANT CALCULATE, dans le contexte d'origine :
-- CALCULATE ne peut plus la modifier.
-- Valeur : 1 110 € (2025) + 1 380 € (2026) = 2 490 €.
```

### Exercice 3 — Grandes ventes par région

En vous servant de la mesure `CA grandes ventes`, donnez sa valeur pour chaque région sur la période totale. Quelle région n'en a aucune ?

```solution-text
Ventes d'au moins 500 € : V002 (C02, 540), V008 (C02, 600), V013 (C01, 600),
V014 (C02, 630), V020 (C06, 528), V023 (C05, 720).
Nord : 600 € (V013)
Ouest : 528 € (V020)
Sud : 540 + 600 + 630 + 720 = 2 490 €
Total : 3 618 €. Toutes les régions en ont au moins une ; sur la seule année 2025,
en revanche, seul le Sud a des grandes ventes (1 140 €).
```
"""

M4_L3 = r"""
## L'intelligence temporelle

« Où en sommes-nous depuis le 1er janvier ? », « Faisons-nous mieux que l'an dernier ? », « Et par rapport au mois précédent ? » : ces questions reviennent dans tous les tableaux de bord. DAX propose une famille de fonctions d'**intelligence temporelle** (*time intelligence*) qui y répondent en quelques mots.

Elles reposent sur trois conditions, mises en place au module 3 :

1. une **table de dates** continue, sur des années complètes ;
2. **marquée** comme table de dates ;
3. **reliée** à la table de faits.

Les fonctions prennent toujours en argument la colonne de dates **de la table de dates** (`Dates[Date]`), jamais `Ventes[Date]`.

## Le cumul depuis le début de l'année : TOTALYTD

```dax
CA cumul annuel = TOTALYTD([CA], Dates[Date])
```

`TOTALYTD` (*year to date*) calcule l'expression du 1er janvier jusqu'à la dernière date du contexte. Dans une matrice avec `Dates[Année]` et `Dates[Mois]` en lignes, pour l'année 2026 :

| Mois 2026 | CA | CA cumul annuel |
|---|---|---|
| janvier | 1 410 € | 1 410 € |
| février | 915 € | 2 325 € |
| mars | 1 158 € | 3 483 € |
| avril | 990 € | 4 473 € |

Le cumul repart de zéro chaque 1er janvier : en 2025, il vaut 1 170 € en janvier, 1 854 € en février, 2 964 € en mars et 3 651 € en avril.

Pour un exercice comptable qui ne finit pas le 31 décembre, un dernier argument précise la date de fin d'année sous forme de texte « mois/jour » : `TOTALYTD([CA], Dates[Date], "6/30")` pour un exercice clos le 30 juin. Les fonctions `TOTALQTD` et `TOTALMTD` font de même pour le trimestre et le mois.

> Piège d'affichage : le cumul de mai à décembre 2026 vaut toujours 4 473 € (rien n'a été vendu, mais le cumul ne disparaît pas). La matrice affiche donc des mois sans vente. Pour ne montrer le cumul que les mois qui ont des ventes : `CA cumul annuel = IF(NOT ISBLANK([CA]), TOTALYTD([CA], Dates[Date]))`. Un `IF` sans troisième argument renvoie une valeur vide quand la condition est fausse.

## Comparer à l'année précédente : SAMEPERIODLASTYEAR

```dax
CA N-1 = CALCULATE([CA], SAMEPERIODLASTYEAR(Dates[Date]))
```

`SAMEPERIODLASTYEAR` renvoie les dates du contexte **décalées d'un an en arrière**. Utilisée comme filtre de `CALCULATE`, elle donne le chiffre d'affaires de la même période l'année précédente : pour mars 2026, celui de mars 2025.

L'évolution en pourcentage s'écrit proprement avec des variables :

```dax
Évolution N-1 =
VAR ca = [CA]
VAR ca_n1 = [CA N-1]
RETURN
    DIVIDE(ca - ca_n1, ca_n1)
```

| Mois 2026 | CA | CA N-1 | Évolution N-1 |
|---|---|---|---|
| janvier | 1 410 € | 1 170 € | 20,51 % |
| février | 915 € | 684 € | 33,77 % |
| mars | 1 158 € | 1 110 € | 4,32 % |
| avril | 990 € | 687 € | 44,10 % |
| **Année 2026** | **4 473 €** | **3 651 €** | **22,51 %** |

Pour l'année 2025, `CA N-1` est **vide** : la table de dates ne contient pas 2024 et il n'y a aucune vente avant 2025. `DIVIDE` renvoie alors une valeur vide pour l'évolution, au lieu d'une erreur.

Le cumul de l'année précédente, utile pour comparer « à date », combine les deux idées :

```dax
CA cumul N-1 = CALCULATE([CA cumul annuel], SAMEPERIODLASTYEAR(Dates[Date]))
```

En avril 2026, il vaut 3 651 €, à comparer aux 4 473 € du cumul 2026.

## Décaler d'un intervalle : DATEADD

`DATEADD(Dates[Date], nombre, intervalle)` décale les dates du contexte d'un nombre de jours (`DAY`), de mois (`MONTH`), de trimestres (`QUARTER`) ou d'années (`YEAR`). Une valeur négative recule dans le temps.

```dax
CA mois précédent = CALCULATE([CA], DATEADD(Dates[Date], -1, MONTH))
```

| Mois 2026 | CA | CA mois précédent |
|---|---|---|
| janvier | 1 410 € | *(vide : aucune vente en décembre 2025)* |
| février | 915 € | 1 410 € |
| mars | 1 158 € | 915 € |
| avril | 990 € | 1 158 € |

`SAMEPERIODLASTYEAR(Dates[Date])` équivaut d'ailleurs à `DATEADD(Dates[Date], -1, YEAR)`.

> Sur la ligne **Total** d'une matrice, un calcul « mois précédent » n'a guère de sens : le contexte est l'année entière, décalée d'un mois. Masquez ce total ou réservez la mesure aux visuels mensuels. De façon générale, vérifiez toujours ce qu'affichent vos mesures sur les lignes de total.

## Récapitulatif

| Question | Mesure |
|---|---|
| Combien depuis le 1er janvier ? | `TOTALYTD([CA], Dates[Date])` |
| Combien sur la même période l'an dernier ? | `CALCULATE([CA], SAMEPERIODLASTYEAR(Dates[Date]))` |
| Combien le mois (trimestre, jour) précédent ? | `CALCULATE([CA], DATEADD(Dates[Date], -1, MONTH))` |
| Quelle progression ? | `DIVIDE([CA] - [CA N-1], [CA N-1])` |

Si un résultat paraît faux, vérifiez dans l'ordre : la relation `Dates` → `Ventes`, le marquage de la table de dates, l'utilisation de `Dates[Date]` (et non `Ventes[Date]`) dans la formule, et la présence d'un champ de la table `Dates` (et non de `Ventes`) dans le visuel.

## À retenir

- L'intelligence temporelle exige une **table de dates** complète, **marquée** et **reliée** ; on passe toujours `Dates[Date]` aux fonctions.
- `TOTALYTD` cumule depuis le 1er janvier (ou depuis le début de l'exercice indiqué).
- `SAMEPERIODLASTYEAR` dans `CALCULATE` donne la même période l'année précédente ; l'évolution se calcule avec `DIVIDE`.
- `DATEADD` décale d'un nombre de jours, mois, trimestres ou années.
- Vérifiez le comportement des mesures sur les **totaux** et sur les périodes **sans données**.

## Exercices

### Exercice 1 — Évolution par région

Avec un segment Année = 2026, donnez `CA`, `CA N-1` et `Évolution N-1` pour chaque région (ventes par région en 2025 : Nord 1 110 €, Ouest 789 €, Sud 1 752 €).

```solution-text
Nord : 1 380 € contre 1 110 € → (1 380 − 1 110) / 1 110 = 24,32 %
Ouest : 1 308 € contre 789 € → (1 308 − 789) / 789 = 65,78 %
Sud : 1 785 € contre 1 752 € → (1 785 − 1 752) / 1 752 = 1,88 %
Total : 4 473 € contre 3 651 € → 22,51 %
```

### Exercice 2 — Trimestre précédent

Écrivez une mesure `CA trimestre précédent`. Quelle valeur prend-elle pour le deuxième trimestre 2026, sachant que le T2 2026 ne contient que les ventes d'avril ?

```solution-dax
CA trimestre précédent = CALCULATE([CA], DATEADD(Dates[Date], -1, QUARTER))
-- T2 2026 → T1 2026 : janvier + février + mars 2026
-- 1 410 + 915 + 1 158 = 3 483 €
```

### Exercice 3 — Un cumul qui ne cumule pas

Un collègue a écrit `CA cumul annuel = TOTALYTD([CA], Ventes[Date])` et place `Dates[Mois]` en lignes de sa matrice. Le cumul semble égal au chiffre d'affaires du mois. Donnez deux erreurs possibles dans son modèle ou sa formule.

```solution-text
1. La formule utilise Ventes[Date] au lieu de Dates[Date] : les fonctions d'intelligence
   temporelle doivent recevoir la colonne de la table de dates (continue et marquée).
2. Si la relation Dates[Date] → Ventes[Date] n'existe pas (ou relie des colonnes de types
   différents, Date/heure contre Date), le filtre posé par Dates[Mois] n'atteint pas
   correctement les ventes.
Correction : TOTALYTD([CA], Dates[Date]), table Dates marquée et reliée à Ventes[Date].
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Visualiser, publier et partager
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Choisir le bon visuel

La formation Excel a présenté les grands principes du choix d'un graphique. Ils restent valables ; voici leur correspondance dans le volet **Visualisations** de Power BI (les noms peuvent légèrement varier selon la version) :

| Question posée | Visuel Power BI |
|---|---|
| Un chiffre clé (CA de l'année, taux de marge) | **Carte** (*card*), **Carte à plusieurs lignes**, **KPI** |
| Comparer des catégories | **Histogramme groupé** (barres verticales) ou **Graphique à barres groupées** (horizontal, idéal pour les libellés longs) |
| Une évolution dans le temps | **Graphique en courbes** |
| La part de chaque élément dans un total (peu d'éléments) | **Graphique en anneau** ou barres 100 % empilées |
| Croiser deux dimensions avec des chiffres précis | **Matrice** |
| Lister des lignes de détail | **Table** |
| Une répartition géographique | visuels cartographiques (**Carte**, **Carte choroplèthe**…), qui nécessitent des données géographiques fiables et peuvent être désactivés par l'administrateur |

> Attention à l'homonymie : en français, le visuel **Carte** (un grand chiffre, *card* en anglais) n'a rien à voir avec les visuels **cartographiques** (*map*). Survolez les icônes : l'info-bulle donne le nom exact.

Pour créer un visuel : cliquez sur une zone vide de la page, choisissez le visuel dans **Visualisations**, puis faites glisser les champs depuis le volet **Données** vers ses **zones** (**Axe X**, **Axe Y**, **Légende**, **Lignes**, **Colonnes**, **Valeurs**, **Info-bulles**…). Les mesures de vos modules précédents vont dans les zones de valeurs ; les colonnes des dimensions vont dans les axes, lignes et légendes.

## Cartes et KPI

Une **Carte** affiche une seule valeur en grand, par exemple `[CA]`. Avec un segment Année = 2026, elle affiche 4 473 €. Réglez dans **Format** l'unité d'affichage (« Aucun » pour voir 4 473 €, « Milliers » pour 4,47 k€) et le nombre de décimales.

Le visuel **KPI** ajoute une tendance et un objectif : valeur `[CA]`, axe de tendance `Dates[Mois]`, objectif `[CA N-1]`. Il colore la valeur selon que l'objectif est atteint ou non. Les versions récentes proposent aussi une **Carte (nouveau)** capable d'afficher plusieurs mesures côte à côte.

## Matrices

La **Matrice** est le tableau croisé dynamique de Power BI. Exemple : `Clients[Région]` puis `Clients[Client]` en **Lignes**, `Dates[Année]` en **Colonnes**, `[CA]` en **Valeurs** :

| Région | 2025 | 2026 | Total |
|---|---|---|---|
| Nord | 1 110 € | 1 380 € | 2 490 € |
| Ouest | 789 € | 1 308 € | 2 097 € |
| Sud | 1 752 € | 1 785 € | 3 537 € |
| **Total** | **3 651 €** | **4 473 €** | **8 124 €** |

Les icônes en haut ou au survol du visuel permettent de **développer** un niveau (afficher les clients sous chaque région) ou d'**explorer** (*drill down*) : clic sur Sud → Brasserie du Port (1 140 € puis 855 €) et Soleil Gourmand (612 € puis 930 €). Dans **Format > Sous-totaux**, vous choisissez d'afficher ou non les totaux de lignes et de colonnes. Plusieurs mesures peuvent figurer en valeurs (`[CA]`, `[Évolution N-1]`) ; une option de la section **Valeurs** du volet Format (*Switch values to rows* en anglais) les place en lignes plutôt qu'en colonnes.

## Segments

Un **segment** (*slicer*) est un filtre visible sur la page. Ajoutez un visuel **Segment** et placez-y `Dates[Année]`, puis un second avec `Produits[Catégorie]`.

- Dans **Format > Paramètres du segment**, choisissez le style : liste verticale, vignettes, liste déroulante ; et la sélection : unique ou multiple (Ctrl+clic pour sélectionner plusieurs valeurs), avec ou sans option « Tout sélectionner ».
- Un segment sur une colonne de dates peut s'afficher sous forme de **curseur** (entre deux dates).
- **Affichage > Synchroniser les segments** permet d'appliquer un même segment sur plusieurs pages du rapport.

> Un segment filtre la page. Le volet **Filtres** offre trois niveaux supplémentaires, invisibles pour le lecteur si vous le souhaitez : filtres **sur ce visuel**, **sur cette page**, **sur toutes les pages**. Utilisez les segments pour ce que le lecteur doit choisir, le volet Filtres pour les règles fixes (par exemple exclure une catégorie de test).

## Les interactions entre visuels

Cliquez sur la barre **Sud** d'un histogramme : les autres visuels de la page réagissent. Une carte `[CA]` affiche alors 3 537 € (ou 1 785 € si le segment Année est sur 2026). C'est le **filtrage croisé** entre visuels, l'une des grandes forces de Power BI.

Chaque visuel peut réagir de trois façons, réglables : sélectionnez le visuel **source** (celui sur lequel on clique), puis **Format > Modifier les interactions**. Une petite icône apparaît sur chaque autre visuel :

| Icône | Effet sur le visuel cible |
|---|---|
| **Filtrer** | il n'affiche plus que les données de la sélection |
| **Mettre en surbrillance** | il garde toutes les données mais met en valeur la part de la sélection (par défaut pour de nombreux graphiques) |
| **Aucun** | il ignore la sélection |

Exemple : un graphique en courbes « CA par mois » que vous voulez toujours voir complet, quelle que soit la région cliquée : réglez-le sur **Aucun** depuis l'histogramme des régions. Pensez à cliquer de nouveau sur **Modifier les interactions** pour quitter ce mode.

## Les info-bulles

Au survol d'un point, Power BI affiche une **info-bulle** avec les valeurs du visuel. Pour l'enrichir, faites glisser d'autres champs ou mesures dans la zone **Info-bulles** du visuel : par exemple `[Clients actifs]` et `[Taux de marge]` sur l'histogramme des régions.

Plus ambitieux, une **page d'info-bulle** : une petite page de rapport affichée au survol.

1. Créez une nouvelle page, nommez-la « Info Région ».
2. Dans **Format** de la page (sans visuel sélectionné), section **Informations sur la page**, activez l'option qui autorise son utilisation comme info-bulle ; dans **Paramètres du canevas**, choisissez le type **Info-bulle** (petite taille).
3. Placez-y deux ou trois visuels compacts : une carte `[CA]`, une carte `[Évolution N-1]`, un mini-graphique par catégorie.
4. Sur l'histogramme de la page principale, dans **Format > Propriétés générales > Info-bulles** (emplacement variable selon la version), choisissez le type **Page de rapport** et la page « Info Région ».

Au survol de la barre Sud, la mini-page s'affiche, filtrée sur le Sud.

## La mise en forme conditionnelle

Dans une matrice ou une table, la **mise en forme conditionnelle** colore les cellules selon leur valeur. Sélectionnez le visuel, puis **Format > Éléments de cellule** : choisissez la série (par exemple `Évolution N-1`) et activez **Couleur d'arrière-plan**, **Couleur de police**, **Barres de données** ou **Icônes**. Le bouton **fx** ouvre les réglages :

- **Dégradé** : une couleur pour la valeur minimale, une pour la maximale ;
- **Règles** : par exemple, si la valeur est inférieure à 0 → rouge ; de 0 à moins de 0,05 → orange ; à partir de 0,05 → vert ;
- **Valeur du champ** : la couleur est donnée par une mesure qui renvoie un code couleur (par exemple `"#2E7D32"`).

Sur nos régions en 2026, les règles ci-dessus coloreraient le Sud (1,88 %) en orange, le Nord (24,32 %) et l'Ouest (65,78 %) en vert.

> Les **pourcentages** s'expriment en décimales dans les règles (5 % = 0,05) lorsque le type de règle porte sur le **nombre**. Une option permet aussi de saisir des bornes en **pourcentage** de la plage des valeurs, ce qui n'est pas la même chose : vérifiez le menu déroulant à côté de chaque borne.

Ne comptez pas **uniquement** sur la couleur : environ un homme sur douze perçoit mal certaines couleurs, notamment le rouge et le vert. Ajoutez des **icônes** (flèches) ou affichez la valeur elle-même.

## À retenir

- Choisissez le visuel selon la **question** : carte pour un chiffre, barres pour comparer, courbes pour une évolution, matrice pour croiser.
- La **matrice** est le TCD de Power BI : lignes, colonnes, valeurs, exploration et sous-totaux.
- Les **segments** filtrent la page ; le volet **Filtres** agit au niveau du visuel, de la page ou du rapport.
- **Format > Modifier les interactions** règle, pour chaque visuel cible, **Filtrer**, **Mettre en surbrillance** ou **Aucun**.
- Les **info-bulles** s'enrichissent de champs ou d'une **page d'info-bulle** ; la **mise en forme conditionnelle** colore selon des règles ; ajoutez-y des icônes pour ne pas dépendre de la seule couleur.

## Exercices

### Exercice 1 — Quel visuel ?

Proposez un visuel pour : a) le taux de marge de l'année ; b) le chiffre d'affaires de chacun des 7 produits ; c) le CA mensuel 2026 comparé à 2025 ; d) le CA par région et par trimestre avec les valeurs exactes.

```solution-text
a) Une Carte (ou un KPI si l'on veut une tendance et un objectif).
b) Un graphique à barres groupées horizontal, trié par valeur décroissante
   (les noms de produits sont longs ; P07, sans vente, n'apparaîtra pas).
c) Un graphique en courbes avec Dates[Mois] en axe et deux mesures, [CA] et [CA N-1]
   (avec un filtre Année = 2026).
d) Une matrice : Région en lignes, Trimestre en colonnes, [CA] en valeurs.
```

### Exercice 2 — Lire une matrice explorée

Dans la matrice Région × Année, vous développez la région Ouest. Quelles lignes et quelles valeurs apparaissent ?

```solution-text
Ouest
  Café des Arts : 2025 → 510 € (V003 150 + V009 360) ; 2026 → 630 € (V015 180 + V021 450) ; total 1 140 €
  L'Escale      : 2025 → 279 € (V006 144 + V012 135) ; 2026 → 678 € (V020 528 + V024 150) ; total 957 €
Sous-total Ouest : 789 € ; 1 308 € ; 2 097 €.
```

### Exercice 3 — Régler les interactions

Votre page contient un histogramme « CA par région », une carte « CA » et une courbe « CA par mois ». Vous voulez : un clic sur une région filtre la carte, mais la courbe reste toujours complète. Décrivez les réglages.

```solution-text
1. Sélectionner l'histogramme (le visuel source).
2. Format > Modifier les interactions.
3. Sur la carte : icône Filtrer (comportement par défaut pour une carte).
4. Sur la courbe : icône Aucun.
5. Cliquer de nouveau sur Modifier les interactions pour quitter le mode d'édition.
```
"""

M5_L2 = r"""
## Concevoir un rapport lisible

Un rapport n'est pas une collection de graphiques : c'est une **réponse** à des questions précises, pour un public précis. Avant de placer le premier visuel, écrivez en une phrase l'objectif de chaque page (« Le directeur commercial voit en 10 secondes si 2026 fait mieux que 2025, et où »).

**Hiérarchie visuelle.** Le regard parcourt une page de haut en bas et de gauche à droite.

- En **haut** : le titre de la page et les **chiffres clés** (cartes : CA, évolution, marge, clients actifs).
- Au **milieu** : les visuels qui expliquent (évolution mensuelle, répartition par région).
- En **bas** ou sur une autre page : le **détail** (matrice, table).
- Les **segments** regroupés dans un bandeau, toujours au même endroit d'une page à l'autre.

**Sobriété.** Visez quelques visuels par page, cinq à huit au plus pour une page de synthèse. Supprimez ce qui n'aide pas à répondre : quadrillages superflus, légendes inutiles (un seul indicateur), effets 3D, décimales sans intérêt. Alignez les visuels (**Format > Aligner**, **Distribuer**) et gardez des marges régulières.

**Titres qui disent quelque chose.** Remplacez « Somme de Montant par Région » par « Chiffre d'affaires par région ». Mieux, un titre peut énoncer le message : « Le Sud reste la première région ».

**Couleurs.** Choisissez un **thème** (**Affichage > Thèmes**, puis **Personnaliser le thème actuel** pour définir vos couleurs et polices) et tenez-vous-y. Une couleur neutre pour l'essentiel des données, **une couleur d'accent** pour ce qui mérite l'attention. Une même catégorie garde la même couleur dans tous les visuels. Réservez le vert à ce qui est positif et le rouge à ce qui est négatif, et ne les utilisez pas comme simples décorations.

## Accessibilité

Un rapport doit être utilisable par tous, y compris avec un lecteur d'écran ou au clavier.

| Bonne pratique | Où la régler |
|---|---|
| **Texte de remplacement** pour chaque visuel (une phrase qui résume ce qu'il montre) | **Format > Général > Texte de remplacement** |
| **Ordre de tabulation** logique (titre, cartes, graphiques, détail) | **Affichage > Sélection**, onglet **Ordre de tabulation** |
| **Contraste** suffisant entre texte et fond, taille de police lisible | thème, **Format** de chaque visuel |
| Information **jamais portée par la seule couleur** | icônes, étiquettes de données, motifs |
| **Titres** explicites et page de garde ou mode d'emploi | zones de texte, titres des visuels |

Testez la navigation au clavier : dans le rapport, **Tab** passe d'un visuel à l'autre, et Power BI propose des raccourcis (comme afficher les données d'un visuel sous forme de tableau) listés dans l'aide.

## Signets et navigation

Un **signet** (*bookmark*) enregistre l'**état** d'une page : filtres, segments, tri, visuels affichés ou masqués. Il permet de proposer des « vues » prêtes à l'emploi.

1. Réglez la page comme souhaité (par exemple, segment Année = 2026, catégorie Café).
2. **Affichage > Signets** ouvre le volet **Signets** ; cliquez sur **Ajouter** et renommez le signet « Café 2026 ».
3. Le menu **…** du signet permet de choisir ce qu'il mémorise : **Données** (filtres et segments), **Affichage** (visuels visibles ou masqués), **Page active**, et s'il s'applique à **tous les visuels** ou aux **visuels sélectionnés**.

Combinés au volet **Sélection** (**Affichage > Sélection**), qui permet de masquer ou d'afficher des visuels, les signets créent par exemple un bouton « Graphique / Tableau » qui bascule entre deux présentations des mêmes données.

**Boutons et navigation.** **Insérer > Boutons** propose des boutons (flèches, « Précédent », vierge…). Dans **Format > Action**, choisissez le type : **Précédent**, **Signet**, **Navigation de page**, **Extraction**… **Insérer > Boutons > Navigateur** crée en un clic un **navigateur de pages** (un bouton par page) ou un **navigateur de signets**. Dans Power BI Desktop, maintenez **Ctrl** en cliquant pour activer un bouton ; une fois publié, un simple clic suffit.

> Un bouton « Réinitialiser les filtres » est très apprécié des lecteurs : créez un signet de la page dans son état par défaut (option **Données** cochée) et reliez-le à un bouton.

## Publier dans le service

Enregistrez votre fichier `.pbix`, puis **Accueil > Publier**. Power BI demande de vous connecter et de choisir une **destination** : votre espace personnel (**Mon espace de travail**) ou un **espace de travail** partagé. La publication crée deux éléments dans le service :

- le **rapport** (les pages et visuels) ;
- le **modèle sémantique** (les données, les relations et les mesures ; il s'appelait **jeu de données** dans les versions plus anciennes).

Un espace de travail se partage entre collègues avec des **rôles** : **Administrateur**, **Membre**, **Contributeur** (ils peuvent modifier le contenu, avec des droits de gestion décroissants) et **Lecteur** (consultation seule). Pour un projet d'équipe, publiez dans un espace de travail partagé plutôt que dans votre espace personnel.

## Actualiser les données

En mode Importer, le modèle publié est une **photographie** des données au moment de la publication. Pour qu'il suive la source :

- **actualisation à la demande** : depuis le service, bouton d'actualisation du modèle sémantique ;
- **actualisation planifiée** : dans les **paramètres** du modèle sémantique, section **Actualisation planifiée**, activez-la et choisissez la fréquence, le fuseau horaire et les heures. Le nombre d'actualisations possibles par jour dépend de la licence ou de la capacité : vérifiez la documentation en vigueur.

Les **informations d'identification** de chaque source se renseignent dans les mêmes paramètres. Activez les **notifications d'échec** : une actualisation qui échoue (mot de passe expiré, fichier déplacé, colonne renommée) laisse le rapport afficher des données anciennes sans prévenir le lecteur.

## La passerelle de données

Le service Power BI fonctionne dans le cloud. Il peut joindre directement une source **en ligne** (SharePoint Online, OneDrive, une base hébergée dans le cloud), mais pas un fichier sur votre disque `C:\` ni un serveur du réseau interne de l'entreprise. Pour ces sources **locales** (*on-premises*), il faut une **passerelle de données locale** (*on-premises data gateway*) :

- un logiciel installé sur un ordinateur ou un serveur **allumé en permanence**, qui a accès aux sources ;
- il relaie les demandes d'actualisation du service vers la source, sans ouvrir de port entrant sur le réseau de l'entreprise ;
- le mode **standard** est géré par l'équipe informatique et partagé par plusieurs utilisateurs ; un mode **personnel** existe pour un usage individuel, avec des limites.

> Pour nos fichiers CSV, la solution la plus simple est souvent de les déposer dans une bibliothèque **SharePoint** ou un dossier **OneDrive** professionnel et de s'y connecter avec le connecteur correspondant : plus besoin de passerelle.

## Partager et gouverner

Plusieurs façons de donner accès à un rapport, du plus ponctuel au plus structuré :

| Moyen | Usage |
|---|---|
| **Partager** (bouton du rapport) | donner accès à quelques personnes à un rapport précis |
| **Rôle dans l'espace de travail** | collègues qui construisent ou consultent l'ensemble du contenu |
| **Application** (*app*) | publier un ensemble de rapports, avec une navigation soignée, vers un large public de lecteurs |
| **Intégration** dans Teams ou SharePoint | rendre le rapport visible là où l'équipe travaille déjà |

Bonnes pratiques de **gouvernance** :

- **principe du moindre privilège** : la plupart des personnes n'ont besoin que de lire (rôle Lecteur ou accès par une application) ;
- **séparer** développement et production (un espace de test, un espace de production ; les **pipelines de déploiement** automatisent ce passage dans certaines offres) ;
- **un modèle sémantique de référence**, partagé par plusieurs rapports, plutôt que dix copies des mêmes données qui finissent par diverger ; les modèles validés peuvent être **promus** ou **certifiés** ;
- **étiquettes de confidentialité** (Microsoft Purview, si votre organisation les utilise) pour signaler et protéger les données sensibles, y compris lors des exports ;
- **ne jamais** utiliser **Publier sur le web** pour des données internes : cette option rend le rapport accessible publiquement, sans authentification, à toute personne qui possède le lien. Beaucoup d'organisations la désactivent ;
- **documenter** : descriptions des mesures (champ **Description** dans les propriétés), page « À propos » indiquant la source et la date d'actualisation.

La sécurité au niveau des lignes (**RLS**), qui limite les données visibles selon la personne, est mise en place dans le mini-projet de la leçon suivante.

## Les performances

Un rapport lent est un rapport abandonné. L'**Analyseur de performances** (onglet **Affichage** ou **Optimiser** selon la version) enregistre le temps de chaque visuel quand vous cliquez sur **Démarrer l'enregistrement** puis **Actualiser les éléments visuels**. Il distingue le temps de la **requête DAX**, de l'**affichage du visuel** et des autres tâches, et permet de copier la requête pour l'analyser.

Les leviers les plus efficaces :

| Levier | Pourquoi |
|---|---|
| Ne charger que les **colonnes et lignes utiles** | moins de mémoire, actualisation plus rapide |
| Éviter les colonnes à **forte cardinalité** inutiles (horodatages à la seconde, identifiants de transaction non utilisés) | elles se compressent mal |
| Un **modèle en étoile**, relations **plusieurs-à-un**, filtrage **unique** | le moteur est optimisé pour ce schéma |
| **Mesures** plutôt que colonnes calculées quand c'est possible | rien à stocker |
| Moins de visuels par page | chaque visuel envoie au moins une requête |
| Désactiver la **Date/heure automatique** | supprime les tables cachées |
| Filtres et étapes **pliables** placés tôt dans Power Query | actualisation plus rapide avec une base de données |

## À retenir

- Une page = un objectif : chiffres clés en haut, explications au milieu, détail en bas ; peu de visuels, des titres parlants, un thème cohérent.
- Accessibilité : **texte de remplacement**, **ordre de tabulation**, contraste, jamais la couleur seule.
- Les **signets** mémorisent l'état d'une page ; avec les **boutons** et le **navigateur de pages**, ils construisent la navigation.
- **Publier** crée un rapport et un **modèle sémantique** ; l'**actualisation planifiée** et, pour les sources locales, la **passerelle** maintiennent les données à jour.
- Partage par **rôles**, **applications**, moindre privilège ; jamais **Publier sur le web** pour des données internes ; l'**Analyseur de performances** guide l'optimisation.

## Exercices

### Exercice 1 — Critiquer une page

Une page contient 14 visuels, dont 4 graphiques en anneau de 6 couleurs vives, des titres « Somme de Montant par IdClient » et aucun segment visible. Proposez quatre améliorations.

```solution-text
1. Réduire à 5 à 8 visuels, en déplaçant le détail sur une page dédiée.
2. Remplacer les anneaux par des barres triées (comparaison plus facile), avec une couleur
   neutre et une couleur d'accent.
3. Utiliser des mesures explicites et des champs de dimension lisibles (Client et non IdClient),
   avec des titres explicites : « Chiffre d'affaires par client ».
4. Ajouter un bandeau de segments (Année, Catégorie, Région) toujours au même endroit,
   et un bouton « Réinitialiser les filtres » relié à un signet.
(Bonus : texte de remplacement et ordre de tabulation pour l'accessibilité.)
```

### Exercice 2 — Faut-il une passerelle ?

Pour chaque source, indiquez si une passerelle de données locale est nécessaire à l'actualisation planifiée : a) un fichier Excel dans OneDrive professionnel ; b) un CSV sur le disque `C:\` d'un portable ; c) une base SQL Server sur un serveur du réseau de l'entreprise ; d) une base de données hébergée dans le cloud et accessible depuis Internet.

```solution-text
a) Non : OneDrive professionnel est une source en ligne.
b) Oui, et c'est fragile (le portable doit être allumé et connecté) : mieux vaut déplacer
   le fichier vers SharePoint ou OneDrive.
c) Oui : le serveur est dans le réseau interne, inaccessible depuis le cloud.
d) En général non : le service la joint directement (selon la configuration réseau et
   les règles de pare-feu de la base).
```

### Exercice 3 — Qui reçoit quel accès ?

L'équipe BI de Lumen Café compte 2 développeurs ; 3 responsables régionaux et le directeur doivent consulter le rapport. Proposez une organisation des accès.

```solution-text
- Un espace de travail « Ventes – Dev » : les 2 développeurs en Membre (ou Contributeur).
- Un espace de travail « Ventes – Prod » : les développeurs en Administrateur/Membre ;
  publication d'une application.
- Les 3 responsables et le directeur accèdent à l'application (ou au rôle Lecteur) :
  consultation seule, et la sécurité au niveau des lignes (leçon suivante) limite chaque
  responsable à sa région.
- Pas de « Publier sur le web ». Notifications d'échec d'actualisation envoyées aux développeurs.
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire, de bout en bout, le **tableau de bord des ventes de Lumen Café** : de trois fichiers bruts jusqu'à un rapport publié, où chaque responsable régional ne voit que sa région. Ce mini-projet mobilise toute la formation ; chaque étape renvoie au module concerné et donne des **résultats attendus** pour vous contrôler.

**Cahier des charges**

- Données : `produits.xlsx`, `clients.csv` (brut, à nettoyer), `ventes_2025.csv` et `ventes_2026.csv` (module 1, leçon 1).
- Modèle : une étoile `Ventes` / `Produits` / `Clients` / `Dates`.
- Mesures : chiffre d'affaires, marge, taux de marge, nombre de ventes, clients actifs, panier moyen, cumul annuel, N-1 et évolution.
- Page **Synthèse** : chiffres clés, évolution mensuelle, répartition par région et catégorie.
- Page **Détail** : matrice par client et par mois, accessible par extraction depuis la synthèse.
- Sécurité : trois rôles **Nord**, **Sud**, **Ouest**.
- Publication dans un espace de travail, actualisation planifiée.

## Étape 1 — Les requêtes (modules 1 et 2)

1. Importez les quatre fichiers avec **Transformer les données**. Typez les dates avec les paramètres régionaux **Français (France)**.
2. Nettoyez `Clients` (lignes vides, doublons sur IdClient, espaces, casse, C01, région de C05).
3. Ajoutez `Ventes 2025` et `Ventes 2026` dans une requête `Ventes` ; désactivez le chargement des deux requêtes annuelles.
4. Ajoutez la colonne personnalisée `Montant = [Quantité] * [Prix unitaire]`.
5. Renommez les étapes importantes et utilisez un paramètre `Dossier` pour le chemin des fichiers.

**Contrôles attendus** : `Produits` 7 lignes, `Clients` 6 lignes et 3 régions distinctes, `Ventes` 24 lignes, somme de `Montant` = **8 124 €**.

## Étape 2 — Le modèle (module 3)

1. Désactivez la **Date/heure automatique**.
2. Créez la table `Dates` avec `CALENDAR(DATE(2025, 1, 1), DATE(2026, 12, 31))` et ses colonnes (Année, Numéro mois, Mois, Trimestre) : **730 lignes**. Triez `Mois` par `Numéro mois`, marquez la table comme table de dates.
3. Créez trois relations plusieurs-à-un, filtrage unique :

```text
Produits[IdProduit]  1 ──── *  Ventes[IdProduit]
Clients[IdClient]    1 ──── *  Ventes[IdClient]
Dates[Date]          1 ──── *  Ventes[Date]
```

4. Masquez dans la vue rapport `Ventes[IdProduit]`, `Ventes[IdClient]`, `Ventes[Date]` et les colonnes numériques brutes une fois les mesures écrites.

## Étape 3 — Les mesures (module 4)

Créez une table `Mesures` et saisissez :

```dax
CA = SUM(Ventes[Montant])
Nb ventes = COUNTROWS(Ventes)
Clients actifs = DISTINCTCOUNT(Ventes[IdClient])
Panier moyen = DIVIDE([CA], [Nb ventes])
Coût total = SUMX(Ventes, Ventes[Quantité] * RELATED(Produits[Coût]))
Marge = [CA] - [Coût total]
Taux de marge = DIVIDE([Marge], [CA])
CA cumul annuel = IF(NOT ISBLANK([CA]), TOTALYTD([CA], Dates[Date]))
CA N-1 = CALCULATE([CA], SAMEPERIODLASTYEAR(Dates[Date]))
Évolution N-1 =
VAR ca = [CA]
VAR ca_n1 = [CA N-1]
RETURN DIVIDE(ca - ca_n1, ca_n1)
Part région = DIVIDE([CA], CALCULATE([CA], ALL(Clients[Région])))
```

Formatez les montants en devise sans décimale, le panier moyen avec deux décimales, les taux en pourcentage avec deux décimales.

**Résultats attendus** (matrice avec `Dates[Année]` en lignes, sans autre filtre) :

| Année | CA | Nb ventes | Clients actifs | Panier moyen | Marge | Taux de marge | CA N-1 | Évolution N-1 |
|---|---|---|---|---|---|---|---|---|
| 2025 | 3 651 € | 12 | 6 | 304,25 € | 1 574 € | 43,11 % | | |
| 2026 | 4 473 € | 12 | 6 | 372,75 € | 1 938 € | 43,33 % | 3 651 € | 22,51 % |
| **Total** | **8 124 €** | **24** | **6** | **338,50 €** | **3 512 €** | **43,23 %** | | |

> La ligne Total de `CA N-1` dépend du contexte de toute la période (2025 et 2026 décalées d'un an : seule 2025 contient des ventes, soit 3 651 €). Ce total n'a pas de sens métier : dans **Format > Sous-totaux**, ou en utilisant cette mesure seulement dans des visuels filtrés sur une année, évitez de l'afficher.

## Étape 4 — La page Synthèse (module 5)

Disposition suggérée, de haut en bas :

1. **Bandeau** : titre « Ventes Lumen Café — synthèse », segments `Dates[Année]` (sélection unique, 2026 par défaut) et `Produits[Catégorie]`.
2. **Quatre cartes** : `[CA]`, `[Évolution N-1]`, `[Taux de marge]`, `[Clients actifs]`. Pour 2026 : **4 473 €**, **22,51 %**, **43,33 %**, **6**.
3. **Graphique en courbes** « CA mensuel comparé à l'année précédente » : axe `Dates[Mois]`, valeurs `[CA]` et `[CA N-1]`. Pour 2026 : janvier 1 410 € contre 1 170 €, février 915 € contre 684 €, mars 1 158 € contre 1 110 €, avril 990 € contre 687 €.
4. **Histogramme** « CA par région » : Nord 1 380 €, Ouest 1 308 €, Sud 1 785 € en 2026 ; info-bulle enrichie de `[Évolution N-1]` et `[Part région]`.
5. **Graphique à barres** « CA par catégorie » : Café 3 408 €, Thé 540 €, Accessoires 525 € en 2026.

Réglez les interactions : un clic sur une région filtre les cartes et les barres de catégories, mais la courbe mensuelle reste en **surbrillance**. Ajoutez un bouton « Réinitialiser » relié à un signet de l'état par défaut, ainsi qu'un texte de remplacement pour chaque visuel.

## Étape 5 — La page Détail et l'extraction

1. Créez une page « Détail ».
2. Ajoutez une **matrice** : lignes `Clients[Région]` > `Clients[Client]`, colonnes `Dates[Mois]`, valeurs `[CA]`. Mise en forme conditionnelle en **barres de données** sur `[CA]`.
3. Ajoutez une **table** des ventes : `Dates[Date]`, `Clients[Client]`, `Produits[Produit]`, `[CA]`.
4. Dans le volet **Visualisations** de la page Détail, zone **Extraction** (*drill-through*), déposez `Clients[Région]`. Power BI ajoute automatiquement un bouton **Précédent** en haut à gauche.
5. Sur la page Synthèse, faites un clic droit sur la barre **Ouest** de l'histogramme > **Extraire** > **Détail**.

**Résultat attendu** (Année = 2026) : la page Détail s'ouvre filtrée sur l'Ouest. Café des Arts : janvier 180 €, mars 450 € ; L'Escale : mars 528 €, avril 150 € ; total Ouest **1 308 €**, dont 978 € en mars.

## Étape 6 — La sécurité au niveau des lignes (RLS)

La **sécurité au niveau des lignes** (*Row-Level Security*, RLS) filtre les données **selon la personne connectée**. Le filtre est appliqué par le moteur, avant tout calcul : un responsable régional ne peut ni voir, ni déduire les chiffres des autres régions, même en modifiant les filtres du rapport ou en exportant des données.

**Créer les rôles dans Desktop**

1. **Modélisation > Gérer les rôles**.
2. **Nouveau** (ou **Créer**) : nommez le rôle `Nord`.
3. Choisissez la table **Clients** et ajoutez le filtre : `[Région] = "Nord"`. Selon la version, l'éditeur propose une saisie guidée (colonne, opérateur, valeur) ou une zone d'expression DAX ; l'expression doit renvoyer vrai ou faux pour chaque ligne :

```dax
[Région] = "Nord"
```

4. Répétez pour `Sud` et `Ouest`, puis **Enregistrer**.

Le filtre posé sur `Clients` se **propage** à `Ventes` par la relation, exactement comme un segment : inutile de filtrer la table de faits.

**Tester dans Desktop** : **Modélisation > Afficher en tant que**, cochez le rôle **Nord**. Un bandeau rappelle que vous voyez le rapport « en tant que Nord ». **Résultats attendus** :

| Mesure | 2025 | 2026 |
|---|---|---|
| CA | 1 110 € | 1 380 € |
| Nb ventes | 4 | 4 |
| Clients actifs | 2 | 2 |
| Marge | 476 € | 596 € |
| Évolution N-1 | | 24,32 % |

- L'histogramme par région n'affiche plus qu'une barre : Nord.
- `[Part région]` vaut **100 %** : `ALL(Clients[Région])` retire les filtres du rapport, mais **jamais** la sécurité. Le rôle ne voit tout simplement pas les autres lignes.
- Le segment Catégorie affiche toujours Accessoires, Café, Épicerie et Thé : la table `Produits` n'est pas filtrée par le rôle (le filtre va de `Clients` vers `Ventes`, pas vers `Produits`).

> Le rôle filtre les **lignes**, pas les **objets** : un responsable du Nord voit qu'une région Sud existe si un libellé l'écrit en dur dans un titre. Évitez de tels textes, et testez chaque rôle avant publication.

**Affecter les personnes dans le service** : après publication, ouvrez le menu **…** du modèle sémantique > **Sécurité**. Pour chaque rôle, ajoutez les adresses des personnes ou, mieux, un **groupe** (par exemple le groupe des commerciaux du Nord). L'option **Tester en tant que rôle** permet de vérifier le résultat en ligne.

> Point essentiel : la RLS s'applique aux personnes qui **consultent** le contenu (rôle **Lecteur** de l'espace de travail, accès par une application ou par partage). Les **Administrateurs**, **Membres** et **Contributeurs** de l'espace de travail voient **toutes** les données. Ne donnez donc jamais un rôle d'édition à une personne qui ne doit voir que sa région.

## Étape 7 — Publier, actualiser, partager

Liste de contrôle :

- [ ] Fichier enregistré ; **Accueil > Publier** vers l'espace « Ventes – Prod ».
- [ ] Fichiers sources déplacés vers SharePoint ou OneDrive (sinon : passerelle de données locale).
- [ ] Identifiants de la source renseignés ; **actualisation planifiée** chaque matin ; notification d'échec activée.
- [ ] Membres affectés aux rôles Nord, Sud et Ouest ; test « en tant que rôle » effectué.
- [ ] Application publiée pour les 3 responsables et le directeur (le directeur, qui doit tout voir, est ajouté à un rôle sans filtre, par exemple `Direction`, avec une expression `TRUE()` sur `Clients`, ou bien reçoit un rôle d'espace de travail adapté).
- [ ] Analyseur de performances : aucun visuel anormalement lent.
- [ ] Page « À propos » : source des données, date de dernière actualisation, contact.

## Grille d'auto-évaluation

| Critère | Vérification |
|---|---|
| Données propres | 6 clients, 3 régions, 24 ventes, 8 124 € au total |
| Modèle | étoile, 3 relations \* : 1 unique, table de dates marquée de 730 lignes |
| Mesures | CA 2026 = 4 473 €, évolution 22,51 %, taux de marge 43,33 % |
| Lisibilité | titres parlants, 5 à 8 visuels par page, couleurs cohérentes, texte de remplacement |
| Navigation | extraction Synthèse → Détail, bouton de réinitialisation |
| Sécurité | rôle Nord : 1 380 € en 2026, part région 100 % |
| Publication | actualisation planifiée, accès en lecture seule pour les responsables |

## Pour aller plus loin

### Défi 1 — Une RLS dynamique

Créer un rôle par région ne passe pas à l'échelle avec 30 régions. Ajoutez une table `Responsables` (colonnes `Email`, `Région`) et un **seul** rôle dont le filtre sur `Clients` utilise l'adresse de la personne connectée, renvoyée par la fonction `USERPRINCIPALNAME()`.

```solution-dax
-- Table Responsables (fictive) :
--   nadia.nord@exemple.fr | Nord
--   samuel.sud@exemple.fr | Sud
--   olivia.ouest@exemple.fr | Ouest
-- Rôle « Responsable régional », filtre sur la table Clients :
[Région] = LOOKUPVALUE(
    Responsables[Région],
    Responsables[Email], USERPRINCIPALNAME()
)
-- Une personne absente de la table ne voit aucune ligne (LOOKUPVALUE renvoie vide).
-- Si une personne peut gérer plusieurs régions, LOOKUPVALUE échoue : on utilise alors
-- un filtre du type
--   [Région] IN CALCULATETABLE(VALUES(Responsables[Région]),
--                              Responsables[Email] = USERPRINCIPALNAME())
-- Test dans Desktop : Afficher en tant que > cocher « Autre utilisateur » et saisir l'adresse.
```

### Défi 2 — Comparer aux objectifs

Chargez la table `Objectifs` dépivotée au module 2 (Région, Mois, Objectif, pour janvier à avril 2026). Comment la relier au modèle, et quel taux d'atteinte obtenez-vous par région ?

```solution-text
Les objectifs ont un grain Région × Mois, différent de celui des ventes. Approche simple :
- créer une petite dimension Régions (Nord, Sud, Ouest) reliée en 1 → * à Clients[Région]
  et à Objectifs[Région] ;
- ajouter à Objectifs une colonne de date (le 1er du mois) reliée à Dates[Date] ;
- mesures : Objectif = SUM(Objectifs[Objectif]) ; Taux d'atteinte = DIVIDE([CA], [Objectif]).
Résultats sur janvier–avril 2026 :
  Nord : 1 380 / 2 500 = 55,20 %
  Sud : 1 785 / 2 400 = 74,38 %
  Ouest : 1 308 / 1 200 = 109,00 %
  Total : 4 473 / 6 100 = 73,33 %
(La relation Régions → Clients filtre les ventes en passant par Clients : vérifiez la
chaîne Régions 1 → * Clients 1 → * Ventes, en filtrage unique.)
```

## À retenir

- Un projet Power BI enchaîne **Power Query**, **modèle en étoile**, **mesures DAX**, **pages lisibles**, **sécurité** et **publication** : chaque étape se contrôle par des résultats attendus.
- La **RLS** se définit par des **rôles** et des filtres DAX sur les dimensions ; le filtre se propage par les relations.
- **Afficher en tant que** (Desktop) et **Tester en tant que rôle** (service) vérifient chaque rôle avant diffusion.
- La RLS ne s'applique qu'aux **lecteurs** : les rôles d'édition de l'espace de travail voient tout.
- `ALL` ne lève jamais la sécurité : sous un rôle, « tout » signifie « tout ce que le rôle peut voir ».
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Dans le modèle de Lumen Café, quelle table est une table de faits ?", None,
     ["Produits", "Clients", "Ventes", "Dates"], [2],
     "Ventes enregistre des événements mesurables (une ligne par vente) avec des clés vers les dimensions et des nombres à agréger. Produits, Clients et Dates décrivent le quoi, le qui et le quand."),
    ("multiple", "Quelles caractéristiques décrivent habituellement une table de dimension ?", None,
     ["Une clé unique par ligne", "Des attributs textuels pour filtrer et regrouper",
      "Des millions de lignes qui grandissent chaque jour", "Des montants à additionner"], [0, 1],
     "Une dimension possède une clé unique et des attributs descriptifs (nom, catégorie, région). Le volume croissant et les montants à agréger caractérisent la table de faits."),
    ("single", "Que désigne la granularité d'une table de faits ?", None,
     ["Le nombre de colonnes de la table", "Ce que représente une ligne de la table",
      "La taille du fichier .pbix", "Le nombre de relations de la table"], [1],
     "La granularité (grain) décrit ce que représente une ligne, par exemple une vente d'un produit à un client à une date. Elle fixe le niveau de détail le plus fin possible des analyses."),
    ("single", "Quelle cardinalité relie normalement Ventes[IdClient] à Clients[IdClient] ?", None,
     ["Un-à-un", "Plusieurs-à-plusieurs", "Aucune, les deux tables ne se relient pas", "Plusieurs-à-un"], [3],
     "Un client apparaît une fois dans Clients (côté 1) et plusieurs fois dans Ventes (côté plusieurs) : c'est une relation plusieurs-à-un, la règle dans un modèle en étoile."),
    ("single", "Un segment sur Clients[Région] est réglé sur Sud. Quel chiffre d'affaires affiche une carte [CA] sans autre filtre ?", None,
     ["1 785 €", "3 537 €", "8 124 €", "1 752 €"], [1],
     "Le filtre se propage de Clients vers Ventes : il reste les 8 ventes de C02 et C05, soit 1 752 € en 2025 et 1 785 € en 2026, donc 3 537 € au total."),
    ("true_false", "Avec une direction de filtrage croisé unique entre Clients et Ventes, cocher « Thé » dans un segment Catégorie réduit automatiquement la liste d'un segment Client aux seuls clients ayant acheté du thé.", None,
     ["Vrai", "Faux"], [1],
     "En filtrage unique, le filtre va de la dimension vers les faits et ne remonte pas de Ventes vers Clients : le segment Client affiche toujours les 6 clients. Il faut un filtre de niveau visuel sur une mesure ou un bidirectionnel."),
    ("single", "Que signifie une relation affichée en pointillés dans la vue Modèle ?", None,
     ["Une relation inactive, utilisable avec USERELATIONSHIP", "Une relation en erreur à supprimer",
      "Une relation bidirectionnelle", "Une relation vers une source DirectQuery"], [0],
     "Une seule relation peut être active entre deux tables ; les autres sont inactives (pointillés). Une mesure les active ponctuellement avec USERELATIONSHIP dans CALCULATE."),
    ("single", "Combien de lignes contient la table créée par CALENDAR(DATE(2025, 1, 1), DATE(2026, 12, 31)) ?", None,
     ["24", "365", "730", "731"], [2],
     "CALENDAR crée une ligne par jour, bornes incluses : 365 jours en 2025 et 365 en 2026 (aucune des deux n'est bissextile), soit 730 lignes."),
    ("multiple", "Quelles actions sont recommandées pour la table de dates ?", None,
     ["La marquer comme table de dates", "Trier la colonne Mois par la colonne Numéro mois",
      "La relier en 1 → * à Ventes[Date]", "Ne garder que les jours où il y a eu une vente"], [0, 1, 2],
     "La table de dates doit être continue (tous les jours, même sans vente), marquée, reliée à la table de faits ; le tri par numéro de mois évite l'ordre alphabétique des mois."),
    ("single", "Une matrice par région affiche une ligne « (Vide) » avec un montant. Quelle est l'explication la plus probable ?", None,
     ["Le format des nombres est incorrect", "Des ventes portent un IdClient absent de la table Clients",
      "La table de dates n'est pas marquée", "La relation est bidirectionnelle"], [1],
     "Power BI rattache les lignes de faits dont la clé ne trouve pas de correspondance à une ligne (Vide) de la dimension. C'est un signal de qualité à corriger, par exemple avec une jointure anti dans Power Query."),
]

QUIZ_M4 = [
    ("single", "Quelle est la principale différence entre une colonne calculée et une mesure ?", None,
     ["Une colonne calculée réagit aux segments, une mesure non",
      "Une colonne calculée est évaluée ligne par ligne à l'actualisation et stockée ; une mesure est calculée à l'affichage selon les filtres",
      "Une mesure ne peut utiliser que SUM",
      "Il n'y a aucune différence, seul le nom change"], [1],
     "La colonne calculée est évaluée dans un contexte de ligne lors de l'actualisation, puis stockée. La mesure est évaluée pour chaque cellule de visuel, dans son contexte de filtre, et n'est pas stockée."),
    ("single", "Que renvoie RELATED(Produits[Coût]) dans une colonne calculée de la table Ventes ?", None,
     ["La somme des coûts de tous les produits", "Le coût du produit relié à la ligne de vente en cours",
      "Une erreur, car Coût n'est pas dans Ventes", "Le coût moyen des produits vendus"], [1],
     "RELATED suit la relation plusieurs-à-un depuis la ligne de faits vers sa ligne de dimension et en rapporte la valeur : pour V001 (P01), elle renvoie 14."),
    ("single", "La mesure Clients actifs = DISTINCTCOUNT(Ventes[IdClient]) vaut 6 en 2025 et 6 en 2026. Que vaut-elle sur la ligne Total ?", None,
     ["12", "0", "6", "Une valeur vide"], [2],
     "Le total d'une mesure est recalculé sur l'ensemble des ventes, pas additionné : les mêmes 6 clients ont acheté les deux années, donc 6 clients distincts."),
    ("multiple", "Pourquoi préférer DIVIDE([Marge], [CA]) à [Marge] / [CA] ?", None,
     ["DIVIDE gère la division par zéro ou par une valeur vide", "DIVIDE accepte une valeur de repli en troisième argument",
      "DIVIDE arrondit automatiquement à deux décimales", "DIVIDE renvoie une valeur vide au lieu d'une erreur ou d'un infini"], [0, 1, 3],
     "DIVIDE renvoie une valeur vide (ou la valeur alternative indiquée) quand le dénominateur est nul ou vide, au lieu d'une erreur ou d'un infini. Elle n'arrondit rien : l'affichage dépend du format."),
    ("single", "Quelle mesure donne le chiffre d'affaires du café quelle que soit la catégorie filtrée sur la ligne ?", None,
     ["CA Café = SUM(Ventes[Montant]) + \"Café\"", "CA Café = CALCULATE([CA], Produits[Catégorie] = \"Café\")",
      "CA Café = FILTER([CA], \"Café\")", "CA Café = RELATED([CA], \"Café\")"], [1],
     "CALCULATE évalue [CA] dans un contexte modifié : le filtre Catégorie = Café remplace le filtre de la ligne, tout en conservant les autres filtres (année, région)."),
    ("single", "Avec la mesure Part du CA = DIVIDE([CA], CALCULATE([CA], ALL(Produits))) et un segment Année = 2026, que vaut la part du café ?", None,
     ["76,07 %", "100 %", "38,10 %", "76,19 %"], [3],
     "ALL(Produits) retire le filtre sur la catégorie mais pas celui sur l'année : 3 408 € de café sur 4 473 € de chiffre d'affaires 2026, soit 76,19 %."),
    ("true_false", "Dans la mesure VAR total = [CA] RETURN CALCULATE(total, Clients[Région] = \"Nord\"), le filtre sur la région modifie la valeur de total.", None,
     ["Vrai", "Faux"], [1],
     "Une variable est calculée une seule fois, là où elle est définie, puis figée : CALCULATE ne peut plus la modifier. Il faut écrire CALCULATE([CA], Clients[Région] = \"Nord\")."),
    ("single", "Que calcule TOTALYTD([CA], Dates[Date]) pour le mois de mars 2026 ?", None,
     ["Le CA de mars 2026 seulement", "Le CA de janvier à mars 2026", "Le CA de mars 2025", "Le CA de toute l'année 2026"], [1],
     "TOTALYTD cumule depuis le 1er janvier jusqu'à la dernière date du contexte : 1 410 + 915 + 1 158 = 3 483 € pour fin mars 2026."),
    ("multiple", "Quelles conditions sont nécessaires au bon fonctionnement de SAMEPERIODLASTYEAR et TOTALYTD ?", None,
     ["Une table de dates continue sur des années complètes", "La table de dates marquée et reliée à la table de faits",
      "Passer Dates[Date] en argument plutôt que Ventes[Date]", "Une relation bidirectionnelle entre Dates et Ventes"], [0, 1, 2],
     "Les fonctions d'intelligence temporelle s'appuient sur une table de dates complète, marquée, reliée et passée en argument. Le filtrage unique suffit : le bidirectionnel n'est pas nécessaire."),
    ("single", "Le CA de février 2026 est de 915 € et celui de février 2025 de 684 €. Que vaut Évolution N-1 = DIVIDE([CA] - [CA N-1], [CA N-1]) pour février 2026 ?", None,
     ["25,25 %", "33,77 %", "231 €", "1,34 %"], [1],
     "(915 − 684) / 684 = 231 / 684 ≈ 0,3377, soit 33,77 %. L'écart est rapporté à la valeur de l'année précédente."),
]

QUIZ_M5 = [
    ("single", "Quel visuel convient le mieux pour afficher en grand le chiffre d'affaires de l'année ?", None,
     ["Une carte (card)", "Un graphique en anneau", "Une carte choroplèthe", "Une matrice"], [0],
     "Le visuel Carte affiche une valeur unique en grand. Ne le confondez pas avec les visuels cartographiques ; l'anneau et la matrice servent à répartir ou croiser des valeurs."),
    ("single", "Comment empêcher qu'un clic sur une barre de l'histogramme des régions filtre la courbe mensuelle ?", None,
     ["Supprimer la relation entre Clients et Ventes",
      "Sélectionner l'histogramme, Format > Modifier les interactions, puis choisir Aucun sur la courbe",
      "Masquer la colonne Région", "Ajouter la courbe dans un signet"], [1],
     "Les interactions se règlent depuis le visuel source : Modifier les interactions affiche sur chaque visuel cible les icônes Filtrer, Mettre en surbrillance et Aucun."),
    ("multiple", "Que peut mémoriser un signet ?", None,
     ["L'état des filtres et des segments", "Les visuels affichés ou masqués", "La page active", "Les données sources au moment de sa création"], [0, 1, 2],
     "Un signet enregistre l'état d'une page (données : filtres et segments ; affichage : visibilité des visuels ; page active). Il ne fige pas les données : après une actualisation, il montre les nouvelles valeurs."),
    ("true_false", "Pour qu'une règle de mise en forme conditionnelle soit accessible à tous, la couleur seule suffit.", None,
     ["Vrai", "Faux"], [1],
     "Une partie des lecteurs distingue mal certaines couleurs, notamment le rouge et le vert. On complète par des icônes, des étiquettes de valeur ou des motifs."),
    ("single", "Que crée la commande Accueil > Publier dans le service Power BI ?", None,
     ["Un fichier PDF du rapport", "Un rapport et un modèle sémantique dans l'espace de travail choisi",
      "Un lien public accessible sans connexion", "Une copie du fichier .pbix sur le disque"], [1],
     "La publication envoie le rapport (pages, visuels) et le modèle sémantique (données, relations, mesures) dans l'espace de travail choisi. Rien n'est rendu public."),
    ("single", "Le rapport s'appuie sur un fichier CSV stocké sur un serveur du réseau interne de l'entreprise. Que faut-il pour l'actualisation planifiée ?", None,
     ["Rien de particulier", "Une passerelle de données locale", "Le mode DirectQuery obligatoirement", "Publier sur le web"], [1],
     "Le service, dans le cloud, ne peut pas joindre une source du réseau interne : une passerelle de données locale, installée sur une machine allumée en permanence, relaie l'actualisation."),
    ("single", "Avec le rôle RLS Nord (filtre [Région] = \"Nord\" sur Clients), que vaut [CA] pour 2026 ?", None,
     ["4 473 €", "1 110 €", "1 380 €", "2 490 €"], [2],
     "Le filtre du rôle se propage de Clients vers Ventes : seules les ventes de C01 et C04 restent visibles. En 2026 : 600 + 480 + 180 + 120 = 1 380 €."),
    ("single", "Sous le rôle Nord, que vaut la mesure Part région = DIVIDE([CA], CALCULATE([CA], ALL(Clients[Région]))) ?", None,
     ["30,85 %", "100 %", "Une valeur vide", "Une erreur"], [1],
     "ALL retire les filtres du rapport mais jamais la sécurité au niveau des lignes : le rôle ne voit que le Nord, donc le dénominateur est aussi le CA du Nord, et la part vaut 100 %."),
    ("multiple", "Qui voit toutes les données malgré la RLS définie sur un modèle publié ?", None,
     ["Les Administrateurs de l'espace de travail", "Les Membres de l'espace de travail",
      "Les Contributeurs de l'espace de travail", "Les Lecteurs de l'espace de travail"], [0, 1, 2],
     "La RLS s'applique aux personnes qui consultent (Lecteurs, accès par application ou partage). Les rôles d'édition (Administrateur, Membre, Contributeur) voient toutes les données."),
    ("single", "Quelle pratique de gouvernance est à proscrire pour un rapport de ventes interne ?", None,
     ["Partager par une application", "Utiliser Publier sur le web",
      "Séparer un espace de développement et un espace de production", "Certifier le modèle sémantique de référence"], [1],
     "Publier sur le web rend le rapport accessible publiquement, sans authentification, à quiconque possède le lien. Les autres pratiques sont recommandées."),
]
