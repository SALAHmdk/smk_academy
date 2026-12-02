"""Contenu de la formation « MongoDB » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content mongodb --json`
l'exporte dans content/build/mongodb.json.

Toutes les commandes s'appliquent à la même petite base « boutique » (produits, clients,
commandes), donnée en entier dans la leçon 1. MongoDB et mongosh n'étant pas disponibles dans
l'environnement de rédaction, les commandes ```mongodb ne sont pas exécutées : les résultats
affichés ont été recalculés en JavaScript à partir du jeu de données et relus à la main.
Les blocs ```js (simulations en JavaScript pur) sont exécutés par scripts/check_code_blocks.py.

Markdown : blocs ```mongodb pour les commandes mongosh, ```text pour les résultats,
```solution-mongodb / ```solution-js pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("mongodb_m3_m5", _Path(__file__).with_name("mongodb_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "mongodb",
    "title": "MongoDB",
    "subtitle": "Bases de données orientées documents.",
    "description": (
        "Découvrez MongoDB, la base de données orientée documents qui stocke des données proches du JSON "
        "plutôt que des lignes dans des tables. Une même base d'exemple, celle d'une petite boutique en ligne, "
        "vous accompagne des premières requêtes find jusqu'au pipeline d'agrégation, en passant par la "
        "modélisation, les index, la validation de schéma, les transactions, la sécurité et la connexion "
        "depuis Node.js. Chaque leçon propose des exercices corrigés, chaque module se termine par un quiz "
        "noté sur 20 et la formation s'achève par un mini-projet : un catalogue de produits complet."
    ),
    "category": "Bases de données",
    "category_slug": "bases-de-donnees",
    "topic": "MongoDB",
    "cover_label": "Mo",
    "level": "intermediaire",
    "duration_minutes": 480,
    "objectives": [
        "Modéliser des documents",
        "Interroger avec le langage de requêtes MongoDB",
        "Utiliser les agrégations",
    ],
    "prerequisites": [
        "Notions de JSON",
    ],
    "status": "published",
    "is_premium": False,
    "position": 28,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir MongoDB et le modèle document
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Une autre façon de ranger les données

Dans une base **relationnelle** (PostgreSQL, MySQL…), les données sont rangées dans des **tables** aux colonnes fixées à l'avance, et une information complexe est répartie sur plusieurs tables reliées par des clés. MongoDB fait un autre choix : il stocke des **documents**, c'est-à-dire des objets qui ressemblent beaucoup à du JSON.

```json
{
  "_id": 1,
  "nom": "Clavier mécanique",
  "categorie": "Informatique",
  "prix": 89,
  "stock": 12,
  "tags": ["clavier", "usb", "gaming"],
  "fournisseur": { "nom": "TechNord", "pays": "France" },
  "notes": [5, 4, 5]
}
```

Ce seul document décrit un produit complet : ses étiquettes (*tags*) sont dans un **tableau**, son fournisseur dans un **document imbriqué** (*embedded document*). En SQL, il aurait fallu au moins trois tables (produits, tags, fournisseurs) et des jointures pour reconstituer la même information.

MongoDB fait partie de la famille des bases **NoSQL** (*Not only SQL*) : des bases qui n'utilisent pas le modèle relationnel classique. On dit que MongoDB est une base **orientée documents**.

## Base, collection, document

L'organisation se fait sur trois niveaux :

- une **base de données** (*database*) regroupe des collections ;
- une **collection** regroupe des documents de même nature (les produits, les clients…) ;
- un **document** est un ensemble de paires **champ : valeur**.

| Relationnel (SQL) | MongoDB |
|---|---|
| Base de données | Base de données |
| Table | Collection |
| Ligne (enregistrement) | Document |
| Colonne | Champ |
| Clé primaire | Champ `_id` |
| Jointure | Document imbriqué, ou étape `$lookup` |
| Index | Index |

> La correspondance est utile pour démarrer, mais elle n'est pas parfaite : un document peut contenir des tableaux et des sous-documents, ce qu'une ligne SQL ne sait pas faire directement.

## Le champ `_id`

Chaque document possède obligatoirement un champ `_id`, **unique dans sa collection** : c'est l'équivalent de la clé primaire. Si vous n'en fournissez pas, MongoDB en génère un automatiquement, de type **ObjectId** (vous le découvrirez à la leçon suivante). Dans cette formation, nos produits ont des `_id` simples (1, 2, 3…) pour que les résultats soient faciles à lire.

## Un schéma flexible

Dans une table SQL, toutes les lignes ont les mêmes colonnes. Dans une collection MongoDB, rien n'oblige les documents à avoir la même forme : dans notre boutique, seuls deux produits possèdent un champ `promo`. Cette souplesse est pratique quand les données varient (un écran a une taille, un casque une autonomie), mais elle a un revers : sans discipline, une collection devient vite incohérente. Vous apprendrez au module 3 à imposer des règles avec la **validation de schéma**.

## Un document, c'est (presque) un objet JavaScript

Si vous connaissez JavaScript, vous lisez déjà les documents MongoDB : l'accès aux champs imbriqués se fait avec des points, et les tableaux s'indexent à partir de 0. Ce petit programme Node.js ne se connecte à aucune base : il manipule simplement un objet de même forme qu'un document.

```js
const produit = {
  _id: 1,
  nom: "Clavier mécanique",
  prix: 89,
  tags: ["clavier", "usb", "gaming"],
  fournisseur: { nom: "TechNord", pays: "France" },
};

console.log(produit.fournisseur.pays);
console.log(produit.tags[0], produit.tags.length);
console.log(JSON.stringify(produit.fournisseur));
```

```text
France
clavier 3
{"nom":"TechNord","pays":"France"}
```

## Quand choisir MongoDB ?

| MongoDB est un bon choix quand… | Une base relationnelle est souvent préférable quand… |
|---|---|
| les objets ont une structure riche et variable (catalogue, profils, contenus) | les données sont très liées entre elles et souvent croisées |
| on lit généralement un objet « en entier » | on a besoin de nombreuses jointures et de rapports ad hoc |
| le schéma évolue souvent | le schéma est stable et les contraintes nombreuses |
| on veut répartir de gros volumes sur plusieurs serveurs | l'équipe maîtrise déjà SQL et ses outils |

Il n'y a pas de gagnant universel : MongoDB sait aussi faire des jointures et des transactions, et PostgreSQL sait stocker du JSON. Le bon choix dépend de la façon dont votre application **lit et écrit** ses données.

## Où pratiquer ?

Trois possibilités, au choix :

1. **Installer MongoDB Community Server** et le shell **mongosh** sur votre ordinateur (procédure sur le site officiel de MongoDB).
2. **Utiliser MongoDB Atlas**, le service hébergé de MongoDB, qui propose une petite offre gratuite. L'interface et les conditions de l'offre évoluent : suivez les indications du site au moment de votre inscription.
3. **Lancer un conteneur Docker**, si Docker est déjà installé : `docker run -d --name mongo -p 27017:27017 mongo`, puis `docker exec -it mongo mongosh`.

Vous taperez ensuite les commandes dans **mongosh**, le shell interactif de MongoDB.

## La base de la formation

Toute la formation utilise la base `boutique` d'une petite boutique en ligne. Copiez ce script dans mongosh et exécutez-le : il crée (ou recrée) les trois collections. Vous pourrez le relancer à tout moment pour repartir de données propres.

```mongodb
use boutique
db.produits.drop()
db.clients.drop()
db.commandes.drop()

db.produits.insertMany([
  { _id: 1, nom: "Clavier mécanique", categorie: "Informatique", prix: 89, stock: 12,
    tags: ["clavier", "usb", "gaming"], fournisseur: { nom: "TechNord", pays: "France" }, notes: [5, 4, 5] },
  { _id: 2, nom: "Souris sans fil", categorie: "Informatique", prix: 25, stock: 40,
    tags: ["souris", "sans-fil"], fournisseur: { nom: "TechNord", pays: "France" }, notes: [4, 3], promo: 10 },
  { _id: 3, nom: "Écran 27 pouces", categorie: "Informatique", prix: 249, stock: 5,
    tags: ["ecran", "4k"], fournisseur: { nom: "VisioPlus", pays: "Allemagne" }, notes: [5] },
  { _id: 4, nom: "Casque audio", categorie: "Audio", prix: 129, stock: 0,
    tags: ["casque", "sans-fil", "bluetooth"], fournisseur: { nom: "SonArt", pays: "France" }, notes: [4, 5, 3] },
  { _id: 5, nom: "Enceinte portable", categorie: "Audio", prix: 59, stock: 18,
    tags: ["enceinte", "bluetooth"], fournisseur: { nom: "SonArt", pays: "France" }, notes: [] },
  { _id: 6, nom: "Lampe de bureau", categorie: "Maison", prix: 35, stock: 25,
    tags: ["lampe", "led"], fournisseur: { nom: "LumiCasa", pays: "Espagne" }, notes: [3], promo: 15 },
  { _id: 7, nom: "Chaise ergonomique", categorie: "Maison", prix: 199, stock: 3,
    tags: ["chaise", "bureau"], fournisseur: { nom: "LumiCasa", pays: "Espagne" }, notes: [5, 2] },
  { _id: 8, nom: "Webcam HD", categorie: "Informatique", prix: 45, stock: 0,
    tags: ["webcam", "usb"], fournisseur: { nom: "VisioPlus", pays: "Allemagne" }, notes: [2, 4] }
])

db.clients.insertMany([
  { _id: "C1", prenom: "Amina", ville: "Paris", email: "amina@exemple.fr" },
  { _id: "C2", prenom: "Lucas", ville: "Lyon", email: "lucas@exemple.fr" },
  { _id: "C3", prenom: "Sofia", ville: "Paris", email: "sofia@exemple.fr" },
  { _id: "C4", prenom: "Karim", ville: "Marseille", email: "karim@exemple.fr" }
])

db.commandes.insertMany([
  { _id: 101, client_id: "C1", date: ISODate("2026-09-03T10:00:00Z"), statut: "livree",
    lignes: [ { produit_id: 1, quantite: 1, prix_unitaire: 89 }, { produit_id: 2, quantite: 2, prix_unitaire: 25 } ] },
  { _id: 102, client_id: "C2", date: ISODate("2026-09-15T14:30:00Z"), statut: "livree",
    lignes: [ { produit_id: 3, quantite: 1, prix_unitaire: 249 } ] },
  { _id: 103, client_id: "C1", date: ISODate("2026-10-02T09:15:00Z"), statut: "livree",
    lignes: [ { produit_id: 6, quantite: 2, prix_unitaire: 35 } ] },
  { _id: 104, client_id: "C3", date: ISODate("2026-10-10T16:45:00Z"), statut: "expediee",
    lignes: [ { produit_id: 4, quantite: 1, prix_unitaire: 129 }, { produit_id: 5, quantite: 1, prix_unitaire: 59 } ] },
  { _id: 105, client_id: "C2", date: ISODate("2026-10-21T11:00:00Z"), statut: "annulee",
    lignes: [ { produit_id: 8, quantite: 1, prix_unitaire: 45 } ] },
  { _id: 106, client_id: "C3", date: ISODate("2026-11-02T08:20:00Z"), statut: "en_attente",
    lignes: [ { produit_id: 2, quantite: 1, prix_unitaire: 25 }, { produit_id: 7, quantite: 1, prix_unitaire: 199 } ] }
])
```

Observez la collection `commandes` : chaque commande **référence** son client par `client_id` (comme une clé étrangère) mais **contient** ses lignes de commande, avec le prix payé au moment de l'achat. Ce double choix, référencer ou imbriquer, est au cœur de la modélisation MongoDB (module 3).

> Les prix sont des nombres entiers en euros pour garder les exemples lisibles. Pour de vrais montants, on stocke des centimes entiers ou un type décimal exact (leçon suivante).

## À retenir

- MongoDB stocke des **documents** (paires champ : valeur, proches du JSON) regroupés en **collections**, elles-mêmes regroupées en **bases**.
- Un document peut contenir des **tableaux** et des **documents imbriqués**.
- Chaque document a un `_id` **unique** dans sa collection, généré automatiquement s'il est absent.
- Le schéma est **flexible** : deux documents d'une même collection peuvent avoir des champs différents.
- MongoDB convient bien aux objets riches lus d'un bloc ; une base relationnelle reste souvent préférable pour des données très croisées.

## Exercices

### Exercice 1 — Traduire une ligne SQL

Une table SQL `clients` contient la ligne `id = 5, prenom = 'Emma', ville = 'Lille', email = 'emma@exemple.fr'`. Écrivez le document MongoDB équivalent, avec `_id` valant `"C5"`.

```solution-json
{ "_id": "C5", "prenom": "Emma", "ville": "Lille", "email": "emma@exemple.fr" }
```

### Exercice 2 — Lire un document

Dans le document du produit 4 (Casque audio), que valent `fournisseur.nom`, `tags[2]` et le nombre d'éléments du tableau `notes` ?

```solution-text
fournisseur.nom vaut "SonArt", tags[2] vaut "bluetooth" (troisième élément, l'indice commence à 0)
et le tableau notes [4, 5, 3] contient 3 éléments.
```

### Exercice 3 — Choisir un modèle

Pour chacun de ces besoins, MongoDB est-il un choix naturel ? Justifiez en une phrase : (a) un catalogue où chaque type de produit a des caractéristiques différentes ; (b) une comptabilité en partie double avec de nombreux rapports croisés.

```solution-text
(a) Oui : le schéma flexible permet à chaque produit de porter ses propres caractéristiques dans un
seul document, lu d'un bloc. (b) Une base relationnelle est plus naturelle : les écritures sont très
liées entre elles, les contraintes nombreuses et les rapports reposent sur beaucoup de jointures.
```
"""

