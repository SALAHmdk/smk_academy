"""Formation « Pandas » — leçons des modules 3 à 5 et quiz associés (importé par pandas_cours.py).

Blocs ```python pour le code, ```text pour la sortie réelle (exécutée avec pandas 3.x),
```solution-python pour les corrections.
"""

# ---------------------------------------------------------------------------
# Module 3 — Nettoyer les données
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Des données réelles sont rarement complètes

Un client qui n'a pas renseigné son âge, un capteur en panne, une cellule vide dans un tableur : les **valeurs manquantes** sont la règle plutôt que l'exception. Avant toute analyse, il faut les repérer et décider quoi en faire.

pandas représente une valeur manquante par `NaN` dans les colonnes numériques et de texte (vous verrez aussi `NaT`, *Not a Time*, dans les colonnes de dates). `None`, placé dans une liste, est converti automatiquement :

```python
import pandas as pd

clients = pd.DataFrame({
    "nom": ["Alice", "Karim", None, "Sofia", "Marc"],
    "age": [34, None, 28, None, 52],
    "ville": ["Lyon", "Paris", "Lille", None, "Paris"],
    "panier": [42.0, 15.5, None, 61.0, 23.0],
})
print(clients)
```

```text
     nom   age  ville  panier
0  Alice  34.0   Lyon    42.0
1  Karim   NaN  Paris    15.5
2    NaN  28.0  Lille     NaN
3  Sofia   NaN    NaN    61.0
4   Marc  52.0  Paris    23.0
```

> Ne testez jamais une valeur manquante avec `== None` ou `== np.nan` : par définition, `NaN` n'est égal à rien, pas même à lui-même. Utilisez `isna()`.

## Repérer les valeurs manquantes

`isna()` renvoie un tableau de booléens de même forme ; `notna()` en est l'inverse. Combiné à `sum()`, il compte les manques **par colonne** :

```python
import pandas as pd

clients = pd.DataFrame({
    "nom": ["Alice", "Karim", None, "Sofia", "Marc"],
    "age": [34, None, 28, None, 52],
    "ville": ["Lyon", "Paris", "Lille", None, "Paris"],
    "panier": [42.0, 15.5, None, 61.0, 23.0],
})
print(clients.isna().sum())
print("Total :", clients.isna().sum().sum())
print(clients[clients["age"].isna()])
print(clients.isna().any(axis=1).sum(), "lignes incomplètes")
```

```text
nom       1
age       2
ville     1
panier    1
dtype: int64
Total : 5
     nom  age  ville  panier
1  Karim  NaN  Paris    15.5
3  Sofia  NaN    NaN    61.0
3 lignes incomplètes
```

`any(axis=1)` vaut `True` pour une ligne dès qu'une de ses cases est manquante. Le pourcentage de manques par colonne s'obtient avec `isna().mean() * 100`.

## Comment les calculs traitent NaN

Les méthodes statistiques **ignorent** les valeurs manquantes (paramètre `skipna=True` par défaut). C'est pratique, mais il faut le savoir : la moyenne est calculée sur les seules valeurs présentes.

```python
import pandas as pd

age = pd.Series([34, None, 28, None, 52])
print(age.mean())
print(age.count(), "valeurs présentes sur", age.size)
print(age.sum())
```

```text
38.0
3 valeurs présentes sur 5
114.0
```

`count()` compte les valeurs présentes, `size` toutes les cases.

## Supprimer : dropna

`dropna()` supprime les lignes qui contiennent au moins une valeur manquante. Ses paramètres permettent d'être plus fin :

| Paramètre | Effet |
|---|---|
| `subset=["age"]` | ne regarde que certaines colonnes |
| `how="all"` | ne supprime que les lignes entièrement vides |
| `thresh=3` | garde les lignes ayant au moins 3 valeurs présentes |
| `axis=1` | supprime des **colonnes** au lieu de lignes |

```python
import pandas as pd

clients = pd.DataFrame({
    "nom": ["Alice", "Karim", None, "Sofia", "Marc"],
    "age": [34, None, 28, None, 52],
    "ville": ["Lyon", "Paris", "Lille", None, "Paris"],
    "panier": [42.0, 15.5, None, 61.0, 23.0],
})
print(clients.dropna())
print(clients.dropna(subset=["panier"]))
print(len(clients.dropna(thresh=4)))
```

```text
     nom   age  ville  panier
0  Alice  34.0   Lyon    42.0
4   Marc  52.0  Paris    23.0
     nom   age  ville  panier
0  Alice  34.0   Lyon    42.0
1  Karim   NaN  Paris    15.5
3  Sofia   NaN    NaN    61.0
4   Marc  52.0  Paris    23.0
2
```

> Supprimer est simple mais coûteux : ici, `dropna()` sans paramètre ne laisse que 2 lignes sur 5. Supprimez une ligne seulement si l'information manquante la rend inutilisable pour votre analyse.

## Remplacer : fillna

`fillna` remplace les valeurs manquantes. On peut donner une valeur unique, ou un **dictionnaire** avec une valeur par colonne :

```python
import pandas as pd

clients = pd.DataFrame({
    "nom": ["Alice", "Karim", None, "Sofia", "Marc"],
    "age": [34, None, 28, None, 52],
    "ville": ["Lyon", "Paris", "Lille", None, "Paris"],
    "panier": [42.0, 15.5, None, 61.0, 23.0],
})
complet = clients.fillna({
    "nom": "inconnu",
    "age": clients["age"].median(),
    "ville": "non renseignée",
    "panier": 0,
})
print(complet)
```

```text
       nom   age           ville  panier
0    Alice  34.0            Lyon    42.0
1    Karim  34.0           Paris    15.5
2  inconnu  28.0           Lille     0.0
3    Sofia  34.0  non renseignée    61.0
4     Marc  52.0           Paris    23.0
```

Le choix de la valeur de remplacement est une **décision d'analyse**, pas un détail technique :

| Stratégie | Quand l'utiliser |
|---|---|
| Une constante (`0`, `"inconnu"`) | quand l'absence a un sens clair (aucun achat = 0 €) |
| La moyenne ou la médiane | pour une mesure numérique ; la médiane résiste mieux aux valeurs extrêmes |
| La valeur la plus fréquente (`mode()[0]`) | pour une catégorie |
| La valeur précédente (`ffill`) ou suivante (`bfill`) | pour des mesures dans le temps |

Pour des relevés successifs, `ffill()` (*forward fill*) recopie la dernière valeur connue vers le bas, et `bfill()` (*backward fill*) la suivante vers le haut. `interpolate()` estime une valeur intermédiaire :

```python
import pandas as pd

temperature = pd.Series([18.0, None, None, 21.0, 22.5], index=["8h", "9h", "10h", "11h", "12h"])
print(pd.DataFrame({
    "brut": temperature,
    "ffill": temperature.ffill(),
    "interpolee": temperature.interpolate(),
}))
```

```text
     brut  ffill  interpolee
8h   18.0   18.0        18.0
9h    NaN   18.0        19.0
10h   NaN   18.0        20.0
11h  21.0   21.0        21.0
12h  22.5   22.5        22.5
```

> Gardez une trace de ce que vous avez remplacé. Une astuce courante : créer avant le remplacement une colonne indicatrice, par exemple `df["age_manquant"] = df["age"].isna()`, pour pouvoir vérifier ensuite que le remplacement n'a pas faussé vos conclusions.

## Valeurs manquantes déguisées

Parfois, l'absence n'est pas codée comme `NaN` mais comme un texte (`"?"`, `"n/a"`, `"-"`) ou une valeur impossible (`-1`, `999`). `isna()` ne les voit pas : il faut d'abord les convertir avec `replace`.

```python
import numpy as np
import pandas as pd

releves = pd.DataFrame({"capteur": ["A", "B", "C", "D"], "valeur": [12.5, -1, 13.1, 999]})
print(releves["valeur"].isna().sum())
releves["valeur"] = releves["valeur"].replace([-1, 999], np.nan)
print(releves)
print(releves["valeur"].isna().sum())
```

```text
0
  capteur  valeur
0       A    12.5
1       B     NaN
2       C    13.1
3       D     NaN
2
```

Lors de la lecture d'un CSV, le paramètre `na_values` de `read_csv` (vu au module 1) fait ce travail dès le chargement.

## À retenir

- Les manques s'affichent `NaN` (ou `NaT` pour les dates) ; testez-les avec `isna()` / `notna()`, jamais avec `==`.
- `df.isna().sum()` compte les manques par colonne : à faire systématiquement.
- Les statistiques ignorent `NaN` par défaut ; `count()` donne le nombre de valeurs présentes.
- `dropna(subset=..., how=..., thresh=...)` supprime ; `fillna` (valeur ou dictionnaire), `ffill`, `interpolate` remplacent.
- Convertissez d'abord les manques déguisés (`"?"`, `-1`, `999`) en `NaN` avec `replace` ou `na_values`.

## Exercices

### Exercice 1 — Diagnostic

Pour le tableau ci-dessous, affichez le pourcentage de valeurs manquantes de chaque colonne, arrondi à l'unité.

```solution-python
import pandas as pd

df = pd.DataFrame({
    "produit": ["A", "B", "C", "D"],
    "prix": [4.5, None, 3.0, None],
    "stock": [10, 3, None, 7],
})
print((df.isna().mean() * 100).round())
```

```text
produit     0.0
prix       50.0
stock      25.0
dtype: float64
```

### Exercice 2 — Remplacer intelligemment

Dans ce tableau de notes, remplacez les notes manquantes par la médiane de la colonne et les classes manquantes par la classe la plus fréquente (`mode()[0]`).

```solution-python
import pandas as pd

notes = pd.DataFrame({
    "eleve": ["Léa", "Tom", "Inès", "Hugo", "Nina"],
    "classe": ["2A", "2B", None, "2A", "2A"],
    "note": [14.0, None, 17.0, 9.0, None],
})
notes = notes.fillna({
    "note": notes["note"].median(),
    "classe": notes["classe"].mode()[0],
})
print(notes)
```

```text
  eleve classe  note
0   Léa     2A  14.0
1   Tom     2B  14.0
2  Inès     2A  17.0
3  Hugo     2A   9.0
4  Nina     2A  14.0
```

### Exercice 3 — Lignes vides

Supprimez seulement les lignes entièrement vides, puis les lignes où `email` est manquant.

```solution-python
import pandas as pd

contacts = pd.DataFrame({
    "nom": ["Alice", None, "Karim", "Julie"],
    "email": ["alice@exemple.fr", None, None, "julie@exemple.fr"],
})
etape1 = contacts.dropna(how="all")
print(etape1)
print(etape1.dropna(subset=["email"]))
```

```text
     nom             email
0  Alice  alice@exemple.fr
2  Karim               NaN
3  Julie  julie@exemple.fr
     nom             email
0  Alice  alice@exemple.fr
3  Julie  julie@exemple.fr
```
"""

M3_L2 = r"""
## Pourquoi les types comptent

Le **type** (dtype) d'une colonne détermine ce que vous pouvez en faire. Une colonne de montants lue comme du texte ne se somme pas : `"12" + "5"` donne `"125"`. Vérifier `df.dtypes` après chaque chargement est un réflexe indispensable.

| dtype | Contenu | Exemple |
|---|---|---|
| `int64` | entiers | quantités |
| `float64` | nombres à virgule (et `NaN`) | prix |
| `bool` | vrai / faux | « en stock » |
| `str` | texte (depuis pandas 3 ; `object` avant) | noms |
| `datetime64[...]` | dates et heures | date de commande |
| `category` | un petit nombre de valeurs répétées | taille S / M / L |

## Convertir avec astype

`astype` convertit une colonne vers un autre type, à condition que **toutes** les valeurs soient convertibles.

```python
import pandas as pd

df = pd.DataFrame({"quantite": ["3", "10", "7"], "prix": [6.5, 4.0, 12.0]})
print(df.dtypes)
print(df["quantite"].sum())
df["quantite"] = df["quantite"].astype(int)
print(df["quantite"].sum())
print(df["prix"].astype(int).tolist())
```

```text
quantite        str
prix        float64
dtype: object
3107
20
[6, 4, 12]
```

Remarquez que la somme de textes les **colle** bout à bout, et que la conversion d'un flottant en entier **tronque** la partie décimale (6,5 devient 6) sans arrondir.

Si une seule valeur est invalide, `astype` lève une erreur :

```python
import pandas as pd

quantite = pd.Series(["3", "dix", "7"])
print(quantite.astype(int))
```

```text
ValueError: invalid literal for int() with base 10: 'dix'
```

## Convertir sans planter : pd.to_numeric

`pd.to_numeric(..., errors="coerce")` convertit ce qui peut l'être et remplace le reste par `NaN`. Vous pouvez ensuite afficher les lignes concernées pour les corriger.

```python
import pandas as pd

ventes = pd.DataFrame({"produit": ["A", "B", "C", "D"], "montant": ["12.5", "8", "N/C", "abc"]})
ventes["montant_num"] = pd.to_numeric(ventes["montant"], errors="coerce")
print(ventes)
print(ventes[ventes["montant_num"].isna()])
```

```text
  produit montant  montant_num
0       A    12.5         12.5
1       B       8          8.0
2       C     N/C          NaN
3       D     abc          NaN
  produit montant  montant_num
2       C     N/C          NaN
3       D     abc          NaN
```

> `errors="coerce"` est puissant mais silencieux : contrôlez toujours combien de valeurs sont devenues `NaN`, sinon vous risquez de perdre des données sans vous en rendre compte.

## Entiers avec valeurs manquantes : le type Int64

Une colonne `int64` ne peut pas contenir `NaN` : pandas la convertit en `float64`, et les quantités s'affichent `3.0`. Le type **nullable** `Int64` (avec une majuscule) garde des entiers et note les manques `<NA>`.

