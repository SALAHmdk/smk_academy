"""NumPy — modules 3 à 5 (leçons et quiz).

Importé par content/numpy_cours.py. Mêmes conventions Markdown :
```python pour les exemples, ```text pour les sorties réelles, ```solution-python pour les corrections.
Chaque bloc est autonome ; l'aléatoire utilise toujours np.random.default_rng(42) pour être reproductible.
"""

# ---------------------------------------------------------------------------
# Module 3 — Calculs vectorisés et broadcasting
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Calculer élément par élément

Vous avez vu au module 1 qu'une opération entre un tableau et un nombre s'applique à chaque élément. Il en va de même entre **deux tableaux de même forme** : NumPy associe les éléments situés à la même position.

```python
import numpy as np

prix = np.array([2.5, 4.0, 1.2, 8.0])
quantites = np.array([3, 1, 10, 2])
print(prix * quantites)
print(prix + quantites)
print(quantites - 1)
```

```text
[ 7.5  4.  12.  16. ]
[ 5.5  5.  11.2 10. ]
[2 0 9 1]
```

Tous les opérateurs arithmétiques de Python fonctionnent ainsi :

| Opérateur | Sens | Exemple avec `a = [7 8 9]` |
|---|---|---|
| `+`, `-`, `*`, `/` | addition, soustraction, multiplication, division | `a / 2` → `[3.5 4.  4.5]` |
| `//` | division entière | `a // 2` → `[3 4 4]` |
| `%` | reste (modulo) | `a % 2` → `[1 0 1]` |
| `**` | puissance | `a ** 2` → `[49 64 81]` |

```python
import numpy as np

a = np.array([7, 8, 9])
print(a / 2)
print(a // 2)
print(a % 2)
print(a ** 2)
```

```text
[3.5 4.  4.5]
[3 4 4]
[1 0 1]
[49 64 81]
```

Les comparaisons (`==`, `!=`, `<`, `>=`…) sont elles aussi élément par élément et renvoient des masques, comme vu au module 2.

## Les fonctions universelles (ufuncs)

NumPy fournit des **fonctions universelles**, ou *ufuncs* : des fonctions mathématiques qui s'appliquent à chaque élément d'un tableau, en code compilé. Elles remplacent avantageusement le module `math`, qui ne travaille que sur un nombre à la fois.

```python
import numpy as np

x = np.array([1.0, 4.0, 9.0, 16.0])
print(np.sqrt(x))
print(np.log10(np.array([1, 10, 100, 1000])))
print(np.abs(np.array([-3, 2, -7])))
print(np.exp(np.array([0, 1])))
```

```text
[1. 2. 3. 4.]
[0. 1. 2. 3.]
[3 2 7]
[1.         2.71828183]
```

Quelques ufuncs courantes :

| Fonction | Rôle |
|---|---|
| `np.sqrt`, `np.abs` | racine carrée, valeur absolue |
| `np.exp`, `np.log`, `np.log10` | exponentielle, logarithme népérien, logarithme décimal |
| `np.sin`, `np.cos` | trigonométrie (angles en radians) |
| `np.floor`, `np.ceil` | arrondi à l'entier inférieur, supérieur |
| `np.round(x, n)` | arrondi à `n` décimales |
| `np.maximum(a, b)`, `np.minimum(a, b)` | maximum, minimum élément par élément |

> Ne confondez pas `np.maximum(a, b)`, qui compare deux tableaux case par case, et `np.max(a)`, qui renvoie la plus grande valeur d'un seul tableau.

```python
import numpy as np

a = np.array([3, 9, 4])
b = np.array([5, 2, 4])
print(np.maximum(a, b))
print(np.max(a))
```

```text
[5 9 4]
9
```

## Arrondir

`np.round(x, n)` arrondit à `n` décimales, ce qui est très utile pour l'affichage. Attention à une particularité : quand un nombre est exactement à mi-chemin, NumPy arrondit vers le chiffre **pair** le plus proche (arrondi « du banquier »), comme la fonction `round()` de Python.

```python
import numpy as np

print(np.round(np.array([3.14159, 2.71828]), 2))
print(np.round(np.array([0.5, 1.5, 2.5, 3.5])))
print(np.floor(np.array([2.7, -2.7])))
print(np.ceil(np.array([2.1, -2.1])))
```

```text
[3.14 2.72]
[0. 2. 2. 4.]
[ 2. -3.]
[ 3. -2.]
```

`0.5` devient `0.` et `2.5` devient `2.` : ce n'est pas une erreur, c'est la règle de l'arrondi au pair, qui évite de biaiser les sommes vers le haut.

## Les nombres décimaux ne sont pas exacts

Les décimaux (`float64`) sont stockés en binaire, ce qui produit de minuscules écarts d'arrondi. Ne comparez donc jamais deux décimaux avec `==` ; utilisez `np.isclose()` (élément par élément) ou `np.allclose()` (tout le tableau) :

```python
import numpy as np

x = np.array([0.1 + 0.2, 1.0])
print(x == np.array([0.3, 1.0]))
print(np.isclose(x, np.array([0.3, 1.0])))
print(np.allclose(x, np.array([0.3, 1.0])))
```

```text
[False  True]
[ True  True]
True
```

## Division par zéro : inf et nan

Avec un nombre Python, diviser par zéro lève une exception `ZeroDivisionError`. Avec NumPy, le calcul continue et produit des **valeurs spéciales** :

- `inf` (*infinity*) : l'infini, par exemple `1 / 0` ;
- `nan` (*Not a Number*) : un résultat indéfini, par exemple `0 / 0`.

NumPy affiche en plus un avertissement (`RuntimeWarning`) sur la sortie d'erreur, mais ne s'arrête pas :

```python
import numpy as np

a = np.array([1.0, 0.0, -2.0])
b = np.array([0.0, 0.0, 4.0])
with np.errstate(divide="ignore", invalid="ignore"):
    print(a / b)
```

```text
[ inf  nan -0.5]
```

Ici, `np.errstate` sert seulement à masquer les avertissements, pour un affichage propre. Dans vos programmes, laissez-les visibles : ils signalent souvent une donnée inattendue.

`nan` a une propriété déroutante : il n'est égal à rien, pas même à lui-même. Pour le détecter, utilisez `np.isnan()` :

```python
import numpy as np

x = np.array([1.0, np.nan, 3.0])
print(x == np.nan)
print(np.isnan(x))
print(np.isinf(np.array([np.inf, 2.0])))
```

```text
[False False False]
[False  True False]
[ True False]
```

> `np.nan` est aussi la façon usuelle de représenter une **valeur manquante** dans un tableau de décimaux. Nous verrons au module 4 comment calculer une moyenne en l'ignorant.

## Formes incompatibles

Combiner deux tableaux de longueurs différentes provoque une erreur :

```python
import numpy as np

print(np.array([1, 2, 3]) + np.array([10, 20]))
```

```text
Traceback (most recent call last):
  ...
ValueError: operands could not be broadcast together with shapes (3,) (2,)
```

Le message parle de *broadcast* : c'est le mécanisme qui permet, dans certains cas, de combiner des tableaux de formes différentes. C'est l'objet de la leçon suivante.

## À retenir

- Entre deux tableaux de même forme, `+ - * / // % **` agissent élément par élément.
- Les ufuncs (`np.sqrt`, `np.exp`, `np.log`, `np.abs`, `np.round`…) appliquent une fonction à tout un tableau.
- `np.round` arrondit au pair en cas d'égalité ; `np.floor` et `np.ceil` arrondissent vers le bas et vers le haut.
- Comparez des décimaux avec `np.isclose` ou `np.allclose`, jamais avec `==`.
- La division par zéro donne `inf` ou `nan` avec un avertissement ; `np.isnan` détecte les `nan`.

## Exercices

### Exercice 1 — Distance parcourue

Une voiture roule à des vitesses `[50, 90, 130, 30]` km/h pendant des durées `[0.5, 1.0, 1.5, 0.25]` heures. Calculez la distance de chaque étape et la distance totale.

```solution-python
import numpy as np

vitesses = np.array([50, 90, 130, 30])
durees = np.array([0.5, 1.0, 1.5, 0.25])
distances = vitesses * durees
print(distances)
print(distances.sum())
```

```text
[ 25.   90.  195.    7.5]
317.5
```

### Exercice 2 — Conversion de températures

Convertissez les températures `[-10, 0, 21.5, 37]` °C en degrés Fahrenheit (F = C × 9 / 5 + 32), arrondies à une décimale.

```solution-python
import numpy as np

celsius = np.array([-10, 0, 21.5, 37])
fahrenheit = np.round(celsius * 9 / 5 + 32, 1)
print(fahrenheit)
```

```text
[14.  32.  70.7 98.6]
```

### Exercice 3 — Évolution en pourcentage

Les ventes de deux années sont `avant = [200, 0, 150]` et `apres = [250, 40, 120]`. Calculez l'évolution en pourcentage `(apres - avant) / avant * 100`. Que se passe-t-il pour le deuxième produit ?

```solution-python
import numpy as np

avant = np.array([200, 0, 150])
apres = np.array([250, 40, 120])
with np.errstate(divide="ignore"):
    evolution = (apres - avant) / avant * 100
print(evolution)
print(np.isinf(evolution))
```

```text
[ 25.  inf -20.]
[False  True False]
```

Le deuxième produit n'était pas vendu avant : la division par zéro donne `inf`. Dans un vrai rapport, il faudrait traiter ce cas à part (par exemple avec `np.where`) plutôt que d'afficher une évolution infinie.
"""

M3_L2 = r"""
## Le principe

Le **broadcasting** (« diffusion ») est la règle qui permet à NumPy de combiner des tableaux de **formes différentes**. Vous l'utilisez déjà sans le savoir : dans `a * 2`, le nombre 2 est « étiré » pour avoir la même forme que `a`, puis la multiplication se fait élément par élément.

NumPy ne recopie pas réellement les données en mémoire : il fait **comme si** le petit tableau était répété. C'est donc à la fois pratique et efficace.

## Une ligne combinée à une matrice

Prenons les notes de 3 élèves sur 4 évaluations, et un bonus différent par évaluation :

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
bonus = np.array([1, 0, 2, 0])
print(notes.shape, bonus.shape)
print(notes + bonus)
```

```text
(3, 4) (4,)
[[13 15 11 14]
 [19 14 13 16]
 [ 9 10 15 12]]
```

Le tableau `bonus`, de forme `(4,)`, a été ajouté à **chaque ligne** de la matrice `(3, 4)` : la colonne 1 a reçu +1, la colonne 3 a reçu +2.

## Une colonne combinée à une matrice

Et pour un bonus différent **par élève** ? Il faut un tableau qui ait la forme d'une colonne, `(3, 1)` : 3 lignes, 1 colonne.

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
bonus_eleve = np.array([[1], [0], [3]])
print(bonus_eleve.shape)
print(notes + bonus_eleve)
```

```text
(3, 1)
[[13 16 10 15]
 [18 14 11 16]
 [11 13 16 15]]
```

Cette fois, chaque élève a reçu son bonus sur toutes ses évaluations.

## Les règles du broadcasting

NumPy compare les formes des deux tableaux **en partant de la droite** (la dernière dimension), dimension par dimension. Deux dimensions sont compatibles si :

1. elles sont **égales**, ou
2. l'une des deux vaut **1** (elle est alors étirée).

Si un tableau a moins de dimensions, NumPy ajoute des dimensions de taille 1 **à gauche** de sa forme.

| Forme A | Forme B | Résultat |
|---|---|---|
| `(3, 4)` | `(4,)` → `(1, 4)` | `(3, 4)` ✔ |
| `(3, 4)` | `(3, 1)` | `(3, 4)` ✔ |
| `(3, 1)` | `(1, 4)` | `(3, 4)` ✔ (les deux sont étirés) |
| `(3, 4)` | `(3,)` → `(1, 3)` | erreur : 4 et 3 diffèrent ✘ |

