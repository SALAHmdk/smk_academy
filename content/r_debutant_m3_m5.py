"""Modules 3 à 5 de « R pour débutants » (importé par content/r_debutant.py).

R n'étant pas installé dans l'environnement de rédaction, ces exemples n'ont pas pu être exécutés.
"""

# ---------------------------------------------------------------------------
# Module 3 — Les data frames
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le data frame : un tableau de données

Les données réelles ressemblent à un tableau : **une ligne par individu** (un étudiant, une commande) et **une colonne par variable** (l'âge, la note, la filière). R représente ce tableau par un **data frame** (*tableau de données*). Chaque colonne est un vecteur, et toutes les colonnes ont la **même longueur** ; en revanche, chaque colonne peut avoir son propre type.

On crée un data frame avec `data.frame()` :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants
```

```text
  prenom age note filiere
1  Amina  21 14.5    Info
2  Lucas  24  9.0 Gestion
3  Sofia  22 16.0    Info
4  Karim  30 11.5 Gestion
5   Emma  19 18.0    Info
6   Hugo  26  7.5 Gestion
```

R affiche les noms de colonnes en en-tête et, à gauche, les **numéros de ligne** (*row names*). Les décimales sont alignées : la colonne `note` affiche `9.0` pour rester cohérente avec `14.5`.

> Depuis R 4.0, les colonnes de texte restent du texte par défaut. Dans d'anciennes versions, `data.frame()` les convertissait en facteurs : si vous rencontrez ce comportement, ajoutez l'argument `stringsAsFactors = FALSE`.

## Connaître la forme d'un tableau

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
nrow(etudiants)
ncol(etudiants)
dim(etudiants)
names(etudiants)
class(etudiants)
```

```text
[1] 6
[1] 4
[1] 6 4
[1] "prenom"  "age"     "note"    "filiere"
[1] "data.frame"
```

- `nrow()` donne le nombre de lignes, `ncol()` le nombre de colonnes, `dim()` les deux ;
- `names()` (ou `colnames()`) donne les noms des colonnes.

## Explorer un tableau inconnu

Quand on reçoit un jeu de données, on commence **toujours** par l'inspecter. Trois fonctions sont à connaître :

- `head(etudiants)` affiche les **6 premières lignes** (`head(etudiants, 3)` en affiche 3) ; `tail()` affiche les dernières ;
- `str(etudiants)` (*structure*) affiche, pour chaque colonne, son nom, son **type** et ses premières valeurs. Ici : `prenom` et `filiere` sont de type `chr` (texte), `age` et `note` de type `num` (nombres) ;
- `summary(etudiants)` résume chaque colonne : pour une colonne numérique, le minimum, les quartiles, la médiane, la moyenne et le maximum ; pour une colonne de texte, seulement sa longueur et son type.

R fournit aussi des jeux de données d'entraînement, déjà installés, comme `iris` (mesures de fleurs) ou `mtcars` (caractéristiques de voitures). Leur début s'affiche avec `head(iris)` :

```r
head(iris)
```

```text
  Sepal.Length Sepal.Width Petal.Length Petal.Width Species
1          5.1         3.5          1.4         0.2  setosa
2          4.9         3.0          1.4         0.2  setosa
3          4.7         3.2          1.3         0.2  setosa
4          4.6         3.1          1.5         0.2  setosa
5          5.0         3.6          1.4         0.2  setosa
6          5.4         3.9          1.7         0.4  setosa
```

`View(etudiants)` (avec un V majuscule) ouvre le tableau dans un onglet de RStudio, pratique pour le parcourir ; n'utilisez pas cette fonction dans un script destiné à être exécuté automatiquement.

## Accéder à une colonne

Le symbole `$` extrait une colonne sous forme de **vecteur**. Vous pouvez alors utiliser tout ce que vous savez sur les vecteurs :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants$note
mean(etudiants$note)
max(etudiants$age)
```

```text
[1] 14.5  9.0 16.0 11.5 18.0  7.5
[1] 12.75
[1] 30
```

On peut aussi écrire `etudiants[["note"]]` (utile quand le nom de la colonne est stocké dans une variable). Dans RStudio, taper `etudiants$` puis la touche Tab propose la liste des colonnes.

## Ajouter ou modifier une colonne

Affecter à `tableau$nouvelle_colonne` crée la colonne, calculée à partir des autres, **ligne par ligne** grâce à la vectorisation :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants$admis <- etudiants$note >= 10
etudiants
```

```text
  prenom age note filiere admis
1  Amina  21 14.5    Info  TRUE
2  Lucas  24  9.0 Gestion FALSE
3  Sofia  22 16.0    Info  TRUE
4  Karim  30 11.5 Gestion  TRUE
5   Emma  19 18.0    Info  TRUE
6   Hugo  26  7.5 Gestion FALSE
```

Comme `TRUE` vaut 1, `sum(etudiants$admis)` donne le nombre d'admis, soit 4. Pour supprimer une colonne, on lui affecte `NULL` : `etudiants$admis <- NULL`.

## Ajouter une ligne

`rbind()` (*row bind*) empile deux data frames qui ont **les mêmes colonnes** :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
nouvelle <- data.frame(prenom = "Zoé", age = 23, note = 13, filiere = "Info")
etudiants <- rbind(etudiants, nouvelle)
nrow(etudiants)
```

```text
[1] 7
```

Si l'un des tableaux avait une colonne de plus (par exemple `admis`), `rbind()` renverrait une erreur : il faudrait d'abord la retirer. Ajouter des lignes une par une dans une boucle est lent : si possible, préparez toutes les données puis assemblez-les en une fois.

## À retenir

- Un data frame est un tableau : une ligne par individu, une colonne par variable, une colonne = un vecteur.
- `nrow()`, `ncol()`, `dim()`, `names()` décrivent sa forme ; `head()`, `str()`, `summary()` l'inspectent.
- `tableau$colonne` extrait une colonne ; `tableau$nouvelle <- ...` en crée une.
- `rbind()` ajoute des lignes, à condition d'avoir les mêmes colonnes.
- `iris` et `mtcars` sont des jeux de données intégrés, idéaux pour s'entraîner.

## Exercices

### Exercice 1 — Créer un tableau de produits

Créez un data frame `produits` de trois lignes : Stylo à 1.5 euro (stock 120), Cahier à 3.2 euros (stock 80), Sac à 24.9 euros (stock 15). Affichez-le puis son nombre de lignes.

```solution-r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac"),
  prix    = c(1.5, 3.2, 24.9),
  stock   = c(120, 80, 15)
)
produits
nrow(produits)
```

```text
  produit prix stock
1   Stylo  1.5   120
2  Cahier  3.2    80
3     Sac 24.9    15
[1] 3
```

### Exercice 2 — Statistiques sur une colonne

Avec le tableau `produits` de l'exercice 1, calculez le prix moyen, le stock total et le prix maximal.

```solution-r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac"),
  prix    = c(1.5, 3.2, 24.9),
  stock   = c(120, 80, 15)
)
mean(produits$prix)
sum(produits$stock)
max(produits$prix)
```

```text
[1] 9.866667
[1] 215
[1] 24.9
```

La moyenne vaut (1.5 + 3.2 + 24.9) / 3, soit environ 9.866667 : R affiche 7 chiffres significatifs.

### Exercice 3 — Une colonne calculée

Ajoutez à `produits` une colonne `valeur_stock` égale au prix multiplié par le stock, puis affichez la colonne `valeur_stock` seule.

```solution-r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac"),
  prix    = c(1.5, 3.2, 24.9),
  stock   = c(120, 80, 15)
)
produits$valeur_stock <- produits$prix * produits$stock
produits$valeur_stock
```

```text
[1] 180.0 256.0 373.5
```
"""

M3_L2 = r"""
## Les crochets à deux dimensions

Un data frame a deux dimensions. Pour en extraire une partie, on utilise les crochets avec **deux indices séparés par une virgule** : `tableau[lignes, colonnes]`. Laisser un indice vide signifie « tous ».

Nous utiliserons le tableau suivant dans toute la leçon :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
```

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants[2, ]
etudiants[, "note"]
etudiants[1:3, c("prenom", "note")]
```

```text
  prenom age note filiere
2  Lucas  24    9 Gestion
[1] 14.5  9.0 16.0 11.5 18.0  7.5
  prenom note
1  Amina 14.5
2  Lucas  9.0
3  Sofia 16.0
```

- `etudiants[2, ]` : la ligne 2, toutes les colonnes (notez la virgule, suivie d'un espace vide) ;
- `etudiants[, "note"]` : toute la colonne `note`, sous forme de vecteur ;
- `etudiants[1:3, c("prenom", "note")]` : les lignes 1 à 3 et deux colonnes choisies par leur nom.

> Oublier la virgule change le sens : `etudiants["note"]` (sans virgule) renvoie un data frame d'une colonne, alors que `etudiants[, "note"]` renvoie un vecteur. Quand une sélection ne contient qu'une colonne, R simplifie le résultat en vecteur.

## Filtrer les lignes avec une condition

Vous avez appris à filtrer un vecteur avec une condition ; c'est exactement la même idée, appliquée aux **lignes** :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants[etudiants$note >= 10, c("prenom", "note")]
```

```text
  prenom note
1  Amina 14.5
3  Sofia 16.0
4  Karim 11.5
5   Emma 18.0
```

La condition `etudiants$note >= 10` produit un vecteur de `TRUE` et `FALSE` (un par ligne) ; placé avant la virgule, il garde les lignes `TRUE`. Remarquez que les numéros de ligne d'origine sont **conservés** (1, 3, 4, 5).

On combine les conditions avec `&` (et) et `|` (ou) :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants[etudiants$filiere == "Info" & etudiants$age >= 21, ]
```

```text
  prenom age note filiere
1  Amina  21 14.5    Info
3  Sofia  22 16.0    Info
```

La répétition de `etudiants$` alourdit l'écriture. La fonction `subset()` permet de désigner les colonnes directement par leur nom :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
subset(etudiants, note >= 10, select = c(prenom, note))
```

```text
  prenom note
1  Amina 14.5
3  Sofia 16.0
4  Karim 11.5
5   Emma 18.0
```

`subset()` convient aux manipulations simples ; le module 4 présente `filter()` et `select()` du package dplyr, plus puissants et plus lisibles.

## Trier avec `order()`

La fonction `order()` renvoie les **positions** qui mettraient un vecteur en ordre. Utilisée comme indice de ligne, elle trie le tableau :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
order(c(30, 10, 20))
etudiants[order(etudiants$note, decreasing = TRUE), c("prenom", "note")]
```

```text
[1] 2 3 1
  prenom note
5   Emma 18.0
3  Sofia 16.0
1  Amina 14.5
4  Karim 11.5
2  Lucas  9.0
6   Hugo  7.5
```

`order(c(30, 10, 20))` renvoie `2 3 1` : le plus petit (10) est en position 2, puis 20 en position 3, puis 30 en position 1. Avec `decreasing = TRUE`, on trie du plus grand au plus petit. Pour un tri croissant, on omet l'argument ; pour un tri sur du texte, l'ordre est alphabétique.

## Créer une colonne conditionnelle

`ifelse()` (leçon 2.3) produit une colonne à partir d'une condition :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
etudiants$mention <- ifelse(etudiants$note >= 10, "admis", "ajourné")
etudiants[, c("prenom", "note", "mention")]
```

