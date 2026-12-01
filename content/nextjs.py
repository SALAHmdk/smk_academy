"""Contenu de la formation « Next.js » (SMK Academy).

Blocs ```tsx pour les composants et fichiers Next.js (non exécutés par le contrôle automatique, vérifiés
par compilation TypeScript hors du dépôt), ```ts pour la logique TypeScript autonome (exécutée par
scripts/check_code_blocks.py quand un bloc ```text la suit), ```bash pour les commandes.
Version de référence : Next.js 16 (App Router), celle qu'utilise SMK Academy.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("nextjs_m3_m5", _Path(__file__).with_name("nextjs_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "nextjs",
    "title": "Next.js",
    "subtitle": "Applications React rendues côté serveur.",
    "description": (
        "Next.js est un framework React qui rend les pages côté serveur, organise les routes par dossiers "
        "et réunit interface et logique serveur dans un même projet. Cette formation suit l'App Router : "
        "pages, layouts, états de chargement et d'erreur, Server et Client Components, récupération de "
        "données et cache, Server Actions, routes dynamiques et API, principes d'authentification et "
        "déploiement. Elle se termine par un mini-projet de blog avec recherche ; chaque module se clôt "
        "par un quiz noté sur 20."
    ),
    "category": "Développement web",
    "category_slug": "developpement-web",
    "topic": "Next.js",
    "cover_label": "Nx",
    "level": "avance",
    "duration_minutes": 660,
    "objectives": [
        "Utiliser l'App Router : pages, layouts, chargement et erreurs",
        "Charger des données côté serveur et maîtriser le cache",
        "Modifier des données avec les Server Actions et exposer une API",
        "Déployer une application",
    ],
    "prerequisites": ["React (composants, props, état et hooks)"],
    "status": "published",
    "is_premium": False,
    "position": 24,
}

# ---------------------------------------------------------------------------
# Module 1 — Les fondations de l'App Router
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que Next.js ?

**React** est une bibliothèque pour construire des interfaces à partir de composants. Elle ne dit rien de la façon d'organiser les pages, de charger les données ou de mettre l'application en ligne. **Next.js** est un **framework** (un cadre de travail complet) construit autour de React qui répond à ces questions :

| Besoin | Avec React seul | Avec Next.js |
|---|---|---|
| Plusieurs pages | bibliothèque de routage à ajouter | routage par **dossiers** intégré |
| Premier affichage | HTML presque vide, puis JavaScript | HTML **rendu sur le serveur** |
| Accès à une base de données | API séparée à écrire | code serveur dans le même projet |
| Optimisations (images, polices, découpage du JavaScript) | à configurer | fournies |

L'idée centrale : une partie de vos composants s'exécute **sur le serveur**. Le navigateur reçoit du HTML déjà rempli, lisible immédiatement et par les moteurs de recherche, puis React rend la page interactive.

> Cette formation suppose que vous connaissez React : composants, props, `useState`, `useEffect`. Nous ne revenons pas sur ces bases.

## App Router et Pages Router

Next.js propose deux systèmes de routage :

- le **Pages Router** (dossier `pages/`), historique, encore présent dans de nombreux projets ;
- l'**App Router** (dossier `app/`), plus récent, fondé sur les **Server Components** de React.

Cette formation traite **uniquement l'App Router**, recommandé pour les nouveaux projets. Si vous lisez un tutoriel qui parle de `getServerSideProps` ou `getStaticProps`, il s'agit du Pages Router.

## Quelle version ?

Next.js évolue vite et certaines API changent d'une version majeure à l'autre. Les exemples de cette formation ciblent **Next.js 16**, la version utilisée par SMK Academy elle-même (une application App Router). Vérifiez toujours la version de votre projet :

```bash
npm ls next
```

Lorsque le comportement d'une API dépend de la version, nous le signalons par une note. Depuis la version 16, le paquet `next` installé contient aussi sa propre documentation (dossier `node_modules/next/dist/docs`) : c'est la référence la plus fiable pour **votre** version.

## Créer un projet

L'outil officiel crée un projet complet :

```bash
npx create-next-app@latest mon-blog
cd mon-blog
npm run dev
```

L'assistant pose quelques questions (TypeScript, ESLint, Tailwind CSS, dossier `src/`…) ; les questions et les réglages par défaut **varient selon la version**. Choisissez TypeScript : tous nos exemples l'utilisent. `npm run dev` lance le **serveur de développement**, accessible sur `http://localhost:3000` ; il recharge la page à chaque modification.

Les trois scripts de `package.json` à connaître :

| Script | Commande | Rôle |
|---|---|---|
| `dev` | `next dev` | développement, rechargement automatique |
| `build` | `next build` | compilation optimisée pour la production |
| `start` | `next start` | lance l'application compilée |

## La structure d'un projet

```text
mon-blog/
├── app/
│   ├── layout.tsx      ← mise en page racine (obligatoire)
│   ├── page.tsx        ← page d'accueil, URL /
│   └── globals.css
├── public/             ← fichiers servis tels quels (/logo.png)
├── next.config.ts      ← configuration de Next.js
├── package.json
└── tsconfig.json
```

Si vous avez choisi l'option `src/`, le dossier `app/` se trouve dans `src/app/` (c'est le cas de SMK Academy). Le fonctionnement est identique.

## Le routage par dossiers

Dans l'App Router, **chaque dossier de `app/` est un segment d'URL**, et un dossier devient une page visible lorsqu'il contient un fichier `page.tsx` :

| Fichier | URL |
|---|---|
| `app/page.tsx` | `/` |
| `app/a-propos/page.tsx` | `/a-propos` |
| `app/blog/page.tsx` | `/blog` |
| `app/blog/[slug]/page.tsx` | `/blog/premier-article`, `/blog/autre`… |

Les crochets `[slug]` désignent un **segment dynamique** (module 4). Les autres fichiers d'un dossier (composants, utilitaires) ne créent **pas** de page : seul `page.tsx` est publié.

Cette règle est assez simple pour être écrite en quelques lignes de TypeScript :

```ts
function urlDepuisFichier(fichier: string): string | null {
  const parties = fichier.split("/");
  const nom = parties[parties.length - 1];
  if (parties[0] !== "app" || nom !== "page.tsx") return null;
  return "/" + parties.slice(1, -1).join("/");
}

const fichiers = ["app/page.tsx", "app/a-propos/page.tsx", "app/blog/[slug]/page.tsx", "app/blog/carte.tsx"];
for (const f of fichiers) {
  console.log(`${f} -> ${urlDepuisFichier(f)}`);
}
```

```text
app/page.tsx -> /
app/a-propos/page.tsx -> /a-propos
app/blog/[slug]/page.tsx -> /blog/[slug]
app/blog/carte.tsx -> null
```

## Votre première page

Une page est un composant React exporté **par défaut** :

```tsx
// app/a-propos/page.tsx
export default function AProposPage() {
  return (
    <main>
      <h1>À propos</h1>
      <p>Ce blog présente nos notes sur Next.js.</p>
    </main>
  );
}
```

Enregistrez, puis ouvrez `http://localhost:3000/a-propos` : la page existe, sans aucune configuration de routes. Affichez le code source de la page (`Ctrl+U`) : le texte figure **déjà dans le HTML** envoyé par le serveur.

## À retenir

- Next.js est un framework React : routage par dossiers, rendu serveur, code serveur et optimisations intégrés.
- Nous utilisons l'**App Router** (dossier `app/`), pas le Pages Router (`pages/`).
- Les API évoluent : vérifiez la version (`npm ls next`) ; nos exemples ciblent Next.js 16.
- `npm run dev` pour développer, `npm run build` puis `npm run start` pour la production.
- Un dossier de `app/` est un segment d'URL ; seul `page.tsx` le rend accessible.

## Exercices

### Exercice 1 — Quelle URL ?

Donnez l'URL correspondant à chacun de ces fichiers, ou indiquez qu'il ne crée pas de page : `app/contact/page.tsx`, `app/blog/archives/page.tsx`, `app/blog/utils.ts`, `app/page.tsx`.

```solution-text
app/contact/page.tsx          → /contact
app/blog/archives/page.tsx    → /blog/archives
app/blog/utils.ts             → aucune page (seul page.tsx est publié)
app/page.tsx                  → / (page d'accueil)
```

### Exercice 2 — Une page « Contact »

Créez la page `/contact` qui affiche un titre « Contact » et l'adresse `contact@exemple.fr` dans un lien `mailto:`.

```solution-tsx
// app/contact/page.tsx
export default function ContactPage() {
  return (
    <main>
      <h1>Contact</h1>
      <p>
        Écrivez-nous : <a href="mailto:contact@exemple.fr">contact@exemple.fr</a>
      </p>
    </main>
  );
}
```

### Exercice 3 — Les bons scripts

Vous voulez vérifier que votre application se compile pour la production, puis la tester localement comme en production. Quelles commandes lancez-vous ?

```solution-text
npm run build    (next build : compilation optimisée ; échoue en cas d'erreur de type ou de compilation)
npm run start    (next start : sert l'application compilée sur http://localhost:3000)
npm run dev ne convient pas : il sert une version de développement, non optimisée.
```
"""

