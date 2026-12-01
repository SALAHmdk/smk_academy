"""Contenu de la formation « Go pour débutants » (SMK Academy).

Blocs ```go pour le code, ```text pour la sortie du programme, ```solution-go pour les corrections.
Chaque programme complet (package main) suivi d'un bloc ```text est exécuté par
scripts/check_code_blocks.py, qui compare sa sortie au bloc ```text.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("go_debutant_m3_m5", _Path(__file__).with_name("go_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "go-debutant",
    "title": "Go pour débutants",
    "subtitle": "Un langage simple et rapide pour les services.",
    "description": (
        "Go est un langage compilé, simple et performant, très utilisé pour écrire des services web et des "
        "outils en ligne de commande. Cette formation part des bases (outils, variables, conditions, boucles), "
        "aborde les fonctions, la gestion des erreurs, les slices, maps, structures et interfaces, puis la "
        "concurrence avec les goroutines et les canaux. Elle se termine par la réalisation d'une petite API HTTP "
        "avec la bibliothèque standard ; chaque leçon propose des exemples exécutés et des exercices corrigés."
    ),
    "category": "Programmation",
    "category_slug": "programmation",
    "topic": "Go",
    "cover_label": "Go",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Écrire des programmes Go",
        "Utiliser goroutines et channels",
        "Créer une petite API HTTP",
    ],
    "prerequisites": ["Bases d'un langage de programmation (variables, conditions, boucles, fonctions)"],
    "status": "published",
    "is_premium": False,
    "position": 18,
}

# ---------------------------------------------------------------------------
# Module 1 — Bases et outils
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que Go ?

**Go** (souvent appelé *Golang*, du nom de son ancien site web) est un langage de programmation créé chez Google et rendu public en 2009. Il est **open source** (son code est libre) et a été conçu pour rester **simple** : peu de mots-clés, une seule façon de mettre en forme le code, une compilation rapide.

Ses principales caractéristiques :

- **compilé** : le code source est transformé en un **exécutable** autonome, que l'on peut copier sur un serveur sans installer Go ;
- **typé statiquement** : le type de chaque variable est connu à la compilation, ce qui détecte beaucoup d'erreurs avant l'exécution ;
- **ramasse-miettes** (*garbage collector*) : la mémoire inutilisée est libérée automatiquement ;
- **concurrence intégrée** : les *goroutines* et les *canaux* (module 4) permettent de mener plusieurs tâches en parallèle ;
- **bibliothèque standard riche** : serveur HTTP, JSON, tests, cryptographie… sans dépendance externe.

Go est très utilisé pour les **services web et API**, les **outils en ligne de commande** et l'**infrastructure** : Docker et Kubernetes, par exemple, sont écrits en Go.

> Cette formation suppose que vous connaissez déjà les bases d'un autre langage (variables, conditions, boucles). Nous insistons donc sur ce qui est **propre à Go**.

## Installer Go

Téléchargez l'installateur officiel sur le site **go.dev** (rubrique *Download*), puis vérifiez l'installation dans un terminal :

```bash
go version
```

La commande affiche la version installée, par exemple `go version go1.24.7 linux/amd64` : le numéro et la plateforme dépendent de votre machine. Les exemples de cette formation fonctionnent avec Go 1.22 ou plus récent.

Pour écrire du code, un éditeur comme **Visual Studio Code** avec l'extension officielle Go suffit : elle met en forme le code et signale les erreurs pendant la frappe.

## Créer un projet : `go mod init`

Un projet Go est un **module** : un dossier contenant un fichier `go.mod` qui donne son nom au projet. On le crée avec `go mod init` :

```bash
mkdir bonjour
cd bonjour
go mod init exemple.fr/bonjour
```

Le fichier `go.mod` généré ressemble à ceci :

```text
module exemple.fr/bonjour

go 1.24.7
```

- `module` indique le **chemin du module**, qui sert de préfixe pour importer ses paquets. Par convention, il ressemble à une adresse (`github.com/votre-compte/projet`), mais n'a pas besoin d'exister en ligne pour un projet local ;
- `go` indique la version de Go attendue par le projet.

## Votre premier programme

Créez un fichier `main.go` dans le dossier :

```go
package main

import "fmt"

func main() {
	fmt.Println("Bonjour, SMK Academy !")
}
```

```text
Bonjour, SMK Academy !
```

Décortiquons ces lignes :

- `package main` : tout fichier Go appartient à un **paquet** (*package*). Le paquet `main` est spécial : il produit un programme exécutable ;
- `import "fmt"` : on importe le paquet `fmt` (*format*) de la bibliothèque standard, qui sert à afficher du texte ;
- `func main()` : la fonction `main` est le **point d'entrée** ; le programme commence ici et s'arrête quand elle se termine ;
- `fmt.Println` affiche ses arguments suivis d'un retour à la ligne. Le `P` majuscule n'est pas un hasard : en Go, seuls les noms qui commencent par une **majuscule** sont accessibles depuis un autre paquet (module 2).

`Println` accepte plusieurs valeurs et les sépare par un espace :

```go
package main

import "fmt"

func main() {
	fmt.Println("Total :", 12*4, "euros")
}
```

```text
Total : 48 euros
```

## Exécuter et compiler

```bash
go run .        # compile et exécute le module du dossier courant
go build        # produit un exécutable nommé « bonjour » (bonjour.exe sous Windows)
./bonjour       # lance l'exécutable
```

`go run` est idéal pendant le développement ; `go build` produit le fichier à déployer.

La commande `go` regroupe tous les outils utiles :

| Commande | Rôle |
|---|---|
| `go run .` | compiler et exécuter |
| `go build` | produire un exécutable |
| `go fmt ./...` | mettre en forme tout le code du module |
| `go vet ./...` | détecter des erreurs probables (format de `Printf` incorrect…) |
| `go test ./...` | lancer les tests (module 2) |
| `go doc fmt.Println` | afficher la documentation d'une fonction |
| `go mod tidy` | mettre à jour la liste des dépendances dans `go.mod` |

La notation `./...` signifie « ce dossier et tous ses sous-dossiers ».

## Un compilateur exigeant

Go refuse de compiler un programme qui contient une **variable déclarée mais jamais utilisée**, ou un **paquet importé mais inutilisé**. Par exemple, si `main` contient `x := 3` sans jamais lire `x`, la compilation échoue avec le fichier, la ligne, la colonne, puis ce message :

```text
declared and not used: x
```

Et pour un import inutile : `"fmt" imported and not used`. Cette rigueur peut surprendre au début, mais elle garde le code propre.

## Une mise en forme unique : `gofmt`

En Go, la mise en forme n'est pas une affaire de goût : l'outil `gofmt` (appelé par `go fmt` et par votre éditeur) l'impose à tout le monde. Indentation par **tabulations**, espaces autour des opérateurs, alignement des commentaires : tout est automatique.

Une règle ne se discute pas : l'**accolade ouvrante reste sur la même ligne** que `func`, `if` ou `for`. Go ajoute automatiquement des points-virgules en fin de ligne ; une accolade placée seule sur la ligne suivante provoque une erreur de syntaxe.

Les commentaires s'écrivent avec `//` (une ligne) ou `/* … */` (plusieurs lignes) :

```go
package main

import "fmt"

// main affiche le résultat d'une addition.
func main() {
	/* Les commentaires ne sont
	   pas exécutés. */
	fmt.Println(2 + 3) // affiche 5
}
```

```text
5
```

> Par convention, un commentaire placé juste avant une fonction commence par son nom (`// main affiche…`). C'est lui qu'affiche `go doc`.

## À retenir

- Go est compilé, typé statiquement, doté d'un ramasse-miettes et d'outils intégrés.
- `go mod init <chemin>` crée un module (fichier `go.mod`).
- Un programme exécutable : `package main` + `func main()`.
- `go run .` pour tester, `go build` pour produire un exécutable, `go fmt` et `go vet` pour la qualité.
- Variables et imports inutilisés sont des **erreurs de compilation**.

## Exercices

### Exercice 1 — Présentation

Écrivez un programme qui affiche `Je m'appelle Amina` puis `J'apprends Go` sur deux lignes.

```solution-go
package main

import "fmt"

func main() {
	fmt.Println("Je m'appelle Amina")
	fmt.Println("J'apprends Go")
}
```

```text
Je m'appelle Amina
J'apprends Go
```

### Exercice 2 — Plusieurs valeurs

Affichez en une seule instruction `Println` le texte `Minutes dans une journée :` suivi du calcul `24 * 60`.

```solution-go
package main

import "fmt"

func main() {
	fmt.Println("Minutes dans une journée :", 24*60)
}
```

```text
Minutes dans une journée : 1440
```

### Exercice 3 — Les bonnes commandes

Vous démarrez un projet `meteo`. Donnez, dans l'ordre, les commandes pour créer le dossier, initialiser le module `exemple.fr/meteo`, exécuter le programme, puis produire l'exécutable.

```solution-text
mkdir meteo
cd meteo
go mod init exemple.fr/meteo
(écrire main.go avec package main et func main)
go run .
go build
```
"""

