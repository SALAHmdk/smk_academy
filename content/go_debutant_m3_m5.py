"""Modules 3 à 5 de « Go pour débutants » (importé par content/go_debutant.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Slices, maps, structures et interfaces
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Les tableaux : une taille fixe

Un **tableau** (*array*) contient un nombre **fixe** d'éléments du même type. La taille fait partie du type : `[3]int` et `[4]int` sont deux types différents.

```go
package main

import "fmt"

func main() {
	var jours [3]string
	jours[0] = "lundi"
	notes := [4]int{12, 15, 9, 18}
	fmt.Println(len(notes), notes[1])
	fmt.Println(jours)

	copie := notes // un tableau est copié en entier
	copie[0] = 0
	fmt.Println(notes[0], copie[0])
}
```

```text
4 15
[lundi  ]
12 0
```

Les cases non remplies reçoivent la valeur zéro (ici des chaînes vides). Les positions commencent à **0**, et un accès hors limites provoque une panique.

En pratique, on utilise rarement les tableaux directement : on leur préfère les **slices**.

## Les slices : des listes dynamiques

Une **slice** (*tranche*) est une vue sur un tableau, dont la longueur peut varier. Son type s'écrit `[]T`, sans taille.

```go
package main

import "fmt"

func main() {
	villes := []string{"Paris", "Lyon"}
	villes = append(villes, "Lille", "Nantes")
	fmt.Println(villes, len(villes))
	fmt.Println(villes[0], villes[len(villes)-1])

	var vide []int // valeur zéro d'une slice : nil, de longueur 0
	fmt.Println(vide == nil, len(vide))
	vide = append(vide, 7)
	fmt.Println(vide)
}
```

```text
[Paris Lyon Lille Nantes] 4
Paris Nantes
true 0
[7]
```

- `append` ajoute un ou plusieurs éléments et **renvoie** la nouvelle slice : il faut toujours réaffecter le résultat (`s = append(s, x)`) ;
- `len(s)` donne la longueur ;
- une slice `nil` se comporte comme une slice vide : on peut la parcourir et y ajouter des éléments.

## Créer une slice avec `make`

`make([]T, longueur, capacité)` crée une slice d'une longueur donnée, remplie de valeurs zéro. La **capacité** (`cap`) est la taille du tableau sous-jacent : tant qu'elle suffit, `append` n'a pas besoin de réallouer de la mémoire.

```go
package main

import "fmt"

func main() {
	scores := make([]int, 3)
	scores[1] = 42
	fmt.Println(scores, len(scores), cap(scores))

	resultats := make([]string, 0, 10) // vide, mais place réservée pour 10 éléments
	resultats = append(resultats, "ok")
	fmt.Println(len(resultats), cap(resultats))
}
```

```text
[0 42 0] 3 3
1 10
```

Réserver la capacité est une optimisation utile quand on connaît le nombre d'éléments à l'avance ; ce n'est jamais obligatoire.

## Découper une slice

L'expression `s[début:fin]` donne les éléments de `début` (inclus) à `fin` (exclu). Chaque borne peut être omise.

```go
package main

import "fmt"

func main() {
	lettres := []string{"a", "b", "c", "d", "e"}
	fmt.Println(lettres[1:3], lettres[:2], lettres[3:])

	debut := lettres[:2]
	debut[0] = "Z" // modifie aussi lettres !
	fmt.Println(lettres)
}
```

```text
[b c] [a b] [d e]
[Z b c d e]
```

> Piège important : une sous-slice **partage** le tableau de l'originale. Modifier l'une modifie l'autre. Pour obtenir une copie indépendante, utilisez `copy` ou `slices.Clone`.

```go
package main

import (
	"fmt"
	"slices"
)

func main() {
	original := []int{1, 2, 3}

	copie1 := make([]int, len(original))
	copy(copie1, original) // copy(destination, source)
	copie2 := slices.Clone(original)

	copie1[0] = 100
	copie2[0] = 200
	fmt.Println(original, copie1, copie2)
}
```

```text
[1 2 3] [100 2 3] [200 2 3]
```

## Parcourir une slice

`range` donne l'**indice** et une **copie** de chaque élément :

```go
package main

import "fmt"

func main() {
	notes := []float64{12, 15.5, 9}
	total := 0.0
	for i, n := range notes {
		fmt.Printf("note %d : %.1f\n", i+1, n)
		total += n
	}
	fmt.Printf("moyenne : %.2f\n", total/float64(len(notes)))
}
```

```text
note 1 : 12.0
note 2 : 15.5
note 3 : 9.0
moyenne : 12.17
```

Comme `n` est une copie, écrire `n = 0` dans la boucle ne modifie pas la slice. Pour modifier les éléments, passez par l'indice : `notes[i] = 0`.

Pour **filtrer**, la méthode idiomatique est de construire une nouvelle slice :

```go
package main

import "fmt"

func main() {
	temperatures := []int{18, 26, 31, 22, 27}
	var chaudes []int
	for _, t := range temperatures {
		if t >= 25 {
			chaudes = append(chaudes, t)
		}
	}
	fmt.Println(chaudes)
}
```

```text
[26 31 27]
```

## Le paquet `slices`

Depuis Go 1.21, le paquet `slices` de la bibliothèque standard fournit les opérations courantes :

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
)

func main() {
	nombres := []int{42, 7, 19, 3}
	slices.Sort(nombres) // trie sur place
	fmt.Println(nombres)
	fmt.Println(slices.Contains(nombres, 19), slices.Index(nombres, 42))
	fmt.Println(slices.Max(nombres), slices.Min(nombres))

	mots := []string{"programmation", "go", "slice"}
	slices.SortFunc(mots, func(a, b string) int {
		return cmp.Compare(len(a), len(b)) // tri par longueur
	})
	fmt.Println(mots)
}
```

```text
[3 7 19 42]
true 3
42 3
[go slice programmation]
```

`slices.SortFunc` reçoit une fonction de comparaison qui renvoie un nombre négatif, zéro ou positif ; `cmp.Compare` l'écrit pour vous.

## Slices et chaînes

Le paquet `strings` convertit facilement entre chaînes et slices :

```go
package main

import (
	"fmt"
	"strings"
)

func main() {
	csv := "Paris;Lyon;Lille"
	villes := strings.Split(csv, ";")
	fmt.Println(len(villes), villes[2])
	fmt.Println(strings.Join(villes, " - "))
	fmt.Println(strings.Fields("  trois   mots  ici "))
}
```

```text
3 Lille
Paris - Lyon - Lille
[trois mots ici]
```

`strings.Fields` découpe selon les espaces, quel que soit leur nombre.

## À retenir

- Tableau `[n]T` : taille fixe, copié en entier. Slice `[]T` : taille variable, la plus utilisée.
- `s = append(s, x)` : toujours réaffecter le résultat.
- `s[a:b]` partage la mémoire de `s` ; `copy` ou `slices.Clone` pour une copie indépendante.
- `range` donne l'indice et une copie de l'élément.
- Paquet `slices` : `Sort`, `SortFunc`, `Contains`, `Index`, `Max`, `Min`.

## Exercices

### Exercice 1 — Statistiques

Avec `ventes := []int{120, 45, 300, 80}`, affichez le total et la meilleure vente (sans utiliser `slices.Max`).

```solution-go
package main

import "fmt"

func main() {
	ventes := []int{120, 45, 300, 80}
	total, meilleure := 0, ventes[0]
	for _, v := range ventes {
		total += v
		if v > meilleure {
			meilleure = v
		}
	}
	fmt.Println("Total :", total, "Meilleure :", meilleure)
}
```

```text
Total : 545 Meilleure : 300
```

### Exercice 2 — Filtrer les pairs

Écrivez `pairs(nombres []int) []int` qui renvoie une nouvelle slice ne contenant que les nombres pairs. Testez avec `1` à `10`.

```solution-go
package main

import "fmt"

func pairs(nombres []int) []int {
	var res []int
	for _, n := range nombres {
		if n%2 == 0 {
			res = append(res, n)
		}
	}
	return res
}

func main() {
	fmt.Println(pairs([]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}))
}
```

```text
[2 4 6 8 10]
```

### Exercice 3 — Inverser les mots

Affichez les mots de la phrase `"Go est simple et rapide"` dans l'ordre inverse, séparés par un espace (`strings.Fields`, `slices.Reverse`, `strings.Join`).

```solution-go
package main

import (
	"fmt"
	"slices"
	"strings"
)

func main() {
	mots := strings.Fields("Go est simple et rapide")
	slices.Reverse(mots)
	fmt.Println(strings.Join(mots, " "))
}
```

```text
rapide et simple est Go
```
"""

