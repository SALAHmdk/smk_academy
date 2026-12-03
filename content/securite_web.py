"""Contenu de la formation « Sécurité web » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content securite_web`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Orientation strictement défensive : chaque faille est montrée dans une application fictive
locale (Python + sqlite3 en mémoire, ou Node.js), immédiatement suivie de sa correction et
d'une démonstration que la correction bloque le cas. Chaque bloc suivi d'un bloc ```text a été
exécuté (scripts/check_code_blocks.py) : la sortie affichée est la sortie réelle.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("securite_web_m3_m5", _Path(__file__).with_name("securite_web_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "securite-web",
    "title": "Sécurité web",
    "subtitle": "Les vulnérabilités du Top 10 OWASP et leurs défenses.",
    "description": (
        "Apprenez à reconnaître et à corriger les failles les plus courantes des applications web dans "
        "votre propre code : injections, XSS, CSRF, authentification, sessions, contrôle d'accès et "
        "mauvaises configurations. Chaque vulnérabilité est montrée dans une petite application fictive "
        "en Python ou en JavaScript, immédiatement suivie de sa correction et d'une preuve que la "
        "correction fonctionne. La formation se termine par une méthode d'audit (relecture de code, "
        "en-têtes de sécurité, dépendances, journalisation) dans un cadre légal clairement posé."
    ),
    "category": "Cybersécurité",
    "category_slug": "cybersecurite",
    "topic": "Sécurité web",
    "cover_label": "Sec",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Comprendre injections, XSS et CSRF",
        "Sécuriser l'authentification",
        "Auditer une application",
    ],
    "prerequisites": [
        "HTML et CSS",
        "Notions de programmation",
    ],
    "status": "published",
    "is_premium": False,
    "position": 49,
}

# ---------------------------------------------------------------------------
# Module 1 — Fondamentaux et injections
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Pourquoi la sécurité web vous concerne

Une application web reçoit des requêtes de n'importe qui, depuis n'importe où, à toute heure. Parmi ces requêtes, certaines sont envoyées par des personnes qui cherchent à lire des données qui ne leur appartiennent pas, à agir au nom d'un autre utilisateur ou à détourner le serveur. La sécurité n'est donc pas une option ajoutée à la fin d'un projet : c'est une **qualité du code**, au même titre que la justesse ou la lisibilité.

Cette formation adopte un point de vue **défensif** : vous apprenez à repérer les failles dans **votre propre code** et à les corriger. Chaque vulnérabilité est présentée dans une petite application fictive qui tourne sur votre machine (Python avec une base SQLite en mémoire, ou Node.js), puis corrigée, puis testée pour prouver que la correction fonctionne.

> Tester la sécurité d'un système qui ne vous appartient pas, sans **autorisation écrite** de son propriétaire, est illégal dans la plupart des pays (en France, articles 323-1 et suivants du Code pénal). Les exercices de cette formation se font uniquement sur du code que vous écrivez et exécutez vous-même. Le cadre légal d'un audit est détaillé au module 5.

## Le Top 10 OWASP

L'**OWASP** (*Open Worldwide Application Security Project*) est une fondation à but non lucratif qui publie des ressources libres sur la sécurité applicative. Son document le plus connu, le **Top 10 OWASP**, classe les catégories de risques les plus fréquentes dans les applications web. Il sert de langage commun entre développeurs, auditeurs et responsables sécurité.

L'édition 2021 comporte les dix catégories suivantes :

| Code | Catégorie (nom officiel) | En français | Où dans la formation |
|---|---|---|---|
| A01:2021 | Broken Access Control | Contrôle d'accès défaillant | Module 4 |
| A02:2021 | Cryptographic Failures | Défaillances cryptographiques | Modules 3 et 4 |
| A03:2021 | Injection | Injection (SQL, commandes, XSS…) | Modules 1 et 2 |
| A04:2021 | Insecure Design | Conception non sécurisée | Tout au long |
| A05:2021 | Security Misconfiguration | Mauvaise configuration de sécurité | Modules 4 et 5 |
| A06:2021 | Vulnerable and Outdated Components | Composants vulnérables et obsolètes | Module 5 |
| A07:2021 | Identification and Authentication Failures | Défauts d'identification et d'authentification | Module 3 |
| A08:2021 | Software and Data Integrity Failures | Défauts d'intégrité des logiciels et des données | Modules 4 et 5 |
| A09:2021 | Security Logging and Monitoring Failures | Défauts de journalisation et de surveillance | Module 5 |
| A10:2021 | Server-Side Request Forgery (SSRF) | Falsification de requêtes côté serveur | Module 4 |

Dans l'édition 2021, le **Cross-Site Scripting (XSS)** est rangé dans la catégorie Injection. L'OWASP publie régulièrement de nouvelles éditions qui réorganisent les catégories : une édition 2025 a été publiée. Consultez toujours la liste à jour sur le site officiel de l'OWASP ; les **noms** des risques changent peu, leurs **numéros** davantage. Dans la suite, nous désignons les catégories par leur nom.

Le Top 10 est un document de **sensibilisation**, pas une liste exhaustive : une application qui « coche » les dix catégories n'est pas pour autant sûre. Pour une vérification plus systématique, l'OWASP publie aussi l'**ASVS** (*Application Security Verification Standard*), une liste d'exigences vérifiables.

## Quatre principes qui reviennent partout

1. **Ne jamais faire confiance aux entrées.** Tout ce qui vient du client (formulaires, paramètres d'URL, en-têtes, cookies, fichiers, JSON) peut avoir été fabriqué à la main. La validation côté navigateur améliore le confort, jamais la sécurité.
2. **Moindre privilège.** Chaque composant (utilisateur, compte de base de données, processus) n'a que les droits strictement nécessaires.
3. **Défense en profondeur.** On empile plusieurs protections indépendantes (requêtes paramétrées *et* compte SQL limité *et* journalisation) pour qu'une erreur isolée ne suffise pas.
4. **Refus par défaut.** Ce qui n'est pas explicitement autorisé est interdit : on liste ce qui est permis (*liste d'autorisation*, en anglais *allowlist*) plutôt que ce qui est interdit (*liste de blocage*, *denylist*).

## Exemple 1 — Valider par liste d'autorisation

Un pseudonyme ne devrait contenir que des lettres minuscules, des chiffres et le tiret bas, entre 3 et 20 caractères. Plutôt que de chercher les caractères « dangereux » (on en oublie toujours), on décrit précisément ce qui est **accepté** :

```python
import re

MOTIF_PSEUDO = re.compile(r"[a-z0-9_]{3,20}")

def valider_pseudo(pseudo: str) -> bool:
    return MOTIF_PSEUDO.fullmatch(pseudo) is not None

for essai in ["amina_92", "AB", "lucas; DROP", "sofia" * 5]:
    print(f"{essai!r:30} -> {valider_pseudo(essai)}")
```

```text
'amina_92'                     -> True
'AB'                           -> False
'lucas; DROP'                  -> False
'sofiasofiasofiasofiasofia'    -> False
```

`fullmatch` impose que **toute** la chaîne corresponde au motif ; `match` ou `search` accepteraient une chaîne qui *commence* ou *contient* un morceau valide.

> La validation réduit la surface d'attaque mais ne remplace pas les défenses propres à chaque contexte (requêtes paramétrées pour SQL, échappement pour HTML). Un nom de famille comme « O'Connor » est légitime et contient une apostrophe : le code doit le traiter correctement, pas le refuser.

## Exemple 2 — Ne jamais faire confiance au client

Voici une boutique fictive dont le panier est envoyé en JSON par le navigateur. La version vulnérable utilise le prix transmis par le client ; or n'importe qui peut modifier ce prix avec les outils de développement du navigateur.

```python
CATALOGUE = {"python": 0, "excel": 49, "docker": 39}

def total_vulnerable(panier):
    # Faille : le prix vient du navigateur.
    return sum(ligne["prix"] * ligne["quantite"] for ligne in panier)

def total_corrige(panier):
    total = 0
    for ligne in panier:
        produit, quantite = ligne["produit"], ligne["quantite"]
        if produit not in CATALOGUE:
            raise ValueError(f"produit inconnu : {produit}")
        if not isinstance(quantite, int) or not 1 <= quantite <= 10:
            raise ValueError("quantité invalide")
        total += CATALOGUE[produit] * quantite   # prix lu côté serveur
    return total

panier_modifie = [{"produit": "excel", "prix": 1, "quantite": 2}]
print("Version vulnérable :", total_vulnerable(panier_modifie))
print("Version corrigée   :", total_corrige(panier_modifie))

try:
    total_corrige([{"produit": "excel", "prix": 49, "quantite": -3}])
except ValueError as e:
    print("Refusé :", e)
```

```text
Version vulnérable : 2
Version corrigée   : 98
Refusé : quantité invalide
```

La correction applique les quatre principes : le serveur ignore le prix reçu (pas de confiance), il n'accepte que des produits connus (liste d'autorisation) et des quantités bornées (refus par défaut). Ce type de faille relève de la **conception non sécurisée** : aucun outil automatique ne la détecte, seule une relecture attentive de la logique métier le peut.

## Modéliser les menaces

Avant d'écrire du code, posez-vous quatre questions simples (inspirées des démarches de *threat modeling*) :

| Question | Exemple pour une plateforme de cours |
|---|---|
| Que construisons-nous ? | Comptes étudiants, inscriptions, notes, paiements |
| Qu'est-ce qui peut mal tourner ? | Un étudiant modifie sa note, lit la copie d'un autre, paie 1 € |
| Que faisons-nous contre cela ? | Notes calculées côté serveur, contrôle d'accès, prix lus en base |
| Avons-nous bien travaillé ? | Relecture de code, tests de sécurité automatisés |

## À retenir

- La sécurité web est une qualité du code ; cette formation l'aborde de façon défensive, sur votre propre code.
- Le **Top 10 OWASP** (édition 2021 ici) classe les risques les plus fréquents ; il sensibilise mais n'est pas exhaustif.
- Toute donnée venant du client peut être falsifiée : le serveur revalide tout.
- Préférez les **listes d'autorisation** aux listes de blocage, et le **refus par défaut**.
- Moindre privilège et défense en profondeur limitent l'impact d'une erreur.
- Tester un système sans autorisation écrite de son propriétaire est illégal.

## Exercices

### Exercice 1 — Code postal

Écrivez `valider_code_postal(cp)` qui accepte exactement cinq chiffres (format français), et testez-la sur `"75011"`, `"7501"`, `"75011 "` et `"75O11"` (avec la lettre O).

```solution-python
import re

def valider_code_postal(cp: str) -> bool:
    return re.fullmatch(r"[0-9]{5}", cp) is not None

for cp in ["75011", "7501", "75011 ", "75O11"]:
    print(repr(cp), valider_code_postal(cp))
# '75011' True, puis False pour les trois autres (longueur, espace final, lettre O).
```

### Exercice 2 — Identifier les entrées

Une page de profil affiche `https://academie.exemple.fr/profil?id=12` et envoie un formulaire contenant le champ caché `role=etudiant`. Listez toutes les données que le serveur doit considérer comme non fiables.

```solution-text
Tout ce qui vient de la requête : le paramètre d'URL id, le champ caché role (un champ
caché se modifie aussi facilement qu'un champ visible), les autres champs du formulaire,
les cookies, les en-têtes (User-Agent, Referer…) et le corps JSON éventuel.
Le serveur ne doit notamment jamais déduire le rôle d'un champ envoyé par le client :
il le lit dans sa propre base, à partir de l'utilisateur authentifié.
```

### Exercice 3 — Classer des défauts

Associez chaque situation à une catégorie du Top 10 OWASP (par son nom) : (a) une bibliothèque utilisée n'est plus mise à jour depuis des années et a une faille publiée ; (b) un étudiant ouvre la facture d'un autre en changeant un numéro dans l'URL ; (c) les mots de passe sont stockés en clair.

```solution-text
(a) Composants vulnérables et obsolètes (Vulnerable and Outdated Components).
(b) Contrôle d'accès défaillant (Broken Access Control).
(c) Défaillances cryptographiques (Cryptographic Failures) ; on peut aussi y voir un défaut
    d'authentification, mais le stockage en clair relève d'abord de la protection des données.
```
"""

