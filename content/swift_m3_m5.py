"""Modules 3 à 5 de « Swift pour iOS » (importé par content/swift.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Erreurs, concurrence et premiers écrans
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi un mécanisme d'erreurs ?

Un fichier peut être absent, un serveur injoignable, un montant invalide. Les optionnels indiquent qu'une valeur **manque**, mais pas **pourquoi**. Pour décrire la cause d'un échec et obliger l'appelant à la traiter, Swift propose les **erreurs** : une fonction peut *lancer* (*throw*) une erreur, que l'appelant doit *attraper* (*catch*) ou propager.

## Décrire ses erreurs

Une erreur est une valeur de n'importe quel type conforme au protocole `Error`. Une énumération est idéale : chaque cas décrit une cause, avec si besoin des valeurs associées.

```swift
enum ErreurRetrait: Error {
    case montantInvalide
    case soldeInsuffisant(manque: Int)
}
```

## Lancer une erreur : throws et throw

Une fonction susceptible d'échouer est marquée `throws` ; elle signale un échec avec `throw`, ce qui interrompt immédiatement son exécution.

```swift
struct CompteBancaire {
    var solde: Int

    mutating func retirer(_ montant: Int) throws {
        guard montant > 0 else {
            throw ErreurRetrait.montantInvalide
        }
        guard montant <= solde else {
            throw ErreurRetrait.soldeInsuffisant(manque: montant - solde)
        }
        solde -= montant
    }
}
```

`guard … else { throw … }` est un schéma très courant : on vérifie les préconditions en tête de fonction.

## Appeler et attraper : try, do, catch

Tout appel à une fonction `throws` doit être précédé de `try`, qui rend visible à la lecture l'endroit où une erreur peut survenir. L'appel se place dans un bloc `do`, suivi d'une ou plusieurs clauses `catch` :

```swift
var compte = CompteBancaire(solde: 100)

for montant in [30, -5, 200] {
    do {
        try compte.retirer(montant)
        print("Retrait de \(montant) : nouveau solde \(compte.solde)")
    } catch ErreurRetrait.montantInvalide {
        print("Montant invalide : \(montant)")
    } catch ErreurRetrait.soldeInsuffisant(let manque) {
        print("Solde insuffisant, il manque \(manque)")
    } catch {
        print("Erreur inattendue : \(error)")
    }
}
```

```text
Retrait de 30 : nouveau solde 70
Montant invalide : -5
Solde insuffisant, il manque 130
```

- Si `try` échoue, la suite du bloc `do` est sautée et l'exécution passe au premier `catch` dont le motif correspond.
- Le dernier `catch`, sans motif, attrape tout le reste et fournit une constante implicite `error`. Il est nécessaire car une fonction `throws` peut, en principe, lancer n'importe quelle erreur.

> Depuis Swift 6, une fonction peut préciser le type exact d'erreur qu'elle lance avec `throws(ErreurRetrait)`. La forme simple `throws`, utilisée dans cette formation, reste la plus répandue.

## Propager une erreur

Une fonction qui ne sait pas traiter l'erreur peut la laisser **remonter** : il suffit qu'elle soit elle-même `throws` et qu'elle appelle avec `try`, sans `do`/`catch`.

```swift
func payerLoyer(depuis compte: inout CompteBancaire) throws {
    try compte.retirer(650)      // une erreur éventuelle remonte à l'appelant
    print("Loyer payé")
}
```

C'est souvent la bonne décision : c'est la couche qui affiche l'interface (l'écran) qui sait comment présenter l'erreur à l'utilisateur.

## try? et try!

- `try?` transforme le résultat en **optionnel** : `nil` si une erreur est lancée. Pratique quand la cause importe peu.
- `try!` affirme qu'aucune erreur ne peut survenir ; si c'est faux, le programme **plante**. À réserver aux cas réellement impossibles.

```swift
var compteTest = CompteBancaire(solde: 20)
if (try? compteTest.retirer(50)) == nil {
    print("Retrait refusé")
}
```

```text
Retrait refusé
```

> `try?` fait disparaître la cause de l'erreur. Dans une application, journalisez-la ou affichez un message utile : un échec silencieux est difficile à diagnostiquer.

## Nettoyer avec defer

Un bloc `defer` s'exécute **à la sortie** de la portée courante, quelle qu'en soit la raison : retour normal ou erreur. On l'utilise pour libérer une ressource ou rétablir un état.

```swift
func traiter() throws {
    print("Début")
    defer { print("Fin (toujours affichée)") }
    throw ErreurRetrait.montantInvalide
}

do {
    try traiter()
} catch {
    print("Erreur : \(error)")
}
```

```text
Début
Fin (toujours affichée)
Erreur : montantInvalide
```

L'affichage d'un cas d'énumération sans valeur associée donne simplement son nom.

## Le type Result

`Result<Success, Failure>` est une énumération générique à deux cas : `.success(valeur)` et `.failure(erreur)`. Il sert à **stocker** ou **transmettre** le résultat d'une opération, par exemple dans d'anciennes API à *completion handler*.

```swift
enum ErreurCalcul: Error {
    case divisionParZero
}

func diviser(_ a: Int, par b: Int) -> Result<Int, ErreurCalcul> {
    guard b != 0 else { return .failure(.divisionParZero) }
    return .success(a / b)
}

for diviseur in [2, 0] {
    switch diviser(10, par: diviseur) {
    case .success(let quotient):
        print("Résultat : \(quotient)")
    case .failure(let erreur):
        print("Erreur : \(erreur)")
    }
}
```

```text
Résultat : 5
Erreur : divisionParZero
```

Les ponts entre les deux mondes sont simples : `try resultat.get()` lance l'erreur contenue, et `Result { try operation() }` capture le résultat d'une fonction `throws`. Avec `async`/`await` (leçon suivante), on préfère en général `throws`, plus direct.

## Des messages lisibles : LocalizedError

Pour afficher une erreur à l'utilisateur, conformez-la au protocole `LocalizedError` (fourni par Foundation) et implémentez `errorDescription` :

```swift
import Foundation

extension ErreurRetrait: LocalizedError {
    var errorDescription: String? {
        switch self {
        case .montantInvalide:
            return "Le montant doit être positif."
        case .soldeInsuffisant(let manque):
            return "Solde insuffisant : il manque \(manque) €."
        }
    }
}
```

`error.localizedDescription` renvoie alors ce texte. Vous l'utiliserez au module 5 pour afficher les erreurs réseau.

## À retenir

- Une erreur est une valeur conforme à `Error`, souvent une énumération.
- `throws` dans la signature, `throw` pour lancer, `try` à chaque appel.
- `do { try … } catch motif { … } catch { error }` ; ou propagation par une fonction elle-même `throws`.
- `try?` donne un optionnel, `try!` plante en cas d'erreur ; `defer` s'exécute toujours en sortie de portée.
- `Result` stocke un succès ou un échec ; `LocalizedError` fournit un message lisible.

## Exercices

### Exercice 1 — Valider un mot de passe

Écrivez `func valider(motDePasse: String) throws` qui lance `ErreurMotDePasse.tropCourt` si le mot de passe fait moins de 12 caractères et `.sansChiffre` s'il ne contient aucun chiffre. Appelez-la avec « soleil ».

```solution-swift
enum ErreurMotDePasse: Error {
    case tropCourt
    case sansChiffre
}

func valider(motDePasse: String) throws {
    guard motDePasse.count >= 12 else { throw ErreurMotDePasse.tropCourt }
    guard motDePasse.contains(where: { $0.isNumber }) else { throw ErreurMotDePasse.sansChiffre }
}

do {
    try valider(motDePasse: "soleil")
    print("Mot de passe accepté")
} catch {
    print("Refusé : \(error)")   // Refusé : tropCourt
}
```

### Exercice 2 — try? ou do/catch ?

On convertit un fichier de réglages facultatif : s'il est illisible, on garde les réglages par défaut. Pour un paiement, en revanche, il faut expliquer l'échec. Quel outil choisir dans chaque cas ?

```solution-text
Réglages facultatifs : try? suffit, par exemple
  let reglages = (try? chargerReglages()) ?? Reglages.parDefaut
La cause importe peu : la valeur par défaut convient.

Paiement : do / catch, pour distinguer les causes (solde insuffisant, réseau…) et afficher un message adapté
ou proposer une nouvelle tentative. try? ferait disparaître une information indispensable.
```

### Exercice 3 — Prédire l'ordre d'affichage

Qu'affiche `try? f()` avec la fonction suivante ?

```swift
func f() throws {
    defer { print("A") }
    print("B")
    throw ErreurCalcul.divisionParZero
}
```

```solution-text
B
A
« B » est affiché d'abord ; au moment où l'erreur quitte la fonction, le bloc defer affiche « A ».
try? transforme ensuite l'erreur en nil, sans rien afficher.
```
"""

M3_L2 = r"""
## Pourquoi la concurrence ?

Une application iOS dessine son interface sur le **fil principal** (*main thread*). Si ce fil attend une réponse réseau pendant deux secondes, l'écran se fige : l'utilisateur ne peut plus faire défiler ni toucher un bouton. Les opérations longues (réseau, lecture de gros fichiers, calculs) doivent donc s'exécuter **sans bloquer** ce fil.

Swift intègre depuis la version 5.5 un modèle de concurrence dans le langage : `async`/`await`, les tâches (`Task`) et les *actors*. Il remplace progressivement les *completion handlers* et les files d'exécution manuelles (`DispatchQueue`) que vous rencontrerez dans du code plus ancien.

> Les exemples de cette leçon s'exécutent dans une application ou un playground. Le moment exact où une tâche s'exécute n'est pas déterministe : nous n'affichons donc pas de sortie pour eux.

## Fonctions asynchrones : async et await

Une fonction marquée `async` peut **se suspendre** pendant qu'elle attend un résultat, libérant le fil d'exécution pour autre chose. Son appel est précédé de `await`, qui marque un **point de suspension** possible.

```swift
func telechargerProfil(id: Int) async throws -> String {
    try await Task.sleep(nanoseconds: 500_000_000)   // simule une attente de 0,5 s
    return "Profil \(id)"
}

func afficherProfil() async {
    do {
        let profil = try await telechargerProfil(id: 7)
        print(profil)
    } catch {
        print("Échec : \(error)")
    }
}
```

- `async` et `throws` se combinent : on écrit `async throws` dans la déclaration et `try await` à l'appel.
- Le code se lit **de haut en bas**, comme du code synchrone : plus d'imbrication de closures.
- Une fonction `async` ne peut être appelée que depuis un contexte asynchrone : une autre fonction `async` ou une tâche.

## Lancer une tâche : Task

Pour appeler du code asynchrone depuis du code ordinaire (une action de bouton, par exemple), on crée une **tâche** :

```swift
Task {
    await afficherProfil()
}
```

La closure de `Task { … }` s'exécute de façon asynchrone ; la ligne suivante de votre code n'attend pas qu'elle se termine. En SwiftUI, le modificateur `.task { … }` lance une tâche à l'apparition d'une vue et l'**annule automatiquement** quand la vue disparaît : c'est le moyen privilégié de charger des données (module 5).

## Exécuter en parallèle : async let

Deux `await` successifs s'exécutent l'un **après** l'autre. Pour lancer deux opérations indépendantes en même temps, utilisez `async let` :

```swift
func chargerAccueil() async throws {
    async let profil = telechargerProfil(id: 1)
    async let amis = telechargerProfil(id: 2)
    let (p, a) = try await (profil, amis)   // attend les deux
    print(p, a)
}
```

Les deux téléchargements démarrent immédiatement ; le temps total est proche du plus long des deux, et non de leur somme. Pour un nombre variable d'opérations, Swift propose les groupes de tâches (`withTaskGroup`, `withThrowingTaskGroup`).

## L'annulation

Une tâche peut être **annulée** : l'utilisateur quitte l'écran, ou relance une recherche avant la fin de la précédente.

```swift
let tache = Task {
    try await telechargerProfil(id: 3)
}
tache.cancel()
```

L'annulation est **coopérative** : elle ne stoppe pas brutalement le code, elle positionne un indicateur. Les fonctions du système comme `Task.sleep` ou les requêtes réseau le vérifient et lancent une erreur (`CancellationError` ou une erreur réseau d'annulation). Dans une longue boucle de calcul, vérifiez-le vous-même :

```swift
func calculerLongtemps(_ valeurs: [Int]) async throws -> Int {
    var total = 0
    for v in valeurs {
        try Task.checkCancellation()   // lance CancellationError si la tâche est annulée
        total += v * v
    }
    return total
}
```

## Les courses de données et les actors

Quand deux tâches modifient la même variable **en même temps**, le résultat est imprévisible : c'est une **course de données** (*data race*), source de bugs rares et difficiles à reproduire. Un **actor** protège son état : il n'exécute qu'une opération à la fois sur ses propriétés.

```swift
actor CompteurVisites {
    private var total = 0

    func enregistrer() -> Int {
        total += 1
        return total
    }
}

let compteur = CompteurVisites()
Task {
    let numero = await compteur.enregistrer()
    print("Visite n° \(numero)")
}
```

- Un actor ressemble à une classe (type référence, propriétés, méthodes), mais son état ne peut être lu ou modifié de l'extérieur **qu'avec `await`**.
- `await` signale qu'il faudra peut-être attendre son tour.
- À l'intérieur de l'actor, les méthodes accèdent à `total` normalement.

Les valeurs qui passent d'une tâche ou d'un actor à l'autre doivent pouvoir être partagées sans risque : on dit qu'elles sont `Sendable`. Les types valeur dont toutes les propriétés sont `Sendable` (comme une structure de `String` et d'`Int`) le sont automatiquement. Le **mode de langage Swift 6** vérifie ces règles à la compilation et transforme les risques de course de données en erreurs ; en mode Swift 5, ils donnent au plus des avertissements.

## Le fil principal : @MainActor

`@MainActor` est un actor particulier : le fil principal. Tout ce qui touche à l'interface doit s'y exécuter. Marquer une classe, une fonction ou une propriété `@MainActor` garantit qu'elle y est toujours utilisée :

```swift
@MainActor
final class ProfilViewModel {
    var nom = ""
    var estEnChargement = false

    func charger() async {
        estEnChargement = true
        defer { estEnChargement = false }
        do {
            nom = try await telechargerProfil(id: 7)
        } catch {
            nom = "Profil indisponible"
        }
    }
}
```

Pendant l'`await`, le fil principal n'est **pas bloqué** : il continue d'animer l'interface. Au retour, l'exécution reprend sur le fil principal, ce qui permet de modifier `nom` sans risque. En SwiftUI, les vues sont elles-mêmes isolées sur le fil principal ; c'est pourquoi les modèles de vue sont généralement marqués `@MainActor`.

> Dans du code plus ancien, vous verrez `DispatchQueue.main.async { … }` pour revenir sur le fil principal. Avec `async`/`await` et `@MainActor`, ce n'est plus nécessaire. Les réglages de concurrence proposés par défaut dans les nouveaux projets Xcode évoluent d'une version à l'autre : consultez ceux de votre projet.

## À retenir

- `async` marque une fonction qui peut se suspendre ; `await` marque chaque point de suspension.
- `Task { … }` lance du code asynchrone depuis du code ordinaire ; `.task` le fait en SwiftUI, avec annulation automatique.
- `async let` exécute des opérations indépendantes en parallèle.
- L'annulation est coopérative : `Task.checkCancellation()` et `Task.isCancelled`.
- Un `actor` protège son état des courses de données ; `@MainActor` réserve du code au fil principal, celui de l'interface.

## Exercices

### Exercice 1 — Séquentiel ou parallèle ?

Chaque appel à `telechargerProfil` dure environ 0,5 s. Combien de temps prend chacune de ces deux versions ?

```swift
// Version A
let a = try await telechargerProfil(id: 1)
let b = try await telechargerProfil(id: 2)

// Version B
async let c = telechargerProfil(id: 1)
async let d = telechargerProfil(id: 2)
let (x, y) = try await (c, d)
```

```solution-text
Version A : environ 1 seconde. Le second téléchargement ne commence qu'après la fin du premier.
Version B : environ 0,5 seconde. async let démarre les deux téléchargements immédiatement,
puis try await attend que les deux soient terminés.
```

### Exercice 2 — Protéger un panier

Plusieurs tâches ajoutent des articles à un panier partagé. Écrivez un actor `PanierPartage` avec une méthode `ajouter(_ article: String)` et une méthode `nombre() -> Int`, puis un exemple d'appel.

```solution-swift
actor PanierPartage {
    private var articles: [String] = []

    func ajouter(_ article: String) {
        articles.append(article)
    }

    func nombre() -> Int {
        articles.count
    }
}

let panier = PanierPartage()
Task {
    await panier.ajouter("Livre")
    await panier.ajouter("Stylo")
    print(await panier.nombre())   // 2
}
```

### Exercice 3 — Trouver le problème

Pourquoi ce code est-il refusé par le compilateur ?

```swift
func boutonTouche() {
    let profil = try await telechargerProfil(id: 1)
    print(profil)
}
```

```solution-swift
// boutonTouche n'est pas async : on ne peut pas y utiliser await.
// De plus, l'erreur éventuelle doit être traitée. Correction : lancer une tâche.
func boutonTouche() {
    Task {
        do {
            let profil = try await telechargerProfil(id: 1)
            print(profil)
        } catch {
            print("Échec : \(error)")
        }
    }
}
```
"""