M1_L2 = r"""
## La page et le layout

Deux fichiers spéciaux structurent l'interface :

- **`page.tsx`** : le contenu propre à une URL ;
- **`layout.tsx`** : une **mise en page partagée** qui entoure toutes les pages de son dossier et de ses sous-dossiers.

Un layout reçoit la prop `children`, qui contient la page (ou le layout enfant) à afficher :

```tsx
// app/layout.tsx
import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Mon blog",
  description: "Notes et tutoriels sur Next.js.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr">
      <body>
        <header>Mon blog</header>
        <main>{children}</main>
        <footer>© Mon blog</footer>
      </body>
    </html>
  );
}
```

Le **layout racine** (`app/layout.tsx`) est **obligatoire** et doit contenir les balises `<html>` et `<body>` : Next.js ne les ajoute pas pour vous. Pensez à l'attribut `lang="fr"` pour l'accessibilité.

## Layouts imbriqués

Chaque dossier peut avoir son propre layout. Les layouts **s'emboîtent** :

```text
app/layout.tsx            ← <html>, en-tête, pied de page
└── app/blog/layout.tsx   ← barre latérale du blog
    └── app/blog/page.tsx ← liste des articles
```

```tsx
// app/blog/layout.tsx
export default function BlogLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="grille-blog">
      <aside>Catégories</aside>
      <section>{children}</section>
    </div>
  );
}
```

Sur `/blog`, Next.js rend `RootLayout` → `BlogLayout` → `page`. Sur `/a-propos`, seul le layout racine s'applique.

Point important : lors d'une navigation entre deux pages qui partagent un layout, **le layout n'est pas re-rendu** et son état est conservé (un champ de saisie ou une barre latérale ouverte restent tels quels). Seule la partie qui change est remplacée.

## Naviguer avec `<Link>`

Pour passer d'une page à l'autre, utilisez le composant `Link` de `next/link` plutôt qu'une balise `<a>` simple :

```tsx
// app/components/navigation.tsx
import Link from "next/link";

export function Navigation() {
  return (
    <nav aria-label="Navigation principale">
      <Link href="/">Accueil</Link>
      <Link href="/blog">Blog</Link>
      <Link href="/a-propos">À propos</Link>
    </nav>
  );
}
```

`Link` produit une vraie balise `<a>` (le lien fonctionne même sans JavaScript), mais quand JavaScript est chargé :

- la navigation se fait **côté client**, sans recharger toute la page ;
- les layouts partagés sont conservés ;
- les pages liées visibles à l'écran peuvent être **préchargées** (*prefetching*) en production, ce qui rend le clic quasi instantané.

Pour une navigation déclenchée par du code (après une action, par exemple), on utilise `useRouter()` de `next/navigation` dans un Client Component (module 2), ou `redirect()` côté serveur (module 4).

> Pour un lien vers un **autre site**, une balise `<a>` classique suffit.

## Les métadonnées

Le titre de l'onglet, la description pour les moteurs de recherche ou l'image de partage sont des **métadonnées**. Dans l'App Router, on les déclare en exportant un objet `metadata` depuis un `layout.tsx` ou un `page.tsx` :

```tsx
// app/a-propos/page.tsx
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "À propos",
  description: "Qui écrit ce blog et pourquoi.",
};

export default function AProposPage() {
  return <h1>À propos</h1>;
}
```

Les métadonnées d'une page **complètent ou remplacent** celles des layouts parents. Un **modèle de titre** évite de répéter le nom du site ; SMK Academy l'utilise dans son layout racine :

```tsx
// app/layout.tsx (extrait)
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: {
    default: "Mon blog",
    template: "%s · Mon blog",
  },
};
```

Avec ce modèle, la page « À propos » aura pour titre « À propos · Mon blog ». Pour des métadonnées qui dépendent des données (le titre d'un article), on utilise la fonction `generateMetadata` (module 4).

## Organiser le dossier `app/`

Quelques conventions évitent qu'un dossier ne devienne une URL par erreur :

| Convention | Exemple | Effet |
|---|---|---|
| **Groupe de routes** `(nom)` | `app/(site)/a-propos/page.tsx` | le dossier n'apparaît pas dans l'URL : `/a-propos` |
| **Dossier privé** `_nom` | `app/_composants/carte.tsx` | exclu du routage |
| Fichiers hors `app/` | `components/`, `lib/` | jamais routés |

Les groupes de routes servent surtout à donner **des layouts différents** à des pages de même niveau : par exemple `(site)` avec en-tête et pied de page, `(auth)` avec une mise en page épurée pour la connexion.

Dans SMK Academy, les composants sont rangés dans `src/components/` et les utilitaires dans `src/lib/`, hors de `app/` : c'est une organisation courante et claire.

## À retenir

- `page.tsx` = contenu d'une URL ; `layout.tsx` = mise en page partagée qui reçoit `children`.
- Le layout racine est obligatoire et contient `<html>` et `<body>`.
- Les layouts s'emboîtent et conservent leur état pendant la navigation.
- `<Link href="…">` pour les liens internes : navigation côté client et préchargement.
- `export const metadata` pour le titre et la description ; `title.template` pour un suffixe commun.
- `(groupe)` n'apparaît pas dans l'URL ; `_dossier` est exclu du routage.

## Exercices

### Exercice 1 — URL avec groupes de routes

Complétez la fonction précédente pour qu'elle ignore les groupes de routes (dossiers entre parenthèses) et testez-la.

```solution-ts
function urlDepuisFichier(fichier: string): string | null {
  const parties = fichier.split("/");
  if (parties[0] !== "app" || parties[parties.length - 1] !== "page.tsx") return null;
  const segments = parties.slice(1, -1).filter((s) => !(s.startsWith("(") && s.endsWith(")")));
  return "/" + segments.join("/");
}

console.log(urlDepuisFichier("app/(site)/a-propos/page.tsx"));
console.log(urlDepuisFichier("app/(auth)/connexion/page.tsx"));
console.log(urlDepuisFichier("app/(site)/page.tsx"));
```

```text
/a-propos
/connexion
/
```

### Exercice 2 — Un layout pour le blog

Écrivez `app/blog/layout.tsx` qui affiche, au-dessus du contenu, un lien « Tous les articles » vers `/blog`, et définit le titre « Blog » pour les pages du dossier.

```solution-tsx
// app/blog/layout.tsx
import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Blog" };

export default function BlogLayout({ children }: { children: React.ReactNode }) {
  return (
    <div>
      <p>
        <Link href="/blog">Tous les articles</Link>
      </p>
      {children}
    </div>
  );
}
```

### Exercice 3 — Où est l'erreur ?

Un développeur crée `app/layout.tsx` qui renvoie seulement `<div>{children}</div>`. Que se passe-t-il et comment corriger ?

```solution-text
Le layout racine doit contenir les balises <html> et <body> : Next.js ne les ajoute pas.
Correction : renvoyer <html lang="fr"><body>{children}</body></html> (en gardant la <div> à l'intérieur du <body> si besoin).
```
"""

