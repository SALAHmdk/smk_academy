"""Contenu de la formation « MySQL » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content mysql`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Fil rouge : la base « librairie » (clients, livres, commandes, lignes_commande),
créée au module 2 et remplie au module 3. Le mini-projet final construit la base
d'un site de réservation de logements.

MySQL n'étant pas disponible dans l'environnement de rédaction, les requêtes ont été
relues à la main ; les résultats affichés (```text) ont été recalculés avec SQLite
pour les requêtes portables, en appliquant l'affichage MySQL des DECIMAL.

Markdown : blocs ```sql pour les requêtes, ```text pour les résultats,
```solution-sql pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("mysql_m3_m5", _Path(__file__).with_name("mysql_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "mysql",
    "title": "MySQL",
    "subtitle": "La base de données du web.",
    "description": (
        "Installez MySQL Server et MySQL Workbench, puis construisez pas à pas une vraie base InnoDB : "
        "types MySQL, AUTO_INCREMENT, utf8mb4, clés étrangères et transactions. Vous apprendrez ensuite à "
        "accélérer vos requêtes avec les index et EXPLAIN, à écrire vues et procédures stockées, à gérer "
        "les utilisateurs et les sauvegardes, et à interroger MySQL depuis une application avec des requêtes "
        "préparées. Les différences utiles avec PostgreSQL sont signalées tout au long de la formation, qui "
        "se termine par la base complète d'un site de réservation."
    ),
    "category": "Bases de données",
    "category_slug": "bases-de-donnees",
    "topic": "MySQL",
    "cover_label": "My",
    "level": "debutant",
    "duration_minutes": 540,
    "objectives": [
        "Installer et administrer MySQL",
        "Créer tables et relations",
        "Optimiser des requêtes simples",
    ],
    "prerequisites": [
        "SQL pour débutants",
    ],
    "status": "published",
    "is_premium": False,
    "position": 27,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir et installer MySQL
# ---------------------------------------------------------------------------
M1_L1 = r"""
## MySQL en quelques mots

**MySQL** est un **SGBD relationnel** (système de gestion de bases de données) : un logiciel qui stocke des données dans des tables et répond aux requêtes SQL. Créé au milieu des années 1990 par la société suédoise MySQL AB, rachetée par Sun Microsystems en 2008, il appartient à Oracle depuis le rachat de Sun en 2010.

MySQL est souvent appelé « la base de données du web » : il forme avec Linux, Apache et PHP la célèbre pile **LAMP**, et de très nombreuses applications web l'utilisent, à commencer par WordPress. Ses atouts expliquent ce succès :

- il est **gratuit et open source** dans son édition *Community* (licence GPL) ; Oracle vend aussi une édition *Enterprise* avec des outils supplémentaires ;
- il est **simple à installer** et disponible chez presque tous les hébergeurs ;
- il est **rapide** pour les lectures et écritures typiques d'un site web ;
- il dispose d'un outil graphique officiel, **MySQL Workbench**, et de connecteurs pour tous les langages (PHP, Python, Java, Node.js…).

> Cette formation s'appuie sur MySQL 8 (8.0 et 8.4, la version à support long). Les notions présentées restent valables sur les versions plus récentes ; lorsqu'une fonctionnalité dépend de la version, c'est indiqué.

## Une architecture client-serveur

Contrairement à SQLite, qui est une simple bibliothèque lisant un fichier, MySQL fonctionne en **client-serveur** :

- le **serveur** (le programme `mysqld`) tourne en permanence, garde les données sur le disque et écoute les connexions, par défaut sur le **port 3306** ;
- les **clients** se connectent au serveur avec un nom d'utilisateur et un mot de passe, envoient des requêtes SQL et reçoivent les résultats.

Un client peut être :

| Client | Usage |
|---|---|
| `mysql` (ligne de commande) | administrer, exécuter des scripts, travailler sur un serveur distant |
| MySQL Workbench | éditeur SQL graphique, schémas, sauvegardes |
| votre application (PHP, Python…) | lire et écrire les données du site |

Plusieurs clients peuvent travailler en même temps sur le même serveur : c'est ce qui permet à des milliers de visiteurs d'utiliser un site simultanément. Le serveur gère les accès concurrents, les droits de chacun et la cohérence des données.

## Bases, tables et moteurs de stockage

Un serveur MySQL contient plusieurs **bases de données** (on dit aussi **schémas** : en MySQL, `DATABASE` et `SCHEMA` sont synonymes). Chaque base contient des tables, des vues, des procédures…

```text
Serveur MySQL (port 3306)
├── librairie            ← votre base
│   ├── clients
│   ├── livres
│   └── commandes
├── mysql                ← base système : comptes, droits
├── information_schema   ← description de toutes les bases
├── performance_schema   ← mesures de performance
└── sys                  ← vues d'aide au diagnostic
```

Particularité de MySQL : la façon dont une table est réellement stockée dépend de son **moteur de stockage** (*storage engine*). Le moteur par défaut, et celui que vous utiliserez toujours dans cette formation, est **InnoDB** : il gère les **transactions**, les **clés étrangères** et le verrouillage ligne par ligne. L'ancien moteur MyISAM, sans transactions ni clés étrangères, ne se rencontre plus que dans de vieilles applications.

## MySQL, MariaDB et PostgreSQL

Après le rachat par Oracle, l'un des créateurs de MySQL a lancé **MariaDB**, un *fork* (une copie dérivée) de MySQL. Les deux restent très proches pour les usages courants, mais divergent sur certaines fonctionnalités avancées : ne les considérez pas comme interchangeables à 100 %.

Vous avez peut-être déjà utilisé **PostgreSQL** (c'est le cas de la formation « SQL pour débutants »). Le SQL de base est le même ; les différences portent sur des détails de syntaxe et de comportement, signalés tout au long de cette formation par l'encadré « Différence avec PostgreSQL ».

| | MySQL | PostgreSQL | SQLite |
|---|---|---|---|
| Fonctionnement | serveur | serveur | bibliothèque, un fichier |
| Licence | GPL (Community) ou commerciale | licence PostgreSQL (permissive) | domaine public |
| Point fort | simplicité, omniprésent dans le web | richesse fonctionnelle, respect de la norme | aucune installation |
| Identifiant auto-incrémenté | `AUTO_INCREMENT` | `GENERATED ... AS IDENTITY` | `INTEGER PRIMARY KEY` |

## Le fil rouge de la formation

Vous construirez la base d'une petite **librairie en ligne** :

- `clients` : les personnes inscrites sur le site ;
- `livres` : le catalogue, avec prix et stock ;
- `commandes` : qui a commandé, quand, et où en est la commande ;
- `lignes_commande` : quels livres, en quelle quantité, dans chaque commande.

Vous la créerez au module 2, la remplirez au module 3, l'optimiserez au module 4 et la sécuriserez au module 5. Le mini-projet final vous fera ensuite concevoir seul la base d'un **site de réservation de logements**.

## À retenir

- MySQL est un SGBD relationnel **client-serveur**, gratuit dans son édition Community, très répandu dans le web.
- Le serveur `mysqld` écoute par défaut sur le **port 3306** ; les clients (`mysql`, Workbench, applications) s'y connectent.
- En MySQL, **base de données** et **schéma** sont synonymes.
- Utilisez toujours le moteur **InnoDB** : transactions et clés étrangères.
- MariaDB est un fork proche de MySQL ; PostgreSQL partage le même SQL de base mais diffère sur des détails.

## Exercices

### Exercice 1 — Client ou serveur ?

Classez chacun des éléments suivants : `mysqld`, MySQL Workbench, un script PHP qui affiche les livres, la commande `mysql`, le port 3306.

```solution-text
- mysqld : le serveur (le programme qui garde les données et exécute les requêtes).
- MySQL Workbench : un client graphique.
- Le script PHP : un client (il se connecte au serveur pour envoyer ses requêtes).
- La commande mysql : un client en ligne de commande.
- Le port 3306 : ni l'un ni l'autre ; c'est le numéro sur lequel le serveur attend les connexions par défaut.
```

### Exercice 2 — Choisir un SGBD

Pour chaque situation, MySQL est-il un bon choix ? 1) Le site WordPress d'une association, chez un hébergeur mutualisé. 2) Une application mobile hors ligne qui stocke les notes de l'utilisateur sur le téléphone. 3) Une boutique en ligne avec des commandes à enregistrer de façon fiable.

