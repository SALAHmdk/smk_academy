"""Contenu de la formation « C++ pour débutants » (SMK Academy).

Blocs ```cpp pour le code, ```text pour la sortie du programme, ```solution-cpp pour les corrections.
Chaque bloc ```cpp ou ```solution-cpp suivi d'un bloc ```text est compilé (g++ -std=c++20 -Wall),
exécuté et sa sortie comparée au bloc ```text par scripts/check_code_blocks.py.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("cpp_debutant_m3_m5", _Path(__file__).with_name("cpp_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "cpp-debutant",
    "title": "C++ pour débutants",
    "subtitle": "Programmation objet et performances.",
    "description": (
        "C++ est un langage compilé qui associe la performance du C à des outils de haut niveau : classes, "
        "bibliothèque standard, gestion automatique des ressources. Cette formation présente le C++ moderne "
        "(C++20) : entrées-sorties, fonctions et références, classes et RAII, pointeurs intelligents, conteneurs, "
        "algorithmes et lambdas, puis héritage et polymorphisme. Chaque leçon propose des programmes complets "
        "compilés et exécutés, des exercices corrigés, et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Programmation",
    "category_slug": "programmation",
    "topic": "C++",
    "cover_label": "C++",
    "level": "intermediaire",
    "duration_minutes": 900,
    "objectives": [
        "Écrire des classes en C++",
        "Utiliser la bibliothèque standard",
        "Gérer les ressources avec RAII",
    ],
    "prerequisites": ["Notions de C conseillées"],
    "status": "published",
    "is_premium": False,
    "position": 15,
}

# ---------------------------------------------------------------------------
# Module 1 — Bases et entrées-sorties
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que C++ ?

C++ est un langage de programmation **compilé**, conçu par Bjarne Stroustrup à partir du début des années 1980 comme une extension du langage C. Il reprend la syntaxe et l'efficacité du C, et y ajoute des outils pour organiser de gros programmes : **classes**, **surcharge de fonctions**, **modèles** (*templates*) et une riche **bibliothèque standard**.

On le retrouve partout où la performance compte : moteurs de jeux vidéo, navigateurs web, logiciels de création, systèmes embarqués, calcul scientifique, bases de données.

Le langage est normalisé par l'ISO et évolue par versions : C++98, puis **C++11**, qui a profondément modernisé le langage, puis C++14, C++17, C++20 et C++23. Cette formation utilise **C++20** et enseigne le style « moderne » : pas de gestion manuelle de la mémoire quand on peut l'éviter, et un usage systématique de la bibliothèque standard.

> Si vous connaissez le C, vous serez en terrain connu pour les conditions, les boucles et les types de base. Mais attention : du « C compilé avec un compilateur C++ » n'est pas du bon C++. Nous verrons au fil des leçons comment remplacer `printf`, `malloc` ou les tableaux bruts par des outils plus sûrs.

## Compiler, puis exécuter

Un programme C++ est un fichier texte (extension `.cpp`). Le **compilateur** le traduit en un **exécutable**, un fichier directement compris par le processeur. Avec le compilateur libre **g++** (projet GCC) :

```bash
g++ -std=c++20 -Wall -Wextra -o bonjour bonjour.cpp
./bonjour
```

| Option | Rôle |
|---|---|
| `-std=c++20` | utiliser la norme C++20 |
| `-Wall -Wextra` | activer de nombreux **avertissements** (*warnings*) |
| `-o bonjour` | nommer l'exécutable produit |

Sous Windows, vous pouvez utiliser Visual Studio (compilateur MSVC) ou une distribution de g++ comme MinGW ; sous macOS, `clang++` s'utilise avec les mêmes options. Des sites comme Compiler Explorer permettent aussi d'essayer du code dans le navigateur.

## Votre premier programme

```cpp
#include <iostream>

int main() {
    std::cout << "Bonjour, SMK Academy !\n";
    return 0;
}
```

```text
Bonjour, SMK Academy !
```

Décortiquons-le ligne par ligne :

- `#include <iostream>` inclut la partie de la bibliothèque standard consacrée aux **flux d'entrée-sortie** (*input/output stream*) ;
- `int main()` est la **fonction principale** : l'exécution commence toujours ici ;
- `std::cout` est la **sortie standard** (la console). L'opérateur `<<` y « envoie » une valeur ;
- `"\n"` est un retour à la ligne ;
- `return 0;` indique au système que le programme s'est bien terminé. Dans `main`, et seulement là, cette ligne est facultative : sans `return`, `main` renvoie 0.

## L'espace de noms `std`

Tous les éléments de la bibliothèque standard sont rangés dans l'**espace de noms** (*namespace*) `std`. Le préfixe `std::` évite les conflits de noms entre votre code et la bibliothèque.

Vous verrez souvent `using namespace std;` dans des exemples en ligne, pour ne plus écrire `std::`. Nous ne le ferons pas : dans un vrai projet, cette ligne importe des centaines de noms et peut provoquer des conflits difficiles à comprendre. Écrire `std::cout` est un peu plus long, mais toujours clair.

## Enchaîner les affichages

L'opérateur `<<` s'enchaîne, et accepte du texte comme des nombres ou des calculs :

```cpp
#include <iostream>

int main() {
    std::cout << "2 + 3 = " << 2 + 3 << '\n';
    std::cout << "Prix : " << 19.9 << " euros" << '\n';
    std::cout << "Ligne 1" << std::endl;
    std::cout << "Ligne 2" << std::endl;
}
```

```text
2 + 3 = 5
Prix : 19.9 euros
Ligne 1
Ligne 2
```

- `'\n'` (entre apostrophes : un seul **caractère**) et `"\n"` (entre guillemets : une **chaîne**) produisent le même retour à la ligne ;
- `std::endl` va à la ligne **et vide le tampon** de sortie (il force l'écriture immédiate). C'est inutile la plupart du temps et plus lent dans une boucle : préférez `'\n'`.

## Commentaires et mise en forme

```cpp
#include <iostream>

// Commentaire sur une ligne
/* Commentaire
   sur plusieurs lignes */
int main() {
    std::cout << 6 * 7 << '\n'; // affiche 42
}
```

```text
42
```

Les espaces et les retours à la ligne n'ont pas de sens pour le compilateur : l'**indentation** sert uniquement à la lecture humaine. Indentez chaque bloc `{ }` de façon cohérente (4 espaces ici).

## Erreurs de compilation et avertissements

Le compilateur vérifie votre code **avant** toute exécution. Un oubli de point-virgule, par exemple `std::cout << "Bonjour"` sans `;`, produit une **erreur de compilation** : aucun exécutable n'est créé. Le message ressemble à ceci (la forme exacte dépend du compilateur) :

```text
bonjour.cpp:4:30: error: expected ';' before 'return'
```

Il indique le **fichier**, la **ligne**, la **colonne** et la nature du problème.

> Conseils : corrigez toujours **la première erreur** affichée, puis recompilez — une seule faute peut en provoquer des dizaines d'autres en cascade. Et traitez les **avertissements** comme des erreurs : ils signalent presque toujours un vrai défaut.

## Du C au C++ : premiers repères

| En C | En C++ moderne |
|---|---|
| `printf("%d\n", n);` | `std::cout << n << '\n';` |
| `char nom[50];` | `std::string nom;` (module 2) |
| tableau + `malloc` / `free` | `std::vector` (module 2) |
| `NULL` | `nullptr` |
| `struct` sans fonctions | classes avec méthodes (module 3) |

## À retenir

- C++ est compilé : `g++ -std=c++20 -Wall -Wextra -o prog prog.cpp`, puis `./prog`.
- Tout programme commence par `int main()`.
- `std::cout << valeur` affiche ; `'\n'` va à la ligne (préféré à `std::endl`).
- La bibliothèque standard est dans l'espace de noms `std` ; évitez `using namespace std;`.
- Corrigez la première erreur d'abord et ne négligez aucun avertissement.

## Exercices

### Exercice 1 — Carte de visite

Écrivez un programme qui affiche sur trois lignes : votre prénom, `Formation C++`, puis le résultat de `365 * 24`.

```solution-cpp
#include <iostream>

int main() {
    std::cout << "Amina\n";
    std::cout << "Formation C++\n";
    std::cout << 365 * 24 << '\n';
}
```

```text
Amina
Formation C++
8760
```

### Exercice 2 — Trouvez les erreurs

Ce programme contient trois erreurs. Lesquelles ?

```text
#include <iostream>
int main() {
    cout << "Bonjour" << '\n'
    std::cout << "Au revoir << '\n';
}
```

```solution-text
1. cout doit être préfixé : std::cout (ou alors il faudrait un using, que nous évitons).
2. Il manque le point-virgule à la fin de la première instruction d'affichage.
3. La chaîne "Au revoir n'est pas fermée : il manque le guillemet final → "Au revoir".
```

### Exercice 3 — Un seul `cout`

Affichez `10 / 4 = 2` puis `10 % 4 = 2` sur deux lignes, avec une **seule** instruction `std::cout` et des calculs faits par le programme.

```solution-cpp
#include <iostream>

int main() {
    std::cout << "10 / 4 = " << 10 / 4 << '\n' << "10 % 4 = " << 10 % 4 << '\n';
}
```

```text
10 / 4 = 2
10 % 4 = 2
```

`10 / 4` vaut 2 car la division de deux entiers est une division entière : nous y revenons dans la leçon suivante.
"""

