"""Contenu de la formation « Manager une première équipe » (SMK Academy).

Fil rouge : Aïcha, conseillère clientèle promue responsable d'une équipe de six conseillers dans le
service client d'une mutuelle à Nantes. Elle manage désormais ses anciens collègues.
`scripts/build_seed.py --content management --json` produit content/build/management.json.
"""

COURSE = {
    "slug": "management",
    "title": "Manager une première équipe",
    "subtitle": "Organiser, motiver, faire grandir.",
    "description": (
        "Réussissez votre prise de poste de manager : trouver sa posture, fixer des objectifs, organiser "
        "le travail, déléguer, donner du feedback, motiver, conduire les entretiens et gérer les "
        "situations difficiles. Vous suivez Aïcha, promue responsable de l'équipe dont elle faisait "
        "partie. Chaque leçon propose des exercices corrigés et chaque module se termine par un quiz "
        "noté sur 20."
    ),
    "category": "Management et RH",
    "category_slug": "management-rh",
    "topic": "Management",
    "cover_label": "Mgmt",
    "level": "intermediaire",
    "duration_minutes": 360,
    "objectives": [
        "Trouver sa posture de manager et réussir sa prise de poste",
        "Fixer des objectifs clairs et organiser le travail",
        "Déléguer et adapter son style à chaque collaborateur",
        "Donner du feedback et conduire les entretiens",
        "Gérer les conflits et les situations difficiles",
    ],
    "prerequisites": ["Une première expérience professionnelle"],
    "status": "published",
    "is_premium": True,
    "position": 83,
}

M1_L1 = r"""
## Devenir manager, un changement de métier

Être promu manager n'est pas une simple évolution : c'est un **nouveau métier**. Hier, Aïcha était jugée sur la qualité de ses propres réponses aux adhérents. Aujourd'hui, elle est jugée sur les **résultats de son équipe** : satisfaction des adhérents, délais de traitement, ambiance, développement de chacun.

La difficulté la plus fréquente des nouveaux managers : continuer à faire le travail eux-mêmes, parce qu'ils le maîtrisent, au lieu d'aider l'équipe à le faire.

## Les missions d'un manager

| Mission | Exemples pour Aïcha |
|---|---|
| Fixer le cap | Expliquer les objectifs du service et leur sens |
| Organiser | Planning, répartition des dossiers, priorités |
| Accompagner | Former, conseiller, débloquer |
| Évaluer | Suivre les résultats, faire des retours, conduire les entretiens annuels |
| Motiver | Reconnaître, donner du sens, faire progresser |
| Communiquer | Relayer les informations de la direction, faire remonter celles de l'équipe |
| Gérer les difficultés | Conflits, baisse de performance, absences |

## Le manager, un rôle d'interface

Le manager de proximité est à l'**interface** entre la direction et l'équipe. Il porte les décisions de la direction, même quand il ne les aurait pas prises lui-même, et il fait remonter fidèlement les difficultés du terrain. Cette position peut être inconfortable : la loyauté envers sa hiérarchie et la défense de son équipe doivent coexister.

## Manager ses anciens collègues

C'est le cas d'Aïcha, et c'est une situation délicate :

- certains collègues étaient des amis ;
- l'un d'eux, Thomas, était aussi candidat au poste ;
- tous l'ont connue comme une égale.

Quelques principes l'aident : **ne rien changer brutalement**, parler ouvertement du changement de rôle, rester elle-même tout en assumant ses nouvelles responsabilités, traiter chacun **équitablement** (pas de favoritisme envers les amis), et avoir un **échange individuel** avec Thomas pour reconnaître sa déception et lui proposer un rôle valorisant.

## Le cadre légal minimal

Un manager exerce une partie du pouvoir de l'employeur. Il doit connaître les règles de base : durée du travail et temps de repos, sécurité et santé des salariés (l'employeur a une obligation de prévention), non-discrimination, respect de la vie privée. En cas de doute, il s'appuie sur le service RH.

## À retenir

- Devenir manager est un nouveau métier : on est jugé sur les résultats de l'équipe.
- Fixer le cap, organiser, accompagner, évaluer, motiver, communiquer, gérer les difficultés.
- Le manager est à l'interface entre la direction et l'équipe.
- Manager d'anciens collègues demande transparence, équité et un échange avec un éventuel rival.

## Exercices

### Exercice 1 — Préparer l'échange avec Thomas

Thomas, candidat malheureux au poste, est distant depuis la nomination d'Aïcha. Préparez trois points clés pour leur premier entretien individuel.

```solution-text
1. Reconnaître sa déception avec sincérité, sans se justifier de la décision : « Je sais que tu voulais
   ce poste, et je comprends que ce soit difficile. »
2. Valoriser ses compétences et lui proposer un rôle utile : référent pour les dossiers complexes ou
   tuteur des nouveaux arrivants.
3. Lui demander ce dont il a besoin pour se sentir bien dans l'équipe et convenir d'un nouveau point dans
   un mois.
```
"""

M1_L2 = r"""
## Les cent premiers jours

La **prise de poste** se prépare. Les premières semaines installent la relation avec l'équipe et la hiérarchie. Une erreur courante consiste à vouloir tout changer tout de suite pour montrer son autorité.

## Phase 1 : écouter et comprendre (premières semaines)

Aïcha commence par :

- un **entretien individuel** avec chaque membre de l'équipe : son parcours, son poste, ce qui fonctionne, ce qui ne fonctionne pas, ses attentes, ses envies d'évolution ;
- un échange avec son propre **responsable** : ses attentes, les objectifs, les marges de manœuvre, les dossiers sensibles ;
- l'observation du fonctionnement : outils, indicateurs, réunions, relations avec les autres services.

Elle note tout, sans promettre et sans juger.

## Phase 2 : partager un diagnostic et une vision

Après quelques semaines, elle réunit l'équipe pour partager :

- ce qu'elle a entendu (points forts et difficultés) ;
- les priorités qu'elle retient ;
- sa façon de travailler : disponibilité, réunions, ce qu'elle attend de chacun.

Ce moment montre à l'équipe qu'elle a été **écoutée**.

## Phase 3 : agir sur quelques priorités

Plutôt que de tout transformer, Aïcha choisit **deux ou trois actions visibles** qui répondent aux difficultés les plus citées : par exemple, simplifier le planning des permanences téléphoniques, qui était la principale source de frustration. Les premiers résultats concrets construisent la crédibilité.

## Poser ses règles du jeu

Un nouveau manager clarifie dès le début :

- les **rituels** : un point d'équipe hebdomadaire de 30 minutes, un entretien individuel mensuel avec chacun ;
- les **règles de fonctionnement** : comment poser des congés, comment signaler une difficulté, quand la solliciter ;
- ses **valeurs** : respect, entraide, qualité du service aux adhérents.

## Se faire accompagner

Le nouveau manager ne doit pas rester seul : échanges avec son responsable, avec d'autres managers, formation, éventuellement un mentor. Aïcha programme un point mensuel avec sa responsable pour faire le bilan de sa prise de poste.

## À retenir

- On commence par écouter : entretiens individuels, échange avec sa hiérarchie, observation.
- On partage ensuite un diagnostic et une vision avec l'équipe.
- On agit sur deux ou trois priorités visibles plutôt que tout changer.
- On pose ses rituels et règles du jeu, et on se fait accompagner.

## Exercices

### Exercice 1 — Guide d'entretien d'arrivée

Rédigez cinq questions qu'Aïcha pose lors de son premier entretien individuel avec chaque conseiller.

```solution-text
1. « Qu'est-ce qui te plaît le plus dans ton travail aujourd'hui ? »
2. « Qu'est-ce qui te fait perdre du temps ou t'agace au quotidien ? »
3. « Si tu étais à ma place, quelle serait ta première priorité ? »
4. « Comment préfères-tu que l'on travaille ensemble : points réguliers, échanges à la demande ? »
5. « Quelles sont tes envies d'évolution ou de formation dans les deux prochaines années ? »
```
"""

