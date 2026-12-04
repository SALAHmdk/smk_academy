"""Modules 3 à 5 de « Traitement du langage (NLP) » (importé par content/nlp.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Représenter les textes par des vecteurs
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Des textes aux nombres

Les algorithmes d'apprentissage automatique travaillent sur des **vecteurs de nombres**, pas sur des chaînes de caractères. La représentation la plus simple d'un document est le **sac de mots** (*bag of words*) : on fixe un vocabulaire, puis on décrit chaque document par le **nombre d'occurrences** de chaque mot du vocabulaire. L'ordre des mots est oublié, d'où l'image du « sac » dans lequel on aurait jeté les mots en vrac.

## Un sac de mots à la main

```python
from collections import Counter

corpus = ["livraison rapide produit conforme",
          "produit cassé livraison lente",
          "produit conforme produit solide"]
docs = [d.split() for d in corpus]
vocabulaire = sorted({m for d in docs for m in d})
print(vocabulaire)
for d in docs:
    compte = Counter(d)
    print([compte[m] for m in vocabulaire])
```

```text
['cassé', 'conforme', 'lente', 'livraison', 'produit', 'rapide', 'solide']
[0, 1, 0, 1, 1, 1, 0]
[1, 0, 1, 1, 1, 0, 0]
[0, 1, 0, 0, 2, 0, 1]
```

Chaque document devient une ligne de nombres, et l'ensemble forme une **matrice documents × termes** : une ligne par document, une colonne par mot du vocabulaire. Le troisième document contient deux fois « produit », d'où la valeur 2 dans la colonne correspondante.

## `CountVectorizer` de scikit-learn

scikit-learn automatise tout cela avec `CountVectorizer` (module `sklearn.feature_extraction.text`). Comme tous les transformateurs de scikit-learn, il s'utilise en deux temps : `fit` apprend le vocabulaire, `transform` produit les vecteurs ; `fit_transform` enchaîne les deux.

```python
from sklearn.feature_extraction.text import CountVectorizer

corpus = [
    "La livraison a été rapide et le produit est conforme.",
    "Produit cassé, livraison lente : je suis déçu.",
    "Le produit est conforme, le produit est solide !",
]
vectoriseur = CountVectorizer()
X = vectoriseur.fit_transform(corpus)
print(vectoriseur.get_feature_names_out())
print(X.toarray())
```

```text
['cassé' 'conforme' 'déçu' 'est' 'et' 'je' 'la' 'le' 'lente' 'livraison'
 'produit' 'rapide' 'solide' 'suis' 'été']
[[0 1 0 1 1 0 1 1 0 1 1 1 0 0 1]
 [1 0 1 0 0 1 0 0 1 1 1 0 0 1 0]
 [0 1 0 2 0 0 0 2 0 0 2 0 1 0 0]]
```

Par défaut, `CountVectorizer` met le texte en minuscules, ignore la ponctuation et ne garde que les tokens d'**au moins deux caractères** (son motif par défaut est `(?u)\b\w\w+\b`). C'est pourquoi le mot « a » a disparu. Les colonnes sont rangées par ordre alphabétique.

## Une matrice creuse

`fit_transform` ne renvoie pas un tableau NumPy ordinaire mais une **matrice creuse** (*sparse matrix*) de SciPy : seules les valeurs non nulles sont stockées. Sur un vrai corpus, avec des dizaines de milliers de mots dans le vocabulaire et seulement quelques dizaines par document, plus de 99 % des cases valent zéro ; les stocker toutes gaspillerait énormément de mémoire.

```python
from sklearn.feature_extraction.text import CountVectorizer

corpus = [
    "La livraison a été rapide et le produit est conforme.",
    "Produit cassé, livraison lente : je suis déçu.",
    "Le produit est conforme, le produit est solide !",
]
X = CountVectorizer().fit_transform(corpus)
print(type(X).__name__)
print(X.shape, "-", X.nnz, "valeurs non nulles sur", X.shape[0] * X.shape[1])
print(f"densité : {X.nnz / (X.shape[0] * X.shape[1]):.0%}")
```

```text
csr_matrix
(3, 15) - 21 valeurs non nulles sur 45
densité : 47%
```

> N'appelez `.toarray()` que pour **afficher** de petits exemples. Sur un vrai corpus, gardez la matrice creuse : les modèles de scikit-learn l'acceptent directement.

## Vectoriser de nouveaux documents

Une fois le vocabulaire appris, `transform` applique **le même vocabulaire** à de nouveaux textes. Les mots inconnus sont tout simplement ignorés.

```python
from sklearn.feature_extraction.text import CountVectorizer

entrainement = ["livraison rapide", "produit cassé", "livraison lente produit cassé"]
vectoriseur = CountVectorizer().fit(entrainement)
print(vectoriseur.vocabulary_)
nouveau = ["livraison très rapide, emballage parfait"]
print(vectoriseur.transform(nouveau).toarray())
```

```text
{'livraison': 2, 'rapide': 4, 'produit': 3, 'cassé': 0, 'lente': 1}
[[0 0 1 0 1]]
```

L'attribut `vocabulary_` associe chaque mot à son numéro de colonne. « très », « emballage » et « parfait » n'existaient pas dans le corpus d'entraînement : ils ne comptent pas. C'est une limite à garder en tête : un modèle ne peut rien apprendre d'un mot qu'il n'a jamais vu.

> Le vocabulaire doit être appris **uniquement sur les données d'entraînement**, puis appliqué aux données de test avec `transform`. Apprendre le vocabulaire sur tout le corpus est une forme de **fuite de données** ; le module 4 montre comment l'éviter automatiquement avec un pipeline.

## Les principaux réglages

| Paramètre | Effet | Exemple |
|---|---|---|
| `lowercase` | mise en minuscules (vrai par défaut) | `lowercase=False` |
| `strip_accents` | retrait des accents | `strip_accents="unicode"` |
| `stop_words` | liste de mots vides à ignorer | `stop_words=["le", "la"]` |
| `token_pattern` | motif des tokens | `token_pattern=r"(?u)\b\w+\b"` |
| `ngram_range` | taille des n-grammes | `ngram_range=(1, 2)` |
| `min_df`, `max_df` | ignorer les termes trop rares ou trop fréquents | `min_df=2` |
| `max_features` | garder les N termes les plus fréquents | `max_features=1000` |
| `binary` | 1 si le mot est présent, 0 sinon | `binary=True` |

```python
from sklearn.feature_extraction.text import CountVectorizer

corpus = [
    "La livraison a été rapide et le produit est conforme.",
    "Produit cassé, livraison lente : je suis déçu.",
    "Le produit est conforme, le produit est solide !",
]
mots_vides = ["la", "le", "et", "est", "je", "suis", "été"]
v = CountVectorizer(stop_words=mots_vides, strip_accents="unicode", min_df=2)
X = v.fit_transform(corpus)
print(v.get_feature_names_out())
print(X.toarray())
v_bin = CountVectorizer(binary=True).fit(corpus)
print(v_bin.transform(["produit produit produit"]).sum())
```

```text
['conforme' 'livraison' 'produit']
[[1 1 1]
 [0 1 1]
 [1 0 2]]
1
```

Avec `min_df=2`, seuls les mots présents dans au moins deux documents sont gardés. Avec `binary=True`, un mot répété trois fois compte pour 1.

## La grande limite : l'ordre des mots

Le sac de mots ignore totalement l'ordre. Deux phrases de sens très différents peuvent donc avoir exactement le même vecteur.

```python
from sklearn.feature_extraction.text import CountVectorizer

phrases = ["le chien mord le facteur", "le facteur mord le chien"]
X = CountVectorizer().fit_transform(phrases).toarray()
print(X)
print("vecteurs identiques :", (X[0] == X[1]).all())
X2 = CountVectorizer(ngram_range=(1, 2)).fit_transform(phrases).toarray()
print("avec les bigrammes :", (X2[0] == X2[1]).all())
```

```text
[[1 1 2 1]
 [1 1 2 1]]
vecteurs identiques : True
avec les bigrammes : False
```

Ajouter les bigrammes réintroduit un peu d'ordre local (« chien mord » ≠ « facteur mord »). Pour de nombreuses tâches de classification, cette perte d'ordre est étonnamment peu gênante : le thème d'un texte dépend surtout des mots qu'il contient.

## À retenir

- Le **sac de mots** représente un document par le nombre d'occurrences de chaque mot d'un vocabulaire.
- `CountVectorizer` apprend le vocabulaire (`fit`) et produit une matrice **documents × termes** (`transform`).
- Le résultat est une **matrice creuse** : n'utilisez `.toarray()` que pour de petits affichages.
- Les mots absents du vocabulaire appris sont ignorés ; apprenez le vocabulaire sur l'entraînement seulement.
- Le sac de mots perd l'ordre des mots ; les bigrammes en récupèrent une partie.

## Exercices

### Exercice 1 — Votre premier vectoriseur

Vectorisez le corpus `["colis reçu", "colis perdu", "colis reçu abîmé"]` avec `CountVectorizer` et affichez le vocabulaire et la matrice. Quelle colonne vaut 1 pour les trois documents ?

```solution-python
from sklearn.feature_extraction.text import CountVectorizer

corpus = ["colis reçu", "colis perdu", "colis reçu abîmé"]
v = CountVectorizer()
X = v.fit_transform(corpus)
print(v.get_feature_names_out())
print(X.toarray())
```

```text
['abîmé' 'colis' 'perdu' 'reçu']
[[0 1 0 1]
 [0 1 1 0]
 [1 1 0 1]]
```

La colonne « colis » vaut 1 dans les trois documents.

### Exercice 2 — Garder les mots d'une lettre

Par défaut, `CountVectorizer` ignore « a » et « j ». Modifiez `token_pattern` pour garder les tokens d'un seul caractère et comparez la taille du vocabulaire sur `["j'ai reçu un colis", "il a été livré à temps"]`.

```solution-python
from sklearn.feature_extraction.text import CountVectorizer

corpus = ["j'ai reçu un colis", "il a été livré à temps"]
defaut = CountVectorizer().fit(corpus)
court = CountVectorizer(token_pattern=r"(?u)\b\w+\b").fit(corpus)
print(len(defaut.vocabulary_), defaut.get_feature_names_out())
print(len(court.vocabulary_), court.get_feature_names_out())
```

```text
8 ['ai' 'colis' 'il' 'livré' 'reçu' 'temps' 'un' 'été']
11 ['a' 'ai' 'colis' 'il' 'j' 'livré' 'reçu' 'temps' 'un' 'à' 'été']
```

Le motif `\w+` accepte les tokens d'une lettre : « a », « j » et « à » entrent dans le vocabulaire.

### Exercice 3 — Mots inconnus

Apprenez le vocabulaire sur `["service rapide", "service lent"]`, puis vectorisez `["service client rapide et efficace"]`. Combien de mots du nouveau document sont réellement comptés ?

```solution-python
from sklearn.feature_extraction.text import CountVectorizer

v = CountVectorizer().fit(["service rapide", "service lent"])
x = v.transform(["service client rapide et efficace"])
print(v.get_feature_names_out(), x.toarray(), x.sum())
```

```text
['lent' 'rapide' 'service'] [[0 1 1]] 2
```

Seuls « service » et « rapide » sont connus : 2 mots sur 5 sont comptés.
"""

