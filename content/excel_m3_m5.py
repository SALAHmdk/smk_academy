"""Modules 3 à 5 de la formation « Excel » (importé par content/excel.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Rechercher et transformer
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le problème : l'information est ailleurs

Dans la feuille Ventes, chaque ligne indique le produit vendu, mais pas son code ni son stock. Ces informations se trouvent dans une **table de référence**. Ajoutez une feuille nommée **Produits** (clic droit sur l'onglet Ventes > **Insérer**, ou le bouton **+** à droite des onglets) et saisissez :

| | A | B | C | D | E |
|---|---|---|---|---|---|
| **1** | Code | Produit | Catégorie | Prix | Stock |
| **2** | P01 | Cahier | Papeterie | 3,50 | 120 |
| **3** | P02 | Stylo | Papeterie | 1,20 | 800 |
| **4** | P03 | Agenda | Papeterie | 12,00 | 45 |
| **5** | P04 | Lampe | Bureau | 35,00 | 18 |
| **6** | P05 | Chaise | Bureau | 120,00 | 6 |

Recopier ces informations à la main dans chaque vente serait long et source d'erreurs. Les **fonctions de recherche** vont les chercher pour vous : on leur donne une valeur à trouver (« Agenda »), l'endroit où la chercher et la colonne à renvoyer.

## RECHERCHEV

`RECHERCHEV` (*VLOOKUP* en anglais, le V signifiant « verticale ») cherche une valeur dans la **première colonne** d'une plage et renvoie la valeur d'une autre colonne, sur la même ligne.

```text
=RECHERCHEV(valeur_cherchée;table;numéro_de_colonne;FAUX)
```

| Argument | Signification |
|---|---|
| valeur_cherchée | ce que l'on cherche, par exemple `"Agenda"` ou `D2` |
| table | la plage de recherche ; sa **première colonne** doit contenir la valeur cherchée |
| numéro_de_colonne | la position de la colonne à renvoyer **dans la table** (1 = première colonne de la table) |
| FAUX | recherche **exacte** (on y revient plus bas) |

Prix catalogue de l'agenda :

```text
=RECHERCHEV("Agenda";Produits!B2:E6;3;FAUX)
```

```text
12
```

La table commence en colonne B (Produit) : B est la colonne 1, C la colonne 2, **D (Prix) la colonne 3**, E (Stock) la colonne 4. Avec 4, on obtiendrait le stock : 45.

La notation `Produits!B2:E6` désigne une plage d'une **autre feuille** : le nom de la feuille, un point d'exclamation, puis la plage. Pas besoin de la taper : pendant la saisie de la formule, cliquez sur l'onglet Produits et sélectionnez la plage à la souris.

## Recopier une recherche sur tout le tableau

Dans la feuille Ventes, ajoutez la colonne **Stock** en `T1`. En `T2` :

```text
=RECHERCHEV(D2;Produits!$B$2:$E$6;4;FAUX)
```

- `D2` est relative : chaque ligne cherche **son** produit ;
- la table est **absolue** (`$B$2:$E$6`) : elle ne doit pas glisser pendant la recopie.

Recopiez jusqu'en T17 : la ligne 2 (Cahier) affiche 120, la ligne 3 (Lampe) affiche 18. Même principe pour contrôler les prix : `=RECHERCHEV(D2;Produits!$B$2:$E$6;3;FAUX)` renvoie 3,5 pour la ligne 2, identique au prix saisi en G2.

> Pensez à transformer la table de référence en tableau Excel (leçon « Mettre en forme, trier, filtrer ») : si vous ajoutez un produit, la recherche le trouvera sans qu'il faille modifier la plage.

## Le quatrième argument : FAUX ou VRAI

- `FAUX` (ou `0`) : **correspondance exacte**. Si la valeur n'existe pas, la fonction renvoie `#N/A`. C'est le choix à faire dans la très grande majorité des cas.
- `VRAI` (ou argument omis) : **correspondance approchée**. La première colonne doit être triée par ordre croissant ; Excel renvoie la ligne de la plus grande valeur inférieure ou égale à la valeur cherchée. Utile pour les barèmes (leçon suivante).

> Piège classique : oublier le quatrième argument. Excel suppose alors `VRAI`, et sur une liste non triée, la fonction peut renvoyer un résultat faux **sans aucun message d'erreur**. Écrivez toujours `FAUX` explicitement pour une recherche exacte.

## Les limites de RECHERCHEV

1. **Elle ne regarde qu'à droite.** La valeur cherchée doit être dans la première colonne de la table. Pour trouver le **code** d'un produit à partir de son nom, impossible : le code (colonne A) est à gauche du nom (colonne B).
2. **Le numéro de colonne est fragile.** Si quelqu'un insère une colonne dans la table Produits entre Catégorie et Prix, le « 3 » désigne la nouvelle colonne et la formule renvoie une mauvaise information.
3. **Elle renvoie la première correspondance** seulement, s'il y a des doublons.

## RECHERCHEX : la version moderne

Les versions récentes d'Excel (Microsoft 365, Excel 2021 et suivantes, Excel pour le web) proposent `RECHERCHEX` (*XLOOKUP*), qui corrige ces défauts :

```text
=RECHERCHEX(valeur_cherchée;plage_de_recherche;plage_de_résultat;[si_non_trouvé])
```

On désigne **séparément** la colonne où chercher et la colonne à renvoyer. Le code de la lampe, situé **à gauche** du nom :

```text
=RECHERCHEX("Lampe";Produits!B2:B6;Produits!A2:A6)
```

```text
P04
```

Le prix d'un produit, recopiable sur tout le tableau des ventes :

```text
=RECHERCHEX(D2;Produits!$B$2:$B$6;Produits!$D$2:$D$6)
```

Ligne 2 (Cahier) : 3,5. Insérer une colonne dans la table Produits ne casse rien, puisque la formule désigne des colonnes et non un numéro.

Le quatrième argument, facultatif, remplace l'erreur `#N/A` quand la valeur n'existe pas :

```text
=RECHERCHEX("Gomme";Produits!B2:B6;Produits!D2:D6;"Introuvable")
```

```text
Introuvable
```

| | RECHERCHEV | RECHERCHEX |
|---|---|---|
| Chercher à gauche | impossible | possible |
| Recherche exacte | à préciser (`FAUX`) | par défaut |
| Insertion de colonnes | peut casser la formule | sans effet |
| Valeur si introuvable | via `SIERREUR` | 4e argument intégré |
| Disponibilité | toutes les versions | versions récentes uniquement |

> Si vous partagez un classeur avec des personnes qui utilisent une ancienne version d'Excel (2016 ou 2019, par exemple), `RECHERCHEX` y affichera une erreur. Dans ce cas, préférez `RECHERCHEV` ou la combinaison `INDEX`/`EQUIV` de la leçon suivante, qui fonctionnent partout.

## À retenir

- `RECHERCHEV(valeur;table;n°_colonne;FAUX)` cherche dans la **première colonne** de la table et renvoie la colonne n° indiquée.
- Écrivez toujours `FAUX` pour une recherche exacte ; l'omettre déclenche une recherche approchée.
- Figez la table (`$B$2:$E$6`) avant de recopier la formule.
- `RECHERCHEX(valeur;plage_recherche;plage_résultat;si_non_trouvé)` cherche dans n'importe quelle direction et gère l'absence de résultat.
- `#N/A` signifie « valeur introuvable » : vérifiez l'orthographe et les espaces superflues.

## Exercices

### Exercice 1 — Retrouver un produit à partir de son code

Un bon de commande indique seulement le code « P03 ». Écrivez une formule `RECHERCHEV` qui renvoie le nom du produit, puis une qui renvoie son stock.

```solution-text
La table doit commencer par la colonne des codes (A) :
=RECHERCHEV("P03";Produits!A2:E6;2;FAUX) → Agenda
=RECHERCHEV("P03";Produits!A2:E6;5;FAUX) → 45
(Dans la plage A2:E6, Produit est la colonne 2 et Stock la colonne 5.)
```

### Exercice 2 — Diagnostiquer un #N/A

La formule `=RECHERCHEV(D2;Produits!$B$2:$E$6;3;FAUX)` renvoie `#N/A` sur une ligne où le produit affiché est « Lampe ». Le produit existe pourtant dans la table. Donnez deux causes possibles.

```solution-text
1. Une espace invisible : « Lampe » suivi d'une espace dans la feuille Ventes (ou dans la table Produits). Les deux textes sont alors différents. Correction : SUPPRESPACE (leçon « Travailler avec les textes et les dates »).
2. Une faute de frappe ou un caractère différent (« Lampes », « Lmape »).
(Si la plage n'avait pas été figée avec $, elle aurait pu glisser pendant la recopie et ne plus contenir la ligne de la lampe : c'est une troisième cause fréquente.)
```

### Exercice 3 — RECHERCHEX avec message

Écrivez avec `RECHERCHEX` la formule qui renvoie la catégorie du produit de la cellule `D2`, en affichant « À créer » si le produit n'existe pas dans la table.

```solution-text
=RECHERCHEX(D2;Produits!$B$2:$B$6;Produits!$C$2:$C$6;"À créer")
Pour la ligne 2 (Cahier), le résultat est « Papeterie ».
```
"""

