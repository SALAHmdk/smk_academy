"""Contenu de la formation « R pour débutants » (SMK Academy).

Blocs ```r pour le code, ```text pour la sortie de la console R, ```solution-r pour les corrections.
R n'étant pas disponible dans l'environnement de rédaction, les exemples n'ont pas été exécutés :
une sortie ```text n'est donnée que lorsque son format est certain ; sinon le résultat est décrit en prose.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("r_debutant_m3_m5", _Path(__file__).with_name("r_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "r-debutant",
    "title": "R pour débutants",
    "subtitle": "Analyser et visualiser des données.",
    "description": (
        "R est un langage libre et gratuit conçu pour l'analyse de données et les statistiques. Cette formation "
        "part de zéro : prise en main de RStudio, calculs, vecteurs et data frames, puis manipulation de tableaux "
        "avec dplyr et création de graphiques avec ggplot2. Elle se termine par des statistiques descriptives et "
        "un mini-projet d'analyse complet ; chaque module propose des exercices corrigés et un quiz noté sur 20."
    ),
    "category": "Programmation",
    "category_slug": "programmation",
    "topic": "R",
    "cover_label": "R",
    "level": "debutant",
    "duration_minutes": 600,
    "objectives": [
        "Manipuler vecteurs et data frames",
        "Produire des graphiques",
        "Réaliser des analyses statistiques simples",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": False,
    "position": 20,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas avec R
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que R ?

**R** est un langage de programmation spécialisé dans l'**analyse de données** et les **statistiques**. Il est utilisé par des chercheurs, des analystes, des data scientists, des épidémiologistes ou des économistes pour :

- importer et nettoyer des données (fichiers CSV, Excel, bases de données) ;
- calculer des statistiques (moyennes, écarts-types, tests, modèles) ;
- produire des **graphiques** de qualité publication ;
- rédiger des rapports reproductibles qui mêlent texte, code et résultats.

R est **libre et gratuit**. Sa grande force est son écosystème de **packages** (*paquets*, des extensions écrites par la communauté), distribués par le **CRAN** (*Comprehensive R Archive Network*), le dépôt officiel. Vous en utiliserez deux très connus dans cette formation : **dplyr** pour manipuler des tableaux et **ggplot2** pour les graphiques.

> R et Python sont souvent comparés. Les deux conviennent à l'analyse de données ; R est particulièrement apprécié pour les statistiques et les graphiques, avec une syntaxe pensée pour travailler sur des colonnes de données.

## Installer R et RStudio

Il faut installer **deux logiciels**, dans cet ordre :

1. **R**, le langage lui-même, téléchargeable gratuitement sur le site du CRAN (`cran.r-project.org`), pour Windows, macOS et Linux ;
2. **RStudio Desktop**, un **IDE** (*environnement de développement intégré*) gratuit édité par la société Posit, qui rend le travail avec R beaucoup plus confortable.

R peut fonctionner seul, mais RStudio regroupe dans une même fenêtre tout ce dont vous avez besoin. Si vous ne pouvez rien installer, des services en ligne permettent d'utiliser R dans le navigateur (par exemple Posit Cloud) ; leurs offres et leur interface peuvent évoluer.

## Les quatre panneaux de RStudio

| Panneau | Position habituelle | Rôle |
|---|---|---|
| **Éditeur** (*Source*) | en haut à gauche | écrire et enregistrer vos scripts `.R` |
| **Console** | en bas à gauche | exécuter des instructions et voir les résultats |
| **Environnement** (*Environment*) | en haut à droite | liste des objets créés (variables, tableaux) |
| **Fichiers / Graphiques / Aide** | en bas à droite | explorer les fichiers, afficher les graphiques et la documentation |

La disposition peut être modifiée dans les options ; les noms des menus peuvent varier légèrement selon la version.

## Votre premier calcul dans la console

Cliquez dans la console, après le symbole `>` (l'**invite**, *prompt*), tapez une instruction puis appuyez sur Entrée :

```r
2 + 3
```

```text
[1] 5
```

Le `[1]` n'est pas une erreur : R indique que la ligne commence par le **premier élément** du résultat. En R, même un nombre seul est un **vecteur** de longueur 1 (vous découvrirez les vecteurs au module 2). Quand un résultat contient beaucoup de valeurs et s'étale sur plusieurs lignes, chaque ligne commence par la position de son premier élément, par exemple `[18]`.

Si vous appuyez sur Entrée alors que l'instruction est incomplète (une parenthèse non fermée, par exemple), l'invite devient `+` : R attend la suite. Terminez l'instruction ou appuyez sur Échap pour l'annuler.

## Écrire un script

La console convient pour des essais rapides, mais votre travail doit être conservé dans un **script** : un fichier texte d'extension `.R` (menu *File > New File > R Script*).

```r
# Mon premier script R
# Les lignes qui commencent par # sont des commentaires : R les ignore.

print("Bonjour, SMK Academy !")
10 * 4   # un calcul suivi d'un commentaire
```

```text
[1] "Bonjour, SMK Academy !"
[1] 40
```

Pour exécuter le script depuis l'éditeur :

- **Ctrl + Entrée** (Cmd + Entrée sur macOS) exécute la ligne où se trouve le curseur, ou la sélection ;
- le bouton **Source** exécute tout le fichier.

`print()` affiche une valeur. Les guillemets autour du texte montrent qu'il s'agit d'une **chaîne de caractères**. La fonction `cat()` affiche le texte brut, sans guillemets ni `[1]` :

```r
cat("Bonjour, SMK Academy !\n")
```

```text
Bonjour, SMK Academy !
```

Le `\n` représente un retour à la ligne.

> Prenez l'habitude d'écrire tout votre code dans un script commenté et enregistré. Vous pourrez le relancer demain, le corriger et le partager : c'est la base d'une analyse **reproductible**.

## Obtenir de l'aide

Chaque fonction de R possède une page de documentation, affichée dans le panneau *Help* :

```r
?mean          # aide de la fonction mean
help(round)    # même chose, écrit autrement
??regression   # recherche le mot dans toute la documentation installée
```

Une page d'aide comprend une description, la liste des **arguments**, la valeur renvoyée et, tout en bas, des **exemples** que vous pouvez copier dans la console : c'est souvent la partie la plus utile.

## Lire un message d'erreur

```r
prnt("test")
```

```text
Error in prnt("test") : could not find function "prnt"
```

R répond par un message qui commence par `Error` : il ne trouve pas la fonction `prnt` (*could not find function*). Si R est configuré en français, le message est traduit (« impossible de trouver la fonction »). Lisez toujours le message en entier : ici, il s'agit simplement d'une faute de frappe dans `print`.

R distingue aussi les **avertissements** (*Warning message*) : le code a été exécuté, mais R signale un résultat suspect qu'il faut vérifier.

## À retenir

- R est un langage libre dédié aux données et aux statistiques ; ses packages viennent du CRAN.
- On installe d'abord R, puis RStudio, qui offre éditeur, console, environnement et aide.
- `[1]` indique la position du premier élément affiché sur la ligne.
- Travaillez dans un script `.R` commenté (`#`) ; Ctrl + Entrée exécute la ligne courante.
- `?nom_de_fonction` ouvre l'aide ; un message `Error` arrête l'exécution, un `Warning` la signale seulement.

## Exercices

### Exercice 1 — Premier script

Créez un script qui affiche votre prénom avec `print()`, puis le résultat de `125 / 5`. Qu'obtenez-vous dans la console ?

```solution-r
print("Amina")
125 / 5
```

```text
[1] "Amina"
[1] 25
```

### Exercice 2 — L'invite « + »

Vous tapez `print("Bonjour"` dans la console et appuyez sur Entrée. La console affiche `+` et rien ne se passe. Que s'est-il passé et comment réagir ?

```solution-text
La parenthèse de print( n'est pas fermée : l'instruction est incomplète et R attend la suite (invite « + »).
Tapez la parenthèse manquante « ) » puis Entrée, ou appuyez sur Échap pour annuler et retaper l'instruction.
```

### Exercice 3 — Trouver de l'aide

Quelle instruction ouvre la documentation de la fonction `sqrt` ? Dans quelle partie de la page trouvez-vous du code prêt à essayer ?

```solution-text
?sqrt (ou help(sqrt)) ouvre la page d'aide dans le panneau Help.
La section « Examples », en bas de la page, contient du code que l'on peut copier dans la console.
```
"""

