"""Modules 3 à 5 de « Rust pour débutants » (importé par content/rust_debutant.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Structures, enums et filtrage
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi des structures ?

Un tuple `("Amina", 22, true)` regroupe des valeurs, mais rien n'indique ce que représente chaque position. Une **structure** (*struct*) regroupe des données en **nommant** chaque champ : c'est la brique de base pour modéliser votre domaine (un étudiant, un produit, une commande).

```rust
struct Etudiant {
    nom: String,
    age: u32,
    actif: bool,
}

fn main() {
    let mut e = Etudiant {
        nom: String::from("Amina"),
        age: 22,
        actif: true,
    };
    println!("{} a {} ans", e.nom, e.age);
    e.age += 1;
    println!("{} a maintenant {} ans (actif : {})", e.nom, e.age, e.actif);
}
```

```text
Amina a 22 ans
Amina a maintenant 23 ans (actif : true)
```

- On crée une instance en donnant une valeur à **chaque** champ, dans l'ordre que l'on veut.
- On lit un champ avec un point : `e.nom`.
- Pour **modifier** un champ, l'instance entière doit être déclarée `mut` : Rust ne permet pas de rendre mutable un seul champ.
- Par convention, les noms de types s'écrivent en **PascalCase** (`Etudiant`), les champs en snake_case.

> Les champs de type `String` (et non `&str`) font que la structure **possède** ses données : elle les libère elle-même quand elle disparaît. Pour stocker des références dans une structure, il faut des durées de vie ; nous les évitons dans cette formation.

## Écritures abrégées

Quand une variable porte le même nom que le champ, on peut abréger. La syntaxe `..autre` complète une nouvelle instance avec les champs d'une instance existante :

```rust
#[derive(Debug)]
struct Config {
    nom: String,
    largeur: u32,
    hauteur: u32,
    plein_ecran: bool,
}

fn creer(nom: String) -> Config {
    Config { nom, largeur: 800, hauteur: 600, plein_ecran: false }
}

fn main() {
    let base = creer(String::from("fenetre"));
    let large = Config { largeur: 1920, hauteur: 1080, ..base };
    println!("{:?}", large);
}
```

```text
Config { nom: "fenetre", largeur: 1920, hauteur: 1080, plein_ecran: false }
```

Attention : `..base` **déplace** les champs non copiables (ici `nom`, une `String`) hors de `base`, qui n'est plus utilisable en entier ensuite.

## Afficher une structure avec `#[derive(Debug)]`

Le `#[derive(Debug)]` placé au-dessus de la structure demande au compilateur de **générer automatiquement** le code d'affichage de débogage (`{:?}`). Une **annotation** `#[derive(...)]` accepte plusieurs traits, par exemple `Debug`, `Clone` (copie explicite avec `.clone()`) et `PartialEq` (comparaison avec `==`). Les traits sont détaillés au module 4.

```rust
#[derive(Debug)]
struct Point {
    x: i32,
    y: i32,
}

fn main() {
    let p = Point { x: 1, y: 2 };
    println!("{:?}", p);
    println!("{:#?}", p);
}
```

```text
Point { x: 1, y: 2 }
Point {
    x: 1,
    y: 2,
}
```

`{:#?}` est la version « jolie », sur plusieurs lignes : pratique pour les structures imbriquées.

## Structures-tuples et structures unité

Deux variantes existent. Une **structure-tuple** a des champs sans nom ; elle sert à créer un type distinct, ce qui évite de confondre, par exemple, des mètres et des secondes :

```rust
struct Metres(f64);
struct Couleur(u8, u8, u8);

fn main() {
    let d = Metres(12.5);
    let rouge = Couleur(255, 0, 0);
    println!("{} m, rgb({}, {}, {})", d.0, rouge.0, rouge.1, rouge.2);
}
```

```text
12.5 m, rgb(255, 0, 0)
```

Une **structure unité** (`struct Marqueur;`) n'a aucun champ ; elle ne sert qu'à porter des traits (module 4).

## Ajouter des méthodes avec `impl`

Un bloc **`impl`** (implémentation) associe des fonctions à un type. Une **méthode** reçoit `self` comme premier paramètre :

| Premier paramètre | Signification | Usage typique |
|---|---|---|
| `&self` | emprunte l'instance en lecture | calculer, consulter |
| `&mut self` | emprunte l'instance en écriture | modifier un champ |
| `self` | prend possession de l'instance | transformer en autre chose, « consommer » |

Une fonction **sans** `self` est une **fonction associée**, appelée avec `::` (comme `String::from`). Par convention, le constructeur s'appelle `new`. `Self` désigne le type en cours d'implémentation.

```rust
#[derive(Debug, Clone, PartialEq)]
struct Rectangle {
    largeur: f64,
    hauteur: f64,
}

impl Rectangle {
    fn new(largeur: f64, hauteur: f64) -> Rectangle {
        Rectangle { largeur, hauteur }
    }

    fn carre(cote: f64) -> Self {
        Self { largeur: cote, hauteur: cote }
    }

    fn aire(&self) -> f64 {
        self.largeur * self.hauteur
    }

    fn perimetre(&self) -> f64 {
        2.0 * (self.largeur + self.hauteur)
    }

    fn agrandir(&mut self, facteur: f64) {
        self.largeur *= facteur;
        self.hauteur *= facteur;
    }

    fn peut_contenir(&self, autre: &Rectangle) -> bool {
        self.largeur >= autre.largeur && self.hauteur >= autre.hauteur
    }
}

fn main() {
    let mut r = Rectangle::new(3.0, 4.0);
    println!("aire = {}, périmètre = {}", r.aire(), r.perimetre());
    r.agrandir(2.0);
    println!("{:?}", r);
    let c = Rectangle::carre(5.0);
    println!("{}", r.peut_contenir(&c));
    println!("{}", c == Rectangle::new(5.0, 5.0));
}
```

```text
aire = 12, périmètre = 14
Rectangle { largeur: 6.0, hauteur: 8.0 }
true
true
```

Remarquez l'appel `r.aire()` : Rust ajoute tout seul le `&` nécessaire (`Rectangle::aire(&r)`). Une méthode `&mut self` exige une instance `mut`, et `peut_contenir(&c)` emprunte `c` en lecture seule.

## Une méthode qui consomme `self`

Quand une méthode prend `self` par valeur, l'instance est **déplacée** dans l'appel : elle n'est plus utilisable ensuite. C'est exactement ce qu'on veut pour un objet à usage unique.

```rust
struct Ticket {
    code: String,
}

impl Ticket {
    fn utiliser(self) -> String {
        format!("Ticket {} utilisé", self.code)
    }
}

fn main() {
    let t = Ticket { code: String::from("A12") };
    println!("{}", t.utiliser());
    // t.utiliser(); // erreur : t a été déplacé par le premier appel
}
```

```text
Ticket A12 utilisé
```

## Organiser ses `impl`

Rien n'oblige à écrire un seul bloc `impl` : on peut en écrire plusieurs pour un même type. Placez dans le premier le constructeur et les méthodes principales, et regroupez le reste par thème. Pensez aussi à garder vos structures **petites** : un type qui représente une seule idée est plus facile à tester et à faire évoluer.

## À retenir

- `struct Nom { champ: Type, … }` regroupe des données nommées ; l'instance entière doit être `mut` pour modifier un champ.
- `#[derive(Debug)]` génère l'affichage `{:?}` ; `{:#?}` l'affiche sur plusieurs lignes.
- `impl Nom { … }` ajoute des méthodes (`&self`, `&mut self`, `self`) et des fonctions associées (`Nom::new`).
- `Self` désigne le type courant ; `..autre` reprend les champs restants (et peut déplacer des données).
- Une méthode qui prend `self` consomme l'instance.

## Exercices

### Exercice 1 — Compte bancaire

Créez une structure `Compte` (`titulaire: String`, `solde: f64`) avec un constructeur `new(titulaire: &str)` (solde à 0), une méthode `deposer(&mut self, montant: f64)` et une méthode `retirer(&mut self, montant: f64) -> bool` qui refuse de retirer plus que le solde. Testez-la.

```solution-rust
struct Compte {
    titulaire: String,
    solde: f64,
}

impl Compte {
    fn new(titulaire: &str) -> Self {
        Self { titulaire: titulaire.to_string(), solde: 0.0 }
    }

    fn deposer(&mut self, montant: f64) {
        self.solde += montant;
    }

    fn retirer(&mut self, montant: f64) -> bool {
        if montant <= self.solde {
            self.solde -= montant;
            true
        } else {
            false
        }
    }
}

fn main() {
    let mut c = Compte::new("Sofia");
    c.deposer(100.0);
    println!("{}", c.retirer(30.0));
    println!("{}", c.retirer(100.0));
    println!("{} : {:.2} €", c.titulaire, c.solde);
}
```

```text
true
false
Sofia : 70.00 €
```

### Exercice 2 — Distance entre deux points

Ajoutez à une structure `Point { x: f64, y: f64 }` une méthode `distance(&self, autre: &Point) -> f64` (théorème de Pythagore, avec `f64::sqrt`). Quelle distance sépare `(0, 0)` de `(3, 4)` ?

```solution-rust
struct Point {
    x: f64,
    y: f64,
}

impl Point {
    fn distance(&self, autre: &Point) -> f64 {
        let dx = self.x - autre.x;
        let dy = self.y - autre.y;
        (dx * dx + dy * dy).sqrt()
    }
}

fn main() {
    let origine = Point { x: 0.0, y: 0.0 };
    let p = Point { x: 3.0, y: 4.0 };
    println!("{}", origine.distance(&p));
}
```

```text
5
```

### Exercice 3 — Pourquoi cette erreur ?

Une méthode `fn agrandir(&self, facteur: f64) { self.largeur *= facteur; }` ne compile pas. Pourquoi, et que faut-il changer ?

```solution-text
&self est un emprunt en LECTURE seule : on ne peut pas modifier un champ à travers lui. Il faut écrire
&mut self, et l'appelant doit alors posséder une instance déclarée avec mut (let mut r = …).
```
"""

