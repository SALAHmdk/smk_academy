"""Modules 3 à 5 de « MongoDB » (importé par content/mongodb.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Modéliser, indexer et garantir l'intégrité
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Modéliser à partir des usages

En SQL, on modélise d'abord les **données** (une table par entité, sans répétition), puis on écrit les requêtes. Avec MongoDB, on part des **usages** : quelles informations l'application lit-elle ensemble ? lesquelles modifie-t-elle souvent ? La règle d'or est souvent résumée ainsi :

> **Ce qui est lu ensemble est stocké ensemble.**

Pour relier deux informations, vous avez deux outils :

- l'**imbrication** (*embedding*) : placer l'une dans l'autre, comme sous-document ou tableau ;
- la **référence** (*reference*) : stocker l'identifiant de l'une dans l'autre, comme une clé étrangère.

## Imbriquer

```mongodb
db.clients.updateOne(
  { _id: "C1" },
  { $set: { adresses: [
      { type: "livraison", rue: "12 rue des Lilas", ville: "Paris", code_postal: "75011" },
      { type: "facturation", rue: "3 avenue Foch", ville: "Paris", code_postal: "75016" }
  ] } }
)
```

| Avantages | Limites |
|---|---|
| une seule lecture renvoie tout | un document ne peut pas dépasser **16 Mo** |
| une mise à jour du document est **atomique** | les informations partagées sont dupliquées |
| pas de jointure à écrire | un tableau qui grandit sans fin alourdit chaque lecture |

L'imbrication convient quand les données imbriquées **appartiennent** au document parent, sont **peu nombreuses** et sont lues avec lui : les adresses d'un client, les lignes d'une commande, les caractéristiques d'un produit.

## Référencer

```mongodb
db.avis.insertOne({ produit_id: 4, client_id: "C3", note: 5,
                    texte: "Très bon son", date: new Date() })
```

| Avantages | Limites |
|---|---|
| pas de duplication : une donnée partagée est modifiée en un seul endroit | il faut une seconde requête ou un `$lookup` |
| aucun risque de dépasser la taille maximale | pas d'atomicité automatique entre deux documents |
| chaque entité peut être interrogée seule | lecture un peu plus coûteuse |

La référence convient quand les données liées sont **nombreuses ou sans limite** (les avis d'un produit, les commandes d'un client), **partagées** entre plusieurs documents, ou **interrogées seules**.

## Les relations classiques

| Relation | Exemple | Choix habituel |
|---|---|---|
| un-à-un | un client et ses préférences | imbriquer |
| un-à-quelques | un client et ses 2 ou 3 adresses | imbriquer un tableau |
| un-à-beaucoup | un produit et ses milliers d'avis | référencer depuis le côté « beaucoup » (`avis.produit_id`) |
| plusieurs-à-plusieurs | des produits et des listes d'envies | tableau d'identifiants d'un côté, ou collection de liaison |

> Dans une relation un-à-beaucoup, placez la référence du côté « beaucoup » : chaque avis porte `produit_id`. Mettre un tableau de milliers d'identifiants d'avis dans le produit créerait un **tableau non borné**, l'erreur de modélisation la plus fréquente.

## Notre boutique, décortiquée

Reprenez une commande de la base :

```mongodb
db.commandes.findOne({ _id: 103 })
```

```text
{
  _id: 103,
  client_id: 'C1',
  date: ISODate('2026-10-02T09:15:00.000Z'),
  statut: 'livree',
  lignes: [ { produit_id: 6, quantite: 2, prix_unitaire: 35 } ]
}
```

- Le **client** est **référencé** : il existe indépendamment des commandes, passe de nombreuses commandes et ses coordonnées peuvent changer.
- Les **lignes** sont **imbriquées** : elles n'ont pas de sens sans la commande, sont peu nombreuses et toujours lues avec elle.
- Le **prix unitaire** est **copié** dans la ligne. C'est une duplication volontaire : il fige le prix payé le jour de l'achat. Si le prix du produit change demain, la commande historique reste juste.

Dupliquer n'est donc pas une faute en soi : c'est un choix, justifié quand la copie a un sens métier (un instantané) ou quand la donnée copiée change rarement.

## Trois motifs courants

**La référence étendue** (*extended reference*) : on référence le client, mais on copie aussi les quelques champs affichés partout, pour éviter une jointure à chaque affichage :

```mongodb
{ _id: 107, client: { _id: "C2", prenom: "Lucas" }, statut: "en_attente", lignes: [ /* ... */ ] }
```

Si Lucas change de prénom, il faudra mettre à jour ses commandes : on n'applique ce motif qu'à des champs **stables**.

**Le sous-ensemble** (*subset*) : on imbrique les 3 avis les plus récents dans le produit (pour la page produit) et on garde **tous** les avis dans la collection `avis`. La page s'affiche en une lecture, et le tableau imbriqué reste borné.

**Le calcul anticipé** (*computed*) : plutôt que de recalculer la note moyenne à chaque affichage, on maintient dans le produit un résumé mis à jour à chaque nouvel avis :

```mongodb
db.produits.updateOne({ _id: 4 }, { $inc: { "avis_resume.nb": 1, "avis_resume.somme": 5 } })
```

La moyenne vaut alors `somme / nb`, sans parcourir les avis. Le mini-projet du module 5 utilise ce motif.

## Suivre une référence côté application

Sans `$lookup` (module 4), l'application suit une référence en deux requêtes : elle lit la commande, puis le client dont l'identifiant y figure. Simulation en JavaScript pur, avec des tableaux à la place des collections :

```js
const clients = [
  { _id: "C1", prenom: "Amina", ville: "Paris" },
  { _id: "C2", prenom: "Lucas", ville: "Lyon" },
];
const commandes = [
  { _id: 101, client_id: "C1", lignes: [{ produit_id: 1, quantite: 1, prix_unitaire: 89 }, { produit_id: 2, quantite: 2, prix_unitaire: 25 }] },
  { _id: 102, client_id: "C2", lignes: [{ produit_id: 3, quantite: 1, prix_unitaire: 249 }] },
];

// 1re « requête » : la commande ; 2e « requête » : le client référencé
const commande = commandes.find((c) => c._id === 101);
const client = clients.find((c) => c._id === commande.client_id);

// Les lignes imbriquées sont déjà là : aucune requête supplémentaire
const total = commande.lignes.reduce((s, l) => s + l.quantite * l.prix_unitaire, 0);
console.log(`Commande ${commande._id} de ${client.prenom} (${client.ville}) : ${total} €`);
```

```text
Commande 101 de Amina (Paris) : 139 €
```

## Une grille de décision

| Question | Plutôt imbriquer si… | Plutôt référencer si… |
|---|---|---|
| Combien d'éléments liés ? | quelques-uns, nombre borné | beaucoup, ou sans limite |
| Lus ensemble ? | presque toujours | souvent séparément |
| Partagés entre documents ? | non | oui |
| Fréquence de modification ? | rare, ou en même temps que le parent | fréquente et indépendante |
| Besoin d'atomicité ? | oui, sur l'ensemble | non, ou transaction acceptable |

## À retenir

- On modélise à partir des **requêtes** de l'application : ce qui est lu ensemble est stocké ensemble.
- **Imbriquer** : données possédées, peu nombreuses, lues avec le parent ; mise à jour atomique.
- **Référencer** : données nombreuses, partagées ou interrogées seules ; pas de tableau non borné.
- Un document est limité à **16 Mo** ; un tableau qui grandit indéfiniment est un signal d'alerte.
- La duplication est un choix légitime pour un instantané (prix payé) ou des champs stables (référence étendue).

## Exercices

### Exercice 1 — Un blog

Un blog contient des articles (titre, texte, auteur, étiquettes) et des commentaires. Certains articles reçoivent des milliers de commentaires. Proposez un modèle.

```solution-mongodb
// Collection articles : les étiquettes (peu nombreuses) sont imbriquées,
// l'auteur est une référence étendue (_id + nom affiché).
{ _id: ObjectId("..."), titre: "Bien débuter", texte: "...",
  auteur: { _id: "U1", nom: "Amina" }, etiquettes: ["mongodb", "debutant"],
  nb_commentaires: 2 }
// Collection commentaires : un document par commentaire, avec la référence à l'article
// (relation un-à-beaucoup sans limite : la référence est du côté « beaucoup »).
{ _id: ObjectId("..."), article_id: ObjectId("..."), auteur: "Lucas", texte: "Merci !", date: new Date() }
```

### Exercice 2 — Plusieurs-à-plusieurs

Des étudiants suivent plusieurs formations et chaque formation compte plusieurs étudiants ; on veut aussi la date d'inscription et la progression. Où stocker ces deux informations ?

```solution-text
Elles appartiennent au couple (étudiant, formation), pas à l'un ou à l'autre. On crée une collection
« inscriptions » : { etudiant_id, formation_id, date_inscription, progression }. C'est l'équivalent
de la table de liaison SQL ; un tableau d'identifiants dans l'étudiant ne permettrait pas de stocker
proprement ces attributs, et risquerait de grandir sans limite côté formation.
```

### Exercice 3 — Repérer l'anti-motif

Un développeur stocke dans chaque produit un tableau `historique_ventes` auquel il ajoute un élément à chaque vente. Quel est le problème ? Que proposez-vous ?

```solution-text
C'est un tableau non borné : il grandit à chaque vente, alourdit chaque lecture du produit
et finira par approcher la limite de 16 Mo par document. Les ventes sont déjà décrites par les
commandes : on les retrouve par une requête (ou une agrégation) sur commandes.lignes.produit_id.
Si l'on a besoin d'un total rapide, on maintient plutôt un compteur dans le produit
({ $inc: { nb_ventes: 1 } }), selon le motif du calcul anticipé.
```
"""

