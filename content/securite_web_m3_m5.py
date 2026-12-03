"""Modules 3 à 5 de « Sécurité web » (importé par content/securite_web.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Authentification et sessions
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Le problème : une base de comptes qui fuit

Aucune application n'est à l'abri d'une fuite de sa base de données : sauvegarde mal protégée, injection SQL, accès d'un prestataire… La question à se poser est donc : **si la table des comptes est copiée demain, que pourra-t-on en faire ?** Comme beaucoup de personnes réutilisent le même mot de passe sur plusieurs sites, une fuite chez vous peut compromettre leurs comptes ailleurs.

Trois façons de stocker un mot de passe, de la pire à la bonne :

| Stockage | Ce qu'obtient celui qui copie la base |
|---|---|
| En clair | Tous les mots de passe, immédiatement |
| Hachage rapide (MD5, SHA-1, SHA-256) sans sel | Les mots de passe courants en quelques secondes, et les doublons visibles |
| Hachage **lent et salé** (Argon2id, scrypt, bcrypt, PBKDF2) | Un travail coûteux, mot de passe par mot de passe |

Une **fonction de hachage** transforme une donnée en une **empreinte** de taille fixe, sans moyen de revenir en arrière. On ne « déchiffre » donc jamais un mot de passe haché : à la connexion, on hache le mot de passe saisi et on compare les empreintes.

## Pourquoi SHA-256 seul ne suffit pas

```python
import hashlib

comptes = {"amina": "azerty", "lucas": "azerty", "sofia": "Tr3s-l0ng-et-unique"}
empreintes = {nom: hashlib.sha256(mdp.encode()).hexdigest() for nom, mdp in comptes.items()}

for nom, e in empreintes.items():
    print(nom, e[:16])
print("Amina et Lucas ont le même mot de passe :", empreintes["amina"] == empreintes["lucas"])
```

```text
amina f2d81a260dea8a10
lucas f2d81a260dea8a10
sofia d343d6e2b697e149
Amina et Lucas ont le même mot de passe : True
```

Deux défauts apparaissent :

1. **Pas de sel** : deux mots de passe identiques donnent la même empreinte. On repère les doublons, et une table précalculée des empreintes des mots de passe courants suffit à les retrouver.
2. **Trop rapide** : SHA-256 est conçu pour être rapide. Du matériel spécialisé (cartes graphiques) en calcule des milliards par seconde, ce qui rend l'essai systématique de listes de mots de passe très efficace.

## La solution : un hachage lent et salé

- Le **sel** (*salt*) est une valeur aléatoire, différente pour chaque compte, combinée au mot de passe avant le hachage et stockée à côté de l'empreinte. Il n'est pas secret ; il rend chaque empreinte unique et inutilise les tables précalculées.
- Une fonction de dérivation **volontairement coûteuse** (en calcul et, pour scrypt et Argon2id, en mémoire) rend chaque essai cher pour celui qui a volé la base, sans gêner la connexion légitime (quelques dizaines de millisecondes).

La bibliothèque standard de Python propose deux de ces fonctions dans `hashlib` : `scrypt` et `pbkdf2_hmac`. Argon2id, recommandé en premier choix par l'OWASP, nécessite une bibliothèque externe (par exemple `argon2-cffi`) ; le principe est identique.

```python
import hashlib
import hmac
import secrets

N, R, P, LONGUEUR = 2**14, 8, 1, 32

def hacher(mot_de_passe):
    sel = secrets.token_bytes(16)
    empreinte = hashlib.scrypt(mot_de_passe.encode("utf-8"), salt=sel,
                               n=N, r=R, p=P, dklen=LONGUEUR)
    return f"scrypt${N}${R}${P}${sel.hex()}${empreinte.hex()}"

def verifier(mot_de_passe, stocke):
    algo, n, r, p, sel_hex, empreinte_hex = stocke.split("$")
    if algo != "scrypt":
        return False
    calcul = hashlib.scrypt(mot_de_passe.encode("utf-8"), salt=bytes.fromhex(sel_hex),
                            n=int(n), r=int(r), p=int(p), dklen=len(empreinte_hex) // 2)
    return hmac.compare_digest(calcul.hex(), empreinte_hex)

stocke = hacher("cheval-agrafe-batterie")
print("Paramètres stockés :", stocke.split("$")[:4])
print("Longueur du sel et de l'empreinte :", [len(x) for x in stocke.split("$")[4:]])
print("Bon mot de passe     :", verifier("cheval-agrafe-batterie", stocke))
print("Mauvais mot de passe :", verifier("Cheval-agrafe-batterie", stocke))
print("Deux hachages de « azerty » identiques :", hacher("azerty") == hacher("azerty"))
```

```text
Paramètres stockés : ['scrypt', '16384', '8', '1']
Longueur du sel et de l'empreinte : [32, 64]
Bon mot de passe     : True
Mauvais mot de passe : False
Deux hachages de « azerty » identiques : False
```

Points importants :

- Le format stocké contient **l'algorithme et ses paramètres** : vous pourrez augmenter le coût plus tard sans casser les comptes existants.
- Le sel vient de `secrets`, générateur cryptographique.
- La comparaison finale utilise `hmac.compare_digest` (durée indépendante du contenu).
- Grâce au sel, deux comptes avec « azerty » ont des empreintes différentes.

> Les paramètres de l'exemple (`n=2**14`) sont choisis pour s'exécuter vite dans un exercice. En production, suivez les valeurs minimales publiées par l'OWASP (*Password Storage Cheat Sheet*), qui évoluent avec la puissance du matériel, et mesurez le temps de calcul sur vos serveurs.

## Variante avec PBKDF2

PBKDF2 répète une fonction HMAC un grand nombre de fois. Il est moins résistant que scrypt ou Argon2id face aux cartes graphiques (il ne consomme pas de mémoire), mais il est disponible partout et reconnu par de nombreuses normes.

```python
import hashlib
import hmac
import secrets

ITERATIONS = 600_000

def hacher_pbkdf2(mot_de_passe):
    sel = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode(), sel, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${sel.hex()}${dk.hex()}"

def verifier_pbkdf2(mot_de_passe, stocke):
    _, iterations, sel_hex, dk_hex = stocke.split("$")
    dk = hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode(), bytes.fromhex(sel_hex), int(iterations))
    return hmac.compare_digest(dk.hex(), dk_hex)

s = hacher_pbkdf2("Soleil-du-matin-2026")
print(s.split("$")[0], s.split("$")[1])
print(verifier_pbkdf2("Soleil-du-matin-2026", s), verifier_pbkdf2("soleil", s))
```

```text
pbkdf2_sha256 600000
True False
```

Le nombre d'itérations est lui aussi stocké. Les recommandations publiques pour PBKDF2-HMAC-SHA256 se comptent en **centaines de milliers** d'itérations ; vérifiez la valeur à jour au moment de votre projet.

## Mettre à niveau des empreintes anciennes

Si votre base contient des empreintes faibles (SHA-1, MD5, ou un coût trop bas), vous ne pouvez pas les convertir directement, puisque vous ne connaissez pas les mots de passe. La méthode courante : à chaque **connexion réussie**, vérifiez avec l'ancien algorithme, puis recalculez l'empreinte avec le nouveau et remplacez-la. Les comptes inactifs peuvent être forcés à réinitialiser leur mot de passe.

## Une politique de mots de passe raisonnable

Les recommandations actuelles (NIST aux États-Unis, ANSSI et CNIL en France) privilégient la **longueur** et le refus des mots de passe connus, plutôt que des règles de composition complexes :

- une longueur minimale suffisante (les valeurs exactes dépendent du référentiel et de la présence d'un second facteur : consultez la version en vigueur) ;
- accepter les phrases de passe longues, les espaces et tous les caractères ;
- refuser les mots de passe courants ou déjà apparus dans des fuites ;
- ne pas imposer de changement périodique sans raison (mais l'imposer en cas de compromission) ;
- autoriser les gestionnaires de mots de passe (ne pas bloquer le collage).

```python
COURANTS = {"azerty", "123456", "motdepasse", "password", "azertyuiop", "000000"}

def controler(mot_de_passe, email, longueur_min=12):
    problemes = []
    if len(mot_de_passe) < longueur_min:
        problemes.append(f"au moins {longueur_min} caractères")
    if mot_de_passe.lower() in COURANTS:
        problemes.append("mot de passe trop courant")
    if email.split("@")[0].lower() in mot_de_passe.lower():
        problemes.append("ne doit pas contenir votre identifiant")
    return problemes or ["accepté"]

for essai in ["azerty", "amina2026-secret", "le chat dort sur le clavier"]:
    print(f"{essai!r}: {controler(essai, 'amina@exemple.fr')}")
```

```text
'azerty': ['au moins 12 caractères', 'mot de passe trop courant']
'amina2026-secret': ['ne doit pas contenir votre identifiant']
'le chat dort sur le clavier': ['accepté']
```

En production, la liste des mots de passe interdits contient des milliers d'entrées ; certains services permettent aussi de vérifier si un mot de passe figure dans des fuites connues sans l'envoyer en clair.

## À retenir

- Un mot de passe ne se stocke jamais en clair ni avec un hachage rapide seul (MD5, SHA-1, SHA-256).
- On utilise une fonction **lente et salée** : Argon2id, scrypt, bcrypt ou PBKDF2 (`hashlib.scrypt`, `hashlib.pbkdf2_hmac` en Python).
- Le sel est aléatoire (`secrets`), unique par compte, stocké avec l'empreinte et les paramètres.
- La comparaison se fait avec `hmac.compare_digest`.
- Les paramètres de coût suivent les recommandations à jour et sont stockés pour pouvoir évoluer.
- Politique : longueur, refus des mots de passe connus, pas de règles de composition arbitraires.

## Exercices

### Exercice 1 — Repérer les défauts

Relevez les défauts de ce code d'inscription : `empreinte = hashlib.md5((mdp + "SMK2026").encode()).hexdigest()`.

```solution-text
- MD5 est un hachage rapide, inadapté aux mots de passe (et cassé pour d'autres usages).
- « SMK2026 » est un sel fixe, identique pour tous les comptes : deux mots de passe
  identiques donnent la même empreinte, et une seule table précalculée suffit.
- Aucun paramètre de coût ni identifiant d'algorithme n'est stocké : impossible
  de faire évoluer le stockage proprement.
Correction : hashlib.scrypt (ou Argon2id) avec un sel aléatoire de 16 octets par compte,
algorithme et paramètres stockés avec l'empreinte, comparaison par hmac.compare_digest.
```

### Exercice 2 — Mise à niveau à la connexion

Écrivez `connexion(compte, mdp)` qui accepte un compte dont l'empreinte est soit au nouveau format `scrypt$…`, soit à l'ancien format `sha256$<hex>` ; en cas de succès avec l'ancien format, l'empreinte est remplacée par une empreinte scrypt.

```solution-python
import hashlib
import hmac
import secrets

def hacher(mdp):
    sel = secrets.token_bytes(16)
    e = hashlib.scrypt(mdp.encode(), salt=sel, n=2**14, r=8, p=1, dklen=32)
    return f"scrypt$16384$8$1${sel.hex()}${e.hex()}"

def verifier_scrypt(mdp, stocke):
    _, n, r, p, sel, e = stocke.split("$")
    calc = hashlib.scrypt(mdp.encode(), salt=bytes.fromhex(sel), n=int(n), r=int(r), p=int(p), dklen=32)
    return hmac.compare_digest(calc.hex(), e)

def connexion(compte, mdp):
    stocke = compte["empreinte"]
    if stocke.startswith("scrypt$"):
        return verifier_scrypt(mdp, stocke)
    if stocke.startswith("sha256$"):
        ancien = hashlib.sha256(mdp.encode()).hexdigest()
        if hmac.compare_digest(ancien, stocke.split("$")[1]):
            compte["empreinte"] = hacher(mdp)     # mise à niveau
            return True
    return False

compte = {"empreinte": "sha256$" + hashlib.sha256(b"vieux-mot-de-passe").hexdigest()}
print(connexion(compte, "vieux-mot-de-passe"), compte["empreinte"].split("$")[0])   # True scrypt
print(connexion(compte, "vieux-mot-de-passe"))                                     # True
```

### Exercice 3 — Sel secret ?

Un collègue pense qu'il faut chiffrer la colonne des sels, « sinon c'est inutile ». Qu'en pensez-vous ?

```solution-text
Le sel n'a pas besoin d'être secret : son rôle est de rendre chaque empreinte unique
(pas de doublons visibles, pas de tables précalculées). Même connu, il oblige à attaquer
chaque compte séparément, avec le coût de la fonction lente. On peut ajouter un « poivre »
(pepper), une clé secrète stockée hors de la base, en défense en profondeur ; mais ce n'est
pas le rôle du sel.
```
"""