Le dernier cas est un piège classique : un tableau de 3 valeurs (une par élève) ne s'ajoute **pas** directement à une matrice `(3, 4)`, car NumPy l'aligne sur les colonnes.

```python
import numpy as np

notes = np.zeros((3, 4))
bonus_eleve = np.array([1, 0, 3])
print(notes + bonus_eleve)
```

```text
Traceback (most recent call last):
  ...
ValueError: operands could not be broadcast together with shapes (3,4) (3,)
```

## Transformer une ligne en colonne

Pour corriger ce cas, on ajoute une dimension avec `reshape(-1, 1)` ou avec `np.newaxis` (souvent écrit `[:, None]`) :

```python
import numpy as np

bonus_eleve = np.array([1, 0, 3])
print(bonus_eleve.reshape(-1, 1).shape)
print(bonus_eleve[:, np.newaxis].shape)

notes = np.zeros((3, 4), dtype=int)
print(notes + bonus_eleve[:, np.newaxis])
```

```text
(3, 1)
(3, 1)
[[1 1 1 1]
 [0 0 0 0]
 [3 3 3 3]]
```

## Exemple : une table de multiplication

En combinant une colonne `(10, 1)` et une ligne `(1, 10)`, on obtient tous les produits possibles, sans aucune boucle :

```python
import numpy as np

n = np.arange(1, 11)
table = n[:, np.newaxis] * n
print(table.shape)
print(table[:4, :6])
```

```text
(10, 10)
[[ 1  2  3  4  5  6]
 [ 2  4  6  8 10 12]
 [ 3  6  9 12 15 18]
 [ 4  8 12 16 20 24]]
```

Les deux tableaux ont été étirés : la colonne horizontalement, la ligne verticalement.

## Exemple : centrer des données

En analyse de données, on **centre** souvent chaque colonne en lui retirant sa moyenne. `notes.mean(axis=0)` (que nous détaillerons au module 4) renvoie la moyenne de chaque colonne, sous forme `(4,)` ; le broadcasting fait le reste :

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
moyennes_eval = notes.mean(axis=0)
print(moyennes_eval)
print(notes - moyennes_eval)
```

```text
[12.66666667 13.         11.         14.        ]
[[-0.66666667  2.         -2.          0.        ]
 [ 5.33333333  1.          0.          2.        ]
 [-4.66666667 -3.          2.         -2.        ]]
```

Une valeur positive signifie « au-dessus de la moyenne de l'évaluation ».

## Exemple : convertir des prix dans plusieurs devises

Des prix en euros (une colonne) multipliés par des taux de change (une ligne) donnent un tableau de tous les prix convertis. Les taux ci-dessous sont fictifs.

```python
import numpy as np

prix_eur = np.array([10.0, 25.0, 99.9])
taux = np.array([1.0, 1.1, 0.85])   # EUR, devise A, devise B (taux fictifs)
print(np.round(prix_eur[:, None] * taux, 2))
```

```text
[[ 10.    11.     8.5 ]
 [ 25.    27.5   21.25]
 [ 99.9  109.89  84.92]]
```

> Avant d'écrire une opération entre deux tableaux, affichez leurs `shape` et appliquez la règle « en partant de la droite, égales ou 1 ». C'est le meilleur réflexe pour éviter les erreurs de broadcasting.

## À retenir

- Le broadcasting combine des tableaux de formes différentes en étirant (virtuellement) les dimensions de taille 1.
- Les formes sont comparées de droite à gauche : chaque paire doit être égale ou contenir un 1.
- Un tableau `(n,)` s'aligne sur les **colonnes** d'une matrice ; pour agir par ligne, transformez-le en colonne `(n, 1)`.
- `reshape(-1, 1)`, `[:, np.newaxis]` ou `[:, None]` ajoutent une dimension.
- Combiner une colonne `(n, 1)` et une ligne `(1, m)` produit un tableau `(n, m)` de toutes les combinaisons.

## Exercices

### Exercice 1 — Compatible ou non ?

Pour chaque paire de formes, indiquez la forme du résultat ou s'il y a une erreur : `(5, 3)` et `(3,)` ; `(5, 3)` et `(5,)` ; `(5, 1)` et `(1, 3)` ; `(2, 5, 3)` et `(5, 1)`. Vérifiez ensuite avec des tableaux de zéros.

```solution-python
import numpy as np

paires = [((5, 3), (3,)), ((5, 3), (5,)), ((5, 1), (1, 3)), ((2, 5, 3), (5, 1))]
for forme_a, forme_b in paires:
    try:
        resultat = np.zeros(forme_a) + np.zeros(forme_b)
        print(forme_a, forme_b, "->", resultat.shape)
    except ValueError:
        print(forme_a, forme_b, "-> erreur")
```

```text
(5, 3) (3,) -> (5, 3)
(5, 3) (5,) -> erreur
(5, 1) (1, 3) -> (5, 3)
(2, 5, 3) (5, 1) -> (2, 5, 3)
```

`(5,)` est aligné sur la dernière dimension (3) : 5 et 3 diffèrent, d'où l'erreur. Pour `(2, 5, 3)` et `(5, 1)`, on complète en `(1, 5, 1)` : toutes les paires sont compatibles.

### Exercice 2 — Remise par client

Trois clients ont acheté chacun les mêmes 4 articles aux prix `[10, 20, 5, 40]`. Leurs remises respectives sont de 0 %, 10 % et 25 %. Calculez le tableau `(3, 4)` des prix payés.

```solution-python
import numpy as np

prix = np.array([10, 20, 5, 40])
remises = np.array([0.0, 0.10, 0.25])
prix_payes = prix * (1 - remises[:, np.newaxis])
print(prix_payes)
```

```text
[[10.   20.    5.   40.  ]
 [ 9.   18.    4.5  36.  ]
 [ 7.5  15.    3.75 30.  ]]
```

`1 - remises[:, np.newaxis]` a la forme `(3, 1)` ; multiplié par `prix` de forme `(4,)`, il donne `(3, 4)`.

### Exercice 3 — Distances à des points

Calculez la distance entre la ville située en `(0, 0)` et trois villages situés en `(3, 4)`, `(6, 8)` et `(-5, 12)` (coordonnées en km). Rangez les villages dans un tableau `(3, 2)`.

```solution-python
import numpy as np

villages = np.array([[3, 4], [6, 8], [-5, 12]])
ville = np.array([0, 0])
ecarts = villages - ville
distances = np.sqrt((ecarts ** 2).sum(axis=1))
print(distances)
```

```text
[ 5. 10. 13.]
```

`villages - ville` utilise le broadcasting (`(3, 2)` moins `(2,)`) ; `sum(axis=1)` additionne les deux coordonnées de chaque ligne.
"""

M3_L3 = r"""
## Trier un tableau

`np.sort()` renvoie une **copie triée** par ordre croissant ; la méthode `a.sort()` trie le tableau **en place** et ne renvoie rien :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print(np.sort(notes))
print(notes)
notes.sort()
print(notes)
```

```text
[ 7  9 10 12 15 18]
[12  7 15  9 18 10]
[ 7  9 10 12 15 18]
```

Il n'y a pas d'option « décroissant » : on inverse le résultat avec `[::-1]`.

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print(np.sort(notes)[::-1])
```

```text
[18 15 12 10  9  7]
```

## Trier un tableau grâce à un autre : argsort()

`np.argsort()` ne renvoie pas les valeurs triées, mais les **indices** qui permettraient de les trier. C'est très utile pour classer des éléments associés : des noms selon leurs notes, des produits selon leur prix…

```python
import numpy as np

prenoms = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade"])
moyennes = np.array([13.5, 8.25, 16.0, 9.75, 11.0])
ordre = np.argsort(moyennes)
print(ordre)
print(prenoms[ordre])
print(prenoms[ordre[::-1]])
```

```text
[1 3 4 0 2]
['Hugo' 'Noah' 'Jade' 'Lina' 'Inès']
['Inès' 'Lina' 'Jade' 'Noah' 'Hugo']
```

L'indice 1 (Hugo, 8.25) vient en premier, puis l'indice 3 (Noah)… En inversant l'ordre, on obtient le classement du meilleur au moins bon.

> `argmin()` et `argmax()` donnent directement l'indice du plus petit et du plus grand élément : `prenoms[moyennes.argmax()]` renvoie le premier de la classe.

## Valeurs uniques et comptage : np.unique()

`np.unique()` renvoie les valeurs distinctes, **triées**. Avec `return_counts=True`, il renvoie aussi le nombre d'occurrences de chacune :

```python
import numpy as np

reponses = np.array(["oui", "non", "oui", "sans avis", "oui", "non"])
valeurs, effectifs = np.unique(reponses, return_counts=True)
print(valeurs)
print(effectifs)
for v, n in zip(valeurs, effectifs):
    print(f"{v} : {n}")
```

```text
['non' 'oui' 'sans avis']
[2 3 1]
non : 2
oui : 3
sans avis : 1
```

Pour tester l'appartenance de chaque élément à un ensemble de valeurs, utilisez `np.isin()` :

```python
import numpy as np

jours = np.array(["lun", "sam", "mer", "dim"])
print(np.isin(jours, ["sam", "dim"]))
```

```text
[False  True False  True]
```

## Limiter les valeurs : np.clip()

`np.clip(a, mini, maxi)` ramène toutes les valeurs dans l'intervalle `[mini, maxi]` : celles qui dépassent sont remplacées par la borne la plus proche. Idéal pour plafonner des notes bonifiées :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10]) + 3
print(notes)
print(np.clip(notes, 0, 20))
```

```text
[15 10 18 12 21 13]
[15 10 18 12 20 13]
```

## Assembler des tableaux

Pour réunir plusieurs tableaux en un seul :

- `np.concatenate([a, b])` met bout à bout des tableaux selon un axe existant ;
- `np.vstack([a, b])` empile verticalement (ajoute des **lignes**) ;
- `np.hstack([a, b])` juxtapose horizontalement ;
- `np.column_stack([a, b])` range des tableaux 1D comme des **colonnes**.

```python
import numpy as np

lundi = np.array([14, 15, 16])
mardi = np.array([13, 17, 18])
print(np.concatenate([lundi, mardi]))
print(np.vstack([lundi, mardi]))
print(np.column_stack([lundi, mardi]))
```

```text
[14 15 16 13 17 18]
[[14 15 16]
 [13 17 18]]
[[14 13]
 [15 17]
 [16 18]]
```

Avec des matrices, `axis=0` ajoute des lignes et `axis=1` ajoute des colonnes. Les autres dimensions doivent correspondre :

```python
import numpy as np

groupe_a = np.array([[12, 15], [9, 14]])
groupe_b = np.array([[18, 11]])
nouvelle_eval = np.array([[10], [16]])
print(np.concatenate([groupe_a, groupe_b], axis=0))
print(np.hstack([groupe_a, nouvelle_eval]))
```

```text
[[12 15]
 [ 9 14]
 [18 11]]
[[12 15 10]
 [ 9 14 16]]
```

| Fonction | Effet sur des matrices |
|---|---|
| `np.concatenate([...], axis=0)` ou `np.vstack` | ajoute des lignes (même nombre de colonnes) |
| `np.concatenate([...], axis=1)` ou `np.hstack` | ajoute des colonnes (même nombre de lignes) |

> Évitez d'assembler un tableau élément par élément dans une boucle (`np.append` ou `np.concatenate` à chaque tour) : chaque appel recopie tout le tableau. Accumulez plutôt dans une liste Python, puis convertissez une seule fois avec `np.array()`, ou préallouez avec `np.zeros()`.

## À retenir

- `np.sort(a)` renvoie une copie triée ; `a.sort()` trie en place ; `[::-1]` donne l'ordre décroissant.
- `np.argsort(a)` donne les indices de tri : `b[np.argsort(a)]` range `b` selon `a`.
- `np.unique(a, return_counts=True)` donne les valeurs distinctes et leurs effectifs ; `np.isin` teste l'appartenance.
- `np.clip(a, mini, maxi)` borne les valeurs.
- `concatenate`, `vstack`, `hstack` et `column_stack` assemblent des tableaux aux dimensions compatibles.

