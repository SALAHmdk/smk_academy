"""Contenu de la formation « Pandas » (SMK Academy).

Fichier nommé pandas_cours.py (et non pandas.py) pour ne pas masquer la bibliothèque pandas.
Blocs ```python pour le code, ```text pour la sortie réelle (exécutée avec pandas 3.x),
```solution-python pour les corrections. Toutes les données sont créées dans le code.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("pandas_cours_m3_m5", _Path(__file__).with_name("pandas_cours_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "pandas",
    "title": "Pandas",
    "subtitle": "Nettoyer et analyser des données tabulaires.",
    "description": (
        "pandas est la bibliothèque Python de référence pour manipuler des tableaux de données. "
        "Cette formation vous apprend à charger un fichier, explorer et sélectionner des données, "
        "les nettoyer (valeurs manquantes, types, doublons), puis à les agréger, les fusionner, "
        "travailler avec des dates et produire des tableaux croisés et des graphiques rapides. "
        "Chaque leçon propose des exemples exécutés, des exercices corrigés et un quiz noté sur 20 ; "
        "un mini-projet d'analyse des ventes d'une boutique conclut le parcours."
    ),
    "category": "Data Science",
    "category_slug": "data-science",
    "topic": "Pandas",
    "cover_label": "Pd",
    "level": "debutant",
    "duration_minutes": 540,
    "objectives": [
        "Charger et explorer des données (CSV, Excel, Series et DataFrame)",
        "Nettoyer et transformer des tableaux (valeurs manquantes, types, doublons)",
        "Agréger et visualiser (groupby, fusions, dates, tableaux croisés, graphiques)",
    ],
    "prerequisites": ["Python pour débutants (variables, listes, dictionnaires, fonctions)"],
    "status": "published",
    "is_premium": False,
    "position": 31,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas avec pandas
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Pourquoi pandas ?

Dès que vos données prennent la forme d'un **tableau** (des lignes et des colonnes, comme dans un tableur), les listes et les dictionnaires de Python deviennent vite fastidieux : calculer une moyenne par catégorie, repérer les cases vides ou trier selon plusieurs critères demande beaucoup de boucles.

**pandas** est une bibliothèque Python libre et gratuite conçue exactement pour cela. Elle apporte deux structures de données :

| Structure | Ce qu'elle représente | Analogie dans un tableur |
|---|---|---|
| `Series` | une colonne de valeurs, chacune associée à une étiquette | une colonne |
| `DataFrame` | un tableau de plusieurs colonnes partageant les mêmes étiquettes de lignes | une feuille entière |

pandas s'appuie sur **NumPy**, une bibliothèque de calcul numérique : les opérations sont appliquées à une colonne entière d'un coup, sans boucle écrite à la main. On parle de calcul **vectorisé**.

## Installer et importer pandas

pandas s'installe avec `pip` (le gestionnaire de paquets de Python), dans un terminal :

```bash
pip install pandas
```

Dans votre code, on l'importe par convention sous le nom court `pd`. Tout le monde utilise cet alias : vous le retrouverez dans la documentation et dans tous les exemples en ligne.

```python
import pandas as pd

print(pd.__version__[0])
```

```text
3
```

Cette formation utilise **pandas 3**. Si votre version commence par 2, la plupart des exemples fonctionnent, mais certains affichages diffèrent (notamment le type des colonnes de texte, que nous verrons plus loin).

> Ne nommez jamais votre propre fichier `pandas.py` : Python l'importerait à la place de la vraie bibliothèque, et `import pandas` ne fonctionnerait plus.

## Créer une Series

Une `Series` se crée à partir d'une liste. pandas ajoute automatiquement un **index** (les étiquettes des lignes) : 0, 1, 2…

```python
import pandas as pd

ventes = pd.Series([120, 95, 143, 88])
print(ventes)
```

```text
0    120
1     95
2    143
3     88
dtype: int64
```

L'affichage comporte trois éléments :

- à gauche, l'**index** ;
- à droite, les **valeurs** ;
- en bas, le **dtype** (*data type*, type de données) : ici `int64`, des entiers sur 64 bits.

Vous pouvez choisir vos propres étiquettes avec le paramètre `index`, ou partir d'un dictionnaire dont les clés deviennent l'index. Le paramètre `name` donne un nom à la série.

```python
import pandas as pd

ventes = pd.Series([120, 95, 143, 88], index=["lun", "mar", "mer", "jeu"], name="ventes")
print(ventes)

stock = pd.Series({"thé vert": 40, "thé noir": 25, "infusion": 12})
print(stock)
```

```text
lun    120
mar     95
mer    143
jeu     88
Name: ventes, dtype: int64
thé vert    40
thé noir    25
infusion    12
dtype: int64
```

## Accéder aux valeurs

On accède à une valeur par son étiquette, comme dans un dictionnaire. Une liste d'étiquettes renvoie une nouvelle `Series`.

```python
import pandas as pd

ventes = pd.Series([120, 95, 143, 88], index=["lun", "mar", "mer", "jeu"])
print(ventes["mer"])
print(ventes[["lun", "jeu"]])
print(ventes.index.tolist())
print(ventes.values)
```

```text
143
lun    120
jeu     88
dtype: int64
['lun', 'mar', 'mer', 'jeu']
[120  95 143  88]
```

`index` contient les étiquettes et `values` les valeurs sous forme de tableau NumPy. Nous verrons au module 2 les accesseurs `loc` (par étiquette) et `iloc` (par position), plus explicites.

## Calculer sans boucle

Une opération arithmétique s'applique à **chaque** valeur. Une comparaison produit une `Series` de booléens, que l'on peut utiliser comme filtre.

```python
import pandas as pd

prix_ht = pd.Series([10.0, 24.5, 7.2], index=["A", "B", "C"])
prix_ttc = prix_ht * 1.2
print(prix_ttc)
print(prix_ht > 9)
print(prix_ht[prix_ht > 9])
```

```text
A    12.00
B    29.40
C     8.64
dtype: float64
A     True
B     True
C    False
dtype: bool
A    10.0
B    24.5
dtype: float64
```

Quand on additionne deux séries, pandas **aligne les valeurs sur l'index** : il additionne les valeurs qui ont la même étiquette. Une étiquette présente d'un seul côté donne `NaN` (*Not a Number*), la valeur manquante de pandas.

```python
import pandas as pd

janvier = pd.Series({"Lyon": 50, "Paris": 80})
fevrier = pd.Series({"Paris": 70, "Lille": 30})
print(janvier + fevrier)
```

```text
Lille      NaN
Lyon       NaN
Paris    150.0
dtype: float64
```

Le résultat contient `float64` et non plus `int64` : `NaN` est un nombre à virgule flottante, ce qui oblige pandas à convertir toute la colonne. Pour traiter une absence comme un zéro, utilisez la méthode `add` avec `fill_value` :

```python
import pandas as pd

janvier = pd.Series({"Lyon": 50, "Paris": 80})
fevrier = pd.Series({"Paris": 70, "Lille": 30})
print(janvier.add(fevrier, fill_value=0))
```

```text
Lille     30.0
Lyon      50.0
Paris    150.0
dtype: float64
```

## Statistiques rapides

Une `Series` possède des méthodes de statistiques prêtes à l'emploi.

| Méthode | Résultat |
|---|---|
| `sum()`, `mean()`, `median()` | somme, moyenne, médiane |
| `min()`, `max()` | plus petite et plus grande valeur |
| `idxmax()`, `idxmin()` | **étiquette** de la plus grande / plus petite valeur |
| `count()` | nombre de valeurs non manquantes |
| `value_counts()` | nombre d'occurrences de chaque valeur |

```python
import pandas as pd

ventes = pd.Series([120, 95, 143, 88], index=["lun", "mar", "mer", "jeu"])
print(ventes.sum(), ventes.mean(), ventes.max())
print("Meilleur jour :", ventes.idxmax())

paiements = pd.Series(["carte", "espèces", "carte", "carte", "chèque"])
print(paiements.value_counts())
```

```text
446 111.5 143
Meilleur jour : mer
carte      3
espèces    1
chèque     1
Name: count, dtype: int64
```

La série `paiements` contient du texte : si vous l'affichez, son dtype est `str`. Depuis pandas 3, les chaînes de caractères ont en effet un type dédié ; avec pandas 2, vous verriez `object`. Le résultat de `value_counts()` est, lui, une série d'entiers (des comptages) nommée `count`.

## À retenir

- pandas s'importe avec `import pandas as pd`.
- Une `Series` est une colonne de valeurs associées à un **index** d'étiquettes, avec un **dtype**.
- Les opérations sont **vectorisées** : `serie * 1.2` s'applique à toutes les valeurs.
- Entre deux séries, pandas aligne les valeurs **sur l'index** ; une étiquette absente donne `NaN`.
- `sum`, `mean`, `idxmax`, `value_counts`… résument une série en une ligne.

## Exercices

### Exercice 1 — Températures

Créez une série des températures `[12.5, 15.0, 9.8, 14.1]` pour les jours `lun`, `mar`, `mer`, `jeu`. Affichez la moyenne arrondie à 2 décimales, puis le jour le plus froid.

```solution-python
import pandas as pd

temp = pd.Series([12.5, 15.0, 9.8, 14.1], index=["lun", "mar", "mer", "jeu"])
print(round(temp.mean(), 2))
print(temp.idxmin())
```

```text
12.85
mer
```

### Exercice 2 — Remise de 10 %

À partir de la série de prix `{"stylo": 2.5, "cahier": 4.0, "agenda": 15.0}`, calculez les prix après une remise de 10 %, puis n'affichez que les articles dont le prix remisé dépasse 3 €.

```solution-python
import pandas as pd

prix = pd.Series({"stylo": 2.5, "cahier": 4.0, "agenda": 15.0})
remise = prix * 0.9
print(remise[remise > 3])
```

```text
cahier     3.6
agenda    13.5
dtype: float64
```

### Exercice 3 — Deux magasins

Le magasin A a vendu `{"thé": 10, "café": 5}` et le magasin B `{"café": 7, "chocolat": 3}`. Calculez le total par produit, en considérant qu'un produit absent d'un magasin y a été vendu 0 fois. Pourquoi le résultat est-il en `float64` ?

```solution-python
import pandas as pd

a = pd.Series({"thé": 10, "café": 5})
b = pd.Series({"café": 7, "chocolat": 3})
total = a.add(b, fill_value=0)
print(total)
# Pendant l'alignement, les étiquettes absentes sont d'abord des NaN (un flottant) :
# pandas convertit donc la colonne en float64 avant de remplacer les NaN par 0.
```

```text
café        12.0
chocolat     3.0
thé         10.0
dtype: float64
```
"""

