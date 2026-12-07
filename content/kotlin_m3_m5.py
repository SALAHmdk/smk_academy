"""Modules 3 à 5 de « Kotlin pour Android » (importé par content/kotlin.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Coroutines, Flow et projet Android
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi de l'asynchrone ?

Une application Android dessine son interface sur un fil d'exécution unique, le **thread principal** (*main thread*). Si ce thread attend une réponse réseau ou la lecture d'un gros fichier, l'interface se fige ; au bout de quelques secondes, le système propose même de fermer l'application (message « L'application ne répond pas », en anglais *ANR*).

Il faut donc exécuter les opérations longues **sans bloquer** le thread principal, puis revenir sur lui pour afficher le résultat. Les **coroutines** de Kotlin permettent d'écrire ce code de façon **séquentielle et lisible**, sans imbriquer des fonctions de rappel (*callbacks*).

Une coroutine est un calcul qui peut être **suspendu** puis **repris** plus tard. Pendant qu'elle est suspendue, le thread qui l'exécutait est libre de faire autre chose. Les coroutines sont très légères : on peut en lancer des milliers, là où des milliers de threads épuiseraient la mémoire.

> Les coroutines sont fournies par la bibliothèque officielle `kotlinx-coroutines` (dépendance `kotlinx-coroutines-core`, et `kotlinx-coroutines-android` sur Android). Les projets Android modernes l'incluent généralement par l'intermédiaire des bibliothèques Jetpack. Les exemples console de cette leçon commencent par `import kotlinx.coroutines.*`.

## Les fonctions `suspend`

Le mot clé `suspend` marque une fonction qui **peut se suspendre**. `delay` est une fonction `suspend` de la bibliothèque : elle attend sans bloquer le thread (au contraire de `Thread.sleep`, qui le bloque).

```kotlin
import kotlinx.coroutines.*

suspend fun chargerProfil(id: Int): String {
    delay(1000)   // simule un appel réseau d'une seconde
    return "Profil n°$id"
}
```

Règle fondamentale : une fonction `suspend` ne peut être appelée **que** depuis une coroutine ou depuis une autre fonction `suspend`. Pour démarrer une coroutine, il faut un **constructeur de coroutine** (*coroutine builder*) : `launch`, `async` ou `runBlocking`.

## `runBlocking` et `launch`

- `runBlocking { … }` démarre une coroutine et **bloque** le thread courant jusqu'à sa fin. Il sert à relier un `main` classique (ou un test) au monde des coroutines ; on ne l'utilise **jamais** dans le code d'une application Android.
- `launch { … }` démarre une coroutine **en parallèle** et renvoie immédiatement un `Job` (une poignée pour la suivre ou l'annuler). On l'utilise pour un travail dont on n'attend pas de résultat.

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking {
    launch {
        delay(200)
        println("Tâche A terminée")
    }
    launch {
        delay(100)
        println("Tâche B terminée")
    }
    println("Tâches lancées")
}
```

```text
Tâches lancées
Tâche B terminée
Tâche A terminée
```

Les deux `launch` rendent la main immédiatement : « Tâches lancées » s'affiche d'abord. B attend moins longtemps que A et se termine en premier. Enfin, `runBlocking` attend la fin de **toutes** ses coroutines filles avant de rendre la main : le programme ne s'arrête pas avant A.

## `async` et `await` : obtenir un résultat

`async` lance lui aussi une coroutine en parallèle, mais renvoie un `Deferred<T>` : une promesse de résultat que l'on récupère avec `await()` (qui suspend jusqu'à ce que le résultat soit prêt).

```kotlin
import kotlinx.coroutines.*
import kotlin.system.measureTimeMillis

suspend fun prixFournisseurA(): Int { delay(300); return 42 }
suspend fun prixFournisseurB(): Int { delay(300); return 38 }

fun main() = runBlocking {
    val duree = measureTimeMillis {
        val a = async { prixFournisseurA() }
        val b = async { prixFournisseurB() }
        println("Meilleur prix : ${minOf(a.await(), b.await())}")
    }
    println("Durée : $duree ms")
}
```

Le programme affiche `Meilleur prix : 38`, puis une durée **d'environ 300 ms** (la valeur exacte varie d'une exécution à l'autre) : les deux appels se déroulent **en même temps**. Écrits l'un après l'autre sans `async`, ils prendraient environ 600 ms.

| Constructeur | Renvoie | Usage |
|---|---|---|
| `launch` | `Job` | lancer un travail sans résultat (enregistrer, rafraîchir) |
| `async` | `Deferred<T>` | calculer un résultat en parallèle, récupéré avec `await()` |
| `runBlocking` | le résultat du bloc | `main` de démonstration et certains tests uniquement |

## Les Dispatchers : sur quel thread ?

Un **dispatcher** décide sur quel(s) thread(s) une coroutine s'exécute.

| Dispatcher | Pour quoi faire |
|---|---|
| `Dispatchers.Main` | le thread principal d'Android : mettre à jour l'interface (disponible sur Android) |
| `Dispatchers.IO` | entrées/sorties bloquantes : fichiers, base de données, réseau bloquant |
| `Dispatchers.Default` | calculs lourds pour le processeur : tri d'une grande liste, analyse d'image |

On change de dispatcher **à l'intérieur** d'une fonction avec `withContext`, qui exécute un bloc ailleurs puis revient automatiquement :

```kotlin
import kotlinx.coroutines.*
import java.io.File

suspend fun lireNotes(chemin: String): String = withContext(Dispatchers.IO) {
    File(chemin).readText()   // lecture bloquante, déportée sur un thread d'E/S
}
```

Une bonne fonction `suspend` est **sûre pour le thread principal** (*main-safe*) : c'est elle qui choisit son dispatcher, pas l'appelant. Room et Retrofit, que vous utiliserez au module 5, fournissent déjà des fonctions `suspend` main-safe : inutile de les envelopper dans `withContext`.

## La concurrence structurée

Chaque coroutine est lancée dans une **portée** (`CoroutineScope`) et devient l'**enfant** de la coroutine qui l'a lancée. Cette hiérarchie apporte trois garanties :

1. un parent **attend** la fin de tous ses enfants ;
2. **annuler** un parent annule tous ses enfants ;
3. si un enfant **échoue** (exception non capturée), le parent et les autres enfants sont annulés, et l'erreur remonte.

`coroutineScope { … }` crée une portée locale dans une fonction `suspend` : la fonction ne se termine que lorsque tout le travail lancé à l'intérieur est fini.

```kotlin
import kotlinx.coroutines.*

suspend fun chargerNotifications(): Int { delay(200); return 3 }
suspend fun chargerProfil(id: Int): String { delay(300); return "Profil n°$id" }

suspend fun chargerTableauDeBord(): String = coroutineScope {
    val profil = async { chargerProfil(1) }
    val notifications = async { chargerNotifications() }
    "${profil.await()} — ${notifications.await()} notification(s)"
}

fun main() = runBlocking {
    println(chargerTableauDeBord())
}
```

```text
Profil n°1 — 3 notification(s)
```

Sur Android, vous n'aurez presque jamais à créer de portée vous-même : la bibliothèque Jetpack en fournit qui sont **liées à un cycle de vie**.

- `viewModelScope` (dans un ViewModel) : annulée quand le ViewModel est détruit ;
- `lifecycleScope` (dans une Activity) : annulée quand l'Activity est détruite ;
- `rememberCoroutineScope()` et `LaunchedEffect` (dans Compose) : liées à la présence d'un composant à l'écran.

> N'utilisez pas `GlobalScope` : une coroutine lancée dans cette portée n'est rattachée à rien, elle continue même quand l'écran qui l'a lancée a disparu, et ses erreurs passent facilement inaperçues.

## L'annulation

`job.cancel()` demande l'arrêt d'une coroutine. L'annulation est **coopérative** : elle prend effet au prochain point de suspension (`delay`, `await`, appel `suspend` de la bibliothèque…), qui lève alors une `CancellationException`.

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking {
    val job = launch {
        repeat(10) { i ->
            println("Étape $i")
            delay(100)
        }
    }
    delay(250)
    job.cancel()
    job.join()   // attend que l'annulation soit effective
    println("Annulé")
}
```

Ce programme affiche normalement `Étape 0`, `Étape 1`, `Étape 2`, puis `Annulé` : la coroutine est arrêtée pendant son troisième `delay`, sans atteindre les étapes suivantes.

Deux conséquences importantes :

- une boucle de calcul **sans** point de suspension ne s'arrête pas toute seule : appelez `ensureActive()` (ou `yield()`) régulièrement à l'intérieur ;
- ne **capturez pas** `CancellationException` sans la relancer. Un `catch (e: Exception)` trop large, ou un `runCatching`, l'avale et empêche l'annulation de se propager. Capturez les exceptions précises qui vous intéressent.

```kotlin
suspend fun telecharger(): String? = try {
    chargerDepuisLeReseau()          // fonction suspend hypothétique
} catch (e: java.io.IOException) {   // seulement les erreurs réseau
    null
}
```

## À retenir

- Ne bloquez jamais le thread principal ; une fonction `suspend` attend sans bloquer.
- `launch` lance un travail (renvoie un `Job`), `async` calcule un résultat (`await()`) ; `runBlocking` est réservé aux démonstrations et aux tests.
- `Dispatchers.Main` pour l'interface, `IO` pour les entrées/sorties, `Default` pour le calcul ; `withContext` change de dispatcher.
- Concurrence structurée : un parent attend ses enfants, l'annulation et les erreurs se propagent dans la hiérarchie.
- Sur Android, utilisez les portées liées au cycle de vie (`viewModelScope`, `lifecycleScope`) ; jamais `GlobalScope`.

## Exercices

### Exercice 1 — Prédire l'affichage

Dans quel ordre ces lignes s'affichent-elles ?

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking {
    launch {
        delay(300)
        println("C")
    }
    val r = async {
        delay(100)
        "B"
    }
    println("A")
    println(r.await())
    println("D")
}
```

```solution-text
A
B
D
C

« A » s'affiche d'abord : launch et async rendent la main immédiatement.
await() suspend le main jusqu'à 100 ms : « B » s'affiche, puis « D » juste après.
La coroutine lancée par launch termine à 300 ms : « C » s'affiche en dernier,
et runBlocking attend cette fille avant de terminer le programme.
```

### Exercice 2 — Paralléliser

Ces deux appels indépendants s'exécutent l'un après l'autre (environ 2 secondes). Réécrivez `chargerAccueil` pour qu'ils s'exécutent en parallèle, en respectant la concurrence structurée.

```kotlin
suspend fun meteo(): String { delay(1000); return "Soleil" }
suspend fun agenda(): Int { delay(1000); return 2 }

suspend fun chargerAccueil(): String {
    val m = meteo()
    val a = agenda()
    return "$m, $a rendez-vous"
}
```

```solution-kotlin
suspend fun chargerAccueil(): String = coroutineScope {
    val m = async { meteo() }
    val a = async { agenda() }
    "${m.await()}, ${a.await()} rendez-vous"
}
```

`coroutineScope` fournit la portée nécessaire à `async` et garantit que, si l'un des appels échoue, l'autre est annulé et l'erreur remonte à l'appelant. Durée : environ 1 seconde.

### Exercice 3 — Calcul lourd

Écrivez une fonction `suspend fun compterPremiers(max: Int): Int` qui compte les nombres premiers jusqu'à `max` sans bloquer l'appelant. Quel dispatcher choisir ?

```solution-kotlin
import kotlinx.coroutines.*

suspend fun compterPremiers(max: Int): Int = withContext(Dispatchers.Default) {
    (2..max).count { n ->
        ensureActive()   // permet l'annulation pendant un long calcul
        (2..Math.sqrt(n.toDouble()).toInt()).none { n % it == 0 }
    }
}
```

Il s'agit d'un calcul pour le processeur : `Dispatchers.Default` convient. `Dispatchers.IO` est réservé aux attentes d'entrées/sorties. `ensureActive()` rend la boucle annulable.
"""

