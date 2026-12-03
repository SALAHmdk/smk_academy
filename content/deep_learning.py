"""Contenu de la formation « Deep Learning » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content deep_learning`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (PyTorch 2.x, CPU),
```solution-python pour les corrections (affichées repliées). Chaque bloc est autonome : il importe
ce dont il a besoin, fixe la graine avec torch.manual_seed et s'exécute en quelques secondes sur CPU.
Les données sont générées (scikit-learn make_moons, make_classification, load_digits, séries synthétiques) :
aucun téléchargement n'est nécessaire.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("deep_learning_m3_m5", _Path(__file__).with_name("deep_learning_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "deep-learning",
    "title": "Deep Learning",
    "subtitle": "Réseaux de neurones avec PyTorch.",
    "description": (
        "Cette formation vous fait passer du machine learning classique aux réseaux de neurones, en écrivant "
        "vous-même chaque étape avec PyTorch : tenseurs, calcul automatique des gradients, couches, fonctions de "
        "perte, optimiseurs et boucle d'entraînement. Vous apprendrez ensuite à diagnostiquer et combattre le "
        "surapprentissage, puis à traiter des images avec des réseaux convolutifs et des séquences avec des LSTM. "
        "Tous les exemples sont exécutés sur un simple processeur, avec des données générées ou fournies par "
        "scikit-learn, et un mini-projet complet de reconnaissance de chiffres conclut le parcours."
    ),
    "category": "Data Science",
    "category_slug": "data-science",
    "topic": "Deep Learning",
    "cover_label": "DL",
    "level": "avance",
    "duration_minutes": 900,
    "objectives": [
        "Comprendre les réseaux de neurones : neurones, couches, activations, rétropropagation",
        "Entraîner un modèle avec PyTorch : tenseurs, autograd, pertes, optimiseurs, boucle train/eval, DataLoader",
        "Traiter images et séquences avec des réseaux convolutifs (CNN) et récurrents (RNN, LSTM)",
    ],
    "prerequisites": [
        "Machine Learning : jeu d'entraînement et de test, surapprentissage, métriques de classification",
        "Python et NumPy à l'aise (fonctions, classes, tableaux)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 34,
}

# ---------------------------------------------------------------------------
# Module 1 — Des neurones aux tenseurs
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que le deep learning ?

Le **deep learning** (apprentissage profond) est une branche du machine learning qui utilise des **réseaux de neurones artificiels** composés de plusieurs couches successives. Comme en machine learning classique, on part d'exemples (entrées et réponses attendues) et on ajuste automatiquement les paramètres d'un modèle pour qu'il prédise correctement.

La différence tient surtout à la façon de représenter les données :

| | Machine learning classique | Deep learning |
|---|---|---|
| Caractéristiques (*features*) | Souvent conçues à la main (moyennes, ratios, comptages…) | Apprises par le réseau, couche après couche |
| Données de prédilection | Tableaux de quelques dizaines de colonnes | Images, son, texte, séries temporelles |
| Volume de données | Fonctionne avec peu d'exemples | Brille surtout avec beaucoup d'exemples |
| Coût de calcul | Faible | Plus élevé (les GPU accélèrent beaucoup l'entraînement) |

> Le deep learning n'est pas toujours le meilleur choix. Sur des données tabulaires de taille modeste, une forêt aléatoire ou un modèle de *gradient boosting* est souvent aussi performant, plus rapide et plus simple à régler. Le deep learning prend l'avantage lorsque les données sont **brutes et structurées** (pixels voisins, mots qui se suivent).

## Le neurone artificiel

Un neurone artificiel reçoit plusieurs nombres en entrée x₁, …, xₙ et fait deux choses :

1. il calcule une **somme pondérée** : z = w₁·x₁ + … + wₙ·xₙ + b, où les wᵢ sont les **poids** (*weights*) et b le **biais** (*bias*) ;
2. il applique une **fonction d'activation** f : la sortie est a = f(z).

Les poids et le biais sont les **paramètres** du neurone : ce sont eux que l'entraînement va ajuster. Calculons un neurone à la main avec PyTorch, la bibliothèque utilisée dans toute la formation :

```python
import torch

x = torch.tensor([0.5, -1.0, 2.0])   # trois entrées
w = torch.tensor([0.8, 0.2, -0.5])   # un poids par entrée
b = torch.tensor(0.1)                # le biais

z = (w * x).sum() + b                # somme pondérée
a = torch.relu(z)                    # activation ReLU
print("z =", round(z.item(), 3))
print("a =", round(a.item(), 3))
```

```text
z = -0.7
a = 0.0
```

La somme pondérée vaut 0,4 − 0,2 − 1,0 + 0,1 = −0,7. La fonction ReLU remplace les valeurs négatives par 0 : le neurone reste « éteint ». La méthode `.item()` extrait la valeur d'un tenseur à un seul élément sous forme de nombre Python.

## Les fonctions d'activation

Les trois activations les plus courantes :

| Activation | Formule | Sorties | Usage typique |
|---|---|---|---|
| **ReLU** (*Rectified Linear Unit*) | max(0, z) | [0, +∞[ | Couches cachées (choix par défaut) |
| **Sigmoïde** | 1 / (1 + e⁻ᶻ) | ]0, 1[ | Probabilité d'une classe (sortie binaire) |
| **Tanh** | tanh(z) | ]−1, 1[ | Couches cachées, réseaux récurrents |

```python
import torch

z = torch.tensor([-2.0, -0.5, 0.0, 0.5, 2.0])
print("ReLU    :", torch.relu(z))
print("Sigmoïde:", torch.sigmoid(z).round(decimals=3))
print("Tanh    :", torch.tanh(z).round(decimals=3))
```

```text
ReLU    : tensor([0.0000, 0.0000, 0.0000, 0.5000, 2.0000])
Sigmoïde: tensor([0.1190, 0.3780, 0.5000, 0.6220, 0.8810])
Tanh    : tensor([-0.9640, -0.4620,  0.0000,  0.4620,  0.9640])
```

Remarquez que la sigmoïde de 0 vaut exactement 0,5 et que tanh est symétrique autour de 0.

## Pourquoi la non-linéarité est indispensable

Sans fonction d'activation, empiler des couches ne sert à rien : la composition de deux transformations linéaires reste une transformation linéaire. Le code suivant le vérifie en fusionnant deux couches en une seule matrice. Il utilise `nn.Linear`, une couche de neurones que vous étudierez en détail au module 2 :

```python
import torch
from torch import nn

torch.manual_seed(0)
couche1 = nn.Linear(3, 4)
couche2 = nn.Linear(4, 2)
x = torch.randn(5, 3)                       # 5 exemples, 3 entrées

sortie = couche2(couche1(x))                # deux couches sans activation

W = couche2.weight @ couche1.weight         # une seule matrice équivalente
b = couche2.weight @ couche1.bias + couche2.bias
sortie_fusionnee = x @ W.T + b

print(torch.allclose(sortie, sortie_fusionnee, atol=1e-6))
```

```text
True
```

Les deux calculs donnent le même résultat : deux couches linéaires équivalent à une seule. C'est l'activation non linéaire (ReLU, tanh…) placée entre les couches qui permet au réseau de représenter des frontières de décision courbes et des relations complexes.

## Des couches au réseau

Un **réseau de neurones** range ses neurones en **couches** :

- la **couche d'entrée** reçoit les données (un pixel, une mesure… par entrée) ;
- les **couches cachées** transforment progressivement la représentation ;
- la **couche de sortie** produit la prédiction (une valeur, ou un score par classe).

Chaque neurone d'une couche est relié à tous ceux de la couche précédente : on parle de couche **dense** ou **entièrement connectée**. Un réseau formé de telles couches s'appelle un **perceptron multicouche** (MLP, *Multi-Layer Perceptron*). On parle de réseau « profond » dès qu'il y a plusieurs couches cachées.

Un réseau 2 → 8 → 8 → 1 (deux entrées, deux couches cachées de 8 neurones, une sortie) compte 2 × 8 + 8 = 24 paramètres dans la première couche, 8 × 8 + 8 = 72 dans la deuxième et 8 + 1 = 9 dans la sortie, soit 105 au total. Les grands réseaux modernes en comptent des millions, voire des milliards.

## Comment un réseau apprend

L'entraînement répète inlassablement la même boucle :

1. **Propagation avant** (*forward pass*) : on calcule la prédiction à partir des entrées.
2. **Perte** (*loss*) : on mesure l'écart entre la prédiction et la bonne réponse.
3. **Rétropropagation** (*backpropagation*) : on calcule, pour chaque paramètre, le **gradient** de la perte, c'est-à-dire dans quel sens et à quel point la perte varie si l'on modifie ce paramètre.
4. **Mise à jour** : on déplace chaque paramètre d'un petit pas dans le sens qui fait baisser la perte. C'est la **descente de gradient**.

PyTorch automatise l'étape 3 grâce à son moteur **autograd** (leçon 3) et fournit des outils tout prêts pour les étapes 2 et 4 (module 2).

## Installer PyTorch

PyTorch s'installe avec pip. Pour une installation adaptée à votre système (CPU seul ou carte graphique NVIDIA), le site officiel pytorch.org propose un sélecteur qui génère la bonne commande. Une installation CPU suffit pour toute cette formation :

```bash
pip install torch
```

Vérifiez ensuite qu'un GPU est disponible ou non :

```python
import torch

print(torch.cuda.is_available())
```

```text
False
```

Sur une machine sans carte graphique compatible, la réponse est `False` et tous les calculs ont lieu sur le processeur (CPU). Les exemples de la formation ont été conçus pour s'exécuter en quelques secondes dans ces conditions.

> Les sorties numériques affichées dans la formation ont été obtenues sur CPU. Sur une autre machine ou une autre version de PyTorch, les derniers chiffres après la virgule peuvent légèrement différer : c'est normal pour des calculs en virgule flottante.

## À retenir

- Le deep learning utilise des réseaux de neurones à plusieurs couches qui apprennent eux-mêmes leurs représentations.
- Un neurone calcule une somme pondérée w·x + b, puis applique une activation (ReLU, sigmoïde, tanh).
- Sans activation non linéaire, plusieurs couches équivalent à une seule couche linéaire.
- Un MLP est un empilement de couches denses : entrée, couches cachées, sortie.
- Apprendre, c'est répéter : propagation avant, calcul de la perte, rétropropagation, mise à jour des paramètres.

## Exercices

### Exercice 1 — Un neurone à la main

Un neurone a pour poids `[1.5, -2.0]`, pour biais `0.5` et une activation sigmoïde. Calculez sa sortie pour l'entrée `[2.0, 1.0]`, d'abord sur papier pour z, puis avec PyTorch (arrondi à 3 décimales).

```solution-python
import torch

x = torch.tensor([2.0, 1.0])
w = torch.tensor([1.5, -2.0])
b = torch.tensor(0.5)

z = (w * x).sum() + b      # 3.0 - 2.0 + 0.5 = 1.5
print(round(z.item(), 3), round(torch.sigmoid(z).item(), 3))
```

```text
1.5 0.818
```

### Exercice 2 — Compter les paramètres

Combien de paramètres (poids et biais) compte un MLP 4 → 16 → 3 ? Vérifiez votre calcul en créant les couches avec `nn.Linear` et en additionnant `p.numel()` (nombre d'éléments) pour chaque paramètre.

```solution-python
import torch
from torch import nn

c1 = nn.Linear(4, 16)    # 4 * 16 poids + 16 biais = 80
c2 = nn.Linear(16, 3)    # 16 * 3 poids + 3 biais = 51
total = sum(p.numel() for c in (c1, c2) for p in c.parameters())
print(total)
```

```text
131
```

### Exercice 3 — Choisir une activation

Pour chaque situation, quelle activation de sortie choisiriez-vous : (a) prédire la probabilité qu'un e-mail soit indésirable ; (b) les couches cachées d'un MLP ; (c) prédire une température qui peut être négative ?

```solution-text
(a) Sigmoïde : elle renvoie une valeur entre 0 et 1, interprétable comme une probabilité.
(b) ReLU : simple, rapide, c'est le choix par défaut des couches cachées.
(c) Aucune activation (sortie linéaire) : la valeur doit pouvoir être négative et non bornée.
    Une ReLU interdirait les valeurs négatives, une sigmoïde ou tanh borneraient la sortie.
```
"""