```text
  prenom note mention
1  Amina 14.5   admis
2  Lucas  9.0 ajourné
3  Sofia 16.0   admis
4  Karim 11.5   admis
5   Emma 18.0   admis
6   Hugo  7.5 ajourné
```

## Résumer par groupe

Comment calculer la note moyenne **par filière** ? La fonction `tapply()` applique une fonction à un vecteur, séparément pour chaque modalité d'un second vecteur :

```r
etudiants <- data.frame(
  prenom  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo"),
  age     = c(21, 24, 22, 30, 19, 26),
  note    = c(14.5, 9, 16, 11.5, 18, 7.5),
  filiere = c("Info", "Gestion", "Info", "Gestion", "Info", "Gestion")
)
round(tapply(etudiants$note, etudiants$filiere, mean), 1)
```

```text
Gestion    Info 
    9.3    16.2 
```

La filière Gestion a une moyenne de 9.3 et la filière Info de 16.2 (les moyennes exactes sont 9.333… et 16.166…, arrondies à une décimale). Le module 4 présente une méthode plus lisible avec `group_by()` et `summarise()`.

## Valeurs manquantes dans un tableau

Les `NA` se repèrent colonne par colonne. Pour compter les manquants dans chaque colonne, on utilise `colSums(is.na(tableau))` ; pour supprimer les lignes incomplètes, `na.omit(tableau)`. Vérifiez toujours combien de lignes vous perdez avant de supprimer quoi que ce soit.

## À retenir

- `tableau[lignes, colonnes]` : un indice vide signifie « tout » ; la virgule est indispensable.
- Filtrer : `tableau[condition, ]` ; la condition porte sur une colonne et produit un `TRUE` ou `FALSE` par ligne.
- `subset(tableau, condition, select = colonnes)` évite de répéter le nom du tableau.
- Trier : `tableau[order(tableau$colonne, decreasing = TRUE), ]`.
- `ifelse()` crée une colonne conditionnelle ; `tapply()` résume une colonne par groupe.

## Exercices

### Exercice 1 — Produits en stock

Avec le tableau ci-dessous, affichez les produits dont le stock est supérieur à 0.

```r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac", "Agenda", "Règle"),
  prix    = c(1.5, 3.2, 24.9, 8, 0.9),
  stock   = c(120, 80, 15, 0, 200)
)
```

```solution-r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac", "Agenda", "Règle"),
  prix    = c(1.5, 3.2, 24.9, 8, 0.9),
  stock   = c(120, 80, 15, 0, 200)
)
produits[produits$stock > 0, ]
```

```text
  produit prix stock
1   Stylo  1.5   120
2  Cahier  3.2    80
3     Sac 24.9    15
5   Règle  0.9   200
```

### Exercice 2 — Classement par prix

Avec le même tableau `produits`, affichez les colonnes `produit` et `prix`, triées du produit le plus cher au moins cher.

```solution-r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac", "Agenda", "Règle"),
  prix    = c(1.5, 3.2, 24.9, 8, 0.9),
  stock   = c(120, 80, 15, 0, 200)
)
produits[order(produits$prix, decreasing = TRUE), c("produit", "prix")]
```

```text
  produit prix
3     Sac 24.9
4  Agenda  8.0
2  Cahier  3.2
1   Stylo  1.5
5   Règle  0.9
```

### Exercice 3 — Produits chers et en stock

Affichez les produits dont le prix dépasse 2 euros **et** dont le stock est positif, avec `subset()`. Combien de produits sont concernés ?

```solution-r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac", "Agenda", "Règle"),
  prix    = c(1.5, 3.2, 24.9, 8, 0.9),
  stock   = c(120, 80, 15, 0, 200)
)
resultat <- subset(produits, prix > 2 & stock > 0)
resultat
nrow(resultat)
```

```text
  produit prix stock
2  Cahier  3.2    80
3     Sac 24.9    15
[1] 2
```

L'agenda coûte plus de 2 euros mais son stock est nul : il est exclu.
"""

M3_L3 = r"""
## D'où viennent les données ?

Dans la pratique, on charge rarement ses données à la main : elles se trouvent dans un fichier, le plus souvent au format **CSV** (*Comma-Separated Values*), un fichier texte où chaque ligne est un individu et où les valeurs sont séparées par un caractère. Cette leçon explique comment lire et écrire ces fichiers.

## Où R cherche-t-il vos fichiers ?

R travaille dans un **répertoire de travail** (*working directory*). Quand vous donnez un nom de fichier sans chemin complet, R le cherche dans ce répertoire.

```r
getwd()
```

La fonction `getwd()` affiche le répertoire courant. Sa valeur dépend de votre ordinateur, nous ne pouvons donc pas montrer de résultat.

Deux bonnes pratiques :

1. **Travaillez dans un projet RStudio** (menu *File > New Project*). Le répertoire de travail devient automatiquement le dossier du projet : vos scripts et vos fichiers de données sont rangés ensemble, et le projet s'ouvre toujours au bon endroit.
2. **Utilisez des chemins relatifs** au projet, par exemple `"donnees/ventes.csv"`, plutôt que des chemins absolus comme `"C:/Users/Amina/Documents/..."`, qui ne fonctionnent que sur votre machine.

> Dans les chemins, utilisez toujours des barres obliques normales `/`, même sous Windows. La barre oblique inverse `\` a un rôle spécial dans les textes R et provoque des erreurs.

Évitez `setwd()` dans vos scripts : un chemin figé dans le script casse dès qu'il est copié sur un autre ordinateur.

## Lire un fichier CSV

La fonction de base est `read.csv()`. Pour que les exemples de cette leçon fonctionnent sans fichier, nous utilisons l'argument `text =`, qui lit du texte comme s'il s'agissait d'un fichier :

```r
texte <- "produit,prix,stock
Stylo,1.5,120
Cahier,3.2,80
Sac,24.9,15"

produits <- read.csv(text = texte)
produits
```

```text
  produit prix stock
1   Stylo  1.5   120
2  Cahier  3.2    80
3     Sac 24.9    15
```

Avec un vrai fichier, on écrirait `produits <- read.csv("donnees/produits.csv")`. Par défaut, `read.csv()` suppose que :

- la première ligne contient les **noms de colonnes** (`header = TRUE`) ;
- le séparateur est la **virgule** ;
- le séparateur décimal est le **point**.

## Les fichiers « à la française »

Les tableurs configurés en français (Excel, notamment) enregistrent souvent les CSV avec un **point-virgule** comme séparateur et une **virgule** comme séparateur décimal. La fonction `read.csv2()` est faite pour ce cas :

```r
texte_fr <- "produit;prix;stock
Stylo;1,5;120
Cahier;3,2;80
Sac;24,9;15"

produits <- read.csv2(text = texte_fr)
produits
```

```text
  produit prix stock
1   Stylo  1.5   120
2  Cahier  3.2    80
3     Sac 24.9    15
```

Pour tout autre format, la fonction générale `read.table()` accepte les arguments `sep` (séparateur) et `dec` (séparateur décimal), comme `read.csv(fichier, sep = ";", dec = ",")`.

> Symptôme classique : après `read.csv()`, le tableau n'a **qu'une seule colonne**, dont le nom contient des points-virgules. C'est le signe que le fichier utilise `;` : relisez-le avec `read.csv2()`.

## Valeurs manquantes à l'import

Une case vide devient `NA` pour les colonnes numériques :

```r
texte <- "nom,age
Amina,21
Lucas,
Sofia,22"

donnees <- read.csv(text = texte)
donnees
```

```text
    nom age
1 Amina  21
2 Lucas  NA
3 Sofia  22
```

Si les manquants sont codés autrement dans le fichier (« inconnu », « -99 », « n/a »), la colonne est lue comme du **texte** et les calculs échouent. L'argument `na.strings` indique à R quels textes signifient « manquant » :

```r
texte <- "nom,age
Amina,21
Lucas,inconnu"

class(read.csv(text = texte)$age)
class(read.csv(text = texte, na.strings = "inconnu")$age)
```

```text
[1] "character"
[1] "integer"
```

Après chaque import, vérifiez avec `str()` que les colonnes ont le type attendu : un nombre lu comme du texte est l'une des erreurs les plus fréquentes.

## Écrire un fichier

`write.csv()` enregistre un data frame :

```r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac"),
  prix    = c(1.5, 3.2, 24.9),
  stock   = c(120, 80, 15)
)
write.csv(produits, "produits_export.csv", row.names = FALSE)
```

L'argument `row.names = FALSE` évite d'écrire les numéros de ligne dans une colonne supplémentaire : sans lui, une colonne inutile apparaît à la relecture. Sans nom de fichier, `write.csv()` écrit dans la console, ce qui permet de voir le résultat :

```r
produits <- data.frame(
  produit = c("Stylo", "Cahier", "Sac"),
  prix    = c(1.5, 3.2, 24.9),
  stock   = c(120, 80, 15)
)
write.csv(produits, row.names = FALSE)
```

```text
"produit","prix","stock"
"Stylo",1.5,120
"Cahier",3.2,80
"Sac",24.9,15
```

Pour produire un fichier lisible directement par un Excel français, utilisez `write.csv2()`. Pour conserver un objet R tel quel (types et facteurs compris), `saveRDS(produits, "produits.rds")` l'enregistre et `readRDS("produits.rds")` le relit.

## Accents et encodage

Si les accents s'affichent mal après un import (par exemple « Ã© » au lieu de « é »), c'est un problème d'**encodage**. Essayez `read.csv("fichier.csv", fileEncoding = "UTF-8")` ou, pour d'anciens fichiers Windows, `fileEncoding = "latin1"`. Enregistrez vos propres fichiers en UTF-8 chaque fois que possible.

## D'autres formats et le tidyverse

- **Excel** : le package `readxl` fournit `read_excel("fichier.xlsx")` ;
- **tidyverse** : le package `readr` propose `read_csv()` et `read_csv2()`, plus rapides, qui devinent les types de colonnes et renvoient un *tibble* (une variante moderne du data frame). Les noms diffèrent de ceux de R de base par un tiret bas : `read_csv` et non `read.csv`.

Dans cette formation, nous restons sur les fonctions de R de base pour l'import, afin que chaque exemple fonctionne sans installation.

## À retenir

- Travaillez dans un projet RStudio et utilisez des chemins relatifs avec `/`.
- `read.csv()` : séparateur virgule ; `read.csv2()` : séparateur point-virgule et décimale virgule.
- Un tableau d'une seule colonne après l'import signale un mauvais séparateur.
- Vérifiez les types avec `str()` ; `na.strings` indique les codes de valeur manquante.
- `write.csv(tableau, "fichier.csv", row.names = FALSE)` exporte ; `saveRDS()` / `readRDS()` conservent un objet R.

## Exercices

### Exercice 1 — Lire des notes

Lisez le texte ci-dessous (colonnes séparées par des points-virgules, décimale en virgule), puis affichez la moyenne de la colonne `note`.

```r
texte <- "eleve;note
Amina;14,5
Lucas;9
Sofia;16"
```

```solution-r
texte <- "eleve;note
Amina;14,5
Lucas;9
Sofia;16"
notes <- read.csv2(text = texte)
mean(notes$note)
```

```text
[1] 13.16667
```

La moyenne vaut (14.5 + 9 + 16) / 3, soit environ 13.16667.

### Exercice 2 — Diagnostiquer un import

Après `donnees <- read.csv("clients.csv")`, la commande `ncol(donnees)` renvoie 1 alors que le fichier devrait contenir 4 colonnes. Que s'est-il probablement passé et que faire ?

```solution-text
Le fichier est sans doute au format « français » : colonnes séparées par des points-virgules.
read.csv() attend des virgules et lit donc chaque ligne comme une seule colonne.
Il faut utiliser read.csv2("clients.csv") ou read.csv("clients.csv", sep = ";").
Vérifier ensuite avec ncol() et str() que le tableau a 4 colonnes aux bons types.
```

### Exercice 3 — Exporter proprement

Écrivez l'instruction qui enregistre un data frame `resultats` dans le fichier `resultats.csv` sans numéros de ligne. Pourquoi cette précaution ?

```solution-r
resultats <- data.frame(produit = c("Stylo", "Sac"), ventes = c(120, 15))
write.csv(resultats, "resultats.csv", row.names = FALSE)
```

Sans `row.names = FALSE`, R ajoute une première colonne contenant les numéros de ligne. À la relecture, cette colonne inutile apparaît comme une variable de plus, ce qui perturbe le tableau.
"""

# ---------------------------------------------------------------------------
# Module 4 — dplyr
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le tidyverse et dplyr

**dplyr** est un package du **tidyverse** dédié à la manipulation de tableaux. Il remplace les crochets par des **verbes** aux noms explicites : `select()` choisit des colonnes, `filter()` des lignes, `arrange()` trie, `mutate()` crée des colonnes, `summarise()` résume. Si vous ne l'avez pas encore, installez-le une fois (`install.packages("dplyr")`), puis chargez-le à chaque session :

```r
library(dplyr)
```

Au chargement, R affiche un message indiquant que certaines fonctions de dplyr (comme `filter()`) masquent des fonctions de R de base : c'est normal.

Les exemples du module utilisent ce tableau de commandes d'une boutique (données fictives) :

```r
commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes
```

```text
  id client    categorie montant ville