M1_L2 = r"""
## Qu'est-ce qu'une injection ?

Une **injection** se produit quand une donnée fournie par l'utilisateur est insérée dans un texte qui sera **interprété comme du code** : une requête SQL, une commande système, une page HTML. Si la donnée contient des caractères qui ont un sens pour l'interpréteur (une apostrophe en SQL, un chevron en HTML), elle peut **changer la structure** de la requête au lieu d'en rester une simple valeur.

Le cas le plus connu est l'**injection SQL**. Sa cause est toujours la même : construire une requête par **concaténation** de texte.

## L'application fictive

Toute la leçon utilise une base SQLite en mémoire : elle disparaît à la fin du programme et ne touche à rien sur votre machine.

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE comptes (id INTEGER PRIMARY KEY, email TEXT UNIQUE, nom TEXT, role TEXT);
INSERT INTO comptes (email, nom, role) VALUES
  ('amina@exemple.fr', 'Benali', 'etudiant'),
  ('lucas@exemple.fr', 'Martin', 'etudiant'),
  ('admin@exemple.fr', 'Admin', 'admin');
''')

def chercher_vulnerable(email):
    requete = f"SELECT id, email, role FROM comptes WHERE email = '{email}'"
    return con.execute(requete).fetchall()

print(chercher_vulnerable("amina@exemple.fr"))
print(chercher_vulnerable("x' OR '1'='1"))
```

```text
[(1, 'amina@exemple.fr', 'etudiant')]
[(1, 'amina@exemple.fr', 'etudiant'), (2, 'lucas@exemple.fr', 'etudiant'), (3, 'admin@exemple.fr', 'admin')]
```

Avec la deuxième saisie, la requête réellement exécutée devient :

```sql
SELECT id, email, role FROM comptes WHERE email = 'x' OR '1'='1'
```

L'apostrophe a **fermé** la chaîne SQL, et la suite de la saisie est devenue une condition toujours vraie : la fonction renvoie tous les comptes, y compris l'administrateur. Dans une page de connexion construite de la même façon, ce défaut permettrait d'ouvrir une session sans mot de passe.

## Le symptôme le plus courant : l'apostrophe

Vous n'avez pas besoin d'une saisie malveillante pour découvrir ce bug. Un client nommé O'Connor suffit :

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE comptes (id INTEGER PRIMARY KEY, nom TEXT)")
con.execute("INSERT INTO comptes (nom) VALUES ('Benali')")

def chercher_par_nom(nom):
    return con.execute(f"SELECT id FROM comptes WHERE nom = '{nom}'").fetchall()

try:
    chercher_par_nom("O'Connor")
except sqlite3.OperationalError as e:
    print("Erreur SQL :", e)
```

```text
Erreur SQL : near "Connor": syntax error
```

> Une erreur SQL déclenchée par une apostrophe dans un champ texte est un signal d'alarme : la requête est construite par concaténation. Corrigez la cause, pas le symptôme.

## La correction : les requêtes paramétrées

Une **requête paramétrée** (ou *requête préparée*) envoie séparément au moteur SQL le **texte de la requête**, avec des emplacements réservés, et les **valeurs**. Le moteur analyse la requête *avant* de recevoir les valeurs : quoi qu'elles contiennent, elles ne peuvent plus modifier sa structure.

En Python avec `sqlite3`, l'emplacement s'écrit `?` et les valeurs sont passées dans un tuple :

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE comptes (id INTEGER PRIMARY KEY, email TEXT UNIQUE, nom TEXT, role TEXT);
INSERT INTO comptes (email, nom, role) VALUES
  ('amina@exemple.fr', 'Benali', 'etudiant'),
  ('lucas@exemple.fr', 'Martin', 'etudiant'),
  ('connor@exemple.fr', 'O''Connor', 'etudiant');
''')

def chercher(email):
    return con.execute(
        "SELECT id, email, role FROM comptes WHERE email = ?", (email,)
    ).fetchall()

def chercher_par_nom(nom):
    return con.execute("SELECT id, nom FROM comptes WHERE nom = ?", (nom,)).fetchall()

print(chercher("amina@exemple.fr"))
print(chercher("x' OR '1'='1"))
print(chercher_par_nom("O'Connor"))
```

```text
[(1, 'amina@exemple.fr', 'etudiant')]
[]
[(3, "O'Connor")]
```

La saisie piégée est désormais cherchée **telle quelle** comme adresse email : aucun compte ne s'appelle ainsi, le résultat est vide. Et le nom légitime « O'Connor » fonctionne enfin.

Chaque langage a son équivalent : `$1, $2` avec PostgreSQL (bibliothèque `pg` de Node.js), `%s` avec certains pilotes Python (psycopg), `?` avec `better-sqlite3`, `:nom` avec les paramètres nommés. Les ORM (*Object-Relational Mapping*, bibliothèques qui traduisent des objets en requêtes, comme SQLAlchemy, Django ORM ou Prisma) paramètrent automatiquement… sauf dans leurs fonctions de « requête brute », où le même piège réapparaît.

> Attention : `con.execute("... WHERE email = '%s'" % email)` ou une f-string **ne sont pas** des requêtes paramétrées, même si la syntaxe y ressemble. Le paramétrage passe toujours par le second argument de `execute`.

## Ce qui ne peut pas être paramétré

Les paramètres remplacent des **valeurs**, jamais des **noms** (table, colonne) ni des mots-clés (`ASC`, `DESC`). Pour un tri choisi par l'utilisateur, utilisez une **liste d'autorisation** qui traduit le choix en un fragment SQL écrit par vous :

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE formations (id INTEGER PRIMARY KEY, titre TEXT, prix INTEGER);
INSERT INTO formations (titre, prix) VALUES ('Excel', 49), ('Python', 0), ('Docker', 39);
''')

TRIS = {"titre": "titre ASC", "prix": "prix ASC", "prix_desc": "prix DESC"}

def lister(tri):
    ordre = TRIS.get(tri, "titre ASC")   # valeur inconnue : tri par défaut
    return [t for (t,) in con.execute(f"SELECT titre FROM formations ORDER BY {ordre}")]

print(lister("prix_desc"))
print(lister("prix; DROP TABLE formations"))
```

```text
['Excel', 'Docker', 'Python']
['Docker', 'Excel', 'Python']
```

La f-string est ici sans danger, car `ordre` ne peut prendre que l'une des trois valeurs écrites dans le code.

## Le cas de LIKE

Dans une recherche `LIKE`, les caractères `%` et `_` sont des jokers. Même paramétrée, une saisie `%` renverra toutes les lignes. Ce n'est pas une injection (la structure de la requête ne change pas), mais cela peut produire des recherches coûteuses ; échappez ces jokers si nécessaire, avec la clause `ESCAPE`.

## Défense en profondeur côté base

- Le compte de base de données utilisé par l'application n'a **que** les droits nécessaires (pas de droit de supprimer des tables, pas d'accès aux autres bases).
- Les messages d'erreur SQL détaillés ne sont **jamais** renvoyés au navigateur : ils sont journalisés côté serveur (module 5).
- Certaines bases, comme PostgreSQL, proposent une sécurité au niveau des lignes (*Row Level Security*) qui limite ce qu'une requête peut voir, même en cas d'erreur dans l'application.

## À retenir

- Une injection survient quand une donnée est concaténée dans un texte interprété comme du code.
- La défense contre l'injection SQL est la **requête paramétrée** : texte et valeurs voyagent séparément.
- Une f-string ou l'opérateur `%` dans la requête ne sont pas des paramètres.
- Les noms de colonnes et l'ordre de tri passent par une liste d'autorisation.
- Un compte SQL aux droits limités et des erreurs non affichées réduisent l'impact d'un oubli.

## Exercices

### Exercice 1 — Corriger une insertion

Cette fonction enregistre un commentaire. Réécrivez-la avec une requête paramétrée et montrez qu'un commentaire contenant une apostrophe est enregistré correctement.

```python
def ajouter_commentaire(con, auteur, texte):
    con.execute(f"INSERT INTO commentaires (auteur, texte) VALUES ('{auteur}', '{texte}')")
```

```solution-python
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE commentaires (id INTEGER PRIMARY KEY, auteur TEXT, texte TEXT)")

def ajouter_commentaire(con, auteur, texte):
    con.execute("INSERT INTO commentaires (auteur, texte) VALUES (?, ?)", (auteur, texte))

ajouter_commentaire(con, "Amina", "C'est clair, merci !")
print(con.execute("SELECT auteur, texte FROM commentaires").fetchall())
# [('Amina', "C'est clair, merci !")]
```

### Exercice 2 — Filtre de colonne

Une API permet de filtrer les formations sur une colonne choisie : `filtrer(colonne, valeur)`. Seules `titre` et `prix` sont autorisées. Écrivez la fonction de façon sûre.

```solution-python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript('''
CREATE TABLE formations (id INTEGER PRIMARY KEY, titre TEXT, prix INTEGER);
INSERT INTO formations (titre, prix) VALUES ('Excel', 49), ('Python', 0);
''')

COLONNES = {"titre", "prix"}

def filtrer(colonne, valeur):
    if colonne not in COLONNES:            # nom : liste d'autorisation
        raise ValueError("colonne non autorisée")
    return con.execute(f"SELECT titre FROM formations WHERE {colonne} = ?",
                       (valeur,)).fetchall()   # valeur : paramètre

print(filtrer("prix", 0))   # [('Python',)]
```

### Exercice 3 — Vrai ou faux ?

« Échapper les apostrophes en les doublant (`'` devient `''`) suffit à empêcher toute injection SQL. » Justifiez.

```solution-text
Faux en pratique. L'échappement manuel dépend du moteur, du jeu de caractères et du
contexte (une valeur numérique non entourée d'apostrophes n'a rien à échapper), et un
seul oubli suffit. La requête paramétrée supprime le problème à la source : la valeur
n'est jamais analysée comme du SQL. L'échappement manuel est à proscrire.
```
"""

