"""Contenu de la formation « PostgreSQL » (SMK Academy), niveau intermédiaire.

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content postgresql --json`
l'exporte dans content/build/postgresql.json.

Toutes les requêtes s'appliquent à la même petite base « boutique » (clients, catégories,
produits, commandes, lignes de commande), créée en entier dans la leçon 1.
Aucun serveur PostgreSQL n'était disponible pendant la rédaction : les requêtes ont été relues
à la main ; les résultats affichés (blocs ```text) ont été recalculés avec sqlite3 sur les
mêmes données lorsque la requête est portable (voir content/reports/postgresql.md).

Markdown : blocs ```sql pour les requêtes, ```text pour les résultats,
```solution-sql pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("postgresql_m3_m5", _Path(__file__).with_name("postgresql_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "postgresql",
    "title": "PostgreSQL",
    "subtitle": "Une base relationnelle robuste et complète.",
    "description": (
        "Passez du SQL standard à un usage professionnel de PostgreSQL. Vous apprendrez à choisir les bons "
        "types (identité, numeric, timestamptz, jsonb, tableaux, uuid), à protéger vos données par des "
        "contraintes, à accélérer les requêtes avec les index et EXPLAIN, puis à écrire des CTE, des "
        "fonctions de fenêtrage, des vues, des transactions, des fonctions PL/pgSQL et des triggers. "
        "La formation se termine par la sécurité (rôles, Row Level Security), la sauvegarde avec pg_dump "
        "et la conception complète du schéma d'une boutique en ligne."
    ),
    "category": "Bases de données",
    "category_slug": "bases-de-donnees",
    "topic": "PostgreSQL",
    "cover_label": "PG",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Modéliser un schéma avec les types et les contraintes de PostgreSQL",
        "Écrire des requêtes avancées : CTE, fonctions de fenêtrage, vues, jsonb et tableaux",
        "Utiliser index et transactions, et lire un plan d'exécution avec EXPLAIN",
        "Programmer côté serveur avec PL/pgSQL et les triggers",
        "Sécuriser et sauvegarder une base : rôles, Row Level Security, pg_dump",
    ],
    "prerequisites": [
        "SQL pour débutants (SELECT, jointures, GROUP BY, INSERT, UPDATE, DELETE)",
        "Savoir utiliser un terminal pour lancer une commande",
    ],
    "status": "published",
    "is_premium": False,
    "position": 26,
}

# ---------------------------------------------------------------------------
# Module 1 — Prendre en main PostgreSQL
# ---------------------------------------------------------------------------
M1_L1 = r"""
## PostgreSQL en quelques mots

**PostgreSQL** (prononcez « post-gres-Q-L », souvent abrégé en « Postgres ») est un système de gestion de bases de données relationnelles **libre** : son code est ouvert et sa licence permissive autorise un usage commercial sans frais. Il est réputé pour trois qualités :

- **la fiabilité** : transactions complètes, contraintes strictes, pas de troncature silencieuse des données ;
- **la conformité au standard SQL** : ce que vous avez appris dans « SQL pour débutants » s'applique tel quel ;
- **l'extensibilité** : types riches (`jsonb`, tableaux, intervalles…), index spécialisés, langages de fonctions, extensions.

Une nouvelle version majeure paraît environ une fois par an et chacune est maintenue pendant cinq ans. Les exemples de cette formation supposent **PostgreSQL 15 ou plus récent** ; quand une fonctionnalité dépend de la version, c'est signalé.

## L'architecture : serveur, bases, schémas

PostgreSQL fonctionne en **client-serveur** :

