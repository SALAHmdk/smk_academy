"""Contenu de la formation « Angular » (SMK Academy).

Blocs ```angular-ts pour le code Angular (composants, services, routes : non exécutés, Angular n'étant pas
installé dans l'environnement de contrôle), ```html pour les templates (vérifiés par check_web_course.mjs),
```ts pour des fonctions TypeScript autonomes, exécutées par scripts/check_code_blocks.py et comparées au
bloc ```text qui les suit. Corrections : ```solution-angular-ts, ```solution-html, ```solution-ts, ```solution-text.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("angular_m3_m5", _Path(__file__).with_name("angular_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "angular",
    "title": "Angular",
    "subtitle": "Le framework complet pour les applications web.",
    "description": (
        "Angular est un framework complet, écrit en TypeScript, pour construire des applications web riches : "
        "composants, routage, formulaires et communication avec une API sont fournis d'origine. Cette formation "
        "suit l'approche moderne du framework : composants autonomes, signaux, nouvelle syntaxe de contrôle "
        "(@if, @for), injection de dépendances, formulaires réactifs et HttpClient. Chaque leçon propose des "
        "exemples commentés et des exercices corrigés, chaque module un quiz noté sur 20, et la formation se "
        "termine par une application complète de gestion de tâches."
    ),
    "category": "Développement web",
    "category_slug": "developpement-web",
    "topic": "Angular",
    "cover_label": "Ng",
    "level": "intermediaire",
    "duration_minutes": 780,
    "objectives": [
        "Créer composants et services",
        "Utiliser le routage et les formulaires",
        "Communiquer avec une API",
    ],
    "prerequisites": ["TypeScript"],
    "status": "published",
    "is_premium": False,
    "position": 23,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas avec Angular
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce qu'Angular ?

**Angular** est un *framework* (cadre de travail) open source, maintenu par Google, pour construire des **applications web monopages** (*single-page applications*, SPA) : le navigateur charge l'application une fois, puis seules les données et les portions d'écran nécessaires changent, sans rechargement complet de la page.

On dit d'Angular que c'est un framework **complet** (on parle aussi de framework « batteries incluses ») : là où d'autres solutions vous laissent choisir une bibliothèque pour chaque besoin, Angular fournit d'origine un ensemble cohérent d'outils.

| Besoin | Ce qu'Angular fournit |
|---|---|
| Découper l'interface | les **composants** |
| Partager de la logique | les **services** et l'**injection de dépendances** |
| Naviguer entre les écrans | le **routeur** (`@angular/router`) |
| Saisir des données | les **formulaires** (`@angular/forms`) |
| Appeler une API | **HttpClient** (`@angular/common/http`) |
| Créer, lancer, compiler le projet | l'outil en ligne de commande **Angular CLI** |

> Ne confondez pas **Angular** et **AngularJS**. AngularJS est l'ancien framework, aujourd'hui abandonné ; Angular en est une réécriture complète, avec une architecture différente. Les tutoriels qui parlent de `$scope` ou de `ng-controller` concernent AngularJS.

## Une approche moderne

Angular publie régulièrement de nouvelles versions majeures, et sa manière d'écrire le code a beaucoup évolué ces dernières années. Cette formation suit l'approche **moderne**, recommandée aujourd'hui :

- des **composants autonomes** (*standalone*), sans les anciens `NgModule` ;
- les **signaux** pour gérer l'état et la mise à jour de l'affichage ;
- la **syntaxe de contrôle** `@if`, `@for`, `@switch` dans les templates ;
- la fonction `inject()` pour l'injection de dépendances.

Les détails (noms de fichiers générés, options par défaut, API encore expérimentales) changent d'une version à l'autre : en cas de doute, la documentation officielle (angular.dev) fait référence. Vous rencontrerez aussi du code plus ancien ; nous signalerons à chaque fois l'équivalent historique pour que vous sachiez le lire.

## Les rappels TypeScript indispensables

Angular s'écrit en **TypeScript**, JavaScript enrichi de types vérifiés à la compilation. Voici les notions que nous utiliserons en permanence : interfaces, types union, classes et génériques.

```ts
interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
  priorite: "basse" | "normale" | "haute";
}

class Registre<T> {
  private elements: T[] = [];

  ajouter(element: T): void {
    this.elements.push(element);
  }

  get taille(): number {
    return this.elements.length;
  }
}

const registre = new Registre<Tache>();
registre.ajouter({ id: 1, titre: "Lire la documentation", terminee: false, priorite: "haute" });
registre.ajouter({ id: 2, titre: "Installer Node.js", terminee: true, priorite: "normale" });
console.log(`Tâches enregistrées : ${registre.taille}`);
```

```text
Tâches enregistrées : 2
```

- `interface` décrit la **forme** d'un objet ; le compilateur refuse un objet incomplet ;
- `"basse" | "normale" | "haute"` est un **type union** : seules ces trois chaînes sont acceptées ;
- `Registre<T>` est une classe **générique** : `T` sera remplacé par un type réel (`Tache` ici) ;
- `private` interdit l'accès à `elements` depuis l'extérieur de la classe.

Angular ajoute une notion moins courante en TypeScript : les **décorateurs**, ces annotations commençant par `@` (comme `@Component`) placées au-dessus d'une classe. Un décorateur attache des **métadonnées** à la classe ; Angular les lit pour savoir comment l'utiliser. Vous n'aurez pas à en écrire vous-même.

## Installer Angular CLI

Il vous faut **Node.js** (une version LTS, c'est-à-dire à support long, récente) et son gestionnaire de paquets **npm**. On installe ensuite l'outil en ligne de commande :

```bash
npm install -g @angular/cli
ng version
```

La commande `ng` est désormais disponible. Créez un projet et lancez-le :

```bash
ng new gestion-taches
cd gestion-taches
ng serve
```

`ng new` pose quelques questions (format des feuilles de style, rendu côté serveur…) : les réponses par défaut conviennent pour cette formation. `ng serve` compile l'application et démarre un **serveur de développement**, par défaut sur `http://localhost:4200`. À chaque enregistrement d'un fichier, la page se met à jour automatiquement.

## La structure d'un projet

| Fichier ou dossier | Rôle |
|---|---|
| `src/index.html` | la seule page HTML ; elle contient la balise du composant racine (`<app-root>`) |
| `src/main.ts` | le point d'entrée : il démarre l'application |
| `src/styles.css` | les styles globaux |
| `src/app/` | votre code : composant racine, configuration, routes |
| `src/app/app.config.ts` | la configuration de l'application (routeur, HttpClient…) |
| `src/app/app.routes.ts` | la liste des routes |
| `angular.json` | la configuration de la CLI (compilation, serveur, tests) |
| `package.json` | les dépendances npm et les scripts |

Selon la version de la CLI, le composant racine s'appelle `app.ts` (classe `App`) ou `app.component.ts` (classe `AppComponent`) : le principe est identique. Nous utiliserons la première convention, plus récente.

## Le démarrage de l'application

Le fichier `main.ts` est très court :

```angular-ts
import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/app.config';
import { App } from './app/app';

bootstrapApplication(App, appConfig).catch((err) => console.error(err));
```

`bootstrapApplication` crée le composant racine `App` et l'affiche à la place de la balise `<app-root>` de `index.html`. Le second argument, `appConfig`, liste les **fournisseurs** (*providers*) dont l'application a besoin :

```angular-ts
import { ApplicationConfig } from '@angular/core';
import { provideRouter } from '@angular/router';
import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [provideRouter(routes)],
};
```

Le fichier généré par la CLI peut contenir d'autres fournisseurs selon la version et les options choisies : conservez-les.

## Les commandes de la CLI

| Commande | Effet |
|---|---|
| `ng serve` | serveur de développement avec rechargement automatique |
| `ng generate component taches` (ou `ng g c taches`) | crée un composant (TypeScript, template, styles, test) |
| `ng generate service taches` (ou `ng g s taches`) | crée un service |
| `ng build` | compile une version optimisée pour la production, dans `dist/` |
| `ng test` | lance les tests unitaires |

> Prenez l'habitude de générer les fichiers avec `ng generate` : la CLI respecte les conventions de nommage et crée le fichier de test associé.

## À retenir

- Angular est un framework complet : composants, routeur, formulaires, HTTP et CLI sont fournis.
- Angular n'est pas AngularJS, son ancêtre abandonné.
- Le code s'écrit en TypeScript ; les décorateurs (`@Component`…) ajoutent des métadonnées aux classes.
- `ng new`, `ng serve`, `ng generate`, `ng build` : les commandes du quotidien.
- `main.ts` démarre l'application avec `bootstrapApplication(App, appConfig)`.

## Exercices

### Exercice 1 — Une interface et une fonction

Déclarez une interface `Formation` (`titre` : texte, `duree` : nombre de minutes, `niveau` : `"debutant"` ou `"intermediaire"`), puis une fonction `resumer` qui renvoie `Angular (intermediaire) : 13 h`. La durée est convertie en heures entières.

```solution-ts
interface Formation {
  titre: string;
  duree: number;
  niveau: "debutant" | "intermediaire";
}

function resumer(f: Formation): string {
  return `${f.titre} (${f.niveau}) : ${Math.floor(f.duree / 60)} h`;
}

console.log(resumer({ titre: "Angular", duree: 780, niveau: "intermediaire" }));
```

```text
Angular (intermediaire) : 13 h
```

### Exercice 2 — Qui fait quoi ?

Associez chaque fichier à son rôle : `index.html`, `main.ts`, `app.config.ts`, `angular.json`.

```solution-text
index.html    : la page HTML unique, qui contient la balise <app-root>.
main.ts       : le point d'entrée, qui démarre l'application avec bootstrapApplication.
app.config.ts : la configuration de l'application (fournisseurs : routeur, HttpClient…).
angular.json  : la configuration de la CLI (compilation, serveur de développement, tests).
```

### Exercice 3 — Les bonnes commandes

Écrivez les commandes pour : créer un projet `agenda`, y entrer, générer un composant `calendrier`, puis lancer le serveur de développement.

```solution-bash
ng new agenda
cd agenda
ng generate component calendrier
ng serve
```
"""

