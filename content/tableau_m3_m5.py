"""Modules 3 à 5 de la formation « Tableau » (importé par content/tableau.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Filtrer et calculer
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Les familles de filtres

Tableau propose plusieurs sortes de filtres. Ils ne s'appliquent **pas tous au même moment**, et cet ordre change parfois les résultats. Voici les principaux, du premier au dernier appliqué.

| Filtre | Où le créer | Effet |
|---|---|---|
| **Filtre d'extraction** | options de l'extrait (page Source de données) | les lignes exclues ne sont jamais copiées dans l'extrait |
| **Filtre de source de données** | lien **Filtres > Ajouter** en haut à droite de la page Source de données | s'applique à toutes les feuilles qui utilisent la source |
| **Filtre de contexte** | clic droit sur un filtre > **Ajouter au contexte** | crée un sous-ensemble sur lequel les filtres suivants sont calculés |
| **Filtre de dimension** | une dimension sur la fiche Filtres | garde ou exclut des valeurs (Région = Sud) |
| **Filtre de mesure** | une mesure sur la fiche Filtres | garde les repères dont la valeur agrégée est dans une plage |
| **Filtre de calcul de table** | un calcul de table sur la fiche Filtres | masque des repères **après** tous les calculs |

> Un filtre de source de données est utile pour la sécurité et la performance (par exemple, ne jamais exposer les commandes de test), mais il est invisible depuis les feuilles : documentez-le.

## Les filtres de dimension

Faites glisser une dimension sur **Filtres** : la boîte de dialogue propose quatre onglets.

- **Général** : cocher ou décocher des valeurs. L'option **Exclure** inverse la sélection.
- **Caractère générique** (*Wildcard*) : valeurs qui contiennent, commencent ou finissent par un texte (par exemple les clients qui contiennent « Studio »).
- **Condition** : valeurs qui vérifient une condition sur une mesure, par exemple les clients dont `SOMME(Profit)` est inférieure à 0.
- **Premiers** (*Top*) : les N premières ou dernières valeurs selon une mesure, par exemple les 3 produits qui vendent le plus.

Pour un champ **date**, Tableau propose d'abord de filtrer sur des **dates relatives** (cette année, les 3 derniers mois…), une **plage de dates**, ou une partie de date (années, mois…). Les dates relatives sont précieuses pour un tableau de bord qui doit rester à jour sans retouche.

## Les filtres de mesure

Faites glisser **Ventes** sur Filtres. Tableau demande d'abord **comment agréger** : choisissez **Somme**. Puis réglez la **Plage de valeurs**, **Au moins** ou **Au plus**. Dans une vue par client, le filtre `SOMME(Ventes)` au moins 2 000 garde 2 clients : Agence Horizon (2 710) et Mairie de Valbreuil (2 344).

Le filtre porte sur la **valeur agrégée au niveau de la vue**. Si vous choisissez au contraire **Toutes les valeurs** à la première étape, il filtre chaque **ligne** de la source avant l'agrégation : « Ventes au moins 500 » ne garderait alors que les lignes de commande de 500 € ou plus.

## Afficher un filtre interactif

Clic droit sur la pilule > **Afficher le filtre**. Le menu de la carte de filtre permet de choisir son style (liste à valeur unique, liste à valeurs multiples, liste déroulante, curseur, plage…) et des options importantes :

- **Seules les valeurs pertinentes** : la liste ne propose que les valeurs compatibles avec les autres filtres (choisir Région = Est ne laisse que le Collège des Tilleuls dans le filtre Client). Pratique, mais chaque changement relance une requête : à utiliser avec modération sur de gros volumes ;
- **Appliquer aux feuilles de calcul** : le filtre peut s'appliquer à la seule feuille, à des feuilles sélectionnées, ou à toutes celles qui utilisent la même source. Une petite icône sur la pilule signale un filtre partagé.

## L'ordre des opérations

Voici l'ordre d'application, simplifié, que Tableau documente sous le nom d'**ordre des opérations** (*Order of Operations*) :

1. filtres d'extraction ;
2. filtres de source de données ;
3. filtres de **contexte** ;
4. expressions **FIXED** (module 4), ensembles, filtres **Premiers** et filtres par **condition** ;
5. filtres de **dimension** ;
6. expressions **INCLUDE** et **EXCLUDE** (module 4) ;
7. filtres de **mesure** ;
8. **calculs de table** (leçon 3), puis filtres de calcul de table.

Retenez surtout la place du filtre **Premiers** (étape 4) **avant** les filtres de dimension ordinaires (étape 5).

## Le piège du Top N et le filtre de contexte

Vous voulez les **3 produits qui vendent le plus dans l'Est**. Vous construisez une vue Produit / `SOMME(Ventes)`, ajoutez un filtre **Premiers** « 3 premiers par Somme de Ventes » sur Produit, puis un filtre Région = Est. Résultat : **une seule barre**, Écran 27 pouces, 900 €.

Pourquoi ? Les deux filtres sont des filtres de dimension et s'appliquent **indépendamment** : le Top 3 est calculé sur **toutes les régions** (Bureau assis-debout, Écran 27 pouces, Chaise ergonomique), puis le filtre Est ne garde que les produits vendus dans l'Est. Or l'Est n'a acheté ni bureau ni chaise.

**La correction** : clic droit sur le filtre Région > **Ajouter au contexte**. La pilule devient **grise** et remonte en haut de la fiche Filtres. Le filtre Région s'applique maintenant à l'étape 3, **avant** le Top 3 : la vue montre les 3 meilleurs produits **de l'Est**.

Le même raisonnement, refait avec pandas pour vérifier les chiffres :

```python
import pandas as pd

# (produit, région, ventes) pour les 22 lignes de commande
lignes = [
    ("Chaise ergonomique", "Nord", 720), ("Écran 27 pouces", "Sud", 500),
    ("Ramette de papier", "Est", 300), ("Bureau assis-debout", "Ouest", 900),
    ("Chaise ergonomique", "Ouest", 360), ("Chaise ergonomique", "Sud", 864),
    ("Casque audio", "Ouest", 80), ("Classeurs", "Nord", 100),
    ("Bureau assis-debout", "Sud", 405), ("Écran 27 pouces", "Est", 900),
    ("Ramette de papier", "Ouest", 180), ("Bureau assis-debout", "Sud", 1080),
    ("Écran 27 pouces", "Nord", 750), ("Casque audio", "Nord", 240),
    ("Chaise ergonomique", "Ouest", 180), ("Casque audio", "Sud", 400),
    ("Chaise ergonomique", "Ouest", 540), ("Classeurs", "Est", 200),
    ("Écran 27 pouces", "Sud", 400), ("Bureau assis-debout", "Nord", 900),
    ("Ramette de papier", "Sud", 270), ("Écran 27 pouces", "Ouest", 250),
]
df = pd.DataFrame(lignes, columns=["Produit", "Région", "Ventes"])

# Sans contexte : Top 3 sur toutes les régions, puis filtre Région = Est
top3 = df.groupby("Produit")["Ventes"].sum().nlargest(3).index
est = df[df["Région"] == "Est"]
print(est[est["Produit"].isin(top3)].groupby("Produit")["Ventes"].sum())

# Avec contexte : filtre Région = Est d'abord, puis Top 3
print(est.groupby("Produit")["Ventes"].sum().nlargest(3))
```

```text
Produit
Écran 27 pouces    900
Name: Ventes, dtype: int64
Produit
Écran 27 pouces      900
Ramette de papier    300
Classeurs            200
Name: Ventes, dtype: int64
```

> Les filtres de contexte servaient aussi, autrefois, à accélérer les classeurs volumineux. Ce n'est plus systématique : ajoutez au contexte d'abord pour obtenir le **bon résultat**, et mesurez l'effet sur les performances (module 5) plutôt que de le supposer.

**Si vous connaissez Power BI** : il n'y a pas d'équivalent direct de ce réglage ; dans Power BI, un filtre « N premiers » de visuel tient en général compte des autres filtres (segments, filtres de page) : vérifiez toujours le résultat.

## À retenir

- Ordre simplifié : extraction → source de données → **contexte** → FIXED, ensembles, **Premiers**, conditions → **dimension** → INCLUDE/EXCLUDE → **mesure** → calculs de table.
- Un filtre **Premiers** et un filtre de dimension s'appliquent indépendamment : le Top N ignore le filtre de dimension.
- **Ajouter au contexte** (pilule grise) fait passer un filtre avant le Top N, les ensembles et les FIXED.
- Un filtre de mesure agit sur la valeur **agrégée** de la vue, sauf si l'on choisit « Toutes les valeurs ».
- Une carte de filtre peut s'appliquer à plusieurs feuilles ; « Seules les valeurs pertinentes » a un coût.

## Exercices

### Exercice 1 — Les meilleurs clients du Sud

Vue Client / `SOMME(Ventes)`, filtre **Premiers** « 2 premiers clients par Somme de Ventes », et filtre Région = Sud. Qu'affiche la vue sans contexte, puis avec le filtre Région ajouté au contexte ?

```solution-text
Top 2 sur toutes les régions : Agence Horizon (2 710) et Mairie de Valbreuil (2 344).
Sans contexte, le filtre Sud ne garde que Mairie de Valbreuil (2 344) : une seule barre.
Avec Région = Sud dans le contexte, le Top 2 est calculé parmi les clients du Sud :
Mairie de Valbreuil (2 344) et Studio Pixel (1 575).
```

### Exercice 2 — Ordonner les filtres

Classez dans l'ordre où Tableau les applique : un filtre de mesure `SOMME(Profit)` > 0, un filtre d'extraction sur l'année 2026, un filtre Catégorie = Mobilier, un filtre de contexte Segment = Entreprise.

```solution-text
1. Filtre d'extraction (année 2026) ;
2. Filtre de contexte (Segment = Entreprise) ;
3. Filtre de dimension (Catégorie = Mobilier) ;
4. Filtre de mesure (SOMME(Profit) > 0).
```

### Exercice 3 — Agrégé ou ligne à ligne

Dans une vue par client, un filtre « Ventes au moins 1 000 » est créé en choisissant **Somme**, puis un autre en choisissant **Toutes les valeurs**. Quels clients restent dans chaque cas ?

```solution-text
Somme (valeur agrégée par client) : tous les clients dont le total atteint 1 000 €, soit Agence Horizon (2 710),
Mairie de Valbreuil (2 344), Cabinet Arpège (1 980), Studio Pixel (1 575) et Collège des Tilleuls (1 400).
Claire Martin (510) disparaît.
Toutes les valeurs (lignes de 1 000 € ou plus) : une seule ligne y parvient, C11 (1 080 €) ;
il ne reste que Mairie de Valbreuil, avec 1 080 €.
```
"""

