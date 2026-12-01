"""Modules 3 à 5 de « Statistiques pour la data » (importé par content/statistiques.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Loi normale, échantillonnage et intervalles de confiance
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Des variables continues

Une variable aléatoire **continue** (une masse, une durée, une taille) peut prendre une infinité de valeurs. La probabilité d'une valeur **exacte** est nulle : la probabilité qu'un sachet pèse exactement 500,000000… g vaut 0. On calcule donc des probabilités d'**intervalles** : P(495 ≤ X ≤ 510).

La loi est décrite par une **densité** f : une courbe positive dont l'aire totale sous la courbe vaut 1. La probabilité d'un intervalle est l'**aire sous la courbe** au-dessus de cet intervalle. Une densité n'est pas une probabilité : elle peut même dépasser 1.

## La loi normale

La **loi normale** (ou loi de Laplace-Gauss), notée N(μ, σ), a une densité en forme de **cloche** symétrique, centrée sur son espérance μ ; son écart-type σ règle la largeur de la cloche. Elle est omniprésente pour deux raisons :

- beaucoup de mesures résultant de nombreux petits effets indépendants (erreurs de mesure, variations de fabrication) ont une distribution proche d'une cloche ;
- surtout, la **moyenne d'un échantillon** suit approximativement une loi normale quand l'échantillon est assez grand, quelle que soit la forme de la distribution de départ (théorème central limite, leçon suivante).

```text
           .-'''-.
         /         \
        /           \
      _/             \_
  __-'                 '-__
 μ−3σ  μ−2σ  μ−σ  μ  μ+σ  μ+2σ  μ+3σ
```

> Attention : « normale » est un nom technique, pas un jugement. Beaucoup de variables réelles ne sont **pas** normales : revenus, prix, durées d'attente sont souvent asymétriques à droite.

## La règle 68-95-99,7

Pour toute loi normale, la proportion des valeurs situées à moins de 1, 2 ou 3 écarts-types de la moyenne est toujours la même :

```python
from scipy import stats

for k in [1, 2, 3]:
    p = stats.norm.cdf(k) - stats.norm.cdf(-k)
    print(f"P(μ - {k}σ ≤ X ≤ μ + {k}σ) = {p:.4f}")
```

```text
P(μ - 1σ ≤ X ≤ μ + 1σ) = 0.6827
P(μ - 2σ ≤ X ≤ μ + 2σ) = 0.9545
P(μ - 3σ ≤ X ≤ μ + 3σ) = 0.9973
```

Environ **68 %** des valeurs sont à moins d'un écart-type de la moyenne, **95 %** à moins de deux, **99,7 %** à moins de trois. Plus précisément, 95 % exactement correspond à ± 1,96 écart-type, un nombre que vous retrouverez souvent.

## Calculer avec scipy.stats.norm

Une machine remplit des sachets dont la masse X suit (on le suppose) la loi N(500, 5), en grammes. Dans scipy, `loc` est la moyenne μ et `scale` l'écart-type σ (et non la variance !).

```python
from scipy import stats

X = stats.norm(loc=500, scale=5)
print("P(X < 490)         =", round(X.cdf(490), 4))
print("P(495 ≤ X ≤ 510)   =", round(X.cdf(510) - X.cdf(495), 4))
print("P(X > 508)         =", round(X.sf(508), 4))
print("Seuil des 1 % les plus légers :", round(X.ppf(0.01), 2))
print("Seuil des 5 % les plus lourds :", round(X.ppf(0.95), 2))
```

```text
P(X < 490)         = 0.0228
P(495 ≤ X ≤ 510)   = 0.8186
P(X > 508)         = 0.0548
Seuil des 1 % les plus légers : 488.37
Seuil des 5 % les plus lourds : 508.22
```

| Méthode | Question | Réponse |
|---|---|---|
| `cdf(x)` | Quelle proportion est inférieure à x ? | une probabilité |
| `sf(x)` | Quelle proportion est supérieure à x ? | une probabilité |
| `ppf(q)` | Sous quel seuil se trouve une proportion q ? | une valeur (inverse de `cdf`) |

`ppf` (*percent point function*) est la fonction **quantile** : `X.ppf(0.01)` répond à « quelle masse n'est dépassée que par le bas dans 1 % des cas ? ». Pour une loi continue, P(X < 490) = P(X ≤ 490), puisque la probabilité d'une valeur exacte est nulle.

## La loi normale centrée réduite et le score z

Toute loi normale se ramène à la loi **centrée réduite** N(0, 1), d'espérance 0 et d'écart-type 1, par le changement de variable :

```text
Z = (X − μ) / σ
```

Le **score z** d'une valeur indique de combien d'écarts-types elle s'écarte de la moyenne. Pour 490 g : z = (490 − 500) / 5 = −2. P(X < 490) = P(Z < −2) :

```python
from scipy import stats

z = (490 - 500) / 5
print(z, round(stats.norm.cdf(z), 4))
print("Quantile 97,5 % de N(0, 1) :", round(stats.norm.ppf(0.975), 4))
print("Quantile 95 % de N(0, 1)   :", round(stats.norm.ppf(0.95), 4))
```

```text
-2.0 0.0228
Quantile 97,5 % de N(0, 1) : 1.96
Quantile 95 % de N(0, 1)   : 1.6449
```

On retrouve 0,0228. Les quantiles 1,96 et 1,645 serviront pour les intervalles de confiance et les tests. Pourquoi 97,5 % et non 95 % pour le premier ? Pour laisser 2,5 % dans **chaque** queue, soit 95 % au centre.

Le score z permet aussi de **comparer** des valeurs d'échelles différentes : une note de 15 dans un examen de moyenne 12 et d'écart-type 2 (z = 1,5) est plus remarquable qu'une note de 16 dans un examen de moyenne 14 et d'écart-type 4 (z = 0,5).

## Des données sont-elles « normales » ?

Beaucoup de méthodes supposent des données à peu près normales. Avant de l'admettre, regardez les données : histogramme symétrique en cloche ? moyenne et médiane proches ? environ 95 % des valeurs à moins de 2 écarts-types ?

```python
import numpy as np

rng = np.random.default_rng(1)
masses = rng.normal(loc=500, scale=5, size=200)   # 200 sachets simulés
m, s = masses.mean(), masses.std(ddof=1)
print(round(m, 2), round(s, 2))
print("Part à moins de 2 écarts-types :", np.mean(np.abs(masses - m) <= 2 * s))
```

```text
499.63 4.63
Part à moins de 2 écarts-types : 0.95
```

Des tests formels existent (par exemple `scipy.stats.shapiro`, le test de Shapiro-Wilk), mais interprétez-les avec prudence : sur de grands échantillons, ils détectent des écarts minimes sans importance pratique ; sur de petits échantillons, ils manquent des écarts importants. Les graphiques et le bon sens restent indispensables.

## À retenir

- Pour une variable continue, on calcule des probabilités d'intervalles : l'aire sous la densité.
- La loi normale N(μ, σ) est une cloche symétrique ; 68 %, 95 % et 99,7 % des valeurs sont à moins de 1, 2 et 3 σ de μ.
- scipy : `stats.norm(loc=μ, scale=σ)`, avec `cdf`, `sf` et `ppf` (quantile).
- z = (x − μ) / σ ramène à N(0, 1) ; 1,96 laisse 2,5 % dans chaque queue.
- Beaucoup de données réelles ne sont pas normales : vérifiez avant de le supposer.

## Exercices

### Exercice 1 — Temps de trajet

Le temps de trajet domicile-travail d'une salariée suit approximativement N(35, 6), en minutes. Quelle est la probabilité de mettre plus de 45 minutes ? Entre 30 et 40 minutes ? Quelle durée n'est dépassée que 10 % des jours ?

```solution-python
from scipy import stats

T = stats.norm(loc=35, scale=6)
print(round(T.sf(45), 4))
print(round(T.cdf(40) - T.cdf(30), 4))
print(round(T.ppf(0.90), 2))
```

```text
0.0478
0.5953
42.69
```

Environ 4,8 % des jours au-delà de 45 minutes ; environ 60 % des jours entre 30 et 40 minutes ; 90 % des trajets durent au plus 42,7 minutes environ.

### Exercice 2 — Comparer avec le score z

Lina obtient 68 à un test de logique (moyenne 60, écart-type 5) et 82 à un test de vocabulaire (moyenne 75, écart-type 7). Dans quel test sa performance est-elle la plus remarquable ? On suppose les deux distributions normales : quelle proportion de candidats fait moins bien qu'elle dans chaque test ?

```solution-python
from scipy import stats

z_logique = (68 - 60) / 5
z_vocabulaire = (82 - 75) / 7
print(z_logique, z_vocabulaire)
print(round(stats.norm.cdf(z_logique), 4), round(stats.norm.cdf(z_vocabulaire), 4))
```

```text
1.6 1.0
0.9452 0.8413
```

En logique (z = 1,6), Lina fait mieux qu'environ 94,5 % des candidats, contre environ 84 % en vocabulaire (z = 1) : sa performance en logique est plus remarquable, bien que sa note brute soit plus basse.

### Exercice 3 — Réglage d'une machine

Une machine remplit des bouteilles selon N(μ, 4) en millilitres. On veut que seulement 2 % des bouteilles contiennent moins de 750 ml. Sur quelle moyenne μ régler la machine ?

```solution-python
from scipy import stats

z = stats.norm.ppf(0.02)        # quantile 2 % de N(0, 1), négatif
mu = 750 - z * 4                # 750 = mu + z * 4
print(round(z, 4), round(mu, 2))
```

```text
-2.0537 758.21
```

Il faut viser environ 758,2 ml : la limite de 750 ml se trouve alors 2,05 écarts-types sous la moyenne.
"""

M3_L2 = r"""
## De l'échantillon à la population

En pratique, on n'observe presque jamais toute la population : on interroge 1 000 électeurs, on mesure 50 pièces, on analyse les clients d'un mois. On calcule une **statistique** sur l'échantillon (une moyenne x̄, une proportion p̂) pour **estimer** un **paramètre** de la population (μ, p), inconnu.

| | Population (paramètre, inconnu) | Échantillon (statistique, calculée) |
|---|---|---|
| Moyenne | μ | x̄ |
| Écart-type | σ | s |
| Proportion | p | p̂ (« p chapeau ») |

Pour que l'échantillon renseigne sur la population, il doit être **représentatif**. Le moyen le plus sûr est le **tirage aléatoire** : chaque individu a la même chance d'être choisi. Un échantillon biaisé (les clients qui répondent spontanément à un questionnaire, les utilisateurs d'une seule application…) peut donner une estimation fausse, **même s'il est très grand** : augmenter la taille ne corrige pas un biais de sélection.

## La fluctuation d'échantillonnage

Deux échantillons aléatoires différents donnent des estimations différentes : c'est la **fluctuation d'échantillonnage**. Simulons une population de 100 000 montants d'achat (en euros), volontairement très asymétrique, puis tirons trois échantillons de 50 clients :

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
population = rng.exponential(scale=40, size=100_000).round(2)
mu, sigma = population.mean(), population.std()   # ddof=0 : c'est toute la population
print(f"μ = {mu:.2f}  σ = {sigma:.2f}  asymétrie = {stats.skew(population):.2f}")
for i in range(3):
    echantillon = rng.choice(population, size=50, replace=False)
    print(f"échantillon {i + 1} : moyenne = {echantillon.mean():.2f}")
```

```text
μ = 39.97  σ = 39.70  asymétrie = 1.96
échantillon 1 : moyenne = 37.70
échantillon 2 : moyenne = 37.78
échantillon 3 : moyenne = 39.74
```

Aucun échantillon ne donne exactement μ = 39,97, mais tous en sont proches. La question centrale de l'inférence est : **de combien une moyenne d'échantillon s'écarte-t-elle typiquement de μ ?**

## La distribution d'échantillonnage de la moyenne

Imaginons que l'on répète l'opération des milliers de fois : chaque échantillon donne une moyenne x̄. La distribution de toutes ces moyennes s'appelle la **distribution d'échantillonnage** de x̄. Pour des échantillons aléatoires de taille n (tirés avec remise, ou dans une population beaucoup plus grande que n) :

```text
espérance de x̄   = μ                 (x̄ vise juste en moyenne : il est sans biais)
écart-type de x̄  = σ / √n            (on l'appelle l'erreur standard)
```

L'**erreur standard** (en anglais *standard error*, SE) mesure la précision de l'estimation. Elle diminue quand n augmente, mais seulement comme √n : pour diviser l'erreur par 2, il faut **4 fois plus** de données.

## Le théorème central limite

Le **théorème central limite** (TCL) ajoute un résultat remarquable : quand n est assez grand, la distribution de x̄ est approximativement **normale**, **quelle que soit la forme de la population** (pourvu que sa variance soit finie). Vérifions-le en tirant 10 000 échantillons pour plusieurs tailles :

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
population = rng.exponential(scale=40, size=100_000).round(2)
sigma = population.std()
for n in [5, 30, 100]:
    moyennes = np.array([rng.choice(population, size=n).mean() for _ in range(10_000)])
    print(f"n={n:3}  moyenne des x̄={moyennes.mean():6.2f}  écart-type des x̄={moyennes.std():5.2f}"
          f"  σ/√n={sigma / np.sqrt(n):5.2f}  asymétrie={stats.skew(moyennes):.2f}")
```

```text
n=  5  moyenne des x̄= 39.87  écart-type des x̄=17.86  σ/√n=17.76  asymétrie=0.90
n= 30  moyenne des x̄= 40.05  écart-type des x̄= 7.27  σ/√n= 7.25  asymétrie=0.37
n=100  moyenne des x̄= 40.00  écart-type des x̄= 3.97  σ/√n= 3.97  asymétrie=0.22
```

Trois constats :

1. la moyenne des x̄ reste proche de μ ≈ 40 : l'estimateur est sans biais ;
2. l'écart-type des x̄ correspond bien à σ / √n et diminue avec n ;
3. l'asymétrie, de 1,96 dans la population, diminue nettement : la distribution des moyennes se rapproche d'une cloche.

> « n ≥ 30 » est un repère souvent cité, pas une loi : pour une population presque symétrique, quelques observations suffisent ; pour une population très asymétrique ou avec des valeurs extrêmes, il en faut davantage.

Conséquence pratique : environ 95 % des moyennes d'échantillon tombent à moins de 1,96 erreur standard de μ. C'est la base des intervalles de confiance.

## Estimer l'erreur standard avec un seul échantillon

En pratique, on n'a qu'un échantillon et σ est inconnu. On remplace σ par l'écart-type de l'échantillon s (avec `ddof=1`) : `SE ≈ s / √n`. scipy fournit `stats.sem` (*standard error of the mean*), qui utilise `ddof=1` par défaut :

```python
import numpy as np
from scipy import stats

paniers = np.array([28, 35, 31, 42, 25, 38, 33, 30, 36, 29, 40, 33])
print("n =", paniers.size, " moyenne =", round(paniers.mean(), 2))
print("s =", round(paniers.std(ddof=1), 3))
print("SE à la main =", round(paniers.std(ddof=1) / np.sqrt(paniers.size), 3))
print("stats.sem    =", round(stats.sem(paniers), 3))
```

```text
n = 12  moyenne = 33.33
s = 5.087
SE à la main = 1.469
stats.sem    = 1.469
```

Ne confondez pas : l'**écart-type** s (5,09 €) décrit la dispersion des **paniers individuels** ; l'**erreur standard** (1,47 €) décrit l'incertitude sur **la moyenne**.

## La proportion d'échantillon

Les mêmes idées s'appliquent à une proportion. Si une proportion p de la population a une caractéristique, la proportion observée p̂ dans un échantillon aléatoire de taille n a pour espérance p et pour erreur standard :

```text
SE(p̂) = √( p × (1 − p) / n )
```

Pour n assez grand (repère usuel : au moins une dizaine de succès et une dizaine d'échecs attendus), p̂ suit approximativement une loi normale.

```python
import numpy as np

rng = np.random.default_rng(11)
p, n = 0.3, 400
p_chapeaux = rng.binomial(n, p, size=10_000) / n
print(round(p_chapeaux.mean(), 4), round(p_chapeaux.std(), 4), round(np.sqrt(p * (1 - p) / n), 4))
```

```text
0.2999 0.0227 0.0229
```

## À retenir

- Une statistique (x̄, s, p̂) calculée sur un échantillon estime un paramètre (μ, σ, p) de la population.
- Un échantillon aléatoire est indispensable : un grand échantillon biaisé reste biaisé.
- La moyenne d'échantillon a pour espérance μ et pour erreur standard σ / √n, estimée par s / √n (`stats.sem`).
- Théorème central limite : pour n assez grand, x̄ suit approximativement une loi normale, quelle que soit la population.
- Écart-type = dispersion des individus ; erreur standard = incertitude sur une estimation.

## Exercices

### Exercice 1 — Erreur standard

Un échantillon aléatoire de 64 durées de session a un écart-type s = 12 minutes. Calculez l'erreur standard de la moyenne. Combien d'observations faudrait-il pour la diviser par 2 ?

```solution-python
import math

s, n = 12, 64
print(s / math.sqrt(n))
print(s / math.sqrt(4 * n))   # 4 fois plus d'observations
```

```text
1.5
0.75
```

SE = 12 / √64 = 1,5 minute. Pour la diviser par 2, il faut 4 × 64 = 256 observations, car l'erreur standard diminue comme √n.

### Exercice 2 — Utiliser le TCL

Le montant des achats d'une boutique a une moyenne μ = 50 € et un écart-type σ = 20 € (distribution asymétrique). On tire 100 tickets au hasard. Selon le TCL, quelle est approximativement la probabilité que leur moyenne dépasse 54 € ?

```solution-python
from scipy import stats
import math

se = 20 / math.sqrt(100)          # 2 euros
print(se, round(stats.norm(loc=50, scale=se).sf(54), 4))
```

```text
2.0 0.0228
```

La moyenne de 100 tickets suit approximativement N(50, 2) : dépasser 54 €, c'est dépasser μ + 2 SE, ce qui arrive dans environ 2,3 % des échantillons. Le TCL s'applique à la **moyenne**, pas aux tickets individuels, dont la distribution reste asymétrique.

### Exercice 3 — Biais de sélection

Un site veut estimer la satisfaction de ses clients. Il analyse 20 000 avis laissés spontanément. Un collègue affirme : « avec 20 000 réponses, l'erreur est négligeable ». Qu'en pensez-vous ?

```solution-text
L'erreur standard est en effet très petite, mais elle ne mesure que la fluctuation d'échantillonnage
d'un échantillon ALÉATOIRE. Ici, l'échantillon n'est pas aléatoire : les clients très satisfaits ou
très mécontents laissent plus souvent un avis. Ce biais de sélection ne diminue pas avec la taille de
l'échantillon. Un petit échantillon tiré au hasard parmi tous les clients serait plus fiable.
```
"""

