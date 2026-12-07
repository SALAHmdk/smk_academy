"""Contenu de la formation « Swift pour iOS » (SMK Academy).

Blocs ```swift pour le code, ```text pour la sortie de la console, ```solution-swift pour les corrections.
Aucun compilateur Swift ni Xcode n'était disponible lors de la rédaction : le code a été relu
attentivement, et la logique des programmes suivis d'une sortie ```text a été vérifiée en la transposant
en Python (voir content/reports/swift.md). scripts/check_code_blocks.py n'exécute pas Swift.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("swift_m3_m5", _Path(__file__).with_name("swift_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "swift",
    "title": "Swift pour iOS",
    "subtitle": "Créer des applications iPhone avec SwiftUI.",
    "description": (
        "Swift est le langage conçu par Apple pour développer sur iPhone, iPad, Mac et ses autres plateformes. "
        "Cette formation commence par le langage : constantes et variables, optionnels, fonctions et closures, "
        "structures et classes, énumérations, protocoles, génériques, collections, gestion des erreurs et concurrence avec async/await. "
        "Vous construirez ensuite des écrans avec SwiftUI : état et flux de données, navigation, formulaires, accessibilité, "
        "architecture MVVM, appels réseau avec URLSession et Codable, persistance et tests. "
        "Le mini-projet final assemble le tout dans une application de bibliothèque avec favoris ; chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Développement mobile",
    "category_slug": "developpement-mobile",
    "topic": "Swift",
    "cover_label": "Sw",
    "level": "intermediaire",
    "duration_minutes": 780,
    "objectives": [
        "Maîtriser la syntaxe Swift",
        "Créer des interfaces avec SwiftUI",
        "Appeler une API",
    ],
    "prerequisites": ["Bases d'un langage de programmation (variables, conditions, boucles, fonctions)"],
    "status": "published",
    "is_premium": False,
    "position": 54,
}

# ---------------------------------------------------------------------------
# Module 1 — Les bases du langage Swift
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Swift en quelques mots

**Swift** est un langage de programmation créé par Apple et présenté en 2014. Il sert à écrire des applications pour iPhone et iPad (iOS et iPadOS), Mac (macOS), Apple Watch (watchOS), Apple TV (tvOS) et Apple Vision Pro (visionOS). Swift est **open source** : il est aussi utilisable sous Linux et Windows, par exemple pour des outils en ligne de commande ou des serveurs.

Ses principales caractéristiques :

- **Typage statique et sûr** : le type de chaque valeur est connu à la compilation, et le compilateur refuse de nombreuses erreurs avant même l'exécution.
- **Inférence de types** : vous n'êtes pas obligé d'écrire les types, Swift les déduit.
- **Gestion explicite de l'absence de valeur** grâce aux *optionnels* (leçon suivante).
- **Performances** proches des langages compilés comme C++, avec une syntaxe concise.

## Où écrire du Swift ?

- **Xcode**, l'environnement de développement d'Apple, gratuit, disponible uniquement sur Mac. Il contient le compilateur, l'éditeur d'interfaces, le simulateur d'iPhone et les *playgrounds* (des fichiers où le code s'exécute au fur et à mesure que vous l'écrivez).
- **Swift Playgrounds**, une application d'Apple pour iPad et Mac, pratique pour apprendre.
- La **chaîne d'outils Swift** (*toolchain*) proposée sur swift.org, pour Linux et Windows : la commande `swift fichier.swift` exécute un fichier. Elle suffit pour les modules 1 à 3 de cette formation ; SwiftUI et le simulateur, eux, demandent un Mac avec Xcode.

> Les exemples de cette formation ont été relus avec soin, mais ils n'ont pas pu être compilés dans notre environnement de rédaction. Si un exemple ne fonctionne pas chez vous, Xcode vous indiquera la ligne en cause : n'hésitez pas à nous le signaler.

## Premier programme

```swift
// Un commentaire sur une ligne
/* Un commentaire
   sur plusieurs lignes */
print("Bonjour depuis Swift !")
```

```text
Bonjour depuis Swift !
```

Pas de fonction `main` obligatoire dans un playground ou un script : les instructions s'exécutent de haut en bas. Pas de point-virgule non plus en fin de ligne.

## Constantes et variables : let et var

- `let` déclare une **constante** : sa valeur ne change plus une fois affectée.
- `var` déclare une **variable** : sa valeur peut être modifiée.

```swift
let prenom = "Amina"
var age = 24
age += 1          // autorisé : age est une variable
// prenom = "Léa" // refusé : prenom est une constante
```

Si vous tentez de modifier une constante, le compilateur affiche une erreur du type *cannot assign to value: 'prenom' is a 'let' constant*.

> Règle d'usage : déclarez tout avec `let`, et passez à `var` seulement si la valeur doit vraiment changer. Xcode vous suggère d'ailleurs de remplacer un `var` jamais modifié par `let`.

## Les types de base

| Type | Contenu | Exemple |
|---|---|---|
| `Int` | nombre entier | `42`, `-7` |
| `Double` | nombre à virgule (double précision) | `3.14`, `15.5` |
| `Bool` | booléen | `true`, `false` |
| `String` | texte | `"Lyon"` |
| `Character` | un seul caractère | `"A"` (avec annotation) |

Swift **infère** le type à partir de la valeur : `let ville = "Lyon"` est un `String`, `let note = 15.5` un `Double`. Vous pouvez aussi l'**annoter** explicitement avec deux-points :

```swift
let quantite: Int = 3
let prixUnitaire: Double = 4.5
let initiale: Character = "A"
var estConnecte: Bool = false
```

L'annotation est utile quand la valeur ne suffit pas à indiquer le type voulu : `let ratio: Double = 2` stocke `2.0`, alors que `let ratio = 2` serait un `Int`.

## Aucune conversion implicite

Swift ne mélange jamais deux types numériques sans votre accord. Multiplier un `Int` par un `Double` est refusé ; il faut convertir explicitement :

```swift
let quantite = 3
let prixUnitaire = 4.5
let total = Double(quantite) * prixUnitaire   // 13.5
```

Cette rigueur évite les pertes de précision silencieuses. Dans l'autre sens, `Int(13.9)` vaut `13` : la partie décimale est **tronquée**, pas arrondie.

## Calculs et chaînes de caractères

Les opérateurs habituels sont disponibles : `+`, `-`, `*`, `/` et `%` (reste de la division entière). Attention : la division de deux `Int` est une **division entière**.

L'**interpolation** insère une valeur dans un texte avec `\(…)` :

```swift
let prenom = "Amina"
var age = 24
age += 1
let moyenne = 15.5
print("\(prenom) a \(age) ans et une moyenne de \(moyenne).")
print(7 / 2, 7 % 2, 7.0 / 2)
```

```text
Amina a 25 ans et une moyenne de 15.5.
3 1 3.5
```

`print` accepte plusieurs valeurs et les sépare par une espace. Quelques opérations utiles sur les chaînes : `+` pour concaténer, `.count` pour le nombre de caractères, `.isEmpty`, `.uppercased()`, `.lowercased()`, `.hasPrefix("…")`.

## Conditions : if et switch

```swift
let temperature = 28
if temperature > 30 {
    print("Canicule")
} else if temperature > 20 {
    print("Il fait bon")
} else {
    print("Prévoyez une veste")
}
```

Les parenthèses autour de la condition sont facultatives, les accolades obligatoires. La condition doit être un vrai `Bool` : `if temperature { … }` est refusé. Les opérateurs logiques sont `&&` (et), `||` (ou) et `!` (non).

`switch` est très puissant en Swift : il accepte des intervalles, doit être **exhaustif** (couvrir tous les cas, d'où le `default`) et ne « tombe » pas d'un cas au suivant, il n'y a donc pas de `break` à écrire.

```swift
let note = 14
switch note {
case 16...20:
    print("Très bien")
case 10..<16:
    print("Validé")
case 0..<10:
    print("À retravailler")
default:
    print("Note invalide")
}
```

```text
Validé
```

Deux opérateurs d'intervalle : `a...b` inclut `b` (intervalle fermé), `a..<b` l'exclut (intervalle semi-ouvert).

## Boucles

```swift
for tour in 1...3 {
    print("Tour \(tour)")
}
for valeur in stride(from: 10, through: 0, by: -5) {
    print(valeur)
}
var compteARebours = 2
while compteARebours > 0 {
    print("Encore \(compteARebours)")
    compteARebours -= 1
}
```

```text
Tour 1
Tour 2
Tour 3
10
5
0
Encore 2
Encore 1
```

- `for … in` parcourt un intervalle ou une collection ; si la variable de boucle est inutile, écrivez `for _ in 1...3`.
- `stride(from:through:by:)` inclut la borne d'arrivée, `stride(from:to:by:)` l'exclut.
- `while` teste la condition avant chaque tour ; `repeat { … } while condition` la teste après, donc exécute au moins un tour.

## À retenir

- `let` pour les constantes (à privilégier), `var` pour les variables.
- Types de base : `Int`, `Double`, `Bool`, `String`, `Character` ; Swift les infère, vous pouvez les annoter.
- Aucune conversion implicite : `Double(entier)`, `Int(decimal)` (qui tronque).
- Interpolation avec `\(valeur)` ; la division de deux `Int` est entière.
- `switch` est exhaustif, accepte les intervalles `a...b` et `a..<b`, sans `break`.

## Exercices

### Exercice 1 — Prix d'une commande

Déclarez le prix unitaire d'un livre (`12.5`) et une quantité (`4`), puis affichez « Total : 50.0 € ». Choisissez `let` ou `var` à bon escient.

```solution-swift
let prixUnitaire = 12.5
let quantite = 4
let total = prixUnitaire * Double(quantite)
print("Total : \(total) €")
// Total : 50.0 €  (un Double s'affiche toujours avec au moins une décimale)
```

### Exercice 2 — Catégorie d'âge

Avec un `switch`, affichez « Enfant » de 0 à 12 ans, « Adolescent » de 13 à 17 ans, « Adulte » à partir de 18 ans et « Âge invalide » sinon.

```solution-swift
let age = 15
switch age {
case 0...12:
    print("Enfant")
case 13...17:
    print("Adolescent")
case 18...:
    print("Adulte")      // 18... est un intervalle sans borne supérieure
default:
    print("Âge invalide") // les valeurs négatives
}
```

### Exercice 3 — Table de multiplication

Affichez la table de 7, de `7 x 1 = 7` à `7 x 10 = 70`, avec une boucle `for`.

```solution-swift
let table = 7
for i in 1...10 {
    print("\(table) x \(i) = \(table * i)")
}
```
"""