M3_L2 = r"""
## Un flux de valeurs : `Flow`

Une fonction `suspend` renvoie **une seule** valeur. Mais beaucoup de données évoluent dans le temps : la liste des tâches enregistrées en base, la position GPS, le texte d'un champ de recherche. Un **`Flow<T>`** représente une **suite de valeurs émises au fil du temps**.

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

fun compteARebours(depart: Int): Flow<Int> = flow {
    for (i in depart downTo 1) {
        emit(i)        // envoie une valeur au collecteur
        delay(100)
    }
}

fun main() = runBlocking {
    compteARebours(3)
        .map { "T-$it" }
        .collect { println(it) }
    println("Fin du flux")
}
```

```text
T-3
T-2
T-1
Fin du flux
```

- Le constructeur `flow { … }` produit les valeurs avec `emit`.
- `collect` est une fonction `suspend` qui reçoit chaque valeur ; elle se termine quand le flux est terminé.
- Un `Flow` créé ainsi est **froid** (*cold*) : rien ne s'exécute tant que personne ne le collecte, et **chaque** collecte relance le bloc depuis le début.

## Les opérateurs

Les opérateurs ressemblent à ceux des collections, mais s'appliquent aux valeurs au fur et à mesure qu'elles arrivent. Ils renvoient un nouveau `Flow` sans rien exécuter : seul l'opérateur **terminal** (`collect`, `toList`, `first`…) déclenche le travail.

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

fun main() = runBlocking {
    flowOf(1, 2, 3, 4, 5, 6)
        .filter { it % 2 == 0 }
        .map { it * it }
        .collect { println(it) }
}
```

```text
4
16
36
```

| Opérateur | Rôle |
|---|---|
| `map`, `filter`, `take` | transformer, filtrer, limiter |
| `onEach` | effectuer une action sur chaque valeur (journaliser…) |
| `distinctUntilChanged` | ignorer une valeur identique à la précédente |
| `combine(a, b) { x, y -> … }` | combiner les dernières valeurs de plusieurs flux |
| `catch { e -> … }` | intercepter une erreur survenue **en amont** et, par exemple, émettre une valeur de secours |
| `flowOn(Dispatchers.IO)` | exécuter la partie **en amont** sur un autre dispatcher |
| `toList()`, `first()` | opérateurs terminaux : récupérer toutes les valeurs ou la première |

```kotlin
val noms: Flow<String> = flow {
    emit("Ana")
    throw java.io.IOException("Connexion perdue")
}.catch { emit("(liste incomplète)") }
// Collecter ce flux donne « Ana » puis « (liste incomplète) », sans exception.
```

Certains opérateurs, comme `debounce` (attendre une pause dans la frappe avant de lancer une recherche), sont marqués comme **en aperçu** par la bibliothèque : leur usage demande une annotation `@OptIn(FlowPreview::class)`, et leur API peut encore évoluer.

## `StateFlow` : un état observable

Un écran a besoin d'un **état courant** qu'il peut lire à tout moment et observer. C'est le rôle de `StateFlow` :

- il possède **toujours** une valeur, lisible via `.value` ;
- un nouveau collecteur reçoit **immédiatement** la valeur actuelle, puis les suivantes ;
- une valeur **égale** à la précédente n'est pas réémise ;
- il est **chaud** (*hot*) : il existe indépendamment de ses collecteurs, et sa collecte ne se termine jamais d'elle-même.

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

fun main() = runBlocking {
    val compteur = MutableStateFlow(0)
    val job = launch {
        compteur.collect { println("Valeur : $it") }
    }
    delay(50)
    compteur.value = 1
    delay(50)
    compteur.value = 1        // identique : pas de nouvelle émission
    delay(50)
    compteur.update { it + 1 }
    delay(50)
    job.cancel()              // sinon la collecte ne s'arrête jamais
}
```

```text
Valeur : 0
Valeur : 1
Valeur : 2
```

`update { … }` calcule la nouvelle valeur à partir de l'ancienne de manière **atomique** : même si plusieurs coroutines modifient l'état en même temps, aucune mise à jour n'est perdue. Préférez-le à `value = value + 1`.

Un `StateFlow` ne garantit pas que le collecteur verra **chaque** valeur intermédiaire : si la valeur change plusieurs fois très vite, le collecteur peut ne recevoir que la plus récente. C'est voulu (on parle de *conflation*) : pour un état d'écran, seule la dernière valeur compte.

## Encapsuler l'état

Le schéma suivant est **omniprésent** sur Android : la version modifiable reste privée, et l'on expose une version en lecture seule.

```kotlin
import kotlinx.coroutines.flow.*

class CompteurDeClics {
    private val _clics = MutableStateFlow(0)
    val clics: StateFlow<Int> = _clics.asStateFlow()

    fun cliquer() {
        _clics.update { it + 1 }
    }
}
```

Personne en dehors de la classe ne peut écrire dans `clics` ; toute modification passe par `cliquer()`. Le préfixe `_` est une convention pour la propriété privée « de soutien » (*backing property*).

Pour transformer un `Flow` froid (par exemple les données d'une base) en `StateFlow`, on utilise l'opérateur `stateIn` : vous le verrez avec les ViewModel. Pour des **événements ponctuels** sans état durable, il existe aussi `SharedFlow`.

## Les tests unitaires

Un **test unitaire** vérifie automatiquement un petit morceau de code isolé. Dans un projet Android, il existe deux dossiers de tests :

| Dossier | Exécution | Pour tester |
|---|---|---|
| `src/test` | sur votre ordinateur (JVM), en quelques secondes | la logique : fonctions, classes, ViewModel, dépôts |
| `src/androidTest` | sur un appareil ou un émulateur | ce qui a besoin d'Android : interface, base Room réelle |

Les tests locaux utilisent généralement **JUnit 4** (proposé par les modèles de projet d'Android Studio). Une méthode annotée `@Test` contient des **assertions** qui échouent si le résultat n'est pas celui attendu.

```kotlin
import org.junit.Assert.assertEquals
import org.junit.Test

class CompteurDeClicsTest {

    @Test
    fun `cliquer deux fois donne 2`() {
        val compteur = CompteurDeClics()
        compteur.cliquer()
        compteur.cliquer()
        assertEquals(2, compteur.clics.value)
    }
}
```

Kotlin autorise des noms de fonctions entre accents graves, avec des espaces : très lisible dans un rapport de tests. Cette écriture convient aux tests de `src/test` ; dans `src/androidTest`, préférez des noms classiques (`cliquerDeuxFoisDonne2`), car certaines versions d'Android n'acceptent pas les espaces dans les noms de méthodes.

Un test suit en général trois étapes : **préparer** (créer l'objet), **agir** (appeler la méthode), **vérifier** (assertions).

## Tester du code `suspend` avec `runTest`

Une fonction `suspend` ne peut pas être appelée directement depuis un test. La bibliothèque `kotlinx-coroutines-test` fournit `runTest`, qui exécute le test dans une coroutine et **saute les `delay`** grâce à un temps virtuel : un test qui attend « 10 secondes » s'exécute instantanément.

```kotlin
import kotlinx.coroutines.flow.toList
import kotlinx.coroutines.test.runTest
import org.junit.Assert.assertEquals
import org.junit.Test

class CompteAReboursTest {

    @Test
    fun `le compte à rebours émet 3, 2, 1`() = runTest {
        val valeurs = compteARebours(3).toList()
        assertEquals(listOf(3, 2, 1), valeurs)
    }
}
```

On lance les tests depuis Android Studio (icône à côté de la classe) ou en ligne de commande :

```bash
./gradlew test
```

Pour tester qu'une exception est levée, utilisez `assertThrows` de JUnit, ou `assertFailsWith` de la bibliothèque `kotlin.test`.

## À retenir

- Un `Flow` émet plusieurs valeurs dans le temps ; un flux construit avec `flow { }` est froid et ne s'exécute qu'à la collecte.
- Les opérateurs (`map`, `filter`, `combine`, `catch`…) sont paresseux ; `collect`, `toList`, `first` déclenchent le travail.
- `StateFlow` a toujours une valeur, ne réémet pas une valeur identique, et sa collecte ne se termine pas d'elle-même.
- Schéma d'encapsulation : `private val _etat = MutableStateFlow(…)` et `val etat = _etat.asStateFlow()` ; modifiez avec `update`.
- Tests locaux dans `src/test` avec JUnit ; `runTest` pour le code `suspend`, avec un temps virtuel.

## Exercices

### Exercice 1 — Carrés impairs

Avec `(1..9).asFlow()`, affichez les carrés des nombres impairs, en vous arrêtant après les trois premiers résultats.

```solution-kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

fun main() = runBlocking {
    (1..9).asFlow()
        .filter { it % 2 == 1 }
        .map { it * it }
        .take(3)
        .collect { println(it) }
}
```

```text
1
9
25
```

`take(3)` arrête le flux dès la troisième valeur : 7 et 9 ne sont jamais traités.

### Exercice 2 — Un panier observable

Écrivez une classe `Panier` qui expose `articles: StateFlow<List<String>>` (lecture seule) et propose `ajouter(article)` et `vider()`. Écrivez un test qui ajoute deux articles puis vérifie la liste.

```solution-kotlin
import kotlinx.coroutines.flow.*
import org.junit.Assert.assertEquals
import org.junit.Test

class Panier {
    private val _articles = MutableStateFlow<List<String>>(emptyList())
    val articles: StateFlow<List<String>> = _articles.asStateFlow()

    fun ajouter(article: String) = _articles.update { it + article }
    fun vider() { _articles.value = emptyList() }
}

class PanierTest {
    @Test
    fun `ajouter conserve l'ordre`() {
        val panier = Panier()
        panier.ajouter("Pain")
        panier.ajouter("Lait")
        assertEquals(listOf("Pain", "Lait"), panier.articles.value)
    }
}
```

`it + article` crée une **nouvelle** liste : on ne modifie jamais la liste en place. C'est indispensable, car un `StateFlow` compare l'ancienne et la nouvelle valeur pour décider s'il émet.

### Exercice 3 — Tester une erreur

La fonction `lireAge` du module 2 lève une `IllegalArgumentException` pour `"abc"`. Écrivez le test correspondant.

```solution-kotlin
import org.junit.Assert.assertThrows
import org.junit.Test

class LireAgeTest {
    @Test
    fun `une saisie non numérique est refusée`() {
        assertThrows(IllegalArgumentException::class.java) {
            lireAge("abc")
        }
    }
}
```

Avec `kotlin.test`, on écrirait `assertFailsWith<IllegalArgumentException> { lireAge("abc") }`.
"""