M1_L3 = r"""
## Le leadership, une influence

Le **leadership** n'est pas le titre de manager : c'est la capacité à **influencer** et à entraîner une équipe vers un objectif commun. On peut être manager sans leadership (l'équipe obéit sans adhérer) ou avoir du leadership sans être manager (un collègue respecté que tout le monde écoute).

## Les sources de légitimité

L'autorité d'un manager repose sur plusieurs sources :

| Source | Description |
|---|---|
| **Statutaire** | Le poste, confié par l'organisation |
| **Compétence** | La maîtrise du métier, reconnue par l'équipe |
| **Relationnelle** | La confiance, l'écoute, l'exemplarité |

La légitimité statutaire est donnée le jour de la nomination ; les deux autres se **construisent** au quotidien. Aïcha dispose déjà d'une forte légitimité de compétence : elle connaît parfaitement le métier de conseiller.

## L'exemplarité

Le manager est observé en permanence. Il ne peut pas demander la ponctualité s'il arrive en retard, ni le respect des adhérents s'il parle mal d'eux. L'**exemplarité** est le premier outil de leadership.

## La confiance

La confiance se construit par des comportements :

- **tenir ses engagements**, même petits (rappeler quand on a dit qu'on rappellerait) ;
- être **cohérent** : les mêmes règles pour tous, les mêmes réactions dans les mêmes situations ;
- être **transparent** sur ce que l'on peut dire et sur ce que l'on ne peut pas dire ;
- **reconnaître ses erreurs** : « Je me suis trompée sur ce planning, nous allons le corriger » ;
- **défendre l'équipe** à l'extérieur, et traiter les désaccords en interne.

## L'intelligence émotionnelle

Un bon manager perçoit et gère ses propres émotions (rester calme sous la pression, ne pas réagir à chaud) et celles des autres (repérer un collaborateur en difficulté, accueillir une colère). Cette capacité, souvent appelée **intelligence émotionnelle**, pèse beaucoup dans la qualité du management.

## Les risques psychosociaux

Le manager joue un rôle clé dans la prévention des **risques psychosociaux** : stress chronique, épuisement professionnel, conflits, harcèlement. Charge de travail réaliste, reconnaissance, autonomie, soutien et relations respectueuses en sont les principaux leviers. En cas de signal inquiétant (épuisement, isolement, propos alarmants), le manager ne reste pas seul : il s'appuie sur les RH, la médecine du travail et les dispositifs internes.

## À retenir

- Le leadership est une capacité d'influence, distincte du titre de manager.
- La légitimité est statutaire, de compétence et relationnelle ; les deux dernières se construisent.
- Exemplarité et confiance (engagements tenus, cohérence, transparence) fondent le leadership.
- Intelligence émotionnelle et prévention des risques psychosociaux font partie du rôle.

## Exercices

### Exercice 1 — Construire la confiance

Aïcha a promis à l'équipe de demander à la direction un second casque téléphonique pour chacun. La direction refuse pour des raisons de budget. Comment réagit-elle vis-à-vis de l'équipe ?

```solution-text
Elle annonce rapidement la réponse, sans la cacher ni critiquer la direction devant l'équipe : « J'ai fait
la demande, elle a été refusée pour des raisons budgétaires cette année. » Elle explique ce qu'elle a
obtenu ou propose une alternative (remplacement prioritaire des casques défectueux, nouvelle demande au
budget suivant). Tenir l'équipe informée, même d'un refus, montre qu'elle a tenu son engagement de
porter la demande.
```
"""

M2_L1 = r"""
## Donner du sens

Une équipe s'engage davantage quand elle comprend **pourquoi** elle fait son travail. Aïcha relie le quotidien des conseillers à sa finalité : « Derrière chaque appel, il y a un adhérent qui attend un remboursement de soins ou une réponse avant une opération. »

## Fixer des objectifs SMART

Un objectif clair est **SMART** :

| Lettre | Critère | Exemple |
|---|---|---|
| S | Spécifique | Réduire le délai de réponse aux emails |
| M | Mesurable | Délai moyen inférieur à 48 heures |
| A | Atteignable | Possible avec les moyens de l'équipe |
| R | Réaliste et pertinent | Cohérent avec la priorité du service |
| T | Temporel | D'ici la fin du trimestre |

```text
Objectif d'équipe : traiter 90 % des emails des adhérents en moins de 48 heures d'ici le 30 juin
(contre 70 % aujourd'hui), avec un taux de satisfaction supérieur à 85 %.
```

Associer un objectif de **qualité** (satisfaction) à un objectif de **quantité** (délai) évite que l'équipe sacrifie la qualité pour aller plus vite.

## Objectifs collectifs et individuels

Les **objectifs collectifs** créent de l'entraide ; les **objectifs individuels** responsabilisent chacun. Ils doivent être cohérents : des objectifs individuels uniquement chiffrés peuvent pousser à la concurrence entre collègues et dégrader l'esprit d'équipe.

## Coconstruire les objectifs

Un objectif imposé est moins porteur qu'un objectif discuté. Aïcha présente l'objectif du service, puis demande à l'équipe : « Qu'est-ce qui nous empêche aujourd'hui d'atteindre ce délai ? Qu'est-ce qu'on peut changer ? » Les conseillers proposent des réponses types pour les questions fréquentes : leur adhésion est bien plus forte.

## Suivre les indicateurs

Les **indicateurs** permettent de suivre la progression : délai moyen, taux de résolution au premier contact, satisfaction, nombre de réclamations. Aïcha les affiche chaque semaine et commente les tendances en réunion d'équipe. Un indicateur sert à **piloter et à apprendre**, pas à sanctionner.

## Attention aux effets pervers

Un indicateur mal choisi peut produire des comportements absurdes : un objectif de durée d'appel très courte peut pousser à écourter les conversations sans résoudre le problème de l'adhérent, qui rappellera. On choisit des indicateurs équilibrés et on regarde toujours le **sens** derrière le chiffre.

## À retenir

- Donner du sens : relier le travail quotidien à sa finalité.
- Des objectifs SMART, avec un équilibre entre quantité et qualité.
- Objectifs collectifs et individuels cohérents ; objectifs coconstruits avec l'équipe.
- Des indicateurs pour piloter et apprendre, en évitant les effets pervers.

## Exercices

### Exercice 1 — Rendre un objectif SMART

Transformez l'objectif « améliorer l'accueil téléphonique » en objectif SMART, et proposez un indicateur de qualité associé.

```solution-text
Objectif SMART : « Décrocher 90 % des appels en moins de 2 minutes d'attente, du lundi au vendredi,
d'ici fin septembre (contre 75 % aujourd'hui). »
Indicateur de qualité associé : le taux de résolution au premier appel ou la note de satisfaction après
l'appel, pour éviter que l'équipe raccourcisse les conversations au détriment des réponses.
```
"""

M2_L2 = r"""
## Organiser le travail de l'équipe

Une bonne organisation permet à l'équipe de travailler sereinement et efficacement. Le manager organise **avec** l'équipe et non à sa place.

## Répartir les activités

Aïcha dresse la liste des activités du service et de leur charge :

| Activité | Volume hebdomadaire | Compétences |
|---|---|---|
| Appels entrants | 600 appels | Tous |
| Emails | 400 emails | Tous |
| Réclamations | 30 dossiers | Conseillers expérimentés |
| Dossiers complexes (hospitalisation) | 20 dossiers | Thomas, Léa |

Elle répartit en tenant compte des compétences, de l'équité de charge et des souhaits de chacun. La **polyvalence** (chaque activité maîtrisée par au moins deux personnes) évite les blocages en cas d'absence.

## La matrice des compétences

Un tableau croisant les personnes et les compétences permet de visualiser qui sait faire quoi, et de planifier les formations :

```text
               Appels  Emails  Réclamations  Hospitalisation
Thomas           ✔       ✔         ✔              ✔
Léa              ✔       ✔         ✔              ✔
Karim            ✔       ✔         en formation
Inès             ✔       ✔
Hugo             ✔       en formation
Sarah            ✔       ✔         ✔
```

## Prioriser

Toutes les tâches ne se valent pas. La **matrice d'Eisenhower** croise urgence et importance :

| | Urgent | Pas urgent |
|---|---|---|
| **Important** | Faire tout de suite (adhérent hospitalisé sans prise en charge) | Planifier (former Hugo aux emails) |
| **Pas important** | Déléguer ou traiter vite (demande de duplicata) | Abandonner ou reporter |

Le piège du manager débordé : passer ses journées dans l'urgent et ne jamais traiter l'important non urgent, comme la formation ou l'amélioration des processus.

## Les rituels d'équipe

- Un **point quotidien** de 10 minutes debout : volumes du jour, absences, alertes.
- Une **réunion d'équipe** hebdomadaire de 30 minutes : indicateurs, informations, amélioration.
- Un **entretien individuel** mensuel de 30 minutes avec chacun.

Ces rituels réguliers évitent les interruptions permanentes et donnent à chacun un espace d'expression.

## Organiser son propre temps

Un manager est constamment sollicité. Aïcha bloque dans son agenda des plages sans interruption pour les tâches importantes (préparer les entretiens, analyser les indicateurs) et des créneaux de disponibilité pour l'équipe. Elle accepte de ne pas tout traiter elle-même : c'est le rôle de la délégation.

## À retenir

- Répartir les activités selon les compétences, l'équité et les souhaits ; développer la polyvalence.
- La matrice des compétences visualise qui sait faire quoi et guide les formations.
- La matrice d'Eisenhower aide à prioriser ; ne pas négliger l'important non urgent.
- Des rituels réguliers et un agenda organisé structurent la vie de l'équipe.

## Exercices

### Exercice 1 — Prioriser

Classez dans la matrice d'Eisenhower : (a) un adhérent menace de quitter la mutuelle après trois réclamations sans réponse ; (b) préparer le plan de formation de l'équipe pour l'an prochain ; (c) répondre à une demande d'attestation simple ; (d) trier les anciens emails d'information de la direction.

```solution-text
(a) Important et urgent : à traiter tout de suite.
(b) Important, pas urgent : à planifier dans l'agenda.
(c) Urgent, peu important : à déléguer à un conseiller ou traiter rapidement.
(d) Ni urgent ni important : à reporter ou supprimer.
```
"""

