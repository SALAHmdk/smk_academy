"""Contenu de la formation « Statistiques pour la data » (SMK Academy).

Blocs ```python pour les exemples (numpy, pandas, scipy), ```text pour la sortie réelle,
```solution-python pour les corrections. Chaque bloc suivi d'un bloc ```text est exécuté par
scripts/check_code_blocks.py, qui compare sa sortie au bloc ```text.
Les formules sont écrites en texte lisible (pas de LaTeX).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("statistiques_m3_m5", _Path(__file__).with_name("statistiques_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "statistiques",
    "title": "Statistiques pour la data",
    "subtitle": "Les notions indispensables pour analyser des données.",
    "description": (
        "Les statistiques sont le socle de l'analyse de données et du machine learning. Cette formation part "
        "des statistiques descriptives (moyenne, médiane, écart-type, quantiles), passe par les probabilités, "
        "la loi normale et l'échantillonnage, puis aborde les intervalles de confiance, les tests d'hypothèses, "
        "la corrélation et la régression linéaire simple. Chaque notion est illustrée par des calculs exécutés "
        "avec Python (numpy, pandas, scipy), des exercices corrigés et un quiz noté sur 20 par module."
    ),
    "category": "Data Science",
    "category_slug": "data-science",
    "topic": "Statistiques",
    "cover_label": "Σ",
    "level": "debutant",
    "duration_minutes": 600,
    "objectives": [
        "Décrire une distribution (tendance centrale, dispersion, forme)",
        "Comprendre probabilités et tests (loi normale, intervalles de confiance, t de Student, khi-deux)",
        "Interpréter une corrélation et une régression linéaire simple, sans confondre corrélation et causalité",
    ],
    "prerequisites": [
        "Mathématiques de niveau lycée",
        "Notions de base de Python conseillées pour reproduire les calculs",
    ],
    "status": "published",
    "is_premium": False,
    "position": 32,
}

# ---------------------------------------------------------------------------
# Module 1 — Décrire des données
# ---------------------------------------------------------------------------
M1_L1 = r"""
## À quoi servent les statistiques ?

Les statistiques regroupent les méthodes qui permettent de **résumer**, de **comprendre** et de **tirer des conclusions** à partir de données. On distingue deux grandes familles :

- la **statistique descriptive** résume les données dont on dispose : une moyenne, un pourcentage, un graphique… ;
- la **statistique inférentielle** (du verbe *inférer*, « tirer une conclusion ») utilise un échantillon pour dire quelque chose d'une population plus large, en mesurant l'incertitude : intervalles de confiance, tests d'hypothèses.

Cette formation suit cet ordre : on apprend d'abord à décrire, puis à raisonner avec le hasard, enfin à conclure prudemment. Tous les calculs sont faits avec Python et trois bibliothèques : **numpy** (calcul numérique), **pandas** (tableaux de données) et **scipy** (fonctions statistiques).

> Vous n'êtes pas obligé de programmer pour suivre la formation : chaque calcul est aussi expliqué « à la main ». Le code vous permet de vérifier et de passer à l'échelle.

## Le vocabulaire de base

| Terme | Définition | Exemple |
|---|---|---|
| **Population** | L'ensemble complet que l'on veut étudier | Tous les clients d'une boutique en ligne |
| **Individu** (ou unité statistique) | Un élément de la population | Un client |
| **Échantillon** | La partie de la population effectivement observée | 500 clients interrogés |
| **Variable** | Une caractéristique mesurée sur chaque individu | L'âge, la ville, le montant du panier |
| **Observation** | La valeur d'une variable pour un individu | « Lyon », « 42,50 € » |

Dans un tableau de données (un *DataFrame* pandas, un tableur), chaque **ligne** est un individu et chaque **colonne** une variable.

## Les types de variables

Le type d'une variable détermine les calculs qui ont un sens. C'est la première question à se poser devant un jeu de données.

| Type | Sous-type | Caractéristique | Exemples |
|---|---|---|---|
| **Qualitative** (catégorielle) | Nominale | Des catégories sans ordre | Ville, couleur, moyen de paiement |
| | Ordinale | Des catégories ordonnées | Satisfaction (faible < moyenne < élevée), taille S/M/L |
| **Quantitative** (numérique) | Discrète | Des valeurs isolées, souvent des comptages | Nombre d'achats, nombre d'enfants |
| | Continue | N'importe quelle valeur dans un intervalle | Montant, taille, durée, température |

Quelques conséquences pratiques :

- calculer la **moyenne** d'une variable nominale n'a aucun sens (la « moyenne des villes » ?) ;
- pour une variable ordinale, on peut parler de **médiane** ou de « au moins moyenne », mais l'écart entre « faible » et « moyenne » n'est pas forcément le même qu'entre « moyenne » et « élevée » ;
- un **code numérique** n'est pas forcément une quantité : un code postal, un numéro client ou un code produit sont des variables qualitatives, même s'ils s'écrivent avec des chiffres.

> Piège classique : une variable codée 1, 2, 3 pour « faible, moyenne, élevée » reste ordinale. Sa « moyenne » de 2,1 est difficile à interpréter.

## Observer les types dans pandas

Voici un petit jeu de données fictif de huit clients :

```python
import pandas as pd

clients = pd.DataFrame({
    "ville": ["Lyon", "Paris", "Lyon", "Nantes", "Paris", "Lyon", "Lille", "Paris"],
    "satisfaction": ["élevée", "moyenne", "élevée", "faible", "moyenne", "élevée", "moyenne", "faible"],
    "nb_achats": [3, 1, 4, 2, 1, 5, 2, 3],
    "panier": [42.5, 18.0, 61.2, 25.9, 30.4, 75.0, 22.8, 39.1],
})
print(clients.dtypes)
```

```text
ville               str
satisfaction        str
nb_achats         int64
panier          float64
dtype: object
```

pandas indique le **type informatique** de chaque colonne : `str` pour du texte (les versions de pandas antérieures à la 3.0 affichent `object`), `int64` pour des entiers, `float64` pour des nombres décimaux. Attention : le type informatique ne dit pas tout. `nb_achats` est un entier (variable discrète), `panier` un décimal (variable continue), mais rien n'indique à pandas que `satisfaction` est ordonnée. C'est à vous de le préciser.

## Le tableau de fréquences

Pour une variable qualitative, le premier résumé est le **tableau de fréquences** :

- l'**effectif** d'une modalité est le nombre d'individus qui la présentent ;
- la **fréquence** (ou proportion) est l'effectif divisé par l'effectif total `n`. La somme des fréquences vaut 1 (soit 100 %).

```python
import pandas as pd

villes = pd.Series(["Lyon", "Paris", "Lyon", "Nantes", "Paris", "Lyon", "Lille", "Paris"], name="ville")
print(villes.value_counts())
print(villes.value_counts(normalize=True))
```

```text
ville
Lyon      3
Paris     3
Nantes    1
Lille     1
Name: count, dtype: int64
ville
Lyon      0.375
Paris     0.375
Nantes    0.125
Lille     0.125
Name: proportion, dtype: float64
```

Lyon apparaît 3 fois sur 8 : sa fréquence est 3 / 8 = 0,375, soit 37,5 %. La modalité la plus fréquente s'appelle le **mode** (ici, il y en a deux : Lyon et Paris).

## Variables ordinales et fréquences cumulées

Pour une variable ordonnée, on ajoute la **fréquence cumulée** : la proportion d'individus dont la valeur est inférieure ou égale à une modalité. Il faut d'abord déclarer l'ordre avec `pd.Categorical(..., ordered=True)` :

```python
import pandas as pd

satisfaction = ["élevée", "moyenne", "élevée", "faible", "moyenne", "élevée", "moyenne", "faible"]
niveaux = ["faible", "moyenne", "élevée"]
sat = pd.Series(pd.Categorical(satisfaction, categories=niveaux, ordered=True))

tableau = sat.value_counts(sort=False).to_frame("effectif")
tableau["fréquence"] = tableau["effectif"] / tableau["effectif"].sum()
tableau["fréq. cumulée"] = tableau["fréquence"].cumsum()
print(tableau)
print("Niveau minimal observé :", sat.min())
```

```text
         effectif  fréquence  fréq. cumulée
faible          2      0.250          0.250
moyenne         3      0.375          0.625
élevée          3      0.375          1.000
Niveau minimal observé : faible
```

Lecture : 62,5 % des clients ont une satisfaction **au plus** moyenne. Une fréquence cumulée n'a de sens que si les modalités sont ordonnées : pour des villes, elle dépendrait de l'ordre arbitraire choisi.

## Variables continues : regrouper en classes

Une variable continue prend rarement deux fois la même valeur : un tableau de fréquences valeur par valeur serait illisible. On regroupe alors les valeurs en **classes** (intervalles) avec `pd.cut` :

```python
import pandas as pd

paniers = pd.Series([42.5, 18.0, 61.2, 25.9, 30.4, 75.0, 22.8, 39.1, 12.6, 54.3])
classes = pd.cut(paniers, bins=[0, 20, 40, 60, 80])
print(classes.value_counts(sort=False))
```

```text
(0, 20]     2
(20, 40]    4
(40, 60]    2
(60, 80]    2
Name: count, dtype: int64
```

La notation `(20, 40]` désigne l'intervalle « strictement plus de 20, jusqu'à 40 inclus ». C'est exactement ce que représente un **histogramme** : une barre par classe, de hauteur proportionnelle à l'effectif. Le choix des classes influence la lecture : des classes trop larges masquent les détails, des classes trop étroites créent du bruit.