M1_L2 = r"""
## Le tenseur, brique de base de PyTorch

Un **tenseur** est un tableau de nombres à plusieurs dimensions, très proche d'un tableau NumPy. Toutes les données d'un réseau sont des tenseurs : les entrées, les poids, les sorties, les gradients.

| Nombre de dimensions | Exemple | Forme typique |
|---|---|---|
| 0 (scalaire) | une perte | `()` |
| 1 (vecteur) | les mesures d'un patient | `(n_caracteristiques,)` |
| 2 (matrice) | un lot de lignes de tableau | `(n_exemples, n_caracteristiques)` |
| 3 | un lot de séquences | `(n_exemples, longueur, n_caracteristiques)` |
| 4 | un lot d'images | `(n_exemples, canaux, hauteur, largeur)` |

## Créer des tenseurs

```python
import torch

a = torch.tensor([[1, 2, 3], [4, 5, 6]])
print(a)
print(a.shape, a.dtype, a.ndim)

print(torch.zeros(2, 3))
print(torch.ones(3))
print(torch.arange(0, 10, 2))
print(torch.linspace(0, 1, 5))
```

```text
tensor([[1, 2, 3],
        [4, 5, 6]])
torch.Size([2, 3]) torch.int64 2
tensor([[0., 0., 0.],
        [0., 0., 0.]])
tensor([1., 1., 1.])
tensor([0, 2, 4, 6, 8])
tensor([0.0000, 0.2500, 0.5000, 0.7500, 1.0000])
```

Les valeurs entières donnent un tenseur `torch.int64` ; les décimaux donnent `torch.float32`, le type par défaut des réseaux de neurones. Pour des nombres aléatoires reproductibles, fixez d'abord la **graine** (*seed*) :

```python
import torch

torch.manual_seed(42)
print(torch.rand(2, 3))      # uniforme entre 0 et 1
torch.manual_seed(42)
print(torch.rand(2, 3))      # même graine : mêmes valeurs
print(torch.randn(3).shape)  # loi normale centrée réduite
```

```text
tensor([[0.8823, 0.9150, 0.3829],
        [0.9593, 0.3904, 0.6009]])
tensor([[0.8823, 0.9150, 0.3829],
        [0.9593, 0.3904, 0.6009]])
torch.Size([3])
```

> Fixer la graine avec `torch.manual_seed` rend vos expériences reproductibles : l'initialisation des poids et le mélange des données seront identiques d'une exécution à l'autre sur la même machine.

## Types de données

Le **dtype** (type de données) compte beaucoup : la plupart des couches attendent du `float32`, et les fonctions de perte de classification attendent des étiquettes entières `int64` (type appelé aussi `torch.long`).

```python
import torch

x = torch.tensor([1, 2, 3])
print(x.dtype)
y = x.float()                # conversion en float32
print(y.dtype, y)
z = torch.tensor([0.2, 0.9]).to(torch.int64)
print(z.dtype, z)            # la conversion tronque
```

```text
torch.int64
torch.float32 tensor([1., 2., 3.])
torch.int64 tensor([0, 0])
```

Mélanger les types provoque des erreurs classiques. Un produit matriciel entre un tenseur d'entiers et un tenseur de décimaux échoue :

```python
import torch

a = torch.tensor([[1, 2]])           # int64
b = torch.tensor([[0.5], [1.5]])     # float32
print(a @ b)
```

```text
RuntimeError: expected m1 and m2 to have the same dtype, but got: long int != float
```

## Forme : reshape, view, unsqueeze

Changer la forme d'un tenseur sans changer ses valeurs est une opération quotidienne :

```python
import torch

t = torch.arange(12)
print(t.reshape(3, 4))
print(t.reshape(2, -1).shape)    # -1 : dimension déduite automatiquement
print(t.view(4, 3).shape)        # view : comme reshape, sur un tenseur contigu

v = torch.tensor([1.0, 2.0, 3.0])
print(v.unsqueeze(0).shape)      # ajoute une dimension en tête
print(v.unsqueeze(1).shape)      # ajoute une dimension en position 1
print(torch.zeros(1, 3, 1).squeeze().shape)   # retire les dimensions de taille 1
```

```text
tensor([[ 0,  1,  2,  3],
        [ 4,  5,  6,  7],
        [ 8,  9, 10, 11]])
torch.Size([2, 6])
torch.Size([4, 3])
torch.Size([1, 3])
torch.Size([3, 1])
torch.Size([3])
```

`unsqueeze(0)` est très utile pour transformer **un** exemple en un **lot d'un seul exemple** : les couches de PyTorch attendent toujours une première dimension de lot (*batch*).

## Indexer et découper

L'indexation fonctionne comme en NumPy : `t[ligne, colonne]`, tranches `debut:fin`, masques booléens.

```python
import torch

t = torch.tensor([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print(t[0])          # première ligne
print(t[:, 1])       # deuxième colonne
print(t[1:, :2])     # sous-matrice
print(t[t > 45])     # masque booléen
```

```text
tensor([10, 20, 30])
tensor([20, 50, 80])
tensor([[40, 50],
        [70, 80]])
tensor([50, 60, 70, 80, 90])
```

## Calculs et broadcasting

Les opérations arithmétiques s'appliquent élément par élément. Le **broadcasting** étend automatiquement un tenseur de petite taille à la forme de l'autre, selon les mêmes règles que NumPy. Le produit matriciel s'écrit `@`.

```python
import torch

X = torch.tensor([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])   # 3 exemples, 2 colonnes
moyenne = X.mean(dim=0)                                 # moyenne de chaque colonne
ecart = X.std(dim=0)
print(moyenne, ecart)
X_norm = (X - moyenne) / ecart                          # broadcasting (3, 2) - (2,)
print(X_norm)

W = torch.tensor([[1.0], [-1.0]])                       # forme (2, 1)
print(X @ W)                                            # (3, 2) @ (2, 1) -> (3, 1)
```

```text
tensor([3., 4.]) tensor([2., 2.])
tensor([[-1., -1.],
        [ 0.,  0.],
        [ 1.,  1.]])
tensor([[-1.],
        [-1.],
        [-1.]])
```

L'argument `dim` indique la dimension que l'on « écrase » : `dim=0` agrège les lignes (un résultat par colonne), `dim=1` agrège les colonnes (un résultat par ligne). Vous retrouverez ce schéma partout, par exemple avec `argmax(dim=1)` pour obtenir la classe prédite de chaque exemple.

## Passer de NumPy à PyTorch et inversement

Vos données arrivent souvent de NumPy, pandas ou scikit-learn. Deux fonctions font le pont :

```python
import numpy as np
import torch

arr = np.array([1.0, 2.0, 3.0])
t = torch.from_numpy(arr)        # partage la mémoire avec arr
print(t.dtype)
arr[0] = 100.0
print(t)                         # le tenseur voit la modification

t2 = torch.tensor(arr, dtype=torch.float32)   # copie indépendante en float32
print(t2.dtype)
print(t2.numpy())                # retour vers NumPy
```

```text
torch.float64
tensor([100.,   2.,   3.], dtype=torch.float64)
torch.float32
[100.   2.   3.]
```

> Un tableau NumPy de décimaux est en `float64`. Convertissez-le en `float32` (avec `torch.tensor(..., dtype=torch.float32)` ou `.float()`) avant de le donner à un réseau, sinon vous obtiendrez une erreur de type.

## CPU et GPU : la notion de device

Chaque tenseur vit sur un **device** (périphérique de calcul) : `cpu` ou `cuda` (carte graphique NVIDIA). Les calculs exigent que tous les tenseurs concernés soient sur le même device. Le schéma standard, qui fonctionne avec ou sans GPU :

```python
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"
x = torch.ones(2, 2).to(device)
print(x.device.type)
```

```text
cpu
```

Sur une machine avec GPU, la sortie serait `cuda`. Vous écrirez le même code dans les deux cas : c'est la variable `device` qui change.

## À retenir

- Un tenseur est un tableau multidimensionnel ; sa `shape`, son `dtype` et son `device` doivent toujours être connus.
- Les réseaux travaillent en `float32` ; les étiquettes de classes en `int64`.
- `reshape`, `view`, `unsqueeze` et `squeeze` changent la forme sans changer les valeurs.
- Les opérations suivent les règles de NumPy : élément par élément, broadcasting, `@` pour le produit matriciel.
- `torch.from_numpy` partage la mémoire ; `torch.tensor` copie ; `.numpy()` revient vers NumPy.

## Exercices

### Exercice 1 — Un lot d'images

Créez un tenseur de zéros représentant un lot de 16 images en niveaux de gris de 8 × 8 pixels (un seul canal). Affichez sa forme, puis aplatissez-le en un tenseur de forme `(16, 64)`.

```solution-python
import torch

images = torch.zeros(16, 1, 8, 8)       # (lot, canaux, hauteur, largeur)
print(images.shape)
plat = images.reshape(16, -1)           # ou images.flatten(start_dim=1)
print(plat.shape)
```

```text
torch.Size([16, 1, 8, 8])
torch.Size([16, 64])
```

### Exercice 2 — Classe prédite

Un réseau a produit ces scores pour 3 exemples et 4 classes. Affichez la classe prédite (indice du score maximal) pour chaque exemple.

```python
import torch

scores = torch.tensor([[0.1, 2.0, -1.0, 0.5],
                       [1.5, 0.2, 0.3, 0.1],
                       [-0.3, 0.0, 0.2, 3.1]])
```

```solution-python
import torch

scores = torch.tensor([[0.1, 2.0, -1.0, 0.5],
                       [1.5, 0.2, 0.3, 0.1],
                       [-0.3, 0.0, 0.2, 3.1]])
print(scores.argmax(dim=1))     # un indice par ligne
```

```text
tensor([1, 0, 3])
```

### Exercice 3 — Standardiser des données NumPy

Convertissez le tableau NumPy `np.array([[170, 65], [180, 80], [160, 55]])` en tenseur `float32`, puis standardisez chaque colonne (moyenne 0, écart-type 1). Affichez la moyenne des colonnes du résultat, arrondie à 3 décimales.

```solution-python
import numpy as np
import torch

data = np.array([[170, 65], [180, 80], [160, 55]])
X = torch.tensor(data, dtype=torch.float32)
X_std = (X - X.mean(dim=0)) / X.std(dim=0)
print(X_std.mean(dim=0).round(decimals=3).abs())   # abs() évite l'affichage de -0.
```

```text
tensor([0., 0.])
```
"""