M1_L2 = r"""
## Le DataFrame, un tableau à deux dimensions

Un `DataFrame` est un tableau dont chaque colonne est une `Series`. Toutes les colonnes partagent le **même index** (les étiquettes des lignes), mais chacune a son propre type : une colonne de texte peut côtoyer une colonne de nombres.

La façon la plus courante d'en créer un est de partir d'un **dictionnaire de listes** : chaque clé devient un nom de colonne.

```python
import pandas as pd

produits = pd.DataFrame({
    "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos"],
    "prix": [6.5, 5.9, 4.2, 5.0],
    "stock": [40, 25, 12, 0],
})
print(produits)
```

```text
    produit  prix  stock
0  Thé vert   6.5     40
1  Thé noir   5.9     25
2  Infusion   4.2     12
3   Rooibos   5.0      0
```

Une autre forme fréquente est la **liste de dictionnaires**, où chaque dictionnaire représente une ligne. C'est ce que vous obtenez souvent en lisant des données JSON.

```python
import pandas as pd

clients = pd.DataFrame([
    {"nom": "Alice Martin", "ville": "Lyon", "age": 34},
    {"nom": "Karim Haddad", "ville": "Paris", "age": 41},
    {"nom": "Julie Petit", "ville": "Lille"},
])
print(clients)
```

```text
            nom  ville   age
0  Alice Martin   Lyon  34.0
1  Karim Haddad  Paris  41.0
2   Julie Petit  Lille   NaN
```

La troisième cliente n'a pas d'âge : pandas place `NaN` et la colonne `age` passe en nombres à virgule.

## Explorer un DataFrame

Face à un nouveau jeu de données, commencez toujours par ces quelques commandes.

| Commande | Ce qu'elle montre |
|---|---|
| `df.shape` | (nombre de lignes, nombre de colonnes) |
| `df.columns` | les noms de colonnes |
| `df.dtypes` | le type de chaque colonne |
| `df.head(n)` / `df.tail(n)` | les `n` premières / dernières lignes (5 par défaut) |
| `df.info()` | résumé : types, valeurs non manquantes, mémoire |
| `df.describe()` | statistiques des colonnes numériques |

```python
import pandas as pd

produits = pd.DataFrame({
    "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos"],
    "prix": [6.5, 5.9, 4.2, 5.0],
    "stock": [40, 25, 12, 0],
})
print(produits.shape)
print(produits.columns.tolist())
print(produits.dtypes)
print(produits.head(2))
```

```text
(4, 3)
['produit', 'prix', 'stock']
produit        str
prix       float64
stock        int64
dtype: object
    produit  prix  stock
0  Thé vert   6.5     40
1  Thé noir   5.9     25
```

`info()` affiche directement son résumé (elle ne renvoie rien d'utile, inutile de l'entourer de `print`) :

```python
import pandas as pd

produits = pd.DataFrame({
    "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos"],
    "prix": [6.5, 5.9, 4.2, None],
    "stock": [40, 25, 12, 0],
})
produits.info()
```

```text
<class 'pandas.DataFrame'>
RangeIndex: 4 entries, 0 to 3
Data columns (total 3 columns):
 #   Column   Non-Null Count  Dtype
---  ------   --------------  -----
 0   produit  4 non-null      str
 1   prix     3 non-null      float64
 2   stock    4 non-null      int64
dtypes: float64(1), int64(1), str(1)
memory usage: 228.0 bytes
```

La colonne `Non-Null Count` est précieuse : elle révèle ici qu'un prix manque (3 valeurs sur 4).

`describe()` calcule, pour chaque colonne numérique, le nombre de valeurs, la moyenne, l'écart-type (`std`), le minimum, les quartiles et le maximum :

```python
import pandas as pd

produits = pd.DataFrame({
    "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos"],
    "prix": [6.5, 5.9, 4.2, 5.0],
    "stock": [40, 25, 12, 0],
})
print(produits.describe())
```

```text
          prix      stock
count  4.00000   4.000000
mean   5.40000  19.250000
std    1.00995  17.192537
min    4.20000   0.000000
25%    4.80000   9.000000
50%    5.45000  18.500000
75%    6.05000  28.750000
max    6.50000  40.000000
```

> Les lignes `25%`, `50%` et `75%` sont les **quartiles** : 50 % correspond à la médiane. Un écart important entre la moyenne et la médiane signale souvent des valeurs extrêmes.

## Accéder à une colonne

Une colonne s'obtient avec des crochets et son nom : le résultat est une `Series`. Avec une **liste** de noms, vous obtenez un nouveau `DataFrame`.

```python
import pandas as pd

produits = pd.DataFrame({
    "produit": ["Thé vert", "Thé noir", "Infusion"],
    "prix": [6.5, 5.9, 4.2],
    "stock": [40, 25, 12],
})
print(produits["prix"].mean())
print(produits[["produit", "stock"]])
```

```text
5.533333333333334
    produit  stock
0  Thé vert     40
1  Thé noir     25
2  Infusion     12
```

On croise parfois la notation `produits.prix`. Elle fonctionne, mais échoue avec un nom contenant un espace ou identique à une méthode (`count`, `size`…). Préférez les crochets.

## Ajouter, renommer, supprimer des colonnes

- **Ajouter** : affectez une valeur ou un calcul à un nouveau nom de colonne.
- **Renommer** : `rename(columns={"ancien": "nouveau"})`.
- **Supprimer** : `drop(columns=[...])`.

`rename` et `drop` **renvoient un nouveau DataFrame** : il faut récupérer le résultat dans une variable.

```python
import pandas as pd

produits = pd.DataFrame({
    "produit": ["Thé vert", "Thé noir", "Infusion"],
    "prix": [6.5, 5.9, 4.2],
    "stock": [40, 25, 12],
})
produits["valeur_stock"] = produits["prix"] * produits["stock"]
produits["boutique"] = "Lyon"
produits = produits.rename(columns={"prix": "prix_eur"})
print(produits)

produits = produits.drop(columns=["boutique"])
print(produits.columns.tolist())
```

```text
    produit  prix_eur  stock  valeur_stock boutique
0  Thé vert       6.5     40         260.0     Lyon
1  Thé noir       5.9     25         147.5     Lyon
2  Infusion       4.2     12          50.4     Lyon
['produit', 'prix_eur', 'stock', 'valeur_stock']
```

Une valeur seule (`"Lyon"`) est recopiée sur toutes les lignes.

## L'index des lignes

Par défaut, l'index est une suite d'entiers 0, 1, 2… Vous pouvez faire d'une colonne l'index avec `set_index`, et revenir en arrière avec `reset_index`. Un index parlant facilite la lecture et l'accès par étiquette.

```python
import pandas as pd

produits = pd.DataFrame({
    "code": ["TV01", "TN02", "IN03"],
    "produit": ["Thé vert", "Thé noir", "Infusion"],
    "prix": [6.5, 5.9, 4.2],
})
par_code = produits.set_index("code")
print(par_code)
print(par_code.loc["TN02", "prix"])
print(par_code.reset_index().columns.tolist())
```

```text
       produit  prix
code
TV01  Thé vert   6.5
TN02  Thé noir   5.9
IN03  Infusion   4.2
5.9
['code', 'produit', 'prix']
```

> Pour un premier contact avec des données, enchaînez `shape`, `head()`, `info()` et `describe()`. En quelques secondes, vous savez combien il y a de lignes, quels types ont les colonnes et où se trouvent les valeurs manquantes.

## À retenir

- Un `DataFrame` est un ensemble de colonnes (`Series`) qui partagent le même index.
- On le crée souvent à partir d'un dictionnaire de listes ou d'une liste de dictionnaires.
- `shape`, `head`, `info` et `describe` donnent une première vue d'ensemble.
- `df["col"]` renvoie une `Series`, `df[["a", "b"]]` un `DataFrame`.
- `rename`, `drop`, `set_index` renvoient un **nouvel** objet : pensez à réaffecter le résultat.

## Exercices

### Exercice 1 — Fiche élèves

Créez un DataFrame avec les colonnes `nom` (`"Léa"`, `"Tom"`, `"Inès"`) et `note` (`14`, `9`, `17`). Affichez sa forme, puis la note moyenne.

```solution-python
import pandas as pd

eleves = pd.DataFrame({"nom": ["Léa", "Tom", "Inès"], "note": [14, 9, 17]})
print(eleves.shape)
print(eleves["note"].mean())
```

```text
(3, 2)
13.333333333333334
```

### Exercice 2 — Montant des commandes

À partir des colonnes `article` (`"A"`, `"B"`, `"C"`), `quantite` (`3`, `1`, `5`) et `prix` (`2.0`, `10.0`, `1.5`), ajoutez une colonne `montant` égale à quantité × prix, renommez `quantite` en `qte`, puis affichez le tableau.

```solution-python
import pandas as pd

cmd = pd.DataFrame({"article": ["A", "B", "C"], "quantite": [3, 1, 5], "prix": [2.0, 10.0, 1.5]})
cmd["montant"] = cmd["quantite"] * cmd["prix"]
cmd = cmd.rename(columns={"quantite": "qte"})
print(cmd)
```

```text
  article  qte  prix  montant
0       A    3   2.0      6.0
1       B    1  10.0     10.0
2       C    5   1.5      7.5
```

### Exercice 3 — Indexer par article

Reprenez le tableau de l'exercice 2, placez `article` en index et affichez le montant de l'article `C`.

```solution-python
import pandas as pd

cmd = pd.DataFrame({"article": ["A", "B", "C"], "quantite": [3, 1, 5], "prix": [2.0, 10.0, 1.5]})
cmd["montant"] = cmd["quantite"] * cmd["prix"]
cmd = cmd.set_index("article")
print(cmd.loc["C", "montant"])
```

```text
7.5
```
"""

