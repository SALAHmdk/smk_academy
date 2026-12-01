"""Modules 3 à 5 de « Next.js » (importé par content/nextjs.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Récupérer des données et maîtriser le cache
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Charger les données là où on les affiche

Dans l'App Router, la façon la plus simple de récupérer des données est de les demander **dans le Server Component qui les affiche**. Deux cas se présentent.

**Une API HTTP** : on utilise `fetch`, la fonction standard du web.

```tsx
// app/meteo/page.tsx
type Prevision = { ville: string; temperature: number };

export default async function MeteoPage() {
  const reponse = await fetch("https://api.exemple.fr/previsions?ville=Lyon");
  if (!reponse.ok) throw new Error(`API météo : ${reponse.status}`);
  const prevision: Prevision = await reponse.json();
  return (
    <p>
      {prevision.ville} : {prevision.temperature} °C
    </p>
  );
}
```

**Une base de données ou un service avec sa bibliothèque** : on appelle directement le client (ORM, SDK…), sans passer par une API intermédiaire, puisque le code s'exécute sur le serveur.

```tsx
// app/blog/page.tsx
import { listerArticles } from "@/lib/articles"; // interroge la base côté serveur

export default async function BlogPage() {
  const articles = await listerArticles();
  return <p>{articles.length} articles publiés</p>;
}
```

> Évitez d'appeler **vos propres** route handlers (`fetch("/api/articles")`) depuis un Server Component : c'est un aller-retour réseau inutile. Appelez directement la fonction qui lit les données.

Si `fetch` échoue ou si la base renvoie une erreur, **levez une exception** : le fichier `error.tsx` le plus proche prend le relais (module 1). Ne renvoyez pas silencieusement une liste vide, qui ferait croire qu'il n'y a pas de données.

## Le piège de la cascade

Quand une page a besoin de plusieurs données **indépendantes**, les attendre l'une après l'autre crée une **cascade** (*waterfall*) : la durée totale est la somme des durées.

```tsx
// INCORRECT : la deuxième requête attend la fin de la première
const auteur = await lireAuteur(id);
const articles = await lireArticlesDe(id);
```

Lancez-les **en même temps** avec `Promise.all` : la durée totale devient celle de la plus lente.

```tsx
// CORRECT : les deux requêtes partent ensemble
const [auteur, articles] = await Promise.all([lireAuteur(id), lireArticlesDe(id)]);
```

La différence se mesure facilement en simulant deux requêtes de 300 ms :

```ts
const attendre = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function lireAuteur(): Promise<string> {
  await attendre(300);
  return "Léa Martin";
}
async function lireArticles(): Promise<string[]> {
  await attendre(300);
  return ["Le routage", "Le cache"];
}

async function main() {
  let debut = Date.now();
  await lireAuteur();
  await lireArticles();
  const sequentiel = Date.now() - debut;

  debut = Date.now();
  const [auteur, articles] = await Promise.all([lireAuteur(), lireArticles()]);
  const parallele = Date.now() - debut;

  console.log(`séquentiel : environ ${Math.round(sequentiel / 100) * 100} ms`);
  console.log(`parallèle : environ ${Math.round(parallele / 100) * 100} ms`);
  console.log(auteur, articles.length);
}
main();
```

```text
séquentiel : environ 600 ms
parallèle : environ 300 ms
Léa Martin 2
```

Une cascade est en revanche **inévitable** quand une requête dépend du résultat de la précédente (lire l'article, puis les commentaires **de cet article**). Le module 3, leçon 3, montre comment afficher une partie de la page sans attendre ces données dépendantes.

SMK Academy applique ce principe sur la page d'une formation : `Promise.all([getCourseOutline(slug), getCurrentUser()])` charge le sommaire et l'utilisateur en parallèle.

## Déduplication : demander deux fois sans payer deux fois

Le titre d'un article sert souvent à deux endroits : `generateMetadata` (titre de l'onglet) et la page elle-même. Faut-il le charger une seule fois et le transmettre ? Non : Next.js et React offrent une **déduplication par requête**.

- Les appels `fetch` avec la même URL et les mêmes options, faits pendant **un même rendu**, sont **mémoïsés** : la requête réseau n'est faite qu'une fois.
- Pour une base de données ou un SDK, enveloppez la fonction dans **`cache`** de React :

```tsx
// lib/articles.ts
import "server-only";
import { cache } from "react";

export const lireArticle = cache(async (slug: string) => {
  // … requête paramétrée vers la base …
  return { slug, titre: "Titre lu en base" };
});
```

Pendant le rendu d'une requête, le deuxième appel `lireArticle("cache")` renvoie le résultat du premier. Cette mémoire **ne dure que le temps de la requête** : elle ne remplace pas un vrai cache partagé entre visiteurs (leçon suivante). SMK Academy utilise ce mécanisme pour `getCurrentUser()` : l'utilisateur n'est vérifié qu'une fois par requête, même si plusieurs composants le demandent.

## Une couche d'accès aux données

Plutôt que de disperser les requêtes dans les composants, regroupez-les dans un module dédié (souvent `lib/` ou `data/`) : c'est une **couche d'accès aux données** (*Data Access Layer*).

| Avantage | Exemple |
|---|---|
| un seul endroit pour les requêtes | `lib/articles.ts` exporte `listerArticles`, `lireArticle` |
| contrôles systématiques | vérifier l'utilisateur avant de renvoyer des données privées |
| données réduites au nécessaire | renvoyer un DTO plutôt que la ligne complète |
| protection | `import "server-only"` en tête du fichier |

SMK Academy suit ce schéma : `src/lib/queries.ts` contient les lectures, `src/lib/supabase/server.ts` la création du client et l'identité de l'utilisateur.

## Et les Client Components ?

Un Client Component ne peut pas être `async`. Pour des données qui dépendent d'une action de l'utilisateur dans le navigateur (suggestions pendant la saisie, actualisation périodique), on peut utiliser `fetch` dans un effet ou une bibliothèque spécialisée côté client. Mais pour l'**affichage initial**, préférez toujours le chargement côté serveur : le HTML arrive complet et aucun secret ne quitte le serveur.

## À retenir

- Les Server Components chargent leurs données avec `await` : `fetch` pour une API, accès direct pour une base.
- N'appelez pas vos propres route handlers depuis le serveur : appelez la fonction de données.
- Données indépendantes : `Promise.all` pour éviter la cascade.
- `fetch` identiques mémoïsés pendant un rendu ; `cache` de React pour les autres sources.
- Regroupez les accès dans une couche d'accès aux données protégée par `server-only`.

## Exercices

### Exercice 1 — Supprimer la cascade

Réécrivez ce code pour que les trois lectures indépendantes partent en même temps : `const a = await lireArticles(); const c = await lireCategories(); const s = await lireStatistiques();`

```solution-tsx
const [a, c, s] = await Promise.all([lireArticles(), lireCategories(), lireStatistiques()]);
```

### Exercice 2 — Cascade obligatoire ?

Une page doit afficher un article et les profils des auteurs de ses commentaires. Peut-on tout charger avec un seul `Promise.all` ?

```solution-text
Non entièrement : il faut d'abord l'article (ou au moins ses commentaires) pour connaître les auteurs.
On peut cependant lancer en parallèle tout ce qui ne dépend que du slug (article et commentaires),
puis charger les profils des auteurs en une seule requête groupée, ou les afficher dans une frontière
Suspense séparée pour ne pas retarder l'article.
```

### Exercice 3 — Mesurer

Avec la fonction `attendre`, simulez trois requêtes de 100, 200 et 400 ms lancées avec `Promise.all` et affichez la durée arrondie à la centaine.

```solution-ts
const attendre = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function main() {
  const debut = Date.now();
  await Promise.all([attendre(100), attendre(200), attendre(400)]);
  console.log(`environ ${Math.round((Date.now() - debut) / 100) * 100} ms`);
}
main();
```

```text
environ 400 ms
```
"""