M1_L3 = r"""
## Les états d'une page

Une page qui charge des données peut être **en cours de chargement**, **en erreur** ou **introuvable**. L'App Router associe un fichier spécial à chacun de ces états :

| Fichier | Rôle | Composant |
|---|---|---|
| `loading.tsx` | affiché pendant le chargement du segment | Server ou Client |
| `error.tsx` | affiché si une erreur survient pendant le rendu | **Client obligatoire** |
| `not-found.tsx` | affiché quand la ressource n'existe pas | Server ou Client |

Ces fichiers s'appliquent à leur dossier **et à ses sous-dossiers**, comme les layouts.

## `loading.tsx` : l'écran de chargement

```tsx
// app/blog/loading.tsx
export default function Chargement() {
  return <p aria-busy="true">Chargement des articles…</p>;
}
```

Next.js enveloppe automatiquement la page du dossier dans une **frontière `<Suspense>`** de React, avec `loading.tsx` comme contenu de remplacement (*fallback*). Concrètement :

1. l'utilisateur clique sur un lien vers `/blog` ;
2. le layout s'affiche aussitôt, avec le contenu de `loading.tsx` à la place de la page ;
3. dès que la page est prête, elle **remplace** l'écran de chargement.

Le serveur envoie le HTML **par morceaux** (*streaming*) : l'utilisateur voit quelque chose immédiatement au lieu d'attendre la page complète. Le module 3 montre comment placer des frontières `<Suspense>` plus fines, autour d'une seule partie de la page.

> Un bon écran de chargement reprend la forme du contenu attendu (un « squelette » gris de la liste), ce qui évite que la page ne « saute » à l'arrivée des données.

## `error.tsx` : rattraper une erreur

Si un composant lève une exception pendant le rendu, le fichier `error.tsx` le plus proche remplace le segment fautif ; le reste de l'application (layouts parents, navigation) continue de fonctionner.

```tsx
// app/blog/error.tsx
"use client";

export default function ErreurBlog({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <div role="alert">
      <h2>Les articles n'ont pas pu être chargés</h2>
      <p>Réessayez dans un instant.</p>
      {error.digest && <p>Référence : {error.digest}</p>}
      <button type="button" onClick={() => reset()}>
        Réessayer
      </button>
    </div>
  );
}
```

Points essentiels :

- `error.tsx` **doit** commencer par `"use client"` : c'est une frontière d'erreur React, qui n'existe que côté client (module 2) ;
- en production, le message d'une erreur levée **sur le serveur** n'est pas transmis au navigateur, pour ne pas divulguer d'informations sensibles : l'utilisateur ne voit qu'un message générique et un identifiant `digest`, qui permet de retrouver l'erreur dans les journaux du serveur ;
- la fonction passée en prop permet de **réessayer** le rendu.

> **Selon la version.** Jusqu'à Next.js 16.2, cette fonction s'appelle `reset`. Les versions récentes de Next.js 16 ajoutent une prop `retry`, qui recharge aussi les données du segment ; `reset` reste disponible. Le type exact de la prop `error` a lui aussi évolué : consultez la documentation de votre version. SMK Academy (Next.js 16) utilise `reset` dans `src/app/error.tsx`.

`error.tsx` ne rattrape **pas** les erreurs du `layout.tsx` du même dossier (il est placé à l'intérieur de ce layout). Pour les erreurs du layout racine, Next.js prévoit un fichier `app/global-error.tsx`, qui doit contenir ses propres balises `<html>` et `<body>`.

## `not-found.tsx` et la fonction `notFound()`

Une URL qui ne correspond à aucune page affiche `app/not-found.tsx` (ou une page 404 par défaut). Vous pouvez aussi **déclencher** cet état vous-même, par exemple quand un article demandé n'existe pas, avec `notFound()` de `next/navigation` :

```tsx
// app/blog/[slug]/page.tsx (aperçu, détaillé au module 4)
import { notFound } from "next/navigation";
import { trouverArticle } from "@/lib/articles";

export default async function ArticlePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const article = trouverArticle(slug);
  if (!article) notFound();
  return <h1>{article.titre}</h1>;
}
```

```tsx
// app/blog/[slug]/not-found.tsx
import Link from "next/link";

export default function ArticleIntrouvable() {
  return (
    <div>
      <h2>Cet article n'existe pas</h2>
      <Link href="/blog">Revenir à la liste</Link>
    </div>
  );
}
```

`notFound()` interrompt le rendu (inutile d'écrire `return` après) et renvoie un **code HTTP 404**, ce qui indique aux moteurs de recherche que la page n'existe pas.

## L'ordre d'imbrication

Pour un même dossier, Next.js emboîte les fichiers spéciaux dans cet ordre :

```text
layout.tsx
└── error.tsx        (frontière d'erreur)
    └── loading.tsx  (frontière Suspense)
        └── not-found.tsx
            └── page.tsx
```

Conséquences pratiques :

- une erreur dans `page.tsx` est rattrapée par `error.tsx` **du même dossier** ;
- une erreur dans `layout.tsx` est rattrapée par l'`error.tsx` **du dossier parent** ;
- l'écran de chargement s'affiche **à l'intérieur** du layout, qui reste visible.

On peut simuler cette remontée : le segment fautif cherche la frontière d'erreur la plus proche en remontant vers la racine.

```ts
type Segment = { nom: string; aUnFichierErreur: boolean };

function frontiereQuiRattrape(chemin: Segment[], indexFautif: number, dansLeLayout: boolean): string {
  // Une erreur du layout d'un segment remonte au parent ; une erreur de la page reste dans le segment.
  const depart = dansLeLayout ? indexFautif - 1 : indexFautif;
  for (let i = depart; i >= 0; i--) {
    if (chemin[i].aUnFichierErreur) return `${chemin[i].nom}/error.tsx`;
  }
  return "app/global-error.tsx";
}

const chemin: Segment[] = [
  { nom: "app", aUnFichierErreur: true },
  { nom: "app/blog", aUnFichierErreur: true },
  { nom: "app/blog/[slug]", aUnFichierErreur: false },
];
console.log(frontiereQuiRattrape(chemin, 2, false));
console.log(frontiereQuiRattrape(chemin, 1, false));
console.log(frontiereQuiRattrape(chemin, 1, true));
console.log(frontiereQuiRattrape(chemin, 0, true));
```

```text
app/blog/error.tsx
app/blog/error.tsx
app/error.tsx
app/global-error.tsx
```

## À retenir

- `loading.tsx` = contenu de remplacement d'une frontière `<Suspense>` ; la page est envoyée en streaming.
- `error.tsx` est un Client Component (`"use client"`) qui reçoit l'erreur et une fonction pour réessayer (`reset`, et `retry` dans les versions récentes de Next.js 16).
- En production, le message d'une erreur serveur est masqué ; le `digest` permet de la retrouver dans les journaux.
- `notFound()` affiche le `not-found.tsx` le plus proche et renvoie un code 404.
- `error.tsx` ne rattrape pas son propre layout ; `global-error.tsx` couvre le layout racine.

## Exercices

### Exercice 1 — Squelette de chargement

Écrivez `app/blog/loading.tsx` qui affiche trois blocs gris de 4 rem de haut (style en ligne) et le texte masqué « Chargement… » pour les lecteurs d'écran (classe `sr-only`).

```solution-tsx
// app/blog/loading.tsx
export default function Chargement() {
  return (
    <div aria-busy="true">
      <span className="sr-only">Chargement…</span>
      {[1, 2, 3].map((n) => (
        <div key={n} style={{ height: "4rem", background: "#e5e5ea", borderRadius: 12, marginBottom: 12 }} />
      ))}
    </div>
  );
}
```

### Exercice 2 — Pourquoi « use client » ?

Un collègue retire `"use client"` de `error.tsx` « pour alléger le JavaScript ». Que se passe-t-il ?

```solution-text
La compilation échoue : un fichier error.tsx doit être un Client Component, car les frontières
d'erreur React et le bouton « Réessayer » (gestionnaire onClick) n'existent que côté client.
```

### Exercice 3 — Qui rattrape l'erreur ?

Dossiers : `app/` (avec `error.tsx`), `app/compte/` (avec `layout.tsx` et `error.tsx`), `app/compte/profil/` (avec `page.tsx`, sans `error.tsx`). Quel fichier s'affiche si (a) `profil/page.tsx` lève une erreur, (b) `compte/layout.tsx` lève une erreur ?

```solution-text
(a) app/compte/error.tsx : c'est la frontière d'erreur la plus proche au-dessus de la page.
(b) app/error.tsx : l'error.tsx d'un dossier est placé à l'intérieur de son layout et ne peut donc pas
    rattraper une erreur de ce layout ; l'erreur remonte au dossier parent.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Server Components et Client Components
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Deux environnements d'exécution

Dans l'App Router, un composant peut s'exécuter à deux endroits :

- **sur le serveur** : c'est un **Server Component** ;
- **dans le navigateur** (et une première fois sur le serveur pour produire le HTML) : c'est un **Client Component**.

Le point le plus important de ce module : **par défaut, tout composant du dossier `app/` est un Server Component**. Vous n'avez rien à écrire pour cela.

## Ce que permet un Server Component

Un Server Component est exécuté **uniquement sur le serveur**, à la requête ou au moment de la compilation. Son code **n'est jamais envoyé au navigateur**. Il peut donc :

- être une fonction **`async`** et attendre des données avec `await` ;
- lire une base de données, des fichiers ou une API interne directement ;
- utiliser des **secrets** (clé d'API, mot de passe de base) sans risque de les exposer ;
- importer de grosses bibliothèques (formatage Markdown, coloration syntaxique) sans alourdir le JavaScript téléchargé par le visiteur.

```tsx
// app/blog/page.tsx
import { listerArticles } from "@/lib/articles";

export default async function BlogPage() {
  const articles = await listerArticles(); // exécuté sur le serveur
  return (
    <ul>
      {articles.map((a) => (
        <li key={a.slug}>{a.titre}</li>
      ))}
    </ul>
  );
}
```

Pas de `useEffect`, pas d'état de chargement à gérer à la main, pas d'API à créer pour transmettre les données : le composant attend les données puis renvoie le HTML. C'est ainsi que SMK Academy affiche une formation : `src/app/formations/[slug]/page.tsx` est une fonction `async` qui interroge la base avant de rendre la page.

## Ce qu'un Server Component ne peut pas faire

Puisqu'il ne s'exécute pas dans le navigateur, un Server Component **n'a pas d'interactivité** :

| Interdit dans un Server Component | Pourquoi |
|---|---|
| `useState`, `useReducer`, `useEffect` | pas de cycle de vie côté navigateur |
| `onClick`, `onChange`… | aucun code ne tourne dans le navigateur pour réagir |
| `window`, `document`, `localStorage` | ces objets n'existent pas sur le serveur |
| contexte React (`useContext`) | réservé aux Client Components |

Si vous en avez besoin, il faut un **Client Component** (leçon suivante). Next.js signale l'erreur dès la compilation, avec un message explicite.

## Où s'exécute le code ? Une vérification simple

Un `console.log` placé dans un Server Component s'affiche dans le **terminal** où tourne `npm run dev`, **pas** dans la console du navigateur. C'est le moyen le plus rapide de savoir où s'exécute un composant.

```tsx
// app/page.tsx
export default function Accueil() {
  console.log("Rendu de l'accueil"); // visible dans le terminal, pas dans le navigateur
  return <h1>Accueil</h1>;
}
```

## Protéger le code serveur : `server-only`

Un module utilitaire (par exemple `lib/db.ts`) peut, par erreur, être importé depuis un Client Component : son code, et peut-être un secret, se retrouverait alors dans le JavaScript envoyé au navigateur. Le paquet **`server-only`** empêche cet accident :

```tsx
// lib/db.ts
import "server-only";

export async function lireArticlesEnBase() {
  const url = process.env.DATABASE_URL; // secret : jamais préfixé NEXT_PUBLIC_
  if (!url) throw new Error("DATABASE_URL manquante");
  // … connexion à la base et requête paramétrée …
  return [];
}
```

Si un Client Component importe ce fichier, **la compilation échoue**. SMK Academy l'utilise en tête de `src/lib/supabase/server.ts`.

> Les variables d'environnement **sans** préfixe `NEXT_PUBLIC_` ne sont disponibles que côté serveur. Celles qui commencent par `NEXT_PUBLIC_` sont **inscrites dans le JavaScript du navigateur** au moment de la compilation : n'y mettez jamais de secret.

## Le rendu, étape par étape

Que se passe-t-il quand un visiteur ouvre `/blog` ?

1. Le serveur exécute les Server Components (layout puis page) et obtient un arbre de composants : le **RSC Payload** (*React Server Components Payload*), une représentation compacte du résultat.
2. À partir de cet arbre, il produit le **HTML** de la page, envoyé immédiatement.
3. Le navigateur affiche ce HTML, puis télécharge le JavaScript des **seuls Client Components**.
4. React rend ces Client Components interactifs : c'est l'**hydratation**.

Lors d'une navigation suivante avec `<Link>`, le navigateur ne reçoit plus que le RSC Payload de la nouvelle page, et React met à jour l'écran.

Le JavaScript des Server Components n'est jamais téléchargé : une page entièrement composée de Server Components n'envoie presque pas de JavaScript applicatif.

## Données sensibles : ne renvoyez que le nécessaire

Ce qu'un Server Component **affiche** part chez le visiteur. Ce qu'il **passe en props à un Client Component** aussi (dans le RSC Payload). Si vous lisez une ligne complète de la table des utilisateurs, ne transmettez que les champs utiles :

```ts
type UtilisateurEnBase = { id: string; email: string; nom: string; hashMotDePasse: string; role: string };
type ProfilPublic = { nom: string; role: string };

function versProfilPublic(u: UtilisateurEnBase): ProfilPublic {
  return { nom: u.nom, role: u.role };
}

const ligne: UtilisateurEnBase = {
  id: "u-42",
  email: "lea.martin@exemple.fr",
  nom: "Léa Martin",
  hashMotDePasse: "(empreinte du mot de passe)",
  role: "autrice",
};
console.log(versProfilPublic(ligne));
```

```text
{ nom: 'Léa Martin', role: 'autrice' }
```

Cet objet réduit s'appelle un **DTO** (*Data Transfer Object*, objet de transfert de données). Nous y reviendrons avec l'authentification (module 5).

## À retenir

- Dans `app/`, un composant est **Server Component par défaut**.
- Il peut être `async`, lire une base, utiliser des secrets ; son code n'est jamais envoyé au navigateur.
- Pas de hooks d'état ou d'effet, pas d'événements, pas de `window` dans un Server Component.
- `import "server-only"` fait échouer la compilation si un module serveur est importé côté client.
- Seules les variables `NEXT_PUBLIC_` sont visibles côté navigateur : jamais de secret avec ce préfixe.
- Ne transmettez au client que les champs nécessaires (DTO).

## Exercices

### Exercice 1 — Serveur ou erreur ?

Ce composant est placé dans `app/compteur/page.tsx`, sans directive. Que se passe-t-il ?

```tsx
// app/compteur/page.tsx
import { useState } from "react";

export default function Compteur() {
  const [n, setN] = useState(0);
  return <button onClick={() => setN(n + 1)}>{n}</button>;
}
```

```solution-text
C'est un Server Component (pas de "use client") : useState et onClick n'y sont pas autorisés.
Next.js signale une erreur à la compilation. Il faut déplacer le bouton dans un Client Component
(fichier commençant par "use client") et l'importer dans la page.
```

### Exercice 2 — Une page qui lit des données

En supposant une fonction `listerAuteurs(): Promise<{ id: string; nom: string }[]>` exportée par `@/lib/auteurs`, écrivez la page `/auteurs` qui affiche la liste des noms.

```solution-tsx
// app/auteurs/page.tsx
import { listerAuteurs } from "@/lib/auteurs";

export default async function AuteursPage() {
  const auteurs = await listerAuteurs();
  return (
    <main>
      <h1>Auteurs</h1>
      <ul>
        {auteurs.map((a) => (
          <li key={a.id}>{a.nom}</li>
        ))}
      </ul>
    </main>
  );
}
```

### Exercice 3 — Où placer la clé ?

Votre page interroge une API météo payante avec une clé secrète. Comment nommez-vous la variable d'environnement et où l'utilisez-vous ?

```solution-text
Un nom SANS préfixe NEXT_PUBLIC_ (par exemple METEO_API_KEY), défini dans .env.local en local et
dans les variables de l'hébergeur en production, jamais commité. On ne l'utilise que dans du code
serveur : Server Component, Server Action ou route handler, idéalement dans un module protégé par
import "server-only". Avec NEXT_PUBLIC_, la clé serait inscrite dans le JavaScript du navigateur.
```
"""