M3_L2 = r"""
## Deux fonctions qui travaillent ensemble

`INDEX` et `EQUIV` sont deux fonctions simples. Combinées, elles font tout ce que fait `RECHERCHEV`, sans ses limites, et fonctionnent dans **toutes** les versions d'Excel.

## EQUIV : trouver une position

`EQUIV` (*MATCH* en anglais) renvoie la **position** d'une valeur dans une liste :

```text
=EQUIV(valeur_cherchée;plage;0)
```

Le `0` final demande une correspondance **exacte**.

```text
=EQUIV("Chaise";Produits!B2:B6;0)
```

```text
5
```

« Chaise » est le 5e élément de la plage `B2:B6` (Cahier, Stylo, Agenda, Lampe, Chaise). Attention : c'est une position **dans la plage**, pas un numéro de ligne de la feuille (la chaise est en ligne 6).

## INDEX : lire une case à partir de sa position

`INDEX` fait l'inverse : on lui donne une plage et une position, il renvoie le contenu.

```text
=INDEX(plage;numéro_de_ligne;[numéro_de_colonne])
```

```text
=INDEX(Produits!A2:E6;3;4)
```

```text
12
```

Dans la plage `A2:E6`, la 3e ligne est celle de l'agenda et la 4e colonne celle du prix. Avec une plage d'une seule colonne, le numéro de colonne est inutile : `=INDEX(Produits!A2:A6;4)` renvoie P04.

## La combinaison INDEX/EQUIV

On place `EQUIV` à l'intérieur d'`INDEX` : `EQUIV` trouve la position, `INDEX` lit la valeur à cette position dans **une autre colonne**.

Le code de la lampe (colonne A, à gauche du nom) :

```text
=INDEX(Produits!A2:A6;EQUIV("Lampe";Produits!B2:B6;0))
```

```text
P04
```

Lecture pas à pas :

1. `EQUIV("Lampe";Produits!B2:B6;0)` renvoie 4 (la lampe est 4e dans la liste des noms) ;
2. `INDEX(Produits!A2:A6;4)` renvoie la 4e valeur de la colonne des codes : P04.

Les deux plages doivent avoir **la même taille** et commencer **à la même ligne** (`A2:A6` et `B2:B6`). Comme avec `RECHERCHEX`, on désigne des colonnes et non un numéro : insérer une colonne ne casse rien.

> INDEX/EQUIV ou RECHERCHEX ? Si tous les utilisateurs du classeur disposent d'une version récente, `RECHERCHEX` est plus simple à lire. INDEX/EQUIV reste indispensable pour la compatibilité et vous le rencontrerez dans énormément de classeurs existants.

## Recherche à double entrée

Avec deux `EQUIV`, on choisit à la fois la ligne et la colonne. Le stock de la chaise :

```text
=INDEX(Produits!A2:E6;EQUIV("Chaise";Produits!B2:B6;0);EQUIV("Stock";Produits!A1:E1;0))
```

```text
6
```

Le premier `EQUIV` donne la ligne (5), le second cherche « Stock » dans les en-têtes et donne la colonne (5). Si l'en-tête cherché est placé dans une cellule, l'utilisateur peut choisir l'information à afficher (Prix, Stock…) sans toucher à la formule.

## La recherche approchée : les barèmes

Certaines recherches ne portent pas sur une valeur exacte mais sur une **tranche**. La papeterie verse à ses vendeurs une commission qui dépend du montant de chaque vente. Créez une feuille **Commissions** :

| | A | B |
|---|---|---|
| **1** | Montant minimum | Taux |
| **2** | 0 | 0 % |
| **3** | 150 | 2 % |
| **4** | 250 | 3 % |
| **5** | 350 | 5 % |

Une vente de 280 € se situe dans la tranche « à partir de 250 » : son taux est 3 %. Aucune ligne ne contient exactement 280, il faut donc une **recherche approchée** :

```text
=RECHERCHEV(280;Commissions!A2:B5;2;VRAI)
```

```text
0,03
```

Avec `VRAI`, Excel descend dans la première colonne et s'arrête à **la plus grande valeur inférieure ou égale** à 280, soit 250. Deux conditions sont indispensables :

- la première colonne est triée par ordre **croissant** ;
- la première tranche commence à la plus petite valeur possible (ici 0), sinon un montant trop petit renvoie `#N/A`.

| Montant | Tranche retenue | Taux |
|---|---|---|
| 140 | 0 | 0 % |
| 250 | 250 | 3 % (la borne est incluse) |
| 280 | 250 | 3 % |
| 360 | 350 | 5 % |

La même recherche s'écrit avec `EQUIV` en type 1 (correspondance approchée, liste croissante) : `=INDEX(Commissions!B2:B5;EQUIV(280;Commissions!A2:A5;1))`. Avec `RECHERCHEX`, on précise le mode de correspondance `-1` (« valeur exacte ou immédiatement inférieure ») en cinquième argument :

```text
=RECHERCHEX(280;Commissions!A2:A5;Commissions!B2:B5;;-1)
```

Les deux points-virgules consécutifs laissent vide l'argument « si non trouvé ».

## Calculer la commission de chaque vente

Dans la feuille Ventes, colonne **Commission** en `U1`, puis en `U2` :

```text
=H2*RECHERCHEV(H2;Commissions!$A$2:$B$5;2;VRAI)
```

Recopiée jusqu'en U17, cette formule donne par exemple 0 pour la ligne 2 (140 €, taux 0 %), 4,2 pour la ligne 3 (210 € × 2 %) et 18 pour la ligne 8 (360 € × 5 %). Le total des commissions, `=SOMME(U2:U17)`, vaut **76,7 €**.

> Placer le barème dans une feuille séparée plutôt que dans des `SI` imbriqués présente un gros avantage : si la direction change les taux ou ajoute une tranche, on modifie le tableau, pas les formules.

## SIERREUR avec les recherches

Une recherche exacte infructueuse renvoie `#N/A`. Dans un rapport, mieux vaut afficher un message explicite :

```text
=SIERREUR(RECHERCHEV("Gomme";Produits!B2:E6;3;FAUX);"Inconnu")
```

```text
Inconnu
```

> Gardez `SIERREUR` pour les absences **attendues**. Si toutes vos recherches renvoient « Inconnu », le problème vient probablement d'une plage mal figée ou d'espaces superflues, et `SIERREUR` le masque.

## À retenir

- `EQUIV(valeur;plage;0)` renvoie la **position** d'une valeur ; `INDEX(plage;n)` renvoie la valeur à une position.
- `INDEX(colonne_résultat;EQUIV(valeur;colonne_recherche;0))` cherche dans n'importe quelle direction et marche dans toutes les versions.
- Deux `EQUIV` dans un `INDEX` permettent une recherche à double entrée (ligne et colonne).
- Recherche approchée (`VRAI`, `EQUIV` type 1, `RECHERCHEX` mode `-1`) : idéale pour les barèmes, avec une première colonne triée par ordre croissant.
- `SIERREUR` affiche un message à la place de `#N/A` pour les absences prévues.

## Exercices

### Exercice 1 — INDEX/EQUIV

Avec `INDEX`/`EQUIV`, écrivez la formule qui renvoie la catégorie du produit dont le code est « P05 ».

```solution-text
=INDEX(Produits!C2:C6;EQUIV("P05";Produits!A2:A6;0)) → Bureau
EQUIV trouve « P05 » en 5e position de A2:A6 ; INDEX renvoie la 5e valeur de C2:C6.
```

### Exercice 2 — Lire le barème

Sans Excel, donnez le taux de commission et la commission pour des ventes de 180 €, 300 € et 120 €. Vérifiez ensuite la commission totale de Lucas (ventes de 240, 300, 280 et 175 €).

```solution-text
180 € : tranche 150 → 2 % → 3,6 €.
300 € : tranche 250 → 3 % → 9 €.
120 € : tranche 0 → 0 % → 0 €.
Lucas : 240 × 2 % = 4,8 ; 300 × 3 % = 9 ; 280 × 3 % = 8,4 ; 175 × 2 % = 3,5.
Total : 4,8 + 9 + 8,4 + 3,5 = 25,7 €.
```

### Exercice 3 — Une tranche manquante

Un collègue a supprimé la ligne « 0 / 0 % » du barème : la première tranche commence donc à 150. Que renvoie la formule de commission pour la vente de 140 € ? Comment rendre la formule robuste ?

```solution-text
140 est inférieur à la plus petite valeur du barème (150) : la recherche approchée ne trouve aucune tranche et renvoie #N/A. La multiplication H2*#N/A donne aussi #N/A.
Le plus propre est de rétablir la ligne 0 / 0 %. À défaut, on peut écrire :
=SIERREUR(H2*RECHERCHEV(H2;Commissions!$A$2:$B$5;2;VRAI);0)
```
"""

