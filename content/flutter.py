"""Contenu de la formation « Flutter » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content flutter --json`
produit content/build/flutter.json.

Aucun SDK Dart ni Flutter n'était disponible lors de la rédaction : le code a été relu avec soin,
mais n'a été ni compilé ni exécuté. Les sorties ```text ne sont données que pour de petits
programmes Dart dont le résultat est certain (logique vérifiée par transposition en Python).

Markdown : blocs ```dart pour le code, ```text pour les sorties, ```yaml pour pubspec.yaml,
```solution-dart / ```solution-text pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("flutter_m3_m5", _Path(__file__).with_name("flutter_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "flutter",
    "title": "Flutter",
    "subtitle": "Une seule base de code pour Android et iOS.",
    "description": (
        "Apprenez à créer des applications mobiles pour Android et iOS à partir d'une seule base de code. "
        "Vous commencez par le langage Dart (types, null safety, classes, programmation asynchrone), puis "
        "vous construisez des interfaces avec les widgets de Flutter : mise en page, Material 3, listes, "
        "formulaires, navigation et gestion d'état. La formation se termine par les appels réseau, le "
        "stockage local, les tests, la publication et un mini-projet complet de carnet de recettes."
    ),
    "category": "Développement mobile",
    "category_slug": "developpement-mobile",
    "topic": "Flutter",
    "cover_label": "Fl",
    "level": "intermediaire",
    "duration_minutes": 720,
    "objectives": [
        "Programmer en Dart",
        "Construire des interfaces avec des widgets",
        "Gérer l'état d'une application",
    ],
    "prerequisites": [
        "Bases d'un langage de programmation",
    ],
    "status": "published",
    "is_premium": False,
    "position": 55,
}

# ---------------------------------------------------------------------------
# Module 1 — Les bases de Dart
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Flutter en quelques mots

**Flutter** est un kit de développement d'interfaces (*framework* UI) open source créé par Google. Son idée centrale : écrire **une seule base de code** et obtenir des applications pour Android et iOS, mais aussi pour le web et les ordinateurs (Windows, macOS, Linux).

Contrairement à d'autres outils qui assemblent les composants natifs de chaque système, Flutter **dessine lui-même** chaque élément de l'écran (boutons, textes, listes) grâce à son propre moteur de rendu. Résultat : une application a la même apparence et le même comportement sur tous les appareils, et vous gardez un contrôle fin sur chaque pixel.

Les applications Flutter s'écrivent en **Dart**, un langage lui aussi conçu par Google. Avant de construire des écrans, ce premier module vous donne les bases de Dart dont vous aurez besoin.

## Pourquoi Dart ?

| Atout | Ce que cela vous apporte |
|---|---|
| Typage statique | Les erreurs de type sont détectées avant l'exécution, dans l'éditeur. |
| *Null safety* (sûreté vis-à-vis de null) | Une variable ne peut contenir `null` que si son type l'autorise explicitement. |
| Compilation JIT en développement | Le *hot reload* applique vos modifications en une seconde environ, sans perdre l'état de l'application. |
| Compilation AOT en production | L'application publiée est compilée en code machine natif, donc rapide au démarrage. |

**JIT** (*just in time*) signifie « compilé au fil de l'exécution » ; **AOT** (*ahead of time*) signifie « compilé à l'avance ». Si vous connaissez Java, JavaScript ou Kotlin, la syntaxe de Dart vous paraîtra familière : accolades, points-virgules, classes.

## Où pratiquer ?

- **DartPad** (dartpad.dev) exécute du Dart, et même de petites applications Flutter, directement dans le navigateur. C'est idéal pour les modules 1 et 2.
- Pour créer de vraies applications, installez le **SDK Flutter** (il contient Dart) en suivant le guide officiel de flutter.dev, puis lancez `flutter doctor` : cette commande vérifie votre installation et vous dit ce qui manque (Android Studio, Xcode sur Mac…).
- Un éditeur comme VS Code ou Android Studio, avec l'extension Flutter, complète l'ensemble.

> Les exemples de cette formation ont été relus avec soin, mais ils n'ont pas pu être exécutés dans notre environnement de rédaction. Si un exemple ne se comporte pas comme prévu chez vous, l'éditeur vous indiquera la ligne en cause, et la documentation officielle de Dart et de Flutter fait foi.

## Votre premier programme

Tout programme Dart démarre par la fonction `main` :

```dart
void main() {
  print('Bonjour Flutter !');
}
```

```text
Bonjour Flutter !
```

`void` indique que la fonction ne renvoie rien ; `print` affiche une ligne dans la console. Chaque instruction se termine par un point-virgule. Les textes s'écrivent entre apostrophes `'…'` ou entre guillemets `"…"` : les deux sont équivalents.

## Déclarer des variables

```dart
void main() {
  var prenom = 'Amina';
  int age = 24;
  double taille = 1.68;
  bool inscrite = true;

  print('$prenom a $age ans.');
  print('Taille : $taille m');
  print('Dans 10 ans : ${age + 10} ans');
  print('Inscrite : $inscrite');
}
```

```text
Amina a 24 ans.
Taille : 1.68 m
Dans 10 ans : 34 ans
Inscrite : true
```

- `var` laisse Dart **déduire** le type à partir de la valeur (ici `String`). Le type est ensuite fixé : `prenom = 42;` provoquerait une erreur.
- On peut aussi écrire le type explicitement : `int age = 24;`.
- L'**interpolation** insère une valeur dans un texte : `$variable`, ou `${expression}` pour un calcul.

## final et const : des valeurs qui ne changent pas

| Mot-clé | Signification | Exemple |
|---|---|---|
| `var` | variable modifiable | `var score = 0; score = 5;` |
| `final` | affectée **une seule fois**, valeur connue à l'exécution | `final debut = DateTime.now();` |
| `const` | constante connue **dès la compilation** | `const tva = 0.2;` |

```dart
void main() {
  const tauxTva = 0.2;
  final prixHt = 49.0;
  // tauxTva = 0.1;   // erreur : une constante ne se réaffecte pas
  // prixHt = 39.0;   // erreur : une variable final non plus
  print((prixHt * (1 + tauxTva)).toStringAsFixed(2));
}
```

```text
58.80
```

> Bonne pratique Dart : utilisez `final` par défaut et `var` seulement lorsque la valeur doit changer. Le code est plus facile à lire, car on sait d'un coup d'œil ce qui varie. En Flutter, `const` jouera un rôle important pour les performances (module 2).

## Les types de base

| Type | Contenu | Exemples |
|---|---|---|
| `int` | nombres entiers | `42`, `-7` |
| `double` | nombres à virgule | `3.14`, `1.0` |
| `num` | `int` ou `double` | |
| `String` | texte | `'Crêpes'` |
| `bool` | vrai ou faux | `true`, `false` |

Les opérateurs arithmétiques réservent une surprise : `/` donne **toujours** un `double`, et la division entière s'écrit `~/`.

```dart
void main() {
  print(7 + 2);
  print(7 / 2);
  print(7 ~/ 2);
  print(7 % 2);
  print(int.parse('42') + 1);
  print(double.parse('2.5') * 2 == 5);
  print(19.99.toStringAsFixed(1));
}
```

```text
9
3.5
3
1
43
true
20.0
```

- `int.parse` et `double.parse` convertissent un texte en nombre (une erreur survient si le texte n'est pas un nombre : vous verrez comment la gérer au module 2) ;
- `toString()` fait l'inverse ; `toStringAsFixed(n)` produit un texte arrondi à `n` décimales.

## Travailler avec du texte

```dart
void main() {
  const saisie = '  Flutter pour tous  ';
  final titre = saisie.trim();
  print(titre);
  print(titre.length);
  print(titre.toUpperCase());
  print(titre.contains('pour'));
  print(titre.split(' '));
}
```

```text
Flutter pour tous
17
FLUTTER POUR TOUS
true
[Flutter, pour, tous]
```

`trim` retire les espaces au début et à la fin ; `split` découpe le texte et renvoie une **liste** (affichée entre crochets). Les chaînes sont **immuables** : `toUpperCase` ne modifie pas `titre`, elle renvoie une nouvelle chaîne.

## dynamic : à éviter

Le type `dynamic` désactive les vérifications : la variable peut contenir n'importe quoi, et les erreurs n'apparaissent qu'à l'exécution. Vous le croiserez en lisant du JSON (module 5). Ailleurs, préférez un type précis, ou `Object?` si vous devez vraiment accepter n'importe quelle valeur.

## À retenir

- Flutter dessine ses propres widgets et produit, à partir d'un seul code Dart, des applications Android, iOS, web et bureau.
- Un programme Dart démarre par `main()` ; `print` affiche dans la console.
- `var` déduit le type ; `final` se fixe une fois ; `const` est connu dès la compilation. Préférez `final`.
- `/` renvoie un `double`, `~/` fait la division entière, `%` donne le reste.
- Interpolation : `'$nom'` ou `'${expression}'`.

## Exercices

### Exercice 1 — Fiche de recette

Déclarez le titre d'une recette (« Tarte aux pommes »), sa durée en minutes (45) et le nombre de parts (6), puis affichez : `Tarte aux pommes : 45 min pour 6 parts (7.5 min par part)`.

```solution-dart
void main() {
  const titre = 'Tarte aux pommes';
  const minutes = 45;
  const parts = 6;
  print('$titre : $minutes min pour $parts parts (${minutes / parts} min par part)');
}
// 45 / 6 vaut 7.5 : l'opérateur / renvoie un double.
```

### Exercice 2 — Corriger les erreurs

Ce programme contient deux erreurs. Lesquelles ?

```dart
void main() {
  final portions = 4;
  portions = 6;
  int moyenne = 10 / 4;
  print(moyenne);
}
```

```solution-text
1. portions est final : on ne peut pas lui affecter une nouvelle valeur. Il faut écrire var portions = 4;
2. 10 / 4 est un double (2.5) : il ne peut pas être rangé dans un int. Écrivez double moyenne = 10 / 4;
   ou, si vous voulez la division entière, int moyenne = 10 ~/ 4; (qui vaut 2).
```

### Exercice 3 — Conversion

Un utilisateur a saisi le texte `'250'` (grammes de farine). Convertissez-le en nombre, doublez la quantité et affichez `500 g`.

```solution-dart
void main() {
  const saisie = '250';
  final grammes = int.parse(saisie) * 2;
  print('$grammes g');
}
```
"""