M2_L3 = r"""
## Pourquoi déléguer

**Déléguer**, c'est confier à un collaborateur une mission ou une responsabilité, avec l'autorité nécessaire pour la mener, tout en gardant la responsabilité finale. La délégation libère du temps pour le manager et fait **progresser** les collaborateurs.

Beaucoup de nouveaux managers délèguent peu : « Je vais plus vite si je le fais moi-même », « Je ne suis pas sûre qu'il le fera bien ». À court terme, c'est vrai ; à long terme, le manager s'épuise et l'équipe ne progresse pas.

## Que déléguer ?

- Les tâches que le collaborateur peut faire **aussi bien** ou presque.
- Les missions qui le feront **progresser**.
- Les tâches **répétitives** qui occupent le manager.

On ne délègue pas : les entretiens d'évaluation, les décisions disciplinaires, les sujets confidentiels, ce qui relève strictement de la responsabilité du manager.

## Les étapes d'une délégation réussie

1. **Choisir** la bonne personne selon ses compétences, sa motivation et sa disponibilité.
2. **Expliquer** la mission : objectif, résultat attendu, délai, moyens, limites de décision.
3. **Vérifier la compréhension** : « Comment comptes-tu t'y prendre ? »
4. **Convenir des points d'étape**.
5. **Laisser faire** : ne pas reprendre la main à la première difficulté.
6. **Faire le bilan** et **reconnaître** le travail accompli.

```text
« Thomas, je te propose d'animer l'analyse mensuelle des réclamations. Objectif : identifier les
trois motifs les plus fréquents et proposer une action pour chacun. Tu présentes tes conclusions
à la réunion d'équipe du 15. Tu peux solliciter Léa et accéder à l'outil de suivi. On fait un
point mardi prochain. Comment vois-tu les choses ? »
```

## Les niveaux d'autonomie

La délégation peut avoir plusieurs niveaux :

| Niveau | Formulation |
|---|---|
| 1 | « Analyse et rapporte-moi ce que tu trouves. » |
| 2 | « Propose-moi des solutions, je déciderai. » |
| 3 | « Décide, puis informe-moi. » |
| 4 | « Décide et agis, tu as toute autonomie. » |

On augmente le niveau d'autonomie à mesure que la confiance et la compétence se développent.

## Les pièges

- **La délégation sauvage** : confier une tâche sans explication en passant dans le couloir.
- **La fausse délégation** : déléguer puis tout contrôler ou refaire.
- **La délégation de corvées** uniquement : déléguer aussi des missions valorisantes.
- **L'abandon** : déléguer puis disparaître sans soutien.

## À retenir

- Déléguer libère du temps et fait progresser les collaborateurs ; le manager garde la responsabilité finale.
- On délègue ce qui fait progresser, pas les sujets confidentiels ou disciplinaires.
- Choisir, expliquer, vérifier, convenir des points d'étape, laisser faire, faire le bilan.
- Ajuster le niveau d'autonomie et éviter délégation sauvage, fausse délégation et abandon.

## Exercices

### Exercice 1 — Formuler une délégation

Aïcha veut confier à Sarah la formation de Hugo au traitement des emails. Rédigez sa demande en précisant objectif, délai, moyens et points d'étape.

```solution-text
« Sarah, tu maîtrises très bien les emails et tu expliques clairement : je te propose de former Hugo.
Objectif : qu'il traite seul les emails simples d'ici trois semaines. Tu disposes de deux heures par
semaine, je décale tes permanences téléphoniques en conséquence. Tu peux t'appuyer sur nos réponses
types. Faisons un point vendredi prochain pour voir comment ça se passe. Qu'en penses-tu ? »
```
"""

M3_L1 = r"""
## Un style de management adapté

Il n'existe pas un bon style de management, mais des styles **adaptés** à chaque situation et à chaque personne. Un modèle souvent utilisé, le **management situationnel**, croise deux dimensions du collaborateur pour une tâche donnée : sa **compétence** et sa **motivation** (ou son assurance).

## Les quatre styles

| Situation du collaborateur | Style adapté | Le manager… |
|---|---|---|
| Débutant, motivé mais peu compétent | **Directif** | explique précisément quoi faire et comment, contrôle souvent |
| En apprentissage, compétence partielle, motivation fragile | **Persuasif** (coach) | explique, encourage, écoute, justifie ses choix |
| Compétent mais hésitant ou démotivé | **Participatif** | associe aux décisions, soutient, valorise |
| Compétent et motivé | **Délégatif** | confie la responsabilité, reste disponible |

Le style s'adapte à la **personne et à la tâche** : Thomas est autonome sur les dossiers d'hospitalisation (style délégatif), mais débutant sur le nouvel outil de messagerie instantanée (style directif).

## Les styles d'Aïcha

- **Hugo**, arrivé il y a trois mois, découvre les emails : Aïcha (ou Sarah) lui montre les étapes, lui donne des réponses types et relit ses premiers emails.
- **Karim** apprend les réclamations, mais se décourage après une erreur : elle l'encourage, explique ce qui s'est passé et l'accompagne sur les cas suivants.
- **Inès**, compétente, a perdu sa motivation depuis une réorganisation : Aïcha l'associe à la refonte du planning et valorise son expérience.
- **Léa**, experte et motivée, gère les dossiers complexes en autonomie : Aïcha lui fait confiance et reste disponible.

## Les erreurs de style

- Être **directif** avec un expert : il se sent infantilisé.
- Être **délégatif** avec un débutant : il se sent abandonné et risque l'erreur.
- Garder **le même style** avec tout le monde par habitude ou par personnalité.

## Faire évoluer le style

Le but est d'amener chaque collaborateur vers plus d'**autonomie**. À mesure que Hugo progresse, Aïcha passe du style directif au style persuasif, puis participatif, puis délégatif.

## À retenir

- Le style s'adapte à la compétence et à la motivation du collaborateur pour une tâche donnée.
- Directif, persuasif, participatif, délégatif.
- Une même personne peut appeler des styles différents selon les tâches.
- L'objectif est d'amener chacun vers davantage d'autonomie.

## Exercices

### Exercice 1 — Choisir le style

Quel style Aïcha adopte-t-elle avec : (a) Sarah, experte des emails, qui doit former Hugo pour la première fois et doute de ses capacités de formatrice ; (b) un intérimaire arrivé ce matin pour renforcer l'équipe pendant les congés ?

```solution-text
(a) Participatif : Sarah est compétente sur le métier mais hésitante dans ce nouveau rôle de formatrice.
Aïcha l'associe à la construction du parcours de formation, la rassure et valorise son expertise.
(b) Directif : l'intérimaire débute sur le poste. Aïcha explique précisément les tâches, les outils et
les règles, l'oriente vers un collègue référent et vérifie souvent son travail les premiers jours.
```
"""