M3_L3 = r"""
## Des données rarement propres

Les données importées d'un autre logiciel ou saisies par plusieurs personnes contiennent souvent des espaces en trop, des majuscules incohérentes, des informations collées dans une seule cellule… Les **fonctions texte** permettent de les nettoyer avant de les analyser. Ajoutez une feuille **Clients** :

| | A | B | C | D | E |
|---|---|---|---|---|---|
| **1** | Code | Nom | Email | Référence | Date inscription |
| **2** | C001 | ␣␣amina␣␣␣BENALI␣ | amina.benali@exemple.fr | FR-75-0012 | 14/03/2024 |
| **3** | C002 | lucas martin | lucas.martin@exemple.fr | FR-69-0450 | 02/11/2025 |
| **4** | C003 | SOFIA ROSSI | sofia.rossi@exemple.fr | FR-13-0007 | 25/06/2023 |

Le symbole ␣ représente une espace : la cellule B2 contient deux espaces au début, trois espaces entre le prénom et le nom et une espace à la fin.

## Nettoyer : SUPPRESPACE, NOMPROPRE, MAJUSCULE, MINUSCULE

| Formule | Version anglaise | Résultat |
|---|---|---|
| `=SUPPRESPACE(B2)` | TRIM | amina BENALI |
| `=NOMPROPRE(SUPPRESPACE(B2))` | PROPER | Amina Benali |
| `=MAJUSCULE(B3)` | UPPER | LUCAS MARTIN |
| `=MINUSCULE(B4)` | LOWER | sofia rossi |

`SUPPRESPACE` retire les espaces au début et à la fin, et réduit les espaces multiples entre les mots à une seule. `NOMPROPRE` met une majuscule au début de chaque mot et le reste en minuscules.

Dans une colonne F intitulée **Nom propre**, écrivez `=NOMPROPRE(SUPPRESPACE(B2))` et recopiez : vous obtenez « Amina Benali », « Lucas Martin » et « Sofia Rossi ».

> Pour remplacer définitivement les données d'origine par les valeurs nettoyées : copiez la colonne F, puis **clic droit > Options de collage > Valeurs** sur la colonne B. Les formules sont remplacées par leur résultat. Gardez une copie de l'original.

## Mesurer et découper : NBCAR, GAUCHE, DROITE, STXT

La référence client `FR-75-0012` combine un pays, un département et un numéro.

| Formule | Version anglaise | Résultat | Explication |
|---|---|---|---|
| `=NBCAR(D2)` | LEN | 10 | nombre de caractères |
| `=GAUCHE(D2;2)` | LEFT | FR | les 2 premiers caractères |
| `=STXT(D2;4;2)` | MID | 75 | 2 caractères à partir du 4e |
| `=DROITE(D2;4)` | RIGHT | 0012 | les 4 derniers caractères |

Le résultat de ces fonctions est toujours un **texte**, même s'il ressemble à un nombre : « 0012 » garde ses zéros. Pour obtenir un nombre, `CNUM` (*VALUE*) convertit : `=CNUM(DROITE(D2;4))` renvoie 12.

## Trouver un séparateur : CHERCHE

Quand la longueur varie, on repère la position d'un séparateur avec `CHERCHE` (*SEARCH*), qui renvoie la position d'un texte dans un autre :

```text
=CHERCHE("@";C2)
```

```text
13
```

L'arobase est le 13e caractère de « amina.benali@exemple.fr ». Tout ce qui précède est l'identifiant :

```text
=GAUCHE(C2;CHERCHE("@";C2)-1)
```

```text
amina.benali
```

Même technique pour extraire le prénom du nom nettoyé en F2 (« Amina Benali ») : `=GAUCHE(F2;CHERCHE(" ";F2)-1)` renvoie « Amina ». `TROUVE` (*FIND*) fait la même chose que `CHERCHE` mais distingue majuscules et minuscules.

## Assembler : & et CONCAT

L'opérateur `&` met des textes bout à bout. Pensez à ajouter vous-même les espaces et la ponctuation :

```text
=F2&" ("&A2&")"
```

```text
Amina Benali (C001)
```

La fonction `CONCAT` (*CONCAT*) fait la même chose avec des arguments : `=CONCAT(F2;" (";A2;")")`. Dans les versions récentes, `JOINDRE.TEXTE` (*TEXTJOIN*) assemble une plage avec un séparateur : `=JOINDRE.TEXTE(", ";VRAI;F2:F4)` donne « Amina Benali, Lucas Martin, Sofia Rossi ».

## Mettre en forme un nombre dans un texte : TEXTE

Assembler une date avec du texte donne une surprise : `="Vente du "&Ventes!A2` affiche « Vente du 46027 », car la date est un nombre. La fonction `TEXTE` (*TEXT*) convertit une valeur en texte selon un format :

```text
="Vente du "&TEXTE(Ventes!A2;"jj/mm/aaaa")
```

```text
Vente du 05/01/2026
```

Les codes de format dépendent de la langue d'Excel : en français, `jj` (jour), `mm` (mois), `aaaa` (année) ; en anglais, `dd`, `mm`, `yyyy`. `TEXTE(Ventes!A2;"mmmm aaaa")` donne « janvier 2026 » dans un Excel en français.

## Calculer avec les dates

Une date étant un nombre de jours, on peut l'additionner et la soustraire. Quelques fonctions indispensables, appliquées à la feuille Ventes :

| Formule | Version anglaise | Résultat |
|---|---|---|
| `=AUJOURDHUI()` | TODAY | la date du jour, mise à jour à chaque ouverture |
| `=DATE(2026;1;5)` | DATE | 05/01/2026 |
| `=ANNEE(A2)` | YEAR | 2026 |
| `=MOIS(A9)` | MONTH | 2 |
| `=JOUR(A9)` | DAY | 10 |
| `=JOURSEM(A2;2)` | WEEKDAY | 1 (lundi, avec le type 2 : lundi = 1 … dimanche = 7) |
| `=FIN.MOIS(A2;0)` | EOMONTH | 31/01/2026 (dernier jour du mois) |
| `=MOIS.DECALER(A2;3)` | EDATE | 05/04/2026 (trois mois plus tard) |
| `=A17-A2` | | 84 (jours entre la première et la dernière vente) |

> `FIN.MOIS` et `MOIS.DECALER` renvoient un numéro de série : appliquez le format **Date courte** à la cellule pour l'afficher comme une date.

Pour connaître le trimestre d'une vente, combinez `MOIS` et `ARRONDI.SUP` : `="T"&ARRONDI.SUP(MOIS(A9)/3;0)` renvoie « T1 » pour février.

## Jours ouvrés et ancienneté

`NB.JOURS.OUVRES` (*NETWORKDAYS*) compte les jours du lundi au vendredi entre deux dates, bornes comprises. Un troisième argument facultatif accepte une plage de jours fériés à exclure.

```text
=NB.JOURS.OUVRES(DATE(2026;3;1);DATE(2026;3;31))   → 22
=NB.JOURS.OUVRES(A2;A17)                            → 61
```

Pour une ancienneté en années complètes, la fonction `DATEDIF` calcule l'écart entre deux dates dans l'unité choisie (`"y"` pour les années, `"m"` pour les mois, `"d"` pour les jours). Elle n'apparaît pas dans la liste de saisie semi-automatique d'Excel, mais fonctionne :

```text
=DATEDIF(Clients!E2;DATE(2026;12;31);"y")
```

```text
2
```

Inscrite le 14/03/2024, Amina aura au 31/12/2026 deux années complètes d'ancienneté.

## À retenir

- `SUPPRESPACE` et `NOMPROPRE` sont les premiers réflexes de nettoyage ; collez ensuite **en valeurs** si nécessaire.
- `GAUCHE`, `DROITE`, `STXT` découpent un texte ; `CHERCHE` repère un séparateur ; `NBCAR` mesure la longueur.
- Les fonctions texte renvoient du **texte** : `CNUM` reconvertit en nombre.
- `&` ou `CONCAT` assemblent ; `TEXTE(valeur;format)` contrôle l'affichage d'un nombre ou d'une date dans un texte.
- Les dates se calculent : `ANNEE`, `MOIS`, `FIN.MOIS`, `MOIS.DECALER`, `NB.JOURS.OUVRES`, `DATEDIF`.

## Exercices

### Exercice 1 — Département

Écrivez la formule qui extrait le département de la référence en `D3` (« FR-69-0450 ») sous forme de nombre.

```solution-text
=CNUM(STXT(D3;4;2)) → 69
STXT renvoie le texte « 69 » (2 caractères à partir du 4e) ; CNUM le convertit en nombre.
```

### Exercice 2 — Libellé de vente

Dans la feuille Ventes, construisez pour la ligne 9 le libellé « Lucas – Stylo – 10/02/2026 ».

```solution-text
=B9&" – "&D9&" – "&TEXTE(A9;"jj/mm/aaaa")
Sans TEXTE, la date s'afficherait sous forme de nombre de série (46063).
```

### Exercice 3 — Échéances de paiement

Les factures sont payables à la fin du mois suivant la vente. Écrivez la formule de l'échéance de la vente de la ligne 2 (05/01/2026), puis celle qui compte les jours ouvrés entre la vente et l'échéance.

```solution-text
Échéance : =FIN.MOIS(A2;1) → 28/02/2026 (dernier jour du mois suivant), au format Date courte.
Jours ouvrés : =NB.JOURS.OUVRES(A2;FIN.MOIS(A2;1)) → 40
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Les tableaux croisés dynamiques
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le pouvoir du tableau croisé dynamique

Au module 2, vous avez construit un tableau par vendeur avec `NB.SI` et `SOMME.SI`. Il fallait connaître la liste des vendeurs, écrire les formules, les figer, les recopier. Un **tableau croisé dynamique** (TCD, *PivotTable* en anglais) produit ce genre de synthèse en quelques clics, sans aucune formule, et permet de changer d'angle d'analyse instantanément : par région, par produit, par mois…

Un TCD **résume** une table de données : il regroupe les lignes qui partagent une même valeur (toutes les ventes de Lucas, toutes les ventes du Sud) et calcule pour chaque groupe une somme, un nombre, une moyenne…

## Préparer les données

Un TCD n'est fiable que si la table source respecte quelques règles, déjà rencontrées au module 1 :

| Règle | Pourquoi |
|---|---|
| Une ligne d'en-têtes, un nom **unique** par colonne | chaque en-tête devient un **champ** du TCD |
| Une ligne par enregistrement (une vente) | le TCD compte et additionne les lignes |
| Aucune ligne ni colonne vide | une ligne vide coupe la plage détectée |
| Aucune cellule fusionnée, aucun sous-total dans les données | sinon les totaux sont faussés ou comptés deux fois |
| Des valeurs homogènes dans une colonne | « Sud » et « Sud » (avec une espace) formeraient deux groupes |

> Le meilleur réflexe : transformer d'abord la plage en **tableau Excel** (**Insertion > Tableau**), nommé par exemple `T_Ventes`. Le TCD s'appuie alors sur le tableau, et les ventes ajoutées plus tard seront prises en compte à la prochaine actualisation.

Rappel de la table source (feuille Ventes, colonnes utiles pour la suite) :

| Date | Vendeur | Région | Produit | Catégorie | Quantité | Montant |
|---|---|---|---|---|---|---|
| 05/01/2026 | Amina | Nord | Cahier | Papeterie | 40 | 140 |
| 08/01/2026 | Sofia | Sud | Lampe | Bureau | 6 | 210 |
| 12/01/2026 | Lucas | Nord | Chaise | Bureau | 2 | 240 |
| 15/01/2026 | Karim | Sud | Stylo | Papeterie | 150 | 180 |
| 22/01/2026 | Amina | Nord | Agenda | Papeterie | 15 | 180 |
| 29/01/2026 | Sofia | Sud | Cahier | Papeterie | 60 | 210 |
| 03/02/2026 | Karim | Sud | Chaise | Bureau | 3 | 360 |
| 10/02/2026 | Lucas | Nord | Stylo | Papeterie | 250 | 300 |
| 14/02/2026 | Amina | Nord | Lampe | Bureau | 4 | 140 |
| 19/02/2026 | Sofia | Sud | Agenda | Papeterie | 25 | 300 |
| 24/02/2026 | Lucas | Nord | Cahier | Papeterie | 80 | 280 |
| 02/03/2026 | Karim | Sud | Lampe | Bureau | 8 | 280 |
| 09/03/2026 | Amina | Nord | Chaise | Bureau | 1 | 120 |
| 16/03/2026 | Sofia | Sud | Stylo | Papeterie | 90 | 108 |
| 23/03/2026 | Karim | Sud | Agenda | Papeterie | 10 | 120 |
| 30/03/2026 | Lucas | Nord | Lampe | Bureau | 5 | 175 |

La colonne Montant contient la formule `=F2*G2` vue au module 1 : un TCD peut parfaitement s'appuyer sur des colonnes calculées.

## Insérer un TCD pas à pas

1. Cliquez sur **une cellule** du tableau des ventes.
2. Choisissez **Insertion > Tableau croisé dynamique**. Selon la version, une petite liste propose « À partir d'un tableau ou d'une plage » : choisissez-la.
3. Dans la boîte de dialogue, vérifiez la source : `T_Ventes` (ou `Ventes!$A$1:$H$17` si vous n'avez pas créé de tableau).
4. Choisissez l'emplacement : **Nouvelle feuille de calcul** (recommandé pour débuter).
5. Cliquez sur **OK**.

Une nouvelle feuille apparaît, avec à gauche une zone vide marquée du nom du TCD et, à droite, le volet **Champs de tableau croisé dynamique**. Si le volet disparaît, cliquez dans la zone du TCD : il revient (sinon, clic droit dans le TCD > **Afficher la liste des champs**).

> Excel propose aussi **Insertion > Tableaux croisés dynamiques recommandés** : quelques suggestions toutes faites. Pratique pour démarrer, mais apprenez à construire le vôtre : c'est vous qui savez quelle question vous posez.

## Les quatre zones

Le haut du volet liste les **champs** (les en-têtes de colonnes). Le bas comporte quatre zones dans lesquelles vous faites glisser les champs :

| Zone | Rôle | Exemple |
|---|---|---|
| **Lignes** | une ligne du TCD par valeur distincte | Vendeur → Amina, Karim, Lucas, Sofia |
| **Colonnes** | une colonne par valeur distincte | Région → Nord, Sud |
| **Valeurs** | le calcul effectué pour chaque case | Somme de Montant |
| **Filtres** | un filtre global au-dessus du TCD | Catégorie = Bureau |

## Premier TCD : le chiffre d'affaires par région

1. Faites glisser **Région** dans la zone **Lignes**.
2. Faites glisser **Montant** dans la zone **Valeurs**.

Le TCD affiche :

| Étiquettes de lignes | Somme de Montant |
|---|---|
| Nord | 1575 |
| Sud | 1768 |
| **Total général** | **3343** |

Excel a choisi **Somme** parce que Montant est un champ numérique. Le total général est bien le chiffre d'affaires calculé au module 2 avec `=SOMME(H2:H17)`. Ce contrôle croisé est un excellent réflexe : quand vous construisez un TCD, vérifiez que son total correspond à une somme calculée autrement.

## Changer d'angle en un geste

Retirez **Région** de la zone Lignes (faites-le glisser hors du volet ou décochez-le) et cochez **Vendeur** à la place :

| Étiquettes de lignes | Somme de Montant |
|---|---|
| Amina | 580 |
| Karim | 940 |
| Lucas | 995 |
| Sofia | 828 |
| **Total général** | **3343** |

Vous retrouvez exactement les résultats du tableau `SOMME.SI` du module 2, sans aucune formule. Les étiquettes sont triées par ordre alphabétique par défaut.

## Croiser deux dimensions

Gardez **Vendeur** en Lignes et ajoutez **Région** dans **Colonnes** :

| Somme de Montant | Nord | Sud | Total général |
|---|---|---|---|
| Amina | 580 | | 580 |
| Karim | | 940 | 940 |
| Lucas | 995 | | 995 |
| Sofia | | 828 | 828 |
| **Total général** | **1575** | **1768** | **3343** |

Le TCD « croise » les vendeurs et les régions : chaque case est la somme des ventes qui ont **à la fois** ce vendeur et cette région. Les cases vides indiquent qu'aucune vente ne correspond (chaque vendeur travaille dans une seule région). On peut afficher 0 à la place : clic droit dans le TCD > **Options du tableau croisé dynamique** > onglet **Disposition et mise en forme** > **Pour les cellules vides, afficher : 0**.

Remplacez Région par **Catégorie** en colonnes : on voit, par exemple, que Karim réalise 640 € en mobilier de bureau et 300 € en papeterie.

| Somme de Montant | Bureau | Papeterie | Total général |
|---|---|---|---|
| Amina | 260 | 320 | 580 |
| Karim | 640 | 300 | 940 |
| Lucas | 415 | 580 | 995 |
| Sofia | 210 | 618 | 828 |
| **Total général** | **1525** | **1818** | **3343** |

## Voir le détail d'un chiffre

Double-cliquez sur une case de valeurs, par exemple 640 (Karim, Bureau) : Excel crée une **nouvelle feuille** contenant les lignes source qui composent ce chiffre (la chaise du 03/02 à 360 € et la lampe du 02/03 à 280 €). C'est l'outil idéal pour comprendre ou vérifier un résultat surprenant. Cette feuille est une copie : vous pouvez la supprimer ensuite.

## À retenir

- Un TCD regroupe les lignes d'une table et calcule une synthèse par groupe, sans formule.
- Données sources : en-têtes uniques, une ligne par enregistrement, ni ligne vide, ni cellule fusionnée, ni sous-total.
- **Insertion > Tableau croisé dynamique**, de préférence à partir d'un tableau Excel.
- Quatre zones : **Lignes**, **Colonnes**, **Valeurs**, **Filtres**.
- Contrôlez le total général avec une autre méthode ; double-cliquez sur une valeur pour voir son détail.

## Exercices

### Exercice 1 — Chiffre d'affaires par produit

Construisez le TCD du chiffre d'affaires par produit. Quel produit rapporte le plus ? Lequel rapporte le moins ?

```solution-text
Lignes : Produit ; Valeurs : Somme de Montant.
Agenda 600 ; Cahier 630 ; Chaise 720 ; Lampe 805 ; Stylo 588 ; Total général 3 343.
La lampe rapporte le plus (805 €), le stylo le moins (588 €), alors que c'est le produit vendu en plus grand nombre.
```

### Exercice 2 — Quantités par produit et par région

Construisez un TCD avec Produit en lignes, Région en colonnes et la somme des quantités en valeurs. Combien de stylos ont été vendus dans le Nord ?

```solution-text
Valeurs : Somme de Quantité (glisser Quantité dans Valeurs).
Stylos : Nord 250 (Lucas, 10/02) ; Sud 150 + 90 = 240 ; total 490.
```

### Exercice 3 — Un total qui ne colle pas

Un collègue obtient un total général de 3 203 € au lieu de 3 343 €. Sa table source contient une ligne vide entre la ligne 9 et la ligne 10. Expliquez.

```solution-text
La ligne vide coupe la plage détectée par Excel : le TCD a probablement été créé sur une plage qui s'arrête avant la ligne vide, ou une partie des ventes a été ignorée.
3 343 − 3 203 = 140 : il manque exactement une vente de 140 € (la lampe d'Amina du 14/02), qui se trouve juste après la ligne vide.
Correction : supprimer la ligne vide, transformer la plage en tableau Excel, puis modifier la source du TCD (Analyse du tableau croisé dynamique > Changer la source de données) et actualiser.
```
"""

