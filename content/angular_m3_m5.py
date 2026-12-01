"""Modules 3 à 5 de la formation « Angular » (importé par content/angular.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Services, injection et routage
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi des services ?

Jusqu'ici, chaque composant possédait ses propres données. Mais que faire quand **plusieurs** composants ont besoin des mêmes tâches : la liste, le compteur de l'en-tête, la page de statistiques ? Recopier les données dans chacun serait une source d'incohérences.

Un **service** est une classe qui regroupe une logique ou un état **partagé** : accès à une API, panier d'achat, utilisateur connecté, journalisation. Les composants se concentrent sur l'affichage et délèguent le reste aux services.

| Composant | Service |
|---|---|
| affiche des données et réagit aux actions | fournit et modifie les données |
| possède un template | n'a pas de template |
| une instance par balise | en général une seule instance pour toute l'application |

## Créer un service

```bash
ng generate service taches
```

```angular-ts
import { Injectable } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class TacheService {
  private compteur = 0;

  prochainId(): number {
    this.compteur++;
    return this.compteur;
  }
}
```

- `@Injectable` indique que la classe peut être fournie par le système d'**injection de dépendances** ;
- `providedIn: 'root'` la rend disponible dans toute l'application, sous la forme d'une **instance unique** (un *singleton*), créée seulement la première fois qu'elle est demandée.

## L'injection de dépendances

Un composant ne crée jamais lui-même son service avec `new`. Il le **demande** à Angular, qui le lui fournit : c'est l'**injection de dépendances** (*dependency injection*, DI). La façon moderne de le demander est la fonction `inject()` :

```angular-ts
import { Component, inject } from '@angular/core';
import { TacheService } from './tache.service';

@Component({ selector: 'app-identifiant', template: `<p>{{ id }}</p>` })
export class Identifiant {
  private readonly taches = inject(TacheService);
  id = this.taches.prochainId();
}
```

Pourquoi ne pas écrire `new TacheService()` ? Parce que chaque composant aurait alors **sa propre** instance : les données ne seraient plus partagées. Avec l'injection, tous reçoivent la même. De plus, dans les tests, on peut fournir une fausse version du service sans toucher au composant.

Vous rencontrerez aussi l'injection **par le constructeur**, équivalente :

```angular-ts
export class Identifiant {
  constructor(private readonly taches: TacheService) {}
}
```

> `inject()` doit être appelé dans un **contexte d'injection** : l'initialisation d'une propriété, le constructeur, ou une fonction exécutée par Angular (une garde de route, par exemple). Appelé ailleurs, dans une méthode déclenchée par un clic notamment, il provoque une erreur.

## Un état partagé avec des signaux

Combinons service et signaux pour obtenir une source unique de vérité pour les tâches :

```angular-ts
import { Injectable, computed, signal } from '@angular/core';

export interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
}

@Injectable({ providedIn: 'root' })
export class TacheService {
  private readonly _taches = signal<Tache[]>([]);
  private dernierId = 0;

  readonly taches = this._taches.asReadonly();
  readonly restantes = computed(() => this._taches().filter((t) => !t.terminee).length);

  ajouter(titre: string): void {
    const tache: Tache = { id: ++this.dernierId, titre: titre.trim(), terminee: false };
    this._taches.update((liste) => [...liste, tache]);
  }

  basculer(id: number): void {
    this._taches.update((liste) =>
      liste.map((t) => (t.id === id ? { ...t, terminee: !t.terminee } : t)),
    );
  }

  supprimer(id: number): void {
    this._taches.update((liste) => liste.filter((t) => t.id !== id));
  }
}
```

Le signal modifiable `_taches` est **privé** ; les composants ne voient que `taches` (lecture seule) et les méthodes du service. Toute modification passe donc par `ajouter`, `basculer` ou `supprimer` : le comportement est centralisé et facile à vérifier.

Deux composants qui injectent ce service restent synchronisés sans rien faire de plus :

```angular-ts
@Component({
  selector: 'app-entete',
  template: `<header>Mes tâches ({{ service.restantes() }} restantes)</header>`,
})
export class Entete {
  protected readonly service = inject(TacheService);
}
```

Le mot-clé `protected` rend la propriété utilisable dans le template tout en la cachant aux autres classes.

## Tester la logique sans Angular

La logique d'un service peut souvent s'écrire en TypeScript pur, ce qui la rend simple à tester. Voici la même mécanique, sans signaux :

```ts
interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
}

class Magasin {
  private taches: Tache[] = [];
  private dernierId = 0;

  ajouter(titre: string): void {
    this.taches = [...this.taches, { id: ++this.dernierId, titre: titre.trim(), terminee: false }];
  }

  basculer(id: number): void {
    this.taches = this.taches.map((t) => (t.id === id ? { ...t, terminee: !t.terminee } : t));
  }

  get restantes(): number {
    return this.taches.filter((t) => !t.terminee).length;
  }
}

const magasin = new Magasin();
magasin.ajouter("  Préparer la démo ");
magasin.ajouter("Envoyer le compte rendu");
magasin.basculer(1);
console.log(`Restantes : ${magasin.restantes}`);
```

```text
Restantes : 1
```

## La portée des fournisseurs

`providedIn: 'root'` convient à la grande majorité des services. Il existe d'autres façons de **fournir** un service :

| Où | Effet |
|---|---|
| `@Injectable({ providedIn: 'root' })` | une instance pour toute l'application |
| `providers: [...]` dans `app.config.ts` | une instance pour toute l'application, déclarée explicitement |
| `providers: [MonService]` dans un `@Component` | une **nouvelle** instance pour ce composant et ses enfants |

La dernière option est utile pour un état propre à un écran, par exemple un assistant en plusieurs étapes : chaque assistant ouvert a son propre état, détruit avec le composant.

## Injecter une valeur de configuration

On peut aussi injecter une simple valeur, grâce à un **jeton** (`InjectionToken`) :

```angular-ts
import { InjectionToken } from '@angular/core';

export const API_URL = new InjectionToken<string>('API_URL');

// app.config.ts
providers: [{ provide: API_URL, useValue: '/api' }]

// dans un service
private readonly apiUrl = inject(API_URL);
```

Ainsi, l'adresse de l'API n'est écrite qu'à un seul endroit, et on peut la remplacer facilement dans les tests.

## À retenir

- Un service regroupe une logique ou un état partagé ; il n'a pas de template.
- `@Injectable({ providedIn: 'root' })` : une instance unique pour toute l'application.
- On obtient un service avec `inject(MonService)`, jamais avec `new`.
- Un signal privé + `asReadonly()` + des méthodes : l'état est modifié en un seul endroit.
- `providers` d'un composant : une instance par composant ; `InjectionToken` pour injecter une valeur.

## Exercices

### Exercice 1 — Un service de notifications

Écrivez un service `NotificationService` disponible dans toute l'application, avec un signal privé `_messages` (tableau de chaînes), une version en lecture seule `messages`, une méthode `afficher(message)` et une méthode `effacer()`.

```solution-angular-ts
import { Injectable, signal } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class NotificationService {
  private readonly _messages = signal<string[]>([]);
  readonly messages = this._messages.asReadonly();

  afficher(message: string): void {
    this._messages.update((liste) => [...liste, message]);
  }

  effacer(): void {
    this._messages.set([]);
  }
}
```

### Exercice 2 — Pourquoi pas new ?

Un développeur écrit `service = new TacheService();` dans deux composants. Quels problèmes cela pose-t-il ?

```solution-text
1. Chaque composant possède sa propre instance : les tâches ajoutées dans l'un n'apparaissent pas dans l'autre.
2. Si TacheService dépend lui-même d'autres services (HttpClient…), new ne les fournit pas.
3. Dans les tests, on ne peut plus remplacer le service par une version simulée.
Il faut écrire : service = inject(TacheService);
```

### Exercice 3 — Un panier en TypeScript

Écrivez une classe `Panier` avec `ajouter(nom, prix)` et un accesseur `total`. Ajoutez un livre à 12,50 € et un stylo à 2 €, puis affichez le total avec deux décimales.

```solution-ts
class Panier {
  private lignes: { nom: string; prix: number }[] = [];

  ajouter(nom: string, prix: number): void {
    this.lignes = [...this.lignes, { nom, prix }];
  }

  get total(): number {
    return this.lignes.reduce((somme, l) => somme + l.prix, 0);
  }
}

const panier = new Panier();
panier.ajouter("Livre", 12.5);
panier.ajouter("Stylo", 2);
console.log(`Total : ${panier.total.toFixed(2)} €`);
```

```text
Total : 14.50 €
```
"""