M3_L2 = r"""
## Le problème des mots trop communs

Dans un corpus d'avis sur des achats, presque tous les documents parlent de « produit » ou de « livraison ». Ces mots, très fréquents, pèsent lourd dans un sac de mots alors qu'ils ne permettent pas de **distinguer** un avis d'un autre. À l'inverse, un mot comme « cassé », présent dans peu de documents, est très caractéristique de ceux qui le contiennent.

La pondération **TF-IDF** (*term frequency – inverse document frequency*) corrige ce déséquilibre en multipliant deux quantités :

- **TF** (fréquence du terme) : combien de fois le mot apparaît dans le document ;
- **IDF** (fréquence documentaire inverse) : un bonus d'autant plus grand que le mot apparaît dans **peu** de documents.

## La formule utilisée par scikit-learn

Pour un corpus de *n* documents et un terme *t* présent dans *df(t)* documents, `TfidfVectorizer` calcule par défaut :

- `tf(t, d)` = nombre d'occurrences de *t* dans le document *d* ;
- `idf(t) = ln((1 + n) / (1 + df(t))) + 1` (logarithme népérien, avec un « lissage » de +1) ;
- `tfidf(t, d) = tf(t, d) × idf(t)` ;
- chaque vecteur de document est ensuite **normalisé** pour avoir une longueur (norme euclidienne) égale à 1.

Un mot présent dans tous les documents a donc un IDF minimal égal à 1 ; un mot présent dans un seul document a l'IDF le plus élevé.

> D'autres variantes de la formule existent (sans lissage, avec un logarithme sur la fréquence…). Les valeurs exactes changent, mais l'idée reste la même : récompenser les termes fréquents dans un document et rares dans le corpus.

## Le calcul pas à pas

Reproduisons le calcul avec NumPy, puis comparons avec scikit-learn.

```python
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

corpus = ["produit cassé livraison lente",
          "produit conforme livraison rapide",
          "produit conforme produit solide"]
cv = CountVectorizer()
tf = cv.fit_transform(corpus).toarray()
n = tf.shape[0]
df = (tf > 0).sum(axis=0)
idf = np.log((1 + n) / (1 + df)) + 1
tfidf = tf * idf
tfidf = tfidf / np.linalg.norm(tfidf, axis=1, keepdims=True)

print(cv.get_feature_names_out())
print("df :", df)
print("idf :", idf.round(3))
print(tfidf.round(3))
sk = TfidfVectorizer().fit_transform(corpus).toarray()
print("identique à scikit-learn :", np.allclose(tfidf, sk))
```

```text
['cassé' 'conforme' 'lente' 'livraison' 'produit' 'rapide' 'solide']
df : [1 2 1 2 3 1 1]
idf : [1.693 1.288 1.693 1.288 1.    1.693 1.693]
[[0.584 0.    0.584 0.445 0.345 0.    0.   ]
 [0.    0.48  0.    0.48  0.373 0.632 0.   ]
 [0.    0.441 0.    0.    0.685 0.    0.58 ]]
identique à scikit-learn : True
```

« produit » apparaît dans les trois documents : son IDF vaut 1, le minimum. « cassé », « lente », « rapide » et « solide » n'apparaissent qu'une fois : ils reçoivent le plus fort IDF (1,693). Dans le premier document, « cassé » et « lente » pèsent ainsi 0,584 contre 0,345 pour « produit ». Dans le troisième, « produit », répété deux fois, garde le plus fort poids (0,685), mais « solide », présent une seule fois, le suit de près (0,58) : sans l'IDF, il pèserait moitié moins que « produit ».

## `TfidfVectorizer` en pratique

`TfidfVectorizer` accepte tous les paramètres de `CountVectorizer` (`ngram_range`, `min_df`, `stop_words`…) et ajoute ceux de la pondération. Après `fit`, l'attribut `idf_` donne l'IDF de chaque terme.

```python
from sklearn.feature_extraction.text import TfidfVectorizer

corpus = [
    "livraison rapide et produit conforme",
    "livraison en retard et produit cassé",
    "service client rapide et efficace",
    "produit conforme mais livraison en retard",
]
v = TfidfVectorizer()
v.fit(corpus)
idf = sorted(zip(v.idf_, v.get_feature_names_out()))
print("les plus communs :", [(m, round(float(x), 2)) for x, m in idf[:3]])
print("les plus rares :", [(m, round(float(x), 2)) for x, m in idf[-3:]])
```

```text
les plus communs : [('et', 1.22), ('livraison', 1.22), ('produit', 1.22)]
les plus rares : [('efficace', 1.92), ('mais', 1.92), ('service', 1.92)]
```

`float(x)` convertit les nombres NumPy en flottants Python, pour un affichage plus lisible. « et », présent dans trois avis sur quatre, reçoit l'IDF le plus faible, comme « livraison » et « produit » : il est atténué sans qu'il soit nécessaire de le déclarer comme mot vide. C'est l'un des grands atouts de TF-IDF.

## Les mots-clés d'un document

En triant les poids TF-IDF d'un document, on obtient ses termes les plus caractéristiques : c'est une méthode simple d'**extraction de mots-clés**.

```python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

corpus = [
    "Mon colis est arrivé en retard et le carton était abîmé.",
    "Le remboursement promis n'est toujours pas arrivé sur mon compte.",
    "Le service client a été efficace, mon problème de colis est réglé.",
    "Je n'arrive pas à me connecter à mon compte depuis hier.",
]
mots_vides = ["le", "et", "est", "en", "mon", "n", "pas", "sur", "a", "été", "de", "je",
              "à", "me", "depuis", "était"]
v = TfidfVectorizer(stop_words=mots_vides)
X = v.fit_transform(corpus)
mots = v.get_feature_names_out()
for i, ligne in enumerate(X.toarray()):
    ordre = np.argsort(-ligne, kind="stable")
    print(f"document {i} :", [(mots[j], round(float(ligne[j]), 2)) for j in ordre[:4]])
```

```text
document 0 : [('abîmé', 0.49), ('carton', 0.49), ('retard', 0.49), ('arrivé', 0.38)]
document 1 : [('promis', 0.49), ('remboursement', 0.49), ('toujours', 0.49), ('arrivé', 0.38)]
document 2 : [('client', 0.42), ('efficace', 0.42), ('problème', 0.42), ('réglé', 0.42)]
document 3 : [('arrive', 0.53), ('connecter', 0.53), ('hier', 0.53), ('compte', 0.41)]
```

`np.argsort` renvoie les indices qui trieraient le tableau par ordre croissant ; trier `-ligne` revient à commencer par les plus grands poids, et `kind="stable"` départage les égalités dans l'ordre alphabétique des colonnes. Les mots propres à un seul message obtiennent ici des poids égaux et maximaux, tandis que les mots partagés par deux messages (« colis », « compte », « arrivé ») passent derrière. Une courte liste de mots vides évite que « sur » ou « depuis », eux aussi propres à un seul message, ne prennent la tête.

## Les réglages utiles

| Paramètre | Rôle |
|---|---|
| `norm="l2"` | normalisation de chaque document (par défaut) ; `None` pour la désactiver |
| `use_idf=True` | appliquer l'IDF ; `False` donne de simples fréquences normalisées |
| `smooth_idf=True` | le lissage +1 de la formule (évite les divisions par zéro) |
| `sublinear_tf=False` | si `True`, remplace *tf* par 1 + ln(*tf*) : un mot répété 10 fois ne pèse plus 10 fois plus |
| `max_df=0.9` | ignorer les termes présents dans plus de 90 % des documents |

```python
from sklearn.feature_extraction.text import TfidfVectorizer

doc = ["super super super super produit"]
for sub in (False, True):
    v = TfidfVectorizer(sublinear_tf=sub)
    x = v.fit_transform(doc).toarray()[0]
    print(f"sublinear_tf={sub}:", dict(zip(v.get_feature_names_out(), x.round(3).tolist())))
```

```text
sublinear_tf=False: {'produit': 0.243, 'super': 0.97}
sublinear_tf=True: {'produit': 0.386, 'super': 0.922}
```

Sans `sublinear_tf`, le mot répété quatre fois écrase « produit ». Avec l'option, l'écart se réduit : utile pour les textes où certains mots sont répétés par insistance.

## Pourquoi normaliser chaque document ?

La normalisation L2 rend les documents comparables quelle que soit leur longueur. Sans elle, un long avis aurait des valeurs plus grandes qu'un avis court sur le même sujet, simplement parce qu'il contient plus de mots. Cette propriété prépare directement la **similarité cosinus** de la leçon suivante.

## À retenir

- TF-IDF = fréquence du terme dans le document × rareté du terme dans le corpus.
- Dans scikit-learn : `idf = ln((1 + n) / (1 + df)) + 1`, puis normalisation L2 de chaque document.
- Les mots présents partout (« et », « produit ») sont automatiquement atténués.
- Trier les poids TF-IDF d'un document donne ses **mots-clés**.
- `sublinear_tf`, `min_df`, `max_df` et `ngram_range` sont les réglages les plus souvent ajustés.

## Exercices

### Exercice 1 — Calculer un IDF à la main

Dans un corpus de 4 documents, un mot apparaît dans 1 document. Calculez son IDF avec la formule de scikit-learn, puis celui d'un mot présent dans les 4 documents.

```solution-python
import math

n = 4
print(round(math.log((1 + n) / (1 + 1)) + 1, 3))
print(round(math.log((1 + n) / (1 + 4)) + 1, 3))
```

```text
1.916
1.0
```

Le mot rare reçoit un IDF d'environ 1,916 ; le mot présent partout reçoit 1, la valeur minimale.

### Exercice 2 — Mots-clés d'avis

Pour le corpus `["batterie faible et écran rayé", "écran magnifique et batterie solide", "livraison rapide et écran parfait"]`, affichez le mot de plus fort poids TF-IDF de chaque document.

```solution-python
from sklearn.feature_extraction.text import TfidfVectorizer

corpus = ["batterie faible et écran rayé", "écran magnifique et batterie solide",
          "livraison rapide et écran parfait"]
v = TfidfVectorizer()
X = v.fit_transform(corpus).toarray()
mots = v.get_feature_names_out()
for ligne in X:
    print(mots[ligne.argmax()], round(ligne.max(), 3))
```

```text
faible 0.552
magnifique 0.552
livraison 0.52
```

En cas d'égalité, `argmax` renvoie le premier indice, donc le premier mot dans l'ordre alphabétique : « faible » et « rayé » ont le même poids dans le premier document, et c'est « faible » qui s'affiche.

### Exercice 3 — Interpréter un IDF minimal

Pourquoi n'est-il pas indispensable de retirer les mots vides avec TF-IDF ? Dans quel cas est-ce malgré tout utile ?

```solution-text
Un mot vide comme « et » ou « le » apparaît dans presque tous les documents : son IDF est
proche du minimum (1), donc son poids est fortement atténué par rapport aux mots rares.
Les retirer reste utile pour réduire la taille du vocabulaire (mémoire, vitesse) et
lorsque l'on combine des n-grammes : sans filtrage, beaucoup de bigrammes comme
« et le » ou « de la » encombrent la représentation.
```
"""

M3_L3 = r"""
## Mesurer la ressemblance entre deux textes

Une fois les documents transformés en vecteurs, comparer deux textes revient à comparer deux vecteurs. La mesure la plus utilisée en NLP est la **similarité cosinus** : le cosinus de l'angle entre les deux vecteurs.

cos(a, b) = (a · b) / (‖a‖ × ‖b‖)

où `a · b` est le **produit scalaire** (la somme des produits terme à terme) et `‖a‖` la **norme** (la longueur) du vecteur.

| Valeur | Interprétation (vecteurs de comptage ou TF-IDF, toujours positifs) |
|---|---|
| 1 | même direction : mêmes mots dans les mêmes proportions |
| entre 0 et 1 | des mots en commun |
| 0 | aucun mot en commun |

## Le calcul avec NumPy

```python
import numpy as np

def cosinus(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

#                 colis  retard  rembourse  merci
a = np.array([1, 1, 0, 0])      # « colis en retard »
b = np.array([2, 2, 0, 0])      # « colis en retard, colis en retard »
c = np.array([1, 0, 1, 1])      # « colis remboursé, merci »
d = np.array([0, 0, 0, 1])      # « merci »
print(round(cosinus(a, b), 3), round(cosinus(a, c), 3), round(cosinus(a, d), 3))
```

```text
1.0 0.408 0.0
```

Le document `b` répète deux fois `a` : ses comptages sont doublés, mais sa **direction** est la même, et la similarité vaut 1. C'est l'intérêt du cosinus : il compare le **contenu** des documents indépendamment de leur longueur. Les documents `a` et `d` n'ont aucun mot en commun : leur similarité est nulle.

> Les vecteurs TF-IDF de scikit-learn étant déjà normalisés (norme 1), leur similarité cosinus se réduit à un simple produit scalaire.

## La matrice de similarité

`sklearn.metrics.pairwise.cosine_similarity` calcule d'un coup la similarité de chaque document avec chacun des autres.

```python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

corpus = [
    "colis arrivé en retard",
    "mon colis a du retard",
    "remboursement de ma commande",
    "je demande le remboursement de la commande",
]
X = TfidfVectorizer().fit_transform(corpus)
print(np.round(cosine_similarity(X), 2))
```

```text
[[1.   0.38 0.   0.  ]
 [0.38 1.   0.   0.  ]
 [0.   0.   1.   0.45]
 [0.   0.   0.45 1.  ]]
```

La matrice est **symétrique** (la similarité de A avec B est celle de B avec A) et sa diagonale vaut 1 (chaque document est identique à lui-même). Les deux messages sur le retard et les deux sur le remboursement forment deux paires nettement plus proches entre elles qu'avec le reste.

## Un petit moteur de recherche

Avec TF-IDF et le cosinus, on construit en quelques lignes un moteur de recherche dans une FAQ : on vectorise les questions connues, puis on renvoie celle qui ressemble le plus à la demande de l'utilisateur.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq = [
    "Comment suivre ma livraison ?",
    "Comment obtenir le remboursement d'une commande ?",
    "Comment modifier mon mot de passe ?",
    "Quels sont les délais de livraison à l'étranger ?",
    "Comment télécharger ma facture ?",
]
vectoriseur = TfidfVectorizer()
X_faq = vectoriseur.fit_transform(faq)

def rechercher(demande):
    scores = cosine_similarity(vectoriseur.transform([demande]), X_faq)[0]
    meilleur = scores.argmax()
    return faq[meilleur], round(float(scores[meilleur]), 2)

for demande in ["je veux suivre la livraison de mon colis",
                "j'ai oublié mon mot de passe",
                "où est ma facture",
                "je souhaite être remboursé"]:
    print(demande, "->", rechercher(demande))
```

```text
je veux suivre la livraison de mon colis -> ('Comment suivre ma livraison ?', 0.56)
j'ai oublié mon mot de passe -> ('Comment modifier mon mot de passe ?', 0.86)
où est ma facture -> ('Comment télécharger ma facture ?', 0.75)
je souhaite être remboursé -> ('Comment suivre ma livraison ?', 0.0)
```

Les trois premières demandes trouvent la bonne question. La dernière échoue : « remboursé » et « remboursement » sont deux tokens différents pour le vectoriseur, et la demande n'a **aucun mot en commun** avec la bonne question. Le score de 0 le montre : la réponse renvoyée est simplement la première de la liste.

> Affichez toujours le **score** avec le résultat : un score nul ou très faible signifie « je n'ai rien trouvé », pas « voici la meilleure réponse ». Fixez un seuil en dessous duquel vous orientez vers un humain.

## Mieux résister aux variantes : les n-grammes de caractères

Pour rapprocher « remboursé » de « remboursement », on peut vectoriser des **n-grammes de caractères** (module 2). Avec `analyzer="char_wb"`, scikit-learn découpe chaque mot, entouré d'espaces, en n-grammes de caractères.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq = [
    "Comment suivre ma livraison ?",
    "Comment obtenir le remboursement d'une commande ?",
    "Comment modifier mon mot de passe ?",
    "Quels sont les délais de livraison à l'étranger ?",
    "Comment télécharger ma facture ?",
]
vectoriseur = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
X_faq = vectoriseur.fit_transform(faq)
print(X_faq.shape[1], "n-grammes de caractères dans le vocabulaire")
for demande in ["je souhaite être remboursé", "mon mot de pass a expiré", "suivi de livraizon"]:
    scores = cosine_similarity(vectoriseur.transform([demande]), X_faq)[0]
    print(demande, "->", faq[scores.argmax()], round(scores.max(), 2))
```

```text
291 n-grammes de caractères dans le vocabulaire
je souhaite être remboursé -> Comment obtenir le remboursement d'une commande ? 0.42
mon mot de pass a expiré -> Comment modifier mon mot de passe ? 0.66
suivi de livraizon -> Comment suivre ma livraison ? 0.6
```

« remboursé » partage maintenant de nombreux n-grammes avec « remboursement », et même la faute de frappe « livraizon » est rattrapée. Le prix à payer : un vocabulaire beaucoup plus grand et des scores moins faciles à interpréter. Pour rapprocher de vrais synonymes (« rembourser » et « récupérer mon argent »), il faudra des représentations qui capturent le **sens** : les plongements du module 5.

## Détecter des doublons

La même technique repère les messages quasi identiques, par exemple un client qui envoie plusieurs fois la même réclamation. On compare toutes les paires et on garde celles qui dépassent un seuil.

```python
from itertools import combinations
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

messages = [
    "Bonjour, mon colis n'est pas arrivé.",
    "Ma facture est introuvable dans mon espace client.",
    "Bonjour, mon colis n'est toujours pas arrivé !",
    "Je n'arrive pas à me connecter.",
]
S = cosine_similarity(TfidfVectorizer().fit_transform(messages))
for i, j in combinations(range(len(messages)), 2):
    if S[i, j] > 0.7:
        print(f"messages {i} et {j} : similarité {S[i, j]:.2f}")
```

```text
messages 0 et 2 : similarité 0.87
```

`combinations(range(n), 2)` produit chaque paire une seule fois. Le seuil (ici 0,7) se choisit en examinant des exemples réels.

## À retenir

- La **similarité cosinus** compare la direction de deux vecteurs : 1 = même contenu, 0 = aucun mot commun.
- Elle ne dépend pas de la longueur des documents ; sur des vecteurs TF-IDF normalisés, c'est un produit scalaire.
- `cosine_similarity` calcule une matrice symétrique, de diagonale égale à 1.
- TF-IDF + cosinus suffisent pour un moteur de recherche simple ; affichez toujours le score et fixez un seuil.
- Les n-grammes de caractères (`analyzer="char_wb"`) résistent aux variantes et aux fautes, pas aux synonymes.

## Exercices

### Exercice 1 — Cosinus à la main

Calculez la similarité cosinus entre `[1, 2, 0]` et `[2, 1, 1]`, d'abord avec NumPy, puis vérifiez avec `cosine_similarity`.

```solution-python
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

a = np.array([1, 2, 0])
b = np.array([2, 1, 1])
print(round(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)), 4))
print(cosine_similarity([a], [b]).round(4))
```

```text
0.7303
[[0.7303]]
```

Produit scalaire : 1×2 + 2×1 + 0×1 = 4 ; normes : √5 et √6 ; 4 / √30 ≈ 0,7303.

### Exercice 2 — Le document le plus proche

Avec le corpus `["batterie qui chauffe", "écran cassé à la livraison", "la batterie se décharge vite", "écran qui scintille"]`, trouvez le document le plus proche de la requête `"problème de batterie"` (TF-IDF de mots).

```solution-python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

corpus = ["batterie qui chauffe", "écran cassé à la livraison",
          "la batterie se décharge vite", "écran qui scintille"]
v = TfidfVectorizer()
X = v.fit_transform(corpus)
scores = cosine_similarity(v.transform(["problème de batterie"]), X)[0]
print(scores.round(2))
print(corpus[scores.argmax()])
```

```text
[0.53 0.   0.38 0.  ]
batterie qui chauffe
```

Seul le mot « batterie » est commun à la requête et au corpus. Il pèse davantage dans le document le plus court, d'où un score plus élevé pour « batterie qui chauffe ».

### Exercice 3 — Un seuil de réponse

Modifiez la fonction `rechercher` du moteur de FAQ pour qu'elle renvoie `"Aucune réponse trouvée, un conseiller va vous répondre."` quand le meilleur score est inférieur à 0,2. Testez avec `"je souhaite être remboursé"` et `"comment suivre ma livraison"`.

```solution-python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq = [
    "Comment suivre ma livraison ?",
    "Comment obtenir le remboursement d'une commande ?",
    "Comment modifier mon mot de passe ?",
    "Quels sont les délais de livraison à l'étranger ?",
    "Comment télécharger ma facture ?",
]
vectoriseur = TfidfVectorizer()
X_faq = vectoriseur.fit_transform(faq)

def rechercher(demande, seuil=0.2):
    scores = cosine_similarity(vectoriseur.transform([demande]), X_faq)[0]
    if scores.max() < seuil:
        return "Aucune réponse trouvée, un conseiller va vous répondre."
    return faq[scores.argmax()]

print(rechercher("je souhaite être remboursé"))
print(rechercher("comment suivre ma livraison"))
```

```text
Aucune réponse trouvée, un conseiller va vous répondre.
Comment suivre ma livraison ?
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Classer des documents
# ---------------------------------------------------------------------------
M4_L1 = r"""
## La classification de documents