M3_L2 = r"""
## Créer un champ calculé

Un **champ calculé** ajoute à la source un champ défini par une formule. Pour en créer un :

1. menu **Analyse > Créer un champ calculé** (ou clic droit sur un champ du volet Données > **Créer > Champ calculé**) ;
2. donnez-lui un **nom** explicite, par exemple « Ratio de profit » ;
3. écrivez la formule. Les champs s'écrivent entre **crochets** (`[Ventes]`), les textes entre guillemets, les commentaires après `//` ;
4. un message en bas de l'éditeur indique si le calcul est valide ; à droite, un panneau liste les fonctions avec leur description.

Le nouveau champ apparaît dans le volet Données avec un signe `=` devant son icône. Il se manipule comme les autres.

> Dans toutes les langues de l'interface, les **noms de fonctions** restent en anglais (`SUM`, `IF`, `DATEPART`…), et les formules utilisent le point décimal. Seules les pilules affichent les agrégations traduites (`SOMME`).

## Calcul par ligne ou calcul agrégé

C'est la notion clé des champs calculés.

- Un calcul **par ligne** (*row-level*) s'évalue pour chaque ligne de la source, puis Tableau l'agrège comme une mesure ordinaire : `[Ventes] - [Profit]` donne le coût de chaque ligne.
- Un calcul **agrégé** contient des fonctions d'agrégation et s'évalue **au niveau de la vue** : `SUM([Profit]) / SUM([Ventes])`.

Pour un **ratio**, la différence est cruciale :

```text
// Ratio de profit : à écrire ainsi (calcul agrégé)
SUM([Profit]) / SUM([Ventes])

// Erreur fréquente : ratio par ligne, que Tableau agrège ensuite
[Profit] / [Ventes]
```

Avec la seconde formule, Tableau calcule 22 ratios puis les **additionne** (ou en fait la moyenne si vous changez l'agrégation). Or la moyenne des ratios donne le même poids à une ligne de 80 € qu'à une ligne de 1 080 € :

```python
ventes = [720, 500, 300, 900, 360, 864, 80, 100, 405, 900, 180,
          1080, 750, 240, 180, 400, 540, 200, 400, 900, 270, 250]
profit = [144, 100, 90, 135, 72, -54, 20, 35, 18, 90, 54,
          -81, 150, 60, 36, 100, 108, 70, -30, 135, 81, 50]

ratio_agrege = sum(profit) / sum(ventes)
moyenne_des_ratios = sum(p / v for p, v in zip(profit, ventes)) / len(ventes)
print(f"SUM([Profit]) / SUM([Ventes]) : {ratio_agrege:.1%}")
print(f"AVG([Profit] / [Ventes])      : {moyenne_des_ratios:.1%}")
```

```text
SUM([Profit]) / SUM([Ventes]) : 13.1%
AVG([Profit] / [Ventes])      : 18.1%
```

Le vrai taux de marge de Nova Bureau est **13,1 %** (1 383 / 10 519). Mettez le champ au format pourcentage : clic droit sur le champ > **Propriétés par défaut > Format numérique > Pourcentage**.

Tableau refuse de **mélanger** les deux niveaux dans une même expression : `[Profit] / SUM([Ventes])` produit une erreur du type « impossible de mélanger des arguments agrégés et non agrégés ». Agrégez les deux termes, ou aucun.

**Si vous connaissez Power BI** : le calcul par ligne ressemble à une colonne calculée DAX, le calcul agrégé à une mesure.

## Les fonctions de chaîne

| Fonction | Exemple | Résultat |
|---|---|---|
| `LEFT(t, n)` / `RIGHT(t, n)` | `LEFT("Cabinet Arpège", 7)` | `Cabinet` |
| `MID(t, début, n)` | `MID("C04", 2)` | `04` |
| `LEN(t)` | `LEN("Lille")` | `5` |
| `UPPER(t)` / `LOWER(t)` | `UPPER("Sud")` | `SUD` |
| `CONTAINS(t, s)` | `CONTAINS("Studio Pixel", "Pixel")` | `TRUE` |
| `SPLIT(t, séparateur, n)` | `SPLIT("Écran 27 pouces", " ", 1)` | `Écran` |
| `REPLACE(t, a, b)` | `REPLACE("C04", "C", "CMD-")` | `CMD-04` |
| `TRIM(t)` | `TRIM("  Nord ")` | `Nord` |

Le signe `+` concatène des textes ; `STR()` convertit un nombre en texte, `INT()` un texte en entier :

```text
// Libellé « Nord - Lille »
[Région] + " - " + [Ville]

// Numéro de commande en entier : "C04" devient 4
INT(MID([Commande], 2))
```

## Les fonctions de date

Les noms de parties de date s'écrivent en anglais entre apostrophes : `'year'`, `'quarter'`, `'month'`, `'day'`… Une date littérale s'écrit entre dièses : `#2026-01-01#`.

| Fonction | Exemple | Résultat |
|---|---|---|
| `DATEPART(partie, d)` | `DATEPART('quarter', #2025-05-19#)` | `2` |
| `DATETRUNC(partie, d)` | `DATETRUNC('month', #2025-05-19#)` | 1er mai 2025 |
| `DATEDIFF(partie, d1, d2)` | `DATEDIFF('day', #2025-01-14#, #2025-02-03#)` | `20` |
| `DATEADD(partie, n, d)` | `DATEADD('day', 30, #2026-10-14#)` | 13 novembre 2026 |
| `DATENAME(partie, d)` | `DATENAME('month', #2025-05-19#)` | nom du mois, dans la langue de l'interface |
| `TODAY()` | `TODAY()` | la date du jour |
| `MAKEDATE(a, m, j)` | `MAKEDATE(2026, 1, 1)` | 1er janvier 2026 |

`DATEDIFF` compte les **frontières franchies** : `DATEDIFF('month', #2025-01-14#, #2026-10-14#)` vaut 21, et `DATEDIFF('year', #2025-12-09#, #2026-01-12#)` vaut 1 alors que moins de deux mois séparent ces dates.

```text
// Date d'échéance de paiement à 30 jours
DATEADD('day', 30, [Date])

// Ancienneté de la commande en jours
DATEDIFF('day', [Date], TODAY())
```

> Le premier jour de la semaine et les noms de mois dépendent des paramètres régionaux de la source ou du classeur : vérifiez `DATEPART('weekday', …)` et `DATENAME` sur quelques dates connues avant de les utiliser.

## Les fonctions logiques

```text
// Qualité de la ligne de commande
IF [Profit] < 0 THEN "Perte"
ELSEIF [Profit] < 50 THEN "Faible"
ELSE "Bon"
END
```

Comme le `SI` d'Excel, les conditions sont testées **dans l'ordre** : la première vraie l'emporte. Sur les 22 lignes de Nova Bureau, on obtient 3 « Perte », 4 « Faible » (profits de 18, 20, 35 et 36) et 15 « Bon » (la ligne à 50 € exactement est « Bon », car 50 n'est pas inférieur à 50).

Autres outils utiles :

```text
// Version courte à deux branches
IIF([Remise] > 0, "Remisée", "Prix catalogue")

// Comparer un champ à une liste de valeurs
CASE [Segment]
  WHEN "Collectivité" THEN "Public"
  ELSE "Privé"
END

// Gérer les valeurs nulles (après la jointure gauche avec Retours)
IFNULL([Retournée], "Non")
ZN(SUM([Profit]))        // remplace un résultat nul par 0
ISNULL([Retournée])      // TRUE si la valeur est nulle
```

Une condition peut aussi porter sur un agrégat : `IF SUM([Profit]) < 0 THEN "Client déficitaire" ELSE "Client rentable" END`, placé dans une vue par client, ne marque qu'un client déficitaire : la Mairie de Valbreuil (-165 €).

> Préférez un champ **booléen** (`[Remise] > 0`, qui vaut vrai ou faux) à un texte « Oui »/« Non » quand vous n'avez pas besoin d'un libellé : les calculs sur des booléens et des nombres sont plus rapides que sur des chaînes.

## À retenir

- **Analyse > Créer un champ calculé** ; champs entre crochets, commentaires avec `//`, fonctions en anglais.
- Calcul **par ligne** puis agrégé, ou calcul **agrégé** au niveau de la vue : on ne mélange pas les deux.
- Un ratio s'écrit `SUM([Profit]) / SUM([Ventes])` (13,1 %), jamais la moyenne des ratios par ligne (18,1 %).
- Chaînes : `LEFT`, `MID`, `CONTAINS`, `SPLIT`, `REPLACE`, `+` ; dates : `DATEPART`, `DATETRUNC`, `DATEDIFF`, `DATEADD`.
- Logique : `IF … ELSEIF … ELSE … END`, `IIF`, `CASE`, `IFNULL`, `ZN`, `ISNULL`.

## Exercices

### Exercice 1 — Remisée ou non

Écrivez un champ « Type de prix » qui vaut « Remisée » si la remise est positive, « Prix catalogue » sinon. Combien de lignes sont remisées, et quel est leur profit total ?

```solution-text
IIF([Remise] > 0, "Remisée", "Prix catalogue")
(ou IF [Remise] > 0 THEN "Remisée" ELSE "Prix catalogue" END)

5 lignes remisées : C05, C08, C09, C11, C17.
Profit total : -54 + 18 + 90 - 81 - 30 = -57 €.
Les lignes au prix catalogue rapportent 1 440 € (1 383 + 57).
```

### Exercice 2 — Trimestre fiscal

Écrivez un calcul qui renvoie le libellé « T2-2025 » pour une commande du 19 mai 2025, en utilisant `DATEPART` et `STR`.

```solution-text
"T" + STR(DATEPART('quarter', [Date])) + "-" + STR(DATEPART('year', [Date]))
Pour le 19 mai 2025 : DATEPART('quarter') = 2 et DATEPART('year') = 2025, d'où « T2-2025 ».
```

### Exercice 3 — Trouver l'erreur

Ce calcul est refusé : `IF [Profit] < 0 THEN SUM([Ventes]) END`. Pourquoi ? Proposez deux corrections selon le but recherché.

```solution-text
Il mélange un test par ligne ([Profit]) et un agrégat (SUM([Ventes])) dans la même expression.
But 1 : ventes des lignes déficitaires → calcul par ligne, agrégé ensuite :
        IF [Profit] < 0 THEN [Ventes] END   (puis SOMME : 864 + 1 080 + 400 = 2 344 €)
But 2 : ventes des clients (ou régions) déficitaires dans la vue → tout agrégé :
        IF SUM([Profit]) < 0 THEN SUM([Ventes]) END
```
"""

