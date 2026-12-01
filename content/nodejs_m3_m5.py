"""Modules 3 à 5 de « Node.js » (importé par content/nodejs.py).

Les blocs ```js contenant un serveur (node:http ou Express) ne sont suivis d'aucun bloc ```text :
les serveurs node:http ont été vérifiés à part (démarrage, requêtes, arrêt) ; le code Express a été relu.
"""

# ---------------------------------------------------------------------------
# Module 3 — Serveur HTTP natif et API REST
# ---------------------------------------------------------------------------
M3_L1 = r"""
## HTTP en quelques mots

**HTTP** (*HyperText Transfer Protocol*) est le protocole d'échange du web. Le principe est toujours le même : un **client** (navigateur, application mobile, autre programme) envoie une **requête**, le **serveur** renvoie une **réponse**.

Une requête contient :

- une **méthode** (*verbe*) : `GET` (lire), `POST` (créer), `PUT` / `PATCH` (modifier), `DELETE` (supprimer) ;
- une **URL** : le chemin de la ressource, éventuellement suivi de paramètres (`/api/taches?faite=true`) ;
- des **en-têtes** (*headers*) : des informations sur la requête (`Content-Type`, `Authorization`…) ;
- un **corps** (*body*), facultatif : les données envoyées, souvent en JSON.

Voici une requête telle qu'elle circule réellement, en texte :

```text
POST /api/taches HTTP/1.1
Host: localhost:3000
Content-Type: application/json
Content-Length: 26

{"titre":"Lire la leçon"}
```

La réponse comporte un **code de statut**, des en-têtes et un corps (ici, seuls les principaux en-têtes sont montrés) :

```text
HTTP/1.1 201 Created
Content-Type: application/json; charset=utf-8
Content-Length: 47

{"id":1,"titre":"Lire la leçon","faite":false}
```

## Les codes de statut

Le code de statut résume le résultat en trois chiffres ; le premier chiffre donne la famille.

| Famille | Sens | Codes courants |
|---|---|---|
| 2xx | succès | `200 OK`, `201 Created`, `204 No Content` |
| 3xx | redirection | `301 Moved Permanently`, `304 Not Modified` |
| 4xx | erreur **du client** | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed` |
| 5xx | erreur **du serveur** | `500 Internal Server Error`, `503 Service Unavailable` |

Node.js connaît le libellé officiel de chaque code :

```js
import { STATUS_CODES } from "node:http";

for (const code of [200, 201, 204, 400, 401, 403, 404, 500]) {
  console.log(code, STATUS_CODES[code]);
}
```

```text
200 OK
201 Created
204 No Content
400 Bad Request
401 Unauthorized
403 Forbidden
404 Not Found
500 Internal Server Error
```

> Choisir le bon code n'est pas un détail : les clients (navigateurs, applications, outils de supervision) s'y fient pour savoir si une requête a réussi, s'il faut la corriger ou réessayer plus tard.

## Votre premier serveur

Le module `node:http` permet de créer un serveur sans aucune dépendance. `createServer` reçoit une fonction appelée **à chaque requête**, avec deux objets :

- `req` (*request*) : la requête reçue — `req.method`, `req.url`, `req.headers` ;
- `res` (*response*) : la réponse à construire — `res.writeHead(statut, entetes)`, `res.end(corps)`.

```js
// serveur.js
import http from "node:http";

const PORT = 3000;

const serveur = http.createServer((req, res) => {
  console.log(`${req.method} ${req.url}`);

  if (req.method === "GET" && req.url === "/") {
    res.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Bienvenue sur le serveur SMK !\n");
    return;
  }

  if (req.method === "GET" && req.url === "/sante") {
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    res.end(JSON.stringify({ statut: "ok" }));
    return;
  }

  res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
  res.end("Page introuvable\n");
});

serveur.listen(PORT, () => {
  console.log(`Serveur à l'écoute sur http://localhost:${PORT}`);
});
```

Lancez-le avec `node serveur.js`. Le programme **ne se termine pas** : le serveur attend les requêtes. Ouvrez `http://localhost:3000` dans un navigateur, ou utilisez **curl** dans un second terminal :

```bash
curl http://localhost:3000/
curl http://localhost:3000/sante
curl -i http://localhost:3000/inconnu
```

```text
Bienvenue sur le serveur SMK !
{"statut":"ok"}
HTTP/1.1 404 Not Found
Content-Type: text/plain; charset=utf-8
Date: Tue, 01 Dec 2026 21:24:09 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Transfer-Encoding: chunked

Page introuvable
```

L'option `-i` de curl affiche aussi le statut et les en-têtes (la date sera bien sûr celle de votre essai). Node.js a ajouté lui-même `Date`, `Connection` et `Keep-Alive` ; comme le code n'a pas indiqué de `Content-Length`, le corps est envoyé en mode `Transfer-Encoding: chunked` (par morceaux). La leçon suivante ajoute `Content-Length`. Dans le premier terminal, le serveur a journalisé chaque requête (`GET /`, `GET /sante`, `GET /inconnu`). Arrêtez-le avec `Ctrl+C`.

Quelques règles :

- chaque requête doit recevoir **une** réponse terminée par `res.end()` ; sinon le client attend indéfiniment ;
- après `res.end()`, on sort de la fonction (`return`) pour ne pas tenter de répondre deux fois ;
- précisez toujours le `Content-Type` et l'encodage (`charset=utf-8`) pour que les accents s'affichent correctement.

## Les en-têtes de la requête

`req.headers` est un objet dont les noms d'en-têtes sont **en minuscules** : `req.headers["content-type"]`, `req.headers["user-agent"]`, `req.headers.authorization`. Un en-tête absent vaut `undefined`.

> Tout ce qui vient de la requête (URL, en-têtes, corps) est fourni par le client et peut être **falsifié**. Ne lui faites jamais confiance sans vérification : c'est le fil rouge des modules 4 et 5.

## Développer confortablement

- `node --watch serveur.js` redémarre le serveur à chaque enregistrement du fichier ;
- si le port est déjà utilisé, `listen` échoue avec l'erreur `EADDRINUSE` : arrêtez l'autre programme ou changez de port ;
- en production, le port est fourni par l'hébergeur, souvent via la variable d'environnement `PORT` (module 5).

## Arrêter proprement

Un serveur en production reçoit un **signal** d'arrêt (`SIGTERM` lors d'un redéploiement, `SIGINT` avec `Ctrl+C`). `serveur.close()` cesse d'accepter de nouvelles connexions et laisse les requêtes en cours se terminer :

```js
// à ajouter à la fin de serveur.js
function arreter(signal) {
  console.log(`${signal} reçu, arrêt du serveur…`);
  serveur.close(() => {
    console.log("Serveur arrêté");
  });
}

process.on("SIGINT", arreter);
process.on("SIGTERM", arreter);
```

## À retenir

- Requête = méthode + URL + en-têtes + corps ; réponse = statut + en-têtes + corps.
- 2xx succès, 4xx erreur du client, 5xx erreur du serveur.
- `http.createServer((req, res) => …)` puis `serveur.listen(port)` ; chaque requête se termine par `res.end()`.
- Précisez `Content-Type` avec `charset=utf-8` ; noms d'en-têtes de `req.headers` en minuscules.
- `curl -i` pour tester ; `node --watch` pour développer ; `serveur.close()` pour arrêter proprement.

## Exercices

### Exercice 1 — Choisir le code de statut

Quel code renvoyer : (a) une ressource créée avec succès ; (b) une tâche demandée qui n'existe pas ; (c) un formulaire dont l'email est mal formé ; (d) une suppression réussie sans contenu à renvoyer ; (e) une exception inattendue dans le code du serveur ?

```solution-text
(a) 201 Created
(b) 404 Not Found
(c) 400 Bad Request (la requête du client est incorrecte)
(d) 204 No Content
(e) 500 Internal Server Error (le client n'y est pour rien)
```

### Exercice 2 — Une route `/heure`

Ajoutez au serveur une route `GET /heure` qui renvoie en JSON l'heure courante au format ISO, par exemple `{"heure":"2026-12-01T21:40:12.000Z"}`, et faites en sorte que toute autre méthode que `GET` sur `/heure` reçoive un code 405.

```solution-js
import http from "node:http";

const serveur = http.createServer((req, res) => {
  if (req.url === "/heure") {
    if (req.method !== "GET") {
      res.writeHead(405, { "Content-Type": "application/json; charset=utf-8", Allow: "GET" });
      res.end(JSON.stringify({ erreur: "Méthode non autorisée" }));
      return;
    }
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    res.end(JSON.stringify({ heure: new Date().toISOString() }));
    return;
  }
  res.writeHead(404, { "Content-Type": "application/json; charset=utf-8" });
  res.end(JSON.stringify({ erreur: "Introuvable" }));
});

serveur.listen(3000, () => console.log("http://localhost:3000/heure"));
```

L'en-tête `Allow` indique au client les méthodes acceptées : c'est la convention pour une réponse 405.

### Exercice 3 — Libellés des codes

Avec `STATUS_CODES`, affichez le libellé des codes 301, 405 et 503.

```solution-js
import { STATUS_CODES } from "node:http";

for (const code of [301, 405, 503]) {
  console.log(`${code} : ${STATUS_CODES[code]}`);
}
```

```text
301 : Moved Permanently
405 : Method Not Allowed
503 : Service Unavailable
```
"""

