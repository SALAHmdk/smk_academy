"""Contenu de la formation « Power BI » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content power_bi` le transforme
en migration SQL idempotente (ou en JSON avec --json).

Toute la formation s'appuie sur le même jeu de données : les ventes de « Lumen Café », un
torréfacteur fictif qui livre des cafés et restaurants (24 ventes de janvier à avril 2025 et 2026,
7 produits, 6 clients répartis en 3 régions), données en entier dans la leçon 1.

Les formules DAX et M sont relues, pas exécutées (Power BI n'est pas disponible ici). Chaque
résultat chiffré a été recalculé avec pandas ; voir content/reports/power-bi.md.

Markdown : blocs ```dax et ```powerquery (langage M) pour les formules, ```text pour les
résultats, ```solution-text / ```solution-dax / ```solution-powerquery pour les corrections.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("power_bi_m3_m5", _Path(__file__).with_name("power_bi_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "power-bi",
    "title": "Power BI",
    "subtitle": "Des tableaux de bord interactifs.",
    "description": (
        "Apprenez à transformer des fichiers de ventes bruts en tableaux de bord interactifs avec Power BI. "
        "Un seul jeu de données, les ventes d'un torréfacteur fictif, vous accompagne de l'import dans "
        "Power Query jusqu'à la publication : nettoyage, modèle en étoile, mesures DAX, intelligence "
        "temporelle, visuels, sécurité par région et partage. Chaque leçon propose des exercices corrigés "
        "et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Business Intelligence",
    "category_slug": "business-intelligence",
    "topic": "Power BI",
    "cover_label": "BI",
    "level": "intermediaire",
    "duration_minutes": 540,
    "objectives": [
        "Importer et transformer des données avec Power Query",
        "Modéliser les données en étoile et écrire des mesures DAX",
        "Publier, sécuriser et partager un rapport",
    ],
    "prerequisites": [
        "Excel : formules de base, tableaux croisés dynamiques et graphiques",
        "Avoir accès à Power BI Desktop (application Windows)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 51,
}

# ---------------------------------------------------------------------------
# Module 1 — Prendre en main Power BI et Power Query
# ---------------------------------------------------------------------------
M1_L1 = r"""
## À quoi sert Power BI ?

Power BI est la plateforme d'informatique décisionnelle (*business intelligence*, BI) de Microsoft. Son rôle : rassembler des données venues de plusieurs sources, les nettoyer, les relier entre elles, puis les présenter dans des **rapports interactifs** que l'on peut partager. Là où Excel excelle pour un calcul ponctuel, Power BI est conçu pour un tableau de bord qui se **met à jour** à chaque actualisation des données et que des dizaines de personnes consultent sans risquer de casser une formule.

Quelques usages typiques :

- suivre le chiffre d'affaires, les marges et les objectifs commerciaux ;
- analyser les stocks, les délais de livraison ou les réclamations ;
- donner à chaque responsable régional une vue limitée à **sa** région ;
- remplacer un classeur Excel copié et recopié chaque mois par un rapport actualisé automatiquement.

> Vous venez de la formation Excel ? Bonne nouvelle : la logique « une ligne par enregistrement, une colonne par information » et les tableaux croisés dynamiques sont exactement l'état d'esprit de Power BI. Une **matrice** Power BI ressemble beaucoup à un TCD.

## Les trois briques de Power BI

| Brique | Ce que c'est | Ce que vous y faites |
|---|---|---|
| **Power BI Desktop** | application gratuite à installer sous Windows | importer, transformer, modéliser, écrire les mesures, concevoir les pages du rapport |
| **Service Power BI** | site web (portail Power BI, intégré à Microsoft Fabric) | publier, actualiser automatiquement, partager, gérer les droits |
| **Applications mobiles** | applications pour téléphone et tablette | consulter les rapports publiés |

Le parcours habituel est donc : **construire dans Desktop**, **publier dans le service**, **consulter partout**.

> Les offres et licences de Power BI (gratuite, Pro, Premium par utilisateur, capacités Fabric…) évoluent régulièrement, tout comme leurs prix. Cette formation n'en cite aucun : consultez la documentation de Microsoft avant de choisir. Retenez seulement que **partager** un rapport avec d'autres personnes nécessite en général une licence payante ou une capacité dédiée.

Power BI Desktop ne fonctionne que sous **Windows**. Sur Mac, il faut passer par une machine virtuelle Windows ou un poste distant ; le service Power BI, lui, s'utilise dans n'importe quel navigateur récent.

## Les quatre étapes d'un projet

Tout projet Power BI suit la même chaîne, que vous parcourrez dans l'ordre pendant cette formation :

1. **Obtenir et transformer les données** avec **Power Query** (modules 1 et 2) : connexion aux fichiers, nettoyage, typage, assemblage.
2. **Modéliser** (module 3) : relier les tables entre elles dans un **modèle en étoile** et ajouter une table de dates.
3. **Calculer** avec **DAX** (module 4) : écrire des **mesures** comme le chiffre d'affaires, la marge ou la comparaison avec l'année précédente.
4. **Visualiser et partager** (module 5) : construire les pages du rapport, publier, actualiser, sécuriser.

## Le tour de Power BI Desktop

Ouvrez Power BI Desktop. Comme Excel, il présente un **ruban** en haut (onglets **Accueil**, **Insérer**, **Modélisation**, **Affichage**, **Aide**…) et des **volets** sur le côté droit. Sur la gauche, une barre verticale permet de changer de **vue** :

| Vue | Rôle |
|---|---|
| **Rapport** | la page de dessin : vous y placez les visuels (graphiques, cartes, matrices) |
| **Tableau** (appelée **Données** dans certaines versions) | affiche le contenu des tables chargées, comme une feuille Excel en lecture seule |
| **Modèle** | montre les tables sous forme de boîtes et les relations qui les relient |
| **Vue de requête DAX** (versions récentes) | permet d'écrire et de tester des requêtes DAX |

Dans la vue Rapport, trois volets sont essentiels : **Filtres**, **Visualisations** (le catalogue des visuels et leurs réglages) et **Données** (la liste des tables et de leurs colonnes, appelée **Champs** dans les versions plus anciennes).

> L'interface de Power BI évolue chaque mois : un bouton peut changer de place ou de nom. Cette formation décrit les manipulations avec les libellés français les plus courants ; si vous ne trouvez pas un bouton, cherchez-le dans la zone de recherche en haut de la fenêtre.

## Le jeu de données de la formation

Toute la formation utilise les ventes de **Lumen Café**, un torréfacteur fictif qui livre du café, du thé et des accessoires à des cafés et restaurants. Les données arrivent sous forme de trois sources.

**Produits** (classeur Excel `produits.xlsx`) — prix et coûts unitaires en euros :

| IdProduit | Produit | Catégorie | Prix | Coût |
|---|---|---|---|---|
| P01 | Café Arabica 1 kg | Café | 24 | 14 |
| P02 | Café Robusta 1 kg | Café | 18 | 10 |
| P03 | Thé vert 500 g | Thé | 15 | 8 |
| P04 | Infusion verveine 500 g | Thé | 12 | 6 |
| P05 | Moulin manuel | Accessoires | 45 | 27 |
| P06 | Lot de 6 tasses | Accessoires | 30 | 16 |
| P07 | Sirop vanille | Épicerie | 9 | 5 |

**Clients** (fichier `clients.csv`, une fois nettoyé à la leçon 3) :

| IdClient | Client | Ville | Région |
|---|---|---|---|
| C01 | Le Petit Comptoir | Lille | Nord |
| C02 | Brasserie du Port | Marseille | Sud |
| C03 | Café des Arts | Nantes | Ouest |
| C04 | La Tasse Bleue | Amiens | Nord |
| C05 | Soleil Gourmand | Nice | Sud |
| C06 | L'Escale | Brest | Ouest |

**Ventes** (deux fichiers, `ventes_2025.csv` et `ventes_2026.csv`, réunis au module 2) — une ligne par vente :

| IdVente | Date | IdClient | IdProduit | Quantité | Prix unitaire |
|---|---|---|---|---|---|
| V001 | 08/01/2025 | C01 | P01 | 20 | 24 |
| V002 | 15/01/2025 | C02 | P02 | 30 | 18 |
| V003 | 27/01/2025 | C03 | P03 | 10 | 15 |
| V004 | 05/02/2025 | C04 | P01 | 15 | 24 |
| V005 | 12/02/2025 | C05 | P05 | 4 | 45 |
| V006 | 24/02/2025 | C06 | P04 | 12 | 12 |
| V007 | 03/03/2025 | C01 | P06 | 5 | 30 |
| V008 | 14/03/2025 | C02 | P01 | 25 | 24 |
| V009 | 26/03/2025 | C03 | P02 | 20 | 18 |
| V010 | 02/04/2025 | C04 | P03 | 8 | 15 |
| V011 | 16/04/2025 | C05 | P01 | 18 | 24 |
| V012 | 28/04/2025 | C06 | P05 | 3 | 45 |
| V013 | 07/01/2026 | C01 | P01 | 25 | 24 |
| V014 | 14/01/2026 | C02 | P02 | 35 | 18 |
| V015 | 26/01/2026 | C03 | P06 | 6 | 30 |
| V016 | 04/02/2026 | C04 | P01 | 20 | 24 |
| V017 | 11/02/2026 | C05 | P03 | 14 | 15 |
| V018 | 23/02/2026 | C02 | P05 | 5 | 45 |
| V019 | 04/03/2026 | C01 | P04 | 15 | 12 |
| V020 | 13/03/2026 | C06 | P01 | 22 | 24 |
| V021 | 25/03/2026 | C03 | P02 | 25 | 18 |
| V022 | 01/04/2026 | C04 | P06 | 4 | 30 |
| V023 | 15/04/2026 | C05 | P01 | 30 | 24 |
| V024 | 27/04/2026 | C06 | P03 | 10 | 15 |