M3_L2 = r"""
## Une application, plusieurs écrans

Une application monopage n'a qu'une page HTML, mais elle présente plusieurs **écrans** : la liste des tâches, le détail d'une tâche, le formulaire de création… Le **routeur** associe chaque adresse (URL) à un composant, et change de composant sans recharger la page. L'URL reste significative : on peut la partager, la mettre en favori, utiliser les boutons Précédent et Suivant du navigateur.

## Déclarer les routes

Les routes sont un tableau d'objets, habituellement dans `app.routes.ts` :

```angular-ts
import { Routes } from '@angular/router';
import { Accueil } from './accueil/accueil';
import { ListeTaches } from './liste-taches/liste-taches';
import { DetailTache } from './detail-tache/detail-tache';
import { PageIntrouvable } from './page-introuvable/page-introuvable';

export const routes: Routes = [
  { path: '', component: Accueil, title: 'Accueil' },
  { path: 'taches', component: ListeTaches, title: 'Mes tâches' },
  { path: 'taches/:id', component: DetailTache, title: 'Détail de la tâche' },
  { path: '**', component: PageIntrouvable, title: 'Page introuvable' },
];
```

| Élément | Rôle |
|---|---|
| `path` | le chemin, **sans** barre oblique initiale |
| `component` | le composant à afficher |
| `:id` | un **paramètre** : `taches/12`, `taches/45`… |
| `'**'` | le joker : toute adresse qui ne correspond à aucune route |
| `title` | le titre de l'onglet du navigateur pour cette page |

> L'**ordre compte** : le routeur retient la **première** route qui correspond. Le joker `'**'` se place donc toujours en dernier, sinon il intercepterait toutes les adresses.

Les routes sont enregistrées dans `app.config.ts` avec `provideRouter(routes)`, comme nous l'avons vu dans le module 1.

## Où s'affiche la page : `<router-outlet>`

Le composant racine indique l'emplacement où le routeur affiche le composant de la route active :

```angular-ts
import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  template: `
    <nav>
      <a routerLink="/" routerLinkActive="actif" [routerLinkActiveOptions]="{ exact: true }">Accueil</a>
      <a routerLink="/taches" routerLinkActive="actif">Mes tâches</a>
    </nav>
    <main>
      <router-outlet></router-outlet>
    </main>
  `,
})
export class App {}
```

Tout ce qui est en dehors de `<router-outlet>` (ici la navigation) reste affiché sur tous les écrans.

## Les liens : `routerLink`

Pour naviguer, on utilise `routerLink` au lieu de `href` :

- `href="/taches"` ferait **recharger** toute l'application par le navigateur ;
- `routerLink="/taches"` demande au routeur de changer d'écran, sans rechargement.

`routerLinkActive="actif"` ajoute la classe `actif` au lien quand sa route est active, pour le mettre en valeur dans le menu. L'option `exact: true` évite que le lien d'accueil `/` soit considéré comme actif sur toutes les pages.

Pour un lien qui contient une valeur, on utilise la forme tableau :

```html
<ul>
  @for (t of taches(); track t.id) {
    <li><a [routerLink]="['/taches', t.id]">{{ t.titre }}</a></li>
  }
</ul>
```

`['/taches', t.id]` produit l'adresse `/taches/3` pour la tâche numéro 3. Les paramètres de requête (`?filtre=terminees`) s'ajoutent avec `[queryParams]="{ filtre: 'terminees' }"`.

## Lire un paramètre de route

Deux techniques existent pour récupérer l'`id` de `taches/:id`.

**1. Lier les paramètres aux entrées du composant.** En activant l'option `withComponentInputBinding()`, le routeur transmet automatiquement les paramètres aux `input()` portant le même nom :

```angular-ts
// app.config.ts
providers: [provideRouter(routes, withComponentInputBinding())]
```

```angular-ts
import { Component, computed, inject, input } from '@angular/core';
import { TacheService } from '../tache.service';

@Component({
  selector: 'app-detail-tache',
  template: `
    @if (tache(); as t) {
      <h1>{{ t.titre }}</h1>
      <p>{{ t.terminee ? 'Terminée' : 'À faire' }}</p>
    } @else {
      <p>Cette tâche n'existe pas.</p>
    }
  `,
})
export class DetailTache {
  private readonly service = inject(TacheService);
  id = input.required<string>();
  tache = computed(() => this.service.taches().find((t) => t.id === Number(this.id())));
}
```

Les paramètres d'URL sont **toujours des chaînes** : d'où la conversion `Number(this.id())`.

**2. Injecter `ActivatedRoute`.** C'est la méthode historique, toujours valable :

```angular-ts
import { ActivatedRoute } from '@angular/router';

export class DetailTache {
  private readonly route = inject(ActivatedRoute);
  id = Number(this.route.snapshot.paramMap.get('id'));
}
```

`snapshot` donne la valeur au moment de la création du composant. Si l'utilisateur passe de `/taches/1` à `/taches/2`, Angular peut **réutiliser** le même composant : il faut alors s'abonner à `route.paramMap` (un Observable, module 5) pour suivre les changements. La liaison aux entrées gère ce cas automatiquement, puisqu'une entrée est un signal.

## Naviguer depuis le code

Après l'enregistrement d'un formulaire, on veut souvent revenir à la liste. Le service `Router` le permet :

```angular-ts
import { Router } from '@angular/router';

export class NouvelleTache {
  private readonly router = inject(Router);

  enregistrer(): void {
    // … enregistrement …
    this.router.navigate(['/taches']);
  }
}
```

`navigate` accepte le même tableau que `routerLink`, par exemple `['/taches', id]`. `navigateByUrl('/taches')` accepte une adresse complète.

## Les redirections

```angular-ts
{ path: '', redirectTo: 'taches', pathMatch: 'full' },
```

`pathMatch: 'full'` exige que l'adresse **entière** soit vide. Sans cette option, le chemin vide correspondrait au début de toutes les adresses.

## À retenir

- Routes : `{ path, component }`, paramètres `:id`, joker `'**'` en dernier, `title` pour l'onglet.
- `<router-outlet>` marque l'emplacement de l'écran actif.
- `routerLink` (jamais `href`) pour naviguer ; `routerLinkActive` pour le lien actif.
- Paramètres : `withComponentInputBinding()` + `input()`, ou `ActivatedRoute` ; ce sont des chaînes.
- `Router.navigate([...])` pour naviguer depuis le code ; `redirectTo` + `pathMatch: 'full'`.

## Exercices

### Exercice 1 — Les routes d'un blog

Déclarez les routes d'un blog : `''` redirige vers `articles`, `articles` affiche `ListeArticles`, `articles/:slug` affiche `Article`, toute autre adresse affiche `PageIntrouvable`.

```solution-angular-ts
export const routes: Routes = [
  { path: '', redirectTo: 'articles', pathMatch: 'full' },
  { path: 'articles', component: ListeArticles },
  { path: 'articles/:slug', component: Article },
  { path: '**', component: PageIntrouvable },
];
```

### Exercice 2 — Un lien vers un article

Dans une boucle sur `articles()` (objets `{ slug, titre }`), écrivez un lien vers la page de chaque article.

```solution-html
@for (a of articles(); track a.slug) {
  <a [routerLink]="['/articles', a.slug]">{{ a.titre }}</a>
}
```

### Exercice 3 — Construire une adresse

Pour vérifier vos liens, écrivez une fonction TypeScript `cheminTache(id, filtre?)` qui renvoie `/taches/3` ou, si un filtre est fourni, `/taches/3?filtre=urgent`. Utilisez `URLSearchParams` pour encoder correctement le filtre.

```solution-ts
function cheminTache(id: number, filtre?: string): string {
  const base = `/taches/${id}`;
  if (!filtre) return base;
  return `${base}?${new URLSearchParams({ filtre }).toString()}`;
}

console.log(cheminTache(3));
console.log(cheminTache(3, "urgent"));
console.log(cheminTache(7, "à faire"));
```

```text
/taches/3
/taches/3?filtre=urgent
/taches/7?filtre=%C3%A0+faire
```
"""