M1_L2 = r"""
## Déclarer une variable

En C++, toute variable a un **type** fixé à la déclaration : le compilateur sait ainsi combien de mémoire réserver et quelles opérations sont permises.

```cpp
#include <iostream>
#include <string>

int main() {
    int age = 28;
    double taille = 1.72;
    char initiale = 'S';
    bool inscrit = true;
    std::string prenom = "Sofia";

    std::cout << prenom << " (" << initiale << "), " << age << " ans, " << taille << " m\n";
    std::cout << "Inscrite : " << inscrit << '\n';
}
```

```text
Sofia (S), 28 ans, 1.72 m
Inscrite : 1
```

| Type | Exemples | Rôle |
|---|---|---|
| `int` | `42`, `-7` | entier (généralement 32 bits sur les machines actuelles) |
| `double` | `3.14`, `1e-3` | nombre à virgule (double précision) |
| `char` | `'A'`, `'\n'` | un caractère, entre **apostrophes** |
| `bool` | `true`, `false` | vrai ou faux |
| `std::string` | `"Bonjour"` | texte, entre **guillemets** (en-tête `<string>`) |

Par défaut, `std::cout` affiche un booléen sous la forme `1` ou `0`. Le manipulateur `std::boolalpha` affiche `true` ou `false` :

```cpp
#include <iostream>

int main() {
    bool actif = true;
    std::cout << actif << '\n';
    std::cout << std::boolalpha << actif << '\n';
}
```

```text
1
true
```

## Toujours initialiser

Une variable locale de type `int` ou `double` déclarée **sans valeur** (`int total;`) contient une valeur indéterminée : la lire est un **comportement indéfini** (*undefined behavior*), c'est-à-dire que le programme peut faire n'importe quoi. Donnez toujours une valeur initiale.

C++ propose une syntaxe d'initialisation avec des **accolades**, dite initialisation uniforme :

```cpp
#include <iostream>

int main() {
    int a = 10;      // style hérité du C
    int b{20};       // initialisation avec accolades
    int c{};         // accolades vides : zéro
    std::cout << a << ' ' << b << ' ' << c << '\n';
}
```

```text
10 20 0
```

L'intérêt des accolades : elles interdisent les **conversions avec perte** (*narrowing*). `int n = 3.7;` compile et tronque silencieusement la valeur à 3, alors que `int n{3.7};` est refusé par le compilateur. Les accolades vous protègent donc d'une perte de données involontaire.

## Laisser le compilateur déduire le type : `auto`

Avec `auto`, le type est **déduit** de la valeur d'initialisation :

```cpp
#include <iostream>
#include <string>

int main() {
    auto quantite = 3;          // int
    auto prix = 12.5;           // double
    auto lettre = 'x';          // char
    auto ville = std::string{"Lyon"};
    std::cout << quantite * prix << ' ' << lettre << ' ' << ville << '\n';
}
```

```text
37.5 x Lyon
```

Le type reste **fixé** à la compilation : `auto` n'est pas un type « dynamique » comme en Python ou en JavaScript. Utilisez-le quand le type est évident ou très long à écrire (vous le verrez avec les conteneurs).

> Piège : `auto texte = "Lyon";` ne donne **pas** un `std::string`, mais un pointeur vers des caractères hérité du C (`const char*`). Écrivez `std::string texte = "Lyon";`.

## Constantes : `const` et `constexpr`

```cpp
#include <iostream>

int main() {
    constexpr double TVA = 0.20;   // connue dès la compilation
    const double prixHt = 80.0;    // ne changera plus
    std::cout << "TTC : " << prixHt * (1 + TVA) << '\n';
}
```

```text
TTC : 96
```

- `const` : la variable ne peut plus être modifiée après son initialisation ;
- `constexpr` : en plus, la valeur est **calculée à la compilation**, ce qui permet de l'utiliser là où une constante est exigée (taille d'un `std::array`, par exemple).

Toute tentative de modification (`prixHt = 90;`) est une erreur de compilation. Rendez constant tout ce qui n'a pas vocation à changer : le code est plus sûr et plus lisible.

Notez aussi l'affichage `96` et non `96.0` : par défaut, `std::cout` n'affiche pas les zéros inutiles. Nous verrons comment fixer le nombre de décimales dans la leçon suivante.

## Opérateurs arithmétiques et division entière

```cpp
#include <iostream>

int main() {
    std::cout << 7 / 2 << '\n';
    std::cout << 7 % 2 << '\n';
    std::cout << 7.0 / 2 << '\n';

    int total = 17;
    int nombre = 4;
    std::cout << total / nombre << '\n';
    std::cout << static_cast<double>(total) / nombre << '\n';
}
```

```text
3
1
3.5
4
4.25
```

- entre deux **entiers**, `/` fait une **division entière** (la partie décimale est perdue) ;
- `%` donne le reste, et ne s'applique qu'aux entiers ;
- dès qu'un opérande est un `double`, le calcul se fait en virgule flottante ;
- `static_cast<double>(x)` **convertit** explicitement une valeur. C'est la forme à privilégier en C++ plutôt que la conversion du C `(double)x`, car elle est visible et vérifiée par le compilateur.

Raccourcis : `n += 5` équivaut à `n = n + 5`, `++n` ajoute 1, `--n` retire 1.

## Limites des types

Chaque type numérique a des limites. L'en-tête `<limits>` permet de les connaître :

```cpp
#include <iostream>
#include <limits>

int main() {
    std::cout << std::numeric_limits<int>::max() << '\n';
    std::cout << 0.1 + 0.2 << '\n';
}
```

```text
2147483647
0.3
```

La première valeur est celle d'un `int` de 32 bits, le cas le plus courant. Dépasser cette limite avec un `int` (un **dépassement**, *overflow*) est un comportement indéfini : pour de très grands entiers, utilisez `long long`.

La seconde ligne affiche `0.3`, mais la valeur stockée n'est pas exactement 0,3 : `std::cout` arrondit à 6 chiffres significatifs par défaut. Comme dans la plupart des langages, les `double` sont des valeurs approchées ; évitez de les comparer avec `==`.

## À retenir

- Chaque variable a un type fixe : `int`, `double`, `char`, `bool`, `std::string`…
- Toujours initialiser ; les accolades `int n{3};` interdisent les conversions avec perte.
- `auto` déduit le type à la compilation ; attention, `auto s = "texte"` n'est pas un `std::string`.
- `const` et `constexpr` pour les valeurs qui ne changent pas.
- `7 / 2` vaut 3 entre entiers ; convertissez avec `static_cast<double>(…)`.

## Exercices

### Exercice 1 — Moyenne exacte

Avec `int somme = 47;` et `int nbNotes = 4;`, affichez la moyenne exacte (`11.75`).

```solution-cpp
#include <iostream>

int main() {
    int somme = 47;
    int nbNotes = 4;
    std::cout << static_cast<double>(somme) / nbNotes << '\n';
}
```

```text
11.75
```

### Exercice 2 — Conversion d'unités

Déclarez une constante `constexpr int SECONDES_PAR_HEURE = 3600;` puis convertissez `int duree = 7384;` secondes en heures, minutes et secondes.

```solution-cpp
#include <iostream>

int main() {
    constexpr int SECONDES_PAR_HEURE = 3600;
    int duree = 7384;
    int heures = duree / SECONDES_PAR_HEURE;
    int minutes = (duree % SECONDES_PAR_HEURE) / 60;
    int secondes = duree % 60;
    std::cout << heures << " h " << minutes << " min " << secondes << " s\n";
}
```

```text
2 h 3 min 4 s
```

### Exercice 3 — Quel type ?

Quel est le type de chaque variable ? `auto a = 5;`, `auto b = 5.0;`, `auto c = '5';`, `auto d = 5 / 2;`

```solution-text
a : int ; b : double ; c : char ; d : int (division entière de deux int, d vaut 2).
```
"""