M2_L2 = r"""
## Déclarer un Client Component

Pour qu'un composant puisse utiliser l'état, les effets ou les événements, placez la directive **`"use client"`** tout en haut du fichier, avant les imports :

```tsx
// app/components/bouton-like.tsx
"use client";

import { useState } from "react";

export function BoutonLike({ initial }: { initial: number }) {
  const [likes, setLikes] = useState(initial);
  return (
    <button type="button" onClick={() => setLikes(likes + 1)} aria-label="Aimer cet article">
      ♥ {likes}
    </button>
  );
}
```

Ce composant peut ensuite être utilisé dans un Server Component :

```tsx
// app/blog/[slug]/page.tsx (extrait)
import { BoutonLike } from "@/app/components/bouton-like";

export default async function ArticlePage() {
  return (
    <article>
      <h1>Bien débuter avec Next.js</h1>
      <BoutonLike initial={12} />
    </article>
  );
}
```

> Un Client Component est **aussi rendu une première fois sur le serveur** pour produire le HTML initial. « Client » signifie que son code est **également envoyé au navigateur** pour devenir interactif, pas qu'il ne s'exécute que là.

## La frontière client

`"use client"` marque une **frontière** : le fichier, **et tous les modules qu'il importe**, font partie du code envoyé au navigateur. Inutile, donc, d'écrire `"use client"` dans chaque composant enfant : il suffit de le placer sur le point d'entrée.

```text
page.tsx (Server)
├── EnTete (Server)
├── ContenuArticle (Server)
└── BoutonLike ("use client")      ← frontière
    └── IconeCoeur (importée par BoutonLike : côté client aussi)
```

Conséquence : placez la frontière **le plus bas possible** dans l'arbre. Une page entière marquée `"use client"` pour un seul bouton envoie tout son code au navigateur et perd les avantages des Server Components (accès direct aux données, `async`, secrets).

## Quand choisir l'un ou l'autre ?

| Besoin | Composant |
|---|---|
| Lire des données, utiliser un secret | Server |
| Afficher du contenu statique ou peu interactif | Server |
| `useState`, `useEffect`, `useReducer` | Client |
| Gestionnaires d'événements (`onClick`, `onChange`) | Client |
| API du navigateur (`localStorage`, géolocalisation) | Client |
| Hooks de navigation (`usePathname`, `useRouter`, `useSearchParams`) | Client |
| Bibliothèque tierce qui utilise l'état ou les effets | Client |

## Les props doivent être sérialisables

Les props passées d'un Server Component à un Client Component voyagent du serveur vers le navigateur : elles doivent être **sérialisables** (convertibles en données transportables). Sont acceptés notamment : chaînes, nombres, booléens, `null`, tableaux et objets simples, `Date`, `Map`, `Set`, ainsi que les éléments JSX. Ne sont **pas** acceptés : les **fonctions** ordinaires (sauf les Server Actions, module 4) et les **instances de classes**.

```tsx
// INCORRECT : une fonction ne peut pas traverser la frontière
// <BoutonLike initial={12} onLike={() => console.log("like")} />

// CORRECT : uniquement des données
// <BoutonLike initial={12} />
```

Un moyen simple de raisonner : « est-ce que je pourrais écrire cette valeur dans un fichier et la relire ailleurs ? ». Une fonction, non.

## Les hooks de navigation

Le module `next/navigation` fournit des hooks réservés aux Client Components :

- `usePathname()` : le chemin courant (`/blog/premier-article`) ;
- `useSearchParams()` : les paramètres de l'URL (`?q=react`), en lecture seule ;
- `useRouter()` : naviguer par le code (`router.push("/blog")`, `router.refresh()`).

Exemple classique : un lien de menu qui se met en valeur sur la page active.

```tsx
// app/components/lien-actif.tsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export function LienActif({ href, children }: { href: string; children: React.ReactNode }) {
  const chemin = usePathname();
  const actif = chemin === href || chemin.startsWith(`${href}/`);
  return (
    <Link href={href} aria-current={actif ? "page" : undefined} className={actif ? "lien actif" : "lien"}>
      {children}
    </Link>
  );
}
```

La règle de comparaison mérite d'être testée à part, car l'erreur classique (`startsWith(href)` seul) rend `/blogue` actif pour le lien `/blog` :

```ts
function estActif(chemin: string, href: string): boolean {
  if (href === "/") return chemin === "/";
  return chemin === href || chemin.startsWith(`${href}/`);
}

console.log(estActif("/blog", "/blog"));
console.log(estActif("/blog/premier-article", "/blog"));
console.log(estActif("/blogue", "/blog"));
console.log(estActif("/blog", "/"));
```

```text
true
true
false
false
```

Le cas `href === "/"` est traité à part : sans cela, tous les chemins commençant par `/` rendraient l'accueil actif.

> `usePathname` et les autres hooks de `next/navigation` ne fonctionnent qu'avec l'App Router. Les anciens exemples utilisant `next/router` concernent le Pages Router.

## Les effets et le navigateur

`useEffect` s'exécute **uniquement dans le navigateur**, après l'affichage. C'est l'endroit pour accéder à `localStorage` ou `window` :

```tsx
// app/components/compteur-visites.tsx
"use client";

import { useEffect, useState } from "react";

export function CompteurVisites() {
  const [visites, setVisites] = useState<number | null>(null);

  useEffect(() => {
    const total = Number(localStorage.getItem("visites") ?? "0") + 1;
    localStorage.setItem("visites", String(total));
    setVisites(total);
  }, []);

  return <p>{visites === null ? "…" : `Visite n° ${visites} sur ce navigateur`}</p>;
}
```

Lire `localStorage` directement dans le corps du composant provoquerait une erreur lors du rendu serveur (`localStorage is not defined`), ou un HTML différent entre serveur et navigateur (**erreur d'hydratation**). Le schéma « valeur neutre au premier rendu, puis mise à jour dans `useEffect` » évite ces deux problèmes.

## À retenir

- `"use client"` en tête de fichier crée un Client Component ; il est rendu sur le serveur **et** envoyé au navigateur.
- Tout ce qu'importe un fichier `"use client"` fait partie du code client : placez la frontière le plus bas possible.
- Props Server → Client : données sérialisables uniquement, pas de fonctions ordinaires.
- `usePathname`, `useSearchParams`, `useRouter` (de `next/navigation`) sont réservés aux Client Components.
- Accès au navigateur (`localStorage`, `window`) dans `useEffect`, jamais pendant le rendu.

## Exercices

### Exercice 1 — Bouton « Copier le lien »

Écrivez un Client Component `BoutonCopier` qui copie `window.location.href` dans le presse-papiers (`navigator.clipboard.writeText`) et affiche « Lien copié » pendant 2 secondes.

```solution-tsx
// app/components/bouton-copier.tsx
"use client";

import { useState } from "react";

export function BoutonCopier() {
  const [copie, setCopie] = useState(false);

  async function copier() {
    await navigator.clipboard.writeText(window.location.href);
    setCopie(true);
    setTimeout(() => setCopie(false), 2000);
  }

  return (
    <button type="button" onClick={copier}>
      {copie ? "Lien copié" : "Copier le lien"}
    </button>
  );
}
```

### Exercice 2 — Trouver la frontière

Une page affiche un long article (Markdown converti en HTML par une grosse bibliothèque) et, en bas, un formulaire de note avec étoiles cliquables. Un développeur met `"use client"` en tête de la page. Que proposez-vous ?

```solution-text
Garder la page en Server Component : la conversion Markdown et l'article restent sur le serveur
(la bibliothèque n'est pas envoyée au navigateur). Extraire seulement le widget d'étoiles dans un
fichier "use client" (par exemple NoteEtoiles) et l'insérer dans la page. La frontière est ainsi
placée le plus bas possible.
```

### Exercice 3 — Props valides ?

Lesquelles de ces props peuvent être passées d'un Server Component à un Client Component : `titre="Next.js"`, `date={new Date()}`, `onFermer={() => {}}`, `tags={["react", "ssr"]}` ?

```solution-text
titre (chaîne), date (Date) et tags (tableau de chaînes) sont sérialisables : acceptés.
onFermer est une fonction ordinaire : refusée. Le Client Component doit gérer lui-même la fermeture
(état local), ou recevoir une Server Action s'il s'agit d'une opération côté serveur.
```
"""