M3_L3 = r"""
## Une estimation accompagnée de sa précision

Une moyenne d'échantillon seule (« le panier moyen est de 33,33 € ») ne dit rien de sa précision. Un **intervalle de confiance** (IC) donne une fourchette de valeurs plausibles pour le paramètre, construite par une méthode qui « attrape » le vrai paramètre dans une proportion connue des échantillons, par exemple 95 %.

La forme générale est :

```text
estimation ± marge d'erreur        avec    marge d'erreur = valeur critique × erreur standard
```

## IC d'une moyenne : la loi de Student

Si σ était connu, on utiliserait la valeur critique 1,96 de la loi normale. Mais σ est presque toujours inconnu et on le remplace par s, ce qui ajoute de l'incertitude. On utilise alors la **loi de Student** (ou loi t) à n − 1 degrés de liberté. Elle ressemble à la loi normale, avec des queues plus épaisses ; elle s'en rapproche quand n augmente :

```python
from scipy import stats

for ddl in [4, 11, 29, 99, 1000]:
    print(f"ddl = {ddl:4}  t critique (95 %) = {stats.t.ppf(0.975, df=ddl):.3f}")
```

```text
ddl =    4  t critique (95 %) = 2.776
ddl =   11  t critique (95 %) = 2.201
ddl =   29  t critique (95 %) = 2.045
ddl =   99  t critique (95 %) = 1.984
ddl = 1000  t critique (95 %) = 1.962
```

L'IC à 95 % d'une moyenne s'écrit :

```text
x̄ ± t(0,975 ; n − 1) × s / √n
```

Ce calcul suppose des observations indépendantes, issues d'un échantillon aléatoire, et une distribution pas trop éloignée de la normale (ou un n assez grand pour que le TCL s'applique).

## Calcul complet

Reprenons les 12 paniers de la leçon précédente :

```python
import numpy as np
from scipy import stats

paniers = np.array([28, 35, 31, 42, 25, 38, 33, 30, 36, 29, 40, 33])
n = paniers.size
moyenne = paniers.mean()
se = stats.sem(paniers)                     # s / √n avec ddof=1
t_crit = stats.t.ppf(0.975, df=n - 1)
print(f"moyenne={moyenne:.2f}  SE={se:.3f}  t={t_crit:.3f}  marge={t_crit * se:.2f}")
print(f"IC 95 % à la main : [{moyenne - t_crit * se:.2f} ; {moyenne + t_crit * se:.2f}]")

bas, haut = stats.t.interval(0.95, df=n - 1, loc=moyenne, scale=se)
print(f"IC 95 % (scipy)   : [{bas:.2f} ; {haut:.2f}]")
bas, haut = stats.t.interval(0.99, df=n - 1, loc=moyenne, scale=se)
print(f"IC 99 % (scipy)   : [{bas:.2f} ; {haut:.2f}]")
```

```text
moyenne=33.33  SE=1.469  t=2.201  marge=3.23
IC 95 % à la main : [30.10 ; 36.57]
IC 95 % (scipy)   : [30.10 ; 36.57]
IC 99 % (scipy)   : [28.77 ; 37.89]
```

Un niveau de confiance plus élevé (99 %) donne un intervalle **plus large** : pour être plus sûr d'attraper le paramètre, on élargit le filet.

## Interpréter correctement un intervalle de confiance

C'est le point le plus délicat de la formation. Le panier moyen μ de la population est un **nombre fixe** (inconnu). L'intervalle [30,10 ; 36,57], une fois calculé, le contient **ou ne le contient pas** ; il n'y a plus de hasard. Le « 95 % » qualifie la **méthode** : si l'on répétait l'échantillonnage un grand nombre de fois et qu'on calculait un intervalle à chaque fois, environ 95 % de ces intervalles contiendraient μ.

| Formulation | Correcte ? |
|---|---|
| « Avec une méthode qui capture la vraie moyenne dans 95 % des échantillons, nous obtenons [30,10 ; 36,57]. » | Oui |
| « Les valeurs de [30,10 ; 36,57] sont des valeurs plausibles du panier moyen, au niveau de confiance 95 %. » | Oui |
| « Il y a 95 % de chances que μ soit dans [30,10 ; 36,57]. » | Non : μ n'est pas aléatoire |
| « 95 % des clients ont un panier entre 30,10 et 36,57 €. » | Non : l'IC porte sur la **moyenne**, pas sur les individus |
| « 95 % des futures moyennes d'échantillon tomberont dans cet intervalle. » | Non |

Une simulation rend cela concret : on fixe μ = 50, on tire 1 000 échantillons de taille 20, on calcule 1 000 intervalles et on compte combien contiennent 50.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(3)
mu = 50
contient = 0
for _ in range(1000):
    e = rng.normal(loc=mu, scale=10, size=20)
    bas, haut = stats.t.interval(0.95, df=19, loc=e.mean(), scale=stats.sem(e))
    contient += bas <= mu <= haut
print(contient, "intervalles sur 1000 contiennent μ")
```

```text
951 intervalles sur 1000 contiennent μ
```

Environ 95 % des intervalles contiennent μ, comme annoncé ; environ 5 % le manquent, et sur un échantillon donné, on ne sait jamais si l'on est dans ce cas.

## Ce qui fait varier la largeur

La marge d'erreur `t × s / √n` diminue quand :

- la **taille** n augmente (comme √n : 4 fois plus de données pour une marge 2 fois plus petite) ;
- la **dispersion** s des données diminue ;
- le **niveau de confiance** baisse (90 % au lieu de 95 %), au prix d'un risque plus grand de manquer μ.

## IC d'une proportion

Dans un sondage aléatoire, 120 clients sur 400 déclarent vouloir un service de livraison express : p̂ = 0,3. L'intervalle le plus simple (dit **de Wald**) utilise l'approximation normale :

```text
p̂ ± 1,96 × √( p̂ × (1 − p̂) / n )
```

Il est peu fiable quand n est petit ou quand p̂ est proche de 0 ou de 1. L'intervalle **de Wilson** est préférable ; scipy le fournit via `stats.binomtest` :

```python
import numpy as np
from scipy import stats

succes, n = 120, 400
p = succes / n
se = np.sqrt(p * (1 - p) / n)
z = stats.norm.ppf(0.975)
print(f"p̂={p}  SE={se:.4f}")
print(f"Wald   : [{p - z * se:.4f} ; {p + z * se:.4f}]")

ic = stats.binomtest(succes, n).proportion_ci(confidence_level=0.95, method="wilson")
print(f"Wilson : [{ic.low:.4f} ; {ic.high:.4f}]")
```

```text
p̂=0.3  SE=0.0229
Wald   : [0.2551 ; 0.3449]
Wilson : [0.2572 ; 0.3466]
```

Avec n = 400 et p̂ = 0,3, les deux méthodes concordent : entre environ 26 % et 35 % des clients de la population seraient intéressés, au niveau de confiance 95 %.

## Quelle taille d'échantillon ?

On peut inverser la formule pour choisir n à l'avance. Pour estimer une proportion avec une marge d'erreur maximale m au niveau 95 % : `n = (1,96 / m)² × p × (1 − p)`. Sans idée de p, on prend p = 0,5, le cas le plus défavorable (p × (1 − p) y est maximal, égal à 0,25).

```python
import math
from scipy import stats

z = stats.norm.ppf(0.975)
marge = 0.03
n = (z / marge) ** 2 * 0.25
print(round(n, 1), "->", math.ceil(n), "personnes")
```

```text
1067.1 -> 1068 personnes
```

C'est l'ordre de grandeur des sondages d'opinion d'environ 1 000 personnes, dont la marge d'erreur est de l'ordre de ± 3 points, **à condition** que l'échantillon soit représentatif. La taille de la population n'intervient presque pas tant qu'elle est grande devant l'échantillon.

## À retenir

- IC = estimation ± valeur critique × erreur standard ; pour une moyenne : x̄ ± t(0,975 ; n − 1) × s / √n.
- La loi de Student remplace la loi normale quand σ est estimé par s ; elle s'en rapproche quand n augmente.
- Le « 95 % » porte sur la méthode : 95 % des intervalles construits ainsi contiennent le paramètre ; un intervalle calculé le contient ou non.
- L'IC porte sur le paramètre (la moyenne), pas sur les valeurs individuelles.
- Proportion : préférez l'intervalle de Wilson ; taille d'échantillon pour une marge m : n = (1,96 / m)² × 0,25 au pire.

## Exercices

### Exercice 1 — IC d'une moyenne

Durées (en minutes) de 10 appels au service client, tirés au hasard : 6, 9, 7, 12, 8, 10, 5, 9, 11, 8. Calculez l'IC à 95 % de la durée moyenne des appels.

```solution-python
import numpy as np
from scipy import stats

d = np.array([6, 9, 7, 12, 8, 10, 5, 9, 11, 8])
m, se = d.mean(), stats.sem(d)
bas, haut = stats.t.interval(0.95, df=d.size - 1, loc=m, scale=se)
print(round(m, 2), round(se, 3))
print(round(bas, 2), round(haut, 2))
```

```text
8.5 0.687
6.95 10.05
```

IC à 95 % : environ [6,95 ; 10,05] minutes. Les valeurs de cet intervalle sont des valeurs plausibles de la durée moyenne des appels.

### Exercice 2 — Corriger une interprétation

Un rapport indique : « IC à 95 % du temps moyen passé sur le site : [3,2 ; 4,1] minutes. Il y a donc 95 % de chances que le vrai temps moyen soit dans cet intervalle, et 95 % des visiteurs restent entre 3,2 et 4,1 minutes. » Corrigez les deux erreurs.

```solution-text
1. Le vrai temps moyen est un nombre fixe : il est dans [3,2 ; 4,1] ou il n'y est pas. Le 95 % décrit la
   méthode : environ 95 % des intervalles construits ainsi, sur des échantillons répétés, contiennent la
   vraie moyenne. On peut dire : « [3,2 ; 4,1] minutes est un intervalle de confiance à 95 % du temps
   moyen ; ce sont des valeurs plausibles de ce temps moyen ».
2. L'intervalle porte sur la MOYENNE, pas sur les visiteurs. Les durées individuelles sont bien plus
   dispersées ; pour les décrire, il faut regarder les quantiles des données (par exemple Q1 et Q3).
```

### Exercice 3 — Taille d'un sondage

Vous voulez estimer la proportion d'utilisateurs favorables à une nouvelle fonctionnalité avec une marge d'erreur de ± 5 points au niveau 95 %. Une étude précédente suggère p ≈ 0,2. Combien d'utilisateurs interroger ? Et sans information préalable ?

```solution-python
import math
from scipy import stats

z = stats.norm.ppf(0.975)
print(math.ceil((z / 0.05) ** 2 * 0.2 * 0.8))
print(math.ceil((z / 0.05) ** 2 * 0.25))
```

```text
246
385
```

Avec p ≈ 0,2, environ 246 personnes suffisent ; sans information, on prend p = 0,5 par prudence et il en faut 385.
"""