M3_L2 = r"""
## Les maps : associer des clés à des valeurs

Une **map** associe des **clés** uniques à des **valeurs**, comme un dictionnaire. Son type s'écrit `map[TypeClé]TypeValeur`.

```go
package main

import "fmt"

func main() {
	stock := map[string]int{
		"pommes": 12,
		"poires": 0,
	}
	stock["kiwis"] = 30 // ajout (ou modification si la clé existe)
	fmt.Println(stock["pommes"], stock["bananes"])

	q, ok := stock["poires"]
	fmt.Println(q, ok)
	_, ok = stock["bananes"]
	fmt.Println(ok)

	delete(stock, "poires")
	fmt.Println(len(stock))
}
```

```text
12 0
0 true
false
2
```

- lire une clé absente renvoie la **valeur zéro** (`0` pour `bananes`), sans erreur ;
- la forme `valeur, ok := m[clé]` (*comma ok*) distingue « absent » de « présent avec la valeur zéro » : `poires` vaut 0 mais existe ;
- `delete(m, clé)` supprime une entrée ; `len(m)` donne le nombre d'entrées.

> Une map déclarée par `var m map[string]int` vaut `nil` : on peut la lire, mais **écrire dedans provoque une panique**. Créez-la toujours avec un littéral `map[string]int{}` ou avec `make(map[string]int)`.

```go
package main

func main() {
	var m map[string]int
	m["a"] = 1
}
```

```text
panic: assignment to entry in nil map
```

## L'ordre de parcours n'est pas garanti

`range` parcourt une map dans un **ordre non spécifié**, qui peut changer d'une exécution à l'autre. Pour un affichage stable, on **trie les clés** :

```go
package main

import (
	"fmt"
	"slices"
)

func main() {
	capitales := map[string]string{"Italie": "Rome", "Espagne": "Madrid", "Belgique": "Bruxelles"}

	cles := make([]string, 0, len(capitales))
	for pays := range capitales {
		cles = append(cles, pays)
	}
	slices.Sort(cles)
	for _, pays := range cles {
		fmt.Printf("%s → %s\n", pays, capitales[pays])
	}
}
```

```text
Belgique → Bruxelles
Espagne → Madrid
Italie → Rome
```

Depuis Go 1.23, la même chose s'écrit en une ligne : `cles := slices.Sorted(maps.Keys(capitales))` (paquets `slices` et `maps`). Notez aussi que `fmt.Println(m)` affiche toujours une map avec ses clés triées : pratique pour déboguer.

## Exemple : compter des mots

Le schéma « map de compteurs » est très courant :

```go
package main

import (
	"fmt"
	"maps"
	"slices"
	"strings"
)

func main() {
	texte := "le chat voit le chien et le chat fuit"
	compte := map[string]int{}
	for _, mot := range strings.Fields(texte) {
		compte[mot]++ // une clé absente vaut 0 : pas besoin de l'initialiser
	}
	for _, mot := range slices.Sorted(maps.Keys(compte)) {
		fmt.Println(mot, compte[mot])
	}
}
```

```text
chat 2
chien 1
et 1
fuit 1
le 3
voit 1
```

## Les structures

Une **structure** (*struct*) regroupe plusieurs champs nommés, de types éventuellement différents. On définit un nouveau type avec `type` :

```go
package main

import "fmt"

type Etudiant struct {
	Nom   string
	Age   int
	Notes []float64
}

func main() {
	e := Etudiant{Nom: "Amina", Age: 22}
	e.Notes = append(e.Notes, 15, 17)
	fmt.Println(e.Nom, len(e.Notes))
	fmt.Printf("%v\n%+v\n", e, e)

	var vide Etudiant // tous les champs à leur valeur zéro
	fmt.Printf("%+v\n", vide)
}
```

```text
Amina 2
{Amina 22 [15 17]}
{Nom:Amina Age:22 Notes:[15 17]}
{Nom: Age:0 Notes:[]}
```

- on crée une valeur avec un **littéral** `Type{Champ: valeur}` ; les champs omis prennent leur valeur zéro ;
- on accède aux champs avec le point : `e.Nom` ;
- `%+v` affiche le nom des champs, très utile pour déboguer.

Comme pour les fonctions, un champ dont le nom commence par une majuscule est exporté.

## Slices de structures

```go
package main

import "fmt"

type Produit struct {
	Nom  string
	Prix float64
	Qte  int
}

func main() {
	panier := []Produit{
		{Nom: "Clavier", Prix: 49.9, Qte: 1},
		{Nom: "Câble", Prix: 7.5, Qte: 3},
	}
	total := 0.0
	for _, p := range panier {
		total += p.Prix * float64(p.Qte)
	}
	fmt.Printf("Total : %.2f €\n", total)

	for i := range panier {
		panier[i].Prix *= 0.9 // modification via l'indice
	}
	fmt.Printf("%.2f %.2f\n", panier[0].Prix, panier[1].Prix)
}
```

```text
Total : 72.40 €
44.91 6.75
```

Dans un littéral de slice, le nom du type peut être omis pour chaque élément (`{Nom: …}` au lieu de `Produit{Nom: …}`).

## Les pointeurs

Une structure, comme un entier, est **copiée** quand on l'affecte ou qu'on la passe à une fonction. Pour qu'une fonction modifie l'original, on lui transmet son **adresse** : un **pointeur**.

- `&x` donne l'adresse de `x` (un pointeur de type `*T`) ;
- `*p` désigne la valeur pointée par `p`.

```go
package main

import "fmt"

type Compte struct {
	Titulaire string
	Solde     float64
}

func crediterCopie(c Compte, montant float64) {
	c.Solde += montant // modifie une copie
}

func crediter(c *Compte, montant float64) {
	c.Solde += montant // modifie l'original
}

func main() {
	x := 10
	p := &x
	*p = 20
	fmt.Println(x)

	compte := Compte{Titulaire: "Lucas", Solde: 100}
	crediterCopie(compte, 50)
	fmt.Println(compte.Solde)
	crediter(&compte, 50)
	fmt.Println(compte.Solde)
}
```

```text
20
100
150
```

Avec un pointeur vers une structure, Go permet d'écrire `c.Solde` au lieu de `(*c).Solde`. La valeur zéro d'un pointeur est `nil` ; accéder à un champ à travers un pointeur `nil` provoque une panique.

| Situation | Choix |
|---|---|
| petite valeur que la fonction ne modifie pas | passer la valeur |
| la fonction doit modifier l'original | passer un pointeur `*T` |
| grosse structure copiée souvent | un pointeur évite la copie |

Les slices et les maps contiennent déjà une référence vers leurs données : une fonction qui reçoit une map peut la modifier sans pointeur.

## À retenir

- `map[K]V` : créer avec `{}` ou `make`, lire avec `v, ok := m[k]`, `delete`, `len`.
- L'ordre de parcours d'une map n'est pas garanti : triez les clés pour un affichage stable.
- `type Nom struct { … }`, littéral `Nom{Champ: v}`, `%+v` pour afficher.
- Structures et tableaux sont copiés ; `&x` et `*T` pour modifier l'original.
- Les champs en majuscule sont exportés.

## Exercices

### Exercice 1 — Inventaire

Avec `inventaire := map[string]int{"vis": 120, "clous": 300, "écrous": 80}`, affichez chaque article par ordre alphabétique, puis le total des pièces.

```solution-go
package main

import (
	"fmt"
	"maps"
	"slices"
)

func main() {
	inventaire := map[string]int{"vis": 120, "clous": 300, "écrous": 80}
	total := 0
	for _, article := range slices.Sorted(maps.Keys(inventaire)) {
		fmt.Println(article, inventaire[article])
		total += inventaire[article]
	}
	fmt.Println("Total :", total)
}
```

```text
clous 300
vis 120
écrous 80
Total : 500
```

Remarquez que `écrous` arrive après `vis` : le tri compare les octets UTF-8, et `é` est codé après toutes les lettres non accentuées. Pour un tri alphabétique tenant compte des accents, il faut une bibliothèque de collation spécialisée.

### Exercice 2 — Livres empruntés

Définissez `type Livre struct { Titre string; Emprunte bool }`. Avec une slice de trois livres dont un emprunté, affichez les titres disponibles.

```solution-go
package main

import "fmt"

type Livre struct {
	Titre    string
	Emprunte bool
}

func main() {
	livres := []Livre{
		{Titre: "Le Petit Prince"},
		{Titre: "Germinal", Emprunte: true},
		{Titre: "Candide"},
	}
	for _, l := range livres {
		if !l.Emprunte {
			fmt.Println(l.Titre)
		}
	}
}
```

```text
Le Petit Prince
Candide
```

### Exercice 3 — Anniversaire

Écrivez `anniversaire(e *Etudiant)` qui augmente l'âge d'un an. Vérifiez sur `Etudiant{Nom: "Sofia", Age: 20}`.

```solution-go
package main

import "fmt"

type Etudiant struct {
	Nom string
	Age int
}

func anniversaire(e *Etudiant) {
	e.Age++
}

func main() {
	s := Etudiant{Nom: "Sofia", Age: 20}
	anniversaire(&s)
	fmt.Println(s.Nom, s.Age)
}
```

```text
Sofia 21
```
"""

M3_L3 = r"""
## Les méthodes

Une **méthode** est une fonction attachée à un type. Le type concerné, appelé **récepteur** (*receiver*), s'écrit entre parenthèses avant le nom :

```go
package main

import "fmt"

type Rectangle struct {
	Largeur, Hauteur float64
}

func (r Rectangle) Aire() float64 {
	return r.Largeur * r.Hauteur
}

func (r Rectangle) Perimetre() float64 {
	return 2 * (r.Largeur + r.Hauteur)
}

func main() {
	r := Rectangle{Largeur: 4, Hauteur: 2.5}
	fmt.Println(r.Aire(), r.Perimetre())
}
```

```text
10 13
```

Go n'a pas de classes : on regroupe données (la structure) et comportements (les méthodes) autour d'un type.

On peut définir des méthodes sur **n'importe quel type nommé** déclaré dans le paquet, pas seulement sur les structures :

```go
package main

import "fmt"

type Celsius float64

func (c Celsius) Fahrenheit() float64 {
	return float64(c)*9/5 + 32
}

func main() {
	t := Celsius(21.5)
	fmt.Println(t.Fahrenheit())
}
```

```text
70.7
```

## Récepteur valeur ou pointeur

Avec un récepteur **valeur** `(r Rectangle)`, la méthode travaille sur une **copie**. Pour modifier l'objet, il faut un récepteur **pointeur** `(c *Compte)` :

```go
package main

import (
	"errors"
	"fmt"
)

var ErrSoldeInsuffisant = errors.New("solde insuffisant")

type Compte struct {
	Titulaire string
	solde     float64 // non exporté : modifiable uniquement par les méthodes du paquet
}

// NouveauCompte crée un compte avec un solde initial.
func NouveauCompte(titulaire string, depot float64) *Compte {
	return &Compte{Titulaire: titulaire, solde: depot}
}

func (c *Compte) Deposer(montant float64) {
	c.solde += montant
}

func (c *Compte) Retirer(montant float64) error {
	if montant > c.solde {
		return ErrSoldeInsuffisant
	}
	c.solde -= montant
	return nil
}

func (c *Compte) Solde() float64 {
	return c.solde
}

func main() {
	c := NouveauCompte("Emma", 100)
	c.Deposer(50)
	if err := c.Retirer(500); err != nil {
		fmt.Println("Retrait refusé :", err)
	}
	fmt.Println(c.Titulaire, c.Solde())
}
```

```text
Retrait refusé : solde insuffisant
Emma 150
```

Plusieurs conventions apparaissent ici :

- une fonction `NouveauXxx` (ou `NewXxx`) joue le rôle de **constructeur** ;
- le champ `solde` est **privé** : le reste du programme doit passer par les méthodes, qui garantissent les règles (pas de solde négatif) ;
- si **une** méthode du type a besoin d'un récepteur pointeur, on utilise un pointeur pour **toutes**, par cohérence.

Go convertit automatiquement : sur une variable `c` de type `Compte`, l'appel `c.Deposer(10)` est compris comme `(&c).Deposer(10)`.

## Les interfaces

Une **interface** décrit un **comportement** : une liste de méthodes. Tout type qui possède ces méthodes **satisfait** l'interface, **sans le déclarer** : il n'y a pas de mot-clé `implements`.

```go
package main

import (
	"fmt"
	"math"
)

type Forme interface {
	Aire() float64
	Perimetre() float64
}

type Rectangle struct{ Largeur, Hauteur float64 }
type Cercle struct{ Rayon float64 }

func (r Rectangle) Aire() float64      { return r.Largeur * r.Hauteur }
func (r Rectangle) Perimetre() float64 { return 2 * (r.Largeur + r.Hauteur) }
func (c Cercle) Aire() float64         { return math.Pi * c.Rayon * c.Rayon }
func (c Cercle) Perimetre() float64    { return 2 * math.Pi * c.Rayon }

func decrire(f Forme) {
	fmt.Printf("%T : aire %.2f, périmètre %.2f\n", f, f.Aire(), f.Perimetre())
}

func main() {
	formes := []Forme{Rectangle{3, 4}, Cercle{1}}
	total := 0.0
	for _, f := range formes {
		decrire(f)
		total += f.Aire()
	}
	fmt.Printf("Aire totale : %.2f\n", total)
}
```

```text
main.Rectangle : aire 12.00, périmètre 14.00
main.Cercle : aire 3.14, périmètre 6.28
Aire totale : 15.14
```

La fonction `decrire` accepte **n'importe quelle** forme : on pourra ajouter un `Triangle` plus tard sans la modifier. C'est le **polymorphisme** à la manière de Go.

> Bonne pratique : des interfaces **petites** (une ou deux méthodes), définies là où elles sont **utilisées**. La bibliothèque standard en est pleine : `error` (méthode `Error() string`), `io.Writer` (méthode `Write`), `fmt.Stringer` (méthode `String() string`).

Attention : si les méthodes ont un récepteur pointeur, c'est le **pointeur** qui satisfait l'interface. Avec `func (c *Compte) …`, il faut placer `&compte` (et non `compte`) dans une variable de type interface.

## `fmt.Stringer` : contrôler l'affichage

Si un type possède une méthode `String() string`, les fonctions de `fmt` l'utilisent pour l'afficher :

```go
package main

import "fmt"

type Duree int // en minutes

func (d Duree) String() string {
	return fmt.Sprintf("%d h %02d", d/60, d%60)
}

func main() {
	film := Duree(135)
	fmt.Println("Durée :", film)
	fmt.Printf("%v | %d\n", film, film)
}
```

```text
Durée : 2 h 15
2 h 15 | 135
```

`%d` affiche la valeur brute, `%v` et `Println` utilisent `String()`.

## Une interface standard : `io.Writer`

`io.Writer` représente « quelque chose où l'on peut écrire » : la sortie standard, un fichier, une connexion réseau, une réponse HTTP (module 5), un tampon en mémoire… Une fonction qui reçoit un `io.Writer` fonctionne avec tous :

```go
package main

import (
	"fmt"
	"io"
	"os"
	"strings"
)

func ecrireRapport(w io.Writer, ventes int) {
	fmt.Fprintf(w, "Ventes du jour : %d\n", ventes)
}

func main() {
	ecrireRapport(os.Stdout, 42) // vers le terminal

	var tampon strings.Builder // vers la mémoire
	ecrireRapport(&tampon, 7)
	fmt.Print("Contenu du tampon : ", tampon.String())
}
```

```text
Ventes du jour : 42
Contenu du tampon : Ventes du jour : 7
```

## L'interface vide, les assertions de type et le `switch` de types

L'interface sans méthode, `interface{}`, s'écrit aussi `any` : **toute** valeur la satisfait. Pour retrouver le type concret, on utilise une **assertion de type** `v.(T)` (forme sûre avec `ok`) ou un **switch de types** :

```go
package main

import "fmt"

func decrire(v any) string {
	switch x := v.(type) {
	case int:
		return fmt.Sprintf("entier %d", x)
	case string:
		return fmt.Sprintf("texte de %d octets", len(x))
	case []int:
		return fmt.Sprintf("slice de %d entiers", len(x))
	default:
		return fmt.Sprintf("type %T non géré", x)
	}
}

func main() {
	for _, v := range []any{42, "Go", []int{1, 2}, 3.5} {
		fmt.Println(decrire(v))
	}

	var v any = "bonjour"
	s, ok := v.(string)
	fmt.Println(s, ok)
	n, ok := v.(int) // pas de panique grâce à ok
	fmt.Println(n, ok)
}
```

```text
entier 42
texte de 2 octets
slice de 2 entiers
type float64 non géré
bonjour true
0 false
```

> Utilisez `any` avec parcimonie : on perd les vérifications du compilateur. Une interface avec des méthodes précises est presque toujours préférable.

## La composition par intégration

Go n'a pas d'héritage. On **intègre** (*embed*) un type dans une structure en l'écrivant sans nom de champ ; ses champs et méthodes deviennent accessibles directement :

```go
package main

import "fmt"

type Personne struct {
	Prenom, Nom string
}

func (p Personne) NomComplet() string {
	return p.Prenom + " " + p.Nom
}

type Employe struct {
	Personne // intégration
	Poste    string
}

func main() {
	e := Employe{Personne: Personne{"Karim", "Benali"}, Poste: "développeur"}
	fmt.Println(e.NomComplet(), "-", e.Poste, "-", e.Prenom)
}
```

```text
Karim Benali - développeur - Karim
```

## À retenir

- Méthode : `func (r Type) Nom()` ; récepteur pointeur `(r *Type)` pour modifier.
- Interface = ensemble de méthodes, satisfaite **implicitement**.
- Petites interfaces : `error`, `fmt.Stringer`, `io.Writer`.
- `any` + switch de types ou assertion `v, ok := x.(T)` pour retrouver le type concret.
- Composition par intégration plutôt qu'héritage.

## Exercices

### Exercice 1 — Afficher une température

Ajoutez au type `Celsius` une méthode `String()` qui affiche la valeur avec une décimale suivie de ` °C`. Affichez `Celsius(19.25)` avec `Println`.

```solution-go
package main

import "fmt"

type Celsius float64

func (c Celsius) String() string {
	return fmt.Sprintf("%.1f °C", float64(c))
}

func main() {
	fmt.Println(Celsius(19.25))
}
```

```text
19.2 °C
```

19.25 n'est pas représentable exactement en binaire ; l'arrondi à une décimale donne ici `19.2`. Pour des montants, on travaille souvent en centimes entiers.

### Exercice 2 — Des animaux

Définissez l'interface `Animal` avec la méthode `Cri() string`, puis les types `Chien` et `Chat`. Parcourez une slice d'animaux et affichez leurs cris.

```solution-go
package main

import "fmt"

type Animal interface {
	Cri() string
}

type Chien struct{}
type Chat struct{}

func (Chien) Cri() string { return "Ouaf" }
func (Chat) Cri() string  { return "Miaou" }

func main() {
	for _, a := range []Animal{Chien{}, Chat{}, Chien{}} {
		fmt.Println(a.Cri())
	}
}
```

```text
Ouaf
Miaou
Ouaf
```

Quand la méthode n'utilise pas le récepteur, on peut omettre son nom : `func (Chien) Cri()`.

### Exercice 3 — Compteur de types

Avec `valeurs := []any{1, "a", 2.5, 3, "b", true}`, comptez les entiers et les chaînes grâce à un switch de types.

```solution-go
package main

import "fmt"

func main() {
	valeurs := []any{1, "a", 2.5, 3, "b", true}
	entiers, chaines := 0, 0
	for _, v := range valeurs {
		switch v.(type) {
		case int:
			entiers++
		case string:
			chaines++
		}
	}
	fmt.Println("entiers :", entiers, "chaînes :", chaines)
}
```

```text
entiers : 2 chaînes : 2
```
"""

