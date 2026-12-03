"""Contenu de la formation « Machine Learning » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content machine_learning`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (scikit-learn 1.9,
NumPy 2.x, pandas 3.x), ```solution-python pour les corrections (affichées repliées).
Chaque bloc est autonome : il crée ses données (ou charge un jeu intégré à scikit-learn,
sans téléchargement) et fixe random_state / la graine, afin d'être exécuté et vérifié seul.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("machine_learning_m3_m5", _Path(__file__).with_name("machine_learning_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "machine-learning",
    "title": "Machine Learning",
    "subtitle": "Entraîner et évaluer des modèles prédictifs.",
    "description": (
        "Cette formation vous apprend à construire des modèles prédictifs fiables avec scikit-learn, "
        "de la préparation des données jusqu'à l'évaluation finale. Vous entraînerez des régressions "
        "linéaires et logistiques, des arbres de décision et des forêts aléatoires, en appliquant une "
        "méthode rigoureuse : séparation entraînement/test, pipelines sans fuite de données, validation "
        "croisée et métriques adaptées. Chaque leçon propose des exemples exécutés et des exercices corrigés, "
        "chaque module se termine par un quiz noté sur 20, et un mini-projet complet conclut le parcours."
    ),
    "category": "Data Science",
    "category_slug": "data-science",
    "topic": "Machine Learning",
    "cover_label": "ML",
    "level": "intermediaire",
    "duration_minutes": 900,
    "objectives": [
        "Préparer des données : séparation entraînement/test, valeurs manquantes, encodage, mise à l'échelle et pipelines",
        "Entraîner régressions (linéaire, polynomiale, régularisée, logistique) et arbres de décision",
        "Évaluer avec des métriques adaptées et la validation croisée, et éviter le surapprentissage",
    ],
    "prerequisites": [
        "Pandas (DataFrame, sélection, valeurs manquantes)",
        "Statistiques pour la data (moyenne, écart-type, corrélation)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 33,
}

# ---------------------------------------------------------------------------
# Module 1 — Les bases du Machine Learning
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Programmer ou apprendre ?

Dans un programme classique, vous écrivez vous-même les règles : « si la surface dépasse 60 m², ajouter tant d'euros au loyer ». Cette approche fonctionne tant que les règles sont simples et connues. Mais comment écrire à la main les règles qui distinguent un courriel frauduleux d'un courriel légitime, ou qui estiment le prix d'un logement à partir d'une dizaine de caractéristiques ?

Le **Machine Learning** (*apprentissage automatique*) renverse la démarche : au lieu de fournir les règles, vous fournissez des **exemples** dont vous connaissez la réponse, et un algorithme **apprend** une fonction qui relie les caractéristiques à la réponse. Une fois entraînée, cette fonction, appelée **modèle**, sait produire une réponse pour des exemples qu'elle n'a jamais vus.

| Programmation classique | Machine Learning |
|---|---|
| Données + règles écrites à la main → réponses | Données + réponses connues → règles apprises (le modèle) |
| Les règles sont lisibles et exactes | Le modèle est une approximation, qui commet des erreurs |
| Adaptée aux problèmes bien définis | Adaptée aux problèmes où les règles sont difficiles à écrire |

> Un modèle de Machine Learning ne « comprend » rien : il repère des régularités statistiques dans les exemples. S'ils sont biaisés, incomplets ou mal mesurés, le modèle le sera aussi.

## Le vocabulaire indispensable

Prenons un tableau de logements, une ligne par logement :

| surface (m²) | pièces | quartier | loyer (€) |
|---|---|---|---|
| 30 | 1 | centre | 620 |
| 45 | 2 | gare | 800 |
| 60 | 3 | centre | 980 |

- Chaque ligne est une **observation** (on dit aussi *échantillon*, en anglais *sample*).
- Les colonnes utilisées pour prédire sont les **variables explicatives** (*features*) : surface, pièces, quartier. On les range dans une matrice notée **X**.
- La colonne à prédire est la **cible** (*target*), notée **y** : ici, le loyer. Quand la cible est une catégorie, on parle aussi d'**étiquette** (*label*).
- **Entraîner** (*fit*) un modèle, c'est ajuster ses paramètres internes pour que ses prédictions collent aux exemples.
- **Prédire** (*predict*), c'est appliquer le modèle entraîné à de nouvelles observations.

## Les grandes familles de problèmes

| Famille | Ce que l'on dispose | Exemple | Sortie |
|---|---|---|---|
| **Régression** (supervisé) | X et une cible numérique | Estimer un loyer, une consommation électrique | Un nombre |
| **Classification** (supervisé) | X et une cible catégorielle | Courriel frauduleux ou non, espèce d'une fleur | Une classe |
| **Clustering** (non supervisé) | X seulement | Regrouper des clients aux comportements proches | Un numéro de groupe |
| **Réduction de dimension** (non supervisé) | X seulement | Résumer 30 variables en 2 pour les visualiser | De nouvelles variables |

On parle d'apprentissage **supervisé** quand chaque exemple d'entraînement est accompagné de la bonne réponse : la cible « supervise » l'apprentissage. Cette formation porte sur l'apprentissage supervisé, qui couvre la grande majorité des usages en entreprise : régression et classification.

> Le mot « régression » prête à confusion : la *régression logistique*, que vous verrez au module 4, est un modèle de **classification**. Retenez que c'est la **nature de la cible** (nombre ou catégorie) qui définit le problème.

## scikit-learn et son interface commune

**scikit-learn** est la bibliothèque Python de référence pour le Machine Learning « classique » (hors réseaux de neurones profonds). Elle s'appuie sur NumPy et accepte directement des DataFrame pandas. Sa force : tous les modèles, appelés **estimateurs**, partagent la même interface.

| Méthode | Rôle |
|---|---|
| `fit(X, y)` | entraîne le modèle sur les exemples |
| `predict(X)` | renvoie les prédictions pour de nouvelles observations |
| `score(X, y)` | renvoie une mesure de qualité (R² en régression, exactitude en classification) |

Les conventions de forme sont toujours les mêmes : `X` est un tableau à **deux dimensions** (une ligne par observation, une colonne par variable) et `y` un tableau à **une dimension** (une valeur par observation).

## Un premier modèle en quelques lignes

Voici cinq logements dont on connaît la surface et le loyer. Un modèle de **régression linéaire** cherche la droite qui passe au plus près de ces points (vous l'étudierez en détail au module 3).

```python
import numpy as np
from sklearn.linear_model import LinearRegression

surfaces = np.array([[30], [45], [60], [75], [90]])  # X : 5 observations, 1 variable
loyers = np.array([620, 800, 980, 1150, 1340])       # y : la cible

modele = LinearRegression()
modele.fit(surfaces, loyers)
print(modele.predict([[50], [100]]))
print(modele.score(surfaces, loyers))
```

```text
[ 858.66666667 1455.33333333]
0.9997815776335497
```

Remarquez les doubles crochets : `[[30], [45], …]` est un tableau de 5 lignes et 1 colonne, la forme attendue pour `X`. Le modèle prédit environ 859 € pour 50 m². Le score affiché est le **R²** (coefficient de détermination) : 1 signifie un ajustement parfait. Mais attention, il est mesuré ici sur les exemples mêmes qui ont servi à l'entraînement : il ne dit rien de la qualité des prédictions sur de **nouveaux** logements. C'est tout l'enjeu de la leçon suivante.

## Changer de modèle sans changer de code

Grâce à l'interface commune, essayer un autre algorithme ne demande de modifier qu'une ligne. Voici un classifieur des **k plus proches voisins** (*k-nearest neighbors*, KNN) appliqué au jeu de données **Iris**, fourni avec scikit-learn : 150 fleurs décrites par 4 mesures (longueur et largeur des sépales et des pétales), réparties en 3 espèces.

```python
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()
X, y = iris.data, iris.target
print(X.shape, y.shape)
print(iris.feature_names)
print(iris.target_names)

modele = KNeighborsClassifier(n_neighbors=5)
modele.fit(X, y)
fleur = [[5.0, 3.4, 1.5, 0.2]]
print(modele.predict(fleur), iris.target_names[modele.predict(fleur)])
```

```text
(150, 4) (150,)
['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
['setosa' 'versicolor' 'virginica']
[0] ['setosa']
```

Les classes sont codées par des entiers (0, 1, 2) ; `target_names` donne leur nom. Pour classer la nouvelle fleur, le KNN cherche les 5 fleurs les plus proches dans l'espace des 4 mesures et retient l'espèce majoritaire parmi elles.

## À retenir

- Le Machine Learning apprend une fonction à partir d'**exemples** au lieu de règles écrites à la main.
- **X** contient les variables explicatives (2 dimensions), **y** la cible (1 dimension).
- **Régression** : cible numérique ; **classification** : cible catégorielle. C'est la cible qui décide.
- Dans scikit-learn, tous les estimateurs partagent `fit`, `predict` et `score`.
- Un score mesuré sur les données d'entraînement ne prouve pas que le modèle prédit bien de nouveaux cas.

## Exercices

### Exercice 1 — Régression ou classification ?

Pour chaque besoin, indiquez s'il s'agit d'une régression, d'une classification ou d'un problème non supervisé : (a) prévoir le nombre de visiteurs d'un site demain ; (b) décider si un client va résilier son abonnement ; (c) répartir des articles de blog en groupes de sujets proches, sans catégories prédéfinies ; (d) estimer la note sur 20 d'un étudiant ; (e) reconnaître le chiffre manuscrit d'une image.

```solution-text
(a) Régression : la cible est un nombre (de visiteurs).
(b) Classification binaire : deux classes, « résilie » ou « reste ».
(c) Non supervisé (clustering) : aucune cible n'est fournie, on cherche des groupes.
(d) Régression : la note est un nombre. On pourrait la transformer en classification
    (« admis » / « non admis »), mais ce serait un autre problème.
(e) Classification à 10 classes (les chiffres 0 à 9), même si les classes s'écrivent
    avec des chiffres : ce sont des catégories, pas des quantités.
```

### Exercice 2 — Votre première prédiction

Le tableau suivant donne la consommation d'électricité mensuelle (kWh) de logements selon leur surface : 20 m² → 110 kWh, 40 m² → 190, 60 m² → 260, 80 m² → 350, 100 m² → 420. Entraînez une régression linéaire et prédisez la consommation d'un logement de 70 m².

```solution-python
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[20], [40], [60], [80], [100]])
y = np.array([110, 190, 260, 350, 420])

modele = LinearRegression().fit(X, y)
print(modele.predict([[70]]))
```

```text
[305.]
```

`fit` renvoie le modèle lui-même : on peut donc enchaîner `LinearRegression().fit(X, y)` sur une seule ligne.

### Exercice 3 — Les formes de X et y

Avec le jeu Iris, affichez le nombre de fleurs de chaque espèce (indice : `np.bincount`) et la forme de la matrice obtenue en ne gardant que les deux mesures des pétales (colonnes 2 et 3).

```solution-python
import numpy as np
from sklearn.datasets import load_iris

X, y = load_iris(return_X_y=True)
print(np.bincount(y))
X_petales = X[:, 2:4]
print(X_petales.shape)
```

```text
[50 50 50]
(150, 2)
```

Les trois espèces sont représentées à parts égales (50 fleurs chacune). `return_X_y=True` renvoie directement le couple `(X, y)`.
"""