M1_L2 = r"""
## R comme calculatrice

R connaît tous les opérateurs arithmétiques usuels :

```r
7 + 2
7 - 2
7 * 2
7 / 2
7 ^ 2
7 %/% 2
7 %% 2
```

```text
[1] 9
[1] 5
[1] 14
[1] 3.5
[1] 49
[1] 3
[1] 1
```

| Opérateur | Signification | Exemple |
|---|---|---|
| `+`, `-`, `*`, `/` | addition, soustraction, multiplication, division | `7 / 2` donne 3.5 |
| `^` | puissance | `7 ^ 2` donne 49 |
| `%/%` | division entière | `7 %/% 2` donne 3 |
| `%%` | reste de la division (*modulo*) | `7 %% 2` donne 1 |

Les priorités sont celles des mathématiques : la puissance d'abord, puis la multiplication et la division, puis l'addition et la soustraction. Les parenthèses forcent l'ordre :

```r
2 + 3 * 4
(2 + 3) * 4
```

```text
[1] 14
[1] 20
```

> En R, le séparateur décimal est le **point** : on écrit `3.5`, jamais `3,5`. La virgule sépare les arguments d'une fonction.

## Quelques fonctions mathématiques

```r
sqrt(16)             # racine carrée
abs(-5)              # valeur absolue
round(3.14159, 2)    # arrondi à 2 décimales
log10(1000)          # logarithme décimal
```

```text
[1] 4
[1] 5
[1] 3.14
[1] 3
```

Par défaut, R affiche au plus **7 chiffres significatifs** : `10 / 3` s'affiche `3.333333`, même si la valeur stockée est plus précise.

## Stocker une valeur : les variables

Une **variable** (R parle plutôt d'**objet**) est un nom associé à une valeur. On l'affecte avec la flèche `<-` :

```r
prix <- 20
quantite <- 3
total <- prix * quantite
total
```

```text
[1] 60
```

- L'affectation `prix <- 20` n'affiche rien ; pour voir la valeur, on tape le nom de l'objet.
- Les objets créés apparaissent dans le panneau **Environnement** de RStudio.
- Le raccourci **Alt + -** (Option + - sur macOS) insère la flèche ` <- ` dans RStudio.

Le signe `=` fonctionne aussi pour affecter une valeur, mais la convention majoritaire en R est d'utiliser `<-` et de réserver `=` aux arguments des fonctions. Nous suivrons cette convention.

Réaffecter un objet remplace son ancienne valeur :

```r
score <- 10
score <- score + 5
score
```

```text
[1] 15
```

## Nommer ses objets

- Un nom contient des lettres, des chiffres, des points `.` et des tirets bas `_`, et commence par une lettre ;
- R **distingue les majuscules et les minuscules** : `Total` et `total` sont deux objets différents ;
- choisissez des noms **explicites**, en minuscules, avec des tirets bas (style *snake_case*) : `prix_ttc`, `nb_clients` ;
- évitez les noms de fonctions existantes (`c`, `mean`, `data`…) et les mots réservés (`if`, `for`, `TRUE`…).

## Les types de base

| Type (`class`) | Exemples | Rôle |
|---|---|---|
| `numeric` | `42`, `3.5`, `-7` | nombres décimaux (le cas par défaut) |
| `integer` | `42L` | nombres entiers (suffixe `L`) |
| `character` | `"Lyon"`, `'R'` | texte, entre guillemets |
| `logical` | `TRUE`, `FALSE` | vrai ou faux |

La fonction `class()` indique le type d'un objet :

```r
class(42)
class(42L)
class("bonjour")
class(TRUE)
```

```text
[1] "numeric"
[1] "integer"
[1] "character"
[1] "logical"
```

Attention : `42` (un nombre) et `"42"` (un texte) sont différents. On convertit avec les fonctions `as.numeric()`, `as.character()`, `as.integer()` :

```r
as.numeric("12.5") + 1
as.character(2024)
```

```text
[1] 13.5
[1] "2024"
```

Si la conversion est impossible, par exemple `as.numeric("abc")`, R renvoie `NA` (valeur manquante, voir module 2) accompagné d'un avertissement signalant que des `NA` ont été introduits.

## Comparaisons et valeurs logiques

```r
5 > 3
5 == 3
5 != 3
"pomme" == "Pomme"
```

```text
[1] TRUE
[1] FALSE
[1] TRUE
[1] FALSE
```

- `==` **compare** (deux signes égal), `!=` signifie « différent de » ; `<`, `<=`, `>`, `>=` comme en mathématiques ;
- `&` (ET), `|` (OU) et `!` (NON) combinent des conditions : `5 > 3 & 2 > 4` vaut `FALSE`.

> Piège classique : les nombres décimaux sont stockés de façon approchée. `0.1 + 0.2 == 0.3` vaut `FALSE` ! Pour comparer deux décimaux, utilisez `isTRUE(all.equal(0.1 + 0.2, 0.3))`, qui vaut `TRUE`.

## Un peu de texte

```r
prenom <- "Emma"
paste("Bonjour", prenom)
paste0("R", "Studio")
nchar("analyse")
toupper("smk")
```

```text
[1] "Bonjour Emma"
[1] "RStudio"
[1] 7
[1] "SMK"
```

`paste()` assemble des textes en les séparant par un espace ; `paste0()` les colle sans séparateur ; `nchar()` compte les caractères ; `toupper()` et `tolower()` changent la casse.

## À retenir

- Opérateurs : `+ - * / ^`, `%/%` (division entière), `%%` (reste) ; le décimal s'écrit avec un point.
- On affecte avec `<-` ; taper le nom d'un objet affiche sa valeur.
- Types de base : `numeric`, `integer`, `character`, `logical` ; `class()` donne le type.
- `==` compare, `<-` affecte ; `&`, `|`, `!` combinent des conditions.
- `paste()` et `paste0()` assemblent du texte.

## Exercices

### Exercice 1 — Prix TTC

Créez un objet `prix_ht` valant 50 et un objet `tva` valant 0.2, puis calculez et affichez le prix TTC.

```solution-r
prix_ht <- 50
tva <- 0.2
prix_ttc <- prix_ht * (1 + tva)
prix_ttc
```

```text
[1] 60
```

### Exercice 2 — Indice de masse corporelle

L'IMC se calcule par `poids / taille^2` (poids en kg, taille en m). Calculez-le pour 70 kg et 1,75 m, puis arrondissez-le à une décimale.

```solution-r
poids <- 70
taille <- 1.75
imc <- poids / taille^2
imc
round(imc, 1)
```

```text
[1] 22.85714
[1] 22.9
```

### Exercice 3 — Prédisez le type

Quel est le résultat de `class("3.5")`, de `class(3.5)` et de `class(3.5 > 2)` ?

```solution-text
class("3.5") donne "character" : les guillemets en font un texte.
class(3.5) donne "numeric" : c'est un nombre décimal.
class(3.5 > 2) donne "logical" : une comparaison renvoie TRUE ou FALSE.
```
"""