M1_L2 = r"""
## Qu'est-ce qu'un composant ?

Une application Angular est un **arbre de composants**. Chaque composant gère une portion de l'écran : un en-tête, une liste, une carte, un bouton… Il réunit trois éléments :

1. une **classe TypeScript**, qui contient les données et les actions ;
2. un **template** (gabarit HTML), qui décrit l'affichage ;
3. des **styles** CSS, qui ne s'appliquent qu'à ce composant.

Le décorateur `@Component` relie ces trois éléments.

## Un premier composant

```angular-ts
import { Component } from '@angular/core';

@Component({
  selector: 'app-carte-tache',
  template: `
    <article class="carte">
      <h2>{{ titre }}</h2>
      <p>Priorité : {{ priorite }}</p>
    </article>
  `,
  styles: [`
    .carte { border: 1px solid #ccc; border-radius: 8px; padding: 1rem; }
  `],
})
export class CarteTache {
  titre = 'Préparer la réunion';
  priorite = 'haute';
}
```

Détaillons les métadonnées :

| Propriété | Rôle |
|---|---|
| `selector` | le nom de la balise qui affichera le composant : `<app-carte-tache>` |
| `template` | le HTML du composant (ou `templateUrl` pour un fichier séparé) |
| `styles` | le CSS du composant (ou `styleUrl` pour un fichier séparé) |
| `imports` | les autres composants, directives et pipes utilisés dans le template |

La syntaxe `{{ titre }}` est une **interpolation** : Angular remplace l'expression par la valeur de la propriété `titre` de la classe. Le préfixe `app-` du sélecteur est une convention qui évite les collisions avec les balises HTML standard.

## Fichiers séparés

Pour un composant de plus de quelques lignes, on sépare le template et les styles. C'est ce que produit `ng generate component carte-tache` :

```text
carte-tache/
├── carte-tache.ts        la classe et le décorateur
├── carte-tache.html      le template
├── carte-tache.css       les styles
└── carte-tache.spec.ts   le test unitaire
```

```angular-ts
@Component({
  selector: 'app-carte-tache',
  templateUrl: './carte-tache.html',
  styleUrl: './carte-tache.css',
})
export class CarteTache {
  titre = 'Préparer la réunion';
  priorite = 'haute';
}
```

Selon la version de la CLI, les fichiers peuvent porter le suffixe `.component` (`carte-tache.component.ts`) et la classe le suffixe `Component` (`CarteTacheComponent`). Dans d'anciens projets, vous verrez aussi `styleUrls` (au pluriel, avec un tableau).

## Utiliser un composant dans un autre

Pour afficher `CarteTache` dans le composant racine, il faut **l'importer** dans le tableau `imports`, puis utiliser sa balise :

```angular-ts
import { Component } from '@angular/core';
import { CarteTache } from './carte-tache/carte-tache';

@Component({
  selector: 'app-root',
  imports: [CarteTache],
  template: `
    <h1>Mes tâches</h1>
    <app-carte-tache></app-carte-tache>
    <app-carte-tache></app-carte-tache>
  `,
})
export class App {}
```

Chaque balise crée une **instance** distincte du composant. Si vous oubliez l'import, la compilation échoue avec un message du type `'app-carte-tache' is not a known element` : c'est l'erreur la plus fréquente chez les débutants.

## Les composants autonomes

Un composant qui déclare lui-même ses dépendances dans `imports` est dit **autonome** (*standalone*). Dans les versions récentes d'Angular, c'est le comportement par défaut. Dans un code plus ancien, vous rencontrerez :

- l'option `standalone: true` écrite explicitement dans `@Component` ;
- ou des **NgModule** (classes décorées par `@NgModule`) qui déclaraient des groupes de composants.

Les NgModule fonctionnent toujours, mais les composants autonomes sont plus simples : chaque composant indique clairement ce dont il a besoin.

## Ajouter une action

Une méthode de la classe peut être appelée depuis le template, par exemple au clic sur un bouton grâce à la syntaxe `(click)` (détaillée dans la leçon suivante) :

```angular-ts
@Component({
  selector: 'app-carte-tache',
  template: `
    <h2>{{ titre }}</h2>
    <p>{{ terminee ? 'Terminée' : 'À faire' }}</p>
    <button type="button" (click)="basculer()">Changer l'état</button>
  `,
})
export class CarteTache {
  titre = 'Préparer la réunion';
  terminee = false;

  basculer(): void {
    this.terminee = !this.terminee;
  }
}
```

Au clic, la méthode modifie la propriété et Angular met l'affichage à jour. Dans le module 2, nous remplacerons ces propriétés simples par des **signaux**, qui indiquent précisément à Angular ce qui a changé.

## L'encapsulation des styles

Par défaut, les styles d'un composant ne s'appliquent **qu'à son propre template** : une règle `h2 { color: navy; }` dans `CarteTache` ne modifie pas les autres `h2` de la page. Angular obtient ce résultat en ajoutant automatiquement des attributs uniques aux éléments. Les styles communs à toute l'application vont dans `src/styles.css`.

## Le cycle de vie

Angular crée, met à jour puis détruit les composants. Il appelle au passage des méthodes particulières, dites **hooks de cycle de vie** :

| Méthode | Moment |
|---|---|
| `constructor` | création de la classe (évitez d'y placer une logique lourde) |
| `ngOnInit` | une fois, après l'initialisation des entrées du composant |
| `ngOnDestroy` | juste avant la destruction (nettoyage : minuteries, abonnements) |

```angular-ts
import { Component, OnDestroy, OnInit } from '@angular/core';

@Component({ selector: 'app-horloge', template: `<p>{{ heure }}</p>` })
export class Horloge implements OnInit, OnDestroy {
  heure = new Date().toLocaleTimeString('fr-FR');
  private minuterie?: ReturnType<typeof setInterval>;

  ngOnInit(): void {
    this.minuterie = setInterval(() => {
      this.heure = new Date().toLocaleTimeString('fr-FR');
    }, 1000);
  }

  ngOnDestroy(): void {
    clearInterval(this.minuterie);
  }
}
```

> Sans `clearInterval` dans `ngOnDestroy`, la minuterie continuerait à tourner après la disparition du composant : c'est une **fuite de mémoire** classique.

## À retenir

- Un composant = une classe + `@Component` (sélecteur, template, styles, imports).
- `{{ expression }}` affiche une valeur de la classe dans le template.
- Pour utiliser un composant, ajoutez sa classe dans `imports` puis sa balise dans le template.
- Les composants autonomes sont la norme ; `standalone: true` et `@NgModule` appartiennent au code plus ancien.
- Les styles d'un composant sont isolés ; `ngOnInit` et `ngOnDestroy` encadrent sa vie.

## Exercices

### Exercice 1 — Un composant profil

Créez un composant `Profil` (sélecteur `app-profil`) qui affiche le prénom `Amina` dans un titre et la ville `Lyon` dans un paragraphe, avec deux propriétés de classe.

```solution-angular-ts
import { Component } from '@angular/core';

@Component({
  selector: 'app-profil',
  template: `
    <h2>{{ prenom }}</h2>
    <p>Ville : {{ ville }}</p>
  `,
})
export class Profil {
  prenom = 'Amina';
  ville = 'Lyon';
}
```

### Exercice 2 — Trouvez l'erreur

Le composant racine affiche `<app-profil></app-profil>` mais la compilation signale `'app-profil' is not a known element`. Que manque-t-il ?

```solution-text
Le composant Profil n'est pas déclaré dans le tableau imports du composant racine.
Il faut l'importer en TypeScript (import { Profil } from './profil/profil';)
puis l'ajouter dans @Component : imports: [Profil].
```

### Exercice 3 — Un compteur de clics

Écrivez un composant `Compteur` qui affiche `Clics : 0` et un bouton `+1` qui augmente le nombre.

```solution-angular-ts
import { Component } from '@angular/core';

@Component({
  selector: 'app-compteur',
  template: `
    <p>Clics : {{ clics }}</p>
    <button type="button" (click)="incrementer()">+1</button>
  `,
})
export class Compteur {
  clics = 0;

  incrementer(): void {
    this.clics++;
  }
}
```
"""