M1_L2 = r"""
## Déclarer des variables

Go propose deux façons de déclarer une variable :

```go
package main

import "fmt"

func main() {
	var prenom string = "Sofia" // forme complète : var nom type = valeur
	var age = 25                // le type est déduit de la valeur (int)
	ville := "Lyon"             // forme courte, la plus utilisée dans les fonctions
	fmt.Println(prenom, age, ville)
}
```

```text
Sofia 25 Lyon
```

- `var` fonctionne partout, y compris en dehors des fonctions ;
- `:=` (**déclaration courte**) déclare **et** initialise ; elle n'est autorisée qu'à l'intérieur d'une fonction ;
- `=` seul **réaffecte** une variable déjà déclarée.

Une fois déclarée, une variable garde son type : `age = "vingt"` provoque une erreur de compilation, car `age` est un `int`.

On peut déclarer et échanger plusieurs variables d'un coup :

```go
package main

import "fmt"

func main() {
	a, b := 1, 2
	a, b = b, a // échange sans variable intermédiaire
	fmt.Println(a, b)
}
```

```text
2 1
```

## Les valeurs zéro

En Go, une variable déclarée sans valeur n'est **jamais indéfinie** : elle reçoit la **valeur zéro** de son type.

```go
package main

import "fmt"

func main() {
	var n int
	var f float64
	var b bool
	var s string
	fmt.Println(n, f, b)
	fmt.Printf("%q\n", s)
}
```

```text
0 0 false
""
```

| Type | Exemples | Valeur zéro |
|---|---|---|
| `int` | `42`, `-7` | `0` |
| `float64` | `3.14`, `0.5` | `0` |
| `bool` | `true`, `false` | `false` |
| `string` | `"Bonjour"` | `""` (chaîne vide) |
| `byte` | un octet (alias de `uint8`) | `0` |
| `rune` | un caractère Unicode (alias de `int32`), `'é'` | `0` |

Il existe aussi des entiers de taille fixe (`int8`, `int32`, `int64`, `uint`…), utiles dans des cas précis ; pour débuter, `int` et `float64` suffisent.

## Les constantes

```go
package main

import "fmt"

const TauxTVA = 0.2

func main() {
	const prixHT = 50.0
	fmt.Println(prixHT * (1 + TauxTVA))
}
```

```text
60
```

Une constante est calculée à la compilation et ne peut pas être modifiée. `fmt.Println` affiche `60` et non `60.0` : il n'écrit pas de décimales inutiles.

## Opérateurs et division entière

```go
package main

import "fmt"

func main() {
	fmt.Println(7+2, 7-2, 7*2)
	fmt.Println(7 / 2)   // division entière
	fmt.Println(7 % 2)   // reste
	fmt.Println(7.0 / 2) // division décimale
}
```

```text
9 5 14
3
1
3.5
```

> Piège classique : entre deux entiers, `/` donne une **division entière** (la partie décimale est perdue). Pour obtenir `3.5`, au moins un des opérandes doit être un nombre décimal.

## Conversions explicites

Go ne convertit **jamais** un type en un autre automatiquement. Multiplier un `int` par un `float64` est une erreur de compilation (`mismatched types int and float64`) : il faut convertir avec `T(valeur)`.

```go
package main

import "fmt"

func main() {
	quantite := 3
	prix := 49.9
	total := float64(quantite) * prix
	fmt.Println(total)

	note := 15.8
	fmt.Println(int(note)) // la conversion en int tronque
}
```

```text
149.7
15
```

Deux remarques :

- les nombres décimaux sont stockés de façon approchée (comme dans la plupart des langages) : on arrondit donc à l'affichage, avec `Printf` (voir ci-dessous) ;
- `int(15.8)` vaut `15` : la conversion **tronque**, elle n'arrondit pas.

## Afficher avec `Printf`

`fmt.Printf` affiche un texte contenant des **verbes de format** (`%d`, `%s`…) remplacés par les valeurs suivantes. Contrairement à `Println`, il n'ajoute pas de retour à la ligne : on termine par `\n`.

```go
package main

import "fmt"

func main() {
	nom := "Clavier"
	qte := 3
	prix := 49.9
	fmt.Printf("%s : %d x %.2f € = %.2f €\n", nom, qte, prix, float64(qte)*prix)
	fmt.Printf("%v | %T | %T | %T\n", qte, nom, qte, prix)
	fmt.Printf("[%5d] [%-6s] %t\n", 42, "Go", true)
}
```

```text
Clavier : 3 x 49.90 € = 149.70 €
3 | string | int | float64
[   42] [Go    ] true
```

| Verbe | Usage |
|---|---|
| `%v` | valeur dans un format par défaut (fonctionne avec tout) |
| `%d` | entier |
| `%.2f` | décimal avec 2 chiffres après la virgule |
| `%s` / `%q` | chaîne / chaîne entre guillemets |
| `%t` | booléen |
| `%T` | type de la valeur |
| `%5d`, `%-6s` | largeur minimale (alignée à droite, ou à gauche avec `-`) |

`fmt.Sprintf` fonctionne comme `Printf` mais **renvoie** la chaîne au lieu de l'afficher.

> `go vet` signale les incohérences entre verbes et valeurs, par exemple `%d` utilisé avec une chaîne.

## Les chaînes de caractères

Une chaîne Go est une suite d'**octets** encodés en UTF-8. Conséquence importante : `len` compte les octets, pas les caractères.

```go
package main

import (
	"fmt"
	"strings"
	"unicode/utf8"
)

func main() {
	mot := "été"
	fmt.Println(len(mot), utf8.RuneCountInString(mot))
	fmt.Println(strings.ToUpper(mot))
	fmt.Println(strings.Contains("Bonjour Go", "Go"))
	fmt.Println(strings.Repeat("=-", 5))
	fmt.Println(strings.TrimSpace("   espaces   ") + "|")
}
```

```text
5 3
ÉTÉ
true
=-=-=-=-=-
espaces|
```

`é` occupe 2 octets en UTF-8 : `"été"` fait 5 octets pour 3 caractères. Le paquet `strings` regroupe les opérations courantes ; `+` concatène deux chaînes.

Pour transformer un nombre en texte, utilisez le paquet `strconv` (`strconv.Itoa(42)` donne `"42"`) ou `fmt.Sprint`. N'écrivez pas `string(42)` : cela produit le **caractère** de code 42 (`*`), pas le texte `"42"`.

## À retenir

- `:=` dans les fonctions, `var` ailleurs ou pour une valeur zéro ; `=` réaffecte.
- Toute variable a une **valeur zéro** : `0`, `false`, `""`.
- Aucune conversion implicite : `float64(n)`, `int(x)` (qui tronque).
- Entre entiers, `/` est une division entière.
- `Printf` avec `%d`, `%s`, `%.2f`, `%v`, `%T` ; `len` compte des **octets**.

## Exercices

### Exercice 1 — Prix TTC

Avec `prixHT := 19.99` et la constante `tva = 0.2`, affichez `Prix TTC : 23.99 €` (deux décimales).

```solution-go
package main

import "fmt"

const tva = 0.2

func main() {
	prixHT := 19.99
	fmt.Printf("Prix TTC : %.2f €\n", prixHT*(1+tva))
}
```

```text
Prix TTC : 23.99 €
```

### Exercice 2 — Heures et minutes

Une vidéo dure `135` minutes. Affichez `2 h 15 min` en utilisant la division entière et le reste.

```solution-go
package main

import "fmt"

func main() {
	duree := 135
	fmt.Printf("%d h %d min\n", duree/60, duree%60)
}
```

```text
2 h 15 min
```

### Exercice 3 — Octets et caractères

Affichez le nombre d'octets puis le nombre de caractères du mot `"Noël"`. Expliquez la différence.

```solution-go
package main

import (
	"fmt"
	"unicode/utf8"
)

func main() {
	mot := "Noël"
	fmt.Println(len(mot), utf8.RuneCountInString(mot))
}
```

```text
5 4
```
"""

