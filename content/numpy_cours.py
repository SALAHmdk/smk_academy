"""Contenu de la formation « NumPy » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content numpy_cours`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Le fichier s'appelle numpy_cours.py (et non numpy.py) pour ne pas masquer la bibliothèque NumPy.

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (NumPy 2.x),
```solution-python pour les corrections (affichées repliées). Chaque bloc est autonome
(il commence par `import numpy as np`) afin d'être exécuté et vérifié seul.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("numpy_cours_m3_m5", _Path(__file__).with_name("numpy_cours_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "numpy",
    "title": "NumPy",
    "subtitle": "Calcul numérique efficace en Python.",
    "description": (
        "NumPy est la bibliothèque de calcul numérique sur laquelle reposent pandas, scikit-learn ou matplotlib. "
        "Cette formation vous apprend à créer et manipuler des tableaux, à remplacer les boucles par des calculs "
        "vectorisés, à résumer des données selon un axe et à utiliser l'algèbre linéaire de base. "
        "Chaque leçon propose des exemples exécutés et des exercices corrigés, chaque module se termine par un "
        "quiz noté sur 20, et un mini-projet d'analyse de notes conclut le parcours."
    ),
    "category": "Data Science",
    "category_slug": "data-science",
    "topic": "NumPy",
    "cover_label": "Np",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Créer et manipuler des tableaux (création, type, forme, indexation, découpage)",
        "Vectoriser des calculs grâce aux opérations élément par élément, au broadcasting et aux agrégations",
        "Utiliser l'algèbre linéaire de base (produit matriciel, résolution de systèmes)",
    ],
    "prerequisites": [
        "Python pour débutants (variables, listes, boucles, fonctions)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 30,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir NumPy et le ndarray
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Pourquoi une bibliothèque de calcul ?

Les listes Python sont souples : elles peuvent contenir des nombres, du texte, d'autres listes, le tout mélangé. Cette souplesse a un coût. Pour calculer sur un million de nombres, Python doit parcourir la liste élément par élément, vérifier à chaque fois le type de la valeur, puis faire le calcul. C'est lent, et le code devient vite long.

**NumPy** (pour *Numerical Python*) résout ce problème. C'est une bibliothèque, c'est-à-dire un ensemble de fonctions prêtes à l'emploi, qui apporte un nouveau type d'objet : le **tableau NumPy**, appelé `ndarray` (*N-dimensional array*, « tableau à N dimensions »). Ses atouts :

- tous ses éléments ont **le même type** (par exemple des nombres décimaux) et sont rangés côte à côte en mémoire ;
- les calculs sont exécutés par du code compilé, bien plus rapide qu'une boucle Python ;
- on écrit `a * 2` au lieu d'une boucle : c'est la **vectorisation**.

NumPy est la fondation de tout l'écosystème scientifique Python : pandas, SciPy, scikit-learn ou matplotlib manipulent des tableaux NumPy en interne. Le maîtriser vous servira dans toute la suite de votre parcours en data.

## Installer et importer NumPy

NumPy ne fait pas partie de la bibliothèque standard. Installez-le une fois dans un terminal :

```bash
pip install numpy
```

> Dans un environnement comme Anaconda, Google Colab ou Jupyter, NumPy est généralement déjà installé.

Dans vos programmes, l'usage universel est de l'importer sous l'alias `np` :

```python
import numpy as np

print(np.__version__)
```

```text
2.5.3
```

Votre numéro de version peut différer. Cette formation utilise **NumPy 2.x** ; les notions présentées fonctionnent aussi pour l'essentiel avec les versions 1.x, mais l'affichage de certains résultats peut légèrement varier.

> Ne nommez jamais l'un de vos fichiers `numpy.py` : Python l'importerait à la place de la vraie bibliothèque, et `np.array` deviendrait introuvable.

## Votre premier tableau

La fonction `np.array()` transforme une liste Python en tableau NumPy :

```python
import numpy as np

notes = np.array([12, 15, 9, 18, 14])
print(notes)
print(type(notes))
```

```text
[12 15  9 18 14]
<class 'numpy.ndarray'>
```

Remarquez l'affichage : des crochets, mais **pas de virgules** entre les éléments. C'est la façon dont NumPy affiche ses tableaux avec `print()`.

## Liste ou tableau : la différence en un exemple

Ajoutons 1 point à chaque note. Avec une liste, il faut une boucle (ou une compréhension de liste) :

```python
notes_liste = [12, 15, 9, 18, 14]
bonus = [n + 1 for n in notes_liste]
print(bonus)
```

```text
[13, 16, 10, 19, 15]
```

Avec NumPy, l'opération s'applique directement à **tous** les éléments :

```python
import numpy as np

notes = np.array([12, 15, 9, 18, 14])
print(notes + 1)
print(notes * 2)
print(notes / 20)
```

```text
[13 16 10 19 15]
[24 30 18 36 28]
[0.6  0.75 0.45 0.9  0.7 ]
```

Attention : le même symbole n'a pas le même sens selon le type. Sur une liste, `*` **répète** la liste ; sur un tableau, il **multiplie** chaque élément.

```python
import numpy as np

print([1, 2, 3] * 2)
print(np.array([1, 2, 3]) * 2)
print([1, 2] + [3, 4])
print(np.array([1, 2]) + np.array([3, 4]))
```

```text
[1, 2, 3, 1, 2, 3]
[2 4 6]
[1, 2, 3, 4]
[4 6]
```

| Opération | Liste Python | Tableau NumPy |
|---|---|---|
| `x * 2` | répète la liste | multiplie chaque élément par 2 |
| `x + y` | met les listes bout à bout | additionne élément par élément |
| `x + 1` | erreur (`TypeError`) | ajoute 1 à chaque élément |
| Types mélangés | autorisés | un seul type pour tout le tableau |

## Des fonctions mathématiques intégrées

NumPy fournit des fonctions qui travaillent sur tout un tableau d'un coup :

```python
import numpy as np

notes = np.array([12, 15, 9, 18, 14])
print("Moyenne :", notes.mean())
print("Minimum :", notes.min())
print("Maximum :", notes.max())
print("Somme :", notes.sum())
```

```text
Moyenne : 13.6
Minimum : 9
Maximum : 18
Somme : 68
```

## Affichage avec print() ou dans la console

Dans une console interactive (Jupyter, terminal Python), taper simplement le nom d'une variable affiche sa **représentation** (`repr`), légèrement différente de `print()`. Depuis NumPy 2.0, un nombre isolé issu d'un calcul s'affiche avec son type :

```python
import numpy as np

notes = np.array([12, 15, 9, 18, 14])
print(repr(notes))
print(repr(notes.mean()))
print(notes.mean())
```

```text
array([12, 15,  9, 18, 14])
np.float64(13.6)
13.6
```

`np.float64(13.6)` signifie « le nombre 13,6 stocké en décimal 64 bits ». C'est bien un nombre, utilisable dans n'importe quel calcul ; seul l'affichage change. Dans cette formation, nous utilisons surtout `print()`.

## À retenir

- NumPy apporte le tableau `ndarray` : des éléments **du même type**, rangés de façon compacte en mémoire.
- On l'importe avec `import numpy as np` et on crée un tableau avec `np.array(liste)`.
- Les opérations (`+`, `*`, `/`…) s'appliquent **élément par élément**, sans boucle : c'est la vectorisation.
- `*` et `+` n'ont pas le même sens sur une liste et sur un tableau.
- Les méthodes `mean()`, `min()`, `max()`, `sum()` résument un tableau en une seule valeur.

## Exercices

### Exercice 1 — Conversion de prix

Une boutique affiche ses prix hors taxe : `[10, 25, 40, 8]` euros. Créez un tableau NumPy et affichez les prix TTC avec une TVA de 20 % (multipliez par 1,2).

```solution-python
import numpy as np

prix_ht = np.array([10, 25, 40, 8])
prix_ttc = prix_ht * 1.2
print(prix_ttc)
```

```text
[12.  30.  48.   9.6]
```

Les prix TTC sont des décimaux : NumPy a converti automatiquement le résultat en nombres à virgule. Le point final de `12.` ou de `48.` indique un décimal dont la partie après la virgule est nulle (NumPy, comme Python, utilise le point comme séparateur décimal).

### Exercice 2 — Liste ou tableau ?

Sans exécuter le code, prévoyez ce qu'affichent `print([5, 6] * 3)` et `print(np.array([5, 6]) * 3)`, puis vérifiez.

```solution-python
import numpy as np

print([5, 6] * 3)
print(np.array([5, 6]) * 3)
```

```text
[5, 6, 5, 6, 5, 6]
[15 18]
```

La liste est répétée trois fois ; le tableau voit chacun de ses éléments multiplié par 3.

### Exercice 3 — Températures

Les températures d'une semaine sont `[14, 17, 19, 16, 21, 23, 18]` °C. Affichez la moyenne, la plus basse et la plus haute.

```solution-python
import numpy as np

temperatures = np.array([14, 17, 19, 16, 21, 23, 18])
print("Moyenne :", temperatures.mean())
print("Min :", temperatures.min(), "- Max :", temperatures.max())
```

```text
Moyenne : 18.285714285714285
Min : 14 - Max : 23
```
"""