```python
import pandas as pd

quantite = pd.Series([3, None, 7])
print(quantite)
print(quantite.astype("Int64"))
```

```text
0    3.0
1    NaN
2    7.0
dtype: float64
0       3
1    <NA>
2       7
dtype: Int64
```

## Nettoyer du texte : l'accesseur str

Les colonnes de texte disposent de l'accesseur `.str`, qui applique les méthodes des chaînes Python à toute la colonne. Les plus utiles pour nettoyer :

| Méthode | Effet |
|---|---|
| `str.strip()` | retire les espaces au début et à la fin |
| `str.lower()`, `str.upper()`, `str.title()` | change la casse |
| `str.replace("a", "b")` | remplace un morceau de texte |
| `str.split(" ")` | découpe en liste |
| `str.len()` | longueur de chaque texte |
| `str.zfill(5)` | complète à gauche avec des zéros |

Les doublons « invisibles » viennent souvent d'espaces ou de majuscules :

```python
import pandas as pd

villes = pd.Series([" Lyon", "lyon", "LYON ", "Paris", "paris"])
print(villes.value_counts())
propres = villes.str.strip().str.title()
print(propres.value_counts())
```

```text
 Lyon    1
lyon     1
LYON     1
Paris    1
paris    1
Name: count, dtype: int64
Lyon     3
Paris    2
Name: count, dtype: int64
```

Les méthodes `str` s'enchaînent. Elles permettent aussi de transformer un texte en nombre, par exemple des prix saisis à la française :

```python
import pandas as pd

prix = pd.Series(["6,50 €", "12 €", " 4,20€"])
prix_num = (
    prix.str.replace("€", "")
    .str.strip()
    .str.replace(",", ".")
    .astype(float)
)
print(prix_num)
print(prix_num.sum())
```

```text
0     6.5
1    12.0
2     4.2
dtype: float64
22.7
```

Pour découper une colonne en plusieurs, `str.split(..., expand=True)` renvoie un DataFrame :

```python
import pandas as pd

clients = pd.DataFrame({"nom_complet": ["Alice Martin", "Karim Haddad", "Julie Petit"]})
clients[["prenom", "nom"]] = clients["nom_complet"].str.split(" ", n=1, expand=True)
clients["code_postal"] = pd.Series(["1000", "75011", "59000"]).str.zfill(5)
print(clients)
```

```text
    nom_complet prenom     nom code_postal
0  Alice Martin  Alice  Martin       01000
1  Karim Haddad  Karim  Haddad       75011
2   Julie Petit  Julie   Petit       59000
```

## Le type category

Une colonne qui ne prend qu'un petit nombre de valeurs (taille, statut, région) peut être convertie en `category`. pandas stocke alors chaque valeur distincte une seule fois, ce qui économise de la mémoire sur de gros volumes. Une catégorie **ordonnée** permet en plus de trier et comparer dans un ordre logique :

```python
import pandas as pd

tailles = pd.Series(["M", "S", "XL", "M", "L"])
ordre = pd.CategoricalDtype(["S", "M", "L", "XL"], ordered=True)
tailles = tailles.astype(ordre)
print(tailles.sort_values().tolist())
print((tailles >= "L").sum())
```

```text
['S', 'M', 'M', 'L', 'XL']
2
```

Sans cet ordre, le tri serait alphabétique : `L`, `M`, `M`, `S`, `XL`.

## Booléens à partir de texte

Les réponses `"oui"` / `"non"` se convertissent avec `map` et un dictionnaire :

```python
import pandas as pd

newsletter = pd.Series(["oui", "non", "Oui", "non"])
abonne = newsletter.str.lower().map({"oui": True, "non": False})
print(abonne.tolist(), abonne.dtype)
print(abonne.sum(), "abonnés")
```

```text
[True, False, True, False] bool
2 abonnés
```

## À retenir

- Vérifiez `df.dtypes` après chaque chargement : un nombre lu comme du texte fausse les calculs.
- `astype` convertit quand toutes les valeurs sont valides ; `pd.to_numeric(errors="coerce")` transforme les invalides en `NaN`.
- Le type `Int64` garde des entiers malgré les valeurs manquantes.
- L'accesseur `.str` (strip, lower, title, replace, split) nettoie le texte de toute une colonne.
- `category` convient aux colonnes à peu de valeurs ; une catégorie ordonnée se trie dans l'ordre logique.

## Exercices

### Exercice 1 — Quantités saisies à la main

Convertissez la colonne `qte` en nombres (les valeurs invalides deviennent manquantes), puis affichez combien de valeurs n'ont pas pu être converties et la somme des autres.

```solution-python
import pandas as pd

df = pd.DataFrame({"qte": ["4", "2", "trois", "", "10"]})
df["qte"] = pd.to_numeric(df["qte"], errors="coerce")
print(df["qte"].isna().sum(), "valeurs invalides")
print(df["qte"].sum())
```

```text
2 valeurs invalides
16.0
```

### Exercice 2 — Emails normalisés

Nettoyez les adresses (espaces, majuscules), puis extrayez le domaine (la partie après `@`) dans une nouvelle colonne.

```solution-python
import pandas as pd

df = pd.DataFrame({"email": [" Alice@Exemple.fr", "karim@exemple.fr ", "JULIE@boutique.exemple.fr"]})
df["email"] = df["email"].str.strip().str.lower()
df["domaine"] = df["email"].str.split("@").str[1]
print(df)
```

```text
                       email              domaine
0           alice@exemple.fr           exemple.fr
1           karim@exemple.fr           exemple.fr
2  julie@boutique.exemple.fr  boutique.exemple.fr
```

### Exercice 3 — Montants en euros

Transformez la série `["1 250,00 €", "89,90 €", "15 €"]` en nombres à virgule. Attention à l'espace des milliers.

```solution-python
import pandas as pd

montants = pd.Series(["1 250,00 €", "89,90 €", "15 €"])
propres = (
    montants.str.replace("€", "")
    .str.replace(" ", "")
    .str.replace(",", ".")
    .astype(float)
)
print(propres)
```

```text
0    1250.0
1      89.9
2      15.0
dtype: float64
```
"""

M3_L3 = r"""
## Repérer les doublons

Une ligne saisie deux fois, un export lancé deux fois, une fusion mal préparée : les **doublons** gonflent artificiellement les totaux. `duplicated()` renvoie un masque qui vaut `True` pour chaque ligne identique à une ligne **précédente** :

```python
import pandas as pd

commandes = pd.DataFrame({
    "num": [101, 102, 102, 103, 104, 104],
    "client": ["Alice", "Karim", "Karim", "Julie", "Marc", "Marc"],
    "montant": [42.0, 15.5, 15.5, 88.0, 61.0, 16.0],
})
print(commandes.duplicated())
print(commandes.duplicated().sum(), "doublon exact")
print(commandes.duplicated(subset=["num"]).sum(), "numéros répétés")
```

```text
0    False
1    False
2     True
3    False
4    False
5    False
dtype: bool
1 doublon exact
2 numéros répétés
```

Deux notions différentes apparaissent ici :

- un **doublon exact** (toutes les colonnes identiques) : la commande 102 ;
- une **clé répétée** (même numéro, mais contenu différent) : la commande 104, avec deux montants différents. Ce n'est pas forcément une erreur de saisie à supprimer aveuglément : il faut comprendre ce qui s'est passé.

Pour voir **toutes** les lignes concernées, y compris la première occurrence, utilisez `keep=False` :

```python
import pandas as pd

commandes = pd.DataFrame({
    "num": [101, 102, 102, 103, 104, 104],
    "client": ["Alice", "Karim", "Karim", "Julie", "Marc", "Marc"],
    "montant": [42.0, 15.5, 15.5, 88.0, 61.0, 16.0],
})
print(commandes[commandes.duplicated(subset=["num"], keep=False)])
```

```text
   num client  montant
1  102  Karim     15.5
2  102  Karim     15.5
4  104   Marc     61.0
5  104   Marc     16.0
```

## Supprimer les doublons

`drop_duplicates` supprime les doublons. Comme `duplicated`, il accepte `subset` (colonnes à comparer) et `keep` (`"first"` par défaut, `"last"`, ou `False` pour tout supprimer).

```python
import pandas as pd

commandes = pd.DataFrame({
    "num": [101, 102, 102, 103, 104, 104],
    "client": ["Alice", "Karim", "Karim", "Julie", "Marc", "Marc"],
    "montant": [42.0, 15.5, 15.5, 88.0, 61.0, 16.0],
})
print(commandes.drop_duplicates())
print(commandes.drop_duplicates(subset=["num"], keep="last"))
```

```text
   num client  montant
0  101  Alice     42.0
1  102  Karim     15.5
3  103  Julie     88.0
4  104   Marc     61.0
5  104   Marc     16.0
   num client  montant
0  101  Alice     42.0
2  102  Karim     15.5
3  103  Julie     88.0
5  104   Marc     16.0
```

> Avant de supprimer des doublons, nettoyez le texte (espaces, majuscules, leçon précédente). Sinon `"Alice"` et `"alice "` sont considérés comme différents et le doublon passe inaperçu.

## Harmoniser les valeurs avec replace

Une même catégorie écrite de plusieurs façons fausse les regroupements. `value_counts()` permet de repérer ces variantes, et `replace` avec un dictionnaire de les harmoniser :

```python
import pandas as pd

paiement = pd.Series(["CB", "carte", "Carte bancaire", "espèces", "especes", "carte"])
print(paiement.value_counts())
paiement = paiement.replace({
    "CB": "carte",
    "Carte bancaire": "carte",
    "especes": "espèces",
})
print(paiement.value_counts())
```

```text
carte             2
CB                1
Carte bancaire    1
espèces           1
especes           1
Name: count, dtype: int64
carte      4
espèces    2
Name: count, dtype: int64
```

`replace` remplace des valeurs **entières** ; pour remplacer un morceau de texte à l'intérieur d'une valeur, utilisez `str.replace`.

## Contrôler la cohérence

Des données sans manques ni doublons peuvent rester **incohérentes** : quantité négative, date dans le futur, âge de 250 ans. Écrivez vos règles métier sous forme de masques et examinez les lignes qui les violent :

```python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Matcha", "Infusion", "Rooibos"],
    "quantite": [3, -2, 1, 400],
    "prix": [6.5, 12.0, 0.0, 5.0],
})
anomalies = ventes[(ventes["quantite"] <= 0) | (ventes["prix"] <= 0) | (ventes["quantite"] > 100)]
print(anomalies)
```

```text
    produit  quantite  prix
1    Matcha        -2  12.0
2  Infusion         1   0.0
3   Rooibos       400   5.0
```

Selon le cas, on corrige, on supprime ou on **plafonne**. `clip(lower=..., upper=...)` ramène les valeurs dans un intervalle :

```python
import pandas as pd

quantite = pd.Series([3, -2, 1, 400])
print(quantite.clip(lower=0, upper=100).tolist())
```

```text
[3, 0, 1, 100]
```

> Plafonner ou supprimer des valeurs change les résultats. Notez chaque règle appliquée, et en cas de doute, demandez à la personne qui produit les données si la valeur est une erreur ou un cas réel (une commande de 400 sachets par un professionnel, par exemple).

## Une fonction de nettoyage réutilisable

Quand vous recevez régulièrement le même type de fichier, regroupez les étapes dans une **fonction**. La méthode `pipe` permet de l'appeler au milieu d'une chaîne d'opérations, et l'on peut afficher un petit bilan avant / après :

```python
import io
import pandas as pd

brut = '''num,client,ville,montant
101,Alice, lyon ,42
102,Karim,Paris,15.5
102,Karim,Paris,15.5
103,julie,LILLE,
104,Marc,paris,abc
105,Sofia,Nantes,-5
'''


def nettoyer(df):
    df = df.drop_duplicates()
    df = df.assign(
        client=df["client"].str.strip().str.title(),
        ville=df["ville"].str.strip().str.title(),
        montant=pd.to_numeric(df["montant"], errors="coerce"),
    )
    df = df[df["montant"] > 0]
    return df.reset_index(drop=True)


commandes = pd.read_csv(io.StringIO(brut))
propre = commandes.pipe(nettoyer)
print(len(commandes), "lignes lues ->", len(propre), "lignes gardées")
print(propre)
print(propre.dtypes)
```

```text
6 lignes lues -> 2 lignes gardées
   num client  ville  montant
0  101  Alice   Lyon     42.0
1  102  Karim  Paris     15.5
num          int64
client         str
ville          str
montant    float64
dtype: object
```

Analysons le résultat : le doublon exact 102 a disparu ; la commande 103 (montant vide), la 104 (montant `abc`, devenu `NaN`) et la 105 (montant négatif) ont été écartées par le filtre `montant > 0`, car une comparaison avec `NaN` vaut toujours `False`. Dans un vrai projet, vous garderiez ces lignes rejetées dans un tableau à part pour les signaler.

`reset_index(drop=True)` renumérote les lignes 0, 1, 2… sans conserver l'ancien index comme colonne.

## À retenir

- `duplicated()` repère les doublons, `drop_duplicates()` les supprime ; `subset` et `keep` précisent la règle.
- Distinguez un doublon exact d'une clé répétée avec un contenu différent : la seconde demande une enquête.
- Nettoyez le texte avant de chercher les doublons ; harmonisez les variantes avec `value_counts()` puis `replace`.
- Exprimez les règles de cohérence sous forme de masques ; `clip` plafonne des valeurs.
- Regroupez les étapes dans une fonction appelée avec `pipe`, et contrôlez le nombre de lignes avant / après.

## Exercices

### Exercice 1 — Inscriptions en double

Un formulaire a enregistré certaines personnes plusieurs fois. Après avoir mis les emails en minuscules et retiré les espaces, gardez la **dernière** inscription de chaque email.

