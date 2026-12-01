"""Contenu de la formation « Node.js » (SMK Academy).

Blocs ```js pour le code (exécutés comme modules ES, fichier .mjs), ```text pour la sortie,
```solution-js pour les corrections. Les serveurs HTTP (node:http, Express) sont dans des blocs ```js
SANS bloc ```text : ils ont été vérifiés à part (démarrage, requête, arrêt) ou relus (Express).
Les modules 3 à 5 sont dans content/nodejs_m3_m5.py.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("nodejs_m3_m5", _Path(__file__).with_name("nodejs_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "nodejs",
    "title": "Node.js",
    "subtitle": "JavaScript côté serveur et API REST.",
    "description": (
        "Node.js permet d'exécuter JavaScript en dehors du navigateur pour écrire des serveurs, des API et des "
        "outils en ligne de commande. Cette formation part du fonctionnement du runtime et des modules, passe par "
        "npm, les fichiers et la programmation asynchrone, puis construit un serveur HTTP natif et une API REST "
        "JSON, avant de passer à Express. Elle se termine par la sécurité (configuration, validation des entrées, "
        "authentification) et un mini-projet : une API de tâches complète."
    ),
    "category": "Développement web",
    "category_slug": "developpement-web",
    "topic": "Node.js",
    "cover_label": "Nd",
    "level": "intermediaire",
    "duration_minutes": 660,
    "objectives": ["Créer un serveur HTTP", "Construire une API REST", "Gérer l'authentification"],
    "prerequisites": ["JavaScript pour débutants"],
    "status": "published",
    "is_premium": False,
    "position": 25,
}

# ---------------------------------------------------------------------------
# Module 1 — Le runtime, les modules et npm
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que Node.js ?

**Node.js** est un **environnement d'exécution** (*runtime*) JavaScript : un programme qui exécute du code JavaScript **en dehors du navigateur**, directement sur votre ordinateur ou sur un serveur. Il s'appuie sur **V8**, le moteur JavaScript de Chrome, et sur la bibliothèque **libuv**, qui gère les entrées-sorties (fichiers, réseau) de façon asynchrone.

Concrètement, Node.js sert à écrire :

- des **serveurs web et des API** (le cœur de cette formation) ;
- des **outils en ligne de commande** : npm lui-même, des outils de compilation ou de test ;
- des **scripts d'automatisation** : renommer des fichiers, transformer des données, générer des rapports.

Le langage est le même que dans le navigateur ; ce qui change, ce sont les **objets disponibles** :

| | Navigateur | Node.js |
|---|---|---|
| Page web (`document`, `window`) | oui | non |
| Accès aux fichiers du disque | non | oui (`node:fs`) |
| Lancer un serveur réseau | non | oui (`node:http`) |
| Objet global | `window` / `globalThis` | `globalThis` |
| Informations sur le programme | — | `process` |
| `console`, `setTimeout`, `fetch` | oui | oui |

```js
console.log("Bonjour depuis Node.js !");
console.log(typeof window);
console.log(typeof document);
console.log(typeof globalThis);
console.log(typeof process);
```

```text
Bonjour depuis Node.js !
undefined
undefined
object
object
```

> Il n'y a **pas de DOM** dans Node.js : `document.querySelector` n'existe pas. En revanche, vous avez accès au système de fichiers et au réseau, ce qui impose plus de prudence (module 5).

## Installer et vérifier

Téléchargez Node.js depuis le site officiel (nodejs.org) ou via un gestionnaire de versions comme **nvm** ou **fnm**, qui permet d'installer plusieurs versions côte à côte. Choisissez une version **LTS** (*Long Term Support*, support à long terme) : ce sont les versions de numéro pair, maintenues plusieurs années et recommandées en production. Les exemples de cette formation ont été testés avec Node.js 22.

Dans un terminal :

```bash
node --version
npm --version
```

Chaque commande affiche un numéro de version (par exemple `v22.x.x` pour Node). **npm**, le gestionnaire de paquets, est installé avec Node.js.

## Exécuter un fichier

Créez un fichier `bonjour.js`, écrivez du code, puis lancez-le :

```bash
node bonjour.js
```

Le programme s'exécute de haut en bas, puis Node.js s'arrête **dès qu'il n'a plus rien à faire** (aucun minuteur en attente, aucun serveur à l'écoute). Un serveur web, lui, ne s'arrête jamais tout seul : on l'interrompt avec `Ctrl+C`.

Pour expérimenter, tapez simplement `node` sans argument : vous entrez dans le **REPL** (*Read-Eval-Print Loop*), une console interactive qui évalue chaque ligne. Tapez `.exit` ou `Ctrl+D` pour en sortir.

```bash
$ node
> 2 + 3
5
> "node".toUpperCase()
'NODE'
> .exit
```

## L'objet `process`

`process` décrit le programme en cours d'exécution. Trois propriétés servent constamment :

- `process.argv` : les **arguments** de la ligne de commande ;
- `process.env` : les **variables d'environnement** (module 5) ;
- `process.exitCode` : le **code de sortie** du programme (0 = succès, autre valeur = erreur).

`process.argv` est un tableau : les deux premières cases contiennent le chemin de `node` et celui du script ; vos arguments commencent à l'indice 2.

```js
const args = process.argv.slice(2);
console.log(args);
console.log(args.length === 0 ? "Aucun argument" : `Arguments : ${args.join(", ")}`);
```

```text
[]
Aucun argument
```

Lancé avec `node args.js Amina Lucas`, le même programme afficherait `[ 'Amina', 'Lucas' ]` puis `Arguments : Amina, Lucas`.

## Codes de sortie et sortie d'erreur

Un outil en ligne de commande signale un échec par un **code de sortie non nul**. Les scripts d'intégration continue et les autres programmes s'en servent pour savoir si tout s'est bien passé. On écrit les messages d'erreur avec `console.error`, qui écrit sur la **sortie d'erreur** (*stderr*) au lieu de la sortie standard (*stdout*).

```js
const [ageTexte = "30"] = process.argv.slice(2);
const age = Number(ageTexte);

if (!Number.isInteger(age) || age < 0) {
  console.error(`Âge invalide : ${ageTexte}`);
  process.exitCode = 1;
} else {
  console.log(`Dans 10 ans : ${age + 10} ans`);
}
```

```text
Dans 10 ans : 40 ans
```

Sans argument, la valeur par défaut `"30"` est utilisée. Avec un argument incorrect :

```bash
node age.js abc
echo "code de sortie : $?"
```

```text
Âge invalide : abc
code de sortie : 1
```

> Préférez `process.exitCode = 1` à `process.exit(1)` : `exit` coupe le programme immédiatement, même si des écritures de fichier ou des réponses réseau sont encore en cours.

## Lire une erreur Node.js

Quand une exception n'est pas interceptée, Node.js affiche la **pile d'appels** (*stack trace*) et s'arrête avec un code non nul. La première ligne donne le type et le message (`TypeError: …`), les suivantes indiquent le fichier, la ligne et la colonne de chaque fonction traversée. Lisez d'abord la première ligne, puis la première ligne de la pile qui pointe vers **votre** code (et non vers `node:internal`).

## À retenir

- Node.js exécute JavaScript hors du navigateur : pas de DOM, mais l'accès aux fichiers et au réseau.
- Utilisez une version **LTS** ; `node fichier.js` exécute un script, `node` seul ouvre le REPL.
- `process.argv.slice(2)` donne les arguments, `process.env` les variables d'environnement.
- Signalez un échec par `console.error` et `process.exitCode = 1`.
- Un programme s'arrête quand il n'a plus rien à faire ; un serveur s'arrête avec `Ctrl+C`.

## Exercices

### Exercice 1 — Somme des arguments

Écrivez un script qui additionne les nombres passés en arguments (`node somme.js 4 8 15`). S'il n'y a aucun argument, utilisez `4 8 15` par défaut. Affichez `Somme : …`.

```solution-js
const saisis = process.argv.slice(2);
const textes = saisis.length > 0 ? saisis : ["4", "8", "15"];
const somme = textes.map(Number).reduce((total, n) => total + n, 0);
console.log(`Somme : ${somme}`);
```

```text
Somme : 27
```

### Exercice 2 — Navigateur ou Node.js ?

Pour chaque instruction, indiquez si elle fonctionne dans le navigateur, dans Node.js ou dans les deux : `document.querySelector("h1")`, `console.log("ok")`, `process.argv`, `setTimeout(f, 100)`.

```solution-text
document.querySelector("h1") : navigateur uniquement (il n'y a pas de DOM dans Node.js).
console.log("ok") : les deux.
process.argv : Node.js uniquement (process décrit le programme lancé en ligne de commande).
setTimeout(f, 100) : les deux.
```

### Exercice 3 — Salutation avec valeur par défaut

Écrivez un script qui salue la personne dont le nom est passé en premier argument, en majuscules, et `VISITEUR` si aucun nom n'est fourni.

```solution-js
const [nom = "visiteur"] = process.argv.slice(2);
console.log(`Bonjour ${nom.toUpperCase()} !`);
```

```text
Bonjour VISITEUR !
```
"""