M1_L2 = r"""
## Plusieurs façons de créer un tableau

Écrire chaque valeur à la main convient pour cinq notes, pas pour mille. NumPy propose des **fonctions de création** pour fabriquer des tableaux de n'importe quelle taille en une ligne. Cette leçon passe en revue les plus utiles.

## À partir d'une liste : np.array()

Vous connaissez déjà `np.array()`. Avec une **liste de listes**, on obtient un tableau à deux dimensions, c'est-à-dire une **matrice** organisée en lignes et en colonnes :

```python
import numpy as np

matrice = np.array([[1, 2, 3],
                    [4, 5, 6]])
print(matrice)
```

```text
[[1 2 3]
 [4 5 6]]
```

Chaque liste intérieure devient une ligne. Toutes les lignes doivent avoir **la même longueur** : un tableau NumPy est toujours rectangulaire.

```python
import numpy as np

irregulier = np.array([[1, 2, 3], [4, 5]])
```

```text
Traceback (most recent call last):
  ...
ValueError: setting an array element with a sequence. The requested array has an inhomogeneous shape after 1 dimensions. The detected shape was (2,) + inhomogeneous part.
```

NumPy refuse de créer un tableau « en escalier » et l'explique : la forme (*shape*) n'est pas homogène.

## Des tableaux remplis d'une valeur

Pour préparer un tableau que vous remplirez ensuite, ou pour initialiser des compteurs :

```python
import numpy as np

print(np.zeros(5))
print(np.ones(3))
print(np.full(4, 7))
print(np.zeros((2, 3)))
```

```text
[0. 0. 0. 0. 0.]
[1. 1. 1.]
[7 7 7 7]
[[0. 0. 0.]
 [0. 0. 0.]]
```

- `np.zeros(n)` : `n` zéros ;
- `np.ones(n)` : `n` uns ;
- `np.full(n, valeur)` : `n` fois la même valeur.

Pour un tableau à deux dimensions, on passe la forme sous forme de **tuple** `(lignes, colonnes)` : attention aux doubles parenthèses dans `np.zeros((2, 3))`.

> Par défaut, `np.zeros` et `np.ones` créent des **décimaux** (d'où l'affichage `0.` et `1.`). Nous verrons à la leçon suivante comment choisir le type.

## Des suites de nombres : np.arange()

`np.arange()` fonctionne comme `range()`, mais renvoie directement un tableau :

```python
import numpy as np

print(np.arange(5))
print(np.arange(2, 10))
print(np.arange(0, 20, 5))
print(np.arange(0, 1, 0.25))
```

```text
[0 1 2 3 4]
[2 3 4 5 6 7 8 9]
[ 0  5 10 15]
[0.   0.25 0.5  0.75]
```

Comme `range()`, la borne de fin est **exclue**. Contrairement à `range()`, `np.arange()` accepte un pas décimal.

> Avec un pas décimal, les arrondis des nombres à virgule peuvent rendre incertain le nombre d'éléments obtenus. Dans ce cas, préférez `np.linspace()`.

## Des points régulièrement espacés : np.linspace()

`np.linspace(debut, fin, n)` crée `n` valeurs régulièrement réparties entre `debut` et `fin`, **fin incluse** :

```python
import numpy as np

print(np.linspace(0, 1, 5))
print(np.linspace(0, 100, 3))
```

```text
[0.   0.25 0.5  0.75 1.  ]
[  0.  50. 100.]
```

C'est l'outil idéal pour échantillonner un intervalle, par exemple pour tracer une courbe : vous choisissez le nombre de points plutôt que le pas.

| Fonction | Ce qu'on choisit | Fin incluse ? |
|---|---|---|
| `np.arange(debut, fin, pas)` | le pas | non |
| `np.linspace(debut, fin, n)` | le nombre de points | oui |

## La matrice identité : np.eye()

En algèbre linéaire, la **matrice identité** a des 1 sur la diagonale et des 0 ailleurs. `np.eye(n)` la crée :

```python
import numpy as np

print(np.eye(3))
```

```text
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

## Copier la forme d'un tableau existant

`np.zeros_like(a)` et `np.ones_like(a)` créent un tableau de même forme et de même type que `a` :

```python
import numpy as np

notes = np.array([[12, 15], [9, 18]])
print(np.zeros_like(notes))
```

```text
[[0 0]
 [0 0]]
```

## Et np.empty() ?

`np.empty(n)` réserve la mémoire **sans l'initialiser** : le tableau contient alors des valeurs quelconques, laissées par d'autres calculs. Il est un peu plus rapide, mais réservez-le aux cas où vous remplirez **toutes** les cases ensuite. En cas de doute, utilisez `np.zeros()`.

## Construire à partir d'une fonction : les compréhensions

Vous pouvez aussi partir d'une compréhension de liste, puis convertir. Mais, le plus souvent, un calcul vectorisé fait la même chose plus simplement :

```python
import numpy as np

carres_liste = np.array([i ** 2 for i in range(6)])
carres_numpy = np.arange(6) ** 2
print(carres_liste)
print(carres_numpy)
```

```text
[ 0  1  4  9 16 25]
[ 0  1  4  9 16 25]
```

La seconde version ne contient aucune boucle Python : c'est le style à privilégier avec NumPy.

## À retenir

- `np.array(liste)` crée un tableau ; une liste de listes donne un tableau 2D, qui doit être rectangulaire.
- `np.zeros`, `np.ones`, `np.full` créent des tableaux remplis ; la forme 2D se donne en tuple `(lignes, colonnes)`.
- `np.arange(debut, fin, pas)` exclut la fin ; `np.linspace(debut, fin, n)` l'inclut et fixe le nombre de points.
- `np.eye(n)` crée la matrice identité ; `np.zeros_like(a)` copie la forme de `a`.
- `np.empty` ne met pas les cases à zéro : à utiliser seulement si vous les remplissez toutes.

## Exercices

### Exercice 1 — Grille de températures

Créez un tableau de 3 lignes et 4 colonnes rempli de la valeur `20.5`, puis affichez-le.

```solution-python
import numpy as np

grille = np.full((3, 4), 20.5)
print(grille)
```

```text
[[20.5 20.5 20.5 20.5]
 [20.5 20.5 20.5 20.5]
 [20.5 20.5 20.5 20.5]]
```

### Exercice 2 — Les multiples de 7

Créez, sans boucle, le tableau des multiples de 7 compris entre 7 et 70 inclus.

```solution-python
import numpy as np

multiples = np.arange(7, 71, 7)
print(multiples)
```

```text
[ 7 14 21 28 35 42 49 56 63 70]
```

La borne de fin étant exclue, on écrit `71` (ou toute valeur entre 71 et 77) pour inclure 70. Autre solution : `np.arange(1, 11) * 7`.

### Exercice 3 — Échantillonner une heure

Vous mesurez une grandeur toutes les 15 minutes entre 0 et 60 minutes, bornes comprises. Créez le tableau des instants de mesure de deux façons : avec `np.arange` et avec `np.linspace`.

```solution-python
import numpy as np

print(np.arange(0, 61, 15))
print(np.linspace(0, 60, 5))
```

```text
[ 0 15 30 45 60]
[ 0. 15. 30. 45. 60.]
```

Les deux tableaux contiennent les mêmes instants. `np.arange` donne ici des entiers (toutes ses valeurs d'entrée sont entières), tandis que `np.linspace` renvoie toujours des décimaux par défaut.
"""