Gardez ces tableaux sous la main : chaque résultat chiffré de la formation se calcule à partir d'eux. Pour pratiquer, recopiez-les dans trois fichiers (un classeur Excel pour les produits, des fichiers CSV séparés par des points-virgules pour les clients et les ventes).

Remarquez déjà trois choses :

1. Les ventes ne recopient ni le nom du client ni la catégorie du produit : elles contiennent seulement les **identifiants** `IdClient` et `IdProduit`. C'est le modèle en étoile du module 3 qui fera le lien.
2. Le produit P07 n'a jamais été vendu : il faudra le garder dans la liste des produits sans qu'il fausse les calculs.
3. Les données couvrent janvier à avril de deux années : de quoi comparer 2026 à 2025 au module 4.

## À retenir

- Power BI sert à **transformer, modéliser, calculer et partager** des données sous forme de rapports interactifs.
- On **construit** dans **Power BI Desktop** (Windows), on **publie et partage** dans le **service Power BI** (navigateur), on **consulte** aussi sur mobile.
- Un projet suit quatre étapes : **Power Query**, **modèle**, **DAX**, **visuels et partage**.
- Desktop propose les vues **Rapport**, **Tableau/Données** et **Modèle** ; les volets **Filtres**, **Visualisations** et **Données** servent à construire les visuels.
- Les offres et les prix changent : vérifiez toujours la documentation officielle avant de choisir une licence.

## Exercices

### Exercice 1 — Desktop ou service ?

Pour chaque tâche, indiquez si elle se fait dans Power BI Desktop, dans le service Power BI, ou dans les deux : a) supprimer les lignes vides d'un fichier CSV ; b) programmer une actualisation tous les matins ; c) écrire une mesure « Chiffre d'affaires » ; d) donner l'accès au rapport à une collègue ; e) consulter le rapport dans un train.

```solution-text
a) Desktop : le nettoyage se fait dans Power Query, au moment de la construction.
b) Service : l'actualisation planifiée se règle sur le modèle publié.
c) Desktop (c'est l'endroit normal ; certaines modifications de modèle sont aussi possibles en ligne,
   mais la formation travaille dans Desktop).
d) Service : le partage et les droits se gèrent en ligne.
e) Service (navigateur) ou application mobile : le rapport publié se consulte partout.
```

### Exercice 2 — Lire les données

À partir des tableaux de la leçon, répondez : combien de ventes concernent le client C02 ? Quel est le montant de la vente V018 (quantité × prix unitaire) ? Quels produits ne sont jamais vendus en 2025 ?

```solution-text
- C02 apparaît dans V002, V008, V014 et V018 : 4 ventes.
- V018 : 5 moulins manuels à 45 € = 225 €.
- En 2025 (V001 à V012) sont vendus P01, P02, P03, P04, P05 et P06.
  Seul P07 (Sirop vanille) n'est jamais vendu, ni en 2025 ni en 2026.
```

### Exercice 3 — Repérer les identifiants

Pourquoi la table des ventes contient-elle `IdClient` plutôt que le nom et la ville du client ? Citez deux avantages.

```solution-text
1. Pas de répétition : le nom et la ville sont écrits une seule fois, dans la table Clients.
   Si un client déménage, on modifie une seule ligne.
2. Pas d'ambiguïté : deux clients peuvent porter le même nom, mais leur identifiant est unique.
(Avantage supplémentaire : la table des ventes reste plus légère, ce qui compte quand elle
contient des millions de lignes.)
```
"""

M1_L2 = r"""
## Obtenir les données

Tout commence par le bouton **Accueil > Obtenir les données**. Un clic sur la flèche affiche les sources les plus courantes ; **Plus…** ouvre le catalogue complet, classé par familles :

| Famille | Exemples |
|---|---|
| Fichiers | Classeur Excel, Texte/CSV, XML, JSON, PDF, Dossier, SharePoint |
| Bases de données | SQL Server, PostgreSQL, MySQL, Oracle… |
| Services en ligne | listes SharePoint, Dataverse, nombreux services SaaS |
| Autres | Web (page ou API), OData, requête vide |

Pour un fichier CSV comme `clients.csv` :

1. Choisissez **Accueil > Obtenir les données > Texte/CSV**, puis sélectionnez le fichier.
2. Une fenêtre d'aperçu s'ouvre. Vérifiez l'**origine du fichier** (l'encodage, généralement UTF-8) et le **délimiteur** (point-virgule pour nos fichiers).
3. Cliquez sur **Transformer les données** plutôt que sur **Charger**.

Pour un classeur Excel comme `produits.xlsx`, la fenêtre **Navigateur** liste les feuilles et les tableaux du classeur : cochez ceux qui vous intéressent. Si le classeur contient un tableau Excel (créé avec **Insertion > Tableau**), préférez-le à la feuille : ses limites sont nettes.

> **Charger** importe les données telles quelles dans le modèle. **Transformer les données** ouvre d'abord l'éditeur Power Query pour les nettoyer. Prenez l'habitude de toujours passer par **Transformer les données** : il est rare qu'un fichier soit parfait.

## Importation ou DirectQuery ?

Pour une base de données, Power BI demande souvent un **mode de connectivité** :

| Mode | Principe | Points forts | Limites |
|---|---|---|---|
| **Importer** | une copie des données est stockée, compressée, dans le fichier Power BI | visuels très rapides, toutes les fonctions DAX et Power Query disponibles | les données ne sont à jour qu'après une **actualisation** |
| **DirectQuery** | aucune copie : chaque visuel envoie une requête à la source | données toujours à jour, adapté aux volumes énormes | dépend de la vitesse de la source, certaines transformations et fonctions sont limitées |

Il existe aussi des modes plus récents ou mixtes (modèles composites, Direct Lake dans Microsoft Fabric). Pour débuter et pour la plupart des projets de taille raisonnable, **Importer** est le bon choix ; c'est celui de toute la formation. Les fichiers (Excel, CSV) sont d'ailleurs toujours importés.

## L'éditeur Power Query

**Power Query** est le moteur de préparation des données de Power BI (on le retrouve aussi dans Excel, sous **Données > Obtenir des données**). Son éditeur s'ouvre avec **Accueil > Transformer les données**. Il comporte :

- à gauche, le volet **Requêtes** : une requête par table (Clients, Produits, Ventes…) ;
- au centre, l'**aperçu** des données (les premières lignes seulement, pour rester rapide) ;
- en haut, un ruban : **Accueil**, **Transformer**, **Ajouter une colonne**, **Affichage**… ;
- à droite, le volet **Paramètres d'une requête**, avec le nom de la requête et la liste des **Étapes appliquées**.

## Les étapes appliquées : une recette rejouée

Chaque manipulation que vous faites (supprimer une colonne, changer un type, filtrer) ajoute une **étape** à la liste **Étapes appliquées**. Power Query n'enregistre pas le résultat, il enregistre **la recette**. À chaque actualisation, il rouvre la source et rejoue toutes les étapes dans l'ordre.

Pour notre fichier `clients.csv`, les premières étapes créées automatiquement sont typiquement :

```text
Source                       ← lecture du fichier
En-têtes promus              ← la première ligne devient la ligne des noms de colonnes
Type modifié                 ← Power Query devine le type de chaque colonne
```

Vous pouvez :

- **cliquer sur une étape** pour voir les données à ce moment précis de la recette (très utile pour comprendre un problème) ;
- **renommer une étape** (clic droit > **Renommer**) pour la rendre explicite, par exemple « Lignes vides supprimées » ;
- **supprimer une étape** avec la croix à sa gauche ;
- **modifier une étape** avec la roue dentée à sa droite, quand elle en possède une.

> Attention aux étapes intermédiaires : si vous supprimez une étape dont dépendent les suivantes (par exemple le renommage d'une colonne utilisée plus loin), les étapes suivantes tomberont en erreur. Power Query vous prévient avant d'insérer ou de supprimer une étape au milieu de la recette.

## Les types de données

Dans Power Query, chaque colonne a un **type**, affiché par une petite icône à gauche de son en-tête : `ABC` pour le texte, `123` pour un nombre entier, `1.2` pour un nombre décimal, un calendrier pour une date, `ABC/123` pour un type non défini (« Tout »).

| Type | Exemple Lumen Café | Pourquoi c'est important |
|---|---|---|
| Texte | IdClient, Région | sert aux filtres et aux relations |
| Nombre entier | Quantité | permet les sommes |
| Nombre décimal / Nombre décimal fixe | Prix unitaire | permet les calculs monétaires (le décimal fixe limite à 4 décimales et évite les arrondis surprenants) |
| Date | Date de vente | indispensable à l'intelligence temporelle |

Un type mal reconnu a des conséquences en chaîne : une quantité restée en texte ne peut pas être additionnée, une date restée en texte ne peut pas être reliée à une table de dates. Vérifiez **toujours** l'étape **Type modifié** générée automatiquement.

Pour changer un type : cliquez sur l'icône à gauche de l'en-tête et choisissez le type, ou utilisez **Transformer > Type de données**.

## Le piège des formats régionaux

Nos fichiers de ventes contiennent des dates au format français `07/01/2026` (7 janvier 2026). Si l'ordinateur qui actualise le rapport est réglé en anglais américain, cette valeur pourrait être lue comme le 1er juillet 2026, ou provoquer une erreur pour `27/04/2026` (il n'existe pas de mois 27).