M1_L2 = r"""
## Pourquoi découper en modules ?

Un vrai programme ne tient pas dans un seul fichier. Un **module** est un fichier qui **exporte** certaines de ses fonctions ou valeurs ; les autres fichiers les **importent**. Chaque module a sa propre portée : ce qui n'est pas exporté reste privé.

Node.js connaît deux systèmes de modules :

- les **modules ES** (*ECMAScript modules*, ou ESM) : `import` / `export`, le standard du langage, aussi utilisé par les navigateurs ;
- **CommonJS** (CJS) : `require` / `module.exports`, le système historique de Node.js, encore très présent dans le code existant.

Cette formation utilise les **modules ES**. Vous devez cependant savoir lire du CommonJS.

## Exporter et importer

Un fichier `math.js` exporte deux fonctions et une constante :

```js
// math.js
export const TVA = 0.2;

export function prixTtc(prixHt) {
  return Math.round(prixHt * (1 + TVA) * 100) / 100;
}

export function arrondir(n, decimales = 2) {
  const facteur = 10 ** decimales;
  return Math.round(n * facteur) / facteur;
}
```

Un autre fichier, dans le même dossier, les importe **par leur nom** :

```js
// app.js
import { prixTtc, TVA } from "./math.js";

console.log(`TVA : ${TVA * 100} %`);
console.log(prixTtc(49.9));
```

```bash
node app.js
```

```text
TVA : 20 %
59.88
```

Points importants :

- le chemin d'un fichier local commence par `./` ou `../` ;
- en module ES, **l'extension est obligatoire** : `"./math.js"`, pas `"./math"` ;
- on peut renommer à l'import : `import { prixTtc as ttc } from "./math.js"` ;
- `import * as math from "./math.js"` importe tout dans un objet : `math.prixTtc(10)`.

## Export par défaut

Un module peut aussi avoir **un** export par défaut, importé sans accolades et sous le nom de votre choix :

```js
// logger.js
export default function log(message) {
  console.log(`[app] ${message}`);
}
```

```js
// app.js
import log from "./logger.js";
log("démarrage");
```

> Les exports **nommés** sont en général préférables : le nom est imposé, ce qui évite les incohérences et facilite la recherche dans le code.

## Les modules intégrés

Node.js fournit de nombreux modules intégrés (*built-in*). On les importe avec le préfixe `node:`, qui indique clairement qu'il ne s'agit pas d'un paquet installé :

```js
import { join, extname } from "node:path";
import { EOL } from "node:os";

console.log(join("donnees", "2026", "ventes.csv"));
console.log(extname("rapport.final.pdf"));
console.log(JSON.stringify(EOL));
```

```text
donnees/2026/ventes.csv
.pdf
"\n"
```

(Sous Windows, `join` utilise `\` comme séparateur et `EOL` vaut `"\r\n"` : c'est justement l'intérêt de ces modules, qui s'adaptent au système.)

Les plus utilisés : `node:fs` (fichiers), `node:path` (chemins), `node:http` (serveur web), `node:events` (événements), `node:crypto` (hachage, aléatoire sûr), `node:os`, `node:url`, `node:test` (tests).

## Module ES ou CommonJS : comment Node.js choisit

| Fichier | Système utilisé |
|---|---|
| `.mjs` | toujours module ES |
| `.cjs` | toujours CommonJS |
| `.js` avec `"type": "module"` dans le `package.json` le plus proche | module ES |
| `.js` sans ce champ | CommonJS par défaut |

La bonne pratique pour un nouveau projet : ajouter `"type": "module"` dans `package.json` (leçon suivante) et utiliser des fichiers `.js`.

## Lire du CommonJS

Voici le même module écrit en CommonJS :

```js
// math.cjs
const TVA = 0.2;
function prixTtc(prixHt) {
  return Math.round(prixHt * (1 + TVA) * 100) / 100;
}
module.exports = { TVA, prixTtc };

// Dans un autre fichier .cjs :
// const { prixTtc } = require("./math.cjs");
```

`require` est **synchrone** et peut être appelé n'importe où ; `import` est analysé avant l'exécution du fichier. Un module ES peut importer un module CommonJS ; l'inverse a longtemps été impossible et reste soumis à des conditions selon les versions de Node.js : en cas de doute, restez en modules ES.

## Ce qui change en module ES

- **`__dirname` et `__filename` n'existent pas** (ils sont propres à CommonJS). On utilise `import.meta.dirname` et `import.meta.filename` (versions récentes de Node.js) ou `import.meta.url`.
- On peut utiliser **`await` au premier niveau** du fichier (*top-level await*), sans fonction `async`.
- Le code est automatiquement en **mode strict**.

```js
import { setTimeout as attendre } from "node:timers/promises";

console.log(typeof __dirname);
console.log(typeof import.meta.dirname);
console.log(import.meta.url.startsWith("file://"));

await attendre(50);
console.log("50 ms plus tard, sans fonction async");
```

```text
undefined
string
true
50 ms plus tard, sans fonction async
```

## Un module n'est exécuté qu'une fois

Quand plusieurs fichiers importent le même module, son code n'est exécuté **qu'une seule fois** : tous reçoivent les mêmes exports. C'est ce qui permet de partager, par exemple, une configuration ou une connexion à une base de données chargée au démarrage.

## À retenir

- Modules ES : `export` / `import { nom } from "./fichier.js"`, extension obligatoire.
- Préfixe `node:` pour les modules intégrés : `node:fs`, `node:path`, `node:http`…
- `"type": "module"` dans `package.json` pour utiliser les modules ES dans des fichiers `.js`.
- CommonJS : `require` / `module.exports` ; `.cjs` force CommonJS, `.mjs` force ESM.
- En ESM : pas de `__dirname` (utilisez `import.meta.dirname`), `await` autorisé au premier niveau.

## Exercices

### Exercice 1 — Un module de texte

Écrivez un module qui exporte `compterMots(phrase)` (nombre de mots séparés par des espaces, en ignorant les espaces en trop) et `capitaliser(mot)` (première lettre en majuscule). Testez-les dans le même fichier.

```solution-js
// texte.js
export function compterMots(phrase) {
  return phrase.trim().split(/\s+/).filter(Boolean).length;
}

export const capitaliser = (mot) => mot.charAt(0).toUpperCase() + mot.slice(1);

// Tests rapides
console.log(compterMots("  JavaScript   côté serveur "));
console.log(capitaliser("node"));
```

```text
3
Node
```

### Exercice 2 — Convertir du CommonJS

Réécrivez ce module en module ES : `const PI2 = Math.PI * 2; function perimetre(r) { return PI2 * r; } module.exports = { perimetre };`

```solution-js
const PI2 = Math.PI * 2;          // reste privé : non exporté

export function perimetre(r) {
  return PI2 * r;
}

console.log(perimetre(1).toFixed(3));
```

```text
6.283
```

### Exercice 3 — Quel système ?

Dans un projet dont le `package.json` contient `"type": "module"`, quels systèmes de modules utilisent `index.js`, `ancien.cjs` et `outil.mjs` ?

```solution-text
index.js : module ES (le champ "type": "module" s'applique aux fichiers .js).
ancien.cjs : CommonJS (l'extension .cjs l'emporte toujours).
outil.mjs : module ES (l'extension .mjs l'emporte toujours).
```
"""