M1_L3 = r"""
## Lire un fichier CSV

Le format **CSV** (*Comma-Separated Values*, valeurs séparées par des virgules) est un simple fichier texte : une ligne par enregistrement, des valeurs séparées par un caractère. C'est le format d'échange le plus répandu. Il se lit avec `pd.read_csv` :

```python
import pandas as pd

df = pd.read_csv("ventes.csv")
```

Pour que les exemples de ce cours fonctionnent sans fichier, nous utilisons `io.StringIO`, qui fait passer une chaîne de caractères pour un fichier ouvert. `read_csv` la lit exactement comme un vrai fichier.

```python
import io
import pandas as pd

texte = '''date,produit,quantite,prix
2025-03-01,Thé vert,3,6.5
2025-03-01,Infusion,1,4.2
2025-03-02,Thé noir,2,5.9
'''
ventes = pd.read_csv(io.StringIO(texte))
print(ventes)
print(ventes.dtypes)
```

```text
         date   produit  quantite  prix
0  2025-03-01  Thé vert         3   6.5
1  2025-03-01  Infusion         1   4.2
2  2025-03-02  Thé noir         2   5.9
date            str
produit         str
quantite      int64
prix        float64
dtype: object
```

pandas a reconnu les nombres, mais la colonne `date` est restée du texte (`str`). Nous verrons ci-dessous comment demander une conversion en dates.

## Les paramètres utiles de read_csv

Les fichiers CSV produits en France utilisent souvent le **point-virgule** comme séparateur et la **virgule** comme séparateur décimal. Sans précaution, tout atterrit dans une seule colonne.

| Paramètre | Rôle | Exemple |
|---|---|---|
| `sep` | séparateur de colonnes | `sep=";"` |
| `decimal` | séparateur décimal | `decimal=","` |
| `parse_dates` | colonnes à convertir en dates | `parse_dates=["date"]` |
| `usecols` | colonnes à garder | `usecols=["date", "prix"]` |
| `index_col` | colonne à utiliser comme index | `index_col="code"` |
| `encoding` | encodage du fichier | `encoding="latin-1"` |
| `na_values` | textes à considérer comme manquants | `na_values=["n/a", "-"]` |
| `dtype` | forcer le type de certaines colonnes | `dtype={"code_postal": str}` |

```python
import io
import pandas as pd

texte = '''date;produit;quantite;prix
01/03/2025;Thé vert;3;6,5
01/03/2025;Infusion;-;4,2
02/03/2025;Thé noir;2;5,9
'''
ventes = pd.read_csv(
    io.StringIO(texte),
    sep=";",
    decimal=",",
    na_values=["-"],
    parse_dates=["date"],
    dayfirst=True,
)
print(ventes)
print(ventes.dtypes)
```

```text
        date   produit  quantite  prix
0 2025-03-01  Thé vert       3.0   6.5
1 2025-03-01  Infusion       NaN   4.2
2 2025-03-02  Thé noir       2.0   5.9
date        datetime64[us]
produit                str
quantite           float64
prix               float64
dtype: object
```

Quelques remarques sur cet exemple :

- `dayfirst=True` indique que `01/03/2025` signifie 1er mars et non 3 janvier (format français) ;
- le tiret a été lu comme une valeur manquante grâce à `na_values` ; la colonne `quantite` passe en `float64` pour pouvoir contenir `NaN` ;
- la colonne `date` est maintenant de type `datetime64`, ce qui permettra des calculs sur les dates (module 5).

> Un code postal comme `01000` lu comme un nombre devient `1000` : le zéro initial est perdu. Forcez ces colonnes en texte avec `dtype={"code_postal": str}`.

```python
import io
import pandas as pd

texte = "client,code_postal\nAlice,01000\nKarim,75011\n"
print(pd.read_csv(io.StringIO(texte)))
print(pd.read_csv(io.StringIO(texte), dtype={"code_postal": str}))
```

```text
  client  code_postal
0  Alice         1000
1  Karim        75011
  client code_postal
0  Alice       01000
1  Karim       75011
```

## Écrire un fichier CSV

La méthode `to_csv` écrit un DataFrame dans un fichier. Par défaut, elle écrit aussi l'index, ce qui ajoute une colonne sans nom à la relecture : passez presque toujours `index=False`.

```python
import pandas as pd

df = pd.DataFrame({"produit": ["Thé vert", "Infusion"], "prix": [6.5, 4.2]})
df.to_csv("resultat.csv", index=False)
df.to_csv("resultat_fr.csv", index=False, sep=";", decimal=",", encoding="utf-8-sig")
print(pd.read_csv("resultat.csv"))
```

```text
    produit  prix
0  Thé vert   6.5
1  Infusion   4.2
```

L'encodage `utf-8-sig` ajoute une marque au début du fichier qui aide Excel à afficher correctement les accents.

Sans nom de fichier, `to_csv` renvoie le texte CSV : pratique pour voir ce qui serait écrit.

```python
import pandas as pd

df = pd.DataFrame({"produit": ["Thé vert", "Infusion"], "prix": [6.5, 4.2]})
print(df.to_csv(index=False))
print(df.to_csv(index=False, sep=";", decimal=","))
```

```text
produit,prix
Thé vert,6.5
Infusion,4.2

produit;prix
Thé vert;6,5
Infusion;4,2
```

## Lire et écrire un fichier Excel (principe)

pandas lit et écrit aussi les classeurs Excel (`.xlsx`) avec `read_excel` et `to_excel`. Ces fonctions s'appuient sur une bibliothèque complémentaire, **openpyxl**, à installer en plus (`pip install openpyxl`).

```python
import pandas as pd

# Lire la feuille « Ventes » d'un classeur
ventes = pd.read_excel("rapport.xlsx", sheet_name="Ventes")

# Lire toutes les feuilles : on obtient un dictionnaire {nom de feuille: DataFrame}
feuilles = pd.read_excel("rapport.xlsx", sheet_name=None)

# Écrire un DataFrame dans une feuille
ventes.to_excel("export.xlsx", sheet_name="Ventes", index=False)
```

Pour écrire **plusieurs feuilles** dans le même classeur, on utilise un `ExcelWriter` dans un bloc `with`. L'exemple suivant écrit le classeur en mémoire (`io.BytesIO`, l'équivalent de `StringIO` pour des données binaires), puis le relit :

```python
import io
import pandas as pd

ventes = pd.DataFrame({"produit": ["Thé vert", "Infusion"], "quantite": [3, 1]})
stock = pd.DataFrame({"produit": ["Thé vert", "Infusion"], "stock": [40, 12]})

classeur = io.BytesIO()
with pd.ExcelWriter(classeur) as writer:
    ventes.to_excel(writer, sheet_name="Ventes", index=False)
    stock.to_excel(writer, sheet_name="Stock", index=False)

classeur.seek(0)
feuilles = pd.read_excel(classeur, sheet_name=None)
print(list(feuilles))
print(feuilles["Stock"])
```

```text
['Ventes', 'Stock']
    produit  stock
0  Thé vert     40
1  Infusion     12
```

> Un classeur Excel peut contenir des cellules fusionnées, des titres sur plusieurs lignes ou des totaux. Les paramètres `skiprows` (lignes à ignorer au début), `header` (ligne des en-têtes) et `usecols` aident à n'en garder que le tableau utile.

## Autres formats

pandas sait aussi lire du JSON (`read_json`), des tables HTML (`read_html`), des bases SQL (`read_sql`) ou le format colonnaire **Parquet** (`read_parquet`), compact et rapide, très utilisé pour les gros volumes. Le principe reste le même : une fonction `read_…` pour lire, une méthode `to_…` pour écrire.

## À retenir

- `pd.read_csv` lit un CSV ; `io.StringIO` permet de tester sur une chaîne sans fichier.
- Fichiers français : pensez à `sep=";"` et `decimal=","`, et à `dayfirst=True` pour les dates.
- `parse_dates`, `na_values` et `dtype` évitent bien des nettoyages ultérieurs.
- `to_csv(..., index=False)` évite d'écrire une colonne d'index superflue.
- `read_excel` / `to_excel` fonctionnent de la même façon, avec openpyxl installé ; `sheet_name=None` lit toutes les feuilles.

## Exercices

### Exercice 1 — Un CSV à la française

Lisez le texte suivant avec les bons paramètres, puis affichez la somme de la colonne `montant`.

```text
client;montant
Alice;12,50
Karim;7,25
Julie;30,00
```

```solution-python
import io
import pandas as pd

texte = "client;montant\nAlice;12,50\nKarim;7,25\nJulie;30,00\n"
df = pd.read_csv(io.StringIO(texte), sep=";", decimal=",")
print(df["montant"].sum())
```

```text
49.75
```

### Exercice 2 — Valeurs manquantes et colonnes utiles

Le texte `"id,nom,score,commentaire\n1,Léa,15,ok\n2,Tom,n/a,absent\n3,Inès,18,ok\n"` contient `n/a` pour un score inconnu. Lisez uniquement les colonnes `nom` et `score`, en traitant `n/a` comme manquant, puis affichez le tableau et ses types.

```solution-python
import io
import pandas as pd

texte = "id,nom,score,commentaire\n1,Léa,15,ok\n2,Tom,n/a,absent\n3,Inès,18,ok\n"
df = pd.read_csv(io.StringIO(texte), usecols=["nom", "score"], na_values=["n/a"])
print(df)
print(df.dtypes)
```

```text
    nom  score
0   Léa   15.0
1   Tom    NaN
2  Inès   18.0
nom          str
score    float64
dtype: object
```

### Exercice 3 — Aller-retour CSV

Créez un DataFrame de deux produits avec leur prix, écrivez-le en CSV dans une chaîne (sans index, séparateur `;`), puis relisez cette chaîne avec `read_csv` et vérifiez que vous retrouvez le même tableau avec `equals`.

```solution-python
import io
import pandas as pd

df = pd.DataFrame({"produit": ["Thé vert", "Infusion"], "prix": [6.5, 4.2]})
texte = df.to_csv(index=False, sep=";")
relu = pd.read_csv(io.StringIO(texte), sep=";")
print(relu)
print(relu.equals(df))
```

```text
    produit  prix
0  Thé vert   6.5
1  Infusion   4.2
True
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Sélectionner, filtrer et transformer
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Trois façons de sélectionner

Pour lire une partie d'un DataFrame, pandas propose trois outils. Les confondre est la source d'erreur la plus fréquente chez les débutants : prenez le temps de bien les distinguer.

| Syntaxe | Sélectionne… | Exemple |
|---|---|---|
| `df["col"]`, `df[["a", "b"]]` | des **colonnes** par leur nom | `df["prix"]` |
| `df.loc[lignes, colonnes]` | par **étiquettes** (*label*) | `df.loc["TV01", "prix"]` |
| `df.iloc[lignes, colonnes]` | par **positions** entières (*integer location*) | `df.iloc[0, 1]` |

Tous les exemples de cette leçon utilisent le même petit catalogue :

```python
import pandas as pd

catalogue = pd.DataFrame(
    {
        "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos", "Matcha"],
        "categorie": ["thé", "thé", "infusion", "infusion", "thé"],
        "prix": [6.5, 5.9, 4.2, 5.0, 12.0],
        "stock": [40, 25, 12, 0, 8],
    },
    index=["TV01", "TN02", "IN03", "RB04", "MA05"],
)
print(catalogue)
```

```text
       produit categorie  prix  stock
TV01  Thé vert       thé   6.5     40
TN02  Thé noir       thé   5.9     25
IN03  Infusion  infusion   4.2     12
RB04   Rooibos  infusion   5.0      0
MA05    Matcha       thé  12.0      8
```

## loc : sélectionner par étiquette

`loc` prend d'abord les lignes, puis (facultativement) les colonnes, séparées par une virgule. Chaque partie peut être une étiquette, une liste d'étiquettes ou une **tranche** `début:fin`.

```python
import pandas as pd

catalogue = pd.DataFrame(
    {
        "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos", "Matcha"],
        "categorie": ["thé", "thé", "infusion", "infusion", "thé"],
        "prix": [6.5, 5.9, 4.2, 5.0, 12.0],
        "stock": [40, 25, 12, 0, 8],
    },
    index=["TV01", "TN02", "IN03", "RB04", "MA05"],
)
print(catalogue.loc["IN03"])
print(catalogue.loc["IN03", "prix"])
print(catalogue.loc[["TV01", "MA05"], ["produit", "prix"]])
print(catalogue.loc["TN02":"RB04", "produit":"prix"])
```

```text
produit      Infusion
categorie    infusion
prix              4.2
stock              12
Name: IN03, dtype: object
4.2
       produit  prix
TV01  Thé vert   6.5
MA05    Matcha  12.0
       produit categorie  prix
TN02  Thé noir       thé   5.9
IN03  Infusion  infusion   4.2
RB04   Rooibos  infusion   5.0
```

Observez deux points :

- une seule ligne (`catalogue.loc["IN03"]`) est renvoyée sous forme de `Series`, dont l'index est formé des noms de colonnes ;
- avec `loc`, une tranche **inclut sa borne de fin** : `"TN02":"RB04"` contient bien `RB04`.

Le deux-points seul `:` signifie « tout » : `catalogue.loc[:, "prix"]` sélectionne toute la colonne `prix`.

## iloc : sélectionner par position

`iloc` fonctionne comme les listes Python : les positions commencent à 0, les positions négatives partent de la fin, et une tranche **exclut sa borne de fin**.

```python
import pandas as pd

catalogue = pd.DataFrame(
    {
        "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos", "Matcha"],
        "categorie": ["thé", "thé", "infusion", "infusion", "thé"],
        "prix": [6.5, 5.9, 4.2, 5.0, 12.0],
        "stock": [40, 25, 12, 0, 8],
    },
    index=["TV01", "TN02", "IN03", "RB04", "MA05"],
)
print(catalogue.iloc[0, 2])
print(catalogue.iloc[-1])
print(catalogue.iloc[1:3, [0, 3]])
```

```text
6.5
produit      Matcha
categorie       thé
prix           12.0
stock             8
Name: MA05, dtype: object
       produit  stock
TN02  Thé noir     25
IN03  Infusion     12
```

`iloc[1:3]` renvoie les positions 1 et 2, pas la position 3.

| | `loc` | `iloc` |
|---|---|---|
| Se base sur | les étiquettes de l'index et les noms de colonnes | les positions 0, 1, 2… |
| Tranche `a:b` | `b` **inclus** | `b` **exclu** |
| Typique pour | « la ligne du produit TV01 » | « les 10 premières lignes » |

> Quand l'index est fait d'entiers 0, 1, 2… (le cas par défaut), `loc[0:2]` et `iloc[0:2]` ne renvoient pas le même nombre de lignes : 3 pour `loc` (borne incluse), 2 pour `iloc`. Après un tri ou un filtre, les étiquettes ne correspondent plus aux positions : choisissez toujours l'outil qui exprime votre intention.

```python
import pandas as pd

df = pd.DataFrame({"valeur": [10, 20, 30, 40]})
trie = df.sort_values("valeur", ascending=False)
print(trie)
print(trie.loc[0, "valeur"])
print(trie.iloc[0, 0])
```

```text
   valeur
3      40
2      30
1      20
0      10
10
40
```

Après le tri décroissant, l'étiquette `0` désigne toujours la ligne qui vaut 10, alors que la position 0 est désormais la ligne qui vaut 40.

## Accéder à une seule case : at et iat

Pour lire ou modifier **une seule** valeur, `at` (étiquettes) et `iat` (positions) sont des versions spécialisées et plus rapides de `loc` et `iloc`.

```python
import pandas as pd

catalogue = pd.DataFrame(
    {"produit": ["Thé vert", "Thé noir"], "prix": [6.5, 5.9]},
    index=["TV01", "TN02"],
)
print(catalogue.at["TN02", "prix"])
print(catalogue.iat[0, 0])
```

```text
5.9
Thé vert
```

## Erreurs fréquentes

Une étiquette inexistante provoque une erreur `KeyError` avec `loc`, une position trop grande une `IndexError` avec `iloc` :

```python
import pandas as pd

catalogue = pd.DataFrame({"prix": [6.5, 5.9]}, index=["TV01", "TN02"])
print(catalogue.loc["XX99"])
```

```text
KeyError: 'XX99'
```

Autre piège : `df["TV01"]` cherche une **colonne** nommée `TV01`, pas une ligne. Les crochets seuls sélectionnent des colonnes ; pour une ligne, utilisez `loc` ou `iloc`.

## À retenir

- `df["col"]` sélectionne des colonnes ; `loc` et `iloc` sélectionnent lignes **et** colonnes : `df.loc[lignes, colonnes]`.
- `loc` utilise les **étiquettes** ; ses tranches incluent la borne de fin.
- `iloc` utilise les **positions** ; ses tranches excluent la borne de fin, comme en Python.
- Une seule ligne sélectionnée devient une `Series` ; une liste de lignes reste un `DataFrame`.
- `at` / `iat` lisent ou écrivent une seule case.

## Exercices

### Exercice 1 — Prix du Matcha

À partir du catalogue de la leçon, affichez le prix du produit `MA05` avec `loc`, puis avec `iloc` (le Matcha est sur la dernière ligne, le prix dans la troisième colonne).

```solution-python
import pandas as pd

catalogue = pd.DataFrame(
    {
        "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos", "Matcha"],
        "categorie": ["thé", "thé", "infusion", "infusion", "thé"],
        "prix": [6.5, 5.9, 4.2, 5.0, 12.0],
        "stock": [40, 25, 12, 0, 8],
    },
    index=["TV01", "TN02", "IN03", "RB04", "MA05"],
)
print(catalogue.loc["MA05", "prix"])
print(catalogue.iloc[-1, 2])
```

```text
12.0
12.0
```

### Exercice 2 — Un sous-tableau

Affichez les colonnes `produit` et `stock` des trois premières lignes, d'abord avec `iloc`, puis avec `loc`.

```solution-python
import pandas as pd

catalogue = pd.DataFrame(
    {
        "produit": ["Thé vert", "Thé noir", "Infusion", "Rooibos", "Matcha"],
        "categorie": ["thé", "thé", "infusion", "infusion", "thé"],
        "prix": [6.5, 5.9, 4.2, 5.0, 12.0],
        "stock": [40, 25, 12, 0, 8],
    },
    index=["TV01", "TN02", "IN03", "RB04", "MA05"],
)
print(catalogue.iloc[0:3, [0, 3]])
print(catalogue.loc["TV01":"IN03", ["produit", "stock"]])
```

```text
       produit  stock
TV01  Thé vert     40
TN02  Thé noir     25
IN03  Infusion     12
       produit  stock
TV01  Thé vert     40
TN02  Thé noir     25
IN03  Infusion     12
```

### Exercice 3 — Corriger un stock

Le stock du Rooibos (`RB04`) vaut en réalité 30. Corrigez-le avec `loc`, puis affichez la colonne `stock`.

```solution-python
import pandas as pd

catalogue = pd.DataFrame(
    {"produit": ["Thé vert", "Rooibos"], "stock": [40, 0]},
    index=["TV01", "RB04"],
)
catalogue.loc["RB04", "stock"] = 30
print(catalogue["stock"])
```

```text
TV01    40
RB04    30
Name: stock, dtype: int64
```
"""

