"""Modules 3 à 5 de « Deep Learning » (importé par content/deep_learning.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Données, généralisation et régularisation
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi découper les données en mini-lots ?

Au module 2, chaque étape de gradient utilisait **toutes** les données d'entraînement. C'est possible pour 450 points, pas pour 100 000 images : elles ne tiennent pas toutes en mémoire, et une seule mise à jour par époque serait très lente.

La solution standard est la **descente de gradient par mini-lots** (*mini-batch gradient descent*) : à chaque étape, on calcule la perte et le gradient sur un petit paquet d'exemples (32, 64, 128…), tiré au hasard. Une époque comporte alors plusieurs mises à jour.

| Taille de lot | Mises à jour par époque | Gradient | Mémoire |
|---|---|---|---|
| Tout le jeu | 1 | Exact mais coûteux | Élevée |
| Mini-lot (ex. 64) | n / 64 | Approché, un peu bruité | Maîtrisée |
| 1 exemple | n | Très bruité | Minimale |

Le léger bruit des mini-lots n'est pas un défaut : il aide souvent l'optimisation à sortir de zones plates et contribue à une meilleure généralisation. PyTorch fournit deux classes pour organiser tout cela : `Dataset` (les données) et `DataLoader` (la distribution en lots), toutes deux dans `torch.utils.data`.

## TensorDataset : envelopper des tenseurs

Lorsque vos données sont déjà des tenseurs, `TensorDataset` les associe exemple par exemple :

```python
import torch
from torch.utils.data import TensorDataset

X = torch.arange(20, dtype=torch.float32).reshape(10, 2)   # 10 exemples, 2 caractéristiques
y = torch.arange(10)                                        # 10 étiquettes

ds = TensorDataset(X, y)
print(len(ds))
x0, y0 = ds[0]                 # un exemple = un tuple (entrée, cible)
print(x0, y0)
print(ds[3])
```

```text
10
tensor([0., 1.]) tensor(0)
(tensor([6., 7.]), tensor(3))
```

Un `Dataset` est donc une collection indexable : il connaît sa longueur (`len`) et renvoie un exemple quand on l'indexe.

## DataLoader : itérer par lots

`DataLoader` découpe le `Dataset` en lots, et peut les mélanger à chaque époque (`shuffle=True`). Pour un mélange reproductible, on lui passe un générateur aléatoire dont la graine est fixée :

```python
import torch
from torch.utils.data import TensorDataset, DataLoader

X = torch.arange(20, dtype=torch.float32).reshape(10, 2)
y = torch.arange(10)
ds = TensorDataset(X, y)

g = torch.Generator().manual_seed(0)
loader = DataLoader(ds, batch_size=4, shuffle=True, generator=g)
print("nombre de lots :", len(loader))

for epoque in range(2):
    for xb, yb in loader:
        print(f"époque {epoque} | xb {tuple(xb.shape)} | étiquettes {yb.tolist()}")
```

```text
nombre de lots : 3
époque 0 | xb (4, 2) | étiquettes [3, 7, 5, 2]
époque 0 | xb (4, 2) | étiquettes [0, 8, 1, 6]
époque 0 | xb (2, 2) | étiquettes [9, 4]
époque 1 | xb (4, 2) | étiquettes [1, 3, 2, 7]
époque 1 | xb (4, 2) | étiquettes [5, 9, 0, 6]
époque 1 | xb (2, 2) | étiquettes [4, 8]
```

Plusieurs constats :

- 10 exemples en lots de 4 donnent 3 lots : 4 + 4 + 2 ; le dernier lot est plus petit (l'option `drop_last=True` le supprimerait) ;
- l'ordre change d'une époque à l'autre grâce au mélange ;
- chaque lot réunit les entrées en un tenseur `(taille_lot, 2)` et les étiquettes en un tenseur `(taille_lot,)`.

> Mélangez les données d'**entraînement** (`shuffle=True`) pour que chaque lot soit représentatif, surtout si les données sont triées (par classe, par date…). Inutile de mélanger les données de validation ou de test.

## Écrire son propre Dataset

Pour des données qui ne sont pas encore des tenseurs (un DataFrame, des fichiers d'images…), on écrit une classe qui hérite de `Dataset` et définit deux méthodes : `__len__` et `__getitem__`. Le chargement et les transformations se font exemple par exemple, au moment où le `DataLoader` les demande.

```python
import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader

class ClientsDataset(Dataset):
    def __init__(self, df):
        self.X = torch.tensor(df[["age", "revenu"]].values, dtype=torch.float32)
        self.y = torch.tensor(df["achat"].values, dtype=torch.float32)

    def __len__(self):
        return len(self.y)

    def __getitem__(self, i):
        return self.X[i], self.y[i]

df = pd.DataFrame({
    "age": [25, 32, 47, 51, 38, 29],
    "revenu": [2.1, 2.8, 3.9, 4.2, 3.1, 2.5],    # en milliers d'euros
    "achat": [0, 0, 1, 1, 1, 0],
})
ds = ClientsDataset(df)
print(len(ds), ds[2])

loader = DataLoader(ds, batch_size=4)
for xb, yb in loader:
    print(xb.shape, yb)
```

```text
6 (tensor([47.0000,  3.9000]), tensor(1.))
torch.Size([4, 2]) tensor([0., 0., 1., 1.])
torch.Size([2, 2]) tensor([1., 0.])
```

Le `DataLoader` a lui-même assemblé les exemples renvoyés par `__getitem__` en lots : c'est l'étape de **collation** (*collate*).

## Découper en entraînement, validation et test

`random_split` découpe un `Dataset` en plusieurs sous-ensembles de tailles données :

```python
import torch
from torch.utils.data import TensorDataset, random_split

ds = TensorDataset(torch.randn(100, 3), torch.randint(0, 2, (100,)))
g = torch.Generator().manual_seed(42)
train_ds, val_ds, test_ds = random_split(ds, [70, 15, 15], generator=g)
print(len(train_ds), len(val_ds), len(test_ds))
print(type(train_ds).__name__)
```

```text
70 15 15
Subset
```

Chaque morceau est un `Subset` qui pointe vers le `Dataset` d'origine, sans copier les données. Si vous avez besoin d'une normalisation ou d'une stratification par classe, il reste souvent plus simple de découper en amont avec `train_test_split` de scikit-learn, comme au module 2.

## La boucle d'entraînement par mini-lots

Voici la boucle du module 2, réécrite avec un `DataLoader`. Deux changements : une boucle intérieure sur les lots, et une perte moyenne d'époque calculée en pondérant chaque lot par sa taille.

```python
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_moons(n_samples=1000, noise=0.25, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
to_t = lambda a: torch.tensor(a, dtype=torch.float32)
train_ds = TensorDataset(to_t(sc.transform(X_tr)), to_t(y_tr).unsqueeze(1))
val_ds = TensorDataset(to_t(sc.transform(X_val)), to_t(y_val).unsqueeze(1))

g = torch.Generator().manual_seed(0)
train_loader = DataLoader(train_ds, batch_size=32, shuffle=True, generator=g)
val_loader = DataLoader(val_ds, batch_size=256)

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))
critere = nn.BCEWithLogitsLoss()
opt = torch.optim.Adam(modele.parameters(), lr=0.005)

for epoque in range(1, 21):
    modele.train()
    total = 0.0
    for xb, yb in train_loader:
        opt.zero_grad()
        perte = critere(modele(xb), yb)
        perte.backward()
        opt.step()
        total += perte.item() * len(xb)
    perte_train = total / len(train_ds)

    modele.eval()
    bonnes = 0
    with torch.no_grad():
        for xb, yb in val_loader:
            bonnes += ((modele(xb) > 0).float() == yb).sum().item()
    if epoque % 5 == 0:
        print(f"époque {epoque:2d} | perte train {perte_train:.3f} | précision val {bonnes / len(val_ds):.3f}")
```

```text
époque  5 | perte train 0.220 | précision val 0.940
époque 10 | perte train 0.169 | précision val 0.955
époque 15 | perte train 0.162 | précision val 0.955
époque 20 | perte train 0.159 | précision val 0.960
```

Avec 800 exemples et des lots de 32, chaque époque effectue 25 mises à jour : en 20 époques, le modèle a fait 500 pas de gradient et atteint une bonne précision, là où la version « tout le jeu » n'en ferait que 20.

> Pour calculer une moyenne exacte sur l'époque, multipliez la perte moyenne du lot par sa taille, puis divisez la somme par le nombre total d'exemples : le dernier lot, plus petit, ne doit pas peser autant que les autres.

## Bien choisir la taille de lot

- **32 à 256** sont des valeurs courantes ; des puissances de 2 sont fréquentes, sans que ce soit obligatoire.
- Un lot plus grand utilise mieux un GPU, mais demande plus de mémoire et souvent un taux d'apprentissage ajusté.
- Si une erreur de mémoire survient (`out of memory`), réduisez d'abord la taille de lot.

`DataLoader` accepte aussi `num_workers` pour préparer les lots en parallèle dans des processus séparés : utile quand le chargement (lecture d'images sur disque, transformations) est le goulot d'étranglement. Pour des tenseurs déjà en mémoire, la valeur par défaut (0) convient.

## À retenir

- Les mini-lots permettent de nombreuses mises à jour par époque sans charger toutes les données d'un coup.
- Un `Dataset` définit `__len__` et `__getitem__` ; `TensorDataset` suffit pour des tenseurs en mémoire.
- `DataLoader(ds, batch_size=..., shuffle=True, generator=g)` produit des lots mélangés et reproductibles.
- Mélangez l'entraînement, pas la validation ni le test.
- `random_split` découpe un `Dataset` ; pondérez la perte de chaque lot par sa taille pour une moyenne exacte.

## Exercices

### Exercice 1 — Compter les lots

Un jeu d'entraînement contient 1 000 exemples. Combien de lots produit un `DataLoader` avec `batch_size=64` ? Et avec `drop_last=True` ? Vérifiez avec PyTorch.

```solution-python
import torch
from torch.utils.data import TensorDataset, DataLoader

ds = TensorDataset(torch.zeros(1000, 3))
print(len(DataLoader(ds, batch_size=64)))                  # 15 lots complets + 1 lot de 40
print(len(DataLoader(ds, batch_size=64, drop_last=True)))  # le lot incomplet est supprimé
```

```text
16
15
```

### Exercice 2 — Un Dataset qui génère ses données

Écrivez un `Dataset` nommé `Carres` de longueur `n` dont l'exemple `i` est le couple `(tensor([i]), tensor([i ** 2]))` en `float32`. Créez un `DataLoader` de lots de 3 sans mélange pour `n = 7` et affichez les cibles de chaque lot.

```solution-python
import torch
from torch.utils.data import Dataset, DataLoader

class Carres(Dataset):
    def __init__(self, n):
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, i):
        return torch.tensor([float(i)]), torch.tensor([float(i ** 2)])

for xb, yb in DataLoader(Carres(7), batch_size=3):
    print(yb.squeeze(1).tolist())
```

```text
[0.0, 1.0, 4.0]
[9.0, 16.0, 25.0]
[36.0]
```

### Exercice 3 — Mélange et données triées

Un collègue entraîne un classifieur sur des données triées par classe (toutes les classes 0, puis toutes les classes 1) avec `DataLoader(ds, batch_size=32)`. Ses courbes de perte sont très instables. Expliquez pourquoi et proposez la correction.

```solution-text
Sans shuffle=True, les lots sont pris dans l'ordre du fichier : les premiers lots ne contiennent que
la classe 0, les suivants que la classe 1. Le modèle apprend d'abord à toujours répondre 0, puis
« oublie » et apprend à toujours répondre 1 : la perte oscille fortement.
Correction : DataLoader(ds, batch_size=32, shuffle=True, generator=g) pour l'entraînement,
afin que chaque lot mélange les deux classes et que l'ordre change à chaque époque.
```
"""