M1_L3 = r"""
## npm : le gestionnaire de paquets

**npm** (*Node Package Manager*) est à la fois un **registre** public de paquets (des bibliothèques partagées par la communauté) et un **outil en ligne de commande** installé avec Node.js. Il sert à :

- créer et décrire un projet (`package.json`) ;
- installer des dépendances (Express, des outils de test…) ;
- lancer des scripts (`npm start`, `npm test`).

## Créer un projet : `package.json`

```bash
mkdir api-taches
cd api-taches
npm init -y
```

`npm init -y` crée un fichier `package.json` avec des valeurs par défaut. Complété pour un projet d'API, il ressemble à ceci :

```json
{
  "name": "api-taches",
  "version": "1.0.0",
  "description": "Une API REST de gestion de tâches",
  "type": "module",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js",
    "dev": "node --watch src/server.js",
    "test": "node --test"
  },
  "engines": {
    "node": ">=20"
  },
  "license": "MIT",
  "private": true
}
```

| Champ | Rôle |
|---|---|
| `name`, `version` | identité du projet |
| `type` | `"module"` : les fichiers `.js` sont des modules ES |
| `main` | point d'entrée du projet |
| `scripts` | commandes lancées par `npm run <nom>` |
| `engines` | versions de Node.js supportées (indicatif) |
| `private` | empêche une publication accidentelle sur le registre |
| `dependencies` / `devDependencies` | paquets nécessaires (ajoutés par `npm install`) |

## Installer des dépendances

```bash
npm install express
npm install --save-dev eslint
```

- `npm install <paquet>` télécharge le paquet dans le dossier **`node_modules`** et l'ajoute aux **`dependencies`** (nécessaires à l'exécution).
- `--save-dev` (ou `-D`) l'ajoute aux **`devDependencies`** : outils utiles seulement pendant le développement (linter, outils de test…).
- `npm install` sans argument installe tout ce que décrit `package.json`.
- `npm uninstall <paquet>` le retire.

Après la première commande, `package.json` contient par exemple `"dependencies": { "express": "^5.1.0" }` (le numéro dépend de la version publiée au moment de l'installation).

> **Ne versionnez jamais `node_modules`** : ajoutez-le à `.gitignore`. Il se reconstruit à partir de `package.json` et du fichier de verrouillage.

## Le fichier de verrouillage `package-lock.json`

`package.json` décrit des **plages** de versions acceptables ; `package-lock.json` enregistre les **versions exactes** réellement installées, pour toutes les dépendances (y compris les dépendances de vos dépendances). Il **doit** être versionné : il garantit que toute l'équipe et le serveur de production installent exactement la même chose.

- `npm install` peut mettre à jour le fichier de verrouillage ;
- **`npm ci`** installe strictement ce qu'il contient (et échoue s'il ne correspond pas à `package.json`) : c'est la commande à utiliser en intégration continue et en déploiement.

## Les numéros de version (semver)

Les paquets suivent la **gestion sémantique de version** (*semver*) : `MAJEUR.MINEUR.CORRECTIF`.

| Partie | On l'augmente quand… |
|---|---|
| MAJEUR (`2.0.0`) | un changement **casse** la compatibilité |
| MINEUR (`1.5.0`) | on **ajoute** une fonctionnalité compatible |
| CORRECTIF (`1.4.3`) | on **corrige** un bogue sans changer l'interface |

Les plages les plus courantes dans `package.json` :

- `^1.4.2` : versions compatibles, de `1.4.2` inclus jusqu'à `2.0.0` exclu (le défaut de `npm install`) ;
- `~1.4.2` : seulement les correctifs, de `1.4.2` jusqu'à `1.5.0` exclu ;
- `1.4.2` : exactement cette version.

Le petit programme suivant reproduit la règle du `^` pour une version majeure ≥ 1 (le vrai calcul, fait par npm, gère aussi les versions `0.x` et les préversions) :

```js
function analyser(version) {
  const [majeur, mineur, correctif] = version.split(".").map(Number);
  return { majeur, mineur, correctif };
}

function comparer(a, b) {
  return a.majeur - b.majeur || a.mineur - b.mineur || a.correctif - b.correctif;
}

function satisfaitCaret(version, plage) {
  const v = analyser(version);
  const min = analyser(plage.slice(1)); // on retire le ^
  return v.majeur === min.majeur && comparer(v, min) >= 0;
}

for (const v of ["1.4.2", "1.9.0", "1.4.1", "2.0.0"]) {
  console.log(`${v} satisfait ^1.4.2 : ${satisfaitCaret(v, "^1.4.2")}`);
}
```

```text
1.4.2 satisfait ^1.4.2 : true
1.9.0 satisfait ^1.4.2 : true
1.4.1 satisfait ^1.4.2 : false
2.0.0 satisfait ^1.4.2 : false
```

## Les scripts npm

La section `scripts` donne un nom court à des commandes :

```bash
npm start          # raccourci de npm run start
npm run dev        # relance le serveur à chaque modification (node --watch)
npm test           # raccourci de npm run test
```

Dans un script, les exécutables des paquets installés (`node_modules/.bin`) sont accessibles directement : `"lint": "eslint ."` fonctionne sans chemin complet. Pour lancer ponctuellement l'outil d'un paquet, utilisez **`npx`** : `npx eslint .`.

Node.js fournit aussi des outils intégrés qui évitent des dépendances :

- `node --watch fichier.js` redémarre le programme à chaque modification ;
- `node --test` lance les tests écrits avec le module `node:test` ;
- `node --env-file=.env fichier.js` charge des variables d'environnement (module 5).

## Choisir et surveiller ses dépendances

Chaque dépendance est du code de quelqu'un d'autre qui s'exécute avec **tous les droits** de votre programme. Avant d'installer un paquet :

- vérifiez qu'il est **maintenu** (mises à jour récentes, problèmes traités) et réellement utilisé ;
- vérifiez l'**orthographe** exacte du nom : des paquets malveillants imitent des noms connus (*typosquatting*) ;
- demandez-vous si quelques lignes de code ou un module intégré ne suffisent pas.

Ensuite :

- `npm audit` signale les vulnérabilités connues de vos dépendances ;
- `npm outdated` liste les paquets qui ont des versions plus récentes ;
- certaines équipes attendent quelques jours avant d'adopter une version tout juste publiée, le temps que d'éventuels problèmes soient détectés.

> Un paquet peut déclarer des scripts exécutés **à l'installation** (`postinstall`). L'option `npm install --ignore-scripts` les désactive, ce qui réduit le risque lorsque vous évaluez un paquet inconnu.

## À retenir

- `package.json` décrit le projet ; `"type": "module"` active les modules ES.
- `dependencies` pour l'exécution, `devDependencies` pour le développement.
- `node_modules` ne se versionne pas ; `package-lock.json` se versionne ; `npm ci` en déploiement.
- Semver `MAJEUR.MINEUR.CORRECTIF` ; `^` accepte les mineures et correctifs, `~` les correctifs seulement.
- Peu de dépendances, bien choisies, surveillées avec `npm audit`.

## Exercices

### Exercice 1 — Un `package.json` complet

Écrivez le `package.json` d'un projet `convertisseur` en modules ES, dont le point d'entrée est `index.js`, avec un script `start` et un script `test` utilisant le lanceur de tests intégré.

```solution-json
{
  "name": "convertisseur",
  "version": "1.0.0",
  "type": "module",
  "main": "index.js",
  "scripts": {
    "start": "node index.js",
    "test": "node --test"
  },
  "private": true
}
```

### Exercice 2 — Plages de versions

Une dépendance est déclarée `"^2.3.1"`. Parmi `2.3.0`, `2.3.5`, `2.10.0` et `3.0.0`, lesquelles peuvent être installées ? Et avec `"~2.3.1"` ?

```solution-text
^2.3.1 (>= 2.3.1 et < 3.0.0) : 2.3.5 et 2.10.0. 2.3.0 est trop ancienne, 3.0.0 change de version majeure.
~2.3.1 (>= 2.3.1 et < 2.4.0) : seulement 2.3.5.
```

### Exercice 3 — Lister les dépendances

À partir du texte d'un `package.json`, affichez chaque dépendance avec sa plage, puis le nombre de dépendances de développement.

```solution-js
const texte = `{
  "name": "api-taches",
  "dependencies": { "express": "^5.1.0", "dotenv": "^16.4.0" },
  "devDependencies": { "eslint": "^9.0.0" }
}`;

const pkg = JSON.parse(texte);
for (const [nom, plage] of Object.entries(pkg.dependencies ?? {})) {
  console.log(`${nom} -> ${plage}`);
}
console.log(`Dépendances de développement : ${Object.keys(pkg.devDependencies ?? {}).length}`);
```

```text
express -> ^5.1.0
dotenv -> ^16.4.0
Dépendances de développement : 1
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Asynchrone, fichiers et flux
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Un seul fil d'exécution, beaucoup de tâches

Node.js exécute votre JavaScript sur **un seul fil d'exécution** (*thread*). Pourtant, un serveur Node.js traite des milliers de requêtes en parallèle. Le secret : les opérations lentes (lire un fichier, attendre une base de données, appeler une autre API) sont **non bloquantes**. Node.js les confie au système, continue d'exécuter d'autres tâches, et reprend le travail quand le résultat est prêt.

C'est le rôle de la **boucle d'événements** (*event loop*) : elle exécute le code synchrone jusqu'au bout, puis traite une à une les tâches en attente (promesses résolues, minuteurs écoulés, données reçues du réseau…).

> Imaginez un serveur de restaurant : il prend une commande, la transmet en cuisine et va prendre la suivante au lieu d'attendre devant le four. Quand un plat est prêt, il est prévenu et le sert.

## L'ordre d'exécution

```js
console.log("1 - début");
setTimeout(() => console.log("4 - minuteur"), 0);
Promise.resolve().then(() => console.log("3 - promesse"));
console.log("2 - fin du code synchrone");
```

```text
1 - début
2 - fin du code synchrone
3 - promesse
4 - minuteur
```

1. Le code synchrone s'exécute entièrement d'abord.
2. Les **promesses** résolues passent ensuite (file des *microtâches*).
3. Les **minuteurs** passent après, même avec un délai de 0.

## Bloquant ou non bloquant

La plupart des fonctions de `node:fs` existent en trois versions :

| Style | Exemple | Remarque |
|---|---|---|
| synchrone | `readFileSync(chemin)` | **bloque** tout le programme pendant la lecture |
| rappel (*callback*) | `readFile(chemin, (err, data) => …)` | style historique |
| promesse | `await readFile(chemin)` depuis `node:fs/promises` | style moderne, recommandé |

Les versions synchrones sont acceptables dans un petit script ou au démarrage d'un programme. Dans un serveur, elles sont à proscrire : pendant qu'une requête lit un gros fichier de façon synchrone, **toutes les autres attendent**.

## Les rappels « erreur d'abord »

Le style historique de Node.js passe une fonction de rappel dont le **premier paramètre est l'erreur** (ou `null` si tout va bien) :

```js
import { readFile } from "node:fs";

readFile("fichier-absent.txt", "utf8", (err, contenu) => {
  if (err) {
    console.log(`Erreur : ${err.code}`);
    return;
  }
  console.log(contenu);
});
console.log("Lecture demandée");
```

```text
Lecture demandée
Erreur : ENOENT
```

`ENOENT` signifie « fichier ou dossier inexistant ». Remarquez que « Lecture demandée » s'affiche **avant** le résultat : la lecture est asynchrone. Les rappels imbriqués deviennent vite illisibles ; on leur préfère les promesses.

## Promesses et `async` / `await`

Avec `node:fs/promises`, chaque fonction renvoie une **promesse**. `await` attend son résultat, et `try` / `catch` intercepte l'erreur :

```js
import { readFile } from "node:fs/promises";

async function lireOuDefaut(chemin, defaut) {
  try {
    return await readFile(chemin, "utf8");
  } catch (err) {
    if (err.code === "ENOENT") return defaut;
    throw err; // une autre erreur (droits…) ne doit pas être masquée
  }
}

const texte = await lireOuDefaut("config-absente.txt", "(configuration par défaut)");
console.log(texte);
```

```text
(configuration par défaut)
```

> Ne capturez que les erreurs que vous savez traiter, et **relancez** les autres (`throw err`). Un `catch` qui avale toutes les erreurs cache les vrais problèmes.

Pour convertir une ancienne fonction à rappel en fonction à promesse, Node.js fournit `promisify` dans `node:util`.

## Lancer plusieurs opérations en parallèle

Trois `await` à la suite attendent **l'une après l'autre**. Quand les opérations sont indépendantes, lancez-les ensemble avec `Promise.all` :

```js
import { setTimeout as attendre } from "node:timers/promises";

async function chargerProfil(id) {
  await attendre(100 * id);          // simule un appel réseau
  return { id, nom: `Utilisateur ${id}` };
}

const debut = Date.now();
const profils = await Promise.all([chargerProfil(3), chargerProfil(1), chargerProfil(2)]);
const duree = Date.now() - debut;

console.log(profils.map((p) => p.nom));
console.log(duree < 500 ? "Durée proche de la plus longue attente (300 ms)" : "Durée cumulée");
```

```text
[ 'Utilisateur 3', 'Utilisateur 1', 'Utilisateur 2' ]
Durée proche de la plus longue attente (300 ms)
```

`Promise.all` renvoie les résultats **dans l'ordre des promesses fournies**, quel que soit l'ordre d'arrivée. Il échoue dès qu'une promesse échoue ; `Promise.allSettled` attend toutes les promesses et indique pour chacune `"fulfilled"` ou `"rejected"` :

```js
const resultats = await Promise.allSettled([
  Promise.resolve("ok"),
  Promise.reject(new Error("service indisponible")),
]);
for (const r of resultats) {
  console.log(r.status, r.status === "fulfilled" ? r.value : r.reason.message);
}
```

```text
fulfilled ok
rejected service indisponible
```

## Pièges fréquents

**Oublier `await`** : on obtient la promesse, pas sa valeur.

```js
async function total() {
  return 42;
}
const sansAwait = total();
console.log(sansAwait);
console.log(await total());
```

```text
Promise { 42 }
42
```

**Utiliser `forEach` avec une fonction `async`** : `forEach` n'attend pas les promesses. Utilisez `for…of` avec `await` (traitement séquentiel) ou `Promise.all` avec `map` (traitement parallèle).

**Laisser une promesse rejetée sans `catch`** : dans les versions actuelles de Node.js, un rejet non traité **arrête le programme**. Chaque `await` doit se trouver dans un `try` / `catch`, à un endroit ou à un autre de la chaîne d'appel.

**Bloquer la boucle d'événements** : un calcul très long (une boucle de plusieurs secondes) fige le serveur entier, car il n'y a qu'un fil d'exécution. Pour ces cas, Node.js propose `node:worker_threads`.

## À retenir

- Un seul fil d'exécution ; les entrées-sorties sont non bloquantes grâce à la boucle d'événements.
- Ordre : code synchrone → promesses → minuteurs.
- Préférez `node:fs/promises` avec `async` / `await` et `try` / `catch` ; évitez `…Sync` dans un serveur.
- `Promise.all` pour paralléliser des opérations indépendantes, `Promise.allSettled` pour tolérer des échecs.
- Ne capturez que les erreurs que vous savez traiter ; relancez les autres.

## Exercices

### Exercice 1 — Prédire l'ordre

Qu'affiche ce programme ? `setTimeout(() => console.log("A"), 0); console.log("B"); Promise.resolve().then(() => console.log("C")); console.log("D");`

```solution-js
setTimeout(() => console.log("A"), 0);
console.log("B");
Promise.resolve().then(() => console.log("C"));
console.log("D");
```

```text
B
D
C
A
```

### Exercice 2 — Séquentiel puis parallèle

La fonction `meteo(ville)` met 100 ms à répondre. Récupérez la météo de trois villes **en parallèle** et affichez les résultats sous la forme `Ville : température`.

```solution-js
import { setTimeout as attendre } from "node:timers/promises";

const temperatures = { Paris: 12, Lyon: 14, Lille: 9 };

async function meteo(ville) {
  await attendre(100);
  return { ville, temperature: temperatures[ville] };
}

const resultats = await Promise.all(["Paris", "Lyon", "Lille"].map(meteo));
for (const { ville, temperature } of resultats) {
  console.log(`${ville} : ${temperature} °C`);
}
```

```text
Paris : 12 °C
Lyon : 14 °C
Lille : 9 °C
```

### Exercice 3 — Gérer un échec

Écrivez `async function diviser(a, b)` qui rejette avec l'erreur `Division par zéro` si `b` vaut 0. Appelez-la avec `(10, 2)` puis `(1, 0)` et affichez le résultat ou le message d'erreur.

```solution-js
async function diviser(a, b) {
  if (b === 0) throw new Error("Division par zéro");
  return a / b;
}

for (const [a, b] of [[10, 2], [1, 0]]) {
  try {
    console.log(await diviser(a, b));
  } catch (err) {
    console.log(`Erreur : ${err.message}`);
  }
}
```

```text
5
Erreur : Division par zéro
```
"""