M1_L3 = r"""
## Le problème : calculer des gradients

Pour faire baisser la perte, il faut savoir comment elle varie quand on modifie chaque paramètre : c'est la **dérivée partielle** de la perte par rapport à ce paramètre. L'ensemble de ces dérivées forme le **gradient**. Calculer ces dérivées à la main pour des millions de paramètres serait impossible ; PyTorch le fait automatiquement grâce à **autograd**.

## requires_grad et backward

Lorsqu'un tenseur est créé avec `requires_grad=True`, PyTorch enregistre toutes les opérations effectuées à partir de lui dans un **graphe de calcul**. L'appel `.backward()` parcourt ce graphe à l'envers et dépose les dérivées dans l'attribut `.grad` des tenseurs concernés.

```python
import torch

x = torch.tensor(3.0, requires_grad=True)
y = x ** 2 + 2 * x + 1          # y = x² + 2x + 1
y.backward()                     # calcule dy/dx
print(y.item(), x.grad.item())   # dy/dx = 2x + 2 = 8 en x = 3
```

```text
16.0 8.0
```

Le résultat correspond à la dérivée calculée à la main : 2 × 3 + 2 = 8.

## Plusieurs paramètres

Autograd fonctionne avec autant de tenseurs que nécessaire. Voici la perte d'un neurone linéaire sur un exemple, et ses gradients par rapport au poids et au biais :

```python
import torch

w = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(0.5, requires_grad=True)
x, y_vrai = torch.tensor(1.5), torch.tensor(5.0)

y_pred = w * x + b                 # 3.5
perte = (y_pred - y_vrai) ** 2     # (3.5 - 5)² = 2.25
perte.backward()

print("perte :", perte.item())
print("dperte/dw :", w.grad.item())   # 2 * (y_pred - y_vrai) * x
print("dperte/db :", b.grad.item())   # 2 * (y_pred - y_vrai)
```

```text
perte : 2.25
dperte/dw : -4.5
dperte/db : -3.0
```

Les deux gradients sont négatifs : augmenter `w` ou `b` ferait **baisser** la perte. La descente de gradient va donc les augmenter.

> Seuls les tenseurs **feuilles** créés avec `requires_grad=True` (les paramètres) reçoivent un `.grad`. Les résultats intermédiaires comme `y_pred` participent au graphe mais ne conservent pas leur gradient par défaut.

## Piège n° 1 : les gradients s'accumulent

Chaque appel à `backward()` **ajoute** les nouveaux gradients à ceux déjà présents dans `.grad`. Ce comportement est voulu (il permet d'accumuler sur plusieurs calculs), mais il oblige à remettre les gradients à zéro avant chaque nouvelle étape :

```python
import torch

x = torch.tensor(3.0, requires_grad=True)
for i in range(3):
    y = x ** 2
    y.backward()
    print("appel", i + 1, ": x.grad =", x.grad.item())

x.grad.zero_()                   # remise à zéro (méthode en place, terminée par _)
(x ** 2).backward()
print("après zero_ :", x.grad.item())
```

```text
appel 1 : x.grad = 6.0
appel 2 : x.grad = 12.0
appel 3 : x.grad = 18.0
après zero_ : 6.0
```

Le gradient correct est 6, mais sans remise à zéro on obtient 12 puis 18. Dans une boucle d'entraînement, c'est le rôle de `optimizer.zero_grad()` que vous verrez au module 2.

## Piège n° 2 : modifier les paramètres sans enregistrer

La mise à jour des paramètres ne doit pas faire partie du graphe : on l'effectue dans un bloc `with torch.no_grad():`, qui suspend l'enregistrement. Le même bloc sert pour toutes les prédictions où l'on n'a pas besoin de gradients (évaluation, mise en production) : c'est plus rapide et plus économe en mémoire.

```python
import torch

w = torch.tensor(1.0, requires_grad=True)
y = w * 2
print(y.requires_grad)

with torch.no_grad():
    z = w * 2
print(z.requires_grad)

d = y.detach()                   # copie du tenseur, détachée du graphe
print(d.requires_grad)
```

```text
True
False
False
```

`detach()` est utile pour conserver une valeur (par exemple pour l'afficher ou la convertir en NumPy) sans garder tout le graphe en mémoire. Un tenseur qui exige un gradient ne peut d'ailleurs pas être converti directement avec `.numpy()` :

```python
import torch

w = torch.tensor([1.0, 2.0], requires_grad=True)
print(w.detach().numpy())
print(w.numpy())
```

```text
RuntimeError: Can't call numpy() on Tensor that requires grad. Use tensor.detach().numpy() instead.
```

## Une descente de gradient complète, à la main

Assemblons tout : nous allons retrouver la droite y = 3x + 2 à partir de 50 points bruités, en n'utilisant que des tenseurs et autograd. La perte est l'**erreur quadratique moyenne** (MSE, *Mean Squared Error*) et le **taux d'apprentissage** (*learning rate*) fixe la taille du pas.

```python
import torch

torch.manual_seed(0)
x = torch.linspace(-1, 1, 50)
y = 3 * x + 2 + 0.1 * torch.randn(50)        # données bruitées

w = torch.zeros(1, requires_grad=True)
b = torch.zeros(1, requires_grad=True)
lr = 0.1                                     # taux d'apprentissage

for etape in range(101):
    y_pred = w * x + b                       # 1. propagation avant
    perte = ((y_pred - y) ** 2).mean()       # 2. perte MSE
    perte.backward()                         # 3. rétropropagation
    with torch.no_grad():                    # 4. mise à jour
        w -= lr * w.grad
        b -= lr * b.grad
    w.grad.zero_()
    b.grad.zero_()
    if etape % 25 == 0:
        print(f"étape {etape:3d}  perte {perte.item():.4f}  w {w.item():.3f}  b {b.item():.3f}")
```

```text
étape   0  perte 7.2133  w 0.210  b 0.401
étape  25  perte 0.0987  w 2.562  b 1.999
étape  50  perte 0.0137  w 2.951  b 2.005
étape  75  perte 0.0114  w 3.016  b 2.005
étape 100  perte 0.0113  w 3.027  b 2.005
```

La perte chute rapidement et les paramètres s'approchent de 3 et 2 ; la perte ne descend pas à zéro à cause du bruit ajouté aux données. Les quatre étapes commentées dans la boucle sont exactement celles de tout entraînement de réseau : seuls le modèle, la perte et la règle de mise à jour vont se perfectionner.

## Le rôle du taux d'apprentissage

Le taux d'apprentissage est l'hyperparamètre le plus important. Trop petit, l'apprentissage est très lent ; trop grand, les paramètres oscillent et la perte explose :

```python
import torch

torch.manual_seed(0)
x = torch.linspace(-1, 1, 50)
y = 3 * x + 2 + 0.1 * torch.randn(50)

for lr in (0.01, 0.1, 1.5):
    w = torch.zeros(1, requires_grad=True)
    b = torch.zeros(1, requires_grad=True)
    for _ in range(50):
        perte = ((w * x + b - y) ** 2).mean()
        perte.backward()
        with torch.no_grad():
            w -= lr * w.grad
            b -= lr * b.grad
        w.grad.zero_()
        b.grad.zero_()
    print(f"lr={lr:<5} perte finale {perte.item():.4g}")
```

```text
lr=0.01  perte finale 2.175
lr=0.1   perte finale 0.01407
lr=1.5   perte finale 1.274e+30
```

Avec `lr=0.01`, la perte reste élevée après 50 étapes ; avec `lr=1.5`, chaque pas dépasse le minimum et la perte s'envole. En pratique, on essaie plusieurs valeurs (0,1 ; 0,01 ; 0,001…) et l'on observe la courbe de perte.

## À retenir

- `requires_grad=True` demande à PyTorch d'enregistrer les opérations dans un graphe de calcul.
- `perte.backward()` calcule les gradients et les dépose dans `.grad` des tenseurs feuilles.
- Les gradients **s'accumulent** : remettez-les à zéro à chaque étape.
- Mettez à jour les paramètres et faites vos prédictions d'évaluation dans `with torch.no_grad():`.
- Une étape d'entraînement : propagation avant, perte, `backward()`, mise à jour, remise à zéro.
- Le taux d'apprentissage règle la taille des pas : trop petit = lent, trop grand = divergence.

## Exercices

### Exercice 1 — Vérifier une dérivée

Avec autograd, calculez la dérivée de f(x) = x³ − 4x en x = 2. Le résultat attendu, d'après la formule 3x² − 4, est 8.

```solution-python
import torch

x = torch.tensor(2.0, requires_grad=True)
f = x ** 3 - 4 * x
f.backward()
print(x.grad.item())
```

```text
8.0
```

### Exercice 2 — Trouver un bug

Ce code devrait apprendre `w` proche de 2. Pourtant, si l'on affiche `w` à chaque tour, sa valeur oscille entre 0 et 4 environ sans jamais se stabiliser. Pourquoi ? Corrigez-le.

```python
import torch

x = torch.tensor([1.0, 2.0, 3.0])
y = 2 * x
w = torch.zeros(1, requires_grad=True)
for _ in range(20):
    perte = ((w * x - y) ** 2).mean()
    perte.backward()
    with torch.no_grad():
        w -= 0.05 * w.grad
print(round(w.item(), 3))
```

```solution-python
import torch

# Les gradients s'accumulaient d'une itération à l'autre : il manquait w.grad.zero_().
x = torch.tensor([1.0, 2.0, 3.0])
y = 2 * x
w = torch.zeros(1, requires_grad=True)
for _ in range(20):
    perte = ((w * x - y) ** 2).mean()
    perte.backward()
    with torch.no_grad():
        w -= 0.05 * w.grad
    w.grad.zero_()
print(round(w.item(), 3))
```

```text
2.0
```

### Exercice 3 — Régression à deux variables

Adaptez la descente de gradient de la leçon pour retrouver y = 2·x₁ − x₂ + 0,5 à partir de 100 exemples aléatoires (`torch.randn(100, 2)`). Utilisez un vecteur de poids `w` de forme `(2,)` et un taux d'apprentissage de 0,1 pendant 200 étapes. Affichez `w` et `b` arrondis à 2 décimales.

```solution-python
import torch

torch.manual_seed(1)
X = torch.randn(100, 2)
y = 2 * X[:, 0] - X[:, 1] + 0.5

w = torch.zeros(2, requires_grad=True)
b = torch.zeros(1, requires_grad=True)
for _ in range(200):
    perte = ((X @ w + b - y) ** 2).mean()
    perte.backward()
    with torch.no_grad():
        w -= 0.1 * w.grad
        b -= 0.1 * b.grad
    w.grad.zero_()
    b.grad.zero_()
print(w.detach().round(decimals=2), b.detach().round(decimals=2))
```

```text
tensor([ 2., -1.]) tensor([0.5000])
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Construire et entraîner un réseau
# ---------------------------------------------------------------------------
M2_L1 = r"""
## nn.Linear : une couche dense

