"""Contenu de la formation « Anglais B1 » (SMK Academy).

Explications en français (vouvoiement), exemples en anglais britannique avec traduction quand elle est utile.
Niveau visé : B1 du CECRL, pour des francophones ayant le niveau A2 (suite de « Anglais A1 » et « Anglais A2 »).
Blocs ```text pour les exemples, dialogues et modèles de textes, ```solution-text pour les corrections.
`scripts/build_seed.py --content anglais_b1 --json` produit content/build/anglais-b1.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("anglais_b1_m3_m5", _Path(__file__).with_name("anglais_b1_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "anglais-b1",
    "title": "Anglais B1",
    "subtitle": "Se débrouiller dans la plupart des situations.",
    "description": (
        "Passez du niveau A2 à un anglais autonome : raconter une expérience, parler de vos projets, "
        "faire des hypothèses, donner des conseils, exprimer et défendre une opinion avec nuance. "
        "La formation consolide les temps (present perfect, past perfect, futurs), les conditionnels, "
        "le passif, le discours indirect et les relatives, puis vous entraîne à comprendre l'essentiel "
        "d'un échange et à rédiger un e-mail semi-formel, un compte rendu et un court essai argumenté. "
        "Chaque leçon signale les pièges des francophones et se termine par des exercices corrigés ; "
        "un mini-projet final réunit un texte argumenté et un échange oral simulé."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Anglais",
    "cover_label": "B1",
    "level": "intermediaire",
    "duration_minutes": 1200,
    "objectives": [
        "Exprimer une opinion argumentée",
        "Comprendre l'essentiel d'un échange",
        "Rédiger un texte simple et cohérent",
    ],
    "prerequisites": ["Niveau A2"],
    "status": "published",
    "is_premium": False,
    "position": 58,
}

# ---------------------------------------------------------------------------
# Module 1 — Relier le passé et le présent, raconter
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue au niveau B1

Le niveau **B1** du CECRL (Cadre européen commun de référence pour les langues) est celui de l'**utilisateur indépendant** : vous vous débrouillez dans la plupart des situations de la vie courante, vous racontez une expérience, vous exprimez une opinion et vous la justifiez brièvement. Vous n'avez plus besoin qu'on vous parle lentement sur des sujets familiers.

Quelques repères pour toute la formation :

- **Anglais britannique**, comme dans les niveaux A1 et A2 de SMK Academy : *colour*, *organise*, *flat*, *holiday*, *at the weekend*. Les variantes américaines sont signalées quand elles sont utiles.
- **Méthode.** Lisez les exemples **à voix haute** et réécrivez-les en changeant un élément (le sujet, le temps, la négation). C'est en manipulant les phrases qu'on les retient.
- **Pièges.** Les encadrés « Piège » signalent les erreurs typiques des francophones. Ce sont souvent des traductions mot à mot.

Nous commençons par le temps qui pose le plus de problèmes aux francophones : le **present perfect**.

## Rappel : la forme du present perfect

Le present perfect se forme avec **have / has + participe passé** :

| Forme | Exemple | Traduction |
|---|---|---|
| affirmative | *I've finished my report.* | J'ai fini mon rapport. |
| négative | *She hasn't called yet.* | Elle n'a pas encore appelé. |
| question | *Have you ever been to Scotland?* | Êtes-vous déjà allé(e) en Écosse ? |
| réponse courte | *Yes, I have. / No, I haven't.* | Oui. / Non. |

Les participes passés réguliers se terminent en **-ed** (*worked*, *visited*) ; les irréguliers sont à apprendre (*been, done, gone, seen, written, known, taken, made, found, lost…*). Le niveau A2 vous a présenté les plus courants.

## Une idée clé : le lien avec le présent

Le present perfect relie une action passée au **moment présent**. Le français utilise le passé composé à la fois pour ce lien et pour un passé daté ; l'anglais, lui, sépare les deux :

| Situation | Temps anglais | Exemple |
|---|---|---|
| moment passé **précis** ou terminé | prétérit | *I **lost** my keys yesterday.* |
| conséquence **actuelle**, moment non précisé | present perfect | *I**'ve lost** my keys.* (je ne les ai toujours pas) |

> Piège : avec un marqueur de temps terminé (*yesterday, last week, in 2019, two days ago, when I was a child*), le present perfect est **impossible**. *I have seen him yesterday* est faux ; dites *I saw him yesterday*.

Les questions en *When…?* appellent aussi le prétérit : *When **did** you **arrive**?* et non *When have you arrived?*

## Trois emplois principaux

**1. L'expérience de vie** (« déjà », « jamais ») avec *ever*, *never*, *before*, *once*, *twice*, *three times* :

```text
Have you ever tried Indian food?          Avez-vous déjà goûté la cuisine indienne ?
I've never been to Wales.                 Je ne suis jamais allé(e) au pays de Galles.
We've seen that film twice.               Nous avons vu ce film deux fois.
```

Dès que l'on donne des détails datés, on passe au prétérit : *I've been to Edinburgh. I **went** there **last summer** with my sister.*

**2. Un passé récent avec un résultat** : *just* (à l'instant), *already* (déjà), *yet* (dans les questions et négations : déjà / encore).

```text
I've just sent you the file.              Je viens de vous envoyer le fichier.
Have you finished yet? — Not yet.         Vous avez déjà fini ? — Pas encore.
They've already booked the hotel.         Ils ont déjà réservé l'hôtel.
```

*Just* et *already* se placent entre *have* et le participe ; *yet* se place en fin de phrase.

**3. Une situation commencée dans le passé et qui dure encore**, avec *for* et *since*. C'est l'emploi qui piège le plus les francophones, car le français utilise le **présent** avec « depuis ».

## « Depuis » : for, since et le present perfect

```text
I've lived in Lyon for six years.         J'habite à Lyon depuis six ans.
She's worked here since March.            Elle travaille ici depuis mars.
We've known each other since 2015.        Nous nous connaissons depuis 2015.
```

> Piège n° 1 des francophones : *I live in Lyon since six years* est doublement faux. Le verbe doit être au present perfect (la situation a commencé dans le passé et continue) et « depuis + durée » se dit *for*.

| Mot | Suivi de | Exemples |
|---|---|---|
| *for* | une **durée** | for ten minutes, for three weeks, for a long time, for ages |
| *since* | un **point de départ** | since Monday, since 9 o'clock, since 2020, since I was a child |

Pour demander la durée, on utilise *How long…?* :

```text
How long have you had this car?           Depuis combien de temps avez-vous cette voiture ?
— I've had it for two years. / Since 2024.
```

Attention : *since* peut introduire une proposition au **prétérit** pour donner le point de départ : *I've lived here **since I moved** to France.* (depuis que je suis arrivé(e) en France).

## For, ago, during : ne pas les confondre

| Mot | Sens | Temps habituel | Exemple |
|---|---|---|---|
| *for* | pendant / depuis (durée) | tous | *I stayed for a week.* / *I've been here for a week.* |
| *ago* | il y a (moment passé) | prétérit | *I arrived a week ago.* |
| *during* | pendant (au cours de) + nom | tous | *during the meeting, during the holidays* |

*During* répond à « quand ? » et est suivi d'un **nom** d'événement ou de période (*during the film*) ; *for* répond à « combien de temps ? » et est suivi d'une durée. *During three hours* est donc faux : dites *for three hours*.

## Le present perfect avec des périodes non terminées

Avec *today, this morning, this week, this year, recently, lately, so far* (jusqu'ici), on emploie le present perfect si la période **n'est pas finie** :

```text
I've had three coffees today.             (la journée continue)
We haven't had much rain this month.
So far, we've sold 200 tickets.           Jusqu'ici, nous avons vendu 200 billets.
```

Comparez : *I **had** three coffees **this morning*** se dit l'après-midi, quand la matinée est terminée.

## Been ou gone ?

- *She's **gone** to London.* : elle est partie à Londres et elle y est encore.
- *She's **been** to London.* : elle est allée à Londres (et elle est revenue) ; c'est une expérience.

## Repère de prononciation

À l'oral, *have* et *has* se réduisent presque toujours : *I've* (« aïv »), *she's* (« chiz »), *we've* (« wiv »). Le *'s* de *she's* peut donc valoir *is* ou *has* : *She's working* (is), *She's worked* (has). C'est le participe passé qui vous indique qu'il s'agit de *has*.

## À retenir

- Present perfect = **have / has + participe passé** ; il relie le passé au présent.
- Moment passé précis ou question en *When…?* → **prétérit**, jamais present perfect.
- « Depuis » + situation qui continue → present perfect : *I've lived here **for** six years / **since** 2020.*
- *for* + durée, *since* + point de départ, *ago* + prétérit, *during* + nom.
- *just*, *already* entre l'auxiliaire et le participe ; *yet* en fin de phrase interrogative ou négative.
- *been* = aller et revenir ; *gone* = parti et pas encore revenu.

## Exercices

### Exercice 1 — Prétérit ou present perfect ?

Mettez le verbe entre parenthèses au temps qui convient : (a) I ___ (meet) Sarah at a conference two years ago. (b) ___ you ever ___ (work) abroad? (c) We ___ (not / finish) the project yet. (d) When ___ you ___ (start) learning English? (e) My brother ___ (live) in Manchester since 2021.

```solution-text
(a) I met Sarah at a conference two years ago.        → « ago » : prétérit
(b) Have you ever worked abroad?                      → expérience de vie
(c) We haven't finished the project yet.              → « yet » : lien avec le présent
(d) When did you start learning English?              → « When…? » : prétérit
(e) My brother has lived in Manchester since 2021.    → situation qui continue
```

### Exercice 2 — For, since, ago ou during ?

Complétez : (a) I've had this phone ___ last Christmas. (b) They moved to Bristol ten years ___. (c) She fell asleep ___ the film. (d) We've been friends ___ more than twenty years. (e) He hasn't called me ___ Tuesday.

```solution-text
(a) since last Christmas   → point de départ
(b) ten years ago          → moment passé, avec le prétérit
(c) during the film        → au cours de + nom
(d) for more than twenty years → durée
(e) since Tuesday          → point de départ
```

### Exercice 3 — Traduisez

(a) J'apprends l'anglais depuis trois ans. (Utilisez *study*.) (b) Depuis combien de temps connaissez-vous Paul ? (c) Je ne suis jamais allé(e) en Irlande, mais ma sœur y est allée l'année dernière. (d) Elle est partie au Canada (elle y est encore).

```solution-text
(a) I've studied English for three years.  (On peut aussi dire : I've been studying English for three years — voir la leçon suivante.)
(b) How long have you known Paul?          → « know » au present perfect, jamais « How long do you know »
(c) I've never been to Ireland, but my sister went there last year.
(d) She's gone to Canada.
```
"""