M3_L2 = r"""
## Pourquoi un cache ?

Si 1 000 visiteurs lisent le même article, faut-il interroger 1 000 fois la base ? Un **cache** conserve un résultat pour le resservir sans refaire le travail. Toute la difficulté est de savoir **quand** ce résultat devient périmé : c'est la **revalidation**.

> **Selon la version.** La gestion du cache est la partie de Next.js qui a le plus changé. Les versions 13 et 14 mettaient `fetch` en cache par défaut ; depuis la version 15, ce n'est plus le cas. Next.js 16 propose en outre un nouveau modèle, **Cache Components**, activé par l'option `cacheComponents` de `next.config.ts` (selon la version, `create-next-app` peut l'activer d'office). Cette leçon décrit d'abord le modèle **sans** Cache Components, celui de SMK Academy (`cacheComponents: false`), puis présente le nouveau modèle. Vérifiez votre configuration avant d'appliquer un exemple.

## Rendu statique ou dynamique

Next.js distingue deux façons de produire une page :

| Rendu | Quand le HTML est-il produit ? | Exemple |
|---|---|---|
| **statique** | à la compilation (`next build`), puis réutilisé | page « À propos », article publié |
| **dynamique** | à chaque requête | tableau de bord personnel, panier |

Une route devient **dynamique** dès qu'elle utilise une API qui dépend de la requête : `cookies()`, `headers()`, la prop `searchParams`, ou une donnée explicitement non mise en cache. Sinon, Next.js essaie de la **pré-rendre** à la compilation. Les pages de SMK Academy lisent la session (cookies) : elles sont dynamiques.

À la fin de `next build`, Next.js affiche la liste des routes avec un symbole indiquant si chacune est statique ou dynamique : consultez-la pour vérifier que vos pages se comportent comme prévu.

> En développement (`next dev`), les pages sont **toujours** recalculées à chaque requête : le cache ne se vérifie vraiment qu'avec `next build` puis `next start`.

## Mettre une requête `fetch` en cache

Sans Cache Components, `fetch` **n'est pas mis en cache** par défaut. On l'active requête par requête :

```tsx
// Mis en cache sans limite de durée (jusqu'à une revalidation explicite)
const res1 = await fetch("https://api.exemple.fr/categories", { cache: "force-cache" });

// Mis en cache, revalidé au plus toutes les heures
const res2 = await fetch("https://api.exemple.fr/articles", { next: { revalidate: 3600 } });

// Jamais mis en cache
const res3 = await fetch("https://api.exemple.fr/cours-bourse", { cache: "no-store" });
```

Pour une source qui n'est pas `fetch` (base de données), Next.js fournit `unstable_cache` de `next/cache` ; le préfixe `unstable_` signale une API susceptible d'évoluer.

On peut aussi fixer une durée pour toute une page ou un layout avec la **configuration de segment** :

```tsx
// app/blog/page.tsx
export const revalidate = 600; // secondes ; la valeur doit être un nombre littéral

export default async function BlogPage() {
  // …
  return null;
}
```

D'autres options existent (`export const dynamic = "force-dynamic"` pour forcer le rendu à chaque requête, par exemple), mais préférez d'abord les réglages au niveau des requêtes.

## La revalidation temporelle

Avec `revalidate: 60`, le comportement suit le principe **« servir le périmé pendant la revalidation »** (*stale-while-revalidate*) :

1. pendant 60 secondes, le cache est servi tel quel ;
2. la première requête **après** ce délai reçoit encore l'ancienne version, **et** déclenche une régénération en arrière-plan ;
3. les requêtes suivantes reçoivent la nouvelle version.

Personne n'attend la régénération. Le prix à payer : un visiteur peut voir une donnée périmée de quelques secondes. Simulons ce comportement avec une horloge fictive :

```ts
type Entree = { valeur: string; creeA: number };

function creerCache(revalidate: number, produire: (t: number) => string) {
  let entree: Entree | null = null;
  return function lire(maintenant: number): string {
    if (!entree) {
      entree = { valeur: produire(maintenant), creeA: maintenant };
      return entree.valeur + " (calculée)";
    }
    if (maintenant - entree.creeA >= revalidate) {
      const perimee = entree.valeur;
      entree = { valeur: produire(maintenant), creeA: maintenant }; // régénération « en arrière-plan »
      return perimee + " (périmée, régénération lancée)";
    }
    return entree.valeur + " (en cache)";
  };
}

const lire = creerCache(60, (t) => `version de t=${t}s`);
for (const t of [0, 30, 59, 61, 62, 130]) {
  console.log(`t=${t}s -> ${lire(t)}`);
}
```

```text
t=0s -> version de t=0s (calculée)
t=30s -> version de t=0s (en cache)
t=59s -> version de t=0s (en cache)
t=61s -> version de t=0s (périmée, régénération lancée)
t=62s -> version de t=61s (en cache)
t=130s -> version de t=61s (périmée, régénération lancée)
```

Ce modèle simplifié montre le principe ; le cache réel de Next.js est partagé entre les visiteurs et gère aussi les erreurs de régénération.

## La revalidation à la demande

Attendre un délai n'est pas toujours satisfaisant : après la publication d'un article, on veut que la liste soit à jour **tout de suite**. On invalide alors le cache au moment de la modification, depuis une **Server Action** ou un **route handler** :

- `revalidatePath("/blog")` : invalide le cache d'un chemin ;
- `revalidateTag("articles", "max")` : invalide toutes les données marquées par l'étiquette `articles`.

Les étiquettes se posent sur les requêtes :

```tsx
// lib/articles.ts
export async function listerArticles() {
  const res = await fetch("https://cms.exemple.fr/articles", { next: { tags: ["articles"] } });
  return res.json();
}
```

```tsx
// app/actions.ts
"use server";

import { revalidatePath, revalidateTag } from "next/cache";

export async function publierArticle(formData: FormData) {
  // … enregistrement de l'article …
  revalidateTag("articles", "max");
  revalidatePath("/blog");
}
```

> **Selon la version.** Dans Next.js 16, `revalidateTag` prend un **second argument** (un profil de durée de vie, `"max"` étant recommandé) : les données sont marquées périmées et régénérées à la prochaine visite. La forme à un seul argument est dépréciée. Next.js 16 ajoute aussi `updateTag(tag)`, utilisable **uniquement dans une Server Action**, qui expire immédiatement les données pour que l'utilisateur voie aussitôt sa propre modification. Dans les versions antérieures, `revalidateTag(tag)` prenait un seul argument.

SMK Academy appelle `revalidatePath("/tableau-de-bord")` après qu'un étudiant a terminé une leçon (`src/app/actions/learning.ts`).

## Le modèle Cache Components (aperçu)

Avec `cacheComponents: true`, la logique s'inverse : **rien n'est mis en cache tant que vous ne le demandez pas**, et vous le demandez avec la directive **`"use cache"`**, placée en tête d'une fonction ou d'un composant :

```tsx
// lib/categories.ts — uniquement avec cacheComponents: true
import { cacheLife, cacheTag } from "next/cache";

export async function lireCategories() {
  "use cache";
  cacheLife("hours");
  cacheTag("categories");
  const res = await fetch("https://cms.exemple.fr/categories");
  return res.json();
}
```

Les arguments de la fonction font partie de la clé du cache ; `cacheLife` fixe la durée, `cacheTag` l'étiquette à revalider. Ce modèle impose aussi d'envelopper dans `<Suspense>` les parties qui lisent des données propres à la requête. C'est un sujet à part entière : si votre projet l'utilise, suivez la documentation de votre version.

## À retenir

- Rendu **statique** (à la compilation) ou **dynamique** (à chaque requête) ; `cookies()`, `headers()` et `searchParams` rendent une route dynamique.
- Sans Cache Components (Next.js 15 et 16), `fetch` n'est pas mis en cache par défaut : `cache: "force-cache"` ou `next: { revalidate: n }`.
- La revalidation temporelle sert la version périmée pendant la régénération.
- À la demande : `revalidatePath`, `revalidateTag(tag, "max")` (Next.js 16), `updateTag` dans une Server Action.
- Le cache se teste avec `next build` puis `next start`, pas avec `next dev`.

## Exercices

### Exercice 1 — Choisir la stratégie

Pour chaque donnée, proposez un réglage : (a) la liste des pays, qui ne change jamais ; (b) les articles d'un blog publiés quelques fois par semaine ; (c) le solde du compte de l'utilisateur connecté.

```solution-text
(a) cache: "force-cache" : en cache sans limite (revalidation manuelle si la liste change un jour).
(b) mise en cache avec une étiquette ("articles") et revalidation à la demande lors de chaque
    publication ; éventuellement next: { revalidate: 3600 } en filet de sécurité.
(c) aucun cache partagé (cache: "no-store", page dynamique) : donnée personnelle qui doit être exacte.
```

### Exercice 2 — Prédire le cache

Avec `creerCache(10, …)`, quelles lignes affiche une lecture aux instants 0, 5, 12 et 13 ? Vérifiez en exécutant le code.

```solution-ts
type Entree = { valeur: string; creeA: number };

function creerCache(revalidate: number, produire: (t: number) => string) {
  let entree: Entree | null = null;
  return function lire(maintenant: number): string {
    if (!entree) {
      entree = { valeur: produire(maintenant), creeA: maintenant };
      return entree.valeur + " (calculée)";
    }
    if (maintenant - entree.creeA >= revalidate) {
      const perimee = entree.valeur;
      entree = { valeur: produire(maintenant), creeA: maintenant };
      return perimee + " (périmée, régénération lancée)";
    }
    return entree.valeur + " (en cache)";
  };
}

const lire = creerCache(10, (t) => `v${t}`);
for (const t of [0, 5, 12, 13]) console.log(`t=${t} -> ${lire(t)}`);
```

```text
t=0 -> v0 (calculée)
t=5 -> v0 (en cache)
t=12 -> v0 (périmée, régénération lancée)
t=13 -> v12 (en cache)
```
"""