M3_L2 = r"""
## Apprendre ou mémoriser ?

Un réseau de neurones a souvent **beaucoup** de paramètres : plusieurs dizaines de milliers pour un petit MLP, bien davantage pour un modèle moderne. Avec une telle capacité, il peut finir par **mémoriser** les exemples d'entraînement, bruit compris, au lieu d'apprendre la règle générale. C'est le **surapprentissage** (*overfitting*) : excellent sur les données vues, décevant sur les nouvelles.

| Situation | Perte d'entraînement | Perte de validation | Remède |
|---|---|---|---|
| Sous-apprentissage (*underfitting*) | Élevée | Élevée | Modèle plus grand, entraîner plus longtemps, meilleur taux d'apprentissage |
| Bon ajustement | Basse | Basse, proche de l'entraînement | Rien : conserver ce modèle |
| Surapprentissage | Très basse | Remonte après un minimum | Régularisation, plus de données, arrêt plus tôt |

## Trois jeux de données, trois rôles

- **Entraînement** : sert à calculer les gradients et à ajuster les poids.
- **Validation** : sert à **choisir** (nombre d'époques, architecture, taux d'apprentissage, régularisation). Le modèle ne s'entraîne jamais dessus, mais vos décisions en dépendent.
- **Test** : sert à mesurer la performance finale, **une seule fois**, à la fin. S'il influence vos choix, il devient une seconde validation et son score devient optimiste.

> En deep learning, la validation croisée à k plis est rarement utilisée car chaque entraînement coûte cher : on se contente le plus souvent d'un jeu de validation fixe, de taille suffisante.

## Provoquer le surapprentissage

Pour l'observer clairement, réunissons les conditions idéales : peu d'exemples (180 en entraînement), 20 caractéristiques dont seulement 5 utiles, 10 % d'étiquettes volontairement bruitées (`flip_y=0.1`), et un grand réseau (deux couches cachées de 256 neurones, soit plus de 70 000 paramètres).

```python
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
X_tr = torch.tensor(sc.transform(X_tr), dtype=torch.float32)
X_val = torch.tensor(sc.transform(X_val), dtype=torch.float32)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_val = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(20, 256), nn.ReLU(), nn.Linear(256, 256), nn.ReLU(), nn.Linear(256, 1))
print("paramètres :", sum(p.numel() for p in modele.parameters()))
critere = nn.BCEWithLogitsLoss()
opt = torch.optim.Adam(modele.parameters(), lr=0.001)

for epoque in range(1, 201):
    modele.train()
    opt.zero_grad()
    perte = critere(modele(X_tr), y_tr)
    perte.backward()
    opt.step()
    if epoque in (10, 30, 50, 100, 200):
        modele.eval()
        with torch.no_grad():
            out_tr, out_val = modele(X_tr), modele(X_val)
            acc_tr = ((out_tr > 0).float() == y_tr).float().mean().item()
            acc_val = ((out_val > 0).float() == y_val).float().mean().item()
            perte_val = critere(out_val, y_val).item()
        print(f"époque {epoque:3d} | train : perte {perte.item():.3f} préc. {acc_tr:.3f}"
              f" | val : perte {perte_val:.3f} préc. {acc_val:.3f}")
```

```text
paramètres : 71425
époque  10 | train : perte 0.462 préc. 0.800 | val : perte 0.462 préc. 0.792
époque  30 | train : perte 0.228 préc. 0.939 | val : perte 0.424 préc. 0.817
époque  50 | train : perte 0.060 préc. 0.994 | val : perte 0.503 préc. 0.808
époque 100 | train : perte 0.003 préc. 1.000 | val : perte 0.796 préc. 0.817
époque 200 | train : perte 0.001 préc. 1.000 | val : perte 0.938 préc. 0.817
```

Lisez attentivement ce tableau, il contient l'essentiel de la leçon :

- la perte d'entraînement tend vers 0 et la précision d'entraînement atteint 1,000 : le réseau a **mémorisé** les 180 exemples, y compris les étiquettes fausses ;
- la perte de validation atteint son minimum vers l'époque 30, puis **remonte** nettement ;
- la précision de validation, elle, bouge peu. La perte se dégrade parce que le modèle devient **trop sûr de lui** : ses erreurs sont commises avec des probabilités proches de 0 ou 1, que l'entropie croisée pénalise lourdement.

> Surveillez la **perte** de validation, pas seulement la précision : elle signale le surapprentissage plus tôt et plus finement.

## Les courbes d'apprentissage

On visualise ces évolutions avec des **courbes d'apprentissage** : la perte d'entraînement et la perte de validation en fonction des époques. Le programme ci-dessous enregistre l'historique et repère le minimum de validation ; il trace aussi les courbes avec matplotlib dans un fichier image (sans affichage à l'écran) :

```python
import matplotlib
matplotlib.use("Agg")                       # tracé dans un fichier, sans fenêtre
import matplotlib.pyplot as plt
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
X_tr = torch.tensor(sc.transform(X_tr), dtype=torch.float32)
X_val = torch.tensor(sc.transform(X_val), dtype=torch.float32)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_val = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(20, 256), nn.ReLU(), nn.Linear(256, 256), nn.ReLU(), nn.Linear(256, 1))
critere = nn.BCEWithLogitsLoss()
opt = torch.optim.Adam(modele.parameters(), lr=0.001)
hist_train, hist_val = [], []
for epoque in range(200):
    modele.train()
    opt.zero_grad()
    perte = critere(modele(X_tr), y_tr)
    perte.backward()
    opt.step()
    modele.eval()
    with torch.no_grad():
        hist_val.append(critere(modele(X_val), y_val).item())
    hist_train.append(perte.item())

meilleure = min(range(200), key=lambda e: hist_val[e])
print(f"minimum de validation à l'époque {meilleure + 1} : {hist_val[meilleure]:.3f}")
print(f"perte de validation finale : {hist_val[-1]:.3f}")

plt.plot(hist_train, label="entraînement")
plt.plot(hist_val, label="validation")
plt.axvline(meilleure, linestyle="--", color="gray")
plt.xlabel("époque"); plt.ylabel("perte"); plt.legend()
plt.savefig("courbes.png")
```

```text
minimum de validation à l'époque 32 : 0.423
perte de validation finale : 0.938
```

Sur la figure, les deux courbes descendent ensemble au début ; puis elles **divergent** : l'entraînement continue de descendre, la validation remonte. L'écart grandissant entre les deux est la signature visuelle du surapprentissage. La ligne verticale marque l'époque à laquelle il aurait fallu s'arrêter.

## La capacité du modèle

La **capacité** désigne la quantité de « choses » qu'un modèle peut représenter ; elle croît avec le nombre de paramètres. Comparons quatre largeurs de couches cachées, toutes entraînées 200 époques :

```python
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
X_tr = torch.tensor(sc.transform(X_tr), dtype=torch.float32)
X_val = torch.tensor(sc.transform(X_val), dtype=torch.float32)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_val = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

critere = nn.BCEWithLogitsLoss()
for largeur in (2, 8, 32, 256):
    torch.manual_seed(0)
    m = nn.Sequential(nn.Linear(20, largeur), nn.ReLU(), nn.Linear(largeur, largeur), nn.ReLU(), nn.Linear(largeur, 1))
    opt = torch.optim.Adam(m.parameters(), lr=0.001)
    for _ in range(200):
        opt.zero_grad()
        perte = critere(m(X_tr), y_tr)
        perte.backward()
        opt.step()
    with torch.no_grad():
        perte_val = critere(m(X_val), y_val).item()
    print(f"largeur {largeur:3d} | perte train {perte.item():.3f} | perte val {perte_val:.3f}")
```

```text
largeur   2 | perte train 0.607 | perte val 0.628
largeur   8 | perte train 0.345 | perte val 0.475
largeur  32 | perte train 0.044 | perte val 0.637
largeur 256 | perte train 0.001 | perte val 0.938
```

Le plus petit réseau n'arrive pas à faire baisser la perte d'entraînement : il **sous-apprend**. À mesure que la largeur augmente, la perte d'entraînement s'effondre mais celle de validation finit par se dégrader. Le meilleur compromis se situe entre les deux extrêmes.

Réduire la taille du réseau n'est cependant pas la seule option, ni souvent la meilleure : en deep learning, on préfère généralement un réseau **assez grand**, que l'on **régularise** et que l'on arrête au bon moment. C'est l'objet de la leçon suivante.

## Les autres leviers

- **Plus de données** : le remède le plus efficace quand c'est possible. Plus les exemples sont nombreux et variés, plus la mémorisation devient difficile.
- **Augmentation de données** (*data augmentation*) : créer des variantes réalistes des exemples existants (image décalée, retournée, légèrement bruitée…) ; c'est l'équivalent d'avoir plus de données.
- **Moins de caractéristiques inutiles** : les colonnes sans lien avec la cible offrent au réseau des occasions de mémoriser du bruit.

## À retenir

- Surapprentissage : la perte d'entraînement baisse toujours, la perte de validation remonte.
- Entraînement pour ajuster, validation pour choisir, test pour mesurer une seule fois à la fin.
- Tracez les courbes d'apprentissage et surveillez la **perte** de validation.
- Un modèle trop petit sous-apprend ; un modèle trop grand non régularisé surapprend.
- Les meilleurs remèdes : plus de données, augmentation, régularisation et arrêt au bon moment.

## Exercices

### Exercice 1 — Diagnostiquer

Pour chaque historique, donnez le diagnostic : (a) perte train 0,65, perte val 0,66 après 200 époques, toutes deux stables ; (b) perte train 0,02, perte val 1,40, en hausse depuis 50 époques ; (c) perte train 0,21, perte val 0,24, toutes deux encore en baisse.

```solution-text
(a) Sous-apprentissage : les deux pertes sont élevées et proches. Augmenter la capacité,
    entraîner plus longtemps ou ajuster le taux d'apprentissage.
(b) Surapprentissage marqué : la validation remonte depuis longtemps. Il fallait s'arrêter
    plus tôt et/ou régulariser.
(c) Bon ajustement en cours : les deux pertes baissent ensemble. On peut continuer
    l'entraînement en surveillant la validation.
```

### Exercice 2 — Plus de données

Générez 2 000 exemples avec les mêmes paramètres de `make_classification`, réservez-en 500 pour la validation, puis entraînez un réseau 20 → 32 → 32 → 1 (200 époques, Adam, `lr=0.001`) d'abord sur les 200 premiers exemples d'entraînement, puis sur les 1 500. Comparez la perte et la précision de validation.

```solution-python
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=2000, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr_tout, X_val, y_tr_tout, y_val = train_test_split(X, y, test_size=500, random_state=0, stratify=y)
critere = nn.BCEWithLogitsLoss()

for n in (200, 1500):
    sc = StandardScaler().fit(X_tr_tout[:n])
    X_tr = torch.tensor(sc.transform(X_tr_tout[:n]), dtype=torch.float32)
    y_tr = torch.tensor(y_tr_tout[:n], dtype=torch.float32).unsqueeze(1)
    X_v = torch.tensor(sc.transform(X_val), dtype=torch.float32)
    y_v = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

    torch.manual_seed(0)
    modele = nn.Sequential(nn.Linear(20, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))
    opt = torch.optim.Adam(modele.parameters(), lr=0.001)
    for _ in range(200):
        opt.zero_grad()
        critere(modele(X_tr), y_tr).backward()
        opt.step()
    modele.eval()
    with torch.no_grad():
        out = modele(X_v)
        precision = ((out > 0).float() == y_v).float().mean().item()
    print(f"{n:4d} exemples | perte val {critere(out, y_v).item():.3f} | précision val {precision:.3f}")
```

```text
 200 exemples | perte val 0.526 | précision val 0.812
1500 exemples | perte val 0.367 | précision val 0.852
```

Avec 1 500 exemples au lieu de 200, le même réseau généralise nettement mieux : la mémorisation devient plus difficile, et le bruit des étiquettes se « dilue » parmi de nombreux exemples corrects.

### Exercice 3 — Où est l'erreur de méthode ?

Une équipe teste 40 architectures et garde celle qui obtient le meilleur score **sur le jeu de test**, puis annonce ce score comme performance attendue en production. Qu'en pensez-vous ?

```solution-text
Le jeu de test a servi à choisir : il joue le rôle d'un jeu de validation. Le score retenu est le
maximum de 40 essais, donc optimiste (une partie de l'écart est due au hasard du découpage).
Il fallait comparer les architectures sur un jeu de validation, puis mesurer une seule fois
le modèle choisi sur un jeu de test jamais utilisé auparavant.
```
"""