M1_L2 = r"""
## Le shell mongosh

**mongosh** (*MongoDB Shell*) est l'outil en ligne de commande officiel pour dialoguer avec MongoDB. C'est un véritable interpréteur JavaScript : vous pouvez y écrire des variables, des boucles ou des fonctions, en plus des commandes MongoDB. Lancé sans argument, il se connecte à un serveur local sur le port 27017.

```bash
mongosh                                   # serveur local, port 27017
mongosh "mongodb://localhost:27017/boutique"
```

Une adresse de connexion s'appelle une **chaîne de connexion** (*connection string*) ou **URI**. Elle peut contenir l'hôte, le port, la base par défaut et, nous le verrons au module 5, des identifiants : elle doit alors être traitée comme un secret.

## Naviguer entre les bases

```mongodb
show dbs            // liste les bases qui contiennent des données
use boutique        // sélectionne la base boutique
db                  // affiche la base courante
show collections    // liste les collections de la base courante
```

```text
switched to db boutique
```

La ligne ci-dessus est la réponse de `use boutique`. Dans mongosh, la variable `db` désigne toujours la base courante ; `db.produits` désigne la collection `produits`. Une base ou une collection est **créée automatiquement** à la première insertion : `use nouvelle_base` ne crée rien tant que vous n'y avez pas écrit de document.

> mongosh met en forme les résultats lui-même : selon la version et la largeur de votre terminal, les retours à la ligne peuvent différer légèrement des exemples de la formation. Le contenu, lui, est identique.

Quelques commandes utiles :

| Commande | Rôle |
|---|---|
| `db.produits.countDocuments()` | nombre de documents de la collection |
| `db.produits.findOne()` | un document de la collection |
| `db.getCollectionNames()` | noms des collections, sous forme de tableau |
| `help`, `db.produits.help()` | aide en ligne |
| `exit` | quitter mongosh |

## JSON et BSON

Vous écrivez des documents dans une syntaxe proche du JSON, mais MongoDB les stocke en **BSON** (*Binary JSON*) : un format binaire, plus rapide à parcourir, qui propose **plus de types** que JSON. JSON ne connaît que les chaînes, les nombres, les booléens, `null`, les tableaux et les objets ; BSON ajoute notamment les dates, plusieurs types numériques et l'ObjectId.

| Type BSON | Exemple dans mongosh | Usage |
|---|---|---|
| String | `"Clavier"` | texte (UTF-8) |
| Int32 / Int64 | `NumberInt(12)`, `NumberLong(12)` | entiers |
| Double | `89.9` | nombres à virgule flottante |
| Decimal128 | `NumberDecimal("89.90")` | décimaux exacts (montants) |
| Boolean | `true` | vrai / faux |
| Date | `ISODate("2026-09-03T10:00:00Z")`, `new Date()` | instant précis, en UTC |
| ObjectId | `ObjectId()` | identifiant généré |
| Array | `["usb", "gaming"]` | liste de valeurs |
| Object | `{ nom: "TechNord" }` | document imbriqué |
| Null | `null` | valeur absente ou inconnue |

Dans mongosh, un nombre écrit sans fonction de conversion est enregistré comme entier 32 bits s'il peut l'être, sinon comme Double. Pour imposer un type précis, utilisez les fonctions du tableau.

## Pourquoi un type décimal ?

Les nombres flottants (Double) ne représentent pas exactement la plupart des valeurs décimales. Le phénomène n'a rien de propre à MongoDB : il vient de la norme utilisée par presque tous les langages. Voici ce qu'affiche Node.js :

```js
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log((10 + 20) / 100);
```

```text
0.30000000000000004
false
0.3
```

Pour des montants, stockez donc soit des **centimes entiers** (calcul exact, comme la troisième ligne), soit des valeurs **Decimal128**. Le mini-projet final utilise des centimes.

## Les dates

Une date BSON représente un instant précis, stocké en millisecondes depuis le 1er janvier 1970 **en UTC**. mongosh l'affiche avec `ISODate(...)` :

```mongodb
db.commandes.findOne({ _id: 101 }).date
```

```text
ISODate('2026-09-03T10:00:00.000Z')
```

Le `Z` final signifie « UTC ». Stockez toujours de vraies dates plutôt que des chaînes comme `"03/09/2026"` : les dates se comparent, se trient et se découpent (par mois, par jour) dans les agrégations, ce que des chaînes au format français ne permettent pas correctement.

## L'ObjectId

Quand vous n'indiquez pas de `_id`, MongoDB (plus exactement le pilote ou le shell) génère un **ObjectId** : une valeur de 12 octets, affichée sous forme de 24 caractères hexadécimaux, par exemple `ObjectId('6aec4590c1d2e3f4a5b6c7d8')`. Ses 12 octets se décomposent ainsi :

| Octets | Contenu |
|---|---|
| 4 premiers | horodatage : secondes écoulées depuis le 1er janvier 1970 |
| 5 suivants | valeur aléatoire, propre à la machine et au processus |
| 3 derniers | compteur incrémenté à chaque génération |

Conséquences pratiques : un ObjectId est unique sans coordination centrale, il contient sa **date de création**, et des ObjectId générés successivement sont à peu près croissants. mongosh lit la date avec `getTimestamp()` :

```mongodb
ObjectId('6aec4590c1d2e3f4a5b6c7d8').getTimestamp()
```

```text
ISODate('2026-11-05T09:00:00.000Z')
```

Ce calcul n'a rien de magique ; on peut le refaire en JavaScript pur à partir des 8 premiers caractères hexadécimaux :

```js
const id = "6aec4590c1d2e3f4a5b6c7d8";
const secondes = parseInt(id.slice(0, 8), 16);
console.log(secondes);
console.log(new Date(secondes * 1000).toISOString());
```

```text
1793869200
2026-11-05T09:00:00.000Z
```

> Un ObjectId n'est **pas secret** et reste en partie prévisible : ne l'utilisez jamais comme jeton d'accès ou lien de réinitialisation de mot de passe.

## À retenir

- **mongosh** est le shell JavaScript de MongoDB ; `use`, `show dbs`, `show collections` et `db` permettent de s'orienter.
- Bases et collections sont créées automatiquement à la première insertion.
- MongoDB stocke du **BSON**, qui ajoute à JSON les dates, l'ObjectId et plusieurs types numériques.
- Pour des montants, utilisez des **centimes entiers** ou **Decimal128**, jamais des flottants.
- Stockez les dates comme des **dates BSON** (en UTC), pas comme du texte.
- Un **ObjectId** contient un horodatage ; il est unique mais pas secret.

## Exercices

### Exercice 1 — Se repérer

Écrivez les commandes mongosh qui sélectionnent la base `boutique`, affichent ses collections puis le nombre de clients.

```solution-mongodb
use boutique
show collections
db.clients.countDocuments()
// 4 avec les données de la leçon 1
```

### Exercice 2 — Choisir le bon type

Quel type BSON choisiriez-vous pour : (a) le prix TTC d'un article ; (b) la date d'inscription d'un client ; (c) le nombre de pages d'un livre ; (d) la liste des tailles disponibles d'un vêtement ?

```solution-text
(a) Decimal128, ou un entier en centimes : jamais un Double pour de l'argent.
(b) Date (par exemple ISODate("2026-09-03T10:00:00Z")), stockée en UTC.
(c) Un entier (Int32 suffit largement).
(d) Un tableau (Array) de chaînes, par exemple ["S", "M", "L"].
```

### Exercice 3 — Dater un ObjectId

Les 8 premiers caractères d'un ObjectId sont `6aec4591`. En vous inspirant du programme de la leçon, écrivez un code JavaScript qui affiche la date de création correspondante.

```solution-js
const secondes = parseInt("6aec4591", 16);
console.log(new Date(secondes * 1000).toISOString());
// 2026-11-05T09:00:01.000Z : une seconde après l'exemple de la leçon
```
"""

