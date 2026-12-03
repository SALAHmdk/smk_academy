"""Machine Learning — modules 3 à 5 (leçons et quiz).

Importé par content/machine_learning.py. Mêmes conventions Markdown :
```python pour les exemples, ```text pour les sorties réelles, ```solution-python pour les corrections.
Chaque bloc est autonome ; l'aléatoire est toujours fixé (random_state, np.random.default_rng(graine)).
"""

# ---------------------------------------------------------------------------
# Module 3 — Les modèles de régression
# ---------------------------------------------------------------------------
M3_L1 = r"""
## L'idée : une droite qui résume un nuage de points

Au module 1, une régression linéaire a prédit le loyer d'un logement à partir de sa surface. Ouvrons maintenant la boîte. Avec une seule variable `x`, le modèle cherche une droite :

`ŷ = a × x + b`

- `ŷ` (« y chapeau ») est la **prédiction** ;
- `a` est la **pente** : de combien la prédiction augmente quand `x` augmente d'une unité ;
- `b` est l'**ordonnée à l'origine** : la prédiction quand `x` vaut 0.

Après `fit`, scikit-learn range la pente dans `coef_` et l'ordonnée à l'origine dans `intercept_`.

```python
import numpy as np
from sklearn.linear_model import LinearRegression

surfaces = np.array([[30], [45], [60], [75], [90]])
loyers = np.array([620, 800, 980, 1150, 1340])

modele = LinearRegression().fit(surfaces, loyers)
print("Pente a :", modele.coef_.round(3))
print("Ordonnée à l'origine b :", round(modele.intercept_, 2))
print("Loyer prédit pour 50 m² :", round(modele.coef_[0] * 50 + modele.intercept_, 2))
```

```text
Pente a : [11.933]
Ordonnée à l'origine b : 262.0
Loyer prédit pour 50 m² : 858.67
```

Chaque mètre carré supplémentaire ajoute environ 11,9 € au loyer prédit. L'ordonnée à l'origine (262 €) n'a pas de sens physique, aucun logement ne mesurant 0 m² : elle sert seulement à placer la droite. Méfiez-vous des prédictions loin des données observées (**extrapolation**) : rien ne garantit que la relation reste linéaire pour un logement de 300 m².

## Les moindres carrés

Comment le modèle choisit-il `a` et `b` ? Pour chaque observation, l'écart entre la valeur réelle et la prédiction s'appelle le **résidu** : `y − ŷ`. La régression linéaire choisit la droite qui rend **la somme des carrés des résidus** la plus petite possible : c'est la méthode des **moindres carrés** (*ordinary least squares*, OLS). Mettre les écarts au carré évite que les erreurs positives et négatives se compensent, et pénalise fortement les grosses erreurs.

Avec une seule variable, la solution a une formule simple : la pente vaut la covariance de `x` et `y` divisée par la variance de `x`, et la droite passe par le point moyen.

```python
import numpy as np

x = np.array([30, 45, 60, 75, 90])
y = np.array([620, 800, 980, 1150, 1340])

a = np.cov(x, y)[0, 1] / np.var(x, ddof=1)
b = y.mean() - a * x.mean()
print(round(a, 3), round(b, 2))

def somme_carres_residus(pente, origine):
    return ((y - (pente * x + origine)) ** 2).sum()

print(round(somme_carres_residus(a, b), 1))
print(round(somme_carres_residus(12, 260), 1))
print(round(somme_carres_residus(11.5, 290), 1))
```

```text
11.933 262.0
70.0
100
512.5
```

On retrouve exactement les valeurs calculées par scikit-learn. Toute autre droite, même proche, donne une somme des carrés des résidus plus grande.

## La régression linéaire multiple

Avec plusieurs variables, le principe est identique : le modèle apprend **un coefficient par variable**, plus l'ordonnée à l'origine.

`ŷ = a₁ × x₁ + a₂ × x₂ + … + aₚ × xₚ + b`

Reprenons le jeu `load_diabetes` : 442 patients, 10 variables (âge, sexe, indice de masse corporelle `bmi`, pression artérielle `bp`, six mesures sanguines `s1` à `s6`) et une cible mesurant la progression de la maladie un an plus tard.

```python
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

X, y = load_diabetes(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

modele = LinearRegression().fit(X_train, y_train)
coefficients = pd.Series(modele.coef_, index=X.columns).round(1)
print(coefficients.sort_values())
print("Ordonnée à l'origine :", round(modele.intercept_, 1))
print("R² test :", round(modele.score(X_test, y_test), 3))
```

```text
s1    -931.5
sex   -242.0
age     37.9
s6      48.7
s3     163.4
s4     275.3
bp     347.7
s2     518.1
bmi    542.4
s5     736.2
dtype: float64
Ordonnée à l'origine : 151.3
R² test : 0.453
```

Un R² de test d'environ 0,45 signifie que le modèle explique près de la moitié de la variance de la cible sur des patients qu'il n'a pas vus. C'est modeste, mais bien meilleur que la référence naïve (R² proche de 0). La leçon suivante détaille les métriques de régression.

## Interpréter les coefficients avec prudence

Il est tentant de lire les coefficients comme l'« importance » des variables. Trois précautions s'imposent.

**1. L'échelle compte.** Un coefficient s'exprime en « unités de cible par unité de variable ». Changer l'unité (des mètres aux centimètres) divise le coefficient par 100 sans rien changer au modèle. Pour comparer des coefficients entre eux, il faut des variables à la même échelle. Dans `load_diabetes`, c'est le cas : scikit-learn a centré chaque colonne et l'a divisée de sorte que la somme de ses carrés vaille 1, d'où des valeurs minuscules et des coefficients de plusieurs centaines.

```python
from sklearn.datasets import load_diabetes

X, y = load_diabetes(return_X_y=True, as_frame=True)
print(X.mean().abs().max() < 1e-10)
print((X ** 2).sum().round(6).unique())
```

```text
True
[1.]
```

**2. Les variables corrélées se partagent l'effet.** `s1` (cholestérol total) et `s2` (LDL) sont fortement corrélées : le modèle peut leur attribuer de grands coefficients de signes opposés qui se compensent. Retirer l'une change fortement le coefficient de l'autre. Les coefficients de `s1` et `s2` ci-dessus en sont un exemple typique.

**3. Corrélation n'est pas causalité.** Un coefficient positif signifie qu'à autres variables égales, la prédiction augmente avec la variable, dans ces données. Il ne prouve pas qu'agir sur cette variable changerait le résultat.

> En pratique : utilisez les coefficients pour comprendre le modèle, pas pour tirer des conclusions causales. Pour mesurer l'importance d'une variable sur la qualité des prédictions, l'importance par permutation (`sklearn.inspection.permutation_importance`) est plus fiable.

## Les hypothèses du modèle

La régression linéaire suppose une relation **linéaire** entre les variables et la cible. Si la vraie relation est courbe, le modèle se trompera de façon systématique, quelle que soit la quantité de données : il **sous-apprend**. Deux remèdes : créer de nouvelles variables (carrés, interactions, logarithmes ; leçon 3) ou utiliser un modèle non linéaire (arbres, module 4). Les valeurs extrêmes, enfin, pèsent lourd dans les moindres carrés : une seule observation aberrante peut faire pivoter la droite.

## À retenir

- La régression linéaire prédit `ŷ = a₁x₁ + … + aₚxₚ + b` ; `coef_` contient les `aᵢ`, `intercept_` contient `b`.
- Les coefficients minimisent la **somme des carrés des résidus** (moindres carrés).
- Une pente se lit « variation de la prédiction pour une unité de plus, à autres variables égales ».
- Coefficients comparables seulement si les variables sont à la même échelle ; variables corrélées et causalité appellent la prudence.
- Une relation non linéaire entraîne un sous-apprentissage : il faut enrichir les variables ou changer de modèle.

## Exercices

### Exercice 1 — Prix et kilométrage

Des voitures d'occasion du même modèle : kilométrages (en milliers de km) 20, 45, 60, 90, 120 et prix (en €) 18 500, 16 200, 15 100, 12 400, 10 300. Entraînez une régression linéaire, affichez la pente et l'ordonnée à l'origine, puis interprétez la pente.

```solution-python
import numpy as np
from sklearn.linear_model import LinearRegression

km = np.array([[20], [45], [60], [90], [120]])
prix = np.array([18500, 16200, 15100, 12400, 10300])
modele = LinearRegression().fit(km, prix)
print(modele.coef_.round(1), round(modele.intercept_, 1))
print(modele.predict([[75]]).round(0))
```

```text
[-82.3] 20015.4
[13841.]
```

La pente vaut environ −82 : chaque millier de kilomètres supplémentaire fait baisser le prix prédit d'environ 82 €. Une voiture de 75 000 km est estimée à environ 13 800 €.

### Exercice 2 — Deux variables

Ajoutez l'âge de la voiture (en années) : 1, 3, 4, 6, 8 pour les mêmes voitures. Entraînez une régression avec les deux variables et affichez les coefficients. Pourquoi la pente du kilométrage change-t-elle ?

```solution-python
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[20, 1], [45, 3], [60, 4], [90, 6], [120, 8]])
prix = np.array([18500, 16200, 15100, 12400, 10300])
modele = LinearRegression().fit(X, prix)
print(modele.coef_.round(1), round(modele.intercept_, 1))
print(round(np.corrcoef(X[:, 0], X[:, 1])[0, 1], 3))
```

```text
[ -20. -900.] 19800.0
0.999
```

Kilométrage et âge sont presque parfaitement corrélés (corrélation proche de 1) : le modèle répartit l'effet entre les deux variables de façon instable. Avec seulement 5 voitures, ces coefficients ne sont pas interprétables ; c'est exactement la précaution n° 2 de la leçon.

### Exercice 3 — Vérifier les moindres carrés

Pour la régression de l'exercice 1, calculez la somme des carrés des résidus du modèle, puis celle de la droite de pente −80 et d'ordonnée à l'origine 19 800. Laquelle est la plus petite ?

```solution-python
import numpy as np
from sklearn.linear_model import LinearRegression

km = np.array([[20], [45], [60], [90], [120]])
prix = np.array([18500, 16200, 15100, 12400, 10300])
modele = LinearRegression().fit(km, prix)
sce_modele = ((prix - modele.predict(km)) ** 2).sum()
sce_autre = ((prix - (-80 * km.ravel() + 19800)) ** 2).sum()
print(round(sce_modele), round(sce_autre))
```

```text
99301 150000
```

La droite des moindres carrés a, par construction, la plus petite somme des carrés des résidus.
"""

