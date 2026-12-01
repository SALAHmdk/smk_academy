"""Modules 3 à 5 de « PHP pour débutants » (importé par content/php_debutant.py).

Les exemples côté serveur (formulaires, sessions, connexion MySQL) ne produisent pas de sortie vérifiable en
ligne de commande : ils ne sont jamais suivis d'un bloc ```text. Les exemples de base de données exécutables
utilisent SQLite en mémoire (sqlite::memory:), avec la même API PDO que MySQL.
"""

# ---------------------------------------------------------------------------
# Module 3 — Formulaires et sécurité
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le formulaire HTML

Un formulaire envoie des données au serveur. Deux attributs de la balise `<form>` décident de **où** et **comment** elles partent :

```html
<form action="inscription.php" method="post">
  <label for="prenom">Prénom</label>
  <input type="text" id="prenom" name="prenom" required>

  <label for="email">Email</label>
  <input type="email" id="email" name="email" required>

  <button type="submit">S'inscrire</button>
</form>
```

- `action` : le script PHP qui recevra les données (s'il est absent, la page courante) ;
- `method` : `get` ou `post` ;
- `name` : **indispensable**. C'est le nom sous lequel PHP retrouvera la valeur. Un champ sans `name` n'est pas envoyé.

## GET ou POST ?

| | GET | POST |
|---|---|---|
| Où passent les données ? | dans l'URL : `recherche.php?q=php&page=2` | dans le corps de la requête |
| Visibles dans l'historique et les journaux ? | oui | non |
| Usage | **lire** : recherche, filtre, pagination | **modifier** : inscription, commentaire, paiement |
| Variable PHP | `$_GET` | `$_POST` |

> Règle : une requête GET ne doit jamais modifier de données. Un lien peut être suivi par un robot d'indexation ou préchargé par le navigateur : s'il supprimait un article, ce serait une catastrophe. Et ne mettez jamais un mot de passe dans une URL.

Attention : POST n'est **pas** une protection en soi. Les données ne sont pas visibles dans l'URL, mais elles circulent en clair sans HTTPS et n'importe qui peut envoyer une requête POST de son choix.

## Lire les données : `$_GET` et `$_POST`

PHP range automatiquement les données reçues dans deux tableaux associatifs dits **superglobaux** (accessibles partout) : `$_GET` pour les paramètres de l'URL, `$_POST` pour un formulaire envoyé en POST. La clé est l'attribut `name` du champ.

Voici une page complète qui affiche le formulaire **et** traite son envoi. Elle s'exécute sur un serveur web (par exemple `php -S localhost:8000`) :

```php
<?php
// bonjour.php
declare(strict_types=1);

$prenom = '';
$message = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $prenom = trim((string) ($_POST['prenom'] ?? ''));
    if ($prenom === '') {
        $message = 'Veuillez indiquer votre prénom.';
    } else {
        $message = 'Bonjour ' . $prenom . ' !';
    }
}
?>
<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8"><title>Bonjour</title></head>
<body>
  <form method="post">
    <label for="prenom">Prénom</label>
    <input type="text" id="prenom" name="prenom"
           value="<?= htmlspecialchars($prenom) ?>">
    <button type="submit">Envoyer</button>
  </form>
  <?php if ($message !== ''): ?>
    <p><?= htmlspecialchars($message) ?></p>
  <?php endif; ?>
</body>
</html>
```

Points essentiels :

1. `$_SERVER['REQUEST_METHOD']` indique si la page a été demandée en `GET` (premier affichage) ou en `POST` (formulaire envoyé).
2. `$_POST['prenom'] ?? ''` évite l'avertissement si le champ est absent : **ne supposez jamais** qu'un champ est présent, un visiteur malveillant peut envoyer ce qu'il veut.
3. `(string)` et `trim()` normalisent la valeur.
4. Toute valeur réaffichée passe par `htmlspecialchars()` : la leçon suivante explique pourquoi en détail.
5. `if (…):` … `endif;` est la **syntaxe alternative** des structures de contrôle, plus lisible au milieu du HTML.

## Une fonction pour lire un champ proprement

Comme `$_POST` n'est qu'un tableau, on peut écrire une petite fonction réutilisable, et la tester en ligne de commande avec un **tableau simulé** :

```php
<?php
declare(strict_types=1);

function champ(array $source, string $nom): string
{
    $valeur = $source[$nom] ?? '';
    return is_string($valeur) ? trim($valeur) : '';
}

// Simulation de ce que contiendrait $_POST
$post = ['prenom' => '  Amina ', 'ville' => ['Paris', 'Lyon']];

var_dump(champ($post, 'prenom'));
var_dump(champ($post, 'email'));
var_dump(champ($post, 'ville'));
```

```text
string(5) "Amina"
string(0) ""
string(0) ""
```

Pourquoi `is_string()` ? Parce qu'un visiteur peut envoyer `ville[]=Paris&ville[]=Lyon` : PHP reçoit alors un **tableau**, et `trim()` sur un tableau provoquerait une erreur. Notre fonction renvoie une chaîne vide dans ce cas.

## Les champs à valeurs multiples

Pour des cases à cocher qui partagent un nom, on ajoute `[]` au nom ; PHP construit alors un tableau :

```html
<fieldset>
  <legend>Vos centres d'intérêt</legend>
  <label><input type="checkbox" name="interets[]" value="web"> Web</label>
  <label><input type="checkbox" name="interets[]" value="data"> Data</label>
  <label><input type="checkbox" name="interets[]" value="mobile"> Mobile</label>
</fieldset>
```

Côté PHP, on vérifie que l'on a bien reçu un tableau et on ne garde que les valeurs **autorisées** (liste blanche) :

```php
<?php
$autorises = ['web', 'data', 'mobile'];
$recu = ['web', 'piratage', 'mobile'];   // simulation de $_POST['interets']

$interets = is_array($recu)
    ? array_values(array_intersect($recu, $autorises))
    : [];
print_r($interets);
```

```text
Array
(
    [0] => web
    [1] => mobile
)
```

`array_intersect()` garde les valeurs présentes dans les deux tableaux : la valeur inventée `piratage` est écartée.

## Valider un format avec `filter_var`

`filter_var()` vérifie qu'une valeur respecte un format et renvoie la valeur convertie, ou `false` :

```php
<?php
var_dump(filter_var('lea@exemple.fr', FILTER_VALIDATE_EMAIL));
var_dump(filter_var('lea@', FILTER_VALIDATE_EMAIL));
var_dump(filter_var('42', FILTER_VALIDATE_INT));
var_dump(filter_var('4.2', FILTER_VALIDATE_INT));
var_dump(filter_var('150', FILTER_VALIDATE_INT, [
    'options' => ['min_range' => 1, 'max_range' => 120],
]));
```

```text
string(14) "lea@exemple.fr"
bool(false)
int(42)
bool(false)
bool(false)
```

Avec `min_range` et `max_range`, un âge de 150 est refusé. Testez le résultat avec `=== false` : pour un entier, la valeur `0` est valide mais « fausse » au sens large.

## Construire une URL avec des paramètres

Pour créer un lien vers une page avec des paramètres GET, `http_build_query()` encode correctement les caractères spéciaux (espaces, accents, `&`) :

```php
<?php
$params = ['q' => 'café & thé', 'page' => 2];
echo 'recherche.php?' . http_build_query($params), "\n";
```

```text
recherche.php?q=caf%C3%A9+%26+th%C3%A9&page=2
```

Sans cet encodage, le `&` de « café & thé » serait pris pour un séparateur de paramètres. À l'arrivée, PHP décode automatiquement : `$_GET['q']` vaudra bien `café & thé`.

## À retenir

- L'attribut `name` d'un champ devient la clé dans `$_GET` ou `$_POST`.
- GET pour lire (paramètres dans l'URL), POST pour modifier ; aucun des deux n'est une protection.
- Ne supposez jamais qu'un champ existe ni qu'il est une chaîne : `?? ''`, `is_string()`, `trim()`.
- Les valeurs multiples (`name="x[]"`) arrivent sous forme de tableau : filtrez-les avec une liste blanche.
- `filter_var()` valide emails et entiers ; `http_build_query()` construit des URL sûres.

## Exercices

### Exercice 1 — Lire un entier

Écrivez une fonction `entier(array $source, string $nom, int $min, int $max): ?int` qui renvoie l'entier reçu s'il est valide et dans l'intervalle, sinon `null`. Testez-la avec un tableau simulé.

```solution-php
<?php
declare(strict_types=1);

function entier(array $source, string $nom, int $min, int $max): ?int
{
    $valeur = $source[$nom] ?? null;
    if (!is_string($valeur)) {
        return null;
    }
    $n = filter_var($valeur, FILTER_VALIDATE_INT, [
        'options' => ['min_range' => $min, 'max_range' => $max],
    ]);
    return $n === false ? null : $n;
}

$get = ['page' => '3', 'quantite' => '-5', 'age' => 'trente'];
var_dump(entier($get, 'page', 1, 100));
var_dump(entier($get, 'quantite', 1, 10));
var_dump(entier($get, 'age', 0, 120));
var_dump(entier($get, 'absent', 1, 10));
```

```text
int(3)
NULL
NULL
NULL
```

### Exercice 2 — GET ou POST ?

Pour chaque formulaire, choisissez la méthode : (a) une barre de recherche d'articles, (b) un formulaire de connexion, (c) un bouton « Supprimer mon compte », (d) un filtre « trier par prix ».

```solution-text
(a) GET : on lit des données, et l'URL de résultats peut être partagée ou mise en favori.
(b) POST : le mot de passe ne doit jamais apparaître dans l'URL ni dans l'historique.
(c) POST : l'action modifie des données ; un lien GET pourrait être déclenché par erreur.
(d) GET : simple lecture, l'URL reste partageable.
```

### Exercice 3 — Taille de t-shirt

Le formulaire propose `S`, `M`, `L`, `XL`. Écrivez le code qui accepte la taille reçue seulement si elle fait partie de la liste, sinon `M` par défaut.

```solution-php
<?php
$tailles = ['S', 'M', 'L', 'XL'];
$post = ['taille' => 'XXXL'];   // simulation de $_POST

$recue = $post['taille'] ?? '';
$taille = in_array($recue, $tailles, true) ? $recue : 'M';
echo "Taille retenue : $taille\n";
```

```text
Taille retenue : M
```

Le troisième argument `true` de `in_array()` impose une comparaison stricte.
"""

M3_L2 = r"""
## Ne jamais faire confiance aux données reçues

Tout ce qui vient du navigateur (`$_GET`, `$_POST`, `$_COOKIE`, en-têtes HTTP, fichiers envoyés) peut être **modifié** par le visiteur. Les attributs HTML `required`, `maxlength` ou `type="email"` améliorent le confort, mais ils se contournent en quelques secondes avec les outils de développement du navigateur, ou en envoyant la requête avec un autre outil.

> La validation côté navigateur sert le **confort** de l'utilisateur. La validation côté serveur, en PHP, garantit la **sécurité** et la cohérence des données. Elle est obligatoire.

Deux réflexes complémentaires :

| Réflexe | Quand ? | Outil |
|---|---|---|
| **Valider** à l'entrée | dès la réception | conditions, `filter_var`, listes blanches |
| **Échapper** à la sortie | au moment d'afficher (ou d'envoyer à la base) | `htmlspecialchars` (HTML), requêtes préparées (SQL, module 5) |

## Valider : un tableau d'erreurs

La méthode la plus lisible consiste à vérifier chaque champ et à collecter les messages dans un tableau associatif `champ => message`. Si le tableau est vide, les données sont valides :

```php
<?php
declare(strict_types=1);

function validerInscription(array $donnees): array
{
    $erreurs = [];

    $nom = trim((string) ($donnees['nom'] ?? ''));
    if ($nom === '') {
        $erreurs['nom'] = 'Le nom est obligatoire.';
    } elseif (mb_strlen($nom) > 50) {
        $erreurs['nom'] = 'Le nom ne doit pas dépasser 50 caractères.';
    }

    $email = trim((string) ($donnees['email'] ?? ''));
    if (filter_var($email, FILTER_VALIDATE_EMAIL) === false) {
        $erreurs['email'] = 'L\'adresse email est invalide.';
    }

    $age = filter_var($donnees['age'] ?? '', FILTER_VALIDATE_INT, [
        'options' => ['min_range' => 16, 'max_range' => 120],
    ]);
    if ($age === false) {
        $erreurs['age'] = 'L\'âge doit être un nombre entre 16 et 120.';
    }

    return $erreurs;
}

print_r(validerInscription(['nom' => 'Hugo', 'email' => 'hugo@exemple.fr', 'age' => '31']));
print_r(validerInscription(['nom' => '   ', 'email' => 'hugo@', 'age' => '12']));
```

```text
Array
(
)
Array
(
    [nom] => Le nom est obligatoire.
    [email] => L'adresse email est invalide.
    [age] => L'âge doit être un nombre entre 16 et 120.
)
```

Séparer la validation dans une fonction a deux avantages : la page reste lisible, et la fonction se **teste** facilement avec des tableaux simulés, comme ci-dessus.

## La faille XSS

Imaginez une page de commentaires qui affiche directement ce que les visiteurs ont écrit :

```php
<?php
$commentaire = '<script>alert("piraté")</script>';
echo "<p>$commentaire</p>\n";
```

```text
<p><script>alert("piraté")</script></p>
```

Le navigateur reçoit une vraie balise `<script>` et **exécute** le code. Un attaquant pourrait ainsi voler des informations de session, modifier la page ou rediriger les visiteurs. C'est la faille **XSS** (*Cross-Site Scripting*, injection de script) : l'une des plus répandues sur le web.

## La solution : `htmlspecialchars`

`htmlspecialchars()` convertit les caractères qui ont un sens en HTML en **entités** inoffensives. Le navigateur les affiche comme du texte au lieu de les interpréter :

```php
<?php
$commentaire = '<script>alert("piraté")</script>';
echo '<p>' . htmlspecialchars($commentaire) . "</p>\n";
echo htmlspecialchars("Tom & Jerry's \"show\""), "\n";
```

```text
<p>&lt;script&gt;alert(&quot;piraté&quot;)&lt;/script&gt;</p>
Tom &amp; Jerry&#039;s &quot;show&quot;
```

| Caractère | Devient |
|---|---|
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| `"` | `&quot;` |
| `'` | `&#039;` |

Depuis PHP 8.1, les apostrophes sont converties par défaut. Pour un code clair et compatible, beaucoup de projets définissent une petite fonction `e()` (pour *escape*) qui fixe explicitement les options :

```php
<?php
function e(?string $texte): string
{
    return htmlspecialchars($texte ?? '', ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

$nom = 'Léa "la rapide" <b>';
echo '<input name="nom" value="' . e($nom) . '">', "\n";
```

```text
<input name="nom" value="Léa &quot;la rapide&quot; &lt;b&gt;">
```

- `ENT_QUOTES` convertit les guillemets doubles **et** simples : indispensable dans un attribut HTML.
- `ENT_SUBSTITUTE` remplace les séquences UTF-8 invalides au lieu de renvoyer une chaîne vide.
- Mettez toujours les valeurs d'attribut **entre guillemets** : `value="<?= e($x) ?>"`.

> Règle d'or : **échappez au moment d'afficher**, pour chaque valeur venant de l'extérieur (formulaire, base de données, URL). Ne stockez pas du texte déjà échappé dans la base : vous risqueriez de l'échapper deux fois (`&amp;lt;`).

`htmlspecialchars` protège le **contenu HTML** et les **attributs**. Il ne suffit pas dans d'autres contextes : n'insérez jamais une donnée utilisateur directement dans un bloc `<script>`, et vérifiez qu'une URL fournie par un visiteur commence bien par `https://` avant d'en faire un lien (une URL `javascript:…` serait dangereuse même échappée).

## Réafficher le formulaire avec les erreurs

Quand la validation échoue, on réaffiche le formulaire avec les messages **et** les valeurs déjà saisies, pour que l'utilisateur n'ait pas tout à retaper. Extrait d'une page `inscription.php` :

```php
<?php
declare(strict_types=1);
require_once __DIR__ . '/fonctions.php';   // e() et validerInscription()

$donnees = ['nom' => '', 'email' => '', 'age' => ''];
$erreurs = [];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    foreach ($donnees as $cle => $_) {
        $donnees[$cle] = trim((string) ($_POST[$cle] ?? ''));
    }
    $erreurs = validerInscription($donnees);
    if ($erreurs === []) {
        // … enregistrement (module 5) …
        header('Location: merci.php', true, 303);
        exit;
    }
}
?>
<form method="post" novalidate>
  <label for="nom">Nom</label>
  <input id="nom" name="nom" value="<?= e($donnees['nom']) ?>">
  <?php if (isset($erreurs['nom'])): ?>
    <p class="erreur"><?= e($erreurs['nom']) ?></p>
  <?php endif; ?>
  <!-- même principe pour email et age -->
  <button type="submit">Valider</button>
</form>
```

L'attribut `novalidate` désactive la validation du navigateur : pratique **pendant le développement** pour vérifier que la validation PHP fonctionne seule.

## Rediriger après l'envoi : le motif PRG

Après un envoi réussi, si la page affiche directement « Merci ! », un rafraîchissement (F5) renvoie le formulaire : inscription en double, commande payée deux fois… Le motif **Post/Redirect/Get** (PRG) évite ce problème :

1. le navigateur envoie le formulaire en **POST** ;
2. le serveur traite les données, puis répond par une **redirection** (`header('Location: …')`) ;
3. le navigateur charge la nouvelle page en **GET** ; un rafraîchissement ne renvoie plus rien.

```php
<?php
header('Location: merci.php', true, 303);
exit;
```

- Le code HTTP `303 See Other` demande explicitement au navigateur de suivre la redirection en GET.
- `exit` est indispensable : `header()` n'arrête pas le script, le code suivant s'exécuterait quand même.
- `header()` doit être appelé **avant tout affichage** (même un espace avant `<?php`), sinon PHP signale `headers already sent`.

## À retenir

- Toute donnée reçue est suspecte ; la validation côté navigateur ne protège rien.
- Validez à l'entrée (tableau d'erreurs), échappez à la sortie.
- La faille XSS consiste à injecter du HTML/JavaScript ; `htmlspecialchars()` (ou une fonction `e()`) la neutralise.
- Valeurs d'attributs toujours entre guillemets ; pas de donnée utilisateur dans un `<script>`.
- Après un POST réussi : `header('Location: …', true, 303); exit;` (motif PRG).

