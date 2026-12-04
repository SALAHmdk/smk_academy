"""Contenu de la formation « Anglais B2 » (SMK Academy).

Explications en français (vouvoiement), exemples en anglais britannique avec traduction quand elle est utile.
Niveau visé : B2 du CECRL, pour des francophones ayant le niveau B1 (suite de « Anglais B1 »).
Blocs ```text pour les exemples, dialogues, articles et modèles de textes, ```solution-text pour les corrections.
Tous les textes (articles, dialogues, lettres, essais) sont originaux et écrits pour la formation ;
les personnes, entreprises et lieux cités sont fictifs.
`scripts/build_seed.py --content anglais_b2 --json` produit content/build/anglais-b2.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("anglais_b2_m3_m5", _Path(__file__).with_name("anglais_b2_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "anglais-b2",
    "title": "Anglais B2",
    "subtitle": "Communiquer avec aisance et précision.",
    "description": (
        "Passez du niveau B1 à un anglais précis et nuancé : raconter et vous projeter avec tous les temps, "
        "imaginer un passé différent, exprimer un regret ou un reproche, déduire ce qui s'est passé, "
        "mettre une idée en relief et choisir le registre qui convient. La formation vous entraîne à "
        "comprendre des articles et des discussions complexes, à participer à un débat (interrompre, "
        "relancer, reformuler, nuancer) et à rédiger un essai d'opinion, une lettre de réclamation, un "
        "rapport et un résumé. Chaque leçon signale les pièges des francophones et se termine par des "
        "exercices corrigés ; un mini-projet final réunit une discussion argumentée et un essai détaillé."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Anglais",
    "cover_label": "B2",
    "level": "intermediaire",
    "duration_minutes": 1200,
    "objectives": [
        "Comprendre des textes complexes",
        "Participer à une discussion",
        "Rédiger un texte détaillé",
    ],
    "prerequisites": ["Niveau B1"],
    "status": "published",
    "is_premium": False,
    "position": 59,
}

# ---------------------------------------------------------------------------
# Module 1 — Raconter et se projeter avec précision
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue au niveau B2

Le niveau **B2** du CECRL est celui de l'**utilisateur indépendant avancé**. Vous comprenez l'essentiel de textes complexes, y compris des discussions techniques dans votre domaine ; vous échangez avec assez d'aisance et de spontanéité pour qu'une conversation avec un anglophone ne demande d'effort à personne ; vous rédigez des textes clairs et détaillés, et vous défendez un point de vue en présentant les avantages et les inconvénients de différentes options.

Concrètement, ce qui distingue un B2 d'un B1 n'est pas tant la quantité de grammaire que la **précision** et la **nuance** : choisir le temps qui dit exactement ce que vous voulez dire, adoucir une affirmation, adapter votre registre à votre interlocuteur.

Quelques repères pour toute la formation :

- **Anglais britannique**, comme dans les niveaux précédents de SMK Academy : *colour*, *organise*, *travelled*, *at the weekend*. Les variantes américaines sont signalées quand elles comptent.
- **Méthode.** Lisez les exemples à voix haute, puis réutilisez chaque structure dans une phrase **qui vous concerne**. Une structure que vous avez employée pour parler de votre vie se retient bien mieux.
- **Pièges.** Les encadrés « Piège » signalent les erreurs typiques des francophones, souvent des traductions mot à mot.

Nous commençons par le récit : au B1, vous avez appris le *past continuous* et le *past perfect*. Il reste un temps à maîtriser, le **past perfect continu**, ainsi que les façons de parler d'un **futur vu depuis le passé**.

## Rappel express : les temps du récit

| Temps | Forme | Rôle dans un récit | Exemple |
|---|---|---|---|
| prétérit | *walked, went* | les événements principaux, dans l'ordre | *She opened the door.* |
| past continuous | *was / were + -ing* | le décor, l'action en cours | *It was raining.* |
| past perfect | *had + participe passé* | un retour en arrière, une action antérieure | *Someone had left a note.* |
| past perfect continu | *had been + -ing* | une activité qui **durait** jusqu'à un moment passé | *She had been waiting for an hour.* |

## Le past perfect continu : la forme

**had been + verbe en -ing**, identique à toutes les personnes. À l'oral, *had* se contracte en *'d* :

```text
I'd been working there for six years when the company closed.
She hadn't been sleeping well for weeks.
How long had they been living in Bristol before they moved?
```

Repère de prononciation : dans *I'd been*, le *'d* est à peine audible et *been* se prononce souvent « bin ». Écoutez le contexte : *I'd been* (had) est toujours suivi d'un participe passé ou de *been*, alors que *I'd* (would) est suivi d'une base verbale (*I'd go*).

## Premier emploi : une durée avant un moment passé

C'est l'équivalent, dans le passé, du present perfect continu que vous connaissez. Comparez :

```text
I've been waiting for twenty minutes.              (maintenant)
J'attends depuis vingt minutes.

I'd been waiting for twenty minutes when she finally arrived.   (à un moment passé)
J'attendais depuis vingt minutes quand elle est enfin arrivée.
```

> Piège : « j'attendais depuis » ne se traduit **ni** par *I was waiting since* **ni** par *I waited for*. L'imparfait français + « depuis » correspond au **past perfect continu** + *for* (durée) ou *since* (point de départ) : *They had been arguing since breakfast.*

## Deuxième emploi : expliquer une situation passée

Le past perfect continu explique ce que l'on **voyait** à un moment passé par une activité qui venait de se dérouler :

```text
The pavement was wet. It had been raining.
Le trottoir était mouillé. Il avait plu.

His eyes were red because he'd been crying.
When I got home, the kitchen was a mess: the children had been baking.
```

## Simple ou continu au past perfect ?

La différence est la même qu'au present perfect : le **simple** insiste sur le **résultat** ou la **quantité**, le **continu** sur l'**activité** et sa **durée**.

| Past perfect simple | Past perfect continu |
|---|---|
| *She had written three chapters by May.* (résultat chiffré) | *She had been writing all morning.* (activité, durée) |
| *I had painted the room, so it looked new.* (terminé) | *I had been painting, so I was covered in paint.* (traces de l'activité) |
| *We had known each other for years.* (verbe d'état) | — (*had been knowing* est impossible) |

Les **verbes d'état** (*know, believe, own, belong, understand, want…*) refusent la forme continue : *We had known each other since school*, jamais *had been knowing*.

## Le futur dans le passé

Pour raconter une intention, une prédiction ou un événement imminent **vu depuis le passé**, on met au passé l'outil du futur correspondant.

| Au présent | Vu depuis le passé | Sens |
|---|---|---|
| *I'm going to call her.* | *I was going to call her, but I forgot.* | intention (souvent non réalisée) |
| *The film is about to start.* | *The film was about to start when the power went off.* | imminence |
| *I think it will rain.* | *I thought it would rain.* | prédiction |
| *We're meeting at six.* | *We were meeting at six, so I left early.* | rendez-vous prévu |

```text
I was going to tell you, I promise. I just didn't find the right moment.
J'allais vous le dire, je vous assure.

She was about to leave when the phone rang.
Elle était sur le point de partir quand le téléphone a sonné.

Nobody knew then that the small shop would become a national chain.
Personne ne savait alors que la petite boutique deviendrait une chaîne nationale.
```

Ce dernier emploi de *would* (« le futur vu du passé ») est très fréquent dans les biographies et les récits : *He left school at sixteen. Ten years later, he would open his first restaurant.*

## Would et used to pour les habitudes passées

Au B1, vous avez utilisé *used to* pour les habitudes passées. Dans un récit, l'anglais emploie aussi **would** pour des **actions répétées**, avec une nuance de nostalgie :

```text
Every summer, my grandmother would take us to the coast. We would spend hours
looking for crabs, and she would always bring a flask of tea.
```

Mais *would* ne s'emploie **pas** pour un **état** passé :

```text
We used to live in a tiny flat.        (état : used to obligatoire)
✗ We would live in a tiny flat.
I used to have long hair.             ✗ I would have long hair.
```

En pratique, on lance souvent le souvenir avec *used to*, puis on enchaîne avec *would* : *We used to go camping every August. We would set off at dawn…*

## Un récit modèle

Repérez les temps dans ce court récit original.

```text
By the time the train pulled into York, Maya had been travelling for almost nine hours.
She was exhausted. She had been planning this trip for months, and she had imagined
every detail: the hotel, the walk along the city walls, the dinner with her cousin.
What she hadn't imagined was the email waiting on her phone. Her cousin had been
trying to reach her all afternoon: he was ill and would not be able to meet her.
Maya was about to call him back when she noticed an elderly man on the platform who
seemed lost. She was going to walk past, but something made her stop.
```

- *had been travelling*, *had been planning*, *had been trying* : durée d'une activité jusqu'à un moment passé.
- *had imagined*, *hadn't imagined* : résultat, action antérieure.
- *would not be able to* : futur vu depuis le passé.
- *was about to*, *was going to* : imminence et intention non réalisée.

## À retenir

- Past perfect continu : ***had been + -ing***, pour une activité qui durait jusqu'à un moment passé (« j'attendais depuis… »).
- Il explique aussi une situation passée visible : *The road was wet; it had been raining.*
- Simple = résultat, quantité, verbes d'état ; continu = activité, durée.
- Futur dans le passé : *was going to* (intention), *was about to* (imminence), *would* (prédiction, destin).
- *would* pour des actions répétées du passé ; *used to* seul pour les états.

## Exercices

### Exercice 1 — Simple ou continu ?

Mettez le verbe entre parenthèses au past perfect simple ou continu : (a) She was out of breath because she ___ (run). (b) By the end of the day, we ___ (interview) twelve candidates. (c) They ___ (know) each other for years before they started the company. (d) How long ___ you ___ (wait) when the bus came? (e) I ___ (read) the report twice, so I knew it well.

```solution-text
(a) had been running        → activité récente qui explique la situation
(b) had interviewed         → résultat chiffré
(c) had known               → verbe d'état : pas de forme continue
(d) had you been waiting    → durée jusqu'à un moment passé
(e) had read                → nombre de fois (twice) : simple
```

### Exercice 2 — Traduisez

(a) J'allais vous appeler, mais j'ai oublié. (b) Elle travaillait chez nous depuis dix ans quand elle a démissionné. (c) Nous étions sur le point de signer quand le client a changé d'avis. (d) Quand j'étais petit, mon père me lisait une histoire tous les soirs. (e) À l'époque, nous habitions à la campagne.

```solution-text
(a) I was going to call you, but I forgot.
(b) She had been working for us for ten years when she resigned.
(c) We were about to sign when the client changed his mind.
(d) When I was little, my father would read me a story every evening.
    (ou : used to read)
(e) At the time, we used to live in the countryside.
    (ou : we lived ; « would » est impossible avec un état)
```

### Exercice 3 — Écrivez un début de récit

Écrivez 5 ou 6 phrases qui commencent un récit : *When I finally reached the office that morning, …*. Utilisez au moins un past perfect continu, un past perfect simple, *was about to* et *would* (futur dans le passé).

```solution-text
Exemple de réponse :
When I finally reached the office that morning, my colleagues had been waiting for me for
half an hour. I had forgotten that the meeting started at nine. I had been working late
every night that week, and I was exhausted. I was about to apologise when my manager smiled
and handed me a coffee. I didn't know it yet, but that meeting would change my career.
(Vérifiez : had been + -ing pour la durée, had + participe pour l'action antérieure.)
```
"""