M3_L2 = r"""
## Analyser l'URL

`req.url` contient le chemin **et** les paramètres de requête (*query string*) : `/api/taches?faite=true&limite=5`. Pour les séparer, utilisez la classe standard `URL`. Comme `req.url` est relatif, on lui donne une base fixe :

```js
const url = new URL("/api/taches?faite=true&limite=5&q=node%20js", "http://localhost");

console.log(url.pathname);
console.log(url.searchParams.get("faite"));
console.log(Number(url.searchParams.get("limite")));
console.log(url.searchParams.get("q"));
console.log(url.searchParams.get("absent"));
console.log(Object.fromEntries(url.searchParams));
```

```text
/api/taches
true
5
node js
null
{ faite: 'true', limite: '5', q: 'node js' }
```

- `pathname` : le chemin seul ;
- `searchParams.get(nom)` : la valeur **décodée** (`%20` devient une espace), toujours une **chaîne**, ou `null` si le paramètre est absent ;
- convertissez et vérifiez vous-même les nombres et les booléens.

> N'utilisez pas l'en-tête `Host` de la requête comme base de l'URL : il est fourni par le client. Une base fixe comme `http://localhost` suffit pour analyser le chemin.

## Un petit routeur

Comparer `req.url` à des chaînes fixes ne suffit plus dès qu'une URL contient un **paramètre de chemin**, comme l'identifiant dans `/api/taches/42`. Écrivons un routeur : une liste de routes décrites par un **motif** (`/api/taches/:id`) et une fonction qui trouve la bonne route.

```js
const routes = [
  { methode: "GET", motif: "/api/taches", nom: "lister" },
  { methode: "POST", motif: "/api/taches", nom: "creer" },
  { methode: "GET", motif: "/api/taches/:id", nom: "lire" },
  { methode: "DELETE", motif: "/api/taches/:id", nom: "supprimer" },
];

function correspond(motif, chemin) {
  const attendus = motif.split("/");
  const recus = chemin.split("/");
  if (attendus.length !== recus.length) return null;
  const params = {};
  for (let i = 0; i < attendus.length; i++) {
    if (attendus[i].startsWith(":")) {
      params[attendus[i].slice(1)] = recus[i];
    } else if (attendus[i] !== recus[i]) {
      return null;
    }
  }
  return params;
}

function trouverRoute(methode, chemin) {
  let cheminConnu = false;
  for (const route of routes) {
    const params = correspond(route.motif, chemin);
    if (!params) continue;
    cheminConnu = true;
    if (route.methode === methode) return { route: route.nom, params };
  }
  return { erreur: cheminConnu ? 405 : 404 };
}

console.log(trouverRoute("GET", "/api/taches"));
console.log(trouverRoute("GET", "/api/taches/42"));
console.log(trouverRoute("PUT", "/api/taches/42"));
console.log(trouverRoute("GET", "/api/clients"));
```

```text
{ route: 'lister', params: {} }
{ route: 'lire', params: { id: '42' } }
{ erreur: 405 }
{ erreur: 404 }
```

Le routeur distingue deux erreurs : **404** si aucun chemin ne correspond, **405** si le chemin existe mais pas pour cette méthode. C'est exactement ce que font les frameworks comme Express, avec plus d'options.

> Cette fonction est **pure** : elle ne dépend pas du réseau. On peut donc la tester directement, sans démarrer de serveur. Séparer la logique du transport HTTP est une habitude précieuse.

## Lire le corps d'une requête

Le corps d'une requête `POST` n'est pas disponible immédiatement : `req` est un **flux lisible** (module 2) et le corps arrive par morceaux. On les accumule avec `for await`, en **limitant la taille** pour qu'un client ne puisse pas saturer la mémoire du serveur.

Pour signaler une erreur avec son code HTTP, créons une classe d'erreur dédiée :

```js
import { Readable } from "node:stream";

class ErreurHttp extends Error {
  constructor(statut, message) {
    super(message);
    this.statut = statut;
  }
}

async function lireCorpsJson(flux, limite = 100_000) {
  const morceaux = [];
  let taille = 0;
  for await (const morceau of flux) {
    taille += morceau.length;
    if (taille > limite) throw new ErreurHttp(413, "Corps trop volumineux");
    morceaux.push(morceau);
  }
  const texte = Buffer.concat(morceaux).toString("utf8");
  try {
    return JSON.parse(texte);
  } catch {
    throw new ErreurHttp(400, "JSON invalide");
  }
}

// On simule des requêtes avec des flux construits à la main.
const requete = (texte) => Readable.from([Buffer.from(texte)]);

console.log(await lireCorpsJson(requete('{"titre":"Réviser"}')));
for (const [texte, limite] of [["{titre: Réviser}", 100], ['{"titre":"' + "x".repeat(200) + '"}', 100]]) {
  try {
    await lireCorpsJson(requete(texte), limite);
  } catch (err) {
    console.log(`${err.statut} ${err.message}`);
  }
}
```

```text
{ titre: 'Réviser' }
400 JSON invalide
413 Corps trop volumineux
```

- `Buffer.concat` réassemble les octets avant de les décoder : décoder chaque morceau séparément pourrait couper un caractère accentué en deux ;
- `413 Content Too Large` (anciennement *Payload Too Large*) signale un corps trop gros ;
- un JSON mal formé est une erreur du client : **400**, jamais 500.

Vérifiez aussi l'en-tête `Content-Type` : si le client n'annonce pas `application/json`, répondez `415 Unsupported Media Type`.

## Répondre en JSON

Une fonction utilitaire évite de répéter les en-têtes :

```js
function envoyerJson(res, statut, donnees) {
  const corps = JSON.stringify(donnees);
  res.writeHead(statut, {
    "Content-Type": "application/json; charset=utf-8",
    "Content-Length": Buffer.byteLength(corps),
  });
  res.end(corps);
}
```

`Content-Length` est une longueur en **octets** : `Buffer.byteLength(corps)`, et non `corps.length`, qui compte des caractères (« é » occupe 2 octets en UTF-8).

## Assembler le serveur

Voici un serveur qui combine analyse d'URL, routage, lecture du corps et gestion des erreurs :

```js
// serveur-json.js
import http from "node:http";

class ErreurHttp extends Error {
  constructor(statut, message) {
    super(message);
    this.statut = statut;
  }
}

function envoyerJson(res, statut, donnees) {
  const corps = JSON.stringify(donnees);
  res.writeHead(statut, {
    "Content-Type": "application/json; charset=utf-8",
    "Content-Length": Buffer.byteLength(corps),
  });
  res.end(corps);
}

async function lireCorpsJson(req, limite = 100_000) {
  if (!req.headers["content-type"]?.startsWith("application/json")) {
    throw new ErreurHttp(415, "Content-Type application/json attendu");
  }
  const morceaux = [];
  let taille = 0;
  for await (const morceau of req) {
    taille += morceau.length;
    if (taille > limite) throw new ErreurHttp(413, "Corps trop volumineux");
    morceaux.push(morceau);
  }
  try {
    return JSON.parse(Buffer.concat(morceaux).toString("utf8"));
  } catch {
    throw new ErreurHttp(400, "JSON invalide");
  }
}

const serveur = http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, "http://localhost");

    if (req.method === "GET" && url.pathname === "/api/bonjour") {
      const nom = url.searchParams.get("nom") ?? "visiteur";
      return envoyerJson(res, 200, { message: `Bonjour ${nom}` });
    }

    if (req.method === "POST" && url.pathname === "/api/echo") {
      const corps = await lireCorpsJson(req);
      return envoyerJson(res, 200, { recu: corps });
    }

    throw new ErreurHttp(404, "Ressource introuvable");
  } catch (err) {
    const statut = err instanceof ErreurHttp ? err.statut : 500;
    if (statut === 500) console.error(err); // détail dans le journal du serveur uniquement
    envoyerJson(res, statut, { erreur: statut === 500 ? "Erreur interne du serveur" : err.message });
  }
});

serveur.listen(3000, () => console.log("API sur http://localhost:3000"));
```

Essais avec curl (l'option `-s` masque la barre de progression, `-d` envoie un corps, `-H` ajoute un en-tête) :

```bash
curl -s "http://localhost:3000/api/bonjour?nom=Amina"
curl -s -X POST http://localhost:3000/api/echo -H "Content-Type: application/json" -d '{"note":17}'
curl -s -X POST http://localhost:3000/api/echo -H "Content-Type: application/json" -d '{note:17}'
curl -s -X POST http://localhost:3000/api/echo -d 'note=17'
curl -s http://localhost:3000/api/rien
```

```text
{"message":"Bonjour Amina"}
{"recu":{"note":17}}
{"erreur":"JSON invalide"}
{"erreur":"Content-Type application/json attendu"}
{"erreur":"Ressource introuvable"}
```

Observez le bloc `try` / `catch` qui entoure tout le traitement : quelle que soit l'erreur, le client reçoit une réponse JSON, et les erreurs inattendues donnent un **500 sans détail technique** (le détail reste dans le journal du serveur).

## À retenir

- `new URL(req.url, "http://localhost")` : `pathname` et `searchParams` (valeurs en chaînes, `null` si absentes).
- Un routeur associe méthode + motif à un traitement ; 404 si le chemin est inconnu, 405 si la méthode ne convient pas.
- Le corps se lit comme un flux, avec une **limite de taille** ; JSON invalide → 400, trop gros → 413, mauvais type → 415.
- `Content-Length` en octets (`Buffer.byteLength`).
- Un `try` / `catch` global : erreurs prévues avec leur code, erreurs imprévues en 500 sans détail.

## Exercices

### Exercice 1 — Paramètres de requête

À partir de l'URL `/api/produits?categorie=livres&page=2&prixMax=abc`, affichez la catégorie, la page sous forme de nombre et indiquez si `prixMax` est un nombre valide.

```solution-js
const url = new URL("/api/produits?categorie=livres&page=2&prixMax=abc", "http://localhost");

const categorie = url.searchParams.get("categorie");
const page = Number(url.searchParams.get("page") ?? 1);
const prixMax = Number(url.searchParams.get("prixMax"));

console.log(categorie);
console.log(page + 1);
console.log(Number.isFinite(prixMax) ? `prixMax : ${prixMax}` : "prixMax invalide");
```

```text
livres
3
prixMax invalide
```

### Exercice 2 — Deux paramètres de chemin

Avec la fonction `correspond` de la leçon, testez le motif `/api/cours/:cours/lecons/:lecon` sur `/api/cours/nodejs/lecons/3` et sur `/api/cours/nodejs`.

```solution-js
function correspond(motif, chemin) {
  const attendus = motif.split("/");
  const recus = chemin.split("/");
  if (attendus.length !== recus.length) return null;
  const params = {};
  for (let i = 0; i < attendus.length; i++) {
    if (attendus[i].startsWith(":")) params[attendus[i].slice(1)] = recus[i];
    else if (attendus[i] !== recus[i]) return null;
  }
  return params;
}

console.log(correspond("/api/cours/:cours/lecons/:lecon", "/api/cours/nodejs/lecons/3"));
console.log(correspond("/api/cours/:cours/lecons/:lecon", "/api/cours/nodejs"));
```

```text
{ cours: 'nodejs', lecon: '3' }
null
```

### Exercice 3 — Octets ou caractères ?

Affichez la longueur en caractères et en octets de la chaîne JSON `{"ville":"Besançon"}`. Pourquoi faut-il utiliser la seconde dans `Content-Length` ?

```solution-js
const corps = JSON.stringify({ ville: "Besançon" });
console.log(corps.length);
console.log(Buffer.byteLength(corps));
```

```text
20
21
```

`ç` occupe deux octets en UTF-8. `Content-Length` indique au client combien d'**octets** lire : avec la longueur en caractères, le dernier octet serait perdu et le JSON reçu serait tronqué.
"""