M1_L3 = r"""
## L'injection ne concerne pas que SQL

Le mécanisme vu à la leçon précédente s'applique à **tout interpréteur** qui reçoit un texte construit à partir d'une saisie : l'interpréteur de commandes du système (le *shell*), le système de fichiers (les chemins), l'interpréteur Python lui-même (`eval`), les moteurs de modèles HTML, les annuaires LDAP… Cette leçon traite les trois premiers cas, les plus fréquents dans une application web.

## Injection de commandes système

Une application fictive d'administration propose de vérifier un serveur par son nom. La version vulnérable construit une ligne de commande et la confie au shell avec `shell=True`. Pour que l'exemple reste inoffensif, la commande lancée est simplement `echo`.

```python
import subprocess

def verifier_vulnerable(hote):
    commande = f"echo Vérification de {hote}"
    resultat = subprocess.run(commande, shell=True, capture_output=True, text=True)
    return resultat.stdout.strip()

print(verifier_vulnerable("serveur-01"))
print("---")
print(verifier_vulnerable("serveur-01; echo COMMANDE INJECTÉE"))
```

```text
Vérification de serveur-01
---
Vérification de serveur-01
COMMANDE INJECTÉE
```

Le point-virgule est un séparateur pour le shell : une **seconde commande** a été exécutée. Dans une vraie application, cette seconde commande aurait les droits du serveur web.

## La correction : pas de shell, des arguments séparés, une validation

1. **Évitez de lancer un programme externe** quand une bibliothèque fait le travail (par exemple `socket` ou `urllib` plutôt que `ping` ou `curl`).
2. Si c'est indispensable, passez une **liste d'arguments** sans `shell=True` : le programme reçoit chaque argument tel quel, aucun caractère n'est interprété.
3. Validez la saisie par **liste d'autorisation**.

```python
import re
import subprocess

MOTIF_HOTE = re.compile(r"[a-z0-9-]{1,63}")

def verifier_corrige(hote):
    if not MOTIF_HOTE.fullmatch(hote):
        return "Refusé : nom d'hôte invalide"
    resultat = subprocess.run(["echo", "Vérification de", hote],
                              capture_output=True, text=True)
    return resultat.stdout.strip()

print(verifier_corrige("serveur-01"))
print(verifier_corrige("serveur-01; echo COMMANDE INJECTÉE"))

# Même sans validation, la liste d'arguments neutralise le séparateur :
sortie = subprocess.run(["echo", "serveur-01; echo COMMANDE INJECTÉE"],
                        capture_output=True, text=True).stdout.strip()
print(sortie)
```

```text
Vérification de serveur-01
Refusé : nom d'hôte invalide
serveur-01; echo COMMANDE INJECTÉE
```

Sans shell, le texte complet est un **seul argument** affiché tel quel : le point-virgule n'a plus aucun sens particulier. En Node.js, la règle est la même : préférez `execFile` ou `spawn` avec un tableau d'arguments à `exec`, qui passe par un shell.

## Traversée de répertoires (*path traversal*)

Une fonction qui sert des fichiers à partir d'un nom fourni par l'utilisateur est exposée à la **traversée de répertoires** : la séquence `../` permet de remonter d'un dossier et d'atteindre un fichier situé hors du dossier prévu.

```python
import tempfile
from pathlib import Path

base = Path(tempfile.mkdtemp())
racine = base / "documents"
racine.mkdir()
(racine / "cours.txt").write_text("Support de cours")
(base / "config.txt").write_text("cle_api=valeur-fictive")

def lire_vulnerable(nom):
    return (racine / nom).read_text()

print(lire_vulnerable("cours.txt"))
print(lire_vulnerable("../config.txt"))
```

```text
Support de cours
cle_api=valeur-fictive
```

La correction **résout** le chemin final (`resolve()` supprime les `..` et suit les liens symboliques), puis vérifie qu'il se trouve bien **à l'intérieur** du dossier autorisé :

```python
import tempfile
from pathlib import Path

base = Path(tempfile.mkdtemp())
racine = base / "documents"
racine.mkdir()
(racine / "cours.txt").write_text("Support de cours")
(base / "config.txt").write_text("cle_api=valeur-fictive")

def lire_corrige(nom):
    chemin = (racine / nom).resolve()
    if not chemin.is_relative_to(racine.resolve()):
        raise PermissionError("accès refusé")
    return chemin.read_text()

print(lire_corrige("cours.txt"))
essais = {"relatif ../config.txt": "../config.txt",
          "chemin absolu": str(base / "config.txt")}
for libelle, nom in essais.items():
    try:
        lire_corrige(nom)
    except PermissionError as e:
        print(f"{libelle} : {e}")
```

```text
Support de cours
relatif ../config.txt : accès refusé
chemin absolu : accès refusé
```

Le second essai montre un piège supplémentaire : avec `pathlib`, joindre un **chemin absolu** remplace complètement la racine (`racine / "/etc/x"` vaut `/etc/x`). La vérification après `resolve()` bloque les deux cas.

> Mieux encore : ne laissez pas l'utilisateur choisir un nom de fichier. Stockez les fichiers sous un identifiant généré par le serveur et gardez le nom d'origine en base, pour l'affichage seulement.

## `eval` : ne jamais évaluer une saisie

`eval` exécute une chaîne comme du code Python (et `eval` ou `new Function` font de même en JavaScript). Une calculatrice écrite avec `eval` exécute donc **n'importe quel code**, pas seulement des opérations :

```python
def calculer_vulnerable(expression):
    return eval(expression)

print(calculer_vulnerable("2 + 3 * 4"))
print(calculer_vulnerable("__import__('os').getpid() > 0"))
```

```text
14
True
```

La seconde ligne a importé un module système : une saisie aurait pu lire des fichiers ou lancer des commandes. La correction n'est pas de « filtrer les mots dangereux », mais d'utiliser un **analyseur** qui n'accepte qu'une grammaire limitée. Le module standard `ast` transforme l'expression en arbre sans l'exécuter ; on n'évalue ensuite que les nœuds autorisés :

```python
import ast
import operator

OPERATEURS = {ast.Add: operator.add, ast.Sub: operator.sub,
              ast.Mult: operator.mul, ast.Div: operator.truediv}

def evaluer(noeud):
    if isinstance(noeud, ast.Constant) and type(noeud.value) in (int, float):
        return noeud.value
    if isinstance(noeud, ast.BinOp) and type(noeud.op) in OPERATEURS:
        return OPERATEURS[type(noeud.op)](evaluer(noeud.left), evaluer(noeud.right))
    raise ValueError("expression non autorisée")

def calculer(expression):
    return evaluer(ast.parse(expression, mode="eval").body)

print(calculer("2 + 3 * 4"))
try:
    calculer("__import__('os').getpid() > 0")
except ValueError as e:
    print("Refusé :", e)
```

```text
14
Refusé : expression non autorisée
```

Pour lire des données structurées, utilisez `json.loads` (ou `ast.literal_eval` pour des littéraux Python), jamais `eval`.

## Tableau récapitulatif

| Interpréteur | Construction dangereuse | Défense principale |
|---|---|---|
| SQL | f-string, concaténation | Requête paramétrée |
| Shell | `shell=True`, `exec` en Node.js | Liste d'arguments, pas de shell |
| Système de fichiers | `racine / nom_saisi` | `resolve()` + vérification d'appartenance, identifiants générés |
| Python / JavaScript | `eval`, `exec`, `new Function` | Analyseur dédié, `json.loads` |

## À retenir

- Toute construction de code par concaténation d'une saisie est une injection potentielle.
- Pour les commandes : bibliothèque native d'abord, sinon liste d'arguments sans shell, plus validation.
- Pour les fichiers : résoudre le chemin puis vérifier qu'il reste dans le dossier autorisé.
- Un chemin absolu joint avec `pathlib` remplace la racine : la vérification finale est indispensable.
- `eval` sur une saisie équivaut à donner l'exécution de code ; utilisez un analyseur ou `json.loads`.

## Exercices

### Exercice 1 — Repérer la faille

Quelle est la faille de cette fonction Node.js et comment la corriger ?

```js
import { exec } from "node:child_process";

function compresser(nomFichier) {
  exec("gzip " + nomFichier);
}
```

```solution-text
exec passe la chaîne à un shell : un nom de fichier contenant ; ou && ferait exécuter
une seconde commande (injection de commandes). Correction : execFile("gzip", [nomFichier])
qui passe un tableau d'arguments sans shell, après avoir vérifié que le nom de fichier
correspond à un motif autorisé et désigne un fichier du dossier prévu. Mieux encore :
utiliser le module node:zlib, qui compresse sans lancer de programme externe.
```

### Exercice 2 — Téléchargement sûr

Écrivez `chemin_sur(racine, nom)` qui renvoie le chemin résolu si `nom` désigne un fichier à l'intérieur de `racine`, et `None` sinon. Testez avec `"a/b.txt"`, `"../x"` et `"a/../../x"`.

```solution-python
import tempfile
from pathlib import Path

def chemin_sur(racine, nom):
    racine = Path(racine).resolve()
    chemin = (racine / nom).resolve()
    return chemin if chemin.is_relative_to(racine) else None

racine = tempfile.mkdtemp()
for nom in ["a/b.txt", "../x", "a/../../x"]:
    print(nom, "->", "accepté" if chemin_sur(racine, nom) else "refusé")
# a/b.txt -> accepté ; ../x -> refusé ; a/../../x -> refusé
```

### Exercice 3 — Étendre la calculatrice

Ajoutez à la calculatrice sûre le moins unaire (`-5 + 2`) sans autoriser autre chose.

```solution-python
import ast
import operator

OPERATEURS = {ast.Add: operator.add, ast.Sub: operator.sub,
              ast.Mult: operator.mul, ast.Div: operator.truediv}

def evaluer(n):
    if isinstance(n, ast.Constant) and type(n.value) in (int, float):
        return n.value
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
        return -evaluer(n.operand)
    if isinstance(n, ast.BinOp) and type(n.op) in OPERATEURS:
        return OPERATEURS[type(n.op)](evaluer(n.left), evaluer(n.right))
    raise ValueError("expression non autorisée")

print(evaluer(ast.parse("-5 + 2", mode="eval").body))   # -3
```
"""