M1_L2 = r"""
## Une action qui dure et qui continue

Dans la leçon précédente, vous avez vu *I've lived here for six years*. L'anglais possède une deuxième forme pour exprimer une activité commencée dans le passé et qui se poursuit (ou vient de s'arrêter) : le **present perfect continu** (*present perfect continuous*).

```text
I've been waiting for twenty minutes.     J'attends depuis vingt minutes.
It's been raining since this morning.     Il pleut depuis ce matin.
How long have you been learning English?  Depuis combien de temps apprenez-vous l'anglais ?
```

## La forme

**have / has + been + verbe en -ing**

| Forme | Exemple |
|---|---|
| affirmative | *She**'s been working** on this report all day.* |
| négative | *I **haven't been sleeping** well lately.* |
| question | ***Have** you **been waiting** long?* |
| réponse courte | *Yes, I have. / No, I haven't.* |

Le verbe *been* ne change jamais. Règles d'orthographe du -ing (déjà vues en A1 et A2) : *make → making*, *run → running*, *travel → travelling* (britannique ; *traveling* en américain).

## Premier emploi : insister sur la durée d'une activité

Avec *for*, *since* et *How long…?*, le present perfect continu met l'accent sur l'**activité qui se prolonge** :

```text
We've been living in this flat since 2022.
He's been playing the guitar for ten years.
How long have they been going out together?   Depuis combien de temps sortent-ils ensemble ?
```

Avec les verbes *live*, *work*, *study*, *teach*, les deux formes sont souvent possibles et le sens change peu :

```text
I've worked here for five years.           (fait, situation stable)
I've been working here for five years.     (activité vue dans sa durée)
```

> Piège : là encore, pas de présent simple. *I wait for twenty minutes* ou *I am waiting since twenty minutes* sont faux. Pensez « depuis = present perfect (continu) ».

## Deuxième emploi : une activité récente qui explique la situation

Le present perfect continu explique ce que l'on **voit** ou **ressent** maintenant, à cause d'une activité récente, même si elle vient de s'arrêter :

```text
You look tired. — Yes, I've been running.          Tu as l'air fatigué. — Oui, j'ai couru.
Your hands are dirty. Have you been gardening?
Sorry I'm late. Have you been waiting long?
It's been raining. The streets are wet.
```

L'activité n'est pas forcément terminée, et ce qui compte n'est pas son résultat mais ses **traces**.

## Simple ou continu ? Le résultat ou l'activité

C'est la distinction la plus utile au niveau B1 :

| Present perfect simple | Present perfect continu |
|---|---|
| le **résultat**, ce qui est accompli | l'**activité**, sa durée |
| répond à *How much? How many?* | répond à *How long?* |
| *I've written five emails this morning.* | *I've been writing emails all morning.* |
| *She's read the whole book.* (fini) | *She's been reading that book for weeks.* (pas fini) |
| *I've painted the kitchen.* (c'est fait) | *I've been painting the kitchen.* (j'ai de la peinture partout, ce n'est peut-être pas fini) |

Dès qu'il y a un **nombre** ou une **quantité** (*three times, five emails, 200 kilometres*), on choisit le simple : *I've been calling you three times* est incorrect ; dites *I've called you three times*.

## Les verbes d'état n'aiment pas la forme continue

Comme au présent (vu au niveau A2), les **verbes d'état** (*stative verbs*) ne se mettent normalement pas à la forme en -ing. Ils décrivent un état, une opinion, une possession, une perception, pas une action :

| Catégorie | Verbes |
|---|---|
| connaissance, opinion | know, believe, understand, think (= penser que), agree, remember |
| goûts | like, love, hate, prefer, want |
| possession | have (= posséder), own, belong |
| état | be, seem, exist, need |

```text
I've known Tom since we were at school.        (et non : I've been knowing)
How long have you had your dog?                (et non : have you been having)
She's always wanted to visit Japan.
```

Remarque : *have* au sens d'une activité (*have lunch, have a shower, have a good time*) accepte la forme continue : *We've been having problems with the printer.*

## Comparer les trois temps

Voici une même situation racontée de trois façons :

```text
Léa started working at the library in 2023.        → fait daté : prétérit
Léa has worked at the library since 2023.          → situation stable qui continue
Léa has been working at the library since 2023.    → même idée, l'accent est mis sur l'activité
```

Et pour un fait terminé : *Léa **worked** at the library **for** two years, then she moved to Nantes.* (elle n'y travaille plus : prétérit).

> Repère : *for* + prétérit = durée terminée (« pendant »). *for* + present perfect = durée qui continue (« depuis »). *I lived in London for two years* : je n'y vis plus. *I've lived in London for two years* : j'y vis encore.

## Expressions utiles pour parler d'une durée

```text
It's been ages since I last saw you.       Ça fait une éternité que je ne t'ai pas vu.
It's two years since we moved.             Ça fait deux ans que nous avons déménagé.
I haven't seen him for months.             Je ne l'ai pas vu depuis des mois.
This is the first time I've driven on the left.   C'est la première fois que je conduis à gauche.
```

> Piège : *It's the first time I drive on the left* est un calque du français. Après *It's the first / second time*, l'anglais utilise le **present perfect** : *It's the first time I've driven…*

## Dialogue : retrouvailles

```text
Owen:  Léa! I haven't seen you for ages. How are you?
Léa:   Owen! I'm fine, thanks. I've been really busy, actually.
Owen:  Oh? What have you been doing?
Léa:   I've been preparing for an exam. I've been studying every evening for two months.
Owen:  Wow. Have you taken it yet?
Léa:   Not yet, it's next Friday. And you? Are you still at the bank?
Owen:  No, I left last year. I've started my own business. I've been working from home since January.
Léa:   That's great! How's it going?
Owen:  Well, I've found five clients so far, so I'm quite happy.
```

Observez : *I've been studying* (activité qui dure), *Have you taken it yet?* (résultat attendu), *I left last year* (moment précis), *I've found five clients so far* (quantité : simple).

## À retenir

- Present perfect continu = **have / has + been + -ing**.
- Il insiste sur la **durée** d'une activité (*How long…? for, since*) ou explique une situation présente par une **activité récente** (*You look tired — I've been running*).
- Simple = résultat, quantité (*How many?*) ; continu = activité, durée (*How long?*).
- Les verbes d'état (*know, like, have* = posséder, *believe*) restent au present perfect simple.
- *for* + prétérit = c'est fini ; *for* + present perfect = cela continue.
- *It's the first time I've…* + present perfect.

## Exercices

### Exercice 1 — Simple ou continu ?

Choisissez : (a) I ___ (read) three books this month. (b) She ___ (wait) for the bus for half an hour. (c) How long ___ you ___ (know) your best friend? (d) Your eyes are red. ___ you ___ (cry)? (e) We ___ (paint) the living room all weekend, and we still haven't finished.

```solution-text
(a) I've read three books this month.         → quantité : simple
(b) She's been waiting for the bus for half an hour. → durée d'une activité
(c) How long have you known your best friend? → « know » : verbe d'état
(d) Have you been crying?                     → trace visible d'une activité récente
(e) We've been painting the living room all weekend. → activité non terminée
```

### Exercice 2 — Repérez l'erreur

Chaque phrase contient une erreur : (a) *I'm learning English since September.* (b) *I've been calling you four times!* (c) *How long are you married?* (d) *It's the first time I eat sushi.*

```solution-text
(a) I've been learning English since September.   → « depuis » : present perfect continu
(b) I've called you four times!                   → nombre de fois : simple
(c) How long have you been married?               → « be » : verbe d'état, present perfect simple
(d) It's the first time I've eaten sushi.          → « the first time » + present perfect
```

### Exercice 3 — Parlez de vous

Écrivez quatre phrases vraies pour vous : deux au present perfect continu avec *for* ou *since*, une au present perfect simple avec une quantité, une au prétérit avec *ago*.

```solution-text
Exemple de réponse :
I've been living in Toulouse since 2019.
I've been learning English for about four years.
I've visited London three times.
I started a new job six months ago.
Vérifiez : « been + -ing » pour la durée, simple pour la quantité, prétérit avec « ago ».
```
"""