M3_L3 = r"""
## Afficher sans tout attendre

Une page de tableau de bord affiche un en-tête (rapide), des statistiques (lentes, 2 secondes) et des recommandations (lentes elles aussi). Sans précaution, **toute la page** attend la donnée la plus lente. Le **streaming** permet d'envoyer d'abord ce qui est prêt, puis le reste au fur et à mesure.

Vous avez vu au module 1 que `loading.tsx` crée une frontière `<Suspense>` autour de **toute** la page. Pour un contrôle plus fin, placez vous-même des frontières `<Suspense>` autour des **parties lentes**.

## Des frontières `<Suspense>` ciblées

```tsx
// app/tableau-de-bord/page.tsx
import { Suspense } from "react";
import { Statistiques } from "./statistiques";
import { Recommandations } from "./recommandations";

export default function TableauDeBord() {
  return (
    <main>
      <h1>Tableau de bord</h1>
      <Suspense fallback={<p>Chargement des statistiques…</p>}>
        <Statistiques />
      </Suspense>
      <Suspense fallback={<p>Chargement des recommandations…</p>}>
        <Recommandations />
      </Suspense>
    </main>
  );
}
```

```tsx
// app/tableau-de-bord/statistiques.tsx
import { lireStatistiques } from "@/lib/statistiques";

export async function Statistiques() {
  const stats = await lireStatistiques(); // requête lente
  return <p>{stats.lecons} leçons terminées</p>;
}
```

Déroulement :

1. le serveur envoie immédiatement le titre et les deux textes de remplacement ;
2. chaque composant `async` charge ses données **en parallèle** des autres ;
3. dès qu'un composant est prêt, son HTML est envoyé dans la même réponse et remplace son *fallback*.

Remarquez que la page elle-même n'est **pas** `async` : elle ne bloque sur rien. Ce sont les composants enfants qui attendent leurs données. Déplacer le `await` vers le composant qui utilise la donnée est la technique principale pour éviter qu'une donnée lente ne bloque toute la page.

> Où placer les frontières ? Autour des blocs **indépendants et visuellement distincts**. Trop de frontières produisent un affichage qui « clignote » morceau par morceau ; une seule autour de tout revient à `loading.tsx`.

## Transmettre une promesse à un Client Component

Un Server Component peut aussi **lancer** une requête sans l'attendre et passer la **promesse** à un Client Component, qui la lit avec le hook `use` de React (React 19) :

```tsx
// app/articles/[slug]/page.tsx (extrait)
import { Suspense } from "react";
import { lireCommentaires } from "@/lib/commentaires";
import { Commentaires } from "./commentaires";

export default function ArticlePage() {
  const commentaires = lireCommentaires("cache"); // pas d'await : la promesse est transmise
  return (
    <Suspense fallback={<p>Chargement des commentaires…</p>}>
      <Commentaires commentaires={commentaires} />
    </Suspense>
  );
}
```

```tsx
// app/articles/[slug]/commentaires.tsx
"use client";

import { use } from "react";

type Commentaire = { id: number; auteur: string; texte: string };

export function Commentaires({ commentaires }: { commentaires: Promise<Commentaire[]> }) {
  const liste = use(commentaires); // suspend jusqu'à la résolution
  return (
    <ul>
      {liste.map((c) => (
        <li key={c.id}>
          <strong>{c.auteur}</strong> : {c.texte}
        </li>
      ))}
    </ul>
  );
}
```

Les promesses font partie des valeurs que React sait transmettre du serveur au client. Cette technique est utile quand le composant qui affiche la donnée doit aussi être interactif (tri, filtre).

## Pré-générer les pages dynamiques : `generateStaticParams`

Une route comme `app/blog/[slug]/page.tsx` correspond à une infinité d'URL. Si les articles sont connus à la compilation, on peut demander à Next.js de **pré-rendre** chacun d'eux en exportant `generateStaticParams` :

```tsx
// app/blog/[slug]/page.tsx (extrait)
import { listerArticles } from "@/lib/articles";

export async function generateStaticParams() {
  const articles = await listerArticles();
  return articles.map((a) => ({ slug: a.slug }));
}
```

La fonction renvoie **un objet par page**, dont les clés correspondent aux segments dynamiques. Elle s'exécute pendant `next build`. Une URL absente de la liste reste servie à la demande, sauf si vous exportez `export const dynamicParams = false`, auquel cas elle renvoie une 404.

Le format attendu se vérifie simplement :

```ts
type Article = { slug: string; titre: string; publie: boolean };

function parametresStatiques(articles: Article[]): { slug: string }[] {
  return articles.filter((a) => a.publie).map((a) => ({ slug: a.slug }));
}

const articles: Article[] = [
  { slug: "routage", titre: "Le routage", publie: true },
  { slug: "brouillon-cache", titre: "Brouillon", publie: false },
  { slug: "actions", titre: "Les Server Actions", publie: true },
];
console.log(parametresStatiques(articles));
```

```text
[ { slug: 'routage' }, { slug: 'actions' } ]
```

Les brouillons sont exclus : ils ne doivent pas être pré-rendus, ni d'ailleurs affichés publiquement.

## Combiner : statique, revalidé et streamé

Une page d'article typique combine les techniques de ce module :

| Partie | Technique |
|---|---|
| contenu de l'article | pré-rendu (`generateStaticParams`), revalidé à la publication |
| titre de l'onglet | `generateMetadata`, avec la même fonction de lecture dédupliquée |
| commentaires | chargés à la requête, dans une frontière `<Suspense>` |
| bouton « J'aime » | Client Component |

> Une page qui lit les **cookies** (session) est dynamique en entier dans le modèle sans Cache Components. Si seule une petite partie dépend de l'utilisateur, isolez-la (composant client qui interroge une API, ou modèle Cache Components) pour garder le reste statique.

## À retenir

- `<Suspense fallback={…}>` autour d'un composant `async` lent : le reste de la page s'affiche sans l'attendre.
- Déplacez le `await` dans le composant qui utilise la donnée.
- Une promesse peut être passée à un Client Component, qui la lit avec `use()`.
- `generateStaticParams` renvoie la liste des paramètres à pré-rendre pendant `next build`.
- `dynamicParams = false` transforme les paramètres non listés en 404.

## Exercices

### Exercice 1 — Découper la page

Une page produit affiche la fiche (rapide), les avis (lents) et des produits similaires (lents). Écrivez le composant de page avec deux frontières Suspense, en supposant les composants `Fiche`, `Avis` et `Similaires` existants.

```solution-tsx
// app/produits/page.tsx
import { Suspense } from "react";
import { Avis, Fiche, Similaires } from "./composants";

export default function ProduitPage() {
  return (
    <main>
      <Fiche />
      <Suspense fallback={<p>Chargement des avis…</p>}>
        <Avis />
      </Suspense>
      <Suspense fallback={<p>Chargement des suggestions…</p>}>
        <Similaires />
      </Suspense>
    </main>
  );
}
```

### Exercice 2 — Paramètres à deux segments

Pour `app/blog/[categorie]/[slug]/page.tsx`, écrivez la fonction qui produit les paramètres à partir d'articles `{ categorie, slug }`, et testez-la.

```solution-ts
type Article = { categorie: string; slug: string };

function parametres(articles: Article[]): { categorie: string; slug: string }[] {
  return articles.map(({ categorie, slug }) => ({ categorie, slug }));
}

console.log(parametres([
  { categorie: "bases", slug: "routage" },
  { categorie: "donnees", slug: "cache" },
]));
```

```text
[
  { categorie: 'bases', slug: 'routage' },
  { categorie: 'donnees', slug: 'cache' }
]
```

### Exercice 3 — Pourquoi la page reste blanche ?

Une page `async` fait `await lireStatistiques()` (3 s) **avant** son `return`, et place `<Suspense>` autour du composant qui affiche les statistiques. Le titre n'apparaît qu'après 3 secondes. Pourquoi ?

```solution-text
L'attente se fait dans la page elle-même, avant que la frontière Suspense ne soit rendue : toute la
page est bloquée. Il faut déplacer l'await dans le composant enfant (Statistiques), placé dans la
frontière Suspense ; la page rend alors immédiatement le titre et le fallback.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Formulaires, routes dynamiques et API
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Qu'est-ce qu'une Server Action ?

Une **Server Action** est une fonction `async` qui s'exécute **sur le serveur** mais que l'on peut appeler depuis l'interface, typiquement en la passant à l'attribut `action` d'un formulaire. Next.js crée pour vous le point d'accès HTTP : pas d'API à écrire, pas de `fetch` à gérer.

On la déclare avec la directive **`"use server"`**, en tête d'un fichier (toutes les fonctions exportées deviennent des actions) :

```tsx
// app/actions.ts
"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { enregistrerArticle } from "@/lib/articles";

export async function creerArticle(formData: FormData) {
  const titre = String(formData.get("titre") ?? "").trim();
  const contenu = String(formData.get("contenu") ?? "").trim();
  const article = await enregistrerArticle({ titre, contenu });
  revalidatePath("/blog");
  redirect(`/blog/${article.slug}`);
}
```

```tsx
// app/blog/nouveau/page.tsx
import { creerArticle } from "@/app/actions";

export default function NouvelArticle() {
  return (
    <form action={creerArticle}>
      <label htmlFor="titre">Titre</label>
      <input id="titre" name="titre" required />
      <label htmlFor="contenu">Contenu</label>
      <textarea id="contenu" name="contenu" required />
      <button type="submit">Publier</button>
    </form>
  );
}
```

À l'envoi, le navigateur transmet les champs ; l'action reçoit un objet **`FormData`** standard, dont on lit chaque champ par son attribut `name`. Atout majeur : ce formulaire **fonctionne même avant le chargement du JavaScript** (*amélioration progressive*), car c'est un vrai formulaire HTML.

> `"use server"` ne signifie **pas** « Server Component » : les Server Components n'ont besoin d'aucune directive. `"use server"` marque des fonctions appelables depuis le client.

## Après la modification : revalider et rediriger

Deux fonctions accompagnent presque toujours une action :

- **`revalidatePath(chemin)`** (ou `revalidateTag`) : les pages qui affichent les données modifiées seront recalculées (module 3) ;
- **`redirect(url)`** de `next/navigation` : envoie l'utilisateur vers une autre page.

`redirect` fonctionne en **levant une exception spéciale** que Next.js intercepte : appelez-le **en dehors** d'un bloc `try/catch`, sinon votre `catch` l'avalerait. Le code écrit après `redirect` ne s'exécute pas.

## Valider : ne jamais faire confiance au client

Les attributs `required` ou `maxLength` du formulaire améliorent l'expérience, mais **ne protègent rien** : n'importe qui peut envoyer une requête forgée. Une Server Action est un **point d'entrée public**, accessible par une requête POST directe ; elle doit :

1. **vérifier l'identité et les droits** de l'utilisateur (module 5) ;
2. **valider chaque champ** reçu ;
3. renvoyer une erreur compréhensible sans détails internes.

La validation est une logique pure, facile à tester seule :

```ts
type Resultat = { ok: true; titre: string; contenu: string } | { ok: false; erreurs: Record<string, string> };

function validerArticle(champs: Record<string, string | undefined>): Resultat {
  const titre = (champs.titre ?? "").trim();
  const contenu = (champs.contenu ?? "").trim();
  const erreurs: Record<string, string> = {};
  if (titre.length < 5) erreurs.titre = "Le titre doit compter au moins 5 caractères.";
  if (titre.length > 120) erreurs.titre = "Le titre ne doit pas dépasser 120 caractères.";
  if (contenu.length < 20) erreurs.contenu = "Le contenu doit compter au moins 20 caractères.";
  return Object.keys(erreurs).length ? { ok: false, erreurs } : { ok: true, titre, contenu };
}

console.log(validerArticle({ titre: "  Le cache  ", contenu: "Un article assez long pour passer." }));
console.log(validerArticle({ titre: "Hop", contenu: "" }));
```

```text
{
  ok: true,
  titre: 'Le cache',
  contenu: 'Un article assez long pour passer.'
}
{
  ok: false,
  erreurs: {
    titre: 'Le titre doit compter au moins 5 caractères.',
    contenu: 'Le contenu doit compter au moins 20 caractères.'
  }
}
```

Dans un vrai projet, on utilise souvent une bibliothèque de schémas comme **Zod** : SMK Academy valide ainsi chaque champ de ses actions (`z.uuid().parse(form.get("courseId"))`, par exemple).

## Afficher les erreurs : `useActionState`

Pour renvoyer un message au formulaire, on utilise le hook **`useActionState`** de React 19 dans un Client Component. L'action reçoit alors **l'état précédent** en premier argument et renvoie le nouvel état :

```tsx
// app/actions-article.ts
"use server";

import { redirect } from "next/navigation";

export type EtatFormulaire = { erreur?: string };

export async function publier(_precedent: EtatFormulaire, formData: FormData): Promise<EtatFormulaire> {
  const titre = String(formData.get("titre") ?? "").trim();
  if (titre.length < 5) return { erreur: "Le titre doit compter au moins 5 caractères." };
  // … vérification de l'utilisateur, enregistrement, revalidation …
  redirect("/blog");
}
```

```tsx
// app/blog/nouveau/formulaire.tsx
"use client";

import { useActionState } from "react";
import { publier, type EtatFormulaire } from "@/app/actions-article";

export function FormulaireArticle() {
  const [etat, action, enCours] = useActionState<EtatFormulaire, FormData>(publier, {});
  return (
    <form action={action}>
      <label htmlFor="titre">Titre</label>
      <input id="titre" name="titre" aria-describedby="erreur-titre" />
      {etat.erreur && (
        <p id="erreur-titre" role="alert">
          {etat.erreur}
        </p>
      )}
      <button type="submit" disabled={enCours}>
        {enCours ? "Publication…" : "Publier"}
      </button>
    </form>
  );
}
```

`useActionState` renvoie l'état courant, l'action à brancher sur le formulaire et un booléen **`enCours`** (*pending*) pour désactiver le bouton pendant l'envoi. C'est exactement le schéma du formulaire de quiz de SMK Academy (`src/components/quiz-form.tsx`). Le hook `useFormStatus` de `react-dom` donne aussi l'état d'envoi, depuis un composant placé **à l'intérieur** du formulaire.

## Passer un identifiant à une action

Pour supprimer un article précis, on peut transmettre son identifiant par un champ caché, ou lier l'argument avec `bind` :

```tsx
// app/blog/[slug]/bouton-supprimer.tsx
import { supprimerArticle } from "@/app/actions";

export function BoutonSupprimer({ id }: { id: string }) {
  const supprimer = supprimerArticle.bind(null, id); // l'action recevra (id, formData)
  return (
    <form action={supprimer}>
      <button type="submit">Supprimer</button>
    </form>
  );
}
```

Dans les deux cas, l'identifiant **vient du client** : l'action doit vérifier que l'utilisateur a le droit de supprimer **cet** article.

## À retenir

- `"use server"` déclare des Server Actions ; on les passe à `<form action={…}>`, qui fonctionne même sans JavaScript.
- L'action reçoit un `FormData` ; elle valide chaque champ et vérifie l'utilisateur : c'est un point d'entrée public.
- Après la modification : `revalidatePath` / `revalidateTag`, puis `redirect` (hors `try/catch`).
- `useActionState` (React 19) renvoie état, action et indicateur d'envoi pour afficher erreurs et chargement.
- Les données transmises par le client (champs cachés, arguments liés) ne sont jamais fiables.

## Exercices

### Exercice 1 — Valider un email

Écrivez `validerInscription({ email, nom })` : l'email doit contenir un `@` et un point après lui ; le nom au moins 2 caractères. Testez avec `lea@exemple.fr` / `Léa`, puis `lea.exemple.fr` / `L`.

```solution-ts
function validerInscription(champs: { email?: string; nom?: string }): string[] {
  const erreurs: string[] = [];
  const email = (champs.email ?? "").trim();
  const nom = (champs.nom ?? "").trim();
  const arobase = email.indexOf("@");
  if (arobase < 1 || !email.slice(arobase + 1).includes(".")) erreurs.push("Email invalide.");
  if (nom.length < 2) erreurs.push("Nom trop court.");
  return erreurs;
}

console.log(validerInscription({ email: "lea@exemple.fr", nom: "Léa" }));
console.log(validerInscription({ email: "lea.exemple.fr", nom: "L" }));
```

```text
[]
[ 'Email invalide.', 'Nom trop court.' ]
```

### Exercice 2 — Le redirect avalé

Ce code ne redirige jamais. Pourquoi ? `try { await enregistrer(); redirect("/blog"); } catch { return { erreur: "Échec" }; }`

```solution-text
redirect() fonctionne en levant une exception spéciale ; ici le bloc catch l'intercepte et renvoie
{ erreur: "Échec" }. Il faut appeler redirect() après le try/catch :
try { await enregistrer(); } catch { return { erreur: "Échec" }; }
redirect("/blog");
```

### Exercice 3 — Action de suppression

Écrivez l'action `supprimerArticle(id, formData)` qui vérifie l'utilisateur avec `lireUtilisateur()` (renvoie `null` si personne n'est connecté), vérifie qu'il est l'auteur avec `lireArticleParId(id)`, supprime, puis revalide `/blog` et redirige.

```solution-tsx
// app/actions.ts (extrait)
"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { effacerArticle, lireArticleParId, lireUtilisateur } from "@/lib/articles";

export async function supprimerArticle(id: string, _formData: FormData) {
  const utilisateur = await lireUtilisateur();
  if (!utilisateur) redirect("/connexion");
  const article = await lireArticleParId(id);
  if (!article || article.auteurId !== utilisateur.id) throw new Error("Action non autorisée.");
  await effacerArticle(id);
  revalidatePath("/blog");
  redirect("/blog");
}
```
"""