M3_L3 = r"""
## Créer un projet dans Xcode

**Xcode** est gratuit et s'installe sur un Mac. Pour créer une application :

1. *File > New > Project…*, onglet **iOS**, modèle **App**.
2. Renseignez le **nom du produit** (*Product Name*), par exemple `MaPremiereApp`, et l'**identifiant d'organisation**, écrit comme un nom de domaine inversé (`fr.exemple`).
3. Choisissez **SwiftUI** pour l'interface et **Swift** pour le langage. Selon la version d'Xcode, d'autres options apparaissent (stockage, ajout de cibles de tests) : vous pouvez les laisser par défaut pour l'instant.

Xcode combine les deux premiers champs en un **identifiant de paquet** (*bundle identifier*), par exemple `fr.exemple.MaPremiereApp`. Il identifie l'application de façon unique, y compris plus tard sur l'App Store.

> Pour exécuter l'application sur le **simulateur** intégré, aucun compte payant n'est nécessaire. Pour l'installer sur votre propre iPhone, un identifiant Apple suffit pour des tests personnels ; la publication sur l'App Store demande en revanche l'adhésion au programme développeur d'Apple (module 5). Les conditions exactes peuvent évoluer : consultez le site d'Apple.

## La structure d'un projet

| Élément | Rôle |
|---|---|
| `MaPremiereAppApp.swift` | point d'entrée, marqué `@main` |
| `ContentView.swift` | premier écran de l'application |
| `Assets.xcassets` | catalogue de ressources : icône de l'application, couleurs, images |
| Fichier projet (icône bleue en haut du navigateur) | réglages des **cibles** (*targets*) : nom, version, appareils pris en charge, version minimale d'iOS, signature, capacités |
| Cibles de tests (si cochées) | tests unitaires et tests d'interface |

Le point d'entrée est très court :

```swift
import SwiftUI

@main
struct MaPremiereAppApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
```

`@main` indique où démarre le programme. `WindowGroup` crée la fenêtre de l'application et y affiche `ContentView`.

Raccourcis essentiels : **⌘R** lance l'application dans le simulateur choisi en haut de la fenêtre, **⌘B** compile sans lancer, **⌘.** arrête l'exécution. Les erreurs de compilation s'affichent en rouge directement dans l'éditeur.

## Une vue SwiftUI

**SwiftUI** est un framework **déclaratif** : vous décrivez *à quoi doit ressembler* l'interface pour un état donné, et SwiftUI se charge de la mettre à jour quand l'état change. Une vue est une **structure** conforme au protocole `View`, dont la propriété `body` décrit le contenu :

```swift
import SwiftUI

struct ContentView: View {
    var body: some View {
        VStack(spacing: 12) {
            Image(systemName: "graduationcap.fill")
                .font(.largeTitle)
                .foregroundStyle(.tint)
            Text("Bienvenue sur SMK Academy")
                .font(.title2.bold())
            Text("Votre première application SwiftUI")
                .foregroundStyle(.secondary)
        }
        .padding()
    }
}

#Preview {
    ContentView()
}
```

- `some View` : `body` renvoie un type de vue précis, que vous n'avez pas à nommer (type opaque, module 2).
- `Image(systemName:)` affiche un **SF Symbol**, l'une des milliers d'icônes fournies par Apple (application gratuite *SF Symbols* pour les parcourir).
- `#Preview` affiche la vue dans le **canevas** d'Xcode, à droite de l'éditeur, mis à jour pendant que vous tapez. Dans les versions plus anciennes d'Xcode, l'aperçu s'écrivait avec une structure conforme à `PreviewProvider` ; vous la verrez dans d'anciens projets.

Les vues SwiftUI sont des structures légères : SwiftUI les recrée très souvent. Elles ne doivent donc pas contenir de traitement coûteux dans `body`.

## Les modificateurs

Un **modificateur** est une méthode qui renvoie une **nouvelle vue** modifiée : `.font`, `.padding`, `.foregroundStyle`, `.background`, `.frame`… On les enchaîne, et **l'ordre compte** :

```swift
VStack(spacing: 20) {
    Text("Marge puis fond")
        .padding()
        .background(.yellow)
    Text("Fond puis marge")
        .background(.yellow)
        .padding()
}
```

Dans le premier cas, le fond jaune couvre le texte **et** sa marge ; dans le second, il ne couvre que le texte, la marge restant transparente autour. Lisez une chaîne de modificateurs de haut en bas : chacun s'applique au résultat du précédent.

> `.foregroundStyle` est la forme actuelle pour colorer un texte ou une icône ; d'anciens exemples utilisent `.foregroundColor`, qu'Apple a marqué comme obsolète dans les versions récentes.

## Organiser l'espace : VStack, HStack, ZStack

| Conteneur | Disposition | Paramètres utiles |
|---|---|---|
| `VStack` | empile verticalement | `alignment: .leading`, `spacing:` |
| `HStack` | aligne horizontalement | `alignment: .top`, `spacing:` |
| `ZStack` | superpose (le dernier au-dessus) | `alignment: .topTrailing` |

`Spacer()` occupe tout l'espace disponible et pousse les autres vues ; `.frame(maxWidth: .infinity, alignment: .leading)` étire une vue sur toute la largeur.

```swift
struct CarteFormation: View {
    let titre: String
    let duree: Int

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            Image(systemName: "swift")
                .font(.title)
                .foregroundStyle(.orange)
            VStack(alignment: .leading, spacing: 4) {
                Text(titre)
                    .font(.headline)
                Text("\(duree) minutes")
                    .font(.subheadline)
                    .foregroundStyle(.secondary)
            }
            Spacer()
        }
        .padding()
        .background(Color(.secondarySystemBackground), in: RoundedRectangle(cornerRadius: 12))
    }
}
```

`Color(.secondarySystemBackground)` est une couleur système qui s'adapte automatiquement au mode clair et au mode sombre.

Avec `ZStack`, on pose par exemple une pastille sur une icône :

```swift
ZStack(alignment: .topTrailing) {
    Image(systemName: "bell")
        .font(.largeTitle)
    Circle()
        .fill(.red)
        .frame(width: 12, height: 12)
}
```

## Boutons et listes

Un `Button` prend un titre et une action, souvent en *trailing closure* :

```swift
Button("S'inscrire") {
    print("Inscription demandée")
}
.buttonStyle(.borderedProminent)
```

`List` affiche des lignes défilantes, au style natif d'iOS. Elle accepte du contenu fixe ou une collection :

```swift
struct LangagesView: View {
    let langages = ["Swift", "Kotlin", "Dart"]

    var body: some View {
        List {
            Section("Mobile") {
                ForEach(langages, id: \.self) { langage in
                    Text(langage)
                }
            }
        }
    }
}
```

`ForEach` crée une vue par élément ; SwiftUI doit pouvoir **identifier** chaque élément pour animer les ajouts et suppressions. Ici, `id: \.self` utilise la chaîne elle-même comme identifiant, ce qui suppose qu'elle soit unique. Au module 4, vous utiliserez des structures conformes à `Identifiable`.

Pour l'instant, ces vues sont **statiques** : rien ne change quand on touche le bouton. Rendre l'interface interactive est l'objet de la prochaine leçon, consacrée à l'**état**.

## À retenir

- Un projet iOS : un point d'entrée `@main` (`App`), des vues, un catalogue `Assets.xcassets` et des réglages de cible (identifiant de paquet, version minimale d'iOS, signature).
- Une vue SwiftUI est une structure conforme à `View`, dont `body` décrit le contenu ; `#Preview` l'affiche dans le canevas.
- Les modificateurs renvoient une nouvelle vue ; leur ordre change le résultat.
- `VStack`, `HStack`, `ZStack`, `Spacer` et `.frame` organisent l'espace.
- `List` et `ForEach` affichent des collections ; chaque élément doit être identifiable.

## Exercices

### Exercice 1 — Carte de profil

Créez une vue `CarteProfil` qui affiche, à gauche, l'icône `person.circle.fill` en grand et, à droite, un nom en gras au-dessus d'une ville en gris. Le tout avec une marge intérieure.

```solution-swift
struct CarteProfil: View {
    let nom: String
    let ville: String

    var body: some View {
        HStack(spacing: 12) {
            Image(systemName: "person.circle.fill")
                .font(.system(size: 48))
                .foregroundStyle(.tint)
            VStack(alignment: .leading) {
                Text(nom).font(.headline)
                Text(ville).foregroundStyle(.secondary)
            }
        }
        .padding()
    }
}

#Preview {
    CarteProfil(nom: "Amina Benali", ville: "Paris")
}
```

### Exercice 2 — L'ordre des modificateurs

Décrivez la différence visuelle entre ces deux vues.

```swift
Text("A").padding().border(.blue)
Text("B").border(.blue).padding()
```

```solution-text
A : le cadre bleu entoure le texte ET sa marge ; il est donc éloigné de la lettre.
B : le cadre est collé à la lettre, puis une marge transparente est ajoutée autour du cadre.
Chaque modificateur s'applique au résultat du précédent.
```

### Exercice 3 — Une liste de jours

Affichez dans une `List` les sept jours de la semaine à partir d'un tableau de chaînes.

```solution-swift
struct JoursView: View {
    let jours = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]

    var body: some View {
        List(jours, id: \.self) { jour in
            Text(jour)
        }
    }
}
// Les noms des jours sont uniques : \.self convient comme identifiant.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Construire l'interface avec SwiftUI
# ---------------------------------------------------------------------------
M4_L1 = r"""
## L'interface est une fonction de l'état