M1_L3 = r"""
## Appeler une fonction

Une **fonction** est une instruction nommée qui reçoit des **arguments** entre parenthèses et renvoie un résultat. Vous en avez déjà utilisé : `sqrt()`, `round()`, `paste()`, `class()`.

Les arguments peuvent être donnés **par position** ou **par nom** :

```r
round(3.14159, 2)
round(x = 3.14159, digits = 2)
round(digits = 2, x = 3.14159)
```

```text
[1] 3.14
[1] 3.14
[1] 3.14
```

Les trois appels sont équivalents. Nommer les arguments rend le code plus lisible, surtout quand une fonction en accepte beaucoup. La page d'aide (`?round`) donne la liste des arguments et leur ordre.

## Les valeurs par défaut

Beaucoup d'arguments ont une **valeur par défaut**, utilisée si vous ne les précisez pas. Par exemple, `round()` arrondit à l'unité si l'on ne donne pas `digits` :

```r
round(3.7)
round(3.14159, digits = 3)
```

```text
[1] 4
[1] 3.142
```

La fonction `seq()` produit une suite de nombres ; son argument `by` fixe le pas :

```r
seq(1, 10, by = 3)
```

```text
[1]  1  4  7 10
```

Remarquez les espaces devant `1` et `4` : R **aligne** les nombres d'un même résultat sur la largeur du plus long.

## Écrire ses propres fonctions

Quand vous répétez plusieurs fois le même calcul, créez une fonction avec le mot-clé `function` :

```r
carre <- function(x) {
  x^2
}

carre(4)
carre(1.5)
```

```text
[1] 16
[1] 2.25
```

- `carre` est le nom de la fonction (c'est un objet comme un autre) ;
- `x` est son **paramètre** ;
- le **corps**, entre accolades, est exécuté à chaque appel ;
- la fonction **renvoie la valeur de la dernière expression** évaluée. On peut aussi écrire `return(x^2)` explicitement.

Une fonction peut avoir plusieurs paramètres, dont certains avec une valeur par défaut :

```r
prix_ttc <- function(prix_ht, taux = 0.2) {
  prix_ht * (1 + taux)
}

prix_ttc(100)
prix_ttc(100, taux = 0.055)
```

```text
[1] 120
[1] 105.5
```

> Une fonction qui **renvoie** une valeur (au lieu de seulement l'afficher avec `print()`) peut être réutilisée dans d'autres calculs : `prix_ttc(100) * 3` donne 360.

Les objets créés **à l'intérieur** d'une fonction n'existent que pendant son exécution : ils n'apparaissent pas dans l'environnement global.

## Les packages

R de base contient déjà des centaines de fonctions. Les **packages** en ajoutent d'autres. Leur utilisation se fait en deux temps :

| Étape | Instruction | Fréquence |
|---|---|---|
| Installer (télécharger depuis le CRAN) | `install.packages("dplyr")` | **une seule fois** par ordinateur |
| Charger dans la session | `library(dplyr)` | **à chaque** nouvelle session R |

```r
# install.packages("ggplot2")   # à faire une fois (nécessite Internet) : retirez le # pour l'exécuter
library(ggplot2)                # en haut de chaque script qui l'utilise
```

Dans un script, on laisse souvent la ligne d'installation **en commentaire** (précédée de `#`) : elle rappelle le package nécessaire sans être relancée à chaque exécution. Notez les guillemets dans `install.packages("ggplot2")` et leur absence, habituelle, dans `library(ggplot2)`.

Le **tidyverse** est une collection cohérente de packages pour l'analyse de données (dont dplyr, ggplot2, readr, tidyr). `install.packages("tidyverse")` les installe tous ; `library(tidyverse)` charge les principaux d'un coup et affiche un message récapitulatif.

### Conflits de noms

Deux packages peuvent proposer une fonction du même nom. Au chargement de dplyr, R signale par exemple que sa fonction `filter()` **masque** la fonction `filter()` du package `stats`. Ce message est normal. Pour désigner sans ambiguïté la fonction d'un package précis, on utilise la notation `package::fonction` :

```r
# dplyr::filter(tableau, condition)    -> la fonction filter du package dplyr (garde des lignes)
# stats::filter(serie, coefficients)   -> celle du package stats (filtre une série numérique)
```

Cette notation permet aussi d'utiliser une fonction sans charger tout le package avec `library()`.

## Bien organiser un script

Un script lisible suit généralement cet ordre :

```r
# Analyse des ventes du premier trimestre
# Auteur : Équipe SMK — janvier 2026

# 1. Packages
library(dplyr)

# 2. Paramètres
taux_tva <- 0.2

# 3. Fonctions
prix_ttc <- function(prix_ht, taux = taux_tva) {
  prix_ht * (1 + taux)
}

# 4. Calculs
prix_ttc(80)
```

Évitez de mettre `install.packages()` dans un script partagé : l'installation est une démarche ponctuelle, alors que le script peut être exécuté de nombreuses fois.

## À retenir

- Les arguments se passent par position ou par nom (`round(x, digits = 2)`).
- Les arguments ont souvent une valeur par défaut, décrite dans l'aide.
- `nom <- function(parametres) { ... }` crée une fonction ; la dernière expression est renvoyée.
- `install.packages("nom")` une fois, `library(nom)` à chaque session.
- `package::fonction()` désigne une fonction précise et résout les conflits de noms.

## Exercices

### Exercice 1 — Conversion de températures

Écrivez une fonction `vers_fahrenheit(celsius)` qui renvoie `celsius * 9 / 5 + 32`, puis testez-la avec 20 et 37.5.

```solution-r
vers_fahrenheit <- function(celsius) {
  celsius * 9 / 5 + 32
}
vers_fahrenheit(20)
vers_fahrenheit(37.5)
```

```text
[1] 68
[1] 99.5
```

### Exercice 2 — Remise par défaut

Écrivez `prix_remise(prix, remise = 10)` qui renvoie le prix après une remise en pourcentage (10 % par défaut). Testez avec 80, puis avec 80 et une remise de 25 %.

```solution-r
prix_remise <- function(prix, remise = 10) {
  prix * (1 - remise / 100)
}
prix_remise(80)
prix_remise(80, remise = 25)
```

```text
[1] 72
[1] 60
```

### Exercice 3 — Installer ou charger ?

Un collègue écrit `library(ggplot2)` et obtient une erreur indiquant qu'il n'existe pas de package nommé ggplot2. Que doit-il faire ?

```solution-text
Le package n'est pas installé sur son ordinateur. Il doit l'installer une fois avec
install.packages("ggplot2") (avec les guillemets), puis le charger avec library(ggplot2).
Ensuite, seul library(ggplot2) sera nécessaire dans chaque nouvelle session.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Les vecteurs
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le vecteur, brique de base de R

Un **vecteur** est une suite ordonnée de valeurs **du même type**. C'est la structure fondamentale de R : un nombre seul est déjà un vecteur de longueur 1. On crée un vecteur avec la fonction `c()` (*combine*) :

```r
notes <- c(12, 15, 9, 14)
notes
length(notes)
```

```text
[1] 12 15  9 14
[1] 4
```

`length()` donne le nombre d'éléments. Les nombres sont alignés à droite sur la largeur du plus long, d'où les deux espaces devant `9`.

On crée de la même façon des vecteurs de texte ou de valeurs logiques :

```r
villes <- c("Lyon", "Lille", "Nice")
presents <- c(TRUE, FALSE, TRUE)
villes
presents
```

```text
[1] "Lyon"  "Lille" "Nice"
[1]  TRUE FALSE  TRUE
```

## Les calculs vectorisés

En R, les opérations s'appliquent **à chaque élément** du vecteur, sans écrire de boucle. On dit que les opérations sont **vectorisées** :

```r
notes <- c(12, 15, 9, 14)
notes + 1
notes * 2
notes / 20 * 100
```

```text
[1] 13 16 10 15
[1] 24 30 18 28
[1] 60 75 45 70
```

Deux vecteurs de même longueur se combinent **élément par élément** :

```r
prix <- c(10, 20, 5)
quantites <- c(3, 1, 4)
prix * quantites
sum(prix * quantites)
```

```text
[1] 30 20 20
[1] 70
```

Le premier prix est multiplié par la première quantité, le deuxième par la deuxième, etc. C'est la façon naturelle de calculer en R : retenez ce réflexe, vous l'utiliserez sur les colonnes des tableaux de données.

## Créer des suites

| Instruction | Résultat | Usage |
|---|---|---|
| `1:5` | 1 2 3 4 5 | entiers consécutifs |
| `seq(0, 100, by = 25)` | 0 25 50 75 100 | pas fixé |
| `seq(1, 2, length.out = 5)` | 1.00 1.25 1.50 1.75 2.00 | nombre de valeurs fixé |
| `rep("A", 3)` | "A" "A" "A" | répétition |

```r
1:5
10:7
seq(0, 100, by = 25)
rep(c(1, 2), times = 3)
rep(c(1, 2), each = 2)
```

```text
[1] 1 2 3 4 5
[1] 10  9  8  7
[1]   0  25  50  75 100
[1] 1 2 1 2 1 2
[1] 1 1 2 2
```

`times` répète le vecteur entier, `each` répète chaque élément.

## Résumer un vecteur

De nombreuses fonctions renvoient **une seule valeur** à partir d'un vecteur :

```r
notes <- c(12, 15, 9, 14)
sum(notes)
mean(notes)
min(notes)
max(notes)
```

```text
[1] 50
[1] 12.5
[1] 9
[1] 15
```

D'autres renvoient un vecteur transformé :

```r
notes <- c(12, 15, 9, 14)
sort(notes)
sort(notes, decreasing = TRUE)
rev(notes)
cumsum(c(1, 2, 3, 4))
```

```text
[1]  9 12 14 15
[1] 15 14 12  9
[1] 14  9 15 12
[1]  1  3  6 10
```

`sort()` trie, `rev()` inverse l'ordre, `cumsum()` calcule la **somme cumulée** (1, puis 1 + 2, puis 1 + 2 + 3…).

## Un seul type par vecteur

Si vous mélangez des types, R **convertit** tout vers le type le plus général (logique, puis nombre, puis texte) :

```r
c(1, TRUE, FALSE)
c(1, "deux")
```

```text
[1] 1 1 0
[1] "1"    "deux"
```

`TRUE` devient 1 et `FALSE` devient 0 ; dès qu'un texte est présent, tout devient texte. Cette conversion silencieuse est une source d'erreurs fréquente : si une colonne de nombres contient un seul texte, elle devient entièrement du texte et les calculs échouent.

Cette conversion a un avantage : `sum(c(TRUE, FALSE, TRUE))` vaut 2, ce qui permet de **compter** des valeurs vraies (vous l'utiliserez dans la leçon suivante).

## Le recyclage

Quand deux vecteurs n'ont pas la même longueur, R **recycle** (répète) le plus court :

```r
c(1, 2, 3, 4) + c(10, 100)
```

```text
[1]  11 102  13 104
```

C'est ce qui se passe avec `notes + 1` : le nombre 1 est recyclé pour chaque élément. Si la longueur du plus long n'est pas un multiple de celle du plus court, R calcule quand même mais affiche un avertissement : vérifiez alors vos données.

## Nommer les éléments

On peut donner un nom à chaque élément d'un vecteur :

```r
temperatures <- c(lundi = 18, mardi = 21, mercredi = 17)
temperatures["mardi"]
names(temperatures)
```

Le premier résultat affiche le nom `mardi` au-dessus de la valeur 21 ; `names()` renvoie le vecteur de texte `"lundi"`, `"mardi"`, `"mercredi"`. Les noms rendent le code plus lisible et facilitent l'accès aux valeurs.

## À retenir

- `c()` crée un vecteur ; tous ses éléments ont le même type.
- Les opérations sont **vectorisées** : elles s'appliquent à chaque élément.
- Suites : `1:n`, `seq(debut, fin, by = pas)`, `rep(x, times = n)`.
- Résumés : `length`, `sum`, `mean`, `min`, `max` ; transformations : `sort`, `rev`, `cumsum`.
- Le mélange de types convertit tout (logique < nombre < texte) ; le plus court des deux vecteurs est recyclé.

## Exercices

### Exercice 1 — Nombres pairs

Créez le vecteur des nombres pairs de 2 à 20, puis affichez sa longueur et sa somme.

```solution-r
pairs <- seq(2, 20, by = 2)
pairs
length(pairs)
sum(pairs)
```

```text
 [1]  2  4  6  8 10 12 14 16 18 20
[1] 10
[1] 110
```

Remarquez ` [1]` : quand un vecteur a 10 éléments ou plus, R réserve la place d'un indice à deux chiffres comme `[10]`.

### Exercice 2 — Budget de la semaine

Vos dépenses quotidiennes sont 12, 8, 25, 0, 14, 30 et 11 euros. Calculez le total, la moyenne arrondie à 2 décimales et la dépense maximale.

```solution-r
depenses <- c(12, 8, 25, 0, 14, 30, 11)
sum(depenses)
round(mean(depenses), 2)
max(depenses)
```

```text
[1] 100
[1] 14.29
[1] 30
```

### Exercice 3 — Conversion de prix

Les prix HT de trois articles sont 15, 40 et 7.5 euros. En une seule instruction, calculez leurs prix TTC avec une TVA de 20 %.

```solution-r
prix_ht <- c(15, 40, 7.5)
prix_ht * 1.2
```

```text
[1] 18 48  9
```

Le calcul est appliqué à chaque élément : c'est la vectorisation.
"""

