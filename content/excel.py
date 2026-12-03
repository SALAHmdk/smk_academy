"""Contenu de la formation « Excel » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content excel` le transforme
en migration SQL idempotente (ou en JSON avec --json).

Toute la formation s'appuie sur le même classeur d'exemple : la feuille « Ventes » (16 ventes
d'une papeterie fictive au premier trimestre 2026), la feuille « Produits », la feuille
« Commissions » et la feuille « Clients », données en entier dans les leçons.

Formules écrites avec les noms de fonctions de l'Excel français, le point-virgule comme
séparateur d'arguments et la virgule décimale. Chaque résultat chiffré a été recalculé
(LibreOffice en mode headless, formules équivalentes en anglais) ; voir content/reports/excel.md.

Markdown : blocs ```text pour les formules et les résultats, ```solution-text pour les
corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("excel_m3_m5", _Path(__file__).with_name("excel_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "excel",
    "title": "Excel",
    "subtitle": "Formules, tableaux croisés et graphiques.",
    "description": (
        "Apprenez à utiliser Excel avec méthode, de la première cellule saisie jusqu'au tableau de bord. "
        "Un seul classeur d'exemple, les ventes d'une papeterie fictive, vous accompagne tout au long de la "
        "formation : formules essentielles, calculs conditionnels, fonctions de recherche, tableaux croisés "
        "dynamiques et graphiques. Chaque leçon propose des exercices corrigés et chaque module se termine "
        "par un quiz noté sur 20."
    ),
    "category": "Business Intelligence",
    "category_slug": "business-intelligence",
    "topic": "Excel",
    "cover_label": "Xl",
    "level": "debutant",
    "duration_minutes": 480,
    "objectives": [
        "Utiliser les formules essentielles (calculs, conditions, recherches, textes et dates)",
        "Construire des tableaux croisés dynamiques pour résumer des données",
        "Créer des graphiques lisibles et un petit tableau de bord",
    ],
    "prerequisites": [
        "Aucun prérequis",
        "Avoir accès à Microsoft Excel (version de bureau ou Excel pour le web)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 50,
}

# ---------------------------------------------------------------------------
# Module 1 — Prendre en main Excel
# ---------------------------------------------------------------------------
M1_L1 = r"""
## À quoi sert Excel ?

Microsoft Excel est un **tableur** : un logiciel qui range des informations dans une grille et qui fait des calculs sur ces informations. On l'utilise pour suivre un budget, des ventes, des stocks, des notes, des heures de travail… Sa force tient en une idée : quand une donnée change, tous les calculs qui en dépendent se mettent à jour automatiquement.

Cette formation utilise **Excel en français**. Les noms des fonctions, des menus et des boutons sont donc ceux de la version française. Lorsque c'est utile, l'équivalent de la version anglaise est indiqué une fois entre parenthèses, car vous rencontrerez souvent des tutoriels en anglais.

> Les captures d'écran ne sont pas nécessaires : chaque manipulation est décrite pas à pas. L'emplacement exact de certains boutons peut varier légèrement selon votre version d'Excel (Microsoft 365, Excel 2021, Excel pour le web, Mac), mais les noms restent les mêmes.

## Classeur, feuilles et cellules

- Un fichier Excel s'appelle un **classeur** (*workbook*). Il porte l'extension `.xlsx`.
- Un classeur contient une ou plusieurs **feuilles** (*worksheets*), visibles sous forme d'onglets en bas de la fenêtre. Double-cliquez sur un onglet pour le renommer.
- Chaque feuille est une grille de **colonnes** désignées par des lettres (A, B, C… puis AA, AB…) et de **lignes** numérotées (1, 2, 3…).
- L'intersection d'une colonne et d'une ligne est une **cellule**. Son **adresse** (ou **référence**) est la lettre de la colonne suivie du numéro de ligne : `B3` est la cellule de la colonne B, ligne 3.
- Un ensemble rectangulaire de cellules est une **plage**, notée avec deux-points : `A1:H17` va de A1 (en haut à gauche) à H17 (en bas à droite).

## Le tour de l'écran

En haut de la fenêtre se trouve le **ruban** : une barre d'onglets qui regroupe toutes les commandes.

| Onglet | Ce que vous y trouvez |
|---|---|
| **Accueil** | police, alignement, formats de nombre, mise en forme conditionnelle, Somme automatique, Trier et filtrer |
| **Insertion** | tableaux, tableaux croisés dynamiques, graphiques, segments |
| **Formules** | bibliothèque de fonctions, noms définis, audit des formules |
| **Données** | trier, filtrer, supprimer les doublons, validation des données |
| **Affichage** | figer les volets, zoom, quadrillage |

Sous le ruban, deux zones sont essentielles :

- la **zone Nom**, à gauche, affiche l'adresse de la cellule sélectionnée (par exemple `B3`) ;
- la **barre de formule**, à droite de la zone Nom, affiche le **contenu réel** de la cellule. C'est là que vous verrez une formule, alors que la cellule elle-même affiche son résultat.

## Saisir des données