M3_L3 = r"""
## Régulariser : limiter la mémorisation

La **régularisation** regroupe les techniques qui empêchent un réseau de trop s'ajuster aux données d'entraînement, sans réduire sa taille. Trois d'entre elles sont incontournables : le **dropout**, le **weight decay** et l'**early stopping**. Nous les appliquerons toutes au problème de la leçon précédente (180 exemples, réseau 256 × 256), dont voici le point de départ sans régularisation, après 200 époques : perte de validation 0,938, précision de validation 0,817.

## Le dropout

Le **dropout** (« abandon ») éteint au hasard, à chaque passage d'entraînement, une proportion `p` des neurones d'une couche. Le réseau ne peut donc pas compter sur un neurone précis : il doit répartir l'information et apprendre des représentations plus robustes. En évaluation, le dropout est désactivé et tous les neurones participent.

```python
import torch
from torch import nn

torch.manual_seed(0)
dropout = nn.Dropout(p=0.5)
x = torch.ones(1, 8)

dropout.train()
print(dropout(x))      # environ la moitié des valeurs mises à 0, les autres multipliées par 2
dropout.eval()
print(dropout(x))      # en évaluation : aucune modification
```

```text
tensor([[0., 0., 2., 0., 0., 0., 2., 2.]])
tensor([[1., 1., 1., 1., 1., 1., 1., 1.]])
```

En entraînement, les valeurs conservées sont multipliées par 1 / (1 − p), ici 2 : la somme moyenne reste la même qu'en évaluation. C'est pourquoi **oublier `modele.eval()`** fausse les prédictions : le dropout resterait actif et les sorties seraient aléatoires.

On place les couches `nn.Dropout` après les activations des couches cachées, avec `p` entre 0,1 et 0,5 :

```python
import torch
from torch import nn

modele = nn.Sequential(
    nn.Linear(20, 256), nn.ReLU(), nn.Dropout(0.5),
    nn.Linear(256, 256), nn.ReLU(), nn.Dropout(0.5),
    nn.Linear(256, 1),                 # jamais de dropout après la couche de sortie
)
print(modele)
```

```text
Sequential(
  (0): Linear(in_features=20, out_features=256, bias=True)
  (1): ReLU()
  (2): Dropout(p=0.5, inplace=False)
  (3): Linear(in_features=256, out_features=256, bias=True)
  (4): ReLU()
  (5): Dropout(p=0.5, inplace=False)
  (6): Linear(in_features=256, out_features=1, bias=True)
)
```

## Le weight decay

Le **weight decay** (« décroissance des poids ») pousse les poids vers 0 à chaque mise à jour. Des poids plus petits donnent une fonction plus « douce », qui ne peut pas se tordre pour passer par chaque point bruité. Avec `torch.optim.Adam` ou `SGD`, le paramètre `weight_decay` ajoute au gradient de chaque poids un terme proportionnel au poids lui-même : c'est la **régularisation L2**, qui revient à ajouter à la perte la somme des carrés des poids.

```python
import torch

modele = torch.nn.Linear(20, 1)
opt = torch.optim.Adam(modele.parameters(), lr=0.001, weight_decay=0.05)
print(opt.defaults["weight_decay"])
```

```text
0.05
```

`torch.optim.AdamW` applique la décroissance directement aux poids, séparément du calcul adaptatif d'Adam (on parle de *decoupled weight decay*). Le même nombre n'a donc pas le même effet dans `Adam` et `AdamW` : dans `AdamW`, il est multiplié par le taux d'apprentissage, et l'on utilise des valeurs typiquement plus grandes (0,01 à 0,1 avec `lr` autour de 0,001, à ajuster). Dans tous les cas, la bonne valeur se cherche sur le jeu de validation.

## Comparer les techniques

```python
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
X_tr = torch.tensor(sc.transform(X_tr), dtype=torch.float32)
X_val = torch.tensor(sc.transform(X_val), dtype=torch.float32)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_val = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)
critere = nn.BCEWithLogitsLoss()

def entrainer(p_dropout=0.0, weight_decay=0.0):
    torch.manual_seed(0)
    modele = nn.Sequential(
        nn.Linear(20, 256), nn.ReLU(), nn.Dropout(p_dropout),
        nn.Linear(256, 256), nn.ReLU(), nn.Dropout(p_dropout),
        nn.Linear(256, 1))
    opt = torch.optim.Adam(modele.parameters(), lr=0.001, weight_decay=weight_decay)
    for _ in range(200):
        modele.train()
        opt.zero_grad()
        perte = critere(modele(X_tr), y_tr)
        perte.backward()
        opt.step()
    modele.eval()
    with torch.no_grad():
        out = modele(X_val)
    return perte.item(), critere(out, y_val).item(), ((out > 0).float() == y_val).float().mean().item()

for nom, p, wd in [("aucune", 0.0, 0.0), ("dropout 0.5", 0.5, 0.0),
                   ("weight decay 0.05", 0.0, 0.05), ("les deux", 0.5, 0.05)]:
    tr, val, acc = entrainer(p, wd)
    print(f"{nom:18s} | perte train {tr:.3f} | perte val {val:.3f} | précision val {acc:.3f}")
```

```text
aucune             | perte train 0.001 | perte val 0.938 | précision val 0.817
dropout 0.5        | perte train 0.051 | perte val 0.702 | précision val 0.817
weight decay 0.05  | perte train 0.221 | perte val 0.389 | précision val 0.858
les deux           | perte train 0.298 | perte val 0.395 | précision val 0.833
```

Les deux techniques réduisent l'écart entre entraînement et validation : la perte d'entraînement reste plus élevée (le réseau ne peut plus tout mémoriser) et la perte de validation baisse nettement. Sur cet exemple, le weight decay est le plus efficace ; sur un autre problème, ce pourrait être le dropout. Seule la mesure sur la validation permet de trancher.

## L'early stopping

L'**early stopping** (« arrêt précoce ») consiste à surveiller la perte de validation et à arrêter l'entraînement lorsqu'elle ne s'améliore plus depuis un certain nombre d'époques, appelé **patience**. On conserve une copie des poids du meilleur moment et on les restaure à la fin.

Les poids d'un modèle se récupèrent avec `modele.state_dict()`, un dictionnaire qui associe chaque nom de paramètre à son tenseur (vous l'utiliserez aussi au module 5 pour sauvegarder). Il faut en faire une **copie profonde** avec `copy.deepcopy`, sinon la « sauvegarde » continuerait d'évoluer avec le modèle.

```python
import copy
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
X_tr = torch.tensor(sc.transform(X_tr), dtype=torch.float32)
X_val = torch.tensor(sc.transform(X_val), dtype=torch.float32)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_val = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(20, 256), nn.ReLU(), nn.Linear(256, 256), nn.ReLU(), nn.Linear(256, 1))
critere = nn.BCEWithLogitsLoss()
opt = torch.optim.Adam(modele.parameters(), lr=0.001)

meilleure_perte, meilleure_epoque = float("inf"), 0
meilleurs_poids = None
patience, sans_progres = 20, 0

for epoque in range(1, 501):
    modele.train()
    opt.zero_grad()
    critere(modele(X_tr), y_tr).backward()
    opt.step()

    modele.eval()
    with torch.no_grad():
        perte_val = critere(modele(X_val), y_val).item()
    if perte_val < meilleure_perte:
        meilleure_perte, meilleure_epoque = perte_val, epoque
        meilleurs_poids = copy.deepcopy(modele.state_dict())
        sans_progres = 0
    else:
        sans_progres += 1
        if sans_progres >= patience:
            print(f"arrêt à l'époque {epoque} (pas de progrès depuis {patience} époques)")
            break

modele.load_state_dict(meilleurs_poids)      # on revient au meilleur modèle
modele.eval()
with torch.no_grad():
    out = modele(X_val)
print(f"meilleure époque : {meilleure_epoque}, perte val {meilleure_perte:.3f}")
print(f"précision val du modèle restauré : {((out > 0).float() == y_val).float().mean().item():.3f}")
```

```text
arrêt à l'époque 52 (pas de progrès depuis 20 époques)
meilleure époque : 32, perte val 0.423
précision val du modèle restauré : 0.825
```

L'entraînement s'est arrêté seul, bien avant les 500 époques prévues, et le modèle conservé est celui du minimum de validation. L'early stopping se combine sans difficulté avec le dropout et le weight decay ; il fait aussi gagner du temps de calcul.

> Le choix de la patience est un compromis : trop courte, on s'arrête sur une simple fluctuation ; trop longue, on calcule pour rien. Avec des mini-lots, la perte de validation est plus bruitée : prévoyez une patience plus grande.

## La normalisation par lot

La **normalisation par lot** (*batch normalization*, `nn.BatchNorm1d` pour des vecteurs, `nn.BatchNorm2d` pour des images) recentre et réduit les activations d'une couche à partir des statistiques du lot courant, puis applique une échelle et un décalage appris. Elle stabilise et accélère souvent l'entraînement des réseaux profonds, avec un léger effet régularisant.

```python
import torch
from torch import nn

torch.manual_seed(0)
bn = nn.BatchNorm1d(3)
x = torch.randn(64, 3) * 5 + 10            # activations décalées et étalées

bn.train()
y = bn(x).detach()                         # detach : simple affichage, sans graphe
print(y.mean(dim=0).abs().round(decimals=3), y.std(dim=0).round(decimals=2))
print(bn.running_mean.round(decimals=2))   # moyennes mémorisées pour l'évaluation
```

```text
tensor([0., 0., 0.]) tensor([1.0100, 1.0100, 1.0100])
tensor([1.0100, 0.8700, 1.1300])
```

En entraînement, la sortie est centrée (moyenne 0) et réduite (écart-type d'environ 1 ; l'écart de 0,01 vient de ce que `std()` utilise la formule avec n − 1) **sur le lot**. La couche met aussi à jour des moyennes glissantes (`running_mean`), qui serviront en mode `eval()` : elles ne s'approchent que progressivement des vraies moyennes (environ 10 ici), car chaque lot ne compte que pour 10 % dans la mise à jour par défaut. Encore une couche qui rend `modele.train()` / `modele.eval()` indispensables. Elle se place en général entre une couche linéaire (ou convolutive) et son activation.

## Récapitulatif

| Technique | Mise en œuvre | Réglage principal |
|---|---|---|
| Dropout | `nn.Dropout(p)` après les activations cachées | `p` de 0,1 à 0,5 |
| Weight decay | `weight_decay=` dans l'optimiseur (ou `AdamW`) | Valeur cherchée sur la validation |
| Early stopping | Suivi de la perte val + copie du meilleur `state_dict` | Patience |
| Normalisation par lot | `nn.BatchNorm1d` / `nn.BatchNorm2d` | Peu de réglages |
| Plus de données / augmentation | Collecte, transformations aléatoires | Transformations réalistes |

## À retenir

- Le dropout éteint des neurones au hasard en entraînement seulement ; `eval()` le désactive.
- Le weight decay pousse les poids vers 0 ; son intensité se règle sur la validation, et diffère entre `Adam` et `AdamW`.
- L'early stopping arrête l'entraînement quand la perte de validation stagne et restaure le meilleur `state_dict` (copie profonde).
- La normalisation par lot stabilise l'entraînement et dépend, elle aussi, du mode train/eval.
- Les techniques se combinent : c'est toujours la validation qui décide.

## Exercices

### Exercice 1 — Prévoir le comportement du dropout

Un `nn.Dropout(p=0.2)` en mode entraînement reçoit un tenseur rempli de 1. Quelles valeurs peut-on trouver dans la sortie ? Et en mode évaluation ?

```solution-text
En entraînement : des 0 (environ 20 % des valeurs) et des 1 / (1 − 0,2) = 1,25 pour les autres.
En évaluation : uniquement des 1, le dropout ne modifie rien.
```

### Exercice 2 — Chercher le weight decay

Sur le problème de la leçon, comparez `weight_decay` égal à 0,001, 0,01 et 0,1 (sans dropout, 200 époques, Adam `lr=0.001`). Affichez la perte de validation pour chacun. Laquelle choisiriez-vous ?

```solution-python
import torch
from torch import nn
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = make_classification(n_samples=300, n_features=20, n_informative=5, flip_y=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.4, random_state=0, stratify=y)
sc = StandardScaler().fit(X_tr)
X_tr = torch.tensor(sc.transform(X_tr), dtype=torch.float32)
X_val = torch.tensor(sc.transform(X_val), dtype=torch.float32)
y_tr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
y_val = torch.tensor(y_val, dtype=torch.float32).unsqueeze(1)
critere = nn.BCEWithLogitsLoss()

for wd in (0.001, 0.01, 0.1):
    torch.manual_seed(0)
    m = nn.Sequential(nn.Linear(20, 256), nn.ReLU(), nn.Linear(256, 256), nn.ReLU(), nn.Linear(256, 1))
    opt = torch.optim.Adam(m.parameters(), lr=0.001, weight_decay=wd)
    for _ in range(200):
        opt.zero_grad()
        critere(m(X_tr), y_tr).backward()
        opt.step()
    with torch.no_grad():
        print(f"weight_decay {wd:<5} | perte val {critere(m(X_val), y_val).item():.3f}")
```

```text
weight_decay 0.001 | perte val 0.683
weight_decay 0.01  | perte val 0.490
weight_decay 0.1   | perte val 0.469
```

Une valeur trop faible ne suffit pas à empêcher la mémorisation. Parmi les trois, on retient 0,1, qui minimise la perte de validation, puis on affine autour : la valeur 0,05 utilisée dans la leçon donne 0,389, encore mieux. Au-delà d'un certain seuil, une valeur trop forte finit par empêcher le modèle d'apprendre (sous-apprentissage) : la recherche se fait toujours dans les deux sens.

### Exercice 3 — Le bug de la sauvegarde

Pourquoi ce code d'early stopping restaure-t-il toujours les poids de la **dernière** époque, et non ceux de la meilleure ?

```text
if perte_val < meilleure_perte:
    meilleure_perte = perte_val
    meilleurs_poids = modele.state_dict()
...
modele.load_state_dict(meilleurs_poids)
```

```solution-text
state_dict() renvoie des références vers les tenseurs du modèle, pas des copies. Quand
l'optimiseur modifie les poids aux époques suivantes, « meilleurs_poids » change avec eux.
Il faut une copie indépendante : meilleurs_poids = copy.deepcopy(modele.state_dict()).
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Images et séquences
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi un MLP n'est pas idéal pour les images

Une image en niveaux de gris est une grille de pixels ; une image en couleur en compte trois (rouge, vert, bleu), appelées **canaux**. Pour la donner à un MLP, il faut l'aplatir en un long vecteur, ce qui pose deux problèmes :

1. **Trop de paramètres** : une image couleur de 224 × 224 pixels compte 150 528 valeurs ; une seule couche dense de 1 000 neurones aurait plus de 150 millions de poids.
2. **La structure est perdue** : après aplatissement, le réseau ne « sait » plus que deux pixels sont voisins. Un motif (un bord, un coin, un œil) appris en haut à gauche doit être réappris s'il apparaît en bas à droite.

Les **réseaux de neurones convolutifs** (CNN, *Convolutional Neural Networks*) résolvent ces deux problèmes grâce à deux idées : la **connexion locale** (chaque neurone ne regarde qu'une petite zone) et le **partage des poids** (le même petit filtre est appliqué partout dans l'image).

## L'opération de convolution

Un **filtre** (ou **noyau**, *kernel*) est une petite grille de poids, par exemple 3 × 3. On le fait glisser sur l'image ; à chaque position, on multiplie les valeurs du filtre par les pixels qu'il recouvre et on additionne. Le résultat est une nouvelle grille, appelée **carte de caractéristiques** (*feature map*).

Construisons à la main une image de 6 × 6 pixels comportant un bord vertical (gauche sombre, droite claire) et un filtre qui détecte ce type de bord :

```python
import torch
import torch.nn.functional as F

image = torch.tensor([[0, 0, 0, 1, 1, 1]] * 6, dtype=torch.float32)
filtre = torch.tensor([[-1, 0, 1],
                       [-1, 0, 1],
                       [-1, 0, 1]], dtype=torch.float32)

# conv2d attend (lot, canaux, hauteur, largeur) pour l'image
# et (canaux_sortie, canaux_entree, h, l) pour le filtre
sortie = F.conv2d(image.reshape(1, 1, 6, 6), filtre.reshape(1, 1, 3, 3))
print(sortie.shape)
print(sortie[0, 0])
```

```text
torch.Size([1, 1, 4, 4])
tensor([[0., 3., 3., 0.],
        [0., 3., 3., 0.],
        [0., 3., 3., 0.],
        [0., 3., 3., 0.]])
```

La carte de sortie vaut 0 là où l'image est uniforme et 3 là où le filtre chevauche le bord : le filtre « s'allume » sur le motif qu'il recherche. Remarquez aussi que la sortie est plus petite (4 × 4) que l'entrée (6 × 6) : un filtre 3 × 3 ne peut pas se centrer sur les pixels du bord.

Dans un CNN, on ne dessine pas les filtres à la main : leurs valeurs sont des **poids appris** par descente de gradient. Les premières couches apprennent typiquement des détecteurs de bords et de textures, les suivantes combinent ces motifs en formes plus complexes.

> Techniquement, PyTorch calcule une **corrélation croisée** (le filtre n'est pas retourné, contrairement à la convolution mathématique). Comme les filtres sont appris, cela ne change rien en pratique, et tout le monde parle de convolution.

## nn.Conv2d : canaux, paramètres et formes

La couche `nn.Conv2d(canaux_entree, canaux_sortie, kernel_size)` contient `canaux_sortie` filtres, chacun s'étendant sur **tous** les canaux d'entrée. Chaque filtre produit une carte de sortie.

```python
import torch
from torch import nn

torch.manual_seed(0)
conv = nn.Conv2d(in_channels=3, out_channels=8, kernel_size=3)
print(conv.weight.shape)     # (filtres, canaux d'entrée, 3, 3)
print(conv.bias.shape)
print(sum(p.numel() for p in conv.parameters()))

images = torch.randn(4, 3, 32, 32)    # lot de 4 images couleur 32 x 32
print(conv(images).shape)
```

```text
torch.Size([8, 3, 3, 3])
torch.Size([8])
224
torch.Size([4, 8, 30, 30])
```

Cette couche n'a que 224 paramètres (8 filtres de 3 × 3 × 3, plus 8 biais), quelle que soit la taille de l'image. C'est tout l'intérêt du partage des poids.

## Padding et stride

Deux réglages contrôlent la taille de la sortie :

- le **padding** (remplissage) ajoute une bordure de zéros autour de l'image ; avec `padding=1` et un filtre 3 × 3, la sortie garde la taille de l'entrée ;
- le **stride** (pas) est le décalage du filtre entre deux positions ; un stride de 2 divise environ la taille par 2.

La taille de sortie (pour chaque dimension) se calcule ainsi, avec n la taille d'entrée, k la taille du filtre, p le padding et s le stride :

```text
sortie = (n + 2p − k) // s + 1
```

```python
import torch
from torch import nn

x = torch.randn(1, 1, 28, 28)
for k, p, s in [(3, 0, 1), (3, 1, 1), (5, 2, 1), (3, 1, 2)]:
    conv = nn.Conv2d(1, 1, kernel_size=k, padding=p, stride=s)
    attendu = (28 + 2 * p - k) // s + 1
    print(f"k={k} p={p} s={s} -> {tuple(conv(x).shape[2:])}, formule : {attendu}")
```

```text
k=3 p=0 s=1 -> (26, 26), formule : 26
k=3 p=1 s=1 -> (28, 28), formule : 28
k=5 p=2 s=1 -> (28, 28), formule : 28
k=3 p=1 s=2 -> (14, 14), formule : 14
```

## Le pooling

Le **pooling** (sous-échantillonnage) réduit la taille des cartes en résumant chaque petite zone par une seule valeur. Le plus courant est le **max pooling** 2 × 2 : on garde le maximum de chaque carré de 4 pixels, ce qui divise la hauteur et la largeur par 2. Il n'a aucun paramètre.

```python
import torch
from torch import nn

x = torch.tensor([[1., 3., 2., 0.],
                  [4., 2., 1., 1.],
                  [0., 1., 5., 6.],
                  [2., 2., 7., 3.]]).reshape(1, 1, 4, 4)
print(nn.MaxPool2d(2)(x)[0, 0])
print(nn.AvgPool2d(2)(x)[0, 0])
```

```text
tensor([[4., 2.],
        [2., 7.]])
tensor([[2.5000, 1.0000],
        [1.2500, 5.2500]])
```

Le pooling rend le réseau un peu plus tolérant aux petits décalages (le maximum d'une zone ne change pas si le motif bouge d'un pixel à l'intérieur) et réduit le coût de calcul des couches suivantes.

## L'architecture type d'un CNN

Un CNN classique alterne des blocs « convolution → activation → pooling », qui augmentent le nombre de canaux tout en réduisant la taille spatiale, puis termine par une ou deux couches denses qui produisent les scores des classes :

```python
import torch
from torch import nn

torch.manual_seed(0)
cnn = nn.Sequential(
    nn.Conv2d(1, 16, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 16 x 14 x 14
    nn.Conv2d(16, 32, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # 32 x 7 x 7
    nn.Flatten(),                                                             # 32 * 7 * 7 = 1568
    nn.Linear(32 * 7 * 7, 10),
)

x = torch.randn(2, 1, 28, 28)
for couche in cnn:
    x = couche(x)
    print(f"{couche.__class__.__name__:10s} -> {tuple(x.shape)}")
print("paramètres :", sum(p.numel() for p in cnn.parameters()))
```

```text
Conv2d     -> (2, 16, 28, 28)
ReLU       -> (2, 16, 28, 28)
MaxPool2d  -> (2, 16, 14, 14)
Conv2d     -> (2, 32, 14, 14)
ReLU       -> (2, 32, 14, 14)
MaxPool2d  -> (2, 32, 7, 7)
Flatten    -> (2, 1568)
Linear     -> (2, 10)
paramètres : 20490
```

Faire passer un faux lot couche par couche, comme ici, est la meilleure façon de vérifier les formes et de calculer la taille d'entrée de la première couche dense. Une erreur à cet endroit est le bug le plus fréquent lorsqu'on écrit un CNN :

```python
import torch
from torch import nn

cnn = nn.Sequential(nn.Conv2d(1, 8, 3), nn.ReLU(), nn.Flatten(), nn.Linear(8 * 28 * 28, 10))
print(cnn(torch.randn(2, 1, 28, 28)).shape)
```

```text
RuntimeError: addmm: mat1 and mat2 shapes cannot be multiplied (2x5408 and 6272x10)
```

Sans padding, la convolution 3 × 3 réduit l'image à 26 × 26 : il y a 8 × 26 × 26 = 5 408 valeurs, et non 8 × 28 × 28 = 6 272. Le message indique précisément la taille réellement obtenue (5 408), qu'il suffit de reporter dans `nn.Linear`.

> La couche `nn.LazyLinear(10)` déduit automatiquement sa taille d'entrée lors du premier passage. Elle évite ce calcul, mais savoir le faire reste indispensable pour comprendre son réseau.

## À retenir

- Un CNN exploite la structure des images : connexions locales et filtres partagés sur toute l'image.
- `nn.Conv2d(c_in, c_out, k)` contient `c_out` filtres de taille `c_in × k × k` ; les images sont des tenseurs `(N, C, H, W)`.
- Taille de sortie : `(n + 2p − k) // s + 1` ; `padding=1` avec `k=3` conserve la taille.
- Le max pooling 2 × 2 divise hauteur et largeur par 2, sans paramètre.
- Architecture type : blocs conv → ReLU → pooling, puis `Flatten` et couches denses.
- Vérifiez les formes en faisant passer un faux lot couche par couche.

## Exercices

### Exercice 1 — Calculer des formes

Une image de forme `(1, 3, 64, 64)` traverse `Conv2d(3, 16, 5)` (sans padding), puis `MaxPool2d(2)`, puis `Conv2d(16, 32, 3, padding=1, stride=2)`. Calculez la forme finale à la main, puis vérifiez.

```solution-python
import torch
from torch import nn

# 64 -> (64 - 5) + 1 = 60 -> pooling : 30 -> (30 + 2 - 3) // 2 + 1 = 15
reseau = nn.Sequential(nn.Conv2d(3, 16, 5), nn.MaxPool2d(2), nn.Conv2d(16, 32, 3, padding=1, stride=2))
print(reseau(torch.randn(1, 3, 64, 64)).shape)
```

```text
torch.Size([1, 32, 15, 15])
```

### Exercice 2 — Un détecteur de bords horizontaux

Créez une image 6 × 6 dont les trois premières lignes valent 0 et les trois dernières 1, puis un filtre 3 × 3 qui détecte un bord **horizontal** (passage du sombre au clair de haut en bas). Affichez la carte obtenue avec `F.conv2d`.

```solution-python
import torch
import torch.nn.functional as F

image = torch.tensor([[0.0] * 6] * 3 + [[1.0] * 6] * 3)
filtre = torch.tensor([[-1.0, -1.0, -1.0],
                       [0.0, 0.0, 0.0],
                       [1.0, 1.0, 1.0]])      # le filtre vertical, transposé
sortie = F.conv2d(image.reshape(1, 1, 6, 6), filtre.reshape(1, 1, 3, 3))
print(sortie[0, 0])
```

```text
tensor([[0., 0., 0., 0.],
        [3., 3., 3., 3.],
        [3., 3., 3., 3.],
        [0., 0., 0., 0.]])
```

### Exercice 3 — Compter les paramètres

Combien de paramètres compte `nn.Conv2d(32, 64, kernel_size=3)` ? Comparez avec une couche dense reliant une entrée de 32 × 8 × 8 valeurs à une sortie de 64 × 6 × 6 valeurs (la même taille de sortie que la convolution sur une entrée 8 × 8).

```solution-python
import torch
from torch import nn

conv = nn.Conv2d(32, 64, kernel_size=3)
print(sum(p.numel() for p in conv.parameters()))          # 64 * 32 * 3 * 3 + 64

n_in, n_out = 32 * 8 * 8, 64 * 6 * 6
print(n_in * n_out + n_out)                               # couche dense équivalente
```

```text
18496
4720896
```

La convolution a environ 255 fois moins de paramètres que la couche dense : c'est l'effet combiné des connexions locales et du partage des poids.
"""