M3_L2 = r"""
## Pourquoi plusieurs métriques ?

Un modèle de régression se trompe toujours un peu. Une **métrique** résume ces erreurs en un nombre, mais chaque métrique répond à une question différente : quelle est l'erreur typique ? les grosses erreurs sont-elles fréquentes ? le modèle fait-il mieux qu'une moyenne ? Choisir la métrique, c'est décider de ce qui compte pour le métier.

Partons d'un petit exemple : les vraies valeurs et les prédictions d'un modèle pour 5 logements (en milliers d'euros).

```python
import numpy as np

y_vrai = np.array([200, 250, 180, 320, 400])
y_pred = np.array([210, 240, 200, 300, 330])
residus = y_vrai - y_pred
print("Résidus :", residus)
```

```text
Résidus : [-10  10 -20  20  70]
```

## MAE : l'erreur absolue moyenne

La **MAE** (*Mean Absolute Error*) est la moyenne des valeurs absolues des résidus. Elle s'exprime dans l'**unité de la cible** et se lit directement : « en moyenne, le modèle se trompe de tant ».

## MSE et RMSE : pénaliser les grosses erreurs

La **MSE** (*Mean Squared Error*) est la moyenne des carrés des résidus ; c'est la quantité que minimise la régression linéaire. Son unité est le carré de celle de la cible (des « milliers d'euros au carré »), ce qui la rend peu lisible. On lui préfère la **RMSE** (*Root Mean Squared Error*), sa racine carrée, qui revient à l'unité de la cible.

Comme les erreurs sont mises au carré, une grosse erreur pèse beaucoup plus lourd que plusieurs petites : la RMSE est toujours supérieure ou égale à la MAE, et l'écart entre les deux grandit quand quelques erreurs sont très importantes.

## R² : comparer à la moyenne

Le **R²** (coefficient de détermination) compare l'erreur du modèle à celle d'un modèle naïf qui prédirait toujours la moyenne des vraies valeurs :

`R² = 1 − (somme des carrés des résidus) / (somme des carrés des écarts à la moyenne)`

- R² = 1 : prédictions parfaites ;
- R² = 0 : pas mieux que la moyenne ;
- R² < 0 : **pire** que la moyenne (c'est possible sur un ensemble de test).

Le R² n'a pas d'unité, ce qui permet de comparer des problèmes différents, mais il ne dit pas si l'erreur est acceptable pour le métier : un R² de 0,9 peut cacher une erreur de 50 000 € sur des biens de grande valeur.

## Calculer à la main puis avec scikit-learn

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, root_mean_squared_error, r2_score

y_vrai = np.array([200, 250, 180, 320, 400])
y_pred = np.array([210, 240, 200, 300, 330])
residus = y_vrai - y_pred

mae = np.abs(residus).mean()
mse = (residus ** 2).mean()
rmse = np.sqrt(mse)
r2 = 1 - (residus ** 2).sum() / ((y_vrai - y_vrai.mean()) ** 2).sum()
print("À la main      :", mae, mse, round(rmse, 2), round(r2, 4))

print("scikit-learn   :", mean_absolute_error(y_vrai, y_pred), mean_squared_error(y_vrai, y_pred),
      round(root_mean_squared_error(y_vrai, y_pred), 2), round(r2_score(y_vrai, y_pred), 4))
```

```text
À la main      : 26.0 1180.0 34.35 0.8201
scikit-learn   : 26.0 1180.0 34.35 0.8201
```

La RMSE (environ 34) est nettement plus grande que la MAE (26) : une erreur de 70 sur le logement le plus cher domine le calcul. Notez l'ordre des arguments : **vraies valeurs d'abord**, prédictions ensuite. Pour la MAE et la RMSE, inverser ne change rien, mais pour le R² le résultat serait faux.

| Métrique | Unité | Sensible aux grosses erreurs | Lecture |
|---|---|---|---|
| MAE | celle de la cible | peu | erreur typique |
| RMSE | celle de la cible | **beaucoup** | erreur typique, grosses erreurs pénalisées |
| MSE | unité au carré | beaucoup | surtout utile pour l'optimisation |
| R² | sans unité | beaucoup | part de la variance expliquée, comparaison à la moyenne |

## Évaluer un vrai modèle face à sa référence

Sur `load_diabetes`, comparons la régression linéaire au `DummyRegressor`, qui prédit toujours la moyenne de l'entraînement.

```python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

for nom, modele in [("Référence", DummyRegressor()), ("Régression", LinearRegression())]:
    pred = modele.fit(X_train, y_train).predict(X_test)
    print(f"{nom:<11} MAE={mean_absolute_error(y_test, pred):6.2f}  "
          f"RMSE={root_mean_squared_error(y_test, pred):6.2f}  R²={r2_score(y_test, pred):6.3f}")
print("Écart-type de la cible (test) :", round(y_test.std(), 2))
```

```text
Référence   MAE= 64.01  RMSE= 73.22  R²=-0.012
Régression  MAE= 42.79  RMSE= 53.85  R²= 0.453
Écart-type de la cible (test) : 72.79
```

La régression réduit l'erreur absolue moyenne d'environ 64 à 43 points. La RMSE de la référence est proche de l'écart-type de la cible : c'est logique, puisqu'elle prédit (presque) la moyenne. Ces chiffres ne valent que pour cette séparation ; au module 5, la validation croisée donnera une estimation plus stable.

## Examiner les résidus

Une métrique résume ; les **résidus** expliquent. On regarde notamment leur moyenne (proche de 0 si le modèle n'est pas biaisé), les plus grosses erreurs, et si les erreurs dépendent du niveau de la prédiction.

```python
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pred = LinearRegression().fit(X_train, y_train).predict(X_test)
residus = y_test - pred

print("Moyenne des résidus :", round(residus.mean(), 2))
pires = np.argsort(np.abs(residus))[-3:]
for i in pires:
    print(f"réel {y_test[i]:5.0f}   prédit {pred[i]:6.1f}   résidu {residus[i]:7.1f}")
bas, haut = pred < np.median(pred), pred >= np.median(pred)
print("MAE prédictions basses :", round(np.abs(residus[bas]).mean(), 1))
print("MAE prédictions hautes :", round(np.abs(residus[haut]).mean(), 1))
```

```text
Moyenne des résidus : 3.91
réel    70   prédit  179.5   résidu  -109.5
réel   200   prédit   71.7   résidu   128.3
réel    52   prédit  206.5   résidu  -154.5
MAE prédictions basses : 34.1
MAE prédictions hautes : 51.3
```

Les trois plus grosses erreurs dépassent 100 points, dans les deux sens : le modèle surestime fortement deux patients et en sous-estime un autre. La moyenne des résidus (environ 4) reste faible devant l'erreur typique (plus de 50) : pas de biais notable. L'erreur moyenne est aussi plus grande pour les prédictions hautes : le modèle est moins fiable pour les cas les plus graves. C'est le genre d'information qu'un seul chiffre de R² masque. En pratique, on trace les résidus en fonction des prédictions avec matplotlib : un nuage sans structure est bon signe, une courbe ou un entonnoir signalent un problème.

## Une précision sur la convention de signe

Dans les outils de validation croisée de scikit-learn, une métrique est toujours **maximisée**. Les erreurs sont donc fournies avec un signe moins : `scoring="neg_mean_absolute_error"` ou `"neg_root_mean_squared_error"`. Il suffit de reprendre l'opposé.

```python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LinearRegression

X, y = load_diabetes(return_X_y=True)
scores = cross_val_score(LinearRegression(), X, y, cv=5, scoring="neg_root_mean_squared_error")
print(scores.round(1))
print("RMSE moyenne :", round(-scores.mean(), 1))
```

```text
[-52.7 -55.  -56.9 -54.9 -53.9]
RMSE moyenne : 54.7
```

## À retenir

- **MAE** : erreur moyenne en valeur absolue, dans l'unité de la cible, facile à expliquer.
- **RMSE** : racine de la moyenne des carrés, dans l'unité de la cible, pénalise les grosses erreurs ; toujours ≥ MAE.
- **R²** : 1 = parfait, 0 = comme la moyenne, négatif = pire que la moyenne.
- Comparez toujours à un `DummyRegressor` et examinez les **résidus**, pas seulement un chiffre.
- Ordre des arguments : `metrique(y_vrai, y_pred)` ; en validation croisée, les erreurs sont négatives (`neg_...`).

## Exercices

### Exercice 1 — Deux modèles, deux profils d'erreur

Pour les vraies valeurs `[10, 20, 30, 40]`, le modèle A prédit `[12, 18, 33, 37]` et le modèle B `[10, 20, 30, 50]`. Calculez la MAE et la RMSE de chacun. Lequel préférer ?

```solution-python
import numpy as np
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

y = np.array([10, 20, 30, 40])
for nom, pred in [("A", [12, 18, 33, 37]), ("B", [10, 20, 30, 50])]:
    print(nom, mean_absolute_error(y, pred), round(root_mean_squared_error(y, pred), 3))
```

```text
A 2.5 2.55
B 2.5 5.0
```

Les deux modèles ont la même MAE (2,5), mais B concentre son erreur sur une seule prédiction très fausse, ce que révèle sa RMSE plus élevée. Si une grosse erreur coûte cher (stock, budget), préférez A ; si seule l'erreur moyenne compte, ils se valent.

### Exercice 2 — Un R² négatif

Calculez le R² de prédictions constantes égales à 100 pour les vraies valeurs `[10, 20, 30, 40]`. Expliquez le résultat.

```solution-python
from sklearn.metrics import r2_score

print(r2_score([10, 20, 30, 40], [100, 100, 100, 100]))
```

```text
-45.0
```

Prédire toujours 100 est bien pire que prédire la moyenne (25) : le R² est fortement négatif. Un R² négatif sur un ensemble de test signale un modèle inutilisable.

### Exercice 3 — Évaluer le pipeline des logements

Reprenez le pipeline du module 2 sur les logements (graine 0, 200 logements) et affichez sa MAE et sa RMSE sur le test, arrondies à 1 décimale, ainsi que celles d'un `DummyRegressor`.

```solution-python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

rng = np.random.default_rng(0)
n = 200
df = pd.DataFrame({
    "surface": rng.uniform(20, 120, n).round(),
    "pieces": rng.integers(1, 6, n),
    "quartier": rng.choice(["centre", "gare", "periph"], n),
})
bonus = df["quartier"].map({"centre": 60, "gare": 30, "periph": 0})
df["prix"] = (2.5 * df["surface"] + 8 * df["pieces"] + bonus + rng.normal(0, 15, n)).round(1)
df.loc[rng.choice(n, 12, replace=False), "surface"] = np.nan

X, y = df.drop(columns="prix"), df["prix"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
preparation = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ["surface", "pieces"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["quartier"]),
])
for nom, regresseur in [("Référence", DummyRegressor()), ("Régression", LinearRegression())]:
    modele = make_pipeline(preparation, regresseur).fit(X_train, y_train)
    pred = modele.predict(X_test)
    print(nom, round(mean_absolute_error(y_test, pred), 1), round(root_mean_squared_error(y_test, pred), 1))
```

```text
Référence 65.0 77.1
Régression 19.3 26.9
```

Le pipeline divise l'erreur par plus de trois par rapport à la référence. L'erreur restante vient en partie du bruit ajouté aux prix (écart-type 15) et en partie des surfaces imputées, pour lesquelles le modèle ne dispose que de la médiane.
"""

M3_L3 = r"""
## Quand la relation n'est pas une droite

La régression linéaire ne sait tracer que des droites (ou des plans). Pourtant, on peut lui faire apprendre des courbes grâce à une astuce : créer de **nouvelles variables** à partir des anciennes. Si l'on ajoute `x²` comme variable, le modèle `ŷ = a₁x + a₂x² + b` reste linéaire **dans ses coefficients**, mais décrit une parabole en `x`. C'est la **régression polynomiale**.

`PolynomialFeatures(degree=d)` génère toutes les puissances (et, avec plusieurs variables, tous les produits) jusqu'au degré `d`.

```python
import numpy as np
from sklearn.preprocessing import PolynomialFeatures

X = np.array([[2], [3]])
poly = PolynomialFeatures(degree=3)
print(poly.fit_transform(X))
print(poly.get_feature_names_out())

X2 = np.array([[2, 5]])
poly2 = PolynomialFeatures(degree=2, include_bias=False)
print(poly2.fit_transform(X2), poly2.get_feature_names_out())
```

```text
[[ 1.  2.  4.  8.]
 [ 1.  3.  9. 27.]]
['1' 'x0' 'x0^2' 'x0^3']
[[ 2.  5.  4. 10. 25.]] ['x0' 'x1' 'x0^2' 'x0 x1' 'x1^2']
```

La colonne de 1 (le « biais ») est inutile avec `LinearRegression`, qui a déjà son ordonnée à l'origine : `include_bias=False` la supprime. Avec deux variables au degré 2, on obtient aussi le produit `x0 x1`, appelé **interaction**.

## Sous-apprentissage et surapprentissage

Plus le degré augmente, plus le modèle est **flexible**. Est-ce toujours mieux ? Prenons 30 points générés à partir d'une courbe sinusoïdale plus un bruit aléatoire, moitié en entraînement, moitié en test, et comparons quatre degrés.

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error

rng = np.random.default_rng(1)
x = rng.uniform(-1, 1, 30).reshape(-1, 1)
y = np.sin(3 * x[:, 0]) + rng.normal(0, 0.2, 30)
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

print("degré   RMSE entraînement   RMSE test")
for degre in [1, 3, 6, 12]:
    modele = make_pipeline(PolynomialFeatures(degre), LinearRegression()).fit(x_train, y_train)
    rmse_train = root_mean_squared_error(y_train, modele.predict(x_train))
    rmse_test = root_mean_squared_error(y_test, modele.predict(x_test))
    print(f"{degre:>5}   {rmse_train:>18.3f}   {rmse_test:>9.3f}")
```

```text
degré   RMSE entraînement   RMSE test
    1                0.496       0.337
    3                0.175       0.193
    6                0.164       0.168
   12                0.097      20.401
```

Ce tableau est le cœur de toute la formation :

| Degré | Entraînement | Test | Diagnostic |
|---|---|---|---|
| 1 | erreur forte | erreur forte | **sous-apprentissage** : une droite ne peut pas suivre la courbe |
| 3 et 6 | erreur faible | erreur faible | bon compromis : le modèle capte la forme sans le bruit |
| 12 | erreur la plus faible | erreur **énorme** | **surapprentissage** : le polynôme passe au plus près de chaque point bruité et oscille violemment entre eux |

L'erreur d'entraînement **diminue toujours** quand la flexibilité augmente : elle ne permet donc pas de choisir le degré. Seule une évaluation sur des données non vues révèle le surapprentissage. Avec seulement 15 points d'entraînement, un polynôme de degré 12 a presque autant de coefficients que de points : il peut les « apprendre par cœur ».

> Le surapprentissage n'est pas un défaut du modèle mais un **déséquilibre** entre sa flexibilité et la quantité de données. Remèdes : un modèle plus simple, plus de données, ou la **régularisation**.

## La régularisation : Ridge

Un polynôme qui oscille violemment a des coefficients très grands. La **régularisation** ajoute à l'erreur minimisée une pénalité sur la taille des coefficients. La régression **Ridge** pénalise la somme de leurs carrés, avec une force réglée par l'hyperparamètre `alpha` :

- `alpha` proche de 0 : on retrouve la régression linéaire ordinaire ;
- `alpha` grand : les coefficients sont fortement rapetissés, le modèle devient plus simple, jusqu'au sous-apprentissage.

Comme la pénalité porte sur la taille des coefficients, elle dépend de l'échelle des variables : on place toujours un `StandardScaler` avant `Ridge`.

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import root_mean_squared_error

rng = np.random.default_rng(1)
x = rng.uniform(-1, 1, 30).reshape(-1, 1)
y = np.sin(3 * x[:, 0]) + rng.normal(0, 0.2, 30)
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

print(" alpha   RMSE entraînement   RMSE test   plus grand |coef|")
for alpha in [0.001, 0.1, 1, 10]:
    modele = make_pipeline(PolynomialFeatures(12), StandardScaler(), Ridge(alpha=alpha))
    modele.fit(x_train, y_train)
    rmse_train = root_mean_squared_error(y_train, modele.predict(x_train))
    rmse_test = root_mean_squared_error(y_test, modele.predict(x_test))
    coef_max = np.abs(modele[-1].coef_).max()
    print(f"{alpha:>6}   {rmse_train:>18.3f}   {rmse_test:>9.3f}   {coef_max:>17.2f}")
```

```text
 alpha   RMSE entraînement   RMSE test   plus grand |coef|
 0.001                0.139       0.321                2.28
   0.1                0.170       0.214                1.29
     1                0.224       0.218                0.95
    10                0.507       0.393                0.37
```

Avec le même polynôme de degré 12, la régularisation ramène l'erreur de test d'une valeur catastrophique à environ 0,21 pour `alpha = 0.1`. Quand `alpha` grandit, les coefficients rétrécissent ; trop grand, le modèle redevient trop rigide et l'erreur remonte. `alpha` est un hyperparamètre : il se choisit par validation croisée (module 5), pas sur le test comme dans ce tableau pédagogique. `modele[-1]` désigne la dernière étape du pipeline.

## Lasso : une régularisation qui sélectionne

La régression **Lasso** pénalise la somme des **valeurs absolues** des coefficients. Effet remarquable : elle met certains coefficients **exactement à zéro**, ce qui revient à éliminer des variables.

```python
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Lasso

X, y = load_diabetes(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

for alpha in [0.01, 0.1, 1]:
    lasso = Lasso(alpha=alpha).fit(X_train, y_train)
    gardees = X.columns[lasso.coef_ != 0].tolist()
    print(f"alpha={alpha}: {len(gardees)} variables, R² test={lasso.score(X_test, y_test):.3f}")
    print("  ", gardees)
```

```text
alpha=0.01: 10 variables, R² test=0.457
   ['age', 'sex', 'bmi', 'bp', 's1', 's2', 's3', 's4', 's5', 's6']
alpha=0.1: 7 variables, R² test=0.472
   ['sex', 'bmi', 'bp', 's1', 's3', 's5', 's6']
alpha=1: 3 variables, R² test=0.358
   ['bmi', 'bp', 's5']
```

Avec `alpha = 1`, le Lasso ne garde que trois variables, dont l'indice de masse corporelle (`bmi`) et la pression artérielle (`bp`), au prix d'un R² plus faible. Les variables de `load_diabetes` sont déjà à la même échelle ; sur vos données, placez un `StandardScaler` avant `Lasso`.

| Modèle | Pénalité | Effet sur les coefficients | Usage |
|---|---|---|---|
| `LinearRegression` | aucune | aucun | peu de variables, beaucoup de données |
| `Ridge` | somme des carrés | rapetisse tous les coefficients | variables nombreuses ou corrélées |
| `Lasso` | somme des valeurs absolues | en annule certains | sélection de variables, modèle plus lisible |
| `ElasticNet` | mélange des deux | intermédiaire | variables nombreuses et corrélées |

## À retenir

- `PolynomialFeatures` crée puissances et interactions : la régression reste linéaire dans ses coefficients mais suit des courbes.
- Trop simple → **sous-apprentissage** (erreurs fortes partout) ; trop flexible → **surapprentissage** (erreur d'entraînement faible, erreur de test forte).
- L'erreur d'entraînement baisse toujours avec la flexibilité : seule une évaluation sur données non vues permet de choisir.
- **Ridge** rapetisse les coefficients, **Lasso** en annule ; `alpha` règle la force de la pénalité.
- Toujours `StandardScaler` avant un modèle régularisé ; `alpha` se choisit par validation croisée.

## Exercices

### Exercice 1 — Compter les variables polynomiales

Combien de colonnes `PolynomialFeatures(degree=2, include_bias=False)` produit-il pour 3 variables ? Vérifiez et affichez leurs noms.

```solution-python
import numpy as np
from sklearn.preprocessing import PolynomialFeatures

poly = PolynomialFeatures(degree=2, include_bias=False).fit(np.zeros((1, 3)))
print(poly.n_output_features_)
print(poly.get_feature_names_out(["a", "b", "c"]))
```

```text
9
['a' 'b' 'c' 'a^2' 'a b' 'a c' 'b^2' 'b c' 'c^2']
```

3 variables d'origine, 3 carrés et 3 interactions : 9 colonnes. Le nombre de colonnes explose avec le degré et le nombre de variables, ce qui augmente le risque de surapprentissage.

### Exercice 2 — Ridge sur load_diabetes

Comparez sur `load_diabetes` (20 % de test, `random_state=42`) le R² de test d'une `LinearRegression` et de pipelines `StandardScaler` + `Ridge` pour `alpha` valant 1, 10, 100 et 1 000.

```solution-python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Linéaire", round(LinearRegression().fit(X_train, y_train).score(X_test, y_test), 3))
for alpha in [1, 10, 100, 1000]:
    modele = make_pipeline(StandardScaler(), Ridge(alpha=alpha)).fit(X_train, y_train)
    print("Ridge", alpha, round(modele.score(X_test, y_test), 3))
```

```text
Linéaire 0.453
Ridge 1 0.454
Ridge 10 0.457
Ridge 100 0.461
Ridge 1000 0.349
```

Avec 10 variables et plus de 350 patients d'entraînement, la régression ordinaire surapprend peu : jusqu'à `alpha = 100`, la régularisation change à peine le score (il progresse très légèrement), alors qu'avec `alpha = 1000` elle devient trop forte et le R² chute. Ridge est surtout utile quand les variables sont nombreuses par rapport aux observations, ou fortement corrélées.

### Exercice 3 — Diagnostiquer

Pour chaque situation, dites s'il s'agit de sous-apprentissage ou de surapprentissage, et proposez un remède : (a) R² entraînement 0,99, R² test 0,41 ; (b) R² entraînement 0,32, R² test 0,30 ; (c) RMSE entraînement 2,1, RMSE test 2,3.

```solution-text
(a) Surapprentissage : excellent sur l'entraînement, mauvais sur le test.
    Remèdes : modèle plus simple (degré plus faible), régularisation (augmenter alpha),
    plus de données.
(b) Sous-apprentissage : les deux scores sont faibles et proches. Remèdes : modèle plus
    flexible (ajouter des variables, des termes polynomiaux, un modèle non linéaire),
    diminuer la régularisation.
(c) Situation saine si une erreur d'environ 2 est acceptable pour le métier : l'écart
    entre entraînement et test est faible. Il faut quand même comparer à une référence.
```
"""