M2_L2 = r"""
## Le principe : un masque booléen

Filtrer, c'est garder les lignes qui respectent une condition. Avec pandas, cela se fait en deux temps :

1. une comparaison sur une colonne produit une `Series` de `True` / `False`, appelée **masque** ;
2. ce masque, placé entre crochets (ou dans `loc`), ne garde que les lignes à `True`.

```python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
    "paiement": ["carte", "carte", "virement", "espèces", "carte", "carte"],
})
masque = commandes["montant"] > 40
print(masque)
print(commandes[masque])
```

```text
0     True
1    False
2     True
3    False
4     True
5    False
Name: montant, dtype: bool
  client  ville  montant  paiement
0  Alice   Lyon     42.0     carte
2  Julie  Lille     88.0  virement
4   Marc  Paris     61.0     carte
```

L'index d'origine est conservé (0, 2, 4) : les lignes filtrées gardent leurs étiquettes.

## Combiner plusieurs conditions

On combine des masques avec des opérateurs **bit à bit** :

| Opérateur | Signification |
|---|---|
| `&` | ET : les deux conditions sont vraies |
| `\|` | OU : au moins une condition est vraie |
| `~` | NON : inverse le masque |

Chaque condition doit être entourée de **parenthèses**, car `&` et `|` sont prioritaires sur `>` ou `==`.

```python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
    "paiement": ["carte", "carte", "virement", "espèces", "carte", "carte"],
})
print(commandes[(commandes["ville"] == "Paris") & (commandes["montant"] > 20)])
print(commandes[(commandes["ville"] == "Lille") | (commandes["montant"] < 10)])
print(commandes[~(commandes["paiement"] == "carte")])
```

```text
  client  ville  montant paiement
4   Marc  Paris     61.0    carte
  client   ville  montant  paiement
2  Julie   Lille     88.0  virement
5  Sofia  Nantes      9.9     carte
  client  ville  montant  paiement
2  Julie  Lille     88.0  virement
3  Alice   Lyon     23.0   espèces
```

> Les mots-clés Python `and`, `or` et `not` ne fonctionnent pas sur une `Series` : ils exigent une seule valeur vraie ou fausse et lèvent une erreur.

```python
import pandas as pd

df = pd.DataFrame({"a": [1, 5, 9]})
print(df[(df["a"] > 2) and (df["a"] < 8)])
```

```text
ValueError: The truth value of a Series is ambiguous. Use a.empty, a.bool(), a.item(), a.any() or a.all().
```

## Filtrer avec loc : choisir aussi les colonnes

Le masque peut aussi servir dans `loc`, ce qui permet de choisir les colonnes en même temps :

```python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
})
print(commandes.loc[commandes["montant"] > 40, ["client", "montant"]])
```

```text
  client  montant
0  Alice     42.0
2  Julie     88.0
4   Marc     61.0
```

## Méthodes pratiques : isin, between, str.contains

Certaines conditions reviennent si souvent qu'elles ont leur propre méthode.

| Méthode | Condition | Équivalent long |
|---|---|---|
| `s.isin(["a", "b"])` | la valeur appartient à une liste | `(s == "a") \| (s == "b")` |
| `s.between(10, 50)` | entre deux bornes, **incluses** par défaut | `(s >= 10) & (s <= 50)` |
| `s.str.contains("thé")` | le texte contient un motif | — |
| `s.str.startswith("A")` | le texte commence par… | — |

```python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
})
print(commandes[commandes["ville"].isin(["Lyon", "Nantes"])])
print(commandes[commandes["montant"].between(20, 61)])
print(commandes[commandes["ville"].str.startswith("L")])
```

```text
  client   ville  montant
0  Alice    Lyon     42.0
3  Alice    Lyon     23.0
5  Sofia  Nantes      9.9
  client  ville  montant
0  Alice   Lyon     42.0
3  Alice   Lyon     23.0
4   Marc  Paris     61.0
  client  ville  montant
0  Alice   Lyon     42.0
2  Julie  Lille     88.0
3  Alice   Lyon     23.0
```

`str.contains` accepte le paramètre `case=False` pour ignorer les majuscules :

```python
import pandas as pd

produits = pd.Series(["Thé vert", "Infusion menthe", "THÉ NOIR", "Rooibos"])
print(produits[produits.str.contains("thé", case=False)])
```

```text
0    Thé vert
2    THÉ NOIR
dtype: str
```

## query : filtrer avec une expression lisible

La méthode `query` accepte la condition sous forme de texte. Les noms de colonnes s'y écrivent directement, et l'on peut utiliser `and`, `or`, `not`. Une variable Python se désigne avec `@`.

```python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
})
seuil = 30
print(commandes.query("ville == 'Paris' and montant > @seuil"))
```

```text
  client  ville  montant
4   Marc  Paris     61.0
```

`query` est agréable pour des conditions longues ; les masques restent plus explicites et fonctionnent avec n'importe quel nom de colonne.

## Compter et résumer un filtre

Un masque est une série de booléens : `True` compte pour 1 et `False` pour 0. `sum()` donne donc le **nombre** de lignes qui respectent la condition et `mean()` leur **proportion**.

```python
import pandas as pd

montants = pd.Series([42.0, 15.5, 88.0, 23.0, 61.0, 9.9])
print((montants > 40).sum())
print(round((montants > 40).mean(), 2))
print(montants[montants > 40].sum())
```

```text
3
0.5
191.0
```

## À retenir

- Une comparaison sur une colonne produit un **masque** booléen ; `df[masque]` garde les lignes à `True`.
- Combinez avec `&`, `|`, `~`, et entourez chaque condition de parenthèses ; jamais `and` / `or` sur une Series.
- `df.loc[masque, colonnes]` filtre les lignes et choisit les colonnes en une fois.
- `isin`, `between` et les méthodes `str` simplifient les conditions courantes ; `query` offre une syntaxe textuelle.
- `masque.sum()` compte les lignes concernées, `masque.mean()` en donne la proportion.

## Exercices

### Exercice 1 — Grosses commandes par carte

Avec le tableau `commandes` de la leçon, affichez le client et le montant des commandes payées par carte d'un montant d'au moins 40 €.

```solution-python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
    "paiement": ["carte", "carte", "virement", "espèces", "carte", "carte"],
})
masque = (commandes["paiement"] == "carte") & (commandes["montant"] >= 40)
print(commandes.loc[masque, ["client", "montant"]])
```

```text
  client  montant
0  Alice     42.0
4   Marc     61.0
```

### Exercice 2 — Hors de Paris et Lyon

Affichez les commandes dont la ville n'est **ni** Paris **ni** Lyon, en utilisant `isin` et `~`.

```solution-python
import pandas as pd

commandes = pd.DataFrame({
    "client": ["Alice", "Karim", "Julie", "Alice", "Marc", "Sofia"],
    "ville": ["Lyon", "Paris", "Lille", "Lyon", "Paris", "Nantes"],
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 9.9],
})
print(commandes[~commandes["ville"].isin(["Paris", "Lyon"])])
```

```text
  client   ville  montant
2  Julie   Lille     88.0
5  Sofia  Nantes      9.9
```

### Exercice 3 — Part des petites commandes

Calculez le nombre et le pourcentage (arrondi à l'unité) de commandes de moins de 25 €.

```solution-python
import pandas as pd

montants = pd.Series([42.0, 15.5, 88.0, 23.0, 61.0, 9.9])
petites = montants < 25
print(petites.sum(), "commandes")
print(round(petites.mean() * 100), "%")
```

```text
3 commandes
50 %
```
"""