M1_L3 = r"""
## Lire une saisie : `std::cin`

`std::cin` est l'**entrée standard** (le clavier). L'opérateur `>>` y lit une valeur et la convertit dans le type de la variable :

```cpp
#include <iostream>

int main() {
    int age = 0;
    std::cout << "Votre âge : ";
    if (std::cin >> age) {
        std::cout << "Dans 10 ans, vous aurez " << age + 10 << " ans.\n";
    } else {
        std::cout << "Saisie invalide.\n";
    }
}
```

Exemple d'exécution, si l'utilisateur tape `30` :

```text
Votre âge : 30
Dans 10 ans, vous aurez 40 ans.
```

`std::cin >> age` renvoie le flux lui-même, qui vaut « faux » si la lecture a échoué (l'utilisateur a tapé `abc`, par exemple). Tester la lecture est indispensable : une saisie ne doit **jamais** être considérée comme fiable.

> `>>` s'arrête au premier espace : pour lire « Jean Dupont » d'un coup, il faut `std::getline`.

## Lire une ligne entière : `std::getline`

```cpp
#include <iostream>
#include <sstream>
#include <string>

int main() {
    // Pour un exemple reproductible, on lit dans un texte au lieu du clavier.
    std::istringstream entree{"Jean Dupont\n42\n"};

    std::string nom;
    int points = 0;
    std::getline(entree, nom);
    entree >> points;
    std::cout << nom << " a " << points << " points.\n";
}
```

```text
Jean Dupont a 42 points.
```

`std::istringstream` (en-tête `<sstream>`) est un flux qui lit dans une chaîne : il s'utilise **exactement** comme `std::cin`. Nous nous en servons pour que les exemples aient une sortie fixe ; dans vos programmes, remplacez `entree` par `std::cin`.

Piège classique : après `std::cin >> nombre`, le retour à la ligne tapé par l'utilisateur reste dans le flux, et un `std::getline` qui suit lit une ligne **vide**. La solution : `std::getline(std::cin >> std::ws, texte);`, où `std::ws` saute les espaces et retours à la ligne en attente.

## Conditions : `if`, `else if`, `else`

La syntaxe est celle du C :

```cpp
#include <iostream>

int main() {
    int note = 13;
    if (note >= 16) {
        std::cout << "Très bien\n";
    } else if (note >= 10) {
        std::cout << "Validé\n";
    } else {
        std::cout << "À retravailler\n";
    }
}
```

```text
Validé
```

| Opérateur | Sens |
|---|---|
| `==`, `!=` | égal, différent |
| `<`, `<=`, `>`, `>=` | comparaisons |
| `&&`, `\|\|`, `!` | et, ou, non |

Contrairement au C historique, C++ possède un vrai type `bool` : une comparaison renvoie `true` ou `false`.

> Piège : `if (note = 10)` **affecte** 10 à `note` au lieu de comparer, et la condition est toujours vraie. Avec `-Wall`, g++ vous avertit : c'est une raison de plus de ne jamais ignorer les avertissements.

## Choisir parmi plusieurs valeurs : `switch`

`switch` compare une valeur **entière** ou un **caractère** à plusieurs constantes (pas de `std::string`) :

```cpp
#include <iostream>

int main() {
    char choix = 'b';
    switch (choix) {
        case 'a':
            std::cout << "Ajouter\n";
            break;
        case 'b':
            std::cout << "Bilan\n";
            break;
        default:
            std::cout << "Choix inconnu\n";
    }
}
```

```text
Bilan
```

Sans `break`, l'exécution continue dans le `case` suivant.

## Boucles : `for`, `while`, `do … while`

```cpp
#include <iostream>

int main() {
    for (int i = 1; i <= 3; ++i) {
        std::cout << "Tour " << i << '\n';
    }

    int capital = 1000;
    int annees = 0;
    while (capital < 1300) {
        capital += capital / 10;   // +10 % par an, en euros entiers
        ++annees;
    }
    std::cout << annees << " ans, capital : " << capital << '\n';
}
```

```text
Tour 1
Tour 2
Tour 3
3 ans, capital : 1331
```

La boucle `do { … } while (condition);` exécute son bloc **au moins une fois** : pratique pour redemander une saisie tant qu'elle est invalide. `break` sort d'une boucle, `continue` passe au tour suivant.

> Variables de boucle : déclarez-les **dans** le `for` (`for (int i = 0; …)`) pour limiter leur portée à la boucle.

## Mettre en forme les nombres : `<iomanip>`

```cpp
#include <iomanip>
#include <iostream>

int main() {
    double prix = 12.5;
    double total = prix * 3;
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Total : " << total << " euros\n";
    std::cout << std::setw(8) << 4.5 << '|' << '\n';
}
```

```text
Total : 37.50 euros
    4.50|
```

- `std::fixed` + `std::setprecision(2)` : 2 décimales, toujours ; ces réglages restent actifs pour les affichages suivants ;
- `std::setw(8)` : largeur minimale de 8 caractères pour **le prochain** affichage seulement (alignement à droite par défaut) ; idéal pour aligner des colonnes.

## Un programme complet

Combinons lecture, boucle et conditions pour analyser une série de températures lues dans un flux :

```cpp
#include <iostream>
#include <sstream>

int main() {
    std::istringstream entree{"18 22 25 19 30 27"};
    int t = 0;
    int nombre = 0;
    int somme = 0;
    int maximum = 0;
    while (entree >> t) {          // s'arrête à la fin des données
        if (nombre == 0 || t > maximum) {
            maximum = t;
        }
        somme += t;
        ++nombre;
    }
    std::cout << nombre << " valeurs, max " << maximum
              << ", moyenne " << static_cast<double>(somme) / nombre << '\n';
}
```

```text
6 valeurs, max 30, moyenne 23.5
```

La forme `while (flux >> variable)` lit des valeurs tant qu'il y en a : c'est l'idiome standard pour traiter une suite de données, au clavier comme dans un fichier.

## À retenir

- `std::cin >> x` lit une valeur ; testez toujours la réussite de la lecture.
- `std::getline(flux, texte)` lit une ligne entière ; `std::ws` évite la ligne vide après un `>>`.
- `if` / `else if` / `else`, `switch` (entiers et caractères), `for`, `while`, `do … while` : comme en C.
- `std::fixed << std::setprecision(n)` fixe les décimales, `std::setw(n)` la largeur.
- `while (flux >> valeur)` traite une suite de données jusqu'à la fin.

## Exercices

### Exercice 1 — Table de multiplication alignée

Affichez la table de 7, de 1 à 5, avec les résultats alignés à droite sur 3 caractères (`7 x 1 =   7`).

```solution-cpp
#include <iomanip>
#include <iostream>

int main() {
    for (int i = 1; i <= 5; ++i) {
        std::cout << "7 x " << i << " = " << std::setw(3) << 7 * i << '\n';
    }
}
```

```text
7 x 1 =   7
7 x 2 =  14
7 x 3 =  21
7 x 4 =  28
7 x 5 =  35
```

### Exercice 2 — Bilan de notes

Lisez les notes `"12 8 15 19 10 6"` depuis un `std::istringstream` et affichez le nombre de notes validées (≥ 10) ainsi que la moyenne avec une décimale.

```solution-cpp
#include <iomanip>
#include <iostream>
#include <sstream>

int main() {
    std::istringstream entree{"12 8 15 19 10 6"};
    int note = 0;
    int nombre = 0;
    int validees = 0;
    int somme = 0;
    while (entree >> note) {
        somme += note;
        ++nombre;
        if (note >= 10) {
            ++validees;
        }
    }
    std::cout << validees << " notes validées sur " << nombre << '\n';
    std::cout << std::fixed << std::setprecision(1)
              << "Moyenne : " << static_cast<double>(somme) / nombre << '\n';
}
```

```text
4 notes validées sur 6
Moyenne : 11.7
```

### Exercice 3 — Saisie robuste

Expliquez ce que fait la boucle suivante et pourquoi elle est utile : `do { std::cout << "Note (0-20) : "; std::cin >> note; } while (note < 0 || note > 20);`

```solution-text
La boucle affiche la question au moins une fois (do … while), lit une note, et recommence tant que
la note est hors de l'intervalle 0-20. Elle garantit qu'après la boucle la note est valide.
Limite : si l'utilisateur tape du texte, la lecture échoue et le flux reste en erreur ; un programme
complet testerait aussi la réussite de std::cin >> note.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Fonctions, références et premiers conteneurs
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi des fonctions ?

Une **fonction** regroupe des instructions sous un nom, pour les réutiliser et rendre le programme lisible. En C++, une fonction déclare le **type** de chacun de ses paramètres et le type de la valeur qu'elle **renvoie**.

```cpp
#include <iostream>

double prixTtc(double prixHt, double taux) {
    return prixHt * (1 + taux);
}

int main() {
    std::cout << prixTtc(100, 0.2) << '\n';
    std::cout << prixTtc(50, 0.055) << '\n';
}
```

```text
120
52.75
```

- `double prixTtc(double prixHt, double taux)` est la **signature** : type de retour, nom, paramètres ;
- `return` renvoie le résultat et termine la fonction ;
- une fonction qui ne renvoie rien a le type de retour `void`.

## Déclarer avant d'utiliser

Le compilateur lit le fichier de haut en bas : une fonction doit être **déclarée** avant son premier appel. Si vous préférez écrire `main` en premier, placez au début une **déclaration** (ou *prototype*), et la **définition** plus bas :

```cpp
#include <iostream>
#include <string>

void afficherTitre(const std::string& titre);   // déclaration

int main() {
    afficherTitre("Rapport mensuel");
}

void afficherTitre(const std::string& titre) {  // définition
    std::cout << "=== " << titre << " ===\n";
}
```

```text
=== Rapport mensuel ===
```

Dans un projet réel, les déclarations sont regroupées dans un **fichier d'en-tête** (`.h` ou `.hpp`) inclus avec `#include "outils.h"`, et les définitions dans un fichier `.cpp` compilé séparément. Le paramètre `const std::string&` sera expliqué dans la leçon suivante : retenez pour l'instant que c'est la bonne façon de passer un texte à une fonction.

## Paramètres par défaut

Un paramètre peut recevoir une valeur **par défaut**, utilisée quand l'argument est omis. Les paramètres par défaut se placent **à la fin** de la liste :

```cpp
#include <iostream>

double prixTtc(double prixHt, double taux = 0.2) {
    return prixHt * (1 + taux);
}

int main() {
    std::cout << prixTtc(100) << '\n';
    std::cout << prixTtc(100, 0.1) << '\n';
}
```

```text
120
110
```

## La surcharge de fonctions

Contrairement au C, C++ autorise plusieurs fonctions **du même nom** si leurs paramètres diffèrent (en nombre ou en types) : c'est la **surcharge** (*overloading*). Le compilateur choisit la bonne version selon les arguments.

```cpp
#include <iostream>
#include <string>

void afficher(int n) {
    std::cout << "Entier : " << n << '\n';
}

void afficher(double x) {
    std::cout << "Décimal : " << x << '\n';
}

void afficher(const std::string& s) {
    std::cout << "Texte : " << s << '\n';
}

int main() {
    afficher(42);
    afficher(3.5);
    afficher(std::string{"bonjour"});
}
```

```text
Entier : 42
Décimal : 3.5
Texte : bonjour
```

Le type de retour seul ne suffit pas à distinguer deux surcharges : `int f(int)` et `double f(int)` ne peuvent pas coexister.

## Portée des variables

Une variable déclarée dans une fonction (ou dans un bloc `{ }`) est **locale** : elle n'existe que dans ce bloc et disparaît à sa sortie. Deux fonctions peuvent donc utiliser le même nom de variable sans conflit.

```cpp
#include <iostream>

int carre(int n) {
    int resultat = n * n;   // locale à carre
    return resultat;
}

int main() {
    int resultat = carre(4) + carre(3);   // une autre variable
    std::cout << resultat << '\n';
}
```

```text
25
```

> Évitez les variables **globales** (déclarées hors de toute fonction) : modifiables de partout, elles rendent un programme difficile à comprendre et à tester. Passez plutôt les données en paramètres.

## La récursivité

Une fonction peut s'appeler elle-même : c'est la **récursivité**. Il faut toujours un **cas de base** qui arrête les appels.

```cpp
#include <iostream>

long long factorielle(int n) {
    if (n <= 1) {
        return 1;                       // cas de base
    }
    return n * factorielle(n - 1);      // appel récursif
}

int main() {
    std::cout << factorielle(5) << '\n';
    std::cout << factorielle(20) << '\n';
}
```

```text
120
2432902008176640000
```

Le type `long long` (au moins 64 bits) est nécessaire ici : 20! dépasse largement la capacité d'un `int` de 32 bits.

## Bonnes pratiques

- Une fonction = **une tâche**, avec un nom qui la décrit (un verbe : `calculerMoyenne`, `afficherMenu`).
- Préférez **renvoyer** un résultat plutôt que l'afficher dans la fonction : il reste réutilisable.
- Gardez les fonctions courtes ; si une fonction dépasse un écran, découpez-la.

## À retenir

- Signature : `typeRetour nom(type param, …)` ; `void` si rien n'est renvoyé.
- Une fonction doit être déclarée avant d'être appelée (prototype possible).
- Paramètres par défaut en fin de liste ; surcharge = même nom, paramètres différents.
- Les variables locales disparaissent à la fin de leur bloc.
- Une fonction récursive a toujours un cas de base.

## Exercices

### Exercice 1 — Maximum de trois

Écrivez `int maximum(int a, int b, int c)` et affichez `maximum(4, 11, 7)`.

```solution-cpp
#include <iostream>

int maximum(int a, int b, int c) {
    int m = a;
    if (b > m) m = b;
    if (c > m) m = c;
    return m;
}

int main() {
    std::cout << maximum(4, 11, 7) << '\n';
}
```

```text
11
```

### Exercice 2 — Surcharge d'aire

Écrivez deux fonctions `aire` : l'une pour un carré (`aire(double cote)`), l'autre pour un rectangle (`aire(double longueur, double largeur)`). Affichez `aire(3)` et `aire(3, 4.5)`.

```solution-cpp
#include <iostream>

double aire(double cote) {
    return cote * cote;
}

double aire(double longueur, double largeur) {
    return longueur * largeur;
}

int main() {
    std::cout << aire(3) << '\n';
    std::cout << aire(3, 4.5) << '\n';
}
```

```text
9
13.5
```

### Exercice 3 — Puissance récursive

Écrivez une fonction récursive `long long puissance(long long base, int exposant)` (exposant ≥ 0) et affichez `puissance(2, 10)` et `puissance(3, 4)`.

```solution-cpp
#include <iostream>

long long puissance(long long base, int exposant) {
    if (exposant == 0) {
        return 1;
    }
    return base * puissance(base, exposant - 1);
}

int main() {
    std::cout << puissance(2, 10) << '\n';
    std::cout << puissance(3, 4) << '\n';
}
```

```text
1024
81
```
"""