M3_L2 = r"""
## Qu'est-ce qu'une session ?

HTTP est un protocole **sans état** : chaque requête est indépendante. Pour qu'un utilisateur reste connecté d'une page à l'autre, le serveur lui remet après la connexion un **identifiant de session**, stocké dans un cookie. À chaque requête, le navigateur renvoie ce cookie et le serveur retrouve l'utilisateur correspondant.

Conséquence directe : **posséder l'identifiant de session, c'est être connecté**. Tout ce qui permet de le deviner, de le voler ou de l'imposer est une faille d'authentification.

Cinq exigences, que la suite de la leçon met en œuvre :

1. Un identifiant **long et aléatoire** (générateur cryptographique).
2. Un cookie protégé par ses **attributs** (`HttpOnly`, `Secure`, `SameSite`).
3. Un **nouvel identifiant** à chaque changement de niveau de privilège (connexion).
4. Une **expiration** après inactivité et une durée maximale.
5. Une **déconnexion** qui détruit vraiment la session côté serveur.

## Un identifiant imprévisible

Un identifiant séquentiel (`session=1042`) ou dérivé de données connues (email, date) se devine. Utilisez `secrets.token_urlsafe(32)` : 32 octets aléatoires (256 bits), encodés en une chaîne utilisable dans un cookie.

```python
import secrets

sid = secrets.token_urlsafe(32)
print(len(sid), sid.isascii())
print(secrets.token_urlsafe(32) != sid)
```

```text
43 True
True
```

## Un magasin de sessions avec expiration

Voici un magasin de sessions minimal, conservé côté serveur. Pour pouvoir tester l'expiration sans attendre, l'heure est fournie par une fonction `horloge` que l'on peut simuler.

```python
import secrets

class MagasinSessions:
    def __init__(self, horloge, inactivite_max=30 * 60, duree_max=8 * 3600):
        self.horloge = horloge
        self.inactivite_max = inactivite_max
        self.duree_max = duree_max
        self.sessions = {}

    def creer(self, utilisateur=None):
        sid = secrets.token_urlsafe(32)
        t = self.horloge()
        self.sessions[sid] = {"utilisateur": utilisateur, "creee": t, "vue": t}
        return sid

    def lire(self, sid):
        s = self.sessions.get(sid)
        if s is None:
            return None
        t = self.horloge()
        if t - s["vue"] > self.inactivite_max or t - s["creee"] > self.duree_max:
            del self.sessions[sid]
            return None
        s["vue"] = t
        return s

    def detruire(self, sid):
        self.sessions.pop(sid, None)

temps = [0]
magasin = MagasinSessions(horloge=lambda: temps[0])
sid = magasin.creer("amina")

temps[0] = 20 * 60
print("Après 20 min :", magasin.lire(sid)["utilisateur"])
temps[0] = 45 * 60
print("15 min plus tard :", magasin.lire(sid)["utilisateur"])
temps[0] = 90 * 60
print("45 min d'inactivité :", magasin.lire(sid))

sid2 = magasin.creer("lucas")
magasin.detruire(sid2)                      # déconnexion
print("Après déconnexion :", magasin.lire(sid2))
```

```text
Après 20 min : amina
15 min plus tard : amina
45 min d'inactivité : None
Après déconnexion : None
```

> Une « déconnexion » qui se contente d'effacer le cookie dans le navigateur ne suffit pas : quiconque a copié l'identifiant peut encore l'utiliser. La session doit être **supprimée côté serveur**.

## La fixation de session

Dans une **fixation de session**, un tiers obtient d'abord un identifiant de session valide mais anonyme, puis parvient à le faire utiliser par la victime (par exemple via une faille qui permet d'écrire un cookie). Si le serveur **conserve le même identifiant** au moment de la connexion, cet identifiant connu du tiers devient une session authentifiée.

```python
import secrets

SESSIONS = {}

def nouvelle_session():
    sid = secrets.token_urlsafe(32)
    SESSIONS[sid] = {"utilisateur": None}
    return sid

def connexion_vulnerable(sid, utilisateur):
    SESSIONS[sid]["utilisateur"] = utilisateur      # même identifiant
    return sid

def connexion_corrigee(sid, utilisateur):
    SESSIONS.pop(sid, None)                         # l'ancien identifiant meurt
    nouveau = secrets.token_urlsafe(32)
    SESSIONS[nouveau] = {"utilisateur": utilisateur}
    return nouveau

for connexion in (connexion_vulnerable, connexion_corrigee):
    sid_impose = nouvelle_session()                 # identifiant connu du tiers
    sid_victime = connexion(sid_impose, "amina")
    session_du_tiers = SESSIONS.get(sid_impose)
    print(f"{connexion.__name__}: le tiers voit",
          session_du_tiers["utilisateur"] if session_du_tiers else "aucune session")
```

```text
connexion_vulnerable: le tiers voit amina
connexion_corrigee: le tiers voit aucune session
```

Règle : **régénérez l'identifiant** à la connexion, à l'élévation de privilèges (passage en mode administrateur) et à la déconnexion. Les cadriciels proposent une fonction pour cela (`session.regenerate()` avec express-session en Node.js, `request.session.cycle_key()` avec Django, qui le fait déjà lors du `login`).

## Les attributs du cookie de session

```python
def cookie_session(sid, duree=1800):
    return (f"__Host-session={sid}; Path=/; HttpOnly; Secure; "
            f"SameSite=Lax; Max-Age={duree}")

print("Set-Cookie:", cookie_session("IDENTIFIANT"))
```

```text
Set-Cookie: __Host-session=IDENTIFIANT; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=1800
```

| Attribut | Rôle |
|---|---|
| `HttpOnly` | Le JavaScript de la page ne peut pas lire le cookie (`document.cookie`) : un XSS ne peut pas le copier directement |
| `Secure` | Cookie envoyé uniquement en HTTPS |
| `SameSite=Lax` | Pas d'envoi lors des requêtes intersites en `POST` (protection CSRF, module 2) |
| `Max-Age` / `Expires` | Durée de vie côté navigateur (l'expiration côté serveur reste la référence) |
| `Path=/` | Cookie valable sur tout le site |
| Préfixe `__Host-` | Le navigateur exige `Secure`, `Path=/` et l'absence de `Domain` : le cookie ne peut pas être posé par un sous-domaine |

N'ajoutez pas d'attribut `Domain` sans raison : il étend le cookie à tous les sous-domaines.

## Et les jetons JWT ?

Un **JWT** (*JSON Web Token*) est un jeton **signé** qui contient lui-même les informations (identifiant, rôle, expiration). Il est souvent utilisé par les API. Trois points d'attention :

1. **Signé ne veut pas dire chiffré** : le contenu est simplement encodé en Base64URL et lisible par quiconque possède le jeton.
2. Le serveur doit **vérifier la signature** avec un algorithme fixé à l'avance (liste d'autorisation), jamais celui annoncé par le jeton lui-même, et vérifier l'expiration (`exp`).
3. Un JWT est difficile à **révoquer** avant son expiration : gardez une durée de vie courte.

```python
import base64
import json

def b64url(obj):
    brut = json.dumps(obj, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(brut).rstrip(b"=").decode()

jeton = b64url({"alg": "HS256", "typ": "JWT"}) + "." + \
        b64url({"sub": "amina", "role": "etudiant", "exp": 1798761600}) + ".SIGNATURE"

charge = jeton.split(".")[1]
charge += "=" * (-len(charge) % 4)
print(json.loads(base64.urlsafe_b64decode(charge)))
```

```text
{'sub': 'amina', 'role': 'etudiant', 'exp': 1798761600}
```

Sans aucune clé, on lit le contenu du jeton : n'y mettez jamais de donnée confidentielle. Pour une application web classique, une session côté serveur avec un cookie `HttpOnly` reste souvent le choix le plus simple et le plus sûr.

## À retenir

- Détenir l'identifiant de session équivaut à être connecté : il doit être long et aléatoire (`secrets`).
- Cookie de session : `HttpOnly`, `Secure`, `SameSite`, idéalement préfixe `__Host-`.
- Nouvel identifiant à chaque connexion ou élévation de privilèges (contre la fixation de session).
- Expiration après inactivité et durée maximale, vérifiées côté serveur.
- La déconnexion détruit la session côté serveur.
- Un JWT est signé, pas chiffré ; sa signature, son algorithme et son expiration sont vérifiés.

## Exercices

### Exercice 1 — Relecture d'un cookie

Que reprochez-vous à cet en-tête ? `Set-Cookie: user_id=42; Path=/; Domain=exemple.fr`

```solution-text
- La valeur est un identifiant d'utilisateur prévisible, pas un identifiant de session
  aléatoire : il suffit de remplacer 42 par 43 pour devenir quelqu'un d'autre.
- HttpOnly absent : un XSS peut lire le cookie.
- Secure absent : le cookie peut circuler en HTTP non chiffré.
- SameSite non déclaré : la protection contre le CSRF dépend du navigateur.
- Domain=exemple.fr étend le cookie à tous les sous-domaines.
Correction : __Host-session=<secrets.token_urlsafe(32)>; Path=/; HttpOnly; Secure; SameSite=Lax
```

### Exercice 2 — Déconnecter partout

Ajoutez au `MagasinSessions` une méthode `detruire_utilisateur(utilisateur)` qui supprime toutes les sessions d'un utilisateur (utile après un changement de mot de passe), et testez-la.

```solution-python
import secrets

class MagasinSessions:
    def __init__(self):
        self.sessions = {}

    def creer(self, utilisateur):
        sid = secrets.token_urlsafe(32)
        self.sessions[sid] = {"utilisateur": utilisateur}
        return sid

    def detruire_utilisateur(self, utilisateur):
        a_supprimer = [sid for sid, s in self.sessions.items() if s["utilisateur"] == utilisateur]
        for sid in a_supprimer:
            del self.sessions[sid]
        return len(a_supprimer)

m = MagasinSessions()
m.creer("amina"); m.creer("amina"); m.creer("lucas")
print(m.detruire_utilisateur("amina"), len(m.sessions))   # 2 1
```

### Exercice 3 — Où stocker le jeton ?

Une application monopage stocke son jeton d'API dans `localStorage`. Quel est le risque principal, et quelle alternative existe ?

```solution-text
Le JavaScript de la page peut lire localStorage : en cas de XSS, le script injecté copie
le jeton et peut l'utiliser ailleurs, sans limite de durée autre que l'expiration du jeton.
Alternative courante : garder la session dans un cookie HttpOnly; Secure; SameSite
(illisible par le JavaScript), avec une protection CSRF. Dans tous les cas, la première
défense reste d'éliminer les XSS (encodage, CSP).
```
"""