# ---------------------------------------------------------------------------
# Module 4 — La concurrence
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Concurrence et parallélisme

Un serveur web reçoit de nombreuses requêtes en même temps ; un outil peut télécharger plusieurs fichiers à la fois. On parle de **concurrence** quand un programme gère plusieurs tâches dont les exécutions se chevauchent, et de **parallélisme** quand elles s'exécutent réellement au même instant sur plusieurs cœurs du processeur. Go facilite la première et profite automatiquement du second.

## Les goroutines

Une **goroutine** est une fonction qui s'exécute de façon concurrente avec le reste du programme. On la lance en plaçant le mot-clé `go` devant un appel :

```go
package main

import "fmt"

func main() {
	go fmt.Println("dans une goroutine")
	fmt.Println("fin de main")
}
```

Ce programme affiche toujours `fin de main`, mais **pas forcément** l'autre message : quand `main` se termine, le programme s'arrête, **sans attendre** les goroutines encore en cours. Il faut donc un moyen d'attendre.

Les goroutines sont très légères (quelques kilo-octets de mémoire au départ) : un programme peut en lancer des milliers. C'est le moteur d'exécution de Go (*runtime*) qui les répartit sur les cœurs disponibles.

## Attendre avec `sync.WaitGroup`

Un `sync.WaitGroup` est un compteur de tâches en cours :

- `wg.Add(1)` avant de lancer une goroutine ;
- `wg.Done()` à la fin de la goroutine (souvent avec `defer`) ;
- `wg.Wait()` bloque jusqu'à ce que le compteur revienne à zéro.

```go
package main

import (
	"fmt"
	"sync"
)

func carre(n int) int {
	return n * n
}

func main() {
	var wg sync.WaitGroup
	resultats := make([]int, 5)

	for i := range 5 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			resultats[i] = carre(i + 1) // chaque goroutine écrit dans SA case
		}()
	}

	wg.Wait()
	fmt.Println(resultats)
}
```

```text
[1 4 9 16 25]
```

Les goroutines se terminent dans un **ordre imprévisible**. Pourtant, le résultat est toujours le même : chacune écrit à un **indice différent** de la slice, puis on n'affiche qu'après `wg.Wait()`. C'est une technique simple pour obtenir un résultat **déterministe**.

> Depuis Go 1.22, chaque tour de boucle a sa propre variable `i` : la fonction anonyme capture donc la bonne valeur. Dans du code plus ancien, vous verrez souvent `go func(i int) { … }(i)` pour la même raison.

## Le gain de temps

Lançons cinq tâches qui attendent chacune 100 millisecondes (pour simuler un appel réseau) :

```go
package main

import (
	"fmt"
	"sync"
	"time"
)

func tacheLente() {
	time.Sleep(100 * time.Millisecond)
}

func main() {
	debut := time.Now()
	var wg sync.WaitGroup
	for range 5 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			tacheLente()
		}()
	}
	wg.Wait()
	duree := time.Since(debut)
	fmt.Println("Moins de 200 ms :", duree < 200*time.Millisecond)
}
```

```text
Moins de 200 ms : true
```

Exécutées l'une après l'autre, les cinq tâches prendraient au moins 500 ms ; en parallèle, un peu plus de 100 ms. (Nous affichons une comparaison plutôt que la durée exacte, qui varie d'une exécution à l'autre.)

## Le danger : les accès concurrents

Que se passe-t-il si plusieurs goroutines modifient **la même variable** ?

```go
package main

import (
	"fmt"
	"sync"
)

func main() {
	compteur := 0
	var wg sync.WaitGroup
	for range 1000 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			compteur++ // lecture + modification + écriture : pas atomique !
		}()
	}
	wg.Wait()
	fmt.Println(compteur) // souvent moins de 1000, et différent à chaque exécution
}
```

`compteur++` se décompose en trois étapes (lire, ajouter 1, écrire). Si deux goroutines lisent la même valeur en même temps, une incrémentation est perdue. C'est une **situation de compétition** (*data race*) : le résultat est imprévisible, et le bug peut rester invisible pendant des mois.

Go fournit un **détecteur** : lancez le programme avec `go run -race .` (ou `go test -race ./...`). En présence d'accès concurrents, il affiche un rapport commençant par `WARNING: DATA RACE`, avec les lignes en cause.

## Protéger une donnée avec `sync.Mutex`

Un **mutex** (*mutual exclusion*) garantit qu'une seule goroutine à la fois exécute la section protégée :

```go
package main

import (
	"fmt"
	"sync"
)

func main() {
	var (
		mu       sync.Mutex
		wg       sync.WaitGroup
		compteur int
	)
	for range 1000 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			mu.Lock()
			compteur++
			mu.Unlock()
		}()
	}
	wg.Wait()
	fmt.Println(compteur)
}
```

```text
1000
```

On regroupe souvent le mutex et la donnée qu'il protège dans une structure, avec des méthodes qui verrouillent :

```go
package main

import (
	"fmt"
	"sync"
)

type Compteur struct {
	mu     sync.Mutex
	valeur map[string]int
}

func (c *Compteur) Incrementer(cle string) {
	c.mu.Lock()
	defer c.mu.Unlock() // déverrouillé même en cas de retour anticipé
	c.valeur[cle]++
}

func main() {
	c := Compteur{valeur: map[string]int{}}
	var wg sync.WaitGroup
	for i := range 300 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			if i%3 == 0 {
				c.Incrementer("oui")
			} else {
				c.Incrementer("non")
			}
		}()
	}
	wg.Wait()
	fmt.Println(c.valeur) // fmt affiche les clés d'une map triées
}
```

```text
map[non:200 oui:100]
```

> Une map n'est **pas** protégée contre les accès concurrents : des écritures simultanées sans verrou peuvent faire planter le programme (`fatal error: concurrent map writes`).

Un `sync.Mutex` ne doit pas être copié après sa première utilisation : c'est pourquoi les méthodes ci-dessus ont un récepteur pointeur. Pour un simple compteur numérique, le paquet `sync/atomic` (`atomic.Int64`, méthodes `Add` et `Load`) est une alternative plus légère.

## À retenir

- `go f()` lance une goroutine ; `main` n'attend pas les goroutines.
- `sync.WaitGroup` : `Add` avant, `Done` à la fin, `Wait` pour attendre.
- L'ordre d'exécution des goroutines est imprévisible : écrire à des indices distincts, ou trier les résultats.
- Plusieurs goroutines qui modifient une même donnée : `sync.Mutex` (ou `sync/atomic`).
- `go run -race` / `go test -race` détectent les accès concurrents.

## Exercices

### Exercice 1 — Longueurs en parallèle

Avec `mots := []string{"go", "goroutine", "canal", "mutex"}`, calculez la longueur de chaque mot dans une goroutine distincte et affichez la slice des longueurs dans l'ordre des mots.

```solution-go
package main

import (
	"fmt"
	"sync"
)

func main() {
	mots := []string{"go", "goroutine", "canal", "mutex"}
	longueurs := make([]int, len(mots))
	var wg sync.WaitGroup
	for i, m := range mots {
		wg.Add(1)
		go func() {
			defer wg.Done()
			longueurs[i] = len(m)
		}()
	}
	wg.Wait()
	fmt.Println(longueurs)
}
```

```text
[2 9 5 5]
```

### Exercice 2 — Somme partagée

Lancez 100 goroutines qui ajoutent chacune leur numéro (0 à 99) à un total commun protégé par un mutex. Affichez le total.

```solution-go
package main

import (
	"fmt"
	"sync"
)

func main() {
	var mu sync.Mutex
	var wg sync.WaitGroup
	total := 0
	for i := range 100 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			mu.Lock()
			total += i
			mu.Unlock()
		}()
	}
	wg.Wait()
	fmt.Println(total)
}
```

```text
4950
```

### Exercice 3 — Diagnostic

Un collègue dit : « Mon programme de comptage concurrent affiche toujours le bon résultat sur mon ordinateur, donc il n'a pas de bug. » Que lui répondez-vous ?

```solution-text
Une situation de compétition peut ne jamais se manifester sur une machine et apparaître ailleurs (autre nombre de cœurs, charge différente, nouvelle version de Go). Un résultat correct ne prouve rien : il faut lancer le programme ou ses tests avec -race, et protéger toute donnée partagée modifiée par plusieurs goroutines (mutex, atomic ou canaux).
```
"""

M4_L2 = r"""
## Communiquer par canaux

Un **canal** (*channel*) est un tuyau typé qui permet à des goroutines d'échanger des valeurs. On le crée avec `make(chan T)` ; la flèche `<-` indique le sens :

- `ch <- v` **envoie** `v` dans le canal ;
- `v := <-ch` **reçoit** une valeur.

```go
package main

import "fmt"

func main() {
	ch := make(chan string)
	go func() {
		ch <- "message de la goroutine"
	}()
	msg := <-ch // attend qu'une valeur arrive
	fmt.Println(msg)
}
```

```text
message de la goroutine
```

Sur un canal **non tamponné** (créé sans capacité), l'envoi **bloque** jusqu'à ce qu'une autre goroutine reçoive, et inversement. L'échange sert donc aussi de **point de rendez-vous** : ici, `main` attend la goroutine sans `WaitGroup`.