M3_L2 = r"""
## Pourquoi des index ?

Sans index, pour répondre à `db.produits.find({ categorie: "Audio" })`, MongoDB doit lire **chaque document** de la collection et tester la condition : c'est un **parcours complet de collection** (*collection scan*, noté `COLLSCAN`). Sur 8 produits, c'est instantané ; sur 10 millions, c'est très lent.

Un **index** est une structure triée, séparée des documents, qui associe les valeurs d'un champ aux documents qui les contiennent, comme l'index à la fin d'un livre. MongoDB y trouve directement les bons documents : c'est un **parcours d'index** (*index scan*, noté `IXSCAN`). Les index de MongoDB sont des **arbres B** (*B-trees*), qui permettent aussi de trier et de chercher des intervalles.

Voici l'idée, simulée en JavaScript avec une `Map` à la place d'un arbre B :

```js
const produits = [
  { _id: 1, categorie: "Informatique" }, { _id: 2, categorie: "Informatique" },
  { _id: 3, categorie: "Informatique" }, { _id: 4, categorie: "Audio" },
  { _id: 5, categorie: "Audio" }, { _id: 6, categorie: "Maison" },
  { _id: 7, categorie: "Maison" }, { _id: 8, categorie: "Informatique" },
];

// Sans index : chaque document est examiné
let examines = 0;
const trouves = produits.filter((p) => { examines++; return p.categorie === "Audio"; });
console.log("Parcours complet :", examines, "documents examinés,", trouves.length, "trouvés");

// Avec un « index » : valeur -> liste des _id, construit une fois pour toutes
const index = new Map();
for (const p of produits) {
  if (!index.has(p.categorie)) index.set(p.categorie, []);
  index.get(p.categorie).push(p._id);
}
console.log("Avec index :", index.get("Audio"));
```

```text
Parcours complet : 8 documents examinés, 2 trouvés
Avec index : [ 4, 5 ]
```

## Créer et lister des index

Chaque collection possède d'office un index **unique** sur `_id`. Pour en ajouter un :

```mongodb
db.produits.createIndex({ categorie: 1 })
```

```text
categorie_1
```

La commande renvoie le **nom** de l'index, construit à partir du champ et du sens (`1` croissant, `-1` décroissant). Pour un index sur un seul champ, le sens n'a pas d'importance : MongoDB sait le parcourir dans les deux directions.

```mongodb
db.produits.getIndexes()
```

```text
[
  { v: 2, key: { _id: 1 }, name: '_id_' },
  { v: 2, key: { categorie: 1 }, name: 'categorie_1' }
]
```

On supprime un index par son nom : `db.produits.dropIndex("categorie_1")`.

## Vérifier qu'un index est utilisé : `explain`

`explain("executionStats")` exécute la requête et décrit **comment** elle a été traitée :

```mongodb
db.produits.find({ categorie: "Informatique" }).explain("executionStats")
```

La réponse est un long document. Cherchez-y :

| Élément | Signification |
|---|---|
| l'étape `COLLSCAN` ou `IXSCAN` dans le plan gagnant (`winningPlan`) | parcours complet ou parcours d'index |
| `nReturned` | nombre de documents renvoyés |
| `totalKeysExamined` | nombre d'entrées d'index lues |
| `totalDocsExamined` | nombre de documents lus |
| `executionTimeMillis` | durée d'exécution |

Sans l'index, on observe un `COLLSCAN` avec 8 documents examinés pour 4 renvoyés. Avec l'index `categorie_1`, on observe un `IXSCAN` avec 4 clés et 4 documents examinés. Une requête bien indexée examine à peu près autant de documents qu'elle en renvoie.

> La structure exacte du document renvoyé par `explain` varie selon la version de MongoDB. Les noms d'étapes `COLLSCAN` et `IXSCAN` et les compteurs ci-dessus restent les repères à chercher.

## Les index composés

Un **index composé** porte sur plusieurs champs, dans un ordre qui compte :

```mongodb
db.produits.createIndex({ categorie: 1, prix: 1 })
```

Il trie les entrées par catégorie, puis par prix à l'intérieur de chaque catégorie. Il sert donc :

- aux requêtes sur `categorie` seule (c'est un **préfixe** de l'index) ;
- aux requêtes sur `categorie` **et** `prix` ;
- au tri par prix **à l'intérieur** d'une catégorie : `find({ categorie: "Audio" }).sort({ prix: 1 })`.

Il ne sert pas efficacement une requête sur `prix` seul, qui n'est pas un préfixe. L'index précédent `categorie_1` devient d'ailleurs inutile : son rôle est couvert par le préfixe de `categorie_1_prix_1`.

Pour ordonner les champs d'un index composé, une règle empirique très utilisée est **ESR** : d'abord les champs testés par **É**galité, puis ceux du **S**ort (tri), enfin ceux testés par intervalle (**R**ange : `$gt`, `$lt`…).

```mongodb
// Requête : produits d'une catégorie, dont le stock dépasse 5, triés par prix
db.produits.find({ categorie: "Maison", stock: { $gt: 5 } }).sort({ prix: 1 })
// Index conseillé par la règle ESR : égalité, tri, intervalle
db.produits.createIndex({ categorie: 1, prix: 1, stock: 1 })
```

## Les autres types d'index

**Index unique** : interdit les doublons, comme une contrainte `UNIQUE` en SQL.

```mongodb
db.clients.createIndex({ email: 1 }, { unique: true })
db.clients.insertOne({ _id: "C8", prenom: "Copie", email: "amina@exemple.fr" })
// Refusé : erreur E11000 duplicate key error sur l'index email_1
```

**Index multiclé** (*multikey*) : quand le champ indexé est un tableau, MongoDB crée automatiquement une entrée par élément. `db.produits.createIndex({ tags: 1 })` accélère donc `find({ tags: "usb" })`.

**Index TTL** (*time to live*) : supprime automatiquement les documents après un délai, compté à partir d'un champ date. Idéal pour des sessions, des codes de vérification ou des journaux temporaires.

```mongodb
db.sessions.createIndex({ cree_le: 1 }, { expireAfterSeconds: 3600 })
// Les documents sont supprimés environ une heure après la date de leur champ cree_le.
```

La suppression est faite par une tâche de fond qui passe périodiquement (de l'ordre d'une fois par minute) : ne comptez pas sur une expiration à la seconde près.

**Index de texte** : permet une recherche par mots, avec prise en compte de la langue (racines des mots, mots vides). Une collection ne peut avoir qu'un seul index de texte, qui peut couvrir plusieurs champs.

```mongodb
db.produits.createIndex({ nom: "text" }, { default_language: "french" })
db.produits.find({ $text: { $search: "casque" } }, { nom: 1, _id: 0 })
```

```text
[ { nom: 'Casque audio' } ]
```

> MongoDB Atlas propose en plus un moteur de recherche plein texte plus riche (Atlas Search). L'index de texte classique suffit pour des besoins simples.

## Le coût des index

Un index n'est pas gratuit :

- chaque insertion, mise à jour ou suppression doit **aussi** mettre à jour les index concernés ;
- les index occupent de l'espace disque et, pour être efficaces, de la **mémoire vive**.

Créez donc les index qui servent **vos requêtes fréquentes**, vérifiez-les avec `explain`, et supprimez ceux qui ne servent plus. Indexer « tous les champs au cas où » ralentit les écritures sans bénéfice.

## À retenir

- Sans index, une requête fait un **COLLSCAN** ; avec un index adapté, un **IXSCAN**.
- `createIndex({ champ: 1 })`, `getIndexes()`, `dropIndex(nom)` ; `_id` est toujours indexé.
- `explain("executionStats")` compare `totalDocsExamined` et `nReturned`.
- Un index composé sert ses **préfixes** ; ordonnez ses champs selon la règle **ESR** (égalité, tri, intervalle).
- Index **unique**, **multiclé** (tableaux), **TTL** (expiration), **texte** (recherche par mots).
- Chaque index ralentit les écritures : n'indexez que ce que vos requêtes utilisent.

## Exercices

### Exercice 1 — Choisir l'index

L'application affiche très souvent « les produits d'un fournisseur (par son nom), du moins cher au plus cher ». Quel index créez-vous ?

```solution-mongodb
// Égalité sur fournisseur.nom, puis tri sur prix : règle ESR
db.produits.createIndex({ "fournisseur.nom": 1, prix: 1 })
// Requête servie : db.produits.find({ "fournisseur.nom": "SonArt" }).sort({ prix: 1 })
```

### Exercice 2 — Index utile ou non ?

La collection possède l'index `{ categorie: 1, prix: 1 }`. Pour chaque requête, dites si l'index peut être utilisé efficacement : (a) `find({ categorie: "Audio" })` ; (b) `find({ prix: { $lt: 50 } })` ; (c) `find({ categorie: "Maison" }).sort({ prix: -1 })`.

```solution-text
(a) Oui : categorie est le préfixe de l'index.
(b) Pas efficacement : prix seul n'est pas un préfixe ; il faudrait un index { prix: 1 }.
(c) Oui : égalité sur categorie, puis l'index est parcouru à l'envers pour le tri décroissant sur prix.
```

### Exercice 3 — Codes de vérification

Une collection `codes` stocke des codes envoyés par email, avec un champ `envoye_le` (date). Les codes doivent disparaître au bout de 15 minutes, et un même email ne doit avoir qu'un seul code. Écrivez les index.

```solution-mongodb
db.codes.createIndex({ envoye_le: 1 }, { expireAfterSeconds: 900 })   // 15 × 60 secondes
db.codes.createIndex({ email: 1 }, { unique: true })
// Rappel : l'expiration n'est pas instantanée ; vérifiez aussi la date dans l'application.
```
"""

