"""Contenu de la formation « Gestion de projet agile » (SMK Academy).

Fil rouge : Camille, cheffe de projet junior chez Panier Vert, une start-up lyonnaise qui lance une
application de commande de paniers de légumes bio livrés par des producteurs locaux.
`scripts/build_seed.py --content gestion_projet_agile --json` produit content/build/gestion-projet-agile.json.
"""

COURSE = {
    "slug": "gestion-projet-agile",
    "title": "Gestion de projet agile",
    "subtitle": "Scrum, Kanban et outils.",
    "description": (
        "Pilotez un projet par itérations : cadrer, construire un backlog, planifier et animer des "
        "sprints, visualiser le travail avec Kanban, suivre l'avancement et gérer les risques. Vous "
        "suivez Camille, cheffe de projet junior qui lance une application de paniers bio. Chaque "
        "leçon propose des exercices corrigés et chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Gestion de projet",
    "category_slug": "gestion-de-projet",
    "topic": "Gestion de projet",
    "cover_label": "Agile",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Cadrer un projet : objectifs, périmètre, parties prenantes",
        "Comprendre les valeurs agiles, Scrum et Kanban",
        "Rédiger des user stories et prioriser un backlog",
        "Animer les événements d'un sprint",
        "Suivre l'avancement et gérer les risques",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": True,
    "position": 86,
}

M1_L1 = r"""
## Qu'est-ce qu'un projet ?

Un **projet** est un ensemble d'actions temporaires menées pour atteindre un objectif unique, avec des ressources et un délai limités. Lancer une application, organiser un salon, déménager des bureaux, ouvrir une boutique : ce sont des projets. Faire tourner la boutique chaque jour, en revanche, relève des **opérations** courantes.

Camille vient d'arriver chez Panier Vert. Sa mission : lancer en six mois la première version de l'application qui permet aux Lyonnais de commander un panier de légumes bio livré par des producteurs de la région.

## Le triangle des contraintes

Tout projet jongle avec trois contraintes liées :

| Contrainte | Question |
|---|---|
| **Périmètre** | Que doit-on livrer ? |
| **Délai** | Pour quand ? |
| **Coût** | Avec quel budget et quelles ressources ? |

Au centre se trouve la **qualité**. Modifier une contrainte affecte les autres : ajouter des fonctionnalités sans plus de temps ni de budget dégrade la qualité ou épuise l'équipe.

## Deux grandes approches

**L'approche prédictive** (dite « en cascade ») planifie tout au départ : on définit précisément le besoin, puis on conçoit, réalise, teste et livre, étape après étape. Elle convient quand le besoin est stable et bien connu (construire un bâtiment, déménager).

**L'approche agile** livre le produit par petits incréments, à intervalles courts, en ajustant au fur et à mesure grâce aux retours des utilisateurs. Elle convient quand le besoin est incertain ou évolue (une nouvelle application, un nouveau service).

| Prédictive | Agile |
|---|---|
| Plan détaillé au départ | Plan qui s'affine en continu |
| Livraison à la fin | Livraisons fréquentes |
| Changements coûteux | Changements accueillis |
| Client impliqué au début et à la fin | Client impliqué en continu |

Panier Vert ne sait pas encore exactement ce que les clients voudront : abonnement ou commande à l'unité ? Choix des légumes ou panier surprise ? L'approche agile s'impose.

## Les rôles autour d'un projet

- Le **commanditaire** (sponsor) : celui qui finance et porte le projet (ici, la fondatrice).
- Le **chef de projet** : celui qui coordonne (Camille).
- L'**équipe** : ceux qui réalisent (développeurs, designer).
- Les **parties prenantes** : tous ceux qui sont concernés (producteurs, livreurs, clients, service client).

## À retenir

- Un projet est temporaire, unique, avec des ressources et un délai limités.
- Périmètre, délai et coût sont liés ; la qualité dépend de leur équilibre.
- L'approche prédictive convient à un besoin stable, l'approche agile à un besoin incertain.
- Commanditaire, chef de projet, équipe et parties prenantes ont chacun un rôle.

## Exercices

### Exercice 1 — Prédictif ou agile ?

Pour chaque projet, indiquez l'approche la plus adaptée : (a) le déménagement d'une entreprise dans de nouveaux bureaux à date fixe ; (b) la création d'un nouveau service de livraison dont on ignore s'il plaira ; (c) la refonte d'un site web avec des retours réguliers des utilisateurs.

```solution-text
(a) Prédictive : le besoin est connu, la date fixe, les étapes s'enchaînent.
(b) Agile : le besoin est incertain, il faut tester vite et ajuster selon les retours.
(c) Agile : les retours réguliers des utilisateurs orientent les évolutions au fil des itérations.
```
"""

M1_L2 = r"""
## Cadrer avant d'agir

Même en agile, on ne se lance pas sans **cadrage**. Le cadrage répond à quelques questions essentielles et tient souvent sur une ou deux pages : la **note de cadrage**.

```text
Projet : Application Panier Vert, version 1
Pourquoi : permettre aux Lyonnais de commander facilement des légumes bio locaux,
           et aux producteurs de vendre sans intermédiaire coûteux.
Objectif : 500 clients actifs et 20 producteurs trois mois après le lancement.
Périmètre V1 : commande d'un panier, paiement en ligne, choix du créneau de livraison.
Hors périmètre V1 : programme de fidélité, recettes, application pour les livreurs.
Délai : lancement public le 15 juin.
Budget : 120 000 € (équipe de 4 personnes pendant 6 mois).
Risques principaux : nombre de producteurs insuffisant, délai de validation des paiements.
```

La rubrique **hors périmètre** est aussi importante que le périmètre : elle évite les malentendus et les ajouts incessants.

## Des objectifs mesurables

Un objectif utile est **SMART** : spécifique, mesurable, atteignable, réaliste, temporellement défini. « Réussir le lancement » n'est pas un objectif ; « 500 clients actifs trois mois après le lancement » en est un.

## Les parties prenantes

Camille dresse la **cartographie des parties prenantes** : qui est concerné, quel est son pouvoir sur le projet, quel est son intérêt.

| Partie prenante | Pouvoir | Intérêt | Action |
|---|---|---|---|
| Fondatrice | Fort | Fort | Associer étroitement, décisions clés |
| Producteurs | Moyen | Fort | Consulter régulièrement, tester |
| Investisseurs | Fort | Moyen | Informer des jalons |
| Service client | Faible | Fort | Informer, recueillir les retours |

Oublier une partie prenante, c'est risquer un blocage tardif : si les producteurs découvrent l'application au lancement, ils risquent de ne pas l'adopter.

## Le produit minimum viable

En agile, on cherche souvent à livrer vite un **produit minimum viable** (MVP, *minimum viable product*) : la plus petite version du produit qui apporte de la valeur et permet d'apprendre des vrais utilisateurs. Pour Panier Vert, un MVP pourrait être : un seul type de panier, livraison le samedi uniquement, dans trois arrondissements. On apprend vite, puis on enrichit.

## À retenir

- La note de cadrage précise pourquoi, objectif, périmètre, hors périmètre, délai, budget et risques.
- Les objectifs sont SMART.
- La cartographie des parties prenantes croise pouvoir et intérêt pour adapter la communication.
- Le MVP est la plus petite version utile, qui permet d'apprendre vite.

## Exercices

### Exercice 1 — Définir un MVP

Panier Vert envisage pour la V1 : panier composé au choix légume par légume, abonnement hebdomadaire, livraison 7 jours sur 7 dans toute la métropole, recettes, carte de fidélité. Proposez un MVP en trois lignes et justifiez.

```solution-text
MVP : un panier fixe en deux tailles, commande ponctuelle avec paiement en ligne, livraison le samedi
dans trois arrondissements. Justification : c'est le minimum pour vérifier que des clients commandent et
reviennent, avec une logistique simple. Le choix légume par légume, l'abonnement, l'extension de la zone,
les recettes et la fidélité viendront ensuite selon les retours.
```
"""

M1_L3 = r"""
## Le Manifeste agile

En 2001, dix-sept praticiens du développement logiciel ont rédigé le **Manifeste pour le développement agile de logiciels**. Il énonce quatre valeurs :

| Nous valorisons davantage… | … que |
|---|---|
| Les individus et leurs interactions | les processus et les outils |
| Un logiciel qui fonctionne | une documentation exhaustive |
| La collaboration avec les clients | la négociation contractuelle |
| L'adaptation au changement | le suivi d'un plan |

Les éléments de droite ont de la valeur, mais ceux de gauche en ont davantage. L'agilité n'est donc pas l'absence de documentation ou de plan, mais un **équilibre** différent.

## Quelques principes clés

Le manifeste s'accompagne de douze principes. Parmi les plus importants :

- satisfaire le client en livrant **tôt et régulièrement** de la valeur ;
- **accueillir les changements**, même tardifs ;
- faire travailler ensemble **quotidiennement** les métiers et l'équipe technique ;
- privilégier le **dialogue en face à face** ;
- mesurer l'avancement par ce qui **fonctionne réellement** ;
- s'**améliorer en continu** en réfléchissant régulièrement à sa façon de travailler.

Ces principes s'appliquent bien au-delà du logiciel : marketing, ressources humaines, événementiel.

## L'itération et l'incrément

Le cœur de l'agilité : travailler par **itérations** courtes (une à quatre semaines). À la fin de chaque itération, l'équipe livre un **incrément** utilisable du produit, le montre aux utilisateurs et ajuste la suite.

```text
Itération 1 : un client peut voir le panier de la semaine et son prix.
Itération 2 : il peut le commander et payer en ligne.
Itération 3 : il peut choisir son créneau de livraison.
Itération 4 : les producteurs peuvent indiquer leurs légumes disponibles.
```

Après l'itération 2, des testeurs signalent qu'ils veulent savoir de quels producteurs viennent les légumes : Camille ajoute cette information dans l'itération suivante. En cascade, cette remarque serait arrivée après le lancement.

## Les principaux cadres agiles

- **Scrum** : un cadre structuré par des sprints de durée fixe, des rôles et des événements précis (module 2 et 3).
- **Kanban** : une méthode de visualisation et de gestion du flux de travail, sans itérations imposées (module 4).
- D'autres approches existent (Extreme Programming, SAFe pour les grandes organisations), souvent combinées.

## Les idées reçues

« Agile » ne signifie pas « sans plan », « sans délai » ou « on change d'avis tous les jours ». Les équipes agiles planifient beaucoup, mais **souvent** et sur des horizons courts, avec une discipline forte.

## À retenir

- Le Manifeste agile valorise interactions, produit qui fonctionne, collaboration et adaptation.
- Les principes : livrer tôt et souvent, accueillir le changement, collaborer chaque jour, s'améliorer.
- On travaille par itérations courtes qui livrent chacune un incrément utilisable.
- Scrum et Kanban sont les cadres les plus répandus ; agile ne veut pas dire sans plan.

## Exercices

### Exercice 1 — Découper en incréments

Découpez en trois incréments successifs, chacun utilisable, le projet « permettre aux clients de laisser un avis sur leur panier ».

```solution-text
Incrément 1 : après la livraison, le client peut donner une note de 1 à 5 au panier.
Incrément 2 : il peut ajouter un commentaire écrit, visible par l'équipe.
Incrément 3 : les avis modérés s'affichent sur la page du panier pour les autres clients.
Chaque incrément apporte déjà de la valeur et permet de recueillir des retours.
```
"""

M2_L1 = r"""
## Scrum en bref

**Scrum** est le cadre agile le plus utilisé. Il est décrit dans le **Guide Scrum**, rédigé par ses créateurs et mis à jour régulièrement (dernière version majeure en 2020). Il repose sur des **sprints** : des périodes de durée fixe, d'un mois au plus (souvent deux semaines), pendant lesquelles l'équipe produit un incrément utilisable.

## Les trois responsabilités

Une équipe Scrum, souvent de dix personnes au plus, comprend trois responsabilités :

| Rôle | Responsabilité |
|---|---|
| **Product Owner** | Maximiser la valeur du produit ; gérer et prioriser le backlog |
| **Scrum Master** | Faire comprendre et appliquer Scrum ; lever les obstacles ; aider l'équipe à s'améliorer |
| **Développeurs** | Réaliser l'incrément à chaque sprint, avec la qualité attendue |

Chez Panier Vert, la fondatrice joue le rôle de Product Owner, Camille celui de Scrum Master, et l'équipe compte deux développeurs et une designer (dans Scrum, « développeurs » désigne tous ceux qui construisent l'incrément, y compris la designer).

## Les événements

| Événement | Durée indicative (sprint de 2 semaines) | Objectif |
|---|---|---|
| Planification du sprint | 2 à 4 h | Choisir quoi faire et comment |
| Mêlée quotidienne (daily scrum) | 15 min par jour | Synchroniser l'équipe vers l'objectif du sprint |
| Revue de sprint | 1 à 2 h | Montrer l'incrément aux parties prenantes, adapter le backlog |
| Rétrospective | 1 à 1 h 30 | Améliorer la façon de travailler |

Le sprint lui-même est le conteneur de tous ces événements.

## Les artefacts

- Le **backlog produit** : la liste ordonnée de tout ce qui pourrait améliorer le produit. Son engagement associé est l'**objectif du produit**.
- Le **backlog de sprint** : les éléments choisis pour le sprint, plus le plan pour les réaliser. Son engagement est l'**objectif du sprint**.
- L'**incrément** : le résultat utilisable du sprint. Son engagement est la **définition de « terminé »** (*definition of done*), qui fixe les critères de qualité (testé, relu, déployé…).

## La transparence, l'inspection et l'adaptation

Scrum repose sur trois piliers : rendre le travail **visible** (transparence), l'**examiner** régulièrement (inspection) et **ajuster** dès qu'un écart apparaît (adaptation). Chaque événement est une occasion d'inspecter et d'adapter.

## À retenir

- Scrum organise le travail en sprints de durée fixe, d'un mois au plus.
- Product Owner, Scrum Master et développeurs ont des responsabilités distinctes.
- Planification, mêlée quotidienne, revue et rétrospective rythment chaque sprint.
- Backlog produit, backlog de sprint et incrément, avec leurs engagements ; transparence, inspection, adaptation.

## Exercices

### Exercice 1 — Attribuer les responsabilités

Qui, dans l'équipe Scrum de Panier Vert, (a) décide de l'ordre du backlog produit ; (b) aide l'équipe à résoudre un blocage avec le prestataire de paiement ; (c) estime et réalise les tâches du sprint ?

```solution-text
(a) Le Product Owner (la fondatrice) ordonne le backlog produit pour maximiser la valeur.
(b) La Scrum Master (Camille) aide à lever l'obstacle, en facilitant le contact ou l'escalade.
(c) Les développeurs (y compris la designer) estiment et réalisent le travail du sprint.
```
"""

M2_L2 = r"""
## La user story

Dans le backlog, les besoins sont souvent formulés en **user stories** (récits utilisateur) : une phrase courte qui décrit un besoin du point de vue de l'utilisateur.

```text
En tant que client, je veux choisir mon créneau de livraison,
afin d'être présent quand le panier arrive.
```

Structure : **en tant que** (qui), **je veux** (quoi), **afin de** (pourquoi). Le « pourquoi » est essentiel : il aide l'équipe à trouver la meilleure solution et le Product Owner à prioriser.

## Les critères d'acceptation

Une story s'accompagne de **critères d'acceptation** qui précisent quand elle est réalisée :

```text
- Le client voit les créneaux disponibles pour les 7 prochains jours.
- Un créneau complet n'est pas sélectionnable.
- Le créneau choisi apparaît dans l'email de confirmation.
- Le client peut modifier son créneau jusqu'à la veille 18 h.
```

On les écrit souvent sous la forme **Étant donné… Quand… Alors…** :
« Étant donné un créneau complet, quand le client consulte les créneaux, alors ce créneau apparaît grisé. »

## Les qualités d'une bonne story (INVEST)

| Lettre | Qualité |
|---|---|
| I | **Indépendante** des autres autant que possible |
| N | **Négociable** : le détail se discute avec l'équipe |
| V | **Valeur** pour un utilisateur ou le client |
| E | **Estimable** par l'équipe |
| S | **Small** : assez petite pour tenir dans un sprint |
| T | **Testable** grâce aux critères d'acceptation |

Une story trop grosse (une **epic**) se découpe : « gérer les abonnements » devient « souscrire un abonnement », « suspendre pendant les vacances », « résilier ».

## Découper une story

Plusieurs façons de découper :

- par **étape du parcours** (consulter, commander, payer) ;
- par **règle métier** (paiement par carte d'abord, puis par virement) ;
- par **type d'utilisateur** (client particulier, puis entreprise) ;
- par **niveau de sophistication** (version simple, puis enrichie).

## À retenir

- Une user story : en tant que, je veux, afin de ; le pourquoi guide les choix.
- Les critères d'acceptation précisent quand la story est réalisée (étant donné, quand, alors).
- INVEST résume les qualités d'une bonne story.
- Une epic se découpe par étape, règle, type d'utilisateur ou sophistication.

## Exercices

### Exercice 1 — Rédiger une story

Rédigez une user story et trois critères d'acceptation pour le besoin suivant : un producteur veut indiquer chaque semaine les légumes qu'il peut fournir.

```solution-text
« En tant que producteur, je veux indiquer chaque semaine les légumes et quantités disponibles,
afin que les paniers soient composés avec ma production réelle. »
Critères :
- Le producteur peut saisir légume, quantité et unité jusqu'au mercredi 12 h.
- Une quantité négative ou vide est refusée avec un message clair.
- Après validation, l'équipe Panier Vert voit le récapitulatif de tous les producteurs.
```
"""

M2_L3 = r"""
## Prioriser le backlog

Le backlog contient toujours plus d'idées que l'équipe ne peut en réaliser. Le Product Owner doit **ordonner** les éléments pour livrer d'abord ce qui a le plus de valeur.

## La méthode MoSCoW

| Catégorie | Signification | Exemple Panier Vert |
|---|---|---|
| **Must have** | Indispensable | Commander et payer un panier |
| **Should have** | Important mais pas vital | Modifier son créneau |
| **Could have** | Souhaitable si le temps le permet | Recettes associées au panier |
| **Won't have (this time)** | Pas pour cette fois | Programme de fidélité |

La catégorie **Won't have** est précieuse : elle rend explicite ce qu'on ne fera pas, ce qui rassure l'équipe et clarifie les attentes.

## Valeur et effort

Une autre méthode simple croise la **valeur** pour l'utilisateur et l'**effort** de réalisation :

| | Effort faible | Effort élevé |
|---|---|---|
| **Valeur élevée** | À faire en premier (gains rapides) | À planifier |
| **Valeur faible** | À faire si le temps le permet | À éviter |

## Estimer en points

Les équipes Scrum estiment souvent la taille des stories en **points**, une unité relative (et non en heures). On compare les stories entre elles : une story estimée à 5 est environ deux fois plus grosse qu'une story à 3 (souvent selon une suite proche de Fibonacci : 1, 2, 3, 5, 8, 13). Le **planning poker** permet d'estimer collectivement : chacun montre sa carte en même temps, puis on discute des écarts.

L'intérêt n'est pas la précision du chiffre, mais la **discussion** : quand un développeur vote 2 et un autre 13, c'est souvent qu'ils n'ont pas compris la story de la même façon.

## L'affinage du backlog

L'**affinage** (*refinement*) est une activité continue : l'équipe et le Product Owner détaillent, découpent et estiment les prochains éléments du backlog, pour que les deux ou trois prochains sprints soient bien préparés. Les éléments lointains restent volontairement peu détaillés : ils changeront peut-être.

## À retenir

- Le Product Owner ordonne le backlog pour livrer d'abord la plus grande valeur.
- MoSCoW : must, should, could, won't ; la catégorie won't clarifie les attentes.
- La matrice valeur-effort repère les gains rapides.
- Les points estiment une taille relative ; l'affinage prépare les prochains sprints.

## Exercices

### Exercice 1 — Classer avec MoSCoW

Classez pour le lancement de Panier Vert : (a) paiement par carte ; (b) partage du panier sur les réseaux sociaux ; (c) email de confirmation de commande ; (d) application pour montre connectée ; (e) annulation d'une commande jusqu'à la veille.

```solution-text
(a) Must : sans paiement, pas de commande.
(c) Must : le client doit être rassuré et informé.
(e) Should : important pour la satisfaction, mais un contournement manuel est possible au début.
(b) Could : utile pour la visibilité, pas indispensable.
(d) Won't : sans intérêt pour la première version.
```
"""

M3_L1 = r"""
## La planification du sprint

Au début de chaque sprint, l'équipe Scrum répond à trois questions lors de la **planification** :

1. **Pourquoi** ce sprint a-t-il de la valeur ? Le Product Owner propose un **objectif de sprint**.
2. **Quoi** peut être réalisé ? Les développeurs choisissent les éléments du backlog qu'ils pensent pouvoir terminer.
3. **Comment** sera-t-il réalisé ? Ils découpent les éléments en tâches.

```text
Objectif du sprint 3 : un client peut commander un panier et choisir son créneau
de livraison, du début à la fin, sur téléphone.
Stories retenues : choix du créneau (5 points), confirmation par email (3),
affichage mobile du panier (3), correction du bug de paiement (2). Total : 13 points.
```

L'objectif de sprint donne du **sens** et de la souplesse : si une story s'avère plus complexe que prévu, l'équipe peut ajuster le contenu avec le Product Owner tout en visant l'objectif.

## La vélocité

La **vélocité** est le nombre de points terminés lors des sprints précédents. Si l'équipe a terminé 12, 14 et 13 points sur ses trois derniers sprints, viser environ 13 points est raisonnable. La vélocité sert à **planifier**, jamais à comparer des équipes entre elles ou à mettre la pression : chaque équipe a sa propre échelle de points.

## La capacité

Avant de s'engager, l'équipe vérifie sa **capacité** : congés, jours fériés, formations, réunions importantes. Si un développeur est absent la moitié du sprint, on prévoit moins.

## La définition de « terminé »

Une story n'est terminée que si elle respecte la **définition de « terminé »** partagée par toute l'équipe :

```text
- Le code est relu par un autre développeur.
- Les tests automatisés passent.
- Les critères d'acceptation sont vérifiés.
- La fonctionnalité est déployée sur l'environnement de test.
- Le Product Owner l'a vue.
```

Sans définition commune, « presque fini » devient la norme, et les problèmes s'accumulent avant le lancement.

## À retenir

- La planification répond à pourquoi (objectif du sprint), quoi et comment.
- L'objectif du sprint donne du sens et de la souplesse.
- La vélocité aide à planifier, jamais à comparer des équipes ; on tient compte de la capacité.
- La définition de « terminé » fixe les critères de qualité partagés.

## Exercices

### Exercice 1 — Planifier selon la vélocité

Vélocités passées : 18, 16, 20 points. Pour le prochain sprint, un développeur sur quatre sera absent la moitié du temps. Combien de points viser environ ? Justifiez.

```solution-text
Vélocité moyenne : (18 + 16 + 20) / 3 = 18 points. Un développeur sur quatre absent la moitié du temps
représente environ 1/8 de la capacité en moins (12,5 %). 18 x 0,875 ≈ 16 points. L'équipe peut viser
environ 15 à 16 points, en gardant un objectif de sprint clair.
```
"""

M3_L2 = r"""
## La mêlée quotidienne

La **mêlée quotidienne** (*daily scrum*) dure **15 minutes**, chaque jour, à la même heure. Les développeurs y inspectent leur progression vers l'objectif du sprint et adaptent leur plan pour la journée.

Un format souvent utilisé (mais pas obligatoire) : chacun dit ce qu'il a fait hier pour l'objectif, ce qu'il fera aujourd'hui, et s'il rencontre un obstacle. Beaucoup d'équipes préfèrent **faire le tour du tableau** : on passe en revue les éléments en cours plutôt que les personnes.

Les pièges à éviter :

- transformer la mêlée en **compte rendu au chef** ;
- lancer des **discussions techniques** longues (on les poursuit après, avec les seules personnes concernées) ;
- dépasser les 15 minutes.

## Le tableau du sprint

Le travail du sprint est rendu **visible** sur un tableau, physique ou numérique :

```text
À faire          | En cours            | En test            | Terminé
Email de confirm.| Choix du créneau    | Affichage mobile   | Bug de paiement
                 | (Hugo)              | (Sarah)            |
```

D'un coup d'œil, chacun voit l'avancement et les blocages.

## Le burndown chart

Le **burndown chart** (graphique d'avancement descendant) montre le travail restant jour après jour. Une ligne idéale descend régulièrement jusqu'à zéro à la fin du sprint. Si la courbe réelle stagne, c'est un signal : une story est bloquée ou plus complexe que prévu. Camille en parle à la mêlée pour que l'équipe s'organise.

## Lever les obstacles

Le Scrum Master aide l'équipe à éliminer ses **obstacles** : un accès manquant au système de paiement, une décision qui tarde, une réunion qui interrompt constamment. Camille tient une liste des obstacles et vérifie chaque jour leur avancement. Son rôle n'est pas de tout résoudre elle-même, mais de faire en sorte que l'équipe puisse avancer.

## Protéger le sprint

Pendant le sprint, on évite de modifier l'objectif. Si la fondatrice arrive avec une nouvelle idée urgente, Camille l'invite à l'ajouter au backlog produit pour un prochain sprint. Seule une situation exceptionnelle (l'objectif du sprint devient obsolète) justifie d'annuler un sprint, décision qui revient au Product Owner.

## À retenir

- La mêlée quotidienne dure 15 minutes et synchronise l'équipe vers l'objectif du sprint.
- Le tableau rend le travail visible ; le burndown chart montre le travail restant.
- Le Scrum Master aide à lever les obstacles.
- Les nouvelles demandes vont dans le backlog produit, pas dans le sprint en cours.

## Exercices

### Exercice 1 — Améliorer une mêlée

La mêlée de l'équipe dure 40 minutes : chacun raconte en détail sa journée à Camille, et deux développeurs débattent de l'architecture. Proposez trois améliorations.

```solution-text
1. Recentrer sur l'objectif du sprint et faire le tour du tableau plutôt que des comptes rendus individuels.
2. Rappeler que la mêlée appartient aux développeurs : ils se parlent entre eux, pas à la Scrum Master.
3. Noter les sujets techniques et les traiter juste après, avec les seules personnes concernées,
   en tenant strictement les 15 minutes.
```
"""

M3_L3 = r"""
## La revue de sprint

À la fin du sprint, la **revue** réunit l'équipe Scrum et les parties prenantes (producteurs, service client, investisseurs). L'équipe **montre** l'incrément qui fonctionne, et non des diapositives. Puis on discute : qu'avons-nous appris ? Que faut-il changer dans le backlog ?

```text
Revue du sprint 3 :
- Démonstration : commande d'un panier avec choix du créneau, sur téléphone.
- Retour des producteurs : ils veulent connaître le nombre de paniers dès le jeudi.
- Retour du service client : prévoir l'annulation, beaucoup de questions attendues.
- Décision du Product Owner : les deux sujets remontent dans le backlog.
```

La revue est un moment de **collaboration**, pas un examen. Les retours sont précieux : ils évitent de construire un produit que personne n'utilise.

## La rétrospective

La **rétrospective** clôt le sprint. L'équipe Scrum (sans les parties prenantes) réfléchit à sa **façon de travailler** : interactions, outils, qualité, définition de « terminé ». Elle repère ce qui a bien marché, ce qui peut s'améliorer, et choisit une ou deux **actions concrètes** pour le sprint suivant.

Un format simple :

| Ce qui a bien marché | Ce qui peut s'améliorer | Actions |
|---|---|---|
| Entraide sur le bug de paiement | Tests faits trop tard | Écrire les tests en même temps que le code |
| Revue riche en retours | Trop de réunions le mardi | Regrouper les réunions le lundi après-midi |

## Les règles d'une bonne rétrospective

- **Bienveillance** : on parle des situations et des processus, pas des personnes.
- **Confidentialité** : ce qui se dit reste dans l'équipe.
- **Peu d'actions** mais réalisées : deux actions tenues valent mieux que dix oubliées.
- **Suivi** : on commence chaque rétrospective par le bilan des actions précédentes.
- **Variété** : changer de format régulièrement (météo de l'équipe, start-stop-continue, ligne du temps) évite la routine.

## Le cycle recommence

Après la rétrospective, un nouveau sprint commence immédiatement par sa planification. Ce rythme régulier crée une **cadence** : l'équipe livre de la valeur toutes les deux semaines et s'améliore à chaque cycle.

## À retenir

- La revue montre l'incrément aux parties prenantes et adapte le backlog.
- La rétrospective améliore la façon de travailler de l'équipe.
- Bienveillance, confidentialité, peu d'actions, suivi et variété font une bonne rétrospective.
- Les sprints s'enchaînent avec une cadence régulière.

## Exercices

### Exercice 1 — Animer une rétrospective

Pendant le sprint, plusieurs stories ont été terminées le dernier jour, sans temps pour les tester. Proposez deux actions concrètes à décider en rétrospective.

```solution-text
1. Limiter le nombre de stories en cours en même temps (par exemple deux maximum) pour terminer
   avant de commencer.
2. Ajouter à la définition de « terminé » que les tests sont écrits et passent avant de déplacer
   une story en « Terminé », et viser un objectif de sprint un peu moins ambitieux.
On vérifiera au début de la prochaine rétrospective si ces actions ont été appliquées.
```
"""

M4_L1 = r"""
## Kanban, la gestion du flux

**Kanban** (mot japonais signifiant « étiquette » ou « carte ») vient de l'industrie automobile, notamment du système de production de Toyota. Appliqué au travail intellectuel, il consiste à **visualiser** le travail et à **limiter** le travail en cours pour améliorer le flux.

Contrairement à Scrum, Kanban n'impose ni sprints ni rôles : on part de l'organisation existante et on l'améliore progressivement. Il convient bien aux activités au **flux continu** : service client, maintenance, marketing, traitement de demandes.

Chez Panier Vert, Camille l'utilise pour l'équipe support qui traite les demandes des clients et des producteurs.

## Le tableau Kanban

Chaque colonne représente une étape du processus, chaque carte une tâche :

```text
À faire (5)    | En cours (3 max) | En attente client | Terminé
Remboursement  | Livraison ratée  | Adresse à valider | Producteur inscrit
Mot de passe   | Facture erronée  |                   | Panier modifié
Question prix  |                  |                   |
```

Le tableau rend visibles les **goulots d'étranglement** : si la colonne « En attente client » déborde, il faut revoir la manière de solliciter les clients.

## Limiter le travail en cours

La règle la plus importante de Kanban : **limiter le nombre de tâches en cours** (limite WIP, *work in progress*). Au-delà de la limite, on ne commence pas une nouvelle tâche : on aide à terminer celles en cours.

Pourquoi ? Commencer beaucoup de tâches en même temps donne l'illusion d'avancer, mais chaque changement de tâche fait perdre du temps et rien n'est terminé. « Arrêter de commencer, commencer à terminer » résume l'idée.

## Les principes de Kanban

- Partir de ce que l'on fait aujourd'hui.
- Visualiser le flux de travail.
- Limiter le travail en cours.
- Gérer et mesurer le flux.
- Rendre les règles explicites (quand une carte est-elle « terminée » ?).
- S'améliorer en continu, collectivement.

## À retenir

- Kanban visualise le travail et limite le travail en cours pour améliorer le flux.
- Il n'impose ni sprints ni rôles et convient aux activités au flux continu.
- Le tableau révèle les goulots d'étranglement.
- La limite WIP pousse à terminer avant de commencer.

## Exercices

### Exercice 1 — Concevoir un tableau

Concevez le tableau Kanban d'une équipe marketing qui produit des contenus (articles, publications) : nommez les colonnes et proposez une limite de travail en cours pour l'une d'elles.

```solution-text
Colonnes : Idées | À rédiger | Rédaction (limite 3) | Relecture (limite 2) | Prêt à publier | Publié.
La limite de 3 en rédaction évite de commencer de nombreux contenus sans les terminer ; la limite de 2
en relecture signale vite si la relecture devient un goulot d'étranglement.
```
"""

M4_L2 = r"""
## Mesurer le flux

Kanban s'appuie sur quelques indicateurs simples :

| Indicateur | Définition | Exemple |
|---|---|---|
| **Délai de traversée** (*lead time*) | Temps entre la demande et la livraison | Une demande client traitée en 2 jours en moyenne |
| **Temps de cycle** (*cycle time*) | Temps entre le début du travail et la fin | 4 heures de travail effectif |
| **Débit** (*throughput*) | Nombre de tâches terminées par période | 35 demandes traitées par semaine |
| **Travail en cours** | Nombre de tâches commencées non terminées | 6 en moyenne |

Ces indicateurs sont liés : à débit constant, plus il y a de travail en cours, plus le délai de traversée s'allonge.

## Le diagramme de flux cumulé

Le **diagramme de flux cumulé** montre, jour après jour, le nombre de tâches dans chaque colonne. Une bande qui s'élargit signale une accumulation : par exemple, la bande « En attente client » grossit, ce qui indique un blocage à cette étape.

## Les classes de service

Toutes les demandes n'ont pas la même urgence. Kanban permet de définir des **classes de service** :

- **urgent** (livraison non reçue le jour même) : traité immédiatement, une seule à la fois ;
- **date fixe** (préparer la communication de Noël) : planifié selon l'échéance ;
- **standard** : premier arrivé, premier servi ;
- **sans urgence** (amélioration d'une page d'aide) : quand le flux le permet.

## Les réunions Kanban

Kanban n'impose pas de réunions, mais beaucoup d'équipes pratiquent :

- un **point quotidien** devant le tableau, de droite à gauche (on commence par ce qui est presque terminé) ;
- une **revue du flux** régulière pour analyser les indicateurs ;
- une **rétrospective** pour améliorer le processus.

## Scrum ou Kanban ?

| Scrum | Kanban |
|---|---|
| Sprints de durée fixe | Flux continu |
| Rôles définis | Rôles existants conservés |
| Changements entre les sprints | Changements à tout moment |
| Adapté au développement de produit | Adapté aux flux de demandes |

Beaucoup d'équipes combinent les deux (on parle parfois de **Scrumban**) : sprints et rétrospectives de Scrum, tableau et limites de travail en cours de Kanban.

## À retenir

- Délai de traversée, temps de cycle, débit et travail en cours mesurent le flux.
- Le diagramme de flux cumulé révèle les accumulations.
- Les classes de service traitent différemment les demandes selon leur urgence.
- Scrum convient au développement de produit, Kanban aux flux continus ; on peut les combiner.

## Exercices

### Exercice 1 — Interpréter des indicateurs

L'équipe support traite 30 demandes par semaine. Depuis un mois, le travail en cours est passé de 5 à 15 demandes en moyenne. Qu'arrive-t-il au délai de traversée et que conseillez-vous ?

```solution-text
À débit constant (30 par semaine), tripler le travail en cours allonge fortement le délai de traversée :
les clients attendent environ trois fois plus longtemps. Conseil : instaurer une limite de travail en cours
(par exemple 6), terminer les demandes commencées avant d'en prendre de nouvelles, et identifier la colonne
où les demandes s'accumulent pour traiter le goulot d'étranglement.
```
"""

M4_L3 = r"""
## Choisir ses outils

Les outils facilitent la collaboration, mais ne remplacent pas les pratiques. « Un fou avec un outil reste un fou », disent les praticiens agiles. Commencez simple : un tableau blanc et des post-it fonctionnent très bien pour une équipe réunie.

Pour une équipe distribuée ou plus grande, des outils numériques existent : **Trello** (tableaux simples), **Jira** (très utilisé par les équipes de développement), **Asana**, **Monday**, **Notion**, **ClickUp**, **GitHub Projects** ou **Azure DevOps**. Ils proposent tableaux, backlogs, estimations et graphiques.

## Critères de choix

- **Simplicité** : l'équipe l'adoptera-t-elle facilement ?
- **Adéquation** à la méthode (Scrum, Kanban ou les deux).
- **Intégrations** avec les outils existants (messagerie, gestion du code, agenda).
- **Coût** et **conformité** (hébergement des données, RGPD).

Camille choisit un outil de tableau simple pour l'équipe support et l'outil de suivi déjà intégré à la plateforme de code pour les développeurs.

## Les outils de communication

- Une **messagerie** d'équipe avec des canaux par sujet, pour éviter les emails internes.
- La **visioconférence** pour les événements Scrum à distance.
- Un **espace documentaire** partagé pour la note de cadrage, les décisions et la définition de « terminé ».
- Un **tableau blanc collaboratif** en ligne pour les rétrospectives à distance.

## Les bonnes pratiques à distance

- Garder des **horaires communs** pour les événements.
- Allumer les caméras lors des rétrospectives, pour mieux percevoir les réactions.
- **Écrire** davantage : décisions, comptes rendus, critères d'acceptation.
- Prévoir des moments **informels** : la confiance se construit aussi en dehors des réunions.

## Les indicateurs à partager

Un tableau de bord simple, visible par tous, rassemble : objectif du produit, objectif du sprint en cours, avancement (burndown ou flux), date de la prochaine livraison, principaux risques. Les parties prenantes y trouvent les réponses à leurs questions sans multiplier les réunions.

## À retenir

- Les outils soutiennent les pratiques mais ne les remplacent pas ; commencez simple.
- Choisissez selon la simplicité, la méthode, les intégrations, le coût et la conformité.
- Messagerie, visioconférence, espace documentaire et tableau collaboratif complètent le dispositif.
- À distance : horaires communs, écrit, moments informels et tableau de bord partagé.

## Exercices

### Exercice 1 — Choisir un outil

Une association de cinq bénévoles organise un festival et veut suivre ses tâches. Elle n'a pas de budget. Quel type d'outil conseillez-vous et comment l'organiser ?

```solution-text
Un outil de tableau simple et gratuit (ou un tableau partagé dans un tableur), en mode Kanban :
colonnes « À faire », « En cours (limite 2 par personne) », « En attente », « Terminé », une carte par
tâche avec responsable et échéance. Un point de 15 minutes par semaine devant le tableau suffit. Inutile
de choisir un outil complexe : l'adoption par tous compte davantage que les fonctionnalités.
```
"""

M5_L1 = r"""
## Identifier les risques

Un **risque** est un événement incertain qui, s'il se produit, a un effet sur le projet. Camille organise un atelier avec l'équipe pour les lister, en se posant des questions simples : qu'est-ce qui pourrait nous empêcher d'atteindre l'objectif ? Qu'est-ce qui nous inquiète ?

## Évaluer : probabilité et impact

Chaque risque est évalué selon sa **probabilité** et son **impact**, par exemple de 1 à 3 :

| Risque | Probabilité | Impact | Criticité |
|---|---|---|---|
| Pas assez de producteurs au lancement | 2 | 3 | 6 |
| Retard de validation du prestataire de paiement | 2 | 3 | 6 |
| Départ d'un développeur | 1 | 3 | 3 |
| Mauvaise météo réduisant les récoltes | 2 | 2 | 4 |

La **criticité** (probabilité x impact) permet de prioriser les risques à traiter.

## Les stratégies de traitement

| Stratégie | Exemple |
|---|---|
| **Éviter** | Retirer du périmètre une fonctionnalité risquée |
| **Réduire** | Recruter 30 producteurs pour en avoir au moins 20 actifs |
| **Transférer** | Assurance, sous-traitance à un prestataire spécialisé |
| **Accepter** | Surveiller la météo et ajuster la composition des paniers |

Pour chaque risque critique, on désigne un **responsable** et une **action** datée.

## Le registre des risques

Le **registre des risques** rassemble les risques, leur évaluation, la stratégie, le responsable et l'état. Il se revoit régulièrement : en agile, à chaque revue ou rétrospective. Certains risques disparaissent, d'autres apparaissent.

## L'agilité réduit certains risques

Livrer souvent réduit le risque principal de beaucoup de projets : **construire un produit que personne ne veut**. Chaque revue confronte le produit à la réalité. Les risques techniques sont aussi traités tôt : Camille fait intégrer le paiement dès le deuxième sprint pour découvrir les difficultés rapidement, plutôt qu'à la veille du lancement.

## Les problèmes, risques réalisés

Quand un risque se réalise, il devient un **problème** à résoudre. La démarche : analyser les causes (méthode des « 5 pourquoi » : demander pourquoi cinq fois de suite pour remonter à la cause profonde), décider d'une action, informer les parties prenantes concernées.

## À retenir

- Un risque est incertain ; on l'évalue par sa probabilité et son impact.
- Éviter, réduire, transférer ou accepter ; chaque risque critique a un responsable et une action.
- Le registre des risques se revoit régulièrement.
- L'agilité réduit le risque de construire un produit inutile ; les 5 pourquoi aident face à un problème.

## Exercices

### Exercice 1 — Traiter un risque

Risque : « Le prestataire de paiement met plus de six semaines à valider le compte de Panier Vert. » Évaluez-le et proposez une stratégie avec une action concrète.

```solution-text
Probabilité 2, impact 3 : criticité 6, risque prioritaire (pas de paiement, pas de lancement).
Stratégie : réduire. Action : lancer la demande de validation dès cette semaine (responsable : Camille),
préparer tous les documents demandés, et identifier un second prestataire en solution de secours.
Le registre sera mis à jour à chaque revue de sprint.
```
"""

M5_L2 = r"""
## Communiquer avec les parties prenantes

Un projet réussi est aussi un projet bien **communiqué**. Les parties prenantes veulent savoir où en est le projet, sans être noyées d'informations. Camille adapte sa communication selon la cartographie établie au cadrage.

## Le plan de communication

| Public | Information | Format | Fréquence |
|---|---|---|---|
| Fondatrice (Product Owner) | Tout | Échanges directs, événements Scrum | Quotidienne |
| Investisseurs | Jalons, budget, risques majeurs | Point de 30 min + note écrite | Mensuelle |
| Producteurs | Ce qui les concerne, tests | Revue de sprint, messages | Tous les sprints |
| Service client | Nouveautés à expliquer | Réunion courte + fiche | À chaque livraison |

## Le rapport d'avancement

Un rapport d'avancement efficace tient sur une page :

```text
Projet Panier Vert - point du 15 avril
Météo : jaune (en bonne voie, un risque à surveiller)
Réalisé : commande et paiement fonctionnels, 18 producteurs inscrits sur 20 visés
Prochaine étape : choix du créneau et annulation (sprint 6)
Risques : validation définitive du prestataire de paiement attendue sous 15 jours
Besoin de décision : ouvrir la livraison le mercredi en plus du samedi ?
Budget : 58 % consommé pour 55 % du temps écoulé
```

La **météo** (vert, jaune, rouge) donne en un coup d'œil l'état du projet. La rubrique **besoin de décision** évite que des questions restent en suspens.

## Suivre le budget et le délai

En agile, le périmètre détaillé évolue, mais le budget et le délai sont souvent fixes. Camille compare régulièrement la **consommation du budget** au **temps écoulé** et à la **valeur livrée**. Si 80 % du budget est dépensé pour 50 % des fonctionnalités indispensables, il faut alerter tôt et revoir le périmètre avec le Product Owner.

## Le lancement et la clôture

Le **lancement** se prépare : communication, formation du service client, plan en cas d'incident, indicateurs à surveiller les premiers jours. Après le lancement, un **bilan de projet** (ou rétrospective de projet) rassemble les enseignements : ce qui a fonctionné, ce qu'il faudra faire différemment au prochain projet. Ces leçons sont partagées avec l'organisation.

## Le rôle humain du chef de projet

Au-delà des outils, Camille veille à l'**ambiance** de l'équipe, reconnaît les réussites, protège l'équipe des sollicitations inutiles et facilite les décisions. Un projet est avant tout une aventure collective.

## À retenir

- Un plan de communication adapte l'information à chaque partie prenante.
- Le rapport d'avancement tient sur une page avec météo, réalisé, risques et décisions attendues.
- On compare consommation du budget, temps écoulé et valeur livrée pour alerter tôt.
- Lancement préparé, bilan de projet partagé et attention portée à l'équipe.

## Exercices

### Exercice 1 — Alerter à temps

À mi-projet, 65 % du budget est consommé et seules 40 % des fonctionnalités indispensables sont terminées. Rédigez la rubrique « Météo » et « Besoin de décision » du rapport de Camille.

```solution-text
Météo : rouge. Au rythme actuel, le budget sera épuisé avant la fin des fonctionnalités indispensables.
Besoin de décision : choisir entre (1) réduire le périmètre du lancement aux fonctionnalités vraiment
indispensables (reporter l'annulation en ligne et les recettes), (2) décaler la date de lancement de
six semaines, ou (3) augmenter le budget de 25 000 €. Recommandation : option 1, décision attendue
avant le prochain sprint.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez préparer le **lancement agile d'un projet** de votre choix : une application, un événement, une campagne marketing, l'ouverture d'un commerce, ou Panier Vert. Comptez environ deux heures.

## Étape 1 : note de cadrage

Rédigez une note d'une page : pourquoi, objectif SMART, périmètre, hors périmètre, délai, budget, trois risques principaux.

## Étape 2 : parties prenantes

Cartographiez au moins cinq parties prenantes selon leur pouvoir et leur intérêt, avec l'action de communication adaptée.

## Étape 3 : backlog

- Rédigez **dix user stories** avec le format « en tant que, je veux, afin de ».
- Ajoutez des critères d'acceptation à trois d'entre elles.
- Classez-les avec **MoSCoW** et définissez votre **MVP**.
- Estimez-les en points.

## Étape 4 : premier sprint

- Rédigez l'**objectif du premier sprint**.
- Choisissez les stories du sprint.
- Écrivez votre **définition de « terminé »**.
- Préparez l'agenda des quatre événements avec leurs durées.

## Étape 5 : pilotage

- Concevez le **tableau** de l'équipe (colonnes et limites de travail en cours).
- Remplissez un **registre des risques** (criticité, stratégie, responsable, action).
- Rédigez un modèle de **rapport d'avancement** d'une page.

## Étape 6 : présentation

Présentez votre dossier en cinq minutes à une personne qui ne connaît pas le projet (collègue, proche, autre apprenant). Si elle comprend l'objectif, le MVP et le premier sprint sans poser de questions, votre cadrage est clair. Notez ses questions : elles révèlent les zones floues à préciser dans la note de cadrage ou le backlog.

## À retenir

- Un projet agile se lance avec un cadrage, un backlog priorisé, un premier sprint préparé et des outils de pilotage.
- Le MVP et l'objectif de sprint donnent le cap.
- Risques et communication se préparent dès le départ.

## Corrigé indicatif

```solution-text
Un dossier réussi contient : une note de cadrage avec un objectif chiffré et un hors-périmètre explicite ;
une cartographie pouvoir-intérêt ; dix stories au bon format avec un « afin de » qui exprime une vraie
valeur ; des critères d'acceptation testables ; un classement MoSCoW cohérent avec le MVP ; un objectif de
sprint compréhensible par un non-spécialiste ; une définition de « terminé » vérifiable ; un tableau avec
au moins une limite de travail en cours ; trois risques évalués avec responsable et action ; un rapport
d'avancement avec météo et besoin de décision. Erreurs fréquentes : stories sans « afin de », MVP trop
ambitieux, sprint sans objectif.
```

Bravo : vous savez maintenant cadrer, organiser et piloter un projet de manière agile.
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce qui distingue un projet des opérations courantes ?", None,
     ["Il est permanent", "Il est temporaire et vise un objectif unique", "Il n'a pas de budget", "Il n'a pas d'équipe"], [1],
     "Un projet a un début, une fin et un objectif unique ; les opérations se répètent."),
    ("multiple", "Quelles sont les trois contraintes du triangle de projet ?", None,
     ["Périmètre", "Délai", "Coût", "Logo"], [0, 1, 2],
     "Périmètre, délai et coût sont liés ; la qualité dépend de leur équilibre."),
    ("single", "L'approche agile convient surtout quand :", None,
     ["Le besoin est stable et connu", "Le besoin est incertain ou évolue", "Il n'y a pas de client", "Le budget est illimité"], [1],
     "Les livraisons fréquentes permettent d'ajuster le produit au fil des retours."),
    ("single", "Que contient la rubrique « hors périmètre » d'une note de cadrage ?", None,
     ["Les risques", "Ce que le projet ne fera pas", "Le budget", "Les noms de l'équipe"], [1],
     "Rendre explicite ce qui est exclu évite les malentendus et les ajouts incessants."),
    ("single", "Qu'est-ce qu'un MVP ?", None,
     ["La version la plus complète", "La plus petite version utile qui permet d'apprendre",
      "Un prototype jetable sans valeur", "Un document de cadrage"], [1],
     "Le produit minimum viable apporte de la valeur et permet d'apprendre vite des vrais utilisateurs."),
    ("single", "Une partie prenante à fort pouvoir et fort intérêt doit être :", None,
     ["Ignorée", "Associée étroitement", "Informée une fois par an", "Exclue des décisions"], [1],
     "La cartographie pouvoir-intérêt guide le niveau d'implication de chaque partie prenante."),
    ("single", "Le Manifeste agile valorise davantage :", None,
     ["Les processus et outils", "Les individus et leurs interactions", "La documentation exhaustive", "Le suivi strict du plan"], [1],
     "Individus et interactions, logiciel qui fonctionne, collaboration et adaptation sont valorisés davantage."),
    ("true_false", "Agile signifie travailler sans plan.", None,
     ["Vrai", "Faux"], [1],
     "Faux : les équipes agiles planifient souvent, sur des horizons courts, avec une forte discipline."),
    ("single", "Qu'est-ce qu'un incrément ?", None,
     ["Un document de spécification", "Un résultat utilisable livré à la fin d'une itération", "Une réunion", "Une augmentation de budget"], [1],
     "Chaque itération livre un incrément utilisable, montré aux utilisateurs pour ajuster la suite."),
    ("multiple", "Quels sont des cadres ou méthodes agiles ?", None,
     ["Scrum", "Kanban", "Extreme Programming", "Le cycle en V strict"], [0, 1, 2],
     "Le cycle en V est une approche prédictive ; Scrum, Kanban et XP sont agiles."),
]

QUIZ_M2 = [
    ("single", "Quelle est la durée maximale d'un sprint Scrum ?", None,
     ["Une semaine", "Un mois", "Trois mois", "Un an"], [1],
     "Le Guide Scrum fixe la durée d'un sprint à un mois au plus ; deux semaines est fréquent."),
    ("single", "Qui ordonne le backlog produit ?", None,
     ["Le Scrum Master", "Le Product Owner", "Les développeurs", "Le client final"], [1],
     "Le Product Owner maximise la valeur du produit en ordonnant le backlog."),
    ("single", "Quel est le rôle du Scrum Master ?", None,
     ["Donner des ordres", "Faire appliquer Scrum, lever les obstacles, aider l'équipe à s'améliorer", "Rédiger le code",
      "Fixer les salaires"], [1],
     "Le Scrum Master est un facilitateur au service de l'équipe et de l'organisation."),
    ("multiple", "Quels sont les événements Scrum ?", None,
     ["Planification du sprint", "Mêlée quotidienne", "Revue et rétrospective", "Comité de direction annuel"], [0, 1, 2],
     "Le sprint contient la planification, la mêlée quotidienne, la revue et la rétrospective."),
    ("single", "Quel engagement est associé à l'incrément ?", None,
     ["L'objectif du produit", "La définition de « terminé »", "Le budget", "La vélocité"], [1],
     "La définition de « terminé » fixe les critères de qualité de l'incrément."),
    ("single", "Quelle est la structure d'une user story ?", None,
     ["Qui, quand, où", "En tant que, je veux, afin de", "Problème, solution, prix", "Titre, date, auteur"], [1],
     "Le « afin de » exprime la valeur et aide à prioriser et à concevoir la solution."),
    ("single", "À quoi servent les critères d'acceptation ?", None,
     ["À fixer le prix", "À préciser quand la story est réalisée", "À désigner le responsable", "À estimer les points"], [1],
     "Ils rendent la story testable : étant donné, quand, alors."),
    ("single", "Dans INVEST, que signifie le S ?", None,
     ["Sécurisée", "Small : assez petite pour un sprint", "Signée", "Stable"], [1],
     "Une story doit tenir dans un sprint ; une epic se découpe."),
    ("single", "Dans MoSCoW, la catégorie « Won't have » signifie :", None,
     ["Indispensable", "Pas pour cette fois", "Souhaitable", "Importante"], [1],
     "Elle rend explicite ce qui ne sera pas fait dans cette version."),
    ("single", "Pourquoi estimer en points plutôt qu'en heures ?", None,
     ["C'est plus précis", "Les points mesurent une taille relative et favorisent la discussion",
      "C'est obligatoire", "Pour facturer le client"], [1],
     "Comparer les stories entre elles et discuter des écarts d'estimation compte plus que le chiffre."),
]

QUIZ_M3 = [
    ("single", "À quelles questions répond la planification du sprint ?", None,
     ["Qui, combien, où", "Pourquoi, quoi, comment", "Quand, combien, pourquoi pas", "Budget, salaires, locaux"], [1],
     "Objectif du sprint (pourquoi), éléments choisis (quoi) et plan de réalisation (comment)."),
    ("single", "À quoi sert la vélocité ?", None,
     ["À comparer les équipes", "À planifier les sprints suivants", "À évaluer chaque développeur", "À fixer les primes"], [1],
     "Elle aide l'équipe à estimer ce qu'elle peut faire ; elle ne compare jamais des équipes."),
    ("single", "Vélocités 12, 14 et 13 : combien de points viser environ ?", None,
     ["5", "13", "25", "39"], [1],
     "La moyenne est d'environ 13 points, à ajuster selon la capacité du sprint."),
    ("single", "Combien de temps dure la mêlée quotidienne ?", None,
     ["5 minutes", "15 minutes", "1 heure", "Une demi-journée"], [1],
     "La mêlée quotidienne dure 15 minutes, chaque jour à la même heure."),
    ("single", "Que montre un burndown chart ?", None,
     ["Le budget", "Le travail restant jour après jour", "Les congés", "Les salaires"], [1],
     "Une courbe qui stagne signale un blocage ou une story plus complexe que prévu."),
    ("single", "La fondatrice arrive avec une idée urgente en plein sprint. Que faire ?", None,
     ["L'ajouter au sprint immédiatement", "L'ajouter au backlog produit pour un prochain sprint",
      "L'ignorer", "Arrêter le sprint"], [1],
     "On protège l'objectif du sprint ; seule une situation exceptionnelle justifie une annulation."),
    ("single", "Que fait-on lors de la revue de sprint ?", None,
     ["On présente des diapositives", "On montre l'incrément qui fonctionne et on adapte le backlog",
      "On évalue les salariés", "On fixe le budget annuel"], [1],
     "La revue est un moment de collaboration avec les parties prenantes autour du produit réel."),
    ("single", "Sur quoi porte la rétrospective ?", None,
     ["Le produit", "La façon de travailler de l'équipe", "Le budget", "Le recrutement"], [1],
     "Elle améliore interactions, outils, qualité et processus."),
    ("multiple", "Qu'est-ce qui fait une bonne rétrospective ?", None,
     ["La bienveillance", "Peu d'actions mais réalisées", "Le suivi des actions précédentes", "Désigner un coupable"], [0, 1, 2],
     "On parle des situations, pas des personnes, et on tient quelques actions concrètes."),
    ("true_false", "Une story peut être déclarée terminée sans respecter la définition de « terminé ».", None,
     ["Vrai", "Faux"], [1],
     "Faux : la définition de « terminé » s'applique à tous les éléments pour garantir la qualité."),
]

QUIZ_M4 = [
    ("single", "D'où vient Kanban ?", None,
     ["De l'industrie automobile japonaise", "Du football", "De la banque", "De la météo"], [0],
     "Kanban est issu du système de production de Toyota, puis appliqué au travail intellectuel."),
    ("single", "Quelle est la règle la plus importante de Kanban ?", None,
     ["Multiplier les tâches en cours", "Limiter le travail en cours", "Supprimer le tableau", "Travailler en sprints"], [1],
     "Limiter le travail en cours pousse à terminer avant de commencer et fluidifie le flux."),
    ("single", "Kanban impose-t-il des sprints et des rôles ?", None,
     ["Oui, comme Scrum", "Non, on part de l'organisation existante", "Seulement des rôles", "Seulement des sprints"], [1],
     "Kanban part de ce que l'on fait aujourd'hui et l'améliore progressivement."),
    ("single", "Que signifie « arrêter de commencer, commencer à terminer » ?", None,
     ["Ne rien faire", "Finir les tâches en cours avant d'en ouvrir de nouvelles", "Travailler la nuit", "Supprimer des tâches"], [1],
     "Les changements de tâche font perdre du temps ; terminer apporte de la valeur."),
    ("single", "Qu'est-ce que le délai de traversée (lead time) ?", None,
     ["Le temps entre la demande et la livraison", "Le nombre de tâches", "Le budget", "Le temps de réunion"], [0],
     "Il mesure l'attente totale vécue par le demandeur."),
    ("single", "À débit constant, si le travail en cours augmente, le délai de traversée :", None,
     ["Diminue", "Augmente", "Ne change pas", "Disparaît"], [1],
     "Plus de tâches en cours pour le même débit signifie une attente plus longue pour chacune."),
    ("single", "Que révèle une bande qui s'élargit dans un diagramme de flux cumulé ?", None,
     ["Une accumulation à cette étape", "Une baisse du budget", "Des congés", "Une meilleure qualité"], [0],
     "L'élargissement montre que les tâches s'accumulent : c'est un goulot d'étranglement."),
    ("multiple", "Quelles sont des classes de service possibles ?", None,
     ["Urgent", "Date fixe", "Standard", "Interdit de terminer"], [0, 1, 2],
     "Les classes de service traitent différemment les demandes selon leur urgence et leur échéance."),
    ("single", "Pour une équipe support au flux continu de demandes, on recommande plutôt :", None,
     ["Scrum strict", "Kanban", "Le cycle en V", "Aucune méthode"], [1],
     "Kanban convient aux flux continus ; Scrum au développement de produit par incréments."),
    ("single", "Quel principe s'applique au choix des outils ?", None,
     ["Prendre le plus complexe", "Les outils soutiennent les pratiques ; commencer simple",
      "Changer d'outil chaque mois", "Ne jamais utiliser d'outil"], [1],
     "Un tableau blanc peut suffire ; l'adoption par l'équipe compte plus que les fonctionnalités."),
]

QUIZ_M5 = [
    ("single", "Comment calcule-t-on la criticité d'un risque ?", None,
     ["Probabilité + coût", "Probabilité x impact", "Impact - délai", "Budget / équipe"], [1],
     "La criticité combine probabilité et impact pour prioriser les risques."),
    ("multiple", "Quelles sont les stratégies de traitement d'un risque ?", None,
     ["Éviter", "Réduire", "Transférer ou accepter", "Ignorer sans surveiller"], [0, 1, 2],
     "On évite, réduit, transfère ou accepte en surveillant, avec un responsable et une action."),
    ("single", "Souscrire une assurance correspond à quelle stratégie ?", None,
     ["Éviter", "Réduire", "Transférer", "Accepter"], [2],
     "L'assurance transfère tout ou partie des conséquences financières à un tiers."),
    ("single", "Quel risque l'agilité réduit-elle particulièrement ?", None,
     ["Construire un produit que personne ne veut", "Les pannes électriques", "Les impôts", "Les congés"], [0],
     "Les revues fréquentes confrontent le produit à la réalité des utilisateurs."),
    ("single", "À quoi sert la méthode des « 5 pourquoi » ?", None,
     ["À estimer les points", "À remonter à la cause profonde d'un problème", "À fixer le budget", "À recruter"], [1],
     "Demander pourquoi plusieurs fois de suite permet d'aller au-delà du symptôme."),
    ("single", "Que donne la « météo » d'un rapport d'avancement ?", None,
     ["La température extérieure", "L'état du projet en un coup d'œil", "Le nombre de réunions", "Le planning des congés"], [1],
     "Vert, jaune ou rouge résume la situation pour les parties prenantes."),
    ("single", "Pourquoi inclure une rubrique « besoin de décision » ?", None,
     ["Pour remplir la page", "Pour éviter que des questions restent en suspens", "Pour désigner un coupable", "Par obligation légale"], [1],
     "Elle sollicite explicitement les décideurs et accélère le projet."),
    ("single", "65 % du budget consommé pour 40 % des fonctionnalités indispensables : que faire ?", None,
     ["Attendre la fin", "Alerter tôt et proposer des options", "Cacher l'information", "Doubler les réunions"], [1],
     "Alerter tôt permet de revoir le périmètre, le délai ou le budget avant qu'il soit trop tard."),
    ("single", "À quoi sert le bilan de projet ?", None,
     ["À distribuer des primes", "À rassembler et partager les enseignements", "À clore le budget", "À choisir le prochain logo"], [1],
     "Les leçons tirées servent aux projets suivants de l'organisation."),
    ("single", "Que doit contenir le premier sprint du mini-projet ?", None,
     ["Un objectif de sprint clair", "Tout le backlog", "Aucun objectif", "Uniquement des réunions"], [0],
     "L'objectif du sprint donne le cap et du sens au travail choisi."),
]

MODULES = [
    {"position": 1, "title": "Comprendre la gestion de projet", "status": "published",
     "description": "Projet, approches prédictive et agile, cadrage et Manifeste agile.",
     "lessons": [
         ("projet-approches", "Projet et approches", "Triangle des contraintes, prédictif ou agile.", M1_L1, 20),
         ("cadrage", "Cadrer un projet", "Note de cadrage, parties prenantes, MVP.", M1_L2, 25),
         ("manifeste-agile", "Le Manifeste agile", "Valeurs, principes, itérations.", M1_L3, 20),
     ], "quiz": ("Quiz — Comprendre la gestion de projet", QUIZ_M1)},
    {"position": 2, "title": "Scrum et le backlog", "status": "published",
     "description": "Le cadre Scrum, les user stories et la priorisation.",
     "lessons": [
         ("scrum", "Le cadre Scrum", "Rôles, événements, artefacts.", M2_L1, 25),
         ("user-stories", "Les user stories", "Format, critères d'acceptation, INVEST.", M2_L2, 25),
         ("prioriser", "Prioriser et estimer", "MoSCoW, valeur-effort, points.", M2_L3, 20),
     ], "quiz": ("Quiz — Scrum et le backlog", QUIZ_M2)},
    {"position": 3, "title": "Vivre un sprint", "status": "published",
     "description": "Planification, mêlée quotidienne, revue et rétrospective.",
     "lessons": [
         ("planification", "La planification du sprint", "Objectif, vélocité, définition de « terminé ».", M3_L1, 20),
         ("pendant-sprint", "Pendant le sprint", "Mêlée, tableau, burndown, obstacles.", M3_L2, 20),
         ("revue-retro", "Revue et rétrospective", "Montrer, apprendre, s'améliorer.", M3_L3, 20),
     ], "quiz": ("Quiz — Vivre un sprint", QUIZ_M3)},
    {"position": 4, "title": "Kanban et outils", "status": "published",
     "description": "Visualiser le flux, limiter le travail en cours, mesurer et outiller.",
     "lessons": [
         ("kanban", "La méthode Kanban", "Tableau, limite WIP, principes.", M4_L1, 20),
         ("mesurer-flux", "Mesurer le flux", "Indicateurs, classes de service, Scrum ou Kanban.", M4_L2, 25),
         ("outils", "Les outils du projet agile", "Choisir, communiquer, travailler à distance.", M4_L3, 20),
     ], "quiz": ("Quiz — Kanban et outils", QUIZ_M4)},
    {"position": 5, "title": "Piloter le projet", "status": "published",
     "description": "Risques, communication, budget et mini-projet.",
     "lessons": [
         ("risques", "Gérer les risques", "Évaluer, traiter, registre.", M5_L1, 20),
         ("communication", "Communiquer et suivre", "Plan de communication, rapport, budget.", M5_L2, 20),
         ("mini-projet", "Mini-projet : lancer un projet agile", "Cadrage, backlog, premier sprint.", M5_L3, 40),
     ], "quiz": ("Quiz — Piloter le projet", QUIZ_M5)},
]