M3_L2 = r"""
## Le feedback, un outil quotidien

Le **feedback** est un retour fait à un collaborateur sur son travail ou son comportement. C'est l'outil le plus puissant du manager pour faire progresser l'équipe, à condition d'être **fréquent**, **précis** et **respectueux**. Attendre l'entretien annuel pour dire les choses est une erreur.

## Le feedback positif

Les managers oublient souvent de dire ce qui va bien. Pourtant, la **reconnaissance** est un levier majeur de motivation. Un feedback positif efficace est précis :

```text
Vague : « Bon travail. »
Précis : « Karim, ta réponse à l'adhérente hospitalisée hier était remarquable : tu as vérifié
sa prise en charge en direct et tu l'as rappelée avant midi. Elle nous a écrit pour remercier
l'équipe. »
```

Le feedback positif précis dit **ce qui a été fait** et **pourquoi c'est important**, ce qui encourage à le refaire.

## Le feedback correctif

Pour un comportement à améliorer, une méthode souvent utilisée est la méthode **DESC** :

| Étape | Contenu | Exemple |
|---|---|---|
| **D**écrire | Les faits observés, sans jugement | « Cette semaine, tu es arrivé trois fois après le début de la permanence de 9 h. » |
| **E**xprimer | L'impact, ce que l'on ressent | « Tes collègues ont dû absorber les appels en attente, et deux adhérents ont attendu plus de dix minutes. » |
| **S**olution | Ce que l'on attend, coconstruit si possible | « Qu'est-ce qui se passe ? Comment peut-on faire pour que tu sois en poste à 9 h ? » |
| **C**onséquences | Les effets positifs du changement | « Cela permettra à l'équipe de démarrer sereinement. » |

## Les règles d'or

- Parler des **faits** et des **comportements**, jamais de la personne (« tu es en retard » plutôt que « tu es négligent »).
- Faire le feedback **rapidement**, quand les faits sont récents.
- Le feedback correctif se fait **en privé** ; la reconnaissance peut être publique.
- **Écouter** la version du collaborateur : il y a peut-être une raison (problème de transport, situation familiale).
- Conclure par un **engagement** clair et un suivi.

## Recevoir du feedback

Un bon manager demande aussi du feedback à son équipe : « Qu'est-ce que je pourrais faire pour t'aider davantage ? Qu'est-ce que je devrais arrêter de faire ? » Il écoute sans se justifier et remercie.

## À retenir

- Le feedback est fréquent, précis et respectueux ; on n'attend pas l'entretien annuel.
- Le feedback positif précis dit ce qui a été fait et pourquoi c'est important.
- DESC : décrire, exprimer, solution, conséquences.
- Faits et non personne, rapidement, en privé pour un correctif, en écoutant ; le manager demande aussi du feedback.

## Exercices

### Exercice 1 — Feedback correctif

Inès répond aux emails des adhérents avec des formules sèches et sans formule de politesse ; deux adhérents se sont plaints. Rédigez le feedback d'Aïcha avec la méthode DESC.

```solution-text
D : « Inès, j'ai relu plusieurs de tes emails cette semaine : certains n'ont pas de formule de politesse
et quelques phrases sont très directes, comme "Votre demande est incomplète." »
E : « Deux adhérents se sont plaints du ton, alors que tes réponses sont justes sur le fond, et cela nuit
à l'image du service. »
S : « Qu'en penses-tu ? Je te propose de reprendre ensemble nos réponses types et d'ajouter
systématiquement une formule d'accueil et de conclusion. »
C : « Tes réponses seront aussi justes et mieux perçues, et les relances diminueront. »
```
"""

M3_L3 = r"""
## Qu'est-ce qui motive ?

La **motivation** est ce qui pousse une personne à agir et à s'investir. Le manager ne peut pas « motiver » quelqu'un de force, mais il peut créer les **conditions** de la motivation.

## Facteurs de motivation et d'insatisfaction

Un modèle classique (Herzberg) distingue deux types de facteurs :

| Facteurs d'hygiène (leur absence crée de l'insatisfaction) | Facteurs de motivation (leur présence motive) |
|---|---|
| Salaire, conditions de travail, sécurité de l'emploi | Reconnaissance du travail accompli |
| Relations avec les collègues et le manager | Intérêt du travail, sens |
| Politique de l'entreprise | Responsabilités, autonomie |
| Matériel, horaires | Progression, apprentissage |

Un bon salaire évite l'insatisfaction, mais ne suffit pas à motiver durablement. La reconnaissance, le sens, l'autonomie et la progression comptent beaucoup.

## Les leviers du manager

Même sans pouvoir sur les salaires, Aïcha dispose de nombreux leviers :

- la **reconnaissance** : feedback positif précis, remerciements, valorisation devant la direction ;
- le **sens** : expliquer l'impact du travail sur les adhérents ;
- l'**autonomie** : laisser choisir la méthode, associer aux décisions ;
- la **progression** : formations, nouvelles responsabilités, missions transverses ;
- la **qualité de vie au travail** : organisation équilibrée, écoute, entraide ;
- l'**équité** : traiter chacun avec justice.

## Connaître chaque collaborateur

Chaque personne est motivée par des éléments différents. Thomas veut des responsabilités, Inès a besoin de reconnaissance, Hugo veut apprendre, Sarah tient à des horaires compatibles avec sa vie familiale. Les entretiens individuels permettent de comprendre ce qui compte pour chacun.

## La reconnaissance au quotidien

La reconnaissance ne se limite pas aux primes. Elle prend des formes simples :

- dire merci, précisément ;
- souligner une réussite en réunion d'équipe ;
- transmettre à la personne un compliment d'adhérent ;
- confier une mission valorisante ;
- demander l'avis d'un collaborateur sur un sujet qu'il maîtrise.

## Repérer la démotivation

Retards inhabituels, baisse de qualité, retrait en réunion, irritabilité, absences répétées : ces signaux méritent un échange individuel bienveillant. « J'ai l'impression que quelque chose a changé ces dernières semaines. Comment vas-tu ? » La cause peut être professionnelle (ennui, surcharge, conflit) ou personnelle.

## À retenir

- Le manager crée les conditions de la motivation, il ne l'impose pas.
- Facteurs d'hygiène et facteurs de motivation : reconnaissance, sens, autonomie, progression.
- Chaque collaborateur est motivé par des éléments différents.
- La reconnaissance quotidienne est simple ; les signaux de démotivation appellent un échange bienveillant.

## Exercices

### Exercice 1 — Remotiver

Inès, conseillère expérimentée, semble démotivée depuis la dernière réorganisation : elle participe peu et ses délais augmentent. Proposez trois actions concrètes pour Aïcha.

```solution-text
1. Un entretien individuel bienveillant pour comprendre ce qui a changé, en écoutant sans juger.
2. Valoriser son expérience en lui confiant une mission qui a du sens pour elle, par exemple la refonte
   des réponses types ou le tutorat d'un nouvel arrivant, selon ce qu'elle exprime.
3. Reconnaître précisément ses contributions en réunion d'équipe et faire un point régulier sur ses
   souhaits d'évolution, avec une formation si elle le souhaite.
```
"""

M4_L1 = r"""
## L'entretien individuel régulier

En plus des échanges quotidiens, un **entretien individuel régulier** (par exemple mensuel, souvent appelé « one-to-one ») permet de prendre du recul avec chaque collaborateur. C'est le moment du collaborateur autant que celui du manager.

## Structure d'un entretien mensuel de 30 minutes

```text
1. Comment ça va ? (5 min) : météo personnelle, charge de travail
2. Ce qui s'est bien passé ce mois-ci (5 min)
3. Les difficultés et les besoins (10 min)
4. Les objectifs et la progression (5 min)
5. Actions convenues (5 min) : qui fait quoi, pour quand
```

Aïcha laisse le collaborateur parler en premier sur chaque point et note les engagements pris de part et d'autre.

## L'entretien annuel d'évaluation

L'**entretien annuel** fait le bilan de l'année écoulée et fixe les objectifs de la suivante. Il se prépare des deux côtés : le collaborateur reçoit en général un support de préparation à remplir à l'avance.

Contenu habituel :

- le **bilan** des objectifs de l'année : atteints, partiellement atteints, non atteints, et pourquoi ;
- l'appréciation des **compétences** et des comportements professionnels, avec des exemples concrets ;
- les **objectifs** de l'année suivante ;
- les **besoins de formation** ;
- les **souhaits d'évolution** du collaborateur.

Rien de ce qui est dit lors de l'entretien annuel ne doit être une surprise : les difficultés ont été abordées au fil de l'année grâce au feedback.

## L'entretien professionnel

En France, le Code du travail prévoit un **entretien professionnel**, distinct de l'entretien d'évaluation, consacré aux **perspectives d'évolution professionnelle** du salarié (qualifications, emploi, formation). Il a lieu au moins tous les deux ans, avec un bilan récapitulatif tous les six ans ; ces règles peuvent évoluer et être aménagées par accord : le service RH précise le calendrier et le support applicables.

## Les règles d'un bon entretien

- Le planifier à l'avance, dans un lieu calme, sans interruption.
- S'appuyer sur des **faits** et des exemples, pas sur des impressions.
- **Écouter** davantage que parler.
- Reconnaître les réussites avant d'aborder les points d'amélioration.
- Conclure par des engagements clairs et un compte rendu partagé.

## Éviter les biais

L'évaluation est exposée à des biais : l'**effet de récence** (ne retenir que les dernières semaines), l'**effet de halo** (une qualité marquante colore toute l'évaluation), la **tendance centrale** (tout le monde « moyen »), la **similarité** (évaluer plus favorablement ceux qui nous ressemblent). Noter des faits tout au long de l'année aide à s'en protéger.

## À retenir

- L'entretien mensuel donne la parole au collaborateur et se conclut par des actions.
- L'entretien annuel fait le bilan, apprécie les compétences, fixe les objectifs et les besoins de formation.
- L'entretien professionnel, obligatoire, porte sur les perspectives d'évolution.
- Faits, écoute, reconnaissance et attention aux biais (récence, halo, tendance centrale, similarité).

## Exercices

### Exercice 1 — Préparer un entretien annuel

Karim a atteint son objectif de délai, mais pas celui de qualité (satisfaction de 78 % pour un objectif de 85 %). Il souhaite devenir référent réclamations. Préparez les trois points clés de l'entretien.

```solution-text
1. Bilan : reconnaître l'atteinte de l'objectif de délai avec des exemples, puis analyser ensemble
   l'écart sur la satisfaction (motifs d'insatisfaction relevés, situations concrètes).
2. Objectifs de l'année : un objectif de satisfaction à 85 % avec un plan d'action (formation à la
   gestion des appels difficiles, réécoute d'appels avec Aïcha une fois par mois).
3. Évolution : prendre en compte son souhait de devenir référent réclamations, en fixant une étape
   (formation aux réclamations au premier semestre, puis prise en charge progressive des dossiers).
```
"""