```solution-text
1) Oui : WordPress fonctionne avec MySQL (ou MariaDB), proposé par presque tous les hébergeurs.
2) Non : il n'y a pas de serveur sur le téléphone ; une base intégrée comme SQLite convient mieux.
3) Oui, avec le moteur InnoDB : transactions et clés étrangères garantissent la cohérence des commandes.
   PostgreSQL serait aussi un très bon choix.
```

### Exercice 3 — Moteur de stockage

Un collègue vous montre une ancienne table créée avec `ENGINE=MyISAM` et s'étonne que la clé étrangère déclarée n'empêche pas d'enregistrer une commande pour un client inexistant. Expliquez.

```solution-text
MyISAM ne gère pas les clés étrangères : la déclaration est acceptée mais n'est pas appliquée.
Il faut convertir la table en InnoDB (ALTER TABLE commandes ENGINE = InnoDB;), après avoir
vérifié qu'aucune ligne existante ne viole la contrainte, pour que MySQL la fasse respecter.
```
"""

M1_L2 = r"""
## Ce que vous allez installer

Deux logiciels distincts, à ne pas confondre :

1. **MySQL Server** (Community Server) : le serveur lui-même, qui stocke les données.
2. **MySQL Workbench** : un client graphique pour écrire des requêtes, visualiser les tables et administrer le serveur.

Le client en ligne de commande `mysql` est installé avec le serveur. Tous les téléchargements officiels se trouvent sur le site de MySQL (`dev.mysql.com/downloads`). Les écrans des installateurs évoluent d'une version à l'autre : les étapes ci-dessous décrivent les choix importants plutôt que chaque bouton.

> Choisissez une version **LTS** (*Long Term Support*, support à long terme) comme MySQL 8.4 : elle reçoit des correctifs pendant plusieurs années, ce qui convient à l'apprentissage comme à la production.

## Sous Windows

1. Téléchargez l'installateur Windows de MySQL Community Server (fichier `.msi`).
2. Lancez-le, puis laissez l'assistant de configuration proposer un **serveur de développement** (*Development Computer*).
3. Conservez le **port 3306**.
4. Choisissez la méthode d'authentification recommandée (chiffrement fort des mots de passe).
5. Définissez le **mot de passe de `root`**, le super-administrateur : notez-le dans un gestionnaire de mots de passe.
6. Laissez MySQL s'installer comme **service Windows** démarré automatiquement.
7. Installez ensuite MySQL Workbench avec son propre installateur.

Pour utiliser `mysql` dans l'invite de commandes, ajoutez le dossier `bin` du serveur (par exemple `C:\Program Files\MySQL\MySQL Server 8.4\bin`) à la variable d'environnement `PATH`, ou ouvrez l'invite directement dans ce dossier.

## Sous macOS

Deux possibilités :

- le **paquet `.dmg` officiel** : un assistant installe le serveur, vous demande le mot de passe de `root` et ajoute un panneau MySQL dans les Réglages Système pour démarrer ou arrêter le serveur ;
- **Homebrew**, le gestionnaire de paquets très utilisé par les développeurs :

```bash
brew install mysql
brew services start mysql      # démarre le serveur (et à chaque ouverture de session)
mysql_secure_installation      # définit le mot de passe root et sécurise l'installation
```

Avec Homebrew, le compte `root` n'a pas de mot de passe juste après l'installation : ne sautez pas l'étape `mysql_secure_installation`. Workbench s'installe avec son paquet `.dmg`.

## Sous Linux (Ubuntu)

Ubuntu fournit MySQL dans ses dépôts :

```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl status mysql     # le service doit être « active (running) »
sudo mysql_secure_installation
```

Sur Ubuntu, le compte `root` de MySQL est relié par défaut au compte `root` du système : on s'y connecte avec `sudo mysql`, sans mot de passe MySQL. Créez ensuite un compte personnel pour travailler (module 5).

> Sur d'autres distributions (Debian, Fedora…), le paquet par défaut peut être MariaDB. Pour obtenir MySQL, utilisez le dépôt officiel MySQL (MySQL APT Repository ou MySQL Yum Repository) décrit sur le site de MySQL.

## Avec Docker

Si Docker est installé, un conteneur évite de toucher à votre système :

```bash
docker run --name mysql-formation \
  -e MYSQL_ROOT_PASSWORD='ChoisissezUnMotDePasse' \
  -p 3306:3306 \
  -v mysql-data:/var/lib/mysql \
  -d mysql:8.4

docker exec -it mysql-formation mysql -u root -p
```

- `-e MYSQL_ROOT_PASSWORD` fixe le mot de passe de `root` au premier démarrage ;
- `-p 3306:3306` rend le serveur accessible depuis votre machine (et donc depuis Workbench) ;
- `-v mysql-data:/var/lib/mysql` conserve les données dans un **volume** : supprimer le conteneur ne supprime pas vos bases.

## Sécuriser l'installation

Le script `mysql_secure_installation` pose une série de questions. Les réponses conseillées :

| Question | Réponse conseillée |
|---|---|
| Activer le composant de validation des mots de passe ? | oui sur un serveur réel ; facultatif sur votre poste |
| Supprimer les utilisateurs anonymes ? | oui |
| Interdire la connexion de `root` à distance ? | oui |
| Supprimer la base `test` ? | oui |
| Recharger les tables de privilèges ? | oui |

## Vérifier que tout fonctionne

Dans un terminal :

```bash
mysql --version
mysql -u root -p
```

L'option `-u` donne le nom d'utilisateur, `-p` demande le mot de passe **sans l'afficher**. Une fois connecté, l'invite devient `mysql>` :

```sql
SELECT VERSION();
SELECT CURRENT_USER();
```

La première requête affiche la version du serveur, la seconde le compte avec lequel vous êtes connecté (par exemple `root@localhost`). Quittez avec `exit` ou `\q`.

> N'écrivez jamais le mot de passe collé à l'option (`-pMonMotDePasse`) : il resterait dans l'historique du terminal et serait visible par les autres utilisateurs de la machine dans la liste des processus.

## Se connecter avec MySQL Workbench

1. Ouvrez Workbench : l'écran d'accueil liste les **connexions** (*MySQL Connections*).
2. Cliquez sur **+** pour en créer une : nom libre (« Local »), *Hostname* `127.0.0.1`, *Port* `3306`, *Username* `root`.
3. Cliquez sur **Test Connection** et saisissez le mot de passe.
4. Double-cliquez sur la connexion : l'éditeur SQL s'ouvre.

Si la connexion échoue, vérifiez dans l'ordre : le serveur est-il démarré ? le port est-il le bon ? le mot de passe est-il correct ?

## À retenir

- MySQL Server (le serveur) et MySQL Workbench (le client graphique) s'installent séparément.
- Préférez une version **LTS** ; le serveur écoute sur le port **3306**.
- Lancez `mysql_secure_installation` et protégez le mot de passe de `root`.
- Connexion en ligne de commande : `mysql -u utilisateur -p`, jamais de mot de passe en clair dans la commande.
- Avec Docker, utilisez un **volume** pour conserver les données.

## Exercices

### Exercice 1 — Diagnostic de connexion

Vous tapez `mysql -u root -p` et obtenez une erreur indiquant que le client ne peut pas se connecter au serveur. Citez trois vérifications à faire.

```solution-text
1. Vérifier que le serveur est démarré (service Windows, Réglages Système sur macOS,
   sudo systemctl status mysql sous Linux, docker ps pour un conteneur).
2. Vérifier l'hôte et le port : le serveur écoute-t-il bien sur 3306, sur cette machine ?
   (option -h 127.0.0.1 -P 3306 pour les préciser).
3. Si le conteneur Docker est utilisé, vérifier que le port a été publié (-p 3306:3306).
Si le message parle d'« Access denied », le serveur répond : c'est alors le nom
d'utilisateur ou le mot de passe qui est en cause.
```

### Exercice 2 — Première connexion

Connectez-vous à votre serveur, affichez sa version et le compte utilisé, puis quittez.