En SwiftUI, vous ne modifiez pas une vue « à la main » (changer le texte d'une étiquette, cacher un bouton). Vous modifiez des **données**, et SwiftUI recalcule `body` pour refléter ce nouvel état. Il reste à savoir **où** vivent ces données et **qui** a le droit de les modifier : c'est le **flux de données**.

Le principe directeur : chaque donnée a une **source de vérité** unique. Les autres vues en reçoivent une copie (lecture seule) ou une **liaison** (lecture et écriture), jamais un double qui pourrait diverger.

## @State : l'état local d'une vue

Une vue étant une structure recréée en permanence, une simple propriété `var` ne survivrait pas. `@State` demande à SwiftUI de **stocker** la valeur en dehors de la structure et de redessiner la vue quand elle change.

```swift
struct CompteurView: View {
    @State private var valeur = 0

    var body: some View {
        VStack(spacing: 16) {
            Text("Valeur : \(valeur)")
                .font(.title)
            HStack {
                Button("−") { valeur -= 1 }
                    .accessibilityLabel("Diminuer")
                Button("+") { valeur += 1 }
                    .accessibilityLabel("Augmenter")
            }
            .buttonStyle(.bordered)
        }
    }
}
```

- `@State` est un **property wrapper** (enveloppe de propriété) : un mot commençant par `@` qui ajoute un comportement à une propriété.
- Déclarez les `@State` en `private` : ils appartiennent à la vue et sont initialisés par elle.
- `@State` convient aux valeurs simples propres à un écran : texte saisi, interrupteur, onglet sélectionné, feuille affichée ou non.

## @Binding : partager une valeur avec une sous-vue

Quand une sous-vue doit **modifier** l'état de sa vue parente, le parent lui passe une **liaison** (*binding*), obtenue en préfixant la propriété par `$`. La sous-vue la déclare avec `@Binding`.

```swift
struct InterrupteurNotifications: View {
    @Binding var estActive: Bool

    var body: some View {
        Toggle("Notifications", isOn: $estActive)
    }
}

struct ReglagesView: View {
    @State private var notifications = true

    var body: some View {
        Form {
            InterrupteurNotifications(estActive: $notifications)
            Text(notifications ? "Vous recevrez des rappels." : "Aucun rappel.")
        }
    }
}

#Preview {
    InterrupteurNotifications(estActive: .constant(true))
}
```

La source de vérité reste `notifications` dans `ReglagesView` ; l'interrupteur la modifie à travers la liaison, et le texte se met à jour. Dans l'aperçu, `.constant(true)` fournit une liaison figée. Les contrôles de SwiftUI (`Toggle`, `TextField`, `Slider`…) attendent eux aussi des liaisons : c'est pour cela que l'on écrit `isOn: $estActive`.

## Les modèles observables : deux approches

Pour des données plus riches, partagées entre plusieurs écrans ou accompagnées de logique, on utilise une **classe** observée par SwiftUI. Deux approches coexistent ; choisissez selon la **version minimale d'iOS** de votre application (réglage de la cible).

### @Observable (iOS 17 et versions ultérieures)

La macro `@Observable` (framework Observation) rend toutes les propriétés stockées d'une classe observables. SwiftUI ne redessine que les vues qui **lisent** réellement une propriété modifiée.

```swift
import SwiftUI
import Observation

@Observable
final class Panier {
    var articles: [String] = []
    var nombre: Int { articles.count }

    func ajouter(_ article: String) {
        articles.append(article)
    }
}

struct BoutiqueView: View {
    @State private var panier = Panier()   // la vue crée et possède le modèle

    var body: some View {
        VStack {
            Text("Articles : \(panier.nombre)")
            Button("Ajouter un livre") { panier.ajouter("Livre") }
            ResumePanierView(panier: panier)
        }
    }
}

struct ResumePanierView: View {
    let panier: Panier                     // simple référence : la lecture suffit

    var body: some View {
        Text(panier.articles.joined(separator: ", "))
    }
}
```

- Le propriétaire déclare le modèle avec `@State`, ce qui le conserve d'un rafraîchissement à l'autre.
- Une vue qui reçoit le modèle n'a besoin d'**aucune** enveloppe pour le lire.
- Pour obtenir des liaisons vers ses propriétés (un `TextField`), déclarez-le `@Bindable var panier: Panier` puis écrivez `$panier.propriete`.
- Pour le rendre disponible à toute une hiérarchie : `.environment(panier)` sur un parent, puis `@Environment(Panier.self) private var panier` dans n'importe quel descendant.

### ObservableObject (versions plus anciennes d'iOS)

Avant iOS 17, on utilisait le protocole `ObservableObject` (framework Combine), toujours très présent dans le code existant :

```swift
final class PanierClassique: ObservableObject {
    @Published var articles: [String] = []
}

struct BoutiqueClassiqueView: View {
    @StateObject private var panier = PanierClassique()

    var body: some View {
        ResumeClassiqueView(panier: panier)
    }
}

struct ResumeClassiqueView: View {
    @ObservedObject var panier: PanierClassique

    var body: some View {
        Text("\(panier.articles.count) article(s)")
    }
}
```

| Besoin | `@Observable` | `ObservableObject` |
|---|---|---|
| Déclarer une propriété observée | toute propriété `var` | `@Published var` |
| La vue qui crée le modèle | `@State` | `@StateObject` |
| Une vue qui le reçoit | propriété simple (ou `@Bindable`) | `@ObservedObject` |
| Injection dans la hiérarchie | `.environment(x)` / `@Environment(Type.self)` | `.environmentObject(x)` / `@EnvironmentObject` |
| Rafraîchissement | vues qui lisent la propriété modifiée | vues qui observent l'objet entier |

> Ne mélangez pas les deux enveloppes : `@StateObject` avec une classe `@Observable`, ou `@State` avec un `ObservableObject`, ne donnent pas le comportement attendu. Pour un nouveau projet ciblant iOS 17 ou plus, `@Observable` est l'approche recommandée par Apple ; vérifiez la version minimale exigée dans la documentation au moment de votre projet.

## L'environnement

SwiftUI transmet aussi des valeurs **système** par l'environnement : schéma de couleurs, taille de texte, langue, action de fermeture d'une feuille…

```swift
struct EnTeteView: View {
    @Environment(\.colorScheme) private var schema

    var body: some View {
        Text(schema == .dark ? "Mode sombre" : "Mode clair")
    }
}
```

## L'architecture MVVM

À mesure qu'une application grandit, on sépare les responsabilités. L'architecture **MVVM** (*Model – View – ViewModel*) est très répandue en iOS :

| Couche | Contenu | En Swift |
|---|---|---|
| **Model** | les données et les règles métier | structures (`Livre`, `Tache`), services réseau ou de stockage |
| **View** | l'affichage, sans logique métier | vues SwiftUI |
| **ViewModel** | l'état d'un écran et les actions possibles | classe `@Observable` (ou `ObservableObject`), souvent `@MainActor` |

```swift
struct Tache: Identifiable {
    let id = UUID()
    var titre: String
    var terminee = false
}

@MainActor
@Observable
final class TachesViewModel {
    private(set) var taches: [Tache] = []
    var nouveauTitre = ""

    var peutAjouter: Bool {
        !nouveauTitre.trimmingCharacters(in: .whitespaces).isEmpty
    }

    func ajouter() {
        guard peutAjouter else { return }
        taches.append(Tache(titre: nouveauTitre))
        nouveauTitre = ""
    }

    func basculer(_ tache: Tache) {
        if let index = taches.firstIndex(where: { $0.id == tache.id }) {
            taches[index].terminee.toggle()
        }
    }
}

struct TachesView: View {
    @State private var modele = TachesViewModel()

    var body: some View {
        VStack {
            HStack {
                TextField("Nouvelle tâche", text: $modele.nouveauTitre)
                    .textFieldStyle(.roundedBorder)
                Button("Ajouter") { modele.ajouter() }
                    .disabled(!modele.peutAjouter)
            }
            List(modele.taches) { tache in
                Button {
                    modele.basculer(tache)
                } label: {
                    Label(tache.titre, systemImage: tache.terminee ? "checkmark.circle.fill" : "circle")
                }
            }
        }
        .padding()
    }
}
```

La vue ne fait qu'**afficher** et **relayer** les actions ; les règles (titre non vide, bascule) vivent dans le ViewModel, qui peut être testé sans interface (module 5). `private(set)` permet à la vue de lire `taches` sans pouvoir la modifier directement. `UUID()` génère un identifiant unique, utile à `Identifiable`.

> MVVM n'est pas une obligation. Pour un petit écran, quelques `@State` dans la vue suffisent ; introduisez un ViewModel quand la logique devient significative ou doit être testée.

## À retenir

- L'interface reflète l'état : on modifie les données, SwiftUI redessine.
- `@State private` pour l'état local ; `$valeur` crée une liaison, reçue avec `@Binding`.
- iOS 17 et plus : classe `@Observable`, possédée avec `@State`, reçue telle quelle ou avec `@Bindable`, partagée par `.environment`.
- Versions antérieures : `ObservableObject` + `@Published`, `@StateObject`, `@ObservedObject`, `@EnvironmentObject`.
- MVVM : Model (données), View (affichage), ViewModel (état et actions d'un écran, souvent `@MainActor`).

## Exercices

### Exercice 1 — Un interrupteur de thème

Créez une vue avec un `@State` booléen `modeConcentration` et un `Toggle` ; affichez en dessous « Notifications suspendues » ou « Notifications actives ».

```solution-swift
struct ConcentrationView: View {
    @State private var modeConcentration = false

    var body: some View {
        Form {
            Toggle("Mode concentration", isOn: $modeConcentration)
            Text(modeConcentration ? "Notifications suspendues" : "Notifications actives")
        }
    }
}
```

### Exercice 2 — Choisir l'enveloppe

Pour chaque cas, indiquez l'enveloppe à utiliser (application ciblant iOS 17) : a) le texte d'un champ de recherche propre à un écran ; b) une sous-vue qui doit modifier ce texte ; c) un modèle `Utilisateur` créé à la racine et lu par de nombreux écrans.

```solution-text
a) @State private var recherche = "" dans l'écran qui possède la donnée.
b) @Binding var recherche: String dans la sous-vue, appelée avec $recherche.
c) Une classe @Observable créée avec @State à la racine, injectée par .environment(utilisateur),
   puis lue avec @Environment(Utilisateur.self) private var utilisateur.
```

### Exercice 3 — Un ViewModel de minuteur

Écrivez un ViewModel `@Observable` `MinuteurViewModel` avec une propriété `secondes` (60 au départ), une méthode `decrementer()` qui ne descend pas sous zéro et une propriété calculée `estTermine`.

```solution-swift
import Observation

@MainActor
@Observable
final class MinuteurViewModel {
    private(set) var secondes = 60

    var estTermine: Bool { secondes == 0 }

    func decrementer() {
        guard secondes > 0 else { return }
        secondes -= 1
    }
}
```
"""

M4_L2 = r"""
## Des données identifiables

Pour afficher une collection, SwiftUI doit savoir **quel élément est lequel** d'un rafraîchissement à l'autre : c'est ce qui lui permet d'animer une suppression ou de conserver la sélection. Le plus simple est de rendre vos modèles conformes à `Identifiable`, qui exige une propriété `id` unique et stable.

```swift
struct Contact: Identifiable, Hashable {
    let id = UUID()
    var nom: String
    var telephone: String
}
```

`Hashable` servira à la navigation par valeur, plus loin dans cette leçon.

## List et ForEach

```swift
struct ContactsSimplesView: View {
    let contacts = [
        Contact(nom: "Amina Benali", telephone: "01 00 00 00 01"),
        Contact(nom: "Lucas Martin", telephone: "01 00 00 00 02"),
    ]

    var body: some View {
        List(contacts) { contact in
            VStack(alignment: .leading) {
                Text(contact.nom).font(.headline)
                Text(contact.telephone).foregroundStyle(.secondary)
            }
        }
    }
}
```

`List(collection) { … }` convient à une liste homogène. Pour mélanger contenu fixe et dynamique, ou ajouter des actions, on utilise `List { ForEach(…) }`. Quelques comportements s'obtiennent en un modificateur :

- `.onDelete { positions in … }` sur un `ForEach` : suppression par balayage ;
- `.swipeActions { … }` sur une ligne : boutons personnalisés au balayage ;
- `.searchable(text: $recherche)` : champ de recherche dans la barre de navigation ;
- `.refreshable { await … }` : « tirer pour actualiser », avec du code asynchrone.

## La navigation avec NavigationStack

`NavigationStack` (iOS 16 et versions ultérieures) gère une **pile** d'écrans : chaque lien pousse un écran par-dessus, le bouton Retour le retire. Elle remplace `NavigationView`, obsolète, que vous croiserez dans d'anciens projets.