M3_L3 = r"""
## Les agrégations

Une mesure placée dans la vue est agrégée pour chaque repère. Les principales agrégations, sur la colonne Ventes des 22 lignes :

| Agrégation (fonction) | Résultat sur Nova Bureau | Remarque |
|---|---|---|
| Somme (`SUM`) | 10 519 | par défaut |
| Moyenne (`AVG`) | 478,14 | moyenne **par ligne** de commande |
| Médiane (`MEDIAN`) | 400 | moins sensible aux valeurs extrêmes |
| Minimum / Maximum (`MIN` / `MAX`) | 80 / 1 080 | |
| Nombre (`COUNT`) | 22 | nombre de lignes non nulles |
| Nombre distinct (`COUNTD`) | 20 sur [Commande] | nombre de commandes différentes |
| Attribut (`ATTR`) | | renvoie la valeur si elle est unique dans le repère, sinon `*` |

Attention au sens de la moyenne : `AVG([Ventes])` est la moyenne par **ligne** (478,14 €), pas par **commande**. Le panier moyen par commande vaut `SUM([Ventes]) / COUNTD([Commande])` = 10 519 / 20 = 525,95 €.

## Qu'est-ce qu'un calcul de table ?

Un **calcul de table** s'applique **aux valeurs déjà agrégées affichées dans la vue**, comme si l'on travaillait sur le tableau de résultats : cumul, différence avec la colonne précédente, part du total, rang… Il intervient en fin de traitement (dernière étape de l'ordre des opérations) et dépend donc de **ce qui est dans la vue**.

Construisez la vue de référence : **ANNÉE(Date)** sur Lignes, **TRIMESTRE(Date)** (partie de date, discrète) sur Colonnes, **Ventes** sur Texte.

| Année | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| 2025 | 1 520 | 2 204 | 505 | 2 160 |
| 2026 | 1 570 | 1 140 | 1 170 | 250 |

Clic droit sur la pilule `SOMME(Ventes)` > **Calcul de table rapide** : **Total cumulé**, **Différence**, **Différence en pourcentage**, **Pourcentage du total**, **Rang**, **Moyenne mobile**, **Cumul annuel jusqu'à ce jour** (*YTD Total*)… La pilule affiche alors un petit triangle **Δ**.

## Adressage et partitionnement

Un calcul de table répond à deux questions :

- **dans quelle direction** calculer ? Ce sont les dimensions d'**adressage** (*addressing*) ;
- **quand recommencer** à zéro ? Ce sont les dimensions de **partitionnement** (*partitioning*) : toutes celles de la vue qui ne servent pas à l'adressage.

Vous les réglez par le menu de la pilule, dans le sous-menu de calcul (*Compute Using* en anglais), ou dans **Modifier le calcul de table**. Les options portent des noms comme **Table (horizontal)**, **Table (vers le bas)**, **Table (horizontal puis vers le bas)**, **Volet**, **Cellule**, ou **Dimensions spécifiques** (les libellés français exacts peuvent varier ; l'éditeur montre en surbrillance jaune la zone utilisée, ce qui lève tout doute).

Avec un **Total cumulé** sur notre vue :

- **Table (horizontal)** : adressage par Trimestre, partition par Année. Le cumul avance de T1 à T4 et **recommence** chaque année : 2025 → 1 520, 3 724, 4 229, 6 389 ; 2026 → 1 570, 2 710, 3 880, 4 130. C'est un cumul annuel.
- **Table (horizontal puis vers le bas)** : adressage par Trimestre **et** Année, sans partition. Le cumul continue d'une année à l'autre : la ligne 2026 affiche 7 959, 9 099, 10 269, 10 519.
- **Table (vers le bas)** : adressage par Année, partition par Trimestre. Chaque trimestre cumule ses deux années : 2026 → 3 090, 3 344, 1 675, 2 410.

La **même formule** donne trois résultats différents : vérifiez toujours l'adressage.

```python
import pandas as pd

ventes = pd.DataFrame(
    [[1520, 2204, 505, 2160], [1570, 1140, 1170, 250]],
    index=[2025, 2026], columns=["T1", "T2", "T3", "T4"])

print(ventes.cumsum(axis=1))                         # horizontal : cumul annuel
print(ventes.stack().cumsum().unstack())              # horizontal puis vers le bas
print((ventes / ventes.values.sum() * 100).round(1))  # % du total (table entière)
print((ventes.div(ventes.sum(axis=1), axis=0) * 100).round(1))  # % du total par année
print((ventes.pct_change(axis=0) * 100).round(1).loc[2026])     # 2026 vs 2025
```

```text
        T1    T2    T3    T4
2025  1520  3724  4229  6389
2026  1570  2710  3880  4130
        T1    T2     T3     T4
2025  1520  3724   4229   6389
2026  7959  9099  10269  10519
        T1    T2    T3    T4
2025  14.5  21.0   4.8  20.5
2026  14.9  10.8  11.1   2.4
        T1    T2    T3    T4
2025  23.8  34.5   7.9  33.8
2026  38.0  27.6  28.3   6.1
T1      3.3
T2    -48.3
T3    131.7
T4    -88.4
Name: 2026, dtype: float64
```

Lecture : en **Pourcentage du total** calculé sur la table entière, T2 2025 pèse 21,0 % de toutes les ventes ; calculé **par année** (adressage horizontal), il pèse 34,5 % des ventes de 2025. En **Différence en pourcentage** calculée vers le bas, T1 2026 progresse de 3,3 % par rapport à T1 2025 (1 570 contre 1 520) ; la cellule 2025 reste vide, faute d'année précédente.

## Écrire un calcul de table

Les calculs rapides créent en réalité des formules que vous pouvez écrire vous-même (et retrouver en faisant glisser la pilule Δ dans le volet Données) :

```text
// Total cumulé
RUNNING_SUM(SUM([Ventes]))

// Pourcentage du total
SUM([Ventes]) / TOTAL(SUM([Ventes]))

// Différence avec la valeur précédente (LOOKUP décale de -1 dans la direction d'adressage)
ZN(SUM([Ventes])) - LOOKUP(ZN(SUM([Ventes])), -1)

// Moyenne mobile sur 3 valeurs (la courante et les deux précédentes)
WINDOW_AVG(SUM([Ventes]), -2, 0)

// Rang, position dans la partition
RANK(SUM([Ventes]))
INDEX()
```

Toutes ces fonctions s'appliquent à des expressions **agrégées** et suivent l'adressage choisi pour le champ.

## Calculs de table et filtres

Un calcul de table ne voit que les repères **présents dans la vue**. Dans une vue Région / Pourcentage du total, le Sud pèse 37,3 % (3 919 / 10 519). Ajoutez un filtre Région = Sud : il ne reste qu'un repère, qui vaut… **100 %**, car le filtre de dimension a retiré les autres régions **avant** le calcul.

Pour masquer des régions **sans** changer le pourcentage, filtrez avec un calcul de table, appliqué en tout dernier :

```text
// Champ « Filtre région », à placer sur Filtres (cocher Sud)
LOOKUP(ATTR([Région]), 0)
```

Le Sud reste alors affiché avec ses 37,3 %.

**Si vous connaissez Power BI** : les calculs de table n'ont pas d'équivalent unique en DAX ; on les reproduit avec des mesures (fonctions de fenêtre, `CALCULATE` avec des filtres de date…), alors que Tableau les calcule sur la table de résultats du visuel.

## À retenir

- `AVG` est une moyenne par **ligne** ; le panier moyen par commande se calcule avec `SUM / COUNTD`.
- Un calcul de table agit sur les valeurs agrégées **de la vue**, en dernier.
- **Adressage** = direction du calcul ; **partitionnement** = dimensions où le calcul recommence.
- Total cumulé horizontal = 6 389 € fin 2025 ; horizontal puis vers le bas = 10 519 € fin 2026.
- Un filtre de dimension change le pourcentage du total ; un filtre de calcul de table (`LOOKUP(ATTR(...), 0)`) ne le change pas.

## Exercices

### Exercice 1 — Rang des régions

Dans une vue Région / `SOMME(Ventes)`, vous ajoutez le calcul rapide **Rang** (décroissant). Donnez le rang de chaque région. Que devient le rang du Nord si l'on filtre la vue sur Nord et Ouest avec un filtre de dimension ?

```solution-text
Sud 1 (3 919), Nord 2 (2 710), Ouest 3 (2 490), Est 4 (1 400).
Avec un filtre de dimension Nord + Ouest, le calcul ne voit plus que ces deux repères :
Nord devient 1 et Ouest 2. Un filtre de calcul de table conserverait les rangs 2 et 3.
```

### Exercice 2 — Différence d'un trimestre à l'autre

Sur la vue Année × Trimestre, appliquez **Différence** avec l'adressage **Table (horizontal)**. Donnez les valeurs de la ligne 2025. Quelle valeur prend T1 2026 avec **Table (horizontal puis vers le bas)** ?

```solution-text
Table (horizontal), 2025 : T1 vide (pas de trimestre précédent dans la partition), T2 +684, T3 -1 699, T4 +1 655.
Horizontal puis vers le bas : T1 2026 est comparé à T4 2025 : 1 570 - 2 160 = -590.
```

### Exercice 3 — Écrire la formule

Écrivez le calcul de la part de chaque catégorie dans les ventes de sa région, dans une vue Région (Lignes) × Catégorie (Colonnes). Quel adressage choisir ? Quelle part pour le Mobilier dans le Sud ?

```solution-text
SUM([Ventes]) / TOTAL(SUM([Ventes]))
Adressage : Catégorie (Table (horizontal)), partition par Région : le total est celui de chaque région.
Sud : 2 349 / 3 919 ≈ 59,9 %.
(Une expression LOD EXCLUDE donne le même résultat autrement : voir le module 4.)
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Approfondir l'analyse
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi des expressions LOD ?

Jusqu'ici, une mesure est toujours agrégée **au niveau de détail de la vue**. Mais certaines questions demandent un autre niveau :

- « Quel est le total de ventes de **chaque client**, affiché sur chacune de ses lignes de commande ? »
- « Quel est le montant moyen **par commande** dans chaque région, alors que la vue est par région ? »
- « Quelle part des ventes de **sa région** représente chaque catégorie ? »

Les **expressions de niveau de détail** (*Level of Detail*, LOD) répondent à ces questions en précisant, dans la formule, à quel niveau calculer. Leur syntaxe utilise des **accolades** :

```text
{ FIXED [Dimension1], [Dimension2] : AGRÉGAT([Mesure]) }
{ INCLUDE [Dimension] : AGRÉGAT([Mesure]) }
{ EXCLUDE [Dimension] : AGRÉGAT([Mesure]) }
```

| Mot-clé | Niveau de calcul |
|---|---|
| `FIXED` | **exactement** les dimensions citées, quelle que soit la vue |
| `INCLUDE` | les dimensions de la vue **plus** celles citées (plus fin) |
| `EXCLUDE` | les dimensions de la vue **moins** celles citées (plus grossier) |

## FIXED : un niveau fixe

```text
// Ventes client : total de ventes de chaque client, quelle que soit la vue
{ FIXED [Client] : SUM([Ventes]) }
```

Le résultat est calculé pour chaque client, puis **rattaché à chaque ligne** de ce client : les 5 lignes d'Agence Horizon portent la valeur 2 710. On peut donc l'utiliser comme une dimension :

```text
// Type de client
IF { FIXED [Client] : SUM([Ventes]) } >= 2000 THEN "Grand compte" ELSE "Compte standard" END
```

Agence Horizon (2 710) et Mairie de Valbreuil (2 344) sont des grands comptes ; Cabinet Arpège (1 980) de justesse non. Placez « Type de client » sur Couleur dans n'importe quelle vue : la classification reste la même, que la vue soit par produit, par mois ou par région.

Autres usages classiques de FIXED : la date de première commande de chaque client (`{ FIXED [Client] : MIN([Date]) }`, base des analyses de cohortes ; ici, les six clients ont tous commandé dès 2025), ou un total général (`{ FIXED : SUM([Ventes]) }`, sans dimension, vaut 10 519 sur toutes les lignes).

## INCLUDE : descendre plus fin que la vue

Dans une vue par Région, `AVG([Ventes])` donne la moyenne **par ligne**. Pour la moyenne **par commande** :

```text
// Panier moyen par commande
AVG({ INCLUDE [Commande] : SUM([Ventes]) })
```

Tableau calcule d'abord `SUM([Ventes])` au niveau Région + Commande, puis fait la moyenne de ces totaux de commande dans chaque région. Dans le Nord, la commande C12 compte deux lignes (750 + 240 = 990) : la moyenne par commande (677,50) dépasse la moyenne par ligne (542).

## EXCLUDE : remonter plus grossier que la vue

Dans une vue Région × Catégorie, chaque repère connaît les ventes de sa catégorie dans sa région. Pour obtenir le total de la région sur chaque repère :

```text
// Ventes de la région, sur chaque repère Région x Catégorie
{ EXCLUDE [Catégorie] : SUM([Ventes]) }

// Part de la catégorie dans sa région
SUM([Ventes]) / SUM({ EXCLUDE [Catégorie] : SUM([Ventes]) })
```

Le Mobilier représente 59,9 % des ventes du Sud (2 349 / 3 919). C'est le même résultat que le calcul de table de la leçon précédente, obtenu sans réglage d'adressage. Dans un calcul agrégé, l'expression LOD s'écrit entourée d'un agrégat (`SUM({ EXCLUDE … })`) ; beaucoup d'auteurs préfèrent `MIN` ou `MAX`, qui rendent explicite le fait que la valeur est la même pour tout le repère.

## LOD et filtres : l'ordre des opérations compte

Rappelez-vous l'ordre (leçon sur les filtres) : contexte → **FIXED** → filtres de dimension → **INCLUDE / EXCLUDE** → filtres de mesure.

- Une expression **FIXED** est calculée **avant** les filtres de dimension : elle les **ignore**, sauf s'ils sont **ajoutés au contexte**.
- Les expressions **INCLUDE** et **EXCLUDE** sont calculées **après** : elles respectent les filtres de dimension.

Deux démonstrations avec Nova Bureau :

1. Vue par client, filtre **ANNÉE(Date) = 2026** (filtre de dimension). `SOMME(Ventes)` montre les ventes 2026 (1 890 pour Agence Horizon), mais « Ventes client » (FIXED) affiche toujours 2 710, le total des deux années. Ajoutez le filtre Année au contexte : FIXED affiche 1 890.
2. Vue par Région, filtre Catégorie **excluant Fournitures**. `{ EXCLUDE [Catégorie] : SUM([Ventes]) }` donne 3 649 pour le Sud (sans les fournitures), alors que `{ FIXED [Région] : SUM([Ventes]) }` donne toujours 3 919.

Vérification de tous ces chiffres avec pandas :

```python
import pandas as pd

# (commande, année, client, région, catégorie, ventes)
lignes = [
    ("C01", 2025, "Agence Horizon", "Nord", "Mobilier", 720), ("C02", 2025, "Studio Pixel", "Sud", "Technologie", 500),
    ("C03", 2025, "Collège des Tilleuls", "Est", "Fournitures", 300), ("C04", 2025, "Cabinet Arpège", "Ouest", "Mobilier", 900),
    ("C04", 2025, "Cabinet Arpège", "Ouest", "Mobilier", 360), ("C05", 2025, "Mairie de Valbreuil", "Sud", "Mobilier", 864),
    ("C06", 2025, "Claire Martin", "Ouest", "Technologie", 80), ("C07", 2025, "Agence Horizon", "Nord", "Fournitures", 100),
    ("C08", 2025, "Studio Pixel", "Sud", "Mobilier", 405), ("C09", 2025, "Collège des Tilleuls", "Est", "Technologie", 900),
    ("C10", 2025, "Cabinet Arpège", "Ouest", "Fournitures", 180), ("C11", 2025, "Mairie de Valbreuil", "Sud", "Mobilier", 1080),
    ("C12", 2026, "Agence Horizon", "Nord", "Technologie", 750), ("C12", 2026, "Agence Horizon", "Nord", "Technologie", 240),
    ("C13", 2026, "Claire Martin", "Ouest", "Mobilier", 180), ("C14", 2026, "Studio Pixel", "Sud", "Technologie", 400),
    ("C15", 2026, "Cabinet Arpège", "Ouest", "Mobilier", 540), ("C16", 2026, "Collège des Tilleuls", "Est", "Fournitures", 200),
    ("C17", 2026, "Mairie de Valbreuil", "Sud", "Technologie", 400), ("C18", 2026, "Agence Horizon", "Nord", "Mobilier", 900),
    ("C19", 2026, "Studio Pixel", "Sud", "Fournitures", 270), ("C20", 2026, "Claire Martin", "Ouest", "Technologie", 250),
]
df = pd.DataFrame(lignes, columns=["Commande", "Année", "Client", "Région", "Catégorie", "Ventes"])

# FIXED [Client] : rattaché à chaque ligne
df["Ventes client"] = df.groupby("Client")["Ventes"].transform("sum")
print(df.drop_duplicates("Client").set_index("Client")["Ventes client"])

# INCLUDE [Commande] dans une vue par Région, comparé à AVG([Ventes])
par_commande = df.groupby(["Région", "Commande"])["Ventes"].sum()
print(pd.DataFrame({"par commande": par_commande.groupby("Région").mean(),
                    "par ligne": df.groupby("Région")["Ventes"].mean()}).round(2))

# EXCLUDE [Catégorie] dans une vue Région x Catégorie : part du Mobilier dans le Sud
sud = df[df["Région"] == "Sud"]
print(round(sud.loc[sud["Catégorie"] == "Mobilier", "Ventes"].sum() / sud["Ventes"].sum() * 100, 1))

# Filtre Année = 2026 : SUM suit le filtre, FIXED (hors contexte) ne le suit pas
f = df[df["Année"] == 2026]
print(f.groupby("Client")["Ventes"].sum()["Agence Horizon"],
      f.groupby("Client")["Ventes client"].max()["Agence Horizon"])

# Filtre Catégorie sans Fournitures : EXCLUDE le suit, FIXED [Région] non
g = df[df["Catégorie"] != "Fournitures"]
print(g[g["Région"] == "Sud"]["Ventes"].sum(), df[df["Région"] == "Sud"]["Ventes"].sum())
```

```text
Client
Agence Horizon          2710
Studio Pixel            1575
Collège des Tilleuls    1400
Cabinet Arpège          1980
Mairie de Valbreuil     2344
Claire Martin            510
Name: Ventes client, dtype: int64
        par commande  par ligne
Région                         
Est           466.67     466.67
Nord          677.50     542.00
Ouest         415.00     355.71
Sud           559.86     559.86
59.9
1890 2710
3649 3919
```

**Si vous connaissez Power BI** : une expression FIXED joue un rôle comparable à une mesure DAX utilisant `CALCULATE` avec `ALLEXCEPT` (on retire tous les filtres sauf certains), et EXCLUDE à un `CALCULATE` avec `REMOVEFILTERS` sur une colonne. Les règles d'interaction avec les filtres ne sont toutefois pas identiques : raisonnez avec l'ordre des opérations propre à Tableau.

## LOD ou calcul de table ?

| Critère | Expression LOD | Calcul de table |
|---|---|---|
| Calculée | par la source de données (requête) | par Tableau, sur les résultats de la vue |
| Dépend de la disposition de la vue | non pour FIXED ; peu pour INCLUDE/EXCLUDE | oui (adressage) |
| Utilisable comme dimension, dans un filtre de source | oui (FIXED) | non |
| Cas typiques | cohortes, total par client, part dans un groupe | cumul, rang, différence, moyenne mobile |

## À retenir

- `{ FIXED [dims] : agrégat }` calcule à un niveau fixe ; `INCLUDE` ajoute des dimensions à la vue ; `EXCLUDE` en retire.
- Le résultat d'un FIXED est rattaché à chaque ligne : il sert de dimension (« Type de client ») ou de mesure.
- FIXED ignore les filtres de dimension sauf **contexte** ; INCLUDE et EXCLUDE les respectent.
- Panier moyen par commande : `AVG({ INCLUDE [Commande] : SUM([Ventes]) })`.
- Part dans un groupe : `SUM([Ventes]) / SUM({ EXCLUDE [Catégorie] : SUM([Ventes]) })`.

## Exercices

### Exercice 1 — Clients déficitaires

Écrivez une expression qui marque « Client déficitaire » sur toutes les lignes des clients dont le profit total est négatif. Quelles lignes sont concernées ?

```solution-text
IF { FIXED [Client] : SUM([Profit]) } < 0 THEN "Client déficitaire" ELSE "Client rentable" END
Seule la Mairie de Valbreuil a un profit total négatif (-54 - 81 - 30 = -165 €) :
ses 3 lignes (C05, C11, C17) sont marquées « Client déficitaire ».
```

### Exercice 2 — Choisir le mot-clé

Pour chaque besoin, FIXED, INCLUDE ou EXCLUDE ? (a) Dans une vue par Segment, la moyenne des ventes totales par client. (b) Dans une vue Mois × Produit, le total du mois sur chaque repère. (c) Un filtre qui ne garde que les clients ayant dépensé plus de 1 500 € au total, quelle que soit la vue.

```solution-text
(a) INCLUDE : AVG({ INCLUDE [Client] : SUM([Ventes]) }) — on descend au niveau client sous le segment.
(b) EXCLUDE : { EXCLUDE [Produit] : SUM([Ventes]) } — on retire Produit du niveau de la vue.
(c) FIXED : { FIXED [Client] : SUM([Ventes]) } > 1500 placé sur Filtres. Clients retenus :
    Agence Horizon, Mairie de Valbreuil, Cabinet Arpège, Studio Pixel (1 575). Pas le Collège (1 400).
```

### Exercice 3 — Le filtre qui ne filtre pas

Un collègue s'étonne : avec un filtre Région = Ouest, son champ `{ FIXED [Segment] : SUM([Ventes]) }` affiche 6 265 € pour Entreprise, alors que les entreprises de l'Ouest n'ont acheté que pour 1 980 €. Expliquez et corrigez.

```solution-text
FIXED est calculé avant les filtres de dimension : il ignore le filtre Région = Ouest et renvoie le total
de toutes les entreprises (6 265 €). Correction : clic droit sur le filtre Région > Ajouter au contexte.
FIXED est alors calculé sur l'Ouest seulement : 1 980 € (Cabinet Arpège, seule entreprise de l'Ouest).
Autre option : utiliser une expression EXCLUDE ou un simple SUM si la vue le permet.
```
"""