M1_L3 = r"""
## Les attributs d'un tableau

Un tableau NumPy n'est pas qu'une suite de valeurs : il connaît sa **forme** et le **type** de ses éléments. Ces informations sont accessibles par des **attributs**, qui s'écrivent sans parenthèses.

```python
import numpy as np

notes = np.array([[12, 15, 9],
                  [18, 14, 11]])
print("ndim  :", notes.ndim)
print("shape :", notes.shape)
print("size  :", notes.size)
print("dtype :", notes.dtype)
```

```text
ndim  : 2
shape : (2, 3)
size  : 6
dtype : int64
```

| Attribut | Signification | Ici |
|---|---|---|
| `ndim` | nombre de dimensions (d'axes) | 2 |
| `shape` | taille selon chaque dimension, sous forme de tuple | 2 lignes, 3 colonnes |
| `size` | nombre total d'éléments | 6 |
| `dtype` | type des éléments (*data type*) | entier 64 bits |

Pour un tableau à une dimension, `shape` est un tuple d'un seul élément, qui s'écrit avec une virgule : `(5,)`.

```python
import numpy as np

a = np.array([3, 1, 4, 1, 5])
print(a.shape, a.ndim)
```

```text
(5,) 1
```

> `len(a)` renvoie la taille de la **première** dimension seulement (le nombre de lignes en 2D). Pour le nombre total d'éléments, utilisez `a.size`.

## Le type des éléments : dtype

Tous les éléments d'un tableau ont le même type. NumPy le choisit automatiquement à la création :

```python
import numpy as np

print(np.array([1, 2, 3]).dtype)
print(np.array([1.5, 2, 3]).dtype)
print(np.array([True, False]).dtype)
print(np.array([1, 2.5, True]))
```

```text
int64
float64
bool
[1.  2.5 1. ]
```

Quand les valeurs sont mélangées, NumPy choisit un type capable de toutes les représenter : un seul décimal suffit pour que tout le tableau soit en `float64`, et `True` devient `1.`.

Les types les plus courants :

| dtype | Contenu | Taille d'un élément |
|---|---|---|
| `int64` | entiers de −2⁶³ à 2⁶³ − 1 | 8 octets |
| `int32` | entiers d'environ ±2,1 milliards | 4 octets |
| `float64` | décimaux en double précision | 8 octets |
| `float32` | décimaux en simple précision | 4 octets |
| `bool` | `True` ou `False` | 1 octet |

> Sur la plupart des systèmes 64 bits actuels, l'entier par défaut est `int64`. Ne soyez pas surpris de voir `int32` sur d'anciennes configurations.

On peut imposer le type avec le paramètre `dtype`, et mesurer la mémoire occupée avec `itemsize` (octets par élément) et `nbytes` (octets au total) :

```python
import numpy as np

a = np.zeros(1000, dtype=np.float64)
b = np.zeros(1000, dtype=np.float32)
print(a.itemsize, a.nbytes)
print(b.itemsize, b.nbytes)
print(np.ones(3, dtype=int))
```

```text
8 8000
4 4000
[1 1 1]
```

## Convertir un tableau : astype()

La méthode `astype()` renvoie une **copie** du tableau convertie dans un autre type :

```python
import numpy as np

prix = np.array([9.99, 14.5, 3.2])
print(prix.astype(int))

codes = np.array(["12", "7", "30"])
print(codes.dtype)
print(codes.astype(int) + 1)
```

```text
[ 9 14  3]
<U2
[13  8 31]
```

Deux remarques :

- la conversion en entier **tronque** la partie décimale (9.99 devient 9), elle n'arrondit pas ;
- un tableau de chaînes a un type texte (`<U2` : texte Unicode de 2 caractères au plus) ; il faut le convertir avant de calculer.

> Piège : un entier de taille fixe a des limites. Un `int8` ne va que de −128 à 127. Au-delà, la valeur « fait le tour » sans erreur. Choisissez un type assez grand, et en cas de doute gardez `int64` ou `float64`.

```python
import numpy as np

petits = np.array([100, 120], dtype=np.int8)
print(petits + 10)
```

```text
[ 110 -126]
```

## Changer la forme : reshape()

La méthode `reshape()` réorganise les mêmes éléments selon une nouvelle forme. Le nombre total d'éléments doit rester identique :

```python
import numpy as np

a = np.arange(12)
print(a.reshape(3, 4))
print(a.reshape(2, 6))
```

```text
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
[[ 0  1  2  3  4  5]
 [ 6  7  8  9 10 11]]
```

Les éléments sont rangés **ligne par ligne**. Une dimension peut valoir `-1` : NumPy la calcule alors pour vous.

```python
import numpy as np

a = np.arange(12)
print(a.reshape(4, -1).shape)
print(a.reshape(-1, 6).shape)
```

```text
(4, 3)
(2, 6)
```

Si la forme demandée est impossible, NumPy le signale :

```python
import numpy as np

np.arange(12).reshape(5, 2)
```

```text
Traceback (most recent call last):
  ...
ValueError: cannot reshape array of size 12 into shape (5,2)
```

## Aplatir un tableau

Pour revenir à une seule dimension, utilisez `ravel()` ou `flatten()`. La différence : `flatten()` renvoie toujours une copie, `ravel()` évite la copie quand c'est possible (nous reviendrons sur les copies au module 2).

```python
import numpy as np

m = np.array([[1, 2], [3, 4], [5, 6]])
print(m.ravel())
print(m.flatten())
print(m.T)
print(m.T.shape)
```

```text
[1 2 3 4 5 6]
[1 2 3 4 5 6]
[[1 3 5]
 [2 4 6]]
(2, 3)
```

L'attribut `T` donne la **transposée** : les lignes deviennent des colonnes. Il servira en algèbre linéaire.

## À retenir

- `ndim`, `shape`, `size` et `dtype` décrivent un tableau ; ce sont des attributs, sans parenthèses.
- Le `dtype` est commun à tous les éléments ; un mélange d'entiers et de décimaux donne `float64`.
- `astype()` convertit (la conversion en entier tronque) ; les petits types entiers peuvent déborder sans erreur.
- `reshape()` change la forme sans changer le nombre d'éléments ; `-1` laisse NumPy calculer une dimension.
- `ravel()` et `flatten()` aplatissent ; `T` transpose.

## Exercices

### Exercice 1 — Inspecter un tableau

Créez `np.zeros((4, 5))` et affichez son nombre de dimensions, sa forme, son nombre d'éléments, son type et la mémoire qu'il occupe.

```solution-python
import numpy as np

t = np.zeros((4, 5))
print(t.ndim, t.shape, t.size, t.dtype, t.nbytes)
```

```text
2 (4, 5) 20 float64 160
```

20 éléments `float64` de 8 octets chacun occupent 160 octets.

### Exercice 2 — Un calendrier

Créez les nombres de 1 à 28 et organisez-les en 4 semaines de 7 jours (une semaine par ligne).

```solution-python
import numpy as np

jours = np.arange(1, 29).reshape(4, 7)
print(jours)
```

```text
[[ 1  2  3  4  5  6  7]
 [ 8  9 10 11 12 13 14]
 [15 16 17 18 19 20 21]
 [22 23 24 25 26 27 28]]
```

### Exercice 3 — Des notes saisies en texte

Un formulaire renvoie les notes sous forme de texte : `["12.5", "8", "15.25"]`. Convertissez-les en décimaux, puis affichez leur moyenne.

```solution-python
import numpy as np

saisies = np.array(["12.5", "8", "15.25"])
notes = saisies.astype(float)
print(notes)
print(notes.mean())
```

```text
[12.5   8.   15.25]
11.916666666666666
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Indexation et découpage
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Accéder à un élément

Comme pour une liste, on accède à un élément d'un tableau à une dimension par son **indice**, en commençant à 0. Les indices négatifs partent de la fin :

```python
import numpy as np

temperatures = np.array([14, 17, 19, 16, 21, 23, 18])
print(temperatures[0])
print(temperatures[3])
print(temperatures[-1])
print(temperatures[-2])
```

```text
14
16
18
23
```

Un élément isolé extrait d'un tableau d'entiers est un entier NumPy (`np.int64`) : il s'utilise exactement comme un entier Python dans vos calculs et vos affichages.

Un indice hors limites provoque une erreur `IndexError` :

```python
import numpy as np

temperatures = np.array([14, 17, 19, 16, 21, 23, 18])
print(temperatures[7])
```

```text
Traceback (most recent call last):
  ...
IndexError: index 7 is out of bounds for axis 0 with size 7
```

## Découper : les tranches (slices)

Une **tranche** (*slice*) sélectionne une portion du tableau avec la syntaxe `debut:fin:pas`, la fin étant **exclue**, comme pour les listes :

```python
import numpy as np

a = np.arange(10)
print(a[2:5])
print(a[:3])
print(a[7:])
print(a[::2])
print(a[::-1])
```

```text
[2 3 4]
[0 1 2]
[7 8 9]
[0 2 4 6 8]
[9 8 7 6 5 4 3 2 1 0]
```

- `a[:3]` : les trois premiers éléments ;
- `a[7:]` : à partir de l'indice 7 ;
- `a[::2]` : un élément sur deux ;
- `a[::-1]` : le tableau à l'envers.

## Modifier des éléments

On peut modifier un élément, ou toute une tranche d'un coup. Si on affecte une seule valeur à une tranche, elle est recopiée dans chaque case :

```python
import numpy as np

a = np.zeros(8, dtype=int)
a[0] = 5
a[2:5] = 9
a[-2:] = [1, 2]
print(a)
```

```text
[5 0 9 9 9 0 1 2]
```

> Le type du tableau ne change pas lors d'une affectation. Si vous écrivez `a[0] = 3.7` dans un tableau d'entiers, la valeur est tronquée à 3.

## Les tableaux à deux dimensions

En 2D, on indique d'abord la **ligne**, puis la **colonne**, séparées par une virgule : `m[ligne, colonne]`.

```python
import numpy as np

# 3 élèves (lignes) x 4 évaluations (colonnes)
notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
print(notes[0, 0])
print(notes[1, 2])
print(notes[-1, -1])
```

```text
12
11
12
```

La notation `notes[1][2]` fonctionne aussi, mais elle crée un tableau intermédiaire : préférez `notes[1, 2]`, plus lisible et plus efficace.

## Extraire des lignes et des colonnes

Le symbole `:` seul signifie « tout le long de cet axe ». On obtient ainsi une ligne ou une colonne entière :

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
print("Élève 1 :", notes[0])
print("Élève 2 :", notes[1, :])
print("Évaluation 3 :", notes[:, 2])
```

```text
Élève 1 : [12 15  9 14]
Élève 2 : [18 14 11 16]
Évaluation 3 : [ 9 11 13]
```

`notes[0]` et `notes[0, :]` sont équivalents : si on ne précise pas la colonne, NumPy prend toutes les colonnes.

## Combiner les tranches

On peut découper selon les deux axes en même temps pour extraire un sous-tableau :

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
print(notes[:2, 1:3])
print(notes[:, -2:])
print(notes[::2, ::2])
```

```text
[[15  9]
 [14 11]]
[[ 9 14]
 [11 16]
 [13 12]]
[[12  9]
 [ 8 13]]
```

| Expression | Sélection |
|---|---|
| `m[i, j]` | l'élément ligne `i`, colonne `j` |
| `m[i]` ou `m[i, :]` | la ligne `i` entière |
| `m[:, j]` | la colonne `j` entière |
| `m[a:b, c:d]` | le sous-tableau lignes `a` à `b−1`, colonnes `c` à `d−1` |

## Modifier une colonne entière

Comme en 1D, on peut affecter une valeur à toute une sélection. Par exemple, l'évaluation 2 (colonne d'indice 1) a été annulée et vaut 10 pour tout le monde :

```python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
notes[:, 1] = 10
print(notes)
```

```text
[[12 10  9 14]
 [18 10 11 16]
 [ 8 10 13 12]]
```

## Au-delà de deux dimensions

Le principe se généralise : un tableau 3D s'indexe avec trois indices. Par exemple, des températures relevées sur 2 semaines, 7 jours, 3 moments de la journée forment un tableau de forme `(2, 7, 3)` ; `t[1, 0, 2]` désigne la semaine 2, le jour 1, le troisième relevé.

```python
import numpy as np

t = np.arange(42).reshape(2, 7, 3)
print(t.shape)
print(t[1, 0, 2])
print(t[0, :, 0])
```

```text
(2, 7, 3)
23
[ 0  3  6  9 12 15 18]
```

## À retenir

- Les indices commencent à 0 ; les indices négatifs partent de la fin.
- `debut:fin:pas` découpe une tranche, fin exclue ; `[::-1]` inverse.
- En 2D, on écrit `m[ligne, colonne]` ; `:` seul signifie « tout cet axe ».
- `m[:, j]` donne une colonne, `m[i]` une ligne, `m[a:b, c:d]` un sous-tableau.
- On peut affecter une valeur à une sélection entière ; le `dtype` du tableau ne change pas.

## Exercices

### Exercice 1 — Le week-end

Avec `temperatures = np.array([14, 17, 19, 16, 21, 23, 18])` (lundi à dimanche), affichez les températures du week-end, puis celles des jours de semaine.

```solution-python
import numpy as np

temperatures = np.array([14, 17, 19, 16, 21, 23, 18])
print("Week-end :", temperatures[-2:])
print("Semaine :", temperatures[:5])
```

```text
Week-end : [23 18]
Semaine : [14 17 19 16 21]
```

### Exercice 2 — Le coin d'une matrice

Créez `m = np.arange(1, 26).reshape(5, 5)`, puis affichez : la dernière colonne, le carré 2 × 2 en bas à droite, et la diagonale avec `np.diag(m)`.

```solution-python
import numpy as np

m = np.arange(1, 26).reshape(5, 5)
print(m[:, -1])
print(m[-2:, -2:])
print(np.diag(m))
```

```text
[ 5 10 15 20 25]
[[19 20]
 [24 25]]
[ 1  7 13 19 25]
```

### Exercice 3 — Correction d'une note

Dans le tableau `notes` de la leçon, l'élève 3 (indice 2) a obtenu 15 et non 13 à l'évaluation 3 (indice 2). Corrigez la note et affichez la ligne de cet élève.

```solution-python
import numpy as np

notes = np.array([[12, 15,  9, 14],
                  [18, 14, 11, 16],
                  [ 8, 10, 13, 12]])
notes[2, 2] = 15
print(notes[2])
```

```text
[ 8 10 15 12]
```
"""