1  1  Amina    Papeterie      45  Lyon
2  2  Lucas Informatique     320 Paris
3  3  Sofia    Papeterie      60  Lyon
4  4  Karim     Mobilier     150  Nice
5  5   Emma Informatique     210 Paris
6  6   Hugo    Papeterie      30  Nice
7  7  Amina    Papeterie      80  Lyon
8  8  Sofia Informatique     400 Paris
```

## `select()` : choisir des colonnes

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
select(commandes, client, montant)
```

Le premier argument est le tableau, les suivants sont les **noms de colonnes, sans guillemets**. Le résultat contient uniquement `client` et `montant`. On peut aussi exclure : `select(commandes, -id)` garde tout sauf `id`.

## Le pipe : enchaîner les opérations

Le **pipe** `|>` transmet le résultat de gauche comme **premier argument** de la fonction de droite. On lit « puis » :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |> select(client, montant) |> head(3)
```

```text
  client montant
1  Amina      45
2  Lucas     320
3  Sofia      60
```

Cette instruction se lit : « prendre `commandes`, puis choisir les colonnes `client` et `montant`, puis garder les 3 premières lignes ». C'est équivalent à `head(select(commandes, client, montant), 3)`, mais bien plus lisible, car l'ordre d'écriture suit l'ordre des opérations.

> Le pipe `|>` est intégré à R depuis la version 4.1. Dans beaucoup de codes, vous verrez aussi `%>%` (fourni par le package magrittr, chargé avec dplyr) : les deux s'utilisent de la même façon dans nos exemples. Dans RStudio, le raccourci Ctrl + Maj + M insère un pipe.

Pour la lisibilité, on écrit **un verbe par ligne**, le pipe en fin de ligne :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  select(client, montant) |>
  head(3)
```

## `filter()` : garder des lignes

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |> filter(montant >= 100)
```

```text
  id client    categorie montant ville
1  2  Lucas Informatique     320 Paris
2  4  Karim     Mobilier     150  Nice
3  5   Emma Informatique     210 Paris
4  8  Sofia Informatique     400 Paris
```

Les noms de colonnes s'écrivent directement, sans `commandes$`. Remarquez que dplyr **renumérote** les lignes du résultat (1 à 4), contrairement aux crochets.

Plusieurs conditions séparées par une virgule sont combinées avec **ET** :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |> filter(categorie == "Informatique", ville == "Paris")
```

Les trois commandes informatiques ont été passées à Paris : le résultat contient les lignes d'identifiant 2, 5 et 8. Pour un **OU**, on utilise `|`, et pour tester plusieurs valeurs possibles, `%in%` :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |> filter(ville %in% c("Lyon", "Nice"))
```

```text
  id client categorie montant ville
1  1  Amina Papeterie      45  Lyon
2  3  Sofia Papeterie      60  Lyon
3  4  Karim  Mobilier     150  Nice
4  6   Hugo Papeterie      30  Nice
5  7  Amina Papeterie      80  Lyon
```

La largeur de la colonne `categorie` s'adapte au texte le plus long **du résultat** (ici « Papeterie ») : R recalcule l'alignement à chaque affichage.

## `arrange()` : trier

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |> arrange(desc(montant)) |> select(client, montant) |> head(3)
```

```text
  client montant
1  Sofia     400
2  Lucas     320
3   Emma     210
```

`arrange(montant)` trie par ordre croissant ; `desc()` inverse l'ordre. On peut donner plusieurs colonnes : `arrange(ville, desc(montant))` trie par ville, puis par montant décroissant à l'intérieur de chaque ville.

## Un pipeline complet

On enchaîne les verbes : les commandes de papeterie, de la plus grosse à la plus petite, avec seulement deux colonnes.

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  filter(categorie == "Papeterie") |>
  arrange(desc(montant)) |>
  select(client, montant)
```

```text
  client montant
1  Amina      80
2  Sofia      60
3  Amina      45
4   Hugo      30
```

Faites attention à l'**ordre** : si l'on appliquait `select(client, montant)` avant `filter(categorie == "Papeterie")`, la colonne `categorie` n'existerait plus et R renverrait une erreur.

## Quelques verbes utiles

| Verbe | Rôle | Exemple |
|---|---|---|
| `rename()` | renommer une colonne (nouveau nom = ancien) | `rename(commandes, prix = montant)` |
| `distinct()` | supprimer les doublons | `commandes \|> distinct(ville)` |
| `slice_max()` | garder les lignes aux plus grandes valeurs | `slice_max(commandes, montant, n = 2)` |
| `slice_head()` | garder les n premières lignes | `slice_head(commandes, n = 5)` |

`distinct(ville)` renvoie les trois villes présentes : Lyon, Paris et Nice. `slice_max(commandes, montant, n = 2)` renvoie les deux commandes aux plus grands montants : celles de Sofia (400) et de Lucas (320).

## À retenir

- dplyr s'installe une fois (`install.packages("dplyr")`) et se charge avec `library(dplyr)`.
- `select()` choisit des colonnes, `filter()` des lignes, `arrange()` trie (`desc()` pour décroissant).
- Le pipe `|>` envoie le résultat à gauche comme premier argument de la fonction suivante.
- Les noms de colonnes s'écrivent sans guillemets ni `tableau$`.
- Un verbe par ligne, et attention à l'ordre des étapes du pipeline.

## Exercices

### Exercice 1 — Grosses commandes

Affichez les colonnes `client` et `montant` des commandes dont le montant est supérieur à 200 euros.

```solution-r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  filter(montant > 200) |>
  select(client, montant)
```

```text
  client montant
1  Lucas     320
2   Emma     210
3  Sofia     400
```

### Exercice 2 — Commandes de Lyon

Affichez toutes les commandes passées à Lyon, triées de la plus petite à la plus grande.

```solution-r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  filter(ville == "Lyon") |>
  arrange(montant)
```

```text
  id client categorie montant ville
1  1  Amina Papeterie      45  Lyon
2  3  Sofia Papeterie      60  Lyon
3  7  Amina Papeterie      80  Lyon
```

### Exercice 3 — Trouver l'erreur

Ce code produit une erreur. Pourquoi ? `commandes |> select(client, montant) |> filter(ville == "Paris")`

```solution-text
Après select(client, montant), le tableau ne contient plus que ces deux colonnes : la colonne ville n'existe plus,
donc filter(ville == "Paris") échoue (objet « ville » introuvable).
Il faut filtrer d'abord, puis sélectionner :
commandes |> filter(ville == "Paris") |> select(client, montant)
```
"""

M4_L2 = r"""
## `mutate()` : créer ou modifier des colonnes

`mutate()` ajoute des colonnes calculées à partir des colonnes existantes, sans modifier le tableau d'origine (le résultat est un nouveau tableau). On reprend le tableau `commandes` de la leçon précédente (à recréer si votre session est nouvelle) :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  mutate(montant_ttc = montant * 1.2) |>
  select(client, montant, montant_ttc) |>
  head(4)
```

```text
  client montant montant_ttc
1  Amina      45          54
2  Lucas     320         384
3  Sofia      60          72
4  Karim     150         180
```

Un calcul sur une colonne s'applique à toutes les lignes (vectorisation). Pour conserver le résultat, affectez-le : `commandes <- commandes |> mutate(...)`. Si vous donnez à la nouvelle colonne le nom d'une colonne existante, celle-ci est remplacée.

## `case_when()` : plusieurs cas

Pour répartir les lignes en catégories selon plusieurs conditions, `case_when()` remplace une série de `ifelse()` imbriqués. Chaque ligne écrit `condition ~ valeur` ; la **première** condition vraie l'emporte :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  mutate(taille = case_when(
    montant >= 200 ~ "grand",
    montant >= 100 ~ "moyen",
    TRUE           ~ "petit"
  )) |>
  select(client, montant, taille)
```

```text
  client montant taille
1  Amina      45  petit
2  Lucas     320  grand
3  Sofia      60  petit
4  Karim     150  moyen
5   Emma     210  grand
6   Hugo      30  petit
7  Amina      80  petit
8  Sofia     400  grand
```

La dernière ligne `TRUE ~ "petit"` joue le rôle de cas par défaut : `TRUE` est toujours vrai, donc elle capte tout ce qui n'a pas été classé plus haut.

## `summarise()` : résumer un tableau

`summarise()` réduit le tableau à **une ligne** de résumés :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  summarise(total = sum(montant), moyenne = mean(montant), nb = n())
```