## Exercices

### Exercice 1 — Repérer la faille

Ce code affiche le résultat d'une recherche : `echo "Résultats pour : " . $_GET['q'];`. Quels sont les deux problèmes, et comment les corriger ?

```solution-text
1. Faille XSS : la valeur de q est affichée sans échappement. Une URL comme
   recherche.php?q=<script>…</script> exécuterait du code chez la victime à qui on envoie ce lien.
2. Si le paramètre q est absent, PHP émet un avertissement « Undefined array key ».
Correction :
$q = trim((string) ($_GET['q'] ?? ''));
echo 'Résultats pour : ' . htmlspecialchars($q);
```

### Exercice 2 — Valider un message

Écrivez `validerMessage(array $d): array` : le pseudo est obligatoire (2 à 30 caractères), le message obligatoire (au plus 500 caractères). Testez avec un pseudo d'une lettre et un message vide.

```solution-php
<?php
declare(strict_types=1);

function validerMessage(array $d): array
{
    $erreurs = [];
    $pseudo = trim((string) ($d['pseudo'] ?? ''));
    $longueur = mb_strlen($pseudo);
    if ($longueur < 2 || $longueur > 30) {
        $erreurs['pseudo'] = 'Le pseudo doit contenir 2 à 30 caractères.';
    }
    $message = trim((string) ($d['message'] ?? ''));
    if ($message === '') {
        $erreurs['message'] = 'Le message est obligatoire.';
    } elseif (mb_strlen($message) > 500) {
        $erreurs['message'] = 'Le message ne doit pas dépasser 500 caractères.';
    }
    return $erreurs;
}

print_r(validerMessage(['pseudo' => 'A', 'message' => '  ']));
```

```text
Array
(
    [pseudo] => Le pseudo doit contenir 2 à 30 caractères.
    [message] => Le message est obligatoire.
)
```

### Exercice 3 — Affichage sûr d'une liste

Affichez une liste HTML `<ul>` des pseudos ci-dessous, en les échappant correctement.

```solution-php
<?php
function e(?string $texte): string
{
    return htmlspecialchars($texte ?? '', ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

$pseudos = ['Nora', '<img src=x onerror=alert(1)>', 'Max & Co'];
echo "<ul>\n";
foreach ($pseudos as $pseudo) {
    echo '  <li>' . e($pseudo) . "</li>\n";
}
echo "</ul>\n";
```

```text
<ul>
  <li>Nora</li>
  <li>&lt;img src=x onerror=alert(1)&gt;</li>
  <li>Max &amp; Co</li>
</ul>
```

Le deuxième pseudo est une tentative d'attaque classique : une image invalide dont l'erreur déclencherait du JavaScript. Une fois échappée, elle s'affiche comme du simple texte.
"""

M3_L3 = r"""
## Pourquoi des sessions ?

HTTP est un protocole **sans mémoire** : chaque requête est indépendante, le serveur ne sait pas que deux pages ont été demandées par la même personne. Pour se souvenir d'un utilisateur connecté ou d'un panier, PHP propose les **sessions** :

1. au premier appel de `session_start()`, PHP crée un **identifiant de session** aléatoire et l'envoie au navigateur dans un **cookie** (par défaut nommé `PHPSESSID`) ;
2. les données, elles, restent **sur le serveur**, dans le tableau `$_SESSION` ;
3. à chaque requête suivante, le navigateur renvoie le cookie et PHP retrouve les données correspondantes.

```php
<?php
// compteur.php
declare(strict_types=1);

session_start();   // avant tout affichage

$_SESSION['visites'] = ($_SESSION['visites'] ?? 0) + 1;
?>
<p>Vous avez vu cette page <?= (int) $_SESSION['visites'] ?> fois.</p>
```

- `session_start()` doit être appelé **avant tout affichage**, car il envoie un cookie dans les en-têtes HTTP.
- `$_SESSION` s'utilise comme un tableau associatif ordinaire.

Pour **déconnecter** un utilisateur, on vide la session puis on la détruit :

```php
<?php
// deconnexion.php
session_start();
$_SESSION = [];
session_destroy();
header('Location: index.php', true, 303);
exit;
```

## Les cookies

Un **cookie** est une petite donnée que le serveur demande au navigateur de conserver et de renvoyer. On l'utilise pour des préférences sans enjeu de sécurité (langue, thème) :

```php
<?php
setcookie('theme', 'sombre', [
    'expires' => time() + 30 * 24 * 3600,   // 30 jours
    'path' => '/',
    'secure' => true,      // envoyé uniquement en HTTPS
    'httponly' => true,    // invisible pour JavaScript
    'samesite' => 'Lax',   // limite l'envoi depuis d'autres sites
]);

$theme = $_COOKIE['theme'] ?? 'clair';
```

> Un cookie est stocké chez le visiteur, qui peut le lire et le modifier : n'y mettez jamais une information de confiance comme `est_admin=1`. Les données sensibles vont dans `$_SESSION`, sur le serveur.

## Sécuriser la session

L'identifiant de session est la **clé** du compte : quiconque le vole peut se faire passer pour l'utilisateur. Quelques réglages, à placer **avant** `session_start()` :

```php
<?php
ini_set('session.use_strict_mode', '1');   // refuse les identifiants inventés
session_set_cookie_params([
    'lifetime' => 0,         // cookie supprimé à la fermeture du navigateur
    'path' => '/',
    'secure' => true,
    'httponly' => true,
    'samesite' => 'Lax',
]);
session_start();
```

Et surtout, **juste après une connexion réussie**, changez l'identifiant de session :

```php
<?php
session_regenerate_id(true);
```

Cela empêche la **fixation de session** : un attaquant qui aurait réussi à imposer un identifiant connu à sa victime avant la connexion ne pourrait pas l'utiliser ensuite. Le `true` supprime l'ancienne session.

## Stocker les mots de passe : `password_hash`

