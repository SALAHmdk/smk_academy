"""Modules 3 à 5 de « Flutter » (importé par content/flutter.py).

Code relu avec soin mais non compilé : aucun SDK Dart ni Flutter n'était disponible lors de la rédaction.
"""

# ---------------------------------------------------------------------------
# Module 3 — Construire des interfaces
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Avec ou sans état ?

Un `StatelessWidget` (module 2) affiche toujours la même chose pour les mêmes paramètres. Mais une interface réagit : un compteur augmente, une case se coche, un favori s'allume. Ces informations qui **changent pendant que le widget est affiché** forment son **état** (*state*).

| | `StatelessWidget` | `StatefulWidget` |
|---|---|---|
| Données | uniquement ses paramètres (`final`) | paramètres + un objet `State` modifiable |
| Se redessine quand… | son parent le reconstruit | son parent le reconstruit **ou** il appelle `setState` |
| Exemples | un titre, une icône, une fiche en lecture seule | un compteur, un bouton favori, un formulaire |

Règle simple : commencez par un `StatelessWidget`, et passez à un `StatefulWidget` seulement si le widget doit mémoriser quelque chose qui change.

## Anatomie d'un StatefulWidget

Un widget avec état est fait de **deux classes** :

```dart
import 'package:flutter/material.dart';

class Compteur extends StatefulWidget {
  const Compteur({super.key, this.depart = 0});

  final int depart;

  @override
  State<Compteur> createState() => _CompteurState();
}

class _CompteurState extends State<Compteur> {
  late int _valeur;

  @override
  void initState() {
    super.initState();
    _valeur = widget.depart;
  }

  void _incrementer() {
    setState(() {
      _valeur++;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Text('Portions : $_valeur', style: Theme.of(context).textTheme.headlineSmall),
        IconButton(
          onPressed: _incrementer,
          icon: const Icon(Icons.add),
          tooltip: 'Ajouter une portion',
        ),
      ],
    );
  }
}
```

1. `Compteur` (le widget) reste **immuable** : il ne contient que sa configuration (`depart`). Il crée son état avec `createState`.
2. `_CompteurState` (l'état) contient les données qui changent (`_valeur`) et la méthode `build`. Son nom commence par `_` : il est privé au fichier.
3. Depuis l'état, `widget` donne accès au widget associé : `widget.depart`.

Pourquoi deux classes ? Les widgets sont recréés très souvent (à chaque reconstruction du parent), alors que l'objet `State` est **conservé** par Flutter tant que le widget reste au même endroit de l'arbre. L'état survit donc aux reconstructions.

## setState : prévenir Flutter

Modifier `_valeur` ne suffit pas : Flutter ne sait pas que l'écran doit changer. `setState` fait deux choses : il exécute la fonction reçue (la modification), puis il **marque le widget comme à reconstruire**. Au prochain affichage (une image s'affiche toutes les quelques millisecondes), Flutter rappelle `build`.

```dart
// Incorrect : la valeur change, mais l'écran ne se met pas à jour.
void _incrementer() {
  _valeur++;
}

// Correct
void _incrementer() {
  setState(() => _valeur++);
}
```

Quelques règles :

- placez dans `setState` des modifications **synchrones et rapides** ; une fonction passée à `setState` ne doit pas être `async` : faites l'opération longue avant, puis appelez `setState` avec le résultat ;
- n'appelez jamais `setState` dans `build` : cela provoquerait une boucle de reconstructions ;
- après un `await`, le widget a pu disparaître (l'utilisateur a quitté l'écran) : vérifiez `mounted` avant d'appeler `setState`.

```dart
Future<void> _recharger() async {
  final nouvelles = await service.chargerRecettes();
  if (!mounted) return;          // l'écran a été fermé entre-temps
  setState(() => _recettes = nouvelles);
}
```

`setState` ne reconstruit que **ce widget et ses descendants**, pas toute l'application. C'est pourquoi on place l'état le plus bas possible dans l'arbre.

## Le cycle de vie d'un State

| Méthode | Quand ? | Usage typique |
|---|---|---|
| `initState()` | une seule fois, à la création | initialiser des variables, créer des contrôleurs, lancer un chargement |
| `didChangeDependencies()` | après `initState`, puis quand une dépendance héritée change (thème, `InheritedWidget`) | réagir à ces dépendances |
| `build()` | à chaque reconstruction | décrire l'interface (sans effet de bord) |
| `didUpdateWidget(ancien)` | quand le parent reconstruit le widget avec une nouvelle configuration | comparer `widget` et `ancien` |
| `dispose()` | une seule fois, quand le widget quitte définitivement l'arbre | libérer : contrôleurs, minuteurs, abonnements |

Deux règles à respecter : appelez `super.initState()` **en premier** dans `initState`, et `super.dispose()` **en dernier** dans `dispose`.

Exemple complet : un minuteur de cuisson qui doit absolument arrêter son `Timer` quand l'écran disparaît.

```dart
import 'dart:async';
import 'package:flutter/material.dart';

class MinuteurCuisson extends StatefulWidget {
  const MinuteurCuisson({super.key, required this.secondes});

  final int secondes;

  @override
  State<MinuteurCuisson> createState() => _MinuteurCuissonState();
}

class _MinuteurCuissonState extends State<MinuteurCuisson> {
  late int _restant;
  Timer? _timer;

  @override
  void initState() {
    super.initState();
    _restant = widget.secondes;
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_restant == 0) {
        _timer?.cancel();
        return;
      }
      setState(() => _restant--);
    });
  }

  @override
  void didUpdateWidget(MinuteurCuisson ancien) {
    super.didUpdateWidget(ancien);
    if (ancien.secondes != widget.secondes) {
      setState(() => _restant = widget.secondes);
    }
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Text(_restant > 0 ? 'Reste $_restant s' : 'Cuisson terminée !');
  }
}
```

> Oublier `dispose` est une source classique de fuites mémoire et d'erreurs « setState() called after dispose() » : tout ce que vous créez dans `initState` (Timer, abonnement à un Stream, `TextEditingController`, `AnimationController`) doit être libéré dans `dispose`.

## BuildContext : la position dans l'arbre

Chaque méthode `build` reçoit un `BuildContext`. C'est un repère qui indique **où se trouve ce widget dans l'arbre**. Il permet de remonter vers les ancêtres pour y trouver des informations partagées :

```dart
final theme = Theme.of(context);                 // le thème de l'application
final largeur = MediaQuery.sizeOf(context).width; // la taille de l'écran
Navigator.of(context).pop();                      // le navigateur le plus proche
ScaffoldMessenger.of(context).showSnackBar(       // le gestionnaire de messages
  const SnackBar(content: Text('Recette enregistrée')),
);
```

Toutes ces méthodes `X.of(context)` cherchent **au-dessus** du widget. Conséquence : un contexte situé au-dessus du `Scaffold` ne trouve pas ce `Scaffold`. Dans ce cas, le widget `Builder` fournit un nouveau contexte placé plus bas :

```dart
Scaffold(
  body: Builder(
    builder: (context) => FilledButton(
      onPressed: () => Scaffold.of(context).openDrawer(),
      child: const Text('Menu'),
    ),
  ),
  drawer: const Drawer(child: Text('Navigation')),
)
```

> N'utilisez pas un `BuildContext` après un `await` sans vérifier qu'il est toujours valide (`mounted` dans un `State`, ou `context.mounted`). L'analyseur Flutter signale ce cas avec l'avertissement `use_build_context_synchronously`.

## Un mot sur les clés

Quand des widgets **du même type** changent d'ordre (une liste triée, un élément supprimé), Flutter peut associer un `State` au mauvais widget. Une clé lève l'ambiguïté : `CarteRecette(key: ValueKey(recette.id), …)`. Vous n'en avez pas besoin la plupart du temps ; pensez-y pour les listes d'éléments avec état qui se réordonnent.

## À retenir

- Un `StatefulWidget` se compose d'un widget immuable et d'un objet `State` conservé entre les reconstructions.
- `setState(() { … })` modifie l'état puis demande une reconstruction ; jamais dans `build`, jamais `async`.
- Cycle de vie : `initState` → `didChangeDependencies` → `build` (souvent) → `didUpdateWidget` → `dispose`.
- Libérez dans `dispose` tout ce qui a été créé dans `initState` ; vérifiez `mounted` après un `await`.
- `BuildContext` situe le widget dans l'arbre ; `X.of(context)` cherche un ancêtre.

## Exercices

### Exercice 1 — Bouton favori

Écrivez un `StatefulWidget` `BoutonFavori` qui affiche `Icons.favorite_border` et passe à `Icons.favorite` (et inversement) à chaque appui.

```solution-dart
class BoutonFavori extends StatefulWidget {
  const BoutonFavori({super.key});

  @override
  State<BoutonFavori> createState() => _BoutonFavoriState();
}

class _BoutonFavoriState extends State<BoutonFavori> {
  bool _favori = false;

  @override
  Widget build(BuildContext context) {
    return IconButton(
      onPressed: () => setState(() => _favori = !_favori),
      icon: Icon(_favori ? Icons.favorite : Icons.favorite_border),
      tooltip: _favori ? 'Retirer des favoris' : 'Ajouter aux favoris',
    );
  }
}
```

### Exercice 2 — Trouver le bug

Ce widget affiche toujours « 0 clic », même après plusieurs appuis. Pourquoi ? Et quel second problème apparaîtrait si l'on déplaçait `_clics` dans la classe `Clics` ?

```dart
class _ClicsState extends State<Clics> {
  int _clics = 0;

  @override
  Widget build(BuildContext context) {
    return TextButton(
      onPressed: () => _clics++,
      child: Text('$_clics clic(s)'),
    );
  }
}
```

```solution-text
1. _clics est modifié sans setState : Flutter n'est pas prévenu et ne rappelle pas build.
   Correction : onPressed: () => setState(() => _clics++).
2. La classe du widget (Clics) doit rester immuable : ses champs sont final et elle est recréée à chaque
   reconstruction du parent. Un compteur placé là serait remis à zéro ; l'état modifiable va dans le State.
```

### Exercice 3 — Ordre du cycle de vie

Un écran contient un `StreamSubscription` créé avec `listen`. Dans quelles méthodes le créer et l'annuler ? Dans quel ordre appeler `super` ?

```solution-text
On crée l'abonnement dans initState, après super.initState() ; on l'annule (subscription.cancel())
dans dispose, avant super.dispose(). Le créer dans build le recréerait à chaque reconstruction.
```
"""

M3_L2 = r"""
## La règle d'or des contraintes

La mise en page de Flutter repose sur un principe court, à connaître par cœur : **les contraintes descendent, les tailles remontent, le parent fixe la position**.

1. Un parent transmet à chaque enfant des **contraintes** : une largeur et une hauteur minimales et maximales (`BoxConstraints`).
2. L'enfant choisit sa **taille** à l'intérieur de ces limites et la communique au parent.
3. Le parent **place** l'enfant.

Conséquence importante : un widget ne choisit pas librement sa taille ni sa position. Un `SizedBox(width: 2000)` dans un écran de 400 pixels de large mesurera 400 pixels, car la contrainte du parent l'emporte. Quand une mise en page vous surprend, demandez-vous : « quelles contraintes ce widget reçoit-il ? ».

> Les tailles s'expriment en **pixels logiques** : des unités indépendantes de la densité de l'écran. Un bouton de 48 pixels logiques a la même taille physique, à peu près, sur tous les téléphones.

## Row et Column

`Row` aligne ses enfants horizontalement, `Column` verticalement. Chacun a deux axes :

| | Axe principal (*main axis*) | Axe secondaire (*cross axis*) |
|---|---|---|
| `Row` | horizontal | vertical |
| `Column` | vertical | horizontal |

```dart
Row(
  mainAxisAlignment: MainAxisAlignment.spaceBetween,
  crossAxisAlignment: CrossAxisAlignment.center,
  children: const [
    Icon(Icons.timer),
    Text('30 min'),
    Icon(Icons.people),
    Text('4 parts'),
  ],
)
```

- `mainAxisAlignment` répartit les enfants sur l'axe principal : `start`, `center`, `end`, `spaceBetween`, `spaceAround`, `spaceEvenly`.
- `crossAxisAlignment` les aligne sur l'axe secondaire : `start`, `center`, `end`, `stretch`.
- `mainAxisSize: MainAxisSize.min` réduit le `Row` ou la `Column` à la taille de ses enfants (par défaut, ils occupent tout l'espace disponible sur l'axe principal).

## Espacer : Padding, SizedBox, Container

```dart
Padding(
  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
  child: Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text('Crêpes', style: Theme.of(context).textTheme.titleLarge),
      const SizedBox(height: 8),
      Container(
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          color: Theme.of(context).colorScheme.primaryContainer,
          borderRadius: BorderRadius.circular(12),
        ),
        child: const Text('Recette végétarienne'),
      ),
    ],
  ),
)
```

| Widget | Rôle |
|---|---|
| `Padding` | marge intérieure : `EdgeInsets.all(16)`, `.symmetric(...)`, `.only(left: 8)` |
| `SizedBox` | taille fixe, ou simple espace entre deux widgets |
| `Container` | combine marge, couleur, bordure, coins arrondis, taille ; pratique mais plus lourd |
| `Center`, `Align` | centrer ou aligner un enfant dans l'espace disponible |

> Préférez le widget le plus simple : `Padding` pour une marge, `SizedBox` pour un espace. `Container` est utile quand il faut une décoration.

## Partager l'espace : Expanded et Flexible

Dans un `Row` ou une `Column`, les enfants prennent par défaut leur taille naturelle. Pour qu'un enfant **occupe l'espace restant**, enveloppez-le dans `Expanded` :