M2_L2 = r"""
## Une surprise par rapport aux listes

Avec une liste Python, une tranche crée une **nouvelle liste** indépendante. Modifier la tranche ne change pas la liste d'origine :

```python
liste = [1, 2, 3, 4, 5]
morceau = liste[1:3]
morceau[0] = 99
print(liste)
```

```text
[1, 2, 3, 4, 5]
```

Avec NumPy, le comportement est différent :

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])
morceau = a[1:3]
morceau[0] = 99
print(a)
```

```text
[ 1 99  3  4  5]
```

Le tableau d'origine a été modifié ! C'est l'une des différences les plus importantes entre listes et tableaux.

## Les vues

Une tranche NumPy n'est pas une copie : c'est une **vue** (*view*), c'est-à-dire une nouvelle « fenêtre » sur les **mêmes données** en mémoire. Lire ou écrire dans la vue revient à lire ou écrire dans le tableau d'origine.

Pourquoi ce choix ? Pour la **performance** : un tableau peut contenir des millions de valeurs, et copier les données à chaque découpage coûterait du temps et de la mémoire. Une vue se crée instantanément, quelle que soit sa taille.

On peut vérifier si deux tableaux partagent leurs données avec `np.shares_memory()`, et l'attribut `base` indique le tableau dont une vue est issue :

```python
import numpy as np

a = np.arange(6)
v = a[2:]
print(np.shares_memory(a, v))
print(v.base is a)
```

```text
True
True
```

Les vues fonctionnent dans les deux sens : modifier l'original modifie aussi la vue.

```python
import numpy as np

a = np.arange(6)
v = a[::2]
a[0] = 100
print(v)
```

```text
[100   2   4]
```

## Faire une vraie copie : copy()

Quand vous voulez travailler sur une partie d'un tableau **sans toucher à l'original**, demandez explicitement une copie avec la méthode `copy()` :

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])
morceau = a[1:3].copy()
morceau[0] = 99
print(a)
print(morceau)
print(np.shares_memory(a, morceau))
```

```text
[1 2 3 4 5]
[99  3]
False
```

## Qu'est-ce qui crée une vue, qu'est-ce qui crée une copie ?

| Opération | Résultat |
|---|---|
| Tranche `a[1:4]`, `m[:, 0]`, `a[::2]` | vue |
| `reshape()` (dans les cas courants), `T`, `ravel()` (quand c'est possible) | vue |
| `a.copy()`, `flatten()`, `astype()` | copie |
| Indexation par masque ou par liste d'indices (leçon suivante) | copie |
| Résultat d'un calcul (`a + 1`, `a * 2`…) | nouveau tableau |

Exemple avec `reshape()` : la matrice obtenue partage les données du tableau de départ.

```python
import numpy as np

a = np.arange(6)
m = a.reshape(2, 3)
m[0, 0] = -1
print(a)
```

```text
[-1  1  2  3  4  5]
```

## L'affectation simple ne copie rien

Attention à un piège encore plus fréquent : écrire `b = a` ne crée ni vue ni copie. `b` est simplement un **second nom** pour le même objet, exactement comme avec les listes.

```python
import numpy as np

a = np.array([10, 20, 30])
b = a
b[0] = 0
print(a)
print(b is a)
```

```text
[ 0 20 30]
True
```

## Un cas concret : normaliser sans abîmer les données

Imaginez une fonction qui ramène des notes sur 20 à des notes sur 10. Si elle modifie son argument « en place », l'appelant perd ses données d'origine :

```python
import numpy as np

def sur_dix_en_place(notes):
    notes[:] = notes / 2      # écrit dans le tableau reçu

def sur_dix(notes):
    return notes / 2          # crée un nouveau tableau

notes = np.array([12.0, 16.0, 9.0])
resultat = sur_dix(notes)
print(notes, resultat)

sur_dix_en_place(notes)
print(notes)
```

```text
[12. 16.  9.] [6.  8.  4.5]
[6.  8.  4.5]
```

`notes[:] = ...` écrit dans les cases existantes : l'original est remplacé. `notes / 2` crée un nouveau tableau et laisse l'original intact.

> Bonne pratique : une fonction ne doit modifier son argument que si c'est son rôle explicite, et cela doit être indiqué dans sa documentation. Sinon, renvoyez un nouveau tableau.

## Les opérateurs « en place »

Les opérateurs `+=`, `-=`, `*=`… modifient le tableau **en place**, sans en créer un nouveau. Ils agissent donc aussi à travers les vues :

```python
import numpy as np

a = np.arange(5)
debut = a[:2]
debut += 10
print(a)
```

```text
[10 11  2  3  4]
```

Autre conséquence : `+=` conserve le type du tableau. Ajouter un décimal en place à un tableau d'entiers provoque une erreur, car le résultat ne peut pas être rangé dans des cases entières :

```python
import numpy as np

a = np.array([1, 2, 3])
a += 0.5
```

```text
Traceback (most recent call last):
  ...
numpy._core._exceptions._UFuncOutputCastingError: Cannot cast ufunc 'add' output from dtype('float64') to dtype('int64') with casting rule 'same_kind'
```

Écrivez dans ce cas `a = a + 0.5`, qui crée un nouveau tableau de décimaux.

## À retenir

- Une tranche NumPy est une **vue** : elle partage les données du tableau d'origine.
- Modifier une vue modifie l'original, et inversement.
- `copy()` crée une copie indépendante ; utilisez-la dès que vous voulez préserver l'original.
- `b = a` ne copie rien : ce sont deux noms pour le même tableau.
- `np.shares_memory(a, b)` permet de vérifier si deux tableaux partagent des données.

## Exercices

### Exercice 1 — Prévoir le résultat

Sans exécuter, prévoyez ce qu'affiche ce programme, puis vérifiez.

```python
import numpy as np

a = np.arange(1, 7)
b = a[3:]
c = a[3:].copy()
b[0] = 0
c[1] = 0
print(a)
```

```solution-python
import numpy as np

a = np.arange(1, 7)
b = a[3:]
c = a[3:].copy()
b[0] = 0
c[1] = 0
print(a)
```

```text
[1 2 3 0 5 6]
```

`b` est une vue : `b[0] = 0` modifie `a[3]`, qui valait 4. `c` est une copie : `c[1] = 0` ne touche pas `a`.

### Exercice 2 — Préserver une colonne

`mesures = np.array([[1.0, 2.0], [3.0, 4.0]])`. Extrayez la première colonne dans une variable `col`, multipliez `col` par 10 **sans** modifier `mesures`, et affichez les deux.

```solution-python
import numpy as np

mesures = np.array([[1.0, 2.0], [3.0, 4.0]])
col = mesures[:, 0].copy()
col *= 10
print(col)
print(mesures)
```

```text
[10. 30.]
[[1. 2.]
 [3. 4.]]
```

Sans `copy()`, l'opération en place `col *= 10` aurait modifié `mesures`.
"""