M3_L3 = r"""
## Android Studio et l'émulateur

**Android Studio** est l'environnement de développement officiel. Il contient l'éditeur, le SDK Android (les bibliothèques et outils de la plateforme), un **émulateur** (un téléphone virtuel, configuré dans le *Device Manager*) et les outils de diagnostic. Vous pouvez aussi brancher un vrai téléphone après avoir activé les **options pour les développeurs** et le **débogage USB** dans ses réglages.

Pour créer un projet : *New Project*, puis le modèle **Empty Activity**, qui utilise Jetpack Compose. Vous choisissez un nom, un **nom de package** (identifiant unique en notation inversée, par exemple `fr.exemple.taches`) et une version minimale d'Android.

> Les menus et les modèles d'Android Studio évoluent d'une version à l'autre : les noms peuvent légèrement différer chez vous, mais les concepts de cette leçon restent les mêmes.

## La structure d'un projet

```text
Taches/
├── settings.gradle.kts        déclare les modules et les dépôts de dépendances
├── build.gradle.kts           configuration commune à tout le projet
├── gradle.properties          options de Gradle
├── gradle/
│   └── libs.versions.toml     catalogue des versions des dépendances
└── app/                       le module de l'application
    ├── build.gradle.kts       configuration du module app
    └── src/
        ├── main/
        │   ├── AndroidManifest.xml
        │   ├── java/fr/exemple/taches/MainActivity.kt
        │   └── res/           ressources : textes, images, icônes, thèmes
        ├── test/              tests locaux (JVM)
        └── androidTest/       tests sur appareil
```

Le code Kotlin se trouve dans `src/main/java` (le dossier garde ce nom historique, même pour du Kotlin). Les **ressources** (`res/`) contiennent ce qui n'est pas du code : `values/strings.xml` pour les textes (traduisibles), `drawable/` pour les images, `mipmap/` pour l'icône de l'application.

## Gradle et le Kotlin DSL

**Gradle** est l'outil de construction : il télécharge les dépendances, compile, assemble et signe l'application. Ses fichiers de configuration s'écrivent en **Kotlin DSL** (*Domain-Specific Language*, langage dédié), d'où l'extension `.kts` : c'est du Kotlin, avec l'autocomplétion de l'éditeur.

Les versions des bibliothèques sont centralisées dans un **catalogue de versions**, `gradle/libs.versions.toml` :

```toml
[versions]
# Les numéros sont gérés par Android Studio : utilisez les versions stables proposées.
room = "x.y.z"

[libraries]
androidx-room-runtime = { group = "androidx.room", name = "room-runtime", version.ref = "room" }
androidx-room-ktx = { group = "androidx.room", name = "room-ktx", version.ref = "room" }
androidx-room-compiler = { group = "androidx.room", name = "room-compiler", version.ref = "room" }
```

Le fichier `app/build.gradle.kts` les utilise via l'objet `libs` généré (les tirets deviennent des points) :

```kotlin
plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.kotlin.compose)   // compilateur Compose (projets Kotlin 2.x)
}

android {
    namespace = "fr.exemple.taches"
    compileSdk = 35                      // valeur d'exemple : gardez celle de votre projet

    defaultConfig {
        applicationId = "fr.exemple.taches"
        minSdk = 24
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }

    buildFeatures {
        compose = true
    }
}

dependencies {
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.material3)
    implementation(libs.androidx.room.runtime)
    testImplementation(libs.junit)
}
```

| Réglage | Signification |
|---|---|
| `applicationId` | identifiant **unique et définitif** de l'application sur Google Play |
| `namespace` | package utilisé pour la classe de ressources générée `R` |
| `minSdk` | plus ancienne version d'Android (niveau d'API) acceptée |
| `targetSdk` | version pour laquelle l'application a été testée ; Google Play impose une valeur récente |
| `compileSdk` | version du SDK utilisée pour compiler |
| `versionCode` / `versionName` | numéro interne (entier croissant à chaque publication) / version affichée |
| `implementation` / `testImplementation` | dépendance de l'application / des tests locaux uniquement |
| `platform(…compose.bom)` | la *BOM* (*Bill of Materials*) aligne entre elles les versions des bibliothèques Compose |

> Les niveaux d'API indiqués ci-dessus sont des exemples. Conservez ceux que propose Android Studio lors de la création du projet et suivez les exigences actuelles de Google Play pour `targetSdk`.

Après toute modification d'un fichier Gradle, Android Studio propose une **synchronisation** (*Sync Now*).

## Le manifeste

`AndroidManifest.xml` présente l'application au système : ses composants, ses permissions, son icône, son thème.

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />

    <application
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:theme="@style/Theme.Taches">

        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```

Le filtre `MAIN` + `LAUNCHER` fait apparaître l'activité dans le lanceur d'applications. `android:exported="true"` est requis pour une activité qui possède un filtre d'intention (*intent filter*) et doit pouvoir être lancée de l'extérieur.

## L'Activity

Une **Activity** est un point d'entrée de l'interface : en général une fenêtre plein écran. Avec Compose, une application n'a souvent **qu'une seule** activité, et la navigation entre écrans se fait à l'intérieur (module 4).

```kotlin
package fr.exemple.taches

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.material3.Text

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()          // dessine sous les barres système
        setContent {
            Text("Bonjour Android !")
        }
    }
}
```

`setContent { … }` remplace l'ancien système de fichiers de mise en page XML : son contenu est une fonction Compose.

## Le cycle de vie d'une Activity

Le système crée, met en pause et détruit les activités selon ce que fait l'utilisateur. Il vous prévient en appelant des méthodes de **rappel** (*callbacks*) :

| Méthode | Appelée quand… |
|---|---|
| `onCreate` | l'activité est créée : on prépare l'interface (`setContent`) |
| `onStart` | l'activité devient visible |
| `onResume` | elle passe au premier plan et reçoit les interactions |
| `onPause` | elle perd le premier plan (une boîte de dialogue système, le passage à une autre application) |
| `onStop` | elle n'est plus visible |
| `onDestroy` | elle est détruite (fermeture, ou recréation) |

Quelques scénarios typiques :

- **ouverture** : `onCreate` → `onStart` → `onResume` ;
- **bouton Accueil** : `onPause` → `onStop` ; au retour : `onRestart` → `onStart` → `onResume` ;
- **rotation de l'écran** (changement de configuration) : l'activité est **détruite puis recréée** : `onPause` → `onStop` → `onDestroy` → `onCreate` → `onStart` → `onResume`.

Ce dernier point est crucial : toutes les variables de l'activité sont perdues lors d'une rotation. Deux outils, vus au module 4, conservent l'état : `rememberSaveable` pour un petit état d'interface, et surtout le **ViewModel**, qui survit aux changements de configuration.

Pour observer ces appels, journalisez-les et regardez l'onglet **Logcat** d'Android Studio :

```kotlin
import android.util.Log

private const val TAG = "MainActivity"   // en haut du fichier MainActivity.kt

// À l'intérieur de la classe MainActivity :
override fun onStart() {
    super.onStart()
    Log.d(TAG, "onStart")
}
```

Le système peut aussi **tuer le processus** d'une application en arrière-plan pour libérer de la mémoire : ne comptez jamais sur `onDestroy` pour enregistrer des données importantes ; enregistrez-les au fil de l'eau (en base de données, par exemple).

## Les permissions

Certaines fonctionnalités exigent une **permission** déclarée dans le manifeste avec `<uses-permission>`.

- Les permissions **normales** (par exemple `INTERNET`) sont accordées à l'installation : la déclaration suffit.
- Les permissions **dangereuses** (caméra, localisation, contacts, micro ; notifications depuis Android 13) doivent **en plus** être demandées **à l'exécution** : l'utilisateur peut les refuser, ou les retirer plus tard dans les réglages.

Avec Compose, on demande une permission grâce à un **lanceur de résultat d'activité** (la syntaxe Compose sera détaillée au module 4) :

```kotlin
import android.Manifest
import android.content.pm.PackageManager
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.platform.LocalContext
import androidx.core.content.ContextCompat

@Composable
fun BoutonCamera() {
    val context = LocalContext.current
    var autorisee by remember {
        mutableStateOf(
            ContextCompat.checkSelfPermission(context, Manifest.permission.CAMERA) ==
                PackageManager.PERMISSION_GRANTED
        )
    }
    val lanceur = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { accordee -> autorisee = accordee }

    if (autorisee) {
        Text("Caméra autorisée")
    } else {
        Button(onClick = { lanceur.launch(Manifest.permission.CAMERA) }) {
            Text("Autoriser la caméra")
        }
    }
}
```

Bonnes pratiques :

- demandez une permission **au moment où elle sert**, après une action de l'utilisateur, jamais toutes au démarrage ;
- expliquez pourquoi vous en avez besoin, surtout après un premier refus ;
- prévoyez un fonctionnement **dégradé** si elle est refusée (saisie manuelle au lieu du scan, par exemple) ;
- ne demandez que ce dont vous avez réellement besoin.

## À retenir

- Un projet Android se compose d'un module `app` avec `src/main` (code, ressources, manifeste), `src/test` et `src/androidTest`.
- Gradle construit l'application ; ses fichiers `.gradle.kts` sont écrits en Kotlin DSL, et les versions sont centralisées dans `libs.versions.toml`.
- `applicationId` est l'identifiant définitif ; `minSdk`, `targetSdk` et `compileSdk` fixent les versions d'Android visées.
- Une rotation détruit et recrée l'Activity : l'état doit être conservé ailleurs (ViewModel, `rememberSaveable`).
- Permissions normales : déclaration seule ; permissions dangereuses : déclaration **et** demande à l'exécution.

## Exercices

### Exercice 1 — Retrouver le cycle de vie

L'utilisateur ouvre l'application, reçoit un appel qui la fait passer en arrière-plan (plus visible), puis revient. Donnez la suite des méthodes appelées.

```solution-text
Ouverture : onCreate → onStart → onResume
Passage en arrière-plan : onPause → onStop
Retour : onRestart → onStart → onResume
L'activité n'est pas détruite tant que le système n'a pas besoin de sa mémoire :
onCreate n'est donc pas rappelée au retour.
```

### Exercice 2 — Déclarer des permissions

Votre application télécharge des données sur Internet et permet de prendre une photo. Que faut-il écrire dans le manifeste, et quelle permission faut-il en plus demander à l'exécution ?

```solution-xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.CAMERA" />
<!-- INTERNET est une permission normale : la déclaration suffit.
     CAMERA est une permission dangereuse : il faut aussi la demander à l'exécution
     (RequestPermission), au moment où l'utilisateur veut prendre la photo. -->
```

### Exercice 3 — Où ranger cette information ?

Pour chaque élément, indiquez le fichier concerné : (a) ajouter la bibliothèque Room ; (b) changer le nom affiché sous l'icône ; (c) passer la version de l'application de 1.0 à 1.1 ; (d) déclarer une nouvelle activité.

```solution-text
(a) app/build.gradle.kts (bloc dependencies), avec l'entrée correspondante dans gradle/libs.versions.toml.
(b) res/values/strings.xml (ressource app_name), référencée par android:label dans le manifeste.
(c) app/build.gradle.kts : versionName = "1.1" et versionCode augmenté (par exemple 2).
(d) AndroidManifest.xml : un élément <activity> dans <application>.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Interfaces avec Jetpack Compose
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Une interface déclarative

Historiquement, les écrans Android étaient décrits dans des fichiers XML, puis modifiés « à la main » depuis le code (`texte.setText(…)`) : c'est l'approche **impérative**. **Jetpack Compose** adopte l'approche **déclarative** : vous décrivez à quoi doit ressembler l'interface **pour un état donné**, et Compose la met à jour lui-même quand l'état change.

```text
interface = f(état)
```

## Les fonctions `@Composable`

Un élément d'interface est une **fonction annotée `@Composable`**. Elle ne renvoie rien : elle **émet** de l'interface en appelant d'autres composables.

```kotlin
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview

@Composable
fun Salutation(nom: String, modifier: Modifier = Modifier) {
    Text(text = "Bonjour $nom !", modifier = modifier)
}

@Preview(showBackground = true)
@Composable
fun SalutationPreview() {
    Salutation(nom = "Android")
}
```

Conventions et règles :

- le nom commence par une **majuscule** (comme une classe) : `Salutation`, `CarteProduit` ;
- un composable ne peut être appelé **que** depuis un autre composable ;
- il reçoit ses données en **paramètres** et, par convention, un `modifier: Modifier = Modifier` qu'il transmet à son élément racine ;
- il doit être **sans effet de bord** et **rapide** : Compose peut l'appeler très souvent, dans un ordre quelconque, ou ne pas le rappeler du tout s'il n'a pas besoin de l'être.

`@Preview` affiche un aperçu dans Android Studio sans lancer l'application. Un aperçu ne doit pas dépendre de données réelles : passez-lui des valeurs d'exemple.

## L'état : `remember` et `mutableStateOf`

Pour qu'une interface **réagisse**, il lui faut un **état** observable. `mutableStateOf(valeur)` crée une boîte observable : quand sa valeur change, Compose **réexécute** les composables qui l'ont lue. C'est la **recomposition**.

```kotlin
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.*

@Composable
fun Compteur() {
    var clics by remember { mutableStateOf(0) }
    Button(onClick = { clics++ }) {
        Text("Cliqué $clics fois")
    }
}
```

- `mutableStateOf(0)` : l'état observable, initialisé à 0.
- `remember { … }` : **conserve** cet objet d'une recomposition à l'autre. Sans `remember`, l'état serait recréé à 0 à chaque réexécution de la fonction.
- `by` (délégation de propriété) permet d'écrire `clics` au lieu de `clics.value`. Il nécessite les imports `androidx.compose.runtime.getValue` et `setValue` (inclus ici par `androidx.compose.runtime.*`).

Deux erreurs classiques :

| Code | Problème |
|---|---|
| `var clics = 0` | ce n'est pas un état observable : l'écran ne se met jamais à jour (et la valeur repart à 0) |
| `var clics by mutableStateOf(0)` sans `remember` | l'état est recréé à chaque recomposition : le compteur revient sans cesse à 0 |

Pour les types simples, il existe des variantes spécialisées comme `mutableIntStateOf(0)`, un peu plus efficaces ; `mutableStateOf` reste correct.

## Survivre à la rotation : `rememberSaveable`

`remember` conserve l'état tant que le composable reste à l'écran, mais **pas** lors d'une rotation (l'activité est recréée, leçon précédente). `rememberSaveable` sauvegarde la valeur dans le mécanisme d'état de l'activité et la restaure ; cela fonctionne pour les types simples (nombres, textes, booléens…).

```kotlin
var recherche by rememberSaveable { mutableStateOf("") }
```

Pour un état plus riche ou issu des données (une liste de tâches), on utilisera un **ViewModel** (leçon 3 de ce module).

## La recomposition

Lors d'un changement d'état, Compose ne redessine pas tout l'écran : il réexécute **uniquement** les composables qui lisent l'état modifié, et saute ceux dont les paramètres n'ont pas changé. Conséquences pratiques :

- ne faites **pas** de travail coûteux (tri d'une longue liste, accès disque) directement dans un composable ; si un calcul dérivé est nécessaire, mémorisez-le : `val tries = remember(taches) { taches.sortedBy { it.titre } }` ;
- ne déclenchez pas d'action (appel réseau, écriture) dans le corps d'un composable : il peut être rappelé de nombreuses fois. Pour un effet lié à l'affichage, utilisez `LaunchedEffect`, qui lance une coroutine quand le composable apparaît (ou quand sa clé change) et l'annule quand il disparaît.

```kotlin
@Composable
fun MessageTemporaire(message: String, onFin: () -> Unit) {
    LaunchedEffect(message) {
        delay(3000)
        onFin()
    }
    Text(message)
}
```

## Les listes dans l'état

Compose détecte un changement quand on **remplace** la valeur d'un état, pas quand on modifie l'intérieur d'un objet mutable.

```kotlin
// Incorrect : la liste est modifiée en place, aucun nouvel objet n'est affecté à l'état
val taches by remember { mutableStateOf(mutableListOf<String>()) }
// taches.add("Lire")  → l'écran ne se met pas à jour

// Correct : liste immuable remplacée à chaque modification
var taches by remember { mutableStateOf(listOf<String>()) }
// taches = taches + "Lire"
```

Il existe aussi `mutableStateListOf()`, une liste observable que l'on peut modifier en place.

## L'état remonté (*state hoisting*)

Un composable qui possède son propre état est difficile à réutiliser et à tester. Le principe d'**état remonté** consiste à sortir l'état d'un composable et à le remplacer par deux paramètres :

- `valeur: T` : la valeur à afficher ;
- `onValeurChange: (T) -> Unit` : l'événement à signaler.

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable

@Composable
fun ChampNom(nom: String, onNomChange: (String) -> Unit) {
    OutlinedTextField(
        value = nom,
        onValueChange = onNomChange,
        label = { Text("Votre nom") },
    )
}

@Composable
fun EcranAccueil() {
    var nom by rememberSaveable { mutableStateOf("") }
    Column {
        ChampNom(nom = nom, onNomChange = { nom = it })
        if (nom.isNotBlank()) {
            Text("Bonjour $nom !")
        }
    }
}
```

`ChampNom` est désormais **sans état** (*stateless*) : il affiche ce qu'on lui donne et signale les frappes. C'est `EcranAccueil` qui décide quoi faire. Ce schéma s'appelle le **flux de données unidirectionnel** : l'état **descend** (paramètres), les événements **remontent** (lambdas).

> Remontez l'état jusqu'au plus proche parent commun des composables qui le lisent ou le modifient, pas plus haut. Et remarquez que `OutlinedTextField` suit lui-même ce schéma : il n'affiche que la valeur que vous lui passez.

## À retenir

- Compose est déclaratif : l'interface est une fonction de l'état.
- Une fonction `@Composable` émet de l'interface, porte un nom en majuscule et doit rester rapide et sans effet de bord.
- `remember { mutableStateOf(…) }` crée un état observable conservé entre les recompositions ; `rememberSaveable` survit en plus à la rotation.
- Seuls les composables qui lisent un état modifié sont recomposés ; remplacez les valeurs (listes immuables) plutôt que de les modifier en place.
- État remonté : `valeur` + `onValeurChange` ; l'état descend, les événements remontent.

## Exercices

### Exercice 1 — Interrupteur

Écrivez un composable `ModeSombre()` qui affiche un `Switch` (paramètres `checked` et `onCheckedChange`) et un texte « Mode sombre activé » ou « Mode sombre désactivé ». L'état doit survivre à une rotation.

```solution-kotlin
@Composable
fun ModeSombre() {
    var actif by rememberSaveable { mutableStateOf(false) }
    Row(verticalAlignment = Alignment.CenterVertically) {
        Switch(checked = actif, onCheckedChange = { actif = it })
        Text(if (actif) "Mode sombre activé" else "Mode sombre désactivé")
    }
}
```

### Exercice 2 — Remonter l'état

Transformez le `Compteur` de la leçon en un composable sans état `Compteur(clics: Int, onIncrement: () -> Unit)`, puis écrivez un parent qui affiche **deux** compteurs et leur total.

```solution-kotlin
@Composable
fun Compteur(clics: Int, onIncrement: () -> Unit) {
    Button(onClick = onIncrement) {
        Text("Cliqué $clics fois")
    }
}

@Composable
fun DeuxCompteurs() {
    var a by remember { mutableStateOf(0) }
    var b by remember { mutableStateOf(0) }
    Column {
        Compteur(clics = a, onIncrement = { a++ })
        Compteur(clics = b, onIncrement = { b++ })
        Text("Total : ${a + b}")
    }
}
```

Le total n'est possible que parce que l'état est remonté dans le parent, qui connaît les deux valeurs.

### Exercice 3 — Pourquoi rien ne s'affiche ?

```kotlin
@Composable
fun ListeCourses() {
    val articles = remember { mutableListOf<String>() }
    Column {
        Button(onClick = { articles.add("Article ${articles.size + 1}") }) { Text("Ajouter") }
        articles.forEach { Text(it) }
    }
}
```

```solution-kotlin
// Une MutableList ordinaire n'est pas observable : Compose ne sait pas qu'elle a changé.
// Solution 1 : une liste observable
val articles = remember { mutableStateListOf<String>() }

// Solution 2 : une liste immuable dans un état, remplacée à chaque ajout
var articles by remember { mutableStateOf(listOf<String>()) }
// onClick = { articles = articles + "Article ${articles.size + 1}" }
```
"""