```solution-python
import pandas as pd

inscriptions = pd.DataFrame({
    "email": ["alice@exemple.fr", "ALICE@exemple.fr ", "karim@exemple.fr", "julie@exemple.fr"],
    "atelier": ["Excel", "pandas", "SQL", "pandas"],
})
inscriptions["email"] = inscriptions["email"].str.strip().str.lower()
print(inscriptions.drop_duplicates(subset=["email"], keep="last"))
```

```text
              email atelier
1  alice@exemple.fr  pandas
2  karim@exemple.fr     SQL
3  julie@exemple.fr  pandas
```

### Exercice 2 — Harmoniser des statuts

Harmonisez les statuts pour n'obtenir que `livrée`, `en cours` et `annulée`, puis affichez leur nombre d'occurrences.

```solution-python
import pandas as pd

statut = pd.Series(["livrée", "Livree", "en cours", "EN COURS", "annulée", "livrée"])
statut = statut.str.lower().replace({"livree": "livrée"})
print(statut.value_counts())
```

```text
livrée      3
en cours    2
annulée     1
Name: count, dtype: int64
```

### Exercice 3 — Rapport d'anomalies

Comptez les lignes dont la note n'est pas comprise entre 0 et 20 (bornes incluses), puis affichez le tableau en ne gardant que les notes valides.

```solution-python
import pandas as pd

notes = pd.DataFrame({"eleve": ["Léa", "Tom", "Inès", "Hugo"], "note": [14, 25, -1, 20]})
valides = notes["note"].between(0, 20)
print((~valides).sum(), "anomalies")
print(notes[valides])
```

```text
2 anomalies
  eleve  note
0   Léa    14
3  Hugo    20
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Agréger et combiner
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le principe : diviser, appliquer, combiner

« Quel est le chiffre d'affaires par ville ? », « Combien de commandes par client ? » : ces questions suivent toutes le même schéma, appelé *split-apply-combine* :

1. **diviser** les lignes en groupes selon la valeur d'une ou plusieurs colonnes ;
2. **appliquer** un calcul à chaque groupe (somme, moyenne, comptage…) ;
3. **combiner** les résultats dans un nouveau tableau.

Avec pandas, ces trois étapes tiennent en une ligne grâce à `groupby`. Voici les ventes utilisées dans toute la leçon :

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "quantite": [3, 5, 2, 1, 4, 2, 6],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
print(ventes.groupby("ville")["montant"].sum())
```

```text
ville
Lille     6.5
Lyon     66.9
Paris    70.3
Name: montant, dtype: float64
```

Le résultat est une `Series` dont l'index contient les valeurs du groupe (les villes), **triées** par défaut.

## Les agrégations courantes

| Méthode | Résultat par groupe |
|---|---|
| `sum()`, `mean()`, `median()` | somme, moyenne, médiane |
| `min()`, `max()` | extrêmes |
| `count()` | nombre de valeurs **non manquantes** |
| `size()` | nombre de **lignes** (manquantes comprises) |
| `nunique()` | nombre de valeurs distinctes |
| `first()`, `last()` | première / dernière valeur |

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "quantite": [3, 5, 2, 1, 4, 2, 6],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
print(ventes.groupby("ville").size())
print(ventes.groupby("ville")["montant"].mean().round(2))
print(ventes.groupby("ville")[["quantite", "montant"]].sum())
```

```text
ville
Lille    1
Lyon     3
Paris    3
dtype: int64
ville
Lille     6.50
Lyon     22.30
Paris    23.43
Name: montant, dtype: float64
       quantite  montant
ville
Lille         1      6.5
Lyon         11     66.9
Paris        11     70.3
```

> Sélectionnez les colonnes à agréger **avant** d'appeler la méthode (`groupby("ville")["montant"]`). Sinon pandas tente d'agréger toutes les colonnes, ce qui échoue par exemple avec `mean()` sur une colonne de texte.

## Plusieurs calculs à la fois : agg

`agg` applique plusieurs fonctions en une fois. La forme la plus lisible est l'**agrégation nommée** : chaque argument donne le nom de la colonne de résultat et un couple `(colonne, fonction)`.

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "quantite": [3, 5, 2, 1, 4, 2, 6],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
resume = ventes.groupby("ville").agg(
    nb_ventes=("montant", "size"),
    ca=("montant", "sum"),
    panier_moyen=("montant", "mean"),
    qte_max=("quantite", "max"),
)
print(resume.round(2))
```

```text
       nb_ventes    ca  panier_moyen  qte_max
ville
Lille          1   6.5          6.50        1
Lyon           3  66.9         22.30        6
Paris          3  70.3         23.43        5
```

Vous pouvez aussi passer une liste de fonctions pour une colonne : `ventes.groupby("ville")["montant"].agg(["sum", "mean"])`. Les noms de fonctions s'écrivent entre guillemets.

## Grouper sur plusieurs colonnes

Avec une liste de colonnes, chaque combinaison forme un groupe. L'index du résultat a alors **plusieurs niveaux** (*MultiIndex*). `reset_index()` le transforme en colonnes ordinaires, plus faciles à manipuler et à exporter ; `as_index=False` donne directement ce résultat.

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "quantite": [3, 5, 2, 1, 4, 2, 6],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
par_ville_cat = ventes.groupby(["ville", "categorie"])["montant"].sum()
print(par_ville_cat)
print(par_ville_cat.reset_index())
print(ventes.groupby(["ville", "categorie"], as_index=False)["quantite"].sum())
```

```text
ville  categorie
Lille  thé           6.5
Lyon   infusion      8.4
       thé          58.5
Paris  infusion     16.8
       thé          53.5
Name: montant, dtype: float64
   ville categorie  montant
0  Lille       thé      6.5
1   Lyon  infusion      8.4
2   Lyon       thé     58.5
3  Paris  infusion     16.8
4  Paris       thé     53.5
   ville categorie  quantite
0  Lille       thé         1
1   Lyon  infusion         2
2   Lyon       thé         9
3  Paris  infusion         4
4  Paris       thé         7
```

## Trier et filtrer les résultats

Le résultat d'un `groupby` est un DataFrame ou une Series ordinaire : vous pouvez le trier, garder les meilleurs, filtrer…

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
ca = ventes.groupby("ville")["montant"].sum().sort_values(ascending=False)
print(ca)
print("Meilleure ville :", ca.index[0])
print(ca[ca > 50])
```

```text
ville
Paris    70.3
Lyon     66.9
Lille     6.5
Name: montant, dtype: float64
Meilleure ville : Paris
ville
Paris    70.3
Lyon     66.9
Name: montant, dtype: float64
```

Pour ne garder que les **lignes d'origine** appartenant à certains groupes, `filter` applique une condition à chaque groupe :

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
print(ventes.groupby("ville").filter(lambda g: len(g) >= 3))
```

```text
   ville  montant
0   Lyon     19.5
1  Paris     29.5
2   Lyon      8.4
4  Paris     16.8
5  Paris     24.0
6   Lyon     39.0
```

## transform : revenir au niveau de la ligne

Une agrégation réduit chaque groupe à une ligne. `transform` calcule la même chose, mais **renvoie une valeur par ligne d'origine**, alignée sur l'index. C'est idéal pour comparer chaque ligne à son groupe, par exemple calculer la part de chaque vente dans le total de sa ville :

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
ventes["total_ville"] = ventes.groupby("ville")["montant"].transform("sum")
ventes["part_pct"] = (ventes["montant"] / ventes["total_ville"] * 100).round(1)
print(ventes)
```

```text
   ville  montant  total_ville  part_pct
0   Lyon     19.5         66.9      29.1
1  Paris     29.5         70.3      42.0
2   Lyon      8.4         66.9      12.6
3  Lille      6.5          6.5     100.0
4  Paris     16.8         70.3      23.9
5  Paris     24.0         70.3      34.1
6   Lyon     39.0         66.9      58.3
```

## Les valeurs manquantes dans les clés

Par défaut, les lignes dont la clé de regroupement est manquante sont **exclues** des groupes. `dropna=False` les conserve dans un groupe `NaN` :

```python
import pandas as pd

ventes = pd.DataFrame({"ville": ["Lyon", None, "Lyon", "Paris"], "montant": [10.0, 5.0, 20.0, 8.0]})
print(ventes.groupby("ville")["montant"].sum())
print(ventes.groupby("ville", dropna=False)["montant"].sum())
```

```text
ville
Lyon     30.0
Paris     8.0
Name: montant, dtype: float64
ville
Lyon     30.0
Paris     8.0
NaN       5.0
Name: montant, dtype: float64
```

> Si vos totaux par groupe ne correspondent pas au total général, cherchez d'abord des clés manquantes : la somme des groupes ne contient pas les lignes sans ville.

## À retenir

- `df.groupby("col")["valeur"].sum()` : diviser, appliquer, combiner en une ligne.
- `size()` compte les lignes, `count()` les valeurs non manquantes, `nunique()` les valeurs distinctes.
- `agg(nom=("colonne", "fonction"), ...)` produit un résumé lisible avec plusieurs indicateurs.
- Plusieurs clés donnent un MultiIndex ; `reset_index()` ou `as_index=False` le ramènent en colonnes.
- `transform` renvoie une valeur par ligne (part dans le groupe) ; `filter` garde les groupes qui respectent une condition.

## Exercices

### Exercice 1 — Moyenne par classe

Calculez la moyenne des notes par classe, triée de la meilleure à la moins bonne.

```solution-python
import pandas as pd

notes = pd.DataFrame({
    "classe": ["2A", "2B", "2A", "2B", "2C", "2A"],
    "note": [14, 9, 17, 12, 15, 11],
})
print(notes.groupby("classe")["note"].mean().sort_values(ascending=False))
```

```text
classe
2C    15.0
2A    14.0
2B    10.5
Name: note, dtype: float64
```

### Exercice 2 — Résumé par catégorie

À partir des ventes de la leçon, construisez par catégorie : le nombre de ventes, la quantité totale et le montant moyen arrondi à 2 décimales.

```solution-python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lille", "Paris", "Paris", "Lyon"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "quantite": [3, 5, 2, 1, 4, 2, 6],
    "montant": [19.5, 29.5, 8.4, 6.5, 16.8, 24.0, 39.0],
})
resume = ventes.groupby("categorie").agg(
    nb=("montant", "size"),
    qte=("quantite", "sum"),
    montant_moyen=("montant", "mean"),
).round(2)
print(resume)
```

```text
           nb  qte  montant_moyen
categorie
infusion    2    6           12.6
thé         5   17           23.7
```

### Exercice 3 — Au-dessus de la moyenne de son groupe

Ajoutez une colonne booléenne `au_dessus` qui vaut `True` quand une note dépasse la moyenne de sa classe.

```solution-python
import pandas as pd

notes = pd.DataFrame({
    "classe": ["2A", "2B", "2A", "2B", "2C", "2A"],
    "note": [14, 9, 17, 12, 15, 11],
})
moyenne_classe = notes.groupby("classe")["note"].transform("mean")
notes["au_dessus"] = notes["note"] > moyenne_classe
print(notes)
```

```text
  classe  note  au_dessus
0     2A    14      False
1     2B     9      False
2     2A    17       True
3     2B    12       True
4     2C    15      False
5     2A    11      False
```
"""

M4_L2 = r"""
## Pourquoi fusionner ?

Les données sont souvent réparties dans plusieurs tables : les commandes d'un côté, les informations sur les clients de l'autre, le catalogue des produits ailleurs. C'est le principe des bases de données relationnelles : chaque information n'est stockée qu'une fois, et une **clé** (un identifiant commun) relie les tables.

pandas offre deux outils complémentaires :

| Outil | Ce qu'il fait | Analogie |
|---|---|---|
| `pd.merge` / `df.merge` | relie deux tables par une ou plusieurs **clés** | la jointure SQL (`JOIN`) |
| `pd.concat` | **empile** des tables l'une sous l'autre (ou côte à côte) | coller des feuilles bout à bout |

## merge : joindre sur une clé

```python
import pandas as pd

commandes = pd.DataFrame({
    "num": [1, 2, 3, 4],
    "id_client": ["C1", "C2", "C1", "C9"],
    "montant": [42.0, 15.5, 23.0, 30.0],
})
clients = pd.DataFrame({
    "id_client": ["C1", "C2", "C3"],
    "nom": ["Alice", "Karim", "Julie"],
    "ville": ["Lyon", "Paris", "Lille"],
})
print(commandes.merge(clients, on="id_client"))
```

```text
   num id_client  montant    nom  ville
0    1        C1     42.0  Alice   Lyon
1    2        C2     15.5  Karim  Paris
2    3        C1     23.0  Alice   Lyon
```

La commande 4 a disparu : son client `C9` n'existe pas dans la table `clients`. Par défaut, `merge` fait une jointure **interne** (`how="inner"`) : seules les clés présentes des deux côtés sont gardées.

## Les types de jointure

Le paramètre `how` choisit le comportement :

| `how` | Lignes gardées |
|---|---|
| `"inner"` (défaut) | clés présentes dans les **deux** tables |
| `"left"` | toutes les lignes de la table de **gauche** |
| `"right"` | toutes les lignes de la table de **droite** |
| `"outer"` | toutes les clés des deux tables |

Les informations absentes sont complétées par `NaN`. Le paramètre `indicator=True` ajoute une colonne `_merge` qui indique d'où vient chaque ligne : précieux pour vérifier une fusion.

```python
import pandas as pd

commandes = pd.DataFrame({
    "num": [1, 2, 3, 4],
    "id_client": ["C1", "C2", "C1", "C9"],
    "montant": [42.0, 15.5, 23.0, 30.0],
})
clients = pd.DataFrame({
    "id_client": ["C1", "C2", "C3"],
    "nom": ["Alice", "Karim", "Julie"],
})
print(commandes.merge(clients, on="id_client", how="left"))
print(commandes.merge(clients, on="id_client", how="outer", indicator=True))
```