```text
  total moyenne nb
1  1295 161.875  8
```

La fonction `n()` compte le nombre de lignes. Le chiffre d'affaires total est de 1295 euros pour 8 commandes, soit 161.875 euros en moyenne.

## `group_by()` : résumer par groupe

Associé à `group_by()`, `summarise()` calcule un résumé **par groupe** : une ligne par modalité.

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
par_categorie <- commandes |>
  group_by(categorie) |>
  summarise(total = sum(montant), moyenne = mean(montant), nb = n())
par_categorie
```

Le résultat contient une ligne par catégorie, triée par ordre alphabétique :

| categorie | total | moyenne | nb |
|---|---|---|---|
| Informatique | 930 | 310 | 3 |
| Mobilier | 150 | 150 | 1 |
| Papeterie | 215 | 53.75 | 4 |

R affiche ce résultat sous forme de **tibble** : un data frame modernisé, qui précise sa taille et le type de chaque colonne (`<chr>` pour le texte, `<dbl>` pour les nombres décimaux, `<int>` pour les entiers). Il s'utilise comme un data frame ordinaire. La présentation exacte dépend de la version des packages : c'est pourquoi nous décrivons ici le contenu sous forme de tableau.

On peut grouper par plusieurs variables : `group_by(ville, categorie)` produit une ligne par couple ville-catégorie présent dans les données.

> Un tableau groupé reste groupé après `summarise()` dans certains cas. Si des calculs ultérieurs vous surprennent, ajoutez `ungroup()` à la fin du pipeline, ou `.groups = "drop"` dans `summarise()`.

## Compter : `count()` et `n_distinct()`

Compter les lignes par modalité est si courant que dplyr propose `count()` :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |> count(categorie, sort = TRUE)
```

```text
     categorie n
1    Papeterie 4
2 Informatique 3
3     Mobilier 1
```

`sort = TRUE` trie du plus fréquent au moins fréquent. `n_distinct()` compte les valeurs différentes : `n_distinct(commandes$client)` vaut 6 (Amina et Sofia ont chacune passé deux commandes).

## Un exemple complet : les meilleurs clients

Quels clients ont dépensé le plus ? On regroupe par client, on additionne, puis on trie :

```r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
meilleurs <- commandes |>
  group_by(client) |>
  summarise(depense = sum(montant), commandes = n()) |>
  arrange(desc(depense))
meilleurs
```

| client | depense | commandes |
|---|---|---|
| Sofia | 460 | 2 |
| Lucas | 320 | 1 |
| Emma | 210 | 1 |
| Karim | 150 | 1 |
| Amina | 125 | 2 |
| Hugo | 30 | 1 |

Sofia arrive en tête avec 460 euros (60 + 400) en deux commandes. Notez l'intérêt de `summarise()` : le nom donné à chaque résumé (`depense`, `commandes`) devient le nom de la colonne.

## Les valeurs manquantes dans les résumés

Comme pour les vecteurs, une colonne contenant des `NA` donne un résultat `NA`. On ajoute `na.rm = TRUE` dans la fonction de résumé : `summarise(moyenne = mean(montant, na.rm = TRUE))`. Pour ne garder que les lignes complètes, `filter(!is.na(montant))`.

## À retenir

- `mutate()` ajoute ou modifie des colonnes ; `case_when()` gère plusieurs cas (le premier vrai l'emporte).
- `summarise()` réduit le tableau à une ligne de résumés ; `n()` compte les lignes.
- `group_by()` + `summarise()` calcule un résumé par groupe ; `ungroup()` supprime le groupement.
- `count(colonne)` compte les occurrences ; `sort = TRUE` trie du plus fréquent au moins fréquent.
- Les `NA` contaminent les résumés : utilisez `na.rm = TRUE` ou filtrez avec `!is.na()`.

## Exercices

### Exercice 1 — Remise de 10 %

Créez une colonne `montant_remise` égale à 90 % du montant, puis affichez les colonnes `id`, `montant` et `montant_remise` pour les 3 premières commandes.

```solution-r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  mutate(montant_remise = montant * 0.9) |>
  select(id, montant, montant_remise) |>
  head(3)
```

```text
  id montant montant_remise
1  1      45           40.5
2  2     320          288.0
3  3      60           54.0
```

### Exercice 2 — Total par ville

Calculez le chiffre d'affaires total et le nombre de commandes par ville, triés du plus grand total au plus petit. Quelle ville arrive en tête ?

```solution-r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  group_by(ville) |>
  summarise(total = sum(montant), nb = n()) |>
  arrange(desc(total))
```

```solution-text
Le résultat contient trois lignes :
Paris : 930 euros (3 commandes) ; Lyon : 185 euros (3 commandes) ; Nice : 180 euros (2 commandes).
Paris arrive largement en tête, avec les trois commandes informatiques.
```

### Exercice 3 — Part de chaque catégorie

Avec `summarise()`, calculez le total des commandes de papeterie en filtrant d'abord, puis la proportion qu'il représente dans le total général (1295).

```solution-r
library(dplyr)

commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
total_papeterie <- commandes |>
  filter(categorie == "Papeterie") |>
  summarise(total = sum(montant))
total_papeterie$total
round(total_papeterie$total / sum(commandes$montant) * 100, 1)
```

```text
[1] 215
[1] 16.6
```

215 / 1295 vaut environ 0.166 : la papeterie représente environ 16.6 % du chiffre d'affaires.
"""

M4_L3 = r"""
## Pourquoi joindre des tableaux ?

Les données sont souvent réparties dans **plusieurs tableaux** : les commandes d'un côté, la description des clients de l'autre. On les relie grâce à une colonne commune, la **clé de jointure** (ici `client`). Reprenons le tableau `commandes` (8 lignes) et ajoutons un tableau `clients` :

```r
clients <- data.frame(
  client  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Nadia"),
  segment = c("Pro", "Particulier", "Pro", "Particulier", "Pro", "Particulier")
)
```

Observez deux détails : **Hugo** a passé une commande mais ne figure pas dans `clients`, et **Nadia** est dans `clients` sans avoir commandé.

## `left_join()` : garder tout le tableau de gauche

```r
library(dplyr)

clients <- data.frame(
  client  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Nadia"),
  segment = c("Pro", "Particulier", "Pro", "Particulier", "Pro", "Particulier")
)
commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  left_join(clients, by = "client") |>
  select(id, client, montant, segment)
```

```text
  id client montant     segment
1  1  Amina      45         Pro
2  2  Lucas     320 Particulier
3  3  Sofia      60         Pro
4  4  Karim     150 Particulier
5  5   Emma     210         Pro
6  6   Hugo      30        <NA>
7  7  Amina      80         Pro
8  8  Sofia     400         Pro
```

`left_join()` conserve **toutes les lignes du tableau de gauche** (`commandes`) et ajoute les colonnes de droite. Hugo n'a pas de correspondance : son segment vaut `NA` (affiché `<NA>` pour les colonnes de texte). Nadia, absente des commandes, n'apparaît pas.

## Les autres jointures

| Fonction | Résultat |
|---|---|
| `left_join(x, y)` | toutes les lignes de `x`, avec les colonnes de `y` quand il y a correspondance |
| `inner_join(x, y)` | seulement les lignes présentes **dans les deux** tableaux |
| `full_join(x, y)` | toutes les lignes des deux tableaux |
| `anti_join(x, y)` | les lignes de `x` **sans** correspondance dans `y` |

```r
library(dplyr)

clients <- data.frame(
  client  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Nadia"),
  segment = c("Pro", "Particulier", "Pro", "Particulier", "Pro", "Particulier")
)
commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
nrow(inner_join(commandes, clients, by = "client"))
nrow(left_join(commandes, clients, by = "client"))
```

```text
[1] 7
[1] 8
```

`inner_join()` perd la commande de Hugo (7 lignes) tandis que `left_join()` la conserve (8 lignes). Choisir la mauvaise jointure fait **perdre des lignes sans erreur ni message** : comparez toujours `nrow()` avant et après.

`anti_join()` est idéal pour repérer les anomalies :

```r
library(dplyr)

clients <- data.frame(
  client  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Nadia"),
  segment = c("Pro", "Particulier", "Pro", "Particulier", "Pro", "Particulier")
)
commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
anti_join(commandes, clients, by = "client")
anti_join(clients, commandes, by = "client")
```

```text
  id client categorie montant ville
1  6   Hugo Papeterie      30  Nice
  client     segment
1  Nadia Particulier
```

Le premier appel retrouve la commande d'un client inconnu ; le second, un client qui n'a jamais commandé.

Si la clé porte des noms différents dans les deux tableaux, on les associe : `left_join(commandes, clients, by = c("client" = "nom_client"))`.

> Une clé doit être **unique** dans le tableau de droite. Si `clients` contenait deux lignes pour « Amina », chaque commande d'Amina serait dupliquée dans le résultat. Vérifiez avec `count(clients, client)` : aucune valeur de `n` ne doit dépasser 1.

## Résumer après une jointure

On peut enchaîner jointure et résumé : le chiffre d'affaires par segment.

```r
library(dplyr)

clients <- data.frame(
  client  = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Nadia"),
  segment = c("Pro", "Particulier", "Pro", "Particulier", "Pro", "Particulier")
)
commandes <- data.frame(
  id        = 1:8,
  client    = c("Amina", "Lucas", "Sofia", "Karim", "Emma", "Hugo", "Amina", "Sofia"),
  categorie = c("Papeterie", "Informatique", "Papeterie", "Mobilier",
                "Informatique", "Papeterie", "Papeterie", "Informatique"),
  montant   = c(45, 320, 60, 150, 210, 30, 80, 400),
  ville     = c("Lyon", "Paris", "Lyon", "Nice", "Paris", "Nice", "Lyon", "Paris")
)
commandes |>
  left_join(clients, by = "client") |>
  group_by(segment) |>
  summarise(total = sum(montant))
```

| segment | total |
|---|---|
| Particulier | 470 |
| Pro | 795 |
| NA | 30 |

Les clients « Pro » représentent 795 euros, les « Particulier » 470 euros, et 30 euros (la commande de Hugo) ne sont rattachés à aucun segment. Le total 795 + 470 + 30 = 1295 retombe bien sur le chiffre d'affaires global.

## Formats large et long

Un même jeu de données peut s'écrire de deux façons :

- **format large** : une colonne par mesure (pratique à lire pour un humain) ;
- **format long** : une colonne « variable » et une colonne « valeur » (le format attendu par ggplot2 et par de nombreuses fonctions).

Le package **tidyverse** `tidyr` convertit d'un format à l'autre. Voici des notes en format large :

```r
library(tidyr)

notes_large <- data.frame(
  etudiant = c("Amina", "Lucas"),
  maths    = c(14, 9),
  info     = c(16, 12),
  stats    = c(15, 11)
)

notes_long <- pivot_longer(notes_large,
                           cols = c(maths, info, stats),
                           names_to = "matiere",
                           values_to = "note")
as.data.frame(notes_long)

notes_retour <- pivot_wider(notes_long,
                            names_from = matiere,
                            values_from = note)
as.data.frame(notes_retour)
```

```text
  etudiant matiere note
1    Amina   maths   14
2    Amina    info   16
3    Amina   stats   15
4    Lucas   maths    9
5    Lucas    info   12
6    Lucas   stats   11
  etudiant maths info stats
1    Amina    14   16    15
2    Lucas     9   12    11
```

`pivot_longer()` empile les trois colonnes de matières : le résultat compte 6 lignes (2 étudiants × 3 matières) et trois colonnes, `etudiant`, `matiere` et `note`. L'opération inverse, `pivot_wider()`, reconstruit un tableau de 2 lignes avec une colonne par matière, comme au départ.

Les fonctions de tidyr renvoient un **tibble** ; `as.data.frame()` le convertit ici en data frame classique, pour un affichage identique à celui du reste de la formation.

## À retenir

- Une jointure relie deux tableaux grâce à une clé : `by = "client"`.
- `left_join()` garde toutes les lignes de gauche ; `inner_join()` seulement les correspondances ; `anti_join()` les lignes sans correspondance.
- Comparez `nrow()` avant et après : une mauvaise jointure perd ou duplique des lignes sans message.
- La clé du tableau de droite doit être unique.
- `pivot_longer()` passe au format long, `pivot_wider()` au format large.

## Exercices

### Exercice 1 — Enrichir un tableau

On dispose de `prix <- data.frame(produit = c("Stylo", "Cahier"), prix_unitaire = c(1.5, 3.2))` et de `ventes <- data.frame(produit = c("Stylo", "Cahier", "Stylo", "Sac"), quantite = c(10, 5, 20, 2))`. Ajoutez le prix unitaire aux ventes avec `left_join()`. Que devient la vente du Sac ?

```solution-r
library(dplyr)

prix <- data.frame(produit = c("Stylo", "Cahier"), prix_unitaire = c(1.5, 3.2))
ventes <- data.frame(produit = c("Stylo", "Cahier", "Stylo", "Sac"), quantite = c(10, 5, 20, 2))
left_join(ventes, prix, by = "produit")
```

```text
  produit quantite prix_unitaire
1   Stylo       10           1.5
2  Cahier        5           3.2
3   Stylo       20           1.5
4     Sac        2            NA
```

Le Sac n'a pas de prix dans le tableau `prix` : la vente est conservée (c'est le rôle de `left_join()`) mais son prix unitaire vaut `NA`.