M3_L3 = r"""
## Des routes imbriquées

Certains écrans en contiennent d'autres : un espace « Paramètres » avec des onglets *Profil* et *Sécurité*, par exemple. Les **routes enfants** (`children`) s'affichent dans un `<router-outlet>` placé dans le composant parent.

```angular-ts
export const routes: Routes = [
  {
    path: 'parametres',
    component: Parametres,
    children: [
      { path: '', redirectTo: 'profil', pathMatch: 'full' },
      { path: 'profil', component: ParametresProfil },
      { path: 'securite', component: ParametresSecurite },
    ],
  },
];
```

```html
<!-- template de Parametres -->
<h1>Paramètres</h1>
<nav>
  <a routerLink="profil" routerLinkActive="actif">Profil</a>
  <a routerLink="securite" routerLinkActive="actif">Sécurité</a>
</nav>
<router-outlet></router-outlet>
```

Sans barre oblique initiale, `routerLink="profil"` est **relatif** à la route courante : il mène à `/parametres/profil`.

## Le chargement différé

Par défaut, tout le code de l'application est téléchargé au premier chargement. Pour une grande application, c'est inutilement lourd : l'utilisateur qui ne visite jamais l'administration n'a pas besoin de son code. Le **chargement différé** (*lazy loading*) ne télécharge le code d'une route qu'au moment où on la visite.

```angular-ts
export const routes: Routes = [
  { path: '', component: Accueil },
  {
    path: 'statistiques',
    loadComponent: () => import('./statistiques/statistiques').then((m) => m.Statistiques),
  },
  {
    path: 'admin',
    loadChildren: () => import('./admin/admin.routes').then((m) => m.ADMIN_ROUTES),
  },
];
```

- `loadComponent` charge un seul composant ;
- `loadChildren` charge un **fichier de routes** entier (`admin.routes.ts` exporte un tableau `ADMIN_ROUTES`).

`import()` est l'import **dynamique** de JavaScript : l'outil de compilation crée automatiquement un fichier séparé pour ce code. Vous pouvez le constater dans le dossier `dist/` après un `ng build`.

## Protéger une route : les gardes

Une **garde** (*guard*) est une fonction que le routeur exécute avant d'activer une route. Elle renvoie :

- `true` : la navigation continue ;
- `false` : la navigation est annulée ;
- un `UrlTree` : la navigation est **redirigée** vers une autre adresse.

```angular-ts
import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { AuthService } from './auth.service';

export const authGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  return auth.estConnecte() ? true : router.createUrlTree(['/connexion']);
};
```

```angular-ts
{ path: 'taches', component: ListeTaches, canActivate: [authGuard] },
```

Les gardes sont de simples fonctions, exécutées dans un contexte d'injection : `inject()` y est donc autorisé. Une garde peut aussi renvoyer une promesse ou un Observable, par exemple pour interroger le serveur.

> Une garde améliore l'**expérience utilisateur**, pas la sécurité. Le code de l'application est téléchargé dans le navigateur : un utilisateur déterminé peut contourner n'importe quelle vérification côté client. La vraie protection des données se fait **sur le serveur**, qui doit vérifier les droits à chaque requête.

## Les différents types de gardes

| Type | Question posée |
|---|---|
| `CanActivateFn` | peut-on entrer dans cette route ? |
| `CanActivateChildFn` | peut-on entrer dans les routes enfants ? |
| `CanDeactivateFn` | peut-on **quitter** cette route ? |
| `CanMatchFn` | cette route doit-elle même être prise en compte ? |

`CanDeactivateFn` sert typiquement à prévenir la perte d'un formulaire non enregistré :

```angular-ts
import { CanDeactivateFn } from '@angular/router';

export interface AvecModifications {
  aDesModifications(): boolean;
}

export const quitterGuard: CanDeactivateFn<AvecModifications> = (composant) =>
  composant.aDesModifications()
    ? confirm('Des modifications ne sont pas enregistrées. Quitter quand même ?')
    : true;
```

```angular-ts
{ path: 'taches/nouvelle', component: NouvelleTache, canDeactivate: [quitterGuard] },
```

Le composant `NouvelleTache` implémente la méthode `aDesModifications()`, par exemple en renvoyant l'état `dirty` de son formulaire (module 4).

## Gardes avec paramètres : une fabrique

Pour une garde par rôle, on écrit une fonction qui **fabrique** une garde :

```angular-ts
export function roleGuard(role: string): CanActivateFn {
  return () => {
    const auth = inject(AuthService);
    return auth.aLeRole(role) || inject(Router).createUrlTree(['/acces-refuse']);
  };
}

// utilisation
{ path: 'admin', loadChildren: () => import('./admin/admin.routes').then((m) => m.ADMIN_ROUTES),
  canMatch: [roleGuard('admin')] },
```

Avec `canMatch`, si la garde refuse, le routeur ignore la route ; combiné à `loadChildren`, le code de l'administration n'est même pas téléchargé.

## La logique d'une garde, testée seule

La décision elle-même (« cet utilisateur peut-il entrer ? ») est une fonction pure, facile à tester sans Angular :

```ts
interface Utilisateur {
  nom: string;
  roles: string[];
}

function peutAcceder(utilisateur: Utilisateur | null, roleRequis?: string): boolean {
  if (utilisateur === null) return false;
  if (roleRequis === undefined) return true;
  return utilisateur.roles.includes(roleRequis);
}

const lea: Utilisateur = { nom: "Léa", roles: ["editeur"] };
console.log(peutAcceder(null));
console.log(peutAcceder(lea));
console.log(peutAcceder(lea, "admin"));
console.log(peutAcceder(lea, "editeur"));
```

```text
false
true
false
true
```

La garde Angular se limite alors à injecter le service d'authentification, appeler `peutAcceder` et choisir entre `true` et une redirection.

## À retenir

- `children` déclare des routes imbriquées, affichées dans le `<router-outlet>` du parent.
- `loadComponent` et `loadChildren` chargent le code d'une route à la demande.
- Une garde renvoie `true`, `false` ou un `UrlTree` (redirection) ; `inject()` y est autorisé.
- `canActivate` pour entrer, `canDeactivate` pour quitter, `canMatch` pour ignorer une route.
- Les gardes protègent l'interface, pas les données : le serveur doit toujours vérifier les droits.

## Exercices

### Exercice 1 — Une garde « invité »

Écrivez une garde `inviteGuard` pour la page de connexion : si l'utilisateur est **déjà** connecté (`auth.estConnecte()`), il est redirigé vers `/taches`.

```solution-angular-ts
export const inviteGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  return auth.estConnecte() ? inject(Router).createUrlTree(['/taches']) : true;
};

// { path: 'connexion', component: Connexion, canActivate: [inviteGuard] }
```

### Exercice 2 — Charger à la demande

Transformez la route `{ path: 'aide', component: Aide }` pour que le composant `Aide` (fichier `./aide/aide.ts`) ne soit chargé qu'à la première visite.

```solution-angular-ts
{
  path: 'aide',
  loadComponent: () => import('./aide/aide').then((m) => m.Aide),
}
```

### Exercice 3 — Vrai ou faux ?

« Comme la route `admin` est protégée par une garde, l'API d'administration n'a pas besoin de vérifier les droits. » Justifiez.

```solution-text
Faux. La garde s'exécute dans le navigateur, sur du code que l'utilisateur peut lire et modifier ;
il peut aussi appeler l'API directement, sans passer par l'interface. Le serveur doit vérifier
l'identité et les droits à chaque requête. La garde sert seulement à offrir une navigation cohérente.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Formulaires réactifs
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Deux approches pour les formulaires

Angular propose deux façons de gérer un formulaire, toutes deux dans le paquet `@angular/forms` :

| | Formulaires pilotés par le template | Formulaires réactifs |
|---|---|---|
| Module à importer | `FormsModule` | `ReactiveFormsModule` |
| Le modèle est défini | dans le template, avec `[(ngModel)]` | dans la classe TypeScript |
| Validation | par des attributs HTML (`required`…) | par des fonctions (`Validators.required`…) |
| Typage | limité | complet |
| Adapté à | petits formulaires simples | formulaires riches, dynamiques, testables |

Cette formation privilégie les **formulaires réactifs** : la structure du formulaire est décrite dans la classe, on peut la tester sans afficher la page, et TypeScript connaît le type de chaque champ. Angular explore aussi de nouvelles approches de formulaires fondées sur les signaux ; tant qu'elles sont présentées comme expérimentales, les formulaires réactifs restent la référence.

## Les briques : `FormControl` et `FormGroup`

- un **`FormControl`** représente **un champ** : sa valeur, son état (valide, modifié, touché…) ;
- un **`FormGroup`** regroupe plusieurs contrôles sous des noms : c'est le formulaire entier, ou une partie.

```angular-ts
import { Component } from '@angular/core';
import { FormControl, FormGroup, ReactiveFormsModule } from '@angular/forms';

@Component({
  selector: 'app-nouvelle-tache',
  imports: [ReactiveFormsModule],
  template: `
    <form [formGroup]="formulaire" (ngSubmit)="enregistrer()">
      <label>
        Titre
        <input formControlName="titre">
      </label>
      <label>
        Priorité
        <select formControlName="priorite">
          <option value="basse">Basse</option>
          <option value="normale">Normale</option>
          <option value="haute">Haute</option>
        </select>
      </label>
      <button type="submit">Enregistrer</button>
    </form>
  `,
})
export class NouvelleTache {
  formulaire = new FormGroup({
    titre: new FormControl('', { nonNullable: true }),
    priorite: new FormControl('normale', { nonNullable: true }),
  });

  enregistrer(): void {
    console.log(this.formulaire.value);
  }
}
```

Dans le template :

- `[formGroup]="formulaire"` relie la balise `<form>` au groupe ;
- `formControlName="titre"` relie un champ au contrôle du même nom ;
- `(ngSubmit)` est déclenché à l'envoi (bouton `submit` ou touche Entrée), et Angular empêche le rechargement de la page.

## `nonNullable` et le typage

Un formulaire réactif est **typé** : `formulaire.value.titre` est de type `string`. Pourquoi l'option `nonNullable: true` ? Parce qu'un contrôle peut être **réinitialisé** avec `reset()`. Sans l'option, il revient à `null` (son type devient `string | null`) ; avec l'option, il revient à sa **valeur initiale** (`''`), et le type reste `string`.

## `FormBuilder` : la forme courte

Écrire `new FormControl(...)` pour chaque champ devient vite verbeux. Le service `FormBuilder` propose une syntaxe plus compacte :

```angular-ts
import { Component, inject } from '@angular/core';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';

@Component({ /* … même template … */ })
export class NouvelleTache {
  private readonly fb = inject(FormBuilder);

  formulaire = this.fb.nonNullable.group({
    titre: [''],
    priorite: ['normale'],
    echeance: [''],
  });
}
```

`this.fb.nonNullable.group({...})` crée un `FormGroup` dont tous les contrôles sont non nullables. Chaque champ est décrit par un tableau `[valeurInitiale, validateurs]` ; les validateurs sont présentés dans la leçon suivante.

## Lire la valeur

| Expression | Contenu |
|---|---|
| `formulaire.value` | un objet avec les valeurs des champs **actifs** |
| `formulaire.getRawValue()` | un objet avec **toutes** les valeurs, y compris les champs désactivés |
| `formulaire.controls.titre.value` | la valeur d'un seul champ |

```angular-ts
enregistrer(): void {
  const { titre, priorite } = this.formulaire.getRawValue();
  this.tacheService.ajouter(titre, priorite);
  this.formulaire.reset();
}
```

Le type des propriétés de `value` comporte `| undefined` (un champ désactivé n'y figure pas), alors que `getRawValue()` renvoie des types exacts : c'est souvent le plus pratique pour enregistrer.

## Modifier la valeur depuis le code

```angular-ts
// remplacer toutes les valeurs (tous les champs sont obligatoires)
this.formulaire.setValue({ titre: 'Réviser', priorite: 'haute', echeance: '' });

// modifier seulement certains champs
this.formulaire.patchValue({ priorite: 'basse' });

// revenir aux valeurs initiales
this.formulaire.reset();
```

`setValue` exige **tous** les champs et signale une erreur s'il en manque un ; `patchValue` accepte un sous-ensemble. C'est `patchValue` qu'on utilise pour pré-remplir un formulaire de modification.

## Les groupes imbriqués

Un groupe peut contenir d'autres groupes, pour structurer des données liées :

```angular-ts
formulaire = this.fb.nonNullable.group({
  nom: [''],
  adresse: this.fb.nonNullable.group({
    rue: [''],
    ville: [''],
  }),
});
```

```html
<form [formGroup]="formulaire">
  <input formControlName="nom">
  <fieldset formGroupName="adresse">
    <input formControlName="rue">
    <input formControlName="ville">
  </fieldset>
</form>
```

## Préparer les données avant l'envoi

Avant d'enregistrer, on nettoie souvent les valeurs : espaces superflus, champs facultatifs vides. Cette transformation est une fonction pure, testable seule :

```ts
interface ValeursFormulaire {
  titre: string;
  priorite: string;
  echeance: string;
}

interface NouvelleTache {
  titre: string;
  priorite: string;
  echeance: string | null;
}

function preparer(v: ValeursFormulaire): NouvelleTache {
  return {
    titre: v.titre.trim(),
    priorite: v.priorite,
    echeance: v.echeance === "" ? null : v.echeance,
  };
}

console.log(preparer({ titre: "  Appeler le client ", priorite: "haute", echeance: "" }));
```

```text
{ titre: 'Appeler le client', priorite: 'haute', echeance: null }
```

## À retenir

- Formulaires réactifs : le modèle est dans la classe ; importez `ReactiveFormsModule`.
- `FormControl` = un champ, `FormGroup` = un ensemble ; `FormBuilder` les crée en abrégé.
- `[formGroup]`, `formControlName`, `formGroupName` relient le template au modèle ; `(ngSubmit)` à l'envoi.
- `nonNullable` : `reset()` revient à la valeur initiale et le type reste exact.
- `getRawValue()` pour lire, `setValue` (tout) ou `patchValue` (une partie) pour écrire.

## Exercices

### Exercice 1 — Formulaire de contact

Créez avec `FormBuilder` un formulaire non nullable comportant `nom`, `email` et `message` (chaînes vides au départ), et la méthode `envoyer()` qui affiche les valeurs dans la console puis réinitialise le formulaire.

```solution-angular-ts
import { Component, inject } from '@angular/core';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';

@Component({
  selector: 'app-contact',
  imports: [ReactiveFormsModule],
  template: `
    <form [formGroup]="formulaire" (ngSubmit)="envoyer()">
      <input formControlName="nom" placeholder="Nom">
      <input formControlName="email" type="email" placeholder="Email">
      <textarea formControlName="message"></textarea>
      <button type="submit">Envoyer</button>
    </form>
  `,
})
export class Contact {
  private readonly fb = inject(FormBuilder);
  formulaire = this.fb.nonNullable.group({ nom: [''], email: [''], message: [''] });

  envoyer(): void {
    console.log(this.formulaire.getRawValue());
    this.formulaire.reset();
  }
}
```

### Exercice 2 — setValue ou patchValue ?

Le formulaire comporte `titre`, `priorite` et `echeance`. Laquelle de ces instructions provoque une erreur, et pourquoi ? `setValue({ titre: 'A' })` ou `patchValue({ titre: 'A' })`.

```solution-text
setValue({ titre: 'A' }) provoque une erreur : setValue exige une valeur pour chaque contrôle du groupe,
et priorite et echeance manquent. patchValue accepte un sous-ensemble des champs et ne modifie que titre.
```

### Exercice 3 — Nettoyer une liste d'étiquettes

Un champ texte contient des étiquettes séparées par des virgules, par exemple `" urgent, client ,, Urgent "`. Écrivez `etiquettes(saisie)` qui renvoie les étiquettes en minuscules, sans espaces, sans vides et sans doublons.

```solution-ts
function etiquettes(saisie: string): string[] {
  const nettoyees = saisie
    .split(",")
    .map((e) => e.trim().toLowerCase())
    .filter((e) => e !== "");
  return [...new Set(nettoyees)];
}

console.log(etiquettes(" urgent, client ,, Urgent "));
```

```text
[ 'urgent', 'client' ]
```
"""