# ---------------------------------------------------------------------------
# Module 4 — Tests d'hypothèses
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Une question, deux hypothèses

Une machine est réglée pour remplir des sachets de 500 g. Un contrôleur pèse 12 sachets pris au hasard et trouve une moyenne de 497,7 g. La machine est-elle déréglée, ou cet écart s'explique-t-il par la simple fluctuation d'échantillonnage ? Un **test d'hypothèses** répond à ce type de question de façon structurée.

On formule deux hypothèses sur le **paramètre** de la population (ici μ, la masse moyenne de tous les sachets produits) :

- l'**hypothèse nulle** H0 : « rien de spécial », le statu quo. Ici H0 : μ = 500 ;
- l'**hypothèse alternative** H1 : ce que l'on cherche à mettre en évidence. Ici H1 : μ ≠ 500 (test **bilatéral**, l'écart peut être dans les deux sens).

Le raisonnement ressemble à celui d'un procès : on part de la présomption H0 et on regarde si les données la rendent **difficile à croire**.

## La démarche en quatre étapes

1. **Formuler** H0 et H1, et choisir un **seuil** α (« alpha »), souvent 0,05, **avant** de regarder les données.
2. **Calculer une statistique de test** qui mesure l'écart entre les données et H0.
3. **Calculer la p-valeur** : la probabilité, **si H0 était vraie**, d'obtenir une statistique au moins aussi extrême que celle observée.
4. **Décider** : si p ≤ α, on **rejette H0** (le résultat est dit « statistiquement significatif ») ; sinon, on **ne rejette pas** H0.

## Le test t à un échantillon

Pour comparer une moyenne à une valeur de référence μ0, la statistique est :

```text
t = (x̄ − μ0) / (s / √n)          à comparer à la loi de Student à n − 1 degrés de liberté
```

Elle mesure l'écart observé en nombre d'erreurs standard. Calculons-la, puis laissons scipy faire tout le travail avec `stats.ttest_1samp` :

```python
import numpy as np
from scipy import stats

masses = np.array([497.2, 499.1, 495.8, 498.4, 500.3, 496.9,
                   498.0, 494.7, 499.6, 497.5, 498.8, 496.1])
print(f"n={masses.size}  x̄={masses.mean():.3f}  s={masses.std(ddof=1):.3f}  SE={stats.sem(masses):.3f}")
t = (masses.mean() - 500) / stats.sem(masses)
print("t à la main :", round(t, 3))
print("p-valeur à la main :", round(2 * stats.t.sf(abs(t), df=masses.size - 1), 5))

res = stats.ttest_1samp(masses, popmean=500)
print("scipy : t =", round(res.statistic, 3), " p =", round(res.pvalue, 5), " ddl =", res.df)
ic = res.confidence_interval(confidence_level=0.95)
print(f"IC 95 % de μ : [{ic.low:.2f} ; {ic.high:.2f}]")
```

```text
n=12  x̄=497.700  s=1.657  SE=0.478
t à la main : -4.807
p-valeur à la main : 0.00055
scipy : t = -4.807  p = 0.00055  ddl = 11
IC 95 % de μ : [496.65 ; 498.75]
```

La moyenne observée est à 4,8 erreurs standard sous 500 g. La p-valeur est multipliée par 2 car le test est bilatéral : on compte les écarts extrêmes dans les deux sens. p ≈ 0,00055 < 0,05 : on rejette H0. Les données indiquent que la masse moyenne n'est pas de 500 g.

## Interpréter (correctement) une p-valeur

Ici, la phrase juste est : « si la vraie moyenne était de 500 g, un écart au moins aussi grand que celui observé n'apparaîtrait que dans environ 0,055 % des échantillons de 12 sachets ». Les données sont donc peu compatibles avec H0.

| Affirmation | Correcte ? |
|---|---|
| p est la probabilité, calculée en supposant H0 vraie, d'observer un résultat au moins aussi extrême. | Oui |
| p est la probabilité que H0 soit vraie. | **Non** : c'est P(données extrêmes \| H0), pas P(H0 \| données) (souvenez-vous du test de dépistage du module 2) |
| 1 − p est la probabilité que H1 soit vraie. | **Non** |
| Un p petit prouve un effet important. | **Non** : il peut s'agir d'un effet minuscule mesuré sur beaucoup de données |
| p > 0,05 prouve que H0 est vraie. | **Non** : on manque peut-être simplement de données |

> On dit « on ne rejette pas H0 » plutôt que « on accepte H0 ». L'absence de preuve n'est pas la preuve de l'absence.

## Le lien avec l'intervalle de confiance

L'IC à 95 % de μ, [496,65 ; 498,75], ne contient pas 500 : c'est cohérent avec le rejet de H0 au seuil 5 %. Pour un test t bilatéral, rejeter H0 : μ = μ0 au seuil α revient exactement à constater que μ0 est hors de l'IC à 1 − α. L'IC apporte en plus l'**ordre de grandeur** de l'écart (entre 1,3 et 3,4 g environ) : présentez toujours les deux.

## Test unilatéral

Si, avant de voir les données, seule une question dans un sens vous intéresse (« les sachets sont-ils **trop légers** ? »), vous pouvez faire un test **unilatéral** : H1 : μ < 500. Dans scipy, c'est le paramètre `alternative` (`"two-sided"` par défaut, `"less"` ou `"greater"`).

```python
import numpy as np
from scipy import stats

masses = np.array([497.2, 499.1, 495.8, 498.4, 500.3, 496.9,
                   498.0, 494.7, 499.6, 497.5, 498.8, 496.1])
res = stats.ttest_1samp(masses, popmean=500, alternative="less")
print(round(res.pvalue, 6))
```

```text
0.000274
```

La p-valeur unilatérale est la moitié de la bilatérale (ici l'écart va dans le sens de H1). Choisir le sens **après** avoir vu les données pour diviser p par deux est une faute méthodologique.

## Les deux types d'erreurs

Un test peut se tromper de deux façons :

| | H0 vraie en réalité | H0 fausse en réalité |
|---|---|---|
| On rejette H0 | **Erreur de type I** (faux positif), probabilité α | Bonne décision ; probabilité = **puissance** |
| On ne rejette pas H0 | Bonne décision | **Erreur de type II** (faux négatif), probabilité β |

Le seuil α **est** le risque d'erreur de type I que l'on accepte. Vérifions-le par simulation : on génère 2 000 échantillons sous H0 (μ = 500 vraiment) et l'on compte les rejets à tort, puis 2 000 échantillons d'une machine réellement déréglée (μ = 498,5) :

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(5)
rejets = sum(stats.ttest_1samp(rng.normal(500, 2, size=12), 500).pvalue < 0.05 for _ in range(2000))
print("H0 vraie   : proportion de rejets =", rejets / 2000)
rejets = sum(stats.ttest_1samp(rng.normal(498.5, 2, size=12), 500).pvalue < 0.05 for _ in range(2000))
print("μ = 498,5  : proportion de rejets =", rejets / 2000)
```

```text
H0 vraie   : proportion de rejets = 0.048
μ = 498,5  : proportion de rejets = 0.662
```

Sous H0, on rejette à tort dans environ 5 % des cas, comme prévu. Quand la machine est déréglée de 1,5 g, le test ne le détecte que dans environ 66 % des cas avec 12 sachets : c'est sa **puissance** pour cet écart. Pour l'augmenter, il faut plus de données (ou des mesures moins dispersées).

## Significatif ne veut pas dire important

Avec énormément de données, un écart minuscule devient « significatif » :

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(5)
grand = rng.normal(500.1, 2, size=100_000)    # 0,1 g d'écart : sans importance pratique
res = stats.ttest_1samp(grand, 500)
print(round(grand.mean(), 3), f"{res.pvalue:.1e}")
```

```text
500.102 2.3e-58
```

La p-valeur est astronomiquement petite, mais un écart de 0,1 g sur 500 g n'a probablement aucune importance pour le client. Une p-valeur répond à « l'écart est-il distinguable du hasard ? », jamais à « l'écart compte-t-il ? ». Pour cela, regardez la **taille de l'effet** et son intervalle de confiance.

## À retenir

- H0 = statu quo, H1 = ce que l'on veut montrer ; le seuil α (souvent 0,05) se fixe avant l'analyse.
- La p-valeur est la probabilité, si H0 est vraie, d'un résultat au moins aussi extrême que celui observé ; ce n'est **pas** la probabilité que H0 soit vraie.
- p ≤ α : on rejette H0 ; p > α : on ne la rejette pas (ce qui ne prouve pas qu'elle est vraie).
- Test t à un échantillon : `stats.ttest_1samp` ; l'IC associé donne l'ordre de grandeur de l'écart.
- Erreur de type I (α), de type II (β), puissance = 1 − β ; significatif ≠ important.

## Exercices

### Exercice 1 — Temps de réponse

Un fournisseur garantit un temps de réponse moyen de 200 ms. Vous mesurez, au hasard, 10 requêtes : 212, 198, 225, 205, 219, 230, 201, 208, 215, 222. Testez H0 : μ = 200 contre H1 : μ ≠ 200 au seuil 5 % et donnez l'IC à 95 %.

```solution-python
import numpy as np
from scipy import stats

t = np.array([212, 198, 225, 205, 219, 230, 201, 208, 215, 222])
res = stats.ttest_1samp(t, popmean=200)
ic = res.confidence_interval(0.95)
print(t.mean(), round(res.statistic, 3), round(res.pvalue, 4))
print(round(ic.low, 1), round(ic.high, 1))
```

```text
213.5 4.029 0.003
205.9 221.1
```

p ≈ 0,003 < 0,05 : on rejette H0. Le temps moyen est plus élevé que garanti ; l'IC à 95 % le situe entre environ 206 et 221 ms.

### Exercice 2 — Vrai ou faux

Une étude rapporte p = 0,03 pour l'effet d'une formation sur la productivité. Dites si chaque phrase est correcte : (a) il y a 3 % de chances que la formation soit sans effet ; (b) si la formation n'avait aucun effet, un écart au moins aussi grand que celui observé apparaîtrait dans environ 3 % des études de ce type ; (c) l'effet de la formation est important.

```solution-text
(a) Faux : la p-valeur se calcule en SUPPOSANT H0 vraie ; ce n'est pas la probabilité de H0.
(b) Correct : c'est la définition de la p-valeur (pour un test bilatéral, « au moins aussi grand »
    s'entend dans les deux sens).
(c) Faux : p ne mesure pas la taille de l'effet. Il faut regarder l'écart estimé et son intervalle
    de confiance, et juger de son importance pratique.
```

### Exercice 3 — Non significatif

Un test sur 6 mesures donne p = 0,21 pour l'écart entre une moyenne et sa valeur de référence. Votre manager conclut : « donc il n'y a aucune différence ». Que répondez-vous ?

```solution-text
On ne rejette pas H0, mais cela ne prouve pas qu'il n'y a aucune différence. Avec seulement
6 mesures, la puissance du test est faible : une différence réelle peut passer inaperçue
(erreur de type II). Il faut regarder l'intervalle de confiance : s'il est large, il contient à
la fois l'absence d'effet et des effets importants. La conclusion honnête est « les données ne
permettent pas de conclure » ; davantage de mesures seraient nécessaires.
```
"""

M4_L2 = r"""
## Comparer deux groupes

Les tests les plus utilisés en pratique comparent **deux groupes** : deux versions d'une page web (test A/B), deux méthodes de formation, avant et après une modification. Avant de tester, une question essentielle : les deux séries de mesures sont-elles **indépendantes** ou **appariées** ?

| Plan d'expérience | Exemple | Test |
|---|---|---|
| **Échantillons indépendants** : des individus différents dans chaque groupe | Visiteurs de la version A et visiteurs de la version B | `stats.ttest_ind` (Welch) |
| **Échantillons appariés** : les mêmes individus mesurés deux fois, ou des paires naturelles | Temps de chaque employé avant et après une formation | `stats.ttest_rel` |

## Deux échantillons indépendants : le test de Welch

Une boutique en ligne teste deux mises en page. Elle mesure le temps passé (en minutes) par des visiteurs affectés **au hasard** à la version A ou B :

- H0 : μB = μA (les deux versions ont le même temps moyen) ;
- H1 : μB ≠ μA.

La statistique compare la différence des moyennes à son erreur standard :

```text
t = (x̄B − x̄A) / √( sA² / nA + sB² / nB )
```

Le **test de Welch** n'impose pas que les deux groupes aient la même variance. C'est le choix recommandé par défaut ; dans scipy, il faut le demander avec `equal_var=False` (le défaut, `equal_var=True`, est le test de Student « classique », qui suppose des variances égales).

```python
import numpy as np
from scipy import stats

a = np.array([12.1, 14.3, 11.8, 13.5, 15.2, 12.9, 14.8, 13.1, 12.4, 14.0])
b = np.array([14.2, 15.8, 13.9, 16.4, 15.1, 17.0, 14.6, 15.5, 16.1, 13.7, 15.9, 14.8])
for nom, x in [("A", a), ("B", b)]:
    print(f"{nom} : n={x.size}  moyenne={x.mean():.2f}  s={x.std(ddof=1):.3f}")

res = stats.ttest_ind(b, a, equal_var=False)
ic = res.confidence_interval(confidence_level=0.95)
print(f"t={res.statistic:.3f}  p={res.pvalue:.5f}  ddl={res.df:.1f}")
print(f"Différence B - A : {b.mean() - a.mean():.2f} min, IC 95 % [{ic.low:.2f} ; {ic.high:.2f}]")
```

```text
A : n=10  moyenne=13.41  s=1.153
B : n=12  moyenne=15.25  s=1.039
t=3.897  p=0.00102  ddl=18.4
Différence B - A : 1.84 min, IC 95 % [0.85 ; 2.83]
```

p ≈ 0,001 < 0,05 : on rejette H0. Les visiteurs de la version B restent en moyenne 1,84 minute de plus, avec un IC à 95 % allant d'environ 0,85 à 2,83 minutes. Comme l'affectation aux versions a été faite **au hasard**, on peut attribuer cette différence à la mise en page (c'est tout l'intérêt d'une expérience randomisée : voir le module 5 sur la causalité).

Le nombre de degrés de liberté (18,4) n'est pas entier : c'est normal pour le test de Welch, qui utilise une approximation (dite de Welch-Satterthwaite).

## La taille de l'effet

Pour juger de l'importance d'une différence, on la rapporte souvent à la dispersion : le **d de Cohen** est la différence des moyennes divisée par un écart-type commun (« poolé ») :

```text
s_poolé = √( ((nA − 1) × sA² + (nB − 1) × sB²) / (nA + nB − 2) )        d = (x̄B − x̄A) / s_poolé
```

```python
import numpy as np

a = np.array([12.1, 14.3, 11.8, 13.5, 15.2, 12.9, 14.8, 13.1, 12.4, 14.0])
b = np.array([14.2, 15.8, 13.9, 16.4, 15.1, 17.0, 14.6, 15.5, 16.1, 13.7, 15.9, 14.8])
s_poole = np.sqrt(((a.size - 1) * a.var(ddof=1) + (b.size - 1) * b.var(ddof=1)) / (a.size + b.size - 2))
print(round((b.mean() - a.mean()) / s_poole, 2))
```

```text
1.69
```

La différence représente environ 1,7 écart-type : c'est un effet nettement visible. Les repères souvent cités (0,2 petit, 0,5 moyen, 0,8 grand) sont indicatifs ; l'importance réelle dépend toujours du contexte métier. En pratique, la différence exprimée **dans l'unité d'origine** (1,84 minute) et son IC sont souvent les plus parlants.

## Échantillons appariés

Huit employés effectuent une tâche avant et après une formation ; on mesure leur temps (en secondes). Chaque employé est son propre témoin : on analyse les **différences** individuelles.

```python
import numpy as np
from scipy import stats

avant = np.array([72, 65, 80, 58, 90, 70, 66, 77])
apres = np.array([68, 63, 75, 59, 84, 66, 64, 72])
d = avant - apres
print("Différences :", d, " moyenne :", d.mean(), " s :", round(d.std(ddof=1), 3))

res = stats.ttest_rel(avant, apres)
print("Test apparié     : t =", round(res.statistic, 3), " p =", round(res.pvalue, 5))
print("Même chose       : p =", round(stats.ttest_1samp(d, 0).pvalue, 5))
mauvais = stats.ttest_ind(avant, apres, equal_var=False)
print("Test indépendant : t =", round(mauvais.statistic, 3), " p =", round(mauvais.pvalue, 4), "(inadapté)")
```

```text
Différences : [ 4  2  5 -1  6  4  2  5]  moyenne : 3.375  s : 2.264
Test apparié     : t = 4.217  p = 0.00395
Même chose       : p = 0.00395
Test indépendant : t = 0.749  p = 0.4671 (inadapté)
```

Le test apparié équivaut à un test t à un échantillon sur les différences (H0 : différence moyenne = 0). Il conclut à un gain significatif d'environ 3,4 secondes. Le test pour échantillons indépendants, appliqué à tort, ne voit rien (p ≈ 0,47) : les grandes différences **entre** employés (de 58 à 90 secondes) noient l'effet de la formation. Respecter le plan d'expérience change la conclusion.

> Ici, sans groupe témoin, une amélioration pourrait aussi venir de l'entraînement (refaire la même tâche) plutôt que de la formation elle-même. Le test dit que la différence n'est probablement pas due au hasard, pas **pourquoi** elle existe.

## Conditions d'application

Les tests t supposent des observations **indépendantes** (entre individus) et des moyennes approximativement normales : c'est le cas si les données sont à peu près normales, ou si les échantillons sont assez grands (TCL). Avec de petits échantillons très asymétriques ou des valeurs aberrantes, on peut utiliser des tests **non paramétriques** fondés sur les rangs : `stats.mannwhitneyu` (indépendants) ou `stats.wilcoxon` (appariés).

## Le piège des tests multiples

Avec α = 0,05, chaque test a 5 % de risque de faux positif. Si l'on multiplie les tests, les faux positifs s'accumulent. Simulons 20 comparaisons entre groupes **tirés de la même population** (aucune vraie différence) :

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(6)
significatifs = 0
for _ in range(20):
    x, y = rng.normal(0, 1, 30), rng.normal(0, 1, 30)
    significatifs += stats.ttest_ind(x, y, equal_var=False).pvalue < 0.05
print(significatifs, "tests « significatifs » sur 20, sans aucun effet réel")
print("P(au moins un faux positif sur 20 tests) =", round(1 - 0.95 ** 20, 4))
```

```text
3 tests « significatifs » sur 20, sans aucun effet réel
P(au moins un faux positif sur 20 tests) = 0.6415
```

En moyenne, 1 test sur 20 sort significatif par hasard ; ici, 3. Tester 20 indicateurs et ne publier que ceux qui « marchent » produit des découvertes illusoires. Parades : fixer à l'avance l'hypothèse principale, ou corriger le seuil (la **correction de Bonferroni** divise α par le nombre de tests : 0,05 / 20 = 0,0025).

## À retenir

- Échantillons indépendants : `stats.ttest_ind(..., equal_var=False)` (test de Welch, recommandé par défaut).
- Échantillons appariés : `stats.ttest_rel`, équivalent à un test à un échantillon sur les différences.
- Se tromper de plan d'expérience peut changer la conclusion.
- Accompagnez toujours la p-valeur de la différence estimée, de son IC et d'une taille d'effet (d de Cohen).
- Multiplier les tests multiplie les faux positifs : hypothèse fixée à l'avance ou correction (Bonferroni).

## Exercices

### Exercice 1 — Deux méthodes d'apprentissage

Scores à un test de deux groupes d'apprenants tirés au sort. Méthode 1 : 68, 72, 75, 70, 66, 74, 71, 69. Méthode 2 : 74, 79, 72, 81, 77, 76, 80, 75, 78. Les moyennes diffèrent-elles significativement au seuil 5 % ? Donnez la différence et son IC.

```solution-python
import numpy as np
from scipy import stats

m1 = np.array([68, 72, 75, 70, 66, 74, 71, 69])
m2 = np.array([74, 79, 72, 81, 77, 76, 80, 75, 78])
res = stats.ttest_ind(m2, m1, equal_var=False)
ic = res.confidence_interval(0.95)
print(round(m2.mean() - m1.mean(), 2), round(res.pvalue, 5))
print(round(ic.low, 2), round(ic.high, 2))
```

```text
6.26 0.00063
3.17 9.36
```

p ≈ 0,0006 < 0,05 : on rejette l'égalité des moyennes. La méthode 2 donne en moyenne environ 6,3 points de plus (IC à 95 % : environ 3,2 à 9,4 points).

### Exercice 2 — Choisir le bon test

Pour chaque situation, indiquez le test adapté : (a) la tension artérielle de 15 patients mesurée avant et après un traitement ; (b) le panier moyen des clients de deux magasins différents ; (c) la note de satisfaction de 40 clients comparée à l'objectif de 7/10.

```solution-text
(a) Test t apparié (stats.ttest_rel) : les mêmes patients sont mesurés deux fois.
(b) Test de Welch pour échantillons indépendants (stats.ttest_ind avec equal_var=False).
(c) Test t à un échantillon (stats.ttest_1samp avec popmean=7).
```

### Exercice 3 — Pêche aux résultats

Une équipe teste l'effet d'une nouvelle page d'accueil sur 15 indicateurs (temps passé, clics, inscriptions…) et annonce : « l'indicateur n° 11 s'améliore significativement (p = 0,03) ». Quelle critique formulez-vous ? Quel serait le seuil corrigé de Bonferroni ?

```solution-python
print(round(1 - 0.95 ** 15, 4))
print(round(0.05 / 15, 4))
```

```text
0.5367
0.0033
```

Même sans aucun effet réel, la probabilité d'obtenir au moins un résultat significatif sur 15 tests est d'environ 54 %. Avec la correction de Bonferroni, le seuil serait 0,05 / 15 ≈ 0,0033 : p = 0,03 ne le franchit pas. Il faudrait confirmer cet effet par une nouvelle expérience centrée sur cet indicateur.
"""

M4_L3 = r"""
## Tester des variables qualitatives

Les tests t comparent des **moyennes** de variables quantitatives. Pour des variables **qualitatives** (catégories), on compare des **effectifs** observés à des effectifs attendus sous H0 : c'est le rôle du **test du khi-deux** (χ², lettre grecque « chi »). Il en existe deux usages principaux :

- le test d'**ajustement** : une variable suit-elle une répartition donnée ?
- le test d'**indépendance** : deux variables qualitatives sont-elles liées ?

## La statistique du khi-deux

Dans les deux cas, la statistique mesure l'écart entre effectifs observés O et effectifs attendus E (ou « théoriques ») :

```text
χ² = Σ (O − E)² / E        (somme sur toutes les cases)
```

Plus χ² est grand, plus les observations s'éloignent de ce que prévoit H0. Sous H0, cette statistique suit approximativement une **loi du khi-deux** dont le nombre de degrés de liberté dépend du tableau. La p-valeur est la probabilité, sous H0, d'obtenir un χ² au moins aussi grand.

## Test d'ajustement : ce dé est-il équilibré ?

On lance un dé 120 fois. S'il est équilibré (H0), on attend 120 / 6 = 20 fois chaque face.

```python
import numpy as np
from scipy import stats

observes = np.array([25, 17, 15, 23, 24, 16])
attendus = np.full(6, observes.sum() / 6)
chi2 = ((observes - attendus) ** 2 / attendus).sum()
print("Total :", observes.sum(), " χ² à la main :", round(chi2, 3))
print("p à la main :", round(stats.chi2.sf(chi2, df=5), 4))

res = stats.chisquare(observes)          # par défaut : répartition uniforme attendue
print("scipy : χ² =", round(res.statistic, 3), " p =", round(res.pvalue, 4))
```

```text
Total : 120  χ² à la main : 5.0
p à la main : 0.4159
scipy : χ² = 5.0  p = 0.4159
```

Calcul : (25 − 20)² / 20 + (17 − 20)² / 20 + … = (25 + 9 + 25 + 9 + 16 + 16) / 20 = 100 / 20 = 5. Avec 6 catégories, il y a 6 − 1 = 5 degrés de liberté (le dernier effectif est imposé par le total). p ≈ 0,42 : des écarts de cette taille sont fréquents avec un dé équilibré. On ne rejette pas H0 ; cela ne **prouve** pas que le dé est parfaitement équilibré, mais ces 120 lancers ne fournissent pas d'indice du contraire.

Pour une répartition attendue non uniforme, on passe les effectifs attendus avec `f_exp` (leur total doit être égal à celui des observés), par exemple `stats.chisquare(observes, f_exp=[...])`.

## Test d'indépendance : canal d'acquisition et achat

Une boutique observe 500 visiteurs (données fictives) selon leur canal d'arrivée et le fait qu'ils achètent ou non. H0 : le canal et l'achat sont **indépendants** (le taux d'achat est le même quel que soit le canal).

```python
import pandas as pd

tableau = pd.DataFrame({"achat": [60, 30, 35], "pas_achat": [140, 170, 65]},
                       index=["email", "réseaux", "recherche"])
print(tableau)
print((tableau["achat"] / tableau.sum(axis=1)).round(3))
```

```text
           achat  pas_achat
email         60        140
réseaux       30        170
recherche     35         65
email        0.30
réseaux      0.15
recherche    0.35
dtype: float64
```

Les taux d'achat (30 %, 15 %, 35 %) diffèrent. Sous H0, l'effectif attendu d'une case est :

```text
E = (total de la ligne × total de la colonne) / total général
```

Par exemple, pour « email / achat » : 200 × 125 / 500 = 50. `stats.chi2_contingency` calcule tout :

```python
import pandas as pd
from scipy import stats

tableau = pd.DataFrame({"achat": [60, 30, 35], "pas_achat": [140, 170, 65]},
                       index=["email", "réseaux", "recherche"])
res = stats.chi2_contingency(tableau)
print(f"χ² = {res.statistic:.3f}   ddl = {res.dof}   p = {res.pvalue:.2e}")
print(pd.DataFrame(res.expected_freq, index=tableau.index, columns=tableau.columns))
print("V de Cramér :", round(stats.contingency.association(tableau, method="cramer"), 3))
```

```text
χ² = 18.667   ddl = 2   p = 8.84e-05
           achat  pas_achat
email       50.0      150.0
réseaux     50.0      150.0
recherche   25.0       75.0
V de Cramér : 0.193
```

Le nombre de degrés de liberté est (lignes − 1) × (colonnes − 1) = 2 × 1 = 2. p ≈ 0,00009 < 0,05 : on rejette l'indépendance. Le taux d'achat dépend du canal dans ces données ; en comparant observé et attendu, on voit que les réseaux sociaux produisent nettement moins d'achats qu'attendu (30 contre 50).

Le **V de Cramér**, entre 0 (aucune association) et 1 (association parfaite), mesure l'**intensité** de la liaison, comme une taille d'effet. Ici 0,19 : une association réelle mais modérée. Là encore, « significatif » ne veut pas dire « fort ».

> Un khi-deux significatif établit une **association**, pas une causalité : les visiteurs venus des réseaux sociaux diffèrent peut-être par l'âge, le budget ou l'intention d'achat.

## Conditions d'application

- Les données sont des **effectifs** (des comptages), jamais des pourcentages ni des moyennes.
- Chaque individu n'est compté que dans une seule case, et les individus sont indépendants.
- Les **effectifs attendus** doivent être suffisamment grands : repère usuel, tous au moins égaux à 5. Sinon, regroupez des catégories ou, pour un tableau 2 × 2, utilisez le test exact de Fisher (`stats.fisher_exact`).

Un détail technique : pour un tableau 2 × 2, `chi2_contingency` applique par défaut la **correction de continuité de Yates** (`correction=True`), qui rend le test un peu plus prudent. Reprenons les abonnés du module 2 (6 résiliations sur 30 en premium, 21 sur 70 en standard) :

```python
import numpy as np
from scipy import stats

abonnes = np.array([[24, 6],      # premium   : non résilié, résilié
                    [49, 21]])    # standard
avec = stats.chi2_contingency(abonnes)
sans = stats.chi2_contingency(abonnes, correction=False)
print("Avec correction de Yates :", round(avec.statistic, 3), round(avec.pvalue, 4))
print("Sans correction          :", round(sans.statistic, 3), round(sans.pvalue, 4))
print(avec.expected_freq)
```

```text
Avec correction de Yates : 0.618 0.4316
Sans correction          : 1.065 0.302
[[21.9  8.1]
 [51.1 18.9]]
```

Dans les deux cas, p > 0,05 : l'écart entre 20 % et 30 % de résiliation, observé sur seulement 100 abonnés, peut s'expliquer par la fluctuation d'échantillonnage. Ce n'est pas la preuve que les deux offres ont le même taux de résiliation : il faudrait plus de données pour trancher.

## À retenir

- Le khi-deux compare effectifs observés et attendus : χ² = Σ (O − E)² / E.
- Ajustement : `stats.chisquare(observes, f_exp=...)`, avec k − 1 degrés de liberté pour k catégories.
- Indépendance : `stats.chi2_contingency(tableau)`, avec (lignes − 1) × (colonnes − 1) degrés de liberté ; effectif attendu = total ligne × total colonne / total général.
- Conditions : des effectifs (pas des pourcentages), des individus indépendants, des effectifs attendus d'au moins 5 environ.
- Mesurez l'intensité avec le V de Cramér ; une association n'est pas une causalité.

## Exercices

### Exercice 1 — Répartition des ventes

Un magasin prévoyait que ses ventes se répartiraient à 50 % le samedi, 30 % le vendredi et 20 % les autres jours. Sur 300 ventes, il observe 135 le samedi, 105 le vendredi et 60 les autres jours. La répartition observée est-elle compatible avec la prévision au seuil 5 % ?

```solution-python
import numpy as np
from scipy import stats

observes = np.array([135, 105, 60])
attendus = 300 * np.array([0.5, 0.3, 0.2])
print(attendus)
res = stats.chisquare(observes, f_exp=attendus)
print(round(res.statistic, 3), round(res.pvalue, 4))
```

```text
[150.  90.  60.]
4.0 0.1353
```

χ² = (135 − 150)² / 150 + (105 − 90)² / 90 + 0 = 1,5 + 2,5 = 4 avec 2 degrés de liberté ; p ≈ 0,135 > 0,05 : on ne rejette pas la répartition prévue.

### Exercice 2 — Tableau croisé

Une enquête auprès de 300 salariés croise le mode de travail (sur site, hybride) et la satisfaction (satisfait, non satisfait) : sur site, 70 satisfaits et 80 non satisfaits ; en hybride, 100 satisfaits et 50 non satisfaits. Testez l'indépendance au seuil 5 % et donnez les effectifs attendus.

```solution-python
import numpy as np
from scipy import stats

t = np.array([[70, 80],
              [100, 50]])
res = stats.chi2_contingency(t)
print(round(res.statistic, 3), res.dof, round(res.pvalue, 5))
print(res.expected_freq)
```

```text
11.416 1 0.00073
[[85. 65.]
 [85. 65.]]
```

p ≈ 0,0007 < 0,05 : on rejette l'indépendance. Les salariés en hybride sont plus souvent satisfaits (100 / 150 ≈ 67 % contre 70 / 150 ≈ 47 %). Les effectifs attendus sont tous bien supérieurs à 5. Attention : cela ne prouve pas que le mode hybride cause la satisfaction (le type de poste, par exemple, peut jouer sur les deux).

### Exercice 3 — Données inadaptées

Un collègue veut appliquer un khi-deux au tableau suivant : « taux de clic : 4,2 % pour la version A et 5,1 % pour la version B ». Pourquoi est-ce impossible tel quel ? Que lui faut-il ?

```solution-text
Le khi-deux s'applique à des EFFECTIFS, pas à des pourcentages : le même écart de taux est
anodin sur 100 visiteurs et très net sur 100 000. Il faut le nombre de visiteurs de chaque
version et le nombre de clics (donc aussi de non-clics), pour construire un tableau 2 × 2
d'effectifs, puis vérifier que les effectifs attendus sont suffisants.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Corrélation, régression et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Deux variables quantitatives

Jusqu'ici, nous avons surtout étudié une variable à la fois, ou une variable comparée entre groupes. Ce module s'intéresse à la **relation entre deux variables quantitatives** : le budget publicitaire et les ventes, l'âge et le temps d'utilisation d'une application, la surface et le loyer… Le premier réflexe est toujours de **regarder** les données sous forme de **nuage de points** (en anglais *scatter plot*) : chaque individu est un point, avec une variable en abscisse et l'autre en ordonnée.

Une entreprise (fictive) a relevé, sur dix mois, son budget publicitaire (en milliers d'euros) et ses ventes (en milliers d'euros) :

```python
import numpy as np

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])
for x, y in zip(pub, ventes):
    print(f"{x:4.1f} | {' ' * round((y - 10) * 2)}●")
```

```text
 1.0 |     ●
 1.5 |         ●
 2.0 |         ●
 2.5 |               ●
 3.0 |               ●
 3.5 |                    ●
 4.0 |                     ●
 4.5 |                          ●
 5.0 |                           ●
 5.5 |                               ●
```

Les points s'alignent presque sur une droite montante : quand le budget augmente, les ventes augmentent.

## La covariance

La **covariance** mesure si deux variables varient dans le même sens :

```text
cov(x, y) = Σ (xi − x̄) × (yi − ȳ) / (n − 1)
```

Si, pour la plupart des individus, x et y sont **ensemble** au-dessus ou **ensemble** en dessous de leur moyenne, les produits sont positifs et la covariance aussi. Son défaut : sa valeur dépend des unités (exprimer les ventes en euros au lieu de milliers d'euros la multiplie par 1 000), elle est donc difficile à interpréter.

## Le coefficient de corrélation de Pearson

Le **coefficient de corrélation linéaire de Pearson** r normalise la covariance par les deux écarts-types :

```text
r = cov(x, y) / (sx × sy)          toujours compris entre −1 et 1
```

```python
import numpy as np
import pandas as pd
from scipy import stats

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])
print("Covariance :", round(np.cov(pub, ventes)[0, 1], 4))
print("r (numpy)  :", round(np.corrcoef(pub, ventes)[0, 1], 4))
print("r (pandas) :", round(pd.Series(pub).corr(pd.Series(ventes)), 4))
res = stats.pearsonr(pub, ventes)
print(f"r (scipy)  : {res.statistic:.4f}   p = {res.pvalue:.1e}")
```

```text
Covariance : 6.4694
r (numpy)  : 0.9921
r (pandas) : 0.9921
r (scipy)  : 0.9921   p = 1.7e-08
```

Lecture de r :

| Valeur de r | Interprétation |
|---|---|
| proche de 1 | forte relation linéaire croissante |
| proche de −1 | forte relation linéaire décroissante |
| proche de 0 | pas de relation **linéaire** (il peut y avoir une autre forme de relation !) |

Ici r ≈ 0,99 : une relation linéaire croissante très forte. La p-valeur de `pearsonr` teste H0 : « la corrélation dans la population est nulle ». Comme toujours, une p-valeur faible dit que la corrélation est difficilement explicable par le hasard, pas qu'elle est forte ni qu'elle est causale.

Le carré r² (ici environ 0,98) a une interprétation utile, que nous verrons avec la régression : la part de la variance d'une variable « expliquée » linéairement par l'autre.

## Les limites de r

**r ne mesure que les relations linéaires.** Une relation parfaite mais en forme de U donne r = 0 :

```python
import numpy as np

x = np.arange(-5, 6)
y = x ** 2
print(x)
print(y)
print("r =", round(np.corrcoef(x, y)[0, 1], 4))
```

```text
[-5 -4 -3 -2 -1  0  1  2  3  4  5]
[25 16  9  4  1  0  1  4  9 16 25]
r = 0.0
```

y est entièrement déterminé par x, et pourtant r = 0. D'où la règle : **toujours regarder le nuage de points** avant de calculer r.

**r est sensible aux valeurs extrêmes.** Un seul point peut créer une corrélation qui n'existe pas dans le reste des données :

```python
import numpy as np
from scipy import stats

x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
y = np.array([5, 3, 6, 4, 5, 3, 6, 4, 5, 30])
print("Pearson, tous les points  :", round(stats.pearsonr(x, y).statistic, 3))
print("Pearson, sans le dernier  :", round(stats.pearsonr(x[:-1], y[:-1]).statistic, 3))
print("Spearman, tous les points :", round(stats.spearmanr(x, y).statistic, 3))
```

```text
Pearson, tous les points  : 0.527
Pearson, sans le dernier  : 0.081
Spearman, tous les points : 0.328
```

## La corrélation de Spearman

Le **coefficient de Spearman** calcule la corrélation de Pearson sur les **rangs** des valeurs (1 pour la plus petite, 2 pour la suivante…). Il mesure si la relation est **monotone** (toujours croissante ou toujours décroissante), même si elle n'est pas linéaire, et il est moins sensible aux valeurs extrêmes. Il convient aussi aux variables ordinales.

```python
import numpy as np
from scipy import stats

x = np.arange(1, 11)
y = np.exp(x / 2)          # croissance exponentielle : monotone mais pas linéaire
print("Pearson  :", round(stats.pearsonr(x, y).statistic, 3))
print("Spearman :", round(stats.spearmanr(x, y).statistic, 3))
```

```text
Pearson  : 0.865
Spearman : 1.0
```

La relation est parfaitement monotone (Spearman = 1), mais pas linéaire (Pearson < 1). Dans pandas : `df["a"].corr(df["b"], method="spearman")`, et `df.corr(numeric_only=True)` calcule la **matrice de corrélation** de toutes les colonnes numériques (sans `numeric_only=True`, les versions récentes de pandas lèvent une erreur si le tableau contient du texte).

## Corrélation n'est pas causalité

C'est la règle la plus importante de ce module. Une corrélation entre A et B peut avoir plusieurs explications :

1. A cause B ;
2. B cause A (**causalité inverse**) : les entreprises qui vendent plus ont plus de budget pour la publicité ;
3. un **facteur de confusion** C (en anglais *confounder*) cause à la fois A et B ;
4. le **hasard**, surtout si l'on a cherché parmi beaucoup de paires de variables ;
5. un **biais de sélection** dans la façon dont les données ont été collectées.

Exemple classique, simulé ici : sur 200 jours, les ventes de glaces et le nombre de noyades sont corrélés… parce que tous deux augmentent avec la **température**.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(12)
temperature = rng.uniform(5, 35, size=200)
glaces = 20 + 3 * temperature + rng.normal(0, 10, 200)
noyades = 0.5 + 0.1 * temperature + rng.normal(0, 0.8, 200)
print("r(glaces, noyades) =", round(stats.pearsonr(glaces, noyades).statistic, 3))

# On retire de chaque variable la part expliquée linéairement par la température
res_g = glaces - np.polyval(np.polyfit(temperature, glaces, 1), temperature)
res_n = noyades - np.polyval(np.polyfit(temperature, noyades, 1), temperature)
print("r à température fixée  =", round(stats.pearsonr(res_g, res_n).statistic, 3))
```

```text
r(glaces, noyades) = 0.737
r à température fixée  = 0.068
```

Dans cette simulation, les glaces n'ont **aucun** effet sur les noyades, et pourtant r ≈ 0,74. Une fois l'effet de la température retiré (on parle de **corrélation partielle**), il ne reste presque rien. Interdire les glaces ne sauverait personne.

> Pour établir une causalité, la méthode de référence est l'**expérience randomisée** : on affecte **au hasard** le traitement (la version d'une page, un médicament…). Le hasard équilibre en moyenne tous les autres facteurs entre les groupes, connus ou inconnus. Avec des données simplement observées, restez prudent : parlez d'**association**, et cherchez les facteurs de confusion possibles.

## À retenir

- Regardez toujours le nuage de points avant de calculer un coefficient.
- Pearson r ∈ [−1, 1] mesure l'intensité d'une relation **linéaire** ; r ≈ 0 n'exclut pas une relation non linéaire.
- r est sensible aux valeurs extrêmes ; Spearman (sur les rangs) mesure une relation monotone et est plus robuste.
- Outils : `np.corrcoef`, `Series.corr` / `DataFrame.corr`, `stats.pearsonr`, `stats.spearmanr`.
- Corrélation ≠ causalité : causalité inverse, facteurs de confusion, hasard, biais de sélection ; seule une expérience randomisée permet de conclure simplement à un effet causal.

## Exercices

### Exercice 1 — Calculer et interpréter r

Pour 8 appartements (fictifs), surface (m²) : 25, 32, 40, 48, 55, 63, 70, 85 ; loyer (€) : 610, 690, 780, 850, 960, 1010, 1120, 1290. Calculez r de Pearson et de Spearman. Comment décrire la relation ?

```solution-python
import numpy as np
from scipy import stats

surface = np.array([25, 32, 40, 48, 55, 63, 70, 85])
loyer = np.array([610, 690, 780, 850, 960, 1010, 1120, 1290])
print(round(stats.pearsonr(surface, loyer).statistic, 4))
print(round(stats.spearmanr(surface, loyer).statistic, 4))
```

```text
0.9983
1.0
```

Relation linéaire croissante très forte (r ≈ 0,998), et parfaitement monotone (Spearman = 1 : le loyer augmente toujours avec la surface dans ces données).

### Exercice 2 — Trouver l'explication

Pour chaque corrélation observée, proposez une explication autre que « A cause B » : (a) les villes qui ont le plus de pompiers ont le plus d'incendies ; (b) les élèves qui prennent des cours particuliers ont en moyenne de moins bonnes notes ; (c) le nombre de films d'un acteur est corrélé, sur 10 ans, au prix d'un produit agricole.

```solution-text
(a) Facteur de confusion : la taille de la ville. Les grandes villes ont plus d'incendies ET plus
    de pompiers.
(b) Causalité inverse (ou sélection) : ce sont souvent les élèves en difficulté qui prennent des
    cours particuliers ; les mauvaises notes conduisent aux cours, pas l'inverse.
(c) Hasard : deux séries qui évoluent dans le temps peuvent être corrélées sans aucun lien, surtout
    si l'on a cherché parmi de nombreuses séries.
```

### Exercice 3 — Une corrélation nulle

Un analyste trouve r = 0,02 entre la dose quotidienne d'un engrais et le rendement d'une culture, et conclut que l'engrais n'a aucun effet. Quelle vérification lui conseillez-vous ? Illustrez avec des données où le rendement monte puis baisse.

```solution-python
import numpy as np
from scipy import stats

dose = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8])
rendement = np.array([40, 52, 61, 66, 68, 66, 61, 52, 40])
print(round(stats.pearsonr(dose, rendement).statistic, 3))
```

```text
0.0
```

Il faut regarder le nuage de points : r ne détecte que les relations linéaires. Ici le rendement augmente jusqu'à une dose de 4 puis diminue (trop d'engrais nuit) : l'effet est fort, mais r vaut 0.
"""

M5_L2 = r"""
## De la corrélation à la prédiction

La corrélation mesure l'intensité d'une relation linéaire. La **régression linéaire simple** va plus loin : elle trouve **la droite** qui résume le mieux cette relation, pour décrire et **prédire** une variable y (dite *expliquée*, ou *cible*) à partir d'une variable x (dite *explicative*) :

```text
ŷ = b0 + b1 × x
```

- b1 est la **pente** : la variation moyenne de y quand x augmente d'une unité ;
- b0 est l'**ordonnée à l'origine** (en anglais *intercept*) : la valeur prédite quand x = 0 ;
- ŷ (« y chapeau ») est la valeur **prédite** par la droite.

## La méthode des moindres carrés

Pour chaque point, le **résidu** est l'écart entre la valeur observée et la valeur prédite : `ei = yi − ŷi`. La méthode des **moindres carrés** choisit la droite qui rend **minimale la somme des carrés des résidus**. Elle donne des formules simples :

```text
b1 = r × sy / sx  =  cov(x, y) / sx²
b0 = ȳ − b1 × x̄                 (la droite passe toujours par le point moyen (x̄, ȳ))
```

Reprenons le budget publicitaire et les ventes de la leçon précédente :

```python
import numpy as np
from scipy import stats

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])

r = stats.pearsonr(pub, ventes).statistic
b1 = r * ventes.std(ddof=1) / pub.std(ddof=1)
b0 = ventes.mean() - b1 * pub.mean()
print(f"À la main : b1 = {b1:.4f}   b0 = {b0:.4f}")

reg = stats.linregress(pub, ventes)
print(f"linregress : pente = {reg.slope:.4f}   ordonnée = {reg.intercept:.4f}")
print(f"r = {reg.rvalue:.4f}   R² = {reg.rvalue ** 2:.4f}   p = {reg.pvalue:.1e}   SE pente = {reg.stderr:.4f}")
```

```text
À la main : b1 = 2.8230   b0 = 9.1952
linregress : pente = 2.8230   ordonnée = 9.1952
r = 0.9921   R² = 0.9843   p = 1.7e-08   SE pente = 0.1263
```

`stats.linregress` renvoie la pente (`slope`), l'ordonnée à l'origine (`intercept`), r (`rvalue`), la p-valeur du test de la pente (`pvalue`) et l'erreur standard de la pente (`stderr`). `np.polyfit(x, y, 1)` donne aussi la pente et l'ordonnée à l'origine (dans cet ordre).

La droite est : **ventes ≈ 9,20 + 2,82 × pub**.

## Interpréter les coefficients

- **Pente** : chaque millier d'euros supplémentaire de publicité est **associé** à environ 2,82 milliers d'euros de ventes en plus, en moyenne. On dit « associé » : ces données sont observées, pas issues d'une expérience. D'autres facteurs (saison, prix, concurrence) ont pu évoluer en même temps que le budget.
- **Ordonnée à l'origine** : le modèle prévoit 9,2 k€ de ventes sans publicité. Mais x = 0 est **en dehors** des données observées (de 1 à 5,5) : cette valeur n'est qu'un point d'ancrage mathématique, à interpréter avec prudence.

## Prédire, sans extrapoler

```python
from scipy import stats
import numpy as np

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])
reg = stats.linregress(pub, ventes)
for budget in [3.2, 20.0]:
    print(budget, "->", round(reg.intercept + reg.slope * budget, 2))