- le **serveur** (on parle aussi d'**instance** ou de *cluster*) est un programme qui tourne en permanence et écoute par défaut sur le **port 5432** ;
- les **clients** (le terminal `psql`, un outil graphique comme pgAdmin ou DBeaver, votre application) s'y connectent pour envoyer des requêtes.

Un même serveur héberge plusieurs **bases de données** totalement séparées. Chaque base contient des **schémas**, qui sont des espaces de noms regroupant tables, vues et fonctions. Toute base possède un schéma `public`, utilisé par défaut.

| Niveau | Exemple | Rôle |
|---|---|---|
| Serveur (instance) | `localhost:5432` | gère les connexions, la mémoire, les fichiers |
| Base de données | `boutique` | ensemble isolé de données |
| Schéma | `public`, `compta` | espace de noms à l'intérieur d'une base |
| Table | `public.produits` | les données elles-mêmes |

Une requête ne peut pas joindre directement deux bases différentes, mais elle peut joindre des tables de schémas différents d'une même base : `SELECT … FROM compta.factures JOIN public.clients …`.

## Installer et se connecter

Plusieurs options s'offrent à vous pour pratiquer :

1. **installer PostgreSQL** sur votre ordinateur depuis le site officiel postgresql.org (paquets pour Windows, macOS et Linux) ;
2. lancer l'image officielle `postgres` avec Docker si vous connaissez cet outil ;
3. utiliser un service en ligne proposant une base PostgreSQL gratuite pour l'apprentissage (les offres changent souvent : vérifiez les conditions du moment).

Le client en ligne de commande s'appelle **psql**. On s'y connecte en précisant l'hôte, le port, l'utilisateur et la base :

```bash
psql -h localhost -p 5432 -U postgres -d postgres
```

On peut aussi utiliser une **URI de connexion**, format que vous retrouverez dans toutes les applications :

```bash
psql "postgresql://postgres@localhost:5432/postgres"
```

> Ne mettez jamais un mot de passe en clair dans une commande ou un script : il resterait dans l'historique du terminal. Laissez psql le demander, ou utilisez le fichier `~/.pgpass` (droits `600`) vu au module 5.

## Les méta-commandes de psql

En plus des requêtes SQL (terminées par `;`), psql comprend des **méta-commandes** qui commencent par une barre oblique inverse et ne sont pas envoyées au serveur comme du SQL :

| Commande | Effet |
|---|---|
| `\l` | lister les bases |
| `\c boutique` | se connecter à la base `boutique` |
| `\dt` | lister les tables du schéma courant |
| `\d produits` | décrire une table (colonnes, index, contraintes) |
| `\di`, `\dv`, `\df`, `\du` | lister index, vues, fonctions, rôles |
| `\x` | basculer l'affichage vertical (pratique pour les lignes larges) |
| `\timing` | afficher la durée de chaque requête |
| `\pset null 'NULL'` | afficher le mot NULL au lieu d'une case vide |
| `\?` et `\h SELECT` | aide de psql et aide sur une commande SQL |
| `\q` | quitter |

## Créer la base de la formation

Toute la formation utilise une petite base de boutique en ligne. Créez-la puis connectez-vous :

```sql
CREATE DATABASE boutique;
ALTER DATABASE boutique SET timezone = 'Europe/Paris';
\c boutique
\pset null 'NULL'
```

La deuxième ligne fixe le fuseau horaire des sessions sur cette base, pour que les dates s'affichent comme dans la formation (leçon 3).

Exécutez ensuite ce script. Ne vous inquiétez pas des types inconnus (`bigint GENERATED ALWAYS AS IDENTITY`, `timestamptz`, `jsonb`, `text[]`) : ils sont expliqués dans les deux leçons suivantes.

```sql
DROP TABLE IF EXISTS lignes_commande, commandes, produits, categories, clients;

CREATE TABLE clients (
  id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  email   text NOT NULL UNIQUE,
  nom     text NOT NULL,
  ville   text,
  cree_le timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE categories (
  id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nom       text NOT NULL,
  parent_id bigint REFERENCES categories (id)
);

CREATE TABLE produits (
  id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nom          text NOT NULL,
  categorie_id bigint NOT NULL REFERENCES categories (id),
  prix         numeric(10, 2) NOT NULL CHECK (prix > 0),
  stock        integer NOT NULL DEFAULT 0 CHECK (stock >= 0),
  attributs    jsonb NOT NULL DEFAULT '{}',
  tags         text[] NOT NULL DEFAULT '{}'
);

CREATE TABLE commandes (
  id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  client_id bigint NOT NULL REFERENCES clients (id),
  passee_le timestamptz NOT NULL DEFAULT now(),
  statut    text NOT NULL DEFAULT 'en_attente'
            CHECK (statut IN ('en_attente', 'payee', 'expediee', 'livree', 'annulee'))
);

CREATE TABLE lignes_commande (
  commande_id   bigint NOT NULL REFERENCES commandes (id) ON DELETE CASCADE,
  produit_id    bigint NOT NULL REFERENCES produits (id),
  quantite      integer NOT NULL CHECK (quantite > 0),
  prix_unitaire numeric(10, 2) NOT NULL,
  PRIMARY KEY (commande_id, produit_id)
);

INSERT INTO clients (email, nom, ville, cree_le) VALUES
  ('ines@exemple.fr',  'Inès Garnier', 'Lyon',   '2026-01-10 09:00:00+01'),
  ('marc@exemple.fr',  'Marc Lemoine', 'Paris',  '2026-03-22 17:30:00+01'),
  ('julie@exemple.fr', 'Julie Caron',  'Lyon',   '2026-06-05 11:45:00+02'),
  ('omar@exemple.fr',  'Omar Fadel',   'Nantes', '2026-10-28 08:10:00+01');

INSERT INTO categories (nom, parent_id) VALUES
  ('Informatique', NULL),           -- id 1
  ('Ordinateurs portables', 1),     -- id 2
  ('Accessoires', 1),               -- id 3
  ('Souris', 3),                    -- id 4
  ('Maison', NULL),                 -- id 5
  ('Cuisine', 5);                   -- id 6

INSERT INTO produits (nom, categorie_id, prix, stock, attributs, tags) VALUES
  ('Portable Air 14',     2,  899.00,  5, '{"marque": "Nordis", "ram_go": 16}', '{bureautique,leger}'),
  ('Portable Pro 16',     2, 1499.00,  2, '{"marque": "Nordis", "ram_go": 32}', '{pro,creation}'),
  ('Souris sans fil',     4,   24.90, 40, '{"marque": "Klik", "couleur": "noir"}', '{sans-fil,bureautique}'),
  ('Clavier mécanique',   3,   79.00,  0, '{"marque": "Klik", "disposition": "azerty"}', '{gaming}'),
  ('Cafetière italienne', 6,   34.50, 12, '{"tasses": 6}', '{inox}'),
  ('Bouilloire',          6,   39.90,  8, '{"couleur": "blanc", "capacite_l": 1.7}', '{}');

INSERT INTO commandes (client_id, passee_le, statut) VALUES
  (1, '2026-09-03 10:15:00+02', 'livree'),      -- id 1
  (2, '2026-09-14 18:40:00+02', 'livree'),      -- id 2
  (1, '2026-10-02 09:05:00+02', 'livree'),      -- id 3
  (3, '2026-10-20 21:30:00+02', 'expediee'),    -- id 4
  (2, '2026-11-02 14:00:00+01', 'payee'),       -- id 5
  (1, '2026-11-04 08:20:00+01', 'en_attente');  -- id 6

INSERT INTO lignes_commande (commande_id, produit_id, quantite, prix_unitaire) VALUES
  (1, 1, 1, 899.00), (1, 3, 1, 24.90),
  (2, 5, 2, 34.50),
  (3, 3, 2, 24.90), (3, 4, 1, 79.00),
  (4, 2, 1, 1499.00),
  (5, 6, 1, 39.90), (5, 5, 1, 34.50),
  (6, 4, 1, 79.00);
```

Les identifiants ne sont pas écrits dans les `INSERT` : PostgreSQL les génère dans l'ordre d'insertion (1, 2, 3…) sur des tables neuves. Les commentaires `-- id n` vous aident à suivre les références. Si vous relancez le script, la première ligne supprime les tables et tout repart de zéro.

Remarquez aussi la clé primaire **composée** de `lignes_commande` : une commande ne peut contenir qu'une ligne par produit. Le prix unitaire y est recopié, car le prix du catalogue peut changer après la commande.

## Une première requête

```sql
SELECT id, nom, prix, stock
FROM produits
ORDER BY id;
```

```text
 id |         nom         |  prix   | stock
----+---------------------+---------+-------
  1 | Portable Air 14     |  899.00 |     5
  2 | Portable Pro 16     | 1499.00 |     2
  3 | Souris sans fil     |   24.90 |    40
  4 | Clavier mécanique   |   79.00 |     0
  5 | Cafetière italienne |   34.50 |    12
  6 | Bouilloire          |   39.90 |     8
(6 rows)
```

> Les résultats de cette formation sont reproduits tels que psql les affiche (format aligné par défaut) : titres de colonnes centrés, nombres alignés à droite et ligne de bilan comme `(6 rows)`. Ils ont été obtenus avec PostgreSQL 16 et le fuseau `Europe/Paris`.

Le type `numeric(10, 2)` affiche toujours deux décimales : `899.00` et non `899`.

## À retenir

- PostgreSQL est un SGBD relationnel libre, fiable et extensible, qui suit de près le standard SQL.
- Un serveur héberge plusieurs bases ; une base contient des schémas (`public` par défaut), qui contiennent les tables.
- `psql` est le client en ligne de commande ; ses méta-commandes (`\d`, `\dt`, `\x`, `\timing`…) facilitent l'exploration.
- Ne placez jamais de mot de passe en clair dans une commande ou un script.
- La base `boutique` (clients, catégories, produits, commandes, lignes de commande) sert d'exemple à toute la formation.

## Exercices

### Exercice 1 — Explorer la structure

Avec psql, affichez la liste des tables de la base `boutique`, puis la description complète de la table `lignes_commande`. Quelles contraintes y voyez-vous ?

```solution-sql
\dt
\d lignes_commande
-- \d affiche les colonnes et leurs types, puis :
--  - l'index de la clé primaire composée (commande_id, produit_id) ;
--  - la contrainte CHECK sur quantite (quantite > 0) ;
--  - les deux clés étrangères, vers commandes (avec ON DELETE CASCADE) et vers produits.
```

### Exercice 2 — Rappels SQL

Affichez le nom et le stock des produits en rupture de stock ou dont le stock est inférieur à 5, du plus petit stock au plus grand.

```solution-sql
SELECT nom, stock
FROM produits
WHERE stock < 5
ORDER BY stock;
-- Clavier mécanique (0), Portable Pro 16 (2)
```

### Exercice 3 — Schéma qualifié

Créez un schéma `compta`, puis interrogez la table des clients en écrivant son nom complet (schéma compris).

```solution-sql
CREATE SCHEMA compta;
SELECT nom, ville FROM public.clients;
-- Sans préfixe, PostgreSQL cherche les tables dans les schémas listés par
-- SHOW search_path; (par défaut : "$user", public).
```
"""

M1_L2 = r"""
## Pourquoi les types comptent

Chaque colonne a un **type** qui fixe les valeurs autorisées, la place occupée et les opérations possibles. PostgreSQL est **strict** : il refuse une valeur invalide plutôt que de la transformer en silence. Choisir le bon type, c'est déjà protéger ses données.

## Les entiers

| Type | Taille | Plage |
|---|---|---|
| `smallint` | 2 octets | de −32 768 à 32 767 |
| `integer` (ou `int`) | 4 octets | environ ± 2,1 milliards |
| `bigint` | 8 octets | environ ± 9,2 × 10¹⁸ |

`integer` convient à la plupart des quantités ; `bigint` est recommandé pour les identifiants d'une table qui peut beaucoup grossir. Un dépassement provoque une erreur, jamais un résultat faux :

```sql
SELECT 2147483647 + 1;
-- ERROR:  integer out of range
```

Écrivez `2147483647::bigint + 1` pour obtenir 2147483648.

> Selon la langue configurée sur votre serveur, les messages d'erreur peuvent s'afficher en français. Cette formation les cite en anglais, la langue par défaut de nombreuses installations.

## Les décimaux exacts : numeric

`numeric(p, s)` stocke un nombre **exact** de `p` chiffres significatifs dont `s` après la virgule. C'est le type des montants, des taux et de tout ce qui ne tolère pas d'erreur d'arrondi.

```sql
SELECT 12.345::numeric(5, 2);   -- 12.35 : arrondi à 2 décimales
SELECT 1234.5::numeric(5, 2);
-- ERROR:  numeric field overflow
-- DETAIL:  A field with precision 5, scale 2 must round to an absolute value less than 10^3.
```

Avec `numeric(5, 2)`, il reste 3 chiffres avant la virgule : la valeur maximale est 999.99. Un `numeric` sans précision accepte n'importe quel nombre de chiffres.

## Les flottants : real et double precision

`real` (4 octets) et `double precision` (8 octets) sont des nombres **à virgule flottante** : rapides, mais approximatifs, car la plupart des décimaux n'ont pas de représentation binaire exacte.

```sql
SELECT 0.1::double precision + 0.2::double precision = 0.3::double precision;  -- f (faux)
SELECT 0.1 + 0.2 = 0.3;                                                         -- t (vrai)
```

Dans la seconde requête, les littéraux `0.1`, `0.2` et `0.3` sont de type `numeric` : le calcul est exact. psql affiche les booléens sous la forme `t` et `f`. Réservez les flottants aux mesures scientifiques, jamais à l'argent.

## La division entière

Comme en SQL standard, la division de deux entiers est **entière** :

```sql
SELECT 7 / 2;          -- 3
SELECT 7 / 2.0;        -- 3.5 (le résultat est un numeric)
SELECT 7 % 2;          -- 1 : reste de la division
SELECT round(7 / 2.0, 1);  -- 3.5
```

Le piège typique est un pourcentage : `nb_ok / nb_total * 100` vaut 0 dès que `nb_ok < nb_total` si les deux sont entiers. Écrivez `100.0 * nb_ok / nb_total`.

## Générer les identifiants : identity et serial

PostgreSQL propose deux façons de numéroter automatiquement les lignes.

**Les colonnes d'identité** (norme SQL, recommandées) :

```sql
CREATE TABLE fournisseurs (
  id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nom text NOT NULL
);
INSERT INTO fournisseurs (nom) VALUES ('Nordis'), ('Klik');   -- id 1 et 2
```

- `GENERATED ALWAYS` interdit de fournir une valeur soi-même : `INSERT INTO fournisseurs (id, nom) VALUES (10, 'X')` échoue (sauf avec la clause explicite `OVERRIDING SYSTEM VALUE`, réservée aux imports).
- `GENERATED BY DEFAULT` accepte une valeur fournie et n'en génère une que si la colonne est omise.

**Le pseudo-type `serial`** (historique) : `id serial PRIMARY KEY` crée en réalité une colonne `integer`, une **séquence** et une valeur par défaut `nextval('…')`. Il fonctionne toujours, mais les colonnes d'identité sont plus claires et mieux encadrées : préférez-les dans un nouveau projet.

Dans les deux cas, une **séquence** fournit les numéros. Elle n'est jamais annulée : si une transaction qui a consommé le numéro 3 est annulée, le prochain identifiant sera 4. **Les trous dans les identifiants sont normaux** ; ne vous en servez pas pour compter les lignes.

## Récupérer la valeur générée : RETURNING

`RETURNING` est une extension très pratique de PostgreSQL : `INSERT`, `UPDATE` et `DELETE` renvoient les lignes touchées, comme un `SELECT`.

```sql
INSERT INTO fournisseurs (nom)
VALUES ('Atelier Bois')
RETURNING id, nom;
-- id 3, Atelier Bois
```

Votre application obtient ainsi l'identifiant créé en une seule requête.

## Le texte : text, varchar(n), char(n)

| Type | Comportement |
|---|---|
| `text` | longueur libre |
| `varchar(n)` | longueur maximale `n`, erreur au-delà |
| `char(n)` | longueur fixe, complétée par des espaces |

En PostgreSQL, `text` et `varchar(n)` ont les **mêmes performances**. L'usage courant est `text`, éventuellement accompagné d'une contrainte `CHECK (char_length(code) <= 20)` quand une limite a un sens métier. Évitez `char(n)`, dont le remplissage par des espaces surprend.

Les chaînes s'écrivent entre **apostrophes** ; une apostrophe à l'intérieur se double : `'L''atelier'`. Quelques fonctions utiles :

```sql
SELECT upper('lyon'),                         -- LYON
       length('Inès'),                        -- 4 (des caractères, pas des octets)
       split_part('ines@exemple.fr', '@', 2), -- exemple.fr
       format('%s a passé %s commandes', 'Inès', 3);
-- la dernière colonne vaut : Inès a passé 3 commandes
```

Et pour les recherches : `LIKE` distingue la casse, `ILIKE` l'ignore (spécificité PostgreSQL).

## Le booléen

Le type `boolean` vaut `true`, `false` ou `NULL`. Une colonne booléenne s'utilise directement comme condition : `WHERE actif` plutôt que `WHERE actif = true`.

## Les conversions (cast)

Deux écritures équivalentes : la norme `CAST(valeur AS type)` et le raccourci PostgreSQL `valeur::type`.

```sql
SELECT '42'::integer + 1;          -- 43
SELECT CAST('2026-11-05' AS date); -- 2026-11-05
SELECT 'abc'::integer;
-- ERROR:  invalid input syntax for type integer: "abc"
```

PostgreSQL ne convertit pas implicitement un texte en nombre dans une comparaison avec une colonne : une valeur invalide est refusée plutôt qu'interprétée.

## À retenir

- `integer` pour les quantités, `bigint` pour les identifiants de grosses tables ; les dépassements sont des erreurs.
- `numeric(p, s)` pour l'argent : exact ; `real` et `double precision` sont approximatifs.
- Entier / entier = division entière : écrivez `100.0 * a / b` pour un pourcentage.
- Préférez `GENERATED ALWAYS AS IDENTITY` à `serial` ; les trous dans les identifiants sont normaux.
- `RETURNING` renvoie les lignes insérées ou modifiées ; `text` est le type texte par défaut ; `::` convertit.

## Exercices

### Exercice 1 — Choisir les types

Proposez un type pour : le nombre d'articles en stock, le prix TTC d'un produit, l'identifiant d'une table d'événements de navigation (des milliards de lignes possibles), le code postal français, un indicateur « produit visible ».

```solution-text
- Stock : integer (avec CHECK (stock >= 0)).
- Prix TTC : numeric(10, 2), jamais un flottant.
- Identifiant d'événements : bigint GENERATED ALWAYS AS IDENTITY (integer plafonne à 2,1 milliards).
- Code postal : text (avec CHECK (code_postal ~ '^[0-9]{5}$')). Ce n'est pas un nombre :
  « 01000 » perdrait son zéro initial et on ne fait pas de calcul dessus.
- Visible : boolean NOT NULL DEFAULT true.
```

### Exercice 2 — Taux de commandes livrées

Calculez le pourcentage de commandes au statut `livree`, arrondi à une décimale. Expliquez pourquoi `count(*) FILTER (WHERE statut = 'livree') / count(*) * 100` renverrait 0.

```solution-sql
SELECT round(100.0 * count(*) FILTER (WHERE statut = 'livree') / count(*), 1) AS taux_livrees
FROM commandes;
-- 3 commandes livrées sur 6 : 50.0
-- count(*) renvoie un bigint : 3 / 6 est une division entière qui vaut 0, et 0 * 100 = 0.
-- FILTER (WHERE …) est une syntaxe PostgreSQL qui restreint une agrégation à certaines lignes.
```

### Exercice 3 — Récupérer un identifiant

Ajoutez une cliente « Léa Morin » (lea@exemple.fr, Bordeaux) et récupérez en une seule requête l'identifiant attribué.

```solution-sql
INSERT INTO clients (email, nom, ville)
VALUES ('lea@exemple.fr', 'Léa Morin', 'Bordeaux')
RETURNING id;
-- 5 si c'est la première insertion depuis le script de création.
-- cree_le reçoit automatiquement now() grâce à DEFAULT.
```
"""

M1_L3 = r"""
## Dates et heures

PostgreSQL offre des types temporels précis :

| Type | Contenu | Exemple |
|---|---|---|
| `date` | un jour | `2026-11-05` |
| `time` | une heure de la journée | `14:30:00` |
| `timestamp` | date et heure **sans** fuseau | `2026-11-05 14:30:00` |
| `timestamptz` | un **instant** précis, avec fuseau | `2026-11-05 14:30:00+01` |
| `interval` | une durée | `3 days 02:00:00` |

## timestamp ou timestamptz ?

C'est le choix le plus important de cette leçon. Un `timestamp` (sans fuseau) n'est qu'une date et une heure « murales » : `2026-11-05 14:30` à Paris et à Montréal ne désignent pas le même moment, mais la colonne ne le sait pas.

Un `timestamptz` (*timestamp with time zone*) représente un **instant absolu**. PostgreSQL le convertit en UTC pour le stocker, puis l'affiche dans le fuseau de la session (paramètre `TimeZone`). Le fuseau n'est pas stocké : seul l'instant l'est.

```sql
SET timezone = 'Europe/Paris';
SELECT passee_le FROM commandes WHERE id = 5;
-- 2026-11-02 14:00:00+01

SET timezone = 'UTC';
SELECT passee_le FROM commandes WHERE id = 5;
-- 2026-11-02 13:00:00+00
```

Les deux affichages désignent le même instant. Notez que les commandes de septembre et d'octobre ont été saisies en `+02` (heure d'été) et celles de novembre en `+01` (heure d'hiver) : en `Europe/Paris`, PostgreSQL applique lui-même les changements d'heure.

> Règle simple : pour un événement réel (commande, connexion, paiement), utilisez **toujours `timestamptz`**. Réservez `timestamp` aux heures « murales » indépendantes d'un lieu, ce qui est rare.

## Fonctions et calculs sur les dates

- `now()` : instant du **début de la transaction** (identique pour toutes les requêtes d'une même transaction) ; `clock_timestamp()` donne l'heure réelle à chaque appel ;
- `CURRENT_DATE` : la date du jour dans le fuseau de la session.

```sql
SELECT date '2026-11-05' - date '2026-09-03';    -- 63 (un nombre de jours)
SELECT date '2026-11-05' + 30;                   -- 2026-12-05
SELECT timestamptz '2026-11-04 08:20:00+01'
     - timestamptz '2026-11-02 14:00:00+01';     -- 1 day 18:20:00 (un interval)
SELECT now() - interval '30 days';               -- il y a 30 jours
```

`extract` récupère une partie d'une date, `date_trunc` arrondit à l'unité inférieure et `to_char` met en forme :

```sql
SELECT to_char(passee_le, 'YYYY-MM') AS mois, count(*) AS nb
FROM commandes
GROUP BY mois
ORDER BY mois;
```

```text
  mois   | nb
---------+----
 2026-09 |  2
 2026-10 |  2
 2026-11 |  2
(3 rows)
```

`to_char` et `date_trunc` utilisent le fuseau de la session : une commande passée à 23 h 30 le 31 heure de Paris appartient déjà au mois suivant en UTC. Fixez le fuseau quand vous calculez des statistiques.

## Les identifiants uuid

Le type `uuid` stocke un identifiant universel de 128 bits, par exemple `a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11`. `gen_random_uuid()` (intégré depuis PostgreSQL 13) en génère un aléatoire :

```sql
CREATE TABLE paniers (
  id        uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id bigint REFERENCES clients (id),
  cree_le   timestamptz NOT NULL DEFAULT now()
);
```

Les uuid sont utiles quand un identifiant est **visible publiquement** (une URL `…/panier/a0ee…` ne révèle pas combien de paniers existent) ou généré hors de la base. En contrepartie, ils occupent 16 octets au lieu de 8 et ne sont pas triés chronologiquement. Pour des identifiants internes, une colonne d'identité `bigint` reste le choix par défaut.

## Les tableaux

Toute colonne peut être un **tableau** d'un type donné : `text[]`, `integer[]`… Notre table `produits` stocke ainsi des étiquettes dans `tags`.

- Littéral : `'{bureautique,leger}'` ou `ARRAY['bureautique', 'leger']` ;
- les indices commencent à **1** : `tags[1]` ;
- `cardinality(tags)` donne le nombre d'éléments.

```sql
SELECT nom, tags[1] AS premier_tag, cardinality(tags) AS nb_tags
FROM produits
ORDER BY id;
```

```text
         nom         | premier_tag | nb_tags
---------------------+-------------+---------
 Portable Air 14     | bureautique |       2
 Portable Pro 16     | pro         |       2
 Souris sans fil     | sans-fil    |       2
 Clavier mécanique   | gaming      |       1
 Cafetière italienne | inox        |       1
 Bouilloire          | NULL        |       0
(6 rows)
```

Lire un indice inexistant renvoie `NULL`, sans erreur. Pour rechercher dans un tableau :

| Expression | Vraie si… |
|---|---|
| `'pro' = ANY (tags)` | le tableau contient `pro` |
| `tags @> ARRAY['pro']` | le tableau contient **tous** les éléments donnés |
| `tags && ARRAY['pro', 'gaming']` | les tableaux ont **au moins un** élément commun |

```sql
SELECT nom FROM produits WHERE 'bureautique' = ANY (tags) ORDER BY id;
-- Portable Air 14, Souris sans fil
SELECT nom FROM produits WHERE tags && ARRAY['pro', 'gaming'] ORDER BY id;
-- Portable Pro 16, Clavier mécanique
```

`unnest` transforme un tableau en lignes, ce qui permet de compter les étiquettes :

```sql
SELECT tag, count(*) AS nb
FROM produits, unnest(tags) AS tag
GROUP BY tag
ORDER BY nb DESC, tag;
```

```text
     tag     | nb
-------------+----
 bureautique |  2
 creation    |  1
 gaming      |  1
 inox        |  1
 leger       |  1
 pro         |  1
 sans-fil    |  1
(7 rows)
```

La Bouilloire, dont le tableau est vide, ne produit aucune ligne. L'opération inverse, `array_agg`, regroupe des valeurs en tableau.

> Un tableau convient à une petite liste de valeurs simples, lue avec la ligne. Si les éléments ont leurs propres attributs ou doivent être référencés par une clé étrangère, créez une table de liaison.

## Les données semi-structurées : jsonb

PostgreSQL stocke du JSON dans deux types :

- `json` conserve le texte tel quel (espaces, ordre des clés, doublons) ;
- `jsonb` le convertit dans un format **binaire** : il ne garde pas l'ordre des clés, élimine les doublons (la dernière valeur l'emporte), mais il est plus rapide à interroger et **indexable**. C'est presque toujours le bon choix.

Les opérateurs essentiels :

| Opérateur | Rôle | Exemple |
|---|---|---|
| `->` | extrait un élément, en `jsonb` | `attributs -> 'marque'` → `"Nordis"` |
| `->>` | extrait un élément, en `text` | `attributs ->> 'marque'` → `Nordis` |
| `@>` | contient ce document | `attributs @> '{"marque": "Klik"}'` |
| `?` | possède cette clé | `attributs ? 'couleur'` |
| `\|\|` | fusionne deux objets | `attributs \|\| '{"garantie": 2}'` |
| `-` | supprime une clé | `attributs - 'couleur'` |

```sql
SELECT nom, attributs ->> 'marque' AS marque
FROM produits
WHERE attributs ? 'marque'
ORDER BY id;
```

```text
        nom        | marque
-------------------+--------
 Portable Air 14   | Nordis
 Portable Pro 16   | Nordis
 Souris sans fil   | Klik
 Clavier mécanique | Klik
(4 rows)
```

`->>` renvoie du texte : pour comparer un nombre, convertissez-le.

```sql
SELECT nom FROM produits WHERE (attributs ->> 'ram_go')::int >= 32;
-- Portable Pro 16
UPDATE produits SET attributs = attributs || '{"garantie_ans": 2}' WHERE id = 1;
```

> `jsonb` est idéal pour des attributs **variables** d'un produit à l'autre. Les informations communes à toutes les lignes (prix, stock, catégorie) restent des colonnes classiques : elles bénéficient des types, des contraintes et des clés étrangères.

## À retenir

- `timestamptz` pour tout événement réel : il stocke un instant et l'affiche dans le fuseau de la session.
- `date - date` donne des jours, `timestamptz - timestamptz` un `interval` ; `now()` est fixé au début de la transaction.
- `uuid` + `gen_random_uuid()` pour les identifiants publics ou générés hors de la base.
- Tableaux : indices à partir de 1, `= ANY`, `@>`, `&&`, `unnest`, `array_agg`.
- `jsonb` plutôt que `json` ; `->` renvoie du jsonb, `->>` du texte ; `@>` teste l'inclusion.

## Exercices

### Exercice 1 — Délai de commande

Pour chaque client ayant commandé, affichez le nombre de jours écoulés entre sa création de compte et sa première commande.

```solution-sql
SELECT cl.nom,
       min(c.passee_le)::date - cl.cree_le::date AS jours_avant_premiere_commande
FROM clients cl
JOIN commandes c ON c.client_id = cl.id
GROUP BY cl.id, cl.nom, cl.cree_le
ORDER BY cl.id;
-- La conversion ::date dépend du fuseau de la session ; date - date donne un entier.
```

### Exercice 2 — Recherche par étiquettes

Affichez les produits qui portent à la fois les étiquettes `sans-fil` et `bureautique`, puis ceux qui n'ont aucune étiquette.

```solution-sql
SELECT nom FROM produits WHERE tags @> ARRAY['sans-fil', 'bureautique'];
-- Souris sans fil
SELECT nom FROM produits WHERE cardinality(tags) = 0;
-- Bouilloire (tags = '{}' fonctionne aussi)
```

### Exercice 3 — Attributs JSON

Affichez le nom et la couleur des produits qui ont une couleur, puis ajoutez la clé `"couleur": "gris"` au Clavier mécanique (id 4) sans perdre ses autres attributs.

```solution-sql
SELECT nom, attributs ->> 'couleur' AS couleur
FROM produits
WHERE attributs ? 'couleur'
ORDER BY id;
-- Souris sans fil : noir ; Bouilloire : blanc

UPDATE produits
SET attributs = attributs || '{"couleur": "gris"}'
WHERE id = 4
RETURNING attributs ->> 'marque' AS marque, attributs ->> 'couleur' AS couleur;
-- Klik, gris : || fusionne et conserve les clés existantes.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Contraintes, index et performances
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Les contraintes, dernière ligne de défense

Votre application vérifie sans doute les saisies, mais elle n'est pas la seule à écrire dans la base : scripts d'import, autres services, corrections manuelles… Les **contraintes** déclarées dans la base s'appliquent à **toutes** les écritures, sans exception. Une donnée invalide est refusée et la requête échoue.

## NOT NULL et DEFAULT

`NOT NULL` impose une valeur ; `DEFAULT` en fournit une lorsque la colonne est omise dans l'`INSERT`.

```sql
ALTER TABLE clients ALTER COLUMN ville SET NOT NULL;
-- échoue si une ligne a déjà une ville NULL : il faut d'abord corriger les données
ALTER TABLE clients ALTER COLUMN ville DROP NOT NULL;
-- retour en arrière : la suite de la formation garde la ville facultative
ALTER TABLE produits ALTER COLUMN stock SET DEFAULT 0;
```

> Déclarez `NOT NULL` par défaut et n'autorisez `NULL` que lorsque « inconnu » a un vrai sens. Cela évite beaucoup de pièges liés à la logique à trois valeurs.

## CHECK

Une contrainte `CHECK` impose une condition à chaque ligne. Elle peut porter sur une colonne ou sur plusieurs :

```sql
CREATE TABLE promotions (
  id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  produit_id bigint NOT NULL REFERENCES produits (id),
  remise_pct numeric(5, 2) NOT NULL CHECK (remise_pct > 0 AND remise_pct <= 90),
  debut      date NOT NULL,
  fin        date NOT NULL,
  CONSTRAINT promotions_dates_ok CHECK (fin >= debut)
);
```

Donnez un **nom explicite** (`CONSTRAINT nom CHECK …`) aux contraintes importantes : il apparaît dans le message d'erreur et facilite le diagnostic. Sinon PostgreSQL en génère un, comme `produits_stock_check` :

```sql
UPDATE produits SET stock = -1 WHERE id = 3;
-- ERROR:  new row for relation "produits" violates check constraint "produits_stock_check"
```

Une condition `CHECK` qui vaut `NULL` (inconnu) est **acceptée** : `CHECK (remise_pct > 0)` laisse passer `NULL`. Ajoutez `NOT NULL` si la valeur est obligatoire.

## UNIQUE

`UNIQUE` interdit les doublons dans une colonne ou une combinaison de colonnes. PostgreSQL crée automatiquement un index pour la vérifier.

```sql
INSERT INTO clients (email, nom, ville) VALUES ('ines@exemple.fr', 'Autre Inès', 'Lyon');
-- ERROR:  duplicate key value violates unique constraint "clients_email_key"
-- DETAIL:  Key (email)=(ines@exemple.fr) already exists.
```

Par défaut, deux `NULL` ne sont **pas** considérés comme égaux : une colonne `UNIQUE` peut contenir plusieurs `NULL`. Depuis PostgreSQL 15, `UNIQUE NULLS NOT DISTINCT` change ce comportement.

Attention à la casse : `Ines@exemple.fr` et `ines@exemple.fr` sont deux valeurs différentes. La leçon suivante montre comment imposer l'unicité sans tenir compte de la casse avec un index sur `lower(email)`.

## PRIMARY KEY

La clé primaire combine `UNIQUE` et `NOT NULL`. Une table n'en a qu'une, éventuellement **composée** de plusieurs colonnes, comme `(commande_id, produit_id)` dans `lignes_commande`.

## FOREIGN KEY et actions référentielles

Une clé étrangère garantit qu'une valeur existe dans la table référencée. On choisit aussi ce qui se passe quand la ligne référencée est supprimée (`ON DELETE`) ou que sa clé change (`ON UPDATE`) :

| Action | Effet à la suppression du parent |
|---|---|
| `NO ACTION` (par défaut) | erreur si des enfants existent (vérifiée en fin d'instruction) |
| `RESTRICT` | erreur immédiate si des enfants existent |
| `CASCADE` | les enfants sont supprimés aussi |
| `SET NULL` | la colonne des enfants passe à `NULL` |
| `SET DEFAULT` | la colonne reçoit sa valeur par défaut |

Dans notre base, supprimer une commande supprime ses lignes (`ON DELETE CASCADE`), ce qui est logique : une ligne n'a pas de sens sans sa commande. En revanche, supprimer un produit déjà commandé est refusé, ce qui protège l'historique.

```sql
DELETE FROM produits WHERE id = 3;
-- ERROR:  update or delete on table "produits" violates foreign key constraint
--         "lignes_commande_produit_id_fkey" on table "lignes_commande"
```

> PostgreSQL crée un index pour une clé primaire ou `UNIQUE`, mais **pas** pour la colonne qui porte une clé étrangère. Sans index sur `lignes_commande (produit_id)`, chaque suppression de produit oblige à parcourir toute la table des lignes. Indexez vos clés étrangères (leçon suivante).

## Ajouter une contrainte à une table existante

```sql
ALTER TABLE clients
  ADD CONSTRAINT clients_email_format CHECK (email LIKE '%_@_%');
```

PostgreSQL vérifie alors toutes les lignes existantes. Sur une très grosse table, on peut ajouter une contrainte `CHECK` ou `FOREIGN KEY` avec `NOT VALID` (elle ne s'applique qu'aux nouvelles écritures), puis la valider plus tard sans bloquer les écritures :

```sql
ALTER TABLE commandes ADD CONSTRAINT commandes_date_ok
  CHECK (passee_le >= '2020-01-01') NOT VALID;
ALTER TABLE commandes VALIDATE CONSTRAINT commandes_date_ok;
```

## Contraintes différées

Par défaut, une contrainte est vérifiée à la fin de chaque instruction. Une contrainte `UNIQUE`, `PRIMARY KEY` ou `FOREIGN KEY` déclarée `DEFERRABLE INITIALLY DEFERRED` n'est vérifiée qu'au `COMMIT`, ce qui permet d'insérer temporairement des données incohérentes au sein d'une transaction (deux lignes qui se référencent mutuellement, par exemple). Les contraintes `CHECK` et `NOT NULL` ne peuvent pas être différées.

## Colonnes générées

Une **colonne générée** est calculée à partir d'autres colonnes de la même ligne et mise à jour automatiquement :

```sql
ALTER TABLE lignes_commande
  ADD COLUMN montant numeric(12, 2)
  GENERATED ALWAYS AS (quantite * prix_unitaire) STORED;
```

`STORED` signifie que la valeur est calculée à l'écriture et stockée. L'expression ne peut utiliser que des fonctions déterministes et des colonnes de la ligne.

## Insérer ou mettre à jour : ON CONFLICT

Une contrainte d'unicité permet l'**upsert** (*update or insert*) : insérer, ou agir autrement si la ligne existe déjà.

```sql
INSERT INTO clients (email, nom, ville)
VALUES ('marc@exemple.fr', 'Marc Lemoine', 'Lille')
ON CONFLICT (email) DO UPDATE
SET ville = EXCLUDED.ville;
-- Marc existe déjà : sa ville devient Lille, aucune nouvelle ligne.
```

`EXCLUDED` désigne la ligne qui n'a pas pu être insérée. `ON CONFLICT DO NOTHING` ignore simplement les doublons. L'opération est **atomique**, contrairement à un `SELECT` suivi d'un `INSERT` qui peut échouer si une autre session insère entre-temps.

## À retenir

- Les contraintes s'appliquent à toutes les écritures : c'est la meilleure garantie d'intégrité.
- `CHECK` accepte une condition `NULL` : combinez avec `NOT NULL` si nécessaire ; nommez vos contraintes.
- `UNIQUE` tolère plusieurs `NULL` (sauf `NULLS NOT DISTINCT`) et crée un index ; une clé étrangère n'en crée pas.
- Choisissez l'action `ON DELETE` (`CASCADE`, `RESTRICT`, `SET NULL`…) selon le sens métier.
- `NOT VALID` puis `VALIDATE CONSTRAINT` pour les grosses tables ; `ON CONFLICT` pour l'upsert.

## Exercices

### Exercice 1 — Avis clients

Créez une table `avis` : identifiant, client, produit, note entière de 1 à 5, commentaire facultatif, date de publication. Un client ne peut laisser qu'un avis par produit, et la suppression d'un produit supprime ses avis.

```solution-sql
CREATE TABLE avis (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  client_id   bigint NOT NULL REFERENCES clients (id),
  produit_id  bigint NOT NULL REFERENCES produits (id) ON DELETE CASCADE,
  note        smallint NOT NULL CHECK (note BETWEEN 1 AND 5),
  commentaire text,
  publie_le   timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT avis_un_par_produit UNIQUE (client_id, produit_id)
);
```

### Exercice 2 — Lire une erreur

Que signifie cette erreur, et que faut-il corriger ?

```text
ERROR:  insert or update on table "commandes" violates foreign key constraint "commandes_client_id_fkey"
DETAIL:  Key (client_id)=(42) is not present in table "clients".
```

```solution-text
On tente d'insérer (ou de modifier) une commande dont client_id vaut 42, alors qu'aucun client
n'a l'identifiant 42. La clé étrangère commandes_client_id_fkey refuse cette commande « orpheline ».
Il faut utiliser l'identifiant d'un client existant, ou créer le client d'abord.
```

### Exercice 3 — Upsert de stock

Un fournisseur envoie un fichier « référence, stock ». Créez une table `stocks_fournisseur (reference text PRIMARY KEY, stock integer NOT NULL)` et écrivez l'insertion de la référence `KL-200` avec un stock de 15, qui remplace le stock si la référence existe déjà.

```solution-sql
CREATE TABLE stocks_fournisseur (
  reference text PRIMARY KEY,
  stock     integer NOT NULL CHECK (stock >= 0)
);

INSERT INTO stocks_fournisseur (reference, stock)
VALUES ('KL-200', 15)
ON CONFLICT (reference) DO UPDATE
SET stock = EXCLUDED.stock;
```
"""

M2_L2 = r"""
## Le problème : trouver une ligne parmi des millions

Sans aide, pour exécuter `SELECT * FROM commandes WHERE client_id = 42`, PostgreSQL doit lire **toute** la table et tester chaque ligne : c'est un **parcours séquentiel** (*sequential scan*). Sur six commandes, c'est instantané ; sur cinquante millions, cela prend des secondes.

Un **index** est une structure annexe, comme l'index alphabétique à la fin d'un livre : il associe chaque valeur à l'emplacement des lignes qui la contiennent.

## Le B-tree, index par défaut

`CREATE INDEX` crée par défaut un index **B-tree** (arbre équilibré). Les valeurs y sont **triées** et organisées en arbre peu profond : retrouver une valeur demande de lire quelques pages seulement, même sur une très grande table.

```sql
CREATE INDEX commandes_client_id_idx ON commandes (client_id);
```

Un B-tree sert pour :

- l'égalité et les comparaisons : `=`, `<`, `<=`, `>`, `>=`, `BETWEEN`, `IN` ;
- `IS NULL` et `IS NOT NULL` ;
- le **tri** : `ORDER BY client_id` peut lire l'index dans l'ordre au lieu de trier ;
- les recherches par préfixe `LIKE 'abc%'`, sous conditions (collation `C` ou index créé avec `text_pattern_ops`).

Il ne sert pas pour `LIKE '%abc'` ni `LIKE '%abc%'` : le début du motif est inconnu, l'ordre de l'index n'aide pas.

## Les index créés automatiquement

PostgreSQL crée un index B-tree **unique** pour chaque `PRIMARY KEY` et chaque contrainte `UNIQUE`. Notre base en possède donc déjà : `clients_pkey`, `clients_email_key`, `lignes_commande_pkey`… Vérifiez avec `\di` ou :

```sql
SELECT indexname, indexdef
FROM pg_indexes
WHERE tablename = 'lignes_commande';
```

Rappel : aucune clé étrangère n'est indexée automatiquement.

## Index multicolonnes

Un index peut porter sur plusieurs colonnes. **L'ordre compte** : l'index est trié d'abord sur la première colonne, puis sur la deuxième en cas d'égalité, comme un annuaire trié par nom puis prénom.

```sql
CREATE INDEX commandes_client_date_idx ON commandes (client_id, passee_le);
```

| Requête | Index utile ? |
|---|---|
| `WHERE client_id = 1` | oui |
| `WHERE client_id = 1 AND passee_le >= '2026-10-01'` | oui, très efficace |
| `WHERE client_id = 1 ORDER BY passee_le DESC` | oui, sans tri supplémentaire |
| `WHERE passee_le >= '2026-10-01'` | peu efficace : la première colonne n'est pas filtrée |

Cet index rend aussi inutile l'index simple sur `client_id` créé plus haut : un index sur `(a, b)` sert pour les filtres sur `a` seul. De même, la clé primaire `(commande_id, produit_id)` de `lignes_commande` sert pour les recherches par `commande_id`, mais pas par `produit_id`, qui mérite son propre index :

```sql
CREATE INDEX lignes_commande_produit_id_idx ON lignes_commande (produit_id);
```

## Index uniques

Un index peut imposer l'unicité, y compris sur une **expression**. Pour qu'une adresse email soit unique sans tenir compte de la casse :

```sql
CREATE UNIQUE INDEX clients_email_lower_uidx ON clients (lower(email));
```

`Ines@exemple.fr` est alors refusé, puisque `ines@exemple.fr` existe déjà.

## Index sur expression

L'index précédent sert aussi à la recherche, à une condition : la requête doit utiliser **exactement la même expression**.

```sql
SELECT id, nom FROM clients WHERE lower(email) = lower('Ines@Exemple.fr');  -- index utilisable
SELECT id, nom FROM clients WHERE email = 'Ines@Exemple.fr';                -- pas cet index
```

C'est une cause fréquente d'index « ignoré » : une fonction appliquée à la colonne dans le `WHERE` (`lower(email)`, `date(passee_le)`, `prix * 1.2`) empêche l'usage d'un index posé sur la colonne brute.

## Index partiels

Un index **partiel** n'indexe que les lignes vérifiant une condition. Il est plus petit et plus rapide à maintenir :

```sql
CREATE INDEX commandes_a_traiter_idx
  ON commandes (passee_le)
  WHERE statut IN ('en_attente', 'payee');
```

L'écran « commandes à traiter » interroge seulement une petite fraction de la table : l'index ignore les millions de commandes livrées. La requête doit inclure une condition compatible avec celle de l'index (`WHERE statut = 'payee' …`).

Un index unique partiel exprime des règles subtiles, par exemple « un seul panier ouvert par client » : `CREATE UNIQUE INDEX … ON paniers (client_id) WHERE statut = 'ouvert'`.

## Index couvrants : INCLUDE

Si toutes les colonnes demandées sont dans l'index, PostgreSQL peut répondre sans lire la table (*index-only scan*). `INCLUDE` ajoute des colonnes à l'index sans les utiliser pour le tri :

```sql
CREATE INDEX produits_categorie_idx ON produits (categorie_id) INCLUDE (nom, prix);
```

## Le coût des index

Un index n'est pas gratuit :

- chaque `INSERT`, `UPDATE` ou `DELETE` doit aussi mettre à jour **tous** les index de la table ;
- il occupe de l'espace disque et de la mémoire ;
- il ne sert à rien sur une colonne peu sélective, par exemple un booléen ou un statut à 3 valeurs également réparties : lire la moitié de la table par l'index est plus lent qu'un parcours séquentiel.

Créez les index en réponse à des **requêtes réelles** (filtres, jointures, tris fréquents), pas « au cas où ». La vue `pg_stat_user_indexes` (colonne `idx_scan`) indique combien de fois chaque index a été utilisé depuis la dernière remise à zéro des statistiques : un index jamais utilisé est un candidat à la suppression.

## Créer un index en production

`CREATE INDEX` bloque les écritures sur la table pendant toute sa construction. Sur une table en production, utilisez :

```sql
CREATE INDEX CONCURRENTLY commandes_statut_idx ON commandes (statut);
```

La construction est plus longue mais n'empêche pas les écritures. Deux contraintes : cette commande ne peut pas s'exécuter **dans une transaction** (`BEGIN … COMMIT`), et en cas d'échec elle laisse un index marqué invalide qu'il faut supprimer (`DROP INDEX CONCURRENTLY …`) avant de recommencer.

## À retenir

- Un index B-tree accélère `=`, les comparaisons, `BETWEEN`, `IN`, `IS NULL`, le tri et les préfixes ; pas `LIKE '%…'`.
- Clés primaires et `UNIQUE` sont indexées automatiquement ; **indexez vos clés étrangères** vous-même.
- Dans un index multicolonne, l'ordre des colonnes compte : la première doit être filtrée.
- Index sur expression (même expression dans la requête), partiel (`WHERE`), couvrant (`INCLUDE`).
- Chaque index ralentit les écritures : n'indexez que ce que les requêtes utilisent ; `CONCURRENTLY` en production.

## Exercices

### Exercice 1 — Choisir les index

Proposez les index adaptés à ces requêtes fréquentes : (a) l'historique des commandes d'un client, de la plus récente à la plus ancienne ; (b) la recherche d'un client par email, quelle que soit la casse ; (c) les lignes de commande d'un produit donné.

```solution-sql
-- (a) filtre sur client_id puis tri sur passee_le : index multicolonne
CREATE INDEX IF NOT EXISTS commandes_client_date_idx ON commandes (client_id, passee_le);
-- Un B-tree se lit dans les deux sens : il sert aussi pour ORDER BY passee_le DESC.

-- (b) index unique sur l'expression utilisée dans la requête
CREATE UNIQUE INDEX IF NOT EXISTS clients_email_lower_uidx ON clients (lower(email));
-- requête : WHERE lower(email) = lower($1)

-- (c) la clé primaire (commande_id, produit_id) ne sert pas pour produit_id seul
CREATE INDEX IF NOT EXISTS lignes_commande_produit_id_idx ON lignes_commande (produit_id);
```

### Exercice 2 — L'index ignoré

Un index existe sur `commandes (passee_le)`, mais cette requête ne l'utilise pas. Pourquoi ? Réécrivez-la.

```sql
SELECT id FROM commandes WHERE to_char(passee_le, 'YYYY-MM') = '2026-10';
```

```solution-sql
-- La fonction to_char est appliquée à la colonne : l'index sur passee_le brut ne peut pas servir.
-- On réécrit la condition sous forme d'intervalle sur la colonne elle-même :
SELECT id
FROM commandes
WHERE passee_le >= timestamptz '2026-10-01 00:00:00+02'
  AND passee_le <  timestamptz '2026-11-01 00:00:00+01';
-- Bornes : début inclus, fin exclue (minuit heure de Paris, été puis hiver).
```

### Exercice 3 — Index partiel

Les produits en rupture (`stock = 0`) sont consultés chaque jour par l'équipe achats, et ils sont rares. Créez l'index le plus adapté.

```solution-sql
CREATE INDEX produits_rupture_idx ON produits (id) WHERE stock = 0;
-- L'index ne contient que les produits en rupture : il reste minuscule.
-- Requête servie : SELECT id, nom FROM produits WHERE stock = 0;
```
"""

M2_L3 = r"""
## Comment PostgreSQL exécute une requête

SQL est déclaratif : vous décrivez le résultat, PostgreSQL choisit la méthode. Son **planificateur** (*planner*) évalue plusieurs plans possibles (parcours séquentiel ou index, ordre et méthode des jointures…) et retient celui dont le **coût estimé** est le plus faible. Il s'appuie pour cela sur des **statistiques** : nombre de lignes, valeurs fréquentes, répartition des valeurs de chaque colonne.

`EXPLAIN` affiche le plan choisi, sans exécuter la requête.

## Préparer une table volumineuse

Sur nos six commandes, PostgreSQL fera toujours un parcours séquentiel : lire une seule page est plus rapide que passer par un index. Pour observer de vrais choix, générons un million de lignes avec `generate_series` :

```sql
CREATE TABLE evenements (
  id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  client_id integer NOT NULL,
  type      text NOT NULL,
  cree_le   timestamptz NOT NULL
);

INSERT INTO evenements (client_id, type, cree_le)
SELECT 1 + (random() * 9999)::int,
       (ARRAY['visite', 'panier', 'achat'])[1 + (random() * 2)::int],
       now() - random() * interval '365 days'
FROM generate_series(1, 1000000);

ANALYZE evenements;
```

`ANALYZE` met à jour les statistiques de la table. Le démon **autovacuum** le fait automatiquement après de nombreuses modifications, mais il est utile de le lancer après un gros chargement.

## Lire un plan

```sql
EXPLAIN SELECT * FROM evenements WHERE client_id = 42;
```

Sans index, on obtient (sortie réelle sur PostgreSQL 16 ; vos coûts seront un peu différents, car les données sont aléatoires) :

```text
                                  QUERY PLAN
-------------------------------------------------------------------------------
 Gather  (cost=1000.00..13571.33 rows=100 width=26)
   Workers Planned: 2
   ->  Parallel Seq Scan on evenements  (cost=0.00..12561.33 rows=42 width=26)
         Filter: (client_id = 42)
(4 rows)
```

- `Parallel Seq Scan on evenements` : parcours séquentiel de toute la table, réparti ici entre plusieurs processus ; le nœud `Gather` rassemble leurs résultats (`Workers Planned: 2`). Sur une machine ou une table plus petite, vous verrez simplement `Seq Scan` ;
- `Filter` : condition testée sur chaque ligne lue ;
- `cost=0.00..12561.33` : coût estimé de démarrage, puis coût total, dans une unité arbitraire (utile seulement pour comparer des plans) ;
- `rows=100` : nombre de lignes **estimé** en sortie (42 par processus pour le nœud parallèle) ; `width` : taille moyenne d'une ligne en octets.

Créons l'index et recommençons :

```sql
CREATE INDEX evenements_client_id_idx ON evenements (client_id);
EXPLAIN SELECT * FROM evenements WHERE client_id = 42;
```

Le plan devient :

```text
                                       QUERY PLAN
-----------------------------------------------------------------------------------------
 Bitmap Heap Scan on evenements  (cost=5.20..371.46 rows=100 width=26)
   Recheck Cond: (client_id = 42)
   ->  Bitmap Index Scan on evenements_client_id_idx  (cost=0.00..5.17 rows=100 width=0)
         Index Cond: (client_id = 42)
(4 rows)
```

Le coût total estimé passe d'environ 13 600 à 371.

Un plan est un **arbre** : chaque nœud reçoit les lignes de ses enfants (signalés par `->`). On le lit de l'intérieur vers l'extérieur : l'index fournit l'emplacement des lignes, puis le nœud parent va les lire dans la table.

## Les principaux nœuds

| Nœud | Signification |
|---|---|
| `Seq Scan` | lecture de toute la table |
| `Index Scan` | parcours de l'index, puis lecture de chaque ligne trouvée dans la table |
| `Index Only Scan` | réponse directe depuis l'index (index couvrant) |
| `Bitmap Index Scan` + `Bitmap Heap Scan` | l'index repère les pages concernées, puis la table est lue page par page dans l'ordre ; idéal pour un nombre moyen de lignes |
| `Nested Loop` | jointure : pour chaque ligne de gauche, recherche à droite (bon si peu de lignes) |
| `Hash Join` | jointure via une table de hachage construite sur la plus petite table |
| `Merge Join` | jointure de deux entrées déjà triées |
| `Sort`, `HashAggregate`, `Limit` | tri, regroupement, limitation |

## EXPLAIN ANALYZE : mesurer pour de vrai

`EXPLAIN ANALYZE` **exécute** la requête et ajoute, pour chaque nœud, le temps réel et le nombre réel de lignes :

```sql
EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM evenements WHERE client_id = 42;
```

Exemple de sortie réelle (les temps varient d'une exécution à l'autre) :

```text
                                                             QUERY PLAN
-------------------------------------------------------------------------------------------------------------------------------------
 Bitmap Heap Scan on evenements  (cost=5.20..371.46 rows=100 width=26) (actual time=0.050..0.655 rows=119 loops=1)
   Recheck Cond: (client_id = 42)
   Heap Blocks: exact=118
   Buffers: shared hit=118 read=3
   ->  Bitmap Index Scan on evenements_client_id_idx  (cost=0.00..5.17 rows=100 width=0) (actual time=0.027..0.027 rows=119 loops=1)
         Index Cond: (client_id = 42)
         Buffers: shared read=3
 Planning:
   Buffers: shared hit=90
 Planning Time: 0.359 ms
 Execution Time: 0.697 ms
(11 rows)
```

Chaque nœud affiche `actual time=…` (en millisecondes : premier résultat, puis dernier), `rows=…` (lignes réelles : 119 contre 100 estimées, une très bonne estimation) et `loops=…` ; `BUFFERS` indique combien de pages ont été trouvées en mémoire (`shared hit`) ou lues depuis le disque (`read`). En bas figurent `Planning Time` et `Execution Time`.

Le diagnostic le plus utile consiste à **comparer les lignes estimées et réelles**. Un écart d'un facteur 100 signale des statistiques obsolètes ou une condition que le planificateur évalue mal : lancez `ANALYZE` et réexaminez.

> `EXPLAIN ANALYZE` exécute vraiment l'instruction. Pour analyser un `UPDATE` ou un `DELETE` sans modifier les données, encadrez-le : `BEGIN; EXPLAIN ANALYZE DELETE …; ROLLBACK;`

## Pourquoi mon index n'est-il pas utilisé ?

1. **La table est petite** : le parcours séquentiel est réellement moins cher.
2. **La condition est peu sélective** : `WHERE type = 'visite'` concerne environ un quart des lignes ici, l'index n'apporte rien.
3. **Une fonction enveloppe la colonne** : `WHERE lower(email) = …` sans index sur `lower(email)`.
4. **Le motif commence par un joker** : `LIKE '%souris%'`.
5. **Les statistiques sont fausses** : `ANALYZE` manquant après un gros chargement.

Ne forcez pas le planificateur : corrigez la requête, l'index ou les statistiques.

## Au-delà du B-tree : l'index GIN

Un B-tree indexe des valeurs entières et triables. Pour chercher **à l'intérieur** d'une valeur composite (un élément d'un tableau, une clé d'un document `jsonb`, un mot d'un texte), PostgreSQL propose l'index **GIN** (*Generalized Inverted Index*, index inversé) : pour chaque élément, il liste les lignes qui le contiennent.

```sql
CREATE INDEX produits_attributs_gin ON produits USING gin (attributs);
CREATE INDEX produits_tags_gin      ON produits USING gin (tags);
```

| Type indexé | Opérateurs servis par GIN |
|---|---|
| `jsonb` (classe par défaut) | `@>`, `?`, `?\|`, `?&` |
| `jsonb` avec `jsonb_path_ops` | `@>` (index plus compact) |
| tableaux | `@>`, `<@`, `&&`, `=` |
| `tsvector` (recherche plein texte) | `@@` |

```sql
SELECT nom FROM produits WHERE attributs @> '{"marque": "Klik"}';   -- GIN sur attributs
SELECT nom FROM produits WHERE tags && ARRAY['pro', 'gaming'];      -- GIN sur tags
```

Attention : GIN ne sert pas pour `attributs ->> 'marque' = 'Klik'`. Pour ce type de requête, soit vous l'écrivez avec `@>`, soit vous créez un index B-tree sur l'expression :

```sql
CREATE INDEX produits_marque_idx ON produits ((attributs ->> 'marque'));
```

Notez les **doubles parenthèses**, obligatoires autour d'une expression qui n'est pas un simple appel de fonction.

Un GIN est plus coûteux à mettre à jour qu'un B-tree : réservez-le aux colonnes réellement interrogées par contenu.

## Un aperçu de la recherche plein texte

PostgreSQL sait découper un texte en mots normalisés (`tsvector`) selon une langue, et les comparer à une requête (`tsquery`) :

```sql
SELECT nom
FROM produits
WHERE to_tsvector('french', nom) @@ to_tsquery('french', 'souris');
-- Souris sans fil

CREATE INDEX produits_nom_fts ON produits USING gin (to_tsvector('french', nom));
```

Pour des recherches de type `LIKE '%texte%'`, l'extension `pg_trgm` (fournie avec PostgreSQL) permet aussi d'indexer des fragments de trois caractères avec GIN.

## À retenir

- Le planificateur choisit le plan le moins coûteux d'après ses statistiques ; `ANALYZE` les met à jour.
- `EXPLAIN` montre le plan estimé ; `EXPLAIN (ANALYZE, BUFFERS)` exécute et mesure.
- Un plan se lit de l'intérieur vers l'extérieur ; comparez lignes estimées et réelles.
- Seq Scan sur une petite table ou une condition peu sélective est normal.
- GIN indexe le contenu des `jsonb`, tableaux et textes (`@>`, `?`, `&&`, `@@`) ; B-tree sur expression pour `->>`.

## Exercices

### Exercice 1 — Analyser sans modifier

Vous voulez mesurer le temps réel de `DELETE FROM evenements WHERE cree_le < now() - interval '300 days'` sans supprimer les données. Écrivez les commandes.

```solution-sql
BEGIN;
EXPLAIN (ANALYZE, BUFFERS)
DELETE FROM evenements WHERE cree_le < now() - interval '300 days';
ROLLBACK;
-- EXPLAIN ANALYZE exécute vraiment le DELETE ; le ROLLBACK annule la suppression.
```

### Exercice 2 — Interpréter un écart

Un nœud affiche `rows=12` (estimé) et `actual … rows=48000`. Que soupçonnez-vous et que faites-vous ?

```solution-text
Le planificateur a très fortement sous-estimé le nombre de lignes : il a pu choisir un plan
adapté à 12 lignes (Nested Loop, Index Scan) alors que 48 000 lignes arrivent.
Causes probables : statistiques obsolètes (gros chargement récent) ou condition mal estimée
(colonnes corrélées, fonction sur une colonne). Première action : ANALYZE sur la table,
puis relancer EXPLAIN ANALYZE pour vérifier que l'estimation et le plan ont changé.
```

### Exercice 3 — Le bon index

Pour chaque requête, indiquez l'index adapté : (a) `WHERE attributs @> '{"couleur": "noir"}'` ; (b) `WHERE attributs ->> 'marque' = 'Nordis'` ; (c) `WHERE 'inox' = ANY (tags)`.

```solution-sql
-- (a) GIN sur le document (jsonb_path_ops suffit pour @> et donne un index plus petit)
CREATE INDEX IF NOT EXISTS produits_attributs_gin ON produits USING gin (attributs jsonb_path_ops);
-- (b) B-tree sur l'expression extraite
CREATE INDEX IF NOT EXISTS produits_marque_idx ON produits ((attributs ->> 'marque'));
-- (c) = ANY n'est pas servi par GIN : réécrire avec @> pour profiter d'un GIN sur tags
CREATE INDEX IF NOT EXISTS produits_tags_gin ON produits USING gin (tags);
SELECT nom FROM produits WHERE tags @> ARRAY['inox'];
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ('single', 'Sur quel port un serveur PostgreSQL écoute-t-il par défaut ?', None, ['3306', '8080', '1521', '5432'], [3], "5432 est le port par défaut de PostgreSQL. 3306 est celui de MySQL et 1521 celui d'Oracle ; 8080 est un port web courant."),
    ('single', "Dans PostgreSQL, qu'est-ce qu'un schéma ?", None, ['Un espace de noms qui regroupe tables, vues et fonctions dans une base', 'Un synonyme de base de données', "Le plan d'exécution d'une requête", 'Un fichier de sauvegarde'], [0], "Une base contient un ou plusieurs schémas (public par défaut), qui regroupent les objets. On peut joindre des tables de schémas différents d'une même base."),
    ("single", "Quelle méta-commande psql affiche les colonnes, index et contraintes d'une table ?", None,
     ["\\l produits", "\\dt produits", "\\d produits", "DESCRIBE produits;"], [2],
     "\\d suivi d'un nom de table décrit sa structure complète. \\l liste les bases, \\dt liste les tables ; DESCRIBE n'existe pas en PostgreSQL."),
    ("single", "Quel type choisir pour le prix d'un produit ?", None,
     ["double precision", "real", "numeric(10, 2)", "integer"], [2],
     "numeric stocke les décimaux de façon exacte. Les flottants (real, double precision) introduisent des erreurs d'arrondi ; integer perdrait les centimes."),
    ("single", "Que renvoie cette requête ?", "SELECT 7 / 2;",
     ["3.5", "3", "4", "Une erreur"], [1],
     "7 et 2 sont des entiers : la division est entière et le résultat est tronqué à 3. Il faut écrire 7 / 2.0 pour obtenir 3.5."),
    ("multiple", "Quelles affirmations sur GENERATED ALWAYS AS IDENTITY sont exactes ?", None,
     ["C'est la syntaxe standard SQL pour une colonne auto-incrémentée",
      "Fournir soi-même une valeur dans l'INSERT provoque une erreur (sauf OVERRIDING SYSTEM VALUE)",
      "Les identifiants générés sont garantis sans trou",
      "Elle s'appuie sur une séquence"], [0, 1, 3],
     "La colonne d'identité est la forme standard, s'appuie sur une séquence et refuse une valeur explicite. Les séquences ne reculent jamais : une transaction annulée laisse un trou."),
    ("true_false", "Une colonne timestamptz stocke le fuseau horaire saisi avec la valeur.", None,
     ["Vrai", "Faux"], [1],
     "timestamptz stocke un instant absolu (converti en UTC) ; le fuseau d'origine n'est pas conservé. À l'affichage, la valeur est convertie dans le fuseau de la session."),
    ('single', "Que renvoie l'expression attributs ->> 'marque' ?", None, ['Une valeur jsonb', 'Un booléen indiquant si la clé existe', 'Une valeur text', 'Un tableau'], [2], "->> extrait l'élément sous forme de texte, -> le renvoie en jsonb. Pour tester l'existence d'une clé, on utilise l'opérateur ?."),
    ("single", "Quelle condition est vraie si le tableau tags contient à la fois 'pro' et 'creation' ?", None,
     ["tags && ARRAY['pro', 'creation']", "tags @> ARRAY['pro', 'creation']",
      "'pro' = ANY (tags)", "tags[1] = 'pro'"], [1],
     "@> teste l'inclusion : tous les éléments donnés doivent être présents. && demande seulement un élément commun ; = ANY ne teste qu'une valeur ; tags[1] ne regarde que le premier élément."),
    ('single', 'Pourquoi préférer jsonb à json dans la plupart des cas ?', None, ["jsonb conserve exactement le texte d'origine", 'jsonb accepte du XML', "json n'accepte pas les tableaux", 'jsonb est stocké sous forme binaire, plus rapide à interroger et indexable'], [3], "jsonb est décomposé à l'écriture : les requêtes sont plus rapides et l'on peut créer des index GIN. En contrepartie, il ne garde ni l'ordre des clés ni les doublons, contrairement à json."),
]