La forme recommandée sépare le **lien**, qui transporte une valeur, de la **destination**, déclarée une fois pour un type de valeur :

```swift
struct ContactsView: View {
    @State private var contacts = [
        Contact(nom: "Amina Benali", telephone: "01 00 00 00 01"),
        Contact(nom: "Lucas Martin", telephone: "01 00 00 00 02"),
    ]
    @State private var afficheAjout = false

    var body: some View {
        NavigationStack {
            List {
                ForEach(contacts) { contact in
                    NavigationLink(value: contact) {
                        Text(contact.nom)
                    }
                }
                .onDelete { positions in
                    contacts.remove(atOffsets: positions)
                }
            }
            .navigationTitle("Contacts")
            .navigationDestination(for: Contact.self) { contact in
                DetailContactView(contact: contact)
            }
            .toolbar {
                Button {
                    afficheAjout = true
                } label: {
                    Label("Ajouter", systemImage: "plus")
                }
            }
            .sheet(isPresented: $afficheAjout) {
                AjoutContactView { nouveau in
                    contacts.append(nouveau)
                }
            }
        }
    }
}

struct DetailContactView: View {
    let contact: Contact

    var body: some View {
        Form {
            LabeledContent("Téléphone", value: contact.telephone)
        }
        .navigationTitle(contact.nom)
    }
}
```

- `.navigationTitle` se place sur le **contenu** de la pile, pas sur la pile elle-même.
- `NavigationLink(value:)` exige une valeur `Hashable` ; `.navigationDestination(for:)` indique quelle vue construire pour ce type.
- `.toolbar` ajoute des boutons à la barre de navigation. Le `Label` fournit à la fois l'icône affichée et le texte lu par VoiceOver.
- `LabeledContent` (iOS 16) aligne un libellé et une valeur dans un formulaire.

Il existe aussi une forme plus directe, pratique pour un lien isolé : `NavigationLink { DetailContactView(contact: c) } label: { Text(c.nom) }`.

## Naviguer par programme

En liant la pile à un tableau, vous contrôlez la navigation depuis le code : ajouter un élément pousse un écran, vider le tableau revient à la racine.

```swift
struct NavigationProgrammeeView: View {
    @State private var chemin: [Contact] = []
    let premier = Contact(nom: "Amina Benali", telephone: "01 00 00 00 01")

    var body: some View {
        NavigationStack(path: $chemin) {
            Button("Ouvrir la fiche d'Amina") {
                chemin.append(premier)
            }
            .navigationDestination(for: Contact.self) { contact in
                DetailContactView(contact: contact)
            }
        }
    }
}
```

Pour des écrans de types différents, utilisez `NavigationPath`, un chemin qui accepte toute valeur `Hashable`. Sur iPad et Mac, `NavigationSplitView` propose une présentation en colonnes.

## Les feuilles modales : sheet

Une **feuille** (*sheet*) présente un écran par-dessus le contenu actuel, pour une tâche ponctuelle : créer, modifier, choisir. Deux formes :

- `.sheet(isPresented: $booleen) { … }` : affichée tant que le booléen vaut `true` ;
- `.sheet(item: $element) { element in … }` : affichée quand l'optionnel contient une valeur (qui doit être `Identifiable`), et transmise à la feuille.

La feuille se ferme d'elle-même quand l'utilisateur la fait glisser vers le bas ; pour la fermer par un bouton, elle utilise l'action `dismiss` de l'environnement :

```swift
struct AjoutContactView: View {
    let surValidation: (Contact) -> Void
    @Environment(\.dismiss) private var dismiss
    @State private var nom = ""
    @State private var telephone = ""

    var body: some View {
        NavigationStack {
            Form {
                TextField("Nom", text: $nom)
                TextField("Téléphone", text: $telephone)
                    .keyboardType(.phonePad)
            }
            .navigationTitle("Nouveau contact")
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Annuler") { dismiss() }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Enregistrer") {
                        surValidation(Contact(nom: nom, telephone: telephone))
                        dismiss()
                    }
                    .disabled(nom.isEmpty)
                }
            }
        }
    }
}
```

La feuille ne modifie pas directement la liste : elle reçoit une closure `surValidation`, appelée avec le nouveau contact. La source de vérité reste dans `ContactsView`. Le `NavigationStack` interne sert uniquement à afficher un titre et une barre d'outils dans la feuille.

## Les alertes et confirmations

```swift
struct SuppressionView: View {
    @State private var confirme = false

    var body: some View {
        Button("Supprimer le compte", role: .destructive) {
            confirme = true
        }
        .alert("Supprimer le compte ?", isPresented: $confirme) {
            Button("Supprimer", role: .destructive) { /* suppression */ }
            Button("Annuler", role: .cancel) { }
        } message: {
            Text("Cette action est définitive.")
        }
    }
}
```

Le rôle `.destructive` affiche le bouton en rouge, `.cancel` le place comme choix d'annulation. `.confirmationDialog` présente une liste de choix similaire, sous forme de feuille d'actions.

## À retenir

- Rendez vos modèles `Identifiable` (et `Hashable` pour la navigation par valeur).
- `List` + `ForEach` ; `.onDelete`, `.swipeActions`, `.searchable` et `.refreshable` enrichissent une liste.
- `NavigationStack` (iOS 16+) : `NavigationLink(value:)` + `.navigationDestination(for:)` ; `path:` pour naviguer par programme.
- `.sheet(isPresented:)` ou `.sheet(item:)` ; `@Environment(\.dismiss)` pour fermer.
- `.alert` avec des boutons à rôle (`.destructive`, `.cancel`) pour confirmer une action.

## Exercices

### Exercice 1 — Une liste de villes navigable

Affichez une liste de villes (`struct Ville: Identifiable, Hashable` avec `nom` et `pays`) ; un toucher ouvre une vue de détail affichant le pays.

```solution-swift
struct Ville: Identifiable, Hashable {
    let id = UUID()
    let nom: String
    let pays: String
}

struct VillesView: View {
    let villes = [Ville(nom: "Lyon", pays: "France"), Ville(nom: "Genève", pays: "Suisse")]

    var body: some View {
        NavigationStack {
            List(villes) { ville in
                NavigationLink(ville.nom, value: ville)
            }
            .navigationTitle("Villes")
            .navigationDestination(for: Ville.self) { ville in
                Text("\(ville.nom) se trouve en \(ville.pays).")
                    .navigationTitle(ville.nom)
            }
        }
    }
}
```

### Exercice 2 — Modifier dans une feuille

On veut ouvrir une feuille d'édition pour le contact touché. Quel état et quel modificateur utiliser ?

```solution-swift
// Un optionnel qui contient le contact à modifier, et la forme item: de sheet.
@State private var contactEnEdition: Contact?

// Dans la liste : Button(contact.nom) { contactEnEdition = contact }

// Sur la liste :
// .sheet(item: $contactEnEdition) { contact in
//     EditionContactView(contact: contact)
// }
// Contact est Identifiable : SwiftUI présente la feuille dès que l'optionnel reçoit une valeur
// et le remet à nil quand la feuille se ferme.
```

### Exercice 3 — Revenir à la racine

Dans une application dont la pile est `NavigationStack(path: $chemin)` avec `@State private var chemin: [Contact]`, comment revenir à l'écran d'accueil en un toucher, depuis n'importe quel niveau ?

```solution-text
Il suffit de vider le chemin : chemin.removeAll().
La pile est liée au tableau : sans élément, seul l'écran racine reste affiché.
Si le bouton se trouve dans un écran profond, transmettez-lui une liaison (@Binding) vers chemin,
ou une closure qui effectue cette remise à zéro.
```
"""

M4_L3 = r"""
## Les formulaires

`Form` regroupe des contrôles de saisie avec la présentation standard des Réglages d'iOS. On les organise en sections :

```swift
enum Niveau: String, CaseIterable, Identifiable {
    case debutant = "Débutant"
    case intermediaire = "Intermédiaire"
    case avance = "Avancé"
    var id: Self { self }
}

struct InscriptionView: View {
    @State private var nom = ""
    @State private var email = ""
    @State private var motDePasse = ""
    @State private var niveau = Niveau.debutant
    @State private var heuresParSemaine = 3
    @State private var newsletter = false

    var body: some View {
        Form {
            Section("Identité") {
                TextField("Nom", text: $nom)
                    .textContentType(.name)
                TextField("Adresse e-mail", text: $email)
                    .keyboardType(.emailAddress)
                    .textContentType(.emailAddress)
                    .textInputAutocapitalization(.never)
                SecureField("Mot de passe", text: $motDePasse)
                    .textContentType(.newPassword)
            }
            Section("Préférences") {
                Picker("Niveau", selection: $niveau) {
                    ForEach(Niveau.allCases) { niveau in
                        Text(niveau.rawValue).tag(niveau)
                    }
                }
                Stepper("\(heuresParSemaine) h par semaine", value: $heuresParSemaine, in: 1...20)
                Toggle("Recevoir la lettre d'information", isOn: $newsletter)
            }
        }
    }
}
```

- `TextField` et `SecureField` (texte masqué) se lient à un `String`.
- `.keyboardType` choisit le clavier ; `.textContentType` aide iOS à proposer le remplissage automatique (adresse, mot de passe généré…).
- `.textInputAutocapitalization(.never)` évite la majuscule automatique dans un e-mail.
- `Picker` se lie à une valeur ; `.tag` associe chaque option à cette valeur. L'énumération est `Identifiable` grâce à `var id: Self { self }`.
- `Stepper`, `Toggle`, `DatePicker` et `Slider` complètent la palette.

## Valider la saisie

La validation la plus lisible passe par des **propriétés calculées** : elles sont réévaluées automatiquement à chaque changement d'état.

```swift
extension InscriptionView {
    var nomNettoye: String {
        nom.trimmingCharacters(in: .whitespacesAndNewlines)
    }

    var erreurEmail: String? {
        if email.isEmpty { return nil }                   // pas d'erreur avant la saisie
        let morceaux = email.split(separator: "@")
        guard morceaux.count == 2, morceaux[1].contains(".") else {
            return "Adresse e-mail invalide."
        }
        return nil
    }

    var formulaireValide: Bool {
        !nomNettoye.isEmpty && !email.isEmpty && erreurEmail == nil && motDePasse.count >= 12
    }
}
```

On affiche ensuite le message sous le champ et l'on désactive le bouton tant que le formulaire est incomplet :

```swift
Section {
    TextField("Adresse e-mail", text: $email)
    if let erreurEmail {
        Text(erreurEmail)
            .font(.footnote)
            .foregroundStyle(.red)
    }
}
Section {
    Button("Créer mon compte") { /* envoi */ }
        .disabled(!formulaireValide)
}
```

> Ce contrôle d'e-mail est volontairement simple : il évite les fautes de frappe évidentes, sans prétendre valider toutes les adresses. La vérification réelle se fait côté serveur (par exemple en envoyant un lien de confirmation). De même, ne stockez jamais un mot de passe en clair dans l'application.

Bonnes pratiques : ne montrez pas d'erreur avant que l'utilisateur ait commencé à saisir ; expliquez **comment corriger** (« 12 caractères minimum ») plutôt que de dire seulement « invalide » ; ne vous fiez pas à la couleur seule pour signaler une erreur. Avec `@FocusState`, vous pouvez en outre déplacer le curseur d'un champ au suivant, et `.onSubmit` réagit à la touche Retour.

## Les images

Une image ajoutée au catalogue `Assets.xcassets` s'affiche par son nom. Par défaut, elle garde sa taille d'origine : il faut la rendre redimensionnable et choisir comment elle remplit son cadre.

```swift
Image("couverture")
    .resizable()
    .scaledToFit()          // entière, proportions conservées
    .frame(maxWidth: 200)

Image("portrait")
    .resizable()
    .scaledToFill()         // remplit le cadre, quitte à rogner
    .frame(width: 80, height: 80)
    .clipShape(Circle())
```

Les **SF Symbols** (`Image(systemName:)`) sont des icônes vectorielles qui suivent la taille et la graisse du texte : `.font(.title)` les agrandit, `.symbolRenderingMode(.hierarchical)` les nuance.

Pour une image distante, `AsyncImage` (iOS 15+) télécharge et affiche, avec un contenu d'attente :

```swift
AsyncImage(url: URL(string: "https://www.example.com/couverture.jpg")) { image in
    image
        .resizable()
        .scaledToFit()
} placeholder: {
    ProgressView()
}
.frame(width: 120, height: 180)
```

`AsyncImage` est pratique mais ne met pas les images en cache de façon configurable : pour une longue liste d'images, une solution de cache dédiée est souvent nécessaire.

## Dynamic Type : un texte qui s'adapte

Dans *Réglages > Accessibilité*, l'utilisateur peut augmenter la taille du texte, parfois beaucoup. C'est la fonctionnalité **Dynamic Type**. Pour la respecter :

- Utilisez les **styles de texte** (`.largeTitle`, `.title`, `.headline`, `.body`, `.callout`, `.footnote`, `.caption`…) plutôt que des tailles fixes : `.font(.system(size: 17))` ne s'adapte pas.
- Pour une dimension qui doit suivre la taille du texte (icône, marge), utilisez `@ScaledMetric` :