## À retenir

- Population, individu, échantillon, variable : une ligne du tableau = un individu, une colonne = une variable.
- Variables **qualitatives** (nominales ou ordinales) et **quantitatives** (discrètes ou continues) : le type détermine les calculs permis.
- Un code numérique (code postal, identifiant) reste une variable qualitative.
- Le tableau de fréquences donne effectifs et proportions ; la fréquence cumulée exige un ordre.
- Une variable continue se résume par classes (`pd.cut`), comme dans un histogramme.

## Exercices

### Exercice 1 — Identifier les types

Donnez le type de chaque variable : (a) le département de naissance codé « 69 », « 75 »… ; (b) le nombre de connexions par semaine ; (c) le temps passé sur une page, en secondes ; (d) le niveau d'études (bac, licence, master, doctorat).

```solution-text
(a) Qualitative nominale : le code 69 désigne un département, pas une quantité (69 + 75 n'a pas de sens).
(b) Quantitative discrète : c'est un comptage (0, 1, 2…).
(c) Quantitative continue : une durée peut prendre n'importe quelle valeur positive.
(d) Qualitative ordinale : les niveaux sont ordonnés, mais l'écart entre deux niveaux n'est pas mesurable.
```

### Exercice 2 — Tableau de fréquences

Un sondage donne les moyens de paiement suivants : carte, carte, virement, espèces, carte, virement, carte, carte, espèces, carte. Affichez les effectifs et les fréquences en pourcentage, arrondies à 1 décimale.

```solution-python
import pandas as pd

paiements = pd.Series(["carte", "carte", "virement", "espèces", "carte",
                       "virement", "carte", "carte", "espèces", "carte"])
print(paiements.value_counts())
print((paiements.value_counts(normalize=True) * 100).round(1))
```

```text
carte       6
virement    2
espèces     2
Name: count, dtype: int64
carte       60.0
virement    20.0
espèces     20.0
Name: proportion, dtype: float64
```

### Exercice 3 — Fréquences cumulées

Des clients ont noté un service : « bien », « passable », « très bien », « bien », « bien », « mauvais », « très bien », « passable ». L'ordre est mauvais < passable < bien < très bien. Quelle proportion de notes est au plus « passable » ?

```solution-python
import pandas as pd

notes = ["bien", "passable", "très bien", "bien", "bien", "mauvais", "très bien", "passable"]
ordre = ["mauvais", "passable", "bien", "très bien"]
s = pd.Series(pd.Categorical(notes, categories=ordre, ordered=True))
cumul = s.value_counts(sort=False, normalize=True).cumsum()
print(cumul)
```

```text
mauvais      0.125
passable     0.375
bien         0.750
très bien    1.000
Name: proportion, dtype: float64
```

37,5 % des notes sont au plus « passable » (1 « mauvais » et 2 « passable » sur 8).
"""

M1_L2 = r"""
## Résumer par une valeur centrale

Face à une série de nombres, la première question est souvent : « quelle est la valeur typique ? ». Les **indicateurs de tendance centrale** y répondent. Les trois principaux sont la moyenne, la médiane et le mode. Ils ne disent pas la même chose, et savoir lequel choisir est une compétence essentielle.

## La moyenne arithmétique

La **moyenne** (en anglais *mean*) est la somme des valeurs divisée par leur nombre :

```text
moyenne = (x1 + x2 + … + xn) / n
```

Prenons les salaires nets mensuels (fictifs) des dix salariés d'une petite entreprise, en euros :

```python
import numpy as np

salaires = np.array([1850, 1920, 2010, 2050, 2100, 2180, 2250, 2400, 2600, 6500])
print("Somme :", salaires.sum())
print("Effectif :", salaires.size)
print("Moyenne :", salaires.mean())
```

```text
Somme : 25860
Effectif : 10
Moyenne : 2586.0
```

La moyenne vaut 25 860 / 10 = 2 586 €. Pourtant, neuf salariés sur dix gagnent **moins** que cette moyenne ! Un seul salaire élevé (6 500 €, celui de la dirigeante) suffit à la tirer vers le haut. On dit que la moyenne est **sensible aux valeurs extrêmes**.

Une propriété utile : la somme des écarts à la moyenne est toujours nulle. La moyenne est le « point d'équilibre » des données.

```python
import numpy as np

salaires = np.array([1850, 1920, 2010, 2050, 2100, 2180, 2250, 2400, 2600, 6500])
ecarts = salaires - salaires.mean()
print(ecarts)
print("Somme des écarts :", ecarts.sum())
```

```text
[-736. -666. -576. -536. -486. -406. -336. -186.   14. 3914.]
Somme des écarts : 0.0
```

## La médiane

La **médiane** partage la série **triée** en deux moitiés de même effectif : au moins la moitié des valeurs lui sont inférieures ou égales, au moins la moitié supérieures ou égales.

- si `n` est impair, c'est la valeur du milieu (rang (n + 1) / 2) ;
- si `n` est pair, c'est la moyenne des deux valeurs du milieu (rangs n / 2 et n / 2 + 1).

Nos dix salaires sont déjà triés ; les 5e et 6e valeurs sont 2 100 et 2 180 :

```python
import numpy as np

salaires = np.array([1850, 1920, 2010, 2050, 2100, 2180, 2250, 2400, 2600, 6500])
print("Médiane :", np.median(salaires))

# Le salaire de la dirigeante passe à 15 000 € : la médiane ne bouge pas
salaires_2 = salaires.copy()
salaires_2[-1] = 15000
print("Nouvelle moyenne :", salaires_2.mean())
print("Nouvelle médiane :", np.median(salaires_2))
```

```text
Médiane : 2140.0
Nouvelle moyenne : 3436.0
Nouvelle médiane : 2140.0
```

La médiane (2 140 €) décrit mieux le salaire « typique ». Elle est **robuste** : modifier une valeur extrême ne la change pas. C'est pourquoi les instituts statistiques publient souvent un revenu ou un prix **médian** plutôt que moyen.

> La médiane exige des données triées… mais `np.median` et pandas trient pour vous. À la main, n'oubliez jamais cette étape.

## Le mode

Le **mode** est la valeur (ou la modalité) la plus fréquente. C'est le seul indicateur central utilisable pour une variable **nominale**. Une série peut avoir plusieurs modes.

```python
import pandas as pd

pointures = pd.Series([38, 39, 39, 40, 41, 41, 41, 42, 43, 44])
couleurs = pd.Series(["bleu", "noir", "noir", "blanc", "bleu"])
print(pointures.mode().tolist())
print(couleurs.mode().tolist())
```

```text
[41]
['bleu', 'noir']
```

`mode()` renvoie toujours une série, car il peut y avoir des ex æquo : ici « bleu » et « noir » apparaissent deux fois chacun.

## Quel indicateur choisir ?

| Situation | Indicateur conseillé | Pourquoi |
|---|---|---|
| Variable nominale | Mode | Seul calcul possible |
| Variable ordinale | Médiane (ou mode) | Utilise l'ordre sans supposer des écarts égaux |
| Quantitative, distribution symétrique sans valeurs extrêmes | Moyenne | Utilise toute l'information |
| Quantitative, distribution asymétrique (revenus, prix immobiliers, durées) | Médiane | Robuste aux valeurs extrêmes |

Dans le doute, calculez **les deux** : un grand écart entre moyenne et médiane est en soi une information. Ici, moyenne (2 586) > médiane (2 140) signale une **asymétrie à droite** : quelques grandes valeurs tirent la moyenne vers le haut.

## La moyenne pondérée

Quand les valeurs n'ont pas toutes le même poids, on utilise la **moyenne pondérée** :

```text
moyenne pondérée = (w1 × x1 + w2 × x2 + … + wn × xn) / (w1 + w2 + … + wn)
```

Exemple : une moyenne d'examen avec coefficients.

```python
import numpy as np

notes = np.array([12, 15, 9])
coefficients = np.array([2, 3, 1])
print("Moyenne simple :", round(notes.mean(), 2))
print("Moyenne pondérée :", np.average(notes, weights=coefficients))
```

```text
Moyenne simple : 12.0
Moyenne pondérée : 13.0
```

Calcul à la main : (2 × 12 + 3 × 15 + 1 × 9) / (2 + 3 + 1) = 78 / 6 = 13.

Autre cas fréquent : calculer une moyenne à partir d'un **tableau de fréquences**. Si 4 clients ont fait 1 achat, 3 en ont fait 2 et 1 en a fait 5, le nombre moyen d'achats est (4 × 1 + 3 × 2 + 1 × 5) / 8 = 15 / 8 = 1,875. Faire la moyenne de 1, 2 et 5 (soit 2,67) serait une erreur : chaque valeur doit compter autant de fois qu'elle apparaît.

## Avec pandas : par groupe

En pratique, on calcule souvent ces indicateurs par groupe avec `groupby` :

```python
import pandas as pd

ventes = pd.DataFrame({
    "magasin": ["Nord", "Nord", "Nord", "Sud", "Sud", "Sud", "Sud"],
    "montant": [25.0, 40.0, 31.0, 18.0, 22.0, 20.0, 120.0],
})
print(ventes.groupby("magasin")["montant"].agg(["count", "mean", "median"]))
```

```text
         count  mean  median
magasin
Nord         3  32.0    31.0
Sud          4  45.0    21.0
```

Le magasin Sud a la moyenne la plus élevée (45 €), mais c'est dû à un seul ticket de 120 € : sa médiane (21 €) est bien inférieure à celle du Nord. Les deux indicateurs racontent ici deux histoires différentes, et il faut les présenter ensemble.