M2_L3 = r"""
## Trier un tableau

`sort_values` trie selon une ou plusieurs colonnes. `ascending=False` inverse l'ordre ; avec plusieurs colonnes, on peut donner une liste d'ordres.

```python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Infusion", "Matcha", "Thé noir", "Rooibos"],
    "categorie": ["thé", "infusion", "thé", "thé", "infusion"],
    "quantite": [12, 30, 4, 12, 18],
    "prix": [6.5, 4.2, 12.0, 5.9, 5.0],
})
print(ventes.sort_values("quantite", ascending=False))
print(ventes.sort_values(["categorie", "prix"], ascending=[True, False]))
```

```text
    produit categorie  quantite  prix
1  Infusion  infusion        30   4.2
4   Rooibos  infusion        18   5.0
0  Thé vert       thé        12   6.5
3  Thé noir       thé        12   5.9
2    Matcha       thé         4  12.0
    produit categorie  quantite  prix
4   Rooibos  infusion        18   5.0
1  Infusion  infusion        30   4.2
2    Matcha       thé         4  12.0
0  Thé vert       thé        12   6.5
3  Thé noir       thé        12   5.9
```

Le tri renvoie un nouveau DataFrame et conserve les étiquettes d'origine. Ajoutez `ignore_index=True` pour renuméroter les lignes 0, 1, 2… `sort_index()` trie, lui, selon l'index.

Pour obtenir directement les plus grandes ou les plus petites valeurs, `nlargest` et `nsmallest` sont plus concis :

```python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Infusion", "Matcha", "Thé noir", "Rooibos"],
    "quantite": [12, 30, 4, 12, 18],
})
print(ventes.nlargest(2, "quantite"))
print(ventes.nsmallest(1, "quantite"))
```

```text
    produit  quantite
1  Infusion        30
4   Rooibos        18
  produit  quantite
2  Matcha         4
```

## Créer des colonnes calculées

Les calculs entre colonnes sont vectorisés : ils s'appliquent ligne à ligne, sans boucle.

```python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Infusion", "Matcha"],
    "quantite": [12, 30, 4],
    "prix": [6.5, 4.2, 12.0],
})
ventes["ca"] = ventes["quantite"] * ventes["prix"]
ventes["part_ca"] = (ventes["ca"] / ventes["ca"].sum() * 100).round(1)
print(ventes)
```

```text
    produit  quantite  prix     ca  part_ca
0  Thé vert        12   6.5   78.0     31.0
1  Infusion        30   4.2  126.0     50.0
2    Matcha         4  12.0   48.0     19.0
```

`ca` signifie ici chiffre d'affaires. `round(1)` arrondit à une décimale.

La méthode `assign` crée une ou plusieurs colonnes et **renvoie un nouveau DataFrame**, ce qui permet d'enchaîner les opérations. Une fonction `lambda d: ...` reçoit le tableau en cours de construction :

```python
import pandas as pd

ventes = pd.DataFrame({"quantite": [12, 30, 4], "prix": [6.5, 4.2, 12.0]})
resultat = ventes.assign(
    ca=lambda d: d["quantite"] * d["prix"],
    ca_ttc=lambda d: (d["ca"] * 1.2).round(2),
)
print(resultat)
```

```text
   quantite  prix     ca  ca_ttc
0        12   6.5   78.0    93.6
1        30   4.2  126.0   151.2
2         4  12.0   48.0    57.6
```

## Colonnes conditionnelles

Pour une colonne dont la valeur dépend d'une condition, `numpy.where(condition, si_vrai, si_faux)` est la solution la plus directe. Pour plusieurs tranches, `pd.cut` découpe une colonne numérique en intervalles.

```python
import numpy as np
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Infusion", "Matcha", "Rooibos"],
    "quantite": [12, 30, 4, 18],
})
ventes["statut"] = np.where(ventes["quantite"] >= 15, "best-seller", "normal")
ventes["niveau"] = pd.cut(
    ventes["quantite"], bins=[0, 10, 20, 100], labels=["faible", "moyen", "fort"]
)
print(ventes)
```

```text
    produit  quantite       statut  niveau
0  Thé vert        12       normal   moyen
1  Infusion        30  best-seller    fort
2    Matcha         4       normal  faible
3   Rooibos        18  best-seller   moyen
```

Avec `pd.cut`, chaque intervalle inclut sa borne droite : `(10, 20]` contient 20 mais pas 10.

## map et apply : appliquer une transformation

- `serie.map(dictionnaire)` remplace chaque valeur par sa correspondance ; une valeur absente du dictionnaire devient `NaN`.
- `serie.map(fonction)` ou `serie.apply(fonction)` applique une fonction à chaque valeur.
- `df.apply(fonction, axis=1)` applique une fonction à chaque **ligne**.

```python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Infusion", "Matcha"],
    "categorie": ["thé", "infusion", "thé"],
    "quantite": [12, 30, 4],
})
rayons = {"thé": "Rayon A", "infusion": "Rayon B"}
ventes["rayon"] = ventes["categorie"].map(rayons)
ventes["code"] = ventes["produit"].map(lambda p: p[:3].upper())
ventes["etiquette"] = ventes.apply(lambda ligne: f"{ligne['code']}-{ligne['quantite']}", axis=1)
print(ventes)
```

```text
    produit categorie  quantite    rayon code etiquette
0  Thé vert       thé        12  Rayon A  THÉ    THÉ-12
1  Infusion  infusion        30  Rayon B  INF    INF-30
2    Matcha       thé         4  Rayon A  MAT     MAT-4
```

> `apply` avec `axis=1` exécute une fonction Python ligne par ligne : c'est lent sur de gros volumes. Préférez les opérations vectorisées (`*`, `+`, `np.where`, méthodes `str`) dès que c'est possible.

## Modifier des valeurs : loc et la copie à l'écriture

Pour modifier les valeurs des lignes qui respectent une condition, utilisez `loc` en **une seule instruction** : `df.loc[masque, "colonne"] = valeur`.

```python
import pandas as pd

ventes = pd.DataFrame({"produit": ["Thé vert", "Matcha", "Rooibos"], "prix": [6.5, 12.0, 5.0]})
ventes.loc[ventes["prix"] > 10, "prix"] = 10.0
print(ventes)
```

```text
    produit  prix
0  Thé vert   6.5
1    Matcha  10.0
2   Rooibos   5.0
```

Depuis pandas 3, la **copie à l'écriture** (*Copy-on-Write*) est le comportement par défaut : tout résultat d'une sélection ou d'une méthode se comporte comme une **copie indépendante**. Modifier un sous-tableau ne modifie jamais le tableau d'origine.

```python
import pandas as pd

ventes = pd.DataFrame({"produit": ["Thé vert", "Matcha", "Rooibos"], "prix": [6.5, 12.0, 5.0]})
chers = ventes[ventes["prix"] > 6]
chers["prix"] = 0.0
print(chers)
print(ventes)
```

```text
    produit  prix
0  Thé vert   0.0
1    Matcha   0.0
    produit  prix
0  Thé vert   6.5
1    Matcha  12.0
2   Rooibos   5.0
```

Conséquence : une **affectation en chaîne** comme `ventes["prix"][0] = 1.0` (deux paires de crochets successives) ne modifie **jamais** `ventes`. pandas l'ignore et affiche un avertissement `ChainedAssignmentError`. Écrivez toujours `ventes.loc[0, "prix"] = 1.0`.

> Si vous lisez du code écrit pour pandas 2 ou antérieur, vous y verrez peut-être des `.copy()` ajoutés pour faire taire l'avertissement `SettingWithCopyWarning`. Avec pandas 3, cet avertissement n'existe plus ; `.copy()` reste sans danger mais n'est généralement plus nécessaire.

## À retenir

- `sort_values` trie selon une ou plusieurs colonnes ; `nlargest` / `nsmallest` donnent les extrêmes.
- Les colonnes calculées s'écrivent sans boucle ; `assign` permet d'enchaîner les créations.
- `np.where` crée une colonne selon une condition, `pd.cut` découpe en tranches.
- `map` (dictionnaire ou fonction) transforme une colonne ; `apply(axis=1)` travaille ligne par ligne, mais lentement.
- Modifiez avec `df.loc[masque, "col"] = valeur` ; avec la copie à l'écriture de pandas 3, un sous-tableau modifié n'affecte pas l'original.

## Exercices

### Exercice 1 — Top 3 du chiffre d'affaires

À partir du tableau `ventes` (produits, quantités, prix) du début de la leçon, ajoutez une colonne `ca` puis affichez les trois produits au plus gros chiffre d'affaires, du plus grand au plus petit.

```solution-python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Infusion", "Matcha", "Thé noir", "Rooibos"],
    "quantite": [12, 30, 4, 12, 18],
    "prix": [6.5, 4.2, 12.0, 5.9, 5.0],
})
ventes["ca"] = ventes["quantite"] * ventes["prix"]
print(ventes.nlargest(3, "ca"))
```

```text
    produit  quantite  prix     ca
1  Infusion        30   4.2  126.0
4   Rooibos        18   5.0   90.0
0  Thé vert        12   6.5   78.0
```

### Exercice 2 — Frais de port

Ajoutez une colonne `port` : 0 € si le montant d'une commande atteint 50 €, sinon 4,90 €. Puis une colonne `total` = montant + port.

```solution-python
import numpy as np
import pandas as pd

cmd = pd.DataFrame({"client": ["Alice", "Karim", "Julie"], "montant": [42.0, 50.0, 88.0]})
cmd["port"] = np.where(cmd["montant"] >= 50, 0.0, 4.9)
cmd["total"] = cmd["montant"] + cmd["port"]
print(cmd)
```

```text
  client  montant  port  total
0  Alice     42.0   4.9   46.9
1  Karim     50.0   0.0   50.0
2  Julie     88.0   0.0   88.0
```

### Exercice 3 — Corriger sans affectation en chaîne

Le code suivant devait passer à 0 le stock des produits arrêtés, mais il ne modifie rien. Corrigez-le.

```text
stock[stock["arrete"]]["quantite"] = 0
```

```solution-python
import pandas as pd

stock = pd.DataFrame({
    "produit": ["Thé vert", "Chaï", "Matcha"],
    "quantite": [40, 7, 8],
    "arrete": [False, True, False],
})
# Une seule instruction loc : masque des lignes, puis nom de la colonne
stock.loc[stock["arrete"], "quantite"] = 0
print(stock)
```

```text
    produit  quantite  arrete
0  Thé vert        40   False
1      Chaï         0    True
2    Matcha         8   False
```
"""