M2_L3 = r"""
## Composer Server et Client Components

Une règle de l'App Router surprend souvent : **un Client Component ne peut pas importer un Server Component**. Tout ce qu'il importe devient du code client. En revanche, il peut **recevoir** un Server Component déjà rendu, sous forme de `children` ou d'une autre prop JSX.

```tsx
// app/components/panneau-repliable.tsx
"use client";

import { useState } from "react";

export function PanneauRepliable({ titre, children }: { titre: string; children: React.ReactNode }) {
  const [ouvert, setOuvert] = useState(false);
  return (
    <section>
      <button type="button" aria-expanded={ouvert} onClick={() => setOuvert(!ouvert)}>
        {titre}
      </button>
      {ouvert && <div>{children}</div>}
    </section>
  );
}
```

```tsx
// app/blog/page.tsx
import { PanneauRepliable } from "@/app/components/panneau-repliable";
import { ListeArchives } from "@/app/components/liste-archives"; // Server Component async

export default function BlogPage() {
  return (
    <PanneauRepliable titre="Archives">
      <ListeArchives />
    </PanneauRepliable>
  );
}
```

`ListeArchives` est rendu **sur le serveur** par la page (qui est un Server Component) ; le panneau client reçoit seulement le résultat dans `children` et décide de l'afficher ou non. Le code de `ListeArchives`, et ses accès aux données, ne partent pas dans le navigateur.

> Retenez le schéma : **le Server Component compose, le Client Component enveloppe**. C'est le moyen de garder l'interactivité sans sacrifier le rendu serveur.

## Les fournisseurs de contexte

Le contexte React (`createContext`, `useContext`) n'existe que côté client. Pour fournir un thème ou un panier à toute l'application, créez un **fournisseur** client et utilisez-le dans le layout racine :

```tsx
// app/components/fournisseur-theme.tsx
"use client";

import { createContext, useContext, useState } from "react";

type Theme = "clair" | "sombre";
const ThemeContext = createContext<{ theme: Theme; basculer: () => void } | null>(null);

export function FournisseurTheme({ children }: { children: React.ReactNode }) {
  const [theme, setTheme] = useState<Theme>("clair");
  const basculer = () => setTheme((t) => (t === "clair" ? "sombre" : "clair"));
  return <ThemeContext.Provider value={{ theme, basculer }}>{children}</ThemeContext.Provider>;
}

export function useTheme() {
  const valeur = useContext(ThemeContext);
  if (!valeur) throw new Error("useTheme doit être utilisé dans FournisseurTheme");
  return valeur;
}
```

```tsx
// app/layout.tsx
import { FournisseurTheme } from "@/app/components/fournisseur-theme";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr">
      <body>
        <FournisseurTheme>{children}</FournisseurTheme>
      </body>
    </html>
  );
}
```

Le layout reste un Server Component, et `children` (toutes les pages) peut toujours contenir des Server Components, grâce au même mécanisme que ci-dessus. Placez le fournisseur **aussi bas que possible** : s'il ne concerne que le blog, mettez-le dans `app/blog/layout.tsx`.

> SMK Academy procède autrement pour le thème : le choix est stocké dans un **cookie** lu par le layout racine côté serveur (`<html data-theme>`), ce qui évite tout scintillement au chargement. Un contexte client ne connaît le thème qu'après l'hydratation.

## Les bibliothèques tierces

Beaucoup de composants de bibliothèques (carrousels, cartes, graphiques) utilisent l'état ou les effets sans déclarer `"use client"`. Les importer directement dans un Server Component provoque une erreur. La solution : un petit fichier **enveloppe**.

```tsx
// app/components/carte-client.tsx
"use client";

// Ré-exporte un composant tiers pour pouvoir l'utiliser dans des Server Components.
export { Carte } from "bibliotheque-cartes";
```

## Passer des données du serveur au client

Le schéma le plus courant : le Server Component **charge** les données, le Client Component **interagit** avec elles.

```tsx
// app/blog/page.tsx
import { listerArticles } from "@/lib/articles";
import { FiltreTags } from "@/app/components/filtre-tags";

export default async function BlogPage() {
  const articles = await listerArticles();
  // On ne transmet que les champs utiles au filtre (DTO).
  const resumes = articles.map(({ slug, titre, tags }) => ({ slug, titre, tags }));
  return <FiltreTags articles={resumes} />;
}
```

```tsx
// app/components/filtre-tags.tsx
"use client";

import { useState } from "react";

type Resume = { slug: string; titre: string; tags: string[] };

export function FiltreTags({ articles }: { articles: Resume[] }) {
  const [tag, setTag] = useState<string | null>(null);
  const tous = [...new Set(articles.flatMap((a) => a.tags))].sort();
  const visibles = tag ? articles.filter((a) => a.tags.includes(tag)) : articles;
  return (
    <div>
      <button type="button" onClick={() => setTag(null)}>Tous</button>
      {tous.map((t) => (
        <button key={t} type="button" aria-pressed={tag === t} onClick={() => setTag(t)}>
          {t}
        </button>
      ))}
      <ul>
        {visibles.map((a) => (
          <li key={a.slug}>{a.titre}</li>
        ))}
      </ul>
    </div>
  );
}
```

La logique de filtrage ne dépend pas de React : on peut la tester seule.

```ts
type Resume = { slug: string; titre: string; tags: string[] };

const articles: Resume[] = [
  { slug: "routage", titre: "Le routage par dossiers", tags: ["app-router", "bases"] },
  { slug: "cache", titre: "Comprendre le cache", tags: ["donnees", "performance"] },
  { slug: "actions", titre: "Formulaires et Server Actions", tags: ["donnees", "formulaires"] },
];

const tous = [...new Set(articles.flatMap((a) => a.tags))].sort();
console.log(tous);
console.log(articles.filter((a) => a.tags.includes("donnees")).map((a) => a.slug));
```

```text
[ 'app-router', 'bases', 'donnees', 'formulaires', 'performance' ]
[ 'cache', 'actions' ]
```

Ce filtrage côté client convient à une **petite** liste déjà chargée. Pour une recherche dans des milliers d'articles, on filtre sur le serveur à partir de l'URL (`?q=…`) : c'est ce que fera le mini-projet.

## Erreurs fréquentes

- **Mettre `"use client"` partout** « pour que ça marche » : on perd le rendu serveur et on alourdit le JavaScript.
- **Importer un module serveur dans un Client Component** : protégez-le avec `import "server-only"`.
- **Passer une fonction en prop** d'un Server à un Client Component : refusé, sauf Server Action.
- **Différence de rendu serveur/client** (date courante, `Math.random()`, `localStorage` pendant le rendu) : erreur d'hydratation. Calculez ces valeurs dans `useEffect`, ou côté serveur une seule fois.

## À retenir

- Un Client Component ne peut pas **importer** un Server Component, mais peut le **recevoir** via `children`.
- Fournisseurs de contexte : composants `"use client"` placés dans un layout, le plus bas possible.
- Composant tiers interactif : l'envelopper dans un fichier `"use client"`.
- Schéma type : le serveur charge les données (et les réduit au nécessaire), le client gère l'interaction.
- Les erreurs d'hydratation viennent d'un rendu différent entre serveur et navigateur.

## Exercices

### Exercice 1 — Onglets

Écrivez un Client Component `Onglets` qui reçoit deux props JSX, `apercu` et `code`, et affiche l'une ou l'autre selon le bouton cliqué. Expliquez pourquoi ces props peuvent contenir des Server Components.

```solution-tsx
// app/components/onglets.tsx
"use client";

import { useState } from "react";

export function Onglets({ apercu, code }: { apercu: React.ReactNode; code: React.ReactNode }) {
  const [actif, setActif] = useState<"apercu" | "code">("apercu");
  return (
    <div>
      <div role="tablist">
        <button type="button" role="tab" aria-selected={actif === "apercu"} onClick={() => setActif("apercu")}>
          Aperçu
        </button>
        <button type="button" role="tab" aria-selected={actif === "code"} onClick={() => setActif("code")}>
          Code
        </button>
      </div>
      <div role="tabpanel">{actif === "apercu" ? apercu : code}</div>
    </div>
  );
}
// Les props apercu et code sont des éléments JSX déjà rendus par le Server Component parent :
// Onglets ne les importe pas, il se contente de choisir lequel afficher.
```

### Exercice 2 — Compter les tags

Écrivez une fonction `compterTags(articles)` qui renvoie un objet `{ tag: nombre }` et testez-la avec les trois articles de la leçon.

```solution-ts
type Resume = { slug: string; titre: string; tags: string[] };

function compterTags(articles: Resume[]): Record<string, number> {
  const compte: Record<string, number> = {};
  for (const a of articles) {
    for (const t of a.tags) compte[t] = (compte[t] ?? 0) + 1;
  }
  return compte;
}

const articles: Resume[] = [
  { slug: "routage", titre: "Le routage par dossiers", tags: ["app-router", "bases"] },
  { slug: "cache", titre: "Comprendre le cache", tags: ["donnees", "performance"] },
  { slug: "actions", titre: "Formulaires et Server Actions", tags: ["donnees", "formulaires"] },
];
console.log(compterTags(articles));
```

```text
{
  'app-router': 1,
  bases: 1,
  donnees: 2,
  performance: 1,
  formulaires: 1
}
```

### Exercice 3 — Diagnostic

Un composant affiche `new Date().toLocaleTimeString()` et la console signale une erreur d'hydratation. Expliquez et proposez une correction.

```solution-text
L'heure est calculée une première fois sur le serveur (HTML), puis à nouveau dans le navigateur lors
de l'hydratation, quelques instants plus tard : les deux rendus diffèrent. Correction : dans un Client
Component, afficher une valeur neutre au premier rendu et calculer l'heure dans useEffect
(useState(null) puis setHeure(...) dans l'effet) ; ou bien afficher une heure calculée une seule fois
côté serveur, sans la recalculer dans le navigateur.
```
"""