M1_L3 = r"""
## Les conditions : `if`

```go
package main

import "fmt"

func main() {
	note := 14
	if note >= 16 {
		fmt.Println("Très bien")
	} else if note >= 10 {
		fmt.Println("Validé")
	} else {
		fmt.Println("À retravailler")
	}
}
```

```text
Validé
```

Différences avec d'autres langages :

- **pas de parenthèses** autour de la condition ;
- les **accolades sont obligatoires**, même pour une seule instruction ;
- la condition doit être un **booléen** : `if n { … }` avec un entier ne compile pas. Écrivez `if n != 0`.

Les opérateurs sont classiques : `==`, `!=`, `<`, `<=`, `>`, `>=`, et pour combiner `&&` (et), `||` (ou), `!` (non).

## `if` avec une instruction d'initialisation

Un `if` peut commencer par une courte instruction, séparée de la condition par `;`. La variable ainsi créée n'existe **que dans le `if`** (et ses `else`) :

```go
package main

import "fmt"

func main() {
	panier := 87
	if reste := 100 - panier; reste > 0 {
		fmt.Println("Encore", reste, "€ pour la livraison gratuite")
	} else {
		fmt.Println("Livraison gratuite")
	}
}
```

```text
Encore 13 € pour la livraison gratuite
```

Cette forme est omniprésente avec la gestion des erreurs (module 2) : `if err := faire(); err != nil { … }`.

## Une seule boucle : `for`

Go n'a **qu'un seul mot-clé de boucle**, `for`, qui couvre tous les cas.

**Forme classique** (initialisation ; condition ; incrément) :

```go
package main

import "fmt"

func main() {
	total := 0
	for i := 1; i <= 10; i++ {
		total += i
	}
	fmt.Println(total)
}
```

```text
55
```

**Forme « tant que »** (comme `while` ailleurs) :

```go
package main

import "fmt"

func main() {
	capital := 1000.0
	annees := 0
	for capital < 1500 {
		capital *= 1.1
		annees++
	}
	fmt.Printf("%d ans, capital : %.2f\n", annees, capital)
}
```

```text
5 ans, capital : 1610.51
```

**Boucle infinie**, interrompue par `break` :

```go
package main

import "fmt"

func main() {
	n := 27
	etapes := 0
	for {
		if n == 1 {
			break
		}
		if n%2 == 0 {
			n /= 2
		} else {
			n = 3*n + 1
		}
		etapes++
	}
	fmt.Println("Étapes :", etapes)
}
```

```text
Étapes : 111
```

`continue` passe directement au tour suivant. `i++` est une **instruction** en Go, pas une expression : `x := i++` ne compile pas.

## Parcourir avec `range`

Depuis Go 1.22, `range` accepte un entier : `for i := range 3` parcourt `0`, `1`, `2`. Sur une chaîne, `range` donne la **position en octets** et le **caractère** (`rune`) :

```go
package main

import "fmt"

func main() {
	for i := range 3 {
		fmt.Print(i, " ")
	}
	fmt.Println()

	for pos, car := range "Noël" {
		fmt.Printf("%d:%c ", pos, car)
	}
	fmt.Println()
}
```

```text
0 1 2
0:N 1:o 2:ë 4:l
```

La position saute de 2 à 4 car `ë` occupe deux octets. `range` sera aussi l'outil de base pour parcourir les slices et les maps (module 3). Si vous n'avez pas besoin de la position, remplacez-la par `_` (l'**identifiant vide**) : `for _, car := range texte`.

## `switch`

`switch` compare une valeur à plusieurs cas. Contrairement au C ou à JavaScript, **chaque cas s'arrête tout seul** : pas besoin de `break`.

```go
package main

import "fmt"

func main() {
	jour := "samedi"
	switch jour {
	case "samedi", "dimanche":
		fmt.Println("Week-end")
	case "mercredi":
		fmt.Println("Milieu de semaine")
	default:
		fmt.Println("Jour ouvré")
	}
}
```

```text
Week-end
```

Un `case` peut lister plusieurs valeurs séparées par des virgules. Le mot-clé `fallthrough` force le passage au cas suivant, mais il est rarement utile.

Sans expression après `switch`, chaque `case` contient une condition : c'est une alternative lisible à une longue suite de `else if`.

```go
package main

import "fmt"

func main() {
	temperature := 31
	switch {
	case temperature >= 30:
		fmt.Println("Canicule")
	case temperature >= 20:
		fmt.Println("Doux")
	default:
		fmt.Println("Frais")
	}
}
```

```text
Canicule
```

Le premier cas vrai l'emporte : 31 est aussi supérieur à 20, mais seul « Canicule » s'affiche.

## À retenir

- `if` sans parenthèses, accolades obligatoires, condition booléenne.
- `if x := …; condition` limite la portée de `x` au `if`.
- `for` est la seule boucle : classique, « tant que », infinie avec `break`.
- `range` parcourt un entier, une chaîne (positions en octets + runes), puis slices et maps.
- `switch` : pas de `break`, plusieurs valeurs par `case`, forme sans expression.

## Exercices

### Exercice 1 — Table de multiplication

Affichez la table de 7 de `7 x 1 = 7` à `7 x 5 = 35`.

```solution-go
package main

import "fmt"

func main() {
	for i := 1; i <= 5; i++ {
		fmt.Printf("7 x %d = %d\n", i, 7*i)
	}
}
```

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
```

### Exercice 2 — FizzBuzz

Pour les nombres de 1 à 15, affichez `Fizz` pour les multiples de 3, `Buzz` pour les multiples de 5, `FizzBuzz` pour les multiples des deux, sinon le nombre. Utilisez un `switch` sans expression et affichez tout sur une ligne.

```solution-go
package main

import "fmt"

func main() {
	for i := 1; i <= 15; i++ {
		switch {
		case i%15 == 0:
			fmt.Print("FizzBuzz ")
		case i%3 == 0:
			fmt.Print("Fizz ")
		case i%5 == 0:
			fmt.Print("Buzz ")
		default:
			fmt.Print(i, " ")
		}
	}
	fmt.Println()
}
```

```text
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

Le cas `i%15 == 0` doit venir **en premier** : sinon 15 serait capturé par le cas « multiple de 3 ».

### Exercice 3 — Compter les voyelles

Comptez les voyelles (`a`, `e`, `i`, `o`, `u`, `y`) du mot `"programmation"` avec `range` et `strings.ContainsRune`.

```solution-go
package main

import (
	"fmt"
	"strings"
)

func main() {
	voyelles := 0
	for _, c := range "programmation" {
		if strings.ContainsRune("aeiouy", c) {
			voyelles++
		}
	}
	fmt.Println(voyelles)
}
```

```text
5
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Fonctions, erreurs et organisation du code
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Déclarer une fonction

```go
package main

import "fmt"

func prixTTC(prixHT float64, taux float64) float64 {
	return prixHT * (1 + taux)
}

func main() {
	fmt.Println(prixTTC(100, 0.2))
	fmt.Printf("%.2f\n", prixTTC(19.99, 0.055))
}
```

```text
120
21.09
```

- `func` introduit la fonction, suivie de son nom et de ses **paramètres** (nom puis type) ;
- le **type de retour** s'écrit après les parenthèses ;
- `return` renvoie la valeur.

Quand plusieurs paramètres consécutifs ont le même type, on peut ne l'écrire qu'une fois : `func prixTTC(prixHT, taux float64) float64`.

## Plusieurs valeurs de retour

Une fonction Go peut renvoyer **plusieurs valeurs**. C'est une caractéristique centrale du langage, utilisée notamment pour renvoyer un résultat **et** une erreur.

```go
package main

import "fmt"

func division(a, b int) (int, int) {
	return a / b, a % b
}

func main() {
	q, r := division(17, 5)
	fmt.Println("quotient :", q, "reste :", r)

	q2, _ := division(20, 6) // _ ignore la seconde valeur
	fmt.Println(q2)
}
```

```text
quotient : 3 reste : 2
3
```

L'**identifiant vide** `_` permet d'ignorer une valeur qui ne vous intéresse pas (rappel : une variable déclarée mais inutilisée est une erreur de compilation).

Les valeurs de retour peuvent aussi être **nommées** : elles sont alors déclarées avec leur valeur zéro, et un `return` seul les renvoie.

```go
package main

import "fmt"

func minMax(a, b, c int) (min, max int) {
	min, max = a, a
	for _, v := range []int{b, c} {
		if v < min {
			min = v
		}
		if v > max {
			max = v
		}
	}
	return
}

func main() {
	fmt.Println(minMax(8, 3, 12))
}
```

```text
3 12
```

> Les retours nommés documentent bien la signature, mais le `return` « nu » nuit à la lisibilité dans une longue fonction. Réservez-le aux fonctions courtes.

`[]int{b, c}` est une *slice* (liste) que nous étudierons au module 3.

## Fonctions variadiques

Un paramètre précédé de `...` accepte **un nombre variable d'arguments** ; dans la fonction, il se comporte comme une slice.

```go
package main

import "fmt"

func somme(nombres ...int) int {
	total := 0
	for _, n := range nombres {
		total += n
	}
	return total
}

func main() {
	fmt.Println(somme())
	fmt.Println(somme(4, 8, 15))
	notes := []int{12, 16, 9}
	fmt.Println(somme(notes...)) // « déplie » une slice existante
}
```

```text
0
27
37
```

`fmt.Println` lui-même est variadique : c'est pourquoi il accepte autant d'arguments que vous voulez.

## Les fonctions sont des valeurs

Une fonction peut être rangée dans une variable, passée en argument ou renvoyée par une autre fonction. Son type s'écrit `func(paramètres) retour`.

```go
package main

import "fmt"

func appliquer(f func(int) int, valeurs ...int) {
	for _, v := range valeurs {
		fmt.Print(f(v), " ")
	}
	fmt.Println()
}

func main() {
	double := func(n int) int { return n * 2 } // fonction anonyme
	appliquer(double, 1, 2, 3)
	appliquer(func(n int) int { return n * n }, 1, 2, 3)
}
```

```text
2 4 6
1 4 9
```

## Les fermetures (*closures*)

Une fonction anonyme peut **capturer** les variables qui l'entourent et les conserver d'un appel à l'autre : c'est une **fermeture**.

```go
package main

import "fmt"

func nouveauCompteur() func() int {
	n := 0
	return func() int {
		n++
		return n
	}
}

func main() {
	tickets := nouveauCompteur()
	fmt.Println(tickets(), tickets(), tickets())

	autre := nouveauCompteur() // un compteur indépendant
	fmt.Println(autre())
}
```

```text
1 2 3
1
```

Chaque appel à `nouveauCompteur` crée une nouvelle variable `n`, propre à la fonction renvoyée.

## Passage par valeur

En Go, les arguments sont **copiés** : modifier un paramètre ne change pas la variable de l'appelant.

```go
package main

import "fmt"

func augmenter(n int) {
	n += 10
}

func main() {
	x := 5
	augmenter(x)
	fmt.Println(x)
}
```

```text
5
```

Pour qu'une fonction modifie une variable de l'appelant, on lui passe un **pointeur** (module 3) ou, plus simplement, on **renvoie** la nouvelle valeur.

## À retenir

- `func nom(a, b int) (int, error)` : paramètres typés, retours après les parenthèses.
- Plusieurs valeurs de retour ; `_` pour en ignorer une.
- `...T` pour un nombre variable d'arguments ; `liste...` pour déplier une slice.
- Les fonctions sont des valeurs ; une fermeture capture ses variables.
- Les arguments sont passés **par copie**.

## Exercices

### Exercice 1 — Pair ou impair

Écrivez `estPair(n int) bool` et affichez le résultat pour 4 et 7.

```solution-go
package main

import "fmt"

func estPair(n int) bool {
	return n%2 == 0
}

func main() {
	fmt.Println(estPair(4), estPair(7))
}
```

```text
true false
```

### Exercice 2 — Moyenne variadique

Écrivez `moyenne(notes ...float64) float64` qui renvoie `0` si aucune note n'est fournie. Affichez la moyenne de 12, 15 et 9 avec deux décimales, puis la moyenne sans argument.

```solution-go
package main

import "fmt"

func moyenne(notes ...float64) float64 {
	if len(notes) == 0 {
		return 0
	}
	total := 0.0
	for _, n := range notes {
		total += n
	}
	return total / float64(len(notes))
}

func main() {
	fmt.Printf("%.2f\n", moyenne(12, 15, 9))
	fmt.Println(moyenne())
}
```

```text
12.00
0
```

`len(notes)` est un `int` : il faut le convertir en `float64` pour diviser.

### Exercice 3 — Générateur de remises

Écrivez `remise(pourcentage float64) func(float64) float64` qui renvoie une fonction appliquant la remise. Créez `soldes := remise(30)` et affichez `soldes(80)`.

```solution-go
package main

import "fmt"

func remise(pourcentage float64) func(float64) float64 {
	return func(prix float64) float64 {
		return prix * (1 - pourcentage/100)
	}
}

func main() {
	soldes := remise(30)
	fmt.Println(soldes(80))
}
```

```text
56
```
"""

