"""Contenu de la formation « Rust pour débutants » (SMK Academy).

Blocs ```rust pour le code, ```text pour la sortie du programme (ou l'essentiel d'un message du compilateur),
```solution-rust pour les corrections. Chaque programme complet (avec fn main) suivi d'un bloc ```text est
compilé avec rustc (édition 2021) et exécuté par scripts/check_code_blocks.py, qui compare la sortie.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("rust_debutant_m3_m5", _Path(__file__).with_name("rust_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "rust-debutant",
    "title": "Rust pour débutants",
    "subtitle": "Sécurité mémoire sans ramasse-miettes.",
    "description": (
        "Rust est un langage compilé qui garantit la sécurité de la mémoire sans ramasse-miettes, grâce à ses "
        "règles de possession et d'emprunt vérifiées par le compilateur. Cette formation part des bases (Cargo, "
        "variables, fonctions), explique pas à pas la possession et l'emprunt, puis les structures, enums, "
        "collections, traits et génériques. Elle se termine par la gestion des erreurs et la construction d'un "
        "outil en ligne de commande complet ; chaque leçon propose des exemples compilés et des exercices corrigés."
    ),
    "category": "Programmation",
    "category_slug": "programmation",
    "topic": "Rust",
    "cover_label": "Rs",
    "level": "intermediaire",
    "duration_minutes": 900,
    "objectives": [
        "Comprendre possession et emprunt",
        "Utiliser enums, traits et gestion d'erreurs",
        "Construire un outil en ligne de commande",
    ],
    "prerequisites": [
        "Bases d'un langage de programmation (variables, conditions, boucles, fonctions)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 19,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas avec Rust et Cargo
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que Rust ?

Rust est un langage de programmation **compilé** : votre code source est traduit, avant l'exécution, en un programme natif pour votre machine. Ses objectifs principaux :

- **la performance**, comparable à celle de C et C++ ;
- **la sécurité de la mémoire** : pas d'accès à une zone mémoire libérée, pas de pointeur nul, pas de *data race* (deux fils d'exécution qui modifient la même donnée en même temps) ;
- **sans ramasse-miettes** (*garbage collector*, le mécanisme qui libère automatiquement la mémoire inutilisée en Java, Python ou JavaScript).

Comment Rust y parvient-il ? Grâce à des règles de **possession** (*ownership*) et d'**emprunt** (*borrowing*) vérifiées **à la compilation**. Si votre programme risque d'utiliser la mémoire de façon dangereuse, il ne compile tout simplement pas. Ces règles sont le cœur du module 2.

Rust a été lancé chez Mozilla ; sa version 1.0 date de 2015. On l'utilise aujourd'hui pour des outils en ligne de commande, des services réseau, des systèmes embarqués ou du code exécuté dans le navigateur via WebAssembly.

> Le compilateur Rust est exigeant, mais ses messages d'erreur sont parmi les plus pédagogiques qui soient. Prenez l'habitude de les lire en entier : ils proposent souvent la correction.

## Installer Rust

La méthode officielle passe par **rustup**, l'outil d'installation et de mise à jour (instructions sur le site rust-lang.org). Il installe notamment :

| Outil | Rôle |
|---|---|
| `rustc` | le compilateur |
| `cargo` | le gestionnaire de projets : création, compilation, exécution, tests, dépendances |
| `rustfmt` (`cargo fmt`) | met en forme le code selon le style standard |
| `clippy` (`cargo clippy`) | signale les erreurs courantes et le code améliorable |

Vérifiez l'installation dans un terminal :

```bash
rustc --version
cargo --version
```

Chaque commande affiche un numéro de version. Rust publie une nouvelle version stable toutes les six semaines ; `rustup update` met votre installation à jour.

## Votre premier projet avec Cargo

On ne compile presque jamais un fichier à la main : on crée un **projet Cargo**.

```bash
cargo new bonjour
cd bonjour
```

Cargo crée cette arborescence :

```text
bonjour/
├── .gitignore
├── Cargo.toml
└── src/
    └── main.rs
```

- `Cargo.toml` est le **manifeste** du projet : nom, version, édition de Rust et dépendances ;
- `src/main.rs` contient le point d'entrée du programme.

```toml
[package]
name = "bonjour"
version = "0.1.0"
edition = "2024"

[dependencies]
```

L'**édition** fixe certaines règles du langage (2015, 2018, 2021, 2024). Les versions récentes de Cargo choisissent 2024 ; tous les exemples de cette formation fonctionnent aussi bien en édition 2021 qu'en 2024. La section `[dependencies]` accueille les bibliothèques externes, appelées **crates** ; nous n'en utiliserons aucune : la bibliothèque standard suffit.

Le fichier `src/main.rs` généré contient déjà un programme :

```rust
fn main() {
    println!("Hello, world!");
}
```

```text
Hello, world!
```

Lancez-le avec `cargo run` : Cargo compile puis exécute.

```text
   Compiling bonjour v0.1.0 (/home/vous/bonjour)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.17s
     Running `target/debug/bonjour`
Hello, world!
```

## Les commandes Cargo essentielles

| Commande | Effet |
|---|---|
| `cargo run` | compile (si nécessaire) puis exécute |
| `cargo build` | compile dans `target/debug/` (rapide à compiler, non optimisé) |
| `cargo build --release` | compile une version optimisée dans `target/release/` |
| `cargo check` | vérifie que le code compile, sans produire d'exécutable : le plus rapide |
| `cargo test` | lance les tests (module 5) |
| `cargo fmt` / `cargo clippy` | mise en forme / conseils de qualité |

> Pendant que vous écrivez, `cargo check` donne un retour très rapide. Gardez `--release` pour mesurer des performances ou distribuer votre programme.

## Afficher du texte : `println!`

`fn main()` déclare la fonction principale, appelée au démarrage. `println!` affiche une ligne ; le **point d'exclamation** indique qu'il s'agit d'une **macro** (du code qui génère du code à la compilation) et non d'une fonction ordinaire. Les accolades `{}` sont remplacées par les valeurs fournies :

```rust
fn main() {
    let langage = "Rust";
    let annee = 2015;
    println!("Bonjour, {} !", langage);
    println!("{langage} 1.0 est sorti en {annee}.");
    println!("{0} + {0} = {1}", 2, 2 + 2);
    println!("Pi vaut environ {:.2}", 3.14159);
    println!("[{:>6}]", "abc");
    println!("[{:<6}]", "abc");
    println!("[{:^7}]", "abc");
    println!("{:?}", "du \"texte\"");
}
```

```text
Bonjour, Rust !
Rust 1.0 est sorti en 2015.
2 + 2 = 4
Pi vaut environ 3.14
[   abc]
[abc   ]
[  abc  ]
"du \"texte\""
```

| Syntaxe | Signification |
|---|---|
| `{}` | affichage « pour l'utilisateur » (*Display*) |
| `{nom}` | insère directement la variable `nom` |
| `{0}`, `{1}` | arguments par position |
| `{:.2}` | 2 chiffres après la virgule |
| `{:>6}`, `{:<6}`, `{:^7}` | alignement à droite, à gauche, centré sur une largeur donnée |
| `{:?}` | affichage « de débogage » (*Debug*), utile pour inspecter une valeur |

Autres macros utiles : `print!` (sans retour à la ligne), `eprintln!` (affiche sur la **sortie d'erreur**, à utiliser pour les messages d'erreur) et `format!` (construit une chaîne au lieu de l'afficher).

## Les règles d'écriture

- Chaque instruction se termine par un **point-virgule** `;`.
- Les blocs sont délimités par des **accolades** `{ }` ; l'indentation standard est de 4 espaces (`cargo fmt` s'en charge).
- Noms de variables et de fonctions en **snake_case** : `prix_total`, `calculer_moyenne`.
- Commentaires : `//` sur une ligne, `/* … */` sur plusieurs ; `///` documente l'élément qui suit (fonction, structure) et apparaît dans la documentation générée par `cargo doc`.

```rust
/// Point d'entrée du programme.
fn main() {
    // Affiche une somme
    let total = 12 + 30; /* commentaire en ligne */
    println!("Total : {total}");
}
```

```text
Total : 42
```

## À retenir

- Rust est compilé, rapide et sûr pour la mémoire, sans ramasse-miettes.
- `cargo new` crée un projet ; `cargo run` compile et exécute ; `cargo check` vérifie rapidement.
- `Cargo.toml` décrit le projet ; le code commence dans `src/main.rs`, par `fn main()`.
- `println!` est une macro : `{}` pour l'affichage normal, `{:?}` pour le débogage, `{:.2}` pour arrondir.
- Lisez les messages du compilateur en entier : ils indiquent souvent la solution.

## Exercices

### Exercice 1 — Carte de visite

Écrivez un programme qui stocke votre prénom et votre ville dans deux variables, puis affiche `Je m'appelle Amina et j'habite à Lyon.` à l'aide de `{prenom}` et `{ville}`, et enfin le résultat de `17 * 3`.

```solution-rust
fn main() {
    let prenom = "Amina";
    let ville = "Lyon";
    println!("Je m'appelle {prenom} et j'habite à {ville}.");
    println!("{}", 17 * 3);
}
```

```text
Je m'appelle Amina et j'habite à Lyon.
51
```

### Exercice 2 — Trouvez les erreurs

Ce programme ne compile pas. Trouvez les deux erreurs.

```text
fn main() {
    Println!("Bonjour");
    println("Au revoir");
}
```

```solution-text
1. Rust distingue les majuscules : la macro s'appelle println!, pas Println!.
2. Il manque le point d'exclamation dans println("Au revoir") : sans « ! », Rust cherche une fonction
   println qui n'existe pas. Correction : println!("Au revoir");
```

### Exercice 3 — Tableau aligné

Affichez ces deux lignes en alignant le nom sur 8 caractères à gauche et le prix sur 7 caractères à droite, avec 2 décimales : un café à 2.5 et un croissant à 1.2.

```solution-rust
fn main() {
    println!("{:<8}|{:>7.2}", "café", 2.5);
    println!("{:<8}|{:>7.2}", "croissant", 1.2);
}
```

```text
café    |   2.50
croissant|   1.20
```

Remarquez que « croissant » fait 9 caractères : une largeur est un **minimum**, jamais une troncature.
"""