M4_L2 = r"""
## Le jeu de données : des chiffres manuscrits en 8 × 8

scikit-learn fournit, sans téléchargement, un petit jeu d'images de chiffres manuscrits : `load_digits`. Chaque image fait 8 × 8 pixels en niveaux de gris, avec des valeurs entières de 0 (blanc) à 16 (noir), et représente un chiffre de 0 à 9.

```python
from sklearn.datasets import load_digits
import numpy as np

digits = load_digits()
print(digits.images.shape, digits.target.shape)
print("valeurs de", digits.images.min(), "à", digits.images.max())
print("exemples par classe :", np.bincount(digits.target))

# Affichage d'une image en caractères : plus le pixel est foncé, plus le caractère est dense
image, chiffre = digits.images[0], digits.target[0]
print("chiffre :", chiffre)
for ligne in image:
    print("".join(" .:#"[int(v) // 5] for v in ligne))
```

```text
(1797, 8, 8) (1797,)
valeurs de 0.0 à 16.0
exemples par classe : [178 182 177 183 181 182 181 179 174 180]
chiffre : 0
  .:.   
  :#:#. 
  #  :. 
  :  .. 
 ..  .. 
  :  :. 
  :.::  
  .::   
```

Avec 1 797 images seulement, c'est un jeu modeste, mais idéal pour apprendre : l'entraînement d'un CNN prend quelques secondes sur un processeur.

## Préparer les tenseurs

Trois transformations sont nécessaires :

1. diviser par 16 pour ramener les pixels entre 0 et 1 ;
2. ajouter la dimension des canaux : `(N, 8, 8)` devient `(N, 1, 8, 8)` ;
3. convertir les étiquettes en `int64` pour `CrossEntropyLoss`.

```python
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
print(X_tr.shape, X_te.shape, X_tr.dtype, y_tr.dtype)
print(f"{X_tr.min().item():.1f} {X_tr.max().item():.1f}")
```

```text
torch.Size([1347, 1, 8, 8]) torch.Size([450, 1, 8, 8]) torch.float32 torch.int64
0.0 1.0
```

`train_test_split` accepte directement des tenseurs PyTorch. L'option `stratify=y` garantit la même proportion de chaque chiffre dans les deux jeux.

## Le modèle

Les images étant très petites, deux blocs de convolution suffisent : 8 × 8 → 4 × 4 → 2 × 2. Nous écrivons le réseau sous forme de classe, en séparant la partie « extraction de caractéristiques » (convolutions) de la partie « classification » (couches denses).

```python
import torch
from torch import nn

class PetitCNN(nn.Module):
    def __init__(self, n_classes=10):
        super().__init__()
        self.caracteristiques = nn.Sequential(
            nn.Conv2d(1, 16, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),    # 16 x 4 x 4
            nn.Conv2d(16, 32, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 32 x 2 x 2
        )
        self.classifieur = nn.Sequential(nn.Flatten(), nn.Linear(32 * 2 * 2, n_classes))

    def forward(self, x):
        return self.classifieur(self.caracteristiques(x))

torch.manual_seed(0)
modele = PetitCNN()
print(modele(torch.zeros(5, 1, 8, 8)).shape)
print("paramètres :", sum(p.numel() for p in modele.parameters()))
```

```text
torch.Size([5, 10])
paramètres : 6090
```

## Entraîner et évaluer

Le programme complet reprend la boucle par mini-lots du module 3. Il affiche, toutes les deux époques, la perte moyenne d'entraînement et la précision sur le jeu de test.

```python
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

g = torch.Generator().manual_seed(0)
loader = DataLoader(TensorDataset(X_tr, y_tr), batch_size=64, shuffle=True, generator=g)

torch.manual_seed(0)
modele = nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(), nn.Linear(128, 10),
)
critere = nn.CrossEntropyLoss()
opt = torch.optim.Adam(modele.parameters(), lr=0.003)

for epoque in range(1, 11):
    modele.train()
    total = 0.0
    for xb, yb in loader:
        opt.zero_grad()
        perte = critere(modele(xb), yb)
        perte.backward()
        opt.step()
        total += perte.item() * len(xb)
    if epoque % 2 == 0:
        modele.eval()
        with torch.no_grad():
            precision = (modele(X_te).argmax(dim=1) == y_te).float().mean().item()
        print(f"époque {epoque:2d} | perte train {total / len(X_tr):.3f} | précision test {precision:.3f}")
```

```text
époque  2 | perte train 1.617 | précision test 0.778
époque  4 | perte train 0.379 | précision test 0.904
époque  6 | perte train 0.207 | précision test 0.949
époque  8 | perte train 0.139 | précision test 0.962
époque 10 | perte train 0.093 | précision test 0.973
```

Avec à peine plus de 6 000 paramètres et dix époques, le réseau reconnaît la grande majorité des chiffres du jeu de test.

> Ici, le jeu de test sert à suivre l'apprentissage pour garder l'exemple court. Dans un vrai projet, on suivrait un jeu de **validation** et l'on réserverait le test à la mesure finale (c'est ce que fait le mini-projet du module 5).

## Comparer avec un MLP et tester les décalages

Comparons ce CNN à un MLP de taille similaire, puis mettons les deux à l'épreuve sur des images de test **décalées d'un pixel vers la droite** (`torch.roll` fait glisser les pixels ; la colonne qui sort d'un côté réapparaît de l'autre).

```python
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

def entrainer(modele, epoques=10):
    g = torch.Generator().manual_seed(0)
    loader = DataLoader(TensorDataset(X_tr, y_tr), batch_size=64, shuffle=True, generator=g)
    opt = torch.optim.Adam(modele.parameters(), lr=0.003)
    critere = nn.CrossEntropyLoss()
    for _ in range(epoques):
        modele.train()
        for xb, yb in loader:
            opt.zero_grad()
            critere(modele(xb), yb).backward()
            opt.step()
    modele.eval()
    return modele

def precision(modele, X, y):
    with torch.no_grad():
        return (modele(X).argmax(dim=1) == y).float().mean().item()

torch.manual_seed(0)
cnn = entrainer(nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(), nn.Linear(128, 10)))
torch.manual_seed(0)
mlp = entrainer(nn.Sequential(nn.Flatten(), nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10)))

X_decale = torch.roll(X_te, shifts=1, dims=3)          # dims=3 : la largeur
for nom, m in (("CNN", cnn), ("MLP", mlp)):
    n_params = sum(p.numel() for p in m.parameters())
    print(f"{nom} | {n_params:5d} paramètres | test {precision(m, X_te, y_te):.3f}"
          f" | test décalé {precision(m, X_decale, y_te):.3f}")
```

```text
CNN |  6090 paramètres | test 0.973 | test décalé 0.573
MLP |  9610 paramètres | test 0.960 | test décalé 0.449
```

Trois enseignements :

- sur les images d'origine, le CNN fait un peu mieux que le MLP avec moins de paramètres ;
- un décalage d'un seul pixel fait chuter les **deux** modèles : sur des images de 8 × 8, un pixel représente un huitième de la largeur, et les chiffres de ce jeu sont toujours centrés de la même façon ;
- le CNN résiste nettement mieux, grâce à ses filtres partagés et au pooling, mais il n'est pas magiquement invariant aux décalages.

Pour qu'un modèle tolère ces variations, il faut lui en montrer pendant l'entraînement : c'est l'**augmentation de données**, que vous mettrez en œuvre dans l'exercice 3.

## Analyser les erreurs

La précision globale ne dit pas **quelles** erreurs le modèle commet. La **matrice de confusion** de scikit-learn croise classes réelles et classes prédites :

```python
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

g = torch.Generator().manual_seed(0)
loader = DataLoader(TensorDataset(X_tr, y_tr), batch_size=64, shuffle=True, generator=g)
torch.manual_seed(0)
modele = nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(), nn.Linear(128, 10))
opt = torch.optim.Adam(modele.parameters(), lr=0.003)
critere = nn.CrossEntropyLoss()
for _ in range(10):
    for xb, yb in loader:
        opt.zero_grad()
        critere(modele(xb), yb).backward()
        opt.step()

modele.eval()
with torch.no_grad():
    pred = modele(X_te).argmax(dim=1)
cm = confusion_matrix(y_te.numpy(), pred.numpy())
print(cm)
erreurs = [(cm[i, j], i, j) for i in range(10) for j in range(10) if i != j and cm[i, j] > 0]
for n, vrai, predit in sorted(erreurs, reverse=True)[:3]:
    print(f"{n} fois un {vrai} pris pour un {predit}")
```

```text
[[45  0  0  0  0  0  0  0  0  0]
 [ 0 46  0  0  0  0  0  0  0  0]
 [ 0  2 42  0  0  0  0  0  0  0]
 [ 0  0  0 45  0  0  0  1  0  0]
 [ 0  0  0  0 43  0  0  0  1  1]
 [ 0  0  0  1  0 45  0  0  0  0]
 [ 0  1  0  0  0  0 44  0  0  0]
 [ 0  0  0  0  0  0  0 45  0  0]
 [ 0  2  0  0  0  1  0  1 39  0]
 [ 0  1  0  0  0  0  0  0  0 44]]
2 fois un 8 pris pour un 1
2 fois un 2 pris pour un 1
1 fois un 9 pris pour un 1
```

Chaque ligne correspond à une classe réelle, chaque colonne à une classe prédite : la diagonale compte les bonnes réponses, le reste les confusions. Sur cet exemple, la colonne du 1 attire la plupart des erreurs : des 8, des 2 et un 9 ont été pris pour des 1. C'est ce type d'analyse qui guide la suite : plus d'exemples des classes confondues, augmentation de données ciblée, ou modèle un peu plus riche.

## À retenir

- Les images entrent dans un CNN sous la forme `(N, canaux, hauteur, largeur)`, normalisées (ici entre 0 et 1).
- Une architecture claire sépare l'extraction de caractéristiques (convolutions) et la classification (couches denses).
- À taille comparable, un CNN exploite mieux la structure des images qu'un MLP.
- Un CNN tolère mieux les petits décalages, sans y être insensible : l'augmentation de données complète l'architecture.
- La matrice de confusion révèle quelles classes sont confondues.

## Exercices

### Exercice 1 — Un CNN plus large

Modifiez le modèle de la leçon pour utiliser 32 puis 64 filtres (au lieu de 16 et 32) et ajoutez une couche `nn.Dropout(0.3)` juste avant la couche linéaire finale. Quelle doit être la taille d'entrée de cette couche linéaire ? Vérifiez avec un faux lot.

```solution-python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Sequential(
    nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),     # 32 x 4 x 4
    nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),    # 64 x 2 x 2
    nn.Flatten(), nn.Dropout(0.3), nn.Linear(64 * 2 * 2, 10),       # 256 entrées
)
print(modele(torch.zeros(3, 1, 8, 8)).shape)
```

```text
torch.Size([3, 10])
```

### Exercice 2 — Probabilités d'une prédiction

Après l'entraînement, comment obtenir les trois chiffres les plus probables pour une seule image `X_te[0]`, avec leurs probabilités ? Écrivez les lignes nécessaires (en supposant `modele` entraîné).

```solution-text
modele.eval()
with torch.no_grad():
    logits = modele(X_te[0].unsqueeze(0))        # (1, 1, 8, 8) : un lot d'une image
    probas = torch.softmax(logits, dim=1)[0]     # 10 probabilités qui somment à 1
    valeurs, classes = probas.topk(3)            # les 3 plus grandes et leurs indices
for p, c in zip(valeurs, classes):
    print(f"chiffre {c.item()} : {p.item():.3f}")
```

### Exercice 3 — Augmentation de données

Entraînez le CNN de la leçon pendant 20 époques en décalant **chaque lot** d'entraînement d'un pixel au hasard (−1, 0 ou +1) horizontalement et verticalement, avec `torch.roll`. Comparez ensuite la précision sur le test d'origine et sur le test décalé d'un pixel vers la droite.

```solution-python
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)

g = torch.Generator().manual_seed(0)
loader = DataLoader(TensorDataset(X_tr, y_tr), batch_size=64, shuffle=True, generator=g)
torch.manual_seed(0)
modele = nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(), nn.Linear(128, 10))
opt = torch.optim.Adam(modele.parameters(), lr=0.003)
critere = nn.CrossEntropyLoss()

for _ in range(20):
    modele.train()
    for xb, yb in loader:
        dx, dy = torch.randint(-1, 2, (2,), generator=g).tolist()   # décalage aléatoire
        xb = torch.roll(xb, shifts=(dy, dx), dims=(2, 3))
        opt.zero_grad()
        critere(modele(xb), yb).backward()
        opt.step()

modele.eval()
with torch.no_grad():
    for nom, Xe in (("test", X_te), ("test décalé", torch.roll(X_te, shifts=1, dims=3))):
        print(f"{nom:12s} {(modele(Xe).argmax(dim=1) == y_te).float().mean().item():.3f}")
```

```text
test         0.956
test décalé  0.940
```

La précision sur les images décalées remonte fortement par rapport au CNN entraîné sans augmentation, au prix d'une très légère baisse possible sur les images d'origine : le modèle a appris que la position exacte du chiffre importe peu.
"""

