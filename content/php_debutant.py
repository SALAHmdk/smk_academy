"""Contenu de la formation « PHP pour débutants » (SMK Academy).

Blocs ```php pour le code, ```text pour la sortie, ```solution-php pour les corrections.
Chaque bloc ```php ou ```solution-php suivi d'un bloc ```text est exécuté par
scripts/check_code_blocks.py (PHP 8 en ligne de commande), qui compare la sortie réelle.
Les exemples côté serveur (formulaires, sessions, MySQL) ne peuvent pas s'exécuter en ligne
de commande : ils ont été relus avec soin et ne sont jamais suivis d'un bloc ```text.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("php_debutant_m3_m5", _Path(__file__).with_name("php_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "php-debutant",
    "title": "PHP pour débutants",
    "subtitle": "Créer des pages web dynamiques.",
    "description": (
        "PHP est le langage côté serveur qui génère les pages de très nombreux sites web. Cette formation part "
        "des bases (variables, conditions, boucles, tableaux, fonctions) en PHP 8 moderne, puis aborde le "
        "traitement des formulaires en toute sécurité (XSS, CSRF, mots de passe), la programmation orientée objet "
        "et l'accès à une base de données avec PDO et les requêtes préparées. Chaque leçon propose des exemples "
        "exécutés et des exercices corrigés ; la formation se termine par un livre d'or sécurisé."
    ),
    "category": "Programmation",
    "category_slug": "programmation",
    "topic": "PHP",
    "cover_label": "PHP",
    "level": "debutant",
    "duration_minutes": 660,
    "objectives": [
        "Écrire des scripts PHP 8 : variables, conditions, boucles, tableaux et fonctions",
        "Traiter des formulaires en toute sécurité (validation, XSS, CSRF, mots de passe)",
        "Organiser son code avec la programmation orientée objet",
        "Se connecter à une base de données avec PDO et des requêtes préparées",
    ],
    "prerequisites": ["HTML et CSS"],
    "status": "published",
    "is_premium": False,
    "position": 17,
}

# ---------------------------------------------------------------------------
# Module 1 — Les bases de PHP
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que PHP ?

**PHP** est un langage de programmation exécuté **côté serveur**. Quand un visiteur demande une page, le serveur web exécute le script PHP, qui **fabrique** une page HTML ; le navigateur ne reçoit que ce HTML, jamais le code PHP.

| Étape | Où ? | Que se passe-t-il ? |
|---|---|---|
| 1 | Navigateur | Le visiteur demande `https://exemple.fr/accueil.php` |
| 2 | Serveur | PHP exécute `accueil.php` (calculs, base de données…) |
| 3 | Serveur | Le script produit du HTML |
| 4 | Navigateur | Le HTML reçu est affiché |

C'est la grande différence avec JavaScript dans le navigateur : PHP a accès aux fichiers et à la base de données du serveur, mais il ne « voit » pas la page une fois envoyée.

> Comme le code PHP reste sur le serveur, le visiteur ne peut pas le lire. En revanche, il peut envoyer **n'importe quelles données** à votre script : c'est pourquoi la sécurité occupe une place importante dans cette formation.

## Installer PHP et exécuter un script

Pour suivre la formation, il vous faut PHP 8 sur votre ordinateur : soit un paquet tout-en-un (XAMPP, MAMP, Laragon…), soit PHP seul installé depuis le site officiel ou le gestionnaire de paquets de votre système. Vérifiez la version dans un terminal :

```bash
php -v
```

Deux façons d'exécuter un script :

```bash
# 1. En ligne de commande : la sortie s'affiche dans le terminal
php bonjour.php

# 2. Avec le serveur web intégré (pour le développement uniquement)
php -S localhost:8000
# puis ouvrez http://localhost:8000/bonjour.php dans le navigateur
```

> Le serveur intégré `php -S` est pratique pour apprendre, mais il n'est pas conçu pour un site en production.

## Votre premier script

Un fichier PHP porte l'extension `.php`. Le code PHP commence par la balise d'ouverture `<?php` :

```php
<?php
echo "Bonjour, SMK Academy !\n";
echo "PHP sait calculer : ";
echo 12 * 4;
echo "\n";
```

```text
Bonjour, SMK Academy !
PHP sait calculer : 48
```

- `echo` affiche une ou plusieurs valeurs.
- Chaque instruction se termine par un **point-virgule** `;` (obligatoire en PHP).
- `"\n"` est un **retour à la ligne** dans le terminal. Dans une page web, on utilise plutôt des balises HTML comme `<p>` ou `<br>`.

> Dans un fichier qui ne contient que du PHP, on **ne ferme pas** la balise avec `?>` : cela évite d'envoyer par erreur des espaces ou des lignes vides après le code.

## Mélanger PHP et HTML

Un fichier `.php` peut contenir du HTML. Tout ce qui se trouve en dehors des balises `<?php … ?>` est envoyé tel quel au navigateur :

```php
<?php $prenom = "Amina"; ?>
<!DOCTYPE html>
<html lang="fr">
  <body>
    <h1>Bonjour <?= $prenom ?> !</h1>
    <p>Nous sommes en <?= date("Y") ?>.</p>
  </body>
</html>
```

La balise courte `<?= … ?>` est un raccourci pour `<?php echo …; ?>`. Elle est idéale pour insérer une valeur dans un gabarit HTML. Le navigateur reçoit uniquement le résultat : `<h1>Bonjour Amina !</h1>`, etc.

> Plus loin dans la formation, vous apprendrez à **échapper** toute valeur venant de l'utilisateur avant de l'afficher. Retenez dès maintenant le réflexe : `<?= htmlspecialchars($valeur) ?>`.

## Les commentaires

```php
<?php
// Commentaire sur une ligne
# Autre forme de commentaire sur une ligne
/* Commentaire
   sur plusieurs lignes */
echo 2 + 3; // affiche 5
echo "\n";
```

```text
5
```

## Lire un message d'erreur

PHP indique le type d'erreur, un message, le fichier et la ligne. Voici un script avec une faute de frappe dans le nom d'une fonction :

```php
<?php
echo "Début\n";
ecrire("test");
```

```text
Début
PHP Fatal error:  Uncaught Error: Call to undefined function ecrire() in /chemin/script.php:3
Stack trace:
#0 {main}
```

Le texte « Début » s'affiche, puis le script s'arrête sur l'erreur (le message se termine par une ligne `thrown in … on line 3`, et le vrai chemin du fichier remplace `/chemin/script.php`). Dans le navigateur, avec l'affichage des erreurs activé, le même message apparaît sans le préfixe `PHP`. Le message signifie : « appel d'une fonction indéfinie `ecrire()` à la ligne 3 ». Lisez toujours le message en entier : il désigne le plus souvent le problème exact. Les principaux niveaux :

| Niveau | Effet |
|---|---|
| `Warning` (avertissement) | le script continue, mais quelque chose ne va pas |
| `Fatal error` (erreur fatale) | le script s'arrête immédiatement |
| `Parse error` (erreur de syntaxe) | le script ne démarre même pas (souvent un `;` ou une accolade oubliés) |

> En développement, affichez les erreurs (`display_errors = On` dans la configuration). En production, ne les affichez jamais aux visiteurs : enregistrez-les dans un fichier journal (*log*), car elles peuvent révéler des informations sensibles.

## À retenir

- PHP s'exécute sur le serveur et envoie du HTML au navigateur ; le code PHP n'est jamais visible par le visiteur.
- Un script commence par `<?php` ; chaque instruction se termine par `;`.
- `echo` affiche ; `<?= … ?>` insère une valeur dans du HTML.
- `php fichier.php` exécute un script dans le terminal ; `php -S localhost:8000` lance un serveur de développement.
- Les commentaires s'écrivent avec `//`, `#` ou `/* … */`.

## Exercices

### Exercice 1 — Présentation

Écrivez un script qui affiche, sur deux lignes, « Je m'appelle Lucas » puis le résultat de `365 * 24`.

```solution-php
<?php
echo "Je m'appelle Lucas\n";
echo 365 * 24;
echo "\n";
```

```text
Je m'appelle Lucas
8760
```

### Exercice 2 — Trouvez les erreurs

Ce script ne fonctionne pas. Trouvez les deux erreurs :

```text
<?php
echo "Bonjour"
echo "Au revoir;
```

```solution-text
1. Il manque le point-virgule à la fin de la première instruction : echo "Bonjour";
2. La chaîne "Au revoir n'est pas fermée : il manque le guillemet final → echo "Au revoir";
PHP signale ce type de faute par une « Parse error » (erreur de syntaxe) avant même d'exécuter le script.
```

### Exercice 3 — Côté serveur ou côté navigateur ?

Un visiteur affiche le code source d'une page `profil.php` dans son navigateur. Que voit-il : le code PHP ou autre chose ?

```solution-text
Il voit uniquement le HTML produit par le script. Le code PHP a été exécuté sur le serveur
et n'est jamais envoyé au navigateur.
```
"""