M1_L3 = r"""
## Insérer un document : `insertOne`

Les commandes d'écriture et de lecture s'appliquent à une collection : `db.<collection>.<méthode>(...)`. Pour ajouter un document, on utilise `insertOne` :

```mongodb
db.clients.insertOne({ prenom: "Emma", ville: "Lille", email: "emma@exemple.fr" })
```

```text
{
  acknowledged: true,
  insertedId: ObjectId('6aec4590c1d2e3f4a5b6c7d9')
}
```

- `acknowledged: true` signifie que le serveur a **accusé réception** de l'écriture ;
- `insertedId` est l'identifiant du nouveau document. Nous n'avons pas fourni de `_id` : un ObjectId a été généré. Chez vous, sa valeur sera différente.

Vous pouvez aussi choisir vous-même l'identifiant, à condition qu'il soit unique :

```mongodb
db.clients.insertOne({ _id: "C5", prenom: "Yanis", ville: "Lyon", email: "yanis@exemple.fr" })
```

```text
{ acknowledged: true, insertedId: 'C5' }
```

> Fournir son propre `_id` est utile quand la donnée possède déjà un identifiant naturel et stable (une référence produit, un code client). Sinon, laissez MongoDB générer un ObjectId.

## Insérer plusieurs documents : `insertMany`

`insertMany` reçoit un **tableau** de documents et les envoie en une seule fois, ce qui est bien plus rapide que de multiples `insertOne` :

```mongodb
db.produits.insertMany([
  { _id: 9, nom: "Tapis de souris", categorie: "Informatique", prix: 12, stock: 60, tags: ["souris"], notes: [] },
  { _id: 10, nom: "Ventilateur USB", categorie: "Maison", prix: 19, stock: 8, tags: ["usb"], notes: [4] }
])
```

```text
{ acknowledged: true, insertedIds: { '0': 9, '1': 10 } }
```

`insertedIds` associe la **position** de chaque document dans le tableau (0, 1…) à son `_id`.

## Les doublons de `_id`

Que se passe-t-il si l'on insère un `_id` déjà utilisé ?

```mongodb
db.produits.insertOne({ _id: 1, nom: "Autre clavier" })
```

L'insertion est **refusée**. mongosh affiche une erreur dont le message commence par `E11000 duplicate key error` et précise la collection (`boutique.produits`), l'index concerné (`_id_`, l'index unique créé automatiquement sur `_id`) et la valeur en double (`{ _id: 1 }`). Le document existant n'est pas modifié.

## `insertMany` ordonné ou non

Par défaut, `insertMany` est **ordonné** (`ordered: true`) : les documents sont insérés dans l'ordre et l'opération **s'arrête à la première erreur**. Attention, les documents déjà insérés **restent** en base : il n'y a pas d'annulation automatique.

```mongodb
db.produits.insertMany([
  { _id: 11, nom: "Hub USB", categorie: "Informatique", prix: 29, stock: 15 },
  { _id: 1,  nom: "Doublon" },
  { _id: 12, nom: "Support d'écran", categorie: "Maison", prix: 39, stock: 6 }
])
// Erreur sur le document _id: 1 : le produit 11 est inséré, le produit 12 ne l'est pas.
```

Avec l'option `{ ordered: false }`, MongoDB tente **toutes** les insertions et signale les erreurs à la fin : les produits 11 et 12 seraient insérés, seul le doublon serait rejeté.

```mongodb
db.produits.insertMany([ /* ... mêmes documents ... */ ], { ordered: false })
```

| Option | Comportement en cas d'erreur | Usage typique |
|---|---|---|
| `ordered: true` (défaut) | arrêt à la première erreur | les documents dépendent de l'ordre |
| `ordered: false` | toutes les insertions sont tentées | import en masse de documents indépendants |

> Si vous avez besoin du « tout ou rien » sur plusieurs documents, il faut une **transaction** (module 3).

## Créer une collection explicitement

`insertOne` crée la collection si elle n'existe pas. On peut aussi la créer explicitement, ce qui permet de lui donner des options (règles de validation, collection plafonnée…) :

```mongodb
db.createCollection("avis")
```

```text
{ ok: 1 }
```

## Bonnes pratiques de nommage

| Recommandation | Pourquoi |
|---|---|
| Noms de champs courts et explicites (`prix`, `date_commande`) | ils sont stockés dans **chaque** document |
| Une convention unique (`snake_case` ou `camelCase`) | éviter `dateCommande` ici et `date_commande` là |
| Pas de `$` au début ni de `.` dans un nom de champ | ces caractères ont un sens dans les requêtes (`$gt`, `fournisseur.pays`) |
| Collections au pluriel (`produits`, `commandes`) | convention répandue, lecture naturelle |
| Toujours le même type pour un même champ | `prix: 89` ici et `prix: "89"` là rend les requêtes fausses |

Le dernier point est le plus important : MongoDB accepte qu'un champ change de type d'un document à l'autre, mais une recherche `prix > 50` ne trouvera pas un prix stocké sous forme de chaîne. La validation de schéma (module 3) vous protégera de ce genre d'erreur.

## Supprimer une collection

`db.<collection>.drop()` supprime une collection entière, documents et index compris. C'est ce que fait le script de la leçon 1 avant de recharger les données. Cette commande est **irréversible** : réservez-la à vos bases d'entraînement.

> Après avoir testé les insertions de cette leçon, relancez le script de la leçon 1 pour retrouver les 8 produits de départ : les résultats des leçons suivantes sont calculés sur ces données.

## À retenir

- `insertOne(doc)` ajoute un document et renvoie son `insertedId` ; `insertMany([...])` en ajoute plusieurs en un seul aller-retour.
- Sans `_id` fourni, un **ObjectId** est généré ; un `_id` en double est rejeté (erreur `E11000`).
- `insertMany` ordonné s'arrête à la première erreur **sans annuler** les insertions précédentes ; `ordered: false` tente tout.
- Les collections se créent à la première insertion ou avec `createCollection` (pour fixer des options).
- Gardez des noms de champs cohérents et **un seul type par champ**.

## Exercices

### Exercice 1 — Deux nouveaux clients

Insérez en une seule commande deux clients : `C6` (Inès, Nantes, ines@exemple.fr) et `C7` (Hugo, Bordeaux, hugo@exemple.fr). Quel résultat obtenez-vous ?

```solution-mongodb
db.clients.insertMany([
  { _id: "C6", prenom: "Inès", ville: "Nantes", email: "ines@exemple.fr" },
  { _id: "C7", prenom: "Hugo", ville: "Bordeaux", email: "hugo@exemple.fr" }
])
// { acknowledged: true, insertedIds: { '0': 'C6', '1': 'C7' } }
```

### Exercice 2 — Prévoir le résultat

La collection contient déjà le produit `_id: 3`. Combien de documents sont insérés par chacune de ces commandes ?

```mongodb
db.produits.insertMany([{ _id: 20 }, { _id: 3 }, { _id: 21 }])
db.produits.insertMany([{ _id: 22 }, { _id: 3 }, { _id: 23 }], { ordered: false })
```

```solution-text
Première commande (ordonnée) : 1 document (_id 20). L'erreur sur _id 3 arrête l'opération,
_id 21 n'est pas inséré, et _id 20 reste en base.
Seconde commande (ordered: false) : 2 documents (_id 22 et 23). Seul le doublon _id 3 est rejeté.
```

### Exercice 3 — Repérer les problèmes

Que reprochez-vous à ce document, destiné à la collection `produits` ?

```mongodb
db.produits.insertOne({ Nom: "Housse", "prix.ttc": "15", dateAjout: "05/11/2026" })
```

```solution-text
- "Nom" avec une majuscule ne respecte pas la convention des autres documents (nom) : les requêtes
  sur nom ne le trouveront pas.
- "prix.ttc" contient un point : il serait confondu avec le champ imbriqué ttc de prix.
- Le prix est une chaîne ("15") au lieu d'un nombre : les comparaisons numériques l'ignoreront.
- La date est une chaîne au format français : il faut une vraie date, par exemple ISODate("2026-11-05T00:00:00Z").
- Il manque des champs attendus (categorie, stock), ce que la validation de schéma permettra d'interdire.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Interroger et modifier les données (CRUD)
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Lire des documents : `find` et `findOne`

**CRUD** désigne les quatre opérations de base sur des données : *Create* (créer), *Read* (lire), *Update* (modifier), *Delete* (supprimer). Vous connaissez déjà l'insertion ; passons à la lecture.

- `db.produits.find(filtre, projection)` renvoie **tous** les documents qui correspondent au filtre ;
- `db.produits.findOne(filtre, projection)` renvoie **le premier** document trouvé, ou `null` s'il n'y en a aucun.

Le **filtre** est lui-même un document : `{ categorie: "Audio" }` signifie « dont le champ `categorie` vaut `"Audio"` ». Un filtre vide `{}` (ou l'absence de filtre) sélectionne tout.

```mongodb
db.produits.find({ categorie: "Audio" }, { nom: 1, prix: 1 })
```

```text
[
  { _id: 4, nom: 'Casque audio', prix: 129 },
  { _id: 5, nom: 'Enceinte portable', prix: 59 }
]
```

> `find` renvoie un **curseur** (*cursor*) : un pointeur sur les résultats, parcouru au fur et à mesure. mongosh en affiche les 20 premiers documents ; tapez `it` pour voir la suite. Sans tri explicite, l'ordre des résultats n'est **pas garanti** : nos exemples montrent l'ordre d'insertion, le plus courant sur une petite collection.

## La projection : choisir les champs

Le second argument, la **projection**, indique les champs à renvoyer :

- `{ nom: 1, prix: 1 }` : **inclusion**, seulement ces champs… plus `_id`, toujours inclus par défaut ;
- `{ nom: 1, prix: 1, _id: 0 }` : inclusion sans `_id` ;
- `{ fournisseur: 0, notes: 0 }` : **exclusion**, tous les champs sauf ceux-là.

On ne peut pas mélanger inclusion et exclusion dans une même projection, à la seule exception de `_id: 0`. La projection allège les réponses : ne récupérez que ce dont vous avez besoin.

## Les opérateurs de comparaison

Pour autre chose qu'une égalité, on utilise des **opérateurs**, reconnaissables à leur `$` initial. Ils s'écrivent dans un sous-document : `{ champ: { $operateur: valeur } }`.

| Opérateur | Signification | Équivalent SQL |
|---|---|---|
| `$eq` | égal à | `=` |
| `$ne` | différent de | `<>` |
| `$gt` / `$gte` | strictement supérieur / supérieur ou égal | `>` / `>=` |
| `$lt` / `$lte` | strictement inférieur / inférieur ou égal | `<` / `<=` |
| `$in` | appartient à une liste | `IN (...)` |
| `$nin` | n'appartient pas à la liste | `NOT IN (...)` |

```mongodb
db.produits.find({ prix: { $lt: 50 } }, { nom: 1, prix: 1, _id: 0 })
```

```text
[
  { nom: 'Souris sans fil', prix: 25 },
  { nom: 'Lampe de bureau', prix: 35 },
  { nom: 'Webcam HD', prix: 45 }
]
```

Plusieurs opérateurs sur un même champ définissent un intervalle :

```mongodb
db.produits.find({ prix: { $gte: 50, $lte: 150 } }, { nom: 1, _id: 0 })
```

```text
[
  { nom: 'Clavier mécanique' },
  { nom: 'Casque audio' },
  { nom: 'Enceinte portable' }
]
```

## Combiner des conditions

**ET implicite** : plusieurs champs dans le même filtre doivent **tous** être vérifiés.

```mongodb
db.produits.find(
  { categorie: { $in: ["Audio", "Maison"] }, stock: { $gt: 0 } },
  { nom: 1, _id: 0 }
)
```

```text
[
  { nom: 'Enceinte portable' },
  { nom: 'Lampe de bureau' },
  { nom: 'Chaise ergonomique' }
]
```

Le casque (Audio, mais stock nul) est exclu.

**OU** : l'opérateur `$or` reçoit un **tableau** de conditions ; il suffit que l'une soit vraie.

```mongodb
db.produits.find(
  { $or: [ { stock: 0 }, { prix: { $gte: 200 } } ] },
  { nom: 1, prix: 1, stock: 1, _id: 0 }
)
```

```text
[
  { nom: 'Écran 27 pouces', prix: 249, stock: 5 },
  { nom: 'Casque audio', prix: 129, stock: 0 },
  { nom: 'Webcam HD', prix: 45, stock: 0 }
]
```

Il existe aussi `$and` (utile quand deux conditions portent sur le même opérateur, par exemple deux `$or`), `$nor` (aucune condition vraie) et `$not` (négation d'une condition sur un champ).

> Piège classique : `{ prix: { $gt: 50 }, prix: { $lt: 100 } }` ne fait **pas** ce que l'on croit. Un objet ne peut pas avoir deux fois la même clé : la seconde écrase la première et seule `$lt: 100` est appliquée. Écrivez `{ prix: { $gt: 50, $lt: 100 } }`.

## Champs présents ou absents : `$exists` et `$type`

Le schéma étant flexible, il est fréquent de chercher les documents qui possèdent (ou non) un champ :

```mongodb
db.produits.find({ promo: { $exists: true } }, { nom: 1, promo: 1, _id: 0 })
```

```text
[
  { nom: 'Souris sans fil', promo: 10 },
  { nom: 'Lampe de bureau', promo: 15 }
]
```

`$type` filtre selon le type BSON, par exemple `{ prix: { $type: "string" } }` pour débusquer des prix enregistrés par erreur sous forme de texte.

Attention à la différence entre absence et `null` : le filtre `{ promo: null }` trouve les documents où `promo` vaut `null` **ou** n'existe pas. Pour ne viser que l'absence, utilisez `$exists: false`.

## Simuler un filtre en JavaScript

Pour bien comprendre la logique d'un filtre, voici comment on pourrait l'évaluer « à la main » sur un tableau d'objets. Ce n'est pas le moteur de MongoDB, seulement une simulation de la condition `{ categorie: { $in: [...] }, stock: { $gt: 0 } }` :

```js
const produits = [
  { _id: 4, nom: "Casque audio", categorie: "Audio", stock: 0 },
  { _id: 5, nom: "Enceinte portable", categorie: "Audio", stock: 18 },
  { _id: 6, nom: "Lampe de bureau", categorie: "Maison", stock: 25 },
  { _id: 8, nom: "Webcam HD", categorie: "Informatique", stock: 0 },
];

const resultat = produits.filter(
  (p) => ["Audio", "Maison"].includes(p.categorie) && p.stock > 0
);
console.log(resultat.map((p) => p.nom));
```

```text
[ 'Enceinte portable', 'Lampe de bureau' ]
```

Le ET implicite d'un filtre MongoDB correspond au `&&`, et `$in` à `includes`.

## À retenir

- `find(filtre, projection)` renvoie un curseur sur tous les documents correspondants ; `findOne` renvoie le premier ou `null`.
- La **projection** choisit les champs (`1` inclusion, `0` exclusion) ; `_id` est inclus sauf `_id: 0`.
- Opérateurs de comparaison : `$eq`, `$ne`, `$gt`, `$gte`, `$lt`, `$lte`, `$in`, `$nin`.
- Plusieurs champs dans un filtre forment un **ET** ; `$or` prend un tableau de conditions.
- `$exists` teste la présence d'un champ ; `{ champ: null }` trouve aussi les documents où il est absent.
- Sans tri, l'ordre des résultats n'est pas garanti.

## Exercices

### Exercice 1 — Informatique à petit prix

Affichez le nom et le prix (sans `_id`) des produits de catégorie « Informatique » dont le prix est inférieur ou égal à 50 €.

```solution-mongodb
db.produits.find(
  { categorie: "Informatique", prix: { $lte: 50 } },
  { nom: 1, prix: 1, _id: 0 }
)
// [ { nom: 'Souris sans fil', prix: 25 }, { nom: 'Webcam HD', prix: 45 } ]
```

### Exercice 2 — Sans promotion

Affichez le nom des produits **sans** champ `promo` dont la catégorie n'est pas « Informatique ».

```solution-mongodb
db.produits.find(
  { promo: { $exists: false }, categorie: { $ne: "Informatique" } },
  { nom: 1, _id: 0 }
)
// Casque audio, Enceinte portable, Chaise ergonomique (la lampe a une promo)
```

### Exercice 3 — Corriger un filtre

Ce filtre doit trouver les produits dont le stock est compris entre 1 et 10 inclus. Pourquoi renvoie-t-il aussi le casque et la webcam (stock 0) ? Corrigez-le.

```mongodb
db.produits.find({ stock: { $gte: 1 }, stock: { $lte: 10 } })
```

```solution-mongodb
// La clé stock apparaît deux fois : la seconde écrase la première, seul $lte: 10 reste.
db.produits.find({ stock: { $gte: 1, $lte: 10 } }, { nom: 1, stock: 1, _id: 0 })
// Écran 27 pouces (5) et Chaise ergonomique (3)
```
"""