M1_L2 = r"""
## Se placer dans le futur

Au B1, vous avez appris à choisir entre *will*, *be going to* et le présent continu. Au B2, vous allez **vous placer à un moment du futur** et regarder autour de vous : ce qui sera **en cours** à ce moment-là (future continuous) et ce qui sera **déjà accompli** (future perfect).

```text
At 10 a.m. tomorrow, I'll be giving my presentation.      (en cours à 10 h)
By 11 a.m., I'll have finished it.                        (accompli avant 11 h)
```

## Le future continuous : approfondissement

**will be + -ing**. Vous connaissez déjà son premier emploi : une action **en cours** à un moment précis du futur.

```text
Don't phone at nine — we'll be putting the children to bed.
This time next week, we'll be lying on a beach in Cornwall.
```

Deux autres emplois sont typiques du niveau B2.

**1. Un événement qui aura lieu « de toute façon », dans le cours normal des choses.** On ne parle ni d'intention ni de décision : c'est simplement ce qui va se passer.

```text
I'll be seeing Tom at the conference anyway, so I can give him the documents.
Je verrai Tom au congrès de toute façon, je peux donc lui donner les documents.

The 8.15 train will be stopping at all stations to Brighton.   (annonce en gare)
```

**2. Une question polie sur les projets de quelqu'un**, qui n'a pas l'air d'une demande. *Will you be using the printer this afternoon?* (Comptez-vous utiliser l'imprimante cet après-midi ?) est plus délicat que *Will you use…?*, qui pourrait sonner comme une demande ou un ordre.

## Le future perfect simple

**will have + participe passé**. Il présente une action comme **terminée avant** un moment du futur. Il s'accompagne presque toujours d'un repère introduit par **by** :

```text
By the end of the year, we'll have opened three new branches.
D'ici la fin de l'année, nous aurons ouvert trois nouvelles agences.

Call me at six. I'll have finished the report by then.
I won't have read the whole book by Monday.
Will you have finished by the time I get back?
```

> Piège : ***by*** = « d'ici, au plus tard » (une échéance) ; ***until*** = « jusqu'à » (une durée qui continue). *I'll have finished **by** Friday* (au plus tard vendredi) ; *I'll be working on it **until** Friday* (je continue jusqu'à vendredi).

## Après « by the time » : le présent

Comme après *when*, *as soon as* ou *before* (vu au B1), on emploie le **présent** après ***by the time***, et non *will* :

```text
By the time you get this message, I'll have left.
✗ By the time you will get this message…
Quand vous recevrez ce message, je serai déjà parti.
```

Le français utilise un futur (« quand vous recevrez ») : c'est un calque très fréquent.

## Le future perfect continu

**will have been + -ing**. Il mesure la **durée** d'une activité jusqu'à un moment du futur. On le rencontre surtout avec *for* et une durée :

```text
In June, I'll have been working here for ten years.
En juin, cela fera dix ans que je travaille ici.

By the time we land, we'll have been travelling for almost a day.
```

Il est moins fréquent que les autres temps, mais il permet de traduire élégamment « cela fera… que… ». Les verbes d'état gardent la forme simple : *Next month, we'll have known each other for twenty years.*

## Tableau comparatif

| Temps | Forme | Question posée | Exemple |
|---|---|---|---|
| future continuous | *will be + -ing* | Que serai-je en train de faire ? | *At noon, I'll be driving.* |
| future perfect | *will have + p.p.* | Qu'aurai-je terminé ? | *By noon, I'll have arrived.* |
| future perfect continu | *will have been + -ing* | Depuis combien de temps le ferai-je ? | *By noon, I'll have been driving for five hours.* |

## Autres façons de parler du futur

Le registre B2 emploie aussi des expressions plus précises que *will* :

| Expression | Sens | Exemple |
|---|---|---|
| *be about to* | être sur le point de | *Hurry up, the shop is about to close.* |
| *be on the point of + -ing* | être sur le point de (plus soutenu) | *They were on the point of giving up.* |
| *be due to* | être prévu (horaire, échéance) | *The report is due to be published next week.* |
| *be set to* | être bien parti pour, devoir (presse) | *Prices are set to rise again.* |
| *be bound to* | être certain de (prédiction sûre) | *It's his first speech — he's bound to be nervous.* |
| *be likely / unlikely to* | probablement / probablement pas | *The meeting is likely to run late.* |
| *be to* | être prévu officiellement (presse, consignes) | *The minister is to visit the region in May.* |

> Piège : *be due to* + base verbale signifie « être prévu » (*The train is due to arrive at 9*). Mais *due to* + nom signifie « à cause de » (*The delay was due to the snow*). Regardez ce qui suit.

## Probablement : la place de l'adverbe

*probably* et *definitely* se placent **après** *will*, mais **avant** *won't* :

```text
She'll probably call tomorrow.
She probably won't call tomorrow.     ✗ She won't probably call.
We'll definitely be there.            We definitely won't be late.
```

## « Dans » + durée : in, pas after

Pour dire « dans dix minutes » (à partir de maintenant), on dit ***in ten minutes***. *After ten minutes* signifie « au bout de dix minutes », dans un récit passé.

```text
I'll be back in ten minutes.                    Je reviens dans dix minutes.
After ten minutes, she gave up and left.        Au bout de dix minutes, elle a abandonné.
```

## Dialogue : organiser un lancement

```text
Priya:  So, where will we be on the 15th? Are we on track?
Daniel: I think so. By the 15th, we'll have tested the app with fifty users,
        and the designers will have finished the new icons.
Priya:  And the press release?
Daniel: It's due to go out on the 16th. I'll be working on it next week.
Priya:  Great. Will you be coming to the client dinner on Thursday?
Daniel: I'm afraid not — I'll be flying back from Dublin. But Ana will be there.
Priya:  Fine. By the time we launch, we'll have been working on this for a year.
Daniel: I know. And the competitors are bound to react quickly.
```

## À retenir

- Future continuous (*will be + -ing*) : action en cours à un moment futur, événement « de toute façon », question polie.
- Future perfect (*will have + p.p.*) : action terminée avant une échéance, souvent avec ***by*** (= au plus tard).
- Future perfect continu (*will have been + -ing*) : « cela fera X ans que… ».
- Après *by the time, when, as soon as, before* : présent, jamais *will*.
- *be about to, be due to, be set to, be bound to, be likely to* précisent le futur.
- *She'll probably…* mais *She probably won't…* ; « dans dix minutes » = *in ten minutes*.

## Exercices

### Exercice 1 — Choisissez le bon temps

Complétez avec le future continuous, le future perfect ou le future perfect continu : (a) By Friday, I ___ (finish) all the interviews. (b) Don't call at eight; we ___ (have) dinner. (c) Next March, they ___ (live) in Glasgow for five years. (d) ___ you ___ (use) the meeting room this afternoon? (e) By the time you arrive, the film ___ (start).

```solution-text
(a) will have finished          → terminé avant une échéance (by)
(b) will be having              → en cours à un moment précis
(c) will have been living       → durée jusqu'à un moment futur
    (will have lived est aussi possible)
(d) Will you be using           → question polie sur les projets
(e) will have started           → terminé avant l'arrivée
```

### Exercice 2 — Corrigez

(a) *By the time you will read this, I'll have left.* (b) *I'll have finished the report until Monday.* (c) *He won't probably come.* (d) *I'll be back after five minutes.* (e) *By next year, we'll have been knowing each other for ten years.*

```solution-text
(a) By the time you read this, I'll have left.       → présent après by the time
(b) I'll have finished the report by Monday.          → by = échéance
(c) He probably won't come.                           → probably avant won't
(d) I'll be back in five minutes.                     → in = dans
(e) …we'll have known each other for ten years.        → know : verbe d'état
```

### Exercice 3 — Votre avenir proche

Écrivez cinq phrases sur votre avenir : ce que vous serez en train de faire demain à 9 h, ce que vous aurez terminé d'ici la fin du mois, depuis combien de temps vous ferez quelque chose l'année prochaine, et deux phrases avec *be bound to* et *be likely to*.

```solution-text
Exemple de réponse :
At 9 a.m. tomorrow, I'll be driving to work.
By the end of the month, I'll have completed this module.
Next year, I'll have been learning English for six years.
My sister is bound to call me this weekend — she always does.
The train is likely to be busy, so I'll book a seat.
```
"""