M1_L2 = r"""
## Les variables

En PHP, une **variable** commence toujours par le signe `$`. On la crée simplement en lui affectant une valeur avec `=` :

```php
<?php
$prenom = "Sofia";
$age = 25;
echo $prenom;
echo "\n";
echo $age;
echo "\n";
$age = 26;   // on peut changer la valeur
echo $age;
echo "\n";
```

```text
Sofia
25
26
```

Règles de nommage :

- après `$`, une lettre ou `_`, puis lettres, chiffres ou `_` ;
- PHP **distingue les majuscules** : `$age` et `$Age` sont deux variables différentes ;
- choisissez des noms explicites : `$prixTotal` (style *camelCase*) ou `$prix_total` (style *snake_case*), mais restez cohérent.

## Les types de base

| Type | Exemples | Rôle |
|---|---|---|
| `int` | `42`, `-7` | nombre entier |
| `float` | `3.14`, `0.5` | nombre décimal |
| `string` | `"Bonjour"`, `'Paris'` | texte (chaîne de caractères) |
| `bool` | `true`, `false` | vrai ou faux |
| `null` | `null` | absence de valeur |

La fonction `var_dump()` affiche le **type** et la **valeur** : c'est l'outil idéal pour comprendre ce que contient une variable.

```php
<?php
var_dump(42);
var_dump(3.14);
var_dump("Bonjour");
var_dump(true);
var_dump(null);
```

```text
int(42)
float(3.14)
string(7) "Bonjour"
bool(true)
NULL
```

Pour une chaîne, `var_dump` indique aussi sa longueur en **octets** (7 ici).

## Les opérateurs arithmétiques

```php
<?php
echo 7 + 2, "\n";
echo 7 - 2, "\n";
echo 7 * 2, "\n";
echo 7 / 2, "\n";
echo 7 % 2, "\n";
echo 2 ** 3, "\n";
echo intdiv(7, 2), "\n";
```

```text
9
5
14
3.5
1
8
3
```

- `%` (modulo) donne le **reste** de la division entière : 7 = 2 × 3 + 1.
- `**` est la puissance ; `intdiv()` donne le quotient entier.
- `echo` accepte plusieurs valeurs séparées par des virgules.

Raccourcis : `$score += 5;` équivaut à `$score = $score + 5;` et `$compteur++;` ajoute 1.

## Concaténer : l'opérateur point

En PHP, on assemble des chaînes avec le **point** `.` (et non `+`) :

```php
<?php
$prenom = "Lucas";
$message = "Bonjour " . $prenom . " !";
echo $message . "\n";
$message .= " Bienvenue.";
echo $message . "\n";
```

```text
Bonjour Lucas !
Bonjour Lucas ! Bienvenue.
```

`.=` ajoute du texte à la fin d'une variable.

## Guillemets simples ou doubles ?

Entre **guillemets doubles**, PHP remplace les variables par leur valeur (on parle d'**interpolation**) et interprète `\n`. Entre **guillemets simples**, le texte est pris tel quel.

```php
<?php
$ville = "Lyon";
echo "J'habite à $ville.\n";
echo 'J\'habite à $ville.';
echo "\n";
echo "Total : {$ville}-Centre\n";
```

```text
J'habite à Lyon.
J'habite à $ville.
Total : Lyon-Centre
```

Les accolades `{$variable}` délimitent clairement le nom de la variable dans une chaîne. Dans une chaîne entre guillemets simples, `\'` permet d'écrire une apostrophe.

## Comparer : `==` ou `===` ?

| Opérateur | Signification |
|---|---|
| `===` | égal **en valeur et en type** |
| `!==` | différent en valeur ou en type |
| `==` | égal après conversion éventuelle des types |
| `<`, `>`, `<=`, `>=` | inférieur, supérieur… |

```php
<?php
var_dump(42 == "42");
var_dump(42 === "42");
var_dump(1.0 === 1);
var_dump(10 <=> 5);
```

```text
bool(true)
bool(false)
bool(false)
int(1)
```

`42` (entier) et `"42"` (chaîne) sont égaux avec `==` mais pas avec `===`. L'opérateur `<=>` (dit « vaisseau spatial ») renvoie -1, 0 ou 1 selon que la valeur de gauche est inférieure, égale ou supérieure : il sert surtout pour les tris.

> Règle pratique : utilisez **`===` par défaut**. La comparaison souple `==` réserve des surprises.

## Les conversions de types

Les données venant d'un formulaire arrivent toujours sous forme de **chaînes**. On les convertit explicitement :

```php
<?php
$saisie = "19.5";
$note = (float) $saisie;
var_dump($note);
var_dump((int) "42 ans");
var_dump(is_numeric("12a"));
var_dump((bool) "0");
```

```text
float(19.5)
int(42)
bool(false)
bool(false)
```

- `(int)`, `(float)`, `(string)`, `(bool)` convertissent une valeur.
- `is_numeric()` vérifie qu'une chaîne représente bien un nombre : à utiliser **avant** de convertir une saisie.
- Attention : la chaîne `"0"` est considérée comme fausse, comme `""`, `0`, `null` et le tableau vide.

## Tester l'existence d'une valeur : `isset` et `empty`

Deux fonctions reviennent sans cesse, notamment avec les formulaires :

```php
<?php
$pseudo = "";
$ville = null;
var_dump(isset($pseudo));
var_dump(isset($ville));
var_dump(isset($inconnue));
var_dump(empty($pseudo));
```

```text
bool(true)
bool(false)
bool(false)
bool(true)
```

- `isset($x)` vaut `true` si la variable **existe et n'est pas `null`** (une chaîne vide compte comme existante) ;
- `empty($x)` vaut `true` si la variable est absente **ou** considérée comme fausse (`""`, `"0"`, `0`, `null`…).

> `empty()` est pratique, mais attention : une saisie valant `"0"` est considérée comme vide. Pour un champ texte, préférez tester `trim($saisie) === ""`.

## Les constantes

Une **constante** ne change jamais. Par convention, son nom est en majuscules et ne prend pas de `$` :

```php
<?php
const TVA = 0.2;
$prixHt = 50;
echo "Prix TTC : " . $prixHt * (1 + TVA) . " €\n";
echo "Version de PHP : " . PHP_MAJOR_VERSION . "\n";
```

```text
Prix TTC : 60 €
Version de PHP : 8
```

`PHP_MAJOR_VERSION` est une constante prédéfinie par PHP.

## À retenir

- Une variable commence par `$` ; PHP distingue les majuscules.
- Types de base : `int`, `float`, `string`, `bool`, `null` ; `var_dump()` affiche type et valeur.
- On concatène avec `.` ; les guillemets doubles interprètent les variables, les simples non.
- Préférez `===` à `==` ; convertissez explicitement les saisies avec `(int)`, `(float)` après `is_numeric()`.
- `const NOM = valeur;` déclare une constante.

## Exercices

### Exercice 1 — Facture

Avec `$quantite = 3` et `$prixUnitaire = 12.5`, affichez « Total : 37.5 € ».

```solution-php
<?php
$quantite = 3;
$prixUnitaire = 12.5;
$total = $quantite * $prixUnitaire;
echo "Total : $total €\n";
```

```text
Total : 37.5 €
```

### Exercice 2 — Pair ou impair ?

Affichez le reste de la division de 17 par 2, puis indiquez avec `var_dump` si 17 est pair (le reste vaut-il 0 ?).

```solution-php
<?php
$nombre = 17;
echo $nombre % 2, "\n";
var_dump($nombre % 2 === 0);
```

```text
1
bool(false)
```

### Exercice 3 — Prédire les types

Sans exécuter, donnez le résultat de `var_dump("5" + 3)` puis de `var_dump("5" . 3)`. Vérifiez ensuite.

```solution-php
<?php
var_dump("5" + 3);
var_dump("5" . 3);
```

```text
int(8)
string(2) "53"
```

`+` est un opérateur arithmétique : la chaîne `"5"` est convertie en nombre. `.` concatène : le nombre 3 devient du texte.
"""