M3_L3 = r"""
## Qu'est-ce qu'une API REST ?

Une **API** (*Application Programming Interface*) est une interface qui permet à des programmes de dialoguer. Une API web reçoit des requêtes HTTP et renvoie des données, le plus souvent en **JSON**. Le style **REST** (*REpresentational State Transfer*) organise cette API autour de quelques principes :

- on manipule des **ressources** (des tâches, des utilisateurs, des commandes), désignées par des URL à base de **noms** : `/api/taches`, `/api/taches/42` ;
- l'**action** est donnée par la **méthode HTTP**, pas par l'URL (on évite `/api/supprimerTache?id=42`) ;
- chaque requête contient tout ce qu'il faut pour la traiter : le serveur ne retient pas d'état de conversation entre deux requêtes (*sans état*, ou *stateless*) ;
- les **codes de statut** indiquent le résultat.

## Le contrat de notre API de tâches

| Méthode et URL | Action | Succès | Erreurs possibles |
|---|---|---|---|
| `GET /api/taches` | lister | `200` + tableau | — |
| `POST /api/taches` | créer | `201` + tâche créée + en-tête `Location` | `400` |
| `GET /api/taches/:id` | lire une tâche | `200` + tâche | `404` |
| `PATCH /api/taches/:id` | modifier une partie | `200` + tâche modifiée | `400`, `404` |
| `DELETE /api/taches/:id` | supprimer | `204` sans corps | `404` |

Quelques précisions :

- `PUT` **remplace** entièrement une ressource, `PATCH` en modifie **une partie** : ici, on veut pouvoir envoyer seulement `{"faite": true}`, donc `PATCH` ;
- `GET`, `PUT` et `DELETE` sont **idempotents** : les répéter produit le même état final. `POST` ne l'est pas : deux `POST` créent deux tâches ;
- l'en-tête `Location` d'une réponse 201 indique l'URL de la ressource créée ;
- préfixer par `/api` (voire `/api/v1`) sépare l'API des pages du site et permet de faire évoluer l'API sans casser les anciens clients.

## La logique, séparée du réseau

Comme à la leçon précédente, écrivons d'abord la logique sous la forme d'une fonction **pure** : elle reçoit une description de la requête et renvoie une description de la réponse. On peut ainsi la tester sans serveur.

```js
// api.js
export function creerApi() {
  const taches = new Map();
  let prochainId = 1;

  function verifier(corps, partiel) {
    const erreurs = [];
    if (typeof corps !== "object" || corps === null || Array.isArray(corps)) {
      return ["Le corps doit être un objet JSON"];
    }
    if (!partiel || "titre" in corps) {
      if (typeof corps.titre !== "string" || corps.titre.trim() === "") erreurs.push("titre obligatoire");
      else if (corps.titre.length > 200) erreurs.push("titre : 200 caractères maximum");
    }
    if ("faite" in corps && typeof corps.faite !== "boolean") erreurs.push("faite doit être un booléen");
    return erreurs;
  }

  const reponse = (statut, corps = null, entetes = {}) => ({ statut, corps, entetes });
  const invalide = (erreurs) => reponse(400, { erreur: "Données invalides", details: erreurs });

  return function traiter({ methode, chemin, corps }) {
    const morceaux = chemin.split("/").filter(Boolean); // "/api/taches/3" -> ["api", "taches", "3"]
    if (morceaux[0] !== "api" || morceaux[1] !== "taches" || morceaux.length > 3) {
      return reponse(404, { erreur: "Ressource introuvable" });
    }

    if (morceaux.length === 2) {
      if (methode === "GET") return reponse(200, [...taches.values()]);
      if (methode === "POST") {
        const erreurs = verifier(corps, false);
        if (erreurs.length) return invalide(erreurs);
        const tache = { id: prochainId++, titre: corps.titre.trim(), faite: corps.faite ?? false };
        taches.set(tache.id, tache);
        return reponse(201, tache, { Location: `/api/taches/${tache.id}` });
      }
      return reponse(405, { erreur: "Méthode non autorisée" }, { Allow: "GET, POST" });
    }

    const tache = taches.get(Number(morceaux[2]));
    if (!tache) return reponse(404, { erreur: "Tâche introuvable" });

    if (methode === "GET") return reponse(200, tache);
    if (methode === "PATCH") {
      const erreurs = verifier(corps, true);
      if (erreurs.length) return invalide(erreurs);
      if ("titre" in corps) tache.titre = corps.titre.trim();
      if ("faite" in corps) tache.faite = corps.faite;
      return reponse(200, tache);
    }
    if (methode === "DELETE") {
      taches.delete(tache.id);
      return reponse(204);
    }
    return reponse(405, { erreur: "Méthode non autorisée" }, { Allow: "GET, PATCH, DELETE" });
  };
}

// Essai rapide (ces lignes peuvent aussi être placées dans un fichier de test séparé)
const api = creerApi();
const essais = [
  { methode: "POST", chemin: "/api/taches", corps: { titre: "Lire la leçon" } },
  { methode: "POST", chemin: "/api/taches", corps: { titre: "   " } },
  { methode: "PATCH", chemin: "/api/taches/1", corps: { faite: true } },
  { methode: "GET", chemin: "/api/taches" },
  { methode: "DELETE", chemin: "/api/taches/1" },
  { methode: "GET", chemin: "/api/taches/1" },
  { methode: "PUT", chemin: "/api/taches" },
];
for (const essai of essais) {
  const { statut, corps } = api(essai);
  const affichage = corps === null ? "(aucun corps)" : JSON.stringify(corps);
  console.log(`${essai.methode} ${essai.chemin} -> ${statut} ${affichage}`);
}
```

```text
POST /api/taches -> 201 {"id":1,"titre":"Lire la leçon","faite":false}
POST /api/taches -> 400 {"erreur":"Données invalides","details":["titre obligatoire"]}
PATCH /api/taches/1 -> 200 {"id":1,"titre":"Lire la leçon","faite":true}
GET /api/taches -> 200 [{"id":1,"titre":"Lire la leçon","faite":true}]
DELETE /api/taches/1 -> 204 (aucun corps)
GET /api/taches/1 -> 404 {"erreur":"Tâche introuvable"}
PUT /api/taches -> 405 {"erreur":"Méthode non autorisée"}
```

Remarquez la validation : on vérifie le **type** de chaque champ (`typeof`), on refuse un titre vide ou trop long, et on ne recopie que les champs connus (`titre`, `faite`). Un client qui enverrait `{"id": 999}` ne peut pas choisir l'identifiant.

## Brancher la logique sur `node:http`

Le serveur ne fait plus que traduire : requête HTTP → objet `{ methode, chemin, corps }` → appel de `traiter` → réponse HTTP.

```js
// serveur.js
import http from "node:http";
import { creerApi } from "./api.js";

const traiter = creerApi();

async function lireCorps(req, limite = 100_000) {
  const morceaux = [];
  let taille = 0;
  for await (const morceau of req) {
    taille += morceau.length;
    if (taille > limite) return { erreur: 413 };
    morceaux.push(morceau);
  }
  const texte = Buffer.concat(morceaux).toString("utf8");
  if (texte === "") return { corps: undefined };
  try {
    return { corps: JSON.parse(texte) };
  } catch {
    return { erreur: 400 };
  }
}

function envoyer(res, statut, corps, entetes = {}) {
  if (corps === null) {
    res.writeHead(statut, entetes);
    res.end();
    return;
  }
  const texte = JSON.stringify(corps);
  res.writeHead(statut, {
    ...entetes,
    "Content-Type": "application/json; charset=utf-8",
    "Content-Length": Buffer.byteLength(texte),
  });
  res.end(texte);
}

const serveur = http.createServer(async (req, res) => {
  try {
    const { pathname } = new URL(req.url, "http://localhost");
    const { corps, erreur } = await lireCorps(req);
    if (erreur === 413) return envoyer(res, 413, { erreur: "Corps trop volumineux" });
    if (erreur === 400) return envoyer(res, 400, { erreur: "JSON invalide" });

    const reponse = traiter({ methode: req.method, chemin: pathname, corps });
    envoyer(res, reponse.statut, reponse.corps, reponse.entetes);
  } catch (err) {
    console.error(err);
    envoyer(res, 500, { erreur: "Erreur interne du serveur" });
  }
});

serveur.listen(3000, () => console.log("API de tâches sur http://localhost:3000/api/taches"));
```

Placez `api.js` (sans les lignes d'essai) et `serveur.js` dans le même dossier, avec `"type": "module"` dans `package.json`, puis lancez `node serveur.js`.

## Tester l'API avec curl

```bash
curl -s -X POST http://localhost:3000/api/taches -H "Content-Type: application/json" -d '{"titre":"Installer Node.js"}'
curl -s -X POST http://localhost:3000/api/taches -H "Content-Type: application/json" -d '{"titre":"Écrire une API"}'
curl -s -X PATCH http://localhost:3000/api/taches/1 -H "Content-Type: application/json" -d '{"faite":true}'
curl -s http://localhost:3000/api/taches
curl -s -o /dev/null -w "%{http_code}\n" -X DELETE http://localhost:3000/api/taches/2
curl -s http://localhost:3000/api/taches/2
curl -s -X POST http://localhost:3000/api/taches -H "Content-Type: application/json" -d '{"titre":42}'
```

```text
{"id":1,"titre":"Installer Node.js","faite":false}
{"id":2,"titre":"Écrire une API","faite":false}
{"id":1,"titre":"Installer Node.js","faite":true}
[{"id":1,"titre":"Installer Node.js","faite":true},{"id":2,"titre":"Écrire une API","faite":false}]
204
{"erreur":"Tâche introuvable"}
{"erreur":"Données invalides","details":["titre obligatoire"]}
```

(`-o /dev/null -w "%{http_code}\n"` affiche seulement le code de statut, utile pour une réponse 204 qui n'a pas de corps.)

Les données sont stockées **en mémoire** : elles disparaissent quand le serveur s'arrête. Le mini-projet du module 5 les enregistrera dans un fichier JSON.

## Et depuis un programme JavaScript ?

Un autre programme Node.js (ou une page web) appelle l'API avec `fetch`, disponible globalement dans les versions récentes de Node.js. Ce script suppose que le serveur tourne :

```js
// client.js
const reponse = await fetch("http://localhost:3000/api/taches", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ titre: "Créée depuis client.js" }),
});
console.log(reponse.status, reponse.headers.get("location"));
console.log(await reponse.json());
```

Pour qu'une page web servie depuis **un autre domaine** puisse appeler votre API, le serveur doit l'autoriser explicitement par des en-têtes **CORS** (*Cross-Origin Resource Sharing*). Autorisez seulement les domaines de confiance, jamais tous par défaut.

## À retenir

- REST : des ressources nommées (`/api/taches/:id`), l'action portée par la méthode HTTP, des codes de statut précis.
- `POST` → 201 + `Location` ; `DELETE` → 204 sans corps ; ressource absente → 404 ; données invalides → 400.
- `PATCH` modifie une partie, `PUT` remplace ; `GET`, `PUT`, `DELETE` sont idempotents, `POST` non.
- Séparez la logique (testable sans réseau) du serveur HTTP qui la transporte.
- Validez le type de chaque champ et ne recopiez que les champs attendus.

## Exercices

### Exercice 1 — Filtrer la liste

Ajoutez au routage le filtre `GET /api/taches?faite=true` (ou `false`). Écrivez la fonction `filtrer(taches, valeurParametre)` qui renvoie toutes les tâches si le paramètre est `null`, les tâches correspondantes s'il vaut `"true"` ou `"false"`, et lève une erreur sinon.

```solution-js
function filtrer(taches, valeurParametre) {
  if (valeurParametre === null) return taches;
  if (valeurParametre !== "true" && valeurParametre !== "false") {
    throw new Error("faite doit valoir true ou false");
  }
  const attendu = valeurParametre === "true";
  return taches.filter((t) => t.faite === attendu);
}

const taches = [
  { id: 1, titre: "Lire", faite: true },
  { id: 2, titre: "Coder", faite: false },
  { id: 3, titre: "Tester", faite: false },
];
const url = new URL("/api/taches?faite=false", "http://localhost");
console.log(filtrer(taches, url.searchParams.get("faite")).map((t) => t.titre));
console.log(filtrer(taches, null).length);
try {
  filtrer(taches, "oui");
} catch (err) {
  console.log(`400 : ${err.message}`);
}
```

```text
[ 'Coder', 'Tester' ]
3
400 : faite doit valoir true ou false
```

### Exercice 2 — Concevoir les URL

Proposez les méthodes et URL REST pour : lister les commentaires d'un article 7, ajouter un commentaire à cet article, supprimer le commentaire 12, marquer un article comme publié.

```solution-text
GET    /api/articles/7/commentaires      → 200 + liste
POST   /api/articles/7/commentaires      → 201 + commentaire créé + Location
DELETE /api/commentaires/12              → 204 (ou /api/articles/7/commentaires/12)
PATCH  /api/articles/7  avec {"publie": true} → 200 + article modifié
On évite les verbes dans l'URL (/api/publierArticle?id=7) : l'action est portée par la méthode.
```

### Exercice 3 — Idempotence

Un client réseau répète automatiquement une requête quand il ne reçoit pas de réponse. Pourquoi est-ce sans risque pour `DELETE /api/taches/3`, mais risqué pour `POST /api/taches` ?

```solution-text
DELETE est idempotent : après la première suppression, la tâche 3 n'existe plus ; répéter la requête
(qui renverra 404) ne change rien à l'état final.
POST ne l'est pas : chaque répétition crée une nouvelle tâche, d'où des doublons. Pour s'en protéger,
certaines API acceptent une clé d'idempotence envoyée par le client, qui permet au serveur de reconnaître
une requête déjà traitée.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Express
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi Express ?

Le module 3 l'a montré : avec `node:http` seul, il faut écrire soi-même l'analyse des URL, le routage, la lecture du corps JSON, les réponses… **Express** est un framework minimaliste, le plus répandu de l'écosystème Node.js, qui fournit ces briques :

| Besoin | `node:http` | Express |
|---|---|---|
| Routage | `if` sur `req.method` et `req.url` | `app.get("/api/taches/:id", …)` |
| Paramètres de chemin | découpage manuel | `req.params.id` |
| Paramètres de requête | `new URL(…).searchParams` | `req.query` |
| Corps JSON | lecture du flux + `JSON.parse` | middleware `express.json()` → `req.body` |
| Réponse JSON | `writeHead` + `JSON.stringify` + `end` | `res.status(201).json(objet)` |
| Traitements communs | à la main | **middleware** (leçon suivante) |

Express ne cache pas Node.js : `req` et `res` restent les objets de `node:http`, enrichis de méthodes pratiques. Tout ce que vous avez appris au module 3 reste valable.

## Installer Express

Dans un projet initialisé avec `npm init -y` et `"type": "module"` :

```bash
npm install express
```

Cette formation utilise **Express 5**, la version majeure actuelle. Si vous lisez du code écrit pour Express 4, l'essentiel est identique ; les différences concernent surtout la gestion des erreurs asynchrones (leçon 3) et la syntaxe de certains motifs de chemin.

## Une première application

```js
// app.js
import express from "express";

const app = express();
const PORT = 3000;

app.get("/", (req, res) => {
  res.send("Bienvenue sur l'API SMK");
});

app.get("/api/sante", (req, res) => {
  res.json({ statut: "ok" });
});

app.listen(PORT, () => {
  console.log(`Serveur Express sur http://localhost:${PORT}`);
});
```

- `express()` crée l'**application** ;
- `app.get(chemin, gestionnaire)` déclare une **route** : le gestionnaire est appelé pour les requêtes `GET` sur ce chemin. Il existe de même `app.post`, `app.put`, `app.patch`, `app.delete` ;
- `res.send(texte)` envoie du texte (avec un `Content-Type` adapté), `res.json(objet)` envoie du JSON ;
- une requête qui ne correspond à aucune route reçoit automatiquement une **404**.

```bash
curl -s http://localhost:3000/api/sante
```

```text
{"statut":"ok"}
```

## Paramètres de chemin et de requête

```js
app.get("/api/bonjour/:nom", (req, res) => {
  res.json({ message: `Bonjour ${req.params.nom}` });
});

app.get("/api/recherche", (req, res) => {
  const terme = typeof req.query.q === "string" ? req.query.q : "";
  res.json({ terme, longueur: terme.length });
});
```

- `req.params` contient les **paramètres de chemin** déclarés par `:nom` ; `GET /api/bonjour/Amina` donne `req.params.nom === "Amina"` ;
- `req.query` contient les **paramètres de requête** ; `GET /api/recherche?q=node` donne `req.query.q === "node"`.

Ce sont toujours des **chaînes** (ou `undefined` si absents). Attention : si le client répète un paramètre (`?q=a&q=b`), `req.query.q` devient un **tableau**. D'où le `typeof … === "string"` ci-dessus : ne supposez jamais le type d'une donnée envoyée par le client.

## Les méthodes de réponse

| Méthode | Effet |
|---|---|
| `res.json(objet)` | corps JSON, `Content-Type: application/json` |
| `res.send(texte)` | corps texte ou HTML |
| `res.status(201)` | fixe le code de statut ; **chaînable** : `res.status(201).json(tache)` |
| `res.status(204).end()` | réponse sans corps |
| `res.set("Nom", "valeur")` | ajoute un en-tête |
| `res.location("/api/taches/3")` | fixe l'en-tête `Location` |

Comme avec `node:http`, on envoie **une seule** réponse par requête : appeler deux fois `res.json` provoque l'erreur `ERR_HTTP_HEADERS_SENT`. Écrivez `return res.status(404).json(…)` pour sortir du gestionnaire au moment de répondre.

## Une ressource complète en mémoire

```js
// app.js
import express from "express";

const app = express();
app.use(express.json()); // lit les corps JSON (détaillé à la leçon suivante)

const livres = [
  { id: 1, titre: "Le Petit Prince", annee: 1943 },
  { id: 2, titre: "L'Étranger", annee: 1942 },
];
let prochainId = 3;

app.get("/api/livres", (req, res) => {
  res.json(livres);
});

app.get("/api/livres/:id", (req, res) => {
  const livre = livres.find((l) => l.id === Number(req.params.id));
  if (!livre) return res.status(404).json({ erreur: "Livre introuvable" });
  res.json(livre);
});

app.post("/api/livres", (req, res) => {
  const { titre, annee } = req.body ?? {};
  if (typeof titre !== "string" || titre.trim() === "" || !Number.isInteger(annee)) {
    return res.status(400).json({ erreur: "titre (texte) et annee (entier) sont obligatoires" });
  }
  const livre = { id: prochainId++, titre: titre.trim(), annee };
  livres.push(livre);
  res.status(201).location(`/api/livres/${livre.id}`).json(livre);
});

app.delete("/api/livres/:id", (req, res) => {
  const index = livres.findIndex((l) => l.id === Number(req.params.id));
  if (index === -1) return res.status(404).json({ erreur: "Livre introuvable" });
  livres.splice(index, 1);
  res.status(204).end();
});

app.listen(3000, () => console.log("http://localhost:3000/api/livres"));
```

Comparez avec la version `node:http` du module 3 : la logique est la même, mais le code est plus court et plus lisible. Notez `req.params.id` converti avec `Number` : sans conversion, `1 === "1"` serait faux.

## Organiser les routes : `express.Router`

Quand l'API grandit, on regroupe les routes d'une ressource dans un **routeur**, défini dans son propre fichier, puis monté sous un préfixe :

```js
// routes/livres.js
import express from "express";

export const routeurLivres = express.Router();

routeurLivres.get("/", (req, res) => {
  res.json([]);           // correspond à GET /api/livres
});

routeurLivres.get("/:id", (req, res) => {
  res.json({ id: Number(req.params.id) }); // GET /api/livres/:id
});
```

```js
// app.js
import express from "express";
import { routeurLivres } from "./routes/livres.js";

const app = express();
app.use(express.json());
app.use("/api/livres", routeurLivres);

app.listen(3000);
```

`app.use("/api/livres", routeur)` **monte** le routeur : ses chemins sont relatifs au préfixe. Chaque ressource (`livres`, `auteurs`, `emprunts`) a ainsi son fichier.

## À retenir

- Express simplifie routage, lecture du JSON et réponses, sans cacher `node:http`.
- `app.get/post/patch/delete(chemin, (req, res) => …)` ; `app.listen(port)`.
- `req.params` (chemin, `:id`) et `req.query` (`?q=`) : des chaînes à convertir et vérifier ; `req.query` peut contenir un tableau.
- `res.status(code).json(objet)`, `res.status(204).end()`, une seule réponse par requête (`return res…`).
- `express.Router()` + `app.use("/prefixe", routeur)` pour découper l'API par ressource.

## Exercices

### Exercice 1 — Route avec paramètre

Écrivez une route `GET /api/carre/:n` qui renvoie `{ "n": 7, "carre": 49 }` pour `/api/carre/7`, et une erreur 400 si `n` n'est pas un entier.

```solution-js
import express from "express";

const app = express();

app.get("/api/carre/:n", (req, res) => {
  const n = Number(req.params.n);
  if (!Number.isInteger(n)) {
    return res.status(400).json({ erreur: "n doit être un entier" });
  }
  res.json({ n, carre: n * n });
});

app.listen(3000);
```

### Exercice 2 — Pagination

Ajoutez à `GET /api/livres` les paramètres facultatifs `page` (par défaut 1) et `parPage` (par défaut 10, maximum 50). Écrivez d'abord la fonction de pagination, testable sans serveur.

```solution-js
function paginer(elements, query) {
  const page = Math.max(1, Number.parseInt(query.page ?? "1", 10) || 1);
  const parPage = Math.min(50, Math.max(1, Number.parseInt(query.parPage ?? "10", 10) || 10));
  const debut = (page - 1) * parPage;
  return {
    page,
    parPage,
    total: elements.length,
    elements: elements.slice(debut, debut + parPage),
  };
}

const nombres = Array.from({ length: 23 }, (_, i) => i + 1);
console.log(paginer(nombres, { page: "3", parPage: "10" }));
console.log(paginer(nombres, { parPage: "500" }).parPage);
console.log(paginer(nombres, { page: "abc" }).page);
```

```text
{ page: 3, parPage: 10, total: 23, elements: [ 21, 22, 23 ] }
50
1
```

Dans la route : `app.get("/api/livres", (req, res) => res.json(paginer(livres, req.query)));`. La limite maximale empêche un client de demander un million d'éléments d'un coup.

### Exercice 3 — Monter un routeur

Une application monte `app.use("/api/v1/auteurs", routeurAuteurs)` et le routeur déclare `routeurAuteurs.get("/:id/livres", …)`. Quelle URL complète déclenche ce gestionnaire, et que vaut `req.params.id` pour `/api/v1/auteurs/12/livres` ?

```solution-text
URL complète : GET /api/v1/auteurs/:id/livres (préfixe de montage + chemin du routeur).
Pour /api/v1/auteurs/12/livres, req.params.id vaut "12" (une chaîne, à convertir avec Number).
```
"""