M3_L3 = r"""
## Imposer une structure : la validation de schéma

La souplesse de MongoDB a un revers : rien n'empêche, par défaut, d'insérer un produit sans prix ou avec un stock négatif. La **validation de schéma** permet de fixer des règles que le **serveur** vérifie à chaque insertion et mise à jour. On les exprime avec l'opérateur `$jsonSchema`, inspiré du standard JSON Schema.

Pour une collection existante, on ajoute un validateur avec la commande `collMod` :

```mongodb
db.runCommand({
  collMod: "produits",
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["nom", "categorie", "prix", "stock"],
      properties: {
        nom:       { bsonType: "string", minLength: 2, description: "nom obligatoire (2 caractères minimum)" },
        categorie: { enum: ["Informatique", "Audio", "Maison"] },
        prix:      { bsonType: ["int", "double", "decimal"], minimum: 0 },
        stock:     { bsonType: ["int", "long"], minimum: 0 },
        tags:      { bsonType: "array", items: { bsonType: "string" } },
        fournisseur: {
          bsonType: "object",
          required: ["nom"],
          properties: { nom: { bsonType: "string" }, pays: { bsonType: "string" } }
        }
      }
    }
  },
  validationLevel: "strict",
  validationAction: "error"
})
```

```text
{ ok: 1 }
```

Pour une nouvelle collection, on passe les mêmes options à `db.createCollection("nom", { validator: { ... } })`.

Les mots-clés les plus utiles :

| Mot-clé | Rôle |
|---|---|
| `bsonType` | type attendu (`"string"`, `"int"`, `"double"`, `"decimal"`, `"bool"`, `"date"`, `"objectId"`, `"array"`, `"object"`…) ; un tableau autorise plusieurs types |
| `required` | champs obligatoires |
| `properties` | règles par champ, imbricables |
| `enum` | liste des valeurs autorisées |
| `minimum`, `maximum` | bornes numériques |
| `minLength`, `maxLength`, `pattern` | contraintes sur les chaînes (`pattern` : expression régulière) |
| `items`, `minItems`, `maxItems`, `uniqueItems` | contraintes sur les tableaux |
| `additionalProperties: false` | interdit les champs non listés (pensez alors à déclarer `_id`) |

## Un document refusé

```mongodb
db.produits.insertOne({ _id: 20, nom: "Housse", categorie: "Bagagerie", prix: -5 })
```

L'insertion échoue avec une erreur `Document failed validation`. Le détail de l'erreur (champ `errInfo`) indique les règles non respectées : la catégorie n'appartient pas à la liste, le prix est inférieur au minimum et le champ obligatoire `stock` est absent. Les mises à jour sont contrôlées de la même façon : `updateOne({ _id: 1 }, { $set: { stock: -3 } })` serait refusée.

## Niveaux et actions de validation

| Option | Valeur | Effet |
|---|---|---|
| `validationLevel` | `"strict"` (défaut) | toutes les insertions et mises à jour sont contrôlées |
| | `"moderate"` | les mises à jour de documents **déjà invalides** ne sont pas contrôlées |
| `validationAction` | `"error"` (défaut) | l'écriture invalide est refusée |
| | `"warn"` | l'écriture est acceptée, l'anomalie est inscrite dans le journal du serveur |

Pour ajouter des règles à une collection déjà remplie, une démarche prudente consiste à commencer en `"warn"`, à corriger les documents signalés, puis à passer en `"error"`. Pour trouver les documents qui ne respectent pas un schéma, on peut utiliser `$jsonSchema` comme filtre, inversé par `$nor` :

```mongodb
const schema = db.getCollectionInfos({ name: "produits" })[0].options.validator.$jsonSchema
db.produits.find({ $nor: [ { $jsonSchema: schema } ] })
```

> La validation côté serveur est un **filet de sécurité**, pas un remplacement de la validation dans l'application : celle-ci doit continuer à contrôler les saisies pour afficher des messages clairs à l'utilisateur.

## L'atomicité d'un document

Vous l'avez vu au module 2 : toute opération d'écriture sur **un seul document** est atomique, même si elle modifie plusieurs champs, sous-documents et tableaux à la fois. Bien modéliser (imbriquer ce qui doit changer ensemble) suffit donc dans la grande majorité des cas. Une commande et ses lignes, par exemple, sont écrites en une seule opération.

## Quand faut-il une transaction ?

Certaines opérations touchent **plusieurs documents** qui doivent rester cohérents : créer une commande **et** décrémenter le stock des produits commandés. Si le serveur tombe entre les deux écritures, on obtient une commande sans baisse de stock, ou l'inverse. Une **transaction multi-documents** garantit le « tout ou rien » : soit toutes les écritures sont validées (*commit*), soit aucune (*abort*).

Les transactions MongoDB respectent les propriétés **ACID** (atomicité, cohérence, isolation, durabilité). Elles demandent une condition d'infrastructure :

> Les transactions multi-documents nécessitent un **jeu de réplicas** (*replica set*, plusieurs serveurs qui se recopient) ou un cluster partitionné. Elles ne fonctionnent pas sur un serveur isolé (*standalone*). Les clusters Atlas sont des jeux de réplicas ; en local, on peut démarrer un jeu de réplicas à un seul membre (`mongod --replSet rs0`, puis `rs.initiate()` dans mongosh).

## Une transaction dans mongosh

```mongodb
const session = db.getMongo().startSession()
const produits = session.getDatabase("boutique").getCollection("produits")
const commandes = session.getDatabase("boutique").getCollection("commandes")

session.startTransaction({ readConcern: { level: "snapshot" }, writeConcern: { w: "majority" } })
try {
  const r = produits.updateOne({ _id: 7, stock: { $gte: 1 } }, { $inc: { stock: -1 } })
  if (r.matchedCount === 0) throw new Error("Stock insuffisant")
  commandes.insertOne({ _id: 107, client_id: "C4", date: new Date(), statut: "en_attente",
                        lignes: [ { produit_id: 7, quantite: 1, prix_unitaire: 199 } ] })
  session.commitTransaction()
  print("Commande enregistrée")
} catch (e) {
  session.abortTransaction()
  print("Annulée : " + e.message)
} finally {
  session.endSession()
}
```

Points essentiels :

- les opérations passent par des collections obtenues **depuis la session** : c'est ce qui les rattache à la transaction ;
- tant que la transaction n'est pas validée, ses modifications sont **invisibles** pour les autres clients ;
- une erreur métier (stock insuffisant) doit être **levée explicitement** pour déclencher l'annulation : un `updateOne` qui ne trouve rien n'est pas une erreur ;
- `readConcern` et `writeConcern` fixent le niveau de lecture cohérente et d'accusé d'écriture (ici : confirmé par une majorité des membres du jeu de réplicas).

La logique du « tout ou rien » peut se simuler en JavaScript : on travaille sur une copie de l'état, et on ne la publie qu'en cas de succès.

```js
let etat = { stockChaise: 1, commandes: [] };

function transaction(operations) {
  const copie = structuredClone(etat);       // travail isolé
  try {
    operations(copie);
    etat = copie;                             // commit : tout est publié d'un coup
    return "validée";
  } catch (e) {
    return "annulée (" + e.message + ")";    // abort : l'état d'origine est intact
  }
}

const commander = (s) => {
  s.commandes.push({ produit: "chaise" });
  if (s.stockChaise < 1) throw new Error("stock insuffisant");
  s.stockChaise -= 1;
};

console.log(transaction(commander), etat.stockChaise, etat.commandes.length);
console.log(transaction(commander), etat.stockChaise, etat.commandes.length);
```

```text
validée 0 1
annulée (stock insuffisant) 0 1
```

La seconde commande a bien ajouté une ligne à sa copie avant d'échouer, mais cette écriture n'a jamais été publiée.

## Les bonnes pratiques

- **Préférez la modélisation** : si deux informations doivent toujours changer ensemble, imbriquez-les et une opération atomique suffira.
- Gardez les transactions **courtes** : par défaut, une transaction qui dure plus de 60 secondes est annulée par le serveur.
- Prévoyez de **rejouer** une transaction interrompue par un conflit d'écriture (erreur étiquetée `TransientTransactionError`). Les pilotes proposent pour cela une fonction qui gère ces nouvelles tentatives (`withTransaction`, module 5).
- Une transaction coûte plus cher qu'une écriture simple : ne l'utilisez pas « par précaution » pour chaque opération.

## À retenir

- `$jsonSchema` décrit les règles d'une collection : `required`, `bsonType`, `enum`, `minimum`, `pattern`…
- `collMod` ajoute un validateur à une collection existante ; `createCollection` en fixe un dès la création.
- `validationLevel` (`strict` / `moderate`) et `validationAction` (`error` / `warn`) dosent la sévérité.
- Une écriture sur **un** document est toujours atomique ; une **transaction** rend atomiques plusieurs documents.
- Les transactions exigent un **jeu de réplicas** ou un cluster partitionné, et doivent rester courtes.

## Exercices

### Exercice 1 — Valider les clients

Créez une collection `clients_v2` dont les documents doivent avoir un `prenom` (chaîne non vide), un `email` (chaîne contenant un `@`) et éventuellement une `ville` (chaîne).

```solution-mongodb
db.createCollection("clients_v2", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["prenom", "email"],
      properties: {
        prenom: { bsonType: "string", minLength: 1 },
        email:  { bsonType: "string", pattern: "^[^@\\s]+@[^@\\s]+$" },
        ville:  { bsonType: "string" }
      }
    }
  }
})
// Pensez aussi à un index unique sur email : la validation ne détecte pas les doublons.
```

### Exercice 2 — Accepté ou refusé ?

Avec le validateur `produits` de la leçon, dites si chaque écriture est acceptée : (a) `insertOne({ nom: "Hub", categorie: "Informatique", prix: 29, stock: 0 })` ; (b) `insertOne({ nom: "Hub", categorie: "Informatique", prix: "29", stock: 4 })` ; (c) `updateOne({ _id: 2 }, { $inc: { stock: -50 } })` sur la souris (stock 40).

```solution-text
(a) Acceptée : tous les champs obligatoires sont présents et valides (un stock de 0 respecte minimum: 0).
(b) Refusée : le prix est une chaîne, alors que bsonType n'autorise que int, double ou decimal.
(c) Refusée : le stock deviendrait -10, inférieur au minimum. Le document modifié est contrôlé.
```

### Exercice 3 — Transaction ou pas ?

Pour chaque besoin, faut-il une transaction multi-documents ? (a) Ajouter une ligne à une commande et mettre à jour son total, stocké dans la même commande. (b) Virer 50 € du compte A vers le compte B, deux documents distincts.

```solution-text
(a) Non : la ligne et le total sont dans le même document ; un seul updateOne avec $push et $inc
est atomique.
(b) Oui : deux documents doivent changer ensemble. Sans transaction, une panne entre le débit
et le crédit ferait disparaître ou apparaître de l'argent.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Le pipeline d'agrégation
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le principe du pipeline

`find` sait filtrer, projeter et trier, mais pas **calculer** : total des ventes, moyenne par catégorie, classement des clients… Pour cela, MongoDB propose le **pipeline d'agrégation** (*aggregation pipeline*) : une suite d'**étapes** (*stages*), dans laquelle les documents passent comme sur une chaîne de montage. Chaque étape reçoit les documents produits par la précédente, les transforme et transmet le résultat à la suivante.

```mongodb
db.produits.aggregate([
  { $match: { stock: { $gt: 0 } } },                      // 1. garder les produits en stock
  { $group: { _id: "$categorie",                          // 2. un groupe par catégorie
              nb: { $sum: 1 },
              stockTotal: { $sum: "$stock" } } },
  { $sort: { stockTotal: -1 } }                           // 3. trier les groupes
])
```

```text
[
  { _id: 'Informatique', nb: 3, stockTotal: 57 },
  { _id: 'Maison', nb: 2, stockTotal: 28 },
  { _id: 'Audio', nb: 1, stockTotal: 18 }
]
```

`aggregate` reçoit un **tableau** d'étapes, exécutées dans l'ordre. Chaque étape est un document dont la clé, commençant par `$`, est le nom de l'étape.

## `$match` : filtrer

`$match` utilise **exactement les mêmes filtres** que `find`. Placé en tête du pipeline, il réduit le nombre de documents à traiter et peut s'appuyer sur les index.

## `$group` : regrouper et calculer

`$group` rassemble les documents qui partagent la même valeur de `_id` (la **clé de regroupement**) et produit **un document par groupe**.

- `_id: "$categorie"` : le `$` devant le nom signifie « la **valeur** du champ `categorie` » ; sans `$`, `"categorie"` serait une simple chaîne, identique pour tous les documents.
- `_id: null` : un seul groupe contenant **tous** les documents.
- Les autres champs sont calculés par des **accumulateurs** :

| Accumulateur | Résultat pour chaque groupe |
|---|---|
| `$sum: 1` | nombre de documents |
| `$sum: "$champ"` | somme des valeurs |
| `$avg`, `$min`, `$max` | moyenne, minimum, maximum |
| `$first`, `$last` | valeur du premier / dernier document reçu |
| `$push` | tableau de toutes les valeurs |
| `$addToSet` | tableau des valeurs **distinctes** |

```mongodb
db.produits.aggregate([
  { $group: { _id: "$categorie",
              prixMoyen: { $avg: "$prix" },
              prixMin: { $min: "$prix" },
              prixMax: { $max: "$prix" } } },
  { $sort: { prixMoyen: -1 } }
])
```

```text
[
  { _id: 'Maison', prixMoyen: 117, prixMin: 35, prixMax: 199 },
  { _id: 'Informatique', prixMoyen: 102, prixMin: 25, prixMax: 249 },
  { _id: 'Audio', prixMoyen: 94, prixMin: 59, prixMax: 129 }
]
```

Une statistique globale, sur toute la collection :

```mongodb
db.produits.aggregate([
  { $group: { _id: null, nbProduits: { $sum: 1 }, stockTotal: { $sum: "$stock" }, prixMoyen: { $avg: "$prix" } } }
])
```

```text
[ { _id: null, nbProduits: 8, stockTotal: 103, prixMoyen: 103.75 } ]
```

## `$sort`, `$limit`, `$skip`, `$count`

Ces étapes reprennent les modificateurs de `find`, mais **leur ordre d'écriture compte** : dans un pipeline, chaque étape s'applique au résultat de la précédente.

```mongodb
db.produits.aggregate([
  { $match: { stock: 0 } },
  { $count: "enRupture" }
])
```

```text
[ { enRupture: 2 } ]
```

`$count` remplace les documents par un seul document contenant leur nombre, sous le nom choisi.

## Filtrer après le regroupement

Un `$match` placé **après** `$group` filtre les groupes, comme `HAVING` en SQL. Les catégories ayant au moins deux produits en stock :

```mongodb
db.produits.aggregate([
  { $match: { stock: { $gt: 0 } } },
  { $group: { _id: "$categorie", nb: { $sum: 1 } } },
  { $match: { nb: { $gte: 2 } } },
  { $sort: { _id: 1 } }
])
```

```text
[ { _id: 'Informatique', nb: 3 }, { _id: 'Maison', nb: 2 } ]
```

Après `$group`, les documents n'ont plus que les champs `_id` et `nb` : un filtre sur `categorie` ne trouverait plus rien, la catégorie s'appelle désormais `_id`.

## Collecter des valeurs avec `$push`

```mongodb
db.produits.aggregate([
  { $sort: { prix: 1 } },
  { $group: { _id: "$categorie", produits: { $push: "$nom" } } },
  { $sort: { _id: 1 } }
])
```

```text
[
  { _id: 'Audio', produits: [ 'Enceinte portable', 'Casque audio' ] },
  {
    _id: 'Informatique',
    produits: [ 'Souris sans fil', 'Webcam HD', 'Clavier mécanique', 'Écran 27 pouces' ]
  },
  { _id: 'Maison', produits: [ 'Lampe de bureau', 'Chaise ergonomique' ] }
]
```

Le `$sort` initial fixe l'ordre dans lequel les documents arrivent dans `$group` : chaque liste est donc rangée du moins cher au plus cher.

## Le même calcul en JavaScript

Pour bien comprendre `$match` puis `$group`, voici le premier pipeline de la leçon refait en JavaScript pur, avec `filter` et une boucle d'accumulation :

```js
const produits = [
  { categorie: "Informatique", stock: 12 }, { categorie: "Informatique", stock: 40 },
  { categorie: "Informatique", stock: 5 },  { categorie: "Audio", stock: 0 },
  { categorie: "Audio", stock: 18 },        { categorie: "Maison", stock: 25 },
  { categorie: "Maison", stock: 3 },        { categorie: "Informatique", stock: 0 },
];

const groupes = {};
for (const p of produits.filter((p) => p.stock > 0)) {          // $match
  groupes[p.categorie] ??= { _id: p.categorie, nb: 0, stockTotal: 0 }; // un groupe par clé
  groupes[p.categorie].nb += 1;                                  // $sum: 1
  groupes[p.categorie].stockTotal += p.stock;                    // $sum: "$stock"
}
const resultat = Object.values(groupes).sort((a, b) => b.stockTotal - a.stockTotal); // $sort
for (const g of resultat) console.log(g._id, g.nb, g.stockTotal);
```

```text
Informatique 3 57
Maison 2 28
Audio 1 18
```

## Le pipeline et SQL

| SQL | Étape d'agrégation |
|---|---|
| `WHERE` | `$match` (avant `$group`) |
| `GROUP BY` + fonctions d'agrégation | `$group` + accumulateurs |
| `HAVING` | `$match` (après `$group`) |
| `ORDER BY` | `$sort` |
| `LIMIT` / `OFFSET` | `$limit` / `$skip` |
| `SELECT` (choix et calcul de colonnes) | `$project` (leçon suivante) |
| `JOIN` | `$lookup` (leçon suivante) |

## À retenir

- `aggregate([...])` enchaîne des **étapes** ; chacune travaille sur la sortie de la précédente.
- `$match` filtre (mêmes filtres que `find`) ; placé en premier, il allège tout le pipeline.
- `$group` produit un document par valeur de `_id` ; `"$champ"` désigne la valeur d'un champ ; `_id: null` = un seul groupe.
- Accumulateurs : `$sum`, `$avg`, `$min`, `$max`, `$push`, `$addToSet`, `$first`, `$last`.
- Un `$match` après `$group` filtre les groupes (équivalent de `HAVING`).

## Exercices

### Exercice 1 — Commandes par statut

Comptez les commandes par statut, de la plus fréquente à la moins fréquente (à égalité, par ordre alphabétique de statut).

```solution-mongodb
db.commandes.aggregate([
  { $group: { _id: "$statut", nb: { $sum: 1 } } },
  { $sort: { nb: -1, _id: 1 } }
])
// [ { _id: 'livree', nb: 3 }, { _id: 'annulee', nb: 1 },
//   { _id: 'en_attente', nb: 1 }, { _id: 'expediee', nb: 1 } ]
```

### Exercice 2 — Pays des fournisseurs

Pour chaque pays de fournisseur, affichez le nombre de produits et la liste **sans doublon** des noms de fournisseurs.

```solution-mongodb
db.produits.aggregate([
  { $group: { _id: "$fournisseur.pays", nb: { $sum: 1 }, fournisseurs: { $addToSet: "$fournisseur.nom" } } },
  { $sort: { _id: 1 } }
])
// Allemagne : 2 produits, [ 'VisioPlus' ] ; Espagne : 2, [ 'LumiCasa' ] ;
// France : 4, TechNord et SonArt (l'ordre des éléments d'un $addToSet n'est pas garanti).
```

### Exercice 3 — Trouver l'erreur

Ce pipeline renvoie un tableau vide. Pourquoi ? Corrigez-le.

```mongodb
db.produits.aggregate([
  { $group: { _id: "$categorie", stockTotal: { $sum: "$stock" } } },
  { $match: { categorie: "Audio" } }
])
```

```solution-mongodb
// Après $group, les documents ne contiennent plus que _id et stockTotal : le champ categorie
// n'existe plus. Deux corrections possibles :
db.produits.aggregate([
  { $group: { _id: "$categorie", stockTotal: { $sum: "$stock" } } },
  { $match: { _id: "Audio" } }
])
// ou, mieux, filtrer AVANT de regrouper (moins de documents à traiter) :
db.produits.aggregate([
  { $match: { categorie: "Audio" } },
  { $group: { _id: "$categorie", stockTotal: { $sum: "$stock" } } }
])
// [ { _id: 'Audio', stockTotal: 18 } ]
```
"""

