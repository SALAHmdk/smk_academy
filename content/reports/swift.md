# Swift pour iOS — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 780 min pour 780 annoncées)
- Contrôles :
  - `python3 scripts/validate_course.py content/build/swift.json` : OK.
  - `python3 scripts/check_code_blocks.py content/build/swift.json` : « 0 blocs vérifiés, 0 avertissement(s), 0 échec(s) ».
    Ce script ignore Swift : aucun bloc de la formation n'a été exécuté par lui.
  - Structure : `5 [3, 3, 3, 3, 3] [10, 10, 10, 10, 10]`. Bonnes réponses réparties sur les positions 1 à 4 dans chaque quiz.
- Non exécutable ici : **Swift, SwiftUI, Xcode**. Aucun compilateur Swift ni SDK iOS n'était disponible. Tout le code
  (119 blocs `swift`, 33 `solution-swift`) a été **relu attentivement mais pas compilé**. La leçon 1 le signale une fois.
  - Les 34 blocs `text` (sorties de console) ne suivent que des programmes simples, sans concurrence ni interface.
    Leur logique a été transposée en Python hors du dépôt (`/tmp/swiftverif/v.py`) : les 77 lignes attendues sont identiques.
    Cette vérification a corrigé une erreur : avec `« \(saisie) »` et une saisie vide, Swift affiche deux espaces.
    Le format a donc été changé en `'\(saisie)'`.
  - Le format d'affichage propre à Swift a été relu à la main, sans pouvoir être exécuté : `Double` affiché `15.5` / `12.0`,
    tableaux de chaînes avec guillemets, cas d'énumération affiché par son nom, `print` à plusieurs arguments séparés par une espace.
  - Les blocs `json` et `solution-text` sont des données ou des réponses rédigées, rien à exécuter.
- Points d'attention pour la relecture :
  - `print(releves.sorted())` (M2 L2) affiche `[17 °C, 21 °C, 25 °C]`. Cela suppose que l'affichage d'un tableau utilise
    la `description` d'un type qui n'est conforme qu'à `CustomStringConvertible`. C'est mon interprétation, non exécutée.
  - Les tableaux de chaînes affichés évitent volontairement apostrophes et accents. L'échappement de `'` par
    `debugDescription` a varié selon les versions de Swift, et je n'en suis pas sûr.
  - Concurrence (M3 L2, M5) : le code vise le mode de langage Swift 6. Il suppose que `View` et `App` sont isolés sur
    `@MainActor`, ce qui est le cas dans les SDK récents à ma connaissance : un `@State` initialisé avec un ViewModel `@MainActor`
    en dépend. La leçon dit que les réglages de concurrence par défaut des nouveaux projets Xcode évoluent, sans les détailler.
  - Versions minimales citées, de mémoire, à confirmer :
    - `@Observable`, SwiftData, `ContentUnavailableView` : iOS 17 ;
    - `NavigationStack`, `LabeledContent`, `TextField(axis:)` : iOS 16 ;
    - `URLSession.data(from:)` async, `AsyncImage`, `.task`, `.refreshable` : iOS 15 ;
    - `@StateObject` : iOS 14 ;
    - Swift 5.5 (concurrence), 5.6 (`any`), 5.7 (`if let x`), Swift 6 (`throws(Type)`).
    Aucun numéro de version d'Xcode n'est cité. Swift Testing est présenté comme « intégré aux versions récentes d'Xcode ».
  - Publication : principes seulement. Programme développeur « payant » sans prix, signature, App Store Connect, archive, TestFlight
    (vérification préalable pour les testeurs externes) et App Review. Les intitulés des menus et réglages d'Xcode peuvent changer.
  - Le chiffre de 44 × 44 points (zone tactile minimale, Human Interface Guidelines) est cité de mémoire.
  - SF Symbols utilisés : `graduationcap.fill`, `swift`, `star.slash`, `exclamationmark.triangle`, `books.vertical`…
    Ils sont supposés exister. Une faute de nom n'empêche pas la compilation, mais l'icône ne s'affiche pas.
  - Longueurs : le mini-projet M5 L3 fait environ 14 700 caractères. C'est au-dessus de la cible de 11 000 mais sous la limite
    de 16 000 du validateur, car il contient tout le code de l'application. `etat-flux-donnees` fait environ 11 100 caractères.
  - Les URL d'exemple utilisent `example.com`, un domaine réservé. Le texte précise qu'il ne renvoie pas de livres : le mini-projet
    fonctionne avec le service fictif.