M2_L2 = r"""
## Interroger un document imbriqué : la notation pointée

Pour filtrer sur un champ d'un document imbriqué, on écrit le chemin avec des points, **entre guillemets** : `"fournisseur.pays"`.

```mongodb
db.produits.find({ "fournisseur.pays": "France" }, { nom: 1, _id: 0 })
```

```text
[
  { nom: 'Clavier mécanique' },
  { nom: 'Souris sans fil' },
  { nom: 'Casque audio' },
  { nom: 'Enceinte portable' }
]
```

Les guillemets sont obligatoires : sans eux, `fournisseur.pays` n'est pas un nom de clé JavaScript valide.

> Évitez de comparer un sous-document **entier** : `{ fournisseur: { nom: "TechNord", pays: "France" } }` exige une égalité exacte, **y compris l'ordre des champs**. `{ fournisseur: { pays: "France", nom: "TechNord" } }` ne trouverait rien. La notation pointée n'a pas ce défaut.

## Interroger un tableau

MongoDB traite les tableaux de façon très naturelle : une condition sur un champ tableau est vraie si **au moins un élément** la vérifie.

```mongodb
db.produits.find({ tags: "bluetooth" }, { nom: 1, tags: 1, _id: 0 })
```

```text
[
  { nom: 'Casque audio', tags: [ 'casque', 'sans-fil', 'bluetooth' ] },
  { nom: 'Enceinte portable', tags: [ 'enceinte', 'bluetooth' ] }
]
```

Opérateurs spécifiques aux tableaux :

| Opérateur | Signification | Exemple |
|---|---|---|
| `$all` | contient **tous** les éléments indiqués, dans n'importe quel ordre | `{ tags: { $all: ["usb", "gaming"] } }` |
| `$size` | a exactement n éléments | `{ notes: { $size: 0 } }` |
| `$elemMatch` | **un même élément** vérifie toutes les conditions | `{ notes: { $elemMatch: { $gt: 3, $lt: 5 } } }` |

```mongodb
db.produits.find({ tags: { $all: ["usb", "gaming"] } }, { nom: 1, _id: 0 })
db.produits.find({ notes: { $size: 0 } }, { nom: 1, _id: 0 })
```

```text
[ { nom: 'Clavier mécanique' } ]
[ { nom: 'Enceinte portable' } ]
```

Le premier résultat répond à `$all`, le second à `$size` : l'enceinte est le seul produit sans aucune note.

## La subtilité de `$elemMatch`

Comparez ces deux requêtes, qui cherchent « une note strictement comprise entre 3 et 5 », c'est-à-dire une note de 4 :

```mongodb
db.produits.find({ notes: { $gt: 3, $lt: 5 } }, { nom: 1, notes: 1, _id: 0 })
db.produits.find({ notes: { $elemMatch: { $gt: 3, $lt: 5 } } }, { nom: 1, notes: 1, _id: 0 })
```

- **Sans `$elemMatch`**, chaque condition peut être satisfaite par un élément **différent**. La chaise (`[5, 2]`) est retenue : 5 est supérieur à 3 et 2 est inférieur à 5, alors qu'elle n'a aucune note de 4.
- **Avec `$elemMatch`**, il faut **un même élément** qui vérifie les deux conditions. La chaise est exclue.

La seconde requête renvoie donc le clavier, la souris, le casque et la webcam ; la première renvoie les mêmes produits **plus** la chaise. Retenez : dès que plusieurs conditions doivent porter sur le même élément d'un tableau, utilisez `$elemMatch`. C'est encore plus important avec des tableaux de sous-documents, par exemple pour trouver une ligne de commande dont **le même** article a une quantité de 2 et un prix supérieur à 30 :

```mongodb
db.commandes.find(
  { lignes: { $elemMatch: { quantite: 2, prix_unitaire: { $gt: 30 } } } },
  { _id: 1 }
)
```

```text
[ { _id: 103 } ]
```

La commande 101 a bien une ligne de quantité 2 (les souris à 25 €) et une ligne à plus de 30 € (le clavier), mais pas **la même** : sans `$elemMatch`, elle serait retenue à tort.

## Trier, limiter, sauter

Le curseur renvoyé par `find` accepte des **modificateurs** :

| Méthode | Rôle | Équivalent SQL |
|---|---|---|
| `.sort({ prix: 1 })` | tri croissant (`-1` : décroissant) | `ORDER BY prix` |
| `.limit(n)` | au plus n documents | `LIMIT n` |
| `.skip(n)` | ignore les n premiers | `OFFSET n` |

```mongodb
db.produits.find({}, { nom: 1, prix: 1, _id: 0 }).sort({ prix: -1 }).limit(3)
```

```text
[
  { nom: 'Écran 27 pouces', prix: 249 },
  { nom: 'Chaise ergonomique', prix: 199 },
  { nom: 'Casque audio', prix: 129 }
]
```

Quel que soit l'ordre dans lequel vous les écrivez, MongoDB applique toujours **le tri, puis `skip`, puis `limit`**. Pour la page `p` d'une liste de `n` éléments : `.sort(...).skip((p - 1) * n).limit(n)`. Triez toujours sur un critère qui départage tous les documents (ajoutez `_id` en second critère au besoin) : sinon deux pages peuvent se chevaucher.

> `skip` doit parcourir les documents qu'il ignore : sur de très grandes collections, une pagination par « dernier élément vu » (`{ _id: { $gt: dernierId } }` avec un tri sur `_id`) est plus efficace.

Un tri sur plusieurs champs s'écrit dans l'ordre de priorité : `.sort({ categorie: 1, prix: -1 })` trie par catégorie, puis, à catégorie égale, du plus cher au moins cher.

## Compter et dédoublonner

```mongodb
db.produits.countDocuments({ categorie: "Informatique" })
db.produits.distinct("categorie")
```

```text
4
[ 'Audio', 'Informatique', 'Maison' ]
```

- `countDocuments(filtre)` compte précisément les documents correspondants.
- `estimatedDocumentCount()` donne très vite le nombre **total** de documents, à partir des métadonnées de la collection, sans filtre possible.
- `distinct(champ, filtre)` renvoie les valeurs différentes d'un champ, sous forme de tableau.

## À retenir

- La **notation pointée** (`"fournisseur.pays"`) interroge les champs imbriqués ; évitez de comparer un sous-document entier.
- Une condition sur un tableau est vraie si **au moins un élément** la vérifie.
- `$all`, `$size` et surtout `$elemMatch`, qui impose que **le même élément** vérifie toutes les conditions.
- `.sort()`, `.skip()`, `.limit()` : toujours appliqués dans cet ordre ; triez sur un critère qui départage tout.
- `countDocuments` compte avec un filtre, `distinct` liste les valeurs différentes.

## Exercices

### Exercice 1 — Fournisseurs espagnols

Affichez le nom et le prix des produits dont le fournisseur est situé en Espagne, du moins cher au plus cher.

```solution-mongodb
db.produits.find({ "fournisseur.pays": "Espagne" }, { nom: 1, prix: 1, _id: 0 }).sort({ prix: 1 })
// [ { nom: 'Lampe de bureau', prix: 35 }, { nom: 'Chaise ergonomique', prix: 199 } ]
```

### Exercice 2 — Pagination

Les produits sont affichés par ordre alphabétique de nom, 3 par page. Écrivez la requête de la page 2 et donnez son résultat.

```solution-mongodb
db.produits.find({}, { nom: 1, _id: 0 }).sort({ nom: 1, _id: 1 }).skip(3).limit(3)
// Ordre alphabétique : Casque audio, Chaise ergonomique, Clavier mécanique, Enceinte portable,
// Lampe de bureau, Souris sans fil, Webcam HD, Écran 27 pouces.
// Page 2 : Enceinte portable, Lampe de bureau, Souris sans fil.
// Remarque : par défaut, la comparaison est binaire et « É » est classé après les lettres sans accent ;
// une collation française (option collation) donnerait un ordre plus naturel.
```

### Exercice 3 — Les produits sans fil

Comptez les produits qui ont l'étiquette « sans-fil » **et** au moins une note égale à 5.

```solution-mongodb
db.produits.countDocuments({ tags: "sans-fil", notes: 5 })
// 1 : le casque audio (notes [4, 5, 3]). La souris est sans fil mais n'a pas de note 5.
```
"""