M1_L2 = r"""
## Le problème de l'absence de valeur

Un utilisateur n'a pas toujours renseigné son numéro de téléphone ; un texte saisi n'est pas toujours un nombre valide. Beaucoup de langages représentent cette absence par `null`, au risque de plantages quand on l'oublie. Swift traite le problème **dans le système de types** : une valeur qui peut manquer a un type différent.

## Les optionnels

Un **optionnel** (*optional*) contient soit une valeur, soit `nil` (rien). On l'écrit en ajoutant `?` au type :

```swift
var telephone: String? = nil      // pas encore de numéro
telephone = "01 00 00 00 01"     // maintenant une valeur

var age: Int = 30
// age = nil                      // refusé : Int n'est pas optionnel
```

`String?` et `String` sont deux types distincts : vous ne pouvez pas utiliser un `String?` là où un `String` est attendu sans **déballer** (*unwrap*) l'optionnel, c'est-à-dire vérifier qu'il contient bien une valeur.

De nombreuses fonctions renvoient un optionnel. Par exemple, `Int("42")` tente de convertir un texte en entier : le résultat est un `Int?`, qui vaut `42`, mais `Int("abc")` vaut `nil`.

> Si vous affichez directement un optionnel avec `print`, Swift écrit par exemple `Optional(42)` et le compilateur émet un avertissement. C'est le signe qu'il faut déballer la valeur avant de l'afficher.

## Déballer avec if let

`if let` crée une constante **non optionnelle** si l'optionnel contient une valeur, et exécute le bloc uniquement dans ce cas :

```swift
let saisies = ["12", "abc", "7", ""]
var total = 0
for saisie in saisies {
    if let nombre = Int(saisie) {
        total += nombre
        print("\(saisie) est valide")
    } else {
        print("'\(saisie)' est ignorée")
    }
}
print("Total : \(total)")
```

```text
12 est valide
'abc' est ignorée
7 est valide
'' est ignorée
Total : 19
```

Depuis Swift 5.7, quand la constante porte le même nom que l'optionnel, une forme courte est possible :

```swift
let pseudo: String? = "amina_dev"
if let pseudo {             // équivaut à : if let pseudo = pseudo
    print("Connecté en tant que \(pseudo)")
}
```

On peut enchaîner plusieurs déballages et conditions, séparés par des virgules : le bloc s'exécute seulement si **tout** réussit.

```swift
let texteLargeur = "3"
let texteHauteur = "4"
if let largeur = Int(texteLargeur), let hauteur = Int(texteHauteur), largeur > 0 {
    print("Aire : \(largeur * hauteur)")
}
```

## Sortir tôt avec guard let

`guard` exprime une **condition préalable** : si elle échoue, le bloc `else` doit quitter la portée (avec `return`, `throw`, `break` ou `continue`). Si elle réussit, la constante déballée reste disponible **après** le `guard`, ce qui évite d'imbriquer des blocs.

```swift
func messageBienvenue(pour prenom: String?) -> String {
    guard let prenom, !prenom.isEmpty else {
        return "Bienvenue !"
    }
    return "Bienvenue, \(prenom) !"
}

print(messageBienvenue(pour: "Lina"))
print(messageBienvenue(pour: nil))
print(messageBienvenue(pour: ""))
```

```text
Bienvenue, Lina !
Bienvenue !
Bienvenue !
```

| | `if let` | `guard let` |
|---|---|---|
| Portée de la valeur déballée | dans le bloc `if` | après le `guard`, jusqu'à la fin de la fonction |
| Usage typique | traiter un cas particulier | vérifier les préconditions en début de fonction |
| Bloc `else` | facultatif | obligatoire, doit sortir |

## Une valeur par défaut avec ??

L'opérateur **de coalescence** `??` (*nil-coalescing*) renvoie la valeur de l'optionnel si elle existe, sinon la valeur de droite :

```swift
let surnom: String? = nil
let affichage = surnom ?? "Anonyme"
print(affichage)
let quantite = Int("trois") ?? 1
print(quantite)
```

```text
Anonyme
1
```

Le résultat de `??` n'est pas optionnel : c'est la façon la plus concise de garantir une valeur.

## Le chaînage optionnel

Pour appeler une méthode ou lire une propriété sur un optionnel, utilisez `?.` : si l'optionnel vaut `nil`, toute l'expression vaut `nil` au lieu de planter.

```swift
let ville: String? = "Lyon"
let enMajuscules = ville?.uppercased()     // type String?, ici "LYON"
let longueur = ville?.count ?? 0           // 4

let aucuneVille: String? = nil
print(aucuneVille?.uppercased() ?? "inconnue")   // inconnue
```

Le chaînage se prolonge : `utilisateur?.adresse?.ville` vaut `nil` dès qu'un maillon manque. Vous le retrouverez avec les structures au module 2.

## Le déballage forcé avec ! : à éviter

Le point d'exclamation **force** le déballage : `Int("42")!` vaut `42`. Mais si l'optionnel est `nil`, le programme **s'arrête brutalement** avec l'erreur *Fatal error: Unexpectedly found nil while unwrapping an Optional value*.

```swift
let saisie = "abc"
// let nombre = Int(saisie)!   // plantage à l'exécution
let nombre = Int(saisie) ?? 0   // version sûre
```

> N'utilisez `!` que lorsque l'absence de valeur serait une erreur de programmation impossible en pratique (une URL écrite en dur et valide, par exemple). Dans une application, un plantage est vu par l'utilisateur ; préférez `if let`, `guard let` ou `??`.

Vous croiserez aussi des types comme `String!` (*optionnel implicitement déballé*) dans d'anciens codes UIKit : ils se comportent comme des optionnels mais sont déballés automatiquement, avec le même risque de plantage.

## À retenir

- Un type suivi de `?` peut contenir une valeur ou `nil` ; `String?` n'est pas un `String`.
- `if let` déballe pour un bloc ; `guard let … else { sortie }` déballe pour toute la suite de la fonction.
- `??` fournit une valeur par défaut et donne un résultat non optionnel.
- `?.` (chaînage optionnel) renvoie `nil` au lieu de planter.
- `!` force le déballage et plante si la valeur est absente : à réserver aux cas certains.

## Exercices

### Exercice 1 — Code postal

Écrivez une fonction `departement(depuis codePostal: String) -> String` qui renvoie les deux premiers caractères du code s'il contient exactement 5 chiffres, et « Code invalide » sinon. Utilisez `guard`.

```solution-swift
func departement(depuis codePostal: String) -> String {
    guard codePostal.count == 5, Int(codePostal) != nil else {
        return "Code invalide"
    }
    return String(codePostal.prefix(2))
}
print(departement(depuis: "69003"))   // 69
print(departement(depuis: "69A03"))   // Code invalide
// prefix(2) renvoie une sous-chaîne (Substring) : String(...) la convertit.
// Remarque : Int("-1234") est valide, un contrôle plus strict vérifierait chaque caractère.
```

### Exercice 2 — Corriger un code dangereux

Réécrivez ce code sans aucun `!`, en affichant « Âge inconnu » si la saisie n'est pas un nombre.

```swift
let saisie = "vingt"
let age = Int(saisie)!
print("Dans 10 ans, vous aurez \(age + 10) ans")
```

```solution-swift
let saisie = "vingt"
if let age = Int(saisie) {
    print("Dans 10 ans, vous aurez \(age + 10) ans")
} else {
    print("Âge inconnu")
}
```

### Exercice 3 — Valeurs par défaut

Une application lit un réglage `taillePolice: Int?` qui peut être absent. Affichez la taille à utiliser, 17 par défaut, en une seule ligne.

```solution-swift
let taillePolice: Int? = nil
print("Taille : \(taillePolice ?? 17)")   // Taille : 17
```
"""