# ---------------------------------------------------------------------------
# Module 2 — XSS et CSRF : le navigateur comme terrain d'attaque
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le Cross-Site Scripting (XSS)

Le **Cross-Site Scripting**, abrégé **XSS**, est une injection dans une **page HTML**. Une donnée fournie par un utilisateur est insérée dans la page sans précaution ; si elle contient des balises ou du JavaScript, le navigateur des **autres visiteurs** les interprète comme faisant partie de la page.

Pourquoi est-ce grave ? Le script injecté s'exécute avec les mêmes droits que le JavaScript légitime du site : il peut lire le contenu de la page, envoyer des requêtes au nom de l'utilisateur connecté, modifier l'affichage (faux formulaire de connexion), et lire les cookies qui ne sont pas protégés par l'attribut `HttpOnly` (module 3).

On distingue trois familles :

| Type | D'où vient la donnée | Exemple |
|---|---|---|
| **Réfléchi** (*reflected*) | De la requête, renvoyée immédiatement dans la réponse | Page de recherche « Résultats pour : … » |
| **Stocké** (*stored*) | De la base de données, après avoir été enregistrée | Commentaire, pseudonyme, message de forum |
| **Basé sur le DOM** (*DOM-based*) | Traité uniquement par le JavaScript de la page | Fragment `#…` de l'URL injecté avec `innerHTML` |

Le XSS stocké est souvent le plus dangereux : une seule saisie touche tous les visiteurs de la page.

## Un XSS réfléchi dans une application fictive

Voici une fonction Python qui génère la page de résultats d'une recherche. Pour la démonstration, nous utilisons comme saisie de test un simple élément `<script>` qui écrit dans la console : si cette balise se retrouve telle quelle dans la page, le navigateur l'exécutera.

```python
def page_vulnerable(recherche):
    return f"<p>Résultats pour : {recherche}</p>"

print(page_vulnerable("python"))
print(page_vulnerable('<script>console.log("injecté")</script>'))
```

```text
<p>Résultats pour : python</p>
<p>Résultats pour : <script>console.log("injecté")</script></p>
```

La seconde page contient une vraie balise `<script>` : la saisie est devenue du **code**.

## La correction : encoder à la sortie

La défense fondamentale est l'**encodage de sortie** (on dit aussi *échappement*) : on remplace les caractères qui ont un sens en HTML par leurs **entités** (`<` devient `&lt;`, `>` devient `&gt;`, `&` devient `&amp;`, `"` devient `&quot;`, `'` devient `&#x27;`). Le navigateur les affiche alors comme du texte au lieu de les interpréter.

En Python, la bibliothèque standard fournit `html.escape` :

```python
import html

def page_corrigee(recherche):
    return f"<p>Résultats pour : {html.escape(recherche)}</p>"

print(page_corrigee("python"))
print(page_corrigee('<script>console.log("injecté")</script>'))
print(page_corrigee("Tom & Jerry"))
```

```text
<p>Résultats pour : python</p>
<p>Résultats pour : &lt;script&gt;console.log(&quot;injecté&quot;)&lt;/script&gt;</p>
<p>Résultats pour : Tom &amp; Jerry</p>
```

L'utilisateur voit exactement ce qu'il a tapé, chevrons compris, mais rien n'est exécuté. Le dernier exemple montre que l'encodage n'est pas seulement une question de sécurité : sans lui, un `&` isolé peut aussi produire un affichage incorrect.

## Un XSS stocké, puis corrigé

Le XSS stocké suit le même principe, avec une base de données entre la saisie et l'affichage. La règle importante : on **stocke la donnée brute** et on **encode au moment de l'affichage**, selon le contexte de sortie. Encoder à l'entrée abîme les données (un export CSV ou une API JSON afficheraient `&lt;`) et ne protège pas les autres contextes.

```python
import html
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE commentaires (auteur TEXT, texte TEXT)")
con.execute("INSERT INTO commentaires VALUES (?, ?)", ("Amina", "Très clair, merci !"))
con.execute("INSERT INTO commentaires VALUES (?, ?)",
            ("Visiteur", '<img src="x" onerror="console.log(1)">'))

def afficher(encoder):
    e = html.escape if encoder else (lambda s: s)
    for auteur, texte in con.execute("SELECT auteur, texte FROM commentaires"):
        print(f"<li><b>{e(auteur)}</b> : {e(texte)}</li>")

print("Vulnérable :")
afficher(encoder=False)
print("Corrigé :")
afficher(encoder=True)
```

```text
Vulnérable :
<li><b>Amina</b> : Très clair, merci !</li>
<li><b>Visiteur</b> : <img src="x" onerror="console.log(1)"></li>
Corrigé :
<li><b>Amina</b> : Très clair, merci !</li>
<li><b>Visiteur</b> : &lt;img src=&quot;x&quot; onerror=&quot;console.log(1)&quot;&gt;</li>
```

Remarquez que la saisie de test n'utilise même pas `<script>` : un attribut de gestion d'événement (`onerror`, `onload`, `onclick`…) suffit. C'est pourquoi les listes de blocage (« refuser le mot script ») échouent toujours.

## Le même réflexe en JavaScript (Node.js)

Côté serveur Node.js sans moteur de modèles, écrivez (ou importez) une fonction d'encodage et appliquez-la à **chaque** valeur insérée :

```js
function echapperHtml(texte) {
  return String(texte)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#x27;");
}

const pseudo = "<b>Lucas</b>";
console.log(`<span>${pseudo}</span>`);
console.log(`<span>${echapperHtml(pseudo)}</span>`);
```