```swift
struct LigneAvecIcone: View {
    @ScaledMetric private var tailleIcone: CGFloat = 24

    var body: some View {
        HStack {
            Image(systemName: "book")
                .resizable()
                .scaledToFit()
                .frame(width: tailleIcone, height: tailleIcone)
                .accessibilityHidden(true)
            Text("Mes lectures")
        }
    }
}
```

- Évitez les hauteurs fixes sur les conteneurs de texte, et laissez le texte passer à la ligne.
- Pour les très grandes tailles, une disposition horizontale peut devenir verticale : `@Environment(\.dynamicTypeSize)` et sa propriété `isAccessibilitySize` permettent d'adapter la mise en page.
- Testez en aperçu avec `.dynamicTypeSize(.accessibility3)`, ou via les variantes proposées par le canevas d'Xcode.

## VoiceOver : une interface qui se lit

**VoiceOver** est le lecteur d'écran intégré à iOS : il énonce les éléments touchés et permet de naviguer sans voir l'écran. Les contrôles standard de SwiftUI sont lus correctement ; votre rôle est de compléter ce qui manque.

```swift
HStack {
    Image(systemName: "star.fill")
        .foregroundStyle(.yellow)
        .accessibilityHidden(true)               // décoratif : le texte suffit
    Text("4,5")
    Text("(120 avis)")
}
.accessibilityElement(children: .combine)        // lu en une seule fois

Button {
    // ajouter aux favoris
} label: {
    Image(systemName: "heart")
}
.accessibilityLabel("Ajouter aux favoris")       // sinon, VoiceOver lit un nom d'icône peu clair

Text("Mes formations")
    .font(.title)
    .accessibilityAddTraits(.isHeader)           // navigation par titres
```

| Modificateur | Usage |
|---|---|
| `.accessibilityLabel("…")` | ce que l'élément **est** (bouton à icône seule, image porteuse de sens) |
| `.accessibilityHint("…")` | ce qui se passe si on l'active, quand ce n'est pas évident |
| `.accessibilityValue("…")` | la valeur courante (progression, note) |
| `.accessibilityHidden(true)` | masquer un élément décoratif |
| `.accessibilityElement(children: .combine)` | regrouper plusieurs vues en un seul élément |
| `.accessibilityAddTraits(.isHeader)` | signaler un titre |