M4_L2 = r"""
## Valider avant d'enregistrer

Un formulaire doit empêcher l'envoi de données incomplètes ou incohérentes, et **expliquer** à l'utilisateur ce qui ne va pas. Avec les formulaires réactifs, les règles de validation sont des **fonctions** associées aux contrôles.

## Les validateurs intégrés

```angular-ts
import { Validators } from '@angular/forms';

formulaire = this.fb.nonNullable.group({
  titre: ['', [Validators.required, Validators.minLength(3), Validators.maxLength(80)]],
  email: ['', [Validators.required, Validators.email]],
  estimation: [1, [Validators.min(1), Validators.max(40)]],
  code: ['', Validators.pattern(/^[A-Z]{3}-\d{3}$/)],
});
```

| Validateur | Erreur produite | Règle |
|---|---|---|
| `Validators.required` | `required` | le champ ne doit pas être vide |
| `Validators.minLength(n)` / `maxLength(n)` | `minlength` / `maxlength` | longueur du texte |
| `Validators.min(n)` / `max(n)` | `min` / `max` | valeur numérique |
| `Validators.email` | `email` | format d'adresse électronique |
| `Validators.pattern(regex)` | `pattern` | expression régulière |

Remarquez que les **clés d'erreur** sont en minuscules (`minlength`), même si le validateur s'écrit `minLength`.

## Les états d'un contrôle

Chaque contrôle (et chaque groupe) expose plusieurs états :

| Propriété | Signification |
|---|---|
| `valid` / `invalid` | toutes les règles sont respectées / au moins une ne l'est pas |
| `pristine` / `dirty` | la valeur n'a jamais été modifiée par l'utilisateur / elle l'a été |
| `untouched` / `touched` | le champ n'a jamais perdu le focus / il l'a perdu au moins une fois |
| `pending` | une validation asynchrone est en cours |
| `errors` | `null` si valide, sinon un objet décrivant les erreurs |

Pour le champ `titre` vide, `errors` vaut `{ required: true }`. Pour `"ab"`, il vaut `{ minlength: { requiredLength: 3, actualLength: 2 } }` : l'objet donne de quoi écrire un message précis.

## Afficher les messages au bon moment

Afficher « Ce champ est obligatoire » dès l'ouverture du formulaire serait agressif. La convention : montrer les erreurs quand le champ a été **touché** (ou modifié).

```html
<form [formGroup]="formulaire" (ngSubmit)="enregistrer()">
  <label for="titre">Titre</label>
  <input id="titre" formControlName="titre">

  @let titre = formulaire.controls.titre;
  @if (titre.invalid && titre.touched) {
    @if (titre.hasError('required')) {
      <p class="erreur">Le titre est obligatoire.</p>
    } @else if (titre.hasError('minlength')) {
      <p class="erreur">
        Au moins {{ titre.getError('minlength').requiredLength }} caractères.
      </p>
    }
  }

  <button type="submit">Enregistrer</button>
</form>
```

- `hasError('required')` teste une erreur précise ;
- `getError('minlength')` renvoie le détail de l'erreur ;
- `@let` crée une variable locale de template (syntaxe récente ; dans une version plus ancienne, écrivez `formulaire.controls.titre` en entier).

Angular ajoute aussi automatiquement des **classes CSS** aux champs : `ng-valid` / `ng-invalid`, `ng-pristine` / `ng-dirty`, `ng-untouched` / `ng-touched`. On s'en sert pour colorer les champs en erreur :

```css
input.ng-invalid.ng-touched {
  border-color: #c62828;
}
```

## Bloquer l'envoi

Deux stratégies, souvent combinées :

```angular-ts
enregistrer(): void {
  if (this.formulaire.invalid) {
    this.formulaire.markAllAsTouched();   // fait apparaître tous les messages
    return;
  }
  // … enregistrement …
}
```

Désactiver le bouton tant que le formulaire est invalide (`[disabled]="formulaire.invalid"`) est simple, mais l'utilisateur ne comprend pas toujours pourquoi il ne peut pas cliquer. `markAllAsTouched()` lui montre directement les champs à corriger.

> La validation côté client améliore le confort, mais elle se contourne facilement. Le serveur doit **toujours** revalider les données reçues.

## Écrire son propre validateur

Un validateur est une fonction qui reçoit un contrôle et renvoie `null` (valide) ou un objet d'erreurs (`ValidationErrors`). Par exemple, refuser une échéance dans le passé :

```angular-ts
import { AbstractControl, ValidationErrors, ValidatorFn } from '@angular/forms';

export function dateFuture(): ValidatorFn {
  return (control: AbstractControl): ValidationErrors | null => {
    if (!control.value) return null;                       // champ vide : laissez required décider
    const aujourdHui = new Date().toISOString().slice(0, 10);
    return control.value >= aujourdHui ? null : { dateFuture: true };
  };
}

// echeance: ['', dateFuture()]
```

Le validateur ne signale pas le champ vide : c'est le rôle de `Validators.required`. Chaque règle reste ainsi indépendante et réutilisable.

La comparaison de dates au format `AAAA-MM-JJ` (celui des champs `<input type="date">`) peut se faire directement sur les chaînes, car l'ordre alphabétique coïncide avec l'ordre chronologique. Vérifions cette logique en TypeScript :

```ts
function erreurDate(valeur: string, aujourdHui: string): { dateFuture: true } | null {
  if (!valeur) return null;
  return valeur >= aujourdHui ? null : { dateFuture: true };
}

console.log(erreurDate("2026-03-01", "2026-02-15"));
console.log(erreurDate("2026-01-31", "2026-02-15"));
console.log(erreurDate("", "2026-02-15"));
```

```text
null
{ dateFuture: true }
null
```

Passer la date du jour en paramètre rend la fonction **déterministe** : le test donne toujours le même résultat, quel que soit le jour où il est exécuté.

## Valider plusieurs champs ensemble

Certaines règles portent sur plusieurs champs : la confirmation d'un mot de passe, une date de fin postérieure à la date de début. On place alors le validateur sur le **groupe** :

```angular-ts
export const motsDePasseIdentiques: ValidatorFn = (groupe) => {
  const mdp = groupe.get('motDePasse')?.value;
  const confirmation = groupe.get('confirmation')?.value;
  return mdp === confirmation ? null : { differents: true };
};

formulaire = this.fb.nonNullable.group(
  {
    motDePasse: ['', [Validators.required, Validators.minLength(12)]],
    confirmation: ['', Validators.required],
  },
  { validators: motsDePasseIdentiques },
);
```

L'erreur est alors portée par le groupe : `formulaire.hasError('differents')`.

## Les validateurs asynchrones

Vérifier qu'un nom d'utilisateur est libre nécessite d'interroger le serveur : c'est un **validateur asynchrone**, qui renvoie une promesse ou un Observable. Pendant la vérification, le contrôle est à l'état `pending`. On les déclare en troisième position : `['', [validateursSynchrones], [validateursAsynchrones]]`. Angular ne les exécute que lorsque les validateurs synchrones sont satisfaits.

## À retenir

- `Validators.required`, `minLength`, `maxLength`, `min`, `max`, `email`, `pattern`.
- États : `valid`/`invalid`, `pristine`/`dirty`, `untouched`/`touched`, `pending`, `errors`.
- Afficher les erreurs quand le champ est touché ; `markAllAsTouched()` à l'envoi d'un formulaire invalide.
- Un validateur personnalisé renvoie `null` ou un objet d'erreurs ; sur un groupe pour les règles multi-champs.
- La validation côté client ne remplace jamais celle du serveur.

## Exercices

### Exercice 1 — Un formulaire d'inscription

Créez un formulaire avec `email` (obligatoire, format email) et `age` (nombre, obligatoire, entre 16 et 120).

```solution-angular-ts
formulaire = this.fb.nonNullable.group({
  email: ['', [Validators.required, Validators.email]],
  age: [18, [Validators.required, Validators.min(16), Validators.max(120)]],
});
```

### Exercice 2 — Le message d'erreur

Écrivez le template qui affiche, sous le champ `email` touché, `Adresse obligatoire.` ou `Adresse invalide.` selon l'erreur.

```solution-html
@if (formulaire.controls.email.touched) {
  @if (formulaire.controls.email.hasError('required')) {
    <p class="erreur">Adresse obligatoire.</p>
  } @else if (formulaire.controls.email.hasError('email')) {
    <p class="erreur">Adresse invalide.</p>
  }
}
```

### Exercice 3 — Un validateur de mots interdits

Écrivez la logique d'un validateur : `motInterdit(valeur, interdits)` renvoie `{ motInterdit: 'mot' }` si la valeur contient l'un des mots interdits (sans tenir compte de la casse), sinon `null`.

```solution-ts
function motInterdit(valeur: string, interdits: string[]): { motInterdit: string } | null {
  const texte = valeur.toLowerCase();
  const trouve = interdits.find((mot) => texte.includes(mot.toLowerCase()));
  return trouve === undefined ? null : { motInterdit: trouve };
}

console.log(motInterdit("Tâche TEST à supprimer", ["test", "brouillon"]));
console.log(motInterdit("Préparer la démo", ["test", "brouillon"]));
```

```text
{ motInterdit: 'test' }
null
```
"""

M4_L3 = r"""
## Des formulaires qui évoluent

Un formulaire n'est pas toujours figé : on ajoute des sous-tâches une par une, on active un champ selon un choix, on pré-remplit les données à modifier. Les formulaires réactifs se prêtent bien à ces situations, puisque leur structure est un objet TypeScript que l'on peut manipuler.

## Une liste de champs : `FormArray`

Un **`FormArray`** contient un nombre **variable** de contrôles, repérés par leur position. Exemple : les sous-tâches d'une tâche.

```angular-ts
import { Component, inject } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';

@Component({
  selector: 'app-tache-detaillee',
  imports: [ReactiveFormsModule],
  templateUrl: './tache-detaillee.html',
})
export class TacheDetaillee {
  private readonly fb = inject(FormBuilder);

  formulaire = this.fb.nonNullable.group({
    titre: ['', Validators.required],
    sousTaches: this.fb.nonNullable.array<string>([]),
  });

  get sousTaches() {
    return this.formulaire.controls.sousTaches;
  }

  ajouterSousTache(): void {
    this.sousTaches.push(this.fb.nonNullable.control('', Validators.required));
  }

  retirerSousTache(index: number): void {
    this.sousTaches.removeAt(index);
  }
}
```

```html
<form [formGroup]="formulaire">
  <input formControlName="titre" placeholder="Titre">

  <div formArrayName="sousTaches">
    @for (controle of sousTaches.controls; track controle; let i = $index) {
      <div>
        <input [formControlName]="i" placeholder="Sous-tâche {{ i + 1 }}">
        <button type="button" (click)="retirerSousTache(i)">Retirer</button>
      </div>
    }
  </div>

  <button type="button" (click)="ajouterSousTache()">Ajouter une sous-tâche</button>
</form>
```

- `formArrayName="sousTaches"` relie le bloc au tableau ;
- chaque champ est relié par sa **position** : `[formControlName]="i"` ;
- `track controle` suit chaque contrôle (un objet stable) plutôt que sa position, qui change quand on en retire un ;
- `push`, `removeAt`, `insert`, `clear` modifient le tableau ; `length` donne le nombre d'éléments.

La valeur du formulaire contient alors un tableau : `{ titre: 'Préparer le salon', sousTaches: ['Réserver le stand', 'Imprimer les flyers'] }`.

## Réagir aux changements : `valueChanges`

Chaque contrôle et chaque groupe expose `valueChanges`, un **Observable** qui émet la nouvelle valeur à chaque modification (les Observables sont détaillés dans le module 5). On peut aussi le convertir en signal avec `toSignal` :

```angular-ts
import { computed } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';

export class TacheDetaillee {
  // …
  titre = toSignal(this.formulaire.controls.titre.valueChanges, { initialValue: '' });
  caracteresRestants = computed(() => 80 - this.titre().length);
}
```

```html
<small>{{ caracteresRestants() }} caractères restants</small>
```

Pour une simple action à chaque saisie, on peut aussi s'abonner : `valueChanges.subscribe(valeur => …)`. Il faut alors penser à se désabonner à la destruction du composant (voir le module 5) ; la conversion en signal s'en charge automatiquement.

## Activer et désactiver un champ

Un champ **désactivé** n'est ni modifiable, ni validé, ni inclus dans `value` (mais présent dans `getRawValue()`). On l'active ou le désactive selon le contexte :

```angular-ts
formulaire = this.fb.nonNullable.group({
  recurrente: [false],
  frequence: [{ value: 'hebdomadaire', disabled: true }],
});

constructor() {
  this.formulaire.controls.recurrente.valueChanges
    .pipe(takeUntilDestroyed())
    .subscribe((recurrente) => {
      const frequence = this.formulaire.controls.frequence;
      if (recurrente) {
        frequence.enable();
      } else {
        frequence.disable();
      }
    });
}
```

- `{ value: …, disabled: true }` crée un contrôle désactivé dès le départ ;
- `enable()` et `disable()` changent cet état depuis le code ;
- `takeUntilDestroyed()` (de `@angular/core/rxjs-interop`) arrête l'abonnement quand le composant est détruit.

> Avec les formulaires réactifs, ne mettez pas l'attribut `[disabled]` sur un champ relié par `formControlName` : Angular vous le signale par un avertissement. Utilisez `disable()` et `enable()` sur le contrôle.

## Un formulaire de modification

Pour modifier une tâche existante, on réutilise le même formulaire et on le **pré-remplit** avec `patchValue` :

```angular-ts
export class EditionTache {
  private readonly fb = inject(FormBuilder);
  private readonly service = inject(TacheService);
  id = input.required<string>();      // paramètre de route, voir le module 3

  formulaire = this.fb.nonNullable.group({
    titre: ['', [Validators.required, Validators.minLength(3)]],
    priorite: ['normale'],
  });

  constructor() {
    effect(() => {
      const tache = this.service.taches().find((t) => t.id === Number(this.id()));
      if (tache) {
        this.formulaire.patchValue({ titre: tache.titre, priorite: tache.priorite });
      }
    });
  }

  aDesModifications(): boolean {
    return this.formulaire.dirty;
  }
}
```

La méthode `aDesModifications()` est celle qu'attend la garde `quitterGuard` du module 3 : l'utilisateur est prévenu s'il quitte la page sans enregistrer.

## Et les formulaires pilotés par le template ?

Pour un formulaire minuscule (un champ de recherche), `[(ngModel)]` reste pratique :

```angular-ts
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-recherche',
  imports: [FormsModule],
  template: `<input [(ngModel)]="recherche" placeholder="Rechercher"> <p>{{ recherche }}</p>`,
})
export class Recherche {
  recherche = '';
}
```

Dès qu'il y a validation, champs dynamiques ou tests, préférez les formulaires réactifs. Évitez de mélanger les deux approches dans un même formulaire.

## Calculer un récapitulatif

Avant l'enregistrement, on affiche parfois un résumé calculé à partir de la valeur du formulaire. Encore une fonction pure :

```ts
interface ValeurTache {
  titre: string;
  sousTaches: string[];
}

function recapitulatif(v: ValeurTache): string {
  const remplies = v.sousTaches.filter((s) => s.trim() !== "");
  const suffixe = remplies.length > 1 ? "s" : "";
  return `${v.titre} : ${remplies.length} sous-tâche${suffixe}`;
}

console.log(recapitulatif({ titre: "Salon", sousTaches: ["Stand", " ", "Flyers"] }));
console.log(recapitulatif({ titre: "Appel", sousTaches: ["Préparer"] }));
```

```text
Salon : 2 sous-tâches
Appel : 1 sous-tâche
```

## À retenir

- `FormArray` gère une liste variable de contrôles : `push`, `removeAt`, `formArrayName`, `[formControlName]="i"`.
- `valueChanges` émet chaque nouvelle valeur ; `toSignal` le transforme en signal.
- `disable()` / `enable()` pour l'état d'un champ ; un champ désactivé est absent de `value`.
- `patchValue` pré-remplit un formulaire de modification ; `dirty` indique des modifications.
- `[(ngModel)]` pour les cas très simples ; ne mélangez pas les deux approches.

## Exercices

### Exercice 1 — Liste de participants

Ajoutez à un formulaire un `FormArray` `participants` (emails obligatoires et valides), avec les méthodes `ajouterParticipant()` et `retirerParticipant(index)`.

```solution-angular-ts
formulaire = this.fb.nonNullable.group({
  participants: this.fb.nonNullable.array<string>([]),
});

get participants() {
  return this.formulaire.controls.participants;
}

ajouterParticipant(): void {
  this.participants.push(this.fb.nonNullable.control('', [Validators.required, Validators.email]));
}

retirerParticipant(index: number): void {
  this.participants.removeAt(index);
}
```

### Exercice 2 — Le template correspondant

Écrivez le template qui affiche un champ par participant avec un bouton « Retirer », puis un bouton « Ajouter un participant ».

```solution-html
<form [formGroup]="formulaire">
  <div formArrayName="participants">
    @for (c of participants.controls; track c; let i = $index) {
      <input type="email" [formControlName]="i">
      <button type="button" (click)="retirerParticipant(i)">Retirer</button>
    }
  </div>
  <button type="button" (click)="ajouterParticipant()">Ajouter un participant</button>
</form>
```

### Exercice 3 — Champ conditionnel

Expliquez pourquoi un champ `frequence` désactivé n'apparaît pas dans `formulaire.value`, et comment lire sa valeur malgré tout.

```solution-text
Un contrôle désactivé est exclu de la valeur du groupe et de la validation : on considère qu'il ne fait
pas partie de la saisie en cours. Pour obtenir toutes les valeurs, y compris celles des champs désactivés,
on utilise formulaire.getRawValue(), ou formulaire.controls.frequence.value pour ce seul champ.
```
"""
# ---------------------------------------------------------------------------
# Module 5 — Communiquer avec une API
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Une application et son API