```text
   num id_client  montant    nom
0    1        C1     42.0  Alice
1    2        C2     15.5  Karim
2    3        C1     23.0  Alice
3    4        C9     30.0    NaN
   num id_client  montant    nom      _merge
0  1.0        C1     42.0  Alice        both
1  3.0        C1     23.0  Alice        both
2  2.0        C2     15.5  Karim        both
3  NaN        C3      NaN  Julie  right_only
4  4.0        C9     30.0    NaN   left_only
```

On y lit que la commande 4 n'a pas de client connu (`left_only`) et que Julie (`C3`) n'a passé aucune commande (`right_only`). Remarquez aussi que la jointure `outer` trie les lignes selon la clé, et que la colonne `num` est passée en `float64` pour accueillir le `NaN` de Julie.

> La jointure `left` est la plus utilisée pour **enrichir** une table principale (les commandes) avec des informations complémentaires (les clients), sans perdre de lignes. Comptez toujours les lignes avant et après une fusion.

## Clés de noms différents et colonnes en commun

Quand la clé ne porte pas le même nom des deux côtés, utilisez `left_on` et `right_on`. Si d'autres colonnes portent le même nom, pandas leur ajoute les suffixes `_x` et `_y` ; le paramètre `suffixes` permet de choisir des noms plus parlants.

```python
import pandas as pd

ventes = pd.DataFrame({"ref": ["TV01", "MA05", "TV01"], "prix": [6.0, 11.0, 6.5]})
catalogue = pd.DataFrame({"code": ["TV01", "MA05"], "produit": ["Thé vert", "Matcha"], "prix": [6.5, 12.0]})
fusion = ventes.merge(
    catalogue, left_on="ref", right_on="code", suffixes=("_vendu", "_catalogue")
)
print(fusion)
```

```text
    ref  prix_vendu  code   produit  prix_catalogue
0  TV01         6.0  TV01  Thé vert             6.5
1  MA05        11.0  MA05    Matcha            12.0
2  TV01         6.5  TV01  Thé vert             6.5
```

On peut aussi joindre sur **plusieurs** colonnes : `on=["magasin", "date"]`.

## Le piège des clés en double

Si une clé apparaît plusieurs fois dans les deux tables, `merge` produit **toutes les combinaisons** et le nombre de lignes explose. Les totaux deviennent faux sans aucun message d'erreur. Le paramètre `validate` vérifie la relation attendue :

| `validate` | Relation attendue |
|---|---|
| `"one_to_one"` | clé unique des deux côtés |
| `"many_to_one"` | clé unique à droite (ex. : plusieurs commandes pour un client) |
| `"one_to_many"` | clé unique à gauche |

```python
import pandas as pd

commandes = pd.DataFrame({"id_client": ["C1", "C2", "C1"], "montant": [42.0, 15.5, 23.0]})
clients = pd.DataFrame({"id_client": ["C1", "C1", "C2"], "nom": ["Alice", "Alice M.", "Karim"]})
fusion = commandes.merge(clients, on="id_client")
print(len(commandes), "commandes ->", len(fusion), "lignes après fusion")
print(fusion["montant"].sum(), "au lieu de", commandes["montant"].sum())
```

```text
3 commandes -> 5 lignes après fusion
145.5 au lieu de 80.5
```

Avec `validate`, le problème est détecté immédiatement :

```python
import pandas as pd

commandes = pd.DataFrame({"id_client": ["C1", "C2", "C1"], "montant": [42.0, 15.5, 23.0]})
clients = pd.DataFrame({"id_client": ["C1", "C1", "C2"], "nom": ["Alice", "Alice M.", "Karim"]})
try:
    commandes.merge(clients, on="id_client", validate="many_to_one")
except pd.errors.MergeError as erreur:
    print("Fusion refusée :", str(erreur).splitlines()[0])
```

```text
Fusion refusée : Merge keys are not unique in right dataset; not a many-to-one merge
```

Le message complet de `MergeError` liste aussi les clés en double. Ici, on l'intercepte avec `try` / `except` pour n'afficher que la première ligne.

## concat : empiler des tables

`pd.concat` reçoit une **liste** de DataFrame et les met bout à bout. C'est l'outil pour réunir des fichiers de même structure, par exemple un export par mois. `ignore_index=True` renumérote les lignes ; `keys` permet de garder la trace de l'origine.

```python
import pandas as pd

janvier = pd.DataFrame({"produit": ["Thé vert", "Matcha"], "quantite": [10, 2]})
fevrier = pd.DataFrame({"produit": ["Thé vert", "Infusion"], "quantite": [7, 5]})
print(pd.concat([janvier, fevrier], ignore_index=True))

tout = pd.concat([janvier, fevrier], keys=["janv", "fevr"], names=["mois", "ligne"])
print(tout.reset_index(level="mois"))
```

```text
    produit  quantite
0  Thé vert        10
1    Matcha         2
2  Thé vert         7
3  Infusion         5
       mois   produit  quantite
ligne
0      janv  Thé vert        10
1      janv    Matcha         2
0      fevr  Thé vert         7
1      fevr  Infusion         5
```

Si les colonnes diffèrent, `concat` les réunit toutes et complète par `NaN`. Avec `axis=1`, il colle les tables **côte à côte** en alignant les index.

```python
import pandas as pd

a = pd.DataFrame({"produit": ["Thé vert"], "quantite": [10]})
b = pd.DataFrame({"produit": ["Chaï"], "quantite": [3], "promo": [True]})
print(pd.concat([a, b], ignore_index=True))
```

```text
    produit  quantite promo
0  Thé vert        10   NaN
1      Chaï         3  True
```

> Pour réunir de nombreux fichiers, construisez une liste de DataFrame dans une boucle, puis appelez `pd.concat` **une seule fois** à la fin : c'est bien plus efficace que de concaténer à chaque tour.

## À retenir

- `merge` relie deux tables par une clé ; par défaut, jointure interne (`how="inner"`).
- `how="left"` enrichit une table principale sans perdre de lignes ; `indicator=True` montre l'origine de chaque ligne.
- `left_on` / `right_on` pour des clés de noms différents, `suffixes` pour les colonnes homonymes.
- Des clés en double multiplient les lignes : vérifiez avec `validate` et comptez les lignes avant / après.
- `pd.concat([...])` empile des tables de même structure ; `ignore_index=True` renumérote.

## Exercices

### Exercice 1 — Enrichir les ventes

Ajoutez à chaque vente le nom et la catégorie du produit, sans perdre de vente, puis listez les ventes dont le produit est inconnu du catalogue.

```solution-python
import pandas as pd

ventes = pd.DataFrame({"code": ["TV01", "IN03", "XX00", "TV01"], "quantite": [3, 1, 2, 5]})
catalogue = pd.DataFrame({
    "code": ["TV01", "IN03", "MA05"],
    "produit": ["Thé vert", "Infusion", "Matcha"],
    "categorie": ["thé", "infusion", "thé"],
})
enrichi = ventes.merge(catalogue, on="code", how="left", validate="many_to_one")
print(enrichi)
print(enrichi[enrichi["produit"].isna()])
```

```text
   code  quantite   produit categorie
0  TV01         3  Thé vert       thé
1  IN03         1  Infusion  infusion
2  XX00         2       NaN       NaN
3  TV01         5  Thé vert       thé
   code  quantite produit categorie
2  XX00         2     NaN       NaN
```

### Exercice 2 — Produits jamais vendus

Avec les mêmes tables, trouvez les produits du catalogue qui n'apparaissent dans aucune vente (indice : `how="left"` depuis le catalogue et `indicator=True`).

```solution-python
import pandas as pd

ventes = pd.DataFrame({"code": ["TV01", "IN03", "XX00", "TV01"], "quantite": [3, 1, 2, 5]})
catalogue = pd.DataFrame({
    "code": ["TV01", "IN03", "MA05"],
    "produit": ["Thé vert", "Infusion", "Matcha"],
})
codes_vendus = ventes[["code"]].drop_duplicates()
fusion = catalogue.merge(codes_vendus, on="code", how="left", indicator=True)
print(fusion.loc[fusion["_merge"] == "left_only", "produit"].tolist())
```

```text
['Matcha']
```

### Exercice 3 — Trois magasins

Empilez les ventes de trois magasins en gardant le nom du magasin dans une colonne `magasin`, puis calculez la quantité totale par magasin.

```solution-python
import pandas as pd

lyon = pd.DataFrame({"produit": ["Thé vert", "Matcha"], "quantite": [10, 2]})
paris = pd.DataFrame({"produit": ["Thé vert"], "quantite": [15]})
lille = pd.DataFrame({"produit": ["Infusion", "Matcha"], "quantite": [4, 1]})
tout = pd.concat([
    lyon.assign(magasin="Lyon"),
    paris.assign(magasin="Paris"),
    lille.assign(magasin="Lille"),
], ignore_index=True)
print(tout)
print(tout.groupby("magasin")["quantite"].sum())
```

```text
    produit  quantite magasin
0  Thé vert        10    Lyon
1    Matcha         2    Lyon
2  Thé vert        15   Paris
3  Infusion         4   Lille
4    Matcha         1   Lille
magasin
Lille     5
Lyon     12
Paris    15
Name: quantite, dtype: int64
```
"""

M4_L3 = r"""
## Du format long au tableau croisé

Les données brutes sont généralement au format **long** : une ligne par événement (une vente, une mesure). Pour les présenter, on préfère souvent un **tableau croisé** : une catégorie en lignes, une autre en colonnes, et une valeur agrégée à chaque intersection. C'est l'équivalent du « tableau croisé dynamique » des tableurs.

```python
import pandas as pd

ventes = pd.DataFrame({
    "mois": ["janv", "janv", "janv", "fevr", "fevr", "fevr", "fevr"],
    "ville": ["Lyon", "Paris", "Lyon", "Lyon", "Paris", "Paris", "Lille"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "montant": [19.5, 29.5, 8.4, 39.0, 16.8, 24.0, 6.5],
})
tableau = ventes.pivot_table(index="ville", columns="mois", values="montant", aggfunc="sum")
print(tableau)
```

```text
mois   fevr  janv
ville
Lille   6.5   NaN
Lyon   39.0  27.9
Paris  40.8  29.5
```

`pivot_table` regroupe les lignes selon `index` et `columns`, puis applique `aggfunc` (`"mean"` par défaut, d'où l'intérêt de toujours le préciser) à la colonne `values`. Lille n'a rien vendu en janvier : la case vaut `NaN`.

Les colonnes apparaissent dans l'ordre **alphabétique** (`fevr` avant `janv`). Pour un ordre chronologique, sélectionnez les colonnes dans l'ordre voulu, ou utilisez de vraies dates (module 5).

## Les options utiles de pivot_table

| Paramètre | Effet |
|---|---|
| `fill_value=0` | remplace les cases vides |
| `margins=True` | ajoute des totaux (ligne et colonne `All`) |
| `margins_name="Total"` | renomme ces totaux |
| `aggfunc=["sum", "count"]` | plusieurs agrégations |
| `index=["a", "b"]` | plusieurs niveaux de lignes |

```python
import pandas as pd

ventes = pd.DataFrame({
    "mois": ["janv", "janv", "janv", "fevr", "fevr", "fevr", "fevr"],
    "ville": ["Lyon", "Paris", "Lyon", "Lyon", "Paris", "Paris", "Lille"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "montant": [19.5, 29.5, 8.4, 39.0, 16.8, 24.0, 6.5],
})
tableau = ventes.pivot_table(
    index="ville",
    columns="categorie",
    values="montant",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Total",
)
print(tableau)
```

```text
categorie  infusion    thé  Total
ville
Lille           0.0    6.5    6.5
Lyon            8.4   58.5   66.9
Paris          16.8   53.5   70.3
Total          25.2  118.5  143.7
```

> Un tableau croisé est fait pour être **lu** par un humain. Pour poursuivre les calculs, il est souvent plus simple de rester au format long et d'utiliser `groupby`. Les deux approches donnent les mêmes nombres : `pivot_table` n'est qu'une mise en forme d'un `groupby`.

```python
import pandas as pd

ventes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Lyon", "Paris", "Paris", "Lille"],
    "categorie": ["thé", "thé", "infusion", "thé", "infusion", "thé", "thé"],
    "montant": [19.5, 29.5, 8.4, 39.0, 16.8, 24.0, 6.5],
})
print(ventes.groupby(["ville", "categorie"])["montant"].sum().unstack(fill_value=0))
```

```text
categorie  infusion   thé
ville
Lille           0.0   6.5
Lyon            8.4  58.5
Paris          16.8  53.5
```

`unstack` fait passer le dernier niveau de l'index (ici `categorie`) en colonnes ; `stack` fait l'inverse.

## crosstab : compter des combinaisons

`pd.crosstab` compte le nombre de lignes pour chaque combinaison de deux colonnes. Avec `normalize`, il donne des proportions : `"index"` pour des pourcentages par ligne, `"columns"` par colonne, `"all"` sur le total.

```python
import pandas as pd

commandes = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Paris", "Paris", "Lille"],
    "paiement": ["carte", "carte", "espèces", "carte", "virement", "carte"],
})
print(pd.crosstab(commandes["ville"], commandes["paiement"]))
print((pd.crosstab(commandes["ville"], commandes["paiement"], normalize="index") * 100).round(1))
```

```text
paiement  carte  espèces  virement
ville
Lille         1        0         0
Lyon          1        1         0
Paris         2        0         1
paiement  carte  espèces  virement
ville
Lille     100.0      0.0       0.0
Lyon       50.0     50.0       0.0
Paris      66.7      0.0      33.3
```

Chaque ligne du second tableau totalise 100 % : on lit par exemple que la moitié des commandes de Lyon sont payées en espèces.

## pivot : remodeler sans agréger

