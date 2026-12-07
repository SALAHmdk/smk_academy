"""Contenu de la formation « Kotlin pour Android » (SMK Academy).

Blocs ```kotlin pour le code, ```text pour la sortie de la console, ```solution-kotlin pour les corrections.
Aucun compilateur Kotlin ni SDK Android n'était disponible lors de la rédaction : le code a été relu
attentivement, et la logique des programmes suivis d'une sortie ```text a été vérifiée en la transposant
dans un autre langage (voir content/reports/kotlin.md). scripts/check_code_blocks.py n'exécute pas Kotlin.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("kotlin_m3_m5", _Path(__file__).with_name("kotlin_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "kotlin",
    "title": "Kotlin pour Android",
    "subtitle": "Créer des applications Android modernes.",
    "description": (
        "Kotlin est le langage recommandé par Google pour Android ; cette formation commence par le langage lui-même : variables, sécurité vis-à-vis de null, fonctions et lambdas, "
        "classes, data classes et sealed classes, collections, gestion des erreurs, coroutines et Flow. "
        "Vous construirez ensuite des écrans avec Jetpack Compose, organiserez votre application selon l'architecture MVVM, "
        "stockerez des données avec Room et DataStore et les synchroniserez avec une API. "
        "Le mini-projet final assemble le tout dans une application de liste de tâches ; chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Développement mobile",
    "category_slug": "developpement-mobile",
    "topic": "Kotlin",
    "cover_label": "Kt",
    "level": "intermediaire",
    "duration_minutes": 780,
    "objectives": [
        "Maîtriser la syntaxe Kotlin",
        "Créer des écrans avec Jetpack Compose",
        "Stocker et synchroniser des données",
    ],
    "prerequisites": ["Bases d'un langage de programmation (variables, conditions, boucles, fonctions)"],
    "status": "published",
    "is_premium": False,
    "position": 53,
}

# ---------------------------------------------------------------------------
# Module 1 — Les bases du langage Kotlin
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que Kotlin ?

**Kotlin** est un langage de programmation créé par l'entreprise JetBrains (éditrice de l'environnement IntelliJ IDEA). Il est **à typage statique** : le type de chaque valeur est connu dès la compilation, ce qui permet de détecter beaucoup d'erreurs avant même de lancer le programme.

Kotlin est compilé en **bytecode** pour la machine virtuelle Java (JVM) : il peut donc utiliser toutes les bibliothèques Java, et une application peut mélanger des fichiers Java et Kotlin. Il existe aussi des variantes qui ciblent JavaScript ou du code natif (Kotlin Multiplatform), mais cette formation se concentre sur la JVM et Android.

Pourquoi Kotlin pour Android ?

- **Google le recommande** depuis 2019 comme langage principal pour Android ; la documentation officielle et les bibliothèques récentes (Jetpack Compose notamment) sont pensées pour lui.
- **Concision** : moins de code « de cérémonie » qu'en Java pour un même résultat.
- **Sécurité face à `null`** : le compilateur distingue les valeurs qui peuvent être absentes de celles qui ne le peuvent pas (leçon suivante).
- **Coroutines** : une manière lisible d'écrire du code asynchrone (réseau, base de données) sans bloquer l'interface.

## Les outils

| Outil | Usage dans la formation |
|---|---|
| **Kotlin Playground** (dans le navigateur, sur le site officiel de Kotlin) | Tester rapidement les petits programmes des modules 1 et 2, sans rien installer. |
| **IntelliJ IDEA** | Écrire des programmes Kotlin « console » plus longs. |
| **Android Studio** | L'environnement officiel pour Android, basé sur IntelliJ. Indispensable à partir du module 3. |

Les modules 1 et 2 utilisent uniquement des programmes console : vous pouvez les exécuter dans le Playground. Les bibliothèques de coroutines (module 3) sont aussi disponibles dans le Playground ; pour Android, Android Studio s'occupe de tout.

> Les exemples de cette formation ont été relus avec soin, mais ils n'ont pas pu être compilés dans notre environnement de rédaction. Si un exemple ne fonctionne pas chez vous, l'éditeur vous indiquera la ligne en cause : n'hésitez pas à nous le signaler.

## Votre premier programme

```kotlin
fun main() {
    println("Bonjour, SMK Academy !")
}
```

```text
Bonjour, SMK Academy !
```

- `fun` déclare une **fonction**. `main` est le **point d'entrée** : c'est elle qui s'exécute au lancement.
- Contrairement à Java, il n'est **pas nécessaire** de placer `main` dans une classe.
- `println` affiche une ligne (*print line*) ; `print` affiche sans passer à la ligne.
- Les **points-virgules** en fin de ligne sont facultatifs : on ne les écrit pas.
- Les commentaires s'écrivent `// sur une ligne` ou `/* sur plusieurs lignes */`.

## Deux façons de déclarer une variable : `val` et `var`

```kotlin
fun main() {
    val prenom = "Inès"   // val : lecture seule
    var score = 10        // var : modifiable
    score = score + 5
    score += 3
    println(prenom)
    println(score)
}
```

```text
Inès
18
```

- `val` (pour *value*) déclare une référence **en lecture seule** : une fois affectée, elle ne change plus. Écrire `prenom = "Léo"` provoque une erreur de compilation (*Val cannot be reassigned*).
- `var` (pour *variable*) déclare une variable **modifiable**.

> Utilisez `val` par défaut et passez à `var` seulement quand la valeur doit vraiment changer. Le code est plus facile à suivre quand les valeurs ne bougent pas.

## Types de base et inférence

| Type | Exemple | Remarque |
|---|---|---|
| `Int` | `42`, `1_000_000` | entier ; `_` améliore la lisibilité |
| `Long` | `3_000_000_000L` | entier plus grand (suffixe `L`) |
| `Double` | `19.99` | nombre décimal (le plus courant) |
| `Float` | `2.5f` | décimal moins précis (suffixe `f`) |
| `Boolean` | `true`, `false` | vrai ou faux |
| `Char` | `'A'` | un seul caractère, entre apostrophes |
| `String` | `"Kotlin"` | texte, entre guillemets |

Kotlin **infère** (déduit) le type à partir de la valeur : dans `val age = 30`, `age` est un `Int`. Vous pouvez aussi l'écrire explicitement après deux-points :

```kotlin
val age: Int = 30
val taux: Double = 0.2
val actif: Boolean = true
```

Une fois fixé, le type ne change plus : après `var x = 5`, l'instruction `x = "cinq"` est refusée (*type mismatch*). Kotlin ne fait pas non plus de conversion implicite entre nombres : un `Int` ne se range pas dans un `Long` sans appeler `toLong()`.

## Calculs

```kotlin
fun main() {
    val a = 7
    val b = 2
    println(a / b)
    println(a % b)
    println(a / 2.0)
    println(a.toDouble() / b)
}
```

```text
3
1
3.5
3.5
```

Entre deux `Int`, `/` est une **division entière** (la partie décimale est perdue) et `%` donne le **reste**. Dès qu'un des deux nombres est un `Double`, le résultat est un `Double`.

## Chaînes de caractères et gabarits

Un **gabarit de chaîne** (*string template*) insère une valeur dans un texte : `$nom` pour une variable, `${…}` pour une expression.

```kotlin
fun main() {
    val produit = "Clavier"
    val prix = 49
    val quantite = 3
    println("Produit : $produit")
    println("Total : ${prix * quantite} €")
    println("Le nom contient ${produit.length} lettres")
    println(produit.uppercase())
}
```

```text
Produit : Clavier
Total : 147 €
Le nom contient 7 lettres
CLAVIER
```

Les chaînes sont **immuables** : `uppercase()` renvoie une nouvelle chaîne sans modifier `produit`.

## Convertir un texte en nombre

Les données saisies par un utilisateur arrivent sous forme de texte. Pour les convertir :

```kotlin
fun main() {
    val saisie = "42"
    val nombre = saisie.toInt()
    println(nombre + 8)
    println("4.5".toDouble() * 2)
    println("abc".toIntOrNull())
}
```

```text
50
9.0
null
```

`toInt()` lève une erreur si le texte n'est pas un nombre, alors que `toIntOrNull()` renvoie `null`, une valeur spéciale qui signifie « absence de valeur ». La leçon suivante explique comment Kotlin vous oblige à traiter ce cas.

## À retenir

- `fun main()` est le point d'entrée ; pas de classe ni de point-virgule obligatoires.
- `val` = lecture seule (à privilégier), `var` = modifiable.
- Le type est inféré, mais il est fixé une fois pour toutes ; pas de conversion implicite entre nombres.
- `Int / Int` donne une division entière ; utilisez un `Double` pour garder la partie décimale.
- Gabarits : `"$nom"` et `"${expression}"`.

## Exercices

### Exercice 1 — Heures et minutes

Déclarez `val duree = 125` (en minutes) et affichez `125 min = 2 h 5 min` en utilisant `/` et `%`.

```solution-kotlin
fun main() {
    val duree = 125
    val heures = duree / 60
    val minutes = duree % 60
    println("$duree min = $heures h $minutes min")
}
```

```text
125 min = 2 h 5 min
```

### Exercice 2 — Trouvez les erreurs

Ce programme ne compile pas. Repérez les deux erreurs.

```kotlin
fun main() {
    val total = 10
    total = total + 5
    var message = "Total"
    message = 15
    println(message)
}
```

```solution-text
1. total est déclaré avec val : il ne peut pas être réaffecté. Il faut écrire var total = 10
   (ou créer une nouvelle valeur : val nouveauTotal = total + 5).
2. message est un String (type inféré à partir de "Total") : on ne peut pas y ranger l'entier 15.
   Il faut écrire message = "15" ou message = "Total : $total".
```

### Exercice 3 — Moyenne

Calculez la moyenne des notes entières `12`, `15` et `17`. Affichez d'abord le résultat d'une division entière, puis la vraie moyenne.

```solution-kotlin
fun main() {
    val n1 = 12
    val n2 = 15
    val n3 = 17
    println((n1 + n2 + n3) / 3)
    println((n1 + n2 + n3) / 3.0)
}
```

```text
14
14.666666666666666
```

La somme vaut 44. Divisée par l'entier `3`, elle donne `14` (partie décimale perdue) ; divisée par `3.0`, elle donne la valeur décimale.
"""