M2_L2 = r"""
## Accéder à un élément : les crochets

On accède aux éléments d'un vecteur avec des **crochets** `[ ]` et leur **position**. En R, les positions commencent à **1** (et non à 0 comme dans beaucoup d'autres langages).

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes[1]
notes[6]
notes[length(notes)]
```

```text
[1] 12
[1] 18
[1] 18
```

`notes[length(notes)]` donne toujours le dernier élément, quelle que soit la longueur du vecteur.

Une position qui n'existe pas renvoie `NA` (valeur manquante) : `notes[10]` vaut `NA`, sans message d'erreur. Soyez donc attentif aux positions que vous utilisez.

## Sélectionner plusieurs éléments

Entre les crochets, on peut placer un **vecteur de positions** :

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes[c(2, 4)]
notes[2:4]
```

```text
[1] 15 14
[1] 15  9 14
```

Une position **négative** **exclut** l'élément correspondant :

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes[-1]
notes[-c(1, 2)]
```

```text
[1] 15  9 14  7 18
[1]  9 14  7 18
```

## Filtrer avec une condition

C'est l'une des fonctionnalités les plus puissantes de R. Une comparaison appliquée à un vecteur renvoie un **vecteur logique** :

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes >= 10
```

```text
[1]  TRUE  TRUE FALSE  TRUE FALSE  TRUE
```

Placé entre crochets, ce vecteur logique **garde les éléments correspondant à `TRUE`** :

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes[notes >= 10]
```

```text
[1] 12 15 14 18
```

Lisez cette instruction ainsi : « les notes, là où la note est supérieure ou égale à 10 ».

Comme `TRUE` vaut 1 et `FALSE` vaut 0, `sum()` **compte** les éléments qui vérifient la condition, et `mean()` donne leur **proportion** :

```r
notes <- c(12, 15, 9, 14, 7, 18)
sum(notes >= 10)
mean(notes >= 10)
```

```text
[1] 4
[1] 0.6666667
```

Quatre notes sur six sont supérieures ou égales à 10, soit environ 67 %.

## Combiner des conditions

| Opérateur | Sens | Exemple |
|---|---|---|
| `&` | ET : les deux conditions | `notes >= 10 & notes < 15` |
| `\|` | OU : au moins une condition | `notes < 8 \| notes > 16` |
| `!` | NON : inverse | `!(notes >= 10)` |

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes[notes >= 10 & notes < 15]
notes[notes < 8 | notes > 16]
```

```text
[1] 12 14
[1]  7 18
```

> Pour filtrer des vecteurs, utilisez `&` et `|` (un seul caractère), qui travaillent élément par élément. Les formes doubles `&&` et `||` comparent une seule valeur et servent dans les instructions `if` (leçon suivante).

## Trouver des positions : `which()`

`which()` renvoie les **positions** des éléments vrais ; `which.max()` et `which.min()` la position du maximum et du minimum :

```r
notes <- c(12, 15, 9, 14, 7, 18)
which(notes >= 10)
which.max(notes)
```

```text
[1] 1 2 4 6
[1] 6
```

## Tester l'appartenance : `%in%`

L'opérateur `%in%` teste si chaque élément appartient à un ensemble de valeurs :

```r
fruits <- c("pomme", "kiwi", "poire", "kiwi")
fruits %in% c("kiwi", "poire")
fruits[fruits == "kiwi"]
```

```text
[1] FALSE  TRUE  TRUE  TRUE
[1] "kiwi" "kiwi"
```

`%in%` évite d'enchaîner `fruits == "kiwi" | fruits == "poire"`, surtout quand la liste de valeurs est longue.

## Modifier des éléments

On peut **affecter** une nouvelle valeur à une position ou à tous les éléments qui vérifient une condition :

```r
notes <- c(12, 15, 9, 14, 7, 18)
notes[3] <- 10
notes
notes[notes < 10] <- 10
notes
```

```text
[1] 12 15 10 14  7 18
[1] 12 15 10 14 10 18
```

La deuxième affectation remplace toutes les notes inférieures à 10 par 10 (un « plancher »). Pour ajouter un élément à la fin, on recrée le vecteur : `notes <- c(notes, 16)`.

## À retenir

- Les positions commencent à **1** : `x[1]` est le premier élément.
- `x[c(1, 3)]` sélectionne plusieurs éléments, `x[-1]` exclut le premier.
- `x[condition]` filtre ; `sum(condition)` compte ; `mean(condition)` donne une proportion.
- `&` (et), `|` (ou), `!` (non) pour combiner les conditions sur des vecteurs.
- `which()` donne les positions ; `%in%` teste l'appartenance à un ensemble.

## Exercices

### Exercice 1 — Ventes de la semaine

Les ventes quotidiennes d'une boutique sont 120, 85, 240, 60, 175, 90 et 300 euros. Affichez les ventes supérieures à 100 euros, leur nombre, et les jours (positions) correspondants.

```solution-r
ventes <- c(120, 85, 240, 60, 175, 90, 300)
ventes[ventes > 100]
sum(ventes > 100)
which(ventes > 100)
```

```text
[1] 120 240 175 300
[1] 4
[1] 1 3 5 7
```

### Exercice 2 — Mesures négatives

Un capteur a enregistré `c(3, -1, 4, -2, 5)`. Les valeurs négatives sont des erreurs : remplacez-les par 0 et affichez le vecteur corrigé.

```solution-r
mesures <- c(3, -1, 4, -2, 5)
mesures[mesures < 0] <- 0
mesures
```

```text
[1] 3 0 4 0 5
```

### Exercice 3 — Prédisez

Avec `x <- c(5, 10, 15, 20)`, que valent `x[-2]`, `x[x > 8 & x < 18]` et `mean(x > 8)` ?

```solution-r
x <- c(5, 10, 15, 20)
x[-2]
x[x > 8 & x < 18]
mean(x > 8)
```

```text
[1]  5 15 20
[1] 10 15
[1] 0.75
```

Trois valeurs sur quatre sont supérieures à 8, d'où la proportion 0.75.
"""