M4_L2 = r"""
## `$project` : choisir et calculer des champs

`$project` façonne chaque document : il garde, retire ou **calcule** des champs. Sa syntaxe prolonge celle des projections de `find` (`1` pour garder, `0` pour retirer) et y ajoute des **expressions**.

```mongodb
db.produits.aggregate([
  { $project: { _id: 0, nom: 1, valeurStock: { $multiply: ["$prix", "$stock"] } } },
  { $sort: { valeurStock: -1 } },
  { $limit: 3 }
])
```

```text
[
  { nom: 'Écran 27 pouces', valeurStock: 1245 },
  { nom: 'Clavier mécanique', valeurStock: 1068 },
  { nom: 'Enceinte portable', valeurStock: 1062 }
]
```

Une **expression** est un document dont la clé est un **opérateur d'expression** et la valeur ses arguments, souvent dans un tableau. Quelques familles :

| Famille | Opérateurs | Exemple |
|---|---|---|
| Arithmétique | `$add`, `$subtract`, `$multiply`, `$divide`, `$round` | `{ $round: [{ $divide: ["$prix", 1.2] }, 2] }` |
| Texte | `$concat`, `$toUpper`, `$toLower`, `$substrCP` | `{ $concat: ["$nom", " (", "$categorie", ")"] }` |
| Tableaux | `$size`, `$avg`, `$sum`, `$map`, `$filter`, `$in` | `{ $size: "$tags" }` |
| Conditions | `$cond`, `$ifNull`, `$switch` | leçon suivante |
| Dates | `$year`, `$month`, `$dateToString` | leçon suivante |

Rappel : `"$prix"` est la **valeur** du champ `prix` ; `"prix"` est la chaîne de caractères « prix ».

## `$set` (ou `$addFields`) : ajouter des champs

`$project` ne garde que ce que vous citez. Pour **ajouter** des champs en conservant tous les autres, utilisez `$set` (alias de `$addFields`) :

```mongodb
db.produits.aggregate([
  { $set: { noteMoyenne: { $round: [{ $avg: "$notes" }, 1] }, nbNotes: { $size: "$notes" } } },
  { $sort: { noteMoyenne: -1 } },
  { $limit: 3 },
  { $project: { _id: 0, nom: 1, noteMoyenne: 1, nbNotes: 1 } }
])
```

```text
[
  { nom: 'Écran 27 pouces', noteMoyenne: 5, nbNotes: 1 },
  { nom: 'Clavier mécanique', noteMoyenne: 4.7, nbNotes: 3 },
  { nom: 'Casque audio', noteMoyenne: 4, nbNotes: 3 }
]
```

Appliqué à un tableau, `$avg` calcule la moyenne de ses éléments : 14 / 3 pour le clavier, arrondi à 4,7. Pour un tableau vide (l'enceinte), il renvoie `null`, qui se classe après tous les nombres dans un tri décroissant.

> Une seule note de 5 suffit à placer l'écran en tête. Dans un vrai classement, on exigerait un nombre minimal d'avis : `{ $match: { nbNotes: { $gte: 2 } } }` après le `$set`.

## Calculer sur un tableau : `$map`

Le total d'une commande est la somme, sur ses lignes, de `quantite × prix_unitaire`. `$map` applique une expression à **chaque élément** d'un tableau ; `$sum` additionne ensuite le tableau obtenu :

```mongodb
db.commandes.aggregate([
  { $project: { total: { $sum: { $map: {
      input: "$lignes",
      as: "l",
      in: { $multiply: ["$$l.quantite", "$$l.prix_unitaire"] }
  } } } } }
])
```

```text
[
  { _id: 101, total: 139 },
  { _id: 102, total: 249 },
  { _id: 103, total: 70 },
  { _id: 104, total: 188 },
  { _id: 105, total: 45 },
  { _id: 106, total: 224 }
]
```

Le double dollar `$$l` désigne la **variable** `l` déclarée par `as` : l'élément en cours du tableau.

## `$unwind` : un document par élément de tableau

`$unwind` « déroule » un tableau : il produit **une copie du document pour chaque élément**, le champ tableau étant remplacé par cet élément.

```mongodb
db.produits.aggregate([
  { $match: { _id: 1 } },
  { $unwind: "$tags" },
  { $project: { nom: 1, tags: 1 } }
])
```

```text
[
  { _id: 1, nom: 'Clavier mécanique', tags: 'clavier' },
  { _id: 1, nom: 'Clavier mécanique', tags: 'usb' },
  { _id: 1, nom: 'Clavier mécanique', tags: 'gaming' }
]
```

Combiné à `$group`, il permet de compter les éléments de tous les tableaux, ici les étiquettes les plus utilisées :

```mongodb
db.produits.aggregate([
  { $unwind: "$tags" },
  { $group: { _id: "$tags", nb: { $sum: 1 } } },
  { $sort: { nb: -1, _id: 1 } },
  { $limit: 3 }
])
```

```text
[
  { _id: 'bluetooth', nb: 2 },
  { _id: 'sans-fil', nb: 2 },
  { _id: 'usb', nb: 2 }
]
```

> Un document dont le tableau est vide ou absent **disparaît** après `$unwind`. Pour le conserver, écrivez `{ $unwind: { path: "$notes", preserveNullAndEmptyArrays: true } }`.

## `$lookup` : la jointure

`$lookup` ajoute à chaque document les documents correspondants d'une **autre collection** de la même base :

```mongodb
db.commandes.aggregate([
  { $match: { statut: "livree" } },
  { $lookup: {
      from: "clients",            // collection à joindre
      localField: "client_id",    // champ de la commande
      foreignField: "_id",        // champ du client
      as: "client"                // nom du champ ajouté
  } },
  { $limit: 1 }
])
```

```text
[
  {
    _id: 101,
    client_id: 'C1',
    date: ISODate('2026-09-03T10:00:00.000Z'),
    statut: 'livree',
    lignes: [
      { produit_id: 1, quantite: 1, prix_unitaire: 89 },
      { produit_id: 2, quantite: 2, prix_unitaire: 25 }
    ],
    client: [
      {
        _id: 'C1',
        prenom: 'Amina',
        ville: 'Paris',
        email: 'amina@exemple.fr'
      }
    ]
  }
]
```

Le champ `client` est **toujours un tableau**, même s'il n'y a qu'un client correspondant (ou aucun : tableau vide). On le « déroule » donc souvent avec `$unwind` avant d'en extraire des champs :

```mongodb
db.commandes.aggregate([
  { $match: { statut: "livree" } },
  { $lookup: { from: "clients", localField: "client_id", foreignField: "_id", as: "client" } },
  { $unwind: "$client" },
  { $project: { prenom: "$client.prenom", ville: "$client.ville" } }
])
```

```text
[
  { _id: 101, prenom: 'Amina', ville: 'Paris' },
  { _id: 102, prenom: 'Lucas', ville: 'Lyon' },
  { _id: 103, prenom: 'Amina', ville: 'Paris' }
]
```

`$lookup` se comporte comme une **jointure externe gauche** (`LEFT JOIN`) : un document sans correspondance est conservé avec un tableau vide. Vérifions-le en partant des clients :

```mongodb
db.clients.aggregate([
  { $lookup: { from: "commandes", localField: "_id", foreignField: "client_id", as: "cmd" } },
  { $project: { prenom: 1, nbCommandes: { $size: "$cmd" } } }
])
```

```text
[
  { _id: 'C1', prenom: 'Amina', nbCommandes: 2 },
  { _id: 'C2', prenom: 'Lucas', nbCommandes: 2 },
  { _id: 'C3', prenom: 'Sofia', nbCommandes: 2 },
  { _id: 'C4', prenom: 'Karim', nbCommandes: 0 }
]
```

Karim, qui n'a jamais commandé, apparaît avec 0 commande.

> `$lookup` est pratique mais plus coûteux qu'une lecture simple : indexez le champ `foreignField` (`commandes.client_id` ici) et, si une jointure est faite à chaque affichage, demandez-vous si une imbrication ou une référence étendue ne serait pas plus adaptée.

## À retenir

- `$project` garde, retire et calcule des champs ; `$set` (`$addFields`) ajoute des champs en gardant les autres.
- Les **expressions** (`$multiply`, `$concat`, `$size`, `$avg`…) calculent à partir de `"$champ"`.
- `$map` transforme chaque élément d'un tableau ; `$$variable` désigne l'élément courant.
- `$unwind` produit un document par élément de tableau (les tableaux vides disparaissent par défaut).
- `$lookup` joint une autre collection et produit **toujours un tableau** ; c'est une jointure externe gauche.

## Exercices

### Exercice 1 — Prix hors taxes

Affichez, pour chaque produit de la catégorie Maison, son nom et son prix hors taxes (prix / 1,2), arrondi à 2 décimales.

```solution-mongodb
db.produits.aggregate([
  { $match: { categorie: "Maison" } },
  { $project: { _id: 0, nom: 1, prixHT: { $round: [{ $divide: ["$prix", 1.2] }, 2] } } }
])
// [ { nom: 'Lampe de bureau', prixHT: 29.17 }, { nom: 'Chaise ergonomique', prixHT: 165.83 } ]
```

### Exercice 2 — Quantités vendues

En partant des commandes non annulées, calculez la quantité totale vendue de chaque produit (par `produit_id`), de la plus grande à la plus petite.

```solution-mongodb
db.commandes.aggregate([
  { $match: { statut: { $ne: "annulee" } } },
  { $unwind: "$lignes" },
  { $group: { _id: "$lignes.produit_id", quantite: { $sum: "$lignes.quantite" } } },
  { $sort: { quantite: -1, _id: 1 } }
])
// Produit 2 : 3 ; produit 6 : 2 ; produits 1, 3, 4, 5 et 7 : 1 chacun.
// Le produit 8 n'apparaît pas : sa seule commande (105) est annulée.
```

### Exercice 3 — Le nom des produits commandés

Pour la commande 104, affichez la liste des noms des produits commandés. Indice : `$lookup` accepte un `localField` qui désigne un tableau ; il cherche alors chacune de ses valeurs.

```solution-mongodb
db.commandes.aggregate([
  { $match: { _id: 104 } },
  { $lookup: { from: "produits", localField: "lignes.produit_id", foreignField: "_id", as: "produits" } },
  { $project: { noms: "$produits.nom" } }
])
// [ { _id: 104, noms: [ 'Casque audio', 'Enceinte portable' ] } ]
// "$produits.nom" appliqué à un tableau de documents renvoie le tableau de leurs noms.
```
"""