M2_L2 = r"""
## Le passage par valeur : une copie

Par défaut, un argument est **copié** dans le paramètre : la fonction travaille sur sa propre copie, et l'original n'est pas modifié.

```cpp
#include <iostream>

void augmenter(int n) {
    n += 10;                         // modifie la copie
    std::cout << "Dans la fonction : " << n << '\n';
}

int main() {
    int score = 5;
    augmenter(score);
    std::cout << "Après l'appel : " << score << '\n';
}
```

```text
Dans la fonction : 15
Après l'appel : 5
```

## Les références

Une **référence** est un **autre nom** pour une variable existante. Elle se déclare avec `&` après le type :

```cpp
#include <iostream>

int main() {
    int original = 5;
    int& alias = original;   // alias désigne la même variable
    alias = 42;
    std::cout << original << '\n';
}
```

```text
42
```

Une référence doit être initialisée dès sa déclaration et désigne **toujours** la même variable : on ne peut pas la « rediriger » ensuite.

## Passer par référence pour modifier

Avec un paramètre référence, la fonction agit directement sur la variable de l'appelant :

```cpp
#include <iostream>

void augmenter(int& n) {
    n += 10;
}

void echanger(int& a, int& b) {
    int temporaire = a;
    a = b;
    b = temporaire;
}

int main() {
    int score = 5;
    augmenter(score);
    std::cout << score << '\n';

    int x = 1;
    int y = 2;
    echanger(x, y);
    std::cout << x << ' ' << y << '\n';
}
```

```text
15
2 1
```

En C, il aurait fallu passer des pointeurs (`echanger(&x, &y)` et `*a` dans la fonction). La référence donne le même résultat avec une syntaxe plus simple. (La bibliothèque standard fournit d'ailleurs `std::swap`, en-tête `<utility>`.)

## La référence constante : éviter les copies

Copier un `int` ne coûte rien. Copier un long texte ou une liste de millions d'éléments, si. La **référence constante** `const T&` donne accès à l'original **sans copie et sans droit de modification** :

```cpp
#include <iostream>
#include <string>

int compterVoyelles(const std::string& texte) {
    int nombre = 0;
    for (char c : texte) {
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u' || c == 'y') {
            ++nombre;
        }
    }
    return nombre;
}

int main() {
    std::string phrase = "la programmation objet";
    std::cout << compterVoyelles(phrase) << '\n';
}
```

```text
8
```

Toute tentative de modifier `texte` dans la fonction serait refusée par le compilateur. La boucle `for (char c : texte)` parcourt chaque caractère : c'est la **boucle d'intervalle** (*range-based for*), détaillée dans la leçon suivante.

| Paramètre | Copie ? | Modifie l'original ? | Usage |
|---|---|---|---|
| `int n` | oui | non | petits types (`int`, `double`, `char`, `bool`) |
| `int& n` | non | **oui** | la fonction doit modifier l'argument |
| `const std::string& s` | non | non | gros objets en lecture seule (chaînes, conteneurs, objets) |

## Références et pointeurs

Les pointeurs du C existent toujours en C++ :

```cpp
#include <iostream>

int main() {
    int valeur = 7;
    int* pointeur = &valeur;     // adresse de valeur
    *pointeur = 8;               // modification via le pointeur
    std::cout << valeur << '\n';

    int* rien = nullptr;         // pointeur qui ne désigne rien
    if (rien == nullptr) {
        std::cout << "Pointeur nul\n";
    }
}
```

```text
8
Pointeur nul
```

| | Référence `int&` | Pointeur `int*` |
|---|---|---|
| Peut être « vide » | non | oui (`nullptr`) |
| Peut changer de cible | non | oui |
| Syntaxe d'accès | directe | `*p`, `p->membre` |

Règle pratique : utilisez une **référence** quand l'objet existe forcément ; un pointeur seulement quand l'absence de valeur est possible. En C++, on écrit `nullptr` et plus jamais `NULL` ou `0`.

## Renvoyer plusieurs valeurs

Une fonction ne renvoie qu'une valeur, mais cette valeur peut être une **structure**. Avec les **liaisons structurées** (*structured bindings*, C++17), on récupère chaque champ dans une variable :

```cpp
#include <iostream>

struct Division {
    int quotient;
    int reste;
};

Division diviser(int a, int b) {
    return {a / b, a % b};
}

int main() {
    auto [q, r] = diviser(17, 5);
    std::cout << "17 = 5 x " << q << " + " << r << '\n';
}
```

```text
17 = 5 x 3 + 2
```

Cette solution est plus claire que des « paramètres de sortie » par référence : le résultat se lit dans la signature.

## Le piège de la référence pendante

Ne renvoyez **jamais** une référence (ou un pointeur) vers une variable locale : `int& f() { int x = 3; return x; }` renvoie une référence vers une variable détruite à la fin de la fonction. L'utiliser est un comportement indéfini. g++ le signale par un avertissement avec `-Wall` ; renvoyez simplement la valeur (`int f()`).

## À retenir

- Par défaut, les arguments sont **copiés**.
- `T&` : alias qui permet de modifier l'original ; pas de référence nulle, pas de changement de cible.
- `const T&` : accès sans copie et en lecture seule, idéal pour les chaînes, conteneurs et objets.
- Pointeurs : `&x` (adresse), `*p` (valeur pointée), `nullptr` ; à réserver aux cas où l'absence est possible.
- Pour plusieurs résultats : une `struct` et `auto [a, b] = …`.

## Exercices

### Exercice 1 — Remise à zéro

Écrivez `void remettreAZero(int& a, int& b)` qui met les deux variables à 0, et vérifiez son effet.

```solution-cpp
#include <iostream>

void remettreAZero(int& a, int& b) {
    a = 0;
    b = 0;
}

int main() {
    int x = 12;
    int y = 34;
    remettreAZero(x, y);
    std::cout << x << ' ' << y << '\n';
}
```

```text
0 0
```

### Exercice 2 — Minimum et maximum

Écrivez une fonction qui renvoie le minimum et le maximum de trois entiers dans une structure `Bornes`, puis récupérez-les avec une liaison structurée.

```solution-cpp
#include <iostream>

struct Bornes {
    int min;
    int max;
};

Bornes bornes(int a, int b, int c) {
    Bornes r{a, a};
    for (int v : {b, c}) {
        if (v < r.min) r.min = v;
        if (v > r.max) r.max = v;
    }
    return r;
}

int main() {
    auto [mini, maxi] = bornes(8, 3, 15);
    std::cout << mini << ' ' << maxi << '\n';
}
```

```text
3 15
```

### Exercice 3 — Quel paramètre choisir ?

Pour chaque fonction, choisissez le type de paramètre : (a) `afficherRapport` reçoit un long texte à afficher ; (b) `incrementer` doit ajouter 1 à un compteur de l'appelant ; (c) `estPair` reçoit un entier.

```solution-text
(a) const std::string& : pas de copie, et la fonction ne doit pas modifier le texte.
(b) int& : la fonction doit modifier la variable de l'appelant.
(c) int (par valeur) : copier un entier ne coûte rien, et la fonction ne le modifie pas.
```
"""