QUIZ_M3 = [
    ("single", "Une régression linéaire donne coef_ = [12.0] et intercept_ = 250. Que prédit-elle pour x = 40 ?", None,
     ["480", "730", "262", "10 000"], [1],
     "La prédiction vaut a × x + b = 12 × 40 + 250 = 480 + 250 = 730."),
    ("single", "Quelle quantité la régression linéaire ordinaire minimise-t-elle ?", None,
     ["La somme des valeurs absolues des résidus", "La somme des carrés des résidus", "Le nombre de prédictions fausses", "La somme des coefficients"], [1],
     "La méthode des moindres carrés choisit les coefficients qui minimisent la somme des carrés des résidus. La somme des valeurs absolues correspond à un autre critère, et le nombre d'erreurs n'a pas de sens pour une cible continue."),
    ("true_false", "Dans une régression multiple, le plus grand coefficient désigne toujours la variable la plus importante.", None,
     ["Vrai", "Faux"], [1],
     "Un coefficient dépend de l'unité de la variable et des corrélations avec les autres variables. On ne peut comparer des coefficients que pour des variables à la même échelle, et encore avec prudence."),
    ("single", "Pour les vraies valeurs [10, 20, 30] et les prédictions [12, 20, 25], que vaut la MAE ?", None,
     ["7/3 ≈ 2,33", "29/3 ≈ 9,67", "3,11", "2"], [0],
     "Les erreurs absolues valent 2, 0 et 5 ; leur moyenne est 7 / 3 ≈ 2,33. 29/3 est la MSE ((4 + 0 + 25) / 3) et 3,11 sa racine, la RMSE."),
    ("multiple", "Quelles affirmations sur la RMSE sont exactes ?", None,
     ["Elle s'exprime dans l'unité de la cible", "Elle est toujours supérieure ou égale à la MAE",
      "Elle pénalise davantage les grosses erreurs que la MAE", "Elle est toujours comprise entre 0 et 1"], [0, 1, 2],
     "La RMSE est la racine de la moyenne des carrés des erreurs : elle revient à l'unité de la cible, vaut au moins la MAE et donne plus de poids aux grosses erreurs. Elle n'est pas bornée par 1 : c'est le R² qui vaut au plus 1."),
    ("single", "Un modèle obtient R² = −0,3 sur l'ensemble de test. Qu'en concluez-vous ?", None,
     ["C'est impossible, le R² est toujours positif", "Le modèle explique 30 % de la variance",
      "Le modèle fait pire que la prédiction constante de la moyenne", "Le modèle est parfait"], [2],
     "Un R² négatif signifie que la somme des carrés des résidus dépasse celle obtenue en prédisant la moyenne. C'est possible sur des données non vues et signale un modèle inutilisable."),
    ("single", "Pourquoi cross_val_score renvoie-t-il des valeurs négatives avec scoring=\"neg_mean_absolute_error\" ?", None,
     ["Parce que le modèle surapprend", "Parce que scikit-learn maximise toujours le score : une erreur est donc donnée avec un signe moins",
      "Parce que les résidus sont négatifs", "Parce que la MAE est mal calculée"], [1],
     "Les outils de validation et de recherche d'hyperparamètres maximisent le score. Pour qu'une erreur plus petite soit « meilleure », elle est renvoyée avec un signe moins ; il suffit de prendre l'opposé."),
    ("single", "Un polynôme de degré 12 obtient une RMSE de 0,10 sur l'entraînement et de 20 sur le test. De quoi s'agit-il ?", None,
     ["Sous-apprentissage", "Surapprentissage", "Fuite de données", "Bon compromis"], [1],
     "Une erreur d'entraînement très faible associée à une erreur de test énorme est la signature du surapprentissage : le modèle a appris le bruit de ses quelques points d'entraînement."),
    ("multiple", "Quelles affirmations sur Ridge et Lasso sont exactes ?", None,
     ["Augmenter alpha renforce la régularisation", "Lasso peut mettre des coefficients exactement à zéro",
      "Il faut mettre les variables à la même échelle avant de les utiliser", "On choisit alpha en maximisant le score sur le test"], [0, 1, 2],
     "alpha règle la force de la pénalité ; la pénalité en valeur absolue du Lasso annule certains coefficients ; la pénalité dépend de l'échelle des variables, d'où le StandardScaler. alpha se choisit par validation croisée, jamais sur le test."),
    ("single", "Combien de colonnes produit PolynomialFeatures(degree=2, include_bias=False) pour 2 variables x0 et x1 ?", None,
     ["2", "3", "5", "6"], [2],
     "On obtient x0, x1, x0², x0·x1 et x1², soit 5 colonnes. Avec include_bias=True, une colonne de 1 s'ajouterait (6 colonnes)."),
]

# ---------------------------------------------------------------------------
# Module 4 — Classification et arbres de décision
# ---------------------------------------------------------------------------
M4_L1 = r"""
## De la régression à la classification

En classification, la cible est une catégorie : « maligne » ou « bénigne », « résilie » ou « reste ». On pourrait coder les classes 0 et 1 et utiliser une régression linéaire, mais ses prédictions ne seraient pas limitées à l'intervalle [0, 1] et n'auraient pas de sens de probabilité. La **régression logistique**, malgré son nom, est un modèle de **classification** qui résout ce problème.

## La fonction sigmoïde

La régression logistique calcule d'abord, comme une régression linéaire, un **score** `z = a₁x₁ + … + aₚxₚ + b`, puis le transforme en probabilité avec la fonction **sigmoïde** (ou logistique) :

`σ(z) = 1 / (1 + e^(−z))`

```python
import numpy as np

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

z = np.array([-6, -2, -1, 0, 1, 2, 6])
print(sigmoide(z).round(3))
```

```text
[0.002 0.119 0.269 0.5   0.731 0.881 0.998]
```

La sigmoïde écrase n'importe quel nombre dans l'intervalle ]0, 1[ : un score très négatif donne une probabilité proche de 0, un score nul donne exactement 0,5, un score très positif une probabilité proche de 1. Le modèle prédit la classe 1 quand la probabilité dépasse le **seuil** de 0,5, c'est-à-dire quand le score `z` est positif.

Les coefficients sont appris en maximisant la vraisemblance des données (on minimise une erreur appelée **perte logistique**, *log loss*), et non par les moindres carrés.

## Un premier classifieur : les tumeurs du sein

Le jeu `load_breast_cancer` décrit 569 tumeurs par 30 mesures calculées sur des images de cellules. La cible vaut **0 pour une tumeur maligne** et **1 pour une tumeur bénigne** : attention, la classe 1 n'est pas ici la classe « à détecter ».

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

donnees = load_breast_cancer()
X, y = donnees.data, donnees.target
print(X.shape, donnees.target_names, np.bincount(y))

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression())
modele.fit(X_train, y_train)
print("Exactitude test :", round(modele.score(X_test, y_test), 3))
```

```text
(569, 30) ['malignant' 'benign'] [212 357]
Exactitude test : 0.986
```

La mise à l'échelle est recommandée pour la régression logistique : sa régularisation dépend de l'échelle des variables (comme Ridge), et l'algorithme d'optimisation converge plus facilement sur des variables standardisées. Sans elle, scikit-learn affiche souvent un avertissement de non-convergence (`ConvergenceWarning`) sur ce jeu.

## Probabilités et seuil de décision

`predict` renvoie la classe ; `predict_proba` renvoie une probabilité par classe, dans l'ordre de `classes_`.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)

print(modele.classes_)
print(modele.predict_proba(X_test[:4]).round(3))
print(modele.predict(X_test[:4]))
print(y_test[:4])
```

```text
[0 1]
[[0.031 0.969]
 [1.    0.   ]
 [0.441 0.559]
 [0.061 0.939]]
[1 0 1 1]
[1 0 1 1]
```

Chaque ligne de `predict_proba` somme à 1. La troisième tumeur est un cas incertain : la probabilité de la classe 1 (bénigne) est à peine supérieure à 0,5. Dans un contexte médical, on préférerait signaler ce cas pour un examen complémentaire plutôt que de le classer automatiquement.

Le seuil de 0,5 n'est qu'une convention. Si rater une tumeur maligne est beaucoup plus grave que déclencher un examen inutile, on peut exiger une probabilité « bénigne » très élevée avant de conclure à une tumeur bénigne :

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
proba_benigne = modele.predict_proba(X_test)[:, 1]

for seuil in [0.5, 0.9]:
    pred = (proba_benigne >= seuil).astype(int)
    malignes_ratees = ((pred == 1) & (y_test == 0)).sum()
    benignes_alertees = ((pred == 0) & (y_test == 1)).sum()
    print(f"seuil {seuil} : malignes classées bénignes = {malignes_ratees}, bénignes signalées à tort = {benignes_alertees}")
```

```text
seuil 0.5 : malignes classées bénignes = 1, bénignes signalées à tort = 1
seuil 0.9 : malignes classées bénignes = 0, bénignes signalées à tort = 11
```

Relever le seuil supprime ici la tumeur maligne manquée, au prix de dix fausses alertes de plus. Le choix du seuil est une **décision métier**, qui se prend sur des données de validation et non sur le test (module 5). La leçon suivante formalise ces compromis avec la précision et le rappel.

## Lire les coefficients

Comme en régression linéaire, chaque variable reçoit un coefficient (`coef_`). Un coefficient positif augmente le score `z`, donc la probabilité de la classe 1. Les variables étant standardisées, on peut comparer l'ordre de grandeur des coefficients, avec les précautions déjà vues (variables corrélées, pas de causalité).

```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

donnees = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    donnees.data, donnees.target, test_size=0.25, random_state=42, stratify=donnees.target
)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
coefs = pd.Series(modele[-1].coef_[0], index=donnees.feature_names)
print(coefs.sort_values().head(4).round(2))
```

```text
worst texture          -1.25
radius error           -1.07
worst symmetry         -0.96
worst concave points   -0.94
dtype: float64
```

Les coefficients les plus négatifs poussent vers la classe 0 (maligne) : des valeurs élevées de ces mesures rendent le modèle plus enclin à prédire une tumeur maligne.

## La régularisation : l'hyperparamètre C

La `LogisticRegression` de scikit-learn est **régularisée par défaut**, avec une pénalité de type Ridge. Sa force est réglée par `C`, qui est l'**inverse** de la force de régularisation : un `C` petit régularise fortement (modèle simple), un `C` grand régularise peu (modèle flexible). La valeur par défaut est `C=1.0`.

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
for C in [0.001, 0.01, 1, 100]:
    modele = make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000)).fit(X_train, y_train)
    norme = np.abs(modele[-1].coef_).sum()
    print(f"C={C:<6} entraînement={modele.score(X_train, y_train):.3f}  test={modele.score(X_test, y_test):.3f}  somme |coef|={norme:.1f}")
```

```text
C=0.001  entraînement=0.892  test=0.916  somme |coef|=1.4
C=0.01   entraînement=0.958  test=0.937  somme |coef|=3.9
C=1      entraînement=0.988  test=0.986  somme |coef|=16.8
C=100    entraînement=0.998  test=0.944  somme |coef|=114.1
```

Quand `C` augmente, les coefficients grandissent et le score d'entraînement monte. Avec un `C` très petit, le modèle est trop contraint (sous-apprentissage) ; avec `C = 100`, le score de test recule alors que celui d'entraînement approche 1 : le modèle commence à surapprendre. `max_iter` augmente le nombre d'itérations autorisées à l'optimiseur, utile quand la régularisation est faible.

## Plus de deux classes

La régression logistique gère directement les problèmes à plusieurs classes : elle calcule un score par classe et les transforme en probabilités qui somment à 1.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
print(modele[-1].coef_.shape)
print(modele.predict_proba(X_test[:2]).round(3))
print(round(modele.score(X_test, y_test), 3))
```

```text
(3, 4)
[[0.985 0.015 0.   ]
 [0.034 0.621 0.345]]
0.921
```

`coef_` contient maintenant une ligne de 4 coefficients par classe.

## À retenir

- La régression logistique est un modèle de **classification** : score linéaire puis **sigmoïde** → probabilité.
- `predict_proba` donne les probabilités (colonnes dans l'ordre de `classes_`), `predict` applique le seuil de 0,5.
- Le seuil est un choix métier : le relever ou l'abaisser déplace le compromis entre types d'erreurs.
- `C` est l'**inverse** de la force de régularisation (défaut 1.0) ; standardisez les variables.
- Vérifiez toujours quelle classe vaut 1 : dans `load_breast_cancer`, 0 = maligne.

## Exercices

### Exercice 1 — Calculer une probabilité

Un modèle logistique à une variable a pour coefficient 0,8 et pour ordonnée à l'origine −4. Quelle probabilité de la classe 1 donne-t-il pour x = 3, x = 5 et x = 8 ? À partir de quelle valeur de x prédit-il la classe 1 ?

```solution-python
import numpy as np

for x in [3, 5, 8]:
    z = 0.8 * x - 4
    print(x, round(1 / (1 + np.exp(-z)), 3))
```

```text
3 0.168
5 0.5
8 0.917
```

La probabilité vaut 0,5 quand le score est nul : 0,8 × x − 4 = 0, soit x = 5. Au-delà de 5, le modèle prédit la classe 1.

### Exercice 2 — Repérer les cas incertains

Avec le modèle des tumeurs de la leçon, comptez les tumeurs du test dont la probabilité de la classe 1 est comprise entre 0,2 et 0,8, et l'exactitude du modèle sur les autres.

```solution-python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
proba = modele.predict_proba(X_test)[:, 1]
incertains = (proba > 0.2) & (proba < 0.8)
print("Cas incertains :", incertains.sum(), "sur", len(y_test))
pred = modele.predict(X_test)
print("Exactitude sur les cas sûrs :", round((pred[~incertains] == y_test[~incertains]).mean(), 3))
```

```text
Cas incertains : 9 sur 143
Exactitude sur les cas sûrs : 0.993
```

Une poignée de cas seulement est incertaine. Les orienter vers un expert humain et laisser le modèle traiter les autres est une stratégie courante.

### Exercice 3 — Effet de C sur Iris

Sur Iris (25 % de test, stratifié, `random_state=42`), comparez l'exactitude d'entraînement et de test d'un pipeline `StandardScaler` + `LogisticRegression` pour `C` valant 0,01, 1 et 100.

```solution-python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
for C in [0.01, 1, 100]:
    modele = make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000)).fit(X_train, y_train)
    print(C, round(modele.score(X_train, y_train), 3), round(modele.score(X_test, y_test), 3))
```

```text
0.01 0.893 0.842
1 0.964 0.921
100 0.982 0.921
```

Avec `C = 0.01`, la régularisation est si forte que le modèle sous-apprend : les deux scores baissent. Les autres valeurs donnent de bons résultats sur ce jeu facile.
"""