Le sous-module `torch.nn` (souvent importé sous le nom `nn`) contient les briques des réseaux. La plus simple est `nn.Linear(n_entrees, n_sorties)` : une couche dense qui calcule `x @ W.T + b` pour tout un lot d'exemples à la fois.

```python
import torch
from torch import nn

torch.manual_seed(0)
couche = nn.Linear(3, 2)           # 3 entrées -> 2 neurones
print(couche.weight.shape)         # (n_sorties, n_entrees)
print(couche.bias.shape)

x = torch.randn(4, 3)              # un lot de 4 exemples
y = couche(x)
print(y.shape)                     # un résultat par exemple et par neurone
print(couche.weight.requires_grad)
```

```text
torch.Size([2, 3])
torch.Size([2])
torch.Size([4, 2])
True
```

Trois points importants :

- les poids sont initialisés **aléatoirement** (d'où l'intérêt de `torch.manual_seed`) ;
- ce sont des **paramètres** : ils ont `requires_grad=True` et autograd calculera leurs gradients ;
- la couche traite un **lot** (*batch*) : la première dimension est le nombre d'exemples, la seconde le nombre de caractéristiques.

## nn.Sequential : empiler des couches

Pour un réseau dont les couches s'enchaînent simplement, `nn.Sequential` est le plus direct. Les activations existent aussi sous forme de couches : `nn.ReLU()`, `nn.Sigmoid()`, `nn.Tanh()`.

```python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Sequential(
    nn.Linear(2, 16),
    nn.ReLU(),
    nn.Linear(16, 16),
    nn.ReLU(),
    nn.Linear(16, 1),
)
print(modele)

x = torch.randn(5, 2)
print(modele(x).shape)
```

```text
Sequential(
  (0): Linear(in_features=2, out_features=16, bias=True)
  (1): ReLU()
  (2): Linear(in_features=16, out_features=16, bias=True)
  (3): ReLU()
  (4): Linear(in_features=16, out_features=1, bias=True)
)
torch.Size([5, 1])
```

L'affichage de `print(modele)` résume l'architecture : c'est un bon réflexe pour vérifier ce que vous avez construit.

## Écrire son propre nn.Module

Pour les architectures plus riches (plusieurs entrées, branches, couches réutilisées), on écrit une classe qui hérite de `nn.Module`. On déclare les couches dans `__init__` et on décrit le calcul dans `forward` :

```python
import torch
from torch import nn

class MLP(nn.Module):
    def __init__(self, n_entrees, n_caches, n_sorties):
        super().__init__()                     # obligatoire
        self.couche1 = nn.Linear(n_entrees, n_caches)
        self.couche2 = nn.Linear(n_caches, n_caches)
        self.sortie = nn.Linear(n_caches, n_sorties)
        self.activation = nn.ReLU()

    def forward(self, x):
        x = self.activation(self.couche1(x))
        x = self.activation(self.couche2(x))
        return self.sortie(x)                  # pas d'activation : scores bruts

torch.manual_seed(0)
modele = MLP(4, 32, 3)
x = torch.randn(8, 4)
print(modele(x).shape)
```

```text
torch.Size([8, 3])
```

> Appelez toujours `modele(x)` et jamais `modele.forward(x)` : l'appel direct déclenche des mécanismes internes de PyTorch (les *hooks*) que `forward` seul contourne.

Toute couche affectée comme attribut (`self.couche1 = ...`) est **enregistrée** automatiquement : ses paramètres apparaîtront dans `modele.parameters()`, que l'optimiseur utilisera pour l'entraînement.

> Si vous rangez des couches dans une simple liste Python, PyTorch ne les voit pas. Utilisez `nn.ModuleList` (ou `nn.Sequential`) à la place.

## Inspecter les paramètres

```python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(4, 32), nn.ReLU(), nn.Linear(32, 3))

for nom, p in modele.named_parameters():
    print(f"{nom:10s} {str(tuple(p.shape)):10s} {p.numel()}")

total = sum(p.numel() for p in modele.parameters())
print("Total :", total)
```

```text
0.weight   (32, 4)    128
0.bias     (32,)      32
2.weight   (3, 32)    96
2.bias     (3,)       3
Total : 259
```