M3_L3 = r"""
## Ce qui peut mal tourner autour de la connexion

Un bon stockage des mots de passe et des sessions bien gérées ne suffisent pas. La page de connexion elle-même est une cible :

| Menace | Description | Défense de cette leçon |
|---|---|---|
| Essais en masse | Tester automatiquement de nombreux mots de passe | Limitation des essais |
| Réutilisation de mots de passe | Tester des couples email / mot de passe issus de fuites d'autres sites | Limitation, double authentification |
| Énumération de comptes | Déduire quels emails sont inscrits à partir des messages d'erreur | Messages et durées identiques |
| Hameçonnage (*phishing*) | Obtenir le mot de passe par une fausse page | Double authentification, clés d'accès |
| Réinitialisation faible | Détourner le lien « mot de passe oublié » | Jeton aléatoire, à usage unique, expirant |

## Des messages qui ne révèlent rien

La version vulnérable répond différemment selon que l'email existe ou non : un tiers peut ainsi dresser la liste des comptes inscrits.

```python
COMPTES = {"amina@exemple.fr": "mot-de-passe-de-test"}   # simplifié : voir la leçon 1

def connexion_vulnerable(email, mdp):
    if email not in COMPTES:
        return "Aucun compte avec cet email"
    if COMPTES[email] != mdp:
        return "Mot de passe incorrect"
    return "Bienvenue"

def connexion_corrigee(email, mdp):
    if email in COMPTES and COMPTES[email] == mdp:
        return "Bienvenue"
    return "Email ou mot de passe incorrect"

for email in ["amina@exemple.fr", "inconnu@exemple.fr"]:
    print(f"{email:20} | {connexion_vulnerable(email, 'x'):28} | {connexion_corrigee(email, 'x')}")
```

```text
amina@exemple.fr     | Mot de passe incorrect       | Email ou mot de passe incorrect
inconnu@exemple.fr   | Aucun compte avec cet email  | Email ou mot de passe incorrect
```

Deux compléments :

- **La durée aussi doit être identique.** Si l'email inconnu répond instantanément alors qu'un email connu déclenche un hachage scrypt, la différence de temps révèle l'existence du compte. Quand le compte n'existe pas, vérifiez quand même le mot de passe contre une empreinte factice calculée une fois au démarrage.
- **Les autres pages comptent.** L'inscription (« cet email est déjà utilisé ») et « mot de passe oublié » peuvent aussi révéler les comptes. Pour l'oubli de mot de passe, répondez toujours « Si un compte existe, un email vient d'être envoyé ».

## Limiter les essais

Sans limite, un programme peut tester des milliers de mots de passe par minute. La défense consiste à **compter les échecs** sur une fenêtre de temps, par compte et par adresse IP, et à imposer une attente au-delà d'un seuil.

```python
class LimiteurEssais:
    def __init__(self, horloge, max_echecs=5, fenetre=15 * 60):
        self.horloge, self.max_echecs, self.fenetre = horloge, max_echecs, fenetre
        self.echecs = {}

    def _recents(self, cle):
        t = self.horloge()
        self.echecs[cle] = [x for x in self.echecs.get(cle, []) if t - x < self.fenetre]
        return self.echecs[cle]

    def autorise(self, cle):
        return len(self._recents(cle)) < self.max_echecs

    def echec(self, cle):
        self._recents(cle).append(self.horloge())

    def succes(self, cle):
        self.echecs.pop(cle, None)

temps = [0]
limiteur = LimiteurEssais(horloge=lambda: temps[0])
cle = "amina@exemple.fr"

for essai in range(1, 8):
    if not limiteur.autorise(cle):
        print(f"essai {essai} : bloqué, réessayez plus tard")
        continue
    limiteur.echec(cle)                       # mauvais mot de passe
    print(f"essai {essai} : refusé")
    temps[0] += 10

temps[0] += 15 * 60
print("après 15 minutes :", "autorisé" if limiteur.autorise(cle) else "bloqué")
```

```text
essai 1 : refusé
essai 2 : refusé
essai 3 : refusé
essai 4 : refusé
essai 5 : refusé
essai 6 : bloqué, réessayez plus tard
essai 7 : bloqué, réessayez plus tard
après 15 minutes : autorisé
```

> Un blocage **définitif** du compte après quelques échecs permettrait à n'importe qui de bloquer le compte d'un autre (déni de service). Préférez un blocage **temporaire**, éventuellement progressif, et la possibilité de se connecter avec un second facteur.

En production, ces compteurs sont partagés entre les serveurs (base de données, cache) et complétés par des limites globales par adresse IP, configurables aussi au niveau de l'hébergeur ou du pare-feu applicatif.

## La double authentification (MFA)

L'**authentification multifacteur** (MFA, ou double authentification) exige deux éléments de natures différentes : ce que l'on **sait** (mot de passe), ce que l'on **possède** (téléphone, clé de sécurité), ce que l'on **est** (biométrie). Un mot de passe volé ne suffit plus.

Le second facteur le plus répandu est le code à six chiffres d'une application d'authentification : le **TOTP** (*Time-based One-Time Password*, RFC 6238). Le serveur et l'application partagent une clé secrète ; chacun calcule un code à partir de cette clé et de l'heure, découpée en périodes de 30 secondes. Le calcul repose sur HMAC (HOTP, RFC 4226) et s'écrit en quelques lignes avec la bibliothèque standard. Les valeurs ci-dessous sont les **vecteurs de test** publiés dans ces RFC, qui permettent de vérifier une implémentation :

```python
import hashlib
import hmac
import struct

def hotp(cle, compteur, chiffres=6):
    mac = hmac.new(cle, struct.pack(">Q", compteur), hashlib.sha1).digest()
    decalage = mac[-1] & 0x0F
    valeur = int.from_bytes(mac[decalage:decalage + 4], "big") & 0x7FFFFFFF
    return str(valeur % 10**chiffres).zfill(chiffres)

def totp(cle, instant, periode=30, chiffres=6):
    return hotp(cle, int(instant // periode), chiffres)

CLE_TEST = b"12345678901234567890"           # clé de test des RFC
print("HOTP compteur 0 :", hotp(CLE_TEST, 0))
print("HOTP compteur 1 :", hotp(CLE_TEST, 1))
print("TOTP t=59, 8 chiffres :", totp(CLE_TEST, 59, chiffres=8))

def verifier_code(cle, code, instant, tolerance=1):
    # accepte la période courante et ses voisines (décalage d'horloge)
    return any(hmac.compare_digest(code, totp(cle, instant + d * 30))
               for d in range(-tolerance, tolerance + 1))

code = totp(CLE_TEST, 1_000_000)
print(verifier_code(CLE_TEST, code, 1_000_020), verifier_code(CLE_TEST, code, 1_000_200))
```

```text
HOTP compteur 0 : 755224
HOTP compteur 1 : 287082
TOTP t=59, 8 chiffres : 94287082
True False
```

En production, utilisez une bibliothèque éprouvée, chiffrez les clés TOTP en base, empêchez la réutilisation d'un code déjà accepté et fournissez des **codes de secours** à usage unique.

Les codes TOTP peuvent eux aussi être saisis sur une fausse page. Les **clés d'accès** (*passkeys*, standard WebAuthn) et les clés de sécurité matérielles résistent à l'hameçonnage, car le navigateur lie la signature au nom de domaine réel du site.

## Réinitialiser un mot de passe sans ouvrir de porte

Le lien « mot de passe oublié » donne accès au compte : il doit être aussi solide que le mot de passe lui-même.

```python
import hashlib
import hmac
import secrets

JETONS = {}   # empreinte du jeton -> informations

def demander_reinitialisation(email, maintenant):
    jeton = secrets.token_urlsafe(32)                       # envoyé par email
    empreinte = hashlib.sha256(jeton.encode()).hexdigest()  # seul stocké en base
    JETONS[empreinte] = {"email": email, "expire": maintenant + 30 * 60, "utilise": False}
    return jeton

def utiliser_jeton(jeton, maintenant):
    empreinte = hashlib.sha256(jeton.encode()).hexdigest()
    infos = JETONS.get(empreinte)
    if infos is None or infos["utilise"] or maintenant > infos["expire"]:
        return "lien invalide ou expiré"
    infos["utilise"] = True
    return f"nouveau mot de passe autorisé pour {infos['email']}"

jeton = demander_reinitialisation("amina@exemple.fr", maintenant=0)
print(utiliser_jeton(jeton, maintenant=60))
print(utiliser_jeton(jeton, maintenant=120))              # seconde utilisation
autre = demander_reinitialisation("lucas@exemple.fr", maintenant=0)
print(utiliser_jeton(autre, maintenant=31 * 60))          # trop tard
print(utiliser_jeton("jeton-invente", maintenant=10))
```

```text
nouveau mot de passe autorisé pour amina@exemple.fr
lien invalide ou expiré
lien invalide ou expiré
lien invalide ou expiré
```

Le jeton est aléatoire, **à usage unique**, **expire** rapidement et seule son **empreinte** est stockée : une fuite de la base ne donne pas de liens utilisables. Après la réinitialisation, détruisez les sessions existantes de l'utilisateur et prévenez-le par email.

## À retenir

- Messages et durées identiques, que le compte existe ou non (pas d'énumération).
- Limitez les échecs par compte et par adresse IP, avec un blocage temporaire plutôt que définitif.
- La double authentification neutralise les mots de passe volés ; les clés d'accès résistent en plus à l'hameçonnage.
- Le TOTP repose sur HMAC et l'heure ; vérifiez une implémentation avec les vecteurs de test des RFC.
- Les jetons de réinitialisation sont aléatoires, à usage unique, expirants, et stockés sous forme d'empreinte.

## Exercices

### Exercice 1 — Énumération par l'inscription

Le formulaire d'inscription répond « Cet email est déjà utilisé ». Proposez un comportement qui ne révèle pas l'existence du compte.

```solution-text
Répondre toujours la même chose : « Un email de confirmation vient de vous être envoyé ».
Si l'adresse est nouvelle, l'email contient le lien d'activation ; si elle est déjà
inscrite, l'email prévient le titulaire qu'une inscription a été tentée et propose la
connexion ou la réinitialisation du mot de passe. Seul le propriétaire de la boîte
apprend que le compte existe.
```

### Exercice 2 — Clé de limitation

Pourquoi limiter les essais uniquement par adresse IP est-il insuffisant, et uniquement par compte aussi ?

```solution-text
- Par IP seulement : un programme qui répartit ses essais sur de nombreuses adresses
  n'atteint jamais le seuil, et plusieurs utilisateurs légitimes derrière la même IP
  (entreprise, université) se bloquent mutuellement.
- Par compte seulement : un essai d'un même mot de passe courant sur des milliers de
  comptes différents (un essai par compte) passe inaperçu.
On combine donc les deux, avec en plus une surveillance du volume global d'échecs.
```

### Exercice 3 — Code déjà utilisé

Écrivez `accepter_code(cle, code, instant, deja_vus)` qui utilise `verifier_code` mais refuse un code déjà accepté (stocké dans l'ensemble `deja_vus`).

```solution-python
import hashlib
import hmac
import struct

def hotp(cle, compteur, chiffres=6):
    mac = hmac.new(cle, struct.pack(">Q", compteur), hashlib.sha1).digest()
    d = mac[-1] & 0x0F
    return str((int.from_bytes(mac[d:d + 4], "big") & 0x7FFFFFFF) % 10**chiffres).zfill(chiffres)

def totp(cle, instant):
    return hotp(cle, int(instant // 30))

def verifier_code(cle, code, instant):
    return any(hmac.compare_digest(code, totp(cle, instant + d * 30)) for d in (-1, 0, 1))

def accepter_code(cle, code, instant, deja_vus):
    if code in deja_vus or not verifier_code(cle, code, instant):
        return False
    deja_vus.add(code)
    return True

cle, vus = b"12345678901234567890", set()
code = totp(cle, 1_000_000)
print(accepter_code(cle, code, 1_000_000, vus), accepter_code(cle, code, 1_000_010, vus))   # True False
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Contrôle d'accès et protection des données
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Authentification n'est pas autorisation

- L'**authentification** répond à « **qui** êtes-vous ? » (connexion, session).
- L'**autorisation** (ou contrôle d'accès) répond à « avez-vous le **droit** de faire cela, sur **cet** objet ? ».

Le contrôle d'accès défaillant figure en tête du Top 10 OWASP 2021. Il est fréquent parce qu'il n'existe pas de protection automatique : chaque route, chaque requête doit vérifier les droits, et un seul oubli suffit. On distingue :

| Type d'escalade | Exemple |
|---|---|
| **Horizontale** | Un étudiant consulte la facture ou la copie d'un **autre étudiant** |
| **Verticale** | Un étudiant accède à une fonction réservée aux **formateurs** ou aux **administrateurs** |

## L'accès direct à un objet (IDOR)

La faille la plus courante s'appelle **IDOR** (*Insecure Direct Object Reference*) : l'application reçoit un identifiant (`/factures/2`) et renvoie l'objet sans vérifier qu'il appartient à l'utilisateur connecté.

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE factures (id INTEGER PRIMARY KEY, proprietaire_id INTEGER, montant INTEGER);
INSERT INTO factures (proprietaire_id, montant) VALUES (1, 49), (2, 99), (1, 39);
''')

def voir_facture_vulnerable(utilisateur, facture_id):
    return con.execute("SELECT id, proprietaire_id, montant FROM factures WHERE id = ?",
                       (facture_id,)).fetchone()

amina = {"id": 1, "role": "etudiant"}
print(voir_facture_vulnerable(amina, 1))
print(voir_facture_vulnerable(amina, 2))     # facture de l'utilisateur 2
```

```text
(1, 1, 49)
(2, 2, 99)
```

La requête est paramétrée (pas d'injection), et pourtant Amina lit la facture d'un autre utilisateur simplement en changeant le numéro dans l'URL.

## La correction : filtrer par propriétaire, côté serveur

La vérification se fait **dans la requête** elle-même, à partir de l'identité tirée de la **session** (jamais d'un paramètre envoyé par le client) :

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE factures (id INTEGER PRIMARY KEY, proprietaire_id INTEGER, montant INTEGER);
INSERT INTO factures (proprietaire_id, montant) VALUES (1, 49), (2, 99), (1, 39);
''')

class Introuvable(Exception):
    pass

def voir_facture(utilisateur, facture_id):
    if utilisateur["role"] == "admin":
        ligne = con.execute("SELECT id, proprietaire_id, montant FROM factures WHERE id = ?",
                            (facture_id,)).fetchone()
    else:
        ligne = con.execute(
            "SELECT id, proprietaire_id, montant FROM factures WHERE id = ? AND proprietaire_id = ?",
            (facture_id, utilisateur["id"])).fetchone()
    if ligne is None:
        raise Introuvable("404 facture introuvable")
    return ligne

amina = {"id": 1, "role": "etudiant"}
admin = {"id": 9, "role": "admin"}

print(voir_facture(amina, 1))
for f in (2, 42):
    try:
        voir_facture(amina, f)
    except Introuvable as e:
        print(f"facture {f} :", e)
print(voir_facture(admin, 2))
```

```text
(1, 1, 49)
facture 2 : 404 facture introuvable
facture 42 : 404 facture introuvable
(2, 2, 99)
```

La facture d'un autre et une facture inexistante donnent **la même réponse** (404) : on ne révèle même pas l'existence de l'objet. Certaines applications préfèrent répondre 403 (interdit) ; l'essentiel est que la donnée ne soit jamais renvoyée.

> Des identifiants difficiles à deviner (UUID) compliquent la découverte des objets, mais **ne remplacent pas** la vérification : un identifiant finit toujours par circuler (lien partagé, journal, capture d'écran).

## Les rôles et les permissions

Pour les fonctions réservées (escalade verticale), on associe à chaque **rôle** un ensemble de **permissions**, et chaque action déclare la permission qu'elle exige. Un **décorateur** Python permet de l'écrire une seule fois :

```python
from functools import wraps

PERMISSIONS = {
    "etudiant": {"cours:lire"},
    "formateur": {"cours:lire", "cours:modifier", "notes:lire"},
    "admin": {"cours:lire", "cours:modifier", "notes:lire", "comptes:gerer"},
}

class Interdit(Exception):
    pass

def exige(permission):
    def decorateur(fonction):
        @wraps(fonction)
        def enveloppe(utilisateur, *args, **kwargs):
            droits = PERMISSIONS.get(utilisateur.get("role"), set())   # rôle inconnu : aucun droit
            if permission not in droits:
                raise Interdit(f"403 {fonction.__name__} interdit au rôle {utilisateur.get('role')!r}")
            return fonction(utilisateur, *args, **kwargs)
        return enveloppe
    return decorateur

@exige("cours:modifier")
def modifier_cours(utilisateur, cours_id, titre):
    return f"cours {cours_id} renommé en {titre!r}"

@exige("comptes:gerer")
def supprimer_compte(utilisateur, compte_id):
    return f"compte {compte_id} supprimé"

essais = [({"role": "formateur"}, modifier_cours, (3, "Sécurité web")),
          ({"role": "etudiant"}, modifier_cours, (3, "Piraté")),
          ({"role": "formateur"}, supprimer_compte, (7,)),
          ({"role": "superadmin"}, supprimer_compte, (7,)),
          ({"role": "admin"}, supprimer_compte, (7,))]
for utilisateur, action, args in essais:
    try:
        print(action(utilisateur, *args))
    except Interdit as e:
        print(e)
```

```text
cours 3 renommé en 'Sécurité web'
403 modifier_cours interdit au rôle 'etudiant'
403 supprimer_compte interdit au rôle 'formateur'
403 supprimer_compte interdit au rôle 'superadmin'
compte 7 supprimé
```

Chaque ligne correspond à une règle : le formateur peut modifier un cours mais pas gérer les comptes, l'étudiant ne peut rien modifier, l'administrateur peut tout faire. La quatrième ligne illustre le **refus par défaut** : un rôle **inconnu** (`superadmin`, peut-être une faute de frappe dans la base) obtient un ensemble de permissions vide au lieu de tous les droits.

## Les règles d'or du contrôle d'accès

1. **Côté serveur, toujours.** Masquer un bouton dans l'interface n'est pas un contrôle d'accès : la requête peut être envoyée sans l'interface.
2. **Refus par défaut** : une route sans règle explicite est interdite, un rôle inconnu n'a aucun droit.
3. **Centraliser** la logique (décorateur, middleware, politique) plutôt que de la répéter dans chaque fonction.
4. **Identité tirée de la session**, jamais d'un paramètre `user_id` ou `role` envoyé par le client.
5. **Filtrer dans la requête** (clause `WHERE proprietaire_id = ?`) plutôt que charger puis vérifier : on évite les oublis dans les listes et les exports.
6. **Tester** : pour chaque route, un test vérifie qu'un utilisateur non autorisé reçoit 403 ou 404.

Certaines bases de données appliquent ces règles au plus près des données : la sécurité au niveau des lignes (*Row Level Security*) de PostgreSQL filtre automatiquement les lignes visibles selon l'utilisateur, ce qui protège même en cas d'oubli dans l'application.

## À retenir

- Authentification (qui ?) et autorisation (a-t-il le droit ?) sont deux contrôles distincts.
- L'IDOR survient quand un identifiant reçu suffit à obtenir un objet : filtrez par propriétaire dans la requête.
- L'identité vient de la session ; un identifiant difficile à deviner ne remplace pas la vérification.
- Rôles et permissions centralisés, avec refus par défaut pour tout rôle ou action non prévu.
- Masquer un élément d'interface n'est pas un contrôle d'accès ; chaque route est testée avec un utilisateur non autorisé.

## Exercices

### Exercice 1 — Un refus par défaut mal écrit

Un développeur remplace la ligne `droits = PERMISSIONS.get(utilisateur.get("role"), set())` par `droits = PERMISSIONS.get(utilisateur.get("role"), PERMISSIONS["admin"])`, « pour éviter de bloquer les nouveaux rôles ». Quelles sont les conséquences ?

```solution-text
Tout rôle absent de la table (faute de frappe, rôle ajouté en base mais oublié dans le
code, compte sans rôle) reçoit les droits d'administrateur : c'est un « accord par défaut »,
l'inverse du principe de refus par défaut. Une escalade verticale devient possible dès
qu'un rôle inattendu apparaît. La bonne pratique est un ensemble vide, et un test qui
vérifie qu'un rôle inconnu est refusé ; un nouveau rôle doit être ajouté explicitement.
```

### Exercice 2 — Liste des copies

Écrivez `mes_copies(con, utilisateur)` qui renvoie uniquement les copies (`id`, `note`) de l'utilisateur connecté, à partir d'une table `copies (id, etudiant_id, note)`.

```solution-python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE copies (id INTEGER PRIMARY KEY, etudiant_id INTEGER, note INTEGER);
INSERT INTO copies (etudiant_id, note) VALUES (1, 15), (2, 12), (1, 17);
''')

def mes_copies(con, utilisateur):
    return con.execute("SELECT id, note FROM copies WHERE etudiant_id = ? ORDER BY id",
                       (utilisateur["id"],)).fetchall()

print(mes_copies(con, {"id": 1}))   # [(1, 15), (3, 17)]
```

### Exercice 3 — Champ caché

Un formulaire de modification de profil contient `<input type="hidden" name="user_id" value="12">` et le serveur met à jour le profil dont l'identifiant est reçu. Quelle est la faille et la correction ?

```solution-text
Le client choisit quel profil est modifié : en remplaçant 12 par 13, on modifie le profil
d'un autre (IDOR, escalade horizontale). Correction : supprimer ce champ et utiliser
l'identifiant de l'utilisateur stocké dans la session côté serveur
(UPDATE profils SET … WHERE id = <id de la session>).
```
"""