M1_L3 = r"""
## Relier la classe et le template

Le template n'est pas du HTML figé : il est relié à la classe par des **liaisons de données** (*data binding*). Il en existe quatre formes principales.

| Syntaxe | Sens | Exemple |
|---|---|---|
| `{{ expr }}` | classe → texte affiché | `{{ titre }}` |
| `[propriete]="expr"` | classe → propriété d'un élément | `[disabled]="enCours"` |
| `(evenement)="instruction"` | élément → classe | `(click)="valider()"` |
| `[(ngModel)]="propriete"` | dans les deux sens | `[(ngModel)]="recherche"` |

## L'interpolation

Entre `{{ }}`, on écrit une **expression** : une propriété, un calcul, un appel de méthode, un ternaire.

```html
<h2>{{ titre }}</h2>
<p>{{ terminees }} tâche(s) terminée(s) sur {{ total }}</p>
<p>Progression : {{ total > 0 ? (terminees / total) * 100 : 0 }} %</p>
<p>{{ titre.toUpperCase() }}</p>
```

Les expressions de template restent volontairement simples : pas d'affectation avec `=`, pas de `new`, pas de boucle. Dès qu'un calcul devient long, placez-le dans la classe.

> L'interpolation **échappe** le HTML : si `titre` vaut `<b>Urgent</b>`, la page affiche les balises comme du texte au lieu de les interpréter. C'est une protection contre l'injection de code (attaques XSS).

## La liaison de propriété

Les crochets relient une **propriété DOM** d'un élément à une expression :

```html
<img [src]="photoUrl" [alt]="description">
<button type="button" [disabled]="enregistrementEnCours">Enregistrer</button>
<input [value]="titre">
```

Sans crochets, `disabled="enregistrementEnCours"` passerait la **chaîne** `"enregistrementEnCours"`, et non la valeur de la propriété. Pour un attribut HTML qui n'a pas de propriété DOM correspondante (comme les attributs `aria-*`), on utilise le préfixe `attr.` :

```html
<button type="button" [attr.aria-label]="'Supprimer ' + titre">×</button>
```

## Classes et styles

Deux formes très utilisées permettent d'ajouter une classe CSS ou un style selon une condition :

```html
<li [class.terminee]="estTerminee" [class.urgente]="priorite === 'haute'">
  {{ titre }}
</li>
<div class="barre" [style.width.%]="progression"></div>
```

- `[class.terminee]="condition"` ajoute la classe `terminee` si la condition est vraie, la retire sinon ;
- `[style.width.%]="progression"` fixe la largeur en pourcentage (l'unité est indiquée après le nom du style).

## La liaison d'événement

Les parenthèses écoutent un **événement** du DOM et exécutent une instruction :

```html
<button type="button" (click)="supprimer()">Supprimer</button>
<input (keyup.enter)="ajouter()">
<input (input)="mettreAJour($event)">
```

- `(click)` réagit au clic ;
- `(keyup.enter)` ne réagit qu'à la touche Entrée : Angular propose ce raccourci pour les touches du clavier ;
- `$event` est l'objet événement transmis par le navigateur.

Pour lire la valeur d'un champ, une **variable de référence de template** est souvent plus simple : `#champ` donne accès à l'élément dans tout le template.

```html
<input #champ placeholder="Nouvelle tâche" (keyup.enter)="ajouter(champ.value); champ.value = ''">
<button type="button" (click)="ajouter(champ.value)">Ajouter</button>
```

Dans une liaison d'événement, l'affectation `champ.value = ''` est autorisée : elle vide le champ après l'ajout.

## Les pipes : formater l'affichage

Un **pipe** transforme une valeur au moment de l'afficher, avec la barre verticale `|`. Les paramètres suivent un deux-points.

```html
<p>{{ titre | uppercase }}</p>
<p>Échéance : {{ echeance | date: 'dd/MM/yyyy' }}</p>
<p>Budget : {{ budget | currency: 'EUR' }}</p>
<p>Avancement : {{ ratio | percent }}</p>
```

| Pipe | Exemple de résultat |
|---|---|
| `uppercase`, `lowercase`, `titlecase` | changement de casse |
| `date` | une date mise en forme |
| `currency` | un montant avec sa devise |
| `percent` | `0.25` devient `25%` |
| `json` | l'objet affiché en JSON (pratique pour déboguer) |

Avec les composants autonomes, chaque pipe utilisé doit figurer dans `imports` :

```angular-ts
import { Component } from '@angular/core';
import { CurrencyPipe, DatePipe, UpperCasePipe } from '@angular/common';

@Component({
  selector: 'app-resume',
  imports: [CurrencyPipe, DatePipe, UpperCasePipe],
  template: `
    <h2>{{ titre | uppercase }}</h2>
    <p>{{ echeance | date: 'dd/MM/yyyy' }} · {{ budget | currency: 'EUR' }}</p>
  `,
})
export class Resume {
  titre = 'Refonte du site';
  echeance = new Date(2026, 0, 15);
  budget = 1500;
}
```

Par défaut, les formats suivent les conventions anglo-américaines (`€1,500.00`). Pour les conventions françaises (`1 500,00 €`), enregistrez les données de la langue et déclarez la locale dans `app.config.ts` :

```angular-ts
import { ApplicationConfig, LOCALE_ID } from '@angular/core';
import { registerLocaleData } from '@angular/common';
import localeFr from '@angular/common/locales/fr';

registerLocaleData(localeFr);

export const appConfig: ApplicationConfig = {
  providers: [{ provide: LOCALE_ID, useValue: 'fr-FR' }],
};
```

## La liaison bidirectionnelle

`[(ngModel)]` combine une liaison de propriété et une liaison d'événement : le champ affiche la propriété, et toute saisie la met à jour. Cette syntaxe, surnommée « banane dans une boîte » à cause de la forme `[( )]`, nécessite d'importer `FormsModule` depuis `@angular/forms`. Nous lui préférerons les **formulaires réactifs** (module 4) pour les vrais formulaires, mais elle reste pratique pour un simple champ de recherche.

## Mettre la logique dans la classe

Un template lisible appelle des méthodes ou des propriétés bien nommées plutôt que de longues expressions. Mieux : une logique « pure » (sans dépendance à Angular) peut être écrite dans une fonction séparée et testée seule.

```ts
function progression(terminees: number, total: number): number {
  if (total === 0) return 0;
  return Math.round((terminees / total) * 100);
}

console.log(progression(3, 8));
console.log(progression(0, 0));
console.log(progression(5, 5));
```

```text
38
0
100
```

Le template se contente alors de `[style.width.%]="progression(terminees, total)"` (après avoir rendu la fonction accessible depuis la classe).

## À retenir

- `{{ }}` affiche, `[ ]` lie une propriété, `( )` écoute un événement, `[( )]` fait les deux.
- `[class.nom]` et `[style.prop]` appliquent classes et styles selon une condition.
- `#ref` donne accès à un élément du template ; `(keyup.enter)` réagit à la touche Entrée.
- Les pipes (`date`, `currency`, `uppercase`…) formatent l'affichage et s'importent dans `imports`.
- L'interpolation échappe le HTML ; la logique complexe va dans la classe.

## Exercices

### Exercice 1 — Bouton conditionnel

Écrivez le template d'un bouton « Envoyer », désactivé quand la propriété `message` est vide, qui appelle `envoyer()` au clic.

```solution-html
<button type="button" [disabled]="message === ''" (click)="envoyer()">Envoyer</button>
```

### Exercice 2 — Classe conditionnelle

Une tâche affiche son titre dans un `<span>`. Ajoutez la classe `en-retard` lorsque la propriété `joursRestants` est négative, et affichez le titre en majuscules avec un pipe.

```solution-html
<span [class.en-retard]="joursRestants < 0">{{ titre | uppercase }}</span>
```

### Exercice 3 — Une fonction de libellé

Écrivez une fonction `libelleRestant(n: number)` qui renvoie `Aucune tâche restante`, `1 tâche restante` ou `n tâches restantes`. Testez-la avec 0, 1 et 4.

```solution-ts
function libelleRestant(n: number): string {
  if (n === 0) return "Aucune tâche restante";
  if (n === 1) return "1 tâche restante";
  return `${n} tâches restantes`;
}

console.log(libelleRestant(0));
console.log(libelleRestant(1));
console.log(libelleRestant(4));
```

```text
Aucune tâche restante
1 tâche restante
4 tâches restantes
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Signaux et templates dynamiques
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi des signaux ?

Quand une donnée change, Angular doit mettre à jour les parties de l'écran qui l'affichent : c'est la **détection des changements**. Historiquement, Angular vérifiait l'ensemble des composants après chaque événement (clic, réponse HTTP, minuterie), grâce à une bibliothèque appelée Zone.js. Cela fonctionne, mais Angular ne sait pas **précisément** ce qui a changé.

Un **signal** est une boîte qui contient une valeur et qui **prévient** ceux qui la lisent quand elle change. Angular sait ainsi exactement quels affichages mettre à jour. Les signaux sont aujourd'hui la façon recommandée de gérer l'état d'un composant, et ils permettent au framework de fonctionner sans Zone.js.

## Créer et lire un signal

```angular-ts
import { Component, signal } from '@angular/core';

@Component({
  selector: 'app-compteur',
  template: `
    <p>Valeur : {{ compteur() }}</p>
    <button type="button" (click)="incrementer()">+1</button>
    <button type="button" (click)="reinitialiser()">Remettre à zéro</button>
  `,
})
export class Compteur {
  compteur = signal(0);

  incrementer(): void {
    this.compteur.update((valeur) => valeur + 1);
  }

  reinitialiser(): void {
    this.compteur.set(0);
  }
}
```

- `signal(0)` crée un signal de valeur initiale `0` ; son type (`WritableSignal<number>`) est déduit ;
- on **lit** un signal en l'appelant comme une fonction : `compteur()`, dans la classe comme dans le template ;
- `set(valeur)` remplace la valeur ;
- `update(fn)` calcule la nouvelle valeur à partir de l'ancienne.

> Oublier les parenthèses est l'erreur la plus courante : `{{ compteur }}` n'affiche pas la valeur, mais une représentation de la fonction elle-même.

## Les signaux calculés : `computed`

Un **signal calculé** dérive sa valeur d'autres signaux. Il se recalcule automatiquement quand l'un d'eux change, et seulement à ce moment-là : le résultat est mémorisé entre deux lectures.

```angular-ts
import { Component, computed, signal } from '@angular/core';

@Component({
  selector: 'app-panier',
  template: `
    <p>{{ quantite() }} × {{ prixUnitaire() }} € = {{ total() }} €</p>
    @if (livraisonOfferte()) {
      <p>Livraison offerte !</p>
    }
    <button type="button" (click)="quantite.update(q => q + 1)">Ajouter</button>
  `,
})
export class Panier {
  quantite = signal(1);
  prixUnitaire = signal(12);
  total = computed(() => this.quantite() * this.prixUnitaire());
  livraisonOfferte = computed(() => this.total() >= 50);
}
```

Un signal calculé est en **lecture seule** : il n'a ni `set` ni `update`. Pour changer `total`, on modifie `quantite` ou `prixUnitaire`. (Le bloc `@if` est présenté dans la leçon suivante.)

## Les effets : `effect`

Un **effet** exécute du code chaque fois que les signaux qu'il lit changent. Il sert aux **effets de bord** : écrire dans le stockage local, envoyer une mesure d'audience, journaliser.

```angular-ts
import { Component, effect, signal } from '@angular/core';

@Component({ selector: 'app-preferences', template: `…` })
export class Preferences {
  theme = signal<'clair' | 'sombre'>('clair');

  constructor() {
    effect(() => {
      localStorage.setItem('theme', this.theme());
    });
  }
}
```

- un effet s'exécute au moins une fois, puis à chaque changement des signaux lus ;
- il doit être créé dans un **contexte d'injection** : le constructeur, ou l'initialisation d'une propriété ;
- il est arrêté automatiquement quand le composant est détruit.

> N'utilisez pas `effect` pour recopier un signal dans un autre : c'est le rôle de `computed`. Un effet qui modifie des signaux rend le flux de données difficile à suivre.

## Signaux et objets : toujours remplacer, jamais modifier

Un signal prévient ses lecteurs quand sa **valeur change**, et il compare l'ancienne et la nouvelle valeur avec `Object.is`. Pour un tableau ou un objet, modifier le contenu sans changer la **référence** ne déclenche donc rien. Observez la différence en TypeScript :

```ts
const taches = ["Lire", "Écrire"];

const memeTableau = taches;
memeTableau.push("Relire");
console.log(Object.is(taches, memeTableau));

const nouveauTableau = [...taches, "Publier"];
console.log(Object.is(taches, nouveauTableau));
console.log(nouveauTableau);
```

```text
true
false
[ 'Lire', 'Écrire', 'Relire', 'Publier' ]
```

`push` modifie le tableau existant : c'est toujours « le même » pour `Object.is`. La syntaxe de décomposition `[...taches, x]` crée un **nouveau** tableau. Avec un signal, on écrit donc :

```angular-ts
taches = signal<string[]>([]);

ajouter(titre: string): void {
  this.taches.update((liste) => [...liste, titre]);          // nouveau tableau
}

retirer(index: number): void {
  this.taches.update((liste) => liste.filter((_, i) => i !== index));
}
```

`filter` et `map` renvoient eux aussi un nouveau tableau : ce sont des alliés naturels des signaux.

## Exposer un signal en lecture seule

Pour empêcher qu'un autre composant modifie un signal directement, on expose une version en lecture seule avec `asReadonly()` :

```angular-ts
private readonly _total = signal(0);
readonly total = this._total.asReadonly();   // lisible partout, modifiable seulement ici
```

Nous utiliserons ce schéma dans les services (module 3).

## Et ensuite ?

Les versions récentes d'Angular enrichissent régulièrement la famille des signaux (par exemple `linkedSignal` ou `resource`, dont certaines API sont encore marquées expérimentales). Les trois briques de cette leçon — `signal`, `computed`, `effect` — en restent le socle.

## À retenir

- `signal(valeur)` crée un état ; on le lit en l'appelant : `compteur()`.
- `set` remplace la valeur, `update` la calcule à partir de l'ancienne.
- `computed` dérive une valeur en lecture seule, recalculée seulement si nécessaire.
- `effect` sert aux effets de bord, jamais à synchroniser des signaux entre eux.
- Tableaux et objets : créez une nouvelle référence (`[...liste, x]`, `filter`, `map`).

## Exercices

### Exercice 1 — Compteur borné

Écrivez un composant avec un signal `note` (valeur initiale 10), deux boutons `-1` et `+1`, et un signal calculé `appreciation` qui vaut `Validé` si la note est au moins 10, `Non validé` sinon. La note doit rester entre 0 et 20.

```solution-angular-ts
import { Component, computed, signal } from '@angular/core';

@Component({
  selector: 'app-note',
  template: `
    <p>{{ note() }}/20 : {{ appreciation() }}</p>
    <button type="button" (click)="changer(-1)">-1</button>
    <button type="button" (click)="changer(1)">+1</button>
  `,
})
export class Note {
  note = signal(10);
  appreciation = computed(() => (this.note() >= 10 ? 'Validé' : 'Non validé'));

  changer(delta: number): void {
    this.note.update((n) => Math.min(20, Math.max(0, n + delta)));
  }
}
```

### Exercice 2 — Pourquoi rien ne s'affiche ?

Ce code ajoute bien l'élément au tableau, mais l'affichage ne se met pas à jour de façon fiable. Pourquoi, et comment corriger ?

```angular-ts
ajouter(titre: string): void {
  this.taches().push(titre);
}
```

```solution-text
this.taches() renvoie le tableau existant ; push le modifie sans changer sa référence.
Le signal compare l'ancienne et la nouvelle valeur avec Object.is : il ne détecte aucun changement
et ne prévient pas ses lecteurs. Il faut créer un nouveau tableau :
this.taches.update((liste) => [...liste, titre]);
```

### Exercice 3 — La logique d'un retrait immuable

Écrivez une fonction TypeScript `retirer(liste, index)` qui renvoie un **nouveau** tableau sans l'élément à cette position, sans modifier l'original. Affichez les deux tableaux.

```solution-ts
function retirer<T>(liste: T[], index: number): T[] {
  return liste.filter((_, i) => i !== index);
}

const original = ["Lire", "Écrire", "Relire"];
const resultat = retirer(original, 1);
console.log(original);
console.log(resultat);
```

```text
[ 'Lire', 'Écrire', 'Relire' ]
[ 'Lire', 'Relire' ]
```
"""