On ne stocke **jamais** un mot de passe en clair : en cas de fuite de la base, tous les comptes seraient compromis (et souvent d'autres sites, car beaucoup de gens réutilisent leurs mots de passe). On stocke une **empreinte** (*hash*) calculée par un algorithme conçu pour être lent à attaquer :

```php
<?php
$motDePasse = 'Soleil-Matin-2026';

$hash1 = password_hash($motDePasse, PASSWORD_DEFAULT);
$hash2 = password_hash($motDePasse, PASSWORD_DEFAULT);

var_dump($hash1 === $hash2);
var_dump(password_verify('Soleil-Matin-2026', $hash1));
var_dump(password_verify('soleil-matin-2026', $hash1));
var_dump(password_get_info($hash1)['algoName']);
```

```text
bool(false)
bool(true)
bool(false)
string(6) "bcrypt"
```

- `password_hash()` ajoute automatiquement un **sel** (*salt*) aléatoire : deux empreintes du même mot de passe sont différentes, ce qui déjoue les tables de correspondance précalculées.
- `password_verify()` compare un mot de passe saisi avec l'empreinte stockée. On ne compare jamais des empreintes avec `===`.
- `PASSWORD_DEFAULT` désigne l'algorithme recommandé par PHP (bcrypt ici). Il peut évoluer : prévoyez une colonne de **255 caractères** dans la base.
- `password_needs_rehash($hash, PASSWORD_DEFAULT)` indique, après une connexion réussie, s'il faut recalculer l'empreinte avec des paramètres plus récents.

> N'utilisez jamais `md5()` ou `sha1()` pour des mots de passe : ces fonctions sont conçues pour être **rapides**, ce qui permet de tester des milliards de combinaisons.

## Un formulaire de connexion

Voici le cœur d'une page de connexion. `trouverUtilisateurParEmail()` interrogerait la base de données (module 5) et renverrait un tableau ou `null` :

```php
<?php
declare(strict_types=1);
session_start();
require_once __DIR__ . '/fonctions.php';

$erreur = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $email = trim((string) ($_POST['email'] ?? ''));
    $motDePasse = (string) ($_POST['mot_de_passe'] ?? '');

    $utilisateur = trouverUtilisateurParEmail($email);
    if ($utilisateur !== null && password_verify($motDePasse, $utilisateur['hash'])) {
        session_regenerate_id(true);
        $_SESSION['utilisateur_id'] = $utilisateur['id'];
        header('Location: compte.php', true, 303);
        exit;
    }
    $erreur = 'Email ou mot de passe incorrect.';
}
```

Remarquez le message d'erreur **unique** : dire « cet email n'existe pas » permettrait à un attaquant de savoir quels comptes existent. On ne fait pas non plus de `trim()` sur un mot de passe : les espaces en font partie.

## La faille CSRF

Supposons que votre site supprime un compte quand il reçoit un POST sur `supprimer-compte.php`. Un attaquant crée une page piégée sur **son** site, avec un formulaire caché qui s'envoie automatiquement vers votre site. Si la victime, connectée chez vous, visite cette page, son navigateur envoie la requête **avec son cookie de session** : votre script croit que c'est elle. C'est la faille **CSRF** (*Cross-Site Request Forgery*, falsification de requête intersite).

La parade classique est le **jeton anti-CSRF** (*CSRF token*) :

1. le serveur génère un jeton aléatoire, le garde en session et l'insère dans chaque formulaire, dans un champ caché ;
2. à la réception, il vérifie que le jeton envoyé est identique à celui de la session ;
3. le site de l'attaquant ne peut pas lire ce jeton : sa requête est refusée.

```php
<?php
declare(strict_types=1);

function jetonCsrf(array &$session): string
{
    if (empty($session['csrf'])) {
        $session['csrf'] = bin2hex(random_bytes(32));
    }
    return $session['csrf'];
}

function verifierCsrf(array $session, mixed $jetonRecu): bool
{
    return is_string($jetonRecu)
        && isset($session['csrf'])
        && hash_equals($session['csrf'], $jetonRecu);
}

$session = [];                         // dans une vraie page : $_SESSION
$jeton = jetonCsrf($session);
echo strlen($jeton), " caractères hexadécimaux\n";
var_dump($jeton === jetonCsrf($session));
var_dump(verifierCsrf($session, $jeton));
var_dump(verifierCsrf($session, 'jeton-invente'));
var_dump(verifierCsrf($session, null));
```

```text
64 caractères hexadécimaux
bool(true)
bool(true)
bool(false)
bool(false)
```

- `random_bytes(32)` produit 32 octets **cryptographiquement sûrs** ; `bin2hex` les écrit en 64 caractères hexadécimaux. N'utilisez pas `rand()` ni `uniqid()` pour un jeton de sécurité : ils sont prévisibles.
- `hash_equals()` compare deux chaînes en **temps constant**, ce qui évite de laisser deviner le jeton caractère par caractère en mesurant le temps de réponse.
- `array &$session` : le `&` passe le tableau **par référence**, la fonction peut donc le modifier. Dans une vraie page, on appelle `jetonCsrf($_SESSION)`.

Dans le formulaire :

```php
<form method="post" action="supprimer-compte.php">
  <input type="hidden" name="csrf" value="<?= e(jetonCsrf($_SESSION)) ?>">
  <button type="submit">Supprimer mon compte</button>
</form>
```

Et au début du script qui traite le formulaire :

```php
<?php
if (!verifierCsrf($_SESSION, $_POST['csrf'] ?? null)) {
    http_response_code(403);
    exit('Requête refusée.');
}
```

> L'attribut de cookie `SameSite=Lax` limite déjà fortement le CSRF dans les navigateurs récents, mais il ne remplace pas le jeton : protégez **chaque** formulaire qui modifie des données.

## À retenir

- `session_start()` avant tout affichage ; les données de `$_SESSION` restent sur le serveur.
- Cookies et sessions : options `secure`, `httponly`, `samesite` ; jamais d'information de confiance dans un cookie.
- `session_regenerate_id(true)` après chaque connexion réussie.
- Mots de passe : `password_hash()` pour stocker, `password_verify()` pour vérifier ; jamais `md5` ni `sha1`.
- Chaque formulaire qui modifie des données porte un jeton CSRF (`random_bytes`, vérifié avec `hash_equals`).

## Exercices

### Exercice 1 — Inscription et connexion simulées

Simulez une inscription (stockez l'empreinte de `"Bleu-Lagon-77"` dans un tableau `$utilisateur`), puis deux tentatives de connexion : la bonne et une avec une faute de frappe. Affichez « Connexion réussie » ou « Identifiants incorrects ».

```solution-php
<?php
$utilisateur = [
    'email' => 'nina@exemple.fr',
    'hash' => password_hash('Bleu-Lagon-77', PASSWORD_DEFAULT),
];

foreach (['Bleu-Lagon-77', 'Bleu-Lagon-78'] as $tentative) {
    echo password_verify($tentative, $utilisateur['hash'])
        ? "Connexion réussie\n"
        : "Identifiants incorrects\n";
}
```

```text
Connexion réussie
Identifiants incorrects
```

### Exercice 2 — Diagnostic de sécurité

Un site stocke `md5($motDePasse)` dans sa base et place `role=admin` dans un cookie pour les administrateurs. Expliquez les deux problèmes et les corrections.

```solution-text
1. md5 est rapide et sans sel : en cas de fuite, les mots de passe sont retrouvés très vite.
   Correction : password_hash() à l'inscription, password_verify() à la connexion.
2. Le cookie est modifiable par le visiteur : n'importe qui peut écrire role=admin.
   Correction : garder l'identifiant de l'utilisateur dans $_SESSION (côté serveur) et lire
   son rôle dans la base de données à chaque requête qui en a besoin.
```

### Exercice 3 — Où est le jeton ?

Pourquoi le site de l'attaquant ne peut-il pas simplement lire le jeton CSRF dans votre formulaire, puis l'envoyer ?

```solution-text
Le jeton est propre à la session de la victime et n'apparaît que dans les pages de votre site.
Le navigateur interdit à une page d'un autre site de lire le contenu de vos pages (politique de
même origine) : l'attaquant peut envoyer une requête à l'aveugle, mais pas lire la réponse ni le
formulaire. Sans le bon jeton, sa requête est refusée.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Programmation orientée objet
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi des objets ?

Jusqu'ici, un produit était un tableau associatif : `["nom" => "Clavier", "prix" => 49]`. C'est simple, mais rien n'empêche d'écrire `"prx"` par erreur, d'oublier une clé ou de mettre un prix négatif. La **programmation orientée objet** (POO) regroupe dans une même entité :

- des **données** : les **propriétés** (le nom, le prix) ;
- des **comportements** : les **méthodes** (calculer le prix TTC, appliquer une remise).

Une **classe** est le plan de construction ; un **objet** (ou **instance**) est un exemplaire construit à partir de ce plan. La plupart des bibliothèques et frameworks PHP modernes (Symfony, Laravel…) sont écrits en objet : savoir lire une classe est indispensable.

## Une première classe

```php
<?php
declare(strict_types=1);

class Produit
{
    public string $nom;
    public float $prixHt;

    public function __construct(string $nom, float $prixHt)
    {
        $this->nom = $nom;
        $this->prixHt = $prixHt;
    }

    public function prixTtc(): float
    {
        return round($this->prixHt * 1.2, 2);
    }
}

$clavier = new Produit('Clavier', 49.9);
$souris = new Produit('Souris', 19.0);

echo $clavier->nom, ' : ', $clavier->prixTtc(), " € TTC\n";
echo $souris->nom, ' : ', $souris->prixTtc(), " € TTC\n";
```

```text
Clavier : 59.88 € TTC
Souris : 22.8 € TTC
```

- `class Produit { … }` déclare la classe ; par convention, son nom commence par une majuscule (*PascalCase*).
- Les **propriétés typées** (`public string $nom;`) indiquent le type attendu.
- `__construct()` est le **constructeur** : il s'exécute automatiquement à la création avec `new`.
- `$this` désigne l'objet courant ; `->` accède à une propriété ou appelle une méthode.

## La promotion des propriétés du constructeur

PHP 8 permet de déclarer et d'initialiser les propriétés **directement dans les paramètres** du constructeur. Le code devient beaucoup plus court :

```php
<?php
declare(strict_types=1);

class Etudiant
{
    public function __construct(
        public string $prenom,
        public string $nom,
        public array $notes = [],
    ) {
    }

    public function nomComplet(): string
    {
        return "$this->prenom $this->nom";
    }

    public function moyenne(): ?float
    {
        if ($this->notes === []) {
            return null;
        }
        return round(array_sum($this->notes) / count($this->notes), 2);
    }
}

$lea = new Etudiant('Léa', 'Martin', [14, 16, 11]);
echo $lea->nomComplet(), ' : ', $lea->moyenne(), "\n";
$tom = new Etudiant('Tom', 'Bernard');
var_dump($tom->moyenne());
```

```text
Léa Martin : 13.67
NULL
```

Le mot-clé de visibilité (`public`, `private`…) devant un paramètre du constructeur suffit à en faire une propriété.

## La visibilité : protéger l'état de l'objet

| Mot-clé | Accessible depuis… |
|---|---|
| `public` | partout |
| `protected` | la classe et ses classes filles (leçon suivante) |
| `private` | la classe elle-même uniquement |

Le principe d'**encapsulation** : on rend les propriétés `private` et on n'expose que des méthodes qui **garantissent** la cohérence des données. Un compte bancaire ne doit jamais avoir un solde modifié sans contrôle :

```php
<?php
declare(strict_types=1);

class CompteBancaire
{
    private float $solde = 0.0;

    public function __construct(private string $titulaire)
    {
    }

    public function deposer(float $montant): void
    {
        if ($montant <= 0) {
            throw new InvalidArgumentException('Le montant doit être positif.');
        }
        $this->solde += $montant;
    }

    public function retirer(float $montant): bool
    {
        if ($montant <= 0 || $montant > $this->solde) {
            return false;
        }
        $this->solde -= $montant;
        return true;
    }

    public function solde(): float
    {
        return $this->solde;
    }
}

$compte = new CompteBancaire('Inès');
$compte->deposer(100);
var_dump($compte->retirer(30));
var_dump($compte->retirer(500));
echo 'Solde : ', $compte->solde(), " €\n";
```

```text
bool(true)
bool(false)
Solde : 70 €
```

Écrire `$compte->solde = 1000000;` depuis l'extérieur provoquerait une erreur `Cannot access private property`. La seule façon de modifier le solde passe par `deposer()` et `retirer()`, qui contrôlent les montants. `throw` lève une **exception** : vous les étudierez à la leçon 3.

## Les propriétés en lecture seule : `readonly`

Depuis PHP 8.1, une propriété `readonly` ne peut être initialisée **qu'une seule fois**, depuis l'intérieur de la classe (en général dans le constructeur). Idéal pour des valeurs qui ne doivent jamais changer, comme un identifiant ou une adresse email :

```php
<?php
declare(strict_types=1);

class Utilisateur
{
    public function __construct(
        public readonly int $id,
        public readonly string $email,
    ) {
    }
}

$u = new Utilisateur(42, 'amina@exemple.fr');
echo $u->email, "\n";
try {
    $u->email = 'pirate@exemple.fr';
} catch (Error $e) {
    echo $e->getMessage(), "\n";
}
```

```text
amina@exemple.fr
Cannot modify readonly property Utilisateur::$email
```

## Les objets sont manipulés par « poignée »

Quand on affecte un objet à une autre variable, on ne le **copie pas** : les deux variables désignent le **même** objet. Pour obtenir une copie indépendante, on utilise `clone` :

```php
<?php
class Panier
{
    public array $articles = [];
}

$a = new Panier();
$b = $a;              // même objet
$b->articles[] = 'livre';
echo count($a->articles), "\n";

$c = clone $a;        // copie
$c->articles[] = 'stylo';
echo count($a->articles), ' / ', count($c->articles), "\n";
```

```text
1
1 / 2
```

C'est une différence importante avec les tableaux, qui eux sont **copiés** lors d'une affectation.

## Afficher un objet : `__toString`

La méthode spéciale `__toString()` définit le texte utilisé quand on affiche l'objet avec `echo` :

```php
<?php
class Prix
{
    public function __construct(private float $montant)
    {
    }

    public function __toString(): string
    {
        return number_format($this->montant, 2, ',', ' ') . ' €';
    }
}

echo new Prix(1299.5), "\n";
```

```text
1 299,50 €
```

Les méthodes dont le nom commence par `__` (`__construct`, `__toString`…) sont appelées **méthodes magiques** : PHP les appelle automatiquement dans certaines situations.

## À retenir

- Une classe regroupe propriétés (données) et méthodes (comportements) ; `new` crée un objet.
- `$this->propriete` dans la classe, `$objet->methode()` à l'extérieur.
- La promotion du constructeur (`public function __construct(private string $nom)`) déclare et initialise en une ligne.
- Encapsulation : propriétés `private`, méthodes publiques qui contrôlent les modifications.
- `readonly` interdit toute modification après l'initialisation ; `clone` copie un objet.

## Exercices

### Exercice 1 — Rectangle

Créez une classe `Rectangle` (largeur, hauteur promues dans le constructeur) avec les méthodes `aire()` et `perimetre()`. Testez avec 4 × 2,5.

```solution-php
<?php
declare(strict_types=1);

class Rectangle
{
    public function __construct(
        private float $largeur,
        private float $hauteur,
    ) {
    }

    public function aire(): float
    {
        return $this->largeur * $this->hauteur;
    }

    public function perimetre(): float
    {
        return 2 * ($this->largeur + $this->hauteur);
    }
}

$r = new Rectangle(4, 2.5);
echo 'Aire : ', $r->aire(), "\n";
echo 'Périmètre : ', $r->perimetre(), "\n";
```

```text
Aire : 10
Périmètre : 13
```

### Exercice 2 — Compteur de stock

Écrivez une classe `Stock` avec une quantité privée, une méthode `ajouter(int $n)`, une méthode `sortir(int $n): bool` qui refuse de descendre sous zéro, et une méthode `quantite()`.

```solution-php
<?php
declare(strict_types=1);

class Stock
{
    private int $quantite = 0;

    public function ajouter(int $n): void
    {
        if ($n > 0) {
            $this->quantite += $n;
        }
    }

    public function sortir(int $n): bool
    {
        if ($n <= 0 || $n > $this->quantite) {
            return false;
        }
        $this->quantite -= $n;
        return true;
    }

    public function quantite(): int
    {
        return $this->quantite;
    }
}

$stock = new Stock();
$stock->ajouter(10);
var_dump($stock->sortir(4));
var_dump($stock->sortir(7));
echo $stock->quantite(), "\n";
```

```text
bool(true)
bool(false)
6
```

### Exercice 3 — Copie ou pas ?

Qu'affiche ce code, et pourquoi ? `$p1 = new Produit('Lampe', 20); $p2 = $p1; $p2->prixHt = 30; echo $p1->prixHt;`

```solution-text
Il affiche 30. $p2 = $p1 ne copie pas l'objet : les deux variables désignent le même objet.
Pour une copie indépendante, il faut écrire $p2 = clone $p1;
```
"""

M4_L2 = r"""
## L'héritage : `extends`

L'**héritage** permet de créer une classe **fille** à partir d'une classe **mère** : la fille récupère les propriétés et méthodes de la mère, et peut en ajouter ou en **redéfinir**.

```php
<?php
declare(strict_types=1);

class Formation
{
    public function __construct(
        protected string $titre,
        protected int $dureeHeures,
    ) {
    }

    public function description(): string
    {
        return "$this->titre ($this->dureeHeures h)";
    }
}

class FormationCertifiante extends Formation
{
    public function __construct(
        string $titre,
        int $dureeHeures,
        private string $certificat,
    ) {
        parent::__construct($titre, $dureeHeures);
    }

    public function description(): string
    {
        return parent::description() . " — certificat : $this->certificat";
    }
}

$f1 = new Formation('PHP pour débutants', 11);
$f2 = new FormationCertifiante('Cybersécurité', 30, 'SMK Sécurité');
echo $f1->description(), "\n";
echo $f2->description(), "\n";
var_dump($f2 instanceof Formation);
```

```text
PHP pour débutants (11 h)
Cybersécurité (30 h) — certificat : SMK Sécurité
bool(true)
```

- `extends Formation` : `FormationCertifiante` hérite de `Formation`.
- Les propriétés `protected` de la mère sont accessibles dans la fille, mais pas depuis l'extérieur.
- `parent::__construct(…)` appelle le constructeur de la mère ; `parent::description()` réutilise sa méthode avant de la compléter.
- `instanceof` vérifie qu'un objet est d'une classe donnée **ou d'une de ses filles** : une formation certifiante **est une** formation.

> Utilisez l'héritage seulement pour une vraie relation « **est un** » (une formation certifiante est une formation). Pour réutiliser du code entre classes sans lien, préférez passer un objet en paramètre (on parle de **composition**).

## Les classes abstraites

Une classe **abstraite** (`abstract`) ne peut pas être instanciée : elle sert de modèle commun. Elle peut déclarer des **méthodes abstraites**, sans corps, que chaque fille est **obligée** d'écrire :

```php
<?php
declare(strict_types=1);

abstract class Forme
{
    abstract public function aire(): float;

    public function decrire(): string
    {
        return static::class . ' d\'aire ' . round($this->aire(), 2);
    }
}

class Cercle extends Forme
{
    public function __construct(private float $rayon)
    {
    }

    public function aire(): float
    {
        return M_PI * $this->rayon ** 2;
    }
}

class Carre extends Forme
{
    public function __construct(private float $cote)
    {
    }

    public function aire(): float
    {
        return $this->cote ** 2;
    }
}

$formes = [new Cercle(1), new Carre(3)];
foreach ($formes as $forme) {
    echo $forme->decrire(), "\n";
}
```

```text
Cercle d'aire 3.14
Carre d'aire 9
```

La méthode `decrire()`, écrite une seule fois dans `Forme`, appelle `aire()` : chaque objet utilise **sa propre** version. C'est le **polymorphisme** : un même appel, des comportements adaptés à chaque classe. `static::class` donne le nom de la classe réelle de l'objet. Écrire `new Forme()` provoquerait l'erreur `Cannot instantiate abstract class Forme`.

## Les interfaces

Une **interface** est un **contrat** : elle liste des méthodes publiques qu'une classe s'engage à fournir, sans dire comment. Une classe peut implémenter **plusieurs** interfaces (alors qu'elle n'hérite que d'une seule classe) :

```php
<?php
declare(strict_types=1);

interface Notifiable
{
    public function envoyer(string $message): string;
}

class NotificationEmail implements Notifiable
{
    public function __construct(private string $adresse)
    {
    }

    public function envoyer(string $message): string
    {
        return "Email à $this->adresse : $message";
    }
}

class NotificationSms implements Notifiable
{
    public function __construct(private string $numero)
    {
    }

    public function envoyer(string $message): string
    {
        return "SMS au $this->numero : $message";
    }
}

function prevenir(Notifiable $canal, string $message): void
{
    echo $canal->envoyer($message), "\n";
}

prevenir(new NotificationEmail('hugo@exemple.fr'), 'Votre certificat est prêt.');
prevenir(new NotificationSms('06 00 00 00 00'), 'Votre certificat est prêt.');
```

```text
Email à hugo@exemple.fr : Votre certificat est prêt.
SMS au 06 00 00 00 00 : Votre certificat est prêt.
```

La fonction `prevenir()` accepte **n'importe quel** objet qui respecte le contrat `Notifiable`. On peut ajouter demain une notification par messagerie sans modifier `prevenir()`.

| | Classe abstraite | Interface |
|---|---|---|
| Contient du code ? | oui (méthodes concrètes et abstraites) | non, seulement des signatures (et des constantes) |
| Propriétés ? | oui | non |
| Combien par classe ? | une seule (`extends`) | plusieurs (`implements A, B`) |
| Relation exprimée | « est un » | « sait faire » |

## Les membres statiques

Une propriété ou une méthode `static` appartient à la **classe** elle-même, et non à chaque objet. On y accède avec `::` :

```php
<?php
declare(strict_types=1);

class Commande
{
    private static int $compteur = 0;
    public const TVA = 0.2;

    public readonly string $reference;

    public function __construct(public readonly float $montantHt)
    {
        self::$compteur++;
        $this->reference = sprintf('CMD-%04d', self::$compteur);
    }

    public static function nombreCreees(): int
    {
        return self::$compteur;
    }

    public function montantTtc(): float
    {
        return round($this->montantHt * (1 + self::TVA), 2);
    }
}

$c1 = new Commande(100);
$c2 = new Commande(45.5);
echo $c1->reference, ' : ', $c1->montantTtc(), " €\n";
echo $c2->reference, ' : ', $c2->montantTtc(), " €\n";
echo 'Commandes créées : ', Commande::nombreCreees(), "\n";
echo 'TVA : ', Commande::TVA * 100, " %\n";
```

```text
CMD-0001 : 120 €
CMD-0002 : 54.6 €
Commandes créées : 2
TVA : 20 %
```

- `self::` désigne la classe courante ; `Commande::nombreCreees()` s'appelle sans objet.
- `const` dans une classe définit une **constante de classe** (`Commande::TVA`).
- Une méthode statique n'a pas de `$this` : elle ne connaît aucun objet en particulier.

> Les propriétés statiques sont partagées par tout le script, comme des variables globales : utilisez-les avec modération. Les constantes de classe et les méthodes statiques « de fabrication » sont, elles, très courantes.

## Empêcher l'héritage : `final`

Le mot-clé `final` interdit d'hériter d'une classe (`final class Facture`) ou de redéfinir une méthode (`final public function total()`). Il protège un comportement qui ne doit pas être modifié par une classe fille.

## À retenir

- `class Fille extends Mere` : la fille hérite et peut redéfinir ; `parent::` appelle la version de la mère.
- `protected` : visible dans la classe et ses filles.
- Une classe `abstract` ne s'instancie pas et impose ses méthodes abstraites aux filles.
- Une `interface` est un contrat ; une classe peut en implémenter plusieurs ; on type les paramètres avec l'interface.
- `static` et `const` appartiennent à la classe : `Classe::methode()`, `self::CONSTANTE`.

## Exercices

### Exercice 1 — Employés

Créez une classe `Employe` (nom, salaire mensuel, méthode `salaireAnnuel()` = 12 mois) et une classe fille `Manager` qui ajoute une prime annuelle à `salaireAnnuel()`. Testez avec 2 500 € par mois et une prime de 5 000 €.

```solution-php
<?php
declare(strict_types=1);

class Employe
{
    public function __construct(
        protected string $nom,
        protected float $salaireMensuel,
    ) {
    }

    public function salaireAnnuel(): float
    {
        return $this->salaireMensuel * 12;
    }
}

class Manager extends Employe
{
    public function __construct(string $nom, float $salaireMensuel, private float $prime)
    {
        parent::__construct($nom, $salaireMensuel);
    }

    public function salaireAnnuel(): float
    {
        return parent::salaireAnnuel() + $this->prime;
    }
}

echo (new Employe('Nora', 2500))->salaireAnnuel(), "\n";
echo (new Manager('Yanis', 2500, 5000))->salaireAnnuel(), "\n";
```

```text
30000
35000
```

### Exercice 2 — Interface Exportable

Écrivez une interface `Exportable` avec la méthode `versCsv(): string`, et une classe `Contact` (nom, email) qui l'implémente. Affichez la ligne CSV de deux contacts.

```solution-php
<?php
declare(strict_types=1);

interface Exportable
{
    public function versCsv(): string;
}

class Contact implements Exportable
{
    public function __construct(
        private string $nom,
        private string $email,
    ) {
    }

    public function versCsv(): string
    {
        return "$this->nom;$this->email";
    }
}

$contacts = [new Contact('Chloé Petit', 'chloe@exemple.fr'), new Contact('Max Roux', 'max@exemple.fr')];
foreach ($contacts as $contact) {
    echo $contact->versCsv(), "\n";
}
```

```text
Chloé Petit;chloe@exemple.fr
Max Roux;max@exemple.fr
```

### Exercice 3 — Abstraite ou interface ?

Vous modélisez des moyens de paiement (carte, virement, portefeuille électronique). Chacun doit fournir `payer(float $montant)`, et tous partagent une méthode `journaliser()` identique. Que choisissez-vous ?

```solution-text
Une interface MoyenDePaiement déclarant payer(), pour pouvoir typer les paramètres sur le contrat,
et une classe abstraite qui implémente cette interface et fournit le code commun journaliser().
Chaque moyen de paiement hérite de la classe abstraite et écrit sa propre méthode payer().
Une classe abstraite seule fonctionnerait aussi ; l'interface laisse la liberté d'ajouter plus tard
un moyen de paiement qui n'hérite pas de cette classe.
```
"""

M4_L3 = r"""
## Les exceptions

Quand une opération ne peut pas aboutir (fichier absent, donnée invalide, base de données injoignable), le code **lève une exception** avec `throw`. L'exécution s'interrompt et « remonte » jusqu'au premier bloc `catch` capable de la traiter :

```php
<?php
declare(strict_types=1);

function diviser(float $a, float $b): float
{
    if ($b == 0) {
        throw new InvalidArgumentException('Division par zéro impossible.');
    }
    return $a / $b;
}

try {
    echo diviser(10, 4), "\n";
    echo diviser(1, 0), "\n";
    echo "Cette ligne n'est jamais atteinte.\n";
} catch (InvalidArgumentException $e) {
    echo 'Erreur : ', $e->getMessage(), "\n";
} finally {
    echo "Calcul terminé.\n";
}
```

```text
2.5
Erreur : Division par zéro impossible.
Calcul terminé.
```

- `try { … }` contient le code qui peut échouer.
- `catch (Type $e)` traite les exceptions de ce type ; `$e->getMessage()` donne le message.
- `finally { … }` s'exécute **dans tous les cas**, exception ou non : utile pour libérer une ressource.
- Une exception que personne n'attrape arrête le script avec une `Fatal error: Uncaught …`.

## La hiérarchie des erreurs

Toutes les erreurs que l'on peut attraper implémentent l'interface `Throwable` :

| Famille | Exemples | Origine |
|---|---|---|
| `Exception` | `InvalidArgumentException`, `RuntimeException`, `PDOException`, `JsonException` | problèmes « métier » ou externes, levés par le code ou les extensions |
| `Error` | `TypeError`, `ValueError`, `DivisionByZeroError`, `UnhandledMatchError` | erreurs de programmation détectées par PHP |

On peut enchaîner plusieurs `catch`, du plus précis au plus général, ou regrouper des types avec `|` :

```php
<?php
declare(strict_types=1);

function lireAge(string $json): int
{
    $donnees = json_decode($json, true, flags: JSON_THROW_ON_ERROR);
    $age = $donnees['age'] ?? throw new RuntimeException('Champ « age » manquant.');
    return intdiv(100, $age);
}

foreach (['{"age": 25}', '{"age": 0}', '{"nom": "Léo"}', '{age: 25'] as $entree) {
    try {
        echo lireAge($entree), "\n";
    } catch (JsonException $e) {
        echo "JSON invalide\n";
    } catch (DivisionByZeroError | RuntimeException $e) {
        echo get_class($e), ' : ', $e->getMessage(), "\n";
    }
}
```

```text
4
DivisionByZeroError : Division by zero
RuntimeException : Champ « age » manquant.
JSON invalide
```

Depuis PHP 8, `throw` est une **expression** : on peut l'écrire après `??`, comme ci-dessus. L'argument nommé `flags:` évite de préciser les paramètres intermédiaires de `json_decode`.

> N'attrapez une exception que si vous savez quoi en faire (afficher un message, réessayer, journaliser). Un `catch` vide qui « avale » l'erreur cache les problèmes au lieu de les résoudre.

## Créer ses propres exceptions

Une classe d'exception personnalisée rend le code plus expressif et permet de traiter précisément un cas :

```php
<?php
declare(strict_types=1);

class StockInsuffisantException extends RuntimeException
{
    public function __construct(string $produit, int $demande, int $disponible)
    {
        parent::__construct("Stock insuffisant pour $produit : $demande demandés, $disponible disponibles.");
    }
}

function commander(array &$stock, string $produit, int $quantite): void
{
    $disponible = $stock[$produit] ?? 0;
    if ($quantite > $disponible) {
        throw new StockInsuffisantException($produit, $quantite, $disponible);
    }
    $stock[$produit] = $disponible - $quantite;
}

$stock = ['cahier' => 5];
try {
    commander($stock, 'cahier', 3);
    echo "Commande 1 validée, reste {$stock['cahier']}\n";
    commander($stock, 'cahier', 4);
} catch (StockInsuffisantException $e) {
    echo $e->getMessage(), "\n";
}
```

```text
Commande 1 validée, reste 2
Stock insuffisant pour cahier : 4 demandés, 2 disponibles.
```

> Sur un site en production, n'affichez jamais `$e->getMessage()` d'une erreur technique (base de données, fichier) au visiteur : enregistrez-la avec `error_log()` et affichez un message générique.

## Les énumérations : `enum`

Une **énumération** (PHP 8.1) définit une liste **fermée** de valeurs possibles. Plus sûre qu'une chaîne libre, elle empêche les fautes de frappe comme `"publie"` au lieu de `"publié"` :

```php
<?php
declare(strict_types=1);

enum Statut: string
{
    case Brouillon = 'brouillon';
    case Publie = 'publie';
    case Archive = 'archive';

    public function libelle(): string
    {
        return match ($this) {
            Statut::Brouillon => 'Brouillon',
            Statut::Publie => 'Publié',
            Statut::Archive => 'Archivé',
        };
    }
}

$statut = Statut::from('publie');
echo $statut->libelle(), "\n";
echo $statut->value, "\n";
var_dump($statut === Statut::Publie);
var_dump(Statut::tryFrom('supprime'));
echo count(Statut::cases()), " statuts possibles\n";
```

```text
Publié
publie
bool(true)
NULL
3 statuts possibles
```

- `enum Statut: string` est une énumération **adossée** (*backed enum*) : chaque cas a une valeur stockable en base de données.
- `Statut::from('publie')` retrouve le cas à partir de la valeur (exception `ValueError` si elle n'existe pas) ; `tryFrom()` renvoie `null` à la place, pratique pour une donnée venant d'un formulaire.
- `->value` donne la valeur ; `cases()` la liste des cas ; une énumération peut avoir des méthodes.
- Le `match` sur `$this` est exhaustif : si l'on ajoute un cas sans le traiter, PHP lèvera une `UnhandledMatchError`.

## Organiser son code : espaces de noms et autoloading

Dans un vrai projet, chaque classe est rangée dans son propre fichier, et les classes sont regroupées dans des **espaces de noms** (*namespaces*) pour éviter les conflits de noms (deux bibliothèques peuvent chacune avoir une classe `Client`) :

```php
<?php
// src/Boutique/Produit.php
declare(strict_types=1);

namespace App\Boutique;

class Produit
{
    public function __construct(public readonly string $nom)
    {
    }
}
```

```php
<?php
// public/index.php
declare(strict_types=1);

require __DIR__ . '/../vendor/autoload.php';

use App\Boutique\Produit;

$p = new Produit('Lampe');
echo $p->nom;
```

- `namespace App\Boutique;` place la classe dans cet espace ; son nom complet est `App\Boutique\Produit`.
- `use App\Boutique\Produit;` permet ensuite d'écrire simplement `Produit`.
- Plutôt que d'écrire un `require` par classe, on utilise un **chargeur automatique** (*autoloader*) : PHP charge le fichier d'une classe la première fois qu'on l'utilise.

L'outil standard pour cela est **Composer**, le gestionnaire de dépendances de PHP. Dans le fichier `composer.json` du projet, on associe un préfixe d'espace de noms à un dossier (convention **PSR-4**) :

```json
{
    "autoload": {
        "psr-4": {
            "App\\": "src/"
        }
    }
}
```

Après la commande `composer dump-autoload`, la classe `App\Boutique\Produit` est cherchée automatiquement dans `src/Boutique/Produit.php`. Composer sert aussi à installer des bibliothèques (`composer require …`) : vous le rencontrerez dans tous les projets PHP professionnels.

## À retenir

- `throw` lève une exception ; `try` / `catch` / `finally` la traite ; plusieurs `catch` du plus précis au plus général.
- `Exception` pour les problèmes métier ou externes, `Error` pour les erreurs de programmation ; les deux sont des `Throwable`.
- Créez vos exceptions en héritant de `RuntimeException` ou `InvalidArgumentException`.
- `enum Statut: string` définit une liste fermée de valeurs ; `from`, `tryFrom`, `cases`, `->value`.
- `namespace` et `use` organisent les classes ; Composer fournit l'autoloading (PSR-4).

## Exercices

### Exercice 1 — Validation par exception

Écrivez une fonction `creerPseudo(string $pseudo): string` qui lève une `InvalidArgumentException` si le pseudo (après `trim`) fait moins de 3 caractères, et le renvoie sinon. Testez avec « Zoé » puis « Al ».

```solution-php
<?php
declare(strict_types=1);

function creerPseudo(string $pseudo): string
{
    $pseudo = trim($pseudo);
    if (mb_strlen($pseudo) < 3) {
        throw new InvalidArgumentException("Pseudo trop court : « $pseudo ».");
    }
    return $pseudo;
}

foreach (['Zoé', 'Al'] as $essai) {
    try {
        $pseudo = creerPseudo($essai);
        echo "Accepté : $pseudo\n";
    } catch (InvalidArgumentException $e) {
        echo 'Refusé. ', $e->getMessage(), "\n";
    }
}
```

```text
Accepté : Zoé
Refusé. Pseudo trop court : « Al ».
```

Piège : n'écrivez pas `echo 'Accepté : ', creerPseudo($essai);`. Avec des virgules, `echo` affiche chaque valeur l'une après l'autre : « Accepté : » serait déjà affiché au moment où l'exception est levée. On appelle donc la fonction **avant** d'afficher.

### Exercice 2 — Énumération de niveaux

Créez une énumération `Niveau: string` avec les cas `Debutant = 'debutant'`, `Intermediaire = 'intermediaire'`, `Avance = 'avance'` et une méthode `etoiles(): string` qui renvoie `*`, `**` ou `***`. Affichez le niveau correspondant à la chaîne `"avance"`, puis testez une valeur inconnue avec `tryFrom`.

```solution-php
<?php
declare(strict_types=1);

enum Niveau: string
{
    case Debutant = 'debutant';
    case Intermediaire = 'intermediaire';
    case Avance = 'avance';

    public function etoiles(): string
    {
        return match ($this) {
            Niveau::Debutant => '*',
            Niveau::Intermediaire => '**',
            Niveau::Avance => '***',
        };
    }
}

echo Niveau::from('avance')->etoiles(), "\n";
$inconnu = Niveau::tryFrom('expert');
echo $inconnu === null ? "Niveau inconnu\n" : $inconnu->etoiles() . "\n";
```

```text
***
Niveau inconnu
```

### Exercice 3 — Ordre des catch

Pourquoi ce code pose-t-il problème ? `try { … } catch (Exception $e) { … } catch (InvalidArgumentException $e) { … }`

```solution-text
InvalidArgumentException hérite de Exception : le premier catch attrape donc déjà toutes les
InvalidArgumentException, et le second ne sera jamais exécuté. Il faut placer les types les plus
précis en premier : catch (InvalidArgumentException $e) puis catch (Exception $e).
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Base de données avec PDO
# ---------------------------------------------------------------------------
M5_L1 = r"""
## PDO : une interface pour toutes les bases

Un site dynamique stocke ses données (utilisateurs, articles, commandes) dans une **base de données**. PHP dispose de **PDO** (*PHP Data Objects*), une interface orientée objet qui fonctionne de la même façon avec MySQL/MariaDB, PostgreSQL, SQLite et d'autres : seule la chaîne de connexion change. (L'extension `mysqli` existe aussi, mais elle ne fonctionne qu'avec MySQL.)

Ce module suppose que vous connaissez les bases du SQL (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `WHERE`). Si ce n'est pas le cas, la formation « SQL pour débutants » vous les apprendra.

## Se connecter à MySQL

La connexion se fait en créant un objet `PDO` avec trois informations : le **DSN** (*Data Source Name*, la description de la base), l'utilisateur et le mot de passe.

```php
<?php
// connexion.php
declare(strict_types=1);

function connexion(): PDO
{
    $dsn = sprintf(
        'mysql:host=%s;port=%s;dbname=%s;charset=utf8mb4',
        getenv('DB_HOST') ?: '127.0.0.1',
        getenv('DB_PORT') ?: '3306',
        getenv('DB_NAME') ?: 'boutique'
    );

    return new PDO($dsn, getenv('DB_USER') ?: 'boutique_app', getenv('DB_PASSWORD') ?: '', [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES => false,
    ]);
}

try {
    $pdo = connexion();
} catch (PDOException $e) {
    error_log('Connexion à la base impossible : ' . $e->getMessage());
    http_response_code(503);
    exit('Service momentanément indisponible.');
}
```

Les éléments importants :

| Élément | Rôle |
|---|---|
| `charset=utf8mb4` | encodage complet de l'Unicode (accents, emojis) ; `utf8` seul est incomplet dans MySQL |
| `ATTR_ERRMODE => ERRMODE_EXCEPTION` | toute erreur SQL lève une `PDOException` (c'est le comportement par défaut depuis PHP 8, mais on l'écrit explicitement) |
| `ATTR_DEFAULT_FETCH_MODE => FETCH_ASSOC` | chaque ligne est un tableau associatif `colonne => valeur` |
| `ATTR_EMULATE_PREPARES => false` | demande au serveur MySQL de préparer réellement les requêtes (leçon suivante) |

> **Jamais de mot de passe dans le code.** Le code finit dans un dépôt Git, partagé, copié… Lisez les identifiants dans des **variables d'environnement** (`getenv()`), ou dans un fichier de configuration placé **en dehors** du dossier public du site et exclu du dépôt (`.gitignore`).

Remarquez aussi le `catch` : le message technique (qui peut contenir le nom du serveur ou de l'utilisateur) part dans le journal avec `error_log()` ; le visiteur ne voit qu'un message neutre.

> Un compte de base de données dédié à l'application, avec **uniquement** les droits nécessaires (par exemple `SELECT`, `INSERT`, `UPDATE` sur ses tables), limite les dégâts en cas de faille. N'utilisez jamais le compte administrateur `root` dans une application.

## S'entraîner avec SQLite

Pour pratiquer sans installer de serveur, PDO peut utiliser **SQLite**, une base contenue dans un simple fichier, ou même **en mémoire** (`sqlite::memory:`) : la base disparaît à la fin du script. Toutes les méthodes PDO s'utilisent exactement de la même façon qu'avec MySQL ; seules quelques syntaxes SQL diffèrent (par exemple `INTEGER PRIMARY KEY AUTOINCREMENT` au lieu de `INT AUTO_INCREMENT`).

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);

$pdo->exec('CREATE TABLE produits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prix REAL NOT NULL,
    stock INTEGER NOT NULL
)');

$ajoutes = $pdo->exec("INSERT INTO produits (nom, prix, stock) VALUES
    ('Clavier', 49.9, 12),
    ('Souris', 19.0, 40),
    ('Écran', 189.0, 3)");
echo "$ajoutes produits ajoutés\n";
```

```text
3 produits ajoutés
```

`exec()` exécute une requête et renvoie le **nombre de lignes concernées**. On la réserve aux requêtes **fixes**, sans aucune donnée venant de l'utilisateur.

## Lire des résultats

`query()` exécute un `SELECT` sans paramètre et renvoie un objet `PDOStatement` (le résultat). Plusieurs façons de le lire :

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec('CREATE TABLE produits (id INTEGER PRIMARY KEY, nom TEXT, prix REAL, stock INTEGER)');
$pdo->exec("INSERT INTO produits (nom, prix, stock) VALUES
    ('Clavier', 49.9, 12), ('Souris', 19.0, 40), ('Écran', 189.0, 3)");

// 1. Toutes les lignes d'un coup
$produits = $pdo->query('SELECT nom, prix FROM produits ORDER BY prix')->fetchAll();
print_r($produits[0]);

// 2. Ligne par ligne, avec foreach
foreach ($pdo->query('SELECT nom, stock FROM produits WHERE stock < 20') as $ligne) {
    echo "{$ligne['nom']} : {$ligne['stock']} en stock\n";
}

// 3. Une seule ligne
$cher = $pdo->query('SELECT nom, prix FROM produits ORDER BY prix DESC LIMIT 1')->fetch();
echo "Le plus cher : {$cher['nom']}\n";

// 4. Une seule valeur
$nombre = $pdo->query('SELECT COUNT(*) FROM produits')->fetchColumn();
echo "Nombre de produits : $nombre\n";

// 5. Un tableau clé => valeur
print_r($pdo->query('SELECT nom, prix FROM produits')->fetchAll(PDO::FETCH_KEY_PAIR));
```

```text
Array
(
    [nom] => Souris
    [prix] => 19
)
Clavier : 12 en stock
Écran : 3 en stock
Le plus cher : Écran
Nombre de produits : 3
Array
(
    [Clavier] => 49.9
    [Souris] => 19
    [Écran] => 189
)
```

| Méthode | Renvoie |
|---|---|
| `fetchAll()` | un tableau de toutes les lignes |
| `fetch()` | la ligne suivante, ou `false` s'il n'y en a plus |
| `fetchColumn()` | la première colonne de la ligne suivante |
| `fetchAll(PDO::FETCH_KEY_PAIR)` | un tableau `colonne1 => colonne2` |

> `fetchAll()` charge tout en mémoire : parfait pour quelques centaines de lignes. Pour des volumes importants, parcourez le résultat avec `foreach` et limitez toujours le nombre de lignes avec `LIMIT`.

Les valeurs reçues dépendent du pilote et de sa configuration : selon les cas, un nombre peut arriver sous forme d'entier ou de **chaîne** (`"49.9"`). Convertissez explicitement avec `(int)` ou `(float)` quand le type compte.

## Gérer les erreurs SQL

Avec `ERRMODE_EXCEPTION`, une requête invalide lève une `PDOException` :

```php
<?php
$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
try {
    $pdo->query('SELECT * FROM produit');
} catch (PDOException $e) {
    echo 'Code SQLSTATE : ', $e->getCode(), "\n";
    echo $e->getMessage(), "\n";
}
```

```text
Code SQLSTATE : HY000
SQLSTATE[HY000]: General error: 1 no such table: produit
```

La table s'appelle `produits` et non `produit` : l'exception le signale immédiatement. Sans ce mode, l'erreur pourrait passer inaperçue et provoquer des bogues plus loin.

## À retenir

- PDO offre la même interface pour MySQL, PostgreSQL, SQLite… ; seul le DSN change.
- DSN MySQL avec `charset=utf8mb4` ; options `ERRMODE_EXCEPTION`, `FETCH_ASSOC`, `EMULATE_PREPARES => false`.
- Identifiants dans des variables d'environnement, jamais dans le code ; un compte de base aux droits limités.
- `exec()` pour des requêtes fixes ; `query()` puis `fetchAll()`, `fetch()`, `fetchColumn()` pour lire.
- En cas de `PDOException` : `error_log()` pour le détail, message neutre pour le visiteur.

## Exercices

### Exercice 1 — Inventaire

Créez en mémoire une table `livres (titre, auteur, annee)` avec trois livres de votre choix, puis affichez-les du plus ancien au plus récent au format `annee — titre (auteur)`.

```solution-php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec('CREATE TABLE livres (id INTEGER PRIMARY KEY, titre TEXT, auteur TEXT, annee INTEGER)');
$pdo->exec("INSERT INTO livres (titre, auteur, annee) VALUES
    ('Les Misérables', 'Victor Hugo', 1862),
    ('Madame Bovary', 'Gustave Flaubert', 1857),
    ('Germinal', 'Émile Zola', 1885)");

foreach ($pdo->query('SELECT titre, auteur, annee FROM livres ORDER BY annee') as $livre) {
    echo "{$livre['annee']} — {$livre['titre']} ({$livre['auteur']})\n";
}
```

```text
1857 — Madame Bovary (Gustave Flaubert)
1862 — Les Misérables (Victor Hugo)
1885 — Germinal (Émile Zola)
```

### Exercice 2 — Statistiques

Avec la même table, affichez en une requête le nombre de livres et l'année moyenne de publication (arrondie à l'entier) en utilisant `fetch()`.

```solution-php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec('CREATE TABLE livres (id INTEGER PRIMARY KEY, titre TEXT, auteur TEXT, annee INTEGER)');
$pdo->exec("INSERT INTO livres (titre, auteur, annee) VALUES
    ('Les Misérables', 'Victor Hugo', 1862),
    ('Madame Bovary', 'Gustave Flaubert', 1857),
    ('Germinal', 'Émile Zola', 1885)");

$stats = $pdo->query('SELECT COUNT(*) AS nombre, AVG(annee) AS moyenne FROM livres')->fetch();
echo "{$stats['nombre']} livres, année moyenne : " . round((float) $stats['moyenne']) . "\n";
```

```text
3 livres, année moyenne : 1868
```

Les alias `AS nombre` et `AS moyenne` donnent des noms de clés lisibles dans le tableau associatif.

### Exercice 3 — Où ranger le mot de passe ?

Un collègue a écrit `new PDO('mysql:host=db;dbname=shop', 'root', 'Azerty123')` dans `index.php`. Listez les problèmes.

```solution-text
1. Le mot de passe est écrit dans le code : il se retrouvera dans le dépôt Git et chez toute
   personne ayant accès au code. Il faut le lire dans une variable d'environnement.
2. Le compte root a tous les droits : une faille permettrait de tout lire ou tout supprimer.
   Il faut un compte dédié aux droits limités.
3. Le DSN ne précise pas charset=utf8mb4 : risque de problèmes d'encodage.
4. Aucune option n'est passée (FETCH_ASSOC, EMULATE_PREPARES) et l'erreur de connexion n'est pas
   interceptée : le visiteur pourrait voir un message technique.
```
"""

M5_L2 = r"""
## La faille d'injection SQL

Imaginons une recherche d'utilisateur écrite en **concaténant** la saisie dans la requête :

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec('CREATE TABLE utilisateurs (id INTEGER PRIMARY KEY, email TEXT, role TEXT)');
$pdo->exec("INSERT INTO utilisateurs (email, role) VALUES
    ('lea@exemple.fr', 'membre'), ('admin@exemple.fr', 'admin'), ('tom@exemple.fr', 'membre')");

// DANGER : ne faites jamais cela
$saisie = "x' OR '1'='1";
$sql = "SELECT email, role FROM utilisateurs WHERE email = '$saisie'";
echo $sql, "\n";
foreach ($pdo->query($sql) as $ligne) {
    echo "{$ligne['email']} ({$ligne['role']})\n";
}
```

```text
SELECT email, role FROM utilisateurs WHERE email = 'x' OR '1'='1'
lea@exemple.fr (membre)
admin@exemple.fr (admin)
tom@exemple.fr (membre)
```

La saisie contient une apostrophe qui **ferme** la chaîne SQL, puis ajoute une condition toujours vraie : la requête renvoie **tous** les comptes. Avec d'autres saisies, un attaquant pourrait lire des tables entières, contourner une connexion ou modifier des données. C'est l'**injection SQL**, l'une des failles les plus graves et les plus connues du web.

## La solution : les requêtes préparées

Une **requête préparée** sépare complètement le **code SQL** des **données** :

1. `prepare()` envoie la requête avec des **marqueurs** (*placeholders*) à la place des valeurs ;
2. `execute()` envoie les valeurs séparément ; elles sont toujours traitées comme des données, jamais comme du SQL.

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec('CREATE TABLE utilisateurs (id INTEGER PRIMARY KEY, email TEXT, role TEXT)');
$pdo->exec("INSERT INTO utilisateurs (email, role) VALUES
    ('lea@exemple.fr', 'membre'), ('admin@exemple.fr', 'admin'), ('tom@exemple.fr', 'membre')");

$requete = $pdo->prepare('SELECT email, role FROM utilisateurs WHERE email = :email');

foreach (["x' OR '1'='1", 'tom@exemple.fr'] as $saisie) {
    $requete->execute(['email' => $saisie]);
    $resultats = $requete->fetchAll();
    echo count($resultats), " résultat(s) pour « $saisie »\n";
}
```

```text
0 résultat(s) pour « x' OR '1'='1 »
1 résultat(s) pour « tom@exemple.fr »
```

La saisie malveillante est cherchée **telle quelle** comme adresse email : aucun compte ne correspond. Une même requête préparée peut être exécutée plusieurs fois avec des valeurs différentes.

Deux styles de marqueurs :

| Style | Requête | Exécution |
|---|---|---|
| Nommés | `WHERE email = :email AND role = :role` | `execute(['email' => $e, 'role' => $r])` |
| Positionnels | `WHERE email = ? AND role = ?` | `execute([$e, $r])` (dans l'ordre) |

> Règle absolue : **toute valeur** venant de l'extérieur (formulaire, URL, cookie, fichier, API… et même de votre propre base) passe par un marqueur. Ne cherchez pas à « nettoyer » la saisie à la main : les requêtes préparées règlent le problème à la racine.

## Insérer, modifier, supprimer

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec('CREATE TABLE taches (id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT NOT NULL, faite INTEGER NOT NULL DEFAULT 0)');

// INSERT
$ajout = $pdo->prepare('INSERT INTO taches (titre) VALUES (:titre)');
foreach (['Réviser PDO', 'Écrire le livre d\'or', 'Relire la sécurité'] as $titre) {
    $ajout->execute(['titre' => $titre]);
}
echo 'Dernier identifiant : ', $pdo->lastInsertId(), "\n";

// UPDATE
$maj = $pdo->prepare('UPDATE taches SET faite = 1 WHERE id = :id');
$maj->execute(['id' => 1]);
echo 'Lignes modifiées : ', $maj->rowCount(), "\n";

// DELETE
$suppr = $pdo->prepare('DELETE FROM taches WHERE id = :id');
$suppr->execute(['id' => 99]);
echo 'Lignes supprimées : ', $suppr->rowCount(), "\n";

foreach ($pdo->query('SELECT id, titre, faite FROM taches') as $t) {
    echo $t['id'], '. [', $t['faite'] ? 'x' : ' ', '] ', $t['titre'], "\n";
}
```

```text
Dernier identifiant : 3
Lignes modifiées : 1
Lignes supprimées : 0
1. [x] Réviser PDO
2. [ ] Écrire le livre d'or
3. [ ] Relire la sécurité
```

- `lastInsertId()` renvoie l'identifiant généré par le dernier `INSERT` (sous forme de chaîne).
- `rowCount()` indique combien de lignes un `UPDATE` ou un `DELETE` a touchées : 0 ici, car la tâche 99 n'existe pas. Pratique pour afficher « élément introuvable ».

## Les cas particuliers

**`LIMIT` et `OFFSET`.** Avec `execute([...])`, toutes les valeurs sont envoyées comme des chaînes ; certaines bases (MySQL avec l'émulation des requêtes préparées) refusent alors `LIMIT '10'`. Utilisez `bindValue()` avec le type entier :

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec('CREATE TABLE articles (id INTEGER PRIMARY KEY, titre TEXT)');
for ($i = 1; $i <= 7; $i++) {
    $pdo->exec("INSERT INTO articles (titre) VALUES ('Article $i')");
}

$parPage = 3;
$page = 2;
$requete = $pdo->prepare('SELECT titre FROM articles ORDER BY id LIMIT :limite OFFSET :decalage');
$requete->bindValue('limite', $parPage, PDO::PARAM_INT);
$requete->bindValue('decalage', ($page - 1) * $parPage, PDO::PARAM_INT);
$requete->execute();
echo implode(', ', $requete->fetchAll(PDO::FETCH_COLUMN)), "\n";
```

```text
Article 4, Article 5, Article 6
```

**Une liste de valeurs (`IN`).** Il faut un marqueur par valeur :

```php
<?php
$ids = [2, 5, 7];
$marqueurs = implode(', ', array_fill(0, count($ids), '?'));
echo "SELECT * FROM articles WHERE id IN ($marqueurs)\n";
// puis : $pdo->prepare(...)->execute($ids);
```

```text
SELECT * FROM articles WHERE id IN (?, ?, ?)
```

**Les noms de colonnes ou de tables** (par exemple pour un tri choisi par l'utilisateur) **ne peuvent pas** être des marqueurs. On utilise alors une **liste blanche** :

```php
<?php
$triDemande = $_GET['tri'] ?? 'date';
$colonne = match ($triDemande) {
    'prix' => 'prix',
    'nom' => 'nom',
    default => 'cree_le',
};
$sql = "SELECT nom, prix FROM produits ORDER BY $colonne";
echo $sql, "\n";
```

```text
SELECT nom, prix FROM produits ORDER BY cree_le
```

Seules des valeurs écrites **par vous** dans le code peuvent ainsi finir dans la requête.

## Les transactions

Certaines opérations doivent réussir **entièrement ou pas du tout** : un virement retire de l'argent d'un compte **et** l'ajoute à un autre. Une **transaction** regroupe plusieurs requêtes ; en cas d'erreur, `rollBack()` annule tout ce qui a été fait depuis `beginTransaction()` :

```php
<?php
declare(strict_types=1);

$pdo = new PDO('sqlite::memory:', options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec('CREATE TABLE comptes (id INTEGER PRIMARY KEY, titulaire TEXT, solde REAL)');
$pdo->exec("INSERT INTO comptes (titulaire, solde) VALUES ('Amina', 100), ('Hugo', 50)");

function virer(PDO $pdo, int $de, int $vers, float $montant): void
{
    $pdo->beginTransaction();
    try {
        $debit = $pdo->prepare('UPDATE comptes SET solde = solde - :m WHERE id = :id AND solde >= :m');
        $debit->execute(['m' => $montant, 'id' => $de]);
        if ($debit->rowCount() !== 1) {
            throw new RuntimeException('Solde insuffisant.');
        }
        $credit = $pdo->prepare('UPDATE comptes SET solde = solde + :m WHERE id = :id');
        $credit->execute(['m' => $montant, 'id' => $vers]);
        $pdo->commit();
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}

virer($pdo, 1, 2, 30);
try {
    virer($pdo, 2, 1, 500);
} catch (RuntimeException $e) {
    echo 'Virement refusé : ', $e->getMessage(), "\n";
}
print_r($pdo->query('SELECT titulaire, solde FROM comptes')->fetchAll(PDO::FETCH_KEY_PAIR));
```

```text
Virement refusé : Solde insuffisant.
Array
(
    [Amina] => 70
    [Hugo] => 80
)
```

- `commit()` valide définitivement toutes les requêtes de la transaction.
- Dans le `catch`, `rollBack()` annule, puis `throw $e;` relance l'exception pour que l'appelant soit prévenu.
- Avec MySQL, les transactions nécessitent le moteur de stockage InnoDB (le moteur par défaut des versions actuelles).

## À retenir

- Concaténer une saisie dans du SQL ouvre la porte à l'injection SQL.
- `prepare()` avec des marqueurs (`:nom` ou `?`), puis `execute([...])` : les valeurs ne sont jamais interprétées comme du SQL.
- `lastInsertId()` après un `INSERT`, `rowCount()` après un `UPDATE` ou un `DELETE`.
- `bindValue(..., PDO::PARAM_INT)` pour `LIMIT` ; un marqueur par valeur pour `IN` ; liste blanche pour les noms de colonnes.
- `beginTransaction()`, `commit()`, `rollBack()` pour les opérations indissociables.

## Exercices

### Exercice 1 — Trouver un produit

Écrivez une fonction `produitParId(PDO $pdo, int $id): ?array` qui renvoie le produit ou `null` s'il n'existe pas. Testez avec l'identifiant 2 puis 42.

```solution-php
<?php
declare(strict_types=1);

function produitParId(PDO $pdo, int $id): ?array
{
    $requete = $pdo->prepare('SELECT id, nom, prix FROM produits WHERE id = :id');
    $requete->execute(['id' => $id]);
    $produit = $requete->fetch();
    return $produit === false ? null : $produit;
}

$pdo = new PDO('sqlite::memory:', options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec('CREATE TABLE produits (id INTEGER PRIMARY KEY, nom TEXT, prix REAL)');
$pdo->exec("INSERT INTO produits (nom, prix) VALUES ('Clavier', 49.9), ('Souris', 19.5)");

$p = produitParId($pdo, 2);
echo $p['nom'] ?? 'introuvable', "\n";
var_dump(produitParId($pdo, 42));
```

```text
Souris
NULL
```

`fetch()` renvoie `false` quand il n'y a aucune ligne : la fonction le transforme en `null`, plus explicite avec le type de retour `?array`.

### Exercice 2 — Corriger une requête dangereuse

Réécrivez ce code de façon sûre : `$pdo->query("DELETE FROM commentaires WHERE id = " . $_POST['id']);`

```solution-php
<?php
$id = filter_var($_POST['id'] ?? '', FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
if ($id === false) {
    http_response_code(400);
    exit('Identifiant invalide.');
}
$requete = $pdo->prepare('DELETE FROM commentaires WHERE id = :id');
$requete->execute(['id' => $id]);
```

On valide d'abord que l'identifiant est un entier positif, puis on l'envoie par un marqueur. Dans une vraie page, on vérifierait aussi le jeton CSRF et le droit de l'utilisateur à supprimer **ce** commentaire.

### Exercice 3 — Inscription

Écrivez une fonction `inscrire(PDO $pdo, string $email, string $motDePasse): int` qui enregistre l'utilisateur avec une empreinte du mot de passe et renvoie son identifiant. Vérifiez ensuite le mot de passe à partir de la base.

```solution-php
<?php
declare(strict_types=1);

function inscrire(PDO $pdo, string $email, string $motDePasse): int
{
    $requete = $pdo->prepare('INSERT INTO utilisateurs (email, hash) VALUES (:email, :hash)');
    $requete->execute([
        'email' => mb_strtolower(trim($email)),
        'hash' => password_hash($motDePasse, PASSWORD_DEFAULT),
    ]);
    return (int) $pdo->lastInsertId();
}

$pdo = new PDO('sqlite::memory:', options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec('CREATE TABLE utilisateurs (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE NOT NULL, hash TEXT NOT NULL)');

$id = inscrire($pdo, ' Nina@Exemple.fr', 'Vent-du-Nord-12');
echo "Utilisateur n°$id créé\n";

$requete = $pdo->prepare('SELECT hash FROM utilisateurs WHERE email = :email');
$requete->execute(['email' => 'nina@exemple.fr']);
var_dump(password_verify('Vent-du-Nord-12', $requete->fetchColumn()));
```

```text
Utilisateur n°1 créé
bool(true)
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire un **livre d'or** : les visiteurs laissent un pseudo et un message, qui s'affichent du plus récent au plus ancien. Ce petit projet mobilise toute la formation :

| Notion | Module | Utilisation dans le projet |
|---|---|---|
| Fonctions typées, tableaux | 1–2 | organisation du code, validation |
| Formulaire, validation, XSS | 3 | saisie, messages d'erreur, affichage échappé |
| Sessions, CSRF, PRG | 3 | jeton anti-CSRF, message de confirmation, redirection |
| Exceptions | 4 | erreur de connexion à la base |
| PDO, requêtes préparées | 5 | enregistrement et lecture des messages |

Cahier des charges :

1. Le pseudo est obligatoire (2 à 30 caractères) ; le message aussi (au plus 500 caractères).
2. En cas d'erreur, le formulaire est réaffiché avec les messages et les valeurs saisies.
3. Après un envoi réussi, le visiteur est redirigé (motif PRG) et voit « Merci, votre message a été publié. ».
4. Les 20 derniers messages s'affichent, avec la date, en respectant les retours à la ligne.
5. Aucune faille XSS, CSRF ni injection SQL.

## Étape 1 — La table

Dans MySQL (ou MariaDB), créez la table et un compte dédié qui n'a que les droits nécessaires :

```sql
CREATE TABLE messages (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    pseudo VARCHAR(30) NOT NULL,
    message VARCHAR(500) NOT NULL,
    cree_le DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE USER 'livre_or'@'localhost' IDENTIFIED BY 'remplacez-par-un-mot-de-passe-long';
GRANT SELECT, INSERT ON livre_or.messages TO 'livre_or'@'localhost';
```

Le compte `livre_or` peut lire et ajouter des messages, mais pas les modifier ni les supprimer : même en cas de faille, les dégâts resteraient limités. (Ici, la base s'appelle `livre_or`.) Choisissez un vrai mot de passe long et transmettez-le à PHP par une variable d'environnement.

## Étape 2 — La logique, testée en ligne de commande

Avant d'écrire la page, on écrit et on **teste** les fonctions. Le script ci-dessous utilise SQLite en mémoire : les fonctions PDO sont identiques, seule la création de table diffère. Il essaie volontairement une attaque XSS et une injection SQL :

```php
<?php
declare(strict_types=1);

function e(?string $texte): string
{
    return htmlspecialchars($texte ?? '', ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function validerMessage(array $saisie): array
{
    $erreurs = [];
    $longueur = mb_strlen($saisie['pseudo']);
    if ($longueur < 2 || $longueur > 30) {
        $erreurs['pseudo'] = 'Le pseudo doit contenir 2 à 30 caractères.';
    }
    if ($saisie['message'] === '') {
        $erreurs['message'] = 'Le message est obligatoire.';
    } elseif (mb_strlen($saisie['message']) > 500) {
        $erreurs['message'] = 'Le message ne doit pas dépasser 500 caractères.';
    }
    return $erreurs;
}

function enregistrerMessage(PDO $pdo, string $pseudo, string $message): void
{
    $requete = $pdo->prepare('INSERT INTO messages (pseudo, message) VALUES (:pseudo, :message)');
    $requete->execute(['pseudo' => $pseudo, 'message' => $message]);
}

function derniersMessages(PDO $pdo, int $limite): array
{
    $requete = $pdo->prepare('SELECT pseudo, message, cree_le FROM messages ORDER BY id DESC LIMIT :limite');
    $requete->bindValue('limite', $limite, PDO::PARAM_INT);
    $requete->execute();
    return $requete->fetchAll();
}

// --- Tests ---
$pdo = new PDO('sqlite::memory:', options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec("CREATE TABLE messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pseudo TEXT NOT NULL,
    message TEXT NOT NULL,
    cree_le TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
)");

$essais = [
    ['pseudo' => 'A', 'message' => ''],
    ['pseudo' => 'Léa', 'message' => "Super formation !\nMerci à toute l'équipe."],
    ['pseudo' => 'Pirate', 'message' => '<script>alert("XSS")</script>'],
    ['pseudo' => "Bob'); DROP TABLE messages; --", 'message' => 'Injection ?'],
];

foreach ($essais as $saisie) {
    $erreurs = validerMessage($saisie);
    if ($erreurs !== []) {
        echo 'Refusé : ', implode(' ', $erreurs), "\n";
        continue;
    }
    enregistrerMessage($pdo, $saisie['pseudo'], $saisie['message']);
}

echo "--- Affichage ---\n";
foreach (derniersMessages($pdo, 20) as $m) {
    echo '<p><strong>', e($m['pseudo']), '</strong> : ', nl2br(e($m['message'])), "</p>\n";
}
```

```text
Refusé : Le pseudo doit contenir 2 à 30 caractères. Le message est obligatoire.
--- Affichage ---
<p><strong>Bob&#039;); DROP TABLE messages; --</strong> : Injection ?</p>
<p><strong>Pirate</strong> : &lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;</p>
<p><strong>Léa</strong> : Super formation !<br />
Merci à toute l&#039;équipe.</p>
```

Les résultats confirment la sécurité :

- la tentative d'**injection SQL** a été enregistrée comme un simple pseudo : la table existe toujours, puisqu'on a pu la relire ;
- le **script** est affiché comme du texte, grâce à `e()` ;
- `nl2br()` transforme les retours à la ligne en `<br />`. Il s'applique **après** `e()` : dans l'autre ordre, les balises `<br />` seraient elles-mêmes échappées.

## Étape 3 — La page complète

Voici `livre-or.php`, qui réunit tout. Les fonctions de l'étape 2 sont reprises à l'identique (ici, dans le même fichier pour simplifier ; dans un projet plus grand, on les placerait dans un fichier inclus avec `require_once`).

```php
<?php
// livre-or.php
declare(strict_types=1);

// 1. Session sécurisée
ini_set('session.use_strict_mode', '1');
session_set_cookie_params([
    'lifetime' => 0,
    'path' => '/',
    'secure' => true,   // en HTTP local, certains navigateurs refusent ce cookie : passez à false pour vos tests uniquement
    'httponly' => true,
    'samesite' => 'Lax',
]);
session_start();

// 2. Fonctions
function e(?string $texte): string
{
    return htmlspecialchars($texte ?? '', ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function jetonCsrf(): string
{
    if (empty($_SESSION['csrf'])) {
        $_SESSION['csrf'] = bin2hex(random_bytes(32));
    }
    return $_SESSION['csrf'];
}

function csrfValide(mixed $jeton): bool
{
    return is_string($jeton) && isset($_SESSION['csrf']) && hash_equals($_SESSION['csrf'], $jeton);
}

function connexion(): PDO
{
    $dsn = sprintf('mysql:host=%s;dbname=%s;charset=utf8mb4',
        getenv('DB_HOST') ?: '127.0.0.1', getenv('DB_NAME') ?: 'livre_or');
    return new PDO($dsn, getenv('DB_USER') ?: 'livre_or', getenv('DB_PASSWORD') ?: '', [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES => false,
    ]);
}

function validerMessage(array $saisie): array
{
    $erreurs = [];
    $longueur = mb_strlen($saisie['pseudo']);
    if ($longueur < 2 || $longueur > 30) {
        $erreurs['pseudo'] = 'Le pseudo doit contenir 2 à 30 caractères.';
    }
    if ($saisie['message'] === '') {
        $erreurs['message'] = 'Le message est obligatoire.';
    } elseif (mb_strlen($saisie['message']) > 500) {
        $erreurs['message'] = 'Le message ne doit pas dépasser 500 caractères.';
    }
    return $erreurs;
}

function enregistrerMessage(PDO $pdo, string $pseudo, string $message): void
{
    $requete = $pdo->prepare('INSERT INTO messages (pseudo, message) VALUES (:pseudo, :message)');
    $requete->execute(['pseudo' => $pseudo, 'message' => $message]);
}

function derniersMessages(PDO $pdo, int $limite): array
{
    $requete = $pdo->prepare('SELECT pseudo, message, cree_le FROM messages ORDER BY id DESC LIMIT :limite');
    $requete->bindValue('limite', $limite, PDO::PARAM_INT);
    $requete->execute();
    return $requete->fetchAll();
}

// 3. Connexion à la base
try {
    $pdo = connexion();
} catch (PDOException $e) {
    error_log('Livre d\'or, connexion impossible : ' . $e->getMessage());
    http_response_code(503);
    exit('Le livre d\'or est momentanément indisponible.');
}

// 4. Traitement du formulaire
$saisie = ['pseudo' => '', 'message' => ''];
$erreurs = [];

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'POST') {
    if (!csrfValide($_POST['csrf'] ?? null)) {
        http_response_code(403);
        exit('Requête refusée : rechargez la page et réessayez.');
    }
    foreach ($saisie as $cle => $_) {
        $valeur = $_POST[$cle] ?? '';
        $saisie[$cle] = is_string($valeur) ? trim($valeur) : '';
    }
    $erreurs = validerMessage($saisie);
    if ($erreurs === []) {
        enregistrerMessage($pdo, $saisie['pseudo'], $saisie['message']);
        $_SESSION['flash'] = 'Merci, votre message a été publié.';
        header('Location: livre-or.php', true, 303);
        exit;
    }
}

// 5. Données pour l'affichage
$flash = $_SESSION['flash'] ?? '';
unset($_SESSION['flash']);
$messages = derniersMessages($pdo, 20);
?>
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Livre d'or</title>
</head>
<body>
  <h1>Livre d'or</h1>

  <?php if ($flash !== ''): ?>
    <p role="status"><?= e($flash) ?></p>
  <?php endif; ?>

  <form method="post" action="livre-or.php">
    <input type="hidden" name="csrf" value="<?= e(jetonCsrf()) ?>">

    <label for="pseudo">Pseudo</label>
    <input id="pseudo" name="pseudo" maxlength="30" required value="<?= e($saisie['pseudo']) ?>">
    <?php if (isset($erreurs['pseudo'])): ?><p class="erreur"><?= e($erreurs['pseudo']) ?></p><?php endif; ?>

    <label for="message">Message</label>
    <textarea id="message" name="message" maxlength="500" required><?= e($saisie['message']) ?></textarea>
    <?php if (isset($erreurs['message'])): ?><p class="erreur"><?= e($erreurs['message']) ?></p><?php endif; ?>

    <button type="submit">Publier</button>
  </form>

  <h2>Derniers messages</h2>
  <?php if ($messages === []): ?>
    <p>Soyez le premier à laisser un message !</p>
  <?php endif; ?>
  <?php foreach ($messages as $m): ?>
    <article>
      <h3><?= e($m['pseudo']) ?></h3>
      <p><small>Le <?= e((new DateTimeImmutable($m['cree_le']))->format('d/m/Y à H:i')) ?></small></p>
      <p><?= nl2br(e($m['message'])) ?></p>
    </article>
  <?php endforeach; ?>
</body>
</html>
```

## Relire le code : la liste de contrôle sécurité

Avant de mettre en ligne, relisez votre code avec cette liste :

| Risque | Protection dans le livre d'or |
|---|---|
| Injection SQL | uniquement des requêtes préparées ; `LIMIT` lié en entier |
| XSS | `e()` sur **chaque** valeur affichée, y compris les messages d'erreur et le jeton |
| CSRF | jeton aléatoire en session, vérifié avec `hash_equals` avant tout traitement |
| Envoi en double | redirection 303 après l'enregistrement (PRG) |
| Données inattendues | `is_string()`, `trim()`, longueurs vérifiées côté serveur (les `maxlength` ne sont qu'un confort) |
| Fuite d'informations | message neutre en cas d'erreur de base ; détail dans `error_log()` |
| Secrets | identifiants dans des variables d'environnement ; compte MySQL limité à `SELECT` et `INSERT` |
| Session | cookie `httponly`, `secure`, `samesite`, mode strict |

Pour tester en local : définissez les variables d'environnement `DB_USER` et `DB_PASSWORD` (et `DB_NAME` si besoin), lancez `php -S localhost:8000` dans le dossier du fichier et ouvrez `http://localhost:8000/livre-or.php`. Essayez ensuite vous-même les attaques de l'étape 2 dans le formulaire.

## Pour aller plus loin

Quelques améliorations, de la plus simple à la plus ambitieuse :

1. **Compteur de caractères** : afficher le nombre de caractères restants (en JavaScript, pour le confort, la limite restant vérifiée en PHP).
2. **Pagination** : `?page=2` lu avec `filter_var(..., FILTER_VALIDATE_INT)` et `OFFSET` lié en entier.
3. **Anti-spam** : refuser plus d'un message par minute et par session (stocker l'heure du dernier envoi dans `$_SESSION`).
4. **Modération** : une colonne `statut` (énumération `Statut` du module 4), des messages publiés seulement après validation, et une page d'administration protégée par connexion (`password_verify`, `session_regenerate_id`).
5. **Organisation** : une classe `MessageRepository` qui reçoit le `PDO` dans son constructeur et regroupe `enregistrer()` et `derniers()`, rangée dans `src/` avec l'autoloading de Composer.

### Exemple d'amélioration — l'anti-spam

```solution-php
<?php
declare(strict_types=1);

function peutPublier(array &$session, int $maintenant, int $delaiSecondes = 60): bool
{
    $dernier = $session['dernier_envoi'] ?? 0;
    if ($maintenant - $dernier < $delaiSecondes) {
        return false;
    }
    $session['dernier_envoi'] = $maintenant;
    return true;
}

$session = [];                       // dans la page : $_SESSION
$t = 1_000_000;                      // horodatage fixé pour le test ; dans la page : time()
var_dump(peutPublier($session, $t));
var_dump(peutPublier($session, $t + 20));
var_dump(peutPublier($session, $t + 75));
```

```text
bool(true)
bool(false)
bool(true)
```

Dans la page, on appelle `peutPublier($_SESSION, time())` après la validation, et on ajoute une erreur « Merci de patienter une minute entre deux messages. » si elle renvoie `false`. Passer l'heure en paramètre rend la fonction facile à tester. Cette protection reste simple : un robot peut ouvrir une nouvelle session à chaque envoi. Un vrai site combinerait plusieurs mesures (limitation par adresse IP, modération).

## À retenir

- Écrivez d'abord la logique dans des fonctions, testez-la (ici avec SQLite en mémoire), puis construisez la page.
- Validez à l'entrée, échappez à la sortie (`e()`, puis `nl2br()`), utilisez toujours des requêtes préparées.
- Un jeton CSRF protège chaque formulaire ; la redirection 303 évite les doubles envois.
- Les secrets restent hors du code ; le compte de base n'a que les droits nécessaires.
- Une liste de contrôle sécurité se relit avant chaque mise en ligne.

Félicitations : vous savez maintenant créer une application web PHP complète et sécurisée. Bonne continuation !
"""

QUIZ_M3 = [
    ("single", "Quel attribut d'un champ de formulaire détermine sa clé dans $_POST ?", None,
     ["id", "name", "value", "for"], [1],
     "C'est l'attribut name qui sert de clé : <input name=\"email\"> arrive dans $_POST['email']. Un champ sans name n'est pas envoyé."),
    ("single", "Quelle méthode choisir pour un formulaire de connexion ?", None,
     ["GET, pour pouvoir partager l'URL", "POST, car il ne faut pas exposer le mot de passe dans l'URL", "Peu importe", "GET, car c'est plus rapide"], [1],
     "Avec GET, le mot de passe apparaîtrait dans l'URL, l'historique et les journaux du serveur. On utilise POST (et HTTPS)."),
    ("single", "Que renvoie filter_var('lea@', FILTER_VALIDATE_EMAIL) ?", None,
     ["\"lea@\"", "true", "false", "null"], [2],
     "filter_var renvoie la valeur si elle est valide, sinon false : \"lea@\" n'est pas une adresse email valide."),
    ("single", "Que produit htmlspecialchars('<b>Tom & Léa</b>') ?", None,
     ["<b>Tom & Léa</b>", "&lt;b&gt;Tom &amp; Léa&lt;/b&gt;", "Tom & Léa", "Une chaîne vide"], [1],
     "Les caractères < > & sont convertis en entités : le navigateur affiche le texte au lieu d'interpréter la balise."),
    ("multiple", "Quelles affirmations sur la validation sont exactes ?", None,
     ["L'attribut HTML required suffit à garantir que le champ est rempli", "La validation en PHP est obligatoire, même si le navigateur valide aussi", "Un visiteur peut envoyer des champs supplémentaires ou des tableaux au lieu de chaînes", "On échappe les valeurs au moment de les afficher"], [1, 2, 3],
     "Les contrôles HTML se contournent facilement : seule la validation côté serveur protège. Les données reçues peuvent avoir n'importe quelle forme, et l'échappement se fait à l'affichage."),
    ("single", "Pourquoi rediriger avec header('Location: …', true, 303) après un envoi réussi ?", None,
     ["Pour accélérer le site", "Pour éviter qu'un rafraîchissement renvoie le formulaire (motif PRG)", "Pour chiffrer les données", "Pour vider la session"], [1],
     "Après la redirection, la page est chargée en GET : un rafraîchissement ne renvoie plus le POST, ce qui évite les doublons."),
    ("single", "Quelle fonction utiliser pour stocker un mot de passe ?", None,
     ["md5()", "sha1()", "password_hash()", "base64_encode()"], [2],
     "password_hash utilise un algorithme lent et un sel aléatoire. md5 et sha1 sont trop rapides, base64 n'est qu'un encodage réversible."),
    ("true_false", "Deux appels à password_hash() avec le même mot de passe donnent la même empreinte.", None,
     ["Vrai", "Faux"], [1],
     "Chaque appel utilise un sel aléatoire différent : les empreintes diffèrent. C'est pourquoi on vérifie avec password_verify() et non avec ===."),
    ("single", "Que faut-il appeler juste après une connexion réussie ?", None,
     ["session_destroy()", "session_regenerate_id(true)", "setcookie('connecte', '1')", "password_hash()"], [1],
     "Changer l'identifiant de session après la connexion empêche la fixation de session."),
    ("multiple", "Comment protéger un formulaire contre le CSRF ?", None,
     ["Un jeton aléatoire en session, inséré dans un champ caché", "Comparer le jeton reçu avec hash_equals()", "Passer le formulaire en GET", "Générer le jeton avec random_bytes()"], [0, 1, 3],
     "Le jeton doit être imprévisible (random_bytes), stocké en session et comparé en temps constant (hash_equals). Passer en GET aggraverait le problème."),
]

QUIZ_M4 = [
    ("single", "Quel mot-clé crée un objet à partir d'une classe ?", None,
     ["class", "new", "this", "static"], [1],
     "new NomDeClasse(...) crée une instance et appelle automatiquement le constructeur."),
    ("single", "Que permet la promotion des propriétés du constructeur ?", "class Point\n{\n    public function __construct(private int $x, private int $y) {}\n}",
     ["Rien : ce code est invalide", "Déclarer et initialiser les propriétés $x et $y en une seule ligne", "Rendre la classe abstraite", "Créer des constantes"], [1],
     "Depuis PHP 8, un paramètre du constructeur précédé d'une visibilité devient automatiquement une propriété initialisée."),
    ("single", "Une propriété private est accessible…", None,
     ["partout", "dans la classe et ses classes filles", "uniquement dans la classe qui la déclare", "uniquement dans les fonctions statiques"], [2],
     "private limite l'accès à la classe elle-même ; protected l'étend aux classes filles ; public l'ouvre partout."),
    ("single", "Qu'affiche ce code ?", "class Boite { public int $n = 1; }\n$a = new Boite();\n$b = $a;\n$b->n = 5;\necho $a->n;",
     ["1", "5", "6", "Une erreur"], [1],
     "$b = $a ne copie pas l'objet : les deux variables désignent le même objet. Pour une copie, il faut clone."),
    ("single", "Comment appeler la version de la classe mère d'une méthode redéfinie ?", None,
     ["self::methode()", "parent::methode()", "super.methode()", "$this->mere()"], [1],
     "parent:: désigne la classe mère ; on l'utilise par exemple dans le constructeur : parent::__construct(...)."),
    ("multiple", "Quelles affirmations sur les interfaces sont exactes ?", None,
     ["Une classe peut implémenter plusieurs interfaces", "Une interface contient le code de ses méthodes", "On peut typer un paramètre avec une interface", "On instancie une interface avec new"], [0, 2],
     "Une interface est un contrat sans code ni instance ; une classe peut en implémenter plusieurs, et typer avec l'interface permet d'accepter toute classe qui la respecte."),
    ("single", "Que se passe-t-il si l'on écrit new Forme() alors que Forme est abstraite ?", None,
     ["Un objet vide est créé", "Une erreur : une classe abstraite ne peut pas être instanciée", "PHP crée une classe fille automatiquement", "La méthode abstraite renvoie null"], [1],
     "Une classe abstraite sert uniquement de modèle : on instancie ses classes filles concrètes."),
    ("single", "Quel bloc s'exécute que l'exception soit levée ou non ?", None,
     ["catch", "finally", "else", "throw"], [1],
     "finally s'exécute dans tous les cas, ce qui permet de libérer une ressource ou d'afficher un message de fin."),
    ("single", "Que renvoie Statut::tryFrom('inconnu') si aucun cas n'a cette valeur ?", None,
     ["Une ValueError", "null", "false", "Le premier cas de l'énumération"], [1],
     "tryFrom renvoie null pour une valeur inconnue ; from, lui, lève une ValueError."),
    ("true_false", "Une propriété readonly peut être modifiée après son initialisation depuis une méthode de la classe.", None,
     ["Vrai", "Faux"], [1],
     "Une propriété readonly ne peut être initialisée qu'une seule fois ; toute modification ultérieure lève une erreur, même depuis la classe."),
]

QUIZ_M5 = [
    ("single", "Quel est l'intérêt principal de PDO ?", None,
     ["Il est réservé à MySQL", "Il offre la même interface pour plusieurs bases de données", "Il chiffre automatiquement les données", "Il remplace le langage SQL"], [1],
     "PDO s'utilise de la même façon avec MySQL, PostgreSQL, SQLite… ; seul le DSN change. On écrit toujours du SQL."),
    ("single", "Pourquoi ajouter charset=utf8mb4 au DSN MySQL ?", None,
     ["Pour accélérer les requêtes", "Pour gérer tout l'Unicode, y compris les emojis", "Pour chiffrer la connexion", "C'est obligatoire pour SQLite"], [1],
     "utf8mb4 est l'encodage UTF-8 complet dans MySQL ; l'ancien utf8 de MySQL ne gère pas tous les caractères."),
    ("multiple", "Où ranger le mot de passe de la base de données ?", None,
     ["Dans une variable d'environnement", "Directement dans index.php", "Dans un fichier de configuration hors du dossier public et exclu du dépôt Git", "Dans un commentaire HTML"], [0, 2],
     "Les secrets ne doivent jamais se trouver dans le code versionné ni dans une page : variables d'environnement ou fichier de configuration protégé."),
    ("single", "Que renvoie fetch() quand il n'y a plus de ligne ?", None,
     ["null", "false", "un tableau vide", "0"], [1],
     "fetch() renvoie false quand le résultat est épuisé (ou vide) ; on le transforme souvent en null dans une fonction typée ?array."),
    ("single", "Pourquoi ce code est-il dangereux ?", "$pdo->query(\"SELECT * FROM clients WHERE nom = '\" . $_GET['nom'] . \"'\");",
     ["Il est trop lent", "La saisie est concaténée dans le SQL : injection SQL possible", "query() n'existe pas", "Il manque un LIMIT"], [1],
     "Une saisie contenant une apostrophe peut modifier la requête (par exemple ' OR '1'='1). Il faut une requête préparée."),
    ("single", "Quelle écriture est correcte pour une requête préparée ?", None,
     ["$pdo->prepare(\"... WHERE id = $id\")->execute()", "$r = $pdo->prepare('... WHERE id = :id'); $r->execute(['id' => $id]);", "$pdo->query('... WHERE id = :id', $id)", "$pdo->exec('... WHERE id = ?', [$id])"], [1],
     "On prépare la requête avec un marqueur, puis on passe les valeurs à execute() : elles ne sont jamais interprétées comme du SQL."),
    ("single", "Comment savoir combien de lignes un UPDATE a modifiées ?", None,
     ["$pdo->lastInsertId()", "$requete->rowCount()", "count($requete)", "$requete->fetchColumn()"], [1],
     "rowCount() donne le nombre de lignes touchées par un UPDATE ou un DELETE ; lastInsertId() concerne les INSERT."),
    ("true_false", "On peut utiliser un marqueur (:colonne) pour le nom de colonne d'un ORDER BY.", None,
     ["Vrai", "Faux"], [1],
     "Les marqueurs ne remplacent que des valeurs. Pour un nom de colonne choisi par l'utilisateur, on utilise une liste blanche de noms écrits dans le code."),
    ("single", "Dans une transaction, que fait rollBack() ?", None,
     ["Valide les requêtes", "Annule toutes les requêtes depuis beginTransaction()", "Ferme la connexion", "Recommence la dernière requête"], [1],
     "rollBack() annule l'ensemble des modifications de la transaction ; commit() les valide définitivement."),
    ("multiple", "Dans le livre d'or, quelles mesures protègent contre le XSS ?", None,
     ["Les requêtes préparées", "La fonction e() (htmlspecialchars) sur chaque valeur affichée", "Appliquer nl2br() après e() et non avant", "Le jeton CSRF"], [1, 2],
     "Le XSS se combat à l'affichage : échapper chaque valeur, puis seulement ajouter les <br />. Les requêtes préparées protègent du SQL, le jeton du CSRF."),
]