M4_L2 = r"""
## Encoder, hacher, chiffrer, signer : ne pas confondre

La catégorie « défaillances cryptographiques » du Top 10 OWASP regroupe les données sensibles mal protégées : transmises sans chiffrement, stockées en clair, « protégées » par un simple encodage, ou générées avec un aléa prévisible. Le vocabulaire d'abord :

| Opération | Réversible ? | Clé ? | Usage |
|---|---|---|---|
| **Encodage** (Base64, URL, hexadécimal) | Oui, par n'importe qui | Non | Transporter des données, **aucune** sécurité |
| **Hachage** (SHA-256 ; scrypt pour les mots de passe) | Non | Non | Empreinte, intégrité, mots de passe |
| **Chiffrement** (AES-GCM, ChaCha20-Poly1305) | Oui, avec la clé | Oui | Confidentialité |
| **Signature / MAC** (HMAC, signatures numériques) | Sans objet | Oui | Prouver qu'une donnée n'a pas été modifiée et vient du détenteur de la clé |

## L'encodage n'est pas une protection

```python
import base64

secret = "amina:azerty"
encode = base64.b64encode(secret.encode()).decode()
print(encode)
print(base64.b64decode(encode).decode())
```

```text
YW1pbmE6YXplcnR5
amina:azerty
```

N'importe qui inverse un Base64. C'est d'ailleurs ainsi que l'authentification HTTP « Basic » transmet les identifiants : elle n'est acceptable que sur une connexion **HTTPS**.

## L'aléa : `secrets`, jamais `random`

Le module `random` produit des suites **déterministes** à partir d'une graine : il convient aux simulations et aux jeux, pas aux jetons de sécurité. Quiconque retrouve l'état du générateur prédit les valeurs suivantes.

```python
import random
import secrets

a = random.Random(2026)
b = random.Random(2026)
jetons_a = [a.getrandbits(64) for _ in range(3)]
jetons_b = [b.getrandbits(64) for _ in range(3)]
print("Même graine, mêmes « jetons » :", jetons_a == jetons_b)

print("Jeton sûr :", len(secrets.token_hex(32)), "caractères hexadécimaux")
print("Code à 6 chiffres :", len(f"{secrets.randbelow(10**6):06d}"))
```

```text
Même graine, mêmes « jetons » : True
Jeton sûr : 64 caractères hexadécimaux
Code à 6 chiffres : 6
```

En JavaScript, l'équivalent est `crypto.randomUUID()` ou `crypto.getRandomValues()`, jamais `Math.random()`.

## Signer une donnée avec HMAC

Il arrive qu'on confie une donnée au client et qu'on veuille vérifier qu'il ne l'a pas modifiée à son retour : lien de désinscription, paramètre d'un lien d'invitation, cookie de préférences. Un **HMAC** (*Hash-based Message Authentication Code*) combine la donnée et une **clé secrète** connue du seul serveur : sans la clé, impossible de produire une signature valide pour une donnée modifiée.

```python
import hashlib
import hmac

CLE = b"cle-de-demonstration-a-ne-jamais-reutiliser"   # en vrai : lue dans l'environnement

def signer(valeur):
    signature = hmac.new(CLE, valeur.encode(), hashlib.sha256).hexdigest()
    return f"{valeur}.{signature}"

def verifier(jeton):
    valeur, _, signature = jeton.rpartition(".")
    attendue = hmac.new(CLE, valeur.encode(), hashlib.sha256).hexdigest()
    return valeur if hmac.compare_digest(signature, attendue) else None

lien = signer("desinscription:utilisateur=12")
print("Signé valide :", verifier(lien))

valeur, _, signature = lien.rpartition(".")
falsifie = valeur.replace("12", "13") + "." + signature
print("Modifié      :", verifier(falsifie))
```

```text
Signé valide : desinscription:utilisateur=12
Modifié      : None
```

Une signature garantit l'**intégrité**, pas la **confidentialité** : la valeur reste lisible. Ajoutez une date d'expiration dans la valeur signée si le lien ne doit pas être valable indéfiniment. Les cadriciels fournissent ce mécanisme (`itsdangerous` utilisé par Flask, `django.core.signing`, les cookies signés d'Express).

## Chiffrer : utiliser une bibliothèque, pas son propre algorithme

Pour chiffrer une donnée stockée (un numéro de téléphone, une clé TOTP), n'inventez **jamais** votre propre algorithme et ne manipulez pas directement les primitives bas niveau. Utilisez une bibliothèque reconnue qui offre un chiffrement **authentifié** (qui détecte toute modification), par exemple la classe `Fernet` de la bibliothèque Python `cryptography`, ou l'API `crypto` de Node.js avec AES-256-GCM. La difficulté réelle n'est pas l'algorithme, mais la **gestion des clés** : où elles sont stockées, qui y a accès, comment les renouveler.

## Les secrets hors du code

Une clé, un mot de passe de base de données ou une clé d'API écrits dans le code se retrouvent dans l'historique Git, les sauvegardes et les copies du dépôt. Un secret publié dans un dépôt doit être considéré comme **compromis** et révoqué, même si le commit a été supprimé ensuite.

La pratique courante : lire les secrets dans des **variables d'environnement** (ou un gestionnaire de secrets), et refuser de démarrer s'ils manquent.

```python
import os

def charger_configuration():
    cle = os.environ.get("SMK_CLE_SIGNATURE")
    if not cle or len(cle) < 32:
        raise SystemExit("Configuration incomplète : SMK_CLE_SIGNATURE absente ou trop courte")
    return {"cle": cle.encode()}

try:
    charger_configuration()
except SystemExit as e:
    print(e)
```

```text
Configuration incomplète : SMK_CLE_SIGNATURE absente ou trop courte
```

Un échec clair au démarrage vaut mieux qu'une valeur par défaut silencieuse (`os.environ.get("CLE", "secret")`), qui finit toujours en production. Ajoutez les fichiers `.env` au `.gitignore` et distinguez les clés **publiques** (destinées au navigateur) des clés **secrètes** (serveur uniquement).

## Les données en transit et au repos

- **En transit** : HTTPS partout, y compris pour les pages « sans importance » et les appels entre vos services. L'en-tête HSTS (module 5) empêche le retour au HTTP.
- **Au repos** : chiffrement des disques et des sauvegardes, chiffrement applicatif pour les données les plus sensibles, mots de passe hachés (module 3).
- **Minimisation** : la donnée la mieux protégée est celle que l'on ne collecte pas. Le RGPD impose d'ailleurs de ne collecter que les données nécessaires. Ne stockez jamais un numéro de carte bancaire vous-même : passez par un prestataire de paiement.

## À retenir

- Encoder n'est pas protéger : Base64 s'inverse sans clé.
- Hachage (empreinte), chiffrement (confidentialité, avec clé), signature HMAC (intégrité, avec clé) répondent à des besoins différents.
- Tout aléa de sécurité vient de `secrets` (Python) ou `crypto` (JavaScript), jamais de `random` ou `Math.random`.
- On chiffre avec une bibliothèque reconnue et un mode authentifié ; on ne crée pas son propre algorithme.
- Les secrets vivent hors du code ; un secret publié est révoqué.
- HTTPS partout, minimisation des données, pas de stockage de cartes bancaires.

## Exercices

### Exercice 1 — Identifier l'opération

Pour chaque besoin, indiquez l'opération adaptée : (a) stocker les mots de passe ; (b) vérifier qu'un lien d'invitation n'a pas été modifié ; (c) stocker le numéro de téléphone pour pouvoir l'afficher plus tard ; (d) transmettre une image dans du JSON.

```solution-text
(a) Hachage lent et salé (scrypt, Argon2id) : on n'a jamais besoin de retrouver le mot de passe.
(b) Signature HMAC avec une clé serveur (et une date d'expiration dans la valeur signée).
(c) Chiffrement authentifié avec une bibliothèque reconnue : il faut pouvoir le relire.
(d) Encodage Base64 : aucune sécurité, seulement un format de transport.
```

### Exercice 2 — Lien expirant

Modifiez `signer`/`verifier` pour que la valeur signée contienne une date d'expiration (horodatage en secondes) et que `verifier(jeton, maintenant)` renvoie `None` après cette date.

```solution-python
import hashlib
import hmac

CLE = b"cle-de-demonstration-a-ne-jamais-reutiliser"

def signer(valeur, expire):
    contenu = f"{valeur}|{expire}"
    sig = hmac.new(CLE, contenu.encode(), hashlib.sha256).hexdigest()
    return f"{contenu}.{sig}"

def verifier(jeton, maintenant):
    contenu, _, sig = jeton.rpartition(".")
    attendue = hmac.new(CLE, contenu.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, attendue):
        return None
    valeur, _, expire = contenu.rpartition("|")
    return valeur if maintenant <= int(expire) else None

j = signer("invitation:cours=7", expire=1000)
print(verifier(j, 500), verifier(j, 2000))   # invitation:cours=7 None
```

### Exercice 3 — Clé dans le dépôt

Vous découvrez qu'une clé d'API secrète a été commitée il y a trois mois dans un dépôt public. Quelles actions menez-vous, dans quel ordre ?

```solution-text
1. Révoquer immédiatement la clé auprès du fournisseur et en générer une nouvelle
   (la supprimer du dépôt ne suffit pas : elle a pu être copiée).
2. Déployer la nouvelle clé via les variables d'environnement, hors du code.
3. Examiner les journaux du fournisseur pour repérer une utilisation anormale.
4. Nettoyer le dépôt (retirer le fichier, l'ajouter au .gitignore) et, si nécessaire,
   réécrire l'historique en coordination avec l'équipe.
5. Mettre en place un outil de détection de secrets avant chaque commit ou en intégration continue.
```
"""