## À retenir

- Moyenne = somme / effectif ; elle utilise toutes les valeurs mais est **sensible aux valeurs extrêmes**.
- Médiane = valeur qui coupe la série **triée** en deux ; elle est **robuste**.
- Mode = valeur la plus fréquente, seul indicateur central pour une variable nominale ; il peut y en avoir plusieurs.
- Moyenne nettement supérieure à la médiane : signe d'une asymétrie à droite.
- Moyenne pondérée : `np.average(x, weights=w)` ; indispensable avec des coefficients ou un tableau de fréquences.

## Exercices

### Exercice 1 — Moyenne et médiane à la main

Durées de livraison (en jours) : 2, 3, 3, 4, 5, 3, 14. Calculez la moyenne et la médiane, puis vérifiez avec numpy. Lequel des deux indicateurs décrit le mieux un délai « habituel » ?

```solution-python
import numpy as np

durees = np.array([2, 3, 3, 4, 5, 3, 14])
# Somme = 34, n = 7, moyenne = 34 / 7
print(round(durees.mean(), 2))
# Série triée : 2, 3, 3, 3, 4, 5, 14 -> valeur du milieu (4e) = 3
print(np.median(durees))
```

```text
4.86
3.0
```

La médiane (3 jours) décrit mieux le délai habituel : la livraison de 14 jours, exceptionnelle, gonfle la moyenne à environ 4,86 jours.

### Exercice 2 — Moyenne à partir d'un tableau de fréquences

Dans une classe, 5 élèves ont 0 frère ou sœur, 9 en ont 1, 4 en ont 2 et 2 en ont 3. Calculez le nombre moyen de frères et sœurs.

```solution-python
import numpy as np

valeurs = np.array([0, 1, 2, 3])
effectifs = np.array([5, 9, 4, 2])
print(effectifs.sum(), "élèves")
print(np.average(valeurs, weights=effectifs))
```

```text
20 élèves
1.15
```

(5 × 0 + 9 × 1 + 4 × 2 + 2 × 3) / 20 = 23 / 20 = 1,15.

### Exercice 3 — Note manquante

Un étudiant a 11 et 14 dans deux matières de coefficient 1, et passe un examen de coefficient 2. Quelle note minimale doit-il obtenir pour avoir 12 de moyenne pondérée ?

```solution-python
# (11 + 14 + 2 * x) / 4 = 12  ->  25 + 2x = 48  ->  x = 11.5
x = (12 * 4 - 11 - 14) / 2
print(x)
```

```text
11.5
```
"""

M1_L3 = r"""
## Pourquoi mesurer la dispersion ?

Deux séries peuvent avoir la même moyenne et être très différentes. Voici les notes (sur 20) de deux groupes de cinq étudiants :

```python
import numpy as np

groupe_a = np.array([8, 9, 10, 11, 12])
groupe_b = np.array([2, 6, 10, 14, 18])
print(groupe_a.mean(), groupe_b.mean())
```

```text
10.0 10.0
```

Même moyenne, mais le groupe B est bien plus hétérogène. Les **indicateurs de dispersion** mesurent à quel point les valeurs s'écartent les unes des autres, ou de leur centre.

## L'étendue

L'**étendue** (en anglais *range*) est l'écart entre la plus grande et la plus petite valeur : `étendue = max − min`. Elle vaut 12 − 8 = 4 pour le groupe A et 18 − 2 = 16 pour le groupe B. Simple, mais elle ne dépend que de deux valeurs : une seule valeur extrême la fait exploser.

```python
import numpy as np

groupe_b = np.array([2, 6, 10, 14, 18])
print(np.ptp(groupe_b))  # ptp = « peak to peak » : max - min
```

```text
16
```

## La variance et l'écart-type

L'idée est de mesurer l'écart **moyen** à la moyenne. On ne peut pas simplement faire la moyenne des écarts (elle vaut toujours 0, voir la leçon précédente). On fait donc la moyenne des écarts **au carré** : c'est la **variance**. Puis on prend la racine carrée pour revenir à l'unité des données : c'est l'**écart-type** (en anglais *standard deviation*, abrégé *SD*).

Calcul détaillé pour le groupe A (moyenne 10) :

| Valeur x | Écart (x − 10) | Écart au carré |
|---|---|---|
| 8 | −2 | 4 |
| 9 | −1 | 1 |
| 10 | 0 | 0 |
| 11 | 1 | 1 |
| 12 | 2 | 4 |
| | **Somme** | **10** |

Reste à diviser cette somme des carrés (10) par… `n` ou `n − 1` ? Tout dépend de ce que représentent vos données.

## Population ou échantillon : n ou n − 1