M1_L3 = r"""
## Raconter une histoire en anglais

Pour raconter un souvenir, un incident ou un voyage, l'anglais combine trois temps du passé. Vous connaissez déjà le **prétérit** (niveau A2). Nous ajoutons ici le **past continuous** (passé continu) et le **past perfect** (plus-que-parfait).

| Temps | Rôle dans le récit | Exemple |
|---|---|---|
| prétérit | les **événements** principaux, dans l'ordre | *The phone rang. I answered it.* |
| past continuous | le **décor**, l'action en cours | *It was raining. I was cooking.* |
| past perfect | ce qui s'était passé **avant** | *The train had already left.* |

## Le past continuous : forme

**was / were + verbe en -ing**

```text
I was watching TV.            Je regardais la télé.
They were having dinner.      Ils dînaient.
Was it snowing? — Yes, it was. / No, it wasn't.
What were you doing at 8 o'clock last night?
```

*was* avec *I, he, she, it* ; *were* avec *you, we, they*.

## Le past continuous : emplois

**1. Une action en cours à un moment précis du passé.**

```text
At 7 a.m. I was still sleeping.            À 7 h, je dormais encore.
This time last year we were living in Spain.
```

**2. Le décor d'une histoire** : ce qui se passait autour, l'ambiance.

```text
It was a cold evening in December. The wind was blowing and people were hurrying home.
```

**3. Une action en cours interrompue par un événement plus court** : past continuous pour l'action longue, prétérit pour l'événement.

```text
I was cooking when the phone rang.         Je faisais la cuisine quand le téléphone a sonné.
While we were walking in the park, we saw a fox.
```

**4. Deux actions longues simultanées**, souvent avec *while* :

```text
While I was washing up, my husband was putting the children to bed.
```

> Repère : *when* introduit plutôt l'événement court (prétérit), *while* l'action longue (past continuous). *I was reading **when** she arrived* / ***While** I was reading, she arrived.*

## Imparfait français ≠ past continuous

L'imparfait français ne se traduit **pas toujours** par le past continuous.

- Pour une **habitude** passée, l'anglais utilise le prétérit ou *used to* (vu en A2) : *Quand j'étais petit, je jouais au foot le samedi* → *When I was little, I **played** / I **used to play** football on Saturdays.* Et non *I was playing*.
- Pour un **état** (verbes d'état) : *Il était fatigué, il savait la vérité* → *He **was** tired, he **knew** the truth.* (et non *was knowing*).

Le past continuous traduit l'imparfait seulement quand il s'agit d'une **action en cours** à un moment donné.

## Le past perfect : forme

**had + participe passé**, à toutes les personnes. À l'oral, *had* se contracte en *'d* :

```text
When we got to the cinema, the film had already started.
Quand nous sommes arrivés au cinéma, le film avait déjà commencé.

I didn't recognise him because he'd grown a beard.
Je ne l'ai pas reconnu parce qu'il s'était laissé pousser la barbe.

Had you ever flown before that trip? — No, I hadn't.
```

Attention : *he'd* peut aussi signifier *he would*. Le mot qui suit vous renseigne : participe passé → *had* (*he'd grown*), base verbale → *would* (*he'd grow*).

## Le past perfect : emploi

Il exprime une action **antérieure** à un autre moment du passé, le « passé du passé ». Comparez :

```text
When I arrived, Tom left.           → j'arrive, puis Tom part (deux actions successives)
When I arrived, Tom had left.       → Tom était déjà parti quand je suis arrivé(e)
```

On le trouve souvent avec *already*, *just*, *never… before*, *by the time* (le temps que, au moment où) et *after* :

```text
By the time the ambulance arrived, the man had stood up and walked away.
It was the first time I had seen the sea.     C'était la première fois que je voyais la mer.
After she had finished her degree, she travelled round Asia.
```

> Repère : n'abusez pas du past perfect. Si les événements sont racontés **dans l'ordre**, le prétérit suffit : *I got up, had a shower and left.* Le past perfect sert quand on **revient en arrière**. Avec *after* ou *before*, qui indiquent déjà l'ordre, le prétérit est souvent possible aussi : *After she finished her degree, she travelled…*

## Les mots pour enchaîner un récit

| Fonction | Expressions |
|---|---|
| commencer | *It all started when…*, *A few years ago…*, *One day…*, *Last summer…* |
| enchaîner | *then*, *after that*, *next*, *later*, *a few minutes later* |
| surprise | *suddenly*, *all of a sudden*, *to my surprise* |
| simultanéité | *while*, *as*, *meanwhile* |
| finir | *in the end* (finalement), *eventually* (au bout du compte), *finally* |
| commenter | *luckily* (heureusement), *unfortunately* (malheureusement) |

> Piège : *eventually* signifie « finalement, au bout du compte », jamais « éventuellement » (*possibly*). Et *at the end* veut dire « à la fin (de quelque chose) » : *at the end of the film*. Pour « finalement », dites *in the end*.

## Un récit modèle

```text
A strange evening

Last November, I was driving home from work. It was dark and it was raining heavily.
I was listening to the radio when, suddenly, the engine stopped. I had filled the tank
that morning, so I knew it wasn't the petrol. I didn't have much signal on my phone,
and I was starting to worry.

A few minutes later, a car stopped behind me. A young woman got out and asked if I
needed help. Luckily, she was a mechanic! She looked at the engine and found that a
cable had come loose. Ten minutes later, the car was working again. I had never met
such a kind stranger before. In the end, I got home only half an hour late.
```

Repérez : le décor au past continuous (*was driving, was raining, was listening*), les événements au prétérit (*stopped, got out, found*), les retours en arrière au past perfect (*had filled, had come loose, had never met*), et les connecteurs (*suddenly, a few minutes later, luckily, in the end*).

Vocabulaire : *petrol* (essence, britannique ; *gas* en américain), *signal* (réseau), *come loose* (se desserrer, se détacher), *stranger* (inconnu, et non « étranger », qui se dit *foreigner*).

## À retenir

- **Prétérit** pour les événements, **past continuous** (*was / were + -ing*) pour le décor et l'action en cours, **past perfect** (*had + participe*) pour l'antériorité.
- *I was cooking **when** the phone rang* : action longue interrompue par un événement court.
- L'imparfait d'habitude se traduit par le prétérit ou *used to*, pas par le past continuous.
- *When I arrived, he left* (ensuite) ≠ *When I arrived, he had left* (avant).
- *In the end* = finalement ; *eventually* = au bout du compte ; *at the end of* = à la fin de.

## Exercices

### Exercice 1 — Past continuous ou prétérit ?

Mettez les verbes au bon temps : (a) While I ___ (walk) to work, I ___ (see) an accident. (b) What ___ you ___ (do) when the lights ___ (go) out? (c) She ___ (break) her leg while she ___ (ski) in the Alps. (d) When I was a child, I ___ (go) to my grandparents' every summer.

```solution-text
(a) While I was walking to work, I saw an accident.
(b) What were you doing when the lights went out?
(c) She broke her leg while she was skiing in the Alps.
(d) When I was a child, I went (ou I used to go) to my grandparents' every summer.
    → habitude passée : pas de past continuous
```

### Exercice 2 — Le past perfect

Reliez les deux phrases avec le mot indiqué en utilisant le past perfect pour l'action la plus ancienne : (a) The meeting finished. I arrived. (*when*) (b) I lost my wallet. I couldn't pay. (*because*) (c) We never tasted haggis. We went to Edinburgh. (*before*)

```solution-text
(a) When I arrived, the meeting had finished (ou had already finished).
(b) I couldn't pay because I had lost my wallet.
(c) We had never tasted haggis before we went to Edinburgh.
```

### Exercice 3 — Racontez

En six à huit phrases, racontez un petit incident (un retard, une rencontre, un objet perdu). Utilisez au moins deux verbes au past continuous, un au past perfect et trois connecteurs.

```solution-text
Exemple de réponse :
Last spring, I was waiting for my train at Lille station. I was reading a magazine and I wasn't paying attention to the announcements. Suddenly, I realised that the platform was empty: my train had left from another platform! I ran to the information desk. Luckily, there was another train an hour later. In the end, I arrived in Paris just in time for my sister's birthday dinner.
Vérifiez : décor au past continuous, événements au prétérit, retour en arrière au past perfect.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Futur, hypothèses et conseils
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Plusieurs façons de parler de l'avenir

Le français a surtout le futur simple et le futur proche. L'anglais, lui, choisit sa forme selon **la manière dont on voit l'avenir** : décision du moment, projet, rendez-vous fixé, horaire officiel, prédiction. Le niveau A2 vous a présenté *will*, *be going to* et le présent continu ; nous les précisons ici et ajoutons le **future continuous**.

## Will : décision immédiate, promesse, offre, prédiction

**will + base verbale** (contraction *'ll*, négation *won't*) :

| Emploi | Exemple | Traduction |
|---|---|---|
| décision prise **sur le moment** | *The phone's ringing. I'll get it.* | Je vais répondre. |
| offre | *I'll help you with your bags.* | Je vais vous aider. |
| promesse | *I won't tell anyone, I promise.* | Je ne le dirai à personne. |
| prédiction, opinion | *I think it'll be a great party.* | Je pense que ce sera une super fête. |
| fait futur | *I'll be thirty next year.* | J'aurai trente ans l'an prochain. |

Les prédictions avec *will* s'accompagnent souvent de *I think*, *I'm sure*, *probably* (après *will*), *I don't think… will* :

```text
She'll probably be late.            Elle sera probablement en retard.
I don't think it'll rain.           Je ne pense pas qu'il pleuve.  (et non : I think it won't rain)
```

## Be going to : intention, prédiction fondée sur une preuve

**am / is / are going to + base verbale**

```text
I'm going to look for a new job.             → intention, décidée avant
We're going to repaint the kitchen in May.
Look at those clouds. It's going to rain.    → indice visible maintenant
Watch out! You're going to fall!
```

Comparez la décision du moment et l'intention déjà prise :

```text
A: We've run out of milk.
B: Oh, I'll buy some on my way home.        → décision prise à l'instant
A: Why have you got your coat on?
B: I'm going to buy some milk.              → décision prise avant de parler
```

## Le présent continu : rendez-vous et arrangements

Pour un projet **organisé** avec d'autres personnes, une date et souvent un lieu (comme dans un agenda), on utilise le **présent continu** :

```text
I'm meeting Sarah for lunch on Friday.       Je déjeune avec Sarah vendredi.
We're flying to Dublin tomorrow morning.
What are you doing at the weekend?           Que faites-vous ce week-end ?
```

La différence avec *going to* est souvent mince : *going to* insiste sur l'intention, le présent continu sur l'organisation (billets achetés, rendez-vous pris).

## Le présent simple : horaires et programmes

Pour un horaire officiel (transport, cours, spectacle), on emploie le **présent simple** :

```text
The train leaves at 7.15.                    Le train part à 7 h 15.
The film starts at eight.
Term begins on 4 September.
```

## Après when, as soon as, before… : le présent, pas will

C'est une erreur très fréquente des francophones, car le français met le futur après « quand » :

```text
When I get home, I'll call you.              Quand je rentrerai, je t'appellerai.
I'll tell her as soon as she arrives.        Je le lui dirai dès qu'elle arrivera.
Don't leave before I come back.
We'll wait until the rain stops.
```

> Piège : *When I will get home* est faux. Après *when, as soon as, before, after, until, once* (une fois que) dans une phrase au futur, l'anglais utilise le **présent**. Même règle après *if* (voir la leçon suivante).

## Le future continuous : initiation

**will be + verbe en -ing**. Il exprime une action **en cours à un moment précis du futur** :

```text
This time tomorrow, I'll be flying to Edinburgh.
Demain à la même heure, je serai en train de voler vers Édimbourg.

Don't call me at 8 — we'll be having dinner.
Ne m'appelez pas à 20 h, nous serons en train de dîner.
```

Il sert aussi à poser une question **polie** sur les projets de quelqu'un, sans avoir l'air de demander un service :

```text
Will you be using the car this evening?      Comptez-vous utiliser la voiture ce soir ?
Will you be staying for dinner?
```

C'est l'équivalent futur du past continuous (*At 8 p.m. yesterday I was having dinner*).

## Tableau récapitulatif

| Situation | Forme | Exemple |
|---|---|---|
| décision spontanée, offre, promesse | *will* | *I'll call you back.* |
| prédiction (opinion) | *will* | *I think they'll win.* |
| intention | *be going to* | *I'm going to learn to drive.* |
| prédiction (indice visible) | *be going to* | *It's going to be a hot day.* |
| rendez-vous organisé | présent continu | *I'm seeing the dentist on Monday.* |
| horaire officiel | présent simple | *The bus leaves at 9.* |
| action en cours dans le futur | *will be + -ing* | *I'll be working at 10.* |

## Dialogue : organiser un week-end

```text
Hannah: What are you doing this weekend?
Karim:  I'm visiting my cousins in Brighton on Saturday. I'm taking the 9.30 train.
Hannah: Lovely! Are you going to stay the night?
Karim:  No, I'm coming back on Saturday evening. My train leaves at 8.
Hannah: Then maybe we could do something on Sunday?
Karim:  Good idea. I'll call you when I get up. But not too early!
Hannah: Don't worry, I'll be sleeping until ten anyway.
```

Analyse : *I'm visiting*, *I'm taking* (arrangements) ; *Are you going to stay* (intention) ; *My train leaves* (horaire) ; *I'll call you when I get up* (décision + présent après *when*) ; *I'll be sleeping* (action en cours à un moment futur).

## À retenir

- *will* : décision du moment, offre, promesse, prédiction d'opinion.
- *be going to* : intention déjà décidée, prédiction fondée sur un indice.
- Présent continu : rendez-vous organisé ; présent simple : horaire officiel.
- Après *when, as soon as, until, before, after* : **présent**, jamais *will*.
- *will be + -ing* : action en cours à un moment du futur ; question polie sur les projets.

## Exercices

### Exercice 1 — Choisissez la forme

(a) A: I'm cold. B: Wait, I ___ (close) the window. (b) I ___ (have) a party on Saturday; I've already invited twenty people. (c) The conference ___ (start) at 9 a.m. on Monday. (d) Look at that driver! He ___ (crash)! (e) I promise I ___ (not / be) late.

```solution-text
(a) I'll close the window.           → décision du moment / offre
(b) I'm having a party (ou I'm going to have) → projet organisé
(c) The conference starts at 9 a.m.  → programme officiel
(d) He's going to crash!             → indice visible
(e) I won't be late.                 → promesse
```

### Exercice 2 — Corrigez

(a) *I will call you when I will arrive.* (b) *I think it won't be difficult.* (c) *What do you do tomorrow evening?* (d) *As soon as I will finish, I send you the file.*

```solution-text
(a) I'll call you when I arrive.
(b) I don't think it'll be difficult.         → la négation porte sur « think »
(c) What are you doing tomorrow evening?      → arrangement : présent continu
(d) As soon as I finish, I'll send you the file.
```

### Exercice 3 — Future continuous

Traduisez : (a) Demain à 10 h, je serai en train de passer mon examen. (b) Comptez-vous utiliser l'imprimante cet après-midi ? (c) N'appelez pas à midi, nous serons en train de déjeuner.

```solution-text
(a) At 10 tomorrow, I'll be taking my exam.   (en britannique : « take » ou « sit » an exam)
(b) Will you be using the printer this afternoon?
(c) Don't call at noon — we'll be having lunch.
```
"""