M2_L3 = r"""
## Sélectionner selon une condition

Jusqu'ici, nous avons sélectionné des éléments par leur **position**. Très souvent, on veut plutôt les sélectionner selon leur **valeur** : les notes au-dessus de 10, les températures négatives, les ventes supérieures à un objectif. NumPy offre pour cela l'**indexation booléenne**.

## Les comparaisons produisent des tableaux de booléens

Comparer un tableau à une valeur compare **chaque élément** et renvoie un tableau de `True`/`False` de même forme :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print(notes >= 10)
```

```text
[ True False  True False  True  True]
```

Ce tableau de booléens s'appelle un **masque** (*mask*).

## Filtrer avec un masque

Placé entre crochets, un masque ne garde que les éléments correspondant à `True` :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
reussite = notes >= 10
print(notes[reussite])
print(notes[notes < 10])
```

```text
[12 15 18 10]
[7 9]
```

On écrit souvent la condition directement entre crochets : `notes[notes < 10]` se lit « les notes telles que la note est inférieure à 10 ».

Un masque permet aussi de **compter** : `True` vaut 1 et `False` vaut 0 dans un calcul.

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print("Nombre de réussites :", (notes >= 10).sum())
print("Taux de réussite :", (notes >= 10).mean())
```

```text
Nombre de réussites : 4
Taux de réussite : 0.6666666666666666
```

## Combiner des conditions : &, | et ~

Pour combiner des conditions, on n'utilise **pas** `and`, `or` et `not`, mais les opérateurs `&` (et), `|` (ou) et `~` (non). Chaque condition doit être entourée de **parenthèses**, car ces opérateurs sont prioritaires sur les comparaisons.

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print(notes[(notes >= 10) & (notes < 15)])
print(notes[(notes < 8) | (notes > 16)])
print(notes[~(notes >= 10)])
```

```text
[12 10]
[ 7 18]
[7 9]
```

| Logique | Python (valeurs simples) | NumPy (tableaux) |
|---|---|---|
| et | `and` | `&` |
| ou | `or` | `\|` |
| non | `not` | `~` |

Utiliser `and` avec des tableaux provoque une erreur, car Python ne sait pas dire si un tableau entier est « vrai » ou « faux » :

```python
import numpy as np

notes = np.array([12, 7, 15])
print(notes[(notes > 8) and (notes < 14)])
```

```text
Traceback (most recent call last):
  ...
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

## Modifier selon une condition

Un masque sert aussi à **modifier** les éléments sélectionnés. Par exemple, plafonner les notes bonifiées à 20 :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10]) + 3
print(notes)
notes[notes > 20] = 20
print(notes)
```

```text
[15 10 18 12 21 13]
[15 10 18 12 20 13]
```

## Choisir entre deux valeurs : np.where()

`np.where(condition, si_vrai, si_faux)` construit un nouveau tableau en choisissant, pour chaque élément, l'une ou l'autre valeur :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print(np.where(notes >= 10, "admis", "ajourné"))
print(np.where(notes >= 10, notes, 0))
```

```text
['admis' 'ajourné' 'admis' 'ajourné' 'admis' 'admis']
[12  0 15  0 18 10]
```

Avec un seul argument, `np.where(condition)` renvoie les **indices** des éléments vrais (sous forme de tuple, un tableau par dimension) :

```python
import numpy as np

notes = np.array([12, 7, 15, 9, 18, 10])
print(np.where(notes < 10))
print(np.where(notes < 10)[0])
```

```text
(array([1, 3]),)
[1 3]
```

## Sélectionner par une liste d'indices (fancy indexing)

On peut aussi passer une **liste d'indices** entre crochets. NumPy renvoie les éléments correspondants, dans l'ordre demandé, avec répétitions possibles. On parle d'indexation avancée (*fancy indexing*) :

```python
import numpy as np

prenoms = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade"])
print(prenoms[[0, 2, 4]])
print(prenoms[[4, 0]])
print(prenoms[[1, 1, 1]])
```

```text
['Lina' 'Inès' 'Jade']
['Jade' 'Lina']
['Hugo' 'Hugo' 'Hugo']
```

En 2D, une liste d'indices sélectionne des lignes entières (ou des colonnes avec `m[:, liste]`) :

```python
import numpy as np

notes = np.array([[12, 15,  9],
                  [18, 14, 11],
                  [ 8, 10, 13]])
print(notes[[2, 0]])
print(notes[:, [0, 2]])
```

```text
[[ 8 10 13]
 [12 15  9]]
[[12  9]
 [18 11]
 [ 8 13]]
```

> Contrairement aux tranches, l'indexation booléenne et l'indexation par liste renvoient des **copies**. Modifier le résultat ne touche donc pas l'original ; en revanche, une affectation directe comme `notes[notes > 20] = 20` modifie bien le tableau.

## Filtrer un tableau grâce à un autre

C'est l'usage le plus puissant : un masque calculé sur un tableau sert à filtrer un autre tableau **de même longueur**.

```python
import numpy as np

prenoms = np.array(["Lina", "Hugo", "Inès", "Noah", "Jade"])
moyennes = np.array([13.5, 8.25, 16.0, 9.75, 11.0])
print(prenoms[moyennes >= 10])
print(prenoms[moyennes == moyennes.max()])
```

```text
['Lina' 'Inès' 'Jade']
['Inès']
```

## À retenir

- Comparer un tableau donne un **masque** de booléens de même forme.
- `a[masque]` ne garde que les éléments vrais ; `masque.sum()` les compte, `masque.mean()` donne la proportion.
- On combine les conditions avec `&`, `|`, `~`, chaque condition entre parenthèses — jamais `and`/`or`.
- `np.where(cond, x, y)` choisit élément par élément ; `np.where(cond)` donne les indices.
- Une liste d'indices sélectionne dans l'ordre voulu ; masques et listes d'indices renvoient des copies.

## Exercices

### Exercice 1 — Jours de gel

`temperatures = np.array([3, -2, 0, -5, 4, 1, -1])`. Affichez les températures négatives, leur nombre et les indices des jours concernés.

```solution-python
import numpy as np

temperatures = np.array([3, -2, 0, -5, 4, 1, -1])
gel = temperatures < 0
print(temperatures[gel])
print(gel.sum())
print(np.where(gel)[0])
```

```text
[-2 -5 -1]
3
[1 3 6]
```

### Exercice 2 — Mentions

Avec `moyennes = np.array([13.5, 8.25, 16.0, 9.75, 11.0])`, affichez les moyennes comprises entre 10 inclus et 14 exclu, puis un tableau où chaque moyenne est remplacée par `"B"` si elle vaut au moins 14 et par `"-"` sinon.

```solution-python
import numpy as np

moyennes = np.array([13.5, 8.25, 16.0, 9.75, 11.0])
print(moyennes[(moyennes >= 10) & (moyennes < 14)])
print(np.where(moyennes >= 14, "B", "-"))
```

```text
[13.5 11. ]
['-' '-' 'B' '-' '-']
```

### Exercice 3 — Valeurs aberrantes

Un capteur renvoie parfois `-999` quand il est en panne : `mesures = np.array([21.5, -999, 22.0, 21.8, -999, 22.4])`. Calculez la moyenne des seules mesures valides.

```solution-python
import numpy as np

mesures = np.array([21.5, -999, 22.0, 21.8, -999, 22.4])
valides = mesures[mesures != -999]
print(valides)
print(valides.mean())
```

```text
[21.5 22.  21.8 22.4]
21.924999999999997
```

Sans ce filtre, les deux valeurs `-999` fausseraient complètement la moyenne. L'affichage `21.924999999999997` au lieu de `21.925` vient de la représentation binaire des décimaux : nous verrons au module 3 comment arrondir avec `np.round`.
"""

# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
QUIZ_M1 = [
    ("single", "Qu'affiche ce programme ?", "import numpy as np\nprint(np.array([1, 2, 3]) * 2)",
     ["[1, 2, 3, 1, 2, 3]", "[2 4 6]", "[1 2 3 1 2 3]", "Une erreur"], [1],
     "Sur un tableau NumPy, * multiplie chaque élément : on obtient [2 4 6]. C'est sur une liste Python que * répète les éléments."),
    ("single", "Quelle est la forme (shape) de np.zeros((3, 4)) ?", None,
     ["(4, 3)", "12", "(3, 4)", "(3,)"], [2],
     "Le tuple passé à np.zeros est précisément la forme du tableau : 3 lignes et 4 colonnes, soit (3, 4)."),
    ("multiple", "Quelles affirmations sur un tableau NumPy sont vraies ?", None,
     ["Tous ses éléments ont le même type", "Il peut mélanger librement texte et nombres comme une liste",
      "Ses opérations arithmétiques s'appliquent élément par élément", "Sa taille totale est donnée par l'attribut size"],
     [0, 2, 3],
     "Un ndarray a un dtype unique, ses opérations sont vectorisées et size donne le nombre total d'éléments. Mélanger texte et nombres convertit tout en texte : ce n'est pas un mélange libre comme dans une liste."),
    ("single", "Quel est le dtype de np.array([1, 2.5, 3]) ?", None,
     ["int64", "float64", "object", "Une erreur : types mélangés"], [1],
     "NumPy choisit un type capable de représenter toutes les valeurs : la présence de 2.5 rend tout le tableau décimal (float64)."),
    ("single", "Que produit np.linspace(0, 10, 5) ?", None,
     ["[ 0.   2.5  5.   7.5 10. ]", "[0 2 4 6 8]", "[ 0.  2.  4.  6.  8. 10.]", "[0 5 10]"], [0],
     "linspace répartit 5 points régulièrement entre 0 et 10, bornes incluses : l'écart est de 10 / 4 = 2,5."),
    ("true_false", "np.arange(0, 5) contient la valeur 5.", None,
     ["Vrai", "Faux"], [1],
     "Comme range(), np.arange exclut la borne de fin : on obtient [0 1 2 3 4]."),
    ("single", "Que vaut np.array([9.99, 2.5]).astype(int) ?", None,
     ["[10  3]", "[10  2]", "[9 2]", "[9.99 2.5]"], [2],
     "La conversion d'un décimal en entier tronque la partie après la virgule, sans arrondir : 9.99 devient 9 et 2.5 devient 2."),
    ("single", "np.arange(12).reshape(3, -1) a pour forme :", None,
     ["(3, 4)", "(3, -1)", "(4, 3)", "Une erreur"], [0],
     "-1 demande à NumPy de calculer la dimension manquante : 12 éléments sur 3 lignes donnent 4 colonnes."),
    ("multiple", "Quelles instructions créent un tableau contenant exactement les valeurs 0, 1, 2, 3, 4 ?", None,
     ["np.arange(5)", "np.array(range(5))", "np.linspace(0, 4, 5)", "np.zeros(5)"], [0, 1, 2],
     "arange(5) et array(range(5)) donnent les entiers 0 à 4 ; linspace(0, 4, 5) donne les mêmes valeurs en décimaux (0., 1., …, 4.). zeros(5) ne contient que des zéros."),
    ("true_false", "Pour un tableau de forme (4, 6), len(a) vaut 24.", None,
     ["Vrai", "Faux"], [1],
     "len() renvoie la taille de la première dimension, ici 4. Le nombre total d'éléments (24) est donné par a.size."),
]