M4_L3 = r"""
## Assembler les étapes

Les vraies analyses enchaînent plusieurs étapes. La méthode est toujours la même : **filtrer** tôt, **dérouler** et **calculer**, **regrouper**, **joindre** les libellés, **trier**, puis **mettre en forme**. Construisez le pipeline étape par étape, en exécutant à chaque fois pour vérifier le résultat intermédiaire.

## Chiffre d'affaires par client

On veut, pour chaque client, le chiffre d'affaires (CA) des commandes non annulées et son nombre de commandes, avec son prénom.

```mongodb
db.commandes.aggregate([
  { $match: { statut: { $ne: "annulee" } } },
  { $unwind: "$lignes" },
  { $group: {
      _id: "$client_id",
      ca: { $sum: { $multiply: ["$lignes.quantite", "$lignes.prix_unitaire"] } },
      commandes: { $addToSet: "$_id" }
  } },
  { $lookup: { from: "clients", localField: "_id", foreignField: "_id", as: "client" } },
  { $unwind: "$client" },
  { $project: { _id: 0, prenom: "$client.prenom", ca: 1, nbCommandes: { $size: "$commandes" } } },
  { $sort: { ca: -1 } }
])
```

```text
[
  { ca: 412, prenom: 'Sofia', nbCommandes: 2 },
  { ca: 249, prenom: 'Lucas', nbCommandes: 1 },
  { ca: 209, prenom: 'Amina', nbCommandes: 2 }
]
```

Deux détails importants :

- Après `$unwind`, il y a **un document par ligne** de commande. Compter avec `$sum: 1` donnerait le nombre de **lignes** (3 pour Amina, qui a 2 commandes). D'où l'astuce : collecter les numéros de commande distincts avec `$addToSet`, puis mesurer le tableau avec `$size`.
- Le `$lookup` est placé **après** `$group` : on joint 3 groupes au lieu de 8 lignes. Joindre le plus tard possible, sur le moins de documents possible, est une bonne habitude.

## Chiffre d'affaires par mois

`$dateToString` transforme une date en texte selon un format ; avec `"%Y-%m"`, toutes les dates d'un même mois donnent la même chaîne, parfaite comme clé de regroupement.

```mongodb
db.commandes.aggregate([
  { $match: { statut: { $ne: "annulee" } } },
  { $set: { total: { $sum: { $map: { input: "$lignes", as: "l",
                                     in: { $multiply: ["$$l.quantite", "$$l.prix_unitaire"] } } } } } },
  { $group: { _id: { $dateToString: { format: "%Y-%m", date: "$date" } },
              ca: { $sum: "$total" }, nbCommandes: { $sum: 1 } } },
  { $sort: { _id: 1 } }
])
```

```text
[
  { _id: '2026-09', ca: 388, nbCommandes: 2 },
  { _id: '2026-10', ca: 258, nbCommandes: 2 },
  { _id: '2026-11', ca: 224, nbCommandes: 1 }
]
```

> Les dates sont stockées en UTC et `$dateToString` les interprète en UTC par défaut. Une commande passée le 31 à 23 h 30 à Paris tombe déjà le 1er du mois suivant en UTC… ou l'inverse. Pour un découpage en heure locale, ajoutez l'option `timezone: "Europe/Paris"`.

Vérifions ces chiffres avec le même calcul en JavaScript pur :

```js
const commandes = [
  { date: "2026-09-03T10:00:00Z", statut: "livree", lignes: [[1, 89], [2, 25]] },
  { date: "2026-09-15T14:30:00Z", statut: "livree", lignes: [[1, 249]] },
  { date: "2026-10-02T09:15:00Z", statut: "livree", lignes: [[2, 35]] },
  { date: "2026-10-10T16:45:00Z", statut: "expediee", lignes: [[1, 129], [1, 59]] },
  { date: "2026-10-21T11:00:00Z", statut: "annulee", lignes: [[1, 45]] },
  { date: "2026-11-02T08:20:00Z", statut: "en_attente", lignes: [[1, 25], [1, 199]] },
]; // lignes : [quantité, prix unitaire]

const parMois = {};
for (const c of commandes.filter((c) => c.statut !== "annulee")) {
  const mois = c.date.slice(0, 7);                                  // "%Y-%m"
  const total = c.lignes.reduce((s, [q, p]) => s + q * p, 0);       // $sum + $map
  parMois[mois] ??= { ca: 0, nbCommandes: 0 };
  parMois[mois].ca += total;
  parMois[mois].nbCommandes += 1;
}
for (const mois of Object.keys(parMois).sort()) console.log(mois, parMois[mois]);
```

```text
2026-09 { ca: 388, nbCommandes: 2 }
2026-10 { ca: 258, nbCommandes: 2 }
2026-11 { ca: 224, nbCommandes: 1 }
```

## Conditions : `$cond`, `$switch`, `$ifNull`

`$cond` choisit entre deux valeurs selon une condition : `{ $cond: [condition, siVrai, siFaux] }`. `$switch` enchaîne plusieurs cas, comme `CASE WHEN` en SQL. Classons les produits selon leur niveau de stock :

```mongodb
db.produits.aggregate([
  { $set: { niveau: { $switch: {
      branches: [
        { case: { $eq: ["$stock", 0] }, then: "rupture" },
        { case: { $lt: ["$stock", 10] }, then: "faible" }
      ],
      default: "suffisant"
  } } } },
  { $group: { _id: "$niveau", nb: { $sum: 1 }, produits: { $push: "$nom" } } },
  { $sort: { _id: 1 } }
])
```

```text
[
  {
    _id: 'faible',
    nb: 2,
    produits: [ 'Écran 27 pouces', 'Chaise ergonomique' ]
  },
  { _id: 'rupture', nb: 2, produits: [ 'Casque audio', 'Webcam HD' ] },
  {
    _id: 'suffisant',
    nb: 4,
    produits: [
      'Clavier mécanique',
      'Souris sans fil',
      'Enceinte portable',
      'Lampe de bureau'
    ]
  }
]
```

Comme en SQL, la **première** branche vraie l'emporte : un stock de 0 est aussi inférieur à 10, mais il est classé « rupture » car ce cas est testé en premier.

`$ifNull` remplace une valeur absente ou nulle : `{ $ifNull: ["$promo", 0] }` vaut la promotion si elle existe, 0 sinon. C'est indispensable avant un calcul, car une opération arithmétique avec `null` donne `null`.

## Les meilleures ventes, avec leur nom

```mongodb
db.commandes.aggregate([
  { $match: { statut: { $ne: "annulee" } } },
  { $unwind: "$lignes" },
  { $group: { _id: "$lignes.produit_id", quantite: { $sum: "$lignes.quantite" } } },
  { $sort: { quantite: -1, _id: 1 } },
  { $limit: 2 },
  { $lookup: { from: "produits", localField: "_id", foreignField: "_id", as: "produit" } },
  { $project: { _id: 0, nom: { $first: "$produit.nom" }, quantite: 1 } }
])
```

```text
[
  { quantite: 3, nom: 'Souris sans fil' },
  { quantite: 2, nom: 'Lampe de bureau' }
]
```

`$first`, utilisé ici comme expression, renvoie le premier élément d'un tableau : une alternative à `$unwind` quand on attend une seule correspondance.

## Enregistrer le résultat : `$out` et `$merge`

Un pipeline peut écrire son résultat dans une collection, par exemple pour préparer chaque nuit des statistiques consultées toute la journée :

- `{ $out: "stats_categories" }` **remplace** entièrement la collection cible par le résultat ;
- `{ $merge: { into: "stats_categories", whenMatched: "replace", whenNotMatched: "insert" } }` **fusionne** le résultat avec la collection existante, document par document (par défaut, la correspondance se fait sur `_id`).

Ces deux étapes doivent être **les dernières** du pipeline.

```mongodb
db.produits.aggregate([
  { $group: { _id: "$categorie", nb: { $sum: 1 }, stockTotal: { $sum: "$stock" }, maj: { $max: "$$NOW" } } },
  { $merge: { into: "stats_categories", whenMatched: "replace", whenNotMatched: "insert" } }
])
```

`$$NOW` est une variable système qui contient la date et l'heure de l'exécution.

## Performances d'un pipeline

| Conseil | Pourquoi |
|---|---|
| Commencer par `$match` (et `$sort`) | ces étapes peuvent utiliser les index si elles sont en tête |
| Retirer tôt les champs inutiles | moins de données transportées d'étape en étape |
| `$lookup` après `$group` ou `$limit` | moins de jointures à effectuer |
| `$sort` suivi de `$limit` | MongoDB ne garde en mémoire que les meilleurs documents |
| Vérifier avec `explain` | `db.commandes.explain("executionStats").aggregate([...])` |

Chaque étape dispose d'une quantité de mémoire limitée (100 Mo). Au-delà, l'étape doit écrire des fichiers temporaires sur disque, ce que contrôle l'option `allowDiskUse` ; selon la version, ce recours au disque est autorisé par défaut ou doit être demandé explicitement.

## À retenir

- Méthode : filtrer, dérouler, calculer, regrouper, joindre, trier, mettre en forme, en vérifiant chaque étape.
- Après `$unwind`, `$sum: 1` compte des **éléments** ; pour compter des documents d'origine, `$addToSet` puis `$size`.
- `$dateToString` (format `"%Y-%m"`) regroupe par période ; attention au fuseau horaire.
- `$cond`, `$switch` et `$ifNull` ajoutent de la logique conditionnelle.
- `$out` remplace, `$merge` fusionne : toujours en dernière étape.
- `$match` en tête, `$lookup` le plus tard possible, `$sort` + `$limit` ensemble.

## Exercices

### Exercice 1 — Panier moyen

Calculez le panier moyen (CA moyen par commande) des commandes non annulées, arrondi à 2 décimales.

```solution-mongodb
db.commandes.aggregate([
  { $match: { statut: { $ne: "annulee" } } },
  { $set: { total: { $sum: { $map: { input: "$lignes", as: "l",
                                     in: { $multiply: ["$$l.quantite", "$$l.prix_unitaire"] } } } } } },
  { $group: { _id: null, panierMoyen: { $avg: "$total" } } },
  { $project: { _id: 0, panierMoyen: { $round: ["$panierMoyen", 2] } } }
])
// [ { panierMoyen: 174 } ] : (139 + 249 + 70 + 188 + 224) / 5 = 870 / 5
```

### Exercice 2 — Valeur du stock par catégorie

Calculez pour chaque catégorie la valeur totale du stock (prix × stock), de la plus grande à la plus petite.

```solution-mongodb
db.produits.aggregate([
  { $group: { _id: "$categorie", valeur: { $sum: { $multiply: ["$prix", "$stock"] } } } },
  { $sort: { valeur: -1 } }
])
// Informatique : 3313 ; Maison : 1472 ; Audio : 1062
```

### Exercice 3 — Prix après promotion

Affichez le nom et le prix après promotion de chaque produit (la promotion est un pourcentage, absente pour la plupart des produits), pour la catégorie Maison.

```solution-mongodb
db.produits.aggregate([
  { $match: { categorie: "Maison" } },
  { $project: { _id: 0, nom: 1,
      prixFinal: { $multiply: ["$prix", { $subtract: [1, { $divide: [{ $ifNull: ["$promo", 0] }, 100] }] }] } } }
])
// [ { nom: 'Lampe de bureau', prixFinal: 29.75 }, { nom: 'Chaise ergonomique', prixFinal: 199 } ]
// Sans $ifNull, le prix de la chaise vaudrait null.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — MongoDB dans une application
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Le pilote officiel

Une application ne passe pas par mongosh : elle utilise un **pilote** (*driver*), une bibliothèque qui parle le protocole de MongoDB. Il en existe un officiel pour la plupart des langages (Node.js, Python, Java, C#, Go…). Cette leçon utilise le pilote **Node.js**, dont l'API est très proche des commandes mongosh que vous connaissez.

```bash
mkdir boutique-api && cd boutique-api
npm init -y
npm pkg set type=module          # pour utiliser import / export
npm install mongodb
```

> Les exemples de cette leçon ont besoin d'un serveur MongoDB et du paquet `mongodb` : ils ne sont pas exécutables dans le navigateur de la plateforme. Les résultats indiqués en commentaire sont ceux attendus avec les données de la leçon 1.

## Se connecter

```js
// connexion.mjs
import { MongoClient } from "mongodb";

const uri = process.env.MONGODB_URI;            // jamais en dur dans le code
if (!uri) throw new Error("Variable MONGODB_URI manquante");

const client = new MongoClient(uri);

async function main() {
  try {
    await client.connect();
    const produits = client.db("boutique").collection("produits");
    const liste = await produits
      .find({ categorie: "Audio" }, { projection: { _id: 0, nom: 1, prix: 1 } })
      .sort({ prix: 1 })
      .toArray();
    console.log(liste);
    // [ { nom: 'Enceinte portable', prix: 59 }, { nom: 'Casque audio', prix: 129 } ]
  } finally {
    await client.close();
  }
}

main().catch(console.error);
```

L'URI est lue dans une **variable d'environnement**. En local, on la place dans un fichier `.env` (ajouté au `.gitignore`), que Node.js sait charger lui-même :

```bash
echo 'MONGODB_URI=mongodb://127.0.0.1:27017' > .env
node --env-file=.env connexion.mjs
```

Différences avec mongosh à connaître :

| mongosh | Pilote Node.js |
|---|---|
| `db.produits` | `client.db("boutique").collection("produits")` |
| résultats immédiats | méthodes **asynchrones** : `await` obligatoire |
| `find(filtre, projection)` | `find(filtre, { projection })` : la projection est une **option** |
| le curseur s'affiche tout seul | `await curseur.toArray()` (ou `for await (const doc of curseur)`) |
| `ObjectId('...')` | `new ObjectId("...")`, importé depuis `mongodb` |

## Un seul client pour toute l'application

Un `MongoClient` gère un **pool de connexions** : un ensemble de connexions ouvertes, réutilisées d'une requête à l'autre. Créez-le **une seule fois** au démarrage et partagez-le ; ouvrir et fermer un client à chaque requête HTTP est lent et peut épuiser les connexions du serveur.

```js
// db.mjs : module partagé par toute l'application
import { MongoClient } from "mongodb";

const client = new MongoClient(process.env.MONGODB_URI);
export const db = client.db("boutique");
export const fermer = () => client.close();
```

Les opérations connectent le client automatiquement à la première utilisation ; `client.close()` se fait à l'arrêt de l'application.

## Les opérations CRUD

```js
import { ObjectId } from "mongodb";
import { db } from "./db.mjs";

const clients = db.collection("clients");

// Créer
const res = await clients.insertOne({ prenom: "Inès", ville: "Nantes", email: "ines@exemple.fr" });
console.log(res.insertedId);                     // un ObjectId généré

// Lire
const ines = await clients.findOne({ _id: res.insertedId });

// Modifier
const maj = await clients.updateOne({ _id: res.insertedId }, { $set: { ville: "Rennes" } });
console.log(maj.matchedCount, maj.modifiedCount); // 1 1

// Supprimer
const sup = await clients.deleteOne({ _id: res.insertedId });
console.log(sup.deletedCount);                   // 1

// Agréger
const stats = await db.collection("produits").aggregate([
  { $group: { _id: "$categorie", nb: { $sum: 1 } } },
  { $sort: { _id: 1 } },
]).toArray();
```

Quand un identifiant arrive de l'extérieur (une URL `/clients/6aec4590c1d2e3f4a5b6c7d8`), c'est une **chaîne**. Il faut la vérifier puis la convertir, sinon la recherche ne trouve rien (une chaîne n'est pas égale à un ObjectId) :

```js
function versObjectId(texte) {
  if (typeof texte !== "string" || !ObjectId.isValid(texte)) return null;
  return new ObjectId(texte);
}
```

## Gérer les erreurs

Les erreurs du serveur sont des `MongoServerError` qui portent un **code**. Le plus courant à traiter est **11000**, la violation d'un index unique :

```js
try {
  await clients.insertOne({ prenom: "Copie", email: "amina@exemple.fr" });
} catch (err) {
  if (err.code === 11000) {
    console.log("Cette adresse email est déjà utilisée.");
  } else {
    throw err;          // les autres erreurs remontent
  }
}
```

Ne montrez jamais le message brut d'une erreur de base de données à l'utilisateur final : il peut révéler des noms de collections ou d'index. Journalisez-le côté serveur et affichez un message clair.

## Les transactions avec `withTransaction`

Le pilote fournit `session.withTransaction`, qui démarre la transaction, exécute votre fonction, valide, et **rejoue automatiquement** la transaction en cas d'erreur transitoire. Chaque opération doit recevoir l'option `{ session }`.

```js
import { MongoClient } from "mongodb";

const client = new MongoClient(process.env.MONGODB_URI);
const db = client.db("boutique");

async function passerCommande(clientId, produitId, quantite) {
  const session = client.startSession();
  try {
    await session.withTransaction(async () => {
      const produit = await db.collection("produits").findOneAndUpdate(
        { _id: produitId, stock: { $gte: quantite } },
        { $inc: { stock: -quantite } },
        { session, returnDocument: "after" }
      );
      if (!produit) throw new Error("Stock insuffisant");   // annule la transaction
      await db.collection("commandes").insertOne(
        { client_id: clientId, date: new Date(), statut: "en_attente",
          lignes: [{ produit_id: produitId, quantite, prix_unitaire: produit.prix }] },
        { session }
      );
    });
  } finally {
    await session.endSession();
  }
}
```

Dans les versions récentes du pilote (6 et suivantes), `findOneAndUpdate` renvoie directement le document, ou `null` si rien ne correspond ; les versions plus anciennes renvoyaient un objet `{ value }`. Vérifiez la documentation de la version que vous installez.

> Rappel : les transactions exigent un jeu de réplicas (module 3).

## Et les ODM ?

Des bibliothèques comme **Mongoose** ajoutent au pilote une couche d'**ODM** (*Object Document Mapper*) : schémas déclarés en JavaScript, validation, valeurs par défaut, relations. Elles sont pratiques dans les grosses applications, mais reposent sur les mêmes notions que celles de cette formation. Commencer par le pilote officiel vous aide à comprendre ce que fait l'ODM.

## À retenir

- Le **pilote** Node.js (`npm install mongodb`) reprend les méthodes de mongosh, en version **asynchrone**.
- L'URI de connexion vient d'une **variable d'environnement**, jamais du code source.
- Un seul `MongoClient` par application : il gère un **pool** de connexions.
- Convertissez et validez les identifiants reçus (`ObjectId.isValid`, `new ObjectId`).
- Traitez le code d'erreur **11000** (doublon) ; ne divulguez pas les erreurs brutes.
- `session.withTransaction` + l'option `{ session }` sur chaque opération pour une transaction.

## Exercices

### Exercice 1 — Lister les clients d'une ville

Écrivez une fonction asynchrone `clientsDeLaVille(ville)` qui renvoie le prénom et l'email des clients d'une ville, triés par prénom, en utilisant le module `db.mjs`.

```solution-js
import { db } from "./db.mjs";

export async function clientsDeLaVille(ville) {
  return db.collection("clients")
    .find({ ville }, { projection: { _id: 0, prenom: 1, email: 1 } })
    .sort({ prenom: 1 })
    .toArray();
}
// await clientsDeLaVille("Paris")
// -> [ { prenom: 'Amina', email: 'amina@exemple.fr' }, { prenom: 'Sofia', email: 'sofia@exemple.fr' } ]
```

### Exercice 2 — Trouver les erreurs

Relevez les quatre problèmes de ce code.

```js
import { MongoClient } from "mongodb";

app.get("/produits/:id", async (req, res) => {
  const client = new MongoClient("mongodb://admin:MotDePasse123@db.exemple.fr:27017");
  const produit = client.db("boutique").collection("produits").findOne({ _id: req.params.id });
  res.json(produit);
});
```

```solution-text
1. Un nouveau MongoClient est créé à chaque requête : il faut un client unique, partagé.
2. L'URI contient un identifiant et un mot de passe en clair dans le code : elle doit venir
   d'une variable d'environnement, avec un utilisateur aux droits limités (pas « admin »).
3. findOne n'est pas attendu (await manquant) : produit est une promesse, pas un document.
4. req.params.id est une chaîne : il faut la valider puis la convertir (ObjectId.isValid,
   new ObjectId, ou Number si les _id sont des nombres), sinon aucun document ne correspond.
   Pensez aussi à répondre 404 si le produit n'existe pas.
```
"""