M1_L2 = r"""
## Pourquoi mettre des données de côté ?

L'objectif d'un modèle n'est pas de bien prédire les exemples qu'il a déjà vus, mais de **généraliser** : bien prédire de nouveaux cas. Évaluer un modèle sur ses données d'entraînement revient à noter un élève sur les exercices exacts qu'il a corrigés en classe : il peut les avoir appris par cœur sans rien comprendre.

Le classifieur KNN avec un seul voisin (`n_neighbors=1`) illustre ce piège de façon spectaculaire : pour une fleur déjà vue, son plus proche voisin est… elle-même, donc la prédiction est toujours juste.

```python
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)
modele = KNeighborsClassifier(n_neighbors=1).fit(X, y)
print("Score sur les données d'entraînement :", modele.score(X, y))
```

```text
Score sur les données d'entraînement : 1.0
```

Un score de 100 % qui ne prouve rien. La solution consiste à **séparer** les données en deux parties avant tout :

- l'**ensemble d'entraînement** (*train set*), sur lequel le modèle apprend ;
- l'**ensemble de test** (*test set*), mis de côté et utilisé **une seule fois**, à la fin, pour estimer la performance sur des données nouvelles.

## train_test_split

La fonction `train_test_split` mélange les observations puis les répartit aléatoirement.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
print(X_train.shape, X_test.shape)
print(y_train.shape, y_test.shape)
```

```text
(112, 4) (38, 4)
(112,) (38,)
```

- `test_size=0.25` réserve 25 % des observations au test (de 20 à 30 % est un choix courant ; avec beaucoup de données, une proportion plus faible suffit).
- `random_state=42` fixe la graine du mélange : la séparation est **reproductible**, ce qui est indispensable pour comparer des modèles ou refaire une analyse. La valeur 42 n'a rien de spécial ; l'important est de la fixer.
- L'ordre de retour est toujours `X_train, X_test, y_train, y_test`.

## Garder les proportions avec stratify

En classification, un tirage purement aléatoire peut déséquilibrer les classes entre entraînement et test, surtout quand une classe est rare. L'option `stratify=y` impose les **mêmes proportions de classes** dans les deux parties.

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
_, _, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0)
print("Sans stratify :", np.bincount(y_tr), np.bincount(y_te))
_, _, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
print("Avec stratify :", np.bincount(y_tr), np.bincount(y_te))
```

```text
Sans stratify : [37 34 41] [13 16  9]
Avec stratify : [37 37 38] [13 13 12]
```

Avec `stratify`, chaque espèce représente environ un tiers de chaque partie, comme dans le jeu complet. Prenez l'habitude de stratifier systématiquement en classification.

## Travailler avec un DataFrame

En pratique, vos données arrivent souvent sous forme de DataFrame pandas. scikit-learn l'accepte tel quel, et `train_test_split` conserve les index et les noms de colonnes.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

df = load_iris(as_frame=True).frame
print(df.columns.tolist())

X = df.drop(columns="target")
y = df["target"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print(type(X_train).__name__, X_train.shape, X_test.shape)
print(y_test.value_counts().sort_index().tolist())
```

```text
['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)', 'target']
DataFrame (120, 4) (30, 4)
[10, 10, 10]
```

`df.drop(columns="target")` donne toutes les colonnes sauf la cible : c'est la façon la plus sûre de construire `X`, sans risque d'y laisser la réponse.

## La règle d'or : le test ne sert qu'à la fin

L'ensemble de test simule l'avenir : des données que personne n'a encore vues. Il perd cette valeur dès que l'on s'en sert pour prendre une décision. Concrètement, il ne doit **jamais** servir à :

- calculer une moyenne, une médiane ou un écart-type utilisé pour préparer les données ;
- choisir les variables, le modèle ou ses réglages ;
- revenir modifier le modèle après avoir vu le score de test, puis réévaluer.

Toute information du test qui influence l'entraînement constitue une **fuite de données** (*data leakage*) : le score obtenu devient trop optimiste. Les modules 2 et 5 vous donneront les outils pour l'éviter : les **pipelines** et la **validation croisée**.

> Pour comparer plusieurs modèles ou réglages, il faut donc une troisième source d'évaluation : un **ensemble de validation** découpé dans l'entraînement, ou mieux, la validation croisée. Le test reste réservé au verdict final.

## Le cas des données temporelles

Le mélange aléatoire suppose que les observations sont indépendantes et que l'ordre n'a pas d'importance. Pour des données qui évoluent dans le temps (ventes, trafic, cours de bourse), mélanger revient à entraîner le modèle avec des informations du futur. On sépare alors **chronologiquement** : les périodes anciennes pour l'entraînement, les plus récentes pour le test. `train_test_split(..., shuffle=False)` conserve l'ordre, et scikit-learn propose `TimeSeriesSplit` pour la validation croisée temporelle.

## À retenir

- On évalue un modèle sur des données qu'il n'a **pas vues** pendant l'entraînement.
- `train_test_split(X, y, test_size=..., random_state=...)` renvoie `X_train, X_test, y_train, y_test`.
- Fixez `random_state` pour des résultats reproductibles ; utilisez `stratify=y` en classification.
- L'ensemble de test ne sert qu'**une fois**, à la fin ; s'en servir pour décider crée une fuite de données.
- Pour des données temporelles, séparez dans l'ordre chronologique.

## Exercices

### Exercice 1 — Une séparation 70/30

Avec le jeu `load_breast_cancer` (tumeurs du sein, 2 classes), séparez les données avec 30 % de test, stratifiées et reproductibles, puis affichez la proportion de la classe 1 dans l'entraînement et dans le test, arrondie à 3 décimales.

```solution-python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)
print(X_train.shape, X_test.shape)
print(round(y_train.mean(), 3), round(y_test.mean(), 3), round(y.mean(), 3))
```

```text
(398, 30) (171, 30)
0.628 0.626 0.627
```

La moyenne d'une cible 0/1 est la proportion de 1. Grâce à `stratify`, elle est quasiment identique dans les trois cas.

### Exercice 2 — Repérer la fuite

Un analyste écrit : « J'ai calculé la moyenne de chaque colonne sur tout le jeu de données pour remplacer les valeurs manquantes, puis j'ai séparé entraînement et test. » Où est le problème et comment le corriger ?

```solution-text
La moyenne a été calculée en incluant les observations de test : de l'information du test
a influencé la préparation des données d'entraînement (fuite de données). L'effet est
souvent faible pour une simple moyenne, mais le principe est faux et devient grave avec
des traitements plus puissants (sélection de variables, par exemple).
Correction : séparer d'abord, calculer la moyenne sur X_train uniquement, puis appliquer
cette même valeur à X_train et à X_test. Les pipelines du module 2 font cela automatiquement.
```

### Exercice 3 — Séparation chronologique

On dispose de 10 mois de ventes, dans l'ordre. Séparez-les de façon à garder les 8 premiers mois pour l'entraînement et les 2 derniers pour le test.

```solution-python
import numpy as np
from sklearn.model_selection import train_test_split

mois = np.arange(1, 11).reshape(-1, 1)
ventes = np.array([120, 130, 128, 140, 152, 150, 161, 170, 168, 180])
X_train, X_test, y_train, y_test = train_test_split(mois, ventes, test_size=0.2, shuffle=False)
print(X_train.ravel(), X_test.ravel())
print(y_test)
```

```text
[1 2 3 4 5 6 7 8] [ 9 10]
[168 180]
```

Avec `shuffle=False`, les 20 % de test sont les dernières lignes : le modèle sera évalué sur une période postérieure à celle de l'entraînement, comme dans la réalité.
"""