M4_L2 = r"""
## Recruter dans son équipe

Le manager participe souvent au **recrutement** de ses futurs collaborateurs, avec le service RH. Un mauvais recrutement coûte cher en temps, en énergie et en ambiance d'équipe. Aïcha doit remplacer Sarah, qui part pour un poste dans un autre service.

## Définir le besoin

Avant de publier une annonce, Aïcha précise :

- les **missions** du poste ;
- les **compétences** indispensables (savoir-faire) et souhaitées ;
- les **qualités** recherchées (savoir-être) : écoute, calme, rigueur ;
- le **contexte** : équipe, horaires, outils, conditions.

Elle distingue l'**indispensable** (sens du service, expression écrite claire) du **souhaitable** (connaissance du secteur de la santé). Exiger trop de critères réduit inutilement le nombre de candidats.

## Mener un entretien de recrutement

Une structure claire et identique pour tous les candidats permet de les comparer équitablement :

1. **Accueil** et présentation du déroulé.
2. **Présentation** du poste et de l'équipe.
3. **Questions** sur le parcours et les compétences, à partir d'**exemples vécus** : « Racontez-moi une situation où vous avez dû gérer un client mécontent. Qu'avez-vous fait ? Quel a été le résultat ? » (méthode STAR : situation, tâche, action, résultat).
4. **Mise en situation** : répondre par écrit à un email d'adhérent, ou simuler un appel.
5. **Questions du candidat**.
6. **Suite** du processus et délai de réponse.

## La non-discrimination

Le recrutement est strictement encadré. Le Code du travail interdit de prendre en compte des **critères discriminatoires**, parmi lesquels l'origine, le sexe, l'âge, la situation de famille, la grossesse, l'état de santé, le handicap, l'orientation sexuelle, les opinions politiques ou syndicales, les convictions religieuses, l'apparence physique, le lieu de résidence. Les questions doivent porter uniquement sur la **capacité à occuper le poste**.

```text
Question interdite : « Avez-vous des enfants ? Comptez-vous en avoir ? »
Question possible : « Le poste comprend des permanences jusqu'à 19 h deux soirs par semaine.
Est-ce compatible avec votre organisation ? »
```

## Intégrer le nouvel arrivant

L'**intégration** commence avant le premier jour : poste de travail prêt, accès informatiques créés, planning des premières semaines. Le premier jour, Aïcha accueille personnellement la nouvelle recrue, la présente à l'équipe et lui désigne un **tuteur** (Léa). Un point à la fin de la première semaine, puis du premier mois, permet d'ajuster. Une bonne intégration réduit fortement les départs précoces.

## À retenir

- Définir le besoin : missions, compétences, qualités, en distinguant indispensable et souhaitable.
- Entretien structuré et identique pour tous, avec questions sur des exemples vécus et mise en situation.
- Aucun critère discriminatoire : seules comptent les capacités à occuper le poste.
- L'intégration se prépare avant le premier jour et s'accompagne d'un tuteur et de points réguliers.

## Exercices

### Exercice 1 — Reformuler des questions

Reformulez en questions légales et pertinentes : (a) « Quel âge avez-vous ? » ; (b) « Êtes-vous souvent malade ? » ; (c) « Votre mari est d'accord pour que vous travailliez le soir ? »

```solution-text
(a) Inutile : l'âge n'est pas un critère. On peut demander : « Quelle expérience avez-vous de la relation
client ? »
(b) Interdite (état de santé). On peut demander : « Le poste demande d'être présent aux permanences
planifiées ; avez-vous des questions sur l'organisation ? »
(c) Interdite (situation de famille). On peut demander : « Le poste comprend deux permanences jusqu'à 19 h
par semaine. Est-ce compatible avec votre organisation ? »
```
"""

M4_L3 = r"""
## Développer les compétences de l'équipe

Faire progresser ses collaborateurs est une mission essentielle du manager. Une équipe qui apprend est plus performante, plus autonome et plus motivée.

## Identifier les besoins

Les besoins de développement apparaissent :

- dans les **entretiens** (souhaits exprimés, points d'amélioration) ;
- dans la **matrice des compétences** (compétences à renforcer pour la polyvalence) ;
- dans les **évolutions** du métier (nouvel outil, nouvelle réglementation) ;
- dans les **indicateurs** (motifs de réclamations récurrents).

## Les modes d'apprentissage

Une règle souvent citée en formation, la règle **70-20-10**, rappelle que l'apprentissage vient principalement :

- de l'**expérience** sur le terrain (environ 70 %) : nouvelles missions, projets, situations variées ;
- des **échanges** avec les autres (environ 20 %) : tutorat, binômes, retours, observation ;
- des **formations** structurées (environ 10 %) : cours, e-learning, ateliers.

Ces proportions sont des repères, pas des lois, mais elles soulignent que la formation seule ne suffit pas : il faut pratiquer et échanger.

## Le tutorat et le binôme

Aïcha organise des **binômes** : Hugo observe Léa pendant une demi-journée sur les dossiers d'hospitalisation, puis traite des dossiers simples sous sa supervision. Le tuteur transmet un savoir-faire concret ; il est lui-même valorisé par ce rôle.

## La posture de coach

Plutôt que de donner toutes les réponses, le manager coach **pose des questions** qui aident le collaborateur à trouver ses propres solutions :

```text
Collaborateur : « Je ne sais pas comment répondre à cet adhérent qui conteste son remboursement. »
Manager coach : « Qu'as-tu déjà vérifié ? Quelles options vois-tu ? Que lui dirais-tu si c'était
ton proche ? Quelle option te paraît la meilleure ? »
```

Cette posture prend un peu plus de temps au début, mais développe l'autonomie et la réflexion.

## Le droit à l'erreur

On apprend en essayant, donc parfois en se trompant. Un manager qui sanctionne chaque erreur obtient une équipe qui ne prend plus aucune initiative et cache ses erreurs. Aïcha distingue l'**erreur d'apprentissage** (on l'analyse ensemble et on en tire une leçon) de la **négligence répétée** (qui appelle un recadrage).

## Les dispositifs de formation

Le manager s'appuie sur les dispositifs de l'entreprise : plan de développement des compétences, formations internes, e-learning. Le salarié dispose aussi en France d'un **compte personnel de formation** (CPF) qu'il peut mobiliser pour des formations certifiantes. Le service RH conseille sur les possibilités de financement.

## À retenir

- Les besoins de développement viennent des entretiens, de la matrice des compétences, des évolutions et des indicateurs.
- On apprend surtout par l'expérience et les échanges, la formation complète.
- Tutorat, binômes et posture de coach développent l'autonomie.
- Le droit à l'erreur favorise l'initiative ; les dispositifs de formation se mobilisent avec les RH.

## Exercices

### Exercice 1 — Plan de développement

Hugo doit devenir autonome sur les réclamations en six mois. Proposez un plan qui combine expérience, échanges et formation.

```solution-text
Formation (10 %) : module e-learning sur la réglementation des remboursements et atelier interne sur la
gestion des réclamations (mois 1).
Échanges (20 %) : binôme avec Léa une demi-journée par semaine pendant deux mois ; relecture de ses
réponses par Léa ; point mensuel avec Aïcha en posture de coach.
Expérience (70 %) : traitement progressif de réclamations simples dès le mois 2, puis de difficulté
croissante ; autonomie complète visée au mois 6, avec un bilan à mi-parcours.
```
"""