```dart
Row(
  children: [
    const Icon(Icons.restaurant_menu),
    const SizedBox(width: 12),
    Expanded(
      child: Text(
        'Tarte fine aux pommes et à la cannelle, version express',
        overflow: TextOverflow.ellipsis,
      ),
    ),
    const Text('25 min'),
  ],
)
```

Sans `Expanded`, un titre trop long dépasserait de l'écran. Avec lui, le texte reçoit exactement la largeur restante et se termine par « … ».

Le paramètre `flex` répartit l'espace en proportions :

```dart
Row(
  children: [
    Expanded(flex: 2, child: Container(height: 40, color: Colors.teal)),
    Expanded(flex: 1, child: Container(height: 40, color: Colors.amber)),
  ],
)
// La zone verte occupe deux tiers de la largeur, la jaune un tiers.
```

`Flexible` ressemble à `Expanded`, avec une nuance : l'enfant **peut** occuper l'espace proposé, mais il a le droit d'être plus petit. En fait, `Expanded` est un `Flexible` avec `fit: FlexFit.tight` (taille imposée) ; `Flexible` utilise par défaut `FlexFit.loose` (taille maximale).

## Superposer : Stack et Positioned

`Stack` empile ses enfants les uns **au-dessus** des autres, le premier tout au fond. `Positioned` place un enfant par rapport aux bords du `Stack`. Exemple : une pastille « Nouveau » sur une image.

```dart
Stack(
  children: [
    ClipRRect(
      borderRadius: BorderRadius.circular(16),
      child: Image.network('https://images.exemple.fr/crepes.jpg',
          height: 180, width: double.infinity, fit: BoxFit.cover),
    ),
    const Positioned(
      top: 8,
      right: 8,
      child: Chip(label: Text('Nouveau')),
    ),
  ],
)
```

`double.infinity` demande « toute la largeur permise par les contraintes ». `BoxFit.cover` remplit la zone en recadrant l'image.

## Les deux erreurs les plus fréquentes

**1. Le débordement.** Une bande jaune et noire apparaît avec le message « A RenderFlex overflowed by … pixels » : les enfants d'un `Row` ou d'une `Column` sont plus grands que l'espace disponible. Solutions : `Expanded`/`Flexible`, `overflow: TextOverflow.ellipsis`, `Wrap` (qui passe à la ligne), ou un défilement avec `SingleChildScrollView`.

**2. La hauteur infinie.** Une `ListView` placée directement dans une `Column` provoque l'erreur « Vertical viewport was given unbounded height » : la `Column` laisse ses enfants choisir librement leur hauteur, et une liste défilante voudrait une hauteur infinie. Solution : donner une contrainte, en général avec `Expanded`.

```dart
Column(
  children: [
    const BarreDeRecherche(),
    Expanded(
      child: ListView(children: const [Text('Crêpes'), Text('Gratin')]),
    ),
  ],
)
```

## S'adapter à toutes les tailles d'écran

La même application tourne sur un petit téléphone, une tablette, en portrait ou en paysage. Quelques outils :

- `MediaQuery.sizeOf(context)` donne la taille de la fenêtre ;
- `LayoutBuilder` donne les **contraintes du parent**, ce qui permet d'adapter un widget à la place qui lui est réellement offerte ;
- `SafeArea` évite les zones masquées (encoche, barre d'état, coins arrondis) ;
- `Wrap` passe automatiquement à la ligne quand la place manque.

```dart
class GrilleRecettes extends StatelessWidget {
  const GrilleRecettes({super.key, required this.titres});

  final List<String> titres;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        final colonnes = constraints.maxWidth >= 840
            ? 3
            : constraints.maxWidth >= 600
                ? 2
                : 1;
        return GridView.count(
          crossAxisCount: colonnes,
          childAspectRatio: 3,
          children: [for (final t in titres) Card(child: Center(child: Text(t)))],
        );
      },
    );
  }
}
```

Les seuils 600 et 840 pixels logiques correspondent aux repères usuels de Material Design (fenêtre compacte, moyenne, étendue). Sur une tablette, une mise en page « liste à gauche, détail à droite » est souvent plus confortable que des écrans successifs.

> Évitez les tailles fixes pour les zones de texte : l'utilisateur peut agrandir la taille de police dans les réglages de son téléphone, et un texte enfermé dans une hauteur fixe serait coupé (leçon sur l'accessibilité, module 5).

## À retenir

- Les contraintes descendent, les tailles remontent, le parent fixe la position.
- `Row` et `Column` : axe principal et axe secondaire, `mainAxisAlignment`, `crossAxisAlignment`.
- `Expanded` occupe l'espace restant (avec `flex` pour les proportions) ; `Flexible` l'autorise sans l'imposer.
- `Stack` + `Positioned` superposent ; `Padding` et `SizedBox` espacent.
- Débordement ou hauteur infinie : ajoutez une contrainte (`Expanded`) ou un défilement. Adaptez la mise en page avec `LayoutBuilder` et `MediaQuery`.

## Exercices

### Exercice 1 — Une ligne d'ingrédient

Construisez une ligne qui affiche à gauche le nom d'un ingrédient (qui doit pouvoir être long sans déborder) et à droite sa quantité, avec 16 pixels de marge horizontale.

```solution-dart
Padding(
  padding: const EdgeInsets.symmetric(horizontal: 16),
  child: Row(
    children: [
      const Expanded(
        child: Text('Farine de blé complète', overflow: TextOverflow.ellipsis),
      ),
      const SizedBox(width: 8),
      Text('250 g', style: Theme.of(context).textTheme.labelLarge),
    ],
  ),
)
```

### Exercice 2 — Diagnostiquer

Une `Column` contient un titre puis un `ListView.builder`. L'application affiche « Vertical viewport was given unbounded height ». Expliquez et corrigez.

```solution-text
La Column ne donne pas de hauteur maximale à ses enfants, alors qu'une liste défilante a besoin d'une
hauteur bornée. On enveloppe la liste dans Expanded : elle reçoit alors toute la hauteur restante
sous le titre. (Autre option, plus rare : une hauteur fixe avec SizedBox.)
```

### Exercice 3 — Adapter la mise en page

Avec `LayoutBuilder`, affichez un `Row` (image à gauche, texte à droite) quand la largeur disponible est d'au moins 600 pixels logiques, et une `Column` sinon.

```solution-dart
LayoutBuilder(
  builder: (context, constraints) {
    const image = Icon(Icons.image, size: 120);
    const texte = Text('Une recette simple et rapide.');
    if (constraints.maxWidth >= 600) {
      return const Row(children: [image, SizedBox(width: 16), Expanded(child: texte)]);
    }
    return const Column(children: [image, SizedBox(height: 16), texte]);
  },
)
```
"""

M3_L3 = r"""
## Material 3 en bref

**Material Design** est le système de design de Google : une bibliothèque de composants (boutons, cartes, barres de navigation, champs de saisie) accompagnée de règles de couleurs, de typographie et d'espacement. Sa troisième version, **Material 3**, est le style par défaut des versions récentes de Flutter.

Flutter fournit aussi une bibliothèque **Cupertino** qui imite l'apparence d'iOS (`CupertinoButton`, `CupertinoNavigationBar`…). Beaucoup d'applications utilisent Material sur les deux plateformes ; Flutter adapte déjà certains comportements à iOS (défilement, transitions, polices système).

## Un thème à partir d'une seule couleur

Plutôt que de choisir chaque couleur à la main, Material 3 génère une **palette cohérente** (`ColorScheme`) à partir d'une couleur de départ (*seed color*) :

```dart
import 'package:flutter/material.dart';

void main() => runApp(const CarnetApp());

class CarnetApp extends StatelessWidget {
  const CarnetApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Carnet de recettes',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepOrange),
        useMaterial3: true,
      ),
      darkTheme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.deepOrange,
          brightness: Brightness.dark,
        ),
        useMaterial3: true,
      ),
      themeMode: ThemeMode.system,
      home: const AccueilPage(),
    );
  }
}
```