M4_L2 = r"""
## Les segments dynamiques

Un dossier dont le nom est entre crochets est un **segment dynamique** : il correspond à n'importe quelle valeur à cette position de l'URL.

| Dossier | Exemples d'URL | `params` reçus |
|---|---|---|
| `app/blog/[slug]/` | `/blog/routage` | `{ slug: "routage" }` |
| `app/boutique/[categorie]/[id]/` | `/boutique/livres/42` | `{ categorie: "livres", id: "42" }` |
| `app/docs/[...chemin]/` | `/docs/a/b/c` | `{ chemin: ["a", "b", "c"] }` |
| `app/docs/[[...chemin]]/` | `/docs` **et** `/docs/a/b` | `{}` ou `{ chemin: ["a", "b"] }` |

- `[...nom]` est un segment **attrape-tout** (*catch-all*) : il capture un ou plusieurs segments, sous forme de tableau ;
- `[[...nom]]` est **facultatif** : il accepte aussi l'URL sans segment supplémentaire.

Les valeurs sont toujours des **chaînes** (ou des tableaux de chaînes) : `/boutique/livres/42` donne `id: "42"`, pas le nombre 42.

## Lire `params` : une promesse

La page reçoit les valeurs dans la prop `params`.

> **Selon la version.** Depuis Next.js 15, `params` et `searchParams` sont des **promesses** qu'il faut attendre avec `await`. Dans Next.js 14 et avant, c'étaient des objets ordinaires : les anciens tutoriels écrivent `params.slug` directement, ce qui ne fonctionne plus.

```tsx
// app/blog/[slug]/page.tsx
import { notFound } from "next/navigation";
import { lireArticle } from "@/lib/articles";

type Props = { params: Promise<{ slug: string }> };

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
  const article = await lireArticle(slug);
  if (!article) notFound();
  return (
    <article>
      <h1>{article.titre}</h1>
      <p>{article.resume}</p>
    </article>
  );
}
```

C'est exactement la forme utilisée par SMK Academy : `type Props = { params: Promise<{ slug: string }> }` dans `src/app/formations/[slug]/page.tsx`.

> Les versions récentes génèrent aussi des types globaux comme `PageProps<"/blog/[slug]">` pendant `next dev` ou `next build`. Ils évitent d'écrire le type à la main ; le type explicite ci-dessus fonctionne partout.

Dans un **Client Component**, on lit les paramètres avec le hook `useParams()` de `next/navigation`.

## Les paramètres de recherche : `searchParams`

La partie `?q=react&page=2` de l'URL arrive dans la prop **`searchParams`** de la page (uniquement `page.tsx`, pas les layouts). Une même clé peut apparaître plusieurs fois (`?tag=a&tag=b`) : chaque valeur est donc de type `string | string[] | undefined`.

```tsx
// app/blog/page.tsx
type Props = { searchParams: Promise<{ [cle: string]: string | string[] | undefined }> };

export default async function BlogPage({ searchParams }: Props) {
  const { q } = await searchParams;
  const recherche = typeof q === "string" ? q.trim() : "";
  return <p>Recherche : {recherche || "(aucune)"}</p>;
}
```

Comme toute donnée venue du client, les paramètres de recherche doivent être **validés** : un numéro de page peut valoir `"abc"`, `"-3"` ou `"999999"`.

```ts
function lirePage(valeur: string | string[] | undefined, nbPages: number): number {
  const brut = Array.isArray(valeur) ? valeur[0] : valeur;
  const n = Number.parseInt(brut ?? "1", 10);
  if (Number.isNaN(n) || n < 1) return 1;
  return Math.min(n, nbPages);
}

console.log(lirePage(undefined, 5));
console.log(lirePage("3", 5));
console.log(lirePage("abc", 5));
console.log(lirePage("-2", 5));
console.log(lirePage("40", 5));
console.log(lirePage(["2", "4"], 5));
```

```text
1
3
1
1
5
2
```

Lire `searchParams` rend la page **dynamique** (rendue à chaque requête) : c'est normal pour une page de recherche.

## Métadonnées dynamiques : `generateMetadata`

Le titre de l'onglet d'un article dépend de l'article. On exporte alors une fonction **`generateMetadata`**, qui reçoit les mêmes `params` que la page :

```tsx
// app/blog/[slug]/page.tsx (extrait)
import type { Metadata } from "next";
import { lireArticle } from "@/lib/articles";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const article = await lireArticle(slug);
  if (!article) return { title: "Article introuvable" };
  return { title: article.titre, description: article.resume };
}
```

`lireArticle` est appelée deux fois (métadonnées et page) : enveloppée dans `cache` de React, la lecture n'est faite qu'une fois par requête (module 3).

## Les segments attrape-tout en pratique

Un attrape-tout sert par exemple à une documentation organisée en arborescence. Le tableau reçu se transforme facilement en fil d'Ariane :

```ts
function filAriane(chemin: string[] | undefined): { libelle: string; href: string }[] {
  const etapes = [{ libelle: "Documentation", href: "/docs" }];
  (chemin ?? []).forEach((segment, i) => {
    const href = "/docs/" + (chemin ?? []).slice(0, i + 1).map(encodeURIComponent).join("/");
    etapes.push({ libelle: decodeURIComponent(segment).replaceAll("-", " "), href });
  });
  return etapes;
}

console.log(filAriane(undefined).map((e) => e.libelle).join(" > "));
console.log(filAriane(["guides", "mise-en-cache"]).map((e) => `${e.libelle} (${e.href})`).join(" > "));
```

```text
Documentation
Documentation (/docs) > guides (/docs/guides) > mise en cache (/docs/guides/mise-en-cache)
```

## Ordre de priorité des routes

Si `app/blog/nouveau/page.tsx` et `app/blog/[slug]/page.tsx` existent tous deux, l'URL `/blog/nouveau` correspond au dossier **statique** `nouveau` : un segment fixe l'emporte sur un segment dynamique, et un segment dynamique sur un attrape-tout. Vous pouvez donc créer une page « nouvel article » à côté d'une route `[slug]` sans conflit, mais aucun article ne pourra alors avoir le slug `nouveau`.

## À retenir

- `[nom]` = segment dynamique ; `[...nom]` = attrape-tout (tableau) ; `[[...nom]]` = attrape-tout facultatif.
- Depuis Next.js 15, `params` et `searchParams` sont des promesses : `const { slug } = await params`.
- Les valeurs sont des chaînes (ou tableaux) venues de l'URL : validez-les.
- `generateMetadata` produit des métadonnées à partir des paramètres ; `notFound()` si la ressource n'existe pas.
- Un segment fixe est prioritaire sur un segment dynamique.

## Exercices

### Exercice 1 — Lire un tri

Écrivez `lireTri(valeur)` qui accepte `"recent"`, `"ancien"` ou `"titre"` et renvoie `"recent"` pour toute autre valeur (y compris un tableau ou `undefined`).

```solution-ts
type Tri = "recent" | "ancien" | "titre";
const TRIS: readonly Tri[] = ["recent", "ancien", "titre"];

function lireTri(valeur: string | string[] | undefined): Tri {
  return typeof valeur === "string" && (TRIS as readonly string[]).includes(valeur) ? (valeur as Tri) : "recent";
}

console.log(lireTri("titre"), lireTri("prix"), lireTri(["ancien"]), lireTri(undefined));
```

```text
titre recent recent recent
```

### Exercice 2 — Page produit

Écrivez la page `app/boutique/[categorie]/[id]/page.tsx` qui affiche « Produit 42 de la catégorie livres » et renvoie une 404 si `id` n'est pas un entier positif.

```solution-tsx
// app/boutique/[categorie]/[id]/page.tsx
import { notFound } from "next/navigation";

type Props = { params: Promise<{ categorie: string; id: string }> };

export default async function ProduitPage({ params }: Props) {
  const { categorie, id } = await params;
  if (!/^[1-9]\d*$/.test(id)) notFound();
  return (
    <h1>
      Produit {id} de la catégorie {categorie}
    </h1>
  );
}
```

### Exercice 3 — Quelle route ?

Les dossiers `app/docs/page.tsx`, `app/docs/[slug]/page.tsx` et `app/docs/[...chemin]/page.tsx` existent. Quelle page sert `/docs`, `/docs/installation`, `/docs/guides/cache` ?

```solution-text
/docs                → app/docs/page.tsx
/docs/installation   → app/docs/[slug]/page.tsx (un seul segment : le segment dynamique simple l'emporte sur l'attrape-tout)
/docs/guides/cache   → app/docs/[...chemin]/page.tsx avec chemin = ["guides", "cache"]
```
"""