QUIZ_M1 = [
    ("single", "Quelle est la convention habituelle pour importer pandas ?", None,
     ["import pandas as pd", "import pandas as pa", "from pandas import *", "import pd"], [0],
     "Toute la communauté utilise l'alias pd : import pandas as pd. On le retrouve dans la documentation et les exemples."),
    ("single", "Que représente l'index d'une Series ?", None,
     ["Le type des valeurs", "Les étiquettes associées à chaque valeur", "Le nombre de valeurs", "La valeur maximale"], [1],
     "L'index contient les étiquettes des lignes (0, 1, 2… par défaut, ou des noms choisis) ; le dtype indique le type."),
    ("single", "Qu'affiche ce code ?", "import pandas as pd\na = pd.Series({\"x\": 1, \"y\": 2})\nb = pd.Series({\"y\": 10, \"z\": 5})\nprint((a + b)[\"y\"])",
     ["2", "NaN", "12.0", "Une erreur"], [2],
     "pandas aligne les valeurs sur l'index : y vaut 2 + 10 = 12. Comme x et z donnent NaN, la série passe en float64, d'où 12.0."),
    ("multiple", "Quelles commandes donnent une vue d'ensemble d'un nouveau DataFrame df ?", None,
     ["df.head()", "df.info()", "df.describe()", "df.drop()"], [0, 1, 2],
     "head montre les premières lignes, info les types et valeurs non manquantes, describe les statistiques. drop supprime des lignes ou colonnes : ce n'est pas un outil d'exploration."),
    ("single", "Que renvoie df[[\"nom\", \"age\"]] ?", None,
     ["Une Series", "Une liste Python", "Un DataFrame à deux colonnes", "Un tuple"], [2],
     "Avec une liste de noms de colonnes entre crochets, on obtient un nouveau DataFrame ; avec un seul nom (df[\"nom\"]), une Series."),
    ("single", "Après df.rename(columns={\"prix\": \"prix_eur\"}) seul sur une ligne, que contient df ?", None,
     ["La colonne renommée prix_eur", "Toujours la colonne prix", "Les deux colonnes", "Plus aucune colonne"], [1],
     "rename renvoie un nouveau DataFrame sans modifier df. Il faut écrire df = df.rename(...) pour conserver le résultat."),
    ("single", "Un CSV français utilise « ; » entre les colonnes et « , » pour les décimales. Quel appel convient ?", None,
     ["pd.read_csv(f)", "pd.read_csv(f, sep=\",\", decimal=\";\")", "pd.read_csv(f, encoding=\"fr\")", "pd.read_csv(f, sep=\";\", decimal=\",\")"], [3],
     "sep indique le séparateur de colonnes et decimal le séparateur décimal : sep=\";\" et decimal=\",\"."),
    ("single", "Pourquoi passer index=False à to_csv ?", None,
     ["Pour ne pas écrire l'index comme une colonne supplémentaire", "Pour trier le fichier", "Pour compresser le fichier", "Pour supprimer les valeurs manquantes"], [0],
     "Par défaut, to_csv écrit aussi l'index : à la relecture, il apparaît comme une colonne sans nom. index=False l'évite."),
    ("true_false", "Lu sans précaution par read_csv, le code postal 01000 devient le nombre 1000.", None,
     ["Vrai", "Faux"], [0],
     "pandas reconnaît une colonne de chiffres comme des entiers et perd le zéro initial. dtype={\"code_postal\": str} conserve le texte."),
    ("multiple", "Quelles affirmations sur read_excel sont exactes ?", None,
     ["sheet_name=None lit toutes les feuilles dans un dictionnaire", "Il nécessite une bibliothèque complémentaire comme openpyxl pour les fichiers .xlsx", "Il ne lit que la première ligne", "Il renvoie toujours une liste de Series"], [0, 1],
     "sheet_name=None renvoie un dictionnaire {nom de feuille: DataFrame} et la lecture des .xlsx s'appuie sur openpyxl. read_excel lit tout le tableau et renvoie un DataFrame (ou un dictionnaire)."),
]