M1_L3 = r"""
## Le déroulé d'un projet de Machine Learning

Quel que soit le modèle, un projet supervisé suit presque toujours les mêmes étapes :

| Étape | Question | Outil scikit-learn |
|---|---|---|
| 1. Définir le problème | Que prédit-on ? Quelle erreur est acceptable ? | — |
| 2. Séparer | Quelles données réserver au verdict final ? | `train_test_split` |
| 3. Établir une référence | Quel score obtient une méthode naïve ? | `DummyClassifier`, `DummyRegressor` |
| 4. Préparer et entraîner | Quel prétraitement, quel modèle ? | transformateurs, `Pipeline`, `fit` |
| 5. Comparer et régler | Quel modèle, quels réglages ? | validation croisée, `GridSearchCV` |
| 6. Évaluer une fois | Que vaut le modèle retenu sur le test ? | `score`, métriques |

Cette leçon parcourt les étapes 2, 3, 4 et 6 sur un exemple simple. Les modules suivants approfondissent chacune d'elles.

## Une référence naïve : le modèle « bête »

Un score n'a de sens que comparé à quelque chose. Si 95 % des transactions bancaires sont légitimes, un modèle qui répond toujours « légitime » obtient 95 % de bonnes réponses… sans rien avoir appris. Avant tout modèle sérieux, mesurez donc une **référence** (*baseline*).

scikit-learn fournit des modèles volontairement naïfs : `DummyClassifier` (par défaut, il prédit toujours la classe la plus fréquente de l'entraînement) et `DummyRegressor` (il prédit toujours la moyenne de la cible).

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
reference = DummyClassifier(strategy="most_frequent")
reference.fit(X_train, y_train)
print(reference.predict(X_test[:5]))
print("Exactitude de la référence :", round(reference.score(X_test, y_test), 3))
```

```text
[0 0 0 0 0]
Exactitude de la référence : 0.316
```

Avec trois classes équilibrées, répondre toujours la même espèce donne environ une bonne réponse sur trois. Tout modèle utile doit faire nettement mieux.

## Les k plus proches voisins

L'algorithme KNN est l'un des plus intuitifs. Il ne construit pas de formule pendant l'entraînement : `fit` se contente de mémoriser les exemples. Pour prédire une nouvelle observation, il :

1. calcule sa **distance** (par défaut, la distance euclidienne) à toutes les observations d'entraînement ;
2. retient les `k` plus proches (`n_neighbors`) ;
3. en classification, renvoie la classe **majoritaire** parmi ces voisins ; en régression (`KNeighborsRegressor`), la **moyenne** de leurs cibles.

Comme il repose sur des distances, le KNN est sensible à l'**échelle** des variables : une variable exprimée en milliers écrase une variable exprimée en unités. Les mesures d'Iris sont toutes en centimètres et du même ordre de grandeur ; ce ne sera pas toujours le cas (module 2).

## Entraîner et évaluer

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
predictions = knn.predict(X_test)
print(predictions[:10])
print(y_test[:10])
print("Bonnes réponses :", (predictions == y_test).sum(), "sur", len(y_test))
print("Exactitude :", round(knn.score(X_test, y_test), 3))
```

```text
[0 1 1 1 0 1 2 2 2 2]
[0 1 1 1 0 1 2 2 2 2]
Bonnes réponses : 37 sur 38
Exactitude : 0.974
```

Pour un classifieur, `score` renvoie l'**exactitude** (*accuracy*) : la proportion de prédictions correctes. 37 bonnes réponses sur 38, contre environ un tiers pour la référence : le modèle a réellement appris quelque chose. Le module 4 vous montrera que l'exactitude ne suffit pas toujours.

## Paramètres et hyperparamètres

Il faut distinguer deux sortes de réglages :

- les **paramètres** sont appris par `fit` à partir des données (par exemple la pente et l'ordonnée à l'origine d'une régression linéaire) ;
- les **hyperparamètres** sont choisis **par vous**, avant l'entraînement, et passés au constructeur : `n_neighbors=5`, `max_depth=3`…

Le choix des hyperparamètres change fortement le comportement du modèle. Observons l'effet de `k` sur les scores d'entraînement et de test :

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print(" k   entraînement   test")
for k in [1, 3, 5, 15, 50]:
    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train, y_train)
    print(f"{k:>2}   {knn.score(X_train, y_train):.3f}          {knn.score(X_test, y_test):.3f}")
```

```text
 k   entraînement   test
 1   1.000          0.947
 3   0.955          0.974
 5   0.973          0.974
15   0.982          0.947
50   0.911          0.895
```

- Avec `k = 1`, le score d'entraînement est parfait : le modèle colle à chaque exemple, y compris aux cas atypiques. C'est le signe d'un risque de **surapprentissage** (*overfitting*).
- Avec `k = 50`, le modèle consulte un tiers des fleurs d'entraînement pour chaque prédiction : il devient trop grossier et les deux scores baissent. C'est du **sous-apprentissage** (*underfitting*).
- Entre les deux, une zone de bon compromis.

> Attention : choisir `k` en regardant le score de **test**, comme on est tenté de le faire avec ce tableau, serait une fuite de données. Ce tableau sert ici à comprendre le phénomène ; au module 5, vous choisirez `k` par validation croisée sur l'entraînement uniquement.

## Prédire pour de nouvelles observations

Une fois le modèle retenu, on l'utilise sur des données nouvelles, qui doivent avoir **exactement les mêmes colonnes, dans le même ordre**, que les données d'entraînement. En classification, `predict_proba` donne en plus la proportion de voisins de chaque classe.

```python
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()
knn = KNeighborsClassifier(n_neighbors=5).fit(iris.data, iris.target)
nouvelles = [[6.1, 2.8, 4.7, 1.2], [6.3, 2.8, 4.9, 1.7]]
print(iris.target_names[knn.predict(nouvelles)])
print(knn.predict_proba(nouvelles))
```

```text
['versicolor' 'virginica']
[[0.  1.  0. ]
 [0.  0.2 0.8]]
```

La seconde fleur est un cas limite : ses voisins sont partagés entre deux espèces. Les probabilités permettent de repérer ces prédictions incertaines.

## À retenir

- Un projet suit les étapes : définir, séparer, référence, préparer et entraîner, comparer et régler, évaluer une fois.
- Mesurez toujours une **référence naïve** (`DummyClassifier`, `DummyRegressor`) avant de juger un modèle.
- Le KNN prédit à partir des `k` observations les plus proches ; il est sensible à l'échelle des variables.
- Les **paramètres** sont appris par `fit` ; les **hyperparamètres** sont choisis avant l'entraînement.
- Un écart important entre score d'entraînement et score de test signale un surapprentissage.

## Exercices

### Exercice 1 — Référence en régression

Avec `load_diabetes` (une mesure de progression d'un diabète à un an, à prédire à partir de 10 variables), séparez les données (20 % de test, `random_state=42`) et calculez le score R² d'un `DummyRegressor` sur le test, arrondi à 3 décimales. Quelle valeur prédit-il ?

```solution-python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyRegressor

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
reference = DummyRegressor().fit(X_train, y_train)
print(round(reference.score(X_test, y_test), 3))
print(reference.predict(X_test[:3]).round(1), round(y_train.mean(), 1))
```

```text
-0.012
[153.7 153.7 153.7] 153.7
```

Le `DummyRegressor` prédit toujours la moyenne de `y_train`. Son R² sur le test est proche de 0 (ici légèrement négatif) : c'est le niveau « aucune information ». Un modèle utile doit obtenir un R² nettement positif.

### Exercice 2 — KNN en régression

Sur les mêmes données, entraînez un `KNeighborsRegressor` avec 10 voisins et affichez son R² sur le test, arrondi à 3 décimales. Fait-il mieux que la référence ?

```solution-python
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
knn = KNeighborsRegressor(n_neighbors=10).fit(X_train, y_train)
print(round(knn.score(X_test, y_test), 3))
```

```text
0.412
```

Oui : le R² est nettement supérieur à celui de la référence. Les variables de `load_diabetes` sont déjà centrées et mises à la même échelle par scikit-learn, ce qui convient bien au KNN.

### Exercice 3 — Paramètre ou hyperparamètre ?

Classez chaque élément : (a) `n_neighbors` du KNN ; (b) la pente d'une régression linéaire ; (c) `test_size` de `train_test_split` ; (d) les observations mémorisées par un KNN lors de `fit`.

```solution-text
(a) Hyperparamètre : choisi avant l'entraînement et passé au constructeur.
(b) Paramètre : calculé par fit à partir des données.
(c) Ni l'un ni l'autre : c'est un choix de protocole d'évaluation, pas un réglage du modèle.
(d) C'est ce que le modèle « apprend » : pour le KNN, les données d'entraînement elles-mêmes
    tiennent lieu de paramètres.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Préparer les données
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le jeu de données des logements

Les jeux de données intégrés à scikit-learn sont propres ; les vôtres ne le seront pas. Dans ce module, nous utilisons un jeu **fictif** de 200 logements, généré dans chaque exemple avec une graine fixée pour être reproductible : surface (m²), nombre de pièces, quartier et prix (en milliers d'euros). Quelques surfaces sont manquantes, comme dans la réalité.

```python
import numpy as np
import pandas as pd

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

print(df.head())
print(df.shape)
print(df.isna().sum())
```

```text
   surface  pieces quartier   prix
0     84.0       5     gare  276.9
1      NaN       2   periph  124.8
2     24.0       4     gare  130.0
3     22.0       1     gare   94.3
4    101.0       2     gare  322.4
(200, 4)
surface     12
pieces       0
quartier     0
prix         0
dtype: int64
```

La première étape d'un projet est toujours d'**explorer** : dimensions, types, valeurs manquantes, distributions. `isna().sum()` révèle 12 surfaces manquantes.

## Pourquoi les valeurs manquantes posent problème

La plupart des modèles de scikit-learn refusent les valeurs `NaN` (*Not a Number*) : `fit` lève une erreur. Il faut donc décider d'une stratégie.

```python
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([[30.0], [np.nan], [60.0], [75.0]])
y = np.array([620, 800, 980, 1150])
LinearRegression().fit(X, y)
```

```text
ValueError: Input X contains NaN.
```

(Seule la ligne essentielle du message est reproduite ici. La suite du message suggère d'ailleurs d'utiliser un imputeur dans un pipeline, ou un modèle qui accepte nativement les valeurs manquantes.)

| Stratégie | Avantage | Inconvénient |
|---|---|---|
| Supprimer les lignes incomplètes (`dropna`) | Simple | Perd des données ; impossible au moment de prédire un cas incomplet |
| Supprimer la colonne | Simple | Perd une variable peut-être utile |
| **Imputer** : remplacer par une valeur estimée | Garde toutes les lignes | La valeur imputée est une approximation |
| Imputer **et** signaler l'absence | Le modèle peut exploiter le fait qu'une valeur manque | Ajoute des colonnes |

> Une donnée manquante n'est pas toujours due au hasard : un client qui ne renseigne pas son revenu n'est pas un client quelconque. Signaler l'absence permet au modèle d'en tenir compte.

## Imputer avec SimpleImputer

`SimpleImputer` remplace les valeurs manquantes par une statistique de la colonne : `strategy="mean"` (moyenne, par défaut), `"median"` (médiane, robuste aux valeurs extrêmes), `"most_frequent"` (valeur la plus fréquente, utilisable pour des catégories) ou `"constant"` (valeur fixée par `fill_value`).

Comme tout prétraitement, l'imputeur est un **transformateur** avec deux méthodes :

- `fit(X_train)` **apprend** la statistique (ici, la médiane) sur l'entraînement uniquement ;
- `transform(X)` **applique** cette statistique à n'importe quel jeu, entraînement ou test.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer

rng = np.random.default_rng(0)
n = 200
df = pd.DataFrame({
    "surface": rng.uniform(20, 120, n).round(),
    "pieces": rng.integers(1, 6, n),
})
df.loc[rng.choice(n, 12, replace=False), "surface"] = np.nan

X_train, X_test = train_test_split(df, test_size=0.25, random_state=42)
imputeur = SimpleImputer(strategy="median")
imputeur.fit(X_train)
print("Médianes apprises :", imputeur.statistics_)

X_train_ok = imputeur.transform(X_train)
X_test_ok = imputeur.transform(X_test)
print(np.isnan(X_train_ok).sum(), np.isnan(X_test_ok).sum())
```

```text
Médianes apprises : [76.  3.]
0 0
```

Les attributs dont le nom se termine par un tiret bas, comme `statistics_`, sont ceux **appris** pendant `fit`. Ici, la médiane de la surface a été calculée sur les 150 logements d'entraînement, puis réutilisée telle quelle pour le test.

> `fit_transform(X_train)` enchaîne les deux étapes en une seule ligne. Ne l'appelez **jamais** sur le test : on ne réapprend rien sur le test, on se contente de `transform`.

## Signaler l'absence avec add_indicator

L'option `add_indicator=True` ajoute, pour chaque colonne qui contenait des valeurs manquantes à l'entraînement, une colonne 0/1 indiquant si la valeur d'origine manquait.

```python
import numpy as np
from sklearn.impute import SimpleImputer

X_train = np.array([[50.0, 2], [np.nan, 3], [80.0, 4], [65.0, 3]])
imputeur = SimpleImputer(strategy="mean", add_indicator=True)
print(imputeur.fit_transform(X_train))
print(imputeur.transform([[np.nan, 1]]))
```

```text
[[50.  2.  0.]
 [65.  3.  1.]
 [80.  4.  0.]
 [65.  3.  0.]]
[[65.  1.  1.]]
```

La moyenne des surfaces connues (50, 80, 65) vaut 65 : c'est elle qui remplace les absences, y compris dans la nouvelle observation. La troisième colonne vaut 1 là où la surface manquait. La colonne des pièces, complète à l'entraînement, ne reçoit pas d'indicateur.

## Imputer des catégories

Pour une colonne texte, la moyenne n'a pas de sens : on utilise `"most_frequent"` ou une catégorie explicite comme `"inconnu"` avec `strategy="constant"`.

```python
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer

villes = pd.DataFrame({"ville": ["Lyon", "Paris", np.nan, "Lyon", np.nan]})
print(SimpleImputer(strategy="most_frequent").fit_transform(villes).ravel())
print(SimpleImputer(strategy="constant", fill_value="inconnu").fit_transform(villes).ravel())
```

```text
['Lyon' 'Paris' 'Lyon' 'Lyon' 'Lyon']
['Lyon' 'Paris' 'inconnu' 'Lyon' 'inconnu']
```

## Autres vérifications utiles

Avant de modéliser, quelques contrôles évitent de mauvaises surprises :

- **Doublons** : `df.duplicated().sum()` ; une même observation en entraînement et en test fausse l'évaluation.
- **Valeurs aberrantes** : `df.describe()` révèle une surface de 0 m² ou un âge de 250 ans, souvent dus à des erreurs de saisie.
- **Types** : une colonne numérique lue comme du texte (virgule décimale, symbole €) doit être convertie.
- **Cible** : jamais de valeur manquante dans `y` ; on retire ces lignes, on ne les impute pas.
- **Variables suspectes** : une colonne connue seulement *après* l'événement à prédire (la date de résiliation pour prédire une résiliation) donne au modèle la réponse. C'est une autre forme de fuite de données.

## À retenir

- Explorez toujours : `shape`, `head`, `isna().sum()`, `describe()`, `duplicated()`.
- La plupart des modèles refusent les `NaN` : supprimez ou **imputez**.
- Un transformateur **apprend** avec `fit` (sur l'entraînement seul) et **applique** avec `transform` (partout).
- `SimpleImputer` : `mean`, `median`, `most_frequent`, `constant` ; `add_indicator=True` signale les absences.
- Attributs appris : nom terminé par `_` (`statistics_`).

## Exercices

### Exercice 1 — Moyenne ou médiane ?

Une colonne de revenus annuels contient : 21 000, 24 000, 26 000, 28 000, 30 000, 450 000 et une valeur manquante. Calculez les valeurs qui seraient imputées avec `mean` et avec `median`. Laquelle préférer ?

```solution-python
import numpy as np
from sklearn.impute import SimpleImputer

revenus = np.array([[21000], [24000], [26000], [28000], [30000], [450000], [np.nan]])
for strategie in ["mean", "median"]:
    imputeur = SimpleImputer(strategy=strategie).fit(revenus)
    print(strategie, imputeur.statistics_)
```

```text
mean [96500.]
median [27000.]
```

La valeur extrême de 450 000 tire la moyenne vers le haut (96 500, plus que presque tous les revenus observés). La médiane (27 000) reste représentative : préférez-la pour les variables asymétriques.

### Exercice 2 — Appliquer sans réapprendre

On entraîne un imputeur par moyenne sur `[[10], [nan], [30]]`, puis on transforme le jeu de test `[[nan], [100]]`. Quelles valeurs obtient-on ? Vérifiez avec scikit-learn.

```solution-python
import numpy as np
from sklearn.impute import SimpleImputer

imputeur = SimpleImputer(strategy="mean").fit(np.array([[10], [np.nan], [30]]))
print(imputeur.transform(np.array([[np.nan], [100]])).ravel())
```

```text
[ 20. 100.]
```

La moyenne apprise sur l'entraînement vaut 20 ; elle remplace la valeur manquante du test. La valeur 100 du test n'influence rien : `transform` ne recalcule pas la moyenne.

### Exercice 3 — Compter avant d'agir

Reprenez le générateur des logements de la leçon (graine 0, 200 logements) et affichez le pourcentage de surfaces manquantes ainsi que le prix médian par quartier, arrondi à 1 décimale.

```solution-python
import numpy as np
import pandas as pd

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

print(f"{df['surface'].isna().mean():.1%}")
print(df.groupby("quartier")["prix"].median().round(1))
```

```text
6.0%
quartier
centre    265.7
gare      247.3
periph    211.4
Name: prix, dtype: float64
```

12 valeurs sur 200 représentent 6 % : une imputation est raisonnable. Les prix médians confirment que le quartier aura un rôle dans la prédiction ; il faudra donc l'**encoder**, ce que vous verrez dans la leçon suivante.
"""