> La devise de Go : « Ne communiquez pas en partageant la mémoire ; partagez la mémoire en communiquant. » Plutôt que de protéger une variable commune par un verrou, on peut faire circuler les données dans des canaux.

## L'interblocage (*deadlock*)

Si une goroutine attend un échange qui n'arrivera jamais, elle reste bloquée. Quand **toutes** les goroutines sont bloquées, le programme s'arrête :

```go
package main

import "fmt"

func main() {
	ch := make(chan int)
	ch <- 1 // personne pour recevoir : main bloque pour toujours
	fmt.Println(<-ch)
}
```

```text
fatal error: all goroutines are asleep - deadlock!
```

## Les canaux tamponnés

`make(chan T, n)` crée un canal **tamponné** (*buffered*) de capacité `n` : les envois ne bloquent que lorsque le tampon est plein, les réceptions que lorsqu'il est vide.

```go
package main

import "fmt"

func main() {
	ch := make(chan string, 2)
	ch <- "a"
	ch <- "b" // ne bloque pas : il reste de la place
	fmt.Println(len(ch), cap(ch))
	fmt.Println(<-ch, <-ch) // ordre d'arrivée : premier entré, premier sorti
}
```

```text
2 2
a b
```

Un tampon sert à absorber des écarts de rythme entre producteur et consommateur. Il ne remplace pas la synchronisation : si personne ne lit, le tampon finit par se remplir.

## Fermer un canal et le parcourir

L'émetteur peut **fermer** un canal avec `close(ch)` pour signaler qu'aucune valeur ne suivra. Le récepteur peut alors parcourir le canal avec `range`, qui s'arrête à la fermeture :

```go
package main

import "fmt"

func produire(n int, sortie chan<- int) {
	for i := 1; i <= n; i++ {
		sortie <- i * i
	}
	close(sortie)
}

func main() {
	ch := make(chan int)
	go produire(4, ch)
	for v := range ch {
		fmt.Print(v, " ")
	}
	fmt.Println()

	v, ok := <-ch // réception sur un canal fermé
	fmt.Println(v, ok)
}
```

```text
1 4 9 16
0 false
```

Règles à connaître :

- c'est **l'émetteur** qui ferme, jamais le récepteur ;
- recevoir sur un canal fermé renvoie immédiatement la valeur zéro, et `ok` vaut `false` ;
- envoyer sur un canal fermé provoque une panique ;
- fermer n'est nécessaire que si le récepteur doit savoir que c'est fini (par exemple pour `range`).

Le type `chan<- int` signifie « canal où l'on peut **seulement envoyer** » et `<-chan int` « canal où l'on peut **seulement recevoir** ». Préciser la direction dans les paramètres documente le rôle de chaque fonction, et le compilateur vérifie qu'il est respecté.

## Un pipeline

En chaînant des goroutines par des canaux, on construit un **pipeline** : chaque étape reçoit des valeurs, les transforme et les transmet.

```go
package main

import "fmt"

func generer(nombres ...int) <-chan int {
	sortie := make(chan int)
	go func() {
		for _, n := range nombres {
			sortie <- n
		}
		close(sortie)
	}()
	return sortie
}

func carres(entree <-chan int) <-chan int {
	sortie := make(chan int)
	go func() {
		for n := range entree {
			sortie <- n * n
		}
		close(sortie)
	}()
	return sortie
}

func main() {
	total := 0
	for c := range carres(generer(1, 2, 3, 4)) {
		fmt.Print(c, " ")
		total += c
	}
	fmt.Println("→ total :", total)
}
```

```text
1 4 9 16 → total : 30
```

Chaque fonction lance sa goroutine et **renvoie** un canal en lecture seule : un motif très courant. Avec une seule chaîne de canaux, l'ordre des valeurs est conservé.

## Attendre plusieurs canaux : `select`

`select` attend sur **plusieurs** opérations de canal et exécute la première qui est prête. Combiné à `time.After` (un canal qui reçoit une valeur après un délai), il permet d'imposer une **limite de temps** :

```go
package main

import (
	"fmt"
	"time"
)

func main() {
	reponse := make(chan string, 1)
	go func() {
		time.Sleep(200 * time.Millisecond) // un service lent
		reponse <- "données"
	}()

	select {
	case r := <-reponse:
		fmt.Println("reçu :", r)
	case <-time.After(50 * time.Millisecond):
		fmt.Println("délai dépassé, on continue sans attendre")
	}

	select {
	case r := <-reponse:
		fmt.Println("reçu plus tard :", r)
	case <-time.After(time.Second):
		fmt.Println("toujours rien")
	}
}
```

```text
délai dépassé, on continue sans attendre
reçu plus tard : données
```

Le canal `reponse` a une capacité de 1 : ainsi, même si plus personne ne l'attendait, la goroutine pourrait déposer sa valeur et se terminer au lieu de rester bloquée.

Un `select` avec une branche `default` ne bloque jamais : si aucun canal n'est prêt, `default` s'exécute immédiatement.

## Canal ou mutex ?

| Besoin | Outil conseillé |
|---|---|
| transmettre des données ou des résultats entre goroutines | canal |
| signaler une fin ou une annulation | fermeture d'un canal, `context` (leçon suivante) |
| protéger un état partagé (compteur, cache, map) | `sync.Mutex` |
| attendre la fin d'un groupe de goroutines | `sync.WaitGroup` |

## À retenir

- `make(chan T)` : envoi `ch <- v`, réception `v := <-ch` ; un canal non tamponné synchronise.
- `make(chan T, n)` : canal tamponné de capacité `n`.
- L'émetteur ferme avec `close` ; le récepteur parcourt avec `range` ou teste `v, ok := <-ch`.
- `chan<- T` (envoi seul), `<-chan T` (réception seule).
- `select` attend plusieurs canaux ; `time.After` impose un délai.

## Exercices

### Exercice 1 — Somme reçue

Une goroutine envoie les nombres de 1 à 5 sur un canal puis le ferme ; `main` les additionne avec `range` et affiche le total.

```solution-go
package main

import "fmt"

func main() {
	ch := make(chan int)
	go func() {
		for i := 1; i <= 5; i++ {
			ch <- i
		}
		close(ch)
	}()
	total := 0
	for n := range ch {
		total += n
	}
	fmt.Println(total)
}
```

```text
15
```

### Exercice 2 — Réception non bloquante

Créez un canal tamponné vide de type `chan string`. Avec un `select` muni d'une branche `default`, affichez `aucun message`. Envoyez ensuite `"bonjour"` et refaites le même `select`.

```solution-go
package main

import "fmt"

func lire(ch chan string) {
	select {
	case m := <-ch:
		fmt.Println("message :", m)
	default:
		fmt.Println("aucun message")
	}
}

func main() {
	ch := make(chan string, 1)
	lire(ch)
	ch <- "bonjour"
	lire(ch)
}
```

```text
aucun message
message : bonjour
```

### Exercice 3 — Étape de filtrage

Ajoutez au pipeline une étape `pairs(entree <-chan int) <-chan int` qui ne transmet que les nombres pairs. Affichez les carrés pairs de 1 à 6.

```solution-go
package main

import "fmt"

func generer(max int) <-chan int {
	sortie := make(chan int)
	go func() {
		for i := 1; i <= max; i++ {
			sortie <- i
		}
		close(sortie)
	}()
	return sortie
}

func carres(entree <-chan int) <-chan int {
	sortie := make(chan int)
	go func() {
		for n := range entree {
			sortie <- n * n
		}
		close(sortie)
	}()
	return sortie
}

func pairs(entree <-chan int) <-chan int {
	sortie := make(chan int)
	go func() {
		for n := range entree {
			if n%2 == 0 {
				sortie <- n
			}
		}
		close(sortie)
	}()
	return sortie
}

func main() {
	for v := range pairs(carres(generer(6))) {
		fmt.Print(v, " ")
	}
	fmt.Println()
}
```

```text
4 16 36
```
"""

M4_L3 = r"""
## Un groupe de travailleurs (*worker pool*)

Lancer une goroutine par tâche convient pour quelques dizaines de tâches. Pour des milliers (fichiers à traiter, requêtes à envoyer), on limite le nombre de goroutines actives avec un **groupe de travailleurs** : un nombre fixe de goroutines lisent les tâches dans un canal commun.

```go
package main

import (
	"fmt"
	"slices"
	"sync"
	"time"
)

type Resultat struct {
	Tache  int
	Valeur int
}

func travailleur(taches <-chan int, resultats chan<- Resultat, wg *sync.WaitGroup) {
	defer wg.Done()
	for t := range taches { // s'arrête quand le canal taches est fermé
		time.Sleep(10 * time.Millisecond) // travail simulé
		resultats <- Resultat{Tache: t, Valeur: t * t}
	}
}

func main() {
	taches := make(chan int)
	resultats := make(chan Resultat)
	var wg sync.WaitGroup

	for range 3 { // 3 travailleurs
		wg.Add(1)
		go travailleur(taches, resultats, &wg)
	}

	go func() { // distribue 9 tâches puis ferme le canal
		for t := 1; t <= 9; t++ {
			taches <- t
		}
		close(taches)
	}()

	go func() { // ferme resultats quand tous les travailleurs ont fini
		wg.Wait()
		close(resultats)
	}()

	var tous []Resultat
	for r := range resultats {
		tous = append(tous, r)
	}
	slices.SortFunc(tous, func(a, b Resultat) int { return a.Tache - b.Tache })
	for _, r := range tous {
		fmt.Print(r.Tache, "→", r.Valeur, " ")
	}
	fmt.Println()
}
```

```text
1→1 2→4 3→9 4→16 5→25 6→36 7→49 8→64 9→81
```

Trois points méritent l'attention :

1. le canal `taches` est fermé par **celui qui envoie** ; les travailleurs sortent alors de leur `range` ;
2. une goroutine dédiée attend tous les travailleurs (`wg.Wait()`) puis ferme `resultats`, ce qui termine la boucle de `main` ;
3. les résultats arrivent dans un ordre imprévisible : on les **trie** avant de les afficher.

Le `WaitGroup` est passé par **pointeur** (`*sync.WaitGroup`) : une copie ne servirait à rien.

## Collecter les erreurs

Une goroutine ne peut pas « renvoyer » une erreur à celle qui l'a lancée. On fait donc remonter les erreurs **par un canal**, ou dans une slice protégée. `errors.Join` (Go 1.20) regroupe plusieurs erreurs en une seule :

```go
package main

import (
	"errors"
	"fmt"
	"slices"
	"strings"
	"sync"
)

func verifier(service string) error {
	if strings.HasPrefix(service, "panne") {
		return fmt.Errorf("%s : indisponible", service)
	}
	return nil
}

func main() {
	services := []string{"api", "panne-paiement", "base", "panne-mail"}
	erreurs := make(chan error, len(services)) // assez de place pour toutes les erreurs
	var wg sync.WaitGroup
	for _, s := range services {
		wg.Add(1)
		go func() {
			defer wg.Done()
			if err := verifier(s); err != nil {
				erreurs <- err
			}
		}()
	}
	wg.Wait()
	close(erreurs)

	var messages []string
	for err := range erreurs {
		messages = append(messages, err.Error())
	}
	slices.Sort(messages) // ordre stable pour l'affichage
	fmt.Printf("%d service(s) en erreur\n", len(messages))

	var liste []error
	for _, m := range messages {
		liste = append(liste, errors.New(m))
	}
	fmt.Println(errors.Join(liste...))
}
```

```text
2 service(s) en erreur
panne-mail : indisponible
panne-paiement : indisponible
```

Le canal `erreurs` est tamponné avec une place par service : aucune goroutine ne risque de rester bloquée sur son envoi, même si `main` ne lit qu'après `wg.Wait()`.

## Délais et annulation avec `context`

Le paquet `context` transmet à des fonctions un **signal d'annulation** et une éventuelle **échéance**. Tous les serveurs Go l'utilisent : quand un client ferme sa connexion, le contexte de sa requête est annulé et le travail en cours peut s'arrêter.

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"time"
)

// calculLong simule un traitement de 300 ms qui respecte l'annulation.
func calculLong(ctx context.Context) (int, error) {
	select {
	case <-time.After(300 * time.Millisecond):
		return 42, nil
	case <-ctx.Done():
		return 0, ctx.Err()
	}
}

