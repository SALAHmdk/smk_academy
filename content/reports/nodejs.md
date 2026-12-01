# Node.js — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 660 min pour 660 annoncées).
  Métadonnées reprises du catalogue (sous-titre, 3 objectifs et prérequis inchangés).
- `validate_course.py` : OK. `check_code_blocks.py` : 76 blocs vérifiés, 20 avertissements, 0 échec.
  Sur 96 blocs `js` / `solution-js`, 66 sont suivis d'un bloc `text` et comparés à leur sortie réelle (Node.js 22).
  Les 30 autres n'ont pas de sortie attendue ; 10 d'entre eux s'exécutent sans erreur (modules qui ne font
  qu'exporter, middleware isolés). `node --check` passe sur les 96 blocs.
- Les 20 avertissements sont tous attendus :
  - 9 × `Cannot find package 'express'` : Express n'est pas installé ; le code est relu (voir plus bas) ;
  - 1 × `ReferenceError: app is not defined` : fragment de routes Express sans sa déclaration `app` ;
  - 3 × `délai dépassé` : serveurs `node:http` qui restent à l'écoute (M3 L1 serveur et exercice `/heure`,
    M3 L2 serveur JSON) ; chaque bloc occupe le port 3000 pendant 20 s au moment du contrôle ;
  - 5 × module local introuvable (`./math.js`, `./logger.js`, `./api.js`, `../jetons.js`, `./config.js`) :
    exemples à plusieurs fichiers ;
  - 1 × `module is not defined in ES module scope` : exemple CommonJS (`math.cjs`) volontaire ;
  - 1 × `fetch failed` : `client.js` (M3 L3) suppose le serveur lancé.
- Serveurs vérifiés hors du dépôt (`/tmp`, port 3901, démarrage → curl → arrêt) : les 4 serveurs `node:http`
  (M3 L1 avec arrêt sur SIGINT, exercice `/heure` avec 405 + `Allow`, M3 L2 serveur JSON, M3 L3 API REST + `client.js`).
  Toutes les sorties curl de ces leçons ont été remplacées par la vraie sortie (y compris `Transfer-Encoding: chunked`
  dans la réponse de `curl -i`, et les `Content-Length` 26 / 47 de l'exemple HTTP brut).
- Non exécutable ici : Express (blocs relus : routes, `Router`, middleware, `express.json`, gestionnaire
  d'erreurs à 4 paramètres, rejets `async` transmis par Express 5). Pour le mini-projet, la logique a en plus été
  testée hors dépôt avec une imitation minimale d'Express écrite pour l'occasion. Cet essai vérifie
  config/validation/dépôt/auth/routes et les réponses curl annoncées, mais **pas le comportement réel d'Express**.
  Les blocs `bash`, `json`, `sql` et `text` ne sont pas exécutés.
- Points d'attention pour la relecture :
  - Comportements d'Express 5 décrits de mémoire : `req.body` à `undefined` sans corps, rejets `async` transmis,
    `err.type === "entity.parse.failed"` / `err.status` de `express.json()`, limite par défaut de 100 ko,
    `req.query` qui devient un tableau quand un paramètre est répété, `res.location()` chaînable.
    La version `"express": "^5.1.0"` est présentée comme un exemple (« le numéro dépend de la version publiée »).
  - Fonctions présentées comme propres aux « versions récentes de Node.js », sans numéro de version précis :
    `import.meta.dirname`, `process.loadEnvFile`, `node --env-file`, `fetch` global.
    `require(esm)` est décrit comme « soumis à des conditions selon les versions ».
  - Le jeton HMAC de M5 L2 est explicitement une démonstration ; la leçon renvoie à JWT et à des bibliothèques
    reconnues (jose, jsonwebtoken) pour la production. scrypt est présenté avec bcrypt et argon2.
  - Longueur : 5 leçons dépassent la cible de 11 000 caractères (M3 L2 11 035, M3 L3 ~12 900, M4 L3 ~12 000,
    M5 L2 ~13 300, mini-projet ~15 950 ; le validateur accepte 16 000). Le mini-projet a été raccourci pour passer
    sous la limite : son exercice sur `node:test` est devenu une piste « pour aller plus loin ».
  - Paquets de la communauté (helmet, cors, morgan, express-rate-limit, zod, joi, express-validator, dotenv)
    seulement nommés, sans détail d'API.