Pour vérifier : activez VoiceOver sur un appareil (dans les réglages d'accessibilité), ou utilisez l'**Accessibility Inspector** fourni avec Xcode, qui fonctionne aussi avec le simulateur. Pensez également au contraste des couleurs et à des zones tactiles suffisantes : les recommandations d'Apple (*Human Interface Guidelines*) préconisent au moins 44 × 44 points.

## À retenir

- `Form` + `Section` ; `TextField`, `SecureField`, `Picker` (avec `.tag`), `Stepper`, `Toggle`, `DatePicker`.
- Validez avec des propriétés calculées, affichez des messages utiles et désactivez le bouton avec `.disabled`.
- Images : `.resizable()` puis `.scaledToFit()` ou `.scaledToFill()` ; SF Symbols ; `AsyncImage` pour une URL.
- Dynamic Type : styles de texte, `@ScaledMetric`, pas de tailles ni de hauteurs fixes.
- VoiceOver : `accessibilityLabel` pour les icônes seules, `accessibilityHidden` pour le décoratif, `children: .combine` pour regrouper.

## Exercices

### Exercice 1 — Formulaire de contact

Créez un formulaire avec un nom, un message (`TextField` avec `axis: .vertical` pour plusieurs lignes) et un bouton « Envoyer » désactivé si l'un des deux est vide (espaces ignorés).

```solution-swift
struct FormulaireContactView: View {
    @State private var nom = ""
    @State private var message = ""

    private var estValide: Bool {
        !nom.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty &&
        !message.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty
    }

    var body: some View {
        Form {
            TextField("Nom", text: $nom)
            TextField("Message", text: $message, axis: .vertical)
                .lineLimit(3...8)
            Button("Envoyer") { /* envoi */ }
                .disabled(!estValide)
        }
    }
}
// TextField(axis:) et lineLimit(_: ClosedRange) sont disponibles à partir d'iOS 16.
```

### Exercice 2 — Rendre accessible

Cette ligne affiche une icône de téléchargement seule et un pourcentage. Que lit VoiceOver, et comment l'améliorer ?

```swift
HStack {
    Image(systemName: "arrow.down.circle")
    Text("40 %")
}
```

```solution-swift
// VoiceOver lirait deux éléments séparés, dont un nom d'icône peu parlant.
HStack {
    Image(systemName: "arrow.down.circle")
        .accessibilityHidden(true)
    Text("40 %")
}
.accessibilityElement(children: .ignore)
.accessibilityLabel("Téléchargement")
.accessibilityValue("40 pour cent")
// Un seul élément, avec un libellé clair et une valeur.
```

### Exercice 3 — Tailles fixes

Pourquoi cette vue pose-t-elle problème avec Dynamic Type ? Corrigez-la.

```swift
Text("Bienvenue dans votre espace de formation")
    .font(.system(size: 16))
    .frame(height: 20)
```

```solution-swift
// La taille fixe ignore le réglage de l'utilisateur, et la hauteur fixe tronque le texte
// dès qu'il passe sur deux lignes.
Text("Bienvenue dans votre espace de formation")
    .font(.body)
// Le style .body suit Dynamic Type, et la hauteur s'adapte au contenu.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Données, réseau et publication
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Le format JSON et Codable

La plupart des API web échangent des données au format **JSON**. Voici la réponse d'une API de livres (fictive) :

```json
{
  "id": 42,
  "titre": "Le Phare",
  "auteur": "Inès Morel",
  "annee_parution": 2019,
  "note_moyenne": 4.5,
  "disponible": true,
  "tags": ["roman", "mer"]
}
```

Swift convertit ce texte en structure grâce au protocole **`Codable`** (alias de `Decodable & Encodable`). Il suffit que les noms et types des propriétés correspondent aux clés du JSON :

```swift
import Foundation

struct Livre: Codable, Identifiable, Hashable {
    let id: Int
    let titre: String
    let auteur: String
    let anneeParution: Int
    let noteMoyenne: Double?      // absente ou null : nil
    let disponible: Bool
    let tags: [String]
}

let decodeur = JSONDecoder()
decodeur.keyDecodingStrategy = .convertFromSnakeCase   // annee_parution -> anneeParution
// let livre = try decodeur.decode(Livre.self, from: donnees)
// let livres = try decodeur.decode([Livre].self, from: donnees)   // pour un tableau JSON
```

- Une propriété **optionnelle** accepte une clé absente ou `null` ; une propriété non optionnelle absente fait échouer le décodage.
- `.convertFromSnakeCase` traduit les clés `avec_soulignes` en `camelCase`, la convention Swift.
- Les structures imbriquées sont décodées automatiquement si elles sont elles-mêmes `Codable`.

Pour des noms vraiment différents, déclarez une énumération `CodingKeys` (sans la stratégie ci-dessus) :

```swift
struct Auteur: Codable {
    let nom: String
    let pays: String

    enum CodingKeys: String, CodingKey {
        case nom = "full_name"
        case pays = "country"
    }
}
```

Quand le décodage échoue, Swift lance une `DecodingError` qui précise la cause : clé absente (`keyNotFound`), type inattendu (`typeMismatch`), valeur `null` inattendue (`valueNotFound`) ou JSON mal formé (`dataCorrupted`). Afficher `error` dans la console pendant le développement fait gagner beaucoup de temps.

Pour envoyer des données, `JSONEncoder().encode(valeur)` produit l'inverse : des octets (`Data`) au format JSON. Pour les dates, choisissez la stratégie correspondant au format de l'API (par exemple `decodeur.dateDecodingStrategy = .iso8601`).

## Appeler une API avec URLSession

`URLSession` est le client HTTP du système. Depuis iOS 15, il propose des méthodes `async` :

```swift
enum ErreurAPI: LocalizedError {
    case reseau
    case reponseInvalide(code: Int)
    case donneesIllisibles

    var errorDescription: String? {
        switch self {
        case .reseau:
            return "Connexion impossible. Vérifiez votre accès à Internet."
        case .reponseInvalide(let code):
            return "Le serveur a répondu avec une erreur (code \(code))."
        case .donneesIllisibles:
            return "Les données reçues sont illisibles."
        }
    }
}

struct ClientLivres {
    let urlBase: URL

    func livres() async throws -> [Livre] {
        let url = urlBase.appendingPathComponent("livres")

        let resultat: (Data, URLResponse)
        do {
            resultat = try await URLSession.shared.data(from: url)
        } catch {
            throw ErreurAPI.reseau
        }
        let (donnees, reponse) = resultat

        guard let http = reponse as? HTTPURLResponse else {
            throw ErreurAPI.reponseInvalide(code: -1)
        }
        guard (200..<300).contains(http.statusCode) else {
            throw ErreurAPI.reponseInvalide(code: http.statusCode)
        }

        do {
            let decodeur = JSONDecoder()
            decodeur.keyDecodingStrategy = .convertFromSnakeCase
            return try decodeur.decode([Livre].self, from: donnees)
        } catch {
            throw ErreurAPI.donneesIllisibles
        }
    }
}
```

Points importants :

- `data(from:)` renvoie un **tuple** : les octets reçus et la réponse.
- Une réponse 404 ou 500 **n'est pas** une erreur pour `URLSession` : la requête a abouti. C'est à vous de vérifier le **code de statut** HTTP.
- Chaque étape (réseau, statut, décodage) produit une erreur distincte, ce qui permet un message précis.
- Par défaut, iOS exige des connexions **HTTPS** (*App Transport Security*). N'affaiblissez pas ce réglage sans raison solide.

Pour une requête `POST`, construisez une `URLRequest` :

```swift
struct NouvelAvis: Codable {
    let livreId: Int
    let note: Int
    let commentaire: String
}

func envoyer(_ avis: NouvelAvis, a url: URL) async throws {
    var requete = URLRequest(url: url)
    requete.httpMethod = "POST"
    requete.setValue("application/json", forHTTPHeaderField: "Content-Type")
    requete.httpBody = try JSONEncoder().encode(avis)

    let (_, reponse) = try await URLSession.shared.data(for: requete)
    guard let http = reponse as? HTTPURLResponse, (200..<300).contains(http.statusCode) else {
        throw ErreurAPI.reponseInvalide(code: (reponse as? HTTPURLResponse)?.statusCode ?? -1)
    }
}
```

> Ne placez jamais de clé d'API secrète dans le code d'une application : le paquet installé sur le téléphone peut être analysé. Un secret doit rester sur un serveur que vous contrôlez.

## Un service remplaçable

Pour développer sans serveur, et pour tester, on décrit le service par un **protocole** et l'on prévoit deux implémentations : la vraie, et une **fictive** qui renvoie des données en mémoire.

```swift
protocol ServiceLivres: Sendable {
    func chargerLivres() async throws -> [Livre]
}

extension ClientLivres: ServiceLivres {
    func chargerLivres() async throws -> [Livre] {
        try await livres()
    }
}

struct ServiceLivresEnMemoire: ServiceLivres {
    var livres: [Livre] = []
    var erreur: ErreurAPI? = nil

    func chargerLivres() async throws -> [Livre] {
        if let erreur { throw erreur }
        return livres
    }
}
```

Le reste de l'application ne connaît que `ServiceLivres` : passer de l'un à l'autre ne change qu'une ligne.

## Représenter les états de chargement

Un écran qui charge des données passe par plusieurs états. Une énumération à valeurs associées les décrit sans ambiguïté, mieux qu'une collection de booléens (`estEnChargement`, `aEchoue`…) qui peuvent se contredire :

```swift
import Observation

@MainActor
@Observable
final class LivresViewModel {
    enum Etat {
        case chargement
        case charge([Livre])
        case erreur(String)
    }

    private(set) var etat: Etat = .chargement
    private let service: any ServiceLivres

    init(service: any ServiceLivres) {
        self.service = service
    }

    func charger() async {
        etat = .chargement
        do {
            let livres = try await service.chargerLivres()
            etat = .charge(livres)
        } catch {
            etat = .erreur(error.localizedDescription)
        }
    }
}
```

La vue affiche simplement l'état courant :

```swift
import SwiftUI

struct ListeLivresView: View {
    let modele: LivresViewModel

    var body: some View {
        Group {
            switch modele.etat {
            case .chargement:
                ProgressView("Chargement…")
            case .erreur(let message):
                VStack(spacing: 12) {
                    Text(message)
                        .multilineTextAlignment(.center)
                    Button("Réessayer") {
                        Task { await modele.charger() }
                    }
                }
                .padding()
            case .charge(let livres):
                List(livres) { livre in
                    Text(livre.titre)
                }
            }
        }
        .task {
            await modele.charger()
        }
    }
}
```

- `.task` lance le chargement à l'apparition de la vue et l'annule si elle disparaît avant la fin.
- `switch` dans `body` est autorisé : chaque cas produit une vue différente. `Group` permet d'appliquer `.task` à l'ensemble.
- Un cas « liste vide » mérite souvent son propre message. À partir d'iOS 17, `ContentUnavailableView` fournit une présentation standard pour ces écrans vides.
- `error.localizedDescription` renvoie le texte d'`errorDescription` pour une `LocalizedError`.

## À retenir

- `Codable` convertit JSON et structures ; optionnels pour les clés facultatives, `.convertFromSnakeCase` ou `CodingKeys` pour les noms.
- `try await URLSession.shared.data(from:)` (ou `data(for:)` avec une `URLRequest`) ; vérifiez toujours le code HTTP.
- Distinguez les erreurs réseau, de statut et de décodage, avec des messages via `LocalizedError`.
- Un protocole de service permet une implémentation fictive pour développer et tester.
- Une énumération `Etat` (chargement, chargé, erreur) pilote l'écran ; `.task` déclenche le chargement.

## Exercices

### Exercice 1 — Modéliser un JSON

Écrivez la structure `Codable` correspondant à ce JSON, sachant que `telephone` peut être absent.

```json
{ "id": 3, "nom_complet": "Karim Haddad", "ville": "Marseille", "telephone": null }
```

```solution-swift
struct Formateur: Codable, Identifiable {
    let id: Int
    let nomComplet: String
    let ville: String
    let telephone: String?
}
// Avec decodeur.keyDecodingStrategy = .convertFromSnakeCase pour nom_complet -> nomComplet.
// telephone est optionnel : la valeur null (ou une clé absente) donne nil.
```

### Exercice 2 — Le piège du statut

Un développeur s'étonne : son application affiche « Les données reçues sont illisibles » alors que le serveur était en maintenance (réponse 503 avec une page HTML). Qu'a-t-il oublié ?

```solution-text
Il n'a pas vérifié le code de statut HTTP. Pour URLSession, une réponse 503 est une requête réussie :
les octets reçus (une page HTML) sont passés au décodeur JSON, qui échoue.
En contrôlant (200..<300).contains(http.statusCode) avant de décoder, on lance ErreurAPI.reponseInvalide(code: 503)
et l'on peut afficher un message adapté (« Service momentanément indisponible »).
```

### Exercice 3 — Un état vide

Ajoutez à la vue `ListeLivresView` l'affichage d'un message « Aucun livre pour le moment » quand le chargement réussit mais que la liste est vide.

```solution-swift
case .charge(let livres):
    if livres.isEmpty {
        Text("Aucun livre pour le moment")
            .foregroundStyle(.secondary)
    } else {
        List(livres) { livre in
            Text(livre.titre)
        }
    }
// Variante à partir d'iOS 17 :
// ContentUnavailableView("Aucun livre", systemImage: "books.vertical",
//                        description: Text("Revenez plus tard."))
```
"""

M5_L2 = r"""
## Choisir où stocker

Une application doit souvent conserver des informations entre deux lancements. L'outil dépend de la nature des données :

| Besoin | Outil |
|---|---|
| Petits réglages (thème, tri choisi, identifiants de favoris) | `UserDefaults`, `@AppStorage` |
| Documents ou listes de taille modeste | fichiers JSON (`Codable` + `FileManager`) |
| Données structurées nombreuses, avec requêtes et relations | SwiftData (ou Core Data, plus ancien) |
| Secrets : jetons d'accès, mots de passe | le **trousseau** (*Keychain*) |

## UserDefaults et @AppStorage

`UserDefaults` stocke de petites valeurs simples (`Bool`, `Int`, `Double`, `String`, `Data`, tableaux et dictionnaires de ces types), associées à une clé :

```swift
let defaults = UserDefaults.standard
defaults.set(true, forKey: "aVuIntroduction")
defaults.set([3, 7, 42], forKey: "favoris")

let aVu = defaults.bool(forKey: "aVuIntroduction")             // false si la clé est absente
let favoris = defaults.array(forKey: "favoris") as? [Int] ?? []
```

En SwiftUI, `@AppStorage` lie directement une propriété à `UserDefaults` et redessine la vue à chaque changement :

```swift
struct PreferencesView: View {
    @AppStorage("affichageCompact") private var affichageCompact = false

    var body: some View {
        Toggle("Affichage compact", isOn: $affichageCompact)
    }
}
```

> `UserDefaults` n'est **pas chiffré** de façon dédiée et n'est pas fait pour de gros volumes. N'y mettez ni mot de passe ni jeton d'authentification : utilisez le trousseau (*Keychain Services*), prévu pour cela.

Pour éviter les fautes de frappe, regroupez les clés dans des constantes (`enum Cles { static let favoris = "favoris" }`).

## Enregistrer dans un fichier

Chaque application dispose d'un dossier **Documents** privé. Avec `Codable`, enregistrer une liste dans un fichier JSON tient en quelques lignes :

```swift
import Foundation

struct Tache: Codable, Identifiable {
    var id = UUID()
    var titre: String
    var terminee = false
}

struct StockageTaches {
    private let url: URL = FileManager.default
        .urls(for: .documentDirectory, in: .userDomainMask)[0]
        .appendingPathComponent("taches.json")

    func enregistrer(_ taches: [Tache]) throws {
        let donnees = try JSONEncoder().encode(taches)
        try donnees.write(to: url, options: .atomic)
    }

    func charger() throws -> [Tache] {
        guard FileManager.default.fileExists(atPath: url.path) else {
            return []                        // premier lancement : pas encore de fichier
        }
        let donnees = try Data(contentsOf: url)
        return try JSONDecoder().decode([Tache].self, from: donnees)
    }
}
```

- `.atomic` écrit d'abord dans un fichier temporaire puis le renomme : un arrêt brutal ne laisse pas de fichier à moitié écrit.
- L'absence de fichier est un cas **normal** (premier lancement) ; un fichier illisible est une **vraie erreur**, que l'on propage plutôt que de la masquer.
- `id` est ici une `var` avec valeur par défaut, pour que le décodage puisse lire l'identifiant enregistré.

Écrire sur le disque à chaque frappe est inutile : enregistrez lors d'une action (ajout, suppression) ou quand l'application passe en arrière-plan (valeur `scenePhase` de l'environnement).

## SwiftData : un aperçu

**SwiftData** (iOS 17 et versions ultérieures) est le framework de persistance récent d'Apple, conçu pour SwiftUI. Il s'appuie sur des macros et reste en évolution : cet aperçu présente ses principes, consultez la documentation d'Apple pour le détail de votre version.

```swift
import SwiftData
import SwiftUI

@Model
final class Note {
    var texte: String
    var date: Date

    init(texte: String, date: Date = .now) {
        self.texte = texte
        self.date = date
    }
}

// Dans l'App : WindowGroup { NotesView() }.modelContainer(for: Note.self)

struct NotesView: View {
    @Environment(\.modelContext) private var contexte
    @Query(sort: \Note.date, order: .reverse) private var notes: [Note]

    var body: some View {
        List {
            ForEach(notes) { note in
                Text(note.texte)
            }
            .onDelete { positions in
                for index in positions {
                    contexte.delete(notes[index])
                }
            }
        }
        .toolbar {
            Button("Ajouter") {
                contexte.insert(Note(texte: "Nouvelle note"))
            }
        }
    }
}
```

- `@Model` transforme une classe en modèle persistant et observable.
- `.modelContainer(for:)` crée la base de données de l'application.
- `@Query` lit les objets et met la vue à jour automatiquement ; `modelContext` insère et supprime.

Pour les applications qui doivent fonctionner sur des versions plus anciennes d'iOS, **Core Data** reste la solution éprouvée.

## Tester avec XCTest

Un **test unitaire** vérifie automatiquement qu'une portion de code se comporte comme prévu. Les tests se placent dans une **cible de tests** du projet (cochez l'option à la création, ou ajoutez-la ensuite). **⌘U** exécute tous les tests ; un losange dans la marge de l'éditeur lance un test isolé.

Prenons une fonction de validation à tester :

```swift
enum Validation {
    static func motDePasseEstValide(_ motDePasse: String) -> Bool {
        motDePasse.count >= 12 && motDePasse.contains(where: { $0.isNumber })
    }
}
```

Avec **XCTest**, le framework historique, chaque test est une méthode commençant par `test` dans une sous-classe de `XCTestCase` :

```swift
import XCTest
@testable import MonApplication

final class ValidationTests: XCTestCase {
    func testMotDePasseTropCourtEstRefuse() {
        XCTAssertFalse(Validation.motDePasseEstValide("abc1"))
    }

    func testMotDePasseLongAvecChiffreEstAccepte() {
        XCTAssertTrue(Validation.motDePasseEstValide("cheval-batterie-7"))
    }

    @MainActor
    func testErreurDuServiceDonneUnEtatErreur() async {
        let service = ServiceLivresEnMemoire(erreur: .reseau)
        let modele = LivresViewModel(service: service)

        await modele.charger()

        guard case .erreur(let message) = modele.etat else {
            return XCTFail("Un état d'erreur était attendu")
        }
        XCTAssertFalse(message.isEmpty)
    }
}
```

- `@testable import` donne accès aux types internes de l'application (remplacez `MonApplication` par le nom de votre module).
- `XCTAssertEqual`, `XCTAssertTrue`, `XCTAssertNil`, `XCTAssertThrowsError` couvrent la plupart des besoins.
- Une méthode de test peut être `async` et `throws`. Le service en mémoire de la leçon précédente rend le ViewModel testable **sans réseau**.
- Un test suit le schéma *préparer, agir, vérifier* (*arrange, act, assert*), visible ci-dessus grâce aux lignes vides.

## Swift Testing : un aperçu

Les versions récentes d'Xcode intègrent aussi **Swift Testing**, un framework plus moderne fondé sur des macros. Les deux peuvent coexister dans un même projet :

```swift
import Testing
@testable import MonApplication

@Test func motDePasseTropCourtEstRefuse() {
    #expect(Validation.motDePasseEstValide("abc1") == false)
}

@Test("Mots de passe valides", arguments: ["cheval-batterie-7", "1234567890ab"])
func motsDePasseValides(motDePasse: String) {
    #expect(Validation.motDePasseEstValide(motDePasse))
}
```

- `@Test` marque une fonction de test, sans classe obligatoire ni préfixe `test`.
- `#expect(condition)` remplace la famille `XCTAssert…` et affiche les valeurs en cas d'échec ; `#require` arrête le test si une condition préalable échoue.
- `arguments:` exécute le même test pour plusieurs valeurs (tests paramétrés).

Les **tests d'interface** (cible *UI Tests*, framework XCTest) pilotent l'application comme un utilisateur : ils sont plus lents, réservez-les aux parcours essentiels.

## À retenir

- `UserDefaults` / `@AppStorage` pour de petits réglages ; jamais de secret : le trousseau est fait pour cela.
- Fichiers JSON : `JSONEncoder`, `write(to:options: .atomic)`, dossier Documents, et distinction entre fichier absent et fichier illisible.
- SwiftData (iOS 17+) : `@Model`, `.modelContainer`, `@Query`, `modelContext` ; Core Data pour les versions plus anciennes.
- XCTest : `XCTestCase`, méthodes `test…`, `XCTAssert…`, tests `async` ; **⌘U** lance les tests.
- Swift Testing : `@Test`, `#expect`, `#require`, tests paramétrés.

## Exercices

### Exercice 1 — Mémoriser le dernier onglet

Une application a trois onglets identifiés par un entier. Comment conserver l'onglet choisi d'un lancement à l'autre, en une ligne ?

```solution-swift
@AppStorage("ongletSelectionne") private var ongletSelectionne = 0
// Utilisé avec TabView(selection: $ongletSelectionne) { ... }
// La valeur est relue dans UserDefaults au lancement suivant.
```

### Exercice 2 — Tester le stockage

Écrivez un test XCTest qui vérifie que `Validation.motDePasseEstValide` refuse un mot de passe long sans chiffre.

```solution-swift
func testMotDePasseSansChiffreEstRefuse() {
    XCTAssertFalse(Validation.motDePasseEstValide("abcdefghijklmnop"))
}
// 16 caractères mais aucun chiffre : la seconde condition échoue.
```

### Exercice 3 — Le bon outil

Pour chaque donnée, choisissez un stockage : a) le jeton de connexion renvoyé par l'API ; b) le choix « trier par auteur » ; c) un carnet de 5 000 notes avec recherche par date.

```solution-text
a) Le trousseau (Keychain) : c'est un secret, il ne doit pas aller dans UserDefaults.
b) @AppStorage / UserDefaults : un petit réglage.
c) SwiftData (iOS 17+) ou Core Data : beaucoup de données structurées, avec tri et requêtes.
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire **Bibliothèque**, une application iPhone qui :

1. charge une liste de livres depuis une API (fictive pendant le développement) ;
2. affiche la liste, avec une recherche, puis le détail d'un livre ;
3. gère le chargement et les erreurs, avec un bouton « Réessayer » ;
4. permet de mettre des livres en **favoris**, conservés sur l'appareil ;
5. est testée et prête à être distribuée.

Le projet mobilise toute la formation : structures et `Codable`, protocoles, erreurs, `async`/`await`, `@MainActor`, SwiftUI, navigation, accessibilité, `UserDefaults` et tests. Il cible **iOS 17** pour utiliser `@Observable` ; l'adaptation à `ObservableObject` est indiquée à la fin.

Créez un projet *App* nommé `Bibliotheque` (interface SwiftUI, avec les tests), puis un fichier par section.

## 1. Le modèle et les erreurs

```swift
import Foundation