M5_L1 = r"""
## Les conflits dans une équipe

Les **conflits** sont normaux dans toute équipe : ils naissent de désaccords sur le travail, de différences de valeurs, de malentendus ou de tensions accumulées. Un conflit ignoré s'aggrave ; un conflit bien géré peut au contraire améliorer le fonctionnement de l'équipe.

Dans l'équipe d'Aïcha, Karim et Inès ne se parlent plus depuis une dispute sur la répartition des appels du vendredi après-midi.

## Repérer les signaux

- Échanges tendus ou absence d'échange.
- Remarques ironiques, critiques en l'absence de l'intéressé.
- Formation de clans.
- Baisse de la coopération et de la qualité du travail.
- Plaintes auprès du manager.

## Les étapes de la médiation par le manager

1. **Entretiens séparés** avec chaque personne : écouter sa version, ses ressentis, ses attentes, sans prendre parti.
2. **Analyser** : quel est le vrai sujet ? Souvent, le conflit apparent (les appels du vendredi) cache un problème plus profond (sentiment d'injustice dans la répartition de la charge).
3. **Réunion commune**, si les deux acceptent : rappeler le cadre (respect, écoute, chacun parle à son tour), faire exprimer chacun, rechercher des points d'accord.
4. **Construire une solution** ensemble, concrète et équilibrée.
5. **Suivre** : faire un point quelques semaines plus tard.

```text
Solution trouvée : une rotation équitable des permanences du vendredi après-midi, affichée un mois
à l'avance, avec un échange possible entre collègues.
```

## La posture du manager

- **Neutre** : ne pas prendre parti, même si l'on a un avis.
- **Factuel** : s'appuyer sur des faits, pas sur des rumeurs.
- **Ferme sur le cadre** : les insultes, l'humiliation ou les menaces ne sont jamais acceptables.
- **Centré sur l'avenir** : l'objectif est de pouvoir travailler ensemble, pas de désigner un coupable.

## Les situations qui dépassent le manager

Certaines situations exigent d'aller plus loin : propos discriminatoires, agissements sexistes, violences, **harcèlement moral ou sexuel**. Le manager doit alors **alerter** sans attendre les RH et, selon les cas, les dispositifs internes prévus (référent harcèlement, représentants du personnel, médecine du travail). L'employeur a une obligation de prévention et d'action ; le manager ne peut pas laisser faire.

## À retenir

- Les conflits sont normaux ; ignorés, ils s'aggravent.
- Entretiens séparés, analyse du vrai sujet, réunion commune, solution coconstruite, suivi.
- Le manager reste neutre, factuel, ferme sur le cadre et tourné vers l'avenir.
- Harcèlement, discrimination ou violence imposent d'alerter immédiatement les RH et les dispositifs internes.

## Exercices

### Exercice 1 — Préparer une médiation

Préparez trois questions qu'Aïcha pose à Karim lors de l'entretien séparé, puis la règle qu'elle rappelle au début de la réunion commune.

```solution-text
Questions à Karim : « Comment décrirais-tu ce qui s'est passé ? » ; « Qu'est-ce qui t'a le plus gêné
dans cette situation ? » ; « Qu'est-ce qui te permettrait de retravailler sereinement avec Inès ? »
Règle de la réunion commune : « Chacun parle à son tour, sans être interrompu, et on parle des faits et
de ce qu'on ressent, sans attaque personnelle. L'objectif est de trouver ensemble une organisation qui
convienne à tous les deux. »
```
"""

M5_L2 = r"""
## La baisse de performance

Un collaborateur dont la performance baisse mérite d'abord d'être **compris** avant d'être recadré. La cause peut être un manque de compétence, une perte de motivation, une surcharge, un problème d'organisation, une difficulté personnelle ou de santé.

## La démarche progressive

1. **Observer et objectiver** : des faits précis (délais, erreurs, plaintes), sur une période.
2. **Échanger** en entretien individuel : partager les faits, écouter la version du collaborateur, chercher la cause.
3. **Construire un plan** : objectifs clairs, moyens (formation, accompagnement, aménagement), délai.
4. **Suivre** régulièrement et reconnaître les progrès.
5. Si rien ne change malgré l'accompagnement, **recadrer** formellement, avec l'appui des RH.

## Le recadrage

Le **recadrage** est un entretien ferme qui rappelle les règles et les attentes après un manquement : retards répétés, non-respect des procédures, comportement inapproprié.

```text
Structure d'un recadrage :
1. Annoncer l'objet clairement : « Je t'ai demandé ce rendez-vous pour parler de tes retards. »
2. Exposer les faits précis : dates, heures, conséquences.
3. Rappeler la règle et les attentes.
4. Écouter les explications.
5. Fixer un engagement clair et un délai.
6. Annoncer les conséquences si rien ne change, sans menace excessive.
7. Conclure en exprimant sa confiance dans la capacité du collaborateur à changer.
```

Le ton est calme et ferme, l'échange se fait en privé, et un compte rendu peut être rédigé.

## Le cadre disciplinaire

Si le comportement persiste, une **sanction disciplinaire** peut être envisagée (avertissement, mise à pied…). La procédure est encadrée par le Code du travail et le règlement intérieur : délais, entretien préalable, notification écrite. Le manager **ne sanctionne jamais seul** : il s'appuie systématiquement sur le service RH.

## Annoncer une décision difficile

Le manager doit parfois porter une décision qu'il n'a pas prise et qui déplaît (réorganisation, changement d'horaires, refus d'une demande collective). La démarche :

- annoncer **clairement** la décision, sans la travestir ;
- **expliquer** les raisons connues ;
- **écouter** les réactions et les inquiétudes ;
- préciser ce qui est **négociable** et ce qui ne l'est pas ;
- faire remonter les difficultés à la direction.

On évite de se désolidariser (« ce n'est pas moi, c'est la direction ») comme de défendre aveuglément une décision qu'on ne comprend pas : on peut dire honnêtement qu'on a posé des questions et ce qu'on a obtenu.

## Prendre soin de soi

Gérer les situations difficiles est éprouvant. Le manager a aussi besoin de soutien : son propre responsable, les RH, des pairs managers, une formation. Reconnaître ses limites n'est pas une faiblesse.

## À retenir

- Face à une baisse de performance, on cherche d'abord la cause, puis on construit un plan.
- Le recadrage est ferme, factuel, privé, avec un engagement et des conséquences annoncées.
- Une sanction disciplinaire suit une procédure légale, toujours avec les RH.
- Annoncer une décision difficile clairement, expliquer, écouter ; le manager a aussi besoin de soutien.

## Exercices

### Exercice 1 — Recadrer

Hugo ne respecte pas la procédure de vérification d'identité avant de communiquer des informations par téléphone, malgré deux rappels. Rédigez le début de l'entretien de recadrage (objet, faits, règle).

```solution-text
« Hugo, je t'ai demandé ce rendez-vous pour parler de la vérification d'identité au téléphone. Lundi et
jeudi, lors de la réécoute de tes appels, j'ai constaté que tu as donné des informations sur des
remboursements sans vérifier la date de naissance et le numéro d'adhérent. Je te l'avais déjà rappelé le
3 et le 10. Cette règle est obligatoire : elle protège les données de santé des adhérents et la mutuelle.
J'aimerais comprendre ce qui se passe de ton côté. »
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez construire **votre plan de prise de poste de manager** sur trois mois. Appuyez-vous sur une situation réelle (votre équipe actuelle ou future) ou sur celle d'Aïcha. Comptez environ deux heures.

## Étape 1 : diagnostic

- Décrivez l'équipe : nombre de personnes, missions, forces, difficultés.
- Rédigez votre guide d'entretien d'arrivée (cinq questions).
- Listez les attentes de votre propre responsable.

## Étape 2 : cap et objectifs

- Formulez le **sens** du travail de l'équipe en une phrase.
- Fixez deux objectifs **SMART** d'équipe, dont un de qualité.
- Choisissez trois indicateurs de suivi.

## Étape 3 : organisation

- Construisez la **matrice des compétences** de l'équipe.
- Définissez vos **rituels** (point quotidien, réunion hebdomadaire, entretiens mensuels).
- Identifiez **une délégation** à mettre en place, avec la formulation de la demande.

## Étape 4 : accompagnement individuel

Pour trois collaborateurs (réels ou fictifs), précisez :

- le **style de management** adapté et pourquoi ;
- un **feedback** positif ou correctif à leur faire, rédigé avec la méthode appropriée ;
- un **levier de motivation** et une action de développement.

## Étape 5 : anticiper les difficultés

- Une situation de **conflit** possible et votre démarche de médiation.
- Les **ressources** sur lesquelles vous appuyer (RH, responsable, pairs).

## Étape 6 : calendrier

Un calendrier sur trois mois : écouter (mois 1), partager un diagnostic et agir sur deux priorités (mois 2), installer les rituels et faire un premier bilan (mois 3).

## À retenir

- Une prise de poste réussie combine écoute, cap clair, organisation et accompagnement individuel.
- Les difficultés s'anticipent, avec des ressources identifiées.
- Un calendrier réaliste évite de vouloir tout changer immédiatement.

## Corrigé indicatif

```solution-text
Un plan réussi contient : un diagnostic fondé sur des entretiens ; une phrase de sens compréhensible ;
deux objectifs SMART équilibrés entre quantité et qualité ; une matrice des compétences qui fait apparaître
les risques de dépendance à une personne ; des rituels courts et réguliers ; une délégation formulée avec
objectif, délai, moyens et points d'étape ; trois styles différenciés et justifiés ; des feedbacks factuels
(méthode DESC pour un correctif) ; une démarche de médiation en étapes ; un calendrier en trois temps.
Erreurs fréquentes : vouloir tout changer le premier mois, objectifs uniquement chiffrés, même style pour tous.
```

Bravo : vous avez les clés pour réussir votre rôle de manager et faire grandir votre équipe.
"""