M2_L2 = r"""
## Les modèles ne comprennent que des nombres

Les modèles de scikit-learn effectuent des calculs : ils attendent des colonnes **numériques**. Une colonne comme `quartier` (« centre », « gare », « periph ») doit donc être **encodée**. Et parmi les colonnes numériques, des échelles très différentes (une surface en m², un revenu en euros) gênent certains modèles : il faut alors les **mettre à l'échelle**.

## L'encodage one-hot

L'encodage **one-hot** (« un parmi plusieurs ») crée une colonne 0/1 par catégorie. Un logement du quartier « gare » reçoit 1 dans la colonne `quartier_gare` et 0 dans les autres.

```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

X_train = pd.DataFrame({"quartier": ["centre", "gare", "periph", "gare"]})
encodeur = OneHotEncoder(sparse_output=False)
print(encodeur.fit_transform(X_train))
print(encodeur.get_feature_names_out())
print(encodeur.categories_)
```

```text
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]
 [0. 1. 0.]]
['quartier_centre' 'quartier_gare' 'quartier_periph']
[array(['centre', 'gare', 'periph'], dtype=object)]
```

`sparse_output=False` demande un tableau NumPy ordinaire ; par défaut, l'encodeur renvoie une matrice **creuse** (*sparse*), qui ne stocke que les valeurs non nulles et économise la mémoire quand il y a beaucoup de catégories. Les deux formats sont acceptés par les modèles.

Pourquoi ne pas simplement coder centre = 0, gare = 1, periph = 2 ? Parce qu'un modèle linéaire en déduirait que « gare » est à mi-chemin entre « centre » et « periph », et que l'écart centre → periph est double de l'écart centre → gare : un ordre et des distances qui n'existent pas.

## Les catégories inconnues

Que se passe-t-il si le test contient une catégorie absente de l'entraînement ? Par défaut, `transform` lève une erreur. Avec `handle_unknown="ignore"`, la nouvelle catégorie est codée par une ligne de zéros.

```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

X_train = pd.DataFrame({"quartier": ["centre", "gare", "periph"]})
X_test = pd.DataFrame({"quartier": ["gare", "port"]})
encodeur = OneHotEncoder(sparse_output=False, handle_unknown="ignore").fit(X_train)
print(encodeur.transform(X_test))
```

```text
[[0. 1. 0.]
 [0. 0. 0.]]
```

En production, de nouvelles catégories apparaissent tôt ou tard : `handle_unknown="ignore"` évite qu'une seule valeur imprévue fasse échouer toutes les prédictions.

## L'encodage ordinal, pour les catégories ordonnées

Certaines catégories ont un **ordre naturel** : une taille S < M < L, un niveau débutant < intermédiaire < avancé. `OrdinalEncoder` les code par des entiers, à condition de lui donner l'ordre explicitement (sinon, il utilise l'ordre alphabétique).

```python
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

X = pd.DataFrame({"niveau": ["avancé", "débutant", "intermédiaire", "débutant"]})
encodeur = OrdinalEncoder(categories=[["débutant", "intermédiaire", "avancé"]])
print(encodeur.fit_transform(X).ravel())
```

```text
[2. 0. 1. 0.]
```

| Encodeur | Pour quelles catégories | Résultat |
|---|---|---|
| `OneHotEncoder` | sans ordre (quartier, couleur, marque) | une colonne 0/1 par catégorie |
| `OrdinalEncoder` | ordonnées (taille, niveau, note A/B/C) | une colonne d'entiers 0, 1, 2… |

> Les arbres de décision (module 4) s'accommodent bien d'un encodage ordinal même pour des catégories sans ordre ; les modèles linéaires et le KNN, non.

## Mettre à l'échelle : StandardScaler

La **standardisation** transforme chaque colonne pour qu'elle ait une moyenne de 0 et un écart-type de 1 : on soustrait la moyenne, puis on divise par l'écart-type. Une valeur standardisée se lit « nombre d'écarts-types au-dessus ou au-dessous de la moyenne ».

```python
import numpy as np
from sklearn.preprocessing import StandardScaler

X_train = np.array([[30, 1500], [60, 2500], [90, 3500]], dtype=float)
X_test = np.array([[75, 2000]], dtype=float)

scaler = StandardScaler().fit(X_train)
print("Moyennes :", scaler.mean_)
print("Écarts-types :", scaler.scale_.round(2))
print(scaler.transform(X_train).round(3))
print(scaler.transform(X_test).round(3))
```

```text
Moyennes : [  60. 2500.]
Écarts-types : [ 24.49 816.5 ]
[[-1.225 -1.225]
 [ 0.     0.   ]
 [ 1.225  1.225]]
[[ 0.612 -0.612]]
```

Comme pour l'imputeur, moyennes et écarts-types sont appris sur l'entraînement, puis réutilisés pour le test. Les valeurs du test ne sont donc pas forcément centrées sur 0 : c'est normal.

## MinMaxScaler et autres options

`MinMaxScaler` ramène chaque colonne entre 0 et 1 (le minimum devient 0, le maximum 1). `RobustScaler` utilise la médiane et l'écart interquartile, moins sensibles aux valeurs extrêmes.

```python
import numpy as np
from sklearn.preprocessing import MinMaxScaler

X_train = np.array([[30.0], [60.0], [90.0]])
scaler = MinMaxScaler().fit(X_train)
print(scaler.transform([[30.0], [45.0], [120.0]]).ravel())
```

```text
[0.   0.25 1.5 ]
```

Une valeur hors de l'intervalle vu à l'entraînement (120 m²) sort de [0, 1] : le transformateur applique la même formule, sans la réajuster.

## Quels modèles ont besoin de mise à l'échelle ?

| Modèle | Mise à l'échelle | Pourquoi |
|---|---|---|
| KNN | **indispensable** | repose sur des distances |
| Régression linéaire sans régularisation | sans effet sur les prédictions | les coefficients s'adaptent à l'échelle |
| Ridge, Lasso, régression logistique | **recommandée** | la pénalité dépend de la taille des coefficients, donc de l'échelle ; l'optimisation converge mieux |
| Arbres de décision, forêts aléatoires | inutile | chaque découpage compare une seule variable à un seuil |

Voici l'effet sur un KNN, avec le jeu `load_wine` (vins décrits par 13 mesures chimiques d'ordres de grandeur très différents) :

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

X, y = load_wine(return_X_y=True)
print(X.max(axis=0).round(1))
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

knn = KNeighborsClassifier().fit(X_train, y_train)
print("Sans mise à l'échelle :", round(knn.score(X_test, y_test), 3))

scaler = StandardScaler().fit(X_train)
knn = KNeighborsClassifier().fit(scaler.transform(X_train), y_train)
print("Avec StandardScaler :", round(knn.score(scaler.transform(X_test), y_test), 3))
```

```text
[1.48e+01 5.80e+00 3.20e+00 3.00e+01 1.62e+02 3.90e+00 5.10e+00 7.00e-01
 3.60e+00 1.30e+01 1.70e+00 4.00e+00 1.68e+03]
Sans mise à l'échelle : 0.778
Avec StandardScaler : 0.933
```

Sans mise à l'échelle, la variable dont les valeurs dépassent 1 000 domine toutes les distances : les 12 autres comptent presque pour rien. Après standardisation, toutes pèsent autant, et l'exactitude progresse nettement.

## À retenir

- Les modèles attendent des nombres : **encodez** les catégories.
- `OneHotEncoder` pour les catégories sans ordre (avec `handle_unknown="ignore"`), `OrdinalEncoder` pour les catégories ordonnées, avec l'ordre explicite.
- `StandardScaler` : moyenne 0, écart-type 1 ; `MinMaxScaler` : intervalle [0, 1].
- Tout transformateur s'ajuste sur l'**entraînement** et s'applique tel quel au test.
- Mise à l'échelle indispensable pour le KNN, recommandée pour les modèles régularisés, inutile pour les arbres.

## Exercices

### Exercice 1 — Encoder un moyen de paiement

Encodez en one-hot la colonne `paiement` d'un entraînement `["carte", "virement", "carte", "especes"]`, puis transformez le test `["virement", "cheque"]` sans provoquer d'erreur. Affichez les noms des colonnes produites.

```solution-python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

train = pd.DataFrame({"paiement": ["carte", "virement", "carte", "especes"]})
test = pd.DataFrame({"paiement": ["virement", "cheque"]})
encodeur = OneHotEncoder(sparse_output=False, handle_unknown="ignore").fit(train)
print(encodeur.get_feature_names_out())
print(encodeur.transform(test))
```

```text
['paiement_carte' 'paiement_especes' 'paiement_virement']
[[0. 0. 1.]
 [0. 0. 0.]]
```

Les catégories sont triées par ordre alphabétique. « cheque », inconnu à l'entraînement, devient une ligne de zéros.

### Exercice 2 — Standardiser à la main

Pour l'entraînement `[[2], [4], [6], [8]]`, calculez la moyenne et l'écart-type (celui de NumPy, `np.std`, comme scikit-learn), puis la valeur standardisée de 10. Vérifiez avec `StandardScaler`.

```solution-python
import numpy as np
from sklearn.preprocessing import StandardScaler

X_train = np.array([[2.0], [4.0], [6.0], [8.0]])
moyenne, ecart = X_train.mean(), X_train.std()
print(moyenne, round(ecart, 4), round((10 - moyenne) / ecart, 4))
print(StandardScaler().fit(X_train).transform([[10.0]]).round(4))
```

```text
5.0 2.2361 2.2361
[[2.2361]]
```

La moyenne vaut 5 et l'écart-type environ 2,236 : 10 se situe à environ 2,236 écarts-types au-dessus de la moyenne. `StandardScaler` utilise l'écart-type « population » (division par n), celui que calcule `np.std` par défaut.

### Exercice 3 — Ordre ou pas ordre ?

Pour chaque variable, choisissez l'encodage adapté à une régression logistique : (a) la couleur d'une voiture ; (b) la classe énergétique d'un logement, de A à G ; (c) le pays de résidence ; (d) la satisfaction « faible / moyenne / forte ».

```solution-text
(a) One-hot : les couleurs n'ont pas d'ordre.
(b) Ordinal, avec l'ordre explicite A < B < … < G : la classe énergétique est ordonnée.
(c) One-hot (avec handle_unknown="ignore" : de nouveaux pays peuvent apparaître).
    S'il y a des centaines de pays, on peut regrouper les plus rares.
(d) Ordinal, avec l'ordre faible < moyenne < forte.
```
"""