M2_L2 = r"""
## Manipuler des chemins : `node:path`

Avant de lire un fichier, il faut construire son **chemin**. Ne concaténez jamais des chemins à la main (`dossier + "/" + nom`) : le séparateur change selon le système (`/` sous Linux et macOS, `\` sous Windows). Le module `node:path` s'en charge :

```js
import path from "node:path";

const chemin = path.join("donnees", "2026", "..", "clients.json");
console.log(chemin);
console.log(path.basename(chemin));
console.log(path.extname(chemin));
console.log(path.dirname(chemin));
console.log(path.parse("/srv/app/rapport.pdf"));
```

```text
donnees/clients.json
clients.json
.json
donnees
{
  root: '/',
  dir: '/srv/app',
  base: 'rapport.pdf',
  ext: '.pdf',
  name: 'rapport'
}
```

- `join` assemble des morceaux et normalise le résultat (le `..` remonte d'un niveau) ;
- `basename`, `extname`, `dirname` extraient le nom, l'extension, le dossier ;
- `resolve` produit un chemin **absolu**, en partant du dossier courant si nécessaire.

## Relatif à quoi ?

Un chemin relatif comme `"donnees/clients.json"` est résolu à partir du **dossier courant** (*current working directory*, `process.cwd()`), c'est-à-dire le dossier **depuis lequel on a lancé** `node`, pas celui du script. Si vous lancez `node src/app.js` depuis la racine du projet, `"donnees"` désigne `./donnees`, pas `./src/donnees`.

Pour un fichier situé à côté du script, partez du dossier du module :

```js
import path from "node:path";

const fichierDonnees = path.join(import.meta.dirname, "donnees", "clients.json");
console.log(path.isAbsolute(fichierDonnees));
console.log(path.basename(fichierDonnees));
```

```text
true
clients.json
```

## Lire et écrire un fichier texte

Les fonctions de `node:fs/promises` renvoient des promesses. Les exemples de cette leçon travaillent dans un **dossier temporaire** créé avec `mkdtemp` (dans le dossier temporaire du système, `os.tmpdir()`), supprimé à la fin : une bonne habitude pour vos essais et vos tests.

```js
import { mkdtemp, writeFile, appendFile, readFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

const dossier = await mkdtemp(path.join(tmpdir(), "smk-"));
const journal = path.join(dossier, "journal.txt");

try {
  await writeFile(journal, "Démarrage\n", "utf8");       // crée ou remplace
  await appendFile(journal, "Connexion d'Amina\n", "utf8"); // ajoute à la fin
  const contenu = await readFile(journal, "utf8");
  console.log(contenu.trimEnd());
  console.log(`${contenu.split("\n").filter(Boolean).length} lignes`);
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
Démarrage
Connexion d'Amina
2 lignes
```

- Sans l'encodage `"utf8"`, `readFile` renvoie un **Buffer** (des octets bruts) au lieu d'une chaîne.
- `writeFile` **remplace** le contenu existant ; `appendFile` ajoute à la fin.
- Le bloc `finally` garantit le nettoyage, même en cas d'erreur.

## Enregistrer des données JSON

Un fichier JSON est la façon la plus simple de faire persister des données entre deux exécutions (le mini-projet l'utilisera). Deux fonctions utilitaires suffisent :

```js
import { mkdtemp, writeFile, readFile, rename, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

async function lireJson(fichier, defaut) {
  try {
    return JSON.parse(await readFile(fichier, "utf8"));
  } catch (err) {
    if (err.code === "ENOENT") return defaut; // premier lancement : pas encore de fichier
    throw err;
  }
}

async function ecrireJson(fichier, donnees) {
  const temporaire = `${fichier}.tmp`;
  await writeFile(temporaire, JSON.stringify(donnees, null, 2) + "\n", "utf8");
  await rename(temporaire, fichier); // remplacement en une seule opération
}

const dossier = await mkdtemp(path.join(tmpdir(), "smk-"));
const fichier = path.join(dossier, "compteur.json");
try {
  for (let i = 0; i < 3; i++) {
    const etat = await lireJson(fichier, { visites: 0 });
    etat.visites += 1;
    await ecrireJson(fichier, etat);
  }
  console.log(await readFile(fichier, "utf8"));
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
{
  "visites": 3
}
```

`JSON.stringify(donnees, null, 2)` indente le JSON pour le rendre lisible. Écrire d'abord dans un fichier temporaire puis le **renommer** évite de laisser un fichier à moitié écrit si le programme s'arrête en pleine écriture.

## Dossiers : créer, lister, inspecter

```js
import { mkdtemp, mkdir, writeFile, readdir, stat, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

const racine = await mkdtemp(path.join(tmpdir(), "smk-"));
try {
  await mkdir(path.join(racine, "factures", "2026"), { recursive: true });
  await writeFile(path.join(racine, "notes.txt"), "Réunion lundi");
  await writeFile(path.join(racine, "logo.png"), Buffer.alloc(2048));

  const entrees = await readdir(racine, { withFileTypes: true });
  entrees.sort((a, b) => a.name.localeCompare(b.name));
  for (const entree of entrees) {
    if (entree.isDirectory()) {
      console.log(`[dossier] ${entree.name}`);
    } else {
      const { size } = await stat(path.join(racine, entree.name));
      console.log(`[fichier] ${entree.name} (${size} octets)`);
    }
  }
} finally {
  await rm(racine, { recursive: true, force: true });
}
```

```text
[dossier] factures
[fichier] logo.png (2048 octets)
[fichier] notes.txt (14 octets)
```

- `mkdir(…, { recursive: true })` crée les dossiers intermédiaires et ne signale pas d'erreur si le dossier existe déjà ;
- `readdir` ne garantit pas l'ordre : triez si l'ordre compte ;
- `stat` donne la taille (en **octets** : « Réunion lundi » contient un caractère accentué codé sur 2 octets, d'où 14 octets pour 13 caractères), les dates de modification, etc. ;
- `rm(…, { recursive: true, force: true })` supprime un dossier et son contenu : à manier avec précaution.

## Les erreurs à connaître

| Code | Signification |
|---|---|
| `ENOENT` | le fichier ou le dossier n'existe pas |
| `EEXIST` | il existe déjà (création exclusive) |
| `EACCES` / `EPERM` | droits insuffisants |
| `EISDIR` | on attendait un fichier, c'est un dossier |
| `ENOTDIR` | on attendait un dossier, c'est un fichier |

Testez `err.code` plutôt que le texte du message, qui peut varier.

> Ne construisez jamais un chemin de fichier directement à partir d'une saisie de l'utilisateur : un nom comme `../../etc/passwd` permettrait de sortir du dossier prévu. Le module 5 montre comment s'en protéger.

## À retenir

- `path.join`, `basename`, `extname`, `dirname` : jamais de concaténation manuelle de chemins.
- Les chemins relatifs partent du dossier courant ; utilisez `import.meta.dirname` pour un fichier voisin du script.
- `readFile(…, "utf8")`, `writeFile` (remplace), `appendFile` (ajoute), `mkdir({ recursive: true })`, `readdir`, `stat`, `rm`.
- JSON : `JSON.parse` à la lecture, `JSON.stringify(…, null, 2)` à l'écriture ; fichier absent → `ENOENT` → valeur par défaut.
- Testez `err.code` et nettoyez vos fichiers temporaires dans un `finally`.

## Exercices

### Exercice 1 — Analyse de chemins

Pour `"/home/sofia/photos/vacances.2026.jpg"`, affichez le nom du fichier sans extension, l'extension et le nom du dossier parent (sans son chemin).

```solution-js
import path from "node:path";

const chemin = "/home/sofia/photos/vacances.2026.jpg";
const ext = path.extname(chemin);
console.log(path.basename(chemin, ext));
console.log(ext);
console.log(path.basename(path.dirname(chemin)));
```

```text
vacances.2026
.jpg
photos
```

### Exercice 2 — Carnet de contacts

Dans un dossier temporaire, ajoutez trois contacts à un fichier `contacts.json` (en relisant le fichier à chaque ajout), puis affichez les noms triés par ordre alphabétique.

```solution-js
import { mkdtemp, readFile, writeFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

const dossier = await mkdtemp(path.join(tmpdir(), "contacts-"));
const fichier = path.join(dossier, "contacts.json");

async function ajouter(contact) {
  let contacts = [];
  try {
    contacts = JSON.parse(await readFile(fichier, "utf8"));
  } catch (err) {
    if (err.code !== "ENOENT") throw err;
  }
  contacts.push(contact);
  await writeFile(fichier, JSON.stringify(contacts, null, 2));
}

try {
  await ajouter({ nom: "Lucas", email: "lucas@exemple.fr" });
  await ajouter({ nom: "Amina", email: "amina@exemple.fr" });
  await ajouter({ nom: "Karim", email: "karim@exemple.fr" });
  const contacts = JSON.parse(await readFile(fichier, "utf8"));
  console.log(contacts.map((c) => c.nom).sort());
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
[ 'Amina', 'Karim', 'Lucas' ]
```

### Exercice 3 — Fichiers texte d'un dossier

Créez dans un dossier temporaire les fichiers `a.txt` (« Bonjour »), `b.md` et `c.txt` (« Node »), puis affichez uniquement les fichiers `.txt` avec leur nombre de caractères.

```solution-js
import { mkdtemp, writeFile, readdir, readFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

const dossier = await mkdtemp(path.join(tmpdir(), "txt-"));
try {
  await writeFile(path.join(dossier, "a.txt"), "Bonjour");
  await writeFile(path.join(dossier, "b.md"), "# Titre");
  await writeFile(path.join(dossier, "c.txt"), "Node");

  const noms = (await readdir(dossier)).filter((n) => path.extname(n) === ".txt").sort();
  for (const nom of noms) {
    const texte = await readFile(path.join(dossier, nom), "utf8");
    console.log(`${nom} : ${texte.length} caractères`);
  }
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
a.txt : 7 caractères
c.txt : 4 caractères
```
"""