M4_L2 = r"""
## Qu'est-ce qu'un middleware ?

Dans Express, une requête traverse une **chaîne de fonctions** avant qu'une réponse soit envoyée. Chacune de ces fonctions est un **middleware** (logiciel intermédiaire). Un middleware reçoit trois paramètres `(req, res, next)` et peut :

- lire ou enrichir la requête (ajouter `req.utilisateur`, `req.body`…) ;
- **répondre** lui-même et arrêter la chaîne (par exemple, refuser un accès) ;
- ou appeler **`next()`** pour passer la main au middleware suivant.

Les gestionnaires de routes vus à la leçon précédente sont simplement les derniers maillons de la chaîne.

## Le principe, sans Express

Pour bien comprendre, programmons une chaîne de middleware minimale. Rien de magique : un indice, et une fonction `next` qui appelle la fonction suivante.

```js
function executer(chaine, req) {
  const res = {
    envoye: null,
    status(code) { this.code = code; return this; },
    json(donnees) { this.envoye = { code: this.code ?? 200, donnees }; },
  };
  let i = 0;
  function next() {
    const middleware = chaine[i++];
    if (middleware) middleware(req, res, next);
  }
  next();
  return res.envoye;
}

const journal = (req, res, next) => {
  console.log(`-> ${req.method} ${req.url}`);
  next();
};
const exigerCle = (req, res, next) => {
  if (req.headers["x-api-key"] !== "demo") return res.status(401).json({ erreur: "Clé manquante" });
  next();
};
const gestionnaire = (req, res) => res.json({ message: "Données secrètes" });

const chaine = [journal, exigerCle, gestionnaire];
console.log(executer(chaine, { method: "GET", url: "/api/secret", headers: {} }));
console.log(executer(chaine, { method: "GET", url: "/api/secret", headers: { "x-api-key": "demo" } }));
```

```text
-> GET /api/secret
{ code: 401, donnees: { erreur: 'Clé manquante' } }
-> GET /api/secret
{ code: 200, donnees: { message: 'Données secrètes' } }
```

Dans le premier appel, `exigerCle` répond sans appeler `next()` : le gestionnaire n'est jamais exécuté. Express fonctionne sur ce principe, avec en plus la correspondance des chemins et la gestion des erreurs.

> Un middleware doit **soit répondre, soit appeler `next()`**. S'il ne fait ni l'un ni l'autre, la requête reste bloquée et le client attend jusqu'à l'expiration du délai.

## Enregistrer un middleware

```js
import express from "express";

const app = express();

// 1. Pour toutes les requêtes
app.use((req, res, next) => {
  req.debut = Date.now();
  next();
});

// 2. Pour les chemins qui commencent par /api
app.use("/api", (req, res, next) => {
  res.set("Cache-Control", "no-store");
  next();
});

// 3. Pour une seule route : on le passe avant le gestionnaire
function exigerJson(req, res, next) {
  if (!req.is("application/json")) {
    return res.status(415).json({ erreur: "Content-Type application/json attendu" });
  }
  next();
}

app.post("/api/messages", exigerJson, express.json(), (req, res) => {
  res.status(201).json({ recu: req.body });
});

app.listen(3000);
```

- `app.use(fonction)` : toutes les requêtes ;
- `app.use("/api", fonction)` : les requêtes dont le chemin commence par `/api` ;
- `app.post(chemin, mw1, mw2, gestionnaire)` : une liste de middleware propre à une route ;
- `req.is("application/json")` teste le `Content-Type` de la requête.

## L'ordre compte

Express exécute les middleware **dans l'ordre où ils sont enregistrés**. Conséquences pratiques :

1. les middleware généraux (journalisation, sécurité, `express.json()`) se placent **en haut**, avant les routes ;
2. un middleware enregistré **après** une route qui répond ne sera jamais exécuté pour cette route ;
3. le gestionnaire « 404 » et le gestionnaire d'erreurs se placent **tout en bas** (leçon suivante).

## Les middleware intégrés

| Middleware | Rôle |
|---|---|
| `express.json()` | lit un corps JSON et le place dans `req.body` |
| `express.urlencoded()` | lit un corps de formulaire HTML classique |
| `express.static("public")` | sert les fichiers d'un dossier (HTML, CSS, images) |

`express.json()` ne lit que les requêtes dont le `Content-Type` est JSON. Sa taille maximale par défaut est de 100 ko ; on la règle avec l'option `limit` : `express.json({ limit: "10kb" })`. Une API qui reçoit de petits objets n'a aucune raison d'accepter des corps de plusieurs mégaoctets.

Avec Express 5, si aucun corps n'a été lu, `req.body` vaut `undefined` : écrivez `req.body ?? {}` avant de déstructurer.

## Écrire un journal des requêtes

Un middleware de journalisation affiche la méthode, le chemin, le statut et la durée de chaque requête. Le statut n'est connu qu'une fois la réponse envoyée : on écoute l'événement **`finish`** de `res` (qui est un `EventEmitter`, comme au module 2) :

```js
// middleware/journal.js
export function journal(req, res, next) {
  const debut = process.hrtime.bigint();
  res.on("finish", () => {
    const ms = Number(process.hrtime.bigint() - debut) / 1e6;
    console.log(`${req.method} ${req.originalUrl} ${res.statusCode} ${ms.toFixed(1)} ms`);
  });
  next();
}
```

```js
// app.js
import express from "express";
import { journal } from "./middleware/journal.js";

const app = express();
app.use(journal);
app.use(express.json({ limit: "10kb" }));

app.get("/api/sante", (req, res) => res.json({ statut: "ok" }));

app.listen(3000);
```

`req.originalUrl` conserve l'URL complète, même à l'intérieur d'un routeur monté sous un préfixe (où `req.url` est raccourci).

> Ne journalisez jamais les corps de requête ou les en-têtes `Authorization` tels quels : ils peuvent contenir des mots de passe ou des jetons.

## Un middleware paramétrable

Une fonction qui **renvoie** un middleware permet de le configurer :

```js
// middleware/exiger-champs.js
export function exigerChamps(...champs) {
  return (req, res, next) => {
    const corps = req.body ?? {};
    const manquants = champs.filter((c) => corps[c] === undefined);
    if (manquants.length > 0) {
      return res.status(400).json({ erreur: "Champs manquants", champs: manquants });
    }
    next();
  };
}

// Utilisation :
// app.post("/api/contacts", exigerChamps("nom", "email"), creerContact);
```

C'est le même schéma que `express.json({ limit: "10kb" })` : on appelle une fonction de configuration qui fabrique le middleware.

## Middleware de la communauté

De nombreux paquets fournissent des middleware prêts à l'emploi. Les plus connus :

- **helmet** : ajoute des en-têtes de sécurité HTTP ;
- **cors** : gère les en-têtes CORS pour autoriser certains domaines ;
- **morgan** : journalisation des requêtes ;
- **express-rate-limit** : limite le nombre de requêtes par client.

Appliquez les conseils de la leçon sur npm : vérifiez qu'un paquet est maintenu avant de l'adopter, et consultez sa documentation pour la configuration à jour.

## À retenir

- Un middleware `(req, res, next)` enrichit la requête, répond, ou appelle `next()` — jamais rien.
- `app.use(mw)`, `app.use("/prefixe", mw)` ou `app.verbe(chemin, mw1, mw2, gestionnaire)`.
- Ordre d'enregistrement = ordre d'exécution : middleware généraux en haut, 404 et erreurs en bas.
- `express.json({ limit })` remplit `req.body` ; `req.body` vaut `undefined` sans corps JSON.
- `res.on("finish")` pour journaliser après la réponse ; jamais de secret dans les journaux.

## Exercices

### Exercice 1 — Ordre d'exécution

Avec la fonction `executer` de la leçon, prédisez puis vérifiez l'affichage de la chaîne `[a, b, c]` où `a` affiche « A avant », appelle `next()`, puis affiche « A après » ; `b` affiche « B » et appelle `next()` ; `c` affiche « C » et répond.

```solution-js
function executer(chaine, req) {
  const res = { json(d) { this.envoye = d; } };
  let i = 0;
  function next() {
    const mw = chaine[i++];
    if (mw) mw(req, res, next);
  }
  next();
  return res.envoye;
}

const a = (req, res, next) => { console.log("A avant"); next(); console.log("A après"); };
const b = (req, res, next) => { console.log("B"); next(); };
const c = (req, res) => { console.log("C"); res.json({ ok: true }); };

console.log(executer([a, b, c], {}));
```

```text
A avant
B
C
A après
{ ok: true }
```

`next()` appelle le middleware suivant **et revient** ensuite : le code placé après `next()` s'exécute une fois la suite de la chaîne terminée.

### Exercice 2 — Mode maintenance

Écrivez un middleware `maintenance(active)` qui, s'il est activé, répond `503` avec `{ "erreur": "Service en maintenance" }` à toutes les requêtes, sauf `GET /api/sante`.

```solution-js
export function maintenance(active) {
  return (req, res, next) => {
    if (!active) return next();
    if (req.method === "GET" && req.path === "/api/sante") return next();
    res.status(503).set("Retry-After", "600").json({ erreur: "Service en maintenance" });
  };
}

// app.use(maintenance(process.env.MAINTENANCE === "1"));  // à enregistrer avant les routes
```

L'en-tête `Retry-After` indique au client dans combien de secondes réessayer.

### Exercice 3 — Trouvez l'erreur

Ce middleware est enregistré avant toutes les routes, mais plus aucune requête n'aboutit. Pourquoi ? `app.use((req, res, next) => { console.log(req.method, req.url); });`

```solution-text
Le middleware n'appelle pas next() et n'envoie aucune réponse : la chaîne s'arrête là et chaque client attend
jusqu'à expiration du délai. Correction :
app.use((req, res, next) => { console.log(req.method, req.url); next(); });
```
"""