M2_L3 = r"""
## Le problème : beaucoup d'étapes à coordonner

Vous savez imputer, encoder et mettre à l'échelle. Mais en enchaînant ces étapes à la main, il faut penser à chaque fois à faire `fit` sur l'entraînement et `transform` sur le test, dans le bon ordre, colonne par colonne. Un oubli, et une fuite de données s'installe sans bruit. Le **pipeline** regroupe toutes les étapes en un seul objet qui se comporte comme un modèle.

## Pipeline

Un `Pipeline` est une liste d'étapes `(nom, estimateur)` : toutes sauf la dernière sont des transformateurs, la dernière est le modèle.

- `pipeline.fit(X_train, y_train)` : pour chaque transformateur, `fit_transform` sur les données d'entraînement, puis `fit` du modèle sur le résultat ;
- `pipeline.predict(X_test)` : `transform` de chaque transformateur (sans rien réapprendre), puis `predict` du modèle.

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

pipeline = Pipeline([
    ("echelle", StandardScaler()),
    ("knn", KNeighborsClassifier(n_neighbors=5)),
])
pipeline.fit(X_train, y_train)
print(round(pipeline.score(X_test, y_test), 3))
print(pipeline.named_steps["echelle"].mean_[:3].round(2))
```

```text
0.933
[12.97  2.33  2.37]
```

Même résultat que dans la leçon précédente, mais en trois lignes et sans risque d'erreur. `named_steps` donne accès à chaque étape, par exemple pour inspecter les moyennes apprises.

`make_pipeline` est un raccourci qui nomme les étapes automatiquement, d'après le nom de la classe en minuscules :

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

pipeline = make_pipeline(StandardScaler(), KNeighborsClassifier())
print(list(pipeline.named_steps))
```

```text
['standardscaler', 'kneighborsclassifier']
```

## ColumnTransformer : un traitement par type de colonne

Dans les logements, les colonnes numériques doivent être imputées puis standardisées, et la colonne `quartier` encodée en one-hot. `ColumnTransformer` applique un transformateur différent à chaque groupe de colonnes, puis **concatène** les résultats. Chaque transformateur peut lui-même être un pipeline.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression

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

X = df.drop(columns="prix")
y = df["prix"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

numerique = Pipeline([
    ("imputation", SimpleImputer(strategy="median")),
    ("echelle", StandardScaler()),
])
preparation = ColumnTransformer([
    ("num", numerique, ["surface", "pieces"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["quartier"]),
])
modele = Pipeline([
    ("preparation", preparation),
    ("regression", LinearRegression()),
])
modele.fit(X_train, y_train)
print("R² test :", round(modele.score(X_test, y_test), 3))
print(modele.named_steps["preparation"].get_feature_names_out())

nouveau = pd.DataFrame({"surface": [70.0, np.nan], "pieces": [3, 2], "quartier": ["centre", "gare"]})
print(modele.predict(nouveau).round(1))
```

```text
R² test : 0.878
['num__surface' 'num__pieces' 'cat__quartier_centre' 'cat__quartier_gare'
 'cat__quartier_periph']
[254.6 240.7]
```

Ce code concentre l'essentiel du module :

- les données brutes (avec `NaN` et texte) entrent directement dans `fit` et `predict` ;
- chaque statistique (médiane, moyenne, écart-type, liste des quartiers) est apprise sur l'entraînement seul ;
- la prédiction d'un nouveau logement, même incomplet, applique exactement la même préparation.

Les noms de colonnes produits sont préfixés par le nom du transformateur (`num__`, `cat__`), ce qui aide à interpréter le modèle.

> Par défaut, les colonnes non citées dans le `ColumnTransformer` sont **supprimées** (`remainder="drop"`). Utilisez `remainder="passthrough"` pour les conserver telles quelles.

## Une fuite de données démontrée

Pourquoi tant d'insistance ? Voici une expérience frappante. On crée 100 observations avec 5 000 variables **purement aléatoires** et une cible tirée au hasard : il n'y a **rien** à apprendre, un modèle honnête doit obtenir environ 50 % d'exactitude. On sélectionne les 20 variables les plus liées à la cible (`SelectKBest`), puis on évalue une régression logistique par validation croisée (`cross_val_score`, qui découpe les données en 5 parties et évalue le modèle 5 fois sur une partie différente, voir module 5).

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(42)
X = rng.normal(size=(100, 5000))
y = rng.integers(0, 2, 100)

# Mauvais : sélection sur TOUTES les données, puis validation croisée
X_selection = SelectKBest(f_classif, k=20).fit_transform(X, y)
mauvais = cross_val_score(LogisticRegression(), X_selection, y, cv=5)
print("Sélection hors pipeline :", mauvais.mean().round(2))

# Correct : la sélection fait partie du pipeline, refaite à chaque découpage
pipeline = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
correct = cross_val_score(pipeline, X, y, cv=5)
print("Sélection dans le pipeline :", correct.mean().round(2))
```

```text
Sélection hors pipeline : 0.89
Sélection dans le pipeline : 0.52
```

Dans la version « mauvaise », la sélection a vu les cibles de **toutes** les observations, y compris celles qui servent ensuite d'évaluation : parmi 5 000 variables de bruit, certaines sont liées à ces cibles par pur hasard, et le modèle semble prédire le hasard avec près de 90 % de réussite. Dans le pipeline, la sélection est refaite sur la seule partie d'entraînement de chaque découpage : le score retombe autour de 50 %, la vérité.

> Règle simple : **tout ce qui apprend quelque chose des données va dans le pipeline** (imputation, mise à l'échelle, encodage, sélection de variables, réduction de dimension). Ainsi, `fit` ne voit jamais les données d'évaluation.

## Accéder aux réglages d'un pipeline

Chaque hyperparamètre d'un pipeline porte un nom composé : `nom_etape__parametre` (deux tirets bas). C'est ce nom que vous utiliserez au module 5 pour optimiser les réglages.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

pipeline = Pipeline([("echelle", StandardScaler()), ("knn", KNeighborsClassifier())])
pipeline.set_params(knn__n_neighbors=7)
print(pipeline.get_params()["knn__n_neighbors"])
print([nom for nom in pipeline.get_params() if nom.startswith("knn__")][:4])
```

```text
7
['knn__algorithm', 'knn__leaf_size', 'knn__metric', 'knn__metric_params']
```

## À retenir

- Un `Pipeline` enchaîne des transformateurs et un modèle ; il s'utilise comme un modèle (`fit`, `predict`, `score`).
- `ColumnTransformer` applique un traitement différent à chaque groupe de colonnes (numériques, catégorielles).
- Le pipeline garantit que tout apprentissage se fait sur l'entraînement seul et que la même préparation s'applique aux nouvelles données.
- Une sélection de variables faite hors du pipeline peut faire croire qu'un modèle prédit le hasard.
- Les hyperparamètres d'un pipeline se nomment `etape__parametre`.

## Exercices

### Exercice 1 — Un pipeline pour Iris

Construisez avec `make_pipeline` un pipeline `StandardScaler` + `KNeighborsClassifier(n_neighbors=3)`, entraînez-le sur Iris (25 % de test, stratifié, `random_state=42`) et affichez son exactitude de test arrondie à 3 décimales.

```solution-python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
pipeline = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3))
pipeline.fit(X_train, y_train)
print(round(pipeline.score(X_test, y_test), 3))
```

```text
0.921
```

### Exercice 2 — Préparer des colonnes mixtes

Les données d'entraînement suivantes décrivent des clients : `age` = [25, nan, 47, 35], `ville` = ["Lyon", "Paris", nan, "Lyon"]. Construisez un `ColumnTransformer` qui impute l'âge par la médiane et la ville par la valeur la plus fréquente avant l'encodage one-hot. Affichez le tableau transformé et les noms de colonnes.

```solution-python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

clients = pd.DataFrame({"age": [25, np.nan, 47, 35], "ville": ["Lyon", "Paris", np.nan, "Lyon"]})
preparation = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), ["age"]),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                          OneHotEncoder(sparse_output=False, handle_unknown="ignore")), ["ville"]),
])
print(preparation.fit_transform(clients))
print(preparation.get_feature_names_out())
```

```text
[[25.  1.  0.]
 [35.  0.  1.]
 [47.  1.  0.]
 [35.  1.  0.]]
['num__age' 'cat__ville_Lyon' 'cat__ville_Paris']
```

L'âge manquant devient 35 (médiane de 25, 35 et 47) et la ville manquante devient « Lyon », la plus fréquente.

### Exercice 3 — Trouver l'erreur

Ce code contient une fuite de données. Laquelle ? Réécrivez-le correctement.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
scaler = StandardScaler().fit(X)
X_scaled = scaler.transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, random_state=0, stratify=y)
modele = LogisticRegression().fit(X_train, y_train)
print(round(modele.score(X_test, y_test), 3))
```

```solution-python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)
modele = make_pipeline(StandardScaler(), LogisticRegression())
modele.fit(X_train, y_train)
print(round(modele.score(X_test, y_test), 3))
```

```text
0.958
```

La mise à l'échelle était ajustée sur **tout** `X` avant la séparation : les moyennes et écarts-types intégraient le test. La correction sépare d'abord, puis place `StandardScaler` dans un pipeline. L'effet numérique d'une simple standardisation est souvent faible, mais le protocole devient correct, et il le reste quand on remplace la standardisation par un traitement plus puissant.
"""