M4_L3 = r"""
## À quoi servent les route handlers ?

Les Server Components lisent les données, les Server Actions les modifient depuis vos formulaires. Mais il faut parfois exposer une **API HTTP** classique :

- un **webhook** appelé par un service externe (paiement, envoi d'emails) ;
- une API consommée par une **application mobile** ou un autre site ;
- un flux RSS, un fichier généré, une réponse JSON publique ;
- le retour d'un lien de connexion envoyé par email.

C'est le rôle des **route handlers** : un fichier **`route.ts`** dans le dossier `app/` qui exporte une fonction par **méthode HTTP**.

## Un premier route handler

```tsx
// app/api/articles/route.ts
import { listerArticles } from "@/lib/articles";

export async function GET() {
  const articles = await listerArticles();
  return Response.json(articles.map(({ slug, titre }) => ({ slug, titre })));
}
```

L'URL `/api/articles` renvoie désormais du JSON. Les noms de fonctions reconnus sont `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD` et `OPTIONS` ; une méthode non exportée reçoit une réponse **405** (*Method Not Allowed*).

Le dossier `api/` n'est qu'une convention de nommage. Règle à connaître : **un même dossier ne peut pas contenir à la fois `page.tsx` et `route.ts`**, puisque les deux répondraient à la même URL.

## Request et Response : les standards du web

Un route handler reçoit un objet **`Request`** et renvoie un objet **`Response`** : ce sont les classes standard du web, disponibles aussi dans Node.js. Next.js propose des versions enrichies, `NextRequest` (avec `request.nextUrl`, `request.cookies`) et `NextResponse` (avec `NextResponse.redirect`, la gestion des cookies), mais la logique de base peut s'écrire avec les seuls standards, ce qui permet de la **tester sans Next.js** :

```ts
type Article = { slug: string; titre: string };
const ARTICLES: Article[] = [
  { slug: "routage", titre: "Le routage par dossiers" },
  { slug: "cache", titre: "Comprendre le cache" },
];

async function GET(request: Request): Promise<Response> {
  const q = new URL(request.url).searchParams.get("q")?.toLowerCase() ?? "";
  const resultats = ARTICLES.filter((a) => a.titre.toLowerCase().includes(q));
  return Response.json({ total: resultats.length, resultats });
}

async function main() {
  const reponse = await GET(new Request("http://localhost:3000/api/articles?q=cache"));
  console.log(reponse.status, reponse.headers.get("content-type"));
  console.log(JSON.stringify(await reponse.json()));
}
main();
```

```text
200 application/json
{"total":1,"resultats":[{"slug":"cache","titre":"Comprendre le cache"}]}
```

`Response.json(données, { status })` produit la réponse JSON avec le bon en-tête `Content-Type`.

## Recevoir des données : POST

```tsx
// app/api/abonnements/route.ts
import { NextResponse, type NextRequest } from "next/server";

export async function POST(request: NextRequest) {
  let corps: unknown;
  try {
    corps = await request.json();
  } catch {
    return NextResponse.json({ erreur: "Corps JSON invalide." }, { status: 400 });
  }
  const email = typeof corps === "object" && corps !== null && "email" in corps ? String(corps.email) : "";
  if (!email.includes("@")) {
    return NextResponse.json({ erreur: "Email invalide." }, { status: 422 });
  }
  // … enregistrement (requête paramétrée) …
  return NextResponse.json({ ok: true }, { status: 201 });
}
```

Les **codes de statut** donnent le sens de la réponse :

| Code | Signification | Usage |
|---|---|---|
| 200 | OK | lecture réussie |
| 201 | Created | ressource créée |
| 400 | Bad Request | requête mal formée (JSON illisible) |
| 401 | Unauthorized | non authentifié |
| 403 | Forbidden | authentifié mais pas autorisé |
| 404 | Not Found | ressource absente |
| 422 | Unprocessable Content | données reçues mais invalides |
| 500 | Internal Server Error | erreur imprévue côté serveur |

Comme les Server Actions, un route handler est un **point d'entrée public** : validation des données, vérification de l'utilisateur et messages d'erreur sans détails internes sont obligatoires.

## Segments dynamiques dans une API

Les route handlers suivent les mêmes règles de dossiers que les pages. Le second argument contient `params`, **une promesse** depuis Next.js 15 :

```tsx
// app/api/articles/[slug]/route.ts
import { lireArticle } from "@/lib/articles";

export async function GET(_request: Request, { params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const article = await lireArticle(slug);
  if (!article) return Response.json({ erreur: "Article introuvable." }, { status: 404 });
  return Response.json(article);
}
```

## Cache des route handlers

> **Selon la version.** Depuis Next.js 15, une fonction `GET` n'est **plus mise en cache par défaut** : elle s'exécute à chaque requête. On peut la rendre statique avec `export const dynamic = "force-static"`. Avec le modèle Cache Components (Next.js 16), les `GET` suivent les mêmes règles de pré-rendu que les pages. Les autres méthodes (`POST`…) ne sont jamais mises en cache.

## Un exemple réel : le retour d'un lien envoyé par email

SMK Academy utilise un route handler, `src/app/auth/confirm/route.ts`, comme point d'arrivée des liens de confirmation d'inscription. Simplifié, il :

1. lit les paramètres de l'URL avec `request.nextUrl.searchParams` ;
2. vérifie le jeton auprès du service d'authentification ;
3. redirige avec `NextResponse.redirect(new URL(suite, origin))`, en ayant vérifié que `suite` est bien un **chemin interne** (sinon un attaquant pourrait fabriquer un lien qui redirige vers un site piégé : c'est une **redirection ouverte**).

```ts
function cheminInterneSur(valeur: string | null): string {
  if (!valeur || !valeur.startsWith("/") || valeur.startsWith("//") || valeur.includes("\\")) {
    return "/tableau-de-bord";
  }
  return valeur;
}

console.log(cheminInterneSur("/formations/nextjs"));
console.log(cheminInterneSur("https://site-piege.exemple"));
console.log(cheminInterneSur("//site-piege.exemple"));
console.log(cheminInterneSur(null));
```

```text
/formations/nextjs
/tableau-de-bord
/tableau-de-bord
/tableau-de-bord
```

`//site-piege.exemple` est piégeux : pour un navigateur, une URL commençant par `//` désigne un **autre domaine**.

## Server Action ou route handler ?

| Situation | Choix |
|---|---|
| formulaire ou bouton de votre propre interface | Server Action |
| appel par un service externe (webhook) | route handler |
| API publique, application mobile | route handler |
| fichier généré (RSS, CSV, image) | route handler |
| lecture de données pour une page | ni l'un ni l'autre : Server Component |

## À retenir

- `route.ts` exporte une fonction par méthode HTTP (`GET`, `POST`…) ; pas de `page.tsx` dans le même dossier.
- Entrée `Request` (ou `NextRequest`), sortie `Response` (`Response.json`, `NextResponse.json`, `NextResponse.redirect`).
- Codes de statut explicites : 400, 401, 403, 404, 422…
- `params` est une promesse depuis Next.js 15 ; `GET` n'est plus mis en cache par défaut.
- Point d'entrée public : valider, authentifier, refuser les redirections vers l'extérieur.

## Exercices

### Exercice 1 — API de santé

Écrivez `app/api/sante/route.ts` qui répond `{ "statut": "ok" }` en `GET`, avec l'en-tête `Cache-Control: no-store`.

```solution-tsx
// app/api/sante/route.ts
export function GET() {
  return Response.json({ statut: "ok" }, { headers: { "Cache-Control": "no-store" } });
}
```

### Exercice 2 — Tester un POST

Écrivez une fonction `POST(request: Request)` qui lit `{ "nom": "…" }` et renvoie 422 si le nom est vide, 201 sinon ; testez-la avec deux requêtes.

```solution-ts
async function POST(request: Request): Promise<Response> {
  const corps = (await request.json()) as { nom?: unknown };
  const nom = typeof corps.nom === "string" ? corps.nom.trim() : "";
  if (!nom) return Response.json({ erreur: "Nom obligatoire." }, { status: 422 });
  return Response.json({ bienvenue: nom }, { status: 201 });
}

async function main() {
  const envoyer = (corps: object) =>
    POST(new Request("http://localhost/api/inscrits", { method: "POST", body: JSON.stringify(corps) }));
  for (const corps of [{ nom: "  Karim " }, { nom: "" }]) {
    const r = await envoyer(corps);
    console.log(r.status, JSON.stringify(await r.json()));
  }
}
main();
```

```text
201 {"bienvenue":"Karim"}
422 {"erreur":"Nom obligatoire."}
```

### Exercice 3 — Le bon outil

Pour chaque besoin, choisissez Server Action ou route handler : (a) bouton « Ajouter aux favoris » ; (b) notification envoyée par un prestataire de paiement ; (c) flux RSS du blog.

```solution-text
(a) Server Action : interaction avec votre propre interface.
(b) Route handler : appel HTTP par un service externe (webhook), à authentifier par sa signature.
(c) Route handler : il renvoie un document XML, pas une page React.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Authentification, déploiement et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Authentification et autorisation

Deux questions distinctes :

- **authentification** : *qui êtes-vous ?* (connexion par mot de passe, lien magique, compte Google…) ;
- **autorisation** : *avez-vous le droit de faire ceci ?* (lire ce cours, modifier cet article, accéder à l'administration).

Next.js ne fournit pas de système de comptes clés en main. On utilise en général une **bibliothèque** ou un **service d'authentification** (SMK Academy utilise Supabase Auth). Cette leçon présente les **principes** à respecter quelle que soit la solution choisie : ce sont eux qui évitent les failles.

> Ne programmez pas vous-même le stockage des mots de passe ou la cryptographie des sessions dans un projet réel : utilisez une solution éprouvée. Les exemples ci-dessous servent à comprendre.

## La session

Après la connexion, le serveur doit reconnaître l'utilisateur à chaque requête. Il lui remet pour cela une **session**, conservée dans un **cookie**. Deux approches :

| Approche | Contenu du cookie | Vérification |
|---|---|---|
| **sans état** (*stateless*) | un jeton signé (souvent un JWT) contenant l'identifiant | vérifier la signature |
| **en base** | un identifiant de session aléatoire | chercher la session en base |

Le cookie de session doit être protégé par ses **options** :

- `httpOnly` : inaccessible au JavaScript de la page (protège contre le vol par script injecté) ;
- `secure` : envoyé uniquement en HTTPS ;
- `sameSite: "lax"` : non envoyé lors de la plupart des requêtes provenant d'autres sites ;
- une **durée de vie** limitée.

Le principe du jeton signé : le serveur calcule une **signature** du contenu avec une clé secrète. Si quelqu'un modifie le contenu, la signature ne correspond plus. Démonstration avec l'API Web Crypto (HMAC-SHA-256), disponible dans Node.js :

```ts
const encodeur = new TextEncoder();

async function cle(secret: string) {
  return crypto.subtle.importKey("raw", encodeur.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign", "verify"]);
}
function versHex(octets: ArrayBuffer): string {
  return [...new Uint8Array(octets)].map((o) => o.toString(16).padStart(2, "0")).join("");
}
function depuisHex(hex: string): Uint8Array<ArrayBuffer> {
  return new Uint8Array((hex.match(/../g) ?? []).map((h) => parseInt(h, 16)));
}

async function signer(contenu: string, secret: string): Promise<string> {
  const signature = await crypto.subtle.sign("HMAC", await cle(secret), encodeur.encode(contenu));
  return `${contenu}.${versHex(signature)}`;
}
async function verifier(jeton: string, secret: string): Promise<string | null> {
  const point = jeton.lastIndexOf(".");
  const contenu = jeton.slice(0, point);
  const signature = depuisHex(jeton.slice(point + 1));
  const ok = await crypto.subtle.verify("HMAC", await cle(secret), signature, encodeur.encode(contenu));
  return ok ? contenu : null;
}

async function main() {
  const secret = "secret-de-demonstration-uniquement";
  const jeton = await signer("utilisateur=42", secret);
  console.log(await verifier(jeton, secret));
  console.log(await verifier(jeton.replace("utilisateur=42", "utilisateur=1"), secret));
  console.log(await verifier(jeton, "autre-secret"));
}
main();
```

```text
utilisateur=42
null
null
```

Le contenu modifié (`utilisateur=1`) ou une mauvaise clé donnent `null` : le jeton est refusé. Le secret réel se place dans une variable d'environnement serveur, jamais dans le code. Un jeton signé n'est **pas chiffré** : n'y mettez aucune donnée confidentielle.

## Où vérifier l'utilisateur ?

C'est le point le plus important de la leçon : **vérifiez au plus près des données**, à **chaque point d'entrée**.

| Point d'entrée | Vérification |
|---|---|
| Server Component qui lit des données privées | oui, via la couche d'accès aux données |
| Server Action | oui, **dans l'action** : une vérification dans la page ne la protège pas |
| Route handler | oui, dans chaque méthode |
| Proxy | vérification **optimiste** seulement (redirection rapide) |

Le **proxy** (`proxy.ts` à la racine du projet ou dans `src/`) s'exécute avant chaque requête correspondant à son `matcher`. Il convient pour **rediriger** rapidement un visiteur non connecté vers la page de connexion, mais il ne doit pas être la seule barrière : une erreur dans le `matcher`, et une route n'est plus protégée.

> **Selon la version.** Ce fichier s'appelait `middleware.ts` (fonction `middleware`) jusqu'à Next.js 15. Next.js 16 l'a renommé `proxy.ts` (fonction `proxy`) et l'exécute par défaut avec le runtime Node.js ; l'ancien nom est déprécié.

```tsx
// proxy.ts (simplifié)
import { NextResponse, type NextRequest } from "next/server";

export function proxy(request: NextRequest) {
  const connecte = request.cookies.has("session");
  if (!connecte) {
    const url = request.nextUrl.clone();
    url.pathname = "/connexion";
    url.search = `?suite=${encodeURIComponent(request.nextUrl.pathname)}`;
    return NextResponse.redirect(url);
  }
  return NextResponse.next();
}

export const config = { matcher: ["/compte/:path*", "/admin/:path*"] };
```

Ce proxy vérifie seulement la **présence** d'un cookie : c'est une vérification optimiste. La vraie vérification (signature, session en base) a lieu dans la couche d'accès aux données. SMK Academy suit ce schéma : `src/proxy.ts` rafraîchit la session et redirige, tandis que `getCurrentUser()` (`src/lib/supabase/server.ts`) vérifie l'identité côté serveur, et que la base applique ses propres règles d'accès.

## Une couche d'accès aux données qui vérifie

```tsx
// lib/dal.ts
import "server-only";
import { cache } from "react";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { verifierSession } from "@/lib/session";

export const utilisateurCourant = cache(async () => {
  const jeton = (await cookies()).get("session")?.value;
  if (!jeton) return null;
  return verifierSession(jeton); // { id, role } ou null si invalide ou expirée
});

export async function exigerUtilisateur() {
  const utilisateur = await utilisateurCourant();
  if (!utilisateur) redirect("/connexion");
  return utilisateur;
}

export async function lireMesNotes() {
  const utilisateur = await exigerUtilisateur();
  // … requête filtrée par utilisateur.id, et non par un identifiant reçu du client …
  return { utilisateurId: utilisateur.id, notes: [] as number[] };
}
```

- `cache` évite de vérifier plusieurs fois la session pendant une même requête ;
- les fonctions de lecture appellent **elles-mêmes** `exigerUtilisateur()` : impossible de les utiliser sans contrôle ;
- l'identifiant vient de la **session vérifiée**, jamais d'un paramètre d'URL ou d'un champ de formulaire.

## L'autorisation : vérifier les droits

Être connecté ne suffit pas. Avant de modifier un article, vérifiez que l'utilisateur en est l'auteur ou qu'il a le rôle adéquat ; renvoyez 403 dans une API, ou levez une erreur dans une action. Une fonction pure de règles se teste facilement :

```ts
type Utilisateur = { id: string; role: "lecteur" | "auteur" | "admin" };
type Article = { auteurId: string };

function peutModifier(u: Utilisateur | null, a: Article): boolean {
  if (!u) return false;
  return u.role === "admin" || (u.role === "auteur" && u.id === a.auteurId);
}

const article: Article = { auteurId: "u1" };
console.log(peutModifier({ id: "u1", role: "auteur" }, article));
console.log(peutModifier({ id: "u2", role: "auteur" }, article));
console.log(peutModifier({ id: "u3", role: "admin" }, article));
console.log(peutModifier(null, article));
```

```text
true
false
true
false
```

Masquer le bouton « Modifier » dans l'interface est un confort ; **la règle doit être appliquée côté serveur**.

## À retenir

- Authentification = qui ; autorisation = quels droits. Utilisez une solution éprouvée.
- Session dans un cookie `httpOnly`, `secure`, `sameSite`, à durée limitée ; un jeton signé n'est pas chiffré.
- Le proxy (`proxy.ts` depuis Next.js 16, ex-`middleware.ts`) fait une vérification optimiste ; la vraie vérification se fait près des données.
- Chaque Server Action et chaque route handler vérifie lui-même l'utilisateur et ses droits.
- L'identité vient de la session vérifiée, jamais d'une valeur envoyée par le client.

## Exercices

### Exercice 1 — Trouver la faille

Une page `/admin` vérifie que l'utilisateur est administrateur avant de s'afficher. Elle contient un formulaire relié à l'action `supprimerUtilisateur(id)`, qui supprime sans autre contrôle. Où est la faille ?

```solution-text
La Server Action est un point d'entrée public accessible par une requête POST directe : la
vérification faite par la page ne la protège pas. N'importe qui connaissant l'action peut l'appeler.
Correction : dans supprimerUtilisateur, vérifier la session et le rôle administrateur avant toute
suppression (par exemple await exigerAdmin()).
```

### Exercice 2 — Règle de lecture

Écrivez `peutLire(u, cours)` : un cours gratuit est lisible par tous, un cours premium seulement par un utilisateur connecté dont `premium` vaut `true`. Testez trois cas.

```solution-ts
type Utilisateur = { id: string; premium: boolean };
type Cours = { premium: boolean };

function peutLire(u: Utilisateur | null, cours: Cours): boolean {
  if (!cours.premium) return true;
  return u !== null && u.premium;
}

console.log(peutLire(null, { premium: false }));
console.log(peutLire(null, { premium: true }));
console.log(peutLire({ id: "u1", premium: true }, { premium: true }));
```

```text
true
false
true
```

### Exercice 3 — Options du cookie

Quelles options donnez-vous au cookie de session et pourquoi ?

```solution-text
httpOnly: true      → le JavaScript de la page ne peut pas le lire (vol par script injecté).
secure: true        → envoyé uniquement en HTTPS (en production).
sameSite: "lax"     → limite l'envoi lors de requêtes provenant d'autres sites.
path: "/"           → valable pour tout le site.
maxAge / expires    → durée de vie limitée ; la session expire même si l'utilisateur oublie de se déconnecter.
```
"""