M5_L2 = r"""
## Le premier risque : une base ouverte

Une installation locale de MongoDB démarre, par défaut, **sans contrôle d'accès** : toute personne qui peut joindre le serveur peut tout lire, tout modifier, tout supprimer. C'est acceptable sur un poste de développement qui n'écoute que sur `localhost`, jamais sur un serveur accessible depuis un réseau. Des bases exposées sur Internet sans mot de passe ont régulièrement été vidées puis « rançonnées ».

La sécurité repose sur plusieurs couches complémentaires :

| Couche | Question | Moyen |
|---|---|---|
| Réseau | qui peut joindre le serveur ? | écoute restreinte, pare-feu, liste d'adresses autorisées |
| Authentification | qui êtes-vous ? | utilisateurs et mots de passe (ou certificats) |
| Autorisation | qu'avez-vous le droit de faire ? | rôles, principe du moindre privilège |
| Chiffrement | les données sont-elles lisibles si on les intercepte ? | TLS sur le réseau, chiffrement au repos |
| Application | les requêtes peuvent-elles être détournées ? | validation des entrées, contre l'injection |

## Activer l'authentification

**1. Créer un administrateur.** Tant qu'aucun utilisateur n'existe, MongoDB autorise une connexion locale à en créer un premier (on parle d'exception *localhost*).

```mongodb
use admin
db.createUser({
  user: "admin",
  pwd: passwordPrompt(),          // le mot de passe est demandé, il n'apparaît pas dans l'historique
  roles: [ { role: "userAdminAnyDatabase", db: "admin" }, { role: "readWriteAnyDatabase", db: "admin" } ]
})
```

**2. Activer le contrôle d'accès** dans le fichier de configuration du serveur (`mongod.conf`), puis redémarrer :

```yaml
security:
  authorization: enabled
net:
  port: 27017
  bindIp: 127.0.0.1      # n'écouter que localement ; ajoutez seulement les adresses nécessaires
```

**3. Se connecter** en s'authentifiant :

```bash
mongosh --username admin --authenticationDatabase admin
```

Sur MongoDB Atlas, l'authentification est obligatoire et l'accès réseau passe par une **liste d'adresses IP autorisées** : n'y ajoutez pas « toutes les adresses » par facilité.

## Des utilisateurs aux droits limités

Le **principe du moindre privilège** consiste à donner à chaque utilisateur **uniquement** les droits nécessaires. L'application de la boutique n'a pas besoin de créer des utilisateurs ni de supprimer des bases :

```mongodb
use boutique
db.createUser({
  user: "app_boutique",
  pwd: passwordPrompt(),
  roles: [ { role: "readWrite", db: "boutique" } ]
})

db.createUser({
  user: "analyste",
  pwd: passwordPrompt(),
  roles: [ { role: "read", db: "boutique" } ]
})
```

Principaux **rôles intégrés** :

| Rôle | Droits |
|---|---|
| `read` | lire les collections d'une base |
| `readWrite` | lire et modifier les données d'une base |
| `dbAdmin` | tâches d'administration (index, statistiques), sans lire les données métier par défaut |
| `userAdmin` | gérer les utilisateurs et rôles d'une base |
| `dbOwner` | tous les droits sur une base |
| `readAnyDatabase`, `readWriteAnyDatabase`, `userAdminAnyDatabase` | équivalents sur toutes les bases |
| `root` | tous les droits : à réserver aux interventions exceptionnelles |

On peut aussi définir des **rôles personnalisés** (`db.createRole`), par exemple un rôle qui ne peut lire que la collection `produits`. Les droits se modifient avec `db.grantRolesToUser` et `db.revokeRolesFromUser`.

## Protéger les secrets

- L'URI de connexion contient l'utilisateur et le mot de passe : elle vit dans une **variable d'environnement** ou un gestionnaire de secrets, jamais dans le dépôt Git.
- Si le mot de passe contient des caractères spéciaux (`@`, `:`, `/`…), ils doivent être **encodés** dans l'URI (`encodeURIComponent` en JavaScript).
- Un mot de passe divulgué (commité par erreur, par exemple) doit être **changé immédiatement** : le supprimer du code ne suffit pas, il reste dans l'historique.
- Activez **TLS** dès que le trafic quitte la machine (option `tls=true` dans l'URI côté client, configuration `net.tls` côté serveur ; Atlas l'impose).

## L'injection NoSQL

On croit parfois que MongoDB est à l'abri des injections parce qu'il n'y a pas de SQL. C'est faux : si l'application place dans un filtre une valeur reçue de l'utilisateur **sans vérifier son type**, l'attaquant peut y glisser un **opérateur**.

Prenons une API qui vérifie un code d'accès envoyé en JSON : `{ "email": "...", "code": "..." }`. Le code naïf construit le filtre directement à partir du corps de la requête. Si l'attaquant envoie `{ "code": { "$ne": "" } }`, le filtre devient « code **différent** de la chaîne vide », ce qui est vrai pour n'importe quel code.

Simulation en JavaScript pur (un mini-évaluateur de filtre qui connaît l'égalité et `$ne`, comme le ferait le serveur) :

```js
function correspond(doc, filtre) {
  return Object.entries(filtre).every(([champ, cond]) => {
    if (cond !== null && typeof cond === "object" && "$ne" in cond) return doc[champ] !== cond.$ne;
    return doc[champ] === cond;
  });
}

const acces = [{ email: "amina@exemple.fr", code: "K7P2-Q9" }]; // simplifié : un vrai code serait haché

function verifierNaif(corps) {
  const filtre = { email: corps.email, code: corps.code };       // DANGER : valeurs non vérifiées
  return acces.some((a) => correspond(a, filtre)) ? "accès accordé" : "accès refusé";
}

console.log(verifierNaif({ email: "amina@exemple.fr", code: "mauvais" }));
console.log(verifierNaif(JSON.parse('{"email":"amina@exemple.fr","code":{"$ne":""}}')));
```

```text
accès refusé
accès accordé
```

La parade principale est simple : **vérifier le type** de chaque valeur reçue avant de l'utiliser dans un filtre.

```js
function verifierSur(corps) {
  if (typeof corps.email !== "string" || typeof corps.code !== "string") {
    return "requête invalide";
  }
  const ok = corps.email === "amina@exemple.fr" && corps.code === "K7P2-Q9"; // simule findOne
  return ok ? "accès accordé" : "accès refusé";
}

console.log(verifierSur(JSON.parse('{"email":"amina@exemple.fr","code":{"$ne":""}}')));
console.log(verifierSur({ email: "amina@exemple.fr", code: "K7P2-Q9" }));
```

```text
requête invalide
accès accordé
```

Le même danger existe avec les paramètres d'URL : certains analyseurs (par exemple le mode « extended » de l'analyseur de requêtes d'Express) transforment `?prix[$gt]=0` en objet `{ prix: { $gt: "0" } }`.

Les bonnes pratiques contre l'injection :

- **Valider chaque entrée** (type, longueur, format), idéalement avec une bibliothèque de schémas, et rejeter le reste.
- **Ne jamais passer un objet reçu tel quel** comme filtre ou comme document de mise à jour : construisez-les vous-même, champ par champ.
- Envelopper une valeur dans `$eq` (`{ email: { $eq: valeur } }`) empêche qu'elle soit interprétée comme un opérateur.
- **Échapper** les saisies utilisées dans une expression régulière (`$regex`), pour éviter des motifs détournés ou très coûteux.
- N'utiliser **jamais** de saisie utilisateur dans `$where` ou `$function`, qui exécutent du JavaScript sur le serveur ; on peut désactiver ce JavaScript côté serveur (`security.javascriptEnabled: false`).

Échapper une saisie avant de l'utiliser dans une recherche par expression régulière :

```js
const echapper = (texte) => texte.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const saisie = "Écran (27\")";
console.log(echapper(saisie));
console.log(new RegExp(echapper(saisie), "i").test("ÉCRAN (27\") incurvé"));
```

```text
Écran \(27"\)
true
```

## D'autres bonnes pratiques

- **Sauvegardes** régulières et **testées** (outils `mongodump` / `mongorestore`, ou sauvegardes gérées d'Atlas) : une sauvegarde jamais restaurée n'est pas une sauvegarde.
- **Mises à jour** de MongoDB et des pilotes, pour bénéficier des correctifs de sécurité.
- **Journalisation** et surveillance des connexions inhabituelles.
- **Chiffrement au repos** et chiffrement de champs côté client (pour les données très sensibles) : les options disponibles dépendent de l'édition et de l'offre utilisées.
- **Minimiser les données** : ne stockez pas ce dont vous n'avez pas besoin, et jamais de mot de passe en clair (utilisez un hachage adapté comme bcrypt ou Argon2).

## À retenir

- Par défaut, une installation locale n'a **pas de contrôle d'accès** : activez `security.authorization` et limitez `bindIp`.
- Créez un utilisateur par usage avec le **moindre privilège** (`read`, `readWrite`…), jamais `root` pour une application.
- L'URI de connexion est un **secret** : variable d'environnement, jamais dans Git, TLS hors de la machine.
- L'**injection NoSQL** consiste à glisser un opérateur (`$ne`, `$gt`…) dans un filtre : vérifiez le type de chaque entrée.
- Échappez les saisies utilisées dans `$regex` ; bannissez `$where` avec des données utilisateur.

## Exercices

### Exercice 1 — Un utilisateur pour les rapports

Créez un utilisateur `rapports` qui peut lire la base `boutique` et seulement elle.

```solution-mongodb
use boutique
db.createUser({
  user: "rapports",
  pwd: passwordPrompt(),
  roles: [ { role: "read", db: "boutique" } ]
})
```

### Exercice 2 — Sécuriser une recherche

Une route reçoit `req.query.categorie` et exécute `produits.find({ categorie: req.query.categorie })`. Écrivez une fonction `filtreCategorie(valeur)` qui renvoie un filtre sûr, ou `null` si la valeur n'est pas une chaîne de 1 à 40 caractères. Testez-la avec une chaîne normale et avec l'objet `{ $ne: null }`.

```solution-js
function filtreCategorie(valeur) {
  if (typeof valeur !== "string" || valeur.length < 1 || valeur.length > 40) return null;
  return { categorie: { $eq: valeur } };
}
console.log(JSON.stringify(filtreCategorie("Audio")));
console.log(filtreCategorie({ $ne: null }));
// {"categorie":{"$eq":"Audio"}}
// null
```

### Exercice 3 — Audit

Relevez les problèmes de sécurité de cette configuration : MongoDB 27017 ouvert sur `0.0.0.0` sans `authorization`, l'application se connecte avec l'utilisateur `root`, l'URI est écrite dans `config.js` versionné.

```solution-text
1. Le serveur écoute sur toutes les interfaces sans contrôle d'accès : n'importe qui peut lire
   et effacer la base. Activer security.authorization, restreindre bindIp et filtrer le port
   par pare-feu.
2. L'application utilise root : créer un utilisateur readWrite limité à la base de l'application.
3. L'URI (avec son mot de passe) est dans le dépôt : la déplacer dans une variable d'environnement,
   et changer le mot de passe, car il reste lisible dans l'historique Git.
```
"""