```

```text
3.2 -> 18.23
20.0 -> 65.66
```

Pour un budget de 3,2 k€, à l'intérieur de la plage observée, la prédiction de 18,2 k€ est raisonnable. Pour 20 k€, le calcul donne 65,7 k€, mais c'est une **extrapolation** : rien ne garantit que la relation reste linéaire si loin des données (le marché peut saturer). Ne prédisez qu'à l'intérieur, ou près, de la plage observée.

## Le coefficient de détermination R²

On décompose la variabilité totale de y :

```text
SCT = Σ (yi − ȳ)²        somme des carrés totale
SCR = Σ (yi − ŷi)²       somme des carrés des résidus (ce que la droite n'explique pas)
R²  = 1 − SCR / SCT
```

**R²** est la part de la variance de y expliquée par la relation linéaire avec x. En régression linéaire simple, R² = r².

```python
import numpy as np
from scipy import stats

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])
reg = stats.linregress(pub, ventes)
predites = reg.intercept + reg.slope * pub
residus = ventes - predites
print("Résidus :", np.round(residus, 2))
print("Somme des résidus :", round(residus.sum(), 10))
sct = ((ventes - ventes.mean()) ** 2).sum()
scr = (residus ** 2).sum()
print(f"SCT = {sct:.3f}   SCR = {scr:.3f}   R² = {1 - scr / sct:.4f}")
print(f"Écart-type des résidus : {np.sqrt(scr / (pub.size - 2)):.3f}")
```

```text
Résidus : [ 0.08  0.37 -0.64  0.65 -0.66  0.42 -0.69  0.5  -0.41  0.38]
Somme des résidus : 0.0
SCT = 167.001   SCR = 2.630   R² = 0.9843
Écart-type des résidus : 0.573
```

R² ≈ 0,98 : environ 98 % de la variance des ventes est expliquée par la relation linéaire avec le budget, dans ces données. L'écart-type des résidus (calculé avec n − 2 degrés de liberté, car on a estimé deux coefficients) indique que les prédictions s'écartent typiquement d'environ 0,57 k€ des valeurs observées.

> Un R² élevé ne prouve ni une causalité, ni que le modèle linéaire est adapté ; un R² faible ne veut pas dire que x n'a aucun effet (il peut être réel mais noyé dans beaucoup d'autres facteurs).

## Tester et encadrer la pente

La p-valeur de `linregress` teste H0 : « la pente de la population est nulle » (x n'est pas linéairement associé à y). L'intervalle de confiance de la pente utilise la loi de Student à n − 2 degrés de liberté :

```python
import numpy as np
from scipy import stats

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])
reg = stats.linregress(pub, ventes)
t_crit = stats.t.ppf(0.975, df=pub.size - 2)
print(f"IC 95 % de la pente : [{reg.slope - t_crit * reg.stderr:.3f} ; {reg.slope + t_crit * reg.stderr:.3f}]")
```

```text
IC 95 % de la pente : [2.532 ; 3.114]
```

Les valeurs plausibles de la pente vont d'environ 2,5 à 3,1 k€ de ventes par k€ de publicité, au niveau de confiance 95 %.

## Vérifier les hypothèses avec les résidus

Ces tests et intervalles reposent sur des hypothèses : relation **linéaire**, résidus **indépendants**, de **dispersion constante** le long de la droite, et approximativement **normaux** (surtout important pour de petits échantillons). On les contrôle en examinant les résidus : ils doivent fluctuer au hasard autour de 0, sans forme particulière. Ici, ils alternent entre −0,7 et +0,7 sans tendance : rien d'alarmant. Une forme en U dans les résidus signale une relation non linéaire ; un « entonnoir » (résidus de plus en plus dispersés) une dispersion non constante.

## À retenir

- Régression linéaire simple : ŷ = b0 + b1 × x, ajustée par les moindres carrés ; b1 = r × sy / sx, b0 = ȳ − b1 × x̄.
- La pente est la variation moyenne de y associée à une unité de x ; sans expérience randomisée, parlez d'association.
- Ne prédisez pas loin de la plage observée (extrapolation).
- R² = part de la variance de y expliquée par la droite ; en régression simple, R² = r².
- `stats.linregress` donne pente, ordonnée, r, p-valeur et erreur standard de la pente ; examinez toujours les résidus.

## Exercices

### Exercice 1 — Loyer et surface

Avec les données de surface (25, 32, 40, 48, 55, 63, 70, 85 m²) et de loyer (610, 690, 780, 850, 960, 1010, 1120, 1290 €), estimez la droite de régression du loyer en fonction de la surface, donnez R² et prédisez le loyer d'un 60 m².

```solution-python
import numpy as np
from scipy import stats