M4_L3 = r"""
## Ne jamais faire confiance aux données reçues

Tout ce qui arrive dans `req.body`, `req.params`, `req.query` et les en-têtes est contrôlé par le client. Un client malveillant (ou simplement bogué) peut envoyer un titre de 10 Mo, un nombre à la place d'un texte, un tableau à la place d'un objet, des champs inattendus… La **validation** côté serveur est donc obligatoire, même si l'interface web vérifie déjà le formulaire : la vérification du navigateur se contourne en une commande curl.

Bien valider, c'est :

- vérifier le **type** de chaque champ ;
- vérifier les **contraintes** (longueur, plage de valeurs, format) ;
- refuser ou ignorer les **champs inconnus** et ne recopier que les champs attendus (*liste blanche*) ;
- **normaliser** les valeurs acceptées (supprimer les espaces superflus…) ;
- répondre **400** avec des messages utiles.

## Une fonction de validation testable

```js
const PRIORITES = ["basse", "normale", "haute"];

function validerTache(corps, { partiel = false } = {}) {
  if (typeof corps !== "object" || corps === null || Array.isArray(corps)) {
    return { erreurs: ["Le corps doit être un objet JSON"] };
  }
  const erreurs = [];
  const valeur = {};
  const connus = ["titre", "priorite", "faite"];

  for (const champ of Object.keys(corps)) {
    if (!connus.includes(champ)) erreurs.push(`${champ} : champ inconnu`);
  }

  if (!partiel || corps.titre !== undefined) {
    if (typeof corps.titre !== "string") erreurs.push("titre : texte obligatoire");
    else if (corps.titre.trim().length < 3 || corps.titre.length > 200) erreurs.push("titre : 3 à 200 caractères");
    else valeur.titre = corps.titre.trim();
  }
  if (corps.priorite !== undefined) {
    if (!PRIORITES.includes(corps.priorite)) erreurs.push(`priorite : ${PRIORITES.join(", ")}`);
    else valeur.priorite = corps.priorite;
  } else if (!partiel) {
    valeur.priorite = "normale";
  }
  if (corps.faite !== undefined) {
    if (typeof corps.faite !== "boolean") erreurs.push("faite : booléen attendu");
    else valeur.faite = corps.faite;
  }
  return erreurs.length ? { erreurs } : { valeur };
}

console.log(validerTache({ titre: "  Préparer la démo " }));
console.log(validerTache({ titre: 42, priorite: "urgente", role: "admin" }));
console.log(validerTache({ faite: true }, { partiel: true }));
console.log(validerTache(["pas", "un", "objet"]));
```

```text
{ valeur: { titre: 'Préparer la démo', priorite: 'normale' } }
{
  erreurs: [
    'role : champ inconnu',
    'titre : texte obligatoire',
    'priorite : basse, normale, haute'
  ]
}
{ valeur: { faite: true } }
{ erreurs: [ 'Le corps doit être un objet JSON' ] }
```

La fonction renvoie soit `{ valeur }` (des données **propres**, normalisées, limitées aux champs connus), soit `{ erreurs }`. Le reste du programme n'utilise que `valeur`, jamais `req.body` directement.

> Pour des schémas plus riches, des bibliothèques comme **zod**, **joi** ou **express-validator** décrivent les règles de façon déclarative. Le principe reste le même : un schéma, des données brutes en entrée, des données sûres ou des erreurs en sortie.

## Des erreurs qui portent leur code HTTP

Plutôt que de répondre dans chaque route, on **lève** une erreur qui contient le code de statut, et un seul endroit se charge de la transformer en réponse :

```js
class ErreurHttp extends Error {
  constructor(statut, message, details) {
    super(message);
    this.name = "ErreurHttp";
    this.statut = statut;
    this.details = details;
  }
}

const introuvable = (ressource) => new ErreurHttp(404, `${ressource} introuvable`);

try {
  throw introuvable("Tâche");
} catch (err) {
  console.log(err instanceof ErreurHttp, err instanceof Error);
  console.log(err.statut, err.message);
}
```

```text
true true
404 Tâche introuvable
```

## Le middleware de gestion des erreurs

Dans Express, un middleware à **quatre paramètres** `(err, req, res, next)` est un **gestionnaire d'erreurs**. Express l'appelle quand :

- une route lève une exception (`throw`) ;
- une route `async` renvoie une promesse rejetée (géré automatiquement **depuis Express 5** ; avec Express 4, il fallait un `try` / `catch` et `next(err)`) ;
- un middleware appelle `next(err)` avec une erreur ;
- `express.json()` reçoit un JSON mal formé ou trop gros.

Voici une application complète qui combine validation, erreurs HTTP, route 404 et gestionnaire d'erreurs :

```js
// app.js
import express from "express";

class ErreurHttp extends Error {
  constructor(statut, message, details) {
    super(message);
    this.statut = statut;
    this.details = details;
  }
}

function validerTache(corps) {
  if (typeof corps !== "object" || corps === null || Array.isArray(corps)) {
    return { erreurs: ["Le corps doit être un objet JSON"] };
  }
  if (typeof corps.titre !== "string" || corps.titre.trim().length < 3) {
    return { erreurs: ["titre : au moins 3 caractères"] };
  }
  return { valeur: { titre: corps.titre.trim().slice(0, 200) } };
}

// Fabrique un middleware de validation à partir d'une fonction de validation
function valider(fonction) {
  return (req, res, next) => {
    const { valeur, erreurs } = fonction(req.body);
    if (erreurs) return next(new ErreurHttp(400, "Données invalides", erreurs));
    req.valide = valeur;
    next();
  };
}

const app = express();
app.use(express.json({ limit: "10kb" }));

const taches = new Map();
let prochainId = 1;

app.post("/api/taches", valider(validerTache), (req, res) => {
  const tache = { id: prochainId++, ...req.valide, faite: false };
  taches.set(tache.id, tache);
  res.status(201).location(`/api/taches/${tache.id}`).json(tache);
});

app.get("/api/taches/:id", async (req, res) => {
  const tache = taches.get(Number(req.params.id));
  if (!tache) throw new ErreurHttp(404, "Tâche introuvable"); // transmis au gestionnaire d'erreurs
  res.json(tache);
});

// 404 : aucune route n'a répondu (à placer après toutes les routes)
app.use((req, res) => {
  res.status(404).json({ erreur: `Aucune route pour ${req.method} ${req.path}` });
});

// Gestionnaire d'erreurs : quatre paramètres, tout en bas
app.use((err, req, res, next) => {
  if (res.headersSent) return next(err);

  if (err.type === "entity.parse.failed") {
    return res.status(400).json({ erreur: "JSON invalide" });
  }
  const statut = err.statut ?? err.status ?? 500;
  if (statut >= 500) {
    console.error(err); // détail complet dans le journal du serveur
    return res.status(500).json({ erreur: "Erreur interne du serveur" });
  }
  res.status(statut).json({ erreur: err.message, ...(err.details && { details: err.details }) });
});

app.listen(3000, () => console.log("http://localhost:3000"));
```

Comportement attendu de cette application :

| Requête | Réponse |
|---|---|
| `POST /api/taches` avec `{"titre":"Réviser"}` | `201` + la tâche |
| `POST /api/taches` avec `{"titre":"ab"}` | `400` `{"erreur":"Données invalides","details":["titre : au moins 3 caractères"]}` |
| `POST /api/taches` avec `{titre:` (JSON cassé) | `400` `{"erreur":"JSON invalide"}` |
| `GET /api/taches/99` | `404` `{"erreur":"Tâche introuvable"}` |
| `GET /api/inconnu` | `404` `{"erreur":"Aucune route pour GET /api/inconnu"}` |
| bogue dans une route | `500` `{"erreur":"Erreur interne du serveur"}` |

Points clés :

- le gestionnaire d'erreurs doit avoir **exactement quatre paramètres**, même si `next` n'est pas utilisé : c'est ainsi qu'Express le reconnaît ;
- `express.json()` marque ses erreurs avec `err.type` (`"entity.parse.failed"` pour un JSON invalide) et un `err.status` (400, ou 413 pour un corps trop gros) ;
- `res.headersSent` : si la réponse a déjà commencé, on laisse Express fermer la connexion ;
- **ne renvoyez jamais la pile d'appels ni le message d'une erreur 500** au client : ils révèlent des détails internes (chemins, requêtes, versions) utiles à un attaquant.

## Erreurs dans le code asynchrone

Avec Express 5, une promesse rejetée dans un gestionnaire `async` arrive au gestionnaire d'erreurs. Mais une erreur levée **dans un rappel** (un `setTimeout`, une fonction à rappel de l'ancien style) échappe à Express et peut arrêter le processus. Restez en `async` / `await` de bout en bout.

En dernier recours, un processus Node.js qui rencontre une erreur imprévue est dans un état incertain : la bonne pratique est de **journaliser puis redémarrer** le processus (un gestionnaire de processus ou l'hébergeur s'en charge), plutôt que de continuer comme si de rien n'était.

## À retenir

- Validez type, contraintes et champs autorisés ; n'utilisez que les données validées, jamais `req.body` brut.
- Une classe `ErreurHttp` porte le code de statut ; on la lève (`throw`) ou on la passe à `next(err)`.
- Route 404 après toutes les routes, gestionnaire d'erreurs `(err, req, res, next)` tout en bas.
- Express 5 transmet automatiquement les rejets des gestionnaires `async`.
- 500 : journal détaillé côté serveur, message générique côté client.

## Exercices

### Exercice 1 — Valider une inscription

Écrivez `validerInscription(corps)` qui exige un `email` contenant un `@` et un point après, et un `motDePasse` d'au moins 12 caractères. L'email est normalisé (espaces retirés, minuscules). Testez avec un corps correct et un corps incorrect.

```solution-js
function validerInscription(corps) {
  const erreurs = [];
  const email = typeof corps?.email === "string" ? corps.email.trim().toLowerCase() : "";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) erreurs.push("email invalide");
  if (typeof corps?.motDePasse !== "string" || corps.motDePasse.length < 12) {
    erreurs.push("motDePasse : 12 caractères minimum");
  }
  return erreurs.length ? { erreurs } : { valeur: { email, motDePasse: corps.motDePasse } };
}

console.log(validerInscription({ email: " Amina@Exemple.fr ", motDePasse: "une phrase longue" }).valeur.email);
console.log(validerInscription({ email: "amina@", motDePasse: "court" }));
```

```text
amina@exemple.fr
{ erreurs: [ 'email invalide', 'motDePasse : 12 caractères minimum' ] }
```

Une expression régulière simple suffit pour détecter les fautes de frappe ; la seule preuve qu'une adresse existe reste l'envoi d'un email de confirmation.

### Exercice 2 — Associer erreurs et réponses

Écrivez `versReponse(err)` (la logique du gestionnaire d'erreurs, sans Express) qui renvoie `{ statut, corps }` : `ErreurHttp` → son statut et son message ; erreur d'analyse JSON (`type === "entity.parse.failed"`) → 400 ; toute autre erreur → 500 avec un message générique.

```solution-js
class ErreurHttp extends Error {
  constructor(statut, message) {
    super(message);
    this.statut = statut;
  }
}

function versReponse(err) {
  if (err.type === "entity.parse.failed") return { statut: 400, corps: { erreur: "JSON invalide" } };
  if (err instanceof ErreurHttp && err.statut < 500) return { statut: err.statut, corps: { erreur: err.message } };
  return { statut: 500, corps: { erreur: "Erreur interne du serveur" } };
}

const erreurJson = Object.assign(new SyntaxError("Unexpected token"), { type: "entity.parse.failed" });
console.log(versReponse(new ErreurHttp(404, "Tâche introuvable")));
console.log(versReponse(erreurJson));
console.log(versReponse(new TypeError("Cannot read properties of undefined")));
```

```text
{ statut: 404, corps: { erreur: 'Tâche introuvable' } }
{ statut: 400, corps: { erreur: 'JSON invalide' } }
{ statut: 500, corps: { erreur: 'Erreur interne du serveur' } }
```

### Exercice 3 — Où placer quoi ?

Remettez dans l'ordre les lignes d'une application Express : (a) `app.use((err, req, res, next) => …)` ; (b) `app.use(express.json())` ; (c) `app.get("/api/taches", …)` ; (d) `app.use((req, res) => res.status(404)…)` ; (e) `app.use(journal)`.

```solution-text
(e) journal, (b) express.json(), (c) les routes, (d) le gestionnaire 404, (a) le gestionnaire d'erreurs.
Les middleware généraux d'abord, puis les routes ; la 404 ne doit répondre que si aucune route n'a répondu ;
le gestionnaire d'erreurs reçoit les erreurs de tout ce qui précède.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Sécurité et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi des variables d'environnement ?

Une application ne tourne pas toujours au même endroit : sur votre poste, sur un serveur de test, en production. Le **port**, l'adresse de la base de données, les **clés secrètes** changent d'un environnement à l'autre. Les écrire dans le code pose deux problèmes :

1. il faudrait modifier le code pour chaque environnement ;
2. les **secrets** se retrouveraient dans le dépôt Git, visibles de toute personne ayant accès au code, et dans tout son historique.

La solution standard : lire la configuration dans les **variables d'environnement**, des paires `NOM=valeur` fournies au processus par le système ou l'hébergeur. Dans Node.js, elles sont dans `process.env`.

## Lire `process.env`

```bash
PORT=8080 NODE_ENV=production node app.js
```

Cette syntaxe (Linux, macOS) définit des variables pour une seule commande. Sous Windows PowerShell : `$env:PORT=8080; node app.js`. Chez un hébergeur, on les définit dans l'interface ou le fichier de configuration du service.

Deux pièges à connaître : les valeurs sont **toujours des chaînes**, et une variable absente vaut `undefined`.

```js
process.env.SMK_DEMO_PORT = "8080";      // simulation d'une variable définie à l'extérieur

console.log(typeof process.env.SMK_DEMO_PORT);
console.log(process.env.SMK_DEMO_PORT + 1);
console.log(Number(process.env.SMK_DEMO_PORT) + 1);
console.log(process.env.SMK_VARIABLE_ABSENTE);
console.log(process.env.SMK_VARIABLE_ABSENTE ?? "valeur par défaut");

process.env.SMK_DEMO_ACTIF = false;
console.log(process.env.SMK_DEMO_ACTIF === "false", Boolean(process.env.SMK_DEMO_ACTIF));
```

```text
string
80801
8081
undefined
valeur par défaut
true true
```

La dernière ligne montre un piège classique : une valeur affectée est convertie en chaîne, et la chaîne `"false"` est **vraie** dans une condition. Comparez toujours explicitement : `process.env.MAINTENANCE === "1"`.

## Centraliser et valider la configuration

Plutôt que de lire `process.env` un peu partout, créez **un seul module** de configuration qui lit, convertit et **valide** toutes les variables au démarrage. Si une variable obligatoire manque, le programme doit s'arrêter **immédiatement** avec un message clair (*fail fast*), plutôt que planter plus tard sur la première requête.

```js
function lireConfig(env) {
  const erreurs = [];

  const port = Number(env.PORT ?? "3000");
  if (!Number.isInteger(port) || port < 1 || port > 65535) {
    erreurs.push("PORT doit être un entier entre 1 et 65535");
  }

  const cleApi = env.API_KEY ?? "";
  if (cleApi.length < 32) erreurs.push("API_KEY manquante ou trop courte (32 caractères minimum)");

  const environnement = env.NODE_ENV ?? "development";
  if (!["development", "test", "production"].includes(environnement)) {
    erreurs.push("NODE_ENV doit valoir development, test ou production");
  }

  if (erreurs.length > 0) {
    throw new Error(`Configuration invalide :\n- ${erreurs.join("\n- ")}`);
  }
  return Object.freeze({ port, cleApi, environnement, production: environnement === "production" });
}

const config = lireConfig({ PORT: "8080", API_KEY: "a".repeat(40), NODE_ENV: "production" });
console.log(config.port, config.production, `${config.cleApi.slice(0, 4)}…`);

try {
  lireConfig({ PORT: "quatre-vingt" });
} catch (err) {
  console.log(err.message);
}
```

```text
8080 true aaaa…
Configuration invalide :
- PORT doit être un entier entre 1 et 65535
- API_KEY manquante ou trop courte (32 caractères minimum)
```

Dans l'application, on appelle `lireConfig(process.env)` une seule fois, au démarrage. La fonction reçoit l'environnement en **paramètre** : elle se teste facilement avec des objets de test, comme ci-dessus. `Object.freeze` empêche de modifier la configuration par erreur ensuite.

## Les fichiers `.env`

En développement, retaper les variables à chaque lancement est fastidieux. On les écrit dans un fichier **`.env`** à la racine du projet :

```bash
# .env — NE PAS VERSIONNER
PORT=3000
NODE_ENV=development
API_KEY=remplacez-par-une-valeur-aleatoire-de-64-caracteres
```

Les versions récentes de Node.js savent charger ce fichier sans dépendance :

- en ligne de commande : `node --env-file=.env app.js` (pratique dans un script npm : `"dev": "node --watch --env-file=.env src/server.js"`) ;
- dans le code : `process.loadEnvFile(".env")`.

Longtemps, on utilisait pour cela le paquet **dotenv**, que vous croiserez dans de nombreux projets.

```js
import { mkdtemp, writeFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

const dossier = await mkdtemp(path.join(tmpdir(), "env-"));
const fichier = path.join(dossier, ".env");
try {
  await writeFile(fichier, [
    "# Configuration de démonstration",
    "SMK_APP_NOM=api-taches",
    "SMK_APP_PORT=4000",
    'SMK_APP_MESSAGE="Bonjour, le monde"',
  ].join("\n"));

  process.loadEnvFile(fichier);
  console.log(process.env.SMK_APP_NOM);
  console.log(Number(process.env.SMK_APP_PORT) + 1);
  console.log(process.env.SMK_APP_MESSAGE);
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
api-taches
4001
Bonjour, le monde
```

Les lignes commençant par `#` sont des commentaires, et les guillemets permettent d'inclure des espaces ou des virgules.

## Protéger les secrets

Un **secret** (clé d'API, mot de passe de base de données, clé de signature de jetons) donne accès à des données ou à des services. Les règles :

- **`.env` dans `.gitignore`**, dès la création du projet. Versionnez à la place un **`.env.example`** qui liste les variables attendues avec des valeurs factices ;
- un secret **différent par environnement** : la clé de développement ne doit jamais ouvrir la production ;
- des secrets **longs et aléatoires**, générés par un générateur sûr, jamais inventés à la main ;
- jamais de secret dans les **journaux**, les messages d'erreur ou le code envoyé au navigateur ;
- un secret qui a fuité (poussé sur Git, affiché dans un journal) doit être **révoqué et remplacé** : le supprimer du dépôt ne suffit pas, il reste dans l'historique et a pu être copié.

Pour générer un secret, utilisez `node:crypto` :

```js
import { randomBytes } from "node:crypto";

const secret = randomBytes(32).toString("hex");
console.log(secret.length);
console.log(/^[0-9a-f]+$/.test(secret));
console.log(secret === randomBytes(32).toString("hex"));
```

```text
64
true
false
```

32 octets aléatoires donnent 64 caractères hexadécimaux, différents à chaque appel. En ligne de commande : `node -e "console.log(require('node:crypto').randomBytes(32).toString('hex'))"`.

> `Math.random()` n'est **pas** adapté aux secrets : ses valeurs sont prévisibles. Utilisez toujours `node:crypto`.

## `NODE_ENV`

Par convention, `NODE_ENV=production` signale l'environnement de production. Beaucoup de bibliothèques s'en servent (Express, par exemple, y ajuste certains comportements, comme le niveau de détail des erreurs par défaut). Votre code peut l'utiliser pour, par exemple, activer des journaux plus détaillés en développement. Mais n'en faites pas un interrupteur de sécurité : la validation et l'authentification doivent être actives **partout**.

## À retenir

- La configuration et les secrets viennent des variables d'environnement, jamais du code.
- `process.env` : des chaînes ou `undefined` ; convertissez et comparez explicitement (`=== "1"`).
- Un module de configuration unique, validé au démarrage, qui arrête le programme si une valeur manque.
- `.env` en développement (`node --env-file=.env` ou `process.loadEnvFile`), jamais versionné ; `.env.example` versionné.
- Secrets aléatoires (`randomBytes`), un par environnement, absents des journaux, remplacés en cas de fuite.

## Exercices

### Exercice 1 — Variable booléenne

Écrivez `lireBooleen(valeur, defaut)` qui renvoie `true` pour `"1"`, `"true"`, `"oui"`, `false` pour `"0"`, `"false"`, `"non"`, la valeur par défaut si la variable est absente, et lève une erreur sinon.

```solution-js
function lireBooleen(valeur, defaut) {
  if (valeur === undefined) return defaut;
  const v = valeur.trim().toLowerCase();
  if (["1", "true", "oui"].includes(v)) return true;
  if (["0", "false", "non"].includes(v)) return false;
  throw new Error(`Valeur booléenne invalide : ${valeur}`);
}

console.log(lireBooleen("TRUE", false));
console.log(lireBooleen("0", true));
console.log(lireBooleen(undefined, true));
try {
  lireBooleen("peut-être", false);
} catch (err) {
  console.log(err.message);
}
```

```text
true
false
true
Valeur booléenne invalide : peut-être
```

### Exercice 2 — Masquer un secret

Écrivez `masquer(secret)` qui n'affiche que les 4 premiers caractères suivis de `***`, et `***` seul si le secret fait moins de 12 caractères (trop court pour en montrer une partie).

```solution-js
function masquer(secret) {
  if (typeof secret !== "string" || secret.length < 12) return "***";
  return `${secret.slice(0, 4)}***`;
}

console.log(masquer("sk_test_51abcdefghijklmnop"));
console.log(masquer("court"));
console.log(masquer(undefined));
```

```text
sk_t***
***
***
```

### Exercice 3 — Un fichier `.env.example`

Rédigez le fichier `.env.example` d'une API qui a besoin d'un port, d'une URL de base de données et d'une clé de signature de jetons. Que contient-il, et qu'est-ce qui le distingue de `.env` ?

```solution-text
# .env.example — copiez ce fichier en .env et remplacez les valeurs
PORT=3000
NODE_ENV=development
DATABASE_URL=postgres://utilisateur:motdepasse@localhost:5432/ma_base
JWT_SECRET=remplacez-par-64-caracteres-aleatoires

Il liste toutes les variables attendues avec des valeurs factices et il est versionné, pour que chaque
développeur sache quoi configurer. Le fichier .env contient les vraies valeurs, propres à chaque poste ou
serveur, et figure dans .gitignore.
```
"""