### Exercice 2 — Choisir la bonne jointure

Avec les mêmes tableaux, quelle jointure donne uniquement les ventes dont le produit a un prix connu ? Combien de lignes obtient-on ? Quelle jointure isole la vente sans prix ?

```solution-r
library(dplyr)

ventes <- data.frame(produit = c("Stylo", "Cahier", "Stylo", "Sac"), quantite = c(10, 5, 20, 2))
prix <- data.frame(produit = c("Stylo", "Cahier"), prix_unitaire = c(1.5, 3.2))
nrow(inner_join(ventes, prix, by = "produit"))
anti_join(ventes, prix, by = "produit")
```

```text
[1] 3
  produit quantite
1     Sac        2
```

`inner_join()` conserve les 3 ventes qui ont un prix ; `anti_join()` retrouve la vente du Sac, sans correspondance.

### Exercice 3 — Format long ou large ?

Un tableau possède les colonnes `ville`, `ventes_2023` et `ventes_2024`. Dans quel format est-il ? Quelle fonction le convertit en un tableau à trois colonnes `ville`, `annee` et `ventes` ?

```solution-text
Il est au format large : une colonne par année.
pivot_longer(tableau, cols = c(ventes_2023, ventes_2024), names_to = "annee", values_to = "ventes")
produit le format long, avec une ligne par couple ville-année.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Graphiques et statistiques
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Voir ses données

Un bon graphique révèle en un coup d'œil ce qu'un tableau de chiffres cache : une tendance, des groupes, une valeur aberrante. R propose deux systèmes graphiques : les fonctions de **base** (`plot()`, `hist()`, `boxplot()`) et le package **ggplot2**, devenu la référence. Nous les présentons dans cet ordre.

Les graphiques s'affichent dans le panneau **Plots** de RStudio. Les images produites ne peuvent pas être reproduites dans cette leçon : nous décrivons ce que vous devez voir.

## Les graphiques de base en une ligne

```r
hist(mtcars$mpg)
boxplot(mpg ~ cyl, data = mtcars)
plot(mtcars$wt, mtcars$mpg)
```

`mtcars` est un jeu de données intégré à R sur des voitures : `mpg` est la consommation (en miles par gallon, donc plus la valeur est élevée, moins la voiture consomme), `wt` le poids et `cyl` le nombre de cylindres.

- `hist()` trace un histogramme de la consommation ;
- `boxplot(mpg ~ cyl, ...)` compare la consommation selon le nombre de cylindres (la formule se lit « mpg en fonction de cyl ») ;
- `plot(x, y)` trace un nuage de points du poids en abscisse et de la consommation en ordonnée.

Ces fonctions sont rapides, parfaites pour explorer. Pour des graphiques soignés et personnalisables, on préfère ggplot2.

## ggplot2 : la grammaire des graphiques

**ggplot2** construit un graphique par **couches** successives, assemblées avec le signe `+`. Trois ingrédients sont indispensables :

1. les **données** (un data frame) ;
2. une **esthétique** `aes()` (*aesthetics*) : quelles colonnes correspondent à quelles propriétés visuelles (axe x, axe y, couleur…) ;
3. une **géométrie** `geom_...()` : la forme dessinée (points, barres, lignes…).

```r
library(ggplot2)

ggplot(data = mtcars, aes(x = wt, y = mpg)) +
  geom_point()
```

Vous obtenez un nuage de points : le poids sur l'axe horizontal, la consommation sur l'axe vertical, un point par voiture. Plus les voitures sont lourdes, plus leur point est bas : elles parcourent moins de miles par gallon.

> Le `+` doit terminer la ligne, jamais en commencer une nouvelle : R considère qu'une ligne qui se termine sans `+` est une instruction complète. Écrire `+ geom_point()` en début de ligne provoque une erreur.

## Ajouter des couleurs et des titres

Les colonnes reliées à une propriété visuelle se placent **dans** `aes()` ; une valeur fixe se place **en dehors** :

```r
library(ggplot2)

ggplot(iris, aes(x = Sepal.Length, y = Petal.Length, color = Species)) +
  geom_point(size = 2) +
  labs(
    title = "Longueur des pétales selon celle des sépales",
    x = "Longueur du sépale (cm)",
    y = "Longueur du pétale (cm)",
    color = "Espèce"
  ) +
  theme_minimal()
```

Le jeu de données `iris` rassemble 150 fleurs de trois espèces. Ici, la couleur de chaque point dépend de la colonne `Species` (elle est donc dans `aes()`), tandis que `size = 2` fixe la taille de tous les points (hors `aes()`). Le graphique montre trois groupes de points aux couleurs différentes, et une légende apparaît automatiquement.

- `labs()` définit le titre, les noms des axes et de la légende ;
- `theme_minimal()` applique un thème épuré ; `theme_bw()` et `theme_classic()` sont d'autres choix.

## Les principales géométries

| Besoin | Géométrie | Variables |
|---|---|---|
| Relation entre deux variables numériques | `geom_point()` | x et y numériques |
| Distribution d'une variable numérique | `geom_histogram()` | x numérique |
| Comparer des distributions par groupe | `geom_boxplot()` | x catégorie, y numérique |
| Hauteur de barre = valeur donnée | `geom_col()` | x catégorie, y numérique |
| Hauteur de barre = nombre de lignes | `geom_bar()` | x catégorie |
| Évolution dans le temps | `geom_line()` | x ordonné, y numérique |

```r
library(ggplot2)

# Histogramme : on choisit le nombre de classes
ggplot(mtcars, aes(x = mpg)) +
  geom_histogram(bins = 8, fill = "steelblue", color = "white")

# Boîtes à moustaches : x doit être une catégorie, d'où factor()
ggplot(mtcars, aes(x = factor(cyl), y = mpg)) +
  geom_boxplot() +
  labs(x = "Cylindres", y = "Consommation (mpg)")
```

L'histogramme regroupe les voitures en 8 classes de consommation et montre la forme de la distribution. Les boîtes à moustaches comparent la consommation des voitures à 4, 6 et 8 cylindres : la boîte contient la moitié centrale des valeurs, le trait épais est la médiane, et les points isolés sont des valeurs atypiques.

## Un diagramme en barres à partir d'un résumé

`geom_col()` dessine des barres dont la hauteur est une valeur **déjà calculée**. On résume donc d'abord avec dplyr, puis on trace :

```r
library(ggplot2)
library(dplyr)

totaux <- data.frame(
  categorie = c("Papeterie", "Informatique", "Mobilier"),
  total     = c(215, 930, 150)
)

ggplot(totaux, aes(x = reorder(categorie, total), y = total)) +
  geom_col(fill = "steelblue") +
  coord_flip() +
  labs(x = NULL, y = "Chiffre d'affaires (euros)")
```

`reorder(categorie, total)` classe les catégories selon leur total, du plus petit au plus grand, au lieu de l'ordre alphabétique ; `coord_flip()` échange les axes pour obtenir des barres horizontales, plus lisibles quand les noms sont longs. `x = NULL` supprime le titre de l'axe horizontal.

## Plusieurs graphiques en un : les facettes

`facet_wrap()` découpe le graphique en **petits panneaux**, un par modalité d'une variable :

```r
library(ggplot2)

ggplot(iris, aes(x = Sepal.Length, y = Petal.Length)) +
  geom_point() +
  facet_wrap(~ Species)
```

On obtient trois nuages de points côte à côte, un par espèce, avec les mêmes axes pour comparer.

## Ajouter une droite de tendance

```r
library(ggplot2)

ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point() +
  geom_smooth(method = "lm", se = FALSE)
```

`geom_smooth(method = "lm")` ajoute la droite de régression linéaire (nous y reviendrons en leçon 2) ; `se = FALSE` retire la bande d'incertitude autour de la droite.

## Enregistrer un graphique

```r
library(ggplot2)

mon_graphique <- ggplot(mtcars, aes(x = wt, y = mpg)) + geom_point()
ggsave("consommation_poids.png", mon_graphique, width = 6, height = 4)
```

On stocke le graphique dans un objet, puis `ggsave()` l'enregistre ; le format est déduit de l'extension (`.png`, `.pdf`, `.svg`). Les dimensions sont en pouces par défaut.

## Les bonnes pratiques

- Un graphique doit répondre à **une question** : choisissez la géométrie en conséquence ;
- donnez-lui un titre et des axes nommés, avec les unités ;
- ne vous reposez pas sur la couleur seule : tout le monde ne distingue pas les mêmes teintes ;
- évitez les effets décoratifs qui n'apportent aucune information.

## À retenir

- Un graphique ggplot2 se construit avec `ggplot(données, aes(...))` puis des couches ajoutées avec `+` (le `+` finit la ligne).
- `aes()` relie des colonnes à des propriétés visuelles ; une valeur fixe se place hors de `aes()`.
- `geom_point()`, `geom_histogram()`, `geom_boxplot()`, `geom_col()`, `geom_bar()`, `geom_line()` répondent à des besoins différents.
- `labs()` et un thème (`theme_minimal()`) soignent la présentation ; `facet_wrap(~ variable)` découpe en panneaux.
- `ggsave()` enregistre le dernier graphique ou celui qu'on lui donne.

## Exercices

### Exercice 1 — Un nuage de points

Avec le jeu de données `mtcars`, tracez la puissance `hp` (axe x) et la consommation `mpg` (axe y) sous forme de nuage de points, en colorant les points selon le nombre de cylindres `cyl`. Quel piège évite-t-on avec `factor(cyl)` ?

```solution-r
library(ggplot2)