M2_L2 = r"""
## Pas d'exceptions : des erreurs comme valeurs

Go n'a pas de mécanisme `try / catch`. Une fonction qui peut échouer renvoie **une erreur comme dernière valeur de retour**. L'appelant la teste immédiatement.

```go
package main

import (
	"fmt"
	"strconv"
)

func main() {
	for _, saisie := range []string{"42", "abc"} {
		n, err := strconv.Atoi(saisie) // convertit un texte en int
		if err != nil {
			fmt.Println("Erreur :", err)
			continue
		}
		fmt.Println("Nombre :", n)
	}
}
```

```text
Nombre : 42
Erreur : strconv.Atoi: parsing "abc": invalid syntax
```

- `error` est un type de la bibliothèque standard : une valeur qui sait se décrire sous forme de texte ;
- `nil` signifie « pas de valeur » : `err == nil` veut dire « aucune erreur » ;
- le motif `if err != nil { … }` est **le** réflexe en Go. On traite l'erreur tout de suite, puis le code « normal » continue sans indentation supplémentaire.

> Ne jamais ignorer une erreur avec `_` sans raison : c'est la source la plus fréquente de bugs silencieux.

## Créer ses propres erreurs

`errors.New` crée une erreur à partir d'un message ; `fmt.Errorf` permet d'y insérer des valeurs.

```go
package main

import (
	"errors"
	"fmt"
)

func diviser(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("division par zéro")
	}
	return a / b, nil
}

func verifierAge(age int) error {
	if age < 0 || age > 130 {
		return fmt.Errorf("âge invalide : %d", age)
	}
	return nil
}

func main() {
	if r, err := diviser(10, 4); err == nil {
		fmt.Println(r)
	}
	if _, err := diviser(1, 0); err != nil {
		fmt.Println(err)
	}
	fmt.Println(verifierAge(200))
	fmt.Println(verifierAge(30))
}
```

```text
2.5
division par zéro
âge invalide : 200
<nil>
```

Conventions : les messages d'erreur commencent par une **minuscule** et ne finissent pas par un point, car ils sont souvent intégrés dans d'autres messages. En cas d'erreur, les autres valeurs renvoyées sont des valeurs zéro (`0`, `""`…), que l'appelant ne doit pas utiliser.

## Propager en ajoutant du contexte

Une fonction qui reçoit une erreur la renvoie généralement à son propre appelant, en **ajoutant du contexte** avec le verbe `%w` (*wrap*, « envelopper ») :

```go
package main

import (
	"fmt"
	"strconv"
)

func lireQuantite(texte string) (int, error) {
	q, err := strconv.Atoi(texte)
	if err != nil {
		return 0, fmt.Errorf("quantité %q : %w", texte, err)
	}
	return q, nil
}

func main() {
	_, err := lireQuantite("dix")
	fmt.Println(err)
}
```

```text
quantité "dix" : strconv.Atoi: parsing "dix": invalid syntax
```

Le message se lit comme une chaîne de causes, de la plus générale à la plus précise.

## Reconnaître une erreur : `errors.Is` et `errors.As`

Pour réagir à une erreur **précise**, on déclare une **erreur sentinelle** (une variable d'erreur exportée) et on la teste avec `errors.Is`, qui fonctionne même si l'erreur a été enveloppée avec `%w` :

```go
package main

import (
	"errors"
	"fmt"
)

var ErrStockInsuffisant = errors.New("stock insuffisant")

func commander(stock, quantite int) error {
	if quantite > stock {
		return fmt.Errorf("commande de %d articles : %w", quantite, ErrStockInsuffisant)
	}
	return nil
}

func main() {
	err := commander(3, 5)
	fmt.Println(err)
	if errors.Is(err, ErrStockInsuffisant) {
		fmt.Println("→ proposer un réapprovisionnement")
	}
}
```

```text
commande de 5 articles : stock insuffisant
→ proposer un réapprovisionnement
```

> Ne comparez pas les messages (`err.Error() == "stock insuffisant"`) : ils peuvent changer. Comparez avec `errors.Is`.

Une erreur peut aussi être un **type personnalisé** portant des informations. Il suffit qu'il possède une méthode `Error() string` (les méthodes sont détaillées au module 3). `errors.As` retrouve alors l'erreur de ce type dans la chaîne :

```go
package main

import (
	"errors"
	"fmt"
)

type ErreurChamp struct {
	Champ   string
	Message string
}

func (e *ErreurChamp) Error() string {
	return e.Champ + " : " + e.Message
}

func valider(email string) error {
	if email == "" {
		return &ErreurChamp{Champ: "email", Message: "obligatoire"}
	}
	return nil
}

func main() {
	err := fmt.Errorf("inscription refusée : %w", valider(""))
	var ec *ErreurChamp
	if errors.As(err, &ec) {
		fmt.Println("Champ en erreur :", ec.Champ)
	}
	fmt.Println(err)
}
```

```text
Champ en erreur : email
inscription refusée : email : obligatoire
```

## `defer` : exécuter à la fin

`defer` programme un appel qui s'exécutera **à la sortie de la fonction**, quelle que soit la façon dont elle se termine. Les appels différés s'exécutent dans l'**ordre inverse** de leur déclaration.

```go
package main

import "fmt"

func main() {
	fmt.Println("début")
	defer fmt.Println("nettoyage 1")
	defer fmt.Println("nettoyage 2")
	fmt.Println("fin du travail")
}
```

```text
début
fin du travail
nettoyage 2
nettoyage 1
```

L'usage typique : libérer une ressource juste après l'avoir obtenue, pour ne pas l'oublier. Par exemple `f, err := os.Open(nom)`, on teste `err`, puis `defer f.Close()`.

## `panic` : les erreurs de programmation

Certaines erreurs ne sont pas prévues par le programme : accès hors d'une liste, division entière par zéro… Go déclenche alors une **panique** (`panic`) qui arrête le programme avec un message et la pile d'appels :

```go
package main

import "fmt"

func main() {
	notes := []int{12, 15, 9}
	i := 5
	fmt.Println(notes[i])
}
```

```text
panic: runtime error: index out of range [5] with length 3
```

`panic` signale un **bug**, pas une situation normale. Pour les erreurs attendues (saisie invalide, fichier absent, réseau indisponible), renvoyez une `error`. La fonction `recover`, appelée dans un `defer`, permet d'intercepter une panique ; on la réserve à des cas particuliers, comme empêcher un serveur de s'arrêter à cause d'une seule requête (le serveur HTTP standard le fait déjà).

## À retenir

- Une fonction qui peut échouer renvoie `(résultat, error)` ; `nil` = pas d'erreur.
- Réflexe : `if err != nil { return …, err }` ou traiter l'erreur immédiatement.
- `errors.New`, `fmt.Errorf("contexte : %w", err)` pour envelopper.
- `errors.Is` (erreur sentinelle) et `errors.As` (type d'erreur) plutôt que comparer des textes.
- `defer` pour le nettoyage (ordre inverse) ; `panic` pour les bugs seulement.

## Exercices

### Exercice 1 — Lire un âge

Écrivez `lireAge(texte string) (int, error)` qui convertit le texte et renvoie une erreur si la conversion échoue ou si l'âge n'est pas entre 0 et 130. Testez avec `"34"`, `"-2"` et `"trente"`.

```solution-go
package main

import (
	"fmt"
	"strconv"
)

func lireAge(texte string) (int, error) {
	age, err := strconv.Atoi(texte)
	if err != nil {
		return 0, fmt.Errorf("âge %q : %w", texte, err)
	}
	if age < 0 || age > 130 {
		return 0, fmt.Errorf("âge hors limites : %d", age)
	}
	return age, nil
}

func main() {
	for _, t := range []string{"34", "-2", "trente"} {
		age, err := lireAge(t)
		if err != nil {
			fmt.Println("Erreur :", err)
			continue
		}
		fmt.Println("Âge :", age)
	}
}
```

```text
Âge : 34
Erreur : âge hors limites : -2
Erreur : âge "trente" : strconv.Atoi: parsing "trente": invalid syntax
```

### Exercice 2 — Retrait bancaire

Déclarez `ErrSoldeInsuffisant`, puis `retirer(solde, montant float64) (float64, error)` qui renvoie le nouveau solde, ou une erreur enveloppée si le montant dépasse le solde. Dans `main`, testez un retrait de 50 puis de 500 sur un solde de 120, et affichez `Refusé : solde insuffisant` grâce à `errors.Is`.

```solution-go
package main

import (
	"errors"
	"fmt"
)

var ErrSoldeInsuffisant = errors.New("solde insuffisant")

func retirer(solde, montant float64) (float64, error) {
	if montant > solde {
		return solde, fmt.Errorf("retrait de %.2f : %w", montant, ErrSoldeInsuffisant)
	}
	return solde - montant, nil
}

func main() {
	solde := 120.0
	for _, m := range []float64{50, 500} {
		nouveau, err := retirer(solde, m)
		if errors.Is(err, ErrSoldeInsuffisant) {
			fmt.Println("Refusé : solde insuffisant")
			continue
		}
		solde = nouveau
		fmt.Printf("Nouveau solde : %.2f\n", solde)
	}
}
```

```text
Nouveau solde : 70.00
Refusé : solde insuffisant
```

### Exercice 3 — Ordre des `defer`

Sans l'exécuter, prédisez l'affichage d'une fonction qui fait `defer fmt.Println("A")`, puis `fmt.Println("B")`, puis `defer fmt.Println("C")`, puis `fmt.Println("D")`.

```solution-text
B
D
C
A
Les instructions normales s'exécutent dans l'ordre (B puis D) ; les appels différés s'exécutent à la sortie de la fonction, dans l'ordre inverse de leur déclaration (C puis A).
```
"""