M4_L2 = r"""
## Les paramètres des champs de valeurs

Par défaut, un TCD additionne les champs numériques et **compte** les champs de texte. Pour changer le calcul, faites un **clic droit** sur une valeur du TCD > **Paramètres des champs de valeurs** (ou cliquez sur le champ dans la zone Valeurs du volet). La boîte de dialogue comporte deux onglets :

- **Synthèse des valeurs par** : Somme, Nombre, Moyenne, Max, Min, Produit…
- **Afficher les valeurs** : le même résultat exprimé en pourcentage, en cumul, en rang…

Le bouton **Format de nombre**, en bas de la boîte, applique un format (monétaire, pourcentage) à **tout le champ**, même quand le TCD change de taille. C'est préférable à une mise en forme des cellules, qui se perd lors des réorganisations.

## Somme, nombre, moyenne

Avec **Région** en lignes, ajoutez **trois fois** le champ Montant dans la zone Valeurs, puis réglez chacun :

| Région | Somme de Montant | Nombre de Montant | Moyenne de Montant |
|---|---|---|---|
| Nord | 1575 | 8 | 196,875 |
| Sud | 1768 | 8 | 221 |
| **Total général** | **3343** | **16** | **208,9375** |

- **Nombre** compte les ventes (8 de chaque côté).
- **Moyenne** donne la vente moyenne ; le total général (208,94 €) est la moyenne des 16 ventes, pas la moyenne des deux moyennes régionales.

Pensez à **renommer** les en-têtes : cliquez dans la cellule « Somme de Montant » et tapez « Chiffre d'affaires ». Le nouveau nom ne peut pas être identique au nom d'un champ (« Montant ») ; ajoutez au besoin une espace à la fin.

> Si une colonne numérique contient une seule cellule de texte (ou des cellules vides), Excel peut proposer **Nombre** au lieu de **Somme** en la plaçant dans Valeurs. Corrigez la synthèse, et surtout vérifiez la source.

## Afficher les valeurs en pourcentage

Dans **Paramètres des champs de valeurs > Afficher les valeurs**, choisissez **% du total général** :

| Région | Part du chiffre d'affaires |
|---|---|
| Nord | 47,11 % |
| Sud | 52,89 % |
| **Total général** | **100,00 %** |

Les autres options utiles :

| Option | Question à laquelle elle répond |
|---|---|
| % du total général | quelle part du total représente chaque case ? |
| % du total de la colonne | dans chaque colonne, comment se répartissent les lignes ? |
| % du total de la ligne | dans chaque ligne, comment se répartissent les colonnes ? |
| Résultat cumulé par | quel total depuis le début (de l'année, de la liste) ? |
| Rang du plus grand au plus petit | quel classement ? |

> Combinez les deux : placez Montant deux fois dans Valeurs, l'un en Somme, l'autre en % du total général. Vous lisez à la fois les euros et les parts.

## Grouper les dates par mois

Placez **Date** dans la zone Lignes. Selon votre version, Excel regroupe automatiquement les dates (il ajoute alors des champs comme Mois ou Trimestres) ou affiche une ligne par date. Pour contrôler vous-même le regroupement :

1. Faites un clic droit sur une date du TCD > **Grouper**.
2. Dans **Par**, sélectionnez **Mois** (et **Années** si vos données couvrent plusieurs années, sinon janvier 2025 et janvier 2026 seraient additionnés).
3. Cliquez sur **OK**.

Avec Montant en valeurs :

| Mois | Somme de Montant |
|---|---|
| janv | 1160 |
| févr | 1380 |
| mars | 803 |
| **Total général** | **3343** |

Le chiffre de février est identique à celui obtenu au module 2 avec `SOMME.SI.ENS` et deux critères de date : 1 380 €. Pour défaire le regroupement : clic droit > **Dissocier**.

> Le groupement fonctionne seulement si **toutes** les cellules de la colonne Date sont de vraies dates. Une seule date saisie comme du texte (alignée à gauche) et Excel refuse de grouper.

## Trier les résultats

Par défaut, les étiquettes sont triées par ordre alphabétique. Pour classer les produits du plus rentable au moins rentable : clic droit sur une valeur de la colonne « Somme de Montant » > **Trier** > **Trier du plus grand au plus petit**.

| Produit | Somme de Montant |
|---|---|
| Lampe | 805 |
| Chaise | 720 |
| Cahier | 630 |
| Agenda | 600 |
| Stylo | 588 |
| **Total général** | **3343** |

Le tri est conservé quand le TCD est actualisé.

## Actualiser : le TCD ne se met pas à jour tout seul

Contrairement aux formules, un TCD **ne se recalcule pas automatiquement** quand les données sources changent. Il travaille sur une copie mémorisée des données (le *cache*). Après toute modification de la source :

- clic droit dans le TCD > **Actualiser** ;
- ou **Analyse du tableau croisé dynamique > Actualiser** (la liste du bouton propose **Actualiser tout** pour tous les TCD du classeur) ;
- ou **Données > Actualiser tout**.

Essayez : dans la feuille Ventes, changez la quantité de la ligne 2 de 40 à 50. Le montant passe à 175, mais le TCD affiche toujours 1 575 pour le Nord. Actualisez : il affiche 1 610. Remettez ensuite 40 et actualisez à nouveau.

> Si vous ajoutez des lignes à une **plage** (et non à un tableau Excel), l'actualisation ne suffit pas : il faut aussi élargir la source par **Analyse du tableau croisé dynamique > Changer la source de données**. C'est la meilleure raison d'utiliser un tableau Excel comme source.

## Champ calculé

Un **champ calculé** ajoute au TCD un calcul fait à partir d'autres champs. Exemple : le prix moyen payé par article, par catégorie.

1. Cliquez dans le TCD (Catégorie en lignes).
2. **Analyse du tableau croisé dynamique > Champs, éléments et jeux > Champ calculé**.
3. Nom : `Prix moyen article` ; Formule : `=Montant/Quantité` (double-cliquez sur les champs de la liste pour les insérer).
4. **Ajouter**, puis **OK**.

| Catégorie | Somme de Montant | Somme de Quantité | Prix moyen article |
|---|---|---|---|
| Bureau | 1525 | 29 | 52,59 |
| Papeterie | 1818 | 720 | 2,525 |

Le champ calculé s'applique aux **sommes** : 1 525 / 29 ≈ 52,59 pour le mobilier de bureau. C'est différent de la « Moyenne de Prix unitaire » (qui vaudrait 71,43 pour Bureau), car celle-ci fait la moyenne des prix ligne par ligne sans tenir compte des quantités vendues. Choisissez le calcul qui répond à votre question.

## À retenir

- **Paramètres des champs de valeurs** : choisissez la synthèse (Somme, Nombre, Moyenne…) et le format de nombre du champ.
- **Afficher les valeurs** exprime un résultat en % du total général, de la ligne, de la colonne, en cumul ou en rang.
- Clic droit > **Grouper** regroupe des dates par mois, trimestres, années.
- Un TCD ne se met **pas** à jour seul : **Actualiser** après chaque modification des données.
- Un **champ calculé** opère sur les sommes des champs, pas ligne par ligne.

## Exercices

### Exercice 1 — Part de chaque catégorie

Construisez un TCD qui affiche, pour chaque catégorie, le chiffre d'affaires et sa part du total. Donnez les résultats.

```solution-text
Lignes : Catégorie. Valeurs : Montant (Somme) et une deuxième fois Montant, affiché en « % du total général ».
Bureau : 1 525 € soit 45,62 % ; Papeterie : 1 818 € soit 54,38 % ; total 3 343 € (100 %).
```

### Exercice 2 — Le meilleur mois de chaque vendeur

Construisez un TCD avec Vendeur en lignes, Date groupée par mois en colonnes et la somme des montants. Quel est le meilleur mois de Karim ?

```solution-text
Résultats (janv / févr / mars / total) :
Amina : 320 / 140 / 120 / 580
Karim : 180 / 360 / 400 / 940
Lucas : 240 / 580 / 175 / 995
Sofia : 420 / 300 / 108 / 828
Total : 1 160 / 1 380 / 803 / 3 343
Le meilleur mois de Karim est mars (400 € : lampes 280 € + agendas 120 €).
```

### Exercice 3 — Pourquoi rien ne bouge ?

Vous corrigez dans la source le prix d'une chaise de 120 € à 130 €. Le TCD affiche toujours le même chiffre d'affaires. Que faites-vous ?

```solution-text
Le TCD travaille sur une copie mémorisée des données : il faut l'actualiser (clic droit > Actualiser, ou Données > Actualiser tout).
Si le montant est calculé par une formule (=F*G), la colonne Montant de la source est déjà à jour ; seul le TCD doit être actualisé.
```
"""