M4_L2 = r"""
## Les paramètres : une valeur choisie par l'utilisateur

Un **paramètre** est une valeur unique (nombre, date, texte…) que l'utilisateur modifie à l'aide d'un contrôle. Seul, il ne fait rien : il faut l'**utiliser** dans un filtre, un calcul ou une ligne de référence.

**Créer un paramètre « Top N »** :

1. Dans le volet Données, cliquez sur la petite flèche en haut (ou clic droit dans une zone vide) > **Créer un paramètre**.
2. Nom : `Top N` ; type de données : **Nombre entier** ; valeur actuelle : `3`.
3. Valeurs autorisées : **Plage**, minimum 1, maximum 6, pas 1. Validez.
4. Clic droit sur le paramètre (en bas du volet Données) > **Afficher le paramètre** : un curseur apparaît.

**L'utiliser dans un filtre** : dans une vue Client / `SOMME(Ventes)`, faites glisser Client sur Filtres > onglet **Premiers** > **Par champ** : **Haut**, choisissez `Top N` dans la liste à la place du nombre, par **Somme de Ventes**. Le curseur pilote désormais le classement. Avec N = 3 : Agence Horizon (2 710), Mairie de Valbreuil (2 344), Cabinet Arpège (1 980).

**Changer de mesure** avec un paramètre texte « Mesure choisie » (liste : Ventes, Profit, Quantité) :

```text
// Mesure affichée : à placer sur Colonnes à la place de SOMME(Ventes)
CASE [Mesure choisie]
  WHEN "Ventes" THEN SUM([Ventes])
  WHEN "Profit" THEN SUM([Profit])
  WHEN "Quantité" THEN SUM([Quantité])
END
```

Insérez aussi le paramètre dans le titre de la feuille (bouton **Insérer** de l'éditeur de titre) pour que le titre suive le choix.

**Un seuil** : paramètre « Seuil de remise » (nombre décimal, 0,15), puis le calcul `[Remise] >= [Seuil de remise]`. Avec 0,15, trois lignes dépassent le seuil (les remises de 20 % : C05, C11, C17).

> Les **actions de paramètre** (module 5) permettent de modifier un paramètre en cliquant dans une vue, sans contrôle visible.

**Si vous connaissez Power BI** : les paramètres de Tableau rappellent les paramètres de champ ou de « what-if » de Power BI.

## Les groupes : regrouper des valeurs d'une dimension

Un **groupe** combine plusieurs valeurs d'une dimension en une seule.

1. Dans une vue par Segment, sélectionnez les en-têtes **Entreprise** et **Particulier** (Ctrl + clic).
2. Cliquez sur l'icône de **trombone** dans l'infobulle (ou clic droit > **Grouper**).
3. Renommez le groupe « Privé ». Créez de même « Public » avec Collectivité.

Tableau crée un champ **Segment (groupe)** : Privé = 6 775 € (6 265 + 510), Public = 3 744 €. Dans la boîte de dialogue du groupe (clic droit > **Modifier le groupe**), l'option **Inclure Autre** rassemble toutes les valeurs non groupées sous « Autre ».

## Les ensembles : dedans ou dehors

Un **ensemble** (*set*) partage les valeurs d'une dimension en deux : **DANS** (*IN*) et **HORS** (*OUT*).

Clic droit sur Client > **Créer > Ensemble**, nommez-le « Meilleurs clients ». Trois onglets :

- **Général** : cocher les membres à la main (ensemble **fixe**) ;
- **Condition** : par exemple `SUM([Profit]) < 0`, qui ne retient que la Mairie de Valbreuil ;
- **Premiers** : les 3 premiers par `SUM([Ventes])` (ou `Top N` : l'ensemble suit le paramètre).

Avec les 3 premiers, l'ensemble contient Agence Horizon, Mairie de Valbreuil et Cabinet Arpège. Faites glisser l'ensemble sur **Couleur** dans une vue des ventes totales : la part **DANS** vaut 7 034 € sur 10 519 €, soit 66,9 %. Les trois meilleurs clients font les deux tiers des ventes.

Les ensembles se **combinent** (clic droit sur deux ensembles > **Créer un ensemble combiné** : union, intersection, différence) et s'utilisent dans les calculs : `IF [Meilleurs clients] THEN …`. Les **actions d'ensemble** (module 5) en modifient les membres par un clic.

| | Groupe | Ensemble |
|---|---|---|
| Résultat | une dimension aux valeurs regroupées | un champ DANS / HORS |
| Dynamique | non, défini à la main | oui (condition, premiers, actions) |
| Usage typique | fusionner des libellés, créer des catégories | comparer un sous-ensemble au reste |

## Les classes : découper une mesure en tranches

Pour une distribution, clic droit sur **Ventes** > **Créer > Classes** (*Bins*). Choisissez une **taille des classes** de 500. Tableau crée la dimension **Ventes (classes)** : chaque ligne est rangée dans une tranche nommée par sa borne inférieure (0, 500, 1 000).

Placez **Ventes (classes)** sur Colonnes et `CNT(Ventes)` (le nombre de lignes) sur Lignes : c'est un **histogramme**. Sur Nova Bureau : 13 lignes entre 0 et 500 € (exclu), 8 entre 500 et 1 000 € (exclu), 1 au-delà (C11, 1 080 €).

## Vérification avec pandas

```python
import pandas as pd

clients = pd.Series({"Agence Horizon": 2710, "Mairie de Valbreuil": 2344, "Cabinet Arpège": 1980,
                     "Studio Pixel": 1575, "Collège des Tilleuls": 1400, "Claire Martin": 510})
top_n = 3
dans = clients.nlargest(top_n)
print(list(dans.index))
print(dans.sum(), f"{dans.sum() / clients.sum():.1%}")

segments = pd.Series({"Entreprise": 6265, "Particulier": 510, "Collectivité": 3744})
groupe = {"Entreprise": "Privé", "Particulier": "Privé", "Collectivité": "Public"}
print(segments.groupby(groupe).sum().to_dict())

ventes = [720, 500, 300, 900, 360, 864, 80, 100, 405, 900, 180,
          1080, 750, 240, 180, 400, 540, 200, 400, 900, 270, 250]
classes = pd.Series([v // 500 * 500 for v in ventes]).value_counts().sort_index()
print(classes.to_dict())
```

```text
['Agence Horizon', 'Mairie de Valbreuil', 'Cabinet Arpège']
7034 66.9%
{'Privé': 6775, 'Public': 3744}
{0: 13, 500: 8, 1000: 1}
```

## À retenir

- Un **paramètre** est une valeur choisie par l'utilisateur ; il agit via un filtre Premiers, un calcul (`CASE`), un seuil ou une ligne de référence.
- **Afficher le paramètre** crée le contrôle ; insérez-le dans le titre pour que celui-ci reste juste.
- Un **groupe** fusionne des valeurs d'une dimension (Privé / Public) ; un **ensemble** sépare DANS / HORS, de façon fixe ou dynamique.
- Les 3 meilleurs clients pèsent 66,9 % des ventes.
- Les **classes** découpent une mesure en tranches de taille fixe, base de l'histogramme.

## Exercices

### Exercice 1 — Top N à 2

L'utilisateur règle le paramètre `Top N` sur 2. Quels clients affiche la vue, et quelle part des ventes l'ensemble « Meilleurs clients » (défini avec `Top N`) représente-t-il ?

```solution-text
Agence Horizon (2 710) et Mairie de Valbreuil (2 344).
DANS = 5 054 € sur 10 519 €, soit environ 48,0 %.
```

### Exercice 2 — Mesure au choix

Le paramètre « Mesure choisie » vaut « Profit ». Dans la vue par Région triée par ordre décroissant de la mesure affichée, quel est l'ordre des régions ? Comparez avec « Ventes ».

```solution-text
Profit : Nord 524, Ouest 475, Est 250, Sud 134.
Ventes : Sud 3 919, Nord 2 710, Ouest 2 490, Est 1 400.
Le Sud passe de la première à la dernière place : c'est tout l'intérêt de pouvoir basculer de mesure.
```

### Exercice 3 — Groupe ou ensemble ?

Pour chaque besoin, groupe ou ensemble ? (a) Fusionner « Écran 27 pouces » et « Casque audio » sous le libellé « Audio-vidéo ». (b) Comparer les clients ayant un profit négatif à tous les autres, en restant juste si de nouvelles données arrivent. (c) Laisser l'utilisateur sélectionner des clients sur un graphique pour les comparer au reste.

```solution-text
(a) Groupe : on fusionne des valeurs d'une dimension sous un nouveau libellé.
(b) Ensemble par condition (SUM([Profit]) < 0) : il se met à jour avec les données.
(c) Ensemble modifié par une action d'ensemble (module 5) : le clic change les membres DANS.
```
"""