M2_L2 = r"""
## Le flux de contrôle dans les templates

Afficher un message seulement dans certains cas, répéter un élément pour chaque tâche, choisir un affichage selon un statut : c'est le rôle du **flux de contrôle** (*control flow*). Angular propose pour cela des **blocs** introduits par `@` directement dans le template : `@if`, `@for` et `@switch`. Ils ne nécessitent aucun import.

## Afficher sous condition : `@if`

```html
@if (taches().length === 0) {
  <p>Aucune tâche pour le moment.</p>
} @else if (taches().length === 1) {
  <p>Une seule tâche : courage !</p>
} @else {
  <p>{{ taches().length }} tâches à traiter.</p>
}
```

La condition s'écrit entre parenthèses, le contenu entre accolades. `@else if` et `@else` sont facultatifs. Le contenu non affiché n'est pas simplement masqué : il **n'existe pas** dans la page.

Quand la condition porte sur une valeur qui peut être absente, on peut la nommer avec `as` pour l'utiliser dans le bloc :

```html
@if (utilisateur(); as u) {
  <p>Bonjour {{ u.prenom }} !</p>
} @else {
  <a href="/connexion">Se connecter</a>
}
```

## Répéter : `@for`

```html
<ul>
  @for (tache of taches(); track tache.id) {
    <li>{{ tache.titre }}</li>
  } @empty {
    <li>La liste est vide.</li>
  }
</ul>
```

- `tache of taches()` parcourt le tableau ;
- `track tache.id` est **obligatoire** : il indique à Angular comment reconnaître chaque élément d'un affichage à l'autre ;
- `@empty` (facultatif) s'affiche quand le tableau est vide.

Grâce à `track`, quand un élément est ajouté, retiré ou déplacé, Angular ne recrée que les éléments concernés au lieu de reconstruire toute la liste. Choisissez une valeur **unique et stable** : un identifiant. `track $index` (la position) n'est acceptable que pour une liste qui ne change jamais d'ordre.

## Les variables de `@for`

Plusieurs variables sont disponibles dans le bloc :

| Variable | Valeur |
|---|---|
| `$index` | la position de l'élément (à partir de 0) |
| `$first`, `$last` | vrai pour le premier / le dernier élément |
| `$even`, `$odd` | vrai pour une position paire / impaire |
| `$count` | le nombre total d'éléments |

```html
<ol>
  @for (tache of taches(); track tache.id; let i = $index, dernier = $last) {
    <li [class.separateur]="!dernier">{{ i + 1 }}. {{ tache.titre }}</li>
  }
</ol>
```

`let i = $index` donne un nom plus parlant à une variable, ce qui est utile quand deux `@for` sont imbriqués.

## Choisir parmi plusieurs cas : `@switch`

```html
@switch (tache.priorite) {
  @case ('haute') {
    <span class="badge rouge">Urgent</span>
  }
  @case ('normale') {
    <span class="badge">Normal</span>
  }
  @default {
    <span class="badge gris">Plus tard</span>
  }
}
```

La valeur est comparée à chaque `@case` avec une égalité stricte (`===`) ; `@default` traite les autres cas. Contrairement au `switch` de JavaScript, il n'y a pas de `break` à écrire : un seul bloc est affiché.

## Combiner les blocs

Les blocs s'imbriquent librement. Voici une liste complète, avec un signal calculé pour le filtre :

```angular-ts
import { Component, computed, signal } from '@angular/core';

interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
}

@Component({
  selector: 'app-liste-taches',
  template: `
    <label>
      <input type="checkbox" [checked]="masquerTerminees()"
             (change)="masquerTerminees.set(!masquerTerminees())">
      Masquer les tâches terminées
    </label>
    <ul>
      @for (tache of visibles(); track tache.id) {
        <li [class.terminee]="tache.terminee">
          {{ tache.titre }}
          @if (tache.terminee) { <span>(terminée)</span> }
        </li>
      } @empty {
        <li>Rien à afficher.</li>
      }
    </ul>
  `,
})
export class ListeTaches {
  taches = signal<Tache[]>([
    { id: 1, titre: 'Rédiger le cahier des charges', terminee: true },
    { id: 2, titre: 'Créer les maquettes', terminee: false },
  ]);
  masquerTerminees = signal(false);
  visibles = computed(() =>
    this.masquerTerminees() ? this.taches().filter((t) => !t.terminee) : this.taches(),
  );
}
```

Le template reste simple : le filtrage est calculé dans la classe, par `computed`.

## Le chargement différé : `@defer`

Le bloc `@defer` charge une partie du template **plus tard**, par exemple quand elle devient visible à l'écran, ce qui allège le chargement initial :

```html
@defer (on viewport) {
  <app-statistiques></app-statistiques>
} @placeholder {
  <p>Les statistiques s'afficheront ici.</p>
}
```

Le composant `app-statistiques` et son code ne sont téléchargés que lorsque l'espace réservé apparaît à l'écran. D'autres déclencheurs existent (au survol, après un délai, à l'inactivité du navigateur…) : consultez la documentation au moment de l'utiliser.

## Lire du code plus ancien

Avant ces blocs, Angular utilisait des **directives structurelles**, reconnaissables à l'astérisque. Vous les croiserez souvent :

| Ancienne syntaxe | Nouvelle syntaxe |
|---|---|
| `<p *ngIf="condition">…</p>` | `@if (condition) { <p>…</p> }` |
| `<li *ngFor="let t of taches; trackBy: suivre">` | `@for (t of taches; track t.id) { <li>…</li> }` |
| `[ngSwitch]`, `*ngSwitchCase` | `@switch`, `@case` |

Ces directives devaient être importées (`NgIf`, `NgFor` ou `CommonModule`) ; les blocs `@` sont intégrés au compilateur. Angular propose une migration automatique de l'ancienne syntaxe vers la nouvelle. Les versions récentes ajoutent aussi `@let`, qui déclare une variable locale dans le template.

## À retenir

- `@if (…) { } @else if (…) { } @else { }` ; `as` nomme la valeur testée.
- `@for (x of liste; track x.id) { } @empty { }` : `track` est obligatoire, choisissez un identifiant stable.
- Variables de boucle : `$index`, `$first`, `$last`, `$even`, `$odd`, `$count`.
- `@switch` / `@case` / `@default` sans `break` ; `@defer` pour charger plus tard.
- `*ngIf` et `*ngFor` sont l'ancienne syntaxe, encore très présente dans les projets existants.

## Exercices

### Exercice 1 — Message selon le stock

Avec un signal `stock`, affichez `Rupture` si le stock vaut 0, `Dernières pièces` s'il est inférieur à 5, sinon `En stock`.

```solution-html
@if (stock() === 0) {
  <p>Rupture</p>
} @else if (stock() < 5) {
  <p>Dernières pièces</p>
} @else {
  <p>En stock</p>
}
```

### Exercice 2 — Liste numérotée

Affichez un tableau `etudiants()` (objets `{ id, nom }`) sous forme de liste où chaque ligne commence par son numéro (à partir de 1), avec `Aucun étudiant inscrit.` si le tableau est vide.

```solution-html
<ul>
  @for (etudiant of etudiants(); track etudiant.id) {
    <li>{{ $index + 1 }}. {{ etudiant.nom }}</li>
  } @empty {
    <li>Aucun étudiant inscrit.</li>
  }
</ul>
```

### Exercice 3 — Préparer les données d'un `@for`

Pour afficher les tâches regroupées par priorité, écrivez une fonction TypeScript `compterParPriorite` qui renvoie le nombre de tâches pour chaque priorité. Testez-la.

```solution-ts
type Priorite = "basse" | "normale" | "haute";

function compterParPriorite(taches: { priorite: Priorite }[]): Record<Priorite, number> {
  const compte: Record<Priorite, number> = { basse: 0, normale: 0, haute: 0 };
  for (const t of taches) {
    compte[t.priorite]++;
  }
  return compte;
}

console.log(compterParPriorite([
  { priorite: "haute" }, { priorite: "basse" }, { priorite: "haute" },
]));
```

```text
{ basse: 1, normale: 0, haute: 2 }
```
"""