M4_L2 = r"""
## Les trois conteneurs de base

| Composable | Disposition | Réglages principaux |
|---|---|---|
| `Column` | enfants les uns **sous** les autres | `verticalArrangement`, `horizontalAlignment` |
| `Row` | enfants les uns **à côté** des autres | `horizontalArrangement`, `verticalAlignment` |
| `Box` | enfants **superposés** | `contentAlignment` ; `Modifier.align` sur un enfant |

```kotlin
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

@Composable
fun CarteContact(nom: String, email: String, modifier: Modifier = Modifier) {
    Row(
        modifier = modifier.fillMaxWidth().padding(16.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Box(
            modifier = Modifier.size(48.dp),
            contentAlignment = Alignment.Center,
        ) {
            Text(nom.take(1), style = MaterialTheme.typography.titleLarge)
        }
        Column(modifier = Modifier.weight(1f)) {
            Text(nom, style = MaterialTheme.typography.titleMedium)
            Text(email, style = MaterialTheme.typography.bodyMedium)
        }
    }
}
```

- `Arrangement.spacedBy(12.dp)` espace régulièrement les enfants ; `Arrangement.SpaceBetween` les répartit d'un bord à l'autre.
- `Modifier.weight(1f)`, disponible dans une `Row` ou une `Column`, donne à un enfant **l'espace restant**.
- **`dp`** (*density-independent pixel*) est l'unité des dimensions : elle garde la même taille physique quel que soit l'écran. Les tailles de texte utilisent **`sp`**, qui respecte en plus la taille de police choisie par l'utilisateur.

## Les modificateurs

Un **`Modifier`** décore un composable : taille, marges, fond, bordure, clic, accessibilité… On les **enchaîne**, et **l'ordre compte** : chaque modificateur s'applique à ce qui suit.

```kotlin
Text(
    "A",
    modifier = Modifier
        .background(Color.LightGray)
        .padding(16.dp),   // fond gris PUIS marge intérieure : le fond englobe la marge
)

Text(
    "B",
    modifier = Modifier
        .padding(16.dp)
        .background(Color.LightGray),   // marge PUIS fond : le fond ne couvre que le texte
)
```

| Modificateur | Effet |
|---|---|
| `padding(16.dp)` | marge |
| `fillMaxWidth()`, `fillMaxSize()`, `size(48.dp)` | dimensions |
| `background(couleur, forme)` | fond |
| `clip(RoundedCornerShape(8.dp))` | découpe selon une forme |
| `clickable { … }` | rend l'élément cliquable |
| `weight(1f)` | part de l'espace restant (dans `Row`/`Column`) |

## Les listes : `LazyColumn`

Une `Column` compose **tous** ses enfants, même invisibles : inutilisable pour une liste de 1 000 éléments. **`LazyColumn`** (et `LazyRow`) ne compose que les éléments **visibles** et les recycle pendant le défilement.

```kotlin
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items

data class Contact(val id: Long, val nom: String, val email: String)

@Composable
fun ListeContacts(contacts: List<Contact>, onClic: (Contact) -> Unit, modifier: Modifier = Modifier) {
    LazyColumn(
        modifier = modifier,
        contentPadding = PaddingValues(16.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        item {
            Text("${contacts.size} contacts", style = MaterialTheme.typography.labelLarge)
        }
        items(contacts, key = { it.id }) { contact ->
            CarteContact(
                nom = contact.nom,
                email = contact.email,
                modifier = Modifier.clickable { onClic(contact) },
            )
        }
    }
}
```

- Le contenu d'une `LazyColumn` n'est pas du code composable ordinaire, mais un **DSL** : `item { }` pour un élément isolé, `items(liste) { }` pour une liste.
- `key = { it.id }` donne à chaque élément une **clé stable**. Compose peut ainsi suivre un élément quand la liste change (ajout, suppression, tri) et conserver son état ; sans clé, c'est la position qui sert d'identité.

## Material 3 et `Scaffold`

**Material Design 3** est le système de design de Google ; la bibliothèque `androidx.compose.material3` en fournit les composants : `Button`, `OutlinedButton`, `TextButton`, `Card`, `Checkbox`, `Switch`, `OutlinedTextField`, `FloatingActionButton`, `Snackbar`…

`Scaffold` fournit la **structure** d'un écran : barre du haut, bouton flottant, zone de messages, contenu. Il calcule des marges intérieures (`innerPadding`) que le contenu **doit** appliquer pour ne pas passer sous les barres.

```kotlin
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun EcranContacts(contacts: List<Contact>, onAjouter: () -> Unit) {
    Scaffold(
        topBar = { TopAppBar(title = { Text("Contacts") }) },
        floatingActionButton = {
            FloatingActionButton(onClick = onAjouter) {
                Icon(Icons.Filled.Add, contentDescription = "Ajouter un contact")
            }
        },
    ) { innerPadding ->
        ListeContacts(
            contacts = contacts,
            onClic = { },
            modifier = Modifier.padding(innerPadding),
        )
    }
}
```

> `TopAppBar` a longtemps été marqué **expérimental** dans Material 3, d'où l'annotation `@OptIn(ExperimentalMaterial3Api::class)`. Selon la version de la bibliothèque, cette annotation peut ne plus être nécessaire : l'éditeur vous l'indiquera.

Pour afficher un message temporaire, `Scaffold` accepte un `snackbarHost = { SnackbarHost(etatSnackbar) }`, où `etatSnackbar` vient de `remember { SnackbarHostState() }` ; on appelle ensuite `etatSnackbar.showSnackbar("Message")` depuis une coroutine (par exemple dans un `LaunchedEffect`).

## Les thèmes

Le modèle de projet génère un fichier `ui/theme/Theme.kt` avec un composable de thème (par exemple `TachesTheme`) qui enveloppe toute l'application dans `MaterialTheme`. Le thème fournit trois familles de valeurs :

| Accès | Contenu |
|---|---|
| `MaterialTheme.colorScheme` | couleurs nommées par rôle : `primary`, `onPrimary`, `surface`, `error`… |
| `MaterialTheme.typography` | styles de texte : `titleLarge`, `bodyMedium`, `labelSmall`… |
| `MaterialTheme.shapes` | formes (coins arrondis) |

```kotlin
@Composable
fun TachesTheme(content: @Composable () -> Unit) {
    val sombre = isSystemInDarkTheme()
    val couleurs = if (sombre) darkColorScheme() else lightColorScheme()
    MaterialTheme(colorScheme = couleurs, content = content)
}
```

Le modèle généré gère aussi les **couleurs dynamiques** (`dynamicLightColorScheme(context)`), disponibles à partir d'Android 12, qui reprennent les couleurs du fond d'écran de l'utilisateur.

> Utilisez les rôles du thème (`MaterialTheme.colorScheme.primary`) plutôt que des couleurs codées en dur : votre interface suivra automatiquement le mode sombre et les couleurs dynamiques. Les composants Material choisissent déjà les bonnes couleurs de texte (`onPrimary` sur `primary`…).

## Accessibilité et textes

- Donnez une `contentDescription` aux icônes porteuses de sens (lue par le lecteur d'écran TalkBack) ; `null` pour une icône purement décorative.
- Gardez des zones tactiles d'au moins 48 dp (les composants Material le font pour vous).
- Placez les textes dans `res/values/strings.xml` et lisez-les avec `stringResource(R.string.titre)` : l'application devient traduisible. Les exemples de cette formation écrivent les textes en dur pour rester courts.

## À retenir

- `Column`, `Row` et `Box` disposent les éléments ; `Arrangement` et `Alignment` règlent l'espacement et l'alignement.
- Les modificateurs s'enchaînent et leur **ordre** change le résultat ; dimensions en `dp`, textes en `sp`.
- `LazyColumn` ne compose que les éléments visibles ; donnez une `key` stable à `items`.
- `Scaffold` structure l'écran ; appliquez son `innerPadding` au contenu.
- Utilisez les couleurs et styles de `MaterialTheme` pour profiter du mode sombre et des couleurs dynamiques.

## Exercices

### Exercice 1 — Ligne de produit

Écrivez `LigneProduit(nom: String, prix: String)` : le nom à gauche, qui prend toute la place disponible, et le prix à droite, en couleur `primary`, avec 16 dp de marge.

```solution-kotlin
@Composable
fun LigneProduit(nom: String, prix: String, modifier: Modifier = Modifier) {
    Row(
        modifier = modifier.fillMaxWidth().padding(16.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(nom, modifier = Modifier.weight(1f))
        Text(prix, color = MaterialTheme.colorScheme.primary)
    }
}
```

### Exercice 2 — Liste avec en-tête

Affichez une liste de `Produit(val id: Int, val nom: String, val prix: String)` avec `LazyColumn` : un titre « Catalogue », puis une `LigneProduit` par produit, avec une clé stable.

```solution-kotlin
data class Produit(val id: Int, val nom: String, val prix: String)

@Composable
fun Catalogue(produits: List<Produit>, modifier: Modifier = Modifier) {
    LazyColumn(modifier = modifier) {
        item {
            Text(
                "Catalogue",
                style = MaterialTheme.typography.headlineSmall,
                modifier = Modifier.padding(16.dp),
            )
        }
        items(produits, key = { it.id }) { produit ->
            LigneProduit(nom = produit.nom, prix = produit.prix)
        }
    }
}
```

### Exercice 3 — L'ordre des modificateurs

Quelle est la différence visuelle entre `Modifier.clickable { }.padding(16.dp)` et `Modifier.padding(16.dp).clickable { }` sur un texte ?

```solution-text
Dans le premier cas, clickable s'applique à toute la zone, marge comprise : la zone tactile
(et l'effet visuel du clic) inclut les 16 dp autour du texte.
Dans le second cas, la marge est appliquée d'abord, puis clickable ne couvre que le texte :
la zone tactile est plus petite. On choisit en général la première forme pour une ligne de liste.
```
"""