## Exercices

### Exercice 1 — Le podium

Avec `prenoms = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade"])` et `moyennes = np.array([13.5, 8.25, 16.0, 9.75, 11.0])`, affichez les trois meilleurs élèves, du premier au troisième, avec leur moyenne.

```solution-python
import numpy as np

prenoms = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade"])
moyennes = np.array([13.5, 8.25, 16.0, 9.75, 11.0])
podium = np.argsort(moyennes)[::-1][:3]
for rang, i in enumerate(podium, start=1):
    print(rang, prenoms[i], moyennes[i])
```

```text
1 Inès 16.0
2 Lina 13.5
3 Jade 11.0
```

### Exercice 2 — Lancers de dé

Des lancers de dé ont donné `[3, 6, 1, 6, 2, 3, 6, 5, 1, 3]`. Affichez chaque face obtenue avec son nombre d'apparitions, puis la face la plus fréquente.

```solution-python
import numpy as np

lancers = np.array([3, 6, 1, 6, 2, 3, 6, 5, 1, 3])
faces, effectifs = np.unique(lancers, return_counts=True)
print(faces)
print(effectifs)
print("La plus fréquente :", faces[effectifs.argmax()])
```

```text
[1 2 3 5 6]
[2 1 3 1 3]
La plus fréquente : 3
```

Le 3 et le 6 sortent tous deux 3 fois ; `argmax()` renvoie le **premier** maximum rencontré, ici celui du 3.

### Exercice 3 — Fusionner deux relevés

Deux capteurs ont relevé les températures `[19.5, 20.1, 35.0]` et `[-40.0, 18.7]`. Réunissez les relevés, ramenez les valeurs dans l'intervalle plausible `[-10, 30]`, puis triez-les.

```solution-python
import numpy as np

capteur_1 = np.array([19.5, 20.1, 35.0])
capteur_2 = np.array([-40.0, 18.7])
releves = np.concatenate([capteur_1, capteur_2])
print(np.sort(np.clip(releves, -10, 30)))
```

```text
[-10.   18.7  19.5  20.1  30. ]
```

Dans un vrai projet, on se demanderait aussi si ces valeurs extrêmes ne sont pas plutôt des erreurs de mesure à écarter : `clip` corrige la valeur, il ne dit pas si elle était fiable.
"""

# ---------------------------------------------------------------------------
# Module 4 — Agrégations, axes et algèbre linéaire
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Résumer un tableau en une valeur

Une **agrégation** (ou réduction) résume tout un tableau par un seul nombre : sa somme, sa moyenne, son maximum… Chaque agrégation existe sous deux formes équivalentes : une méthode (`a.sum()`) et une fonction (`np.sum(a)`).

```python
import numpy as np

ventes = np.array([120, 95, 143, 88, 160, 210, 175])
print(ventes.sum(), np.sum(ventes))
print(ventes.mean())
print(ventes.min(), ventes.max())
```

```text
991 991
141.57142857142858
88 210
```

## Les agrégations courantes

| Fonction | Résultat |
|---|---|
| `sum`, `prod` | somme, produit |
| `mean` | moyenne |
| `np.median` | médiane (valeur du milieu) |
| `min`, `max` | minimum, maximum |
| `argmin`, `argmax` | **indice** du minimum, du maximum |
| `std`, `var` | écart type, variance |
| `np.percentile(a, q)` | centile `q` (de 0 à 100) |
| `any`, `all` | au moins un vrai, tous vrais |

> `np.median` et `np.percentile` n'existent que sous forme de fonction : il n'y a pas de méthode `a.median()`.

```python
import numpy as np

ventes = np.array([120, 95, 143, 88, 160, 210, 175])
jours = np.array(["lun", "mar", "mer", "jeu", "ven", "sam", "dim"])
print("Médiane :", np.median(ventes))
print("Meilleur jour :", jours[ventes.argmax()])
print("Pire jour :", jours[ventes.argmin()])
print("Premier quartile :", np.percentile(ventes, 25))
```

```text
Médiane : 143.0
Meilleur jour : sam
Pire jour : jeu
Premier quartile : 107.5
```

## Moyenne ou médiane ?

La moyenne est sensible aux valeurs extrêmes ; la médiane l'est beaucoup moins. Comparez sur des salaires fictifs, dont un très élevé :

```python
import numpy as np

salaires = np.array([2100, 2300, 2250, 2400, 2200, 15000])
print("Moyenne :", round(salaires.mean(), 2))
print("Médiane :", np.median(salaires))
```

```text
Moyenne : 4375.0
Médiane : 2275.0
```

Un seul salaire élevé tire la moyenne vers le haut, alors que la médiane reste représentative de la majorité. Regardez toujours les deux.

## Mesurer la dispersion : l'écart type

L'**écart type** (*standard deviation*, `std`) mesure à quel point les valeurs s'éloignent de la moyenne. Deux classes peuvent avoir la même moyenne et des profils très différents :

```python
import numpy as np

classe_a = np.array([10, 10, 11, 9, 10])
classe_b = np.array([2, 18, 5, 15, 10])
print(classe_a.mean(), classe_a.std())
print(classe_b.mean(), np.round(classe_b.std(), 2))
```

```text
10.0 0.6324555320336759
10.0 5.97
```

> Par défaut, `std()` calcule l'écart type de la **population** (division par n). Pour l'écart type d'un **échantillon** (division par n − 1), comme le font pandas ou les tableurs avec `ECARTYPE`, écrivez `std(ddof=1)`.

```python
import numpy as np

classe_b = np.array([2, 18, 5, 15, 10])
print(np.round(classe_b.std(ddof=0), 3))
print(np.round(classe_b.std(ddof=1), 3))
```

```text
5.967
6.671
```

## Sommes cumulées

`cumsum()` renvoie la somme cumulée : chaque case contient le total depuis le début. Pratique pour suivre un chiffre d'affaires au fil de la semaine :

```python
import numpy as np

ventes = np.array([120, 95, 143, 88, 160, 210, 175])
cumul = ventes.cumsum()
print(cumul)
print("Objectif de 500 atteint le jour d'indice", np.argmax(cumul >= 500))
```

```text
[120 215 358 446 606 816 991]
Objectif de 500 atteint le jour d'indice 4
```

Astuce : `np.argmax` sur un masque renvoie l'indice du premier `True`, c'est-à-dire du premier jour où la condition est remplie. Attention cependant : si aucune valeur n'est vraie, il renvoie 0 ; vérifiez avec `(cumul >= 500).any()`.

## any() et all()

```python
import numpy as np

temperatures = np.array([3, -2, 0, 5])
print((temperatures < 0).any())
print((temperatures < 10).all())
```

```text
True
True
```

## Les valeurs manquantes

Si un tableau contient `nan`, les agrégations classiques renvoient `nan` : une valeur inconnue rend le résultat inconnu. Les versions préfixées par `nan` (`np.nanmean`, `np.nansum`, `np.nanmax`, `np.nanstd`, `np.nanmedian`…) **ignorent** les valeurs manquantes :

```python
import numpy as np

releves = np.array([21.5, np.nan, 22.0, 21.8, np.nan, 22.4])
print(releves.mean())
print(np.nanmean(releves))
print(np.nanmax(releves))
print("Valeurs manquantes :", np.isnan(releves).sum())
```

```text
nan
21.924999999999997
22.4
Valeurs manquantes : 2
```

> Ignorer les valeurs manquantes est un **choix** : si elles sont nombreuses, ou si elles manquent pour une raison particulière (capteur en panne par grand froid…), la moyenne obtenue peut être trompeuse. Indiquez toujours combien de valeurs ont été écartées.

## À retenir

- `sum`, `mean`, `min`, `max`, `std` existent en méthode et en fonction ; `np.median` et `np.percentile` en fonction seulement.
- `argmin` et `argmax` renvoient des **indices**, utiles pour retrouver le nom associé.
- La médiane résiste aux valeurs extrêmes, la moyenne non ; l'écart type mesure la dispersion (`ddof=1` pour un échantillon).
- `cumsum` donne un cumul ; `any` et `all` résument un masque.
- Avec des `nan`, utilisez `np.nanmean`, `np.nansum`… et comptez les valeurs manquantes.

## Exercices

### Exercice 1 — Bilan d'un mois

Les dépenses quotidiennes d'une semaine sont `[32.5, 12.0, 48.9, 5.5, 27.0, 64.2, 18.4]` €. Affichez le total, la moyenne arrondie au centime, la médiane et l'indice du jour le plus coûteux.

```solution-python
import numpy as np

depenses = np.array([32.5, 12.0, 48.9, 5.5, 27.0, 64.2, 18.4])
print(round(depenses.sum(), 2))
print(round(depenses.mean(), 2))
print(np.median(depenses))
print(depenses.argmax())
```

```text
208.5
29.79
27.0
5
```

### Exercice 2 — Notes avec absences

Un élève a été absent à deux évaluations, notées `nan` : `[14, np.nan, 11, 16, np.nan]`. Calculez sa moyenne sur les évaluations passées et le nombre d'absences.

```solution-python
import numpy as np

notes = np.array([14, np.nan, 11, 16, np.nan])
print(round(np.nanmean(notes), 2))
print(int(np.isnan(notes).sum()))
```

```text
13.67
2
```

### Exercice 3 — Premier dépassement

Une épargne reçoit les versements `[50, 80, 30, 120, 60, 90]` €. À partir de quel versement (numéro, en commençant à 1) le total dépasse-t-il 250 € ?

```solution-python
import numpy as np

versements = np.array([50, 80, 30, 120, 60, 90])
cumul = versements.cumsum()
print(cumul)
if (cumul > 250).any():
    print("Versement n°", np.argmax(cumul > 250) + 1)
```

```text
[ 50 130 160 280 340 430]
Versement n° 4
```
"""