1. Cliquez sur une cellule pour la sélectionner.
2. Tapez votre valeur.
3. Validez avec **Entrée** (la sélection descend d'une ligne) ou **Tab** (elle passe à droite).
4. Pour corriger une cellule, sélectionnez-la et appuyez sur **F2**, ou double-cliquez dessus. Pour l'effacer, appuyez sur **Suppr**.

Excel reconnaît automatiquement trois grands types de valeurs :

| Type | Exemple saisi | Alignement par défaut |
|---|---|---|
| Nombre | `3,5` ou `150` | à droite |
| Texte | `Cahier` | à gauche |
| Date | `05/01/2026` | à droite (c'est un nombre déguisé) |

> Dans un Excel réglé en français, le séparateur décimal est la **virgule** : tapez `3,5` et non `3.5`. Si vous tapez `3.5`, Excel risque de le prendre pour du texte (aligné à gauche) ou pour une date. Un nombre aligné à gauche est souvent le signe d'une saisie mal reconnue.

## Les dates sont des nombres

Excel stocke chaque date sous la forme d'un **numéro de série** : le nombre de jours écoulés depuis le 1er janvier 1900, qui porte le numéro 1. Le 05/01/2026 correspond ainsi au nombre **46027**. Vous pouvez le constater : saisissez `05/01/2026` dans une cellule, puis choisissez le format **Standard** dans **Accueil > Nombre** : la cellule affiche 46027.

C'est ce qui permet de calculer avec des dates : la différence entre deux dates donne un nombre de jours. Vous l'exploiterez au module 3.

## Le classeur de la formation

Toute la formation utilise le même classeur, celui d'une papeterie fictive qui vend à des entreprises. Créez un classeur vide, renommez la première feuille **Ventes** et saisissez-y le tableau suivant à partir de la cellule A1 (la ligne 1 contient les **en-têtes**, les données occupent les lignes 2 à 17).

| | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| **1** | Date | Vendeur | Région | Produit | Catégorie | Quantité | Prix unitaire |
| **2** | 05/01/2026 | Amina | Nord | Cahier | Papeterie | 40 | 3,50 |
| **3** | 08/01/2026 | Sofia | Sud | Lampe | Bureau | 6 | 35,00 |
| **4** | 12/01/2026 | Lucas | Nord | Chaise | Bureau | 2 | 120,00 |
| **5** | 15/01/2026 | Karim | Sud | Stylo | Papeterie | 150 | 1,20 |
| **6** | 22/01/2026 | Amina | Nord | Agenda | Papeterie | 15 | 12,00 |
| **7** | 29/01/2026 | Sofia | Sud | Cahier | Papeterie | 60 | 3,50 |
| **8** | 03/02/2026 | Karim | Sud | Chaise | Bureau | 3 | 120,00 |
| **9** | 10/02/2026 | Lucas | Nord | Stylo | Papeterie | 250 | 1,20 |
| **10** | 14/02/2026 | Amina | Nord | Lampe | Bureau | 4 | 35,00 |
| **11** | 19/02/2026 | Sofia | Sud | Agenda | Papeterie | 25 | 12,00 |
| **12** | 24/02/2026 | Lucas | Nord | Cahier | Papeterie | 80 | 3,50 |
| **13** | 02/03/2026 | Karim | Sud | Lampe | Bureau | 8 | 35,00 |
| **14** | 09/03/2026 | Amina | Nord | Chaise | Bureau | 1 | 120,00 |
| **15** | 16/03/2026 | Sofia | Sud | Stylo | Papeterie | 90 | 1,20 |
| **16** | 23/03/2026 | Karim | Sud | Agenda | Papeterie | 10 | 12,00 |
| **17** | 30/03/2026 | Lucas | Nord | Lampe | Bureau | 5 | 35,00 |

Chaque **ligne** décrit une vente, chaque **colonne** une caractéristique de la vente. Cette organisation « une ligne par enregistrement, une colonne par information » est la clé de tout ce qui suit : formules, tris, filtres et tableaux croisés dynamiques en dépendent.

Conseils de saisie :

- tapez les prix sans le symbole € : le format monétaire sera appliqué à la leçon 3 ;
- saisissez `3,5` : l'affichage `3,50` viendra du format ;
- n'insérez **aucune ligne vide** et ne fusionnez aucune cellule dans le tableau.

## Enregistrer son travail

Choisissez **Fichier > Enregistrer sous**, donnez un nom (par exemple `ventes-papeterie`) et gardez le format **Classeur Excel (.xlsx)**. Le format **CSV** existe aussi : il ne conserve qu'une seule feuille, sans formules ni mise en forme. Réservez-le à l'échange de données avec d'autres logiciels.

> Pensez à enregistrer régulièrement avec **Ctrl+S**. Avec un classeur stocké sur OneDrive ou SharePoint, l'enregistrement automatique peut être activé en haut à gauche de la fenêtre.

## À retenir

- Un **classeur** contient des **feuilles** ; une feuille est une grille de **cellules** repérées par une adresse comme `B3`.
- Une **plage** se note `A1:H17` (coin supérieur gauche, deux-points, coin inférieur droit).
- La **barre de formule** montre le contenu réel d'une cellule ; la cellule affiche le résultat.
- En français, le séparateur décimal est la **virgule** ; un nombre aligné à gauche a sans doute été mal saisi.
- Une date est un **nombre de jours** : le 05/01/2026 vaut 46027.
- Organisez vos données avec **une ligne par enregistrement** et **une colonne par information**, sans ligne vide ni cellule fusionnée.

## Exercices

### Exercice 1 — Se repérer

Dans la feuille Ventes, donnez : l'adresse de la cellule qui contient le vendeur de la vente du 19/02/2026 ; le contenu de la cellule `F9` ; le nombre de cellules de la plage `A2:G17`.

```solution-text
- La vente du 19/02/2026 est en ligne 11 ; le vendeur est en colonne B : cellule B11 (Sofia).
- F9 est la quantité de la vente du 10/02/2026 : 250 (stylos vendus par Lucas).
- A2:G17 compte 7 colonnes (A à G) et 16 lignes (2 à 17) : 7 × 16 = 112 cellules.
```

### Exercice 2 — Repérer les saisies douteuses

Un collègue a saisi les valeurs suivantes dans un Excel réglé en français : `12.5` dans une colonne de prix, `Cahier ` (avec une espace à la fin) dans la colonne Produit et `2026-01-05` dans la colonne Date. Lesquelles posent problème et comment le voir ?

```solution-text
- 12.5 : avec le point, Excel en français peut le prendre pour du texte (aligné à gauche, refusé par les calculs) ou pour une date. Il faut saisir 12,5.
- « Cahier » suivi d'une espace : invisible à l'écran, mais Excel le considère comme différent de « Cahier ». Les comptages et les tableaux croisés le traiteront à part. La fonction SUPPRESPACE (module 3) corrige ce problème.
- 2026-01-05 : ce format (année-mois-jour) est en général reconnu comme une date ; vérifiez-le : une date reconnue s'aligne à droite et affiche un nombre (46027) au format Standard.
```

### Exercice 3 — Les dates sont des nombres

Sachant que le 05/01/2026 vaut 46027, quel numéro de série correspond au 30/03/2026 (dernière vente du tableau) ? Combien de jours séparent la première et la dernière vente ?

```solution-text
Du 05/01 au 30/03/2026, il y a 26 jours restants en janvier (du 5 au 31), 28 jours en février et 30 jours en mars :
26 + 28 + 30 = 84 jours.
Le 30/03/2026 vaut donc 46027 + 84 = 46111.
Dans Excel, la formule =A17-A2 renvoie directement 84.
```
"""

M1_L2 = r"""
## Une formule commence par =

Une **formule** est un calcul que vous demandez à Excel. Elle commence **toujours** par le signe égal `=`. Sans lui, Excel considère votre saisie comme du texte.

Dans la feuille Ventes, ajoutez l'en-tête **Montant** en `H1`. Puis, en `H2`, tapez :

```text
=F2*G2
```

Validez avec Entrée : la cellule affiche **140** (40 cahiers à 3,50). La barre de formule, elle, montre toujours `=F2*G2`. Si vous modifiez la quantité en F2, le montant se recalcule tout seul : c'est l'intérêt d'écrire `=F2*G2` plutôt que `=40*3,5`.

> Astuce : au lieu de taper `F2`, cliquez sur la cellule F2 pendant la saisie de la formule. Excel insère sa référence et l'encadre de couleur. Moins de fautes de frappe, et vous voyez tout de suite quelles cellules sont utilisées.

## Les opérateurs et leur priorité

| Opérateur | Rôle | Exemple | Résultat |
|---|---|---|---|
| `+` | addition | `=2+3` | 5 |
| `-` | soustraction | `=10-4` | 6 |
| `*` | multiplication | `=4*3` | 12 |
| `/` | division | `=10/4` | 2,5 |
| `^` | puissance | `=2^3` | 8 |
| `&` | mise bout à bout de textes | `="Nord"&"-Est"` | Nord-Est |

Comme en mathématiques, la multiplication et la division passent avant l'addition et la soustraction. Les **parenthèses** imposent un autre ordre :

```text
=2+3*4      → 14   (3*4 d'abord, puis +2)
=(2+3)*4    → 20   (la parenthèse d'abord)
```

## Recopier une formule : les références relatives

Inutile de retaper la formule pour chaque ligne. Sélectionnez `H2`, puis placez le pointeur sur le petit carré en bas à droite de la cellule : la **poignée de recopie**. Le pointeur devient une croix noire fine. Faites glisser jusqu'à `H17` (ou double-cliquez sur la poignée : Excel recopie jusqu'à la dernière ligne remplie de la colonne voisine).

Excel adapte la formule à chaque ligne :

| Cellule | Formule | Résultat |
|---|---|---|
| H2 | `=F2*G2` | 140 |
| H3 | `=F3*G3` | 210 |
| H4 | `=F4*G4` | 240 |
| … | … | … |
| H17 | `=F17*G17` | 175 |

C'est le principe des **références relatives** : `F2` ne signifie pas vraiment « la cellule F2 », mais « la cellule située deux colonnes à gauche, sur la même ligne ». En recopiant vers le bas, ce décalage est conservé.

Voici la colonne Montant complète, qui servira dans toute la formation :

| Ligne | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Montant | 140 | 210 | 240 | 180 | 180 | 210 | 360 | 300 | 140 | 300 | 280 | 280 | 120 | 108 | 120 | 175 |

## Les références absolues : le signe $

Ajoutez un paramètre à côté du tableau : en `J1`, tapez **Taux de TVA**, et en `J2`, tapez `20%`. Nous voulons un montant toutes taxes comprises (TTC) en colonne I. En `I2`, une première idée serait `=H2*(1+J2)`. Cela donne bien 168 pour la ligne 2… mais une fois recopiée vers le bas, la formule de la ligne 3 devient `=H3*(1+J3)`, et `J3` est vide : le taux est perdu.

Il faut **figer** la référence au taux avec le signe dollar `$` :

```text
=H2*(1+$J$2)
```

- `$J$2` est une **référence absolue** : elle désigne toujours la cellule J2, quelle que soit la recopie.
- `H2` reste relative : elle devient H3, H4… en descendant.

Résultats : 168 en I2 (140 × 1,2) et 216 en I5 (180 × 1,2). Si le taux change, modifiez seulement `J2` : toute la colonne se met à jour.

> Raccourci : pendant la saisie d'une formule, placez le curseur sur une référence et appuyez sur **F4** (sous Windows) pour faire défiler `J2` → `$J$2` → `J$2` → `$J2` → `J2`.

## Les références mixtes

Une référence peut être figée sur une seule dimension :

| Notation | Colonne | Ligne |
|---|---|---|
| `B2` | relative | relative |
| `$B$2` | figée | figée |
| `$B2` | figée | relative |
| `B$2` | relative | figée |

Exemple classique : une table de multiplication. Tapez 1, 2, 3 en `A2:A4` et 1, 2, 3 en `B1:D1`. En `B2`, écrivez `=$A2*B$1` et recopiez vers la droite puis vers le bas jusqu'à `D4`. La colonne A reste figée pour le premier facteur, la ligne 1 pour le second : `D4` contient `=$A4*D$1`, soit 9.

## Les messages d'erreur

| Erreur | Signification | Cause fréquente |
|---|---|---|
| `#DIV/0!` | division par zéro | le diviseur est vide ou nul |
| `#NOM?` | nom inconnu | fonction mal orthographiée, texte sans guillemets |
| `#VALEUR!` | type de valeur incorrect | calcul sur un texte, par exemple `="abc"*2` |
| `#REF!` | référence invalide | une cellule utilisée a été supprimée |
| `#N/A` | valeur non disponible | recherche sans résultat (module 3) |
| `#####` | colonne trop étroite | ce n'est pas une erreur : élargissez la colonne |

Dans la version anglaise, `#NOM?` s'écrit `#NAME?` et `#VALEUR!` s'écrit `#VALUE!`.

> Pour comprendre une formule, sélectionnez sa cellule puis **Formules > Repérer les antécédents** : des flèches montrent les cellules utilisées. **Formules > Afficher les formules** affiche toutes les formules à la place des résultats.

## À retenir

- Une formule commence par `=` ; elle affiche un résultat, la barre de formule montre le calcul.
- Utilisez des **références** (`=F2*G2`) plutôt que des valeurs recopiées : le calcul suit les données.
- `*` et `/` passent avant `+` et `-` ; les parenthèses imposent l'ordre.
- Une référence **relative** se décale à la recopie ; une référence **absolue** (`$J$2`) reste fixe ; une référence **mixte** (`$A2`, `B$1`) fige une seule dimension.
- **F4** fait défiler les types de références pendant la saisie.

## Exercices

### Exercice 1 — Remise sur quantité

En colonne V, calculez pour chaque vente un montant remisé de 5 %, en plaçant le taux de remise `5%` dans la cellule `W1`. Écrivez la formule de `V2`, puis donnez le résultat pour la ligne 5 (150 stylos).

```solution-text
Formule en V2, à recopier jusqu'en V17 :
=H2*(1-$W$1)
La référence au taux est absolue ($W$1) pour rester fixe pendant la recopie.
Ligne 5 : 180 × (1 − 0,05) = 180 × 0,95 = 171.
```

### Exercice 2 — Trouver l'erreur

Un collègue a écrit `=H2*(1+J2)` en `I2` puis l'a recopiée jusqu'en `I17`. La ligne 2 affiche 168, mais toutes les autres lignes affichent le même montant que la colonne H. Expliquez et corrigez.

```solution-text
La référence J2 est relative : recopiée en ligne 3, elle devient J3, puis J4… Ces cellules sont vides, et une cellule vide vaut 0 dans un calcul : le résultat devient H3*(1+0) = H3.
Correction : =H2*(1+$J$2), puis recopier à nouveau.
```

### Exercice 3 — Priorité des opérateurs

Sans Excel, donnez le résultat de `=10+20/5`, `=(10+20)/5` et `=2*3^2`.

```solution-text
=10+20/5 → 20/5 = 4, puis 10 + 4 = 14.
=(10+20)/5 → 30/5 = 6.
=2*3^2 → la puissance passe en premier : 3^2 = 9, puis 2 × 9 = 18.
```
"""

M1_L3 = r"""
## Pourquoi la mise en forme compte

Une donnée bien présentée se lit plus vite et provoque moins d'erreurs. La mise en forme ne change **jamais** la valeur stockée : elle ne change que l'**affichage**. Gardez cette distinction en tête, elle explique bien des surprises.

## Les formats de nombre

Sélectionnez une plage, puis ouvrez la liste déroulante du groupe **Accueil > Nombre** (elle affiche « Standard » par défaut).

| Format | Valeur stockée | Affichage |
|---|---|---|
| Standard | 3,5 | 3,5 |
| Nombre (2 décimales) | 3,5 | 3,50 |
| Monétaire | 3,5 | 3,50 € |
| Pourcentage | 0,2 | 20 % |
| Date courte | 46027 | 05/01/2026 |
| Date longue | 46027 | lundi 5 janvier 2026 |

Appliquez au classeur de la formation :

1. Sélectionnez `G2:I17` (prix unitaire, montant, montant TTC) et choisissez **Monétaire**.
2. Sélectionnez `J2` et choisissez **Pourcentage** (il l'est déjà si vous avez tapé `20%`).
3. Vérifiez que `A2:A17` est au format **Date courte**.

Les boutons **Ajouter une décimale** et **Réduire les décimales** du même groupe ajustent l'affichage. Pour des formats plus fins, cliquez sur la petite flèche en bas à droite du groupe Nombre : la boîte **Format de cellule** s'ouvre (raccourci **Ctrl+1** sous Windows).

> Le format n'arrondit pas la valeur. Si une cellule contient 208,9375 et affiche 208,94, c'est bien 208,9375 qui sera utilisé dans les calculs. Pour arrondir réellement, on utilise la fonction ARRONDI (module 2).

## Rendre le tableau lisible

- **Largeur de colonne** : double-cliquez sur la bordure droite de l'en-tête de colonne (entre les lettres A et B, par exemple) pour l'ajuster au contenu.
- **En-têtes** : mettez la ligne 1 en gras (**Ctrl+G** dans l'Excel français) et ajoutez une couleur de remplissage discrète.
- **Alignement** : laissez les nombres alignés à droite, ils se comparent mieux.
- **Figer les volets** : pour garder la ligne d'en-têtes visible quand vous faites défiler un long tableau, choisissez **Affichage > Figer les volets > Figer la ligne supérieure**.

## Trier les données

Pour classer les ventes par montant décroissant :

1. Cliquez sur **une seule cellule** de la colonne Montant (inutile de sélectionner le tableau : Excel détecte la plage).
2. Choisissez **Données > Trier de Z à A** (pour une colonne de nombres, l'info-bulle indique « Trier du plus grand au plus petit »).

Les trois premières lignes deviennent :

| Date | Vendeur | Produit | Montant |
|---|---|---|---|
| 03/02/2026 | Karim | Chaise | 360,00 € |
| 10/02/2026 | Lucas | Stylo | 300,00 € |
| 19/02/2026 | Sofia | Agenda | 300,00 € |

Pour trier sur plusieurs critères (par exemple par Région, puis par Montant décroissant), utilisez **Données > Trier** : la boîte de dialogue permet d'**ajouter des niveaux**.

> Ne triez jamais une seule colonne isolée en ignorant l'avertissement d'Excel : les autres colonnes ne suivraient pas, et chaque vente serait mélangée avec les informations d'une autre. Si Excel propose « Étendre la sélection », acceptez.

## Filtrer les données

Un **filtre** masque temporairement les lignes qui ne vous intéressent pas, sans les supprimer.

1. Cliquez dans le tableau, puis **Données > Filtrer** (**Ctrl+Maj+L**). Des flèches apparaissent dans les en-têtes.
2. Cliquez sur la flèche de **Région**, décochez **(Sélectionner tout)**, cochez **Sud**, puis **OK**.

Il reste 8 lignes visibles : celles de Sofia et de Karim. Les numéros de ligne s'affichent en bleu pour signaler le filtre. Pour un critère numérique, la flèche propose **Filtres numériques** (par exemple « Supérieur ou égal à… 200 »). Pour tout réafficher : **Données > Effacer**.

## Mettre sous forme de tableau

Excel propose un objet plus puissant qu'une simple plage : le **tableau** (*table* en anglais, parfois appelé « tableau structuré »).

1. Cliquez dans vos données.
2. Choisissez **Accueil > Mettre sous forme de tableau** et un style, ou **Insertion > Tableau** (**Ctrl+L** dans l'Excel français, Ctrl+T dans l'Excel anglais).
3. Vérifiez la plage proposée et cochez **Mon tableau comporte des en-têtes**.

Ce que vous gagnez :

- les filtres sont activés et les lignes sont alternées en couleur ;
- le tableau **s'agrandit tout seul** quand vous ajoutez une ligne juste en dessous, et les formules sont recopiées automatiquement ;
- l'onglet contextuel **Création de tableau** permet de lui donner un nom (par exemple `T_Ventes`) et d'afficher une **ligne des totaux** ;
- les formules peuvent utiliser des **références structurées**, plus lisibles que les adresses de cellules.

Dans un tableau, si vous écrivez la formule du montant en cliquant sur les cellules, Excel écrit :

```text
=[@Quantité]*[@[Prix unitaire]]
```

`[@Quantité]` signifie « la valeur de la colonne Quantité sur cette ligne ». Les doubles crochets entourent les noms de colonnes qui contiennent une espace. Depuis une autre feuille, `=SOMME(T_Ventes[Montant])` additionne toute la colonne Montant du tableau, même après l'ajout de nouvelles ventes.

> Tableau ou plage ? Pour des données qui grandissent (ventes, inscriptions, dépenses), le tableau est presque toujours préférable : les formules, les graphiques et les tableaux croisés dynamiques qui s'appuient dessus prennent automatiquement en compte les nouvelles lignes. Dans la suite de la formation, les formules sont écrites avec des plages (`H2:H17`) pour que vous voyiez exactement quelles cellules sont utilisées.

## Supprimer les doublons et valider la saisie

- **Données > Supprimer les doublons** retire les lignes identiques sur les colonnes choisies. Faites-le sur une copie : l'opération supprime des lignes.
- **Données > Validation des données** limite ce qu'on peut saisir dans une cellule. Exemple : sélectionnez `C2:C17`, choisissez **Autoriser : Liste** et tapez `Nord;Sud` dans **Source**. Une liste déroulante apparaît, et toute autre saisie (« Sudd », « Nord-Est »…) est refusée.

## À retenir

- La mise en forme change l'**affichage**, jamais la **valeur** stockée.
- Formats utiles : Monétaire, Pourcentage, Date courte ; **Ctrl+1** ouvre la boîte Format de cellule.
- **Trier** réorganise toutes les colonnes ensemble ; **filtrer** masque des lignes sans les supprimer.
- **Mettre sous forme de tableau** apporte filtres, extension automatique, ligne des totaux et références structurées comme `[@Quantité]`.
- La **validation des données** évite les fautes de saisie en amont.

## Exercices

### Exercice 1 — Trier sur deux niveaux

Vous voulez afficher les ventes regroupées par Vendeur (ordre alphabétique) puis, pour chaque vendeur, de la plus récente à la plus ancienne. Décrivez la manipulation et donnez la première ligne obtenue.

```solution-text
Cliquer dans le tableau, puis Données > Trier.
Niveau 1 : Trier par Vendeur, ordre « De A à Z ».
Ajouter un niveau : Puis par Date, ordre « Du plus récent au plus ancien ».
Les vendeurs dans l'ordre alphabétique : Amina, Karim, Lucas, Sofia.
La vente la plus récente d'Amina est celle du 09/03/2026 (1 chaise, 120 €) : c'est la première ligne.
```

### Exercice 2 — Filtrer

Avec un filtre, combien de ventes de la catégorie Bureau obtenez-vous ? Et parmi elles, combien atteignent au moins 200 € ?

```solution-text
Filtre sur Catégorie = Bureau : 7 lignes (lampes et chaises : lignes 3, 4, 8, 10, 13, 14 et 17).
Montants : 210, 240, 360, 140, 280, 120, 175.
En ajoutant sur Montant le filtre numérique « Supérieur ou égal à 200 » : 210, 240, 360 et 280, soit 4 ventes.
```

### Exercice 3 — Format ou arrondi ?

La cellule `M1` contient `=10/3` et est au format Nombre avec 2 décimales. Elle affiche 3,33. Que donne `=M1*3` ?

```solution-text
Le format ne modifie que l'affichage : M1 contient toujours 3,3333… (10/3).
=M1*3 renvoie donc 10, et non 9,99.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Les formules essentielles
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Qu'est-ce qu'une fonction ?

Une **fonction** est une formule toute prête, identifiée par un nom. On l'écrit ainsi :

```text
=NOM_DE_LA_FONCTION(argument1;argument2;…)
```

- Les **arguments** sont les informations dont la fonction a besoin : une plage, un nombre, un texte, une condition…
- Dans l'Excel français, les arguments sont séparés par un **point-virgule** `;`. Dans l'Excel anglais, c'est une **virgule** `,` (et le séparateur décimal est le point). Si vous recopiez une formule d'un tutoriel anglais, il faut donc traduire le nom de la fonction **et** les séparateurs.

Quand vous commencez à taper `=SOM`, Excel propose une liste de fonctions : sélectionnez-en une avec les flèches et appuyez sur **Tab**. Une info-bulle rappelle ensuite les arguments attendus. Le bouton **fx**, à gauche de la barre de formule, ouvre un assistant qui décrit chaque argument.

Dans cette leçon, toutes les formules portent sur la feuille Ventes, colonne Montant `H2:H17`.

## SOMME et la Somme automatique

`SOMME` (*SUM* en anglais) additionne des nombres :

```text
=SOMME(H2:H17)
```

```text
3343
```

Le chiffre d'affaires du trimestre est de **3 343 €**. `SOMME` accepte plusieurs plages : `=SOMME(H2:H6;H10)` additionne H2 à H6 puis H10.

La **Somme automatique** évite de taper la formule : cliquez sur la cellule sous la colonne (`H18`), puis sur **Accueil > Somme automatique** (le symbole Σ), ou appuyez sur **Alt+=** sous Windows. Excel propose une plage : vérifiez-la, puis validez avec Entrée. La petite flèche à côté du bouton Σ propose aussi Moyenne, Nombre, Max et Min.

> Vérifiez toujours la plage proposée par la Somme automatique : elle s'arrête à la première cellule vide. Si une ligne vide traîne dans le tableau, une partie des données est oubliée.

## MOYENNE, MIN, MAX et MEDIANE

| Formule | Version anglaise | Résultat | Signification |
|---|---|---|---|
| `=MOYENNE(H2:H17)` | AVERAGE | 208,9375 | montant moyen d'une vente |
| `=MIN(H2:H17)` | MIN | 108 | plus petite vente |
| `=MAX(H2:H17)` | MAX | 360 | plus grosse vente |
| `=MEDIANE(H2:H17)` | MEDIAN | 195 | la moitié des ventes est en dessous, l'autre au-dessus |

La moyenne (208,94 €) est supérieure à la médiane (195 €) : quelques grosses ventes, comme la vente de chaises à 360 €, tirent la moyenne vers le haut. Comparer les deux est un bon réflexe pour repérer des valeurs extrêmes.

Pour obtenir la deuxième plus grosse vente, utilisez `GRANDE.VALEUR` (*LARGE*) : `=GRANDE.VALEUR(H2:H17;2)` renvoie **300**. Son pendant `PETITE.VALEUR` (*SMALL*) renvoie la k-ième plus petite valeur : `=PETITE.VALEUR(H2:H17;1)` donne 108, comme `MIN`.

## Compter : NB, NBVAL et NB.VIDE

Trois fonctions comptent des cellules, chacune à sa façon :

| Fonction | Version anglaise | Ce qu'elle compte |
|---|---|---|
| `NB` | COUNT | les cellules contenant un **nombre** (les dates aussi) |
| `NBVAL` | COUNTA | les cellules **non vides** (nombres, textes…) |
| `NB.VIDE` | COUNTBLANK | les cellules **vides** |

```text
=NB(F2:F17)     → 16   (16 quantités numériques)
=NB(B2:B17)     → 0    (la colonne Vendeur ne contient que du texte)
=NBVAL(B2:B17)  → 16   (16 cellules non vides)
```

Le nombre de ventes se compte donc avec `NBVAL` sur une colonne de texte, ou avec `NB` sur une colonne numérique. `NB` qui renvoie un nombre plus petit que prévu sur une colonne de nombres trahit souvent des nombres saisis comme du texte.

## Arrondir pour de bon : ARRONDI

Vous l'avez vu à la leçon précédente : le format n'arrondit que l'affichage. Pour arrondir réellement une valeur, utilisez `ARRONDI` (*ROUND*), dont le second argument est le nombre de décimales :

```text
=ARRONDI(MOYENNE(H2:H17);2)
```

```text
208,94
```

Cette formule **imbrique** deux fonctions : `MOYENNE` calcule 208,9375, puis `ARRONDI` garde deux décimales. Excel évalue toujours la fonction la plus intérieure en premier.

Variantes : `ARRONDI.SUP` (*ROUNDUP*) arrondit toujours vers le haut, `ARRONDI.INF` (*ROUNDDOWN*) toujours vers le bas. Avec un nombre de décimales négatif, on arrondit à la dizaine (`-1`) ou à la centaine (`-2`) : `=ARRONDI(3343;-2)` donne 3300.

> Arrondir ou non ? Gardez les valeurs complètes dans les calculs intermédiaires et n'arrondissez qu'au résultat final, lorsque la règle de gestion l'exige (montant facturé au centime, par exemple). Sinon, un simple format d'affichage suffit.

## Construire un petit bloc de synthèse

À droite du tableau, en `R1:S6`, construisez un bloc de synthèse que vous réutiliserez :

| | R | S |
|---|---|---|
| **1** | Indicateur | Valeur |
| **2** | Chiffre d'affaires | `=SOMME(H2:H17)` → 3 343 |
| **3** | Nombre de ventes | `=NBVAL(B2:B17)` → 16 |
| **4** | Vente moyenne | `=ARRONDI(MOYENNE(H2:H17);2)` → 208,94 |
| **5** | Plus grosse vente | `=MAX(H2:H17)` → 360 |
| **6** | Quantité totale | `=SOMME(F2:F17)` → 749 |

Ce bloc est **dynamique** : si vous corrigez une quantité dans le tableau, tous les indicateurs se mettent à jour.

## À retenir

- Une fonction s'écrit `=NOM(arguments)` ; en français, les arguments sont séparés par `;` (en anglais par `,`).
- `SOMME`, `MOYENNE`, `MIN`, `MAX`, `MEDIANE` résument une plage de nombres.
- `NB` compte les nombres, `NBVAL` les cellules non vides, `NB.VIDE` les cellules vides.
- `ARRONDI(valeur;décimales)` modifie la valeur ; un format ne modifie que l'affichage.
- Les fonctions s'**imbriquent** : la plus intérieure est calculée en premier.

## Exercices

### Exercice 1 — Statistiques sur les quantités

Calculez la quantité moyenne vendue par vente (colonne F), arrondie à une décimale, ainsi que la plus petite quantité.

```solution-text
=ARRONDI(MOYENNE(F2:F17);1) → 46,8 (la moyenne exacte est 749 / 16 = 46,8125)
=MIN(F2:F17) → 1 (une seule chaise vendue le 09/03/2026)
```

### Exercice 2 — Pourquoi 15 ?

Un collègue obtient 15 avec `=NB(F2:F17)` sur une copie du classeur, alors qu'il y a 16 ventes. Proposez une explication et une façon de le vérifier.

```solution-text
Une quantité a probablement été saisie comme du texte (par exemple « 40 » précédé d'une apostrophe, ou avec une espace) : NB ne compte que les nombres.
Vérification : =NBVAL(F2:F17) renvoie 16, ce qui confirme qu'une cellule non vide n'est pas numérique. On repère ensuite la cellule alignée à gauche (ou marquée d'un petit triangle vert) et on la corrige.
```

### Exercice 3 — Deuxième et troisième

Quelles sont la deuxième et la troisième plus grosses ventes ? Que remarquez-vous ?

```solution-text
=GRANDE.VALEUR(H2:H17;2) → 300
=GRANDE.VALEUR(H2:H17;3) → 300
Deux ventes valent 300 € (les stylos de Lucas le 10/02 et les agendas de Sofia le 19/02) : GRANDE.VALEUR tient compte des ex æquo, la deuxième et la troisième valeur sont donc identiques.
```
"""

M2_L2 = r"""
## Prendre une décision avec SI

La fonction `SI` (*IF* en anglais) renvoie une valeur ou une autre selon qu'une condition est vraie ou fausse :

```text
=SI(condition;valeur_si_vrai;valeur_si_faux)
```

La papeterie fixe un objectif de **200 €** par vente. En `K1`, tapez **Objectif**, puis en `K2` :

```text
=SI(H2>=200;"Objectif atteint";"À relancer")
```

Recopiez jusqu'en K17. La ligne 2 (140 €) affiche « À relancer », la ligne 3 (210 €) affiche « Objectif atteint ».

Points de syntaxe :

- un **texte** s'écrit entre guillemets droits `"…"` ; un nombre ou une référence, sans guillemets ;
- les **comparaisons** possibles sont `=`, `<>` (différent), `<`, `<=`, `>`, `>=` ;
- pour renvoyer une cellule vide, écrivez deux guillemets collés : `""`.

Un résultat peut aussi être un calcul. Exemple : 5 % de remise pour les commandes d'au moins 100 articles :

```text
=SI(F5>=100;H5*0,95;H5)
```

La ligne 5 (150 stylos, 180 €) donne **171**. Notez la virgule décimale dans `0,95`.

## Plusieurs conditions : ET, OU, NON

- `ET(cond1;cond2;…)` (*AND*) est vrai si **toutes** les conditions sont vraies.
- `OU(cond1;cond2;…)` (*OR*) est vrai si **au moins une** condition est vraie.
- `NON(cond)` (*NOT*) inverse une condition.

Une prime est versée pour les ventes de la région Sud d'au moins 200 € :

```text
=SI(ET(C3="Sud";H3>=200);"Prime";"")
```

Ligne 3 : Sofia, Sud, 210 € → « Prime ». Ligne 5 : Karim, Sud, mais 180 € → cellule vide.

Avec `OU`, on signale les ventes de mobilier **ou** les grosses ventes :

```text
=SI(OU(E2="Bureau";H2>=250);"Suivi";"-")
```

Ligne 2 (Cahier, 140 €) → « - » ; ligne 3 (Lampe, catégorie Bureau) → « Suivi » ; ligne 9 (Stylo, 300 €) → « Suivi ».

> Les comparaisons de texte ne tiennent pas compte de la casse : `C3="sud"` est vrai si C3 contient « Sud ». En revanche, une espace en trop à la fin de « Sud » rend la comparaison fausse.

## Plus de deux cas : SI imbriqués

Pour classer chaque vente en trois tailles (Grande à partir de 300 €, Moyenne à partir de 150 €, Petite en dessous), on place un `SI` dans le `SI` :

```text
=SI(H2>=300;"Grande";SI(H2>=150;"Moyenne";"Petite"))
```

Excel teste les conditions **dans l'ordre** et s'arrête à la première vraie :

| Montant | H2>=300 ? | H2>=150 ? | Résultat |
|---|---|---|---|
| 360 | vrai | (non testé) | Grande |
| 210 | faux | vrai | Moyenne |
| 140 | faux | faux | Petite |

Sur les 16 ventes, on obtient 3 « Grande », 8 « Moyenne » et 5 « Petite ».

> L'ordre des tests est essentiel. Si vous écrivez `=SI(H2>=150;"Moyenne";SI(H2>=300;"Grande";"Petite"))`, la vente de 360 € est classée « Moyenne » : la première condition est déjà vraie et la seconde n'est jamais testée. Testez toujours le seuil le plus exigeant en premier.

## SI.CONDITIONS : plus lisible

Dans les versions récentes d'Excel (Microsoft 365, Excel 2019 et suivantes), `SI.CONDITIONS` (*IFS*) remplace avantageusement les `SI` imbriqués. Elle prend des paires « condition ; valeur » :

```text
=SI.CONDITIONS(H2>=300;"Grande";H2>=150;"Moyenne";VRAI;"Petite")
```

La dernière paire `VRAI;"Petite"` joue le rôle de « sinon » : la condition `VRAI` est toujours vraie. Sans elle, une valeur qui ne vérifie aucune condition provoque l'erreur `#N/A`.

## Gérer les erreurs : SIERREUR

Certaines formules produisent une erreur dans des cas prévisibles. Par exemple, le prix moyen par article `=H2/F2` renvoie `#DIV/0!` si la quantité est vide ou nulle. `SIERREUR` (*IFERROR*) remplace toute erreur par une valeur de votre choix :

```text
=SIERREUR(H2/F2;0)
```

Si le calcul réussit, son résultat s'affiche (3,5 pour la ligne 2) ; sinon, la formule renvoie 0. Elle prendra tout son intérêt avec les fonctions de recherche du module 3.

> N'utilisez pas `SIERREUR` pour cacher les erreurs que vous ne comprenez pas. Une erreur est un signal : traitez seulement les cas prévus (diviseur vide, produit introuvable) et cherchez la cause des autres.

## VRAI et FAUX

Une comparaison seule renvoie une valeur **logique** : `=H2>=200` affiche FAUX en ligne 2 et VRAI en ligne 3 (TRUE et FALSE en anglais). Dans un calcul, VRAI vaut 1 et FAUX vaut 0. Ces valeurs sont utiles pour vérifier une condition avant de l'intégrer dans un `SI`.

## À retenir

- `=SI(condition;si_vrai;si_faux)` : les textes entre guillemets, `""` pour une cellule vide.
- `ET` exige toutes les conditions, `OU` au moins une, `NON` inverse.
- Dans des `SI` imbriqués comme dans `SI.CONDITIONS`, les conditions sont testées **dans l'ordre** : commencez par la plus exigeante.
- `SI.CONDITIONS` se termine par `VRAI;valeur` pour traiter le cas « sinon ».
- `SIERREUR(calcul;valeur)` remplace une erreur prévisible par une valeur choisie.

## Exercices

### Exercice 1 — Livraison offerte

La livraison est offerte si le montant atteint 250 € **ou** si la quantité dépasse 100 articles. Écrivez la formule de la ligne 2 qui affiche « Offerte » ou « Payante », puis donnez le résultat pour les lignes 5, 8 et 14.

```solution-text
=SI(OU(H2>=250;F2>100);"Offerte";"Payante")
Ligne 5 : 150 stylos (180 €) → plus de 100 articles → « Offerte ».
Ligne 8 : 3 chaises (360 €) → montant ≥ 250 → « Offerte ».
Ligne 14 : 1 chaise (120 €) → aucune condition vraie → « Payante ».
```

### Exercice 2 — Corriger un classement

Cette formule devait classer les ventes en « Grande » (≥ 300), « Moyenne » (≥ 150) et « Petite », mais toutes les ventes de 300 € ou plus sont classées « Moyenne » :

```text
=SI(H2>=150;"Moyenne";SI(H2>=300;"Grande";"Petite"))
```

Expliquez et corrigez.

```solution-text
Les conditions sont testées dans l'ordre : une vente de 360 € vérifie déjà H2>=150, donc le résultat est « Moyenne » et le test H2>=300 n'est jamais atteint.
Correction : tester le seuil le plus élevé en premier.
=SI(H2>=300;"Grande";SI(H2>=150;"Moyenne";"Petite"))
ou
=SI.CONDITIONS(H2>=300;"Grande";H2>=150;"Moyenne";VRAI;"Petite")
```

### Exercice 3 — Prime de la région Nord

Une prime de 3 % du montant est versée pour les ventes de la région Nord dont le montant dépasse 200 € (strictement). Écrivez la formule et donnez la prime de la ligne 9 (Lucas, Nord, 300 €) et de la ligne 2 (Amina, Nord, 140 €).

```solution-text
=SI(ET(C2="Nord";H2>200);H2*3%;0)
Ligne 9 : Nord et 300 > 200 → 300 × 3 % = 9.
Ligne 2 : 140 n'est pas supérieur à 200 → 0.
(3% peut aussi s'écrire 0,03.)
```
"""

M2_L3 = r"""
## Compter et additionner sous condition

Combien de ventes dans la région Sud ? Quel chiffre d'affaires pour Lucas ? Ces questions combinent un **calcul** (compter, additionner, faire une moyenne) et une **condition**. Excel propose des fonctions dédiées, beaucoup plus simples qu'une colonne de `SI`.

| Fonction | Version anglaise | Rôle |
|---|---|---|
| `NB.SI` | COUNTIF | compter les cellules qui vérifient **un** critère |
| `SOMME.SI` | SUMIF | additionner selon **un** critère |
| `MOYENNE.SI` | AVERAGEIF | moyenne selon **un** critère |
| `NB.SI.ENS` | COUNTIFS | compter selon **plusieurs** critères |
| `SOMME.SI.ENS` | SUMIFS | additionner selon **plusieurs** critères |
| `MOYENNE.SI.ENS` | AVERAGEIFS | moyenne selon **plusieurs** critères |

## NB.SI : compter

```text
=NB.SI(plage;critère)
```

```text
=NB.SI(C2:C17;"Sud")       → 8
=NB.SI(H2:H17;">=200")     → 8
```

- Le premier exemple compte les cellules de la colonne Région égales à « Sud ».
- Le second compte les ventes d'au moins 200 €. Le critère avec un opérateur s'écrit **entre guillemets** : `">=200"`.

## SOMME.SI : additionner

```text
=SOMME.SI(plage_critère;critère;plage_somme)
```

```text
=SOMME.SI(C2:C17;"Sud";H2:H17)
```

```text
1768
```

Excel parcourt la colonne Région ; à chaque « Sud », il ajoute le montant de la même ligne. Pour le Nord, on obtient 1 575 : les deux régions totalisent bien 1 575 + 1 768 = 3 343, le chiffre d'affaires total.

> Les deux plages doivent avoir la **même taille** et commencer à la **même ligne** (`C2:C17` et `H2:H17`). Un décalage (`C2:C17` avec `H3:H18`) ne provoque pas toujours d'erreur, mais additionne les mauvais montants.

`MOYENNE.SI` fonctionne de la même façon :

```text
=MOYENNE.SI(C2:C17;"Nord";H2:H17)   → 196,875
=MOYENNE.SI(C2:C17;"Sud";H2:H17)    → 221
```

Une vente moyenne rapporte plus dans le Sud que dans le Nord.

## Critères avec références : l'opérateur &

Écrire le critère « en dur » dans la formule oblige à la modifier pour chaque nouvelle question. Mieux vaut placer le critère dans une cellule. Si `W3` contient `Lucas` :

```text
=SOMME.SI(B2:B17;W3;H2:H17)   → 995
```

Pour un critère avec opérateur, on **assemble** l'opérateur (texte) et la cellule avec `&`. Si `W4` contient `200` :

```text
=NB.SI(H2:H17;">="&W4)
```

renvoie 8, comme `=NB.SI(H2:H17;">=200")`. Changez W4 en 300 et le résultat devient 3.

> Erreur fréquente : `=NB.SI(H2:H17;">=W4")`. Entre guillemets, `W4` est un simple texte, pas une référence : Excel cherche les montants supérieurs ou égaux au texte « W4 » et renvoie 0.

## Caractères génériques

Dans un critère texte, `*` remplace **n'importe quelle suite de caractères** et `?` **un seul caractère** :

```text
=NB.SI(D2:D17;"C*")   → 6
```

Les produits commençant par C sont les cahiers (3 ventes) et les chaises (3 ventes). `"*a*"` désignerait tout texte contenant un « a ».

## Plusieurs critères : les fonctions .ENS

Les fonctions `NB.SI.ENS`, `SOMME.SI.ENS` et `MOYENNE.SI.ENS` acceptent autant de paires « plage ; critère » que nécessaire. Une ligne n'est retenue que si **tous** les critères sont vérifiés (c'est un ET).

```text
=SOMME.SI.ENS(plage_somme;plage_critère1;critère1;plage_critère2;critère2;…)
```

Attention : dans `SOMME.SI.ENS`, la plage à additionner vient **en premier**, alors qu'elle vient en dernier dans `SOMME.SI`.

Chiffre d'affaires des articles de bureau dans le Sud :

```text
=SOMME.SI.ENS(H2:H17;C2:C17;"Sud";E2:E17;"Bureau")
```

```text
850
```

Trois ventes correspondent : la lampe de Sofia (210), les chaises de Karim (360) et sa lampe (280).

Nombre de ventes d'Amina supérieures à 150 € :

```text
=NB.SI.ENS(B2:B17;"Amina";H2:H17;">150")   → 1
```

Seuls les agendas du 22/01 (180 €) dépassent 150 € parmi ses quatre ventes.

## Critères sur des dates

Pour le chiffre d'affaires de février, on combine deux critères sur la même colonne : « à partir du 1er février » et « avant le 1er mars ».

```text
=SOMME.SI.ENS(H2:H17;A2:A17;">="&DATE(2026;2;1);A2:A17;"<"&DATE(2026;3;1))
```

```text
1380
```

La fonction `DATE(année;mois;jour)` construit une date sans ambiguïté de format. Utiliser `"<"&DATE(2026;3;1)` plutôt que `"<=28/02/2026"` évite de se demander combien de jours compte le mois.

## Les variantes MAX.SI.ENS et MIN.SI.ENS

Disponibles dans les versions récentes, `MAX.SI.ENS` (*MAXIFS*) et `MIN.SI.ENS` (*MINIFS*) renvoient la plus grande et la plus petite valeur sous conditions. Plus grosse vente du Nord :

```text
=MAX.SI.ENS(H2:H17;C2:C17;"Nord")   → 300
```

## Un tableau récapitulatif par vendeur

Ces fonctions permettent de construire un tableau de synthèse. En `N1:P5` :

| | N | O | P |
|---|---|---|---|
| **1** | Vendeur | Nb ventes | Chiffre d'affaires |
| **2** | Amina | `=NB.SI($B$2:$B$17;N2)` → 4 | `=SOMME.SI($B$2:$B$17;N2;$H$2:$H$17)` → 580 |
| **3** | Karim | 4 | 940 |
| **4** | Lucas | 4 | 995 |
| **5** | Sofia | 4 | 828 |

Les plages sont **absolues** pour pouvoir recopier la formule vers le bas ; seul le critère `N2` est relatif. La somme de la colonne P redonne 3 343 : c'est un bon contrôle. Vous ferez la même synthèse en quelques clics avec un tableau croisé dynamique au module 4.

## À retenir

- `NB.SI`, `SOMME.SI`, `MOYENNE.SI` : un critère ; `NB.SI.ENS`, `SOMME.SI.ENS`, `MOYENNE.SI.ENS` : plusieurs critères, tous obligatoires.
- Dans `SOMME.SI.ENS`, la plage à additionner est le **premier** argument.
- Un critère avec opérateur s'écrit entre guillemets (`">=200"`) ; avec une cellule, on assemble : `">="&W4`.
- `*` et `?` sont des caractères génériques dans les critères texte.
- Les plages doivent avoir la même taille et être figées (`$`) avant de recopier.

## Exercices

### Exercice 1 — Papeterie

Calculez le nombre de ventes et le chiffre d'affaires de la catégorie Papeterie.

```solution-text
=NB.SI(E2:E17;"Papeterie") → 9
=SOMME.SI(E2:E17;"Papeterie";H2:H17) → 1818
Contrôle : la catégorie Bureau compte 7 ventes pour 1 525 € ; 9 + 7 = 16 ventes et 1 818 + 1 525 = 3 343 €.
```

### Exercice 2 — Lampes vendues

Combien de lampes ont été vendues au total (en nombre d'articles, pas en nombre de ventes) ?

```solution-text
=SOMME.SI(D2:D17;"Lampe";F2:F17) → 23
Les quatre ventes de lampes portent sur 6 + 4 + 8 + 5 = 23 articles.
```

### Exercice 3 — Critère paramétrable

En `W6`, l'utilisateur choisit une région ; en `W7`, un montant minimum. Écrivez la formule qui compte les ventes de cette région dont le montant est au moins égal au minimum. Quel est le résultat pour « Nord » et 200 ?

```solution-text
=NB.SI.ENS(C2:C17;W6;H2:H17;">="&W7)
Pour Nord et 200 : les ventes du Nord sont 140, 240, 180, 300, 140, 280, 120 et 175.
Trois atteignent 200 € (240, 300 et 280) : le résultat est 3.
```
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Que désigne la plage B2:D5 ?", None,
     ["Les cellules B2 et D5 uniquement", "Un rectangle de 3 colonnes et 4 lignes", "Les colonnes B à D en entier",
      "Un rectangle de 4 colonnes et 3 lignes"], [1],
     "Les deux-points désignent tout le rectangle entre B2 (coin supérieur gauche) et D5 (coin inférieur droit) : colonnes B, C, D (3) et lignes 2 à 5 (4)."),
    ("single", "Dans un Excel réglé en français, quelle saisie est reconnue comme le nombre trois et demi ?", None,
     ["3.5", "3,5", "3;5", "\"3,5\""], [1],
     "Le séparateur décimal français est la virgule. Le point risque d'être interprété comme du texte ou une date ; le point-virgule sépare les arguments des fonctions."),
    ("single", "La cellule H2 contient =F2*G2. On la recopie en H3. Quelle formule obtient-on ?", None,
     ["=F2*G2", "=F3*G3", "=G2*H2", "=$F$3*$G$3"], [1],
     "Les références sont relatives : en descendant d'une ligne, F2 devient F3 et G2 devient G3. C'est ce qui permet de recopier un calcul sur tout un tableau."),
    ("single", "Que vaut =2+3*4 ?", None,
     ["20", "24", "14", "9"], [2],
     "La multiplication est prioritaire : 3*4 = 12, puis 2 + 12 = 14. Il faudrait écrire =(2+3)*4 pour obtenir 20."),
    ("single", "Le taux de TVA est en J2. Quelle formule écrire en I2 pour pouvoir la recopier jusqu'en I17 ?", None,
     ["=H2*(1+J2)", "=H2*(1+$J$2)", "=$H$2*(1+$J$2)", "=H$2*(1+J2)"], [1],
     "Le taux doit rester fixe (référence absolue $J$2) tandis que le montant H2 doit suivre la ligne (référence relative). =$H$2 figerait le montant de la ligne 2 pour toutes les lignes."),
    ("multiple", "Quelles affirmations sur les dates dans Excel sont exactes ?", None,
     ["Une date est stockée sous forme de nombre de jours", "La différence de deux dates donne un nombre de jours",
      "Une date est toujours stockée comme un texte", "Une date reconnue s'aligne à droite par défaut"], [0, 1, 3],
     "Excel stocke une date comme un numéro de série (le 05/01/2026 vaut 46027). On peut donc soustraire deux dates, et elles s'alignent à droite comme les nombres. Une date stockée comme du texte serait justement une erreur de saisie."),
    ("true_false", "Appliquer le format « Nombre, 2 décimales » à une cellule qui contient 208,9375 remplace sa valeur par 208,94.", None,
     ["Vrai", "Faux"], [1],
     "Le format ne change que l'affichage : la cellule contient toujours 208,9375 et c'est cette valeur qui est utilisée dans les calculs. Pour modifier la valeur, il faut ARRONDI."),
    ("single", "Que signifie l'affichage ##### dans une cellule qui contient un montant ?", None,
     ["Une division par zéro", "Une formule mal écrite", "Une référence supprimée",
      "La colonne est trop étroite pour afficher la valeur"], [3],
     "##### n'est pas une erreur de calcul : la valeur existe mais ne tient pas dans la largeur de la colonne. Il suffit d'élargir la colonne (double-clic sur la bordure de l'en-tête)."),
    ("multiple", "Quels avantages apporte « Mettre sous forme de tableau » ?", None,
     ["Le tableau s'agrandit quand on ajoute une ligne juste en dessous",
      "Les formules peuvent utiliser des références structurées comme [@Quantité]",
      "Les données sont automatiquement corrigées", "Une ligne des totaux peut être affichée en un clic"], [0, 1, 3],
     "Un tableau Excel s'étend automatiquement, recopie ses formules, propose des références structurées lisibles et une ligne des totaux. Il ne corrige pas les erreurs de saisie : c'est le rôle de la validation des données ou de votre vigilance."),
    ("single", "Vous filtrez la colonne Région sur « Sud ». Que deviennent les ventes du Nord ?", None,
     ["Elles sont supprimées", "Elles sont déplacées en bas du tableau", "Elles sont masquées temporairement",
      "Elles sont copiées dans une nouvelle feuille"], [2],
     "Un filtre masque les lignes sans les supprimer ni les déplacer. Données > Effacer (ou la flèche du filtre) les réaffiche."),
]

QUIZ_M2 = [
    ("single", "Dans l'Excel français, quel caractère sépare les arguments d'une fonction ?", None,
     ["La virgule", "Le point-virgule", "Les deux-points", "L'espace"], [1],
     "En français, la virgule est réservée aux décimales : les arguments sont séparés par un point-virgule, par exemple =ARRONDI(A1;2). L'Excel anglais utilise la virgule."),
    ("single", "Que renvoie =NB(B2:B17) si la colonne B ne contient que des prénoms ?", None,
     ["16", "1", "#VALEUR!", "0"], [3],
     "NB (COUNT) ne compte que les cellules numériques. Pour compter des cellules de texte non vides, il faut NBVAL (COUNTA), qui renverrait 16."),
    ("single", "Quel est le résultat affiché par la formule suivante, sachant que H2 vaut 140 ?", "=SI(H2>=200;\"Objectif atteint\";\"À relancer\")",
     ["Objectif atteint", "À relancer", "FAUX", "#NOM?"], [1],
     "La condition 140 >= 200 est fausse : SI renvoie son troisième argument, « À relancer »."),
    ("single", "Avec cette formule, quelle catégorie obtient une vente de 360 € ?", "=SI(H2>=150;\"Moyenne\";SI(H2>=300;\"Grande\";\"Petite\"))",
     ["Grande", "Moyenne", "Petite", "Une erreur"], [1],
     "Les conditions sont testées dans l'ordre : 360 >= 150 est vrai, donc « Moyenne » est renvoyé et le test >= 300 n'est jamais évalué. Il faut tester le seuil le plus élevé en premier."),
    ("multiple", "Quelles formules renvoient le chiffre d'affaires de la région Sud (région en C2:C17, montants en H2:H17) ?", None,
     ["=SOMME.SI(C2:C17;\"Sud\";H2:H17)", "=SOMME.SI.ENS(H2:H17;C2:C17;\"Sud\")",
      "=SOMME.SI(H2:H17;\"Sud\";C2:C17)", "=NB.SI(C2:C17;\"Sud\")"], [0, 1],
     "SOMME.SI prend la plage du critère, le critère puis la plage à additionner ; SOMME.SI.ENS commence par la plage à additionner. La troisième formule inverse les plages et NB.SI compte les ventes au lieu de les additionner."),
    ("single", "N3 contient 200. Quelle formule compte les montants de H2:H17 supérieurs ou égaux à N3 ?", None,
     ["=NB.SI(H2:H17;\">=N3\")", "=NB.SI(H2:H17;>=N3)", "=NB.SI(H2:H17;\">=\"&N3)", "=NB.SI(\">=\"&N3;H2:H17)"], [2],
     "Le critère est un texte assemblé avec & : \">=\"&N3 donne \">=200\". Entre guillemets, \">=N3\" chercherait le texte « N3 » ; sans guillemets, la syntaxe est invalide."),
    ("true_false", "SIERREUR(H2/F2;0) renvoie 0 lorsque F2 est vide, au lieu de l'erreur #DIV/0!.", None,
     ["Vrai", "Faux"], [0],
     "Une cellule vide vaut 0 dans un calcul : H2/F2 produit #DIV/0!. SIERREUR intercepte cette erreur et renvoie la valeur de remplacement, ici 0."),
    ("single", "Que renvoie =NB.SI(D2:D17;\"C*\") si la colonne Produit contient 3 « Cahier », 3 « Chaise », 4 « Lampe », 3 « Stylo » et 3 « Agenda » ?", None,
     ["3", "6", "16", "0"], [1],
     "L'astérisque remplace n'importe quelle suite de caractères : « C* » correspond aux textes commençant par C, soit les cahiers et les chaises (3 + 3 = 6)."),
    ("single", "Que renvoie =ARRONDI(208,9375;2) ?", None,
     ["208,9", "208,93", "208,94", "209"], [2],
     "ARRONDI garde deux décimales et arrondit au plus proche : la troisième décimale (7) fait passer 208,93 à 208,94."),
    ("multiple", "Avec SOMME.SI.ENS(H2:H17;C2:C17;\"Sud\";E2:E17;\"Bureau\"), quelles lignes sont additionnées ?", None,
     ["Les ventes du Sud de la catégorie Bureau", "Toutes les ventes du Sud", "Toutes les ventes de la catégorie Bureau",
      "Aucune vente du Nord"], [0, 3],
     "Les critères des fonctions .ENS se cumulent (ET) : seules les lignes à la fois « Sud » et « Bureau » sont retenues. Aucune vente du Nord ne peut donc être additionnée."),
]

# ---------------------------------------------------------------------------
# Modules
# ---------------------------------------------------------------------------
MODULES = [
    {
        "position": 1,
        "title": "Prendre en main Excel",
        "description": "Se repérer dans un classeur, saisir des données, écrire ses premières formules et organiser un tableau.",
        "status": "published",
        "lessons": [
            ("decouvrir-excel", "Découvrir Excel et son interface",
             "Classeur, feuilles, cellules, ruban, types de données et le classeur de la formation.", M1_L1, 30),
            ("premieres-formules", "Premières formules et références",
             "Opérateurs, recopie, références relatives, absolues et mixtes, messages d'erreur.", M1_L2, 30),
            ("mise-en-forme-tri-filtre", "Mettre en forme, trier, filtrer",
             "Formats de nombre, tri, filtres, tableaux Excel et validation des données.", M1_L3, 30),
        ],
        "quiz": ("Quiz — Prendre en main Excel", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Les formules essentielles",
        "description": "Résumer des données, prendre des décisions avec SI et calculer sous conditions.",
        "status": "published",
        "lessons": [
            ("fonctions-statistiques", "SOMME, MOYENNE et les fonctions de base",
             "Additionner, compter, trouver le minimum et le maximum, arrondir.", M2_L1, 30),
            ("fonctions-logiques", "Prendre des décisions avec SI",
             "SI, ET, OU, SI imbriqués, SI.CONDITIONS et SIERREUR.", M2_L2, 30),
            ("calculs-conditionnels", "Compter et additionner sous conditions",
             "NB.SI, SOMME.SI, MOYENNE.SI et leurs versions à plusieurs critères.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Les formules essentielles", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Rechercher et transformer",
        "description": "Retrouver une information dans une autre table et nettoyer des textes et des dates.",
        "status": "published",
        "lessons": [
            ("recherchev-recherchex", "RECHERCHEV et RECHERCHEX",
             "Aller chercher une valeur dans une table de référence.", _m35.M3_L1, 35),
            ("index-equiv", "INDEX, EQUIV et recherche approchée",
             "La combinaison INDEX/EQUIV, les barèmes et la gestion des erreurs.", _m35.M3_L2, 30),
            ("textes-et-dates", "Travailler avec les textes et les dates",
             "Nettoyer, découper et assembler des textes ; calculer avec des dates.", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Rechercher et transformer", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Les tableaux croisés dynamiques",
        "description": "Résumer des centaines de lignes en quelques clics et analyser les données sous tous les angles.",
        "status": "published",
        "lessons": [
            ("creer-tcd", "Créer un tableau croisé dynamique",
             "Préparer les données, insérer un TCD, comprendre les quatre zones.", _m35.M4_L1, 35),
            ("parametrer-tcd", "Paramétrer les calculs d'un TCD",
             "Synthèse, pourcentages, regroupement des dates, tri et actualisation.", _m35.M4_L2, 35),
            ("analyser-tcd", "Filtrer et analyser avec un TCD",
             "Filtres, segments, chronologie, disposition et pièges courants.", _m35.M4_L3, 30),
        ],
        "quiz": ("Quiz — Les tableaux croisés dynamiques", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Graphiques et tableau de bord",
        "description": "Choisir le bon graphique, le rendre lisible et assembler un tableau de bord.",
        "status": "published",
        "lessons": [
            ("choisir-graphique", "Choisir le bon graphique",
             "Histogramme, barres, courbes, secteurs, nuage de points : à chaque question son graphique.", _m35.M5_L1, 30),
            ("creer-graphique", "Créer et soigner un graphique",
             "Insérer, modifier, mettre en valeur ; graphiques croisés, sparklines et mise en forme conditionnelle.", _m35.M5_L2, 35),
            ("mini-projet-tableau-de-bord", "Mini-projet : le tableau de bord des ventes",
             "Indicateurs, tableaux croisés, graphiques et segments réunis sur une page.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Graphiques et tableau de bord", _m35.QUIZ_M5),
    },
]