QUIZ_M2 = [
    ('single', "Une contrainte CHECK (remise_pct > 0) est déclarée sans NOT NULL. Que se passe-t-il si l'on insère NULL ?", None, ["L'insertion est acceptée", "L'insertion est refusée", 'La valeur est remplacée par 0', 'PostgreSQL renvoie un avertissement'], [0], "NULL > 0 vaut NULL (inconnu), et une contrainte CHECK n'échoue que si la condition est fausse. Il faut ajouter NOT NULL pour rendre la valeur obligatoire."),
    ("single", "Quelle action ON DELETE supprime automatiquement les lignes de commande quand la commande est supprimée ?", None,
     ["RESTRICT", "SET NULL", "CASCADE", "NO ACTION"], [2],
     "CASCADE propage la suppression aux lignes qui référencent la commande. RESTRICT et NO ACTION refusent la suppression ; SET NULL viderait la colonne de référence."),
    ("true_false", "PostgreSQL crée automatiquement un index sur une colonne qui porte une clé étrangère.", None,
     ["Vrai", "Faux"], [1],
     "Seules les clés primaires et les contraintes UNIQUE reçoivent un index automatique. Il faut indexer soi-même les colonnes de clé étrangère pour accélérer jointures et suppressions."),
    ("single", "Que désigne EXCLUDED dans cette requête ?", "INSERT INTO clients (email, nom, ville)\nVALUES ('marc@exemple.fr', 'Marc Lemoine', 'Lille')\nON CONFLICT (email) DO UPDATE SET ville = EXCLUDED.ville;",
     ["La ligne déjà présente dans la table", "La ligne qui n'a pas pu être insérée",
      "Les lignes supprimées", "Une table système des erreurs"], [1],
     "EXCLUDED représente la ligne proposée par l'INSERT et rejetée à cause du conflit. Ici, la ville du client existant prend donc la valeur 'Lille'."),
    ("single", "Un index existe sur commandes (client_id, passee_le). Quelle requête en profite le moins ?", None,
     ["WHERE client_id = 1", "WHERE client_id = 1 AND passee_le > '2026-10-01'",
      "WHERE passee_le > '2026-10-01'", "WHERE client_id = 1 ORDER BY passee_le"], [2],
     "L'index est trié d'abord par client_id. Sans filtre sur cette première colonne, les dates sont dispersées dans tout l'index, qui devient peu utile."),
    ("single", "Pourquoi l'index sur clients (email) n'est-il pas utilisé par WHERE lower(email) = 'ines@exemple.fr' ?", None,
     ["Les index ne fonctionnent pas sur le texte", "La requête applique une fonction à la colonne : il faudrait un index sur lower(email)",
      "Il faut écrire ILIKE", "La table n'a pas de clé primaire"], [1],
     "Un index sur la colonne brute ne connaît pas les valeurs de lower(email). Un index sur l'expression lower(email) sert à cette requête."),
    ("multiple", "Quels sont des inconvénients réels d'un index supplémentaire ?", None,
     ["Il ralentit les INSERT, UPDATE et DELETE", "Il occupe de l'espace disque",
      "Il peut rendre les résultats faux", "Il ne sert à rien si la condition est peu sélective"], [0, 1, 3],
     "Chaque index doit être maintenu à chaque écriture et occupe de la place ; il est inutile sur une condition qui renvoie une grande part de la table. Il ne modifie jamais le résultat d'une requête."),
    ('single', 'Quelle est la différence entre EXPLAIN et EXPLAIN ANALYZE ?', None, ['Aucune', 'EXPLAIN exécute la requête deux fois', 'EXPLAIN ANALYZE met à jour les statistiques', 'EXPLAIN ANALYZE exécute la requête et affiche les temps et lignes réels'], [3], "EXPLAIN montre seulement le plan estimé. EXPLAIN ANALYZE exécute réellement l'instruction (attention aux UPDATE et DELETE) et ajoute temps et lignes réels. ANALYZE seul met à jour les statistiques."),
    ('single', 'Quel index sert la requête WHERE attributs @> \'{"marque": "Klik"}\' ?', None, ['Un B-tree sur attributs', "Un index sur attributs ->> 'marque'", 'Un index GIN sur attributs', 'Aucun index possible'], [2], "L'opérateur d'inclusion @> sur jsonb est servi par un index GIN (classe par défaut ou jsonb_path_ops). Un B-tree sur l'expression ->> servirait une égalité écrite avec ->>, pas @>."),
    ("true_false", "Sur une table de quelques lignes, un Seq Scan malgré la présence d'un index est un comportement normal.", None,
     ["Vrai", "Faux"], [0],
     "Lire une ou deux pages directement coûte moins cher que de passer par l'index puis la table. Le planificateur choisit le plan le moins coûteux, ce qui peut être le parcours séquentiel."),
]