struct Livre: Codable, Identifiable, Hashable {
    let id: Int
    let titre: String
    let auteur: String
    let annee: Int
    let resume: String
}

enum ErreurAPI: LocalizedError {
    case reseau
    case reponseInvalide(code: Int)
    case donneesIllisibles

    var errorDescription: String? {
        switch self {
        case .reseau: return "Connexion impossible. Vérifiez votre accès à Internet."
        case .reponseInvalide(let code): return "Le serveur a répondu avec une erreur (code \(code))."
        case .donneesIllisibles: return "Les données reçues sont illisibles."
        }
    }
}
```

## 2. Les services : réel et fictif

```swift
import Foundation

protocol ServiceLivres: Sendable {
    func chargerLivres() async throws -> [Livre]
}

struct ServiceLivresAPI: ServiceLivres {
    let urlBase: URL

    func chargerLivres() async throws -> [Livre] {
        let resultat: (Data, URLResponse)
        do {
            resultat = try await URLSession.shared.data(from: urlBase.appendingPathComponent("livres"))
        } catch {
            throw ErreurAPI.reseau
        }
        let (donnees, reponse) = resultat
        guard let http = reponse as? HTTPURLResponse else { throw ErreurAPI.reponseInvalide(code: -1) }
        guard (200..<300).contains(http.statusCode) else {
            throw ErreurAPI.reponseInvalide(code: http.statusCode)
        }
        do {
            return try JSONDecoder().decode([Livre].self, from: donnees)
        } catch {
            throw ErreurAPI.donneesIllisibles
        }
    }
}

struct ServiceLivresFictif: ServiceLivres {
    var delai: UInt64 = 800_000_000      // 0,8 s en nanosecondes, pour voir l'état de chargement
    var doitEchouer = false

    func chargerLivres() async throws -> [Livre] {
        try await Task.sleep(nanoseconds: delai)
        if doitEchouer { throw ErreurAPI.reseau }
        return Self.exemples
    }

    static let exemples = [
        Livre(id: 1, titre: "Le Phare", auteur: "Inès Morel", annee: 2019,
              resume: "Une gardienne de phare reçoit chaque nuit des messages venus du large."),
        Livre(id: 2, titre: "Rue des Lilas", auteur: "Hugo Martin", annee: 2021,
              resume: "Les habitants d'une rue de Lyon racontent une année de leur vie."),
        Livre(id: 3, titre: "Nord", auteur: "Sofia Rossi", annee: 2016,
              resume: "Un voyage à vélo jusqu'au cap Nord, entre doutes et rencontres."),
    ]
}
```

Le service réel n'est utilisé qu'avec une vraie API : l'adresse `https://api.example.com` des exemples est un domaine réservé à la documentation, qui ne renvoie pas de livres. Le service fictif permet de tout développer et de simuler une panne avec `doitEchouer`.

## 3. Les favoris, conservés localement

```swift
import Foundation
import Observation

@MainActor
@Observable
final class FavorisStore {
    private(set) var identifiants: Set<Int>
    private let defaults: UserDefaults
    private static let cle = "bibliotheque.favoris"

    init(defaults: UserDefaults = .standard) {
        self.defaults = defaults
        let enregistres = defaults.array(forKey: Self.cle) as? [Int] ?? []
        identifiants = Set(enregistres)
    }

    func estFavori(_ livre: Livre) -> Bool {
        identifiants.contains(livre.id)
    }

    func basculer(_ livre: Livre) {
        if identifiants.contains(livre.id) {
            identifiants.remove(livre.id)
        } else {
            identifiants.insert(livre.id)
        }
        defaults.set(Array(identifiants), forKey: Self.cle)
    }
}
```

Seuls les **identifiants** sont enregistrés : c'est petit et non sensible, donc adapté à `UserDefaults`. L'instance de `UserDefaults` est injectée, ce qui permettra de tester avec un espace séparé.

## 4. Le ViewModel de la liste

```swift
import Foundation
import Observation

@MainActor
@Observable
final class LivresViewModel {
    enum Etat {
        case chargement
        case charge([Livre])
        case erreur(String)
    }

    private(set) var etat: Etat = .chargement
    var recherche = ""
    private let service: any ServiceLivres

    init(service: any ServiceLivres) {
        self.service = service
    }

    private var aDejaDesDonnees: Bool {
        if case .charge = etat { return true }
        return false
    }

    func charger() async {
        if !aDejaDesDonnees { etat = .chargement }   // pas d'écran de chargement pendant un rafraîchissement
        do {
            let livres = try await service.chargerLivres()
            etat = .charge(livres.sorted { $0.titre < $1.titre })
        } catch {
            etat = .erreur(error.localizedDescription)
        }
    }

    func filtrer(_ livres: [Livre]) -> [Livre] {
        guard !recherche.isEmpty else { return livres }
        return livres.filter {
            $0.titre.localizedCaseInsensitiveContains(recherche) ||
            $0.auteur.localizedCaseInsensitiveContains(recherche)
        }
    }
}
```

## 5. Les écrans

```swift
import SwiftUI

struct ListeLivresView: View {
    @Bindable var modele: LivresViewModel
    @Environment(FavorisStore.self) private var favoris

    var body: some View {
        NavigationStack {
            contenu
                .navigationTitle("Bibliothèque")
                .navigationDestination(for: Livre.self) { livre in
                    DetailLivreView(livre: livre)
                }
        }
        .task { await modele.charger() }
    }

    @ViewBuilder
    private var contenu: some View {
        switch modele.etat {
        case .chargement:
            ProgressView("Chargement…")
        case .erreur(let message):
            VStack(spacing: 12) {
                Image(systemName: "exclamationmark.triangle")
                    .font(.largeTitle)
                    .accessibilityHidden(true)
                Text(message)
                    .multilineTextAlignment(.center)
                Button("Réessayer") {
                    Task { await modele.charger() }
                }
                .buttonStyle(.borderedProminent)
            }
            .padding()
        case .charge(let livres):
            List(modele.filtrer(livres)) { livre in
                NavigationLink(value: livre) {
                    LigneLivreView(livre: livre, estFavori: favoris.estFavori(livre))
                }
            }
            .searchable(text: $modele.recherche, prompt: "Titre ou auteur")
            .refreshable { await modele.charger() }
        }
    }
}

struct LigneLivreView: View {
    let livre: Livre
    let estFavori: Bool

    var body: some View {
        HStack {
            VStack(alignment: .leading, spacing: 4) {
                Text(livre.titre)
                    .font(.headline)
                Text("\(livre.auteur) · \(String(livre.annee))")
                    .font(.subheadline)
                    .foregroundStyle(.secondary)
            }
            Spacer()
            if estFavori {
                Image(systemName: "star.fill")
                    .foregroundStyle(.yellow)
                    .accessibilityLabel("Favori")
            }
        }
        .accessibilityElement(children: .combine)
    }
}

struct DetailLivreView: View {
    let livre: Livre
    @Environment(FavorisStore.self) private var favoris

    var body: some View {
        let estFavori = favoris.estFavori(livre)
        ScrollView {
            VStack(alignment: .leading, spacing: 16) {
                Text(livre.titre)
                    .font(.largeTitle.bold())
                    .accessibilityAddTraits(.isHeader)
                Text("\(livre.auteur), \(String(livre.annee))")
                    .font(.title3)
                    .foregroundStyle(.secondary)
                Text(livre.resume)
                Button {
                    favoris.basculer(livre)
                } label: {
                    Label(estFavori ? "Retirer des favoris" : "Ajouter aux favoris",
                          systemImage: estFavori ? "star.slash" : "star")
                }
                .buttonStyle(.bordered)
            }
            .padding()
            .frame(maxWidth: .infinity, alignment: .leading)
        }
        .navigationTitle(livre.titre)
        .navigationBarTitleDisplayMode(.inline)
    }
}
```

Remarquez `String(livre.annee)` : interpolé directement dans un `Text`, un entier est mis en forme selon la langue de l'appareil, et 2019 pourrait s'afficher avec un séparateur de milliers. Le libellé du bouton de favoris change avec l'état : VoiceOver annonce donc toujours l'action réelle.

## 6. Le point d'entrée

```swift
import SwiftUI

@main
struct BibliothequeApp: App {
    @State private var modele = LivresViewModel(service: ServiceLivresFictif())
    @State private var favoris = FavorisStore()

    var body: some Scene {
        WindowGroup {
            ListeLivresView(modele: modele)
                .environment(favoris)
        }
    }
}
```

Pour passer à une vraie API, remplacez `ServiceLivresFictif()` par `ServiceLivresAPI(urlBase: votreURL)` : aucune autre ligne ne change. Lancez avec **⌘R**, testez la recherche, le tirer-pour-actualiser, puis simulez une panne avec `ServiceLivresFictif(doitEchouer: true)`.

## 7. Les tests

```swift
import XCTest
@testable import Bibliotheque

final class BibliothequeTests: XCTestCase {
    @MainActor
    func testBasculerAjoutePuisRetireUnFavori() {
        let defaults = UserDefaults(suiteName: "tests-favoris")!
        defaults.removePersistentDomain(forName: "tests-favoris")
        let store = FavorisStore(defaults: defaults)
        let livre = ServiceLivresFictif.exemples[0]

        store.basculer(livre)
        XCTAssertTrue(store.estFavori(livre))

        store.basculer(livre)
        XCTAssertFalse(store.estFavori(livre))
    }

    @MainActor
    func testChargementReussiTrieParTitre() async {
        let modele = LivresViewModel(service: ServiceLivresFictif(delai: 0))
        await modele.charger()
        guard case .charge(let livres) = modele.etat else {
            return XCTFail("Des livres étaient attendus")
        }
        XCTAssertEqual(livres.map(\.titre), ["Le Phare", "Nord", "Rue des Lilas"])
    }

    @MainActor
    func testPanneReseauAfficheUneErreur() async {
        let modele = LivresViewModel(service: ServiceLivresFictif(delai: 0, doitEchouer: true))
        await modele.charger()
        guard case .erreur(let message) = modele.etat else {
            return XCTFail("Un état d'erreur était attendu")
        }
        XCTAssertFalse(message.isEmpty)
    }
}
```

Un espace `UserDefaults` dédié (`suiteName`) et vidé au début évite que les tests dépendent des favoris réels du simulateur.

## 8. Publier l'application : les principes

La publication passe par plusieurs étapes. Les écrans d'Apple et les conditions changent régulièrement : suivez la documentation officielle au moment de publier.

1. **Adhérer au programme développeur d'Apple** (*Apple Developer Program*, payant) pour distribuer sur l'App Store et via TestFlight.
2. **Signer l'application.** iOS n'exécute que des applications signées. La signature associe un **certificat** (votre identité de développeur) et un **profil de provisionnement** (quelle application, quelles capacités, quels appareils). Dans l'onglet *Signing & Capabilities* de la cible, l'option de gestion automatique de la signature laisse Xcode créer et renouveler ces éléments.
3. **Préparer la fiche dans App Store Connect**, le portail web de gestion des applications : nom, description, captures d'écran, catégorie, classification par âge, et informations sur les **données collectées** (confidentialité). Si l'application utilise la caméra, la position ou les photos, une phrase d'explication de l'usage est obligatoire dans les réglages *Info* de la cible.
4. **Archiver et téléverser** : *Product > Archive* compile une version de distribution, puis l'**Organizer** d'Xcode l'envoie vers App Store Connect. Chaque envoi doit avoir un numéro de *build* plus élevé.
5. **Tester avec TestFlight** : les membres de votre équipe peuvent installer la version rapidement ; pour des testeurs externes, Apple effectue une vérification préalable de la version bêta.
6. **Soumettre à la vérification** (*App Review*) : Apple contrôle le respect de ses règles (*App Store Review Guidelines*) avant la mise en ligne. Une application qui plante, reste vide sans connexion ou collecte des données sans le déclarer risque d'être refusée.

> Avant de soumettre : testez sur un appareil réel, avec une connexion lente puis coupée, en mode sombre, avec une grande taille de texte et avec VoiceOver. La qualité de ces cas fait la différence pour les utilisateurs.

## Pour aller plus loin

- Afficher les favoris dans un onglet dédié (`TabView`) ou un filtre.
- Conserver la dernière liste reçue dans un fichier JSON pour consulter la bibliothèque hors connexion.
- En cas d'erreur pendant un rafraîchissement, garder la liste affichée et montrer une alerte plutôt que de la remplacer.
- Cibler une version d'iOS antérieure à 17 : remplacer `@Observable` par `ObservableObject` et `@Published`, `@State` par `@StateObject`, `@Bindable` par `@ObservedObject`, et `.environment(favoris)` par `.environmentObject(favoris)`.
- Écrire les mêmes tests avec Swift Testing (`@Test`, `#expect`).

## À retenir