- `theme` est le thème clair, `darkTheme` le thème sombre ; `ThemeMode.system` suit le réglage du téléphone (`ThemeMode.light` ou `ThemeMode.dark` l'imposent).
- `useMaterial3: true` est déjà la valeur par défaut dans les versions récentes ; l'écrire ne nuit pas et rend l'intention explicite.
- Le `ColorScheme` généré contient des rôles nommés : `primary`, `onPrimary` (le texte posé sur `primary`), `primaryContainer`, `secondary`, `surface`, `error`… Les couleurs `onX` garantissent un contraste lisible sur la couleur `X`.

## Utiliser le thème dans les widgets

N'écrivez pas de couleurs ni de tailles de police en dur : lisez-les dans le thème. L'application reste cohérente et le mode sombre fonctionne sans effort.

```dart
@override
Widget build(BuildContext context) {
  final theme = Theme.of(context);
  return Container(
    color: theme.colorScheme.primaryContainer,
    padding: const EdgeInsets.all(16),
    child: Text(
      'Recette du jour',
      style: theme.textTheme.titleLarge?.copyWith(
        color: theme.colorScheme.onPrimaryContainer,
      ),
    ),
  );
}
```

Les styles de texte Material 3 portent des noms par rôle et par taille : `displayLarge`, `headlineMedium`, `titleLarge`, `titleMedium`, `bodyLarge`, `bodyMedium`, `labelLarge`… Ils sont nullables (`TextStyle?`), d'où le `?.` avant `copyWith`.

## Les widgets Material essentiels

| Widget | Usage |
|---|---|
| `Scaffold` | structure d'écran : `appBar`, `body`, `floatingActionButton`, `bottomNavigationBar`, `drawer` |
| `AppBar` | barre du haut : titre, bouton retour automatique, actions |
| `FilledButton` | action principale |
| `OutlinedButton`, `TextButton` | actions secondaires, de moins en moins visibles |
| `IconButton` | bouton icône (avec `tooltip`, qui sert aussi aux lecteurs d'écran) |
| `FloatingActionButton` | action principale flottante de l'écran |
| `Card`, `ListTile` | carte et ligne de liste prête à l'emploi (`leading`, `title`, `subtitle`, `trailing`) |
| `Chip` | petite étiquette |
| `NavigationBar` | barre de navigation du bas, de trois à cinq destinations |
| `SnackBar`, `AlertDialog` | message temporaire, boîte de dialogue |

Un écran qui en combine plusieurs :

```dart
class AccueilPage extends StatefulWidget {
  const AccueilPage({super.key});

  @override
  State<AccueilPage> createState() => _AccueilPageState();
}

class _AccueilPageState extends State<AccueilPage> {
  int _onglet = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Mes recettes'),
        actions: [
          IconButton(
            onPressed: () {},
            icon: const Icon(Icons.search),
            tooltip: 'Rechercher',
          ),
        ],
      ),
      body: Center(child: Text(_onglet == 0 ? 'Toutes les recettes' : 'Mes favoris')),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          ScaffoldMessenger.of(context).showSnackBar(
            const SnackBar(content: Text('Bientôt : ajouter une recette')),
          );
        },
        tooltip: 'Ajouter une recette',
        child: const Icon(Icons.add),
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _onglet,
        onDestinationSelected: (index) => setState(() => _onglet = index),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.menu_book), label: 'Recettes'),
          NavigationDestination(
            icon: Icon(Icons.favorite_border),
            selectedIcon: Icon(Icons.favorite),
            label: 'Favoris',
          ),
        ],
      ),
    );
  }
}
```

Une boîte de dialogue de confirmation renvoie un résultat grâce à `showDialog`, qui est asynchrone :

```dart
Future<bool> confirmerSuppression(BuildContext context) async {
  final reponse = await showDialog<bool>(
    context: context,
    builder: (context) => AlertDialog(
      title: const Text('Supprimer la recette ?'),
      content: const Text('Cette action est définitive.'),
      actions: [
        TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Annuler')),
        FilledButton(onPressed: () => Navigator.pop(context, true), child: const Text('Supprimer')),
      ],
    ),
  );
  return reponse ?? false;   // null si l'utilisateur ferme la boîte en touchant à côté
}
```

## Afficher des listes

Pour quelques éléments connus à l'avance, `ListView(children: [...])` suffit. Mais pour une liste longue ou de taille variable, utilisez **`ListView.builder`** : il ne construit que les éléments **visibles à l'écran** (et quelques-uns autour), au fur et à mesure du défilement. Une liste de 10 000 recettes reste ainsi fluide.

```dart
class ListeRecettes extends StatelessWidget {
  const ListeRecettes({super.key, required this.recettes});

  final List<Recette> recettes;

  @override
  Widget build(BuildContext context) {
    if (recettes.isEmpty) {
      return const Center(child: Text('Aucune recette pour le moment.'));
    }
    return ListView.builder(
      itemCount: recettes.length,
      itemBuilder: (context, index) {
        final recette = recettes[index];
        return ListTile(
          key: ValueKey(recette.id),
          leading: CircleAvatar(child: Text(recette.titre[0])),
          title: Text(recette.titre),
          subtitle: Text('${recette.minutes} min'),
          trailing: const Icon(Icons.chevron_right),
          onTap: () {
            // Ouvrir le détail (module 4)
          },
        );
      },
    );
  }
}
```

(`Recette` est la classe du module 2, avec un champ `id` en plus.)

- `itemCount` indique le nombre d'éléments ; sans lui, la liste serait infinie.
- `itemBuilder` est appelé pour chaque indice **affiché** ; il doit être rapide et sans effet de bord.
- Prévoyez toujours l'**état vide** : un écran blanc inquiète l'utilisateur.

Variantes utiles : `ListView.separated` ajoute un séparateur (`separatorBuilder: (context, index) => const Divider()`), et `GridView.builder` dispose les éléments en grille.

## À retenir

- `ColorScheme.fromSeed` crée une palette Material 3 complète ; `darkTheme` et `themeMode` gèrent le mode sombre.
- Lisez couleurs et styles avec `Theme.of(context)` au lieu de valeurs en dur.
- `Scaffold`, `AppBar`, `FilledButton`, `ListTile`, `Card`, `NavigationBar`, `SnackBar`, `AlertDialog` couvrent la plupart des écrans.
- `ListView.builder` construit seulement les éléments visibles : indispensable pour les longues listes.
- Pensez à l'état vide et aux `tooltip` des boutons icônes.

## Exercices

### Exercice 1 — Thème personnalisé

Modifiez `CarnetApp` pour utiliser `Colors.green` comme couleur de départ et imposer le mode sombre.

```solution-dart
MaterialApp(
  theme: ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: Colors.green)),
  darkTheme: ThemeData(
    colorScheme: ColorScheme.fromSeed(seedColor: Colors.green, brightness: Brightness.dark),
  ),
  themeMode: ThemeMode.dark,
  home: const AccueilPage(),
)
```

### Exercice 2 — Liste séparée

Affichez une liste de chaînes `ingredients` avec `ListView.separated`, un `Divider` entre deux lignes, et une icône `Icons.check` devant chaque ingrédient.

```solution-dart
ListView.separated(
  itemCount: ingredients.length,
  separatorBuilder: (context, index) => const Divider(height: 1),
  itemBuilder: (context, index) => ListTile(
    leading: const Icon(Icons.check),
    title: Text(ingredients[index]),
  ),
)
```

### Exercice 3 — Pourquoi builder ?

Un collègue affiche 5 000 produits avec `ListView(children: produits.map((p) => ProduitTile(p)).toList())`. L'écran met du temps à s'ouvrir. Expliquez et proposez une correction.

```solution-text
ListView(children: ...) construit immédiatement les 5 000 widgets, même invisibles.
ListView.builder(itemCount: produits.length, itemBuilder: (context, i) => ProduitTile(produits[i]))
ne construit que les éléments visibles, au fil du défilement : l'ouverture devient instantanée.
```
"""

QUIZ_M3 = [
    ("single", "Quand faut-il préférer un StatefulWidget à un StatelessWidget ?", None,
     ["Quand le widget a beaucoup d'enfants", "Quand le widget doit mémoriser une information qui change pendant qu'il est affiché",
      "Quand le widget utilise un thème", "Toujours, c'est plus performant"], [1],
     "Un StatefulWidget est utile quand une donnée change au cours de la vie du widget (compteur, case cochée…). Sinon, un StatelessWidget, plus simple, suffit."),
    ("single", "Que fait setState(() => _valeur++) ?", None,
     ["Il modifie _valeur sans rien redessiner", "Il recrée l'objet State",
      "Il exécute la modification puis demande à Flutter de reconstruire le widget", "Il enregistre _valeur sur le disque"], [2],
     "setState exécute la fonction reçue puis marque le widget comme à reconstruire : Flutter rappelle build et l'écran reflète la nouvelle valeur. L'objet State, lui, est conservé."),
    ("multiple", "Que doit-on faire dans dispose() ?", None,
     ["Annuler les Timer et les abonnements à des Stream", "Libérer les contrôleurs (TextEditingController…)",
      "Appeler setState une dernière fois", "Appeler super.dispose() à la fin"], [0, 1, 3],
     "dispose libère ce qui a été créé pour le widget (minuteurs, abonnements, contrôleurs) et appelle super.dispose() en dernier. Appeler setState dans dispose provoquerait une erreur."),
    ("single", "Après un await dans une méthode d'un State, que faut-il vérifier avant d'appeler setState ?", None,
     ["Que mounted est vrai", "Que build a été appelé", "Que le thème n'a pas changé", "Que le Future vaut null"], [0],
     "Pendant l'attente, l'utilisateur a pu quitter l'écran et le State être détruit. if (!mounted) return; évite d'appeler setState sur un widget qui n'est plus dans l'arbre."),
    ("true_false", "Dans une Row, l'axe principal est vertical.", None,
     ["Vrai", "Faux"], [1],
     "L'axe principal d'une Row est horizontal (le sens dans lequel elle aligne ses enfants) ; son axe secondaire est vertical. C'est l'inverse pour une Column."),
    ("single", "Un long titre dépasse de l'écran dans une Row et affiche une bande jaune et noire. Quelle est la correction la plus adaptée ?", None,
     ["Envelopper le titre dans Expanded (avec overflow: TextOverflow.ellipsis)", "Mettre le titre en const",
      "Remplacer la Row par un Stack", "Augmenter la taille de police"], [0],
     "Expanded donne au texte exactement la largeur restante ; avec ellipsis, il se termine par « … » au lieu de déborder."),
    ("single", "Quelle phrase résume la mise en page de Flutter ?", None,
     ["Les tailles descendent, les contraintes remontent", "Chaque widget choisit librement sa taille et sa position",
      "Les contraintes descendent, les tailles remontent, le parent fixe la position", "Le widget racine calcule toutes les positions"], [2],
     "Le parent transmet des contraintes, l'enfant choisit sa taille à l'intérieur et la renvoie, puis le parent le positionne."),
    ("multiple", "Quels outils aident à adapter une interface aux différentes tailles d'écran ?", None,
     ["LayoutBuilder", "MediaQuery.sizeOf(context)", "Des hauteurs fixes pour tous les textes", "Wrap"], [0, 1, 3],
     "LayoutBuilder donne les contraintes du parent, MediaQuery la taille de la fenêtre et Wrap passe à la ligne si nécessaire. Des hauteurs fixes pour le texte cassent l'affichage quand l'utilisateur agrandit la police."),
    ("single", "Pourquoi ListView.builder est-il recommandé pour une longue liste ?", None,
     ["Il trie automatiquement les éléments", "Il ne construit que les éléments visibles, au fil du défilement",
      "Il met les éléments en cache sur le disque", "Il est le seul à accepter des ListTile"], [1],
     "ListView.builder appelle itemBuilder uniquement pour les éléments affichés (et quelques-uns autour), ce qui garde la liste fluide quelle que soit sa taille."),
    ("single", "Quelle est la bonne façon d'obtenir la couleur principale du thème dans un widget ?", None,
     ["Colors.blue", "ThemeData().primaryColor", "MaterialApp.color", "Theme.of(context).colorScheme.primary"], [3],
     "Theme.of(context) remonte l'arbre jusqu'au thème de l'application ; colorScheme.primary suit donc la couleur de départ et le mode clair ou sombre. Une couleur en dur ignorerait le thème."),
]

# ---------------------------------------------------------------------------
# Module 4 — Formulaires, navigation et état
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Saisir du texte : TextField

`TextField` est le champ de saisie de base. Son apparence se règle avec `InputDecoration` :

```dart
TextField(
  decoration: const InputDecoration(
    labelText: 'Titre de la recette',
    hintText: 'Par exemple : Crêpes de la Chandeleur',
    prefixIcon: Icon(Icons.edit),
    border: OutlineInputBorder(),
  ),
  textInputAction: TextInputAction.next,
  onChanged: (texte) => print('Saisie : $texte'),
)
```

| Paramètre | Rôle |
|---|---|
| `labelText`, `hintText`, `helperText` | étiquette, exemple grisé, aide sous le champ |
| `keyboardType` | type de clavier : `TextInputType.number`, `.emailAddress`, `.multiline`… |
| `textInputAction` | bouton de validation du clavier : `next`, `done`, `search`… |
| `obscureText: true` | masque la saisie (mots de passe) |
| `maxLines` | nombre de lignes (`null` pour un champ qui s'agrandit) |
| `onChanged`, `onSubmitted` | fonctions appelées à chaque frappe ou à la validation |

> `labelText` n'est pas qu'un détail visuel : les lecteurs d'écran l'annoncent. Un champ sans étiquette est inutilisable pour une personne non voyante.

## Lire et modifier la valeur : TextEditingController

Pour lire le texte à tout moment (au clic sur « Enregistrer »), ou pour le modifier depuis le code, on associe au champ un **contrôleur**. Comme tout objet créé par un widget, il se crée dans le `State` et se libère dans `dispose` :

```dart
class RechercheRecette extends StatefulWidget {
  const RechercheRecette({super.key});

  @override
  State<RechercheRecette> createState() => _RechercheRecetteState();
}

class _RechercheRecetteState extends State<RechercheRecette> {
  final _controleur = TextEditingController();

  @override
  void dispose() {
    _controleur.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Row(
      children: [
        Expanded(
          child: TextField(
            controller: _controleur,
            decoration: const InputDecoration(labelText: 'Rechercher'),
          ),
        ),
        IconButton(
          onPressed: () => _controleur.clear(),
          icon: const Icon(Icons.clear),
          tooltip: 'Effacer',
        ),
        FilledButton(
          onPressed: () {
            final terme = _controleur.text.trim();
            ScaffoldMessenger.of(context).showSnackBar(
              SnackBar(content: Text('Recherche : $terme')),
            );
          },
          child: const Text('OK'),
        ),
      ],
    );
  }
}
```

`_controleur.text` lit la valeur, `_controleur.text = '…'` la remplace, `clear()` l'efface.

## Form : valider plusieurs champs d'un coup

Un vrai formulaire regroupe plusieurs champs qu'il faut **valider** avant d'enregistrer. Flutter fournit pour cela :

- `Form`, qui regroupe les champs ;
- `TextFormField`, un `TextField` doté d'un **validateur** ;
- une `GlobalKey<FormState>`, qui donne accès à l'état du formulaire pour lancer `validate()` et `save()`.

Un **validateur** est une fonction qui reçoit la valeur saisie (`String?`) et renvoie **`null` si tout va bien**, ou **le message d'erreur** à afficher sous le champ.

```dart
class FormulaireRecette extends StatefulWidget {
  const FormulaireRecette({super.key});

  @override
  State<FormulaireRecette> createState() => _FormulaireRecetteState();
}

class _FormulaireRecetteState extends State<FormulaireRecette> {
  final _cleFormulaire = GlobalKey<FormState>();
  String _titre = '';
  int _minutes = 0;
  bool _vegetarienne = false;

  void _enregistrer() {
    final formulaire = _cleFormulaire.currentState!;
    if (!formulaire.validate()) return;   // affiche les erreurs et s'arrête
    formulaire.save();                     // appelle chaque onSaved
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text('« $_titre » enregistrée ($_minutes min)')),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Form(
      key: _cleFormulaire,
      autovalidateMode: AutovalidateMode.onUserInteraction,
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          TextFormField(
            decoration: const InputDecoration(labelText: 'Titre'),
            textInputAction: TextInputAction.next,
            validator: (valeur) {
              if (valeur == null || valeur.trim().isEmpty) {
                return 'Saisissez un titre.';
              }
              if (valeur.trim().length < 3) {
                return 'Le titre doit contenir au moins 3 caractères.';
              }
              return null;
            },
            onSaved: (valeur) => _titre = valeur!.trim(),
          ),
          const SizedBox(height: 16),
          TextFormField(
            decoration: const InputDecoration(
              labelText: 'Durée',
              suffixText: 'min',
            ),
            keyboardType: TextInputType.number,
            validator: (valeur) {
              final minutes = int.tryParse(valeur ?? '');
              if (minutes == null || minutes <= 0) {
                return 'Saisissez un nombre de minutes positif.';
              }
              return null;
            },
            onSaved: (valeur) => _minutes = int.parse(valeur!),
          ),
          SwitchListTile(
            title: const Text('Recette végétarienne'),
            value: _vegetarienne,
            onChanged: (v) => setState(() => _vegetarienne = v),
          ),
          const SizedBox(height: 24),
          FilledButton.icon(
            onPressed: _enregistrer,
            icon: const Icon(Icons.save),
            label: const Text('Enregistrer'),
          ),
        ],
      ),
    );
  }
}
```

Le déroulement :

1. l'utilisateur appuie sur « Enregistrer » ;
2. `validate()` appelle **tous** les validateurs ; les messages d'erreur s'affichent sous les champs concernés et la méthode renvoie `false` s'il y a au moins une erreur ;
3. si tout est valide, `save()` appelle les `onSaved` qui copient les valeurs dans l'état ;
4. on utilise les valeurs (ici un message ; plus tard, un enregistrement ou un appel réseau).

`AutovalidateMode.onUserInteraction` revalide un champ dès que l'utilisateur l'a modifié : l'erreur disparaît dès qu'elle est corrigée, sans attendre un nouvel envoi.

Le formulaire est placé dans une `ListView` : quand le clavier s'ouvre, l'écran rétrécit et le contenu peut défiler au lieu de déborder.

## Bien valider

- Validez **dans l'application** pour le confort (retour immédiat), mais considérez que le **serveur** doit toujours revalider : une application peut être contournée.
- Rédigez des messages qui disent **quoi faire** (« Saisissez un nombre de minutes positif. ») plutôt que « Valeur invalide ».
- `int.tryParse` évite les exceptions : il renvoie `null` si le texte n'est pas un nombre.
- Ne stockez jamais un mot de passe en clair dans l'application ; pour les données sensibles, utilisez un stockage sécurisé dédié (par exemple le paquet `flutter_secure_storage`).

On peut aussi écrire les validateurs comme des fonctions réutilisables, faciles à tester (module 5) :

```dart
String? validerEmail(String? valeur) {
  final texte = valeur?.trim() ?? '';
  if (texte.isEmpty) return "Saisissez votre adresse e-mail.";
  if (!texte.contains('@') || !texte.contains('.')) {
    return 'Cette adresse ne semble pas valide (exemple : nom@exemple.fr).';
  }
  return null;
}

// Dans le formulaire : TextFormField(validator: validerEmail, ...)
```

## Autres contrôles de saisie

| Widget | Usage |
|---|---|
| `Checkbox`, `CheckboxListTile` | case à cocher |
| `Switch`, `SwitchListTile` | interrupteur oui/non |
| `Slider` | valeur numérique sur une plage (nombre de portions) |
| `SegmentedButton` | choix parmi quelques options (facile, moyen, difficile) |
| `showDatePicker` | sélection d'une date dans une boîte de dialogue |

Ils fonctionnent tous de la même manière : une **valeur** affichée (`value`) et une **fonction** appelée au changement (`onChanged`), dans laquelle vous appelez `setState`. Le widget ne change pas tout seul : c'est votre état qui fait foi.

## À retenir

- `TextField` + `InputDecoration` pour saisir ; `keyboardType` adapte le clavier.
- Un `TextEditingController` se crée dans le `State` et se libère dans `dispose`.
- `Form` + `TextFormField` + `GlobalKey<FormState>` : `validate()` puis `save()`.
- Un validateur renvoie `null` si la valeur est correcte, sinon le message d'erreur.
- Messages d'erreur utiles, revalidation côté serveur, pas de secret en clair.

## Exercices

### Exercice 1 — Validateur de portions

Écrivez un validateur `String? validerPortions(String? valeur)` qui accepte un entier entre 1 et 20.

```solution-dart
String? validerPortions(String? valeur) {
  final n = int.tryParse(valeur?.trim() ?? '');
  if (n == null) return 'Saisissez un nombre entier.';
  if (n < 1 || n > 20) return 'Choisissez entre 1 et 20 portions.';
  return null;
}
```

### Exercice 2 — Contrôleur oublié

Que manque-t-il dans ce code ? Quelles en sont les conséquences ?

```dart
class _NoteState extends State<Note> {
  @override
  Widget build(BuildContext context) {
    final controleur = TextEditingController();
    return TextField(controller: controleur);
  }
}
```

```solution-text
Le contrôleur est créé dans build : un nouveau contrôleur est fabriqué à chaque reconstruction,
et le texte saisi est perdu. Il n'est jamais libéré non plus.
Correction : déclarer final _controleur = TextEditingController(); comme champ du State,
et appeler _controleur.dispose() dans dispose(), avant super.dispose().
```

### Exercice 3 — Déroulement d'un envoi

Dans `_enregistrer`, pourquoi appelle-t-on `validate()` **avant** `save()` ?

```solution-text
validate() vérifie tous les champs et affiche les erreurs. Si l'on appelait save() d'abord, les onSaved
copieraient des valeurs non vérifiées : int.parse pourrait même lever une exception sur une durée invalide.
On n'enregistre donc que si validate() a renvoyé true.
```
"""

M4_L2 = r"""
## La pile d'écrans

Une application mobile empile ses écrans comme des cartes : ouvrir le détail d'une recette **pose** un nouvel écran au-dessus de la liste ; revenir en arrière le **retire**. En Flutter, chaque écran est une **route**, et le widget `Navigator` gère cette **pile** de routes. `MaterialApp` crée un `Navigator` pour vous.

| Action | Méthode | Effet sur la pile |
|---|---|---|
| ouvrir un écran | `Navigator.push` | ajoute une route au sommet |
| revenir | `Navigator.pop` | retire la route du sommet |
| remplacer | `Navigator.pushReplacement` | remplace la route du sommet (après une connexion, par exemple) |

Le bouton retour de l'`AppBar`, le geste de retour d'iOS et le bouton ou geste retour d'Android appellent automatiquement `pop`.

## Ouvrir un écran et lui passer des données

La méthode la plus directe : créer l'écran avec ses paramètres, dans une `MaterialPageRoute` (qui fournit l'animation de transition propre à chaque plateforme).

```dart
class DetailRecettePage extends StatelessWidget {
  const DetailRecettePage({super.key, required this.recette});

  final Recette recette;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(recette.titre)),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Text('Préparation : ${recette.minutes} minutes'),
      ),
    );
  }
}

// Dans la liste, au toucher d'une ligne :
ListTile(
  title: Text(recette.titre),
  onTap: () {
    Navigator.push(
      context,
      MaterialPageRoute(builder: (context) => DetailRecettePage(recette: recette)),
    );
  },
)
```

Les données passent par le **constructeur** : c'est simple, typé et vérifié par le compilateur. Une faute de frappe ou un paramètre oublié est signalé immédiatement.

## Revenir avec un résultat

`Navigator.push` renvoie un `Future` qui se termine quand l'écran ouvert est refermé, avec la valeur passée à `pop`. Exemple : l'écran de formulaire renvoie la nouvelle recette à la liste.

```dart
// Dans l'écran formulaire, après validation :
Navigator.pop(context, Recette(id: 7, titre: _titre, minutes: _minutes));

// Dans l'écran liste (un State) :
Future<void> _ouvrirFormulaire() async {
  final nouvelle = await Navigator.push<Recette>(
    context,
    MaterialPageRoute(builder: (context) => const FormulaireRecettePage()),
  );
  if (nouvelle == null || !mounted) return;
  setState(() => _recettes.add(nouvelle));
  ScaffoldMessenger.of(context).showSnackBar(
    SnackBar(content: Text('« ${nouvelle.titre} » ajoutée')),
  );
}
```

- Le paramètre de type `<Recette>` précise le type du résultat.
- Le résultat vaut `null` si l'utilisateur est revenu en arrière sans enregistrer : il faut toujours prévoir ce cas.
- Après l'`await`, on vérifie `mounted` avant d'utiliser `setState` et `context` (module 3).

## Les routes nommées

Une autre approche déclare les écrans par un **nom** (un chemin), dans `MaterialApp` :

```dart
MaterialApp(
  initialRoute: '/',
  routes: {
    '/': (context) => const ListeRecettesPage(),
    '/apropos': (context) => const AProposPage(),
  },
  onGenerateRoute: (settings) {
    if (settings.name == '/detail') {
      final recette = settings.arguments as Recette;
      return MaterialPageRoute(
        builder: (context) => DetailRecettePage(recette: recette),
      );
    }
    return null;   // route inconnue
  },
)

// Navigation :
Navigator.pushNamed(context, '/apropos');
Navigator.pushNamed(context, '/detail', arguments: recette);
```

- `routes` associe des noms à des écrans sans paramètre ;
- `onGenerateRoute` est appelé pour les noms absents de `routes` : on y lit les `arguments` et on construit la route ;
- dans un écran déclaré dans `routes`, on peut aussi lire les arguments avec `ModalRoute.of(context)!.settings.arguments`.

> Inconvénient : `arguments` est de type `Object?`. La conversion `as Recette` n'est vérifiée qu'à l'exécution, et une erreur de nom de route ne se voit qu'en testant. La documentation de Flutter ne recommande plus les routes nommées pour la plupart des applications : pour une petite application, `Navigator.push` avec constructeur suffit ; pour une application plus grande, on utilise un paquet de routage.

## Aperçu : go_router

Les applications d'une certaine taille ont souvent besoin de **liens profonds** (*deep links*) : ouvrir directement l'écran d'une recette depuis un lien web ou une notification, ou afficher une adresse lisible dans le navigateur avec Flutter web. Le paquet **go_router**, maintenu par l'équipe Flutter, est une solution répandue. Il décrit les écrans comme des **chemins d'URL** :

```dart
import 'package:go_router/go_router.dart';

final routeur = GoRouter(
  routes: [
    GoRoute(
      path: '/',
      builder: (context, state) => const ListeRecettesPage(),
      routes: [
        GoRoute(
          path: 'recettes/:id',
          builder: (context, state) =>
              DetailParIdPage(id: int.parse(state.pathParameters['id']!)),
        ),
      ],
    ),
  ],
);

// Dans main : MaterialApp.router(routerConfig: routeur)
// Navigation : context.go('/recettes/12');
```

Retenez surtout le principe : un **chemin** (`/recettes/12`) avec des **paramètres** (`:id`), et un écran capable de se construire à partir de ce seul identifiant. L'API de go_router a évolué au fil de ses versions majeures (des noms de propriétés ont changé) : avant de l'adopter, suivez la documentation de la version que vous installez, sur pub.dev.

## Bonnes pratiques de navigation

- Un écran **reçoit** ce dont il a besoin (par constructeur ou par identifiant) au lieu d'aller le chercher dans une variable globale.
- Pour un écran ouvert à partir d'un lien profond, passez plutôt un **identifiant** et chargez les données : l'objet complet n'existe pas encore.
- Gardez la pile cohérente : après une connexion réussie, `pushReplacement` évite de revenir à l'écran de connexion avec le bouton retour.
- Sur Android, le retour système ferme l'écran du sommet ; pour l'intercepter (formulaire non enregistré), Flutter fournit le widget `PopScope`.

## À retenir

- `Navigator` gère une pile de routes : `push` ajoute, `pop` retire.
- `MaterialPageRoute(builder: …)` + constructeur : la façon la plus simple et la plus sûre de passer des données.
- `await Navigator.push<T>(...)` récupère le résultat passé à `pop(context, valeur)` ; il vaut `null` en cas d'abandon.
- Routes nommées : `routes`, `onGenerateRoute`, `arguments` (non typés) ; aujourd'hui peu recommandées.
- go_router décrit la navigation par chemins d'URL et gère les liens profonds ; vérifiez la documentation de la version utilisée.

## Exercices

### Exercice 1 — Ouvrir « À propos »

Ajoutez dans l'`AppBar` de la liste un bouton icône `Icons.info_outline` qui ouvre un écran `AProposPage` affichant le nom de l'application.

```solution-dart
class AProposPage extends StatelessWidget {
  const AProposPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('À propos')),
      body: const Center(child: Text('Carnet de recettes — SMK Academy')),
    );
  }
}

// Dans l'AppBar de la liste :
actions: [
  IconButton(
    tooltip: 'À propos',
    icon: const Icon(Icons.info_outline),
    onPressed: () => Navigator.push(
      context,
      MaterialPageRoute(builder: (context) => const AProposPage()),
    ),
  ),
],
```

### Exercice 2 — Choisir une difficulté

Écrivez un écran `ChoixDifficultePage` affichant trois `ListTile` (« Facile », « Moyenne », « Difficile »). Le toucher d'une ligne referme l'écran en renvoyant le texte choisi. Côté appelant, affichez le choix dans une `SnackBar`.

```solution-dart
class ChoixDifficultePage extends StatelessWidget {
  const ChoixDifficultePage({super.key});

  @override
  Widget build(BuildContext context) {
    const choix = ['Facile', 'Moyenne', 'Difficile'];
    return Scaffold(
      appBar: AppBar(title: const Text('Difficulté')),
      body: ListView(
        children: [
          for (final c in choix)
            ListTile(title: Text(c), onTap: () => Navigator.pop(context, c)),
        ],
      ),
    );
  }
}

// Côté appelant (dans un State) :
Future<void> _choisir() async {
  final choix = await Navigator.push<String>(
    context,
    MaterialPageRoute(builder: (context) => const ChoixDifficultePage()),
  );
  if (choix == null || !mounted) return;
  ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Choix : $choix')));
}
```

### Exercice 3 — Constructeur ou arguments ?

Citez deux avantages du passage de données par constructeur par rapport à `arguments` des routes nommées.

```solution-text
1. Le typage : le compilateur vérifie le type et la présence des paramètres (required),
   alors que arguments est un Object? converti avec as, qui peut échouer à l'exécution.
2. La lisibilité : on voit directement dans l'appel ce que l'écran reçoit, et l'éditeur
   propose les paramètres ; aucune chaîne de nom de route ne peut être mal orthographiée.
```
"""

M4_L3 = r"""
## Deux sortes d'état

| | État **local** (éphémère) | État **partagé** (de l'application) |
|---|---|---|
| Exemples | l'onglet sélectionné, une case cochée, l'animation en cours | les favoris, le panier, l'utilisateur connecté, la liste des recettes |
| Utilisé par | un seul widget | plusieurs écrans |
| Outil | `StatefulWidget` + `setState` | remontée d'état, `InheritedWidget`, `ChangeNotifier`, paquets dédiés |

`setState` suffit pour l'état local. Le problème commence quand **deux écrans** doivent voir la même donnée : l'écran de détail marque une recette en favori, et la liste doit afficher le cœur plein en revenant.

## Remonter l'état

Première solution, sans aucun outil : placer l'état dans l'**ancêtre commun** des widgets qui l'utilisent, puis le transmettre vers le bas par les constructeurs. Les enfants signalent les changements grâce à des **fonctions de rappel** (*callbacks*).

```dart
class CarnetPage extends StatefulWidget {
  const CarnetPage({super.key});

  @override
  State<CarnetPage> createState() => _CarnetPageState();
}

class _CarnetPageState extends State<CarnetPage> {
  final Set<int> _favoris = {};

  void _basculer(int id) {
    setState(() {
      if (!_favoris.remove(id)) _favoris.add(id);
    });
  }

  @override
  Widget build(BuildContext context) {
    return ListView(
      children: [
        for (final r in recettesExemple)
          LigneRecette(
            recette: r,
            favori: _favoris.contains(r.id),
            onFavori: () => _basculer(r.id),
          ),
      ],
    );
  }
}

class LigneRecette extends StatelessWidget {
  const LigneRecette({
    super.key,
    required this.recette,
    required this.favori,
    required this.onFavori,
  });

  final Recette recette;
  final bool favori;
  final VoidCallback onFavori;

  @override
  Widget build(BuildContext context) {
    return ListTile(
      title: Text(recette.titre),
      trailing: IconButton(
        onPressed: onFavori,
        icon: Icon(favori ? Icons.favorite : Icons.favorite_border),
        tooltip: favori ? 'Retirer des favoris' : 'Ajouter aux favoris',
      ),
    );
  }
}
```

(`recettesExemple` est une liste de `Recette` définie ailleurs dans l'application.)

`LigneRecette` est devenue **sans état** : elle affiche ce qu'on lui donne (`favori`) et prévient son parent (`onFavori`). `VoidCallback` est simplement le type `void Function()`. `_favoris.remove(id)` renvoie `true` si l'élément était présent : on l'ajoute dans le cas contraire.

Cette technique est saine et suffit souvent. Sa limite : si l'état est utile très bas dans l'arbre, il faut le faire passer par tous les widgets intermédiaires, même ceux qui ne s'en servent pas (on parle de *prop drilling*).

## InheritedWidget : le principe

Flutter possède un mécanisme pour rendre une donnée **accessible à tous les descendants** sans la passer de constructeur en constructeur : l'`InheritedWidget`. Vous l'utilisez déjà sans le savoir : `Theme.of(context)` et `MediaQuery.sizeOf(context)` reposent dessus.

```dart
class ReglagesCarnet extends InheritedWidget {
  const ReglagesCarnet({super.key, required this.unitesMetriques, required super.child});

  final bool unitesMetriques;

  static ReglagesCarnet of(BuildContext context) {
    final resultat = context.dependOnInheritedWidgetOfExactType<ReglagesCarnet>();
    assert(resultat != null, 'Aucun ReglagesCarnet au-dessus de ce widget');
    return resultat!;
  }

  @override
  bool updateShouldNotify(ReglagesCarnet ancien) =>
      unitesMetriques != ancien.unitesMetriques;
}

// Placé haut dans l'arbre :  ReglagesCarnet(unitesMetriques: true, child: MaterialApp(...))
// Lu n'importe où dessous :  final metrique = ReglagesCarnet.of(context).unitesMetriques;
```

- `dependOnInheritedWidgetOfExactType` trouve l'ancêtre le plus proche de ce type **et abonne** le widget appelant : il sera reconstruit si la valeur change.
- `updateShouldNotify` décide si un changement mérite de reconstruire les abonnés.

Un `InheritedWidget` est immuable : il diffuse une valeur, mais ne sait pas la modifier. En pratique, on l'écrit rarement à la main ; les solutions suivantes s'appuient sur lui.

## ChangeNotifier : un modèle qui prévient

`ChangeNotifier` (fourni par Flutter) est une classe dont on hérite pour créer un **modèle** : un objet qui contient l'état, les méthodes qui le modifient, et qui **prévient ses auditeurs** en appelant `notifyListeners()`.

```dart
import 'package:flutter/foundation.dart';

class Favoris extends ChangeNotifier {
  final Set<int> _ids = {};

  Set<int> get ids => Set.unmodifiable(_ids);
  int get nombre => _ids.length;
  bool contient(int id) => _ids.contains(id);

  void basculer(int id) {
    if (!_ids.remove(id)) _ids.add(id);
    notifyListeners();
  }
}
```

Le modèle est du **Dart pur** : il ne dépend d'aucun widget, ce qui le rend facile à tester (module 5). L'ensemble `_ids` est privé ; l'extérieur le lit en lecture seule et le modifie uniquement par `basculer`.

Sans paquet supplémentaire, le widget `ListenableBuilder` reconstruit une partie de l'interface à chaque notification :

```dart
ListenableBuilder(
  listenable: favoris,
  builder: (context, child) => Badge(
    label: Text('${favoris.nombre}'),
    child: const Icon(Icons.favorite),
  ),
)
```

## Provider : partager le modèle dans l'arbre

Reste à rendre le modèle accessible partout. Le paquet **provider**, longtemps recommandé par la documentation de Flutter et très répandu, combine `InheritedWidget` et `ChangeNotifier`. Après `flutter pub add provider` :

```dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';

void main() {
  runApp(
    ChangeNotifierProvider(
      create: (context) => Favoris(),
      child: const CarnetApp(),
    ),
  );
}

class BoutonFavori extends StatelessWidget {
  const BoutonFavori({super.key, required this.recetteId});

  final int recetteId;

  @override
  Widget build(BuildContext context) {
    final estFavori = context.watch<Favoris>().contient(recetteId);
    return IconButton(
      onPressed: () => context.read<Favoris>().basculer(recetteId),
      icon: Icon(estFavori ? Icons.favorite : Icons.favorite_border),
      tooltip: estFavori ? 'Retirer des favoris' : 'Ajouter aux favoris',
    );
  }
}
```

| Écriture | Rôle | Où l'utiliser |
|---|---|---|
| `context.watch<T>()` | lit le modèle **et s'abonne** : le widget sera reconstruit à chaque `notifyListeners` | dans `build` |
| `context.read<T>()` | lit le modèle **sans s'abonner** | dans les fonctions de rappel (`onPressed`) |
| `Consumer<T>(builder: …)` | reconstruit seulement la partie de l'arbre qu'il enveloppe | pour limiter les reconstructions |

> Erreur classique : appeler `context.watch` dans un `onPressed`. Les actions utilisent `read` ; l'affichage utilise `watch`.

Le `BoutonFavori` de l'écran de détail et le cœur de la liste lisent maintenant **le même** modèle : marquer une recette en favori sur un écran met à jour l'autre automatiquement.

## Et Riverpod, Bloc… ?

Il existe de nombreuses solutions de gestion d'état. Parmi les plus connues :

- **Riverpod**, conçu par l'auteur de provider, qui déclare l'état en dehors de l'arbre des widgets et ajoute des vérifications à la compilation ;
- **Bloc**, qui structure l'état autour d'événements et de flux (`Stream`).

Elles ont chacune leurs adeptes, et leurs API évoluent d'une version majeure à l'autre : si vous en adoptez une, suivez la documentation de la version installée. Les **principes** restent ceux de cette leçon : un état séparé de l'interface, modifié par des méthodes explicites, et des widgets qui se reconstruisent quand il change. Commencez simplement : `setState`, puis la remontée d'état, puis `ChangeNotifier` avec provider lorsque plusieurs écrans partagent des données.

## À retenir

- État local : `setState`. État partagé : il faut le placer plus haut que ses utilisateurs.
- Remontée d'état : l'ancêtre commun détient l'état, les enfants reçoivent valeurs et callbacks.
- `InheritedWidget` rend une valeur accessible aux descendants (`X.of(context)`) et les reconstruit quand elle change.
- `ChangeNotifier` + `notifyListeners()` : un modèle Dart pur, testable, qui prévient ses auditeurs.
- Provider : `ChangeNotifierProvider` en haut de l'arbre, `context.watch` pour afficher, `context.read` pour agir.

## Exercices

### Exercice 1 — Un modèle de liste de courses

Écrivez un `ChangeNotifier` `ListeCourses` avec une liste privée de chaînes, un getter en lecture seule, et deux méthodes `ajouter(String article)` (qui ignore les textes vides) et `vider()`.

```solution-dart
import 'package:flutter/foundation.dart';

class ListeCourses extends ChangeNotifier {
  final List<String> _articles = [];

  List<String> get articles => List.unmodifiable(_articles);

  void ajouter(String article) {
    final texte = article.trim();
    if (texte.isEmpty) return;
    _articles.add(texte);
    notifyListeners();
  }

  void vider() {
    _articles.clear();
    notifyListeners();
  }
}
```

### Exercice 2 — watch ou read ?

Dans un écran, on affiche le nombre d'articles et un bouton « Vider la liste ». Complétez les deux `…`.

```dart
Text('${context.….<ListeCourses>().articles.length} articles'),
FilledButton(
  onPressed: () => context.….<ListeCourses>().vider(),
  child: const Text('Vider la liste'),
),
```

```solution-text
Text : context.watch<ListeCourses>() — l'affichage doit se mettre à jour à chaque changement.
onPressed : context.read<ListeCourses>() — on déclenche une action, sans s'abonner.
```

### Exercice 3 — Choisir l'outil

Pour chaque donnée, indiquez l'outil adapté : (a) l'onglet sélectionné d'un écran ; (b) l'utilisateur connecté, affiché sur tous les écrans ; (c) la valeur d'une case à cocher partagée entre un widget et son parent direct.

```solution-text
(a) État local : setState dans le StatefulWidget de l'écran.
(b) État partagé par toute l'application : un ChangeNotifier exposé avec provider (ou une solution équivalente).
(c) Remontée d'état : le parent détient la valeur et la passe à l'enfant avec un callback onChanged.
```
"""

QUIZ_M4 = [
    ("single", "Que doit renvoyer le validateur d'un TextFormField quand la valeur est correcte ?", None,
     ["true", "Une chaîne vide", "null", "La valeur saisie"], [2],
     "Un validateur renvoie null si tout va bien, et sinon le message d'erreur à afficher. Une chaîne vide serait considérée comme un message d'erreur."),
    ("single", "Où créer un TextEditingController utilisé par un champ ?", None,
     ["Dans la méthode build", "Comme champ du State, en le libérant dans dispose",
      "Dans main()", "Dans le constructeur du StatelessWidget parent"], [1],
     "Le contrôleur doit survivre aux reconstructions : on le déclare comme champ du State et on appelle dispose() dessus quand le widget disparaît. Créé dans build, il serait recréé à chaque reconstruction."),
    ("multiple", "Que se passe-t-il quand on appelle _cleFormulaire.currentState!.validate() ?", None,
     ["Tous les validateurs des champs du formulaire sont appelés", "Les messages d'erreur s'affichent sous les champs invalides",
      "Les onSaved sont appelés automatiquement", "La méthode renvoie true si tous les champs sont valides"], [0, 1, 3],
     "validate() exécute chaque validateur, affiche les erreurs et renvoie un booléen. Les onSaved ne sont appelés que par save(), qu'on lance ensuite."),
    ("single", "Que renvoie await Navigator.push<String>(...) si l'utilisateur revient en arrière sans choisir ?", None,
     ["Une chaîne vide", "Une exception", "La dernière valeur choisie", "null"], [3],
     "Quand l'écran est fermé sans valeur passée à pop (bouton retour, geste), le Future se termine avec null : il faut toujours prévoir ce cas."),
    ("single", "Quelle est la façon la plus sûre de passer une recette à l'écran de détail ?", None,
     ["Par le constructeur : DetailRecettePage(recette: recette)", "Par une variable globale",
      "Par arguments d'une route nommée, convertis avec as", "Par un fichier temporaire"], [0],
     "Le constructeur est typé et vérifié par le compilateur. arguments est un Object? dont la conversion n'est vérifiée qu'à l'exécution, et une variable globale crée des dépendances cachées."),
    ("true_false", "Après un await Navigator.push(...) dans un State, on peut appeler setState sans précaution.", None,
     ["Vrai", "Faux"], [1],
     "Pendant l'attente, l'écran a pu être retiré de l'arbre. On vérifie mounted (if (!mounted) return;) avant d'utiliser setState ou context."),
    ("single", "Qu'apporte principalement un paquet de routage comme go_router ?", None,
     ["Des animations de transition plus rapides", "Une navigation décrite par des chemins d'URL, avec prise en charge des liens profonds",
      "La suppression du besoin de Scaffold", "La sauvegarde automatique de l'état"], [1],
     "go_router décrit les écrans par des chemins (/recettes/:id) : c'est utile pour les liens profonds et pour Flutter web."),
    ("single", "Dans un ChangeNotifier, que fait notifyListeners() ?", None,
     ["Il prévient les widgets abonnés que l'état a changé, pour qu'ils se reconstruisent", "Il enregistre l'état sur le disque",
      "Il affiche une notification système", "Il annule les modifications"], [0],
     "notifyListeners() appelle tous les auditeurs : les widgets abonnés (via ListenableBuilder, context.watch ou Consumer) se reconstruisent."),
    ("multiple", "Avec provider, quelles utilisations sont correctes ?", None,
     ["context.watch<Favoris>() dans build pour afficher le nombre de favoris",
      "context.read<Favoris>().basculer(id) dans un onPressed",
      "context.watch<Favoris>() dans un onPressed",
      "Placer ChangeNotifierProvider au-dessus des écrans qui utilisent le modèle"], [0, 1, 3],
     "watch s'abonne et sert à l'affichage dans build ; read lit sans s'abonner et sert aux actions. Le provider doit se trouver au-dessus des widgets qui le lisent. Appeler watch dans un callback est une erreur."),
    ("single", "Que permet un InheritedWidget ?", None,
     ["Hériter du code d'un autre widget", "Sauvegarder l'état entre deux lancements",
      "Remplacer le Navigator", "Rendre une valeur accessible à tous ses descendants, qui se reconstruisent quand elle change"], [3],
     "Un InheritedWidget diffuse une valeur dans le sous-arbre ; les widgets qui la lisent avec dependOnInheritedWidgetOfExactType sont reconstruits quand updateShouldNotify renvoie true. Theme.of et MediaQuery reposent sur ce mécanisme."),
]

# ---------------------------------------------------------------------------
# Module 5 — Données, qualité et publication
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Le paquet http

Pour appeler une API web, le paquet officiel **http** (publié par l'équipe Dart) est le point de départ le plus simple. Ajoutez-le au projet :

```bash
flutter pub add http
```

Puis :

```dart
import 'package:http/http.dart' as http;

Future<String> chargerTexte() async {
  final reponse = await http.get(Uri.parse('https://api.exemple.fr/recettes'));
  if (reponse.statusCode != 200) {
    throw Exception('Erreur HTTP ${reponse.statusCode}');
  }
  return reponse.body;
}
```

- `as http` préfixe les fonctions du paquet : `http.get`, `http.post`… Le code reste lisible et sans conflit de noms.
- `Uri.parse` transforme le texte en adresse ; `Uri.https('api.exemple.fr', '/recettes', {'q': 'tarte'})` construit une adresse en encodant correctement les paramètres.
- `statusCode` donne le code HTTP (200 = succès, 404 = introuvable, 500 = erreur du serveur) et `body` le contenu texte de la réponse.

> L'adresse `api.exemple.fr` de cette formation est **fictive** : remplacez-la par une vraie API (ou utilisez la source simulée du mini-projet). Sur Android, une application publiée doit déclarer la permission Internet dans `android/app/src/main/AndroidManifest.xml` : `<uses-permission android:name="android.permission.INTERNET" />`. Les versions de débogage l'ont généralement déjà, ce qui fait que l'oubli n'apparaît qu'en production.

## Du JSON aux objets Dart

Les API échangent le plus souvent du **JSON**. La bibliothèque `dart:convert` fournit `jsonDecode` (texte → objets Dart) et `jsonEncode` (objets Dart → texte). Un objet JSON devient une `Map<String, dynamic>`, un tableau une `List<dynamic>`.

Manipuler des Maps dans toute l'application serait fragile (module 1). On écrit donc une **classe modèle** avec deux conversions :

```dart
class Recette {
  const Recette({
    required this.id,
    required this.titre,
    required this.minutes,
    this.ingredients = const [],
  });

  final int id;
  final String titre;
  final int minutes;
  final List<String> ingredients;

  factory Recette.fromJson(Map<String, dynamic> json) {
    return Recette(
      id: json['id'] as int,
      titre: json['titre'] as String,
      minutes: json['minutes'] as int,
      ingredients: (json['ingredients'] as List<dynamic>? ?? [])
          .map((e) => e as String)
          .toList(),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'titre': titre,
        'minutes': minutes,
        'ingredients': ingredients,
      };
}
```

- `fromJson` est un constructeur **factory** (module 2) : il lit chaque clé et la **convertit** avec `as` dans le type attendu. Si le serveur envoie une donnée inattendue, l'erreur survient ici, à un seul endroit, avec un message clair.
- `json['ingredients'] as List<dynamic>? ?? []` tolère une clé absente.
- `toJson` fait le chemin inverse, pour envoyer ou stocker l'objet.

Ensuite, un **service** isole tout le code réseau :

```dart
import 'dart:convert';
import 'package:http/http.dart' as http;

class RecetteApi {
  RecetteApi({http.Client? client}) : _client = client ?? http.Client();

  final http.Client _client;
  static const _base = 'api.exemple.fr';

  Future<List<Recette>> chargerRecettes() async {
    final reponse = await _client
        .get(Uri.https(_base, '/recettes'))
        .timeout(const Duration(seconds: 10));
    if (reponse.statusCode != 200) {
      throw Exception('Le serveur a répondu ${reponse.statusCode}');
    }
    final donnees = jsonDecode(utf8.decode(reponse.bodyBytes)) as List<dynamic>;
    return donnees
        .map((e) => Recette.fromJson(e as Map<String, dynamic>))
        .toList();
  }

  Future<Recette> creer(Recette recette) async {
    final reponse = await _client.post(
      Uri.https(_base, '/recettes'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode(recette.toJson()),
    );
    if (reponse.statusCode != 201) {
      throw Exception('Création impossible (${reponse.statusCode})');
    }
    return Recette.fromJson(jsonDecode(utf8.decode(reponse.bodyBytes)) as Map<String, dynamic>);
  }
}
```

- Le `http.Client` est **injecté** par le constructeur : en test, on pourra le remplacer par un faux client (leçon suivante).
- `.timeout(...)` évite d'attendre indéfiniment un serveur qui ne répond pas.
- `utf8.decode(reponse.bodyBytes)` décode explicitement en UTF-8 : si le serveur n'indique pas l'encodage, `reponse.body` pourrait mal afficher les accents.
- Pour une API qui demande une clé, **ne l'écrivez jamais dans le code de l'application** : une application publiée peut être décompilée. Les appels sensibles passent par votre propre serveur.

> Pour de gros modèles, des paquets comme `json_serializable` génèrent `fromJson` et `toJson` automatiquement. Écrire ces méthodes à la main d'abord vous aide à comprendre ce qu'ils produisent.

## Trois états : chargement, erreur, données

Un écran qui charge des données passe par trois états, qu'il faut **tous** afficher : un indicateur de chargement, un message d'erreur avec un moyen de réessayer, puis les données. `FutureBuilder` construit l'interface selon l'état d'un `Future` :

```dart
class ListeRecettesPage extends StatefulWidget {
  const ListeRecettesPage({super.key, required this.api});

  final RecetteApi api;

  @override
  State<ListeRecettesPage> createState() => _ListeRecettesPageState();
}

class _ListeRecettesPageState extends State<ListeRecettesPage> {
  late Future<List<Recette>> _recettes;

  @override
  void initState() {
    super.initState();
    _recettes = widget.api.chargerRecettes();
  }

  void _reessayer() {
    setState(() => _recettes = widget.api.chargerRecettes());
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Recette>>(
      future: _recettes,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return Center(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Text('Impossible de charger les recettes.'),
                const SizedBox(height: 8),
                FilledButton(onPressed: _reessayer, child: const Text('Réessayer')),
              ],
            ),
          );
        }
        final recettes = snapshot.data ?? [];
        if (recettes.isEmpty) {
          return const Center(child: Text('Aucune recette.'));
        }
        return ListView.builder(
          itemCount: recettes.length,
          itemBuilder: (context, i) => ListTile(
            title: Text(recettes[i].titre),
            subtitle: Text('${recettes[i].minutes} min'),
          ),
        );
      },
    );
  }
}
```

> Piège important : ne créez **jamais** le `Future` directement dans `build` (`future: widget.api.chargerRecettes()`). `build` est appelé souvent ; chaque appel relancerait la requête. Créez le `Future` dans `initState` et rangez-le dans un champ, comme ci-dessus.

`snapshot` (un `AsyncSnapshot`) expose `connectionState`, `hasError`, `error`, `hasData` et `data`. Pour un `Stream`, `StreamBuilder` fonctionne de la même manière.

## Enregistrer de petites données : shared_preferences

Pour retenir des réglages ou une petite liste (les identifiants des favoris, le thème choisi), le paquet **shared_preferences** stocke des paires clé-valeur simples sur l'appareil (il s'appuie sur les mécanismes natifs de chaque plateforme).

```dart
import 'package:shared_preferences/shared_preferences.dart';

class FavorisStockage {
  static const _cle = 'favoris';

  Future<Set<int>> lire() async {
    final prefs = await SharedPreferences.getInstance();
    final textes = prefs.getStringList(_cle) ?? [];
    return textes.map(int.parse).toSet();
  }

  Future<void> ecrire(Set<int> ids) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setStringList(_cle, ids.map((id) => id.toString()).toList());
  }
}
```

- Types acceptés : `bool`, `int`, `double`, `String` et `List<String>` (`setBool`, `getInt`, etc.).
- La lecture d'une clé absente renvoie `null` : prévoyez une valeur par défaut.
- Ce stockage **n'est pas chiffré** : n'y mettez ni mot de passe ni jeton d'accès.
- Les versions récentes du paquet proposent aussi d'autres API (`SharedPreferencesAsync`, `SharedPreferencesWithCache`) ; l'API `SharedPreferences.getInstance()` présentée ici reste la plus répandue dans les exemples. Consultez la documentation de la version installée.

## Aperçu : une base de données locale

Dès que les données deviennent nombreuses ou structurées (des centaines de recettes consultables hors connexion, avec recherche), un stockage clé-valeur ne suffit plus. On utilise alors une **base locale**, le plus souvent **SQLite**, via des paquets comme **sqflite** (requêtes SQL directes) ou **drift** (requêtes typées générées à partir de votre code). Le principe reste celui de cette leçon : un service dédié, qui convertit des lignes de table en objets avec `fromJson`/`toJson` ou des méthodes équivalentes, et que l'interface appelle de façon asynchrone.

## À retenir

- `http.get(Uri…)` renvoie une réponse avec `statusCode` et `body` ; isolez les appels dans un service et injectez le `http.Client`.
- `jsonDecode` / `jsonEncode` ; une classe modèle avec `factory fromJson` et `toJson` centralise les conversions.
- Gérez les trois états : chargement, erreur (avec « Réessayer ») et données (y compris la liste vide).
- Créez le `Future` dans `initState`, jamais dans `build`.
- `shared_preferences` pour de petites valeurs non sensibles ; SQLite (sqflite, drift) pour des données structurées.

## Exercices

### Exercice 1 — Un modèle Auteur

Écrivez une classe `Auteur` avec `id` (int), `nom` (String) et `email` (String?, facultatif), et ses méthodes `fromJson` et `toJson`.

```solution-dart
class Auteur {
  const Auteur({required this.id, required this.nom, this.email});

  final int id;
  final String nom;
  final String? email;

  factory Auteur.fromJson(Map<String, dynamic> json) => Auteur(
        id: json['id'] as int,
        nom: json['nom'] as String,
        email: json['email'] as String?,
      );

  Map<String, dynamic> toJson() => {'id': id, 'nom': nom, 'email': email};
}
```

### Exercice 2 — Trouver le problème

Pourquoi cet écran lance-t-il une requête réseau à chaque fois que l'utilisateur ouvre le clavier ou tourne son téléphone ?

```dart
@override
Widget build(BuildContext context) {
  return FutureBuilder<List<Recette>>(
    future: api.chargerRecettes(),
    builder: (context, snapshot) => /* ... */ const SizedBox(),
  );
}
```

```solution-text
Le Future est créé dans build. Ouvrir le clavier ou tourner l'écran change la taille disponible,
ce qui reconstruit l'écran : build est rappelé et une nouvelle requête part à chaque fois.
Correction : transformer l'écran en StatefulWidget, créer le Future une seule fois dans initState
(late Future<List<Recette>> _recettes;) et passer future: _recettes au FutureBuilder.
```

### Exercice 3 — Mémoriser le thème

Écrivez deux fonctions `Future<void> enregistrerModeSombre(bool actif)` et `Future<bool> lireModeSombre()` avec shared_preferences (valeur par défaut : `false`).

```solution-dart
import 'package:shared_preferences/shared_preferences.dart';

Future<void> enregistrerModeSombre(bool actif) async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.setBool('mode_sombre', actif);
}

Future<bool> lireModeSombre() async {
  final prefs = await SharedPreferences.getInstance();
  return prefs.getBool('mode_sombre') ?? false;
}
```
"""

M5_L2 = r"""
## L'accessibilité, dès le départ

Une application **accessible** est utilisable par tous : personnes non voyantes ou malvoyantes, personnes qui agrandissent le texte, qui ont des difficultés motrices, ou simplement qui utilisent leur téléphone en plein soleil. C'est aussi une exigence légale dans de nombreux contextes, et un critère de qualité pour les stores.

Les deux systèmes mobiles intègrent un **lecteur d'écran** : **TalkBack** sur Android, **VoiceOver** sur iOS. Ils lisent à voix haute les éléments de l'écran, à partir des informations **sémantiques** que fournit l'application. Flutter construit ces informations automatiquement pour la plupart des widgets (`Text`, boutons, champs avec `labelText`) ; votre travail consiste à combler les manques.

| Bonne pratique | En Flutter |
|---|---|
| Donner un nom aux boutons icônes | `IconButton(tooltip: 'Ajouter aux favoris', …)` |
| Décrire les images utiles, ignorer les décoratives | `Image.network(url, semanticLabel: 'Crêpes au sucre')`, `ExcludeSemantics` |
| Regrouper ce qui se lit ensemble | `MergeSemantics` autour d'une ligne « icône + texte » |
| Décrire un widget personnalisé | `Semantics(label: …, button: true, child: …)` |
| Respecter la taille de texte choisie | pas de hauteur fixe autour du texte ; tester avec la police agrandie |
| Zones tactiles suffisantes | au moins 48 × 48 pixels logiques (repère Android) ou 44 × 44 points (repère iOS) |
| Contraste suffisant | au moins 4,5 : 1 pour le texte courant (recommandation WCAG) ; les rôles `onX` du `ColorScheme` aident |
| Ne pas transmettre une information par la couleur seule | un favori = cœur plein **et** libellé, pas seulement du rouge |

```dart
Semantics(
  label: 'Note : 4 étoiles sur 5',
  child: ExcludeSemantics(
    child: Row(
      children: [
        for (var i = 0; i < 5; i++)
          Icon(i < 4 ? Icons.star : Icons.star_border, size: 20),
      ],
    ),
  ),
)
```

Sans ce `Semantics`, le lecteur d'écran annoncerait cinq icônes sans signification ; avec, il lit une phrase claire. Le meilleur test reste d'**activer TalkBack ou VoiceOver** et de parcourir votre application les yeux fermés.

## Pourquoi tester ?

Chaque modification risque de casser quelque chose qui marchait. Les **tests automatisés** vérifient le comportement en quelques secondes, à chaque changement. Flutter distingue trois niveaux :

| Type | Ce qu'il vérifie | Vitesse |
|---|---|---|
| **Test unitaire** | une fonction ou une classe Dart (modèle, validateur, `ChangeNotifier`) | très rapide |
| **Test de widget** | un widget, dans un environnement simulé, sans appareil | rapide |
| **Test d'intégration** | l'application complète sur un appareil ou un émulateur | lent |

Les tests se placent dans le dossier `test/`, dans des fichiers dont le nom se termine par `_test.dart`, et se lancent avec :

```bash
flutter test
```

Le paquet `flutter_test` (déjà présent dans `dev_dependencies`) fournit tout le nécessaire.

## Tests unitaires

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:carnet_recettes/modeles/recette.dart';
import 'package:carnet_recettes/modeles/favoris.dart';

void main() {
  group('Recette', () {
    test('fromJson lit tous les champs', () {
      final r = Recette.fromJson({
        'id': 1,
        'titre': 'Crêpes',
        'minutes': 30,
        'ingredients': ['farine', 'lait'],
      });
      expect(r.titre, 'Crêpes');
      expect(r.ingredients, hasLength(2));
    });

    test('toJson puis fromJson redonne la même recette', () {
      const r = Recette(id: 2, titre: 'Gratin', minutes: 50);
      final copie = Recette.fromJson(r.toJson());
      expect(copie.titre, r.titre);
      expect(copie.minutes, r.minutes);
    });
  });

  test('basculer ajoute puis retire un favori et prévient les auditeurs', () {
    final favoris = Favoris();
    var notifications = 0;
    favoris.addListener(() => notifications++);

    favoris.basculer(3);
    expect(favoris.contient(3), isTrue);
    favoris.basculer(3);
    expect(favoris.contient(3), isFalse);
    expect(notifications, 2);
  });
}
```

- `test(description, fonction)` déclare un test ; `group` en regroupe plusieurs.
- `expect(valeurObtenue, attendu)` compare ; les **matchers** (`isTrue`, `hasLength(2)`, `contains(…)`, `throwsA(…)`) expriment des attentes plus riches.
- L'import `package:carnet_recettes/…` utilise le nom du projet déclaré dans `pubspec.yaml`.

Pour tester un service réseau **sans réseau**, le paquet http fournit un faux client, `MockClient`, que l'on injecte grâce au constructeur de `RecetteApi` (leçon précédente) :

```dart
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';

test('chargerRecettes convertit la réponse JSON', () async {
  final client = MockClient((requete) async {
    return http.Response('[{"id": 1, "titre": "Soupe", "minutes": 20}]', 200);
  });
  final api = RecetteApi(client: client);
  final recettes = await api.chargerRecettes();
  expect(recettes.single.titre, 'Soupe');
});
```

## Tests de widgets

Un test de widget construit un widget dans un environnement simulé, interagit avec lui et vérifie l'affichage :

```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:carnet_recettes/widgets/compteur.dart';

void main() {
  testWidgets('le bouton + augmente le nombre de portions', (tester) async {
    await tester.pumpWidget(
      const MaterialApp(home: Scaffold(body: Compteur(depart: 2))),
    );

    expect(find.text('Portions : 2'), findsOneWidget);

    await tester.tap(find.byIcon(Icons.add));
    await tester.pump();

    expect(find.text('Portions : 3'), findsOneWidget);
    expect(find.text('Portions : 2'), findsNothing);
  });
}
```

| Outil | Rôle |
|---|---|
| `tester.pumpWidget(w)` | construit et affiche le widget `w` |
| `find.text`, `find.byIcon`, `find.byType`, `find.byKey`, `find.byTooltip` | trouvent des widgets |
| `tester.tap`, `tester.enterText` | simulent un appui, une saisie |
| `tester.pump()` | reconstruit l'écran une fois (après un `setState`) |
| `tester.pumpAndSettle()` | reconstruit jusqu'à la fin des animations |
| `findsOneWidget`, `findsNothing`, `findsNWidgets(n)` | vérifient le nombre de widgets trouvés |

Le widget est enveloppé dans un `MaterialApp` : il a besoin d'un thème et d'une direction de texte, que `MaterialApp` fournit. Les tests de widgets peuvent aussi vérifier certaines règles d'accessibilité, par exemple `await expectLater(tester, meetsGuideline(androidTapTargetGuideline));` pour la taille des zones tactiles.

## Construire et publier

Avant de publier, l'application est compilée en **mode release** (optimisé, sans outils de débogage) :

```bash
flutter build appbundle   # Android : fichier .aab pour Google Play
flutter build apk         # Android : fichier .apk, pour une installation directe
flutter build ipa         # iOS : archive pour l'App Store (sur un Mac avec Xcode)
```

**Points communs aux deux stores**

- un **compte développeur** est nécessaire (Google Play Console, Apple Developer Program) ; des frais d'inscription s'appliquent, consultez les conditions actuelles sur les sites officiels ;
- un **identifiant unique** d'application, choisi une fois pour toutes (par exemple `fr.exemple.carnet`) : `applicationId` côté Android, *bundle identifier* côté iOS. L'option `--org fr.exemple` de `flutter create` le prépare ;
- le **numéro de version** de `pubspec.yaml` (`1.0.0+1`) : le numéro de build après le `+` doit augmenter à chaque envoi ;
- une **icône**, des captures d'écran, une description et des informations sur la confidentialité des données.

**Android**

- l'application est **signée** avec une clé personnelle (un fichier *keystore*), configurée dans le projet `android/` ; ce fichier et ses mots de passe ne doivent jamais être commités dans Git, et il faut les sauvegarder : sans eux, vous ne pourriez plus publier de mise à jour (sauf si la signature est gérée par Google Play) ;
- Google Play demande le format **App Bundle** (`.aab`) pour les nouvelles applications ;
- les pistes de test (interne, fermée, ouverte) permettent de faire essayer l'application avant la mise en production.

**iOS**

- la compilation pour iOS nécessite un **Mac avec Xcode** ;
- la signature repose sur des certificats et des profils de provisionnement gérés dans Xcode ;
- l'application est envoyée sur **App Store Connect**, peut être testée avec **TestFlight**, puis passe une **revue** d'Apple avant publication.

Les procédures et les écrans des consoles évoluent régulièrement : suivez les guides « Build and release » de la documentation Flutter au moment de publier.

## À retenir

- Accessibilité : `tooltip`, `semanticLabel`, `Semantics`, zones tactiles suffisantes, contraste, texte agrandissable ; testez avec TalkBack et VoiceOver.
- Tests unitaires (`test`, `expect`, matchers) pour les modèles, validateurs et `ChangeNotifier` ; `MockClient` pour le réseau.
- Tests de widgets : `testWidgets`, `pumpWidget`, `find`, `tap`, `pump`.
- `flutter build appbundle` (Android) et `flutter build ipa` (iOS, sur Mac) produisent les versions à publier.
- Identifiant unique, numéro de build croissant, signature à protéger et à sauvegarder.

## Exercices

### Exercice 1 — Tester un validateur

Écrivez trois tests pour le validateur `validerPortions` du module 4 : texte non numérique, valeur hors limites, valeur correcte.

```solution-dart
import 'package:flutter_test/flutter_test.dart';
import 'package:carnet_recettes/validateurs.dart';

void main() {
  test('refuse un texte non numérique', () {
    expect(validerPortions('beaucoup'), isNotNull);
  });
  test('refuse une valeur hors limites', () {
    expect(validerPortions('0'), isNotNull);
    expect(validerPortions('21'), isNotNull);
  });
  test('accepte une valeur correcte', () {
    expect(validerPortions('4'), isNull);
  });
}
```

### Exercice 2 — Test de widget d'un favori

Écrivez un test de widget pour le `BoutonFavori` du module 3 (exercice de la leçon 1) : au départ, l'icône `Icons.favorite_border` est affichée ; après un appui, c'est `Icons.favorite`.

```solution-dart
testWidgets("le bouton favori change d'icône", (tester) async {
  await tester.pumpWidget(
    const MaterialApp(home: Scaffold(body: BoutonFavori())),
  );
  expect(find.byIcon(Icons.favorite_border), findsOneWidget);

  await tester.tap(find.byType(BoutonFavori));
  await tester.pump();

  expect(find.byIcon(Icons.favorite), findsOneWidget);
  expect(find.byIcon(Icons.favorite_border), findsNothing);
});
```

### Exercice 3 — Revue d'accessibilité

Relevez trois problèmes d'accessibilité dans ce code et proposez une correction.

```dart
GestureDetector(
  onTap: supprimer,
  child: const Icon(Icons.delete, size: 16, color: Colors.red),
)
```

```solution-text
1. Aucun nom : le lecteur d'écran ne peut pas annoncer « Supprimer ».
2. Zone tactile trop petite (16 pixels) : difficile à toucher.
3. Information portée par la couleur seule (rouge), et GestureDetector n'est pas annoncé comme un bouton.
Correction : IconButton(onPressed: supprimer, tooltip: 'Supprimer la recette', icon: const Icon(Icons.delete)),
qui fournit un libellé, le rôle de bouton et une zone tactile de 48 × 48 pixels logiques par défaut.
```
"""

M5_L3 = r"""
## Le projet

Vous allez assembler toute la formation dans une application complète : un **carnet de recettes**.

- un écran **liste** avec deux onglets, « Recettes » et « Favoris » ;
- un écran **détail** pour chaque recette ;
- un **formulaire** validé pour ajouter une recette ;
- un chargement depuis une **API fictive**, avec états chargement / erreur / données ;
- des **favoris enregistrés localement**, retrouvés au prochain lancement ;
- un **test** du modèle d'état.

Organisation des fichiers dans `lib/` :

| Fichier | Contenu | Notions |
|---|---|---|
| `modeles/recette.dart` | classe `Recette` avec `fromJson`/`toJson` | M2, M5 |
| `donnees/source_recettes.dart` | source réseau et source fictive | M2, M5 |
| `donnees/favoris_stockage.dart` | favoris dans shared_preferences | M5 |
| `etat/carnet.dart` | modèle `ChangeNotifier` | M4 |
| `main.dart` | application, thème et écrans | M3, M4 |

`recette.dart` reprend **exactement** la classe `Recette` de la leçon « Réseau, JSON et stockage local » (champs `id`, `titre`, `minutes`, `ingredients`), et `favoris_stockage.dart` la classe `FavorisStockage` de la même leçon.

## Étape 1 — Le projet et ses dépendances

```bash
flutter create --org fr.exemple carnet_recettes
cd carnet_recettes
flutter pub add http provider shared_preferences
```

La section `dependencies` de `pubspec.yaml` ressemble alors à ceci (les numéros exacts dépendent du jour de l'installation : ceux-ci sont indicatifs) :

```yaml
name: carnet_recettes
description: "Carnet de recettes — mini-projet SMK Academy."
publish_to: "none"
version: 1.0.0+1

environment:
  sdk: ^3.0.0

dependencies:
  flutter:
    sdk: flutter
  http: ^1.2.0
  provider: ^6.1.0
  shared_preferences: ^2.2.0

dev_dependencies:
  flutter_test:
    sdk: flutter

flutter:
  uses-material-design: true
```

## Étape 2 — Les sources de données

Une classe abstraite décrit **ce que** l'on attend d'une source ; deux implémentations disent **comment**. L'interface ne connaîtra que l'abstraction : passer de la source fictive à la vraie API ne changera qu'une ligne.

```dart
// lib/donnees/source_recettes.dart
import 'dart:convert';
import 'package:http/http.dart' as http;
import '../modeles/recette.dart';

abstract class SourceRecettes {
  Future<List<Recette>> chargerRecettes();
}

List<Recette> _convertir(String json) => (jsonDecode(json) as List<dynamic>)
    .map((e) => Recette.fromJson(e as Map<String, dynamic>))
    .toList();

/// Vraie API REST (adresse fictive : à remplacer par la vôtre).
class RecetteApi implements SourceRecettes {
  RecetteApi({http.Client? client}) : _client = client ?? http.Client();
  final http.Client _client;

  @override
  Future<List<Recette>> chargerRecettes() async {
    final reponse = await _client
        .get(Uri.https('api.exemple.fr', '/recettes'))
        .timeout(const Duration(seconds: 10));
    if (reponse.statusCode != 200) {
      throw Exception('Erreur HTTP ${reponse.statusCode}');
    }
    return _convertir(utf8.decode(reponse.bodyBytes));
  }
}

/// API simulée : la même réponse JSON, servie après un délai réseau.
class SourceFictive implements SourceRecettes {
  static const _reponse = '['
      '{"id": 1, "titre": "Crêpes", "minutes": 30, "ingredients": ["farine", "oeufs", "lait"]},'
      '{"id": 2, "titre": "Omelette aux herbes", "minutes": 10, "ingredients": ["oeufs", "ciboulette"]},'
      '{"id": 3, "titre": "Ratatouille", "minutes": 60, "ingredients": ["courgette", "aubergine", "tomate"]}'
      ']';

  @override
  Future<List<Recette>> chargerRecettes() async {
    await Future.delayed(const Duration(milliseconds: 800));
    return _convertir(_reponse);
  }
}
```

Les chaînes Dart placées côte à côte sont **concaténées** automatiquement : `_reponse` forme un seul texte JSON.

## Étape 3 — Le modèle d'état

```dart
// lib/etat/carnet.dart
import 'package:flutter/foundation.dart';
import '../donnees/favoris_stockage.dart';
import '../donnees/source_recettes.dart';
import '../modeles/recette.dart';

class Carnet extends ChangeNotifier {
  Carnet(this._source, this._stockage);

  final SourceRecettes _source;
  final FavorisStockage _stockage;

  List<Recette> _recettes = [];
  Set<int> _favoris = {};
  bool _chargement = false;
  String? _erreur;

  List<Recette> get recettes => List.unmodifiable(_recettes);
  List<Recette> get favorites =>
      _recettes.where((r) => _favoris.contains(r.id)).toList();
  bool get chargement => _chargement;
  String? get erreur => _erreur;
  bool estFavori(int id) => _favoris.contains(id);
  int get prochainId => _recettes.fold<int>(0, (m, r) => r.id > m ? r.id : m) + 1;

  Future<void> charger() async {
    _chargement = true;
    _erreur = null;
    notifyListeners();
    try {
      _favoris = await _stockage.lire();
      _recettes = await _source.chargerRecettes();
    } catch (e) {
      debugPrint('Chargement impossible : $e');
      _erreur = 'Impossible de charger les recettes. Vérifiez votre connexion.';
    } finally {
      _chargement = false;
      notifyListeners();
    }
  }

  Future<void> basculerFavori(int id) async {
    if (!_favoris.remove(id)) _favoris.add(id);
    notifyListeners();               // l'interface réagit tout de suite
    await _stockage.ecrire(_favoris); // puis on enregistre
  }

  void ajouter(Recette recette) {
    _recettes = [..._recettes, recette];
    notifyListeners();
  }
}
```

## Étape 4 — L'application et la liste

```dart
// lib/main.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'donnees/favoris_stockage.dart';
import 'donnees/source_recettes.dart';
import 'etat/carnet.dart';
import 'modeles/recette.dart';

void main() {
  runApp(
    ChangeNotifierProvider(
      create: (context) => Carnet(SourceFictive(), FavorisStockage())..charger(),
      child: const CarnetApp(),
    ),
  );
}

class CarnetApp extends StatelessWidget {
  const CarnetApp({super.key});

  @override
  Widget build(BuildContext context) {
    ThemeData theme(Brightness b) => ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepOrange, brightness: b));
    return MaterialApp(
      title: 'Carnet de recettes',
      theme: theme(Brightness.light),
      darkTheme: theme(Brightness.dark),
      home: const AccueilPage(),
    );
  }
}