M1_L2 = r"""
## Null safety : null seulement si vous le permettez

Dans beaucoup de langages, n'importe quelle variable peut valoir `null` (« aucune valeur »), ce qui provoque des plantages célèbres. Dart applique la **null safety** (sûreté vis-à-vis de null) : par défaut, une variable **ne peut pas** contenir `null`. Pour l'autoriser, ajoutez un `?` au type.

```dart
void main() {
  String prenom = 'Lucas';
  // prenom = null;        // erreur de compilation
  String? surnom;          // type « String ou null », vaut null au départ
  print(surnom);
  surnom = 'Lulu';
  print(surnom.length);    // autorisé : Dart sait que surnom n'est plus null
}
```

```text
null
4
```

Le compilateur suit le déroulement du code : après l'affectation `surnom = 'Lulu'`, il sait que `surnom` n'est pas nul et autorise `.length`. On parle de **promotion de type**.

## Les opérateurs utiles avec null

| Opérateur | Rôle | Exemple |
|---|---|---|
| `??` | valeur de remplacement si null | `surnom ?? 'aucun'` |
| `??=` | affecte seulement si la variable est null | `surnom ??= 'Lulu';` |
| `?.` | accède à un membre seulement si non null, sinon renvoie null | `surnom?.length` |
| `!` | affirme « ce n'est pas null » (plante si c'est faux) | `surnom!.length` |

```dart
int? longueur(String? texte) => texte?.length;

void main() {
  String? ville;
  print(ville ?? 'non renseignée');
  print(longueur(ville));
  print(longueur('Lyon'));
  ville ??= 'Paris';
  ville ??= 'Lille';
  print(ville);
}
```

```text
non renseignée
null
4
Paris
```

Le second `??=` ne fait rien : `ville` n'est plus nulle.

> L'opérateur `!` est un aveu : « je suis sûr de moi ». S'il se trompe, l'application s'arrête avec une erreur. Préférez un test `if (x != null)`, `??` ou `?.`, et réservez `!` aux cas où la logique garantit vraiment la présence d'une valeur.

La promotion fonctionne avec un test explicite sur une variable **locale** :

```dart
void afficherNote(int? note) {
  if (note == null) {
    print('Pas encore notée');
    return;
  }
  print('Sur 100 : ${note * 5}');   // ici, note est un int : le calcul est permis
}
```

Pour un **champ** de classe, la promotion n'a en général pas lieu (sa valeur pourrait changer entre le test et l'usage) : copiez-le d'abord dans une variable locale.

## late : initialisé plus tard

`late` déclare une variable non nulle qui sera initialisée **avant sa première lecture**, mais pas tout de suite. Vous le rencontrerez en Flutter pour des objets créés dans `initState` (module 3). Si la variable est lue avant d'avoir reçu une valeur, une erreur survient à l'exécution : utilisez `late` avec parcimonie.

## Conditions

```dart
void main() {
  const note = 13;
  if (note >= 16) {
    print('Très bien');
  } else if (note >= 10) {
    print('Validé');
  } else {
    print('À retravailler');
  }
  final statut = note >= 10 ? 'admis' : 'ajourné';
  print(statut);
}
```

```text
Validé
admis
```

Les opérateurs logiques sont `&&` (et), `||` (ou) et `!` (non). L'opérateur ternaire `condition ? a : b` choisit entre deux valeurs.

Depuis Dart 3, l'**expression switch** rend les choix multiples très lisibles :

```dart
String mention(int note) => switch (note) {
      >= 16 => 'Très bien',
      >= 10 => 'Validé',
      _ => 'À retravailler',
    };

void main() {
  for (final n in [17, 12, 8]) {
    print('$n : ${mention(n)}');
  }
}
```

```text
17 : Très bien
12 : Validé
8 : À retravailler
```

Les cas sont testés dans l'ordre ; `_` attrape tout le reste.

## Boucles

```dart
void main() {
  for (var i = 1; i <= 3; i++) {
    print('Étape $i');
  }
  var restant = 3;
  while (restant > 0) {
    print('Encore $restant');
    restant--;
  }
}
```

```text
Étape 1
Étape 2
Étape 3
Encore 3
Encore 2
Encore 1
```

La forme `for (final x in collection)` parcourt les éléments d'une liste, comme ci-dessus avec les notes.

## Fonctions

Une fonction déclare son type de retour, son nom et ses paramètres. Si son corps tient en une expression, la **flèche** `=>` remplace `{ return …; }`.

```dart
double prixTtc(double ht, {double taux = 0.2}) => ht * (1 + taux);

String saluer(String prenom, {required String langue}) {
  if (langue == 'en') return 'Hello $prenom';
  return 'Bonjour $prenom';
}

String titre(String nom, [String? sousTitre]) =>
    sousTitre == null ? nom : '$nom – $sousTitre';

void main() {
  print(prixTtc(50).toStringAsFixed(2));
  print(prixTtc(50, taux: 0.055).toStringAsFixed(2));
  print(saluer('Karim', langue: 'fr'));
  print(saluer('Emma', langue: 'en'));
  print(titre('Flutter'));
  print(titre('Flutter', 'les bases'));
}
```

```text
60.00
52.75
Bonjour Karim
Hello Emma
Flutter
Flutter – les bases
```

Trois sortes de paramètres :

| Sorte | Syntaxe | Appel |
|---|---|---|
| positionnel obligatoire | `(double ht)` | `prixTtc(50)` |
| **nommé** (entre accolades) | `{double taux = 0.2}`, `{required String langue}` | `prixTtc(50, taux: 0.1)` |
| positionnel facultatif (entre crochets) | `[String? sousTitre]` | `titre('Flutter', 'les bases')` |

Un paramètre nommé est facultatif, sauf s'il est marqué `required` ; un paramètre facultatif doit avoir une valeur par défaut ou un type nullable (`String?`), puisqu'il peut être omis. **Flutter utilise massivement les paramètres nommés** : `Text('Bonjour', style: …)`, `Padding(padding: …, child: …)`.

## Les fonctions sont des valeurs

Une fonction peut être rangée dans une variable ou passée en paramètre. Les **fonctions anonymes** s'écrivent `(paramètres) { … }` ou `(paramètres) => expression` :

```dart
void repeter(int fois, void Function(int) action) {
  for (var i = 1; i <= fois; i++) {
    action(i);
  }
}

void main() {
  repeter(2, (n) => print('Appel n° $n'));
  final doubler = (int x) => x * 2;
  print(doubler(21));
}
```

```text
Appel n° 1
Appel n° 2
42
```

Ce mécanisme est partout en Flutter : `onPressed: () { … }` passe à un bouton la fonction à exécuter lors d'un appui.

## À retenir

- Un type sans `?` ne peut jamais valoir `null` ; `String?` l'autorise.
- `??`, `??=` et `?.` gèrent les valeurs nulles proprement ; `!` est à réserver aux certitudes.
- `if`/`else`, l'opérateur ternaire et l'expression `switch` expriment les choix.
- Paramètres nommés `{…}` (avec `required` ou une valeur par défaut) : le style de Flutter.
- Les fonctions sont des valeurs ; `=>` abrège une fonction d'une seule expression.

## Exercices

### Exercice 1 — Afficher un pseudo

Écrivez une fonction `String affichage(String? pseudo)` qui renvoie le pseudo s'il existe, sinon `Invité`.

```solution-dart
String affichage(String? pseudo) => pseudo ?? 'Invité';

void main() {
  print(affichage(null));      // Invité
  print(affichage('chef_ana')); // chef_ana
}
```

### Exercice 2 — Temps de cuisson

Écrivez une fonction `int cuisson(int grammes, {int minutesPar500g = 30})` qui renvoie le temps de cuisson proportionnel au poids (division entière). Que renvoie `cuisson(1000)` ? et `cuisson(750, minutesPar500g: 40)` ?

```solution-dart
int cuisson(int grammes, {int minutesPar500g = 30}) =>
    grammes * minutesPar500g ~/ 500;

void main() {
  print(cuisson(1000));                     // 60
  print(cuisson(750, minutesPar500g: 40)); // 750 × 40 = 30000, 30000 ~/ 500 = 60
}
```

### Exercice 3 — Catégorie de durée

Avec une expression `switch`, écrivez `String categorie(int minutes)` qui renvoie « Express » jusqu'à 15 minutes, « Normale » jusqu'à 45 minutes et « Longue » au-delà.

```solution-dart
String categorie(int minutes) => switch (minutes) {
      <= 15 => 'Express',
      <= 45 => 'Normale',
      _ => 'Longue',
    };
```
"""