M5_L2 = r"""
## De `next dev` à la production

En développement, `next dev` compile chaque page à la demande et recalcule tout à chaque requête. En production, on compile **une fois** :

```bash
npm run build   # next build
npm run start   # next start, sur le port 3000 par défaut
```

`next build` :

- vérifie les types TypeScript (la compilation échoue en cas d'erreur de type) ;
- compile et optimise le code (découpage du JavaScript par route, minification) ;
- **pré-rend** les pages statiques et celles listées par `generateStaticParams` ;
- affiche un récapitulatif des routes indiquant pour chacune si elle est statique ou dynamique.

Le résultat est placé dans le dossier `.next/`, qui ne se commite pas (il figure dans le `.gitignore` créé par `create-next-app`).

> Lancez `npm run build` **avant** chaque mise en ligne, en local ou dans votre intégration continue : beaucoup d'erreurs (types, import d'un module serveur côté client, page sans export par défaut) n'apparaissent qu'à cette étape. SMK Academy exige `npm run typecheck && npm run lint && npm test && npm run build` avant toute livraison.

## Les variables d'environnement

Next.js charge automatiquement les fichiers `.env` à la racine du projet :

| Fichier | Usage | Commité ? |
|---|---|---|
| `.env` | valeurs par défaut non secrètes | possible |
| `.env.local` | valeurs locales, secrets de développement | **jamais** |
| `.env.development`, `.env.production` | valeurs selon l'environnement | selon le contenu |

En production, les variables se définissent dans l'interface de l'hébergeur (ou de la plateforme d'intégration continue), pas dans un fichier.

Deux règles essentielles :

1. une variable **sans** préfixe n'est lisible que côté serveur (`process.env.DATABASE_URL`) ;
2. une variable **`NEXT_PUBLIC_`** est **inscrite dans le JavaScript au moment de `next build`**. Changer sa valeur chez l'hébergeur ne suffit donc pas : il faut **recompiler** et redéployer.

Vérifiez au démarrage que les variables indispensables sont présentes, plutôt que de découvrir l'erreur au premier visiteur :

```ts
function lireConfiguration(env: Record<string, string | undefined>) {
  const obligatoires = ["DATABASE_URL", "SESSION_SECRET", "NEXT_PUBLIC_SITE_URL"];
  const manquantes = obligatoires.filter((nom) => !env[nom]);
  if (manquantes.length) {
    throw new Error(`Variables d'environnement manquantes : ${manquantes.join(", ")}`);
  }
  const siteUrl = new URL(env.NEXT_PUBLIC_SITE_URL!); // lève une erreur si l'URL est mal formée
  return { siteUrl: siteUrl.origin };
}

try {
  lireConfiguration({ DATABASE_URL: "postgres://exemple", NEXT_PUBLIC_SITE_URL: "https://blog.exemple.fr" });
} catch (e) {
  console.log((e as Error).message);
}
console.log(lireConfiguration({ DATABASE_URL: "x", SESSION_SECRET: "y", NEXT_PUBLIC_SITE_URL: "https://blog.exemple.fr/" }));
```

```text
Variables d'environnement manquantes : SESSION_SECRET
{ siteUrl: 'https://blog.exemple.fr' }
```

SMK Academy centralise ainsi la lecture de ses variables publiques dans `src/lib/env.ts`.

## Les options d'hébergement

Next.js peut être déployé de plusieurs façons ; toutes ne prennent pas en charge toutes les fonctionnalités :

| Option | Principe | Fonctionnalités |
|---|---|---|
| **Serveur Node.js** | `next build` puis `next start` sur une machine ou un service qui exécute Node.js | toutes |
| **Conteneur Docker** | l'application et Node.js dans une image ; l'option `output: "standalone"` produit un dossier minimal | toutes |
| **Export statique** | `output: "export"` génère des fichiers HTML/CSS/JS servis par n'importe quel serveur web | limitées : pas de Server Actions, pas de rendu à la requête, pas de proxy |
| **Plateformes avec intégration Next.js** | la plateforme détecte Next.js et adapte la compilation à son infrastructure | variables selon la plateforme |

Pour les plateformes, consultez leur documentation : la prise en charge des fonctionnalités récentes (cache, proxy, streaming) varie et évolue. SMK Academy est hébergée sur **Netlify**, qui détecte Next.js et applique son intégration ; son fichier `netlify.toml` indique la commande de compilation et la version de Node.js.

```toml
# netlify.toml (exemple simplifié)
[build]
  command = "npm run build"
  publish = ".next"

[build.environment]
  NODE_VERSION = "22"
```

Le bloc ci-dessus est au format **TOML**, un format de configuration simple (`clé = valeur`, sections entre crochets).

## Des en-têtes de sécurité

La fonction `headers()` de `next.config.ts` ajoute des en-têtes HTTP à toutes les réponses. SMK Academy s'en sert pour quelques protections de base :

```tsx
// next.config.ts
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "X-Frame-Options", value: "DENY" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
        ],
      },
    ];
  },
};

export default nextConfig;
```

- `X-Content-Type-Options: nosniff` empêche le navigateur de deviner le type d'un fichier ;
- `X-Frame-Options: DENY` interdit d'afficher le site dans un cadre d'un autre site (protection contre le *clickjacking*) ;
- `Referrer-Policy` limite les informations transmises aux sites liés.

## Référencement : sitemap et robots

Des fichiers spéciaux de `app/` génèrent les fichiers attendus par les moteurs de recherche : `app/sitemap.ts` produit `/sitemap.xml`, `app/robots.ts` produit `/robots.txt` (SMK Academy utilise les deux).

```tsx
// app/robots.ts
import type { MetadataRoute } from "next";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: { userAgent: "*", allow: "/", disallow: ["/compte", "/admin"] },
    sitemap: "https://blog.exemple.fr/sitemap.xml",
  };
}
```

> `robots.txt` est une **indication** pour les robots, pas une protection : les pages privées doivent rester protégées par l'authentification.

## Liste de contrôle avant la mise en ligne

1. `npm run build` réussit sans avertissement inattendu ; le récapitulatif des routes est cohérent.
2. Aucune clé secrète dans le code ni dans une variable `NEXT_PUBLIC_` ; `.env.local` n'est pas commité.
3. Variables définies chez l'hébergeur, pour la compilation **et** l'exécution si nécessaire.
4. Pages d'erreur (`error.tsx`, `not-found.tsx`) testées.
5. Server Actions et route handlers : validation et authentification vérifiées.
6. Métadonnées, `robots.txt` et `sitemap.xml` en place ; en-têtes de sécurité configurés.
7. Test du parcours principal sur l'URL de production, après le déploiement.

## À retenir

- `next build` vérifie les types, compile, pré-rend et affiche le bilan des routes ; `next start` sert le résultat.
- `.env.local` pour les secrets locaux (jamais commité) ; les variables `NEXT_PUBLIC_` sont figées à la compilation.
- Serveur Node.js et Docker prennent en charge toutes les fonctionnalités ; l'export statique non.
- Les plateformes proposent leurs intégrations, dont la couverture varie : lisez leur documentation.
- En-têtes de sécurité via `headers()` ; `robots.ts` et `sitemap.ts` pour le référencement.

## Exercices

### Exercice 1 — La variable qui ne change pas

Vous modifiez `NEXT_PUBLIC_SITE_URL` dans l'interface de l'hébergeur, mais le site affiche toujours l'ancienne valeur. Pourquoi, et que faire ?

```solution-text
Les variables NEXT_PUBLIC_ sont inscrites dans le JavaScript au moment de next build. Le code déjà
compilé contient l'ancienne valeur. Il faut relancer une compilation et un déploiement.
```

### Exercice 2 — Choisir l'hébergement

Votre blog utilise des Server Actions pour les commentaires. Un collègue propose `output: "export"` pour l'héberger sur un simple serveur de fichiers. Qu'en pensez-vous ?

```solution-text
L'export statique ne produit que des fichiers HTML/CSS/JS : il n'y a plus de serveur Next.js pour
exécuter les Server Actions (ni le rendu à la requête, ni le proxy). Les commentaires ne
fonctionneraient plus. Il faut un serveur Node.js, un conteneur ou une plateforme avec intégration
Next.js ; ou bien confier les commentaires à un service externe appelé depuis le navigateur.
```

### Exercice 3 — Valider un port

Écrivez `lirePort(valeur)` qui renvoie 3000 si la variable est absente et lève une erreur si elle n'est pas un entier entre 1 et 65535.

```solution-ts
function lirePort(valeur: string | undefined): number {
  if (valeur === undefined || valeur === "") return 3000;
  const port = Number(valeur);
  if (!Number.isInteger(port) || port < 1 || port > 65535) throw new Error(`PORT invalide : ${valeur}`);
  return port;
}

console.log(lirePort(undefined));
console.log(lirePort("8080"));
try {
  lirePort("80a");
} catch (e) {
  console.log((e as Error).message);
}
```

```text
3000
8080
PORT invalide : 80a
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire un **petit blog avec recherche** qui mobilise toute la formation :

| Fonctionnalité | Notions |
|---|---|
| liste des articles et recherche par mot-clé | Server Component, `searchParams`, formulaire GET |
| page de chaque article | segment dynamique, `generateStaticParams`, `generateMetadata`, `notFound()` |
| états de chargement, d'erreur et d'absence | `loading.tsx`, `error.tsx`, `not-found.tsx` |
| lien actif dans la navigation | Client Component, `usePathname` |
| API JSON de recherche | route handler |

Pour rester concentré sur Next.js, les articles sont stockés dans un module TypeScript. Remplacer ce module par une base de données ne changerait que la couche d'accès aux données.

Arborescence finale :

```text
app/
├── layout.tsx
├── page.tsx                  ← liste + recherche (/?q=…)
├── loading.tsx
├── error.tsx
├── not-found.tsx
├── articles/[slug]/page.tsx  ← un article
├── api/articles/route.ts     ← API JSON (/api/articles?q=…)
└── components/lien-actif.tsx
lib/
└── articles.ts               ← données et recherche
```

Créez le projet avec `npx create-next-app@latest mon-blog` (TypeScript, App Router), puis remplacez le contenu du dossier `app/`.

## Étape 1 — Les données et la recherche

La recherche doit ignorer les **majuscules** et les **accents** (« developpement » doit trouver « Développement ») et exiger que **tous** les mots saisis soient présents. La normalisation Unicode `NFD` sépare les lettres de leurs accents, que l'expression `/\p{M}/gu` (tous les signes combinants de la catégorie Unicode « Mark », grâce au drapeau `u`) supprime ensuite. Cette logique, indépendante de React, se teste seule :

```ts
type Article = { slug: string; titre: string; resume: string; contenu: string; tags: string[]; date: string };

const ARTICLES: Article[] = [
  { slug: "routage-par-dossiers", titre: "Le routage par dossiers", resume: "Pages, layouts et segments.",
    contenu: "Chaque dossier de app devient un segment d'URL.", tags: ["bases"], date: "2026-09-02" },
  { slug: "server-components", titre: "Server Components : l'essentiel", resume: "Rendre sur le serveur.",
    contenu: "Un composant async lit ses données sans useEffect.", tags: ["bases", "rendu"], date: "2026-09-16" },
  { slug: "cache-et-revalidation", titre: "Cache et revalidation", resume: "Servir vite des données à jour.",
    contenu: "Le développement d'une stratégie de cache commence par la mesure.", tags: ["données"], date: "2026-10-01" },
];

function normaliser(texte: string): string {
  return texte.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
}

function rechercher(articles: Article[], requete: string): Article[] {
  const mots = normaliser(requete).split(/\s+/).filter(Boolean);
  const tries = [...articles].sort((a, b) => b.date.localeCompare(a.date));
  if (mots.length === 0) return tries;
  return tries.filter((a) => {
    const texte = normaliser([a.titre, a.resume, a.contenu, a.tags.join(" ")].join(" "));
    return mots.every((mot) => texte.includes(mot));
  });
}

console.log(rechercher(ARTICLES, "").map((a) => a.slug));
console.log(rechercher(ARTICLES, "DONNEES").map((a) => a.slug));
console.log(rechercher(ARTICLES, "developpement cache").map((a) => a.slug));
console.log(rechercher(ARTICLES, "segment rendu").map((a) => a.slug));
```

```text
[
  'cache-et-revalidation',
  'server-components',
  'routage-par-dossiers'
]
[ 'cache-et-revalidation', 'server-components' ]
[ 'cache-et-revalidation' ]
[]
```

« DONNEES » trouve deux articles, du plus récent au plus ancien : « Cache et revalidation » (étiquette « données ») et « Server Components » (« données » dans le contenu). « segment rendu » ne trouve rien, car aucun article ne contient les deux mots.

Le module `lib/articles.ts` reprend ces fonctions et ajoute la lecture d'un article :

```tsx
// lib/articles.ts
import "server-only";

export type Article = { slug: string; titre: string; resume: string; contenu: string; tags: string[]; date: string };

const ARTICLES: Article[] = [
  // … les trois articles ci-dessus …
];

function normaliser(texte: string): string {
  return texte.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
}

export async function rechercherArticles(requete: string): Promise<Article[]> {
  const mots = normaliser(requete).split(/\s+/).filter(Boolean);
  const tries = [...ARTICLES].sort((a, b) => b.date.localeCompare(a.date));
  if (mots.length === 0) return tries;
  return tries.filter((a) => {
    const texte = normaliser([a.titre, a.resume, a.contenu, a.tags.join(" ")].join(" "));
    return mots.every((mot) => texte.includes(mot));
  });
}

export async function lireArticle(slug: string): Promise<Article | null> {
  return ARTICLES.find((a) => a.slug === slug) ?? null;
}
```

Les fonctions sont `async` alors qu'elles n'attendent rien : leur signature est déjà celle d'une vraie base de données, ce qui permettra de la brancher sans toucher aux pages.

## Étape 2 — Le layout et la navigation

```tsx
// app/components/lien-actif.tsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export function LienActif({ href, children }: { href: string; children: React.ReactNode }) {
  const chemin = usePathname();
  const actif = href === "/" ? chemin === "/" : chemin === href || chemin.startsWith(`${href}/`);
  return (
    <Link href={href} aria-current={actif ? "page" : undefined} style={{ fontWeight: actif ? 700 : 400 }}>
      {children}
    </Link>
  );
}
```

```tsx
// app/layout.tsx
import type { Metadata } from "next";
import { LienActif } from "./components/lien-actif";

export const metadata: Metadata = {
  title: { default: "Carnet Next.js", template: "%s · Carnet Next.js" },
  description: "Notes courtes sur Next.js et l'App Router.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr">
      <body style={{ maxWidth: 720, margin: "0 auto", padding: 24, fontFamily: "system-ui, sans-serif" }}>
        <header>
          <nav aria-label="Navigation principale" style={{ display: "flex", gap: 16 }}>
            <LienActif href="/">Articles</LienActif>
            <LienActif href="/api/articles">API</LienActif>
          </nav>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
```

Le layout reste un Server Component ; seul `LienActif` est envoyé au navigateur.

## Étape 3 — La liste et la recherche

La recherche passe par **l'URL** (`/?q=cache`) : le résultat peut être partagé, mis en favori, et fonctionne sans JavaScript. Le composant `Form` de `next/form` (disponible depuis Next.js 15) est un formulaire qui, pour une action de type chemin, **navigue côté client** vers l'URL avec les champs en paramètres ; un `<form method="get">` classique fonctionnerait aussi, avec un rechargement complet.

```tsx
// app/page.tsx
import Form from "next/form";
import Link from "next/link";
import { rechercherArticles } from "@/lib/articles";

type Props = { searchParams: Promise<{ q?: string | string[] }> };

export default async function Accueil({ searchParams }: Props) {
  const { q } = await searchParams;
  const requete = (typeof q === "string" ? q : "").trim().slice(0, 100);
  const articles = await rechercherArticles(requete);

  return (
    <>
      <h1>Articles</h1>
      <Form action="/" role="search">
        <label htmlFor="q">Rechercher un article</label>
        <input id="q" name="q" type="search" defaultValue={requete} placeholder="cache, rendu…" />
        <button type="submit">Rechercher</button>
      </Form>

      <p aria-live="polite">
        {requete
          ? `${articles.length} résultat${articles.length > 1 ? "s" : ""} pour « ${requete} »`
          : `${articles.length} articles`}
      </p>

      {articles.length === 0 ? (
        <p>
          Aucun article ne correspond. <Link href="/">Voir tous les articles</Link>
        </p>
      ) : (
        <ul>
          {articles.map((a) => (
            <li key={a.slug}>
              <Link href={`/articles/${a.slug}`}>{a.titre}</Link>
              <p>{a.resume}</p>
            </li>
          ))}
        </ul>
      )}
    </>
  );
}
```

Points à remarquer :

- `searchParams` est une **promesse** (Next.js 15 et plus) ; `q` peut être un tableau, d'où le test `typeof q === "string"` ;
- la requête est **bornée** à 100 caractères : une donnée client n'est jamais utilisée telle quelle ;
- React **échappe** automatiquement `{requete}` : un texte comme `<script>` saisi dans la recherche s'affiche comme du texte, sans être exécuté ;
- la page lit `searchParams` : elle est **dynamique**, ce qui est attendu pour une recherche.

## Étape 4 — La page d'un article

```tsx
// app/articles/[slug]/page.tsx
import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { lireArticle, rechercherArticles } from "@/lib/articles";

type Props = { params: Promise<{ slug: string }> };

export async function generateStaticParams() {
  const articles = await rechercherArticles("");
  return articles.map((a) => ({ slug: a.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const article = await lireArticle((await params).slug);
  return article ? { title: article.titre, description: article.resume } : { title: "Article introuvable" };
}

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
  const article = await lireArticle(slug);
  if (!article) notFound();

  return (
    <article>
      <p>
        <Link href="/">← Tous les articles</Link>
      </p>
      <h1>{article.titre}</h1>
      <p>
        Publié le {new Date(article.date).toLocaleDateString("fr-FR", { dateStyle: "long", timeZone: "UTC" })}
      </p>
      <p>{article.contenu}</p>
      <ul aria-label="Étiquettes">
        {article.tags.map((t) => (
          <li key={t}>
            <Link href={`/?q=${encodeURIComponent(t)}`}>#{t}</Link>
          </li>
        ))}
      </ul>
    </article>
  );
}
```

Les trois articles sont **pré-rendus** pendant `next build` grâce à `generateStaticParams`. La date est formatée avec un fuseau fixe (`timeZone: "UTC"`) pour obtenir le même texte quel que soit le serveur. Chaque étiquette renvoie vers la recherche : `encodeURIComponent` protège les caractères spéciaux de l'URL.

## Étape 5 — Les états spéciaux

```tsx
// app/loading.tsx
export default function Chargement() {
  return <p aria-busy="true">Chargement…</p>;
}
```

```tsx
// app/error.tsx
"use client";

export default function Erreur({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <div role="alert">
      <h1>Un problème est survenu</h1>
      <button type="button" onClick={() => reset()}>
        Réessayer
      </button>
    </div>
  );
}
```

```tsx
// app/not-found.tsx
import Link from "next/link";

export default function Introuvable() {
  return (
    <div>
      <h1>Page introuvable</h1>
      <Link href="/">Revenir aux articles</Link>
    </div>
  );
}
```

Rappel : selon votre version de Next.js 16, `error.tsx` peut aussi recevoir `retry` (module 1).

## Étape 6 — L'API JSON

```tsx
// app/api/articles/route.ts
import type { NextRequest } from "next/server";
import { rechercherArticles } from "@/lib/articles";

export async function GET(request: NextRequest) {
  const q = (request.nextUrl.searchParams.get("q") ?? "").trim().slice(0, 100);
  const articles = await rechercherArticles(q);
  return Response.json({
    requete: q,
    total: articles.length,
    articles: articles.map(({ slug, titre, resume, date }) => ({ slug, titre, resume, date, url: `/articles/${slug}` })),
  });
}
```

L'API renvoie un **résumé** de chaque article, pas son contenu complet : on n'expose que le nécessaire. Testez-la dans le navigateur (`http://localhost:3000/api/articles?q=cache`) ou en ligne de commande :

```bash
curl "http://localhost:3000/api/articles?q=cache"
```

## Étape 7 — Vérifier et livrer

```bash
npm run build
npm run start
```

Contrôlez :

1. le récapitulatif de `next build` : la page d'accueil et l'API sont dynamiques, les trois pages d'articles pré-rendues ;
2. `/?q=DONNEES` trouve deux articles, `/?q=xyz` affiche le message « Aucun article » ;
3. `/articles/inexistant` affiche votre page introuvable (code 404) ;
4. le titre de l'onglet d'un article se termine par « · Carnet Next.js » ;
5. la recherche fonctionne JavaScript désactivé (le formulaire est un vrai formulaire GET).

## À retenir

- La recherche passe par l'URL : partageable, compatible sans JavaScript, lue via `searchParams`.
- La logique métier (recherche, normalisation) vit dans `lib/`, testable sans React.
- La page d'article combine `generateStaticParams`, `generateMetadata` et `notFound()`.
- Le layout reste serveur ; seul le composant de navigation est client.
- L'API expose un résumé des données et borne la taille des paramètres reçus.

## Pour aller plus loin

### Exercice 1 — Pagination

Ajoutez un paramètre `?page=` à l'accueil (5 articles par page). Écrivez la fonction de découpage et testez-la.

```solution-ts
function paginer<T>(elements: T[], page: number, parPage: number): { elements: T[]; page: number; pages: number } {
  const pages = Math.max(1, Math.ceil(elements.length / parPage));
  const p = Math.min(Math.max(1, page), pages);
  return { elements: elements.slice((p - 1) * parPage, p * parPage), page: p, pages };
}

const nombres = Array.from({ length: 12 }, (_, i) => i + 1);
console.log(paginer(nombres, 1, 5));
console.log(paginer(nombres, 3, 5));
console.log(paginer(nombres, 9, 5).page);
```

```text
{ elements: [ 1, 2, 3, 4, 5 ], page: 1, pages: 3 }
{ elements: [ 11, 12 ], page: 3, pages: 3 }
3
```

### Exercice 2 — Recherche instantanée

Proposez une recherche qui se met à jour pendant la saisie, sans casser le fonctionnement par l'URL.

```solution-tsx
// app/components/recherche-instantanee.tsx
"use client";

import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { useEffect, useState } from "react";

export function RechercheInstantanee() {
  const router = useRouter();
  const chemin = usePathname();
  const params = useSearchParams();
  const [valeur, setValeur] = useState(params.get("q") ?? "");

  useEffect(() => {
    // Attendre 300 ms sans frappe avant de mettre l'URL à jour (« debounce »).
    const minuteur = setTimeout(() => {
      const suivants = new URLSearchParams(params);
      if (valeur.trim()) suivants.set("q", valeur.trim());
      else suivants.delete("q");
      router.replace(`${chemin}?${suivants.toString()}`);
    }, 300);
    return () => clearTimeout(minuteur);
  }, [valeur, chemin, params, router]);

  return (
    <input type="search" aria-label="Rechercher un article" value={valeur} onChange={(e) => setValeur(e.target.value)} />
  );
}
// La page serveur continue de lire searchParams : l'URL reste la source de vérité.
// Un composant qui utilise useSearchParams doit être placé dans une frontière <Suspense>
// pour ne pas rendre dynamique tout le reste de la page lors du pré-rendu.
```
"""