M4_L3 = r"""
## Naviguer entre écrans

Avec Compose, une application a généralement **une seule activité** et plusieurs **écrans** composables. La bibliothèque **Navigation Compose** (`androidx.navigation:navigation-compose`) gère le passage de l'un à l'autre :

| Élément | Rôle |
|---|---|
| `NavController` | l'objet qui navigue et mémorise la **pile de retour** (*back stack*) |
| `NavHost` | la zone qui affiche l'écran courant et déclare le **graphe** de navigation |
| route | l'identifiant textuel d'une destination, par exemple `"liste"` ou `"detail/a1b2"` |

```kotlin
import androidx.compose.runtime.Composable
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument

object Routes {
    const val LISTE = "liste"
    const val DETAIL = "detail/{tacheId}"
    fun detail(id: String) = "detail/$id"
}

@Composable
fun NavigationTaches() {
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = Routes.LISTE) {
        composable(Routes.LISTE) {
            EcranListe(onOuvrirTache = { id -> navController.navigate(Routes.detail(id)) })
        }
        composable(
            route = Routes.DETAIL,
            arguments = listOf(navArgument("tacheId") { type = NavType.StringType }),
        ) { entree ->
            val id = entree.arguments?.getString("tacheId").orEmpty()
            EcranDetail(tacheId = id, onRetour = { navController.popBackStack() })
        }
    }
}
```

- `rememberNavController()` crée le contrôleur et le conserve.
- `{tacheId}` dans la route déclare un **argument** ; `navArgument` précise son type.
- `navigate(route)` empile un écran ; `popBackStack()` revient au précédent. Le bouton **Retour** du système dépile automatiquement.

Les versions récentes de Navigation Compose proposent aussi une navigation **typée** : chaque destination est une classe annotée `@Serializable` (par exemple `data class Detail(val tacheId: String)`), déclarée avec `composable<Detail> { … }` et lue avec `toRoute<Detail>()`. Le principe reste le même ; seules les routes ne sont plus des chaînes. Consultez la documentation de la version utilisée dans votre projet.

## Bonnes pratiques de navigation

- **Passez des identifiants, pas des objets** : `detail/a1b2` plutôt que l'objet `Tache` entier. L'écran de détail recharge la tâche depuis la source de données ; on évite ainsi des données périmées et des arguments trop volumineux.
- **Ne transmettez pas le `NavController` aux écrans** : donnez-leur des lambdas (`onOuvrirTache`, `onRetour`). Les écrans restent indépendants de la navigation, faciles à prévisualiser et à tester.
- **Contrôlez la pile** quand un retour n'a pas de sens. Après la connexion, l'écran de connexion ne doit plus être accessible avec Retour :

```kotlin
navController.navigate("accueil") {
    popUpTo("connexion") { inclusive = true }   // retire "connexion" de la pile
    launchSingleTop = true                      // évite d'empiler deux fois le même écran
}
```

Un argument **optionnel** s'écrit comme un paramètre d'URL avec une valeur par défaut : route `"recherche?q={q}"` et `navArgument("q") { type = NavType.StringType; defaultValue = "" }`.

## Pourquoi une architecture ?

Si un composable charge lui-même ses données, gère les erreurs et les enregistre, il devient vite illisible, impossible à tester, et il perd tout à chaque rotation. Les recommandations officielles d'architecture Android séparent l'application en **couches** :

| Couche | Contenu | Responsabilité |
|---|---|---|
| Interface (*UI*) | composables + **ViewModel** | afficher l'état et transmettre les actions de l'utilisateur |
| Données (*data*) | **dépôts** (*repositories*) + sources (base locale, réseau) | fournir et enregistrer les données |

C'est le modèle **MVVM** (*Model-View-ViewModel*) : la **vue** (les composables) observe un **ViewModel**, qui prépare l'état à partir du **modèle** (les données).

## Le ViewModel

Un **`ViewModel`** (bibliothèque `androidx.lifecycle`) contient l'état d'un écran et la logique de présentation. Il **survit aux changements de configuration** (rotation) et il est détruit quand l'écran quitte définitivement la pile. Il dispose de `viewModelScope`, une portée de coroutines annulée automatiquement à ce moment-là.

On décrit l'état de l'écran par une **data class immuable**, l'*UiState* :

```kotlin
data class Tache(val id: String, val titre: String, val faite: Boolean)

data class TachesUiState(
    val taches: List<Tache> = emptyList(),
    val saisie: String = "",
    val chargement: Boolean = false,
    val erreur: String? = null,
)
```

Le ViewModel expose cet état sous forme de `StateFlow` en lecture seule (schéma vu au module 3) et propose une fonction par **événement** :

```kotlin
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class TachesViewModel(private val depot: DepotTaches) : ViewModel() {

    private val _uiState = MutableStateFlow(TachesUiState(chargement = true))
    val uiState: StateFlow<TachesUiState> = _uiState.asStateFlow()

    init {
        viewModelScope.launch {
            depot.observerTaches().collect { liste ->
                _uiState.update { it.copy(taches = liste, chargement = false) }
            }
        }
    }

    fun onSaisieChange(texte: String) {
        _uiState.update { it.copy(saisie = texte) }
    }

    fun ajouter() {
        val titre = _uiState.value.saisie.trim()
        if (titre.isEmpty()) return
        _uiState.update { it.copy(saisie = "") }
        viewModelScope.launch { depot.ajouter(titre) }
    }
}
```

Ici, `DepotTaches` est une **interface** (`fun observerTaches(): Flow<List<Tache>>` et `suspend fun ajouter(titre: String)`) que le module 5 implémentera avec Room. Le ViewModel n'a **aucune référence** à un composable, à une Activity ou à un `Context` d'écran : il ne doit pas en avoir, car il leur survit.

Quand l'état provient directement d'un `Flow`, on peut aussi le construire avec `stateIn`, qui transforme un flux froid en `StateFlow` :

```kotlin
val taches: StateFlow<List<Tache>> = depot.observerTaches()
    .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
```

`WhileSubscribed(5_000)` garde la collecte active tant que l'écran observe l'état, et 5 secondes de plus : une rotation (qui interrompt brièvement l'observation) ne relance pas la requête.

Pour un état qui ne peut prendre que quelques formes exclusives, une **sealed interface** est une alternative à la data class : `Chargement`, `Succes(taches)`, `Erreur(message)`.

## Relier le ViewModel à Compose

On sépare un composable « route », qui connaît le ViewModel, d'un écran **sans état** qui reçoit l'état et des lambdas :

```kotlin
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel

@Composable
fun EcranTachesRoute(viewModel: TachesViewModel = viewModel(factory = TachesViewModel.Factory)) {
    val etat by viewModel.uiState.collectAsStateWithLifecycle()
    EcranTaches(
        etat = etat,
        onSaisieChange = viewModel::onSaisieChange,
        onAjouter = viewModel::ajouter,
    )
}

@Composable
fun EcranTaches(
    etat: TachesUiState,
    onSaisieChange: (String) -> Unit,
    onAjouter: () -> Unit,
) {
    // Column, OutlinedTextField, Button, LazyColumn… à partir de etat uniquement
}
```

- `viewModel()` (bibliothèque `lifecycle-viewmodel-compose`) fournit **le même** ViewModel tant que l'écran existe, même après une rotation. Comme `TachesViewModel` prend un paramètre, il faut une **fabrique** (*factory*), présentée au module 5.
- `collectAsStateWithLifecycle()` (bibliothèque `lifecycle-runtime-compose`) convertit le `StateFlow` en état Compose et **suspend la collecte** quand l'application passe en arrière-plan. `collectAsState()` fonctionne aussi, mais continue de collecter en arrière-plan.
- `viewModel::onSaisieChange` est une **référence de fonction** (module 1) : elle évite d'écrire `{ viewModel.onSaisieChange(it) }`.

`EcranTaches` est facile à prévisualiser : il suffit de lui passer un `TachesUiState` d'exemple.

## À retenir

- Navigation Compose : un `NavController` (`rememberNavController`), un `NavHost` avec des routes, `navigate` et `popBackStack`.
- Passez des identifiants entre écrans et des lambdas aux écrans, jamais le `NavController` ; `popUpTo` nettoie la pile.
- MVVM : les composables affichent l'état et envoient des événements ; le ViewModel prépare l'état ; les dépôts fournissent les données.
- Le ViewModel survit à la rotation, expose un `StateFlow<UiState>` immuable et lance ses coroutines dans `viewModelScope`.
- Côté Compose : `collectAsStateWithLifecycle()` et un écran sans état qui reçoit `etat` + lambdas.

## Exercices

### Exercice 1 — Un écran de paramètres

Ajoutez au graphe une destination `"parametres"`, ouverte depuis la liste par une lambda `onOuvrirParametres`, et dont l'écran propose un bouton de retour.

```solution-kotlin
NavHost(navController = navController, startDestination = Routes.LISTE) {
    composable(Routes.LISTE) {
        EcranListe(
            onOuvrirTache = { id -> navController.navigate(Routes.detail(id)) },
            onOuvrirParametres = { navController.navigate("parametres") },
        )
    }
    composable("parametres") {
        EcranParametres(onRetour = { navController.popBackStack() })
    }
    // … destination détail inchangée
}
```

### Exercice 2 — Un ViewModel de compteur

Écrivez `CompteurViewModel` qui expose `valeur: StateFlow<Int>` et propose `incrementer()` et `reinitialiser()`.

```solution-kotlin
class CompteurViewModel : ViewModel() {
    private val _valeur = MutableStateFlow(0)
    val valeur: StateFlow<Int> = _valeur.asStateFlow()

    fun incrementer() = _valeur.update { it + 1 }
    fun reinitialiser() { _valeur.value = 0 }
}

@Composable
fun EcranCompteur(viewModel: CompteurViewModel = viewModel()) {
    val valeur by viewModel.valeur.collectAsStateWithLifecycle()
    Column {
        Text("Valeur : $valeur")
        Button(onClick = viewModel::incrementer) { Text("+1") }
        TextButton(onClick = viewModel::reinitialiser) { Text("Remettre à zéro") }
    }
}
```

Sans paramètre de constructeur, `viewModel()` n'a pas besoin de fabrique. Le compteur survit maintenant à la rotation.

### Exercice 3 — Où placer ce code ?

Pour chaque élément, indiquez s'il appartient au composable, au ViewModel ou au dépôt : (a) la couleur d'une tâche terminée ; (b) refuser un titre vide ; (c) lire les tâches en base ; (d) mémoriser le texte saisi pour qu'il survive à une rotation.

```solution-text
(a) Composable : c'est un choix d'affichage (à partir des couleurs du thème).
(b) ViewModel : c'est une règle de présentation ; le composable se contente d'envoyer l'événement.
(c) Dépôt (couche données) : le ViewModel ne sait pas d'où viennent les données.
(d) ViewModel (champ saisie de l'UiState) ; rememberSaveable conviendrait aussi pour un état
    purement local à l'écran, mais ici la saisie sert à la logique d'ajout du ViewModel.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Données, réseau et publication
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Où stocker les données d'une application ?

| Besoin | Solution | Exemple |
|---|---|---|
| Données structurées, nombreuses, interrogeables | **Room** (base SQLite) | les tâches, les messages, un catalogue |
| Petits réglages clé → valeur | **DataStore** (Preferences) | thème choisi, dernier tri, « ne plus afficher » |
| État temporaire d'un écran | ViewModel, `rememberSaveable` | texte en cours de saisie |

Les données enregistrées avec Room ou DataStore survivent à la fermeture de l'application et au redémarrage du téléphone. Elles sont privées : stockées dans l'espace réservé à l'application.

## Room : trois pièces

**Room** est une bibliothèque Jetpack qui s'appuie sur SQLite, la base de données intégrée à Android. Elle vérifie vos requêtes SQL **à la compilation** et convertit les lignes en objets Kotlin. Elle se compose de trois éléments :

1. l'**entité** (`@Entity`) : une classe qui décrit une table ;
2. le **DAO** (`@Dao`, *Data Access Object*) : une interface qui déclare les opérations ;
3. la **base** (`@Database`) : le point d'accès qui relie le tout.

Room génère le code d'implémentation grâce à un processeur d'annotations exécuté par **KSP** (*Kotlin Symbol Processing*) : dans `app/build.gradle.kts`, on ajoute le plugin KSP, la dépendance `room-runtime` (avec le support des coroutines, fourni selon la version par `room-ktx` ou directement par `room-runtime`) et `ksp(libs.androidx.room.compiler)`.

## L'entité

```kotlin
import androidx.room.ColumnInfo
import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "taches")
data class TacheEntity(
    @PrimaryKey val id: String,
    val titre: String,
    val faite: Boolean,
    @ColumnInfo(name = "cree_le") val creeLe: Long,
)
```

- Chaque propriété devient une colonne ; `@ColumnInfo` permet de choisir son nom.
- La clé primaire est ici un texte : un **identifiant universel unique** généré avec `UUID.randomUUID().toString()`. Contrairement à un entier auto-incrémenté (`@PrimaryKey(autoGenerate = true) val id: Long = 0`), il peut être créé sur le téléphone **sans risque de collision** avec les identifiants d'un autre appareil : c'est utile pour la synchronisation (leçon suivante).
- SQLite n'a pas de type booléen : Room stocke `faite` sous forme d'entier 0 ou 1.

## Le DAO

```kotlin
import androidx.room.*
import kotlinx.coroutines.flow.Flow

@Dao
interface TacheDao {
    @Query("SELECT * FROM taches ORDER BY cree_le")
    fun observerTout(): Flow<List<TacheEntity>>

    @Query("SELECT * FROM taches WHERE id = :id")
    suspend fun trouver(id: String): TacheEntity?

    @Insert
    suspend fun inserer(tache: TacheEntity)

    @Query("UPDATE taches SET faite = :faite WHERE id = :id")
    suspend fun changerEtat(id: String, faite: Boolean)

    @Query("DELETE FROM taches WHERE faite = 1")
    suspend fun supprimerTerminees(): Int
}
```

- Une fonction qui renvoie un **`Flow`** est **observable** : Room réémet la liste à chaque modification de la table. L'écran se met à jour tout seul après un ajout, sans rien recharger.
- Les écritures sont des fonctions **`suspend`** : Room les exécute hors du thread principal. Par défaut, Room **refuse** d'ailleurs toute requête sur le thread principal.
- `:id` dans une requête désigne le paramètre `id` de la fonction : la valeur est **liée** (paramètre de requête), jamais concaténée dans le texte SQL, ce qui protège des injections SQL.
- `@Update`, `@Delete` et `@Upsert` (insérer ou mettre à jour) complètent `@Insert`.

## La base de données

```kotlin
import androidx.room.Database
import androidx.room.RoomDatabase

@Database(entities = [TacheEntity::class], version = 1, exportSchema = false)
abstract class TachesDatabase : RoomDatabase() {
    abstract fun tacheDao(): TacheDao
}
```

On la crée **une seule fois** pour toute l'application (ouvrir une base est coûteux) :

```kotlin
val base = Room.databaseBuilder(
    context.applicationContext,
    TachesDatabase::class.java,
    "taches.db",
).build()
```

Quand la structure change (nouvelle colonne), on **augmente `version`** et on fournit une **migration** qui transforme l'ancienne base sans perdre les données des utilisateurs ; vous en verrez une à la leçon suivante. Il existe une option de migration « destructive » qui efface tout : à réserver au développement. Avec `exportSchema = true` (et un dossier configuré), Room enregistre le schéma de chaque version, ce qui aide à écrire et tester les migrations.

## Le dépôt (*repository*)

Le ViewModel ne parle pas directement au DAO : il passe par un **dépôt**, qui cache l'origine des données et convertit les entités en **modèles** utilisés par l'interface.

```kotlin
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import java.util.UUID

data class Tache(val id: String, val titre: String, val faite: Boolean)

fun TacheEntity.versModele() = Tache(id = id, titre = titre, faite = faite)

interface DepotTaches {
    fun observerTaches(): Flow<List<Tache>>
    suspend fun ajouter(titre: String)
    suspend fun basculer(tache: Tache)
}

class DepotTachesLocal(private val dao: TacheDao) : DepotTaches {
    override fun observerTaches(): Flow<List<Tache>> =
        dao.observerTout().map { liste -> liste.map { it.versModele() } }

    override suspend fun ajouter(titre: String) {
        dao.inserer(
            TacheEntity(
                id = UUID.randomUUID().toString(),
                titre = titre,
                faite = false,
                creeLe = System.currentTimeMillis(),
            )
        )
    }

    override suspend fun basculer(tache: Tache) {
        dao.changerEtat(tache.id, !tache.faite)
    }
}
```

Séparer l'entité (`TacheEntity`, liée à la base) du modèle (`Tache`, utilisé par l'interface) permet de changer l'une sans toucher à l'autre.

## DataStore pour les réglages

**DataStore** (variante *Preferences*) enregistre des paires clé → valeur de façon asynchrone et sûre. Il remplace l'ancien `SharedPreferences`, dont certaines opérations bloquaient le thread principal.

```kotlin
import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(name = "reglages")

class Reglages(private val context: Context) {
    private val masquerTermineesCle = booleanPreferencesKey("masquer_terminees")

    val masquerTerminees: Flow<Boolean> =
        context.dataStore.data.map { prefs -> prefs[masquerTermineesCle] ?: false }

    suspend fun definirMasquerTerminees(valeur: Boolean) {
        context.dataStore.edit { prefs -> prefs[masquerTermineesCle] = valeur }
    }
}
```

- `preferencesDataStore` déclaré **au niveau du fichier** garantit une seule instance par fichier de réglages : en ouvrir deux sur le même fichier provoque une erreur.
- La lecture est un `Flow` (on peut le combiner avec celui de Room dans le ViewModel), l'écriture une fonction `suspend`.
- Pour des objets typés plus riches, la variante *Proto DataStore* utilise un schéma défini à l'avance.

> Ni Room ni DataStore ne chiffrent les données par défaut. Ne stockez pas de mot de passe ; pour un jeton d'authentification, renseignez-vous sur les mécanismes de stockage sécurisé d'Android (Keystore).

## Injection de dépendances : le principe

Le ViewModel a besoin d'un dépôt, qui a besoin d'un DAO, qui a besoin de la base, qui a besoin d'un `Context`. Si chaque classe **créait elle-même** ses dépendances, on ne pourrait ni partager la base, ni remplacer le dépôt par un faux dans un test.

L'**injection de dépendances** (*dependency injection*, DI) consiste à **recevoir** ses dépendances, en général par le constructeur, au lieu de les fabriquer. Un **conteneur** unique construit les objets et les relie :

```kotlin
import android.app.Application
import android.content.Context
import androidx.room.Room

class ConteneurApp(context: Context) {
    private val base: TachesDatabase by lazy {
        Room.databaseBuilder(context, TachesDatabase::class.java, "taches.db").build()
    }
    val depotTaches: DepotTaches by lazy { DepotTachesLocal(base.tacheDao()) }
    val reglages: Reglages by lazy { Reglages(context) }
}

class TachesApplication : Application() {
    lateinit var conteneur: ConteneurApp
        private set

    override fun onCreate() {
        super.onCreate()
        conteneur = ConteneurApp(this)
    }
}
```

La classe `Application` est créée une seule fois, avant toute activité ; on la déclare dans le manifeste avec `android:name=".TachesApplication"` sur l'élément `<application>`. Le ViewModel obtient son dépôt grâce à une **fabrique** :

```kotlin
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory

// Dans la classe TachesViewModel :
companion object {
    val Factory: ViewModelProvider.Factory = viewModelFactory {
        initializer {
            val app = this[ViewModelProvider.AndroidViewModelFactory.APPLICATION_KEY] as TachesApplication
            TachesViewModel(app.conteneur.depotTaches)
        }
    }
}
```

C'est exactement la fabrique utilisée par `viewModel(factory = TachesViewModel.Factory)` à la leçon sur MVVM.

## À retenir

- Room : entité (`@Entity`), DAO (`@Dao`), base (`@Database`) ; le code est généré par KSP.
- Un DAO qui renvoie un `Flow` est observable ; les écritures sont `suspend` et s'exécutent hors du thread principal.
- Les paramètres `:nom` des requêtes sont liés, jamais concaténés ; changer le schéma impose une nouvelle `version` et une migration.
- DataStore Preferences pour les petits réglages : lecture en `Flow`, écriture `suspend`, une instance par fichier.
- Injection de dépendances : chaque classe reçoit ses dépendances ; un conteneur créé dans `Application` les assemble, une fabrique les transmet au ViewModel.

## Exercices

### Exercice 1 — Compter les tâches restantes

Ajoutez au DAO une fonction observable qui renvoie le nombre de tâches non terminées.

```solution-kotlin
@Query("SELECT COUNT(*) FROM taches WHERE faite = 0")
fun observerNombreRestantes(): Flow<Int>
```

Comme elle renvoie un `Flow`, le compteur affiché se mettra à jour automatiquement à chaque modification de la table.

### Exercice 2 — Mémoriser un ordre de tri

Ajoutez à `Reglages` un réglage texte `tri` (valeurs `"date"` ou `"titre"`, `"date"` par défaut), lisible en `Flow<String>` et modifiable.

```solution-kotlin
private val triCle = stringPreferencesKey("tri")

val tri: Flow<String> =
    context.dataStore.data.map { prefs -> prefs[triCle] ?: "date" }

suspend fun definirTri(valeur: String) {
    require(valeur == "date" || valeur == "titre") { "Tri inconnu : $valeur" }
    context.dataStore.edit { prefs -> prefs[triCle] = valeur }
}
```

Une `enum class` (stockée par son `name`) rendrait la valeur encore plus sûre.

### Exercice 3 — Questions de conception

(a) Pourquoi le DAO renvoie-t-il un `Flow` plutôt qu'une simple `List` ? (b) Pourquoi ne pas créer la base dans le ViewModel ? (c) Où placer un test qui vérifie une requête du DAO sur une vraie base ?

```solution-text
(a) Le Flow réémet la liste à chaque modification de la table : l'interface reste à jour sans
    recharger manuellement après un ajout ou une modification.
(b) Un ViewModel est recréé pour chaque nouvel écran : on ouvrirait plusieurs bases, ce qui est
    coûteux et source d'erreurs. La base doit être unique, créée par le conteneur de l'application,
    et le ViewModel ne doit dépendre que d'une interface (DepotTaches) pour rester testable.
(c) Dans src/androidTest (Room a besoin d'Android), avec une base en mémoire créée par
    Room.inMemoryDatabaseBuilder, effacée à la fin du test.
```
"""