Jusqu'ici, nos tâches vivaient dans la mémoire du navigateur : un rechargement de la page les efface. Une vraie application les enregistre sur un **serveur**, qui expose une **API** (*Application Programming Interface*), le plus souvent de style **REST** : des adresses (URL) et des **méthodes HTTP** qui décrivent l'action.

| Méthode HTTP | Action | Exemple |
|---|---|---|
| `GET` | lire | `GET /api/taches` : la liste |
| `POST` | créer | `POST /api/taches` : ajouter une tâche |
| `PUT` ou `PATCH` | modifier (entièrement ou en partie) | `PATCH /api/taches/3` |
| `DELETE` | supprimer | `DELETE /api/taches/3` |

Les données circulent en **JSON**. Dans cette leçon, l'adresse de l'API est fictive (`/api/taches`) : remplacez-la par celle de votre serveur. Pour vous entraîner sans serveur, vous pouvez utiliser une fausse API locale ou un service public de démonstration.

## Activer HttpClient

`HttpClient` est le service d'Angular pour envoyer des requêtes HTTP. Avec les composants autonomes, on l'active dans `app.config.ts` :

```angular-ts
import { ApplicationConfig } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideHttpClient, withFetch } from '@angular/common/http';
import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [provideRouter(routes), provideHttpClient(withFetch())],
};
```

`provideHttpClient()` rend `HttpClient` injectable. L'option `withFetch()` demande d'utiliser l'API `fetch` du navigateur, ce qui est notamment utile avec le rendu côté serveur ; selon la version d'Angular, ce comportement peut être déjà actif par défaut. Dans un ancien projet, on importait à la place `HttpClientModule`.

## Lire des données : `get`

```angular-ts
import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

export interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
}

@Injectable({ providedIn: 'root' })
export class TacheApi {
  private readonly http = inject(HttpClient);
  private readonly url = '/api/taches';

  lister(): Observable<Tache[]> {
    return this.http.get<Tache[]>(this.url);
  }
}
```

`get<Tache[]>` indique le **type attendu** de la réponse. Attention : ce type est une promesse faite au compilateur, pas une vérification. Si le serveur renvoie autre chose, TypeScript ne le détectera pas : pour des données peu fiables, validez-les (par exemple avec une bibliothèque de validation de schéma).

Le résultat n'est pas un tableau, mais un **Observable** : un flux de valeurs dans le temps, présenté en détail à la leçon suivante. Retenez deux règles :

1. la requête **n'est envoyée que lorsqu'on s'abonne** à l'Observable ;
2. pour une requête HTTP, il émet **une seule** valeur (la réponse), puis se termine.

## S'abonner : `subscribe`

```angular-ts
export class ListeTaches {
  private readonly api = inject(TacheApi);
  taches = signal<Tache[]>([]);
  chargement = signal(true);
  erreur = signal<string | null>(null);

  constructor() {
    this.api.lister().subscribe({
      next: (liste) => {
        this.taches.set(liste);
        this.chargement.set(false);
      },
      error: () => {
        this.erreur.set('Impossible de charger les tâches.');
        this.chargement.set(false);
      },
    });
  }
}
```

L'objet passé à `subscribe` contient trois fonctions possibles : `next` (une valeur arrive), `error` (échec) et `complete` (fin du flux). Les requêtes HTTP se terminent d'elles-mêmes : il n'y a pas besoin de se désabonner.

Le template combine les trois états avec le flux de contrôle :

```html
@if (chargement()) {
  <p>Chargement…</p>
} @else if (erreur(); as message) {
  <p class="erreur" role="alert">{{ message }}</p>
} @else {
  <ul>
    @for (t of taches(); track t.id) {
      <li>{{ t.titre }}</li>
    } @empty {
      <li>Aucune tâche.</li>
    }
  </ul>
}
```

Pensez toujours à ces **trois états** : chargement, erreur, données. Une application qui n'en gère qu'un seul semble figée ou cassée dès que le réseau ralentit.

## Écrire des données : `post`, `patch`, `delete`

```angular-ts
export type NouvelleTache = Omit<Tache, 'id'>;

@Injectable({ providedIn: 'root' })
export class TacheApi {
  private readonly http = inject(HttpClient);
  private readonly url = '/api/taches';

  lister(): Observable<Tache[]> {
    return this.http.get<Tache[]>(this.url);
  }

  creer(tache: NouvelleTache): Observable<Tache> {
    return this.http.post<Tache>(this.url, tache);
  }

  modifier(id: number, changements: Partial<Tache>): Observable<Tache> {
    return this.http.patch<Tache>(`${this.url}/${id}`, changements);
  }

  supprimer(id: number): Observable<void> {
    return this.http.delete<void>(`${this.url}/${id}`);
  }
}
```

- `Omit<Tache, 'id'>` : le type `Tache` **sans** l'identifiant, que le serveur attribue ;
- `Partial<Tache>` : tous les champs deviennent facultatifs, ce qui convient à un `PATCH` ;
- le second argument de `post` et `patch` est le **corps** de la requête ; Angular le convertit en JSON.

Le composant utilise la réponse du serveur pour mettre à jour son état :

```angular-ts
ajouter(titre: string): void {
  this.api.creer({ titre, terminee: false }).subscribe((creee) => {
    this.taches.update((liste) => [...liste, creee]);
  });
}

supprimer(id: number): void {
  this.api.supprimer(id).subscribe(() => {
    this.taches.update((liste) => liste.filter((t) => t.id !== id));
  });
}
```

On met l'affichage à jour **après** la réponse du serveur : si l'enregistrement échoue, l'écran ne ment pas.

## Paramètres, en-têtes et erreurs

Pour des paramètres de requête (`?terminee=true&page=2`), on utilise `params`, qui encode correctement les valeurs :

```angular-ts
this.http.get<Tache[]>(this.url, { params: { terminee: true, page: 2 } });
```

Une erreur HTTP (réponse 404, 500, serveur injoignable) fait échouer l'Observable avec un objet `HttpErrorResponse`, dont la propriété `status` donne le code. Pour 4xx et 5xx, Angular signale toujours une erreur, contrairement à `fetch` seul, qui ne rejette la promesse que sur un échec réseau.

| Code | Signification | Réaction usuelle |
|---|---|---|
| 0 | serveur injoignable, problème réseau | « Vérifiez votre connexion » |
| 400 | requête invalide | afficher les erreurs de validation |
| 401 | non authentifié | rediriger vers la connexion |
| 403 | accès refusé | message d'accès refusé |
| 404 | introuvable | « Cette tâche n'existe pas » |
| 500 et plus | erreur du serveur | « Réessayez plus tard » |

La fonction qui transforme un code en message est pure et testable :

```ts
function messageErreur(status: number): string {
  if (status === 0) return "Serveur injoignable : vérifiez votre connexion.";
  if (status === 401) return "Veuillez vous reconnecter.";
  if (status === 404) return "Élément introuvable.";
  if (status >= 500) return "Erreur du serveur : réessayez plus tard.";
  return "La requête a échoué.";
}

for (const code of [0, 404, 503, 400]) {
  console.log(`${code} -> ${messageErreur(code)}`);
}
```

```text
0 -> Serveur injoignable : vérifiez votre connexion.
404 -> Élément introuvable.
503 -> Erreur du serveur : réessayez plus tard.
400 -> La requête a échoué.
```

## Bonnes pratiques

- Placez tous les appels dans un **service** : le composant ne connaît ni les URL ni les méthodes HTTP.
- Ne mettez **aucun secret** dans le code Angular : tout ce qui est envoyé au navigateur est lisible par l'utilisateur.
- Utilisez un **fichier d'environnement** ou un jeton d'injection pour l'adresse de l'API, qui diffère entre développement et production.
- Évitez de concaténer des valeurs saisies dans une URL sans les encoder : préférez `params` ou `encodeURIComponent`.

## À retenir

- `provideHttpClient()` dans `app.config.ts` active `HttpClient`.
- `get`, `post`, `patch`, `delete` renvoient un Observable ; la requête part à l'abonnement.
- `subscribe({ next, error })` récupère la réponse ou l'échec ; une requête HTTP émet une valeur puis se termine.
- Gérez toujours trois états : chargement, erreur, données.
- Un appel HTTP vit dans un service ; une erreur HTTP (`HttpErrorResponse`) porte un `status`.

## Exercices

### Exercice 1 — Un service d'articles

Écrivez un service `ArticleApi` avec `lister()` (GET `/api/articles`) et `lire(id)` (GET `/api/articles/:id`), pour une interface `Article { id: number; titre: string }`.

```solution-angular-ts
@Injectable({ providedIn: 'root' })
export class ArticleApi {
  private readonly http = inject(HttpClient);

  lister(): Observable<Article[]> {
    return this.http.get<Article[]>('/api/articles');
  }

  lire(id: number): Observable<Article> {
    return this.http.get<Article>(`/api/articles/${id}`);
  }
}
```

### Exercice 2 — Pourquoi rien ne part ?

Un développeur écrit `this.api.creer(tache);` sans rien d'autre : aucune requête n'est visible dans l'onglet Réseau. Pourquoi ?

```solution-text
Un Observable est « froid » : la requête HTTP n'est envoyée qu'au moment où l'on s'abonne.
Il faut écrire this.api.creer(tache).subscribe(...) (ou convertir l'Observable en signal ou
le consommer avec le pipe async dans un template).
```

### Exercice 3 — Classer les statuts

Écrivez `categorie(status)` qui renvoie `succes` (200 à 299), `client` (400 à 499), `serveur` (500 à 599) ou `autre`.