M2_L3 = r"""
## Paquets et modules

Jusqu'ici, tout tenait dans un seul fichier. Un vrai projet se découpe en **paquets** (*packages*) :

- un **paquet** est un dossier de fichiers `.go` qui commencent tous par la même ligne `package nom` ;
- un **module** (le fichier `go.mod`) regroupe les paquets d'un projet et lui donne un chemin d'import.

Exemple de projet `boutique` :

```text
boutique/
├── go.mod            (module exemple.fr/boutique)
├── main.go           (package main)
└── calcul/
    ├── calcul.go     (package calcul)
    └── calcul_test.go
```

Le paquet `calcul` s'importe avec le chemin du module suivi du dossier : `exemple.fr/boutique/calcul`.

## Écrire un paquet

```go
package calcul

import "math"

// TauxNormal est le taux de TVA appliqué par défaut.
const TauxNormal = 0.2

// PrixTTC renvoie le prix toutes taxes comprises, arrondi au centime.
func PrixTTC(prixHT, taux float64) float64 {
	return arrondir(prixHT * (1 + taux))
}

// arrondir n'est pas exportée : elle n'est utilisable que dans le paquet calcul.
func arrondir(x float64) float64 {
	return math.Round(x*100) / 100
}
```

La règle de **visibilité** de Go est simple :

| Nom | Visibilité |
|---|---|
| commence par une majuscule (`PrixTTC`, `TauxNormal`) | **exporté** : utilisable depuis les autres paquets |
| commence par une minuscule (`arrondir`) | **privé** au paquet |

La même règle s'applique aux types, aux constantes, aux variables et aux champs des structures (module 3). Il n'existe pas de mot-clé `public` ou `private`.

## Utiliser le paquet

Le fichier `main.go`, à la racine du module :

```go
package main

import (
	"fmt"

	"exemple.fr/boutique/calcul"
)

func main() {
	fmt.Println(calcul.PrixTTC(19.99, calcul.TauxNormal))
	fmt.Println(calcul.PrixTTC(10, 0.055))
}
```

```bash
go run .
```

```text
23.99
10.55
```

On appelle une fonction d'un autre paquet en la préfixant du **nom du paquet** (`calcul.PrixTTC`). Les imports de la bibliothèque standard et ceux du projet sont séparés par une ligne vide, une convention que `gofmt` respecte.

> Un dossier nommé `internal` a un rôle particulier : les paquets qu'il contient ne peuvent être importés que par le module (ou le dossier parent) qui le contient. Pratique pour garder du code privé à votre projet.

## Les dépendances externes

Pour utiliser un paquet publié par quelqu'un d'autre, on l'ajoute avec `go get` :

```bash
go get <chemin-du-module>@latest   # ajoute la dépendance (ou @v1.2.3 pour une version précise)
go mod tidy                        # ajoute ce qui manque, retire ce qui ne sert plus
```

`go.mod` liste alors la dépendance et sa version ; le fichier `go.sum` contient les **sommes de contrôle** qui garantissent que le code téléchargé n'a pas été modifié. Ces deux fichiers sont versionnés avec le projet (dans Git).

> La bibliothèque standard couvre déjà beaucoup de besoins (HTTP, JSON, tests…). Avant d'ajouter une dépendance, vérifiez qu'elle est vraiment nécessaire et maintenue.

## Écrire des tests

Go intègre un outil de test. Les tests se placent dans des fichiers terminés par `_test.go`, à côté du code testé, et chaque fonction de test s'appelle `TestXxx(t *testing.T)`.

Le style idiomatique est le **test piloté par une table** (*table-driven test*) : une liste de cas, parcourue par une boucle.

```go
package calcul

import "testing"

func TestPrixTTC(t *testing.T) {
	cas := []struct {
		nom      string
		ht, taux float64
		attendu  float64
	}{
		{"taux normal", 100, 0.2, 120},
		{"taux réduit", 10, 0.055, 10.55},
		{"arrondi", 19.99, 0.2, 23.99},
	}
	for _, c := range cas {
		obtenu := PrixTTC(c.ht, c.taux)
		if obtenu != c.attendu {
			t.Errorf("%s : PrixTTC(%v, %v) = %v, attendu %v", c.nom, c.ht, c.taux, obtenu, c.attendu)
		}
	}
}
```

Comme le fichier de test appartient au paquet `calcul`, il peut aussi tester la fonction privée `arrondir`. On lance les tests de tout le module :

```bash
go test ./...
```

```text
?   	exemple.fr/boutique	[no test files]
ok  	exemple.fr/boutique/calcul	0.002s
```

La durée affichée varie d'une exécution à l'autre. En cas d'échec, Go affiche `--- FAIL: TestPrixTTC` suivi des messages de `t.Errorf`, et la commande se termine en erreur. Options utiles : `go test -v` (détail de chaque test), `go test -run PrixTTC` (seulement les tests dont le nom correspond), `go test -cover` (taux de couverture du code).

`t.Errorf` signale l'échec et continue ; `t.Fatalf` signale l'échec et arrête le test immédiatement.

> Comparer des décimaux avec `!=` est risqué en général à cause des arrondis. Ici, c'est sûr parce que `PrixTTC` arrondit au centime et que les valeurs attendues sont écrites de la même façon ; sinon, on compare avec une tolérance (`math.Abs(a-b) < 1e-9`).

## Organiser un petit projet

Quelques conventions simples :

- noms de paquets **courts, en minuscules, sans tiret ni majuscule** (`calcul`, `stockage`) ;
- un paquet = une responsabilité ; évitez les paquets fourre-tout comme `utils` ;
- la fonction `main` reste courte : elle lit la configuration et appelle le reste ;
- documentez chaque nom exporté par un commentaire qui commence par ce nom.

## À retenir

- Un paquet = un dossier ; un module = `go.mod` + un chemin d'import.
- Majuscule = exporté, minuscule = privé au paquet.
- `go get` et `go mod tidy` gèrent les dépendances ; `go.sum` garantit leur intégrité.
- Tests dans `*_test.go`, fonctions `TestXxx(t *testing.T)`, style « table de cas ».
- `go test ./...` lance tous les tests du module.

## Exercices

### Exercice 1 — Exporté ou non ?

Dans un paquet `stock`, on trouve : `func Ajouter`, `func calculerRemise`, `const SeuilAlerte`, `var compteur`. Lesquels sont utilisables depuis `main` ?

```solution-text
Ajouter et SeuilAlerte, car leur nom commence par une majuscule.
calculerRemise et compteur commencent par une minuscule : ils sont privés au paquet stock.
```

### Exercice 2 — Un paquet de conversion

Écrivez un paquet `conversion` contenant une fonction exportée `CelsiusVersFahrenheit(c float64) float64` (formule : `c*9/5 + 32`).

```solution-go
package conversion

// CelsiusVersFahrenheit convertit une température de degrés Celsius en degrés Fahrenheit.
func CelsiusVersFahrenheit(c float64) float64 {
	return c*9/5 + 32
}
```

### Exercice 3 — Le test associé

Écrivez `conversion_test.go` avec un test piloté par une table vérifiant 0 → 32, 100 → 212 et -40 → -40.

```solution-go
package conversion

import "testing"

func TestCelsiusVersFahrenheit(t *testing.T) {
	cas := []struct {
		c, attendu float64
	}{
		{0, 32},
		{100, 212},
		{-40, -40},
	}
	for _, x := range cas {
		if obtenu := CelsiusVersFahrenheit(x.c); obtenu != x.attendu {
			t.Errorf("CelsiusVersFahrenheit(%v) = %v, attendu %v", x.c, obtenu, x.attendu)
		}
	}
}
```

`go test ./...` affiche alors `ok` pour le paquet `conversion`.
"""