```text
<span><b>Lucas</b></span>
<span>&lt;b&gt;Lucas&lt;/b&gt;</span>
```

L'ordre compte : `&` doit être remplacé **en premier**, sinon les `&` des entités produites seraient eux-mêmes ré-encodés.

## Les moteurs de modèles le font pour vous

Les moteurs de modèles modernes encodent **automatiquement** les valeurs insérées : Jinja2 (avec l'auto-échappement activé, comme dans Flask pour les fichiers `.html`), les modèles de Django, ou JSX dans React (`{valeur}` est inséré comme texte). La faille réapparaît dès qu'on **désactive** cette protection :

| Technologie | Insertion sûre | Insertion brute (à éviter avec une saisie) |
|---|---|---|
| Jinja2 / Django | `{{ valeur }}` | filtre `safe`, `Markup(...)`, `mark_safe` |
| React | `{valeur}` | `dangerouslySetInnerHTML` |
| JavaScript du navigateur | `textContent` | `innerHTML`, `outerHTML`, `document.write` |

> Lors d'une relecture de code, cherchez ces mots-clés en priorité : chaque occurrence doit être justifiée par une donnée qui ne vient jamais d'un utilisateur, ou par un nettoyage avec une bibliothèque spécialisée (leçon suivante).

## À retenir

- Le XSS est une injection dans une page HTML : la saisie d'un utilisateur s'exécute dans le navigateur des autres.
- Trois familles : réfléchi, stocké, basé sur le DOM.
- La défense de base est l'**encodage à la sortie** (`html.escape`, auto-échappement des modèles).
- Stockez la donnée brute, encodez au moment de l'affichage, selon le contexte.
- Les listes de blocage échouent : un attribut `onerror` suffit, sans balise `<script>`.
- Repérez en relecture les mécanismes qui désactivent l'échappement (`safe`, `dangerouslySetInnerHTML`, `innerHTML`).

## Exercices

### Exercice 1 — Page de profil

Écrivez `carte_profil(nom, ville)` qui renvoie `<div class="carte"><h2>NOM</h2><p>VILLE</p></div>` en encodant correctement les deux valeurs. Testez avec le nom `Sofia <admin>`.

```solution-python
import html

def carte_profil(nom, ville):
    return (f'<div class="carte"><h2>{html.escape(nom)}</h2>'
            f'<p>{html.escape(ville)}</p></div>')

print(carte_profil("Sofia <admin>", "Paris"))
# <div class="carte"><h2>Sofia &lt;admin&gt;</h2><p>Paris</p></div>
```

### Exercice 2 — Encoder à l'entrée ?

Un collègue propose d'appliquer `html.escape` à chaque commentaire avant de l'enregistrer en base, « comme ça c'est fait une fois pour toutes ». Donnez deux inconvénients.

```solution-text
1. Les données stockées sont altérées : une API JSON, un export CSV ou un courriel texte
   afficheraient « &lt; » au lieu de « < », et une seconde application de l'échappement
   à l'affichage produirait un double encodage (« &amp;lt; »).
2. L'encodage HTML ne protège que le contexte HTML : la même donnée insérée dans une URL,
   un attribut non entouré de guillemets ou un script demande un autre traitement.
   La bonne pratique est de stocker la donnée brute et d'encoder à la sortie, selon le contexte.
```

### Exercice 3 — Ordre des remplacements

Que produirait `echapperHtml("<")` si l'on remplaçait `&` en **dernier** au lieu d'en premier ?

```solution-text
Le < serait d'abord transformé en « &lt; », puis le remplacement de & transformerait
ce & en « &amp; » : on obtiendrait « &amp;lt; », que le navigateur afficherait
littéralement « &lt; » au lieu de « < ». C'est un double encodage : sans danger,
mais faux à l'affichage. D'où la règle : & en premier.
```
"""

M2_L2 = r"""
## Un encodage par contexte

La leçon précédente a montré l'encodage HTML pour du texte placé **entre deux balises**. Mais une donnée peut se retrouver dans d'autres **contextes**, qui ont chacun leurs caractères spéciaux :

| Contexte | Exemple | Règle |
|---|---|---|
| Texte HTML | `<p>VALEUR</p>` | Encodage HTML |
| Attribut HTML | `<input value="VALEUR">` | Encodage HTML **et** guillemets autour de l'attribut |
| URL (lien, image) | `<a href="VALEUR">` | Vérifier le **schéma** (`https:`…), puis encoder |
| Paramètre d'URL | `/recherche?q=VALEUR` | Encodage d'URL (`encodeURIComponent`, `urllib.parse.quote`) |
| JavaScript | `<script>let x = VALEUR</script>` | Éviter ; sinon JSON sérialisé et échappé |
| CSS | `style="color: VALEUR"` | Éviter ; sinon liste d'autorisation stricte |

## Attributs : toujours des guillemets

Sans guillemets autour d'un attribut, une simple **espace** dans la valeur permet d'ajouter un nouvel attribut. Avec `html.escape` (qui encode les guillemets par défaut) **et** des guillemets doubles autour de la valeur, la saisie reste prisonnière de l'attribut :

```python
import html

saisie = 'x onfocus=console.log(1) autofocus'

print(f"<input value={saisie}>")                       # vulnérable
print(f'<input value="{html.escape(saisie)}">')        # corrigé

saisie2 = '" onfocus="console.log(1)'
print(f'<input value="{html.escape(saisie2)}">')       # guillemet encodé
```

```text
<input value=x onfocus=console.log(1) autofocus>
<input value="x onfocus=console.log(1) autofocus">
<input value="&quot; onfocus=&quot;console.log(1)">
```

Dans la première ligne, le navigateur verrait **trois attributs** (`value`, `onfocus`, `autofocus`). Dans les deux suivantes, il n'y a qu'un attribut `value` contenant du texte.

## Liens : vérifier le schéma

L'encodage HTML ne suffit pas pour un lien : une URL qui commence par `javascript:` ne contient aucun caractère spécial, mais exécute du code au clic. Il faut **analyser** l'URL et n'accepter que des schémas autorisés. Le constructeur `URL`, disponible dans Node.js comme dans les navigateurs, fait l'analyse comme le navigateur lui-même :

```js
const SCHEMAS = new Set(["https:", "http:", "mailto:"]);

function lienSur(valeur) {
  try {
    const url = new URL(valeur, "https://academie.exemple.fr");
    return SCHEMAS.has(url.protocol) ? url.href : "#";
  } catch {
    return "#";
  }
}

for (const v of ["https://exemple.fr/cours", "/profil/12",
                 "javascript:console.log(1)", "  JaVaScRiPt:console.log(1)"]) {
  console.log(JSON.stringify(v), "->", lienSur(v));
}
```

```text
"https://exemple.fr/cours" -> https://exemple.fr/cours
"/profil/12" -> https://academie.exemple.fr/profil/12
"javascript:console.log(1)" -> #
"  JaVaScRiPt:console.log(1)" -> #
```

Le dernier cas montre pourquoi on ne vérifie pas avec `valeur.startsWith("javascript:")` : le navigateur ignore les espaces de tête et ne tient pas compte de la casse du schéma. En analysant l'URL avec le même algorithme que lui, on évite ces écarts.

## Données dans un script

Insérer une valeur dans un bloc `<script>` est délicat. Le plus sûr est de **ne pas le faire** : placez la donnée dans un attribut `data-*` encodé, ou servez-la en JSON par une requête séparée. Si vous devez l'insérer, sérialisez-la en JSON **et** encodez `<`, pour qu'une chaîne contenant `</script>` ne ferme pas le bloc :

```python
import json

def donnees_pour_script(obj):
    return json.dumps(obj).replace("<", "\\u003c")

profil = {"nom": "Lucas", "bio": "</script><b>bonjour</b>"}
print(f"<script>const profil = {donnees_pour_script(profil)};</script>")
```

```text
<script>const profil = {"nom": "Lucas", "bio": "\u003c/script>\u003cb>bonjour\u003c/b>"};</script>
```

`<` est une séquence d'échappement valide en JSON et en JavaScript : une fois le script exécuté, `profil.bio` contient bien `</script><b>bonjour</b>`, mais le navigateur n'a vu aucune balise.

## XSS basé sur le DOM : `textContent` plutôt que `innerHTML`

Dans le navigateur, le XSS basé sur le DOM survient quand le JavaScript de la page insère une donnée contrôlable (paramètre d'URL, fragment `#…`, message reçu) avec une propriété qui **interprète du HTML**. La correction consiste presque toujours à utiliser la propriété qui insère du **texte** :

```html
<p id="bienvenue"></p>
<script>
  const prenom = new URLSearchParams(location.search).get("prenom") ?? "";
  const zone = document.getElementById("bienvenue");

  // Vulnérable : le HTML contenu dans ?prenom=... serait interprété.
  // zone.innerHTML = "Bonjour " + prenom;

  // Corrigé : le texte est affiché tel quel.
  zone.textContent = "Bonjour " + prenom;
</script>
```

Quand vous devez réellement afficher du HTML fourni par un utilisateur (éditeur de texte riche), utilisez une bibliothèque de **nettoyage** (*sanitization*) maintenue, comme DOMPurify côté navigateur, qui conserve une liste d'autorisation de balises et d'attributs. N'écrivez jamais votre propre filtre à base d'expressions régulières.

## La Content Security Policy, une seconde ligne de défense

La **CSP** (*Content Security Policy*) est un en-tête HTTP par lequel le serveur indique au navigateur **d'où** les scripts, styles, images… peuvent être chargés. Une politique stricte bloque l'exécution des scripts injectés même si un encodage a été oublié :

```text
Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'
```

- `script-src 'self'` n'autorise que les fichiers JavaScript servis par le site : les scripts **en ligne** (`<script>…</script>` et attributs `onerror=…`) sont bloqués.
- Pour autoriser un script en ligne légitime, on utilise un **nonce** (valeur aléatoire générée à chaque réponse, répétée dans `script-src 'nonce-…'` et dans l'attribut `nonce` de la balise) plutôt que `'unsafe-inline'`, qui annule l'essentiel de la protection.

La CSP est une **défense en profondeur** : elle ne remplace jamais l'encodage. Le module 5 détaille son déploiement progressif (mode `Report-Only`).

## À retenir

- Chaque contexte (texte, attribut, URL, script, CSS) a ses propres règles d'encodage.
- Les attributs sont toujours entourés de guillemets et leur valeur encodée.
- Une URL fournie par un utilisateur est analysée et son schéma vérifié par liste d'autorisation.
- Dans le navigateur, `textContent` affiche du texte ; `innerHTML` interprète du HTML.
- Pour afficher du HTML utilisateur, une bibliothèque de nettoyage maintenue, jamais un filtre maison.
- La CSP bloque les scripts injectés en second rideau, sans dispenser de l'encodage.

## Exercices

### Exercice 1 — Lien de site personnel

Un profil contient un champ « site web » affiché dans `<a href="…">`. Écrivez en Python `lien_site(valeur)` qui renvoie l'URL encodée pour un attribut si son schéma est `http` ou `https`, et `"#"` sinon. Utilisez `urllib.parse.urlsplit`.

```solution-python
import html
from urllib.parse import urlsplit

def lien_site(valeur):
    schema = urlsplit(valeur.strip()).scheme.lower()
    if schema not in ("http", "https"):
        return "#"
    return html.escape(valeur.strip())

for v in ["https://amina.exemple.fr", "JavaScript:console.log(1)", 'https://x.fr/"a']:
    print(f'<a href="{lien_site(v)}">site</a>')
# <a href="https://amina.exemple.fr">site</a>
# <a href="#">site</a>
# <a href="https://x.fr/&quot;a">site</a>
```

### Exercice 2 — Choisir la bonne propriété

Pour chacune de ces lignes de JavaScript de navigateur, dites si elle est sûre avec une valeur `v` contrôlée par l'utilisateur : (a) `el.textContent = v` ; (b) `el.innerHTML = v` ; (c) `el.setAttribute("title", v)` ; (d) `el.setAttribute("href", v)`.

```solution-text
(a) Sûre : textContent insère du texte, jamais du HTML.
(b) Dangereuse : innerHTML interprète le HTML (XSS basé sur le DOM).
(c) Sûre : la valeur d'un attribut title n'est pas exécutée.
(d) Dangereuse sans vérification : une valeur « javascript:… » s'exécuterait au clic.
    Il faut d'abord analyser l'URL et vérifier son schéma (fonction lienSur de la leçon).
```

### Exercice 3 — Lire une CSP

Que permet et qu'interdit la politique `default-src 'self'; img-src 'self' https://images.exemple.fr; script-src 'self'` ?

```solution-text
- Scripts : uniquement les fichiers servis par le site lui-même ; scripts en ligne et
  attributs d'événement (onclick, onerror…) bloqués.
- Images : celles du site et celles de https://images.exemple.fr.
- Tout le reste (styles, polices, requêtes fetch, cadres…) : uniquement depuis le site
  lui-même, car default-src s'applique à chaque type non précisé.
```
"""

M2_L3 = r"""
## La falsification de requête intersite (CSRF)

Le **CSRF** (*Cross-Site Request Forgery*, falsification de requête intersite) exploite un comportement normal du navigateur : lorsqu'il envoie une requête vers un site, il y joint **automatiquement** les cookies de ce site, quelle que soit la page qui a déclenché la requête.

Le scénario type, dans un cadre fictif :

1. Amina est connectée à `academie.exemple.fr` ; son navigateur conserve le cookie de session.
2. Elle visite une autre page, contrôlée par un tiers, qui contient un formulaire caché envoyé automatiquement vers `https://academie.exemple.fr/compte/email`.
3. Le navigateur joint le cookie de session d'Amina à cette requête.
4. Si le serveur se contente de vérifier le cookie, il **change l'adresse email** du compte d'Amina comme si elle l'avait demandé.

Le tiers ne voit pas la réponse : le CSRF permet d'**agir** au nom de la victime, pas de lire ses données. Il vise donc les actions qui **modifient** un état : changer un email ou un mot de passe, effectuer un paiement, supprimer un contenu.

> Première règle, qui découle de la sémantique HTTP : une requête `GET` ne doit **jamais** modifier de données. Les actions passent par `POST`, `PUT`, `PATCH` ou `DELETE`, que l'on peut protéger.

## Simuler le problème

Pour raisonner sans navigateur, modélisons une requête par un dictionnaire, et le serveur par une fonction. La session d'Amina est stockée côté serveur.

```python
SESSIONS = {"sess-amina": {"utilisateur": "amina", "csrf": "jeton-secret-amina"}}
COMPTES = {"amina": {"email": "amina@exemple.fr"}}

def changer_email_vulnerable(requete):
    session = SESSIONS.get(requete["cookies"].get("session"))
    if session is None:
        return "401 non authentifié"
    COMPTES[session["utilisateur"]]["email"] = requete["formulaire"]["email"]
    return "200 email modifié"

# Requête déclenchée depuis une page tierce : le navigateur joint le cookie.
requete_tierce = {"cookies": {"session": "sess-amina"},
                  "formulaire": {"email": "autre@exemple.fr"}}
print(changer_email_vulnerable(requete_tierce))
print(COMPTES["amina"]["email"])
```

```text
200 email modifié
autre@exemple.fr
```

Le serveur ne peut pas distinguer cette requête d'une requête légitime : le cookie est le bon.

## Défense 1 : le jeton anti-CSRF

Le serveur génère pour chaque session un **jeton** aléatoire et imprévisible, qu'il place dans un champ caché de **ses propres** formulaires. À chaque requête qui modifie des données, il vérifie que le jeton reçu correspond à celui de la session. La page tierce ne peut pas lire ce jeton (la politique de même origine du navigateur l'en empêche), donc elle ne peut pas le joindre.

```python
import hmac
import secrets

SESSIONS = {}
COMPTES = {"amina": {"email": "amina@exemple.fr"}}

def ouvrir_session(utilisateur):
    identifiant = secrets.token_urlsafe(32)
    SESSIONS[identifiant] = {"utilisateur": utilisateur,
                             "csrf": secrets.token_urlsafe(32)}
    return identifiant

def changer_email(requete):
    session = SESSIONS.get(requete["cookies"].get("session"))
    if session is None:
        return "401 non authentifié"
    recu = requete["formulaire"].get("csrf", "")
    if not hmac.compare_digest(recu, session["csrf"]):
        return "403 jeton CSRF invalide"
    COMPTES[session["utilisateur"]]["email"] = requete["formulaire"]["email"]
    return "200 email modifié"

sid = ouvrir_session("amina")
jeton = SESSIONS[sid]["csrf"]   # inséré par le serveur dans son propre formulaire

tierce = {"cookies": {"session": sid}, "formulaire": {"email": "autre@exemple.fr"}}
devinee = {"cookies": {"session": sid},
           "formulaire": {"email": "autre@exemple.fr", "csrf": "abc"}}
legitime = {"cookies": {"session": sid},
            "formulaire": {"email": "amina.b@exemple.fr", "csrf": jeton}}

print(changer_email(tierce))
print(changer_email(devinee))
print(COMPTES["amina"]["email"])
print(changer_email(legitime))
print(COMPTES["amina"]["email"])
```

```text
403 jeton CSRF invalide
403 jeton CSRF invalide
amina@exemple.fr
200 email modifié
amina.b@exemple.fr
```

Trois détails comptent :

- Le jeton vient de `secrets` (générateur cryptographique), **jamais** de `random`, dont les valeurs sont prévisibles.
- La comparaison utilise `hmac.compare_digest`, dont la durée ne dépend pas de la position de la première différence : on évite ainsi de renseigner sur le nombre de caractères corrects (attaque temporelle).
- Le jeton n'est **jamais** placé dans l'URL (il finirait dans l'historique et les journaux).

Dans un formulaire HTML, le jeton est un champ caché :

```html
<form method="post" action="/compte/email">
  <input type="hidden" name="csrf" value="JETON_GÉNÉRÉ_PAR_LE_SERVEUR">
  <label>Nouvel email <input type="email" name="email" required></label>
  <button type="submit">Enregistrer</button>
</form>
```

La plupart des cadriciels intègrent cette protection : Django (activée par défaut), Flask-WTF, Laravel, Ruby on Rails… Vérifiez qu'elle est **active** et qu'aucune route sensible n'en est exemptée.

## Défense 2 : l'attribut `SameSite` des cookies

L'attribut `SameSite` indique au navigateur quand joindre un cookie à une requête venant d'un **autre site** :

| Valeur | Comportement |
|---|---|
| `Strict` | Cookie jamais envoyé lors d'une requête intersite, même en suivant un lien |
| `Lax` | Envoyé lors d'une navigation de premier niveau en `GET` (clic sur un lien), pas pour un formulaire `POST` intersite ni une requête en arrière-plan |
| `None` | Toujours envoyé (exige l'attribut `Secure`) |

```text
Set-Cookie: session=…; HttpOnly; Secure; SameSite=Lax; Path=/
```

`SameSite=Lax` bloque le scénario du formulaire caché en `POST`. Certains navigateurs appliquent `Lax` par défaut aux cookies qui ne précisent rien, mais ce comportement n'est pas universel : **déclarez-le explicitement**. `SameSite` est une défense en profondeur qui complète le jeton, notamment parce que la notion de « site » englobe les sous-domaines (un sous-domaine compromis reste « même site »).

## Défense 3 : vérifier l'origine

Les navigateurs ajoutent aux requêtes `POST` l'en-tête `Origin`, que le JavaScript d'une page ne peut pas falsifier. Le serveur peut refuser les requêtes dont l'origine n'est pas la sienne :

```python
ORIGINES_AUTORISEES = {"https://academie.exemple.fr"}

def origine_valide(entetes):
    origine = entetes.get("Origin")
    return origine in ORIGINES_AUTORISEES

print(origine_valide({"Origin": "https://academie.exemple.fr"}))
print(origine_valide({"Origin": "https://autre-site.exemple"}))
print(origine_valide({}))
```

```text
True
False
False
```

Ici, une requête sans en-tête `Origin` est refusée (refus par défaut) ; certaines applications choisissent de se rabattre sur l'en-tête `Referer` dans ce cas.

## Et les API JSON ?

Une API qui authentifie par un en-tête `Authorization: Bearer …` (jeton stocké par le JavaScript, et non dans un cookie) n'est pas exposée au CSRF, puisque le navigateur n'ajoute pas cet en-tête tout seul. En revanche, une API qui s'appuie sur un **cookie** de session doit être protégée comme un formulaire.

Ne confondez pas avec **CORS** (*Cross-Origin Resource Sharing*) : CORS autorise une page d'une autre origine à **lire** des réponses ; ce n'est pas une protection contre le CSRF. Une configuration CORS trop large (`Access-Control-Allow-Origin` reflétant n'importe quelle origine avec `Access-Control-Allow-Credentials: true`) crée même une faille de lecture.

## À retenir

- Le CSRF fait exécuter une action par le navigateur de la victime, qui joint ses cookies automatiquement.
- `GET` ne modifie jamais rien ; les actions sensibles sont protégées.
- Défense principale : un **jeton anti-CSRF** aléatoire (`secrets`), lié à la session, comparé avec `hmac.compare_digest`.
- Compléments : cookies `SameSite=Lax` ou `Strict` déclarés explicitement, vérification de l'en-tête `Origin`.
- CORS n'est pas une protection contre le CSRF ; mal configuré, il crée une faille.

## Exercices

### Exercice 1 — Lien de suppression

Une page affiche `<a href="/cours/12/supprimer">Supprimer</a>` et le serveur supprime le cours dès réception de ce `GET`. Expliquez le risque et la correction.

```solution-text
Une requête GET modifie des données : n'importe quelle page tierce peut la déclencher
(une simple image <img src="https://academie.exemple.fr/cours/12/supprimer">) et le
navigateur joindra les cookies ; même SameSite=Lax ne protège pas un GET de navigation.
Correction : remplacer le lien par un formulaire POST (ou une requête DELETE) protégé par
un jeton anti-CSRF, et vérifier côté serveur que l'utilisateur a le droit de supprimer ce cours.
```

### Exercice 2 — Un jeton par session

Écrivez `verifier_csrf(session, formulaire)` qui renvoie `True` seulement si le formulaire contient un champ `csrf` identique au jeton de la session ; elle doit renvoyer `False` (sans exception) si la session n'a pas de jeton.

```solution-python
import hmac

def verifier_csrf(session, formulaire):
    attendu = session.get("csrf")
    recu = formulaire.get("csrf")
    if not attendu or not recu:
        return False
    return hmac.compare_digest(attendu, recu)

print(verifier_csrf({"csrf": "abc123"}, {"csrf": "abc123"}))   # True
print(verifier_csrf({"csrf": "abc123"}, {"csrf": "abc124"}))   # False
print(verifier_csrf({}, {"csrf": ""}))                         # False
```

### Exercice 3 — Choisir SameSite

Pour un cookie de session d'une plateforme de cours, qu'impliquerait `SameSite=Strict` pour un étudiant qui clique sur un lien vers son tableau de bord reçu par courriel ?

```solution-text
Avec Strict, la navigation venant du webmail est intersite : le cookie n'est pas envoyé
et l'étudiant arrive sur la page comme s'il était déconnecté (il devra recharger ou se
reconnecter). Lax évite cette gêne tout en bloquant les formulaires POST intersites ;
c'est un compromis courant pour un cookie de session, complété par le jeton anti-CSRF.
```
"""

QUIZ_M1 = [
    ("single", "Que publie l'OWASP sous le nom « Top 10 » ?", None,
     ["La liste des dix sites les plus attaqués", "Un classement des catégories de risques les plus fréquentes dans les applications web",
      "Une norme de chiffrement obligatoire", "Un logiciel d'analyse de vulnérabilités"], [1],
     "Le Top 10 OWASP est un document de sensibilisation qui classe des catégories de risques (contrôle d'accès, injection…). Ce n'est ni une norme ni un outil, et il n'est pas exhaustif."),
    ("single", "Pourquoi la validation côté navigateur ne suffit-elle pas ?", None,
     ["Parce qu'elle est trop lente", "Parce que les navigateurs ne savent pas valider les emails",
      "Parce que n'importe qui peut envoyer une requête modifiée sans passer par le formulaire", "Parce qu'elle est interdite par le RGPD"], [2],
     "Le client est entièrement sous le contrôle de l'utilisateur : outils de développement, scripts, requêtes fabriquées. Seule la validation côté serveur protège ; celle du navigateur améliore le confort."),
    ("multiple", "Quelles approches illustrent le principe du « refus par défaut » ?", None,
     ["Accepter un pseudonyme seulement s'il correspond à [a-z0-9_]{3,20}", "Refuser les saisies contenant le mot « script »",
      "Traduire un choix de tri via un dictionnaire de valeurs autorisées", "Accepter tout produit sauf ceux d'une liste noire"], [0, 2],
     "Le refus par défaut décrit ce qui est permis (liste d'autorisation) : motif strict ou dictionnaire de tris. Les listes de blocage (mot « script », liste noire) laissent passer tout ce qu'on a oublié."),
    ("single", "Quelle ligne est une requête paramétrée avec sqlite3 ?", None,
     ["con.execute(f\"SELECT * FROM comptes WHERE email = '{email}'\")",
      "con.execute(\"SELECT * FROM comptes WHERE email = '%s'\" % email)",
      "con.execute(\"SELECT * FROM comptes WHERE email = '\" + email + \"'\")",
      "con.execute(\"SELECT * FROM comptes WHERE email = ?\", (email,))"], [3],
     "Seule la dernière transmet la valeur séparément, dans le second argument : le moteur analyse la requête avant de recevoir la valeur. Les trois autres construisent le texte SQL par concaténation, même si la syntaxe % ressemble à un paramètre."),
    ("single", "Que renvoie chercher_vulnerable(\"x' OR '1'='1\") dans l'application de la leçon ?", None,
     ["Une liste vide", "Tous les comptes de la table", "Une erreur de syntaxe SQL", "Uniquement le compte administrateur"], [1],
     "L'apostrophe ferme la chaîne SQL et OR '1'='1' ajoute une condition toujours vraie : la clause WHERE est vraie pour chaque ligne, la fonction renvoie donc tous les comptes."),
    ("true_false", "Un nom de colonne choisi par l'utilisateur peut être passé comme paramètre « ? » dans ORDER BY.", None,
     ["Vrai", "Faux"], [1],
     "Les paramètres remplacent des valeurs, jamais des identifiants (tables, colonnes) ni des mots-clés comme DESC. Un nom de colonne passe par une liste d'autorisation qui le traduit en fragment SQL écrit par le développeur."),
    ("single", "Pourquoi subprocess.run([\"echo\", saisie]) est-il sûr alors que subprocess.run(\"echo \" + saisie, shell=True) ne l'est pas ?", None,
     ["Parce que la liste est plus rapide", "Parce que sans shell, la saisie est un argument unique dont les caractères ; ou && ne sont pas interprétés",
      "Parce que echo refuse les points-virgules", "Parce que Python échappe automatiquement les chaînes"], [1],
     "Avec shell=True, le shell analyse la ligne et le point-virgule sépare deux commandes. Avec une liste et sans shell, le programme reçoit chaque élément tel quel : aucun caractère n'a de sens particulier."),
    ("multiple", "Quelles mesures empêchent la traversée de répertoires lors de la lecture d'un fichier demandé ?", None,
     ["Résoudre le chemin avec resolve() puis vérifier qu'il reste dans le dossier autorisé",
      "Supprimer une seule fois la chaîne « ../ » de la saisie",
      "Stocker les fichiers sous un identifiant généré par le serveur",
      "Vérifier que la saisie se termine par .pdf"], [0, 2],
     "La vérification après résolution couvre les ../ comme les chemins absolus, et les identifiants générés retirent tout choix de chemin à l'utilisateur. Supprimer « ../ » une seule fois est une liste de blocage fragile (une suppression peut en reformer une autre) et l'extension ne dit rien du dossier."),
    ("single", "Que faut-il utiliser à la place de eval pour lire des données JSON reçues ?", None,
     ["exec", "json.loads", "compile", "str()"], [1],
     "json.loads analyse uniquement la syntaxe JSON et ne peut pas exécuter de code. eval, exec et compile exécutent ou préparent du code Python arbitraire."),
    ("single", "Un champ texte provoque une erreur SQL dès qu'on saisit « O'Connor ». Que faut-il en conclure ?", None,
     ["Qu'il faut interdire les apostrophes dans ce champ", "Que la base de données est corrompue",
      "Que la requête est probablement construite par concaténation et doit être paramétrée", "Que l'encodage du fichier est incorrect"], [2],
     "L'apostrophe ferme la chaîne SQL : c'est le symptôme d'une requête construite par concaténation, donc d'une injection possible. Interdire l'apostrophe refuserait des noms légitimes sans corriger la cause."),
]

QUIZ_M2 = [
    ("single", "Qu'est-ce qu'un XSS stocké ?", None,
     ["Un script enregistré sur le disque du serveur", "Une saisie enregistrée en base puis affichée sans encodage aux autres visiteurs",
      "Un cookie volé et stocké par un tiers", "Une page mise en cache par le navigateur"], [1],
     "Dans un XSS stocké, la donnée malveillante est enregistrée (commentaire, pseudonyme…) puis insérée sans encodage dans les pages vues par d'autres : une seule saisie touche tous les visiteurs."),
    ("single", "Que produit html.escape('<b>Tom & Jerry</b>') ?", None,
     ["<b>Tom & Jerry</b>", "&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;", "Tom & Jerry", "&lt;b&gt;Tom & Jerry&lt;/b&gt;"], [1],
     "html.escape remplace <, > et & par leurs entités (ainsi que les guillemets par défaut). Le & est lui aussi encodé en &amp;, sinon il pourrait former une entité involontaire."),
    ("true_false", "Il vaut mieux encoder les commentaires en HTML avant de les enregistrer en base, pour ne plus avoir à le faire à l'affichage.", None,
     ["Vrai", "Faux"], [1],
     "On stocke la donnée brute et on encode à la sortie selon le contexte (HTML, URL, JSON…). Encoder à l'entrée altère les données pour les autres usages et ne protège qu'un seul contexte."),
    ("multiple", "Lesquels de ces mécanismes désactivent l'encodage automatique et méritent une attention particulière en relecture ?", None,
     ["dangerouslySetInnerHTML en React", "{{ valeur }} dans Jinja2 avec l'auto-échappement actif",
      "Le filtre safe de Jinja2 ou Django", "element.innerHTML dans le navigateur"], [0, 2, 3],
     "dangerouslySetInnerHTML, safe et innerHTML insèrent du HTML brut : une saisie y devient du code. {{ valeur }} avec l'auto-échappement actif est au contraire l'insertion sûre par défaut."),
    ("single", "Pourquoi vérifier une URL avec valeur.startsWith(\"javascript:\") est-il insuffisant ?", None,
     ["Parce que startsWith n'existe pas en JavaScript", "Parce que le navigateur ignore les espaces de tête et la casse du schéma",
      "Parce que javascript: est toujours bloqué par les navigateurs", "Parce que les URL sont toujours encodées"], [1],
     "« JaVaScRiPt:… » ou une URL précédée d'espaces échappent au test mais sont interprétées par le navigateur. Il faut analyser l'URL (new URL, urlsplit) et comparer le schéma obtenu à une liste d'autorisation."),
    ("single", "Dans le navigateur, quelle propriété affiche une valeur utilisateur sans risque de XSS ?", None,
     ["innerHTML", "outerHTML", "textContent", "document.write"], [2],
     "textContent insère du texte : les chevrons sont affichés, jamais interprétés. innerHTML, outerHTML et document.write analysent la chaîne comme du HTML."),
    ("single", "Quel est le rôle principal d'une Content Security Policy stricte vis-à-vis du XSS ?", None,
     ["Remplacer l'encodage de sortie", "Chiffrer les échanges entre le navigateur et le serveur",
      "Bloquer l'exécution de scripts non autorisés si un encodage a été oublié", "Empêcher le vol de mots de passe dans la base"], [2],
     "La CSP restreint les sources de scripts : un script injecté en ligne est bloqué. C'est une défense en profondeur qui ne dispense jamais de l'encodage ; le chiffrement relève de HTTPS."),
    ("single", "Sur quel comportement du navigateur repose le CSRF ?", None,
     ["L'exécution automatique du JavaScript d'une autre page", "L'envoi automatique des cookies d'un site avec toute requête vers ce site",
      "La lecture des réponses d'un autre site", "Le stockage des mots de passe dans le navigateur"], [1],
     "Le navigateur joint les cookies du site cible à la requête, quelle que soit la page d'origine : le serveur croit que la victime a voulu l'action. Le tiers n'a pas besoin de lire la réponse."),
    ("multiple", "Quelles mesures protègent un formulaire de changement d'email contre le CSRF ?", None,
     ["Un jeton aléatoire lié à la session, vérifié avec hmac.compare_digest", "Un cookie de session avec SameSite=Lax déclaré explicitement",
      "Une configuration CORS qui autorise toutes les origines", "La vérification de l'en-tête Origin côté serveur"], [0, 1, 3],
     "Le jeton anti-CSRF est la défense principale ; SameSite et la vérification d'Origin la complètent. CORS n'est pas une protection contre le CSRF et, trop permissif, il ouvre au contraire une faille de lecture."),
    ("true_false", "Un jeton anti-CSRF peut être généré avec random.randint, puisqu'il suffit qu'il soit différent pour chaque session.", None,
     ["Vrai", "Faux"], [1],
     "Le jeton doit être imprévisible, pas seulement différent. Le module random n'est pas conçu pour la sécurité et ses valeurs peuvent être prédites ; on utilise secrets (token_urlsafe, token_hex)."),
]

MODULES = [
    {
        "position": 1,
        "title": "Fondamentaux et injections",
        "description": "Le Top 10 OWASP, les principes de défense, l'injection SQL et les autres injections.",
        "status": "published",
        "lessons": [
            ("principes-et-top-10-owasp", "Principes de sécurité et Top 10 OWASP",
             "Le Top 10 OWASP, la confiance dans les entrées, les listes d'autorisation et le cadre légal.", M1_L1, 40),
            ("injection-sql", "L'injection SQL et les requêtes paramétrées",
             "Comprendre la concaténation dangereuse et la corriger avec des paramètres.", M1_L2, 45),
            ("autres-injections", "Commandes, chemins et eval",
             "Injection de commandes, traversée de répertoires et évaluation de code.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Fondamentaux et injections", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "XSS et CSRF",
        "description": "Protéger les pages et les utilisateurs : encodage de sortie, contextes, CSP et jetons anti-CSRF.",
        "status": "published",
        "lessons": [
            ("xss-encodage-sortie", "Le XSS et l'encodage de sortie",
             "XSS réfléchi, stocké et DOM ; html.escape et auto-échappement des modèles.", M2_L1, 40),
            ("xss-contextes-csp", "Contextes d'encodage, DOM et CSP",
             "Attributs, URL, scripts, textContent et Content Security Policy.", M2_L2, 40),
            ("csrf", "Le CSRF et ses défenses",
             "Jetons anti-CSRF, cookies SameSite et vérification de l'origine.", M2_L3, 40),
        ],
        "quiz": ("Quiz — XSS et CSRF", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Authentification et sessions",
        "description": "Stocker les mots de passe, gérer les sessions et renforcer la connexion.",
        "status": "published",
        "lessons": [
            ("hachage-mots-de-passe", "Stocker les mots de passe",
             "Hachage lent et salé avec scrypt et PBKDF2, politique de mots de passe.", _m35.M3_L1, 40),
            ("sessions", "Gérer les sessions",
             "Identifiants aléatoires, attributs de cookie, expiration et fixation de session.", _m35.M3_L2, 40),
            ("connexion-robuste", "Une connexion robuste",
             "Limitation des essais, messages génériques, double authentification et réinitialisation.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Authentification et sessions", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Contrôle d'accès et protection des données",
        "description": "Vérifier les droits côté serveur, protéger les données et éviter les mauvaises configurations.",
        "status": "published",
        "lessons": [
            ("controle-acces", "Le contrôle d'accès",
             "Accès direct aux objets, vérification côté serveur, rôles et refus par défaut.", _m35.M4_L1, 40),
            ("cryptographie-pratique", "Cryptographie pratique et secrets",
             "Encodage, hachage, chiffrement, signatures HMAC, aléa et gestion des secrets.", _m35.M4_L2, 40),
            ("configuration-ssrf", "Configuration, SSRF et intégrité des données",
             "Erreurs détaillées, affectation de masse, SSRF et désérialisation.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Contrôle d'accès et protection des données", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Auditer une application",
        "description": "En-têtes de sécurité, dépendances, journalisation et méthode d'audit autorisé.",
        "status": "published",
        "lessons": [
            ("entetes-securite", "Les en-têtes de sécurité",
             "CSP, HSTS, X-Content-Type-Options, frame-ancestors et attributs de cookie.", _m35.M5_L1, 40),
            ("dependances-journalisation", "Dépendances et journalisation",
             "npm audit, pip-audit, intégrité des ressources et journaux de sécurité.", _m35.M5_L2, 40),
            ("audit-mini-projet", "Mini-projet : auditer une application",
             "Cadre légal, relecture de code, correction et rapport d'audit.", _m35.M5_L3, 50),
        ],
        "quiz": ("Quiz — Auditer une application", _m35.QUIZ_M5),
    },
]