M4_L2 = r"""
## Agréger selon un axe

Sur une matrice, une agrégation sans argument résume **tout** le tableau. Mais on veut souvent un résultat par ligne (la moyenne de chaque élève) ou par colonne (la moyenne de chaque évaluation). C'est le rôle du paramètre `axis`.

```python
import numpy as np

# 3 élèves (lignes) x 4 évaluations (colonnes)
notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
print(notes.mean())
print(notes.mean(axis=0))
print(notes.mean(axis=1))
```

```text
12.666666666666666
[12.66666667 13.         11.         14.        ]
[12.5  14.75 10.75]
```

## Comprendre axis=0 et axis=1

La règle à retenir : **l'axe indiqué est celui qui disparaît**.

- `axis=0` agrège **le long des lignes** (on descend dans chaque colonne) : il reste un résultat **par colonne**. La forme `(3, 4)` devient `(4,)`.
- `axis=1` agrège **le long des colonnes** (on parcourt chaque ligne) : il reste un résultat **par ligne**. La forme `(3, 4)` devient `(3,)`.

| Appel | On parcourt… | Résultat | Forme |
|---|---|---|---|
| `notes.mean()` | tout | 1 nombre | `()` |
| `notes.mean(axis=0)` | chaque colonne, de haut en bas | moyenne par évaluation | `(4,)` |
| `notes.mean(axis=1)` | chaque ligne, de gauche à droite | moyenne par élève | `(3,)` |

> Moyen mnémotechnique : `axis=0` correspond au premier indice (`notes[i, :]`, les lignes) ; c'est lui qu'on fait varier puis qu'on « écrase ».

Tous les agrégats acceptent `axis` : `sum`, `min`, `max`, `std`, `argmax`, `np.median`, `np.percentile`, `any`, `all`, `cumsum`…

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
print("Meilleure note de chaque élève :", notes.max(axis=1))
print("Note la plus basse par évaluation :", notes.min(axis=0))
print("Évaluation réussie par tous ? ", (notes >= 10).all(axis=0))
print("Indice de la meilleure évaluation de chaque élève :", notes.argmax(axis=1))
```

```text
Meilleure note de chaque élève : [15 18 13]
Note la plus basse par évaluation : [ 8 10  9 12]
Évaluation réussie par tous ?  [False  True False  True]
Indice de la meilleure évaluation de chaque élève : [1 0 2]
```

## Exemple : ventes par magasin et par jour

```python
import numpy as np

# 3 magasins (lignes) x 5 jours (colonnes)
ventes = np.array([[120,  95, 143,  88, 160],
                   [ 60,  72,  65,  80,  91],
                   [200, 185, 210, 190, 230]])
magasins = np.array(["Lyon", "Nantes", "Paris"])
jours = np.array(["lun", "mar", "mer", "jeu", "ven"])

total_magasin = ventes.sum(axis=1)
total_jour = ventes.sum(axis=0)
print(total_magasin)
print(total_jour)
print("Magasin en tête :", magasins[total_magasin.argmax()])
print("Meilleur jour :", jours[total_jour.argmax()])
print("Cumul par magasin :")
print(ventes.cumsum(axis=1))
```

```text
[ 606  368 1015]
[380 352 418 358 481]
Magasin en tête : Paris
Meilleur jour : ven
Cumul par magasin :
[[ 120  215  358  446  606]
 [  60  132  197  277  368]
 [ 200  385  595  785 1015]]
```

## Garder la dimension : keepdims

Un piège fréquent survient quand on combine un agrégat par ligne avec la matrice d'origine. La moyenne par ligne a la forme `(3,)`, qui s'aligne sur les **colonnes** (leçon sur le broadcasting) : avec 3 lignes et 4 colonnes, l'opération échoue.

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
ecarts = notes - notes.mean(axis=1)
```

```text
Traceback (most recent call last):
  ...
ValueError: operands could not be broadcast together with shapes (3,4) (3,)
```

La solution : `keepdims=True` conserve l'axe agrégé avec une taille de 1. Le résultat a la forme `(3, 1)`, une colonne, qui se diffuse correctement :

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
moy = notes.mean(axis=1, keepdims=True)
print(moy.shape)
print(notes - moy)
```

```text
(3, 1)
[[-0.5   2.5  -3.5   1.5 ]
 [ 3.25 -0.75 -3.75  1.25]
 [-2.75 -0.75  2.25  1.25]]
```

Chaque note est maintenant comparée à la moyenne **de l'élève** : on voit ses points forts (valeurs positives) et ses points faibles.

> Une matrice carrée ne lève pas d'erreur dans ce cas, mais le calcul est **faux** silencieusement : NumPy aligne le vecteur sur les colonnes. Utilisez `keepdims=True` systématiquement quand vous recombinez un agrégat par ligne.

## Exemple : des pourcentages par ligne

Pour exprimer chaque vente en pourcentage du total de son magasin, on divise chaque ligne par sa somme :

```python
import numpy as np

ventes = np.array([[120,  95, 143,  88, 160],
                   [ 60,  72,  65,  80,  91],
                   [200, 185, 210, 190, 230]])
parts = ventes / ventes.sum(axis=1, keepdims=True) * 100
print(np.round(parts, 1))
print(parts.sum(axis=1))
```

```text
[[19.8 15.7 23.6 14.5 26.4]
 [16.3 19.6 17.7 21.7 24.7]
 [19.7 18.2 20.7 18.7 22.7]]
[100. 100. 100.]
```

Chaque ligne totalise bien 100 % (aux arrondis près des décimaux).

## Normaliser par colonne

Pour comparer des colonnes d'unités différentes, on **standardise** souvent : on retire la moyenne de la colonne et on divise par son écart type. Chaque colonne a alors une moyenne de 0 et un écart type de 1. Ici, `axis=0` donne des résultats de forme `(n_colonnes,)`, qui se diffusent naturellement :

```python
import numpy as np

# taille (cm) et poids (kg) de 4 personnes fictives
mesures = np.array([[170, 65],
                    [182, 80],
                    [158, 52],
                    [175, 71]], dtype=float)
centrees = mesures - mesures.mean(axis=0)
standard = centrees / mesures.std(axis=0)
print(np.round(standard, 2))
print(np.round(standard.mean(axis=0), 10))
print(standard.std(axis=0))
```

```text
[[-0.14 -0.2 ]
 [ 1.23  1.28]
 [-1.51 -1.47]
 [ 0.43  0.39]]
[ 0. -0.]
[1. 1.]
```

La ligne `[ 0. -0.]` montre des moyennes nulles : `-0.` est un zéro arrondi issu d'une valeur infime et négative, il vaut bien 0.

## Plus de deux dimensions

Le principe reste le même. Pour un tableau `(2, 7, 3)` — 2 semaines, 7 jours, 3 relevés par jour — `axis=2` donne une moyenne par jour `(2, 7)`, `axis=(1, 2)` une moyenne par semaine `(2,)`.

```python
import numpy as np

t = np.arange(42).reshape(2, 7, 3)
print(t.mean(axis=2).shape)
print(t.mean(axis=(1, 2)))
```

```text
(2, 7)
[10. 31.]
```

## À retenir

- `axis=k` agrège selon l'axe `k`, qui **disparaît** du résultat.
- Sur une matrice, `axis=0` donne un résultat par colonne, `axis=1` un résultat par ligne.
- Tous les agrégats (`sum`, `mean`, `max`, `argmax`, `std`, `cumsum`, `all`…) acceptent `axis`.
- `keepdims=True` garde l'axe avec une taille 1, indispensable pour recombiner un agrégat par ligne avec la matrice.
- Standardiser une colonne : `(x - x.mean(axis=0)) / x.std(axis=0)`.

## Exercices

### Exercice 1 — Bulletin

Avec la matrice `notes` de la leçon, affichez pour chaque élève sa moyenne arrondie à 2 décimales, et pour chaque évaluation l'écart entre la meilleure et la moins bonne note.

```solution-python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
print(np.round(notes.mean(axis=1), 2))
print(notes.max(axis=0) - notes.min(axis=0))
```

```text
[12.5  14.75 10.75]
[10  5  4  4]
```

### Exercice 2 — Températures mensuelles

`temp = np.array([[3, 5, 9], [12, 16, 20], [24, 23, 19], [14, 8, 4]])` contient les températures moyennes de 4 trimestres (lignes) sur leurs 3 mois (colonnes). Affichez la moyenne de chaque trimestre et le numéro (1 à 4) du trimestre le plus chaud.

```solution-python
import numpy as np

temp = np.array([[3, 5, 9], [12, 16, 20], [24, 23, 19], [14, 8, 4]])
moy_trimestre = temp.mean(axis=1)
print(np.round(moy_trimestre, 2))
print("Trimestre le plus chaud :", moy_trimestre.argmax() + 1)
```

```text
[ 5.67 16.   22.    8.67]
Trimestre le plus chaud : 3
```

### Exercice 3 — Écart à la moyenne de l'élève

Toujours avec `notes`, affichez, pour chaque élève, l'indice de l'évaluation où il est le plus au-dessus de sa propre moyenne.

```solution-python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
ecarts = notes - notes.mean(axis=1, keepdims=True)
print(ecarts.argmax(axis=1))
```

```text
[1 0 2]
```

Comme la moyenne de chaque élève est une constante sur sa ligne, le résultat est identique à `notes.argmax(axis=1)` ; l'intérêt de `ecarts` est de mesurer **de combien** il dépasse sa moyenne.
"""

M4_L3 = r"""
## Vecteurs et matrices

En algèbre linéaire, un tableau 1D est un **vecteur** et un tableau 2D une **matrice**. NumPy fournit les opérations de base, et le sous-module `np.linalg` (*linear algebra*) les outils plus avancés. Cette leçon reste volontairement concrète : pas de démonstration, mais des usages que vous rencontrerez en data science.

## Le produit scalaire

Le **produit scalaire** de deux vecteurs de même longueur est la somme des produits terme à terme. Exemple concret : le montant d'un panier est le produit scalaire des quantités et des prix unitaires.

```python
import numpy as np

quantites = np.array([2, 1, 3])
prix = np.array([4.5, 12.0, 2.0])
print((quantites * prix).sum())
print(np.dot(quantites, prix))
print(quantites @ prix)
```

```text
27.0
27.0
27.0
```

Les trois écritures donnent le même résultat. L'opérateur `@` est la forme la plus lisible et la plus utilisée aujourd'hui.

Autre usage : la **moyenne pondérée**. Avec des coefficients, elle vaut `notes @ coefs / coefs.sum()`.

```python
import numpy as np

notes = np.array([12, 15, 9])
coefs = np.array([2, 1, 3])
print(notes @ coefs / coefs.sum())
```

```text
11.0
```

## Le produit matriciel : @ et non *

Attention : entre deux matrices, `*` multiplie **élément par élément**, alors que `@` calcule le **produit matriciel** au sens mathématique.

```python
import numpy as np

A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])
print(A * B)
print(A @ B)
```

```text
[[ 5 12]
 [21 32]]
[[19 22]
 [43 50]]
```

Dans `A @ B`, la case ligne `i`, colonne `j` est le produit scalaire de la ligne `i` de `A` et de la colonne `j` de `B`. Par exemple, la case en haut à gauche vaut 1 × 5 + 2 × 7 = 19.

**Règle des formes** : on peut calculer `A @ B` si le nombre de **colonnes** de `A` est égal au nombre de **lignes** de `B`. Une matrice `(n, k)` multipliée par une matrice `(k, m)` donne une matrice `(n, m)`.

```python
import numpy as np

A = np.ones((2, 3))
B = np.ones((3, 4))
print((A @ B).shape)
print(B @ A)
```

```text
(2, 4)
Traceback (most recent call last):
  ...
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 2 is different from 4)
```

> Le produit matriciel n'est pas commutatif : `A @ B` et `B @ A` sont en général différents, et l'un des deux peut même être impossible.

## Exemple : le chiffre d'affaires de plusieurs magasins

Chaque ligne de `ventes` donne les quantités vendues par un magasin pour 3 produits ; `prix` donne le prix de chaque produit. Le produit matrice-vecteur calcule d'un coup le chiffre d'affaires de chaque magasin :

```python
import numpy as np

ventes = np.array([[10, 4, 0],
                   [ 3, 8, 5],
                   [ 0, 2, 12]])
prix = np.array([2.5, 10.0, 4.0])
print(ventes @ prix)
```

```text
[ 65.  107.5  68. ]
```

## La transposée

La transposée `A.T` échange lignes et colonnes. Elle sert souvent à rendre des formes compatibles :

```python
import numpy as np

M = np.array([[1, 2, 3],
              [4, 5, 6]])
print(M.T)
print(M @ M.T)
```

```text
[[1 4]
 [2 5]
 [3 6]]
[[14 32]
 [32 77]]
```

`M` a la forme `(2, 3)` et `M.T` la forme `(3, 2)` : le produit `M @ M.T` est donc une matrice `(2, 2)`.

## Résoudre un système d'équations linéaires

Prenons un problème concret. Au cinéma, 2 places adulte et 3 places enfant coûtent 41 € ; 1 place adulte et 2 places enfant coûtent 24 €. Quel est le prix de chaque place ?

Le système s'écrit :

- 2x + 3y = 41
- 1x + 2y = 24

Sous forme matricielle, `A @ inconnues = b`, avec `A` la matrice des coefficients et `b` le second membre. `np.linalg.solve(A, b)` trouve les inconnues :

```python
import numpy as np

A = np.array([[2, 3],
              [1, 2]])
b = np.array([41, 24])
solution = np.linalg.solve(A, b)
print(solution)
print(np.allclose(A @ solution, b))
```

```text
[10.  7.]
True
```

La place adulte coûte 10 € et la place enfant 7 €. La dernière ligne vérifie la solution en la réinjectant : c'est un bon réflexe.

Si le système n'a pas de solution unique (par exemple deux équations proportionnelles), NumPy lève une erreur `LinAlgError` :

```python
import numpy as np

A = np.array([[1, 2],
              [2, 4]])
np.linalg.solve(A, np.array([3, 6]))
```

```text
Traceback (most recent call last):
  ...
numpy.linalg.LinAlgError: Singular matrix
```

## Inverse et déterminant

Le **déterminant** (`np.linalg.det`) d'une matrice carrée indique si elle est inversible : il l'est si et seulement si le déterminant est non nul. L'**inverse** (`np.linalg.inv`) est la matrice `A⁻¹` telle que `A @ A⁻¹` donne l'identité.

```python
import numpy as np

A = np.array([[2, 3],
              [1, 2]])
print(np.linalg.det(A))
A_inv = np.linalg.inv(A)
print(A_inv)
print(np.round(A @ A_inv, 10))
print(np.linalg.det(np.array([[1, 2], [3, 4]])))
```

```text
1.0
[[ 2. -3.]
 [-1.  2.]]
[[1. 0.]
 [0. 1.]]
-2.0000000000000004
```

Le déterminant de `A` s'affiche bien `1.0`, mais regardez la dernière ligne : celui de la matrice `[[1, 2], [3, 4]]`, qui vaut exactement −2, s'affiche `-2.0000000000000004`. Le déterminant est calculé en décimaux, avec de petites erreurs d'arrondi. D'où l'usage de `np.round` ou de `np.allclose` pour vérifier.

> Pour résoudre un système, préférez `np.linalg.solve(A, b)` à `np.linalg.inv(A) @ b` : le résultat est le même en théorie, mais `solve` est plus rapide et plus précis numériquement.

## La norme d'un vecteur

`np.linalg.norm(v)` calcule la **longueur** (norme euclidienne) d'un vecteur : la racine de la somme des carrés. C'est la distance entre deux points `p` et `q` quand on l'applique à `p - q`.

```python
import numpy as np

v = np.array([3, 4])
print(np.linalg.norm(v))
p = np.array([1, 2, 3])
q = np.array([4, 6, 3])
print(np.linalg.norm(p - q))
```

```text
5.0
5.0
```

## À retenir

- `a @ b` (ou `np.dot`) calcule le produit scalaire de deux vecteurs et le produit matriciel de deux matrices.
- `*` multiplie élément par élément ; ne le confondez pas avec `@`.
- `(n, k) @ (k, m)` donne `(n, m)` ; le produit matriciel n'est pas commutatif.
- `np.linalg.solve(A, b)` résout un système linéaire ; vérifiez avec `np.allclose(A @ x, b)`.
- `np.linalg.det`, `np.linalg.inv` et `np.linalg.norm` donnent déterminant, inverse et norme ; attention aux arrondis.

## Exercices

### Exercice 1 — Facture

Un client achète 3 cahiers à 2,40 €, 2 stylos à 1,50 € et 1 sac à 24,90 €. Calculez le total avec `@`.

```solution-python
import numpy as np

quantites = np.array([3, 2, 1])
prix = np.array([2.40, 1.50, 24.90])
print(round(quantites @ prix, 2))
```

```text
35.1
```

### Exercice 2 — Un système à trois inconnues

Résolvez le système : x + y + z = 6 ; 2y + 5z = −4 ; 2x + 5y − z = 27. Vérifiez la solution.

```solution-python
import numpy as np

A = np.array([[1, 1, 1],
              [0, 2, 5],
              [2, 5, -1]])
b = np.array([6, -4, 27])
x = np.linalg.solve(A, b)
print(np.round(x, 10))
print(np.allclose(A @ x, b))
```

```text
[ 5.  3. -2.]
True
```

Solution : x = 5, y = 3, z = −2. `np.round(x, 10)` masque les minuscules erreurs d'arrondi éventuelles (`-0.` peut apparaître pour un zéro arrondi : il vaut bien 0).

### Exercice 3 — Formes compatibles

Avec `A` de forme `(4, 2)`, `B` de forme `(2, 3)` et `v` de forme `(3,)`, quelle est la forme de `A @ B @ v` ? Et `B @ A` est-il possible ?

```solution-python
import numpy as np

A = np.ones((4, 2))
B = np.ones((2, 3))
v = np.ones(3)
print((A @ B @ v).shape)
try:
    B @ A
except ValueError:
    print("B @ A impossible : 3 colonnes contre 4 lignes")
```

```text
(4,)
B @ A impossible : 3 colonnes contre 4 lignes
```

`A @ B` a la forme `(4, 3)`, puis `(4, 3) @ (3,)` donne un vecteur de forme `(4,)`.
"""