M4_L3 = r"""
## Filtrer un TCD

Un TCD répond à une question ; les filtres permettent de la préciser (« et si l'on ne regardait que le mobilier ? »). Il existe trois façons de filtrer.

### La zone Filtres

Faites glisser **Catégorie** dans la zone **Filtres** du volet. Une liste déroulante apparaît **au-dessus** du TCD. Choisissez **Bureau** : tout le TCD ne prend plus en compte que les ventes de mobilier. Avec Région en lignes et la somme des montants :

| Région | Somme de Montant |
|---|---|
| Nord | 675 |
| Sud | 850 |
| **Total général** | **1525** |

On retrouve dans le Sud les 850 € calculés au module 2 avec `SOMME.SI.ENS` (région Sud et catégorie Bureau). Cochez **Sélectionner plusieurs éléments** dans la liste pour combiner plusieurs valeurs.

### Les flèches des étiquettes

La flèche à côté de **Étiquettes de lignes** propose les mêmes cases à cocher, plus des filtres avancés : **Filtres s'appliquant aux étiquettes** (contient, commence par…) et **Filtres s'appliquant aux valeurs**, dont **10 premiers** qui permet d'afficher, par exemple, les 3 meilleurs produits.

### Les segments

Un **segment** (*slicer*) est un panneau de boutons qui filtre le TCD d'un clic, beaucoup plus visible qu'une liste déroulante.

1. Cliquez dans le TCD.
2. **Analyse du tableau croisé dynamique > Insérer un segment**.
3. Cochez **Région** et **Vendeur**, puis **OK**.

Deux panneaux apparaissent. Cliquez sur **Sud** : le TCD se filtre. Pour sélectionner plusieurs boutons, activez le bouton **Sélection multiple** du segment (ou maintenez **Ctrl**). L'icône d'entonnoir barrée, en haut à droite du segment, efface le filtre.

Les boutons d'un segment qui n'ont plus de données correspondantes s'affichent grisés : avec **Sud** sélectionné dans le segment Région, Amina et Lucas sont grisés dans le segment Vendeur. On voit ainsi d'un coup d'œil ce qui reste disponible.

> Un segment peut piloter **plusieurs TCD** construits sur la même source : clic droit sur le segment > **Connexions de rapport** et cochez les TCD concernés. C'est la base d'un tableau de bord interactif (module 5).

### La chronologie

Pour un champ de dates, **Analyse du tableau croisé dynamique > Insérer une chronologie** affiche une frise de mois sur laquelle on sélectionne une période en faisant glisser la souris. On peut basculer l'échelle entre années, trimestres, mois et jours.

## Disposition et présentation

L'onglet **Création** (des outils de TCD) contrôle l'apparence :

| Commande | Effet |
|---|---|
| **Disposition du rapport > Afficher sous forme tabulaire** | une colonne par champ de lignes, avec son vrai nom d'en-tête (au lieu de « Étiquettes de lignes ») |
| **Disposition du rapport > Répéter toutes les étiquettes d'éléments** | répète la valeur du premier champ sur chaque ligne, pratique pour réutiliser le TCD |
| **Sous-totaux** | afficher ou masquer les sous-totaux par groupe |
| **Totaux généraux** | afficher ou masquer les totaux de lignes et de colonnes |
| **Styles de tableau croisé dynamique** | couleurs et lignes à bandes |

Avec deux champs en lignes (Région puis Vendeur), la forme tabulaire donne :

| Région | Vendeur | Somme de Montant |
|---|---|---|
| Nord | Amina | 580 |
| | Lucas | 995 |
| **Total Nord** | | **1575** |
| Sud | Karim | 940 |
| | Sofia | 828 |
| **Total Sud** | | **1768** |
| **Total général** | | **3343** |

L'ordre des champs dans la zone Lignes compte : Région puis Vendeur regroupe les vendeurs par région ; Vendeur puis Région ferait l'inverse. Les boutons **−** et **+** à côté des régions réduisent ou développent un groupe.

## Lire un TCD pour en tirer des conclusions

Un TCD n'est pas une fin en soi : il sert à répondre à des questions. Reprenons les tableaux construits jusqu'ici.

| Question | TCD | Constat |
|---|---|---|
| Quelle région vend le plus ? | Région × Somme | Sud : 1 768 € (52,89 %) contre 1 575 € pour le Nord |
| Les ventes du Sud sont-elles plus grosses ? | Région × Moyenne | Oui : 221 € en moyenne contre 196,88 € dans le Nord, pour le même nombre de ventes (8) |
| Comment évolue l'activité ? | Mois × Somme | Hausse en février (1 380 €), baisse nette en mars (803 €) |
| Quel produit rapporte le plus ? | Produit × Somme triée | Lampe (805 €), devant la chaise (720 €) |
| Qui vend du mobilier ? | Vendeur × Catégorie | Karim (640 €) ; Sofia surtout de la papeterie (618 € sur 828 €) |

Une analyse rigoureuse se méfie des conclusions hâtives : avec 16 ventes sur un trimestre, la baisse de mars peut tenir à une ou deux commandes. Un TCD décrit les données ; il n'explique pas les causes.

## Utiliser un résultat de TCD dans une formule

Si, dans une cellule hors du TCD, vous tapez `=` puis cliquez sur une valeur du TCD, Excel n'écrit pas une simple référence comme `B5` mais une formule `LIREDONNEESTABCROISDYNAMIQUE` (*GETPIVOTDATA*) :

```text
=LIREDONNEESTABCROISDYNAMIQUE("Montant";$A$3;"Région";"Sud")
```

Elle désigne la valeur par son **sens** (« le montant de la région Sud ») et non par sa position. Elle reste donc juste si le TCD est trié ou réorganisé, alors qu'une référence `B5` pointerait vers une autre case. Si vous préférez une référence simple, désactivez l'option : **Analyse du tableau croisé dynamique > Options** (liste du bouton) > décochez **Générer GetPivotData**.

## Les pièges courants

| Symptôme | Cause probable | Remède |
|---|---|---|
| Les chiffres ne changent pas après une correction | le TCD n'a pas été actualisé | Actualiser |
| Les nouvelles ventes n'apparaissent pas | la source est une plage fixe | tableau Excel, ou Changer la source de données |
| « Nombre de Montant » au lieu de « Somme » | une cellule de texte ou vide dans la colonne | corriger la source, puis la synthèse |
| Deux lignes « Sud » | une espace ou une faute dans la source | SUPPRESPACE, validation des données |
| Grouper par mois est impossible | une date est stockée comme du texte | corriger les dates de la source |
| Totaux doublés | des lignes de sous-total dans la source | supprimer les sous-totaux de la table |

## À retenir

- Trois façons de filtrer : la zone **Filtres**, les **flèches** d'étiquettes (dont 10 premiers) et les **segments** ; la **chronologie** filtre les dates.
- Un segment peut piloter plusieurs TCD grâce aux **Connexions de rapport**.
- L'onglet **Création** règle la disposition (forme tabulaire), les sous-totaux et les totaux généraux.
- `LIREDONNEESTABCROISDYNAMIQUE` lit une valeur du TCD par son sens, même après réorganisation.
- Un TCD décrit des données : vérifiez la source, actualisez, et gardez un regard critique sur les conclusions.

## Exercices

### Exercice 1 — Les trois meilleurs produits du Sud

Avec un TCD (Produit en lignes, somme des montants), affichez uniquement les trois produits qui rapportent le plus dans la région Sud. Décrivez la manipulation et le résultat.

```solution-text
1. Région dans la zone Filtres (ou un segment Région) : choisir Sud.
2. Flèche des étiquettes de lignes > Filtres s'appliquant aux valeurs > 10 premiers : afficher les 3 premiers éléments selon Somme de Montant.
Ventes du Sud par produit : Lampe 490 (210 + 280), Agenda 420 (300 + 120), Chaise 360, Stylo 288 (180 + 108), Cahier 210.
Résultat : Lampe 490, Agenda 420, Chaise 360 ; total affiché 1 270.
```

### Exercice 2 — Lire un tableau

Le TCD Vendeur × Région affiche 580 pour Amina et 995 pour Lucas, chacun avec 4 ventes. Que valent leurs ventes moyennes ? Quelle conclusion peut-on prudemment en tirer ?

```solution-text
Amina : 580 / 4 = 145 € ; Lucas : 995 / 4 = 248,75 €.
Avec le même nombre de ventes, Lucas réalise des ventes nettement plus importantes. Prudence toutefois : 4 ventes chacun, c'est peu, et la nature des produits vendus (stylos en gros volume, chaises) pèse beaucoup sur le résultat.
```

### Exercice 3 — Une référence qui se trompe

Un collègue a écrit `=B5` pour récupérer le chiffre d'affaires du Sud depuis un TCD. Après un tri du TCD par montant décroissant, la cellule affiche le chiffre du Nord. Expliquez et proposez une solution.

```solution-text
B5 désigne une position. Le tri a placé le Sud en première ligne : la case B5 contient désormais la valeur du Nord.
Solution : utiliser LIREDONNEESTABCROISDYNAMIQUE, qui désigne la valeur par son sens :
=LIREDONNEESTABCROISDYNAMIQUE("Montant";$A$3;"Région";"Sud")
(Excel l'écrit automatiquement si l'on clique sur la valeur du TCD pendant la saisie de la formule.)
On peut aussi calculer directement avec =SOMME.SI(Ventes!C2:C17;"Sud";Ventes!H2:H17).
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Graphiques et tableau de bord
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Un graphique répond à une question

Un tableau de chiffres demande un effort de lecture ; un bon graphique fait apparaître une tendance, un écart ou une proportion en un coup d'œil. Mais un graphique mal choisi peut aussi **brouiller** le message, voire induire en erreur.

Avant d'insérer quoi que ce soit, formulez la question à laquelle le graphique doit répondre :

| Question | Type de comparaison | Graphique adapté |
|---|---|---|
| Quel produit rapporte le plus ? | comparer des catégories | histogramme ou barres |
| Comment évolue le chiffre d'affaires ? | évolution dans le temps | courbes (ou histogramme si peu de périodes) |
| Quelle part représente chaque région ? | parts d'un tout | secteurs ou anneau (peu de parts), barres empilées à 100 % |
| Le prix influence-t-il la quantité vendue ? | relation entre deux mesures | nuage de points |
| Montant et nombre de ventes sur la même période ? | deux mesures d'échelles différentes | graphique combiné |

Les noms utilisés ici sont ceux de l'Excel français : un **histogramme** désigne des colonnes verticales (*column chart* en anglais), à ne pas confondre avec l'histogramme statistique, qui représente une distribution. Les **barres** sont horizontales (*bar chart*).

## Comparer des catégories : histogramme et barres

Pour comparer le chiffre d'affaires des cinq produits, on utilise des rectangles dont la **longueur** est proportionnelle à la valeur : l'œil compare très bien des longueurs alignées sur une même base.

| Produit | Chiffre d'affaires |
|---|---|
| Lampe | 805 |
| Chaise | 720 |
| Cahier | 630 |
| Agenda | 600 |
| Stylo | 588 |

Bonnes pratiques :

- **Triez** les catégories (du plus grand au plus petit) quand leur ordre n'a pas de signification propre : le classement saute aux yeux.
- Préférez les **barres horizontales** quand les libellés sont longs (noms de clients, intitulés de formation) : ils se lisent sans être inclinés.
- L'axe des valeurs doit **commencer à zéro**. Avec un axe qui démarre à 550, la barre de la lampe (805) paraîtrait plus de six fois plus longue que celle du stylo (588), alors que l'écart réel est d'environ 37 %.

> Un écart réel se calcule : (805 − 588) / 588 ≈ 0,37, soit 37 %. Si votre graphique donne une impression très différente, l'axe est probablement tronqué.

## Montrer une évolution : courbes

Le temps se lit de gauche à droite. Pour suivre une grandeur sur de nombreuses périodes (12 mois, 52 semaines), la **courbe** est le meilleur choix : elle met en évidence la tendance, les pics et les creux.

| Mois | Chiffre d'affaires |
|---|---|
| Janvier | 1160 |
| Février | 1380 |
| Mars | 803 |

Avec seulement trois mois, un **histogramme** est tout aussi lisible, et plus honnête : relier trois points par une ligne suggère une continuité qu'on ne connaît pas. Une courbe devient vraiment utile à partir d'une demi-douzaine de périodes.

Pour comparer l'évolution de deux séries (Nord et Sud), tracez **deux courbes** sur le même graphique, avec une légende ou, mieux, des étiquettes au bout de chaque ligne.

## Montrer des parts : secteurs, avec modération

Le graphique en **secteurs** (*pie chart*, le « camembert ») montre la répartition d'un total. Il ne fonctionne bien que dans des conditions précises :

- les parts forment **un tout** (100 %) ;
- il y a **peu de parts** (deux à cinq) ;
- les écarts sont assez marqués.

Le partage Nord (47,11 %) / Sud (52,89 %) s'y prête. En revanche, les cinq produits (de 17,59 % à 24,08 % du chiffre d'affaires) donneraient des parts presque identiques, impossibles à classer à l'œil : les barres triées sont bien plus efficaces. L'œil compare mal des angles et des surfaces.

> Évitez les secteurs en 3D : la perspective agrandit les parts situées au premier plan et fausse la lecture. Plus généralement, la 3D n'apporte aucune information dans un graphique d'entreprise.

## Montrer une relation : nuage de points

Le **nuage de points** (*scatter chart*) place chaque observation selon deux mesures numériques : une sur l'axe horizontal, l'autre sur l'axe vertical. Avec le prix unitaire en abscisse et la quantité vendue en ordonnée, les ventes de stylos (1,20 €, de 90 à 250 articles) se situent en haut à gauche et celles de chaises (120 €, 1 à 3 articles) en bas à droite : plus le prix est élevé, plus les quantités par vente sont faibles.

Le nuage de points montre une **association**, pas une cause : il ne dit pas *pourquoi* les quantités varient.

## Deux mesures : le graphique combiné

Quand on veut montrer deux mesures d'échelles différentes (un chiffre d'affaires en centaines d'euros et un nombre de ventes de 4 à 6), un **graphique combiné** associe par exemple un histogramme et une courbe tracée sur un **axe secondaire**, à droite. À manier avec précaution : deux axes différents rendent la lecture plus difficile, et le lecteur peut croire que les deux séries sont comparables. Indiquez clairement l'unité de chaque axe.

## Les règles d'un graphique lisible

1. **Un message par graphique.** Si vous avez deux idées, faites deux graphiques.
2. **Un titre qui dit ce qu'il faut voir** : « Février, meilleur mois du trimestre » plutôt que « CA par mois ».
3. **Peu d'encre inutile** : supprimez le quadrillage superflu, les bordures, les effets d'ombre et de relief.
4. **Des couleurs qui ont un sens** : une couleur neutre pour toutes les barres, et une couleur vive pour la seule barre à mettre en valeur. Évitez d'opposer uniquement rouge et vert, que certaines personnes distinguent mal.
5. **Des étiquettes de données** plutôt qu'un axe chargé, quand il y a peu de valeurs.
6. **Les unités** indiquées (€, %, nombre d'articles).

## À retenir

- Partez de la **question** : comparer, suivre une évolution, montrer des parts ou une relation.
- Catégories → **histogramme** ou **barres** (triées, axe à zéro) ; évolution → **courbes** ; parts d'un tout → **secteurs** seulement avec peu de parts ; relation → **nuage de points**.
- L'axe des valeurs d'un histogramme ou de barres commence à **zéro**.
- Pas de 3D, un message par graphique, un titre qui énonce le constat.
- Une couleur d'accentuation pour l'élément important, du gris pour le reste.

## Exercices

### Exercice 1 — Quel graphique ?

Pour chaque question, proposez un type de graphique : a) le chiffre d'affaires des quatre vendeurs ; b) le chiffre d'affaires mensuel sur deux ans ; c) la répartition du chiffre d'affaires entre Bureau et Papeterie ; d) la relation entre la quantité et le montant de chaque vente.

```solution-text
a) Histogramme ou barres, triés du plus grand au plus petit (comparaison de catégories).
b) Courbe : 24 périodes, l'évolution dans le temps est le message.
c) Secteurs (ou anneau) : deux parts d'un même tout (45,62 % / 54,38 %). Une barre empilée à 100 % convient aussi.
d) Nuage de points : deux mesures numériques par vente.
```

### Exercice 2 — Un graphique trompeur

Un histogramme du chiffre d'affaires par région a un axe vertical qui commence à 1 500. La barre du Sud (1 768) paraît plus de trois fois plus haute que celle du Nord (1 575). Quel est l'écart réel ? Que faut-il corriger ?

```solution-text
Au-dessus de 1 500, les barres mesurent 268 (Sud) et 75 (Nord) : la barre du Sud paraît environ 3,6 fois plus haute.
Écart réel : (1 768 − 1 575) / 1 575 ≈ 0,12, soit environ 12 % de plus pour le Sud.
Correction : faire commencer l'axe vertical à 0 (double-clic sur l'axe > Options d'axe > Minimum : 0, ou bouton Réinitialiser pour revenir au mode automatique).
```

### Exercice 3 — Améliorer un titre

Proposez un titre informatif pour l'histogramme des cinq produits triés (Lampe 805, Chaise 720, Cahier 630, Agenda 600, Stylo 588).

```solution-text
Exemples : « La lampe, premier produit du trimestre (805 €) » ou « Le mobilier de bureau en tête : lampe et chaise ».
Le titre énonce le constat que le lecteur doit retenir, au lieu de décrire seulement le contenu (« CA par produit »).
```
"""