QUIZ_M1 = [
    ("single", "Dans l'App Router, quel fichier rend un dossier accessible par une URL ?", None,
     ["index.tsx", "route.config.ts", "page.tsx", "layout.tsx"], [2],
     "Seul page.tsx publie une page ; layout.tsx entoure les pages mais ne crée pas d'URL à lui seul."),
    ("single", "Quelle URL correspond au fichier app/(site)/tarifs/page.tsx ?", None,
     ["/tarifs", "/(site)/tarifs", "/site/tarifs", "Aucune"], [0],
     "Un dossier entre parenthèses est un groupe de routes : il n'apparaît pas dans l'URL."),
    ("multiple", "Quelles affirmations sur le layout racine (app/layout.tsx) sont exactes ?", None,
     ["Il est obligatoire.", "Il doit contenir les balises <html> et <body>.", "Il est re-rendu entièrement à chaque navigation.", "Il reçoit la page à afficher dans la prop children."], [0, 1, 3],
     "Le layout racine est obligatoire, contient <html> et <body> et reçoit children. Les layouts partagés ne sont pas re-rendus lors d'une navigation : leur état est conservé."),
    ("single", "Pourquoi préférer <Link> à une balise <a> pour un lien interne ?", None,
     ["<a> ne fonctionne pas dans Next.js", "Link navigue côté client, conserve les layouts et peut précharger la page", "Link est obligatoire pour le référencement", "Link évite d'écrire l'attribut href"], [1],
     "Link produit une vraie balise <a>, mais ajoute la navigation côté client sans rechargement et le préchargement des pages liées."),
    ("single", "Avec title: { default: \"Mon blog\", template: \"%s · Mon blog\" } dans le layout, quel titre a une page qui exporte metadata = { title: \"Contact\" } ?", None,
     ["Contact", "Mon blog", "Contact · Mon blog", "Mon blog · Contact"], [2],
     "Le modèle remplace %s par le titre de la page : « Contact · Mon blog »."),
    ("single", "Quelle directive doit figurer en tête d'un fichier error.tsx ?", None,
     ["\"use server\"", "Aucune", "\"use strict\"", "\"use client\""], [3],
     "error.tsx est une frontière d'erreur React, qui n'existe que côté client : c'est obligatoirement un Client Component."),
    ("single", "Que fait loading.tsx ?", None,
     ["Il précharge toutes les pages du site", "Il sert de contenu de remplacement à une frontière Suspense pendant que la page charge", "Il affiche une barre de progression dans le navigateur", "Il met la page en cache"], [1],
     "Next.js enveloppe la page dans <Suspense> avec loading.tsx comme fallback ; la page remplace cet écran dès qu'elle est prête."),
    ("single", "Une erreur est levée dans app/compte/layout.tsx. Quel fichier la rattrape ?", None,
     ["app/compte/error.tsx", "app/compte/not-found.tsx", "app/error.tsx (dossier parent)", "Aucun : l'application plante"], [2],
     "L'error.tsx d'un dossier est placé à l'intérieur de son layout : il ne peut pas rattraper une erreur de ce layout. C'est l'error.tsx du parent qui le fait."),
    ("multiple", "Que provoque l'appel à notFound() dans une page ?", None,
     ["L'affichage du not-found.tsx le plus proche", "Une réponse HTTP 404", "Une redirection vers la page d'accueil", "L'arrêt du rendu de la page"], [0, 1, 3],
     "notFound() interrompt le rendu, affiche le not-found.tsx le plus proche et renvoie un code 404. Il ne redirige pas."),
    ("true_false", "En production, le message d'une erreur levée dans un Server Component est transmis tel quel au navigateur.", None,
     ["Vrai", "Faux"], [1],
     "Pour ne pas divulguer d'informations sensibles, le navigateur reçoit un message générique et un digest qui permet de retrouver l'erreur dans les journaux du serveur."),
]