M1_L3 = r"""
## Prendre une décision : `if`, `elseif`, `else`

```php
<?php
$note = 13;

if ($note >= 16) {
    echo "Très bien\n";
} elseif ($note >= 10) {
    echo "Admis\n";
} else {
    echo "Ajourné\n";
}
```

```text
Admis
```

PHP teste les conditions **dans l'ordre** et exécute le premier bloc dont la condition est vraie. Les accolades délimitent chaque bloc.

## Combiner des conditions

| Opérateur | Signification | Exemple |
|---|---|---|
| `&&` | ET : les deux conditions | `$age >= 18 && $inscrit` |
| `\|\|` | OU : au moins une | `$admin \|\| $auteur` |
| `!` | NON : inverse | `!$connecte` |

```php
<?php
$age = 20;
$aPayé = false;

if ($age >= 18 && $aPayé) {
    echo "Accès autorisé\n";
} else {
    echo "Accès refusé\n";
}
var_dump(!$aPayé);
```

```text
Accès refusé
bool(true)
```

## L'opérateur ternaire et l'opérateur `??`

Pour choisir entre deux valeurs, le **ternaire** `condition ? siVrai : siFaux` est plus court qu'un `if` :

```php
<?php
$stock = 0;
echo $stock > 0 ? "Disponible\n" : "Épuisé\n";

$parametres = ["langue" => "fr"];
$theme = $parametres["theme"] ?? "clair";
echo "Thème : $theme\n";
```

```text
Épuisé
Thème : clair
```

L'opérateur `??` (dit *null coalescing*) renvoie la valeur de gauche si elle **existe et n'est pas `null`**, sinon la valeur de droite. Il est très utilisé pour lire un champ de formulaire qui peut être absent, sans provoquer d'avertissement.

## Choisir parmi plusieurs cas : `match`

L'expression `match` (PHP 8) compare une valeur à plusieurs cas et **renvoie** un résultat :

```php
<?php
$code = 404;

$message = match ($code) {
    200 => "OK",
    301, 302 => "Redirection",
    404 => "Page introuvable",
    500 => "Erreur du serveur",
    default => "Code inconnu",
};
echo $message . "\n";
```

```text
Page introuvable
```

- La comparaison est **stricte** (`===`) : `match ("404")` ne correspondrait pas au cas `404`.
- Plusieurs valeurs peuvent partager un résultat (`301, 302`).
- Sans cas correspondant ni `default`, PHP lève une erreur `UnhandledMatchError`.

Pour tester des **intervalles**, on écrit `match (true)` :

```php
<?php
$note = 17;
$mention = match (true) {
    $note >= 16 => "Très bien",
    $note >= 14 => "Bien",
    $note >= 12 => "Assez bien",
    default => "Sans mention",
};
echo $mention . "\n";
```

```text
Très bien
```

> Vous croiserez aussi `switch`, plus ancien : il compare avec `==` (souple) et exige un `break` à la fin de chaque cas. Dans du code neuf, `match` est plus sûr et plus concis.

## Répéter : la boucle `for`

```php
<?php
for ($i = 1; $i <= 3; $i++) {
    echo "Tour n°$i\n";
}
```

```text
Tour n°1
Tour n°2
Tour n°3
```

Une boucle `for` a trois parties : l'**initialisation** (`$i = 1`), la **condition** pour continuer (`$i <= 3`) et l'**incrément** exécuté après chaque tour (`$i++`).

## La boucle `while`

`while` répète tant qu'une condition est vraie. Elle convient quand on ne connaît pas le nombre de tours à l'avance :

```php
<?php
$capital = 1000;
$annees = 0;
while ($capital < 1200) {
    $capital = $capital * 1.05;
    $annees++;
}
echo "Il faut $annees ans pour dépasser 1200 €.\n";
echo "Capital final : " . round($capital, 2) . " €\n";
```

```text
Il faut 4 ans pour dépasser 1200 €.
Capital final : 1215.51 €
```

> Vérifiez que la condition finira par devenir fausse : sinon, la boucle tourne indéfiniment (boucle infinie).

## Parcourir une liste : `foreach`

`foreach` parcourt chaque élément d'un tableau. Les tableaux seront détaillés au module 2, mais cette boucle est si courante qu'il faut la connaître dès maintenant :

```php
<?php
$fruits = ["pomme", "poire", "kiwi"];
foreach ($fruits as $fruit) {
    echo "- $fruit\n";
}
```

```text
- pomme
- poire
- kiwi
```

## La boucle `do … while`

Variante de `while`, la boucle `do … while` teste sa condition **après** le bloc : elle s'exécute donc **au moins une fois**, même si la condition est fausse dès le départ.

```php
<?php
$n = 10;
do {
    echo "n vaut $n
";
    $n++;
} while ($n < 5);

$m = 10;
while ($m < 5) {
    echo "jamais affiché
";
}
echo "Fin
";
```

```text
n vaut 10
Fin
```

La condition `$n < 5` est fausse dès le départ, mais le bloc `do` a quand même été exécuté une fois ; la boucle `while`, elle, n'a fait aucun tour. On s'en sert par exemple pour demander une saisie au moins une fois, puis la redemander tant qu'elle est invalide.

## `break` et `continue`

- `break` **arrête** la boucle ;
- `continue` **passe** directement au tour suivant.

```php
<?php
for ($i = 1; $i <= 10; $i++) {
    if ($i % 2 === 0) {
        continue;   // on saute les nombres pairs
    }
    if ($i > 7) {
        break;      // on s'arrête après 7
    }
    echo $i, " ";
}
echo "\n";
```

```text
1 3 5 7
```

## À retenir

- `if` / `elseif` / `else` teste des conditions dans l'ordre ; `&&`, `||`, `!` les combinent.
- `condition ? a : b` choisit entre deux valeurs ; `$x ?? "défaut"` fournit une valeur par défaut.
- `match` compare strictement et renvoie une valeur ; `match (true)` teste des intervalles.
- `for` pour un nombre de tours connu, `while` pour une condition, `foreach` pour parcourir un tableau.
- `break` sort de la boucle, `continue` passe au tour suivant.

## Exercices

### Exercice 1 — Tarif du cinéma

Un billet coûte 6 € pour les moins de 14 ans, 8 € pour les 65 ans et plus, 11 € sinon. Avec `match (true)`, affichez le tarif pour `$age = 70`.

```solution-php
<?php
$age = 70;
$tarif = match (true) {
    $age < 14 => 6,
    $age >= 65 => 8,
    default => 11,
};
echo "Tarif : $tarif €\n";
```

```text
Tarif : 8 €
```

### Exercice 2 — Table de multiplication

Affichez la table de 7, de 7 × 1 à 7 × 5, au format `7 x 1 = 7`.

```solution-php
<?php
for ($i = 1; $i <= 5; $i++) {
    echo "7 x $i = " . 7 * $i . "\n";
}
```

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
```

### Exercice 3 — FizzBuzz

Pour les nombres de 1 à 15, affichez « Fizz » s'ils sont divisibles par 3, « Buzz » par 5, « FizzBuzz » par les deux, et le nombre sinon, séparés par des espaces.

```solution-php
<?php
for ($n = 1; $n <= 15; $n++) {
    echo match (true) {
        $n % 15 === 0 => "FizzBuzz",
        $n % 3 === 0 => "Fizz",
        $n % 5 === 0 => "Buzz",
        default => $n,
    }, " ";
}
echo "\n";
```

```text
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

Le cas `FizzBuzz` (divisible par 15) doit être testé **en premier** : `match` s'arrête au premier cas vrai.
"""