M4_L3 = r"""
## Les données séquentielles

Beaucoup de données sont des **séquences** dont l'ordre compte : une série de mesures dans le temps (températures, ventes, capteurs), un signal audio, une phrase (suite de mots). Un MLP traite ses entrées comme un ensemble sans ordre et exige une longueur fixe ; un CNN repère des motifs locaux. Les **réseaux récurrents** (RNN, *Recurrent Neural Networks*) ont été conçus pour lire une séquence **pas à pas**, en gardant une mémoire de ce qu'ils ont déjà vu.

Dans PyTorch, un lot de séquences est un tenseur à trois dimensions. Avec l'option `batch_first=True`, que nous utiliserons toujours, la forme est :

```text
(taille_du_lot, longueur_de_la_sequence, caracteristiques_par_pas)
```

Une série de températures horaires sur 24 heures, pour 32 villes, a ainsi la forme `(32, 24, 1)` ; si l'on mesure aussi l'humidité et le vent, `(32, 24, 3)`.

## Le principe d'un RNN

À chaque pas de temps t, un RNN combine l'entrée courante x_t et son **état caché** précédent h_(t−1) pour produire un nouvel état :

```text
h_t = tanh(W_ih · x_t + b_ih + W_hh · h_(t−1) + b_hh)
```

Les **mêmes** poids sont utilisés à chaque pas : comme le filtre d'un CNN partagé dans l'espace, le RNN partage ses poids dans le temps. L'état caché final résume toute la séquence. Vérifions que `nn.RNN` fait exactement ce calcul :

```python
import torch
from torch import nn

torch.manual_seed(0)
rnn = nn.RNN(input_size=1, hidden_size=4, batch_first=True)
x = torch.randn(2, 5, 1)                  # 2 séquences de 5 pas, 1 valeur par pas

sorties, h_n = rnn(x)
print(sorties.shape)                      # l'état caché à chaque pas
print(h_n.shape)                          # l'état final : (couches, lot, hidden)

# Le même calcul écrit à la main
h = torch.zeros(2, 4)
for t in range(5):
    h = torch.tanh(x[:, t] @ rnn.weight_ih_l0.T + rnn.bias_ih_l0 + h @ rnn.weight_hh_l0.T + rnn.bias_hh_l0)
print(torch.allclose(h, h_n[0], atol=1e-6))
```

```text
torch.Size([2, 5, 4])
torch.Size([1, 2, 4])
True
```

`sorties` contient l'état caché à **chaque** pas (utile pour étiqueter chaque élément d'une séquence) ; `h_n` contient seulement le **dernier** état (utile pour résumer la séquence entière). Pour une couche unique, `sorties[:, -1]` et `h_n[0]` sont identiques.

## La mémoire courte des RNN simples

En pratique, un RNN simple a du mal à retenir une information sur de nombreux pas. Lors de la rétropropagation à travers le temps, le gradient est multiplié à chaque pas par des facteurs souvent inférieurs à 1 : il s'amenuise exponentiellement. C'est le problème de la **disparition du gradient** (*vanishing gradient*) : les premiers pas d'une longue séquence n'influencent presque plus l'apprentissage. Le phénomène inverse, l'**explosion du gradient**, se combat en plafonnant la norme des gradients avec `torch.nn.utils.clip_grad_norm_`.

## LSTM et GRU

Le **LSTM** (*Long Short-Term Memory*) ajoute à l'état caché une **cellule mémoire** et trois **portes** (des sigmoïdes qui valent entre 0 et 1) :

| Porte | Rôle |
|---|---|
| Porte d'oubli (*forget gate*) | Décide quelle part de la mémoire conserver |
| Porte d'entrée (*input gate*) | Décide quelle nouvelle information écrire dans la mémoire |
| Porte de sortie (*output gate*) | Décide quelle part de la mémoire exposer dans l'état caché |

La cellule mémoire est mise à jour par des additions plutôt que par des multiplications répétées, ce qui laisse le gradient circuler bien plus loin dans le temps. Le **GRU** (*Gated Recurrent Unit*) est une variante plus légère, à deux portes, souvent aussi performante.

```python
import torch
from torch import nn

torch.manual_seed(0)
lstm = nn.LSTM(input_size=3, hidden_size=8, num_layers=2, batch_first=True)
gru = nn.GRU(input_size=3, hidden_size=8, batch_first=True)
x = torch.randn(4, 10, 3)

sorties, (h_n, c_n) = lstm(x)            # le LSTM renvoie aussi l'état de la cellule
print(sorties.shape, h_n.shape, c_n.shape)
sorties_gru, h_gru = gru(x)
print(sorties_gru.shape, h_gru.shape)

for nom, m in (("RNN", nn.RNN(3, 8)), ("GRU", gru), ("LSTM 1 couche", nn.LSTM(3, 8))):
    print(nom, sum(p.numel() for p in m.parameters()))
```

```text
torch.Size([4, 10, 8]) torch.Size([2, 4, 8]) torch.Size([2, 4, 8])
torch.Size([4, 10, 8]) torch.Size([1, 4, 8])
RNN 104
GRU 312
LSTM 1 couche 416
```

Avec `num_layers=2`, deux LSTM sont empilés : `h_n` contient alors un état final par couche, et `h_n[-1]` est celui de la dernière couche. Le LSTM a quatre fois plus de paramètres qu'un RNN simple de même taille (quatre jeux de poids : trois portes et la mise à jour de la cellule), le GRU trois fois plus.

## Prévoir la suite d'une série temporelle

Passons à un cas concret : prévoir la valeur suivante d'une série synthétique, somme de deux oscillations de périodes différentes plus un bruit aléatoire. On découpe la série en **fenêtres glissantes** de 30 valeurs ; la cible est la valeur qui suit chaque fenêtre. On sépare entraînement et test **dans le temps** (le début pour apprendre, la fin pour tester), jamais au hasard, pour ne pas utiliser le futur afin de prédire le passé.

```python
import math
import torch
from torch import nn

torch.manual_seed(0)
t = torch.arange(400, dtype=torch.float32)
serie = torch.sin(2 * math.pi * t / 40) + 0.5 * torch.sin(2 * math.pi * t / 13) + 0.1 * torch.randn(400)

L = 30
X = torch.stack([serie[i:i + L] for i in range(len(serie) - L)]).unsqueeze(-1)   # (370, 30, 1)
y = serie[L:].unsqueeze(-1)                                                       # (370, 1)
X_tr, y_tr, X_te, y_te = X[:300], y[:300], X[300:], y[300:]                       # découpage temporel
print(X.shape, y.shape)

class Prevision(nn.Module):
    def __init__(self, hidden=32):
        super().__init__()
        self.lstm = nn.LSTM(1, hidden, batch_first=True)
        self.sortie = nn.Linear(hidden, 1)

    def forward(self, x):
        sorties, _ = self.lstm(x)
        return self.sortie(sorties[:, -1])        # état du dernier pas -> prévision

torch.manual_seed(0)
modele = Prevision()
critere = nn.MSELoss()
opt = torch.optim.Adam(modele.parameters(), lr=0.01)
for epoque in range(1, 201):
    modele.train()
    opt.zero_grad()
    perte = critere(modele(X_tr), y_tr)
    perte.backward()
    opt.step()
    if epoque % 50 == 0:
        modele.eval()
        with torch.no_grad():
            print(f"époque {epoque} | MSE train {perte.item():.4f} | MSE test {critere(modele(X_te), y_te).item():.4f}")

naif = critere(X_te[:, -1], y_te).item()          # prévoir « comme la dernière valeur »
print(f"référence naïve (dernière valeur) : {naif:.4f}")
```

```text
torch.Size([370, 30, 1]) torch.Size([370, 1])
époque 50 | MSE train 0.0259 | MSE test 0.0473
époque 100 | MSE train 0.0155 | MSE test 0.0252
époque 150 | MSE train 0.0102 | MSE test 0.0193
époque 200 | MSE train 0.0142 | MSE test 0.0204
référence naïve (dernière valeur) : 0.0639
```

Le bruit ajouté a une variance de 0,01 (écart-type 0,1) : aucune méthode ne peut descendre durablement sous une MSE d'environ 0,01 sur ces données. Le LSTM s'en approche nettement, alors que la **référence naïve**, qui répète la dernière valeur connue, fait environ trois fois pire. Comparez toujours un modèle de séries temporelles à une telle référence : un réseau complexe qui ne la bat pas n'apporte rien.

> Pour des séries réelles, normalisez la série (avec la moyenne et l'écart-type de la partie entraînement), et n'oubliez pas que le découpage doit respecter l'ordre du temps.

## Classer des séquences

Le même schéma sert à **classer** une séquence entière : on donne l'état caché final à une couche de sortie. Exemple : décider si la somme d'une séquence de 20 nombres aléatoires est positive. Le réseau doit, pour cela, accumuler l'information sur toute la séquence.

```python
import torch
from torch import nn

torch.manual_seed(0)
X = torch.randn(1000, 20, 1)
y = (X.sum(dim=(1, 2)) > 0).float().unsqueeze(1)
X_tr, y_tr, X_te, y_te = X[:800], y[:800], X[800:], y[800:]

class ClasseurSequence(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(1, 16, batch_first=True)
        self.sortie = nn.Linear(16, 1)

    def forward(self, x):
        _, (h_n, _) = self.lstm(x)
        return self.sortie(h_n[-1])               # état final de la dernière couche

torch.manual_seed(0)
modele = ClasseurSequence()
opt = torch.optim.Adam(modele.parameters(), lr=0.01)
critere = nn.BCEWithLogitsLoss()
for epoque in range(1, 101):
    opt.zero_grad()
    perte = critere(modele(X_tr), y_tr)
    perte.backward()
    opt.step()
    if epoque % 25 == 0:
        with torch.no_grad():
            prec = ((modele(X_te) > 0).float() == y_te).float().mean().item()
        print(f"époque {epoque:3d} | perte {perte.item():.3f} | précision test {prec:.3f}")
```

```text
époque  25 | perte 0.370 | précision test 0.920
époque  50 | perte 0.147 | précision test 0.965
époque  75 | perte 0.091 | précision test 0.950
époque 100 | perte 0.062 | précision test 0.955
```

Pour du texte, chaque mot est d'abord transformé en vecteur par une couche `nn.Embedding(taille_vocabulaire, dimension)`, puis la séquence de vecteurs passe dans le LSTM de la même manière. Les séquences de longueurs différentes sont complétées (*padding*) à une longueur commune, ou regroupées avec les utilitaires de `torch.nn.utils.rnn`.

## À retenir

- Un lot de séquences a la forme `(lot, longueur, caractéristiques)` avec `batch_first=True`.
- Un RNN met à jour un état caché à chaque pas, avec les mêmes poids à chaque pas.
- `sorties` contient l'état à chaque pas ; `h_n` (et `c_n` pour un LSTM) l'état final.
- Les RNN simples oublient vite (disparition du gradient) ; LSTM et GRU, grâce à leurs portes, retiennent bien plus longtemps.
- Séries temporelles : fenêtres glissantes, découpage dans l'ordre du temps, comparaison à une référence naïve.

## Exercices

### Exercice 1 — Lire les formes

Un `nn.LSTM(input_size=5, hidden_size=12, num_layers=3, batch_first=True)` reçoit un lot de forme `(8, 50, 5)`. Donnez les formes de `sorties`, `h_n` et `c_n`, puis vérifiez.

```solution-python
import torch
from torch import nn

lstm = nn.LSTM(input_size=5, hidden_size=12, num_layers=3, batch_first=True)
sorties, (h_n, c_n) = lstm(torch.randn(8, 50, 5))
print(sorties.shape)    # (lot, longueur, hidden) : la dernière couche à chaque pas
print(h_n.shape)        # (couches, lot, hidden)
print(c_n.shape)
```

```text
torch.Size([8, 50, 12])
torch.Size([3, 8, 12])
torch.Size([3, 8, 12])
```

### Exercice 2 — Remplacer le LSTM par un GRU

Reprenez le classifieur de séquences de la leçon avec un `nn.GRU` de 16 neurones cachés. Attention : un GRU ne renvoie pas de cellule mémoire. Affichez la précision de test après 100 époques.

```solution-python
import torch
from torch import nn

torch.manual_seed(0)
X = torch.randn(1000, 20, 1)
y = (X.sum(dim=(1, 2)) > 0).float().unsqueeze(1)
X_tr, y_tr, X_te, y_te = X[:800], y[:800], X[800:], y[800:]

class ClasseurGRU(nn.Module):
    def __init__(self):
        super().__init__()
        self.gru = nn.GRU(1, 16, batch_first=True)
        self.sortie = nn.Linear(16, 1)

    def forward(self, x):
        _, h_n = self.gru(x)                      # pas de tuple (h_n, c_n) pour un GRU
        return self.sortie(h_n[-1])

torch.manual_seed(0)
modele = ClasseurGRU()
opt = torch.optim.Adam(modele.parameters(), lr=0.01)
critere = nn.BCEWithLogitsLoss()
for _ in range(100):
    opt.zero_grad()
    critere(modele(X_tr), y_tr).backward()
    opt.step()
with torch.no_grad():
    print(f"précision test : {((modele(X_te) > 0).float() == y_te).float().mean().item():.3f}")
```

```text
précision test : 0.970
```

### Exercice 3 — Découpage temporel

Un collègue prépare des fenêtres glissantes sur trois ans de ventes quotidiennes, puis les répartit avec `train_test_split(..., shuffle=True)`. Ses scores de test sont excellents mais le modèle déçoit en production. Expliquez.

```solution-text
Avec un mélange aléatoire, des fenêtres de test se trouvent entre des fenêtres d'entraînement
qui les chevauchent presque entièrement (elles partagent 29 valeurs sur 30) : le modèle a
pratiquement vu les réponses. Le test mesure alors une interpolation facile, pas une vraie prévision.
Il faut découper dans l'ordre du temps : entraînement sur le passé, test sur la période suivante,
et idéalement laisser un écart entre les deux pour éviter les fenêtres qui se chevauchent.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Du modèle au projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi sauvegarder ?

Un entraînement peut durer des heures, voire des jours. Il faut pouvoir en conserver le résultat pour s'en servir plus tard (dans une application, une API, un autre programme), le partager, ou reprendre un entraînement interrompu. PyTorch propose pour cela un mécanisme simple, fondé sur le **state_dict**.

## Le state_dict

Le `state_dict` d'un modèle est un dictionnaire ordonné qui associe le nom de chaque paramètre (et de chaque *buffer*, comme les moyennes mémorisées d'une normalisation par lot) à son tenseur :

```python
import torch
from torch import nn

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.BatchNorm1d(8), nn.Linear(8, 3))
for nom, tenseur in modele.state_dict().items():
    print(f"{nom:22s} {tuple(tenseur.shape)}")
```

```text
0.weight               (8, 4)
0.bias                 (8,)
2.weight               (8,)
2.bias                 (8,)
2.running_mean         (8,)
2.running_var          (8,)
2.num_batches_tracked  ()
3.weight               (3, 8)
3.bias                 (3,)
```

Il ne contient **que des tenseurs**, pas le code du modèle. Pour recharger les poids, il faudra donc recréer la même architecture, puis y verser le `state_dict`.

## Sauvegarder et recharger les poids

La méthode recommandée :

1. `torch.save(modele.state_dict(), chemin)` pour sauvegarder ;
2. recréer le modèle avec le même code, puis `modele.load_state_dict(torch.load(chemin, weights_only=True))` ;
3. appeler `modele.eval()` avant de prédire.

```python
import os
import tempfile
import torch
from torch import nn

def creer_modele():
    return nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3))

torch.manual_seed(0)
modele = creer_modele()
x = torch.randn(2, 4)

with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "modele.pt")
    torch.save(modele.state_dict(), chemin)
    print("fichier créé :", os.path.exists(chemin))

    torch.manual_seed(123)
    recharge = creer_modele()                 # poids aléatoires différents
    print("avant chargement, mêmes sorties ?", torch.equal(modele(x), recharge(x)))
    recharge.load_state_dict(torch.load(chemin, weights_only=True))
    recharge.eval()
    print("après chargement, mêmes sorties ?", torch.equal(modele(x), recharge(x)))
```

```text
fichier créé : True
avant chargement, mêmes sorties ? False
après chargement, mêmes sorties ? True
```

Les exemples de cette leçon écrivent dans un dossier temporaire (`tempfile.TemporaryDirectory`) qui est supprimé à la fin ; dans vos projets, vous utiliserez un chemin ordinaire comme `"modeles/classifieur.pt"`. Les extensions `.pt` et `.pth` sont les plus courantes.

> Isolez la construction du modèle dans une fonction ou une classe (`creer_modele()`, `PetitCNN`) : c'est elle qui permet de recréer exactement la même architecture au moment du chargement.

Si l'architecture ne correspond pas, `load_state_dict` refuse de charger et explique pourquoi :

```python
import os
import tempfile
import torch
from torch import nn

with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "modele.pt")
    torch.save(nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3)).state_dict(), chemin)
    autre = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 3))   # 16 au lieu de 8
    autre.load_state_dict(torch.load(chemin, weights_only=True))
```

```text
RuntimeError: Error(s) in loading state_dict for Sequential:
	size mismatch for 0.weight: copying a param with shape torch.Size([8, 4]) from checkpoint, the shape in current model is torch.Size([16, 4]).
	size mismatch for 0.bias: copying a param with shape torch.Size([8]) from checkpoint, the shape in current model is torch.Size([16]).
	size mismatch for 2.weight: copying a param with shape torch.Size([3, 8]) from checkpoint, the shape in current model is torch.Size([3, 16]).
```

## Sécurité : weights_only

Le format de `torch.save` repose sur **pickle**, le mécanisme de sérialisation de Python. Or charger un fichier pickle peut **exécuter du code arbitraire** contenu dans ce fichier. L'option `weights_only=True` limite le chargement aux tenseurs et aux types simples (dictionnaires, listes, nombres, chaînes) ; depuis PyTorch 2.6, c'est la valeur par défaut de `torch.load`.

> Ne chargez jamais avec `weights_only=False` un fichier dont vous ne connaissez pas la provenance. C'est aussi une raison de préférer la sauvegarde du `state_dict` à celle du modèle complet (`torch.save(modele)`), qui exige ce mode moins sûr pour être rechargée et dépend en plus de l'emplacement exact de votre code.

## Les checkpoints : reprendre un entraînement

Pour pouvoir **reprendre** un entraînement interrompu, les poids ne suffisent pas : il faut aussi l'état de l'optimiseur (Adam conserve, pour chaque paramètre, des moyennes de ses gradients passés), le numéro de l'époque et toute information utile. On regroupe tout dans un dictionnaire appelé **checkpoint** (point de sauvegarde). Vérifions qu'un entraînement interrompu puis repris donne exactement le même résultat qu'un entraînement d'une traite :

```python
import os
import tempfile
import torch
from torch import nn

torch.manual_seed(0)
X, y = torch.randn(64, 4), torch.randn(64, 1)
critere = nn.MSELoss()

def creer():
    torch.manual_seed(1)
    modele = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 1))
    return modele, torch.optim.Adam(modele.parameters(), lr=0.01)

def entrainer(modele, opt, n):
    for _ in range(n):
        opt.zero_grad()
        critere(modele(X), y).backward()
        opt.step()

# A. Vingt étapes d'une traite
modele_a, opt_a = creer()
entrainer(modele_a, opt_a, 20)

# B. Dix étapes, sauvegarde, puis reprise dans de nouveaux objets
modele_b, opt_b = creer()
entrainer(modele_b, opt_b, 10)
with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "checkpoint.pt")
    torch.save({"epoque": 10,
                "modele": modele_b.state_dict(),
                "optimiseur": opt_b.state_dict()}, chemin)

    modele_c, opt_c = creer()
    ckpt = torch.load(chemin, weights_only=True)
    modele_c.load_state_dict(ckpt["modele"])
    opt_c.load_state_dict(ckpt["optimiseur"])
    print("reprise à l'époque", ckpt["epoque"])
    entrainer(modele_c, opt_c, 10)

with torch.no_grad():
    print(f"perte A : {critere(modele_a(X), y).item():.6f}")
    print(f"perte C : {critere(modele_c(X), y).item():.6f}")
print("poids identiques :", all(torch.allclose(p, q) for p, q in zip(modele_a.parameters(), modele_c.parameters())))
```

```text
reprise à l'époque 10
perte A : 0.507563
perte C : 0.507563
poids identiques : True
```

Si l'on avait rechargé seulement les poids, l'optimiseur Adam serait reparti de zéro et la trajectoire aurait été différente. Dans un vrai projet, on sauvegarde un checkpoint à chaque nouvelle meilleure perte de validation (c'est une forme d'early stopping « sur disque ») et parfois à intervalles réguliers.

## Sauvegarder aussi la préparation des données

Un modèle seul est inutilisable si l'on a perdu **la façon de préparer ses entrées** : moyennes et écarts-types de normalisation, liste des classes, taille des images… Rangez ces informations dans le même checkpoint, sous forme de tenseurs ou de types simples (compatibles avec `weights_only=True`) :

```python
import os
import tempfile
import torch
from torch import nn

torch.manual_seed(0)
X_brut = torch.randn(200, 3) * torch.tensor([10.0, 0.5, 300.0]) + torch.tensor([50.0, 2.0, 1000.0])
moyenne, ecart = X_brut.mean(dim=0), X_brut.std(dim=0)
modele = nn.Linear(3, 2)

with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "classifieur.pt")
    torch.save({
        "modele": modele.state_dict(),
        "moyenne": moyenne,
        "ecart": ecart,
        "classes": ["refusé", "accepté"],
    }, chemin)

    ckpt = torch.load(chemin, weights_only=True)
    m = nn.Linear(3, 2)
    m.load_state_dict(ckpt["modele"])
    m.eval()

    nouveau = torch.tensor([[55.0, 2.1, 950.0]])
    with torch.no_grad():
        probas = torch.softmax(m((nouveau - ckpt["moyenne"]) / ckpt["ecart"]), dim=1)[0]
    print(ckpt["classes"])
    print(probas.round(decimals=3))
```

```text
['refusé', 'accepté']
tensor([0.7050, 0.2950])
```

Ce modèle n'est pas entraîné (ses probabilités n'ont pas de sens) : l'exemple montre seulement **ce qu'il faut sauvegarder** pour que la prédiction de demain applique exactement la même préparation qu'aujourd'hui.

## Prédire en production

Une fonction de prédiction propre regroupe toutes les bonnes pratiques vues dans la formation :

```python
import torch
from torch import nn

@torch.no_grad()                                   # décorateur : tout le corps sans gradient
def predire(modele, x, classes):
    modele.eval()
    if x.dim() == 1:                               # un seul exemple -> lot d'un exemple
        x = x.unsqueeze(0)
    probas = torch.softmax(modele(x), dim=1)
    confiance, indices = probas.max(dim=1)
    return [(classes[i], round(c, 3)) for i, c in zip(indices.tolist(), confiance.tolist())]

torch.manual_seed(0)
modele = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Dropout(0.5), nn.Linear(8, 3))
print(predire(modele, torch.tensor([0.5, -1.0]), ["chat", "chien", "oiseau"]))
print(predire(modele, torch.tensor([0.5, -1.0]), ["chat", "chien", "oiseau"]))   # identique : dropout inactif
```

```text
[('chien', 0.364)]
[('chien', 0.364)]
```

`torch.inference_mode()` est une variante de `no_grad()` encore un peu plus économe, prévue pour l'inférence pure. Pour déployer un modèle hors de Python, PyTorch propose des mécanismes d'export (`torch.export`, export ONNX…) dont les détails évoluent selon les versions : consultez la documentation officielle au moment de votre projet.

## À retenir

- Sauvegardez le `state_dict` : `torch.save(modele.state_dict(), chemin)`.
- Rechargez en recréant la même architecture, puis `load_state_dict(torch.load(chemin, weights_only=True))` et `eval()`.
- `weights_only=True` protège contre l'exécution de code ; ne chargez jamais un fichier inconnu sans cette protection.
- Un checkpoint regroupe poids, état de l'optimiseur, époque et paramètres de préparation des données.
- La prédiction se fait en mode `eval()`, sans gradient, avec la même préparation qu'à l'entraînement.

## Exercices

### Exercice 1 — Sauvegarder le meilleur modèle

Complétez le schéma d'early stopping du module 3 pour sauvegarder un checkpoint **sur disque** à chaque amélioration de la perte de validation, au lieu d'une copie en mémoire. Écrivez les lignes à placer dans le `if`.

```solution-text
if perte_val < meilleure_perte:
    meilleure_perte = perte_val
    torch.save({"epoque": epoque,
                "modele": modele.state_dict(),
                "optimiseur": optimiseur.state_dict(),
                "perte_val": perte_val}, "meilleur.pt")

# À la fin :
ckpt = torch.load("meilleur.pt", weights_only=True)
modele.load_state_dict(ckpt["modele"])
modele.eval()

(torch.save écrit immédiatement les valeurs dans le fichier : il n'y a pas besoin de deepcopy ici.)
```

### Exercice 2 — Diagnostiquer un chargement

Un collègue recharge son modèle, mais obtient des prédictions différentes à chaque appel sur la même image. Le modèle contient du dropout. Quelle est la cause la plus probable, et la correction ?

```solution-text
Il a oublié modele.eval() après load_state_dict : le modèle est en mode entraînement (le mode par
défaut à la création), donc le dropout éteint des neurones différents à chaque appel.
Correction : modele.eval() avant de prédire, et prédire dans un bloc torch.no_grad().
```

### Exercice 3 — Charger dans un modèle différent

Sauvegardez le `state_dict` de `nn.Sequential(nn.Linear(3, 5), nn.ReLU(), nn.Linear(5, 1))`, puis rechargez-le dans un modèle **identique** et vérifiez, en affichant le résultat de `load_state_dict`, qu'aucune clé ne manque.

```solution-python
import os
import tempfile
import torch
from torch import nn

def creer():
    return nn.Sequential(nn.Linear(3, 5), nn.ReLU(), nn.Linear(5, 1))

with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "petit.pt")
    torch.save(creer().state_dict(), chemin)
    resultat = creer().load_state_dict(torch.load(chemin, weights_only=True))
    print(resultat)
```

```text
<All keys matched successfully>
```

`load_state_dict` renvoie la liste des clés manquantes et des clés inattendues : ici, les deux sont vides. En mode non strict (`strict=False`), ce résultat permet de vérifier ce qui a réellement été chargé, ce qui sera utile pour le transfert d'apprentissage.
"""