M2_L3 = r"""
## Les valeurs manquantes : `NA`

Dans les données réelles, il manque souvent des valeurs : une réponse non renseignée, un capteur en panne. R les représente par `NA` (*Not Available*).

```r
temperatures <- c(18, NA, 21, 17)
mean(temperatures)
```

```text
[1] NA
```

Le résultat est `NA` : R ne peut pas calculer une moyenne exacte sans connaître toutes les valeurs. Ce comportement est volontaire, il vous oblige à décider quoi faire des données manquantes. L'argument `na.rm = TRUE` (*NA remove*) demande d'ignorer les `NA` :

```r
temperatures <- c(18, NA, 21, 17)
mean(temperatures, na.rm = TRUE)
```

```text
[1] 18.66667
```

`sum()`, `min()`, `max()`, `median()` ou `sd()` acceptent aussi `na.rm = TRUE`.

## Repérer les `NA`

On ne teste **pas** une valeur manquante avec `==` : `NA == NA` vaut `NA`, car on ne peut pas savoir si deux valeurs inconnues sont égales. On utilise `is.na()` :

```r
temperatures <- c(18, NA, 21, 17)
is.na(temperatures)
sum(is.na(temperatures))
temperatures[!is.na(temperatures)]
```

```text
[1] FALSE  TRUE FALSE FALSE
[1] 1
[1] 18 21 17
```

- `is.na()` renvoie `TRUE` pour chaque valeur manquante ;
- `sum(is.na(x))` **compte** les valeurs manquantes ;
- `x[!is.na(x)]` garde les valeurs **présentes**.

### Autres valeurs spéciales

| Valeur | Signification | Exemple |
|---|---|---|
| `NA` | donnée manquante | une case vide dans un fichier |
| `NaN` | résultat mathématiquement indéfini (*Not a Number*) | `0 / 0` |
| `Inf`, `-Inf` | infini | `1 / 0` |
| `NULL` | absence d'objet (vide) | `c()` |

> Ne remplacez jamais les `NA` par 0 sans réfléchir : une température inconnue n'est pas une température nulle. Selon le cas, on ignore les `NA`, on supprime les lignes concernées ou on les remplace par une valeur justifiée.

## Les facteurs : des catégories

Une variable **qualitative** (sexe, région, niveau de satisfaction…) prend un nombre limité de valeurs. R la représente par un **facteur** (*factor*), qui mémorise la liste des catégories possibles, appelées **niveaux** (*levels*) :

```r
avis <- factor(c("oui", "non", "oui", "oui"))
avis
levels(avis)
```

```text
[1] oui non oui oui
Levels: non oui
[1] "non" "oui"
```

Par défaut, les niveaux sont classés par ordre alphabétique. La fonction `table()` compte les effectifs de chaque catégorie :

```r
avis <- factor(c("oui", "non", "oui", "oui"))
table(avis)
```

```text
avis
non oui
  1   3
```

Pour imposer un ordre logique (utile pour les tableaux et les graphiques), on précise les niveaux :

```r
taille <- factor(c("M", "S", "L", "M"), levels = c("S", "M", "L"))
levels(taille)
```

```text
[1] "S" "M" "L"
```

Les facteurs sont très utilisés en statistique et par ggplot2 pour ordonner les catégories des graphiques (module 5).

## Prendre une décision : `if` et `else`

L'instruction `if` exécute un bloc de code seulement si une condition est vraie :

```r
note <- 13
if (note >= 10) {
  print("Module validé")
} else {
  print("Module à repasser")
}
```

```text
[1] "Module validé"
```

La condition est écrite **entre parenthèses** et doit valoir **un seul** `TRUE` ou `FALSE`. Plusieurs cas s'enchaînent avec `else if` :

```r
note <- 17
if (note >= 16) {
  mention <- "Très bien"
} else if (note >= 10) {
  mention <- "Validé"
} else {
  mention <- "À retravailler"
}
mention
```

```text
[1] "Très bien"
```

## Décider pour tout un vecteur : `ifelse()`

`if` ne traite qu'une valeur. Pour classer **chaque élément** d'un vecteur, on utilise la fonction vectorisée `ifelse(condition, valeur_si_vrai, valeur_si_faux)` :

```r
notes <- c(12, 8, 15)
ifelse(notes >= 10, "admis", "échec")
```

```text
[1] "admis" "échec" "admis"
```

## Répéter : la boucle `for`

Une boucle `for` répète un bloc pour chaque élément d'un vecteur :

```r
for (i in 1:3) {
  print(i * 10)
}
```

```text
[1] 10
[1] 20
[1] 30
```

```r
for (ville in c("Lyon", "Nice")) {
  print(paste("Agence de", ville))
}
```

```text
[1] "Agence de Lyon"
[1] "Agence de Nice"
```

> En R, les boucles sont moins utilisées que dans d'autres langages : grâce à la vectorisation, `notes * 2` remplace une boucle entière. Réservez `for` aux traitements qui ne se vectorisent pas simplement (lire plusieurs fichiers, produire plusieurs graphiques…).

## À retenir

- `NA` = valeur manquante ; la plupart des calculs renvoient `NA` sauf avec `na.rm = TRUE`.
- On teste les manquants avec `is.na()`, jamais avec `== NA`.
- Un facteur représente une variable qualitative ; `levels()` donne ses niveaux, `table()` compte les effectifs.
- `if (...) { } else { }` pour une seule valeur ; `ifelse()` pour tout un vecteur.
- `for (x in vecteur) { }` répète un bloc, mais la vectorisation est souvent plus simple.

## Exercices

### Exercice 1 — Relevés incomplets

Les relevés de pluie (en mm) d'une semaine sont `c(0, 12, NA, 5, NA, 3, 8)`. Combien de valeurs manquent ? Quel est le total de pluie connu ?

```solution-r
pluie <- c(0, 12, NA, 5, NA, 3, 8)
sum(is.na(pluie))
sum(pluie, na.rm = TRUE)
```

```text
[1] 2
[1] 28
```

### Exercice 2 — Satisfaction

Les réponses à une enquête sont `"bon"`, `"bof"`, `"bon"`, `"top"`, `"bon"`. Créez un facteur avec les niveaux dans l'ordre `"bof"`, `"bon"`, `"top"`, puis comptez les effectifs.

```solution-r
reponses <- factor(c("bon", "bof", "bon", "top", "bon"),
                   levels = c("bof", "bon", "top"))
table(reponses)
```

```text
reponses
bof bon top
  1   3   1
```

### Exercice 3 — Classer des températures

Avec `t <- c(12, 25, 31, 18)`, produisez un vecteur qui vaut `"chaud"` quand la température dépasse 24 et `"doux"` sinon.

```solution-r
t <- c(12, 25, 31, 18)
ifelse(t > 24, "chaud", "doux")
```

```text
[1] "doux"  "chaud" "chaud" "doux"
```

Les textes sont alignés sur le plus long (`"chaud"`), d'où les espaces supplémentaires après `"doux"`.
"""