M1_L3 = r"""
## Lire un texte complexe : ce que le B2 attend

Au B1, vous compreniez l'essentiel d'un texte simple sur un sujet familier. Au B2, vous lisez des **articles** et des **reportages** où l'auteur adopte un point de vue, où les idées sont reliées de façon implicite et où le vocabulaire est plus riche. Trois compétences font la différence :

- **distinguer les faits des opinions**, et l'opinion de l'auteur de celles qu'il rapporte ;
- **suivre les reprises** (*this, such, the former, the latter, it*) pour savoir de quoi on parle ;
- **déduire** ce qui n'est pas dit explicitement : une attitude, une ironie, une conséquence.

## Une méthode en quatre lectures

1. **Survol (*skimming*)** : titre, chapeau, première phrase de chaque paragraphe. Question : de quoi parle le texte et quelle est la position de l'auteur ?
2. **Lecture des questions** : vous savez désormais ce que vous cherchez.
3. **Repérage (*scanning*)** : retrouvez les passages utiles pour chaque question, puis lisez-les **en entier**, avec la phrase d'avant et celle d'après.
4. **Vérification** : une réponse est juste si **tout** le passage la confirme, pas seulement un mot commun.

> Piège : dans un QCM, la mauvaise réponse reprend souvent **un mot exact du texte** dans un sens différent. La bonne réponse, elle, **reformule** le texte avec d'autres mots.

## Les mots qui guident la lecture

| Type | Exemples | Ce qu'ils signalent |
|---|---|---|
| reprises | *this, these, such, the former / the latter, it, they* | renvoient à une idée déjà citée |
| attitude de l'auteur | *admittedly, surprisingly, sadly, arguably, of course* | son jugement sur ce qu'il dit |
| opinions rapportées | *critics argue, supporters claim, according to* | ce n'est pas forcément l'avis de l'auteur |
| contraste | *yet, still, nevertheless, while, whereas* | l'idée importante suit souvent |
| concession | *granted, it is true that…, that said* | l'auteur reconnaît un point avant de le dépasser |

*The former* désigne le premier des deux éléments cités, *the latter* le second : *Lena and Tom both applied; the latter got the job* (Tom).

## L'article

Voici un article original écrit pour cette formation, de niveau B2. Lisez-le une première fois sans dictionnaire.

```text
THE SECOND LIFE OF THINGS

On the first Saturday of every month, the community hall in a small town in the
Midlands fills with broken objects. Toasters, lamps, bicycles, a child's
favourite radio: all of them have been brought by owners who would rather not
throw them away. Behind the folding tables sit a dozen volunteers, most of whom
never thought of themselves as "repairers" until a neighbour persuaded them
to come along.

The idea is simple. Visitors do not drop off their objects and leave; they sit
down beside a volunteer and watch, and are often asked to hold a screwdriver
themselves. "People expect a service," says Ruth, a retired electrician who has
been volunteering since the repair café opened. "What they get is a lesson.
Half the time, the fault is a loose wire or a blown fuse. Once you have seen
that, you are no longer afraid of opening things up."

Admittedly, not everything can be saved. Some modern devices are glued shut,
and spare parts can be hard to find. Ruth is frank about this: "We fail more
often than people think. But even a failure teaches you something about how
the thing was made — and about why it broke so soon."

It would be easy to dismiss such initiatives as nostalgic, a hobby for people
with time on their hands. Yet the visitors are not only pensioners. On the
morning I visited, a student was learning to mend the zip on her coat, and a
young father had brought a pushchair whose wheel had been squeaking for
weeks. What draws them, it seems, is less the money they save than the
satisfaction of understanding the objects they live with.

The wider question is whether such cafés can change the way things are
designed. On their own, they clearly cannot. But they do make a quiet argument
in favour of products that can be opened, repaired and kept — an argument
that, judging by the queue at the door, a growing number of people find
convincing.
```

## Résumer un texte : la méthode

Le **résumé** (*summary*) est un exercice exigeant : il faut garder l'essentiel, en **vos propres mots**, sans ajouter votre opinion.

> Faux ami : un « résumé » se dit ***summary***. En anglais américain, *résumé* désigne un CV.

1. **Repérez l'idée principale de chaque paragraphe** en une phrase courte.
2. **Éliminez** les exemples, les citations, les détails et les répétitions.
3. **Reformulez** : changez la construction et le vocabulaire (*throw away → discard*, *people are no longer afraid → they gain confidence*).
4. **Reliez** les idées avec des connecteurs (*however, as a result, while*).
5. **Restez neutre** : présentez les idées de l'auteur avec des verbes comme *the writer describes / explains / argues / suggests / concludes*.
6. **Respectez la longueur** : en général un tiers ou un quart du texte d'origine.

Les idées principales de l'article :

```text
§1  Once a month, volunteers repair broken objects in a community hall.
§2  The aim is to teach visitors, who take part in the repairs.
§3  Not everything can be fixed, but failures are instructive.
§4  Visitors of all ages come, mainly for the satisfaction of understanding.
§5  Such cafés can't change design alone, but they support repairable products.
```

Un résumé possible (environ 95 mots, soit un peu plus du quart de l'article) :

```text
The article describes a monthly repair café in a small English town, where
volunteers fix broken household objects. Rather than offering a simple service,
the volunteers involve visitors in the repairs, so that they gain confidence
and understand how things work. The writer acknowledges that many devices
cannot be repaired, partly because of the way they are made, but argues that
the cafés attract people of all ages, who come for the satisfaction rather than
the savings. Although such initiatives cannot change product design on their
own, they promote the idea of objects that last.
```

## À retenir

- Survolez, lisez les questions, repérez, puis **vérifiez** sur tout le passage.
- La bonne réponse reformule ; la mauvaise reprend souvent un mot du texte.
- Distinguez l'avis de l'auteur (*admittedly, it would be easy to…, yet*) des avis rapportés.
- *the former* = le premier, *the latter* = le second.
- Résumé : une idée par paragraphe, vos propres mots, des connecteurs, aucune opinion personnelle.
- « résumé » = ***summary***.

## Exercices

### Exercice 1 — Compréhension de l'article

Répondez en anglais ou en français. (a) Why do visitors not simply leave their objects with the volunteers? (b) What does Ruth mean by "What they get is a lesson"? (c) What two difficulties are mentioned in paragraph 3? (d) Which opinion does the writer reject in paragraph 4, and how? (e) What do "such initiatives" (§4) and "they" (§5, second sentence) refer to? (f) What does "judging by the queue at the door" suggest?

```solution-text
(a) Because the aim is for them to watch and take part in the repair, and learn
    how the object works.
(b) Visitors expect someone to repair their object for them, but they end up
    learning how to do it themselves.
(c) Some devices are glued shut (they cannot be opened), and spare parts are
    hard to find.
(d) The idea that repair cafés are a nostalgic hobby for retired people. The writer
    rejects it with "Yet" and gives examples of younger visitors (a student,
    a young father).
(e) "such initiatives" = repair cafés like this one ; "they" = the repair cafés.
(f) That the idea is popular: many people are waiting to come in, which shows
    that more and more people find the argument convincing.
```

### Exercice 2 — Vocabulaire en contexte

Trouvez dans l'article le mot ou l'expression qui signifie : (a) préférer ne pas (§1) ; (b) laisser (un objet) quelque part (§2) ; (c) réparer, recoudre (un verbe autre que *repair*, §4) ; (d) rejeter comme sans importance (§4) ; (e) franc, direct (§3).

```solution-text
(a) would rather not
(b) drop off
(c) mend (« to mend the zip on her coat »)
(d) dismiss
(e) frank
```

### Exercice 3 — Résumez

Résumez ce court texte en 50 à 60 mots, en anglais, avec vos propres mots.

```text
Many people assume that working from a café is a modern invention, made possible
by laptops and wireless connections. In fact, coffee houses have long been places
where people read, argued and did business. What has changed is not the habit but
its scale: today, entire professions can be practised from a table by the window.
Café owners are divided. Some welcome the steady stream of customers; others
complain that a single cup of coffee can occupy a table for an entire afternoon,
and have started limiting the time customers may stay.
```

```solution-text
Exemple de résumé (environ 55 mots) :
The text explains that working in cafés is not new, since coffee houses have
always been used for reading, debate and business. However, modern technology
means that far more people now work there. Café owners disagree about this:
while some appreciate the regular customers, others object to people staying
for hours and have introduced time limits.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Hypothèses, regrets et déductions
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Imaginer un passé différent

Au B1, vous avez travaillé les conditionnels 0, 1 et 2, et vous avez appris à **reconnaître** le type 3. Au B2, vous allez l'employer avec aisance et le combiner avec le type 2 dans les **conditionnels mixtes**.

| Type | Condition | Résultat | Exemple |
|---|---|---|---|
| 0 | présent | présent | *If you heat ice, it melts.* |
| 1 | présent | *will* + base | *If it rains, we'll stay in.* |
| 2 | prétérit | *would* + base | *If I had more time, I'd learn the piano.* |
| 3 | past perfect | *would have* + p.p. | *If I had known, I would have come.* |

## Le type 3 : la forme

**If + past perfect, would have + participe passé.** Les deux parties portent sur le **passé** ; la situation imaginée est **contraire à ce qui s'est réellement passé**.

```text
If we had left earlier, we wouldn't have missed the train.
Si nous étions partis plus tôt, nous n'aurions pas raté le train.
(En réalité : nous sommes partis tard et nous avons raté le train.)

If she hadn't helped me, I would never have finished on time.
What would you have done if they had refused?
```

À l'oral, les formes se contractent fortement : *If I'd known, I'd have come* se prononce à peu près « if aïd nown, aïd-ev keum ». *would have* devient *would've* (« woud-ev »).

## Le piège du 'd

Dans une phrase de type 3, *'d* apparaît deux fois avec deux sens différents :

```text
If I'd known, I'd have told you.
   ↑ had           ↑ would
```

Le repère : ***'d* + participe passé = had** ; ***'d* + base verbale (dont *have*) = would**.

> Piège : ***If I would have known*** est une faute très fréquente (calquée sur le conditionnel passé français et sur certains usages oraux). Après *if*, on emploie le **past perfect** : *If I **had** known*. *would have* va dans l'autre proposition.

## À quoi sert le type 3 ?

```text
Regret :         If I had studied harder, I would have passed.
Reproche :       If you had checked the address, we wouldn't have got lost.
Soulagement :    If the doctor hadn't acted so quickly, he could have died.
Explication :    The project wouldn't have succeeded if Ana hadn't joined the team.
```

## Could have, might have dans le résultat

*would have* exprime une conséquence certaine ; on peut le remplacer par :

- ***could have*** : une possibilité, une capacité (« aurait pu ») ;
- ***might have*** : une possibilité incertaine (« aurait peut-être… »).

```text
If you had asked me, I could have helped you.          J'aurais pu vous aider.
If we had taken the coast road, we might have arrived sooner.
Nous serions peut-être arrivés plus tôt.
```

## Les conditionnels mixtes

La vie ne respecte pas toujours les frontières des temps : une condition **passée** peut avoir une conséquence **présente**, et inversement. On **mélange** alors les types 2 et 3.

**Condition passée → résultat présent** : *If + past perfect, would + base*.

```text
If I had accepted that job in Edinburgh, I would be living in Scotland now.
Si j'avais accepté ce poste, je vivrais en Écosse aujourd'hui.

If she hadn't missed the flight, she would be here with us.
```

**Situation présente (permanente) → résultat passé** : *If + prétérit, would have + p.p.*

```text
If I were more organised, I wouldn't have forgotten your birthday.
Si j'étais plus organisé (en général), je n'aurais pas oublié ton anniversaire.

If he spoke French, he would have understood the joke.
```

> Repère : pour chaque proposition, demandez-vous **à quel moment** elle se rapporte. Une proposition sur le passé prend la forme du type 3, une proposition sur le présent celle du type 2, indépendamment de l'autre.

## D'autres façons d'exprimer une condition

| Expression | Sens | Exemple |
|---|---|---|
| *provided / providing (that)* | à condition que | *You can borrow it, provided you bring it back.* |
| *on condition that* | à condition que (formel) | *He agreed on condition that his name wasn't mentioned.* |
| *supposing / suppose* | à supposer que, et si | *Supposing you lost your job, what would you do?* |
| *imagine* | imaginez que | *Imagine you had won the lottery…* |
| *otherwise* | sinon | *I'm glad you called; otherwise I'd have waited all day.* |
| *but for* + nom | sans, n'eût été (soutenu) | *But for your help, we would have failed.* |
| *even if* | même si | *Even if they offered me more money, I wouldn't stay.* |

> Piège : « même si » se dit ***even if*** (hypothèse) ou ***even though*** (fait réel, « bien que »). *Even though it was raining, we went out* : il pleuvait vraiment.

## L'inversion conditionnelle (registre soutenu)

Dans un registre soutenu, on peut **supprimer *if*** et **inverser** le sujet et l'auxiliaire. C'est fréquent dans les lettres officielles et les textes écrits.

```text
If I had known…               → Had I known about the problem, I would have acted.
If you should need help…      → Should you need any further information, please contact us.
If it were not for…           → Were it not for her support, I would have given up.
```

*Should you…* (« si jamais vous… ») est une formule classique de fin de lettre formelle. À la forme négative, pas de contraction : *Had I not seen it…*, jamais *Hadn't I seen it…*.

## Dialogue : une occasion manquée

```text
Leo:   I heard you were offered a place at Bath. Why didn't you take it?
Amira: Honestly? If I'd known then what I know now, I would have accepted.
Leo:   So why didn't you?
Amira: The rent. If my flat in Leeds hadn't been so cheap, I'd have moved.
Leo:   Do you regret it?
Amira: Sometimes. If I'd gone, I'd probably be working in a lab now.
       But then I wouldn't have met Sam, so…
Leo:   Supposing they offered you the place again, would you go?
Amira: Provided Sam came with me — maybe!
```

## À retenir

- Type 3 : ***If + past perfect, would have + p.p.*** — un passé imaginaire, contraire aux faits.
- ***If I would have…*** est faux : *had* après *if*.
- *'d* + participe = *had* ; *'d* + base = *would*.
- *could have* / *might have* remplacent *would have* pour une possibilité.
- Mixtes : passé → présent (*If I had…, I would be…*) ; présent → passé (*If I were…, I would have…*).
- Soutenu : *Had I known…*, *Should you need…*, *Were it not for…*.

## Exercices

### Exercice 1 — Type 3

Écrivez une phrase de type 3 pour chaque situation réelle : (a) I didn't set an alarm, so I overslept. (b) They didn't book a table, so they couldn't eat there. (c) You didn't tell me, so I didn't help you. (d) The weather was terrible, so the match was cancelled.

```solution-text
(a) If I had set an alarm, I wouldn't have overslept.
(b) If they had booked a table, they could have eaten there.
    (ou : they would have been able to eat there)
(c) If you had told me, I would have helped you.
(d) If the weather hadn't been so terrible, the match wouldn't have been cancelled.
```

### Exercice 2 — Conditionnels mixtes

Complétez : (a) If I ___ (not / eat) so much at lunch, I wouldn't feel tired now. (b) If she were more patient, she ___ (not / shout) at the children yesterday. (c) If we had bought that house, we ___ (live) by the sea now. (d) If he ___ (be) a better driver, he wouldn't have had the accident.

```solution-text
(a) hadn't eaten              → condition passée, résultat présent
(b) wouldn't have shouted     → trait permanent, résultat passé
(c) would be living           → (ou would live) résultat présent
(d) were (ou was)             → trait permanent (il conduit mal en général)
```

### Exercice 3 — Corrigez et reformulez

(a) *If I would have seen him, I would have said hello.* (b) *If you would need anything, please call.* → reformulez de façon soutenue avec *should*. (c) *If it hadn't been for your advice, I would have made a mistake.* → reformulez avec *But for*. (d) *If I had known, I would have come.* → reformulez avec l'inversion.

```solution-text
(a) If I had seen him, I would have said hello.
(b) Should you need anything, please call.
(c) But for your advice, I would have made a mistake.
(d) Had I known, I would have come.
```
"""