# ---------------------------------------------------------------------------
# Module 2 — Tableaux et fonctions
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Les tableaux indexés

Un **tableau** (*array*) range plusieurs valeurs dans une seule variable. Dans un tableau **indexé**, chaque valeur a une position numérotée à partir de **0** :

```php
<?php
$villes = ["Paris", "Lyon", "Marseille"];
echo $villes[0], "\n";
echo $villes[2], "\n";
echo count($villes), "\n";

$villes[] = "Lille";      // ajoute à la fin
$villes[1] = "Nantes";    // remplace l'élément 1
print_r($villes);
```

```text
Paris
Marseille
3
Array
(
    [0] => Paris
    [1] => Nantes
    [2] => Marseille
    [3] => Lille
)
```

- `count()` donne le nombre d'éléments.
- `$tableau[] = valeur;` ajoute un élément à la fin.
- `print_r()` affiche un tableau de façon lisible : très utile pour déboguer.

## Les tableaux associatifs

Dans un tableau **associatif**, chaque valeur est rangée sous une **clé** choisie (souvent une chaîne). C'est l'équivalent d'une fiche :

```php
<?php
$etudiant = [
    "nom" => "Durand",
    "prenom" => "Léa",
    "age" => 22,
];
echo $etudiant["prenom"] . " " . $etudiant["nom"] . "\n";
$etudiant["ville"] = "Bordeaux";
echo count($etudiant), " informations\n";
var_dump(array_key_exists("email", $etudiant));
echo $etudiant["email"] ?? "pas d'email", "\n";
```

```text
Léa Durand
4 informations
bool(false)
pas d'email
```

Lire une clé qui n'existe pas provoque un avertissement (`Warning: Undefined array key`). Pour l'éviter, testez avec `array_key_exists()` / `isset()` ou utilisez `??`.

## Parcourir avec `foreach`

`foreach` peut récupérer la clé **et** la valeur :

```php
<?php
$prix = ["café" => 2.5, "thé" => 2.2, "chocolat" => 3.1];
foreach ($prix as $boisson => $montant) {
    echo "$boisson : $montant €\n";
}
```

```text
café : 2.5 €
thé : 2.2 €
chocolat : 3.1 €
```

## Les tableaux de tableaux

Une liste d'enregistrements se représente par un tableau de tableaux associatifs. C'est exactement la forme des résultats d'une base de données (module 5) :

```php
<?php
$commandes = [
    ["client" => "Amina", "montant" => 45.0],
    ["client" => "Hugo", "montant" => 120.5],
    ["client" => "Chloé", "montant" => 18.9],
];
$total = 0;
foreach ($commandes as $commande) {
    echo $commande["client"] . " : " . $commande["montant"] . " €\n";
    $total += $commande["montant"];
}
echo "Total : $total €\n";
```

```text
Amina : 45 €
Hugo : 120.5 €
Chloé : 18.9 €
Total : 184.4 €
```

Remarquez que `45.0` s'affiche `45` : PHP n'écrit pas les décimales nulles. Pour formater un montant, on utilisera `number_format()` (leçon 3).

## Fonctions utiles sur les tableaux

| Fonction | Rôle |
|---|---|
| `in_array($valeur, $t, true)` | la valeur est-elle présente ? (`true` = comparaison stricte) |
| `array_search($valeur, $t, true)` | clé de la valeur, ou `false` |
| `array_keys($t)` / `array_values($t)` | liste des clés / des valeurs |
| `array_sum($t)` | somme des valeurs |
| `max($t)` / `min($t)` | plus grande / plus petite valeur |
| `array_push($t, …)` / `array_pop($t)` | ajouter / retirer à la fin |
| `array_merge($a, $b)` | fusionner deux tableaux |

```php
<?php
$notes = [12, 15, 9, 18];
var_dump(in_array(15, $notes, true));
echo array_sum($notes) / count($notes), "\n";
echo max($notes), " / ", min($notes), "\n";
$derniere = array_pop($notes);
echo "Retirée : $derniere, reste ", count($notes), " notes\n";
```

```text
bool(true)
13.5
18 / 9
Retirée : 18, reste 3 notes
```

## Trier un tableau

| Fonction | Trie selon… | Garde les clés ? |
|---|---|---|
| `sort` / `rsort` | les valeurs, croissant / décroissant | non (renumérote) |
| `asort` / `arsort` | les valeurs | oui |
| `ksort` / `krsort` | les clés | oui |
| `usort` | une fonction de comparaison | non |

Ces fonctions **modifient** le tableau directement et renvoient `true` :

```php
<?php
$scores = ["Léo" => 14, "Inès" => 18, "Tom" => 11];
arsort($scores);
print_r($scores);

$nombres = [5, 3, 9, 1];
sort($nombres);
echo implode(", ", $nombres), "\n";
```

```text
Array
(
    [Inès] => 18
    [Léo] => 14
    [Tom] => 11
)
1, 3, 5, 9
```

`implode(", ", $tableau)` assemble les éléments en une chaîne, séparés par `", "`.