QUIZ_M2 = [
    ("single", "Sans directive particulière, qu'est un composant du dossier app/ ?", None,
     ["Un Client Component", "Un Server Component", "Un composant statique sans rendu", "Cela dépend du nom du fichier"], [1],
     "Dans l'App Router, les composants sont des Server Components par défaut ; \"use client\" crée un Client Component."),
    ("multiple", "Que peut faire un Server Component ?", None,
     ["Être une fonction async et utiliser await", "Lire une variable d'environnement secrète", "Utiliser useState", "Interroger directement une base de données"], [0, 1, 3],
     "Un Server Component s'exécute uniquement sur le serveur : async, secrets et accès aux données sont permis. useState est réservé aux Client Components."),
    ("single", "Où s'affiche un console.log placé dans un Server Component ?", None,
     ["Dans le terminal du serveur (npm run dev)", "Dans la console du navigateur", "Dans les deux", "Nulle part"], [0],
     "Le code d'un Server Component s'exécute sur le serveur : ses journaux apparaissent dans le terminal, pas dans le navigateur."),
    ("single", "Que garantit import \"server-only\" en tête d'un module ?", None,
     ["Le module est mis en cache", "La compilation échoue si un Client Component l'importe", "Le module s'exécute plus vite", "Les variables NEXT_PUBLIC_ deviennent secrètes"], [1],
     "server-only empêche qu'un module serveur (et ses secrets) soit inclus par erreur dans le code envoyé au navigateur."),
    ("single", "Une variable NEXT_PUBLIC_API_KEY contient une clé secrète. Quel est le problème ?", None,
     ["Aucun", "Next.js refuse de compiler", "La variable n'est pas lisible côté serveur", "La valeur est inscrite dans le JavaScript envoyé au navigateur"], [3],
     "Le préfixe NEXT_PUBLIC_ rend la valeur disponible côté navigateur en l'inscrivant dans le JavaScript compilé : n'importe quel visiteur peut la lire."),
    ("single", "Où doit-on placer \"use client\" ?", None,
     ["Dans chaque composant enfant", "Tout en haut du fichier, avant les imports", "Dans next.config.ts", "Juste avant le return du composant"], [1],
     "La directive se place en tête du fichier. Elle marque une frontière : les modules importés par ce fichier font aussi partie du code client."),
    ("multiple", "Quelles props peut-on passer d'un Server Component à un Client Component ?", None,
     ["Une chaîne de caractères", "Un tableau d'objets simples", "Une fonction fléchée ordinaire", "Un élément JSX en children"], [0, 1, 3],
     "Les props doivent être sérialisables : chaînes, tableaux, objets simples, éléments JSX… Une fonction ordinaire ne peut pas traverser la frontière (seules les Server Actions le peuvent)."),
    ("single", "Un Client Component peut-il afficher un Server Component ?", None,
     ["Non, jamais", "Oui, en l'important directement", "Oui, s'il le reçoit déjà rendu via children ou une autre prop", "Seulement dans un layout"], [2],
     "Un Client Component ne peut pas importer un Server Component, mais il peut recevoir son résultat via children : c'est le Server Component parent qui le rend."),
    ("single", "Quel hook donne le chemin courant dans un Client Component de l'App Router ?", None,
     ["useRouter de next/router", "useLocation de react", "usePathname de next/navigation", "useParams de next/link"], [2],
     "usePathname (next/navigation) renvoie le chemin courant. next/router appartient au Pages Router."),
    ("single", "Pourquoi lire localStorage directement pendant le rendu d'un Client Component pose-t-il problème ?", None,
     ["localStorage est interdit dans React", "Le composant est aussi rendu sur le serveur, où localStorage n'existe pas", "localStorage est trop lent", "Les Client Components ne peuvent pas accéder au navigateur"], [1],
     "Un Client Component est d'abord rendu sur le serveur pour produire le HTML : localStorage n'y existe pas. On le lit dans useEffect, exécuté seulement dans le navigateur."),
]