M5_L2 = r"""
## Le principe : toute entrée est hostile

Une API publique reçoit des requêtes de n'importe qui. La plupart des failles des applications web viennent d'une même erreur : **utiliser une donnée du client sans la vérifier**. Sont concernés : le corps, les paramètres de chemin et de requête, les en-têtes, les cookies, les noms de fichiers envoyés.

Cette leçon traite deux sujets : **valider les entrées** pour qu'elles ne détournent pas votre code, puis **authentifier** les utilisateurs pour savoir qui fait quoi.

## Liste blanche : l'affectation de masse

Recopier tout le corps de la requête dans un objet stocké est dangereux : le client peut ajouter des champs qu'il ne devrait pas contrôler. C'est l'**affectation de masse** (*mass assignment*).

```js
const utilisateur = { id: 7, nom: "Lucas", role: "etudiant" };
const corpsRecu = { nom: "Lucas Martin", role: "admin" }; // envoyé par le client

// Dangereux : tout est recopié
const piege = { ...utilisateur, ...corpsRecu };
console.log(piege.role);

// Sûr : seuls les champs autorisés sont recopiés
const MODIFIABLES = ["nom"];
const propre = Object.fromEntries(
  Object.entries(corpsRecu).filter(([champ]) => MODIFIABLES.includes(champ)),
);
console.log({ ...utilisateur, ...propre });
```

```text
admin
{ id: 7, nom: 'Lucas Martin', role: 'etudiant' }
```

Avec la liste blanche (`MODIFIABLES`), l'utilisateur peut changer son nom mais pas s'attribuer le rôle d'administrateur. Combinez-la avec la validation de type du module 4.

## Limiter les tailles

Chaque entrée doit avoir une **taille maximale** : corps de requête (`express.json({ limit: "10kb" })`), longueur des chaînes, nombre d'éléments d'un tableau, taille de page d'une liste. Sans limite, un seul client peut épuiser la mémoire ou le temps de calcul du serveur (déni de service).

## La traversée de chemin

Si un nom de fichier fourni par le client sert à construire un chemin, un nom comme `../../etc/passwd` permet de **sortir** du dossier prévu (*path traversal*). `path.join` ne protège pas : il se contente de normaliser. Il faut vérifier que le chemin final reste dans le dossier autorisé :

```js
import path from "node:path";

const DOSSIER = "/srv/app/fichiers";

function cheminSur(nom) {
  const complet = path.resolve(DOSSIER, nom);
  if (!complet.startsWith(DOSSIER + path.sep)) {
    throw new Error("Chemin interdit");
  }
  return complet;
}

console.log(path.join(DOSSIER, "../../../etc/passwd")); // ce que ferait un code naïf
for (const nom of ["rapport.pdf", "factures/2026.pdf", "../../../etc/passwd", "/etc/passwd"]) {
  try {
    console.log(`OK     ${cheminSur(nom)}`);
  } catch (err) {
    console.log(`REFUS  ${nom} (${err.message})`);
  }
}
```

```text
/etc/passwd
OK     /srv/app/fichiers/rapport.pdf
OK     /srv/app/fichiers/factures/2026.pdf
REFUS  ../../../etc/passwd (Chemin interdit)
REFUS  /etc/passwd (Chemin interdit)
```

`path.resolve` calcule le chemin absolu final (un nom absolu comme `/etc/passwd` remplace même le dossier de base) ; on vérifie ensuite qu'il commence par le dossier autorisé suivi d'un séparateur. Encore mieux, quand c'est possible : n'utilisez pas de nom fourni par le client, mais un identifiant que vous associez vous-même au fichier.

## Les injections

Le même principe vaut pour toute donnée insérée dans un **langage interprété** : SQL, commandes système, HTML.

- **SQL** : n'assemblez jamais une requête par concaténation (`"… WHERE email = '" + email + "'"`). Utilisez les **requêtes paramétrées** de votre bibliothèque de base de données, où les valeurs sont envoyées séparément de la requête :

```sql
-- La valeur de $1 est transmise à part : elle ne peut pas modifier la requête.
SELECT id, nom FROM utilisateurs WHERE email = $1;
```

- **Commandes système** : évitez de passer une saisie à `child_process.exec`, qui passe par un interpréteur de commandes ; si c'est indispensable, préférez `execFile` avec une liste d'arguments, et validez-les.
- **HTML** : une API JSON n'insère pas de HTML, mais l'interface qui affiche les données doit les échapper (par exemple avec `textContent` plutôt qu'`innerHTML`).

## Authentification et autorisation

Deux notions à ne pas confondre :

| | Question | Code en cas d'échec |
|---|---|---|
| **Authentification** | *Qui êtes-vous ?* (identité prouvée par un mot de passe, un jeton…) | `401 Unauthorized` |
| **Autorisation** | *Avez-vous le droit de faire cela ?* (rôle, propriétaire de la ressource) | `403 Forbidden` |

Un étudiant connecté (authentifié) qui tente de supprimer le compte d'un autre utilisateur reçoit un **403** : on sait qui il est, mais il n'en a pas le droit. Vérifiez l'autorisation **à chaque requête**, côté serveur, y compris la propriété des ressources (`tache.proprietaireId === req.utilisateur.id`).

## Stocker des mots de passe

Un mot de passe ne se stocke **jamais en clair**, ni chiffré de façon réversible : on stocke une **empreinte** calculée par une fonction de hachage **lente** et **salée**. Le **sel** est une valeur aléatoire propre à chaque utilisateur : deux mots de passe identiques donnent des empreintes différentes, ce qui empêche les attaques par tables précalculées. `node:crypto` fournit **scrypt**, conçue pour cet usage :

```js
import { scrypt, randomBytes, timingSafeEqual } from "node:crypto";
import { promisify } from "node:util";

const scryptAsync = promisify(scrypt);

async function hacherMotDePasse(motDePasse) {
  const sel = randomBytes(16);
  const empreinte = await scryptAsync(motDePasse, sel, 64);
  return `${sel.toString("hex")}:${empreinte.toString("hex")}`;
}

async function verifierMotDePasse(motDePasse, stocke) {
  const [selHex, empreinteHex] = stocke.split(":");
  const attendue = Buffer.from(empreinteHex, "hex");
  const calculee = await scryptAsync(motDePasse, Buffer.from(selHex, "hex"), attendue.length);
  return timingSafeEqual(attendue, calculee);
}

const stocke = await hacherMotDePasse("cheval correct pile agrafe");
console.log(stocke.length);                                         // 32 (sel) + 1 + 128 (empreinte)
console.log(await verifierMotDePasse("cheval correct pile agrafe", stocke));
console.log(await verifierMotDePasse("cheval correct pile agrafé", stocke));
console.log(stocke === (await hacherMotDePasse("cheval correct pile agrafe")));
```

```text
161
true
false
false
```

- La dernière ligne le montre : le même mot de passe donne une empreinte différente à chaque hachage, grâce au sel.
- `timingSafeEqual` compare en un temps constant : une comparaison `===` s'arrête au premier caractère différent, ce qui peut laisser deviner la valeur attendue en mesurant les temps de réponse.
- Les bibliothèques **bcrypt** et **argon2** sont d'autres choix reconnus. N'inventez jamais votre propre algorithme.

À la connexion, répondez le même message (`Identifiants incorrects`) que l'email soit inconnu ou le mot de passe faux, pour ne pas révéler quels comptes existent, et **limitez le nombre de tentatives**.

## Les jetons d'authentification

Après une connexion réussie, le serveur remet au client un **jeton** (*token*) qu'il renverra à chaque requête, dans l'en-tête `Authorization: Bearer <jeton>`. Le serveur doit pouvoir vérifier que le jeton est authentique et non expiré. Une méthode courante : un jeton **signé** avec un secret du serveur (HMAC). Voici le principe, en version simplifiée :

```js
import { createHmac, timingSafeEqual } from "node:crypto";

const SECRET = "secret-de-demonstration-a-remplacer"; // en vrai : process.env.JWT_SECRET

const signer = (charge) => createHmac("sha256", SECRET).update(charge).digest();

function creerJeton(donnees) {
  const charge = Buffer.from(JSON.stringify(donnees)).toString("base64url");
  return `${charge}.${signer(charge).toString("base64url")}`;
}

function verifierJeton(jeton, maintenant = Date.now()) {
  const [charge, signature] = String(jeton).split(".");
  if (!charge || !signature) return null;
  const recue = Buffer.from(signature, "base64url");
  const attendue = signer(charge);
  if (recue.length !== attendue.length || !timingSafeEqual(recue, attendue)) return null;
  const donnees = JSON.parse(Buffer.from(charge, "base64url").toString("utf8"));
  return donnees.exp > maintenant ? donnees : null;
}

const maintenant = Date.UTC(2026, 0, 15);
const jeton = creerJeton({ sub: 42, role: "etudiant", exp: maintenant + 3600_000 });

console.log(verifierJeton(jeton, maintenant));

const [, signature] = jeton.split(".");
const falsifie = `${Buffer.from(JSON.stringify({ sub: 42, role: "admin", exp: maintenant + 3600_000 })).toString("base64url")}.${signature}`;
console.log(verifierJeton(falsifie, maintenant));
console.log(verifierJeton(jeton, maintenant + 2 * 3600_000));
```

```text
{ sub: 42, role: 'etudiant', exp: 1768438800000 }
null
null
```

- Le client peut **lire** la charge (elle est seulement encodée en base64url), mais pas la **modifier** sans invalider la signature : le jeton falsifié avec `role: "admin"` est refusé.
- Le jeton **expire** (`exp`) : un jeton volé ne sert que pendant une durée limitée.
- Ne placez **aucune donnée secrète** dans la charge.

Le format standard de ce type de jeton est le **JWT** (*JSON Web Token*). En production, utilisez une bibliothèque reconnue (par exemple **jose** ou **jsonwebtoken**) ou un service d'authentification, plutôt que ce code de démonstration.

## Un middleware d'authentification Express

```js
// middleware/auth.js
import { verifierJeton } from "../jetons.js";

export function exigerAuthentification(req, res, next) {
  const [type, jeton] = (req.get("authorization") ?? "").split(" ");
  if (type !== "Bearer" || !jeton) {
    return res.status(401).set("WWW-Authenticate", "Bearer").json({ erreur: "Authentification requise" });
  }
  const utilisateur = verifierJeton(jeton);
  if (!utilisateur) {
    return res.status(401).json({ erreur: "Jeton invalide ou expiré" });
  }
  req.utilisateur = utilisateur;
  next();
}

export function exigerRole(role) {
  return (req, res, next) => {
    if (req.utilisateur?.role !== role) {
      return res.status(403).json({ erreur: "Accès refusé" });
    }
    next();
  };
}

// Utilisation :
// app.use("/api", exigerAuthentification);
// app.delete("/api/utilisateurs/:id", exigerRole("admin"), supprimerUtilisateur);
```

## Les autres protections

- **HTTPS** obligatoire en production : sans chiffrement, mots de passe et jetons circulent en clair ;
- en-têtes de sécurité (paquet **helmet**) et **CORS** restreint aux domaines de confiance ;
- **limitation du débit** (*rate limiting*), en particulier sur la connexion ;
- dépendances à jour (`npm audit`) et messages d'erreur génériques (module 4).

## À retenir

- Toute entrée est hostile : type, taille et champs autorisés (liste blanche) sont vérifiés.
- Traversée de chemin : `path.resolve` puis vérification du préfixe ; injections : requêtes paramétrées.
- 401 = non authentifié, 403 = authentifié mais non autorisé ; vérifiez l'autorisation à chaque requête.
- Mots de passe : hachage lent et salé (scrypt, bcrypt, argon2), comparaison avec `timingSafeEqual`.
- Jetons signés, à durée limitée, transmis par `Authorization: Bearer` ; bibliothèque reconnue en production.

## Exercices

### Exercice 1 — Liste blanche réutilisable

Écrivez `choisir(objet, champs)` qui renvoie un nouvel objet ne contenant que les champs listés **et présents** dans l'objet. Testez-le avec `{ nom: "Amina", email: "amina@exemple.fr", estAdmin: true }` et les champs `["nom", "email", "ville"]`.

```solution-js
function choisir(objet, champs) {
  const resultat = {};
  for (const champ of champs) {
    if (Object.hasOwn(objet, champ)) resultat[champ] = objet[champ];
  }
  return resultat;
}

console.log(choisir({ nom: "Amina", email: "amina@exemple.fr", estAdmin: true }, ["nom", "email", "ville"]));
```

```text
{ nom: 'Amina', email: 'amina@exemple.fr' }
```

### Exercice 2 — 401 ou 403 ?

Indiquez le code adapté : (a) aucun en-tête `Authorization` ; (b) jeton expiré ; (c) un étudiant authentifié appelle une route réservée aux administrateurs ; (d) un utilisateur authentifié tente de modifier la tâche d'un autre utilisateur.

```solution-text
(a) 401 : le client n'est pas authentifié.
(b) 401 : le jeton ne prouve plus l'identité, il faut se reconnecter.
(c) 403 : l'identité est connue, mais le rôle ne donne pas ce droit.
(d) 403 (certaines API répondent 404 pour ne pas révéler l'existence de la ressource) : l'utilisateur
    est authentifié mais n'est pas propriétaire de la tâche.
```

### Exercice 3 — Comparer deux clés d'API

`timingSafeEqual` exige deux tampons de même longueur. Écrivez `clesEgales(recue, attendue)` qui compare deux chaînes en temps constant, quelle que soit leur longueur, en comparant leurs empreintes SHA-256.

```solution-js
import { createHash, timingSafeEqual } from "node:crypto";

function clesEgales(recue, attendue) {
  const a = createHash("sha256").update(String(recue)).digest();
  const b = createHash("sha256").update(String(attendue)).digest();
  return timingSafeEqual(a, b); // deux empreintes de 32 octets : longueurs toujours égales
}

const CLE = "cle-de-demonstration-0123456789abcdef";
console.log(clesEgales("cle-de-demonstration-0123456789abcdef", CLE));
console.log(clesEgales("courte", CLE));
console.log(clesEgales(undefined, CLE));
```

```text
true
false
false
```
"""