M1_L3 = r"""
## Trois collections pour tout ranger

| Collection | Contenu | Écriture | Accès |
|---|---|---|---|
| `List<T>` | suite **ordonnée**, doublons permis | `[1, 2, 3]` | par indice : `liste[0]` |
| `Set<T>` | ensemble **sans doublon** | `{'a', 'b'}` | `contains` |
| `Map<K, V>` | associations clé → valeur | `{'farine': 500}` | par clé : `map['farine']` |

Les collections sont **typées** : `List<int>` ne contient que des entiers. Le type est le plus souvent déduit, mais vous pouvez l'écrire devant les crochets : `<String>[]` crée une liste vide de chaînes.

## Les listes

```dart
void main() {
  final notes = [14, 8, 17, 11];
  notes.add(15);
  print(notes);
  print(notes.length);
  print(notes.first);
  print(notes[2]);
  notes.remove(8);
  print(notes);
  notes.sort();
  print(notes);
}
```

```text
[14, 8, 17, 11, 15]
5
14
17
[14, 17, 11, 15]
[11, 14, 15, 17]
```

Les indices commencent à 0. `final` empêche de **remplacer** la liste par une autre, mais pas d'en modifier le contenu : `add`, `remove` et `sort` restent permis. Pour une liste réellement figée, écrivez `const [14, 8, 17]` : toute modification provoquera alors une erreur à l'exécution.

## Transformer et interroger une liste

Les méthodes suivantes prennent une **fonction** en paramètre (leçon précédente) :

```dart
void main() {
  final notes = [14, 8, 17, 11, 15];
  print(notes.where((n) => n >= 12).toList());
  print(notes.map((n) => n + 1).toList());
  print(notes.reduce((a, b) => a + b));
  print((notes.fold<int>(0, (total, n) => total + n) / notes.length).toStringAsFixed(1));
  print(notes.any((n) => n < 10));
  print(notes.every((n) => n <= 20));
  print(notes.map((n) => n * 2));
}
```

```text
[14, 17, 15]
[15, 9, 18, 12, 16]
65
13.0
true
true
(28, 16, 34, 22, 30)
```

| Méthode | Rôle |
|---|---|
| `where` | garde les éléments qui vérifient une condition |
| `map` | transforme chaque élément |
| `reduce`, `fold` | combinent tous les éléments en une seule valeur (`fold` part d'une valeur initiale) |
| `any`, `every` | au moins un élément / tous les éléments vérifient la condition |

Remarquez la dernière ligne : `where` et `map` renvoient un `Iterable`, une séquence **paresseuse** calculée à la demande, affichée entre parenthèses. Ajoutez `.toList()` pour obtenir une vraie liste. En Flutter, vous écrirez souvent `recettes.map((r) => Text(r.titre)).toList()`.

## Les ensembles (Set)

```dart
void main() {
  final etiquettes = {'rapide', 'végétarien'};
  etiquettes.add('rapide');
  etiquettes.add('sans gluten');
  print(etiquettes);
  print(etiquettes.length);
  print(etiquettes.contains('végétarien'));
}
```

```text
{rapide, végétarien, sans gluten}
3
true
```

Le second ajout de `'rapide'` est ignoré : un ensemble ne contient jamais de doublon. C'est la structure idéale pour mémoriser des **favoris** (identifiants uniques), comme dans le mini-projet.

> Piège : `{}` seul crée une **Map** vide, pas un Set. Pour un ensemble vide, écrivez `<String>{}`.

## Les dictionnaires (Map)

```dart
void main() {
  final stock = <String, int>{'farine': 500, 'sucre': 200};
  stock['oeufs'] = 6;
  stock['sucre'] = 150;
  print(stock);
  print(stock['farine']);
  print(stock['beurre']);
  print(stock.containsKey('oeufs'));
  stock.forEach((ingredient, quantite) {
    print('$ingredient : $quantite');
  });
}
```

```text
{farine: 500, sucre: 150, oeufs: 6}
500
null
true
farine : 500
sucre : 150
oeufs : 6
```

Lire une clé absente renvoie `null` : le type de `stock['beurre']` est donc `int?`, et la null safety vous oblige à traiter ce cas (`stock['beurre'] ?? 0`). Les clés gardent leur ordre d'insertion ; modifier une valeur existante ne change pas sa place.

Les Maps sont essentielles pour le **JSON** : une réponse d'API comme `{"titre": "Crêpes", "minutes": 30}` devient en Dart une `Map<String, dynamic>` (module 5).

## Construire une liste : spread, if et for

Dart permet d'écrire des collections « intelligentes », très utilisées pour construire la liste des enfants d'un widget :

```dart
void main() {
  const base = ['farine', 'oeufs'];
  final avecSucre = true;
  final ingredients = [
    ...base,
    if (avecSucre) 'sucre',
    for (final fruit in ['pomme', 'poire']) 'compote de $fruit',
  ];
  print(ingredients);
}
```

```text
[farine, oeufs, sucre, compote de pomme, compote de poire]
```

- `...base` (**spread**, « étalement ») insère tous les éléments d'une autre collection ; `...?liste` fait de même en ignorant une liste nulle ;
- `if` ajoute un élément sous condition ;
- `for` ajoute un élément par tour de boucle.

En Flutter, cela donne par exemple : `children: [const Titre(), if (estConnecte) const BoutonProfil(), ...cartes]`.

## Listes d'objets et tri personnalisé

`sort` accepte une fonction de comparaison qui renvoie un nombre négatif, nul ou positif. `compareTo` fait ce travail pour les nombres et les textes :

```dart
void main() {
  final recettes = [
    {'titre': 'Ratatouille', 'minutes': 60},
    {'titre': 'Omelette', 'minutes': 10},
    {'titre': 'Crêpes', 'minutes': 30},
  ];
  recettes.sort((a, b) => (a['minutes'] as int).compareTo(b['minutes'] as int));
  for (final r in recettes) {
    print('${r['titre']} : ${r['minutes']} min');
  }
}
```

```text
Omelette : 10 min
Crêpes : 30 min
Ratatouille : 60 min
```

Le `as int` est nécessaire, car ces Maps mélangent textes et nombres : leurs valeurs sont de type `Object`. C'est peu pratique et fragile ; au module 2, vous remplacerez ces Maps par une **classe** `Recette` aux champs typés.

## À retenir

- `List` (ordonnée), `Set` (sans doublon), `Map` (clé → valeur), toutes typées.
- `where`, `map`, `fold`, `any`, `every` travaillent avec des fonctions ; `map` et `where` renvoient un `Iterable` à convertir avec `toList()`.
- Une clé absente dans une Map donne `null` : gérez-le avec `??`.
- Spread `...`, `if` et `for` dans les collections servent à construire les listes d'enfants des widgets.
- `{}` est une Map vide ; écrivez `<T>{}` pour un Set vide.

## Exercices

### Exercice 1 — Recettes rapides

À partir de la liste `final durees = [25, 10, 45, 15, 60];`, affichez la liste des durées inférieures ou égales à 20 minutes, puis la durée totale.

```solution-dart
void main() {
  final durees = [25, 10, 45, 15, 60];
  print(durees.where((d) => d <= 20).toList()); // [10, 15]
  print(durees.fold<int>(0, (t, d) => t + d));  // 155
}
```

### Exercice 2 — Compter les ingrédients

Écrivez un programme qui compte combien de recettes utilisent chaque ingrédient, à partir de `final utilises = ['oeufs', 'farine', 'oeufs', 'lait', 'oeufs'];`. Résultat attendu : `{oeufs: 3, farine: 1, lait: 1}`.

```solution-dart
void main() {
  final utilises = ['oeufs', 'farine', 'oeufs', 'lait', 'oeufs'];
  final compte = <String, int>{};
  for (final ingredient in utilises) {
    compte[ingredient] = (compte[ingredient] ?? 0) + 1;
  }
  print(compte); // {oeufs: 3, farine: 1, lait: 1}
}
```

### Exercice 3 — Liste conditionnelle

Construisez la liste des onglets d'une application : toujours `'Recettes'`, puis `'Favoris'` seulement si la variable `aDesFavoris` est vraie, puis `'Profil'`.

```solution-dart
void main() {
  final aDesFavoris = false;
  final onglets = ['Recettes', if (aDesFavoris) 'Favoris', 'Profil'];
  print(onglets); // [Recettes, Profil]
}
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Dart orienté objet, asynchrone et premiers widgets
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi des classes ?

À la fin du module 1, une recette était une `Map` : `{'titre': 'Crêpes', 'minutes': 30}`. Une faute de frappe dans une clé (`'minute'`) passe inaperçue, et il faut des `as int` partout. Une **classe** décrit précisément la forme d'un objet : ses champs, leurs types et ses comportements. En Flutter, **chaque widget est une classe** : maîtriser les classes Dart est indispensable.

## Une première classe

```dart
class Recette {
  const Recette({
    required this.titre,
    required this.minutes,
    this.vegetarienne = false,
  });

  final String titre;
  final int minutes;
  final bool vegetarienne;

  bool get estRapide => minutes <= 20;

  @override
  String toString() => '$titre ($minutes min)';
}

void main() {
  const crepes = Recette(titre: 'Crêpes', minutes: 30, vegetarienne: true);
  print(crepes);
  print(crepes.titre);
  print(crepes.estRapide);
}
```

```text
Crêpes (30 min)
Crêpes
false
```

Décortiquons :

- `Recette({required this.titre, …})` est le **constructeur**. La forme `this.titre` affecte directement le paramètre au champ du même nom : pas besoin d'écrire le corps à la main.
- Les champs sont `final` : une fois l'objet créé, il ne change plus. On dit qu'il est **immuable**, ce qui évite bien des erreurs.
- `bool get estRapide => …` est un **getter** : une propriété calculée, qui s'utilise sans parenthèses (`crepes.estRapide`).
- `@override` signale qu'on **redéfinit** une méthode héritée ; ici `toString`, utilisée par `print` et l'interpolation.

Pour créer un objet, on appelle le constructeur ; le mot-clé `new` existe mais est facultatif et n'est plus utilisé.

## Constructeurs nommés

Une classe peut avoir plusieurs constructeurs, distingués par un nom : `Classe.nom(...)`.

```dart
class Recette {
  const Recette({required this.titre, required this.minutes});

  const Recette.express(String titre) : this(titre: titre, minutes: 10);

  Recette.depuisTexte(String ligne)
      : titre = ligne.split(';')[0],
        minutes = int.parse(ligne.split(';')[1]);

  final String titre;
  final int minutes;

  @override
  String toString() => '$titre ($minutes min)';
}

void main() {
  print(const Recette.express('Salade'));
  print(Recette.depuisTexte('Gratin;50'));
}
```

```text
Salade (10 min)
Gratin (50 min)
```

- `Recette.express` **redirige** vers le constructeur principal avec `: this(...)`.
- `Recette.depuisTexte` utilise une **liste d'initialisation** (après les deux-points) pour calculer les champs avant la création de l'objet.

Vous verrez au module 5 un constructeur nommé très courant : `Recette.fromJson(Map<String, dynamic> json)`, souvent écrit avec le mot-clé `factory`. Un constructeur **factory** est une méthode qui *renvoie* une instance (éventuellement existante, ou d'un sous-type) au lieu d'en initialiser une nouvelle directement :

```dart
factory Recette.inconnue() {
  return const Recette(titre: 'Sans titre', minutes: 0);
}
```

## Constructeurs const et objets canoniques

Un constructeur `const` permet de créer des objets **constants**, calculés dès la compilation. Condition : tous les champs sont `final`. Deux objets `const` identiques sont **le même objet en mémoire** :

```dart
class Point {
  const Point(this.x, this.y);
  final int x;
  final int y;
}

void main() {
  const a = Point(1, 2);
  const b = Point(1, 2);
  final c = Point(1, 2);
  print(identical(a, b));
  print(identical(a, c));
  print(a == c);
}
```

```text
true
false
false
```

`identical` teste s'il s'agit du même objet. `c`, créé sans `const`, est un nouvel objet. Et `a == c` est faux, car par défaut `==` compare les **identités**, pas le contenu (on peut redéfinir `==` et `hashCode` pour changer cela).

> En Flutter, `const Text('Bonjour')` crée un widget constant : Flutter sait qu'il ne changera jamais et peut éviter de le reconstruire. L'analyseur vous suggérera souvent d'ajouter `const` : suivez ce conseil.

## Une copie modifiée : copyWith

Puisque l'objet est immuable, on ne le modifie pas : on crée une **copie** avec certains champs changés. Ce motif, appelé `copyWith`, est omniprésent en Flutter (`Theme.of(context).copyWith(...)`).

```dart
class Recette {
  const Recette({required this.titre, required this.minutes});
  final String titre;
  final int minutes;

  Recette copyWith({String? titre, int? minutes}) => Recette(
        titre: titre ?? this.titre,
        minutes: minutes ?? this.minutes,
      );

  @override
  String toString() => '$titre ($minutes min)';
}

void main() {
  const crepes = Recette(titre: 'Crêpes', minutes: 30);
  final rapides = crepes.copyWith(minutes: 15);
  print(crepes);
  print(rapides);
}
```

```text
Crêpes (30 min)
Crêpes (15 min)
```

## Héritage et classes abstraites

Une classe **abstraite** définit un contrat sans être instanciable. Les sous-classes l'**étendent** (`extends`) et fournissent les méthodes manquantes.

```dart
abstract class Media {
  const Media(this.titre);
  final String titre;
  String decrire();
}

class Video extends Media {
  const Video(super.titre, this.minutes);
  final int minutes;

  @override
  String decrire() => 'Vidéo « $titre » ($minutes min)';
}

class Article extends Media {
  const Article(super.titre);

  @override
  String decrire() => 'Article « $titre »';
}

void main() {
  final medias = <Media>[
    const Video('Réussir sa pâte brisée', 6),
    const Article('Bien choisir sa farine'),
  ];
  for (final m in medias) {
    print(m.decrire());
  }
}
```

```text
Vidéo « Réussir sa pâte brisée » (6 min)
Article « Bien choisir sa farine »
```

`super.titre` transmet le paramètre au constructeur parent. Une même liste `List<Media>` contient des objets de types différents, et chacun répond à sa manière à `decrire()` : c'est le **polymorphisme**. Vos widgets fonctionneront ainsi : `class MonEcran extends StatelessWidget`.

Deux autres mécanismes complètent l'héritage :

- `implements` : une classe s'engage à fournir toutes les méthodes d'une autre, sans hériter de son code (toute classe Dart peut servir d'interface) ;
- `with` : un **mixin** (déclaré avec `mixin`) ajoute des méthodes à une classe sans héritage. Flutter en utilise, par exemple pour les animations.

## Enums

Une **énumération** liste un nombre fini de valeurs :

```dart
enum Difficulte {
  facile('Facile'),
  moyenne('Moyenne'),
  difficile('Difficile');

  const Difficulte(this.libelle);
  final String libelle;
}

void main() {
  const d = Difficulte.moyenne;
  print(d.name);
  print(d.libelle);
  print(Difficulte.values.length);
}
```

```text
moyenne
Moyenne
3
```

`name` donne le nom de la valeur ; on peut ajouter des champs (ici `libelle`), à condition d'écrire un constructeur `const`.

## Visibilité : le tiret bas

Dart n'a pas de mot-clé `private`. Un nom qui commence par `_` est **privé au fichier** (à la bibliothèque) où il est déclaré : `_compteur`, `_MaPageState`. Vous en verrez partout en Flutter.

## À retenir

- Une classe regroupe des champs typés et des méthodes ; `this.champ` simplifie les constructeurs.
- Préférez des champs `final` et des objets immuables ; `copyWith` produit une copie modifiée.
- Constructeurs nommés (`Recette.express`), listes d'initialisation, constructeurs `factory` et `const`.
- Deux objets `const` identiques sont le même objet : c'est ce qui rend les widgets `const` économiques.
- `extends`, `abstract`, `implements`, `with` ; `_nom` est privé au fichier.

## Exercices

### Exercice 1 — Classe Ingredient

Écrivez une classe immuable `Ingredient` avec `nom` (String), `quantite` (double) et `unite` (String), un constructeur `const` à paramètres nommés, et un `toString` qui affiche par exemple `250.0 g de farine`.

```solution-dart
class Ingredient {
  const Ingredient({required this.nom, required this.quantite, required this.unite});
  final String nom;
  final double quantite;
  final String unite;

  @override
  String toString() => '$quantite $unite de $nom';
}

void main() {
  print(const Ingredient(nom: 'farine', quantite: 250, unite: 'g'));
  // 250.0 g de farine (sur une machine virtuelle Dart ; le web affiche 250)
}
```

### Exercice 2 — Constructeur nommé

Ajoutez à `Ingredient` un constructeur nommé `Ingredient.pieces(String nom, double nombre)` qui fixe l'unité à `'pièce(s)'`.

```solution-dart
const Ingredient.pieces(String nom, double nombre)
    : this(nom: nom, quantite: nombre, unite: 'pièce(s)');
```

### Exercice 3 — Polymorphisme

Créez une classe abstraite `Forme` avec une méthode `double aire()`, puis `Rectangle` et `Cercle` (utilisez `pi` de `dart:math`). Affichez l'aire de chaque forme d'une liste `List<Forme>`.

```solution-dart
import 'dart:math';

abstract class Forme {
  double aire();
}

class Rectangle extends Forme {
  Rectangle(this.largeur, this.hauteur);
  final double largeur;
  final double hauteur;
  @override
  double aire() => largeur * hauteur;
}

class Cercle extends Forme {
  Cercle(this.rayon);
  final double rayon;
  @override
  double aire() => pi * rayon * rayon;
}

void main() {
  final formes = <Forme>[Rectangle(2, 3), Cercle(1)];
  for (final f in formes) {
    print(f.aire().toStringAsFixed(2)); // 6.00 puis 3.14
  }
}
```
"""