```solution-ts
function categorie(status: number): string {
  if (status >= 200 && status < 300) return "succes";
  if (status >= 400 && status < 500) return "client";
  if (status >= 500 && status < 600) return "serveur";
  return "autre";
}

console.log([200, 204, 301, 404, 500].map(categorie));
```

```text
[ 'succes', 'succes', 'autre', 'client', 'serveur' ]
```
"""

M5_L2 = r"""
## Qu'est-ce qu'un Observable ?

Un **Observable** (bibliothèque **RxJS**, *Reactive Extensions for JavaScript*) représente un **flux de valeurs dans le temps** : zéro, une ou plusieurs valeurs, qui peuvent arriver n'importe quand. Une promesse ne livre qu'**une** valeur ; un Observable peut en livrer plusieurs : clics, frappes au clavier, messages d'une connexion temps réel.

| | Promesse | Observable |
|---|---|---|
| Nombre de valeurs | une | zéro, une ou plusieurs |
| Démarrage | immédiat | à l'abonnement (`subscribe`) |
| Annulation | non | oui (désabonnement) |
| Transformations | `then` | opérateurs (`map`, `filter`…) |

Angular utilise les Observables pour `HttpClient`, `valueChanges` des formulaires, les paramètres de route… Les signaux ont pris la place des Observables pour **l'état** d'un composant ; les Observables restent utiles pour les **flux d'événements** et les opérations asynchrones.

## Les opérateurs et `pipe`

Un **opérateur** transforme un flux. On les enchaîne dans `pipe(...)` :

```angular-ts
import { map, filter } from 'rxjs';

this.http.get<Tache[]>('/api/taches').pipe(
  map((liste) => liste.filter((t) => !t.terminee)),
  map((restantes) => restantes.length),
).subscribe((n) => console.log(`${n} tâches restantes`));
```

Les opérateurs les plus utiles :

| Opérateur | Rôle |
|---|---|
| `map` | transforme chaque valeur |
| `filter` | ne garde que les valeurs qui satisfont une condition |
| `tap` | exécute un effet de bord (journalisation) sans modifier la valeur |
| `catchError` | intercepte une erreur et la remplace |
| `debounceTime(ms)` | n'émet que si plus rien n'arrive pendant `ms` millisecondes |
| `distinctUntilChanged` | ignore une valeur identique à la précédente |
| `switchMap` | passe à un nouvel Observable en **annulant** le précédent |

## Gérer une erreur : `catchError`

```angular-ts
import { catchError, of } from 'rxjs';

lister(): Observable<Tache[]> {
  return this.http.get<Tache[]>(this.url).pipe(
    catchError((erreur) => {
      console.error('Échec du chargement', erreur);
      return of([]);          // un flux qui émet un tableau vide, puis se termine
    }),
  );
}
```

`of(valeur)` crée un Observable qui émet la valeur fournie. `catchError` doit **renvoyer** un Observable : soit une valeur de remplacement, comme ici, soit une nouvelle erreur avec `throwError(() => new Error('…'))` pour la transmettre au composant.

## Un cas typique : la recherche à la frappe

La recherche pendant la saisie illustre la puissance des opérateurs. Sans précaution, chaque touche déclencherait une requête, et les réponses pourraient arriver dans le désordre.

```angular-ts
import { Component, inject } from '@angular/core';
import { FormControl, ReactiveFormsModule } from '@angular/forms';
import { toSignal } from '@angular/core/rxjs-interop';
import { debounceTime, distinctUntilChanged, switchMap } from 'rxjs';

@Component({
  selector: 'app-recherche',
  imports: [ReactiveFormsModule],
  template: `
    <input [formControl]="champ" placeholder="Rechercher une tâche">
    <ul>
      @for (t of resultats(); track t.id) {
        <li>{{ t.titre }}</li>
      }
    </ul>
  `,
})
export class Recherche {
  private readonly api = inject(TacheApi);
  champ = new FormControl('', { nonNullable: true });

  resultats = toSignal(
    this.champ.valueChanges.pipe(
      debounceTime(300),
      distinctUntilChanged(),
      switchMap((texte) => this.api.rechercher(texte)),
    ),
    { initialValue: [] as Tache[] },
  );
}
```

- `debounceTime(300)` attend 300 ms sans frappe avant de continuer ;
- `distinctUntilChanged()` évite de relancer la même recherche ;
- `switchMap` lance la requête et **annule** la précédente si une nouvelle valeur arrive : on ne reçoit jamais une vieille réponse après une récente.

Le même principe, simulé en TypeScript pur : on ne garde que les valeurs qui restent stables, séparées d'un délai suffisant.

```ts
function dernieresSaisies(saisies: { t: number; texte: string }[], delai: number): string[] {
  const gardees: string[] = [];
  saisies.forEach((s, i) => {
    const suivante = saisies[i + 1];
    if (suivante === undefined || suivante.t - s.t >= delai) {
      gardees.push(s.texte);
    }
  });
  return gardees;
}

const frappes = [
  { t: 0, texte: "r" },
  { t: 100, texte: "re" },
  { t: 200, texte: "rev" },
  { t: 700, texte: "revue" },
];
console.log(dernieresSaisies(frappes, 300));
```

```text
[ 'rev', 'revue' ]
```

Seules les valeurs suivies d'une pause d'au moins 300 ms déclenchent une requête : deux au lieu de quatre. C'est l'idée de `debounceTime`.

## Observables et signaux : `toSignal`

`toSignal` (de `@angular/core/rxjs-interop`) convertit un Observable en **signal** : on l'utilise alors comme n'importe quel autre signal dans le template, sans s'abonner ni se désabonner à la main.

```angular-ts
export class ListeTaches {
  private readonly api = inject(TacheApi);
  taches = toSignal(this.api.lister(), { initialValue: [] as Tache[] });
}
```

```html
@for (t of taches(); track t.id) { <li>{{ t.titre }}</li> }
```

Le signal vaut d'abord `initialValue`, puis la réponse. Sans `initialValue`, il vaut `undefined` tant que rien n'est arrivé. L'abonnement est arrêté automatiquement à la destruction du composant. L'opération inverse, `toObservable(signal)`, existe aussi.

Les versions récentes d'Angular proposent en outre `httpResource` et `resource`, qui exposent directement l'état d'un chargement (valeur, chargement en cours, erreur) sous forme de signaux ; certaines de ces API sont encore marquées expérimentales : vérifiez la documentation de votre version avant de les adopter.

## Se désabonner

Une requête HTTP se termine seule, mais un flux comme `valueChanges` ou un `interval` ne se termine **jamais**. Un abonnement oublié continue à s'exécuter après la destruction du composant : fuite de mémoire et comportements fantômes. Trois solutions :

| Solution | Quand |
|---|---|
| `toSignal(...)` | on veut une valeur à afficher |
| `.pipe(takeUntilDestroyed())` | on s'abonne manuellement dans un contexte d'injection |
| le pipe `async` dans le template | on affiche directement un Observable |

```html
@if (taches$ | async; as liste) {
  <p>{{ liste.length }} tâches</p>
}
```

Le pipe `async` (à importer : `AsyncPipe`) s'abonne et se désabonne automatiquement. Par convention, on suffixe les Observables par `$` : `taches$`.

## Les intercepteurs HTTP

Un **intercepteur** est une fonction qui voit **toutes** les requêtes sortantes et toutes les réponses : idéal pour ajouter un en-tête d'authentification, journaliser, ou traiter les erreurs au même endroit.

```angular-ts
import { HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { AuthService } from './auth.service';

export const authInterceptor: HttpInterceptorFn = (requete, suivant) => {
  const jeton = inject(AuthService).jeton();
  if (!jeton || !requete.url.startsWith('/api')) {
    return suivant(requete);
  }
  const avecJeton = requete.clone({ setHeaders: { Authorization: `Bearer ${jeton}` } });
  return suivant(avecJeton);
};
```

Points essentiels :

- une requête est **immuable** : on en crée une copie modifiée avec `clone` ;
- `suivant(requete)` transmet la requête au maillon suivant ; ne pas l'appeler bloque la requête ;
- on ne joint le jeton qu'aux requêtes destinées à **votre** API (`/api`) : l'envoyer à un autre domaine divulguerait un identifiant.

On enregistre les intercepteurs à l'activation de `HttpClient` :

```angular-ts
provideHttpClient(withFetch(), withInterceptors([authInterceptor, erreurInterceptor]))
```

Un second intercepteur, par exemple, redirige vers la connexion quand le serveur répond 401 :

```angular-ts
export const erreurInterceptor: HttpInterceptorFn = (requete, suivant) => {
  const router = inject(Router);
  return suivant(requete).pipe(
    catchError((erreur: HttpErrorResponse) => {
      if (erreur.status === 401) {
        router.navigate(['/connexion']);
      }
      return throwError(() => erreur);
    }),
  );
};
```

L'erreur est ensuite **relancée** avec `throwError` : le composant qui a fait l'appel peut encore la traiter.

> Où stocker un jeton d'authentification dans le navigateur est un sujet de sécurité à part entière : le stockage local est lisible par tout script de la page. Étudiez les options de votre fournisseur d'authentification (cookies `HttpOnly`, par exemple) avant de choisir.

## À retenir

- Un Observable est un flux de valeurs ; il ne démarre qu'à l'abonnement et s'enchaîne avec `pipe`.
- Opérateurs : `map`, `filter`, `tap`, `catchError`, `debounceTime`, `distinctUntilChanged`, `switchMap`.
- `switchMap` annule la requête précédente : parfait pour la recherche à la frappe.
- `toSignal` (ou `async`, ou `takeUntilDestroyed`) évite les fuites de mémoire.
- Un intercepteur (`HttpInterceptorFn`, `clone`, `suivant`) agit sur toutes les requêtes ; enregistré par `withInterceptors`.

## Exercices

### Exercice 1 — Remplacer en cas d'erreur

Écrivez une méthode `titres()` qui renvoie un `Observable<string[]>` : les titres des tâches reçues de `/api/taches` et, en cas d'erreur, un tableau vide.

```solution-angular-ts
titres(): Observable<string[]> {
  return this.http.get<Tache[]>('/api/taches').pipe(
    map((liste) => liste.map((t) => t.titre)),
    catchError(() => of([] as string[])),
  );
}
```

### Exercice 2 — Un intercepteur de langue

Écrivez un intercepteur qui ajoute l'en-tête `Accept-Language: fr` à toutes les requêtes.

```solution-angular-ts
export const langueInterceptor: HttpInterceptorFn = (requete, suivant) =>
  suivant(requete.clone({ setHeaders: { 'Accept-Language': 'fr' } }));
```

### Exercice 3 — map ou switchMap ?

Dans quels cas utilise-t-on `map`, et dans quels cas `switchMap` ?

```solution-text
map transforme chaque valeur du flux en une autre valeur ordinaire (un nombre, un objet…).
switchMap transforme chaque valeur en un nouvel Observable (par exemple une requête HTTP), s'abonne à lui
et annule celui de la valeur précédente si une nouvelle valeur arrive. On l'utilise pour la recherche à la
frappe, ou quand un paramètre de route détermine la requête à envoyer.
```
"""

M5_L3 = r"""
## L'objectif

Vous allez assembler toute la formation en une application de **gestion de tâches** : liste filtrable, ajout et modification par formulaire réactif, page de détail, synchronisation avec une API, routes protégées par une garde. Chaque étape reprend une notion vue dans les modules précédents ; l'application sera plus durable si vous construisez et testez chaque étape avant de passer à la suivante.

L'API REST est celle de votre choix : nous supposons `GET/POST /api/taches` et `GET/PATCH/DELETE /api/taches/:id`, avec des tâches `{ id, titre, priorite, terminee }`. Pour développer sans serveur, vous pouvez utiliser une fausse API locale.

## Étape 1 : le projet et l'architecture

```bash
ng new gestion-taches
cd gestion-taches
ng generate service taches/tache-api
ng generate service taches/tache-store
ng generate component taches/liste-taches
ng generate component taches/element-tache
ng generate component taches/formulaire-tache
ng generate component taches/detail-tache
```

Organisation visée :