M5_L3 = r"""
## Le projet

Vous allez assembler toute la formation dans une **API de tâches** : Express (module 4), un **dépôt** dans un fichier JSON à écriture atomique (module 2), une **validation** stricte, une **authentification par clé d'API** (`Authorization: Bearer …`) et une **configuration** validée au démarrage (module 5), avec un arrêt propre (module 3).

Le contrat de l'API reprend celui du module 3 :

| Méthode et URL | Succès | Erreurs |
|---|---|---|
| `GET /api/sante` (publique) | `200 {"statut":"ok"}` | — |
| `GET /api/taches?faite=true` | `200` + tableau | `400`, `401` |
| `POST /api/taches` | `201` + tâche + `Location` | `400`, `401` |
| `GET /api/taches/:id` | `200` + tâche | `401`, `404` |
| `PATCH /api/taches/:id` | `200` + tâche modifiée | `400`, `401`, `404` |
| `DELETE /api/taches/:id` | `204` | `401`, `404` |

## Structure du projet

```text
api-taches/
├── .env.example
├── .gitignore          node_modules, .env, donnees/
├── package.json
└── src/
    ├── config.js       lecture et validation de la configuration
    ├── depot.js        stockage des tâches dans un fichier JSON
    ├── validation.js   règles de validation
    ├── auth.js         middleware d'authentification
    ├── app.js          application Express (routes, erreurs)
    └── server.js       point d'entrée : démarrage et arrêt
```

Séparer `app.js` (l'application) de `server.js` (le démarrage) permet de tester l'application sans ouvrir de port.

## Étape 1 — Le projet et la configuration

```bash
mkdir api-taches && cd api-taches
npm init -y
npm install express
```

```json
{
  "name": "api-taches",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js",
    "dev": "node --watch --env-file=.env src/server.js"
  },
  "dependencies": {
    "express": "^5.1.0"
  }
}
```

Le fichier `.env.example`, versionné, documente les variables (copiez-le en `.env` et remplacez la clé par une valeur générée avec `randomBytes`) :

```text
PORT=3000
NODE_ENV=development
API_KEY=remplacez-par-64-caracteres-aleatoires
FICHIER_DONNEES=donnees/taches.json
```

```js
// src/config.js
export function chargerConfig(env = process.env) {
  const erreurs = [];
  const port = Number(env.PORT ?? "3000");
  if (!Number.isInteger(port) || port < 1 || port > 65535) erreurs.push("PORT invalide");

  const cleApi = env.API_KEY ?? "";
  if (cleApi.length < 32) erreurs.push("API_KEY manquante ou trop courte (32 caractères minimum)");

  const fichierDonnees = env.FICHIER_DONNEES ?? "donnees/taches.json";

  if (erreurs.length > 0) throw new Error(`Configuration invalide : ${erreurs.join(" ; ")}`);
  return Object.freeze({ port, cleApi, fichierDonnees, production: env.NODE_ENV === "production" });
}
```

## Étape 2 — La validation

```js
// src/validation.js
const CHAMPS = ["titre", "faite"];

export function validerTache(corps, { partiel = false } = {}) {
  if (typeof corps !== "object" || corps === null || Array.isArray(corps)) {
    return { erreurs: ["Le corps doit être un objet JSON"] };
  }
  const erreurs = Object.keys(corps)
    .filter((champ) => !CHAMPS.includes(champ))
    .map((champ) => `${champ} : champ inconnu`);
  const valeur = {};

  if (!partiel || corps.titre !== undefined) {
    if (typeof corps.titre !== "string" || corps.titre.trim().length === 0) erreurs.push("titre : texte obligatoire");
    else if (corps.titre.trim().length > 200) erreurs.push("titre : 200 caractères maximum");
    else valeur.titre = corps.titre.trim();
  }
  if (corps.faite !== undefined) {
    if (typeof corps.faite !== "boolean") erreurs.push("faite : booléen attendu");
    else valeur.faite = corps.faite;
  }
  if (partiel && Object.keys(corps).length === 0) erreurs.push("aucun champ à modifier");

  return erreurs.length > 0 ? { erreurs } : { valeur };
}

export function validerFiltre(query) {
  if (query.faite === undefined) return { valeur: {} };
  if (query.faite !== "true" && query.faite !== "false") return { erreurs: ["faite : true ou false"] };
  return { valeur: { faite: query.faite === "true" } };
}
```

## Étape 3 — Le dépôt JSON

Le dépôt garde les tâches en mémoire et réécrit le fichier après chaque modification, avec **écriture atomique** (fichier temporaire puis renommage) et **mise en file** des écritures, pour que deux requêtes simultanées n'écrivent pas en même temps. Le bloc final est un essai rapide sur un fichier temporaire.

```js
// src/depot.js
import { mkdir, readFile, writeFile, rename } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

export async function ouvrirDepot(fichier) {
  let donnees = { prochainId: 1, taches: [] };
  try {
    donnees = JSON.parse(await readFile(fichier, "utf8"));
  } catch (err) {
    if (err.code !== "ENOENT") throw err; // fichier absent : on démarre à vide
  }

  let fileEcriture = Promise.resolve();
  function sauvegarder() {
    fileEcriture = fileEcriture.then(async () => {
      await mkdir(path.dirname(fichier), { recursive: true });
      const temporaire = `${fichier}.tmp`;
      await writeFile(temporaire, JSON.stringify(donnees, null, 2) + "\n", "utf8");
      await rename(temporaire, fichier);
    });
    return fileEcriture;
  }

  return {
    lister(filtre = {}) {
      return donnees.taches.filter((t) => filtre.faite === undefined || t.faite === filtre.faite);
    },
    lire(id) {
      return donnees.taches.find((t) => t.id === id) ?? null;
    },
    async creer({ titre, faite = false }) {
      const tache = { id: donnees.prochainId++, titre, faite, creeeLe: new Date().toISOString() };
      donnees.taches.push(tache);
      await sauvegarder();
      return tache;
    },
    async modifier(id, changements) {
      const tache = this.lire(id);
      if (!tache) return null;
      Object.assign(tache, changements); // changements déjà validés : titre et/ou faite uniquement
      await sauvegarder();
      return tache;
    },
    async supprimer(id) {
      const index = donnees.taches.findIndex((t) => t.id === id);
      if (index === -1) return false;
      donnees.taches.splice(index, 1);
      await sauvegarder();
      return true;
    },
  };
}

// Essai : uniquement quand ce fichier est lancé directement (node src/depot.js)
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const { mkdtemp, rm } = await import("node:fs/promises");
  const { tmpdir } = await import("node:os");
  const dossier = await mkdtemp(path.join(tmpdir(), "depot-"));
  const fichier = path.join(dossier, "donnees", "taches.json");
  try {
    const depot = await ouvrirDepot(fichier);
    await depot.creer({ titre: "Écrire la validation" });
    await depot.creer({ titre: "Écrire le dépôt" });
    await depot.modifier(1, { faite: true });
    console.log(depot.lister({ faite: false }).map((t) => t.titre));

    const relu = await ouvrirDepot(fichier); // nouvelle ouverture : les données ont bien été écrites
    console.log(relu.lister().map(({ id, titre, faite }) => ({ id, titre, faite })));
    console.log(await relu.supprimer(2), await relu.supprimer(2));
  } finally {
    await rm(dossier, { recursive: true, force: true });
  }
}
```

```text
[ 'Écrire le dépôt' ]
[
  { id: 1, titre: 'Écrire la validation', faite: true },
  { id: 2, titre: 'Écrire le dépôt', faite: false }
]
true false
```

`process.argv[1] === fileURLToPath(import.meta.url)` n'est vrai que si ce fichier est le script lancé par `node` : quand `app.js` l'importe, l'essai ne s'exécute pas.

> Un fichier JSON convient à un petit projet avec un seul processus serveur. Au-delà, passez à une base de données : seul `depot.js` changera, puisque lui seul sait comment les données sont stockées.

## Étape 4 — L'authentification

La clé `API_KEY` protège `/api/taches` ; on compare les empreintes SHA-256 en temps constant (leçon précédente) :

```js
// src/auth.js
import { createHash, timingSafeEqual } from "node:crypto";

const empreinte = (texte) => createHash("sha256").update(texte).digest();

export function exigerCleApi(cleAttendue) {
  const attendue = empreinte(cleAttendue);
  return (req, res, next) => {
    const [type, cle] = (req.get("authorization") ?? "").split(" ");
    if (type !== "Bearer" || !cle || !timingSafeEqual(empreinte(cle), attendue)) {
      return res.status(401).set("WWW-Authenticate", "Bearer").json({ erreur: "Authentification requise" });
    }
    next();
  };
}
```

Avec plusieurs utilisateurs, on passerait à des comptes (mots de passe hachés) et des jetons signés, avec un `proprietaireId` par tâche pour vérifier l'autorisation.

## Étape 5 — L'application Express

```js
// src/app.js
import express from "express";
import { validerTache, validerFiltre } from "./validation.js";
import { exigerCleApi } from "./auth.js";

class ErreurHttp extends Error {
  constructor(statut, message, details) {
    super(message);
    this.statut = statut;
    this.details = details;
  }
}

function lireId(req) {
  const id = Number(req.params.id);
  if (!Number.isInteger(id) || id < 1) throw new ErreurHttp(404, "Tâche introuvable");
  return id;
}

function verifier(resultat) {
  if (resultat.erreurs) throw new ErreurHttp(400, "Données invalides", resultat.erreurs);
  return resultat.valeur;
}

export function creerApp({ depot, cleApi }) {
  const app = express();
  app.disable("x-powered-by"); // ne pas annoncer la technologie utilisée
  app.use(express.json({ limit: "10kb" }));

  app.get("/api/sante", (req, res) => res.json({ statut: "ok" }));

  const taches = express.Router();
  taches.use(exigerCleApi(cleApi));

  taches.get("/", (req, res) => {
    res.json(depot.lister(verifier(validerFiltre(req.query))));
  });

  taches.post("/", async (req, res) => {
    const tache = await depot.creer(verifier(validerTache(req.body)));
    res.status(201).location(`/api/taches/${tache.id}`).json(tache);
  });

  taches.get("/:id", (req, res) => {
    const tache = depot.lire(lireId(req));
    if (!tache) throw new ErreurHttp(404, "Tâche introuvable");
    res.json(tache);
  });

  taches.patch("/:id", async (req, res) => {
    const id = lireId(req);
    const changements = verifier(validerTache(req.body, { partiel: true }));
    const tache = await depot.modifier(id, changements);
    if (!tache) throw new ErreurHttp(404, "Tâche introuvable");
    res.json(tache);
  });

  taches.delete("/:id", async (req, res) => {
    if (!(await depot.supprimer(lireId(req)))) throw new ErreurHttp(404, "Tâche introuvable");
    res.status(204).end();
  });

  app.use("/api/taches", taches);

  app.use((req, res) => {
    res.status(404).json({ erreur: "Ressource introuvable" });
  });

  app.use((err, req, res, next) => {
    if (res.headersSent) return next(err);
    if (err.type === "entity.parse.failed") return res.status(400).json({ erreur: "JSON invalide" });
    const statut = err.statut ?? err.status ?? 500;
    if (statut >= 500) {
      console.error(err);
      return res.status(500).json({ erreur: "Erreur interne du serveur" });
    }
    res.status(statut).json({ erreur: err.message, ...(err.details && { details: err.details }) });
  });

  return app;
}
```

Les routes contiennent peu de `if` : validation (400) et identifiant invalide (404) lèvent une `ErreurHttp`, et le gestionnaire d'erreurs centralise les réponses (Express 5 lui transmet les rejets des routes `async`).

## Étape 6 — Le point d'entrée

```js
// src/server.js
import { chargerConfig } from "./config.js";
import { ouvrirDepot } from "./depot.js";
import { creerApp } from "./app.js";

let config;
try {
  config = chargerConfig();
} catch (err) {
  console.error(err.message);
  process.exit(1); // arrêt immédiat : rien n'a encore démarré
}

const depot = await ouvrirDepot(config.fichierDonnees);
const app = creerApp({ depot, cleApi: config.cleApi });

const serveur = app.listen(config.port, () => {
  console.log(`API de tâches sur http://localhost:${config.port}`);
});

for (const signal of ["SIGINT", "SIGTERM"]) {
  process.on(signal, () => {
    console.log(`${signal} reçu, arrêt…`);
    serveur.close(() => process.exit(0));
  });
}
```

Ici, `process.exit(1)` est justifié : au démarrage, aucune requête n'est en cours.

## Étape 7 — Essayer l'API

```bash
cp .env.example .env     # puis remplacez API_KEY par une vraie valeur aléatoire
npm run dev
```

Dans un second terminal, après `CLE=<votre clé>` :

```bash
curl -s http://localhost:3000/api/sante
curl -s http://localhost:3000/api/taches
curl -s -X POST http://localhost:3000/api/taches -H "Authorization: Bearer $CLE" -H "Content-Type: application/json" -d '{"titre":"Déployer l API"}'
curl -s -X POST http://localhost:3000/api/taches -H "Authorization: Bearer $CLE" -H "Content-Type: application/json" -d '{"titre":"","role":"admin"}'
curl -s -X PATCH http://localhost:3000/api/taches/1 -H "Authorization: Bearer $CLE" -H "Content-Type: application/json" -d '{"faite":true}'
curl -s "http://localhost:3000/api/taches?faite=oui" -H "Authorization: Bearer $CLE"
```

Réponses attendues (la date de création dépend du moment de l'essai) :

```text
{"statut":"ok"}
{"erreur":"Authentification requise"}
{"id":1,"titre":"Déployer l API","faite":false,"creeeLe":"…"}
{"erreur":"Données invalides","details":["role : champ inconnu","titre : texte obligatoire"]}
{"id":1,"titre":"Déployer l API","faite":true,"creeeLe":"…"}
{"erreur":"Données invalides","details":["faite : true ou false"]}
```

Après `Ctrl+C` et un redémarrage, la tâche est toujours là, lue depuis `donnees/taches.json`.

> Avant la production : `NODE_ENV=production`, une `API_KEY` propre à la production définie chez l'hébergeur, HTTPS, `npm ci` et `npm audit`, limitation du débit et en-têtes de sécurité.

## À retenir

- Une architecture en couches : configuration, validation, dépôt, authentification, application, démarrage.
- Les routes restent courtes : elles délèguent la validation et laissent le gestionnaire d'erreurs répondre.
- Le stockage est isolé dans `depot.js` : on peut passer du fichier JSON à une base de données sans toucher aux routes.
- Sécurité à chaque couche : configuration validée, secrets hors du code, liste blanche, erreurs génériques.

## Exercices

### Exercice 1 — Recherche par texte

Ajoutez à `GET /api/taches` un paramètre facultatif `q` qui ne garde que les tâches dont le titre contient ce texte, sans tenir compte de la casse. Commencez par étendre `validerFiltre` et la méthode `lister`, testables sans serveur.

```solution-js
function validerFiltre(query) {
  const valeur = {};
  if (query.faite !== undefined) {
    if (query.faite !== "true" && query.faite !== "false") return { erreurs: ["faite : true ou false"] };
    valeur.faite = query.faite === "true";
  }
  if (query.q !== undefined) {
    if (typeof query.q !== "string" || query.q.length > 100) return { erreurs: ["q : texte de 100 caractères maximum"] };
    valeur.q = query.q.trim().toLowerCase();
  }
  return { valeur };
}

function lister(taches, filtre = {}) {
  return taches.filter((t) =>
    (filtre.faite === undefined || t.faite === filtre.faite) &&
    (!filtre.q || t.titre.toLowerCase().includes(filtre.q)));
}

const taches = [
  { id: 1, titre: "Écrire la validation", faite: true },
  { id: 2, titre: "Écrire le dépôt", faite: false },
  { id: 3, titre: "Déployer", faite: false },
];
console.log(lister(taches, validerFiltre({ q: "ÉCRIRE" }).valeur).map((t) => t.id));
console.log(lister(taches, validerFiltre({ q: "écrire", faite: "false" }).valeur).map((t) => t.id));
console.log(validerFiltre({ q: ["a", "b"] }));
```

```text
[ 1, 2 ]
[ 2 ]
{ erreurs: [ 'q : texte de 100 caractères maximum' ] }
```

Le dernier cas rappelle que `req.query.q` peut être un tableau si le paramètre est répété : la validation le refuse.

Pour aller plus loin : testez `validation.js` et `depot.js` avec `node:test` (`node --test`), ajoutez un champ `echeance` validé, puis passez à des comptes utilisateurs et des jetons signés.
"""