M2_L2 = r"""
## Pourquoi l'asynchrone ?

Une application mobile attend sans cesse : une réponse du réseau, la lecture d'un fichier, un délai. Si elle attendait en bloquant tout, l'interface se figerait. Dart exécute votre code sur un seul fil (*thread*) principal, organisé autour d'une **boucle d'événements** : une opération longue est lancée, le programme continue, et le résultat est traité **plus tard**, quand il arrive.

Deux types représentent ces valeurs « à venir » :

| Type | Représente | Exemple |
|---|---|---|
| `Future<T>` | **une** valeur qui arrivera plus tard (ou une erreur) | la réponse d'une requête HTTP |
| `Stream<T>` | une **suite** de valeurs dans le temps | les positions GPS, les messages d'un chat |

## Future : une valeur promise

```dart
void main() {
  print('A');
  Future.delayed(const Duration(milliseconds: 100), () => print('B'));
  print('C');
}
```

```text
A
C
B
```

`Future.delayed` programme une action dans 100 millisecondes et **rend la main immédiatement** : `C` s'affiche avant `B`. C'est le cœur de l'asynchrone.

## async et await

Écrire des enchaînements avec des fonctions de rappel devient vite illisible. Les mots-clés `async` et `await` permettent d'écrire du code asynchrone qui **se lit comme du code ordinaire** :

```dart
Future<String> chargerTitre(int id) async {
  await Future.delayed(const Duration(milliseconds: 300));
  return 'Recette n° $id';
}

Future<void> main() async {
  print('Chargement…');
  final titre = await chargerTitre(3);
  print(titre);
  print('Fin');
}
```

```text
Chargement…
Recette n° 3
Fin
```

- Une fonction marquée `async` renvoie toujours un `Future` : ici `Future<String>`, même si l'on écrit `return 'Recette…'`.
- `await` **suspend** la fonction en cours jusqu'à ce que le `Future` soit terminé, puis donne sa valeur. Pendant ce temps, le reste de l'application (l'interface) continue de vivre.
- `await` n'est permis que dans une fonction `async`. Une fonction qui ne renvoie rien d'utile renvoie `Future<void>`.

> Oublier `await` est une erreur fréquente : `final titre = chargerTitre(3);` donne un `Future<String>`, pas un `String`. Le typage statique vous alertera dès que vous tenterez d'utiliser `titre` comme un texte.

## Lancer plusieurs opérations en parallèle

Deux `await` successifs attendent l'un après l'autre. Pour lancer des opérations **en même temps** et attendre qu'elles soient toutes finies, utilisez `Future.wait` :

```dart
Future<int> compterAvis(String recette) async {
  await Future.delayed(const Duration(milliseconds: 200));
  return recette == 'Crêpes' ? 12 : 4;
}

Future<void> main() async {
  final resultats = await Future.wait([
    compterAvis('Crêpes'),
    compterAvis('Gratin'),
  ]);
  print(resultats);
}
```

```text
[12, 4]
```

Les résultats arrivent dans l'ordre de la liste, et le temps total est celui de l'opération la plus lente.

## Gérer les erreurs

Une **exception** signale un problème : texte non numérique, réseau coupé… On la capture avec `try` / `catch` :

```dart
void main() {
  for (final saisie in ['12', 'douze', '7']) {
    try {
      final n = int.parse(saisie);
      print('Nombre lu : $n');
    } on FormatException {
      print("« $saisie » n'est pas un nombre");
    } finally {
      print('--');
    }
  }
}
```

```text
Nombre lu : 12
--
« douze » n'est pas un nombre
--
Nombre lu : 7
--
```

- `on Type` capture un type d'exception précis ; `catch (e)` capture tout et donne accès à l'objet `e` ; on peut combiner : `on FormatException catch (e)`. Un second paramètre, `catch (e, pile)`, donne la pile d'appels, utile pour le diagnostic.
- `finally` s'exécute dans tous les cas.
- Ici, une alternative sans exception existe : `int.tryParse('douze')` renvoie simplement `null`.

Vous pouvez définir vos propres exceptions et les lever avec `throw` :

```dart
class RecetteIntrouvable implements Exception {
  RecetteIntrouvable(this.id);
  final int id;

  @override
  String toString() => 'Recette $id introuvable';
}

Future<String> charger(int id) async {
  await Future.delayed(const Duration(milliseconds: 100));
  if (id > 100) throw RecetteIntrouvable(id);
  return 'Recette n° $id';
}

Future<void> main() async {
  try {
    print(await charger(7));
    print(await charger(404));
    print('Jamais affiché');
  } on RecetteIntrouvable catch (e) {
    print('Erreur : $e');
  }
}
```

```text
Recette n° 7
Erreur : Recette 404 introuvable
```

Avec `await`, une erreur survenue dans un `Future` se capture avec un `try` / `catch` ordinaire. C'est exactement ce que vous ferez autour des appels réseau : prévoir le cas où ils échouent et afficher un message clair à l'utilisateur.

> Ne capturez pas les erreurs pour les ignorer en silence (`catch (e) {}`) : le problème deviendrait invisible. Affichez un message, journalisez l'erreur ou relancez-la avec `rethrow`.

## Stream : une suite de valeurs

Un `Stream` délivre plusieurs valeurs au fil du temps. Le plus simple pour en créer un est une fonction **générateur** `async*`, qui produit chaque valeur avec `yield`. On le parcourt avec `await for` :

```dart
Stream<int> compteARebours(int depart) async* {
  for (var i = depart; i > 0; i--) {
    await Future.delayed(const Duration(milliseconds: 500));
    yield i;
  }
}

Future<void> main() async {
  await for (final valeur in compteARebours(3)) {
    print(valeur);
  }
  print('Partez !');
}
```

```text
3
2
1
Partez !
```

On peut aussi **s'abonner** avec `listen`, et transformer un flux avec `where` et `map`, comme une liste :

```dart
Stream<int> compteARebours(int depart) async* {
  for (var i = depart; i > 0; i--) {
    await Future.delayed(const Duration(milliseconds: 100));
    yield i;
  }
}

void main() {
  compteARebours(5)
      .where((n) => n.isOdd)
      .map((n) => 'Impair : $n')
      .listen(print, onDone: () => print('Terminé'));
}
```

```text
Impair : 5
Impair : 3
Impair : 1
Terminé
```

`listen` renvoie un abonnement (`StreamSubscription`) qu'il faut **annuler** (`cancel()`) quand on n'en a plus besoin ; en Flutter, on le fait dans la méthode `dispose` d'un widget (module 3). Un `StreamController` permet aussi de créer un flux et d'y ajouter des valeurs à la main (`add`).

En Flutter, deux widgets affichent directement ces valeurs : `FutureBuilder` pour un `Future` (module 5) et `StreamBuilder` pour un `Stream`.

## À retenir

- `Future<T>` : une valeur à venir ; `Stream<T>` : une suite de valeurs dans le temps.
- Une fonction `async` renvoie un `Future` ; `await` attend son résultat sans bloquer l'interface.
- `Future.wait` lance plusieurs opérations en parallèle.
- `try` / `on` / `catch` / `finally` gèrent les erreurs, y compris celles des `Future` attendus avec `await`.
- `async*` et `yield` créent un `Stream` ; `await for` ou `listen` le consomment ; pensez à annuler les abonnements.

## Exercices

### Exercice 1 — Prédire l'ordre

Qu'affiche ce programme ?

```dart
Future<void> main() async {
  print('1');
  Future.delayed(const Duration(milliseconds: 50), () => print('2'));
  await Future.delayed(const Duration(milliseconds: 100));
  print('3');
}
```

```solution-text
1
2
3
Le premier délai (50 ms) n'est pas attendu, mais il se termine pendant l'attente du second (100 ms),
qui, lui, est attendu avec await : « 2 » s'affiche donc avant « 3 ».
```

### Exercice 2 — Conversion sûre

Écrivez une fonction `Future<int> lirePortions(String saisie)` qui attend 200 ms puis renvoie le nombre lu, ou lève une `FormatException` si la saisie n'est pas un nombre positif. Dans `main`, affichez le résultat ou `Saisie invalide`.

```solution-dart
Future<int> lirePortions(String saisie) async {
  await Future.delayed(const Duration(milliseconds: 200));
  final n = int.tryParse(saisie);
  if (n == null || n <= 0) {
    throw FormatException('Nombre de portions invalide : $saisie');
  }
  return n;
}

Future<void> main() async {
  for (final s in ['4', 'beaucoup']) {
    try {
      print(await lirePortions(s));
    } on FormatException {
      print('Saisie invalide');
    }
  }
}
// Affiche 4 puis Saisie invalide.
```

### Exercice 3 — Un minuteur

Écrivez un générateur `Stream<String> minuteur(int secondes)` qui émet `'Reste 3 s'`, `'Reste 2 s'`, `'Reste 1 s'` (une valeur par seconde) puis `'Cuisson terminée'`.

```solution-dart
Stream<String> minuteur(int secondes) async* {
  for (var s = secondes; s > 0; s--) {
    yield 'Reste $s s';
    await Future.delayed(const Duration(seconds: 1));
  }
  yield 'Cuisson terminée';
}

Future<void> main() async {
  await for (final message in minuteur(3)) {
    print(message);
  }
}
```
"""