```solution-sql
-- Dans le terminal : mysql -u root -p   (ou sudo mysql sous Ubuntu)
SELECT VERSION();
SELECT CURRENT_USER();
exit
```

### Exercice 3 — Commande dangereuse

Pourquoi la commande `mysql -u root -pSecret2026` est-elle une mauvaise pratique ? Que faire à la place ?

```solution-text
Le mot de passe apparaît en clair : il est enregistré dans l'historique du shell et peut être lu
dans la liste des processus par d'autres utilisateurs. Il faut écrire seulement -p pour que le
client le demande sans l'afficher (ou, pour des scripts, utiliser un fichier d'options protégé,
vu au module 5).
```
"""

M1_L3 = r"""
## Le client mysql

Une fois connecté avec `mysql -u root -p`, vous êtes dans l'**invite** `mysql>`. Chaque instruction SQL se termine par un **point-virgule** : tant qu'il manque, le client affiche `->` et attend la suite.

```sql
mysql> SELECT 1 + 1
    -> ;
```

En plus du SQL, le client comprend quelques **commandes** qui lui sont propres :

| Commande | Rôle |
|---|---|
| `exit` ou `\q` | quitter |
| `\c` | annuler l'instruction en cours de saisie |
| `\G` à la place de `;` | afficher le résultat « verticalement », une colonne par ligne |
| `SOURCE fichier.sql` | exécuter un fichier de script |
| `status` ou `\s` | afficher l'état de la connexion (version, base courante, jeu de caractères) |

`\G` est très pratique pour les résultats larges, par exemple `SHOW CREATE TABLE clients\G`.

Si les accents s'affichent mal (`�`) dans les résultats ou les messages d'erreur, votre terminal et le client n'utilisent pas le même jeu de caractères : lancez le client avec `mysql --default-character-set=utf8mb4 -u root -p`.

## Explorer le serveur

```sql
SHOW DATABASES;          -- liste les bases
CREATE DATABASE essai;   -- crée une base
USE essai;               -- en fait la base courante
SELECT DATABASE();       -- affiche la base courante
SHOW TABLES;             -- liste les tables de la base courante
DROP DATABASE essai;     -- supprime la base ET tout son contenu
```

Sur un serveur neuf, `SHOW DATABASES` liste les **bases système** : `mysql` (comptes et droits), `information_schema` (description de toutes les bases, en lecture seule), `performance_schema` et `sys` (mesures et diagnostics). **Ne modifiez jamais ces bases à la main** : passez par les commandes prévues (`CREATE USER`, `GRANT`…).

`USE` évite de préfixer chaque table par le nom de sa base. Sans `USE`, on écrit `librairie.clients`.

## Décrire une table

```sql
DESCRIBE clients;             -- colonnes, types, NULL autorisé, clés, valeurs par défaut
SHOW COLUMNS FROM clients;    -- équivalent
SHOW CREATE TABLE clients\G   -- l'instruction CREATE TABLE complète
SHOW INDEX FROM clients;      -- les index (module 4)
```

`SHOW CREATE TABLE` est la commande la plus complète : elle montre le moteur, le jeu de caractères et toutes les contraintes, y compris celles que MySQL a ajoutées par défaut.

> **Différence avec PostgreSQL.** Les commandes `SHOW`, `DESCRIBE` et `USE` sont propres à MySQL. Dans `psql`, le client de PostgreSQL, on utilise des méta-commandes comme `\l` (bases), `\c base` (changer de base), `\dt` (tables) et `\d table` (décrire). Dans les deux SGBD, la norme SQL offre aussi `information_schema` :
>
> `SELECT table_name FROM information_schema.tables WHERE table_schema = 'librairie';`

## Les commentaires

```sql
-- Commentaire jusqu'à la fin de la ligne (un espace est obligatoire après --)
# Commentaire jusqu'à la fin de la ligne, propre à MySQL
/* Commentaire
   sur plusieurs lignes */
SELECT VERSION(); -- un commentaire peut suivre une instruction
```

En MySQL, `--` doit être suivi d'un espace (ou d'une fin de ligne) pour être reconnu comme commentaire.

## Exécuter un script

Vous écrirez la plupart du temps vos instructions dans un fichier `.sql`, plus facile à relire et à rejouer. Deux façons de l'exécuter :

```bash
# Depuis le terminal : le contenu du fichier est envoyé au client
mysql -u root -p librairie < creation.sql
```

```sql
-- Depuis l'invite mysql>
SOURCE /chemin/vers/creation.sql;
```

Dans la première commande, `librairie` est la base courante utilisée par le script.

## Avertissements et erreurs

Quand MySQL exécute une instruction mais signale un problème mineur, il annonce des *warnings* (avertissements). Affichez-les aussitôt avec :

```sql
SHOW WARNINGS;
```

Les erreurs, elles, empêchent l'instruction de s'exécuter. Elles sont identifiées par un **code numérique** et un message, par exemple `ERROR 1146 (42S02): Table 'librairie.client' doesn't exist`. Le code (1146) est stable : c'est lui qu'il faut chercher dans la documentation.

## L'éditeur SQL de MySQL Workbench

Dans Workbench, l'éditeur SQL se présente en plusieurs zones :

- à gauche, le **navigateur** (*Navigator*) : l'onglet *Schemas* liste les bases, leurs tables, vues et procédures ; un double-clic sur une base en fait la base courante (l'équivalent de `USE`) ;
- au centre, l'**éditeur** où vous écrivez vos requêtes ;
- en dessous, la **grille de résultats** (*Result Grid*) puis la **sortie** (*Output*), qui indique pour chaque instruction le nombre de lignes et la durée, ou l'erreur.

Les icônes en forme d'**éclair** exécutent soit tout le script (ou la sélection), soit uniquement l'instruction sous le curseur. Le menu *File* permet d'ouvrir et d'enregistrer des fichiers `.sql`.

Deux réglages méritent votre attention :