**Classer** un document, c'est lui attribuer une **étiquette** parmi un ensemble fixé : « positif » ou « négatif » pour un avis, « livraison », « paiement » ou « compte » pour un message au service client, « indésirable » ou non pour un courriel. C'est un problème d'**apprentissage supervisé** : on dispose d'exemples déjà étiquetés, et l'on entraîne un modèle à reproduire ces étiquettes sur de nouveaux textes.

La recette est toujours la même :

1. réunir des textes étiquetés ;
2. les séparer en un jeu d'**entraînement** et un jeu de **test** ;
3. vectoriser les textes (TF-IDF le plus souvent) ;
4. entraîner un classifieur sur les vecteurs d'entraînement ;
5. mesurer la qualité sur le jeu de test, jamais vu pendant l'entraînement.

## Le corpus du module

Pour que chaque exemple reste court et exécutable seul, nous **générons** un corpus d'avis clients à partir de fragments de phrases. Chaque avis réunit deux fragments de sa polarité et un fragment neutre ; environ un avis sur trois est **nuancé** et contient aussi un fragment de la polarité opposée, ce qui rend la tâche moins triviale. C'est un corpus d'apprentissage : de vrais avis sont bien plus variés, et un modèle se construit toujours sur des données réelles de votre domaine.

```python
import random

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:          # avis nuancé : un fragment de l'autre polarité
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
for t, e in list(zip(textes, etiquettes))[:4]:
    print(f"{e:8} | {t}")
print(etiquettes.count("positif"), "positifs,", etiquettes.count("negatif"), "négatifs")
```

```text
negatif  | Ne fonctionne pas, deuxième achat chez eux, livraison en retard.
negatif  | Colis abîmé, offert pour un anniversaire, très déçu.
negatif  | Produit cassé, mauvaise qualité, offert pour un anniversaire.
negatif  | Remboursement demandé, produit cassé, utilisé tous les jours.
52 positifs, 68 négatifs
```

Les deux classes ne sont pas parfaitement équilibrées, comme souvent dans la réalité. Les blocs suivants recopient la fonction `generer_avis` pour rester exécutables seuls ; vous pouvez la placer dans un module `donnees.py` et l'importer dans vos propres scripts.

## Séparer entraînement et test

`train_test_split` découpe les données au hasard. Deux réglages sont importants en classification :

- `stratify=etiquettes` conserve la proportion de chaque classe dans les deux jeux ;
- `random_state` fixe le hasard, pour obtenir le même découpage à chaque exécution.

## Un pipeline TF-IDF + régression logistique

Plutôt que d'appeler séparément le vectoriseur et le classifieur, on les enchaîne dans un **`Pipeline`**. Le pipeline se comporte comme un seul modèle : `fit` apprend le vocabulaire **et** le classifieur sur l'entraînement, `predict` applique les deux étapes aux nouveaux textes. La **régression logistique** (`LogisticRegression`) est un classifieur linéaire rapide, qui fonctionne très bien sur les vecteurs TF-IDF.

```python
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
X_train, X_test, y_train, y_test = train_test_split(
    textes, etiquettes, test_size=0.25, stratify=etiquettes, random_state=0)

modele = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression()),
])
modele.fit(X_train, y_train)
print(len(X_train), "avis d'entraînement,", len(X_test), "avis de test")
print("exactitude sur le test :", round(modele.score(X_test, y_test), 3))

nouveaux = ["Livraison rapide et produit conforme, merci !",
            "Colis abîmé et notice incompréhensible.",
            "Très bonne qualité mais livraison en retard."]
print(modele.predict(nouveaux))
print(modele.predict_proba(nouveaux).round(2))
print(modele.classes_)
```

```text
90 avis d'entraînement, 30 avis de test
exactitude sur le test : 0.9
['positif' 'negatif' 'positif']
[[0.37 0.63]
 [0.77 0.23]
 [0.46 0.54]]
['negatif' 'positif']
```

L'**exactitude** (*accuracy*) est la proportion d'avis du test correctement classés. Les trois nouveaux avis reçoivent une étiquette plausible, mais avec des confiances différentes : le troisième, qui mélange un compliment et un reproche, obtient des probabilités proches de 0,5 (0,46 / 0,54) ; le modèle hésite. Même le premier avis, pourtant net, n'obtient que 0,63 : avec 90 avis d'entraînement et la régularisation appliquée par défaut, les probabilités restent modérées. Les colonnes de `predict_proba` suivent l'ordre de `classes_` (ordre alphabétique des étiquettes).

## Pourquoi un pipeline ?

Le pipeline n'est pas qu'un raccourci d'écriture. Il garantit que le vocabulaire et les IDF sont calculés **uniquement sur l'entraînement**. Si l'on vectorisait tout le corpus avant de le découper, les IDF tiendraient compte des documents de test : une **fuite de données** (*data leakage*) qui rend l'évaluation trop optimiste. Avec un pipeline, cette erreur devient impossible, y compris pendant la validation croisée (leçon suivante).

| Sans pipeline (à éviter) | Avec pipeline |
|---|---|
| `X = TfidfVectorizer().fit_transform(tous_les_textes)` puis découpage | découpage d'abord, puis `modele.fit(X_train, y_train)` |
| IDF influencés par le test | IDF appris sur l'entraînement seul |
| deux objets à sauvegarder et à appliquer dans le bon ordre | un seul objet `modele` |

## Changer de classifieur

Grâce à l'interface commune de scikit-learn, essayer un autre classifieur ne change qu'une ligne. Le **Bayes naïf multinomial** (`MultinomialNB`) est un classique de la classification de textes : très rapide, il donne souvent une bonne première référence.

```python
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
X_train, X_test, y_train, y_test = train_test_split(
    textes, etiquettes, test_size=0.25, stratify=etiquettes, random_state=0)
for nom, clf in [("régression logistique", LogisticRegression()), ("Bayes naïf", MultinomialNB())]:
    modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", clf)]).fit(X_train, y_train)
    print(f"{nom:22} exactitude test = {modele.score(X_test, y_test):.3f}")
```

```text
régression logistique  exactitude test = 0.900
Bayes naïf             exactitude test = 0.867
```

Sur 30 avis de test, une seule erreur fait varier l'exactitude d'environ 0,033 : un écart de cet ordre ne permet pas de départager deux modèles. La leçon suivante montre comment obtenir une estimation plus fiable.

## À retenir

- Classer des documents est un problème supervisé : textes étiquetés → entraînement → évaluation sur un test séparé.
- `train_test_split(..., stratify=y, random_state=...)` conserve les proportions et rend le découpage reproductible.
- Un `Pipeline` enchaîne vectoriseur et classifieur et **évite la fuite de données**.
- `predict` donne l'étiquette, `predict_proba` la confiance ; ses colonnes suivent `classes_`.
- Changer de classifieur (régression logistique, Bayes naïf…) ne change qu'une ligne.

## Exercices

### Exercice 1 — Classer des messages par thème

Entraînez un pipeline TF-IDF + régression logistique sur les messages ci-dessous, puis prédisez le thème de `"mon colis est en retard"` et de `"erreur de paiement par carte"`.

```solution-python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

messages = ["colis perdu", "retard de livraison", "colis abîmé à la livraison",
            "paiement refusé", "carte bancaire débitée deux fois", "facture de paiement erronée"]
themes = ["livraison", "livraison", "livraison", "paiement", "paiement", "paiement"]
modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression())])
modele.fit(messages, themes)
print(modele.predict(["mon colis est en retard", "erreur de paiement par carte"]))
```

```text
['livraison' 'paiement']
```

Avec six exemples seulement, le modèle s'appuie sur quelques mots (« colis », « retard », « paiement », « carte ») : c'est suffisant pour ces deux phrases, pas pour un usage réel.

### Exercice 2 — Repérer la fuite de données

Ce code s'exécute sans erreur. A-t-il pourtant un problème ? Expliquez.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

textes = ["livraison rapide", "produit cassé", "très satisfait", "très déçu",
          "je recommande", "colis abîmé", "notice claire", "trop cher"]
etiquettes = ["positif", "negatif"] * 4
vectoriseur = TfidfVectorizer()
X = vectoriseur.fit_transform(textes)
X_train, X_test, y_train, y_test = train_test_split(X, etiquettes, random_state=0)
clf = LogisticRegression().fit(X_train, y_train)
print(clf.score(X_test, y_test))
```

```solution-text
Oui : le vectoriseur est ajusté sur TOUS les textes, y compris ceux du futur jeu de test.
Le vocabulaire et les IDF « connaissent » donc les documents de test : c'est une fuite de données,
et le score obtenu est trop optimiste. Il faut découper d'abord, puis ajuster le vectoriseur
sur l'entraînement seulement — le plus simple est un Pipeline :
modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression())]).fit(X_train, y_train)
où X_train contient cette fois les textes bruts.
```
"""

M4_L2 = r"""
## L'exactitude ne suffit pas

Une exactitude de 0,90 paraît excellente… sauf si 90 % des messages appartiennent à la même classe : un « modèle » qui répond toujours cette classe obtiendrait le même score sans rien avoir appris. Pour juger un classifieur, il faut :

1. le comparer à une **référence naïve** ;
2. regarder **quelles erreurs** il commet, classe par classe ;
3. estimer sa performance de façon **stable**, par validation croisée.

## La référence naïve : `DummyClassifier`

`DummyClassifier(strategy="most_frequent")` prédit toujours la classe majoritaire de l'entraînement. Tout modèle sérieux doit faire nettement mieux.

```python
import random
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
X_train, X_test, y_train, y_test = train_test_split(
    textes, etiquettes, test_size=0.25, stratify=etiquettes, random_state=0)