QUIZ_M1 = [
    ("single", "Quelle combinaison est indispensable pour produire un programme exécutable en Go ?", None,
     ["package app et func start()", "package main et func main()", "import \"fmt\" et func main()", "Un fichier go.sum"], [1],
     "Le paquet main produit un exécutable et sa fonction main est le point d'entrée. L'import de fmt n'est nécessaire que pour afficher."),
    ("single", "Que fait la commande go mod init exemple.fr/meteo ?", None,
     ["Elle télécharge Go", "Elle crée le fichier go.mod qui définit le module exemple.fr/meteo", "Elle compile le programme", "Elle publie le projet sur Internet"], [1],
     "go mod init crée go.mod ; le chemin du module sert de préfixe d'import et n'a pas besoin d'exister en ligne."),
    ("single", "Que se passe-t-il si une fonction déclare x := 3 sans jamais utiliser x ?", None,
     ["Rien, x est ignorée", "Un avertissement s'affiche mais le programme s'exécute", "La compilation échoue (declared and not used)", "x vaut 0"], [2],
     "Go considère une variable locale inutilisée comme une erreur de compilation, tout comme un import inutilisé."),
    ("single", "Que vaut 7 / 2 lorsque les deux opérandes sont des int ?", None,
     ["3.5", "3", "4", "Une erreur de compilation"], [1],
     "Entre deux entiers, / est une division entière : la partie décimale est perdue. Il faut un float64 pour obtenir 3.5."),
    ("single", "Quelle est la valeur d'une variable déclarée par var s string ?", None,
     ["nil", "undefined", "\"\" (chaîne vide)", "\" \" (un espace)"], [2],
     "Toute variable reçoit la valeur zéro de son type : \"\" pour une chaîne, 0 pour un nombre, false pour un booléen."),
    ("single", "Que vaut len(\"été\") ?", None,
     ["3", "5", "6", "2"], [1],
     "len compte les octets : chaque é occupe 2 octets en UTF-8, donc 2 + 1 + 2 = 5. utf8.RuneCountInString renverrait 3."),
    ("multiple", "Parmi ces affirmations sur les boucles et conditions en Go, lesquelles sont exactes ?", None,
     ["for est le seul mot-clé de boucle.", "Les accolades d'un if sont obligatoires.", "Un case de switch doit se terminer par break.", "if n { … } est valide si n est un int non nul."], [0, 1],
     "Go n'a que for, et les accolades sont obligatoires. Chaque case de switch s'arrête seul, sans break, et la condition d'un if doit être un booléen."),
    ("single", "Quel verbe de Printf affiche un décimal avec deux chiffres après la virgule ?", None,
     ["%d", "%v", "%.2f", "%2d"], [2],
     "%.2f formate un nombre décimal avec 2 décimales ; %d est réservé aux entiers et %v utilise le format par défaut."),
    ("single", "Avec quantite := 3 (int) et prix := 9.5 (float64), quelle expression compile ?", None,
     ["quantite * prix", "float64(quantite) * prix", "quantite * int(prix) * 1.0 + prix", "(quantite * prix).(float64)"], [1],
     "Go ne mélange jamais deux types automatiquement : il faut convertir explicitement l'int en float64 avec float64(quantite)."),
    ("true_false", "Dans if total := calculer(); total > 100 { … }, la variable total reste utilisable après le if.", None,
     ["Vrai", "Faux"], [1],
     "Une variable déclarée dans l'instruction d'initialisation d'un if n'existe que dans ce if et ses branches else."),
]