class AccueilPage extends StatefulWidget {
  const AccueilPage({super.key});

  @override
  State<AccueilPage> createState() => _AccueilPageState();
}

class _AccueilPageState extends State<AccueilPage> {
  int _onglet = 0;

  Future<void> _ajouter() async {
    final carnet = context.read<Carnet>();
    final nouvelle = await Navigator.push<Recette>(
      context,
      MaterialPageRoute(builder: (context) => FormulairePage(id: carnet.prochainId)),
    );
    if (nouvelle == null || !mounted) return;
    carnet.ajouter(nouvelle);
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text('« ${nouvelle.titre} » ajoutée')),
    );
  }

  @override
  Widget build(BuildContext context) {
    final carnet = context.watch<Carnet>();
    final Widget corps;
    if (carnet.chargement) {
      corps = const Center(child: CircularProgressIndicator());
    } else if (carnet.erreur != null) {
      corps = Center(
        child: Column(mainAxisSize: MainAxisSize.min, children: [
          Text(carnet.erreur!, textAlign: TextAlign.center),
          const SizedBox(height: 8),
          FilledButton(onPressed: carnet.charger, child: const Text('Réessayer')),
        ]),
      );
    } else {
      corps = ListeRecettes(recettes: _onglet == 0 ? carnet.recettes : carnet.favorites);
    }
    return Scaffold(
      appBar: AppBar(title: Text(_onglet == 0 ? 'Recettes' : 'Favoris')),
      body: corps,
      floatingActionButton: FloatingActionButton(
        onPressed: _ajouter,
        tooltip: 'Ajouter une recette',
        child: const Icon(Icons.add),
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _onglet,
        onDestinationSelected: (i) => setState(() => _onglet = i),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.menu_book), label: 'Recettes'),
          NavigationDestination(
              icon: Icon(Icons.favorite_border), selectedIcon: Icon(Icons.favorite), label: 'Favoris'),
        ],
      ),
    );
  }
}