reference = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression())]).fit(X_train, y_train)
print("référence naïve :", round(reference.score(X_test, y_test), 3))
print("TF-IDF + logistique :", round(modele.score(X_test, y_test), 3))
```

```text
référence naïve : 0.567
TF-IDF + logistique : 0.9
```

La référence obtient déjà plus de 0,5 car les avis négatifs sont majoritaires. Le modèle fait nettement mieux : il a réellement appris quelque chose.

## La matrice de confusion

La **matrice de confusion** croise les classes réelles (en lignes) et les classes prédites (en colonnes). La diagonale contient les bonnes réponses ; tout le reste, les erreurs.

## Précision, rappel et F1

Pour une classe donnée, par exemple « negatif » :

- la **précision** (*precision*) répond à « parmi les avis que j'ai déclarés négatifs, combien le sont vraiment ? » ;
- le **rappel** (*recall*) répond à « parmi les avis réellement négatifs, combien en ai-je trouvé ? » ;
- le **F1** est la moyenne harmonique des deux : il n'est élevé que si précision et rappel le sont tous les deux.

`classification_report` affiche ces trois mesures pour chaque classe, ainsi que le **support** (le nombre d'exemples réels de la classe).

```python
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
X_train, X_test, y_train, y_test = train_test_split(
    textes, etiquettes, test_size=0.25, stratify=etiquettes, random_state=0)
modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression())]).fit(X_train, y_train)
y_pred = modele.predict(X_test)
print(modele.classes_)
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred, digits=3))
for texte, vrai, predit in zip(X_test, y_test, y_pred):
    if vrai != predit:
        print(f"ERREUR réel={vrai}, prédit={predit} : {texte}")
```

```text
['negatif' 'positif']
[[17  0]
 [ 3 10]]
              precision    recall  f1-score   support

     negatif      0.850     1.000     0.919        17
     positif      1.000     0.769     0.870        13

    accuracy                          0.900        30
   macro avg      0.925     0.885     0.894        30
weighted avg      0.915     0.900     0.898        30

ERREUR réel=positif, prédit=negatif : Je recommande, service client réactif, commande passée lundi.
ERREUR réel=positif, prédit=negatif : Colis abîmé, utilisé tous les jours, produit conforme, bien emballé.
ERREUR réel=positif, prédit=negatif : Utilisé tous les jours, je recommande, remboursement demandé, livraison rapide.
```

Lisez la matrice ligne par ligne, dans l'ordre de `classes_`. La dernière partie du bloc est une **analyse d'erreurs** : afficher les textes mal classés est la meilleure façon de comprendre les faiblesses d'un modèle. Ici, les trois erreurs vont dans le même sens (des avis positifs classés négatifs), d'où un rappel plus faible pour « positif ». Deux d'entre elles concernent des avis **nuancés**, qui mêlent des fragments des deux polarités : on s'y attendait. La première est plus instructive : un avis entièrement positif est mal classé. Les mots « je » et « service client » apparaissent aussi dans des fragments négatifs (« je ne recommande pas », « service client injoignable ») ; la leçon suivante montre comment les bigrammes et l'examen des coefficients aident à comprendre et à corriger ce type d'erreur.

| Ligne du rapport | Signification |
|---|---|
| `accuracy` | exactitude globale |
| `macro avg` | moyenne simple des classes : chaque classe compte autant |
| `weighted avg` | moyenne pondérée par le support : les grandes classes comptent plus |

> Quelle mesure privilégier ? Cela dépend du coût des erreurs. Pour repérer les avis négatifs à traiter en priorité, on veut un bon **rappel** sur « negatif » (n'en laisser passer aucun), quitte à vérifier quelques faux positifs.

## La validation croisée

Avec 30 avis de test, le score dépend beaucoup du hasard du découpage. La **validation croisée** (*cross-validation*) répète l'expérience : les données sont divisées en *k* parties (*folds*) ; chaque partie sert une fois de test pendant que les *k − 1* autres servent à l'entraînement. On obtient *k* scores, dont on regarde la moyenne et la dispersion.

```python
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
for nom, clf in [("régression logistique", LogisticRegression()), ("Bayes naïf", MultinomialNB())]:
    modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", clf)])
    scores = cross_val_score(modele, textes, etiquettes, cv=cv, scoring="f1_macro")
    print(f"{nom:22} F1 macro = {scores.mean():.3f} ± {scores.std():.3f}  {scores.round(2)}")
```

```text
régression logistique  F1 macro = 0.923 ± 0.056  [0.96 0.91 0.91 1.   0.83]
Bayes naïf             F1 macro = 0.904 ± 0.063  [0.96 0.86 0.87 1.   0.83]
```

`StratifiedKFold` conserve la proportion des classes dans chaque partie ; `shuffle=True` avec `random_state` mélange les données de façon reproductible. Le paramètre `scoring="f1_macro"` remplace l'exactitude par le F1 moyen des deux classes, plus informatif en cas de déséquilibre. Comme le pipeline est réentraîné à chaque partie, le vectoriseur ne voit jamais les données de test : pas de fuite.

> La dispersion (l'écart type affiché après ±) est aussi importante que la moyenne : si les intervalles de deux modèles se recouvrent largement, la différence n'est pas démontrée.

## À retenir

- Comparez toujours votre modèle à une **référence naïve** (`DummyClassifier`).
- La **matrice de confusion** montre quelles classes sont confondues ; lisez-la dans l'ordre de `classes_`.
- **Précision** : fiabilité des prédictions d'une classe ; **rappel** : part de la classe retrouvée ; **F1** : compromis des deux.
- Affichez et lisez les textes mal classés : l'analyse d'erreurs guide les améliorations.
- La **validation croisée** stratifiée donne une estimation plus stable ; regardez la moyenne et la dispersion.

## Exercices

### Exercice 1 — Calculer précision et rappel à la main

Un classifieur de messages « urgent » / « normal » produit, pour la classe « urgent » : 8 vrais positifs, 2 faux positifs et 4 faux négatifs. Calculez la précision, le rappel et le F1 de la classe « urgent ».

```solution-python
vp, fp, fn = 8, 2, 4
precision = vp / (vp + fp)
rappel = vp / (vp + fn)
f1 = 2 * precision * rappel / (precision + rappel)
print(round(precision, 3), round(rappel, 3), round(f1, 3))
```

```text
0.8 0.667 0.727
```

80 % des messages déclarés urgents le sont vraiment, mais un tiers des messages urgents ont été manqués (rappel 0,667).

### Exercice 2 — Lire une matrice de confusion

Avec `y_vrai = ["spam", "normal", "spam", "normal", "spam", "normal"]` et `y_pred = ["spam", "spam", "normal", "normal", "spam", "normal"]`, affichez la matrice de confusion et le rapport de classification. Combien de spams ont été manqués ?

```solution-python
from sklearn.metrics import classification_report, confusion_matrix

y_vrai = ["spam", "normal", "spam", "normal", "spam", "normal"]
y_pred = ["spam", "spam", "normal", "normal", "spam", "normal"]
print(confusion_matrix(y_vrai, y_pred, labels=["normal", "spam"]))
print(classification_report(y_vrai, y_pred, digits=3))
```

```text
[[2 1]
 [1 2]]
              precision    recall  f1-score   support

      normal      0.667     0.667     0.667         3
        spam      0.667     0.667     0.667         3

    accuracy                          0.667         6
   macro avg      0.667     0.667     0.667         6
weighted avg      0.667     0.667     0.667         6
```

Ligne « spam » (la seconde) : 1 spam prédit « normal », donc 1 spam manqué sur 3 (rappel 0,667).
"""

M4_L3 = r"""
## Régler les hyperparamètres

Un pipeline de classification comporte de nombreux réglages : taille des n-grammes, `min_df`, `sublinear_tf`, force de régularisation du classifieur… Ce sont des **hyperparamètres** : ils ne sont pas appris par `fit`, c'est à vous de les choisir. `GridSearchCV` essaie toutes les combinaisons d'une grille et retient celle qui obtient le meilleur score en **validation croisée sur l'entraînement**.

Dans un pipeline, on désigne un paramètre par `<nom de l'étape>__<paramètre>` (deux tirets bas) : `tfidf__ngram_range` règle `ngram_range` de l'étape nommée `tfidf`.

Pour la régression logistique, le paramètre `C` contrôle la **régularisation** : plus `C` est petit, plus le modèle est contraint (coefficients plus petits, moins de risque de surapprentissage) ; plus il est grand, plus le modèle colle aux données d'entraînement.

```python
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
X_train, X_test, y_train, y_test = train_test_split(
    textes, etiquettes, test_size=0.25, stratify=etiquettes, random_state=0)
pipeline = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression())])
grille = {
    "tfidf__ngram_range": [(1, 1), (1, 2)],
    "tfidf__sublinear_tf": [False, True],
    "clf__C": [0.1, 1, 10],
}
recherche = GridSearchCV(pipeline, grille, cv=StratifiedKFold(5, shuffle=True, random_state=0),
                         scoring="f1_macro")
recherche.fit(X_train, y_train)
print("combinaisons testées :", len(recherche.cv_results_["params"]))
print("meilleurs réglages :", recherche.best_params_)
print("F1 macro en validation croisée :", round(recherche.best_score_, 3))
print("F1 macro sur le test :", round(recherche.score(X_test, y_test), 3))
```

```text
combinaisons testées : 12
meilleurs réglages : {'clf__C': 10, 'tfidf__ngram_range': (1, 2), 'tfidf__sublinear_tf': False}
F1 macro en validation croisée : 0.977
F1 macro sur le test : 0.894
```

La grille compte 2 × 2 × 3 = 12 combinaisons, chacune évaluée sur 5 parties : 60 entraînements. Après la recherche, `GridSearchCV` réentraîne automatiquement le meilleur pipeline sur tout l'entraînement ; `recherche.score` l'applique au test, utilisé **une seule fois**, à la fin. Attention : `score` utilise alors la métrique choisie dans `scoring` (ici le F1 macro), et non l'exactitude.

> Ne choisissez jamais vos réglages en regardant le score du jeu de test : il deviendrait un second jeu d'entraînement, et vous perdriez votre seule mesure honnête de la performance.

## Interpréter un modèle linéaire

La régression logistique attribue un **coefficient** à chaque terme du vocabulaire. Avec deux classes, un coefficient positif pousse vers la seconde classe de `classes_` (ici « positif »), un coefficient négatif vers la première (« negatif »). Les termes aux coefficients les plus extrêmes sont donc les plus influents.

```python
import random
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
modele = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
                   ("clf", LogisticRegression(C=10))]).fit(textes, etiquettes)
mots = modele.named_steps["tfidf"].get_feature_names_out()
coefs = modele.named_steps["clf"].coef_[0]
ordre = np.argsort(coefs)
print(modele.named_steps["clf"].classes_)
print("vers « negatif » :", [(mots[i], round(float(coefs[i]), 1)) for i in ordre[:5]])
print("vers « positif » :", [(mots[i], round(float(coefs[i]), 1)) for i in ordre[-5:][::-1]])
print("neutres :", {m: round(float(coefs[list(mots).index(m)]), 2) for m in ["reçu hier", "lundi"]})
```

```text
['negatif' 'positif']
vers « negatif » : [('pas', -2.8), ('ne', -2.8), ('demandé', -2.3), ('remboursement', -2.3), ('remboursement demandé', -2.3)]
vers « positif » : [('claire', 2.6), ('notice claire', 2.6), ('satisfait', 2.4), ('très satisfait', 2.4), ('rapide', 2.3)]
neutres : {'reçu hier': 0.42, 'lundi': 0.05}
```

`named_steps` donne accès à chaque étape du pipeline. Les termes les plus influents sont cohérents avec le sens des avis, tandis que les fragments neutres (« reçu hier », « lundi ») ont des coefficients bien plus faibles. Celui de « reçu hier » n'est pas nul pour autant : par hasard, ce fragment apparaît un peu plus souvent dans des avis positifs du corpus, et le modèle l'a appris. Cette vérification est indispensable : si un mot sans rapport avec la tâche (un nom de produit, une signature, une date) apparaissait parmi les plus influents, ce serait le signe d'un biais dans les données.

## La négation, encore

Les bigrammes permettent-ils de traiter « je ne recommande pas » ? Comparons deux modèles entraînés sur les mêmes avis, l'un avec des unigrammes seuls, l'autre avec des unigrammes et bigrammes.

```python
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

POSITIF = ["livraison rapide", "produit conforme", "très bonne qualité", "je recommande",
           "service client réactif", "bien emballé", "fonctionne parfaitement", "très satisfait",
           "bon rapport qualité prix", "notice claire", "batterie qui tient longtemps", "rien à redire"]
NEGATIF = ["livraison en retard", "produit cassé", "mauvaise qualité", "je ne recommande pas",
           "service client injoignable", "colis abîmé", "ne fonctionne pas", "très déçu",
           "trop cher pour ce que c'est", "notice incompréhensible", "batterie qui ne tient pas",
           "remboursement demandé"]
NEUTRE = ["commande passée lundi", "acheté pour mon fils", "deuxième achat chez eux",
          "reçu hier", "offert pour un anniversaire", "utilisé tous les jours"]

def generer_avis(n, graine=0):
    rng = random.Random(graine)
    textes, etiquettes = [], []
    for _ in range(n):
        etiquette = rng.choice(["positif", "negatif"])
        source, autre = (POSITIF, NEGATIF) if etiquette == "positif" else (NEGATIF, POSITIF)
        morceaux = rng.sample(source, 2) + [rng.choice(NEUTRE)]
        if rng.random() < 0.3:
            morceaux.append(rng.choice(autre))
        rng.shuffle(morceaux)
        textes.append(", ".join(morceaux).capitalize() + ".")
        etiquettes.append(etiquette)
    return textes, etiquettes

textes, etiquettes = generer_avis(120)
tests = ["Je ne recommande pas.", "Rien à redire, pas déçu.", "Pas déçu, je recommande.",
         "Pas très satisfait."]
for ngram in [(1, 1), (1, 2)]:
    modele = Pipeline([("tfidf", TfidfVectorizer(ngram_range=ngram)),
                       ("clf", LogisticRegression(C=10))]).fit(textes, etiquettes)
    probas = modele.predict_proba(tests)[:, 1].round(2).tolist()
    print(ngram, dict(zip(tests, probas)))
```

```text
(1, 1) {'Je ne recommande pas.': 0.06, 'Rien à redire, pas déçu.': 0.35, 'Pas déçu, je recommande.': 0.07, 'Pas très satisfait.': 0.74}
(1, 2) {'Je ne recommande pas.': 0.04, 'Rien à redire, pas déçu.': 0.69, 'Pas déçu, je recommande.': 0.35, 'Pas très satisfait.': 0.78}
```