surface = np.array([25, 32, 40, 48, 55, 63, 70, 85])
loyer = np.array([610, 690, 780, 850, 960, 1010, 1120, 1290])
reg = stats.linregress(surface, loyer)
print(round(reg.slope, 3), round(reg.intercept, 2), round(reg.rvalue ** 2, 4))
print(round(reg.intercept + reg.slope * 60, 1))
```

```text
11.253 325.79 0.9965
1001.0
```

Loyer ≈ 325,79 + 11,25 × surface : chaque m² supplémentaire est associé à environ 11,25 € de loyer en plus. R² ≈ 0,997. Pour 60 m², le modèle prédit environ 1 001 €.

### Exercice 2 — Lire une sortie

Une régression du temps de livraison (en heures) sur la distance (en km), sur 50 livraisons, donne : pente = 0,042, ordonnée = 1,8, R² = 0,36, p (pente) = 0,00001. Interprétez chaque nombre. Peut-on prédire le temps pour 2 000 km si les distances observées vont de 5 à 400 km ?

```solution-text
- Pente 0,042 : chaque kilomètre supplémentaire est associé, en moyenne, à 0,042 heure de plus
  (environ 2,5 minutes), soit 4,2 heures par tranche de 100 km.
- Ordonnée 1,8 : temps prédit pour une distance nulle (temps de préparation, par exemple) ;
  à interpréter avec prudence si aucune distance proche de 0 n'est observée.