M2_L3 = r"""
## `std::string` : du texte sans soucis de mémoire

En C, une chaîne est un tableau de `char` terminé par `'\0'`, dont il faut gérer la taille à la main. `std::string` (en-tête `<string>`) gère sa mémoire seul et s'agrandit à la demande.

```cpp
#include <iostream>
#include <string>

int main() {
    std::string prenom = "Karim";
    std::string message = "Bonjour " + prenom;
    message += " !";
    std::cout << message << '\n';
    std::cout << message.size() << " caractères\n";
    std::cout << message[0] << message.back() << '\n';
    std::cout << std::boolalpha << (prenom == "Karim") << '\n';
}
```

```text
Bonjour Karim !
15 caractères
B!
true
```

- `+` et `+=` concatènent ; `==`, `<`… comparent le contenu (en C, il fallait `strcmp`) ;
- `size()` donne le nombre de caractères (**d'octets**, en réalité : les lettres accentuées en UTF-8 en occupent deux) ;
- `[i]` accède au caractère d'indice `i` (à partir de 0), `front()` et `back()` au premier et au dernier.

## Méthodes utiles

```cpp
#include <iostream>
#include <string>

int main() {
    std::string email = "lucas.martin@exemple.fr";
    auto arobase = email.find('@');
    if (arobase != std::string::npos) {
        std::cout << "Identifiant : " << email.substr(0, arobase) << '\n';
        std::cout << "Domaine : " << email.substr(arobase + 1) << '\n';
    }
    std::cout << std::boolalpha << email.ends_with(".fr") << '\n';

    int quantite = std::stoi("42");
    std::string texte = "Total : " + std::to_string(quantite * 2);
    std::cout << texte << '\n';
}
```

```text
Identifiant : lucas.martin
Domaine : exemple.fr
true
Total : 84
```

| Méthode | Rôle |
|---|---|
| `find(x)` | position de `x`, ou `std::string::npos` si absent |
| `substr(debut, longueur)` | extrait une partie (jusqu'à la fin si la longueur est omise) |
| `starts_with`, `ends_with` | teste le début ou la fin (C++20) |
| `std::stoi`, `std::stod` | texte → `int`, `double` |
| `std::to_string` | nombre → texte |

> `std::stoi("abc")` lève une **exception** (`std::invalid_argument`) au lieu de renvoyer une valeur absurde. Nous verrons au module 3 comment intercepter une exception.

## `std::vector` : le tableau dynamique

`std::vector<T>` (en-tête `<vector>`) est une liste d'éléments de type `T`, stockés côte à côte en mémoire, dont la taille peut varier. C'est le conteneur à utiliser **par défaut**, à la place des tableaux du C.

```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> notes{12, 8, 15};
    notes.push_back(19);          // ajoute à la fin
    std::cout << notes.size() << " notes\n";
    std::cout << "Première : " << notes[0] << ", dernière : " << notes.back() << '\n';
    notes[1] = 9;                 // modification
    notes.pop_back();             // retire la dernière
    for (int n : notes) {
        std::cout << n << ' ';
    }
    std::cout << '\n';
}
```

```text
4 notes
Première : 12, dernière : 19
12 9 15
```

Le vector **libère lui-même** sa mémoire quand il disparaît : ni `malloc`, ni `free`, ni risque d'oubli.

## La boucle d'intervalle (*range-based for*)

`for (déclaration : conteneur)` parcourt chaque élément. Trois formes à connaître :

```cpp
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> villes{"Paris", "Lyon", "Lille"};

    for (const auto& ville : villes) {   // lecture sans copie
        std::cout << ville << ' ';
    }
    std::cout << '\n';

    std::vector<int> prix{10, 20, 30};
    for (auto& p : prix) {               // référence : modifie les éléments
        p *= 2;
    }
    for (auto p : prix) {                // copie : suffisant pour des int
        std::cout << p << ' ';
    }
    std::cout << '\n';
}
```

```text
Paris Lyon Lille
20 40 60
```

| Forme | Effet |
|---|---|
| `for (auto x : v)` | copie de chaque élément (bien pour les petits types) |
| `for (auto& x : v)` | référence : permet de **modifier** les éléments |
| `for (const auto& x : v)` | référence constante : lecture **sans copie** (chaînes, objets) |

## Indices et `at()`

Quand l'indice est nécessaire, utilisez le type `std::size_t` (entier non signé, le type renvoyé par `size()`) :

```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<double> temperatures{18.5, 21.0, 19.5};
    for (std::size_t i = 0; i < temperatures.size(); ++i) {
        std::cout << "Jour " << i + 1 << " : " << temperatures[i] << '\n';
    }
    std::cout << temperatures.at(2) << '\n';
}
```

```text
Jour 1 : 18.5
Jour 2 : 21
Jour 3 : 19.5
19.5
```

- `v[i]` ne vérifie **pas** l'indice : `v[10]` sur un vector de 3 éléments est un comportement indéfini (lecture d'une zone mémoire quelconque) ;
- `v.at(i)` vérifie l'indice et lève l'exception `std::out_of_range` s'il est invalide.

> Avec `int i` au lieu de `std::size_t i`, g++ avertit d'une comparaison entre entiers signé et non signé (`-Wsign-compare`). Et si vous n'avez pas besoin de l'indice, la boucle d'intervalle est toujours préférable.

## Passer un vector à une fonction

Un vector peut contenir beaucoup de données : passez-le par **référence constante** pour le lire, par **référence** pour le modifier.

```cpp
#include <iostream>
#include <vector>

double moyenne(const std::vector<int>& valeurs) {
    if (valeurs.empty()) {
        return 0.0;
    }
    int somme = 0;
    for (int v : valeurs) {
        somme += v;
    }
    return static_cast<double>(somme) / valeurs.size();
}

void ajouterBonus(std::vector<int>& valeurs, int bonus) {
    for (auto& v : valeurs) {
        v += bonus;
    }
}

int main() {
    std::vector<int> notes{12, 9, 15, 10};
    std::cout << moyenne(notes) << '\n';
    ajouterBonus(notes, 1);
    std::cout << moyenne(notes) << '\n';
}
```

```text
11.5
12.5
```

Notez le test `empty()` : sans lui, un vector vide provoquerait une division par zéro.

## À retenir

- `std::string` : `+`, `==`, `size()`, `find` / `npos`, `substr`, `std::stoi`, `std::to_string`.
- `std::vector<T>` : conteneur par défaut ; `push_back`, `pop_back`, `size`, `empty`, `back`.
- Boucle d'intervalle : `const auto&` pour lire, `auto&` pour modifier.
- `v[i]` ne vérifie rien, `v.at(i)` vérifie ; indices de type `std::size_t`.
- Vector en paramètre : `const std::vector<T>&` (lecture) ou `std::vector<T>&` (modification).

## Exercices

### Exercice 1 — Mots longs

Avec `std::vector<std::string> mots{"chat", "ordinateur", "C++", "bibliothèque"}`, affichez les mots de plus de 5 caractères (au sens de `size()`).

```solution-cpp
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> mots{"chat", "ordinateur", "C++", "bibliothèque"};
    for (const auto& mot : mots) {
        if (mot.size() > 5) {
            std::cout << mot << '\n';
        }
    }
}
```

```text
ordinateur
bibliothèque
```

### Exercice 2 — Nombres pairs

Écrivez `std::vector<int> pairs(const std::vector<int>& v)` qui renvoie un nouveau vector contenant les nombres pairs de `v`. Testez avec `{3, 8, 12, 5, 6}`.

```solution-cpp
#include <iostream>
#include <vector>

std::vector<int> pairs(const std::vector<int>& v) {
    std::vector<int> resultat;
    for (int n : v) {
        if (n % 2 == 0) {
            resultat.push_back(n);
        }
    }
    return resultat;
}

int main() {
    for (int n : pairs({3, 8, 12, 5, 6})) {
        std::cout << n << ' ';
    }
    std::cout << '\n';
}
```

```text
8 12 6
```

Renvoyer un vector par valeur est efficace en C++ moderne : le compilateur évite la copie (nous verrons le mécanisme de **déplacement** au module 3).

### Exercice 3 — Initiales

Écrivez une fonction qui renvoie les initiales en majuscules d'un prénom et d'un nom (`"sofia"`, `"rossi"` → `"SR"`). Indice : `std::toupper` (en-tête `<cctype>`) convertit un caractère.

```solution-cpp
#include <cctype>
#include <iostream>
#include <string>

std::string initiales(const std::string& prenom, const std::string& nom) {
    std::string resultat;
    resultat += static_cast<char>(std::toupper(static_cast<unsigned char>(prenom.at(0))));
    resultat += static_cast<char>(std::toupper(static_cast<unsigned char>(nom.at(0))));
    return resultat;
}

int main() {
    std::cout << initiales("sofia", "rossi") << '\n';
}
```

```text
SR
```

La conversion en `unsigned char` avant `std::toupper` est une précaution recommandée : cette fonction héritée du C n'accepte que des valeurs positives (ou `EOF`).
"""