M5_L2 = r"""
## Réutiliser ce qu'un réseau a déjà appris

Entraîner un grand réseau de vision ou de langage demande d'énormes quantités de données et de calcul. Heureusement, les premières couches d'un réseau entraîné sur une tâche générale apprennent des représentations **réutilisables** : détecteurs de bords, de textures et de formes pour les images, régularités de la langue pour le texte. Le **transfert d'apprentissage** (*transfer learning*) consiste à partir d'un tel réseau **pré-entraîné** et à l'adapter à votre problème, souvent avec peu d'exemples.

Deux stratégies principales :

| Stratégie | Principe | Quand l'utiliser |
|---|---|---|
| Extraction de caractéristiques | On **gèle** le réseau pré-entraîné et on n'entraîne qu'une nouvelle couche de sortie (la « tête ») | Très peu de données, tâche proche de la tâche d'origine |
| Affinage (*fine-tuning*) | On entraîne aussi tout ou partie du réseau, avec un petit taux d'apprentissage | Davantage de données, ou tâche plus éloignée |

On commence souvent par l'extraction de caractéristiques, puis on « dégèle » progressivement les dernières couches si les données le permettent.

## Geler des paramètres

Geler un paramètre, c'est lui retirer `requires_grad` : autograd ne calcule plus son gradient et l'optimiseur ne le modifie plus.

```python
import torch
from torch import nn

torch.manual_seed(0)
extracteur = nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(),
)
for p in extracteur.parameters():
    p.requires_grad = False                      # gel de toutes les couches de convolution

modele = nn.Sequential(extracteur, nn.Linear(128, 2))   # nouvelle tête, entraînable
entrainables = sum(p.numel() for p in modele.parameters() if p.requires_grad)
total = sum(p.numel() for p in modele.parameters())
print(f"paramètres entraînables : {entrainables} sur {total}")

opt = torch.optim.Adam((p for p in modele.parameters() if p.requires_grad), lr=0.01)
print(len(opt.param_groups[0]["params"]), "tenseurs confiés à l'optimiseur")
```

```text
paramètres entraînables : 258 sur 5058
2 tenseurs confiés à l'optimiseur
```

Seuls le poids et le biais de la nouvelle tête seront entraînés. On ne donne à l'optimiseur que les paramètres entraînables : c'est plus clair et cela évite tout calcul inutile.

## Une démonstration complète, sans téléchargement

Nous ne pouvons pas télécharger ici de modèle pré-entraîné ; nous allons donc **fabriquer** le nôtre, en reproduisant fidèlement la démarche :

1. **Pré-entraînement** : un petit CNN apprend à reconnaître les dix chiffres sur 1 000 images de `load_digits`.
2. **Nouvelle tâche** : sur les 797 autres images, prédire si le chiffre est **pair ou impair**, avec seulement **20 exemples étiquetés**.
3. On compare un CNN entraîné **de zéro** sur ces 20 exemples et le CNN pré-entraîné **gelé** muni d'une nouvelle tête. Comme 20 exemples, c'est peu, et que le résultat dépend des exemples tirés, on répète l'expérience sur 5 tirages différents.

```python
import copy
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_source, y_source = X[:1000], y[:1000]               # tâche d'origine : 10 chiffres
X_cible, y_cible = X[1000:], y[1000:] % 2             # nouvelle tâche : pair (0) / impair (1)

def extracteur():
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten())

def entrainer(modele, X, y, epoques, lr, taille_lot):
    g = torch.Generator().manual_seed(0)
    loader = DataLoader(TensorDataset(X, y), batch_size=taille_lot, shuffle=True, generator=g)
    opt = torch.optim.Adam([p for p in modele.parameters() if p.requires_grad], lr=lr)
    critere = nn.CrossEntropyLoss()
    for _ in range(epoques):
        modele.train()
        for xb, yb in loader:
            opt.zero_grad()
            critere(modele(xb), yb).backward()
            opt.step()
    modele.eval()
    return modele

# 1. Pré-entraînement sur la tâche d'origine
torch.manual_seed(0)
pre_entraine = extracteur()
entrainer(nn.Sequential(pre_entraine, nn.Linear(128, 10)), X_source, y_source, 10, 0.003, 64)
for p in pre_entraine.parameters():
    p.requires_grad = False

# 2 et 3. Nouvelle tâche avec 20 exemples, 5 tirages
scores_zero, scores_transfert = [], []
for tirage in range(5):
    ordre = torch.randperm(len(y_cible), generator=torch.Generator().manual_seed(tirage))
    app, test = ordre[:20], ordre[20:]
    torch.manual_seed(0)
    de_zero = entrainer(nn.Sequential(extracteur(), nn.Linear(128, 2)),
                        X_cible[app], y_cible[app], 100, 0.01, 16)
    torch.manual_seed(0)
    transfert = entrainer(nn.Sequential(copy.deepcopy(pre_entraine), nn.Linear(128, 2)),
                          X_cible[app], y_cible[app], 100, 0.01, 16)
    with torch.no_grad():
        for modele, scores in ((de_zero, scores_zero), (transfert, scores_transfert)):
            scores.append((modele(X_cible[test]).argmax(dim=1) == y_cible[test]).float().mean().item())

print("de zéro    :", [round(s, 3) for s in scores_zero], "moyenne", round(sum(scores_zero) / 5, 3))
print("transfert  :", [round(s, 3) for s in scores_transfert], "moyenne", round(sum(scores_transfert) / 5, 3))
```

```text
de zéro    : [0.874, 0.789, 0.74, 0.795, 0.816] moyenne 0.803
transfert  : [0.933, 0.858, 0.763, 0.864, 0.843] moyenne 0.852
```

Sur chacun des cinq tirages, le modèle qui réutilise les caractéristiques apprises sur les dix chiffres fait mieux que le modèle entraîné de zéro, alors qu'il n'entraîne que 258 paramètres. Les filtres pré-entraînés « savent » déjà distinguer les chiffres ; la tête n'a plus qu'à apprendre lesquels sont pairs.

> L'écart reste modeste ici, car les chiffres 8 × 8 sont faciles et le réseau minuscule. Avec de vrais modèles pré-entraînés sur des millions d'images et des tâches réelles (photos médicales, contrôle qualité…), le transfert fait souvent la différence entre un modèle inutilisable et un modèle performant.

## Avec un vrai modèle pré-entraîné (non exécuté ici)

La bibliothèque `torchvision` (à installer séparément) fournit des architectures classiques et leurs poids pré-entraînés, téléchargés au premier usage. Le code ci-dessous montre la démarche avec un ResNet-18 ; il n'a **pas** été exécuté dans cette formation, faute de `torchvision` et d'accès réseau dans notre environnement de vérification. Les noms exacts des poids disponibles peuvent évoluer : vérifiez-les dans la documentation de `torchvision`.

```python
import torch
from torch import nn
from torchvision.models import resnet18, ResNet18_Weights

poids = ResNet18_Weights.DEFAULT
modele = resnet18(weights=poids)            # télécharge les poids pré-entraînés
for p in modele.parameters():
    p.requires_grad = False                 # extraction de caractéristiques
modele.fc = nn.Linear(modele.fc.in_features, 3)   # nouvelle tête : 3 classes (créée entraînable)

preparation = poids.transforms()            # redimensionnement et normalisation attendus par ce modèle
optimiseur = torch.optim.Adam(modele.fc.parameters(), lr=0.001)
```

Point essentiel : chaque modèle pré-entraîné attend des images préparées **exactement** comme lors de son entraînement (taille, normalisation des canaux). C'est le rôle de `poids.transforms()`.

## Le mécanisme d'attention

Les **transformers** sont aujourd'hui l'architecture dominante pour le texte et sont très utilisés pour les images, le son ou les séries. Leur cœur est le mécanisme d'**auto-attention** (*self-attention*) : pour chaque élément d'une séquence, le réseau calcule à quel point il doit « regarder » chacun des autres éléments, puis forme une moyenne pondérée de leurs informations.

Chaque élément produit trois vecteurs, par des couches linéaires apprises : une **requête** Q (*query* : ce que je cherche), une **clé** K (*key* : ce que je propose) et une **valeur** V (*value* : ce que je transmets). Les poids d'attention sont obtenus par un softmax des produits scalaires requête-clé :

```text
Attention(Q, K, V) = softmax(Q · Kᵀ / √d) · V        (d : dimension des clés)
```

```python
import math
import torch
import torch.nn.functional as F

torch.manual_seed(0)
x = torch.randn(1, 4, 8)                 # 1 séquence de 4 éléments, 8 valeurs chacun
W_q, W_k, W_v = torch.randn(8, 8), torch.randn(8, 8), torch.randn(8, 8)
Q, K, V = x @ W_q, x @ W_k, x @ W_v

scores = Q @ K.transpose(-2, -1) / math.sqrt(8)     # (1, 4, 4) : chaque élément face à chaque autre
poids = torch.softmax(scores, dim=-1)
sortie = poids @ V
print(poids[0].round(decimals=2))
print(poids[0].sum(dim=1))                           # chaque ligne somme à 1

# PyTorch fournit ce calcul, optimisé
print(torch.allclose(sortie, F.scaled_dot_product_attention(Q, K, V), atol=1e-5))
```

```text
tensor([[0.0000, 0.0700, 0.9300, 0.0000],
        [0.0000, 0.0400, 0.0700, 0.8900],
        [0.0000, 0.0000, 0.0000, 1.0000],
        [0.0000, 0.0000, 1.0000, 0.0000]])
tensor([1.0000, 1.0000, 1.0000, 1.0000])
True
```

La ligne i de la matrice de poids indique comment l'élément i répartit son attention sur les quatre éléments. Contrairement à un RNN, chaque élément accède **directement** à tous les autres, quelle que soit leur distance, et tous les calculs se font en parallèle.

En pratique, on utilise plusieurs attentions en parallèle (**multi-têtes**, *multi-head*), chacune pouvant se spécialiser :

```python
import torch
from torch import nn

torch.manual_seed(0)
attention = nn.MultiheadAttention(embed_dim=16, num_heads=4, batch_first=True)
x = torch.randn(2, 5, 16)                            # 2 séquences de 5 éléments
sortie, poids = attention(x, x, x)                   # auto-attention : Q, K et V viennent de x
print(sortie.shape, poids.shape)                     # poids moyennés sur les 4 têtes
```

```text
torch.Size([2, 5, 16]) torch.Size([2, 5, 5])
```

## L'encodeur transformer

Un bloc d'encodeur transformer enchaîne une attention multi-têtes et un petit MLP, chacun entouré d'une connexion résiduelle et d'une normalisation. PyTorch le fournit tout prêt. Une propriété importante : l'attention ne tient **aucun compte de l'ordre** des éléments. Si l'on permute la séquence d'entrée, la sortie est permutée de la même façon :

```python
import torch
from torch import nn

torch.manual_seed(0)
couche = nn.TransformerEncoderLayer(d_model=16, nhead=4, dim_feedforward=32, batch_first=True)
encodeur = nn.TransformerEncoder(couche, num_layers=2, enable_nested_tensor=False)
encodeur.eval()                                      # désactive le dropout interne

x = torch.randn(1, 6, 16)
permutation = torch.tensor([5, 4, 3, 2, 1, 0])        # séquence inversée
with torch.no_grad():
    sortie = encodeur(x)
    sortie_permutee = encodeur(x[:, permutation])
print(sortie.shape)
print(torch.allclose(sortie[:, permutation], sortie_permutee, atol=1e-5))
```

```text
torch.Size([1, 6, 16])
True
```

Pour un texte ou une série temporelle, l'ordre compte : on ajoute donc aux entrées un **encodage de position** (*positional encoding*), fixe (fonctions sinus et cosinus de fréquences variées, comme dans l'article d'origine des transformers) ou appris (une couche `nn.Embedding` indexée par la position).

Les grands modèles de langage et de vision actuels sont des transformers de très grande taille, pré-entraînés sur d'immenses corpus, puis adaptés par transfert d'apprentissage. Des bibliothèques spécialisées (comme celles de l'écosystème Hugging Face) permettent de les télécharger et de les affiner ; leurs interfaces évoluent vite, consultez leur documentation au moment de votre projet. Les principes restent ceux de cette leçon : geler ou affiner, préparer les entrées comme à l'origine, valider soigneusement.

## À retenir

- Le transfert d'apprentissage réutilise un réseau pré-entraîné : extraction de caractéristiques (couches gelées + nouvelle tête) ou affinage (petit taux d'apprentissage).
- Geler = `p.requires_grad = False` ; ne confiez à l'optimiseur que les paramètres entraînables.
- Un modèle pré-entraîné exige la même préparation des entrées que lors de son entraînement.
- L'auto-attention calcule `softmax(Q·Kᵀ/√d)·V` : chaque élément consulte directement tous les autres.
- Un encodeur transformer ignore l'ordre : il faut lui ajouter un encodage de position.

## Exercices

### Exercice 1 — Dégeler la dernière convolution

Dans l'extracteur de la leçon (deux convolutions), dégelez uniquement la **seconde** couche de convolution (indice 3 dans le `Sequential`) et comptez les paramètres entraînables du modèle complet avec sa tête `nn.Linear(128, 2)`.

```solution-python
import torch
from torch import nn

extracteur = nn.Sequential(
    nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
    nn.Flatten(),
)
for p in extracteur.parameters():
    p.requires_grad = False
for p in extracteur[3].parameters():          # la seconde convolution
    p.requires_grad = True

modele = nn.Sequential(extracteur, nn.Linear(128, 2))
print(sum(p.numel() for p in modele.parameters() if p.requires_grad))   # 4640 + 258
```

```text
4898
```

### Exercice 2 — Une attention à la main

Avec Q = K = V = `torch.eye(3).unsqueeze(0)` (trois éléments « orthogonaux »), calculez les poids d'attention avec la formule de la leçon (d = 3). Pourquoi la diagonale est-elle plus forte ?

```solution-python
import math
import torch

Q = K = V = torch.eye(3).unsqueeze(0)
poids = torch.softmax(Q @ K.transpose(-2, -1) / math.sqrt(3), dim=-1)
print(poids[0].round(decimals=3))
```

```text
tensor([[0.4710, 0.2640, 0.2640],
        [0.2640, 0.4710, 0.2640],
        [0.2640, 0.2640, 0.4710]])
```

Le produit scalaire d'un élément avec lui-même vaut 1, avec les autres 0 : chaque élément accorde donc plus d'attention à lui-même. Le facteur 1/√3 adoucit l'écart avant le softmax.

### Exercice 3 — Choisir une stratégie

Pour chaque cas, choisissez entre entraîner de zéro, extraction de caractéristiques et affinage : (a) 300 photos de trois défauts de fabrication ; (b) 2 millions d'images satellites étiquetées, très différentes des photos courantes ; (c) 20 000 photos de plats cuisinés, classées en 50 catégories.

```solution-text
(a) Extraction de caractéristiques : très peu de données, des photos assez proches des images
    courantes. On gèle le réseau pré-entraîné et on entraîne une nouvelle tête.
(b) Entraîner de zéro devient envisageable (beaucoup de données, domaine éloigné) ; partir d'un
    modèle pré-entraîné puis tout affiner reste souvent plus rapide : à comparer sur la validation.
(c) Affinage : assez de données pour dégeler les dernières couches (voire tout le réseau) avec un
    petit taux d'apprentissage, à partir d'un modèle pré-entraîné sur des photos.
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire, de bout en bout, un classifieur de chiffres manuscrits qui mobilise toute la formation :

| Étape | Notions mobilisées | Module |
|---|---|---|
| Préparer les données et les découper en entraînement / validation / test | Tenseurs, formes, types | 1, 3 |
| Définir un CNN avec normalisation par lot et dropout | `nn.Module`, convolutions, régularisation | 2, 3, 4 |
| Entraîner par mini-lots avec augmentation de données | `DataLoader`, perte, optimiseur, boucle train/eval | 2, 3, 4 |
| Arrêter au bon moment | Validation, early stopping | 3 |
| Évaluer une seule fois sur le test et analyser les erreurs | Précision, matrice de confusion | 2, 4 |
| Sauvegarder, recharger, prédire | `state_dict`, checkpoint, `eval()` + `no_grad()` | 5 |

Les données sont celles de `load_digits` (1 797 images de 8 × 8 pixels). Cahier des charges : dépasser 97 % de précision sur un jeu de test jamais utilisé pendant le développement, et produire un fichier de modèle réutilisable avec ses informations de préparation.

## Étape 1 — Préparer et découper les données

On réserve 20 % des images pour le test, puis 25 % du reste pour la validation, soit un découpage 60 / 20 / 20. La stratification conserve la proportion de chaque chiffre dans les trois jeux.

```python
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)    # (1797, 1, 8, 8)
y = torch.tensor(digits.target, dtype=torch.int64)

X_tmp, X_test, y_tmp, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
X_tr, X_val, y_tr, y_val = train_test_split(X_tmp, y_tmp, test_size=0.25, random_state=42, stratify=y_tmp)

print("entraînement :", tuple(X_tr.shape))
print("validation   :", tuple(X_val.shape))
print("test         :", tuple(X_test.shape))
print("chiffres du test :", torch.bincount(y_test).tolist())
```

```text
entraînement : (1077, 1, 8, 8)
validation   : (360, 1, 8, 8)
test         : (360, 1, 8, 8)
chiffres du test : [36, 36, 35, 37, 36, 37, 36, 36, 35, 36]
```

Le jeu de test est mis de côté **dès maintenant** : il ne servira qu'à la toute fin.

## Étape 2 — Définir le modèle

Le modèle reprend l'architecture du module 4, élargie (32 puis 64 filtres) et complétée par une normalisation par lot après chaque convolution et un dropout avant la couche de sortie :

```python
import torch
from torch import nn

class ChiffresCNN(nn.Module):
    def __init__(self, p_dropout=0.3):
        super().__init__()
        self.caracteristiques = nn.Sequential(
            nn.Conv2d(1, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),   # 32 x 4 x 4
            nn.Conv2d(32, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(), nn.MaxPool2d(2),  # 64 x 2 x 2
        )
        self.classifieur = nn.Sequential(nn.Flatten(), nn.Dropout(p_dropout), nn.Linear(64 * 2 * 2, 10))

    def forward(self, x):
        return self.classifieur(self.caracteristiques(x))

torch.manual_seed(0)
modele = ChiffresCNN()
print(modele(torch.zeros(4, 1, 8, 8)).shape)
print("paramètres :", sum(p.numel() for p in modele.parameters()))
```

```text
torch.Size([4, 10])
paramètres : 21578
```

Vérifier la forme de sortie sur un faux lot, avant tout entraînement, évite de découvrir une erreur de dimension au milieu du programme.

## Étapes 3 à 6 — Le programme complet

Le programme ci-dessous enchaîne entraînement avec augmentation, early stopping sur la perte de validation, évaluation finale sur le test, sauvegarde d'un checkpoint, rechargement dans un modèle neuf et prédiction sur une image. Il est long, mais chacune de ses parties a été vue dans la formation ; prenez le temps de le lire section par section.

```python
import copy
import os
import tempfile
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix

# ---------- Données ----------
digits = load_digits()
X = torch.tensor(digits.images / 16.0, dtype=torch.float32).unsqueeze(1)
y = torch.tensor(digits.target, dtype=torch.int64)
X_tmp, X_test, y_tmp, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
X_tr, X_val, y_tr, y_val = train_test_split(X_tmp, y_tmp, test_size=0.25, random_state=42, stratify=y_tmp)

# ---------- Modèle ----------
class ChiffresCNN(nn.Module):
    def __init__(self, p_dropout=0.3):
        super().__init__()
        self.caracteristiques = nn.Sequential(
            nn.Conv2d(1, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(), nn.MaxPool2d(2))
        self.classifieur = nn.Sequential(nn.Flatten(), nn.Dropout(p_dropout), nn.Linear(256, 10))

    def forward(self, x):
        return self.classifieur(self.caracteristiques(x))

# ---------- Entraînement avec augmentation et early stopping ----------
torch.manual_seed(0)
modele = ChiffresCNN()
g = torch.Generator().manual_seed(0)
loader = DataLoader(TensorDataset(X_tr, y_tr), batch_size=64, shuffle=True, generator=g)
critere = nn.CrossEntropyLoss()
opt = torch.optim.AdamW(modele.parameters(), lr=0.003, weight_decay=0.01)

meilleure_perte, meilleure_epoque, meilleurs_poids = float("inf"), 0, None
patience, sans_progres = 10, 0
for epoque in range(1, 101):
    modele.train()
    total = 0.0
    for xb, yb in loader:
        dx, dy = torch.randint(-1, 2, (2,), generator=g).tolist()     # augmentation : décalage aléatoire
        xb = torch.roll(xb, shifts=(dy, dx), dims=(2, 3))
        opt.zero_grad()
        perte = critere(modele(xb), yb)
        perte.backward()
        opt.step()
        total += perte.item() * len(xb)

    modele.eval()
    with torch.no_grad():
        sorties = modele(X_val)
        perte_val = critere(sorties, y_val).item()
        prec_val = (sorties.argmax(dim=1) == y_val).float().mean().item()
    if epoque % 5 == 0:
        print(f"époque {epoque:2d} | perte train {total / len(X_tr):.3f} | perte val {perte_val:.3f} | précision val {prec_val:.3f}")
    if perte_val < meilleure_perte:
        meilleure_perte, meilleure_epoque = perte_val, epoque
        meilleurs_poids = copy.deepcopy(modele.state_dict())
        sans_progres = 0
    else:
        sans_progres += 1
        if sans_progres >= patience:
            print(f"arrêt à l'époque {epoque} ; meilleure époque : {meilleure_epoque} (perte val {meilleure_perte:.3f})")
            break

modele.load_state_dict(meilleurs_poids)

# ---------- Évaluation finale, une seule fois, sur le test ----------
modele.eval()
with torch.no_grad():
    pred_test = modele(X_test).argmax(dim=1)
print(f"précision test : {(pred_test == y_test).float().mean().item():.3f}")
cm = confusion_matrix(y_test.numpy(), pred_test.numpy())
erreurs = [(int(cm[i, j]), i, j) for i in range(10) for j in range(10) if i != j and cm[i, j] > 0]
print("erreurs (nombre, vrai, prédit) :", sorted(erreurs, reverse=True))

# ---------- Sauvegarde, rechargement, prédiction ----------
with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "chiffres_cnn.pt")
    torch.save({"modele": modele.state_dict(), "p_dropout": 0.3, "echelle_pixels": 16.0,
                "epoque": meilleure_epoque, "perte_val": meilleure_perte}, chemin)

    ckpt = torch.load(chemin, weights_only=True)
    recharge = ChiffresCNN(ckpt["p_dropout"])
    recharge.load_state_dict(ckpt["modele"])
    recharge.eval()

image_brute = digits.images[1500]                        # une image, valeurs de 0 à 16
for ligne in image_brute:
    print("".join(" .:#"[int(v) // 5] for v in ligne))
x = torch.tensor(image_brute / ckpt["echelle_pixels"], dtype=torch.float32).reshape(1, 1, 8, 8)
with torch.no_grad():
    probas = torch.softmax(recharge(x), dim=1)[0]
valeurs, classes = probas.topk(3)
print("vrai chiffre :", digits.target[1500])
print("top 3 :", [(c, round(v, 3)) for c, v in zip(classes.tolist(), valeurs.tolist())])
```

```text
époque  5 | perte train 0.363 | perte val 0.243 | précision val 0.928
époque 10 | perte train 0.179 | perte val 0.152 | précision val 0.958
époque 15 | perte train 0.130 | perte val 0.124 | précision val 0.964
époque 20 | perte train 0.102 | perte val 0.111 | précision val 0.956
époque 25 | perte train 0.063 | perte val 0.089 | précision val 0.972
époque 30 | perte train 0.072 | perte val 0.067 | précision val 0.967
époque 35 | perte train 0.076 | perte val 0.061 | précision val 0.981
arrêt à l'époque 39 ; meilleure époque : 29 (perte val 0.054)
précision test : 0.992
erreurs (nombre, vrai, prédit) : [(2, 8, 5), (1, 8, 1)]
    ::  
  .###  
  #.:#  
    :#  
    :#  
    #:  
    #:  
    #:  
vrai chiffre : 1
top 3 : [(1, 0.995), (3, 0.003), (7, 0.001)]
```

## Lire les résultats

- **Entraînement** : la perte de validation descend rapidement, puis se stabilise. L'early stopping arrête le programme une fois la patience épuisée et restaure les poids de la meilleure époque. Notez que la perte d'entraînement reste proche de celle de validation, voire au-dessus en début de parcours : l'augmentation et le dropout rendent l'entraînement plus difficile que l'évaluation, c'est normal.
- **Test** : la précision dépasse l'objectif de 97 %. Ce chiffre est fiable, car le jeu de test n'a influencé **aucune** décision (ni l'architecture, ni le nombre d'époques).
- **Erreurs** : la liste des confusions restantes indique où concentrer les efforts si l'on voulait progresser.
- **Prédiction** : le modèle rechargé depuis le fichier, en mode évaluation, reconnaît l'image affichée avec une forte probabilité. Le checkpoint contient tout ce qu'il faut pour préparer une nouvelle image (l'échelle des pixels) et recréer le modèle (le taux de dropout).

> Les nombres exacts (époque d'arrêt, précision) peuvent varier légèrement sur une autre machine ou une autre version de PyTorch. Ce qui doit rester stable, c'est l'allure des courbes et l'ordre de grandeur de la précision finale.

## Les bonnes pratiques du projet

1. **Reproductibilité** : graines fixées pour l'initialisation (`torch.manual_seed`) et pour le mélange et l'augmentation (`torch.Generator`).
2. **Séparation stricte** des rôles : entraînement pour les gradients, validation pour l'arrêt et les choix, test pour la mesure finale.
3. **Vérifications précoces** : formes testées sur un faux lot avant l'entraînement.
4. **Modes** : `train()` pendant l'entraînement, `eval()` + `no_grad()` pour toute évaluation ou prédiction (la normalisation par lot et le dropout en dépendent).
5. **Sauvegarde complète** : poids, hyperparamètres nécessaires à la reconstruction et paramètres de préparation, chargés avec `weights_only=True`.

## Pour aller plus loin

### Défi 1 — Mesurer l'apport de l'augmentation

Relancez le programme complet en supprimant les deux lignes d'augmentation (le décalage aléatoire). Comparez la précision de test et la précision sur le jeu de test décalé d'un pixel (`torch.roll(X_test, shifts=1, dims=3)`). Quelles conclusions en tirez-vous ?

```solution-text
Démarche : dupliquez le programme, supprimez les lignes « dx, dy = ... » et « xb = torch.roll(...) »,
puis ajoutez à la fin, en mode eval() et sous no_grad() :
    X_decale = torch.roll(X_test, shifts=1, dims=3)
    print((modele(X_decale).argmax(dim=1) == y_test).float().mean().item())
Faites la même mesure avec la version augmentée.
Attendu : précisions proches sur le test d'origine, mais nette chute sur le test décalé pour la
version sans augmentation (comme au module 4), alors que la version augmentée y résiste bien.
Conclusion : l'augmentation rend le modèle robuste à des variations réalistes absentes du test
d'origine ; c'est une forme de régularisation à part entière.
```

### Défi 2 — Une fonction de prédiction réutilisable

Écrivez une fonction `charger_et_predire(chemin, images)` qui reçoit le chemin d'un checkpoint produit par le programme et un tableau NumPy d'images brutes de forme `(N, 8, 8)` (valeurs de 0 à 16), et renvoie la liste des chiffres prédits avec leur probabilité. La classe `ChiffresCNN` est supposée importée.

```solution-text
import numpy as np
import torch

def charger_et_predire(chemin, images):
    ckpt = torch.load(chemin, weights_only=True)
    modele = ChiffresCNN(ckpt["p_dropout"])
    modele.load_state_dict(ckpt["modele"])
    modele.eval()
    x = torch.tensor(np.asarray(images) / ckpt["echelle_pixels"], dtype=torch.float32).unsqueeze(1)
    with torch.no_grad():
        probas = torch.softmax(modele(x), dim=1)
    confiance, chiffres = probas.max(dim=1)
    return [(c, round(p, 3)) for c, p in zip(chiffres.tolist(), confiance.tolist())]

Points clés : même préparation qu'à l'entraînement (division par l'échelle, dimension de canal),
mode eval(), pas de gradient, chargement sûr avec weights_only=True.
```

### Défi 3 — Vers de vraies images

Comment adapteriez-vous ce projet à des photos couleur de 64 × 64 pixels réparties en 5 catégories ? Listez les modifications.

```solution-text
- Entrée : tenseurs (N, 3, 64, 64) ; première convolution Conv2d(3, ...).
- Normalisation des canaux (moyenne et écart-type par canal, calculés sur l'entraînement), sauvegardés
  dans le checkpoint.
- Plus de blocs conv + pooling (64 -> 32 -> 16 -> 8) et une taille d'entrée de la couche dense
  recalculée (ou nn.LazyLinear), sortie à 5 classes.
- Augmentations adaptées aux photos : retournement horizontal, recadrage aléatoire, variations de
  luminosité.
- Un Dataset personnalisé qui lit les fichiers d'images au fil de l'eau, et num_workers > 0.
- Si peu d'images : transfert d'apprentissage à partir d'un modèle pré-entraîné (leçon précédente).
```

## À retenir

- Un projet de deep learning suit toujours les mêmes étapes : données, modèle, entraînement, sélection, évaluation, sauvegarde, prédiction.
- Le jeu de test se met de côté dès le départ et ne sert qu'une fois, à la fin.
- L'early stopping sur la perte de validation choisit le nombre d'époques à votre place.
- Augmentation, dropout, weight decay et normalisation par lot se combinent dans un même modèle.
- Un checkpoint utile contient les poids **et** tout ce qui permet de reconstruire le modèle et de préparer ses entrées.
- Félicitations : vous savez maintenant concevoir, entraîner, évaluer et livrer un réseau de neurones avec PyTorch.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Un jeu d'entraînement contient 500 exemples. Combien de lots produit DataLoader(ds, batch_size=64) ?", None,
     ["7", "8", "64", "500"], [1],
     "500 / 64 = 7,8 : on obtient 7 lots complets et un dernier lot de 52 exemples, soit 8 lots. Avec drop_last=True, le lot incomplet serait supprimé (7 lots)."),
    ("multiple", "Quelles méthodes une classe héritant de torch.utils.data.Dataset doit-elle définir ?", None,
     ["__len__", "__getitem__", "forward", "backward"], [0, 1],
     "Un Dataset doit connaître sa longueur (__len__) et renvoyer un exemple à partir de son indice (__getitem__). forward appartient à nn.Module, backward est géré par autograd."),
    ("single", "Pourquoi utilise-t-on shuffle=True pour le DataLoader d'entraînement ?", None,
     ["Pour accélérer les calculs", "Pour mélanger les étiquettes et les entrées entre elles", "Pour que chaque lot soit représentatif et que l'ordre change à chaque époque", "C'est obligatoire pour utiliser un GPU"], [2],
     "Le mélange évite des lots homogènes (par exemple une seule classe si les données sont triées) et varie l'ordre d'une époque à l'autre. Les couples entrée-étiquette restent bien sûr associés."),
    ("single", "Au fil des époques, la perte d'entraînement baisse toujours, tandis que la perte de validation remonte depuis 40 époques. De quoi s'agit-il ?", None,
     ["De surapprentissage", "De sous-apprentissage", "D'un taux d'apprentissage trop faible", "D'un bon ajustement"], [0],
     "Le modèle s'ajuste de plus en plus aux données d'entraînement (bruit compris) et généralise de moins en moins bien : c'est la signature du surapprentissage."),
    ("true_false", "Le jeu de test peut servir à choisir le nombre d'époques, puisque le modèle ne s'entraîne pas dessus.", None,
     ["Vrai", "Faux"], [1],
     "Toute décision prise en regardant le test le transforme en jeu de validation : son score devient optimiste. Les choix se font sur la validation, le test sert une seule fois, à la fin."),
    ("single", "Que fait nn.Dropout(p=0.5) en mode évaluation (modele.eval()) ?", None,
     ["Il éteint la moitié des neurones", "Il multiplie les sorties par 2", "Il éteint tous les neurones", "Il ne modifie rien"], [3],
     "Le dropout n'agit qu'en entraînement (en éteignant des neurones et en multipliant les autres par 1/(1−p)). En évaluation, il laisse passer les valeurs telles quelles, d'où l'importance d'appeler eval()."),
    ("multiple", "Quelles techniques réduisent le surapprentissage ?", None,
     ["Le dropout", "Le weight decay", "Augmenter fortement le nombre d'époques", "L'early stopping"], [0, 1, 3],
     "Le dropout et le weight decay limitent la capacité de mémorisation, l'early stopping arrête l'entraînement avant que la validation se dégrade. Entraîner plus longtemps aggrave au contraire le surapprentissage."),
    ("single", "Dans un early stopping, pourquoi faut-il copy.deepcopy(modele.state_dict()) ?", None,
     ["Pour compresser les poids", "Parce que state_dict() renvoie des références qui continueraient d'évoluer avec le modèle", "Parce que state_dict() ne contient pas les biais", "Pour convertir les poids en NumPy"], [1],
     "state_dict() partage la mémoire des paramètres : sans copie profonde, la « meilleure » sauvegarde serait modifiée à chaque mise à jour et vaudrait finalement les poids de la dernière époque."),
    ("single", "Quelle est la différence principale entre weight_decay dans Adam et dans AdamW ?", None,
     ["AdamW applique la décroissance directement aux poids, séparément du calcul adaptatif", "Il n'y en a aucune", "AdamW n'accepte pas de weight decay", "Adam applique la décroissance uniquement aux biais"], [0],
     "Dans Adam, le terme est ajouté au gradient (régularisation L2) puis passe par l'adaptation d'Adam ; AdamW le découple et l'applique directement aux poids. Les valeurs à utiliser diffèrent donc."),
    ("true_false", "La normalisation par lot (BatchNorm) se comporte différemment en mode train() et en mode eval().", None,
     ["Vrai", "Faux"], [0],
     "En entraînement, elle normalise avec les statistiques du lot courant et met à jour ses moyennes glissantes ; en évaluation, elle utilise ces moyennes mémorisées."),
]

QUIZ_M4 = [
    ("single", "Quelle forme attend nn.Conv2d pour un lot de 16 images couleur de 32 × 32 pixels ?", None,
     ["(16, 32, 32, 3)", "(3, 16, 32, 32)", "(16, 3, 32, 32)", "(16, 3072)"], [2],
     "PyTorch utilise l'ordre (lot, canaux, hauteur, largeur). Une image couleur a 3 canaux, d'où (16, 3, 32, 32)."),
    ("single", "Quelle taille de sortie donne une convolution 5 × 5 sans padding, stride 1, sur une image 28 × 28 ?", None,
     ["24 × 24", "28 × 28", "23 × 23", "14 × 14"], [0],
     "Taille de sortie = (n + 2p − k) // s + 1 = (28 + 0 − 5) // 1 + 1 = 24."),
    ("single", "Combien de paramètres compte nn.Conv2d(3, 16, kernel_size=3) ?", None,
     ["144", "448", "432", "160"], [1],
     "16 filtres de taille 3 × 3 × 3 = 27 poids chacun, soit 432 poids, plus 16 biais : 448 paramètres, quelle que soit la taille de l'image."),
    ("multiple", "Quels avantages un CNN a-t-il sur un MLP pour les images ?", None,
     ["Il exploite le voisinage des pixels grâce aux connexions locales",
      "Il partage les poids d'un filtre sur toute l'image, d'où beaucoup moins de paramètres",
      "Il est totalement insensible à tout décalage de l'image",
      "Il n'a pas besoin de fonction de perte"], [0, 1],
     "Connexions locales et partage des poids sont les deux idées clés. Un CNN tolère mieux les petits décalages qu'un MLP, sans y être insensible : la leçon l'a mesuré, d'où l'intérêt de l'augmentation de données."),
    ("single", "Que renvoie nn.MaxPool2d(2) appliqué au carré [[1, 5], [3, 2]] ?", None,
     ["[[2.75]]", "[[5]]", "[[1]]", "[[11]]"], [1],
     "Le max pooling 2 × 2 garde la valeur maximale de chaque zone de 2 × 2 : ici 5. Le pooling moyen donnerait 2,75."),
    ("single", "Ce message apparaît au premier passage d'un CNN : « mat1 and mat2 shapes cannot be multiplied (32x5408 and 6272x10) ». Que faut-il corriger ?", None,
     ["Le nombre de classes", "La taille du lot, qui doit valoir 6272", "Le type des étiquettes", "La taille d'entrée de la couche nn.Linear, qui doit valoir 5408"], [3],
     "Après Flatten, chaque exemple compte 5 408 valeurs, mais la couche dense en attend 6 272. Il faut nn.Linear(5408, 10), ou corriger le padding si la taille spatiale n'est pas celle prévue."),
    ("single", "Avec batch_first=True, quelle forme a un lot de 32 séquences de 50 pas, avec 3 caractéristiques par pas ?", None,
     ["(50, 32, 3)", "(32, 50, 3)", "(32, 3, 50)", "(3, 32, 50)"], [1],
     "Avec batch_first=True, l'ordre est (lot, longueur, caractéristiques) : (32, 50, 3). Sans cette option, PyTorch attend (longueur, lot, caractéristiques)."),
    ("multiple", "Que renvoie lstm(x) pour un nn.LSTM ?", None,
     ["Les sorties (état caché à chaque pas)", "Un tuple (h_n, c_n) : état caché final et cellule mémoire finale",
      "Les gradients des poids", "La perte"], [0, 1],
     "Un LSTM renvoie sorties, (h_n, c_n). Un GRU ou un RNN simple renvoie seulement sorties, h_n, car ils n'ont pas de cellule mémoire."),
    ("single", "Pourquoi les LSTM retiennent-ils mieux l'information sur de longues séquences qu'un RNN simple ?", None,
     ["Leurs portes et leur cellule mémoire limitent la disparition du gradient", "Ils ont moins de paramètres", "Ils lisent la séquence à l'envers", "Ils utilisent des convolutions"], [0],
     "La cellule mémoire est mise à jour par addition, sous le contrôle des portes d'oubli, d'entrée et de sortie : le gradient peut ainsi circuler sur de nombreux pas sans s'évanouir."),
    ("true_false", "Pour évaluer un modèle de prévision de séries temporelles, il faut découper entraînement et test dans l'ordre du temps.", None,
     ["Vrai", "Faux"], [0],
     "Un découpage aléatoire mélange passé et futur : des fenêtres de test presque identiques à des fenêtres d'entraînement rendent le score trop optimiste. On entraîne sur le passé et on teste sur la période suivante."),
]

QUIZ_M5 = [
    ("single", "Quelle est la façon recommandée de sauvegarder un modèle PyTorch ?", None,
     ["torch.save(modele, chemin)", "pickle.dump(modele.forward, fichier)", "torch.save(modele.state_dict(), chemin)", "modele.save(chemin)"], [2],
     "On sauvegarde le state_dict (les tenseurs de paramètres). Le rechargement se fait dans un modèle recréé avec le même code, sans dépendre de pickle pour le code du modèle."),
    ("multiple", "Après modele.load_state_dict(torch.load(chemin, weights_only=True)), que faut-il faire avant de prédire ?", None,
     ["Appeler modele.eval()", "Prédire dans un bloc torch.no_grad()",
      "Réinitialiser l'optimiseur", "Appeler perte.backward()"], [0, 1],
     "eval() désactive le dropout et fige la normalisation par lot ; no_grad() évite d'enregistrer le graphe. Ni optimiseur ni rétropropagation ne servent pour prédire."),
    ("single", "Pourquoi utiliser weights_only=True avec torch.load ?", None,
     ["Pour empêcher l'exécution de code arbitraire contenu dans un fichier pickle", "Pour charger plus vite", "Pour ne charger que les poids sans les biais", "Pour convertir les poids en float16"], [0],
     "Le format de torch.save repose sur pickle, qui peut exécuter du code au chargement. weights_only=True n'autorise que les tenseurs et types simples ; c'est la valeur par défaut depuis PyTorch 2.6."),
    ("single", "Que faut-il ajouter au state_dict du modèle pour pouvoir reprendre un entraînement avec Adam exactement là où il s'est arrêté ?", None,
     ["Rien, les poids suffisent", "Le code source de PyTorch", "Les gradients de la dernière étape", "Le state_dict de l'optimiseur (et le numéro d'époque)"], [3],
     "Adam conserve des moyennes de gradients pour chaque paramètre. Sans l'état de l'optimiseur, la reprise repartirait de zéro sur ce point et la trajectoire serait différente."),
    ("single", "Lors d'un transfert d'apprentissage par extraction de caractéristiques, que fait-on ?", None,
     ["On réentraîne tout le réseau avec un grand taux d'apprentissage", "On gèle le réseau pré-entraîné et on entraîne seulement une nouvelle couche de sortie", "On supprime les premières couches", "On entraîne de zéro avec la même architecture"], [1],
     "On réutilise les représentations apprises (couches gelées) et on n'entraîne qu'une nouvelle tête adaptée à la nouvelle tâche, ce qui fonctionne même avec peu d'exemples."),
    ("single", "Comment gèle-t-on les paramètres d'un module en PyTorch ?", None,
     ["p.requires_grad = False pour chaque paramètre p", "module.eval()", "with torch.no_grad(): module", "module.zero_grad()"], [0],
     "requires_grad = False empêche le calcul du gradient et donc la mise à jour. eval() change seulement le comportement de certaines couches, no_grad est temporaire et zero_grad efface des gradients."),
    ("multiple", "Quelles affirmations sur l'auto-attention sont exactes ?", None,
     ["Chaque élément peut accéder directement à tous les autres éléments de la séquence",
      "Les poids d'attention d'un élément somment à 1 grâce au softmax",
      "Elle tient compte de l'ordre des éléments sans aucun ajout",
      "Les calculs pour tous les éléments peuvent se faire en parallèle"], [0, 1, 3],
     "L'attention relie chaque élément à tous les autres, normalise les poids par un softmax et se calcule en parallèle. En revanche, elle ignore l'ordre : il faut ajouter un encodage de position."),
    ("single", "Dans la formule softmax(Q·Kᵀ/√d)·V, à quoi sert la division par √d ?", None,
     ["À normaliser les valeurs V", "À rendre la matrice symétrique", "À éviter des produits scalaires trop grands qui rendraient le softmax trop « tranchant »", "À compter le nombre de têtes"], [2],
     "Les produits scalaires grandissent avec la dimension d ; sans mise à l'échelle, le softmax saturerait (presque tout le poids sur un seul élément) et les gradients deviendraient très faibles."),
    ("true_false", "Un modèle pré-entraîné peut recevoir des images préparées différemment de celles de son entraînement sans perte de performance.", None,
     ["Vrai", "Faux"], [1],
     "Le modèle a appris sur des entrées d'une taille et d'une normalisation précises. Des entrées préparées autrement dégradent les prédictions, d'où les transformations fournies avec les poids pré-entraînés."),
    ("single", "Dans le mini-projet, pourquoi le score sur le jeu de test est-il une estimation fiable ?", None,
     ["Parce que le test est le plus grand des trois jeux", "Parce que l'augmentation de données a été appliquée au test", "Parce que le modèle a été entraîné sur le test", "Parce que le test n'a servi à aucune décision : l'arrêt et les choix se sont faits sur la validation"], [3],
     "Le test a été mis de côté dès le départ et utilisé une seule fois. L'early stopping s'appuyait sur la validation : aucune décision n'a pu « s'ajuster » au test."),
]