M2_L2 = r"""
## Exprimer des conditions et des hypothèses

Les phrases avec *if* (si) permettent de parler de vérités générales, de possibilités réelles et de situations imaginaires. L'anglais les classe traditionnellement en « conditionnels » numérotés. Au niveau B1, vous devez maîtriser les types **0, 1 et 2**.

| Type | Sens | Proposition *if* | Proposition principale |
|---|---|---|---|
| 0 | vérité générale | présent | présent |
| 1 | futur possible, réel | présent | *will* + base |
| 2 | hypothèse irréelle ou peu probable | prétérit | *would* + base |

Une règle commune : **jamais de *will* ni de *would* juste après *if*** dans ces phrases.

## Type 0 : ce qui est toujours vrai

```text
If you heat water to 100 degrees, it boils.      Si on chauffe l'eau à 100 degrés, elle bout.
If I drink coffee after 6 p.m., I can't sleep.
Plants die if they don't get enough water.
```

*If* a ici presque le sens de *when* (chaque fois que). On l'emploie pour les lois scientifiques, les règles, les habitudes et les modes d'emploi : *If the light flashes, press the reset button.*

## Type 1 : une possibilité réelle dans le futur

```text
If it rains tomorrow, we'll stay at home.        S'il pleut demain, nous resterons à la maison.
If you don't hurry, you'll miss the bus.
I'll lend you the book if you want.
```

La proposition principale peut aussi contenir un impératif ou un modal :

```text
If you see Tom, tell him to call me.
If you're tired, you should go to bed.
If we leave now, we might catch the earlier train.
```

> Piège : *If it will rain, we will stay* est un calque du « s'il pleuvra » qui n'existe pas en français non plus ! Gardez le réflexe : **if + présent**, puis *will*.

## Unless, as long as, in case

```text
I won't go unless you come with me.         Je n'irai pas à moins que tu viennes avec moi.
                                            (= if you don't come with me)
You can borrow my bike as long as you bring it back tonight.
                                            … à condition que tu le rapportes ce soir.
Take an umbrella in case it rains.          Prends un parapluie au cas où il pleuvrait.
```

*Unless* contient déjà la négation : *unless you don't come* est donc faux. *In case* n'est pas une condition : on prend le parapluie de toute façon, par précaution.

## Type 2 : l'hypothèse irréelle ou improbable

On imagine une situation **contraire à la réalité présente** ou **peu probable** dans le futur :

```text
If I had more time, I would learn the piano.       Si j'avais plus de temps, j'apprendrais le piano.
                                                   (en réalité, je n'ai pas le temps)
If I won the lottery, I'd buy a house by the sea.  Si je gagnais au loto…
What would you do if you lost your job?
She wouldn't live in London if she didn't work there.
```

Le prétérit après *if* ne renvoie pas au passé : il marque l'**irréel**. C'est exactement comme l'imparfait français après « si ».

La contraction de *would* est *'d* : *I'd*, *you'd*, *we'd* ; la négation est *wouldn't*.

## If I were you : donner un conseil

Au type 2, le verbe *be* prend souvent la forme ***were*** à toutes les personnes, surtout dans un registre soigné :

```text
If I were you, I'd talk to your manager.     À votre place, je parlerais à votre responsable.
If she were here, she'd know what to do.
```

*If I was…* est fréquent à l'oral courant, mais l'expression figée du conseil reste ***If I were you***.

## Type 1 ou type 2 ? Une question de probabilité

Le choix dépend de la manière dont vous voyez la situation :

```text
If I get the job, I'll move to Leeds.      → j'ai passé l'entretien, c'est possible
If I got the job, I'd move to Leeds.       → je n'y crois pas trop / je n'ai pas postulé
```

```text
If you come to Paris, I'll show you around.     → la personne prévoit peut-être de venir
If you came to Paris, I'd show you around.      → hypothèse plus lointaine
```

## L'ordre des propositions

La proposition en *if* peut venir en premier ou en second. Quand elle est en premier, on met une **virgule** :

```text
If you need help, call me.
Call me if you need help.
```

## Au-delà du B1 : le type 3

Pour imaginer un passé différent (*Si j'avais su, je serais venu*), l'anglais utilise un troisième type : *If I had known, I would have come.* Il sera travaillé au niveau B2 ; il suffit pour l'instant de le **reconnaître**.

## Dialogue : rêves et projets

```text
Priya: What would you do if you didn't have to work?
Tom:   I'd travel, definitely. If I had enough money, I'd go round South America.
Priya: Really? I think I'd get bored if I travelled all the time.
Tom:   Maybe. And you? Are you still thinking about doing a master's?
Priya: Yes. If they accept my application, I'll start in September.
Tom:   That's great. If you need someone to read your personal statement, let me know.
Priya: Thanks! Unless I finish it this week, I'll miss the deadline, so I might ask you tomorrow.
```

Observez le passage du type 2 (rêve) au type 1 (projet réel), puis *unless*.

## À retenir

- Type 0 : *if* + présent, présent (vérité générale).
- Type 1 : *if* + présent, *will* (possibilité réelle).
- Type 2 : *if* + prétérit, *would* (hypothèse irréelle ou improbable).
- Jamais de *will* ni de *would* juste après *if*.
- *unless* = *if… not* ; *as long as* = à condition que ; *in case* = au cas où (précaution).
- *If I were you, I'd…* pour conseiller.

## Exercices

### Exercice 1 — Type 0, 1 ou 2 ?

Mettez les verbes à la bonne forme : (a) If you ___ (mix) red and white, you ___ (get) pink. (b) If it ___ (be) sunny tomorrow, we ___ (have) a picnic. (c) If I ___ (be) taller, I ___ (play) basketball. (d) What ___ you ___ (do) if you ___ (find) a wallet in the street? (e) You ___ (not / pass) the exam unless you ___ (work) harder.

```solution-text
(a) If you mix red and white, you get pink.          → type 0
(b) If it's sunny tomorrow, we'll have a picnic.     → type 1
(c) If I were (ou was) taller, I'd play basketball.  → type 2, irréel
(d) What would you do if you found a wallet in the street? → type 2, hypothèse
(e) You won't pass the exam unless you work harder.   → type 1 avec « unless »
```

### Exercice 2 — Corrigez

(a) *If I will see her, I will tell her.* (b) *If I would have a car, I would drive to work.* (c) *I won't come unless you don't invite me.* (d) *If I am you, I would accept.*

```solution-text
(a) If I see her, I'll tell her.
(b) If I had a car, I'd drive to work.
(c) I won't come unless you invite me.     → « unless » contient déjà la négation
(d) If I were you, I'd accept.
```

### Exercice 3 — Conseils et hypothèses

Répondez par une phrase complète : (a) Un ami hésite à accepter un emploi mieux payé mais loin de chez lui. Conseillez-le avec *If I were you*. (b) Que feriez-vous si vous pouviez vivre dans n'importe quel pays ? (c) Une collègue part à Londres demain : promettez-lui un service avec le type 1.

```solution-text
Exemples de réponses :
(a) If I were you, I'd accept the job and look for a flat nearer the office.
(b) If I could live in any country, I'd choose New Zealand because I love nature.
(c) If you send me your address, I'll post you the documents tomorrow.
Vérifiez : prétérit après « if » au type 2, présent après « if » au type 1.
```
"""