M5_L3 = r"""
## L'objectif

Vous allez construire la base d'un **catalogue de produits** pour une boutique en ligne, en mobilisant toute la formation : modélisation, validation, index, requêtes, mises à jour atomiques, agrégations, transactions et accès sécurisé depuis Node.js.

Cahier des charges :

1. Chaque produit a une référence unique (`sku`, par exemple `CLA-001`), un nom, une description, une catégorie, un prix, un stock et des étiquettes.
2. Les caractéristiques **varient** selon le produit (couleur, autonomie, dimensions…).
3. Les clients laissent des **avis** (note de 1 à 5, commentaire) ; un produit populaire peut en recevoir des milliers. La page produit affiche la note moyenne et le nombre d'avis.
4. Le site propose : liste par catégorie triée par prix et paginée, recherche par mots, filtre par étiquette.
5. Un tableau de bord donne, par catégorie, le nombre de produits, le stock et la valeur du stock.

## Étape 1 — Le modèle

| Information | Choix | Justification |
|---|---|---|
| caractéristiques variables | sous-document `attributs` imbriqué | propres au produit, lues avec lui, schéma flexible |
| étiquettes | tableau imbriqué `tags` | peu nombreuses, filtrées avec un index multiclé |
| avis | collection `avis` séparée, avec `sku` | relation un-à-beaucoup **non bornée** |
| note moyenne | résumé `avis_resume: { nb, somme }` dans le produit | motif du calcul anticipé : pas de recalcul à l'affichage |
| prix | entier en **centimes** (`prix_centimes`) | calculs exacts |

Les documents complets sont insérés à l'étape 4.

## Étape 2 — La collection et sa validation

```mongodb
use catalogue
db.produits.drop()
db.avis.drop()

db.createCollection("produits", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["sku", "nom", "categorie", "prix_centimes", "stock", "tags", "avis_resume"],
    properties: {
      sku:           { bsonType: "string", pattern: "^[A-Z]{3}-[0-9]{3}$" },
      nom:           { bsonType: "string", minLength: 2, maxLength: 120 },
      description:   { bsonType: "string", maxLength: 2000 },
      categorie:     { enum: ["Informatique", "Audio", "Maison"] },
      prix_centimes: { bsonType: ["int", "long"], minimum: 0 },
      stock:         { bsonType: ["int", "long"], minimum: 0 },
      tags:          { bsonType: "array", items: { bsonType: "string" }, uniqueItems: true, maxItems: 20 },
      attributs:     { bsonType: "object" },
      avis_resume:   { bsonType: "object", required: ["nb", "somme"],
                       properties: { nb: { bsonType: ["int", "long"], minimum: 0 },
                                     somme: { bsonType: ["int", "long"], minimum: 0 } } }
    }
  } }
})

```

La collection `avis` reçoit un validateur du même type : `sku`, `client`, `note` (entier de 1 à 5) et `date` obligatoires, `commentaire` limité à 1 000 caractères.

## Étape 3 — Les index

Chaque index correspond à un besoin du cahier des charges :

```mongodb
db.produits.createIndex({ sku: 1 }, { unique: true })                 // référence unique
db.produits.createIndex({ categorie: 1, prix_centimes: 1 })           // liste par catégorie triée par prix (ESR)
db.produits.createIndex({ tags: 1 })                                  // filtre par étiquette (multiclé)
db.produits.createIndex(
  { nom: "text", description: "text" },
  { default_language: "french", weights: { nom: 3, description: 1 } } // un mot du nom compte 3 fois plus
)
db.avis.createIndex({ sku: 1, date: -1 })                              // avis d'un produit, du plus récent au plus ancien
db.avis.createIndex({ sku: 1, client: 1 }, { unique: true })           // un seul avis par client et par produit
```

## Étape 4 — Les données

```mongodb
db.produits.insertMany([
  { sku: "CLA-001", nom: "Clavier mécanique TKL", description: "Clavier compact sans pavé numérique, touches mécaniques.",
    categorie: "Informatique", prix_centimes: 8900, stock: 12, tags: ["clavier", "usb"],
    attributs: { disposition: "AZERTY", couleur: "noir" }, avis_resume: { nb: 0, somme: 0 } },
  { sku: "SOU-002", nom: "Souris ergonomique", description: "Souris verticale sans fil qui soulage le poignet.",
    categorie: "Informatique", prix_centimes: 3490, stock: 30, tags: ["souris", "sans-fil"],
    attributs: { couleur: "gris", dpi: 2400 }, avis_resume: { nb: 0, somme: 0 } },
  { sku: "CAS-003", nom: "Casque à réduction de bruit", description: "Casque sans fil avec réduction de bruit active et longue autonomie.",
    categorie: "Audio", prix_centimes: 15900, stock: 4, tags: ["casque", "bluetooth", "sans-fil"],
    attributs: { autonomie_h: 30, couleur: "noir" }, avis_resume: { nb: 0, somme: 0 } },
  { sku: "ENC-004", nom: "Enceinte étanche", description: "Petite enceinte Bluetooth résistante à l'eau.",
    categorie: "Audio", prix_centimes: 6990, stock: 0, tags: ["enceinte", "bluetooth"],
    attributs: { etancheite: "IPX7" }, avis_resume: { nb: 0, somme: 0 } },
  { sku: "LAM-005", nom: "Lampe LED orientable", description: "Lampe de bureau à bras articulé et lumière réglable.",
    categorie: "Maison", prix_centimes: 2990, stock: 22, tags: ["lampe", "led"],
    attributs: { couleur: "blanc" }, avis_resume: { nb: 0, somme: 0 } },
  { sku: "BUR-006", nom: "Bureau assis-debout", description: "Bureau à hauteur réglable électriquement.",
    categorie: "Maison", prix_centimes: 34900, stock: 2, tags: ["bureau", "ergonomie"],
    attributs: { largeur_cm: 140 }, avis_resume: { nb: 0, somme: 0 } }
])
```

Ici, on laisse MongoDB générer les `_id` (ObjectId) : la référence métier est `sku`, protégée par son index unique.

## Étape 5 — Les requêtes du site

**Liste par catégorie**, produits disponibles, du moins cher au plus cher :

```mongodb
db.produits.find(
  { categorie: "Informatique", stock: { $gt: 0 } },
  { _id: 0, sku: 1, nom: 1, prix_centimes: 1 }
).sort({ prix_centimes: 1 })
```

```text
[
  { sku: 'SOU-002', nom: 'Souris ergonomique', prix_centimes: 3490 },
  { sku: 'CLA-001', nom: 'Clavier mécanique TKL', prix_centimes: 8900 }
]
```

**Pagination** de tout le catalogue, 3 produits par page, page 2 (le `sku` départage les prix égaux) :

```mongodb
db.produits.find({}, { _id: 0, nom: 1, prix_centimes: 1 })
  .sort({ prix_centimes: 1, sku: 1 }).skip(3).limit(3)
```

```text
[
  { nom: 'Clavier mécanique TKL', prix_centimes: 8900 },
  { nom: 'Casque à réduction de bruit', prix_centimes: 15900 },
  { nom: 'Bureau assis-debout', prix_centimes: 34900 }
]
```

**Filtre par étiquette et caractéristique** : produits Bluetooth disponibles, puis produits noirs.

```mongodb
db.produits.find({ tags: "bluetooth", stock: { $gt: 0 } }, { _id: 0, nom: 1 })
db.produits.find({ "attributs.couleur": "noir" }, { _id: 0, nom: 1 })
```

```text
[ { nom: 'Casque à réduction de bruit' } ]
[ { nom: 'Clavier mécanique TKL' }, { nom: 'Casque à réduction de bruit' } ]
```

**Recherche par mots**, triée par pertinence :

```mongodb
db.produits.find(
  { $text: { $search: "casque bruit" } },
  { _id: 0, nom: 1, score: { $meta: "textScore" } }
).sort({ score: { $meta: "textScore" } })
```

Seul le casque contient ces mots : il est renvoyé avec un champ `score` dont la valeur exacte dépend du calcul de pertinence de MongoDB (nombre d'occurrences, poids des champs).

## Étape 6 — Ventes et avis

**Vendre** sans jamais rendre le stock négatif (opération atomique sur un document) :

```mongodb
db.produits.updateOne({ sku: "CAS-003", stock: { $gte: 1 } }, { $inc: { stock: -1 } })
// matchedCount: 1 -> vendu (stock 4 -> 3) ; matchedCount: 0 -> stock insuffisant
```

**Ajouter un avis** touche deux collections : l'avis lui-même et le résumé du produit. Pour qu'ils restent cohérents, on les écrit dans une **transaction** (sur un jeu de réplicas) :

```mongodb
const session = db.getMongo().startSession()
const cat = session.getDatabase("catalogue")
session.startTransaction()
try {
  cat.avis.insertOne({ sku: "CAS-003", client: "C1", note: 5, commentaire: "Silence total dans le train.", date: new Date() })
  cat.produits.updateOne({ sku: "CAS-003" }, { $inc: { "avis_resume.nb": 1, "avis_resume.somme": 5 } })
  session.commitTransaction()
} catch (e) {
  session.abortTransaction()
  throw e
} finally {
  session.endSession()
}
```

Si le même client tente un second avis, l'index unique `{ sku, client }` fait échouer l'insertion (erreur 11000), la transaction est annulée et le résumé n'est pas incrémenté.

Après un second avis (client C2, note 4), la page produit lit la moyenne sans parcourir les avis :

```mongodb
db.produits.aggregate([
  { $match: { sku: "CAS-003" } },
  { $project: { _id: 0, nom: 1, nbAvis: "$avis_resume.nb",
      noteMoyenne: { $cond: [ { $eq: ["$avis_resume.nb", 0] }, null,
                              { $round: [{ $divide: ["$avis_resume.somme", "$avis_resume.nb"] }, 1] } ] } } }
])
```

```text
[ { nom: 'Casque à réduction de bruit', nbAvis: 2, noteMoyenne: 4.5 } ]
```

Le `$cond` évite une division par zéro pour un produit sans avis.

## Étape 7 — Le tableau de bord

```mongodb
db.produits.aggregate([
  { $group: {
      _id: "$categorie",
      nb: { $sum: 1 },
      stock: { $sum: "$stock" },
      prixMoyenCentimes: { $avg: "$prix_centimes" },
      valeurCentimes: { $sum: { $multiply: ["$prix_centimes", "$stock"] } }
  } },
  { $project: {
      nb: 1, stock: 1,
      prixMoyenEuros: { $round: [{ $divide: ["$prixMoyenCentimes", 100] }, 2] },
      valeurStockEuros: { $divide: ["$valeurCentimes", 100] }
  } },
  { $sort: { _id: 1 } }
])
```

Résultat, calculé sur les données de l'étape 4 (avant la vente de l'étape 6) :

```text
[
  { _id: 'Audio', nb: 2, stock: 4, prixMoyenEuros: 114.45, valeurStockEuros: 636 },
  { _id: 'Informatique', nb: 2, stock: 42, prixMoyenEuros: 61.95, valeurStockEuros: 2115 },
  { _id: 'Maison', nb: 2, stock: 24, prixMoyenEuros: 189.45, valeurStockEuros: 1355.8 }
]
```

Les calculs se font en centimes entiers ; la conversion en euros n'intervient qu'à l'affichage.

## Étape 8 — Le module Node.js

Le site appelle la base à travers un petit module. La partie la plus délicate est de transformer des **paramètres d'URL non fiables** en filtre MongoDB **sûr**. Cette fonction est du JavaScript pur : on peut la tester sans base de données.

```js
const CATEGORIES = ["Informatique", "Audio", "Maison"];
const PAR_PAGE = 3;

function construireRecherche(params) {
  const filtre = { stock: { $gt: 0 } };
  if (typeof params.categorie === "string" && CATEGORIES.includes(params.categorie)) {
    filtre.categorie = params.categorie;
  }
  if (typeof params.tag === "string" && /^[a-z0-9-]{1,30}$/.test(params.tag)) {
    filtre.tags = params.tag;
  }
  const prixMax = Number(params.prixMax);
  if (Number.isInteger(prixMax) && prixMax > 0) {
    filtre.prix_centimes = { $lte: prixMax * 100 };
  }
  const page = Math.max(1, Math.min(100, Number.parseInt(params.page, 10) || 1));
  return { filtre, options: { sort: { prix_centimes: 1, sku: 1 }, skip: (page - 1) * PAR_PAGE, limit: PAR_PAGE } };
}

console.log(JSON.stringify(construireRecherche({ categorie: "Audio", prixMax: "100", page: "2" })));
console.log(JSON.stringify(construireRecherche({ categorie: { $ne: "" }, tag: { $gt: "" }, page: "-5" })));
```

```text
{"filtre":{"stock":{"$gt":0},"categorie":"Audio","prix_centimes":{"$lte":10000}},"options":{"sort":{"prix_centimes":1,"sku":1},"skip":3,"limit":3}}
{"filtre":{"stock":{"$gt":0}},"options":{"sort":{"prix_centimes":1,"sku":1},"skip":0,"limit":3}}
```

La seconde ligne montre que les tentatives d'injection (`{ $ne: "" }`, `{ $gt: "" }`) et la page négative sont simplement ignorées : le filtre ne contient que des valeurs construites par le code.

Le module d'accès aux données (il demande le paquet `mongodb` et un serveur, et réutilise `construireRecherche`) :

```js
// catalogue.mjs
import { MongoClient } from "mongodb";

const client = new MongoClient(process.env.MONGODB_URI);   // utilisateur readWrite sur « catalogue »
const db = client.db("catalogue");
const produits = db.collection("produits");

export async function rechercher(params) {
  const { filtre, options } = construireRecherche(params);
  return produits.find(filtre, { ...options, projection: { _id: 0, sku: 1, nom: 1, prix_centimes: 1 } }).toArray();
}

export async function vendre(sku, quantite) {
  if (typeof sku !== "string" || !Number.isInteger(quantite) || quantite < 1) throw new Error("Paramètres invalides");
  const r = await produits.updateOne({ sku, stock: { $gte: quantite } }, { $inc: { stock: -quantite } });
  return r.matchedCount === 1;                                 // false : stock insuffisant ou sku inconnu
}

// ajouterAvis(sku, client, note) : même transaction que l'étape 6, avec session.withTransaction (leçon 1)
```

## Pour aller plus loin

- Suppression logique (champ `actif`) pour les produits déjà commandés.
- Les 3 derniers avis imbriqués dans le produit (motif du sous-ensemble), avec `$push` et `$slice`.
- Tableau de bord recalculé chaque nuit avec `$merge` ; aucune requête du site en `COLLSCAN` (`explain`).

## À retenir

- Le modèle découle des usages : attributs et étiquettes **imbriqués**, avis **référencés**, résumé des notes **anticipé**.
- La **validation de schéma** et les **index uniques** protègent la cohérence côté serveur.
- Chaque index répond à une requête précise ; la règle **ESR** guide les index composés.
- Les ventes utilisent une **mise à jour conditionnelle atomique** ; l'ajout d'un avis, une **transaction**.
- Montants en **centimes**, conversion à l'affichage ; filtres construits par le code à partir d'entrées **validées**.

## Exercices

### Exercice 1 — Avis récents

Écrivez la requête qui affiche les 5 avis les plus récents du produit `CAS-003` (client, note, commentaire). Quel index l'accélère ?

```solution-mongodb
db.avis.find({ sku: "CAS-003" }, { _id: 0, client: 1, note: 1, commentaire: 1 })
  .sort({ date: -1 }).limit(5)
// Servie par l'index { sku: 1, date: -1 } : égalité sur sku, puis tri sur date.
```
"""