class ListeRecettes extends StatelessWidget {
  const ListeRecettes({super.key, required this.recettes});
  final List<Recette> recettes;

  @override
  Widget build(BuildContext context) {
    if (recettes.isEmpty) return const Center(child: Text('Aucune recette ici pour le moment.'));
    final carnet = context.watch<Carnet>();
    return ListView.builder(
      itemCount: recettes.length,
      itemBuilder: (context, i) {
        final r = recettes[i];
        final favori = carnet.estFavori(r.id);
        return ListTile(
          title: Text(r.titre),
          subtitle: Text('${r.minutes} min · ${r.ingredients.length} ingrédient(s)'),
          trailing: IconButton(
            onPressed: () => carnet.basculerFavori(r.id),
            icon: Icon(favori ? Icons.favorite : Icons.favorite_border),
            tooltip: favori ? 'Retirer des favoris' : 'Ajouter aux favoris',
          ),
          onTap: () => Navigator.push(
            context,
            MaterialPageRoute(builder: (context) => DetailPage(recette: r)),
          ),
        );
      },
    );
  }
}
```

`carnet.basculerFavori` est appelé sur l'objet obtenu par `watch` : c'est permis, car on n'appelle pas `watch` dans le callback, on utilise seulement l'objet déjà lu.

## Étape 5 — Le détail et le formulaire

À la suite, dans `main.dart` (ou dans des fichiers `ecrans/…` si vous préférez) :

```dart
class DetailPage extends StatelessWidget {
  const DetailPage({super.key, required this.recette});
  final Recette recette;