M5_L2 = r"""
## Appeler une API

La plupart des applications échangent des données avec un **serveur** via une API HTTP qui renvoie du **JSON**. Il faut :

1. déclarer la permission `INTERNET` dans le manifeste (permission normale, module 3) ;
2. convertir le JSON en objets Kotlin (**sérialisation**) ;
3. effectuer les requêtes avec un **client HTTP** ;
4. gérer les **erreurs** et l'absence de réseau, qui sont fréquentes sur mobile.

> Les versions récentes d'Android bloquent par défaut les connexions HTTP non chiffrées : utilisez des adresses `https://`.

## La sérialisation JSON avec kotlinx.serialization

La bibliothèque officielle **kotlinx.serialization** s'appuie sur un plugin du compilateur Kotlin (à ajouter dans `plugins { }`) et sur l'annotation `@Serializable`.

```kotlin
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import kotlinx.serialization.decodeFromString
import kotlinx.serialization.encodeToString

@Serializable
data class TacheDto(
    val id: String,
    val titre: String,
    @SerialName("done") val faite: Boolean,
    val creeLe: Long,
)

val json = Json { ignoreUnknownKeys = true }

fun main() {
    val dto = TacheDto("a1", "Lire", faite = false, creeLe = 0)
    val texte = json.encodeToString(dto)
    println(texte)   // {"id":"a1","titre":"Lire","done":false,"creeLe":0}
    val relu = json.decodeFromString<TacheDto>(
        "{\"id\":\"b2\",\"titre\":\"Courir\",\"done\":true,\"creeLe\":5,\"auteur\":\"Zoé\"}"
    )
    println(relu.faite)   // true
}
```

- `@SerialName("done")` relie la propriété `faite` au champ JSON `done` choisi par le serveur.
- `ignoreUnknownKeys = true` ignore les champs que votre classe ne connaît pas (ici `auteur`) : sans cette option, le décodage échoue, et le serveur ne pourrait plus ajouter de champ sans casser l'application.
- Le JSON mal formé ou incomplet provoque une `SerializationException`.

Les classes qui reflètent le format du serveur s'appellent des **DTO** (*Data Transfer Objects*). Gardez-les séparées des entités Room et des modèles d'interface : chacun évolue à son rythme, et des fonctions de conversion (`versEntite()`, `versDto()`) font le lien.

## Le client HTTP : Retrofit

**Retrofit** (bibliothèque open source très répandue sur Android) transforme une **interface annotée** en client HTTP. Avec des fonctions `suspend`, l'appel est main-safe.

```kotlin
import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.PUT
import retrofit2.http.Path

interface ServiceTaches {
    @GET("taches")
    suspend fun lister(): List<TacheDto>

    @PUT("taches/{id}")
    suspend fun enregistrer(@Path("id") id: String, @Body tache: TacheDto): TacheDto
}
```

On construit le client une seule fois (dans le conteneur), avec un **convertisseur** kotlinx.serialization :

```kotlin
import okhttp3.MediaType.Companion.toMediaType
import retrofit2.Retrofit
import retrofit2.converter.kotlinx.serialization.asConverterFactory

val retrofit = Retrofit.Builder()
    .baseUrl("https://api.exemple.fr/")   // adresse fictive ; elle doit se terminer par « / »
    .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
    .build()

val service: ServiceTaches = retrofit.create(ServiceTaches::class.java)
```

Le convertisseur est fourni par une dépendance dédiée ; selon la version utilisée, son nom de paquet peut différer : suivez la documentation de Retrofit.

**Ktor Client**, développé par JetBrains, est une alternative écrite en Kotlin et utilisable en Kotlin Multiplatform. Les principes sont les mêmes : un client unique, des fonctions `suspend`, un plugin de sérialisation JSON.

> Ne placez jamais de clé d'API secrète dans le code de l'application : un fichier APK peut être décompilé. Les secrets restent sur votre serveur.

## Les erreurs réseau

| Exception | Cause typique | Message pour l'utilisateur |
|---|---|---|
| `java.io.IOException` | pas de réseau, délai dépassé, serveur injoignable | « Vous êtes hors ligne. » |
| `retrofit2.HttpException` | réponse HTTP d'erreur (404, 500…) ; `e.code()` donne le statut | « Le serveur a rencontré un problème. » |
| `SerializationException` | JSON inattendu | « Réponse invalide du serveur. » |

```kotlin
suspend fun chargerTaches(service: ServiceTaches): Result<List<TacheDto>> =
    try {
        Result.success(service.lister())
    } catch (e: java.io.IOException) {
        Result.failure(e)
    } catch (e: retrofit2.HttpException) {
        Result.failure(e)
    }
```

On capture des exceptions **précises** : une `CancellationException` (annulation de la coroutine, module 3) n'est pas interceptée et peut se propager normalement. Le ViewModel transforme ensuite l'échec en message lisible dans son `UiState` ; ne montrez jamais une pile d'appels à l'utilisateur.

## Hors ligne d'abord : la base comme source de vérité

Sur mobile, le réseau est **intermittent** : métro, avion, zone blanche. L'approche recommandée, dite *offline-first*, repose sur une règle simple : **l'interface lit uniquement la base locale**, qui est la **source unique de vérité**. Le réseau ne sert qu'à mettre la base à jour.

```text
Écran  ←  ViewModel  ←  Dépôt  ←  Room (source de vérité)
                          ↕
                     API distante
```

- **Lecture** : l'écran observe le `Flow` de Room ; il affiche immédiatement les données en cache, même sans réseau.
- **Rafraîchissement** : le dépôt récupère les données distantes et les **enregistre** dans Room (`@Upsert`) ; le `Flow` réémet, l'écran se met à jour tout seul.
- **Écriture** : une modification locale est enregistrée dans Room **immédiatement**, avec un indicateur « à synchroniser » ; elle est envoyée au serveur dès que possible.

Pour cet indicateur, on ajoute une colonne à l'entité de la leçon précédente. La structure de la base change : il faut une **migration**.

```kotlin
@Entity(tableName = "taches")
data class TacheEntity(
    @PrimaryKey val id: String,
    val titre: String,
    val faite: Boolean,
    @ColumnInfo(name = "cree_le") val creeLe: Long,
    @ColumnInfo(name = "a_synchroniser", defaultValue = "1") val aSynchroniser: Boolean = true,
)

val MIGRATION_1_2 = object : Migration(1, 2) {
    override fun migrate(db: SupportSQLiteDatabase) {
        db.execSQL("ALTER TABLE taches ADD COLUMN a_synchroniser INTEGER NOT NULL DEFAULT 1")
    }
}
// @Database(…, version = 2, …) et Room.databaseBuilder(…).addMigrations(MIGRATION_1_2).build()
```

Le `defaultValue = "1"` de l'entité doit correspondre au `DEFAULT 1` de la migration : après une migration, Room vérifie que la table obtenue correspond exactement à l'entité, et signale toute différence.

La synchronisation suit alors deux étapes : **envoyer** les modifications en attente, puis **récupérer** l'état du serveur. Le mini-projet de la leçon suivante l'implémente entièrement. Deux limites à connaître :

- en cas de modification de la même tâche sur deux appareils, la stratégie la plus simple est « **la dernière écriture l'emporte** » ; des applications plus exigeantes comparent des dates de modification ou des numéros de version ;
- pour synchroniser **en arrière-plan**, même application fermée, Android propose la bibliothèque **WorkManager**, qui exécute une tâche différée en respectant des contraintes (réseau disponible, par exemple) et la relance en cas d'échec.

> Inutile de tester la connexion avant d'appeler le réseau : elle peut tomber entre le test et l'appel. Essayez, et traitez l'échec.

## Hilt : l'injection de dépendances automatisée (aperçu)

Le conteneur écrit à la main dans la leçon précédente fonctionne bien pour une petite application. Sur un projet plus grand, **Hilt** (bibliothèque de Google, construite sur Dagger) génère ce conteneur à partir d'annotations :

| Annotation | Rôle |
|---|---|
| `@HiltAndroidApp` | sur la classe `Application` : point de départ de Hilt |
| `@AndroidEntryPoint` | sur une Activity : Hilt peut y injecter des dépendances |
| `@HiltViewModel` + `@Inject constructor` | ViewModel dont Hilt fournit les paramètres |
| `@Module` + `@InstallIn(SingletonComponent::class)` | module qui explique comment créer des objets (base, Retrofit) |
| `@Provides`, `@Binds`, `@Singleton` | fournir un objet, associer une interface à son implémentation, instance unique |

```kotlin
@HiltViewModel
class TachesViewModel @Inject constructor(
    private val depot: DepotTaches,
) : ViewModel() { /* … */ }

@Module
@InstallIn(SingletonComponent::class)
object ModuleDonnees {
    @Provides
    @Singleton
    fun base(@ApplicationContext context: Context): TachesDatabase =
        Room.databaseBuilder(context, TachesDatabase::class.java, "taches.db").build()

    @Provides
    fun depot(base: TachesDatabase): DepotTaches = DepotTachesLocal(base.tacheDao())
}
```

Dans Compose, le ViewModel s'obtient alors avec `hiltViewModel()` (fournie par une bibliothèque d'intégration Hilt), sans fabrique écrite à la main. Hilt demande un plugin Gradle et KSP : suivez le guide officiel pour l'installer. Le mini-projet garde le conteneur manuel, plus simple à comprendre ; le principe (recevoir ses dépendances par le constructeur) est identique.

## À retenir

- Permission `INTERNET`, adresses `https://` ; kotlinx.serialization convertit le JSON avec `@Serializable`, `@SerialName` et `ignoreUnknownKeys`.
- Retrofit transforme une interface annotée (`@GET`, `@PUT`, `@Path`, `@Body`) en client ; ses fonctions `suspend` sont main-safe.
- Capturez des exceptions précises (`IOException`, `HttpException`) et transformez-les en messages clairs ; jamais de secret dans l'application.
- *Offline-first* : l'interface lit la base locale (source de vérité) ; le réseau ne fait que la mettre à jour ; les écritures locales sont marquées « à synchroniser ».
- Changer une entité impose une migration ; Hilt automatise l'injection avec `@HiltViewModel`, `@Inject` et des modules.

## Exercices

### Exercice 1 — Des DTO aux entités

Écrivez les deux fonctions de conversion `TacheDto.versEntite()` (une tâche venant du serveur n'est pas à synchroniser) et `TacheEntity.versDto()`.

```solution-kotlin
fun TacheDto.versEntite() = TacheEntity(
    id = id,
    titre = titre,
    faite = faite,
    creeLe = creeLe,
    aSynchroniser = false,
)

fun TacheEntity.versDto() = TacheDto(id = id, titre = titre, faite = faite, creeLe = creeLe)
```

### Exercice 2 — Un message pour chaque erreur

Écrivez `messagePour(e: Throwable): String` qui renvoie un message adapté : hors ligne pour une `IOException`, « Tâche introuvable » pour une `HttpException` de code 404, « Erreur du serveur (code) » pour les autres codes HTTP, et un message générique sinon.

```solution-kotlin
import java.io.IOException
import retrofit2.HttpException

fun messagePour(e: Throwable): String = when (e) {
    is IOException -> "Vous êtes hors ligne. Réessayez plus tard."
    is HttpException -> if (e.code() == 404) "Tâche introuvable" else "Erreur du serveur (${e.code()})"
    else -> "Une erreur inattendue est survenue."
}
```

### Exercice 3 — Justifier l'approche hors ligne

Un collègue propose d'afficher directement la réponse de l'API à l'écran, sans passer par Room. Donnez deux inconvénients.

```solution-text
1. Sans réseau, l'écran est vide : l'utilisateur ne voit même pas les données déjà chargées la veille.
2. Les modifications faites hors ligne sont perdues (ou refusées), faute d'endroit où les conserver
   en attendant le retour du réseau.
On peut ajouter : chaque ouverture d'écran relance une requête (lenteur, consommation de données),
et deux sources de vérité (mémoire et serveur) finissent par afficher des informations incohérentes.
```
"""