# ---------------------------------------------------------------------------
# Quiz des modules 3 à 5
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Un produit peut recevoir des milliers d'avis. Comment les modéliser ?", None,
     ["Un tableau d'avis imbriqué dans le produit", "Une collection avis dont chaque document porte l'identifiant du produit",
      "Un tableau des identifiants d'avis dans le produit", "Un champ texte contenant tous les avis"], [1],
     "La relation est un-à-beaucoup et non bornée : la référence se place du côté « beaucoup ». Un tableau dans le produit, d'avis ou d'identifiants, grandirait sans limite vers la taille maximale de 16 Mo."),
    ("multiple", "Quels sont des avantages de l'imbrication ?", None,
     ["Une seule lecture renvoie toutes les informations", "La mise à jour du document est atomique",
      "Aucune limite de taille", "Les données partagées ne sont jamais dupliquées"], [0, 1],
     "Imbriquer permet de tout lire en une fois et de modifier l'ensemble atomiquement. En revanche, un document reste limité à 16 Mo et une information partagée imbriquée à plusieurs endroits est dupliquée."),
    ("true_false", "Copier le prix unitaire dans chaque ligne de commande est une erreur de modélisation, car le prix existe déjà dans le produit.", None,
     ["Vrai", "Faux"], [1],
     "C'est une duplication volontaire : elle fige le prix payé le jour de l'achat. Si le prix du produit change, l'historique des commandes reste exact."),
    ("single", "Que renvoie db.produits.createIndex({ categorie: 1, prix: -1 }) ?", None,
     ["{ ok: 1 }", "categorie_1_prix_-1", "true", "Le nombre de documents indexés"], [1],
     "createIndex renvoie le nom de l'index, formé des champs et de leur sens : categorie_1_prix_-1."),
    ("single", "L'index { categorie: 1, prix: 1 } existe. Quelle requête ne peut pas s'en servir efficacement ?", None,
     ["find({ categorie: \"Audio\" })", "find({ categorie: \"Audio\", prix: { $lt: 100 } })",
      "find({ prix: { $lt: 100 } })", "find({ categorie: \"Audio\" }).sort({ prix: 1 })"], [2],
     "Un index composé sert ses préfixes : categorie, puis categorie + prix. prix seul n'est pas un préfixe, la requête ne peut pas exploiter efficacement l'ordre de l'index."),
    ("single", "Dans la sortie de explain(\"executionStats\"), quel signe indique une requête mal indexée ?", None,
     ["Une étape IXSCAN", "nReturned égal à totalDocsExamined",
      "Une étape COLLSCAN avec totalDocsExamined bien supérieur à nReturned", "executionTimeMillis égal à 0"], [2],
     "COLLSCAN signifie que toute la collection a été parcourue ; beaucoup plus de documents examinés que renvoyés montre qu'un index adapté manque."),
    ("multiple", "Quelles affirmations sur les index sont exactes ?", None,
     ["Un index TTL supprime des documents après un délai", "Un index sur un tableau est automatiquement multiclé",
      "Chaque index accélère aussi les insertions", "Le champ _id est toujours indexé"], [0, 1, 3],
     "TTL, multiclé et index sur _id sont des comportements standard. À l'inverse, chaque index doit être mis à jour à chaque écriture : il ralentit les insertions."),
    ("single", "Avec validationAction: \"warn\", que se passe-t-il pour un document invalide ?", None,
     ["Il est refusé", "Il est accepté et l'anomalie est inscrite dans le journal du serveur",
      "Il est corrigé automatiquement", "Il est déplacé dans une autre collection"], [1],
     "warn accepte l'écriture mais journalise l'anomalie, ce qui permet d'introduire des règles progressivement. error, la valeur par défaut, refuse l'écriture."),
    ("true_false", "Les transactions multi-documents fonctionnent sur un serveur MongoDB isolé (standalone).", None,
     ["Vrai", "Faux"], [1],
     "Elles nécessitent un jeu de réplicas ou un cluster partitionné. En local, on peut démarrer un jeu de réplicas à un seul membre."),
    ("single", "Faut-il une transaction pour ajouter une ligne à une commande ET mettre à jour le total stocké dans cette même commande ?", None,
     ["Oui, toujours", "Non : une seule mise à jour du document est atomique",
      "Oui, sauf si la collection est indexée", "Non, mais il faut deux updateOne"], [1],
     "Les deux modifications portent sur un seul document : un updateOne combinant $push et $inc s'applique en entier ou pas du tout."),
]

QUIZ_M4 = [
    ("single", "Que représente \"$categorie\" dans { $group: { _id: \"$categorie\" } } ?", None,
     ["La chaîne de caractères « categorie »", "La valeur du champ categorie de chaque document",
      "Une variable déclarée par $map", "Le nom de la collection"], [1],
     "Le $ initial dans une chaîne désigne la valeur d'un champ. Sans $, « categorie » serait une constante identique pour tous les documents, qui formeraient alors un seul groupe."),
    ("single", "Que renvoie ce pipeline sur la boutique ?", "db.produits.aggregate([\n  { $match: { stock: 0 } },\n  { $count: \"enRupture\" }\n])",
     ["[ { enRupture: 2 } ]", "[ { enRupture: 0 } ]", "2", "[ { _id: null, enRupture: 2 } ]"], [0],
     "Le casque et la webcam ont un stock nul ; $count remplace ces documents par un document unique contenant leur nombre sous le nom choisi."),
    ("single", "Quel est l'équivalent de HAVING en SQL dans un pipeline ?", None,
     ["$match placé avant $group", "$match placé après $group", "$project", "$having"], [1],
     "Après $group, les documents sont des groupes : un $match à cet endroit filtre donc les groupes, comme HAVING. Avant $group, il joue le rôle de WHERE. $having n'existe pas."),
    ("multiple", "Quels sont des accumulateurs utilisables dans $group ?", None,
     ["$sum", "$push", "$addToSet", "$unwind"], [0, 1, 2],
     "$sum, $push et $addToSet calculent une valeur par groupe. $unwind est une étape de pipeline, pas un accumulateur."),
    ("single", "Combien de documents produit $unwind: \"$tags\" pour le clavier (tags: [\"clavier\", \"usb\", \"gaming\"]) ?", None,
     ["1", "2", "3", "0"], [2],
     "$unwind crée une copie du document par élément du tableau : 3 documents, chacun avec une seule étiquette dans tags."),
    ("true_false", "Après $lookup, le champ indiqué dans as contient toujours un tableau, même s'il n'y a qu'une seule correspondance.", None,
     ["Vrai", "Faux"], [0],
     "$lookup produit systématiquement un tableau (vide s'il n'y a aucune correspondance). On le déroule souvent avec $unwind ou on prend son premier élément avec $first."),
    ("single", "Un client n'a passé aucune commande. Apparaît-il dans db.clients.aggregate([{ $lookup: { from: \"commandes\", ... as: \"cmd\" } }]) ?", None,
     ["Non, il est éliminé", "Oui, avec cmd égal à un tableau vide", "Oui, avec cmd égal à null", "Le pipeline échoue"], [1],
     "$lookup se comporte comme une jointure externe gauche : chaque document d'entrée est conservé, avec un tableau vide quand rien ne correspond."),
    ("single", "Après { $unwind: \"$lignes\" } sur les commandes, pourquoi { $sum: 1 } ne compte-t-il plus les commandes ?", None,
     ["Parce que $sum ne fonctionne pas après $unwind", "Parce qu'il y a désormais un document par ligne de commande",
      "Parce que les _id ont été supprimés", "Parce que $unwind trie les documents"], [1],
     "Une commande à deux lignes devient deux documents. Pour compter les commandes d'origine, on collecte leurs _id avec $addToSet puis on mesure le tableau avec $size."),
    ("multiple", "Quelles pratiques améliorent les performances d'un pipeline ?", None,
     ["Placer $match en tête", "Faire le $lookup avant de filtrer, pour tout avoir sous la main",
      "Enchaîner $sort et $limit", "Retirer tôt les champs inutiles"], [0, 2, 3],
     "Un $match en tête réduit les documents et peut utiliser un index ; $sort suivi de $limit ne garde que les meilleurs ; moins de champs, moins de données transportées. Un $lookup précoce multiplie au contraire les jointures."),
    ("single", "Quelle différence entre $out et $merge ?", None,
     ["$out remplace entièrement la collection cible, $merge fusionne document par document",
      "$out ajoute toujours, $merge remplace toujours", "$out est réservé à mongosh",
      "Aucune, ce sont des alias"], [0],
     "$out écrase la collection cible par le résultat ; $merge fusionne, avec un comportement réglable (whenMatched, whenNotMatched). Tous deux doivent être la dernière étape."),
]

QUIZ_M5 = [
    ("single", "Où placer l'URI de connexion d'une application Node.js ?", None,
     ["En dur dans le code, c'est plus simple", "Dans un commentaire du fichier principal",
      "Dans une variable d'environnement, hors du dépôt Git", "Dans le fichier README"], [2],
     "L'URI peut contenir un identifiant et un mot de passe : c'est un secret. Elle vient d'une variable d'environnement (fichier .env ignoré par Git, ou gestionnaire de secrets)."),
    ("single", "Pourquoi créer un seul MongoClient pour toute l'application ?", None,
     ["Parce que MongoDB n'accepte qu'une connexion", "Parce qu'il gère un pool de connexions réutilisées",
      "Pour économiser de l'espace disque", "Parce que le pilote l'impose par une erreur"], [1],
     "Le client maintient un pool de connexions ouvertes et réutilisées. En créer un par requête est lent et peut épuiser les connexions du serveur."),
    ("single", "Que faut-il faire d'un identifiant reçu dans l'URL avant de chercher un document dont le _id est un ObjectId ?", None,
     ["Rien, MongoDB convertit automatiquement", "Le valider puis le convertir avec new ObjectId",
      "Le mettre en majuscules", "L'entourer de $regex"], [1],
     "L'identifiant arrive sous forme de chaîne ; une chaîne n'est pas égale à un ObjectId. On vérifie avec ObjectId.isValid puis on convertit."),
    ("single", "Quel code d'erreur signale la violation d'un index unique ?", None,
     ["11000", "404", "500", "13"], [0],
     "Le code 11000 (message E11000 duplicate key error) indique qu'une écriture créerait un doublon sur un index unique, par exemple un email déjà utilisé."),
    ("multiple", "Quelles mesures protègent un serveur MongoDB ?", None,
     ["Activer security.authorization", "Limiter bindIp aux adresses nécessaires",
      "Connecter l'application avec l'utilisateur root", "Activer TLS pour le trafic réseau"], [0, 1, 3],
     "Contrôle d'accès, écoute réseau restreinte et chiffrement TLS sont des protections de base. Utiliser root pour une application contredit le principe du moindre privilège."),
    ("single", "Quel rôle donner à l'utilisateur d'une application qui lit et modifie les données de la base boutique ?", None,
     ["root", "readWrite sur boutique", "dbOwner sur toutes les bases", "userAdminAnyDatabase"], [1],
     "readWrite limité à la base de l'application suffit : c'est le principe du moindre privilège. Les autres rôles donnent des droits inutiles et dangereux en cas de fuite."),
    ("single", "Un attaquant envoie { \"code\": { \"$ne\": \"\" } } à une API qui exécute findOne({ email, code: corps.code }). Que se passe-t-il ?", None,
     ["Rien, MongoDB rejette les objets", "Le filtre devient « code différent de la chaîne vide » et peut accepter n'importe quel code",
      "La base est supprimée", "Le code est haché automatiquement"], [1],
     "C'est une injection NoSQL : la valeur non vérifiée est interprétée comme un opérateur. Il faut vérifier que corps.code est bien une chaîne avant de l'utiliser."),
    ("multiple", "Quelles pratiques protègent contre l'injection NoSQL ?", None,
     ["Vérifier le type de chaque valeur reçue", "Passer le corps de la requête tel quel comme filtre",
      "Échapper les saisies utilisées dans $regex", "Envelopper une valeur dans $eq"], [0, 2, 3],
     "Valider les types, échapper les expressions régulières et utiliser $eq empêchent qu'une saisie soit interprétée comme opérateur ou motif. Passer un objet reçu tel quel est précisément la faille."),
    ("true_false", "Dans le mini-projet, stocker nb et somme des notes dans le produit permet d'afficher la moyenne sans parcourir la collection avis.", None,
     ["Vrai", "Faux"], [0],
     "C'est le motif du calcul anticipé : chaque nouvel avis incrémente nb et somme, et la moyenne vaut somme / nb à l'affichage, sans agrégation sur les avis."),
    ("single", "Pourquoi le mini-projet stocke-t-il les prix en centimes entiers ?", None,
     ["Pour économiser de la place", "Parce que MongoDB n'accepte pas les décimaux",
      "Pour faciliter la recherche textuelle", "Pour que les calculs de montants soient exacts"], [3],
     "Les flottants ne représentent pas exactement la plupart des décimaux. En centimes entiers, sommes et multiplications sont exactes ; on convertit en euros seulement à l'affichage. MongoDB propose aussi Decimal128."),
]