M5_L2 = r"""
## Préparer les données du graphique

Un graphique Excel s'appuie sur une plage de cellules : une colonne (ou ligne) d'**étiquettes** et une ou plusieurs colonnes de **valeurs** (les **séries**). Le plus simple est de partir d'un petit tableau de synthèse, obtenu avec `SOMME.SI` ou avec un TCD. Dans une nouvelle feuille **Graphiques**, préparez :

| | A | B |
|---|---|---|
| **1** | Produit | Chiffre d'affaires |
| **2** | Lampe | 805 |
| **3** | Chaise | 720 |
| **4** | Cahier | 630 |
| **5** | Agenda | 600 |
| **6** | Stylo | 588 |

Les valeurs sont calculées, par exemple en `B2` : `=SOMME.SI(Ventes!$D$2:$D$17;A2;Ventes!$H$2:$H$17)`, recopiée vers le bas. Les produits sont déjà triés du plus grand au plus petit.

## Insérer un histogramme pas à pas

1. Sélectionnez `A1:B6` (étiquettes et valeurs, en-têtes compris).
2. Choisissez **Insertion > Insérer un histogramme ou un graphique à barres > Histogramme groupé** (première icône du groupe Graphiques). Vous pouvez aussi passer par **Insertion > Graphiques recommandés**.
3. Le graphique apparaît au milieu de la feuille. Faites-le glisser par sa bordure pour le déplacer, et utilisez les poignées des coins pour le redimensionner.

Tant que le graphique est sélectionné, deux onglets contextuels apparaissent dans le ruban : **Création de graphique** et **Format**. Trois boutons s'affichent aussi à droite du graphique : **Éléments de graphique** (le signe +), **Styles du graphique** (le pinceau) et **Filtres du graphique** (l'entonnoir).

> Le graphique reste lié aux cellules : si un chiffre de la plage change, le graphique se met à jour aussitôt.

## Soigner le graphique

Reprenez les règles de la leçon précédente, une par une.

1. **Titre** : cliquez sur le titre (« Chiffre d'affaires ») et remplacez-le par un constat : « La lampe, premier produit du trimestre ».
2. **Étiquettes de données** : bouton **+** > cochez **Étiquettes de données**. Chaque colonne affiche sa valeur.
3. **Quadrillage** : avec des étiquettes, le quadrillage et même l'axe vertical deviennent inutiles ; dans le bouton **+**, décochez **Quadrillage** (et éventuellement **Axes > Vertical principal**).
4. **Couleur d'accentuation** : cliquez une fois sur une colonne (toute la série est sélectionnée), puis une seconde fois sur la colonne de la lampe (elle seule est sélectionnée). **Format > Remplissage de forme** : choisissez une couleur vive. Sélectionnez ensuite les autres colonnes et donnez-leur un gris.
5. **Légende** : avec une seule série, elle répète le titre ; supprimez-la (sélectionnez-la et appuyez sur **Suppr**).

Pour modifier n'importe quel élément en détail, double-cliquez dessus : le volet **Format** s'ouvre à droite, avec toutes ses options (remplissage, bordure, échelle de l'axe…).

## Les commandes de l'onglet Création de graphique

| Commande | Usage |
|---|---|
| **Modifier le type de graphique** | passer d'un histogramme à des barres, une courbe… sans tout refaire |
| **Sélectionner des données** | ajouter ou retirer une série, modifier la plage |
| **Intervertir les lignes/colonnes** | échanger ce qui est en abscisse et ce qui forme les séries |
| **Ajouter un élément graphique** | titres des axes, étiquettes, légende, courbe de tendance |
| **Déplacer le graphique** | le placer dans une autre feuille ou dans sa propre feuille graphique |

## Une courbe à deux séries

Préparez le tableau des ventes mensuelles par région (en `D1:F4` de la feuille Graphiques) :

| Mois | Nord | Sud |
|---|---|---|
| Janvier | 560 | 600 |
| Février | 720 | 660 |
| Mars | 295 | 508 |

Sélectionnez-le, puis **Insertion > Insérer un graphique en courbes ou en aires > Courbes avec marques**. Excel trace une courbe par colonne : Nord et Sud. Si les mois se retrouvent en légende au lieu d'être en abscisse, utilisez **Intervertir les lignes/colonnes**.

On lit que le Nord a dépassé le Sud en février (720 contre 660), puis que les deux régions ont reculé en mars, le Nord plus nettement (295).

## Les graphiques croisés dynamiques

Un graphique peut s'appuyer directement sur un TCD : c'est un **graphique croisé dynamique**. Cliquez dans un TCD, puis **Analyse du tableau croisé dynamique > Graphique croisé dynamique**, et choisissez un type.

- Le graphique suit le TCD : changez un champ, filtrez, actualisez, et le graphique s'adapte.
- Il affiche des **boutons de champ** (Somme de Montant, Région…) qui permettent de filtrer depuis le graphique. Pour un rendu épuré, masquez-les : clic droit sur un bouton > **Masquer tous les boutons de champ sur le graphique**.
- Les segments connectés au TCD filtrent aussi le graphique.

## Les sparklines : un mini-graphique par ligne

Un **graphique sparkline** est un minuscule graphique logé **dans une cellule**. Il montre la tendance d'une ligne de chiffres, à côté des chiffres eux-mêmes. Préparez le tableau Vendeur × Mois en `H1:K5` :

| Vendeur | Janv | Févr | Mars |
|---|---|---|---|
| Amina | 320 | 140 | 120 |
| Karim | 180 | 360 | 400 |
| Lucas | 240 | 580 | 175 |
| Sofia | 420 | 300 | 108 |

1. Sélectionnez les cellules de destination `L2:L5`.
2. **Insertion > Graphiques sparkline > Courbe**.
3. Dans **Plage de données**, sélectionnez `I2:K5` ; vérifiez la **Plage d'emplacements** (`L2:L5`) ; **OK**.
4. Dans l'onglet contextuel **Sparkline**, cochez **Point haut** et **Point bas** pour marquer les extrêmes.

D'un coup d'œil : Karim est le seul en progression continue, Amina et Sofia reculent chaque mois, Lucas culmine en février.

> Par défaut, chaque sparkline a sa propre échelle verticale : une petite variation peut sembler aussi forte qu'une grande. Pour comparer les vendeurs entre eux, utilisez **Sparkline > Axe > Même valeur pour tous les graphiques sparkline** (minimum et maximum).

## La mise en forme conditionnelle

La **mise en forme conditionnelle** colore des cellules selon leur valeur. Elle transforme un tableau en graphique discret.

Dans la feuille Ventes, sélectionnez `H2:H17`, puis **Accueil > Mise en forme conditionnelle** :

| Commande | Effet |
|---|---|
| **Barres de données** | une barre proportionnelle à la valeur dans chaque cellule |
| **Nuances de couleurs** | un dégradé du plus petit au plus grand |
| **Jeux d'icônes** | flèches ou pastilles selon des seuils |
| **Règles de mise en surbrillance des cellules > Supérieur à…** | colorer les cellules au-dessus d'un seuil |
| **Règles des valeurs plus/moins élevées > 10 valeurs les plus élevées…** | mettre en valeur un classement (le nombre est réglable) |

Pour colorer **toute la ligne** des ventes d'au moins 300 € :

1. Sélectionnez `A2:H17`.
2. **Mise en forme conditionnelle > Nouvelle règle > Utiliser une formule pour déterminer pour quelles cellules le format sera appliqué**.
3. Formule : `=$H2>=300` ; bouton **Format** : choisissez un remplissage clair ; **OK**.

Trois lignes sont mises en valeur (360, 300 et 300). Le `$` devant `H` fige la colonne : chaque cellule de la ligne regarde le montant de **sa** ligne. La formule est écrite pour la première ligne de la sélection (ligne 2) et Excel l'adapte aux autres.

Pour modifier ou supprimer une règle : **Mise en forme conditionnelle > Gérer les règles**.

> Avec modération : trois styles de mise en forme conditionnelle sur un même tableau, et plus rien ne ressort. Choisissez la règle qui sert votre message.

## À retenir

- Sélectionnez étiquettes et valeurs, puis **Insertion > (type de graphique)** ; les onglets **Création de graphique** et **Format** apparaissent.
- Le bouton **+** ajoute ou retire titres, étiquettes, quadrillage et légende ; un double-clic ouvre le volet **Format**.
- **Intervertir les lignes/colonnes** corrige un graphique dont les séries sont inversées.
- Un **graphique croisé dynamique** suit son TCD et ses segments ; les **sparklines** montrent une tendance dans une cellule.
- La **mise en forme conditionnelle** colore selon la valeur ; une règle par formule (`=$H2>=300`) colore des lignes entières.

## Exercices

### Exercice 1 — Le graphique des régions

Décrivez les étapes pour créer un graphique en secteurs de la répartition du chiffre d'affaires entre Nord et Sud, avec les pourcentages affichés.

```solution-text
1. Préparer le tableau : Région / Chiffre d'affaires ; Nord 1 575 ; Sud 1 768 (avec SOMME.SI ou un TCD).
2. Sélectionner les deux colonnes, puis Insertion > Insérer un graphique en secteurs ou en anneau > Secteurs.
3. Bouton + > Étiquettes de données > Autres options : cocher Pourcentage (et Nom de catégorie), décocher Valeur.
4. Titre : « Le Sud réalise 53 % du chiffre d'affaires ». Les étiquettes affichent environ 47 % et 53 %.
```

### Exercice 2 — Mise en forme conditionnelle

Dans la feuille Ventes, vous voulez colorer en orange clair les cellules de la colonne Quantité (`F2:F17`) supérieures à 100. Décrivez la manipulation et dites combien de cellules sont colorées.

```solution-text
Sélectionner F2:F17, puis Accueil > Mise en forme conditionnelle > Règles de mise en surbrillance des cellules > Supérieur à…
Saisir 100, choisir un format personnalisé (remplissage orange clair), OK.
Deux cellules sont colorées : 150 (ligne 5) et 250 (ligne 9). Les quantités 80 et 90 restent inférieures à 100.
```

### Exercice 3 — Graphique qui ne se met pas à jour

Votre graphique croisé dynamique n'affiche pas une vente que vous venez d'ajouter en bas du tableau Excel `T_Ventes`. Que faut-il faire ?

```solution-text
Le graphique croisé dynamique dépend du TCD, qui travaille sur une copie mémorisée des données. Il faut actualiser le TCD (clic droit > Actualiser, ou Données > Actualiser tout).
Comme la source est un tableau Excel, la nouvelle ligne est incluse automatiquement : l'actualisation suffit.
```
"""