M3_L2 = r"""
## Une valeur parmi plusieurs possibilités : `enum`

Une **énumération** (*enum*) définit un type dont les valeurs sont **l'une des variantes** listées. Là où une structure dit « ceci **et** cela », une enum dit « ceci **ou** cela ».

```rust
#[derive(Debug)]
enum Direction {
    Nord,
    Est,
    Sud,
    Ouest,
}

fn main() {
    let d = Direction::Est;
    println!("{:?}", d);
    let toutes = [Direction::Nord, Direction::Est, Direction::Sud, Direction::Ouest];
    println!("{}", toutes.len());
}
```

```text
Est
4
```

On accède à une variante avec `::`. Une valeur de type `Direction` ne peut être **rien d'autre** que l'une de ces quatre variantes : impossible d'avoir une direction invalide, contrairement à un simple entier ou à un texte.

## Des variantes qui portent des données

La grande force des enums de Rust : chaque variante peut **contenir des données**, de types différents.

```rust
#[derive(Debug)]
enum Forme {
    Cercle(f64),
    Rectangle { largeur: f64, hauteur: f64 },
    Point,
}

impl Forme {
    fn aire(&self) -> f64 {
        match self {
            Forme::Cercle(r) => 3.14159 * r * r,
            Forme::Rectangle { largeur, hauteur } => largeur * hauteur,
            Forme::Point => 0.0,
        }
    }
}

fn main() {
    let formes = vec![
        Forme::Cercle(2.0),
        Forme::Rectangle { largeur: 3.0, hauteur: 4.5 },
        Forme::Point,
    ];
    for f in &formes {
        println!("{:?} -> aire {:.2}", f, f.aire());
    }
}
```

```text
Cercle(2.0) -> aire 12.57
Rectangle { largeur: 3.0, hauteur: 4.5 } -> aire 13.50
Point -> aire 0.00
```

Les variantes peuvent être de trois formes : sans donnée (`Point`), avec des données positionnelles (`Cercle(f64)`) ou avec des champs nommés (`Rectangle { … }`). Et comme pour les structures, on ajoute des méthodes avec `impl`.

## Le filtrage par motif : `match`

`match` compare une valeur à une série de **motifs** (*patterns*) et exécute la branche du premier qui correspond. Dans la branche, les données de la variante sont **extraites** dans des variables (`r`, `largeur`, `hauteur` ci-dessus).

Surtout, `match` doit être **exhaustif** : chaque cas possible doit être traité. Oubliez une variante, et le programme ne compile pas :

```rust
enum Feu {
    Vert,
    Orange,
    Rouge,
}

fn action(feu: Feu) -> &'static str {
    match feu {
        Feu::Vert => "Passez",
        Feu::Rouge => "Arrêtez-vous",
    }
}

fn main() {
    println!("{}", action(Feu::Orange));
}
```

```text
error[E0004]: non-exhaustive patterns: `Feu::Orange` not covered
  --> src/main.rs:8:11
   |
 8 |     match feu {
   |           ^^^ pattern `Feu::Orange` not covered
   |
note: `Feu` defined here
  --> src/main.rs:1:6
   |
 1 | enum Feu {
   |      ^^^
 2 |     Vert,
 3 |     Orange,
   |     ------ not covered
   = note: the matched value is of type `Feu`

error: aborting due to 1 previous error
```

C'est l'un des plus grands confort de Rust : si vous **ajoutez une variante** à une enum plus tard, le compilateur vous indique **tous les `match`** à mettre à jour. Aucun cas oublié, aucun bogue silencieux.

## Plus de motifs

Un `match` sait bien d'autres choses : intervalles (`1..=11`), alternatives (`|`), **gardes** (`if` après le motif) et le motif **joker** `_` qui accepte tout le reste.

```rust
fn categorie(age: u32) -> &'static str {
    match age {
        0 => "nouveau-né",
        1..=11 => "enfant",
        12..=17 => "adolescent",
        18 | 19 => "jeune adulte",
        n if n >= 65 => "senior",
        _ => "adulte",
    }
}

fn main() {
    for a in [0, 8, 15, 19, 40, 70] {
        println!("{a} : {}", categorie(a));
    }
}
```

```text
0 : nouveau-né
8 : enfant
15 : adolescent
19 : jeune adulte
40 : adulte
70 : senior
```

Les branches sont testées **dans l'ordre** : placez les cas particuliers avant les cas généraux. `match` est aussi une **expression** : il produit une valeur, ici renvoyée par la fonction. On peut filtrer plusieurs valeurs à la fois avec un tuple :

```rust
fn main() {
    let (a, b) = (3, 0);
    match (a, b) {
        (0, 0) => println!("origine"),
        (x, 0) => println!("sur l'axe horizontal, x = {x}"),
        (0, y) => println!("sur l'axe vertical, y = {y}"),
        _ => println!("ailleurs"),
    }
}
```

```text
sur l'axe horizontal, x = 3
```

## Des méthodes sur les enums

Une enum modélise très bien un **automate** : un état et les transitions possibles.

```rust
#[derive(Debug, Clone, Copy, PartialEq)]
enum Feu {
    Vert,
    Orange,
    Rouge,
}

impl Feu {
    fn suivant(self) -> Feu {
        match self {
            Feu::Vert => Feu::Orange,
            Feu::Orange => Feu::Rouge,
            Feu::Rouge => Feu::Vert,
        }
    }

    fn duree(self) -> u32 {
        match self {
            Feu::Vert => 30,
            Feu::Orange => 5,
            Feu::Rouge => 25,
        }
    }
}

fn main() {
    let mut feu = Feu::Rouge;
    for _ in 0..4 {
        println!("{:?} ({} s)", feu, feu.duree());
        feu = feu.suivant();
    }
}
```

```text
Rouge (25 s)
Vert (30 s)
Orange (5 s)
Rouge (25 s)
```

Grâce à `#[derive(Clone, Copy)]`, `Feu` est copié au lieu d'être déplacé : on peut appeler `feu.duree()` puis `feu.suivant()` sans souci.

## `if let` et `matches!` : quand un seul cas vous intéresse

Écrire un `match` complet pour ne traiter **qu'une** variante est lourd. `if let` est la forme abrégée ; `matches!` renvoie simplement un booléen.

```rust
enum Message {
    Texte(String),
    Quitter,
    Deplacer { x: i32, y: i32 },
}

fn main() {
    let m = Message::Texte(String::from("salut"));
    if let Message::Texte(contenu) = &m {
        println!("texte : {contenu}");
    }

    let q = Message::Quitter;
    println!("{}", matches!(q, Message::Quitter));

    let d = Message::Deplacer { x: 2, y: -1 };
    if let Message::Deplacer { x, y } = d {
        println!("{x},{y}");
    } else {
        println!("autre message");
    }
}
```

```text
texte : salut
true
2,-1
```

> Préférez `match` dès que plusieurs variantes demandent un traitement : l'exhaustivité vous protège. Réservez `if let` aux cas où « tout le reste » doit être ignoré.

## À retenir

- Une `enum` est un type à **variantes** ; chaque variante peut porter des données (positionnelles ou nommées).
- `match` filtre par motifs et doit être **exhaustif** : le compilateur refuse un cas oublié (E0004).
- Motifs possibles : valeurs, intervalles `1..=5`, alternatives `a | b`, gardes `if`, joker `_`.
- Les enums peuvent avoir des méthodes (`impl`) ; elles modélisent bien des états et des commandes.
- `if let` et `matches!` simplifient les cas où une seule variante compte.

## Exercices

### Exercice 1 — Calculatrice d'opérations

Définissez `enum Operation { Ajouter(i32), Soustraire(i32), Doubler }`, une fonction `appliquer(valeur: i32, op: &Operation) -> i32` et appliquez la liste `Ajouter(5)`, `Doubler`, `Soustraire(3)` à la valeur 10.

```solution-rust
enum Operation {
    Ajouter(i32),
    Soustraire(i32),
    Doubler,
}

fn appliquer(valeur: i32, op: &Operation) -> i32 {
    match op {
        Operation::Ajouter(n) => valeur + n,
        Operation::Soustraire(n) => valeur - n,
        Operation::Doubler => valeur * 2,
    }
}

fn main() {
    let operations = [Operation::Ajouter(5), Operation::Doubler, Operation::Soustraire(3)];
    let mut v = 10;
    for op in &operations {
        v = appliquer(v, op);
    }
    println!("{v}");
}
```

```text
27
```

### Exercice 2 — Jours ouvrés

Avec une enum `Jour` (Lundi, Mardi, Samedi, Dimanche), écrivez une fonction renvoyant `"Week-end"` ou `"Travail"` à l'aide d'un `match` avec une alternative `|` et le joker `_`.

```solution-rust
enum Jour {
    Lundi,
    Mardi,
    Samedi,
    Dimanche,
}

fn type_de_jour(j: &Jour) -> &'static str {
    match j {
        Jour::Samedi | Jour::Dimanche => "Week-end",
        _ => "Travail",
    }
}

fn main() {
    println!("{}", type_de_jour(&Jour::Mardi));
    println!("{}", type_de_jour(&Jour::Dimanche));
    println!("{}", type_de_jour(&Jour::Lundi));
}
```

```text
Travail
Week-end
Travail
```

### Exercice 3 — Intérêt de l'exhaustivité

Vous ajoutez la variante `Mercredi` à une enum utilisée dans vingt `match` sans joker. Que se passe-t-il à la compilation, et pourquoi est-ce un avantage ?

```solution-text
Le compilateur signale chaque match qui ne traite pas Mercredi (erreur E0004). On est ainsi guidé vers
tous les endroits à mettre à jour : aucun cas ne peut être oublié silencieusement. Avec un joker _, en
revanche, le nouveau cas serait absorbé sans avertissement : à utiliser avec discernement.
```
"""