QUIZ_M2 = [
    ("single", "Quelle différence principale entre loc et iloc ?", None,
     ["loc est plus rapide", "loc utilise les étiquettes, iloc les positions entières", "iloc ne sélectionne que des colonnes", "Aucune"], [1],
     "loc sélectionne par étiquettes (index et noms de colonnes), iloc par positions 0, 1, 2…"),
    ("single", "Avec un index par défaut 0 à 9, combien de lignes renvoie df.loc[0:2] ?", None,
     ["2", "1", "3", "10"], [2],
     "Avec loc, la borne de fin d'une tranche est incluse : les étiquettes 0, 1 et 2, soit 3 lignes."),
    ("single", "Combien de lignes renvoie df.iloc[0:2] ?", None,
     ["2", "3", "1", "0"], [0],
     "iloc suit les règles des listes Python : la borne de fin est exclue, d'où les positions 0 et 1."),
    ("single", "Quelle écriture filtre les lignes où la ville est Paris ET le montant dépasse 20 ?", None,
     ["df[df[\"ville\"] == \"Paris\" and df[\"montant\"] > 20]", "df[(df[\"ville\"] == \"Paris\") & (df[\"montant\"] > 20)]", "df[df[\"ville\"] == \"Paris\" & df[\"montant\"] > 20]", "df.loc[\"Paris\", 20]"], [1],
     "Sur des Series, on combine avec & et chaque condition entre parenthèses. and lève une erreur, et sans parenthèses & s'appliquerait avant les comparaisons."),
    ("multiple", "Quelles écritures gardent les commandes de Lyon ou de Lille ?", None,
     ["df[df[\"ville\"].isin([\"Lyon\", \"Lille\"])]", "df[(df[\"ville\"] == \"Lyon\") | (df[\"ville\"] == \"Lille\")]", "df.query(\"ville in ['Lyon', 'Lille']\")", "df[df[\"ville\"] == [\"Lyon\", \"Lille\"]]"], [0, 1, 2],
     "isin, l'opérateur | et query expriment la même condition. Comparer une colonne à une liste avec == ne teste pas l'appartenance."),
    ("single", "Que vaut (pd.Series([5, 12, 30]) > 10).sum() ?", None,
     ["42", "True", "2", "0.67"], [2],
     "Le masque vaut [False, True, True] ; True compte pour 1, la somme donne donc le nombre de valeurs supérieures à 10 : 2."),
    ("single", "Que fait df.nlargest(3, \"ca\") ?", None,
     ["Les 3 lignes au plus grand ca, de la plus grande à la plus petite", "Les 3 premières lignes", "Les 3 plus petites valeurs de ca", "Supprime 3 lignes"], [0],
     "nlargest renvoie les n lignes ayant les plus grandes valeurs de la colonne, triées par ordre décroissant."),
    ("single", "Quelle instruction modifie correctement le prix des produits de plus de 10 € ?", None,
     ["df[df[\"prix\"] > 10][\"prix\"] = 10", "df[\"prix\"][df[\"prix\"] > 10] = 10", "df.loc[df[\"prix\"] > 10, \"prix\"] = 10", "df.prix > 10 = 10"], [2],
     "Une seule instruction loc[masque, colonne] modifie le DataFrame. Les deux premières sont des affectations en chaîne, sans effet en pandas 3."),
    ("true_false", "En pandas 3, modifier un sous-tableau obtenu par filtre (chers = df[df[\"prix\"] > 6]) modifie aussi df.", None,
     ["Vrai", "Faux"], [1],
     "Avec la copie à l'écriture, activée par défaut en pandas 3, chaque sélection se comporte comme une copie indépendante : df n'est pas modifié."),
    ("multiple", "Quels outils créent une colonne dont la valeur dépend d'une condition ou d'une correspondance ?", None,
     ["np.where(condition, a, b)", "serie.map(dictionnaire)", "pd.cut(serie, bins=...)", "df.head()"], [0, 1, 2],
     "np.where choisit entre deux valeurs, map remplace selon un dictionnaire, pd.cut range chaque valeur dans un intervalle. head se contente d'afficher les premières lignes."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas avec pandas",
        "description": "Découvrir les Series et les DataFrame, explorer un tableau, lire et écrire des fichiers CSV et Excel.",
        "status": "published",
        "lessons": [
            ("decouvrir-pandas-series", "Découvrir pandas et les Series",
             "Installer pandas, créer une Series, calculer sans boucle et aligner sur l'index.", M1_L1, 35),
            ("dataframe", "Le DataFrame",
             "Créer, explorer (head, info, describe) et modifier les colonnes d'un tableau.", M1_L2, 35),
            ("lire-ecrire-csv-excel", "Lire et écrire CSV et Excel",
             "read_csv et ses paramètres, to_csv, principe de read_excel et to_excel.", M1_L3, 35),
        ],
        "quiz": ("Quiz — Premiers pas avec pandas", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Sélectionner, filtrer et transformer",
        "description": "Accéder aux données avec loc et iloc, filtrer avec des masques, trier et créer des colonnes calculées.",
        "status": "published",
        "lessons": [
            ("selection-loc-iloc", "Sélectionner avec loc et iloc",
             "Colonnes, étiquettes, positions, tranches, at et iat.", M2_L1, 35),
            ("filtres", "Filtrer les lignes",
             "Masques booléens, &, |, ~, isin, between, str.contains et query.", M2_L2, 35),
            ("trier-transformer", "Trier et transformer",
             "sort_values, colonnes calculées, np.where, map, apply et copie à l'écriture.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Sélectionner, filtrer et transformer", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Nettoyer les données",
        "description": "Traiter les valeurs manquantes, corriger les types et le texte, supprimer les doublons.",
        "status": "published",
        "lessons": [
            ("valeurs-manquantes", "Les valeurs manquantes",
             "Repérer, supprimer ou remplacer les NaN avec isna, dropna et fillna.", _m35.M3_L1, 35),
            ("types-et-texte", "Corriger les types et le texte",
             "astype, to_numeric, méthodes str et type category.", _m35.M3_L2, 35),
            ("doublons-et-coherence", "Doublons et cohérence",
             "duplicated, drop_duplicates, replace et une fonction de nettoyage complète.", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Nettoyer les données", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Agréger et combiner",
        "description": "Regrouper et résumer avec groupby, fusionner des tables, construire des tableaux croisés.",
        "status": "published",
        "lessons": [
            ("groupby-agregations", "groupby et agrégations",
             "Regrouper, agg, agrégations nommées, size, transform.", _m35.M4_L1, 40),
            ("fusions-merge-concat", "Fusionner avec merge et concat",
             "Jointures inner, left, outer, clés, validate, indicator et empilement.", _m35.M4_L2, 40),
            ("tableaux-croises", "Tableaux croisés",
             "pivot_table, crosstab, pivot et melt.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Agréger et combiner", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Dates, visualisation et projet",
        "description": "Manipuler des dates et des séries temporelles, tracer des graphiques rapides, puis analyser les ventes d'une boutique.",
        "status": "published",
        "lessons": [
            ("dates", "Travailler avec les dates",
             "to_datetime, accesseur dt, filtres par période, resample.", _m35.M5_L1, 35),
            ("visualisation-rapide", "Visualisation rapide",
             "Le principe de df.plot avec matplotlib : courbes, barres, histogrammes.", _m35.M5_L2, 30),
            ("mini-projet-ventes", "Mini-projet : analyse des ventes d'une boutique",
             "Charger, nettoyer, enrichir, agréger et présenter les ventes d'une boutique.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Dates, visualisation et projet", _m35.QUIZ_M5),
    },
]