M4_L2 = r"""
## L'exactitude peut mentir

Imaginons un service de détection de fraude : sur 2 000 transactions, environ 5 % sont frauduleuses. Nous simulons ces données avec `make_classification`, qui fabrique un problème de classification artificiel aux proportions choisies. La classe 1 (fraude) est la classe **positive**, celle que l'on cherche à détecter.

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier

X, y = make_classification(n_samples=2000, n_features=10, weights=[0.95], random_state=42)
print(np.bincount(y))
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

reference = DummyClassifier().fit(X_train, y_train)
print("Exactitude de la référence :", reference.score(X_test, y_test))
print("Fraudes détectées :", (reference.predict(X_test)[y_test == 1] == 1).sum(), "sur", (y_test == 1).sum())
```

```text
[1894  106]
Exactitude de la référence : 0.948
Fraudes détectées : 0 sur 26
```

Près de 95 % d'exactitude sans détecter une seule fraude ! Quand les classes sont **déséquilibrées**, l'exactitude est trompeuse. Il faut regarder les erreurs **par type**.

## La matrice de confusion

Pour un problème binaire, chaque prédiction tombe dans l'une de quatre cases :

| | Prédit négatif (0) | Prédit positif (1) |
|---|---|---|
| **Réellement négatif (0)** | VN : vrai négatif | FP : faux positif (fausse alerte) |
| **Réellement positif (1)** | FN : faux négatif (fraude ratée) | VP : vrai positif |

`confusion_matrix(y_vrai, y_pred)` renvoie exactement ce tableau : **lignes = classes réelles, colonnes = classes prédites**, dans l'ordre croissant des classes.

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix

X, y = make_classification(n_samples=2000, n_features=10, weights=[0.95], random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
pred = modele.predict(X_test)

matrice = confusion_matrix(y_test, pred)
print(matrice)
vn, fp, fn, vp = matrice.ravel()
print(f"VN={vn} FP={fp} FN={fn} VP={vp}")
print("Exactitude :", round(modele.score(X_test, y_test), 3))
```

```text
[[468   6]
 [ 14  12]]
VN=468 FP=6 FN=14 VP=12
Exactitude : 0.96
```

Le modèle a une exactitude à peine supérieure à la référence, mais il détecte réellement une partie des fraudes. La matrice montre aussi ce qu'il rate.

## Précision, rappel et F1

Trois métriques se lisent dans la matrice :

- **Précision** (*precision*) = VP / (VP + FP) : parmi les alertes, quelle part est justifiée ? Une précision faible signifie beaucoup de fausses alertes.
- **Rappel** (*recall*, ou sensibilité) = VP / (VP + FN) : parmi les vrais positifs, quelle part est détectée ? Un rappel faible signifie beaucoup de cas ratés.
- **F1** = 2 × précision × rappel / (précision + rappel) : la moyenne harmonique des deux, élevée seulement si **les deux** le sont.

```python
from sklearn.metrics import precision_score, recall_score, f1_score

vn, fp, fn, vp = 468, 6, 14, 12
precision = vp / (vp + fp)
rappel = vp / (vp + fn)
f1 = 2 * precision * rappel / (precision + rappel)
print(round(precision, 3), round(rappel, 3), round(f1, 3))

y_vrai = [0] * vn + [0] * fp + [1] * fn + [1] * vp
y_pred = [0] * vn + [1] * fp + [0] * fn + [1] * vp
print(round(precision_score(y_vrai, y_pred), 3), round(recall_score(y_vrai, y_pred), 3), round(f1_score(y_vrai, y_pred), 3))
```

```text
0.667 0.462 0.545
0.667 0.462 0.545
```

Lecture : deux alertes sur trois sont de vraies fraudes (précision 0,667), mais moins de la moitié des fraudes est détectée (rappel 0,462). Selon le métier, l'un ou l'autre défaut sera le plus grave.

> Attention au vocabulaire : en français courant, « précision » évoque souvent l'exactitude globale. En Machine Learning, la **précision** est la qualité des alertes positives, et l'**exactitude** (*accuracy*) la proportion totale de bonnes réponses.

## Le rapport de classification

`classification_report` calcule précision, rappel et F1 pour **chaque classe**, ainsi que deux moyennes :

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

X, y = make_classification(n_samples=2000, n_features=10, weights=[0.95], random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
print(classification_report(y_test, modele.predict(X_test), target_names=["légitime", "fraude"]))
```

```text
              precision    recall  f1-score   support

    légitime       0.97      0.99      0.98       474
      fraude       0.67      0.46      0.55        26

    accuracy                           0.96       500
   macro avg       0.82      0.72      0.76       500
weighted avg       0.96      0.96      0.96       500
```

- `support` : nombre d'observations réelles de chaque classe ;
- `macro avg` : moyenne simple des classes, qui donne autant de poids à la classe rare qu'à la classe fréquente ;
- `weighted avg` : moyenne pondérée par le support, dominée par la classe majoritaire.

Avec des classes déséquilibrées, regardez la ligne de la classe rare et la moyenne `macro`, pas seulement l'exactitude.

## Le compromis précision-rappel et le seuil

Abaisser le seuil de décision rend le modèle plus « alarmiste » : le rappel monte, la précision baisse. Le relever produit l'effet inverse.

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score

X, y = make_classification(n_samples=2000, n_features=10, weights=[0.95], random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
proba = modele.predict_proba(X_test)[:, 1]

print("seuil  alertes  précision  rappel   F1")
for seuil in [0.5, 0.3, 0.1]:
    pred = (proba >= seuil).astype(int)
    print(f"{seuil:>5}  {pred.sum():>7}  {precision_score(y_test, pred):>9.3f}  "
          f"{recall_score(y_test, pred):>6.3f}  {f1_score(y_test, pred):.3f}")
```

```text
seuil  alertes  précision  rappel   F1
  0.5       18      0.667   0.462  0.545
  0.3       25      0.520   0.500  0.510
  0.1       50      0.340   0.654  0.447
```

Avec un seuil de 0,1, le modèle détecte 17 fraudes sur 26 au lieu de 12, mais déclenche 50 alertes au lieu de 18. Si chaque alerte est vérifiée par un humain, ce compromis peut être excellent ; si une alerte bloque la carte du client, il peut être inacceptable.

## Choisir sa métrique

| Situation | Erreur la plus coûteuse | Métrique à privilégier |
|---|---|---|
| Dépistage médical, fraude, défaut industriel | rater un positif (FN) | **rappel** (avec une précision acceptable) |
| Filtre anti-spam, recommandation | fausse alerte (FP) | **précision** |
| Les deux comptent, classes déséquilibrées | les deux | **F1** |
| Classes équilibrées, coûts similaires | les deux | exactitude |
| Comparer des modèles indépendamment du seuil | — | aire sous la courbe ROC (`roc_auc_score`) |

L'**aire sous la courbe ROC** (AUC) se calcule à partir des probabilités, pas des classes prédites : elle mesure la capacité du modèle à donner un score plus élevé aux positifs qu'aux négatifs, quel que soit le seuil. Elle vaut 0,5 pour un modèle aléatoire et 1 pour un classement parfait.

```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

X, y = make_classification(n_samples=2000, n_features=10, weights=[0.95], random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
print(round(roc_auc_score(y_test, modele.predict_proba(X_test)[:, 1]), 3))
```

```text
0.911
```

## À retenir

- Avec des classes déséquilibrées, l'**exactitude** est trompeuse : comparez toujours à un `DummyClassifier`.
- `confusion_matrix(y_vrai, y_pred)` : lignes = réel, colonnes = prédit ; VN, FP, FN, VP.
- **Précision** = VP / (VP + FP) (qualité des alertes) ; **rappel** = VP / (VP + FN) (part des positifs détectés) ; **F1** combine les deux.
- Le **seuil** déplace le compromis précision-rappel ; il se choisit selon le coût des erreurs, sur des données de validation.
- `classification_report` résume tout par classe ; l'AUC ROC évalue le classement des probabilités indépendamment du seuil.

## Exercices

### Exercice 1 — Lire une matrice

Un test de dépistage donne la matrice `[[880, 20], [30, 70]]` (lignes : réel 0 puis 1 ; colonnes : prédit 0 puis 1). Calculez l'exactitude, la précision, le rappel et le F1 de la classe 1.

```solution-python
vn, fp, fn, vp = 880, 20, 30, 70
exactitude = (vn + vp) / (vn + fp + fn + vp)
precision = vp / (vp + fp)
rappel = vp / (vp + fn)
f1 = 2 * precision * rappel / (precision + rappel)
print(exactitude, round(precision, 3), rappel, round(f1, 3))
```

```text
0.95 0.778 0.7 0.737
```

95 % d'exactitude, mais 30 malades sur 100 ne sont pas détectés (rappel de 0,7). Pour un dépistage, c'est ce chiffre qu'il faudrait améliorer en priorité.

### Exercice 2 — Le rappel de la classe maligne

Avec le modèle logistique des tumeurs (leçon précédente), affichez la matrice de confusion et le rappel de la classe **maligne** (classe 0) grâce au paramètre `pos_label=0`.

```solution-python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, recall_score

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
pred = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train).predict(X_test)
print(confusion_matrix(y_test, pred))
print(round(recall_score(y_test, pred, pos_label=0), 3))
```

```text
[[52  1]
 [ 1 89]]
0.981
```

Par défaut, `recall_score` considère la classe 1 comme positive ; `pos_label=0` permet de mesurer le rappel de la classe qui compte vraiment ici, la tumeur maligne. Une seule tumeur maligne sur 53 est ratée.

### Exercice 3 — Quel seuil ?

Sur les transactions simulées de la leçon, trouvez le plus grand seuil parmi 0,5, 0,4, 0,3, 0,2 et 0,1 qui permet de détecter au moins 60 % des fraudes du test (rappel ≥ 0,6). Indiquez la précision obtenue. (Dans un vrai projet, ce choix se ferait sur des données de validation.)

```solution-python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score

X, y = make_classification(n_samples=2000, n_features=10, weights=[0.95], random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
proba = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train).predict_proba(X_test)[:, 1]
for seuil in [0.5, 0.4, 0.3, 0.2, 0.1]:
    pred = (proba >= seuil).astype(int)
    rappel = recall_score(y_test, pred)
    if rappel >= 0.6:
        print(seuil, round(rappel, 3), round(precision_score(y_test, pred), 3))
        break
```

```text
0.1 0.654 0.34
```

On parcourt les seuils du plus grand au plus petit et l'on s'arrête au premier qui atteint l'objectif de rappel : c'est celui qui sacrifie le moins de précision.
"""