M1_L2 = r"""
## Le problème de `null`

Dans de nombreux langages, n'importe quelle variable peut contenir `null` (aucune valeur). Si le programme utilise cette variable comme si elle contenait une valeur, il plante : c'est la célèbre `NullPointerException`, cause historique de très nombreux bugs.

Kotlin règle le problème **dans le système de types** :

- `String` : un texte, **jamais** `null` ;
- `String?` (avec un point d'interrogation) : un texte **ou** `null`.

```kotlin
var nom: String = "Ana"
// nom = null            // refusé à la compilation
var surnom: String? = null  // autorisé : le type est nullable
// println(surnom.length)   // refusé : surnom pourrait être null
```

Le compilateur vous **oblige** à traiter le cas `null` avant d'utiliser une valeur nullable. Les outils qui suivent rendent ce traitement court et lisible.

## L'appel sécurisé `?.`

`a?.b` vaut `a.b` si `a` n'est pas `null`, et `null` sinon. Les appels peuvent s'enchaîner.

```kotlin
fun main() {
    val ville: String? = null
    val pays: String? = "France"
    println(ville?.length)
    println(pays?.length)
    println(pays?.uppercase()?.take(3))
}
```

```text
null
6
FRA
```

## L'opérateur Elvis `?:`

`a ?: b` vaut `a` si `a` n'est pas `null`, sinon `b`. Il fournit une **valeur par défaut** (son nom vient de la forme `?:`, qui rappelle la coiffure d'Elvis Presley).

```kotlin
fun main() {
    val pseudo: String? = null
    val affiche = pseudo ?: "Invité"
    println("Bonjour, $affiche")
    val longueur = pseudo?.length ?: 0
    println(longueur)
}
```

```text
Bonjour, Invité
0
```

À droite de `?:`, on peut aussi écrire `return` ou `throw` pour sortir d'une fonction quand une valeur manque :

```kotlin
fun lireQuantite(saisie: String?): Int {
    val quantite = saisie?.toIntOrNull() ?: return 0
    return quantite
}
```

## L'assertion `!!` : à éviter

`a!!` affirme « je suis certain que `a` n'est pas `null` ». Si vous vous trompez, le programme lève une `NullPointerException` à cet endroit précis. C'est une porte de sortie, pas une solution :

```kotlin
val code: String? = null
println(code!!.length)   // plante à l'exécution : NullPointerException
```

> Chaque `!!` dans votre code est une question à se poser : pourquoi cette valeur pourrait-elle être `null`, et que faire dans ce cas ? Préférez `?.`, `?:` ou un test explicite.

## Le test explicite et le *smart cast*

Après un test `if (x != null)`, le compilateur sait que `x` n'est pas `null` dans la suite du bloc : il le **convertit automatiquement** (*smart cast*) vers le type non nullable.

```kotlin
fun decrire(texte: String?): String {
    if (texte == null) return "rien"
    return "${texte.length} caractères"   // ici, texte est un String
}

fun main() {
    println(decrire(null))
    println(decrire("Kotlin"))
}
```

```text
rien
6 caractères
```

Le *smart cast* fonctionne sur les variables locales et les `val` ; il ne s'applique pas à une propriété `var` qui pourrait être modifiée entre le test et l'utilisation.

## `let` : exécuter un bloc si la valeur existe

`let` est une **fonction de portée** (*scope function*) : elle exécute un bloc en lui passant la valeur sous le nom `it`. Combinée à `?.`, elle n'exécute le bloc que si la valeur n'est pas `null`.

```kotlin
fun main() {
    val email: String? = "lea@exemple.fr"
    email?.let { println("Envoi à $it") }
    val vide: String? = null
    vide?.let { println("Envoi à $it") }
    println("Fin")
}
```

```text
Envoi à lea@exemple.fr
Fin
```

Kotlin propose d'autres fonctions de portée (`apply`, `also`, `run`, `with`). `apply` est fréquente pour configurer un objet : `val liste = mutableListOf<Int>().apply { add(1); add(2) }`.

## `if` est une expression

En Kotlin, `if` **renvoie une valeur**. Il remplace l'opérateur ternaire `? :` d'autres langages (qui n'existe pas en Kotlin).

```kotlin
val note = 13
val statut = if (note >= 10) "admis" else "ajourné"
```

## `when` : le choix multiple

`when` remplace avantageusement les longues suites de `if … else if`. Il peut comparer une valeur à des constantes, à des intervalles (`in`) ou à des types (`is`), et il peut lui aussi renvoyer une valeur.

```kotlin
fun mention(note: Int): String {
    return when {
        note >= 16 -> "Très bien"
        note >= 14 -> "Bien"
        note >= 12 -> "Assez bien"
        note >= 10 -> "Passable"
        else -> "Ajourné"
    }
}

fun typeDeJour(numero: Int): String {
    return when (numero) {
        1, 2, 3, 4, 5 -> "semaine"
        6, 7 -> "week-end"
        else -> "inconnu"
    }
}

fun main() {
    for (note in listOf(17, 13, 8)) {
        println("$note : ${mention(note)}")
    }
    println(typeDeJour(6))
}
```

```text
17 : Très bien
13 : Assez bien
8 : Ajourné
week-end
```

Les branches sont testées **dans l'ordre** : pour 17, la première condition est vraie et les suivantes ne sont pas évaluées. Quand `when` est utilisé comme expression, la branche `else` est obligatoire (sauf si le compilateur peut prouver que tous les cas sont couverts, comme vous le verrez avec les *sealed classes*).

Avec `is`, `when` teste le type et applique un *smart cast* :

```kotlin
fun decrireValeur(x: Any): String = when (x) {
    is Int -> "un entier, son double vaut ${x * 2}"
    is String -> "un texte de ${x.length} caractères"
    is Boolean -> if (x) "le booléen vrai" else "le booléen faux"
    else -> "autre chose"
}
```

`Any` est le type parent de tous les types non nullables.

## Boucles et intervalles

```kotlin
fun main() {
    for (i in 1..3) print("$i ")
    println()
    for (i in 10 downTo 0 step 5) print("$i ")
    println()
    for (i in 0 until 3) print("$i ")
    println()
    var n = 3
    while (n > 0) {
        print("$n… ")
        n--
    }
    println("Décollage !")
}
```

```text
1 2 3
10 5 0
0 1 2
3… 2… 1… Décollage !
```

| Écriture | Valeurs parcourues |
|---|---|
| `1..3` | 1, 2, 3 (borne de fin **incluse**) |
| `0 until 3` | 0, 1, 2 (borne de fin **exclue**) ; s'écrit aussi `0..<3` |
| `10 downTo 0 step 5` | 10, 5, 0 |
| `repeat(3) { … }` | exécute le bloc 3 fois |

`for` parcourt aussi directement une liste : `for (nom in noms)`. Pour avoir l'indice : `for ((i, nom) in noms.withIndex())`.

## À retenir

- `String?` peut être `null`, `String` jamais : le compilateur vous oblige à gérer le cas `null`.
- `?.` appelle seulement si la valeur existe ; `?:` fournit une valeur par défaut (ou un `return`/`throw`).
- `!!` provoque une `NullPointerException` si la valeur est `null` : à éviter.
- Après `if (x != null)`, le *smart cast* rend `x` utilisable directement ; `x?.let { … }` exécute un bloc seulement si `x` existe.
- `if` et `when` sont des expressions qui renvoient une valeur ; `when` teste des valeurs, des intervalles et des types.

## Exercices

### Exercice 1 — Initiale

Écrivez une fonction `initiale(nom: String?): Char` qui renvoie la première lettre du nom en majuscule, ou `'?'` si le nom est `null` ou vide. Indice : `firstOrNull()` renvoie le premier caractère ou `null`, et `uppercaseChar()` met un caractère en majuscule.

```solution-kotlin
fun initiale(nom: String?): Char {
    return nom?.firstOrNull()?.uppercaseChar() ?: '?'
}

fun main() {
    println(initiale("lina"))
    println(initiale(""))
    println(initiale(null))
}
```

```text
L
?
?
```

### Exercice 2 — FizzBuzz avec `when`

Pour les nombres de 1 à 15, affichez `FizzBuzz` si le nombre est divisible par 3 et par 5, `Fizz` s'il est divisible par 3, `Buzz` s'il est divisible par 5, et le nombre sinon, le tout sur une ligne séparée par des espaces.

```solution-kotlin
fun main() {
    for (i in 1..15) {
        val mot = when {
            i % 15 == 0 -> "FizzBuzz"
            i % 3 == 0 -> "Fizz"
            i % 5 == 0 -> "Buzz"
            else -> i.toString()
        }
        print("$mot ")
    }
    println()
}
```

```text
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

La condition `i % 15 == 0` doit venir **en premier** : sinon 15 serait capturé par la branche `Fizz`.

### Exercice 3 — Supprimer les `!!`

Réécrivez cette fonction sans `!!`, pour qu'elle renvoie `"Code postal manquant"` au lieu de planter.

```kotlin
fun departement(codePostal: String?): String {
    return "Département " + codePostal!!.take(2)
}
```

```solution-kotlin
fun departement(codePostal: String?): String {
    val debut = codePostal?.take(2) ?: return "Code postal manquant"
    return "Département $debut"
}

fun main() {
    println(departement("69003"))
    println(departement(null))
}
```

```text
Département 69
Code postal manquant
```
"""