- R² = 0,36 : la distance explique environ 36 % de la variance des temps ; d'autres facteurs
  (trafic, transporteur…) comptent beaucoup.
- p = 0,00001 : une pente nulle est très peu compatible avec les données ; cela ne dit pas que la
  relation est forte (voir R²).
- 2 000 km est très loin de la plage observée (5 à 400 km) : ce serait une extrapolation risquée.
```

### Exercice 3 — Pente et corrélation

Montrez sur les données publicité/ventes que la pente vaut r × sy / sx, et que régresser x sur y ne donne pas la pente inverse 1 / b1 (la régression n'est pas symétrique).

```solution-python
import numpy as np
from scipy import stats

pub = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
ventes = np.array([12.1, 13.8, 14.2, 16.9, 17.0, 19.5, 19.8, 22.4, 22.9, 25.1])
y_sur_x = stats.linregress(pub, ventes)
x_sur_y = stats.linregress(ventes, pub)
print(round(y_sur_x.slope, 4), round(1 / y_sur_x.slope, 4), round(x_sur_y.slope, 4))
print(round(y_sur_x.slope * x_sur_y.slope, 4), round(y_sur_x.rvalue ** 2, 4))
```

```text
2.823 0.3542 0.3487
0.9843 0.9843
```

La pente de x sur y (0,3487) n'est pas 1 / 2,823 = 0,3542 : chaque régression minimise les écarts verticaux de sa propre variable cible. Le produit des deux pentes est égal à r² : elles ne sont inverses l'une de l'autre que si la corrélation est parfaite.
"""

M5_L3 = r"""
## Le projet

Pour terminer, vous allez mener une analyse statistique complète, de la description des données jusqu'aux conclusions, en mobilisant toute la formation. Le contexte est **fictif** :

> L'équipe d'une application de méditation a testé une **nouvelle interface**. Pendant un mois, 120 utilisateurs ont été affectés **au hasard** à l'ancienne ou à la nouvelle version. Pour chacun, on connaît la version, la plateforme (iOS, Android, web), l'âge, le temps d'utilisation hebdomadaire moyen (en minutes) et le fait d'avoir souscrit un abonnement payant.

Questions posées par l'équipe :

1. Comment se répartit le temps d'utilisation ?
2. La nouvelle interface augmente-t-elle le temps d'utilisation ?
3. Le taux d'abonnement dépend-il de la plateforme ?
4. Le temps d'utilisation est-il lié à l'âge ?

Les données sont **simulées** avec une graine fixe, pour que vous obteniez exactement les mêmes résultats. Dans un vrai projet, vous les chargeriez depuis un fichier, par exemple avec `pd.read_csv("utilisateurs.csv")`. Chaque bloc ci-dessous recrée les données pour pouvoir être exécuté seul ; dans un notebook, vous ne les créeriez qu'une fois.

## Étape 1 — Contrôler et décrire les données

Avant toute analyse, on vérifie la taille du tableau et l'absence de valeurs manquantes, puis on décrit la variable principale.

```python
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(2026)
n = 120
df = pd.DataFrame({
    "version": rng.choice(["ancienne", "nouvelle"], size=n),
    "plateforme": rng.choice(["iOS", "Android", "web"], size=n, p=[0.4, 0.4, 0.2]),
    "age": rng.integers(18, 66, size=n),
})
df["minutes"] = (60 + 12 * (df["version"] == "nouvelle") - 0.5 * (df["age"] - 40)
                 + rng.gamma(2.0, 10.0, size=n) - 20).round(1)