M4_L3 = r"""
## Un modèle en forme de questions

Un **arbre de décision** prédit en posant une suite de questions simples, chacune portant sur une seule variable : « la surface dépasse-t-elle 62 m² ? », puis, selon la réponse, une autre question, jusqu'à une **feuille** qui donne la prédiction. C'est un modèle lisible, non linéaire, qui ne demande ni mise à l'échelle ni hypothèse sur la forme de la relation.

- Le **nœud racine** contient toutes les observations d'entraînement.
- Chaque **nœud interne** coupe ses observations en deux selon un seuil sur une variable.
- Chaque **feuille** prédit la classe majoritaire (classification) ou la moyenne des cibles (régression) des observations qui y arrivent.

## Comment l'arbre choisit ses questions

À chaque nœud, l'algorithme essaie toutes les variables et tous les seuils possibles, et retient la coupure qui rend les deux groupes obtenus les plus **purs**, c'est-à-dire les plus homogènes en classes. Par défaut, scikit-learn mesure l'impureté avec l'**indice de Gini** :

`Gini = 1 − Σ pₖ²`, où `pₖ` est la proportion de la classe `k` dans le nœud.

```python
def gini(proportions):
    return 1 - sum(p ** 2 for p in proportions)

print(gini([1.0, 0.0]))
print(gini([0.5, 0.5]))
print(round(gini([0.9, 0.1]), 2))
```

```text
0.0
0.5
0.18
```

Un nœud pur (une seule classe) a un indice de 0 ; un nœud parfaitement mélangé entre deux classes, 0,5. L'arbre est construit de façon **gloutonne** : il choisit la meilleure coupure à chaque étape, sans revenir en arrière.

## Un arbre lisible

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

donnees = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    donnees.data, donnees.target, test_size=0.25, random_state=42, stratify=donnees.target
)
arbre = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X_train, y_train)
print(export_text(arbre, feature_names=list(donnees.feature_names)))
print("Exactitude test :", round(arbre.score(X_test, y_test), 3))
```

```text
|--- worst radius <= 16.80
|   |--- worst concave points <= 0.14
|   |   |--- class: 1
|   |--- worst concave points >  0.14
|   |   |--- class: 0
|--- worst radius >  16.80
|   |--- texture error <= 0.47
|   |   |--- class: 1
|   |--- texture error >  0.47
|   |   |--- class: 0

Exactitude test : 0.909
```

`export_text` affiche les règles apprises : chaque chemin de la racine à une feuille se lit comme une règle « si… et si… alors classe ». Avec seulement deux niveaux de questions, l'arbre dépasse déjà 90 % d'exactitude. `random_state` fixe le tirage utilisé pour départager des coupures équivalentes : fixez-le pour des résultats reproductibles.

## Les arbres surapprennent facilement

Sans limite, un arbre continue de couper jusqu'à ce que chaque feuille soit pure : il peut isoler chaque observation d'entraînement atypique dans sa propre feuille. Observons l'effet de la profondeur maximale `max_depth` :

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

print("max_depth  feuilles  entraînement  test")
for profondeur in [1, 2, 3, 5, None]:
    arbre = DecisionTreeClassifier(max_depth=profondeur, random_state=42).fit(X_train, y_train)
    print(f"{str(profondeur):>9}  {arbre.get_n_leaves():>8}  {arbre.score(X_train, y_train):>12.3f}  {arbre.score(X_test, y_test):.3f}")
```

```text
max_depth  feuilles  entraînement  test
        1         2         0.923  0.923
        2         4         0.958  0.909
        3         7         0.977  0.944
        5        15         0.995  0.937
     None        18         1.000  0.923
```

Sans limite (`None`), l'arbre atteint 100 % sur l'entraînement, mais son score de test est inférieur à celui d'un arbre de profondeur 3. Les principaux hyperparamètres qui **limitent** la croissance de l'arbre (et donc le surapprentissage) sont :

| Hyperparamètre | Effet |
|---|---|
| `max_depth` | profondeur maximale de l'arbre |
| `min_samples_leaf` | nombre minimal d'observations dans chaque feuille |
| `min_samples_split` | nombre minimal d'observations pour qu'un nœud soit coupé |
| `max_leaf_nodes` | nombre maximal de feuilles |
| `ccp_alpha` | élagage après construction : supprime les branches qui apportent peu |

Un autre défaut des arbres est leur **instabilité** : quelques observations de plus ou de moins peuvent changer la première coupure et donc tout l'arbre.

## L'importance des variables

Après l'entraînement, `feature_importances_` indique la part de la réduction totale d'impureté apportée par chaque variable (les valeurs somment à 1).

```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

donnees = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    donnees.data, donnees.target, test_size=0.25, random_state=42, stratify=donnees.target
)
arbre = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
importances = pd.Series(arbre.feature_importances_, index=donnees.feature_names)
print(importances.sort_values(ascending=False).head(4).round(3))
print("Variables utilisées :", (importances > 0).sum(), "sur", len(importances))
```

```text
worst radius            0.758
worst concave points    0.127
texture error           0.050
worst texture           0.035
dtype: float64
Variables utilisées : 6 sur 30
```

L'arbre n'utilise qu'une petite partie des 30 variables. Ces importances sont calculées sur l'entraînement et peuvent favoriser les variables qui offrent beaucoup de seuils possibles ; pour une mesure plus fiable, utilisez `permutation_importance` sur des données de validation ou de test.

## Les forêts aléatoires

Une **forêt aléatoire** (*random forest*) combine de nombreux arbres, chacun différent grâce à deux sources de hasard :

1. chaque arbre est entraîné sur un **échantillon bootstrap** : des observations tirées au hasard **avec remise** dans l'entraînement ;
2. à chaque coupure, l'arbre ne considère qu'un **sous-ensemble aléatoire de variables** (`max_features`, par défaut la racine carrée du nombre de variables en classification).

La forêt prédit ensuite par **vote** des arbres (classification) ou par **moyenne** (régression). Chaque arbre surapprend à sa façon, mais leurs erreurs se compensent en partie : la forêt est bien plus stable et généralise mieux qu'un arbre seul. On parle de méthode d'**ensemble**.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

arbre = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
foret = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_train, y_train)
print("Arbre seul :", round(arbre.score(X_train, y_train), 3), round(arbre.score(X_test, y_test), 3))
print("Forêt      :", round(foret.score(X_train, y_train), 3), round(foret.score(X_test, y_test), 3))
print("Nombre d'arbres :", len(foret.estimators_))
```

```text
Arbre seul : 1.0 0.923
Forêt      : 1.0 0.958
Nombre d'arbres : 200
```

La forêt, avec ses arbres non limités, est elle aussi parfaite sur l'entraînement, mais son score de test dépasse celui de l'arbre seul. `n_estimators` (nombre d'arbres) n'entraîne pas de surapprentissage quand il augmente : au-delà d'un certain nombre, le gain devient simplement négligeable et le calcul plus long. Les forêts sont moins lisibles qu'un arbre unique : on gagne en performance ce que l'on perd en interprétabilité.

| | Arbre de décision | Forêt aléatoire | Régression logistique |
|---|---|---|---|
| Relations non linéaires | oui | oui | non (sans variables ajoutées) |
| Mise à l'échelle nécessaire | non | non | recommandée |
| Lisibilité | très bonne (si peu profond) | faible | bonne (coefficients) |
| Risque de surapprentissage | élevé | modéré | faible à modéré |

Les mêmes idées existent pour la régression : `DecisionTreeRegressor` et `RandomForestRegressor`.

## À retenir

- Un arbre prédit par une suite de questions sur une variable et un seuil ; chaque coupure maximise la pureté (indice de **Gini** par défaut).
- Sans limite, un arbre **surapprend** : réglez `max_depth`, `min_samples_leaf`, etc.
- Les arbres n'ont pas besoin de mise à l'échelle et capturent les relations non linéaires.
- `feature_importances_` donne une première idée de l'importance des variables ; `permutation_importance` est plus fiable.
- Une **forêt aléatoire** agrège des arbres entraînés sur des échantillons bootstrap et des sous-ensembles de variables : plus stable, plus performante, moins lisible.

## Exercices

### Exercice 1 — Calculer une impureté

Un nœud contient 40 tumeurs bénignes et 10 malignes. Calculez son indice de Gini. Une coupure le sépare en un nœud de 38 bénignes et 2 malignes, et un nœud de 2 bénignes et 8 malignes. Calculez l'indice de chaque nœud enfant et leur moyenne pondérée par les effectifs.

```solution-python
def gini(effectifs):
    total = sum(effectifs)
    return 1 - sum((n / total) ** 2 for n in effectifs)

parent = gini([40, 10])
gauche, droite = gini([38, 2]), gini([2, 8])
moyenne = (40 * gauche + 10 * droite) / 50
print(round(parent, 3), round(gauche, 3), round(droite, 3), round(moyenne, 3))
```

```text
0.32 0.095 0.32 0.14
```

L'impureté pondérée des enfants (environ 0,14) est bien inférieure à celle du parent (0,32) : c'est une bonne coupure. L'arbre retient celle qui fait le plus baisser cette valeur.

### Exercice 2 — Limiter par les feuilles

Sur les tumeurs (25 % de test, stratifié, `random_state=42`), comparez un arbre sans limite à des arbres avec `min_samples_leaf` valant 5 et 20 : nombre de feuilles, exactitude d'entraînement et de test.

```solution-python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
for feuille_min in [1, 5, 20]:
    arbre = DecisionTreeClassifier(min_samples_leaf=feuille_min, random_state=42).fit(X_train, y_train)
    print(feuille_min, arbre.get_n_leaves(), round(arbre.score(X_train, y_train), 3), round(arbre.score(X_test, y_test), 3))
```

```text
1 18 1.0 0.923
5 12 0.977 0.93
20 8 0.946 0.916
```

Imposer un minimum d'observations par feuille réduit fortement la taille de l'arbre et l'empêche d'apprendre les cas isolés : le score d'entraînement baisse et l'écart avec le test se réduit. Le score de test, lui, varie peu : sur 143 tumeurs, une différence de 0,01 ne représente qu'une ou deux tumeurs. Pour départager ces réglages de façon fiable, il faut la validation croisée du module 5.

### Exercice 3 — Une forêt pour la régression

Sur `load_diabetes` (20 % de test, `random_state=42`), comparez le R² de test d'une `LinearRegression`, d'un `DecisionTreeRegressor(max_depth=3)` et d'un `RandomForestRegressor(n_estimators=200, min_samples_leaf=5)`, avec `random_state=42` pour les modèles aléatoires.

```solution-python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
modeles = {
    "Linéaire": LinearRegression(),
    "Arbre": DecisionTreeRegressor(max_depth=3, random_state=42),
    "Forêt": RandomForestRegressor(n_estimators=200, min_samples_leaf=5, random_state=42),
}
for nom, modele in modeles.items():
    print(nom, round(modele.fit(X_train, y_train).score(X_test, y_test), 3))
```

```text
Linéaire 0.453
Arbre 0.329
Forêt 0.459
```

Un modèle plus complexe n'est pas toujours meilleur : sur ce petit jeu de données, aux relations proches de la linéarité, la régression linéaire tient tête aux modèles à base d'arbres. Il faut comparer, de préférence par validation croisée.
"""

QUIZ_M4 = [
    ("single", "Que vaut la sigmoïde σ(z) = 1 / (1 + e^(−z)) pour z = 0 ?", None,
     ["0", "0,5", "1", "e"], [1],
     "Pour z = 0, e^0 = 1, donc σ(0) = 1 / (1 + 1) = 0,5. C'est pourquoi le seuil de 0,5 correspond à un score linéaire nul."),
    ("true_false", "La régression logistique est un modèle de régression qui prédit une valeur continue.", None,
     ["Vrai", "Faux"], [1],
     "Malgré son nom, la régression logistique est un modèle de classification : elle produit une probabilité d'appartenance à une classe, puis une classe par comparaison à un seuil."),
    ("single", "Dans LogisticRegression, que produit une diminution de C ?", None,
     ["Une régularisation plus faible", "Une régularisation plus forte et des coefficients plus petits",
      "Un seuil de décision plus bas", "Davantage d'itérations"], [1],
     "C est l'inverse de la force de régularisation : un C petit pénalise fortement les coefficients, ce qui simplifie le modèle (jusqu'au sous-apprentissage si C est trop petit)."),
    ("single", "Avec confusion_matrix(y_vrai, y_pred) = [[50, 10], [5, 35]], combien y a-t-il de faux négatifs ?", None,
     ["50", "10", "5", "35"], [2],
     "Les lignes sont les classes réelles et les colonnes les classes prédites. La case (réel 1, prédit 0), deuxième ligne et première colonne, vaut 5 : ce sont les faux négatifs. Les 10 sont des faux positifs."),
    ("single", "Avec la même matrice [[50, 10], [5, 35]], que vaut la précision de la classe 1 ?", None,
     ["35/40 = 0,875", "35/45 ≈ 0,778", "85/100 = 0,85", "50/60 ≈ 0,833"], [1],
     "Précision = VP / (VP + FP) = 35 / (35 + 10) ≈ 0,778. 35/40 est le rappel (VP / (VP + FN)) et 0,85 l'exactitude."),
    ("multiple", "Un hôpital veut un test de dépistage qui rate le moins de malades possible. Quelles affirmations sont justes ?", None,
     ["Il faut surtout surveiller le rappel de la classe « malade »", "Abaisser le seuil de décision augmente en général le rappel",
      "L'exactitude suffit à juger le test", "Une hausse du rappel s'accompagne souvent d'une baisse de la précision"], [0, 1, 3],
     "Rater un malade est un faux négatif, que mesure le rappel. Abaisser le seuil produit plus d'alertes, donc plus de malades détectés mais aussi plus de fausses alertes. L'exactitude, dominée par la classe majoritaire, ne suffit pas."),
    ("single", "Sur 1 000 transactions dont 20 frauduleuses, un modèle répond toujours « légitime ». Quelle est son exactitude et son rappel pour la fraude ?", None,
     ["98 % et 0", "2 % et 1", "98 % et 1", "50 % et 0,5"], [0],
     "Il a raison sur les 980 transactions légitimes (98 % d'exactitude) mais ne détecte aucune des 20 fraudes : rappel nul. C'est pourquoi l'exactitude trompe en cas de déséquilibre."),
    ("single", "Quel est l'indice de Gini d'un nœud contenant 50 % de chaque classe (deux classes) ?", None,
     ["0", "0,25", "0,5", "1"], [2],
     "Gini = 1 − (0,5² + 0,5²) = 1 − 0,5 = 0,5, la valeur maximale pour deux classes. Un nœud pur a un indice de 0."),
    ("multiple", "Quels hyperparamètres limitent le surapprentissage d'un arbre de décision ?", None,
     ["max_depth", "min_samples_leaf", "random_state", "max_leaf_nodes"], [0, 1, 3],
     "max_depth, min_samples_leaf et max_leaf_nodes restreignent la croissance de l'arbre. random_state ne fait que fixer le hasard pour la reproductibilité."),
    ("single", "Qu'est-ce qui rend les arbres d'une forêt aléatoire différents les uns des autres ?", None,
     ["Chacun utilise un critère d'impureté différent", "Un échantillon bootstrap des observations et un sous-ensemble aléatoire de variables à chaque coupure",
      "Chacun a une profondeur différente choisie au hasard", "Chacun est entraîné sur une seule variable"], [1],
     "La forêt combine le tirage avec remise des observations (bootstrap) et la restriction aléatoire des variables candidates à chaque coupure (max_features). Ces deux sources de hasard décorrèlent les arbres, dont les erreurs se compensent lors du vote."),
]

# ---------------------------------------------------------------------------
# Module 5 — Évaluer, régler et éviter le surapprentissage
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Biais et variance

Vous avez rencontré deux façons d'échouer :

- le **sous-apprentissage** : le modèle est trop simple pour la relation à apprendre. Il commet des erreurs **systématiques**, aussi bien en entraînement qu'en test. On parle de **biais** élevé ;
- le **surapprentissage** : le modèle est si flexible qu'il apprend aussi le bruit de ses données d'entraînement. Entraîné sur un autre échantillon, il serait très différent. On parle de **variance** élevée.