Pour trier des enregistrements selon un champ, `usort` utilise une fonction de comparaison ; l'opérateur `<=>` la rend très courte :

```php
<?php
$produits = [
    ["nom" => "Clavier", "prix" => 49],
    ["nom" => "Souris", "prix" => 19],
    ["nom" => "Écran", "prix" => 189],
];
usort($produits, fn($a, $b) => $a["prix"] <=> $b["prix"]);
foreach ($produits as $p) {
    echo $p["nom"], " (", $p["prix"], " €)\n";
}
```

```text
Souris (19 €)
Clavier (49 €)
Écran (189 €)
```

`fn($a, $b) => …` est une **fonction fléchée**, que vous découvrirez en détail à la leçon suivante.

## À retenir

- Tableau indexé : positions à partir de 0 ; tableau associatif : clés choisies (`"nom" => "Durand"`).
- `$t[] = x` ajoute ; `count()` compte ; `print_r()` affiche pour déboguer.
- `foreach ($t as $cle => $valeur)` parcourt clés et valeurs.
- Avant de lire une clé incertaine : `isset()`, `array_key_exists()` ou `??`.
- `sort`, `asort`, `ksort`, `usort` trient en modifiant le tableau.

## Exercices

### Exercice 1 — Moyenne et meilleure note

Avec `$notes = ["Maths" => 14, "Français" => 11, "Anglais" => 17]`, affichez la moyenne arrondie à 2 décimales et la matière de la meilleure note.

```solution-php
<?php
$notes = ["Maths" => 14, "Français" => 11, "Anglais" => 17];
$moyenne = array_sum($notes) / count($notes);
echo "Moyenne : " . round($moyenne, 2) . "\n";
$meilleure = array_search(max($notes), $notes, true);
echo "Meilleure matière : $meilleure\n";
```

```text
Moyenne : 14
Meilleure matière : Anglais
```

### Exercice 2 — Stock bas

À partir du tableau ci-dessous, affichez uniquement les produits dont le stock est inférieur à 5.

```solution-php
<?php
$stock = ["stylos" => 120, "cahiers" => 4, "classeurs" => 2, "gommes" => 35];
foreach ($stock as $produit => $quantite) {
    if ($quantite < 5) {
        echo "$produit : $quantite\n";
    }
}
```

```text
cahiers : 4
classeurs : 2
```

### Exercice 3 — Classement

Triez ces joueurs par score décroissant et affichez le classement `1. Nom (score)`.

```solution-php
<?php
$joueurs = [
    ["nom" => "Nora", "score" => 870],
    ["nom" => "Yanis", "score" => 1240],
    ["nom" => "Emma", "score" => 990],
];
usort($joueurs, fn($a, $b) => $b["score"] <=> $a["score"]);
foreach ($joueurs as $rang => $j) {
    echo ($rang + 1) . ". {$j['nom']} ({$j['score']})\n";
}
```

```text
1. Yanis (1240)
2. Emma (990)
3. Nora (870)
```

Inverser `$a` et `$b` dans la comparaison donne l'ordre décroissant. Après `usort`, les clés sont renumérotées à partir de 0 : `$rang + 1` donne la place.
"""

M2_L2 = r"""
## Déclarer et appeler une fonction

Une **fonction** regroupe des instructions sous un nom pour les réutiliser. Elle reçoit des **paramètres** et peut **renvoyer** une valeur avec `return` :

```php
<?php
function prixTtc(float $prixHt, float $taux): float
{
    return $prixHt * (1 + $taux);
}

echo prixTtc(100, 0.2), "\n";
echo prixTtc(19.99, 0.055), "\n";
```

```text
120
21.08945
```

- `float $prixHt` : le paramètre est **typé** (*type declaration*) ; PHP vérifie le type reçu.
- `: float` après les parenthèses indique le **type de retour**.
- `return` renvoie la valeur et **termine** la fonction.

Les types courants : `int`, `float`, `string`, `bool`, `array`, `void` (ne renvoie rien), `?string` (une chaîne **ou** `null`), `int|float` (l'un ou l'autre : type *union*).

## Le typage strict

Par défaut, PHP convertit quand il le peut : passer `"100"` à un paramètre `float` fonctionne. En ajoutant `declare(strict_types=1);` **tout en haut du fichier**, PHP refuse les conversions implicites et signale l'erreur. C'est une bonne pratique dans du code neuf :

```php
<?php
declare(strict_types=1);

function doubler(int $n): int
{
    return $n * 2;
}

echo doubler(21), "\n";
try {
    echo doubler("21");
} catch (TypeError $e) {
    echo "Appel refusé : ", $e::class, "\n";
}
```

```text
42
Appel refusé : TypeError
```

Le bloc `try … catch` intercepte l'erreur ; vous l'étudierez en détail au module 4. Le message complet de l'erreur, `doubler(): Argument #1 ($n) must be of type int, string given`, indique précisément le paramètre fautif et le type reçu.

## Valeurs par défaut et arguments nommés

Un paramètre peut avoir une **valeur par défaut** ; il devient alors facultatif. Depuis PHP 8, on peut aussi passer les arguments **par leur nom**, dans n'importe quel ordre :

```php
<?php
function saluer(string $prenom, string $formule = "Bonjour", bool $poli = true): string
{
    $fin = $poli ? ", ravi de vous voir." : " !";
    return "$formule $prenom$fin";
}

echo saluer("Amina"), "\n";
echo saluer("Hugo", "Salut", false), "\n";
echo saluer("Chloé", poli: false), "\n";
```

```text
Bonjour Amina, ravi de vous voir.
Salut Hugo !
Bonjour Chloé !
```

Les **arguments nommés** (`poli: false`) évitent de répéter les valeurs par défaut et rendent l'appel plus lisible.

## La portée des variables

Une variable créée **dans** une fonction n'existe que dans cette fonction (portée **locale**). Et une fonction ne voit pas les variables du reste du script :

```php
<?php
$taux = 0.2;

function calculer(float $montant): float
{
    // $taux n'existe pas ici : on le passe en paramètre
    return $montant * 0.2;
}

function calculerAvecTaux(float $montant, float $taux): float
{
    return $montant * $taux;
}

echo calculer(50), "\n";
echo calculerAvecTaux(50, $taux), "\n";
```

```text
10
10
```

> Passez les données dont une fonction a besoin **en paramètres**. Le mot-clé `global` existe, mais il rend le code difficile à suivre et à tester.

## Les fonctions anonymes et fléchées

Une fonction peut être rangée dans une variable ou passée à une autre fonction. La **fonction fléchée** `fn(…) => expression` (PHP 7.4 et plus) renvoie directement le résultat d'une expression et **voit automatiquement** les variables extérieures :

```php
<?php
$remise = 0.1;
$appliquerRemise = fn(float $prix): float => $prix * (1 - $remise);
echo $appliquerRemise(80), "\n";

// Fonction anonyme classique : les variables extérieures passent par use
$ajouterTaxe = function (float $prix) use ($remise): float {
    $reduit = $prix * (1 - $remise);
    return round($reduit * 1.2, 2);
};
echo $ajouterTaxe(80), "\n";
```

```text
72
86.4
```

## Transformer des tableaux : `array_map`, `array_filter`, `array_reduce`

Ces trois fonctions, associées aux fonctions fléchées, remplacent beaucoup de boucles :