ggplot(mtcars, aes(x = hp, y = mpg, color = factor(cyl))) +
  geom_point(size = 2) +
  labs(x = "Puissance (hp)", y = "Consommation (mpg)", color = "Cylindres")
```

`cyl` est une colonne numérique (4, 6, 8) : sans `factor()`, ggplot2 appliquerait un dégradé continu de couleurs. `factor(cyl)` indique qu'il s'agit de trois catégories distinctes, avec une couleur différente chacune.

### Exercice 2 — Un histogramme

Tracez l'histogramme de la colonne `wt` de `mtcars` avec 10 classes, des barres bleues entourées de blanc et un titre.

```solution-r
library(ggplot2)

ggplot(mtcars, aes(x = wt)) +
  geom_histogram(bins = 10, fill = "steelblue", color = "white") +
  labs(title = "Poids des voitures", x = "Poids", y = "Effectif")
```

### Exercice 3 — Corriger le code

Ce code produit une erreur : trouvez pourquoi.

```r
library(ggplot2)

ggplot(mtcars, aes(x = wt, y = mpg))
  + geom_point()
```

```text
Error in `+.gg`:
! Cannot use `+` with a single argument
ℹ Did you accidentally put `+` on a new line?
```

Ce message vient d'une version récente de ggplot2 ; sa formulation peut varier selon la version installée.

```solution-text
Le signe + commence la deuxième ligne. R considère la première ligne comme une instruction complète
(un graphique vide) puis rencontre un + isolé, ce qui provoque une erreur.
Le + doit terminer la première ligne :
ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point()
```
"""

M5_L2 = r"""
## Décrire une série de nombres

Les **statistiques descriptives** résument un jeu de données par quelques nombres : où se situe le centre ? Les valeurs sont-elles proches ou dispersées ? Voici le temps de livraison (en minutes) de dix commandes d'une boutique en ligne :

```r
livraisons <- c(25, 32, 18, 40, 22, 35, 28, 90, 30, 26)
```

## Mesures de tendance centrale

```r
livraisons <- c(25, 32, 18, 40, 22, 35, 28, 90, 30, 26)
mean(livraisons)
median(livraisons)
```

```text
[1] 34.6
[1] 29
```

- La **moyenne** (`mean`) additionne les valeurs et divise par leur nombre ;
- la **médiane** (`median`) est la valeur qui partage les données ordonnées en deux moitiés égales.

Ici, la moyenne (34.6) est nettement supérieure à la médiane (29), à cause d'**une** livraison exceptionnellement longue (90 minutes). La moyenne est **sensible aux valeurs extrêmes**, la médiane y est **robuste** :

```r
livraisons <- c(25, 32, 18, 40, 22, 35, 28, 90, 30, 26)
sans_extreme <- livraisons[livraisons < 90]
mean(sans_extreme)
median(sans_extreme)
```

```text
[1] 28.44444
[1] 28
```

En retirant la valeur extrême, la moyenne chute de plus de 6 minutes, alors que la médiane ne bouge presque pas. Pour des données asymétriques (salaires, délais, prix de l'immobilier), la médiane décrit souvent mieux la situation « typique ».

> Ne supprimez jamais une valeur extrême sans raison : vérifiez d'abord si elle est une erreur de saisie ou un cas réel. Ici, c'est peut-être une vraie livraison problématique, qui mérite justement d'être étudiée.

## Mesures de dispersion

Deux séries peuvent avoir la même moyenne et pourtant être très différentes : il faut mesurer leur **dispersion**.

```r
livraisons <- c(25, 32, 18, 40, 22, 35, 28, 90, 30, 26)
min(livraisons)
max(livraisons)
range(livraisons)
var(livraisons)
sd(livraisons)
```

```text
[1] 18
[1] 90
[1] 18 90
[1] 418.9333
[1] 20.46786
```

- `range()` renvoie le minimum et le maximum ;
- la **variance** `var()` mesure l'écart quadratique moyen à la moyenne ;
- l'**écart-type** `sd()` (*standard deviation*) est la racine carrée de la variance : il s'exprime dans la même unité que les données (ici, des minutes). Les livraisons s'écartent typiquement d'une vingtaine de minutes autour de leur moyenne.

> `var()` et `sd()` divisent par **n − 1** (n étant le nombre d'observations) et non par n : c'est la formule adaptée à un **échantillon**. Si vous comparez avec une calculatrice ou un autre logiciel, vérifiez la formule qu'ils utilisent.

Le **coefficient de variation** compare la dispersion de séries d'unités différentes : `sd(x) / mean(x)`. Il vaut environ 0.59 ici, soit 59 % de la moyenne : une dispersion très forte.

## Quantiles et valeurs aberrantes

Les **quartiles** découpent les données ordonnées en quatre parts égales. `quantile()` calcule le quantile de votre choix :

```r
livraisons <- c(25, 32, 18, 40, 22, 35, 28, 90, 30, 26)
quantile(livraisons, 0.25)
quantile(livraisons, 0.75)
IQR(livraisons)
```

```text
  25% 
25.25 
  75% 
34.25 
[1] 9
```

Le premier quartile vaut 25.25 : un quart des livraisons durent moins de 25.25 minutes. L'**écart interquartile** `IQR()` est la différence entre le troisième et le premier quartile (34.25 − 25.25 = 9) : il décrit la dispersion de la moitié centrale des données, sans être influencé par les extrêmes.

Une règle courante, utilisée par les boîtes à moustaches, qualifie d'**atypique** toute valeur supérieure à Q3 + 1.5 × IQR (ou inférieure à Q1 − 1.5 × IQR) :

```r
livraisons <- c(25, 32, 18, 40, 22, 35, 28, 90, 30, 26)
q1 <- quantile(livraisons, 0.25)
q3 <- quantile(livraisons, 0.75)
limite <- q3 + 1.5 * IQR(livraisons)
livraisons[livraisons > limite]
```

```text
[1] 90
```

La limite vaut 34.25 + 13.5 = 47.75 minutes : seule la livraison de 90 minutes la dépasse. `summary(livraisons)` résume en une instruction le minimum, les quartiles, la médiane, la moyenne et le maximum ; l'affichage arrondit les valeurs à quelques chiffres significatifs.

## Variables qualitatives : effectifs et proportions

Pour du texte ou des catégories, on compte avec `table()` :

```r
paiements <- c("carte", "carte", "virement", "carte", "especes", "virement", "carte", "carte")
table(paiements)
```

```text
paiements
   carte  especes virement 
       5        1        2 
```

Cinq paiements sur huit se font par carte. `prop.table(table(paiements))` donne les proportions : 0.625 pour la carte, 0.125 pour les espèces et 0.25 pour le virement. Pour en faire un graphique, on passe le tableau à `barplot()` ou on utilise `geom_bar()` avec ggplot2.

## Relation entre deux variables : la corrélation

Huit étudiants ont noté leurs heures de révision et leur note à l'examen :

```r
heures <- c(2, 5, 1, 8, 4, 6, 3, 7)
note   <- c(8, 13, 9, 17, 12, 12, 10, 16)
cor(heures, note)
```

```text
[1] 0.9439219
```

Le **coefficient de corrélation de Pearson** `cor()` mesure la force d'une relation **linéaire** entre deux variables. Il est toujours compris entre **−1** et **+1** :

| Valeur | Interprétation |
|---|---|
| proche de +1 | quand x augmente, y augmente (relation linéaire positive forte) |
| proche de 0 | pas de relation linéaire |
| proche de −1 | quand x augmente, y diminue (relation linéaire négative forte) |

Avec 0.94, les étudiants qui révisent davantage ont en général de meilleures notes.

> **Corrélation n'est pas causalité.** Une forte corrélation montre que deux variables évoluent ensemble, pas que l'une cause l'autre. Les ventes de glaces et les coups de soleil sont corrélés : la cause commune est la chaleur. Regardez toujours le nuage de points avant de vous fier au seul coefficient.

## Une régression linéaire simple

La **régression linéaire** cherche la droite qui décrit le mieux `note` en fonction de `heures`. La fonction `lm()` (*linear model*) l'ajuste ; la formule `note ~ heures` se lit « note expliquée par heures » :

```r
note   <- c(8, 13, 9, 17, 12, 12, 10, 16)
heures <- c(2, 5, 1, 8, 4, 6, 3, 7)
revisions <- data.frame(heures = heures, note = note)
modele <- lm(note ~ heures, data = revisions)
round(coef(modele), 2)
```

```text
(Intercept)      heures 
       6.61        1.23 