M1_L3 = r"""
## Déclarer une fonction

Une fonction se déclare avec `func`, suivie de ses paramètres typés et, après `->`, du type de retour :

```swift
func aire(largeur: Double, hauteur: Double) -> Double {
    return largeur * hauteur
}
let surface = aire(largeur: 3, hauteur: 2.5)   // 7.5
```

Lorsque le corps de la fonction tient en **une seule expression**, le mot `return` peut être omis : `func double(_ x: Int) -> Int { x * 2 }`. Une fonction sans valeur de retour n'a pas de `->` (son type de retour est `Void`).

## Les étiquettes d'arguments

En Swift, l'appel d'une fonction se lit comme une phrase. Chaque paramètre a :

- une **étiquette d'argument** (*argument label*), écrite à l'appel ;
- un **nom de paramètre**, utilisé dans le corps de la fonction.

Par défaut, les deux sont identiques. Vous pouvez les distinguer, ou supprimer l'étiquette avec `_` :

```swift
func saluer(_ prenom: String, depuis ville: String = "Paris") -> String {
    "Bonjour \(prenom), de \(ville) !"
}

print(saluer("Amina"))
print(saluer("Lucas", depuis: "Lyon"))
```

```text
Bonjour Amina, de Paris !
Bonjour Lucas, de Lyon !
```

- `_ prenom` : pas d'étiquette à l'appel, on écrit simplement `saluer("Amina")`.
- `depuis ville` : l'appel utilise `depuis:`, le corps utilise `ville`.
- `= "Paris"` : **valeur par défaut**, le paramètre peut être omis à l'appel.

> Les conventions d'Apple (*API Design Guidelines*) recommandent de privilégier la clarté à l'appel : `deplacer(de: a, vers: b)` se lit mieux que `deplacer(a, b)`. Les arguments doivent être passés dans l'ordre de la déclaration.

## Paramètres variadiques et inout

Un paramètre **variadique** (`Int...`) accepte un nombre quelconque de valeurs, reçues sous forme de tableau :

```swift
func somme(_ nombres: Int...) -> Int {
    var total = 0
    for n in nombres { total += n }
    return total
}
print(somme(1, 2, 3, 4))
```

```text
10
```

Les paramètres sont des **constantes** dans le corps de la fonction. Pour modifier une variable de l'appelant, déclarez le paramètre `inout` et passez la variable précédée de `&` :

```swift
func doubler(_ valeur: inout Int) {
    valeur *= 2
}
var score = 21
doubler(&score)
print(score)
```

```text
42
```

Utilisez `inout` avec parcimonie : une fonction qui renvoie une nouvelle valeur est généralement plus lisible.

## Renvoyer plusieurs valeurs : les tuples

Un **tuple** regroupe plusieurs valeurs, éventuellement nommées. C'est pratique pour renvoyer deux résultats :

```swift
func minMax(_ valeurs: [Int]) -> (min: Int, max: Int)? {
    guard var mini = valeurs.first else { return nil }
    var maxi = mini
    for v in valeurs {
        if v < mini { mini = v }
        if v > maxi { maxi = v }
    }
    return (mini, maxi)
}

if let bornes = minMax([8, 3, 12, 5]) {
    print("De \(bornes.min) à \(bornes.max)")
}
```

```text
De 3 à 12
```

Le type de retour est optionnel car un tableau vide n'a ni minimum ni maximum. (`guard var` fonctionne comme `guard let` mais crée une variable.)

## Les fonctions sont des valeurs

Une fonction a un **type** qui décrit ses paramètres et son retour, par exemple `(Int, Int) -> Int`. On peut la ranger dans une constante ou la passer en paramètre :

```swift
func appliquer(_ operation: (Int, Int) -> Int, a: Int, b: Int) -> Int {
    operation(a, b)
}
func multiplier(_ x: Int, _ y: Int) -> Int { x * y }

print(appliquer(multiplier, a: 3, b: 4))
print(appliquer(+, a: 3, b: 4))
```

```text
12
7
```

Même les opérateurs comme `+` sont des fonctions de type `(Int, Int) -> Int`.

## Les closures

Une **closure** est une fonction anonyme, écrite directement là où on en a besoin, entre accolades. Sa forme complète place les paramètres et le type de retour avant le mot `in` :

```swift
let prix = [12, 5, 30, 8]
let decroissant = prix.sorted(by: { (a: Int, b: Int) -> Bool in
    return a > b
})
```

Swift permet d'alléger progressivement cette écriture :

```swift
let v1 = prix.sorted(by: { a, b in a > b })   // types inférés, return implicite
let v2 = prix.sorted(by: { $0 > $1 })         // paramètres abrégés $0, $1…
let v3 = prix.sorted { $0 > $1 }              // closure finale (trailing closure)
print(v3)
```

```text
[30, 12, 8, 5]
```

Quand la closure est le **dernier argument**, on peut l'écrire après les parenthèses : c'est la *trailing closure*, omniprésente en SwiftUI (`Button("OK") { … }`). Si c'est le seul argument, les parenthèses disparaissent.

> `$0` et `$1` sont parfaits pour les closures très courtes. Dès que la closure dépasse une ligne, nommez les paramètres : le code reste lisible.

## Les closures capturent leur environnement

Une closure peut utiliser des variables déclarées autour d'elle ; elle les **capture** et les garde en vie, même après la fin de la fonction qui les a créées :

```swift
func fabriquerCompteur() -> () -> Int {
    var total = 0
    return {
        total += 1
        return total
    }
}

let compteur = fabriquerCompteur()
print(compteur())
print(compteur())
print(compteur())
```

```text
1
2
3
```

Chaque appel à `fabriquerCompteur()` crée un nouveau `total` indépendant.

Lorsqu'une closure passée en paramètre est conservée pour être appelée **plus tard** (après le retour de la fonction), le paramètre doit être marqué `@escaping`. Vous le rencontrerez avec les anciennes API à *completion handler* ; la concurrence moderne (`async`/`await`, module 3) en réduit fortement l'usage.

## À retenir

- `func nom(etiquette parametre: Type = defaut) -> Retour` ; `_` supprime l'étiquette à l'appel.
- Une fonction d'une seule expression peut omettre `return`.
- `inout` + `&` modifie une variable de l'appelant ; un tuple renvoie plusieurs valeurs.
- Les fonctions sont des valeurs typées, comme `(Int, Int) -> Int`.
- Une closure `{ paramètres in corps }` s'abrège avec `$0` et s'écrit en *trailing closure* ; elle capture les variables qu'elle utilise.

## Exercices

### Exercice 1 — Prix TTC

Écrivez une fonction `prixTTC(_ ht: Double, taux: Double = 0.2) -> Double`, puis appelez-la pour 100 € HT avec le taux par défaut et avec un taux de 0.055.

```solution-swift
func prixTTC(_ ht: Double, taux: Double = 0.2) -> Double {
    ht * (1 + taux)
}
print(prixTTC(100))               // 120.0
print(prixTTC(100, taux: 0.055))  // environ 105.5 (calcul en virgule flottante)
```

### Exercice 2 — Filtrer avec une closure

Écrivez une fonction `garder(_ valeurs: [Int], si condition: (Int) -> Bool) -> [Int]`, puis utilisez-la pour garder les nombres pairs de `[1, 2, 3, 4, 5, 6]`.

```solution-swift
func garder(_ valeurs: [Int], si condition: (Int) -> Bool) -> [Int] {
    var resultat: [Int] = []
    for v in valeurs where condition(v) {
        resultat.append(v)
    }
    return resultat
}
print(garder([1, 2, 3, 4, 5, 6]) { $0 % 2 == 0 })   // [2, 4, 6]
// La closure est passée en trailing closure ; for ... where filtre les tours de boucle.
```

### Exercice 3 — Lire une signature

Comment appelle-t-on cette fonction pour envoyer « Bienvenue » à « amina@exemple.fr » sans pièce jointe ?

```swift
func envoyer(_ message: String, a destinataire: String, avecPieceJointe: Bool = false) { }
```

```solution-swift
envoyer("Bienvenue", a: "amina@exemple.fr")
// Le premier paramètre n'a pas d'étiquette (_), le second utilise l'étiquette « a »,
// et avecPieceJointe peut être omis grâce à sa valeur par défaut.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Modéliser avec Swift
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Regrouper des données : struct et class

Pour représenter un livre, un utilisateur ou un panier, Swift propose deux outils proches en apparence : la **structure** (`struct`) et la **classe** (`class`). Toutes deux ont des **propriétés** (données) et des **méthodes** (fonctions attachées). Leur différence fondamentale tient à ce qui se passe quand on les copie.

## Les structures

```swift
struct Livre {
    let titre: String
    var pages: Int
    var estLu = false

    func resume() -> String {
        "\(titre) (\(pages) pages)"
    }
}

let livre = Livre(titre: "Le Phare", pages: 180)
print(livre.resume())
```

```text
Le Phare (180 pages)
```

Swift génère automatiquement un **initialiseur membre à membre** (*memberwise initializer*) : `Livre(titre:pages:estLu:)`, où les propriétés ayant une valeur par défaut deviennent facultatives.

## Type valeur : la copie est indépendante

Une structure est un **type valeur** : l'affecter à une autre variable ou la passer à une fonction en crée une **copie**.

```swift
struct Point {
    var x: Int
    var y: Int
}

var a = Point(x: 1, y: 2)
var b = a        // copie
b.x = 10
print(a.x, b.x)
```

```text
1 10
```

Modifier `b` ne touche pas `a`. Les types de base de Swift (`Int`, `String`, `Array`, `Dictionary`…) sont eux aussi des structures. Les copies sont optimisées : un tableau n'est réellement dupliqué qu'au moment où l'une des copies est modifiée (*copy-on-write*).

Conséquence : une structure déclarée avec `let` est **entièrement** constante, même ses propriétés `var`. `let p = Point(x: 0, y: 0)` interdit `p.x = 5`.

## Méthodes mutating et propriétés calculées

Une méthode qui modifie les propriétés d'une structure doit être marquée `mutating`. Une **propriété calculée** n'est pas stockée : elle est recalculée à chaque lecture.

```swift
struct Panier {
    var articles: [String] = []

    var nombre: Int {            // propriété calculée
        articles.count
    }

    mutating func ajouter(_ article: String) {
        articles.append(article)
    }
}

var panier = Panier()
panier.ajouter("Clavier")
panier.ajouter("Souris")
print(panier.nombre)
```

```text
2
```

Un **observateur de propriété** (`willSet`, `didSet`) réagit à chaque modification ; dans `didSet`, `oldValue` contient l'ancienne valeur :

```swift
struct Thermostat {
    var consigne = 19 {
        didSet {
            print("Consigne : \(oldValue) -> \(consigne)")
        }
    }
}

var thermostat = Thermostat()
thermostat.consigne = 21
```

```text
Consigne : 19 -> 21
```

Enfin, `static` déclare une propriété ou une méthode attachée au **type** lui-même, partagée par toutes les instances : `static let tauxTVA = 0.2`, utilisé avec `Facture.tauxTVA`.

## Les classes

Une classe n'a pas d'initialiseur membre à membre : vous devez écrire un `init` qui donne une valeur à chaque propriété stockée.

```swift
class Compte {
    let titulaire: String
    var solde: Int

    init(titulaire: String, solde: Int) {
        self.titulaire = titulaire
        self.solde = solde
    }

    func deposer(_ montant: Int) {
        solde += montant          // pas de mutating dans une classe
    }
}
```

`self` désigne l'instance courante ; il est obligatoire ici pour distinguer la propriété du paramètre de même nom.

## Type référence : la copie est partagée

Une classe est un **type référence** : une affectation copie la **référence**, pas l'objet. Les deux constantes désignent le même compte.

```swift
let c1 = Compte(titulaire: "Amina", solde: 100)
let c2 = c1
c2.solde = 50
print(c1.solde, c2.solde)
print(c1 === c2)
```

```text
50 50
true
```

- `===` teste l'**identité** : s'agit-il du même objet en mémoire ?
- `let c2` empêche de faire pointer `c2` vers un autre compte, mais **pas** de modifier le compte lui-même.

## Héritage et cycle de vie

Seules les classes peuvent **hériter** d'une autre classe. Une méthode redéfinie est marquée `override` ; `super` appelle la version parente. Une classe marquée `final` ne peut pas avoir de sous-classe.

```swift
class Vehicule {
    let roues: Int
    init(roues: Int) {
        self.roues = roues
    }
    func description() -> String {
        "Véhicule à \(roues) roues"
    }
}

final class Velo: Vehicule {
    init() {
        super.init(roues: 2)
    }
    override func description() -> String {
        "Vélo (\(super.description()))"
    }
}

print(Velo().description())
```

```text
Vélo (Véhicule à 2 roues)
```

La mémoire des objets est gérée par **comptage de références** (ARC, *Automatic Reference Counting*) : un objet est libéré quand plus rien ne le référence, et sa méthode `deinit` est alors appelée. Deux objets qui se référencent mutuellement ne sont jamais libérés (*cycle de références*) ; on casse ce cycle avec une référence `weak`.

## Que choisir ?

| | `struct` | `class` |
|---|---|---|
| Copie | valeur indépendante | référence partagée |
| Initialiseur automatique | oui | non |
| Héritage | non (mais protocoles) | oui |
| Modification d'une propriété | `mutating`, impossible si `let` | possible même via `let` |
| Identité (`===`) | non | oui |

Apple recommande de **commencer par une structure** : les valeurs indépendantes évitent les modifications surprises à distance. Choisissez une classe quand vous avez besoin d'une identité partagée (un objet unique observé par plusieurs écrans, un modèle de vue en SwiftUI), de l'héritage, ou de l'interopérabilité avec des API Objective-C.

## À retenir

- `struct` = type valeur (copie indépendante) ; `class` = type référence (objet partagé).
- Les structures ont un initialiseur automatique ; leurs méthodes qui modifient sont `mutating`.
- Propriétés calculées (`var x: T { … }`), observateurs `didSet`, membres `static`.
- Les classes demandent un `init`, permettent l'héritage (`override`, `super`, `final`) et l'identité `===`.
- Par défaut, préférez une structure.

## Exercices

### Exercice 1 — Prédire l'affichage

Qu'affiche ce programme ? Et si `Score` était une classe (avec un `init`) ?

```swift
struct Score {
    var points: Int
}
var s1 = Score(points: 10)
var s2 = s1
s2.points += 5
print(s1.points, s2.points)
```

```solution-text
Avec une structure : « 10 15 ». s2 est une copie indépendante de s1.
Avec une classe : « 15 15 ». s1 et s2 référencent le même objet, modifié une seule fois.
```

### Exercice 2 — Une structure Rectangle

Créez une structure `Rectangle` avec `largeur` et `hauteur` (`Double`), une propriété calculée `aire` et une méthode `mutating func agrandir(facteur: Double)`.

```solution-swift
struct Rectangle {
    var largeur: Double
    var hauteur: Double

    var aire: Double {
        largeur * hauteur
    }

    mutating func agrandir(facteur: Double) {
        largeur *= facteur
        hauteur *= facteur
    }
}

var r = Rectangle(largeur: 2, hauteur: 3)
r.agrandir(facteur: 2)
print(r.aire)   // 24.0
```

### Exercice 3 — Corriger l'erreur

Pourquoi ce code est-il refusé ? Proposez deux corrections.

```swift
struct Compteur {
    var valeur = 0
    func incrementer() {
        valeur += 1
    }
}
```

```solution-swift
// Une méthode de structure ne peut pas modifier self sans être marquée mutating.
// Correction 1 : marquer la méthode mutating (l'instance devra être déclarée avec var).
struct Compteur {
    var valeur = 0
    mutating func incrementer() {
        valeur += 1
    }
}

// Correction 2 : utiliser une classe, si un compteur partagé est réellement souhaité.
final class CompteurPartage {
    var valeur = 0
    func incrementer() {
        valeur += 1
    }
}
// Une classe dont toutes les propriétés ont une valeur par défaut reçoit un init() vide automatique.
```
"""