M3_L3 = r"""
## Rust n'a pas de `null`

Dans beaucoup de langages, une variable peut valoir `null` (ou `None`, `undefined`), et l'oublier provoque des plantages célèbres. Rust supprime ce piège : **une valeur est toujours présente**. Quand l'absence est possible, elle est exprimée **dans le type**, avec deux enums de la bibliothèque standard, importées automatiquement :

```rust
enum Option<T> {
    Some(T),
    None,
}

enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

`T` et `E` sont des **types génériques** (module 4) : `Option<i32>` est « soit un `i32`, soit rien » ; `Result<i32, String>` est « soit un `i32` réussi, soit une erreur de type `String` ».

## `Option` : une valeur qui peut manquer

```rust
fn trouver_indice(liste: &[i32], cible: i32) -> Option<usize> {
    for (i, &v) in liste.iter().enumerate() {
        if v == cible {
            return Some(i);
        }
    }
    None
}

fn main() {
    let nombres = [4, 8, 15, 16];
    match trouver_indice(&nombres, 15) {
        Some(i) => println!("trouvé en position {i}"),
        None => println!("absent"),
    }
    println!("{:?}", trouver_indice(&nombres, 99));
}
```

```text
trouvé en position 2
None
```

Impossible d'utiliser le résultat sans traiter le cas `None` : le type `Option<usize>` n'est **pas** un `usize`, et le compilateur vous force à ouvrir la « boîte ». Voilà comment Rust élimine les erreurs de pointeur nul.

## Les méthodes utiles d'`Option`

On n'écrit pas toujours un `match` : `Option` possède de nombreuses méthodes.

```rust
fn main() {
    let notes = vec![12, 15, 9];
    println!("{:?}", notes.get(1));
    println!("{:?}", notes.get(10));
    println!("{}", notes.get(10).copied().unwrap_or(0));
    println!("{:?}", notes.first().map(|n| n * 2));
    if let Some(dernier) = notes.last() {
        println!("dernier = {dernier}");
    }
    let nom: Option<&str> = None;
    println!("{}", nom.unwrap_or("anonyme"));
    println!("{}", nom.is_none());
}
```

```text
Some(15)
None
0
Some(24)
dernier = 9
anonyme
true
```

| Méthode | Effet |
|---|---|
| `unwrap_or(valeur)` | la valeur contenue, ou `valeur` par défaut |
| `map(f)` | applique `f` à la valeur si elle existe, sinon reste `None` |
| `is_some()` / `is_none()` | teste la présence |
| `copied()` | transforme `Option<&T>` en `Option<T>` pour les types `Copy` |
| `unwrap()` | la valeur, **ou plante** si `None` |

`Vec::get(i)` illustre l'intérêt : l'indexation `v[i]` plante si `i` est hors limites, tandis que `v.get(i)` renvoie un `Option` que vous traitez à votre guise.

## Le danger de `unwrap`

`unwrap()` extrait la valeur, mais déclenche un **panic** (arrêt du programme) sur `None` :

```rust
fn main() {
    let v: Vec<i32> = Vec::new();
    let premier = v.first().unwrap();
    println!("{premier}");
}
```

```text
thread 'main' (243) panicked at src/main.rs:3:29:
called `Option::unwrap()` on a `None` value
```

`expect("message")` fait la même chose avec un message personnalisé. Réservez `unwrap` et `expect` aux **exemples**, aux tests et aux cas où l'échec est véritablement impossible ; dans le reste du code, utilisez `match`, `if let`, `unwrap_or` ou l'opérateur `?` présenté plus loin.

## `Result` : une opération qui peut échouer

`Result<T, E>` représente un résultat soit réussi (`Ok(valeur)`), soit en échec (`Err(erreur)`). C'est le type de toutes les opérations faillibles : lire un fichier, convertir un texte en nombre, interroger un réseau.

```rust
fn main() {
    for texte in ["42", "-7", "abc", "", "3.5"] {
        match texte.parse::<i32>() {
            Ok(n) => println!("{texte:?} -> nombre {n}"),
            Err(e) => println!("{texte:?} -> erreur : {e}"),
        }
    }
}
```

```text
"42" -> nombre 42
"-7" -> nombre -7
"abc" -> erreur : invalid digit found in string
"" -> erreur : cannot parse integer from empty string
"3.5" -> erreur : invalid digit found in string
```

`parse::<i32>()` (la notation `::<i32>` précise le type voulu, on l'appelle *turbofish*) renvoie un `Result<i32, ParseIntError>`. Les messages d'erreur de la bibliothèque standard sont en anglais ; vous apprendrez à produire les vôtres au module 5.

Vous écrivez naturellement vos propres fonctions qui renvoient un `Result` :

```rust
fn diviser(a: f64, b: f64) -> Result<f64, String> {
    if b == 0.0 {
        Err(String::from("division par zéro"))
    } else {
        Ok(a / b)
    }
}

fn main() {
    println!("{:?}", diviser(10.0, 4.0));
    println!("{:?}", diviser(1.0, 0.0));
    match diviser(9.0, 3.0) {
        Ok(r) => println!("résultat : {r}"),
        Err(m) => println!("erreur : {m}"),
    }
}
```

```text
Ok(2.5)
Err("division par zéro")
résultat : 3
```

## Les méthodes utiles de `Result`

```rust
fn main() {
    let valeur = "10".parse::<i32>().unwrap_or(0);
    let invalide = "x".parse::<i32>().unwrap_or(0);
    let double = "21".parse::<i32>().map(|n| n * 2);
    println!("{valeur} {invalide} {:?}", double);
    println!("{:?}", "5".parse::<u32>().ok());
    println!("{:?}", "z".parse::<u32>().ok());
    println!("{}", "z".parse::<u32>().is_err());
}
```

```text
10 0 Ok(42)
Some(5)
None
true
```

`ok()` convertit un `Result` en `Option` (en oubliant l'erreur). La conversion inverse existe : `option.ok_or("message")` transforme un `Option` en `Result`.

## Propager l'erreur avec `?`

Quand une fonction appelle plusieurs opérations faillibles, écrire un `match` après chacune devient vite lourd. L'opérateur **`?`** placé après un `Result` fait ceci : si c'est `Ok(v)`, il donne `v` ; si c'est `Err(e)`, il **quitte immédiatement la fonction** en renvoyant cette erreur.

```rust
fn somme_texte(a: &str, b: &str) -> Result<i32, std::num::ParseIntError> {
    let x: i32 = a.parse()?;
    let y: i32 = b.parse()?;
    Ok(x + y)
}

fn main() {
    println!("{:?}", somme_texte("20", "22"));
    println!("{:?}", somme_texte("20", "vingt"));
}
```

```text
Ok(42)
Err(ParseIntError { kind: InvalidDigit })
```

La fonction doit elle-même renvoyer un `Result` (ou un `Option`, qui accepte aussi `?`). Nous approfondirons ce mécanisme au module 5.

## À retenir

- Rust n'a pas de `null` : l'absence s'exprime avec `Option<T>` (`Some` / `None`), l'échec avec `Result<T, E>` (`Ok` / `Err`).
- On traite ces types avec `match`, `if let` ou des méthodes (`unwrap_or`, `map`, `ok`, `is_none`…).
- `unwrap()` et `expect()` plantent sur `None` / `Err` : à éviter hors exemples et tests.
- `v.get(i)` renvoie un `Option` ; `v[i]` plante si l'indice est invalide.
- `?` propage l'erreur à l'appelant et garde le code lisible.

## Exercices

### Exercice 1 — Racine carrée sûre

Écrivez `fn racine_carree(x: f64) -> Option<f64>` qui renvoie `None` si `x` est négatif. Affichez le résultat pour 16.0 et -4.0, puis traitez le premier avec `if let`.

```solution-rust
fn racine_carree(x: f64) -> Option<f64> {
    if x < 0.0 {
        None
    } else {
        Some(x.sqrt())
    }
}

fn main() {
    println!("{:?}", racine_carree(16.0));
    println!("{:?}", racine_carree(-4.0));
    if let Some(r) = racine_carree(16.0) {
        println!("racine = {r}");
    }
}
```

```text
Some(4.0)
None
racine = 4
```

### Exercice 2 — Valider un âge

Écrivez `fn age_valide(texte: &str) -> Result<u8, String>` : le texte doit être un nombre (de type `u8`) et ne pas dépasser 120. Utilisez `map_err` pour fabriquer vos messages d'erreur et `?`.

```solution-rust
fn age_valide(texte: &str) -> Result<u8, String> {
    let age: u8 = texte
        .trim()
        .parse()
        .map_err(|_| format!("« {texte} » n'est pas un nombre"))?;
    if age > 120 {
        Err(format!("{age} ans est invraisemblable"))
    } else {
        Ok(age)
    }
}

fn main() {
    println!("{:?}", age_valide("25"));
    println!("{:?}", age_valide("abc"));
    println!("{:?}", age_valide("150"));
    println!("{:?}", age_valide("300"));
}
```

```text
Ok(25)
Err("« abc » n'est pas un nombre")
Err("150 ans est invraisemblable")
Err("« 300 » n'est pas un nombre")
```

`300` dépasse la capacité d'un `u8` (maximum 255) : la conversion échoue avant même le test des 120 ans.

### Exercice 3 — Option ou Result ?

Pour chaque cas, dites s'il faut renvoyer un `Option` ou un `Result` : (a) chercher un élève par son nom dans une liste ; (b) lire un fichier de configuration ; (c) récupérer le premier élément d'un vecteur.

```solution-text
(a) Option : ne pas trouver n'est pas une erreur, c'est une absence normale de résultat.
(b) Result : l'échec a des causes (fichier absent, droits, contenu invalide) qu'il faut pouvoir
    distinguer et expliquer à l'utilisateur.
(c) Option : un vecteur vide n'a simplement pas de premier élément (Vec::first renvoie un Option).
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Collections, traits et génériques
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Des collections qui grandissent

Tableaux et tuples ont une taille fixe. Pour des données dont le nombre varie, la bibliothèque standard propose des **collections** stockées sur le tas. Les trois plus utilisées :

| Collection | Contenu | Usage |
|---|---|---|
| `Vec<T>` | liste ordonnée d'éléments de même type | la plus courante |
| `String` | texte UTF-8 modifiable | déjà rencontrée |
| `HashMap<K, V>` | associations clé → valeur | dictionnaire, comptage, index |

## Le vecteur `Vec<T>`

```rust
fn main() {
    let mut notes: Vec<u32> = Vec::new();
    notes.push(12);
    notes.push(15);
    notes.push(9);
    let mut autres = vec![18, 7];
    notes.append(&mut autres);
    println!("{:?} (len {}, autres {:?})", notes, notes.len(), autres);

    println!("{:?}", notes.pop());
    notes.insert(1, 20);
    notes.remove(0);
    println!("{:?}", notes);

    notes.sort();
    println!("{:?}", notes);
    println!("{}", notes.contains(&15));

    for n in &mut notes {
        *n += 1;
    }
    println!("{:?}", notes);
    println!("{:?} {:?}", notes.first(), notes.iter().max());
}
```

```text
[12, 15, 9, 18, 7] (len 5, autres [])
Some(7)
[20, 15, 9, 18]
[9, 15, 18, 20]
true
[10, 16, 19, 21]
Some(10) Some(21)
```

- `Vec::new()` crée un vecteur vide, `vec![…]` en crée un rempli ;
- `push` ajoute à la fin, `pop` retire le dernier (et renvoie un `Option`), `insert(i, x)` et `remove(i)` travaillent à une position ;
- `append` déplace tous les éléments d'un autre vecteur, qui se retrouve vide ;
- `for n in &mut notes` donne des références modifiables ; `*n` accède à la valeur.

Pour **lire** un élément, `v[i]` plante si l'indice est invalide, `v.get(i)` renvoie un `Option`. Pour **parcourir**, trois formes se distinguent :

| Boucle | Éléments reçus | Le vecteur après |
|---|---|---|
| `for x in &v` | références `&T` | utilisable |
| `for x in &mut v` | références `&mut T` | utilisable |
| `for x in v` | valeurs `T` | **consommé** (déplacé) |

```rust
fn main() {
    let noms = vec![String::from("Amina"), String::from("Lucas")];
    for n in noms {
        println!("{n}");
    }
    println!("{}", noms.len());
}
```

```text
error[E0382]: borrow of moved value: `noms`
 --> src/main.rs:6:20
  |
2 |     let noms = vec![String::from("Amina"), String::from("Lucas")];
  |         ---- move occurs because `noms` has type `Vec<String>`, which does not implement the `Copy` trait
3 |     for n in noms {
  |              ---- `noms` moved due to this implicit call to `.into_iter()`
...
6 |     println!("{}", noms.len());
  |                    ^^^^ value borrowed here after move
  |
help: consider iterating over a slice of the `Vec<String>`'s content to avoid moving into the `for` loop
  |
3 |     for n in &noms {
  |              +

error: aborting due to 1 previous error
```

Le compilateur propose la bonne correction : parcourir `&noms`.

## La chaîne `String`

```rust
fn main() {
    let mut s = String::new();
    s.push_str("Rust");
    s += " est";
    s = s + " rapide";
    let phrase = format!("{s} et sûr");
    println!("{phrase}");
    println!("{}", phrase.to_uppercase());
    println!("{}", phrase.replace("et", "&"));
    println!("{}", phrase.contains("sûr"));
    println!("{:?}", phrase.split(' ').collect::<Vec<&str>>());
    println!("{}", "  espaces  ".trim());
    println!("{:?}", "a,b,,c".split(',').collect::<Vec<_>>());
    println!("{}", phrase.starts_with("Rust"));
    let mots: Vec<&str> = phrase.split_whitespace().collect();
    println!("{}", mots.join("-"));
    println!("{}", "ab".repeat(3));
    println!("{:?}", phrase.find("est"));
    println!("{}", "Rust".chars().rev().collect::<String>());
}
```

```text
Rust est rapide et sûr
RUST EST RAPIDE ET SÛR
Rust est rapide & sûr
true
["Rust", "est", "rapide", "et", "sûr"]
espaces
["a", "b", "", "c"]
true
Rust-est-rapide-et-sûr
ababab
Some(5)
tsuR
```

Ce programme manipule du texte avec les méthodes les plus fréquentes. Notez quelques points :

- `s + " rapide"` **consomme** `s` (le `+` prend possession de la `String` de gauche) ; on la réaffecte aussitôt. `format!` est souvent plus lisible, car il n'emprunte que ses arguments ;
- `split` renvoie un **itérateur** (module suivant) : on le transforme en `Vec` avec `collect` ;
- `find` renvoie la position **en octets**, sous forme d'`Option<usize>` ;
- on ne peut pas écrire `s[2]` : un indice d'octet ne correspond pas toujours à un caractère. Utilisez `chars()` et ses adaptateurs.

## L'association `HashMap<K, V>`

Une `HashMap` associe des **clés** uniques à des **valeurs**. Elle n'est pas dans le *prelude* (les éléments importés automatiquement) : il faut l'importer avec `use`.

```rust
use std::collections::HashMap;

fn main() {
    let mut stock: HashMap<String, u32> = HashMap::new();
    stock.insert(String::from("stylo"), 40);
    stock.insert(String::from("cahier"), 12);
    stock.insert(String::from("stylo"), 35);
    println!("{:?}", stock.get("stylo"));
    println!("{:?}", stock.get("gomme"));
    println!("{}", stock.len());

    stock.entry(String::from("gomme")).or_insert(5);
    stock.entry(String::from("gomme")).or_insert(99);
    if let Some(q) = stock.get_mut("cahier") {
        *q -= 2;
    }

    let mut lignes: Vec<_> = stock.iter().collect();
    lignes.sort();
    for (nom, q) in lignes {
        println!("{nom} : {q}");
    }
    println!("{:?}", stock.remove("cahier"));
    println!("{}", stock.contains_key("cahier"));
}
```

```text
Some(35)
None
2
cahier : 10
gomme : 5
stylo : 35
Some(10)
false
```

- `insert` **remplace** la valeur si la clé existe déjà (ici 40 devient 35) ;
- `get` renvoie un `Option<&V>` : la clé peut être absente ;
- `entry(clé).or_insert(valeur)` n'insère que si la clé est **absente** : la deuxième tentative pour « gomme » est ignorée ;
- `get_mut` donne une référence modifiable à la valeur.

> L'**ordre** de parcours d'une `HashMap` n'est pas spécifié et peut changer d'une exécution à l'autre. Pour un affichage stable, collectez les paires dans un `Vec` et triez-le (comme ci-dessus), ou utilisez `BTreeMap`, qui garde les clés triées.

```rust
use std::collections::BTreeMap;

fn main() {
    let mut m = BTreeMap::new();
    m.insert("c", 3);
    m.insert("a", 1);
    m.insert("b", 2);
    println!("{:?}", m);
}
```

```text
{"a": 1, "b": 2, "c": 3}
```

## Cas d'école : compter les mots

Le motif `*compte.entry(mot).or_insert(0) += 1` est l'idiome du comptage : `or_insert` renvoie une référence modifiable vers la valeur (créée à 0 si besoin), qu'on incrémente.

```rust
use std::collections::HashMap;

fn main() {
    let texte = "le chat et le chien et le chat";
    let mut compte: HashMap<&str, u32> = HashMap::new();
    for mot in texte.split_whitespace() {
        *compte.entry(mot).or_insert(0) += 1;
    }
    let mut paires: Vec<(&str, u32)> = compte.into_iter().collect();
    paires.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
    for (mot, n) in paires {
        println!("{mot} : {n}");
    }
}
```

```text
le : 3
chat : 2
et : 2
chien : 1
```

`sort_by` reçoit une **closure** (fonction anonyme, voir la leçon suivante) qui compare deux éléments : d'abord par nombre décroissant, puis, à égalité, par ordre alphabétique.

## À retenir

- `Vec<T>` : liste extensible (`push`, `pop`, `insert`, `remove`, `sort`, `get`) ; `for x in v` consomme le vecteur, `for x in &v` l'emprunte.
- `String` : texte modifiable ; `format!`, `split`, `trim`, `replace`, `to_uppercase`… ; pas d'indexation par entier.
- `HashMap<K, V>` : `insert`, `get` (renvoie un `Option`), `entry().or_insert()`, `remove` ; ordre de parcours non garanti.
- `BTreeMap` garde les clés triées.
- Préférez `get` à l'indexation quand l'élément peut manquer.

## Exercices

### Exercice 1 — Inverser l'ordre des mots

Écrivez `fn inverser_mots(phrase: &str) -> String` qui renvoie les mots dans l'ordre inverse (`"un deux trois"` → `"trois deux un"`).

```solution-rust
fn inverser_mots(phrase: &str) -> String {
    let mut mots: Vec<&str> = phrase.split_whitespace().collect();
    mots.reverse();
    mots.join(" ")
}

fn main() {
    println!("{}", inverser_mots("Rust est un langage sûr"));
}
```

```text
sûr langage un est Rust
```

### Exercice 2 — Total d'un panier

Une `HashMap<&str, f64>` contient les prix (pomme 0.5, pain 1.2, lait 0.9). Calculez le total du panier `[("pomme", 6), ("pain", 2), ("lait", 1), ("caviar", 1)]` en signalant les articles inconnus.

```solution-rust
use std::collections::HashMap;

fn main() {
    let mut prix: HashMap<&str, f64> = HashMap::new();
    prix.insert("pomme", 0.5);
    prix.insert("pain", 1.2);
    prix.insert("lait", 0.9);

    let panier = [("pomme", 6), ("pain", 2), ("lait", 1), ("caviar", 1)];
    let mut total = 0.0;
    for (nom, qte) in panier {
        match prix.get(nom) {
            Some(p) => total += p * qte as f64,
            None => println!("Article inconnu : {nom}"),
        }
    }
    println!("Total : {total:.2} €");
}
```

```text
Article inconnu : caviar
Total : 6.30 €
```

### Exercice 3 — Deux façons de lire

Quelle différence de comportement entre `v[10]` et `v.get(10)` pour un vecteur de 3 éléments ? Laquelle choisir si l'indice vient d'une saisie utilisateur ?

```solution-text
v[10] provoque un panic (index out of bounds) et arrête le programme. v.get(10) renvoie None, que l'on
traite proprement. Pour un indice venant d'une saisie utilisateur (donc imprévisible), on choisit get.
```
"""