M4_L3 = r"""
## Les hiérarchies : explorer par niveaux

Une **hiérarchie** organise des dimensions du plus général au plus détaillé, pour descendre (*drill down*) et remonter dans une vue.

**Créer la hiérarchie « Produits »** : dans le volet Données, faites glisser **Produit** sur **Catégorie**. Tableau propose de créer une hiérarchie : nommez-la « Produits ». Les deux champs apparaissent en retrait sous elle, dans l'ordre Catégorie > Produit.

Placez **Catégorie** sur Lignes : la pilule porte un petit **+**. Cliquez dessus : Produit s'ajoute et la vue détaille chaque catégorie. Le **−** remonte au niveau supérieur.

Créez de même une hiérarchie « Géographie » : Région > Ville > Client. Faites glisser les champs **dans l'ordre** voulu à l'intérieur de la hiérarchie pour le modifier.

Les **dates** ont une hiérarchie intégrée : Année > Trimestre > Mois > Jour, accessible par le **+** de `ANNÉE(Date)`.

> Une hiérarchie n'agrège rien d'elle-même : elle facilite seulement la navigation. Elle est aussi utile dans un tableau de bord, où le lecteur peut descendre d'un niveau sans que vous multipliiez les feuilles.

## Les rôles géographiques

Pour dessiner une carte, Tableau doit savoir qu'un champ désigne un lieu. Un champ reconnu porte une icône de **globe**.

1. Clic droit sur **Ville** > **Rôle géographique** > **Ville**.
2. Tableau génère deux champs, **Latitude (générée)** et **Longitude (générée)**, à partir de sa base géographique intégrée.
3. Double-cliquez sur **Ville** : une carte apparaît avec un point par ville.

Si des lieux ne sont pas reconnus (homonymes, orthographe), un indicateur en bas à droite de la carte signale « X inconnus ». Cliquez dessus, ou utilisez **Carte > Modifier les emplacements** : vous pouvez préciser le **pays** à utiliser (ici, la France, puisque le fichier n'a pas de colonne Pays) et associer à la main les valeurs non reconnues.

Les rôles disponibles couvrent les pays, régions administratives, départements ou comtés selon les pays, villes, codes postaux, aéroports… Vous pouvez aussi fournir vos propres **latitudes et longitudes** (deux colonnes numériques) : placez Longitude sur Colonnes et Latitude sur Lignes.

**Et nos régions commerciales ?** Nord, Sud, Est et Ouest ne sont pas des régions administratives : Tableau ne peut pas les reconnaître. Clic droit sur **Région** > **Rôle géographique** > **Créer à partir de** > **Ville** : Tableau construit des territoires personnalisés à partir des villes de chaque région.

## Carte de symboles ou carte remplie

**Carte de symboles** (*symbol map*) : un repère (cercle) par lieu, dont la **taille** code une mesure.

1. Double-cliquez sur Ville, faites glisser **Ventes** sur **Taille** et le **Ratio de profit** (leçon des champs calculés) sur **Couleur**.
2. Ajoutez **Ville** et **Ventes** sur **Étiquette**.

| Ville | Ventes | Ratio de profit |
|---|---|---|
| Lille | 2 710 | 19,3 % |
| Toulouse | 2 344 | -7,0 % |
| Nantes | 1 980 | 18,6 % |
| Marseille | 1 575 | 19,0 % |
| Strasbourg | 1 400 | 17,9 % |
| Rennes | 510 | 20,8 % |

Un seul cercle change de teinte : Toulouse, où se trouve la Mairie de Valbreuil. Avec une palette divergente centrée sur 0, l'anomalie saute aux yeux.

**Carte remplie** (*filled map*) : chaque zone (pays, région, département…) est coloriée selon une mesure. Choisissez le type de repère **Carte** dans la fiche Repères. Elle convient aux **taux** (ratio de profit, part de marché), pas aux **volumes** : une grande zone peu peuplée attire l'œil plus qu'une petite zone dense, ce qui fausse la lecture des totaux.

| | Carte de symboles | Carte remplie |
|---|---|---|
| Encode | un volume par la taille (et un taux par la couleur) | un taux par la couleur |
| Lieux | points (villes, magasins, coordonnées) | zones (pays, régions, départements) |
| Piège | cercles superposés si les lieux sont proches | les grandes zones dominent visuellement |

## Personnaliser la carte

- **Carte > Couches de carte** : style du fond (clair, sombre, rues…), couches à afficher (frontières, noms de lieux, routes), lavage pour atténuer le fond.
- **Carte > Options de carte** : autoriser ou non le zoom, le panoramique, la recherche sur la carte.
- **Axe double** sur une carte : faites glisser une seconde fois Latitude (générée) sur Lignes, puis clic droit > **Axe double** : vous superposez, par exemple, une carte remplie des régions et des cercles de villes.
- Type de repère **Densité** : une carte de chaleur, utile avec des milliers de points.

Tableau sait aussi lire des **fichiers spatiaux** (formats géographiques de contours) et propose des fonctions spatiales comme `MAKEPOINT` (créer un point à partir d'une latitude et d'une longitude) ou `DISTANCE` (distance entre deux points). Elles dépassent le cadre de cette formation.

> Accessibilité : une carte n'est pas toujours la meilleure réponse. Si la question est « quelle ville vend le plus ? », un **diagramme à barres trié** est plus précis. Réservez la carte aux questions où la **position** compte (proximité, couverture d'un territoire), et accompagnez-la des valeurs.

## À retenir

- Une **hiérarchie** (faire glisser un champ sur un autre) permet de descendre et remonter avec + et − ; les dates en ont une par défaut.
- **Rôle géographique** : Tableau génère Latitude et Longitude ; **Modifier les emplacements** corrige les lieux inconnus et fixe le pays.
- Des zones personnalisées se créent avec **Créer à partir de** (par exemple Région à partir de Ville).
- **Carte de symboles** pour des volumes (taille), **carte remplie** pour des taux (couleur).
- **Couches de carte** et **axe double** pour personnaliser ; un graphique à barres reste souvent plus précis.

## Exercices

### Exercice 1 — Descendre dans la hiérarchie

Avec la hiérarchie Région > Ville > Client sur Lignes et `SOMME(Ventes)` sur Colonnes, que voyez-vous en dépliant le Sud jusqu'au niveau Client ?

```solution-text
Région Sud (3 919) → villes Marseille (1 575) et Toulouse (2 344) → un client par ville :
Studio Pixel (1 575) à Marseille, Mairie de Valbreuil (2 344) à Toulouse.
```

### Exercice 2 — Choisir la carte

Pour chaque besoin, carte de symboles, carte remplie ou autre graphique ? (a) Le ratio de profit par département français ; (b) les ventes des 6 villes, en montrant les volumes ; (c) le classement exact des villes par ventes.

```solution-text
(a) Carte remplie : un taux par zone administrative.
(b) Carte de symboles : Ventes sur Taille, avec étiquettes.
(c) Diagramme à barres trié : la comparaison de longueurs est plus précise que celle de cercles.
```

### Exercice 3 — Lieux inconnus

Votre carte indique « 1 inconnu » : la ville « St-Malo » n'est pas reconnue. Que faites-vous ?

```solution-text
Cliquer sur l'indicateur « 1 inconnu » (ou Carte > Modifier les emplacements), vérifier que le pays
est bien la France, puis associer « St-Malo » à « Saint-Malo » dans la liste proposée.
Mieux encore, corriger l'orthographe à la source pour les prochaines actualisations.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Tableaux de bord, récits et partage
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Un tableau de bord, c'est quoi ?

Un **tableau de bord** (*dashboard*) réunit plusieurs feuilles sur une page, avec des filtres et des **interactions** entre elles. Il répond à un besoin précis d'un public précis : « Le directeur commercial veut voir chaque lundi où l'on vend, où l'on gagne de l'argent, et quels clients surveiller. »

Avant d'ouvrir Tableau, notez sur papier : le **public**, les **3 à 5 questions** auxquelles répondre, les **indicateurs** et l'**écran** de consultation (grand écran, ordinateur portable, téléphone).

## Créer et dimensionner

Cliquez sur l'icône **Nouveau tableau de bord** en bas de l'écran. À gauche, l'onglet **Tableau de bord** affiche :

- **Appareil** : un bouton d'**aperçu** des appareils (bureau, tablette, téléphone) ;
- **Taille** : **Fixe** (par exemple 1 200 × 800 pixels, ou un format prédéfini), **Automatique** (s'adapte à la fenêtre) ou **Plage** (entre une taille minimale et maximale) ;
- **Feuilles** : la liste des feuilles du classeur, à faire glisser sur la page ;
- **Objets** : les éléments de mise en page.

> Une taille **fixe** donne un rendu prévisible et favorise la mise en cache sur le serveur ; la taille **Automatique** peut déformer la mise en page sur un écran inattendu. Beaucoup de concepteurs choisissent une taille fixe ou une plage raisonnable.

## Mise en page : mosaïque, flottant et conteneurs

Chaque élément déposé est **en mosaïque** (*tiled*, il occupe une case de la grille et pousse les autres) ou **flottant** (*floating*, positionné librement par-dessus). Le choix se fait en bas de la liste des objets, ou en maintenant Maj pendant le glisser. Préférez la mosaïque : la page reste ordonnée quand la taille change.

Les **objets** disponibles :

| Objet | Usage |
|---|---|
| **Horizontal** / **Vertical** | **conteneurs** qui alignent leurs éléments en ligne ou en colonne |
| **Texte** | titre, consignes de lecture, source des données |
| **Image** | logo |
| **Page Web** | intégrer une page (selon les règles de sécurité de l'organisation) |
| **Vide** | espacement |
| **Navigation** | bouton vers une autre feuille ou un autre tableau de bord |
| **Télécharger** | bouton d'export (image, PDF, PowerPoint…) |
| **Extension** | composant supplémentaire, à n'utiliser qu'après validation par l'organisation |

Les **conteneurs** sont la clé d'une mise en page propre. Une structure classique : un conteneur **vertical** pour toute la page ; dedans, un conteneur **horizontal** de titre, un conteneur **horizontal** de 4 indicateurs, puis un conteneur **horizontal** pour deux graphiques côte à côte. Dans le menu d'un conteneur, **Répartir le contenu uniformément** égalise les largeurs. L'onglet **Disposition** (*Layout*) montre la **hiérarchie des éléments** (l'arbre des conteneurs) et règle les marges intérieures, bordures et arrière-plans.

**Ordre de lecture** : le regard balaie la page de haut en bas et de gauche à droite. Placez les **indicateurs clés** en haut, la **vue principale** à gauche, les **détails** en bas ou à droite. Limitez-vous à 3 ou 4 vues et alignez les filtres au même endroit.

## Les filtres sur un tableau de bord

Sélectionnez une feuille sur le tableau de bord, ouvrez son menu (petite flèche en haut à droite) > **Filtres** > choisissez le champ : la carte de filtre apparaît. Dans le menu de la carte, **Appliquer aux feuilles de calcul > Feuilles de calcul sélectionnées** permet de choisir les feuilles concernées. Sans ce réglage, un filtre peut ne s'appliquer qu'à une seule vue, et les chiffres du tableau de bord deviennent incohérents.

## Les actions : faire dialoguer les vues

Menu **Tableau de bord > Actions > Ajouter une action**. Six types :

| Action | Effet |
|---|---|
| **Filtre** | un clic sur un repère filtre les autres vues |
| **Mettre en surbrillance** | un clic ou un survol fait ressortir les repères liés et estompe les autres |
| **Atteindre l'URL** | ouvre une page web (par exemple la fiche du client dans un autre outil) |
| **Aller à la feuille** | navigue vers une autre feuille ou un autre tableau de bord |
| **Modifier le paramètre** | un clic change la valeur d'un paramètre |
| **Modifier les valeurs de l'ensemble** | un clic change les membres d'un ensemble |

Pour chaque action, vous réglez : les **feuilles sources**, le **déclencheur** (**Survol**, **Sélectionner**, **Menu**), les **feuilles cibles**, les **champs** utilisés et le comportement à la **désélection** : conserver les valeurs filtrées, **afficher toutes les valeurs** ou exclure toutes les valeurs.

**Raccourci** : dans le menu d'une feuille du tableau de bord, l'icône d'entonnoir **Utiliser comme filtre** crée en un clic une action de filtre de cette feuille vers toutes les autres.

**Exemple Nova Bureau.** Le tableau de bord contient une carte des villes, des barres par catégorie et une liste des clients. Une action de **filtre** sur la carte (déclencheur : Sélectionner ; désélection : afficher toutes les valeurs), puis un clic sur Marseille et Toulouse (Ctrl + clic), c'est-à-dire le Sud. Les autres vues n'affichent plus que le Sud :

| Vue cible | Avant le clic | Après le clic sur le Sud |
|---|---|---|
| Ventes | 10 519 | 3 919 |
| Profit | 1 383 | 134 |
| Mobilier / Technologie / Fournitures | 5 949 / 3 520 / 1 050 | 2 349 / 1 300 / 270 |
| Clients | 6 clients | Mairie de Valbreuil 2 344, Studio Pixel 1 575 |

Une action de **mise en surbrillance** sur Catégorie, elle, ne retire rien : un survol de « Mobilier » estompe les autres catégories dans toutes les vues qui contiennent ce champ, pour comparer sans perdre le contexte.

> Indiquez au lecteur que les vues sont interactives, par une phrase sous le titre (« Cliquez sur une ville pour filtrer le tableau de bord »). Sans consigne, beaucoup d'utilisateurs ne cliquent jamais.

## La version mobile

Cliquez sur **Aperçu de l'appareil** : choisissez **Téléphone** et un modèle d'écran. Tableau propose d'**ajouter une disposition** spécifique au téléphone. Dans cette disposition :

- les éléments sont empilés **verticalement** ; l'utilisateur fait défiler la page ;
- vous pouvez **retirer** des vues ou des filtres trop détaillés pour un petit écran (ils restent dans la disposition par défaut) ;
- privilégiez les indicateurs, une vue principale, des filtres en liste déroulante ;
- vérifiez la hauteur de chaque élément pour que les barres restent lisibles.

Les dispositions d'appareils sont utilisées quand le tableau de bord est consulté dans un navigateur ou dans l'application mobile sur l'appareil correspondant.

## À retenir

- Définissez **public, questions et écran** avant de construire ; 3 ou 4 vues, les indicateurs en haut.
- Taille **Fixe**, **Automatique** ou **Plage** ; préférez la mosaïque et structurez avec des **conteneurs**.
- Les cartes de filtre doivent s'appliquer aux bonnes feuilles (**Feuilles de calcul sélectionnées**).
- Actions : **filtre**, **surbrillance**, URL, feuille, paramètre, ensemble ; **Utiliser comme filtre** en un clic.
- **Aperçu de l'appareil** permet de créer une disposition téléphone épurée.

## Exercices

### Exercice 1 — Plan de conteneurs

Décrivez une structure de conteneurs pour un tableau de bord avec un titre, 3 indicateurs, une carte à gauche et des barres à droite, puis un tableau de clients en bas.

```solution-text
Conteneur vertical (page entière) contenant, de haut en bas :
1. un objet Texte (titre et consigne d'interaction) ;
2. un conteneur horizontal avec les 3 feuilles d'indicateurs (Répartir le contenu uniformément) ;
3. un conteneur horizontal avec la carte (à gauche) et les barres (à droite) ;
4. la feuille des clients.
Tous les éléments en mosaïque ; les cartes de filtre dans une colonne étroite à droite ou sous le titre.
```

### Exercice 2 — Filtre ou surbrillance ?

Pour chaque besoin, quelle action ? (a) Cliquer sur un client et ne voir que ses commandes dans les autres vues ; (b) survoler une catégorie et voir où elle se situe dans chaque vue sans perdre les autres ; (c) cliquer sur un client et ouvrir sa fiche dans l'outil de gestion des clients.

```solution-text
(a) Action de filtre, déclencheur Sélectionner.
(b) Action de mise en surbrillance, déclencheur Survol.
(c) Action Atteindre l'URL, avec le nom ou l'identifiant du client inséré dans l'adresse.
```

### Exercice 3 — Vérifier une action

Sur le tableau de bord de l'exemple, l'utilisateur clique sur Lille. Que doivent afficher les vues des catégories et des clients ?

```solution-text
Lille correspond au Nord et à un seul client, Agence Horizon.
Catégories : Mobilier 1 620, Technologie 990, Fournitures 100 (total 2 710).
Clients : Agence Horizon, 2 710 € de ventes et 524 € de profit.
```
"""