QUIZ_M1 = [
    ("single", "Que fait la commande g++ -std=c++20 -Wall -o prog prog.cpp ?", None,
     ["Elle compile prog.cpp en un exécutable nommé prog, avec la norme C++20 et les avertissements", "Elle exécute directement prog.cpp", "Elle convertit le C++ en C", "Elle installe la norme C++20"], [0],
     "g++ compile le fichier source ; -std=c++20 choisit la norme, -Wall active les avertissements, -o nomme l'exécutable."),
    ("single", "Pourquoi préférer '\\n' à std::endl dans une boucle d'affichage ?", None,
     ["std::endl ne va pas à la ligne", "'\\n' est obligatoire en C++20", "std::endl vide le tampon à chaque appel, ce qui ralentit l'affichage", "Il n'y a aucune différence"], [2],
     "std::endl va à la ligne et force l'écriture immédiate (vidage du tampon) ; '\\n' va seulement à la ligne, ce qui suffit presque toujours."),
    ("single", "Qu'affiche ce programme ?", "#include <iostream>\nint main() {\n    std::cout << 7 / 2 << ' ' << 7.0 / 2 << '\\n';\n}",
     ["3.5 3.5", "4 3.5", "3 3", "3 3.5"], [3],
     "Entre deux int, / fait une division entière (3). Avec un double, le calcul est décimal (3.5)."),
    ("single", "Quel est le type de x après auto x = 5.0; ?", None,
     ["int", "float", "double", "auto"], [2],
     "Un littéral décimal comme 5.0 est un double : auto en déduit le type double, fixé à la compilation."),
    ("single", "Que se passe-t-il avec int n{3.7}; ?", None,
     ["n vaut 3", "n vaut 4", "Le compilateur refuse cette conversion avec perte", "n vaut 3.7"], [2],
     "L'initialisation par accolades interdit les conversions avec perte (narrowing) : 3.7 ne peut pas devenir un int silencieusement."),
    ("multiple", "Quelles affirmations sur les variables sont exactes ?", None,
     ["Lire une variable int locale non initialisée est un comportement indéfini.", "Une variable const ne peut plus être modifiée après son initialisation.", "auto rend le type d'une variable modifiable pendant l'exécution.", "constexpr indique une valeur calculée à la compilation."], [0, 1, 3],
     "auto déduit le type à la compilation, puis ce type est fixe : il ne change pas pendant l'exécution. Les trois autres affirmations sont exactes."),
    ("single", "Que vérifie if (std::cin >> age) ?", None,
     ["Que age est positif", "Que l'utilisateur a appuyé sur Entrée", "Que la lecture a réussi (la saisie a pu être convertie en nombre)", "Rien, c'est une erreur"], [2],
     "L'expression std::cin >> age renvoie le flux, qui vaut faux si la lecture a échoué (texte au lieu d'un nombre, fin des données)."),
    ("single", "Quelle fonction lit une ligne complète, espaces compris ?", None,
     ["std::getline(std::cin, texte)", "std::cin >> texte", "std::readline()", "std::cout >> texte"], [0],
     "L'opérateur >> s'arrête au premier espace ; std::getline lit jusqu'au retour à la ligne."),
    ("single", "Qu'affiche ce programme ?", "#include <iomanip>\n#include <iostream>\nint main() {\n    std::cout << std::fixed << std::setprecision(2) << 2.5 << '\\n';\n}",
     ["2.5", "2.50", "3", "2.500000"], [1],
     "std::fixed avec std::setprecision(2) affiche toujours deux décimales : 2.50."),
    ("true_false", "Écrire using namespace std; en tête de chaque fichier est la pratique recommandée dans un projet.", None,
     ["Vrai", "Faux"], [1],
     "Cette ligne importe des centaines de noms de la bibliothèque standard et peut créer des conflits ; on préfère écrire std:: explicitement."),
]