Les valeurs affichées sont les probabilités de la classe « positif ». Les phrases de test sont très courtes, donc chaque terme pèse lourd : c'est un test de compréhension du modèle, pas une mesure de performance.

- « Je ne recommande pas » est bien classé par les deux modèles. Ce n'est pas que le modèle à unigrammes comprenne la négation : dans ce corpus, « ne » et « pas » n'apparaissent **que** dans des fragments négatifs, et le modèle a simplement appris que « pas » annonce un avis négatif.
- Ce raccourci se retourne contre lui avec « pas déçu », une tournure positive : le modèle à unigrammes classe les deux avis suivants comme négatifs. Avec les bigrammes, une partie du poids négatif passe de « déçu » au bigramme « très déçu », absent ici : « Rien à redire, pas déçu » devient positif, et « Pas déçu, je recommande » se rapproche de 0,5 sans franchir le seuil.
- « Pas très satisfait » est classé positif par les deux modèles : cette tournure n'a jamais été vue, et « très satisfait » pèse vers le positif.

Les n-grammes ne « comprennent » donc pas la négation : ils ne reconnaissent que les tournures **vues pendant l'entraînement**. Des données d'entraînement variées (contenant aussi « pas déçu », « pas très satisfait »…) restent le meilleur remède ; les modèles contextuels du module 5 traitent mieux ces cas, sans les résoudre totalement.

## Une démarche d'amélioration

| Étape | Question à se poser |
|---|---|
| Données | Les étiquettes sont-elles fiables ? Les classes bien représentées ? |
| Référence | Le modèle bat-il nettement `DummyClassifier` ? |
| Prétraitement | Normalisation, mots vides (sans la négation !), racinisation : mesurez l'effet de chaque option. |
| Représentation | Unigrammes, bigrammes, n-grammes de caractères, `min_df`, `sublinear_tf`. |
| Modèle | Régression logistique, Bayes naïf, SVM linéaire (`LinearSVC`) ; réglage de `C`. |
| Analyse | Erreurs typiques, termes les plus influents, biais éventuels. |

Pour des textes courts et un corpus de taille modeste, la combinaison **TF-IDF + modèle linéaire** reste une référence solide, rapide à entraîner et facile à expliquer. C'est toujours elle qu'il faut essayer en premier, avant des modèles plus lourds (module 5).

## À retenir

- `GridSearchCV` choisit les hyperparamètres par validation croisée **sur l'entraînement** ; le test sert une seule fois.
- Dans un pipeline, un paramètre se nomme `etape__parametre`.
- `C` règle la régularisation de la régression logistique : petit = modèle plus contraint.
- Les coefficients d'un modèle linéaire montrent les termes les plus influents : vérifiez qu'ils ont du sens.
- Les bigrammes aident sur les négations vues à l'entraînement, sans réellement comprendre la négation.

## Exercices

### Exercice 1 — Nommer les paramètres

Pour le pipeline `Pipeline([("vect", CountVectorizer()), ("nb", MultinomialNB())])`, écrivez une grille qui teste `ngram_range` (1, 1) et (1, 2), et le paramètre `alpha` de `MultinomialNB` aux valeurs 0,1 et 1. Combien de combinaisons contient-elle ?

```solution-python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import ParameterGrid
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

pipeline = Pipeline([("vect", CountVectorizer()), ("nb", MultinomialNB())])
grille = {"vect__ngram_range": [(1, 1), (1, 2)], "nb__alpha": [0.1, 1]}
print(len(ParameterGrid(grille)))
print(sorted(k for k in pipeline.get_params() if k in grille))
```

```text
4
['nb__alpha', 'vect__ngram_range']
```

2 × 2 = 4 combinaisons. `ParameterGrid` énumère la grille et `get_params()` liste les noms valides des paramètres d'un pipeline : pratique pour vérifier l'orthographe avant de lancer une recherche.

### Exercice 2 — Les termes d'un modèle thématique

Entraînez une régression logistique sur les messages ci-dessous et affichez, pour la classe « paiement », les trois termes au plus fort coefficient. Indice : avec deux classes, `coef_[0]` pousse vers `classes_[1]`.

```solution-python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

messages = ["colis perdu", "retard de livraison", "colis abîmé à la livraison",
            "paiement refusé", "carte bancaire débitée deux fois", "facture de paiement erronée"]
themes = ["livraison", "livraison", "livraison", "paiement", "paiement", "paiement"]
modele = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression())]).fit(messages, themes)
mots = modele.named_steps["tfidf"].get_feature_names_out()
coefs = modele.named_steps["clf"].coef_[0]
print(modele.named_steps["clf"].classes_)
print([mots[i] for i in np.argsort(coefs)[-3:][::-1]])
```

```text
['livraison' 'paiement']
['paiement', 'refusé', 'facture']
```

« paiement » est le seul terme présent dans deux messages de la classe : il obtient le plus fort coefficient.
"""

# ---------------------------------------------------------------------------
# Module 5 — Plongements, transformers et projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Les limites des représentations creuses

Dans un sac de mots ou en TF-IDF, chaque mot est une **colonne indépendante**. Deux synonymes n'ont rien en commun : « voiture » et « automobile » sont aussi éloignés que « voiture » et « banane ». On parle de représentation **creuse** et **orthogonale** : chaque mot correspond à un vecteur *one-hot* (un seul 1, des 0 partout ailleurs), et deux vecteurs one-hot différents ont toujours une similarité cosinus nulle.

```python
import numpy as np

vocabulaire = ["voiture", "automobile", "banane"]
one_hot = np.eye(len(vocabulaire))
print(one_hot)
print("voiture · automobile =", one_hot[0] @ one_hot[1])
print("voiture · banane =", one_hot[0] @ one_hot[2])
```

```text
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
voiture · automobile = 0.0
voiture · banane = 0.0
```

Les **plongements de mots** (*word embeddings*) remplacent ces vecteurs par des vecteurs **denses** de petite dimension (quelques dizaines à quelques centaines de nombres), appris de façon que les mots de sens proche aient des vecteurs proches.

## L'hypothèse distributionnelle

Comment une machine pourrait-elle deviner que « chat » et « chien » sont proches ? Grâce à une idée formulée par des linguistes au milieu du XXᵉ siècle, l'**hypothèse distributionnelle** : *des mots qui apparaissent dans des contextes semblables ont des sens semblables*. « Le ___ dort sur le canapé », « le ___ mange ses croquettes » : les mots qui remplissent ces trous ont quelque chose en commun.

## Première approche : compter les cooccurrences

On peut appliquer cette idée directement : pour chaque mot, on compte les mots qui apparaissent dans une **fenêtre** autour de lui (par exemple deux mots avant et deux mots après). Chaque ligne de la **matrice de cooccurrences** décrit alors un mot par ses contextes.

```python
import numpy as np

phrases = ["le chat dort sur le canapé", "le chien dort dans sa niche",
           "le chat mange des croquettes", "le chien mange des croquettes",
           "je mange une pomme", "je mange une poire"]
mots = sorted({m for p in phrases for m in p.split()})
indice = {m: i for i, m in enumerate(mots)}
M = np.zeros((len(mots), len(mots)))
for p in phrases:
    t = p.split()
    for i, centre in enumerate(t):
        for j in range(max(0, i - 2), min(len(t), i + 3)):
            if j != i:
                M[indice[centre], indice[t[j]]] += 1

def cosinus(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

for a, b in [("chat", "chien"), ("pomme", "poire"), ("chat", "pomme")]:
    print(f"{a} / {b} : {cosinus(M[indice[a]], M[indice[b]]):.2f}")
```

```text
chat / chien : 0.87
pomme / poire : 1.00
chat / pomme : 0.25
```

« chat » et « chien », qui partagent la plupart de leurs contextes, sont très proches (0,87) ; « pomme » et « poire », aux contextes identiques, le sont totalement. « chat » et « pomme » le sont beaucoup moins (0,25, à cause des mots communs « le » et « mange »). La machine n'a reçu aucune définition : seule la distribution des mots a parlé. En pratique, ces vecteurs de comptage sont aussi longs que le vocabulaire ; on les compresse ensuite en quelques centaines de dimensions, par exemple par **décomposition en valeurs singulières** (SVD). La méthode **GloVe** exploite elle aussi ces statistiques globales de cooccurrence, en apprenant des vecteurs dont les produits scalaires reproduisent le logarithme des comptages.

## Apprendre des plongements avec PyTorch

Une autre approche, popularisée par **word2vec** (2013), consiste à **apprendre** les vecteurs avec un petit réseau de neurones. Dans la variante **skip-gram**, le réseau reçoit un mot central et doit prédire les mots de son contexte. Pour bien prédire, il doit donner des vecteurs proches aux mots qui ont des contextes semblables.

Le modèle est minuscule :

- une couche `nn.Embedding` : une table qui associe à chaque mot un vecteur dense (ce sont les plongements que l'on veut obtenir) ;
- une couche linéaire qui transforme ce vecteur en un score pour chaque mot du vocabulaire ;
- une perte d'entropie croisée (`CrossEntropyLoss`) qui compare ces scores au vrai mot de contexte.

```python
import torch
from torch import nn

torch.manual_seed(0)
phrases = [
    "le chat dort sur le canapé", "le chien dort sur le canapé",
    "le chat mange des croquettes", "le chien mange des croquettes",
    "le chat joue dans le jardin", "le chien joue dans le jardin",
    "je mange une pomme bien mûre", "je mange une poire bien mûre",
    "la pomme est un fruit sucré", "la poire est un fruit sucré",
    "le train roule vite", "le bus roule vite",
    "je prends le train pour aller travailler", "je prends le bus pour aller travailler",
]
mots = sorted({m for p in phrases for m in p.split()})
indice = {m: i for i, m in enumerate(mots)}
paires = []
for p in phrases:
    t = p.split()
    for i, centre in enumerate(t):
        for j in range(max(0, i - 2), min(len(t), i + 3)):
            if j != i:
                paires.append((indice[centre], indice[t[j]]))
centres = torch.tensor([c for c, _ in paires])
contextes = torch.tensor([c for _, c in paires])
print(len(mots), "mots,", len(paires), "paires (centre, contexte)")

class SkipGram(nn.Module):
    def __init__(self, n_mots, dim):
        super().__init__()
        self.plongements = nn.Embedding(n_mots, dim)
        self.sortie = nn.Linear(dim, n_mots)

    def forward(self, x):
        return self.sortie(self.plongements(x))

modele = SkipGram(len(mots), 8)
optimiseur = torch.optim.Adam(modele.parameters(), lr=0.05)
perte_fn = nn.CrossEntropyLoss()
for epoque in range(201):
    optimiseur.zero_grad()
    perte = perte_fn(modele(centres), contextes)
    perte.backward()
    optimiseur.step()
    if epoque % 50 == 0:
        print(f"époque {epoque:3d}  perte {perte.item():.3f}")

E = modele.plongements.weight.detach()
E = E / E.norm(dim=1, keepdim=True)

def voisins(mot, k=3):
    sims = E @ E[indice[mot]]
    ordre = sims.argsort(descending=True)[1:k + 1]
    return [(mots[i], round(sims[i].item(), 2)) for i in ordre]

for m in ["chat", "pomme", "train"]:
    print(m, "->", voisins(m))
```

```text
31 mots, 236 paires (centre, contexte)
époque   0  perte 3.603
époque  50  perte 1.667
époque 100  perte 1.651
époque 150  perte 1.649
époque 200  perte 1.649
chat -> [('chien', 1.0), ('canapé', 0.47), ('dans', 0.39)]
pomme -> [('poire', 1.0), ('sucré', 0.39), ('bien', 0.35)]
train -> [('bus', 0.78), ('roule', 0.62), ('travailler', 0.56)]
```

Le corpus est minuscule (14 phrases) et l'entraînement prend quelques secondes sur un processeur. Pourtant, chaque mot a pour plus proche voisin son « jumeau » de contexte : « chien » pour « chat », « poire » pour « pomme », « bus » pour « train ». « chat » et « chien » ont des contextes **strictement identiques** dans ce corpus, d'où une similarité de 1,0. La perte ne descend pas vers zéro : un même mot central a plusieurs contextes possibles, il est impossible de tous les prédire avec certitude.

Quelques points de lecture du code :

- `torch.manual_seed(0)` fixe l'initialisation aléatoire : les résultats sont reproductibles ;
- à chaque époque, `zero_grad` efface les gradients précédents, `backward` calcule les nouveaux et `step` met à jour les poids ;
- après l'entraînement, on ne garde que la table `plongements` ; la couche de sortie n'a servi qu'à l'apprentissage ;
- on normalise les vecteurs pour que le produit scalaire soit une similarité cosinus.

> Les vrais plongements sont entraînés sur des millions de phrases, avec des astuces pour accélérer le calcul (comme l'**échantillonnage négatif**, qui évite de calculer un score pour tout le vocabulaire). Des plongements préentraînés pour le français sont publiés et téléchargeables ; cette formation n'en utilise pas, car elle fonctionne sans téléchargement.

## Des mots aux documents

Pour représenter un document avec des plongements, l'approche la plus simple est de faire la **moyenne** des vecteurs de ses mots. On obtient un vecteur dense de taille fixe, utilisable avec un classifieur ou une similarité cosinus. Cette moyenne perd l'ordre des mots, comme le sac de mots, mais rapproche des documents qui emploient des **synonymes**.

**fastText**, une évolution de word2vec, représente en plus chaque mot comme une somme de vecteurs de **n-grammes de caractères** : il peut ainsi proposer un vecteur pour un mot jamais vu, ou mal orthographié.

## À retenir

- Les vecteurs one-hot (sac de mots, TF-IDF) ne relient jamais deux mots différents, même synonymes.
- Les **plongements** sont des vecteurs denses de petite dimension, proches pour des mots de sens proche.
- Ils reposent sur l'**hypothèse distributionnelle** : des contextes semblables traduisent des sens semblables.
- On peut les obtenir en comptant les cooccurrences, ou en les apprenant (word2vec, skip-gram) avec `nn.Embedding`.
- Un document peut être représenté par la moyenne des plongements de ses mots.

## Exercices

### Exercice 1 — Une fenêtre plus étroite

Reprenez la matrice de cooccurrences de la leçon avec une fenêtre d'**un** mot de chaque côté. La similarité entre « chat » et « chien » change-t-elle ?

```solution-python
import numpy as np

phrases = ["le chat dort sur le canapé", "le chien dort dans sa niche",
           "le chat mange des croquettes", "le chien mange des croquettes",
           "je mange une pomme", "je mange une poire"]
mots = sorted({m for p in phrases for m in p.split()})
indice = {m: i for i, m in enumerate(mots)}
M = np.zeros((len(mots), len(mots)))
for p in phrases:
    t = p.split()
    for i, centre in enumerate(t):
        for j in range(max(0, i - 1), min(len(t), i + 2)):
            if j != i:
                M[indice[centre], indice[t[j]]] += 1
a, b = M[indice["chat"]], M[indice["chien"]]
print(round(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)), 2))
```

```text
1.0
```

Avec une fenêtre d'un mot, « chat » et « chien » ont exactement les mêmes voisins immédiats (« le », « dort », « mange ») : leur similarité atteint 1. Une fenêtre courte capture plutôt des ressemblances **grammaticales** (mêmes positions dans la phrase), une fenêtre large des ressemblances **thématiques**.

### Exercice 2 — La couche `nn.Embedding`

Créez une couche `nn.Embedding(5, 3)` après `torch.manual_seed(0)`, puis affichez la forme du résultat quand on lui passe le tenseur `torch.tensor([0, 4, 4])`. Les deux derniers vecteurs sont-ils identiques ?

```solution-python
import torch
from torch import nn

torch.manual_seed(0)
couche = nn.Embedding(5, 3)
sortie = couche(torch.tensor([0, 4, 4]))
print(sortie.shape)
print(torch.equal(sortie[1], sortie[2]))
print(couche.weight.shape)
```

```text
torch.Size([3, 3])
True
torch.Size([5, 3])
```

Une couche `Embedding` est une simple table de consultation : elle renvoie la ligne correspondant à chaque indice. Le mot n° 4 demandé deux fois donne deux fois la même ligne ; la table contient 5 vecteurs de dimension 3.
"""

