# Kotlin pour Android — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (10 questions par quiz, au moins une `multiple` dans chaque quiz). Les leçons durent 650 min au total, pour 780 min annoncées. C'est dans la tolérance du validateur.
- Fichiers :
  - `content/kotlin.py` : COURSE, M1–M2, quiz M1–M2, MODULES ;
  - `content/kotlin_m3_m5.py` : M3–M5, quiz M3–M5 ;
  - l'export `content/build/kotlin.json`.
- Métadonnées reprises de la mission (clé `kotlin`). Le prérequis est précisé sans en changer le sens : « Bases d'un langage de programmation (variables, conditions, boucles, fonctions) ».

## Contrôles exécutés

- `python3 scripts/validate_course.py content/build/kotlin.json` → **OK**. Structure `5 [3, 3, 3, 3, 3] [10, 10, 10, 10, 10]`.
- `python3 scripts/check_code_blocks.py content/build/kotlin.json` → **0 blocs vérifiés, 0 avertissement, 0 échec**. Ce script ne connaît pas Kotlin : il ignore les blocs `kotlin`, `toml`, `xml` et `bash`. Le résultat « 0 échec » ne prouve donc rien sur le code Kotlin.
- Vérification de remplacement, faite avec un script personnel hors dépôt (`/tmp/ktcheck/check.py`) :
  - les **53 blocs Kotlin suivis d'une sortie** ```` ```text ```` ont été transposés en Python ;
  - les 53 sorties calculées sont identiques aux blocs `text`, après suppression des espaces de fin de ligne ;
  - le format des `Double` (`14.666666666666666`, `44.0`, `425.0`, `0.30000000000000004`, etc.) a été contrôlé en plus avec Java, car Kotlin/JVM utilise `Double.toString` ;
  - l'ordre d'affichage des exemples de coroutines et de Flow avec sortie (`launch` et `delay`, `coroutineScope`, compte à rebours, `StateFlow`) a été vérifié par raisonnement : les délais sont nettement différents et l'exécution se fait dans `runBlocking`, sur un seul thread.

## Non vérifié

- **Aucun compilateur Kotlin ni SDK Android n'était disponible.** Aucun bloc Kotlin n'a été compilé, y compris le mini-projet complet et les tests JUnit et `runTest`. Tout ce code a seulement été relu. La leçon 1 le signale une fois, sans alarmer.
- Des sorties ```` ```text ```` ne figurent que pour des programmes console simples. Pour les deux exemples dont le résultat dépend du temps (durée mesurée avec `async`, annulation à 250 ms), la sortie est décrite en prose (« normalement… »), sans bloc `text`.
- Rien n'a été vérifié à l'exécution pour les API Android : Compose, Navigation, Room, DataStore, Retrofit, kotlinx.serialization, Hilt et WorkManager.
- Les commandes `./gradlew test` et les étapes Android Studio ou Play Console n'ont pas été exécutées.

## Points d'attention pour la relecture

- **API marquées expérimentales ou d'aperçu**, signalées dans le texte :
  - `TopAppBar` avec `@OptIn(ExperimentalMaterial3Api::class)` ; le texte précise que l'annotation peut ne plus être nécessaire selon la version ;
  - `debounce` (`@FlowPreview`) ;
  - `Dispatchers.setMain` et `UnconfinedTestDispatcher` (`@OptIn(ExperimentalCoroutinesApi::class)`).
- **Points de mémoire non confirmés**, avec mon degré de doute :
  - **Import du convertisseur Retrofit.** Le code utilise `retrofit2.converter.kotlinx.serialization.asConverterFactory`. Le texte dit que le nom du paquet peut varier selon la version.
  - **Fonctions de kotlinx.serialization.** Les imports `encodeToString` et `decodeFromString` sont ajoutés par précaution, car selon la version ce sont des extensions ou des membres de `Json`. La sortie JSON n'apparaît qu'en commentaire dans le code.
  - **Coroutines dans Room.** Le texte indique que, selon la version, ce support vient de `room-ktx` ou de `room-runtime`.
  - **Icône `Icons.Filled.Refresh`.** Je pense qu'elle fait partie de `material-icons-core`. Si ce n'est pas le cas, il faut la dépendance `material-icons-extended`.
  - **Collecte de l'état dans les tests du mini-projet.** Les tests reposent sur `stateIn(WhileSubscribed)` combiné à un collecteur dans `backgroundScope` (schéma recommandé par la documentation officielle). Ils supposent que `combine` émet sans délai avec `UnconfinedTestDispatcher`. À confirmer à la première exécution. Si ce n'est pas le cas, ajouter `advanceUntilIdle()`.
  - **Migration Room.** `@ColumnInfo(defaultValue = "1")` doit correspondre au `DEFAULT 1` de la migration. Le texte l'explique.
- **Versions** : aucun numéro de version de bibliothèque n'est donné comme fait actuel.
  - Le catalogue utilise `x.y.z`.
  - `compileSdk`, `targetSdk` et `minSdk` (35 et 24) sont présentés comme des valeurs d'exemple.
  - Repères historiques cités : Kotlin recommandé par Google depuis 2019, permission de notifications depuis Android 13, couleurs dynamiques depuis Android 12, compilateur Compose sous forme de plugin Gradle pour Kotlin 2.x.
- **Google Play** : aucun montant n'est cité pour les frais d'inscription. La règle du test fermé obligatoire pour certains comptes récents est formulée sans chiffres, avec le conseil de vérifier dans la Play Console.
- **Mini-projet simplifié**, avec les limites mentionnées dans le texte :
  - la règle de conflit est « la dernière écriture l'emporte » ;
  - pas de suppression ;
  - une synchronisation demandée pendant qu'une autre est en cours est ignorée ; les modifications restent marquées et partent au passage suivant ;
  - l'API fictive échoue au hasard dans 30 % des cas pour simuler les coupures.
- **Longueur des leçons** : 7 leçons dépassent les 11 000 caractères conseillés, mais toutes restent sous la limite de 16 000 du validateur. Le mini-projet fait environ 15 600 caractères, près de cette limite : toute nouvelle ligne de code devra être compensée ailleurs. Comme le validateur le permet, le mini-projet n'a pas d'exercices corrigés ; il a une section « Pour aller plus loin ».
- **Espaces de fin de ligne** : deux sorties (`1 2 3 ` et FizzBuzz) se terminent normalement par un espace. L'outil d'écriture l'a supprimé. C'est invisible pour le lecteur et ignoré par la normalisation de `check_code_blocks.py`.
- **Quiz** : les options de 16 questions à réponse unique ont été réordonnées pour varier la position de la bonne réponse. Un script a vérifié à chaque fois que la bonne réponse restait la même.