M5_L2 = r"""
## Raconter avec une histoire

Une **histoire** (*story*) est une suite de **points d'histoire**, chacun affichant une feuille ou un tableau de bord avec une **légende** : c'est un diaporama dont chaque diapositive reste interactive.

1. Cliquez sur l'icône **Nouvelle histoire** en bas de l'écran.
2. Faites glisser une feuille ou un tableau de bord depuis la liste de gauche sur la zone centrale.
3. Rédigez la **légende** du point (la zone de texte au-dessus de la vue) : une phrase qui dit le message.
4. Ajoutez un point : **Nouveau point vide**, ou **Dupliquer** pour repartir de la même vue avec un autre filtre ou une autre sélection.
5. Si vous modifiez la vue d'un point existant (filtre, sélection), validez avec **Mettre à jour**, sinon le changement n'est pas conservé.

Dans l'onglet **Disposition** de l'histoire, choisissez l'aspect du navigateur : des légendes, des numéros, des points ou de simples flèches.

**Une structure qui fonctionne** : contexte → constat → explication → recommandation. Pour Nova Bureau :

1. « 10 519 € de ventes en 2025-2026, 13,1 % de marge. » (indicateurs)
2. « Le Sud vend le plus (37,3 % des ventes) mais ne dégage que 134 € de profit. » (barres par région, profit en couleur)
3. « La perte vient du Mobilier vendu à la Mairie de Valbreuil avec 20 % de remise. » (vue Région × Catégorie, filtrée sur le Sud)
4. « Les 5 lignes remisées perdent 57 € au total ; sans remise, la marge atteint 21,0 %. Recommandation : plafonner les remises sur le mobilier. »

## Performances : rendre un classeur rapide

Un tableau de bord lent est un tableau de bord abandonné. Commencez par **mesurer** : **Aide > Paramètres et performances > Démarrer l'enregistrement des performances**, utilisez le classeur, puis **Arrêter l'enregistrement**. Tableau ouvre un classeur d'analyse qui montre les étapes les plus longues (requêtes, calcul de la mise en page, rendu…).

Les leviers les plus efficaces :

| Levier | Pourquoi |
|---|---|
| **Extrait** plutôt que connexion en direct à une source lente | moteur optimisé pour l'analyse |
| **Masquer les champs inutilisés** avant de créer l'extrait | extrait plus petit |
| **Filtrer tôt** : filtres d'extraction, de source de données | moins de lignes à traiter ensuite |
| **Moins de repères** : agréger, éviter les tableaux de texte de milliers de lignes | le rendu coûte cher |
| **Moins de cartes de filtre**, avec parcimonie pour « Seules les valeurs pertinentes » | chaque filtre peut lancer une requête |
| **Calculs simples** : nombres et booléens plutôt que chaînes | traitement plus rapide |
| **Moins de vues** par tableau de bord, taille fixe | moins de requêtes, meilleure mise en cache |
| **Relations et jointures maîtrisées** | pas de duplication ni de tables inutiles |

> Les conseils de performance dépendent de la source et de la version. Mesurez avant et après chaque changement plutôt que de les appliquer à l'aveugle.

## Publier sur Tableau Cloud ou Tableau Server

1. **Serveur > Se connecter** : saisissez l'adresse de votre site Tableau Cloud ou de votre serveur, puis vos identifiants.
2. **Serveur > Publier le classeur**. La boîte de dialogue demande :
   - le **projet** (dossier) de destination et le **nom** ;
   - les **feuilles** à publier, et l'option d'afficher les feuilles sous forme d'**onglets** ;
   - les **autorisations** (qui peut voir, interagir, modifier) ;
   - les **sources de données** : **incorporées** dans le classeur ou **publiées séparément** ;
   - l'**authentification** : incorporer le mot de passe de la base ou le redemander aux utilisateurs.
3. Une fois publié, le classeur s'ouvre dans le navigateur.

**Publier la source de données séparément** (**Serveur > Publier la source de données**) est une bonne pratique : plusieurs classeurs réutilisent la même source, les calculs communs sont définis une fois, et l'actualisation est centralisée. Un administrateur peut la **certifier** pour signaler qu'elle fait référence.

**Actualiser les extraits** : sur le site, planifiez l'actualisation (chaque nuit, chaque heure…). Pour des données situées sur le réseau de l'entreprise et un site Tableau Cloud, un composant appelé **Tableau Bridge** fait le lien entre les deux.

**Gérer l'accès** : les droits s'attribuent de préférence à des **groupes** plutôt qu'à des personnes, au niveau des projets. Pour qu'un même tableau de bord n'affiche à chacun que ses propres lignes (par exemple sa région), on met en place une **sécurité au niveau des lignes**, avec des filtres utilisateur ou des calculs basés sur `USERNAME()` : c'est un sujet à traiter avec l'administrateur.

## Partager et diffuser

Une fois le contenu publié, les utilisateurs peuvent selon leurs droits :

- **s'abonner** pour recevoir régulièrement une image ou un PDF du tableau de bord par courriel ;
- créer des **alertes** basées sur les données (« prévenez-moi si le profit passe sous 0 ») ;
- enregistrer des **vues personnalisées** (leurs filtres préférés) ;
- **commenter** ;
- **partager** un lien, ou récupérer un **code d'intégration** pour afficher la vue dans un intranet (les utilisateurs doivent alors avoir accès au site).

Hors ligne, depuis Tableau Desktop :

- **Fichier > Exporter le classeur empaqueté** (`.twbx`) ;
- **Tableau de bord > Exporter l'image**, **Fichier > Imprimer au format PDF**, **Fichier > Exporter au format PowerPoint** (selon la version).

**Tableau Public** : dans Tableau Desktop, **Serveur > Tableau Public > Enregistrer sur Tableau Public** ; dans l'application Tableau Public, l'enregistrement se fait directement sur votre profil. Rappel : tout ce qui est publié sur Tableau Public est **visible par tous**.

**Si vous connaissez Power BI** : Tableau Cloud joue le rôle du service Power BI (espaces de travail ≈ projets, actualisation planifiée, abonnements), Tableau Bridge celui de la passerelle de données locale.

> La publication fait sortir les données de votre poste : vérifiez avant chaque publication **qui** y aura accès, **quelles** données sont incluses (un extrait contient toutes les lignes, même filtrées dans les vues si le filtre n'est pas un filtre d'extraction) et si des données personnelles sont concernées.

## À retenir

- Une **histoire** enchaîne des points avec des légendes ; **Mettre à jour** conserve une modification ; structure contexte → constat → explication → recommandation.
- **Mesurez** les performances (enregistrement des performances) ; extraits, champs masqués, filtres tôt, moins de repères et de filtres.
- **Serveur > Publier le classeur** : projet, autorisations, sources incorporées ou publiées, authentification.
- Sources publiées et certifiées, actualisations planifiées, droits par groupes, sécurité au niveau des lignes.
- Abonnements, alertes, vues personnalisées, intégration ; Tableau Public = public.

## Exercices

### Exercice 1 — Une légende par point

Rédigez la légende d'un point d'histoire montrant la vue des 3 meilleurs clients (ensemble DANS / HORS de la leçon sur les ensembles).

```solution-text
« Trois clients — Agence Horizon, Mairie de Valbreuil et Cabinet Arpège — réalisent 66,9 % des ventes
(7 034 € sur 10 519 €). » Une phrase, un chiffre, un message : la vue sert de preuve.
```

### Exercice 2 — Diagnostiquer la lenteur

Un tableau de bord connecté en direct à une base distante contient 6 vues, 9 cartes de filtre en « Seules les valeurs pertinentes » et un tableau de texte de 50 000 lignes. Proposez une démarche.

```solution-text
1. Mesurer : Aide > Paramètres et performances > Démarrer l'enregistrement des performances.
2. Selon le résultat : passer en extrait (avec champs inutilisés masqués et filtres d'extraction),
   réduire le nombre de cartes de filtre et l'option « valeurs pertinentes »,
   remplacer le tableau de 50 000 lignes par une vue agrégée (avec action vers un détail filtré),
   ramener le tableau de bord à 3 ou 4 vues.
3. Mesurer à nouveau pour confirmer le gain.
```

### Exercice 3 — Préparer la publication

Vous publiez sur Tableau Cloud un tableau de bord connecté à une base PostgreSQL de l'entreprise, actualisé chaque nuit. Listez les décisions à prendre dans la boîte de publication et après.

```solution-text
- Projet de destination et nom explicite ; feuilles à publier.
- Autorisations : groupes autorisés à voir et à interagir, pas d'accès individuel au cas par cas.
- Source : publiée séparément (réutilisable, actualisation centralisée), en extrait.
- Authentification : identifiants d'un compte en lecture seule, incorporés si l'actualisation planifiée l'exige.
- Après publication : planifier l'actualisation nocturne (avec Tableau Bridge si la base est sur le réseau
  interne), vérifier l'affichage dans le navigateur et sur téléphone, proposer l'abonnement aux destinataires.
```
"""