M1_L2 = r"""
## Déclarer une variable : `let`

Une variable se déclare avec `let`. En Rust, une variable est **immuable par défaut** : une fois sa valeur donnée, elle ne peut plus changer. Le compilateur refuse donc ce programme :

```rust
fn main() {
    let x = 5;
    println!("x = {x}");
    x = 6;
    println!("x = {x}");
}
```

```text
error[E0384]: cannot assign twice to immutable variable `x`
 --> src/main.rs:4:5
  |
2 |     let x = 5;
  |         - first assignment to `x`
3 |     println!("x = {x}");
4 |     x = 6;
  |     ^^^^^ cannot assign twice to immutable variable
  |
help: consider making this binding mutable
  |
2 |     let mut x = 5;
  |         +++

error: aborting due to 1 previous error
```

Le message indique la ligne fautive, explique le problème et propose la correction : ajouter **`mut`** (*mutable*, modifiable).

```rust
fn main() {
    let mut compteur = 0;
    compteur += 1;
    compteur += 1;
    println!("compteur = {compteur}");
}
```

```text
compteur = 2
```

> L'immuabilité par défaut n'est pas une contrainte gratuite : en lisant `let`, vous savez que la valeur ne changera pas, ce qui rend le code plus facile à comprendre. N'ajoutez `mut` que lorsque c'est nécessaire.

## Le masquage (*shadowing*)

On peut déclarer une **nouvelle** variable portant le même nom qu'une précédente : elle la **masque**. Contrairement à `mut`, le masquage permet même de changer de type.

```rust
fn main() {
    let saisie = "42";
    let saisie: i32 = saisie.parse().unwrap();
    let saisie = saisie * 2;
    println!("{saisie}");
}
```

```text
84
```

`parse()` convertit un texte en nombre ; `unwrap()` récupère le résultat (nous verrons au module 3 pourquoi cette conversion peut échouer et comment la gérer proprement). L'annotation `: i32` indique le type voulu.

## Les constantes

Une **constante** se déclare avec `const`, en MAJUSCULES, et son type est **obligatoire**. Sa valeur doit être connue à la compilation.

```rust
const TVA: f64 = 0.2;
const MAX_ETUDIANTS: u32 = 30;

fn main() {
    let prix_ht = 50.0;
    println!("Prix TTC : {}", prix_ht * (1.0 + TVA));
    println!("Places : {MAX_ETUDIANTS}");
}
```

```text
Prix TTC : 60
Places : 30
```

Notez que Rust affiche le flottant `60.0` sous la forme `60` avec `{}` ; utilisez `{:.2}` pour imposer des décimales.

## Les types scalaires

Rust est **statiquement typé** : chaque variable a un type connu à la compilation. Le plus souvent, le compilateur le **déduit** (inférence), mais vous pouvez l'écrire.

| Catégorie | Types | Remarques |
|---|---|---|
| Entiers signés | `i8`, `i16`, `i32`, `i64`, `i128`, `isize` | `i32` par défaut |
| Entiers non signés | `u8`, `u16`, `u32`, `u64`, `u128`, `usize` | positifs ou nuls ; `usize` sert aux indices et tailles |
| Flottants | `f32`, `f64` | `f64` par défaut |
| Booléen | `bool` | `true` ou `false` |
| Caractère | `char` | un caractère Unicode, entre apostrophes : `'a'`, `'é'` |

Le nombre indique la taille en bits : un `u8` va de 0 à 255.

```rust
fn main() {
    let a: i32 = 7;
    let b: i32 = 2;
    println!("{}", a / b);
    println!("{}", a % b);
    println!("{}", 7.0 / 2.0);
    println!("{}", a as f64 / b as f64);
    println!("{}", u8::MAX);
    println!("{}", i32::MAX);
}
```

```text
3
1
3.5
3.5
255
2147483647
```

- Entre deux entiers, `/` est une **division entière** ; `%` donne le reste.
- Rust **ne convertit jamais implicitement** un type numérique en un autre. Multiplier un `i32` par un `f64` est une erreur (`cannot multiply i32 by f64`) : il faut convertir explicitement avec **`as`**.

## Dépassement de capacité

Que se passe-t-il si une valeur dépasse les bornes de son type ? En mode *debug* (`cargo run`), le programme s'arrête avec un **panic** (*attempt to add with overflow*) ; en mode `--release`, la valeur « fait le tour » silencieusement. Pour décider vous-même du comportement, utilisez les méthodes dédiées :

```rust
fn main() {
    let x: u8 = 250;
    println!("{:?}", x.checked_add(10));
    println!("{:?}", x.checked_add(5));
    println!("{}", x.wrapping_add(10));
    println!("{}", x.saturating_add(10));
}
```

```text
None
Some(255)
4
255
```

- `checked_add` renvoie `None` en cas de dépassement, sinon `Some(résultat)` (le type `Option` est présenté au module 3) ;
- `wrapping_add` fait le tour (250 + 10 = 260, soit 4 modulo 256) ;
- `saturating_add` s'arrête à la valeur maximale.

## Caractères et texte

Un `char` occupe 4 octets et représente n'importe quel caractère Unicode. Le texte, lui, est encodé en **UTF-8** : un caractère accentué occupe plusieurs octets.

```rust
fn main() {
    let lettre = 'é';
    let symbole = '♥';
    println!("{lettre} {symbole}");
    println!("{}", std::mem::size_of::<char>());
    println!("{}", "e".len());
    println!("{}", "é".len());
    println!("{}", "été".chars().count());
}
```

```text
é ♥
4
1
2
3
```

`len()` compte les **octets**, `chars().count()` compte les **caractères**. Retenez cette différence : elle compte dès qu'on découpe du texte (module 2).

## Tuples et tableaux

Un **tuple** regroupe un nombre fixe de valeurs de types éventuellement différents. Un **tableau** (*array*) contient un nombre fixe de valeurs du **même** type.

```rust
fn main() {
    let produit: (&str, u32, f64) = ("stylo", 3, 1.5);
    println!("{} x {} à {}", produit.1, produit.0, produit.2);

    let (nom, quantite, prix) = produit;
    println!("Total pour {nom} : {:.2}", quantite as f64 * prix);

    let notes: [u32; 4] = [12, 15, 9, 18];
    println!("Première note : {}", notes[0]);
    println!("Nombre de notes : {}", notes.len());
    println!("{:?}", notes);

    let zeros = [0; 3];
    println!("{:?}", zeros);
}
```

```text
3 x stylo à 1.5
Total pour stylo : 4.50
Première note : 12
Nombre de notes : 4
[12, 15, 9, 18]
[0, 0, 0]
```

- On accède aux éléments d'un tuple par `.0`, `.1`… ou on le **déstructure** : `let (a, b, c) = tuple;`.
- Le type d'un tableau s'écrit `[type; taille]` ; `[0; 3]` crée trois zéros. Les indices commencent à 0.
- Un indice hors limites provoque un panic au lieu de lire une zone mémoire au hasard : c'est l'une des garanties de Rust. Pour une liste dont la taille varie, on utilise un `Vec` (module 4).

## À retenir

- `let` déclare une variable **immuable** ; `let mut` la rend modifiable.
- Le masquage (`let x = …` à nouveau) crée une nouvelle variable, éventuellement d'un autre type.
- `const NOM: Type = valeur;` pour les constantes, type obligatoire.
- Types : `i32` et `f64` par défaut, `usize` pour les indices, `bool`, `char` ; aucune conversion implicite, utilisez `as`.
- Tuples `(a, b)` et tableaux `[T; N]` ont une taille fixe ; `{:?}` les affiche.

## Exercices

### Exercice 1 — Conversion de températures

Déclarez une constante `CELSIUS: f64 = 21.5` et affichez la température en Fahrenheit (F = C × 9 / 5 + 32) avec une décimale.

```solution-rust
const CELSIUS: f64 = 21.5;

fn main() {
    let fahrenheit = CELSIUS * 9.0 / 5.0 + 32.0;
    println!("{CELSIUS} °C = {fahrenheit:.1} °F");
}
```

```text
21.5 °C = 70.7 °F
```

On écrit `9.0` et non `9` : Rust ne mélange pas `f64` et entiers.

### Exercice 2 — Moyenne d'un tableau

Avec `let notes = [14, 9, 17, 12];` (des `i32`), affichez la somme puis la moyenne avec deux décimales. Additionnez les éléments un par un.

```solution-rust
fn main() {
    let notes = [14, 9, 17, 12];
    let somme = notes[0] + notes[1] + notes[2] + notes[3];
    let moyenne = somme as f64 / notes.len() as f64;
    println!("Somme : {somme}");
    println!("Moyenne : {moyenne:.2}");
}
```

```text
Somme : 52
Moyenne : 13.00
```

Sans les conversions `as f64`, `52 / 4` serait une division entière. Au module suivant, une boucle `for` remplacera l'addition manuelle.

### Exercice 3 — mut ou masquage ?

Expliquez la différence entre `let mut x = 5; x = 6;` et `let x = 5; let x = 6;`.

```solution-text
Avec mut, il n'existe qu'une seule variable dont la valeur change ; son type ne peut pas changer.
Avec le masquage, le second let crée une NOUVELLE variable du même nom qui cache la première ; elle reste
immuable et peut avoir un autre type (par exemple un texte converti en nombre).
```
"""