```

La droite a pour équation **note ≈ 6.61 + 1.23 × heures** : à zéro heure de révision, la note prédite est d'environ 6.61, et chaque heure supplémentaire est associée à environ 1.23 point de plus. On prédit la note pour 5 heures de révision avec :

```r
note   <- c(8, 13, 9, 17, 12, 12, 10, 16)
heures <- c(2, 5, 1, 8, 4, 6, 3, 7)
revisions <- data.frame(heures = heures, note = note)
note   <- c(8, 13, 9, 17, 12, 12, 10, 16)
heures <- c(2, 5, 1, 8, 4, 6, 3, 7)
modele <- lm(note ~ heures, data = revisions)
heures <- c(2, 5, 1, 8, 4, 6, 3, 7)
round(predict(modele, data.frame(heures = 5)), 1)
```

Le résultat est environ 12.7 (6.61 + 1.23 × 5). Le coefficient de détermination R², obtenu par `summary(modele)$r.squared`, vaut ici environ 0.89 : la droite explique environ 89 % de la variation des notes. N'utilisez pas la droite pour prédire loin des valeurs observées : 30 heures de révision ne donneraient pas une note de 43 sur 20 !

## À retenir

- `mean()` et `median()` décrivent le centre ; la médiane est robuste aux valeurs extrêmes.
- `sd()`, `var()` et `IQR()` mesurent la dispersion ; `var()` et `sd()` divisent par n − 1.
- `quantile(x, p)` donne un quantile ; la règle Q3 + 1.5 × IQR repère les valeurs atypiques.
- `table()` compte les catégories ; `prop.table()` donne les proportions.
- `cor()` mesure une relation linéaire entre −1 et +1, sans prouver de causalité ; `lm()` ajuste une droite de régression.

## Exercices

### Exercice 1 — Résumer des notes

Avec `notes <- c(14.5, 9, 16, 11.5, 18, 7.5)`, calculez la moyenne, la médiane et l'écart-type.

```solution-r
notes <- c(14.5, 9, 16, 11.5, 18, 7.5)
mean(notes)
median(notes)
sd(notes)
```

```text
[1] 12.75
[1] 13
[1] 4.107919
```

### Exercice 2 — Moyenne ou médiane ?

Les salaires mensuels (en euros) d'une petite entreprise sont `c(1800, 2000, 2100, 2200, 2300, 9500)`. Calculez moyenne et médiane. Laquelle représente le mieux le salaire « typique » ?

```solution-r
salaires <- c(1800, 2000, 2100, 2200, 2300, 9500)
mean(salaires)
median(salaires)
```

```text
[1] 3316.667
[1] 2150
```

La médiane (2150) décrit mieux le salaire typique : la moyenne (3316.667) est tirée vers le haut par un seul salaire très élevé (9500), que presque personne ne perçoit.

### Exercice 3 — Interpréter une corrélation

On observe une corrélation de 0.85 entre le nombre de pompiers envoyés sur un incendie et les dégâts causés. Peut-on en conclure que les pompiers aggravent les dégâts ?

```solution-text
Non. Corrélation n'est pas causalité. Les deux variables dépendent d'une cause commune : la gravité de l'incendie.
Un gros incendie mobilise beaucoup de pompiers et cause de gros dégâts. Avec ce seul coefficient,
on ne peut pas conclure que l'un cause l'autre.
```
"""

_VENTES = r"""library(dplyr)

ventes <- data.frame(
  mois      = rep(c("jan", "fev", "mar"), each = 6),
  produit   = rep(c("Stylo", "Cahier", "Classeur", "Souris", "Clavier", "Casque"), times = 3),
  categorie = rep(rep(c("Papeterie", "Informatique"), each = 3), times = 3),
  quantite  = c(120, 80, 40, 15, 10, 6,
                100, 90, NA, 18, 8, 7,
                140, 110, 55, 22, 12, 9),
  prix      = rep(c(1.5, 3, 4, 20, 45, 35), times = 3)
)
"""

_PREPA = r"""ventes_ok <- ventes |>
  mutate(mois = factor(mois, levels = c("jan", "fev", "mar")),
         ca   = quantite * prix) |>
  filter(!is.na(quantite))
"""

M5_L3 = r"""
## Le projet

Vous êtes analyste pour la **Boutique Lumière**, une petite papeterie-informatique fictive. La gérante vous confie les ventes du premier trimestre et vous pose trois questions :

1. Quel est le chiffre d'affaires total, et comment évolue-t-il de mois en mois ?
2. Quelle catégorie (papeterie ou informatique) rapporte le plus ?
3. Quels sont les produits les plus rentables ?

Ce mini-projet mobilise tout ce que vous avez appris : vecteurs, data frames, valeurs manquantes, dplyr, ggplot2 et statistiques descriptives. Les données sont fictives. Dans votre propre travail, écrivez tout dans **un seul script** (`analyse_boutique.R`) que vous relancerez en entier à la fin. Ici, chaque bloc recrée les données au début pour pouvoir être exécuté seul.

## Étape 1 — Créer et inspecter les données

```r
""" + _VENTES + r"""
nrow(ventes)
sum(is.na(ventes$quantite))
head(ventes, 3)
```

```text
[1] 18
[1] 1
  mois  produit categorie quantite prix
1  jan    Stylo Papeterie      120  1.5
2  jan   Cahier Papeterie       80  3.0
3  jan Classeur Papeterie       40  4.0
```

Dans un vrai projet, les données viendraient d'un fichier (`read.csv()`), mais le principe est identique. Notez l'usage de `rep()` pour éviter de recopier les mêmes valeurs : `each = 6` répète chaque mois six fois, `times = 3` répète la liste des produits trois fois.

Le tableau compte 18 lignes (3 mois × 6 produits) et **une quantité manquante** : le classeur de février, dont le relevé est absent. Lancez aussi `str(ventes)` et `summary(ventes)` pour vérifier les types de colonnes.

## Étape 2 — Nettoyer et calculer le chiffre d'affaires

Le chiffre d'affaires d'une ligne est `quantite * prix`. On convertit aussi `mois` en **facteur** aux niveaux ordonnés, pour que les mois restent dans l'ordre du calendrier (sinon `group_by()` les trierait par ordre alphabétique : fev, jan, mar). Enfin, on retire la ligne incomplète :

```r
""" + _VENTES + "\n" + _PREPA + r"""
nrow(ventes_ok)
sum(ventes_ok$ca)
```

```text
[1] 17
[1] 4980
```

Le calcul de `ca` donne `NA` pour la ligne manquante ; `filter(!is.na(quantite))` la retire. Il reste 17 lignes, pour un chiffre d'affaires total de **4980 euros**. Cette décision doit être consignée dans le rapport : le total est en réalité sous-estimé de la vente inconnue.

## Étape 3 — Répondre aux questions avec dplyr

```r
""" + _VENTES + "\n" + _PREPA + r"""
# Question 1 : évolution mensuelle
ventes_ok |>
  group_by(mois) |>
  summarise(ca = sum(ca))

# Question 2 : chiffre d'affaires par catégorie
ventes_ok |>
  group_by(categorie) |>
  summarise(ca = sum(ca), nb_lignes = n())

# Question 3 : classement des produits
ventes_ok |>
  group_by(produit, categorie) |>
  summarise(ca = sum(ca), .groups = "drop") |>
  arrange(desc(ca))
```

R affiche trois tibbles, dont voici le contenu :

| mois | ca |
|---|---|
| jan | 1540 |
| fev | 1385 |
| mar | 2055 |

| categorie | ca | nb_lignes |
|---|---|---|
| Informatique | 3220 | 9 |
| Papeterie | 1760 | 8 |

| produit | categorie | ca |
|---|---|---|
| Clavier | Informatique | 1350 |
| Souris | Informatique | 1100 |
| Cahier | Papeterie | 840 |
| Casque | Informatique | 770 |
| Stylo | Papeterie | 540 |
| Classeur | Papeterie | 380 |

Vérifiez que la somme de chaque tableau redonne 4980 euros : c'est un excellent contrôle de cohérence. La part de l'informatique, `3220 / 4980`, vaut environ 0.647, soit environ 65 % du chiffre d'affaires.

## Étape 4 — Visualiser

Deux graphiques répondent aux questions 1 et 3 ; un troisième montre la dispersion des ventes.

```r
library(ggplot2)
""" + _VENTES + "\n" + _PREPA + r"""
par_mois_cat <- ventes_ok |>
  group_by(mois, categorie) |>
  summarise(ca = sum(ca), .groups = "drop")

par_produit <- ventes_ok |>
  group_by(produit, categorie) |>
  summarise(ca = sum(ca), .groups = "drop")

g1 <- ggplot(par_mois_cat, aes(x = mois, y = ca, color = categorie, group = categorie)) +
  geom_line(linewidth = 1) +
  geom_point(size = 2) +
  labs(title = "Chiffre d'affaires mensuel par catégorie",
       x = "Mois", y = "Chiffre d'affaires (euros)", color = "Catégorie") +
  theme_minimal()

g2 <- ggplot(par_produit, aes(x = reorder(produit, ca), y = ca, fill = categorie)) +
  geom_col() +
  coord_flip() +
  labs(title = "Chiffre d'affaires par produit",
       x = NULL, y = "Chiffre d'affaires (euros)", fill = "Catégorie") +
  theme_minimal()

g3 <- ggplot(ventes_ok, aes(x = categorie, y = ca)) +
  geom_boxplot() +
  labs(title = "Chiffre d'affaires par ligne de vente", x = NULL, y = "Euros") +
  theme_minimal()

ggsave("evolution_mensuelle.png", g1, width = 7, height = 4)
ggsave("ca_par_produit.png", g2, width = 7, height = 4)
ggsave("dispersion.png", g3, width = 7, height = 4)
```

À quoi vous attendre :

- **g1** montre deux lignes : l'informatique est constamment au-dessus de la papeterie, et les deux progressent en mars. La papeterie baisse en février, mais ce creux est trompeur : il correspond en partie à la ligne manquante (le classeur) ;
- **g2** présente six barres horizontales, du Classeur au Clavier, colorées par catégorie : trois des quatre premiers produits sont informatiques ;
- **g3** compare les lignes de vente : celles de l'informatique ont des montants plus élevés et plus dispersés.

> `linewidth` remplace l'ancien argument `size` pour l'épaisseur des lignes depuis ggplot2 3.4. Avec une version plus ancienne, utilisez `size`.

## Étape 5 — Statistiques descriptives

```r
""" + _VENTES + "\n" + _PREPA + r"""
mean(ventes_ok$ca)
median(ventes_ok$ca)
sd(ventes_ok$ca)
cor(ventes_ok$quantite, ventes_ok$prix)
```

```text
[1] 292.9412
[1] 270
[1] 110.0576
[1] -0.8323089
```

Une ligne de vente rapporte en moyenne environ 293 euros, avec une médiane de 270 euros : la moyenne est un peu tirée vers le haut par les grosses lignes (le clavier, la souris). La corrélation entre quantité et prix est fortement négative (environ −0.83) : les articles chers (informatique) se vendent en plus petites quantités que les articles bon marché.

## Étape 6 — Rédiger les conclusions

Une analyse se termine par une synthèse, avec ses limites :

1. **Total** : 4980 euros de chiffre d'affaires sur le trimestre pour les 17 lignes renseignées, avec un pic en mars (2055 euros) et un creux en février (1385 euros).
2. **Catégories** : l'informatique pèse environ 65 % du chiffre d'affaires, la papeterie environ 35 %.
3. **Produits** : le clavier (1350 euros) et la souris (1100 euros) arrivent en tête ; le classeur est dernier (380 euros).
4. **Limites** : une quantité manquante (classeur de février) rend le total et le creux de février sous-estimés ; trois mois ne suffisent pas pour parler de tendance ou de saisonnalité ; il s'agit de **ventes**, pas de bénéfices (les coûts d'achat ne sont pas connus).

Cette dernière étape est la plus importante : un chiffre sans contexte ni limites peut induire en erreur.

## À retenir

- Une analyse suit toujours la même démarche : importer, inspecter, nettoyer, transformer, résumer, visualiser, conclure.
- Documentez chaque décision de nettoyage (ici, la ligne manquante retirée).
- Contrôlez vos calculs par recoupement (la somme de chaque résumé doit redonner le total).
- Donnez un ordre explicite aux catégories qui ont un ordre naturel (les mois).
- Présentez des conclusions chiffrées **et** leurs limites.

## Pour aller plus loin

### Défi 1 — Part de chaque mois

Calculez la part (en pourcentage, arrondie à une décimale) de chaque mois dans le chiffre d'affaires total.

```solution-r
""" + _VENTES + "\n" + _PREPA + r"""
ventes_ok |>
  group_by(mois) |>
  summarise(ca = sum(ca)) |>
  mutate(part = round(ca / sum(ca) * 100, 1))