  @override
  Widget build(BuildContext context) {
    final favori = context.watch<Carnet>().estFavori(recette.id);
    return Scaffold(
      appBar: AppBar(title: Text(recette.titre), actions: [
        IconButton(
          onPressed: () => context.read<Carnet>().basculerFavori(recette.id),
          icon: Icon(favori ? Icons.favorite : Icons.favorite_border),
          tooltip: favori ? 'Retirer des favoris' : 'Ajouter aux favoris',
        ),
      ]),
      body: ListView(padding: const EdgeInsets.all(16), children: [
        Text('Préparation : ${recette.minutes} min',
            style: Theme.of(context).textTheme.titleMedium),
        const SizedBox(height: 16),
        Text('Ingrédients', style: Theme.of(context).textTheme.titleLarge),
        for (final ing in recette.ingredients)
          ListTile(leading: const Icon(Icons.check), title: Text(ing)),
      ]),
    );
  }
}

class FormulairePage extends StatefulWidget {
  const FormulairePage({super.key, required this.id});
  final int id;

  @override
  State<FormulairePage> createState() => _FormulairePageState();
}

class _FormulairePageState extends State<FormulairePage> {
  final _cle = GlobalKey<FormState>();
  String _titre = '';
  int _minutes = 0;
  List<String> _ingredients = [];