M2_L2 = r"""
## Les énumérations

Une **énumération** (`enum`) définit un type dont les valeurs possibles forment une liste fermée. Elle remplace avantageusement des chaînes ou des entiers « magiques » :

```swift
enum Direction {
    case nord, sud, est, ouest
}

var cap = Direction.nord
cap = .ouest        // le type est connu : on peut omettre Direction
```

Combinée à `switch`, une énumération garantit que **tous les cas sont traités** : si vous ajoutez un cas plus tard, le compilateur signale chaque `switch` incomplet.

```swift
func symbole(_ d: Direction) -> String {
    switch d {
    case .nord: return "N"
    case .sud: return "S"
    case .est: return "E"
    case .ouest: return "O"
    }
}
```

Pas de `default` ici : tous les cas sont énumérés, ce qui est préférable.

## Valeurs brutes et CaseIterable

Une énumération peut associer à chaque cas une **valeur brute** (*raw value*) de type `String`, `Int`… Le protocole `CaseIterable` ajoute la liste `allCases`.

```swift
enum Niveau: String, CaseIterable {
    case debutant = "Débutant"
    case intermediaire = "Intermédiaire"
    case avance = "Avancé"
}

for niveau in Niveau.allCases {
    print(niveau.rawValue)
}
print(Niveau(rawValue: "Expert") == nil)
```

```text
Débutant
Intermédiaire
Avancé
true
```

`Niveau(rawValue:)` renvoie un **optionnel** : la valeur fournie peut ne correspondre à aucun cas. Si vous ne précisez pas de valeur avec un type `String`, la valeur brute est le nom du cas.

## Valeurs associées

Chaque cas peut aussi transporter des **valeurs associées**, différentes d'un cas à l'autre. C'est l'un des outils les plus expressifs de Swift :

```swift
enum Paiement {
    case carte(finNumero: String)
    case virement(reference: String, montant: Int)
    case especes
}

func libelle(_ paiement: Paiement) -> String {
    switch paiement {
    case .carte(let fin):
        return "Carte se terminant par \(fin)"
    case .virement(let reference, let montant) where montant >= 1000:
        return "Gros virement \(reference)"
    case .virement(let reference, _):
        return "Virement \(reference)"
    case .especes:
        return "Espèces"
    }
}

print(libelle(.carte(finNumero: "4242")))
print(libelle(.virement(reference: "V-17", montant: 1500)))
print(libelle(.virement(reference: "V-18", montant: 40)))
print(libelle(.especes))
```

```text
Carte se terminant par 4242
Gros virement V-17
Virement V-18
Espèces
```

- `let` dans le motif extrait les valeurs associées ; `_` ignore celles qui ne servent pas.
- `where` ajoute une condition à un cas ; les cas sont testés dans l'ordre.
- Pour tester un seul cas, `if case .carte(let fin) = paiement { … }` évite un `switch` complet.

Une énumération peut avoir des méthodes et des propriétés calculées, comme une structure. Vous utiliserez ce modèle au module 5 pour représenter l'état d'un écran : chargement, données chargées ou erreur avec son message.

## Les protocoles

Un **protocole** décrit un **contrat** : des propriétés et des méthodes qu'un type s'engage à fournir, sans dire comment. Structures, classes et énumérations peuvent s'y **conformer**.

```swift
protocol Forme {
    var nom: String { get }
    func aire() -> Double
}

struct Rectangle: Forme {
    let largeur: Double
    let hauteur: Double
    var nom: String { "Rectangle" }
    func aire() -> Double { largeur * hauteur }
}

struct Carre: Forme {
    let cote: Double
    var nom: String { "Carré" }
    func aire() -> Double { cote * cote }
}
```

`{ get }` signifie que la propriété doit être lisible ; le type conforme peut la stocker ou la calculer.

Un protocole s'utilise comme un type : `[any Forme]` est un tableau pouvant contenir n'importe quelle forme. Le mot `any` (Swift 5.6 et suivants) rappelle que le type concret n'est connu qu'à l'exécution.

## Les extensions

Une **extension** ajoute des fonctionnalités à un type existant, même à un type que vous n'avez pas écrit. Appliquée à un protocole, elle fournit une **implémentation par défaut** à tous les types conformes :

```swift
extension Forme {
    func decrire() -> String {
        "\(nom) d'aire \(aire())"
    }
}

let formes: [any Forme] = [Rectangle(largeur: 3, hauteur: 4), Carre(cote: 2)]
for forme in formes {
    print(forme.decrire())
}
```

```text
Rectangle d'aire 12.0
Carré d'aire 4.0
```

```swift
extension Int {
    var estPair: Bool { self % 2 == 0 }
}
print(10.estPair)   // true
```

Les extensions servent aussi à **organiser** le code : on regroupe souvent la conformance à un protocole dans une extension dédiée (`extension Livre: CustomStringConvertible { … }`).

## Les protocoles de la bibliothèque standard

| Protocole | Ce qu'il permet | Remarque |
|---|---|---|
| `Equatable` | comparer avec `==` | généré automatiquement pour une structure dont toutes les propriétés sont `Equatable` |
| `Hashable` | être clé de dictionnaire ou élément d'ensemble | généré de la même façon |
| `Comparable` | comparer avec `<`, trier | il faut écrire `static func <` |
| `CustomStringConvertible` | choisir le texte affiché par `print` | propriété `description` |
| `Identifiable` | avoir un identifiant stable `id` | indispensable pour les listes SwiftUI |
| `Codable` | se convertir en JSON et inversement | module 5 |

```swift
struct Temperature: CustomStringConvertible, Comparable {
    let degres: Int
    var description: String { "\(degres) °C" }
    static func < (a: Temperature, b: Temperature) -> Bool {
        a.degres < b.degres
    }
}

let releves = [Temperature(degres: 21), Temperature(degres: 17), Temperature(degres: 25)]
print(releves.max()!)
print(releves.sorted())
```

```text
25 °C
[17 °C, 21 °C, 25 °C]
```

`Comparable` hérite d'`Equatable`, dont `==` est ici généré automatiquement. `print` d'un tableau utilise la `description` de chaque élément. (Le `!` est acceptable ici : le tableau, écrit en dur, n'est pas vide.)

## À retenir

- `enum` définit une liste fermée de cas ; `switch` doit les couvrir tous.
- Valeurs brutes (`rawValue`, `init?(rawValue:)`) et `CaseIterable` pour `allCases`.
- Les valeurs associées font porter des données différentes à chaque cas ; on les extrait avec `case .x(let v)`.
- Un protocole est un contrat ; une extension ajoute des méthodes, y compris des implémentations par défaut à un protocole.
- `Equatable`, `Hashable`, `Comparable`, `CustomStringConvertible`, `Identifiable` et `Codable` reviennent sans cesse en iOS.

## Exercices

### Exercice 1 — Feu tricolore

Créez une énumération `Feu` (rouge, orange, vert) avec une méthode `suivant() -> Feu` (vert → orange → rouge → vert).

```solution-swift
enum Feu {
    case rouge, orange, vert

    func suivant() -> Feu {
        switch self {
        case .vert: return .orange
        case .orange: return .rouge
        case .rouge: return .vert
        }
    }
}
print(Feu.vert.suivant())   // orange
```

### Exercice 2 — Résultat d'un téléchargement

Modélisez un téléchargement qui peut être `enCours(pourcentage: Int)`, `termine(taille: Int)` ou `echoue(message: String)`, puis écrivez une fonction qui renvoie un texte pour chaque cas.

```solution-swift
enum Telechargement {
    case enCours(pourcentage: Int)
    case termine(taille: Int)
    case echoue(message: String)
}

func texte(_ t: Telechargement) -> String {
    switch t {
    case .enCours(let p): return "En cours : \(p) %"
    case .termine(let taille): return "Terminé (\(taille) Ko)"
    case .echoue(let message): return "Échec : \(message)"
    }
}
print(texte(.enCours(pourcentage: 40)))   // En cours : 40 %
```

### Exercice 3 — Un protocole Notable

Déclarez un protocole `Notable` exigeant `var note: Int { get }`, ajoutez par extension une propriété `estReussi` (note ≥ 10), et rendez une structure `Examen` conforme.

```solution-swift
protocol Notable {
    var note: Int { get }
}

extension Notable {
    var estReussi: Bool { note >= 10 }
}

struct Examen: Notable {
    let matiere: String
    let note: Int
}

print(Examen(matiere: "Swift", note: 14).estReussi)   // true
```
"""