```

Le résultat donne 30.9 % pour janvier, 27.8 % pour février et 41.3 % pour mars (1540, 1385 et 2055 euros sur 4980).

### Défi 2 — Compléter la valeur manquante

La gérante retrouve la quantité manquante : 50 classeurs vendus en février. Corrigez les données, recalculez le total et indiquez ce qui change.

```solution-r
""" + _VENTES + r"""
ventes$quantite[ventes$mois == "fev" & ventes$produit == "Classeur"] <- 50
ventes <- ventes |> mutate(ca = quantite * prix)
sum(ventes$ca)
```

```text
[1] 5180
```

Le classeur de février rapporte 50 × 4 = 200 euros : le total passe de 4980 à 5180 euros, et le chiffre d'affaires de février de 1385 à 1585 euros.

### Défi 3 — Rapport reproductible

Quel type de document permet de rassembler texte, code et graphiques dans un seul rapport mis à jour automatiquement ?

```solution-text
Un document R Markdown (fichier .Rmd) ou Quarto (fichier .qmd) : le texte explicatif et les blocs de code R sont
mélangés, et RStudio produit un rapport HTML, PDF ou Word dont les chiffres et graphiques sont recalculés à chaque génération.
```
"""

QUIZ_M3 = [
    ("single", "Quelle fonction crée un tableau de données dans R ?", None,
     ["table()", "vector()", "data.frame()", "matrix.data()"], [2],
     "data.frame() assemble des colonnes de même longueur en un tableau. table() sert à compter des effectifs."),
    ("single", "Comment extraire la colonne note d'un data frame nommé df ?", None,
     ["df(note)", "df.note", "df$note", "note$df"], [2],
     "Le symbole $ extrait une colonne par son nom, sous forme de vecteur."),
    ("single", "Que signifie df[2, ] ?", None,
     ["La deuxième colonne de df", "La deuxième ligne de df, toutes colonnes", "La valeur 2", "Une erreur de syntaxe"], [1],
     "Dans df[lignes, colonnes], le premier indice désigne les lignes. Un indice vide signifie « tous »."),
    ("single", "Qu'affiche ce code ?", "df <- data.frame(x = c(5, 8, 12), y = c(\"a\", \"b\", \"c\"))\ndf$x[df$y == \"b\"]",
     ["[1] 5", "[1] 8", "[1] 12", "[1] \"b\""], [1],
     "df$y == \"b\" vaut TRUE seulement à la deuxième position : on garde donc la deuxième valeur de x, soit 8."),
    ("multiple", "Quelles instructions permettent d'ajouter une colonne total à un data frame df ayant les colonnes a et b ?", None,
     ["df$total <- df$a + df$b", "df[[\"total\"]] <- df$a + df$b", "df(total) <- df$a + df$b", "total$df <- df$a + df$b"], [0, 1],
     "Les deux premières syntaxes créent une colonne par affectation. Les deux autres n'ont pas de sens en R."),
    ("single", "Que renvoie order(c(30, 10, 20)) ?", None,
     ["[1] 10 20 30", "[1] 1 2 3", "[1] 2 3 1", "[1] 3 1 2"], [2],
     "order() renvoie les positions qui trient le vecteur : 10 est en position 2, 20 en position 3, 30 en position 1."),
    ("single", "Un fichier CSV français utilise le point-virgule comme séparateur et la virgule comme décimale. Quelle fonction le lit directement ?", None,
     ["read.csv()", "read.csv2()", "write.csv2()", "load.csv()"], [1],
     "read.csv2() est configurée pour le séparateur point-virgule et la décimale virgule."),
    ("single", "Que fait head(df, 3) ?", None,
     ["Affiche les 3 dernières lignes", "Affiche les 3 premières lignes", "Supprime 3 lignes", "Affiche 3 colonnes au hasard"], [1],
     "head() affiche les premières lignes (6 par défaut) ; tail() affiche les dernières."),
    ("true_false", "Par défaut, write.csv() ajoute une colonne contenant les numéros de ligne.", None,
     ["Vrai", "Faux"], [0],
     "Par défaut row.names = TRUE : il faut écrire row.names = FALSE pour éviter cette colonne supplémentaire."),
    ("single", "Pourquoi vaut-il mieux utiliser un chemin relatif comme \"donnees/ventes.csv\" qu'un chemin absolu ?", None,
     ["Il est plus rapide à lire", "Il fonctionne sur d'autres ordinateurs, dans le dossier du projet", "Il évite d'utiliser read.csv()", "Il corrige automatiquement l'encodage"], [1],
     "Un chemin relatif dépend du dossier du projet et non d'un ordinateur particulier, donc le script reste portable."),
]

QUIZ_M4 = [
    ("single", "Quel verbe dplyr garde seulement certaines lignes selon une condition ?", None,
     ["select()", "filter()", "mutate()", "arrange()"], [1],
     "filter() garde les lignes qui vérifient la condition ; select() choisit des colonnes."),
    ("single", "Que fait le pipe |> ?", None,
     ["Il compare deux valeurs", "Il transmet le résultat de gauche comme premier argument de la fonction de droite", "Il crée une colonne", "Il supprime les doublons"], [1],
     "Le pipe enchaîne les opérations : x |> f(y) équivaut à f(x, y)."),
    ("single", "Que renvoie ce code, si commandes contient 8 lignes dont 4 ont un montant supérieur à 100 ?", "commandes |> filter(montant > 100) |> nrow()",
     ["8", "100", "4", "Une erreur"], [2],
     "filter() garde les 4 lignes dont le montant dépasse 100 et nrow() compte les lignes restantes."),
    ("single", "Comment trier un tableau du montant le plus grand au plus petit ?", None,
     ["arrange(montant)", "arrange(desc(montant))", "filter(desc(montant))", "sort(montant)"], [1],
     "arrange() trie, croissant par défaut ; desc() inverse l'ordre."),
    ("multiple", "Quels verbes peuvent réduire le nombre de lignes d'un tableau ?", None,
     ["filter()", "summarise()", "select()", "mutate()"], [0, 1],
     "filter() supprime des lignes et summarise() résume le tableau en moins de lignes. select() et mutate() ne changent que les colonnes."),
    ("single", "Que produit group_by(categorie) |> summarise(total = sum(montant)) ?", None,
     ["Une seule ligne avec le total général", "Une ligne par catégorie avec le total des montants", "Le même tableau trié", "Une erreur : il manque filter()"], [1],
     "group_by() découpe les données par modalité ; summarise() calcule alors le résumé pour chaque groupe."),
    ("single", "Que se passe-t-il pour une ligne du tableau de gauche sans correspondance dans left_join(x, y) ?", None,
     ["Elle est supprimée", "Elle est conservée, avec NA dans les colonnes issues de y", "Une erreur est levée", "Elle est dupliquée"], [1],
     "left_join() conserve toutes les lignes de x ; les colonnes de y valent NA quand il n'y a pas de correspondance."),
    ("true_false", "anti_join(x, y, by = \"cle\") renvoie les lignes de x qui n'ont pas de correspondance dans y.", None,
     ["Vrai", "Faux"], [0],
     "C'est précisément le rôle de anti_join() : repérer les lignes de x absentes de y."),
    ("single", "Dans quel cas utilise-t-on pivot_longer() ?", None,
     ["Pour trier un tableau", "Pour passer d'une colonne par mesure à des colonnes « variable » et « valeur »", "Pour joindre deux tableaux", "Pour supprimer les NA"], [1],
     "pivot_longer() convertit un tableau large en format long, avec une ligne par observation."),
    ("single", "Quelle instruction compte le nombre de commandes par catégorie, de la plus fréquente à la moins fréquente ?", None,
     ["count(commandes, categorie, sort = TRUE)", "summarise(commandes, categorie)", "n(commandes$categorie)", "table(categorie, desc)"], [0],
     "count() compte les lignes par modalité ; sort = TRUE trie par effectif décroissant."),
]

QUIZ_M5 = [
    ("single", "Comment ajoute-t-on une couche à un graphique ggplot2 ?", None,
     ["Avec le signe |>", "Avec le signe +", "Avec la fonction add()", "Avec le signe &"], [1],
     "Les couches de ggplot2 s'assemblent avec +, placé en fin de ligne."),
    ("single", "Quelle géométrie trace un histogramme ?", None,
     ["geom_point()", "geom_col()", "geom_histogram()", "geom_line()"], [2],
     "geom_histogram() regroupe une variable numérique en classes et trace des barres d'effectifs."),
    ("single", "Où place-t-on color = Species pour colorer les points selon l'espèce ?", None,
     ["Dans aes()", "Après le dernier +", "Dans labs()", "Dans theme_minimal()"], [0],
     "Une propriété liée à une colonne s'écrit dans aes() ; une valeur fixe (color = \"blue\") s'écrit en dehors."),
    ("multiple", "Quelles affirmations sur ggplot2 sont exactes ?", None,
     ["aes() relie des colonnes à des propriétés visuelles.", "facet_wrap() découpe un graphique en panneaux.", "Le + doit terminer une ligne, pas en commencer une.", "ggplot2 fait partie de R de base et ne s'installe pas."], [0, 1, 2],
     "ggplot2 est un package à installer puis à charger avec library(ggplot2). Les trois autres affirmations sont exactes."),
    ("single", "Que vaut median(c(3, 9, 4, 100, 5)) ?", None,
     ["4", "5", "24.2", "100"], [1],
     "Une fois triées (3, 4, 5, 9, 100), la valeur centrale est 5. La moyenne, 24.2, est tirée par la valeur 100."),
    ("single", "Quelle mesure est la plus sensible aux valeurs extrêmes ?", None,
     ["La médiane", "Le premier quartile", "La moyenne", "L'écart interquartile"], [2],
     "La moyenne prend en compte la valeur exacte de chaque observation, donc un extrême la déplace fortement."),
    ("single", "Par quel nombre sd() divise-t-elle la somme des carrés des écarts avant la racine carrée ?", None,
     ["n", "n - 1", "2", "n + 1"], [1],
     "sd() et var() utilisent la formule d'échantillon, avec n - 1 au dénominateur."),
    ("single", "Que signifie une corrélation cor(x, y) proche de -1 ?", None,
     ["Les variables sont indépendantes", "Une relation linéaire négative forte : quand x augmente, y diminue", "Une relation linéaire positive forte", "Une erreur de calcul"], [1],
     "Le coefficient va de -1 à +1 ; près de -1, y diminue presque linéairement quand x augmente."),
    ("true_false", "Une forte corrélation entre deux variables prouve que l'une cause l'autre.", None,
     ["Vrai", "Faux"], [1],
     "Corrélation n'est pas causalité : une cause commune ou le hasard peuvent expliquer la relation."),
    ("single", "Dans lm(note ~ heures, data = revisions), que représente note ?", None,
     ["La variable expliquée (à prédire)", "La variable explicative", "Le nom du modèle", "Le jeu de données"], [0],
     "Dans une formule, la variable à gauche du ~ est expliquée par celle(s) de droite."),
]