MODULES = [
    {
        "position": 1,
        "title": "Prendre en main PostgreSQL",
        "description": "Architecture, psql, base d'exemple et types de données propres à PostgreSQL.",
        "status": "published",
        "lessons": [
            ("decouvrir-postgresql-psql", "Découvrir PostgreSQL et psql",
             "Serveur, bases et schémas, connexion, méta-commandes et base de la formation.", M1_L1, 35),
            ("types-nombres-texte-identite", "Nombres, texte et identifiants",
             "integer, numeric, flottants, identity et serial, RETURNING, text et conversions.", M1_L2, 40),
            ("dates-uuid-tableaux-jsonb", "Dates, uuid, tableaux et jsonb",
             "timestamptz et fuseaux, intervalles, uuid, tableaux et documents jsonb.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Prendre en main PostgreSQL", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Contraintes, index et performances",
        "description": "Garantir l'intégrité des données, accélérer les requêtes et lire un plan d'exécution.",
        "status": "published",
        "lessons": [
            ("contraintes", "Contraintes d'intégrité",
             "NOT NULL, CHECK, UNIQUE, clés étrangères, colonnes générées et ON CONFLICT.", M2_L1, 40),
            ("index-btree", "Index B-tree",
             "Index simples, multicolonnes, uniques, sur expression, partiels et couvrants.", M2_L2, 40),
            ("explain-gin", "EXPLAIN et index GIN",
             "Lire un plan d'exécution, EXPLAIN ANALYZE, statistiques et index GIN.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Contraintes, index et performances", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Requêtes avancées",
        "description": "Structurer des requêtes complexes avec les CTE, analyser avec le fenêtrage, réutiliser avec les vues.",
        "status": "published",
        "lessons": [
            ("cte", "Expressions de table communes (WITH)",
             "CTE simples et enchaînées, requêtes récursives, CTE qui modifient des données.", _m35.M3_L1, 40),
            ("fonctions-fenetrage", "Fonctions de fenêtrage",
             "OVER, PARTITION BY, classements, cumuls, lag et lead, cadres de fenêtre.", _m35.M3_L2, 40),
            ("vues", "Vues et vues matérialisées",
             "Enregistrer une requête, vues modifiables, sécurité et rafraîchissement.", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Requêtes avancées", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Transactions et programmation serveur",
        "description": "Maîtriser la concurrence, écrire des fonctions PL/pgSQL et automatiser avec des triggers.",
        "status": "published",
        "lessons": [
            ("transactions-isolation", "Transactions, MVCC et isolation",
             "BEGIN, SAVEPOINT, niveaux d'isolation, verrous et mises à jour perdues.", _m35.M4_L1, 40),
            ("fonctions-plpgsql", "Fonctions SQL et PL/pgSQL",
             "Fonctions, variables, conditions, exceptions, RETURNS TABLE et procédures.", _m35.M4_L2, 45),
            ("triggers", "Triggers",
             "Déclencheurs BEFORE et AFTER, NEW et OLD, horodatage et journal d'audit.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Transactions et programmation serveur", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Sécurité, sauvegarde et projet",
        "description": "Rôles, privilèges et Row Level Security, sauvegarde avec pg_dump, puis le schéma complet d'une boutique en ligne.",
        "status": "published",
        "lessons": [
            ("roles-rls", "Rôles, privilèges et Row Level Security",
             "CREATE ROLE, GRANT, REVOKE, moindre privilège et politiques RLS.", _m35.M5_L1, 40),
            ("sauvegarde-pg-dump", "Sauvegarder et restaurer",
             "pg_dump, formats, pg_restore, pg_dumpall et stratégie de sauvegarde.", _m35.M5_L2, 30),
            ("mini-projet-boutique", "Mini-projet : le schéma d'une boutique en ligne",
             "Concevoir, sécuriser, interroger et sauvegarder une base complète.", _m35.M5_L3, 50),
        ],
        "quiz": ("Quiz — Sécurité, sauvegarde et projet", _m35.QUIZ_M5),
    },
]