`pivot` réorganise un tableau sans calcul : chaque couple (ligne, colonne) doit être **unique**. Il convient à des données déjà agrégées, par exemple un relevé mensuel :

```python
import pandas as pd

releve = pd.DataFrame({
    "magasin": ["Lyon", "Lyon", "Paris", "Paris"],
    "trimestre": ["T1", "T2", "T1", "T2"],
    "ca": [1200, 1350, 2100, 1980],
})
print(releve.pivot(index="magasin", columns="trimestre", values="ca"))
```

```text
trimestre    T1    T2
magasin
Lyon       1200  1350
Paris      2100  1980
```

Si un couple apparaît deux fois, `pivot` refuse de choisir et lève une erreur ; utilisez alors `pivot_table` avec une fonction d'agrégation.

```python
import pandas as pd

releve = pd.DataFrame({
    "magasin": ["Lyon", "Lyon", "Lyon"],
    "trimestre": ["T1", "T1", "T2"],
    "ca": [1200, 300, 1350],
})
releve.pivot(index="magasin", columns="trimestre", values="ca")
```

```text
ValueError: Index contains duplicate entries, cannot reshape
```

## melt : revenir au format long

`melt` fait l'opération inverse : il transforme des colonnes en lignes. C'est utile quand un fichier arrive « en largeur » (une colonne par mois, par exemple), alors que `groupby`, les filtres et les graphiques fonctionnent mieux au format long.

```python
import pandas as pd

large = pd.DataFrame({
    "magasin": ["Lyon", "Paris"],
    "T1": [1200, 2100],
    "T2": [1350, 1980],
})
long = large.melt(id_vars="magasin", var_name="trimestre", value_name="ca")
print(long)
print(long.groupby("trimestre")["ca"].sum())
```

```text
  magasin trimestre    ca
0    Lyon        T1  1200
1   Paris        T1  2100
2    Lyon        T2  1350
3   Paris        T2  1980
trimestre
T1    3300
T2    3330
Name: ca, dtype: int64
```

| Fonction | De… | Vers… | Agrège ? |
|---|---|---|---|
| `pivot_table` | long | large | oui (`aggfunc`) |
| `pivot` | long | large | non (couples uniques) |
| `crosstab` | deux colonnes | tableau de comptages | oui (comptage) |
| `melt` | large | long | non |

## À retenir

- Un tableau croisé place une catégorie en lignes, une autre en colonnes, et une valeur agrégée à l'intersection.
- `pivot_table(index=..., columns=..., values=..., aggfunc="sum")` : précisez toujours `aggfunc` ; `fill_value` et `margins` améliorent la lecture.
- `groupby(...).sum().unstack()` donne le même résultat que `pivot_table`.
- `pd.crosstab` compte des combinaisons, `normalize` les convertit en proportions.
- `pivot` remodèle sans agréger (couples uniques) ; `melt` repasse du format large au format long.

## Exercices

### Exercice 1 — Quantités par produit et par jour

Construisez le tableau des quantités vendues avec les produits en lignes et les jours en colonnes, cases vides à 0 et totaux nommés `Total`.

```solution-python
import pandas as pd

ventes = pd.DataFrame({
    "jour": ["lun", "lun", "mar", "mar", "mar", "mer"],
    "produit": ["Thé vert", "Matcha", "Thé vert", "Thé vert", "Infusion", "Matcha"],
    "quantite": [3, 1, 2, 4, 5, 2],
})
tableau = ventes.pivot_table(
    index="produit", columns="jour", values="quantite",
    aggfunc="sum", fill_value=0, margins=True, margins_name="Total",
)
print(tableau)
```

```text
jour      lun  mar  mer  Total
produit
Infusion    0    5    0      5
Matcha      1    0    2      3
Thé vert    3    6    0      9
Total       4   11    2     17
```

### Exercice 2 — Satisfaction par service