MODULES = [
    {
        "position": 1,
        "title": "Les fondations de l'App Router",
        "description": "Créer un projet, comprendre le routage par dossiers, les pages, layouts, métadonnées et états de chargement, d'erreur et d'absence.",
        "status": "published",
        "lessons": [
            ("decouvrir-nextjs", "Découvrir Next.js",
             "Le rôle du framework, l'App Router, la création d'un projet et le routage par dossiers.", M1_L1, 40),
            ("pages-layouts-navigation", "Pages, layouts et navigation",
             "Layouts imbriqués, Link, métadonnées et organisation du dossier app.", M1_L2, 45),
            ("loading-error-not-found", "Chargement, erreurs et pages introuvables",
             "loading.tsx, error.tsx, not-found.tsx, notFound() et ordre d'imbrication.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Les fondations de l'App Router", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Server Components et Client Components",
        "description": "Choisir où s'exécute chaque composant, placer la frontière client et composer les deux.",
        "status": "published",
        "lessons": [
            ("server-components", "Les Server Components",
             "Composants async, accès aux données, secrets, server-only et rendu.", M2_L1, 45),
            ("client-components", "Les Client Components",
             "use client, frontière, props sérialisables, hooks de navigation et effets.", M2_L2, 45),
            ("composer-server-client", "Composer Server et Client Components",
             "children, fournisseurs de contexte, bibliothèques tierces et erreurs d'hydratation.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Server et Client Components", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Récupérer des données et maîtriser le cache",
        "description": "Charger des données côté serveur, éviter les cascades, mettre en cache, revalider et diffuser en streaming.",
        "status": "published",
        "lessons": [
            ("recuperer-donnees", "Récupérer des données côté serveur",
             "fetch et accès direct, requêtes parallèles, déduplication et couche d'accès aux données.", _m35.M3_L1, 45),
            ("cache-revalidation", "Cache et revalidation",
             "Rendu statique ou dynamique, fetch en cache, revalidation temporelle et à la demande.", _m35.M3_L2, 45),
            ("streaming-suspense", "Streaming et Suspense",
             "Frontières Suspense fines, promesses transmises au client et pré-génération des pages.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Données et cache", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Formulaires, routes dynamiques et API",
        "description": "Modifier des données avec les Server Actions, créer des routes dynamiques et exposer une API avec les route handlers.",
        "status": "published",
        "lessons": [
            ("server-actions-formulaires", "Server Actions et formulaires",
             "use server, FormData, validation, revalidation, redirection et useActionState.", _m35.M4_L1, 45),
            ("routes-dynamiques", "Routes dynamiques",
             "Segments [slug] et attrape-tout, params et searchParams, generateMetadata et generateStaticParams.", _m35.M4_L2, 45),
            ("route-handlers", "Construire une API avec les route handlers",
             "route.ts, méthodes HTTP, Request et Response, statuts et validation.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Formulaires, routes dynamiques et API", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Authentification, déploiement et mini-projet",
        "description": "Principes d'authentification, mise en production, puis un blog complet avec recherche.",
        "status": "published",
        "lessons": [
            ("authentification", "Authentification : les principes",
             "Sessions, cookies, proxy, couche d'accès aux données et vérification à chaque point d'entrée.", _m35.M5_L1, 40),
            ("deploiement", "Déployer une application Next.js",
             "Compilation, variables d'environnement, options d'hébergement et liste de contrôle.", _m35.M5_L2, 40),
            ("mini-projet-blog", "Mini-projet : un blog avec recherche",
             "Liste, recherche par l'URL, pages d'articles, API JSON et états de chargement.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Authentification, déploiement et projet", _m35.QUIZ_M5),
    },
]