```text
src/app/
├── app.ts, app.config.ts, app.routes.ts
└── taches/
    ├── tache.model.ts        types
    ├── tache-api.ts          appels HTTP
    ├── tache-store.ts        état partagé (signaux)
    ├── liste-taches/         page liste + filtres
    ├── element-tache/        une ligne de la liste
    ├── formulaire-tache/     création et modification
    └── detail-tache/         page de détail
```

Les noms de fichiers générés varient selon la version de la CLI (suffixe `.component` ou non) ; adaptez les chemins d'import.

Le principe d'architecture : l'**API** ne connaît que HTTP, le **store** gère l'état et les erreurs, les **composants** n'affichent que ce que le store expose.

## Étape 2 : les types et la couche API

```angular-ts
// tache.model.ts
export type Priorite = 'basse' | 'normale' | 'haute';

export interface Tache {
  id: number;
  titre: string;
  priorite: Priorite;
  terminee: boolean;
}

export type NouvelleTache = Omit<Tache, 'id'>;
```

```angular-ts
// tache-api.ts
@Injectable({ providedIn: 'root' })
export class TacheApi {
  private readonly http = inject(HttpClient);
  private readonly url = '/api/taches';

  lister(): Observable<Tache[]> {
    return this.http.get<Tache[]>(this.url);
  }
  creer(t: NouvelleTache): Observable<Tache> {
    return this.http.post<Tache>(this.url, t);
  }
  modifier(id: number, changements: Partial<NouvelleTache>): Observable<Tache> {
    return this.http.patch<Tache>(`${this.url}/${id}`, changements);
  }
  supprimer(id: number): Observable<void> {
    return this.http.delete<void>(`${this.url}/${id}`);
  }
}
```

## Étape 3 : le store avec des signaux

Le store regroupe l'état et les trois états d'une requête (chargement, erreur, données). Les filtres sont des signaux, la liste affichée est un `computed`.

```angular-ts
// tache-store.ts
export type Filtre = 'toutes' | 'a-faire' | 'terminees';

@Injectable({ providedIn: 'root' })
export class TacheStore {
  private readonly api = inject(TacheApi);

  private readonly _taches = signal<Tache[]>([]);
  readonly chargement = signal(false);
  readonly erreur = signal<string | null>(null);
  readonly filtre = signal<Filtre>('toutes');

  readonly taches = this._taches.asReadonly();
  readonly visibles = computed(() => {
    switch (this.filtre()) {
      case 'a-faire':
        return this._taches().filter((t) => !t.terminee);
      case 'terminees':
        return this._taches().filter((t) => t.terminee);
      default:
        return this._taches();
    }
  });
  readonly restantes = computed(() => this._taches().filter((t) => !t.terminee).length);

  charger(): void {
    this.chargement.set(true);
    this.erreur.set(null);
    this.api.lister().subscribe({
      next: (liste) => {
        this._taches.set(liste);
        this.chargement.set(false);
      },
      error: () => {
        this.erreur.set('Impossible de charger les tâches.');
        this.chargement.set(false);
      },
    });
  }

  ajouter(nouvelle: NouvelleTache): Observable<Tache> {
    return this.api.creer(nouvelle).pipe(
      tap((creee) => this._taches.update((liste) => [...liste, creee])),
    );
  }

  basculer(tache: Tache): void {
    this.api.modifier(tache.id, { terminee: !tache.terminee }).subscribe((maj) => {
      this._taches.update((liste) => liste.map((t) => (t.id === maj.id ? maj : t)));
    });
  }

  supprimer(id: number): void {
    this.api.supprimer(id).subscribe(() => {
      this._taches.update((liste) => liste.filter((t) => t.id !== id));
    });
  }
}
```

La logique du filtre est une fonction pure : sortons-la pour la tester. C'est aussi ce que ferait un test unitaire du store.

```ts
type Priorite = "basse" | "normale" | "haute";
type Filtre = "toutes" | "a-faire" | "terminees";
interface Tache { id: number; titre: string; priorite: Priorite; terminee: boolean }

function appliquerFiltre(taches: Tache[], filtre: Filtre): Tache[] {
  switch (filtre) {
    case "a-faire":
      return taches.filter((t) => !t.terminee);
    case "terminees":
      return taches.filter((t) => t.terminee);
    default:
      return taches;
  }
}

const donnees: Tache[] = [
  { id: 1, titre: "Maquettes", priorite: "haute", terminee: true },
  { id: 2, titre: "Intégration", priorite: "normale", terminee: false },
  { id: 3, titre: "Recette", priorite: "basse", terminee: false },
];
console.log(appliquerFiltre(donnees, "a-faire").map((t) => t.titre));
console.log(appliquerFiltre(donnees, "terminees").map((t) => t.titre));
console.log(appliquerFiltre(donnees, "toutes").length);
```

```text
[ 'Intégration', 'Recette' ]
[ 'Maquettes' ]
3
```

## Étape 4 : les composants d'affichage

La page liste charge les données à sa création et délègue la ligne à un composant enfant (entrée + sorties, module 2).

```angular-ts
// element-tache.ts
@Component({
  selector: 'app-element-tache',
  imports: [RouterLink],
  template: `
    <li [class.terminee]="tache().terminee">
      <input type="checkbox" [checked]="tache().terminee"
             [attr.aria-label]="'Terminer ' + tache().titre" (change)="basculer.emit(tache())">
      <a [routerLink]="['/taches', tache().id]">{{ tache().titre }}</a>
      <span class="badge" [class]="tache().priorite">{{ tache().priorite }}</span>
      <button type="button" (click)="supprimer.emit(tache().id)">Supprimer</button>
    </li>
  `,
})
export class ElementTache {
  tache = input.required<Tache>();
  basculer = output<Tache>();
  supprimer = output<number>();
}
```

```angular-ts
// liste-taches.ts
@Component({
  selector: 'app-liste-taches',
  imports: [ElementTache, RouterLink],
  template: `
    <h1>Mes tâches ({{ store.restantes() }} à faire)</h1>
    <a routerLink="/taches/nouvelle">Nouvelle tâche</a>

    <div role="group" aria-label="Filtre">
      @for (f of filtres; track f.valeur) {
        <button type="button" [class.actif]="store.filtre() === f.valeur"
                (click)="store.filtre.set(f.valeur)">{{ f.libelle }}</button>
      }
    </div>

    @if (store.chargement()) {
      <p>Chargement…</p>
    } @else if (store.erreur(); as message) {
      <p class="erreur" role="alert">{{ message }}</p>
      <button type="button" (click)="store.charger()">Réessayer</button>
    } @else {
      <ul>
        @for (t of store.visibles(); track t.id) {
          <app-element-tache [tache]="t" (basculer)="store.basculer($event)"
                             (supprimer)="store.supprimer($event)" />
        } @empty {
          <li>Aucune tâche à afficher.</li>
        }
      </ul>
    }
  `,
})
export class ListeTaches {
  protected readonly store = inject(TacheStore);
  protected readonly filtres: { valeur: Filtre; libelle: string }[] = [
    { valeur: 'toutes', libelle: 'Toutes' },
    { valeur: 'a-faire', libelle: 'À faire' },
    { valeur: 'terminees', libelle: 'Terminées' },
  ];

  constructor() {
    this.store.charger();
  }
}
```

Le template d'`ElementTache` place un `<li>` : il doit donc être utilisé dans un `<ul>`, ce que fait la liste. Le bouton « Réessayer » permet de se remettre d'une erreur réseau sans recharger la page.

## Étape 5 : le formulaire de création et de modification

```angular-ts
// formulaire-tache.ts
@Component({
  selector: 'app-formulaire-tache',
  imports: [ReactiveFormsModule],
  template: `
    <h1>Nouvelle tâche</h1>
    <form [formGroup]="formulaire" (ngSubmit)="enregistrer()">
      <label for="titre">Titre</label>
      <input id="titre" formControlName="titre">
      @if (titre.touched && titre.invalid) {
        <p class="erreur">Le titre doit contenir au moins 3 caractères.</p>
      }

      <label for="priorite">Priorité</label>
      <select id="priorite" formControlName="priorite">
        <option value="basse">Basse</option>
        <option value="normale">Normale</option>
        <option value="haute">Haute</option>
      </select>

      <button type="submit" [disabled]="envoiEnCours()">Enregistrer</button>
      @if (erreur()) {
        <p class="erreur" role="alert">{{ erreur() }}</p>
      }
    </form>
  `,
})
export class FormulaireTache {
  private readonly fb = inject(FormBuilder);
  private readonly store = inject(TacheStore);
  private readonly router = inject(Router);

  formulaire = this.fb.nonNullable.group({
    titre: ['', [Validators.required, Validators.minLength(3)]],
    priorite: ['normale' as Priorite],
  });
  envoiEnCours = signal(false);
  erreur = signal<string | null>(null);

  get titre() {
    return this.formulaire.controls.titre;
  }

  aDesModifications(): boolean {
    return this.formulaire.dirty && !this.envoiEnCours();
  }

  enregistrer(): void {
    if (this.formulaire.invalid) {
      this.formulaire.markAllAsTouched();
      return;
    }
    const { titre, priorite } = this.formulaire.getRawValue();
    this.envoiEnCours.set(true);
    this.store.ajouter({ titre: titre.trim(), priorite, terminee: false }).subscribe({
      next: () => {
        this.formulaire.markAsPristine();
        this.router.navigate(['/taches']);
      },
      error: () => {
        this.erreur.set("L'enregistrement a échoué. Réessayez.");
        this.envoiEnCours.set(false);
      },
    });
  }
}
```

Plusieurs notions se combinent ici : validation et `markAllAsTouched` (module 4), signaux pour l'état d'envoi (module 2), injection du `Router` (module 3) et appel HTTP via le store (module 5). Le formulaire est marqué « intact » (`markAsPristine`) avant la navigation, pour que la garde de sortie ne demande pas de confirmation inutile.

## Étape 6 : le détail et le routage

```angular-ts
// detail-tache.ts
@Component({
  selector: 'app-detail-tache',
  imports: [RouterLink],
  template: `
    @if (tache(); as t) {
      <h1>{{ t.titre }}</h1>
      <p>Priorité : {{ t.priorite }} · {{ t.terminee ? 'Terminée' : 'À faire' }}</p>
    } @else {
      <p>Cette tâche n'existe pas.</p>
    }
    <a routerLink="/taches">Retour à la liste</a>
  `,
})
export class DetailTache {
  private readonly store = inject(TacheStore);
  id = input.required<string>();
  tache = computed(() => this.store.taches().find((t) => t.id === Number(this.id())));

  constructor() {
    if (this.store.taches().length === 0) {
      this.store.charger();
    }
  }
}
```

```angular-ts
// app.routes.ts
export const routes: Routes = [
  { path: '', redirectTo: 'taches', pathMatch: 'full' },
  { path: 'taches', component: ListeTaches, title: 'Mes tâches' },
  {
    path: 'taches/nouvelle',
    component: FormulaireTache,
    title: 'Nouvelle tâche',
    canDeactivate: [quitterGuard],
  },
  { path: 'taches/:id', component: DetailTache, title: 'Détail' },
  { path: '**', redirectTo: 'taches' },
];
```

```angular-ts
// app.config.ts
export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes, withComponentInputBinding()),
    provideHttpClient(withFetch()),
  ],
};
```

L'ordre des routes compte : `taches/nouvelle` est déclarée **avant** `taches/:id`, sinon « nouvelle » serait interprétée comme un identifiant. Le composant racine contient une barre de navigation et un `<router-outlet>`. La garde `quitterGuard` (module 3) prévient l'utilisateur d'une perte de données.

## Étape 7 : vérifier et finaliser

Parcourez cette liste avant de considérer le projet terminé :

| Vérification | Comment |
|---|---|
| L'application compile en mode production | `ng build` sans erreur ni avertissement |
| Les trois états sont visibles | chargement, erreur (coupez le serveur), liste vide |
| Le formulaire valide | titre vide ou trop court : message et envoi bloqué |
| Rechargement sur `/taches/2` | la page de détail se charge d'elle-même |
| Adresse inconnue | redirection vers la liste |
| Accessibilité au clavier | tout est atteignable avec Tab ; les cases ont un libellé |
| Aucun secret dans le code | l'API gère l'authentification côté serveur |