QUIZ_M1 = [
    ("single", "Sur quoi un manager est-il principalement jugé ?", None,
     ["Sa propre production", "Les résultats et le développement de son équipe", "Son nombre de réunions", "Son ancienneté"], [1],
     "Devenir manager est un nouveau métier : on réussit à travers l'équipe."),
    ("single", "Quelle est l'erreur la plus fréquente des nouveaux managers ?", None,
     ["Trop déléguer", "Continuer à faire le travail eux-mêmes", "Trop écouter", "Fixer trop peu d'objectifs"], [1],
     "Maîtriser le métier pousse à le faire soi-même au lieu d'aider l'équipe à le faire."),
    ("multiple", "Quelles sont des missions du manager ?", None,
     ["Fixer le cap", "Organiser le travail", "Accompagner et motiver", "Faire tout le travail de l'équipe"], [0, 1, 2],
     "Le manager organise, accompagne, évalue et motive ; il ne remplace pas l'équipe."),
    ("single", "Comment aborder un collègue candidat malheureux au poste ?", None,
     ["L'ignorer", "Reconnaître sa déception et lui proposer un rôle valorisant", "Le mettre à l'écart", "Lui rappeler qu'il a perdu"], [1],
     "Un échange franc et une place valorisée favorisent la coopération."),
    ("single", "Par quoi commence une prise de poste réussie ?", None,
     ["Tout changer immédiatement", "Écouter : entretiens individuels et observation", "Une réorganisation complète", "Un recadrage général"], [1],
     "Écouter avant d'agir permet un diagnostic juste et crédibilise le manager."),
    ("single", "Combien de priorités traiter d'abord ?", None,
     ["Une vingtaine", "Deux ou trois actions visibles", "Aucune", "Toutes en même temps"], [1],
     "Quelques résultats concrets construisent la crédibilité."),
    ("single", "Quelles sources de légitimité se construisent au quotidien ?", None,
     ["Statutaire uniquement", "Compétence et relationnelle", "Aucune", "Le salaire"], [1],
     "La légitimité statutaire est donnée ; compétence et confiance se gagnent."),
    ("single", "Quel est le premier outil de leadership ?", None,
     ["Les primes", "L'exemplarité", "Les sanctions", "Les emails"], [1],
     "Le manager est observé en permanence : il doit appliquer ce qu'il demande."),
    ("multiple", "Qu'est-ce qui construit la confiance ?", None,
     ["Tenir ses engagements", "Être cohérent", "Reconnaître ses erreurs", "Promettre sans tenir"], [0, 1, 2],
     "Engagements tenus, cohérence, transparence et reconnaissance des erreurs fondent la confiance."),
    ("true_false", "Face à un collaborateur qui montre des signes d'épuisement, le manager doit gérer seul la situation.", None,
     ["Vrai", "Faux"], [1],
     "Faux : il s'appuie sur les RH, la médecine du travail et les dispositifs internes."),
]

QUIZ_M2 = [
    ("single", "Que signifie le M de SMART ?", None,
     ["Motivant", "Mesurable", "Moderne", "Minimal"], [1],
     "Un objectif mesurable permet de savoir s'il est atteint."),
    ("single", "Pourquoi associer un objectif de qualité à un objectif de quantité ?", None,
     ["Pour compliquer", "Pour éviter de sacrifier la qualité au profit de la vitesse", "Par obligation légale", "Pour réduire les salaires"], [1],
     "Un objectif uniquement quantitatif peut dégrader le service rendu."),
    ("single", "Pourquoi coconstruire les objectifs avec l'équipe ?", None,
     ["Pour gagner du temps", "Pour renforcer l'adhésion", "Pour éviter de décider", "Par habitude"], [1],
     "Un objectif discuté et compris engage davantage qu'un objectif imposé."),
    ("single", "À quoi doivent servir les indicateurs ?", None,
     ["À sanctionner", "À piloter et apprendre", "À comparer les salaires", "À rien"], [1],
     "Les indicateurs guident les actions ; mal utilisés, ils produisent des effets pervers."),
    ("single", "Qu'est-ce que la polyvalence apporte à l'équipe ?", None,
     ["Plus de réunions", "Moins de blocages en cas d'absence", "Des salaires plus élevés", "Moins de formation"], [1],
     "Chaque activité maîtrisée par au moins deux personnes protège la continuité du service."),
    ("single", "Dans la matrice d'Eisenhower, une tâche importante mais non urgente doit être :", None,
     ["Faite tout de suite", "Planifiée", "Abandonnée", "Déléguée sans suivi"], [1],
     "Le piège est de ne jamais traiter l'important non urgent, comme la formation."),
    ("single", "Qu'est-ce que déléguer ?", None,
     ["Se débarrasser d'une tâche", "Confier une mission avec l'autorité nécessaire en gardant la responsabilité finale",
      "Donner des ordres", "Abandonner son poste"], [1],
     "Le manager reste responsable du résultat même quand il délègue."),
    ("multiple", "Quelles sont les étapes d'une délégation réussie ?", None,
     ["Expliquer objectif, délai et moyens", "Vérifier la compréhension", "Convenir de points d'étape", "Reprendre la main au premier obstacle"], [0, 1, 2],
     "On laisse faire, on soutient et on fait le bilan ; reprendre la main décourage."),
    ("single", "Que ne délègue-t-on pas ?", None,
     ["Une analyse mensuelle", "Une décision disciplinaire", "La formation d'un collègue", "Un projet d'amélioration"], [1],
     "Les décisions disciplinaires et sujets confidentiels relèvent du manager."),
    ("single", "« Décide, puis informe-moi » correspond à quel niveau d'autonomie ?", None,
     ["Le plus faible", "Un niveau élevé", "Aucune autonomie", "Une interdiction"], [1],
     "Le collaborateur décide seul et informe ensuite : c'est un niveau d'autonomie avancé."),
]

QUIZ_M3 = [
    ("single", "Sur quoi repose le management situationnel ?", None,
     ["L'ancienneté", "La compétence et la motivation du collaborateur pour une tâche", "Le salaire", "La taille de l'équipe"], [1],
     "Le style s'adapte à la personne et à la tâche."),
    ("single", "Quel style adopter avec un débutant motivé ?", None,
     ["Délégatif", "Directif", "Participatif", "Aucun"], [1],
     "Le débutant a besoin d'instructions précises et d'un suivi rapproché."),
    ("single", "Quel style adopter avec un collaborateur compétent et motivé ?", None,
     ["Directif", "Délégatif", "Persuasif", "Autoritaire"], [1],
     "On lui confie la responsabilité et on reste disponible."),
    ("single", "Être directif avec un expert risque de :", None,
     ["Le rassurer", "L'infantiliser", "Le former", "Le motiver"], [1],
     "Un expert a besoin d'autonomie et de reconnaissance."),
    ("single", "Un feedback positif efficace est :", None,
     ["Vague et rare", "Précis : ce qui a été fait et pourquoi c'est important", "Réservé à l'entretien annuel", "Toujours public"], [1],
     "La précision encourage à reproduire le comportement."),
    ("single", "Que signifie le D de DESC ?", None,
     ["Décider", "Décrire les faits", "Demander", "Développer"], [1],
     "On commence par décrire les faits observés, sans jugement."),
    ("multiple", "Quelles sont les règles d'un feedback correctif ?", None,
     ["Parler des faits, pas de la personne", "Le faire rapidement", "Le faire en privé", "Le faire devant toute l'équipe"], [0, 1, 2],
     "Le correctif se fait en privé ; la reconnaissance peut être publique."),
    ("single", "Selon Herzberg, le salaire est surtout un facteur :", None,
     ["De motivation durable", "D'hygiène : son insuffisance crée de l'insatisfaction", "Sans effet", "De conflit uniquement"], [1],
     "Un bon salaire évite l'insatisfaction mais ne suffit pas à motiver durablement."),
    ("multiple", "Quels leviers de motivation un manager peut-il activer sans budget ?", None,
     ["La reconnaissance", "Le sens", "L'autonomie", "Une augmentation qu'il ne peut accorder"], [0, 1, 2],
     "Reconnaissance, sens, autonomie et progression sont à la portée de tout manager."),
    ("single", "Face à des signes de démotivation, que faire d'abord ?", None,
     ["Sanctionner", "Proposer un échange individuel bienveillant", "Ignorer", "En parler à toute l'équipe"], [1],
     "On cherche à comprendre la cause, professionnelle ou personnelle."),
]