M5_L3 = r"""
## L'objectif

Vous allez assembler sur une seule feuille un **tableau de bord** des ventes du premier trimestre : quelques indicateurs clés, deux tableaux croisés dynamiques, deux graphiques et des segments qui pilotent l'ensemble. Ce mini-projet mobilise toute la formation : formules, recherche, tableaux croisés dynamiques et graphiques.

Le destinataire est la directrice commerciale de la papeterie. Elle veut savoir en moins d'une minute : combien a-t-on vendu, qui vend le plus, quels produits rapportent, comment évolue l'activité.

Le classeur de départ contient les feuilles construites pendant la formation : **Ventes** (A1:H17, avec la colonne Montant), **Produits** et **Commissions**.

## Étape 1 — Fiabiliser la source

1. Supprimez les colonnes d'essai ajoutées à droite des données pendant les leçons (montant TTC, stock, commission, synthèses…) : seules les colonnes A à H restent. Vérifiez ensuite la feuille Ventes : 16 lignes de données, aucune ligne vide, des dates reconnues (alignées à droite), des noms sans espace superflue.
2. Cliquez dans les données, puis **Insertion > Tableau**, cochez **Mon tableau comporte des en-têtes**.
3. Dans **Création de tableau**, nommez-le `T_Ventes`.
4. Ajoutez deux colonnes calculées à droite du tableau (le tableau s'étend tout seul et recopie la formule) :
   - **Commission** : `=[@Montant]*RECHERCHEV([@Montant];Commissions!$A$2:$B$5;2;VRAI)` ;
   - **Objectif** : `=SI([@Montant]>=200;"Atteint";"À relancer")`.

Contrôle : la somme de la colonne Commission vaut 76,7 € et 8 ventes sont « Atteint ».

> Une colonne calculée dans un tableau utilise la même formule sur toutes les lignes. Si vous modifiez la formule d'une cellule, Excel propose de l'appliquer à toute la colonne : acceptez, une colonne avec des formules différentes est une source d'erreurs.

## Étape 2 — Les indicateurs clés

Créez une feuille **Tableau de bord**. En haut à gauche, construisez le bloc d'indicateurs. Les formules ci-dessous utilisent les plages de la feuille Ventes ; avec le tableau, vous pouvez écrire de façon équivalente `=SOMME(T_Ventes[Montant])`.

| Indicateur | Formule | Résultat |
|---|---|---|
| Chiffre d'affaires | `=SOMME(Ventes!H2:H17)` | 3 343 € |
| Nombre de ventes | `=NBVAL(Ventes!B2:B17)` | 16 |
| Vente moyenne | `=ARRONDI(MOYENNE(Ventes!H2:H17);2)` | 208,94 € |
| Part de la papeterie | `=SOMME.SI(Ventes!E2:E17;"Papeterie";Ventes!H2:H17)/SOMME(Ventes!H2:H17)` | 54,38 % |
| Ventes ≥ 200 € | `=NB.SI(Ventes!H2:H17;">=200")` | 8 |
| Commissions | `=SOMME(Ventes!I2:I17)` | 76,7 € |

La colonne Commission, ajoutée juste après Montant, occupe la colonne I de la feuille Ventes (et Objectif la colonne J). Appliquez les formats **Monétaire** et **Pourcentage** (2 décimales) aux résultats.

Présentation : une grande taille de police pour les valeurs, une petite pour les libellés, pas de bordures inutiles.

## Étape 3 — Le meilleur vendeur, par formule

Sous les indicateurs, construisez le petit tableau par vendeur (en `A10:B14`) avec `SOMME.SI`, comme au module 2 :

| Vendeur | Chiffre d'affaires |
|---|---|
| Amina | 580 |
| Karim | 940 |
| Lucas | 995 |
| Sofia | 828 |

Puis affichez automatiquement le nom du meilleur vendeur :

```text
=INDEX(A11:A14;EQUIV(MAX(B11:B14);B11:B14;0))
```

```text
Lucas
```

`MAX` trouve le plus grand chiffre d'affaires (995), `EQUIV` sa position (3) et `INDEX` le nom à cette position. Avec une version récente, `=RECHERCHEX(MAX(B11:B14);B11:B14;A11:A14)` donne le même résultat. Un indicateur de libellé complète bien le bloc : `="Meilleur vendeur : "&INDEX(A11:A14;EQUIV(MAX(B11:B14);B11:B14;0))`.

## Étape 4 — Deux tableaux croisés dynamiques

Créez les deux TCD à partir de `T_Ventes`, dans une feuille de travail nommée **TCD** (le tableau de bord n'affichera que les graphiques et les indicateurs).

**TCD 1 — Évolution mensuelle** : Date en Lignes, groupée par **Mois** ; Région en Colonnes ; Somme de Montant en Valeurs.

| Mois | Nord | Sud | Total général |
|---|---|---|---|
| janv | 560 | 600 | 1160 |
| févr | 720 | 660 | 1380 |
| mars | 295 | 508 | 803 |
| **Total général** | **1575** | **1768** | **3343** |

**TCD 2 — Produits** : Produit en Lignes ; Somme de Montant en Valeurs, triée du plus grand au plus petit.

| Produit | Somme de Montant |
|---|---|
| Lampe | 805 |
| Chaise | 720 |
| Cahier | 630 |
| Agenda | 600 |
| Stylo | 588 |
| **Total général** | **3343** |

Contrôle : les deux totaux généraux valent 3 343, comme l'indicateur Chiffre d'affaires.

## Étape 5 — Deux graphiques croisés dynamiques

1. Cliquez dans le TCD 1, puis **Analyse du tableau croisé dynamique > Graphique croisé dynamique > Histogramme groupé**. Titre : « Février, meilleur mois du trimestre ».
2. Cliquez dans le TCD 2, puis **Graphique croisé dynamique > Barres groupées**. Titre : « Lampe et chaise en tête ». Avec des barres, Excel affiche la première catégorie en bas ; pour garder la lampe en haut, double-cliquez sur l'axe des catégories et cochez **Abscisses en ordre inverse**.
3. Pour chacun : supprimez la légende inutile (graphique 2), ajoutez les étiquettes de données, retirez le quadrillage, masquez les boutons de champ (clic droit sur un bouton > **Masquer tous les boutons de champ sur le graphique**).
4. Coupez chaque graphique (**Ctrl+X**) et collez-le (**Ctrl+V**) dans la feuille Tableau de bord, à droite des indicateurs. Il reste lié à son TCD.

## Étape 6 — Les segments

1. Cliquez dans le TCD 1, puis **Analyse du tableau croisé dynamique > Insérer un segment** : cochez **Vendeur** et **Catégorie**.
2. Clic droit sur chaque segment > **Connexions de rapport** : cochez les **deux** TCD.
3. Coupez les segments et collez-les dans le tableau de bord, au-dessus des graphiques.

Testez : cliquez sur **Bureau** dans le segment Catégorie. Les deux graphiques se mettent à jour ; le graphique des produits n'affiche plus que la lampe (805) et la chaise (720), et le graphique mensuel montre le mobilier par région.

> Les indicateurs calculés par formules (étape 2) ne réagissent **pas** aux segments : ils portent sur toutes les ventes. Indiquez-le dans un sous-titre (« Indicateurs : tout le trimestre ») pour éviter toute confusion, ou remplacez-les par des valeurs tirées d'un TCD filtré par les mêmes segments.

## Étape 7 — Finitions et contrôle

- Dans la feuille Ventes, ajoutez une **mise en forme conditionnelle** (barres de données sur la colonne Montant) pour les personnes qui consulteront le détail.
- Dans le tableau de bord : masquez le quadrillage (**Affichage** > décochez **Quadrillage**), alignez les blocs, ajoutez un titre et la période couverte (« Ventes du 1er trimestre 2026 »).
- Ajoutez une vente fictive à la fin de `T_Ventes`, puis **Données > Actualiser tout** : vérifiez que les indicateurs, les TCD et les graphiques en tiennent compte. Supprimez ensuite cette vente et actualisez à nouveau.

Liste de contrôle finale :

| Vérification | Attendu |
|---|---|
| Total des TCD = indicateur Chiffre d'affaires | 3 343 |
| Somme des chiffres d'affaires par vendeur | 3 343 |
| Nombre de ventes | 16 |
| Meilleur vendeur | Lucas (995 €) |
| Meilleur mois | février (1 380 €) |
| Graphiques : axe à zéro, titre informatif, pas de 3D | oui |
| Les segments filtrent les deux graphiques | oui |

## Étape 8 — Rédiger le message

Un tableau de bord s'accompagne de trois ou quatre phrases de synthèse, que vous pouvez placer dans une zone de texte (**Insertion > Zone de texte**). Exemple :

```solution-text
Premier trimestre 2026 : 3 343 € de chiffre d'affaires pour 16 ventes (208,94 € en moyenne).
Le Sud devance le Nord (1 768 € contre 1 575 €) avec le même nombre de ventes : ses ventes sont plus importantes en moyenne (221 € contre 196,88 €).
Février a été le meilleur mois (1 380 €) ; mars recule nettement (803 €), surtout dans le Nord (295 €) : à surveiller, même si le faible nombre de ventes invite à la prudence.
Lucas est le premier vendeur (995 €) ; la lampe est le produit qui rapporte le plus (805 €).
```

## À retenir

- Un tableau de bord répond à quelques questions précises d'un destinataire identifié.
- La fiabilité commence par la source : un tableau Excel propre, des colonnes calculées homogènes.
- Indicateurs par formules, analyses par TCD, visualisation par graphiques croisés dynamiques, interactivité par segments connectés.
- Contrôlez toujours la cohérence : les totaux obtenus par des chemins différents doivent concorder.
- Terminez par un message écrit : les chiffres clés et ce qu'ils signifient, avec prudence.

## Pour aller plus loin

### Défi 1 — Objectif par vendeur

Chaque vendeur a un objectif trimestriel de 900 €. Ajoutez au tableau par vendeur une colonne « Écart » et une colonne « Statut » (« Atteint » ou « Non atteint »). Qui atteint l'objectif ?

```solution-text
En C11 : =B11-900 ; en D11 : =SI(B11>=900;"Atteint";"Non atteint"), recopiées jusqu'à la ligne 14.
Amina : 580 → −320, Non atteint
Karim : 940 → +40, Atteint
Lucas : 995 → +95, Atteint
Sofia : 828 → −72, Non atteint
Deux vendeurs sur quatre atteignent l'objectif. Une mise en forme conditionnelle (texte « Atteint » en vert) rend le statut visible.
```

### Défi 2 — Commission par vendeur

Ajoutez au TCD 1 (ou à un troisième TCD) la somme des commissions par vendeur. Donnez les résultats et vérifiez le total.

```solution-text
TCD : Vendeur en lignes, Somme de Commission en valeurs.
Amina 3,6 ; Karim 30 ; Lucas 25,7 ; Sofia 17,4 ; total 76,7 €, identique à l'indicateur Commissions.
Karim touche plus que Lucas malgré un chiffre d'affaires inférieur : sa vente de chaises à 360 € entre dans la tranche à 5 %.
```
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Que renvoie cette formule, sachant que la plage Produits!B2:E6 a pour colonnes Produit, Catégorie, Prix, Stock et que l'agenda coûte 12 € pour un stock de 45 ?",
     "=RECHERCHEV(\"Agenda\";Produits!B2:E6;3;FAUX)",
     ["Papeterie", "12", "45", "#N/A"], [1],
     "Le numéro de colonne se compte dans la table : Produit = 1, Catégorie = 2, Prix = 3. La formule renvoie donc le prix, 12."),
    ("single", "Pourquoi écrire FAUX en quatrième argument de RECHERCHEV ?", None,
     ["Pour renvoyer FAUX si la valeur est absente", "Pour imposer une correspondance exacte",
      "Pour chercher de droite à gauche", "Pour ignorer les majuscules"], [1],
     "FAUX impose une recherche exacte. Omis, cet argument vaut VRAI (recherche approchée), qui peut renvoyer un résultat faux sans erreur sur une liste non triée."),
    ("multiple", "Quelles formules renvoient le code (colonne A) du produit « Lampe » (noms en colonne B) ?", None,
     ["=INDEX(Produits!A2:A6;EQUIV(\"Lampe\";Produits!B2:B6;0))", "=RECHERCHEV(\"Lampe\";Produits!A2:E6;1;FAUX)",
      "=RECHERCHEX(\"Lampe\";Produits!B2:B6;Produits!A2:A6)", "=EQUIV(\"Lampe\";Produits!B2:B6;0)"], [0, 2],
     "INDEX/EQUIV et RECHERCHEX peuvent renvoyer une colonne située à gauche de la colonne de recherche. RECHERCHEV cherche toujours dans la première colonne (ici les codes), et EQUIV renvoie une position (4), pas le code."),
    ("single", "Que renvoie =EQUIV(\"Chaise\";Produits!B2:B6;0) si la plage contient Cahier, Stylo, Agenda, Lampe, Chaise ?", None,
     ["6", "5", "Chaise", "P05"], [1],
     "EQUIV renvoie la position dans la plage : Chaise est le 5e élément. Ce n'est pas le numéro de ligne de la feuille (6)."),
    ("single", "Avec le barème 0 → 0 %, 150 → 2 %, 250 → 3 %, 350 → 5 % et une recherche approchée, quel taux obtient une vente de 250 € ?", None,
     ["0 %", "2 %", "3 %", "5 %"], [2],
     "La recherche approchée retient la plus grande valeur inférieure ou égale à 250, soit 250 elle-même : la borne est incluse, le taux est 3 %."),
    ("true_false", "Pour une recherche approchée avec RECHERCHEV(…;VRAI), la première colonne de la table doit être triée par ordre croissant.", None,
     ["Vrai", "Faux"], [0],
     "La recherche approchée parcourt la colonne en supposant un ordre croissant ; sur une colonne non triée, le résultat n'est pas fiable."),
    ("single", "Que renvoie =SUPPRESPACE(\"  amina   BENALI \") ?", None,
     ["\"aminaBENALI\"", "\"amina BENALI\"", "\"Amina Benali\"", "\"  amina BENALI\""], [1],
     "SUPPRESPACE supprime les espaces de début et de fin et réduit les espaces multiples entre les mots à une seule. Elle ne change pas la casse : c'est le rôle de NOMPROPRE."),
    ("single", "D2 contient FR-75-0012. Quelle formule renvoie le texte « 75 » ?", None,
     ["=GAUCHE(D2;2)", "=DROITE(D2;4)", "=STXT(D2;4;2)", "=STXT(D2;2;4)"], [2],
     "STXT(texte;départ;longueur) extrait 2 caractères à partir du 4e : « 75 ». GAUCHE(D2;2) donne « FR » et DROITE(D2;4) donne « 0012 »."),
    ("multiple", "A2 contient la date 05/01/2026. Quelles affirmations sont exactes ?", None,
     ["=MOIS(A2) renvoie 1", "=FIN.MOIS(A2;0) renvoie le 31/01/2026 (avec un format de date)",
      "=\"Vente du \"&A2 affiche « Vente du 05/01/2026 »", "=A2+30 renvoie une date de février"], [0, 1, 3],
     "MOIS extrait le mois (1), FIN.MOIS renvoie le dernier jour du mois et A2+30 donne le 04/02/2026. En revanche, assembler une date avec & affiche son numéro de série (46027) : il faut TEXTE(A2;\"jj/mm/aaaa\")."),
    ("single", "Pourquoi utiliser SIERREUR autour d'une recherche exacte ?", None,
     ["Pour accélérer le calcul", "Pour transformer une recherche exacte en recherche approchée",
      "Pour corriger automatiquement l'orthographe", "Pour afficher un message à la place de #N/A quand la valeur est absente"], [3],
     "SIERREUR remplace une erreur, ici le #N/A d'une valeur introuvable, par une valeur choisie (« Inconnu »). À réserver aux absences prévues pour ne pas masquer de vrais problèmes."),
]

QUIZ_M4 = [
    ("multiple", "Quelles caractéristiques d'une table source rendent un tableau croisé dynamique fiable ?", None,
     ["Un en-tête unique par colonne", "Une ligne par enregistrement", "Des lignes de sous-totaux entre les groupes",
      "Aucune ligne vide dans les données"], [0, 1, 3],
     "Chaque en-tête devient un champ, chaque ligne est un enregistrement, et une ligne vide coupe la plage. Des sous-totaux dans la source seraient comptés en plus des données et fausseraient les totaux."),
    ("single", "Dans quelle zone placer le champ Vendeur pour obtenir une ligne par vendeur ?", None,
     ["Filtres", "Colonnes", "Valeurs", "Lignes"], [3],
     "La zone Lignes crée une ligne par valeur distincte du champ. Colonnes créerait une colonne par vendeur, Valeurs ferait un calcul (un comptage pour un texte)."),
    ("single", "Montant est placé en Valeurs. Quelle synthèse Excel choisit-il par défaut si la colonne ne contient que des nombres ?", None,
     ["Nombre", "Moyenne", "Somme", "Max"], [2],
     "Pour un champ numérique, la synthèse par défaut est la somme. Excel propose Nombre pour un champ texte ou une colonne contenant du texte ou des cellules vides."),
    ("single", "Le TCD Région × Somme de Montant affiche Nord 1 575 et Sud 1 768. Que montre l'option « % du total général » pour le Sud ?", None,
     ["52,89 %", "47,11 %", "100 %", "1 768 %"], [0],
     "1 768 / 3 343 ≈ 0,5289, soit 52,89 % du chiffre d'affaires total. Les deux pourcentages (47,11 % et 52,89 %) totalisent 100 %."),
    ("true_false", "Un tableau croisé dynamique se recalcule automatiquement dès qu'une donnée source est modifiée.", None,
     ["Vrai", "Faux"], [1],
     "Un TCD travaille sur une copie mémorisée des données (le cache) : il faut l'actualiser (clic droit > Actualiser, ou Données > Actualiser tout)."),
    ("single", "Comment afficher le chiffre d'affaires par mois quand le champ Date contient des dates jour par jour ?", None,
     ["Trier le champ Date", "Clic droit sur une date > Grouper > Mois", "Ajouter le champ Date dans la zone Filtres",
      "Remplacer les dates par du texte"], [1],
     "La commande Grouper regroupe les dates par mois (et années, trimestres…). Elle échoue si une date de la source est stockée comme du texte."),
    ("single", "Que se passe-t-il quand on double-clique sur une valeur d'un TCD ?", None,
     ["La valeur est supprimée", "Excel crée une feuille avec les lignes source qui composent cette valeur",
      "Le TCD est actualisé", "La valeur devient modifiable"], [1],
     "Le double-clic affiche le détail : une nouvelle feuille liste les lignes source agrégées dans cette case, ce qui permet de vérifier un résultat."),
    ("multiple", "Quels outils permettent de filtrer un tableau croisé dynamique ?", None,
     ["La zone Filtres", "Un segment", "Une chronologie (pour un champ de dates)", "La barre de formule"], [0, 1, 2],
     "La zone Filtres, les segments et la chronologie filtrent le TCD (les flèches des étiquettes aussi). La barre de formule sert à lire ou modifier le contenu d'une cellule."),
    ("single", "Un champ calculé « =Montant/Quantité » donne 52,59 pour la catégorie Bureau (1 525 € pour 29 articles). Pourquoi diffère-t-il de la « Moyenne de Prix unitaire » (71,43) ?", None,
     ["Le champ calculé est faux", "Le champ calculé divise les sommes, la moyenne des prix ignore les quantités vendues",
      "La moyenne des prix inclut la TVA", "Les deux devraient être identiques après actualisation"], [1],
     "Le champ calculé opère sur les totaux (1 525 / 29), ce qui pondère par les quantités. La moyenne des prix unitaires fait la moyenne des lignes, sans tenir compte du nombre d'articles."),
    ("single", "Quel est l'intérêt de LIREDONNEESTABCROISDYNAMIQUE par rapport à une référence comme =B5 ?", None,
     ["Elle calcule plus vite", "Elle désigne la valeur par son sens et reste juste si le TCD est trié ou réorganisé",
      "Elle actualise automatiquement le TCD", "Elle fonctionne sans tableau croisé dynamique"], [1],
     "La fonction identifie la valeur par ses champs (Région = Sud). Une référence B5 désigne une position, qui peut contenir une autre valeur après un tri."),
]

QUIZ_M5 = [
    ("single", "Quel graphique choisir pour suivre le chiffre d'affaires mensuel sur deux ans ?", None,
     ["Secteurs", "Courbes", "Nuage de points", "Anneau"], [1],
     "Une évolution sur de nombreuses périodes se lit le mieux avec une courbe, de gauche à droite. Les secteurs et l'anneau montrent des parts d'un tout."),
    ("single", "Pourquoi l'axe des valeurs d'un histogramme doit-il commencer à zéro ?", None,
     ["C'est une obligation technique d'Excel", "Sinon la longueur des colonnes exagère les écarts",
      "Pour afficher plus d'étiquettes", "Pour que la légende apparaisse"], [1],
     "L'œil compare les longueurs. Avec un axe tronqué, une différence de 12 % peut paraître trois ou quatre fois plus grande. Excel permet de tronquer l'axe, mais c'est trompeur pour des colonnes."),
    ("multiple", "Dans quels cas un graphique en secteurs est-il adapté ?", None,
     ["Les parts forment un tout (100 %)", "Il y a peu de parts, par exemple deux à cinq",
      "On veut montrer une évolution mensuelle", "Les parts sont nettement différentes"], [0, 1, 3],
     "Les secteurs montrent la répartition d'un total en quelques parts bien distinctes. Pour une évolution, on utilise des courbes ou un histogramme."),
    ("single", "Quel graphique montre le mieux la relation entre le prix unitaire et la quantité vendue de chaque vente ?", None,
     ["Histogramme empilé", "Secteurs", "Nuage de points", "Sparkline"], [2],
     "Le nuage de points place chaque vente selon deux mesures numériques (prix en abscisse, quantité en ordonnée) et fait apparaître une éventuelle association."),
    ("true_false", "Un graphique en 3D facilite la comparaison des parts d'un graphique en secteurs.", None,
     ["Vrai", "Faux"], [1],
     "La perspective agrandit les parts du premier plan et déforme les angles : la 3D rend la comparaison moins fiable, sans apporter d'information."),
    ("single", "Votre courbe affiche les mois en légende et les régions en abscisse. Quelle commande corrige cela ?", None,
     ["Modifier le type de graphique", "Intervertir les lignes/colonnes", "Déplacer le graphique", "Ajouter une courbe de tendance"], [1],
     "Intervertir les lignes/colonnes (onglet Création de graphique) échange ce qui est en abscisse et ce qui forme les séries."),
    ("single", "Qu'est-ce qu'un graphique sparkline ?", None,
     ["Un graphique animé", "Un graphique en secteurs éclaté", "Un graphique lié à une source externe",
      "Un mini-graphique placé dans une cellule"], [3],
     "Un sparkline (Insertion > Graphiques sparkline) loge un petit graphique dans une cellule pour montrer la tendance d'une ligne de chiffres."),
    ("single", "Pour colorer toute la ligne des ventes d'au moins 300 € (sélection A2:H17), quelle formule de mise en forme conditionnelle faut-il ?", None,
     ["=H2>=300", "=$H$2>=300", "=$H2>=300", "=H$2>=300"], [2],
     "Le $ devant H fige la colonne du montant ; la ligne reste relative pour que chaque ligne teste son propre montant. $H$2 testerait toujours la ligne 2, H2 sans $ décalerait la colonne testée."),
    ("multiple", "Comment faire en sorte qu'un segment filtre deux tableaux croisés dynamiques construits sur la même source ?", None,
     ["Clic droit sur le segment > Connexions de rapport, puis cocher les deux TCD",
      "Créer un segment séparé pour chaque TCD sans les relier",
      "Insérer le segment depuis l'un des TCD puis le connecter à l'autre",
      "Copier les données sources dans une deuxième feuille"], [0, 2],
     "Un segment inséré depuis un TCD peut être connecté à d'autres TCD de la même source avec Connexions de rapport. Deux segments séparés ne sont pas synchronisés."),
    ("single", "Dans le tableau de bord, que renvoie =INDEX(A11:A14;EQUIV(MAX(B11:B14);B11:B14;0)) si A11:A14 contient Amina, Karim, Lucas, Sofia et B11:B14 contient 580, 940, 995, 828 ?", None,
     ["995", "3", "Lucas", "Karim"], [2],
     "MAX donne 995, EQUIV trouve sa position (3) et INDEX renvoie le 3e nom : Lucas."),
]