Augmenter la flexibilité d'un modèle (degré, profondeur, `C`, nombre de variables) réduit le biais mais augmente la variance. Le bon réglage est un compromis, et la seule façon de le trouver est de mesurer la performance sur des données **non vues**. Reste à le faire de façon fiable.

## Une seule séparation ne suffit pas

Le score de test dépend des observations qui sont tombées dans le test. Changeons seulement le `random_state` de la séparation :

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
for graine in [0, 1, 2, 3, 4]:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=graine, stratify=y)
    arbre = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
    print(graine, round(arbre.score(X_test, y_test), 3))
```

```text
0 0.916
1 0.944
2 0.93
3 0.944
4 0.937
```

Le même modèle obtient des scores qui varient de plusieurs points selon le hasard du découpage. Comparer deux modèles sur un seul découpage, c'est risquer de choisir celui qui a eu de la chance. De plus, chaque décision prise en regardant le test le « consomme ». La **validation croisée** répond à ces deux problèmes.

## La validation croisée en k blocs

La validation croisée en k blocs (*k-fold cross-validation*) découpe l'**ensemble d'entraînement** en `k` parts de tailles égales, puis répète `k` fois : entraîner sur `k − 1` parts, évaluer sur la part restante. Chaque observation sert une fois à l'évaluation et `k − 1` fois à l'entraînement. On obtient `k` scores, dont on regarde la moyenne et l'écart-type.

```python
import numpy as np
from sklearn.model_selection import KFold

X = np.arange(10).reshape(-1, 1)
for i, (idx_train, idx_val) in enumerate(KFold(n_splits=5).split(X)):
    print(f"Bloc {i} : entraînement {idx_train}  validation {idx_val}")
```

```text
Bloc 0 : entraînement [2 3 4 5 6 7 8 9]  validation [0 1]
Bloc 1 : entraînement [0 1 4 5 6 7 8 9]  validation [2 3]
Bloc 2 : entraînement [0 1 2 3 6 7 8 9]  validation [4 5]
Bloc 3 : entraînement [0 1 2 3 4 5 8 9]  validation [6 7]
Bloc 4 : entraînement [0 1 2 3 4 5 6 7]  validation [8 9]
```

Sans mélange, les blocs suivent l'ordre des lignes, ce qui est dangereux si les données sont triées (par classe, par date…). En pratique, on utilise :

- `KFold(n_splits=5, shuffle=True, random_state=42)` en régression ;
- `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` en classification : chaque bloc conserve les proportions des classes ;
- `TimeSeriesSplit` pour des données temporelles : on valide toujours sur une période postérieure à l'entraînement.

Les valeurs `k = 5` ou `k = 10` sont les plus courantes : plus `k` est grand, plus chaque modèle est entraîné sur une grande partie des données, mais plus le calcul est long.

## cross_val_score

`cross_val_score` réalise toute la boucle et renvoie les `k` scores. Le modèle peut être un pipeline : la préparation est alors refaite dans chaque bloc, sans fuite.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

modeles = {
    "Logistique": make_pipeline(StandardScaler(), LogisticRegression()),
    "Arbre (prof. 3)": DecisionTreeClassifier(max_depth=3, random_state=42),
}
for nom, modele in modeles.items():
    scores = cross_val_score(modele, X_train, y_train, cv=cv)
    print(f"{nom:<16} {scores.round(3)}  moyenne={scores.mean():.3f}  écart-type={scores.std():.3f}")
```

```text
Logistique       [0.977 0.965 0.976 0.988 0.988]  moyenne=0.979  écart-type=0.009
Arbre (prof. 3)  [0.942 0.918 0.941 0.918 0.976]  moyenne=0.939  écart-type=0.022
```

La régression logistique est meilleure en moyenne **et** plus régulière d'un bloc à l'autre. Notez que tout se passe sur `X_train` : le test reste intact pour le verdict final. Avec `cv=5` (un simple entier), scikit-learn utilise automatiquement un `StratifiedKFold` sans mélange pour un classifieur, et un `KFold` sans mélange pour un régresseur.

> L'écart-type des scores indique la précision de l'estimation. Si deux modèles diffèrent de moins d'un écart-type, la différence n'est probablement pas significative : préférez alors le plus simple.

## cross_validate : plusieurs métriques et le score d'entraînement

`cross_validate` permet de calculer plusieurs métriques à la fois et, avec `return_train_score=True`, les scores d'entraînement de chaque bloc : de quoi **diagnostiquer** le surapprentissage.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_validate, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

for profondeur in [3, None]:
    resultats = cross_validate(DecisionTreeClassifier(max_depth=profondeur, random_state=42), X_train, y_train,
                               cv=cv, scoring=["accuracy", "f1"], return_train_score=True)
    print(f"max_depth={profondeur}: exactitude entraînement={resultats['train_accuracy'].mean():.3f}  "
          f"validation={resultats['test_accuracy'].mean():.3f}  F1 validation={resultats['test_f1'].mean():.3f}")
```

```text
max_depth=3: exactitude entraînement=0.978  validation=0.939  F1 validation=0.951
max_depth=None: exactitude entraînement=1.000  validation=0.925  F1 validation=0.940
```

Dans `cross_validate`, les clés `test_…` désignent les blocs de **validation** (et non l'ensemble de test que vous avez mis de côté). L'arbre sans limite est parfait sur l'entraînement et moins bon en validation : écart caractéristique du surapprentissage.

## La courbe de validation

Pour choisir un hyperparamètre, on trace les scores moyens d'entraînement et de validation en fonction de sa valeur. `validation_curve` fait tous les calculs.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, validation_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

profondeurs = [1, 2, 3, 4, 6, 8, 10]
scores_train, scores_val = validation_curve(
    DecisionTreeClassifier(random_state=42), X_train, y_train,
    param_name="max_depth", param_range=profondeurs, cv=cv,
)
print("profondeur  entraînement  validation")
for p, a, b in zip(profondeurs, scores_train.mean(axis=1), scores_val.mean(axis=1)):
    print(f"{p:>10}  {a:>12.3f}  {b:>10.3f}")
```

```text
profondeur  entraînement  validation
         1         0.927       0.892
         2         0.960       0.925
         3         0.978       0.939
         4         0.989       0.927
         6         0.998       0.923
         8         1.000       0.925
        10         1.000       0.925
```

La lecture est typique :

- à gauche (profondeur 1 à 2), les deux scores sont plus faibles : **sous-apprentissage** ;
- le score de validation culmine vers une profondeur de 3 ;
- à droite, le score d'entraînement atteint 1 alors que la validation stagne ou recule : **surapprentissage**.

Sous forme graphique, avec matplotlib (le graphique est enregistré dans un fichier image) :

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, validation_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
profondeurs = [1, 2, 3, 4, 6, 8, 10]
scores_train, scores_val = validation_curve(
    DecisionTreeClassifier(random_state=42), X_train, y_train,
    param_name="max_depth", param_range=profondeurs, cv=cv,
)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(profondeurs, scores_train.mean(axis=1), marker="o", label="entraînement")
ax.plot(profondeurs, scores_val.mean(axis=1), marker="o", label="validation")
ax.set_xlabel("max_depth")
ax.set_ylabel("exactitude")
ax.set_title("Courbe de validation d'un arbre de décision")
ax.legend()
fig.savefig("courbe_validation.png", dpi=100, bbox_inches="tight")
print("Figure enregistrée : courbe_validation.png")
```

```text
Figure enregistrée : courbe_validation.png
```

`matplotlib.use("Agg")` permet de produire l'image sans écran ; dans un notebook Jupyter, retirez cette ligne et le graphique s'affiche directement.

## À retenir

- **Biais** élevé = sous-apprentissage ; **variance** élevée = surapprentissage. La flexibilité du modèle arbitre entre les deux.
- Un seul découpage donne un score bruité : la **validation croisée** en k blocs en donne k, dont on lit moyenne et écart-type.
- `StratifiedKFold(shuffle=True, random_state=…)` en classification, `KFold` en régression, `TimeSeriesSplit` pour le temps.
- La validation croisée se fait sur l'**entraînement**, avec un **pipeline** ; le test reste pour la fin.
- `cross_validate(..., return_train_score=True)` et `validation_curve` diagnostiquent le surapprentissage.

## Exercices

### Exercice 1 — Choisir k pour un KNN

Sur le jeu `load_wine`, séparez un test de 25 % (stratifié, `random_state=42`), puis évaluez par validation croisée stratifiée à 5 blocs (mélangés, `random_state=42`) un pipeline `StandardScaler` + `KNeighborsClassifier` pour `n_neighbors` valant 1, 5, 15 et 45. Lequel retenir ?

```solution-python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for k in [1, 5, 15, 45]:
    scores = cross_val_score(make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k)), X_train, y_train, cv=cv)
    print(k, round(scores.mean(), 3), round(scores.std(), 3))
```

```text
1 0.978 0.03
5 0.955 0.043
15 0.97 0.043
45 0.963 0.057
```

`k = 1` obtient ici la meilleure moyenne, mais les écarts entre les quatre valeurs (au plus 0,023) sont inférieurs aux écarts-types (de 0,03 à 0,06) : la différence n'est pas significative. Par prudence, on préférera une valeur intermédiaire comme 5 ou 15, moins sensible au bruit qu'un seul voisin. Le choix s'est fait sans toucher au test.

### Exercice 2 — Validation croisée en régression

Sur `load_diabetes`, comparez par validation croisée à 5 blocs mélangés (`KFold`, `random_state=42`) la RMSE moyenne d'un `DummyRegressor`, d'une `LinearRegression` et d'un `DecisionTreeRegressor(max_depth=3, random_state=42)`.

```solution-python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import cross_val_score, KFold
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

X, y = load_diabetes(return_X_y=True)
cv = KFold(n_splits=5, shuffle=True, random_state=42)
for nom, modele in [("Référence", DummyRegressor()), ("Linéaire", LinearRegression()),
                    ("Arbre", DecisionTreeRegressor(max_depth=3, random_state=42))]:
    rmse = -cross_val_score(modele, X, y, cv=cv, scoring="neg_root_mean_squared_error")
    print(f"{nom:<10} {rmse.mean():.1f} ± {rmse.std():.1f}")
```

```text
Référence  77.2 ± 3.4
Linéaire   54.8 ± 2.6
Arbre      62.6 ± 2.5
```

Ici, la validation croisée porte sur tout le jeu pour simplifier ; dans un projet, gardez d'abord un test à part. La régression linéaire reste la meilleure, l'arbre se situe entre elle et la référence.

### Exercice 3 — Diagnostiquer avec cross_validate

Sur les tumeurs (test de 25 % mis de côté, stratifié, `random_state=42`), utilisez `cross_validate` avec `return_train_score=True` pour comparer une `RandomForestClassifier(n_estimators=100, random_state=42)` avec `min_samples_leaf` valant 1 puis 10. Affichez les exactitudes moyennes d'entraînement et de validation.

```solution-python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_validate, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for feuille_min in [1, 10]:
    foret = RandomForestClassifier(n_estimators=100, min_samples_leaf=feuille_min, random_state=42)
    r = cross_validate(foret, X_train, y_train, cv=cv, return_train_score=True)
    print(feuille_min, round(r["train_score"].mean(), 3), round(r["test_score"].mean(), 3))
```

```text
1 1.0 0.962
10 0.965 0.944
```

Avec `min_samples_leaf=10`, l'écart entre entraînement et validation se réduit (d'environ 0,04 à 0,02), mais le score de validation baisse un peu : ici, contraindre la forêt n'apporte rien. Malgré son score d'entraînement parfait, la forêt sans contrainte généralisait déjà bien, grâce à l'agrégation de ses arbres : un écart entraînement-validation se juge toujours avec le score de validation, pas seul.
"""

M5_L2 = r"""
## Le problème du réglage

Chaque modèle a ses hyperparamètres : `C` pour la régression logistique, `max_depth` et `min_samples_leaf` pour un arbre, `n_neighbors` pour un KNN, sans oublier ceux de la préparation (stratégie d'imputation…). Les tester un par un à la main est fastidieux, et la tentation est grande de regarder le score de test. La **recherche sur grille** automatise le réglage par validation croisée, en ne touchant qu'à l'ensemble d'entraînement.

## GridSearchCV

`GridSearchCV` reçoit un modèle (souvent un pipeline) et une **grille** : un dictionnaire qui associe à chaque hyperparamètre la liste des valeurs à essayer. Il évalue **toutes les combinaisons** par validation croisée, retient la meilleure, puis, par défaut (`refit=True`), **réentraîne** le meilleur modèle sur tout l'ensemble d'entraînement.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

pipeline = Pipeline([("echelle", StandardScaler()), ("clf", LogisticRegression(max_iter=1000))])
grille = {"clf__C": [0.01, 0.1, 1, 10, 100]}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

recherche = GridSearchCV(pipeline, grille, cv=cv, scoring="f1")
recherche.fit(X_train, y_train)
print("Meilleurs réglages :", recherche.best_params_)
print("F1 moyen en validation croisée :", round(recherche.best_score_, 4))
for C, score in zip(recherche.cv_results_["param_clf__C"], recherche.cv_results_["mean_test_score"]):
    print(f"  C={C:<6} F1={score:.4f}")
```

```text
Meilleurs réglages : {'clf__C': 1}
F1 moyen en validation croisée : 0.9833
  C=0.01   F1=0.9625
  C=0.1    F1=0.9816
  C=1.0    F1=0.9833
  C=10.0   F1=0.9738
  C=100.0  F1=0.9718
```

- Les clés de la grille suivent la convention `etape__parametre` vue au module 2.
- `scoring` fixe la métrique à optimiser : `"accuracy"`, `"f1"`, `"recall"`, `"roc_auc"`, `"neg_root_mean_squared_error"`… Choisissez celle qui reflète le besoin métier.
- `cv_results_` contient le détail de chaque combinaison (scores moyens, écarts-types, temps de calcul) ; `pd.DataFrame(recherche.cv_results_)` le rend lisible.
- `best_estimator_` est le pipeline réentraîné avec les meilleurs réglages ; `recherche.predict` et `recherche.score` l'utilisent directement.

## L'évaluation finale, une seule fois

Le réglage est terminé : c'est seulement maintenant que l'on utilise le test.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
pipeline = Pipeline([("echelle", StandardScaler()), ("clf", LogisticRegression(max_iter=1000))])
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
recherche = GridSearchCV(pipeline, {"clf__C": [0.01, 0.1, 1, 10, 100]}, cv=cv, scoring="f1").fit(X_train, y_train)

print("F1 test :", round(recherche.score(X_test, y_test), 4))
print(classification_report(y_test, recherche.predict(X_test), target_names=["maligne", "bénigne"]))
```

```text
F1 test : 0.9889
              precision    recall  f1-score   support

     maligne       0.98      0.98      0.98        53
     bénigne       0.99      0.99      0.99        90

    accuracy                           0.99       143
   macro avg       0.99      0.99      0.99       143