QUIZ_M2 = [
    ("single", "Quelle signature suit la convention Go pour une fonction qui peut échouer ?", None,
     ["func lire() error, int", "func lire() (int, error)", "func lire() throws error", "func lire() int ? error"], [1],
     "Par convention, l'erreur est la dernière valeur de retour : (résultat, error)."),
    ("single", "Que signifie err == nil après un appel ?", None,
     ["Une erreur inconnue s'est produite", "L'appel a réussi : il n'y a pas d'erreur", "Le résultat est vide", "Le programme va s'arrêter"], [1],
     "nil représente l'absence de valeur : une erreur nil signifie que tout s'est bien passé."),
    ("single", "Qu'affiche ce programme ?", "q, r := division(17, 5) // renvoie a / b, a % b\nfmt.Println(q, r)",
     ["3.4 0", "3 2", "2 3", "17 5"], [1],
     "17 = 5 × 3 + 2 : la fonction renvoie le quotient entier 3 et le reste 2."),
    ("single", "À quoi sert le verbe %w dans fmt.Errorf(\"lecture : %w\", err) ?", None,
     ["À afficher l'erreur en gras", "À envelopper err pour que errors.Is et errors.As puissent la retrouver", "À ignorer l'erreur", "À convertir l'erreur en entier"], [1],
     "%w enveloppe l'erreur d'origine tout en ajoutant du contexte ; errors.Is et errors.As savent la retrouver dans la chaîne."),
    ("single", "Comment tester si une erreur (éventuellement enveloppée) est ErrStockInsuffisant ?", None,
     ["err == \"stock insuffisant\"", "errors.Is(err, ErrStockInsuffisant)", "err.Error() == ErrStockInsuffisant", "strings.Contains(err, \"stock\")"], [1],
     "errors.Is parcourt la chaîne des erreurs enveloppées ; comparer des textes est fragile."),
    ("single", "Dans quel ordre s'exécutent defer fmt.Println(1) puis defer fmt.Println(2) ?", None,
     ["1 puis 2", "2 puis 1", "Dans un ordre aléatoire", "Seul le dernier s'exécute"], [1],
     "Les appels différés s'exécutent à la sortie de la fonction, dans l'ordre inverse de leur déclaration (pile)."),
    ("multiple", "Quelles affirmations sur les fonctions Go sont exactes ?", None,
     ["Une fonction peut renvoyer plusieurs valeurs.", "Les arguments sont passés par copie.", "Une fonction peut être stockée dans une variable.", "Un paramètre int modifié dans la fonction change la variable de l'appelant."], [0, 1, 2],
     "Les arguments sont copiés : modifier un paramètre int ne change pas la variable de l'appelant. Les trois autres affirmations sont exactes."),
    ("single", "Que renvoie un appel à une fonction variadique somme(nombres ...int) sans argument, si elle additionne les éléments de nombres ?", None,
     ["Une erreur", "nil", "0", "Une panique"], [2],
     "Sans argument, nombres est une slice vide : la boucle ne s'exécute pas et le total reste à 0."),
    ("single", "Dans un paquet, quelle fonction est utilisable depuis un autre paquet ?", None,
     ["calculerTotal", "_CalculerTotal", "CalculerTotal", "calculer_total"], [2],
     "Seuls les noms commençant par une majuscule sont exportés."),
    ("single", "Comment doit s'appeler une fonction de test exécutée par go test ?", None,
     ["testPrix(t *testing.T) dans prix.go", "TestPrix(t *testing.T) dans un fichier se terminant par _test.go", "Prix_test() dans test.go", "TestPrix() sans paramètre dans main.go"], [1],
     "go test cherche les fonctions TestXxx(t *testing.T) dans les fichiers *_test.go."),
]