M2_L3 = r"""
## Modifier des documents : `updateOne` et `updateMany`

Une mise à jour prend deux arguments principaux : un **filtre** (quels documents ?) et un **document de mise à jour** (quelles modifications ?), écrit avec des **opérateurs de mise à jour**.

```mongodb
db.produits.updateOne({ _id: 5 }, { $set: { stock: 20 } })
```

```text
{
  acknowledged: true,
  insertedId: null,
  matchedCount: 1,
  modifiedCount: 1,
  upsertedCount: 0
}
```

- `matchedCount` : nombre de documents qui correspondent au filtre ;
- `modifiedCount` : nombre de documents réellement modifiés.

Si vous relancez exactement la même commande, vous obtenez `matchedCount: 1` mais `modifiedCount: 0` : le stock valait déjà 20, MongoDB n'a rien eu à changer.

`updateOne` modifie **le premier** document correspondant ; `updateMany` les modifie **tous** :

```mongodb
db.produits.updateMany({ stock: 0 }, { $set: { disponible: false } })
```

```text
{
  acknowledged: true,
  insertedId: null,
  matchedCount: 2,
  modifiedCount: 2,
  upsertedCount: 0
}
```

Le casque et la webcam reçoivent un nouveau champ `disponible` : `$set` crée le champ s'il n'existe pas.

## Les opérateurs de mise à jour

| Opérateur | Effet | Exemple |
|---|---|---|
| `$set` | donne une valeur à un champ (le crée au besoin) | `{ $set: { prix: 79 } }` |
| `$unset` | supprime un champ | `{ $unset: { promo: "" } }` |
| `$inc` | ajoute un nombre (négatif pour retirer) | `{ $inc: { stock: -1 } }` |
| `$mul` | multiplie | `{ $mul: { prix: 2 } }` |
| `$rename` | renomme un champ | `{ $rename: { promo: "remise" } }` |
| `$push` | ajoute un élément à un tableau | `{ $push: { notes: 5 } }` |
| `$addToSet` | ajoute un élément s'il est absent | `{ $addToSet: { tags: "usb" } }` |
| `$pull` | retire les éléments correspondants | `{ $pull: { tags: "gaming" } }` |

La notation pointée fonctionne aussi : `{ $set: { "fournisseur.pays": "Belgique" } }` ne modifie que le pays, sans toucher au nom du fournisseur.

Plusieurs opérateurs peuvent être combinés dans une seule mise à jour, appliquée **atomiquement** au document :

```mongodb
db.produits.updateOne(
  { _id: 1 },
  { $inc: { stock: -1 }, $push: { notes: 4 }, $addToSet: { tags: "usb" } }
)
```

Le stock du clavier passe de 12 à 11, une note est ajoutée, et `"usb"` n'est pas ajouté une seconde fois puisqu'il est déjà présent.

## Le piège du document sans opérateur

```mongodb
db.produits.updateOne({ _id: 1 }, { stock: 10 })
```

Cette commande est **refusée** par mongosh et par les pilotes récents : un document de mise à jour doit contenir des opérateurs (`$set`…). L'erreur indique que la mise à jour « requiert des opérateurs atomiques ». Pour remplacer volontairement un document entier, il existe une méthode dédiée, `replaceOne`, qui conserve seulement le `_id` :

```mongodb
db.produits.replaceOne({ _id: 6 }, { nom: "Lampe de bureau", categorie: "Maison", prix: 35, stock: 25 })
```

> Tous les champs absents du nouveau document disparaissent : la lampe a perdu ses `tags`, son `fournisseur`, ses `notes` et sa `promo`. Dans la plupart des cas, c'est `$set` que vous voulez.

## Mises à jour conditionnelles et atomiques

Chaque opération sur **un** document est **atomique** : elle s'applique entièrement ou pas du tout, et deux requêtes simultanées ne peuvent pas entremêler leurs modifications sur ce document. On en tire un motif très utile pour décrémenter un stock **sans jamais passer sous zéro** :

```mongodb
db.produits.updateOne({ _id: 7, stock: { $gte: 1 } }, { $inc: { stock: -1 } })
```

Si le stock est épuisé, le filtre ne trouve rien : `matchedCount` vaut 0 et l'application sait que la vente est impossible. Lire le stock, le vérifier dans le code puis écrire la nouvelle valeur serait au contraire dangereux : entre la lecture et l'écriture, un autre client peut acheter le dernier exemplaire.

## Insérer si absent : l'option `upsert`

Avec `{ upsert: true }`, si aucun document ne correspond au filtre, MongoDB en **crée** un à partir du filtre et des modifications :

```mongodb
db.produits.updateOne(
  { _id: 9 },
  { $set: { nom: "Tapis de souris", categorie: "Informatique", prix: 12 }, $inc: { stock: 50 } },
  { upsert: true }
)
```

```text
{
  acknowledged: true,
  insertedId: 9,
  matchedCount: 0,
  modifiedCount: 0,
  upsertedCount: 1
}
```

(Résultat obtenu sur les données de la leçon 1, où le produit 9 n'existe pas.) Relancée, la même commande trouverait le document et ajouterait encore 50 au stock. `upsert` est idéal pour des compteurs ou des imports que l'on veut pouvoir rejouer.

## Modifier et récupérer : `findOneAndUpdate`

`updateOne` ne renvoie que des compteurs. Pour obtenir le document lui-même, utilisez `findOneAndUpdate`. Par défaut il renvoie le document **avant** modification ; dans mongosh, l'option `returnNewDocument: true` renvoie la version modifiée :

```mongodb
db.produits.findOneAndUpdate(
  { _id: 2 },
  { $inc: { stock: -2 } },
  { projection: { nom: 1, stock: 1 }, returnNewDocument: true }
)
```

```text
{ _id: 2, nom: 'Souris sans fil', stock: 38 }
```

## Supprimer : `deleteOne` et `deleteMany`

```mongodb
db.produits.deleteOne({ _id: 9 })
db.commandes.deleteMany({ statut: "annulee" })
```

```text
{ acknowledged: true, deletedCount: 1 }
{ acknowledged: true, deletedCount: 1 }
```

> `deleteMany({})` vide **toute** la collection, sans confirmation. Avant une suppression ou une mise à jour multiple, lancez d'abord un `find` (ou un `countDocuments`) avec le **même filtre** pour vérifier ce qui sera touché.

Dans une vraie application, on préfère souvent la **suppression logique** (*soft delete*) : un champ `supprime_le: new Date()` posé avec `$set`, que les requêtes excluent. Les données restent récupérables et l'historique est conservé.

> Fin de leçon : relancez le script de la leçon 1 pour retrouver les données de départ.

## À retenir

- `updateOne` / `updateMany(filtre, miseAJour, options)` ; le résultat donne `matchedCount` et `modifiedCount`.
- Les modifications passent par des opérateurs : `$set`, `$unset`, `$inc`, `$push`, `$addToSet`, `$pull`…
- Une opération sur un document est **atomique** : `{ stock: { $gte: 1 } }` + `$inc: -1` décrémente sans risque.
- `upsert: true` crée le document s'il n'existe pas ; `replaceOne` remplace tout sauf `_id`.
- `deleteOne` / `deleteMany` suppriment ; vérifiez toujours le filtre avec un `find` avant.

## Exercices

### Exercice 1 — Fin de promotion

Supprimez le champ `promo` de tous les produits qui en ont un, puis vérifiez qu'il n'en reste aucun.

```solution-mongodb
db.produits.updateMany({ promo: { $exists: true } }, { $unset: { promo: "" } })
// matchedCount: 2, modifiedCount: 2
db.produits.countDocuments({ promo: { $exists: true } })
// 0
```

### Exercice 2 — Gérer les étiquettes

Pour la webcam (`_id: 8`) : ajoutez l'étiquette « visio » sans risque de doublon, retirez l'étiquette « usb » et passez son stock à 10, en une seule commande.

```solution-mongodb
db.produits.updateOne(
  { _id: 8 },
  { $addToSet: { tags: "visio" }, $pull: { tags: "usb" }, $set: { stock: 10 } }
)
// tags devient [ 'webcam', 'visio' ] ; stock vaut 10
```

### Exercice 3 — Vente sécurisée

Écrivez la commande qui vend 3 souris (`_id: 2`) seulement s'il en reste au moins 3. Comment l'application sait-elle si la vente a eu lieu ?

```solution-mongodb
db.produits.updateOne({ _id: 2, stock: { $gte: 3 } }, { $inc: { stock: -3 } })
// Si matchedCount vaut 1, la vente est enregistrée (stock 40 -> 37).
// Si matchedCount vaut 0, le stock était insuffisant : rien n'a été modifié.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Dans MongoDB, à quoi correspond une ligne d'une table SQL ?", None,
     ["À une collection", "À un document", "À un champ", "À une base de données"], [1],
     "Une collection joue le rôle de la table et chaque document celui d'une ligne. Un champ correspond à une colonne."),
    ("true_false", "Tous les documents d'une même collection doivent obligatoirement avoir les mêmes champs.", None,
     ["Vrai", "Faux"], [1],
     "Le schéma de MongoDB est flexible : dans la boutique, seuls deux produits ont un champ promo. On peut imposer des règles avec la validation de schéma, mais ce n'est pas obligatoire."),
    ("single", "Que se passe-t-il si vous insérez un document sans champ _id ?", None,
     ["L'insertion est refusée", "Le document est inséré sans identifiant",
      "Un ObjectId est généré automatiquement", "MongoDB prend le plus grand _id existant plus 1"], [2],
     "Le champ _id est obligatoire ; s'il manque, un ObjectId est généré par le shell ou le pilote. MongoDB ne fournit pas d'auto-incrément."),
    ("multiple", "Quels types existent en BSON mais pas en JSON ?", None,
     ["Date", "ObjectId", "Decimal128", "Tableau"], [0, 1, 2],
     "BSON ajoute à JSON des types comme Date, ObjectId et plusieurs types numériques (Int32, Int64, Decimal128). Les tableaux existent déjà en JSON."),
    ("single", "Quel est le meilleur choix pour stocker un prix de 19,99 € ?", None,
     ["Le Double 19.99", "La chaîne \"19,99\"", "L'entier 1999 (centimes) ou un Decimal128", "La chaîne \"19.99 €\""], [2],
     "Les flottants ne représentent pas exactement la plupart des décimaux (0.1 + 0.2 ne vaut pas exactement 0.3). Les centimes entiers ou Decimal128 donnent des calculs exacts ; une chaîne ne se compare pas numériquement."),
    ("single", "Quelle information peut-on extraire d'un ObjectId ?", None,
     ["L'adresse IP du client", "La date de création, à la seconde près", "Le nom de la collection", "Le numéro de version du document"], [1],
     "Les 4 premiers octets d'un ObjectId contiennent un horodatage en secondes ; getTimestamp() le restitue. Les autres octets sont une valeur aléatoire et un compteur."),
    ("single", "Que renvoie cette commande ?", "db.clients.insertOne({ _id: \"C9\", prenom: \"Léa\" })",
     ["{ acknowledged: true, insertedId: 'C9' }", "{ acknowledged: true, insertedId: ObjectId('...') }",
      "{ ok: 1 }", "Une erreur : il manque l'email"], [0],
     "Le _id fourni est utilisé tel quel et renvoyé dans insertedId. Sans validation de schéma, aucun champ n'est obligatoire hormis _id."),
    ("single", "Combien de documents sont insérés si le _id 2 existe déjà ?", "db.produits.insertMany([{ _id: 30 }, { _id: 2 }, { _id: 31 }])",
     ["0", "1", "2", "3"], [1],
     "insertMany est ordonné par défaut : le document 30 est inséré, l'erreur sur le 2 arrête l'opération et le 31 n'est pas tenté. Les insertions déjà faites ne sont pas annulées."),
    ("true_false", "La commande use magasin crée immédiatement une base vide nommée magasin.", None,
     ["Vrai", "Faux"], [1],
     "use change seulement la base courante. La base n'est réellement créée qu'à la première écriture d'un document dans l'une de ses collections."),
    ("multiple", "Quels noms de champs sont à éviter ?", None,
     ["$prix", "prix.ttc", "prix_ttc", "date_commande"], [0, 1],
     "Le $ initial est réservé aux opérateurs et le point sert à désigner les champs imbriqués : ces noms prêtent à confusion dans les requêtes. prix_ttc et date_commande sont des noms clairs."),
]

QUIZ_M2 = [
    ("single", "Quel filtre trouve les produits dont le prix est strictement supérieur à 100 ?", None,
     ["{ prix: > 100 }", "{ prix: { $gt: 100 } }", "{ $gt: { prix: 100 } }", "{ prix: { $gte: 100 } }"], [1],
     "Un opérateur s'écrit dans un sous-document attaché au champ : { champ: { $gt: valeur } }. $gte inclurait 100."),
    ("single", "Que renvoie la projection { nom: 1 } ?", None,
     ["Seulement le champ nom", "Les champs nom et _id", "Tous les champs sauf nom", "Une erreur"], [1],
     "En projection d'inclusion, _id est toujours renvoyé par défaut. Il faut ajouter _id: 0 pour l'exclure."),
    ("single", "Que fait réellement ce filtre ?", "{ stock: { $gt: 5 }, stock: { $lt: 20 } }",
     ["Il cherche un stock entre 5 et 20 exclus", "Il provoque une erreur",
      "Il n'applique que la condition stock < 20", "Il n'applique que la condition stock > 5"], [2],
     "Un objet ne peut pas contenir deux fois la même clé : la seconde valeur écrase la première. Il faut écrire { stock: { $gt: 5, $lt: 20 } }."),
    ("multiple", "Quels filtres trouvent les produits de catégorie Audio OU Maison ?", None,
     ["{ categorie: { $in: [\"Audio\", \"Maison\"] } }", "{ $or: [ { categorie: \"Audio\" }, { categorie: \"Maison\" } ] }",
      "{ categorie: \"Audio\", categorie: \"Maison\" }", "{ categorie: [\"Audio\", \"Maison\"] }"], [0, 1],
     "$in et $or expriment tous deux l'alternative. La troisième écriture se réduit à categorie = Maison (clé en double) ; la quatrième cherche un champ égal au tableau entier."),
    ("single", "Quels produits trouve le filtre { tags: \"usb\" } ?", None,
     ["Ceux dont tags vaut exactement [\"usb\"]", "Ceux dont le tableau tags contient \"usb\"",
      "Aucun : il faut $in pour un tableau", "Ceux dont tags commence par \"usb\""], [1],
     "Sur un tableau, une égalité est vraie si au moins un élément est égal à la valeur : le clavier et la webcam sont trouvés."),
    ("single", "Pourquoi utiliser $elemMatch dans { notes: { $elemMatch: { $gt: 3, $lt: 5 } } } ?", None,
     ["Pour trier les notes", "Pour que le même élément vérifie les deux conditions",
      "Parce que $gt est interdit sur un tableau", "Pour compter les éléments"], [1],
     "Sans $elemMatch, une note pourrait être > 3 et une autre < 5 : la chaise ([5, 2]) serait retenue alors qu'elle n'a aucune note de 4."),
    ("single", "Dans quel ordre MongoDB applique-t-il ces modificateurs ?", "db.produits.find().limit(2).skip(4).sort({ prix: 1 })",
     ["limit, skip, sort", "sort, skip, limit", "skip, limit, sort", "Dans l'ordre d'écriture"], [1],
     "Quel que soit l'ordre d'écriture, le curseur trie d'abord, puis saute les documents demandés, puis limite : on obtient les 5e et 6e produits les moins chers."),
    ("single", "Après updateOne({ _id: 5 }, { $set: { stock: 20 } }) exécuté deux fois de suite, que vaut modifiedCount la seconde fois ?", None,
     ["0", "1", "2", "null"], [0],
     "Le document correspond (matchedCount: 1) mais le stock vaut déjà 20 : rien n'est modifié, donc modifiedCount vaut 0."),
    ("true_false", "updateOne({ _id: 7, stock: { $gte: 1 } }, { $inc: { stock: -1 } }) ne peut pas rendre le stock négatif, même avec des achats simultanés.", None,
     ["Vrai", "Faux"], [0],
     "L'opération est atomique sur le document : la condition et la décrémentation sont évaluées ensemble. Si le stock vaut 0, le filtre ne trouve rien et rien n'est modifié."),
    ("multiple", "Quelles affirmations sur les mises à jour sont exactes ?", None,
     ["$addToSet n'ajoute pas un élément déjà présent", "updateOne({ _id: 1 }, { stock: 10 }) modifie seulement le stock",
      "upsert: true crée un document si aucun ne correspond", "deleteMany({}) supprime tous les documents de la collection"], [0, 2, 3],
     "Un document de mise à jour sans opérateur est refusé (replaceOne sert à remplacer un document entier). Les trois autres affirmations décrivent le comportement normal de $addToSet, d'upsert et de deleteMany."),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir MongoDB et le modèle document",
        "description": "Documents, collections, BSON, le shell mongosh et l'insertion de données.",
        "status": "published",
        "lessons": [
            ("documents-et-collections", "Documents et collections",
             "Le modèle document, la comparaison avec les tables SQL et la base de la formation.", M1_L1, 30),
            ("mongosh-et-bson", "Le shell mongosh et les types BSON",
             "Naviguer dans mongosh, choisir les bons types, comprendre l'ObjectId.", M1_L2, 30),
            ("inserer-des-documents", "Insérer des documents",
             "insertOne, insertMany, doublons de _id et bonnes pratiques de nommage.", M1_L3, 25),
        ],
        "quiz": ("Quiz — Découvrir MongoDB", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Interroger et modifier les données (CRUD)",
        "description": "Filtrer avec find et ses opérateurs, interroger tableaux et sous-documents, modifier et supprimer.",
        "status": "published",
        "lessons": [
            ("find-et-operateurs", "Lire avec find et les opérateurs",
             "Filtres, projections, opérateurs de comparaison, $or, $exists.", M2_L1, 30),
            ("tableaux-tri-pagination", "Tableaux, sous-documents, tri et pagination",
             "Notation pointée, $all, $elemMatch, sort, skip, limit et comptages.", M2_L2, 35),
            ("modifier-et-supprimer", "Modifier et supprimer",
             "updateOne, updateMany, opérateurs de mise à jour, upsert, deleteOne.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Interroger et modifier", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Modéliser, indexer et garantir l'intégrité",
        "description": "Imbrication ou références, index et plans d'exécution, validation de schéma et transactions.",
        "status": "published",
        "lessons": [
            ("imbrication-ou-references", "Modéliser : imbriquer ou référencer",
             "Relations un-à-un, un-à-plusieurs, plusieurs-à-plusieurs et motifs courants.", _m35.M3_L1, 35),
            ("index", "Les index",
             "createIndex, index composés, uniques, multiclés, TTL, texte et explain.", _m35.M3_L2, 35),
            ("validation-et-transactions", "Validation de schéma et transactions",
             "$jsonSchema, niveaux de validation, atomicité et transactions multi-documents.", _m35.M3_L3, 35),
        ],
        "quiz": ("Quiz — Modéliser, indexer et garantir l'intégrité", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Le pipeline d'agrégation",
        "description": "Transformer et analyser les données étape par étape : $match, $group, $sort, $project, $unwind, $lookup.",
        "status": "published",
        "lessons": [
            ("match-group-sort", "Filtrer, regrouper et trier",
             "Le principe du pipeline, $match, $group et ses accumulateurs, $sort, $count.", _m35.M4_L1, 30),
            ("project-unwind-lookup", "Transformer et joindre",
             "$project, $set, expressions, $unwind et la jointure $lookup.", _m35.M4_L2, 35),
            ("analyses-completes", "Des analyses complètes",
             "Chiffre d'affaires par client et par mois, $cond, $out, $merge et performances.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Le pipeline d'agrégation", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "MongoDB dans une application",
        "description": "Se connecter depuis Node.js, sécuriser la base et réaliser un catalogue de produits complet.",
        "status": "published",
        "lessons": [
            ("nodejs", "Utiliser MongoDB depuis Node.js",
             "Le pilote officiel, la connexion, les opérations CRUD et les transactions.", _m35.M5_L1, 30),
            ("securite", "Sécuriser MongoDB",
             "Authentification, rôles, réseau, secrets et injection NoSQL.", _m35.M5_L2, 30),
            ("mini-projet-catalogue", "Mini-projet : un catalogue de produits",
             "Modèle, validation, index, requêtes, agrégations et module Node.js.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — MongoDB dans une application", _m35.QUIZ_M5),
    },
]