M2_L3 = r"""
## Les tableaux

Un **tableau** (`Array`) est une liste ordonnée de valeurs du même type. Son type s'écrit `[Element]` :

```swift
var villes: [String] = ["Paris", "Lyon"]
villes.append("Lille")
villes.insert("Nantes", at: 0)
villes.remove(at: 1)               // retire "Paris"
print(villes)
print(villes.count, villes[0])
```

```text
["Nantes", "Lyon", "Lille"]
3 Nantes
```

- Les indices commencent à 0. Lire `villes[10]` **plante** (*Index out of range*) : vérifiez avec `villes.indices.contains(10)` ou utilisez `first` et `last`, qui renvoient des optionnels.
- `isEmpty`, `contains("Lyon")`, `firstIndex(of:)` et `for (index, ville) in villes.enumerated()` sont d'usage courant.
- Un tableau déclaré avec `let` ne peut pas être modifié (type valeur).

## Les dictionnaires et les ensembles

Un **dictionnaire** associe des clés uniques à des valeurs : `[Clé: Valeur]`. Lire une clé renvoie un **optionnel**, car elle peut être absente.

```swift
var stocks: [String: Int] = ["pommes": 10, "poires": 4]
stocks["kiwis"] = 7                 // ajout
stocks["poires"] = nil              // suppression
let pommes = stocks["pommes"] ?? 0  // 10
```

L'ordre de parcours d'un dictionnaire **n'est pas garanti**. Pour un affichage stable, triez les clés :

```swift
let mots = ["swift", "ios", "swift", "xcode", "swift"]
var compte: [String: Int] = [:]
for mot in mots {
    compte[mot, default: 0] += 1
}
for cle in compte.keys.sorted() {
    print("\(cle) : \(compte[cle, default: 0])")
}
```

```text
ios : 1
swift : 3
xcode : 1
```

L'indice `[cle, default: 0]` fournit une valeur de départ si la clé est absente : idéal pour compter.

Un **ensemble** (`Set`) contient des valeurs uniques, sans ordre. Il est très rapide pour tester l'appartenance (`contains`) et propose `union`, `intersection`, `subtracting`. Les éléments d'un ensemble et les clés d'un dictionnaire doivent être `Hashable`.

## Transformer une collection : map, filter, reduce, sorted

Les collections Swift offrent des méthodes qui prennent une closure et évitent d'écrire des boucles :

| Méthode | Rôle | Résultat |
|---|---|---|
| `map` | transforme chaque élément | tableau de même taille |
| `filter` | garde les éléments qui vérifient une condition | tableau plus court |
| `reduce` | combine tous les éléments en une valeur | une valeur |
| `sorted` | trie | nouveau tableau trié |
| `compactMap` | transforme et retire les `nil` | tableau sans optionnels |
| `first(where:)` | premier élément qui convient | optionnel |
| `contains(where:)`, `allSatisfy` | teste au moins un / tous les éléments | `Bool` |

```swift
struct Livre {
    let titre: String
    let pages: Int
    let note: Int
}

let livres = [
    Livre(titre: "Rue des Lilas", pages: 320, note: 4),
    Livre(titre: "Le Phare", pages: 180, note: 5),
    Livre(titre: "Nord", pages: 240, note: 3),
    Livre(titre: "Les Saisons", pages: 410, note: 5),
]

let favoris = livres.filter { $0.note == 5 }.map { $0.titre }
print(favoris)

let totalPages = livres.reduce(0) { total, livre in total + livre.pages }
print(totalPages)

let parLongueur = livres.sorted { $0.pages < $1.pages }.map(\.titre)
print(parLongueur)

print(["4", "x", "10"].compactMap { Int($0) })
print(livres.allSatisfy { $0.pages > 100 })
```

```text
["Le Phare", "Les Saisons"]
1150
["Le Phare", "Nord", "Rue des Lilas", "Les Saisons"]
[4, 10]
true
```

- `reduce(0) { … }` part de la valeur initiale 0 et ajoute les pages livre après livre.
- `map(\.titre)` utilise un **chemin de clé** (*key path*) : c'est un raccourci pour `map { $0.titre }`.
- Ces méthodes ne modifient pas le tableau d'origine ; `sort()` (sans *ed*) trie un tableau `var` **sur place**.

> Enchaîner `filter`, `map` et `sorted` produit un code très lisible. Pour des collections de plusieurs millions d'éléments, mesurez avant d'optimiser : la lisibilité d'abord.

## Les génériques

Vous utilisez déjà des **génériques** sans le savoir : `[Int]` est un raccourci de `Array<Int>`, `Int?` de `Optional<Int>`, `[String: Int]` de `Dictionary<String, Int>`. Un générique est un code écrit **une fois** pour **n'importe quel type**, désigné par un paramètre de type entre chevrons.

```swift
func premierOuDefaut<T>(_ valeurs: [T], defaut: T) -> T {
    valeurs.first ?? defaut
}
print(premierOuDefaut([3, 8], defaut: 0))
print(premierOuDefaut([String](), defaut: "vide"))
```

```text
3
vide
```

`T` est remplacé par `Int` au premier appel et par `String` au second ; le compilateur vérifie que `valeurs` et `defaut` ont bien le même type.

Un type peut aussi être générique :

```swift
struct Pile<Element> {
    private var elements: [Element] = []

    var estVide: Bool { elements.isEmpty }

    mutating func empiler(_ element: Element) {
        elements.append(element)
    }

    mutating func depiler() -> Element? {
        elements.popLast()
    }
}

var historique = Pile<String>()
historique.empiler("Accueil")
historique.empiler("Détail")
print(historique.depiler() ?? "rien")
print(historique.depiler() ?? "rien")
print(historique.depiler() ?? "rien")
```

```text
Détail
Accueil
rien
```

## Les contraintes de type

Souvent, le code générique a besoin d'une capacité : comparer, additionner, afficher… On **contraint** alors le paramètre de type à un protocole :

```swift
func plusGrand<T: Comparable>(_ a: T, _ b: T) -> T {
    a > b ? a : b
}
print(plusGrand(3, 9), plusGrand("pomme", "kiwi"))
```

```text
9 pomme
```

Sans la contrainte `T: Comparable`, l'opérateur `>` serait refusé : rien ne garantirait que `T` sache se comparer. Une clause `where` permet des contraintes plus fines (`where T: Hashable`).

En SwiftUI, vous verrez constamment `some View` : c'est un **type opaque**. La fonction renvoie un type précis, connu du compilateur, mais qu'elle ne nomme pas. Contrairement à `any`, le type concret ne change pas d'un appel à l'autre.

## À retenir

- `[T]` (tableau ordonné), `[K: V]` (dictionnaire, lecture optionnelle), `Set<T>` (valeurs uniques).
- Un indice hors limites fait planter ; `first`, `last` et `[cle, default:]` sont plus sûrs.
- `map`, `filter`, `reduce`, `sorted`, `compactMap` transforment sans modifier l'original.
- Un générique (`<T>`) s'écrit une fois pour tous les types ; une contrainte (`T: Comparable`) exige une capacité.
- `some View` est un type opaque : un type précis que la fonction ne nomme pas.

## Exercices

### Exercice 1 — Statistiques de notes

À partir de `let notes = [12, 15, 8, 17, 10]`, calculez la somme, le nombre de notes supérieures ou égales à 10, et les notes triées par ordre décroissant.

```solution-swift
let notes = [12, 15, 8, 17, 10]
let somme = notes.reduce(0, +)                 // 62
let reussites = notes.filter { $0 >= 10 }.count // 4
let triees = notes.sorted(by: >)               // [17, 15, 12, 10, 8]
// reduce(0, +) et sorted(by: >) passent directement les opérateurs comme fonctions.
```

### Exercice 2 — Regrouper par initiale

Regroupez `["Amina", "Lucas", "Anaïs", "Léo"]` dans un dictionnaire `[Character: [String]]` dont la clé est l'initiale.

```solution-swift
let prenoms = ["Amina", "Lucas", "Anaïs", "Léo"]
var groupes: [Character: [String]] = [:]
for prenom in prenoms {
    if let initiale = prenom.first {
        groupes[initiale, default: []].append(prenom)
    }
}
// groupes["A"] == ["Amina", "Anaïs"], groupes["L"] == ["Lucas", "Léo"]
// Variante en une ligne : Dictionary(grouping: prenoms) { $0.first! }
```

### Exercice 3 — Une file d'attente générique

Écrivez une structure générique `File<Element>` (premier entré, premier sorti) avec `enfiler(_:)` et `defiler() -> Element?`.

```solution-swift
struct File<Element> {
    private var elements: [Element] = []

    mutating func enfiler(_ element: Element) {
        elements.append(element)
    }

    mutating func defiler() -> Element? {
        elements.isEmpty ? nil : elements.removeFirst()
    }
}

var file = File<Int>()
file.enfiler(1)
file.enfiler(2)
print(file.defiler() ?? -1)   // 1
// removeFirst() plante sur un tableau vide : d'où le test isEmpty préalable.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Que se passe-t-il à la compilation de ce code ?", 'let ville = "Lyon"\nville = "Paris"',
     ["ville vaut désormais \"Paris\"", "Une erreur : le type de ville n'est pas précisé",
      "Un avertissement, puis ville vaut \"Paris\"", "Une erreur : ville est une constante"], [3],
     "let déclare une constante : la réaffecter est refusé par le compilateur. Il faudrait var. Le type, lui, est inféré (String) et n'a pas besoin d'être écrit."),
    ("single", "Que vaut l'expression 7 / 2 lorsque les deux nombres sont des Int ?", None,
     ["3.5", "4", "3", "Une erreur de compilation"], [2],
     "La division de deux entiers est une division entière : le résultat est 3 et le reste (1) s'obtient avec %. Pour 3.5, il faut des Double, par exemple 7.0 / 2."),
    ("single", "Pourquoi cette ligne est-elle refusée ?", "let quantite = 3\nlet total = quantite * 4.5",
     ["Swift ne convertit jamais implicitement un Int en Double", "4.5 n'est pas un nombre valide",
      "Il manque des parenthèses", "Une constante ne peut pas servir dans un calcul"], [0],
     "quantite est inféré comme Int et 4.5 comme Double : Swift refuse de les mélanger. On écrit Double(quantite) * 4.5."),
    ("multiple", "Quelles écritures donnent un String non optionnel à partir de nom: String? ?", None,
     ["nom ?? \"Inconnu\"", "nom?.uppercased()", "if let nom { /* nom est un String ici */ }", "nom!  (sans risque)"], [0, 2],
     "?? fournit une valeur par défaut et if let déballe la valeur dans le bloc. nom?.uppercased() reste optionnel (String?), et nom! plante si nom vaut nil : ce n'est pas sans risque."),
    ("single", "Que renvoie Int(\"abc\") ?", None,
     ["0", "nil", "Une erreur qui arrête le programme", "\"abc\""], [1],
     "La conversion d'un texte en entier peut échouer : elle renvoie un Int? qui vaut nil quand le texte n'est pas un nombre. Aucun plantage tant qu'on ne force pas le déballage."),
    ("single", "Que doit obligatoirement faire le bloc else d'un guard ?", None,
     ["Afficher un message d'erreur", "Affecter une valeur par défaut",
      "Rien de particulier", "Quitter la portée courante (return, throw, break, continue…)"], [3],
     "guard exprime une précondition : si elle échoue, l'exécution ne doit pas continuer après le guard. Le compilateur exige donc une sortie de la portée."),
    ("true_false", "Après « guard let prenom = saisie else { return } », la constante prenom est utilisable jusqu'à la fin de la fonction.", None,
     ["Vrai", "Faux"], [0],
     "C'est tout l'intérêt de guard : la valeur déballée reste disponible après l'instruction, contrairement à if let dont la valeur n'existe que dans le bloc."),
    ("single", "Comment appelle-t-on cette fonction ?", "func saluer(_ prenom: String, depuis ville: String = \"Paris\") -> String",
     ["saluer(prenom: \"Amina\", ville: \"Lyon\")", "saluer(\"Amina\", depuis: \"Lyon\")",
      "saluer(\"Amina\", ville: \"Lyon\")", "saluer(_: \"Amina\", depuis: \"Lyon\")"], [1],
     "_ supprime l'étiquette du premier argument ; le second utilise son étiquette d'argument « depuis », le nom ville ne servant que dans le corps. ville pourrait aussi être omis grâce à sa valeur par défaut."),
    ("single", "Qu'affiche ce code ?", "let n = [5, 1, 3].sorted { $0 > $1 }\nprint(n)",
     ["[1, 3, 5]", "[5, 1, 3]", "[5, 3, 1]", "true"], [2],
     "La closure renvoie true quand le premier élément doit passer avant le second : $0 > $1 trie donc par ordre décroissant."),
    ("multiple", "Quelles affirmations sur les closures sont exactes ?", None,
     ["Une closure peut capturer des variables déclarées autour d'elle",
      "Une closure placée en dernier argument peut s'écrire après les parenthèses",
      "$0 désigne le premier paramètre d'une closure",
      "Une closure ne peut pas être stockée dans une constante"], [0, 1, 2],
     "Les closures capturent leur environnement (le compteur de la leçon), s'écrivent en trailing closure et disposent des noms abrégés $0, $1… Ce sont des valeurs : on peut les ranger dans une constante ou une propriété."),
]

QUIZ_M2 = [
    ("single", "Qu'affiche ce code ?", "struct P { var x: Int }\nvar a = P(x: 1)\nvar b = a\nb.x = 5\nprint(a.x)",
     ["1", "5", "Une erreur", "nil"], [0],
     "Une structure est un type valeur : b est une copie indépendante de a. Modifier b.x ne change pas a.x, qui vaut toujours 1."),
    ("single", "Même question avec une classe : que vaut a.x ?", "final class P {\n    var x: Int\n    init(x: Int) { self.x = x }\n}\nlet a = P(x: 1)\nlet b = a\nb.x = 5\nprint(a.x)",
     ["1", "Une erreur car b est une constante", "5", "nil"], [2],
     "Une classe est un type référence : a et b désignent le même objet. let interdit de changer de référence, pas de modifier l'objet. a.x vaut donc 5."),
    ("single", "Pourquoi une méthode de structure qui modifie une propriété doit-elle être marquée mutating ?", None,
     ["Pour la rendre plus rapide", "Pour qu'elle puisse être appelée sur une constante let",
      "C'est facultatif, simple convention", "Parce qu'elle modifie self, qui est une valeur"], [3],
     "Les structures étant des valeurs, modifier une propriété revient à modifier self : Swift l'exige de façon explicite avec mutating. Une telle méthode ne peut pas être appelée sur une instance déclarée avec let."),
    ("multiple", "Quelles capacités sont réservées aux classes ?", None,
     ["L'héritage d'un autre type de même nature", "La conformance à un protocole",
      "Le test d'identité avec ===", "Les propriétés calculées"], [0, 2],
     "Seules les classes héritent d'une classe et ont une identité testable avec ===. Structures, classes et énumérations peuvent toutes se conformer à des protocoles et avoir des propriétés calculées."),
    ("single", "Que vaut Niveau(rawValue: \"Expert\") si Niveau n'a pas de cas dont la valeur brute est \"Expert\" ?", None,
     ["Une erreur de compilation", "Le premier cas de l'énumération", "nil", "Un plantage à l'exécution"], [2],
     "L'initialiseur à partir d'une valeur brute renvoie un optionnel : il vaut nil quand aucun cas ne correspond."),
    ("single", "Qu'affiche ce code ?", "enum Etat {\n    case erreur(String)\n    case ok\n}\nlet e = Etat.erreur(\"Réseau\")\nswitch e {\ncase .erreur(let m): print(\"Erreur : \" + m)\ncase .ok: print(\"OK\")\n}",
     ["OK", "Erreur : Réseau", "erreur(\"Réseau\")", "Rien, il manque default"], [1],
     "Le cas .erreur porte une valeur associée que le motif case .erreur(let m) extrait. Le switch couvre les deux cas : aucun default n'est nécessaire."),
    ("true_false", "Une extension de protocole peut fournir une implémentation par défaut à tous les types conformes.", None,
     ["Vrai", "Faux"], [0],
     "extension Forme { func decrire() … } ajoute decrire() à Rectangle, Carre et toute future forme, sans rien écrire dans ces types."),
    ("single", "Que vaut [1, 2, 3, 4].filter { $0 % 2 == 0 }.map { $0 * 10 } ?", None,
     ["[10, 20, 30, 40]", "60", "[20, 40]", "[2, 4]"], [2],
     "filter garde les nombres pairs, [2, 4], puis map multiplie chacun par 10 : [20, 40]."),
    ("single", "Quel est le type de stocks[\"pommes\"] si stocks est un [String: Int] ?", None,
     ["Int?", "Int", "String", "[Int]"], [0],
     "La clé peut être absente : la lecture d'un dictionnaire renvoie un optionnel. On écrit souvent stocks[\"pommes\"] ?? 0 ou stocks[\"pommes\", default: 0]."),
    ("multiple", "À propos de func plusGrand<T: Comparable>(_ a: T, _ b: T) -> T, quelles affirmations sont exactes ?", None,
     ["Elle fonctionne avec Int et avec String", "a et b doivent être du même type",
      "Elle accepte un Int et un String dans le même appel", "Sans « : Comparable », l'opérateur > serait refusé dans le corps"], [0, 1, 3],
     "T est remplacé par un seul type à chaque appel, qui doit être Comparable (Int, String le sont). Mélanger Int et String est impossible. La contrainte est ce qui autorise > dans le corps."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les bases du langage Swift",
        "description": "Constantes et variables, types, conditions et boucles, optionnels, fonctions et closures.",
        "status": "published",
        "lessons": [
            ("decouvrir-swift", "Découvrir Swift : constantes, variables et types",
             "let et var, types de base, inférence, interpolation, switch et boucles.", M1_L1, 45),
            ("optionnels", "Les optionnels",
             "?, nil, if let, guard let, ??, chaînage optionnel et dangers de !.", M1_L2, 50),
            ("fonctions-closures", "Fonctions et closures",
             "Étiquettes d'arguments, valeurs par défaut, inout, tuples, closures et capture.", M1_L3, 50),
        ],
        "quiz": ("Quiz — Les bases du langage Swift", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Modéliser avec Swift",
        "description": "Structures et classes, énumérations, protocoles et extensions, collections et génériques.",
        "status": "published",
        "lessons": [
            ("structures-classes", "Structures et classes",
             "Types valeur et référence, mutating, propriétés calculées, init, héritage.", M2_L1, 50),
            ("enumerations-protocoles", "Énumérations, protocoles et extensions",
             "Valeurs brutes et associées, protocoles, extensions, protocoles standard.", M2_L2, 50),
            ("collections-generiques", "Collections et génériques",
             "Array, Dictionary, Set, map/filter/reduce/sorted, génériques et contraintes.", M2_L3, 55),
        ],
        "quiz": ("Quiz — Modéliser avec Swift", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Erreurs, concurrence et premiers écrans",
        "description": "Gérer les erreurs, programmer avec async/await et les actors, découvrir Xcode et SwiftUI.",
        "status": "published",
        "lessons": [
            ("gestion-erreurs", "Gérer les erreurs",
             "throws, try, do/catch, try?, defer et le type Result.", _m35.M3_L1, 50),
            ("concurrence", "La concurrence moderne",
             "async/await, Task, async let, annulation, actors et @MainActor.", _m35.M3_L2, 55),
            ("xcode-swiftui", "Xcode et premières vues SwiftUI",
             "Structure d'un projet, vues, modificateurs, VStack/HStack/ZStack et List.", _m35.M3_L3, 55),
        ],
        "quiz": ("Quiz — Erreurs, concurrence et premiers écrans", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Construire l'interface avec SwiftUI",
        "description": "État et flux de données, architecture MVVM, listes et navigation, formulaires et accessibilité.",
        "status": "published",
        "lessons": [
            ("etat-flux-donnees", "État, flux de données et MVVM",
             "@State, @Binding, @Observable et ObservableObject, environnement, MVVM.", _m35.M4_L1, 55),
            ("listes-navigation", "Listes et navigation",
             "List, ForEach, Identifiable, NavigationStack, sheets, alertes et barre d'outils.", _m35.M4_L2, 50),
            ("formulaires-accessibilite", "Formulaires, images et accessibilité",
             "Form, validation, images et SF Symbols, Dynamic Type et VoiceOver.", _m35.M4_L3, 55),
        ],
        "quiz": ("Quiz — Construire l'interface avec SwiftUI", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Données, réseau et publication",
        "description": "Appeler une API, décoder du JSON, persister localement, tester, puis publier une application.",
        "status": "published",
        "lessons": [
            ("reseau-codable", "Réseau avec URLSession et Codable",
             "Décodage JSON, requêtes async, erreurs HTTP et états de chargement.", _m35.M5_L1, 55),
            ("persistance-tests", "Persistance et tests",
             "UserDefaults, fichiers, aperçu de SwiftData, XCTest et Swift Testing.", _m35.M5_L2, 50),
            ("mini-projet-bibliotheque", "Mini-projet : une bibliothèque avec favoris",
             "API fictive, liste et détail, erreurs, favoris locaux, tests puis principes de publication.", _m35.M5_L3, 55),
        ],
        "quiz": ("Quiz — Données, réseau et publication", _m35.QUIZ_M5),
    },
]