M4_L3 = r"""
## La mauvaise configuration, défaut le plus banal

Une application bien codée peut être exposée par sa **configuration** : mode débogage laissé actif, comptes par défaut, pages d'administration accessibles, listes de fichiers visibles, messages d'erreur détaillés. Ces défauts relèvent de la catégorie « mauvaise configuration de sécurité » du Top 10 OWASP. Cette leçon traite aussi trois failles liées à la façon dont le serveur **traite des données** reçues : l'affectation de masse, la SSRF et la désérialisation.

Points de contrôle courants :

| Élément | Risque | Bonne pratique |
|---|---|---|
| Mode débogage | Traces d'exécution, variables, parfois console interactive | Désactivé en production, vérifié au démarrage |
| Comptes par défaut | `admin/admin` connu de tous | Aucun compte par défaut ; mot de passe imposé à l'installation |
| Listing de répertoires | Fichiers de sauvegarde, `.git`, `.env` téléchargeables | Désactivé ; seuls les fichiers publics sont servis |
| Versions affichées | En-têtes `Server`, `X-Powered-By` | Masqués (ce n'est pas une défense, mais inutile de renseigner) |
| Fonctions inutiles | Routes de test, exemples, consoles d'administration | Supprimées ou protégées |

## Des erreurs qui n'en disent pas trop

La version vulnérable renvoie au navigateur la trace complète de l'exception : chemins de fichiers, requête SQL, parfois des valeurs sensibles. La version corrigée journalise les détails côté serveur et renvoie un message générique accompagné d'une **référence** qui permet au support de retrouver l'incident.

```python
import itertools
import sqlite3
import traceback

con = sqlite3.connect(":memory:")
JOURNAL = []
numeros = itertools.count(1)

def traiter(requete_sql):
    return con.execute(requete_sql).fetchall()

def route_vulnerable(requete_sql):
    try:
        return traiter(requete_sql)
    except Exception:
        return "500 " + traceback.format_exc().splitlines()[-1]

def route_corrigee(requete_sql):
    try:
        return traiter(requete_sql)
    except Exception:
        reference = f"INC-{next(numeros):04d}"
        JOURNAL.append((reference, traceback.format_exc()))   # détails côté serveur
        return f"500 Une erreur est survenue (référence {reference})"

print(route_vulnerable("SELECT * FROM paiements_internes"))
print(route_corrigee("SELECT * FROM paiements_internes"))
print("Journal serveur :", JOURNAL[0][0], "->", JOURNAL[0][1].splitlines()[-1])
```

```text
500 sqlite3.OperationalError: no such table: paiements_internes
500 Une erreur est survenue (référence INC-0001)
Journal serveur : INC-0001 -> sqlite3.OperationalError: no such table: paiements_internes
```

Le message vulnérable révèle le moteur de base de données et le nom d'une table interne : de précieuses indications pour qui cherche une faille. (Dans une vraie application, la requête SQL ne viendrait évidemment pas du client ; l'exemple simule simplement une erreur.)

## L'affectation de masse

L'**affectation de masse** (*mass assignment*) survient quand le serveur copie **tous** les champs reçus dans un objet, y compris ceux que l'utilisateur ne devrait pas pouvoir modifier.

```python
def maj_profil_vulnerable(utilisateur, donnees):
    utilisateur.update(donnees)
    return utilisateur

CHAMPS_MODIFIABLES = {"prenom", "ville", "bio"}

def maj_profil(utilisateur, donnees):
    refuses = set(donnees) - CHAMPS_MODIFIABLES
    if refuses:
        raise ValueError(f"champs non modifiables : {sorted(refuses)}")
    utilisateur.update(donnees)
    return utilisateur

requete = {"ville": "Lyon", "role": "admin"}

print(maj_profil_vulnerable({"prenom": "Lucas", "ville": "Paris", "role": "etudiant"}, requete))
try:
    maj_profil({"prenom": "Lucas", "ville": "Paris", "role": "etudiant"}, requete)
except ValueError as e:
    print("Refusé :", e)
print(maj_profil({"prenom": "Lucas", "ville": "Paris", "role": "etudiant"}, {"ville": "Lyon"}))
```

```text
{'prenom': 'Lucas', 'ville': 'Lyon', 'role': 'admin'}
Refusé : champs non modifiables : ['role']
{'prenom': 'Lucas', 'ville': 'Lyon', 'role': 'etudiant'}
```

La correction est une **liste d'autorisation** des champs modifiables. Les bibliothèques de validation (Pydantic, Marshmallow en Python ; Zod en TypeScript) permettent de décrire précisément la forme attendue de chaque requête.

## La falsification de requêtes côté serveur (SSRF)

Une **SSRF** (*Server-Side Request Forgery*) se produit quand le serveur va chercher une URL fournie par l'utilisateur (aperçu de lien, import d'image par URL, webhook) sans la contrôler. Le serveur se trouve souvent dans un réseau interne : il peut joindre des services qui ne sont pas accessibles depuis Internet (interfaces d'administration, bases de données, service de métadonnées d'un fournisseur cloud à l'adresse `169.254.169.254`).

La défense la plus solide est une **liste d'autorisation** des hôtes. Quand elle est impossible (aperçu de n'importe quel lien), on refuse au minimum les adresses internes. Le module standard `ipaddress` classe les adresses :

```python
import ipaddress
from urllib.parse import urlsplit

HOTES_AUTORISES = {"images.exemple.fr", "cdn.exemple.fr"}

def url_autorisee(url):
    parties = urlsplit(url)
    if parties.scheme != "https" or not parties.hostname:
        return False
    return parties.hostname in HOTES_AUTORISES

def ip_publique(adresse):
    ip = ipaddress.ip_address(adresse)
    return not (ip.is_private or ip.is_loopback or ip.is_link_local
                or ip.is_reserved or ip.is_multicast or ip.is_unspecified)

for url in ["https://images.exemple.fr/chat.png", "http://images.exemple.fr/chat.png",
            "https://127.0.0.1:8080/admin", "https://images.exemple.fr.autre.example/x"]:
    print(f"{url:45} -> {url_autorisee(url)}")

for ip in ["8.8.8.8", "127.0.0.1", "10.0.0.5", "169.254.169.254", "::1"]:
    print(f"{ip:16} publique : {ip_publique(ip)}")
```

```text
https://images.exemple.fr/chat.png            -> True
http://images.exemple.fr/chat.png             -> False
https://127.0.0.1:8080/admin                  -> False
https://images.exemple.fr.autre.example/x     -> False
8.8.8.8          publique : True
127.0.0.1        publique : False
10.0.0.5         publique : False
169.254.169.254  publique : False
::1              publique : False
```

Le quatrième exemple montre pourquoi on compare le nom d'hôte **exact** : un test du type `"images.exemple.fr" in url` serait trompé. Pour un filtrage par adresse, la vérification doit porter sur l'adresse **réellement contactée** après résolution DNS, au moment de la connexion, et les **redirections** doivent être désactivées ou revérifiées. Côté infrastructure, isolez le service qui effectue ces requêtes et limitez ses sorties réseau.

## La désérialisation de données non fiables

La **désérialisation** reconstruit des objets à partir d'octets. Certains formats sont capables de recréer **n'importe quel objet**, et donc d'exécuter du code pendant le chargement : c'est le cas de `pickle` en Python (la documentation officielle avertit de ne jamais l'utiliser sur des données non fiables), de certains chargeurs YAML complets ou de la sérialisation native Java. Une donnée envoyée par un client ne doit jamais passer par ces fonctions.

La correction : un format de **données pures** (JSON), puis une **validation** de la forme attendue.

```python
import json

def lire_preferences(brut):
    donnees = json.loads(brut)
    if not isinstance(donnees, dict) or set(donnees) - {"theme", "langue"}:
        raise ValueError("format inattendu")
    if donnees.get("theme", "clair") not in ("clair", "sombre"):
        raise ValueError("thème invalide")
    if donnees.get("langue", "fr") not in ("fr", "en"):
        raise ValueError("langue invalide")
    return donnees

print(lire_preferences('{"theme": "sombre", "langue": "fr"}'))
for brut in ['{"theme": "sombre", "admin": true}', '{"theme": "rouge"}', '[1, 2]']:
    try:
        lire_preferences(brut)
    except ValueError as e:
        print(f"{brut:36} -> {e}")
```

```text
{'theme': 'sombre', 'langue': 'fr'}
{"theme": "sombre", "admin": true}   -> format inattendu
{"theme": "rouge"}                   -> thème invalide
[1, 2]                               -> format inattendu
```

En YAML, utilisez `yaml.safe_load` plutôt que `yaml.load` avec un chargeur complet. Ces sujets relèvent de la catégorie « défauts d'intégrité des logiciels et des données ».

## À retenir

- La configuration fait partie de la sécurité : pas de débogage, de compte par défaut ni de listing en production.
- Les erreurs détaillées vont dans le journal ; le client reçoit un message générique avec une référence.
- L'affectation de masse se corrige par une liste d'autorisation des champs modifiables.
- Contre la SSRF : liste d'autorisation d'hôtes, sinon refus des adresses internes vérifié à la connexion, redirections contrôlées.
- Jamais de `pickle` (ou équivalent) sur des données reçues : JSON puis validation.

## Exercices

### Exercice 1 — Mode débogage

Écrivez `verifier_configuration(config)` qui lève une erreur si l'environnement est `production` et que `debug` est vrai, ou si `secret_key` vaut la valeur d'exemple `"changez-moi"`.

```solution-python
def verifier_configuration(config):
    problemes = []
    if config.get("environnement") == "production" and config.get("debug"):
        problemes.append("debug actif en production")
    if config.get("secret_key") in (None, "", "changez-moi"):
        problemes.append("clé secrète absente ou par défaut")
    if problemes:
        raise RuntimeError("; ".join(problemes))
    return "configuration acceptée"

print(verifier_configuration({"environnement": "production", "debug": False, "secret_key": "x" * 40}))
try:
    verifier_configuration({"environnement": "production", "debug": True, "secret_key": "changez-moi"})
except RuntimeError as e:
    print(e)   # debug actif en production; clé secrète absente ou par défaut
```

### Exercice 2 — Import d'avatar par URL

Une fonction « importer mon avatar depuis une URL » télécharge l'image côté serveur. Quels contrôles mettez-vous en place ?

```solution-text
- Schéma https uniquement ; si possible, liste d'autorisation des hôtes.
- Sinon : résolution DNS, refus des adresses privées, de bouclage, link-local
  (169.254.0.0/16) et réservées, vérifié sur l'adresse réellement contactée.
- Redirections désactivées ou revérifiées à chaque saut.
- Délai d'attente court, taille maximale de réponse, type de contenu vérifié
  (et image re-encodée par le serveur).
- Service de téléchargement isolé, sans accès au réseau interne.
- Alternative plus simple : faire téléverser le fichier par l'utilisateur.
```

### Exercice 3 — Où est la faille ?

`profil = pickle.loads(base64.b64decode(request.cookies["profil"]))` : quel est le problème et comment le corriger ?

```solution-text
Le cookie est entièrement contrôlé par le client ; pickle.loads peut exécuter du code
pendant le chargement : c'est une exécution de code à distance potentielle.
Correction : stocker les préférences côté serveur (dans la session) ou, si elles doivent
voyager dans le cookie, utiliser JSON, signer la valeur avec HMAC et valider sa forme
au retour (liste d'autorisation des clés et des valeurs).
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Auditer une application
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Les en-têtes HTTP de sécurité

Une partie importante de la protection d'une application se configure par des **en-têtes de réponse HTTP**. Ils indiquent au navigateur comment traiter la page : n'accepter que le HTTPS, refuser d'être affichée dans un cadre, ne charger des scripts que depuis certaines sources… Ils ne corrigent pas les failles du code, mais **réduisent leur impact** et font partie de toute vérification de configuration.

| En-tête | Rôle | Valeur typique |
|---|---|---|
| `Strict-Transport-Security` (HSTS) | Imposer le HTTPS pour les visites suivantes | `max-age=31536000; includeSubDomains` |
| `Content-Security-Policy` (CSP) | Limiter les sources de scripts, styles, cadres… | `default-src 'self'; object-src 'none'; frame-ancestors 'none'` |
| `X-Content-Type-Options` | Interdire au navigateur de deviner le type d'un fichier | `nosniff` |
| `X-Frame-Options` | Ancien moyen d'interdire l'affichage en cadre | `DENY` (remplacé par `frame-ancestors`) |
| `Referrer-Policy` | Limiter l'URL transmise aux autres sites | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Désactiver des fonctions du navigateur inutiles | `camera=(), microphone=(), geolocation=()` |

Quelques précisions :

- **HSTS** : une fois l'en-tête reçu en HTTPS, le navigateur refuse de se connecter au site en HTTP pendant `max-age` secondes (31 536 000 secondes = 365 jours). `includeSubDomains` étend la règle à tous les sous-domaines : vérifiez d'abord qu'ils fonctionnent tous en HTTPS. La directive `preload` (inscription dans les listes intégrées aux navigateurs) est difficile à annuler : ne l'ajoutez qu'en connaissance de cause.
- **Détournement de clic** (*clickjacking*) : une page tierce affiche votre site dans un cadre invisible et incite l'utilisateur à cliquer dessus. `frame-ancestors 'none'` (ou `'self'`) dans la CSP l'empêche ; `X-Frame-Options` reste utile pour les navigateurs anciens.
- L'ancien en-tête `X-XSS-Protection` est **obsolète** : les navigateurs actuels l'ignorent. Ne comptez pas dessus ; la CSP le remplace.

## Déployer une CSP progressivement

Une CSP trop stricte posée d'un coup peut casser le site (scripts en ligne, services tiers). La méthode recommandée :

1. Inventorier les sources réellement utilisées (scripts, styles, polices, images, appels `fetch`).
2. Déployer la politique en **mode rapport** avec l'en-tête `Content-Security-Policy-Report-Only` : le navigateur signale les violations (dans la console, ou à une adresse de rapport) **sans rien bloquer**.
3. Corriger le site (déplacer les scripts en ligne dans des fichiers, utiliser des nonces).
4. Passer à l'en-tête `Content-Security-Policy` qui bloque réellement.

## Un auditeur d'en-têtes en JavaScript

Pour relire une configuration, il est utile d'automatiser les vérifications. Voici un petit auditeur en Node.js, qui prend les en-têtes d'une réponse (tels que vous les copiez depuis l'onglet Réseau des outils de développement de **votre** site) et liste les constats :

```js
function auditer(entetes) {
  const h = Object.fromEntries(
    Object.entries(entetes).map(([cle, valeur]) => [cle.toLowerCase(), valeur]));
  const constats = [];

  const hsts = h["strict-transport-security"];
  const maxAge = Number(/max-age=(\d+)/.exec(hsts ?? "")?.[1] ?? 0);
  if (!hsts) constats.push("HSTS absent");
  else if (maxAge < 15552000) constats.push("HSTS : max-age inférieur à 180 jours");

  const csp = h["content-security-policy"];
  if (!csp) constats.push("CSP absente");
  else {
    if (/script-src[^;]*'unsafe-inline'/.test(csp)) constats.push("CSP : 'unsafe-inline' dans script-src");
    if (!/object-src 'none'/.test(csp)) constats.push("CSP : object-src 'none' manquant");
  }
  if (!/frame-ancestors/.test(csp ?? "") && !h["x-frame-options"])
    constats.push("Aucune protection contre l'affichage en cadre");

  if (h["x-content-type-options"] !== "nosniff") constats.push("X-Content-Type-Options: nosniff absent");
  if (!h["referrer-policy"]) constats.push("Referrer-Policy absent");

  const cookie = h["set-cookie"] ?? "";
  for (const attribut of ["HttpOnly", "Secure", "SameSite"])
    if (cookie && !cookie.includes(attribut)) constats.push(`Cookie sans ${attribut}`);

  if (h["x-powered-by"]) constats.push(`Technologie exposée : ${h["x-powered-by"]}`);
  return constats;
}

const avant = {
  "Content-Type": "text/html",
  "X-Powered-By": "Express",
  "Content-Security-Policy": "default-src 'self'; script-src 'self' 'unsafe-inline'",
  "Set-Cookie": "session=abc; Path=/",
};

const apres = {
  "Content-Type": "text/html",
  "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
  "Content-Security-Policy":
    "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'",
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "Set-Cookie": "__Host-session=abc; Path=/; HttpOnly; Secure; SameSite=Lax",
};

console.log("Avant :");
for (const c of auditer(avant)) console.log(" -", c);
console.log("Après :", auditer(apres).length, "constat(s)");
```

```text
Avant :
 - HSTS absent
 - CSP : 'unsafe-inline' dans script-src
 - CSP : object-src 'none' manquant
 - Aucune protection contre l'affichage en cadre
 - X-Content-Type-Options: nosniff absent
 - Referrer-Policy absent
 - Cookie sans HttpOnly
 - Cookie sans Secure
 - Cookie sans SameSite
 - Technologie exposée : Express
Après : 0 constat(s)
```

Cet auditeur est volontairement simple (il ne gère pas, par exemple, plusieurs cookies). Il illustre une démarche : transformer une liste de contrôle en vérification **répétable**, que l'on peut lancer en intégration continue.

## Où définir ces en-têtes ?

Selon l'architecture, les en-têtes se posent à différents endroits : dans le code (un middleware comme `helmet` pour Express, les réglages de sécurité de Django), dans le serveur web ou le proxy inverse (Nginx, Apache), ou chez l'hébergeur. Netlify, par exemple, lit un fichier `_headers` à la racine du site publié :

```text
/*
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
```

Pour vérifier les en-têtes réellement servis par **votre** site, utilisez l'onglet Réseau des outils de développement, ou la ligne de commande :

```bash
curl -sI https://votre-site.exemple.fr | grep -iE "strict-transport|content-security|x-content-type|referrer-policy"
```

## À retenir

- Les en-têtes de sécurité réduisent l'impact des failles sans les corriger.
- HSTS impose le HTTPS ; `includeSubDomains` et `preload` demandent de la prudence.
- La CSP limite les sources de contenu ; `frame-ancestors` bloque le détournement de clic.
- Déployez une CSP en mode `Report-Only` avant de la rendre bloquante.
- `X-Content-Type-Options: nosniff`, `Referrer-Policy` et `Permissions-Policy` complètent la configuration ; `X-XSS-Protection` est obsolète.
- Automatisez la vérification des en-têtes pour la rendre répétable.

## Exercices

### Exercice 1 — Lire une configuration

Un site renvoie `Strict-Transport-Security: max-age=300` et `Content-Security-Policy: default-src *`. Que pensez-vous de ces valeurs ?

```solution-text
- max-age=300 ne protège que 5 minutes après chaque visite : la protection HSTS est
  presque inexistante. Une valeur d'un an (31536000) est courante une fois le HTTPS
  maîtrisé sur tous les sous-domaines concernés.
- default-src * autorise le chargement de ressources depuis n'importe quel domaine :
  la CSP n'apporte quasiment aucune protection. Il faut partir de 'self' et ajouter
  uniquement les sources nécessaires, avec object-src 'none' et frame-ancestors.
```

### Exercice 2 — Étendre l'auditeur

Ajoutez à `auditer` une règle signalant l'absence de `Permissions-Policy`, et vérifiez-la sur un objet d'en-têtes minimal.

```solution-js
function auditerPermissions(entetes) {
  const h = Object.fromEntries(
    Object.entries(entetes).map(([k, v]) => [k.toLowerCase(), v]));
  return h["permissions-policy"] ? [] : ["Permissions-Policy absent"];
}

console.log(auditerPermissions({ "Content-Type": "text/html" }));
console.log(auditerPermissions({ "Permissions-Policy": "camera=()" }));
// [ 'Permissions-Policy absent' ] puis []
```

### Exercice 3 — Une CSP pour un site simple

Votre site sert ses scripts et styles lui-même, charge des images depuis `https://images.exemple.fr` et ne doit jamais être affiché dans un cadre. Écrivez la CSP.

```solution-text
Content-Security-Policy: default-src 'self'; img-src 'self' https://images.exemple.fr; object-src 'none'; base-uri 'self'; frame-ancestors 'none'

Déployez-la d'abord en Content-Security-Policy-Report-Only pour repérer ce qui casserait.
```
"""