M2_L3 = r"""
## Le modèle événementiel

Une grande partie de Node.js repose sur les **événements** : un serveur émet un événement à chaque requête, un flux de fichier émet un événement à chaque morceau lu, un processus émet un événement à sa fin. Ces objets héritent tous de la classe **`EventEmitter`** du module `node:events`.

Le principe est celui des écouteurs du navigateur (`addEventListener`) :

- `on(nom, fonction)` : enregistrer un **écouteur** ;
- `emit(nom, ...valeurs)` : **émettre** l'événement, ce qui appelle tous ses écouteurs ;
- `once(nom, fonction)` : écouteur appelé une seule fois ;
- `off(nom, fonction)` : retirer un écouteur.

```js
import { EventEmitter } from "node:events";

const boutique = new EventEmitter();

boutique.on("commande", (client, montant) => {
  console.log(`Commande de ${client} : ${montant} €`);
});
boutique.on("commande", (client) => {
  console.log(`Email de confirmation envoyé à ${client}`);
});
boutique.once("ouverture", () => console.log("Boutique ouverte"));

boutique.emit("ouverture");
boutique.emit("ouverture");            // ignoré : écouteur « once » déjà utilisé
boutique.emit("commande", "Amina", 42);
console.log(boutique.listenerCount("commande"));
```

```text
Boutique ouverte
Commande de Amina : 42 €
Email de confirmation envoyé à Amina
2
```

Les écouteurs sont appelés **de façon synchrone**, dans l'ordre où ils ont été enregistrés.

## Créer ses propres émetteurs

On hérite d'`EventEmitter` pour qu'un objet annonce ce qui lui arrive, sans connaître ceux qui l'écoutent. Le code reste découplé : on peut ajouter un journal ou des statistiques sans modifier la classe.

```js
import { EventEmitter } from "node:events";

class Panier extends EventEmitter {
  #articles = [];

  ajouter(nom, prix) {
    this.#articles.push({ nom, prix });
    this.emit("ajout", nom);
    if (this.total() > 100) this.emit("seuil", this.total());
  }

  total() {
    return this.#articles.reduce((somme, a) => somme + a.prix, 0);
  }
}

const panier = new Panier();
panier.on("ajout", (nom) => console.log(`+ ${nom}`));
panier.once("seuil", (total) => console.log(`Livraison offerte (total ${total} €)`));

panier.ajouter("Clavier", 45);
panier.ajouter("Souris", 30);
panier.ajouter("Écran", 160);
panier.ajouter("Câble", 8);
```

```text
+ Clavier
+ Souris
+ Écran
Livraison offerte (total 235 €)
+ Câble
```

## L'événement spécial `error`

Si un émetteur émet `"error"` **sans écouteur** pour cet événement, Node.js lève l'erreur, ce qui arrête le programme s'il ne la capture pas. Ajoutez toujours un écouteur `error` sur les émetteurs qui peuvent échouer (flux, serveurs, connexions).

```js
import { EventEmitter } from "node:events";

const connexion = new EventEmitter();
try {
  connexion.emit("error", new Error("connexion perdue"));
} catch (err) {
  console.log(`Sans écouteur : erreur levée (${err.message})`);
}

connexion.on("error", (err) => console.log(`Écouteur : ${err.message}`));
connexion.emit("error", new Error("délai dépassé"));
```

```text
Sans écouteur : erreur levée (connexion perdue)
Écouteur : délai dépassé
```

## Les flux (*streams*)

`readFile` charge un fichier **entier** en mémoire. Pour un fichier de plusieurs gigaoctets, ou pour des données qui arrivent progressivement (une requête HTTP, un téléchargement), on utilise des **flux** : les données sont traitées **morceau par morceau** (*chunks*), avec une mémoire constante.

| Type | Rôle | Exemples |
|---|---|---|
| `Readable` | source de données | `fs.createReadStream`, requête HTTP reçue, `process.stdin` |
| `Writable` | destination | `fs.createWriteStream`, réponse HTTP, `process.stdout` |
| `Transform` | modifie les données au passage | compression (`node:zlib`), conversion |

Un flux lisible est **itérable de façon asynchrone** : `for await (const morceau of flux)` lit les morceaux un par un. Le module `node:readline` découpe un flux en **lignes** :

```js
import { mkdtemp, writeFile, rm } from "node:fs/promises";
import { createReadStream } from "node:fs";
import { createInterface } from "node:readline";
import { tmpdir } from "node:os";
import path from "node:path";

const dossier = await mkdtemp(path.join(tmpdir(), "smk-"));
const fichier = path.join(dossier, "ventes.csv");
try {
  await writeFile(fichier, "produit;quantite\nstylo;12\ncahier;5\nstylo;8\n");

  const lignes = createInterface({ input: createReadStream(fichier, "utf8"), crlfDelay: Infinity });
  const totaux = {};
  let premiere = true;
  for await (const ligne of lignes) {
    if (premiere) { premiere = false; continue; } // en-tête
    if (!ligne) continue;
    const [produit, quantite] = ligne.split(";");
    totaux[produit] = (totaux[produit] ?? 0) + Number(quantite);
  }
  console.log(totaux);
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
{ stylo: 20, cahier: 5 }
```

Seule une ligne à la fois est en mémoire : le même code traite un fichier de quelques octets ou de plusieurs gigaoctets.

## Enchaîner des flux avec `pipeline`

`pipeline` (de `node:stream/promises`) relie une source, des transformations et une destination, gère la **contre-pression** (*backpressure* : la source ralentit si la destination n'arrive pas à suivre) et propage les erreurs. Voici une transformation qui met le texte en majuscules :

```js
import { pipeline } from "node:stream/promises";
import { Readable, Transform, Writable } from "node:stream";

const source = Readable.from(["bonjour ", "depuis ", "un flux\n"]);

const majuscules = new Transform({
  transform(morceau, encodage, suite) {
    suite(null, morceau.toString().toUpperCase());
  },
});

const morceaux = [];
const destination = new Writable({
  write(morceau, encodage, suite) {
    morceaux.push(morceau.toString());
    suite();
  },
});

await pipeline(source, majuscules, destination);
console.log(morceaux.join("").trimEnd());
console.log(`${morceaux.length} morceaux traités`);
```

```text
BONJOUR DEPUIS UN FLUX
3 morceaux traités
```

En pratique, on écrit plus souvent `await pipeline(createReadStream("entree.log"), createGzip(), createWriteStream("entree.log.gz"))` pour compresser un fichier avec `node:zlib`, sans le charger en mémoire.

> Vous retrouverez les flux au module 3 : dans un serveur `node:http`, la **requête** est un flux lisible (son corps arrive par morceaux) et la **réponse** un flux inscriptible.

## À retenir

- `EventEmitter` : `on`, `once`, `off`, `emit` ; écouteurs appelés de façon synchrone, dans l'ordre.
- Héritez d'`EventEmitter` pour qu'un objet annonce ses changements sans dépendre de ses observateurs.
- Toujours un écouteur `error` : sans lui, l'erreur est levée et peut arrêter le programme.
- Les flux traitent les données morceau par morceau : `for await`, `readline` pour les lignes.
- `pipeline` relie les flux, gère la contre-pression et les erreurs.

## Exercices

### Exercice 1 — Un minuteur qui émet des événements

Créez une classe `CompteARebours` (héritant d'`EventEmitter`) dont la méthode `demarrer(n)` émet `"tic"` avec la valeur restante de `n` à 1, puis `"fin"`. Pour l'exercice, émettez les événements sans délai.

```solution-js
import { EventEmitter } from "node:events";

class CompteARebours extends EventEmitter {
  demarrer(n) {
    for (let i = n; i >= 1; i--) this.emit("tic", i);
    this.emit("fin");
  }
}

const minuteur = new CompteARebours();
minuteur.on("tic", (reste) => console.log(reste));
minuteur.on("fin", () => console.log("Terminé !"));
minuteur.demarrer(3);
```

```text
3
2
1
Terminé !
```

### Exercice 2 — Compter les erreurs d'un journal

Écrivez un fichier journal temporaire de cinq lignes, dont deux contiennent `ERREUR`, puis comptez-les en lisant le fichier ligne par ligne.

```solution-js
import { mkdtemp, writeFile, rm } from "node:fs/promises";
import { createReadStream } from "node:fs";
import { createInterface } from "node:readline";
import { tmpdir } from "node:os";
import path from "node:path";

const dossier = await mkdtemp(path.join(tmpdir(), "log-"));
const fichier = path.join(dossier, "app.log");
try {
  await writeFile(fichier, [
    "INFO démarrage",
    "ERREUR base indisponible",
    "INFO nouvelle tentative",
    "ERREUR délai dépassé",
    "INFO connecté",
  ].join("\n"));

  let erreurs = 0;
  const lignes = createInterface({ input: createReadStream(fichier, "utf8"), crlfDelay: Infinity });
  for await (const ligne of lignes) {
    if (ligne.includes("ERREUR")) erreurs++;
  }
  console.log(`${erreurs} erreurs`);
} finally {
  await rm(dossier, { recursive: true, force: true });
}
```

```text
2 erreurs
```

### Exercice 3 — Pourquoi un flux ?

Un service doit renvoyer à ses clients des fichiers vidéo de 2 Go. Expliquez pourquoi `readFile` est un mauvais choix et ce qu'il faut utiliser.

```solution-text
readFile charge le fichier entier en mémoire : 2 Go par téléchargement, multipliés par le nombre de clients
simultanés, saturent vite la mémoire du serveur, et rien n'est envoyé avant la fin de la lecture.
Avec un flux (createReadStream relié à la réponse HTTP par pipeline), le fichier est envoyé morceau par morceau :
la mémoire utilisée reste faible et constante, l'envoi commence immédiatement, et la contre-pression
ralentit la lecture si le client télécharge lentement.
```
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce que Node.js ?", None,
     ["Un framework web côté navigateur", "Un environnement d'exécution JavaScript en dehors du navigateur", "Un nouveau langage dérivé de JavaScript", "Une base de données JSON"], [1],
     "Node.js exécute du JavaScript hors du navigateur, avec le moteur V8 et un accès au système (fichiers, réseau)."),
    ("single", "Que vaut typeof document dans un script exécuté par Node.js ?", None,
     ["\"object\"", "\"function\"", "\"string\"", "\"undefined\""], [3],
     "Il n'y a pas de DOM dans Node.js : document n'existe pas, et typeof d'une variable inexistante renvoie \"undefined\"."),
    ("single", "Avec la commande node outil.js rapport.csv, où se trouve « rapport.csv » ?", None,
     ["process.argv[0]", "process.argv[1]", "process.argv[2]", "process.env.ARG"], [2],
     "Les deux premières cases de process.argv sont les chemins de node et du script ; les arguments commencent à l'indice 2."),
    ("single", "Comment signaler proprement l'échec d'un outil en ligne de commande ?", None,
     ["console.log(\"échec\")", "Afficher le message avec console.error et définir process.exitCode = 1", "Lancer une boucle infinie", "Appeler process.exit(0)"], [1],
     "Un code de sortie non nul indique l'échec aux autres programmes ; console.error écrit sur la sortie d'erreur. Le code 0 signifie au contraire le succès."),
    ("single", "Quelle ligne importe correctement la fonction prixTtc exportée par le fichier math.js voisin, en module ES ?", None,
     ["import prixTtc from \"math\";", "import { prixTtc } from \"./math.js\";", "const { prixTtc } = import(\"./math\");", "import { prixTtc } from \"./math\";"], [1],
     "Un export nommé s'importe entre accolades, et en module ES le chemin local commence par ./ et inclut l'extension .js."),
    ("multiple", "Parmi ces fichiers, lesquels sont toujours traités comme des modules ES, quel que soit le package.json ?", None,
     ["outil.mjs", "app.js", "ancien.cjs", "config.mjs"], [0, 3],
     "L'extension .mjs force le module ES et .cjs force CommonJS ; un fichier .js dépend du champ \"type\" du package.json."),
    ("single", "Que faut-il utiliser à la place de __dirname dans un module ES ?", None,
     ["process.cwd()", "import.meta.dirname", "module.dirname", "path.current"], [1],
     "__dirname est propre à CommonJS ; en module ES, import.meta.dirname (ou import.meta.url) désigne le dossier du module. process.cwd() est le dossier courant, qui peut être différent."),
    ("single", "Quel fichier doit être versionné pour garantir que tout le monde installe exactement les mêmes versions ?", None,
     ["node_modules", "package-lock.json", ".npmrc", "Aucun, npm le garantit seul"], [1],
     "package-lock.json enregistre les versions exactes ; node_modules ne se versionne jamais et se reconstruit avec npm ci."),
    ("single", "La dépendance est déclarée \"^1.4.2\". Quelle version npm peut-il installer ?", None,
     ["1.4.1", "2.0.0", "1.8.3", "0.9.0"], [2],
     "^1.4.2 accepte les versions de 1.4.2 inclus à 2.0.0 exclu : 1.8.3 convient ; 2.0.0 change de version majeure."),
    ("true_false", "Les outils utilisés seulement pendant le développement (linter, outils de test) se placent dans devDependencies.", None,
     ["Vrai", "Faux"], [0],
     "devDependencies regroupe les paquets inutiles à l'exécution en production ; on les ajoute avec npm install --save-dev."),
]

QUIZ_M2 = [
    ("single", "Dans quel ordre s'affichent les messages ?", "setTimeout(() => console.log(\"T\"), 0);\nPromise.resolve().then(() => console.log(\"P\"));\nconsole.log(\"S\");",
     ["T, P, S", "S, T, P", "P, S, T", "S, P, T"], [3],
     "Le code synchrone passe d'abord (S), puis les promesses résolues (P), puis les minuteurs, même avec un délai de 0 (T)."),
    ("single", "Pourquoi éviter readFileSync dans un serveur web ?", None,
     ["Il ne sait pas lire les fichiers texte", "Il bloque tout le programme pendant la lecture : les autres requêtes attendent", "Il est réservé à Windows", "Il ne renvoie jamais d'erreur"], [1],
     "Node.js n'a qu'un fil d'exécution pour votre code : une opération synchrone longue fige toutes les requêtes en cours."),
    ("single", "Que signifie le code d'erreur ENOENT ?", None,
     ["Droits insuffisants", "Le fichier ou le dossier n'existe pas", "Le fichier existe déjà", "Le disque est plein"], [1],
     "ENOENT (no such file or directory) indique un chemin inexistant ; EACCES signale des droits insuffisants et EEXIST un fichier déjà existant."),
    ("single", "Qu'affiche ce code ?", "async function f() { return 5; }\nconsole.log(f());",
     ["5", "undefined", "Promise { 5 }", "Une erreur"], [2],
     "Une fonction async renvoie toujours une promesse ; sans await, on affiche la promesse elle-même et non sa valeur."),
    ("multiple", "Quelles affirmations sur Promise.all sont exactes ?", None,
     ["Elle lance les opérations fournies en parallèle et attend qu'elles soient toutes terminées.", "Elle renvoie les résultats dans l'ordre des promesses fournies.", "Elle ignore les promesses rejetées.", "Elle échoue dès qu'une des promesses est rejetée."], [0, 1, 3],
     "Promise.all conserve l'ordre et rejette au premier échec ; c'est Promise.allSettled qui attend toutes les promesses, réussies ou non."),
    ("single", "Que produit path.join(\"a\", \"b\", \"..\", \"c.txt\") sous Linux ?", None,
     ["a/b/../c.txt", "a/c.txt", "/a/c.txt", "c.txt"], [1],
     "join assemble les morceaux puis normalise le chemin : « .. » annule « b », ce qui donne a/c.txt."),
    ("single", "Un chemin relatif comme \"donnees/clients.json\" est résolu à partir…", None,
     ["du dossier du fichier qui contient le code", "du dossier personnel de l'utilisateur", "du dossier courant, depuis lequel node a été lancé", "de la racine du disque"], [2],
     "Les chemins relatifs partent de process.cwd() ; pour un fichier voisin du script, on part de import.meta.dirname."),
    ("single", "Que se passe-t-il si un EventEmitter émet \"error\" alors qu'aucun écouteur n'est enregistré pour cet événement ?", None,
     ["Rien, l'événement est ignoré", "L'erreur est levée et arrête le programme si elle n'est pas capturée", "L'erreur est écrite dans un fichier journal", "L'événement est mis en attente"], [1],
     "L'événement error est spécial : sans écouteur, Node.js lève l'erreur. Il faut toujours écouter error sur les émetteurs qui peuvent échouer."),
    ("single", "Quel est le principal avantage d'un flux (stream) sur readFile pour un très gros fichier ?", None,
     ["Le fichier est compressé automatiquement", "Les données sont traitées morceau par morceau avec une mémoire constante", "La lecture devient synchrone", "Le fichier est chiffré"], [1],
     "Un flux ne charge jamais tout le fichier : chaque morceau est traité puis libéré, quelle que soit la taille du fichier."),
    ("true_false", "Dans un catch, il est conseillé de relancer (throw) les erreurs que l'on ne sait pas traiter.", None,
     ["Vrai", "Faux"], [0],
     "Avaler toutes les erreurs masque les vrais problèmes ; on ne traite que les cas prévus (ENOENT par exemple) et on relance les autres."),
]

MODULES = [
    {
        "position": 1,
        "title": "Le runtime, les modules et npm",
        "description": "Exécuter du JavaScript avec Node.js, organiser son code en modules et gérer un projet avec npm.",
        "status": "published",
        "lessons": [
            ("decouvrir-nodejs", "Découvrir Node.js",
             "Le runtime, le REPL, l'objet process, arguments et codes de sortie.", M1_L1, 40),
            ("modules-es-commonjs", "Modules ES et CommonJS",
             "Exporter, importer, modules intégrés node:, type module et import.meta.", M1_L2, 45),
            ("npm-package-json", "npm et package.json",
             "Dépendances, fichier de verrouillage, semver, scripts et sécurité des paquets.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Le runtime, les modules et npm", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Asynchrone, fichiers et flux",
        "description": "Comprendre la boucle d'événements, lire et écrire des fichiers, utiliser événements et flux.",
        "status": "published",
        "lessons": [
            ("asynchrone-nodejs", "L'asynchrone dans Node.js",
             "Boucle d'événements, rappels, promesses, async/await et Promise.all.", M2_L1, 45),
            ("fichiers-et-chemins", "Fichiers et chemins",
             "node:path, node:fs/promises, données JSON, dossiers et erreurs.", M2_L2, 45),
            ("evenements-et-flux", "Événements et flux",
             "EventEmitter, l'événement error, flux lisibles, readline et pipeline.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Asynchrone, fichiers et flux", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Serveur HTTP natif et API REST",
        "description": "Construire un serveur avec node:http, router les requêtes, lire du JSON et exposer une API REST.",
        "status": "published",
        "lessons": [
            ("serveur-http-natif", "HTTP et le module node:http",
             "Requêtes, réponses, codes de statut et premier serveur.", _m35.M3_L1, 45),
            ("routage-et-json", "Routage et corps JSON",
             "Analyser l'URL, router les requêtes, lire et valider un corps JSON.", _m35.M3_L2, 45),
            ("api-rest-native", "Une API REST JSON native",
             "Ressources, verbes, codes de statut et CRUD complet sans framework.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Serveur HTTP natif et API REST", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Express",
        "description": "Structurer une API avec Express : routes, routeurs, middleware, validation et gestion des erreurs.",
        "status": "published",
        "lessons": [
            ("premiers-pas-express", "Premiers pas avec Express",
             "Application, routes, paramètres, réponses JSON et routeurs.", _m35.M4_L1, 45),
            ("middleware-express", "Les middleware",
             "La chaîne de traitement, express.json, journalisation et ordre des middleware.", _m35.M4_L2, 45),
            ("validation-erreurs-express", "Validation et gestion des erreurs",
             "Valider les entrées, erreurs HTTP, middleware d'erreur et 404.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Express", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Sécurité et mini-projet",
        "description": "Configurer par variables d'environnement, sécuriser les entrées, authentifier, puis construire une API de tâches.",
        "status": "published",
        "lessons": [
            ("configuration-environnement", "Configuration et variables d'environnement",
             "process.env, fichiers .env, validation de la configuration et secrets.", _m35.M5_L1, 40),
            ("securite-authentification", "Sécurité des entrées et authentification",
             "Liste blanche, traversée de chemins, mots de passe hachés et jetons.", _m35.M5_L2, 45),
            ("mini-projet-api-taches", "Mini-projet : une API de tâches",
             "Une API Express complète : configuration, dépôt JSON, validation, authentification.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — Sécurité et mini-projet", _m35.QUIZ_M5),
    },
]