weighted avg       0.99      0.99      0.99       143
```

Le F1 de test est proche du F1 de validation croisée : l'estimation obtenue pendant le réglage était fiable. Si le score de test avait été nettement inférieur, il aurait fallu le **rapporter tel quel**, et non revenir modifier le modèle jusqu'à obtenir un meilleur score de test, ce qui le transformerait en ensemble de validation.

> `best_score_` est légèrement optimiste : c'est le meilleur de plusieurs essais, donc il profite un peu de la chance. C'est une raison de plus de garder un test indépendant. Pour une estimation sans test séparé, on peut utiliser la **validation croisée imbriquée** : `cross_val_score(GridSearchCV(...), X, y)`, où chaque bloc externe refait toute la recherche.

## Plusieurs hyperparamètres à la fois

La grille peut combiner plusieurs hyperparamètres, y compris de différentes étapes. Le nombre de combinaisons est le **produit** des tailles des listes : 6 × 2 = 12 combinaisons, multipliées par 5 blocs, soit 60 entraînements.

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
pipeline = Pipeline([("echelle", StandardScaler()), ("knn", KNeighborsClassifier())])
grille = {
    "knn__n_neighbors": [1, 3, 5, 9, 15, 25],
    "knn__weights": ["uniform", "distance"],
}
recherche = GridSearchCV(pipeline, grille, cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42))
recherche.fit(X_train, y_train)
print(len(recherche.cv_results_["params"]), "combinaisons")
print(recherche.best_params_, round(recherche.best_score_, 3))
print("Exactitude test :", round(recherche.score(X_test, y_test), 3))
```

```text
12 combinaisons
{'knn__n_neighbors': 1, 'knn__weights': 'uniform'} 0.978
Exactitude test : 0.956
```

Avec `weights="distance"`, les voisins les plus proches comptent davantage dans le vote. Avec un seul voisin, les deux pondérations sont équivalentes et obtiennent le même score : en cas d'égalité, `GridSearchCV` retient la première combinaison rencontrée, ici `uniform`. Le score de test (0,956) est un peu inférieur à celui de la validation croisée : sur 45 vins, cela représente environ un vin mal classé de plus. Comme dans l'exercice de la leçon précédente, un seul voisin l'emporte de peu, sans écart significatif avec des valeurs plus prudentes.

> Les grilles grossissent vite : 4 hyperparamètres à 5 valeurs font 625 combinaisons. Commencez par une grille grossière (valeurs espacées d'un facteur 10 pour `C` ou `alpha`), puis affinez autour du meilleur résultat. L'argument `n_jobs=-1` répartit les calculs sur tous les cœurs du processeur.

## La recherche aléatoire

`RandomizedSearchCV` tire au hasard un nombre fixé de combinaisons (`n_iter`) dans des listes ou des **distributions**. À budget égal, elle explore mieux les grands espaces, surtout quand seuls quelques hyperparamètres comptent vraiment. Pour `C` ou `alpha`, on utilise une distribution log-uniforme, qui explore autant l'intervalle [0,001 ; 0,01] que [10 ; 100].

```python
from scipy.stats import loguniform
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, RandomizedSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
pipeline = Pipeline([("echelle", StandardScaler()), ("clf", LogisticRegression(max_iter=1000))])
recherche = RandomizedSearchCV(
    pipeline, {"clf__C": loguniform(1e-3, 1e2)}, n_iter=20, scoring="f1",
    cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42), random_state=42,
)
recherche.fit(X_train, y_train)
print("C retenu :", round(recherche.best_params_["clf__C"], 3))
print("F1 validation croisée :", round(recherche.best_score_, 4))
```

```text
C retenu : 0.985
F1 validation croisée : 0.9833
```

Le `random_state` de `RandomizedSearchCV` fixe les tirages des combinaisons : sans lui, deux exécutions n'essaieraient pas les mêmes valeurs.

## La courbe d'apprentissage : faut-il plus de données ?

Une **courbe d'apprentissage** montre les scores d'entraînement et de validation en fonction de la **taille** de l'ensemble d'entraînement. Elle répond à une question coûteuse : collecter plus de données améliorerait-il le modèle ?

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, learning_curve, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
tailles, scores_train, scores_val = learning_curve(
    DecisionTreeClassifier(max_depth=3, random_state=42), X_train, y_train,
    train_sizes=[0.05, 0.1, 0.25, 0.5, 0.75, 1.0],
    cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
)
print("taille  entraînement  validation")
for n, a, b in zip(tailles, scores_train.mean(axis=1), scores_val.mean(axis=1)):
    print(f"{n:>6}  {a:>12.3f}  {b:>10.3f}")
```

```text
taille  entraînement  validation
    17         1.000       0.742
    34         1.000       0.887
    85         0.991       0.923
   170         0.980       0.932
   255         0.976       0.930
   340         0.978       0.939
```

Avec très peu de données, l'arbre apprend ses exemples par cœur (score d'entraînement de 1) mais généralise mal. À mesure que l'ensemble grandit, les deux courbes se rapprochent. Lecture :

- si les deux courbes se sont rejointes à un niveau insuffisant, plus de données n'aidera guère : il faut un modèle plus flexible ou de meilleures variables (**biais**) ;
- si un écart important subsiste et que la validation progresse encore, plus de données ou plus de régularisation aideront (**variance**).

Ici, la validation progresse encore légèrement jusqu'à la taille maximale, et l'écart restant (environ 4 points) est modéré : quelques données de plus pourraient aider un peu.

## À retenir

- `GridSearchCV(modele, grille, cv=..., scoring=...)` teste toutes les combinaisons par validation croisée sur l'entraînement, puis réentraîne le meilleur modèle.
- `best_params_`, `best_score_`, `best_estimator_`, `cv_results_` résument la recherche ; les clés suivent `etape__parametre`.
- Le test ne sert qu'**après** le réglage, une seule fois ; on rapporte son score tel quel.
- `RandomizedSearchCV` explore de grands espaces à budget fixé (`n_iter`), avec des distributions comme `loguniform`.
- La **courbe d'apprentissage** indique si plus de données ou un autre modèle est nécessaire.

## Exercices

### Exercice 1 — Régler un arbre

Sur les tumeurs (test de 25 %, stratifié, `random_state=42`), réglez un `DecisionTreeClassifier(random_state=42)` avec `GridSearchCV` sur `max_depth` ∈ {2, 3, 4, 6, None} et `min_samples_leaf` ∈ {1, 5, 10}, en validation croisée stratifiée à 5 blocs mélangés (`random_state=42`). Affichez les meilleurs réglages, le score de validation croisée et l'exactitude de test.

```solution-python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
grille = {"max_depth": [2, 3, 4, 6, None], "min_samples_leaf": [1, 5, 10]}
recherche = GridSearchCV(DecisionTreeClassifier(random_state=42), grille,
                         cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42))
recherche.fit(X_train, y_train)
print(recherche.best_params_, round(recherche.best_score_, 3))
print(round(recherche.score(X_test, y_test), 3))
```

```text
{'max_depth': 3, 'min_samples_leaf': 5} 0.939
0.944
```

Un modèle sans pipeline peut être passé directement : les clés de la grille sont alors les noms simples des hyperparamètres.

### Exercice 2 — Régler la préparation et le modèle

Sur le jeu des logements du module 2 (graine 0), réglez avec `GridSearchCV` (5 blocs `KFold` mélangés, `random_state=42`, métrique `neg_mean_absolute_error`) la stratégie d'imputation (`"mean"` ou `"median"`) et l'`alpha` d'une régression `Ridge` (0,1, 1, 10, 100). Affichez les meilleurs réglages et la MAE de validation croisée.

```solution-python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV, KFold
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import Ridge

rng = np.random.default_rng(0)
n = 200
df = pd.DataFrame({
    "surface": rng.uniform(20, 120, n).round(),
    "pieces": rng.integers(1, 6, n),
    "quartier": rng.choice(["centre", "gare", "periph"], n),
})
bonus = df["quartier"].map({"centre": 60, "gare": 30, "periph": 0})
df["prix"] = (2.5 * df["surface"] + 8 * df["pieces"] + bonus + rng.normal(0, 15, n)).round(1)
df.loc[rng.choice(n, 12, replace=False), "surface"] = np.nan
X_train, X_test, y_train, y_test = train_test_split(df.drop(columns="prix"), df["prix"], test_size=0.25, random_state=42)

preparation = ColumnTransformer([
    ("num", Pipeline([("imputation", SimpleImputer()), ("echelle", StandardScaler())]), ["surface", "pieces"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["quartier"]),
])
modele = Pipeline([("preparation", preparation), ("ridge", Ridge())])
grille = {
    "preparation__num__imputation__strategy": ["mean", "median"],
    "ridge__alpha": [0.1, 1, 10, 100],
}
recherche = GridSearchCV(modele, grille, cv=KFold(n_splits=5, shuffle=True, random_state=42),
                         scoring="neg_mean_absolute_error").fit(X_train, y_train)
print(recherche.best_params_)
print("MAE validation croisée :", round(-recherche.best_score_, 2))
```

```text
{'preparation__num__imputation__strategy': 'mean', 'ridge__alpha': 0.1}
MAE validation croisée : 13.97
```

Les noms s'emboîtent : étape `preparation`, transformateur `num`, étape `imputation`, paramètre `strategy`. La MAE est affichée avec le signe inversé, puisque le score est négatif.

### Exercice 3 — Lire une courbe d'apprentissage

Une courbe d'apprentissage donne, pour 100, 400 et 1 600 observations : entraînement 0,99 / 0,98 / 0,97 et validation 0,71 / 0,78 / 0,84. Que conseillez-vous ? Même question pour entraînement 0,74 / 0,72 / 0,72 et validation 0,70 / 0,71 / 0,71.

```solution-text
Premier cas : écart important entre entraînement et validation, et la validation progresse
encore avec la taille. C'est un problème de variance : collecter plus de données devrait
continuer à aider ; on peut aussi régulariser davantage ou simplifier le modèle.

Second cas : les deux courbes se sont rejointes à un niveau modeste (0,71 à 0,72).
Plus de données n'apportera presque rien : c'est un problème de biais. Il faut un modèle
plus flexible, moins de régularisation ou de meilleures variables.
```
"""

M5_L3 = r"""
## Le contexte

Un opérateur fictif d'abonnements veut repérer les clients susceptibles de **résilier**, pour leur proposer une offre de fidélisation. Rater un client qui part coûte cher, mais contacter un client satisfait a aussi un coût. Votre mission : construire, évaluer et présenter un modèle de classification avec toute la méthode de la formation.

Les données (fictives, générées avec une graine fixée) décrivent 1 000 clients :

| Colonne | Description |
|---|---|
| `anciennete_mois` | durée d'abonnement, en mois |
| `abonnement` | formule : essentiel, standard ou premium |
| `facture_mensuelle` | montant mensuel en euros (quelques valeurs manquantes) |
| `appels_support` | nombre d'appels au service client sur les 3 derniers mois |
| `region` | nord, sud, est ou ouest (quelques valeurs manquantes) |
| `resilie` | **cible** : 1 si le client a résilié, 0 sinon |

Chaque étape est autonome : le code recrée les données au début de chaque bloc. Le projet mobilise toute la formation : séparation (module 1), pipeline de préparation (module 2), modèles et métriques (modules 3 et 4), validation croisée et réglage (module 5).

## Étape 1 — Explorer

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 1000
df = pd.DataFrame({
    "anciennete_mois": rng.integers(1, 73, n),
    "abonnement": rng.choice(["essentiel", "standard", "premium"], n, p=[0.5, 0.3, 0.2]),
    "facture_mensuelle": rng.normal(45, 15, n).round(2).clip(10),
    "appels_support": rng.poisson(1.5, n),
    "region": rng.choice(["nord", "sud", "est", "ouest"], n),
})
score = (-0.5 - 0.06 * df["anciennete_mois"] + 0.8 * df["appels_support"]
         + 0.04 * (df["facture_mensuelle"] - 45)
         + df["abonnement"].map({"essentiel": 0.6, "standard": 0.0, "premium": -0.8}))
df["resilie"] = (rng.random(n) < 1 / (1 + np.exp(-score))).astype(int)
df.loc[rng.choice(n, 40, replace=False), "facture_mensuelle"] = np.nan
df.loc[rng.choice(n, 25, replace=False), "region"] = np.nan

print(df.shape)
print(df.isna().sum().to_dict())
print("Taux de résiliation :", round(df["resilie"].mean(), 3))
print(df.groupby("abonnement")["resilie"].mean().round(2).to_dict())
print(df.groupby("appels_support")["resilie"].agg(["mean", "size"]).head(6).round(2))
```

```text
(1000, 6)
{'anciennete_mois': 0, 'abonnement': 0, 'facture_mensuelle': 40, 'appels_support': 0, 'region': 25, 'resilie': 0}
Taux de résiliation : 0.281
{'essentiel': 0.36, 'premium': 0.16, 'standard': 0.23}
                mean  size
appels_support
0               0.17   216
1               0.23   364
2               0.32   256
3               0.42   109
4               0.60    40
5               0.69    13
```

Premiers constats :

- environ 28 % des clients ont résilié : les classes sont **déséquilibrées**, l'exactitude seule sera trompeuse ;
- deux colonnes ont des valeurs manquantes, à imputer **dans le pipeline** ;
- le taux de résiliation varie selon la formule et croît avec le nombre d'appels au support ;
- `abonnement` et `region` sont des catégories sans ordre : one-hot.

Côté métier, l'objectif est de détecter une bonne part des clients qui partent sans noyer les conseillers sous les appels : nous optimiserons le **F1** de la classe 1 et surveillerons précision et rappel.

## Étape 2 — Séparer, préparer, comparer

On met de côté 20 % des clients (stratifié), puis on compare plusieurs modèles par validation croisée sur l'entraînement uniquement. Tous partagent la même préparation, intégrée au pipeline.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_validate, StratifiedKFold
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

rng = np.random.default_rng(7)
n = 1000
df = pd.DataFrame({
    "anciennete_mois": rng.integers(1, 73, n),
    "abonnement": rng.choice(["essentiel", "standard", "premium"], n, p=[0.5, 0.3, 0.2]),
    "facture_mensuelle": rng.normal(45, 15, n).round(2).clip(10),
    "appels_support": rng.poisson(1.5, n),
    "region": rng.choice(["nord", "sud", "est", "ouest"], n),
})
score = (-0.5 - 0.06 * df["anciennete_mois"] + 0.8 * df["appels_support"]
         + 0.04 * (df["facture_mensuelle"] - 45)
         + df["abonnement"].map({"essentiel": 0.6, "standard": 0.0, "premium": -0.8}))
df["resilie"] = (rng.random(n) < 1 / (1 + np.exp(-score))).astype(int)
df.loc[rng.choice(n, 40, replace=False), "facture_mensuelle"] = np.nan
df.loc[rng.choice(n, 25, replace=False), "region"] = np.nan

X, y = df.drop(columns="resilie"), df["resilie"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

numeriques = ["anciennete_mois", "facture_mensuelle", "appels_support"]
categorielles = ["abonnement", "region"]
preparation = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numeriques),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), categorielles),
])
candidats = {
    "Référence": DummyClassifier(),
    "Logistique": LogisticRegression(),
    "Logistique équilibrée": LogisticRegression(class_weight="balanced"),
    "Arbre (prof. 4)": DecisionTreeClassifier(max_depth=4, random_state=42),
    "Forêt": RandomForestClassifier(n_estimators=200, random_state=42),
    "Forêt contrainte": RandomForestClassifier(n_estimators=200, min_samples_leaf=10,
                                               class_weight="balanced", random_state=42),
}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
print(f"{'modèle':<22} {'exact.':>6} {'rappel':>6} {'F1':>6} {'F1 entr.':>8}")
for nom, clf in candidats.items():
    r = cross_validate(Pipeline([("preparation", preparation), ("clf", clf)]), X_train, y_train,
                       cv=cv, scoring=["accuracy", "recall", "f1"], return_train_score=True)
    print(f"{nom:<22} {r['test_accuracy'].mean():>6.3f} {r['test_recall'].mean():>6.3f} "
          f"{r['test_f1'].mean():>6.3f} {r['train_f1'].mean():>8.3f}")