- Workbench **limite par défaut** le nombre de lignes affichées (la liste déroulante *Limit to … rows* de la barre d'outils) : une requête peut donc sembler renvoyer 1000 lignes alors que la table en contient davantage ;
- le mode **Safe Updates** (dans les préférences de l'éditeur SQL) refuse les `UPDATE` et `DELETE` sans condition sur une clé : un garde-fou que vous retrouverez au module 3.

## Les modes SQL

Le comportement de MySQL dépend en partie de la variable `sql_mode`. Affichez-la :

```sql
SELECT @@sql_mode;
```

Dans MySQL 8, elle contient notamment `STRICT_TRANS_TABLES` (refuser une valeur invalide au lieu de la tronquer) et `ONLY_FULL_GROUP_BY` (refuser un `GROUP BY` ambigu). **Gardez ces modes activés** : sans eux, MySQL accepte silencieusement des données ou des requêtes douteuses. Vous les rencontrerez de nouveau aux modules 2 et 3.

## À retenir

- Dans le client `mysql`, chaque instruction se termine par `;` (ou `\G` pour un affichage vertical).
- `SHOW DATABASES`, `USE`, `SHOW TABLES`, `DESCRIBE` et `SHOW CREATE TABLE` permettent d'explorer le serveur.
- Ne modifiez jamais à la main les bases système (`mysql`, `information_schema`…).
- Écrivez vos scripts dans des fichiers `.sql` et exécutez-les avec `SOURCE` ou `mysql … < fichier.sql`.
- Notez le **code** d'une erreur et lisez `SHOW WARNINGS` après un avertissement.

## Exercices

### Exercice 1 — Une base d'essai

Créez une base `essai`, faites-en la base courante, vérifiez qu'elle est vide, puis supprimez-la.

```solution-sql
CREATE DATABASE essai;
USE essai;
SELECT DATABASE();   -- essai
SHOW TABLES;         -- aucune table (Empty set)
DROP DATABASE essai;
```

### Exercice 2 — Lister les tables avec la norme

Écrivez une requête portable (valable aussi en PostgreSQL) qui liste les tables de la base `mysql`.

```solution-sql
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'mysql';
-- information_schema est défini par la norme SQL : la même requête fonctionne
-- en PostgreSQL (en remplaçant le nom du schéma).
```

### Exercice 3 — Lire une erreur

Vous exécutez `SELECT * FROM livre;` et obtenez `ERROR 1146 (42S02): Table 'librairie.livre' doesn't exist`. Que vérifiez-vous ?

```solution-text
Le message indique la base courante (librairie) et le nom cherché (livre) :
1. le nom de la table : elle s'appelle peut-être livres (au pluriel) — SHOW TABLES pour vérifier ;
2. la base courante : la table est peut-être dans une autre base (SELECT DATABASE(), puis USE) ;
3. sous Linux, la casse des noms de tables compte : Livres et livres sont deux tables différentes.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Créer une base et ses tables
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Créer la base de la librairie

```sql
CREATE DATABASE librairie
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

USE librairie;
```

Deux options accompagnent la création : le **jeu de caractères** (*character set*) et la **collation**. Elles sont si importantes qu'elles méritent une leçon : de mauvais choix donnent des accents illisibles, des emojis refusés ou des recherches qui ne trouvent pas ce qu'elles devraient.

Pour éviter une erreur si la base existe déjà, ajoutez `IF NOT EXISTS` ; pour vérifier les options retenues :

```sql
CREATE DATABASE IF NOT EXISTS librairie CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
SHOW CREATE DATABASE librairie;
```

## Jeu de caractères : toujours utf8mb4

Un **jeu de caractères** définit comment les lettres sont transformées en octets sur le disque. Le standard actuel est **UTF-8**, qui sait représenter toutes les écritures du monde ainsi que les emojis, en utilisant de 1 à 4 octets par caractère.

Piège historique de MySQL : le jeu nommé `utf8` n'est **pas** un UTF-8 complet. C'est un ancien jeu limité à 3 octets par caractère (son vrai nom est `utf8mb3`), incapable de stocker les emojis et certains caractères rares. Le véritable UTF-8 s'appelle **`utf8mb4`** (*mb4* : jusqu'à 4 octets).

| Jeu | Octets par caractère | Emojis | À utiliser ? |
|---|---|---|---|
| `utf8mb4` | 1 à 4 | oui | **oui, toujours** |
| `utf8` / `utf8mb3` | 1 à 3 | non | non (obsolète) |
| `latin1` | 1 | non | non, sauf ancienne base à maintenir |

Depuis MySQL 8.0, `utf8mb4` est le jeu par défaut du serveur. Le préciser à la création de la base reste une bonne habitude : votre script fonctionnera de la même façon sur un serveur configuré autrement.

> Le jeu de caractères doit être cohérent **de bout en bout** : base, tables, mais aussi connexion du client. Une application qui se connecte en `latin1` à une base `utf8mb4` affichera des caractères corrompus. Au module 5, vous préciserez `charset=utf8mb4` dans la connexion de l'application.

## Collation : comment comparer et trier

La **collation** fixe les règles de **comparaison** et de **tri** des textes : `'a'` est-il égal à `'A'` ? `'é'` à `'e'` ? Où ranger `'Émile'` dans l'ordre alphabétique ?

Le nom d'une collation se décode ainsi :

| Partie | Signification |
|---|---|
| `utf8mb4` | jeu de caractères |
| `0900` | version 9.0.0 de l'algorithme Unicode de tri (UCA) |
| `ai` / `as` | *accent insensitive* / *accent sensitive* : ignore ou non les accents |
| `ci` / `cs` | *case insensitive* / *case sensitive* : ignore ou non la casse |
| `bin` | comparaison binaire, octet par octet |

Avec la collation par défaut de MySQL 8, `utf8mb4_0900_ai_ci`, les comparaisons ignorent **la casse et les accents** :

```sql
SELECT 'élève' = 'ELEVE';                                    -- 1 (vrai)
SELECT 'élève' = 'ELEVE' COLLATE utf8mb4_0900_as_cs;         -- 0 (faux)
```

En MySQL, une condition vraie vaut `1` et une condition fausse `0`.

Conséquence très concrète : avec `utf8mb4_0900_ai_ci`, la recherche `WHERE ville = 'paris'` trouve `Paris`, et une contrainte `UNIQUE` sur l'email refuse `Amina@Exemple.fr` si `amina@exemple.fr` existe déjà. C'est généralement ce que l'on souhaite pour un site web. Pour un code produit où la casse compte, choisissez une collation `_cs` ou `_bin` sur **cette colonne** :

```sql
CREATE TABLE coupons (
  code VARCHAR(20) COLLATE utf8mb4_bin NOT NULL PRIMARY KEY
);
```

> **Différence avec PostgreSQL.** Dans PostgreSQL, les comparaisons de textes sont par défaut **sensibles à la casse** : `'Paris' = 'paris'` est faux, et `LIKE` distingue les majuscules (d'où l'opérateur `ILIKE`). Dans MySQL, avec les collations `_ci` par défaut, `=` et `LIKE` ignorent la casse. Une requête migrée d'un SGBD à l'autre peut donc renvoyer un résultat différent.

## Bases, schémas et noms

**En MySQL, une base est un schéma.** `CREATE SCHEMA librairie` et `CREATE DATABASE librairie` sont strictement équivalents. Une même connexion peut lire plusieurs bases du serveur en préfixant les tables : `SELECT * FROM autre_base.clients;`.

> **Différence avec PostgreSQL.** PostgreSQL a trois niveaux : la **base** contient des **schémas** (par défaut `public`), qui contiennent les tables. Une connexion PostgreSQL ne voit qu'une seule base. Un « schéma » MySQL correspond donc plutôt à une base PostgreSQL.

Quelques règles pour nommer bases, tables et colonnes :

- écrivez en **minuscules**, avec des tirets bas : `lignes_commande`, `date_commande` (*snake_case*) ;
- sous Linux, MySQL distingue la casse des noms de **tables** (ce sont des fichiers) ; sous Windows et macOS, non : les minuscules évitent toute surprise lors d'un changement de serveur ;
- évitez les accents, espaces et mots réservés (`order`, `group`, `key`…).

Si un nom pose problème, MySQL permet de l'entourer d'**accents graves** (*backticks*) :

```sql
SELECT `order`, `date de création` FROM `vieille table`;
```

> **Différence avec PostgreSQL.** PostgreSQL entoure les noms de **guillemets doubles** (`"order"`). En MySQL, par défaut, les guillemets doubles délimitent une **chaîne de caractères**, comme les apostrophes. Pour un code portable, réservez les apostrophes aux textes et évitez les noms qui nécessitent d'être entourés.

## Supprimer une base

```sql
DROP DATABASE IF EXISTS essai;
```

`DROP DATABASE` supprime **immédiatement et définitivement** la base, toutes ses tables et leurs données, sans demander de confirmation et sans possibilité d'annulation. Avant de l'utiliser sur une base réelle, assurez-vous d'avoir une sauvegarde récente (module 5) et vérifiez deux fois le nom.

## À retenir

- Créez vos bases avec `CHARACTER SET utf8mb4` et une collation `utf8mb4_…` ; `utf8` (alias de `utf8mb3`) est un faux UTF-8.
- La collation définit comparaisons et tris ; `utf8mb4_0900_ai_ci` ignore casse et accents.
- Une colonne peut avoir sa propre collation (`utf8mb4_bin` pour un code sensible à la casse).
- En MySQL, base et schéma sont synonymes ; les noms spéciaux s'entourent d'accents graves.
- `DROP DATABASE` est définitif : sauvegarde d'abord.

## Exercices

### Exercice 1 — Créer la base du projet

Créez (si elle n'existe pas) une base `reservations` en `utf8mb4` avec la collation `utf8mb4_0900_ai_ci`, puis vérifiez ses options.

```solution-sql
CREATE DATABASE IF NOT EXISTS reservations
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;
SHOW CREATE DATABASE reservations;
```

### Exercice 2 — Prévoir le résultat

Avec la collation `utf8mb4_0900_ai_ci`, que valent `'Zoé' = 'zoe'`, `'Zoé' = 'zoe' COLLATE utf8mb4_0900_as_ci` et `'Zoé' LIKE 'z%'` ?

```solution-text
- 'Zoé' = 'zoe' vaut 1 : la collation ignore la casse (ci) et les accents (ai).
- Avec utf8mb4_0900_as_ci, les accents comptent mais pas la casse : 'é' ≠ 'e', donc 0.
- 'Zoé' LIKE 'z%' vaut 1 : LIKE suit la même collation et ignore la casse.
```

### Exercice 3 — Un emoji refusé

Une ancienne table en `utf8` refuse l'avis « Super livre 👍 ». Expliquez pourquoi et proposez une solution.

```solution-text
utf8 est l'alias de utf8mb3, limité à 3 octets par caractère ; un emoji en demande 4.
Il faut convertir la table en utf8mb4, par exemple :
ALTER TABLE avis CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
(à tester d'abord sur une copie et après une sauvegarde), et vérifier que la connexion
de l'application utilise aussi utf8mb4.
```
"""

M2_L2 = r"""
## Pourquoi bien choisir ses types ?

Chaque colonne a un **type** qui détermine les valeurs acceptées, la place occupée sur le disque et les opérations possibles. Un bon type, c'est une base qui **refuse les données absurdes** (un prix « douze » ou une date au 31 février) et des index plus compacts, donc plus rapides.

## Les nombres entiers

| Type | Octets | Plage signée | Plage `UNSIGNED` |
|---|---|---|---|
| `TINYINT` | 1 | -128 à 127 | 0 à 255 |
| `SMALLINT` | 2 | -32 768 à 32 767 | 0 à 65 535 |
| `MEDIUMINT` | 3 | environ ± 8,3 millions | 0 à environ 16,7 millions |
| `INT` | 4 | environ ± 2,1 milliards | 0 à environ 4,3 milliards |
| `BIGINT` | 8 | environ ± 9,2 × 10¹⁸ | 0 à environ 1,8 × 10¹⁹ |

L'attribut **`UNSIGNED`** (non signé) interdit les nombres négatifs et double la plage positive : idéal pour un identifiant, un stock ou une quantité.

```sql
stock    SMALLINT UNSIGNED NOT NULL DEFAULT 0,
quantite SMALLINT UNSIGNED NOT NULL
```

> Vous croiserez dans d'anciens scripts des écritures comme `INT(11)`. Le nombre entre parenthèses n'a jamais limité la valeur : c'était une simple « largeur d'affichage », désormais dépréciée. Écrivez `INT`.

## Les nombres décimaux

- **`DECIMAL(p, s)`** stocke un nombre **exact** de `p` chiffres dont `s` après la virgule : `DECIMAL(6, 2)` va de -9999.99 à 9999.99. C'est **le** type des montants d'argent.
- **`FLOAT`** et **`DOUBLE`** stockent des nombres **approchés** (virgule flottante) : parfaits pour des mesures scientifiques, à proscrire pour de l'argent, car `0.1 + 0.2` n'y vaut pas exactement `0.3`.

```sql
prix DECIMAL(6, 2) NOT NULL   -- 12.50 est stocké exactement
```

MySQL affiche toujours un `DECIMAL` avec toutes ses décimales : `12.5` inséré dans `DECIMAL(6, 2)` s'affiche `12.50`.

## Les textes

| Type | Usage |
|---|---|
| `CHAR(n)` | longueur fixe de `n` caractères (au plus 255) : codes de pays `FR`, codes postaux… |
| `VARCHAR(n)` | longueur variable, au plus `n` **caractères** : noms, emails, titres |
| `TEXT` | texte long (jusqu'à 64 Ko) : descriptions, avis |
| `MEDIUMTEXT`, `LONGTEXT` | textes très longs (jusqu'à 16 Mo et 4 Go) |
| `ENUM('a', 'b', …)` | une valeur parmi une liste fixe |

`VARCHAR` est le choix par défaut. Donnez-lui une limite réaliste : `VARCHAR(255)` pour un email, `VARCHAR(50)` pour un prénom. Les colonnes `TEXT` ont des limites (pas d'index complet sans préciser une longueur de préfixe) : réservez-les aux textes vraiment longs.

`ENUM` limite une colonne à quelques valeurs :

```sql
statut ENUM('en_attente', 'payee', 'expediee', 'annulee') NOT NULL DEFAULT 'en_attente'
```

En mode strict, insérer `'livree'` provoque une erreur. Pratique, mais ajouter une valeur à la liste impose un `ALTER TABLE` ; pour une liste susceptible d'évoluer souvent, préférez une table de référence avec une clé étrangère.

## Les dates et heures

| Type | Contenu | Exemple |
|---|---|---|
| `DATE` | une date | `'2026-11-05'` |
| `TIME` | une heure (ou une durée) | `'14:30:00'` |
| `DATETIME` | date et heure, sans fuseau | `'2026-11-05 14:30:00'` |
| `TIMESTAMP` | date et heure converties en UTC pour le stockage | `'2026-11-05 14:30:00'` |
| `YEAR` | une année | `2026` |

Le format est toujours `'AAAA-MM-JJ HH:MM:SS'`. Différences entre les deux types date-heure :

- `DATETIME` stocke la valeur **telle quelle** et couvre les années 1000 à 9999 ;
- `TIMESTAMP` convertit la valeur en UTC à l'enregistrement et la reconvertit dans le **fuseau horaire de la session** à la lecture ; sa plage est limitée de 1970 à **janvier 2038**.

Pour une date d'événement (une réservation, une naissance), utilisez `DATE` ou `DATETIME`. Pour horodater automatiquement une ligne :

```sql
cree_le    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
modifie_le DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
```

`ON UPDATE CURRENT_TIMESTAMP`, propre à MySQL, met la colonne à jour à chaque modification de la ligne.

## Booléens et JSON

MySQL n'a pas de vrai type booléen : **`BOOLEAN` est un synonyme de `TINYINT(1)`**. `TRUE` vaut `1` et `FALSE` vaut `0`.

```sql
newsletter BOOLEAN NOT NULL DEFAULT FALSE
```

Le type **`JSON`** stocke un document JSON validé à l'insertion. Il dépanne pour des données réellement variables (options d'un produit), mais ne remplace pas des colonnes bien typées : on ne peut pas y poser de clé étrangère.

## Le mode strict

Avec le mode strict (`STRICT_TRANS_TABLES`, actif par défaut dans MySQL 8), une valeur invalide provoque une **erreur** :

```sql
CREATE TABLE test_types (n TINYINT UNSIGNED, nom VARCHAR(5));
INSERT INTO test_types VALUES (300, 'Amina');      -- erreur : 300 dépasse 255
INSERT INTO test_types VALUES (12, 'Alexandre');   -- erreur : texte trop long
```

Sans mode strict, MySQL **tronquerait** silencieusement les valeurs (255 et `'Alexa'`) avec un simple avertissement. Si vous héritez d'un serveur configuré ainsi, c'est une source classique de données corrompues.

## Comparaison avec PostgreSQL

| Besoin | MySQL | PostgreSQL |
|---|---|---|
| Entier auto-incrémenté | `INT UNSIGNED AUTO_INCREMENT` | `integer GENERATED ALWAYS AS IDENTITY` (ou `serial`) |
| Petit entier | `TINYINT`, `SMALLINT` | `smallint` (pas de `TINYINT`) |
| Entier positif | `UNSIGNED` | pas d'`UNSIGNED` : utiliser `CHECK (x >= 0)` |
| Montant | `DECIMAL(8, 2)` | `numeric(8, 2)` |
| Texte | `VARCHAR(n)`, `TEXT` | `varchar(n)`, `text` (sans limite pratique) |
| Date et heure | `DATETIME` / `TIMESTAMP` | `timestamp` / `timestamptz` |
| Booléen | `BOOLEAN` = `TINYINT(1)` | vrai type `boolean` |
| Liste de valeurs | `ENUM(...)` dans la colonne | `CREATE TYPE ... AS ENUM` |
| JSON | `JSON` | `json` et `jsonb` (indexable) |

## À retenir

- Entiers : choisissez la taille utile et ajoutez `UNSIGNED` pour les valeurs jamais négatives.
- Argent : **`DECIMAL`**, jamais `FLOAT` ou `DOUBLE`.
- Textes : `VARCHAR(n)` par défaut, `TEXT` pour les longs contenus, `ENUM` pour une petite liste stable.
- Dates : `DATE`, `DATETIME` ; `TIMESTAMP` dépend du fuseau de la session et s'arrête en 2038.
- `BOOLEAN` est un `TINYINT(1)` ; gardez le **mode strict** activé.

## Exercices

### Exercice 1 — Choisir les types

Proposez un type pour : l'âge d'une personne, le prix d'une nuit d'hôtel, un code postal français, la date d'arrivée d'un séjour, une note de 1 à 5 étoiles, la description d'un logement.

```solution-text
- Âge : TINYINT UNSIGNED (0 à 255 suffit largement).
- Prix d'une nuit : DECIMAL(7, 2) (montant exact, jusqu'à 99 999.99).
- Code postal : CHAR(5) — c'est un code, pas un nombre (75001, mais aussi 01000 avec son zéro initial).
- Date d'arrivée : DATE.
- Note de 1 à 5 : TINYINT UNSIGNED avec CHECK (note BETWEEN 1 AND 5).
- Description : TEXT.
```

### Exercice 2 — Le piège du code postal

Pourquoi stocker le code postal `01000` (Bourg-en-Bresse) dans une colonne `INT` est-il une erreur ?

```solution-text
Un INT ne conserve pas les zéros initiaux : 01000 serait enregistré et affiché 1000.
De plus, on ne fait jamais de calcul sur un code postal. C'est un identifiant textuel :
CHAR(5) (ou VARCHAR(10) pour accepter des codes étrangers) est le bon choix.
```

### Exercice 3 — Traduire depuis PostgreSQL

Traduisez en MySQL cette définition de colonnes PostgreSQL : `id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY, actif boolean NOT NULL DEFAULT true, montant numeric(8,2) NOT NULL CHECK (montant >= 0), cree_le timestamp NOT NULL DEFAULT now()`.

```solution-sql
id      INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
actif   BOOLEAN NOT NULL DEFAULT TRUE,
montant DECIMAL(8, 2) NOT NULL CHECK (montant >= 0),
cree_le DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
```
"""

M2_L3 = r"""
## La structure d'un CREATE TABLE MySQL

Voici la table des clients de la librairie :

```sql
CREATE TABLE clients (
  id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
  prenom     VARCHAR(50)  NOT NULL,
  nom        VARCHAR(50)  NOT NULL,
  email      VARCHAR(255) NOT NULL,
  ville      VARCHAR(80)  NULL,
  inscrit_le DATE         NOT NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uq_clients_email (email)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_0900_ai_ci;
```

- **`AUTO_INCREMENT`** : si vous n'indiquez pas d'`id` à l'insertion, MySQL prend le compteur de la table et l'augmente de 1. Une table n'a qu'une colonne `AUTO_INCREMENT`, qui doit être indexée (en pratique, la clé primaire).
- **`PRIMARY KEY (id)`** : identifie chaque ligne ; implique `NOT NULL` et unicité.
- **`UNIQUE KEY uq_clients_email (email)`** : deux clients ne peuvent pas avoir le même email. Nommer la contrainte rend les messages d'erreur lisibles.
- **`ENGINE = InnoDB`** : le moteur (c'est celui par défaut, mais l'écrire documente le choix).
- `DEFAULT CHARSET` et `COLLATE` : facultatifs si la base les définit déjà ; la table en hérite.

## Les contraintes

| Contrainte | Rôle |
|---|---|
| `NOT NULL` | valeur obligatoire |
| `DEFAULT valeur` | valeur utilisée si la colonne est absente de l'`INSERT` |
| `PRIMARY KEY` | identifiant unique de la ligne |
| `UNIQUE` | pas de doublon dans la colonne (les `NULL` restent autorisés) |
| `CHECK (condition)` | condition vérifiée à chaque écriture |
| `FOREIGN KEY … REFERENCES` | la valeur doit exister dans une autre table |

> Les contraintes `CHECK` ne sont réellement **appliquées** qu'à partir de MySQL 8.0.16. Les versions antérieures les acceptaient dans la syntaxe… puis les ignoraient. Méfiez-vous des vieux serveurs.

## Le catalogue et les commandes

```sql
CREATE TABLE livres (
  id     INT UNSIGNED NOT NULL AUTO_INCREMENT,
  titre  VARCHAR(200) NOT NULL,
  auteur VARCHAR(100) NOT NULL,
  genre  VARCHAR(40)  NOT NULL,
  prix   DECIMAL(6, 2) NOT NULL,
  stock  SMALLINT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY (id),
  CONSTRAINT ck_livres_prix CHECK (prix >= 0)
) ENGINE = InnoDB;

CREATE TABLE commandes (
  id            INT UNSIGNED NOT NULL AUTO_INCREMENT,
  client_id     INT UNSIGNED NOT NULL,
  date_commande DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  statut        ENUM('en_attente', 'payee', 'expediee', 'annulee') NOT NULL DEFAULT 'en_attente',
  PRIMARY KEY (id),
  CONSTRAINT fk_commandes_client FOREIGN KEY (client_id)
    REFERENCES clients (id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE
) ENGINE = InnoDB;

CREATE TABLE lignes_commande (
  commande_id   INT UNSIGNED NOT NULL,
  livre_id      INT UNSIGNED NOT NULL,
  quantite      SMALLINT UNSIGNED NOT NULL,
  prix_unitaire DECIMAL(6, 2) NOT NULL,
  PRIMARY KEY (commande_id, livre_id),
  CONSTRAINT ck_lignes_quantite CHECK (quantite > 0),
  CONSTRAINT fk_lignes_commande FOREIGN KEY (commande_id)
    REFERENCES commandes (id) ON DELETE CASCADE,
  CONSTRAINT fk_lignes_livre FOREIGN KEY (livre_id)
    REFERENCES livres (id)
) ENGINE = InnoDB;
```

Les tables doivent être créées **dans l'ordre des dépendances** : `clients` et `livres` d'abord, puis `commandes`, puis `lignes_commande`. Une clé étrangère ne peut pas référencer une table qui n'existe pas encore.

## Comprendre les clés étrangères

Une **clé étrangère** (*foreign key*) relie une colonne à la clé primaire d'une autre table. InnoDB vérifie alors à chaque écriture que la relation reste cohérente.

Les **actions référentielles** disent quoi faire quand la ligne parente change :

| Action | Si le parent est supprimé (`ON DELETE`) ou modifié (`ON UPDATE`) |
|---|---|
| `RESTRICT` / `NO ACTION` | refuser l'opération tant que des lignes enfants existent (par défaut) |
| `CASCADE` | répercuter : supprimer ou modifier aussi les lignes enfants |
| `SET NULL` | mettre la colonne enfant à `NULL` (elle doit l'accepter) |

Ici, on ne peut pas supprimer un client qui a des commandes (`RESTRICT`), mais supprimer une commande supprime ses lignes (`CASCADE`) : une ligne de commande n'a pas de sens seule.

Trois règles propres à MySQL :

1. La colonne enfant et la colonne parente doivent avoir **exactement le même type**, signe compris : `INT UNSIGNED` des deux côtés. Un `INT` qui référence un `INT UNSIGNED` est refusé.
2. InnoDB a besoin d'un **index** sur la colonne enfant ; s'il n'en existe pas, il le **crée automatiquement**.
3. Les clés étrangères n'existent qu'avec **InnoDB**.

## Une clé primaire composée

Dans `lignes_commande`, la clé primaire porte sur **deux colonnes** : `(commande_id, livre_id)`. Un même livre ne peut donc apparaître qu'une fois par commande ; pour en commander deux, on augmente `quantite`. Cette table réalise une relation **plusieurs-à-plusieurs** : une commande contient plusieurs livres, un livre figure dans plusieurs commandes.

Remarquez aussi `prix_unitaire` : on recopie le prix **au moment de la commande**. Si le prix du livre change demain, les anciennes commandes gardent le montant réellement payé.

## Vérifier et modifier une table

```sql
SHOW TABLES;
DESCRIBE commandes;
SHOW CREATE TABLE lignes_commande\G
```

`ALTER TABLE` modifie une table existante :

```sql
ALTER TABLE clients ADD COLUMN telephone VARCHAR(20) NULL AFTER email;
ALTER TABLE clients MODIFY COLUMN telephone VARCHAR(25) NULL;
ALTER TABLE clients RENAME COLUMN telephone TO tel;
ALTER TABLE clients DROP COLUMN tel;
ALTER TABLE livres ADD CONSTRAINT ck_livres_stock CHECK (stock < 10000);
```

`AFTER email` (propre à MySQL) place la nouvelle colonne à un endroit précis ; sans lui, elle est ajoutée en dernier. `MODIFY` redéfinit la colonne entièrement : répétez `NOT NULL`, `DEFAULT`… sinon ils sont perdus.

> **Différence avec PostgreSQL.** PostgreSQL permet d'annuler un `CREATE TABLE` ou un `ALTER TABLE` dans une transaction (`ROLLBACK`). En MySQL, les instructions de structure (`CREATE`, `ALTER`, `DROP`…) provoquent une **validation implicite** : elles ne s'annulent pas. Testez vos modifications de structure sur une copie.

## Le compteur AUTO_INCREMENT

Quelques comportements à connaître :

- les identifiants ne sont **jamais réutilisés** : si vous supprimez le client 6, le prochain aura l'identifiant 7 ;
- une insertion annulée (erreur, `ROLLBACK`) peut **consommer** un numéro : il peut y avoir des « trous » ;
- `LAST_INSERT_ID()` renvoie le dernier identifiant généré **par votre connexion** (module 3).

Ne donnez donc jamais de sens aux numéros (« le client 100 est le centième inscrit ») : ce sont de simples identifiants.

## À retenir

- `CREATE TABLE … ENGINE = InnoDB` avec `id INT UNSIGNED NOT NULL AUTO_INCREMENT` et `PRIMARY KEY (id)`.
- Nommez vos contraintes (`uq_…`, `ck_…`, `fk_…`) : les erreurs deviennent lisibles.
- Une clé étrangère exige des types identiques (signe compris) ; InnoDB crée l'index manquant.
- `ON DELETE RESTRICT` protège les parents ; `ON DELETE CASCADE` supprime les enfants.
- Les instructions de structure ne s'annulent pas en MySQL (validation implicite).

## Exercices

### Exercice 1 — Table des avis

Créez une table `avis` : identifiant auto-incrémenté, client (obligatoire), livre (obligatoire), note de 1 à 5, commentaire facultatif, date de publication remplie automatiquement. Un client ne peut laisser qu'un avis par livre. Supprimer un livre supprime ses avis.

```solution-sql
CREATE TABLE avis (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  client_id   INT UNSIGNED NOT NULL,
  livre_id    INT UNSIGNED NOT NULL,
  note        TINYINT UNSIGNED NOT NULL,
  commentaire TEXT NULL,
  publie_le   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_avis_client_livre (client_id, livre_id),
  CONSTRAINT ck_avis_note CHECK (note BETWEEN 1 AND 5),
  CONSTRAINT fk_avis_client FOREIGN KEY (client_id) REFERENCES clients (id),
  CONSTRAINT fk_avis_livre FOREIGN KEY (livre_id) REFERENCES livres (id) ON DELETE CASCADE
) ENGINE = InnoDB;
```

### Exercice 2 — Trouver l'erreur

Pourquoi MySQL refuse-t-il cette table ? Corrigez-la.

```sql
CREATE TABLE paiements (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  commande_id INT NOT NULL,
  montant     DECIMAL(8, 2) NOT NULL,
  CONSTRAINT fk_paiements_commande FOREIGN KEY (commande_id) REFERENCES commandes (id)
) ENGINE = InnoDB;
```

```solution-sql
-- commandes.id est INT UNSIGNED, mais commande_id est INT (signé) :
-- les deux colonnes d'une clé étrangère doivent avoir exactement le même type.
CREATE TABLE paiements (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  commande_id INT UNSIGNED NOT NULL,
  montant     DECIMAL(8, 2) NOT NULL,
  CONSTRAINT fk_paiements_commande FOREIGN KEY (commande_id) REFERENCES commandes (id)
) ENGINE = InnoDB;
```

### Exercice 3 — Faire évoluer une table

Ajoutez à `livres` une colonne `isbn` de 13 caractères, facultative mais unique, placée juste après le titre.

```solution-sql
ALTER TABLE livres
  ADD COLUMN isbn CHAR(13) NULL AFTER titre,
  ADD CONSTRAINT uq_livres_isbn UNIQUE (isbn);
-- Plusieurs livres peuvent rester sans ISBN : UNIQUE accepte plusieurs NULL.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Sur quel port un serveur MySQL écoute-t-il par défaut ?", None,
     ["5432", "3306", "8080", "1433"], [1],
     "3306 est le port par défaut de MySQL. 5432 est celui de PostgreSQL, 1433 celui de SQL Server et 8080 un port web courant."),
    ("single", "Quel est le rôle de MySQL Workbench ?", None,
     ["C'est le serveur qui stocke les données", "C'est un client graphique pour écrire des requêtes et administrer le serveur",
      "C'est un moteur de stockage", "C'est un hébergeur en ligne"], [1],
     "Workbench est un client : il se connecte au serveur MySQL (mysqld), qui lui seul stocke les données et exécute les requêtes."),
    ("single", "Quel moteur de stockage faut-il utiliser pour bénéficier des transactions et des clés étrangères ?", None,
     ["MyISAM", "MEMORY", "InnoDB", "CSV"], [2],
     "InnoDB, le moteur par défaut, gère transactions, clés étrangères et verrouillage par ligne. MyISAM n'a ni transactions ni clés étrangères."),
    ("true_false", "En MySQL, CREATE SCHEMA et CREATE DATABASE sont synonymes.", None,
     ["Vrai", "Faux"], [0],
     "Dans MySQL, un schéma est une base de données. En PostgreSQL au contraire, une base contient plusieurs schémas."),
    ("single", "Pourquoi éviter la commande mysql -u root -pMonSecret ?", None,
     ["Elle ne fonctionne pas", "Le mot de passe apparaît en clair dans l'historique et la liste des processus",
      "Elle se connecte à une autre base", "Elle désactive le chiffrement"], [1],
     "Avec -p seul, le client demande le mot de passe sans l'afficher. Collé à l'option, il reste visible dans l'historique du terminal et dans la liste des processus."),
    ("multiple", "Quelles bases sont des bases système de MySQL, à ne pas modifier à la main ?", None,
     ["mysql", "information_schema", "librairie", "performance_schema"], [0, 1, 3],
     "mysql (comptes et droits), information_schema (description des bases) et performance_schema (mesures) sont gérées par le serveur. librairie est une base utilisateur."),
    ("single", "Dans le client mysql, que fait \\G à la place du point-virgule ?", "SHOW CREATE TABLE clients\\G",
     ["Il exécute la requête en arrière-plan", "Il affiche le résultat verticalement, une colonne par ligne",
      "Il enregistre le résultat dans un fichier", "Il annule l'instruction"], [1],
     "\\G termine l'instruction comme ; mais affiche chaque colonne sur sa propre ligne : idéal pour les résultats larges comme SHOW CREATE TABLE."),
    ("single", "Quelle commande exécute un fichier de script depuis l'invite mysql> ?", None,
     ["RUN creation.sql;", "SOURCE creation.sql;", "EXECUTE creation.sql;", "IMPORT creation.sql;"], [1],
     "SOURCE (ou \\.) est une commande du client mysql qui lit et exécute un fichier. Depuis le terminal, on peut aussi écrire mysql -u root -p base < creation.sql."),
    ("single", "Quelle est l'équivalent MySQL de la méta-commande \\dt de psql (lister les tables) ?", None,
     ["SHOW TABLES;", "LIST TABLES;", "\\tables", "SELECT TABLES;"], [0],
     "SHOW TABLES liste les tables de la base courante. Les méta-commandes \\l, \\dt, \\d sont propres au client psql de PostgreSQL."),
    ("true_false", "Il est conseillé de désactiver STRICT_TRANS_TABLES pour éviter les erreurs à l'insertion.", None,
     ["Vrai", "Faux"], [1],
     "Sans mode strict, MySQL tronque ou remplace silencieusement les valeurs invalides : les erreurs disparaissent mais les données deviennent fausses. Gardez le mode strict."),
]

QUIZ_M2 = [
    ("single", "Quel jeu de caractères choisir pour stocker du texte en français avec des emojis ?", None,
     ["utf8", "latin1", "utf8mb4", "ascii"], [2],
     "utf8mb4 est le véritable UTF-8 (jusqu'à 4 octets). utf8 est un alias de utf8mb3, limité à 3 octets : il refuse les emojis."),
    ("single", "Avec la collation utf8mb4_0900_ai_ci, que vaut 'Héloïse' = 'heloise' ?", None,
     ["0", "1", "NULL", "Une erreur"], [1],
     "ai = insensible aux accents, ci = insensible à la casse : les deux textes sont considérés comme égaux, la comparaison vaut 1."),
    ("single", "Quel type utiliser pour un prix ?", None,
     ["FLOAT", "DOUBLE", "DECIMAL(8, 2)", "VARCHAR(10)"], [2],
     "DECIMAL stocke un nombre exact. FLOAT et DOUBLE sont approchés et créent des erreurs d'arrondi ; un VARCHAR empêche les calculs et accepte n'importe quoi."),
    ("multiple", "Quelles affirmations sur AUTO_INCREMENT sont exactes ?", None,
     ["Les identifiants supprimés sont réutilisés", "Une insertion annulée peut laisser un trou dans la numérotation",
      "LAST_INSERT_ID() renvoie le dernier identifiant généré par votre connexion", "Une table peut avoir plusieurs colonnes AUTO_INCREMENT"], [1, 2],
     "Le compteur ne recule jamais : pas de réutilisation, et des trous sont possibles. LAST_INSERT_ID() est propre à chaque connexion. Une table n'a qu'une colonne AUTO_INCREMENT."),
    ("single", "Pourquoi cette clé étrangère est-elle refusée ?", "-- commandes.id est INT UNSIGNED\nclient_ref INT NOT NULL,\nFOREIGN KEY (client_ref) REFERENCES commandes (id)",
     ["Il manque ON DELETE", "Les types diffèrent : INT et INT UNSIGNED",
      "Une clé étrangère ne peut pas être NOT NULL", "Le nom de la colonne doit être id"], [1],
     "MySQL exige des types identiques, signe compris, pour les deux colonnes d'une clé étrangère. ON DELETE est facultatif (RESTRICT par défaut)."),
    ("single", "Avec ON DELETE CASCADE sur lignes_commande.commande_id, que se passe-t-il quand on supprime une commande ?", None,
     ["La suppression est refusée", "Les lignes de la commande sont supprimées aussi",
      "Les lignes gardent commande_id à NULL", "Rien ne se passe pour les lignes"], [1],
     "CASCADE répercute la suppression du parent sur ses enfants. RESTRICT la refuserait, SET NULL mettrait la colonne à NULL."),
    ("true_false", "En MySQL, BOOLEAN est un vrai type distinct, comme en PostgreSQL.", None,
     ["Vrai", "Faux"], [1],
     "BOOLEAN est un synonyme de TINYINT(1) : TRUE vaut 1 et FALSE vaut 0. PostgreSQL possède un vrai type boolean."),
    ("single", "Quel type a une plage limitée à janvier 2038 et dépend du fuseau horaire de la session ?", None,
     ["DATE", "DATETIME", "TIMESTAMP", "YEAR"], [2],
     "TIMESTAMP stocke en UTC et convertit selon le fuseau de la session ; sa plage s'arrête en 2038. DATETIME stocke la valeur telle quelle, de l'an 1000 à 9999."),
    ("single", "En MySQL (configuration par défaut), comment entourer un nom de colonne qui est un mot réservé, comme order ?", None,
     ["\"order\"", "'order'", "`order`", "[order]"], [2],
     "MySQL utilise les accents graves (backticks). Les guillemets doubles délimitent une chaîne par défaut ; les crochets sont propres à SQL Server ; PostgreSQL utilise les guillemets doubles."),
    ("single", "Que se passe-t-il si l'on exécute ROLLBACK après un ALTER TABLE dans une transaction MySQL ?", None,
     ["La modification de structure est annulée", "La modification reste : ALTER TABLE a provoqué une validation implicite",
      "MySQL redémarre", "La table est supprimée"], [1],
     "En MySQL, les instructions de structure (CREATE, ALTER, DROP) valident implicitement la transaction : elles ne s'annulent pas. PostgreSQL, lui, permet d'annuler ces instructions."),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir et installer MySQL",
        "description": "Comprendre l'architecture de MySQL, installer le serveur et Workbench, prendre en main le client.",
        "status": "published",
        "lessons": [
            ("decouvrir-mysql", "Découvrir MySQL",
             "SGBD client-serveur, bases et schémas, InnoDB, MariaDB et PostgreSQL.", M1_L1, 25),
            ("installer-mysql", "Installer MySQL Server et MySQL Workbench",
             "Windows, macOS, Linux, Docker, sécurisation et première connexion.", M1_L2, 35),
            ("client-mysql-workbench", "Prendre en main le client mysql et Workbench",
             "Explorer le serveur, décrire une table, exécuter un script, lire une erreur.", M1_L3, 30),
        ],
        "quiz": ("Quiz — Découvrir et installer MySQL", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Créer une base et ses tables",
        "description": "Jeux de caractères et collations, types MySQL, tables InnoDB, AUTO_INCREMENT et clés étrangères.",
        "status": "published",
        "lessons": [
            ("base-utf8mb4-collations", "Créer une base : utf8mb4 et collations",
             "CREATE DATABASE, jeux de caractères, collations, nommage.", M2_L1, 35),
            ("types-mysql", "Les types de données MySQL",
             "Entiers, DECIMAL, textes, ENUM, dates, BOOLEAN, JSON et mode strict.", M2_L2, 35),
            ("create-table-innodb", "Créer des tables InnoDB reliées",
             "AUTO_INCREMENT, contraintes, clés étrangères, ALTER TABLE.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Créer une base et ses tables", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Manipuler et interroger les données",
        "description": "Insérer, lire, modifier et supprimer, utiliser les transactions, puis réviser jointures et agrégations.",
        "status": "published",
        "lessons": [
            ("insert-select", "Insérer et lire des données",
             "INSERT, LAST_INSERT_ID, ON DUPLICATE KEY UPDATE, SELECT à la mode MySQL.", _m35.M3_L1, 35),
            ("update-delete-transactions", "Modifier, supprimer et utiliser les transactions",
             "UPDATE, DELETE, Safe Updates, START TRANSACTION, COMMIT et ROLLBACK.", _m35.M3_L2, 35),
            ("jointures-agregations", "Jointures et agrégations : rappel et spécificités",
             "JOIN, LEFT JOIN, GROUP BY, GROUP_CONCAT, dates et fonctions de fenêtrage.", _m35.M3_L3, 40),
        ],
        "quiz": ("Quiz — Manipuler et interroger les données", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Index, EXPLAIN, vues et procédures",
        "description": "Accélérer les requêtes avec les index, lire un plan d'exécution, enregistrer vues et procédures stockées.",
        "status": "published",
        "lessons": [
            ("index", "Comprendre et créer des index",
             "B-tree, index InnoDB, index composés, coût des index.", _m35.M4_L1, 35),
            ("explain-optimisation", "Lire EXPLAIN et optimiser une requête",
             "Plan d'exécution, type d'accès, conditions qui empêchent l'usage d'un index.", _m35.M4_L2, 35),
            ("vues-procedures", "Vues, procédures stockées et déclencheurs",
             "CREATE VIEW, DELIMITER, paramètres IN/OUT, SIGNAL, fonctions et triggers.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Index, EXPLAIN, vues et procédures", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Sécuriser, sauvegarder et connecter une application",
        "description": "Utilisateurs et droits, sauvegardes avec mysqldump, requêtes préparées, puis le mini-projet de réservation.",
        "status": "published",
        "lessons": [
            ("utilisateurs-droits-sauvegarde", "Utilisateurs, droits et sauvegardes",
             "CREATE USER, GRANT, rôles, moindre privilège, mysqldump et restauration.", _m35.M5_L1, 40),
            ("application-requetes-preparees", "Se connecter depuis une application",
             "Injection SQL, requêtes préparées avec PHP (PDO) et Python, transactions.", _m35.M5_L2, 35),
            ("mini-projet-reservation", "Mini-projet : la base d'un site de réservation",
             "Schéma, données, index, vue, procédure de réservation, droits et sauvegarde.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Sécuriser, sauvegarder et connecter une application", _m35.QUIZ_M5),
    },
]