QUIZ_M1 = [
    ("single", "Dans quel ordre installe-t-on les logiciels pour travailler avec RStudio ?", None,
     ["RStudio puis R", "R puis RStudio", "Uniquement RStudio, qui contient R", "Uniquement le package tidyverse"], [1],
     "RStudio est un environnement de travail qui utilise R : il faut d'abord installer R (depuis le CRAN), puis RStudio."),
    ("single", "Que signifie le [1] affiché devant un résultat dans la console ?", None,
     ["Le résultat est une erreur de niveau 1", "La ligne commence par le premier élément du résultat", "La commande a été exécutée une fois", "Le résultat vaut 1"], [1],
     "R affiche la position du premier élément de chaque ligne ; un nombre seul est un vecteur de longueur 1."),
    ("single", "Que vaut 17 %% 5 en R ?", None,
     ["3.4", "3", "2", "85"], [2],
     "%% donne le reste de la division entière : 17 = 5 × 3 + 2. La division entière 17 %/% 5 vaut 3."),
    ("single", "Quelle instruction affecte la valeur 10 à l'objet total selon la convention habituelle de R ?", None,
     ["total == 10", "10 -> total <-", "total <- 10", "total : 10"], [2],
     "La flèche <- est l'opérateur d'affectation conventionnel ; == sert à comparer."),
    ("single", "Que renvoie class(\"42\") ?", None,
     ["\"character\"", "\"numeric\"", "\"integer\"", "\"logical\""], [0],
     "Les guillemets font de 42 un texte : son type est character."),
    ("multiple", "Quelles affirmations sur R sont exactes ?", None,
     ["R distingue les majuscules et les minuscules dans les noms d'objets.", "Le séparateur décimal est le point.", "Les lignes commençant par # sont exécutées.", "TRUE et FALSE sont des valeurs logiques."], [0, 1, 3],
     "# introduit un commentaire, ignoré par R. Les trois autres affirmations sont exactes."),
    ("single", "Qu'affiche ce code ?", "prix_ttc <- function(prix_ht, taux = 0.2) {\n  prix_ht * (1 + taux)\n}\nprix_ttc(50)",
     ["[1] 50", "[1] 60", "[1] 10", "Une erreur, car taux n'est pas donné"], [1],
     "taux prend sa valeur par défaut 0.2 : 50 × 1.2 = 60. La fonction renvoie la valeur de sa dernière expression."),
    ("single", "Quelle est la bonne démarche pour utiliser le package dplyr pour la première fois ?", None,
     ["library(dplyr) puis install.packages(\"dplyr\")", "install.packages(\"dplyr\") une fois, puis library(dplyr) à chaque session", "install.packages(\"dplyr\") à chaque session", "Aucune : dplyr fait partie de R de base"], [1],
     "On installe un package une seule fois par ordinateur ; on le charge avec library() dans chaque nouvelle session."),
    ("true_false", "En R, 0.1 + 0.2 == 0.3 vaut TRUE.", None,
     ["Vrai", "Faux"], [1],
     "Les décimaux sont stockés de façon approchée : la comparaison vaut FALSE. On utilise all.equal() pour comparer des décimaux."),
    ("single", "À quoi sert la notation dplyr::filter() ?", None,
     ["À installer dplyr", "À désigner la fonction filter du package dplyr sans ambiguïté", "À filtrer deux fois", "À créer un commentaire"], [1],
     "package::fonction désigne précisément une fonction, utile quand plusieurs packages ont une fonction du même nom."),
]