# ---------------------------------------------------------------------------
# Quiz des modules 1 et 2
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Une banque veut prédire le montant qu'un client dépensera le mois prochain. De quel type de problème s'agit-il ?", None,
     ["Une classification", "Une régression", "Un clustering", "Une réduction de dimension"], [1],
     "La cible (un montant en euros) est un nombre : c'est une régression supervisée. Une classification prédirait une catégorie, et le clustering n'utilise pas de cible."),
    ("single", "Dans scikit-learn, quelle forme doit avoir X pour 100 observations décrites par 3 variables ?", None,
     ["(3, 100)", "(100,)", "(100, 3)", "(300,)"], [2],
     "X est toujours un tableau à deux dimensions : une ligne par observation, une colonne par variable, soit (100, 3). La cible y, elle, a la forme (100,)."),
    ("true_false", "Un score de 100 % sur les données d'entraînement prouve que le modèle prédira parfaitement de nouveaux cas.", None,
     ["Vrai", "Faux"], [1],
     "Un modèle peut apprendre ses exemples par cœur : le KNN avec un seul voisin obtient 100 % sur l'entraînement par construction. Seule une évaluation sur des données non vues mesure la généralisation."),
    ("single", "Quel est l'ordre des valeurs renvoyées par train_test_split(X, y) ?", None,
     ["X_train, y_train, X_test, y_test", "X_train, X_test, y_train, y_test", "X_test, X_train, y_test, y_train", "y_train, y_test, X_train, X_test"], [1],
     "train_test_split renvoie, pour chaque tableau passé, sa partie entraînement puis sa partie test : X_train, X_test, puis y_train, y_test."),
    ("multiple", "Quels usages de l'ensemble de test sont des fuites de données ?", None,
     ["Calculer la moyenne utilisée pour imputer les valeurs manquantes",
      "Choisir le nombre de voisins k qui donne le meilleur score de test",
      "Mesurer une seule fois la performance du modèle final",
      "Sélectionner les variables les plus corrélées à la cible sur tout le jeu"], [0, 1, 3],
     "Dès qu'une information du test influence une décision (préparation, choix d'hyperparamètre, sélection de variables), le score de test devient trop optimiste. L'utiliser une seule fois à la fin est précisément son rôle."),
    ("single", "À quoi sert l'option stratify=y de train_test_split ?", None,
     ["À trier les observations selon la cible", "À conserver les proportions des classes dans l'entraînement et le test",
      "À rendre la séparation reproductible", "À équilibrer artificiellement les classes"], [1],
     "stratify impose les mêmes proportions de classes dans les deux parties que dans le jeu complet. La reproductibilité vient de random_state, et stratify ne rééquilibre pas des classes rares."),
    ("single", "Que prédit un DummyClassifier(strategy=\"most_frequent\") ?", None,
     ["Une classe au hasard", "La classe la plus fréquente du test", "Toujours la classe la plus fréquente de l'entraînement", "La classe du plus proche voisin"], [2],
     "Ce modèle naïf ignore X et répond toujours la classe majoritaire apprise sur l'entraînement. Il sert de référence : un vrai modèle doit faire nettement mieux."),
    ("single", "Un KNN obtient 1,000 sur l'entraînement et 0,947 sur le test avec k = 1, puis 0,973 et 0,974 avec k = 5. Que conclure ?", None,
     ["k = 1 sous-apprend", "k = 1 surapprend : il colle aux exemples d'entraînement", "Les deux réglages sont équivalents", "k = 5 surapprend"], [1],
     "L'écart entre un score d'entraînement parfait et un score de test plus faible est la signature du surapprentissage. Avec k = 5, les deux scores sont proches et le test est meilleur."),
    ("multiple", "Lesquels sont des hyperparamètres ?", None,
     ["n_neighbors d'un KNN", "La pente apprise par une régression linéaire", "max_depth d'un arbre de décision", "Les statistiques statistics_ d'un SimpleImputer"], [0, 2],
     "Les hyperparamètres sont choisis avant l'entraînement et passés au constructeur (n_neighbors, max_depth). La pente et statistics_ sont appris par fit à partir des données."),
    ("true_false", "Pour prévoir des ventes futures, il est préférable de séparer entraînement et test dans l'ordre chronologique plutôt qu'aléatoirement.", None,
     ["Vrai", "Faux"], [0],
     "Un mélange aléatoire permettrait au modèle d'apprendre sur des périodes postérieures à celles qu'il doit prédire. La séparation chronologique (shuffle=False, TimeSeriesSplit) reproduit la situation réelle."),
]