```

```text
modèle                 exact. rappel     F1 F1 entr.
Référence               0.719  0.000  0.000    0.000
Logistique              0.801  0.542  0.604    0.625
Logistique équilibrée   0.769  0.782  0.656    0.674
Arbre (prof. 4)         0.780  0.502  0.558    0.665
Forêt                   0.790  0.498  0.571    1.000
Forêt contrainte        0.755  0.724  0.624    0.723
```

Lecture du tableau :

- la **référence** atteint environ 72 % d'exactitude sans détecter aucun client qui part : c'est le plancher à battre ;
- la **forêt** a un F1 d'entraînement de 1 mais un F1 de validation bien plus bas : elle surapprend, et ne fait pas mieux que la régression logistique ;
- la **forêt contrainte** (feuilles d'au moins 10 clients, classes pondérées) surapprend beaucoup moins et détecte bien plus de départs, mais son F1 reste inférieur à celui de la régression logistique équilibrée ;
- l'option `class_weight="balanced"` donne plus de poids aux erreurs sur la classe rare pendant l'entraînement : le rappel progresse fortement (environ 78 % des départs détectés contre 54 %), au prix d'une exactitude plus faible, et le F1 est le meilleur ;
- la régression logistique a des scores d'entraînement et de validation proches : pas de surapprentissage notable.

Rien d'étonnant : les données ont été générées par une relation de forme logistique. Sur des données réelles, l'issue n'est pas connue d'avance : c'est pourquoi on compare.

## Étape 3 — Régler, puis évaluer une seule fois

On règle la régression logistique, plus simple et meilleure en validation croisée, par recherche sur grille de `C` et `class_weight`, toujours sur l'entraînement. Puis, et seulement puis, on évalue le modèle retenu sur le test. On mesure aussi l'intérêt d'un ciblage : si l'on ne contacte que les 40 clients les plus à risque, combien partent réellement ?

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report

rng = np.random.default_rng(7)
n = 1000
df = pd.DataFrame({
    "anciennete_mois": rng.integers(1, 73, n),
    "abonnement": rng.choice(["essentiel", "standard", "premium"], n, p=[0.5, 0.3, 0.2]),
    "facture_mensuelle": rng.normal(45, 15, n).round(2).clip(10),
    "appels_support": rng.poisson(1.5, n),
    "region": rng.choice(["nord", "sud", "est", "ouest"], n),
})
score = (-0.5 - 0.06 * df["anciennete_mois"] + 0.8 * df["appels_support"]
         + 0.04 * (df["facture_mensuelle"] - 45)
         + df["abonnement"].map({"essentiel": 0.6, "standard": 0.0, "premium": -0.8}))
df["resilie"] = (rng.random(n) < 1 / (1 + np.exp(-score))).astype(int)
df.loc[rng.choice(n, 40, replace=False), "facture_mensuelle"] = np.nan
df.loc[rng.choice(n, 25, replace=False), "region"] = np.nan

X, y = df.drop(columns="resilie"), df["resilie"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
preparation = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
     ["anciennete_mois", "facture_mensuelle", "appels_support"]),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")),
     ["abonnement", "region"]),
])
modele = Pipeline([("preparation", preparation), ("clf", LogisticRegression())])
grille = {"clf__C": [0.01, 0.1, 1, 10], "clf__class_weight": [None, "balanced"]}
recherche = GridSearchCV(modele, grille, scoring="f1",
                         cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42))
recherche.fit(X_train, y_train)
print("Réglages retenus :", recherche.best_params_)
print("F1 validation croisée :", round(recherche.best_score_, 3))

# Verdict final : une seule évaluation sur le test
pred = recherche.predict(X_test)
print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, target_names=["reste", "résilie"]))

meilleur = recherche.best_estimator_
noms = meilleur.named_steps["preparation"].get_feature_names_out()
coefs = pd.Series(meilleur.named_steps["clf"].coef_[0], index=noms).sort_values()
print(coefs.round(2))

# Ciblage : les 40 clients du test les plus à risque
risque = pd.Series(recherche.predict_proba(X_test)[:, 1], index=X_test.index)
top40 = risque.sort_values(ascending=False).head(40).index
print("Départs parmi les 40 clients les plus à risque :", y_test.loc[top40].sum(),
      "| attendu au hasard :", round(40 * y_test.mean(), 1))
```

```text
Réglages retenus : {'clf__C': 1, 'clf__class_weight': 'balanced'}
F1 validation croisée : 0.656
[[106  38]
 [  9  47]]
              precision    recall  f1-score   support

       reste       0.92      0.74      0.82       144
     résilie       0.55      0.84      0.67        56

    accuracy                           0.77       200
   macro avg       0.74      0.79      0.74       200
weighted avg       0.82      0.77      0.78       200

num__anciennete_mois        -1.31
cat__abonnement_premium     -0.83
cat__region_ouest           -0.19
cat__region_est             -0.06
cat__region_sud              0.04
cat__abonnement_standard     0.09
cat__region_nord             0.21
num__facture_mensuelle       0.63
cat__abonnement_essentiel    0.74
num__appels_support          0.86
dtype: float64
Départs parmi les 40 clients les plus à risque : 28 | attendu au hasard : 11.2
```

## Étape 4 — Interpréter et présenter

**Performance.** Sur les 200 clients du test, jamais utilisés auparavant, le modèle détecte 47 des 56 clients qui résilient (rappel de 0,84). En contrepartie, 38 clients fidèles sont signalés à tort : un peu plus d'un client contacté sur deux part réellement (précision de 0,55). Le F1 de test (0,67) est cohérent avec celui de la validation croisée : l'estimation était fiable. Rappelons que la référence ne détectait aucun départ.

**Variables.** Les variables numériques étant standardisées, leurs coefficients sont comparables entre eux ; ceux des catégories, codées 0/1, se lisent à part :

- l'**ancienneté** a le coefficient le plus grand en valeur absolue, et négatif : plus un client est ancien, moins il résilie ;
- le nombre d'**appels au support** est le signal de départ le plus fort ;
- la **facture mensuelle** pousse aussi vers la résiliation ;
- la formule **premium** est associée à moins de résiliations, la formule **essentiel** à davantage ;
- les coefficients des **régions** sont faibles : cette variable n'apporte presque rien (dans nos données simulées, elle n'intervient d'ailleurs pas dans la génération de la cible).

Ces liens sont des **associations**, pas des causes : un client qui appelle souvent le support a peut-être un problème technique, et c'est lui qu'il faudrait traiter.

**Ciblage.** Parmi les 40 clients du test jugés les plus à risque, 28 ont réellement résilié, contre environ 11 attendus avec un choix au hasard : classer les clients par probabilité est déjà très utile, quel que soit le seuil.

**Décision.** Le seuil de 0,5 avec `class_weight="balanced"` favorise le rappel. Avec peu de conseillers, il faudra relever le seuil : ce réglage se fait sur des données de validation, avec l'équipe métier, en chiffrant le coût de chaque type d'erreur.

**Limites à annoncer.** Données simulées et peu nombreuses ; modèle à surveiller dans le temps, car les comportements évoluent (**dérive** des données).

## À retenir

- Un projet commence par l'exploration et la définition d'une métrique alignée sur le besoin métier.
- Toute la préparation vit dans le pipeline ; toutes les comparaisons et tous les réglages se font par validation croisée sur l'entraînement.
- Comparez toujours à une référence et surveillez l'écart entre scores d'entraînement et de validation.
- Le test donne un verdict unique, rapporté tel quel, avec la matrice de confusion.
- Un modèle se présente avec ses performances, ses variables influentes, ses limites et le choix du seuil.

## Pour aller plus loin

### Défi 1 — Une variable trop belle

Un collègue propose d'ajouter la colonne `nb_jours_depuis_derniere_facture`, qui améliore le F1 de validation croisée de 0,66 à 0,97. Il précise que, pour les clients qui ont résilié, ce compteur continue d'augmenter puisqu'ils ne sont plus facturés. Faut-il l'ajouter ?

```solution-text
Non. Cette valeur n'existe qu'APRÈS la résiliation : elle contient la réponse. C'est une
fuite de données par la cible (target leakage), et le score de 0,97 est illusoire.
Pour chaque variable, demandez-vous : « serait-elle disponible, telle quelle, au moment
de la prédiction ? ». Un gain spectaculaire et soudain est en soi un signal d'alerte.
```

### Défi 2 — Ne contacter que 40 clients

Les conseillers ne peuvent appeler que 40 clients parmi les 200 du test, alors que le modèle en signale 85. Comment utiliser le modèle ? Et comment ce choix aurait-il dû être préparé dans un vrai projet ?

```solution-text
On CLASSE les clients selon leur probabilité de résiliation (predict_proba) et l'on
contacte les 40 premiers : l'étape 3 montre que ce ciblage touche 28 départs réels,
contre environ 11 au hasard. Dans un vrai projet, ce choix se prépare sur des données de
validation (cross_val_predict(..., method="predict_proba") sur l'entraînement), avec le
coût d'un appel et la valeur d'un client retenu ; le test ne fait que confirmer.
```
"""

QUIZ_M5 = [
    ("single", "Un modèle obtient 0,99 en entraînement et 0,80 en validation croisée. Quel diagnostic ?", None,
     ["Biais élevé (sous-apprentissage)", "Variance élevée (surapprentissage)", "Fuite de données certaine", "Modèle idéal"], [1],
     "Un score d'entraînement très supérieur au score de validation indique que le modèle s'est adapté aux particularités de ses données d'entraînement : c'est une variance élevée, autrement dit du surapprentissage."),
    ("single", "Dans une validation croisée à 5 blocs, combien de fois chaque observation sert-elle à l'évaluation ?", None,
     ["0", "1", "4", "5"], [1],
     "Chaque observation appartient à un seul bloc : elle est évaluée une fois (quand son bloc sert de validation) et utilisée 4 fois pour l'entraînement."),
    ("multiple", "Quelles pratiques sont correctes ?", None,
     ["Faire la validation croisée sur l'ensemble d'entraînement uniquement",
      "Placer la standardisation dans le pipeline évalué par validation croisée",
      "Choisir max_depth d'après le score sur l'ensemble de test",
      "Utiliser StratifiedKFold pour une classification déséquilibrée"], [0, 1, 3],
     "La validation croisée se fait sur l'entraînement, avec un pipeline pour refaire la préparation dans chaque bloc, et une stratification en classification. Choisir un hyperparamètre sur le test le transforme en ensemble de validation et rend son score optimiste."),
    ("single", "Que renvoie cross_val_score(modele, X, y, cv=5) ?", None,
     ["Un seul score moyen", "Un tableau de 5 scores, un par bloc", "Le modèle entraîné", "Les prédictions pour chaque observation"], [1],
     "cross_val_score renvoie un tableau de k scores, un par bloc de validation. On en calcule ensuite la moyenne et l'écart-type."),
    ("single", "Combien d'entraînements réalise GridSearchCV avec la grille {\"C\": [0.1, 1, 10], \"class_weight\": [None, \"balanced\"]} et cv=5, sans compter le réentraînement final ?", None,
     ["6", "10", "15", "30"], [3],
     "La grille compte 3 × 2 = 6 combinaisons, chacune évaluée sur 5 blocs : 30 entraînements. Avec refit=True (par défaut), un 31e entraînement réentraîne le meilleur modèle sur tout l'entraînement."),
    ("single", "Dans GridSearchCV, comment nommer le paramètre C de l'étape \"clf\" d'un pipeline ?", None,
     ["C", "clf.C", "clf__C", "clf_C"], [2],
     "Les hyperparamètres d'un pipeline se désignent par etape__parametre, avec deux tirets bas : clf__C."),
    ("true_false", "Après GridSearchCV(..., refit=True).fit(X_train, y_train), recherche.predict utilise le meilleur modèle réentraîné sur tout X_train.", None,
     ["Vrai", "Faux"], [0],
     "Avec refit=True (valeur par défaut), le meilleur jeu d'hyperparamètres est réentraîné sur l'ensemble d'entraînement complet ; ce modèle est best_estimator_, utilisé par predict et score."),
    ("single", "Pourquoi best_score_ est-il légèrement optimiste ?", None,
     ["Parce qu'il est calculé sur le test", "Parce que c'est le meilleur de plusieurs essais, qui profite un peu de la chance",
      "Parce qu'il est calculé sur les données d'entraînement", "Il ne l'est pas"], [1],
     "En retenant le maximum parmi de nombreuses combinaisons, on sélectionne aussi un peu de bruit favorable. Un test indépendant, ou une validation croisée imbriquée, corrige cet optimisme."),
    ("single", "Sur une courbe d'apprentissage, les scores d'entraînement et de validation se rejoignent à 0,70, loin de l'objectif. Que faire ?", None,
     ["Collecter beaucoup plus de données", "Augmenter la régularisation",
      "Utiliser un modèle plus flexible ou de meilleures variables", "Réduire la taille de l'ensemble d'entraînement"], [2],
     "Des courbes rejointes à un niveau insuffisant traduisent un biais élevé : plus de données n'aidera guère. Il faut augmenter la capacité du modèle (modèle plus flexible, moins de régularisation) ou enrichir les variables."),
    ("multiple", "Dans le mini-projet, pourquoi l'option class_weight=\"balanced\" a-t-elle amélioré le F1 ?", None,
     ["Elle donne plus de poids aux erreurs sur la classe rare pendant l'entraînement",
      "Elle augmente le rappel de la classe « résilie »",
      "Elle supprime les clients fidèles des données",
      "Elle améliore toujours l'exactitude"], [0, 1],
     "La pondération pénalise davantage les erreurs sur la classe minoritaire : le modèle signale plus de clients à risque, le rappel monte et, ici, le F1 aussi. Aucune donnée n'est supprimée, et l'exactitude a au contraire baissé."),
]