M4_L2 = r"""
## Les closures : des fonctions anonymes

Une **closure** (ou fermeture) est une fonction sans nom, écrite entre barres verticales `|…|`, que l'on peut stocker dans une variable ou passer à une autre fonction. Sa particularité : elle peut **capturer** les variables de son environnement.

```rust
fn main() {
    let tva = 0.2;
    let ajouter_tva = |prix: f64| prix * (1.0 + tva);
    let double = |x| x * 2;
    println!("{}", ajouter_tva(50.0));
    println!("{}", double(21));

    let mut compteur = 0;
    let mut incrementer = || {
        compteur += 1;
        compteur
    };
    incrementer();
    incrementer();
    println!("{}", compteur);
}
```

```text
60
42
2
```

- `ajouter_tva` capture `tva` (sans en prendre possession : un simple emprunt) ;
- les types des paramètres sont le plus souvent **déduits** (`|x| x * 2`) ;
- `incrementer` modifie `compteur` : elle l'emprunte en écriture, et doit donc être déclarée `mut`. Un seul emprunt de ce type existe à la fois ; après le dernier appel, `compteur` redevient lisible.

## Passer une closure à une fonction

Une fonction qui accepte une closure déclare un paramètre générique contraint par un des traits `Fn`, `FnMut` ou `FnOnce` :

| Trait | La closure… | Appelable |
|---|---|---|
| `Fn` | ne fait que lire ses captures | plusieurs fois |
| `FnMut` | modifie ses captures | plusieurs fois |
| `FnOnce` | consomme ses captures (les déplace) | une seule fois |

```rust
fn appliquer<F: Fn(i32) -> i32>(valeur: i32, f: F) -> i32 {
    f(valeur)
}

fn multiplicateur(n: i32) -> impl Fn(i32) -> i32 {
    move |x| x * n
}

fn main() {
    println!("{}", appliquer(5, |x| x + 1));
    let facteur = 10;
    println!("{}", appliquer(5, |x| x * facteur));

    let triple = multiplicateur(3);
    println!("{}", triple(7));
}
```

```text
6
50
21
```

Le mot-clé **`move`** force la closure à **prendre possession** des variables capturées au lieu de les emprunter. C'est indispensable quand elle doit survivre à la fonction qui l'a créée, comme ici : `n` disparaîtrait à la fin de `multiplicateur`. `impl Fn(i32) -> i32` signifie « une valeur quelconque qui se comporte comme une fonction i32 → i32 ».

## Les itérateurs

Un **itérateur** produit une suite de valeurs, une à la fois. Les collections en fournissent :

| Méthode | Éléments produits |
|---|---|
| `v.iter()` | références `&T` (lecture) |
| `v.iter_mut()` | références `&mut T` (modification) |
| `v.into_iter()` | valeurs `T` (consomme la collection) |

Les itérateurs offrent une boîte à outils déclarative qui remplace la plupart des boucles manuelles :

```rust
fn main() {
    let notes = vec![12, 15, 9, 18, 7];
    let doubles: Vec<i32> = notes.iter().map(|n| n * 2).collect();
    println!("{:?}", doubles);

    let validees: Vec<&i32> = notes.iter().filter(|&&n| n >= 10).collect();
    println!("{:?}", validees);

    let somme: i32 = notes.iter().sum();
    println!("{somme}");
    println!("{:?} {:?}", notes.iter().min(), notes.iter().max());
    println!("{}", notes.iter().any(|&n| n == 9));
    println!("{}", notes.iter().all(|&n| n >= 10));
    println!("{}", notes.iter().filter(|&&n| n >= 10).count());
    println!("{:?}", notes.iter().position(|&n| n == 18));

    let produit = notes.iter().fold(1, |acc, n| acc * n);
    println!("{produit}");
}
```

```text
[24, 30, 18, 36, 14]
[12, 15, 18]
61
Some(7) Some(18)
true
false
3
Some(3)
204120
```

- `map(f)` transforme chaque élément ; `filter(f)` garde ceux pour lesquels `f` est vraie ;
- `collect()` rassemble le résultat dans une collection : le type voulu est précisé par l'annotation (`Vec<i32>`) ;
- `sum`, `min`, `max`, `count` réduisent la suite à une valeur ; `min` et `max` renvoient un `Option` (la suite peut être vide) ;
- `any` / `all` testent « au moins un » / « tous » ; `position` donne l'indice du premier élément qui convient ;
- `fold(départ, |acc, x| …)` est la réduction générale : l'accumulateur part de `départ` et est mis à jour à chaque élément.

Les `&&n` dans `filter(|&&n| …)` viennent du fait que `iter()` produit des `&i32` et que `filter` reçoit une référence à chaque élément : on **déstructure** les deux niveaux pour obtenir l'entier.

## Enchaîner les opérations

La puissance des itérateurs vient de leur **enchaînement** :

```rust
fn main() {
    let noms = vec!["amina", "lucas", "sofia", "karim"];
    let resultat: Vec<String> = noms
        .iter()
        .filter(|n| n.ends_with('a'))
        .map(|n| n.to_uppercase())
        .collect();
    println!("{:?}", resultat);

    let carres_pairs: Vec<u32> = (1..=10).filter(|n| n % 2 == 0).map(|n| n * n).collect();
    println!("{:?}", carres_pairs);

    let total: u32 = (1..=100).sum();
    println!("{total}");

    let ages = [22, 31, 19, 27];
    for (nom, age) in noms.iter().zip(ages.iter()) {
        println!("{nom} : {age} ans");
    }
}
```

```text
["AMINA", "SOFIA"]
[4, 16, 36, 64, 100]
5050
amina : 22 ans
lucas : 31 ans
sofia : 19 ans
karim : 27 ans
```

`zip` apparie deux itérateurs élément par élément. Un intervalle comme `1..=10` est lui-même un itérateur.

## Des itérateurs paresseux

Les adaptateurs comme `map` et `filter` sont **paresseux** : ils ne font rien tant qu'un consommateur (`collect`, `sum`, une boucle `for`…) ne réclame pas les valeurs.

```rust
fn main() {
    let v = vec![1, 2, 3, 4];
    let iter = v.iter().map(|n| {
        println!("traitement de {n}");
        n * 10
    });
    println!("rien n'a encore été exécuté");
    let r: Vec<i32> = iter.collect();
    println!("{:?}", r);
}
```

```text
rien n'a encore été exécuté
traitement de 1
traitement de 2
traitement de 3
traitement de 4
[10, 20, 30, 40]
```

Cette paresse permet d'écrire des chaînes complexes sans créer de collections intermédiaires. Le compilateur optimise ces chaînes : en mode `--release`, elles sont généralement aussi rapides qu'une boucle écrite à la main.

## Trier avec des closures

```rust
fn main() {
    let mut mots = vec!["banane", "kiwi", "ananas", "fig"];
    mots.sort_by_key(|m| m.len());
    println!("{:?}", mots);
    mots.sort_by(|a, b| b.cmp(a));
    println!("{:?}", mots);
    let plus_long = mots.iter().max_by_key(|m| m.len());
    println!("{:?}", plus_long);
}
```

```text
["fig", "kiwi", "banane", "ananas"]
["kiwi", "fig", "banane", "ananas"]
Some("ananas")
```

`sort_by_key` trie selon une clé calculée (ici la longueur), `sort_by` selon une comparaison personnalisée ; le tri de `sort_by_key` est **stable** (les ex æquo gardent leur ordre). En cas d'égalité, `max_by_key` renvoie le **dernier** maximum rencontré, d'où « ananas » et non « banane ».

## À retenir

- Une closure `|x| expression` est une fonction anonyme qui capture son environnement ; `move` lui fait prendre possession des variables capturées.
- Les fonctions acceptent des closures via `Fn`, `FnMut` ou `FnOnce` ; `impl Fn(…)` permet d'en renvoyer.
- `iter()` emprunte, `iter_mut()` emprunte en écriture, `into_iter()` consomme.
- `map`, `filter`, `zip`, `enumerate` transforment ; `collect`, `sum`, `count`, `fold`, `any`, `all` consomment.
- Les itérateurs sont paresseux : rien ne s'exécute sans consommateur.

## Exercices

### Exercice 1 — Somme de carrés

Calculez la somme des carrés des **nombres impairs** de 1 à 9, avec une seule chaîne d'itérateurs.

```solution-rust
fn main() {
    let total: u32 = (1..=9).filter(|n| n % 2 == 1).map(|n| n * n).sum();
    println!("{total}");
}
```

```text
165
```

### Exercice 2 — Moyenne des notes validées

Avec `[12, 8, 15, 19, 10, 6]`, calculez la moyenne des notes supérieures ou égales à 10, affichée avec une décimale.

```solution-rust
fn main() {
    let notes = [12, 8, 15, 19, 10, 6];
    let validees: Vec<i32> = notes.iter().copied().filter(|&n| n >= 10).collect();
    let moyenne = validees.iter().sum::<i32>() as f64 / validees.len() as f64;
    println!("{moyenne:.1}");
}
```

```text
14.0
```

`copied()` transforme les `&i32` en `i32`, ce qui simplifie les closures suivantes.

### Exercice 3 — Villes longues

Avec `["Paris", "Rome", "Lisbonne", "Oslo", "Madrid"]`, affichez en majuscules, séparées par des virgules, les villes d'au moins 5 lettres.

```solution-rust
fn main() {
    let villes = ["Paris", "Rome", "Lisbonne", "Oslo", "Madrid"];
    let longues: Vec<String> = villes
        .iter()
        .filter(|v| v.len() >= 5)
        .map(|v| v.to_uppercase())
        .collect();
    println!("{}", longues.join(", "));
}
```

```text
PARIS, LISBONNE, MADRID
```
"""

