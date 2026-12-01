# Next.js — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durées : 660 min au total, 40 à 45 min par leçon)
- Fichiers : `content/nextjs.py` (COURSE, M1–M2, quiz 1–2, MODULES), `content/nextjs_m3_m5.py` (M3–M5, quiz 3–5),
  export `content/build/nextjs.json`.
- Version de référence : Next.js 16.4.3 (celle de SMK Academy). Les points dépendant de la version ont été vérifiés
  dans la documentation embarquée `node_modules/next/dist/docs` et sont signalés dans les leçons par « Selon la version ».

## Contrôles exécutés

- `python3 scripts/check_code_blocks.py content/build/nextjs.json` : **28 blocs vérifiés, 0 avertissement, 0 échec**
  (blocs ```ts / ```solution-ts compilés avec `tsc --strict` puis exécutés avec Node.js, sortie comparée au bloc ```text).
- `python3 scripts/validate_course.py content/build/nextjs.json` : **OK**.
- Structure : `5 [3, 3, 3, 3, 3] [10, 10, 10, 10, 10]`.
- `check_web_course.mjs` : sans objet (pas de HTML/CSS autonome).

## Blocs ```tsx (non exécutés par le contrôle) : vérification faite hors du dépôt

- Tous les blocs ```tsx / ```solution-tsx portant un nom de fichier en commentaire ont été extraits dans `/tmp`
  (un projet par leçon) et vérifiés par `tsc --strict` contre les types réels de Next.js 16.4.3 et React 19.3.
  Les seules erreurs restantes venaient des modules factices (`@/lib/*` sans types, exemples répartis sur deux
  exercices). Elles ne concernent pas le code montré. Le dossier temporaire a été supprimé.
- Le **mini-projet** (blog avec recherche) a été assemblé tel quel dans `/tmp` : `next build` réussit
  (accueil et API dynamiques, 3 articles pré-rendus via `generateStaticParams`). Avec `next start`, j'ai vérifié
  ce qui suit : recherche `DONNEES` → 2 résultats, `?q=xyz` → message « Aucun article », `/articles/inexistant`
  → 404, titre « … · Carnet Next.js », saisie `<script>` affichée échappée. L'exercice « recherche instantanée »
  (Client Component avec `useSearchParams`) a seulement été vérifié par `tsc`, pas dans le navigateur.
- Fragments volontairement non autonomes (sans nom de fichier) : quelques extraits de 1 à 3 lignes
  (`Promise.all`, options de `fetch`, prop incorrecte en commentaire).

## Non exécutable ici

- Blocs ```bash (commandes `npx create-next-app`, `npm run …`, `curl`) et ```toml (`netlify.toml` simplifié) : relus.
  Seuls `npm run build`/`next start` et `curl` ont été réellement exécutés, et seulement pour le mini-projet.
- Aucun déploiement réel. Les options d'hébergement sont décrites de façon générale, d'après la documentation
  embarquée de Next.js 16.

## Points d'attention pour la relecture

- **error.tsx** : la leçon enseigne `reset` (utilisé par SMK Academy) et signale que les versions récentes de
  Next.js 16 ajoutent `retry`. D'après la doc embarquée : `unstable_retry` en 16.2, `retry` stable en 16.3. La
  doc 16.4 type `error` en `unknown`, alors que la leçon garde `Error & { digest?: string }` comme le dépôt.
  La compilation passe, mais c'est à harmoniser si l'on veut suivre la doc à la lettre.
- **Cache** : la leçon décrit d'abord le modèle sans Cache Components (`cacheComponents: false`, comme le dépôt),
  puis donne un aperçu de `"use cache"`/`cacheLife`/`cacheTag`. Elle indique que `create-next-app` peut, selon la
  version, activer Cache Components d'office (la doc 16.4 le dit), sans plus de précision.
- **revalidateTag(tag, "max")** à deux arguments et **updateTag** sont présentés comme propres à Next.js 16
  (la forme à un argument est dépréciée d'après la doc).
- **Proxy** : renommage `middleware` → `proxy` et runtime Node.js par défaut en v16 (d'après la doc).
  `next/form` est présenté comme « disponible depuis Next.js 15 ». Je ne l'ai pas revérifié dans l'historique
  de version.
- La démonstration HMAC (leçon authentification) annote `Uint8Array<ArrayBuffer>`. Cette syntaxe générique
  demande un TypeScript récent (≥ 5.7). Elle a été compilée avec le `tsc` 7 du contrôle.
- Le mini-projet fait 15 152 caractères, au-dessus de la cible de 11 000 de la consigne, mais sous la limite
  de 16 000 de `validate_course.py`. Il se termine par « Pour aller plus loin » (2 exercices corrigés).
- Les références au code de SMK Academy (chemins `src/...`, `getCurrentUser`, `netlify.toml`, en-têtes de
  sécurité) ont été recopiées depuis le dépôt. Aucun secret n'est cité.
- Le `next build` de vérification a affiché une alerte de sécurité recommandant de mettre à jour Next.js 16.4.3
  (avec une commande `next upgrade`). Aucune mise à jour n'a été faite (consigne : pas d'installation). Ce point
  est à transmettre au propriétaire.