QUIZ_M2 = [
    ("single", "Qu'affiche ce programme ?", "#include <iostream>\nvoid f(int n) { n = 100; }\nint main() {\n    int x = 1;\n    f(x);\n    std::cout << x << '\\n';\n}",
     ["1", "100", "0", "Erreur de compilation"], [0],
     "Le paramètre est passé par valeur : f modifie une copie, x garde sa valeur 1."),
    ("single", "Même question, avec une référence :", "#include <iostream>\nvoid f(int& n) { n = 100; }\nint main() {\n    int x = 1;\n    f(x);\n    std::cout << x << '\\n';\n}",
     ["1", "0", "100", "Erreur de compilation"], [2],
     "Avec int&, n est un autre nom pour x : la modification porte sur x, qui vaut 100."),
    ("single", "Quel paramètre choisir pour une fonction qui lit (sans la modifier) une grande liste de noms ?", None,
     ["std::vector<std::string> noms", "std::vector<std::string>& noms", "const std::vector<std::string>& noms", "std::vector<std::string>* noms"], [2],
     "La référence constante évite la copie de toute la liste et interdit sa modification."),
    ("multiple", "Quelles affirmations sur les références sont exactes ?", None,
     ["Une référence doit être initialisée à sa déclaration.", "Une référence peut valoir nullptr.", "Une référence désigne toujours la même variable.", "Renvoyer une référence vers une variable locale est dangereux."], [0, 2, 3],
     "Une référence n'est jamais nulle : c'est le pointeur qui peut valoir nullptr. Les trois autres affirmations sont exactes."),
    ("single", "Deux fonctions peuvent-elles s'appeler afficher(int) et afficher(double) dans le même programme ?", None,
     ["Non, les noms doivent être uniques", "Oui, mais seulement dans des fichiers différents", "Oui, c'est la surcharge : le compilateur choisit selon le type de l'argument", "Seulement si elles renvoient des types différents"], [2],
     "La surcharge autorise un même nom avec des paramètres différents. Le type de retour seul ne suffit pas à distinguer deux fonctions."),
    ("single", "Où placer un paramètre par défaut ?", None,
     ["N'importe où dans la liste", "Les paramètres par défaut n'existent pas en C++", "En premier", "En fin de liste"], [3],
     "Les paramètres par défaut se placent à la fin : sinon le compilateur ne pourrait pas savoir à quels paramètres correspondent les arguments fournis."),
    ("single", "Que vaut s.substr(0, 3) si s vaut \"Bonjour\" ?", None,
     ["\"Bon\"", "\"onj\"", "\"Bonj\"", "\"our\""], [0],
     "substr(debut, longueur) extrait 3 caractères à partir de l'indice 0 : \"Bon\"."),
    ("single", "Que renvoie s.find('z') si s ne contient pas de 'z' ?", None,
     ["-1", "0", "std::string::npos", "Une exception"], [2],
     "find renvoie la constante std::string::npos quand l'élément est absent ; on compare le résultat à npos."),
    ("single", "Quelle est la différence entre v[i] et v.at(i) pour un std::vector ?", None,
     ["Aucune", "v[i] est interdit en C++20", "at(i) vérifie l'indice et lève std::out_of_range s'il est invalide ; v[i] ne vérifie rien", "at(i) renvoie une copie, v[i] une référence"], [2],
     "v[i] n'effectue aucun contrôle (un indice invalide est un comportement indéfini) ; at(i) contrôle et lève une exception."),
    ("single", "Qu'affiche ce programme ?", "#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> v{1, 2, 3};\n    for (auto& x : v) x *= 10;\n    std::cout << v[1] << '\\n';\n}",
     ["20", "2", "10", "30"], [0],
     "auto& donne une référence vers chaque élément : la boucle les multiplie tous par 10, et v[1] (deuxième élément) vaut 20."),
]