- Un protocole de service (réel ou fictif) rend l'application développable sans serveur et testable.
- Le ViewModel `@MainActor @Observable` expose un état unique (chargement, chargé, erreur) que la vue affiche avec `switch`.
- Les favoris, petits et non sensibles, vont dans `UserDefaults`, injecté pour les tests.
- Accessibilité intégrée dès le départ : libellés d'action explicites, éléments combinés, titres, styles de texte.
- Publier : programme développeur, signature, App Store Connect, archive, TestFlight, puis vérification par Apple.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Que faut-il écrire devant l'appel d'une fonction marquée throws ?", None,
     ["catch", "throw", "await", "try"], [3],
     "try signale l'endroit où une erreur peut survenir ; il est obligatoire pour appeler une fonction throws. throw sert à lancer une erreur, catch à l'attraper."),
    ("single", "Que vaut x après cette ligne si charger() lance une erreur ?", "let x = try? charger()",
     ["nil", "Le programme plante", "Une valeur par défaut choisie par Swift", "L'erreur elle-même"], [0],
     "try? transforme le résultat en optionnel : nil en cas d'erreur, la valeur sinon. C'est try! qui ferait planter le programme."),
    ("true_false", "Un bloc defer s'exécute à la sortie de la portée, même si une erreur est lancée.", None,
     ["Vrai", "Faux"], [0],
     "defer s'exécute quelle que soit la façon de quitter la portée : retour normal, return anticipé ou erreur. C'est ce qui le rend utile pour libérer une ressource."),
    ("multiple", "Quelles affirmations sur Result<Int, ErreurCalcul> sont exactes ?", None,
     ["C'est une énumération avec les cas success et failure", "try resultat.get() lance l'erreur contenue",
      "Il remplace obligatoirement throws", "On l'examine souvent avec un switch"], [0, 1, 3],
     "Result est une énumération générique à deux cas, que l'on examine avec switch ou get(). Il complète throws, il ne le remplace pas : avec async/await, throws reste généralement préféré."),
    ("single", "Que signifie await devant un appel ?", None,
     ["L'appel bloque le fil principal jusqu'au résultat", "L'exécution peut se suspendre ici sans bloquer le fil",
      "L'appel est exécuté en parallèle et son résultat ignoré", "L'appel est annulé s'il dure trop longtemps"], [1],
     "await marque un point de suspension : la fonction peut s'interrompre en attendant le résultat, et le fil d'exécution est libéré pour d'autres tâches, par exemple l'animation de l'interface."),
    ("single", "Deux téléchargements indépendants durent chacun 1 s. Quelle écriture les exécute en parallèle ?", None,
     ["let a = try await f(); let b = try await g()", "async let a = f(); async let b = g(); let r = try await (a, b)",
      "try await f(); try await g()", "Task.sleep entre les deux appels"], [1],
     "async let démarre chaque opération immédiatement ; l'attente groupée prend environ 1 s. Deux await successifs prennent environ 2 s."),
    ("single", "Quel est le rôle principal d'un actor ?", None,
     ["Accélérer les calculs", "Remplacer les structures",
      "Protéger son état des accès simultanés (courses de données)", "Afficher les vues SwiftUI"], [2],
     "Un actor n'exécute qu'une opération à la fois sur son état ; depuis l'extérieur, on y accède avec await. Il évite ainsi les courses de données."),
    ("single", "Pourquoi marque-t-on souvent un ViewModel avec @MainActor ?", None,
     ["Pour qu'il soit enregistré sur le disque", "Parce que ses propriétés alimentent l'interface, qui vit sur le fil principal",
      "Pour qu'il s'exécute plus vite", "C'est obligatoire pour toute classe"], [1],
     "Les vues lisent les propriétés du ViewModel : les modifier depuis le fil principal évite les courses de données et les mises à jour d'interface hors du bon fil."),
    ("multiple", "Dans un projet SwiftUI, quels éléments trouve-t-on ?", None,
     ["Une structure marquée @main conforme à App", "Des vues conformes au protocole View",
      "Un catalogue Assets.xcassets", "Un fichier main.c obligatoire"], [0, 1, 2],
     "Le point d'entrée est une structure @main conforme à App ; les écrans sont des vues ; les ressources sont dans Assets.xcassets. Aucun fichier C n'est nécessaire."),
    ("single", "Avec ce code, où s'étend le fond jaune ?", "Text(\"Bonjour\")\n    .padding()\n    .background(.yellow)",
     ["Uniquement derrière le texte", "Sur tout l'écran", "Nulle part : l'ordre est invalide", "Derrière le texte et sa marge"], [3],
     "Les modificateurs s'appliquent dans l'ordre : padding agrandit la vue, puis background colore cette vue agrandie, marge comprise."),
]

QUIZ_M4 = [
    ("single", "Pourquoi une simple propriété var ne suffit-elle pas à mémoriser un compteur dans une vue SwiftUI ?", None,
     ["Les vues sont des classes", "Les vues sont des structures recréées souvent ; @State conserve la valeur hors de la structure",
      "var est interdit dans une vue", "Le compteur doit être une constante"], [1],
     "SwiftUI recrée les structures de vue en permanence ; @State confie le stockage à SwiftUI, qui conserve la valeur et redessine la vue à chaque changement."),
    ("single", "Comment une sous-vue reçoit-elle une valeur qu'elle doit pouvoir modifier dans son parent ?", None,
     ["@Binding var valeur, appelée avec $valeur", "@State var valeur", "let valeur", "@Published var valeur"], [0],
     "Le parent garde la source de vérité (@State) et transmet une liaison avec $ ; la sous-vue la déclare avec @Binding et peut ainsi la modifier."),
    ("multiple", "Avec une classe @Observable (iOS 17+), quelles affirmations sont exactes ?", None,
     ["La vue qui la crée la déclare avec @State", "Une vue qui la reçoit peut la déclarer comme simple propriété",
      "Ses propriétés doivent être marquées @Published", "@Bindable permet d'obtenir des liaisons vers ses propriétés"], [0, 1, 3],
     "@Observable rend toutes les propriétés stockées observables, sans @Published (qui appartient à ObservableObject). Le propriétaire utilise @State, les autres vues une propriété simple ou @Bindable pour les liaisons."),
    ("single", "Quelle enveloppe utilise la vue qui crée un ObservableObject ?", None,
     ["@ObservedObject", "@Binding", "@StateObject", "@Environment"], [2],
     "@StateObject crée l'objet et le conserve pendant toute la vie de la vue. @ObservedObject sert aux vues qui reçoivent un objet créé ailleurs."),
    ("single", "Dans MVVM, où placer la règle « le titre d'une tâche ne doit pas être vide » ?", None,
     ["Dans la vue, au milieu du body", "Dans Assets.xcassets", "Dans le point d'entrée @main", "Dans le ViewModel"], [3],
     "La logique d'un écran appartient au ViewModel : la vue reste simple et la règle peut être testée sans interface."),
    ("single", "Que faut-il pour qu'un NavigationLink(value: contact) ouvre une vue de détail ?", None,
     ["Rien de plus", "Un .navigationDestination(for: Contact.self) dans la pile, et Contact conforme à Hashable",
      "Un .sheet sur le lien", "Que Contact soit une classe"], [1],
     "Le lien ne transporte qu'une valeur ; la destination est déclarée par .navigationDestination(for:) à l'intérieur du NavigationStack. La valeur doit être Hashable."),
    ("true_false", "Pour fermer une feuille (sheet) depuis un bouton qu'elle contient, on peut utiliser @Environment(\\.dismiss).", None,
     ["Vrai", "Faux"], [0],
     "L'action dismiss fournie par l'environnement ferme la présentation en cours. On peut aussi remettre à false le booléen lié à .sheet(isPresented:)."),
    ("single", "Quel code respecte Dynamic Type ?", None,
     ["Text(\"Bonjour\").font(.body)", "Text(\"Bonjour\").font(.system(size: 17))",
      "Text(\"Bonjour\").frame(height: 20)", "Text(\"Bonjour\").scaleEffect(1.2)"], [0],
     "Les styles de texte comme .body suivent la taille choisie par l'utilisateur. Une taille fixe ne s'adapte pas, une hauteur fixe tronque le texte agrandi."),
    ("multiple", "Un bouton n'affiche qu'une icône « heart ». Quelles mesures améliorent son accessibilité ?", None,
     [".accessibilityLabel(\"Ajouter aux favoris\")", "Utiliser un Label avec texte et icône",
      ".accessibilityHidden(true) sur le bouton", "Le colorer en rouge"], [0, 1],
     "VoiceOver doit pouvoir annoncer l'action : un libellé d'accessibilité ou un Label avec texte le permettent. Masquer le bouton le rendrait inutilisable, et la couleur seule n'apporte aucune information au lecteur d'écran."),
    ("single", "Quel modificateur désactive un bouton tant que le formulaire n'est pas valide ?", None,
     [".hidden(!formulaireValide)", ".disabled(!formulaireValide)", ".opacity(formulaireValide)", ".onSubmit(formulaireValide)"], [1],
     ".disabled(true) rend le bouton inactif et l'affiche comme tel, y compris pour VoiceOver. La condition est une propriété calculée réévaluée à chaque saisie."),
]

QUIZ_M5 = [
    ("single", "Que se passe-t-il si une clé absente du JSON correspond à une propriété non optionnelle d'une structure Decodable ?", None,
     ["La propriété reçoit une valeur vide", "La propriété vaut nil",
      "Le décodage lance une erreur (keyNotFound)", "La clé est ignorée sans conséquence"], [2],
     "Une propriété non optionnelle exige sa clé : le décodeur lance DecodingError.keyNotFound. Pour une donnée facultative, déclarez la propriété optionnelle."),
    ("single", "Que fait decodeur.keyDecodingStrategy = .convertFromSnakeCase ?", None,
     ["Il traduit annee_parution en anneeParution", "Il met toutes les valeurs en minuscules",
      "Il ignore les clés inconnues", "Il convertit les dates"], [0],
     "Cette stratégie convertit les clés écrites avec des soulignés (snake_case) en camelCase, la convention de nommage de Swift."),
    ("true_false", "Pour URLSession, une réponse HTTP 404 provoque automatiquement une erreur lancée par data(from:).", None,
     ["Vrai", "Faux"], [1],
     "La requête a abouti : data(from:) renvoie les données et la réponse. C'est à vous de vérifier statusCode, par exemple avec (200..<300).contains(http.statusCode)."),
    ("single", "Pourquoi décrire le service réseau par un protocole ?", None,
     ["Pour accélérer les requêtes", "Pour pouvoir substituer une implémentation fictive en développement et en test",
      "Parce que les structures ne peuvent pas faire d'appels réseau", "Pour chiffrer les données"], [1],
     "Le ViewModel ne dépend que du protocole : on lui fournit le vrai service en production et un service en mémoire ou fictif pour développer et tester sans réseau."),
    ("single", "Quel modificateur lance un chargement à l'apparition d'une vue et l'annule si elle disparaît ?", None,
     [".onAppear", ".refreshable", ".sheet", ".task"], [3],
     ".task exécute une closure asynchrone liée à la durée de vie de la vue et l'annule automatiquement. .onAppear n'est pas asynchrone et n'annule rien."),
    ("multiple", "Quelles données ne doivent pas être stockées dans UserDefaults ?", None,
     ["Un jeton d'authentification", "Le choix du thème clair ou sombre",
      "Un mot de passe", "Plusieurs milliers d'enregistrements structurés"], [0, 2, 3],
     "Les secrets vont dans le trousseau (Keychain) et les gros volumes de données structurées dans SwiftData, Core Data ou des fichiers. UserDefaults convient aux petits réglages comme le thème."),
    ("single", "Pourquoi écrire un fichier avec l'option .atomic ?", None,
     ["Pour le compresser", "Pour le partager avec d'autres applications",
      "Pour éviter un fichier à moitié écrit en cas d'interruption", "Pour le chiffrer"], [2],
     "L'écriture atomique passe par un fichier temporaire renommé à la fin : soit l'ancien fichier reste intact, soit le nouveau est complet."),
    ("single", "Avec Swift Testing, quelle écriture vérifie une condition ?", None,
     ["#expect(condition)", "XCTAssertTrue(condition)", "assert(condition)", "@Test(condition)"], [0],
     "#expect est la macro de vérification de Swift Testing ; XCTAssertTrue appartient à XCTest. @Test marque la fonction de test elle-même."),
    ("multiple", "Quelles étapes font partie de la publication d'une application sur l'App Store ?", None,
     ["Signer l'application avec un certificat et un profil de provisionnement",
      "Archiver puis téléverser la version vers App Store Connect",
      "Faire vérifier l'application par Apple (App Review)",
      "Envoyer le code source à Apple"], [0, 1, 2],
     "La publication passe par la signature, l'archive téléversée dans App Store Connect (éventuellement testée via TestFlight) et la vérification d'Apple. On envoie une version compilée, pas le code source."),
    ("single", "Dans le mini-projet, pourquoi FavorisStore reçoit-il une instance de UserDefaults dans son init ?", None,
     ["Parce que UserDefaults.standard n'existe pas sur iPhone", "Pour pouvoir utiliser un espace séparé dans les tests",
      "Pour chiffrer les favoris", "Parce que @Observable l'exige"], [1],
     "L'injection de dépendance permet aux tests de passer un UserDefaults(suiteName:) dédié et vidé, sans toucher aux favoris réels. En production, la valeur par défaut .standard est utilisée."),
]