M5_L2 = r"""
## Les composants : votre code n'est qu'une partie de l'application

Une application web moderne embarque souvent des centaines de dépendances, directes et **transitives** (les dépendances de vos dépendances). Une faille publiée dans l'une d'elles concerne directement votre application : c'est la catégorie « composants vulnérables et obsolètes » du Top 10 OWASP. Les vulnérabilités publiques reçoivent un identifiant **CVE** (*Common Vulnerabilities and Exposures*) et sont recensées dans des bases que consultent les outils d'audit.

## Auditer les dépendances

| Écosystème | Commande | Ce qu'elle fait |
|---|---|---|
| Node.js (npm) | `npm audit` | Compare les versions du `package-lock.json` aux avis de sécurité connus |
| Node.js (npm) | `npm audit fix` | Met à jour vers des versions corrigées compatibles avec les contraintes déclarées |
| Python | `pip-audit` | Outil maintenu par la PyPA (à installer séparément) qui analyse l'environnement ou un fichier `requirements.txt` |

```bash
npm audit                     # rapport des vulnérabilités connues
npm audit --omit=dev          # uniquement les dépendances de production
npm audit fix                 # corrections compatibles
pip-audit -r requirements.txt
```

Lisez le rapport plutôt que de l'appliquer aveuglément :

- `npm audit fix --force` peut installer des versions **majeures** incompatibles : à réserver aux cas analysés, suivis de tests.
- Une vulnérabilité dans un outil de développement n'a pas le même impact qu'une faille dans le code exécuté en production.
- Si aucune version corrigée n'existe, évaluez si la fonction vulnérable est réellement utilisée, et cherchez une alternative.

## Hygiène des dépendances

- **Fichier de verrouillage** (`package-lock.json`, `poetry.lock`, `requirements.txt` avec versions exactes) versionné, et installation reproductible (`npm ci` plutôt que `npm install` en intégration continue).
- **Mises à jour régulières** plutôt que des rattrapages massifs ; des outils comme Dependabot ou Renovate ouvrent automatiquement des demandes de mise à jour.
- **Prudence avec les nouvelles dépendances** : vérifiez l'orthographe exacte du paquet (des paquets malveillants imitent des noms connus : *typosquatting*), sa maintenance, son nombre de mainteneurs ; certaines équipes attendent quelques jours avant d'adopter une version fraîchement publiée.
- **Moins de dépendances**, moins de risques : trois lignes de code valent parfois mieux qu'un paquet.
- **Inventaire** : une nomenclature logicielle (*SBOM*, *Software Bill of Materials*) liste tous les composants et leurs versions, pour savoir en quelques minutes si vous êtes concerné par une faille annoncée.

## L'intégrité des ressources externes (SRI)

Si une page charge un script depuis un CDN, une modification de ce fichier sur le CDN modifie votre site. L'attribut `integrity` (*Subresource Integrity*, SRI) contient l'empreinte attendue du fichier : le navigateur refuse de l'exécuter si l'empreinte ne correspond pas. L'empreinte est un hachage SHA-256, SHA-384 ou SHA-512 encodé en Base64 :

```python
import base64
import hashlib

def empreinte_sri(contenu: bytes) -> str:
    return "sha384-" + base64.b64encode(hashlib.sha384(contenu).digest()).decode()

script = b'console.log("bibliotheque v1");\n'
modifie = b'console.log("bibliotheque v1");\nconsole.log("ajout");\n'

attendue = empreinte_sri(script)
print(attendue)
print("Fichier d'origine accepté :", empreinte_sri(script) == attendue)
print("Fichier modifié accepté   :", empreinte_sri(modifie) == attendue)
```

```text
sha384-2A0b5gvwPRhyX28Xbhv93VQvT7nYwCPcTqIK49hH8sfMqpdO4RI2P7A8GnbpVMq9
Fichier d'origine accepté : True
Fichier modifié accepté   : False
```

```html
<script src="https://cdn.exemple.fr/bibliotheque-v1.js"
        integrity="sha384-2A0b5gvwPRhyX28Xbhv93VQvT7nYwCPcTqIK49hH8sfMqpdO4RI2P7A8GnbpVMq9"
        crossorigin="anonymous"></script>
```

Le même principe s'applique côté serveur : chaque entrée du `package-lock.json` contient un champ `integrity` vérifié par npm lors de l'installation.

## Journaliser les événements de sécurité

Sans journal, une intrusion passe inaperçue et ne peut pas être analysée : c'est la catégorie « défauts de journalisation et de surveillance ». Un bon journal de sécurité répond à **qui, quoi, quand, d'où, avec quel résultat**.

| À journaliser | À ne **jamais** journaliser |
|---|---|
| Connexions réussies et échouées, déconnexions | Mots de passe (même erronés) |
| Changements de mot de passe, d'email, de double authentification | Identifiants de session, jetons, clés d'API |
| Refus de contrôle d'accès (403) | Numéros de carte complets |
| Actions d'administration | Données personnelles inutiles à l'analyse |
| Erreurs de validation répétées, erreurs serveur | Contenu complet des requêtes |

Deux pièges à éviter, illustrés ci-dessous avec le module standard `logging` :

1. **Fuite de secrets** dans les journaux : un filtre masque les champs sensibles.
2. **Injection dans les journaux** (*log injection*) : une saisie contenant un retour à la ligne peut fabriquer une fausse ligne de journal. On neutralise les caractères de contrôle.

```python
import logging
import re
import sys

journal = logging.getLogger("securite")
gestionnaire = logging.StreamHandler(sys.stdout)
gestionnaire.setFormatter(logging.Formatter("%(levelname)s %(name)s %(message)s"))
journal.addHandler(gestionnaire)
journal.setLevel(logging.INFO)

SENSIBLE = re.compile(r"(mot_de_passe|jeton|session)=\S+")

def nettoyer(texte):
    texte = SENSIBLE.sub(lambda m: m.group(1) + "=[masqué]", str(texte))
    return texte.replace("\r", "\\r").replace("\n", "\\n")

def evenement(type_, **champs):
    details = " ".join(f"{cle}={nettoyer(valeur)}" for cle, valeur in champs.items())
    journal.info(nettoyer(f"evenement={type_} {details}"))

evenement("connexion_echec", email="amina@exemple.fr", ip="203.0.113.7",
          detail="mot_de_passe=azerty123")
evenement("connexion_echec", email="x@exemple.fr\nINFO securite evenement=connexion_ok email=admin",
          ip="203.0.113.8")
evenement("acces_refuse", utilisateur=12, ressource="/factures/2")
```

```text
INFO securite evenement=connexion_echec email=amina@exemple.fr ip=203.0.113.7 detail=mot_de_passe=[masqué]
INFO securite evenement=connexion_echec email=x@exemple.fr\nINFO securite evenement=connexion_ok email=admin ip=203.0.113.8
INFO securite evenement=acces_refuse utilisateur=12 ressource=/factures/2
```

La deuxième saisie tentait de créer une fausse ligne « connexion_ok » ; elle reste sur une seule ligne, visiblement anormale. En production, préférez un format structuré (JSON, un champ par information), horodaté en UTC, envoyé vers un stockage centralisé que l'application ne peut pas modifier.

## Surveiller et alerter

Un journal que personne ne lit ne protège pas. Définissez quelques **alertes** simples : pic d'échecs de connexion, nombreux 403 pour un même utilisateur, connexion d'un administrateur depuis un pays inhabituel, erreurs 500 en rafale. Et préparez la réponse : qui est prévenu, comment révoquer des sessions, comment couper une fonction.

```python
from collections import Counter

evenements = [("connexion_echec", "203.0.113.7")] * 12 + \
             [("connexion_echec", "198.51.100.4")] * 2 + \
             [("connexion_ok", "198.51.100.4")]

SEUIL = 10
echecs = Counter(ip for type_, ip in evenements if type_ == "connexion_echec")
for ip, nombre in echecs.items():
    if nombre >= SEUIL:
        print(f"ALERTE : {nombre} échecs de connexion depuis {ip}")
```

```text
ALERTE : 12 échecs de connexion depuis 203.0.113.7
```

Les adresses `203.0.113.x` et `198.51.100.x` sont réservées à la documentation : utilisez-les dans vos exemples.

## À retenir

- Les dépendances font partie de votre application : auditez-les (`npm audit`, `pip-audit`) et mettez-les à jour régulièrement.
- Fichier de verrouillage versionné, installation reproductible (`npm ci`), prudence avec les nouveaux paquets.
- L'attribut `integrity` (SRI) protège contre la modification d'un script externe.
- Journalisez les événements de sécurité (qui, quoi, quand, d'où, résultat), jamais les secrets.
- Neutralisez les retours à la ligne pour éviter l'injection dans les journaux.
- Des alertes simples et une procédure de réponse rendent les journaux utiles.

## Exercices

### Exercice 1 — Lire un rapport d'audit

`npm audit` signale une vulnérabilité « high » dans un paquet utilisé uniquement par l'outil de tests, et une « moderate » dans la bibliothèque qui analyse les requêtes HTTP en production. Laquelle traitez-vous en premier ?

```solution-text
En général la seconde : la sévérité affichée ne tient pas compte de votre contexte.
Une faille dans le code exécuté en production et exposé aux requêtes a un impact direct,
alors qu'un outil de test ne traite pas de données d'utilisateurs. On traite ensuite
la première, sans la négliger (une dépendance de développement peut compromettre le
poste du développeur ou la chaîne d'intégration). L'important est d'analyser chaque
alerte au lieu d'appliquer npm audit fix --force à l'aveugle.
```

### Exercice 2 — Masquer les jetons

Étendez `nettoyer` pour masquer aussi les en-têtes `Authorization: Bearer <jeton>`.

```solution-python
import re

SENSIBLE = re.compile(r"(mot_de_passe|jeton|session)=\S+")
BEARER = re.compile(r"(Authorization:\s*Bearer\s+)\S+", re.I)

def nettoyer(texte):
    texte = SENSIBLE.sub(lambda m: m.group(1) + "=[masqué]", str(texte))
    texte = BEARER.sub(lambda m: m.group(1) + "[masqué]", texte)
    return texte.replace("\r", "\\r").replace("\n", "\\n")

print(nettoyer("Authorization: Bearer abc.def.ghi"))   # Authorization: Bearer [masqué]
```

### Exercice 3 — Quels événements ?

Listez cinq événements que la plateforme SMK Academy devrait journaliser pour détecter un abus du système de notation.

```solution-text
1. Chaque soumission de quiz (utilisateur, quiz, note calculée côté serveur, horodatage).
2. Les soumissions anormalement rapprochées pour un même utilisateur (tentatives répétées).
3. Toute modification manuelle d'une note par un formateur ou un administrateur
   (qui, quelle note, ancienne et nouvelle valeur).
4. Les refus d'accès à une copie ou à un quiz d'un autre utilisateur (403/404).
5. Les changements de rôle d'un compte (passage formateur ou administrateur).
```
"""