M4_L3 = r"""
## Définir un comportement commun : les traits

Un **trait** décrit un ensemble de méthodes qu'un type doit fournir. C'est l'équivalent des interfaces d'autres langages. Un trait peut aussi proposer une **implémentation par défaut** que chaque type est libre de redéfinir.

```rust
trait Animal {
    fn nom(&self) -> String;
    fn cri(&self) -> String;

    fn presenter(&self) -> String {
        format!("{} fait « {} »", self.nom(), self.cri())
    }
}

struct Chien;

struct Chat {
    nom: String,
}

impl Animal for Chien {
    fn nom(&self) -> String {
        String::from("Le chien")
    }
    fn cri(&self) -> String {
        String::from("Ouaf")
    }
}

impl Animal for Chat {
    fn nom(&self) -> String {
        self.nom.clone()
    }
    fn cri(&self) -> String {
        String::from("Miaou")
    }
    fn presenter(&self) -> String {
        format!("{} ronronne", self.nom)
    }
}

fn faire_parler(a: &impl Animal) {
    println!("{}", a.presenter());
}

fn main() {
    let chat = Chat { nom: String::from("Minou") };
    faire_parler(&Chien);
    faire_parler(&chat);

    let zoo: Vec<Box<dyn Animal>> = vec![Box::new(Chien), Box::new(chat)];
    println!("{} animaux", zoo.len());
    for a in &zoo {
        println!("- {}", a.nom());
    }
}
```

```text
Le chien fait « Ouaf »
Minou ronronne
2 animaux
- Le chien
- Minou
```

- `trait Animal { … }` déclare les méthodes ; celles qui ont un corps (`presenter`) sont des méthodes par défaut ;
- `impl Animal for Chien` fournit l'implémentation ; `Chat` redéfinit `presenter` ;
- `&impl Animal` en paramètre signifie « une référence vers **n'importe quel type** qui implémente `Animal` » ;
- `Box<dyn Animal>` permet de ranger dans **un même vecteur** des types différents : `dyn` signale un **dispatch dynamique** (la méthode appelée est choisie à l'exécution) et `Box` place la valeur sur le tas, car sa taille n'est pas connue à la compilation.

## Les fonctions génériques

Une **fonction générique** fonctionne pour plusieurs types, désignés par un paramètre de type (`T` par convention). Mais le compilateur doit savoir ce que l'on peut faire avec `T` : on le dit avec une **contrainte** (*trait bound*).

Sans contrainte, comparer deux `T` est refusé :

```rust
fn plus_grand<T>(valeurs: &[T]) -> &T {
    let mut max = &valeurs[0];
    for v in valeurs {
        if v > max {
            max = v;
        }
    }
    max
}

fn main() {
    println!("{}", plus_grand(&[3, 9, 4]));
}
```

```text
error[E0369]: binary operation `>` cannot be applied to type `&T`
 --> src/main.rs:4:14
  |
4 |         if v > max {
  |            - ^ --- &T
  |            |
  |            &T
  |
help: consider restricting type parameter `T` with trait `PartialOrd`
  |
1 | fn plus_grand<T: std::cmp::PartialOrd>(valeurs: &[T]) -> &T {
  |                ++++++++++++++++++++++

error: aborting due to 1 previous error
```

Le compilateur indique la solution : exiger que `T` implémente `PartialOrd` (comparaison d'ordre). Ajoutons aussi `Copy` pour renvoyer la valeur plutôt qu'une référence :

```rust
fn plus_grand<T: PartialOrd + Copy>(valeurs: &[T]) -> T {
    let mut max = valeurs[0];
    for &v in valeurs {
        if v > max {
            max = v;
        }
    }
    max
}

fn main() {
    println!("{}", plus_grand(&[3, 9, 4]));
    println!("{}", plus_grand(&[2.5, 1.5]));
    println!("{}", plus_grand(&['b', 'z', 'a']));
}
```

```text
9
2.5
z
```

La même fonction sert pour des entiers, des flottants et des caractères. Quand les contraintes s'accumulent, on peut les écrire dans une clause `where` :

```text
fn afficher_tout<T>(valeurs: &[T])
where
    T: std::fmt::Debug + Clone,
{ … }
```

Les génériques ne coûtent rien à l'exécution : le compilateur génère une version spécialisée du code pour chaque type réellement utilisé (on parle de **monomorphisation**).

## Les structures génériques

```rust
#[derive(Debug)]
struct Paire<T> {
    premier: T,
    second: T,
}

impl<T: PartialOrd> Paire<T> {
    fn plus_grand(&self) -> &T {
        if self.premier >= self.second {
            &self.premier
        } else {
            &self.second
        }
    }
}

fn main() {
    let p = Paire { premier: 3, second: 8 };
    println!("{:?} -> {}", p, p.plus_grand());
    let q = Paire { premier: String::from("pomme"), second: String::from("abricot") };
    println!("{}", q.plus_grand());
}
```

```text
Paire { premier: 3, second: 8 } -> 8
pomme
```

Vous connaissiez déjà des types génériques : `Vec<T>`, `Option<T>`, `Result<T, E>` et `HashMap<K, V>` en sont.

## Implémenter `Display` pour vos types

Le trait `std::fmt::Display` définit l'affichage « pour l'utilisateur » avec `{}`. Le Display n'est jamais généré automatiquement : on l'écrit. En contrepartie, tout type qui l'implémente gagne la méthode `to_string()`.

```rust
use std::fmt;

struct Temperature {
    celsius: f64,
}

impl fmt::Display for Temperature {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{:.1} °C", self.celsius)
    }
}

fn main() {
    let t = Temperature { celsius: 21.456 };
    println!("Il fait {t}");
    let texte = t.to_string();
    println!("{}", texte.len());
}
```

```text
Il fait 21.5 °C
8
```

Le texte « 21.5 °C » compte 7 caractères mais 8 octets : le symbole `°` occupe deux octets en UTF-8.

## Les traits standard à connaître

| Trait | Rôle | Obtenu avec |
|---|---|---|
| `Debug` | affichage `{:?}` | `#[derive(Debug)]` |
| `Clone` | copie explicite `.clone()` | `#[derive(Clone)]` |
| `Copy` | copie implicite (types simples) | `#[derive(Clone, Copy)]` |
| `PartialEq` | comparaison `==` | `#[derive(PartialEq)]` |
| `PartialOrd` | comparaison `<`, `>` | `#[derive(PartialOrd)]` |
| `Default` | valeur par défaut | `#[derive(Default)]` |
| `Display` | affichage `{}` | à écrire à la main |

```rust
#[derive(Debug, Default, Clone, PartialEq, PartialOrd)]
struct Version {
    majeur: u32,
    mineur: u32,
}

fn main() {
    let a = Version { majeur: 1, mineur: 4 };
    let b = Version { majeur: 1, mineur: 10 };
    println!("{}", a < b);
    println!("{:?}", Version::default());
    println!("{}", a == a.clone());
}
```

```text
true
Version { majeur: 0, mineur: 0 }
true
```

Pour une structure, `PartialOrd` compare les champs **dans l'ordre de déclaration** : d'abord `majeur`, puis `mineur`. Ici 1.4 < 1.10 car 4 < 10.

> Règle de bon sens : écrivez un trait quand plusieurs types doivent partager un comportement, un générique quand le même code doit fonctionner pour plusieurs types, et `dyn Trait` quand il faut les **mélanger** dans une même collection. Sinon, une simple fonction suffit.

## À retenir

- Un `trait` décrit des méthodes à fournir ; `impl Trait for Type` les implémente ; une méthode par défaut peut être redéfinie.
- `&impl Trait` et `T: Trait` acceptent tout type qui implémente le trait ; `Box<dyn Trait>` permet de mélanger des types.
- Les génériques `<T>` factorisent le code ; les contraintes (`T: PartialOrd + Copy`, `where`) disent ce que `T` sait faire.
- Générique = pas de coût à l'exécution (monomorphisation) ; `dyn` = choix de la méthode à l'exécution.
- `derive` génère `Debug`, `Clone`, `PartialEq`, `Default`… ; `Display` s'écrit à la main et donne `to_string()`.

## Exercices

### Exercice 1 — Formes géométriques

Définissez un trait `Forme` (`aire(&self) -> f64` et `nom(&self) -> &str`), implémentez-le pour `Carre(f64)` (côté) et `Disque(f64)` (rayon, avec π ≈ 3.14), rangez deux formes dans un `Vec<Box<dyn Forme>>` et affichez chaque aire et leur total.

```solution-rust
trait Forme {
    fn aire(&self) -> f64;
    fn nom(&self) -> &str;
}

struct Carre(f64);
struct Disque(f64);

impl Forme for Carre {
    fn aire(&self) -> f64 {
        self.0 * self.0
    }
    fn nom(&self) -> &str {
        "carré"
    }
}

impl Forme for Disque {
    fn aire(&self) -> f64 {
        3.14 * self.0 * self.0
    }
    fn nom(&self) -> &str {
        "disque"
    }
}

fn main() {
    let formes: Vec<Box<dyn Forme>> = vec![Box::new(Carre(3.0)), Box::new(Disque(2.0))];
    let mut total = 0.0;
    for f in &formes {
        println!("{} : {:.2}", f.nom(), f.aire());
        total += f.aire();
    }
    println!("total : {total:.2}");
}
```

```text
carré : 9.00
disque : 12.56
total : 21.56
```

### Exercice 2 — Compter les occurrences

Écrivez une fonction générique `compter<T: PartialEq>(liste: &[T], cible: &T) -> usize` et testez-la avec des entiers et des textes.

```solution-rust
fn compter<T: PartialEq>(liste: &[T], cible: &T) -> usize {
    liste.iter().filter(|x| *x == cible).count()
}

fn main() {
    println!("{}", compter(&[1, 2, 1, 3, 1], &1));
    println!("{}", compter(&["a", "b", "a"], &"a"));
}
```

```text
3
2
```

### Exercice 3 — Afficher un point

Implémentez `Display` pour `Point { x: i32, y: i32 }` afin d'obtenir `(3, -2)`, puis affichez la longueur du texte obtenu avec `to_string().len()`.

```solution-rust
use std::fmt;

struct Point {
    x: i32,
    y: i32,
}

impl fmt::Display for Point {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "({}, {})", self.x, self.y)
    }
}

fn main() {
    let p = Point { x: 3, y: -2 };
    println!("{p}");
    println!("{}", p.to_string().len());
}
```

```text
(3, -2)
7
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Erreurs, tests et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Deux familles d'erreurs

Rust distingue :

- les erreurs **irrécupérables**, qui signalent un bogue du programme (indice hors limites, division par zéro) : le programme s'arrête avec un **panic** ;
- les erreurs **récupérables**, attendues dans le fonctionnement normal (fichier absent, saisie invalide) : elles sont représentées par `Result` et traitées par le programme.

## Les panics

```rust
fn diviser(a: i32, b: i32) -> i32 {
    a / b
}

fn main() {
    println!("{}", diviser(10, 0));
}
```

```text
thread 'main' (299) panicked at src/main.rs:2:5:
attempt to divide by zero
```

Le programme s'arrête avec un message, un fichier et une ligne : c'est un arrêt **contrôlé**, pas un comportement indéfini comme en C. Vous pouvez déclencher un panic vous-même avec `panic!("message")` ; `unwrap()`, `expect()` et l'indexation `v[i]` en déclenchent aussi. Le code de sortie du programme est alors 101.

> Un panic signale « mon programme est dans un état qui ne devrait pas exister ». Pour tout ce qui dépend du monde extérieur (utilisateur, fichiers, réseau), renvoyez un `Result`.

## Rappel : `Result` et `?`

Une fonction qui peut échouer renvoie `Result<T, E>`. L'opérateur `?` propage l'erreur à l'appelant :

```rust
use std::fs;
use std::io;

fn lire_premiere_ligne(chemin: &str) -> Result<String, io::Error> {
    let contenu = fs::read_to_string(chemin)?;
    Ok(contenu.lines().next().unwrap_or("").to_string())
}

fn main() {
    match lire_premiere_ligne("fichier_inexistant.txt") {
        Ok(l) => println!("première ligne : {l}"),
        Err(e) => println!("échec : {e}"),
    }
}
```

```text
échec : No such file or directory (os error 2)
```

`fs::read_to_string` renvoie un `Result<String, io::Error>` ; le `?` l'« ouvre » ou quitte la fonction. Le texte exact de l'erreur dépend du système d'exploitation : ne le comparez jamais dans un test, comparez plutôt le **type** d'erreur.

## `?` exige un type de retour compatible

Utiliser `?` dans une fonction qui ne renvoie pas `Result` (ou `Option`) est refusé, y compris dans `main` :

```rust
fn main() {
    let n: i32 = "42".parse()?;
    println!("{n}");
}
```

```text
error[E0277]: the `?` operator can only be used in a function that returns `Result` or `Option` (or another type that implements `FromResidual`)
 --> src/main.rs:2:30
  |
1 | fn main() {
  | --------- this function should return `Result` or `Option` to accept `?`
2 |     let n: i32 = "42".parse()?;
  |                              ^ cannot use the `?` operator in a function that returns `()`
  |
help: consider adding return type
  |
1 ~ fn main() -> Result<(), Box<dyn std::error::Error>> {
2 |     let n: i32 = "42".parse()?;
3 |     println!("{n}");
4 +     Ok(())
  |

error: aborting due to 1 previous error
```

## Définir ses propres erreurs

Pour une application sérieuse, on définit une **enum d'erreurs** qui décrit tous les cas d'échec. Pour qu'elle soit exploitable, on implémente `Display` (message lisible pour l'utilisateur) et `From` (conversion automatique depuis les erreurs de la bibliothèque, que `?` applique tout seul) :

```rust
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
enum ErreurSaisie {
    Vide,
    NonNumerique(ParseIntError),
    HorsLimites(i32),
}

impl fmt::Display for ErreurSaisie {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            ErreurSaisie::Vide => write!(f, "saisie vide"),
            ErreurSaisie::NonNumerique(e) => write!(f, "nombre invalide ({e})"),
            ErreurSaisie::HorsLimites(n) => write!(f, "{n} hors de l'intervalle 1 à 100"),
        }
    }
}

impl From<ParseIntError> for ErreurSaisie {
    fn from(e: ParseIntError) -> Self {
        ErreurSaisie::NonNumerique(e)
    }
}

fn lire_quantite(texte: &str) -> Result<i32, ErreurSaisie> {
    let texte = texte.trim();
    if texte.is_empty() {
        return Err(ErreurSaisie::Vide);
    }
    let n: i32 = texte.parse()?;
    if !(1..=100).contains(&n) {
        return Err(ErreurSaisie::HorsLimites(n));
    }
    Ok(n)
}

fn main() {
    for saisie in ["12", "  ", "douze", "250"] {
        match lire_quantite(saisie) {
            Ok(n) => println!("{saisie:?} -> {n}"),
            Err(e) => println!("{saisie:?} -> erreur : {e}"),
        }
    }
}
```

```text
"12" -> 12
"  " -> erreur : saisie vide
"douze" -> erreur : nombre invalide (invalid digit found in string)
"250" -> erreur : 250 hors de l'intervalle 1 à 100
```

Dans `lire_quantite`, le `?` après `parse()` convertit automatiquement la `ParseIntError` en `ErreurSaisie`, grâce à l'implémentation de `From`. Chaque cas d'échec a sa variante : l'appelant peut les distinguer avec un `match` et réagir différemment.

## Quand le détail n'importe pas : `Box<dyn Error>`

Pour un petit programme, définir une enum est parfois excessif. Le type `Box<dyn Error>` accepte **n'importe quelle erreur**, et un simple texte se convertit avec `.into()` :

```rust
use std::error::Error;

fn total(a: &str, b: &str) -> Result<i32, Box<dyn Error>> {
    let x: i32 = a.parse()?;
    let y: i32 = b.parse()?;
    if x + y > 100 {
        return Err("total trop grand".into());
    }
    Ok(x + y)
}

fn main() {
    println!("{:?}", total("40", "2").ok());
    for (a, b) in [("1", "x"), ("90", "20")] {
        match total(a, b) {
            Ok(t) => println!("{t}"),
            Err(e) => println!("erreur : {e}"),
        }
    }
}
```

```text
Some(42)
erreur : invalid digit found in string
erreur : total trop grand
```

## `main` peut renvoyer un `Result`

Si `main` renvoie `Result<(), E>`, une erreur renvoyée est affichée sur la **sortie d'erreur** (avec le format `Debug`) et le programme se termine avec un code de sortie non nul :

```rust
use std::error::Error;

fn main() -> Result<(), Box<dyn Error>> {
    println!("début");
    let n: i32 = "abc".parse()?;
    println!("n = {n}");
    Ok(())
}
```

```text
début
Error: ParseIntError { kind: InvalidDigit }
```

C'est pratique pour un script. Pour un outil destiné à d'autres personnes, on préfère souvent attraper l'erreur dans `main`, afficher un message lisible (avec `Display`) et choisir soi-même le code de sortie : c'est ce que fera le mini-projet.

## Quelle stratégie choisir ?

| Situation | Choix |
|---|---|
| Bogue du programme, état impossible | `panic!` (ou `unwrap`/`expect` justifiés) |
| Exemple, test, prototype | `unwrap` / `expect` acceptables |
| Échec attendu (saisie, fichier, réseau) | `Result` |
| Petit programme, erreurs hétérogènes | `Result<T, Box<dyn Error>>` |
| Bibliothèque ou application structurée | enum d'erreurs avec `Display` et `From` |

## À retenir

- Panic = bogue, arrêt contrôlé (code 101) ; `Result` = échec attendu, à traiter.
- `?` propage l'erreur ; la fonction doit renvoyer un `Result` (ou un `Option`).
- Une enum d'erreurs + `Display` + `From` donne des messages clairs et des conversions automatiques.
- `Box<dyn Error>` accepte toute erreur ; `"texte".into()` crée une erreur simple.
- `main` peut renvoyer un `Result` ; l'erreur est alors affichée sur la sortie d'erreur.

## Exercices

### Exercice 1 — Lire un point

Écrivez `fn parse_point(texte: &str) -> Result<(i32, i32), String>` qui lit un texte `"x,y"` (avec ou sans espaces) et renvoie des messages précis : virgule manquante, `x` invalide, `y` invalide.

```solution-rust
fn parse_point(texte: &str) -> Result<(i32, i32), String> {
    let (a, b) = texte.split_once(',').ok_or("virgule manquante")?;
    let x = a.trim().parse::<i32>().map_err(|e| format!("x invalide : {e}"))?;
    let y = b.trim().parse::<i32>().map_err(|e| format!("y invalide : {e}"))?;
    Ok((x, y))
}

fn main() {
    println!("{:?}", parse_point("3, -4"));
    println!("{:?}", parse_point("34"));
    println!("{:?}", parse_point("3,x"));
}
```

```text
Ok((3, -4))
Err("virgule manquante")
Err("y invalide : invalid digit found in string")
```

### Exercice 2 — Moyenne prudente

Écrivez `fn moyenne(notes: &[f64]) -> Result<f64, String>` qui renvoie une erreur si la liste est vide (pour éviter une division par zéro).

```solution-rust
fn moyenne(notes: &[f64]) -> Result<f64, String> {
    if notes.is_empty() {
        return Err(String::from("aucune note"));
    }
    Ok(notes.iter().sum::<f64>() / notes.len() as f64)
}

fn main() {
    println!("{:?}", moyenne(&[12.0, 14.0, 13.0]));
    println!("{:?}", moyenne(&[]));
}
```

```text
Ok(13.0)
Err("aucune note")
```

### Exercice 3 — Panic ou Result ?

Pour chacun de ces cas, choisissez entre `panic!` et `Result` : (a) l'utilisateur saisit un nombre illisible ; (b) une fonction interne reçoit un index qui, d'après l'algorithme, ne peut jamais dépasser la taille du tableau.

```solution-text
(a) Result : une saisie illisible est un cas normal, que le programme doit signaler poliment et traiter.
(b) panic (ou assert!/expect) : si cela arrive, c'est un bogue du programme ; mieux vaut l'arrêter avec un
    message clair que de continuer avec des données incohérentes.
```
"""