M1_L3 = r"""
## Déclarer une fonction

Une fonction se déclare avec `fn`. Les **types des paramètres sont obligatoires**, ainsi que le type de retour après `->`.

```rust
fn saluer(prenom: &str) {
    println!("Bonjour {prenom} !");
}

fn aire_rectangle(largeur: f64, hauteur: f64) -> f64 {
    largeur * hauteur
}

fn main() {
    saluer("Lucas");
    let aire = aire_rectangle(3.0, 4.5);
    println!("Aire : {aire}");
}
```

```text
Bonjour Lucas !
Aire : 13.5
```

Le type `&str` désigne un texte emprunté ; vous comprendrez le `&` au module 2. L'ordre des fonctions dans le fichier n'a pas d'importance : `main` peut appeler une fonction écrite plus bas.

## Instructions et expressions

C'est une notion clé de Rust :

- une **instruction** effectue une action et ne produit pas de valeur (`let x = 3;`) ;
- une **expression** produit une valeur (`5 + 2`, un appel de fonction, un bloc `{ … }`).

La **dernière expression** d'un bloc, écrite **sans point-virgule**, est la valeur du bloc. C'est pourquoi `aire_rectangle` n'a pas besoin de `return` : `largeur * hauteur` est la valeur renvoyée. Ajouter un point-virgule transforme l'expression en instruction, et le compilateur le signale :

```rust
fn carre(n: i32) -> i32 {
    n * n;
}

fn main() {
    println!("{}", carre(4));
}
```

```text
error[E0308]: mismatched types
 --> src/main.rs:1:21
  |
1 | fn carre(n: i32) -> i32 {
  |    -----            ^^^ expected `i32`, found `()`
  |    |
  |    implicitly returns `()` as its body has no tail or `return` expression
2 |     n * n;
  |          - help: remove this semicolon to return this value

error: aborting due to 1 previous error
```

`()` est le **type unité** : « pas de valeur ». Une fonction sans `->` renvoie `()`.

Le mot-clé `return` existe aussi ; on le réserve aux **sorties anticipées** :

```rust
fn prix_reduit(prix: f64, est_membre: bool) -> f64 {
    if !est_membre {
        return prix;
    }
    prix * 0.9
}

fn main() {
    println!("{}", prix_reduit(80.0, false));
    println!("{}", prix_reduit(80.0, true));
}
```

```text
80
72
```

## `if` est une expression

La condition d'un `if` doit être un **`bool`** : contrairement à JavaScript ou Python, `if 1` ou `if texte` sont refusés. Pas de parenthèses autour de la condition, mais des accolades obligatoires.

```rust
fn mention(note: u32) -> &'static str {
    if note >= 16 {
        "Très bien"
    } else if note >= 14 {
        "Bien"
    } else if note >= 10 {
        "Passable"
    } else {
        "Non validé"
    }
}

fn main() {
    let note = 15;
    println!("{note} : {}", mention(note));
    let statut = if note >= 10 { "admis" } else { "ajourné" };
    println!("Statut : {statut}");
}
```

```text
15 : Bien
Statut : admis
```

Comme `if` produit une valeur, il remplace l'opérateur ternaire d'autres langages. Toutes les branches doivent produire le **même type**. (`&'static str` désigne un texte écrit dans le programme ; l'annotation `'static` sera expliquée au module 2.)

## Les boucles

Rust propose trois boucles : `loop`, `while` et `for`.

### `loop` : répéter jusqu'à `break`

`loop` répète indéfiniment ; `break` en sort, et peut **renvoyer une valeur** :

```rust
fn main() {
    let mut capital = 1000.0;
    let mut annees = 0;
    let resultat = loop {
        capital *= 1.1;
        annees += 1;
        if capital >= 1500.0 {
            break annees;
        }
    };
    println!("Objectif atteint en {resultat} ans ({capital:.2} €)");
}
```

```text
Objectif atteint en 5 ans (1610.51 €)
```

### `while` : tant qu'une condition est vraie

```rust
fn main() {
    let mut n = 3;
    while n > 0 {
        println!("{n}…");
        n -= 1;
    }
    println!("Décollage !");
}
```

```text
3…
2…
1…
Décollage !
```

### `for` : parcourir

`for` parcourt un **intervalle** ou une collection. C'est la boucle la plus utilisée, car elle ne peut ni oublier d'avancer ni dépasser la fin.

```rust
fn main() {
    for i in 1..4 {
        print!("{i} ");
    }
    println!();
    for i in (1..=3).rev() {
        print!("{i} ");
    }
    println!();
    let villes = ["Paris", "Lyon", "Lille"];
    for ville in villes {
        println!("- {ville}");
    }
    for (indice, ville) in villes.iter().enumerate() {
        println!("{indice} : {ville}");
    }
}
```

```text
1 2 3
3 2 1
- Paris
- Lyon
- Lille
0 : Paris
1 : Lyon
2 : Lille
```

| Intervalle | Valeurs |
|---|---|
| `1..4` | 1, 2, 3 (fin exclue) |
| `1..=4` | 1, 2, 3, 4 (fin incluse) |
| `(1..=3).rev()` | 3, 2, 1 |

`enumerate()` fournit la position en plus de l'élément. `continue` passe au tour suivant ; `break` sort de la boucle.

### Boucles imbriquées et étiquettes

Une **étiquette** (`'nom:`) permet de sortir d'une boucle extérieure depuis une boucle intérieure :

```rust
fn main() {
    'recherche: for a in 1..10 {
        for b in a..10 {
            if a * b == 24 {
                println!("Trouvé : {a} x {b}");
                break 'recherche;
            }
        }
    }
}
```

```text
Trouvé : 3 x 8
```

## Un programme complet

```rust
fn est_premier(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn main() {
    let mut trouves = 0;
    for n in 1..=30 {
        if est_premier(n) {
            print!("{n} ");
            trouves += 1;
        }
    }
    println!();
    println!("{trouves} nombres premiers jusqu'à 30");
}
```

```text
2 3 5 7 11 13 17 19 23 29
10 nombres premiers jusqu'à 30
```

## À retenir

- `fn nom(param: Type) -> TypeRetour { … }` : types des paramètres et du retour obligatoires.
- La dernière expression **sans point-virgule** est la valeur renvoyée ; `return` sert aux sorties anticipées.
- `if` est une expression : `let x = if c { a } else { b };` ; la condition doit être un `bool`.
- `loop` (avec `break valeur`), `while`, et surtout `for x in collection` ou `for i in 1..=n`.
- Étiquettes `'nom:` pour sortir d'une boucle extérieure.

## Exercices

### Exercice 1 — Factorielle

Écrivez `fn factorielle(n: u64) -> u64` avec une boucle `for`, puis affichez `factorielle(5)` et `factorielle(10)`.

```solution-rust
fn factorielle(n: u64) -> u64 {
    let mut resultat = 1;
    for i in 2..=n {
        resultat *= i;
    }
    resultat
}

fn main() {
    println!("5! = {}", factorielle(5));
    println!("10! = {}", factorielle(10));
}
```

```text
5! = 120
10! = 3628800
```

### Exercice 2 — FizzBuzz

Pour les nombres de 1 à 15, affichez `Fizz` pour les multiples de 3, `Buzz` pour les multiples de 5, `FizzBuzz` pour les multiples des deux, et le nombre sinon. Utilisez `if` comme expression.

```solution-rust
fn main() {
    for n in 1..=15 {
        let texte = if n % 15 == 0 {
            String::from("FizzBuzz")
        } else if n % 3 == 0 {
            String::from("Fizz")
        } else if n % 5 == 0 {
            String::from("Buzz")
        } else {
            n.to_string()
        };
        print!("{texte} ");
    }
    println!();
}
```

```text
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

Toutes les branches doivent avoir le même type : on produit donc partout une `String` (texte possédé, module 2), avec `to_string()` pour le nombre.

### Exercice 3 — Somme des chiffres

Écrivez `fn somme_chiffres(mut n: u32) -> u32` qui additionne les chiffres d'un nombre (1234 → 10) avec une boucle `while` et les opérateurs `%` et `/`.

```solution-rust
fn somme_chiffres(mut n: u32) -> u32 {
    let mut somme = 0;
    while n > 0 {
        somme += n % 10;
        n /= 10;
    }
    somme
}

fn main() {
    println!("{}", somme_chiffres(1234));
    println!("{}", somme_chiffres(9075));
}
```

```text
10
21
```

`mut n` dans la signature rend le paramètre modifiable à l'intérieur de la fonction.
"""