M1_L3 = r"""
## Déclarer une fonction

```kotlin
fun aire(largeur: Double, hauteur: Double): Double {
    return largeur * hauteur
}
```

- Chaque paramètre s'écrit `nom: Type` ; le type de retour se place après la parenthèse.
- Une fonction qui ne renvoie rien a le type de retour `Unit` (l'équivalent de `void`), que l'on n'écrit pas.

Quand le corps tient en **une seule expression**, on peut utiliser la forme courte avec `=` ; le type de retour est alors inféré :

```kotlin
fun carre(x: Int) = x * x
fun estMajeur(age: Int) = age >= 18
```

## Paramètres par défaut et arguments nommés

Un paramètre peut avoir une **valeur par défaut**. À l'appel, on peut **nommer** les arguments, ce qui permet de les passer dans n'importe quel ordre et de n'indiquer que ceux qui changent.

```kotlin
fun saluer(nom: String, salutation: String = "Bonjour", ponctuation: String = " !"): String =
    "$salutation, $nom$ponctuation"

fun main() {
    println(saluer("Ana"))
    println(saluer("Ana", "Bonsoir"))
    println(saluer("Ana", ponctuation = "."))
    println(saluer(salutation = "Salut", nom = "Léo"))
}
```

```text
Bonjour, Ana !
Bonsoir, Ana !
Bonjour, Ana.
Salut, Léo !
```

Ces deux mécanismes évitent d'écrire plusieurs versions d'une même fonction (surcharges). Vous les rencontrerez partout dans Jetpack Compose : un composant comme `Text` possède des dizaines de paramètres optionnels, et l'on écrit par exemple `Text(text = "Bonjour", color = Color.Red)`.

> Nommez les arguments dès qu'un appel contient plusieurs valeurs du même type ou des booléens : `envoyer(message, urgent = true)` est bien plus clair que `envoyer(message, true)`.

Un paramètre `vararg` accepte un nombre variable d'arguments : `fun somme(vararg nombres: Int) = nombres.sum()` s'appelle avec `somme(1, 2, 3)`.

## Les fonctions d'extension

Une **fonction d'extension** ajoute une fonction à un type existant **sans le modifier** ni en hériter. On préfixe le nom de la fonction par le type étendu ; dans le corps, `this` désigne l'objet sur lequel elle est appelée (et peut être omis).

```kotlin
fun String.initiales(): String =
    split(" ").filter { it.isNotBlank() }.joinToString("") { it.first().uppercase() }

fun Int.estPair(): Boolean = this % 2 == 0

fun main() {
    println("ada lovelace".initiales())
    println(7.estPair())
    println(10.estPair())
}
```

```text
AL
false
true
```

Une extension n'a pas accès aux membres privés de la classe : c'est du « sucre syntaxique » pour une fonction ordinaire qui prend l'objet en paramètre. La bibliothèque standard de Kotlin en est remplie (`uppercase`, `take`, `filter`…), et Android fournit de nombreuses extensions dites « KTX » qui rendent les API Java plus agréables en Kotlin.

## Les lambdas

Une **lambda** est une fonction anonyme que l'on peut ranger dans une variable ou passer en argument. Elle s'écrit entre accolades : paramètres, flèche `->`, puis corps. La dernière expression du corps est la valeur renvoyée.

```kotlin
fun main() {
    val doubler: (Int) -> Int = { x -> x * 2 }
    val estLong = { mot: String -> mot.length > 5 }
    println(doubler(21))
    println(estLong("Kotlin"))
}
```

```text
42
true
```

Le type `(Int) -> Int` se lit « fonction qui prend un `Int` et renvoie un `Int` ». Quand une lambda n'a **qu'un seul paramètre**, on peut l'omettre et utiliser le nom implicite `it` : `{ it * 2 }`.

## Les fonctions d'ordre supérieur

Une **fonction d'ordre supérieur** prend une fonction en paramètre ou en renvoie une. Si la lambda est le **dernier** argument, on peut l'écrire **après** les parenthèses (*trailing lambda*) ; si c'est le seul argument, les parenthèses disparaissent.

```kotlin
fun appliquerDeuxFois(x: Int, f: (Int) -> Int): Int = f(f(x))

fun main() {
    println(appliquerDeuxFois(3) { it + 4 })
    println(appliquerDeuxFois(3) { it * it })
    val noms = listOf("Ana", "Bastien", "Chloé")
    println(noms.filter { it.length <= 5 })
    println(noms.map { it.lowercase() })
}
```

```text
11
81
[Ana, Chloé]
[ana, bastien, chloé]
```

`filter` et `map` sont elles-mêmes des fonctions d'ordre supérieur de la bibliothèque standard : vous les étudierez en détail avec les collections.

Une fonction peut aussi **renvoyer** une lambda. Celle-ci « capture » les variables de son contexte (on parle de **fermeture**, *closure*) :

```kotlin
fun multiplicateur(k: Int): (Int) -> Int = { x -> x * k }

fun main() {
    val triple = multiplicateur(3)
    println(triple(5))
    println(listOf(1, 2, 3).map(triple))
}
```

```text
15
[3, 6, 9]
```

## Références de fonctions

Pour passer une fonction existante là où une lambda est attendue, utilisez une **référence** avec `::` :

```kotlin
fun estVoyelle(c: Char) = c.lowercaseChar() in "aeiouy"

fun main() {
    println("Kotlin".count(::estVoyelle))
}
```

```text
2
```

## Pourquoi c'est central sur Android

Avec Jetpack Compose, l'interface est faite de fonctions et les événements sont des lambdas. Ce bouton combine un argument nommé et une *trailing lambda* :

```kotlin
Button(onClick = { compteur++ }) {
    Text("Cliqué $compteur fois")
}
```

`onClick` reçoit une lambda exécutée au clic ; la seconde lambda, placée après les parenthèses, décrit le contenu du bouton. Vous écrirez ce type de code dès le module 4.

## À retenir

- `fun nom(p: Type): Retour { … }` ou, pour une seule expression, `fun nom(p: Type) = …`.
- Paramètres par défaut et arguments nommés remplacent les surcharges et clarifient les appels.
- Une fonction d'extension `fun Type.nom()` ajoute une fonction à un type existant sans le modifier.
- Une lambda s'écrit `{ x -> … }` ; avec un seul paramètre, `it` suffit.
- Dernier argument lambda : il s'écrit après les parenthèses (*trailing lambda*), style omniprésent dans Compose.

## Exercices

### Exercice 1 — Prix TTC

Écrivez `prixTtc(prixHt: Double, taux: Double = 0.2): Double`. Affichez le prix TTC de 100.0 au taux par défaut, puis de 40.0 au taux de 0.1 en utilisant un argument nommé.

```solution-kotlin
fun prixTtc(prixHt: Double, taux: Double = 0.2): Double = prixHt * (1 + taux)

fun main() {
    println(prixTtc(100.0))
    println(prixTtc(40.0, taux = 0.1))
}
```

```text
120.0
44.0
```

> Les calculs sur des `Double` peuvent produire des arrondis inattendus (par exemple `0.1 + 0.2` donne `0.30000000000000004`). Pour des montants réels, on travaille en centimes entiers ou avec `java.math.BigDecimal`.

### Exercice 2 — Palindrome

Écrivez une extension `String.estPalindrome(): Boolean` qui ignore les majuscules et les espaces. Testez-la avec `"Ressasser"` et `"Kotlin"`.

```solution-kotlin
fun String.estPalindrome(): Boolean {
    val propre = lowercase().filter { it != ' ' }
    return propre == propre.reversed()
}

fun main() {
    println("Ressasser".estPalindrome())
    println("Kotlin".estPalindrome())
}
```

```text
true
false
```

En Kotlin, `==` compare le **contenu** de deux chaînes (il appelle `equals`).

### Exercice 3 — Compter selon un critère

Écrivez une fonction d'ordre supérieur `compter(nombres: List<Int>, critere: (Int) -> Boolean): Int` sans utiliser `count` ni `filter`. Utilisez-la pour compter les nombres pairs, puis les nombres supérieurs à 10, dans `listOf(4, 11, 15, 8, 2)`.

```solution-kotlin
fun compter(nombres: List<Int>, critere: (Int) -> Boolean): Int {
    var total = 0
    for (n in nombres) {
        if (critere(n)) total++
    }
    return total
}

fun main() {
    val nombres = listOf(4, 11, 15, 8, 2)
    println(compter(nombres) { it % 2 == 0 })
    println(compter(nombres) { it > 10 })
}
```

```text
3
2
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Objets, collections et erreurs
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Une première classe

Une **classe** décrit un type d'objet : ses données (les **propriétés**) et ses comportements (les **méthodes**). En Kotlin, le **constructeur principal** s'écrit directement après le nom de la classe.

```kotlin
class Etudiant(val prenom: String, var note: Int) {
    fun estAdmis(): Boolean = note >= 10
}

fun main() {
    val e = Etudiant("Lina", 12)
    println(e.prenom)
    println(e.estAdmis())
    e.note = 9
    println(e.estAdmis())
}
```

```text
Lina
true
false
```

- `val prenom` et `var note` dans les parenthèses déclarent **à la fois** les paramètres du constructeur et les propriétés.
- On crée un objet en appelant la classe comme une fonction : **pas de mot clé `new`**.
- Une propriété s'utilise comme une variable (`e.note = 9`) : Kotlin génère pour vous l'accesseur (*getter*) et, pour une `var`, le mutateur (*setter*).

## Valider avec `init`

Le bloc `init` s'exécute à la création de l'objet. C'est l'endroit idéal pour vérifier les paramètres avec `require`, qui lève une `IllegalArgumentException` si la condition est fausse.

```kotlin
class Produit(val nom: String, val prix: Double) {
    init {
        require(nom.isNotBlank()) { "Le nom est obligatoire" }
        require(prix >= 0) { "Prix négatif : $prix" }
    }
}
```

Ainsi, il est impossible de créer un `Produit` invalide : l'objet est toujours dans un état cohérent.

## Propriétés calculées et mutateur privé

Une propriété peut être **calculée** à chaque lecture grâce à un `get()` personnalisé. Un mutateur `private set` permet de lire la propriété depuis l'extérieur mais de ne la modifier que depuis la classe.

```kotlin
class Panier {
    private val prix = mutableListOf<Double>()

    val total: Double
        get() = prix.sum()

    var nombreAjouts = 0
        private set

    fun ajouter(montant: Double) {
        require(montant > 0) { "Montant invalide" }
        prix.add(montant)
        nombreAjouts++
    }
}

fun main() {
    val panier = Panier()
    panier.ajouter(12.5)
    panier.ajouter(7.5)
    println(panier.total)
    println(panier.nombreAjouts)
    // panier.nombreAjouts = 0   // refusé : le mutateur est privé
}
```

```text
20.0
2
```

C'est le principe d'**encapsulation** : la liste interne est `private`, on ne la modifie qu'à travers `ajouter`, qui garantit les règles.

## Visibilité

| Modificateur | Visible depuis |
|---|---|
| `public` (par défaut) | partout |
| `private` | la classe (ou le fichier, pour une déclaration de premier niveau) |
| `protected` | la classe et ses sous-classes |
| `internal` | le même module (par exemple le module `app` d'un projet Android) |

## Héritage : `open` et `override`

En Kotlin, les classes et les méthodes sont **fermées par défaut** (*final*) : on ne peut pas en hériter, ni redéfinir leurs méthodes. Il faut l'autoriser explicitement avec `open`. Une classe **abstraite** (`abstract`) ne peut pas être instanciée et peut déclarer des méthodes sans corps, que les sous-classes doivent fournir.

```kotlin
abstract class Forme(val nom: String) {
    abstract fun aire(): Double
    fun decrire() = "$nom d'aire ${aire()}"
}

class Rectangle(val largeur: Double, val hauteur: Double) : Forme("Rectangle") {
    override fun aire() = largeur * hauteur
}

class Cercle(val rayon: Double) : Forme("Cercle") {
    override fun aire() = 3.14 * rayon * rayon
}

fun main() {
    val formes: List<Forme> = listOf(Rectangle(3.0, 2.0), Cercle(1.0))
    for (f in formes) println(f.decrire())
}
```

```text
Rectangle d'aire 6.0
Cercle d'aire 3.14
```

- `: Forme("Rectangle")` indique la classe parente et appelle son constructeur.
- `override` est **obligatoire** pour redéfinir une méthode : impossible de le faire par accident.
- La boucle appelle `aire()` sans savoir de quelle forme il s'agit : c'est le **polymorphisme**.

(La valeur 3.14 est une approximation pour l'exemple ; dans un vrai programme, utilisez `kotlin.math.PI`.)

## Les interfaces

Une **interface** décrit un contrat : des méthodes (éventuellement avec une implémentation par défaut) et des propriétés abstraites. Une classe peut implémenter plusieurs interfaces.

```kotlin
interface Notifiable {
    val canal: String
    fun notifier(message: String): String = "[$canal] $message"
}

class NotificationEmail(private val adresse: String) : Notifiable {
    override val canal = "email"
}

class NotificationSms(private val numero: String) : Notifiable {
    override val canal = "SMS"
    override fun notifier(message: String) = "[$canal] ${message.take(20)}"
}

fun main() {
    val canaux = listOf(NotificationEmail("lea@exemple.fr"), NotificationSms("0600000000"))
    for (c in canaux) println(c.notifier("Votre commande est expédiée"))
}
```

```text
[email] Votre commande est expédiée
[SMS] Votre commande est e
```

Sur Android, les interfaces sont essentielles pour **découpler** le code : un écran dépend d'une interface `TacheRepository`, et l'on peut lui fournir une vraie implémentation (base de données) ou une fausse (pour les tests).

## Initialisation différée : `lateinit` et `lazy`

- `lateinit var` déclare une propriété non nullable qui sera initialisée **plus tard** (pas avant l'appel d'une méthode du cycle de vie, par exemple). La lire avant son initialisation lève une exception.
- `val x by lazy { … }` calcule la valeur **à la première lecture**, puis la réutilise. Pratique pour un objet coûteux à créer (une base de données).

```kotlin
class Service {
    val connexion by lazy {
        println("Création de la connexion…")
        "connexion prête"
    }
}

fun main() {
    val s = Service()
    println("Service créé")
    println(s.connexion)
    println(s.connexion)
}
```

```text
Service créé
Création de la connexion…
connexion prête
connexion prête
```

## À retenir

- Le constructeur principal suit le nom de la classe ; `val`/`var` y déclarent les propriétés. Pas de `new`.
- `init` + `require` garantissent qu'un objet est valide dès sa création.
- `private set` et les propriétés calculées (`get()`) protègent l'état interne.
- Classes et méthodes sont `final` par défaut : `open` ou `abstract` pour hériter, `override` obligatoire.
- Les interfaces définissent des contrats et permettent de remplacer une implémentation par une autre.

## Exercices

### Exercice 1 — Compte bancaire

Écrivez une classe `Compte(val titulaire: String)` avec un `solde` lisible de l'extérieur mais modifiable seulement par `deposer(montant)` et `retirer(montant)`. Refusez les montants négatifs ou nuls (`require`) et un retrait supérieur au solde (`check`, qui lève une `IllegalStateException`).

```solution-kotlin
class Compte(val titulaire: String) {
    var solde = 0.0
        private set

    fun deposer(montant: Double) {
        require(montant > 0) { "Montant invalide : $montant" }
        solde += montant
    }

    fun retirer(montant: Double) {
        require(montant > 0) { "Montant invalide : $montant" }
        check(montant <= solde) { "Solde insuffisant" }
        solde -= montant
    }
}

fun main() {
    val c = Compte("Yanis")
    c.deposer(100.0)
    c.retirer(30.0)
    println("${c.titulaire} : ${c.solde}")
}
```

```text
Yanis : 70.0
```

### Exercice 2 — Des animaux polymorphes

Déclarez une interface `Animal` avec une propriété `nom` et une méthode `cri(): String`. Créez `Chien` et `Chat`, puis affichez `Rex fait Wouf` et `Mina fait Miaou` en parcourant une liste d'`Animal`.

```solution-kotlin
interface Animal {
    val nom: String
    fun cri(): String
}

class Chien(override val nom: String) : Animal {
    override fun cri() = "Wouf"
}

class Chat(override val nom: String) : Animal {
    override fun cri() = "Miaou"
}

fun main() {
    val animaux: List<Animal> = listOf(Chien("Rex"), Chat("Mina"))
    for (a in animaux) println("${a.nom} fait ${a.cri()}")
}
```

```text
Rex fait Wouf
Mina fait Miaou
```

### Exercice 3 — Pourquoi ça ne compile pas ?

```kotlin
class Vehicule(val roues: Int) {
    fun decrire() = "$roues roues"
}

class Velo : Vehicule(2) {
    override fun decrire() = "Vélo à 2 roues"
}
```

```solution-text
Deux raisons :
1. Vehicule n'est pas déclarée open : on ne peut pas en hériter (les classes sont final par défaut).
2. decrire() n'est pas open : on ne peut pas la redéfinir avec override.
Correction : open class Vehicule(val roues: Int) { open fun decrire() = "$roues roues" }
```
"""