QUIZ_M2 = [
    ("single", "Avec a = np.arange(10), que vaut a[2:8:3] ?", None,
     ["[2 5]", "[2 5 8]", "[3 6]", "[2 3 4 5 6 7]"], [0],
     "La tranche part de 2, avance de 3 en 3 et s'arrête avant 8 : on obtient 2 et 5."),
    ("single", "Dans une matrice m, que désigne m[:, 1] ?", None,
     ["La deuxième ligne", "La deuxième colonne", "L'élément ligne 0, colonne 1", "La première colonne"], [1],
     ": signifie « toutes les lignes » et 1 est l'indice de colonne (les indices commencent à 0) : c'est la deuxième colonne."),
    ("single", "Qu'affiche ce programme ?", "import numpy as np\na = np.array([1, 2, 3, 4])\nb = a[:2]\nb[0] = 50\nprint(a)",
     ["[1 2 3 4]", "[50  2  3  4]", "[50  2]", "Une erreur"], [1],
     "Une tranche est une vue sur les mêmes données : modifier b[0] modifie a[0]. NumPy aligne l'affichage, d'où les espaces."),
    ("multiple", "Quelles opérations renvoient une copie indépendante de l'original ?", None,
     ["a.copy()", "a[1:3]", "a[a > 0]", "a[[0, 2]]"], [0, 2, 3],
     "copy(), l'indexation booléenne et l'indexation par liste d'indices créent des copies. Une tranche comme a[1:3] est une vue."),
    ("single", "Quelle écriture sélectionne les valeurs de a comprises entre 5 et 10 inclus ?", None,
     ["a[a >= 5 and a <= 10]", "a[(a >= 5) & (a <= 10)]", "a[a >= 5 & a <= 10]", "a[5:10]"], [1],
     "On combine les masques avec & et chaque comparaison doit être entre parenthèses, car & est prioritaire sur les comparaisons. and provoque une erreur sur un tableau ; a[5:10] sélectionne des positions, pas des valeurs."),
    ("single", "Que vaut np.where(np.array([3, 12, 8]) > 5, 1, 0) ?", None,
     ["[0 1 1]", "[1 0 0]", "(array([1, 2]),)", "[12 8]"], [0],
     "Pour chaque élément, where prend 1 si la condition est vraie et 0 sinon : 3 > 5 est faux, 12 et 8 sont supérieurs à 5."),
    ("true_false", "Après b = a (a étant un tableau NumPy), modifier b[0] modifie aussi a[0].", None,
     ["Vrai", "Faux"], [0],
     "b = a ne crée ni vue ni copie : a et b sont deux noms pour le même objet, donc toute modification est visible des deux côtés."),
    ("single", "Avec notes = np.array([12, 7, 15, 9]), que vaut (notes >= 10).sum() ?", None,
     ["34", "2", "27", "True"], [1],
     "Le masque vaut [True, False, True, False] ; dans une somme, True compte pour 1 : il y a 2 notes supérieures ou égales à 10."),
    ("single", "Avec p = np.array(['a', 'b', 'c', 'd']), que vaut p[[3, 0, 3]] ?", None,
     ["['d' 'a' 'd']", "['a' 'd']", "['d' 'a']", "Une erreur : indice répété"], [0],
     "L'indexation par liste renvoie les éléments dans l'ordre demandé, répétitions comprises : d, a, d."),
    ("true_false", "Pour un tableau 2D, m[1, 2] et m[1][2] désignent le même élément.", None,
     ["Vrai", "Faux"], [0],
     "Les deux désignent la ligne 1, colonne 2. m[1, 2] est cependant préférable : plus lisible, il évite de créer un tableau intermédiaire."),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir NumPy et le tableau ndarray",
        "description": "Comprendre l'intérêt de NumPy, créer des tableaux et maîtriser leur type et leur forme.",
        "status": "published",
        "lessons": [
            ("pourquoi-numpy", "Pourquoi NumPy ? Votre premier tableau",
             "Installer et importer NumPy, comparer listes et tableaux, découvrir la vectorisation.", M1_L1, 20),
            ("creer-des-tableaux", "Créer des tableaux",
             "np.array, zeros, ones, full, arange, linspace et eye.", M1_L2, 25),
            ("type-et-forme", "Type et forme d'un tableau",
             "ndim, shape, size, dtype, astype, reshape et aplatissement.", M1_L3, 25),
        ],
        "quiz": ("Quiz — Découvrir NumPy et le tableau ndarray", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Indexation et découpage",
        "description": "Accéder aux éléments, découper des tableaux, distinguer vues et copies, filtrer par condition.",
        "status": "published",
        "lessons": [
            ("indexation-et-tranches", "Indexation et tranches",
             "Indices, tranches debut:fin:pas, lignes et colonnes d'une matrice.", M2_L1, 25),
            ("vues-et-copies", "Vues et copies",
             "Pourquoi une tranche modifie l'original, et comment l'éviter avec copy().", M2_L2, 20),
            ("masques-et-indexation-avancee", "Masques et indexation avancée",
             "Filtrer par condition, combiner avec & | ~, np.where et listes d'indices.", M2_L3, 25),
        ],
        "quiz": ("Quiz — Indexation et découpage", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Calculs vectorisés et broadcasting",
        "description": "Calculer sans boucle, comprendre les règles du broadcasting et utiliser les fonctions courantes.",
        "status": "published",
        "lessons": [
            ("operations-vectorisees", "Opérations vectorisées et fonctions universelles",
             "Arithmétique élément par élément, ufuncs, arrondis, nan et inf.", _m35.M3_L1, 25),
            ("broadcasting", "Le broadcasting",
             "Combiner des tableaux de formes différentes : règles et exemples.", _m35.M3_L2, 25),
            ("trier-assembler-tableaux", "Trier, dédoublonner et assembler",
             "sort, argsort, unique, concatenate, vstack, hstack et clip.", _m35.M3_L3, 20),
        ],
        "quiz": ("Quiz — Calculs vectorisés et broadcasting", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Agrégations, axes et algèbre linéaire",
        "description": "Résumer des données, raisonner par axe et effectuer les calculs matriciels de base.",
        "status": "published",
        "lessons": [
            ("agregations", "Agrégations et statistiques",
             "sum, mean, median, std, argmax, cumsum et valeurs manquantes.", _m35.M4_L1, 20),
            ("calculer-selon-un-axe", "Calculer selon un axe",
             "axis=0, axis=1, keepdims et normalisation par ligne ou par colonne.", _m35.M4_L2, 25),
            ("algebre-lineaire", "Algèbre linéaire de base",
             "Produit matriciel @, transposée, systèmes linéaires, inverse et norme.", _m35.M4_L3, 25),
        ],
        "quiz": ("Quiz — Agrégations, axes et algèbre linéaire", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Aléatoire, performances et mini-projet",
        "description": "Générer des données aléatoires reproductibles, mesurer les gains de NumPy et analyser des notes.",
        "status": "published",
        "lessons": [
            ("nombres-aleatoires", "Nombres aléatoires reproductibles",
             "default_rng, graine, entiers, lois uniforme et normale, tirages et permutations.", _m35.M5_L1, 20),
            ("performances", "Performances : NumPy face aux listes",
             "Mesurer le temps, comprendre pourquoi NumPy est rapide, éviter les boucles.", _m35.M5_L2, 25),
            ("mini-projet-analyse-de-notes", "Mini-projet : analyser les notes d'une classe",
             "Moyennes pondérées, statistiques, mentions et classement avec NumPy.", _m35.M5_L3, 35),
        ],
        "quiz": ("Quiz — Aléatoire, performances et mini-projet", _m35.QUIZ_M5),
    },
]