# ---------------------------------------------------------------------------
# Module 2 — Possession et emprunt
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le problème que Rust résout

Tout programme doit **libérer** la mémoire qu'il n'utilise plus. Deux approches dominent :

| Approche | Langages | Inconvénient |
|---|---|---|
| Libération manuelle (`malloc`/`free`) | C, C++ | oublis (fuites), double libération, accès après libération : bogues graves et failles de sécurité |
| Ramasse-miettes | Java, Python, JavaScript, Go | coût à l'exécution, pauses imprévisibles |

Rust choisit une troisième voie : un ensemble de règles, la **possession** (*ownership*), vérifiées par le compilateur. La mémoire est libérée automatiquement, au bon moment, sans coût à l'exécution.

## La pile et le tas

- La **pile** (*stack*) stocke les valeurs de taille fixe connue à la compilation (`i32`, `f64`, `bool`, `char`, tuples et tableaux de ces types). Elle est très rapide et se vide automatiquement à la sortie de chaque fonction.
- Le **tas** (*heap*) stocke les données dont la taille peut varier pendant l'exécution, comme un texte qu'on allonge. Le programme y réserve de la place et doit la rendre.

Le type **`String`** est un texte modifiable stocké sur le tas. Sur la pile, une `String` n'est qu'un petit en-tête : un pointeur vers les octets, une longueur et une capacité.

```rust
fn main() {
    let mut s = String::from("Bonjour");
    s.push_str(", Rust");
    s.push('!');
    println!("{s}");
    println!("longueur = {}", s.len());
}
```

```text
Bonjour, Rust!
longueur = 14
```

À ne pas confondre avec les **littéraux** comme `"Bonjour"`, de type `&str` : ils sont écrits dans le programme lui-même et ne peuvent pas être modifiés.

## Les trois règles de la possession

1. Chaque valeur a un **propriétaire** (*owner*) : la variable qui la contient.
2. Il n'y a qu'**un seul propriétaire à la fois**.
3. Quand le propriétaire sort de sa **portée** (*scope*, le bloc `{ }` où il est déclaré), la valeur est **libérée** (*dropped*).