Calculez, pour chaque service, le pourcentage de réponses « oui » et « non » (arrondi à l'unité).

```solution-python
import pandas as pd

avis = pd.DataFrame({
    "service": ["livraison", "livraison", "accueil", "accueil", "accueil", "livraison", "livraison"],
    "satisfait": ["oui", "non", "oui", "oui", "non", "oui", "oui"],
})
print((pd.crosstab(avis["service"], avis["satisfait"], normalize="index") * 100).round())
```

```text
satisfait   non   oui
service
accueil    33.0  67.0
livraison  25.0  75.0
```

### Exercice 3 — Un export en largeur

Un tableur fournit une colonne par mois. Passez-le au format long, puis trouvez le mois au plus fort total.

```solution-python
import pandas as pd

large = pd.DataFrame({
    "produit": ["Thé vert", "Matcha", "Infusion"],
    "janv": [120, 30, 45],
    "fevr": [98, 41, 60],
    "mars": [130, 25, 52],
})
long = large.melt(id_vars="produit", var_name="mois", value_name="quantite")
totaux = long.groupby("mois")["quantite"].sum()
print(totaux)
print("Meilleur mois :", totaux.idxmax())
```

```text
mois
fevr    199
janv    195
mars    207
Name: quantite, dtype: int64
Meilleur mois : mars
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Dates, visualisation et projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi un type dédié aux dates ?

Une date stockée comme du texte (`"03/03/2025"`) ne permet ni de trier correctement, ni de calculer une durée, ni de regrouper par mois. pandas fournit un type spécialisé, `datetime64`, et des outils pour en tirer parti. Une date seule est un `Timestamp`, une durée un `Timedelta`.

## Convertir du texte en dates : pd.to_datetime

`pd.to_datetime` convertit une colonne de texte en dates. Indiquez le format quand il est connu : c'est plus sûr et plus rapide. Les codes de format les plus courants sont `%d` (jour), `%m` (mois), `%Y` (année sur 4 chiffres), `%H` (heure) et `%M` (minutes).

```python
import pandas as pd

commandes = pd.DataFrame({
    "num": [1, 2, 3, 4],
    "date": ["03/03/2025", "15/03/2025", "02/04/2025", "28/04/2025"],
    "montant": [42.0, 15.5, 88.0, 23.0],
})
commandes["date"] = pd.to_datetime(commandes["date"], format="%d/%m/%Y")
print(commandes)
print(commandes.dtypes)
```

```text
   num       date  montant
0    1 2025-03-03     42.0
1    2 2025-03-15     15.5
2    3 2025-04-02     88.0
3    4 2025-04-28     23.0
num                 int64
date       datetime64[us]
montant           float64
dtype: object
```

pandas affiche toujours les dates au format international `année-mois-jour`, quel que soit le format d'origine. Le `[us]` du type indique une précision à la microseconde.

> Sans `format` ni `dayfirst=True`, une date comme `03/04/2025` est ambiguë : 3 avril ou 4 mars ? Ne laissez jamais pandas deviner sur des dates françaises.

Comme `to_numeric`, `to_datetime` accepte `errors="coerce"` pour transformer les dates invalides en `NaT` (*Not a Time*) :

```python
import pandas as pd

dates = pd.Series(["2025-03-01", "2025-02-30", "inconnue"])
print(pd.to_datetime(dates, format="%Y-%m-%d", errors="coerce"))
```

```text
0   2025-03-01
1          NaT
2          NaT
dtype: datetime64[us]
```

Le 30 février n'existe pas : il devient `NaT`, comme le texte `inconnue`.

## Extraire des informations : l'accesseur dt

Une colonne de dates dispose de l'accesseur `.dt`, l'équivalent de `.str` pour le texte.

| Attribut / méthode | Résultat |
|---|---|
| `dt.year`, `dt.month`, `dt.day` | année, mois, jour |
| `dt.dayofweek` | jour de la semaine (0 = lundi … 6 = dimanche) |
| `dt.day_name()` | nom du jour (en anglais par défaut) |
| `dt.quarter` | trimestre (1 à 4) |
| `dt.to_period("M")` | la période mensuelle (`2025-03`) |
| `dt.date`, `dt.hour` | la date seule, l'heure |

```python
import pandas as pd

commandes = pd.DataFrame({
    "date": pd.to_datetime(["2025-03-03", "2025-03-15", "2025-04-02", "2025-04-28"]),
    "montant": [42.0, 15.5, 88.0, 23.0],
})
commandes["annee"] = commandes["date"].dt.year
commandes["mois"] = commandes["date"].dt.month
commandes["jour_sem"] = commandes["date"].dt.dayofweek
commandes["periode"] = commandes["date"].dt.to_period("M")
print(commandes)
jours = {0: "lundi", 1: "mardi", 2: "mercredi", 3: "jeudi", 4: "vendredi", 5: "samedi", 6: "dimanche"}
print(commandes["jour_sem"].map(jours).tolist())
```

```text
        date  montant  annee  mois  jour_sem  periode
0 2025-03-03     42.0   2025     3         0  2025-03
1 2025-03-15     15.5   2025     3         5  2025-03
2 2025-04-02     88.0   2025     4         2  2025-04
3 2025-04-28     23.0   2025     4         0  2025-04
['lundi', 'samedi', 'mercredi', 'lundi']
```

`day_name()` renvoie des noms anglais (`Monday`…) ; un dictionnaire et `map` donnent des noms français sans dépendre de la configuration de l'ordinateur.

## Calculer avec des dates

Soustraire deux dates donne une durée (`Timedelta`). `dt.days` en extrait le nombre de jours. On peut aussi ajouter une durée à une date avec `pd.Timedelta` ou `pd.DateOffset`.

```python
import pandas as pd

livraisons = pd.DataFrame({
    "commande": pd.to_datetime(["2025-03-03", "2025-03-15", "2025-04-02"]),
    "livraison": pd.to_datetime(["2025-03-06", "2025-03-22", "2025-04-04"]),
})
livraisons["delai"] = livraisons["livraison"] - livraisons["commande"]
livraisons["delai_jours"] = livraisons["delai"].dt.days
livraisons["relance"] = livraisons["commande"] + pd.Timedelta(days=30)
print(livraisons)
print("Délai moyen :", livraisons["delai_jours"].mean(), "jours")
```

```text
    commande  livraison  delai  delai_jours    relance
0 2025-03-03 2025-03-06 3 days            3 2025-04-02
1 2025-03-15 2025-03-22 7 days            7 2025-04-14
2 2025-04-02 2025-04-04 2 days            2 2025-05-02
Délai moyen : 4.0 jours
```

## Filtrer par période

Les comparaisons fonctionnent directement avec des dates écrites `"AAAA-MM-JJ"`. `between` sélectionne un intervalle, bornes incluses :

```python
import pandas as pd

commandes = pd.DataFrame({
    "date": pd.to_datetime(["2025-03-03", "2025-03-15", "2025-04-02", "2025-04-28"]),
    "montant": [42.0, 15.5, 88.0, 23.0],
})
print(commandes[commandes["date"] >= "2025-04-01"])
print(commandes[commandes["date"].between("2025-03-10", "2025-04-10")])
print(commandes[commandes["date"].dt.month == 3]["montant"].sum())
```

```text
        date  montant
2 2025-04-02     88.0
3 2025-04-28     23.0
        date  montant
1 2025-03-15     15.5
2 2025-04-02     88.0
57.5
```

Quand les dates forment l'**index**, `loc` accepte une date partielle : `df.loc["2025-03"]` sélectionne tout le mois de mars.

## Regrouper dans le temps : resample

`resample` est un `groupby` spécialisé pour les dates : il découpe le temps en intervalles réguliers. Il s'applique à un DataFrame dont l'index est une date (ou avec `on="colonne"`). Le code de fréquence choisit l'intervalle :

| Code | Intervalle |
|---|---|
| `"D"` | jour |
| `"W"` | semaine (se terminant le dimanche) |
| `"MS"` / `"ME"` | mois, étiqueté par son premier / dernier jour |
| `"QS"` / `"QE"` | trimestre, étiqueté par son premier / dernier jour |
| `"YS"` / `"YE"` | année, étiquetée par son premier / dernier jour |

```python
import pandas as pd

ventes = pd.DataFrame({
    "date": pd.to_datetime([
        "2025-01-05", "2025-01-20", "2025-02-03", "2025-02-14",
        "2025-02-27", "2025-04-02", "2025-04-18",
    ]),
    "montant": [42.0, 15.5, 88.0, 23.0, 61.0, 30.0, 12.5],
})
par_mois = ventes.resample("MS", on="date")["montant"].sum()
print(par_mois)
```

```text
date
2025-01-01     57.5
2025-02-01    172.0
2025-03-01      0.0
2025-04-01     42.5
Freq: MS, Name: montant, dtype: float64
```

Contrairement à `groupby`, `resample` crée **tous** les intervalles, y compris ceux sans données : mars apparaît avec 0. C'est indispensable pour tracer une courbe régulière.

Une autre approche, souvent plus lisible pour un rapport, consiste à grouper par période :

```python
import pandas as pd

ventes = pd.DataFrame({
    "date": pd.to_datetime(["2025-01-05", "2025-01-20", "2025-02-03", "2025-04-02"]),
    "montant": [42.0, 15.5, 88.0, 30.0],
})
print(ventes.groupby(ventes["date"].dt.to_period("M"))["montant"].sum())
```

```text
date
2025-01    57.5
2025-02    88.0
2025-04    30.0
Freq: M, Name: montant, dtype: float64
```

Ici, mars n'apparaît pas : `groupby` ne crée que les groupes présents dans les données.

## Moyenne mobile et date_range

`pd.date_range` génère une suite régulière de dates, utile pour fabriquer des exemples ou compléter un calendrier. `rolling(n).mean()` calcule une **moyenne mobile** sur `n` valeurs, qui lisse les variations d'un jour à l'autre :

```python
import pandas as pd

jours = pd.date_range("2025-03-01", periods=6, freq="D")
visites = pd.Series([120, 80, 150, 90, 160, 110], index=jours)
print(pd.DataFrame({"visites": visites, "moyenne_3j": visites.rolling(3).mean().round(1)}))
```

```text
            visites  moyenne_3j
2025-03-01      120         NaN
2025-03-02       80         NaN
2025-03-03      150       116.7
2025-03-04       90       106.7
2025-03-05      160       133.3
2025-03-06      110       120.0
```

Les deux premières valeurs sont `NaN`, car il faut 3 jours de données pour calculer la première moyenne.

## À retenir

- `pd.to_datetime(..., format="%d/%m/%Y")` convertit du texte en dates ; `errors="coerce"` donne `NaT` pour les dates invalides.
- L'accesseur `.dt` extrait année, mois, jour de la semaine, période (`to_period("M")`).
- Une différence de dates est un `Timedelta` ; `.dt.days` donne le nombre de jours.
- On filtre avec des comparaisons (`>= "2025-04-01"`) ou `between`.
- `resample("MS", on="date")` regroupe par intervalles réguliers, y compris vides ; `rolling(n).mean()` lisse une série.

## Exercices

### Exercice 1 — Ventes du week-end

Convertissez les dates puis calculez le montant total des ventes réalisées le samedi ou le dimanche.

```solution-python
import pandas as pd

ventes = pd.DataFrame({
    "date": ["01/03/2025", "02/03/2025", "03/03/2025", "08/03/2025"],
    "montant": [30.0, 45.0, 12.0, 20.0],
})
ventes["date"] = pd.to_datetime(ventes["date"], format="%d/%m/%Y")
week_end = ventes["date"].dt.dayofweek >= 5
print(ventes.loc[week_end, "montant"].sum())
```

```text
95.0
```

### Exercice 2 — Ancienneté des clients

Calculez l'ancienneté en jours de chaque client au 1er juin 2025, puis affichez les clients inscrits depuis plus de 100 jours.

```solution-python
import pandas as pd

clients = pd.DataFrame({
    "nom": ["Alice", "Karim", "Julie"],
    "inscription": pd.to_datetime(["2025-01-10", "2025-04-20", "2024-11-02"]),
})
reference = pd.Timestamp("2025-06-01")
clients["anciennete"] = (reference - clients["inscription"]).dt.days
print(clients)
print(clients.loc[clients["anciennete"] > 100, "nom"].tolist())
```

```text
     nom inscription  anciennete
0  Alice  2025-01-10         142
1  Karim  2025-04-20          42
2  Julie  2024-11-02         211
['Alice', 'Julie']
```

### Exercice 3 — Chiffre d'affaires hebdomadaire

À partir de ces ventes quotidiennes, calculez le total par semaine avec `resample("W", on="date")`.

```solution-python
import pandas as pd

ventes = pd.DataFrame({
    "date": pd.date_range("2025-03-03", periods=10, freq="D"),
    "montant": [10, 20, 15, 30, 25, 40, 35, 12, 18, 22],
})
print(ventes.resample("W", on="date")["montant"].sum())
```

```text
date
2025-03-09    175
2025-03-16     52
Freq: W-SUN, Name: montant, dtype: int64
```
"""

M5_L2 = r"""
## Un graphique pour comprendre, pas pour décorer

Un tableau de chiffres montre des valeurs ; un graphique montre une **forme** : une tendance, un pic, une comparaison, une répartition. pandas permet de tracer un graphique en une ligne grâce à la méthode `plot`, qui s'appuie sur la bibliothèque **matplotlib** (à installer avec `pip install matplotlib`).

Cette leçon présente le **principe** : quel graphique choisir et comment le produire rapidement pour explorer vos données. Pour des graphiques soignés et publiés, vous approfondirez matplotlib ou des bibliothèques comme seaborn ou plotly.

## Le principe de df.plot

`serie.plot()` ou `df.plot()` trace les valeurs en fonction de l'index. Le paramètre `kind` choisit le type de graphique, et la méthode renvoie un objet `Axes` de matplotlib, que l'on utilise pour ajouter un titre ou des étiquettes d'axes.

```python
import matplotlib
matplotlib.use("Agg")  # dessine dans un fichier, sans ouvrir de fenêtre
import matplotlib.pyplot as plt
import pandas as pd

ventes_mois = pd.Series(
    [520.0, 610.5, 480.0, 700.0, 755.5, 690.0],
    index=["janv", "févr", "mars", "avr", "mai", "juin"],
)
ax = ventes_mois.plot(kind="line", marker="o", title="Chiffre d'affaires mensuel")
ax.set_xlabel("Mois")
ax.set_ylabel("CA (€)")
plt.tight_layout()
plt.savefig("ca_mensuel.png")
print("Graphique enregistré :", type(ax).__name__)
```

```text
Graphique enregistré : Axes
```

Quelques explications sur ce code :

- `matplotlib.use("Agg")` demande à matplotlib de dessiner dans un fichier. Dans un script lancé sur votre ordinateur, vous pouvez l'omettre et appeler `plt.show()` pour ouvrir une fenêtre ;
- dans un **notebook Jupyter**, le graphique s'affiche directement sous la cellule, sans `show()` ni `savefig` ;
- `tight_layout()` ajuste les marges pour que les étiquettes ne soient pas coupées ;
- `savefig` enregistre l'image (PNG, SVG ou PDF selon l'extension).

## Quel graphique pour quelle question ?

| Question | Graphique | `kind=` |
|---|---|---|
| Comment évolue une valeur dans le temps ? | courbe | `"line"` |
| Comment se comparent des catégories ? | barres | `"bar"` ou `"barh"` (horizontales) |
| Comment se répartissent les valeurs ? | histogramme | `"hist"` |
| Y a-t-il des valeurs extrêmes ? | boîte à moustaches | `"box"` |
| Deux mesures sont-elles liées ? | nuage de points | `"scatter"` |
| Quelle part représente chaque catégorie ? | barres (ou secteurs, avec peu de catégories) | `"bar"`, `"pie"` |

> Pour comparer des catégories, préférez les barres aux secteurs (« camemberts ») : l'œil compare bien mieux des longueurs que des angles. Triez les barres pour faciliter la lecture.

## Barres : comparer des catégories

Le cas le plus courant : un `groupby` suivi d'un graphique en barres. On trie le résultat pour que la lecture soit immédiate.

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["Thé vert", "Matcha", "Infusion", "Thé vert", "Rooibos", "Infusion", "Thé vert"],
    "montant": [19.5, 36.0, 8.4, 26.0, 15.0, 12.6, 13.0],
})
ca_produit = ventes.groupby("produit")["montant"].sum().sort_values()
print(ca_produit)

ax = ca_produit.plot(kind="barh", color="steelblue", title="CA par produit")
ax.set_xlabel("CA (€)")
plt.tight_layout()
plt.savefig("ca_produit.png")
```

```text
produit
Rooibos     15.0
Infusion    21.0
Matcha      36.0
Thé vert    58.5
Name: montant, dtype: float64
```

Les barres horizontales (`barh`) laissent de la place aux noms de catégories longs.

## Plusieurs séries sur un même graphique

Un DataFrame trace une série par colonne, avec une légende automatique. Un tableau croisé (leçon précédente du module 4) se prête donc directement à un graphique :

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ventes = pd.DataFrame({
    "mois": ["janv", "janv", "févr", "févr", "mars", "mars"],
    "ville": ["Lyon", "Paris", "Lyon", "Paris", "Lyon", "Paris"],
    "ca": [320.0, 410.0, 290.0, 460.0, 350.0, 430.0],
})
tableau = ventes.pivot_table(index="mois", columns="ville", values="ca", aggfunc="sum")
tableau = tableau.loc[["janv", "févr", "mars"]]  # ordre chronologique
print(tableau)

ax = tableau.plot(kind="bar", rot=0, title="CA par mois et par ville")
ax.set_ylabel("CA (€)")
plt.tight_layout()
plt.savefig("ca_mois_ville.png")
```

```text
ville   Lyon  Paris
mois
janv   320.0  410.0
févr   290.0  460.0
mars   350.0  430.0
```

`rot=0` garde les étiquettes de l'axe horizontal droites. Avec `stacked=True`, les barres seraient empilées pour montrer aussi le total.

## Histogramme et boîte à moustaches : la distribution

Pour comprendre comment se répartissent des valeurs (des montants de commande, des âges…), l'**histogramme** compte combien de valeurs tombent dans chaque intervalle (`bins`). La **boîte à moustaches** résume la médiane, les quartiles et signale les valeurs extrêmes par des points isolés.

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

paniers = pd.Series([12, 18, 22, 25, 25, 28, 31, 33, 35, 38, 41, 45, 52, 58, 140])
print(paniers.describe().round(1))

fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
paniers.plot(kind="hist", bins=8, ax=axes[0], title="Histogramme")
paniers.plot(kind="box", ax=axes[1], title="Boîte à moustaches")
plt.tight_layout()
plt.savefig("paniers.png")
```

```text
count     15.0
mean      40.2
std       30.3
min       12.0
25%       25.0
50%       33.0
75%       43.0
max      140.0
dtype: float64
```

`plt.subplots(1, 2)` crée une figure avec deux zones de dessin côte à côte, et le paramètre `ax` indique à pandas où tracer chaque graphique. Le panier de 140 € apparaîtra comme un point isolé sur la boîte à moustaches : une valeur extrême à examiner (erreur de saisie ou gros client ?).

## Nuage de points : une relation entre deux mesures

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

magasins = pd.DataFrame({
    "surface_m2": [40, 55, 70, 85, 100, 120],
    "ca_mensuel": [6.1, 7.8, 9.0, 11.2, 12.0, 14.5],
})
print(round(magasins["surface_m2"].corr(magasins["ca_mensuel"]), 3))

ax = magasins.plot(kind="scatter", x="surface_m2", y="ca_mensuel", title="Surface et CA")
ax.set_ylabel("CA mensuel (k€)")
plt.tight_layout()
plt.savefig("surface_ca.png")
```

```text
0.996
```

`corr` calcule le coefficient de corrélation linéaire, entre -1 et 1 : proche de 1, les deux mesures augmentent ensemble. Une corrélation ne prouve pas une causalité : le graphique aide à formuler une hypothèse, pas à la démontrer.

## Bonnes pratiques

- Un graphique répond à **une** question : donnez-lui un titre qui l'énonce.
- Nommez les axes et indiquez les **unités** (€, k€, %).
- Triez les barres ; respectez l'ordre chronologique pour le temps.
- Commencez l'axe des barres à zéro (c'est le cas par défaut avec pandas) : un axe tronqué exagère les écarts.
- Pour explorer, faites vite et beaucoup ; pour présenter, faites peu et soigné.

## À retenir

- `serie.plot(kind=...)` et `df.plot(kind=...)` tracent un graphique en une ligne, grâce à matplotlib.
- La méthode renvoie un `Axes` : `set_title`, `set_xlabel`, `set_ylabel` complètent le graphique ; `plt.savefig` l'enregistre.
- Courbe pour le temps, barres pour comparer, histogramme et boîte pour une distribution, nuage de points pour une relation.
- Un DataFrame trace une série par colonne : un tableau croisé se visualise directement.
- Titre, axes nommés, unités, barres triées : un bon graphique se lit en quelques secondes.

## Exercices

### Exercice 1 — Choisir le bon graphique

Pour chaque question, indiquez le type de graphique adapté : (a) l'évolution du nombre de visiteurs jour après jour ; (b) la comparaison des ventes de 6 produits ; (c) la répartition des âges des clients ; (d) le lien entre le prix d'un produit et le nombre de ventes.

```solution-text
(a) Une courbe (kind="line") : l'axe horizontal représente le temps.
(b) Des barres (kind="bar" ou "barh"), triées par valeur.
(c) Un histogramme (kind="hist"), éventuellement complété d'une boîte à moustaches.
(d) Un nuage de points (kind="scatter") avec x="prix" et y="ventes".
```

### Exercice 2 — Quantités par catégorie

Calculez la quantité vendue par catégorie, triée par ordre décroissant, puis tracez-la en barres verticales avec un titre et un nom d'axe vertical, et enregistrez le graphique dans `quantites.png`.

```solution-python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ventes = pd.DataFrame({
    "categorie": ["thé", "infusion", "thé", "accessoire", "thé", "infusion"],
    "quantite": [5, 3, 2, 1, 4, 6],
})
qte = ventes.groupby("categorie")["quantite"].sum().sort_values(ascending=False)
print(qte)
ax = qte.plot(kind="bar", rot=0, title="Quantités vendues par catégorie")
ax.set_ylabel("Quantité")
plt.tight_layout()
plt.savefig("quantites.png")
```

```text
categorie
thé           11
infusion       9
accessoire     1
Name: quantite, dtype: int64
```

### Exercice 3 — Courbe hebdomadaire

Générez 28 jours de ventes avec `pd.date_range` et les montants fournis, regroupez-les par semaine avec `resample`, puis tracez la courbe des totaux hebdomadaires.

```solution-python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

montants = [12, 15, 9, 20, 25, 30, 28, 14, 16, 11, 22, 27, 35, 31,
            10, 18, 12, 24, 29, 33, 40, 15, 17, 13, 26, 30, 38, 42]
ventes = pd.DataFrame({"date": pd.date_range("2025-03-03", periods=28, freq="D"), "montant": montants})
hebdo = ventes.resample("W", on="date")["montant"].sum()
print(hebdo)
ax = hebdo.plot(marker="o", title="Ventes hebdomadaires")
ax.set_ylabel("Montant (€)")
plt.tight_layout()
plt.savefig("hebdo.png")
```

```text
date
2025-03-09    139
2025-03-16    156
2025-03-23    166
2025-03-30    181
Freq: W-SUN, Name: montant, dtype: int64
```
"""

M5_L3 = r"""
## Le projet

Vous êtes chargé·e d'analyser le premier trimestre 2025 d'une petite boutique fictive de thés, avec trois points de vente (Lyon, Paris, Lille). Le logiciel de caisse fournit un export CSV « à la française », imparfait comme souvent : un doublon, une quantité vide, une quantité illisible, des villes mal saisies et un code produit inconnu. Un second tableau, le catalogue, donne le nom et la catégorie de chaque produit.

Votre mission, en cinq étapes qui mobilisent toute la formation :

1. **charger** et inspecter les données (module 1) ;
2. **nettoyer** : doublons, types, texte, valeurs manquantes (module 3) ;
3. **enrichir** : fusion avec le catalogue, colonnes calculées, dates (modules 2, 4 et 5) ;
4. **analyser** : indicateurs, regroupements, tableau croisé (module 4) ;
5. **présenter** : un graphique et une synthèse chiffrée (module 5).

Chaque bloc de code est **autonome** : il reprend les données pour que vous puissiez l'exécuter seul.

## Étape 1 — Charger et inspecter

```python
import io
import pandas as pd

BRUT = '''date;num;code;quantite;prix_unitaire;ville
06/01/2025;1001;TV01;3;6,50;Lyon
06/01/2025;1001;MA05;1;12,00;Lyon
11/01/2025;1002;IN03;2;4,20; paris
11/01/2025;1002;IN03;2;4,20; paris
24/01/2025;1003;TN02;4;5,90;Lille
03/02/2025;1004;TV01;;6,50;Lyon
14/02/2025;1005;MA05;2;12,00;PARIS
14/02/2025;1005;TV01;5;6,50;PARIS
22/02/2025;1006;RB04;3;5,00;Lille
02/03/2025;1007;TV01;6;6,50;Paris
09/03/2025;1008;IN03;abc;4,20;Lyon
15/03/2025;1009;MA05;1;12,00;lyon
15/03/2025;1009;TN02;2;5,90;lyon
28/03/2025;1010;RB04;4;5,00;Paris
28/03/2025;1010;XX99;1;3,00;Paris
'''

brut = pd.read_csv(io.StringIO(BRUT), sep=";", decimal=",")
print(brut.shape)
print(brut.dtypes)
print(brut.isna().sum()[lambda s: s > 0])
print(brut["ville"].value_counts())
print(brut.duplicated().sum(), "doublon(s)")
```

```text
(15, 6)
date                 str
num                int64
code                 str
quantite             str
prix_unitaire    float64
ville                str
dtype: object
quantite    1
dtype: int64
ville
Lyon      4
Paris     3
 paris    2
Lille     2
PARIS     2
lyon      2
Name: count, dtype: int64
1 doublon(s)
```

Le diagnostic révèle quatre problèmes :

- la colonne `quantite` est du **texte** (`str`) au lieu d'un nombre : une valeur n'est pas numérique (`abc`), et une autre est vide ;
- la colonne `date` est du texte ;
- les villes sont écrites de plusieurs façons (`Paris`, `PARIS`, ` paris` avec un espace, `lyon`…) ;
- une ligne est un doublon exact.

`isna().sum()[lambda s: s > 0]` n'affiche que les colonnes qui ont au moins une valeur manquante : une `lambda` dans les crochets reçoit la série et renvoie un masque.

## Étape 2 — Nettoyer

Regroupons le nettoyage dans une fonction, appliquée avec `pipe`, et vérifions le nombre de lignes à chaque étape.

```python
import io
import pandas as pd

BRUT = '''date;num;code;quantite;prix_unitaire;ville
06/01/2025;1001;TV01;3;6,50;Lyon
06/01/2025;1001;MA05;1;12,00;Lyon
11/01/2025;1002;IN03;2;4,20; paris
11/01/2025;1002;IN03;2;4,20; paris
24/01/2025;1003;TN02;4;5,90;Lille
03/02/2025;1004;TV01;;6,50;Lyon
14/02/2025;1005;MA05;2;12,00;PARIS
14/02/2025;1005;TV01;5;6,50;PARIS
22/02/2025;1006;RB04;3;5,00;Lille
02/03/2025;1007;TV01;6;6,50;Paris
09/03/2025;1008;IN03;abc;4,20;Lyon
15/03/2025;1009;MA05;1;12,00;lyon
15/03/2025;1009;TN02;2;5,90;lyon
28/03/2025;1010;RB04;4;5,00;Paris
28/03/2025;1010;XX99;1;3,00;Paris
'''


def nettoyer(df):
    df = df.drop_duplicates()
    df = df.assign(
        date=pd.to_datetime(df["date"], format="%d/%m/%Y"),
        ville=df["ville"].str.strip().str.title(),
        quantite=pd.to_numeric(df["quantite"], errors="coerce"),
    )
    rejets = df[df["quantite"].isna()]
    print("Lignes rejetées (quantité invalide) :", rejets["num"].tolist())
    df = df.dropna(subset=["quantite"])
    return df.astype({"quantite": int}).reset_index(drop=True)


brut = pd.read_csv(io.StringIO(BRUT), sep=";", decimal=",")
ventes = brut.pipe(nettoyer)
print(len(brut), "lignes lues ->", len(ventes), "lignes propres")
print(ventes.dtypes)
print(ventes["ville"].value_counts())
```

```text
Lignes rejetées (quantité invalide) : [1004, 1008]
15 lignes lues -> 12 lignes propres
date             datetime64[us]
num                       int64
code                        str
quantite                  int64
prix_unitaire           float64
ville                       str
dtype: object
ville
Paris    6
Lyon     4
Lille    2
Name: count, dtype: int64
```

Les décisions prises sont **explicites** et **tracées** : le doublon est supprimé ; les commandes 1004 et 1008, dont la quantité est inconnue, sont écartées de l'analyse et listées (en entreprise, on les signalerait au magasin plutôt que d'inventer une quantité) ; les villes sont harmonisées ; dates et quantités ont enfin le bon type.

## Étapes 3 à 5 — Enrichir, analyser, présenter

Le script complet reprend le chargement et le nettoyage, puis ajoute :

- une fonction `enrichir` : jointure `left` avec le catalogue (avec `validate` pour garantir qu'un code produit n'y figure qu'une fois), remplacement des produits inconnus, calcul du chiffre d'affaires (`ca`) et du mois ;
- les indicateurs clés, les regroupements et un tableau croisé ;
- un graphique enregistré dans un fichier.

```python
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BRUT = '''date;num;code;quantite;prix_unitaire;ville
06/01/2025;1001;TV01;3;6,50;Lyon
06/01/2025;1001;MA05;1;12,00;Lyon
11/01/2025;1002;IN03;2;4,20; paris
11/01/2025;1002;IN03;2;4,20; paris
24/01/2025;1003;TN02;4;5,90;Lille
03/02/2025;1004;TV01;;6,50;Lyon
14/02/2025;1005;MA05;2;12,00;PARIS
14/02/2025;1005;TV01;5;6,50;PARIS
22/02/2025;1006;RB04;3;5,00;Lille
02/03/2025;1007;TV01;6;6,50;Paris
09/03/2025;1008;IN03;abc;4,20;Lyon
15/03/2025;1009;MA05;1;12,00;lyon
15/03/2025;1009;TN02;2;5,90;lyon
28/03/2025;1010;RB04;4;5,00;Paris
28/03/2025;1010;XX99;1;3,00;Paris
'''
CATALOGUE = pd.DataFrame({
    "code": ["TV01", "TN02", "IN03", "RB04", "MA05"],
    "produit": ["Thé vert", "Thé noir", "Infusion menthe", "Rooibos", "Matcha"],
    "categorie": ["thé", "thé", "infusion", "infusion", "thé"],
})


def nettoyer(df):
    df = df.drop_duplicates()
    df = df.assign(
        date=pd.to_datetime(df["date"], format="%d/%m/%Y"),
        ville=df["ville"].str.strip().str.title(),
        quantite=pd.to_numeric(df["quantite"], errors="coerce"),
    )
    df = df.dropna(subset=["quantite"])
    return df.astype({"quantite": int}).reset_index(drop=True)


def enrichir(df):
    df = df.merge(CATALOGUE, on="code", how="left", validate="many_to_one", indicator=True)
    inconnus = df.loc[df["_merge"] == "left_only", "code"].unique().tolist()
    print("Codes absents du catalogue :", inconnus)
    return df.drop(columns="_merge").assign(
        produit=df["produit"].fillna("Inconnu (" + df["code"] + ")"),
        categorie=df["categorie"].fillna("inconnue"),
        ca=df["quantite"] * df["prix_unitaire"],
        mois=df["date"].dt.to_period("M"),
    )


brut = pd.read_csv(io.StringIO(BRUT), sep=";", decimal=",")
ventes = brut.pipe(nettoyer).pipe(enrichir)
print(ventes[["num", "produit", "quantite", "ca", "ville", "mois"]].head())

# Indicateurs clés
ca_total = ventes["ca"].sum()
nb_commandes = ventes["num"].nunique()
panier_moyen = ventes.groupby("num")["ca"].sum().mean()
print(f"\nCA total : {ca_total:.2f} €")
print(f"Commandes : {nb_commandes}  |  panier moyen : {panier_moyen:.2f} €")

# Regroupements
ca_mois = ventes.groupby("mois")["ca"].sum().round(2)
print("\nCA par mois :")
print(ca_mois)
ca_cat = ventes.groupby("categorie")["ca"].sum()
print("\nPart du CA par catégorie (%) :")
print((ca_cat / ca_total * 100).round(1).sort_values(ascending=False))
print("\nTop 3 des produits :")
print(ventes.groupby("produit")["ca"].sum().nlargest(3).round(2))

# Tableau croisé ville x mois
croise = ventes.pivot_table(
    index="ville", columns="mois", values="ca",
    aggfunc="sum", fill_value=0, margins=True, margins_name="Total",
).round(2)
print("\nCA par ville et par mois :")
print(croise)

# Graphique
ax = ca_mois.plot(kind="bar", rot=0, color="steelblue", title="CA mensuel — 1er trimestre 2025")
ax.set_xlabel("Mois")
ax.set_ylabel("CA (€)")
plt.tight_layout()
plt.savefig("ca_trimestre.png")
print("\nGraphique enregistré : ca_trimestre.png")
```

```text
Codes absents du catalogue : ['XX99']
    num          produit  quantite    ca  ville     mois
0  1001         Thé vert         3  19.5   Lyon  2025-01
1  1001           Matcha         1  12.0   Lyon  2025-01
2  1002  Infusion menthe         2   8.4  Paris  2025-01
3  1003         Thé noir         4  23.6  Lille  2025-01
4  1005           Matcha         2  24.0  Paris  2025-02

CA total : 220.80 €
Commandes : 8  |  panier moyen : 27.60 €

CA par mois :
mois
2025-01    63.5
2025-02    71.5
2025-03    85.8
Freq: M, Name: ca, dtype: float64

Part du CA par catégorie (%) :
categorie
thé         79.0
infusion    19.7
inconnue     1.4
Name: ca, dtype: float64

Top 3 des produits :
produit
Thé vert    91.0
Matcha      48.0
Thé noir    35.4
Name: ca, dtype: float64

CA par ville et par mois :
mois   2025-01  2025-02  2025-03  Total
ville
Lille     23.6     15.0      0.0   38.6
Lyon      31.5      0.0     23.8   55.3
Paris      8.4     56.5     62.0  126.9
Total     63.5     71.5     85.8  220.8

Graphique enregistré : ca_trimestre.png
```

## Lire les résultats

Un bon rapport ne s'arrête pas aux chiffres : il les **interprète**, avec prudence.

- **Tendance** : le chiffre d'affaires progresse chaque mois (63,50 €, puis 71,50 €, puis 85,80 €). Sur trois mois et huit commandes analysées, c'est un signal encourageant, pas une preuve.
- **Catégories** : les thés représentent 79 % du CA, les infusions près de 20 % ; le produit inconnu pèse 1,4 %.
- **Produits** : le thé vert arrive largement en tête (91 €), devant le matcha (48 €) et le thé noir (35,40 €).
- **Villes** : Paris réalise plus de la moitié du CA du trimestre (126,90 € sur 220,80 €), surtout en février et en mars. Le `0` de Lyon en février s'explique en partie par la qualité des données : la commande 1004, passée à Lyon début février, a été écartée faute de quantité. Lille n'a rien vendu en mars : la question mérite d'être posée au magasin (fermeture ? export incomplet ?).
- **Qualité des données** : 2 commandes sur 10 ont été écartées pour quantité invalide, et un code produit (`XX99`) est inconnu du catalogue. Les résultats sont donc des **minorants** : à signaler en tête du rapport.

> Avant de présenter un chiffre, vérifiez-le par un second chemin. Par exemple, le total de la ligne `Total` du tableau croisé doit être égal au CA total calculé avec `sum()` : ici, 220,80 € dans les deux cas.

## À retenir

- Une analyse suit un enchaînement reproductible : charger, nettoyer, enrichir, analyser, présenter.
- Des fonctions (`nettoyer`, `enrichir`) appelées avec `pipe` rendent le traitement lisible et réutilisable sur l'export du trimestre suivant.
- Chaque décision de nettoyage est explicite et tracée (lignes rejetées, codes inconnus).
- `validate` et `indicator` sécurisent les fusions ; des contrôles croisés (total du tableau = total général) sécurisent les chiffres.
- Les conclusions s'accompagnent de leurs limites : volume, période, qualité des données.

## Pour aller plus loin

### Défi 1 — Le meilleur jour de la semaine

À partir des ventes propres, calculez le CA par jour de la semaine (en français), trié par ordre décroissant. Pour rester autonome, ce bloc repart d'un extrait déjà nettoyé.

```solution-python
import pandas as pd

ventes = pd.DataFrame({
    "date": pd.to_datetime(["2025-01-06", "2025-01-11", "2025-01-24", "2025-02-14",
                            "2025-02-22", "2025-03-02", "2025-03-15", "2025-03-28"]),
    "ca": [31.5, 8.4, 23.6, 56.5, 15.0, 39.0, 23.8, 23.0],
})
jours = {0: "lundi", 1: "mardi", 2: "mercredi", 3: "jeudi", 4: "vendredi", 5: "samedi", 6: "dimanche"}
ventes["jour"] = ventes["date"].dt.dayofweek.map(jours)
print(ventes.groupby("jour")["ca"].sum().sort_values(ascending=False))
```

```text
jour
vendredi    103.1
samedi       47.2
dimanche     39.0
lundi        31.5
Name: ca, dtype: float64
```

### Défi 2 — Exporter le rapport

Écrivez le tableau croisé et le CA par produit dans un classeur Excel de deux feuilles (en mémoire avec `io.BytesIO`, ou dans un fichier `rapport_t1.xlsx` sur votre ordinateur), puis relisez la liste des feuilles.

```solution-python
import io
import pandas as pd

croise = pd.DataFrame(
    {"2025-01": [23.6, 31.5, 8.4], "2025-02": [15.0, 0.0, 56.5], "2025-03": [0.0, 23.8, 62.0]},
    index=pd.Index(["Lille", "Lyon", "Paris"], name="ville"),
)
ca_produit = pd.Series({"Thé vert": 91.0, "Matcha": 48.0, "Thé noir": 35.4}, name="ca")

classeur = io.BytesIO()
with pd.ExcelWriter(classeur) as writer:
    croise.to_excel(writer, sheet_name="Villes x mois")
    ca_produit.to_excel(writer, sheet_name="Produits")
classeur.seek(0)
print(list(pd.read_excel(classeur, sheet_name=None)))
```

```text
['Villes x mois', 'Produits']
```
"""

QUIZ_M3 = [
    ("single", "Comment compter les valeurs manquantes de chaque colonne d'un DataFrame df ?", None,
     ["df.count()", "df.isna().sum()", "df == None", "df.dropna()"], [1],
     "isna() renvoie un tableau de booléens (True pour une case manquante) ; sum() compte les True de chaque colonne."),
    ("true_false", "Par défaut, mean() renvoie NaN dès qu'une colonne contient une valeur manquante.", None,
     ["Vrai", "Faux"], [1],
     "Les méthodes statistiques ignorent les NaN (skipna=True par défaut) : la moyenne est calculée sur les seules valeurs présentes."),
    ("single", "Que fait df.dropna(subset=[\"email\"]) ?", None,
     ["Supprime la colonne email", "Remplace les emails manquants", "Supprime les lignes dont l'email est manquant", "Supprime toutes les lignes incomplètes"], [2],
     "subset limite le contrôle aux colonnes indiquées : seules les lignes sans email sont supprimées."),
    ("multiple", "Quelles stratégies de remplacement sont adaptées à leur cas ?", None,
     ["La médiane pour un montant contenant quelques valeurs extrêmes", "ffill pour des relevés de température successifs", "La moyenne pour une colonne de villes", "0 pour le nombre d'achats d'un client qui n'a rien acheté"], [0, 1, 3],
     "La médiane résiste aux valeurs extrêmes, ffill prolonge la dernière mesure connue et 0 a un sens clair pour une absence d'achat. Une moyenne n'existe pas pour du texte : on utiliserait la valeur la plus fréquente."),
    ("single", "Que renvoie pd.to_numeric(pd.Series([\"4\", \"trois\"]), errors=\"coerce\") ?", None,
     ["Une erreur ValueError", "[4.0, NaN]", "[4, 3]", "[\"4\", \"trois\"]"], [1],
     "errors=\"coerce\" convertit ce qui peut l'être et remplace le reste par NaN ; la présence de NaN donne des float64."),
    ("single", "Pourquoi \" Lyon\", \"lyon\" et \"LYON \" sont-ils comptés séparément par value_counts() ?", None,
     ["Ce sont des textes différents (espaces, casse)", "value_counts ignore les majuscules", "Il s'agit de valeurs manquantes", "value_counts ne fonctionne pas sur du texte"], [0],
     "Pour pandas, ce sont trois chaînes distinctes. str.strip() puis str.title() (ou lower()) les harmonisent."),
    ("single", "Quel type permet de garder des entiers dans une colonne qui contient des valeurs manquantes ?", None,
     ["int64", "float64", "str", "Int64"], [3],
     "Le type nullable Int64 (avec une majuscule) stocke des entiers et note les manques <NA>, alors que int64 ne peut pas contenir NaN."),
    ("single", "Que fait df.drop_duplicates(subset=[\"num\"], keep=\"last\") ?", None,
     ["Garde la dernière ligne de chaque numéro", "Supprime la dernière ligne du tableau", "Garde la première ligne de chaque numéro", "Supprime toutes les lignes dont le numéro est répété"], [0],
     "subset compare seulement la colonne num ; keep=\"last\" conserve la dernière occurrence de chaque numéro et supprime les précédentes."),
    ("multiple", "Quelles pratiques de nettoyage sont recommandées ?", None,
     ["Nettoyer le texte avant de chercher les doublons", "Compter les lignes avant et après chaque étape", "Remplacer silencieusement toute valeur bizarre par 0", "Garder une trace des lignes rejetées"], [0, 1, 3],
     "Nettoyer le texte révèle les doublons cachés, compter les lignes et tracer les rejets rend le traitement vérifiable. Remplacer sans le dire fausse les résultats sans laisser de trace."),
    ("single", "Que donne pd.Series([3, -2, 400]).clip(lower=0, upper=100).tolist() ?", None,
     ["[3, -2, 400]", "[3, 2, 100]", "[3, 0, 100]", "[0, 0, 100]"], [2],
     "clip ramène chaque valeur dans l'intervalle : -2 devient 0 (borne basse), 400 devient 100 (borne haute), 3 est inchangé."),
]

QUIZ_M4 = [
    ("single", "Que calcule df.groupby(\"ville\")[\"montant\"].sum() ?", None,
     ["La somme totale des montants", "La somme des montants pour chaque ville", "Le nombre de villes", "Le montant maximal par ville"], [1],
     "groupby divise les lignes par ville, sum additionne les montants de chaque groupe : une valeur par ville."),
    ("single", "Quelle différence entre size() et count() après un groupby ?", None,
     ["Aucune", "size compte les valeurs distinctes", "count compte les lignes, size les colonnes", "size compte toutes les lignes, count seulement les valeurs non manquantes"], [3],
     "size() compte les lignes de chaque groupe, manquantes comprises ; count() ne compte que les valeurs présentes."),
    ("single", "Que produit ventes.groupby(\"ville\").agg(ca=(\"montant\", \"sum\"), nb=(\"montant\", \"size\")) ?", None,
     ["Un DataFrame avec les colonnes ca et nb, une ligne par ville", "Une erreur", "Une Series nommée ca", "Le tableau d'origine avec deux colonnes en plus"], [0],
     "L'agrégation nommée crée une colonne par argument (ca et nb), avec une ligne par groupe."),
    ("multiple", "Comment obtenir des colonnes ordinaires au lieu d'un MultiIndex après groupby([\"ville\", \"categorie\"]) ?", None,
     ["Ajouter .reset_index() au résultat", "Passer as_index=False à groupby", "Ajouter .sort_values()", "Passer dropna=False"], [0, 1],
     "reset_index() transforme les niveaux d'index en colonnes ; as_index=False produit directement ce résultat. Trier ou garder les NaN ne change pas la structure."),
    ("single", "À quoi sert transform(\"sum\") dans df.groupby(\"ville\")[\"montant\"].transform(\"sum\") ?", None,
     ["Il trie les montants", "Il renvoie une seule ligne par ville", "Il renvoie, pour chaque ligne d'origine, le total de sa ville", "Il supprime les doublons"], [2],
     "transform calcule l'agrégat par groupe puis le recopie sur chaque ligne du groupe, aligné sur l'index d'origine : idéal pour calculer des parts."),
    ("single", "Commandes (4 lignes) et clients : un client de commande est absent de la table clients. Combien de lignes avec how=\"left\" (clés clients uniques) ?", None,
     ["3", "4", "5", "Cela dépend du nombre de clients"], [1],
     "La jointure left garde toutes les lignes de gauche ; avec des clés uniques à droite, il n'y a ni perte ni duplication : 4 lignes, dont une avec des NaN."),
    ("true_false", "Si une clé apparaît plusieurs fois dans les deux tables, merge peut produire plus de lignes qu'il n'y en avait au départ.", None,
     ["Vrai", "Faux"], [0],
     "merge crée toutes les combinaisons de lignes de même clé. validate=\"many_to_one\" (par exemple) détecte ce cas en levant une MergeError."),
    ("single", "Quel outil empile les exports de janvier, février et mars, de même structure ?", None,
     ["pd.merge", "pd.crosstab", "df.pivot", "pd.concat"], [3],
     "pd.concat met des DataFrame bout à bout ; merge relie des tables par une clé, crosstab compte des combinaisons, pivot remodèle."),
    ("multiple", "Quelles affirmations sur pivot_table sont exactes ?", None,
     ["Sans aggfunc, il calcule la moyenne", "fill_value remplace les cases vides", "margins=True ajoute des totaux", "Il exige que chaque couple ligne/colonne soit unique"], [0, 1, 2],
     "aggfunc vaut \"mean\" par défaut, fill_value et margins améliorent la lecture. C'est pivot (sans agrégation) qui exige des couples uniques, pas pivot_table."),
    ("single", "Que fait large.melt(id_vars=\"magasin\", var_name=\"trimestre\", value_name=\"ca\") ?", None,
     ["Transforme les colonnes de trimestres en lignes (format long)", "Calcule la somme par trimestre", "Fusionne deux tables", "Supprime la colonne magasin"], [0],
     "melt passe du format large au format long : chaque colonne autre que magasin devient une ligne avec son nom (trimestre) et sa valeur (ca)."),
]

QUIZ_M5 = [
    ("single", "Comment convertir correctement la colonne de textes \"03/04/2025\" (3 avril) en dates ?", None,
     ["pd.to_datetime(col)", "col.astype(\"date\")", "pd.to_datetime(col, format=\"%d/%m/%Y\")", "pd.to_numeric(col)"], [2],
     "Le format %d/%m/%Y indique jour, mois, année. Sans format (ni dayfirst=True), la date pourrait être lue comme le 4 mars."),
    ("single", "Que renvoie pd.to_datetime(\"2025-02-30\", format=\"%Y-%m-%d\", errors=\"coerce\") ?", None,
     ["NaT", "2025-03-02", "2025-02-28", "Une erreur"], [0],
     "Le 30 février n'existe pas ; avec errors=\"coerce\", la valeur invalide devient NaT (Not a Time) au lieu de lever une erreur."),
    ("multiple", "Quelles expressions sont valides sur une colonne de dates s ?", None,
     ["s.dt.month", "s.dt.dayofweek", "s.dt.to_period(\"M\")", "s.str.month"], [0, 1, 2],
     "L'accesseur des dates est .dt (month, dayofweek, to_period…). .str est réservé au texte et n'a pas d'attribut month."),
    ("single", "Que vaut (pd.Timestamp(\"2025-03-10\") - pd.Timestamp(\"2025-03-03\")).days ?", None,
     ["3", "10", "1", "7"], [3],
     "La différence de deux dates est un Timedelta de 7 jours ; l'attribut days en donne le nombre entier : 7."),
    ("single", "Quelle différence entre resample(\"MS\", on=\"date\") et groupby(dt.to_period(\"M\")) ?", None,
     ["Aucune", "resample crée aussi les mois sans données (avec 0 pour une somme)", "groupby est réservé aux dates", "resample ne fonctionne que par jour"], [1],
     "resample découpe le temps en intervalles réguliers et crée tous les intervalles ; groupby ne crée que les groupes présents dans les données."),
    ("single", "Quel graphique choisir pour comparer le chiffre d'affaires de 8 produits ?", None,
     ["Un nuage de points", "Une courbe", "Des barres triées", "Un histogramme"], [2],
     "Des barres (de préférence triées) comparent des catégories. La courbe sert au temps, l'histogramme à une distribution, le nuage à une relation entre deux mesures."),
    ("true_false", "df.plot() nécessite que la bibliothèque matplotlib soit installée.", None,
     ["Vrai", "Faux"], [0],
     "La méthode plot de pandas s'appuie sur matplotlib pour dessiner ; elle renvoie d'ailleurs un objet Axes de matplotlib."),
    ("single", "Que représente une boîte à moustaches (kind=\"box\") ?", None,
     ["L'évolution dans le temps", "La médiane, les quartiles et les valeurs extrêmes d'une distribution", "La part de chaque catégorie", "La corrélation entre deux colonnes"], [1],
     "La boîte va du 1er au 3e quartile avec la médiane au milieu ; les points isolés signalent des valeurs extrêmes."),
    ("multiple", "Dans le mini-projet, quelles pratiques rendent l'analyse fiable ?", None,
     ["Lister les lignes rejetées et les codes inconnus", "Utiliser validate lors de la fusion avec le catalogue", "Comparer le total du tableau croisé au CA total", "Supprimer les lignes gênantes sans le mentionner"], [0, 1, 2],
     "Tracer les rejets, valider la fusion et recouper les totaux permettent de vérifier les chiffres. Supprimer sans le dire rend le rapport invérifiable."),
    ("single", "Une corrélation de 0,99 entre surface et CA des magasins prouve-t-elle que la surface cause le CA ?", None,
     ["Oui, dès que la corrélation dépasse 0,9", "Oui, si le nuage de points est bien aligné", "Seulement avec un histogramme", "Non : une corrélation suggère une relation, elle ne prouve pas une causalité"], [3],
     "Une corrélation forte indique que les deux mesures varient ensemble ; d'autres facteurs (emplacement, clientèle) peuvent expliquer les deux. Elle aide à formuler une hypothèse."),
]