QUIZ_M2 = [
    ("single", "Pourquoi préférer la médiane à la moyenne pour imputer une colonne de revenus ?", None,
     ["Elle est plus rapide à calculer", "Elle est moins sensible aux valeurs extrêmes",
      "Elle évite toute fuite de données", "Elle conserve l'écart-type de la colonne"], [1],
     "Quelques revenus très élevés tirent la moyenne vers le haut, alors que la médiane reste représentative d'une valeur typique. La fuite de données dépend de l'endroit où l'on fait fit, pas de la statistique choisie."),
    ("single", "Un SimpleImputer(strategy=\"mean\") est ajusté sur [[10], [nan], [30]]. Que donne transform([[nan], [100]]) ?", None,
     ["[[20], [100]]", "[[55], [100]]", "[[46.67], [100]]", "Une erreur"], [0],
     "fit apprend la moyenne des valeurs connues de l'entraînement, (10 + 30) / 2 = 20. transform réutilise cette valeur sans la recalculer : la valeur 100 du test n'a aucune influence."),
    ("true_false", "On doit appeler fit_transform sur l'ensemble de test pour qu'il soit correctement mis à l'échelle.", None,
     ["Vrai", "Faux"], [1],
     "Sur le test, on appelle seulement transform, avec les statistiques apprises sur l'entraînement. Réajuster sur le test utiliserait ses informations et le préparerait différemment de l'entraînement."),
    ("single", "Quel encodage convient à une variable « classe énergétique » de A à G pour une régression logistique ?", None,
     ["OneHotEncoder obligatoirement", "OrdinalEncoder avec l'ordre A, B, …, G explicite",
      "Aucun : les modèles acceptent le texte", "StandardScaler"], [1],
     "La classe énergétique est ordonnée : OrdinalEncoder avec categories=[[\"A\", …, \"G\"]] conserve cet ordre. Sans ordre explicite, l'encodeur trierait par ordre alphabétique, ce qui coïncide ici mais n'est pas garanti en général."),
    ("single", "Que fait OneHotEncoder(handle_unknown=\"ignore\") face à une catégorie absente de l'entraînement ?", None,
     ["Il lève une erreur", "Il crée une nouvelle colonne", "Il code la ligne par des zéros dans toutes les colonnes de cette variable", "Il remplace par la catégorie la plus fréquente"], [2],
     "Avec handle_unknown=\"ignore\", une catégorie inconnue n'active aucune colonne : elle est codée par des zéros. Sans cette option, transform lève une erreur."),
    ("multiple", "Pour quels modèles la mise à l'échelle des variables a-t-elle un effet important ?", None,
     ["KNN", "Arbre de décision", "Ridge", "Forêt aléatoire"], [0, 2],
     "Le KNN repose sur des distances et la pénalité de Ridge dépend de la taille des coefficients, donc de l'échelle. Les arbres et forêts comparent chaque variable à un seuil : une mise à l'échelle ne change pas leurs découpages."),
    ("single", "Après StandardScaler().fit(X_train), quelles sont la moyenne et l'écart-type de chaque colonne de X_train transformé ?", None,
     ["0 et 1", "1 et 0", "0 et la variance d'origine", "Ils dépendent du test"], [0],
     "La standardisation soustrait la moyenne et divise par l'écart-type appris sur l'entraînement : les colonnes de l'entraînement transformé ont une moyenne de 0 et un écart-type de 1. Le test, lui, n'est pas forcément centré exactement."),
    ("single", "Que se passe-t-il lors de pipeline.predict(X_test) ?", "pipeline = Pipeline([(\"echelle\", StandardScaler()), (\"knn\", KNeighborsClassifier())])",
     ["Le scaler est réajusté sur X_test puis le KNN prédit", "Le scaler applique transform avec les statistiques de l'entraînement, puis le KNN prédit",
      "Le pipeline est entièrement réentraîné", "Le KNN prédit sur X_test non transformé"], [1],
     "predict n'apprend rien : chaque transformateur applique transform avec ce qu'il a appris pendant fit, puis la dernière étape prédit. C'est ce qui rend le pipeline sûr."),
    ("multiple", "Quelles étapes doivent se trouver dans le pipeline pour éviter les fuites lors d'une validation croisée ?", None,
     ["L'imputation des valeurs manquantes", "La sélection des variables avec SelectKBest",
      "La standardisation", "Le chargement du fichier CSV"], [0, 1, 2],
     "Tout ce qui apprend quelque chose des données (médianes, moyennes, écarts-types, variables retenues) doit être refait sur la seule partie d'entraînement de chaque découpage. Charger le fichier n'apprend rien."),
    ("single", "Comment s'appelle l'hyperparamètre n_neighbors de l'étape \"knn\" d'un pipeline, pour set_params ou une recherche de grille ?", None,
     ["knn.n_neighbors", "knn_n_neighbors", "knn__n_neighbors", "n_neighbors"], [2],
     "scikit-learn compose le nom de l'étape et celui du paramètre avec deux tirets bas : knn__n_neighbors. Cette convention s'applique aussi aux étapes imbriquées (preparation__num__imputation__strategy)."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les bases du Machine Learning",
        "description": "Comprendre l'apprentissage supervisé, séparer entraînement et test, et entraîner un premier modèle face à une référence.",
        "status": "published",
        "lessons": [
            ("qu-est-ce-que-le-machine-learning", "Qu'est-ce que le Machine Learning ?",
             "Vocabulaire, régression et classification, interface fit/predict/score de scikit-learn.", M1_L1, 50),
            ("separer-entrainement-test", "Séparer entraînement et test",
             "Généralisation, train_test_split, stratify, règle d'or du test et données temporelles.", M1_L2, 55),
            ("premier-modele-et-reference", "Un premier modèle et sa référence",
             "Déroulé d'un projet, DummyClassifier, KNN, paramètres et hyperparamètres.", M1_L3, 55),
        ],
        "quiz": ("Quiz — Les bases du Machine Learning", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Préparer les données",
        "description": "Traiter les valeurs manquantes, encoder les catégories, mettre à l'échelle et tout assembler dans un pipeline sans fuite.",
        "status": "published",
        "lessons": [
            ("valeurs-manquantes", "Explorer et traiter les valeurs manquantes",
             "Exploration, stratégies, SimpleImputer, fit sur l'entraînement et transform partout.", M2_L1, 55),
            ("encoder-et-mettre-a-l-echelle", "Encoder et mettre à l'échelle",
             "OneHotEncoder, OrdinalEncoder, StandardScaler, MinMaxScaler et leurs effets.", M2_L2, 60),
            ("pipelines-et-fuites-de-donnees", "Pipelines et fuites de données",
             "Pipeline, ColumnTransformer, démonstration d'une fuite et noms des hyperparamètres.", M2_L3, 60),
        ],
        "quiz": ("Quiz — Préparer les données", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Les modèles de régression",
        "description": "Entraîner des régressions linéaires, mesurer leur erreur et contrôler leur complexité par la régularisation.",
        "status": "published",
        "lessons": [
            ("regression-lineaire", "La régression linéaire",
             "Moindres carrés, coefficients, régression multiple et interprétation prudente.", _m35.M3_L1, 55),
            ("metriques-de-regression", "Mesurer l'erreur d'une régression",
             "MAE, MSE, RMSE, R², résidus et comparaison à une référence.", _m35.M3_L2, 60),
            ("polynomes-et-regularisation", "Régression polynomiale et régularisation",
             "PolynomialFeatures, sous- et surapprentissage, Ridge et Lasso.", _m35.M3_L3, 65),
        ],
        "quiz": ("Quiz — Les modèles de régression", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Classification et arbres de décision",
        "description": "Classer avec la régression logistique et les arbres, et choisir les bonnes métriques de classification.",
        "status": "published",
        "lessons": [
            ("regression-logistique", "La régression logistique",
             "Probabilités, seuil de décision, coefficients, régularisation C et multiclasse.", _m35.M4_L1, 60),
            ("metriques-de-classification", "Évaluer un classifieur",
             "Matrice de confusion, précision, rappel, F1, classes déséquilibrées et choix du seuil.", _m35.M4_L2, 60),
            ("arbres-et-forets", "Arbres de décision et forêts aléatoires",
             "Découpages, profondeur et surapprentissage, importance des variables, forêts.", _m35.M4_L3, 65),
        ],
        "quiz": ("Quiz — Classification et arbres de décision", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Évaluer, régler et éviter le surapprentissage",
        "description": "Valider par validation croisée, optimiser les hyperparamètres sans toucher au test, puis mener un projet complet.",
        "status": "published",
        "lessons": [
            ("validation-croisee", "Surapprentissage et validation croisée",
             "Courbes de validation, KFold, StratifiedKFold, cross_val_score et cross_validate.", _m35.M5_L1, 65),
            ("optimiser-les-hyperparametres", "Optimiser les hyperparamètres",
             "GridSearchCV sur un pipeline, courbes d'apprentissage et évaluation finale.", _m35.M5_L2, 60),
            ("mini-projet-prediction-resiliation", "Mini-projet : prédire la résiliation de clients",
             "Un projet complet, de la préparation des données au verdict sur le test.", _m35.M5_L3, 75),
        ],
        "quiz": ("Quiz — Évaluer, régler et éviter le surapprentissage", _m35.QUIZ_M5),
    },
]