Pour aller plus loin, vous pourriez :

- ajouter la **modification** d'une tâche, en pré-remplissant le formulaire avec `patchValue` (module 4) ;
- afficher les tâches **par priorité** avec `@switch` ;
- ajouter une **recherche** avec `debounceTime` et `switchMap` ;
- écrire des **tests unitaires** pour le store (`ng test`) ;
- ajouter une **authentification** avec un intercepteur et une garde `canActivate` ;
- **déployer** le résultat de `ng build` (dossier `dist/`) sur un hébergeur de fichiers statiques, en configurant une redirection vers `index.html` pour que les adresses du routeur fonctionnent au rechargement.

## À retenir

- Séparez les responsabilités : API (HTTP), store (état en signaux), composants (affichage).
- Gérez toujours chargement, erreur et liste vide ; proposez un moyen de réessayer.
- Un composant parent possède les données ; l'enfant reçoit des `input()` et émet des `output()`.
- Ordre des routes : les plus précises avant les paramétrées, le joker en dernier.
- Validez dans le formulaire pour le confort, et revalidez toujours côté serveur.
"""

QUIZ_M3 = [
    ("single", "Que signifie providedIn: 'root' dans @Injectable ?", None,
     ["Le service est recréé à chaque injection", "Une instance unique est disponible dans toute l'application",
      "Le service n'est utilisable que dans le composant racine", "Le service est chargé à la compilation seulement"], [1],
     "providedIn: 'root' enregistre le service au niveau de l'application : une seule instance (singleton) est créée à la première demande et partagée partout."),
    ("single", "Comment un composant moderne obtient-il un service TacheService ?", None,
     ["const s = new TacheService()", "const s = inject(TacheService)", "const s = import(TacheService)", "const s = signal(TacheService)"], [1],
     "inject() demande le service à Angular, qui fournit l'instance partagée. new créerait une instance isolée, sans les dépendances du service."),
    ("multiple", "Quels avantages apporte un signal privé exposé avec asReadonly() dans un service ?", None,
     ["Les composants ne peuvent pas modifier l'état directement", "Toutes les modifications passent par les méthodes du service",
      "Le signal devient automatiquement un Observable", "L'état reste lisible par les composants"], [0, 1, 3],
     "asReadonly() permet la lecture partout mais interdit set et update depuis l'extérieur ; l'état est donc modifié à un seul endroit. Cela ne le transforme pas en Observable."),
    ("single", "Que fait routerLink par rapport à un href classique ?", None,
     ["Il recharge toute la page plus vite", "Il demande au routeur de changer d'écran sans recharger l'application",
      "Il ouvre un nouvel onglet", "Il ne fonctionne que pour les liens externes"], [1],
     "routerLink délègue la navigation au routeur Angular : seul le composant affiché change, sans rechargement complet de la page."),
    ("single", "Où place-t-on la route joker { path: '**' } ?", None,
     ["En première position", "En dernier, car le routeur retient la première route qui correspond", "N'importe où, l'ordre est sans effet", "Dans app.config.ts"], [1],
     "Le routeur prend la première route correspondante : un joker placé trop tôt intercepterait toutes les adresses."),
    ("single", "Quel est le type de la valeur d'un paramètre de route comme :id ?", None,
     ["number", "string", "boolean", "Date"], [1],
     "Les paramètres d'URL sont toujours des chaînes : il faut les convertir, par exemple avec Number(id)."),
    ("single", "À quoi sert loadComponent avec import() ?", None,
     ["À précharger tous les composants", "À charger le code d'une route seulement lorsqu'on la visite", "À remplacer le template d'un composant", "À créer un service"], [1],
     "Le chargement différé crée un fichier séparé pour la route et ne le télécharge qu'à la première visite, ce qui allège le chargement initial."),
    ("single", "Que peut renvoyer une garde CanActivateFn pour rediriger l'utilisateur ?", None,
     ["Une chaîne de caractères", "Un UrlTree, par exemple router.createUrlTree(['/connexion'])", "Un composant", "undefined"], [1],
     "Une garde renvoie true, false ou un UrlTree ; ce dernier redirige la navigation vers une autre adresse."),
    ("true_false", "Une garde de route suffit à protéger les données d'une API d'administration.", None,
     ["Vrai", "Faux"], [1],
     "La garde s'exécute dans le navigateur et se contourne facilement : le serveur doit vérifier les droits à chaque requête."),
    ("single", "Pourquoi déclarer la route taches/nouvelle avant taches/:id ?", None,
     ["Par simple convention de style", "Sinon « nouvelle » serait interprétée comme la valeur du paramètre :id", "Parce que les paramètres sont interdits en premier", "Pour accélérer la compilation"], [1],
     "Le routeur retient la première route qui correspond : taches/:id acceptant n'importe quel texte, la route précise doit passer avant."),
]

QUIZ_M4 = [
    ("single", "Quel module faut-il importer pour utiliser [formGroup] et formControlName ?", None,
     ["FormsModule", "ReactiveFormsModule", "HttpClientModule", "RouterModule"], [1],
     "[formGroup], formControlName et FormBuilder relèvent des formulaires réactifs, fournis par ReactiveFormsModule. FormsModule sert à ngModel."),
    ("single", "Que représente un FormGroup ?", None,
     ["Un seul champ", "Un ensemble de contrôles regroupés sous des noms", "Une règle de validation", "Une route"], [1],
     "Un FormGroup regroupe plusieurs FormControl (ou groupes, ou tableaux) : c'est le formulaire entier ou l'une de ses parties."),
    ("single", "Que fait l'option nonNullable: true sur un FormControl ?", None,
     ["Rend le champ obligatoire", "reset() revient à la valeur initiale et le type reste non nul", "Désactive le champ", "Supprime la validation"], [1],
     "Sans l'option, reset() remet le contrôle à null et son type devient string | null ; avec elle, il revient à la valeur initiale."),
    ("single", "Quelle méthode permet de ne modifier que certains champs d'un formulaire ?", None,
     ["setValue", "patchValue", "reset", "getRawValue"], [1],
     "patchValue accepte un sous-ensemble des champs ; setValue exige une valeur pour chaque contrôle et signale une erreur s'il en manque."),
    ("multiple", "Quelles clés d'erreur correspondent à des validateurs intégrés ?", None,
     ["required (Validators.required)", "minlength (Validators.minLength)", "email (Validators.email)", "obligatoire (Validators.required)"], [0, 1, 2],
     "Les clés d'erreur sont required, minlength, maxlength, min, max, email et pattern, en minuscules. « obligatoire » n'existe pas."),
    ("single", "Quand est-il recommandé d'afficher un message d'erreur sous un champ ?", None,
     ["Dès l'ouverture du formulaire", "Quand le champ est invalide et a été touché (ou le formulaire soumis)", "Jamais : le navigateur s'en charge", "Seulement après l'envoi au serveur"], [1],
     "Afficher les erreurs avant toute interaction est agressif ; on attend le focus perdu (touched) ou la tentative d'envoi, avec markAllAsTouched()."),
    ("single", "Que doit renvoyer un validateur personnalisé quand la valeur est valide ?", None,
     ["true", "null", "un objet vide {}", "undefined seulement"], [1],
     "Un validateur renvoie null si tout va bien, ou un objet ValidationErrors décrivant l'erreur."),
    ("single", "Où place-t-on un validateur qui compare deux champs (mot de passe et confirmation) ?", None,
     ["Sur le premier champ seulement", "Sur le FormGroup qui contient les deux champs", "Dans le template", "Dans app.routes.ts"], [1],
     "Une règle portant sur plusieurs champs se place sur le groupe, qui peut lire les deux contrôles ; l'erreur est portée par le groupe."),
    ("single", "Quelle structure gère une liste de champs de taille variable ?", None,
     ["FormControl", "FormArray", "FormRecord uniquement", "Validators"], [1],
     "FormArray contient un nombre variable de contrôles repérés par leur position, avec push, removeAt, insert et clear."),
    ("true_false", "Un champ désactivé avec disable() figure dans formulaire.value.", None,
     ["Vrai", "Faux"], [1],
     "Un contrôle désactivé est exclu de value et de la validation ; getRawValue() permet de récupérer toutes les valeurs, y compris les siennes."),
]

QUIZ_M5 = [
    ("single", "Comment active-t-on HttpClient dans une application à composants autonomes ?", None,
     ["Avec provideHttpClient() dans app.config.ts", "En important HttpClient dans chaque template", "Avec ng add http", "Il est toujours actif"], [0],
     "provideHttpClient() dans les fournisseurs de app.config.ts rend HttpClient injectable. Les anciens projets importaient HttpClientModule."),
    ("single", "À quel moment une requête http.get() est-elle envoyée ?", None,
     ["À l'appel de get()", "Quand on s'abonne à l'Observable retourné", "À la compilation", "Au prochain changement de route"], [1],
     "Un Observable HTTP est « froid » : rien ne part tant qu'on ne s'abonne pas (subscribe, toSignal, pipe async)."),
    ("single", "Quelle méthode HTTP sert habituellement à créer une ressource ?", None,
     ["GET", "POST", "DELETE", "HEAD"], [1],
     "POST envoie un corps de requête pour créer une ressource ; GET lit, PATCH ou PUT modifient, DELETE supprime."),
    ("single", "Que garantit get<Tache[]>(url) sur le contenu de la réponse ?", None,
     ["Le serveur est obligé de renvoyer des Tache", "Rien : c'est une indication de type pour le compilateur, pas une vérification à l'exécution",
      "Angular valide chaque champ", "La réponse est convertie en classe Tache"], [1],
     "Le type générique ne fait que guider TypeScript ; si le serveur renvoie autre chose, rien n'est détecté. Il faut valider les données peu fiables."),
    ("multiple", "Quels états une page qui charge des données doit-elle gérer ?", None,
     ["Le chargement en cours", "L'erreur", "La liste vide", "Le mode hors ligne obligatoire"], [0, 1, 2],
     "Chargement, erreur et absence de données sont les cas à prévoir ; sans eux, la page semble figée ou cassée dès que le réseau ralentit."),
    ("single", "Quel opérateur annule la requête précédente quand une nouvelle valeur arrive ?", None,
     ["map", "tap", "switchMap", "filter"], [2],
     "switchMap passe au nouvel Observable et annule le précédent : idéal pour la recherche à la frappe, où seule la dernière réponse compte."),
    ("single", "Que fait debounceTime(300) dans une recherche à la frappe ?", None,
     ["Retarde toutes les valeurs de 300 ms sans rien supprimer", "N'émet une valeur qu'après 300 ms sans nouvelle saisie", "Limite à 300 résultats", "Annule la requête après 300 ms"], [1],
     "debounceTime attend une pause dans le flux : les saisies rapprochées sont ignorées et seule la dernière est transmise, ce qui réduit les requêtes."),
    ("single", "Comment éviter une fuite de mémoire avec un Observable qui ne se termine jamais ?", None,
     ["Ne rien faire, Angular nettoie tout", "Utiliser toSignal, le pipe async ou takeUntilDestroyed", "Appeler ngOnInit", "Utiliser var au lieu de const"], [1],
     "Ces trois mécanismes arrêtent l'abonnement à la destruction du composant. Un abonnement oublié continue de s'exécuter inutilement."),
    ("single", "Pourquoi utilise-t-on requete.clone({ ... }) dans un intercepteur ?", None,
     ["Pour accélérer la requête", "Parce qu'une requête est immuable : on en crée une copie modifiée", "Pour annuler la requête", "Pour changer la méthode en GET"], [1],
     "Les requêtes HttpRequest sont immuables ; clone renvoie une copie avec les en-têtes ou le corps modifiés, transmise à suivant()."),
    ("true_false", "Un intercepteur d'authentification doit joindre le jeton à toutes les requêtes, y compris vers d'autres domaines.", None,
     ["Vrai", "Faux"], [1],
     "Envoyer le jeton à un domaine tiers divulguerait un identifiant : on ne le joint qu'aux requêtes destinées à sa propre API."),
]