M5_L3 = r"""
## Objectif du mini-projet

Vous allez conduire un **audit de code** complet sur une petite application fictive, **MiniNotes**, qui permet à des étudiants de consulter leurs notes et de publier des commentaires. Vous mobiliserez toute la formation : injection, XSS, CSRF, mots de passe, sessions, contrôle d'accès, configuration et journalisation. Le travail se déroule en quatre étapes : cadrer, relire, corriger et prouver, rédiger le rapport.

## Étape 1 — Cadrer l'audit

Avant toute vérification de sécurité, même sur un projet interne, le cadre est posé **par écrit** :

- **Autorisation écrite** du propriétaire de l'application (et de l'hébergeur si ses conditions l'exigent). Sans elle, un test d'intrusion constitue une infraction (en France, articles 323-1 et suivants du Code pénal sur l'accès frauduleux à un système de traitement automatisé de données). Une bonne intention ne constitue pas une autorisation.
- **Périmètre** : quelles applications, quels environnements, quelles adresses ; ce qui est explicitement **exclu**.
- **Méthodes autorisées** : relecture de code, tests sur un environnement de test, outils automatisés autorisés ou non.
- **Calendrier** et **contacts** en cas d'incident.
- **Données** : on travaille sur un environnement de test avec des données fictives ; on ne copie pas de données personnelles réelles.
- **Confidentialité** des résultats et procédure de remise du rapport.

> Si vous trouvez une faille dans un site qui ne vous appartient pas, en dehors de tout cadre, ne la testez pas davantage. Cherchez une politique de divulgation (fichier `/.well-known/security.txt`, défini par la RFC 9116, ou programme de *bug bounty*) et signalez-la par le canal prévu.

Dans ce mini-projet, le cadre est simple : le code est à vous, il tourne en mémoire sur votre machine, les données sont fictives.

## Étape 2 — Relire le code de MiniNotes

Voici le cœur de l'application, volontairement truffé de défauts. Lisez-le une première fois sans regarder la suite, et notez tout ce qui vous semble anormal.

```python
import hashlib
import random
import sqlite3

DEBUG = True
con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE comptes (id INTEGER PRIMARY KEY, email TEXT UNIQUE, empreinte TEXT, role TEXT);
CREATE TABLE notes (id INTEGER PRIMARY KEY, etudiant_id INTEGER, matiere TEXT, valeur INTEGER);
CREATE TABLE commentaires (id INTEGER PRIMARY KEY, auteur_id INTEGER, texte TEXT);
''')
SESSIONS = {}

def inscrire(email, mdp, role="etudiant"):
    empreinte = hashlib.md5(mdp.encode()).hexdigest()
    con.execute(f"INSERT INTO comptes (email, empreinte, role) VALUES ('{email}', '{empreinte}', '{role}')")

def connexion(email, mdp):
    empreinte = hashlib.md5(mdp.encode()).hexdigest()
    compte = con.execute(f"SELECT id, role FROM comptes WHERE email = '{email}' "
                         f"AND empreinte = '{empreinte}'").fetchone()
    if compte is None:
        return None
    sid = str(random.randint(1, 10**6))
    SESSIONS[sid] = {"id": compte[0], "role": compte[1]}
    return sid

def voir_notes(sid, etudiant_id):
    if sid not in SESSIONS:
        return "401"
    return con.execute("SELECT matiere, valeur FROM notes WHERE etudiant_id = ?",
                       (etudiant_id,)).fetchall()

def commenter(sid, formulaire):
    session = SESSIONS[sid]
    con.execute("INSERT INTO commentaires (auteur_id, texte) VALUES (?, ?)",
                (session["id"], formulaire["texte"]))

def page_commentaires():
    lignes = con.execute("SELECT texte FROM commentaires").fetchall()
    return "\n".join(f"<li>{texte}</li>" for (texte,) in lignes)

def erreur(exception):
    return f"500 {exception!r}" if DEBUG else "500 Erreur interne"
```

## Étape 3 — Les constats

Comparez votre liste à la grille ci-dessous. La **sévérité** combine l'impact et la facilité d'exploitation ; ici, une échelle simple (critique, élevée, moyenne, faible) suffit.

| N° | Constat | Catégorie (nom OWASP) | Sévérité |
|---|---|---|---|
| 1 | Requêtes SQL construites par f-string dans `inscrire` et `connexion` | Injection | Critique |
| 2 | Mots de passe hachés avec MD5, sans sel | Défaillances cryptographiques | Élevée |
| 3 | Identifiant de session issu de `random.randint`, sur un petit intervalle | Défauts d'identification et d'authentification | Critique |
| 4 | `voir_notes` renvoie les notes de n'importe quel `etudiant_id` (IDOR) | Contrôle d'accès défaillant | Élevée |
| 5 | `page_commentaires` insère le texte sans encodage (XSS stocké) | Injection | Élevée |
| 6 | `commenter` n'a pas de jeton anti-CSRF et ne vérifie pas que la session existe | Contrôle d'accès / CSRF | Moyenne |
| 7 | `DEBUG = True` et erreurs détaillées renvoyées au client | Mauvaise configuration | Moyenne |
| 8 | Le rôle peut être fixé par le paramètre `role` d'`inscrire` (selon l'appelant) | Conception non sécurisée | Moyenne |
| 9 | Aucune journalisation des connexions échouées, aucune limitation d'essais | Défauts de journalisation et de surveillance | Moyenne |

## Étape 4 — Corriger et prouver

La version corrigée reprend chaque constat. Elle se termine par des **tests** qui rejouent les cas problématiques et vérifient qu'ils sont bloqués, ainsi que des cas légitimes qui doivent continuer de fonctionner.

```python
import hashlib
import hmac
import html
import secrets
import sqlite3

DEBUG = False                                                   # constat 7
con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE comptes (id INTEGER PRIMARY KEY, email TEXT UNIQUE, empreinte TEXT, role TEXT);
CREATE TABLE notes (id INTEGER PRIMARY KEY, etudiant_id INTEGER, matiere TEXT, valeur INTEGER);
CREATE TABLE commentaires (id INTEGER PRIMARY KEY, auteur_id INTEGER, texte TEXT);
''')
SESSIONS, JOURNAL, ECHECS = {}, [], {}

def hacher(mdp, sel=None):                                      # constat 2
    sel = sel or secrets.token_bytes(16)
    e = hashlib.scrypt(mdp.encode(), salt=sel, n=2**14, r=8, p=1, dklen=32)
    return f"{sel.hex()}${e.hex()}"

def inscrire(email, mdp):                                       # constats 1 et 8
    con.execute("INSERT INTO comptes (email, empreinte, role) VALUES (?, ?, 'etudiant')",
                (email, hacher(mdp)))

def connexion(email, mdp):
    if ECHECS.get(email, 0) >= 5:                                # constat 9
        JOURNAL.append(f"connexion_bloquee email={email}")
        return None
    ligne = con.execute("SELECT id, role, empreinte FROM comptes WHERE email = ?",
                        (email,)).fetchone()                     # constat 1
    ok = False
    if ligne:
        sel_hex, _ = ligne[2].split("$")
        ok = hmac.compare_digest(hacher(mdp, bytes.fromhex(sel_hex)), ligne[2])
    if not ok:
        ECHECS[email] = ECHECS.get(email, 0) + 1
        JOURNAL.append(f"connexion_echec email={email}")
        return None
    ECHECS.pop(email, None)
    sid = secrets.token_urlsafe(32)                              # constat 3
    SESSIONS[sid] = {"id": ligne[0], "role": ligne[1], "csrf": secrets.token_urlsafe(32)}
    JOURNAL.append(f"connexion_ok id={ligne[0]}")
    return sid

def voir_notes(sid):                                            # constat 4
    session = SESSIONS.get(sid)
    if session is None:
        return "401"
    return con.execute("SELECT matiere, valeur FROM notes WHERE etudiant_id = ? ORDER BY id",
                       (session["id"],)).fetchall()

def commenter(sid, formulaire):                                 # constat 6
    session = SESSIONS.get(sid)
    if session is None:
        return "401"
    if not hmac.compare_digest(formulaire.get("csrf", ""), session["csrf"]):
        JOURNAL.append(f"csrf_invalide id={session['id']}")
        return "403"
    con.execute("INSERT INTO commentaires (auteur_id, texte) VALUES (?, ?)",
                (session["id"], formulaire["texte"]))
    return "201"

def page_commentaires():                                        # constat 5
    lignes = con.execute("SELECT texte FROM commentaires ORDER BY id").fetchall()
    return "\n".join(f"<li>{html.escape(texte)}</li>" for (texte,) in lignes)

def erreur(exception):                                          # constat 7
    JOURNAL.append(f"erreur {type(exception).__name__}")
    return "500 Erreur interne"

# --- Données de test fictives ---
inscrire("amina@exemple.fr", "phrase-de-passe-amina")
inscrire("lucas@exemple.fr", "phrase-de-passe-lucas")
inscrire("o'connor@exemple.fr", "phrase-de-passe-connor")       # apostrophe légitime
con.executemany("INSERT INTO notes (etudiant_id, matiere, valeur) VALUES (?, ?, ?)",
                [(1, "SQL", 16), (2, "SQL", 9), (1, "Python", 14)])

# --- Tests de sécurité ---
resultats = []
def test(nom, condition):
    resultats.append(condition)
    print(f"[{'OK' if condition else 'ÉCHEC'}] {nom}")

test("connexion légitime", connexion("amina@exemple.fr", "phrase-de-passe-amina") is not None)
test("injection SQL dans l'email refusée",
     connexion("amina@exemple.fr' --", "peu importe") is None)
test("email avec apostrophe accepté",
     connexion("o'connor@exemple.fr", "phrase-de-passe-connor") is not None)
test("empreintes salées (scrypt)",
     len({e for (e,) in con.execute("SELECT empreinte FROM comptes")}) == 3)

sid_amina = connexion("amina@exemple.fr", "phrase-de-passe-amina")
test("identifiant de session long", len(sid_amina) >= 40)
test("Amina ne voit que ses notes", voir_notes(sid_amina) == [("SQL", 16), ("Python", 14)])
test("session inventée refusée", voir_notes("123456") == "401")

jeton = SESSIONS[sid_amina]["csrf"]
test("commentaire sans jeton CSRF refusé", commenter(sid_amina, {"texte": "spam"}) == "403")
test("commentaire légitime accepté",
     commenter(sid_amina, {"texte": "<b>Merci</b> & bravo", "csrf": jeton}) == "201")
test("commentaire affiché encodé",
     page_commentaires() == "<li>&lt;b&gt;Merci&lt;/b&gt; &amp; bravo</li>")
test("erreur générique", erreur(ValueError("chemin /srv/app/config")) == "500 Erreur interne")

for _ in range(6):
    connexion("lucas@exemple.fr", "mauvais")
test("blocage après 5 échecs",
     connexion("lucas@exemple.fr", "phrase-de-passe-lucas") is None)
test("échecs journalisés sans mot de passe",
     JOURNAL.count("connexion_echec email=lucas@exemple.fr") == 5
     and not any("mauvais" in ligne for ligne in JOURNAL))

print(f"{sum(resultats)}/{len(resultats)} tests réussis")
```

```text
[OK] connexion légitime
[OK] injection SQL dans l'email refusée
[OK] email avec apostrophe accepté
[OK] empreintes salées (scrypt)
[OK] identifiant de session long
[OK] Amina ne voit que ses notes
[OK] session inventée refusée
[OK] commentaire sans jeton CSRF refusé
[OK] commentaire légitime accepté
[OK] commentaire affiché encodé
[OK] erreur générique
[OK] blocage après 5 échecs
[OK] échecs journalisés sans mot de passe
13/13 tests réussis
```

Les tests rejouent les **cas** de chaque constat dans votre propre application, avec des données fictives : c'est exactement ce qui doit figurer dans une suite de tests de non-régression, pour qu'une faille corrigée ne réapparaisse pas lors d'une future modification.

> Quelques constats restent hors du code montré : en production, il faudrait aussi des cookies `HttpOnly; Secure; SameSite`, les en-têtes de sécurité (CSP, HSTS…), un blocage temporaire et non définitif, et une vérification des dépendances (`pip-audit`).

## Étape 5 — Rédiger le rapport

Un rapport d'audit est lu par des personnes différentes : la direction veut l'essentiel, l'équipe technique veut reproduire et corriger. Structure recommandée :

1. **Synthèse** (une demi-page) : périmètre, dates, nombre de constats par sévérité, risques majeurs en langage non technique.
2. **Cadre** : autorisation, périmètre, méthodes utilisées, limites (ce qui n'a pas été testé).
3. **Constats détaillés**, un par fiche : titre, sévérité, catégorie, localisation (fichier, fonction), description, impact, preuve sur l'environnement de test, **recommandation** de correction.
4. **Plan d'action** : ordre de traitement, responsables, et nouvelle vérification après correction.

Exemple de fiche :

```text
Constat 4 — Accès aux notes d'autres étudiants (IDOR)
Sévérité : élevée        Catégorie : Contrôle d'accès défaillant
Localisation : voir_notes(sid, etudiant_id)
Description : la fonction renvoie les notes de l'etudiant_id reçu sans vérifier
  qu'il correspond à l'utilisateur de la session.
Impact : tout étudiant connecté peut lire les notes de tous les autres
  (données personnelles, obligations RGPD).
Preuve (environnement de test) : session d'Amina (id 1), etudiant_id=2 -> notes de Lucas.
Recommandation : supprimer le paramètre etudiant_id et filtrer par l'identifiant
  de la session (WHERE etudiant_id = ?) ; ajouter un test de non-régression.
Statut : corrigé, vérifié par le test « Amina ne voit que ses notes ».
```

## Pour aller plus loin

- Ajoutez une fonction `supprimer_commentaire(sid, commentaire_id, formulaire)` qui n'autorise que l'auteur ou un administrateur, avec jeton CSRF, et écrivez ses tests (cas autorisés **et** refusés).
- Remplacez le compteur `ECHECS` par le `LimiteurEssais` du module 3 avec fenêtre de temps.
- Écrivez la CSP et les en-têtes de sécurité de MiniNotes, et vérifiez-les avec l'auditeur du module 5.
- Appliquez la grille de relecture de ce mini-projet à l'un de vos propres projets.

## À retenir

- Un audit commence par un cadre écrit : autorisation, périmètre, méthodes, données fictives.
- La relecture de code suit une grille : entrées, requêtes, sorties HTML, authentification, sessions, contrôle d'accès, configuration, journalisation.
- Chaque constat est classé, localisé, évalué et accompagné d'une recommandation.
- Les corrections sont prouvées par des tests qui rejouent les cas et vérifient aussi les usages légitimes.
- Le rapport s'adresse à la fois aux décideurs (synthèse) et aux équipes techniques (fiches détaillées).
"""