M5_L2 = r"""
## Pourquoi des modules ?

Plus un programme grandit, plus il faut le découper. Un **module** regroupe des éléments liés (fonctions, structures, constantes) sous un nom, et contrôle **ce qui est visible de l'extérieur**. Par défaut, tout est **privé** : un élément n'est accessible que depuis son module (et ses sous-modules). Le mot-clé **`pub`** le rend public.

```rust
mod geometrie {
    pub const PI_APPROCHE: f64 = 3.14159;

    pub struct Cercle {
        rayon: f64,
    }

    impl Cercle {
        pub fn new(rayon: f64) -> Cercle {
            Cercle { rayon }
        }

        pub fn aire(&self) -> f64 {
            PI_APPROCHE * self.rayon * self.rayon
        }

        pub fn rayon(&self) -> f64 {
            self.rayon
        }
    }

    pub mod outils {
        use super::Cercle;

        pub fn plus_grand(a: Cercle, b: Cercle) -> Cercle {
            if a.aire() >= b.aire() { a } else { b }
        }
    }
}

use geometrie::outils::plus_grand;
use geometrie::Cercle;

fn main() {
    let a = Cercle::new(1.0);
    let b = Cercle::new(2.5);
    let g = plus_grand(a, b);
    println!("rayon {}, aire {:.2}", g.rayon(), g.aire());
}
```

```text
rayon 2.5, aire 19.63
```

Ce programme illustre plusieurs règles :

- `mod geometrie { … }` définit un module ; `pub mod outils` y imbrique un sous-module public ;
- `pub struct Cercle` rend le **type** public, mais son champ `rayon` reste **privé** : seul le module peut le lire directement. On expose donc une méthode d'accès `rayon()` (c'est l'**encapsulation**) ;
- `use` crée un raccourci pour éviter d'écrire le chemin complet à chaque fois ;
- `use super::Cercle` remonte d'un niveau, vers le module parent.

## L'encapsulation en action

Essayer de lire le champ privé depuis l'extérieur est refusé :

```rust
mod geometrie {
    pub struct Cercle {
        rayon: f64,
    }

    impl Cercle {
        pub fn new(rayon: f64) -> Cercle {
            Cercle { rayon }
        }
    }
}

fn main() {
    let c = geometrie::Cercle::new(2.0);
    println!("{}", c.rayon);
}
```

```text
error[E0616]: field `rayon` of struct `Cercle` is private
  --> src/main.rs:14:22
   |
14 |     println!("{}", c.rayon);
   |                      ^^^^^ private field
   |
error: aborting due to 1 previous error
```

Cela vous permet de garantir des **invariants** : si `Cercle::new` refusait un rayon négatif, personne ne pourrait contourner cette règle en modifiant le champ directement.

## Les chemins et `use`

| Chemin | Signification |
|---|---|
| `crate::geometrie::Cercle` | chemin absolu depuis la racine de votre projet (le *crate*) |
| `self::outils::plus_grand` | relatif au module courant |
| `super::Cercle` | relatif au module parent |
| `std::collections::HashMap` | un élément de la bibliothèque standard |

Quelques formes de `use` : `use std::collections::{HashMap, HashSet};` (regroupement), `use std::fmt::Result as FmtResult;` (renommage), `use geometrie::*;` (tout importer : à éviter, sauf dans les tests).

## Plusieurs fichiers

Quand un module grossit, on le déplace dans **son propre fichier**. La déclaration `mod geometrie;` (avec un point-virgule, sans accolades) dans `src/main.rs` indique à Rust de chercher le code dans `src/geometrie.rs` (ou `src/geometrie/mod.rs`) :

```text
mon_projet/
├── Cargo.toml
└── src/
    ├── main.rs        <- contient « mod geometrie; » puis le code principal
    └── geometrie.rs   <- le contenu du module, sans l'enveloppe mod { }
```

Dans le fichier `geometrie.rs`, on écrit directement les éléments (`pub struct Cercle …`). Un projet peut aussi être découpé en `main.rs` (le programme) et `lib.rs` (une bibliothèque réutilisable et testable) : c'est l'organisation recommandée dès que le projet dépasse quelques centaines de lignes.

## Écrire des tests

Rust intègre le test dans l'outil : pas de bibliothèque à installer. Une fonction marquée `#[test]` est un test ; elle réussit si elle se termine **sans panic**. Par convention, les tests unitaires vivent dans un module `tests` placé en bas du fichier, annoté `#[cfg(test)]` (compilé uniquement pour `cargo test`).

```rust
pub fn est_palindrome(texte: &str) -> bool {
    let lettres: Vec<char> = texte
        .chars()
        .filter(|c| c.is_alphanumeric())
        .flat_map(|c| c.to_lowercase())
        .collect();
    lettres.iter().eq(lettres.iter().rev())
}

pub fn diviser(a: i32, b: i32) -> Result<i32, String> {
    if b == 0 {
        Err(String::from("division par zéro"))
    } else {
        Ok(a / b)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn mot_palindrome() {
        assert!(est_palindrome("Kayak"));
    }

    #[test]
    fn phrase_avec_espaces() {
        assert!(est_palindrome("Esope reste ici et se repose"));
    }

    #[test]
    fn mot_ordinaire() {
        assert!(!est_palindrome("Rust"));
    }

    #[test]
    fn division_normale() {
        assert_eq!(diviser(10, 2), Ok(5));
    }

    #[test]
    fn division_par_zero() {
        assert_eq!(diviser(1, 0), Err(String::from("division par zéro")));
    }

    #[test]
    #[should_panic(expected = "index out of bounds")]
    fn indice_hors_limites() {
        let v = vec![1, 2, 3];
        let i = 7;
        let _valeur = v[i];
    }
}
```

Ce fichier est le `src/lib.rs` d'un petit projet `outils`. On lance les tests avec :

```bash
cargo test
```

```text
running 6 tests
test tests::division_normale ... ok
test tests::division_par_zero ... ok
test tests::mot_ordinaire ... ok
test tests::mot_palindrome ... ok
test tests::phrase_avec_espaces ... ok
test tests::indice_hors_limites - should panic ... ok

test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.11s
```

(Cargo affiche aussi des lignes de compilation, et un bloc `Doc-tests` pour les exemples contenus dans la documentation ; la durée varie d'une exécution à l'autre.)

Les macros d'assertion à connaître :

| Macro | Vérifie |
|---|---|
| `assert!(condition)` | que la condition est vraie |
| `assert_eq!(a, b)` | que `a == b` (et affiche les deux valeurs en cas d'écart) |
| `assert_ne!(a, b)` | que `a != b` |
| `#[should_panic(expected = "…")]` | que le test **doit** paniquer avec ce message |

## Lire l'échec d'un test

Quand une assertion échoue, le test est marqué `FAILED` et Cargo affiche les deux valeurs :

```text
running 1 test
test echec::addition ... FAILED

failures:

---- echec::addition stdout ----

thread 'echec::addition' (598) panicked at src/lib.rs:60:9:
assertion `left == right` failed
  left: 4
 right: 5

failures:
    echec::addition

test result: FAILED. 0 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

`left` est la valeur calculée, `right` la valeur attendue (selon l'ordre dans lequel vous les avez écrites). Plusieurs options pratiques : `cargo test nom` ne lance que les tests dont le nom contient `nom` ; `cargo test -- --nocapture` affiche aussi les `println!` des tests réussis.

## Les autres niveaux de tests

- Les **tests d'intégration** vivent dans un dossier `tests/` à côté de `src/` : chaque fichier est compilé comme un programme externe qui n'utilise que l'API **publique** de votre bibliothèque.
- Les **tests de documentation** : les exemples de code placés dans les commentaires `///` sont compilés et exécutés par `cargo test` ; ils garantissent que votre documentation ne ment pas.

> Écrivez vos tests au fil de l'eau, en particulier pour les fonctions qui analysent du texte ou qui calculent : ce sont celles où l'on se trompe le plus souvent d'une unité.

## À retenir

- `mod nom { … }` crée un module ; tout y est privé par défaut, `pub` rend un élément visible.
- Un champ privé garantit les invariants : on expose des méthodes plutôt que les champs.
- `use` crée des raccourcis ; `crate::`, `self::` et `super::` désignent les chemins ; `mod nom;` charge un fichier.
- `#[test]` + `#[cfg(test)] mod tests` + `cargo test` : tests intégrés à Rust.
- `assert!`, `assert_eq!`, `assert_ne!` et `#[should_panic]` couvrent la plupart des besoins.

## Exercices

### Exercice 1 — Écrire ses tests

Écrivez une fonction `max_de_trois(a: i32, b: i32, c: i32) -> i32` et trois tests : le maximum en premier, au milieu, et un cas d'égalité.

```solution-rust
pub fn max_de_trois(a: i32, b: i32, c: i32) -> i32 {
    let mut max = a;
    if b > max {
        max = b;
    }
    if c > max {
        max = c;
    }
    max
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn maximum_en_premier() {
        assert_eq!(max_de_trois(9, 2, 5), 9);
    }

    #[test]
    fn maximum_au_milieu() {
        assert_eq!(max_de_trois(1, 8, 3), 8);
    }

    #[test]
    fn egalite() {
        assert_eq!(max_de_trois(4, 4, 4), 4);
    }
}
```

Ce code se place dans `src/lib.rs` ; `cargo test` doit afficher 3 tests réussis.

### Exercice 2 — Visibilité

Dans un module `banque`, la structure `Compte` a un champ `solde` privé. Comment permettre aux autres modules de **lire** le solde, mais pas de le modifier librement ? Pourquoi est-ce utile ?

```solution-text
On ajoute une méthode publique en lecture : pub fn solde(&self) -> f64 { self.solde }, et des méthodes
publiques de modification qui contrôlent les règles (deposer, retirer refusant un solde négatif). Les autres
modules ne peuvent alors pas écrire compte.solde = -1000.0 : l'invariant « le solde reste cohérent » est
garanti par le module banque seul.
```

### Exercice 3 — Test d'un cas d'erreur

Écrivez un test qui vérifie que `diviser(5, 0)` renvoie bien une erreur, en utilisant `assert!` et la méthode `is_err()` de `Result`.

```solution-rust
pub fn diviser(a: i32, b: i32) -> Result<i32, String> {
    if b == 0 {
        Err(String::from("division par zéro"))
    } else {
        Ok(a / b)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn division_par_zero_est_une_erreur() {
        assert!(diviser(5, 0).is_err());
    }
}
```
"""