M2_L2 = r"""
## Les data classes

Beaucoup de classes servent surtout à **porter des données** : un contact, une tâche, une réponse d'API. Le mot clé `data` demande au compilateur de générer automatiquement :

- `equals()` et `hashCode()` : deux objets sont égaux si leurs propriétés le sont ;
- `toString()` : un affichage lisible ;
- `copy()` : une copie avec certaines propriétés modifiées ;
- `component1()`, `component2()`… : la **déstructuration**.

```kotlin
data class Tache(val id: Int, val titre: String, val faite: Boolean = false)

fun main() {
    val t1 = Tache(1, "Acheter du pain")
    val t2 = Tache(1, "Acheter du pain")
    println(t1)
    println(t1 == t2)
    println(t1 === t2)
    val t3 = t1.copy(faite = true)
    println(t3)
    val (id, titre) = t3
    println("$id → $titre")
}
```

```text
Tache(id=1, titre=Acheter du pain, faite=false)
true
false
Tache(id=1, titre=Acheter du pain, faite=true)
1 → Acheter du pain
```

- `==` compare le **contenu** (via `equals`) ; `===` compare l'**identité** (s'agit-il du même objet en mémoire ?).
- `copy` ne modifie pas `t1` : elle crée un nouvel objet. Avec des propriétés `val`, la data class est **immuable**, ce qui la rend sûre à partager.

> Sur Android, l'état d'un écran est très souvent une data class immuable que l'on remplace par une copie à chaque changement : `etat = etat.copy(chargement = false)`. Vous retrouverez ce schéma avec les ViewModel.

Seules les propriétés déclarées **dans le constructeur principal** participent à `equals`, `toString` et `copy`.

## Les énumérations

Une `enum class` représente un ensemble **fini et fixe** de valeurs. Chaque valeur peut porter des propriétés.

```kotlin
enum class Priorite(val libelle: String) {
    BASSE("basse"), NORMALE("normale"), HAUTE("haute")
}

fun main() {
    val p = Priorite.HAUTE
    println(p)
    println(p.libelle)
    println(p.ordinal)
    println(Priorite.entries.map { it.libelle })
    println(Priorite.valueOf("BASSE").libelle)
}
```

```text
HAUTE
haute
2
[basse, normale, haute]
basse
```

`entries` donne la liste des valeurs dans leur ordre de déclaration (dans du code plus ancien, vous verrez `values()`, qui renvoie un tableau). `ordinal` est la position, à partir de 0.

## Sealed classes et sealed interfaces

Une énumération ne convient plus quand chaque cas doit porter **des données différentes**. Une **sealed interface** (ou *sealed class*, « scellée ») définit une hiérarchie **fermée** : toutes ses implémentations directes sont connues à la compilation (elles doivent être déclarées dans le même module et le même package).

```kotlin
sealed interface Resultat {
    data class Succes(val donnees: List<String>) : Resultat
    data class Erreur(val message: String) : Resultat
    data object Chargement : Resultat
}

fun afficher(r: Resultat): String = when (r) {
    is Resultat.Succes -> "${r.donnees.size} élément(s)"
    is Resultat.Erreur -> "Erreur : ${r.message}"
    Resultat.Chargement -> "Chargement…"
}

fun main() {
    val etats = listOf(
        Resultat.Chargement,
        Resultat.Succes(listOf("a", "b")),
        Resultat.Erreur("réseau indisponible"),
    )
    for (e in etats) println(afficher(e))
}
```

```text
Chargement…
2 élément(s)
Erreur : réseau indisponible
```

L'intérêt majeur : le `when` est **exhaustif sans `else`**. Si vous ajoutez plus tard un cas `Vide`, le compilateur signalera chaque `when` qui ne le traite pas. Aucun cas oublié ne peut passer inaperçu.

- `data object` déclare un cas **sans données** (un objet unique) avec un `toString` lisible.
- Le *smart cast* fonctionne : dans la branche `is Resultat.Succes`, `r.donnees` est accessible directement.
- La virgule après le dernier élément d'une liste d'arguments (*trailing comma*) est autorisée ; elle facilite l'ajout de lignes.

| Outil | Quand l'utiliser |
|---|---|
| `enum class` | Valeurs fixes, sans données propres à chaque instance (priorité, jour de la semaine). |
| `sealed interface` | Cas différents portant chacun leurs données (état d'un écran, résultat d'un appel réseau). |
| `sealed class` | Idem, quand les cas doivent partager un constructeur ou un état commun. |

## Les objets : `object`

Le mot clé `object` déclare une classe **et son unique instance** en même temps (un *singleton*).

```kotlin
object Compteur {
    private var valeur = 0
    fun suivant(): Int {
        valeur++
        return valeur
    }
}

fun main() {
    println(Compteur.suivant())
    println(Compteur.suivant())
}
```

```text
1
2
```

`object` sert aussi à créer un **objet anonyme** qui implémente une interface sur place :

```kotlin
val parLongueur = object : Comparator<String> {
    override fun compare(a: String, b: String) = a.length - b.length
}
```

> Un singleton qui contient un état modifiable est partagé par tout le programme : c'est pratique, mais difficile à tester. Réservez `object` aux éléments sans état ou vraiment globaux.

## Les companion objects

Kotlin n'a pas de mot clé `static`. Pour des membres liés à la **classe** plutôt qu'à chaque instance (constantes, fonctions de fabrique), on utilise un `companion object`, appelé via le nom de la classe.

```kotlin
class Utilisateur private constructor(val email: String) {
    companion object {
        const val LONGUEUR_MAX = 100

        fun creer(email: String): Utilisateur? =
            if ("@" in email && email.length <= LONGUEUR_MAX) Utilisateur(email) else null
    }
}

fun main() {
    println(Utilisateur.creer("lea@exemple.fr")?.email)
    println(Utilisateur.creer("pas-un-email"))
    println(Utilisateur.LONGUEUR_MAX)
}
```

```text
lea@exemple.fr
null
100
```

- `private constructor` interdit `Utilisateur(…)` à l'extérieur : la seule façon de créer un utilisateur passe par `creer`, qui valide l'email.
- `const val` déclare une constante connue à la compilation (types de base et `String` uniquement).

Sur Android, vous verrez souvent un `companion object` qui contient la **fabrique** d'un ViewModel ou des constantes (une balise de journalisation `TAG`, par exemple).

## À retenir

- `data class` génère `equals`, `hashCode`, `toString`, `copy` et la déstructuration ; avec des `val`, elle est immuable.
- `==` compare le contenu, `===` l'identité.
- `enum class` pour un ensemble fixe de valeurs ; `entries` les liste.
- `sealed interface`/`sealed class` : hiérarchie fermée, `when` exhaustif sans `else`, idéal pour les états et résultats.
- `object` = singleton ; `companion object` = membres attachés à la classe (constantes, fabriques).

## Exercices

### Exercice 1 — Carnet de contacts

Déclarez `data class Contact(val nom: String, val telephone: String, val favori: Boolean = false)`. Créez un contact, puis une copie marquée comme favori, et affichez les deux.

```solution-kotlin
data class Contact(val nom: String, val telephone: String, val favori: Boolean = false)

fun main() {
    val c = Contact("Hugo", "0600000001")
    val favori = c.copy(favori = true)
    println(c)
    println(favori)
}
```

```text
Contact(nom=Hugo, telephone=0600000001, favori=false)
Contact(nom=Hugo, telephone=0600000001, favori=true)
```

### Exercice 2 — Moyens de paiement

Modélisez une `sealed interface Paiement` avec trois cas : `Carte(val montant: Double)`, `Virement(val montant: Double, val iban: String)` et `data object Especes`. Écrivez `frais(p: Paiement): Double` : 1 % du montant pour une carte, 0.5 fixe pour un virement, 0 pour les espèces, avec un `when` sans `else`.

```solution-kotlin
sealed interface Paiement {
    data class Carte(val montant: Double) : Paiement
    data class Virement(val montant: Double, val iban: String) : Paiement
    data object Especes : Paiement
}

fun frais(p: Paiement): Double = when (p) {
    is Paiement.Carte -> p.montant * 0.01
    is Paiement.Virement -> 0.5
    Paiement.Especes -> 0.0
}

fun main() {
    println(frais(Paiement.Carte(200.0)))
    println(frais(Paiement.Virement(200.0, "FR76XXXX")))
    println(frais(Paiement.Especes))
}
```

```text
2.0
0.5
0.0
```

### Exercice 3 — Énumération ou sealed ?

Pour chaque besoin, choisissez entre `enum class` et `sealed interface`, en une phrase : (a) les tailles de vêtement S, M, L, XL ; (b) l'état d'un téléchargement : en attente, en cours (avec un pourcentage), terminé (avec le chemin du fichier), échoué (avec un message).

```solution-text
(a) enum class : un ensemble fixe de valeurs qui ne portent pas de données propres.
(b) sealed interface : chaque cas porte des données différentes (pourcentage, chemin, message),
    et un when exhaustif garantira que l'interface traite tous les états.
```
"""