QUIZ_M3 = [
    ("single", "Pourquoi SHA-256 seul est-il inadapté au stockage des mots de passe ?", None,
     ["Parce qu'il est réversible", "Parce qu'il est trop rapide et, sans sel, donne la même empreinte pour deux mots de passe identiques",
      "Parce qu'il produit des empreintes trop longues", "Parce qu'il n'existe pas en Python"], [1],
     "SHA-256 n'est pas réversible, mais sa rapidité permet d'essayer des milliards de mots de passe, et sans sel les doublons se voient et les tables précalculées fonctionnent. On utilise une fonction lente et salée."),
    ("multiple", "Quelles fonctions conviennent au hachage des mots de passe ?", None,
     ["Argon2id", "hashlib.scrypt", "MD5", "hashlib.pbkdf2_hmac avec un grand nombre d'itérations"], [0, 1, 3],
     "Argon2id, scrypt et PBKDF2 sont des fonctions de dérivation volontairement coûteuses, prévues pour les mots de passe. MD5 est rapide et cassé : il ne doit jamais servir à cet usage."),
    ("true_false", "Le sel d'un mot de passe doit être gardé secret, sinon il ne sert à rien.", None,
     ["Vrai", "Faux"], [1],
     "Le sel est stocké avec l'empreinte et n'a pas besoin d'être secret : il rend chaque empreinte unique, ce qui empêche les tables précalculées et oblige à attaquer chaque compte séparément."),
    ("single", "Pourquoi comparer les empreintes avec hmac.compare_digest plutôt qu'avec == ?", None,
     ["Parce que == ne fonctionne pas sur les chaînes hexadécimales", "Pour que la durée de comparaison ne révèle pas la position de la première différence",
      "Pour chiffrer le résultat", "Parce que compare_digest est plus rapide"], [1],
     "== peut s'arrêter au premier caractère différent ; la durée renseigne alors sur la partie correcte. compare_digest prend un temps indépendant du contenu comparé."),
    ("single", "Qu'est-ce que la fixation de session ?", None,
     ["Une session qui n'expire jamais", "Le fait d'imposer à la victime un identifiant connu, que le serveur conserve après la connexion",
      "Le stockage de la session dans un fichier", "Une erreur de fuseau horaire sur l'expiration"], [1],
     "Si le serveur garde le même identifiant au moment de la connexion, un identifiant imposé et connu d'un tiers devient une session authentifiée. On régénère donc l'identifiant à chaque connexion."),
    ("multiple", "Quels attributs protègent un cookie de session ?", None,
     ["HttpOnly", "Secure", "SameSite=Lax", "Domain=exemple.fr"], [0, 1, 2],
     "HttpOnly le rend illisible par le JavaScript, Secure le réserve au HTTPS, SameSite limite son envoi intersite. Domain l'étend au contraire à tous les sous-domaines."),
    ("single", "Que faut-il faire lors de la déconnexion ?", None,
     ["Effacer seulement le cookie dans le navigateur", "Supprimer la session côté serveur (et effacer le cookie)",
      "Changer le mot de passe de l'utilisateur", "Rien, la session expirera"], [1],
     "Effacer le cookie ne suffit pas : un identifiant copié resterait valable. La session doit être détruite dans le magasin du serveur."),
    ("single", "Quel message d'erreur de connexion évite l'énumération des comptes ?", None,
     ["« Aucun compte avec cet email »", "« Mot de passe incorrect »", "« Email ou mot de passe incorrect »", "« Compte bloqué pour cet email inconnu »"], [2],
     "Un message identique dans tous les cas ne révèle pas si l'email est inscrit. Les autres messages permettent de dresser la liste des comptes existants."),
    ("true_false", "Bloquer définitivement un compte après trois échecs de connexion est la meilleure protection contre les essais en masse.", None,
     ["Vrai", "Faux"], [1],
     "Un blocage définitif permet à n'importe qui de bloquer le compte d'un autre (déni de service). On préfère un blocage temporaire, éventuellement progressif, combiné par compte et par IP."),
    ("single", "Comment stocker un jeton de réinitialisation de mot de passe ?", None,
     ["En clair, pour pouvoir le renvoyer si besoin", "Chiffré avec la même clé que les sessions",
      "Sous forme d'empreinte, avec une expiration et un indicateur d'usage unique", "Dans l'URL de la page d'accueil"], [2],
     "Seule l'empreinte est stockée : une fuite de la base ne donne pas de lien utilisable. L'expiration courte et l'usage unique limitent la fenêtre d'abus."),
]

QUIZ_M4 = [
    ("single", "Qu'est-ce qu'une faille IDOR ?", None,
     ["Une injection dans un identifiant SQL", "L'accès à un objet d'un autre utilisateur en changeant simplement son identifiant",
      "Un identifiant de session trop court", "Un défaut d'encodage HTML"], [1],
     "Insecure Direct Object Reference : l'application renvoie l'objet demandé sans vérifier qu'il appartient à l'utilisateur connecté. Changer /factures/1 en /factures/2 suffit."),
    ("single", "Quelle requête corrige l'IDOR sur les factures ?", None,
     ["SELECT * FROM factures WHERE id = ?", "SELECT * FROM factures WHERE id = ? AND proprietaire_id = ? (id tiré de la session)",
      "SELECT * FROM factures WHERE id = ? AND proprietaire_id = ? (id tiré d'un paramètre de l'URL)", "SELECT * FROM factures LIMIT 1"], [1],
     "Le filtre par propriétaire doit utiliser l'identité de la session, que le client ne contrôle pas. Un proprietaire_id venu de l'URL serait aussi falsifiable que l'identifiant de la facture."),
    ("true_false", "Utiliser des UUID au lieu d'entiers comme identifiants dispense de vérifier le propriétaire d'un objet.", None,
     ["Vrai", "Faux"], [1],
     "Un UUID est plus difficile à deviner, mais il finit par circuler (lien partagé, journal, historique). La vérification d'appartenance côté serveur reste indispensable."),
    ("multiple", "Quelles pratiques relèvent d'un bon contrôle d'accès ?", None,
     ["Refuser par défaut tout rôle inconnu", "Masquer le bouton d'administration dans l'interface comme seule protection",
      "Centraliser les vérifications dans un décorateur ou un middleware", "Tester chaque route avec un utilisateur non autorisé"], [0, 2, 3],
     "Refus par défaut, centralisation et tests sont les piliers du contrôle d'accès. Masquer un bouton n'empêche pas d'envoyer la requête directement : ce n'est pas un contrôle."),
    ("single", "Que donne base64.b64decode(\"YW1pbmE6YXplcnR5\") ?", None,
     ["Une erreur : il faut la clé", "b'amina:azerty'", "Une empreinte SHA-256", "Une chaîne chiffrée"], [1],
     "Base64 est un encodage, pas un chiffrement : n'importe qui le décode sans clé. Il ne protège donc aucune donnée."),
    ("single", "Quel module Python utiliser pour générer un jeton de sécurité ?", None,
     ["random", "secrets", "time", "uuid avec uuid1()"], [1],
     "secrets s'appuie sur le générateur cryptographique du système. random est déterministe et prévisible ; uuid1 dérive de l'heure et de l'adresse de la machine."),
    ("single", "Que garantit une signature HMAC ajoutée à une valeur confiée au client ?", None,
     ["Que la valeur est illisible", "Que la valeur n'a pas été modifiée et provient du détenteur de la clé",
      "Que la valeur sera supprimée après usage", "Que le client est authentifié"], [1],
     "Le HMAC garantit l'intégrité et l'origine : sans la clé, impossible de produire une signature valide pour une valeur modifiée. La valeur reste lisible : ce n'est pas un chiffrement."),
    ("multiple", "Quelles mesures empêchent l'affectation de masse lors d'une mise à jour de profil ?", None,
     ["Une liste d'autorisation des champs modifiables", "Copier tous les champs reçus avec dict.update",
      "Un schéma de validation (Pydantic, Zod…) décrivant les champs attendus", "Renommer le champ role en r"], [0, 2],
     "Seuls les champs explicitement prévus doivent être acceptés : liste d'autorisation ou schéma de validation. Copier tout le dictionnaire est la faille elle-même ; renommer un champ n'est que de l'obscurité."),
    ("single", "Pourquoi le test « images.exemple.fr » in url est-il insuffisant contre la SSRF ?", None,
     ["Parce que in est sensible à la casse", "Parce que https://images.exemple.fr.autre.example/ contient aussi cette chaîne",
      "Parce que les URL ne peuvent pas contenir de points", "Parce que la SSRF ne concerne que les adresses IP"], [1],
     "Une sous-chaîne peut apparaître dans un hôte contrôlé par un tiers. Il faut analyser l'URL et comparer le nom d'hôte exact à une liste d'autorisation."),
    ("single", "Quelle alternative à pickle.loads pour lire des préférences envoyées par un client ?", None,
     ["yaml.load avec un chargeur complet", "eval", "json.loads suivi d'une validation de la forme attendue", "marshal.loads"], [2],
     "JSON ne transporte que des données, sans exécuter de code ; la validation vérifie ensuite les clés et valeurs. pickle, eval et les chargeurs YAML complets peuvent exécuter du code ; marshal n'est pas prévu pour des données non fiables."),
]

QUIZ_M5 = [
    ("single", "Quel en-tête impose au navigateur d'utiliser HTTPS pour les visites suivantes ?", None,
     ["Content-Security-Policy", "Strict-Transport-Security", "X-Content-Type-Options", "Referrer-Policy"], [1],
     "Strict-Transport-Security (HSTS) indique au navigateur de n'utiliser que HTTPS pendant max-age secondes. Les autres en-têtes gèrent les sources de contenu, le type MIME et le référent."),
    ("single", "Quelle directive CSP protège contre le détournement de clic (clickjacking) ?", None,
     ["script-src 'self'", "object-src 'none'", "frame-ancestors 'none'", "img-src *"], [2],
     "frame-ancestors indique quelles pages peuvent afficher le site dans un cadre ; 'none' l'interdit totalement. C'est le remplaçant moderne de X-Frame-Options."),
    ("true_false", "Il est recommandé de déployer une nouvelle CSP d'abord en mode Content-Security-Policy-Report-Only.", None,
     ["Vrai", "Faux"], [0],
     "Le mode Report-Only signale les violations sans rien bloquer : on repère ce que la politique casserait, on corrige le site, puis on passe à l'en-tête bloquant."),
    ("single", "Que fait la commande npm audit ?", None,
     ["Elle chiffre le dossier node_modules", "Elle compare les versions installées aux avis de sécurité connus",
      "Elle teste l'application en production", "Elle supprime les dépendances inutilisées"], [1],
     "npm audit analyse l'arbre des dépendances (via le fichier de verrouillage) et signale les versions concernées par des vulnérabilités publiées, avec les corrections disponibles."),
    ("single", "Pourquoi utiliser npm audit fix --force avec prudence ?", None,
     ["Parce qu'il désinstalle npm", "Parce qu'il peut installer des versions majeures incompatibles",
      "Parce qu'il envoie le code source à un tiers", "Parce qu'il désactive le fichier de verrouillage"], [1],
     "--force accepte des mises à jour majeures qui peuvent casser l'application. On analyse le rapport et on teste après chaque mise à jour importante."),
    ("multiple", "Quelles informations ne doivent jamais figurer dans un journal ?", None,
     ["Les mots de passe, même erronés", "Les identifiants de session et jetons", "L'horodatage de l'événement", "Le type d'événement (connexion échouée)"], [0, 1],
     "Mots de passe et jetons donneraient accès aux comptes à quiconque lit les journaux. L'horodatage et le type d'événement sont au contraire indispensables à l'analyse."),
    ("single", "À quoi sert l'attribut integrity d'une balise script (SRI) ?", None,
     ["À chiffrer le script", "À empêcher l'exécution d'un script dont l'empreinte ne correspond pas à celle attendue",
      "À accélérer le chargement", "À masquer le code source"], [1],
     "Le navigateur calcule l'empreinte du fichier reçu et refuse de l'exécuter si elle diffère de la valeur de l'attribut integrity : une modification sur le CDN est bloquée."),
    ("single", "Comment éviter l'injection dans les journaux ?", None,
     ["En écrivant les journaux en majuscules", "En neutralisant les retours à la ligne et caractères de contrôle des valeurs journalisées",
      "En désactivant la journalisation", "En chiffrant chaque ligne avec Base64"], [1],
     "Un retour à la ligne dans une saisie permettrait de fabriquer une fausse ligne. Le remplacer par \\n (ou utiliser un format structuré comme JSON) garde chaque événement sur une seule entrée."),
    ("multiple", "Que doit contenir le cadre écrit d'un audit de sécurité ?", None,
     ["L'autorisation écrite du propriétaire", "Le périmètre et les exclusions", "Les méthodes autorisées et les contacts en cas d'incident", "La liste des mots de passe des utilisateurs"], [0, 1, 2],
     "Autorisation, périmètre, méthodes et contacts encadrent légalement et pratiquement l'audit. L'auditeur n'a jamais besoin des mots de passe des utilisateurs, et ne doit pas les recevoir."),
    ("true_false", "Découvrir par hasard une faille sur un site tiers autorise à la tester davantage pour la confirmer avant de la signaler.", None,
     ["Vrai", "Faux"], [1],
     "Sans autorisation, tout test supplémentaire peut constituer une infraction. On s'arrête et on signale par le canal prévu (security.txt, programme de divulgation)."),
]