M5_L3 = r"""
## Le projet

Vous allez assembler une application **« Mes tâches »** qui mobilise toute la formation :

- une liste de tâches affichée avec **Compose** et **Material 3** ;
- un **ViewModel** qui expose un `StateFlow<TachesUiState>` ;
- un stockage local **Room**, source de vérité ;
- une **synchronisation** avec une API **fictive** qui simule la latence et les coupures réseau ;
- des **tests** du ViewModel, puis la préparation de la **publication**.

Partez d'un projet *Empty Activity* (Compose) avec le package `fr.exemple.taches`, et ajoutez les dépendances Room (avec KSP), `lifecycle-viewmodel-compose`, `lifecycle-runtime-compose`, `kotlinx-serialization-json` et, pour les tests, `kotlinx-coroutines-test`. Les imports sont omis pour garder le code lisible : Android Studio les propose (raccourci Alt+Entrée sous Windows et Linux).

## 1. Les données locales

`data/Donnees.kt` reprend l'entité avec sa colonne de synchronisation (base neuve en `version = 1`) :

```kotlin
@Entity(tableName = "taches")
data class TacheEntity(
    @PrimaryKey val id: String,
    val titre: String,
    val faite: Boolean,
    @ColumnInfo(name = "cree_le") val creeLe: Long,
    @ColumnInfo(name = "a_synchroniser") val aSynchroniser: Boolean,
)

@Dao
interface TacheDao {
    @Query("SELECT * FROM taches ORDER BY cree_le")
    fun observerTout(): Flow<List<TacheEntity>>

    @Query("SELECT * FROM taches WHERE a_synchroniser = 1")
    suspend fun enAttente(): List<TacheEntity>

    @Upsert
    suspend fun enregistrer(taches: List<TacheEntity>)

    @Query("UPDATE taches SET faite = :faite, a_synchroniser = 1 WHERE id = :id")
    suspend fun changerEtat(id: String, faite: Boolean)

    @Query("UPDATE taches SET a_synchroniser = 0 WHERE id IN (:ids)")
    suspend fun marquerSynchronisees(ids: List<String>)
}

@Database(entities = [TacheEntity::class], version = 1, exportSchema = false)
abstract class TachesDatabase : RoomDatabase() {
    abstract fun tacheDao(): TacheDao
}
```

## 2. L'API fictive

`data/Api.kt` définit le contrat de l'API et une implémentation **en mémoire** qui imite un serveur : une latence, et un échec aléatoire pour simuler les coupures. Une vraie implémentation Retrofit respecterait la même interface.

```kotlin
@Serializable
data class TacheDto(val id: String, val titre: String, val faite: Boolean, val creeLe: Long)

interface ApiTaches {
    suspend fun recuperer(): List<TacheDto>
    suspend fun envoyer(taches: List<TacheDto>)
}

class FausseApiTaches(
    private val latenceMs: Long = 800,
    private val tauxEchec: Double = 0.3,
) : ApiTaches {
    private val verrou = Mutex()
    private val serveur = mutableMapOf(
        "exemple-1" to TacheDto("exemple-1", "Découvrir l'application", faite = false, creeLe = 0),
    )

    override suspend fun recuperer(): List<TacheDto> {
        simulerReseau()
        return verrou.withLock { serveur.values.toList() }
    }

    override suspend fun envoyer(taches: List<TacheDto>) {
        simulerReseau()
        verrou.withLock { taches.forEach { serveur[it.id] = it } }
    }

    private suspend fun simulerReseau() {
        delay(latenceMs)
        if (Random.nextDouble() < tauxEchec) throw IOException("Serveur injoignable")
    }
}
```

Le `Mutex` (verrou de coroutines) protège la table du « serveur » si deux synchronisations se chevauchent.

## 3. Le dépôt synchronisé

`data/DepotTaches.kt` applique l'approche *offline-first* : l'écran lit Room, les écritures sont locales et marquées, `synchroniser()` envoie puis récupère.

```kotlin
data class Tache(val id: String, val titre: String, val faite: Boolean, val enAttente: Boolean)

fun TacheEntity.versModele() = Tache(id, titre, faite, enAttente = aSynchroniser)
fun TacheEntity.versDto() = TacheDto(id, titre, faite, creeLe)
fun TacheDto.versEntite() = TacheEntity(id, titre, faite, creeLe, aSynchroniser = false)

interface DepotTaches {
    fun observerTaches(): Flow<List<Tache>>
    suspend fun ajouter(titre: String)
    suspend fun basculer(tache: Tache)
    suspend fun synchroniser(): Result<Unit>
}

class DepotTachesSynchronise(private val dao: TacheDao, private val api: ApiTaches) : DepotTaches {
    override fun observerTaches() = dao.observerTout().map { liste -> liste.map { it.versModele() } }

    override suspend fun ajouter(titre: String) = dao.enregistrer(
        listOf(TacheEntity(UUID.randomUUID().toString(), titre, false, System.currentTimeMillis(), true))
    )

    override suspend fun basculer(tache: Tache) = dao.changerEtat(tache.id, !tache.faite)

    override suspend fun synchroniser(): Result<Unit> = try {
        val enAttente = dao.enAttente()
        if (enAttente.isNotEmpty()) {
            api.envoyer(enAttente.map { it.versDto() })
            dao.marquerSynchronisees(enAttente.map { it.id })
        }
        val encoreLocales = dao.enAttente().map { it.id }.toSet()
        val distantes = api.recuperer().filter { it.id !in encoreLocales }
        dao.enregistrer(distantes.map { it.versEntite() })
        Result.success(Unit)
    } catch (e: IOException) {
        Result.failure(e)
    }
}
```

Les tâches modifiées localement **pendant** la synchronisation ne sont pas écrasées par la version du serveur : elles seront envoyées au prochain passage.

## 4. Le conteneur et l'Application

```kotlin
class ConteneurApp(context: Context) {
    private val base by lazy {
        Room.databaseBuilder(context, TachesDatabase::class.java, "taches.db").build()
    }
    val depotTaches: DepotTaches by lazy { DepotTachesSynchronise(base.tacheDao(), FausseApiTaches()) }
}

class TachesApplication : Application() {
    lateinit var conteneur: ConteneurApp
        private set

    override fun onCreate() {
        super.onCreate()
        conteneur = ConteneurApp(this)
    }
}
```

N'oubliez pas `android:name=".TachesApplication"` dans le manifeste.

## 5. Le ViewModel

```kotlin
data class TachesUiState(
    val taches: List<Tache> = emptyList(),
    val saisie: String = "",
    val synchronisation: Boolean = false,
    val message: String? = null,
)

class TachesViewModel(private val depot: DepotTaches) : ViewModel() {
    private val saisie = MutableStateFlow("")
    private val synchronisation = MutableStateFlow(false)
    private val message = MutableStateFlow<String?>(null)

    val uiState: StateFlow<TachesUiState> =
        combine(depot.observerTaches(), saisie, synchronisation, message) { taches, s, sync, msg ->
            TachesUiState(taches, s, sync, msg)
        }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), TachesUiState())

    init { synchroniser() }

    fun onSaisieChange(texte: String) { saisie.value = texte }

    fun ajouter() {
        val titre = saisie.value.trim()
        if (titre.isEmpty()) return
        saisie.value = ""
        viewModelScope.launch { depot.ajouter(titre); synchroniser() }
    }

    fun basculer(tache: Tache) {
        viewModelScope.launch { depot.basculer(tache); synchroniser() }
    }

    fun synchroniser() {
        if (synchronisation.value) return   // une synchronisation à la fois
        synchronisation.value = true
        viewModelScope.launch {
            depot.synchroniser()
                .onSuccess { message.value = null }
                .onFailure { message.value = "Hors ligne : vos modifications seront envoyées plus tard." }
            synchronisation.value = false
        }
    }

    fun messageAffiche() { message.value = null }

    companion object {
        val Factory: ViewModelProvider.Factory = viewModelFactory {
            initializer {
                val app = this[ViewModelProvider.AndroidViewModelFactory.APPLICATION_KEY] as TachesApplication
                TachesViewModel(app.conteneur.depotTaches)
            }
        }
    }
}
```

`combine` fusionne quatre flux en un seul état : chaque changement (base, saisie, synchronisation, message) produit un nouveau `TachesUiState`.

## 6. L'écran

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun EcranTaches(
    etat: TachesUiState,
    onSaisieChange: (String) -> Unit,
    onAjouter: () -> Unit,
    onBasculer: (Tache) -> Unit,
    onSynchroniser: () -> Unit,
    onMessageAffiche: () -> Unit,
) {
    val snackbar = remember { SnackbarHostState() }
    LaunchedEffect(etat.message) {
        etat.message?.let { snackbar.showSnackbar(it); onMessageAffiche() }
    }
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Mes tâches") },
                actions = {
                    IconButton(onClick = onSynchroniser, enabled = !etat.synchronisation) {
                        Icon(Icons.Filled.Refresh, contentDescription = "Synchroniser")
                    }
                },
            )
        },
        snackbarHost = { SnackbarHost(snackbar) },
    ) { innerPadding ->
        Column(Modifier.padding(innerPadding).fillMaxSize()) {
            if (etat.synchronisation) LinearProgressIndicator(modifier = Modifier.fillMaxWidth())
            Row(
                modifier = Modifier.fillMaxWidth().padding(16.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(8.dp),
            ) {
                OutlinedTextField(
                    value = etat.saisie,
                    onValueChange = onSaisieChange,
                    label = { Text("Nouvelle tâche") },
                    singleLine = true,
                    modifier = Modifier.weight(1f),
                )
                Button(onClick = onAjouter, enabled = etat.saisie.isNotBlank()) { Text("Ajouter") }
            }
            LazyColumn {
                items(etat.taches, key = { it.id }) { tache ->
                    Row(
                        modifier = Modifier.fillMaxWidth().clickable { onBasculer(tache) }
                            .padding(horizontal = 16.dp, vertical = 4.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Checkbox(checked = tache.faite, onCheckedChange = { onBasculer(tache) })
                        Text(
                            tache.titre,
                            modifier = Modifier.weight(1f),
                            textDecoration = if (tache.faite) TextDecoration.LineThrough else null,
                        )
                        if (tache.enAttente) Text("en attente", style = MaterialTheme.typography.labelSmall)
                    }
                }
            }
        }
    }
}

@Composable
fun TachesApp(viewModel: TachesViewModel = viewModel(factory = TachesViewModel.Factory)) {
    val etat by viewModel.uiState.collectAsStateWithLifecycle()
    EcranTaches(
        etat, viewModel::onSaisieChange, viewModel::ajouter,
        viewModel::basculer, viewModel::synchroniser, viewModel::messageAffiche,
    )
}
```

Dans `MainActivity.onCreate` : `setContent { TachesTheme { TachesApp() } }`.

**À vérifier sur l'émulateur** : ajoutez des tâches, cochez-les, tournez l'écran (rien n'est perdu), fermez et rouvrez l'application (les tâches sont en base). Avec 30 % d'échecs simulés, le message « Hors ligne » apparaît de temps en temps et la mention « en attente » disparaît à la synchronisation suivante.

## 7. Tester le ViewModel

Dans `src/test`, un faux dépôt en mémoire remplace Room et l'API. `Dispatchers.setMain` substitue au thread principal Android, absent sur la JVM, un dispatcher de test (API marquée expérimentale, d'où `@OptIn`).

```kotlin
class FauxDepot(var echec: Boolean = false) : DepotTaches {
    private val donnees = MutableStateFlow<List<Tache>>(emptyList())
    override fun observerTaches(): Flow<List<Tache>> = donnees
    override suspend fun ajouter(titre: String) =
        donnees.update { it + Tache("t${it.size}", titre, faite = false, enAttente = true) }
    override suspend fun basculer(tache: Tache) =
        donnees.update { l -> l.map { if (it.id == tache.id) it.copy(faite = !it.faite) else it } }
    override suspend fun synchroniser(): Result<Unit> =
        if (echec) Result.failure(IOException("hors ligne")) else Result.success(Unit)
}

@OptIn(ExperimentalCoroutinesApi::class)
class TachesViewModelTest {
    @Before fun avant() = Dispatchers.setMain(UnconfinedTestDispatcher())
    @After fun apres() = Dispatchers.resetMain()

    @Test
    fun `ajouter affiche la tâche et vide la saisie`() = runTest {
        val vm = TachesViewModel(FauxDepot())
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        vm.onSaisieChange("Réviser Kotlin")
        vm.ajouter()
        assertEquals(listOf("Réviser Kotlin"), vm.uiState.value.taches.map { it.titre })
        assertEquals("", vm.uiState.value.saisie)
    }

    @Test
    fun `un échec de synchronisation affiche un message`() = runTest {
        val vm = TachesViewModel(FauxDepot(echec = true))
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        assertNotNull(vm.uiState.value.message)
    }
}
```

Le collecteur lancé dans `backgroundScope` active le `stateIn(WhileSubscribed)` ; il est annulé automatiquement à la fin du test.

## 8. Préparer la publication

1. **Version** : augmentez `versionCode` (entier, à chaque envoi) et `versionName` dans `app/build.gradle.kts`.
2. **Build de release** : `isMinifyEnabled = true` active R8, qui réduit et optimise le code ; testez la version release, car R8 peut retirer une classe utilisée par réflexion (règles dans `proguard-rules.pro`).
3. **Signature** : toute application doit être signée. *Build > Generate Signed App Bundle / APK* crée une **clé d'importation** dans un fichier *keystore*. Sauvegardez-le en lieu sûr et ne le commitez jamais, pas plus que ses mots de passe (variables d'environnement ou fichier local ignoré par Git).
4. **Format** : Google Play attend un **Android App Bundle** (`.aab`) ; avec la **signature d'application Play**, Google conserve la clé de signature finale et vous signez vos envois avec la clé d'importation.
5. **Play Console** : créez un compte développeur (des frais d'inscription s'appliquent ; consultez la page officielle), créez l'application, puis remplissez la fiche (description, captures, icône), la classification du contenu, la section **sécurité des données** et une **politique de confidentialité**.
6. **Tests puis production** : publiez d'abord sur un canal de **test interne** ou **fermé**. Certains comptes récents doivent mener un test fermé avant la production ; les règles évoluent, vérifiez-les dans la Play Console.

## À retenir

- Room est la source de vérité ; l'interface ne lit que la base, la synchronisation la met à jour.
- Les écritures locales sont immédiates et marquées « à synchroniser » ; l'envoi précède la récupération.
- Le ViewModel combine plusieurs flux en un `UiState` ; l'écran reste sans état.
- Un faux dépôt et un dispatcher de test suffisent à tester le ViewModel sur la JVM.
- Publication : `versionCode`, build release avec R8, clé d'importation protégée, App Bundle, fiche et test dans la Play Console.

## Pour aller plus loin

- Ajoutez la **suppression** d'une tâche : il faut la propager au serveur (une colonne `supprimee` évite de perdre l'information avant la synchronisation).
- Ajoutez un écran de **détail** avec Navigation Compose, en passant l'identifiant de la tâche.
- Mémorisez « masquer les tâches terminées » avec **DataStore** et combinez ce réglage dans le ViewModel.
- Remplacez `FausseApiTaches` par une implémentation **Retrofit** et planifiez la synchronisation avec **WorkManager**.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Pourquoi ne faut-il pas effectuer un appel réseau bloquant sur le thread principal d'Android ?", None,
     ["Le réseau y est désactivé", "Le code ne compile pas", "Les coroutines y sont interdites", "L'interface se fige et le système peut proposer de fermer l'application"], [3],
     "Le thread principal dessine l'interface et traite les interactions. Le bloquer fige l'écran ; au-delà de quelques secondes, Android affiche le message « L'application ne répond pas » (ANR)."),
    ("single", "Depuis où peut-on appeler une fonction marquée suspend ?", None,
     ["De n'importe quelle fonction", "Uniquement depuis main", "Depuis une coroutine ou une autre fonction suspend", "Uniquement depuis un thread d'arrière-plan"], [2],
     "Une fonction suspend peut se suspendre : elle a besoin d'un contexte de coroutine. On l'appelle donc depuis une coroutine (lancée par launch, async, runBlocking…) ou depuis une autre fonction suspend."),
    ("single", "Qu'affiche ce programme ?", "fun main() = runBlocking {\n    launch { delay(100); println(\"X\") }\n    println(\"Y\")\n}",
     ["Y puis X", "X puis Y", "Seulement Y", "Seulement X"], [0],
     "launch rend la main immédiatement : Y s'affiche d'abord. runBlocking attend ensuite la fin de sa coroutine fille, qui affiche X après 100 ms."),
    ("multiple", "Quelles affirmations sur async sont exactes ?", None,
     ["async renvoie un Deferred dont on obtient le résultat avec await()", "Deux async lancés l'un après l'autre progressent en même temps (leurs attentes se chevauchent)", "async bloque le thread jusqu'à la fin du calcul", "Il faut une portée de coroutines, par exemple coroutineScope, pour appeler async"], [0, 1, 3],
     "async démarre une coroutine et renvoie immédiatement un Deferred ; await() suspend (sans bloquer) jusqu'au résultat. C'est une extension de CoroutineScope : il faut une portée, comme coroutineScope ou viewModelScope."),
    ("single", "Quel dispatcher convient pour trier une très grande liste en mémoire ?", None,
     ["Dispatchers.Main", "Dispatchers.IO", "Dispatchers.Default", "Aucun : un tri est toujours instantané"], [2],
     "Dispatchers.Default est conçu pour les calculs qui occupent le processeur. IO sert aux attentes d'entrées/sorties et Main à l'interface."),
    ("true_false", "Dans une application Android, GlobalScope est la portée recommandée pour lancer les coroutines d'un écran.", None,
     ["Vrai", "Faux"], [1],
     "GlobalScope n'est rattachée à aucun cycle de vie : ses coroutines continuent après la disparition de l'écran et échappent à la concurrence structurée. On utilise viewModelScope, lifecycleScope ou les portées de Compose."),
    ("single", "Que se passe-t-il quand on collecte deux fois le même Flow construit avec flow { … } ?", None,
     ["La seconde collecte reçoit seulement la dernière valeur", "La seconde collecte échoue", "Les deux collectes se partagent les valeurs", "Le bloc flow est réexécuté depuis le début pour chaque collecte"], [3],
     "Un flow construit avec flow { } est froid : il ne s'exécute que lorsqu'on le collecte, et chaque collecte relance son bloc depuis le début."),
    ("multiple", "Quelles affirmations sur StateFlow sont exactes ?", None,
     ["Il possède toujours une valeur, accessible par .value", "Un nouveau collecteur reçoit immédiatement la valeur courante", "Il réémet une valeur identique à la précédente", "Sa collecte ne se termine pas d'elle-même"], [0, 1, 3],
     "Un StateFlow a toujours une valeur et la transmet immédiatement à tout nouveau collecteur. Il ignore une valeur égale à la précédente, et comme il est chaud, collect ne se termine jamais seul : il faut annuler la coroutine."),
    ("single", "Où placer un test unitaire qui vérifie la logique d'un ViewModel sans appareil ?", None,
     ["src/main", "src/androidTest", "src/test", "res/test"], [2],
     "src/test contient les tests locaux, exécutés sur la JVM de votre ordinateur, rapides et sans appareil. src/androidTest est réservé aux tests qui ont besoin d'Android (émulateur ou téléphone)."),
    ("multiple", "Quelles permissions faut-il, en plus de leur déclaration dans le manifeste, demander à l'utilisateur pendant l'exécution ?", None,
     ["INTERNET", "CAMERA", "ACCESS_FINE_LOCATION (localisation précise)", "RECORD_AUDIO (micro)"], [1, 2, 3],
     "Caméra, localisation et micro sont des permissions dangereuses : l'utilisateur doit les accorder à l'exécution et peut les refuser. INTERNET est une permission normale, accordée à l'installation."),
]

QUIZ_M4 = [
    ("single", "Que signifie le caractère « déclaratif » de Jetpack Compose ?", None,
     ["On décrit l'interface pour un état donné, et Compose la met à jour quand l'état change", "On modifie chaque élément à la main avec des setters", "L'interface est décrite en XML", "L'interface ne peut pas changer après son affichage"], [0],
     "Avec Compose, l'interface est une fonction de l'état : on décrit le résultat attendu, et la recomposition met l'écran à jour automatiquement quand l'état observé change."),
    ("single", "Pourquoi ce compteur reste-t-il bloqué à 0 ?", "@Composable\nfun Compteur() {\n    var n by mutableStateOf(0)\n    Button(onClick = { n++ }) { Text(\"$n\") }\n}",
     ["Il manque @Preview", "Il faut écrire n.value++", "Sans remember, l'état est recréé à 0 à chaque recomposition", "Button ne peut pas contenir de Text"], [2],
     "Le clic modifie bien l'état et déclenche une recomposition, mais la fonction réexécutée recrée un nouvel état valant 0. remember { mutableStateOf(0) } conserve le même objet d'une recomposition à l'autre."),
    ("single", "Quel outil conserve un petit état d'interface (un texte saisi) lors d'une rotation de l'écran ?", None,
     ["remember", "LaunchedEffect", "Modifier.padding", "rememberSaveable"], [3],
     "remember conserve l'état tant que le composable reste à l'écran, mais la rotation recrée l'activité. rememberSaveable sauvegarde la valeur et la restaure après la recréation."),
    ("multiple", "Quelles affirmations décrivent l'état remonté (state hoisting) ?", None,
     ["Le composable reçoit la valeur en paramètre", "Il signale les changements par une lambda comme onValueChange", "Il crée lui-même son état avec remember", "Il devient plus facile à réutiliser et à tester"], [0, 1, 3],
     "Remonter l'état, c'est remplacer l'état interne par une valeur et un événement : l'état descend, les événements remontent. Le composable, sans état, est réutilisable, prévisualisable et testable."),
    ("single", "Pourquoi utiliser LazyColumn plutôt que Column pour afficher 1 000 contacts ?", None,
     ["Column ne peut pas défiler", "LazyColumn trie automatiquement les éléments", "LazyColumn ne compose que les éléments visibles", "Column est obsolète"], [2],
     "Une Column compose tous ses enfants, même hors écran. LazyColumn ne compose que les éléments visibles et les recycle au défilement, ce qui reste rapide pour de longues listes."),
    ("single", "À quoi sert le paramètre key = { it.id } dans items(…) d'une LazyColumn ?", None,
     ["À trier la liste", "À donner à chaque élément une identité stable quand la liste change", "À filtrer les doublons", "À rendre les éléments cliquables"], [1],
     "La clé permet à Compose de reconnaître un élément même s'il change de position (ajout, suppression, tri), et donc de conserver son état et d'animer correctement les changements."),
    ("true_false", "Modifier.padding(16.dp).background(Color.Gray) et Modifier.background(Color.Gray).padding(16.dp) donnent le même résultat visuel.", None,
     ["Vrai", "Faux"], [1],
     "L'ordre des modificateurs compte : avec background puis padding, le fond couvre aussi la marge ; avec padding puis background, la marge reste transparente et le fond ne couvre que le contenu."),
    ("single", "Quelle bonne pratique s'applique à la navigation entre une liste et un écran de détail ?", None,
     ["Passer l'objet Tache complet dans la route", "Donner le NavController à chaque composable", "Créer une Activity par écran", "Passer l'identifiant de la tâche et la recharger dans l'écran de détail"], [3],
     "On passe un identifiant léger dans la route ; l'écran de détail relit la tâche depuis la source de données, ce qui évite des données périmées. Les écrans reçoivent des lambdas plutôt que le NavController."),
    ("multiple", "Quelles affirmations sur le ViewModel sont exactes ?", None,
     ["Il survit à une rotation de l'écran", "Ses coroutines se lancent dans viewModelScope, annulée à sa destruction", "Il doit garder une référence vers l'Activity pour mettre à jour l'écran", "Il expose généralement un StateFlow en lecture seule"], [0, 1, 3],
     "Le ViewModel survit aux changements de configuration, possède viewModelScope et expose un état observable. Il ne doit jamais référencer une Activity ou un composable, car il leur survit : ce serait une fuite de mémoire."),
    ("single", "Que fait collectAsStateWithLifecycle() appelé sur le StateFlow d'un ViewModel ?", None,
     ["Il convertit le flux en état Compose et suspend la collecte quand l'application est en arrière-plan", "Il enregistre l'état dans la base de données", "Il crée un nouveau ViewModel", "Il force une recomposition toutes les secondes"], [0],
     "collectAsStateWithLifecycle transforme le StateFlow en State lisible par Compose (chaque nouvelle valeur déclenche une recomposition) et arrête de collecter quand le cycle de vie passe sous l'état STARTED, ce qui économise des ressources."),
]

QUIZ_M5 = [
    ("single", "Quels sont les trois éléments principaux de Room ?", None,
     ["Activity, Fragment, View", "Retrofit, OkHttp, JSON", "ViewModel, StateFlow, UiState", "Entité, DAO et base de données"], [3],
     "Room repose sur l'entité (@Entity, une table), le DAO (@Dao, les opérations) et la classe de base (@Database), qui relie les entités et donne accès aux DAO."),
    ("single", "Quel est l'intérêt d'un DAO qui renvoie Flow<List<TacheEntity>> ?", None,
     ["La liste est réémise automatiquement à chaque modification de la table", "La requête s'exécute sur le thread principal", "Les données sont chiffrées", "La requête n'est exécutée qu'une seule fois"], [0],
     "Room observe la table et réémet le résultat après chaque insertion, modification ou suppression : l'interface qui collecte ce Flow reste à jour sans rechargement manuel."),
    ("true_false", "Ajouter une colonne à une entité Room déjà publiée impose d'augmenter la version de la base et de fournir une migration pour conserver les données.", None,
     ["Vrai", "Faux"], [0],
     "Le schéma de la base installée chez les utilisateurs ne correspond plus à l'entité : Room exige une nouvelle version et une Migration (par exemple ALTER TABLE … ADD COLUMN). Sans elle, il faudrait détruire les données."),
    ("single", "Quel outil convient pour mémoriser le thème choisi par l'utilisateur ?", None,
     ["Room", "DataStore Preferences", "Une variable globale", "Le manifeste"], [1],
     "Un réglage simple clé → valeur relève de DataStore Preferences : lecture en Flow, écriture suspend, persistance après redémarrage. Room est destiné aux données structurées et nombreuses."),
    ("multiple", "Quels avantages apporte l'injection de dépendances par le constructeur ?", None,
     ["On peut fournir un faux dépôt dans les tests", "Une ressource coûteuse comme la base peut être partagée", "Elle supprime le besoin de gérer les erreurs", "Les classes ne dépendent que d'interfaces qu'on peut remplacer"], [0, 1, 3],
     "Recevoir ses dépendances au lieu de les créer permet de les partager et de les remplacer (par un faux en test, par une autre implémentation). Cela n'a aucun effet sur la gestion des erreurs."),
    ("single", "À quoi sert Json { ignoreUnknownKeys = true } avec kotlinx.serialization ?", None,
     ["À accepter un JSON contenant des champs que la classe ne déclare pas", "À ignorer les erreurs réseau", "À rendre toutes les propriétés nullables", "À chiffrer les données"], [0],
     "Par défaut, un champ JSON inconnu fait échouer le décodage. Avec cette option, il est ignoré : le serveur peut ajouter des champs sans casser les versions existantes de l'application."),
    ("single", "Quelle exception signale le plus souvent l'absence de réseau lors d'un appel Retrofit ?", None,
     ["IllegalArgumentException", "NullPointerException", "IOException", "IndexOutOfBoundsException"], [2],
     "Une absence de connexion, un délai dépassé ou un serveur injoignable se traduisent par une IOException. Une réponse HTTP d'erreur (404, 500) produit une HttpException."),
    ("multiple", "Dans l'approche offline-first du mini-projet, quelles affirmations sont exactes ?", None,
     ["L'interface lit uniquement la base Room", "Une tâche ajoutée hors ligne est enregistrée localement et marquée à synchroniser", "Sans réseau, l'écran reste vide jusqu'au retour de la connexion", "La synchronisation envoie d'abord les modifications en attente, puis récupère l'état du serveur"], [0, 1, 3],
     "Room est la source de vérité : l'écran affiche toujours les données locales, même hors ligne. Les écritures sont locales et marquées, puis envoyées avant que l'état distant soit récupéré et enregistré."),
    ("single", "Dans le test du ViewModel, pourquoi appelle-t-on Dispatchers.setMain(…) ?", None,
     ["Pour accélérer le réseau", "Pour activer Room", "Pour afficher l'interface pendant le test", "Parce que le thread principal d'Android n'existe pas sur la JVM des tests locaux"], [3],
     "viewModelScope utilise Dispatchers.Main, qui repose sur le thread principal d'Android, absent dans src/test. setMain le remplace par un dispatcher de test, et resetMain le rétablit après le test."),
    ("multiple", "Quelles affirmations sur la publication sur Google Play sont exactes ?", None,
     ["versionCode doit augmenter à chaque nouvelle version envoyée", "Le keystore et ses mots de passe peuvent être commités pour ne pas les perdre", "Google Play attend un Android App Bundle (.aab)", "Il est conseillé de passer par un canal de test avant la production"], [0, 2, 3],
     "Chaque envoi exige un versionCode plus élevé ; le format attendu est l'App Bundle ; les canaux de test interne ou fermé permettent de valider l'application. Le keystore et ses mots de passe sont des secrets : on les sauvegarde en lieu sûr, jamais dans le dépôt Git."),
]