  void _valider() {
    if (!_cle.currentState!.validate()) return;
    _cle.currentState!.save();
    Navigator.pop(
      context,
      Recette(id: widget.id, titre: _titre, minutes: _minutes, ingredients: _ingredients),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Nouvelle recette')),
      body: Form(
        key: _cle,
        autovalidateMode: AutovalidateMode.onUserInteraction,
        child: ListView(padding: const EdgeInsets.all(16), children: [
          TextFormField(
            decoration: const InputDecoration(labelText: 'Titre'),
            validator: (v) => (v == null || v.trim().length < 3)
                ? "Saisissez un titre d'au moins 3 caractères."
                : null,
            onSaved: (v) => _titre = v!.trim(),
          ),
          TextFormField(
            decoration: const InputDecoration(labelText: 'Durée', suffixText: 'min'),
            keyboardType: TextInputType.number,
            validator: (v) => (int.tryParse(v ?? '') ?? 0) > 0
                ? null
                : 'Saisissez un nombre de minutes positif.',
            onSaved: (v) => _minutes = int.parse(v!),
          ),
          TextFormField(
            decoration: const InputDecoration(
                labelText: 'Ingrédients', helperText: 'Un ingrédient par ligne'),
            maxLines: 5,
            onSaved: (v) => _ingredients = (v ?? '')
                .split('\n')
                .map((l) => l.trim())
                .where((l) => l.isNotEmpty)
                .toList(),
          ),
          const SizedBox(height: 24),
          FilledButton(onPressed: _valider, child: const Text('Enregistrer')),
        ]),
      ),
    );
  }
}
```

Le message du titre contient une apostrophe : il est écrit entre guillemets doubles pour ne pas fermer la chaîne. `split('\n')` découpe la saisie des ingrédients ligne par ligne.

## Étape 6 — Un test du modèle

```dart
// test/carnet_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:carnet_recettes/donnees/favoris_stockage.dart';
import 'package:carnet_recettes/donnees/source_recettes.dart';
import 'package:carnet_recettes/etat/carnet.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  setUp(() => SharedPreferences.setMockInitialValues({}));

  test('charge les recettes et enregistre un favori', () async {
    final carnet = Carnet(SourceFictive(), FavorisStockage());
    await carnet.charger();
    expect(carnet.recettes, hasLength(3));
    expect(carnet.erreur, isNull);

    await carnet.basculerFavori(2);
    expect(carnet.favorites.single.titre, 'Omelette aux herbes');
    expect(await FavorisStockage().lire(), {2});
  });
}
```

`SharedPreferences.setMockInitialValues` remplace le stockage de l'appareil par un stockage en mémoire, réservé aux tests. Lancez `flutter test`, puis `flutter run` : marquez un favori, quittez complètement l'application, relancez-la… le cœur est toujours plein.

## Pour aller plus loin

- Remplacez `SourceFictive()` par `RecetteApi()` dans `main` quand vous disposez d'une vraie API, et envoyez aussi les nouvelles recettes au serveur (`creer`, leçon 1 de ce module).
- Ajoutez un champ de recherche dans l'`AppBar` qui filtre la liste par titre.
- Sur tablette, affichez la liste et le détail côte à côte grâce à `LayoutBuilder`.
- Vérifiez l'application avec TalkBack ou VoiceOver, et avec la plus grande taille de police.
- Écrivez un test de widget qui ajoute une recette via le formulaire.

## À retenir

- Une architecture simple en couches : **modèle** (`Recette`), **données** (sources, stockage), **état** (`Carnet`), **interface** (écrans).
- L'interface dépend d'une abstraction (`SourceRecettes`) : la source fictive et la vraie API sont interchangeables, ce qui facilite aussi les tests.
- Le `ChangeNotifier` expose des getters en lecture seule et des méthodes explicites ; provider le partage entre les écrans.
- Chaque écran gère les états chargement, erreur, vide et données.
- Les favoris sont enregistrés à chaque changement et relus au démarrage.
"""

QUIZ_M5 = [
    ("single", "Que renvoie jsonDecode appliqué au texte '{\"titre\": \"Crêpes\", \"minutes\": 30}' ?", None,
     ["Une Recette", "Une List<dynamic>", "Une Map<String, dynamic>", "Un String"], [2],
     "Un objet JSON devient une Map<String, dynamic> (un tableau JSON deviendrait une List<dynamic>). C'est le rôle de Recette.fromJson de la convertir ensuite en objet typé."),
    ("multiple", "Quels sont les avantages d'une classe modèle avec fromJson et toJson ?", None,
     ["Les conversions sont centralisées en un seul endroit", "Le reste du code manipule des champs typés, vérifiés par le compilateur",
      "Le serveur n'a plus besoin de valider les données", "Une donnée inattendue provoque une erreur claire à la conversion"], [0, 1, 3],
     "Le modèle isole la conversion : le reste de l'application utilise des champs typés, et une donnée mal formée est détectée dès fromJson. La validation côté serveur reste indispensable."),
    ("single", "Pourquoi ne faut-il pas écrire future: api.chargerRecettes() directement dans build ?", None,
     ["Parce que FutureBuilder refuse les appels de méthode", "Parce que build est appelé souvent et relancerait la requête à chaque fois",
      "Parce que le Future serait toujours null", "Parce que http ne fonctionne pas dans build"], [1],
     "build est rappelé à chaque reconstruction (clavier, rotation, setState d'un parent). Le Future doit être créé une seule fois, dans initState, et rangé dans un champ."),
    ("single", "Quels états un écran qui charge des données doit-il prévoir ?", None,
     ["Seulement les données", "Les données et l'erreur",
      "Le chargement et les données", "Le chargement, l'erreur (avec un moyen de réessayer), la liste vide et les données"], [3],
     "Un indicateur pendant le chargement, un message d'erreur avec « Réessayer », un message quand il n'y a rien, et enfin les données : chaque situation doit être lisible par l'utilisateur."),
    ("true_false", "shared_preferences convient pour stocker un mot de passe ou un jeton d'accès.", None,
     ["Vrai", "Faux"], [1],
     "shared_preferences n'est pas chiffré : il convient aux réglages et aux petites données non sensibles. Les secrets demandent un stockage sécurisé dédié, comme flutter_secure_storage."),
    ("single", "Pourquoi injecter un http.Client dans le constructeur de RecetteApi ?", None,
     ["Pour pouvoir le remplacer par un MockClient dans les tests", "Pour accélérer les requêtes",
      "Parce que http.get est interdit", "Pour chiffrer les échanges"], [0],
     "L'injection permet de fournir un faux client en test (MockClient du paquet http) : le service est testé sans réseau, avec des réponses maîtrisées."),
    ("single", "Dans un test de widget, à quoi sert await tester.pump() après un tester.tap(...) ?", None,
     ["À simuler un second appui", "À fermer l'application",
      "À reconstruire l'écran pour que le changement d'état soit visible", "À attendre une réponse réseau réelle"], [2],
     "Le tap déclenche setState, mais l'affichage n'est reconstruit qu'à l'image suivante : pump() la produit, et les vérifications voient le nouvel état."),
    ("multiple", "Quelles pratiques améliorent l'accessibilité d'une application Flutter ?", None,
     ["Donner un tooltip aux IconButton", "Indiquer un favori uniquement par la couleur rouge",
      "Prévoir des zones tactiles d'au moins 48 × 48 pixels logiques", "Fixer la hauteur des zones de texte pour garder la mise en page"], [0, 2],
     "Le tooltip fournit un libellé aux lecteurs d'écran, et des zones tactiles suffisantes facilitent l'appui. La couleur seule n'est pas perçue par tous, et une hauteur fixe coupe le texte quand l'utilisateur agrandit la police."),
    ("single", "Quelle commande produit le fichier attendu par Google Play pour une nouvelle application ?", None,
     ["flutter build apk --debug", "flutter build ipa", "flutter build appbundle", "flutter run --release"], [2],
     "Google Play demande un Android App Bundle (.aab), produit par flutter build appbundle. flutter build ipa concerne iOS, et flutter run ne produit pas de fichier à publier."),
    ("single", "Dans version: 1.4.0+12 (pubspec.yaml), que représente 12 ?", None,
     ["Le numéro de build, qui doit augmenter à chaque envoi sur les stores", "Le nombre de dépendances",
      "La version minimale de Dart", "Le nombre d'écrans"], [0],
     "Avant le + se trouve le nom de version affiché aux utilisateurs (1.4.0), après le + le numéro de build (versionCode sur Android, CFBundleVersion sur iOS), qui doit croître à chaque publication."),
]