La solution : préciser la **langue de la source** au moment de typer la colonne.

1. Clic droit sur l'en-tête de la colonne **Date**.
2. **Modifier le type > Utilisation des paramètres régionaux…**
3. Choisissez le type **Date** et les paramètres régionaux **Français (France)**.

La même précaution vaut pour les nombres décimaux écrits avec une virgule (`3,5`) dans un CSV.

> En cas d'erreur de conversion, la cellule affiche **Error**. Cliquez à côté du mot (pas dessus) pour lire le message en bas de l'aperçu. La qualité de chaque colonne est résumée par l'option **Affichage > Qualité de la colonne**, que vous utiliserez à la leçon suivante.

## Charger dans le modèle

Une fois la requête prête, cliquez sur **Accueil > Fermer et appliquer**. Power BI exécute toutes les étapes et charge le résultat dans le modèle : la table apparaît dans le volet **Données**. Pour revenir plus tard à l'éditeur, utilisez de nouveau **Accueil > Transformer les données**.

Pour les sources qui demandent une connexion (base de données, SharePoint), les informations d'identification et les chemins se gèrent dans **Fichier > Options et paramètres > Paramètres de la source de données**. Ne mettez jamais de mot de passe en clair dans une requête : laissez Power BI le stocker dans ses paramètres d'identification.

## À retenir

- **Obtenir les données** propose des dizaines de connecteurs ; préférez **Transformer les données** à **Charger**.
- Le mode **Importer** copie les données (rapide, à actualiser) ; **DirectQuery** interroge la source à chaque visuel (toujours à jour, plus contraint).
- Power Query enregistre une **recette** d'**étapes appliquées**, rejouée à chaque actualisation.
- Chaque colonne a un **type** : vérifiez systématiquement l'étape **Type modifié**.
- Pour les dates et décimaux « à la française », typez avec **Utilisation des paramètres régionaux**.

## Exercices

### Exercice 1 — Choisir le mode

Pour chacun des cas, conseillez **Importer** ou **DirectQuery** : a) nos trois fichiers Lumen Café ; b) une base de plusieurs milliards de lignes mise à jour en continu, dont les utilisateurs veulent voir les dernières minutes ; c) un rapport mensuel construit sur une base SQL de quelques centaines de milliers de lignes.

```solution-text
a) Importer : les fichiers ne se consultent qu'en import, et le volume est minuscule.
b) DirectQuery (ou un mode hybride) : volume énorme et besoin de fraîcheur immédiate.
c) Importer : volume raisonnable, une actualisation planifiée par jour ou par mois suffit,
   et les visuels seront plus rapides.
```

### Exercice 2 — Lire une recette

Une requête Ventes comporte les étapes : `Source`, `En-têtes promus`, `Type modifié`, `Colonnes supprimées`, `Lignes filtrées`. Vous cliquez sur l'étape `Type modifié`. Que voyez-vous dans l'aperçu ? Que se passe-t-il à l'actualisation si vous supprimez l'étape `En-têtes promus` ?

```solution-text
- L'aperçu montre les données après le typage, mais AVANT la suppression des colonnes et
  le filtre : toutes les colonnes et toutes les lignes sont encore là.
- Sans « En-têtes promus », la première ligne (les noms de colonnes) redevient une ligne de
  données et les colonnes s'appellent Column1, Column2… L'étape « Type modifié », qui cite les
  anciens noms (Quantité, Date…), tombe en erreur, et les suivantes aussi.
```

### Exercice 3 — Dates américaines

Un collègue a typé la colonne Date de `ventes_2026.csv` en **Date** sans préciser les paramètres régionaux, sur un poste réglé en anglais (États-Unis). Quelles ventes posent problème et comment ?

```solution-text
Sur un poste en anglais (États-Unis), les dates sont lues « mois/jour/année ».
- Jour inférieur ou égal à 12 : la date est acceptée mais FAUSSE, sans message d'erreur.
  V013 07/01 → 1er juillet, V016 04/02 → 2 avril, V017 11/02 → 2 novembre,
  V019 04/03 → 3 avril, V022 01/04 → 4 janvier. C'est le cas le plus dangereux.
- Jour supérieur à 12 (V014 14/01, V015 26/01, V018 23/02, V020 13/03, V021 25/03,
  V023 15/04, V024 27/04) : il n'existe pas de mois 14 ou 26, la conversion échoue
  et la cellule affiche Error.
Correction : retyper la colonne avec « Modifier le type > Utilisation des paramètres
régionaux… > Date > Français (France) ».
```
"""

M1_L3 = r"""
## Pourquoi nettoyer ?

Les données réelles sont rarement propres : espaces en trop, majuscules incohérentes, doublons, lignes vides, valeurs manquantes. Un seul de ces défauts suffit à fausser un rapport. Par exemple, « Ouest » et « ouest » apparaîtraient comme **deux régions différentes** dans un segment, et un client en double compterait deux fois dans les statistiques.

Voici le fichier `clients.csv` tel que Lumen Café l'a reçu (les espaces finaux sont représentés par `·`) :

| IdClient | Client | Ville | Région |
|---|---|---|---|
| C01 | le petit comptoir | Lille· | Nord |
| C02 | Brasserie du Port | marseille | Sud |
| C03 | Café des Arts | Nantes | ouest |
| C04 | La Tasse Bleue | Amiens | Nord |
| C04 | La Tasse Bleue | Amiens | Nord |
| *(vide)* | *(vide)* | *(vide)* | *(vide)* |
| C05 | Soleil Gourmand | Nice | *(vide)* |
| C06 | L'Escale | Brest | Ouest |

Huit lignes, mais seulement six clients. Repérez les défauts : un nom en minuscules, une ville avec une espace finale, une ville et une région sans majuscule, un doublon (C04), une ligne entièrement vide, une région manquante (C05, qui se trouve à Nice, donc dans le Sud).

## Repérer les défauts avec le profilage

Dans l'éditeur Power Query, l'onglet **Affichage** propose trois options de **profilage** :

| Option | Ce qu'elle affiche sous l'en-tête de chaque colonne |
|---|---|
| **Qualité de la colonne** | la proportion de valeurs **valides**, en **erreur** et **vides** |
| **Distribution de colonne** | le nombre de valeurs **distinctes** et **uniques** |
| **Profil de colonne** | en bas de l'écran, des statistiques détaillées et la répartition des valeurs de la colonne sélectionnée |

Sur notre fichier, la qualité de la colonne Région signale des vides (la ligne vide et C05), et la distribution d'IdClient montre 6 valeurs distinctes pour 7 valeurs non vides : il y a donc un doublon.

> Par défaut, le profilage ne porte que sur les **1 000 premières lignes**. Pour un gros fichier, cliquez sur la mention « Profilage de colonne basé sur les 1 000 premières lignes » en bas de la fenêtre et choisissez le profilage sur l'ensemble des données.

## Les opérations de nettoyage

Appliquons les corrections dans l'ordre. Chacune crée une étape ; renommez-les pour que la recette se lise comme une liste de contrôle.

**1. Supprimer les lignes vides.** **Accueil > Supprimer les lignes > Supprimer les lignes vides**. Il reste 7 lignes.

**2. Supprimer les doublons.** Sélectionnez la colonne **IdClient** puis **Accueil > Supprimer les lignes > Supprimer les doublons**. Power Query garde la première occurrence de chaque identifiant : il reste 6 lignes.