M5_L2 = r"""
> Cette leçon est une **introduction conceptuelle**. Les grands modèles présentés ici demandent de télécharger des poids volumineux, ce qui n'est pas possible dans l'environnement de la formation : le code qui les utilise est donc **montré sans être exécuté**. Seuls deux petits calculs d'illustration (l'attention et la fusion de sous-mots) sont exécutés.

## La limite des plongements statiques

Les plongements de la leçon précédente sont **statiques** : un mot a toujours le même vecteur, quel que soit le contexte. Or « avocat » n'a pas le même sens dans « j'ai mangé un avocat » et dans « j'ai consulté un avocat ». Les modèles récents produisent au contraire des **plongements contextuels** : le vecteur d'un mot dépend de toute la phrase dans laquelle il se trouve. L'architecture qui a permis ce progrès est le **transformer**, présenté en 2017 dans l'article de recherche *Attention Is All You Need*.

## L'idée de l'attention

Pour calculer la nouvelle représentation d'un mot, un transformer regarde **tous les autres mots** de la phrase et décide, pour chacun, à quel point il est utile : c'est le mécanisme d'**attention**. Dans « j'ai consulté un avocat pour mon divorce », le mot « avocat » doit porter beaucoup d'attention à « consulté » et « divorce ».

Concrètement, chaque token produit trois vecteurs : une **requête** (*query*, Q), une **clé** (*key*, K) et une **valeur** (*value*, V). Le score d'attention entre deux tokens est le produit scalaire de la requête de l'un et de la clé de l'autre, divisé par la racine de la dimension ; une fonction **softmax** transforme ces scores en poids positifs de somme 1 ; la nouvelle représentation est la moyenne des valeurs pondérée par ces poids.

Voici ce calcul sur trois tokens et des vecteurs choisis à la main (dans un vrai modèle, Q, K et V sont calculés par des couches apprises) :

```python
import numpy as np

tokens = ["avocat", "consulté", "mangé"]
Q = np.array([[1.0, 0.0], [0.0, 1.0], [0.5, 0.5]])
K = np.array([[1.0, 0.0], [1.0, 0.2], [0.0, 1.0]])
V = np.array([[1.0, 0.0], [0.0, 1.0], [0.5, 0.5]])

def softmax(x):
    e = np.exp(x - x.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)

scores = Q @ K.T / np.sqrt(Q.shape[1])
poids = softmax(scores)
print("poids d'attention (une ligne par token) :")
print(poids.round(2))
print("somme de chaque ligne :", poids.sum(axis=1).round(6))
print("nouvelles représentations :")
print((poids @ V).round(2))
```

```text
poids d'attention (une ligne par token) :
[[0.4  0.4  0.2 ]
 [0.24 0.28 0.49]
 [0.33 0.35 0.33]]
somme de chaque ligne : [1. 1. 1.]
nouvelles représentations :
[[0.5  0.5 ]
 [0.48 0.52]
 [0.49 0.51]]
```

Chaque ligne indique comment un token répartit son attention entre les trois tokens. Le résultat `poids @ V` mélange les informations de toute la phrase : c'est ainsi que la représentation d'un mot devient **contextuelle**. Un transformer empile de nombreuses couches de ce type, avec plusieurs « têtes » d'attention en parallèle, et ajoute une information de **position** pour que l'ordre des mots soit pris en compte.

## Les sous-mots

Les transformers ne travaillent ni sur des mots entiers ni sur des caractères, mais sur des **sous-mots**. Un algorithme comme **BPE** (*Byte Pair Encoding*) part des caractères et fusionne pas à pas les paires de symboles les plus fréquentes du corpus. Les mots fréquents finissent en un seul token, les mots rares sont découpés en morceaux connus : il n'y a plus de mot inconnu.

Voici les premières fusions sur un corpus minuscule :

```python
from collections import Counter

corpus = ["livraison", "livraisons", "livrer", "livré", "livreur", "maison", "maisons"]
mots = [list(m) for m in corpus]
for etape in range(6):
    paires = Counter(p for m in mots for p in zip(m, m[1:]))
    (a, b), n = paires.most_common(1)[0]
    for m in mots:
        i = 0
        while i < len(m) - 1:
            if m[i] == a and m[i + 1] == b:
                m[i:i + 2] = [a + b]
            else:
                i += 1
    print(f"fusion {etape + 1} : {a!r} + {b!r} ({n} fois)")
print(mots)
```

```text
fusion 1 : 'l' + 'i' (5 fois)
fusion 2 : 'li' + 'v' (5 fois)
fusion 3 : 'liv' + 'r' (5 fois)
fusion 4 : 'a' + 'i' (4 fois)
fusion 5 : 'ai' + 's' (4 fois)
fusion 6 : 'ais' + 'o' (4 fois)
[['livr', 'aiso', 'n'], ['livr', 'aiso', 'n', 's'], ['livr', 'e', 'r'], ['livr', 'é'], ['livr', 'e', 'u', 'r'], ['m', 'aiso', 'n'], ['m', 'aiso', 'n', 's']]
```

Après six fusions, des morceaux comme « livr » (le début de toute la famille de « livrer ») ou « aiso » (commun à « livraison » et « maison ») sont devenus des tokens : le découpage retrouve des régularités de la langue sans aucune règle écrite à la main. Les vrais tokeniseurs apprennent des dizaines de milliers de fusions sur d'immenses corpus.

## Préentraînement et familles de modèles

Un transformer est d'abord **préentraîné** sur une très grande quantité de texte, avec une tâche qui ne demande aucune annotation humaine :

| Famille | Tâche de préentraînement | Usage typique | Exemples |
|---|---|---|---|
| Encodeurs | deviner des mots masqués dans une phrase | classification, extraction, recherche | BERT ; pour le français, CamemBERT, FlauBERT |
| Décodeurs | prédire le token suivant | génération de texte, assistants conversationnels | famille GPT et la plupart des grands modèles de langage |
| Encodeur-décodeur | transformer un texte en un autre | traduction, résumé | T5, BART |

Le modèle préentraîné est ensuite **adapté** à une tâche précise : par **affinage** (*fine-tuning*), en poursuivant l'entraînement sur quelques milliers d'exemples étiquetés, ou directement par une **consigne** en langage naturel (*prompt*) pour les grands modèles de langage.

## À quoi ressemble le code (non exécuté)

La bibliothèque **Hugging Face Transformers** donne accès à de nombreux modèles préentraînés. L'exemple ci-dessous montre l'allure du code pour classer des textes ; il n'est **pas exécuté** dans cette formation, car il télécharge un modèle. Le nom du modèle est volontairement laissé générique : choisissez-en un adapté au français et à votre tâche sur le site de Hugging Face, en vérifiant sa licence.

```python
# Exemple non exécuté : nécessite le paquet transformers et le téléchargement d'un modèle.
from transformers import pipeline

classifieur = pipeline("text-classification", model="<identifiant-d-un-modele-francais>")
print(classifieur(["Livraison rapide, je recommande.", "Colis abîmé, très déçu."]))
```

Le résultat est une liste de dictionnaires contenant une étiquette et un score. L'interface et les noms de modèles évoluent : référez-vous à la documentation à jour de la bibliothèque.

## Les grands modèles de langage

Les **grands modèles de langage** (*Large Language Models*, LLM) sont des décodeurs entraînés à prédire le token suivant sur d'énormes corpus, puis ajustés pour suivre des instructions. Ils génèrent un texte **token par token** : à chaque étape, le modèle calcule une probabilité pour chaque token possible, en choisit un, l'ajoute au texte et recommence.

Ils peuvent classer, résumer, extraire ou reformuler sans entraînement spécifique, à partir d'une simple consigne. Mais leurs limites sont importantes :

- **hallucinations** : ils peuvent produire avec assurance des informations fausses ; tout fait important doit être vérifié ;
- **biais** : ils reproduisent des biais présents dans leurs données d'entraînement ;
- **confidentialité** : envoyer des messages clients à un service externe pose des questions juridiques (données personnelles) ;
- **coût et latence** : bien plus élevés qu'un modèle TF-IDF + régression logistique ;
- **reproductibilité** : la génération comporte une part d'aléatoire, et les modèles proposés par les fournisseurs évoluent.

> Pour une tâche de classification bien définie avec des données étiquetées, commencez toujours par TF-IDF + modèle linéaire. Un modèle de langage se justifie si le gain est **mesuré** sur le même jeu de test, avec les mêmes métriques.

## À retenir

- Les plongements statiques donnent un seul vecteur par mot ; les transformers produisent des plongements **contextuels**.
- L'**attention** pondère, pour chaque token, l'importance de tous les autres (requêtes, clés, valeurs, softmax).
- Les transformers découpent le texte en **sous-mots** (BPE et variantes) : plus de mot inconnu.
- Encodeurs (type BERT) pour comprendre, décodeurs (type GPT) pour générer ; préentraînement puis affinage ou consigne.
- Les LLM sont puissants mais peuvent halluciner, reproduire des biais et coûter cher : évaluez-les comme tout autre modèle.

## Exercices

### Exercice 1 — Calculer un softmax

Calculez le softmax des scores `[2.0, 1.0, 0.1]` avec NumPy. Quelle est la somme des probabilités ? Que devient le résultat si l'on ajoute 10 à tous les scores ?

```solution-python
import numpy as np

def softmax(x):
    e = np.exp(x - x.max())
    return e / e.sum()

scores = np.array([2.0, 1.0, 0.1])
print(softmax(scores).round(3), softmax(scores).sum().round(6))
print(softmax(scores + 10).round(3))
```

```text
[0.659 0.242 0.099] 1.0
[0.659 0.242 0.099]
```

Les probabilités somment à 1, et ajouter une même constante à tous les scores ne change rien : seuls les **écarts** entre scores comptent. C'est pourquoi on soustrait le maximum avant l'exponentielle, pour éviter des dépassements numériques.

### Exercice 2 — Choisir une approche

Vous devez classer 50 000 messages par jour en 5 catégories, vous disposez de 3 000 messages déjà étiquetés, et les messages contiennent des données personnelles. Quelle approche proposez-vous en premier ? Quand envisageriez-vous un transformer ?

```solution-text
D'abord un pipeline TF-IDF + régression logistique (ou SVM linéaire) entraîné sur les
3 000 exemples : rapide, peu coûteux, exécutable sur vos propres serveurs (pas de transfert
de données personnelles), facile à évaluer et à expliquer.
On envisagerait ensuite l'affinage d'un encodeur préentraîné (type CamemBERT), hébergé en
interne, si l'analyse d'erreurs montre des confusions liées au sens (synonymes, négations,
tournures variées) et si le gain mesuré sur le même jeu de test justifie le coût de calcul.
```
"""