```php
<?php
$prixHt = [10, 25, 40, 8];

$prixTtc = array_map(fn($p) => $p * 1.2, $prixHt);
echo implode(" | ", $prixTtc), "\n";

$chers = array_filter($prixHt, fn($p) => $p >= 20);
print_r($chers);

$total = array_reduce($prixHt, fn($somme, $p) => $somme + $p, 0);
echo "Total HT : $total\n";
```

```text
12 | 30 | 48 | 9.6
Array
(
    [1] => 25
    [2] => 40
)
Total HT : 83
```

| Fonction | Rôle | Résultat |
|---|---|---|
| `array_map(f, $t)` | applique `f` à chaque élément | tableau de même taille |
| `array_filter($t, f)` | garde les éléments pour lesquels `f` renvoie `true` | tableau plus court, **clés conservées** |
| `array_reduce($t, f, départ)` | combine tous les éléments en une valeur | une seule valeur |

> Attention à l'ordre des arguments : `array_map` prend la fonction **en premier**, `array_filter` **en second**. Et `array_filter` garde les clés d'origine (1 et 2 ci-dessus) : appliquez `array_values()` si vous voulez une liste renumérotée.

## À retenir

- `function nom(type $param): typeRetour { … return …; }` ; typez paramètres et retours.
- `declare(strict_types=1);` en tête de fichier interdit les conversions implicites.
- Valeurs par défaut pour les paramètres facultatifs ; arguments nommés : `saluer("Chloé", poli: false)`.
- Les variables d'une fonction sont locales ; passez les données en paramètres.
- `fn($x) => …` est une fonction fléchée ; `array_map`, `array_filter`, `array_reduce` transforment des tableaux.

## Exercices

### Exercice 1 — Mention

Écrivez une fonction `mention(float $note): string` qui renvoie « Très bien » (≥ 16), « Bien » (≥ 14), « Assez bien » (≥ 12), « Passable » (≥ 10) ou « Ajourné ». Testez-la avec 15 et 8.

```solution-php
<?php
declare(strict_types=1);

function mention(float $note): string
{
    return match (true) {
        $note >= 16 => "Très bien",
        $note >= 14 => "Bien",
        $note >= 12 => "Assez bien",
        $note >= 10 => "Passable",
        default => "Ajourné",
    };
}

echo mention(15), "\n";
echo mention(8), "\n";
```

```text
Bien
Ajourné
```

Avec `strict_types`, passer l'entier `15` à un paramètre `float` reste autorisé : c'est la seule conversion que le mode strict accepte.

### Exercice 2 — Noms en majuscules

Avec `array_map` et `strtoupper`, transformez `["ada", "linus", "grace"]` en majuscules, puis affichez-les séparés par des virgules.

```solution-php
<?php
$noms = ["ada", "linus", "grace"];
$majuscules = array_map(fn($n) => strtoupper($n), $noms);
echo implode(", ", $majuscules), "\n";
```

```text
ADA, LINUS, GRACE
```

On peut aussi écrire `array_map('strtoupper', $noms)` : le nom d'une fonction sous forme de chaîne est accepté.

### Exercice 3 — Total d'un panier

Écrivez une fonction `totalPanier(array $panier): float` qui renvoie la somme des `prix * quantite`, avec `array_reduce`.

```solution-php
<?php
function totalPanier(array $panier): float
{
    return array_reduce(
        $panier,
        fn(float $total, array $ligne) => $total + $ligne["prix"] * $ligne["quantite"],
        0.0
    );
}

$panier = [
    ["produit" => "Cahier", "prix" => 3.5, "quantite" => 4],
    ["produit" => "Stylo", "prix" => 1.2, "quantite" => 10],
];
echo totalPanier($panier), " €\n";
```

```text
26 €
```
"""

M2_L3 = r"""
## Mesurer et transformer du texte

PHP propose de nombreuses fonctions sur les chaînes. Point important : les fonctions historiques (`strlen`, `strtoupper`, `substr`) comptent en **octets** et non en caractères. Pour un texte en français (accents) encodé en UTF-8, utilisez les versions **`mb_`** (*multibyte*) :

```php
<?php
$mot = "été";
echo strlen($mot), "\n";
echo mb_strlen($mot), "\n";
echo strtoupper($mot), "\n";
echo mb_strtoupper($mot), "\n";
```

```text
5
3
éTé
ÉTÉ
```

`strlen` compte 5 octets, car chaque « é » occupe 2 octets en UTF-8 ; `mb_strlen` compte bien 3 caractères. `strtoupper` ne sait pas mettre « é » en majuscule, `mb_strtoupper` oui.

## Les fonctions courantes

| Fonction | Rôle | Exemple → résultat |
|---|---|---|
| `trim($s)` | retire les espaces au début et à la fin | `"  a  "` → `"a"` |
| `mb_strtolower($s)` | minuscules | `"ÉTÉ"` → `"été"` |
| `ucfirst($s)` | première lettre en majuscule | `"paris"` → `"Paris"` |
| `str_contains($s, $x)` | contient `$x` ? (PHP 8) | `true` / `false` |
| `str_starts_with` / `str_ends_with` | commence / finit par ? (PHP 8) | `true` / `false` |
| `str_replace($a, $b, $s)` | remplace `$a` par `$b` | |
| `mb_substr($s, $debut, $long)` | extrait une partie | |
| `explode($sep, $s)` | découpe en tableau | `"a,b"` → `["a", "b"]` |
| `implode($sep, $t)` | assemble un tableau | `["a", "b"]` → `"a,b"` |

```php
<?php
$email = "  Lea.Martin@Exemple.fr ";
$propre = mb_strtolower(trim($email));
echo "[$propre]\n";
var_dump(str_ends_with($propre, "@exemple.fr"));

$phrase = "PHP est lent, PHP est vieux";
echo str_replace(["lent", "vieux"], ["rapide", "moderne"], $phrase), "\n";

$tags = explode(",", "php,web,sécurité");
echo count($tags), " tags, le dernier : ", $tags[2], "\n";
echo mb_substr("Bienvenue", 0, 4), "…\n";
```

```text
[lea.martin@exemple.fr]
bool(true)
PHP est rapide, PHP est moderne
3 tags, le dernier : sécurité
Bien…
```

> `trim()` est indispensable sur les saisies de formulaire : un espace invisible en fin d'email suffit à faire échouer une comparaison.

## Formater des nombres et des textes

`number_format()` formate un nombre (décimales, séparateurs) ; `sprintf()` construit une chaîne à partir d'un **modèle** et de valeurs :

```php
<?php
$montant = 1234.5;
echo number_format($montant, 2, ",", " "), " €\n";

$ligne = sprintf("%-10s|%6.2f €|%03d", "Clavier", 49.9, 7);
echo $ligne, "\n";
printf("%s a obtenu %d/%d\n", "Inès", 17, 20);
```

```text
1 234,50 €
Clavier   | 49.90 €|007
Inès a obtenu 17/20
```

| Marqueur | Signification |
|---|---|
| `%s` | chaîne |
| `%d` | entier |
| `%.2f` | nombre décimal avec 2 décimales |
| `%-10s` | chaîne alignée à gauche sur 10 caractères |
| `%03d` | entier sur 3 chiffres, complété par des zéros |

`printf()` affiche directement le résultat, alors que `sprintf()` le renvoie.

## Les dates