M5_L3 = r"""
## Le projet : `bulletin`, un outil en ligne de commande

Vous allez réaliser un petit outil, `bulletin`, qui lit un fichier de notes et produit des statistiques. Il mobilise presque toute la formation : structures, enums, `match`, `Option` et `Result`, collections, itérateurs, closures, traits (`Display`, `From`), gestion d'erreurs, modules de tests.

Le fichier d'entrée contient une ligne par élève, au format `nom;note` ; les lignes vides et les commentaires commençant par `#` sont ignorés, et la virgule décimale est acceptée :

```text
# Contrôle de Rust — groupe B
Amina;15,5
Lucas;9
Sofia;17
Karim;12
Emma;10,5
Hugo;7,5
```

Enregistrez-le sous le nom `classe.txt`. L'outil offre quatre commandes : `stats`, `classement`, `cherche` et `aide`.

## Préparer le projet

```bash
cargo new bulletin
cd bulletin
```

Dans `Cargo.toml`, aucune dépendance : la bibliothèque standard suffit. Tout le code ci-dessous va dans `src/main.rs`.

## Le plan du programme

1. **Modéliser** les données : `Eleve`, `Commande`, `Erreur` ;
2. **Analyser** les arguments de la ligne de commande et les lignes du fichier, sans jamais paniquer : tout passe par des `Result` ;
3. **Calculer** : statistiques, classement, recherche ;
4. **Assembler** dans `main`, qui affiche le résultat ou l'erreur, avec un code de sortie adapté ;
5. **Tester** les fonctions pures.

Une idée directrice : la **logique** (analyse, calculs) est dans des fonctions qui **renvoient du texte ou un `Result`** ; seul `main` affiche quelque chose. Cela rend le code facile à tester.

## Le programme complet

```rust
use std::collections::HashMap;
use std::env;
use std::fmt;
use std::fs;
use std::io;
use std::process::ExitCode;

const AIDE: &str = "Usage : bulletin <commande> <fichier> [options]

Commandes :
  stats <fichier>             statistiques de la classe
  classement <fichier>        élèves triés par note décroissante
  cherche <fichier> <nom>     note d'un élève
  aide                        affiche ce message";

/// Une ligne valide du fichier : « nom;note ».
#[derive(Debug, Clone, PartialEq)]
struct Eleve {
    nom: String,
    note: f64,
}

/// Les actions possibles, obtenues à partir des arguments.
#[derive(Debug, PartialEq)]
enum Commande {
    Stats(String),
    Classement(String),
    Cherche(String, String),
    Aide,
}

/// Toutes les erreurs que l'outil peut rencontrer.
#[derive(Debug)]
enum Erreur {
    Usage(String),
    Fichier(io::Error),
    Ligne { numero: usize, message: String },
    Introuvable(String),
    Vide,
}

impl fmt::Display for Erreur {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            Erreur::Usage(msg) => write!(f, "{msg} (tapez « bulletin aide »)"),
            Erreur::Fichier(e) => write!(f, "lecture du fichier impossible : {e}"),
            Erreur::Ligne { numero, message } => write!(f, "ligne {numero} : {message}"),
            Erreur::Introuvable(nom) => write!(f, "aucun élève nommé « {nom} »"),
            Erreur::Vide => write!(f, "le fichier ne contient aucun élève"),
        }
    }
}

impl std::error::Error for Erreur {}

impl From<io::Error> for Erreur {
    fn from(e: io::Error) -> Self {
        Erreur::Fichier(e)
    }
}

fn analyser_arguments(args: &[String]) -> Result<Commande, Erreur> {
    let fichier = |i: usize| {
        args.get(i)
            .cloned()
            .ok_or_else(|| Erreur::Usage(String::from("fichier manquant")))
    };
    match args.first().map(|s| s.as_str()) {
        None | Some("aide") => Ok(Commande::Aide),
        Some("stats") => Ok(Commande::Stats(fichier(1)?)),
        Some("classement") => Ok(Commande::Classement(fichier(1)?)),
        Some("cherche") => {
            let f = fichier(1)?;
            let nom = args
                .get(2)
                .cloned()
                .ok_or_else(|| Erreur::Usage(String::from("nom manquant")))?;
            Ok(Commande::Cherche(f, nom))
        }
        Some(autre) => Err(Erreur::Usage(format!("commande inconnue « {autre} »"))),
    }
}

fn analyser_ligne(numero: usize, ligne: &str) -> Result<Eleve, Erreur> {
    let erreur = |message: &str| Erreur::Ligne { numero, message: message.to_string() };
    let (nom, note) = ligne.split_once(';').ok_or_else(|| erreur("séparateur « ; » absent"))?;
    let nom = nom.trim();
    if nom.is_empty() {
        return Err(erreur("nom vide"));
    }
    let note: f64 = note
        .trim()
        .replace(',', ".")
        .parse()
        .map_err(|_| erreur("note illisible"))?;
    if !(0.0..=20.0).contains(&note) {
        return Err(erreur("note hors de l'intervalle 0 à 20"));
    }
    Ok(Eleve { nom: nom.to_string(), note })
}

fn analyser_contenu(contenu: &str) -> Result<Vec<Eleve>, Erreur> {
    let mut eleves = Vec::new();
    for (i, ligne) in contenu.lines().enumerate() {
        let ligne = ligne.trim();
        if ligne.is_empty() || ligne.starts_with('#') {
            continue;
        }
        eleves.push(analyser_ligne(i + 1, ligne)?);
    }
    if eleves.is_empty() {
        return Err(Erreur::Vide);
    }
    Ok(eleves)
}

fn charger(chemin: &str) -> Result<Vec<Eleve>, Erreur> {
    let contenu = fs::read_to_string(chemin)?;
    analyser_contenu(&contenu)
}

fn mention(note: f64) -> &'static str {
    match note {
        n if n >= 16.0 => "très bien",
        n if n >= 14.0 => "bien",
        n if n >= 12.0 => "assez bien",
        n if n >= 10.0 => "passable",
        _ => "non admis",
    }
}

fn statistiques(eleves: &[Eleve]) -> String {
    let notes: Vec<f64> = eleves.iter().map(|e| e.note).collect();
    let moyenne = notes.iter().sum::<f64>() / notes.len() as f64;
    let min = notes.iter().cloned().fold(f64::INFINITY, f64::min);
    let max = notes.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
    let admis = notes.iter().filter(|&&n| n >= 10.0).count();
    let mut par_mention: HashMap<&str, usize> = HashMap::new();
    for e in eleves {
        *par_mention.entry(mention(e.note)).or_insert(0) += 1;
    }
    let mut lignes = vec![
        format!("Élèves  : {}", notes.len()),
        format!("Moyenne : {moyenne:.2}"),
        format!("Minimum : {min:.1}"),
        format!("Maximum : {max:.1}"),
        format!("Admis   : {admis}/{}", notes.len()),
    ];
    for m in ["très bien", "bien", "assez bien", "passable", "non admis"] {
        if let Some(n) = par_mention.get(m) {
            lignes.push(format!("  {m:<11} {n}"));
        }
    }
    lignes.join("\n")
}

fn classement(eleves: &[Eleve]) -> String {
    let mut tries = eleves.to_vec();
    tries.sort_by(|a, b| b.note.total_cmp(&a.note).then_with(|| a.nom.cmp(&b.nom)));
    tries
        .iter()
        .enumerate()
        .map(|(i, e)| format!("{:>2}. {:<10} {:>5.1}  {}", i + 1, e.nom, e.note, mention(e.note)))
        .collect::<Vec<_>>()
        .join("\n")
}

fn chercher(eleves: &[Eleve], nom: &str) -> Result<String, Erreur> {
    eleves
        .iter()
        .find(|e| e.nom.to_lowercase() == nom.to_lowercase())
        .map(|e| format!("{} : {:.1} ({})", e.nom, e.note, mention(e.note)))
        .ok_or_else(|| Erreur::Introuvable(nom.to_string()))
}

fn executer(commande: Commande) -> Result<String, Erreur> {
    match commande {
        Commande::Aide => Ok(AIDE.to_string()),
        Commande::Stats(f) => Ok(statistiques(&charger(&f)?)),
        Commande::Classement(f) => Ok(classement(&charger(&f)?)),
        Commande::Cherche(f, nom) => chercher(&charger(&f)?, &nom),
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    match analyser_arguments(&args).and_then(executer) {
        Ok(texte) => {
            println!("{texte}");
            ExitCode::SUCCESS
        }
        Err(e) => {
            eprintln!("erreur : {e}");
            ExitCode::FAILURE
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn ligne_valide() {
        let e = analyser_ligne(1, "Amina ; 15,5").unwrap();
        assert_eq!(e, Eleve { nom: String::from("Amina"), note: 15.5 });
    }

    #[test]
    fn ligne_sans_separateur() {
        assert!(analyser_ligne(3, "Lucas 12").is_err());
    }

    #[test]
    fn note_hors_limites() {
        let err = analyser_ligne(2, "Karim;21").unwrap_err();
        assert_eq!(err.to_string(), "ligne 2 : note hors de l'intervalle 0 à 20");
    }

    #[test]
    fn commentaires_et_lignes_vides_ignores() {
        let eleves = analyser_contenu("# classe\n\nAmina;15\nLucas;9\n").unwrap();
        assert_eq!(eleves.len(), 2);
    }

    #[test]
    fn arguments() {
        let args = vec![String::from("cherche"), String::from("a.txt"), String::from("Lucas")];
        assert_eq!(
            analyser_arguments(&args).unwrap(),
            Commande::Cherche(String::from("a.txt"), String::from("Lucas"))
        );
        assert!(analyser_arguments(&[String::from("supprimer")]).is_err());
    }

    #[test]
    fn mentions() {
        assert_eq!(mention(16.0), "très bien");
        assert_eq!(mention(9.99), "non admis");
    }
}
```

Exécuté sans argument, le programme affiche l'aide (`aide` est la commande par défaut) :

```text
Usage : bulletin <commande> <fichier> [options]

Commandes :
  stats <fichier>             statistiques de la classe
  classement <fichier>        élèves triés par note décroissante
  cherche <fichier> <nom>     note d'un élève
  aide                        affiche ce message
```

## Utiliser l'outil

Les arguments placés après `--` sont transmis à votre programme (`-q` supprime les lignes de compilation de Cargo). Voici les sorties obtenues avec le fichier `classe.txt` ci-dessus :

```bash
cargo run -q -- stats classe.txt
```

```text
Élèves  : 6
Moyenne : 11.92
Minimum : 7.5
Maximum : 17.0
Admis   : 4/6
  très bien   1
  bien        1
  assez bien  1
  passable    1
  non admis   2
```

```bash
cargo run -q -- classement classe.txt
```

```text
 1. Sofia       17.0  très bien
 2. Amina       15.5  bien
 3. Karim       12.0  assez bien
 4. Emma        10.5  passable
 5. Lucas        9.0  non admis
 6. Hugo         7.5  non admis
```

```bash
cargo run -q -- cherche classe.txt sofia
```

```text
Sofia : 17.0 (très bien)
```

Les erreurs sont écrites sur la sortie d'erreur, avec un code de sortie 1 ; chaque message est écrit pour être compris par l'utilisateur :

```text
$ cargo run -q -- cherche classe.txt Zoe
erreur : aucun élève nommé « Zoe »
$ cargo run -q -- stats absent.txt
erreur : lecture du fichier impossible : No such file or directory (os error 2)
$ cargo run -q -- supprimer x
erreur : commande inconnue « supprimer » (tapez « bulletin aide »)
$ cargo run -q -- stats
erreur : fichier manquant (tapez « bulletin aide »)
```

Avec un fichier dont la deuxième ligne est `Lucas;douze`, l'outil répond `erreur : ligne 2 : note illisible`. Enfin, `cargo test` exécute les six tests du module `tests` (analyse d'une ligne valide, séparateur absent, note hors limites, commentaires ignorés, analyse des arguments, mentions).

## Ce que le projet vous a fait pratiquer

| Notion | Où la retrouver dans le code |
|---|---|
| Structures et enums | `Eleve`, `Commande`, `Erreur` |
| `match` exhaustif, gardes | `analyser_arguments`, `mention`, `executer` |
| `Option` / `Result` et `?` | `analyser_ligne`, `charger`, `chercher` |
| Traits `Display`, `From`, `Error` | `impl fmt::Display for Erreur`, `impl From<io::Error>` |
| Collections et itérateurs | `HashMap` des mentions, `map`/`filter`/`fold`, `sort_by` |
| Closures | `fichier`, `erreur`, les comparateurs de tri |
| Emprunt de tranches | `&[Eleve]`, `&str` en paramètres |
| Tests | module `tests` avec `assert_eq!` |

## Pour aller plus loin

- Ajoutez une commande `moyenne-ponderee` : un deuxième champ `coefficient` dans le fichier (`nom;note;coefficient`), à lire avec `split(';')`.
- Écrivez le résultat dans un fichier avec `fs::write` plutôt que de l'afficher.
- Déplacez l'analyse dans un module `analyse` (`src/analyse.rs`) : quels éléments devez-vous rendre `pub` ?
- Remplacez l'analyse manuelle des arguments par une bibliothèque spécialisée : vous découvrirez alors le mécanisme des dépendances de `Cargo.toml` (hors du périmètre de cette formation).

> **Bonne pratique à retenir** : séparer la logique (fonctions pures, testables) des effets de bord (lecture de fichier, affichage). C'est ce qui rend ce programme simple à tester et à faire évoluer.

## À retenir

- Un outil en ligne de commande lit `env::args()`, renvoie des `Result` et laisse `main` afficher les erreurs avec un code de sortie (`ExitCode`).
- Modélisez les cas avec des enums (`Commande`, `Erreur`) : le compilateur vérifie que tout est traité.
- Gardez la logique dans des fonctions pures qui renvoient des valeurs, testables sans fichier ni terminal.
- Combinez structures, itérateurs, closures et traits : c'est le style « Rust idiomatique ».
- `cargo run -- arguments`, `cargo test` et `cargo clippy` forment votre boucle de travail quotidienne.
"""