M2_L2 = r"""
## Exprimer un souhait irréel

Pour dire « j'aimerais que les choses soient différentes », l'anglais utilise ***wish*** et ***if only***, suivis d'un temps **décalé vers le passé**. C'est le même principe que dans les conditionnels 2 et 3 : un temps passé signale une situation **irréelle**.

| Ce que l'on regrette | Structure | Exemple |
|---|---|---|
| une situation présente | *wish* + prétérit | *I wish I had a car.* (je n'en ai pas) |
| un fait passé | *wish* + past perfect | *I wish I had listened.* (je n'ai pas écouté) |
| une incapacité | *wish* + *could* | *I wish I could swim.* |
| le comportement de quelqu'un | *wish* + *would* | *I wish you would stop interrupting.* |

## Wish + prétérit : regretter le présent

```text
I wish I lived closer to my family.
J'aimerais habiter plus près de ma famille. (en réalité, j'habite loin)

I wish it wasn't so cold.
She wishes she didn't have to work on Saturdays.
```

Avec *be*, le registre soigné emploie ***were*** à toutes les personnes : *I wish I were taller*, *I wish it were Friday*. *I wish I was…* est courant à l'oral et accepté.

> Piège : le français utilise le **conditionnel** ou le **subjonctif** (« j'aimerais que tu sois là »), l'anglais le **prétérit** : *I wish you were here*, jamais *I wish you would be here* pour un simple état.

## Wish + past perfect : regretter le passé

```text
I wish I had taken that job.
Je regrette de ne pas avoir accepté ce poste.

He wishes he hadn't said that.
Il regrette d'avoir dit ça.

Do you wish you had studied medicine?
```

Remarquez l'inversion du sens : *I wish I **had** taken* = je ne l'ai **pas** pris ; *I wish I **hadn't** said* = je l'ai dit.

## Wish + could

*could* exprime une capacité ou une possibilité que l'on n'a pas :

```text
I wish I could speak Japanese.
I wish we could stay longer, but we have to go.
I wish I could have been there.          (passé : j'aurais aimé pouvoir y être)
```

## Wish + would : l'agacement ou le souhait de changement

*wish* + *would* + base exprime le souhait que **quelqu'un d'autre** (ou quelque chose) **change de comportement**. C'est souvent une plainte :

```text
I wish you would put your phone away during dinner.
J'aimerais bien que tu ranges ton téléphone pendant le dîner.

I wish the neighbours would turn their music down.
I wish it would stop raining.
```

Deux restrictions :

- pas de *I wish I would* (on ne se plaint pas de soi-même ainsi) : dites *I wish I could…* ou *I wish I didn't…* ;
- pas avec un **état** : *I wish you were here*, pas *I wish you would be here*.

## If only : un souhait plus fort

***If only*** a les mêmes constructions que *wish*, avec plus d'émotion (« si seulement… »). On l'emploie souvent seul, comme une exclamation :

```text
If only I had more time!
If only we hadn't sold the house.
If only he would listen for once.
```

## Wish ou hope ?

***hope*** porte sur une chose **possible**, et se construit avec un temps normal (présent ou *will*) ; ***wish*** porte sur une chose **irréelle**.

```text
I hope you pass your exam.          (c'est possible)
I wish I had passed my exam.        (je l'ai raté)
I hope it doesn't rain tomorrow.    ✗ I wish it doesn't rain tomorrow.
```

Exception : les formules de vœux, où *wish* est suivi d'un **nom** : *We wish you a happy new year*, *I wish you every success.*

## Would rather : la préférence

| Structure | Sens | Exemple |
|---|---|---|
| *would rather* + base | je préférerais (moi-même) | *I'd rather stay at home tonight.* |
| *would rather* + sujet + prétérit | je préférerais que (quelqu'un d'autre) | *I'd rather you didn't smoke here.* |
| *would rather have* + p.p. | j'aurais préféré | *I'd rather have stayed at home.* |

```text
Would you rather take the train or drive?
I'd rather you told me the truth.        Je préférerais que vous me disiez la vérité.
I'd rather not talk about it.            (négation : not + base)
```

> Piège : *would rather* se construit **sans *to*** et avec ***than*** pour la comparaison : *I'd rather walk than wait for the bus*. Avec *prefer*, on dit *I'd prefer to walk* ; ne mélangez pas les deux.

## It's time + prétérit

« Il est temps que… » se dit ***It's time*** + sujet + **prétérit** ; ***It's high time*** ou ***It's about time*** ajoutent une critique (« il serait grand temps »).

```text
It's late. It's time we went home.
It's high time the council repaired this road.
It's time to go.                         (sans sujet : to + base)
```

## As if, as though : « comme si »

Après *as if* / *as though*, on emploie un prétérit pour une comparaison **irréelle** :

```text
He talks as if he knew everything.       (il ne sait pas tout)
She looked at me as though I were mad.
It looks as if it's going to rain.       (probable : temps normal)
```

## Récapitulatif

```text
présent irréel     wish / if only / would rather (+ sujet) / it's time / as if   + PRÉTÉRIT
passé irréel       wish / if only / would rather (+ sujet) / as if              + PAST PERFECT
plainte            wish / if only                                                + WOULD + base
```

## À retenir

- *wish* + prétérit (présent irréel), + past perfect (regret passé), + *could* (incapacité).
- *wish* + *would* : agacement face au comportement d'autrui ; jamais *I wish I would*, jamais avec un état.
- *If only* = *wish* avec plus d'émotion.
- *hope* pour le possible, *wish* pour l'irréel.
- *I'd rather* + base ; *I'd rather you* + prétérit ; *It's (high) time we* + prétérit.
- *as if* + prétérit pour une comparaison irréelle.

## Exercices

### Exercice 1 — Exprimez un regret avec *wish*

(a) I don't have enough money to travel. (b) I didn't go to the concert. (c) My colleague keeps taking my stapler. (d) I can't drive. (e) I shouted at my brother yesterday.

```solution-text
(a) I wish I had enough money to travel.
(b) I wish I had gone to the concert.
(c) I wish my colleague would stop taking my stapler.
(d) I wish I could drive.
(e) I wish I hadn't shouted at my brother yesterday.
```

### Exercice 2 — Corrigez

(a) *I wish it doesn't rain on Saturday.* (b) *I wish I would be taller.* (c) *I'd rather you don't tell anyone.* (d) *It's time we go.* (e) *If only I knew it yesterday!* (f) *I'd rather to stay here.*

```solution-text
(a) I hope it doesn't rain on Saturday.       → chose possible : hope
(b) I wish I were (was) taller.               → état : prétérit
(c) I'd rather you didn't tell anyone.        → autre sujet : prétérit
(d) It's time we went.                        → prétérit après it's time + sujet
(e) If only I had known yesterday!            → passé : past perfect
(f) I'd rather stay here.                     → pas de to
```

### Exercice 3 — Traduisez

(a) Si seulement j'avais écouté vos conseils ! (b) Je préférerais que vous veniez demain. (c) Il serait grand temps que nous changions de fournisseur. (d) Elle parle comme si elle était la directrice. (e) J'aimerais que vous arrêtiez de faire du bruit.

```solution-text
(a) If only I had listened to your advice!
(b) I'd rather you came tomorrow.
(c) It's high time we changed suppliers.
(d) She talks as if she were (was) the manager.
(e) I wish you would stop making noise. (ou : making so much noise)
```
"""