QUIZ_M3 = [
    ("single", "Comment un Server Component récupère-t-il des données d'une base de données ?", None,
     ["Il appelle directement la fonction d'accès aux données avec await", "Il appelle un route handler de l'application avec fetch", "Il utilise useEffect", "Il ne peut pas : il faut un Client Component"], [0],
     "Un Server Component s'exécute sur le serveur : il peut attendre directement la fonction qui lit la base. Passer par son propre route handler ajoute un aller-retour inutile."),
    ("single", "Deux requêtes indépendantes de 300 ms chacune sont attendues l'une après l'autre. Que propose-t-on ?", None,
     ["Les placer dans un useEffect", "Les lancer ensemble avec Promise.all", "Augmenter le délai d'expiration", "Les mettre dans un layout"], [1],
     "Promise.all lance les deux requêtes en même temps : la durée totale devient celle de la plus lente (environ 300 ms au lieu de 600)."),
    ("single", "À quoi sert cache() de React dans une fonction de lecture ?", None,
     ["À partager le résultat entre tous les visiteurs pendant une heure", "À rendre la page statique", "À stocker le résultat dans le navigateur", "À dédupliquer les appels identiques pendant une même requête"], [3],
     "cache() mémorise le résultat le temps du rendu d'une requête : deux composants qui demandent la même donnée ne déclenchent qu'une lecture. Ce n'est pas un cache partagé."),
    ("multiple", "Quelles API rendent une route dynamique (rendue à chaque requête) ?", None,
     ["cookies()", "headers()", "La prop searchParams", "export const metadata"], [0, 1, 2],
     "cookies(), headers() et searchParams dépendent de la requête. Un objet metadata statique n'a pas cet effet."),
    ("single", "Sans Cache Components, dans Next.js 15 et 16, un fetch sans option est-il mis en cache ?", None,
     ["Oui, toujours", "Non, il faut le demander (force-cache ou next.revalidate)", "Oui, pendant 60 secondes", "Seulement en développement"], [1],
     "Depuis Next.js 15, fetch n'est plus mis en cache par défaut. Les versions 13 et 14 faisaient l'inverse, d'où la prudence avec les anciens tutoriels."),
    ("single", "Avec next: { revalidate: 60 }, que reçoit le premier visiteur après les 60 secondes ?", None,
     ["La version périmée, pendant qu'une régénération est lancée en arrière-plan", "Une erreur", "Une page blanche le temps de la régénération", "Toujours la version de la compilation"], [0],
     "C'est le principe stale-while-revalidate : l'ancienne version est servie et la régénération se fait en arrière-plan ; les visiteurs suivants reçoivent la nouvelle."),
    ("multiple", "Quelles fonctions invalident le cache après une modification ?", None,
     ["revalidatePath(\"/blog\")", "revalidateTag(\"articles\", \"max\")", "notFound()", "updateTag(\"articles\") dans une Server Action"], [0, 1, 3],
     "revalidatePath, revalidateTag (deux arguments dans Next.js 16) et updateTag (Server Actions uniquement) invalident le cache. notFound() affiche une page 404."),
    ("single", "Pourquoi tester le cache avec next build puis next start plutôt qu'avec next dev ?", None,
     ["next dev est plus lent", "En développement, les pages sont recalculées à chaque requête", "next dev désactive fetch", "Le cache n'existe qu'avec Docker"], [1],
     "next dev recalcule toujours les pages pour refléter immédiatement vos modifications : le comportement du cache ne s'observe qu'en production."),
    ("single", "Que permet une frontière <Suspense> autour d'un composant async lent ?", None,
     ["De mettre le composant en cache", "D'éviter les erreurs", "D'exécuter le composant dans le navigateur", "D'afficher le reste de la page sans attendre ce composant"], [3],
     "Le serveur envoie d'abord le reste de la page et le fallback, puis le HTML du composant dès qu'il est prêt (streaming)."),
    ("true_false", "generateStaticParams s'exécute pendant next build et renvoie un objet de paramètres par page à pré-rendre.", None,
     ["Vrai", "Faux"], [0],
     "C'est son rôle : par exemple [{ slug: \"routage\" }, { slug: \"cache\" }] pour pré-rendre deux articles."),
]