Les noms `0.weight`, `2.bias`… reprennent la position de la couche dans le `Sequential` (la position 1 est le `ReLU`, qui n'a pas de paramètre).

## La couche Flatten et les sorties d'un réseau

Pour donner une image à un MLP, il faut l'**aplatir** en un vecteur : `nn.Flatten()` transforme un lot de forme `(N, 1, 8, 8)` en `(N, 64)`.

La dernière couche dépend de la tâche :

| Tâche | Dernière couche | Ce que représente la sortie |
|---|---|---|
| Régression (une valeur) | `nn.Linear(n, 1)` | La valeur prédite |
| Classification binaire | `nn.Linear(n, 1)` | Un score brut (*logit*) ; la sigmoïde donne la probabilité |
| Classification à K classes | `nn.Linear(n, K)` | K scores bruts ; le *softmax* donne les probabilités |

```python
import torch
from torch import nn

torch.manual_seed(0)
classifieur = nn.Sequential(
    nn.Flatten(),             # (N, 1, 8, 8) -> (N, 64)
    nn.Linear(64, 32),
    nn.ReLU(),
    nn.Linear(32, 10),        # 10 classes : les chiffres 0 à 9
)
images = torch.rand(3, 1, 8, 8)
logits = classifieur(images)
print(logits.shape)
probas = torch.softmax(logits, dim=1)
print(probas.sum(dim=1))      # chaque ligne somme à 1
print(logits.argmax(dim=1).shape)
```

```text
torch.Size([3, 10])
tensor([1., 1., 1.], grad_fn=<SumBackward1>)
torch.Size([3])
```

Les **logits** sont les scores bruts, non bornés, produits par la dernière couche. Vous verrez à la leçon suivante pourquoi on laisse en général la fonction de perte appliquer elle-même la sigmoïde ou le softmax.

## L'initialisation des poids compte

Les poids de départ sont aléatoires pour une raison précise : si tous les neurones d'une couche commençaient avec les mêmes poids, ils calculeraient la même chose et recevraient les mêmes gradients ; ils resteraient identiques pour toujours. L'aléatoire **brise cette symétrie**.

```python
import torch
from torch import nn

couche = nn.Linear(3, 4)
nn.init.constant_(couche.weight, 0.5)     # mauvaise idée : tous les poids égaux
nn.init.zeros_(couche.bias)
x = torch.tensor([[1.0, 2.0, 3.0]])
print(couche(x))                          # les 4 neurones donnent la même sortie
```

```text
tensor([[3., 3., 3., 3.]], grad_fn=<AddmmBackward0>)
```

Les couches de PyTorch utilisent par défaut une initialisation aléatoire dont l'échelle dépend du nombre d'entrées, ce qui convient à la plupart des cas. Le module `nn.init` propose d'autres schémas (Xavier, Kaiming…) si besoin.

## À retenir

- `nn.Linear(n_in, n_out)` est une couche dense ; elle traite des lots de forme `(N, n_in)`.
- `nn.Sequential` empile des couches ; une sous-classe de `nn.Module` (avec `__init__` et `forward`) permet tout le reste.
- Appelez `modele(x)`, jamais `modele.forward(x)`.
- `modele.parameters()` regroupe tous les poids à entraîner ; comptez-les avec `p.numel()`.
- La dernière couche produit des **logits** : un par classe (ou un seul en binaire et en régression).
- L'initialisation aléatoire brise la symétrie entre neurones.

## Exercices

### Exercice 1 — Un MLP pour la régression

Construisez avec `nn.Sequential` un réseau 5 → 64 → 32 → 1 avec des activations ReLU. Affichez la forme de sa sortie pour un lot de 10 exemples aléatoires, puis son nombre total de paramètres.

```solution-python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Sequential(
    nn.Linear(5, 64), nn.ReLU(),
    nn.Linear(64, 32), nn.ReLU(),
    nn.Linear(32, 1),
)
print(modele(torch.randn(10, 5)).shape)
print(sum(p.numel() for p in modele.parameters()))   # 384 + 2080 + 33
```

```text
torch.Size([10, 1])
2497
```

### Exercice 2 — Une classe avec dropout optionnel

Écrivez une classe `Reseau(nn.Module)` dont le constructeur reçoit `n_entrees`, `n_classes` et `largeur` (64 par défaut) et qui contient une couche cachée ReLU. Vérifiez sur un lot de 4 exemples à 20 caractéristiques et 5 classes que la sortie a la forme `(4, 5)`.

```solution-python
import torch
from torch import nn

class Reseau(nn.Module):
    def __init__(self, n_entrees, n_classes, largeur=64):
        super().__init__()
        self.cachee = nn.Linear(n_entrees, largeur)
        self.sortie = nn.Linear(largeur, n_classes)

    def forward(self, x):
        return self.sortie(torch.relu(self.cachee(x)))

torch.manual_seed(0)
reseau = Reseau(20, 5)
print(reseau(torch.randn(4, 20)).shape)
```

```text
torch.Size([4, 5])
```

### Exercice 3 — Le piège de la liste Python

Ce modèle semble avoir trois couches, mais `parameters()` est vide. Expliquez et corrigez.

```python
import torch
from torch import nn

class Profond(nn.Module):
    def __init__(self):
        super().__init__()
        self.couches = [nn.Linear(8, 8) for _ in range(3)]

    def forward(self, x):
        for c in self.couches:
            x = torch.relu(c(x))
        return x

print(len(list(Profond().parameters())))
```

```text
0
```

```solution-python
import torch
from torch import nn

# Une liste Python n'est pas enregistrée par nn.Module : ses couches sont invisibles
# pour parameters(), donc pour l'optimiseur et pour la sauvegarde. nn.ModuleList les enregistre.
class Profond(nn.Module):
    def __init__(self):
        super().__init__()
        self.couches = nn.ModuleList([nn.Linear(8, 8) for _ in range(3)])

    def forward(self, x):
        for c in self.couches:
            x = torch.relu(c(x))
        return x

print(len(list(Profond().parameters())))   # 3 poids + 3 biais
```

```text
6
```
"""

M2_L2 = r"""
## La fonction de perte : ce que le réseau cherche à minimiser

La **fonction de perte** (*loss function*) transforme l'écart entre prédictions et bonnes réponses en un seul nombre. L'entraînement consiste à faire baisser ce nombre. Le choix de la perte dépend de la tâche :

| Tâche | Sortie du réseau | Cibles | Perte PyTorch |
|---|---|---|---|
| Régression | `(N, 1)` valeurs | `float32`, `(N, 1)` | `nn.MSELoss()` ou `nn.L1Loss()` |
| Classification binaire | `(N, 1)` logits | `float32` 0. ou 1., `(N, 1)` | `nn.BCEWithLogitsLoss()` |
| Classification à K classes | `(N, K)` logits | `int64` de 0 à K−1, `(N,)` | `nn.CrossEntropyLoss()` |

## Régression : MSE et MAE

L'**erreur quadratique moyenne** (MSE) pénalise fortement les grosses erreurs, car elles sont élevées au carré. L'**erreur absolue moyenne** (MAE, `nn.L1Loss`) est moins sensible aux valeurs aberrantes.

```python
import torch
from torch import nn

pred = torch.tensor([[2.5], [0.0], [2.0], [8.0]])
vrai = torch.tensor([[3.0], [-0.5], [2.0], [7.0]])

print("MSE :", nn.MSELoss()(pred, vrai).item())   # (0.25 + 0.25 + 0 + 1) / 4
print("MAE :", nn.L1Loss()(pred, vrai).item())    # (0.5 + 0.5 + 0 + 1) / 4
```

```text
MSE : 0.375
MAE : 0.5
```

> Les pertes sont des **objets** : on les crée une fois (`critere = nn.MSELoss()`), puis on les appelle comme des fonctions, avec la prédiction en premier et la cible en second.

## Classification binaire : BCEWithLogitsLoss

Pour deux classes, le réseau produit un seul logit par exemple. La **sigmoïde** le transforme en probabilité, et l'**entropie croisée binaire** (BCE, *Binary Cross-Entropy*) mesure l'écart avec la cible 0 ou 1. `nn.BCEWithLogitsLoss` fait les deux d'un coup, à partir des logits :

```python
import torch
from torch import nn

logits = torch.tensor([[2.0], [-1.0], [0.5]])
cibles = torch.tensor([[1.0], [0.0], [0.0]])

critere = nn.BCEWithLogitsLoss()
print(round(critere(logits, cibles).item(), 4))

# Le même calcul, décomposé :
p = torch.sigmoid(logits)
bce = -(cibles * torch.log(p) + (1 - cibles) * torch.log(1 - p)).mean()
print(round(bce.item(), 4))
```

```text
0.4714
0.4714
```

Pourquoi ne pas appliquer la sigmoïde soi-même puis `nn.BCELoss` ? Parce que la version « avec logits » est **numériquement plus stable** : pour des logits très grands, `sigmoid` arrondit à exactement 1 et `log(1 - p)` devient infini.

```python
import torch
from torch import nn

logit = torch.tensor([[40.0]])
cible = torch.tensor([[0.0]])            # le modèle se trompe lourdement

print(nn.BCELoss()(torch.sigmoid(logit), cible).item())
print(nn.BCEWithLogitsLoss()(logit, cible).item())
```

```text
100.0
40.0
```

`nn.BCELoss` plafonne la perte à 100 (une protection interne), alors que la vraie valeur, correctement calculée par `BCEWithLogitsLoss`, est 40. Avec des logits, la perte reste exacte et les gradients restent utiles.

## Plusieurs classes : CrossEntropyLoss

Pour K classes, le réseau produit K logits par exemple. Le **softmax** les transforme en probabilités positives qui somment à 1. `nn.CrossEntropyLoss` attend :

- les **logits** de forme `(N, K)`, **sans** softmax préalable ;
- les **indices de classes** de forme `(N,)`, en `int64`.

```python
import torch
from torch import nn

logits = torch.tensor([[2.0, 0.5, -1.0],
                       [0.1, 0.2, 3.0]])
cibles = torch.tensor([0, 2])                   # classe correcte de chaque exemple

print(torch.softmax(logits, dim=1).round(decimals=3))
perte = nn.CrossEntropyLoss()(logits, cibles)
print(round(perte.item(), 4))

# Équivalent : moyenne de -log(probabilité de la bonne classe)
p = torch.softmax(logits, dim=1)
print(round(-torch.log(p[[0, 1], cibles]).mean().item(), 4))
```

```text
tensor([[0.7860, 0.1750, 0.0390],
        [0.0490, 0.0540, 0.8960]])
0.1755
0.1755
```

La perte est faible car les deux exemples attribuent déjà une forte probabilité à la bonne classe. Si le réseau était sûr de lui **et** se trompait, la perte serait très élevée : l'entropie croisée punit sévèrement l'excès de confiance erroné.

Les deux erreurs les plus fréquentes avec cette perte :

```python
import torch
from torch import nn

logits = torch.tensor([[2.0, 0.5, -1.0]])
cibles = torch.tensor([0.0])           # float au lieu d'entiers
print(nn.CrossEntropyLoss()(logits, cibles))
```

```text
RuntimeError: expected target dtype to be Long or Byte, but got Float
```

Le message est explicite : pour des indices de classes, la perte attend des entiers (Long, c'est-à-dire `int64`). La correction est `torch.tensor([0])`. (PyTorch accepte aussi des cibles décimales, mais seulement sous forme de **probabilités** par classe, de forme `(N, K)` : ce n'est pas le cas ici.) La seconde erreur, appliquer `softmax` avant la perte, ne provoque aucun message : le calcul est simplement faussé et l'apprentissage ralentit. Retenez la règle : **logits en entrée de la perte**.

## L'optimiseur : appliquer la descente de gradient

Au module 1, vous avez écrit la mise à jour à la main (`w -= lr * w.grad`). Le sous-module `torch.optim` le fait pour tous les paramètres d'un modèle :

```python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Linear(1, 1)
optimiseur = torch.optim.SGD(modele.parameters(), lr=0.1)
critere = nn.MSELoss()

x = torch.linspace(-1, 1, 20).unsqueeze(1)     # forme (20, 1)
y = 3 * x + 2

for etape in range(60):
    optimiseur.zero_grad()          # remet les gradients à zéro
    perte = critere(modele(x), y)   # propagation avant + perte
    perte.backward()                # rétropropagation
    optimiseur.step()               # mise à jour des paramètres

print(round(modele.weight.item(), 3), round(modele.bias.item(), 3))
```

```text
2.97 2.0
```

Ces quatre lignes (`zero_grad`, perte, `backward`, `step`) forment le cœur de **toute** boucle d'entraînement PyTorch.

## SGD, momentum et Adam

| Optimiseur | Idée | Réglages usuels |
|---|---|---|
| `SGD` | Pas proportionnel au gradient (*Stochastic Gradient Descent*) | `lr` à chercher, souvent entre 0,1 et 0,001 |
| `SGD(momentum=0.9)` | Garde une « inertie » des pas précédents : accélère dans les vallées allongées | Très utilisé en vision |
| `Adam` | Adapte le pas de chaque paramètre selon l'historique de ses gradients | `lr=0.001` est un point de départ classique |
| `AdamW` | Adam avec une régularisation des poids mieux séparée (module 3) | Choix fréquent pour les grands modèles |

Comparons-les sur un même petit problème de classification :

```python
import torch
from torch import nn
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=400, n_features=10, random_state=0)
X = torch.tensor(X, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.float32).unsqueeze(1)

def entrainer(nom_optimiseur):
    torch.manual_seed(0)
    modele = nn.Sequential(nn.Linear(10, 32), nn.ReLU(), nn.Linear(32, 1))
    if nom_optimiseur == "SGD":
        opt = torch.optim.SGD(modele.parameters(), lr=0.01)
    elif nom_optimiseur == "SGD+momentum":
        opt = torch.optim.SGD(modele.parameters(), lr=0.01, momentum=0.9)
    else:
        opt = torch.optim.Adam(modele.parameters(), lr=0.01)
    critere = nn.BCEWithLogitsLoss()
    for _ in range(100):
        opt.zero_grad()
        perte = critere(modele(X), y)
        perte.backward()
        opt.step()
    return perte.item()

for nom in ("SGD", "SGD+momentum", "Adam"):
    print(f"{nom:13s} perte après 100 étapes : {entrainer(nom):.3f}")
```

```text
SGD           perte après 100 étapes : 0.599
SGD+momentum  perte après 100 étapes : 0.338
Adam          perte après 100 étapes : 0.196
```

Avec le même taux d'apprentissage et le même nombre d'étapes, le momentum et Adam progressent nettement plus vite que SGD seul. Ce classement n'est pas une loi universelle : chaque optimiseur a son taux d'apprentissage idéal. Mais **Adam avec `lr=0.001` à `0.01`** est un point de départ robuste lorsque vous découvrez un problème.

## Faire varier le taux d'apprentissage

Un **planificateur** (*scheduler*) modifie le taux d'apprentissage au fil de l'entraînement, par exemple pour faire de grands pas au début puis des pas plus fins. On appelle `scheduler.step()` une fois par époque, après `optimiseur.step()` :

```python
import torch
from torch import nn

modele = nn.Linear(2, 1)
opt = torch.optim.SGD(modele.parameters(), lr=0.1)
planif = torch.optim.lr_scheduler.StepLR(opt, step_size=2, gamma=0.5)   # divise par 2 toutes les 2 époques

for epoque in range(6):
    # ... entraînement d'une époque, avec opt.step() ...
    opt.step()
    planif.step()
    print(epoque, round(planif.get_last_lr()[0], 4))
```

```text
0 0.1
1 0.05
2 0.05
3 0.025
4 0.025
5 0.0125
```

## À retenir

- Régression : `MSELoss` (ou `L1Loss`) ; binaire : `BCEWithLogitsLoss` ; multi-classes : `CrossEntropyLoss`.
- Les pertes de classification attendent des **logits** : n'appliquez ni sigmoïde ni softmax avant.
- `CrossEntropyLoss` veut des cibles `int64` de forme `(N,)` ; `BCEWithLogitsLoss` des cibles `float32` de même forme que les logits.
- Le cœur de l'entraînement : `zero_grad()`, perte, `backward()`, `step()`.
- Adam est un bon point de départ ; le taux d'apprentissage reste l'hyperparamètre à régler en premier.

## Exercices

### Exercice 1 — Choisir la perte

Pour chaque problème, indiquez la perte, la taille de la dernière couche et le type des cibles : (a) prédire le prix d'un appartement ; (b) détecter une transaction frauduleuse ; (c) reconnaître l'une des 26 lettres de l'alphabet.

```solution-text
(a) Régression : nn.MSELoss (ou nn.L1Loss), dernière couche Linear(n, 1), cibles float32 de forme (N, 1).
(b) Binaire : nn.BCEWithLogitsLoss, dernière couche Linear(n, 1), cibles float32 valant 0. ou 1.
(c) 26 classes : nn.CrossEntropyLoss, dernière couche Linear(n, 26), cibles int64 de 0 à 25, forme (N,).
```

### Exercice 2 — Calculer une entropie croisée

Un réseau produit les logits `[1.0, 1.0, 1.0, 1.0]` pour un exemple dont la bonne classe est 2. Quelle est la perte ? Vérifiez que c'est log(4) en l'affichant avec 4 décimales.

```solution-python
import math
import torch
from torch import nn

logits = torch.tensor([[1.0, 1.0, 1.0, 1.0]])   # 4 classes équiprobables
perte = nn.CrossEntropyLoss()(logits, torch.tensor([2]))
print(round(perte.item(), 4), round(math.log(4), 4))
```

```text
1.3863 1.3863
```

Des logits égaux donnent une probabilité de 1/4 à chaque classe : la perte vaut −log(1/4) = log(4). C'est la perte d'un modèle qui « répond au hasard » ; un modèle qui apprend doit descendre nettement en dessous.

### Exercice 3 — Adam sur la régression

Reprenez l'exemple `nn.Linear(1, 1)` de la leçon (droite y = 3x + 2) mais avec `torch.optim.Adam` et `lr=0.1`, pendant 200 étapes. Affichez le poids et le biais arrondis à 2 décimales.

```solution-python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Linear(1, 1)
opt = torch.optim.Adam(modele.parameters(), lr=0.1)
critere = nn.MSELoss()
x = torch.linspace(-1, 1, 20).unsqueeze(1)
y = 3 * x + 2

for _ in range(200):
    opt.zero_grad()
    perte = critere(modele(x), y)
    perte.backward()
    opt.step()
print(round(modele.weight.item(), 2), round(modele.bias.item(), 2))
```

```text
3.0 2.0
```
"""

M2_L3 = r"""
## Le jeu de données : deux lunes entrelacées

Pour assembler tout ce que vous avez appris, nous allons entraîner un MLP sur `make_moons` de scikit-learn : deux nuages de points en forme de croissants imbriqués. Un modèle linéaire ne peut pas les séparer correctement ; un réseau avec des couches cachées, si.

```python
import torch
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_moons(n_samples=600, noise=0.25, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

scaler = StandardScaler().fit(X_train)          # statistiques du jeu d'entraînement uniquement
X_train = torch.tensor(scaler.transform(X_train), dtype=torch.float32)
X_test = torch.tensor(scaler.transform(X_test), dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
y_test = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

print(X_train.shape, y_train.shape, X_test.shape)
print("Proportion de la classe 1 :", y_train.mean().item())
```

```text
torch.Size([450, 2]) torch.Size([450, 1]) torch.Size([150, 2])
Proportion de la classe 1 : 0.5
```

Les règles de préparation sont celles du machine learning classique : on sépare entraînement et test **avant** tout, on ajuste la normalisation sur l'entraînement seul (sinon des informations du test « fuient » dans le modèle), et on convertit en `float32`. La normalisation est encore plus importante pour un réseau : des entrées d'échelles très différentes ralentissent fortement la descente de gradient.

## train() et eval() : deux modes

Un `nn.Module` a deux modes :

- `modele.train()` : mode entraînement (par défaut) ;
- `modele.eval()` : mode évaluation.

Certaines couches se comportent différemment selon le mode : le **dropout** (module 3) n'est actif qu'en entraînement, et la **normalisation par lot** (*batch normalization*) utilise ses statistiques de lot en entraînement mais ses moyennes mémorisées en évaluation. Même si votre modèle ne contient pas encore ces couches, prenez dès maintenant l'habitude de basculer de mode. Attention : `eval()` ne désactive **pas** le calcul des gradients ; pour cela, il faut `torch.no_grad()`.

| | `modele.eval()` | `torch.no_grad()` |
|---|---|---|
| Effet | Change le comportement de certaines couches | N'enregistre pas le graphe de calcul |
| But | Prédictions correctes | Économiser mémoire et temps |
| En évaluation | Oui | Oui |

## La boucle complète

Voici un programme complet et autonome. Il définit le modèle, une fonction d'évaluation et la boucle d'entraînement, puis affiche régulièrement la perte d'entraînement et la précision (*accuracy*, proportion de bonnes réponses) sur le test.

```python
import torch
from torch import nn
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1. Données
X, y = make_moons(n_samples=600, noise=0.25, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
scaler = StandardScaler().fit(X_train)
X_train = torch.tensor(scaler.transform(X_train), dtype=torch.float32)
X_test = torch.tensor(scaler.transform(X_test), dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
y_test = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

# 2. Modèle, perte, optimiseur
torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 16), nn.ReLU(), nn.Linear(16, 1))
critere = nn.BCEWithLogitsLoss()
optimiseur = torch.optim.Adam(modele.parameters(), lr=0.01)

def evaluer(modele, X, y):
    modele.eval()
    with torch.no_grad():
        logits = modele(X)
        perte = critere(logits, y).item()
        precision = ((logits > 0).float() == y).float().mean().item()
    return perte, precision

# 3. Boucle d'entraînement
for epoque in range(1, 201):
    modele.train()
    optimiseur.zero_grad()
    perte = critere(modele(X_train), y_train)
    perte.backward()
    optimiseur.step()
    if epoque % 40 == 0:
        perte_test, prec_test = evaluer(modele, X_test, y_test)
        print(f"époque {epoque:3d} | perte train {perte.item():.3f} | perte test {perte_test:.3f} | précision test {prec_test:.3f}")
```

```text
époque  40 | perte train 0.246 | perte test 0.364 | précision test 0.867
époque  80 | perte train 0.145 | perte test 0.236 | précision test 0.913
époque 120 | perte train 0.108 | perte test 0.229 | précision test 0.893
époque 160 | perte train 0.100 | perte test 0.247 | précision test 0.887
époque 200 | perte train 0.095 | perte test 0.265 | précision test 0.887
```

La précision de test atteint environ 0,9 dès l'époque 80. Remarquez aussi qu'après l'époque 120 la perte de test remonte légèrement, alors que la perte d'entraînement continue de baisser : c'est un premier signe de **surapprentissage**, que vous apprendrez à détecter et à combattre au module 3.

Une **époque** (*epoch*) correspond à un passage complet sur les données d'entraînement. Ici, chaque époque est une seule étape de gradient calculée sur les 450 exemples d'un coup ; au module 3, vous découperez les données en **mini-lots** avec un `DataLoader`.

Quelques détails qui comptent :

- `logits > 0` équivaut à `sigmoid(logits) > 0.5` : inutile de calculer la sigmoïde pour décider de la classe ;
- `evaluer` passe en mode `eval()` et la boucle repasse en mode `train()` au début de chaque époque ;
- on ne suit pas seulement la perte d'entraînement : les mesures sur des données **non vues** indiquent si le modèle généralise.

## Comparer avec un modèle linéaire

Pour mesurer l'apport des couches cachées, entraînons de la même façon un modèle sans couche cachée (une régression logistique) :

```python
import torch
from torch import nn
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_moons(n_samples=600, noise=0.25, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
scaler = StandardScaler().fit(X_train)
X_train = torch.tensor(scaler.transform(X_train), dtype=torch.float32)
X_test = torch.tensor(scaler.transform(X_test), dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
y_test = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

def entrainer(modele, epoques=200):
    critere = nn.BCEWithLogitsLoss()
    opt = torch.optim.Adam(modele.parameters(), lr=0.01)
    for _ in range(epoques):
        modele.train()
        opt.zero_grad()
        critere(modele(X_train), y_train).backward()
        opt.step()
    modele.eval()
    with torch.no_grad():
        return ((modele(X_test) > 0).float() == y_test).float().mean().item()

torch.manual_seed(0)
lineaire = nn.Linear(2, 1)
torch.manual_seed(0)
mlp = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 16), nn.ReLU(), nn.Linear(16, 1))
print(f"Modèle linéaire : {entrainer(lineaire):.3f}")
print(f"MLP             : {entrainer(mlp):.3f}")
```

```text
Modèle linéaire : 0.827
MLP             : 0.887
```

Le modèle linéaire trace une frontière droite et plafonne ; le MLP apprend une frontière courbe qui épouse les deux croissants. C'est exactement l'effet des activations non linéaires vu au module 1.

## Prédire sur de nouveaux points

Une fois le modèle entraîné, la prédiction se fait en mode évaluation, sans gradient, avec la **même** normalisation que pendant l'entraînement :

```python
import torch
from torch import nn
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler

X, y = make_moons(n_samples=600, noise=0.25, random_state=0)
scaler = StandardScaler().fit(X)
X_t = torch.tensor(scaler.transform(X), dtype=torch.float32)
y_t = torch.tensor(y, dtype=torch.float32).unsqueeze(1)

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 16), nn.ReLU(), nn.Linear(16, 1))
opt = torch.optim.Adam(modele.parameters(), lr=0.01)
critere = nn.BCEWithLogitsLoss()
for _ in range(200):
    opt.zero_grad()
    critere(modele(X_t), y_t).backward()
    opt.step()

nouveaux = [[0.0, 1.0], [1.0, -0.5], [0.5, 0.25]]    # coordonnées brutes
x_new = torch.tensor(scaler.transform(nouveaux), dtype=torch.float32)
modele.eval()
with torch.no_grad():
    probas = torch.sigmoid(modele(x_new)).squeeze(1)
for point, p in zip(nouveaux, probas):
    print(point, "-> P(classe 1) =", round(p.item(), 3))
```

```text
[0.0, 1.0] -> P(classe 1) = 0.009
[1.0, -0.5] -> P(classe 1) = 0.994
[0.5, 0.25] -> P(classe 1) = 0.513
```

Le point `[0.0, 1.0]` se trouve sur le croissant supérieur (classe 0), le point `[1.0, -0.5]` sur le croissant inférieur (classe 1). Le point `[0.5, 0.25]` est dans la zone où les deux croissants s'imbriquent : le modèle y est moins catégorique.

> Erreur fréquente : oublier d'appliquer le `scaler` aux nouvelles données. Le modèle a appris sur des données normalisées ; lui donner des valeurs brutes produit des prédictions fausses, sans aucun message d'erreur.

## Le schéma à retenir

```text
for epoque in range(n_epoques):
    modele.train()
    for xb, yb in donnees_entrainement:     # un seul lot ici, plusieurs au module 3
        optimiseur.zero_grad()
        perte = critere(modele(xb), yb)
        perte.backward()
        optimiseur.step()

    modele.eval()
    with torch.no_grad():
        ...                                 # mesures sur la validation
```

Ce squelette (un schéma, non exécutable seul) est celui de presque tous les programmes d'entraînement PyTorch, du petit MLP aux très grands modèles.

## À retenir

- Préparez les données comme en machine learning classique : séparation, normalisation ajustée sur l'entraînement, `float32`.
- Une époque = un passage complet sur l'entraînement.
- `modele.train()` avant d'entraîner, `modele.eval()` + `torch.no_grad()` pour évaluer et prédire.
- Suivez la perte d'entraînement **et** une mesure sur des données non vues.
- En binaire, `logits > 0` donne la classe et `torch.sigmoid(logits)` la probabilité.
- Appliquez exactement la même préparation aux nouvelles données.

## Exercices

### Exercice 1 — Trois classes

Avec `make_blobs(n_samples=300, centers=3, random_state=0)`, entraînez un MLP 2 → 16 → 3 (ReLU) avec `CrossEntropyLoss` et Adam (`lr=0.01`) pendant 100 époques sur tout le jeu. Affichez la précision d'entraînement. Attention au type des cibles.

```solution-python
import torch
from torch import nn
from sklearn.datasets import make_blobs

X, y = make_blobs(n_samples=300, centers=3, random_state=0)
X = torch.tensor(X, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.int64)          # entiers pour CrossEntropyLoss

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 3))
opt = torch.optim.Adam(modele.parameters(), lr=0.01)
critere = nn.CrossEntropyLoss()
for _ in range(100):
    opt.zero_grad()
    critere(modele(X), y).backward()
    opt.step()

modele.eval()
with torch.no_grad():
    precision = (modele(X).argmax(dim=1) == y).float().mean().item()
print(f"précision : {precision:.3f}")
```

```text
précision : 0.933
```

### Exercice 2 — Repérer les erreurs

Ce fragment, destiné à une classification binaire avec un seul logit de sortie, contient quatre erreurs. Lesquelles ?

```text
for epoque in range(100):
    perte = critere(modele(X_train), y_train)
    perte.backward()
    optimiseur.step()

modele.train()
logits = modele(X_test)
probas = torch.softmax(logits, dim=1)
```

```solution-text
1. optimiseur.zero_grad() manque dans la boucle : les gradients s'accumulent d'une époque à l'autre.
2. Pour évaluer, il faut modele.eval() et non modele.train().
3. La prédiction n'est pas dans un bloc with torch.no_grad() : le graphe est enregistré pour rien.
4. Avec un seul logit, softmax sur dim=1 renvoie toujours 1.0 ; la probabilité s'obtient
   avec torch.sigmoid(logits).
```

### Exercice 3 — Mesurer l'effet de la normalisation

Reprenez la boucle de la leçon sur `make_moons`, mais multipliez la première colonne des données par 100 et **ne normalisez pas**. Entraînez 100 époques et comparez la précision de test avec celle de la version normalisée.

```solution-python
import torch
from torch import nn
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_moons(n_samples=600, noise=0.25, random_state=0)
X[:, 0] *= 100                                   # une colonne à une tout autre échelle
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_te = torch.tensor(y_te, dtype=torch.float32).unsqueeze(1)

def precision_test(X_tr, X_te):
    X_tr = torch.tensor(X_tr, dtype=torch.float32)
    X_te = torch.tensor(X_te, dtype=torch.float32)
    torch.manual_seed(0)
    modele = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 16), nn.ReLU(), nn.Linear(16, 1))
    opt = torch.optim.Adam(modele.parameters(), lr=0.01)
    critere = nn.BCEWithLogitsLoss()
    for _ in range(100):
        opt.zero_grad()
        critere(modele(X_tr), y_tr).backward()
        opt.step()
    modele.eval()
    with torch.no_grad():
        return ((modele(X_te) > 0).float() == y_te).float().mean().item()

scaler = StandardScaler().fit(X_tr)
print(f"sans normalisation : {precision_test(X_tr, X_te):.3f}")
print(f"avec normalisation : {precision_test(scaler.transform(X_tr), scaler.transform(X_te)):.3f}")
```

```text
sans normalisation : 0.700
avec normalisation : 0.913
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Que calcule un neurone artificiel avant d'appliquer sa fonction d'activation ?", None,
     ["Le maximum de ses entrées", "Le produit de toutes ses entrées", "Une somme pondérée de ses entrées, plus un biais", "La moyenne de ses poids"], [2],
     "Un neurone calcule z = w₁·x₁ + … + wₙ·xₙ + b, puis applique l'activation : a = f(z). Les poids et le biais sont les paramètres appris."),
    ("single", "Que vaut torch.relu(torch.tensor(-3.0)) ?", None,
     ["0.0", "-3.0", "3.0", "Une erreur"], [0],
     "ReLU calcule max(0, z) : toute valeur négative est remplacée par 0, les valeurs positives sont conservées."),
    ("true_false", "Empiler plusieurs couches nn.Linear sans activation entre elles permet de modéliser des relations non linéaires.", None,
     ["Vrai", "Faux"], [1],
     "La composition de transformations linéaires est encore linéaire : deux couches sans activation équivalent à une seule couche. Ce sont les activations non linéaires qui donnent sa puissance au réseau."),
    ("single", "Quelle forme a le tenseur obtenu ?", "x = torch.zeros(32, 1, 28, 28)\ny = x.reshape(32, -1)",
     ["(32, 28)", "(32, 1, 784)", "(1, 784)", "(32, 784)"], [3],
     "-1 laisse PyTorch déduire la dimension manquante : 1 × 28 × 28 = 784 éléments par exemple, d'où la forme (32, 784)."),
    ("multiple", "Quelles affirmations sur les types (dtype) sont exactes ?", None,
     ["torch.tensor([1.5, 2.0]) est en float32", "Les étiquettes de CrossEntropyLoss doivent être en int64",
      "torch.from_numpy sur un tableau NumPy de décimaux donne du float32", "Multiplier matriciellement un int64 par un float32 fonctionne sans conversion"], [0, 1],
     "Les décimaux Python donnent du float32 et les classes attendues par CrossEntropyLoss sont des int64. NumPy produit du float64, que from_numpy conserve ; et le produit matriciel exige deux tenseurs de même type."),
    ("single", "Qu'affiche ce code ?", "x = torch.tensor(2.0, requires_grad=True)\ny = x ** 3\ny.backward()\nprint(x.grad.item())",
     ["8.0", "6.0", "12.0", "3.0"], [2],
     "La dérivée de x³ est 3x². En x = 2, elle vaut 3 × 4 = 12. backward() dépose ce gradient dans x.grad."),
    ("single", "Pourquoi faut-il remettre les gradients à zéro à chaque étape d'entraînement ?", None,
     ["Parce que backward() efface les poids", "Parce que backward() ajoute les nouveaux gradients à ceux déjà présents dans .grad", "Pour libérer la mémoire du GPU", "Ce n'est pas nécessaire avec PyTorch"], [1],
     "Les gradients s'accumulent dans .grad. Sans remise à zéro (grad.zero_() ou optimizer.zero_grad()), chaque étape utiliserait la somme des gradients de toutes les étapes précédentes."),
    ("multiple", "À quoi sert le bloc with torch.no_grad() ?", None,
     ["Mettre à jour les paramètres sans que l'opération soit enregistrée dans le graphe",
      "Faire des prédictions d'évaluation plus rapides et moins gourmandes en mémoire",
      "Désactiver le dropout", "Remettre les gradients à zéro"], [0, 1],
     "no_grad suspend l'enregistrement du graphe de calcul : on l'utilise pour la mise à jour manuelle des paramètres et pour l'évaluation. Le dropout dépend du mode eval(), et la remise à zéro se fait avec zero_grad()."),
    ("single", "Lors d'une descente de gradient, la perte augmente à chaque étape jusqu'à des valeurs énormes. Quelle est la cause la plus probable ?", None,
     ["Un taux d'apprentissage trop grand", "Un taux d'apprentissage trop petit", "Trop peu de données", "Une graine aléatoire mal choisie"], [0],
     "Avec un pas trop grand, chaque mise à jour dépasse le minimum et s'en éloigne davantage : la perte diverge. Un pas trop petit rendrait au contraire l'apprentissage lent mais stable."),
    ("single", "Que permet torch.manual_seed(0) ?", None,
     ["Accélérer les calculs", "Initialiser tous les poids à 0", "Obtenir les mêmes nombres aléatoires (initialisation, mélange) à chaque exécution", "Choisir automatiquement le GPU"], [2],
     "La graine fixe la séquence de nombres aléatoires : l'initialisation des poids et le mélange des données deviennent reproductibles sur une même machine."),
]

QUIZ_M2 = [
    ("single", "Quelle est la forme de couche.weight pour couche = nn.Linear(10, 3) ?", None,
     ["(10, 3)", "(3,)", "(3, 10)", "(10,)"], [2],
     "PyTorch range les poids sous la forme (n_sorties, n_entrées) : (3, 10). La couche calcule x @ W.T + b, et le biais a la forme (3,)."),
    ("single", "Dans une sous-classe de nn.Module, où décrit-on le calcul effectué par le réseau ?", None,
     ["Dans la méthode forward", "Dans __init__", "Dans la méthode backward", "Dans parameters()"], [0],
     "__init__ déclare les couches, forward décrit comment les données les traversent. backward est fourni automatiquement par autograd."),
    ("true_false", "Des couches rangées dans une simple liste Python (self.couches = [...]) sont bien prises en compte par modele.parameters().", None,
     ["Vrai", "Faux"], [1],
     "nn.Module n'enregistre que les attributs qui sont des modules (ou des nn.ModuleList / nn.Sequential). Une liste Python ordinaire est invisible : ses poids ne seraient ni entraînés ni sauvegardés."),
    ("single", "Un réseau classe des images en 5 catégories. Quelle combinaison est correcte ?", None,
     ["Dernière couche Linear(n, 5) suivie d'un softmax, puis CrossEntropyLoss", "Dernière couche Linear(n, 1), puis BCEWithLogitsLoss", "Dernière couche Linear(n, 5), puis MSELoss avec des cibles int64", "Dernière couche Linear(n, 5) sans activation, puis CrossEntropyLoss avec des cibles int64"], [3],
     "CrossEntropyLoss attend directement les logits (elle applique elle-même log-softmax) et des indices de classes en int64. Un softmax préalable fausserait le calcul."),
    ("single", "Que vaut nn.MSELoss() pour pred = [1., 3.] et cible = [2., 5.] ?", None,
     ["1.5", "2.5", "5.0", "3.0"], [1],
     "Les erreurs sont −1 et −2 ; leurs carrés 1 et 4 ; la moyenne vaut (1 + 4) / 2 = 2,5."),
    ("multiple", "Quelles sont les raisons de préférer BCEWithLogitsLoss à sigmoid + BCELoss ?", None,
     ["Elle est numériquement plus stable pour les logits extrêmes", "Elle prend directement les logits en entrée",
      "Elle fonctionne avec des cibles entières de 0 à K−1", "Elle n'a pas besoin de cibles"], [0, 1],
     "La version avec logits combine sigmoïde et entropie croisée dans un calcul stable, sans arrondi à 0 ou 1. Les cibles restent des flottants 0. ou 1. ; les indices de 0 à K−1 concernent CrossEntropyLoss."),
    ("single", "Quel est l'ordre correct des opérations dans une étape d'entraînement ?", None,
     ["backward(), zero_grad(), perte, step()", "zero_grad(), perte, backward(), step()", "perte, step(), backward(), zero_grad()", "step(), perte, zero_grad(), backward()"], [1],
     "On efface les anciens gradients, on calcule la perte (propagation avant), on rétropropage pour obtenir les nouveaux gradients, puis l'optimiseur met à jour les paramètres."),
    ("single", "Quelle affirmation sur modele.eval() est exacte ?", None,
     ["Il change le comportement de couches comme le dropout et la normalisation par lot", "Il désactive le calcul des gradients", "Il évalue automatiquement la précision du modèle", "Il réinitialise les poids"], [0],
     "eval() bascule le mode des couches concernées. Il ne désactive pas autograd : pour cela, on ajoute with torch.no_grad()."),
    ("single", "Pour un classifieur binaire à un logit, quelle expression donne la classe prédite 0 ou 1 ?", None,
     ["(logits > 0.5).float()", "logits.argmax(dim=1)", "(logits > 0).float()", "torch.softmax(logits, dim=1)"], [2],
     "sigmoid(z) > 0,5 équivaut à z > 0 : on compare donc le logit à 0. Comparer le logit à 0,5 serait faux, et argmax ou softmax sur une seule colonne renvoient toujours la même valeur."),
    ("multiple", "Vous préparez des données tabulaires pour un MLP. Quelles pratiques sont correctes ?", None,
     ["Ajuster le StandardScaler sur le jeu d'entraînement seulement",
      "Convertir les caractéristiques en float32",
      "Normaliser les données de test avec leurs propres moyenne et écart-type",
      "Appliquer le même scaler aux nouvelles données avant de prédire"], [0, 1, 3],
     "La normalisation s'ajuste sur l'entraînement puis s'applique telle quelle au test et aux nouvelles données ; recalculer des statistiques sur le test introduirait une incohérence. Les réseaux travaillent en float32."),
]

MODULES = [
    {
        "position": 1,
        "title": "Des neurones aux tenseurs",
        "description": "Comprendre le neurone artificiel, manipuler des tenseurs et calculer des gradients avec autograd.",
        "status": "published",
        "lessons": [
            ("neurones-et-reseaux", "Du neurone au réseau de neurones",
             "Neurone, activations, couches, principe de l'apprentissage et installation de PyTorch.", M1_L1, 55),
            ("tenseurs-pytorch", "Les tenseurs PyTorch",
             "Création, types, formes, indexation, broadcasting, NumPy et device.", M1_L2, 60),
            ("autograd-descente-gradient", "Autograd et descente de gradient",
             "requires_grad, backward, accumulation des gradients, no_grad et première descente de gradient.", M1_L3, 60),
        ],
        "quiz": ("Quiz — Des neurones aux tenseurs", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Construire et entraîner un réseau",
        "description": "Assembler un MLP avec nn.Module, choisir la perte et l'optimiseur, écrire la boucle d'entraînement.",
        "status": "published",
        "lessons": [
            ("nn-module-mlp", "Construire un MLP avec nn.Module",
             "nn.Linear, nn.Sequential, classes nn.Module, paramètres, logits et initialisation.", M2_L1, 55),
            ("pertes-et-optimiseurs", "Fonctions de perte et optimiseurs",
             "MSE, BCEWithLogits, CrossEntropy, SGD, momentum, Adam et planificateurs.", M2_L2, 60),
            ("boucle-entrainement", "La boucle d'entraînement train/eval",
             "Préparer les données, entraîner, évaluer et prédire sur make_moons.", M2_L3, 65),
        ],
        "quiz": ("Quiz — Construire et entraîner un réseau", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Données, généralisation et régularisation",
        "description": "Mini-lots avec DataLoader, diagnostic du surapprentissage, dropout, weight decay et early stopping.",
        "status": "published",
        "lessons": [
            ("dataset-dataloader", "Dataset et DataLoader",
             "TensorDataset, Dataset personnalisé, mini-lots, mélange et découpage.", _m35.M3_L1, 55),
            ("surapprentissage", "Diagnostiquer le surapprentissage",
             "Jeu de validation, courbes d'apprentissage et capacité du modèle.", _m35.M3_L2, 60),
            ("regularisation", "Régulariser : dropout, weight decay, early stopping",
             "Les trois techniques essentielles et la normalisation par lot.", _m35.M3_L3, 65),
        ],
        "quiz": ("Quiz — Données, généralisation et régularisation", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Images et séquences",
        "description": "Réseaux convolutifs pour les images et réseaux récurrents (RNN, LSTM) pour les séquences.",
        "status": "published",
        "lessons": [
            ("convolutions", "Convolutions et pooling",
             "Filtres, Conv2d, padding, stride, pooling et calcul des formes.", _m35.M4_L1, 60),
            ("cnn-chiffres", "Un CNN pour reconnaître des chiffres",
             "Construire, entraîner et analyser un CNN sur les chiffres 8 × 8 de scikit-learn.", _m35.M4_L2, 60),
            ("rnn-lstm", "Séquences : RNN et LSTM",
             "Formes des séquences, nn.RNN, nn.LSTM, prévision d'une série et classification.", _m35.M4_L3, 60),
        ],
        "quiz": ("Quiz — Images et séquences", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Du modèle au projet",
        "description": "Sauvegarder et recharger un modèle, découvrir transfert d'apprentissage et transformers, mini-projet complet.",
        "status": "published",
        "lessons": [
            ("sauvegarde-chargement", "Sauvegarder, recharger et prédire",
             "state_dict, checkpoints, reprise d'entraînement et inférence.", _m35.M5_L1, 55),
            ("transfert-et-transformers", "Transfert d'apprentissage et transformers",
             "Geler des couches, remplacer la tête, mécanisme d'attention et encodeur transformer.", _m35.M5_L2, 60),
            ("mini-projet-chiffres", "Mini-projet : un classifieur de chiffres de bout en bout",
             "Données, DataLoader, CNN, early stopping, évaluation, sauvegarde et prédiction.", _m35.M5_L3, 70),
        ],
        "quiz": ("Quiz — Du modèle au projet", _m35.QUIZ_M5),
    },
]