M5_L3 = r"""
## Le projet

La direction de Nova Bureau vous demande un tableau de bord **« Ventes et rentabilité 2025-2026 »** destiné au directeur commercial. Il doit répondre à quatre questions :

1. Combien vendons-nous, et avec quelle marge ?
2. Où vendons-nous, et où gagnons-nous de l'argent ?
3. Comment les ventes évoluent-elles au fil des trimestres ?
4. Quels clients pèsent le plus, et lesquels sont déficitaires ?

Contraintes : au moins une **expression LOD**, un **calcul de table**, un **paramètre** et deux **actions** (filtre et surbrillance). Vous utilisez les données de la formation : Commandes, Objectifs et Retours.

## Étape 1 — La source de données

1. Connectez-vous à `NovaBureau.xlsx`.
2. Sur le canevas, placez **Commandes**, puis reliez **Objectifs** par une **relation** sur Région (pas de jointure : les objectifs seraient dupliqués).
3. Double-cliquez sur Commandes et ajoutez **Retours** en **jointure gauche** sur Commande.
4. Contrôlez l'aperçu : 22 lignes. Choisissez **Extrait**.

## Étape 2 — Les calculs

```text
// Ratio de profit (format pourcentage, 1 décimale)
SUM([Profit]) / SUM([Ventes])

// Nombre de commandes
COUNTD([Commande])

// Ventes client (LOD FIXED)
{ FIXED [Client] : SUM([Ventes]) }

// Statut client (LOD FIXED sur le profit)
IF { FIXED [Client] : SUM([Profit]) } < 0 THEN "Déficitaire" ELSE "Rentable" END

// Taux d'atteinte de l'objectif, dans une vue par Région
SUM([Ventes]) / SUM([Objectif])

// Commande retournée
IFNULL([Retournée], "Non")

// Cumul annuel des ventes (calcul de table, adressage : Trimestre ; partition : Année)
RUNNING_SUM(SUM([Ventes]))
```

Créez aussi le paramètre **Top N** (entier, 1 à 6, valeur 3), et affichez-le.

## Étape 3 — Les feuilles

| Feuille | Construction |
|---|---|
| **Indicateurs** | 4 feuilles « grand nombre » : `SOMME(Ventes)`, `SOMME(Profit)`, Ratio de profit, Nombre de commandes, chacune sur Texte, police large |
| **Carte** | Ville (rôle géographique Ville, pays France) ; Ventes sur Taille, Ratio de profit sur Couleur (palette divergente centrée sur 0), Ville et Ventes sur Étiquette |
| **Régions et objectifs** | Région sur Lignes, Ventes sur Colonnes, Taux d'atteinte sur Étiquette, ligne de référence ou barre d'objectif depuis l'onglet Analyse |
| **Catégories** | Catégorie sur Lignes, Ventes sur Colonnes, Profit sur Couleur |
| **Évolution** | ANNÉE(Date) sur Couleur, TRIMESTRE(Date) discret sur Colonnes, Cumul annuel des ventes sur Lignes, repère Ligne : deux courbes de cumul, une par année |
| **Clients** | Client sur Lignes, Ventes sur Colonnes triées, filtre Premiers avec Top N, Statut client sur Couleur, Ventes client dans l'infobulle |

Donnez à chaque feuille un **titre-message** et formatez les montants en euros sans décimale.

## Étape 4 — Le tableau de bord

1. Nouveau tableau de bord, taille **Fixe** (par exemple 1 200 × 800).
2. Conteneur vertical : titre et consigne (« Cliquez sur une ville pour filtrer ; survolez une catégorie pour la mettre en évidence ») ; conteneur horizontal des 4 indicateurs ; conteneur horizontal **Carte** + **Régions et objectifs** ; conteneur horizontal **Évolution** + **Catégories** + **Clients**.
3. Affichez le contrôle du paramètre **Top N** au-dessus de la vue Clients.
4. **Action de filtre** : source **Carte**, déclencheur **Sélectionner**, cibles : toutes les autres feuilles, désélection : **Afficher toutes les valeurs**.
5. **Action de mise en surbrillance** : source **Catégories**, déclencheur **Survol**, champ Catégorie.
6. **Aperçu de l'appareil** > Téléphone : disposition empilée avec les indicateurs, la vue Régions et la vue Clients.

## Étape 5 — Vérifier les chiffres

Un tableau de bord faux est pire qu'aucun tableau de bord. Comparez vos vues aux valeurs attendues ci-dessous, recalculées avec pandas.

```python
import pandas as pd

# (commande, date, client, ville, région, catégorie, ventes, profit)
lignes = [
    ("C01", "2025-01-14", "Agence Horizon", "Lille", "Nord", "Mobilier", 720, 144),
    ("C02", "2025-02-03", "Studio Pixel", "Marseille", "Sud", "Technologie", 500, 100),
    ("C03", "2025-03-21", "Collège des Tilleuls", "Strasbourg", "Est", "Fournitures", 300, 90),
    ("C04", "2025-04-08", "Cabinet Arpège", "Nantes", "Ouest", "Mobilier", 900, 135),
    ("C04", "2025-04-08", "Cabinet Arpège", "Nantes", "Ouest", "Mobilier", 360, 72),
    ("C05", "2025-05-19", "Mairie de Valbreuil", "Toulouse", "Sud", "Mobilier", 864, -54),
    ("C06", "2025-06-11", "Claire Martin", "Rennes", "Ouest", "Technologie", 80, 20),
    ("C07", "2025-07-02", "Agence Horizon", "Lille", "Nord", "Fournitures", 100, 35),
    ("C08", "2025-09-15", "Studio Pixel", "Marseille", "Sud", "Mobilier", 405, 18),
    ("C09", "2025-10-06", "Collège des Tilleuls", "Strasbourg", "Est", "Technologie", 900, 90),
    ("C10", "2025-11-24", "Cabinet Arpège", "Nantes", "Ouest", "Fournitures", 180, 54),
    ("C11", "2025-12-09", "Mairie de Valbreuil", "Toulouse", "Sud", "Mobilier", 1080, -81),
    ("C12", "2026-01-12", "Agence Horizon", "Lille", "Nord", "Technologie", 750, 150),
    ("C12", "2026-01-12", "Agence Horizon", "Lille", "Nord", "Technologie", 240, 60),
    ("C13", "2026-02-17", "Claire Martin", "Rennes", "Ouest", "Mobilier", 180, 36),
    ("C14", "2026-03-04", "Studio Pixel", "Marseille", "Sud", "Technologie", 400, 100),
    ("C15", "2026-04-22", "Cabinet Arpège", "Nantes", "Ouest", "Mobilier", 540, 108),
    ("C16", "2026-05-13", "Collège des Tilleuls", "Strasbourg", "Est", "Fournitures", 200, 70),
    ("C17", "2026-06-30", "Mairie de Valbreuil", "Toulouse", "Sud", "Technologie", 400, -30),
    ("C18", "2026-07-08", "Agence Horizon", "Lille", "Nord", "Mobilier", 900, 135),
    ("C19", "2026-09-21", "Studio Pixel", "Marseille", "Sud", "Fournitures", 270, 81),
    ("C20", "2026-10-14", "Claire Martin", "Rennes", "Ouest", "Technologie", 250, 50),
]
df = pd.DataFrame(lignes, columns=["Commande", "Date", "Client", "Ville", "Région",
                                   "Catégorie", "Ventes", "Profit"])
df["Date"] = pd.to_datetime(df["Date"])
objectifs = pd.Series({"Est": 1600, "Nord": 2500, "Ouest": 2400, "Sud": 4000})


def indicateurs(d):
    return (int(d["Ventes"].sum()), int(d["Profit"].sum()),
            f"{d['Profit'].sum() / d['Ventes'].sum():.1%}", d["Commande"].nunique())


print("Tout :", indicateurs(df))
print("Sud  :", indicateurs(df[df["Région"] == "Sud"]))

regions = df.groupby("Région")["Ventes"].sum()
print((regions / objectifs * 100).round(1).to_dict())

trim = df.groupby([df["Date"].dt.year.rename("Année"), df["Date"].dt.quarter.rename("T")])["Ventes"].sum()
print(trim.groupby(level=0).cumsum().unstack().to_string())

clients = df.groupby("Client")[["Ventes", "Profit"]].sum().nlargest(3, "Ventes")
clients["Statut"] = clients["Profit"].map(lambda p: "Déficitaire" if p < 0 else "Rentable")
print(clients)
```

```text
Tout : (10519, 1383, '13.1%', 20)
Sud  : (3919, 134, '3.4%', 7)
{'Est': 87.5, 'Nord': 108.4, 'Ouest': 103.8, 'Sud': 98.0}
T         1     2     3     4
Année                        
2025   1520  3724  4229  6389
2026   1570  2710  3880  4130
                     Ventes  Profit       Statut
Client                                          
Agence Horizon         2710     524     Rentable
Mairie de Valbreuil    2344    -165  Déficitaire
Cabinet Arpège         1980     369     Rentable
```

Lecture des résultats :

- **Indicateurs** : 10 519 € de ventes, 1 383 € de profit, 13,1 % de marge, 20 commandes. Après un clic sur les villes du Sud : 3 919 €, 134 €, 3,4 %, 7 commandes.
- **Objectifs** : le Nord (108,4 %) et l'Ouest (103,75 %, affiché 103,8 %) dépassent leur objectif ; le Sud est à 98,0 % et l'Est à 87,5 %. Les ventes totales (10 519 €) dépassent de peu la somme des objectifs (10 500 €).
- **Évolution** : le cumul 2026 (4 130 € fin T4) est en retard sur 2025 (6 389 €), mais 2026 n'est couvert que jusqu'à mi-octobre : signalez-le dans le titre.
- **Clients** (Top N = 3) : Agence Horizon et Cabinet Arpège sont rentables, la Mairie de Valbreuil est déficitaire (-165 €).
- **Retours** : 2 commandes retournées (C08 et C17), pour 805 € de ventes (405 + 400).

## Étape 6 — Raconter et publier

1. Créez une **histoire** de 4 points (contexte, constat, explication, recommandation), comme dans la leçon précédente.
2. Vérifiez l'**accessibilité** : palette lisible par les personnes daltoniennes, valeurs affichées et pas seulement colorées, contraste, titres explicites.
3. Lancez un **enregistrement des performances** et vérifiez qu'aucune vue n'est anormalement lente.
4. Publiez sur Tableau Cloud ou Tableau Server (source publiée séparément, autorisations par groupe), ou, pour un portfolio, sur Tableau Public **après** avoir vérifié que les données sont fictives, ce qui est le cas ici.

## Grille d'autoévaluation

| Critère | Vérifié |
|---|---|
| Relation Commandes–Objectifs, jointure gauche Retours, 22 lignes | ☐ |
| Indicateurs égaux aux valeurs attendues (10 519 / 1 383 / 13,1 % / 20) | ☐ |
| Expression LOD FIXED utilisée (Ventes client, Statut client) | ☐ |
| Calcul de table avec adressage Trimestre et partition Année | ☐ |
| Paramètre Top N affiché et effectif | ☐ |
| Action de filtre depuis la carte, action de surbrillance sur la catégorie | ☐ |
| Titres-messages, montants formatés, consigne d'interaction | ☐ |
| Disposition téléphone | ☐ |
| Accessibilité : pas d'information par la seule couleur | ☐ |

## À retenir

- Un tableau de bord se conçoit à partir des **questions** de son public, puis se construit source → calculs → feuilles → mise en page → actions.
- **Vérifiez** chaque chiffre par un calcul indépendant avant de diffuser.
- LOD pour les niveaux fixes (client), calcul de table pour les cumuls, paramètre pour la souplesse, actions pour l'exploration.
- Une histoire transforme les constats en recommandation ; la publication engage la responsabilité de l'auteur sur l'accès aux données.

## Pour aller plus loin

### Défi 1 — Remises et rentabilité

Ajoutez une vue qui compare la marge des lignes remisées et non remisées. Quels chiffres devez-vous obtenir ?

```solution-text
Champ : IIF([Remise] > 0, "Remisée", "Prix catalogue") sur Lignes, Ratio de profit sur Colonnes.
Remisées : 5 lignes, 3 649 € de ventes, -57 € de profit, soit environ -1,6 %.
Prix catalogue : 17 lignes, 6 870 € de ventes, 1 440 € de profit, soit environ 21,0 %.
```

### Défi 2 — Action de paramètre

Remplacez le curseur Top N par une action de paramètre : un clic sur une barre d'un petit graphique « 1 à 6 » règle le nombre de clients affichés. Décrivez la configuration.

```solution-text
1. Créer une petite feuille avec un champ calculé de valeurs 1 à 6 (par exemple à partir de INDEX()
   ou d'une petite table de nombres) et une barre par valeur.
2. Tableau de bord > Actions > Ajouter une action > Modifier le paramètre :
   source = cette feuille, déclencheur = Sélectionner, paramètre cible = Top N,
   champ source = la valeur 1 à 6.
3. Masquer le contrôle du paramètre : le clic suffit à piloter la vue Clients.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Lequel de ces filtres est appliqué en premier par Tableau ?", None,
     ["Un filtre de mesure", "Un filtre de contexte", "Un filtre de dimension", "Un filtre de calcul de table"], [1],
     "Dans l'ordre des opérations, le filtre de contexte (étape 3) passe avant les filtres de dimension, de mesure et de calcul de table. Seuls les filtres d'extraction et de source de données le précèdent."),
    ("single", "Une vue montre le Top 3 des produits (filtre Premiers) et un filtre Région = Est. Elle n'affiche qu'un produit. Que faire pour obtenir le Top 3 de l'Est ?", None,
     ["Ajouter le filtre Région au contexte", "Transformer le Top 3 en filtre de mesure",
      "Supprimer le filtre Région", "Passer la connexion en direct"], [0],
     "Sans contexte, le Top 3 est calculé sur toutes les régions avant le filtre Est. Ajouté au contexte, le filtre Région s'applique d'abord et le Top 3 est calculé parmi les produits de l'Est."),
    ("multiple", "Quelles affirmations sur les filtres de mesure sont exactes ?", None,
     ["Par défaut, ils portent sur la valeur agrégée au niveau de la vue",
      "Ils sont appliqués avant les filtres de dimension",
      "L'option « Toutes les valeurs » filtre les lignes de la source avant l'agrégation",
      "Ils s'appliquent après les filtres de dimension"], [0, 2, 3],
     "Un filtre de mesure agit sur SUM(Ventes) par repère, sauf si l'on choisit « Toutes les valeurs », qui filtre ligne à ligne. Il intervient après les filtres de dimension (étape 7)."),
    ("single", "Que renvoie SUM([Profit]) / SUM([Ventes]) sur toutes les données de Nova Bureau ?", None,
     ["18,1 %", "1 383", "Une erreur", "13,1 %"], [3],
     "C'est le ratio agrégé : 1 383 / 10 519 ≈ 13,1 %. La moyenne des ratios ligne par ligne donnerait 18,1 %, car elle donne le même poids aux petites et aux grosses lignes."),
    ("single", "Pourquoi ce calcul est-il refusé ?", "[Profit] / SUM([Ventes])",
     ["Il mélange un argument non agrégé et un argument agrégé", "La division est interdite dans un champ calculé", "Les noms de champs doivent être entre guillemets", "SUM ne s'applique pas aux ventes"], [0],
     "Tableau ne peut pas combiner un calcul par ligne ([Profit]) et un agrégat (SUM([Ventes])) dans la même expression. Il faut agréger les deux termes, ou aucun."),
    ("single", "Que vaut DATEDIFF('year', #2025-12-09#, #2026-01-12#) ?", None,
     ["0", "0,09", "1", "Une erreur"], [2],
     "DATEDIFF compte les frontières de la partie de date franchies entre les deux dates : on passe de 2025 à 2026, soit une frontière d'année, même si moins de deux mois séparent les dates."),
    ("true_false", "Dans les formules de Tableau en français, on écrit les fonctions en français, par exemple SOMME([Ventes]).", None,
     ["Vrai", "Faux"], [1],
     "Les fonctions des champs calculés gardent leur nom anglais (SUM, IF, DATEPART…) quelle que soit la langue de l'interface. Seules les pilules affichent l'agrégation traduite (SOMME)."),
    ("single", "Sur la vue Année (lignes) × Trimestre (colonnes), un Total cumulé calculé « Table (horizontal) » donne pour T4 2026 :", None,
     ["10 519", "4 130", "2 410", "250"], [1],
     "Adressé horizontalement, le cumul avance le long des trimestres et recommence chaque année (partition par Année) : 1 570, 2 710, 3 880, 4 130 pour 2026. 10 519 correspondrait à « horizontal puis vers le bas »."),
    ("single", "Dans un calcul de table, que désignent les dimensions de partitionnement ?", None,
     ["Les dimensions qui découpent la vue en groupes où le calcul recommence", "Les dimensions le long desquelles le calcul avance", "Les dimensions filtrées", "Les dimensions placées sur la fiche Pages"], [0],
     "Les dimensions d'adressage donnent la direction du calcul ; toutes les autres dimensions de la vue partitionnent : le calcul repart à zéro dans chaque partition."),
    ("multiple", "Dans une vue Région / Pourcentage du total, le Sud pèse 37,3 %. Quels filtres conservent cette valeur tout en n'affichant que le Sud ?", None,
     ["Un filtre de dimension Région = Sud", "Un filtre sur le calcul LOOKUP(ATTR([Région]), 0) gardant Sud",
      "Un filtre de contexte Région = Sud", "Masquer les autres régions (clic droit > Masquer)"], [1, 3],
     "Un filtre de calcul de table s'applique après le calcul, et masquer des repères ne retire pas les données : le Sud garde 37,3 %. Un filtre de dimension ou de contexte retire les autres régions avant le calcul, qui donne alors 100 %."),
]

QUIZ_M4 = [
    ("single", "Que calcule { FIXED [Client] : SUM([Ventes]) } ?", None,
     ["Le total des ventes de chaque client, quelle que soit la vue", "Les ventes au niveau de détail de la vue", "La moyenne des ventes par client", "Les ventes du premier client seulement"], [0],
     "FIXED calcule exactement au niveau des dimensions citées. Le total de chaque client est rattaché à toutes ses lignes, quelle que soit la disposition de la vue."),
    ("single", "Dans une vue par Région, quelle expression donne le montant moyen par commande ?", None,
     ["AVG([Ventes])", "{ EXCLUDE [Commande] : SUM([Ventes]) }", "SUM([Ventes]) / COUNT([Ventes])", "AVG({ INCLUDE [Commande] : SUM([Ventes]) })"], [3],
     "INCLUDE ajoute Commande au niveau de la vue : on calcule le total de chaque commande dans chaque région, puis on en fait la moyenne. AVG([Ventes]) et SUM/COUNT donnent une moyenne par ligne."),
    ("single", "Une vue par client porte un filtre de dimension Année = 2026 (hors contexte). Que montre { FIXED [Client] : SUM([Ventes]) } pour Agence Horizon ?", None,
     ["1 890, les ventes 2026", "2 710, le total des deux années", "0", "Une erreur"], [1],
     "FIXED est calculé avant les filtres de dimension : il les ignore. Il faut ajouter le filtre Année au contexte pour obtenir 1 890."),
    ("multiple", "Quels éléments sont calculés après les filtres de dimension ?", None,
     ["Les expressions INCLUDE", "Les expressions EXCLUDE", "Les expressions FIXED", "Les filtres de mesure"], [0, 1, 3],
     "L'ordre est : contexte, FIXED (et Top N), filtres de dimension, puis INCLUDE/EXCLUDE, puis filtres de mesure. FIXED est donc le seul des quatre calculé avant."),
    ("single", "Que vaut la part du Mobilier dans les ventes du Sud, SUM([Ventes]) / SUM({ EXCLUDE [Catégorie] : SUM([Ventes]) }), dans une vue Région × Catégorie ?", None,
     ["37,3 %", "56,6 %", "59,9 %", "100 %"], [2],
     "EXCLUDE retire Catégorie : le dénominateur est le total du Sud (3 919). 2 349 / 3 919 ≈ 59,9 %. 37,3 % est la part du Sud dans le total, 56,6 % la part du Mobilier dans le total."),
    ("single", "Un paramètre seul, créé mais utilisé nulle part, a quel effet sur la vue ?", None,
     ["Il filtre automatiquement la vue", "Il crée un ensemble", "Aucun : il faut l'utiliser dans un filtre, un calcul ou une ligne de référence", "Il trie les données"], [2],
     "Un paramètre n'est qu'une valeur choisie par l'utilisateur. Il agit seulement à travers un élément qui l'utilise : filtre Premiers, champ calculé, ligne de référence, titre…"),
    ("single", "Avec un ensemble « 3 premiers clients par SUM([Ventes]) », quelle part des ventes est DANS l'ensemble ?", None,
     ["66,9 %", "48,0 %", "25,8 %", "100 %"], [0],
     "Les 3 premiers sont Agence Horizon (2 710), Mairie de Valbreuil (2 344) et Cabinet Arpège (1 980) : 7 034 € sur 10 519 €, soit 66,9 %."),
    ("true_false", "Un groupe est dynamique : ses membres changent automatiquement selon une condition sur une mesure.", None,
     ["Vrai", "Faux"], [1],
     "Un groupe est défini à la main en fusionnant des valeurs. C'est l'ensemble qui peut être dynamique (par condition, par premiers, ou modifié par une action)."),
    ("single", "Nord, Sud, Est et Ouest sont des régions commerciales internes. Comment les afficher sur une carte ?", None,
     ["Leur attribuer le rôle géographique « Région » directement", "C'est impossible dans Tableau", "Les convertir en mesures", "Rôle géographique > Créer à partir de > Ville"], [3],
     "Ces noms ne correspondent à aucune région administrative connue. « Créer à partir de » construit des territoires personnalisés à partir des villes (reconnues) de chaque région."),
    ("multiple", "Quand préférer une carte remplie à une carte de symboles ?", None,
     ["Pour représenter un taux par zone administrative", "Pour représenter des volumes de ventes par ville",
      "Quand les données sont des points GPS de magasins", "Pour comparer le ratio de profit entre départements"], [0, 3],
     "La carte remplie colore des zones : elle convient aux taux (ratio, part de marché). Pour des volumes ou des points, la carte de symboles est plus juste, car une grande zone attirerait l'œil quel que soit son poids réel."),
]

QUIZ_M5 = [
    ("single", "Quel réglage de taille donne le rendu le plus prévisible d'un tableau de bord ?", None,
     ["Fixe", "Automatique", "Aucun réglage", "Flottant"], [0],
     "Une taille fixe garantit la même mise en page pour tous et favorise la mise en cache. La taille automatique s'adapte à la fenêtre, au risque de déformer la mise en page."),
    ("single", "À quoi servent les conteneurs horizontaux et verticaux ?", None,
     ["À filtrer les données", "À aligner et organiser les éléments du tableau de bord",
      "À stocker des extraits", "À créer des histoires"], [1],
     "Les conteneurs alignent leurs éléments en ligne ou en colonne et structurent la page ; l'onglet Disposition montre leur hiérarchie et règle marges et bordures."),
    ("single", "Le lecteur doit cliquer sur une ville et ne voir que ses données dans les autres vues. Quelle action créer ?", None,
     ["Mettre en surbrillance", "Atteindre l'URL", "Aller à la feuille", "Filtre"], [3],
     "L'action de filtre restreint les vues cibles aux valeurs sélectionnées. La surbrillance ne retire rien : elle estompe seulement les autres repères."),
    ("single", "Après un clic sur les villes du Sud avec une action de filtre, que doit afficher l'indicateur de ventes ?", None,
     ["10 519 €", "2 344 €", "3 919 €", "134 €"], [2],
     "Les villes du Sud (Marseille et Toulouse) totalisent 1 575 + 2 344 = 3 919 € de ventes. 134 € est le profit du Sud."),
    ("multiple", "Quelles bonnes pratiques s'appliquent à une disposition téléphone ?", None,
     ["Empiler les éléments verticalement", "Retirer les vues trop détaillées",
      "Garder les 9 cartes de filtre de la version bureau", "Privilégier les indicateurs et une vue principale"], [0, 1, 3],
     "Sur un petit écran, on fait défiler verticalement une page épurée : indicateurs, une vue principale, peu de filtres. Conserver tous les filtres et vues rendrait la page illisible."),
    ("single", "Vous modifiez le filtre d'un point d'histoire. Que faire pour conserver ce changement ?", None,
     ["Rien, c'est automatique", "Dupliquer le classeur", "Republier le classeur", "Cliquer sur Mettre à jour"], [3],
     "Un point d'histoire mémorise l'état de la vue. Après une modification, le bouton Mettre à jour enregistre le nouvel état ; sinon, le point revient à l'état précédent."),
    ("single", "Quelle est la première étape pour accélérer un tableau de bord lent ?", None,
     ["Mesurer avec l'enregistrement des performances", "Ajouter des filtres de contexte partout", "Ajouter des vues", "Passer en taille Automatique"], [0],
     "L'enregistrement des performances montre où le temps est perdu (requêtes, mise en page, rendu). On choisit ensuite les leviers adaptés, puis on mesure à nouveau."),
    ("multiple", "Quels avantages offre la publication d'une source de données séparée sur Tableau Cloud ou Server ?", None,
     ["Plusieurs classeurs réutilisent la même source", "L'actualisation est centralisée",
      "Les données deviennent publiques sur Internet", "Les calculs communs sont définis une seule fois"], [0, 1, 3],
     "Une source publiée est partagée : définitions communes, actualisation unique, possibilité de certification. Elle reste soumise aux autorisations du site ; elle ne devient pas publique."),
    ("true_false", "Un classeur enregistré sur Tableau Public n'est visible que par les personnes invitées.", None,
     ["Vrai", "Faux"], [1],
     "Tableau Public publie les contenus pour tout le monde. On n'y met que des données publiques ou fictives, comme celles de Nova Bureau."),
    ("single", "Que permet un abonnement sur Tableau Cloud ou Tableau Server ?", None,
     ["Recevoir régulièrement une image ou un PDF de la vue par courriel", "Modifier la source de données",
      "Obtenir une licence gratuite", "Supprimer les filtres d'extraction"], [0],
     "L'abonnement envoie périodiquement la vue par courriel. Les alertes, elles, préviennent quand une valeur franchit un seuil."),
]