M5_L3 = r"""
## Le projet

Une boutique en ligne reçoit chaque jour des messages de clients. Vous devez construire un outil qui :

1. nettoie et **anonymise** les messages (numéros de commande, adresses électroniques) ;
2. les **classe** automatiquement en trois files : `livraison`, `paiement`, `compte` ;
3. envoie à un conseiller humain les messages pour lesquels le modèle **hésite** ;
4. retrouve, pour un nouveau message, les **messages passés les plus proches**, afin de réutiliser les réponses déjà rédigées.

Ce projet mobilise toute la formation : expressions régulières et normalisation (module 1), mots vides et n-grammes (module 2), TF-IDF et similarité cosinus (module 3), pipeline, évaluation et réglages (module 4). Comme dans le module 4, les messages sont **générés** à partir de fragments pour que chaque bloc reste autonome ; environ un message sur cinq mentionne aussi un sujet d'une autre catégorie.

## Étape 1 — Les données et le nettoyage

```python
import random
import re
from collections import Counter

FRAGMENTS = {
    "livraison": ["mon colis n'est toujours pas arrivé", "le suivi du colis ne bouge plus",
                  "la livraison était prévue hier", "le livreur a laissé le paquet chez un voisin",
                  "le colis est arrivé abîmé", "il y a une erreur dans l'adresse de livraison"],
    "paiement": ["j'ai été débité deux fois", "ma carte bancaire est refusée",
                 "je n'ai pas reçu ma facture", "le remboursement n'apparaît pas sur mon compte bancaire",
                 "le code promo ne s'applique pas au paiement", "un prélèvement inconnu apparaît sur mon relevé"],
    "compte": ["je n'arrive pas à me connecter", "mon mot de passe ne fonctionne plus",
               "je veux supprimer mon compte", "impossible de modifier mon adresse e-mail",
               "l'application plante à l'ouverture", "je ne reçois pas le code de vérification"],
}
DEBUTS = ["Bonjour,", "Bonjour, commande CMD-{n} :", "Madame, Monsieur,", "Re :"]
FINS = ["Merci de votre aide.", "Pouvez-vous m'aider ?", "C'est urgent !", "Contact : client{n}@exemple.fr"]

def generer_messages(n, graine=0):
    rng = random.Random(graine)
    textes, categories = [], []
    for _ in range(n):
        cat = rng.choice(sorted(FRAGMENTS))
        corps = rng.sample(FRAGMENTS[cat], rng.choice([1, 2]))
        if rng.random() < 0.2:
            autre = rng.choice([c for c in FRAGMENTS if c != cat])
            corps.append(rng.choice(FRAGMENTS[autre]))
        debut = rng.choice(DEBUTS).format(n=rng.randint(1000, 9999))
        fin = rng.choice(FINS).format(n=rng.randint(1, 99))
        textes.append(f"{debut} {', '.join(corps)}. {fin}")
        categories.append(cat)
    return textes, categories

def nettoyer(texte):
    texte = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", " email ", texte)
    texte = re.sub(r"CMD-\d+", " numcommande ", texte)
    texte = texte.lower().replace("’", "'")
    return " ".join(re.sub(r"[^\w\s']", " ", texte).split())

textes, categories = generer_messages(300)
print(Counter(categories))
for i in (2, 5):
    print(textes[i])
    print("  ->", nettoyer(textes[i]))
```

```text
Counter({'compte': 110, 'paiement': 109, 'livraison': 81})
Bonjour, je ne reçois pas le code de vérification. Contact : client41@exemple.fr
  -> bonjour je ne reçois pas le code de vérification contact email
Bonjour, commande CMD-9896 : l'application plante à l'ouverture. Contact : client12@exemple.fr
  -> bonjour commande numcommande l'application plante à l'ouverture contact email
```

Les numéros de commande et les adresses sont remplacés par des étiquettes : ils n'ont aucune valeur pour la classification (chaque numéro est unique) et ce sont des données personnelles qu'il vaut mieux ne pas conserver dans le vocabulaire d'un modèle.

## Étape 2 — Classer, évaluer, router

Le bloc suivant enchaîne toute la suite du projet :

- **classer** : un pipeline TF-IDF + régression logistique, réglé par `GridSearchCV`. La fonction `nettoyer` est passée au vectoriseur par le paramètre `preprocessor` : elle fait ainsi partie du pipeline et sera appliquée à l'identique aux futurs messages. Les mots vides sont filtrés avec une courte liste écrite à la main… sans la négation ;
- **évaluer** : référence naïve, matrice de confusion et rapport de classification sur le test ;
- **router** : si la probabilité la plus élevée est inférieure à un **seuil**, le message part dans une file « à vérifier » ; sinon il rejoint la file prédite. Dans les deux cas, on cherche le message passé le plus proche (similarité cosinus sur les vecteurs TF-IDF du pipeline) pour réutiliser sa réponse.

```python
import random
import re
import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline

FRAGMENTS = {
    "livraison": ["mon colis n'est toujours pas arrivé", "le suivi du colis ne bouge plus",
                  "la livraison était prévue hier", "le livreur a laissé le paquet chez un voisin",
                  "le colis est arrivé abîmé", "il y a une erreur dans l'adresse de livraison"],
    "paiement": ["j'ai été débité deux fois", "ma carte bancaire est refusée",
                 "je n'ai pas reçu ma facture", "le remboursement n'apparaît pas sur mon compte bancaire",
                 "le code promo ne s'applique pas au paiement", "un prélèvement inconnu apparaît sur mon relevé"],
    "compte": ["je n'arrive pas à me connecter", "mon mot de passe ne fonctionne plus",
               "je veux supprimer mon compte", "impossible de modifier mon adresse e-mail",
               "l'application plante à l'ouverture", "je ne reçois pas le code de vérification"],
}
DEBUTS = ["Bonjour,", "Bonjour, commande CMD-{n} :", "Madame, Monsieur,", "Re :"]
FINS = ["Merci de votre aide.", "Pouvez-vous m'aider ?", "C'est urgent !", "Contact : client{n}@exemple.fr"]

def generer_messages(n, graine=0):
    rng = random.Random(graine)
    textes, categories = [], []
    for _ in range(n):
        cat = rng.choice(sorted(FRAGMENTS))
        corps = rng.sample(FRAGMENTS[cat], rng.choice([1, 2]))
        if rng.random() < 0.2:
            autre = rng.choice([c for c in FRAGMENTS if c != cat])
            corps.append(rng.choice(FRAGMENTS[autre]))
        debut = rng.choice(DEBUTS).format(n=rng.randint(1000, 9999))
        fin = rng.choice(FINS).format(n=rng.randint(1, 99))
        textes.append(f"{debut} {', '.join(corps)}. {fin}")
        categories.append(cat)
    return textes, categories

def nettoyer(texte):
    texte = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", " email ", texte)
    texte = re.sub(r"CMD-\d+", " numcommande ", texte)
    texte = texte.lower().replace("’", "'")
    return " ".join(re.sub(r"[^\w\s']", " ", texte).split())

MOTS_VIDES = ["le", "la", "les", "de", "du", "un", "une", "mon", "ma", "est", "a", "il", "y",
              "je", "j", "l", "à", "au", "sur", "chez", "dans", "bonjour", "merci", "votre"]

# 1. Classer
textes, categories = generer_messages(300)
X_train, X_test, y_train, y_test = train_test_split(
    textes, categories, test_size=0.25, stratify=categories, random_state=0)
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(preprocessor=nettoyer, stop_words=MOTS_VIDES,
                              token_pattern=r"(?u)\b\w+\b")),
    ("clf", LogisticRegression()),
])
grille = {"tfidf__ngram_range": [(1, 1), (1, 2)], "clf__C": [1, 10]}
recherche = GridSearchCV(pipeline, grille, scoring="f1_macro",
                         cv=StratifiedKFold(5, shuffle=True, random_state=0)).fit(X_train, y_train)
modele = recherche.best_estimator_
print("meilleurs réglages :", recherche.best_params_, round(recherche.best_score_, 3))

# 2. Évaluer
reference = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
print("référence naïve, exactitude test :", round(reference.score(X_test, y_test), 3))
y_pred = modele.predict(X_test)
print(modele.classes_)
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred, digits=3))

# 3. Router
X_hist = modele.named_steps["tfidf"].transform(X_train)

def traiter(message, seuil=0.6):
    probas = modele.predict_proba([message])[0]
    meilleure = probas.argmax()
    file = modele.classes_[meilleure] if probas[meilleure] >= seuil else "à vérifier"
    sims = cosine_similarity(modele.named_steps["tfidf"].transform([message]), X_hist)[0]
    return file, probas.round(2), X_train[sims.argmax()]

for m in ["Bonjour, ma carte est refusée au moment de payer. Merci",
          "Mon colis n'est pas arrivé et le suivi ne bouge plus.",
          "Je n'arrive plus à me connecter et j'ai été débité deux fois !"]:
    file, probas, proche = traiter(m)
    print(f"\n{m}\n  -> {file} {probas}\n  -> message proche : {proche}")

# 4. Choisir le seuil
probas = modele.predict_proba(X_test)
pred = modele.classes_[probas.argmax(axis=1)]
print()
for seuil in (0.4, 0.5, 0.6, 0.8):
    auto = probas.max(axis=1) >= seuil
    exactitude = (pred[auto] == np.array(y_test)[auto]).mean()
    print(f"seuil {seuil} : {auto.mean():.0%} routés automatiquement, exactitude {exactitude:.3f}")
```

```text
meilleurs réglages : {'clf__C': 1, 'tfidf__ngram_range': (1, 1)} 0.955
référence naïve, exactitude test : 0.373
['compte' 'livraison' 'paiement']
[[26  2  0]
 [ 0 20  0]
 [ 0  1 26]]
              precision    recall  f1-score   support

      compte      1.000     0.929     0.963        28
   livraison      0.870     1.000     0.930        20
    paiement      1.000     0.963     0.981        27

    accuracy                          0.960        75
   macro avg      0.957     0.964     0.958        75
weighted avg      0.965     0.960     0.961        75


Bonjour, ma carte est refusée au moment de payer. Merci
  -> paiement [0.12 0.11 0.77]
  -> message proche : Bonjour, ma carte bancaire est refusée. C'est urgent !

Mon colis n'est pas arrivé et le suivi ne bouge plus.
  -> livraison [0.09 0.86 0.05]
  -> message proche : Madame, Monsieur, mon colis n'est toujours pas arrivé, le suivi du colis ne bouge plus. Pouvez-vous m'aider ?

Je n'arrive plus à me connecter et j'ai été débité deux fois !
  -> à vérifier [0.36 0.06 0.58]
  -> message proche : Bonjour, j'ai été débité deux fois. Merci de votre aide.

seuil 0.4 : 100% routés automatiquement, exactitude 0.960
seuil 0.5 : 95% routés automatiquement, exactitude 1.000
seuil 0.6 : 92% routés automatiquement, exactitude 1.000
seuil 0.8 : 51% routés automatiquement, exactitude 1.000
```

**Classer et évaluer.** Le modèle dépasse très largement la référence naïve (environ un tiers d'exactitude avec trois classes de tailles comparables). En affichant les messages mal classés (comme au module 4), on constate qu'ils mentionnent tous deux sujets, par exemple « impossible de modifier mon adresse e-mail, mon colis n'est toujours pas arrivé » : c'est attendu, et c'est précisément pour eux que l'on prévoit un aiguillage vers un humain.

> Le paramètre `token_pattern=r"(?u)\b\w+\b"` garde les tokens d'une lettre ; la liste de mots vides retire ensuite ceux qui n'apportent rien (« a », « j », « l », « y », « à »). Sans ce motif, scikit-learn écarterait d'office tous les tokens d'une lettre et les entrées correspondantes de la liste ne serviraient à rien.

**Router.** Les deux premiers messages sont routés avec confiance, et le message historique le plus proche permet de réutiliser une réponse déjà rédigée. Le troisième combine un problème de compte et un problème de paiement : les probabilités se partagent, et le seuil l'envoie à un conseiller. C'est le comportement souhaité.

**Choisir le seuil.** À 0,4, tous les messages du test sont routés, erreurs comprises. Dès 0,5, les messages mal classés (dont la probabilité maximale reste sous 0,5) partent chez un conseiller, et tous les messages routés sont bien classés. Au-delà, monter le seuil n'améliore plus rien sur ce test mais réduit fortement l'automatisation : à 0,8, près de la moitié des messages iraient aux conseillers. C'est un arbitrage entre charge de travail et taux d'erreur ; sur de vraies données, il est rarement aussi tranché, et il se mesure sur un jeu de validation.

## Bilan et pistes

| Étape du projet | Notions utilisées |
|---|---|
| Anonymisation, nettoyage | expressions régulières, normalisation (module 1) |
| Mots vides sans négation, bigrammes | tokens et vocabulaire (module 2) |
| Vectorisation, messages proches | TF-IDF, similarité cosinus (module 3) |
| Classification, réglages, évaluation | pipeline, `GridSearchCV`, rapport de classification (module 4) |
| Seuil de confiance | `predict_proba`, analyse d'erreurs (module 4) |

Avec de vraies données, la suite logique serait : collecter et faire vérifier des étiquettes, surveiller la performance dans le temps (les sujets des messages évoluent), puis, si l'analyse d'erreurs le justifie, comparer avec des plongements ou un encodeur préentraîné (module 5) **sur le même jeu de test**.

## À retenir

- Une chaîne de NLP complète enchaîne nettoyage, vectorisation, modèle et règles métier (seuil, file humaine).
- Placez le nettoyage **dans** le pipeline (`preprocessor=`) pour l'appliquer à l'identique aux nouveaux messages.
- Anonymisez les données personnelles avant de construire le vocabulaire.
- Comparez toujours à une référence naïve et lisez la matrice de confusion classe par classe.
- Un seuil sur `predict_proba` permet d'automatiser les cas sûrs et de confier les cas ambigus à un humain.

## Pour aller plus loin

### Défi 1 — Ajouter une catégorie

La boutique veut une quatrième file, `retour`, pour les demandes de retour et d'échange. Quelles parties du projet faut-il modifier, et que faut-il vérifier ensuite ?

```solution-text
1. Données : réunir et étiqueter des messages de retour (dans le projet, ajouter une clé "retour"
   à FRAGMENTS avec des phrases comme « je souhaite retourner l'article »). Le code de
   classification ne change pas : LogisticRegression gère nativement plus de deux classes.
2. Mots vides et nettoyage : vérifier qu'aucun mot utile (« retour », « échange ») n'est filtré.
3. Évaluation : relancer la recherche d'hyperparamètres, comparer à la référence naïve et lire
   la nouvelle matrice de confusion. Les confusions probables : « retour » avec « paiement »
   (remboursement) et avec « livraison » (colis abîmé).
4. Seuil : avec quatre classes, les probabilités se partagent davantage ; il faut remesurer
   la part de messages routés automatiquement pour chaque seuil.
```

### Défi 2 — Et avec de vraies données ?

Citez trois différences entre ce corpus généré et de vrais messages clients, et leurs conséquences sur le projet.

```solution-text
1. Vocabulaire : de vrais clients emploient des tournures, synonymes et fautes bien plus variés
   que nos 18 fragments. Le vocabulaire sera beaucoup plus grand et plus de mots seront rares :
   min_df, n-grammes de caractères ou plongements deviennent intéressants.
2. Étiquettes : elles proviennent de personnes et contiennent des erreurs ou des désaccords.
   Il faut vérifier un échantillon et mesurer l'accord entre annotateurs.
3. Répartition : certaines catégories seront rares et la répartition évoluera dans le temps.
   Il faut suivre le rappel de chaque classe, stratifier les découpages et réévaluer
   régulièrement le modèle sur des données récentes.
```
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ('single', 'Que représente une ligne de la matrice renvoyée par CountVectorizer.fit_transform ?', None,
     ['Un mot du vocabulaire', "Un document, décrit par le nombre d'occurrences de chaque mot", 'Une phrase du premier document', 'La fréquence documentaire de chaque mot'], [1],
     'La matrice est de forme documents × termes : chaque ligne correspond à un document et chaque colonne à un mot du vocabulaire appris.'),
    ('single', 'Pourquoi le mot « a » disparaît-il avec un CountVectorizer par défaut ?', None,
     ["C'est un mot vide de la liste française intégrée", 'Il est supprimé par strip_accents', "Le motif par défaut ne garde que les tokens d'au moins deux caractères", 'min_df vaut 2 par défaut'], [2],
     "Le token_pattern par défaut, (?u)\\b\\w\\w+\\b, exige au moins deux caractères de mot. scikit-learn n'a pas de liste de mots vides française intégrée et min_df vaut 1 par défaut."),
    ('true_false', "Après fit, CountVectorizer.transform ajoute au vocabulaire les mots nouveaux des documents qu'on lui passe.", None,
     ['Vrai', 'Faux'], [1],
     "Le vocabulaire est figé par fit. transform ignore simplement les mots inconnus ; c'est ce qui permet d'appliquer exactement la même représentation aux données de test."),
    ('single', 'Dans un corpus de 3 documents, un mot apparaît dans les 3. Quelle est son IDF avec la formule par défaut de scikit-learn ?', None,
     ['0', 'ln(3)', '3', '1'], [3],
     "idf = ln((1 + n) / (1 + df)) + 1 = ln(4 / 4) + 1 = 0 + 1 = 1 : c'est la valeur minimale, attribuée aux mots présents partout."),
    ('multiple', 'Quelles affirmations sur TF-IDF sont exactes ?', None,
     ["TF-IDF tient compte de l'ordre des mots", 'Les mots présents partout sont fortement atténués', 'TfidfVectorizer normalise chaque document (norme L2) par défaut', 'Un mot rare dans le corpus reçoit une IDF élevée'], [1, 2, 3],
     "TF-IDF récompense les mots fréquents dans un document et rares dans le corpus, puis normalise chaque vecteur. Comme le sac de mots, il ignore l'ordre des mots (sauf si l'on ajoute des n-grammes)."),
    ('single', "Que fait l'option sublinear_tf=True ?", None,
     ['Elle remplace tf par 1 + ln(tf)', 'Elle supprime les mots vides', "Elle désactive l'IDF", 'Elle garde seulement les mots rares'], [0],
     "Avec sublinear_tf, un mot répété plusieurs fois ne pèse plus proportionnellement à son nombre d'occurrences : tf devient 1 + ln(tf), ce qui atténue l'effet des répétitions."),
    ('single', 'Quelle est la similarité cosinus entre les vecteurs [1, 1, 0] et [3, 3, 0] ?', None,
     ['0', '0,5', '1', '3'], [2],
     'Le second vecteur vaut trois fois le premier : même direction, donc cosinus égal à 1. Le cosinus ne dépend pas de la longueur des vecteurs.'),
    ('single', 'La demande « je souhaite être remboursé » obtient un score de 0 avec toutes les questions de la FAQ (TF-IDF de mots). Pourquoi ?', None,
     ["Elle n'a aucun mot en commun avec les questions du vocabulaire appris", 'Le vectoriseur est mal entraîné', 'Le cosinus ne fonctionne pas avec TF-IDF', 'Les accents empêchent la comparaison'], [0],
     "« remboursé » et « remboursement » sont deux tokens différents ; aucun mot de la demande n'est partagé avec la bonne question, donc le produit scalaire est nul. Les n-grammes de caractères corrigent ce cas."),
    ('multiple', 'Quelles propriétés a la matrice renvoyée par cosine_similarity(X) pour des vecteurs TF-IDF ?', None,
     ['Elle a autant de colonnes que de mots', 'Toutes ses valeurs sont comprises entre 0 et 1', 'Sa diagonale vaut 1', 'Elle est symétrique'], [1, 2, 3],
     "La similarité de A avec B est celle de B avec A, chaque document est identique à lui-même, et les vecteurs TF-IDF n'ont que des composantes positives : le cosinus reste entre 0 et 1. La matrice est de taille documents × documents."),
    ('single', 'Que permet analyzer="char_wb" dans TfidfVectorizer ?', None,
     ['Rapprocher des synonymes comme « voiture » et « automobile »', 'Supprimer la ponctuation', 'Réduire la taille du vocabulaire', 'Rapprocher des variantes comme « remboursé » et « remboursement »'], [3],
     "Les n-grammes de caractères, calculés à l'intérieur de chaque mot, rapprochent les mots de même racine et résistent aux fautes. Ils ne relient pas des synonymes d'écritures différentes et augmentent la taille du vocabulaire."),
]

QUIZ_M4 = [
    ('single', 'Pourquoi utiliser stratify=etiquettes dans train_test_split ?', None,
     ['Pour mélanger les textes', 'Pour supprimer les doublons', "Pour conserver la proportion de chaque classe dans l'entraînement et le test", 'Pour équilibrer artificiellement les classes'], [2],
     "La stratification garantit que chaque classe est représentée dans les mêmes proportions dans les deux jeux, ce qui rend l'évaluation plus fiable, surtout sur de petits corpus."),
    ('multiple', "Quels sont les avantages d'un Pipeline TfidfVectorizer + classifieur ?", None,
     ["Le vocabulaire et les IDF sont appris sur l'entraînement seulement", 'Il évite la fuite de données pendant la validation croisée', 'Il garantit une exactitude de 100 %', 'Un seul objet applique toutes les étapes aux nouveaux textes'], [0, 1, 3],
     'Le pipeline réajuste le vectoriseur à chaque entraînement, donc sans voir les données de test, et regroupe toutes les étapes en un objet. Il ne garantit évidemment aucun score.'),
    ('single', 'Un DummyClassifier(strategy="most_frequent") obtient 0,70 d\'exactitude. Qu\'en déduire ?', None,
     ['Le problème est facile', 'Le modèle a appris 70 % du vocabulaire', 'Il faut supprimer la classe majoritaire', '70 % des exemples de test appartiennent à la classe majoritaire'], [3],
     'La référence naïve prédit toujours la classe majoritaire : son exactitude est la proportion de cette classe. Un vrai modèle doit faire nettement mieux que 0,70 pour être utile.'),
    ('single', 'Pour la classe « négatif », le modèle a 9 vrais positifs et 3 faux négatifs. Quel est le rappel ?', None,
     ['0,25', '0,75', '0,9', 'Impossible à calculer sans les faux positifs'], [1],
     'Rappel = VP / (VP + FN) = 9 / 12 = 0,75 : le modèle a retrouvé trois quarts des avis réellement négatifs. Les faux positifs servent à la précision, pas au rappel.'),
    ('single', "Que contiennent les lignes d'une matrice de confusion produite par confusion_matrix(y_vrai, y_pred) ?", None,
     ['Les classes réelles', 'Les classes prédites', 'Les probabilités', 'Les mots les plus influents'], [0],
     "Dans scikit-learn, les lignes correspondent aux classes réelles et les colonnes aux classes prédites, dans l'ordre trié des étiquettes (ou celui de labels=)."),
    ('true_false', "Il est correct de choisir les hyperparamètres d'un modèle en comparant leurs scores sur le jeu de test.", None,
     ['Vrai', 'Faux'], [1],
     "Le jeu de test doit rester une mesure honnête, utilisée une seule fois à la fin. Les réglages se choisissent par validation croisée sur l'entraînement, par exemple avec GridSearchCV."),
    ('single', "Comment s'écrit, dans une grille de GridSearchCV, le paramètre ngram_range de l'étape nommée « tfidf » ?", None,
     ['tfidf__ngram_range', 'tfidf.ngram_range', 'ngram_range__tfidf', 'tfidf_ngram_range'], [0],
     "Les paramètres d'une étape de pipeline se désignent par le nom de l'étape, deux tirets bas, puis le nom du paramètre."),
    ('single', 'Pour une régression logistique à deux classes, que signifie un coefficient très positif pour le terme « je recommande » ?', None,
     ['Le terme pousse vers classes_[0]', 'Le terme est ignoré', 'Le terme pousse vers classes_[1]', 'Le terme est un mot vide'], [2],
     'Avec deux classes, coef_[0] est orienté vers la seconde classe de classes_. Un coefficient positif augmente la probabilité de classes_[1] (ici « positif »).'),
    ('multiple', 'Quelles affirmations sur la validation croisée stratifiée sont exactes ?', None,
     ['Elle conserve la proportion des classes dans chaque partie', "Elle remplace le besoin d'une référence naïve", 'Elle donne plusieurs scores dont on regarde la moyenne et la dispersion', 'Chaque exemple sert exactement une fois de test'], [0, 2, 3],
     "Avec k parties, chaque exemple est testé une fois, et l'on obtient k scores. La stratification conserve les proportions de classes. Comparer à une référence naïve reste indispensable."),
    ('single', 'Avec des bigrammes, un modèle classe correctement « je ne recommande pas ». Que peut-on en conclure ?', None,
     ['Le modèle comprend la négation en français', "Le modèle a appris des bigrammes comme « recommande pas » vus à l'entraînement", 'Les bigrammes suppriment les mots vides', 'Toutes les négations seront bien classées'], [1],
     "Les bigrammes associent des suites de mots vues à l'entraînement à une classe. Une négation formulée autrement (« je ne le conseille à personne ») peut rester mal classée."),
]

QUIZ_M5 = [
    ('single', 'Quelle est la similarité cosinus entre les vecteurs one-hot de deux mots différents ?', None,
     ['0', '1', '0,5', 'Elle dépend des mots'], [0],
     "Deux vecteurs one-hot différents n'ont aucun 1 au même endroit : leur produit scalaire, donc leur cosinus, est nul. C'est pourquoi ces représentations ne relient jamais des synonymes."),
    ('single', 'Sur quelle idée reposent les plongements de mots comme word2vec ?', None,
     ['Les mots longs ont des sens proches', 'Les mots rares sont les plus importants', 'Un dictionnaire fournit le sens de chaque mot', 'Des mots apparaissant dans des contextes semblables ont des sens semblables'], [3],
     "C'est l'hypothèse distributionnelle : le sens d'un mot se déduit des contextes dans lesquels il apparaît. Aucune définition n'est fournie au modèle."),
    ('multiple', 'Dans le modèle skip-gram de la leçon, quelles affirmations sont exactes ?', None,
     ['La perte doit atteindre exactement zéro', "Après l'entraînement, on garde la table des plongements", 'Le modèle prédit les mots du contexte à partir du mot central', 'nn.Embedding est une table qui associe un vecteur dense à chaque mot'], [1, 2, 3],
     'Le skip-gram prédit le contexte à partir du mot central ; les plongements sont les poids de la couche Embedding. La perte ne peut pas atteindre zéro, car un même mot a plusieurs contextes possibles.'),
    ('single', 'À quoi sert torch.manual_seed(0) en début de script ?', None,
     ["À rendre l'initialisation aléatoire reproductible", "À accélérer l'entraînement", "À fixer le nombre d'époques", 'À choisir le processeur'], [0],
     "La graine fixe le générateur aléatoire de PyTorch : l'initialisation des poids est la même à chaque exécution, et les résultats sont reproductibles."),
    ('single', 'Quel est le principal avantage des plongements contextuels produits par un transformer ?', None,
     ['Ils sont plus petits', 'Ils ne nécessitent aucun entraînement', "Le vecteur d'un mot dépend de la phrase dans laquelle il apparaît", "Ils ignorent l'ordre des mots"], [2],
     "« avocat » reçoit un vecteur différent selon qu'il s'agit d'un fruit ou d'un juriste, car le transformer tient compte de tout le contexte grâce à l'attention."),
    ('single', "Dans le mécanisme d'attention, que garantit le softmax appliqué aux scores ?", None,
     ['Des poids positifs dont la somme vaut 1 pour chaque token', 'Des poids négatifs', 'Des poids entiers', 'Un poids nul pour le token lui-même'], [0],
     'Le softmax transforme les scores en poids positifs qui somment à 1 : la nouvelle représentation est une moyenne pondérée des valeurs V.'),
    ('multiple', "Quels sont les intérêts d'une tokenisation en sous-mots (BPE) ?", None,
     ['Elle retrouve des régularités comme des racines ou des suffixes', 'Elle ne nécessite aucun corpus', 'Les mots fréquents restent souvent en un seul token', "Il n'y a plus de mot totalement inconnu"], [0, 2, 3],
     'BPE apprend ses fusions sur un corpus : les mots fréquents deviennent un token, les rares sont découpés en morceaux connus, ce qui fait souvent apparaître des racines et des suffixes.'),
    ('true_false', 'Un grand modèle de langage peut affirmer avec assurance une information fausse.', None,
     ['Vrai', 'Faux'], [0],
     "C'est le phénomène d'hallucination : le modèle génère un texte plausible token par token, sans garantie de véracité. Les faits importants doivent être vérifiés."),
    ('single', 'Dans le mini-projet, pourquoi passer la fonction nettoyer au paramètre preprocessor du vectoriseur ?', None,
     ["Pour accélérer l'entraînement", "Pour que le nettoyage fasse partie du pipeline et s'applique à l'identique aux nouveaux messages", 'Pour supprimer les mots vides', 'Parce que TfidfVectorizer ne sait pas mettre en minuscules'], [1],
     "Intégré au pipeline, le nettoyage est appliqué de la même façon pendant l'entraînement, la validation croisée et la prédiction : impossible de l'oublier en production."),
    ('single', 'Le modèle donne les probabilités [0,45 ; 0,40 ; 0,15] pour un message, avec un seuil de 0,6. Que fait la fonction traiter du mini-projet ?', None,
     ["Elle l'envoie dans la première file", 'Elle supprime le message', "Elle l'envoie dans la file « à vérifier »", "Elle relance l'entraînement"], [2],
     'La probabilité maximale (0,45) est inférieure au seuil : le modèle hésite, le message est confié à un conseiller humain.'),
]