MODULES = [
    {
        "position": 1,
        "title": "Bases et outils",
        "description": "Installer Go, créer un module, compiler, puis variables, types, conditions et boucles.",
        "status": "published",
        "lessons": [
            ("decouvrir-go", "Découvrir Go et ses outils",
             "Le langage, go mod init, go run, go build et la mise en forme imposée.", M1_L1, 30),
            ("variables-types", "Variables, types et affichage",
             ":=, valeurs zéro, conversions explicites, Printf et chaînes UTF-8.", M1_L2, 40),
            ("conditions-boucles", "Conditions et boucles",
             "if avec initialisation, la boucle for sous toutes ses formes, range et switch.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Bases et outils", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Fonctions, erreurs et paquets",
        "description": "Écrire des fonctions, gérer les erreurs à la manière de Go, organiser et tester son code.",
        "status": "published",
        "lessons": [
            ("fonctions", "Les fonctions",
             "Retours multiples, fonctions variadiques, fonctions comme valeurs et fermetures.", M2_L1, 40),
            ("erreurs", "Gérer les erreurs",
             "Le type error, l'enveloppement avec %w, errors.Is et errors.As, defer et panic.", M2_L2, 40),
            ("paquets-tests", "Paquets, modules et tests",
             "Découper un projet, visibilité, dépendances et tests pilotés par une table.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Fonctions, erreurs et paquets", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Slices, maps, structures et interfaces",
        "description": "Organiser les données avec les slices, les maps et les structures, puis les méthodes et les interfaces.",
        "status": "published",
        "lessons": [
            ("tableaux-slices", "Tableaux et slices",
             "Tableaux de taille fixe, slices, append, découpage, copy et paquet slices.", _m35.M3_L1, 40),
            ("maps-structures", "Maps, structures et pointeurs",
             "Dictionnaires clé-valeur, ordre de parcours, structures et pointeurs.", _m35.M3_L2, 40),
            ("methodes-interfaces", "Méthodes et interfaces",
             "Récepteurs valeur et pointeur, interfaces implicites, Stringer et switch de types.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Slices, maps, structures et interfaces", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "La concurrence",
        "description": "Lancer des goroutines, les synchroniser, communiquer par canaux et éviter les accès concurrents.",
        "status": "published",
        "lessons": [
            ("goroutines", "Goroutines et synchronisation",
             "Le mot-clé go, sync.WaitGroup, accès concurrents et sync.Mutex.", _m35.M4_L1, 40),
            ("canaux", "Les canaux",
             "Envoyer et recevoir, canaux tamponnés, close, range, select et pipelines.", _m35.M4_L2, 40),
            ("concurrence-pratique", "La concurrence en pratique",
             "Groupe de travailleurs, délais avec context, collecte des erreurs.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — La concurrence", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Construire une API HTTP",
        "description": "Manipuler du JSON, écrire un serveur HTTP avec net/http et réaliser une petite API complète.",
        "status": "published",
        "lessons": [
            ("json", "Le format JSON",
             "encoding/json, étiquettes de champs, encodage et décodage, erreurs.", _m35.M5_L1, 40),
            ("serveur-http", "Un serveur HTTP avec net/http",
             "Gestionnaires, routage par méthode et chemin, codes de statut et tests avec httptest.", _m35.M5_L2, 40),
            ("mini-projet-api", "Mini-projet : une API de tâches",
             "Une API complète : structures, maps, mutex, JSON, erreurs HTTP et tests.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Construire une API HTTP", _m35.QUIZ_M5),
    },
]