func main() {
	ctx, annuler := context.WithTimeout(context.Background(), 100*time.Millisecond)
	defer annuler() // libère les ressources du contexte

	_, err := calculLong(ctx)
	fmt.Println("erreur :", err)
	fmt.Println(errors.Is(err, context.DeadlineExceeded))

	ctx2, annuler2 := context.WithTimeout(context.Background(), time.Second)
	defer annuler2()
	v, err := calculLong(ctx2)
	fmt.Println(v, err)
}
```

```text
erreur : context deadline exceeded
true
42 <nil>
```

- `context.Background()` est le contexte racine, vide ;
- `WithTimeout` (ou `WithCancel`, `WithDeadline`) crée un contexte dérivé et une fonction d'annulation qu'il faut **toujours** appeler (`defer annuler()`) ;
- `ctx.Done()` est un canal fermé lors de l'annulation ; `ctx.Err()` en donne la raison.

Par convention, le contexte est le **premier paramètre** d'une fonction et s'appelle `ctx`. On ne le range pas dans une structure.

## Bonnes pratiques

- Sachez toujours **comment chaque goroutine se termine** : une goroutine bloquée pour toujours est une **fuite** (*goroutine leak*) qui consomme de la mémoire.
- Limitez le nombre de goroutines quand le volume de tâches est grand (groupe de travailleurs).
- Ne partagez pas de données sans protection ; testez avec `-race`.
- Commencez simple : un programme séquentiel correct vaut mieux qu'un programme concurrent faux. Ajoutez la concurrence quand elle apporte un gain mesurable (attentes réseau, calculs indépendants).

## À retenir

- Groupe de travailleurs : un canal de tâches, N goroutines, un canal de résultats fermé après `wg.Wait()`.
- Les erreurs des goroutines remontent par un canal (ou une slice protégée) ; `errors.Join` les regroupe.
- `context.WithTimeout` / `WithCancel` + `defer annuler()` ; écouter `ctx.Done()`.
- Toute goroutine doit avoir une fin prévue.

## Exercices

### Exercice 1 — Annulation manuelle

Créez un contexte avec `context.WithCancel`, appelez immédiatement la fonction d'annulation, puis affichez `ctx.Err()`.

```solution-go
package main

import (
	"context"
	"fmt"
)

func main() {
	ctx, annuler := context.WithCancel(context.Background())
	annuler()
	<-ctx.Done() // déjà fermé : ne bloque pas
	fmt.Println(ctx.Err())
}
```

```text
context canceled
```

### Exercice 2 — Travailleurs de mots

Avec deux travailleurs, calculez la longueur des mots `"alpha"`, `"go"`, `"canal"`, `"select"` et affichez les résultats triés par mot, au format `mot=longueur`.

```solution-go
package main

import (
	"fmt"
	"slices"
	"sync"
)

func main() {
	mots := []string{"alpha", "go", "canal", "select"}
	taches := make(chan string)
	resultats := make(chan string)
	var wg sync.WaitGroup

	for range 2 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for m := range taches {
				resultats <- fmt.Sprintf("%s=%d", m, len(m))
			}
		}()
	}
	go func() {
		for _, m := range mots {
			taches <- m
		}
		close(taches)
	}()
	go func() {
		wg.Wait()
		close(resultats)
	}()

	var lignes []string
	for r := range resultats {
		lignes = append(lignes, r)
	}
	slices.Sort(lignes)
	fmt.Println(lignes)
}
```

```text
[alpha=5 canal=5 go=2 select=6]
```

### Exercice 3 — Trouver la fuite

Une fonction lance `go func() { resultat <- calculer() }()` avec un canal non tamponné, puis fait un `select` entre `resultat` et `time.After(time.Second)`. En cas de délai dépassé, que devient la goroutine ? Comment corriger ?

```solution-text
Si le délai est dépassé, plus personne ne lit le canal : la goroutine reste bloquée pour toujours sur son envoi (fuite de goroutine).
Correction simple : créer le canal avec une capacité de 1 (make(chan T, 1)) pour que l'envoi réussisse même sans lecteur. Mieux encore : passer un context à calculer() pour qu'il s'arrête lui-même en cas d'annulation.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Construire une API HTTP
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Le format JSON

**JSON** (*JavaScript Object Notation*) est le format d'échange le plus courant entre un client (navigateur, application mobile) et une API. Il représente des objets `{"cle": valeur}`, des listes `[…]`, des textes, des nombres, des booléens et `null`.

Le paquet standard `encoding/json` convertit des valeurs Go en JSON (**encodage**, *marshal*) et inversement (**décodage**, *unmarshal*).

## Encoder une structure

```go
package main

import (
	"encoding/json"
	"fmt"
)

type Produit struct {
	ID    int      `json:"id"`
	Nom   string   `json:"nom"`
	Prix  float64  `json:"prix"`
	Tags  []string `json:"tags,omitempty"`
	Stock int      `json:"-"`
	note  string   // non exporté : ignoré par encoding/json
}

func main() {
	p := Produit{ID: 1, Nom: "Clavier", Prix: 49.9, Stock: 12, note: "interne"}
	data, err := json.Marshal(p)
	if err != nil {
		fmt.Println("erreur :", err)
		return
	}
	fmt.Println(string(data))
	_ = p.note
}
```

```text
{"id":1,"nom":"Clavier","prix":49.9}
```

Les textes entre accents graves après chaque champ sont des **étiquettes** (*struct tags*) lues par `encoding/json` :

| Étiquette | Effet |
|---|---|
| `json:"nom"` | nom de la clé dans le JSON |
| `json:"tags,omitempty"` | clé omise si la valeur est vide (`0`, `""`, slice vide, `nil`…) |
| `json:"-"` | champ jamais encodé ni décodé |

Seuls les champs **exportés** (majuscule) sont pris en compte. `json.Marshal` renvoie une slice d'octets (`[]byte`), convertie en texte avec `string(data)`.

`json.MarshalIndent` produit un JSON indenté, plus lisible :

```go
package main

import (
	"encoding/json"
	"fmt"
)

type Tache struct {
	ID    int    `json:"id"`
	Titre string `json:"titre"`
	Faite bool   `json:"faite"`
}

func main() {
	liste := []Tache{{1, "Installer Go", true}, {2, "Écrire une API", false}}
	data, _ := json.MarshalIndent(liste, "", "  ")
	fmt.Println(string(data))

	m := map[string]int{"zoe": 3, "adam": 1}
	data, _ = json.Marshal(m)
	fmt.Println(string(data))
}
```

```text
[
  {
    "id": 1,
    "titre": "Installer Go",
    "faite": true
  },
  {
    "id": 2,
    "titre": "Écrire une API",
    "faite": false
  }
]
{"adam":1,"zoe":3}
```

Une map est encodée en objet JSON, avec ses clés **triées** : la sortie est stable. (Ici l'erreur est ignorée avec `_` car l'encodage de ces types ne peut pas échouer ; dans un vrai programme, testez-la.)

## Décoder du JSON