M2_L3 = r"""
## Collections en lecture seule et modifiables

Kotlin distingue les collections **en lecture seule** de leurs versions **modifiables** :

| Lecture seule | Modifiable | Création |
|---|---|---|
| `List<T>` | `MutableList<T>` | `listOf(…)` / `mutableListOf(…)` |
| `Set<T>` (sans doublon) | `MutableSet<T>` | `setOf(…)` / `mutableSetOf(…)` |
| `Map<K, V>` (clé → valeur) | `MutableMap<K, V>` | `mapOf("a" to 1)` / `mutableMapOf()` |

```kotlin
fun main() {
    val fruits = listOf("pomme", "kiwi", "pomme")
    val uniques = fruits.toSet()
    val stock = mutableMapOf("pomme" to 3, "kiwi" to 0)
    stock["poire"] = 5
    stock["kiwi"] = stock.getValue("kiwi") + 2
    println(fruits.size)
    println(uniques)
    println(stock)
    println(stock["mangue"])
}
```

```text
3
[pomme, kiwi]
{pomme=3, kiwi=2, poire=5}
null
```

- `"pomme" to 3` crée une paire (`Pair`) ; `mapOf` en fait une entrée de la table.
- `stock["mangue"]` renvoie `null` pour une clé absente : le type est `Int?`. `getValue` lève une exception si la clé manque, `getOrDefault`/`getOrElse` fournissent une valeur par défaut.
- Les `Map` et `Set` créées ainsi conservent l'**ordre d'insertion**.

> Exposez de préférence des `List` en lecture seule et gardez la version `Mutable…` privée : personne ne pourra modifier la collection dans votre dos.

## Transformer et filtrer

Les opérations sur les collections prennent des lambdas et **renvoient de nouvelles collections** (l'originale n'est pas modifiée). Voici un jeu de données de ventes utilisé dans toute la section :

```kotlin
data class Vente(val produit: String, val categorie: String, val quantite: Int, val prixUnitaire: Double)

val ventes = listOf(
    Vente("Clavier", "Informatique", 2, 45.0),
    Vente("Souris", "Informatique", 5, 20.0),
    Vente("Cahier", "Papeterie", 10, 2.5),
    Vente("Stylo", "Papeterie", 20, 1.5),
    Vente("Écran", "Informatique", 1, 180.0),
)

fun main() {
    val montants = ventes.map { it.quantite * it.prixUnitaire }
    println(montants)
    println(montants.sum())
    println(ventes.filter { it.quantite >= 5 }.map { it.produit })
    println(ventes.maxByOrNull { it.prixUnitaire }?.produit)
    println(ventes.sortedByDescending { it.quantite }.take(2).map { it.produit })
    println(ventes.any { it.prixUnitaire > 100 })
    println(ventes.count { it.categorie == "Papeterie" })
    println(ventes.joinToString(", ") { it.produit.lowercase() })
}
```

```text
[90.0, 100.0, 25.0, 30.0, 180.0]
425.0
[Souris, Cahier, Stylo]
Écran
[Stylo, Cahier]
true
2
clavier, souris, cahier, stylo, écran
```

## Regrouper avec `groupBy`

`groupBy` range les éléments dans une `Map` : la clé est calculée par la lambda, la valeur est la liste des éléments correspondants.

```kotlin
fun main() {
    val parCategorie: Map<String, List<Vente>> = ventes.groupBy { it.categorie }
    for ((categorie, liste) in parCategorie) {
        val total = liste.sumOf { it.quantite * it.prixUnitaire }
        println("$categorie : ${liste.size} produits, $total €")
    }
    val produitsParCategorie = ventes.groupBy({ it.categorie }, { it.produit })
    println(produitsParCategorie)
}
```

```text
Informatique : 3 produits, 370.0 €
Papeterie : 2 produits, 55.0 €
{Informatique=[Clavier, Souris, Écran], Papeterie=[Cahier, Stylo]}
```

(Ce programme suppose que la data class `Vente` et la liste `ventes` de l'exemple précédent sont dans le même fichier.)

## Aide-mémoire des opérations

| Opération | Rôle | Exemple |
|---|---|---|
| `map` | transformer chaque élément | `noms.map { it.length }` |
| `filter` / `filterNot` | garder / écarter selon un critère | `notes.filter { it >= 10 }` |
| `mapNotNull` | transformer en écartant les `null` | `saisies.mapNotNull { it.toIntOrNull() }` |
| `first` / `firstOrNull` | premier élément (qui vérifie un critère) | `taches.firstOrNull { !it.faite }` |
| `sortedBy` / `sortedByDescending` | trier selon une clé | `contacts.sortedBy { it.nom }` |
| `groupBy` | regrouper dans une `Map` | `ventes.groupBy { it.categorie }` |
| `associateBy` | indexer par une clé unique | `taches.associateBy { it.id }` |
| `partition` | séparer en deux listes | `val (faites, aFaire) = taches.partition { it.faite }` |
| `sumOf`, `count`, `any`, `all`, `none` | agréger, tester | `ventes.all { it.quantite > 0 }` |
| `fold` | accumuler à partir d'une valeur initiale | `nombres.fold(0) { acc, n -> acc + n }` |
| `distinct`, `take`, `drop`, `flatMap` | dédoublonner, découper, aplatir | `listes.flatMap { it }` |

Pour de très grandes collections et de longues chaînes d'opérations, `asSequence()` évite de créer une liste intermédiaire à chaque étape ; pour les tailles courantes d'une application mobile, les listes suffisent.

## Les exceptions

Une **exception** signale une situation anormale. On la lève avec `throw`, on la capture avec `try`/`catch`, et `finally` s'exécute dans tous les cas. En Kotlin, `try` est une **expression** : il renvoie la valeur du bloc exécuté.

```kotlin
fun lireAge(saisie: String): Int {
    val age = saisie.toIntOrNull() ?: throw IllegalArgumentException("« $saisie » n'est pas un nombre")
    require(age in 0..130) { "Âge hors limites : $age" }
    return age
}

fun main() {
    for (s in listOf("34", "abc", "200")) {
        val message = try {
            "Âge : ${lireAge(s)}"
        } catch (e: IllegalArgumentException) {
            "Refusé — ${e.message}"
        }
        println(message)
    }
}
```

```text
Âge : 34
Refusé — « abc » n'est pas un nombre
Refusé — Âge hors limites : 200
```

Contrairement à Java, Kotlin n'a pas d'**exceptions vérifiées** : le compilateur ne vous oblige jamais à les capturer. C'est à vous de savoir ce qu'une fonction peut lever.

| Fonction | Exception levée | Usage |
|---|---|---|
| `require(cond) { msg }` | `IllegalArgumentException` | vérifier un **argument** reçu |
| `check(cond) { msg }` | `IllegalStateException` | vérifier l'**état** de l'objet |
| `error(msg)` | `IllegalStateException` | signaler un cas qui ne devrait pas arriver |

## Le type `Result`

Pour les échecs **attendus** (un fichier absent, un réseau coupé), il est souvent plus clair de renvoyer le succès ou l'échec comme une **valeur** plutôt que de lever une exception. `runCatching { … }` exécute un bloc et renvoie un `Result` : `Success` avec la valeur, ou `Failure` avec l'exception.

```kotlin
fun lireAge(saisie: String): Int {
    val age = saisie.toIntOrNull() ?: throw IllegalArgumentException("« $saisie » n'est pas un nombre")
    require(age in 0..130) { "Âge hors limites : $age" }
    return age
}

fun main() {
    val r1 = runCatching { lireAge("27") }
    val r2 = runCatching { lireAge("-5") }
    println(r1.isSuccess)
    println(r1.getOrNull())
    println(r2.getOrElse { 0 })
    r2.onFailure { println("Échec : ${it.message}") }
    val texte = r1.fold(
        onSuccess = { "Âge valide ($it)" },
        onFailure = { "Âge invalide" },
    )
    println(texte)
}
```

```text
true
27
0
Échec : Âge hors limites : -5
Âge valide (27)
```

Vous pouvez aussi créer un résultat vous-même avec `Result.success(valeur)` ou `Result.failure(exception)`. Quand les erreurs possibles sont connues et doivent être traitées différemment, une **sealed interface** (leçon précédente) est souvent encore plus parlante qu'un `Result`.

> Attention avec les coroutines (module 3) : `runCatching` capture **toutes** les exceptions, y compris celle qui sert à annuler une coroutine. Dans du code `suspend`, capturez plutôt les exceptions précises qui vous intéressent (par exemple `IOException` pour le réseau).

## À retenir

- `listOf`, `setOf`, `mapOf` créent des collections en lecture seule ; les versions `mutable…` sont modifiables.
- `map`, `filter`, `groupBy`, `sumOf`, `sortedBy`… renvoient de nouvelles collections sans modifier l'originale.
- `try` est une expression ; Kotlin n'a pas d'exceptions vérifiées.
- `require` vérifie un argument, `check` un état, `error` signale un cas impossible.
- `runCatching` et `Result` traitent les échecs attendus comme des valeurs (`getOrNull`, `getOrElse`, `fold`, `onFailure`).

## Exercices

### Exercice 1 — Moyennes par matière

À partir de `listOf("maths" to 12, "anglais" to 15, "maths" to 16, "anglais" to 11, "histoire" to 14)`, affichez la moyenne de chaque matière.

```solution-kotlin
fun main() {
    val notes = listOf("maths" to 12, "anglais" to 15, "maths" to 16, "anglais" to 11, "histoire" to 14)
    val parMatiere = notes.groupBy({ it.first }, { it.second })
    for ((matiere, valeurs) in parMatiere) {
        println("$matiere : ${valeurs.average()}")
    }
}
```

```text
maths : 14.0
anglais : 13.0
histoire : 14.0
```

`groupBy` avec deux lambdas choisit la clé (`first`, la matière) et la valeur gardée (`second`, la note). `average()` renvoie un `Double`.

### Exercice 2 — Nettoyer des saisies

À partir de `listOf("12", " 7", "abc", "", "30")`, obtenez la liste des nombres valides (en ignorant les espaces autour), puis leur somme.

```solution-kotlin
fun main() {
    val saisies = listOf("12", " 7", "abc", "", "30")
    val nombres = saisies.mapNotNull { it.trim().toIntOrNull() }
    println(nombres)
    println(nombres.sum())
}
```

```text
[12, 7, 30]
49
```

### Exercice 3 — Division sans exception

Écrivez `diviser(a: Int, b: Int): Result<Int>` qui renvoie un échec (avec une `ArithmeticException` portant le message `"Division par zéro"`) quand `b` vaut 0. Affichez `10 / 2 = 5` puis `Erreur : Division par zéro`.

```solution-kotlin
fun diviser(a: Int, b: Int): Result<Int> =
    if (b == 0) Result.failure(ArithmeticException("Division par zéro"))
    else Result.success(a / b)

fun main() {
    for ((a, b) in listOf(10 to 2, 7 to 0)) {
        diviser(a, b)
            .onSuccess { println("$a / $b = $it") }
            .onFailure { println("Erreur : ${it.message}") }
    }
}
```

```text
10 / 2 = 5
Erreur : Division par zéro
```

`onSuccess` et `onFailure` renvoient le même `Result`, ce qui permet de les enchaîner.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Quelle déclaration crée une référence en lecture seule ?", None,
     ["var total = 0", "const total = 0", "let total = 0", "val total = 0"], [3],
     "val déclare une référence qui ne peut plus être réaffectée. var est modifiable ; const s'utilise seulement sous la forme const val (constante de compilation) et let n'est pas un mot clé de déclaration en Kotlin."),
    ("single", "Qu'affiche ce code ?", "val a = 9\nval b = 2\nprintln(a / b)",
     ["4", "4.5", "5", "Une erreur de compilation"], [0],
     "a et b sont des Int : la division est entière et la partie décimale est perdue, d'où 4. Pour obtenir 4.5, il faut qu'un des deux nombres soit un Double (a / 2.0 ou a.toDouble() / b)."),
    ("single", "Quelle ligne est refusée par le compilateur ?", None,
     ["val nom: String? = null", "var nom: String? = \"Ana\"", "val nom = \"Ana\"", "val nom: String = null"], [3],
     "Le type String (sans point d'interrogation) ne peut jamais contenir null. Pour autoriser null, il faut le type nullable String?."),
    ("single", "Que vaut l'expression suivante quand ville vaut null ?", "ville?.length ?: 0",
     ["null", "0", "Une NullPointerException est levée", "Une chaîne vide"], [1],
     "ville?.length vaut null car ville est null ; l'opérateur Elvis ?: remplace alors ce null par la valeur de droite, 0."),
    ("multiple", "Quelles écritures traitent un String? sans risque de NullPointerException ?", None,
     ["texte?.length", "texte!!.length", "if (texte != null) texte.length else 0", "texte?.let { it.length }"], [0, 2, 3],
     "?. et ?.let n'exécutent l'appel que si la valeur existe, et le test explicite permet un smart cast vers String. En revanche, !! lève une NullPointerException si texte est null."),
    ("single", "Que renvoie mention(14) ?", "fun mention(note: Int) = when {\n    note >= 12 -> \"Assez bien\"\n    note >= 14 -> \"Bien\"\n    else -> \"Passable\"\n}",
     ["\"Bien\"", "\"Passable\"", "\"Assez bien\"", "Une erreur : deux branches sont vraies"], [2],
     "Les branches de when sont testées dans l'ordre et la première vraie l'emporte. 14 >= 12 est vrai : la fonction renvoie « Assez bien » sans jamais tester la branche suivante. Il faudrait placer la condition la plus stricte en premier."),
    ("single", "Quelles valeurs parcourt for (i in 0 until 4) ?", None,
     ["0, 1, 2, 3, 4", "1, 2, 3, 4", "0, 1, 2, 3", "0, 4"], [2],
     "until exclut la borne de fin : la boucle parcourt 0, 1, 2 et 3. L'écriture 0..4 inclurait 4."),
    ("single", "Qu'affiche ce programme ?", "fun saluer(nom: String, salut: String = \"Bonjour\") = \"$salut $nom\"\n\nfun main() {\n    println(saluer(salut = \"Salut\", nom = \"Léo\"))\n}",
     ["Bonjour Léo", "Léo Salut", "Une erreur : l'ordre des arguments est inversé", "Salut Léo"], [3],
     "Avec des arguments nommés, l'ordre d'écriture n'a pas d'importance : salut reçoit « Salut » et nom reçoit « Léo », ce qui donne « Salut Léo »."),
    ("true_false", "Une fonction d'extension comme fun String.initiales() peut lire les membres private de la classe String.", None,
     ["Vrai", "Faux"], [1],
     "Une fonction d'extension est une fonction ordinaire qui reçoit l'objet comme récepteur : elle ne modifie pas la classe et n'a accès qu'à ses membres publics."),
    ("multiple", "Quelles affirmations sur ce code sont exactes ?", "fun appliquer(x: Int, f: (Int) -> Int) = f(x)\nval resultat = appliquer(5) { it * 3 }",
     ["resultat vaut 15", "La lambda est passée en dernier argument, après les parenthèses", "it désigne l'unique paramètre de la lambda", "Ce code ne compile pas car la lambda n'est pas entre les parenthèses"], [0, 1, 2],
     "Quand le dernier paramètre est une fonction, la lambda peut s'écrire après les parenthèses (trailing lambda). Elle n'a qu'un paramètre, nommé implicitement it, et reçoit 5 : le résultat vaut 15."),
]

QUIZ_M2 = [
    ("single", "Que génère le mot clé data devant une classe ?", None,
     ["Une table de base de données", "Un singleton", "Des accesseurs privés uniquement", "equals, hashCode, toString, copy et la déstructuration"], [3],
     "Une data class reçoit automatiquement equals/hashCode (égalité de contenu), un toString lisible, copy et les fonctions componentN utilisées par la déstructuration."),
    ("single", "Qu'affiche ce code ?", "data class Point(val x: Int, val y: Int)\nval a = Point(1, 2)\nval b = Point(1, 2)\nprintln(a == b)\nprintln(a === b)",
     ["true puis true", "false puis false", "true puis false", "false puis true"], [2],
     "== compare le contenu via equals, généré par data : les deux points sont égaux. === compare l'identité : ce sont deux objets distincts en mémoire."),
    ("single", "Pourquoi ce code ne compile-t-il pas ?", "class Animal(val nom: String)\nclass Chien(nom: String) : Animal(nom)",
     ["Animal n'est pas open : on ne peut pas en hériter", "Il manque le mot clé extends", "Chien doit déclarer val nom", "Une classe ne peut pas avoir de paramètre"], [0],
     "Les classes Kotlin sont final par défaut. Pour autoriser l'héritage, il faut déclarer open class Animal (ou abstract class)."),
    ("single", "Quel est l'intérêt principal d'une sealed interface utilisée dans un when ?", None,
     ["Le when s'exécute plus vite", "Elle permet d'hériter de plusieurs classes", "Le when peut être exhaustif sans else, et le compilateur signale un cas oublié", "Elle rend les objets immuables"], [2],
     "Toutes les implémentations d'une sealed interface sont connues à la compilation : un when qui les traite toutes n'a pas besoin d'else, et l'ajout d'un nouveau cas fait échouer la compilation des when incomplets."),
    ("multiple", "Quelles affirmations sur object et companion object sont exactes ?", None,
     ["object déclare une classe et son unique instance", "Un companion object permet d'écrire NomDeClasse.fabrique()", "Kotlin utilise le mot clé static pour les membres de classe", "const val déclare une constante connue à la compilation"], [0, 1, 3],
     "object crée un singleton ; les membres d'un companion object s'appellent via le nom de la classe ; const val déclare une constante de compilation. Kotlin n'a pas de mot clé static : le companion object le remplace."),
    ("single", "Que renvoie listOf(3, 8, 5, 10).filter { it > 4 }.map { it * 2 } ?", None,
     ["[16, 10, 20]", "[6, 16, 10, 20]", "[8, 5, 10]", "[16, 20]"], [0],
     "filter garde 8, 5 et 10 (strictement supérieurs à 4), puis map les double : [16, 10, 20]. L'ordre d'origine est conservé."),
    ("single", "Quel est le type de ventes.groupBy { it.categorie } si ventes est une List<Vente> et categorie un String ?", None,
     ["List<String>", "Map<String, Vente>", "Map<String, List<Vente>>", "Set<Vente>"], [2],
     "groupBy associe à chaque clé calculée la liste de tous les éléments qui ont cette clé, d'où Map<String, List<Vente>>. associateBy donnerait Map<String, Vente> (un seul élément par clé)."),
    ("true_false", "En Kotlin, le compilateur oblige à capturer ou déclarer les exceptions qu'une fonction peut lever.", None,
     ["Vrai", "Faux"], [1],
     "Kotlin n'a pas d'exceptions vérifiées (checked exceptions) : aucune capture n'est imposée. C'est au développeur de documenter et de gérer les exceptions possibles."),
    ("single", "Quelle exception lève require(montant > 0) { \"Montant invalide\" } quand montant vaut -3 ?", None,
     ["IllegalStateException", "NullPointerException", "ArithmeticException", "IllegalArgumentException"], [3],
     "require sert à valider un argument et lève une IllegalArgumentException avec le message fourni. check, qui valide un état, lèverait une IllegalStateException."),
    ("multiple", "Que vaut r, et quelles lignes affichent 0 ?", "val r = runCatching { \"abc\".toInt() }\nprintln(r.getOrNull() ?: 0)   // ligne A\nprintln(r.getOrElse { 0 })      // ligne B\nprintln(r.isSuccess)            // ligne C",
     ["r est un Result en échec (Failure)", "La ligne A affiche 0", "La ligne B affiche 0", "La ligne C affiche true"], [0, 1, 2],
     "\"abc\".toInt() lève une NumberFormatException, capturée par runCatching : r est un échec. getOrNull renvoie null, remplacé par 0 grâce à ?: ; getOrElse renvoie la valeur de secours 0 ; isSuccess vaut false."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les bases du langage Kotlin",
        "description": "Variables, types, sécurité vis-à-vis de null, conditions, boucles, fonctions et lambdas.",
        "status": "published",
        "lessons": [
            ("decouvrir-kotlin", "Découvrir Kotlin : variables et types",
             "Premier programme, val et var, types de base, inférence, calculs et gabarits de chaînes.", M1_L1, 35),
            ("null-safety-et-conditions", "Null-safety, conditions et boucles",
             "Types nullables, ?., ?:, !!, let, smart cast, if et when comme expressions, intervalles.", M1_L2, 40),
            ("fonctions-et-lambdas", "Fonctions, extensions et lambdas",
             "Paramètres par défaut et nommés, fonctions d'extension, lambdas et fonctions d'ordre supérieur.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Les bases du langage Kotlin", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Objets, collections et erreurs",
        "description": "Classes et interfaces, data classes, sealed classes, objets, collections et gestion des erreurs.",
        "status": "published",
        "lessons": [
            ("classes-et-heritage", "Classes, héritage et interfaces",
             "Constructeur principal, init, encapsulation, open/override, classes abstraites, interfaces, lazy.", M2_L1, 40),
            ("data-sealed-object", "Data classes, sealed classes et objets",
             "data class et copy, enum class, sealed interface et when exhaustif, object et companion object.", M2_L2, 40),
            ("collections-et-erreurs", "Collections et gestion des erreurs",
             "List, Set, Map, map/filter/groupBy, exceptions, require/check et le type Result.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Objets, collections et erreurs", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Coroutines, Flow et projet Android",
        "description": "Programmation asynchrone avec les coroutines, flux de données avec Flow et StateFlow, tests unitaires, puis anatomie d'un projet Android.",
        "status": "published",
        "lessons": [
            ("coroutines", "Les coroutines",
             "suspend, launch, async, Dispatchers, withContext, concurrence structurée et annulation.", _m35.M3_L1, 45),
            ("flow-stateflow-tests", "Flow, StateFlow et tests unitaires",
             "Flux froids et opérateurs, StateFlow, encapsulation de l'état, tests avec JUnit et runTest.", _m35.M3_L2, 45),
            ("projet-android", "Anatomie d'un projet Android",
             "Android Studio, Gradle en Kotlin DSL, manifeste, Activity, cycle de vie et permissions.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Coroutines, Flow et projet Android", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Interfaces avec Jetpack Compose",
        "description": "Fonctions composables, état et recomposition, mise en page, Material 3, navigation entre écrans et architecture MVVM.",
        "status": "published",
        "lessons": [
            ("composables-et-etat", "Composables, état et recomposition",
             "@Composable, remember, mutableStateOf, rememberSaveable, recomposition et état remonté.", _m35.M4_L1, 45),
            ("mise-en-page-material3", "Mise en page, listes et Material 3",
             "Column, Row, Box, modificateurs, LazyColumn, Scaffold, composants Material 3 et thèmes.", _m35.M4_L2, 45),
            ("navigation-et-mvvm", "Navigation et architecture MVVM",
             "Navigation Compose, arguments, pile de retour, ViewModel, UiState et StateFlow.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Interfaces avec Jetpack Compose", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Données, réseau et publication",
        "description": "Stockage local avec Room et DataStore, appels réseau, synchronisation, injection de dépendances, puis mini-projet et publication.",
        "status": "published",
        "lessons": [
            ("room-et-datastore", "Stockage local : Room et DataStore",
             "Entité, DAO, base Room, Flow, dépôt, préférences avec DataStore et conteneur de dépendances.", _m35.M5_L1, 45),
            ("reseau-et-synchronisation", "Réseau, synchronisation et injection",
             "Retrofit, sérialisation JSON, erreurs et hors ligne, cache local + rafraîchissement, Hilt en aperçu.", _m35.M5_L2, 45),
            ("mini-projet-taches", "Mini-projet : application de tâches",
             "Compose, ViewModel, Room et synchronisation avec une API fictive, tests, puis publication.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Données, réseau et publication", _m35.QUIZ_M5),
    },
]