df["abonne"] = rng.random(n) < np.where(df["plateforme"] == "web", 0.2, 0.4)

print(df.shape, "- valeurs manquantes :", df.isna().sum().sum())
m = df["minutes"]
print(m.describe().round(2))
print("Asymétrie :", round(m.skew(), 2))
q1, q3 = m.quantile([0.25, 0.75])
iqr = q3 - q1
print("Valeurs au-delà de Q3 + 1,5 IQR :", sorted(m[m > q3 + 1.5 * iqr]))
print("Valeurs en deçà de Q1 - 1,5 IQR :", sorted(m[m < q1 - 1.5 * iqr]))
bas, haut = stats.t.interval(0.95, df=m.size - 1, loc=m.mean(), scale=stats.sem(m))
print(f"IC 95 % de la durée moyenne : [{bas:.1f} ; {haut:.1f}] minutes")
print(df["plateforme"].value_counts())
print("Part d'abonnés :", round(df["abonne"].mean(), 3))
```

```text
(120, 5) - valeurs manquantes : 0
count    120.00
mean      65.69
std       17.67
min       33.20
25%       53.72
50%       63.20
75%       73.88
max      122.60
Name: minutes, dtype: float64
Asymétrie : 0.92
Valeurs au-delà de Q3 + 1,5 IQR : [107.0, 119.3, 121.5, 122.6]
Valeurs en deçà de Q1 - 1,5 IQR : []
IC 95 % de la durée moyenne : [62.5 ; 68.9] minutes
plateforme
iOS        49
Android    48
web        23
Name: count, dtype: int64
Part d'abonnés : 0.267
```

Lecture :

- **Contrôle** : 120 utilisateurs, 5 variables : deux qualitatives nominales (`version`, `plateforme`), une quantitative discrète (`age`), une quantitative continue (`minutes`) et une binaire (`abonne`). Aucune valeur manquante. Dans des données réelles, cette étape révèle souvent des doublons ou des valeurs impossibles à traiter avant tout calcul.
- **Tendance centrale** : moyenne 65,7 minutes, médiane 63,2. La moyenne dépasse légèrement la médiane.
- **Dispersion** : écart-type d'environ 17,7 minutes ; la moitié centrale des utilisateurs se situe entre 53,7 et 73,9 minutes (IQR ≈ 20 minutes).
- **Forme** : asymétrie positive (0,92) : la distribution s'étale vers les grandes valeurs. Quatre utilisateurs très assidus (de 107 à 123 minutes) dépassent la borne de Tukey. Ces valeurs sont plausibles (rien d'impossible dans 2 heures d'utilisation par semaine) : on les **conserve**, ce sont de vrais utilisateurs intensifs.
- **Estimation** : l'IC à 95 % du temps moyen de la population d'utilisateurs est d'environ [62,5 ; 68,9] minutes. Avec n = 120, le TCL rend cet intervalle fiable malgré l'asymétrie.
- Environ 27 % des utilisateurs de l'échantillon sont abonnés ; le web est la plateforme la moins représentée (23 utilisateurs).

## Étape 2 — La nouvelle interface augmente-t-elle le temps d'utilisation ?

Les deux groupes sont **indépendants** (des utilisateurs différents) : on utilise le test de Welch. Hypothèses : H0 : les temps moyens sont égaux ; H1 : ils diffèrent (test bilatéral, choisi avant de regarder les données). Seuil α = 0,05.

```python
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(2026)
n = 120
df = pd.DataFrame({
    "version": rng.choice(["ancienne", "nouvelle"], size=n),
    "plateforme": rng.choice(["iOS", "Android", "web"], size=n, p=[0.4, 0.4, 0.2]),
    "age": rng.integers(18, 66, size=n),
})
df["minutes"] = (60 + 12 * (df["version"] == "nouvelle") - 0.5 * (df["age"] - 40)
                 + rng.gamma(2.0, 10.0, size=n) - 20).round(1)
df["abonne"] = rng.random(n) < np.where(df["plateforme"] == "web", 0.2, 0.4)

print(df.groupby("version")["minutes"].agg(["count", "mean", "median", "std"]).round(2))
a = df.loc[df["version"] == "ancienne", "minutes"]
b = df.loc[df["version"] == "nouvelle", "minutes"]
res = stats.ttest_ind(b, a, equal_var=False)
ic = res.confidence_interval(confidence_level=0.95)
print(f"Différence (nouvelle - ancienne) : {b.mean() - a.mean():.2f} min")
print(f"Welch : t = {res.statistic:.3f}   p = {res.pvalue:.4f}   IC 95 % [{ic.low:.2f} ; {ic.high:.2f}]")
s_poole = np.sqrt(((a.size - 1) * a.var() + (b.size - 1) * b.var()) / (a.size + b.size - 2))
print("d de Cohen :", round((b.mean() - a.mean()) / s_poole, 2))
print(df.groupby("version")["age"].mean().round(1))
```

```text
          count   mean  median    std
version
ancienne     64  60.90   59.75  17.34
nouvelle     56  71.17   67.45  16.55
Différence (nouvelle - ancienne) : 10.27 min
Welch : t = 3.317   p = 0.0012   IC 95 % [4.14 ; 16.41]
d de Cohen : 0.61
version
ancienne    41.7
nouvelle    41.2
Name: age, dtype: float64
```

Lecture :

- Les utilisateurs de la nouvelle interface passent en moyenne **10,3 minutes de plus** par semaine (71,2 contre 60,9), et la médiane va dans le même sens.
- p ≈ 0,0012 < 0,05 : on rejette H0. Si les deux versions avaient le même temps moyen, une différence au moins aussi grande n'apparaîtrait que dans environ 0,12 % des expériences de ce type.
- L'IC à 95 % de la différence va d'environ **4,1 à 16,4 minutes** : l'effet est probablement positif, mais sa taille reste assez incertaine. Le d de Cohen (0,61) indique un effet d'ampleur moyenne.
- L'âge moyen est presque identique dans les deux groupes (41,7 et 41,2 ans) : c'est l'effet attendu du **tirage au sort**, qui équilibre les groupes. Comme l'affectation est **aléatoire**, on peut attribuer la différence à l'interface (relation **causale**), ce qui serait impossible avec des données simplement observées.

## Étape 3 — L'abonnement dépend-il de la plateforme ?

Deux variables qualitatives : test du khi-deux d'indépendance. H0 : la plateforme et l'abonnement sont indépendants.

```python
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(2026)
n = 120
df = pd.DataFrame({
    "version": rng.choice(["ancienne", "nouvelle"], size=n),
    "plateforme": rng.choice(["iOS", "Android", "web"], size=n, p=[0.4, 0.4, 0.2]),
    "age": rng.integers(18, 66, size=n),
})
df["minutes"] = (60 + 12 * (df["version"] == "nouvelle") - 0.5 * (df["age"] - 40)
                 + rng.gamma(2.0, 10.0, size=n) - 20).round(1)
df["abonne"] = rng.random(n) < np.where(df["plateforme"] == "web", 0.2, 0.4)

tableau = pd.crosstab(df["plateforme"], df["abonne"])
print(tableau)
print(pd.crosstab(df["plateforme"], df["abonne"], normalize="index").round(3))
res = stats.chi2_contingency(tableau)
print(f"χ² = {res.statistic:.3f}   ddl = {res.dof}   p = {res.pvalue:.4f}")
print("Plus petit effectif attendu :", round(res.expected_freq.min(), 2))
```

```text
abonne      False  True
plateforme
Android        36     12
iOS            32     17
web            20      3
abonne      False  True
plateforme
Android     0.750  0.250
iOS         0.653  0.347
web         0.870  0.130
χ² = 3.866   ddl = 2   p = 0.1447
Plus petit effectif attendu : 6.13
```

Lecture :

- Dans l'échantillon, le taux d'abonnement varie : 34,7 % sur iOS, 25 % sur Android, 13 % sur le web.
- Pourtant, p ≈ 0,14 > 0,05 : on **ne rejette pas** H0. Ces écarts restent compatibles avec la fluctuation d'échantillonnage, en particulier parce que le groupe web est petit (23 utilisateurs, dont 3 abonnés).
- Les conditions sont remplies : le plus petit effectif attendu (6,13) dépasse 5.
- Conclusion honnête : **les données ne permettent pas de conclure**. Cela ne prouve pas que le taux d'abonnement est le même sur toutes les plateformes ; une étude avec davantage d'utilisateurs web serait nécessaire.

## Étape 4 — Temps d'utilisation et âge

Deux variables quantitatives : nuage de points (à tracer dans un vrai projet), corrélation, puis régression linéaire simple.

```python
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(2026)
n = 120
df = pd.DataFrame({
    "version": rng.choice(["ancienne", "nouvelle"], size=n),
    "plateforme": rng.choice(["iOS", "Android", "web"], size=n, p=[0.4, 0.4, 0.2]),
    "age": rng.integers(18, 66, size=n),
})
df["minutes"] = (60 + 12 * (df["version"] == "nouvelle") - 0.5 * (df["age"] - 40)
                 + rng.gamma(2.0, 10.0, size=n) - 20).round(1)
df["abonne"] = rng.random(n) < np.where(df["plateforme"] == "web", 0.2, 0.4)

r = stats.pearsonr(df["age"], df["minutes"])
print(f"Pearson : r = {r.statistic:.3f}   p = {r.pvalue:.4f}")
print(f"Spearman : {stats.spearmanr(df['age'], df['minutes']).statistic:.3f}")
reg = stats.linregress(df["age"], df["minutes"])
t_crit = stats.t.ppf(0.975, df=len(df) - 2)
print(f"minutes ≈ {reg.intercept:.2f} + ({reg.slope:.3f}) × âge   R² = {reg.rvalue ** 2:.3f}")
print(f"IC 95 % de la pente : [{reg.slope - t_crit * reg.stderr:.3f} ; {reg.slope + t_crit * reg.stderr:.3f}]")
for age in [25, 55]:
    print(age, "ans ->", round(reg.intercept + reg.slope * age, 1), "min")
```

```text
Pearson : r = -0.304   p = 0.0007
Spearman : -0.335
minutes ≈ 83.05 + (-0.418) × âge   R² = 0.092
IC 95 % de la pente : [-0.658 ; -0.179]
25 ans -> 72.6 min
55 ans -> 60.0 min
```

Lecture :

- La corrélation est **négative et modérée** (r ≈ −0,30, Spearman ≈ −0,34) : les utilisateurs plus âgés utilisent un peu moins l'application, en moyenne. p ≈ 0,0007 : une corrélation nulle dans la population est peu compatible avec les données.
- **Pente** : chaque année d'âge supplémentaire est associée à environ 0,42 minute d'utilisation en moins par semaine (IC à 95 % : de 0,18 à 0,66 minute en moins), soit environ 12,6 minutes d'écart prédit entre 25 et 55 ans.
- **R² ≈ 0,09** : l'âge n'explique qu'environ 9 % de la variance du temps d'utilisation. La relation est réelle mais faible ; l'âge ne permet pas de prédire précisément le comportement d'un individu.
- Ici, l'âge n'a pas été tiré au sort : c'est une **association**, pas une causalité démontrée. Des facteurs de confusion (temps libre, situation professionnelle…) peuvent jouer. Et l'on évitera d'extrapoler en dehors de 18–65 ans, la plage observée.

## Étape 5 — Rédiger les conclusions

Une analyse n'est utile que si ses conclusions sont claires et nuancées. Synthèse possible pour l'équipe :

```text
Synthèse — test de la nouvelle interface (120 utilisateurs, affectation aléatoire)

1. Usage : les utilisateurs passent en moyenne 66 minutes par semaine sur l'application
   (IC 95 % : 62 à 69 min ; médiane 63 min). Quelques utilisateurs très assidus
   (plus de 105 min) tirent la moyenne vers le haut.
2. Nouvelle interface : +10,3 min par semaine en moyenne (IC 95 % : +4 à +16 min,
   p = 0,001). L'affectation étant aléatoire, cet effet peut être attribué à l'interface.
   Recommandation : déployer, en continuant à mesurer l'effet à plus grande échelle.
3. Abonnement et plateforme : des écarts apparaissent (iOS 35 %, Android 25 %,
   web 13 %), mais ils ne sont pas statistiquement significatifs (p = 0,14) :
   l'échantillon web est trop petit pour conclure.
4. Âge : association négative modérée (r = -0,30) ; environ -0,4 min par année d'âge.
   L'âge n'explique qu'environ 9 % des différences d'usage. Il s'agit d'une
   association, pas d'un lien de cause à effet établi.