```go
package main

import (
	"encoding/json"
	"fmt"
)

type Produit struct {
	ID   int     `json:"id"`
	Nom  string  `json:"nom"`
	Prix float64 `json:"prix"`
}

func main() {
	texte := `{"id": 2, "nom": "Souris", "prix": 19.5, "couleur": "noire"}`
	var p Produit
	if err := json.Unmarshal([]byte(texte), &p); err != nil {
		fmt.Println("erreur :", err)
		return
	}
	fmt.Printf("%+v\n", p)

	err := json.Unmarshal([]byte(`{"id": "deux"}`), &p)
	fmt.Println("erreur :", err)

	err = json.Unmarshal([]byte(`{"id": 3,`), &p)
	fmt.Println("erreur :", err)
}
```

```text
{ID:2 Nom:Souris Prix:19.5}
erreur : json: cannot unmarshal string into Go struct field Produit.id of type int
erreur : unexpected end of JSON input
```

- on passe un **pointeur** (`&p`) pour que `Unmarshal` puisse remplir la structure ;
- les clés inconnues (`couleur`) sont **ignorées** par défaut ;
- les clés absentes laissent le champ à sa valeur zéro ;
- un type incompatible ou un JSON mal formé renvoie une erreur.

> Les données reçues d'un client ne sont **jamais** fiables : après le décodage, validez toujours les valeurs (champ obligatoire vide, prix négatif…).

## Lire et écrire en flux : `Decoder` et `Encoder`

Dans un serveur HTTP, le corps d'une requête est un **flux** (`io.Reader`) et la réponse un `io.Writer`. On utilise alors `json.NewDecoder` et `json.NewEncoder`, qui travaillent directement sur ces flux :

```go
package main

import (
	"encoding/json"
	"fmt"
	"os"
	"strings"
)

type Inscription struct {
	Email string `json:"email"`
	Age   int    `json:"age"`
}

func main() {
	corps := strings.NewReader(`{"email": "lea@exemple.fr", "age": 31, "admin": true}`)
	dec := json.NewDecoder(corps)
	dec.DisallowUnknownFields() // refuse les champs inattendus

	var ins Inscription
	if err := dec.Decode(&ins); err != nil {
		fmt.Println("requête refusée :", err)
	}

	ins = Inscription{Email: "lea@exemple.fr", Age: 31}
	json.NewEncoder(os.Stdout).Encode(ins) // Encode ajoute un retour à la ligne
}
```

```text
requête refusée : json: unknown field "admin"
{"email":"lea@exemple.fr","age":31}
```

`DisallowUnknownFields` est une protection utile : un client ne peut pas glisser un champ comme `admin` en espérant qu'il soit pris en compte.

## Rappels sur HTTP

Une API web répond à des **requêtes HTTP**. Chaque requête comporte une **méthode**, un **chemin**, des **en-têtes** (*headers*) et parfois un **corps** (*body*) ; la réponse comporte un **code de statut**, des en-têtes et un corps.

| Méthode | Usage habituel | Exemple |
|---|---|---|
| `GET` | lire | `GET /taches`, `GET /taches/3` |
| `POST` | créer | `POST /taches` avec un corps JSON |
| `PUT` / `PATCH` | remplacer / modifier | `PATCH /taches/3` |
| `DELETE` | supprimer | `DELETE /taches/3` |

| Code | Signification |
|---|---|
| `200 OK` | succès |
| `201 Created` | ressource créée |
| `204 No Content` | succès, sans corps de réponse |
| `400 Bad Request` | requête invalide (JSON incorrect, champ manquant) |
| `404 Not Found` | ressource inexistante |
| `405 Method Not Allowed` | méthode non prise en charge pour ce chemin |
| `500 Internal Server Error` | erreur côté serveur |

Une API dite **REST** organise ses chemins autour de **ressources** (`/taches`, `/taches/{id}`) et utilise les méthodes pour exprimer l'action. C'est ce que nous construirons dans les deux leçons suivantes.

## À retenir

- `json.Marshal` / `json.Unmarshal(data, &v)` ; seuls les champs exportés sont traités.
- Étiquettes : `json:"nom"`, `omitempty`, `-`.
- Les clés inconnues sont ignorées, sauf avec `Decoder.DisallowUnknownFields()`.
- `json.NewDecoder(r).Decode(&v)` et `json.NewEncoder(w).Encode(v)` pour les flux.
- Valider toute donnée reçue ; connaître les méthodes et codes HTTP courants.

## Exercices

### Exercice 1 — Encoder un utilisateur

Définissez `Utilisateur` avec `Nom`, `Email` et `MotDePasse`, de sorte que le mot de passe ne soit **jamais** encodé et que les clés soient en minuscules. Encodez `Utilisateur{"Lina", "lina@exemple.fr", "secret"}`.

```solution-go
package main

import (
	"encoding/json"
	"fmt"
)

type Utilisateur struct {
	Nom        string `json:"nom"`
	Email      string `json:"email"`
	MotDePasse string `json:"-"`
}

func main() {
	u := Utilisateur{"Lina", "lina@exemple.fr", "secret"}
	data, err := json.Marshal(u)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println(string(data))
}
```

```text
{"nom":"Lina","email":"lina@exemple.fr"}
```

### Exercice 2 — Total d'une commande

Décodez `[{"article":"stylo","prix":1.5,"qte":4},{"article":"cahier","prix":3.2,"qte":2}]` dans une slice de structures et affichez le total avec deux décimales.

```solution-go
package main

import (
	"encoding/json"
	"fmt"
)

type Ligne struct {
	Article string  `json:"article"`
	Prix    float64 `json:"prix"`
	Qte     int     `json:"qte"`
}

func main() {
	texte := `[{"article":"stylo","prix":1.5,"qte":4},{"article":"cahier","prix":3.2,"qte":2}]`
	var lignes []Ligne
	if err := json.Unmarshal([]byte(texte), &lignes); err != nil {
		fmt.Println("erreur :", err)
		return
	}
	total := 0.0
	for _, l := range lignes {
		total += l.Prix * float64(l.Qte)
	}
	fmt.Printf("Total : %.2f €\n", total)
}
```

```text
Total : 12.40 €
```

### Exercice 3 — Quel code HTTP ?

Indiquez le code de statut adapté : (a) création réussie d'une tâche ; (b) `GET /taches/99` alors que la tâche 99 n'existe pas ; (c) un `POST` avec un JSON mal formé ; (d) une suppression réussie sans corps de réponse.

```solution-text
(a) 201 Created
(b) 404 Not Found
(c) 400 Bad Request
(d) 204 No Content
```
"""

M5_L2 = r"""
## Le serveur HTTP de la bibliothèque standard

Le paquet `net/http` contient un serveur HTTP complet, utilisé en production sans framework. Deux notions suffisent pour commencer :

- un **gestionnaire** (*handler*) : une fonction `func(w http.ResponseWriter, r *http.Request)` qui lit la requête `r` et écrit la réponse dans `w` ;
- un **routeur** (`http.ServeMux`) : il associe des chemins à des gestionnaires.

```go
package main

import (
	"fmt"
	"log"
	"net/http"
)

func bonjour(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintln(w, "Bonjour depuis Go !")
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /bonjour", bonjour)

	log.Println("Serveur sur http://localhost:8080")
	log.Fatal(http.ListenAndServe(":8080", mux))
}
```

Lancez-le avec `go run .`, puis interrogez-le depuis un autre terminal avec `curl` (ou ouvrez l'adresse dans un navigateur) :

```bash
curl http://localhost:8080/bonjour
```

```text
Bonjour depuis Go !
```

`http.ListenAndServe` ne rend la main qu'en cas d'erreur (port déjà utilisé, par exemple) : le programme tourne jusqu'à ce que vous l'arrêtiez avec `Ctrl+C`. `log.Fatal` affiche alors l'erreur et quitte. `http.ResponseWriter` est un `io.Writer` : `fmt.Fprintln` peut écrire dedans.

> Chaque requête est traitée dans **sa propre goroutine**. Si vos gestionnaires partagent des données (une map, un compteur), protégez-les avec un mutex : c'est exactement ce que fera le mini-projet.

## Le routage par méthode et par chemin

Depuis Go 1.22, les motifs de `ServeMux` peuvent préciser la **méthode** et contenir des **paramètres** entre accolades :

| Motif | Correspond à |
|---|---|
| `"GET /taches"` | `GET /taches` uniquement (et `HEAD`) |
| `"POST /taches"` | `POST /taches` |
| `"GET /taches/{id}"` | `GET /taches/3`, `GET /taches/abc`… ; `r.PathValue("id")` donne la valeur |
| `"GET /{$}"` | la racine `/` exactement |
| `"/"` | tout chemin non pris par un motif plus précis |

Quand le chemin existe mais pas pour cette méthode, le routeur répond automatiquement `405 Method Not Allowed` ; quand aucun motif ne correspond, `404 Not Found`.

## Tester un serveur sans réseau : `httptest`

Le paquet `net/http/httptest` permet d'envoyer des requêtes **fictives** à un routeur et d'enregistrer la réponse, sans ouvrir de port. C'est la base des tests de toute API Go, et cela nous permet d'exécuter les exemples de cette leçon :

```go
package main

import (
	"fmt"
	"net/http"
	"net/http/httptest"
	"strings"
)

func saluer(w http.ResponseWriter, r *http.Request) {
	nom := r.PathValue("nom")
	fmt.Fprintf(w, "Bonjour %s !", nom)
}

func appeler(h http.Handler, methode, chemin string) {
	req := httptest.NewRequest(methode, chemin, nil)
	rec := httptest.NewRecorder()
	h.ServeHTTP(rec, req)
	fmt.Printf("%s %s → %d %s\n", methode, chemin, rec.Code, strings.TrimSpace(rec.Body.String()))
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /bonjour/{nom}", saluer)

	appeler(mux, "GET", "/bonjour/Amina")
	appeler(mux, "POST", "/bonjour/Amina")
	appeler(mux, "GET", "/inconnu")
}
```

```text
GET /bonjour/Amina → 200 Bonjour Amina !
POST /bonjour/Amina → 405 Method Not Allowed
GET /inconnu → 404 404 page not found
```

`httptest.NewRecorder()` fournit un `ResponseWriter` qui mémorise le code (`rec.Code`), les en-têtes et le corps (`rec.Body`). Un `*http.ServeMux` est lui-même un `http.Handler` : il possède la méthode `ServeHTTP`.

## Écrire une réponse JSON avec le bon code

L'ordre des opérations sur `ResponseWriter` compte :

1. définir les **en-têtes** avec `w.Header().Set(…)` ;
2. écrire le **code de statut** avec `w.WriteHeader(code)` (facultatif : 200 par défaut) ;
3. écrire le **corps**.

Une fois le corps commencé, il est trop tard pour changer les en-têtes ou le code. Une petite fonction utilitaire évite les oublis :

```go
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"strconv"
)

func ecrireJSON(w http.ResponseWriter, statut int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(statut)
	json.NewEncoder(w).Encode(v)
}

var villes = map[int]string{1: "Paris", 2: "Lyon"}

func obtenirVille(w http.ResponseWriter, r *http.Request) {
	id, err := strconv.Atoi(r.PathValue("id"))
	if err != nil {
		ecrireJSON(w, http.StatusBadRequest, map[string]string{"erreur": "identifiant invalide"})
		return
	}
	nom, ok := villes[id]
	if !ok {
		ecrireJSON(w, http.StatusNotFound, map[string]string{"erreur": "ville introuvable"})
		return
	}
	ecrireJSON(w, http.StatusOK, map[string]any{"id": id, "nom": nom})
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /villes/{id}", obtenirVille)

	for _, chemin := range []string{"/villes/2", "/villes/9", "/villes/abc"} {
		rec := httptest.NewRecorder()
		mux.ServeHTTP(rec, httptest.NewRequest("GET", chemin, nil))
		fmt.Print(rec.Code, " ", rec.Header().Get("Content-Type"), " ", rec.Body.String())
	}
}
```

```text
200 application/json {"id":2,"nom":"Lyon"}
404 application/json {"erreur":"ville introuvable"}
400 application/json {"erreur":"identifiant invalide"}
```

Les constantes `http.StatusOK`, `http.StatusNotFound`… sont plus lisibles que les nombres. Remarquez le `return` après chaque réponse d'erreur : sans lui, le gestionnaire continuerait et écrirait une seconde réponse.

## Lire les paramètres et le corps de la requête

- **Paramètres d'URL** (*query string*, après `?`) : `r.URL.Query().Get("q")` renvoie la valeur, ou `""` si elle est absente.
- **Corps JSON** : `json.NewDecoder(r.Body).Decode(&v)`. Limitez sa taille avec `r.Body = http.MaxBytesReader(w, r.Body, 1<<20)` (1 Mo) pour qu'un client ne puisse pas envoyer un corps énorme.

```go
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"strings"
)

type Message struct {
	Texte string `json:"texte"`
}

func rechercher(w http.ResponseWriter, r *http.Request) {
	q := r.URL.Query().Get("q")
	fmt.Fprintf(w, "recherche de %q\n", q)
}

func publier(w http.ResponseWriter, r *http.Request) {
	r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
	var m Message
	if err := json.NewDecoder(r.Body).Decode(&m); err != nil || strings.TrimSpace(m.Texte) == "" {
		http.Error(w, "message invalide", http.StatusBadRequest)
		return
	}
	w.WriteHeader(http.StatusCreated)
	fmt.Fprintf(w, "publié : %s\n", m.Texte)
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /recherche", rechercher)
	mux.HandleFunc("POST /messages", publier)

	requetes := []*http.Request{
		httptest.NewRequest("GET", "/recherche?q=goroutine", nil),
		httptest.NewRequest("POST", "/messages", strings.NewReader(`{"texte":"Bonjour"}`)),
		httptest.NewRequest("POST", "/messages", strings.NewReader(`{"texte":`)),
	}
	for _, req := range requetes {
		rec := httptest.NewRecorder()
		mux.ServeHTTP(rec, req)
		fmt.Print(rec.Code, " ", rec.Body.String())
	}
}
```

```text
200 recherche de "goroutine"
201 publié : Bonjour
400 message invalide
```

`http.Error` écrit un message texte avec le code donné : pratique pour les erreurs simples.

## Les intergiciels (*middleware*)

Un **intergiciel** enveloppe un gestionnaire pour ajouter un comportement commun à toutes les routes : journalisation, authentification, en-têtes de sécurité… C'est une fonction qui prend un `http.Handler` et en renvoie un autre :

```go
package main

import (
	"fmt"
	"net/http"
	"net/http/httptest"
)

func journal(suivant http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		fmt.Println("→", r.Method, r.URL.Path)
		w.Header().Set("X-Content-Type-Options", "nosniff")
		suivant.ServeHTTP(w, r)
	})
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /ping", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprint(w, "pong")
	})
	h := journal(mux)

	rec := httptest.NewRecorder()
	h.ServeHTTP(rec, httptest.NewRequest("GET", "/ping", nil))
	fmt.Println(rec.Code, rec.Body.String(), rec.Header().Get("X-Content-Type-Options"))
}
```

```text
→ GET /ping
200 pong nosniff
```

`http.HandlerFunc` convertit une simple fonction en `http.Handler`. Dans un vrai serveur, on journaliserait avec le paquet `log` (ou `log/slog`), qui ajoute la date et l'heure.

## À retenir

- Gestionnaire : `func(w http.ResponseWriter, r *http.Request)` ; routeur : `http.NewServeMux()`.
- Motifs Go 1.22+ : `"GET /taches/{id}"` et `r.PathValue("id")` ; 404 et 405 automatiques.
- Ordre : en-têtes → `WriteHeader` → corps ; `return` après une réponse d'erreur.
- `r.URL.Query().Get`, `json.NewDecoder(r.Body)`, `http.MaxBytesReader`.
- `httptest.NewRequest` + `httptest.NewRecorder` pour tester sans réseau.

## Exercices

### Exercice 1 — Addition par URL

Écrivez un gestionnaire `GET /addition` qui lit les paramètres `a` et `b`, répond `400` si l'un n'est pas un entier, et sinon la somme. Testez `/addition?a=2&b=40` et `/addition?a=2&b=x` avec `httptest`.

```solution-go
package main

import (
	"fmt"
	"net/http"
	"net/http/httptest"
	"strconv"
)

func addition(w http.ResponseWriter, r *http.Request) {
	a, errA := strconv.Atoi(r.URL.Query().Get("a"))
	b, errB := strconv.Atoi(r.URL.Query().Get("b"))
	if errA != nil || errB != nil {
		http.Error(w, "a et b doivent être des entiers", http.StatusBadRequest)
		return
	}
	fmt.Fprintln(w, a+b)
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /addition", addition)
	for _, url := range []string{"/addition?a=2&b=40", "/addition?a=2&b=x"} {
		rec := httptest.NewRecorder()
		mux.ServeHTTP(rec, httptest.NewRequest("GET", url, nil))
		fmt.Print(rec.Code, " ", rec.Body.String())
	}
}
```

```text
200 42
400 a et b doivent être des entiers
```

### Exercice 2 — Majuscules

Ajoutez une route `GET /majuscules/{mot}` qui renvoie le JSON `{"resultat": "<MOT EN MAJUSCULES>"}`. Testez avec `/majuscules/gopher`.

```solution-go
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"strings"
)

func majuscules(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(map[string]string{"resultat": strings.ToUpper(r.PathValue("mot"))})
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /majuscules/{mot}", majuscules)
	rec := httptest.NewRecorder()
	mux.ServeHTTP(rec, httptest.NewRequest("GET", "/majuscules/gopher", nil))
	fmt.Print(rec.Code, " ", rec.Body.String())
}
```

```text
200 {"resultat":"GOPHER"}
```

### Exercice 3 — Trouvez le bug

Un gestionnaire appelle `fmt.Fprint(w, "Créé")` puis `w.WriteHeader(http.StatusCreated)`. Le client reçoit le code 200. Pourquoi ?

```solution-text
Le premier appel qui écrit dans le corps envoie implicitement le code 200 et les en-têtes. Ensuite, il est trop tard : WriteHeader(201) est ignoré (le serveur journalise un avertissement « superfluous response.WriteHeader call »). Il faut appeler w.WriteHeader(http.StatusCreated) AVANT d'écrire le corps.
```
"""

M5_L3 = r"""
## Le projet

Vous allez réaliser une **API de gestion de tâches** qui mobilise toute la formation : structures et méthodes, maps et slices, erreurs, mutex, JSON et serveur HTTP. Les données sont gardées **en mémoire** (elles disparaissent à l'arrêt du serveur) ; brancher une base de données serait l'étape suivante.

| Méthode et chemin | Action | Réponse en cas de succès |
|---|---|---|
| `GET /taches` | lister les tâches, triées par identifiant | `200` + liste JSON |
| `POST /taches` | créer une tâche à partir de `{"titre": "…"}` | `201` + la tâche créée |
| `GET /taches/{id}` | obtenir une tâche | `200` + la tâche |
| `POST /taches/{id}/terminer` | marquer la tâche comme faite | `200` + la tâche |
| `DELETE /taches/{id}` | supprimer la tâche | `204` sans corps |

Erreurs : `400` (JSON invalide, titre vide ou trop long, identifiant non numérique), `404` (tâche inexistante), toujours au format `{"erreur": "message"}`.

## Étape 1 — Préparer le module

```bash
mkdir api-taches
cd api-taches
go mod init exemple.fr/api-taches
```

Tout le code tient dans un fichier `main.go`, découpé en trois parties : le **magasin** de données, les **gestionnaires** HTTP et la fonction **main**.

## Étape 2 — Le code complet

```go
package main

import (
	"encoding/json"
	"errors"
	"log"
	"net/http"
	"slices"
	"strconv"
	"strings"
	"sync"
	"time"
	"unicode/utf8"
)

// ---------- Le magasin de données ----------

// Tache est la ressource exposée par l'API.
type Tache struct {
	ID    int    `json:"id"`
	Titre string `json:"titre"`
	Faite bool   `json:"faite"`
}

// ErrIntrouvable est renvoyée quand l'identifiant ne correspond à aucune tâche.
var ErrIntrouvable = errors.New("tâche introuvable")

// Magasin conserve les tâches en mémoire. Le mutex le protège
// car le serveur traite chaque requête dans sa propre goroutine.
type Magasin struct {
	mu      sync.Mutex
	taches  map[int]Tache
	suivant int
}

func NouveauMagasin() *Magasin {
	return &Magasin{taches: make(map[int]Tache), suivant: 1}
}

func (m *Magasin) Lister() []Tache {
	m.mu.Lock()
	defer m.mu.Unlock()
	liste := make([]Tache, 0, len(m.taches))
	for _, t := range m.taches {
		liste = append(liste, t)
	}
	slices.SortFunc(liste, func(a, b Tache) int { return a.ID - b.ID })
	return liste
}

func (m *Magasin) Creer(titre string) Tache {
	m.mu.Lock()
	defer m.mu.Unlock()
	t := Tache{ID: m.suivant, Titre: titre}
	m.taches[t.ID] = t
	m.suivant++
	return t
}

func (m *Magasin) Obtenir(id int) (Tache, error) {
	m.mu.Lock()
	defer m.mu.Unlock()
	t, ok := m.taches[id]
	if !ok {
		return Tache{}, ErrIntrouvable
	}
	return t, nil
}

func (m *Magasin) Terminer(id int) (Tache, error) {
	m.mu.Lock()
	defer m.mu.Unlock()
	t, ok := m.taches[id]
	if !ok {
		return Tache{}, ErrIntrouvable
	}
	t.Faite = true
	m.taches[id] = t // t est une copie : on la réenregistre
	return t, nil
}

func (m *Magasin) Supprimer(id int) error {
	m.mu.Lock()
	defer m.mu.Unlock()
	if _, ok := m.taches[id]; !ok {
		return ErrIntrouvable
	}
	delete(m.taches, id)
	return nil
}

// ---------- Les gestionnaires HTTP ----------

type API struct {
	magasin *Magasin
}

func (a *API) Routes() *http.ServeMux {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /taches", a.lister)
	mux.HandleFunc("POST /taches", a.creer)
	mux.HandleFunc("GET /taches/{id}", a.obtenir)
	mux.HandleFunc("POST /taches/{id}/terminer", a.terminer)
	mux.HandleFunc("DELETE /taches/{id}", a.supprimer)
	return mux
}

func ecrireJSON(w http.ResponseWriter, statut int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(statut)
	if err := json.NewEncoder(w).Encode(v); err != nil {
		log.Println("encodage de la réponse :", err)
	}
}

func ecrireErreur(w http.ResponseWriter, statut int, message string) {
	ecrireJSON(w, statut, map[string]string{"erreur": message})
}

// lireID extrait l'identifiant du chemin ; il écrit lui-même la réponse 400 en cas d'échec.
func lireID(w http.ResponseWriter, r *http.Request) (int, bool) {
	id, err := strconv.Atoi(r.PathValue("id"))
	if err != nil || id < 1 {
		ecrireErreur(w, http.StatusBadRequest, "identifiant invalide")
		return 0, false
	}
	return id, true
}

// repondreTache traite le résultat commun à obtenir et terminer.
func repondreTache(w http.ResponseWriter, t Tache, err error) {
	if errors.Is(err, ErrIntrouvable) {
		ecrireErreur(w, http.StatusNotFound, err.Error())
		return
	}
	ecrireJSON(w, http.StatusOK, t)
}

func (a *API) lister(w http.ResponseWriter, r *http.Request) {
	ecrireJSON(w, http.StatusOK, a.magasin.Lister())
}

func (a *API) creer(w http.ResponseWriter, r *http.Request) {
	r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
	dec := json.NewDecoder(r.Body)
	dec.DisallowUnknownFields()
	var entree struct {
		Titre string `json:"titre"`
	}
	if err := dec.Decode(&entree); err != nil {
		ecrireErreur(w, http.StatusBadRequest, "JSON invalide")
		return
	}
	titre := strings.TrimSpace(entree.Titre)
	if titre == "" {
		ecrireErreur(w, http.StatusBadRequest, "le titre est obligatoire")
		return
	}
	if utf8.RuneCountInString(titre) > 100 {
		ecrireErreur(w, http.StatusBadRequest, "le titre dépasse 100 caractères")
		return
	}
	t := a.magasin.Creer(titre)
	w.Header().Set("Location", "/taches/"+strconv.Itoa(t.ID))
	ecrireJSON(w, http.StatusCreated, t)
}

func (a *API) obtenir(w http.ResponseWriter, r *http.Request) {
	id, ok := lireID(w, r)
	if !ok {
		return
	}
	t, err := a.magasin.Obtenir(id)
	repondreTache(w, t, err)
}

func (a *API) terminer(w http.ResponseWriter, r *http.Request) {
	id, ok := lireID(w, r)
	if !ok {
		return
	}
	t, err := a.magasin.Terminer(id)
	repondreTache(w, t, err)
}

func (a *API) supprimer(w http.ResponseWriter, r *http.Request) {
	id, ok := lireID(w, r)
	if !ok {
		return
	}
	if err := a.magasin.Supprimer(id); err != nil {
		ecrireErreur(w, http.StatusNotFound, err.Error())
		return
	}
	w.WriteHeader(http.StatusNoContent)
}

// journal affiche chaque requête et sa durée de traitement.
func journal(suivant http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		debut := time.Now()
		suivant.ServeHTTP(w, r)
		log.Printf("%s %s (%v)", r.Method, r.URL.Path, time.Since(debut))
	})
}

// ---------- Le point d'entrée ----------

func main() {
	api := &API{magasin: NouveauMagasin()}
	srv := &http.Server{
		Addr:              ":8080",
		Handler:           journal(api.Routes()),
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       10 * time.Second,
		WriteTimeout:      10 * time.Second,
	}
	log.Println("API des tâches sur http://localhost:8080")
	log.Fatal(srv.ListenAndServe())
}
```

Quelques choix à remarquer :

- **séparation des responsabilités** : le `Magasin` ne connaît rien de HTTP ; les gestionnaires traduisent ses résultats et ses erreurs (`ErrIntrouvable`) en codes HTTP. On pourrait remplacer la map par une base de données sans toucher aux gestionnaires ;
- **mutex dans chaque méthode** du magasin, déverrouillé par `defer` : les requêtes concurrentes ne peuvent pas corrompre la map ;
- `Lister` **copie** les tâches dans une slice **triée** : l'ordre de parcours d'une map n'étant pas garanti, le client reçoit toujours la même liste dans le même ordre ;
- **validation** systématique des entrées : taille du corps limitée, champs inconnus refusés, titre nettoyé et contrôlé (en caractères, pas en octets) ;
- `http.Server` avec des **délais** (`ReadHeaderTimeout`…) plutôt que `http.ListenAndServe` seul : un client lent ou malveillant ne peut pas monopoliser une connexion indéfiniment ;
- `Lister` renvoie une slice créée avec `make` : sans tâche, le JSON est `[]` et non `null`, ce qui simplifie la vie des clients.

## Étape 3 — Essayer l'API

Lancez le serveur avec `go run .`, puis, dans un second terminal :

```bash
curl -i -X POST localhost:8080/taches -d '{"titre": "Apprendre les goroutines"}'
```

```text
HTTP/1.1 201 Created
Content-Type: application/json
Location: /taches/1
Date: (date du jour)
Content-Length: 58

{"id":1,"titre":"Apprendre les goroutines","faite":false}
```

L'option `-i` affiche le code et les en-têtes. Enchaînons quelques requêtes (sans `-i`) :

```bash
curl -X POST localhost:8080/taches -d '{"titre": "Écrire une API"}'
curl -X POST localhost:8080/taches/1/terminer
curl localhost:8080/taches
curl -X POST localhost:8080/taches -d '{"titre": "   "}'
curl localhost:8080/taches/42
curl -X DELETE localhost:8080/taches/2 -w '%{http_code}\n'
```

```text
{"id":2,"titre":"Écrire une API","faite":false}
{"id":1,"titre":"Apprendre les goroutines","faite":true}
[{"id":1,"titre":"Apprendre les goroutines","faite":true},{"id":2,"titre":"Écrire une API","faite":false}]
{"erreur":"le titre est obligatoire"}
{"erreur":"tâche introuvable"}
204
```

Dans le terminal du serveur, l'intergiciel `journal` affiche une ligne par requête, avec la date, la méthode, le chemin et la durée.

## Étape 4 — Tester automatiquement

Créez `main_test.go` dans le même dossier. Le test pilote l'API avec `httptest`, sans ouvrir de port :

```go
package main

import (
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func requete(t *testing.T, h http.Handler, methode, chemin, corps string) *httptest.ResponseRecorder {
	t.Helper()
	rec := httptest.NewRecorder()
	h.ServeHTTP(rec, httptest.NewRequest(methode, chemin, strings.NewReader(corps)))
	return rec
}

func TestCycleDeVie(t *testing.T) {
	h := (&API{magasin: NouveauMagasin()}).Routes()

	cas := []struct {
		methode, chemin, corps string
		code                   int
		contient               string
	}{
		{"POST", "/taches", `{"titre":"Réviser"}`, 201, `"id":1`},
		{"POST", "/taches", `{"titre":""}`, 400, "obligatoire"},
		{"POST", "/taches", `{"titre":"x","admin":true}`, 400, "JSON invalide"},
		{"GET", "/taches/1", "", 200, `"faite":false`},
		{"POST", "/taches/1/terminer", "", 200, `"faite":true`},
		{"GET", "/taches/abc", "", 400, "identifiant invalide"},
		{"DELETE", "/taches/1", "", 204, ""},
		{"GET", "/taches/1", "", 404, "introuvable"},
		{"GET", "/taches", "", 200, "[]"},
	}
	for _, c := range cas {
		rec := requete(t, h, c.methode, c.chemin, c.corps)
		if rec.Code != c.code || !strings.Contains(rec.Body.String(), c.contient) {
			t.Errorf("%s %s : obtenu %d %q, attendu %d contenant %q",
				c.methode, c.chemin, rec.Code, rec.Body.String(), c.code, c.contient)
		}
	}
}
```

```bash
go test -race ./...
```

```text
ok  	exemple.fr/api-taches	1.021s
```

La durée varie selon la machine (l'option `-race` ralentit l'exécution). Les cas s'enchaînent sur le **même** magasin : ils testent un vrai scénario (créer, lire, terminer, supprimer, vérifier la disparition). `t.Helper()` indique que `requete` est une fonction d'aide : en cas d'échec, Go signale la ligne du test appelant.

## Étape 5 — Pour aller plus loin

Ces améliorations réutilisent ce que vous avez appris ; essayez-les une par une, en ajoutant un cas au test à chaque fois :

1. **Filtrer** : `GET /taches?faite=true` ne renvoie que les tâches terminées (`r.URL.Query().Get`, `strconv.ParseBool`).
2. **Modifier le titre** : `PATCH /taches/{id}` avec `{"titre": "…"}`, en réutilisant la validation de `creer` (extrayez-la dans une fonction `validerTitre(string) (string, error)`).
3. **Persister** les tâches dans un fichier JSON à chaque modification (`os.WriteFile`, `json.MarshalIndent`) et les recharger au démarrage.
4. **Arrêt propre** : intercepter `Ctrl+C` avec `signal.NotifyContext` et appeler `srv.Shutdown(ctx)` pour laisser les requêtes en cours se terminer.
5. **Configuration** : lire le port dans une variable d'environnement (`os.Getenv("PORT")`), avec `8080` par défaut.

> Avant de déployer une API réelle : authentification des utilisateurs, HTTPS, journalisation structurée (`log/slog`) et base de données. Ne stockez jamais de secret (mot de passe, clé d'API) dans le code source : lisez-les depuis l'environnement.

## À retenir

- Séparer le stockage (magasin) de la couche HTTP ; traduire les erreurs métier en codes HTTP avec `errors.Is`.
- Protéger les données partagées par un mutex : chaque requête s'exécute dans sa goroutine.
- Trier les données issues d'une map avant de les renvoyer.
- Valider chaque entrée : taille, champs inconnus, contenu.
- `http.Server` avec délais en production ; `httptest` + `go test -race` pour vérifier le tout.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Pourquoi faut-il écrire s = append(s, x) et non simplement append(s, x) ?", None,
     ["Pour des raisons de style uniquement", "append renvoie la nouvelle slice, qui peut utiliser un autre tableau sous-jacent", "append modifie toujours s sur place", "Pour éviter une panique"], [1],
     "Quand la capacité est insuffisante, append alloue un nouveau tableau et renvoie une slice qui le désigne : il faut récupérer cette valeur."),
    ("single", "Qu'affiche ce programme ?", "a := []int{1, 2, 3, 4}\nb := a[:2]\nb[0] = 9\nfmt.Println(a)",
     ["[1 2 3 4]", "[9 2]", "[9 2 3 4]", "Une erreur"], [2],
     "Une sous-slice partage le tableau de l'originale : modifier b[0] modifie a[0]."),
    ("single", "Que renvoie stock[\"bananes\"] si la clé est absente d'une map[string]int ?", None,
     ["Une erreur", "nil", "La valeur zéro, 0", "Une panique"], [2],
     "Lire une clé absente renvoie la valeur zéro du type ; la forme v, ok := m[k] permet de distinguer l'absence."),
    ("true_false", "Le parcours d'une map avec range se fait toujours dans l'ordre d'insertion des clés.", None,
     ["Vrai", "Faux"], [1],
     "L'ordre de parcours d'une map n'est pas spécifié et peut varier : il faut trier les clés pour un ordre stable."),
    ("single", "Que se passe-t-il en écrivant dans une map déclarée par var m map[string]int ?", None,
     ["La map est créée automatiquement", "Une panique : assignment to entry in nil map", "Une erreur de compilation", "L'écriture est ignorée"], [1],
     "Une map nil peut être lue mais pas modifiée ; il faut la créer avec make ou un littéral."),
    ("single", "Quel récepteur choisir pour une méthode Deposer qui modifie le solde d'un Compte ?", None,
     ["(c Compte)", "(c *Compte)", "(c any)", "Aucun, il faut une fonction"], [1],
     "Avec un récepteur valeur, la méthode modifie une copie ; un récepteur pointeur modifie l'original."),
    ("single", "Comment un type indique-t-il qu'il satisfait une interface Forme ?", None,
     ["Avec le mot-clé implements", "En héritant de Forme", "Il lui suffit de posséder toutes les méthodes de Forme", "En s'enregistrant avec interface.Register"], [2],
     "Les interfaces Go sont satisfaites implicitement : posséder les méthodes requises suffit."),
    ("multiple", "Quelles affirmations sont exactes ?", None,
     ["Une méthode String() string est utilisée par fmt.Println.", "Une structure passée à une fonction est copiée.", "Un champ en minuscule est accessible depuis tous les paquets.", "any accepte n'importe quelle valeur."], [0, 1, 3],
     "Un champ en minuscule est privé à son paquet. Les trois autres affirmations sont exactes."),
    ("single", "Que vaut ok dans n, ok := v.(int) si v contient la chaîne \"bonjour\" ?", None,
     ["true", "false", "Le programme panique", "nil"], [1],
     "La forme avec ok ne panique pas : ok vaut false et n reçoit la valeur zéro, 0."),
    ("single", "Comment Go remplace-t-il l'héritage ?", None,
     ["Par les classes abstraites", "Par la composition : intégrer un type dans une structure", "Par les macros", "Go n'a aucun moyen de réutiliser du code"], [1],
     "On intègre (embed) un type dans une structure : ses champs et méthodes sont promus. Les interfaces apportent le polymorphisme."),
]

QUIZ_M4 = [
    ("single", "Que se passe-t-il quand main se termine alors que des goroutines tournent encore ?", None,
     ["main attend automatiquement leur fin", "Le programme s'arrête et les goroutines sont interrompues", "Les goroutines continuent en arrière-plan", "Une erreur est affichée"], [1],
     "Le programme se termine avec main, sans attendre : il faut synchroniser (WaitGroup, canaux)."),
    ("single", "Dans quel ordre appeler les méthodes d'un sync.WaitGroup ?", None,
     ["Wait, puis Add, puis Done", "Add avant de lancer la goroutine, Done à sa fin, Wait pour attendre", "Done au début de la goroutine", "Seulement Wait"], [1],
     "Add incrémente le compteur avant le lancement, Done le décrémente à la fin de la goroutine, Wait bloque jusqu'à zéro."),
    ("single", "Pourquoi 1000 goroutines exécutant compteur++ sans protection peuvent-elles donner moins de 1000 ?", None,
     ["Parce que certaines goroutines ne démarrent pas", "Parce que compteur++ n'est pas atomique : des incrémentations simultanées se perdent", "Parce que Go limite à 100 goroutines", "Parce que int déborde"], [1],
     "compteur++ lit, ajoute et écrit : deux goroutines peuvent lire la même valeur, et une incrémentation est perdue (data race)."),
    ("single", "Quelle commande détecte les accès concurrents non protégés ?", None,
     ["go vet -threads", "go run -race .", "go build -safe", "go fmt -race"], [1],
     "Le détecteur de compétition s'active avec -race (go run, go test, go build)."),
    ("single", "Que fait l'instruction ch <- 5 sur un canal non tamponné ?", None,
     ["Elle dépose 5 et continue immédiatement", "Elle bloque jusqu'à ce qu'une autre goroutine reçoive la valeur", "Elle ferme le canal", "Elle lit une valeur"], [1],
     "Sur un canal non tamponné, l'envoi attend un récepteur : l'échange est un rendez-vous."),
    ("multiple", "Quelles affirmations sur close(ch) sont exactes ?", None,
     ["C'est normalement l'émetteur qui ferme le canal.", "Une boucle for v := range ch s'arrête à la fermeture.", "Envoyer sur un canal fermé provoque une panique.", "Recevoir sur un canal fermé bloque pour toujours."], [0, 1, 2],
     "Recevoir sur un canal fermé renvoie immédiatement la valeur zéro avec ok == false. Les trois autres affirmations sont exactes."),
    ("single", "Que signifie le type <-chan int dans un paramètre ?", None,
     ["Un canal sur lequel on peut seulement recevoir", "Un canal sur lequel on peut seulement envoyer", "Un canal fermé", "Un pointeur vers un int"], [0],
     "<-chan T : réception seule ; chan<- T : envoi seul. Le compilateur vérifie le respect de la direction."),
    ("single", "À quoi sert select avec une branche case <-time.After(2 * time.Second) ?", None,
     ["À mettre le programme en pause 2 secondes", "À abandonner l'attente si aucun autre canal n'est prêt en 2 secondes", "À répéter l'opération toutes les 2 secondes", "À fermer le canal après 2 secondes"], [1],
     "select exécute la première opération prête : si rien n'arrive avant le délai, la branche time.After est choisie."),
    ("single", "Que faut-il toujours faire avec la fonction renvoyée par context.WithTimeout ?", None,
     ["L'ignorer", "L'appeler, généralement avec defer, pour libérer les ressources du contexte", "La passer à time.Sleep", "La convertir en canal"], [1],
     "La fonction d'annulation doit toujours être appelée (defer annuler()), même si le délai expire de lui-même."),
    ("single", "Dans un groupe de travailleurs, quand fermer le canal des résultats ?", None,
     ["Dès que la première tâche est envoyée", "Dans chaque travailleur, à la fin de sa boucle", "Une fois que tous les travailleurs ont terminé (après wg.Wait())", "Jamais"], [2],
     "Fermer dans un travailleur provoquerait une panique pour les autres ; on ferme après wg.Wait(), souvent dans une goroutine dédiée."),
]

QUIZ_M5 = [
    ("single", "Que produit json.Marshal sur un champ déclaré Stock int `json:\"-\"` ?", None,
     ["Une clé \"-\"", "Une clé \"Stock\"", "Rien : le champ est ignoré", "Une erreur"], [2],
     "L'étiquette json:\"-\" exclut le champ de l'encodage et du décodage."),
    ("single", "Pourquoi passe-t-on &p à json.Unmarshal(data, &p) ?", None,
     ["Pour accélérer le décodage", "Pour que Unmarshal puisse remplir la variable p elle-même", "Parce que p est une interface", "Ce n'est pas nécessaire"], [1],
     "Les arguments sont copiés : seul un pointeur permet à Unmarshal de modifier la variable de l'appelant."),
    ("multiple", "Quelles affirmations sur encoding/json sont exactes ?", None,
     ["Les champs non exportés sont ignorés.", "Les clés inconnues sont ignorées par défaut.", "DisallowUnknownFields fait échouer le décodage si un champ inattendu est présent.", "Les clés d'une map sont encodées dans un ordre aléatoire."], [0, 1, 2],
     "encoding/json trie les clés des maps : la sortie est stable. Les trois autres affirmations sont exactes."),
    ("single", "Quelle est la signature d'un gestionnaire HTTP passé à mux.HandleFunc ?", None,
     ["func(r *http.Request) string", "func(w http.ResponseWriter, r *http.Request)", "func(w io.Writer)", "func() error"], [1],
     "Un gestionnaire reçoit le ResponseWriter pour écrire la réponse et la requête à lire."),
    ("single", "Avec le motif \"GET /taches/{id}\", comment lire l'identifiant ?", None,
     ["r.URL.Query().Get(\"id\")", "r.PathValue(\"id\")", "r.Header.Get(\"id\")", "mux.Param(\"id\")"], [1],
     "Depuis Go 1.22, r.PathValue renvoie la valeur d'un paramètre de chemin ; Query lit les paramètres après ?."),
    ("single", "Le motif \"GET /taches\" est le seul déclaré pour ce chemin. Que répond le routeur à DELETE /taches ?", None,
     ["200 OK", "404 Not Found", "405 Method Not Allowed", "500 Internal Server Error"], [2],
     "Le chemin existe mais pas pour cette méthode : ServeMux répond automatiquement 405."),
    ("single", "Dans quel ordre écrire une réponse ?", None,
     ["Corps, puis en-têtes, puis code", "En-têtes, puis WriteHeader(code), puis corps", "Code, puis corps, puis en-têtes", "L'ordre n'a pas d'importance"], [1],
     "Dès que le corps commence, les en-têtes et le code sont envoyés : il faut les définir avant."),
    ("single", "Quel code renvoyer après la création réussie d'une ressource ?", None,
     ["200 OK", "201 Created", "204 No Content", "302 Found"], [1],
     "201 Created indique qu'une ressource a été créée ; on ajoute souvent l'en-tête Location."),
    ("single", "Pourquoi le magasin de tâches du mini-projet utilise-t-il un sync.Mutex ?", None,
     ["Pour trier les tâches", "Parce que le serveur traite chaque requête dans sa propre goroutine et que la map est partagée", "Pour encoder le JSON", "Parce que les maps sont en lecture seule"], [1],
     "Des requêtes simultanées modifieraient la même map sans protection : le mutex sérialise les accès."),
    ("true_false", "httptest.NewRecorder permet de tester un gestionnaire HTTP sans démarrer de serveur ni ouvrir de port.", None,
     ["Vrai", "Faux"], [0],
     "NewRecorder fournit un ResponseWriter en mémoire : on appelle directement ServeHTTP et on inspecte le code, les en-têtes et le corps."),
]