M2_L3 = r"""
## Deux grands usages des modaux

Les verbes modaux (*must, can, could, may, might, should*) ont deux familles de sens :

- un sens **d'obligation, de permission, de conseil** (ce qu'il faut ou ce qu'on peut faire) ;
- un sens **de déduction, de probabilité** (ce qu'on pense être vrai).

Rappel de grammaire : un modal ne prend jamais de *-s* à la troisième personne, il est suivi de la **base verbale sans *to*** (sauf *ought to*), et il forme lui-même la négation et la question : *She should go*, *She shouldn't go*, *Should she go?*

## La déduction au présent

Vous observez des indices et vous tirez une conclusion :

| Degré de certitude | Modal | Exemple | Traduction |
|---|---|---|---|
| presque sûr que **oui** | *must* | *He must be tired. He's been working since 6 a.m.* | Il doit être fatigué. |
| possible | *might / may / could* | *She might be in a meeting.* | Elle est peut-être en réunion. |
| presque sûr que **non** | *can't* | *That can't be Tom. He's in Spain this week.* | Ça ne peut pas être Tom. |

```text
The lights are on. They must be at home.
I'm not sure where Hannah is. She may be at the gym, or she could be at her sister's.
You can't be hungry! You've just had a huge lunch.
```

> Piège : le contraire de *must* (déduction) est ***can't***, pas *mustn't*. *He mustn't be at home* signifie « il ne doit pas être à la maison » au sens d'une **interdiction**. Pour dire « il n'est sûrement pas chez lui », dites *He can't be at home*.

Pour une action en cours, on ajoute *be + -ing* : *They must be having dinner.* (Ils doivent être en train de dîner.)

*Might*, *may* et *could* sont presque équivalents pour la possibilité ; *may* est un peu plus soutenu. Leur négation de possibilité est *might not* / *may not* : *He might not come* (il ne viendra peut-être pas). Attention : *couldn't* exprime plutôt une impossibilité (*It couldn't be him*, comme *can't*).

## Aperçu : la déduction sur le passé

Pour une déduction sur un fait **passé**, on utilise **modal + have + participe passé** :

```text
She isn't here. She must have missed the train.     Elle a dû rater le train.
I can't find my keys. I might have left them at work.   Je les ai peut-être laissées au bureau.
He can't have seen us. He didn't say hello.         Il ne nous a sûrement pas vus.
```

Cette structure sera approfondie au niveau B2 ; retenez pour l'instant ces trois modèles.

## Donner un conseil

| Force | Formule | Exemple |
|---|---|---|
| suggestion douce | *You could…* | *You could ask your neighbour for help.* |
| suggestion | *Why don't you…?* | *Why don't you take a few days off?* |
| suggestion | *Have you thought about + -ing?* | *Have you thought about changing jobs?* |
| conseil | *You should / shouldn't…* | *You should see a doctor.* |
| conseil soutenu | *You ought to…* | *You ought to apologise.* |
| conseil personnel | *If I were you, I'd…* | *If I were you, I'd say no.* |
| avertissement | *You'd better (not)…* | *You'd better leave now or you'll miss your train.* |

Quelques précisions :

- *Ought to* a le même sens que *should* mais il est moins courant, surtout dans les questions et les négations. Utilisez *should* par défaut.
- ***Had better*** (*'d better*) est plus fort qu'un conseil : il sous-entend un problème si l'on ne le fait pas. Malgré le *had*, il parle du **présent ou du futur**. Négation : *You'd better **not** be late.* (et non *You hadn't better*).
- *Why don't you…?* est une suggestion amicale, pas une vraie question.

## Demander un conseil

```text
What should I do?                       Que devrais-je faire ?
What would you do if you were me?       Que feriez-vous à ma place ?
Do you think I should accept?           Pensez-vous que je devrais accepter ?
Have you got any advice?                Avez-vous des conseils ?
```

> Piège : ***advice*** (le conseil, nom) est **indénombrable** : *some advice*, *a piece of advice*, jamais *an advice* ni *advices*. Le verbe s'écrit ***advise*** (avec un *s* prononcé « z ») : *I advise you to rest.*

## Suggest et recommend : la construction

Ces deux verbes ne se construisent **pas** comme en français :

```text
I suggest taking the train.                       Je suggère de prendre le train.
I suggest (that) you take the train.              Je vous suggère de prendre le train.
The doctor recommended that I rest for a week.
I'd recommend booking in advance.
```

> Piège : *I suggest you to take* et *He suggested me to go* sont faux. Après *suggest* et *recommend* : **-ing** ou ***(that)* + sujet + verbe**.

## L'obligation : rappel utile

Le niveau A2 a présenté l'obligation. Retenez la différence essentielle à la forme négative :

| Forme | Sens | Exemple |
|---|---|---|
| *must / have to* | il faut | *I have to leave early today.* |
| *mustn't* | il ne faut pas, c'est interdit | *You mustn't smoke here.* |
| *don't have to* | ce n'est pas nécessaire | *You don't have to come if you're busy.* |

*You don't have to wear a tie* = vous n'êtes pas obligé ; *You mustn't wear a tie* = c'est interdit.

## Dialogue : un problème, des conseils

```text
Sam:   You look worried. What's wrong?
Léa:   My landlord wants to increase my rent by a lot, and I can't really afford it.
Sam:   That can't be legal, can it? He must have a reason.
Léa:   He says the flat's worth more now. I don't know what to do.
Sam:   Well, if I were you, I'd check your contract first. There might be a rule about rent increases.
Léa:   Good idea. Should I talk to him directly?
Sam:   Yes, but you'd better put everything in writing too. And why don't you ask a housing advice service?
       They could tell you what your rights are.
Léa:   Thanks, that's really helpful advice.
```

Repérez : *can't be*, *must have* (déduction au présent ici : *have* = posséder), *might be*, *could tell* ; *If I were you*, *you'd better*, *Why don't you*.

Vocabulaire : *landlord* (propriétaire bailleur), *rent* (loyer), *afford* (avoir les moyens de), *housing* (logement).

## À retenir

- Déduction : *must* (sûrement), *might / may / could* (peut-être), *can't* (sûrement pas).
- Le contraire de *must* (déduction) est *can't*, pas *mustn't*.
- Conseil : *should*, *ought to*, *If I were you, I'd…*, *Why don't you…?*, *You could…* ; avertissement : *You'd better (not)…*
- *advice* est indénombrable ; le verbe est *advise*.
- *suggest / recommend* + **-ing** ou + *(that)* + sujet + verbe, jamais + *you to*.
- *mustn't* = interdit ; *don't have to* = pas obligatoire.

## Exercices

### Exercice 1 — Déduisez

Complétez avec *must*, *might* ou *can't* : (a) She's got a Spanish accent. She ___ be from Spain, or from Latin America. (b) He's been driving for nine hours. He ___ be exhausted. (c) That ___ be the right address. There's no house here. (d) Take a jumper. It ___ get cold later.

```solution-text
(a) might  → plusieurs possibilités
(b) must   → déduction quasi certaine
(c) can't  → impossibilité logique
(d) might  → possibilité (« could » et « may » conviennent aussi)
```

### Exercice 2 — Corrigez

(a) *Can you give me an advice?* (b) *I suggest you to visit the museum.* (c) *You hadn't better forget your passport.* (d) *He mustn't be at home: his car isn't there.*

```solution-text
(a) Can you give me some advice? / a piece of advice?
(b) I suggest visiting the museum. / I suggest (that) you visit the museum.
(c) You'd better not forget your passport.
(d) He can't be at home: his car isn't there.     → déduction négative
```

### Exercice 3 — Conseillez

Votre ami Ben dort mal depuis des semaines. Donnez-lui quatre conseils avec quatre structures différentes.

```solution-text
Exemple de réponse :
You should stop drinking coffee after lunch.
Why don't you go for a walk every evening?
If I were you, I'd turn off my phone an hour before bed.
You'd better see a doctor if it doesn't get better.
(Autres possibilités : You could try…, Have you thought about…?, I'd recommend…)
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices corrects], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Comment traduire « J'habite à Leeds depuis quatre ans » ?", None,
     ["I live in Leeds since four years.", "I've lived in Leeds for four years.",
      "I'm living in Leeds for four years.", "I lived in Leeds since four years."], [1],
     "Une situation commencée dans le passé et qui continue se dit au present perfect, et « depuis + durée » se traduit par « for »."),
    ("single", "Complétez : « I ___ him at a party last Saturday. »", None,
     ["have met", "met", "have been meeting", "had been meet"], [1],
     "« last Saturday » est un moment passé précis et terminé : le prétérit est obligatoire, le present perfect est impossible."),
    ("single", "Complétez : « We've known each other ___ we were at school. »", None,
     ["for", "during", "since", "ago"], [2],
     "« since » introduit un point de départ, ici une proposition au prétérit : since we were at school."),
    ("single", "Vous êtes essoufflé et un ami vous demande pourquoi. Que répondez-vous ?", None,
     ["I've run.", "I'm running since ten minutes.", "I ran for ten minutes ago.", "I've been running."], [3],
     "Le present perfect continu explique une situation présente (l'essoufflement) par une activité récente."),
    ("single", "Quelle phrase est correcte ?", None,
     ["I've written four emails this morning.", "I've been writing four emails this morning.",
      "I write four emails since this morning.", "I've been wrote four emails."], [0],
     "Avec une quantité (four emails), on emploie le present perfect simple, qui insiste sur le résultat."),
    ("multiple", "Quelles phrases sont correctes ?", None,
     ["How long have you known Anna?", "How long have you been knowing Anna?",
      "It's the first time I've been to Wales.", "It's the first time I go to Wales."], [0, 2],
     "« know » est un verbe d'état : pas de forme continue. Après « It's the first time », l'anglais emploie le present perfect."),
    ("single", "Complétez : « I was having a shower when the doorbell ___. »", None,
     ["was ringing", "had rung", "rang", "rings"], [2],
     "Une action longue au past continuous (was having) est interrompue par un événement court au prétérit (rang)."),
    ("single", "« When we arrived at the station, the train had left. » Que s'est-il passé ?", None,
     ["Le train est parti juste après notre arrivée.", "Le train était déjà parti quand nous sommes arrivés.",
      "Le train partait au moment où nous arrivions.", "Le train n'est jamais parti."], [1],
     "Le past perfect (had left) indique une action antérieure à un autre moment passé : le train était parti avant notre arrivée."),
    ("single", "Comment traduire « Quand j'étais enfant, je passais mes vacances en Bretagne » (habitude) ?", None,
     ["When I was a child, I was spending my holidays in Brittany.",
      "When I was a child, I used to spend my holidays in Brittany.",
      "When I was being a child, I spent my holidays in Brittany.",
      "When I had been a child, I spent my holidays in Brittany."], [1],
     "Une habitude passée se dit avec « used to » ou le prétérit, pas avec le past continuous, réservé à une action en cours à un moment donné."),
    ("true_false", "« Eventually, we found a hotel » signifie « Finalement, au bout du compte, nous avons trouvé un hôtel ».", None,
     ["Vrai", "Faux"], [0],
     "« eventually » signifie « finalement, au bout du compte » (après des difficultés). Ce n'est pas « éventuellement », qui se dit « possibly »."),
]

QUIZ_M2 = [
    ("single", "Votre collègue dit : « This box is really heavy. » Vous proposez votre aide sur le moment :", None,
     ["I'm going to help you.", "I help you.", "I'll help you.", "I'm helping you tomorrow."], [2],
     "Une offre ou une décision prise sur le moment s'exprime avec « will » : I'll help you."),
    ("single", "Complétez : « I'll phone you as soon as I ___ the results. »", None,
     ["will get", "get", "would get", "am going to get"], [1],
     "Après « as soon as », « when », « until »… dans une phrase au futur, on emploie le présent, jamais « will »."),
    ("single", "Vous avez rendez-vous chez le dentiste jeudi. Quelle phrase est la plus naturelle ?", None,
     ["I see the dentist on Thursday.", "I'm seeing the dentist on Thursday.",
      "I'll see the dentist on Thursday, I decide.", "I would see the dentist on Thursday."], [1],
     "Un rendez-vous organisé, avec une date fixée, se dit au présent continu."),
    ("single", "Que signifie « This time tomorrow, I'll be lying on a beach » ?", None,
     ["Demain à la même heure, je serai allongé(e) sur une plage.", "Hier à la même heure, j'étais sur une plage.",
      "Je vais acheter une plage demain.", "Je mentais sur la plage demain."], [0],
     "Le future continuous (will be + -ing) décrit une action en cours à un moment précis du futur."),
    ("single", "Complétez : « If it ___ tomorrow, we'll cancel the barbecue. »", None,
     ["will rain", "would rain", "rains", "rained"], [2],
     "Conditionnel de type 1 : if + présent, puis will dans la proposition principale."),
    ("single", "Complétez : « If I ___ more money, I would buy a bigger flat. »", None,
     ["have", "had", "would have", "will have"], [1],
     "Conditionnel de type 2 (hypothèse irréelle) : if + prétérit, puis would + base verbale."),
    ("multiple", "Quelles phrases ont le sens de « Je ne viendrai pas si tu ne m'appelles pas » ?", None,
     ["I won't come unless you call me.", "I won't come if you don't call me.",
      "I won't come unless you don't call me.", "I don't come if you won't call me."], [0, 1],
     "« unless » signifie « if… not » : il contient déjà la négation. Après « if », on emploie le présent et non « will »."),
    ("single", "Les lumières sont éteintes et personne ne répond. Que dites-vous ?", None,
     ["They mustn't be at home.", "They can't be at home.", "They shouldn't be at home.", "They don't have to be at home."], [1],
     "La déduction négative quasi certaine se dit avec « can't ». « mustn't » exprime une interdiction."),
    ("single", "Quelle phrase est correcte ?", None,
     ["I suggest you to book early.", "I suggest booking early.", "I suggest to book early.", "I suggest you booking early."], [1],
     "« suggest » se construit avec -ing (I suggest booking) ou avec (that) + sujet + verbe (I suggest you book), jamais avec « you to »."),
    ("true_false", "« You'd better leave now » exprime un conseil pressant pour le présent ou le futur, malgré la présence de « had ».", None,
     ["Vrai", "Faux"], [0],
     "« had better » ('d better) est un conseil fort, presque un avertissement, qui porte sur le présent ou le futur."),
]

MODULES = [
    {
        "position": 1,
        "title": "Relier le passé et le présent, raconter",
        "description": "Present perfect simple et continu avec for / since, past continuous et past perfect pour raconter.",
        "status": "published",
        "lessons": [
            ("present-perfect-for-since", "Le present perfect : expérience, résultat et « depuis »",
             "Prétérit ou present perfect, for / since / ago / during, been ou gone.", M1_L1, 80),
            ("present-perfect-continu", "Le present perfect continu",
             "Durée d'une activité, traces d'une activité récente, simple ou continu.", M1_L2, 80),
            ("raconter-au-passe", "Raconter : past continuous et past perfect",
             "Décor, événements et retours en arrière, connecteurs du récit.", M1_L3, 80),
        ],
        "quiz": ("Quiz — Relier le passé et le présent, raconter", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Futur, hypothèses et conseils",
        "description": "Les formes du futur, les conditionnels 0, 1 et 2, les modaux de déduction et de conseil.",
        "status": "published",
        "lessons": [
            ("parler-du-futur", "Parler de l'avenir avec précision",
             "will, be going to, présent continu, présent simple et future continuous.", M2_L1, 80),
            ("conditionnels", "Les conditionnels 0, 1 et 2",
             "Vérités générales, possibilités réelles, hypothèses ; unless et If I were you.", M2_L2, 80),
            ("modaux-deduction-conseil", "Déduire et conseiller avec les modaux",
             "must / might / can't, should, had better, suggest et recommend.", M2_L3, 80),
        ],
        "quiz": ("Quiz — Futur, hypothèses et conseils", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Enrichir ses phrases",
        "description": "La voix passive, les propositions relatives, le gérondif et l'infinitif après les verbes courants.",
        "status": "published",
        "lessons": [
            ("voix-passive", "La voix passive au présent et au passé",
             "Former le passif, choisir de l'employer, traduire « on ».", _m35.M3_L1, 80),
            ("propositions-relatives", "Les propositions relatives",
             "who, which, that, whose, where ; relatives déterminatives et explicatives.", _m35.M3_L2, 80),
            ("gerondif-infinitif", "Gérondif ou infinitif ?",
             "Verbes suivis de -ing ou de to, changements de sens, prépositions.", _m35.M3_L3, 80),
        ],
        "quiz": ("Quiz — Enrichir ses phrases", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Échanger et argumenter",
        "description": "Phrasal verbs fréquents, exprimer et justifier une opinion, débattre poliment et comprendre un échange.",
        "status": "published",
        "lessons": [
            ("phrasal-verbs", "Les phrasal verbs les plus utiles",
             "Sens, place du complément et équivalents plus formels.", _m35.M4_L1, 80),
            ("opinion-connecteurs", "Exprimer et justifier une opinion",
             "Donner son avis, argumenter, connecteurs de contraste, de cause et de conséquence.", _m35.M4_L2, 80),
            ("accord-desaccord-comprehension", "Accord, désaccord et compréhension d'un échange",
             "Réagir avec diplomatie et repérer l'essentiel d'une discussion.", _m35.M4_L3, 80),
        ],
        "quiz": ("Quiz — Échanger et argumenter", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Rapporter et rédiger",
        "description": "Discours indirect, e-mail semi-formel, compte rendu, puis mini-projet : essai argumenté et échange oral.",
        "status": "published",
        "lessons": [
            ("discours-indirect", "Rapporter des paroles : le discours indirect",
             "say / tell, concordance des temps, questions et demandes rapportées.", _m35.M5_L1, 80),
            ("email-compte-rendu", "Rédiger un e-mail semi-formel et un compte rendu",
             "Registre, structure, formules utiles et compte rendu de réunion.", _m35.M5_L2, 80),
            ("mini-projet-argumenter", "Mini-projet : un essai argumenté et un échange oral",
             "Rédiger un court essai sur un sujet de société puis simuler une discussion.", _m35.M5_L3, 80),
        ],
        "quiz": ("Quiz — Rapporter et rédiger", _m35.QUIZ_M5),
    },
]