M2_L3 = r"""
## Des composants qui collaborent

Une application se découpe en composants **parents** et **enfants**. Le parent transmet des données à l'enfant par des **entrées** (*inputs*) ; l'enfant prévient le parent de ce qui se passe par des **sorties** (*outputs*). Les données descendent, les événements remontent.

```text
ListeTaches (parent)
 ├── [tache] ──────▶ ElementTache (enfant)
 └── ◀────── (supprimer)
```

## Recevoir des données : `input()`

```angular-ts
import { Component, input } from '@angular/core';

export interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
}

@Component({
  selector: 'app-element-tache',
  template: `
    <span [class.terminee]="tache().terminee">{{ tache().titre }}</span>
    @if (afficherId()) {
      <small>#{{ tache().id }}</small>
    }
  `,
})
export class ElementTache {
  tache = input.required<Tache>();
  afficherId = input(false);
}
```

- `input.required<Tache>()` déclare une entrée **obligatoire** : le compilateur signale une erreur si le parent ne la fournit pas ;
- `input(false)` déclare une entrée **facultative** avec une valeur par défaut ;
- une entrée est un **signal en lecture seule** : on la lit avec des parenthèses, `tache()`, et l'enfant ne peut pas la modifier.

Le parent fournit les valeurs avec la liaison de propriété :

```html
<app-element-tache [tache]="maTache" [afficherId]="true"></app-element-tache>
```

Comme une entrée est un signal, on peut en dériver un `computed` :

```angular-ts
libelle = computed(() => (this.tache().terminee ? '✔ ' : '') + this.tache().titre);
```

## Émettre un événement : `output()`

```angular-ts
import { Component, input, output } from '@angular/core';

@Component({
  selector: 'app-element-tache',
  template: `
    <span>{{ tache().titre }}</span>
    <button type="button" (click)="basculer.emit(tache().id)">Terminer</button>
    <button type="button" (click)="supprimer.emit(tache().id)">Supprimer</button>
  `,
})
export class ElementTache {
  tache = input.required<Tache>();
  basculer = output<number>();
  supprimer = output<number>();
}
```

`output<number>()` déclare un événement qui transporte un nombre ; `emit(valeur)` le déclenche. Le parent l'écoute comme un événement du DOM, et reçoit la valeur dans `$event` :

```angular-ts
import { Component, signal } from '@angular/core';
import { ElementTache, Tache } from './element-tache';

@Component({
  selector: 'app-liste-taches',
  imports: [ElementTache],
  template: `
    <ul>
      @for (t of taches(); track t.id) {
        <li>
          <app-element-tache [tache]="t" (basculer)="basculer($event)"
                             (supprimer)="supprimer($event)"></app-element-tache>
        </li>
      }
    </ul>
  `,
})
export class ListeTaches {
  taches = signal<Tache[]>([
    { id: 1, titre: 'Écrire les tests', terminee: false },
    { id: 2, titre: 'Mettre en ligne', terminee: false },
  ]);

  basculer(id: number): void {
    this.taches.update((liste) =>
      liste.map((t) => (t.id === id ? { ...t, terminee: !t.terminee } : t)),
    );
  }

  supprimer(id: number): void {
    this.taches.update((liste) => liste.filter((t) => t.id !== id));
  }
}
```

Remarquez la répartition des rôles : l'enfant **affiche** et **signale** ; le parent **possède** les données et les **modifie**. L'enfant reste réutilisable partout, puisqu'il ne sait rien de l'endroit où les tâches sont stockées.

## La liaison bidirectionnelle : `model()`

Pour qu'un enfant puisse modifier une valeur du parent (un champ de saisie personnalisé, un interrupteur), on utilise `model()`. C'est à la fois une entrée et une sortie :

```angular-ts
import { Component, model } from '@angular/core';

@Component({
  selector: 'app-interrupteur',
  template: `
    <button type="button" (click)="actif.set(!actif())">
      {{ actif() ? 'Activé' : 'Désactivé' }}
    </button>
  `,
})
export class Interrupteur {
  actif = model(false);
}
```

Le parent écrit `<app-interrupteur [(actif)]="notifications"></app-interrupteur>`, où `notifications` est un signal du parent : les deux restent synchronisés.

## Projeter du contenu : `<ng-content>`

Un composant peut aussi recevoir du **contenu HTML** placé entre ses balises. C'est idéal pour des composants « cadres » : carte, boîte de dialogue, panneau.

```html
<!-- template du composant app-carte -->
<section class="carte">
  <header><ng-content select="[titre]"></ng-content></header>
  <ng-content></ng-content>
</section>
```

```html
<!-- utilisation dans un parent -->
<app-carte>
  <h2 titre>Statistiques</h2>
  <p>12 tâches terminées cette semaine.</p>
</app-carte>
```

`select="[titre]"` reçoit les éléments portant l'attribut `titre` ; le `<ng-content>` sans sélecteur reçoit tout le reste.

## Lire du code plus ancien

Avant `input()` et `output()`, on utilisait des décorateurs sur les propriétés. Les deux syntaxes coexistent dans de nombreux projets :

```angular-ts
import { Component, EventEmitter, Input, Output } from '@angular/core';

@Component({ selector: 'app-element-tache', template: `…` })
export class ElementTacheAncien {
  @Input({ required: true }) tache!: Tache;
  @Output() supprimer = new EventEmitter<number>();
}
```

Avec cette syntaxe, `tache` est une propriété ordinaire (sans parenthèses à la lecture) ; `EventEmitter` joue le rôle de `output()`.

## À retenir

- Données vers l'enfant : `input()` / `input.required<T>()`, lues comme des signaux (`tache()`).
- Événements vers le parent : `output<T>()` puis `emit(valeur)` ; le parent lit `$event`.
- `model()` permet la liaison bidirectionnelle `[(valeur)]`.
- `<ng-content>` projette le contenu placé entre les balises du composant.
- Le parent possède et modifie les données ; l'enfant affiche et signale.

## Exercices

### Exercice 1 — Un badge configurable

Créez un composant `Badge` avec une entrée obligatoire `texte` (chaîne) et une entrée facultative `couleur` (par défaut `'gris'`), affichés dans un `<span>` dont la classe est la couleur.

```solution-angular-ts
import { Component, input } from '@angular/core';

@Component({
  selector: 'app-badge',
  template: `<span [class]="couleur()">{{ texte() }}</span>`,
})
export class Badge {
  texte = input.required<string>();
  couleur = input('gris');
}
```

### Exercice 2 — Une note par étoiles

Créez un composant `Etoiles` qui reçoit une entrée `note` (nombre) et émet une sortie `noter` avec la valeur choisie quand on clique sur l'un des cinq boutons `1` à `5`.

```solution-angular-ts
import { Component, input, output } from '@angular/core';

@Component({
  selector: 'app-etoiles',
  template: `
    <p>Note actuelle : {{ note() }}/5</p>
    @for (valeur of valeurs; track valeur) {
      <button type="button" (click)="noter.emit(valeur)">{{ valeur }}</button>
    }
  `,
})
export class Etoiles {
  note = input(0);
  noter = output<number>();
  valeurs = [1, 2, 3, 4, 5];
}
```

### Exercice 3 — Basculer sans modifier

Écrivez la fonction TypeScript utilisée par le parent : `basculer(liste, id)` renvoie un nouveau tableau dans lequel seule la tâche d'identifiant `id` voit son champ `terminee` inversé.

```solution-ts
interface Tache {
  id: number;
  titre: string;
  terminee: boolean;
}

function basculer(liste: Tache[], id: number): Tache[] {
  return liste.map((t) => (t.id === id ? { ...t, terminee: !t.terminee } : t));
}

const avant: Tache[] = [
  { id: 1, titre: "Tests", terminee: false },
  { id: 2, titre: "Mise en ligne", terminee: false },
];
const apres = basculer(avant, 2);
console.log(apres.map((t) => `${t.titre} : ${t.terminee}`));
console.log(avant[1].terminee);
```

```text
[ 'Tests : false', 'Mise en ligne : true' ]
false
```
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce qui distingue Angular d'une simple bibliothèque d'affichage ?", None,
     ["Il ne fonctionne qu'avec Google Chrome", "Il fournit d'origine routeur, formulaires, client HTTP et outil en ligne de commande",
      "Il remplace HTML et CSS", "Il s'exécute uniquement côté serveur"], [1],
     "Angular est un framework complet : composants, routeur, formulaires, HttpClient et Angular CLI forment un ensemble cohérent fourni d'origine."),
    ("true_false", "Angular et AngularJS désignent le même framework, dans deux versions compatibles.", None,
     ["Vrai", "Faux"], [1],
     "AngularJS est l'ancien framework, abandonné ; Angular en est une réécriture complète avec une architecture différente, non compatible."),
    ("single", "Quelle commande démarre le serveur de développement ?", None,
     ["ng build", "ng new", "ng serve", "npm install -g @angular/cli"], [2],
     "ng serve compile l'application et la sert localement (par défaut sur le port 4200), avec rechargement automatique."),
    ("single", "Quel est le rôle de bootstrapApplication dans main.ts ?", None,
     ["Installer les dépendances npm", "Créer le composant racine et démarrer l'application avec sa configuration",
      "Compiler le projet pour la production", "Déclarer les routes"], [1],
     "bootstrapApplication(App, appConfig) crée le composant racine, l'affiche à la place de <app-root> et applique les fournisseurs de appConfig."),
    ("single", "Dans @Component, à quoi sert la propriété selector ?", None,
     ["À choisir le fichier CSS", "À indiquer la balise HTML qui affichera le composant",
      "À sélectionner les éléments du DOM à modifier", "À nommer la classe"], [1],
     "Le sélecteur (par exemple app-carte-tache) est le nom de la balise utilisée dans le template d'un autre composant."),
    ("single", "Le compilateur signale « 'app-profil' is not a known element ». Quelle est la cause la plus probable ?", None,
     ["Le composant Profil n'est pas dans le tableau imports du composant qui l'utilise", "Le serveur n'est pas lancé",
      "Le fichier CSS est vide", "Le sélecteur contient un tiret"], [0],
     "Un composant autonome doit déclarer dans imports les composants qu'il utilise ; sans cela, la balise est inconnue du compilateur."),
    ("multiple", "Quelles liaisons sont correctement associées à leur sens ?", None,
     ["{{ titre }} : de la classe vers le texte affiché", "[disabled]=\"enCours\" : de la classe vers une propriété de l'élément",
      "(click)=\"valider()\" : de l'élément vers la classe", "[(ngModel)] : uniquement de l'élément vers la classe"], [0, 1, 2],
     "Interpolation et crochets transmettent la valeur de la classe vers le template ; les parenthèses remontent un événement. [(ngModel)] fonctionne dans les deux sens."),
    ("single", "Que produit [class.terminee]=\"estTerminee\" ?", None,
     ["Il remplace toutes les classes de l'élément par « terminee »", "Il ajoute la classe terminee quand estTerminee est vrai et la retire sinon",
      "Il crée une propriété terminee dans la classe", "Il affiche le texte « terminee »"], [1],
     "La liaison de classe ajoute ou retire une seule classe CSS selon la valeur de l'expression, sans toucher aux autres classes."),
    ("single", "Dans un composant autonome, que faut-il faire pour utiliser le pipe date dans le template ?", None,
     ["Rien, tous les pipes sont toujours disponibles", "Importer DatePipe (ou CommonModule) dans le tableau imports",
      "Appeler registerLocaleData", "Déclarer une propriété date dans la classe"], [1],
     "Avec les composants autonomes, chaque pipe utilisé dans le template doit figurer dans imports. registerLocaleData sert seulement aux formats d'une langue."),
    ("single", "À quel moment Angular appelle-t-il ngOnDestroy ?", None,
     ["À la création de la classe", "Après chaque clic", "Juste avant la destruction du composant", "Au démarrage de l'application"], [2],
     "ngOnDestroy est appelé juste avant la destruction du composant : c'est l'endroit pour arrêter minuteries et abonnements et éviter les fuites de mémoire."),
]

QUIZ_M2 = [
    ("single", "Comment lit-on la valeur d'un signal compteur dans un template ?", None,
     ["{{ compteur }}", "{{ compteur() }}", "{{ compteur.value }}", "{{ compteur.get() }}"], [1],
     "Un signal se lit en l'appelant comme une fonction, dans la classe comme dans le template : compteur()."),
    ("single", "Quelle instruction augmente de 1 la valeur du signal compteur ?", None,
     ["this.compteur++", "this.compteur = this.compteur + 1", "this.compteur.update((v) => v + 1)", "this.compteur.emit(1)"], [2],
     "update calcule la nouvelle valeur à partir de l'ancienne. Un signal n'est pas un nombre : ++ et l'affectation ne fonctionnent pas."),
    ("multiple", "Quelles affirmations sur computed sont exactes ?", None,
     ["Sa valeur est recalculée quand un signal qu'il lit change", "Il possède une méthode set",
      "Son résultat est mémorisé entre deux lectures", "Il est en lecture seule"], [0, 2, 3],
     "Un signal calculé dérive sa valeur d'autres signaux, la mémorise et la recalcule seulement si nécessaire. Il n'a ni set ni update."),
    ("single", "Pour quel usage effect est-il adapté ?", None,
     ["Calculer un total à partir de deux signaux", "Écrire une préférence dans le stockage local quand elle change",
      "Remplacer un input()", "Déclarer une route"], [1],
     "effect sert aux effets de bord (stockage, journalisation…). Pour dériver une valeur d'autres signaux, on utilise computed."),
    ("single", "Pourquoi this.taches().push(t) ne met-il pas l'affichage à jour de façon fiable ?", None,
     ["push n'existe pas sur les tableaux TypeScript", "Le tableau est modifié sans changer de référence : le signal ne détecte aucun changement",
      "Les signaux ne peuvent pas contenir de tableaux", "Il faudrait appeler ngOnInit"], [1],
     "Le signal compare l'ancienne et la nouvelle valeur avec Object.is ; il faut créer un nouveau tableau, par exemple avec update((l) => [...l, t])."),
    ("single", "Dans @for (t of taches(); track t.id), à quoi sert track ?", None,
     ["À trier la liste", "À permettre à Angular de reconnaître chaque élément entre deux affichages",
      "À filtrer les éléments vides", "À numéroter les éléments"], [1],
     "track identifie chaque élément : Angular ne recrée que les éléments ajoutés, retirés ou déplacés. Il est obligatoire avec @for."),
    ("single", "Quel bloc s'affiche quand le tableau parcouru par @for est vide ?", None,
     ["@else", "@default", "@placeholder", "@empty"], [3],
     "@empty, placé après le bloc @for, s'affiche lorsque la collection ne contient aucun élément."),
    ("multiple", "Quelles variables sont disponibles dans un bloc @for ?", None,
     ["$index", "$last", "$count", "$event"], [0, 1, 2],
     "$index, $first, $last, $even, $odd et $count sont fournis par @for. $event désigne l'objet d'un événement dans une liaison d'événement."),
    ("single", "Comment un composant enfant déclare-t-il une entrée obligatoire de type Tache ?", None,
     ["tache = output<Tache>()", "tache = input.required<Tache>()", "tache = signal<Tache>()", "tache = model.required()"], [1],
     "input.required<Tache>() déclare une entrée obligatoire ; le compilateur signale une erreur si le parent ne la fournit pas."),
    ("single", "L'enfant déclare supprimer = output<number>(). Comment le parent récupère-t-il le nombre émis ?", None,
     ["(supprimer)=\"retirer($event)\"", "[supprimer]=\"retirer()\"", "{{ supprimer }}", "#supprimer"], [0],
     "Le parent écoute la sortie avec la syntaxe d'événement (supprimer) ; la valeur passée à emit est disponible dans $event."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas avec Angular",
        "description": "Découvrir le framework et la CLI, créer des composants et relier la classe au template.",
        "status": "published",
        "lessons": [
            ("decouvrir-angular", "Découvrir Angular",
             "Le framework, les rappels TypeScript, la CLI et la structure d'un projet.", M1_L1, 40),
            ("premier-composant", "Votre premier composant",
             "@Component, sélecteur, template, styles, imports et cycle de vie.", M1_L2, 45),
            ("templates-et-liaisons", "Templates et liaisons de données",
             "Interpolation, liaisons de propriété et d'événement, classes, styles et pipes.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Premiers pas avec Angular", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Signaux et templates dynamiques",
        "description": "Gérer l'état avec les signaux, afficher avec @if, @for et @switch, faire communiquer les composants.",
        "status": "published",
        "lessons": [
            ("signaux", "Les signaux",
             "signal, computed, effect et mises à jour immuables.", M2_L1, 45),
            ("flux-de-controle", "Le flux de contrôle : @if, @for, @switch",
             "Conditions, boucles avec track, choix multiples et chargement différé.", M2_L2, 40),
            ("communication-composants", "Communication entre composants",
             "input, output, model et projection de contenu.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Signaux et templates dynamiques", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Services, injection et routage",
        "description": "Partager la logique avec les services, naviguer entre les écrans et protéger les routes.",
        "status": "published",
        "lessons": [
            ("services-injection", "Services et injection de dépendances",
             "@Injectable, inject(), portée des fournisseurs et état partagé.", _m35.M3_L1, 45),
            ("routage", "Le routage",
             "Routes, router-outlet, routerLink, paramètres et navigation.", _m35.M3_L2, 45),
            ("routage-avance", "Routage avancé",
             "Routes imbriquées, chargement différé et gardes.", _m35.M3_L3, 40),
        ],
        "quiz": ("Quiz — Services, injection et routage", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Formulaires réactifs",
        "description": "Construire, valider et faire évoluer des formulaires avec @angular/forms.",
        "status": "published",
        "lessons": [
            ("formulaires-reactifs", "Les formulaires réactifs",
             "FormControl, FormGroup, FormBuilder et envoi du formulaire.", _m35.M4_L1, 45),
            ("validation", "La validation",
             "Validateurs intégrés et personnalisés, états et messages d'erreur.", _m35.M4_L2, 45),
            ("formulaires-dynamiques", "Formulaires dynamiques",
             "FormArray, valueChanges, édition et désactivation.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Formulaires réactifs", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Communiquer avec une API",
        "description": "Appeler une API REST avec HttpClient, maîtriser les Observables, puis réaliser une application de gestion de tâches.",
        "status": "published",
        "lessons": [
            ("httpclient", "HttpClient",
             "Configurer HttpClient, lire et écrire des données, gérer les erreurs.", _m35.M5_L1, 45),
            ("rxjs-intercepteurs", "Observables, signaux et intercepteurs",
             "Opérateurs RxJS, toSignal, intercepteurs et bonnes pratiques.", _m35.M5_L2, 45),
            ("mini-projet", "Mini-projet : gestion de tâches",
             "Une application complète : composants, signaux, service, routage, formulaire et API.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Communiquer avec une API", _m35.QUIZ_M5),
    },
]