QUIZ_M4 = [
    ("single", "À qui appartient l'entretien individuel mensuel ?", None,
     ["Au manager seul", "Au collaborateur autant qu'au manager", "Aux RH", "À la direction"], [1],
     "Le collaborateur s'y exprime en premier sur chaque point."),
    ("single", "Que doit-on éviter lors de l'entretien annuel ?", None,
     ["Les exemples concrets", "Les surprises", "L'écoute", "La fixation d'objectifs"], [1],
     "Les difficultés doivent avoir été abordées au fil de l'année par le feedback."),
    ("single", "Sur quoi porte l'entretien professionnel prévu par le Code du travail ?", None,
     ["Les sanctions", "Les perspectives d'évolution professionnelle", "Les congés", "Le salaire uniquement"], [1],
     "Il est distinct de l'évaluation et porte sur l'évolution, les qualifications et la formation."),
    ("single", "Qu'est-ce que l'effet de récence ?", None,
     ["Évaluer sur les dernières semaines seulement", "Évaluer tout le monde moyen", "Favoriser ceux qui nous ressemblent", "Oublier l'entretien"], [0],
     "Noter des faits toute l'année protège de ce biais."),
    ("single", "Comment poser des questions en entretien de recrutement ?", None,
     ["Sur la vie privée", "À partir d'exemples vécus (situation, tâche, action, résultat)", "Au hasard", "Sur les opinions politiques"], [1],
     "La méthode STAR permet d'évaluer les compétences réelles."),
    ("single", "Laquelle de ces questions est interdite en recrutement ?", None,
     ["« Parlez-moi d'un client difficile »", "« Avez-vous des enfants ? »", "« Pourquoi ce poste ? »", "« Quelles sont vos compétences ? »"], [1],
     "La situation de famille est un critère discriminatoire."),
    ("multiple", "Que comprend une bonne intégration ?", None,
     ["Poste et accès prêts avant l'arrivée", "Un tuteur", "Des points à une semaine et un mois", "Laisser la personne se débrouiller"], [0, 1, 2],
     "Une intégration préparée réduit fortement les départs précoces."),
    ("single", "Selon la règle 70-20-10, la plus grande part de l'apprentissage vient :", None,
     ["Des formations", "De l'expérience sur le terrain", "Des livres", "Des réunions"], [1],
     "C'est un repère : on apprend surtout en pratiquant, puis par les échanges."),
    ("single", "Quelle est la posture du manager coach ?", None,
     ["Donner toutes les réponses", "Poser des questions qui aident à trouver ses solutions", "Ne rien dire", "Sanctionner les erreurs"], [1],
     "Cette posture développe l'autonomie et la réflexion du collaborateur."),
    ("single", "Pourquoi accorder un droit à l'erreur ?", None,
     ["Pour éviter de manager", "Pour favoriser l'initiative et l'apprentissage", "Pour tout accepter", "Par obligation légale"], [1],
     "On distingue l'erreur d'apprentissage, analysée ensemble, de la négligence répétée."),
]

QUIZ_M5 = [
    ("single", "Que se passe-t-il quand un conflit est ignoré ?", None,
     ["Il disparaît", "Il s'aggrave souvent", "Il se règle seul", "Il améliore l'équipe"], [1],
     "Un conflit ignoré s'enracine et dégrade le travail et l'ambiance."),
    ("single", "Quelle est la première étape d'une médiation par le manager ?", None,
     ["Une réunion commune immédiate", "Des entretiens séparés avec chaque personne", "Une sanction", "Un email à l'équipe"], [1],
     "Écouter chacun séparément permet de comprendre les versions et le vrai sujet."),
    ("multiple", "Quelle posture adopter en médiation ?", None,
     ["Neutre", "Factuelle", "Ferme sur le cadre", "Désigner rapidement un coupable"], [0, 1, 2],
     "L'objectif est de pouvoir travailler ensemble, pas de désigner un coupable."),
    ("single", "Face à des faits de harcèlement, le manager doit :", None,
     ["Attendre que ça passe", "Alerter sans attendre les RH et les dispositifs internes", "Régler seul", "Ignorer"], [1],
     "L'employeur a une obligation de prévention et d'action."),
    ("single", "Face à une baisse de performance, que faire d'abord ?", None,
     ["Sanctionner", "Comprendre la cause", "Ignorer", "Changer le collaborateur de service"], [1],
     "La cause peut être la compétence, la motivation, la charge, l'organisation ou une difficulté personnelle."),
    ("single", "Comment se déroule un recadrage ?", None,
     ["En public, avec colère", "En privé, de façon calme, ferme et factuelle", "Par email uniquement", "Sans parler des faits"], [1],
     "Faits précis, rappel de la règle, écoute, engagement, conséquences annoncées."),
    ("single", "Le manager peut-il sanctionner seul un salarié ?", None,
     ["Oui, toujours", "Non, il s'appuie systématiquement sur les RH", "Oui, oralement", "Oui, s'il est en colère"], [1],
     "La procédure disciplinaire est encadrée par le Code du travail et le règlement intérieur."),
    ("single", "Comment annoncer une décision difficile venue de la direction ?", None,
     ["« Ce n'est pas moi, c'est la direction »", "Clairement, en expliquant et en écoutant les réactions", "En la cachant", "En la critiquant"], [1],
     "On ne se désolidarise pas et on fait remonter les difficultés."),
    ("single", "Pourquoi le manager doit-il aussi prendre soin de lui ?", None,
     ["Ce n'est pas nécessaire", "Gérer les situations difficiles est éprouvant ; il a besoin de soutien", "Pour éviter de travailler", "Par obligation légale"], [1],
     "Responsable, RH, pairs et formation sont des ressources précieuses."),
    ("single", "Quel calendrier convient à une prise de poste sur trois mois ?", None,
     ["Tout changer le premier mois", "Écouter, puis partager un diagnostic et agir, puis installer et faire le bilan", "Attendre six mois", "Recruter immédiatement"], [1],
     "Un calendrier progressif évite de vouloir tout transformer d'emblée."),
]

MODULES = [
    {"position": 1, "title": "Devenir manager", "status": "published",
     "description": "Le rôle de manager, la prise de poste et le leadership.",
     "lessons": [
         ("role-manager", "Le rôle du manager", "Missions, interface, anciens collègues.", M1_L1, 25),
         ("prise-de-poste", "Réussir sa prise de poste", "Écouter, partager, agir.", M1_L2, 25),
         ("leadership", "Leadership et confiance", "Légitimité, exemplarité, risques psychosociaux.", M1_L3, 20),
     ], "quiz": ("Quiz — Devenir manager", QUIZ_M1)},
    {"position": 2, "title": "Piloter l'activité", "status": "published",
     "description": "Objectifs, organisation et délégation.",
     "lessons": [
         ("objectifs", "Donner du sens et fixer des objectifs", "SMART, indicateurs, effets pervers.", M2_L1, 25),
         ("organiser", "Organiser le travail", "Répartition, compétences, priorités, rituels.", M2_L2, 25),
         ("deleguer", "Déléguer", "Étapes, niveaux d'autonomie, pièges.", M2_L3, 20),
     ], "quiz": ("Quiz — Piloter l'activité", QUIZ_M2)},
    {"position": 3, "title": "Accompagner et motiver", "status": "published",
     "description": "Styles de management, feedback et motivation.",
     "lessons": [
         ("styles", "Adapter son style", "Management situationnel.", M3_L1, 20),
         ("feedback", "Donner du feedback", "Reconnaissance, méthode DESC.", M3_L2, 25),
         ("motiver", "Motiver son équipe", "Leviers, reconnaissance, démotivation.", M3_L3, 25),
     ], "quiz": ("Quiz — Accompagner et motiver", QUIZ_M3)},
    {"position": 4, "title": "Entretiens et développement", "status": "published",
     "description": "Entretiens, recrutement, intégration et développement des compétences.",
     "lessons": [
         ("entretiens", "Les entretiens", "Mensuel, annuel, professionnel, biais.", M4_L1, 25),
         ("recruter", "Recruter et intégrer", "Besoin, entretien, non-discrimination.", M4_L2, 25),
         ("developper", "Développer les compétences", "70-20-10, coaching, droit à l'erreur.", M4_L3, 20),
     ], "quiz": ("Quiz — Entretiens et développement", QUIZ_M4)},
    {"position": 5, "title": "Situations difficiles", "status": "published",
     "description": "Conflits, recadrage, décisions difficiles et mini-projet.",
     "lessons": [
         ("conflits", "Gérer les conflits", "Médiation, posture, harcèlement.", M5_L1, 25),
         ("recadrer", "Performance et recadrage", "Démarche, recadrage, décisions difficiles.", M5_L2, 25),
         ("mini-projet", "Mini-projet : votre plan de prise de poste", "Trois mois pour réussir.", M5_L3, 40),
     ], "quiz": ("Quiz — Situations difficiles", QUIZ_M5)},
]