La règle 3 se voit très bien avec un type qui affiche un message au moment de sa libération. (`struct` et `impl` seront détaillés au module 3 ; retenez ici seulement l'ordre des messages.)

```rust
struct Ressource {
    nom: String,
}

impl Drop for Ressource {
    fn drop(&mut self) {
        println!("Libération de {}", self.nom);
    }
}

fn main() {
    let _a = Ressource { nom: String::from("A") };
    {
        let _b = Ressource { nom: String::from("B") };
        println!("Fin du bloc interne");
    }
    println!("Fin de main");
}
```

```text
Fin du bloc interne
Libération de B
Fin de main
Libération de A
```

`B` est libérée dès la fin du bloc interne ; `A` à la fin de `main`. Aucune ligne de code ne demande cette libération : le compilateur l'insère.

## Le déplacement (*move*)

Que se passe-t-il quand on affecte une `String` à une autre variable ?

```rust
fn main() {
    let s1 = String::from("Rust");
    let s2 = s1;
    println!("{s1}");
    println!("{s2}");
}
```

```text
error[E0382]: borrow of moved value: `s1`
 --> src/main.rs:4:16
  |
2 |     let s1 = String::from("Rust");
  |         -- move occurs because `s1` has type `String`, which does not implement the `Copy` trait
3 |     let s2 = s1;
  |              -- value moved here
4 |     println!("{s1}");
  |                ^^ value borrowed here after move
  |
help: consider cloning the value if the performance cost is acceptable
  |
3 |     let s2 = s1.clone();
  |                ++++++++

error: aborting due to 1 previous error
```

`let s2 = s1;` ne copie pas le texte : il **déplace** la possession de `s1` vers `s2`. Après le déplacement, `s1` n'est plus utilisable. Pourquoi ? S'il y avait deux propriétaires, le texte serait libéré deux fois à la fin de `main` (double libération). Rust l'interdit à la compilation.

## Copier explicitement : `clone`

Si vous avez vraiment besoin de deux textes indépendants, demandez une copie avec `clone()` :

```rust
fn main() {
    let original = String::from("Rust");
    let mut copie = original.clone();
    copie.push_str(" 2021");
    println!("{original} / {copie}");
}
```

```text
Rust / Rust 2021
```

`clone()` duplique les données du tas : c'est une opération visible, et potentiellement coûteuse pour de gros volumes. Rust ne la fait jamais à votre insu.

## Les types `Copy`

Les types simples stockés entièrement sur la pile (`i32`, `f64`, `bool`, `char`, et les tuples ou tableaux composés uniquement de ces types) sont **copiés** au lieu d'être déplacés. On dit qu'ils implémentent le trait `Copy`.

```rust
fn main() {
    let a = 42;
    let b = a;
    println!("a = {a}, b = {b}");

    let point = (3, 4);
    let autre = point;
    println!("{:?} {:?}", point, autre);
}
```

```text
a = 42, b = 42
(3, 4) (3, 4)
```

Copier un entier coûte aussi peu que copier un pointeur : il n'y a aucune raison de le déplacer.

## Possession et fonctions

Passer une valeur à une fonction suit exactement les mêmes règles qu'une affectation : une `String` est **déplacée** dans la fonction, un `i32` est copié.

```rust
fn afficher(texte: String) {
    println!("Reçu : {texte}");
} // texte sort de la portée : la String est libérée ici

fn doubler(n: i32) -> i32 {
    n * 2
}

fn main() {
    let message = String::from("Bonjour");
    afficher(message);
    // println!("{message}"); // erreur E0382 : message a été déplacé

    let n = 5;
    println!("{}", doubler(n));
    println!("n vaut toujours {n}");
}
```

```text
Reçu : Bonjour
10
n vaut toujours 5
```

Une fonction peut aussi **rendre** la possession en renvoyant la valeur :

```rust
fn ajouter_signature(mut texte: String) -> String {
    texte.push_str("\n-- L'équipe SMK");
    texte
}

fn main() {
    let lettre = String::from("Merci pour votre inscription.");
    let lettre = ajouter_signature(lettre);
    println!("{lettre}");
}
```

```text
Merci pour votre inscription.
-- L'équipe SMK
```

Donner puis récupérer la possession à chaque appel deviendrait vite pénible. La leçon suivante présente la solution : **emprunter** une valeur au lieu de la prendre.

## À retenir

- `String` vit sur le tas ; un littéral `"…"` est un `&str` figé dans le programme.
- Une valeur a un seul propriétaire ; elle est libérée quand il sort de sa portée.
- `let b = a;` **déplace** une `String` : `a` devient inutilisable (erreur E0382).
- `clone()` copie explicitement ; les types simples (`i32`, `bool`, `char`…) sont `Copy`.
- Passer une valeur à une fonction la déplace (ou la copie), comme une affectation.

## Exercices

### Exercice 1 — Prédisez

Ce programme compile-t-il ? Si oui, qu'affiche-t-il ?

```rust
fn main() {
    let x = 10;
    let y = x;
    let s = String::from("dix");
    let t = s.clone();
    println!("{x} {y} {s} {t}");
}
```

```text
10 10 dix dix
```

```solution-text
Oui. x est un i32 (type Copy) : let y = x; copie la valeur, x reste utilisable.
s est cloné : t possède sa propre copie, s reste valide. Le programme affiche « 10 10 dix dix ».
```

### Exercice 2 — Réparez

Ce code ne compile pas car `nom` est déplacé dans `saluer`. Corrigez-le en faisant renvoyer la `String` par la fonction.

```text
fn saluer(nom: String) {
    println!("Bonjour {nom}");
}

fn main() {
    let nom = String::from("Sofia");
    saluer(nom);
    println!("Au revoir {nom}");
}
```

```solution-rust
fn saluer(nom: String) -> String {
    println!("Bonjour {nom}");
    nom
}

fn main() {
    let nom = String::from("Sofia");
    let nom = saluer(nom);
    println!("Au revoir {nom}");
}
```

```text
Bonjour Sofia
Au revoir Sofia
```

Cette solution fonctionne, mais elle est lourde : la leçon suivante la remplacera par un emprunt `&String`.

### Exercice 3 — Ordre de libération

Avec le type `Ressource` de la leçon, dans quel ordre s'affichent les messages si `main` crée `A`, puis `B`, sans bloc interne ?

```solution-text
« Libération de B » puis « Libération de A ». À la fin d'une portée, les variables sont libérées dans
l'ordre INVERSE de leur déclaration : la dernière créée est la première libérée.
```
"""

M2_L2 = r"""
## Emprunter au lieu de prendre

Une **référence** permet d'utiliser une valeur **sans en prendre possession**. On la crée avec `&` ; on dit qu'on **emprunte** la valeur.

```rust
fn longueur(texte: &String) -> usize {
    texte.len()
}

fn main() {
    let nom = String::from("SMK Academy");
    let n = longueur(&nom);
    println!("« {nom} » contient {n} octets");
}
```

```text
« SMK Academy » contient 11 octets
```

- `&nom` crée une référence vers `nom` ;
- `texte: &String` indique que la fonction **emprunte** une `String` ;
- à la fin de la fonction, la référence disparaît, mais la `String` n'est pas libérée : son propriétaire reste `nom`.

Comme dans la vie, on rend ce qu'on emprunte, et on ne détruit pas ce qui ne nous appartient pas.

## Les références modifiables : `&mut`

Une référence simple est **en lecture seule**. Pour modifier la valeur empruntée, il faut une **référence mutable** `&mut`, et la variable d'origine doit elle-même être `mut` :

```rust
fn ajouter_point(texte: &mut String) {
    texte.push('.');
}

fn main() {
    let mut phrase = String::from("Rust est sûr");
    ajouter_point(&mut phrase);
    println!("{phrase}");
}
```

```text
Rust est sûr.
```

Le `&mut` est visible **à l'appel** : en lisant `ajouter_point(&mut phrase)`, vous savez immédiatement que `phrase` peut être modifiée.

Pour modifier une valeur simple via une référence, on la **déréférence** avec `*` :

```rust
fn incrementer(compteur: &mut i32) {
    *compteur += 1;
}

fn main() {
    let mut visites = 0;
    incrementer(&mut visites);
    incrementer(&mut visites);
    println!("{visites} visites");
}
```

```text
2 visites
```

Pour appeler une méthode (`texte.push('.')`), Rust déréférence automatiquement : pas besoin d'écrire `(*texte).push('.')`.

## La règle d'or de l'emprunt

À un instant donné, pour une même valeur, vous pouvez avoir **soit** :

- **autant de références `&` que vous voulez** (lecture partagée),
- **soit une seule référence `&mut`** (écriture exclusive),

mais **jamais les deux à la fois**. Et une référence ne doit jamais survivre à la valeur qu'elle désigne.

| Situation | Autorisé ? |
|---|---|
| Plusieurs `&` simultanées | oui |
| Une seule `&mut` | oui |
| Deux `&mut` simultanées | non (E0499) |
| Une `&` et une `&mut` simultanées | non (E0502) |

Cette règle rend impossibles, dès la compilation, toute une famille de bogues : lire une donnée pendant qu'un autre morceau de code la modifie.

### Deux références mutables

```rust
fn main() {
    let mut texte = String::from("Bonjour");
    let r1 = &mut texte;
    let r2 = &mut texte;
    r1.push_str(" !");
    r2.push_str(" ?");
}
```

```text
error[E0499]: cannot borrow `texte` as mutable more than once at a time
 --> src/main.rs:4:14
  |
3 |     let r1 = &mut texte;
  |              ---------- first mutable borrow occurs here
4 |     let r2 = &mut texte;
  |              ^^^^^^^^^^ second mutable borrow occurs here
5 |     r1.push_str(" !");
  |     -- first borrow later used here

error: aborting due to 1 previous error
```

### Lecture et écriture simultanées

Cet exemple montre pourquoi la règle n'est pas arbitraire :

```rust
fn main() {
    let mut notes = vec![12, 15, 9];
    let premiere = &notes[0];
    notes.push(18);
    println!("Première note : {premiere}");
}
```

```text
error[E0502]: cannot borrow `notes` as mutable because it is also borrowed as immutable
 --> src/main.rs:4:5
  |
3 |     let premiere = &notes[0];
  |                     ----- immutable borrow occurs here
4 |     notes.push(18);
  |     ^^^^^^^^^^^^^^ mutable borrow occurs here
5 |     println!("Première note : {premiere}");
  |                                -------- immutable borrow later used here

error: aborting due to 1 previous error
```

`vec![…]` crée un vecteur, une liste extensible (module 4). Ajouter un élément peut obliger le vecteur à **déménager** vers une zone mémoire plus grande : `premiere` pointerait alors vers l'ancienne zone, libérée. En C++, ce bogue compile et produit un comportement imprévisible ; en Rust, il ne compile pas.

## Un emprunt dure jusqu'à sa dernière utilisation

Le compilateur est plus fin qu'il n'y paraît : un emprunt se termine **après sa dernière utilisation**, pas forcément à la fin du bloc. Il suffit donc souvent de réordonner le code :

```rust
fn main() {
    let mut notes = vec![12, 15, 9];
    let premiere = &notes[0];
    println!("Première note : {premiere}");
    // premiere n'est plus utilisée : l'emprunt est terminé
    notes.push(18);
    println!("{:?}", notes);
}
```

```text
Première note : 12
[12, 15, 9, 18]
```

Autre solution quand on a seulement besoin de la **valeur** : la copier (`let premiere = notes[0];` copie un `i32`).

## Plusieurs lectures en même temps

Les références partagées, elles, peuvent coexister librement :

```rust
fn resume(nom: &String, ville: &String) -> String {
    format!("{nom} ({ville})")
}

fn main() {
    let nom = String::from("Karim");
    let ville = String::from("Nantes");
    let r1 = &nom;
    let r2 = &nom;
    println!("{r1} = {r2}");
    println!("{}", resume(&nom, &ville));
    println!("{nom} et {ville} sont toujours utilisables");
}
```

```text
Karim = Karim
Karim (Nantes)
Karim et Nantes sont toujours utilisables
```

`format!` fonctionne comme `println!` mais **renvoie** la `String` au lieu de l'afficher.

## Choisir le bon type de paramètre

| Le besoin de la fonction | Paramètre | Appel |
|---|---|---|
| lire la valeur | `&T` | `f(&x)` |
| modifier la valeur | `&mut T` | `f(&mut x)` |
| garder la valeur (la stocker, la transformer et la rendre) | `T` | `f(x)` (déplacement) |

> Réflexe : commencez par `&T`. Passez à `&mut T` si la fonction doit modifier, et à `T` seulement si elle doit conserver la valeur.

## À retenir

- `&x` emprunte en lecture ; `&mut x` emprunte en écriture (la variable doit être `mut`).
- Soit plusieurs `&`, soit une seule `&mut`, jamais les deux en même temps.
- Un emprunt se termine après sa dernière utilisation : réordonner le code suffit souvent.
- `*r` déréférence ; les méthodes déréférencent automatiquement.
- Paramètres : `&T` pour lire, `&mut T` pour modifier, `T` pour garder.

## Exercices

### Exercice 1 — Compter les voyelles

Écrivez `fn compter_voyelles(texte: &String) -> u32` qui compte les voyelles (a, e, i, o, u, y) et appelez-la sans perdre la possession de la `String`.

```solution-rust
fn compter_voyelles(texte: &String) -> u32 {
    let mut total = 0;
    for c in texte.chars() {
        if "aeiouy".contains(c) {
            total += 1;
        }
    }
    total
}

fn main() {
    let mot = String::from("programmation");
    println!("{} voyelles dans {mot}", compter_voyelles(&mot));
}
```

```text
5 voyelles dans programmation
```

### Exercice 2 — Modifier par référence

Écrivez `fn mettre_en_majuscules(texte: &mut String)` qui remplace le contenu par sa version en majuscules (indice : `*texte = texte.to_uppercase();`).

```solution-rust
fn mettre_en_majuscules(texte: &mut String) {
    *texte = texte.to_uppercase();
}

fn main() {
    let mut titre = String::from("rust pour débutants");
    mettre_en_majuscules(&mut titre);
    println!("{titre}");
}
```

```text
RUST POUR DÉBUTANTS
```

`to_uppercase()` crée une nouvelle `String` ; `*texte = …` remplace la valeur empruntée, et l'ancienne est libérée automatiquement.

### Exercice 3 — Diagnostiquer

Pourquoi ce code est-il refusé, et comment le corriger sans `clone` ?

```text
let mut liste = vec![1, 2, 3];
let dernier = &liste[2];
liste.push(4);
println!("{dernier}");
```

```solution-text
dernier est une référence partagée vers un élément de liste, encore utilisée après push, qui demande un
emprunt mutable : c'est l'erreur E0502. Corrections possibles : afficher dernier AVANT le push (l'emprunt
se termine alors), ou copier la valeur avec let dernier = liste[2]; (un i32 est Copy).
```
"""

M2_L3 = r"""
## Les tranches de texte : `&str`

Une **tranche** (*slice*) est une référence vers **une partie** d'une collection. Pour le texte, son type est `&str`.

```rust
fn main() {
    let phrase = String::from("Bonjour le monde");
    let debut = &phrase[0..7];
    let fin = &phrase[11..];
    println!("{debut} | {fin}");
}
```

```text
Bonjour | monde
```

- `&phrase[0..7]` : octets 0 à 6 ; `&phrase[11..]` : de l'octet 11 jusqu'à la fin ; `&phrase[..]` : tout.
- Une tranche ne copie rien : elle désigne un morceau de la `String` d'origine (un pointeur et une longueur).

Les **littéraux** `"…"` sont eux aussi des `&str` : des tranches vers un texte stocké dans le programme.

### Attention aux indices et à l'UTF-8

Les indices d'une tranche sont des **positions en octets**. Couper au milieu d'un caractère de plusieurs octets provoque un panic :

```rust
fn main() {
    let s = String::from("été");
    println!("{}", &s[0..1]);
}
```

```text
thread 'main' (4675) panicked at src/main.rs:3:22:
end byte index 1 is not a char boundary; it is inside 'é' (bytes 0..2 of string)
```

Le nombre entre parenthèses identifie le fil d'exécution et change à chaque lancement ; `src/main.rs:3:22` indique le fichier, la ligne et la colonne. Un **panic** arrête le programme proprement, avec un message, au lieu de lire de la mémoire au hasard.

Pour travailler caractère par caractère, utilisez `chars()` ou `char_indices()`, qui fournit la position en octets de chaque caractère : elle tombe toujours sur une frontière valide.

## Une fonction qui renvoie une tranche

```rust
fn premier_mot(texte: &str) -> &str {
    for (i, c) in texte.char_indices() {
        if c == ' ' {
            return &texte[..i];
        }
    }
    texte
}

fn main() {
    let phrase = String::from("Écrire du Rust");
    let mot = premier_mot(&phrase);
    println!("Premier mot : {mot}");
    println!("Premier mot : {}", premier_mot("Bonjour"));
}
```

```text
Premier mot : Écrire
Premier mot : Bonjour
```

La tranche renvoyée **emprunte** `phrase` : tant que `mot` est utilisé, impossible de modifier ou de libérer `phrase`. Le compilateur garantit que `mot` ne désignera jamais un texte disparu.

## Préférez `&str` à `&String` en paramètre

Remarquez qu'on a pu appeler `premier_mot(&phrase)` avec une `String` et `premier_mot("Bonjour")` avec un littéral. Rust convertit automatiquement `&String` en `&str` (on parle de *deref coercion*). Un paramètre `&str` accepte donc les deux, alors qu'un paramètre `&String` refuse les littéraux.

| Type | Possède le texte ? | Modifiable ? | Usage |
|---|---|---|---|
| `String` | oui (sur le tas) | oui si `mut` | stocker, construire un texte |
| `&str` | non (emprunt) | non | lire un texte, paramètre de fonction |

## Tranches de tableaux et de vecteurs : `&[T]`

Le même principe s'applique aux tableaux et vecteurs : `&[i32]` est une tranche d'entiers.

```rust
fn somme(valeurs: &[i32]) -> i32 {
    let mut total = 0;
    for v in valeurs {
        total += v;
    }
    total
}

fn main() {
    let tableau = [4, 8, 15, 16, 23, 42];
    let vecteur = vec![1, 2, 3];
    println!("{}", somme(&tableau));
    println!("{}", somme(&tableau[1..3]));
    println!("{}", somme(&vecteur));
}
```

```text
108
23
6
```

Une fonction qui prend `&[T]` accepte un tableau, un vecteur ou n'importe quelle partie de ceux-ci.

## Les références pendantes sont impossibles

Une **référence pendante** (*dangling reference*) désigne une mémoire déjà libérée. Rust les rejette à la compilation :

```rust
fn creer() -> &String {
    let s = String::from("temporaire");
    &s
}

fn main() {
    let r = creer();
    println!("{r}");
}
```

```text
error[E0106]: missing lifetime specifier
 --> src/main.rs:1:15
  |
1 | fn creer() -> &String {
  |               ^ expected named lifetime parameter
  |
  = help: this function's return type contains a borrowed value, but there is no value for it to be borrowed from
...
help: instead, you are more likely to want to return an owned value
  |
1 - fn creer() -> &String {
1 + fn creer() -> String {
  |

error: aborting due to 1 previous error
```

`s` est libérée à la fin de `creer` : renvoyer `&s` reviendrait à renvoyer l'adresse d'un texte détruit. La correction proposée est la bonne : renvoyer la `String` elle-même (`fn creer() -> String`), ce qui **transfère la possession** à l'appelant.

## Les durées de vie (*lifetimes*)

Une **durée de vie** est la portion du programme pendant laquelle une référence est valide. Le plus souvent, le compilateur la déduit seul. Mais quand une fonction reçoit **plusieurs** références et en renvoie une, il doit savoir de laquelle dépend le résultat :

```rust
fn plus_long<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

fn main() {
    let premier = String::from("possession");
    let resultat;
    {
        let second = String::from("emprunt");
        resultat = plus_long(&premier, &second);
        println!("Le plus long : {resultat}");
    }
}
```

```text
Le plus long : possession
```

- `<'a>` déclare un **paramètre de durée de vie** nommé `'a` (l'apostrophe est la syntaxe des durées de vie) ;
- la signature dit : « le résultat est valide tant que **les deux** arguments le sont ».

Les annotations ne **changent pas** la durée de vie des valeurs : elles **décrivent** une relation que le compilateur vérifie. Si vous utilisiez `resultat` après la fin du bloc interne, alors que `second` est libérée, le compilateur refuserait le programme (erreur E0597, *`second` does not live long enough*).

### Quand faut-il les écrire ?

Rarement. Des règles d'**élision** permettent de les omettre dans les cas courants : par exemple, si une fonction ne reçoit qu'une seule référence, le résultat est supposé emprunter celle-ci (c'est le cas de `premier_mot`). Vous croiserez aussi `'static`, la durée de vie de tout le programme : c'est celle des littéraux, d'où le type `&'static str` vu au module 1.

> Si le compilateur réclame une durée de vie et que vous hésitez, demandez-vous d'abord si la fonction ne devrait pas plutôt **renvoyer une valeur possédée** (`String`, `Vec`). C'est souvent la solution la plus simple.

## À retenir

- `&s[a..b]` est une tranche : une vue sur une partie d'un texte, sans copie ; les indices sont en **octets**.
- En paramètre, préférez `&str` à `&String` et `&[T]` à `&Vec<T>` : ils acceptent plus de choses.
- Une référence ne peut pas survivre à sa valeur : les références pendantes ne compilent pas.
- `'a` relie la durée de vie d'un résultat à celle des arguments ; souvent implicite (élision).
- En cas de doute, renvoyez une valeur possédée.

## Exercices

### Exercice 1 — Extension de fichier

Écrivez `fn extension(nom: &str) -> &str` qui renvoie ce qui suit le **dernier** point (`rapport.final.pdf` → `pdf`), ou une chaîne vide s'il n'y a pas de point. Indice : `nom.rfind('.')` renvoie `Some(position)` ou `None` ; utilisez `match` (vu en détail au module 3) ou `if let`.

```solution-rust
fn extension(nom: &str) -> &str {
    match nom.rfind('.') {
        Some(position) => &nom[position + 1..],
        None => "",
    }
}

fn main() {
    println!("[{}]", extension("rapport.final.pdf"));
    println!("[{}]", extension("photo.jpg"));
    println!("[{}]", extension("LISEZMOI"));
}
```

```text
[pdf]
[jpg]
[]
```

### Exercice 2 — Maximum d'une tranche

Écrivez `fn maximum(valeurs: &[i32]) -> i32` (on suppose la tranche non vide) et testez-la sur un tableau et sur une partie de ce tableau.

```solution-rust
fn maximum(valeurs: &[i32]) -> i32 {
    let mut max = valeurs[0];
    for &v in valeurs {
        if v > max {
            max = v;
        }
    }
    max
}

fn main() {
    let mesures = [3, 17, 8, 21, 5];
    println!("{}", maximum(&mesures));
    println!("{}", maximum(&mesures[..3]));
}
```

```text
21
17
```

`for &v in valeurs` déstructure chaque référence `&i32` pour obtenir directement l'entier.

### Exercice 3 — Corrigez la signature

Pourquoi `fn initiales(prenom: &str, nom: &str) -> &str` ne compile-t-elle pas sans durée de vie, et quelle signature proposez-vous si la fonction construit le texte `"A. R."` ?

```solution-text
Avec deux références en entrée, le compilateur ne sait pas de laquelle le résultat dépend : il réclame une
durée de vie. Mais ici la fonction CONSTRUIT un nouveau texte (avec format!) : il n'emprunte ni prenom ni
nom. Il faut donc renvoyer une valeur possédée : fn initiales(prenom: &str, nom: &str) -> String.
```
"""

QUIZ_M1 = [
    ("single", "Quelle commande crée un nouveau projet Rust nommé outil ?", None,
     ["rustc new outil", "cargo new outil", "cargo init --name outil --run", "rustup new outil"], [1],
     "cargo new crée le dossier du projet avec Cargo.toml et src/main.rs. rustc compile un fichier, rustup gère les installations."),
    ("single", "Pourquoi écrit-on println! avec un point d'exclamation ?", None,
     ["Pour afficher en gras", "Parce que println! est une macro", "Pour forcer le retour à la ligne", "Pour afficher sur la sortie d'erreur"], [1],
     "Le ! signale l'appel d'une macro : du code généré à la compilation, ce qui permet par exemple de vérifier les {} du format."),
    ("single", "Que se passe-t-il à la compilation de ce code ?", "let x = 5;\nx = 6;",
     ["x vaut 6", "Erreur : on ne peut pas réaffecter une variable immuable", "Avertissement seulement", "x vaut 5 et l'affectation est ignorée"], [1],
     "Les variables sont immuables par défaut ; il faut let mut x pour pouvoir réaffecter (erreur E0384)."),
    ("single", "Que vaut 7 / 2 lorsque les deux opérandes sont des i32 ?", None,
     ["3.5", "3", "4", "Une erreur de compilation"], [1],
     "Entre deux entiers, / est une division entière : le résultat est tronqué à 3."),
    ("single", "Quelle valeur renvoie cette fonction ?", "fn f() -> i32 {\n    let a = 4;\n    a * 10\n}",
     ["()", "4", "40", "Rien : il manque return"], [2],
     "La dernière expression sans point-virgule est la valeur du bloc : a * 10, soit 40. return n'est pas nécessaire."),
    ("multiple", "Quelles affirmations sur les types de Rust sont exactes ?", None,
     ["i32 est le type entier par défaut", "Rust convertit automatiquement un i32 en f64 si nécessaire", "usize sert notamment aux indices et aux tailles", "Un char occupe 4 octets"], [0, 2, 3],
     "Rust ne fait aucune conversion numérique implicite : il faut écrire as f64. Les trois autres affirmations sont exactes."),
    ("single", "Qu'affiche ce code ?", "for i in 1..4 {\n    print!(\"{i}\");\n}",
     ["1234", "123", "0123", "234"], [1],
     "L'intervalle 1..4 exclut la borne de fin : i prend les valeurs 1, 2 et 3. Pour inclure 4, on écrit 1..=4."),
    ("single", "Que vaut resultat ?", "let mut n = 0;\nlet resultat = loop {\n    n += 3;\n    if n > 10 { break n * 2; }\n};",
     ["10", "12", "24", "22"], [2],
     "n prend les valeurs 3, 6, 9, 12 ; à 12 la condition n > 10 est vraie et break renvoie 12 * 2 = 24."),
    ("true_false", "En Rust, on peut écrire if 1 { … } car 1 est considéré comme vrai.", None,
     ["Vrai", "Faux"], [1],
     "La condition d'un if doit être de type bool : Rust ne convertit pas les nombres en booléens. Il faut écrire par exemple if n != 0."),
    ("single", "Quelle commande vérifie le plus rapidement que le code compile, sans produire d'exécutable ?", None,
     ["cargo run", "cargo build --release", "cargo check", "cargo fmt"], [2],
     "cargo check effectue l'analyse complète (types, emprunts) sans générer de code : c'est la plus rapide."),
]

QUIZ_M2 = [
    ("single", "Qu'arrive-t-il à s1 après let s2 = s1; si s1 est une String ?", None,
     ["s1 et s2 partagent le même texte", "s1 est copiée dans s2", "La possession est déplacée vers s2 : s1 n'est plus utilisable", "s1 est vidée mais reste utilisable"], [2],
     "Une String n'est pas Copy : l'affectation déplace la possession. Utiliser s1 ensuite provoque l'erreur E0382."),
    ("single", "Pourquoi let b = a; ne rend-il pas a inutilisable quand a est un i32 ?", None,
     ["Parce que i32 implémente Copy : la valeur est copiée", "Parce que a est une référence", "Parce que le compilateur ignore les entiers", "Parce que a est déclarée avec mut"], [0],
     "Les types simples stockés sur la pile (entiers, flottants, bool, char…) implémentent Copy : l'affectation copie la valeur au lieu de la déplacer."),
    ("single", "Quand une String est-elle libérée ?", None,
     ["Quand le ramasse-miettes passe", "Quand on appelle free()", "Quand son propriétaire sort de sa portée", "À la fin du programme uniquement"], [2],
     "Rust n'a pas de ramasse-miettes : la valeur est libérée automatiquement quand son propriétaire sort de la portée (le bloc où il a été déclaré)."),
    ("multiple", "Pour une même valeur, quelles combinaisons d'emprunts simultanés sont autorisées ?", None,
     ["Trois références &", "Une seule référence &mut", "Deux références &mut", "Une référence & et une référence &mut"], [0, 1],
     "Règle d'or : soit autant de références partagées que voulu, soit une seule référence mutable, jamais les deux en même temps."),
    ("single", "Quelle signature permet à une fonction de modifier une String sans en prendre possession ?", None,
     ["fn f(s: String)", "fn f(s: &String)", "fn f(s: &mut String)", "fn f(mut s: String)"], [2],
     "&mut String est un emprunt mutable. &String n'autorise que la lecture ; String (avec ou sans mut) prend possession."),
    ("single", "Pourquoi ce code est-il refusé ?", "let mut v = vec![1, 2, 3];\nlet premier = &v[0];\nv.push(4);\nprintln!(\"{premier}\");",
     ["vec! ne fonctionne qu'avec des chaînes", "push peut déplacer les données : premier deviendrait une référence invalide", "Il manque mut devant premier", "On ne peut pas afficher un entier emprunté"], [1],
     "premier emprunte v en lecture et est utilisée après push, qui emprunte v en écriture (E0502). push pouvant réallouer le vecteur, la référence pourrait désigner une mémoire libérée."),
    ("single", "Quel type de paramètre accepte à la fois une String empruntée et un littéral \"texte\" ?", None,
     ["String", "&String", "&str", "&mut String"], [2],
     "&str accepte les littéraux, et une &String est convertie automatiquement en &str. &String refuse les littéraux."),
    ("single", "Que contient la tranche &s[0..3] si s vaut \"Bonjour\" ?", None,
     ["\"Bon\"", "\"Bonj\"", "\"onj\"", "\"Bo\""], [0],
     "L'intervalle 0..3 couvre les octets 0, 1 et 2 (fin exclue) : \"Bon\". Ici chaque lettre occupe un octet."),
    ("true_false", "Une fonction peut renvoyer une référence vers une variable locale créée dans son corps.", None,
     ["Vrai", "Faux"], [1],
     "La variable locale est libérée à la fin de la fonction : la référence serait pendante. Le compilateur refuse ; on renvoie plutôt la valeur possédée."),
    ("single", "Que signifie la signature fn plus_long<'a>(a: &'a str, b: &'a str) -> &'a str ?", None,
     ["Le résultat est copié", "Le résultat reste valide tant que les deux arguments le sont", "Les arguments vivent jusqu'à la fin du programme", "La fonction prend possession des deux textes"], [1],
     "La durée de vie 'a relie le résultat aux deux arguments : il ne peut pas être utilisé au-delà de la durée de vie du plus court des deux."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas avec Rust et Cargo",
        "description": "Installer Rust, créer un projet Cargo, utiliser variables, types, fonctions et boucles.",
        "status": "published",
        "lessons": [
            ("decouvrir-rust-cargo", "Découvrir Rust et Cargo",
             "Le rôle de Rust, rustup, cargo new, cargo run et println!.", M1_L1, 35),
            ("variables-types", "Variables et types",
             "let, mut, masquage, constantes, types scalaires, tuples et tableaux.", M1_L2, 40),
            ("fonctions-controle", "Fonctions et contrôle du flux",
             "Fonctions, expressions, if, loop, while, for et intervalles.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Premiers pas avec Rust et Cargo", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Possession et emprunt",
        "description": "Comprendre la possession, le déplacement, les références, les tranches et les durées de vie.",
        "status": "published",
        "lessons": [
            ("possession", "La possession",
             "Pile et tas, String, déplacement, clone, Copy et libération automatique.", M2_L1, 45),
            ("references-emprunt", "Références et emprunt",
             "&, &mut, la règle d'or de l'emprunt et les erreurs du compilateur.", M2_L2, 45),
            ("tranches-durees-de-vie", "Tranches et durées de vie",
             "&str, &[T], références pendantes et annotations 'a.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Possession et emprunt", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Structures, enums et filtrage",
        "description": "Modéliser des données avec struct et enum, filtrer avec match, utiliser Option et Result.",
        "status": "published",
        "lessons": [
            ("structures", "Les structures",
             "struct, méthodes, fonctions associées et derive(Debug).", _m35.M3_L1, 40),
            ("enums-match", "Enums et match",
             "Variantes avec données, filtrage exhaustif, if let.", _m35.M3_L2, 40),
            ("option-result", "Option et Result",
             "Représenter l'absence de valeur et l'échec sans null ni exception.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Structures, enums et filtrage", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Collections, traits et génériques",
        "description": "Vec, String, HashMap, itérateurs et closures, puis traits et types génériques.",
        "status": "published",
        "lessons": [
            ("collections", "Les collections",
             "Vec, String et HashMap : créer, modifier, parcourir.", _m35.M4_L1, 40),
            ("iterateurs-closures", "Itérateurs et closures",
             "map, filter, sum, collect et fonctions anonymes.", _m35.M4_L2, 40),
            ("traits-generiques", "Traits et génériques",
             "Définir un comportement commun, Display, fonctions génériques et contraintes.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Collections, traits et génériques", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Erreurs, tests et mini-projet",
        "description": "Gérer les erreurs avec ? et des types d'erreur, organiser et tester le code, construire un outil en ligne de commande.",
        "status": "published",
        "lessons": [
            ("gestion-erreurs", "La gestion des erreurs",
             "panic!, l'opérateur ?, types d'erreur personnalisés et Box<dyn Error>.", _m35.M5_L1, 45),
            ("modules-tests", "Modules et tests",
             "Organiser le code avec mod et pub, écrire des tests avec cargo test.", _m35.M5_L2, 40),
            ("mini-projet-cli", "Mini-projet : un outil en ligne de commande",
             "Un outil complet : arguments, fichiers, structures, erreurs et tests.", _m35.M5_L3, 60),
        ],
        "quiz": ("Quiz — Erreurs, tests et mini-projet", _m35.QUIZ_M5),
    },
]