M2_L3 = r"""
## Créer un projet Flutter

Une fois le SDK installé et `flutter doctor` satisfait, une commande crée un projet complet :

```bash
flutter create carnet_recettes
cd carnet_recettes
flutter run
```

`flutter run` compile l'application et la lance sur l'appareil connecté, l'émulateur Android, le simulateur iOS (sur Mac uniquement) ou le navigateur. Le nom du projet s'écrit en minuscules avec des tirets bas.

Le projet généré contient notamment :

| Élément | Rôle |
|---|---|
| `lib/main.dart` | point d'entrée : c'est là que vous écrivez votre code Dart |
| `pubspec.yaml` | description du projet : nom, version, dépendances, ressources |
| `test/` | les tests automatisés (module 5) |
| `android/`, `ios/` | les projets natifs, utilisés pour la configuration et la publication |
| `web/`, `windows/`, `macos/`, `linux/` | selon les plateformes activées |

Vous passerez l'essentiel de votre temps dans `lib/`. Les dossiers `android/` et `ios/` ne se modifient que pour des réglages précis : nom de l'application, permissions, icônes, signature.

## Le fichier pubspec.yaml

`pubspec.yaml` est écrit en **YAML**, un format où l'**indentation** (des espaces, jamais de tabulations) définit la structure. Voici l'essentiel d'un fichier typique :

```yaml
name: carnet_recettes
description: "Un carnet de recettes réalisé avec Flutter."
publish_to: "none"
version: 1.0.0+1

environment:
  sdk: ^3.0.0

dependencies:
  flutter:
    sdk: flutter

dev_dependencies:
  flutter_test:
    sdk: flutter

flutter:
  uses-material-design: true
```

- `version: 1.0.0+1` : le **nom de version** visible par les utilisateurs (`1.0.0`), puis le **numéro de build** (`1`), qui doit augmenter à chaque publication sur les stores.
- `environment` fixe les versions de Dart acceptées ; le modèle généré par `flutter create` y met la version de votre SDK.
- `dependencies` liste les **paquets** utilisés par l'application ; `dev_dependencies` ceux qui ne servent qu'au développement (tests, analyse).

Les paquets se trouvent sur **pub.dev**. Pour en ajouter un, la commande `flutter pub add http` inscrit automatiquement la version courante dans `pubspec.yaml` et la télécharge. Après une modification manuelle, lancez `flutter pub get`.

## Tout est widget

En Flutter, l'interface entière est construite avec des **widgets**. Un widget est une **description immuable** d'une partie de l'interface : un texte, un bouton, une marge, une colonne, un écran entier. Les widgets s'imbriquent pour former un **arbre de widgets** (*widget tree*).

Flutter privilégie la **composition** : plutôt qu'un gros widget « bouton avec icône et marge » doté de dizaines d'options, on assemble de petits widgets spécialisés, `Padding` autour d'un `Row` qui contient une `Icon` et un `Text`.

## La plus petite application

Remplacez le contenu de `lib/main.dart` par :

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const CarnetApp());
}

class CarnetApp extends StatelessWidget {
  const CarnetApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Carnet de recettes',
      home: Scaffold(
        appBar: AppBar(title: const Text('Mes recettes')),
        body: const Center(
          child: Text('Bienvenue dans votre carnet !'),
        ),
      ),
    );
  }
}
```

- `import 'package:flutter/material.dart';` donne accès aux widgets de **Material Design**, le système de design de Google (module 3).
- `runApp` reçoit le widget racine et l'affiche sur tout l'écran.
- `MaterialApp` configure l'application : titre, thème, navigation, langue.
- `Scaffold` (« échafaudage ») fournit la structure d'un écran : barre du haut (`appBar`), contenu (`body`), bouton flottant…
- `Center` centre son enfant ; `Text` affiche un texte.

L'arbre correspondant se lit de haut en bas :

- `CarnetApp`
  - `MaterialApp`
    - `Scaffold`
      - `AppBar` → `Text('Mes recettes')`
      - `Center` → `Text('Bienvenue…')`

Les widgets qui n'ont qu'un enfant le reçoivent par le paramètre `child` ; ceux qui en ont plusieurs, par `children` (une liste).

## StatelessWidget : un widget sans état

`CarnetApp` hérite de `StatelessWidget` : un widget **sans état**, dont l'affichage dépend uniquement de ses paramètres. Il redéfinit une seule méthode, `build`, qui renvoie l'arbre de widgets à afficher. Flutter appelle `build` chaque fois qu'il a besoin de redessiner ce widget.

Le paramètre `{super.key}` transmet une **clé** facultative au parent `StatelessWidget` ; les clés servent à identifier les widgets dans certaines situations (listes réordonnées). Écrivez-le systématiquement : c'est la convention, et l'analyseur vous le rappellera.

## Créer ses propres widgets

Dès qu'une partie de l'interface se répète ou devient longue, extrayez-la dans un widget dédié, avec des paramètres :

```dart
class FicheRecette extends StatelessWidget {
  const FicheRecette({super.key, required this.titre, required this.minutes});

  final String titre;
  final int minutes;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(16),
      child: Row(
        children: [
          const Icon(Icons.restaurant_menu),
          const SizedBox(width: 12),
          Text(titre, style: Theme.of(context).textTheme.titleMedium),
          const Spacer(),
          Text('$minutes min'),
        ],
      ),
    );
  }
}
```

Utilisation, par exemple dans le `body` du `Scaffold` :

```dart
body: const Column(
  children: [
    FicheRecette(titre: 'Crêpes', minutes: 30),
    FicheRecette(titre: 'Omelette', minutes: 10),
  ],
),
```

Quelques widgets apparaissent ici : `Padding` ajoute une marge intérieure, `Row` aligne ses enfants horizontalement, `Column` verticalement, `SizedBox` crée un espace fixe, `Spacer` occupe tout l'espace libre, `Icon` affiche une icône Material (`Icons.…`). Vous les étudierez en détail au module 3.

`Theme.of(context)` lit le thème de l'application à partir du **BuildContext**, l'objet reçu par `build` qui indique **où** se trouve le widget dans l'arbre. Vous y reviendrez à la leçon suivante.

## const partout où c'est possible

Dans l'exemple ci-dessus, `const Icon(...)`, `const SizedBox(...)` et `const EdgeInsets.all(16)` sont des objets **constants** (module 2, leçon 1). Lorsque Flutter reconstruit l'écran, il réutilise ces objets tels quels au lieu d'en créer de nouveaux. En revanche, `Text(titre, …)` ne peut pas être `const`, car `titre` n'est connu qu'à l'exécution.

Un `const` placé devant un widget s'applique à tout ce qu'il contient : `const Column(children: [FicheRecette(…), …])` suppose que tous les enfants peuvent être constants.

## Hot reload et hot restart

Pendant que l'application tourne avec `flutter run` (ou depuis l'éditeur) :

| Action | Touche dans le terminal | Effet |
|---|---|---|
| **Hot reload** | `r` | injecte le code modifié et reconstruit l'interface **en conservant l'état** (le compteur garde sa valeur) |
| **Hot restart** | `R` | relance l'application depuis `main`, l'état est perdu |

Le hot reload ne suffit pas toujours : une modification de `main`, d'une valeur initiale de champ ou de `initState` demande un hot restart. Les éditeurs déclenchent souvent le hot reload à chaque enregistrement.

## À retenir

- `flutter create`, `flutter run`, `flutter doctor` ; le code vit dans `lib/`, la configuration dans `pubspec.yaml`.
- `pubspec.yaml` : nom, `version: nom+build`, dépendances (pub.dev, `flutter pub add`).
- Une interface Flutter est un **arbre de widgets** immuables, assemblés par composition (`child`, `children`).
- `StatelessWidget` : un widget sans état qui décrit son affichage dans `build(BuildContext context)`.
- Ajoutez `const` dès que possible et découpez l'interface en petits widgets réutilisables.

## Exercices

### Exercice 1 — Lire un arbre

Dessinez l'arbre de widgets de ce code, du plus haut au plus bas.

```dart
Scaffold(
  appBar: AppBar(title: const Text('Profil')),
  body: const Padding(
    padding: EdgeInsets.all(24),
    child: Column(
      children: [
        Icon(Icons.person, size: 64),
        Text('Sofia Rossi'),
      ],
    ),
  ),
)
```

```solution-text
Scaffold
├── appBar : AppBar
│   └── title : Text('Profil')
└── body : Padding (24 px de chaque côté)
    └── Column
        ├── Icon(Icons.person)
        └── Text('Sofia Rossi')
```

### Exercice 2 — Un widget réutilisable

Écrivez un `StatelessWidget` nommé `Etiquette` qui reçoit un texte et une icône, et les affiche côte à côte avec 8 pixels d'écart.

```solution-dart
class Etiquette extends StatelessWidget {
  const Etiquette({super.key, required this.texte, required this.icone});

  final String texte;
  final IconData icone;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Icon(icone),
        const SizedBox(width: 8),
        Text(texte),
      ],
    );
  }
}

// Utilisation : const Etiquette(texte: '30 min', icone: Icons.timer)
```

### Exercice 3 — Où mettre const ?

Dans `Text('Bonjour $prenom')` et `Text('Bonjour')`, lequel peut être précédé de `const` ? Pourquoi ?

```solution-text
Seul Text('Bonjour') peut être const : sa valeur est connue dès la compilation.
'Bonjour $prenom' dépend d'une variable connue seulement à l'exécution : le widget doit être créé normalement.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Que vaut l'expression 7 ~/ 2 en Dart ?", None,
     ["3.5", "3", "1", "4"], [1],
     "~/ est l'opérateur de division entière : il ne garde que la partie entière du quotient, soit 3. L'opérateur / renverrait le double 3.5, et % le reste, 1."),
    ("single", "Quelle déclaration convient à une valeur fixée une fois pour toutes, mais connue seulement à l'exécution (par exemple l'heure de démarrage) ?", None,
     ["const debut = DateTime.now();", "var debut = DateTime.now();",
      "final debut = DateTime.now();", "late const debut = DateTime.now();"], [2],
     "final fixe la valeur une seule fois, à l'exécution. const exige une valeur connue dès la compilation, ce qui n'est pas le cas de DateTime.now(). var autoriserait une réaffectation, et late const n'existe pas."),
    ("multiple", "Quelles déclarations sont acceptées par le compilateur Dart ?", None,
     ["String? ville = null;", "String ville = null;", "int? note;", "final int note = null;"], [0, 2],
     "Avec la null safety, seul un type suivi de ? accepte null. String? ville = null et int? note (qui vaut null par défaut) sont valides ; affecter null à un String ou à un int non nullable est refusé."),
    ("single", "Qu'affiche ce programme ?", "void main() {\n  String? surnom;\n  print(surnom ?? 'Invité');\n}",
     ["null", "Invité", "Une erreur à l'exécution", "Rien"], [1],
     "surnom vaut null ; l'opérateur ?? renvoie alors la valeur de droite, « Invité »."),
    ("single", "Quel est le risque de l'opérateur ! dans surnom!.length ?", None,
     ["Aucun, il convertit null en chaîne vide", "Il provoque une erreur à l'exécution si surnom vaut null",
      "Il empêche la compilation", "Il inverse la valeur booléenne"], [1],
     "! affirme que la valeur n'est pas nulle. Si elle l'est malgré tout, l'application s'arrête avec une erreur. Il vaut mieux tester la valeur ou utiliser ?? et ?."),
    ("single", "Comment appeler correctement cette fonction ?", "double prixTtc(double ht, {double taux = 0.2}) => ht * (1 + taux);",
     ["prixTtc(50, 0.1)", "prixTtc(ht: 50, taux: 0.1)", "prixTtc(taux: 0.1)", "prixTtc(50, taux: 0.1)"], [3],
     "ht est un paramètre positionnel obligatoire : il se passe sans nom. taux est nommé (entre accolades) : il se passe avec son nom, taux: 0.1, et peut être omis grâce à sa valeur par défaut."),
    ("single", "Qu'affiche ce programme ?", "void main() {\n  final notes = [12, 7, 15];\n  print(notes.where((n) => n >= 10).toList());\n}",
     ["[12, 15]", "(12, 15)", "[7]", "2"], [0],
     "where garde les éléments qui vérifient la condition (12 et 15) et toList() les range dans une vraie liste, affichée entre crochets. Sans toList(), on verrait un Iterable entre parenthèses."),
    ("true_false", "En Dart, l'écriture {} seule crée un Set vide.", None,
     ["Vrai", "Faux"], [1],
     "{} crée une Map vide. Pour un ensemble vide, il faut préciser le type : <String>{} ou Set<String>()."),
    ("single", "Que contient la liste résultat ?", "final enPromo = false;\nfinal items = ['Pain', if (enPromo) 'Brioche', ...['Lait', 'Oeufs']];",
     ["[Pain, Brioche, Lait, Oeufs]", "[Pain, Lait, Oeufs]", "[Pain, [Lait, Oeufs]]", "[Pain, null, Lait, Oeufs]"], [1],
     "Le if de collection n'ajoute 'Brioche' que si enPromo est vrai, ce qui n'est pas le cas. Le spread ... insère les éléments un par un, sans créer de liste imbriquée."),
    ("multiple", "Le programme lit stock['beurre'] alors que la clé n'existe pas dans la Map<String, int> stock. Quelles affirmations sont vraies ?", None,
     ["La lecture renvoie null", "La lecture lève une exception", "Le type de l'expression est int?",
      "stock['beurre'] ?? 0 donne une valeur de repli"], [0, 2, 3],
     "L'opérateur [] d'une Map renvoie null pour une clé absente, sans exception. Son type est donc int? ; l'opérateur ?? permet de fournir une valeur par défaut."),
]

QUIZ_M2 = [
    ("single", "Dans le constructeur const Recette({required this.titre}), que fait this.titre ?", None,
     ["Il lit le titre d'un autre objet", "Il affecte directement le paramètre au champ titre",
      "Il rend le champ titre privé", "Il crée un getter calculé"], [1],
     "La forme this.champ dans la liste des paramètres est un raccourci : la valeur passée est directement affectée au champ du même nom, sans corps de constructeur à écrire."),
    ("single", "Qu'affiche ce code ?", "class P {\n  const P(this.x);\n  final int x;\n}\nvoid main() {\n  const a = P(1);\n  const b = P(1);\n  print(identical(a, b));\n}",
     ["false", "Une erreur de compilation", "true", "null"], [2],
     "Deux expressions const identiques désignent le même objet canonique en mémoire : identical renvoie true. C'est ce qui rend les widgets const économiques."),
    ("multiple", "Quelles conditions doivent être remplies pour qu'une classe ait un constructeur const ?", None,
     ["Tous ses champs sont final", "Elle n'a aucune méthode",
      "Le constructeur est marqué const et n'a pas de corps", "Elle hérite de StatelessWidget"], [0, 2],
     "Un constructeur const exige des champs final et ne peut pas avoir de corps (seulement une liste d'initialisation). La classe peut avoir des méthodes et n'a pas besoin d'être un widget."),
    ("single", "Que renvoie une fonction déclarée async qui contient return 'ok'; ?", None,
     ["String", "Future<String>", "Stream<String>", "void"], [1],
     "Une fonction async renvoie toujours un Future : la valeur 'ok' sera disponible plus tard, via await ou then."),
    ("single", "Dans quel ordre ces lignes s'affichent-elles ?", "void main() {\n  print('A');\n  Future.delayed(Duration.zero, () => print('B'));\n  print('C');\n}",
     ["A, B, C", "B, A, C", "A, C, B", "C, A, B"], [2],
     "Même avec un délai nul, Future.delayed programme l'action pour plus tard : le code synchrone se termine d'abord (A puis C), puis la boucle d'événements exécute B."),
    ("true_false", "Une erreur levée dans un Future attendu avec await peut être capturée par un try/catch ordinaire.", None,
     ["Vrai", "Faux"], [0],
     "Avec await, l'erreur du Future est relancée à l'endroit de l'attente : un try/catch autour de l'await la capture, comme une erreur synchrone."),
    ("single", "Quel mot-clé produit une valeur dans une fonction async* ?", None,
     ["return", "await", "emit", "yield"], [3],
     "Dans un générateur async*, yield émet une valeur dans le Stream. return termine le générateur, await attend un Future, et emit n'est pas un mot-clé Dart."),
    ("single", "Que fait la touche r (hot reload) pendant flutter run ?", None,
     ["Elle relance l'application depuis main et efface l'état", "Elle injecte le code modifié et reconstruit l'interface en conservant l'état",
      "Elle recompile l'application en mode release", "Elle relance flutter doctor"], [1],
     "Le hot reload injecte le nouveau code et reconstruit les widgets sans perdre l'état. Le hot restart (R) relance l'application depuis main."),
    ("multiple", "Que trouve-t-on dans pubspec.yaml ?", None,
     ["Le nom et la version de l'application", "Les dépendances (paquets de pub.dev)",
      "Le code de l'écran d'accueil", "La déclaration de Material Design et des ressources"], [0, 1, 3],
     "pubspec.yaml décrit le projet : nom, version, contraintes de SDK, dépendances, ressources et uses-material-design. Le code Dart des écrans se trouve dans lib/."),
    ("single", "Pourquoi écrire const Text('Bonjour') plutôt que Text('Bonjour') ?", None,
     ["Pour que le texte soit en gras", "Pour que Flutter puisse réutiliser l'objet au lieu d'en créer un nouveau à chaque reconstruction",
      "Pour pouvoir modifier le texte plus tard", "Parce que Text exige const"], [1],
     "Un widget const est créé une seule fois, à la compilation : lors des reconstructions, Flutter le réutilise tel quel. Il ne peut d'ailleurs plus être modifié."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les bases de Dart",
        "description": "Variables, types, null safety, conditions, fonctions et collections : le langage de Flutter.",
        "status": "published",
        "lessons": [
            ("decouvrir-flutter-et-dart", "Découvrir Flutter et Dart",
             "Ce qu'est Flutter, où pratiquer, premières variables et types de base.", M1_L1, 40),
            ("null-safety-et-fonctions", "Null safety, conditions et fonctions",
             "Types nullables, opérateurs ?? et ?., switch, boucles et paramètres nommés.", M1_L2, 45),
            ("collections-dart", "Les collections : List, Set et Map",
             "Ranger, transformer et construire des collections, avec spread, if et for.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Les bases de Dart", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Dart avancé et premiers widgets",
        "description": "Classes et constructeurs, programmation asynchrone, puis la première application Flutter.",
        "status": "published",
        "lessons": [
            ("classes-et-constructeurs", "Classes, constructeurs nommés et const",
             "Classes immuables, constructeurs nommés, factory et const, héritage, enums.", M2_L1, 45),
            ("asynchrone-futures-streams", "Asynchrone : Future, async/await et Stream",
             "Attendre sans bloquer, gérer les erreurs, produire et écouter des flux.", M2_L2, 45),
            ("premiers-widgets", "Premier projet et premiers widgets",
             "flutter create, pubspec.yaml, arbre de widgets, StatelessWidget et hot reload.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Dart avancé et premiers widgets", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Construire des interfaces",
        "description": "Widgets avec état, cycle de vie, mise en page, Material 3, thèmes et listes.",
        "status": "published",
        "lessons": [
            ("stateful-et-cycle-de-vie", "StatefulWidget, setState et cycle de vie",
             "Rendre un widget interactif, suivre son cycle de vie, comprendre BuildContext.", _m35.M3_L1, 45),
            ("mise-en-page", "Mise en page et contraintes",
             "Row, Column, Expanded, Flexible, Stack, contraintes et écrans de toutes tailles.", _m35.M3_L2, 45),
            ("material-3-et-listes", "Material 3, thèmes et listes",
             "Thème à partir d'une couleur, widgets Material, ListView.builder.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Construire des interfaces", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Formulaires, navigation et état",
        "description": "Saisir et valider des données, passer d'un écran à l'autre et partager l'état.",
        "status": "published",
        "lessons": [
            ("formulaires-et-validation", "Formulaires et validation",
             "TextField, contrôleurs, Form, validateurs et envoi des données.", _m35.M4_L1, 45),
            ("navigation", "Naviguer entre les écrans",
             "Navigator, passage et retour de données, routes nommées, aperçu de go_router.", _m35.M4_L2, 45),
            ("gestion-etat", "Gérer l'état de l'application",
             "Remontée d'état, InheritedWidget, ChangeNotifier et Provider.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Formulaires, navigation et état", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Données, qualité et publication",
        "description": "Réseau, JSON, stockage local, accessibilité, tests, publication et mini-projet final.",
        "status": "published",
        "lessons": [
            ("reseau-json-stockage", "Réseau, JSON et stockage local",
             "Paquet http, modèles fromJson/toJson, FutureBuilder et shared_preferences.", _m35.M5_L1, 45),
            ("accessibilite-tests-publication", "Accessibilité, tests et publication",
             "Semantics, tests unitaires et de widgets, build Android et iOS.", _m35.M5_L2, 45),
            ("mini-projet-carnet-recettes", "Mini-projet : un carnet de recettes",
             "Liste, détail, formulaire, API fictive et favoris enregistrés localement.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Données, qualité et publication", _m35.QUIZ_M5),
    },
]