Limites : un seul mois d'observation ; 120 utilisateurs, dont 23 sur le web ;
plusieurs tests réalisés (la conclusion principale, sur l'interface, était fixée à l'avance).
```

Remarquez ce que cette synthèse **ne dit pas** : elle ne parle pas de « preuve », n'affirme pas qu'un résultat non significatif démontre l'absence d'effet, ne présente pas une association comme une cause, et accompagne chaque estimation de son incertitude.

## Pour vérifier : la « vérité » de la simulation

Comme les données sont simulées, nous connaissons le mécanisme qui les a produites : la nouvelle interface ajoute exactement **12 minutes** en moyenne, chaque année d'âge en retire **0,5**, et le taux d'abonnement vaut **40 %** sur iOS et Android contre **20 %** sur le web. Comparez avec vos résultats :

- l'effet de l'interface (vrai : 12) est bien dans l'IC [4,1 ; 16,4] ;
- l'effet de l'âge (vrai : −0,5) est bien dans l'IC [−0,66 ; −0,18] ;
- la différence d'abonnement entre plateformes **existe réellement**, mais le test ne l'a pas détectée : c'est une **erreur de type II**, typique d'un échantillon trop petit. Excellente illustration de la règle « ne pas rejeter H0 ne prouve pas H0 ».

Dans la vraie vie, on ne connaît jamais la vérité : c'est pourquoi chaque conclusion doit rester accompagnée de sa marge d'incertitude.

## Pour aller plus loin

- Tracez l'histogramme des minutes et le nuage de points âge / minutes (par exemple avec matplotlib).
- Doublez la taille de l'échantillon (`n = 240`) ou changez la graine : observez comment estimations, p-valeurs et conclusions fluctuent, et si le khi-deux détecte désormais la différence d'abonnement.

## À retenir

- Une analyse suit un ordre : contrôler les données, décrire, puis estimer et tester, enfin conclure.
- Choisissez la méthode selon le type des variables : test t pour comparer des moyennes, khi-deux pour deux variables qualitatives, corrélation et régression pour deux variables quantitatives.
- Accompagnez chaque estimation d'un intervalle de confiance et chaque test d'une taille d'effet.
- Une affectation aléatoire permet une conclusion causale ; des données observées ne montrent que des associations.
- Un résultat non significatif signifie « on ne peut pas conclure », pas « il n'y a pas d'effet ».
"""

QUIZ_M3 = [
    ("single", "Pour une loi normale, quelle proportion des valeurs se situe à moins de 2 écarts-types de la moyenne ?", None,
     ["Environ 68 %", "Environ 95 %", "Environ 99,7 %", "Exactement 100 %"], [1],
     "C'est la règle 68-95-99,7 : environ 95 % (95,45 %) des valeurs sont dans l'intervalle μ ± 2σ ; exactement 95 % correspond à μ ± 1,96σ."),
    ("single", "Dans scipy, que représente le paramètre scale de stats.norm(loc=500, scale=5) ?", None,
     ["La variance", "L'erreur standard", "La moyenne", "L'écart-type"], [3],
     "loc est la moyenne μ et scale l'écart-type σ. Passer la variance à la place de l'écart-type est une erreur fréquente."),
    ("single", "Que renvoie stats.norm(500, 5).ppf(0.01) ?", None,
     ["La masse sous laquelle se trouvent 1 % des sachets", "La probabilité qu'un sachet pèse moins de 0,01 g", "La probabilité d'une masse de exactement 500 g", "La densité en 500"], [0],
     "ppf est la fonction quantile, l'inverse de cdf : elle renvoie la valeur (ici environ 488,37 g) sous laquelle se trouve une proportion donnée (1 %)."),
    ("single", "Un sachet pèse 490 g ; les masses suivent N(500, 5). Quel est son score z ?", None,
     ["−10", "2", "−2", "0,98"], [2],
     "z = (x − μ) / σ = (490 − 500) / 5 = −2 : le sachet est 2 écarts-types sous la moyenne."),
    ("single", "Comment évolue l'erreur standard de la moyenne, σ / √n, si l'on multiplie la taille de l'échantillon par 4 ?", None,
     ["Elle est divisée par 4", "Elle est divisée par 2", "Elle ne change pas", "Elle est multipliée par 2"], [1],
     "√(4n) = 2√n : l'erreur standard est divisée par 2. Pour gagner en précision, il faut beaucoup plus de données."),
    ("multiple", "Que dit le théorème central limite sur la moyenne x̄ d'un échantillon aléatoire de taille n assez grande ?", None,
     ["Sa distribution est approximativement normale, même si la population ne l'est pas", "Son espérance est égale à μ", "Les données individuelles deviennent normales", "Son écart-type vaut σ / √n"], [0, 1, 3],
     "Le TCL porte sur la distribution de la moyenne : approximativement normale, centrée sur μ, d'écart-type σ / √n. Les données individuelles gardent leur distribution d'origine (par exemple asymétrique)."),
    ("true_false", "Un échantillon de 50 000 réponses volontaires à un questionnaire en ligne donne forcément une estimation fiable, grâce à sa grande taille.", None,
     ["Vrai", "Faux"], [1],
     "La taille réduit la fluctuation d'échantillonnage, mais ne corrige pas un biais de sélection : les volontaires ne sont pas représentatifs de l'ensemble de la population."),
    ("single", "Un IC à 95 % de la moyenne est [30,1 ; 36,6]. Quelle interprétation est correcte ?", None,
     ["Il y a 95 % de chances que la vraie moyenne soit dans [30,1 ; 36,6]", "95 % des individus ont une valeur entre 30,1 et 36,6", "95 % des futures moyennes d'échantillon tomberont dans cet intervalle", "La méthode utilisée produit des intervalles qui contiennent la vraie moyenne dans 95 % des échantillons"], [3],
     "La vraie moyenne est fixe : un intervalle calculé la contient ou non. Le 95 % qualifie la méthode, sur des échantillons répétés. L'intervalle porte sur la moyenne, pas sur les individus."),
    ("single", "Pourquoi utilise-t-on la loi de Student plutôt que la loi normale pour l'IC d'une moyenne ?", None,
     ["Parce que l'écart-type de la population est inconnu et estimé par s", "Parce que les données ne sont jamais normales", "Parce que n est toujours supérieur à 30", "Parce que la loi de Student donne des intervalles plus étroits"], [0],
     "Remplacer σ par son estimation s ajoute de l'incertitude ; la loi de Student, aux queues plus épaisses, en tient compte. Elle donne des intervalles plus larges et se rapproche de la loi normale quand n augmente."),
    ("multiple", "Quels changements rendent un intervalle de confiance d'une moyenne plus étroit ?", None,
     ["Augmenter la taille de l'échantillon", "Passer d'un niveau de confiance de 95 % à 99 %", "Des données moins dispersées", "Passer d'un niveau de confiance de 95 % à 90 %"], [0, 2, 3],
     "La marge vaut t × s / √n : elle diminue quand n augmente, quand s diminue ou quand le niveau de confiance baisse. Passer à 99 % élargit l'intervalle."),
]

QUIZ_M4 = [
    ("single", "Quelle est la définition correcte d'une p-valeur ?", None,
     ["La probabilité que H0 soit vraie", "La probabilité de se tromper en rejetant H0 dans cette étude", "La probabilité que H1 soit vraie", "La probabilité, si H0 est vraie, d'obtenir un résultat au moins aussi extrême que celui observé"], [3],
     "La p-valeur se calcule en supposant H0 vraie : c'est P(résultat au moins aussi extrême | H0), et non P(H0 | données)."),
    ("single", "Un test donne p = 0,24 avec α = 0,05. Quelle conclusion est correcte ?", None,
     ["On ne rejette pas H0 : les données ne permettent pas de conclure à un effet", "H0 est vraie", "On rejette H0", "L'effet est de 24 %"], [0],
     "p > α : on ne rejette pas H0. Cela ne prouve pas H0 : l'effet peut exister mais être trop petit pour être détecté avec ces données."),
    ("single", "Que représente le seuil α = 0,05 ?", None,
     ["La probabilité que le résultat soit important", "La puissance du test", "Le risque accepté de rejeter H0 alors qu'elle est vraie (erreur de type I)", "La probabilité de l'erreur de type II"], [2],
     "α est le risque de faux positif que l'on accepte, fixé avant l'analyse. La simulation du cours retrouve environ 5 % de rejets à tort quand H0 est vraie."),
    ("single", "Le temps de chaque employé est mesuré avant et après une formation. Quel test utiliser ?", None,
     ["Test de Welch pour échantillons indépendants", "Test t apparié (stats.ttest_rel)", "Test du khi-deux", "Aucun test n'est possible"], [1],
     "Les mêmes individus sont mesurés deux fois : les échantillons sont appariés. On analyse les différences individuelles avec ttest_rel."),
    ("single", "Dans scipy, comment obtenir le test de Welch pour deux échantillons indépendants a et b ?", None,
     ["stats.ttest_ind(a, b)", "stats.ttest_1samp(a, b)", "stats.ttest_rel(a, b)", "stats.ttest_ind(a, b, equal_var=False)"], [3],
     "Par défaut, ttest_ind suppose des variances égales (test de Student classique). equal_var=False donne le test de Welch, recommandé par défaut."),
    ("multiple", "Un test sur 200 000 clients donne p = 0,00001 pour une différence de panier moyen de 0,05 €. Quelles affirmations sont justes ?", None,
     ["La différence est statistiquement significative", "La différence est forcément importante pour l'entreprise", "Avec beaucoup de données, un écart minuscule peut être significatif", "Il faut juger la taille de l'effet et son intervalle de confiance"], [0, 2, 3],
     "La p-valeur dit seulement que l'écart est difficilement explicable par le hasard. Significatif ne veut pas dire important : 0,05 € est probablement négligeable."),
    ("single", "Un dé est lancé 120 fois. Combien de degrés de liberté a le test du khi-deux d'ajustement à la loi uniforme ?", None,
     ["5", "6", "120", "119"], [0],
     "Pour un test d'ajustement à k catégories, ddl = k − 1 = 6 − 1 = 5 : le dernier effectif est imposé par le total."),
    ("single", "Sur 500 visiteurs, 200 viennent d'un e-mail et 125 ont acheté, quel est l'effectif attendu de la case email / achat sous l'hypothèse d'indépendance ?", None,
     ["25", "40", "50", "62,5"], [2],
     "Effectif attendu = total de la ligne × total de la colonne / total général = 200 × 125 / 500 = 50."),
    ("multiple", "Quelles sont des conditions d'utilisation du test du khi-deux d'indépendance ?", None,
     ["Travailler sur des effectifs, pas sur des pourcentages", "Des individus indépendants, chacun dans une seule case", "Des effectifs attendus suffisants (au moins 5 environ)", "Des variables quantitatives normales"], [0, 1, 2],
     "Le khi-deux compare des comptages de variables qualitatives. La normalité des variables n'est pas une condition ; les effectifs attendus doivent être suffisants."),
    ("true_false", "Si l'on réalise 20 tests indépendants au seuil 5 % alors qu'aucun effet n'existe, on obtient en moyenne un résultat « significatif » par hasard.", None,
     ["Vrai", "Faux"], [0],
     "Chaque test a 5 % de risque de faux positif : 20 × 0,05 = 1 en moyenne, et la probabilité d'au moins un faux positif est d'environ 64 %. D'où l'intérêt de corrections comme Bonferroni."),
]

QUIZ_M5 = [
    ("single", "Que vaut le coefficient de corrélation de Pearson pour des données parfaitement alignées sur une droite décroissante ?", None,
     ["−1", "1", "0", "Cela dépend de la pente"], [0],
     "r = −1 pour une relation linéaire décroissante parfaite, quelle que soit la pente (tant qu'elle n'est pas nulle)."),
    ("single", "On calcule r = 0 entre deux variables. Que peut-on conclure ?", None,
     ["Les variables sont indépendantes", "Il y a une erreur de calcul", "Il n'y a pas de relation linéaire, mais une relation d'une autre forme reste possible", "La pente de la régression est 1"], [2],
     "r ne mesure que les relations linéaires : y = x² sur des x symétriques autour de 0 donne r = 0 alors que y dépend entièrement de x. Il faut regarder le nuage de points."),
    ("multiple", "Dans quels cas le coefficient de Spearman est-il préférable à celui de Pearson ?", None,
     ["Relation monotone mais non linéaire", "Présence de valeurs extrêmes", "Variables ordinales", "Variables qualitatives nominales"], [0, 1, 2],
     "Spearman travaille sur les rangs : il mesure une relation monotone, résiste mieux aux valeurs extrêmes et convient aux variables ordinales. Pour des variables nominales, il n'a pas de sens (pas d'ordre)."),
    ("single", "Dans les villes étudiées, le nombre de glaces vendues et le nombre de noyades sont fortement corrélés. Quelle explication est la plus plausible ?", None,
     ["Manger une glace augmente le risque de noyade", "Un facteur de confusion, la température, augmente les deux", "Les noyades font vendre des glaces", "La corrélation est forcément due au hasard"], [1],
     "Quand il fait chaud, on achète plus de glaces et on se baigne davantage. À température fixée, la corrélation disparaît presque : c'est un facteur de confusion."),
    ("single", "Quelle méthode permet le plus directement de conclure à un effet causal ?", None,
     ["Calculer une corrélation sur un très grand fichier", "Obtenir une p-valeur très faible", "Obtenir un R² supérieur à 0,9", "Une expérience avec affectation aléatoire du traitement"], [3],
     "Le tirage au sort équilibre en moyenne tous les autres facteurs entre les groupes, connus ou inconnus. Ni un grand n, ni un R² élevé, ni une petite p-valeur ne suffisent avec des données observées."),
    ("single", "Une régression donne : ventes ≈ 9,2 + 2,8 × pub (en k€). Comment interpréter 2,8 ?", None,
     ["Chaque k€ de publicité supplémentaire est associé, en moyenne, à environ 2,8 k€ de ventes en plus", "Les ventes sans publicité", "La corrélation entre publicité et ventes", "La part de variance expliquée"], [0],
     "La pente est la variation moyenne de y associée à une unité de x en plus. 9,2 est l'ordonnée à l'origine ; r et R² sont d'autres indicateurs."),
    ("single", "En régression linéaire simple, r = −0,6. Que vaut R² ?", None,
     ["−0,36", "0,6", "0,36", "−0,6"], [2],
     "En régression simple, R² = r² = (−0,6)² = 0,36 : environ 36 % de la variance de y est expliquée par la relation linéaire avec x. R² n'est jamais négatif ici."),
    ("single", "Un modèle a été ajusté sur des surfaces de 20 à 90 m². Que penser d'une prédiction pour 400 m² ?", None,
     ["C'est une extrapolation risquée : la relation peut ne plus être linéaire si loin des données", "Elle est aussi fiable que les autres", "Elle est plus fiable car la surface est grande", "Elle est impossible à calculer"], [0],
     "Le calcul est possible, mais rien ne garantit que la relation observée entre 20 et 90 m² se prolonge jusqu'à 400 m². On ne prédit qu'à l'intérieur ou près de la plage observée."),
    ("multiple", "Quelles affirmations sur la méthode des moindres carrés sont exactes ?", None,
     ["Elle minimise la somme des carrés des résidus", "La droite passe par le point moyen (x̄, ȳ)", "La somme des résidus vaut 0", "La pente de x en fonction de y est toujours l'inverse de celle de y en fonction de x"], [0, 1, 2],
     "Les trois premières propriétés sont vraies (voir les calculs du cours). Les deux régressions ne sont inverses l'une de l'autre que si la corrélation est parfaite : leur produit vaut r²."),
    ("true_false", "Dans le mini-projet, le khi-deux n'a pas détecté de lien entre plateforme et abonnement (p ≈ 0,14). On peut donc affirmer que le taux d'abonnement est identique sur toutes les plateformes.", None,
     ["Vrai", "Faux"], [1],
     "Ne pas rejeter H0 ne prouve pas H0. D'ailleurs, les données simulées avaient bien des taux différents : le test, faute d'utilisateurs web en nombre suffisant, a commis une erreur de type II."),
]