QUIZ_M3 = [
    ("single", "Comment modifier le champ age d'une structure Etudiant ?", None,
     ["Déclarer seulement le champ age avec mut", "Déclarer l'instance entière avec let mut", "Utiliser une méthode set_age générée automatiquement", "C'est impossible : les structures sont immuables"], [1],
     "La mutabilité s'applique à l'instance entière : let mut e = Etudiant { … } autorise e.age += 1. On ne peut pas rendre mutable un seul champ."),
    ("single", "Que signifie le paramètre &mut self dans une méthode ?", None,
     ["La méthode prend possession de l'instance", "La méthode emprunte l'instance en lecture seule", "La méthode est une fonction associée sans instance", "La méthode emprunte l'instance en écriture"], [3],
     "&mut self emprunte l'instance de façon modifiable ; &self emprunte en lecture, self prend possession. Une fonction associée n'a pas de self."),
    ("single", "Comment appelle-t-on la fonction associée new d'un type Rectangle ?", None,
     ["Rectangle::new(3.0, 4.0)", "Rectangle.new(3.0, 4.0)", "new Rectangle(3.0, 4.0)", "r.new(3.0, 4.0)"], [0],
     "Les fonctions associées (sans self) s'appellent avec :: sur le nom du type. Il n'existe pas de mot-clé new en Rust."),
    ("single", "Que fait #[derive(Debug)] au-dessus d'une structure ?", None,
     ["Il active un mode de débogage du compilateur", "Il empêche la structure d'être modifiée", "Il génère le code permettant d'afficher la valeur avec {:?}", "Il convertit la structure en texte JSON"], [2],
     "derive(Debug) génère automatiquement l'implémentation du trait Debug, ce qui permet d'utiliser {:?} et {:#?} pour inspecter la valeur."),
    ("single", "Que se passe-t-il à la compilation de ce match ?", "enum Etat { Actif, Inactif, Suspendu }\nfn f(e: Etat) -> u8 {\n    match e {\n        Etat::Actif => 1,\n        Etat::Inactif => 0,\n    }\n}",
     ["Rien : la variante manquante renvoie 0", "Le programme panique à l'exécution", "Avertissement seulement", "Erreur : motif Etat::Suspendu non couvert"], [3],
     "Un match doit être exhaustif : l'oubli de Suspendu provoque l'erreur E0004 à la compilation, avant même l'exécution."),
    ("single", "Quelle ligne d'un match filtre les entiers de 12 à 17 inclus ?", None,
     ["12..17 =>", "12..=17 =>", "12...17 =>", "12 to 17 =>"], [1],
     "L'intervalle inclusif s'écrit 12..=17 ; 12..17 exclut la borne de fin. La syntaxe 12...17 n'est plus acceptée dans les motifs modernes."),
    ("single", "Que représente Option<i32> ?", None,
     ["Soit un i32 enveloppé dans Some, soit None", "Un entier, éventuellement nul (null)", "Un entier qui peut déclencher une exception", "Un pointeur vers un i32"], [0],
     "Option<T> est une enum à deux variantes : Some(T) pour une valeur présente, None pour l'absence. Rust n'a pas de null."),
    ("multiple", "Quelles méthodes permettent de gérer un Option sans risque de panic ?", None,
     ["unwrap_or", "unwrap", "map", "is_none"], [0, 2, 3],
     "unwrap_or fournit une valeur par défaut, map transforme la valeur éventuelle et is_none teste l'absence : aucune ne panique. unwrap panique sur None."),
    ("single", "Que fait l'opérateur ? appliqué à un Result ?", None,
     ["Il renvoie l'erreur à l'appelant si c'est un Err, sinon donne la valeur Ok", "Il ignore l'erreur et continue", "Il convertit l'erreur en panic", "Il transforme le Result en Option"], [0],
     "Si c'est Ok(v), ? donne v ; si c'est Err(e), il quitte immédiatement la fonction en renvoyant l'erreur. La fonction doit donc renvoyer un Result compatible."),
    ("true_false", "Dans une méthode, utiliser v.get(10) sur un vecteur de 3 éléments provoque un panic.", None,
     ["Vrai", "Faux"], [1],
     "get renvoie None quand l'indice est hors limites. C'est l'indexation directe v[10] qui provoque un panic."),
]

QUIZ_M4 = [
    ("single", "Que se passe-t-il après la boucle for x in v { … } si v est un Vec<String> ?", None,
     ["v est toujours utilisable", "v est vidé mais reste utilisable", "v a été consommé : l'utiliser ensuite est une erreur", "Les éléments sont copiés"], [2],
     "for x in v appelle into_iter(), qui prend possession du vecteur. Pour le garder, il faut parcourir &v."),
    ("single", "Quelle méthode de HashMap n'insère une valeur que si la clé est absente ?", None,
     ["entry(clé).or_insert(valeur)", "insert", "get_mut", "replace"], [0],
     "insert remplace la valeur existante ; entry(clé).or_insert(valeur) ne fait rien si la clé existe déjà, ce qui sert notamment à compter."),
    ("single", "Pourquoi trie-t-on les paires dans un Vec avant d'afficher le contenu d'une HashMap ?", None,
     ["Parce que HashMap ne peut pas être affichée", "Parce que HashMap interdit la lecture", "Parce que les clés sont toujours dupliquées", "Parce que l'ordre de parcours d'une HashMap n'est pas garanti"], [3],
     "L'ordre d'itération d'une HashMap est non spécifié et peut changer d'une exécution à l'autre ; trier donne une sortie reproductible (ou on utilise BTreeMap)."),
    ("single", "Que vaut résultat ?", "let v = vec![1, 2, 3, 4];\nlet resultat: Vec<i32> = v.iter().filter(|&&n| n % 2 == 0).map(|n| n * 10).collect();",
     ["[10, 20, 30, 40]", "[20, 40]", "[2, 4]", "[20, 40, 60, 80]"], [1],
     "filter garde 2 et 4, puis map les multiplie par 10 : [20, 40]."),
    ("single", "Que fait le mot-clé move devant une closure ?", None,
     ["Il force la closure à prendre possession des variables capturées", "Il déplace la closure sur le tas", "Il rend la closure plus rapide", "Il interdit à la closure de modifier ses captures"], [0],
     "move fait déplacer (ou copier) les variables capturées dans la closure au lieu de les emprunter ; nécessaire quand la closure survit à la fonction qui l'a créée."),
    ("multiple", "Quelles affirmations sur les itérateurs sont exactes ?", None,
     ["map et filter sont paresseux : rien ne s'exécute sans consommateur", "collect rassemble les valeurs dans une collection", "iter() consomme la collection", "sum, count et fold sont des consommateurs"], [0, 1, 3],
     "iter() emprunte la collection (c'est into_iter() qui la consomme). Les trois autres affirmations sont exactes."),
    ("single", "Que signifie fn plus_grand<T: PartialOrd + Copy>(v: &[T]) -> T ?", None,
     ["T doit être un nombre entier", "T peut être n'importe quel type qui se compare et se copie", "La fonction ne marche que pour f64", "T est une référence"], [1],
     "La contrainte PartialOrd + Copy exige un type comparable avec < et > et copiable ; entiers, flottants et caractères conviennent."),
    ("single", "À quoi sert Box<dyn Animal> dans un Vec<Box<dyn Animal>> ?", None,
     ["À rendre les animaux immuables", "À copier les animaux", "À ranger ensemble des types différents qui implémentent le trait Animal", "À éviter d'écrire le trait"], [2],
     "dyn Trait permet le dispatch dynamique : la collection peut contenir des types distincts ayant le même trait ; Box les place sur le tas car leur taille varie."),
    ("single", "Quel trait faut-il implémenter à la main pour utiliser {} avec un type personnalisé ?", None,
     ["Display", "Clone", "Debug", "Default"], [0],
     "Display définit l'affichage pour l'utilisateur et ne peut pas être dérivé ; Debug, Clone et Default se dérivent avec #[derive]."),
    ("true_false", "Les génériques de Rust ont un coût à l'exécution car le type est examiné à chaque appel.", None,
     ["Vrai", "Faux"], [1],
     "Le compilateur génère une version spécialisée pour chaque type utilisé (monomorphisation) : il n'y a pas de coût supplémentaire à l'exécution."),
]

QUIZ_M5 = [
    ("single", "Quand utiliser panic! plutôt que Result ?", None,
     ["Quand l'utilisateur saisit une donnée invalide", "Quand le fichier demandé n'existe pas", "Toujours, pour simplifier le code", "Quand le programme est dans un état qui ne devrait jamais exister (bogue)"], [3],
     "Le panic signale un bogue du programme. Les échecs attendus (saisie, fichier, réseau) se représentent avec Result pour être traités proprement."),
    ("single", "Quel type de retour est obligatoire pour pouvoir utiliser ? dans une fonction ?", None,
     ["Aucun, ? fonctionne partout", "Un Result ou un Option (compatible avec l'erreur propagée)", "Toujours Box<dyn Error>", "Une String"], [1],
     "? renvoie l'erreur à l'appelant : la fonction doit donc avoir un type de retour capable de la porter, comme Result ou Option (erreur E0277 sinon)."),
    ("single", "À quoi sert l'implémentation de From<ParseIntError> pour une enum d'erreurs ?", None,
     ["À permettre à ? de convertir automatiquement l'erreur", "À afficher l'erreur en couleur", "À interdire les erreurs de conversion", "À créer un nouveau type d'entier"], [0],
     "Quand ? rencontre un Err, il appelle From::from pour convertir l'erreur vers le type d'erreur de la fonction : on n'écrit plus de map_err partout."),
    ("single", "Que fait return Err(\"total trop grand\".into()) dans une fonction renvoyant Result<i32, Box<dyn Error>> ?", None,
     ["Il provoque un panic", "Il affiche le texte", "Il convertit le texte en Box<dyn Error> et renvoie l'erreur", "Il ne compile pas"], [2],
     "into() convertit le texte en erreur boîte (Box<dyn Error>) ; return Err(…) renvoie ensuite cette erreur à l'appelant."),
    ("single", "Qu'est-ce qui est visible par défaut dans un module Rust ?", None,
     ["Tout est public", "Seulement les structures", "Seulement les fonctions", "Rien : tout est privé tant que pub n'est pas ajouté"], [3],
     "Les éléments d'un module sont privés par défaut ; pub les rend visibles de l'extérieur. Un champ de structure suit la même règle."),
    ("single", "Quel attribut place-t-on sur un module de tests unitaires pour qu'il ne soit compilé que par cargo test ?", None,
     ["#[cfg(test)]", "#[test]", "#[derive(Test)]", "#[only(test)]"], [0],
     "#[cfg(test)] compile le module uniquement pour cargo test ; #[test] marque chaque fonction de test à l'intérieur."),
    ("single", "Que vérifie assert_eq!(a, b) ?", None,
     ["Que a et b ont le même type seulement", "Que a == b ; sinon il panique en affichant les deux valeurs", "Que a est strictement supérieur à b", "Que a et b sont des références"], [1],
     "assert_eq! panique si les deux valeurs diffèrent et affiche left et right, ce qui aide à comprendre l'écart."),
    ("multiple", "Quelles commandes Cargo sont correctes ?", None,
     ["cargo check vérifie que le code compile sans produire d'exécutable", "cargo test lance les tests", "cargo run -- stats a.txt transmet stats et a.txt au programme", "cargo build --release produit une version non optimisée"], [0, 1, 2],
     "--release produit une version optimisée (dans target/release), pas une version non optimisée. Les trois autres commandes sont correctes."),
    ("single", "Quel est l'intérêt de garder la logique dans des fonctions qui renvoient des valeurs plutôt que d'afficher directement ?", None,
     ["Le code compile plus vite", "println! est interdit hors de main", "Ces fonctions se testent facilement, sans fichier ni terminal", "Cela supprime les erreurs"], [2],
     "Une fonction pure (entrées → sortie) se teste avec assert_eq! ; l'affichage et les entrées-sorties restent dans main, ce qui sépare les responsabilités."),
    ("true_false", "Si main renvoie Err(e), le programme se termine avec un code de sortie non nul.", None,
     ["Vrai", "Faux"], [0],
     "Quand main renvoie Result et que l'erreur est un Err, Rust l'affiche sur la sortie d'erreur (format Debug) et termine le programme avec un code d'échec."),
]