`date()` formate la date actuelle ; la classe `DateTimeImmutable` permet de calculer sur des dates. Les exemples ci-dessous utilisent une date **fixée** pour donner toujours le même résultat :

```php
<?php
$debut = new DateTimeImmutable("2026-03-02");
echo $debut->format("d/m/Y"), "\n";
$fin = $debut->modify("+6 weeks");
echo "Fin de la formation : ", $fin->format("d/m/Y"), "\n";
echo "Durée : ", $debut->diff($fin)->days, " jours\n";
```

```text
02/03/2026
Fin de la formation : 13/04/2026
Durée : 42 jours
```

Lettres de format courantes : `d` (jour sur 2 chiffres), `m` (mois), `Y` (année sur 4 chiffres), `H:i` (heures:minutes). Les dates utilisent le **fuseau horaire** configuré (`date.timezone` dans la configuration, ou `date_default_timezone_set("Europe/Paris")`).

## Découper son code en fichiers : `require`

Dès qu'un site grandit, on range les fonctions dans des fichiers séparés, qu'on inclut là où on en a besoin :

```php
<?php
// fichier fonctions.php
declare(strict_types=1);

function formaterPrix(float $prix): string
{
    return number_format($prix, 2, ",", " ") . " €";
}
```

```php
<?php
// fichier index.php
declare(strict_types=1);

require_once __DIR__ . '/fonctions.php';

echo formaterPrix(19.9);   // 19,90 €
```

| Instruction | Si le fichier est absent | Si déjà inclus |
|---|---|---|
| `require` | erreur fatale, le script s'arrête | inclus à nouveau |
| `require_once` | erreur fatale | **ignoré** |
| `include` | simple avertissement | inclus à nouveau |

- Préférez `require_once` pour les fichiers de fonctions ou de configuration : une fonction déclarée deux fois provoquerait une erreur.
- `__DIR__` est le dossier du fichier courant : il rend le chemin fiable quel que soit le dossier depuis lequel le script est lancé.

On utilise aussi l'inclusion pour les morceaux de page communs (en-tête, pied de page) : `require __DIR__ . '/entete.php';`.

> Ne construisez jamais un chemin d'inclusion à partir d'une donnée de l'utilisateur (`require $_GET['page']`) : un attaquant pourrait faire inclure un fichier de son choix.

## À retenir

- Pour du texte UTF-8 accentué, utilisez les fonctions `mb_` (`mb_strlen`, `mb_strtoupper`, `mb_substr`).
- `trim`, `str_contains`, `str_replace`, `explode`, `implode` couvrent la plupart des besoins.
- `number_format` et `sprintf` formatent nombres et textes.
- `DateTimeImmutable` calcule sur les dates (`modify`, `diff`, `format`).
- `require_once __DIR__ . '/fichier.php'` inclut un fichier une seule fois, avec un chemin fiable.

## Exercices

### Exercice 1 — Initiales

Écrivez une fonction `initiales(string $nomComplet): string` qui renvoie les initiales en majuscules, séparées par des points : « marie curie » → « M.C. ».

```solution-php
<?php
function initiales(string $nomComplet): string
{
    $mots = explode(" ", trim($nomComplet));
    $lettres = array_map(fn($m) => mb_strtoupper(mb_substr($m, 0, 1)) . ".", $mots);
    return implode("", $lettres);
}

echo initiales("marie curie"), "\n";
echo initiales("émile zola"), "\n";
```

```text
M.C.
É.Z.
```

### Exercice 2 — Ticket de caisse

Affichez chaque article aligné, le prix avec deux décimales et une virgule, puis le total.

```solution-php
<?php
$articles = ["Pain" => 1.3, "Fromage" => 6.85, "Pommes" => 3];
$total = 0;
foreach ($articles as $nom => $prix) {
    printf("%-10s %8s €\n", $nom, number_format($prix, 2, ",", " "));
    $total += $prix;
}
printf("%-10s %8s €\n", "TOTAL", number_format($total, 2, ",", " "));
```

```text
Pain           1,30 €
Fromage        6,85 €
Pommes         3,00 €
TOTAL         11,15 €
```

### Exercice 3 — Slug d'article

Transformez un titre en « slug » d'URL : minuscules, espaces remplacés par des tirets, espaces en trop supprimés. « Mon Premier Article » → « mon-premier-article ».

```solution-php
<?php
function slug(string $titre): string
{
    return str_replace(" ", "-", mb_strtolower(trim($titre)));
}

echo slug("  Mon Premier Article "), "\n";
```

```text
mon-premier-article
```