# ---------------------------------------------------------------------------
# Quiz des modules 3 à 5
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Quel code de statut renvoyer quand une ressource a été créée avec succès ?", None,
     ["200 OK", "201 Created", "204 No Content", "302 Found"], [1],
     "201 Created signale une création ; on l'accompagne de la ressource créée et de l'en-tête Location qui indique son URL."),
    ("single", "Dans http.createServer((req, res) => …), que se passe-t-il si le code n'appelle jamais res.end() ?", None,
     ["Node.js envoie automatiquement une réponse 200", "Le client attend indéfiniment (jusqu'à l'expiration du délai)", "Le serveur s'arrête", "Une erreur 404 est envoyée"], [1],
     "La réponse n'est terminée que par res.end() : sans cet appel, le client attend une réponse qui n'arrive jamais complètement."),
    ("single", "Que renvoie new URL(\"/api?limite=5\", \"http://localhost\").searchParams.get(\"limite\") ?", None,
     ["Le nombre 5", "La chaîne \"5\"", "undefined", "null"], [1],
     "Les paramètres de requête sont toujours des chaînes : il faut les convertir (Number) et vérifier le résultat."),
    ("single", "Le chemin /api/taches existe pour GET et POST. Quel code renvoyer à une requête PUT /api/taches ?", None,
     ["404 Not Found", "400 Bad Request", "405 Method Not Allowed", "500 Internal Server Error"], [2],
     "Le chemin existe mais pas pour cette méthode : c'est un 405, accompagné de l'en-tête Allow qui liste les méthodes acceptées."),
    ("single", "Un client envoie un corps JSON mal formé. Quel code de statut est approprié ?", None,
     ["400 Bad Request", "500 Internal Server Error", "404 Not Found", "201 Created"], [0],
     "L'erreur vient de la requête du client : c'est une 400. Une 500 signalerait à tort une panne du serveur."),
    ("multiple", "Pourquoi limiter la taille du corps lu dans un serveur node:http ?", None,
     ["Pour éviter qu'un client sature la mémoire du serveur", "Parce que JSON.parse refuse les textes longs", "Pour se protéger d'un déni de service", "Parce que HTTP interdit les corps de plus de 1 ko"], [0, 2],
     "Sans limite, un client peut envoyer un corps énorme et épuiser la mémoire : c'est une forme de déni de service. JSON.parse et HTTP n'imposent pas de telles limites."),
    ("single", "Pourquoi calculer Content-Length avec Buffer.byteLength(corps) plutôt qu'avec corps.length ?", None,
     ["byteLength est plus rapide", "Content-Length se mesure en octets, et un caractère accentué occupe plusieurs octets en UTF-8", "corps.length n'existe pas sur les chaînes", "Il n'y a aucune différence"], [1],
     "corps.length compte des caractères ; en UTF-8, « é » occupe 2 octets. Une longueur fausse tronquerait la réponse."),
    ("single", "Quelle requête suit le style REST pour supprimer la tâche 42 ?", None,
     ["GET /api/supprimerTache?id=42", "POST /api/taches/42/supprimer", "DELETE /api/taches/42", "DELETE /api/taches?action=supprimer&id=42"], [2],
     "En REST, l'URL désigne la ressource (/api/taches/42) et la méthode HTTP (DELETE) porte l'action."),
    ("single", "Quelle réponse est la plus adaptée à une suppression réussie ?", None,
     ["200 avec le texte « supprimé »", "201 Created", "404 Not Found", "204 No Content, sans corps"], [3],
     "204 indique un succès sans contenu à renvoyer, ce qui est le cas après une suppression."),
    ("true_false", "La méthode POST est idempotente : la répéter plusieurs fois produit le même état final qu'une seule fois.", None,
     ["Vrai", "Faux"], [1],
     "Chaque POST crée une nouvelle ressource : le répéter crée des doublons. GET, PUT et DELETE, eux, sont idempotents."),
]

QUIZ_M4 = [
    ("single", "Pour GET /api/livres/12 et la route app.get(\"/api/livres/:id\", …), que vaut req.params.id ?", None,
     ["Le nombre 12", "La chaîne \"12\"", "undefined", "{ id: 12 }"], [1],
     "Les paramètres de chemin sont des chaînes ; on les convertit avec Number avant de comparer avec un identifiant numérique."),
    ("single", "Quelle instruction renvoie un statut 201 avec un objet JSON ?", None,
     ["res.json(201, tache)", "res.send(tache).status(201)", "res.status(201).json(tache)", "res.writeHead(tache, 201)"], [2],
     "status fixe le code et renvoie res, ce qui permet de chaîner json ; l'ordre inverse enverrait la réponse avant de fixer le code."),
    ("single", "À quoi sert le middleware express.json() ?", None,
     ["À envoyer des réponses JSON", "À lire un corps de requête JSON et à le placer dans req.body", "À valider les données reçues", "À convertir req.params en nombres"], [1],
     "express.json() lit et analyse le corps des requêtes dont le Content-Type est JSON ; sans lui, req.body n'est pas rempli. Il ne valide pas le contenu."),
    ("single", "Que doit faire un middleware qui ne répond pas lui-même ?", None,
     ["Rien de particulier", "Appeler next() pour passer au middleware suivant", "Appeler res.end()", "Lever une exception"], [1],
     "Un middleware doit soit répondre, soit appeler next() ; sinon la requête reste bloquée et le client attend."),
    ("multiple", "Quelles affirmations sur l'ordre des middleware dans Express sont exactes ?", None,
     ["Ils s'exécutent dans l'ordre où ils sont enregistrés.", "Le gestionnaire 404 se place après toutes les routes.", "Le gestionnaire d'erreurs se place en premier.", "express.json() doit être enregistré avant les routes qui lisent req.body."], [0, 1, 3],
     "Ordre d'enregistrement = ordre d'exécution : middleware généraux en haut, routes, puis 404 et gestionnaire d'erreurs tout en bas."),
    ("single", "Comment Express reconnaît-il un middleware de gestion des erreurs ?", None,
     ["Il porte le nom errorHandler", "Il est enregistré avec app.error()", "Sa fonction déclare exactement quatre paramètres (err, req, res, next)", "Il renvoie un code 500"], [2],
     "C'est le nombre de paramètres qui distingue un gestionnaire d'erreurs ; il faut déclarer les quatre, même si next n'est pas utilisé."),
    ("single", "Avec Express 5, que se passe-t-il quand un gestionnaire async renvoie une promesse rejetée ?", None,
     ["Le serveur s'arrête toujours", "L'erreur est transmise automatiquement au gestionnaire d'erreurs", "La requête est ignorée", "Express renvoie 200"], [1],
     "Express 5 transmet les rejets des gestionnaires async au gestionnaire d'erreurs ; avec Express 4, il fallait un try/catch et next(err)."),
    ("single", "Que renvoyer au client en cas d'erreur 500 inattendue ?", None,
     ["La pile d'appels complète pour faciliter le débogage", "Le message exact de l'exception", "Un message générique, le détail restant dans le journal du serveur", "Aucune réponse"], [2],
     "La pile d'appels et les messages internes révèlent des détails utiles à un attaquant : on les journalise côté serveur seulement."),
    ("single", "Pourquoi vérifier typeof req.query.q === \"string\" avant d'utiliser ce paramètre ?", None,
     ["Parce que req.query est toujours vide", "Parce qu'un paramètre répété (?q=a&q=b) donne un tableau", "Parce que req.query contient des nombres", "Ce n'est jamais nécessaire"], [1],
     "Le client contrôle la requête : un paramètre répété devient un tableau, ce qui peut faire échouer le code qui attend une chaîne."),
    ("true_false", "Une validation dans le formulaire du navigateur dispense de valider les données côté serveur.", None,
     ["Vrai", "Faux"], [1],
     "La validation du navigateur se contourne facilement (curl, outils de développement) : seul le serveur peut garantir la validité des données."),
]

QUIZ_M5 = [
    ("single", "Quel est le type de process.env.PORT quand la variable est définie à 8080 ?", None,
     ["number", "string", "bigint", "object"], [1],
     "Les variables d'environnement sont toujours des chaînes : il faut convertir avec Number et vérifier le résultat."),
    ("single", "Que faire du fichier .env contenant les secrets de développement ?", None,
     ["Le versionner pour le partager avec l'équipe", "L'ajouter à .gitignore et versionner un .env.example aux valeurs factices", "Le placer dans le dossier public", "Le copier dans le code source"], [1],
     ".env ne doit jamais être versionné ; .env.example documente les variables attendues sans révéler de valeur réelle."),
    ("single", "Un secret a été poussé par erreur sur un dépôt Git. Que faut-il faire ?", None,
     ["Supprimer le fichier dans un nouveau commit suffit", "Révoquer le secret et en générer un nouveau", "Renommer la variable", "Rien si le dépôt est privé"], [1],
     "Le secret reste dans l'historique et a pu être copié : il faut le considérer comme compromis, le révoquer et le remplacer."),
    ("single", "Quelle fonction utiliser pour générer une clé secrète ?", None,
     ["Math.random()", "Date.now()", "crypto.randomBytes()", "uuid basé sur l'heure"], [2],
     "randomBytes de node:crypto produit des valeurs imprévisibles ; Math.random et l'heure sont prévisibles et inadaptés aux secrets."),
    ("multiple", "Quelles pratiques protègent correctement les mots de passe des utilisateurs ?", None,
     ["Les stocker hachés avec une fonction lente et salée (scrypt, bcrypt, argon2)", "Les chiffrer avec une clé pour pouvoir les relire", "Comparer les empreintes avec timingSafeEqual", "Utiliser un sel aléatoire différent pour chaque utilisateur"], [0, 2, 3],
     "Un mot de passe ne doit jamais être récupérable : on stocke une empreinte lente et salée, avec un sel par utilisateur, comparée en temps constant."),
    ("single", "Un utilisateur authentifié tente d'accéder à une route réservée aux administrateurs. Quel code renvoyer ?", None,
     ["401 Unauthorized", "403 Forbidden", "404 Not Found", "400 Bad Request"], [1],
     "L'identité est connue (authentification réussie) mais le droit manque : c'est un problème d'autorisation, donc 403. Le 401 concerne l'absence d'authentification valide."),
    ("single", "Qu'est-ce que l'affectation de masse (mass assignment) ?", None,
     ["Créer beaucoup d'objets à la fois", "Recopier tout le corps de la requête, ce qui permet au client de modifier des champs protégés comme role", "Affecter une valeur à plusieurs variables", "Envoyer plusieurs requêtes simultanées"], [1],
     "Si l'on recopie tout req.body, un client peut ajouter role: \"admin\" ; une liste blanche des champs modifiables l'empêche."),
    ("single", "Avec DOSSIER = \"/srv/app/fichiers\", que produit path.join(DOSSIER, \"../../../etc/passwd\") ?", None,
     ["/srv/app/fichiers/etc/passwd", "Une erreur", "/etc/passwd", "/srv/app/etc/passwd"], [2],
     "join normalise les « .. » et sort du dossier : il ne protège pas. Il faut résoudre le chemin puis vérifier qu'il commence par le dossier autorisé."),
    ("single", "Que permet la signature d'un jeton d'authentification (HMAC ou JWT) ?", None,
     ["De cacher son contenu au client", "De détecter toute modification de son contenu par le client", "De le rendre valable pour toujours", "De se passer de HTTPS"], [1],
     "La charge reste lisible ; la signature, calculée avec un secret du serveur, rend toute modification détectable."),
    ("true_false", "Dans le mini-projet, séparer app.js (l'application) de server.js (le démarrage) permet de tester l'application sans ouvrir de port réseau.", None,
     ["Vrai", "Faux"], [0],
     "app.js construit l'application sans écouter de port ; server.js charge la configuration et lance l'écoute. Les tests peuvent ainsi utiliser l'application seule."),
]