# ---------------------------------------------------------------------------
# Module 5 — Aléatoire, performances et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi générer des nombres aléatoires ?

Les nombres aléatoires servent à **simuler** (lancers de dé, files d'attente, risques), à **tester** un programme sur des données fictives, à **échantillonner** des données ou à **mélanger** un jeu de données avant un apprentissage automatique.

Un ordinateur produit en réalité des nombres **pseudo-aléatoires** : ils sont calculés par un algorithme à partir d'une valeur de départ, la **graine** (*seed*). Même graine, même suite de nombres : c'est ce qui rend une expérience **reproductible**.

## Le générateur moderne : default_rng()

La méthode recommandée consiste à créer un **générateur** avec `np.random.default_rng()`, puis à appeler ses méthodes. On lui passe une graine pour obtenir toujours les mêmes résultats ; toute la leçon utilise la graine 42.

```python
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=10))
```

```text
[1 5 4 3 3 6 1 5 2 1]
```

`rng.integers(bas, haut, size=n)` tire `n` entiers entre `bas` inclus et `haut` **exclu** : ici, de 1 à 6, comme un dé. Relancez le programme : vous obtiendrez exactement la même suite, car la graine est fixée.

> Vous rencontrerez dans d'anciens tutoriels `np.random.seed(42)` et `np.random.randint(...)`. Cette ancienne interface fonctionne toujours, mais la documentation de NumPy recommande le générateur `default_rng` pour tout nouveau code.

## Reproductibilité : la graine en pratique

Deux générateurs créés avec la même graine produisent les mêmes tirages ; une graine différente donne une autre suite :

```python
import numpy as np

a = np.random.default_rng(42).integers(0, 100, size=5)
b = np.random.default_rng(42).integers(0, 100, size=5)
c = np.random.default_rng(7).integers(0, 100, size=5)
print(a)
print(b)
print(c)
```

```text
[ 8 77 65 43 43]
[ 8 77 65 43 43]
[94 62 68 89 57]
```

Créez **un seul** générateur au début du programme et réutilisez-le : chaque appel fait avancer sa suite. Sans graine (`np.random.default_rng()`), les tirages changent à chaque exécution.

## Décimaux uniformes et loi normale

- `rng.random(n)` : décimaux uniformes dans `[0, 1[` ;
- `rng.uniform(bas, haut, n)` : décimaux uniformes dans `[bas, haut[` ;
- `rng.normal(moyenne, ecart_type, n)` : valeurs suivant une **loi normale** (la « courbe en cloche »), autour d'une moyenne.

```python
import numpy as np

rng = np.random.default_rng(42)
print(np.round(rng.random(4), 3))
print(np.round(rng.uniform(15, 25, 4), 1))
tailles = rng.normal(170, 8, 5)
print(np.round(tailles, 1))
```

```text
[0.774 0.439 0.859 0.697]
[15.9 24.8 22.6 22.9]
[169.9 163.2 177.  176.2 170.5]
```

Avec beaucoup de tirages, la moyenne et l'écart type observés se rapprochent des paramètres demandés :

```python
import numpy as np

rng = np.random.default_rng(42)
tailles = rng.normal(170, 8, 100_000)
print(round(tailles.mean(), 2), round(tailles.std(), 2))
print("Part entre 162 et 178 cm :", round(((tailles > 162) & (tailles < 178)).mean(), 3))
```

```text
169.97 8.03
Part entre 162 et 178 cm : 0.682
```

Environ 68 % des valeurs d'une loi normale se situent à moins d'un écart type de la moyenne : la simulation le retrouve.

## Tableaux aléatoires en plusieurs dimensions

Le paramètre `size` accepte une forme. Par exemple, 4 élèves × 3 notes entières entre 5 et 20 :

```python
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(5, 21, size=(4, 3)))
```

```text
[[ 6 17 15]
 [12 11 18]
 [ 6 16  8]
 [ 6 13 20]]
```

## Tirer au sort et mélanger

- `rng.choice(tableau, size=k, replace=False)` tire `k` éléments **sans remise** (`replace=True` autorise les doublons) ;
- `rng.permutation(tableau)` renvoie une copie mélangée ;
- `rng.shuffle(tableau)` mélange **en place**.

```python
import numpy as np

rng = np.random.default_rng(42)
eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo"])
print(rng.choice(eleves, size=2, replace=False))
print(rng.permutation(eleves))
print(eleves)
```

```text
['Lina' 'Jade']
['Noah' 'Lina' 'Malo' 'Inès' 'Jade' 'Hugo']
['Lina' 'Hugo' 'Inès' 'Noah' 'Jade' 'Malo']
```

`choice` accepte aussi des probabilités avec le paramètre `p` (leur somme doit valoir 1), par exemple pour simuler une pièce truquée :

```python
import numpy as np

rng = np.random.default_rng(42)
lancers = rng.choice(["pile", "face"], size=1000, p=[0.7, 0.3])
print(np.unique(lancers, return_counts=True))
```

```text
(array(['face', 'pile'], dtype='<U4'), array([304, 696]))
```

## Exemple : simuler 10 000 lancers de deux dés

Quelle est la somme la plus fréquente avec deux dés ? Simulons sans boucle :

```python
import numpy as np

rng = np.random.default_rng(42)
des = rng.integers(1, 7, size=(10_000, 2))
sommes = des.sum(axis=1)
valeurs, effectifs = np.unique(sommes, return_counts=True)
for v, n in zip(valeurs, effectifs):
    print(f"{v:2d} : {n / len(sommes):.3f}")
```

```text
 2 : 0.028
 3 : 0.058
 4 : 0.091
 5 : 0.108
 6 : 0.141
 7 : 0.165
 8 : 0.135
 9 : 0.111
10 : 0.086
11 : 0.051
12 : 0.028
```

La somme 7 est la plus fréquente : elle peut être obtenue de 6 façons sur 36, soit une probabilité théorique d'environ 0,167, très proche de la fréquence simulée.

## À retenir

- Créez un générateur avec `rng = np.random.default_rng(graine)` et réutilisez-le.
- Une graine fixée rend les tirages reproductibles : indispensable pour des résultats vérifiables.
- `integers(bas, haut, size)` exclut `haut` ; `random`, `uniform` et `normal` produisent des décimaux.
- `size` accepte une forme, par exemple `(lignes, colonnes)`.
- `choice` tire au sort (avec ou sans remise, avec probabilités `p`) ; `permutation` et `shuffle` mélangent.

## Exercices

### Exercice 1 — Un tirage de loto

Avec la graine 42, tirez 6 numéros différents entre 1 et 49 et affichez-les triés.

```solution-python
import numpy as np

rng = np.random.default_rng(42)
tirage = rng.choice(np.arange(1, 50), size=6, replace=False)
print(np.sort(tirage))
```

```text
[ 4 21 31 35 43 48]
```

`replace=False` garantit l'absence de doublon, comme dans un vrai tirage.

### Exercice 2 — Températures simulées

Avec la graine 42, simulez 30 jours de températures suivant une loi normale de moyenne 18 °C et d'écart type 4 °C. Affichez la moyenne simulée (2 décimales), le nombre de jours au-dessus de 25 °C et la température maximale (1 décimale).

```solution-python
import numpy as np

rng = np.random.default_rng(42)
temperatures = rng.normal(18, 4, 30)
print(round(temperatures.mean(), 2))
print((temperatures > 25).sum())
print(round(temperatures.max(), 1))
```

```text
18.07
0
22.9
```

Avec seulement 30 tirages, la moyenne observée n'est pas exactement 18, et aucun jour ne dépasse ici 25 °C : sur un petit échantillon, les résultats fluctuent. Changez la graine pour voir d'autres tirages.

### Exercice 3 — Estimer une probabilité

Avec la graine 42, estimez par simulation (100 000 essais) la probabilité d'obtenir au moins un 6 en lançant 4 dés. La valeur théorique est 1 − (5/6)⁴ ≈ 0,518.

```solution-python
import numpy as np

rng = np.random.default_rng(42)
lancers = rng.integers(1, 7, size=(100_000, 4))
au_moins_un_six = (lancers == 6).any(axis=1)
print(round(au_moins_un_six.mean(), 3))
print(round(1 - (5 / 6) ** 4, 3))
```

```text
0.516
0.518
```
"""

M5_L2 = r"""
## Mesurer avant d'affirmer

On dit souvent que NumPy est « beaucoup plus rapide » que les listes Python. Plutôt que de le croire sur parole, mesurons-le. Le module standard `time` fournit `time.perf_counter()`, une horloge précise : on note l'heure avant et après un calcul, puis on fait la différence.

Le programme ci-dessous calcule la somme des carrés d'un million de nombres, d'abord avec une boucle Python, puis avec NumPy :

```python
import time
import numpy as np

n = 1_000_000
liste = list(range(n))
tableau = np.arange(n)

debut = time.perf_counter()
total_liste = sum(x * x for x in liste)
duree_liste = time.perf_counter() - debut

debut = time.perf_counter()
total_numpy = int((tableau * tableau).sum())
duree_numpy = time.perf_counter() - debut

print("Mêmes résultats :", total_liste == total_numpy)
print(f"Liste : {duree_liste * 1000:.1f} ms")
print(f"NumPy : {duree_numpy * 1000:.1f} ms")
print(f"NumPy est environ {duree_liste / duree_numpy:.0f} fois plus rapide")
```

Les durées dépendent de votre machine, de votre version de Python et de la charge du moment : elles varient d'une exécution à l'autre. C'est pourquoi nous n'en donnons pas de valeur exacte. Lors de la rédaction de ce cours, sur la machine de test, la version NumPy était environ **10 fois** plus rapide avec ce programme (une seule mesure), et environ **50 fois** avec le programme `timeit` ci-dessous (meilleur temps sur plusieurs répétitions). Exécutez le programme chez vous pour obtenir vos propres chiffres.

> Le seul résultat stable est la première ligne : les deux méthodes calculent bien la même valeur. Une optimisation qui change le résultat n'en est pas une.

Pour des mesures plus fiables, le module `timeit` répète le calcul plusieurs fois et vous permet de garder le meilleur temps ; dans Jupyter, la commande magique `%timeit` fait de même.

```python
import timeit
import numpy as np

tableau = np.arange(1_000_000)
liste = list(range(1_000_000))
t_liste = min(timeit.repeat(lambda: sum(x * x for x in liste), number=3, repeat=3)) / 3
t_numpy = min(timeit.repeat(lambda: (tableau * tableau).sum(), number=3, repeat=3)) / 3
print(f"Rapport : environ {t_liste / t_numpy:.0f}")
```

## Pourquoi NumPy est-il plus rapide ?

Trois raisons principales :

1. **Un type unique.** Dans une liste, chaque élément est un objet Python complet ; à chaque opération, l'interpréteur vérifie son type. Dans un tableau, le `dtype` est connu une fois pour toutes.
2. **Des données contiguës.** Les valeurs d'un tableau sont rangées côte à côte en mémoire, sans intermédiaire ; une liste stocke des **références** vers des objets dispersés.
3. **Des boucles compilées.** `tableau * tableau` lance une boucle écrite en C, compilée, qui peut aussi exploiter les instructions vectorielles du processeur.

## La mémoire aussi

Un tableau `int64` occupe 8 octets par élément. Une liste stocke 8 octets par **référence** (sur un système 64 bits), auxquels s'ajoute la taille de chaque objet entier :

```python
import sys
import numpy as np

n = 1000
tableau = np.arange(n)
liste = list(range(n))
print("Tableau (données) :", tableau.nbytes, "octets")
print("Liste (références seules) :", sys.getsizeof(liste) - sys.getsizeof([]), "octets")
print("Un entier Python :", sys.getsizeof(500), "octets")
print("Un élément int64 :", tableau.itemsize, "octets")
```

```text
Tableau (données) : 8000 octets
Liste (références seules) : 8000 octets
Un entier Python : 28 octets
Un élément int64 : 8 octets
```

Ces chiffres correspondent à CPython sur un système 64 bits ; ils peuvent légèrement varier selon la version de Python. Un entier Python pèse plusieurs fois plus lourd qu'une case `int64`.

Vous pouvez encore diviser la mémoire par deux en choisissant `float32` au lieu de `float64` quand la précision suffit (mesures physiques, images…).

## Règle d'or : pas de boucle Python sur les éléments

Le gain de NumPy disparaît si vous parcourez le tableau avec une boucle `for` : chaque accès redevient une opération Python. Comparez deux façons de calculer des prix TTC remisés :

```python
import numpy as np

prix = np.array([12.0, 45.5, 8.9, 120.0, 33.3])

# Version boucle : à éviter
resultat_boucle = np.zeros(len(prix))
for i in range(len(prix)):
    if prix[i] > 40:
        resultat_boucle[i] = prix[i] * 0.9 * 1.2
    else:
        resultat_boucle[i] = prix[i] * 1.2

# Version vectorisée
resultat_vect = np.where(prix > 40, prix * 0.9, prix) * 1.2

print(np.round(resultat_vect, 2))
print(np.allclose(resultat_boucle, resultat_vect))
```

```text
[ 14.4   49.14  10.68 129.6   39.96]
True
```

La version vectorisée est plus courte, plus lisible une fois l'habitude prise, et bien plus rapide sur de grands tableaux.

| À éviter | À préférer |
|---|---|
| `for` sur les éléments avec un `if` | `np.where`, masques |
| boucle qui additionne | `sum`, `mean`, `cumsum` |
| `np.append` à chaque tour de boucle | liste puis `np.array`, ou `np.zeros` préalloué |
| deux boucles imbriquées sur deux tableaux | broadcasting |
| `np.vectorize(fonction)` pour gagner du temps | une vraie formule vectorisée |

> `np.vectorize` rend une fonction Python applicable à un tableau, mais il s'agit d'une commodité d'écriture : en interne, il exécute toujours une boucle Python. La documentation de NumPy précise qu'il n'est pas conçu pour la performance.

## Quand NumPy n'est pas utile

Pour une dizaine de valeurs, ou pour des données hétérogènes (texte, objets variés), une liste ou un dictionnaire reste parfaitement adapté : créer un tableau a un petit coût fixe. NumPy brille sur **beaucoup de nombres du même type**.

## Éviter des copies inutiles

Sur de très grands tableaux, chaque expression crée un nouveau tableau temporaire. Les opérateurs en place (`+=`, `*=`) et le paramètre `out` des ufuncs écrivent directement dans un tableau existant :

```python
import numpy as np

a = np.arange(5, dtype=float)
a *= 2
np.sqrt(a, out=a)
print(np.round(a, 3))
```

```text
[0.    1.414 2.    2.449 2.828]
```

N'optimisez ainsi que si la mémoire pose réellement problème : la lisibilité compte d'abord.

## À retenir

- Mesurez avec `time.perf_counter()` ou `timeit` ; les durées varient selon la machine, seuls les ordres de grandeur comptent.
- NumPy est rapide grâce à un type unique, des données contiguës et des boucles compilées.
- Un tableau `int64` utilise 8 octets par valeur, bien moins qu'une liste d'entiers Python.
- Évitez les boucles Python sur les éléments : masques, `np.where`, agrégations et broadcasting les remplacent.
- `np.vectorize` n'accélère pas ; pour de petites données hétérogènes, les structures Python suffisent.

## Exercices

### Exercice 1 — Vectoriser une boucle

Réécrivez sans boucle ce calcul de la distance totale parcourue entre des points successifs d'un trajet, puis vérifiez que les résultats sont égaux.

```python
import numpy as np

x = np.array([0.0, 3.0, 3.0, 7.0])
y = np.array([0.0, 4.0, 10.0, 13.0])
total = 0.0
for i in range(1, len(x)):
    total += ((x[i] - x[i - 1]) ** 2 + (y[i] - y[i - 1]) ** 2) ** 0.5
print(total)
```

```text
16.0
```

```solution-python
import numpy as np

x = np.array([0.0, 3.0, 3.0, 7.0])
y = np.array([0.0, 4.0, 10.0, 13.0])
dx = x[1:] - x[:-1]
dy = y[1:] - y[:-1]
total = np.sqrt(dx ** 2 + dy ** 2).sum()
print(total)
```

```text
16.0
```

`x[1:] - x[:-1]` calcule d'un coup tous les écarts entre points successifs (NumPy propose aussi `np.diff(x)`).

### Exercice 2 — Plafonner sans boucle

Remplacez cette boucle par une seule instruction NumPy et vérifiez l'égalité avec `np.array_equal`.

```python
import numpy as np

notes = np.array([14, 22, 18, 25, 9])
resultat = notes.copy()
for i in range(len(resultat)):
    if resultat[i] > 20:
        resultat[i] = 20
print(resultat)
```

```text
[14 20 18 20  9]
```

```solution-python
import numpy as np

notes = np.array([14, 22, 18, 25, 9])
resultat = np.minimum(notes, 20)
print(resultat)
print(np.array_equal(resultat, np.clip(notes, None, 20)))
```

```text
[14 20 18 20  9]
True
```

`np.minimum(notes, 20)` et `np.clip(notes, None, 20)` donnent le même résultat ; `None` signifie « pas de borne inférieure ».
"""

M5_L3 = r"""
## Le projet

Vous êtes chargé d'analyser les résultats d'une classe fictive. Chaque élève a une note sur 20 dans quatre matières, chacune avec un **coefficient**. Votre programme doit :

1. calculer la moyenne pondérée de chaque élève ;
2. produire les statistiques de chaque matière ;
3. attribuer une mention à chaque élève ;
4. établir un classement ;
5. repérer les points forts et les points faibles ;
6. passer à l'échelle sur une promotion simulée de 300 élèves.

Ce mini-projet mobilise toute la formation : création de tableaux, indexation, masques, broadcasting, agrégations par axe, produit matriciel et aléatoire reproductible. Chaque étape est un bloc autonome que vous pouvez exécuter seul.

## Étape 1 — Les données

Les notes sont rangées dans une matrice : une ligne par élève, une colonne par matière.

```python
import numpy as np

eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo", "Sara", "Yanis"])
matieres = np.array(["Maths", "Français", "Histoire", "Anglais"])
coefs = np.array([4, 3, 2, 2])
notes = np.array([
    [14.5, 12.0, 11.0, 16.0],
    [ 8.0,  9.5, 12.5, 10.0],
    [17.0, 15.5, 14.0, 18.0],
    [11.0,  7.5,  9.0, 12.5],
    [12.5, 16.0, 15.5, 13.0],
    [ 6.5, 10.0,  8.0,  9.5],
    [15.0, 13.5, 17.0, 14.0],
    [10.0, 11.0, 10.5,  7.0],
])
print(notes.shape, notes.dtype)
print("Notes valides :", ((notes >= 0) & (notes <= 20)).all())
```

```text
(8, 4) float64
Notes valides : True
```

> Vérifier les données dès le départ (forme, type, valeurs dans `[0, 20]`) évite des conclusions fausses plus tard.

## Étape 2 — Moyennes pondérées

La moyenne pondérée d'un élève est le produit scalaire de ses notes et des coefficients, divisé par la somme des coefficients. Le produit matrice-vecteur `notes @ coefs` le calcule pour tous les élèves d'un coup :

```python
import numpy as np

eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo", "Sara", "Yanis"])
coefs = np.array([4, 3, 2, 2])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
moyennes = notes @ coefs / coefs.sum()
for nom, moy in zip(eleves, moyennes):
    print(f"{nom:6} {moy:5.2f}")
print("Moyenne de la classe :", round(moyennes.mean(), 2))
```

```text
Lina   13.45
Hugo    9.59
Inès   16.23
Noah    9.95
Jade   14.09
Malo    8.27
Sara   14.77
Yanis   9.82
Moyenne de la classe : 12.02
```

## Étape 3 — Statistiques par matière

Les agrégations avec `axis=0` donnent un résultat par colonne, donc par matière :

```python
import numpy as np

matieres = np.array(["Maths", "Français", "Histoire", "Anglais"])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
moy = notes.mean(axis=0)
med = np.median(notes, axis=0)
ecart = notes.std(axis=0)
reussite = (notes >= 10).mean(axis=0) * 100
print(f"{'Matière':9} {'Moy':>6} {'Méd':>6} {'Écart':>6} {'≥10':>5}")
for i in range(len(matieres)):
    print(f"{matieres[i]:9} {moy[i]:6.2f} {med[i]:6.2f} {ecart[i]:6.2f} {reussite[i]:4.0f}%")
print("Matière la plus dispersée :", matieres[ecart.argmax()])
```

```text
Matière      Moy    Méd  Écart   ≥10
Maths      11.81  11.75   3.38   75%
Français   11.88  11.50   2.78   75%
Histoire   12.19  11.75   2.95   75%
Anglais    12.50  12.75   3.36   75%
Matière la plus dispersée : Maths
```

La boucle ne sert ici qu'à **mettre en forme** l'affichage : tous les calculs sont vectorisés.

## Étape 4 — Les mentions

On attribue une mention selon la moyenne : « Très bien » à partir de 16, « Bien » à partir de 14, « Assez bien » à partir de 12, « Passable » à partir de 10, sinon « Insuffisant ». `np.select` généralise `np.where` à plusieurs conditions : il prend la **première** condition vraie de la liste.

```python
import numpy as np

eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo", "Sara", "Yanis"])
coefs = np.array([4, 3, 2, 2])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
moyennes = notes @ coefs / coefs.sum()
conditions = [moyennes >= 16, moyennes >= 14, moyennes >= 12, moyennes >= 10]
libelles = ["Très bien", "Bien", "Assez bien", "Passable"]
mentions = np.select(conditions, libelles, default="Insuffisant")
for nom, moy, mention in zip(eleves, moyennes, mentions):
    print(f"{nom:6} {moy:5.2f}  {mention}")
valeurs, effectifs = np.unique(mentions, return_counts=True)
print(dict(zip(valeurs.tolist(), effectifs.tolist())))
```

```text
Lina   13.45  Assez bien
Hugo    9.59  Insuffisant
Inès   16.23  Très bien
Noah    9.95  Insuffisant
Jade   14.09  Bien
Malo    8.27  Insuffisant
Sara   14.77  Bien
Yanis   9.82  Insuffisant
{'Assez bien': 1, 'Bien': 2, 'Insuffisant': 4, 'Très bien': 1}
```

L'ordre des conditions est essentiel : une moyenne de 17 vérifie aussi `>= 14`, mais `np.select` retient la première condition vraie, « Très bien ». La méthode `tolist()` convertit un tableau en liste Python, pour un affichage plus simple du dictionnaire.

## Étape 5 — Le classement

`np.argsort` sur les moyennes, inversé, donne l'ordre du meilleur au moins bon :

```python
import numpy as np

eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo", "Sara", "Yanis"])
coefs = np.array([4, 3, 2, 2])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
moyennes = notes @ coefs / coefs.sum()
ordre = np.argsort(moyennes)[::-1]
for rang, i in enumerate(ordre, start=1):
    print(f"{rang}. {eleves[i]:6} {moyennes[i]:.2f}")
```

```text
1. Inès   16.23
2. Sara   14.77
3. Jade   14.09
4. Lina   13.45
5. Noah   9.95
6. Yanis  9.82
7. Hugo   9.59
8. Malo   8.27
```

> En cas d'égalité parfaite entre deux moyennes, l'ordre entre les ex æquo dépend de l'algorithme de tri. Pour un classement officiel, définissez une règle de départage explicite (par exemple la note de la matière au plus fort coefficient).

## Étape 6 — Points forts et points faibles

Pour chaque élève, on compare chaque note à **sa propre** moyenne simple, grâce à `keepdims=True`, puis on repère la matière la plus forte et la plus faible avec `argmax` et `argmin` selon `axis=1`. On signale aussi les élèves ayant au moins une note sous 8 :

```python
import numpy as np

eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo", "Sara", "Yanis"])
matieres = np.array(["Maths", "Français", "Histoire", "Anglais"])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
ecarts = notes - notes.mean(axis=1, keepdims=True)
fort = matieres[ecarts.argmax(axis=1)]
faible = matieres[ecarts.argmin(axis=1)]
for nom, f, fa in zip(eleves, fort, faible):
    print(f"{nom:6} point fort : {f:9} point faible : {fa}")
alerte = (notes < 8).any(axis=1)
print("À accompagner :", eleves[alerte])
```

```text
Lina   point fort : Anglais   point faible : Histoire
Hugo   point fort : Histoire  point faible : Maths
Inès   point fort : Anglais   point faible : Histoire
Noah   point fort : Anglais   point faible : Français
Jade   point fort : Français  point faible : Maths
Malo   point fort : Français  point faible : Maths
Sara   point fort : Histoire  point faible : Français
Yanis  point fort : Français  point faible : Anglais
À accompagner : ['Noah' 'Malo' 'Yanis']
```

## Étape 7 — Passer à l'échelle

Le même code fonctionne pour une promotion entière. Simulons 300 élèves avec une graine fixée : notes suivant une loi normale de moyenne 11 et d'écart type 3,5, bornées à `[0, 20]` avec `np.clip` et arrondies au demi-point.

```python
import numpy as np

rng = np.random.default_rng(42)
coefs = np.array([4, 3, 2, 2])
brut = rng.normal(11, 3.5, size=(300, 4))
notes = np.round(np.clip(brut, 0, 20) * 2) / 2
moyennes = notes @ coefs / coefs.sum()

print("Forme :", notes.shape)
print("Moyenne de la promotion :", round(moyennes.mean(), 2))
print("Médiane :", round(np.median(moyennes), 2))
print("Taux de réussite :", round((moyennes >= 10).mean() * 100, 1), "%")
print(f"Meilleure moyenne : {moyennes.max():.2f} (élève n° {moyennes.argmax()})")
bornes = np.array([0, 8, 10, 12, 14, 16, 20.01])
effectifs = [int(((moyennes >= bas) & (moyennes < haut)).sum()) for bas, haut in zip(bornes[:-1], bornes[1:])]
print("Répartition :", effectifs)
```

```text
Forme : (300, 4)
Moyenne de la promotion : 10.9
Médiane : 10.93
Taux de réussite : 68.3 %
Meilleure moyenne : 15.68 (élève n° 113)
Répartition : [15, 80, 119, 71, 15, 0]
```

Arrondir au demi-point se fait en multipliant par 2, en arrondissant à l'entier, puis en divisant par 2. La dernière borne, 20.01, permet d'inclure une éventuelle moyenne de 20 dans la dernière tranche. Les tranches de la répartition sont : `[0, 8[`, `[8, 10[`, `[10, 12[`, `[12, 14[`, `[14, 16[` et `[16, 20]`.

> Les données étant simulées, ces chiffres ne décrivent aucune classe réelle. Ils montrent simplement que le même code traite 8 ou 300 élèves sans modification.

## Étape 8 — Tout rassembler dans une fonction

Pour réutiliser l'analyse, on l'encapsule dans une fonction qui renvoie un dictionnaire de résultats :

```python
import numpy as np

def analyser(notes, coefs, seuil=10):
    # Renvoie les indicateurs principaux d'une classe (notes : élèves x matières).
    notes = np.asarray(notes, dtype=float)
    coefs = np.asarray(coefs, dtype=float)
    if notes.ndim != 2 or notes.shape[1] != coefs.size:
        raise ValueError("forme des notes incompatible avec les coefficients")
    moyennes = notes @ coefs / coefs.sum()
    return {
        "moyennes": np.round(moyennes, 2),
        "moyenne_classe": round(float(moyennes.mean()), 2),
        "reussite_pct": round(float((moyennes >= seuil).mean() * 100), 1),
        "moyenne_par_matiere": np.round(notes.mean(axis=0), 2),
        "rang": np.argsort(moyennes)[::-1],
    }

resultats = analyser([[12, 15, 9], [18, 14, 11], [8, 10, 13]], [2, 1, 1])
for cle, valeur in resultats.items():
    print(cle, ":", valeur)
```

```text
moyennes : [12.   15.25  9.75]
moyenne_classe : 12.33
reussite_pct : 66.7
moyenne_par_matiere : [12.67 13.   11.  ]
rang : [1 0 2]
```

`np.asarray` accepte aussi bien une liste qu'un tableau, et la vérification de forme produit un message clair au lieu d'une erreur de broadcasting obscure.

## À retenir

- Organisez les données en matrice (une ligne par individu, une colonne par variable) et vérifiez-les dès le départ.
- `notes @ coefs / coefs.sum()` calcule toutes les moyennes pondérées en une ligne.
- `axis=0` résume par matière, `axis=1` par élève ; `keepdims=True` permet de comparer chaque note à la moyenne de l'élève.
- `np.select` attribue des catégories selon plusieurs seuils ; `np.argsort(...)[::-1]` classe.
- Un code vectorisé passe sans modification de 8 à des centaines d'élèves ; une graine fixée rend la simulation reproductible.

## Pour aller plus loin

### Défi 1 — Matière la plus réussie

Avec les données de l'étape 1, affichez la matière où la proportion de notes supérieures ou égales à 12 est la plus forte.

```solution-python
import numpy as np

matieres = np.array(["Maths", "Français", "Histoire", "Anglais"])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
taux = (notes >= 12).mean(axis=0)
print(taux)
print(matieres[taux.argmax()])
```

```text
[0.5   0.5   0.5   0.625]
Anglais
```

### Défi 2 — Simuler un changement de coefficients

Que deviennent les moyennes si toutes les matières ont le coefficient 1 ? Affichez les élèves dont la mention changerait de « admis » (moyenne ≥ 10) à « non admis », ou l'inverse.

```solution-python
import numpy as np

eleves = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade", "Malo", "Sara", "Yanis"])
notes = np.array([[14.5, 12.0, 11.0, 16.0], [8.0, 9.5, 12.5, 10.0], [17.0, 15.5, 14.0, 18.0],
                  [11.0, 7.5, 9.0, 12.5], [12.5, 16.0, 15.5, 13.0], [6.5, 10.0, 8.0, 9.5],
                  [15.0, 13.5, 17.0, 14.0], [10.0, 11.0, 10.5, 7.0]])
avant = notes @ np.array([4, 3, 2, 2]) / 11
apres = notes.mean(axis=1)
change = (avant >= 10) != (apres >= 10)
print(np.round(avant, 2))
print(np.round(apres, 2))
print("Statut modifié :", eleves[change])
```

```text
[13.45  9.59 16.23  9.95 14.09  8.27 14.77  9.82]
[13.38 10.   16.12 10.   14.25  8.5  14.88  9.62]
Statut modifié : ['Hugo' 'Noah']
```

Comparer deux masques avec `!=` revient à un « ou exclusif » : vrai quand exactement un des deux est vrai.
"""

# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
QUIZ_M3 = [
    ("single", "Qu'affiche ce programme ?", "import numpy as np\na = np.array([1, 2, 3])\nb = np.array([10, 20, 30])\nprint(a * b)",
     ["[10 40 90]", "140", "[11 22 33]", "Une erreur"], [0],
     "Entre deux tableaux de même forme, * multiplie élément par élément : 1×10, 2×20, 3×30. La somme 140 correspondrait au produit scalaire (a @ b)."),
    ("single", "Quelle est la forme du résultat de np.zeros((4, 3)) + np.zeros(3) ?", None,
     ["(4, 3)", "(3, 4)", "(4,)", "Une erreur"], [0],
     "En partant de la droite, 3 et 3 sont égaux ; le tableau (3,) est complété en (1, 3) puis étiré sur les 4 lignes : le résultat a la forme (4, 3)."),
    ("single", "Que donne np.zeros((4, 3)) + np.zeros(4) ?", None,
     ["Un tableau (4, 3)", "Un tableau (4, 4)", "Une erreur de broadcasting", "Un tableau (3, 4)"], [2],
     "Un tableau (4,) s'aligne sur la dernière dimension, qui vaut 3 : 4 et 3 sont différents et aucun ne vaut 1, donc NumPy lève une erreur. Il faudrait le transformer en colonne (4, 1)."),
    ("multiple", "Quelles écritures transforment v (forme (5,)) en colonne de forme (5, 1) ?", None,
     ["v.reshape(-1, 1)", "v[:, np.newaxis]", "v.T", "v[:, None]"], [0, 1, 3],
     "reshape(-1, 1), [:, np.newaxis] et [:, None] ajoutent une dimension de taille 1. La transposée d'un tableau 1D ne change rien : v.T a toujours la forme (5,)."),
    ("single", "Que vaut np.round(np.array([0.5, 1.5, 2.5])) ?", None,
     ["[1. 2. 3.]", "[0. 2. 2.]", "[0. 1. 2.]", "[1. 1. 3.]"], [1],
     "NumPy arrondit les valeurs situées exactement à mi-chemin vers l'entier pair le plus proche : 0.5 donne 0, 1.5 donne 2 et 2.5 donne 2."),
    ("true_false", "Avec NumPy, np.array([1.0]) / 0 lève une exception ZeroDivisionError qui arrête le programme.", None,
     ["Vrai", "Faux"], [1],
     "NumPy ne lève pas d'exception : il produit inf (ou nan pour 0/0) et affiche seulement un avertissement RuntimeWarning."),
    ("single", "Quelle expression teste correctement si les valeurs de x sont manquantes (nan) ?", None,
     ["x == np.nan", "x is np.nan", "np.isnan(x)", "x == None"], [2],
     "nan n'est égal à rien, pas même à lui-même : x == np.nan renvoie toujours False. np.isnan teste chaque élément correctement."),
    ("single", "Avec m = np.array([4, 1, 3]), que vaut np.argsort(m) ?", None,
     ["[1 3 4]", "[2 0 1]", "[1 2 0]", "[0 2 1]"], [2],
     "argsort renvoie les indices qui trient le tableau : la plus petite valeur (1) est à l'indice 1, puis 3 à l'indice 2, puis 4 à l'indice 0."),
    ("multiple", "Quelles affirmations sont vraies ?", None,
     ["np.sort(a) renvoie une copie triée", "a.sort() trie le tableau en place",
      "np.unique renvoie les valeurs distinctes triées", "np.clip(a, 0, 20) supprime les valeurs hors de [0, 20]"],
     [0, 1, 2],
     "sort renvoie une copie, la méthode sort trie en place et unique renvoie des valeurs distinctes triées. clip ne supprime rien : il remplace les valeurs hors limites par la borne la plus proche."),
    ("single", "Deux matrices a et b ont la forme (2, 3). Quelle est la forme de np.vstack([a, b]) ?", None,
     ["(2, 6)", "(4, 3)", "(2, 2, 3)", "(12,)"], [1],
     "vstack empile verticalement, c'est-à-dire ajoute des lignes : 2 + 2 = 4 lignes de 3 colonnes. hstack donnerait (2, 6)."),
]

QUIZ_M4 = [
    ("single", "Pour une matrice notes de forme (30, 5) (30 élèves, 5 matières), quelle est la forme de notes.mean(axis=0) ?", None,
     ["(30,)", "(5,)", "(30, 5)", "()"], [1],
     "L'axe 0 (les 30 lignes) est agrégé et disparaît : il reste une moyenne par colonne, soit par matière, de forme (5,)."),
    ("single", "Comment obtenir la moyenne de chaque élève, avec une ligne par élève ?", None,
     ["notes.mean()", "notes.mean(axis=0)", "notes.mean(axis=1)", "np.mean(notes, 0)"], [2],
     "axis=1 parcourt chaque ligne de gauche à droite : on obtient un résultat par ligne, donc par élève."),
    ("single", "Qu'affiche ce programme ?", "import numpy as np\nv = np.array([3, 9, 2, 9])\nprint(v.argmax())",
     ["9", "1", "3", "[1 3]"], [1],
     "argmax renvoie l'indice du maximum, pas sa valeur ; en cas d'égalité, c'est l'indice de la première occurrence : 1."),
    ("multiple", "Le tableau x contient des nan. Quelles instructions calculent une moyenne qui ignore les valeurs manquantes ?", None,
     ["x.mean()", "np.nanmean(x)", "x[~np.isnan(x)].mean()", "np.mean(x)"], [1, 2],
     "np.nanmean ignore les nan, et filtrer d'abord avec le masque ~np.isnan(x) donne le même résultat. x.mean() et np.mean(x) renvoient nan dès qu'une valeur manque."),
    ("true_false", "La médiane est moins sensible aux valeurs extrêmes que la moyenne.", None,
     ["Vrai", "Faux"], [0],
     "La médiane ne dépend que de la valeur du milieu une fois les données triées : un salaire très élevé change fortement la moyenne, presque pas la médiane."),
    ("single", "Pourquoi écrire notes - notes.mean(axis=1, keepdims=True) plutôt que notes - notes.mean(axis=1) ?", None,
     ["Pour arrondir le résultat", "Pour que la moyenne par ligne ait la forme (n, 1) et se diffuse sur chaque ligne",
      "Pour trier les moyennes", "Pour ignorer les valeurs manquantes"], [1],
     "keepdims=True conserve l'axe agrégé avec une taille 1 : la moyenne devient une colonne (n, 1), soustraite à chaque ligne. Sans lui, le vecteur (n,) s'aligne sur les colonnes."),
    ("single", "Qu'affiche ce programme ?", "import numpy as np\nA = np.array([[1, 2], [3, 4]])\nprint(A @ np.array([1, 1]))",
     ["[3 7]", "[4 6]", "[[1 2] [3 4]]", "10"], [0],
     "A @ v calcule le produit scalaire de chaque ligne de A avec v : 1 + 2 = 3 et 3 + 4 = 7."),
    ("multiple", "Quelles affirmations sur le produit matriciel sont vraies ?", None,
     ["A @ B est possible si A a autant de colonnes que B a de lignes", "A * B calcule le produit matriciel",
      "Une matrice (2, 3) multipliée par une matrice (3, 5) donne une matrice (2, 5)", "A @ B et B @ A sont toujours égaux"],
     [0, 2],
     "Le produit (n, k) @ (k, m) donne (n, m). * multiplie élément par élément et le produit matriciel n'est pas commutatif."),
    ("single", "Quelle fonction faut-il privilégier pour résoudre le système A x = b ?", None,
     ["np.linalg.inv(A) * b", "np.linalg.solve(A, b)", "A / b", "np.linalg.det(A) @ b"], [1],
     "np.linalg.solve résout directement le système, de façon plus rapide et plus précise que de calculer l'inverse. inv(A) * b serait de plus une multiplication élément par élément."),
    ("true_false", "Pour vérifier une solution x calculée en décimaux, np.allclose(A @ x, b) est plus fiable que (A @ x == b).all().", None,
     ["Vrai", "Faux"], [0],
     "Les calculs en décimaux produisent de minuscules erreurs d'arrondi : np.allclose tolère ces écarts, alors que l'égalité stricte peut échouer pour une solution correcte."),
]

QUIZ_M5 = [
    ("single", "Quelle est la façon recommandée de créer un générateur aléatoire reproductible ?", None,
     ["rng = np.random.default_rng(42)", "rng = np.random(42)", "rng = random.seed(42)", "rng = np.rng(42)"], [0],
     "default_rng(graine) crée un générateur moderne ; la même graine produit toujours la même suite de tirages."),
    ("single", "Quelles valeurs peut produire rng.integers(1, 7, size=5) ?", None,
     ["Des entiers de 1 à 7", "Des entiers de 1 à 6", "Des décimaux entre 1 et 7", "Des entiers de 0 à 6"], [1],
     "La borne haute de integers est exclue (comme pour range) : on obtient des entiers de 1 à 6, comme un dé."),
    ("true_false", "Deux générateurs créés avec np.random.default_rng(42) produisent la même suite de nombres.", None,
     ["Vrai", "Faux"], [0],
     "Les nombres sont pseudo-aléatoires : ils sont calculés à partir de la graine. Même graine, même suite : c'est ce qui rend une expérience reproductible."),
    ("multiple", "Quelles instructions tirent 3 élèves différents dans le tableau eleves ?", None,
     ["rng.choice(eleves, size=3, replace=False)", "rng.choice(eleves, size=3)", "rng.permutation(eleves)[:3]",
      "rng.integers(0, 3)"], [0, 2],
     "replace=False interdit les doublons, et les 3 premiers éléments d'une permutation sont forcément distincts. Par défaut, choice tire avec remise (doublons possibles) ; integers(0, 3) ne renvoie qu'un nombre."),
    ("single", "Que génère rng.normal(170, 8, 1000) ?", None,
     ["1000 valeurs entre 162 et 178", "1000 valeurs d'une loi normale de moyenne 170 et d'écart type 8",
      "8 valeurs de moyenne 170", "1000 entiers entre 170 et 8"], [1],
     "Les paramètres sont la moyenne, l'écart type et le nombre de tirages. Les valeurs ne sont pas bornées : environ 68 % tombent entre 162 et 178."),
    ("multiple", "Pourquoi les calculs NumPy sont-ils généralement plus rapides qu'une boucle sur une liste ?", None,
     ["Les éléments ont un type unique connu à l'avance", "Les données sont rangées de façon contiguë en mémoire",
      "Les boucles sont exécutées par du code compilé", "NumPy utilise toujours la carte graphique"], [0, 1, 2],
     "Type unique, mémoire contiguë et boucles compilées expliquent le gain. NumPy calcule sur le processeur ; il n'utilise pas la carte graphique."),
    ("true_false", "np.vectorize transforme une fonction Python en calcul compilé aussi rapide qu'une ufunc.", None,
     ["Vrai", "Faux"], [1],
     "np.vectorize est une commodité d'écriture : il exécute toujours une boucle Python en interne. Pour gagner du temps, il faut une vraie formule vectorisée."),
    ("single", "Quelle instruction remplace cette boucle ?", "for i in range(len(p)):\n    if p[i] > 100:\n        p[i] = 100",
     ["p = np.max(p, 100)", "p = np.minimum(p, 100)", "p = np.maximum(p, 100)", "p = p[p <= 100]"], [1],
     "np.minimum compare chaque élément à 100 et garde le plus petit : les valeurs au-dessus de 100 sont ramenées à 100. p[p <= 100] supprimerait des éléments au lieu de les plafonner."),
    ("single", "Dans le mini-projet, que calcule notes @ coefs / coefs.sum() pour une matrice notes (élèves × matières) ?", None,
     ["La moyenne de chaque matière", "La moyenne pondérée de chaque élève", "La note maximale de chaque élève",
      "Le classement des élèves"], [1],
     "Chaque ligne (un élève) est multipliée par les coefficients puis sommée ; divisée par la somme des coefficients, on obtient la moyenne pondérée de l'élève."),
    ("single", "Avec np.select([m >= 16, m >= 14, m >= 12], ['TB', 'B', 'AB'], default='-'), quelle mention reçoit une moyenne de 17 ?", None,
     ["B", "AB", "TB", "Les trois"], [2],
     "np.select retient la première condition vraie dans l'ordre de la liste : 17 >= 16 est vrai, donc la mention est TB, même si les conditions suivantes sont aussi vraies."),
]