Une version complète retirerait aussi les accents et les caractères spéciaux ; celle-ci suffit pour des titres simples.
"""

QUIZ_M1 = [
    ("single", "Où le code PHP est-il exécuté ?", None,
     ["Dans le navigateur du visiteur", "Sur le serveur, qui envoie ensuite du HTML", "Dans la base de données", "Dans l'éditeur de code"], [1],
     "PHP s'exécute côté serveur : le navigateur reçoit uniquement le HTML produit, jamais le code PHP."),
    ("single", "Par quel caractère commence le nom d'une variable PHP ?", None,
     ["#", "@", "$", "&"], [2],
     "Toute variable PHP commence par $, par exemple $prenom."),
    ("single", "Qu'affiche ce code ?", "<?php\n$ville = \"Lyon\";\necho 'Ville : $ville';",
     ["Ville : Lyon", "Ville : $ville", "Ville :", "Une erreur"], [1],
     "Entre guillemets simples, PHP n'interprète pas les variables : le texte $ville est affiché tel quel."),
    ("single", "Quel opérateur concatène deux chaînes en PHP ?", None,
     ["+", ".", "&", ","], [1],
     "En PHP, on assemble des chaînes avec le point : \"Bonjour \" . $prenom."),
    ("single", "Que renvoie var_dump(42 === \"42\") ?", None,
     ["bool(true)", "bool(false)", "int(42)", "Une erreur"], [1],
     "=== compare la valeur ET le type : un entier et une chaîne ne sont jamais identiques."),
    ("single", "Que vaut 17 % 5 ?", None,
     ["3.4", "3", "2", "12"], [2],
     "% donne le reste de la division entière : 17 = 5 × 3 + 2."),
    ("single", "Que vaut $theme après ce code ?", "<?php\n$options = [\"langue\" => \"fr\"];\n$theme = $options[\"theme\"] ?? \"clair\";",
     ["null", "\"fr\"", "\"clair\"", "Une erreur Undefined array key"], [2],
     "?? renvoie la valeur de droite quand la clé de gauche n'existe pas (ou vaut null), sans avertissement."),
    ("multiple", "Quelles affirmations sur match sont exactes ?", None,
     ["match compare avec === (comparaison stricte)", "match renvoie une valeur", "Chaque cas doit se terminer par break", "Sans cas correspondant ni default, PHP lève une UnhandledMatchError"], [0, 1, 3],
     "match est une expression stricte qui renvoie une valeur et lève UnhandledMatchError si aucun cas ne correspond. C'est switch, pas match, qui exige des break."),
    ("single", "Combien de fois ce code affiche-t-il « x » ?", "<?php\nfor ($i = 0; $i < 6; $i += 2) {\n    echo \"x\";\n}",
     ["2", "3", "6", "7"], [1],
     "$i prend les valeurs 0, 2 et 4 ; à 6, la condition $i < 6 est fausse. La boucle tourne donc 3 fois."),
    ("true_false", "Dans un fichier qui ne contient que du PHP, il est recommandé de ne pas écrire la balise de fermeture ?>.", None,
     ["Vrai", "Faux"], [0],
     "Omettre ?> évite d'envoyer par accident des espaces ou lignes vides après le code, ce qui peut casser l'envoi d'en-têtes HTTP."),
]

QUIZ_M2 = [
    ("single", "Que contient $t[1] après ce code ?", "<?php\n$t = [\"a\", \"b\", \"c\"];\n$t[] = \"d\";",
     ["\"a\"", "\"b\"", "\"c\"", "\"d\""], [1],
     "Les positions commencent à 0 : $t[1] est le deuxième élément, \"b\". $t[] = \"d\" ajoute en position 3."),
    ("single", "Quelle syntaxe crée un tableau associatif ?", None,
     ["[\"nom\" : \"Léa\"]", "[\"nom\" => \"Léa\"]", "{\"nom\" = \"Léa\"}", "array(nom -> \"Léa\")"], [1],
     "En PHP, une clé est associée à sa valeur avec => : [\"nom\" => \"Léa\"]."),
    ("single", "Quelle boucle récupère à la fois la clé et la valeur ?", None,
     ["foreach ($t as $valeur)", "foreach ($t as $cle => $valeur)", "for ($cle in $t)", "while ($t => $valeur)"], [1],
     "foreach ($t as $cle => $valeur) fournit la clé et la valeur à chaque tour."),
    ("multiple", "Quels moyens évitent l'avertissement « Undefined array key » ?", None,
     ["isset($t[\"cle\"])", "array_key_exists(\"cle\", $t)", "$t[\"cle\"] ?? \"défaut\"", "echo $t[\"cle\"]"], [0, 1, 2],
     "isset, array_key_exists et ?? vérifient l'existence de la clé. Un echo direct d'une clé absente provoque l'avertissement."),
    ("single", "Quelle fonction trie un tableau associatif selon ses valeurs en gardant les clés ?", None,
     ["sort", "asort", "ksort", "array_values"], [1],
     "asort trie par valeur et conserve l'association clé-valeur ; sort renumérote, ksort trie par clé."),
    ("single", "Qu'affiche ce code ?", "<?php\nfunction saluer(string $nom, string $formule = \"Bonjour\"): string\n{\n    return \"$formule $nom\";\n}\necho saluer(\"Inès\");",
     ["Bonjour Inès", "Inès Bonjour", " Inès", "Une erreur : il manque un argument"], [0],
     "Le paramètre $formule a une valeur par défaut, \"Bonjour\" : il est donc facultatif."),
    ("single", "Avec declare(strict_types=1), que se passe-t-il si l'on passe \"21\" à un paramètre int ?", None,
     ["La chaîne est convertie en 21", "Une TypeError est levée", "La fonction reçoit null", "Un simple avertissement est affiché"], [1],
     "Le mode strict refuse les conversions implicites : passer une chaîne à un paramètre int lève une TypeError."),
    ("single", "Que renvoie array_map(fn($x) => $x * 2, [1, 2, 3]) ?", None,
     ["[2, 4, 6]", "12", "[1, 2, 3, 1, 2, 3]", "[2]"], [0],
     "array_map applique la fonction à chaque élément et renvoie un tableau de même taille : [2, 4, 6]."),
    ("single", "Pourquoi utiliser mb_strlen plutôt que strlen sur « été » ?", None,
     ["mb_strlen est plus rapide", "strlen compte des octets : il renvoie 5 au lieu de 3 caractères", "strlen n'existe plus en PHP 8", "mb_strlen supprime les accents"], [1],
     "En UTF-8, « é » occupe 2 octets ; strlen compte les octets (5), mb_strlen les caractères (3)."),
    ("true_false", "require_once inclut un fichier une seule fois, même s'il est demandé plusieurs fois.", None,
     ["Vrai", "Faux"], [0],
     "require_once ignore un fichier déjà inclus : on évite ainsi de déclarer deux fois les mêmes fonctions."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les bases de PHP",
        "description": "Exécuter un script, utiliser variables, types et opérateurs, prendre des décisions et répéter.",
        "status": "published",
        "lessons": [
            ("decouvrir-php", "Découvrir PHP",
             "Le rôle de PHP côté serveur, installer, exécuter et mélanger PHP et HTML.", M1_L1, 40),
            ("variables-types", "Variables, types et opérateurs",
             "Variables, types de base, concaténation, comparaisons et conversions.", M1_L2, 45),
            ("conditions-boucles", "Conditions et boucles",
             "if, match, opérateur ??, for, while, foreach, break et continue.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Les bases de PHP", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Tableaux et fonctions",
        "description": "Organiser les données dans des tableaux, écrire des fonctions typées et manipuler textes et dates.",
        "status": "published",
        "lessons": [
            ("tableaux", "Les tableaux",
             "Tableaux indexés et associatifs, parcours, fonctions utiles et tris.", M2_L1, 45),
            ("fonctions", "Les fonctions",
             "Types, strict_types, valeurs par défaut, arguments nommés et fonctions fléchées.", M2_L2, 45),
            ("chaines-dates-fichiers", "Chaînes, dates et organisation du code",
             "Fonctions mb_, formatage, dates et inclusion de fichiers.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Tableaux et fonctions", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Formulaires et sécurité",
        "description": "Recevoir des données, les valider, les afficher sans faille XSS et protéger sessions, mots de passe et formulaires.",
        "status": "published",
        "lessons": [
            ("formulaires", "Recevoir les données d'un formulaire",
             "GET et POST, $_GET et $_POST, lire les champs sans erreur.", _m35.M3_L1, 45),
            ("validation-xss", "Valider les données et éviter le XSS",
             "Validation côté serveur, htmlspecialchars et redirection après envoi.", _m35.M3_L2, 45),
            ("sessions-mots-de-passe-csrf", "Sessions, mots de passe et CSRF",
             "$_SESSION, cookies, password_hash et jeton anti-CSRF.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Formulaires et sécurité", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Programmation orientée objet",
        "description": "Créer des classes et des objets, utiliser héritage et interfaces, gérer les erreurs avec les exceptions.",
        "status": "published",
        "lessons": [
            ("classes-objets", "Classes et objets",
             "Propriétés typées, constructeur, méthodes, visibilité et readonly.", _m35.M4_L1, 45),
            ("heritage-interfaces", "Héritage, interfaces et membres statiques",
             "extends, classes abstraites, interfaces et static.", _m35.M4_L2, 45),
            ("exceptions-enums", "Exceptions, énumérations et espaces de noms",
             "try/catch/finally, exceptions personnalisées, enum et namespace.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Programmation orientée objet", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Base de données avec PDO",
        "description": "Se connecter à une base, lire et écrire avec des requêtes préparées, puis construire un livre d'or sécurisé.",
        "status": "published",
        "lessons": [
            ("pdo-connexion", "Se connecter avec PDO",
             "DSN, options, gestion des erreurs et lecture des résultats.", _m35.M5_L1, 45),
            ("requetes-preparees", "Requêtes préparées et injection SQL",
             "prepare, execute, paramètres, insertion, mise à jour et transactions.", _m35.M5_L2, 45),
            ("mini-projet-livre-or", "Mini-projet : un livre d'or sécurisé",
             "Formulaire, validation, CSRF, PDO et affichage échappé réunis.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Base de données avec PDO", _m35.QUIZ_M5),
    },
]