MODULES = [
    {
        "position": 1,
        "title": "Bases et entrées-sorties",
        "description": "Compiler un programme, utiliser variables, types et constantes, lire et afficher des données, écrire conditions et boucles.",
        "status": "published",
        "lessons": [
            ("decouvrir-cpp", "Découvrir C++",
             "Compilation, premier programme, std::cout et premiers repères depuis le C.", M1_L1, 35),
            ("variables-types", "Variables, types et constantes",
             "Types de base, initialisation par accolades, auto, const, constexpr et conversions.", M1_L2, 40),
            ("entrees-conditions-boucles", "Entrées, conditions et boucles",
             "std::cin, getline, if, switch, boucles et mise en forme avec iomanip.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Bases et entrées-sorties", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Fonctions, références, string et vector",
        "description": "Écrire des fonctions, maîtriser le passage par valeur et par référence, utiliser std::string et std::vector.",
        "status": "published",
        "lessons": [
            ("fonctions", "Les fonctions",
             "Déclaration, paramètres par défaut, surcharge, portée et récursivité.", M2_L1, 40),
            ("references", "Références et passage de paramètres",
             "Valeur, référence, référence constante, pointeurs et liaisons structurées.", M2_L2, 45),
            ("string-vector", "std::string et std::vector",
             "Texte et tableaux dynamiques, boucle d'intervalle et accès sûr aux éléments.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Fonctions, références, string et vector", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Classes et RAII",
        "description": "Créer des classes, contrôler la durée de vie des objets et gérer les ressources automatiquement.",
        "status": "published",
        "lessons": [
            ("classes-objets", "Classes et objets",
             "Attributs, méthodes, encapsulation et méthodes const.", _m35.M3_L1, 45),
            ("constructeurs-destructeurs", "Constructeurs, destructeurs et exceptions",
             "Initialiser un objet, valider ses données, suivre sa durée de vie.", _m35.M3_L2, 45),
            ("raii-pointeurs-intelligents", "RAII et pointeurs intelligents",
             "Ressources libérées automatiquement, unique_ptr, shared_ptr et déplacement.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Classes et RAII", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "La bibliothèque standard",
        "description": "Choisir le bon conteneur, utiliser les itérateurs et les algorithmes, écrire des lambdas.",
        "status": "published",
        "lessons": [
            ("conteneurs", "Les conteneurs",
             "vector, array, map, unordered_map et set : lequel choisir ?", _m35.M4_L1, 45),
            ("iterateurs-algorithmes", "Itérateurs et algorithmes",
             "sort, find, count, accumulate, ranges et suppression d'éléments.", _m35.M4_L2, 45),
            ("lambdas", "Les lambdas",
             "Fonctions anonymes, captures et algorithmes personnalisés.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — La bibliothèque standard", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Héritage, polymorphisme et mini-projet",
        "description": "Spécialiser des classes, appeler la bonne méthode à l'exécution, puis réaliser un programme complet.",
        "status": "published",
        "lessons": [
            ("heritage", "L'héritage",
             "Classes dérivées, protected, constructeurs et composition.", _m35.M5_L1, 40),
            ("polymorphisme", "Polymorphisme et classes abstraites",
             "virtual, override, destructeur virtuel et collections polymorphes.", _m35.M5_L2, 45),
            ("mini-projet", "Mini-projet : gestion d'une médiathèque",
             "Un programme complet : classes, RAII, conteneurs, algorithmes et polymorphisme.", _m35.M5_L3, 60),
        ],
        "quiz": ("Quiz — Héritage, polymorphisme et mini-projet", _m35.QUIZ_M5),
    },
]