QUIZ_M4 = [
    ("single", "Quelle directive déclare des Server Actions dans un fichier ?", None,
     ["\"use client\"", "\"use server\"", "\"use action\"", "Aucune : toute fonction async est une action"], [1],
     "\"use server\" en tête de fichier transforme les fonctions exportées en Server Actions appelables depuis l'interface. Les Server Components, eux, n'ont besoin d'aucune directive."),
    ("single", "Quel objet reçoit une Server Action branchée sur <form action={…}> ?", None,
     ["Un objet Request", "Un événement onSubmit", "Un FormData", "Une chaîne JSON"], [2],
     "L'action reçoit un FormData standard ; chaque champ se lit avec formData.get(\"nom\")."),
    ("multiple", "Que doit faire une Server Action qui modifie des données ?", None,
     ["Vérifier l'utilisateur et ses droits", "Valider les champs reçus", "Faire confiance aux attributs required du formulaire", "Revalider les pages concernées"], [0, 1, 3],
     "Une Server Action est un point d'entrée public : elle vérifie l'utilisateur et valide les données. Les attributs HTML ne protègent rien, car une requête peut être forgée."),
    ("single", "Pourquoi appeler redirect() en dehors d'un bloc try/catch ?", None,
     ["redirect() est trop lent", "redirect() lève une exception spéciale que le catch intercepterait", "redirect() ne fonctionne que dans un layout", "C'est une convention de style sans effet"], [1],
     "redirect() fonctionne en levant une exception interceptée par Next.js ; un catch qui l'avale empêche la redirection."),
    ("single", "Que renvoie useActionState(action, etatInitial) ?", None,
     ["[état, action à brancher sur le formulaire, indicateur d'envoi]", "Une promesse", "Le FormData envoyé", "Un objet Response"], [0],
     "Le hook renvoie l'état courant (par exemple un message d'erreur), l'action à passer au formulaire et un booléen pending."),
    ("single", "Depuis Next.js 15, comment lit-on le paramètre slug dans une page ?", None,
     ["const { slug } = await params", "params.slug", "useParams() dans un Server Component", "router.query.slug"], [0],
     "params est une promesse depuis Next.js 15. useParams est réservé aux Client Components et router.query appartient au Pages Router."),
    ("single", "Quelles URL correspondent au dossier app/docs/[[...chemin]]/ ?", None,
     ["Seulement /docs/a", "/docs et /docs/a/b/c", "Seulement /docs/a/b/c", "Aucune sans generateStaticParams"], [1],
     "Les doubles crochets rendent l'attrape-tout facultatif : il accepte /docs (sans paramètre) et tout chemin plus profond."),
    ("single", "Que vaut params pour l'URL /boutique/livres/42 et le dossier app/boutique/[categorie]/[id]/ ?", None,
     ["{ categorie: \"livres\", id: 42 }", "{ id: \"livres/42\" }", "[\"livres\", \"42\"]", "{ categorie: \"livres\", id: \"42\" }"], [3],
     "Les paramètres d'URL sont toujours des chaînes : id vaut \"42\", à convertir et valider si l'on attend un nombre."),
    ("multiple", "Quelles affirmations sur les route handlers sont exactes ?", None,
     ["Ils se déclarent dans un fichier route.ts", "On exporte une fonction par méthode HTTP (GET, POST…)", "Un dossier peut contenir à la fois page.tsx et route.ts", "Ils conviennent pour recevoir un webhook"], [0, 1, 3],
     "page.tsx et route.ts ne peuvent pas cohabiter dans un même dossier, car ils répondraient à la même URL. Les autres affirmations sont exactes."),
    ("single", "Une API reçoit un JSON bien formé mais un email invalide. Quel code de statut est le plus adapté ?", None,
     ["200", "301", "422", "500"], [2],
     "422 (Unprocessable Content) signale des données lisibles mais invalides ; 400 conviendrait pour un JSON illisible, 500 pour une erreur du serveur."),
]

QUIZ_M5 = [
    ("single", "Quelle est la différence entre authentification et autorisation ?", None,
     ["Aucune", "Authentification : qui êtes-vous ; autorisation : avez-vous le droit", "Authentification : côté client ; autorisation : côté serveur", "L'autorisation remplace l'authentification"], [1],
     "L'authentification établit l'identité ; l'autorisation vérifie les droits de cette identité sur une ressource ou une action."),
    ("multiple", "Quelles options conviennent à un cookie de session ?", None,
     ["httpOnly", "secure", "sameSite: \"lax\"", "Une durée de vie illimitée"], [0, 1, 2],
     "httpOnly protège contre la lecture par script, secure impose HTTPS, sameSite limite l'envoi depuis d'autres sites. Une session doit expirer."),
    ("single", "Quel rôle donner au proxy (proxy.ts, ex-middleware.ts) dans l'authentification ?", None,
     ["Il est la seule vérification nécessaire", "Il chiffre les mots de passe", "Une vérification optimiste pour rediriger vite ; la vraie vérification se fait près des données", "Aucun : il ne voit pas les cookies"], [2],
     "Le proxy convient pour rediriger rapidement, mais une erreur de matcher suffit à laisser une route sans protection : la vérification doit aussi se faire dans la couche d'accès aux données, les actions et les route handlers."),
    ("single", "Une page /admin vérifie le rôle administrateur. Son formulaire appelle une Server Action sans contrôle. Est-ce sûr ?", None,
     ["Oui, la page protège l'action", "Non, l'action est accessible par une requête POST directe et doit vérifier elle-même", "Oui, si le bouton est masqué", "Oui, si l'action n'est pas exportée par défaut"], [1],
     "Une vérification dans la page ne protège pas l'action : chaque Server Action doit vérifier l'utilisateur et ses droits."),
    ("true_false", "Un jeton de session signé (comme un JWT) empêche toute personne de lire son contenu.", None,
     ["Vrai", "Faux"], [1],
     "La signature empêche la modification, pas la lecture : un jeton signé n'est pas chiffré. On n'y place aucune donnée confidentielle."),
    ("single", "Vous modifiez NEXT_PUBLIC_SITE_URL chez l'hébergeur, sans recompiler. Que se passe-t-il ?", None,
     ["L'ancienne valeur reste dans le JavaScript compilé", "La nouvelle valeur est utilisée immédiatement", "Le site s'arrête", "La variable devient secrète"], [0],
     "Les variables NEXT_PUBLIC_ sont inscrites dans le code au moment de next build : il faut recompiler et redéployer."),
    ("single", "Quelle option d'hébergement ne permet pas d'utiliser les Server Actions ?", None,
     ["Serveur Node.js avec next start", "Conteneur Docker", "Export statique (output: \"export\")", "Plateforme avec intégration Next.js"], [2],
     "L'export statique ne produit que des fichiers : aucun serveur Next.js n'est là pour exécuter les actions ou rendre à la requête."),
    ("multiple", "Que fait next build ?", None,
     ["Vérifier les types TypeScript", "Pré-rendre les pages statiques", "Afficher le récapitulatif statique/dynamique des routes", "Déployer automatiquement chez l'hébergeur"], [0, 1, 2],
     "next build vérifie, compile, pré-rend et résume les routes. Le déploiement est une étape distincte, propre à l'hébergeur."),
    ("single", "Dans le mini-projet, pourquoi la recherche passe-t-elle par l'URL (?q=…) ?", None,
     ["Pour que les résultats soient partageables et que la recherche fonctionne sans JavaScript", "Parce que les Server Components ne peuvent pas lire de formulaire", "Pour mettre la page en cache", "Parce que c'est obligatoire dans Next.js"], [0],
     "L'URL rend le résultat partageable et la page serveur la lit via searchParams ; un formulaire GET fonctionne même sans JavaScript."),
    ("single", "Que se passe-t-il si un visiteur saisit <script>alert(1)</script> dans la recherche du mini-projet ?", None,
     ["Le script s'exécute", "React l'affiche comme du texte, échappé", "Next.js renvoie une erreur 500", "La recherche est désactivée"], [1],
     "React échappe les valeurs insérées avec {…} : le texte s'affiche tel quel, sans être interprété comme du HTML."),
]