QUIZ_M2 = [
    ("single", "Que renvoie length(c(4, 8, 15, 16))?", None,
     ["4", "16", "43", "1"], [0],
     "length() compte les éléments du vecteur : il y en a quatre."),
    ("single", "Qu'affiche ce code ?", "x <- c(2, 4, 6)\nx * 10",
     ["[1] 120", "[1] 20 40 60", "[1] 2 4 6 10", "Une erreur"], [1],
     "Les opérations sont vectorisées : chaque élément est multiplié par 10."),
    ("single", "Que vaut c(8, 3, 5)[2] ?", None,
     ["8", "5", "3", "Une erreur, les positions commencent à 0"], [2],
     "En R, les positions commencent à 1 : la deuxième valeur est 3."),
    ("single", "Que renvoie c(1, \"a\", TRUE) ?", None,
     ["Un vecteur numérique", "Une erreur", "Un vecteur de texte : \"1\" \"a\" \"TRUE\"", "Un vecteur logique"], [2],
     "Un vecteur n'a qu'un type : dès qu'un texte est présent, tous les éléments sont convertis en texte."),
    ("single", "Avec notes <- c(12, 7, 15, 9), que donne notes[notes >= 10] ?", None,
     ["[1] 12 15", "[1] TRUE FALSE TRUE FALSE", "[1] 1 3", "[1] 2"], [0],
     "La condition entre crochets garde les éléments pour lesquels elle vaut TRUE : 12 et 15."),
    ("multiple", "Avec notes <- c(12, 7, 15, 9), quelles instructions renvoient 2 ?", None,
     ["sum(notes >= 10)", "length(notes[notes >= 10])", "which(notes >= 10)", "mean(notes >= 10)"], [0, 1],
     "sum compte les TRUE (2) et la longueur du vecteur filtré vaut 2. which renvoie les positions 1 et 3 ; mean donne la proportion 0.5."),
    ("single", "Que renvoie mean(c(10, NA, 20)) ?", None,
     ["15", "10", "NA", "Une erreur"], [2],
     "Une valeur manquante rend la moyenne inconnue : il faut ajouter na.rm = TRUE pour obtenir 15."),
    ("single", "Comment tester quelles valeurs du vecteur x sont manquantes ?", None,
     ["x == NA", "is.na(x)", "x = NA", "na.rm(x)"], [1],
     "x == NA renvoie toujours NA ; la fonction is.na() renvoie TRUE pour chaque valeur manquante."),
    ("single", "Quelle fonction classe chaque élément d'un vecteur selon une condition ?", None,
     ["if", "for", "which", "ifelse"], [3],
     "ifelse(condition, si_vrai, si_faux) est vectorisée ; if n'accepte qu'une seule valeur logique."),
    ("true_false", "Par défaut, les niveaux d'un facteur sont classés par ordre alphabétique.", None,
     ["Vrai", "Faux"], [0],
     "factor() trie les niveaux par ordre alphabétique, sauf si on fixe l'ordre avec l'argument levels."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas avec R",
        "description": "Installer R et RStudio, calculer, créer des objets, utiliser fonctions et packages.",
        "status": "published",
        "lessons": [
            ("decouvrir-r-rstudio", "Découvrir R et RStudio",
             "Le rôle de R, l'interface de RStudio, la console, les scripts et l'aide.", M1_L1, 30),
            ("calculs-variables-types", "Calculs, objets et types",
             "Opérateurs, affectation avec <-, types de base, comparaisons et texte.", M1_L2, 40),
            ("fonctions-packages", "Fonctions et packages",
             "Arguments, valeurs par défaut, écrire une fonction, installer et charger un package.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Premiers pas avec R", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Les vecteurs",
        "description": "Créer et calculer avec des vecteurs, les filtrer, gérer les valeurs manquantes et les catégories.",
        "status": "published",
        "lessons": [
            ("creer-vecteurs", "Créer et calculer avec des vecteurs",
             "c(), suites, calculs vectorisés, résumés et recyclage.", M2_L1, 40),
            ("indexer-filtrer", "Sélectionner et filtrer",
             "Crochets, positions, conditions, which() et %in%.", M2_L2, 40),
            ("na-facteurs-controle", "Valeurs manquantes, facteurs et contrôle",
             "NA et na.rm, facteurs et table(), if, ifelse() et for.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Les vecteurs", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Les data frames",
        "description": "Créer, explorer, filtrer et trier des tableaux de données, importer et exporter des fichiers.",
        "status": "published",
        "lessons": [
            ("creer-explorer-data-frame", "Créer et explorer un data frame",
             "data.frame(), colonnes, dimensions, str(), summary() et head().", _m35.M3_L1, 40),
            ("selectionner-filtrer-trier", "Sélectionner, filtrer et trier",
             "Crochets [lignes, colonnes], subset(), order() et nouvelles colonnes.", _m35.M3_L2, 40),
            ("importer-exporter", "Importer et exporter des données",
             "Répertoire de travail, projets RStudio, read.csv(), read.csv2() et write.csv().", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Les data frames", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Manipuler les données avec dplyr",
        "description": "Le pipe et les verbes de dplyr pour sélectionner, transformer, résumer et joindre des tableaux.",
        "status": "published",
        "lessons": [
            ("dplyr-select-filter-arrange", "Le pipe, select, filter et arrange",
             "Enchaîner les opérations et extraire les lignes et colonnes utiles.", _m35.M4_L1, 40),
            ("dplyr-mutate-summarise", "mutate, group_by et summarise",
             "Créer des colonnes, calculer des résumés par groupe, compter.", _m35.M4_L2, 40),
            ("dplyr-jointures-pivots", "Joindre et remodeler des tableaux",
             "left_join, inner_join, anti_join, pivot_longer et pivot_wider.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Manipuler les données avec dplyr", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Graphiques et statistiques",
        "description": "Visualiser avec ggplot2, décrire des données avec des statistiques, puis mini-projet d'analyse.",
        "status": "published",
        "lessons": [
            ("ggplot2-graphiques", "Créer des graphiques avec ggplot2",
             "La grammaire des graphiques : nuages de points, barres, histogrammes, boîtes.", _m35.M5_L1, 45),
            ("statistiques-descriptives", "Statistiques descriptives",
             "Moyenne, médiane, dispersion, quantiles, effectifs et corrélation.", _m35.M5_L2, 45),
            ("mini-projet-analyse", "Mini-projet : analyser les ventes d'une boutique",
             "Une analyse complète : import, nettoyage, dplyr, ggplot2 et conclusions.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Graphiques et statistiques", _m35.QUIZ_M5),
    },
]