M2_L3 = r"""
## Modal + have + participe passé

Au B1, vous avez découvert trois phrases comme *She must have missed the train*. Au B2, cette structure devient un outil complet pour parler du passé avec nuance. Le principe est toujours le même :

```text
modal (must, can't, might, should, could, needn't…) + have + participe passé
```

Le modal exprime votre **jugement actuel** (certitude, doute, reproche) sur un fait **passé**. Il ne change jamais de forme : pas de *-s*, pas de *to*, et *have* reste invariable même avec *he* ou *she* (*She must **have** left*, jamais *must has*).

## La déduction sur le passé

| Degré de certitude | Affirmatif | Négatif |
|---|---|---|
| quasi certain | *must have* (a sûrement…, a dû…) | *can't have / couldn't have* (n'a sûrement pas…) |
| possible | *may have / might have / could have* (a peut-être…) | *may not have / might not have* (n'a peut-être pas…) |

```text
The lights are off. They must have gone to bed.
Les lumières sont éteintes. Ils ont dû aller se coucher.

She can't have forgotten — I reminded her this morning.
Elle n'a sûrement pas oublié, je le lui ai rappelé ce matin.

I'm not sure where my keys are. I might have left them in the car.
He may not have received the email; it sometimes goes to spam.
```

> Piège : la déduction négative est ***can't have*** ou ***couldn't have***, jamais *mustn't have*. *Mustn't* exprime une interdiction, et *mustn't have* ne sert pas à déduire.

> Piège : ***couldn't have*** est négatif (« impossible ») alors que ***could have*** est une simple possibilité. *He could have taken the bus* (c'est possible) ≠ *He couldn't have taken the bus* (c'est impossible, il n'y en avait pas).

## Regret et reproche : should have, ought to have

***should have*** + p.p. dit qu'une chose aurait été **souhaitable** mais n'a pas été faite ; ***shouldn't have*** qu'elle a été faite alors qu'elle n'aurait pas dû l'être.

```text
I should have saved the file before closing it.       (regret)
J'aurais dû enregistrer le fichier.

You shouldn't have spoken to her like that.            (reproche)
Vous n'auriez pas dû lui parler comme ça.

You shouldn't have! — It's lovely, thank you.          (en recevant un cadeau)
```

*ought to have* a le même sens, un peu plus soutenu : *We ought to have warned them.*

*should have* exprime aussi une **attente** qui ne s'est pas réalisée : *The parcel should have arrived yesterday* (il aurait dû arriver hier — et on s'en étonne).

## Could have, might have : le reproche et l'occasion manquée

```text
You could have told me you were coming! I would have made dinner.
Vous auriez pu me dire que vous veniez !

You might have asked before borrowing my car.        (reproche agacé, britannique)
Tu aurais pu demander avant d'emprunter ma voiture.

We could have won if we had trained harder.          (possibilité non réalisée)
That was dangerous. You could have been killed.
```

## Needn't have ou didn't need to ?

Deux structures traduisent « ce n'était pas nécessaire », avec une nuance que les examens adorent :

| Structure | Sens | Exemple |
|---|---|---|
| *needn't have* + p.p. | on l'a fait, **pour rien** | *I needn't have brought an umbrella — it didn't rain.* |
| *didn't need to* + base | ce n'était pas nécessaire (souvent : donc on ne l'a pas fait) | *I didn't need to take an umbrella, so I left it at home.* |

```text
You needn't have cooked — we've already eaten.
Ce n'était pas la peine de cuisiner (vous l'avez fait pour rien).
```

## La capacité au passé : could ou was able to ?

Pour une **capacité générale** passée, *could* convient : *I could read when I was four.* Mais pour **une réussite ponctuelle**, dans une situation précise, on emploie ***was able to*** ou ***managed to***, pas *could* :

```text
The exam was hard, but I managed to finish it.       ✗ I could finish it.
Despite the traffic, we were able to catch the last train.
```

À la forme **négative**, *couldn't* reste possible dans tous les cas : *I couldn't open the door.*

## Traduire « a dû », « aurait dû », « a pu », « aurait pu »

C'est le tableau le plus utile de la leçon : le français utilise *devoir* et *pouvoir* au passé composé ou au conditionnel passé, avec des sens très différents.

| Français | Sens | Anglais |
|---|---|---|
| Il **a dû** partir tôt. | déduction (sûrement) | *He **must have** left early.* |
| Il **a dû** partir tôt. | obligation (il était obligé) | *He **had to** leave early.* |
| Il **aurait dû** partir tôt. | reproche, regret | *He **should have** left early.* |
| Il **a pu** se tromper. | possibilité | *He **may / might have** made a mistake.* |
| Il **a pu** finir à temps. | réussite | *He **managed to / was able to** finish on time.* |
| Il **aurait pu** se blesser. | possibilité non réalisée | *He **could have** hurt himself.* |

> Repère : « a dû » est **ambigu** en français. Demandez-vous s'il s'agit d'une **supposition** (*must have*) ou d'une **obligation** (*had to*).

## Prononciation et orthographe

À l'oral, *have* se réduit : *should've* (« chou-dev »), *must've* (« meust-ev »), *could've* (« coud-ev »). Comme *'ve* ressemble à *of*, beaucoup d'anglophones écrivent par erreur *should of* : c'est une faute, à ne jamais imiter. Écrivez ***should have*** ou ***should've***.

## Dialogue : un rendez-vous manqué

```text
Hannah: Where's Joe? He should have been here half an hour ago.
Owen:   He must have got stuck in traffic. The ring road is always busy on Fridays.
Hannah: He can't have — he said he was taking the train.
Owen:   Then he might have missed it. Have you tried calling him?
Hannah: Three times. He could have sent a message, at least.
Owen:   Maybe his phone's dead. You know Joe.
Hannah: Well, I shouldn't have booked the table for eight o'clock. We needn't have hurried.
Owen:   Look, there he is! He must have run all the way from the station.
```

## À retenir

- Modal + ***have*** + participe passé = jugement actuel sur un fait passé.
- *must have* (sûrement) ≠ *can't / couldn't have* (sûrement pas) ; jamais *mustn't have* pour déduire.
- *may / might / could have* = peut-être.
- *should have* = regret, reproche, attente déçue ; *could have / might have* = reproche, occasion manquée.
- *needn't have* (fait pour rien) ≠ *didn't need to* (pas nécessaire).
- Réussite ponctuelle : *managed to / was able to*, pas *could*. Jamais *should of*.

## Exercices

### Exercice 1 — Déduisez

Réagissez à chaque situation avec *must have*, *can't have* ou *might have* : (a) The ground is white. (snow) (b) Leila got 19/20 in the test. (study hard) (c) Tom is not answering. I'm not sure why. (fall asleep) (d) Paul was in Rome all week. You saw him in Leeds on Tuesday? (be Paul)

```solution-text
(a) It must have snowed during the night.
(b) She must have studied hard.
(c) He might have fallen asleep. (ou : may have / could have)
(d) It can't have been Paul. (ou : couldn't have been)
```

### Exercice 2 — Traduisez

(a) Vous auriez dû me prévenir. (b) Elle a dû se tromper de date. (supposition) (c) J'ai dû attendre deux heures. (obligation) (d) Ce n'était pas la peine d'apporter du vin (vous en avez apporté). (e) Malgré la neige, nous avons pu rentrer. (f) Il aurait pu s'excuser !

```solution-text
(a) You should have warned me. (ou : told me)
(b) She must have got the date wrong. (ou : must have mixed up the dates)
(c) I had to wait two hours.
(d) You needn't have brought any wine.
(e) Despite the snow, we managed to get home. (ou : were able to)
(f) He could have apologised! (ou : He might have apologised!)
```

### Exercice 3 — Réagissez

Écrivez une phrase de regret ou de reproche pour chaque situation : (a) Vous avez oublié l'anniversaire de votre ami. (b) Un collègue a envoyé un e-mail confidentiel à tout le service. (c) Vous avez réservé un hôtel, mais vos amis vous ont finalement hébergé. (d) Votre voisin a garé sa voiture devant votre garage sans demander.

```solution-text
Exemples de réponse :
(a) I should have put a reminder on my phone. I can't believe I forgot.
(b) He shouldn't have sent it to everyone. He ought to have checked the list.
(c) I needn't have booked a hotel — my friends put me up.
(d) He could have asked first! (ou : He might have asked first!)
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices corrects], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Comment traduire « J'attendais depuis une heure quand il est arrivé » ?", None,
     ["I was waiting since one hour when he arrived.", "I waited for an hour when he arrived.",
      "I'd been waiting for an hour when he arrived.", "I've been waiting for an hour when he arrived."], [2],
     "Une activité qui durait jusqu'à un moment passé se dit au past perfect continu (had been + -ing), avec « for » devant une durée."),
    ("single", "Complétez : « Her hands were covered in flour. She ___. »", None,
     ["had been baking", "has baked", "was baked", "would bake"], [0],
     "Le past perfect continu explique une situation passée visible (la farine sur les mains) par une activité qui venait de se dérouler."),
    ("single", "Quelle phrase est correcte ?", None,
     ["We had been knowing each other for years.", "We would know each other for years.",
      "We were knowing each other for years.", "We had known each other for years."], [3],
     "« know » est un verbe d'état : il refuse la forme continue. On emploie donc le past perfect simple."),
    ("multiple", "Quelles phrases sont correctes pour parler d'habitudes passées ?", None,
     ["Every Sunday, we would visit my aunt.", "We would live in a small village.",
      "We used to live in a small village.", "My grandfather would always tell the same jokes."], [0, 2, 3],
     "« would » convient aux actions répétées (visiter, raconter), pas aux états comme « live » : pour un état passé, seul « used to » est possible."),
    ("single", "« I was going to call you » signifie le plus souvent :", None,
     ["Je vous appellerai.", "J'avais l'intention de vous appeler (mais je ne l'ai pas fait).",
      "Je vous appelais régulièrement.", "Je vous ai appelé."], [1],
     "« was going to » est une intention vue depuis le passé ; elle n'a généralement pas été réalisée, d'où un « but… » qui suit souvent."),
    ("single", "Complétez : « By the time you ___ this letter, I'll have left the country. »", None,
     ["will read", "read", "will have read", "are going to read"], [1],
     "Après « by the time », comme après « when » ou « as soon as », on emploie le présent pour parler du futur, jamais « will »."),
    ("single", "Complétez : « Call me after six. I ___ the report by then. »", None,
     ["will be finishing", "finish", "will have finished", "have finished"], [2],
     "« by then » marque une échéance : le future perfect (will have + participe) présente l'action comme terminée avant ce moment."),
    ("single", "Quelle question est la plus polie pour savoir si un collègue a besoin de la salle de réunion ?", None,
     ["Will you be using the meeting room this afternoon?", "Do you use the meeting room this afternoon?",
      "Will you use the meeting room this afternoon?", "Are you use the meeting room this afternoon?"], [0],
     "Le future continuous interroge sur les projets de quelqu'un sans ressembler à une demande ou à un ordre : c'est la forme la plus délicate."),
    ("true_false", "« The train is due to arrive at 9.40 » signifie que le train est en retard à cause d'un incident.", None,
     ["Vrai", "Faux"], [1],
     "« be due to » + base verbale signifie « être prévu » (horaire). C'est « due to » + nom qui signifie « à cause de »."),
    ("single", "Dans un résumé (summary), que faut-il éviter ?", None,
     ["Reformuler les idées avec ses propres mots.", "Relier les idées avec des connecteurs.",
      "Ajouter son opinion personnelle sur le sujet.", "Supprimer les exemples et les citations."], [2],
     "Un résumé rend fidèlement les idées de l'auteur, en les reformulant et en les reliant, sans y ajouter l'avis de celui qui résume."),
]

QUIZ_M2 = [
    ("single", "Complétez : « If I ___ about the strike, I would have taken the car. »", None,
     ["would have known", "had known", "knew", "have known"], [1],
     "Au conditionnel de type 3, la proposition en « if » se met au past perfect. « If I would have known » est une faute fréquente."),
    ("single", "Dans « If I'd seen her, I'd have told her », que représentent les deux « 'd » ?", None,
     ["would, puis had", "had, puis had", "had, puis would", "would, puis would"], [2],
     "« 'd » suivi d'un participe (seen) = had ; « 'd » suivi d'une base verbale (have) = would."),
    ("single", "Complétez : « If I had accepted that job in London, I ___ there now. »", None,
     ["would have lived", "would live", "had lived", "will live"], [1],
     "C'est un conditionnel mixte : condition passée (had accepted), conséquence présente (now). Le résultat prend la forme du type 2 : would + base."),
    ("multiple", "Quelles phrases sont correctes ?", None,
     ["I wish I had more free time.", "I wish I would have more free time.",
      "I wish I hadn't eaten so much yesterday.", "I wish it doesn't rain tomorrow."], [0, 2],
     "« wish » + prétérit pour le présent irréel, + past perfect pour un regret passé. Pas de « I wish I would » ; pour une chose possible, on emploie « hope »."),
    ("single", "Votre colocataire laisse toujours la vaisselle sale. Que dites-vous ?", None,
     ["I hope you wash up.", "I wish you washed up yesterday.",
      "I'd rather wash up.", "I wish you would do the washing-up."], [3],
     "« wish + would » exprime l'agacement face au comportement d'une autre personne et le souhait qu'elle change."),
    ("single", "Complétez : « I'd rather you ___ the door open. »", None,
     ["didn't leave", "don't leave", "not leave", "to not leave"], [0],
     "Après « would rather » suivi d'un autre sujet, on emploie le prétérit, avec un sens présent ou futur."),
    ("single", "« Il a dû oublier » (supposition) se traduit par :", None,
     ["He had to forget.", "He should have forgotten.", "He must have forgotten.", "He mustn't have forgotten."], [2],
     "Pour une déduction sur le passé, on emploie « must have » + participe. « had to » exprimerait une obligation."),
    ("single", "Complétez : « She ___ the message — she replied to it an hour ago. » (déduction : c'est impossible qu'elle ne l'ait pas lu)", None,
     ["can't have missed", "mustn't have missed", "shouldn't have missed", "needn't have missed"], [0],
     "La déduction négative quasi certaine se dit « can't have » (ou « couldn't have »). « mustn't » exprime une interdiction, pas une déduction."),
    ("single", "« I needn't have bought so much food » signifie :", None,
     ["Je n'ai pas acheté de nourriture car ce n'était pas nécessaire.", "J'ai acheté beaucoup de nourriture, et c'était inutile.",
      "Je n'avais pas le droit d'acheter de la nourriture.", "J'aurais dû acheter plus de nourriture."], [1],
     "« needn't have » + participe indique qu'une action a été faite pour rien ; « didn't need to » dit seulement qu'elle n'était pas nécessaire."),
    ("true_false", "« Despite the traffic, we could catch the train » est la façon la plus naturelle de dire « nous avons réussi à attraper le train ».", None,
     ["Vrai", "Faux"], [1],
     "Pour une réussite ponctuelle dans le passé, on emploie « managed to » ou « was able to ». « could » est réservé à une capacité générale (ou à la négation)."),
]

MODULES = [
    {
        "position": 1,
        "title": "Raconter et se projeter avec précision",
        "description": "Past perfect continu, futur dans le passé, future continuous et future perfect, lecture et résumé d'un article.",
        "status": "published",
        "lessons": [
            ("recit-past-perfect-continu", "Raconter avec précision : past perfect continu et futur dans le passé",
             "had been + -ing, was going to / was about to, would et used to dans un récit.", M1_L1, 80),
            ("future-continuous-future-perfect", "Se projeter : future continuous et future perfect",
             "Ce qui sera en cours, ce qui sera accompli, by / until et les autres expressions du futur.", M1_L2, 80),
            ("lire-et-resumer-article", "Lire un article complexe et le résumer",
             "Méthode de lecture, mots de liaison et de reprise, technique du résumé.", M1_L3, 80),
        ],
        "quiz": ("Quiz — Raconter et se projeter avec précision", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Hypothèses, regrets et déductions",
        "description": "Conditionnels 3 et mixtes, wish / if only / would rather, modaux au passé pour déduire, regretter et reprocher.",
        "status": "published",
        "lessons": [
            ("conditionnel-3-mixtes", "Les conditionnels 3 et mixtes",
             "Imaginer un passé différent, mélanger passé et présent, inversion conditionnelle.", M2_L1, 80),
            ("wish-if-only", "Souhaits et regrets : wish, if only, would rather",
             "Le temps décalé de l'irréel, hope ou wish, it's time et as if.", M2_L2, 80),
            ("modaux-au-passe", "Les modaux au passé : déduire, regretter, reprocher",
             "must have, can't have, should have, could have, needn't have, a dû / aurait dû.", M2_L3, 80),
        ],
        "quiz": ("Quiz — Hypothèses, regrets et déductions", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Structures avancées : passif, mise en relief, participes",
        "description": "Passif à tous les temps, have something done, it is said that, inversion, phrases clivées et propositions participiales.",
        "status": "published",
        "lessons": [
            ("passif-avance", "Le passif avancé",
             "Passif à tous les temps, have / get something done, passif des verbes d'opinion.", _m35.M3_L1, 80),
            ("inversion-phrases-clivees", "Mettre en relief : inversion et phrases clivées",
             "Never have I…, Not only…, What I need is…, It was… that….", _m35.M3_L2, 80),
            ("propositions-participiales", "Les propositions participiales",
             "-ing, participe passé et having done pour condenser une phrase.", _m35.M3_L3, 80),
        ],
        "quiz": ("Quiz — Structures avancées", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Lexique, nuance et discussion",
        "description": "Collocations, registres formel et informel, vocabulaire de l'argumentation et du hedging, techniques de discussion.",
        "status": "published",
        "lessons": [
            ("collocations-registre", "Collocations et registre",
             "Les mots qui vont ensemble, formel ou informel, faux amis du niveau B2.", _m35.M4_L1, 80),
            ("argumenter-avec-nuance", "Argumenter avec nuance",
             "Hedging, concession, verbes d'argumentation et contre-arguments.", _m35.M4_L2, 80),
            ("participer-discussion", "Participer à une discussion",
             "Interrompre poliment, relancer, reformuler, nuancer, comprendre un débat.", _m35.M4_L3, 80),
        ],
        "quiz": ("Quiz — Lexique, nuance et discussion", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Rédiger des textes détaillés",
        "description": "Essai d'opinion structuré, lettre formelle de réclamation, rapport, puis mini-projet : discussion argumentée et essai.",
        "status": "published",
        "lessons": [
            ("essai-opinion", "Rédiger un essai d'opinion structuré",
             "Introduction, paragraphes argumentés, contre-argument et conclusion.", _m35.M5_L1, 80),
            ("lettre-reclamation-rapport", "Lettre de réclamation et rapport",
             "Ton ferme et poli, formules officielles, rapport impersonnel et recommandations.", _m35.M5_L2, 80),
            ("mini-projet-discussion-essai", "Mini-projet : une discussion argumentée et un essai",
             "Préparer et mener une discussion, puis rédiger un essai détaillé.", _m35.M5_L3, 80),
        ],
        "quiz": ("Quiz — Rédiger des textes détaillés", _m35.QUIZ_M5),
    },
]