**Cas 1 — vos données sont toute la population** (par exemple les cinq étudiants du groupe A, et rien d'autre ne vous intéresse). On divise par `n` :

```text
variance de population     σ² = Σ (xi − μ)² / n
écart-type de population   σ  = √σ²
```

(μ, lettre grecque « mu », désigne la moyenne de la population ; σ, « sigma », son écart-type.)

**Cas 2 — vos données sont un échantillon** et vous voulez **estimer** la dispersion de la population dont il est issu. On divise par `n − 1` :

```text
variance d'échantillon     s² = Σ (xi − x̄)² / (n − 1)
écart-type d'échantillon   s  = √s²
```

(x̄, « x barre », désigne la moyenne de l'échantillon.)

Pourquoi `n − 1` ? Les écarts sont calculés par rapport à x̄, la moyenne de l'échantillon lui-même, qui est « au centre » de ces données. Les écarts à x̄ sont donc en moyenne un peu plus petits que les écarts à la vraie moyenne μ, inconnue. Diviser par `n − 1` au lieu de `n` corrige ce biais : on obtient un estimateur **sans biais** de la variance de la population (c'est la **correction de Bessel**). On parle aussi de `n − 1` **degrés de liberté** : une fois x̄ connue, seuls n − 1 écarts sont libres, le dernier est imposé (leur somme vaut 0).

Pour le groupe A : variance de population = 10 / 5 = 2 ; variance d'échantillon = 10 / 4 = 2,5.

## Le paramètre ddof : attention aux valeurs par défaut

numpy et pandas n'ont **pas** le même comportement par défaut. Le paramètre `ddof` (*delta degrees of freedom*) indique ce que l'on retranche à `n` au dénominateur :

```python
import numpy as np
import pandas as pd

x = np.array([8, 9, 10, 11, 12])

print("numpy, défaut (ddof=0) :", np.var(x), round(np.std(x), 4))
print("numpy, ddof=1          :", np.var(x, ddof=1), round(np.std(x, ddof=1), 4))

s = pd.Series(x)
print("pandas, défaut (ddof=1):", s.var(), round(s.std(), 4))
print("pandas, ddof=0         :", s.var(ddof=0), round(s.std(ddof=0), 4))
```

```text
numpy, défaut (ddof=0) : 2.0 1.4142
numpy, ddof=1          : 2.5 1.5811
pandas, défaut (ddof=1): 2.5 1.5811
pandas, ddof=0         : 2.0 1.4142
```

| Outil | Défaut | Formule |
|---|---|---|
| `np.var`, `np.std` | `ddof=0` | Population (÷ n) |
| `Series.var`, `Series.std` (pandas) | `ddof=1` | Échantillon (÷ n − 1) |
| `statistics.pstdev` / `statistics.stdev` (module standard) | — | Population / échantillon |
| Excel : `STDEV.P` / `STDEV.S` (en français `ECARTYPE.PEARSON` / `ECARTYPE.STANDARD`) | — | Population / échantillon |

> Règle pratique : en analyse de données, vos données sont presque toujours un **échantillon** d'un phénomène plus large (les clients de ce mois, les mesures de cette semaine). Utilisez `ddof=1` et écrivez-le explicitement, même avec pandas : votre code sera lisible sans connaître les valeurs par défaut.

La différence entre les deux formules devient négligeable quand `n` est grand (diviser par 999 ou par 1 000 change peu), mais elle compte pour de petits échantillons.

## Interpréter l'écart-type

L'écart-type s'exprime dans **l'unité des données** (des points de note, des euros, des secondes), alors que la variance est en unité au carré (des « euros au carré », peu parlant). C'est pourquoi on communique plutôt l'écart-type.

```python
import numpy as np

groupe_a = np.array([8, 9, 10, 11, 12])
groupe_b = np.array([2, 6, 10, 14, 18])
print("Écart-type A :", round(groupe_a.std(ddof=1), 2))
print("Écart-type B :", round(groupe_b.std(ddof=1), 2))
```

```text
Écart-type A : 1.58
Écart-type B : 6.32
```

Lecture : les notes du groupe B s'écartent typiquement d'environ 6 points de la moyenne, contre environ 1,6 point pour le groupe A. Comme la moyenne, l'écart-type est **sensible aux valeurs extrêmes** (les écarts sont élevés au carré, ce qui amplifie les grands écarts).

## Le coefficient de variation

Comment comparer la dispersion de grandeurs d'ordres différents (le prix d'un café et celui d'une voiture) ? Le **coefficient de variation** rapporte l'écart-type à la moyenne :

```text
CV = écart-type / moyenne      (souvent exprimé en %)
```

```python
import numpy as np

cafe = np.array([1.8, 2.0, 2.2, 2.0, 2.5])           # prix en euros
voiture = np.array([18000, 21000, 19500, 22000, 20500])
for nom, x in [("café", cafe), ("voiture", voiture)]:
    cv = x.std(ddof=1) / x.mean()
    print(f"{nom:8} moyenne={x.mean():8.2f}  écart-type={x.std(ddof=1):7.2f}  CV={cv:.1%}")
```

```text
café     moyenne=    2.10  écart-type=   0.26  CV=12.6%
voiture  moyenne=20200.00  écart-type=1524.80  CV=7.5%
```

En valeur absolue, l'écart-type des voitures est énorme ; mais **relativement** à leur prix, les prix des cafés sont plus dispersés. Le CV n'a de sens que pour des variables strictement positives mesurées sur une échelle avec un vrai zéro (prix, durées, poids), pas pour des températures en degrés Celsius par exemple.

## À retenir

- Étendue = max − min : simple, mais dépend de deux valeurs seulement.
- Variance = moyenne des écarts au carré ; écart-type = racine de la variance, dans l'unité des données.
- Population : on divise par n (`ddof=0`) ; échantillon, pour estimer la population : on divise par n − 1 (`ddof=1`).
- numpy calcule par défaut avec `ddof=0`, pandas avec `ddof=1` : précisez toujours `ddof`.
- Le coefficient de variation (écart-type / moyenne) compare des dispersions relatives.

## Exercices

### Exercice 1 — Écart-type à la main

Temps de réponse d'un serveur (en millisecondes), mesurés sur un échantillon : 120, 100, 140, 110, 130. Calculez la moyenne, la somme des écarts au carré, puis l'écart-type d'échantillon. Vérifiez avec numpy.

```solution-python
import numpy as np

t = np.array([120, 100, 140, 110, 130])
moyenne = t.mean()                      # 600 / 5 = 120
sc = ((t - moyenne) ** 2).sum()         # 0 + 400 + 400 + 100 + 100 = 1000
print(moyenne, sc)
print(round((sc / (len(t) - 1)) ** 0.5, 2))   # racine(1000 / 4) = racine(250)
print(round(t.std(ddof=1), 2))
```

```text
120.0 1000.0
15.81
15.81
```

### Exercice 2 — Le piège du ddof

Un collègue calcule l'écart-type de la colonne `duree` avec `np.std(df["duree"])` et vous avec `df["duree"].std()`. Vous n'obtenez pas le même résultat. Expliquez pourquoi, puis montrez-le sur la série 4, 8, 6, 2.

```solution-python
import numpy as np
import pandas as pd

duree = pd.Series([4, 8, 6, 2])
print(round(np.std(duree.to_numpy()), 4))   # numpy : ddof=0 (divise par n = 4)
print(round(duree.std(), 4))                # pandas : ddof=1 (divise par n - 1 = 3)
```

```text
2.2361
2.582
```

numpy divise par n (formule de population), pandas par n − 1 (formule d'échantillon). Somme des écarts au carré : 1 + 9 + 1 + 9 = 20 ; racine(20 / 4) ≈ 2,236 et racine(20 / 3) ≈ 2,582.

### Exercice 3 — Comparer deux machines

Deux machines remplissent des sachets. Masses (en grammes) de la machine A : 498, 502, 501, 499, 500 ; de la machine B : 490, 510, 505, 495, 500. Laquelle est la plus régulière ? Justifiez avec l'écart-type d'échantillon.

```solution-python
import numpy as np

a = np.array([498, 502, 501, 499, 500])
b = np.array([490, 510, 505, 495, 500])
print(a.mean(), round(a.std(ddof=1), 2))
print(b.mean(), round(b.std(ddof=1), 2))
```

```text
500.0 1.58
500.0 7.91
```

Les deux machines visent bien 500 g en moyenne, mais la machine A est nettement plus régulière : ses sachets s'écartent typiquement d'environ 1,6 g de la moyenne, contre environ 7,9 g pour la machine B.
"""

# ---------------------------------------------------------------------------
# Module 2 — Distributions et probabilités
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Se situer dans une distribution

La moyenne et l'écart-type résument une série en deux nombres. Pour décrire plus finement la **distribution** (la façon dont les valeurs se répartissent), on utilise les **quantiles**, on repère les **valeurs aberrantes** et on décrit la **forme** de la distribution.

## Quantiles, quartiles et percentiles

Un **quantile** d'ordre p (entre 0 et 1) est une valeur en dessous de laquelle se trouve environ une proportion p des données. Quelques quantiles ont un nom :

| Nom | Ordre | Lecture |
|---|---|---|
| 1er quartile Q1 | 0,25 | environ 25 % des valeurs sont inférieures ou égales |
| Médiane (Q2) | 0,50 | environ la moitié des valeurs sont inférieures ou égales |
| 3e quartile Q3 | 0,75 | environ 75 % des valeurs sont inférieures ou égales |
| 9e décile D9 | 0,90 | environ 90 % des valeurs sont inférieures ou égales |
| 95e percentile | 0,95 | environ 95 % des valeurs sont inférieures ou égales |

Les percentiles sont très utilisés en informatique : « le 95e percentile du temps de réponse est de 300 ms » signifie qu'environ 95 % des requêtes répondent en 300 ms ou moins. C'est plus parlant qu'une moyenne, qui masque les requêtes lentes.

Voici les notes (sur 20) de douze étudiants :

```python
import numpy as np

notes = np.array([4, 7, 8, 9, 10, 11, 11, 12, 13, 14, 15, 17])
print(np.quantile(notes, [0.25, 0.5, 0.75]))
print(np.percentile(notes, 90))
```

```text
[ 8.75 11.   13.25]
14.9
```

`np.quantile` attend un ordre entre 0 et 1, `np.percentile` un pourcentage entre 0 et 100.

## Plusieurs méthodes de calcul

Avec 12 valeurs, aucune ne coupe la série exactement à 25 %. Il existe donc **plusieurs conventions** de calcul, et des logiciels différents peuvent donner des résultats légèrement différents. Par défaut, numpy et pandas utilisent une **interpolation linéaire** : la position (en comptant à partir de 0) du quantile d'ordre p est `p × (n − 1)`. Pour Q1 : 0,25 × 11 = 2,75. La valeur se situe donc aux trois quarts du chemin entre la valeur de position 2 (8) et celle de position 3 (9) : 8 + 0,75 × (9 − 8) = 8,75.

```python
import numpy as np

notes = np.array([4, 7, 8, 9, 10, 11, 11, 12, 13, 14, 15, 17])
print(np.quantile(notes, 0.25))                          # interpolation linéaire (défaut)
print(np.quantile(notes, 0.25, method="inverted_cdf"))   # une valeur observée
print(np.quantile(notes, 0.25, method="midpoint"))       # milieu des deux voisines
```

```text
8.75
8
8.5
```

> Ces écarts sont normaux et s'atténuent quand les données sont nombreuses. Si vous comparez vos chiffres à ceux d'un tableur ou d'un autre logiciel, vérifiez la méthode utilisée.

## Le résumé complet avec describe()

pandas regroupe les principaux indicateurs dans `describe()` :

```python
import pandas as pd

notes = pd.Series([4, 7, 8, 9, 10, 11, 11, 12, 13, 14, 15, 17])
print(notes.describe())
```

```text
count    12.000000
mean     10.916667
std       3.629634
min       4.000000
25%       8.750000
50%      11.000000
75%      13.250000
max      17.000000
dtype: float64
```

Notez que `std` est l'écart-type **d'échantillon** (`ddof=1`). Les cinq valeurs min, Q1, médiane, Q3, max forment le **résumé en cinq nombres**.

## L'écart interquartile et la boîte à moustaches

L'**écart interquartile** (en anglais *interquartile range*, IQR) est `IQR = Q3 − Q1`. Il mesure l'étendue de la moitié centrale des données. Contrairement à l'écart-type, il est **robuste** : les valeurs extrêmes ne l'influencent pas. Pour nos notes : 13,25 − 8,75 = 4,5 points.

La **boîte à moustaches** (en anglais *box plot*) représente ce résumé :

```text
        Q1     médiane   Q3
         ┌───────┬───────┐
 ├───────┤       │       ├─────────┤
 min     └───────┴───────┘         max
 4      8.75    11     13.25       17
```

La boîte contient la moitié centrale des données ; les « moustaches » s'étendent jusqu'aux valeurs les plus éloignées qui ne sont pas considérées comme aberrantes (voir ci-dessous). Les logiciels dessinent les valeurs aberrantes par des points isolés.

## Repérer les valeurs aberrantes

Une **valeur aberrante** (en anglais *outlier*) est une observation très éloignée des autres. Elle peut être une erreur de saisie (un âge de 250 ans), un problème de mesure ou un cas réel mais rare (un très gros client). Deux règles courantes :

**La règle de Tukey (1,5 × IQR)** : est signalée toute valeur inférieure à `Q1 − 1,5 × IQR` ou supérieure à `Q3 + 1,5 × IQR`.

```python
import numpy as np

durees = np.array([12, 15, 14, 10, 13, 16, 11, 14, 13, 58])   # minutes
q1, q3 = np.quantile(durees, [0.25, 0.75])
iqr = q3 - q1
bas, haut = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"Q1={q1}  Q3={q3}  IQR={iqr}  bornes=[{bas}, {haut}]")
print("Valeurs signalées :", durees[(durees < bas) | (durees > haut)])
```

```text
Q1=12.25  Q3=14.75  IQR=2.5  bornes=[8.5, 18.5]
Valeurs signalées : [58]
```

**Le score z** : on mesure l'écart à la moyenne en nombre d'écarts-types, `z = (x − moyenne) / écart-type`, et l'on signale souvent les valeurs telles que |z| > 3.

```python
import numpy as np

durees = np.array([12, 15, 14, 10, 13, 16, 11, 14, 13, 58])
z = (durees - durees.mean()) / durees.std(ddof=1)
print(np.round(z, 2))
```

```text
[-0.39 -0.18 -0.25 -0.53 -0.32 -0.11 -0.46 -0.25 -0.32  2.82]
```

Surprise : la valeur 58, manifestement anormale, a un score z de seulement 2,82. La valeur aberrante gonfle elle-même la moyenne et l'écart-type, ce qui la « masque ». Sur de petits échantillons, la règle de l'IQR, robuste, est plus fiable.

> Une valeur signalée n'est pas à supprimer automatiquement. Cherchez d'abord sa cause. Une erreur de saisie se corrige ou s'écarte (en le documentant) ; une valeur réelle fait partie du phénomène étudié. Dans le doute, présentez les résultats avec et sans elle.

## La forme d'une distribution

Une distribution peut être :

- **symétrique** : les valeurs se répartissent de façon équilibrée autour du centre ; moyenne et médiane sont proches ;
- **asymétrique à droite** (étalée vers les grandes valeurs) : une longue « queue » à droite ; la moyenne est en général supérieure à la médiane. C'est typique des revenus, des prix, des durées ;
- **asymétrique à gauche** : la queue est à gauche ; la moyenne est en général inférieure à la médiane (par exemple les notes d'un examen très facile).

Le **coefficient d'asymétrie** (en anglais *skewness*) quantifie cela : proche de 0 pour une distribution symétrique, positif pour une asymétrie à droite, négatif à gauche.

```python
import numpy as np
import pandas as pd
from scipy import stats

revenus = np.array([1200, 1350, 1400, 1500, 1550, 1600, 1700, 1800, 2100, 2600, 3500, 5200])
print("Moyenne :", revenus.mean(), " Médiane :", np.median(revenus))
print("Asymétrie (scipy) :", round(stats.skew(revenus), 2))
print("Asymétrie (pandas) :", round(pd.Series(revenus).skew(), 2))
```

```text
Moyenne : 2125.0  Médiane : 1650.0
Asymétrie (scipy) : 1.79
Asymétrie (pandas) : 2.05
```

Les deux valeurs diffèrent car scipy utilise par défaut la formule « de population » et pandas une formule corrigée pour l'échantillon (comme pour `ddof`). Les deux concluent à une nette asymétrie à droite, cohérente avec moyenne > médiane.

Un histogramme textuel aide à voir la forme :

```python
import numpy as np

revenus = np.array([1200, 1350, 1400, 1500, 1550, 1600, 1700, 1800, 2100, 2600, 3500, 5200])
effectifs, bornes = np.histogram(revenus, bins=[1000, 2000, 3000, 4000, 5000, 6000])
for e, a, b in zip(effectifs, bornes[:-1], bornes[1:]):
    print(f"[{a}, {b}) {'#' * e}")
```

```text
[1000, 2000) ########
[2000, 3000) ##
[3000, 4000) #
[4000, 5000)
[5000, 6000) #
```

## À retenir

- Le quantile d'ordre p laisse environ une proportion p des valeurs en dessous ; Q1, médiane et Q3 coupent la série en quatre.
- Plusieurs méthodes de calcul des quantiles existent ; numpy et pandas interpolent linéairement par défaut.
- IQR = Q3 − Q1 : dispersion robuste de la moitié centrale ; règle de Tukey : au-delà de 1,5 × IQR des quartiles.
- Le score z mesure un écart en écarts-types, mais une valeur extrême peut masquer sa propre anomalie.
- Asymétrie à droite : longue queue vers les grandes valeurs, moyenne en général supérieure à la médiane.

## Exercices

### Exercice 1 — Quartiles et IQR

Temps de chargement d'une page (ms) : 220, 180, 250, 200, 210, 950, 230, 190, 240. Calculez Q1, la médiane, Q3 et l'IQR avec numpy, puis les bornes de Tukey. Quelles valeurs sont signalées ?

```solution-python
import numpy as np

t = np.array([220, 180, 250, 200, 210, 950, 230, 190, 240])
q1, med, q3 = np.quantile(t, [0.25, 0.5, 0.75])
iqr = q3 - q1
print(q1, med, q3, iqr)
print(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
print(t[(t < q1 - 1.5 * iqr) | (t > q3 + 1.5 * iqr)])
```

```text
200.0 220.0 240.0 40.0
140.0 300.0
[950]
```

Le chargement de 950 ms est signalé. Avant de l'écarter, il faut vérifier sa cause (incident réseau, cache vide…).

### Exercice 2 — Lire un percentile

Le 90e percentile des montants de commande d'un site vaut 85 €. Laquelle de ces phrases est correcte ? (a) 90 % des commandes valent 85 € ; (b) environ 90 % des commandes valent au plus 85 € ; (c) la commande moyenne vaut 85 € × 0,9.

```solution-text
(b). Un percentile est un seuil : environ 90 % des valeurs sont inférieures ou égales à 85 €,
et environ 10 % sont supérieures. Il ne dit rien directement de la moyenne.
```

### Exercice 3 — Diagnostiquer la forme

Pour des durées de séjour à l'hôpital (en jours) : 2, 3, 3, 4, 4, 5, 6, 8, 15, 21, calculez la moyenne, la médiane et le coefficient d'asymétrie de pandas. Concluez sur la forme.

```solution-python
import pandas as pd

sejours = pd.Series([2, 3, 3, 4, 4, 5, 6, 8, 15, 21])
print(sejours.mean(), sejours.median(), round(sejours.skew(), 2))
```

```text
7.1 4.5 1.69
```

La moyenne (7,1 jours) dépasse nettement la médiane (4,5 jours) et l'asymétrie est positive : la distribution est asymétrique à droite, à cause de quelques longs séjours. La médiane décrit mieux le séjour typique.
"""

M2_L2 = r"""
## Le langage des probabilités

Les statistiques inférentielles reposent sur les **probabilités** : elles mesurent les chances qu'un événement se produise. Quelques définitions :

- une **expérience aléatoire** a plusieurs résultats possibles, sans qu'on puisse prédire lequel (lancer un dé, tirer un client au hasard) ;
- l'**univers** Ω (« oméga ») est l'ensemble des résultats possibles : {1, 2, 3, 4, 5, 6} pour un dé ;
- un **événement** est un ensemble de résultats : « obtenir un nombre pair » = {2, 4, 6} ;
- la **probabilité** P(A) d'un événement A est un nombre entre 0 (impossible) et 1 (certain).

Quand tous les résultats sont **équiprobables** (également probables), on calcule :

```text
P(A) = nombre de résultats favorables / nombre de résultats possibles
```

P(« pair ») = 3 / 6 = 0,5 avec un dé équilibré.

## Fréquence et probabilité : la loi des grands nombres

Une probabilité peut aussi se comprendre comme la **fréquence à long terme** d'un événement. Simulons des lancers de dé avec numpy et observons la fréquence des 6 :

```python
import numpy as np

rng = np.random.default_rng(42)   # générateur aléatoire avec une graine fixe
for n in [10, 100, 1000, 100000]:
    lancers = rng.integers(1, 7, size=n)   # entiers de 1 à 6
    print(n, (lancers == 6).mean())
```

```text
10 0.1
100 0.13
1000 0.167
100000 0.1659
```

Sur 10 lancers, la fréquence observée (0,1) est loin de 1/6 ≈ 0,1667. Plus le nombre de lancers augmente, plus la fréquence se rapproche de la probabilité : c'est la **loi des grands nombres**. La **graine** (en anglais *seed*) 42 rend la simulation reproductible : vous obtiendrez les mêmes nombres en relançant le code (avec la même version de numpy).

> La loi des grands nombres ne dit pas que le hasard « compense » : après cinq « pile », la pièce n'a pas plus de chances de tomber sur « face ». C'est l'**erreur du joueur**. Les écarts ne sont pas rattrapés, ils sont simplement **dilués** dans un grand nombre d'essais.

## Les règles de calcul

| Règle | Formule | Exemple avec un dé |
|---|---|---|
| Complémentaire | P(non A) = 1 − P(A) | P(pas de 6) = 1 − 1/6 = 5/6 |
| Union (« ou ») | P(A ou B) = P(A) + P(B) − P(A et B) | P(pair ou ≥ 5) = 3/6 + 2/6 − 1/6 = 4/6 |
| Événements incompatibles | si A et B ne peuvent pas arriver ensemble : P(A ou B) = P(A) + P(B) | P(1 ou 2) = 2/6 |
| Indépendance | si A et B sont indépendants : P(A et B) = P(A) × P(B) | deux dés : P(double 6) = 1/36 |

Dans la règle de l'union, on retranche P(A et B) car les résultats communs (ici le 6, pair **et** ≥ 5) seraient sinon comptés deux fois.

Le complémentaire est souvent le chemin le plus court. Quelle est la probabilité d'obtenir **au moins un** 6 en quatre lancers ? Plutôt que d'énumérer les cas, on calcule P(aucun 6) = (5/6)⁴, les lancers étant indépendants :

```python
p_aucun = (5 / 6) ** 4
print(round(1 - p_aucun, 4))
```

```text
0.5177
```

## Probabilité conditionnelle

La **probabilité conditionnelle** de A sachant B, notée P(A | B), est la probabilité de A **quand on sait que** B est réalisé :

```text
P(A | B) = P(A et B) / P(B)
```

Exemple : une entreprise suit 100 abonnés (données fictives) et note s'ils ont résilié leur abonnement.

```python
import pandas as pd

df = pd.DataFrame({
    "abonnement": ["premium"] * 30 + ["standard"] * 70,
    "resilie": ["oui"] * 6 + ["non"] * 24 + ["oui"] * 21 + ["non"] * 49,
})
print(pd.crosstab(df["abonnement"], df["resilie"], margins=True))
print(pd.crosstab(df["abonnement"], df["resilie"], normalize="index"))
```

```text
resilie     non  oui  All
abonnement
premium      24    6   30
standard     49   21   70
All          73   27  100
resilie     non  oui
abonnement
premium     0.8  0.2
standard    0.7  0.3
```

`pd.crosstab` construit un **tableau croisé** (ou tableau de contingence) ; `margins=True` ajoute les totaux, `normalize="index"` divise chaque ligne par son total. On lit :

- P(résilie) = 27 / 100 = 0,27 ;
- P(résilie | premium) = 6 / 30 = 0,2 ;
- P(résilie | standard) = 21 / 70 = 0,3.

Puisque P(résilie | premium) ≠ P(résilie), les deux variables ne sont **pas indépendantes** dans ces données : deux événements A et B sont indépendants exactement quand P(A | B) = P(A). Attention : cela ne prouve pas que l'offre premium **cause** la fidélité (les clients premium sont peut-être différents au départ). Nous verrons au module 4 comment tester si un tel écart peut s'expliquer par le hasard.

## Ne pas confondre P(A | B) et P(B | A)

C'est l'erreur de raisonnement la plus fréquente avec les probabilités. Exemple classique, avec des chiffres fictifs : une maladie touche 1 % de la population. Un test de dépistage détecte 99 % des malades (**sensibilité**) et donne un résultat négatif pour 95 % des personnes saines (**spécificité**). Une personne est testée positive : quelle est la probabilité qu'elle soit malade ?

La **formule de Bayes** permet de « retourner » le conditionnement :

```text
P(malade | positif) = P(positif | malade) × P(malade) / P(positif)
P(positif) = P(positif | malade) × P(malade) + P(positif | sain) × P(sain)
```

```python
p_malade = 0.01
sensibilite = 0.99       # P(positif | malade)
specificite = 0.95       # P(négatif | sain)

p_positif = sensibilite * p_malade + (1 - specificite) * (1 - p_malade)
print("P(positif) =", round(p_positif, 4))
print("P(malade | positif) =", round(sensibilite * p_malade / p_positif, 4))
```

```text
P(positif) = 0.0594
P(malade | positif) = 0.1667
```

Seulement environ 17 % ! Sur 10 000 personnes, 100 sont malades (99 testées positives) et 9 900 saines, dont 5 % — soit 495 — testées positives à tort. Parmi les 594 positifs, 99 seulement sont malades. P(positif | malade) = 0,99 mais P(malade | positif) ≈ 0,17 : les deux probabilités n'ont rien à voir. Ce raisonnement reviendra avec les p-valeurs au module 4.

## À retenir

- P(A) est entre 0 et 1 ; avec des résultats équiprobables : favorables / possibles.
- Loi des grands nombres : la fréquence observée se rapproche de la probabilité quand le nombre d'essais augmente ; le hasard ne « compense » pas.
- P(non A) = 1 − P(A) ; P(A ou B) = P(A) + P(B) − P(A et B) ; si indépendance, P(A et B) = P(A) × P(B).
- P(A | B) = P(A et B) / P(B) ; un tableau croisé (`pd.crosstab`) permet de la lire directement.
- P(A | B) et P(B | A) sont différentes : la formule de Bayes relie les deux.

## Exercices

### Exercice 1 — Deux dés

On lance deux dés équilibrés. Calculez par énumération la probabilité que la somme vaille 7, puis la probabilité que la somme soit au moins 10.

```solution-python
from itertools import product

issues = list(product(range(1, 7), repeat=2))      # 36 couples équiprobables
p7 = sum(1 for a, b in issues if a + b == 7) / len(issues)
p10 = sum(1 for a, b in issues if a + b >= 10) / len(issues)
print(len(issues), round(p7, 4), round(p10, 4))
```

```text
36 0.1667 0.1667
```

Somme 7 : 6 couples sur 36, soit 1/6. Somme ≥ 10 : (4,6), (5,5), (6,4), (5,6), (6,5), (6,6), soit aussi 6/36 = 1/6.

### Exercice 2 — Tableau croisé

Sur 200 visiteurs d'un site, 80 viennent d'un ordinateur et 120 d'un mobile. 20 visiteurs sur ordinateur et 18 sur mobile achètent. Calculez P(achat), P(achat | ordinateur) et P(ordinateur | achat).

```solution-python
achats_ordi, achats_mobile = 20, 18
total_ordi, total = 80, 200
p_achat = (achats_ordi + achats_mobile) / total
print(p_achat)
print(achats_ordi / total_ordi)
print(round(achats_ordi / (achats_ordi + achats_mobile), 4))
```

```text
0.19
0.25
0.5263
```

P(achat) = 38 / 200 = 0,19 ; P(achat | ordinateur) = 20 / 80 = 0,25 ; P(ordinateur | achat) = 20 / 38 ≈ 0,53. Remarquez que P(achat | ordinateur) et P(ordinateur | achat) sont différentes.

### Exercice 3 — Au moins une panne

Un serveur a chaque jour une probabilité de 0,02 de tomber en panne, indépendamment des autres jours. Quelle est la probabilité d'au moins une panne sur 30 jours ?

```solution-python
p = 1 - (1 - 0.02) ** 30
print(round(p, 4))
```

```text
0.4545
```

Par le complémentaire : P(aucune panne en 30 jours) = 0,98³⁰ ≈ 0,545, donc P(au moins une panne) ≈ 0,45. Un risque quotidien faible devient important sur une longue période.
"""

M2_L3 = r"""
## Variables aléatoires

Une **variable aléatoire** associe un nombre au résultat d'une expérience aléatoire : le nombre de clients qui achètent parmi 10 visiteurs, la durée d'un appel, le gain à un jeu… On la note souvent par une majuscule, X.

- Une variable aléatoire **discrète** prend des valeurs isolées (0, 1, 2…). Sa **loi** est la liste des valeurs possibles avec leurs probabilités, dont la somme vaut 1.
- Une variable aléatoire **continue** prend n'importe quelle valeur d'un intervalle ; sa loi est décrite par une **densité** (leçon suivante, avec la loi normale).

## Espérance, variance et écart-type

L'**espérance** E(X) est la moyenne théorique de X, pondérée par les probabilités ; la **variance** V(X) mesure la dispersion autour de l'espérance :

```text
E(X) = Σ xi × P(X = xi)
V(X) = Σ (xi − E(X))² × P(X = xi)        écart-type σ(X) = √V(X)
```

Exemple : X = nombre d'articles achetés par un client, avec la loi suivante (fictive).

| x | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| P(X = x) | 0,1 | 0,3 | 0,4 | 0,2 |

```python
import numpy as np

x = np.array([0, 1, 2, 3])
p = np.array([0.1, 0.3, 0.4, 0.2])
print("Somme des probabilités :", round(p.sum(), 10))
esperance = (x * p).sum()
variance = ((x - esperance) ** 2 * p).sum()
print(round(esperance, 2), round(variance, 2), round(variance ** 0.5, 4))
```

```text
Somme des probabilités : 1.0
1.7 0.81 0.9
```

E(X) = 0 × 0,1 + 1 × 0,3 + 2 × 0,4 + 3 × 0,2 = 1,7 articles. L'espérance n'est pas forcément une valeur possible (aucun client n'achète 1,7 article) : c'est la moyenne que l'on observerait **à long terme** sur un grand nombre de clients (loi des grands nombres).

Comparez avec la leçon 3 du module 1 : la **moyenne** et l'**écart-type** décrivent des données observées ; l'**espérance** et l'**écart-type de X** décrivent un modèle théorique.

## La loi de Bernoulli

L'expérience la plus simple n'a que deux issues : succès (codé 1) avec la probabilité p, échec (codé 0) avec la probabilité 1 − p. Un visiteur achète ou non, un e-mail est ouvert ou non. C'est une **épreuve de Bernoulli** :

```text
E(X) = p        V(X) = p × (1 − p)
```

## La loi binomiale

On répète n épreuves de Bernoulli **identiques et indépendantes** (même p à chaque fois) et l'on compte le nombre de succès X. X suit la **loi binomiale** de paramètres n et p, notée B(n, p) :

```text
P(X = k) = C(n, k) × p^k × (1 − p)^(n − k)       pour k = 0, 1, …, n
E(X) = n × p        V(X) = n × p × (1 − p)
```

C(n, k), « k parmi n », est le nombre de façons de choisir les k épreuves réussies parmi les n.

Exemple : chaque visiteur d'une page achète avec une probabilité de 0,2, indépendamment des autres. On observe 10 visiteurs. scipy fournit la loi binomiale dans `scipy.stats.binom` :

```python
from scipy import stats

X = stats.binom(n=10, p=0.2)
print("P(X = 2)  =", round(X.pmf(2), 4))    # pmf : probabilité d'une valeur exacte
print("P(X <= 2) =", round(X.cdf(2), 4))    # cdf : probabilité cumulée
print("P(X >= 5) =", round(X.sf(4), 4))     # sf = 1 - cdf : P(X > 4)
print("E(X) =", X.mean(), " V(X) =", round(X.var(), 4), " σ =", round(X.std(), 4))
```

```text
P(X = 2)  = 0.302
P(X <= 2) = 0.6778
P(X >= 5) = 0.0328
E(X) = 2.0  V(X) = 1.6  σ = 1.2649
```

Les trois méthodes à connaître (communes à toutes les lois de scipy) :

| Méthode | Signification | Exemple |
|---|---|---|
| `pmf(k)` | P(X = k) (*probability mass function*, lois discrètes) | `X.pmf(2)` |
| `cdf(k)` | P(X ≤ k) (*cumulative distribution function*) | `X.cdf(2)` |
| `sf(k)` | P(X > k) = 1 − cdf(k) (*survival function*) | `X.sf(4)` = P(X ≥ 5) |

> Piège fréquent : pour une loi discrète, P(X ≥ 5) = P(X > 4) = `sf(4)`, et non `sf(5)`.

Visualisons toute la loi :

```python
from scipy import stats

X = stats.binom(n=10, p=0.2)
for k in range(8):
    p = X.pmf(k)
    print(f"{k} {p:.4f} {'#' * round(p * 100)}")
```

```text
0 0.1074 ###########
1 0.2684 ###########################
2 0.3020 ##############################
3 0.2013 ####################
4 0.0881 #########
5 0.0264 ###
6 0.0055 #
7 0.0008
```

La valeur la plus probable est 2, qui est aussi l'espérance n × p = 2. Les valeurs de 8 à 10 ont des probabilités inférieures à 0,0001.

## Vérifier par simulation

La simulation est un excellent moyen de vérifier un calcul de probabilité. On simule 100 000 groupes de 10 visiteurs :

```python
import numpy as np

rng = np.random.default_rng(42)
achats = rng.binomial(n=10, p=0.2, size=100000)
print("Moyenne simulée :", round(achats.mean(), 3))
print("Variance simulée :", round(achats.var(), 3))
print("Fréquence de X = 2 :", round((achats == 2).mean(), 3))
```

```text
Moyenne simulée : 2.002
Variance simulée : 1.595
Fréquence de X = 2 : 0.304
```

Les résultats simulés (2,002 ; 1,595 ; 0,304) sont très proches des valeurs théoriques (2 ; 1,6 ; 0,302).

## Quand utiliser la loi binomiale ?

Vérifiez les quatre conditions : (1) un nombre **n fixé** d'épreuves ; (2) deux issues par épreuve ; (3) la **même probabilité** p de succès à chaque épreuve ; (4) des épreuves **indépendantes**. Contre-exemple : tirer 5 cartes **sans remise** dans un jeu de 32 et compter les cœurs ; la probabilité change à chaque tirage (c'est une autre loi, dite hypergéométrique). Quand on tire sans remise un petit échantillon dans une très grande population, la loi binomiale reste toutefois une bonne approximation.

## Un mot sur la loi de Poisson

Pour **compter des événements** sur une période ou une zone (appels par heure, pannes par mois) quand ils arrivent indépendamment à un rythme moyen constant λ (« lambda »), on utilise souvent la **loi de Poisson** P(λ), dont l'espérance et la variance valent toutes deux λ :

```python
from scipy import stats

appels = stats.poisson(mu=3)    # en moyenne 3 appels par heure
print("P(aucun appel)      =", round(appels.pmf(0), 4))
print("P(au plus 1 appel)  =", round(appels.cdf(1), 4))
print("P(plus de 5 appels) =", round(appels.sf(5), 4))
```

```text
P(aucun appel)      = 0.0498
P(au plus 1 appel)  = 0.1991
P(plus de 5 appels) = 0.0839
```

## À retenir

- Une variable aléatoire discrète est décrite par sa loi : valeurs possibles et probabilités, de somme 1.
- E(X) = Σ x × P(X = x) est la moyenne à long terme ; V(X) mesure la dispersion autour de E(X).
- Loi binomiale B(n, p) : nombre de succès sur n épreuves indépendantes de même probabilité p ; E = np, V = np(1 − p).
- scipy : `pmf` (P(X = k)), `cdf` (P(X ≤ k)), `sf` (P(X > k)) ; P(X ≥ k) = `sf(k − 1)` pour une loi discrète.
- Une simulation avec une graine fixe permet de vérifier un calcul.

## Exercices

### Exercice 1 — Campagne d'e-mails

Chaque e-mail d'une campagne est ouvert avec une probabilité de 0,3, indépendamment des autres. On envoie 20 e-mails. Calculez le nombre moyen d'ouvertures, P(X = 6) et P(X ≥ 10).

```solution-python
from scipy import stats

X = stats.binom(n=20, p=0.3)
print(X.mean())
print(round(X.pmf(6), 4))
print(round(X.sf(9), 4))    # P(X >= 10) = P(X > 9)
```

```text
6.0
0.1916
0.048
```

En moyenne 20 × 0,3 = 6 ouvertures ; P(X = 6) ≈ 0,19 ; il y a environ 4,8 % de chances d'obtenir au moins 10 ouvertures.

### Exercice 2 — Un jeu équitable ?

Un jeu coûte 2 €. On lance un dé : avec un 6, on gagne 10 € ; avec un 5, on gagne 2 € ; sinon rien. Calculez l'espérance du gain net (gain moins mise). Le jeu est-il favorable au joueur ?

```solution-python
from fractions import Fraction as F

gains_nets = [10 - 2, 2 - 2, 0 - 2]
probas = [F(1, 6), F(1, 6), F(4, 6)]
esperance = sum(g * p for g, p in zip(gains_nets, probas))
print(esperance, float(esperance))
```

```text
0 0.0
```

E = 8 × 1/6 + 0 × 1/6 + (−2) × 4/6 = 8/6 − 8/6 = 0 : le jeu est équitable. En moyenne, à long terme, le joueur ne gagne ni ne perd ; sur quelques parties, il peut évidemment gagner ou perdre.

### Exercice 3 — Contrôle qualité

Une machine produit 2 % de pièces défectueuses, indépendamment d'une pièce à l'autre. On contrôle un lot de 50 pièces. Quelle est la probabilité de trouver au moins une pièce défectueuse ? Vérifiez avec le complémentaire.

```solution-python
from scipy import stats

X = stats.binom(n=50, p=0.02)
print(round(X.sf(0), 4))           # P(X >= 1) = P(X > 0)
print(round(1 - 0.98 ** 50, 4))    # 1 - P(X = 0)
```

```text
0.6358
0.6358
```
"""

QUIZ_M1 = [
    ("single", "Le code postal d'un client (69001, 75010…) est une variable :", None,
     ["Quantitative continue", "Quantitative discrète", "Qualitative nominale", "Qualitative ordinale"], [2],
     "Un code postal désigne un lieu, pas une quantité : additionner ou moyenner des codes postaux n'a aucun sens. C'est une variable qualitative nominale, même si elle s'écrit avec des chiffres."),
    ("single", "Le niveau de satisfaction « faible / moyenne / élevée » est une variable :", None,
     ["Qualitative nominale", "Quantitative continue", "Quantitative discrète", "Qualitative ordinale"], [3],
     "Les modalités sont des catégories ordonnées, mais l'écart entre deux niveaux n'est pas mesurable : c'est une variable qualitative ordinale."),
    ("single", "Dans la série 1 850, 1 920, 2 010, 2 050, 2 100, 2 180, 2 250, 2 400, 2 600, 6 500, quelle est la médiane ?", None,
     ["2 100", "2 140", "2 586", "2 180"], [1],
     "Avec 10 valeurs triées, la médiane est la moyenne des 5e et 6e valeurs : (2 100 + 2 180) / 2 = 2 140."),
    ("single", "Pourquoi publie-t-on souvent un revenu médian plutôt qu'un revenu moyen ?", None,
     ["Il est plus facile à calculer", "La médiane est toujours plus élevée", "La moyenne est interdite pour les revenus", "La médiane est robuste aux très hauts revenus, qui tirent la moyenne vers le haut"], [3],
     "Les revenus sont asymétriques à droite : quelques très hauts revenus gonflent la moyenne. La médiane, qui coupe la population en deux moitiés, décrit mieux le revenu typique."),
    ("single", "Notes 12, 15 et 9 avec les coefficients 2, 3 et 1 : quelle est la moyenne pondérée ?", None,
     ["13", "12", "12,5", "14"], [0],
     "(2 × 12 + 3 × 15 + 1 × 9) / (2 + 3 + 1) = 78 / 6 = 13. La moyenne simple (12) ignorerait les coefficients."),
    ("single", "Pour la série 8, 9, 10, 11, 12 considérée comme un échantillon, que vaut la variance d'échantillon s² ?", None,
     ["2", "1,58", "2,5", "10"], [2],
     "La somme des carrés des écarts à la moyenne vaut 4 + 1 + 0 + 1 + 4 = 10 ; pour un échantillon, on divise par n − 1 = 4 : s² = 2,5. Diviser par n = 5 donnerait la variance de population, 2."),
    ("multiple", "Quelles affirmations sur ddof sont exactes ?", None,
     ["np.std utilise ddof=0 par défaut", "Series.std de pandas utilise ddof=1 par défaut", "ddof=1 correspond à la formule d'échantillon (division par n − 1)", "ddof n'a aucun effet sur le résultat"], [0, 1, 2],
     "numpy divise par défaut par n (population), pandas par n − 1 (échantillon). ddof change donc le résultat, surtout sur de petits échantillons : précisez-le toujours."),
    ("single", "Que vaut la somme des écarts à la moyenne, Σ (xi − x̄), pour n'importe quelle série ?", None,
     ["Elle vaut la variance", "Elle est toujours nulle", "Elle vaut l'écart-type", "Elle dépend de la série"], [1],
     "La moyenne est le point d'équilibre des données : les écarts positifs compensent exactement les écarts négatifs. C'est pourquoi la variance utilise les écarts au carré."),
    ("single", "Pour comparer la dispersion relative du prix d'un café et du prix d'une voiture, quel indicateur utiliser ?", None,
     ["L'étendue", "La variance", "Le mode", "Le coefficient de variation"], [3],
     "Le coefficient de variation (écart-type / moyenne) exprime la dispersion relativement au niveau moyen, ce qui permet de comparer des grandeurs d'ordres très différents."),
    ("true_false", "L'écart-type s'exprime dans la même unité que les données, contrairement à la variance.", None,
     ["Vrai", "Faux"], [0],
     "La variance est une moyenne d'écarts au carré (des euros au carré, par exemple) ; sa racine carrée, l'écart-type, revient à l'unité des données. C'est pourquoi on communique plutôt l'écart-type."),
]

QUIZ_M2 = [
    ("single", "Que signifie « le 95e percentile du temps de réponse est de 300 ms » ?", None,
     ["Le temps moyen est de 300 ms", "5 % des requêtes répondent en moins de 300 ms", "95 % des requêtes répondent en exactement 300 ms", "Environ 95 % des requêtes répondent en 300 ms ou moins"], [3],
     "Un percentile est un seuil : environ 95 % des valeurs lui sont inférieures ou égales, et environ 5 % supérieures."),
    ("single", "Q1 = 12,25 et Q3 = 14,75. Au-delà de quelle valeur une observation est-elle signalée par la règle de Tukey ?", None,
     ["14,75", "18,5", "17,25", "22,25"], [1],
     "IQR = 14,75 − 12,25 = 2,5 ; borne haute = Q3 + 1,5 × IQR = 14,75 + 3,75 = 18,5."),
    ("multiple", "Une distribution est asymétrique à droite. Que peut-on attendre en général ?", None,
     ["Une longue queue vers les grandes valeurs", "Une moyenne supérieure à la médiane", "Un coefficient d'asymétrie positif", "Une moyenne égale à la médiane"], [0, 1, 2],
     "Quelques grandes valeurs étirent la distribution vers la droite et tirent la moyenne au-dessus de la médiane ; le coefficient d'asymétrie (skewness) est positif. C'est typique des revenus et des durées."),
    ("single", "Pourquoi une valeur aberrante peut-elle avoir un score z modéré sur un petit échantillon ?", None,
     ["Parce que le score z ignore les valeurs extrêmes", "Ce n'est jamais le cas", "Parce que le score z ne s'applique qu'aux variables qualitatives", "Parce qu'elle gonfle elle-même la moyenne et l'écart-type utilisés pour la juger"], [3],
     "La valeur extrême entre dans le calcul de la moyenne et de l'écart-type : elle « masque » sa propre anomalie. La règle de l'IQR, fondée sur des quartiles robustes, est alors plus fiable."),
    ("single", "On lance un dé équilibré. Quelle est la probabilité d'obtenir un nombre pair ou un nombre supérieur ou égal à 5 ?", None,
     ["4/6", "5/6", "3/6", "1/6"], [0],
     "P(pair ou ≥ 5) = P(pair) + P(≥ 5) − P(pair et ≥ 5) = 3/6 + 2/6 − 1/6 = 4/6 : on retire le 6, compté deux fois."),
    ("single", "On lance une pièce équilibrée : elle tombe 5 fois de suite sur « pile ». Quelle est la probabilité de « face » au lancer suivant ?", None,
     ["Plus de 0,5, car le hasard doit compenser", "Moins de 0,5, car pile est en série", "Exactement 0,5", "On ne peut pas savoir"], [2],
     "Les lancers sont indépendants : la pièce n'a pas de mémoire. Croire à une compensation est l'erreur du joueur ; la loi des grands nombres dilue les écarts, elle ne les rattrape pas."),
    ("single", "Sur 30 abonnés premium, 6 résilient. Que vaut P(résilie | premium) ?", None,
     ["0,06", "0,2", "0,27", "0,3"], [1],
     "La probabilité conditionnelle se calcule dans le groupe concerné : 6 / 30 = 0,2."),
    ("single", "Un test de dépistage a une sensibilité de 99 % ; la maladie touche 1 % de la population et la spécificité est de 95 %. Pour une personne testée positive, la probabilité d'être malade est :", None,
     ["Environ 99 %", "Environ 95 %", "Environ 1 %", "Environ 17 %"], [3],
     "Par la formule de Bayes : 0,99 × 0,01 / (0,99 × 0,01 + 0,05 × 0,99) ≈ 0,17. Les faux positifs parmi les nombreuses personnes saines sont plus nombreux que les vrais positifs : P(malade | positif) ≠ P(positif | malade)."),
    ("multiple", "X suit la loi binomiale B(10 ; 0,2). Quelles affirmations sont exactes ?", None,
     ["E(X) = 2", "V(X) = 1,6", "P(X ≥ 5) s'obtient avec X.sf(4) dans scipy", "P(X ≥ 5) s'obtient avec X.sf(5) dans scipy"], [0, 1, 2],
     "E(X) = np = 2 et V(X) = np(1 − p) = 1,6. sf(k) donne P(X > k), donc P(X ≥ 5) = P(X > 4) = sf(4) ; sf(5) donnerait P(X ≥ 6)."),
    ("true_false", "Compter les cœurs parmi 5 cartes tirées sans remise dans un jeu de 32 cartes relève exactement d'une loi binomiale.", None,
     ["Vrai", "Faux"], [1],
     "Sans remise, la probabilité de tirer un cœur change après chaque tirage : les épreuves ne sont ni identiques ni indépendantes. C'est une loi hypergéométrique."),
]

MODULES = [
    {
        "position": 1,
        "title": "Décrire des données",
        "description": "Types de variables, tableaux de fréquences, tendance centrale et dispersion.",
        "status": "published",
        "lessons": [
            ("variables-et-frequences", "Données, variables et fréquences",
             "Population, échantillon, types de variables et tableaux de fréquences avec pandas.", M1_L1, 35),
            ("tendance-centrale", "Moyenne, médiane et mode",
             "Choisir le bon indicateur central, moyenne pondérée et calculs par groupe.", M1_L2, 35),
            ("dispersion", "Mesurer la dispersion",
             "Étendue, variance, écart-type (population ou échantillon, ddof) et coefficient de variation.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Décrire des données", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Distributions et probabilités",
        "description": "Quantiles et valeurs aberrantes, forme d'une distribution, règles de probabilité et loi binomiale.",
        "status": "published",
        "lessons": [
            ("quantiles-et-valeurs-aberrantes", "Quantiles, valeurs aberrantes et forme",
             "Quartiles, percentiles, boîte à moustaches, règle de Tukey et asymétrie.", M2_L1, 40),
            ("probabilites", "Les bases des probabilités",
             "Règles de calcul, loi des grands nombres, probabilité conditionnelle et formule de Bayes.", M2_L2, 40),
            ("variables-aleatoires-binomiale", "Variables aléatoires et loi binomiale",
             "Espérance, variance, lois de Bernoulli, binomiale et de Poisson avec scipy.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Distributions et probabilités", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Loi normale, échantillonnage et intervalles de confiance",
        "description": "La loi normale, la fluctuation d'échantillonnage, le théorème central limite et les intervalles de confiance.",
        "status": "published",
        "lessons": [
            ("loi-normale", "La loi normale",
             "Densité, règle 68-95-99,7, score z et calculs avec scipy.stats.norm.", _m35.M3_L1, 40),
            ("echantillonnage", "Échantillonnage et théorème central limite",
             "Fluctuation d'échantillonnage, erreur standard et TCL par simulation.", _m35.M3_L2, 40),
            ("intervalles-de-confiance", "Intervalles de confiance",
             "IC d'une moyenne (loi de Student) et d'une proportion, interprétation et taille d'échantillon.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Loi normale et intervalles de confiance", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Tests d'hypothèses",
        "description": "Logique des tests et p-valeurs, tests t de Student et test du khi-deux.",
        "status": "published",
        "lessons": [
            ("logique-des-tests", "La logique des tests et le test t",
             "Hypothèses, p-valeur, erreurs de type I et II, test t à un échantillon.", _m35.M4_L1, 40),
            ("comparer-deux-moyennes", "Comparer deux moyennes",
             "Test de Welch, test apparié, taille d'effet et tests multiples.", _m35.M4_L2, 40),
            ("khi-deux", "Le test du khi-deux",
             "Tests d'ajustement et d'indépendance pour des variables qualitatives.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Tests d'hypothèses", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Corrélation, régression et mini-projet",
        "description": "Relations entre deux variables quantitatives, régression linéaire simple et analyse complète d'un jeu de données.",
        "status": "published",
        "lessons": [
            ("correlation", "Corrélation et causalité",
             "Covariance, corrélations de Pearson et de Spearman, facteurs de confusion.", _m35.M5_L1, 40),
            ("regression-lineaire", "La régression linéaire simple",
             "Moindres carrés, interprétation, R², prédiction et résidus.", _m35.M5_L2, 40),
            ("mini-projet", "Mini-projet : analyse statistique d'un test d'interface",
             "Décrire, estimer, tester et conclure sur un jeu de données fictif.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Corrélation et régression", _m35.QUIZ_M5),
    },
]