> Sélectionner la bonne colonne avant de supprimer les doublons est essentiel. Avec toutes les colonnes sélectionnées, deux lignes ne seraient des doublons que si **toutes** leurs valeurs étaient identiques ; sur la seule colonne IdClient, deux lignes portant le même identifiant sont des doublons même si l'orthographe de la ville diffère. Dans la plupart des cas, c'est la clé (l'identifiant) qui doit être unique.

**3. Supprimer les espaces.** Sélectionnez les colonnes texte (Client, Ville, Région) puis **Transformer > Format > Supprimer les espaces**. Cette commande retire les espaces au début et à la fin (*trim* en anglais), pas ceux entre les mots. **Nettoyer**, dans le même menu, retire les caractères non imprimables (retours à la ligne cachés, par exemple).

**4. Harmoniser la casse.** Sélectionnez **Ville** et **Région** puis **Transformer > Format > Mettre en majuscules chaque mot** : `marseille` devient `Marseille`, `ouest` devient `Ouest`. N'appliquez pas cette commande à la colonne Client : elle transformerait « Café des Arts » en « Café Des Arts ».

**5. Corriger une valeur précise.** Pour le nom de C01, sélectionnez la colonne **Client** puis **Transformer > Remplacer les valeurs** : valeur à rechercher `le petit comptoir`, remplacer par `Le Petit Comptoir`. Par défaut, le remplacement porte sur le contenu entier de la cellule ; les options avancées permettent de remplacer une partie du texte.

**6. Compléter la valeur manquante.** La région de C05 est vide. Deux options :

- **Remplacer les valeurs** dans la colonne Région en recherchant `null`, mais cela remplirait **toutes** les régions vides avec la même valeur ;
- mieux : corriger la **source**, ou ajouter une table de correspondance Ville → Région (vous apprendrez à fusionner deux requêtes au module 2).

Ici, une seule ligne est concernée et l'information est certaine (Nice est dans la région Sud de Lumen Café) : un **Remplacer les valeurs** de `null` par `Sud` est acceptable, à condition de **le documenter** en renommant l'étape, par exemple « Région manquante C05 = Sud ». Si de nouvelles régions vides apparaissaient plus tard, elles deviendraient « Sud » aussi : signalez le problème à la personne qui produit le fichier.

> Power Query distingue **null** (aucune valeur) et le texte vide `""`. Dans un CSV, une cellule vide arrive souvent comme texte vide ; elle s'affiche alors sans la mention *null*. Pour la remplacer, laissez la zone « Valeur à rechercher » vide.

## Autres opérations utiles

| Besoin | Commande |
|---|---|
| Garder certaines colonnes | sélectionner les colonnes puis **Accueil > Supprimer les colonnes > Supprimer les autres colonnes** |
| Renommer une colonne | double-clic sur l'en-tête |
| Filtrer des lignes | flèche de l'en-tête, comme un filtre Excel (une étape **Lignes filtrées** est créée) |
| Couper « Lille (59) » en deux colonnes | **Transformer > Fractionner la colonne > Par délimiteur** |
| Remplacer les erreurs | clic droit sur l'en-tête > **Remplacer les erreurs** |
| Supprimer les premières lignes d'un en-tête décoratif | **Accueil > Supprimer les lignes > Supprimer les premières lignes** puis **Utiliser la première ligne pour les en-têtes** |

> Préférez **Supprimer les autres colonnes** (garder une liste) à **Supprimer les colonnes** (supprimer une liste) lorsque la source risque de recevoir de nouvelles colonnes : la recette restera stable et le modèle ne grossira pas sans raison.

## Le résultat

Après les six étapes, la requête Clients contient exactement la table propre présentée à la leçon 1 : 6 lignes, 6 identifiants distincts, aucune valeur vide, des villes et des régions homogènes. Dans **Affichage > Distribution de colonne**, la colonne Région indique **3 valeurs distinctes** (Nord, Sud, Ouest), et non plus 5 (Nord, Sud, ouest, Ouest, vide).

La recette finale, telle qu'elle apparaît dans **Étapes appliquées** :

```text
Source
En-têtes promus
Type modifié
Lignes vides supprimées
Doublons IdClient supprimés
Espaces supprimés
Casse Ville et Région
Nom C01 corrigé
Région manquante C05 = Sud
```

## À retenir

- Activez **Qualité de la colonne**, **Distribution de colonne** et **Profil de colonne** (onglet **Affichage**) pour repérer les défauts.
- Supprimez lignes vides et **doublons** en sélectionnant d'abord la ou les colonnes qui doivent être uniques.
- **Supprimer les espaces**, **Nettoyer** et **Mettre en majuscules chaque mot** harmonisent le texte.
- **Remplacer les valeurs** corrige une valeur ; documentez chaque correction manuelle par un nom d'étape explicite.
- Corriger la **source** reste la meilleure solution quand c'est possible.

## Exercices

### Exercice 1 — Compter les valeurs distinctes

Dans le fichier brut (8 lignes), combien de valeurs distinctes la colonne Région contient-elle si l'on compte la valeur vide ? Combien après le nettoyage complet ?

```solution-text
Fichier brut : Nord, Sud, ouest, Ouest et (vide) → 5 valeurs distinctes
(Power Query distingue « ouest » et « Ouest » : la comparaison de texte respecte la casse).
Après nettoyage : Nord, Sud, Ouest → 3 valeurs distinctes.
```

### Exercice 2 — Ordre des étapes

Un collègue supprime les doublons sur **toutes les colonnes** avant d'avoir supprimé les espaces et harmonisé la casse. Imaginez que le second C04 ait été saisi `amiens` au lieu de `Amiens`. Que se passe-t-il ? Proposez deux corrections.

```solution-text
Les deux lignes C04 diffèrent (Amiens / amiens) : elles ne sont pas des doublons sur
toutes les colonnes et sont toutes les deux conservées. Après l'harmonisation de la casse,
elles redeviennent identiques… mais la suppression des doublons a déjà eu lieu : C04 compte
deux fois.
Corrections : 1) supprimer les doublons sur la seule colonne IdClient ;
2) ou déplacer l'étape de suppression des doublons APRÈS le nettoyage du texte
   (glisser-déposer l'étape dans la liste des étapes appliquées).
```

### Exercice 3 — Un fichier avec un titre

Le fichier `produits.xlsx` d'un autre client commence par deux lignes de titre (« Catalogue 2026 » puis une ligne vide) avant la ligne des en-têtes. Quelles étapes appliquez-vous pour obtenir une table correcte ?

```solution-text
1. Accueil > Supprimer les lignes > Supprimer les premières lignes : 2.
2. Accueil > Utiliser la première ligne pour les en-têtes.
3. Vérifier, voire corriger, l'étape « Type modifié » (Prix et Coût en nombre décimal ou décimal fixe).
Ces étapes sont rejouées à chaque actualisation : si le fichier garde la même structure,
la requête restera correcte.
```
"""

QUIZ_M1 = [
    ("single", "Dans quel outil construit-on habituellement les requêtes, le modèle et les pages d'un rapport ?", None,
     ["Le service Power BI, dans le navigateur", "Power BI Desktop", "L'application mobile Power BI", "Le portail d'administration Microsoft 365"], [1],
     "Power BI Desktop est l'outil de conception : Power Query, modèle, DAX et pages du rapport. Le service sert ensuite à publier, actualiser et partager ; l'application mobile à consulter."),
    ("multiple", "Quelles tâches relèvent du service Power BI ?", None,
     ["Programmer une actualisation planifiée", "Partager un rapport avec des collègues", "Gérer l'accès à un espace de travail", "Fusionner deux requêtes dans Power Query"], [0, 1, 2],
     "L'actualisation planifiée, le partage et la gestion des espaces de travail se font en ligne, sur le modèle publié. La fusion de requêtes se fait dans l'éditeur Power Query de Desktop."),
    ("single", "Quelle est la différence entre « Charger » et « Transformer les données » dans la fenêtre du navigateur ?", None,
     ["Charger importe en DirectQuery, Transformer en mode Importer",
      "Transformer les données ouvre l'éditeur Power Query avant le chargement",
      "Charger supprime automatiquement les doublons",
      "Il n'y a aucune différence"], [1],
     "Charger envoie les données telles quelles dans le modèle ; Transformer les données ouvre d'abord l'éditeur Power Query pour nettoyer et typer. Le mode de connectivité est un autre réglage."),
    ("single", "Un rapport doit afficher les données d'une base gigantesque avec la fraîcheur de la dernière minute. Quel mode de connectivité convient le mieux ?", None,
     ["Importer", "DirectQuery", "Un fichier CSV exporté chaque mois", "Aucun : Power BI ne peut pas lire une base de données"], [1],
     "DirectQuery n'importe pas les données : chaque visuel interroge la source, ce qui donne des données toujours à jour et convient aux très gros volumes, au prix de performances dépendant de la source."),
    ("true_false", "Power Query enregistre le résultat de chaque transformation, si bien qu'une actualisation n'a pas besoin de relire la source.", None,
     ["Vrai", "Faux"], [1],
     "Power Query enregistre une recette, la liste des étapes appliquées. À chaque actualisation, il relit la source et rejoue toutes les étapes dans l'ordre."),
    ("single", "Que se passe-t-il si vous supprimez l'étape « En-têtes promus » d'une requête dont l'étape suivante est « Type modifié » ?", None,
     ["Rien : les étapes sont indépendantes", "La première ligne de données est supprimée",
      "Les colonnes reprennent des noms génériques et l'étape « Type modifié » tombe en erreur",
      "Power Query recrée automatiquement l'étape"], [2],
     "Sans promotion des en-têtes, les colonnes s'appellent Column1, Column2… L'étape « Type modifié » cite les anciens noms de colonnes, introuvables : elle échoue, ainsi que les étapes qui en dépendent."),
    ("single", "Un CSV contient des dates au format 27/04/2026. Comment les typer de façon fiable, quel que soit le réglage du poste qui actualise ?", None,
     ["Type Texte, puis les convertir dans chaque visuel", "Modifier le type > Utilisation des paramètres régionaux > Date, Français (France)",
      "Type Nombre entier", "Laisser le type « Tout »"], [1],
     "Préciser les paramètres régionaux de la source indique à Power Query comment lire la date (jour/mois/année), indépendamment de la langue de l'ordinateur."),
    ("multiple", "Quelles options de l'onglet Affichage aident à repérer les défauts d'une colonne ?", None,
     ["Qualité de la colonne", "Distribution de colonne", "Profil de colonne", "Fermer et appliquer"], [0, 1, 2],
     "Les trois options de profilage montrent les valeurs valides, en erreur ou vides, le nombre de valeurs distinctes et uniques, et des statistiques détaillées. Fermer et appliquer charge les données dans le modèle."),
    ("single", "Le fichier clients brut contient « Ouest », « ouest » et des espaces en fin de ville. Quelle commande supprime les espaces au début et à la fin d'un texte ?", None,
     ["Transformer > Format > Supprimer les espaces", "Transformer > Format > MAJUSCULES",
      "Accueil > Supprimer les lignes > Supprimer les lignes vides", "Transformer > Fractionner la colonne"], [0],
     "Supprimer les espaces (trim) retire les espaces de début et de fin, sans toucher à ceux qui séparent les mots. La casse se corrige avec une autre commande du même menu Format."),
    ("single", "Le fichier brut de 8 lignes contient une ligne vide et un client en double. Combien de lignes reste-t-il après « Supprimer les lignes vides » puis « Supprimer les doublons » sur IdClient ?", None,
     ["8", "7", "5", "6"], [3],
     "La suppression de la ligne vide laisse 7 lignes ; la suppression du second C04 en laisse 6, une par client."),
]

# ---------------------------------------------------------------------------
# Module 2 — Transformer avec Power Query
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Deux façons de combiner des requêtes

Il est fréquent que les données d'une même analyse soient éparpillées. Power Query propose deux opérations de combinaison, à ne pas confondre :

| Opération | Image mentale | Résultat | Équivalent |
|---|---|---|---|
| **Ajouter des requêtes** | empiler des tables l'une **sous** l'autre | plus de **lignes** | `UNION ALL` en SQL, copier-coller sous un tableau Excel |
| **Fusionner des requêtes** | accoler des colonnes d'une table **à côté** d'une autre, grâce à une clé commune | plus de **colonnes** | jointure (`JOIN`) en SQL, RECHERCHEX en Excel |

Les deux se trouvent dans **Accueil > Combiner** de l'éditeur Power Query.

## Ajouter des requêtes : réunir 2025 et 2026

Lumen Café reçoit un fichier de ventes par année : `ventes_2025.csv` (12 lignes, V001 à V012) et `ventes_2026.csv` (12 lignes, V013 à V024). Les deux fichiers ont les mêmes colonnes.

1. Importez chaque fichier avec **Obtenir les données > Texte/CSV** et typez leurs colonnes (dates en paramètres régionaux français). Nommez les requêtes `Ventes 2025` et `Ventes 2026`.
2. Sélectionnez `Ventes 2025`, puis **Accueil > Combiner > Ajouter des requêtes > Ajouter des requêtes comme nouvelles**.
3. Choisissez **Deux tables**, la première `Ventes 2025`, la seconde `Ventes 2026`, puis **OK**.
4. Renommez la nouvelle requête `Ventes`.

Résultat : une table de **24 lignes** (12 + 12) et 6 colonnes. L'option **Trois tables ou plus** permet d'empiler d'autres années.

> **Ajouter des requêtes** aligne les colonnes **par leur nom**, pas par leur position. Si le fichier 2026 nommait la colonne `Qté` au lieu de `Quantité`, le résultat contiendrait **deux** colonnes : `Quantité` (vide, *null*, pour les lignes 2026) et `Qté` (vide pour les lignes 2025). Harmonisez les noms **avant** d'ajouter.

**Les requêtes intermédiaires.** `Ventes 2025` et `Ventes 2026` ne servent qu'à construire `Ventes`. Pour ne pas les charger dans le modèle, faites un clic droit sur chacune dans le volet **Requêtes** et décochez **Activer le chargement**. Elles restent utilisables par Power Query mais n'encombrent pas le modèle.

**Et quand il y a un fichier par mois ?** Plutôt que d'ajouter 36 requêtes à la main, placez tous les fichiers dans un même répertoire et utilisez **Obtenir les données > Dossier**, puis **Combiner et transformer les données**. Power Query applique la même recette à chaque fichier et empile les résultats. Un nouveau fichier déposé dans le dossier sera pris en compte à la prochaine actualisation.

## Fusionner des requêtes : récupérer la catégorie d'un produit

Supposons que l'on veuille, dès Power Query, la catégorie de chaque vente. La catégorie est dans la requête `Produits`, la vente ne contient que `IdProduit`.

1. Sélectionnez la requête `Ventes`, puis **Accueil > Combiner > Fusionner des requêtes > Fusionner des requêtes comme nouvelles**.
2. En haut, la table `Ventes` : cliquez sur l'en-tête **IdProduit**. En bas, choisissez `Produits` et cliquez sur son en-tête **IdProduit**.
3. **Type de jointure** : **Externe gauche (toutes de la première, correspondantes de la deuxième)**. Power Query indique en bas combien de lignes ont trouvé une correspondance : ici 24 sur 24.
4. Validez : une nouvelle colonne `Produits` apparaît, dont chaque cellule contient une **table** imbriquée.
5. Cliquez sur l'icône à deux flèches de l'en-tête de cette colonne (**Développer**), cochez seulement **Catégorie**, décochez **Utiliser le nom de la colonne d'origine comme préfixe**, puis **OK**.

Chaque vente porte maintenant sa catégorie : 12 ventes « Café », 6 « Thé » et 6 « Accessoires ».

## Les six types de jointure

| Type de jointure (libellé Power Query) | Lignes conservées |
|---|---|
| **Externe gauche** | toutes les lignes de la première table, avec les correspondances de la seconde (*null* si aucune) |
| **Externe droite** | toutes les lignes de la seconde table, avec les correspondances de la première |
| **Externe entière** | toutes les lignes des deux tables |
| **Interne** | seulement les lignes qui ont une correspondance des deux côtés |
| **Anti gauche** | les lignes de la première table **sans** correspondance dans la seconde |
| **Anti droite** | les lignes de la seconde table **sans** correspondance dans la première |

Les jointures **anti** sont précieuses pour **contrôler la qualité** : fusionnez `Produits` (première table) avec `Ventes` (seconde) en **Anti gauche** sur IdProduit, et vous obtenez la liste des produits jamais vendus. Résultat sur nos données : une seule ligne, **P07 Sirop vanille**.

> La fusion compare les clés **exactement** : « p01 » ne correspond pas à « P01 », et « P01 » suivi d'une espace non plus. Nettoyez et typez les colonnes clés des deux côtés avant de fusionner. L'option **Utiliser la correspondance approximative** existe, mais réservez-la aux cas où vous comprenez bien ses réglages.

## Fusionner ou relier ?

Au module 3, vous verrez qu'un **modèle en étoile** relie `Ventes` à `Produits` par une **relation**, sans recopier la catégorie dans chaque vente. Alors, quand fusionner ?

- **Fusionnez** pour **construire** une table : compléter une dimension (ajouter la région à partir d'une table Ville → Région), détecter des anomalies (jointures anti), aplatir des tables trop découpées (une table Catégories séparée de Produits).
- **Reliez** (module 3) les tables de faits et de dimensions : c'est plus léger, plus souple et c'est ce que le moteur de Power BI attend.

Dans la suite de la formation, la requête `Ventes` ne garde donc **pas** la catégorie : la fusion ci-dessus était un exercice de découverte. Vous pouvez supprimer la requête créée par la fusion, ou désactiver son chargement.

## À retenir

- **Ajouter des requêtes** empile des tables (plus de lignes) ; les colonnes sont alignées **par nom**.
- **Fusionner des requêtes** accole des colonnes grâce à une **clé** commune (plus de colonnes), puis on **développe** la colonne de tables imbriquées.
- Six jointures : externe gauche, externe droite, externe entière, interne, anti gauche, anti droite.
- Les jointures **anti** révèlent les lignes orphelines (produits jamais vendus, ventes sans client connu).
- Décochez **Activer le chargement** pour les requêtes intermédiaires ; utilisez le connecteur **Dossier** pour de nombreux fichiers de même structure.

## Exercices

### Exercice 1 — Combien de lignes ?

On fusionne `Ventes` (24 lignes) avec `Clients` (6 lignes) sur IdClient. Combien de lignes obtient-on avec une jointure externe gauche ? Avec une jointure anti gauche ? Et si l'on ajoutait (append) `Ventes 2025` et `Ventes 2026` en y ajoutant aussi par erreur une deuxième fois `Ventes 2026` ?

```solution-text
- Externe gauche : 24 lignes (chaque vente trouve exactement un client, car IdClient est unique
  dans Clients).
- Anti gauche : 0 ligne (aucune vente sans client connu).
- Ajout de trois tables dont 2026 en double : 12 + 12 + 12 = 36 lignes, et le chiffre
  d'affaires 2026 serait compté deux fois. Une distribution de colonne sur IdVente
  (24 valeurs distinctes pour 36 lignes) révélerait l'erreur.
```

### Exercice 2 — Clients sans achat en 2025

Quelle combinaison de requêtes utilisez-vous pour lister les clients qui n'ont rien acheté en 2025 ? Quel est le résultat sur nos données ?

```solution-text
Fusionner Clients (première table) avec Ventes 2025 (seconde) sur IdClient, jointure Anti gauche.
Résultat : aucune ligne. Les six clients ont tous acheté en 2025
(C01 : V001 et V007, C02 : V002 et V008, C03 : V003 et V009, C04 : V004 et V010,
C05 : V005 et V011, C06 : V006 et V012).
```

### Exercice 3 — Une clé qui ne correspond pas

Après une fusion Ventes / Produits en externe gauche, la colonne Catégorie développée contient *null* pour toutes les ventes de P05. Donnez deux causes possibles et la façon de les vérifier.

```solution-text
1. La clé diffère légèrement dans l'une des tables : « P05 » suivi d'une espace, « p05 »,
   ou un O majuscule à la place du zéro. Vérification : Supprimer les espaces / harmoniser la
   casse sur IdProduit des deux côtés, puis refaire la fusion.
2. Les types diffèrent ou la ligne P05 manque dans Produits (fichier incomplet). Vérification :
   une jointure Anti gauche Ventes → Produits liste les ventes orphelines ; un filtre sur
   IdProduit dans Produits montre si P05 existe.
```
"""

M2_L2 = r"""
## Ajouter des colonnes calculées dans Power Query

Le fichier de ventes contient la quantité et le prix unitaire, mais pas le **montant**. Calculons-le dès Power Query, une fois pour toutes.

**Colonne personnalisée.** Dans la requête `Ventes`, choisissez **Ajouter une colonne > Colonne personnalisée**. Nommez la colonne `Montant` et saisissez la formule (en langage M, que vous découvrirez à la leçon suivante ; double-cliquez sur les noms de colonnes à droite pour les insérer) :

```powerquery
[Quantité] * [Prix unitaire]
```

Typez ensuite la nouvelle colonne (Nombre décimal fixe ou Nombre entier : ici tous les montants sont entiers). Quelques résultats :

| IdVente | Quantité | Prix unitaire | Montant |
|---|---|---|---|
| V001 | 20 | 24 | 480 |
| V005 | 4 | 45 | 180 |
| V018 | 5 | 45 | 225 |
| V023 | 30 | 24 | 720 |

Le total de la colonne Montant vaut **8 124 €** : 3 651 € pour 2025 et 4 473 € pour 2026.

**Colonne conditionnelle.** Pour classer les ventes, **Ajouter une colonne > Colonne conditionnelle** ouvre un assistant « Si… Alors… Sinon » sans formule à écrire. Exemple : nom `Taille`, *Si Montant est supérieur ou égal à 500 Alors « Grande » Sinon « Standard »*. Six ventes sont « Grande » : V002 (540), V008 (600), V013 (600), V014 (630), V020 (528) et V023 (720).

**Colonne à partir d'exemples.** Vous tapez le résultat attendu sur une ou deux lignes et Power Query devine la transformation (extraire l'année, concaténer deux colonnes…). Vérifiez toujours la formule qu'il propose en haut de la fenêtre avant de valider.

> Calculer une colonne dans Power Query ou en DAX ? Règle pratique : si la valeur ne dépend que de la **ligne** elle-même et ne change pas selon les filtres du rapport (montant = quantité × prix), Power Query est un excellent endroit. Les calculs qui doivent réagir aux filtres (totaux, pourcentages, cumuls) seront des **mesures DAX** au module 4.

## Dépivoter : des colonnes vers des lignes

La direction commerciale fixe des objectifs mensuels de chiffre d'affaires pour 2026. Elle les envoie dans ce tableau, très lisible pour un humain :

| Région | Janvier | Février | Mars | Avril |
|---|---|---|---|---|
| Nord | 1000 | 600 | 500 | 400 |
| Sud | 900 | 600 | 300 | 600 |
| Ouest | 300 | 200 | 500 | 200 |

Ce format **large** est pratique à saisir mais difficile à exploiter : pour filtrer « mars » ou ajouter mai, il faudrait toucher à la structure. Power BI préfère le format **long** (une ligne par région **et** par mois), obtenu en **dépivotant** (*unpivot*) :

1. Importez le tableau dans une requête `Objectifs`.
2. Sélectionnez la colonne **Région** (la colonne qui doit **rester**).
3. **Transformer > Dépivoter les colonnes > Dépivoter les autres colonnes**.
4. Renommez `Attribut` en `Mois` et `Valeur` en `Objectif`.

Résultat : **12 lignes** (3 régions × 4 mois).

| Région | Mois | Objectif |
|---|---|---|
| Nord | Janvier | 1000 |
| Nord | Février | 600 |
| Nord | Mars | 500 |
| Nord | Avril | 400 |
| Sud | Janvier | 900 |
| … | … | … |
| Ouest | Avril | 200 |

> Choisissez **Dépivoter les autres colonnes** plutôt que de sélectionner les quatre mois et cliquer sur **Dépivoter les colonnes**. La recette indique alors « tout sauf Région » : si le tableau de mai arrive avec une colonne **Mai** en plus, elle sera dépivotée automatiquement à la prochaine actualisation.

L'objectif annuel (janvier à avril) par région se lit désormais facilement : Nord 2 500 €, Sud 2 400 €, Ouest 1 200 €, total 6 100 €. Comparés aux ventes réelles de janvier à avril 2026 (Nord 1 380 €, Sud 1 785 €, Ouest 1 308 €), seul l'Ouest dépasse son objectif : un sujet de discussion tout trouvé pour le tableau de bord.

## Pivoter : des lignes vers des colonnes

L'opération inverse, **Transformer > Colonne pivot** (*pivot*), transforme les valeurs d'une colonne en en-têtes de colonnes. Elle sert surtout à **préparer un export** ou à corriger un fichier livré au format long alors qu'on le veut large. Sélectionnez la colonne dont les valeurs deviendront des en-têtes (par exemple `Mois`), puis indiquez la colonne de valeurs (`Objectif`) et, dans les options avancées, la fonction d'agrégation (Somme, Nombre, Ne pas agréger…).

Dans un modèle Power BI, on **dépivote** beaucoup plus souvent qu'on ne pivote : les visuels (matrices, graphiques) se chargent eux-mêmes de « mettre en colonnes » à l'affichage.

## Regrouper par

**Transformer > Regrouper par** résume une table, comme un tableau croisé dynamique figé. Exemple sur la requête `Ventes` (après la fusion de la leçon précédente qui ajoute la catégorie) : regrouper par **Catégorie**, nouvelle colonne `CA` = **Somme** de `Montant`, nouvelle colonne `Nb ventes` = **Compter les lignes**.

| Catégorie | CA | Nb ventes |
|---|---|---|
| Café | 6180 | 12 |
| Thé | 954 | 6 |
| Accessoires | 990 | 6 |

> Attention : un regroupement dans Power Query **perd le détail**. Si vous chargez seulement cette table, impossible ensuite de filtrer par client ou par mois. Dans un rapport, on charge la table détaillée et on laisse les **visuels** et les **mesures** faire les totaux. **Regrouper par** sert surtout à préparer des tables techniques ou à réduire un volume énorme.

## À retenir

- **Colonne personnalisée** (formule M) et **Colonne conditionnelle** (assistant) ajoutent des calculs ligne par ligne.
- Les calculs qui ne dépendent que de la ligne peuvent se faire dans Power Query ; ceux qui réagissent aux filtres seront des **mesures DAX**.
- **Dépivoter les autres colonnes** transforme un tableau large (mois en colonnes) en tableau long, robuste aux nouvelles colonnes.
- **Colonne pivot** fait l'inverse ; elle est rarement nécessaire dans un modèle.
- **Regrouper par** résume une table mais fait perdre le détail.

## Exercices

### Exercice 1 — Montants

Calculez le montant des ventes V006, V012 et V021, puis le total des montants du mois de mars 2026 (V019 à V021).

```solution-text
V006 : 12 × 12 = 144 €
V012 : 3 × 45 = 135 €
V021 : 25 × 18 = 450 €
Mars 2026 : V019 15 × 12 = 180, V020 22 × 24 = 528, V021 450 → 180 + 528 + 450 = 1 158 €.
```

### Exercice 2 — Dépivoter un tableau de stocks

Un fichier de stocks contient les colonnes `IdProduit`, `Produit`, `Lille`, `Marseille`, `Nantes` (une colonne de quantité par entrepôt) et 7 lignes. Quelles colonnes sélectionnez-vous avant **Dépivoter les autres colonnes** ? Combien de lignes obtenez-vous ? Comment renommez-vous les nouvelles colonnes ?

```solution-text
Sélectionnez IdProduit ET Produit (les colonnes qui doivent rester), puis
Transformer > Dépivoter les colonnes > Dépivoter les autres colonnes.
Résultat : 7 produits × 3 entrepôts = 21 lignes.
Renommez « Attribut » en « Entrepôt » et « Valeur » en « Stock ».
(Les cellules vides, null, ne produisent pas de ligne lors du dépivotage : avec des trous,
on obtiendrait moins de 21 lignes.)
```

### Exercice 3 — Colonne conditionnelle à trois niveaux

Créez une colonne `Taille` avec trois niveaux : « Grande » à partir de 500 €, « Moyenne » à partir de 200 €, « Petite » sinon. Dans quel ordre écrivez-vous les clauses ? Combien de ventes « Moyenne » obtenez-vous ?

```solution-text
Ordre : Si Montant >= 500 Alors « Grande »
        Sinon si Montant >= 200 Alors « Moyenne »
        Sinon « Petite ».
(La première condition vraie l'emporte : tester >= 200 en premier classerait 720 en « Moyenne ».)
Ventes « Moyenne » (200 à 499) : V001 480, V004 360, V009 360, V011 432, V016 480,
V017 210, V018 225, V021 450 → 8 ventes.
(Grande : 6 ventes ; Petite : 10 ventes ; total 24.)
```
"""

M2_L3 = r"""
## Ce que Power Query écrit pour vous

Chaque clic dans Power Query produit une ligne de code dans un langage appelé **M** (de son nom officiel *Power Query Formula Language*). Vous n'avez pas besoin de savoir l'écrire pour utiliser Power Query, mais savoir le **lire** permet de comprendre une recette, de corriger une étape cassée et d'appliquer de petites retouches impossibles par les menus.

Deux façons de voir le code :

- la **barre de formule** (à activer dans **Affichage > Barre de formule**) affiche le code de l'étape sélectionnée ;
- l'**Éditeur avancé** (**Accueil > Éditeur avancé**) affiche la requête entière.

> Cette leçon est un **aperçu** : le langage M est riche, et l'objectif est de savoir lire une requête, pas de devenir développeur M. Les formules de cette leçon ont été relues avec soin ; testez-les dans votre propre fichier.

## Anatomie d'une requête

Voici, simplifiée, la requête `Clients` de la leçon 3 du module 1 telle que l'affiche l'Éditeur avancé (le chemin du fichier est fictif) :

```powerquery
let
    Source = Csv.Document(File.Contents("C:\Donnees\clients.csv"), [Delimiter = ";", Encoding = 65001]),
    #"En-têtes promus" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    #"Type modifié" = Table.TransformColumnTypes(#"En-têtes promus",
        {{"IdClient", type text}, {"Client", type text}, {"Ville", type text}, {"Région", type text}}),
    #"Lignes vides supprimées" = Table.SelectRows(#"Type modifié",
        each not List.IsEmpty(List.RemoveMatchingItems(Record.FieldValues(_), {"", null}))),
    #"Doublons IdClient supprimés" = Table.Distinct(#"Lignes vides supprimées", {"IdClient"}),
    #"Espaces supprimés" = Table.TransformColumns(#"Doublons IdClient supprimés",
        {{"Client", Text.Trim, type text}, {"Ville", Text.Trim, type text}, {"Région", Text.Trim, type text}}),
    #"Casse Ville et Région" = Table.TransformColumns(#"Espaces supprimés",
        {{"Ville", Text.Proper, type text}, {"Région", Text.Proper, type text}})
in
    #"Casse Ville et Région"
```

Ce qu'il faut savoir lire :

| Élément | Signification |
|---|---|
| `let … in …` | `let` liste les étapes ; `in` désigne l'étape dont le résultat est renvoyé (en général la dernière) |
| `Source = …` | une étape : un **nom**, le signe `=` et une **expression** ; les étapes sont séparées par des virgules |
| `#"En-têtes promus"` | un nom d'étape contenant des espaces ou des accents s'écrit `#"…"` |
| `Table.PromoteHeaders(Source, …)` | chaque étape prend **l'étape précédente** en premier argument : c'est ce qui forme la chaîne |
| `Table.…`, `Text.…`, `List.…` | les fonctions sont rangées par familles (tables, textes, listes, dates…) |
| `{ … }` | une **liste** ; `{{"IdClient", type text}, …}` est une liste de paires colonne/type |
| `[ … ]` | un **enregistrement** (des champs nommés), par exemple les options `[Delimiter = ";"]` |
| `each …` | une petite fonction appliquée à chaque ligne ; `_` désigne la ligne courante |

> Le langage M est **sensible à la casse** : `Text.Trim` fonctionne, `text.trim` provoque une erreur, et le texte `"Nord"` est différent de `"nord"` dans une comparaison. Les noms de fonctions sont toujours en anglais, et les arguments sont séparés par des **virgules**, quelle que soit la langue de Power BI.

## Le mot-clé each

`each` évite d'écrire une fonction complète. Dans une colonne personnalisée ou un filtre, `[Quantité]` désigne la colonne Quantité de **la ligne en cours**. Ainsi, la colonne `Montant` de la leçon précédente correspond à l'étape :

```powerquery
#"Montant ajouté" = Table.AddColumn(#"Type modifié", "Montant",
    each [Quantité] * [#"Prix unitaire"], Int64.Type)
```

Notez `[#"Prix unitaire"]` : un nom de colonne avec une espace peut aussi s'écrire avec la syntaxe `#"…"`. Dans la fenêtre **Colonne personnalisée**, Power Query accepte `[Prix unitaire]` et ajoute lui-même `each`.

Un filtre « garder les ventes d'au moins 500 € » s'écrit :

```powerquery
#"Grandes ventes" = Table.SelectRows(#"Montant ajouté", each [Montant] >= 500)
```

Sur nos 24 ventes, cette étape garde 6 lignes.

## Les combinaisons en M

Les opérations de la leçon 1 ont aussi leur traduction :

```powerquery
// Ajouter des requêtes (empiler)
Ventes = Table.Combine({#"Ventes 2025", #"Ventes 2026"}),

// Fusionner des requêtes (jointure externe gauche) puis développer la catégorie
Fusion = Table.NestedJoin(Ventes, {"IdProduit"}, Produits, {"IdProduit"}, "Produits", JoinKind.LeftOuter),
Categorie = Table.ExpandTableColumn(Fusion, "Produits", {"Catégorie"}, {"Catégorie"}),

// Dépivoter les autres colonnes
Objectifs = Table.UnpivotOtherColumns(Source, {"Région"}, "Mois", "Objectif")
```

Les deux barres obliques `//` introduisent un **commentaire** sur une ligne ; `/* … */` encadre un commentaire sur plusieurs lignes. Les autres types de jointure s'écrivent `JoinKind.Inner`, `JoinKind.RightOuter`, `JoinKind.FullOuter`, `JoinKind.LeftAnti` et `JoinKind.RightAnti`.

## Des retouches utiles à la main

**Un paramètre pour le chemin des fichiers.** Les chemins comme `C:\Donnees\` sont écrits en dur dans chaque requête : si le dossier change, il faut modifier toutes les requêtes. Créez plutôt un paramètre avec **Accueil > Gérer les paramètres > Nouveau paramètre** (nom `Dossier`, type Texte, valeur `C:\Donnees\`), puis remplacez le chemin dans chaque source :

```powerquery
Source = Csv.Document(File.Contents(Dossier & "ventes_2026.csv"), [Delimiter = ";", Encoding = 65001])
```

L'opérateur `&` concatène deux textes. Une fois le rapport publié, la valeur d'un paramètre peut se modifier depuis les paramètres du modèle dans le service, sans rouvrir Desktop.

**Réparer une étape après le renommage d'une colonne.** Si la source renomme `Qté` en `Quantité`, l'étape `Type modifié` signale « La colonne 'Qté' de la table est introuvable ». Ouvrez l'Éditeur avancé, remplacez `"Qté"` par `"Quantité"` aux endroits concernés, et la recette repart.

## Le pliage des requêtes

Quand la source est une **base de données**, Power Query essaie de traduire vos étapes (filtres, colonnes supprimées, regroupements) en une seule requête SQL exécutée **par la base** : c'est le **pliage de requêtes** (*query folding*). La base renvoie alors seulement les lignes et colonnes utiles, ce qui accélère beaucoup l'actualisation.

- Clic droit sur une étape : si **Afficher la requête native** est disponible (et non grisé), l'étape est pliée. Certaines versions, notamment Power Query Online, affichent aussi des **indicateurs de pliage** à côté de chaque étape.
- Certaines étapes cassent le pliage pour toutes les suivantes (selon le connecteur : ajout d'une colonne d'index, certaines fonctions de texte…). Placez donc **en premier** les étapes qui réduisent le volume : filtres de lignes et suppression de colonnes.

Les fichiers CSV et Excel ne se plient pas (il n'y a pas de moteur de requêtes derrière) : la notion concerne surtout les bases de données.

## À retenir

- Chaque clic produit du code **M** ; la **barre de formule** et l'**Éditeur avancé** permettent de le lire.
- Une requête est un bloc `let … in` : une suite d'étapes nommées, chacune utilisant la précédente.
- `each` applique une expression à chaque ligne ; `[Colonne]` y désigne la valeur de la ligne courante.
- M est **sensible à la casse** ; ses fonctions sont en anglais et ses arguments séparés par des virgules.
- Les **paramètres** évitent les chemins en dur ; le **pliage de requêtes** délègue le travail à la base de données.

## Exercices

### Exercice 1 — Lire une étape

Expliquez en une phrase ce que fait cette étape et combien de lignes elle renvoie sur la table Ventes de 24 lignes.

```powerquery
#"Lignes filtrées" = Table.SelectRows(Ventes, each [IdClient] = "C02" or [IdClient] = "C05")
```

```solution-text
Elle garde les ventes dont le client est C02 ou C05, c'est-à-dire les ventes de la région Sud :
V002, V005, V008, V011 (2025) et V014, V017, V018, V023 (2026), soit 8 lignes.
```

### Exercice 2 — Trouver l'erreur

Cette étape provoque une erreur. Trouvez les deux problèmes.

```powerquery
#"Texte nettoyé" = table.TransformColumns(Source, {{"Ville", Text.trim, type text}})
```

```solution-powerquery
#"Texte nettoyé" = Table.TransformColumns(Source, {{"Ville", Text.Trim, type text}})
// M est sensible à la casse : la famille s'écrit Table (T majuscule)
// et la fonction Text.Trim (T majuscule à Trim).
```

### Exercice 3 — Écrire une colonne personnalisée

Écrivez l'étape M qui ajoute à `#"Montant ajouté"` une colonne `Année` contenant l'année de la colonne `Date` (fonction `Date.Year`), typée en nombre entier.

```solution-powerquery
#"Année ajoutée" = Table.AddColumn(#"Montant ajouté", "Année", each Date.Year([Date]), Int64.Type)
```
"""

QUIZ_M2 = [
    ("single", "Vous devez réunir les ventes de 2025 et celles de 2026, deux fichiers aux colonnes identiques. Quelle opération utilisez-vous ?", None,
     ["Fusionner des requêtes", "Ajouter des requêtes", "Colonne pivot", "Regrouper par"], [1],
     "Ajouter des requêtes empile les tables l'une sous l'autre : on obtient plus de lignes. La fusion accole des colonnes grâce à une clé commune."),
    ("single", "Comment « Ajouter des requêtes » aligne-t-il les colonnes des deux tables ?", None,
     ["Par leur position", "Par leur type", "Par leur nom", "Au hasard"], [2],
     "Les colonnes sont alignées par nom. Une colonne nommée différemment dans l'un des fichiers produit deux colonnes distinctes, remplies de null pour les lignes de l'autre fichier."),
    ("single", "Quel type de jointure liste les produits qui n'ont jamais été vendus, si Produits est la première table et Ventes la seconde ?", None,
     ["Anti gauche", "Interne", "Externe gauche", "Externe entière"], [0],
     "La jointure anti gauche garde les lignes de la première table sans correspondance dans la seconde : ici, le produit P07, jamais vendu."),
    ("multiple", "Une fusion Ventes / Produits sur IdProduit ne trouve aucune correspondance pour P05. Quelles causes sont plausibles ?", None,
     ["Une espace en fin de « P05 » dans l'une des tables", "« p05 » écrit en minuscules dans l'une des tables",
      "La ligne P05 est absente de la table Produits", "La table Ventes contient plus de 10 lignes"], [0, 1, 2],
     "La fusion compare les clés exactement : une espace, une casse différente ou une ligne manquante empêchent la correspondance. Le nombre de lignes n'a aucune influence."),
    ("single", "Le tableau des objectifs a une colonne Région et une colonne par mois. Quelle commande produit une ligne par région et par mois, en restant valable si une colonne « Mai » est ajoutée ?", None,
     ["Sélectionner les mois puis Dépivoter les colonnes", "Sélectionner Région puis Dépivoter les autres colonnes",
      "Colonne pivot sur Région", "Regrouper par Région"], [1],
     "Dépivoter les autres colonnes enregistre « tout sauf Région » : une nouvelle colonne de mois sera dépivotée automatiquement à la prochaine actualisation."),
    ("single", "Le tableau des objectifs (3 régions, 4 colonnes de mois) est dépivoté. Combien de lignes obtient-on ?", None,
     ["3", "4", "7", "12"], [3],
     "Chaque région produit une ligne par mois : 3 × 4 = 12 lignes, avec les colonnes Région, Mois et Objectif."),
    ("true_false", "Après un « Regrouper par » Catégorie dans Power Query, le rapport peut encore filtrer le chiffre d'affaires par client.", None,
     ["Vrai", "Faux"], [1],
     "Le regroupement résume la table et fait perdre le détail : la colonne IdClient n'existe plus dans le résultat. On charge plutôt la table détaillée et on laisse les mesures faire les totaux."),
    ("single", "Dans le langage M, que désigne [Quantité] dans l'expression each [Quantité] * 2 ?", None,
     ["La colonne entière Quantité", "La valeur de Quantité pour la ligne en cours", "Le total de la colonne Quantité", "Un paramètre de requête"], [1],
     "each définit une fonction appliquée à chaque ligne ; [Quantité] y désigne la valeur de la colonne Quantité pour la ligne traitée."),
    ("multiple", "Quelles affirmations sur le langage M sont exactes ?", None,
     ["Il est sensible à la casse", "Une requête s'écrit sous la forme let … in …",
      "Les noms de fonctions sont traduits en français dans la version française", "Un nom d'étape avec espaces s'écrit #\"…\""], [0, 1, 3],
     "M distingue majuscules et minuscules, organise les étapes dans un bloc let … in et note #\"…\" les noms avec espaces. Ses fonctions gardent leur nom anglais (Table.SelectRows, Text.Trim…) dans toutes les langues."),
    ("single", "Qu'est-ce que le pliage de requêtes (query folding) ?", None,
     ["La compression des données importées dans le fichier .pbix",
      "La traduction des étapes Power Query en une requête exécutée par la source de données",
      "Le regroupement de plusieurs requêtes dans un dossier du volet Requêtes",
      "La suppression automatique des étapes inutiles"], [1],
     "Avec une base de données, Power Query traduit si possible les étapes en requête native (SQL) : la base filtre et réduit les données elle-même, ce qui accélère l'actualisation."),
]

MODULES = [
    {
        "position": 1,
        "title": "Prendre en main Power BI et Power Query",
        "description": "Découvrir Desktop et le service, se connecter aux sources, typer et nettoyer les données.",
        "status": "published",
        "lessons": [
            ("decouvrir-power-bi", "Découvrir Power BI",
             "Desktop, service, usages, étapes d'un projet et données de la formation.", M1_L1, 30),
            ("connexion-sources", "Se connecter aux sources de données",
             "Obtenir les données, Importer ou DirectQuery, étapes appliquées et types.", M1_L2, 35),
            ("nettoyer-donnees", "Nettoyer les données",
             "Profilage, lignes vides, doublons, espaces, casse et valeurs manquantes.", M1_L3, 35),
        ],
        "quiz": ("Quiz — Prendre en main Power BI et Power Query", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Transformer avec Power Query",
        "description": "Combiner des requêtes, ajouter des colonnes, dépivoter et lire le langage M.",
        "status": "published",
        "lessons": [
            ("fusion-ajout-requetes", "Ajouter et fusionner des requêtes",
             "Empiler des fichiers, joindre deux tables et choisir le type de jointure.", M2_L1, 35),
            ("colonnes-pivot-depivot", "Colonnes calculées, pivot et dépivot",
             "Colonne personnalisée et conditionnelle, dépivoter, pivoter, regrouper.", M2_L2, 35),
            ("langage-m", "Le langage M en aperçu",
             "Lire une requête let … in, each, paramètres et pliage de requêtes.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Transformer avec Power Query", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Modéliser les données",
        "description": "Construire un modèle en étoile, régler les relations et ajouter une table de dates.",
        "status": "published",
        "lessons": [
            ("schema-en-etoile", "Le modèle en étoile",
             "Tables de faits et de dimensions, granularité, clés.", _m35.M3_L1, 35),
            ("relations-cardinalite", "Relations, cardinalité et sens du filtrage",
             "Créer des relations, propagation des filtres, relations inactives.", _m35.M3_L2, 35),
            ("table-de-dates", "La table de dates",
             "CALENDAR, colonnes d'année et de mois, tri et marquage.", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Modéliser les données", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Calculer avec DAX",
        "description": "Écrire des mesures, maîtriser CALCULATE et le contexte de filtre, comparer les périodes.",
        "status": "published",
        "lessons": [
            ("mesures-dax", "Colonnes calculées et mesures",
             "SUM, AVERAGE, COUNTROWS, DISTINCTCOUNT, DIVIDE et RELATED.", _m35.M4_L1, 40),
            ("calculate-contexte", "CALCULATE et le contexte de filtre",
             "Modifier les filtres, FILTER, ALL, part du total et variables.", _m35.M4_L2, 40),
            ("intelligence-temporelle", "L'intelligence temporelle",
             "TOTALYTD, SAMEPERIODLASTYEAR, DATEADD et évolution sur un an.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Calculer avec DAX", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Visualiser, publier et partager",
        "description": "Construire des pages lisibles, publier, actualiser, sécuriser et partager.",
        "status": "published",
        "lessons": [
            ("visuels-interactions", "Visuels et interactions",
             "Cartes, matrices, segments, interactions, info-bulles, mise en forme conditionnelle.", _m35.M5_L1, 40),
            ("conception-publication", "Concevoir, publier et gouverner",
             "Rapport lisible, signets, publication, actualisation, partage et performances.", _m35.M5_L2, 40),
            ("mini-projet-tableau-de-bord", "Mini-projet : le tableau de bord des ventes",
             "Du fichier brut au rapport publié et sécurisé par région.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Visualiser, publier et partager", _m35.QUIZ_M5),
    },
]
