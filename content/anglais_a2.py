"""Contenu de la formation « Anglais A2 » (SMK Academy).

Explications en français (vouvoiement), exemples en anglais britannique avec traduction.
Niveau visé : A2 du CECRL, pour des francophones ayant le niveau A1.
Blocs ```text pour les exemples et dialogues, ```solution-text pour les corrections.
`scripts/build_seed.py --content anglais_a2 --json` produit content/build/anglais-a2.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("anglais_a2_m3_m5", _Path(__file__).with_name("anglais_a2_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "anglais-a2",
    "title": "Anglais A2",
    "subtitle": "Échanger sur des sujets familiers.",
    "description": (
        "Passez du niveau A1 au niveau A2 : décrivez votre logement, votre travail et vos loisirs, "
        "racontez un week-end ou un voyage au passé, comparez, parlez de vos projets, donnez des conseils "
        "et faites vos premiers pas avec le present perfect. Chaque leçon explique la grammaire en français, "
        "donne des exemples traduits et signale les pièges typiques des francophones. Vous apprendrez aussi "
        "à écrire un message ou un e-mail simple, à demander votre chemin et à faire une réservation, "
        "avant un mini-projet final : raconter un voyage et organiser le suivant."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Anglais",
    "cover_label": "A2",
    "level": "debutant",
    "duration_minutes": 900,
    "objectives": [
        "Décrire son environnement",
        "Raconter un événement passé",
        "Échanger des informations simples",
    ],
    "prerequisites": ["Niveau A1"],
    "status": "published",
    "is_premium": False,
    "position": 57,
}

# ---------------------------------------------------------------------------
# Module 1 — Mon environnement au présent
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue au niveau A2

Le niveau **A2** du CECRL (Cadre européen commun de référence pour les langues) est celui de l'« utilisateur élémentaire » qui sait **échanger sur des sujets familiers** : sa famille, son logement, son travail, ses loisirs, un voyage, un rendez-vous. Vous savez déjà vous présenter et poser des questions simples (niveau A1) ; vous allez maintenant apprendre à raconter le passé, parler de vos projets, comparer, donner des conseils et écrire de courts messages.

Quelques repères pour toute la formation :

- **Anglais britannique.** Nous utilisons l'orthographe et le vocabulaire du Royaume-Uni : *colour*, *favourite*, *centre*, *travelling*, *flat* (appartement), *holiday* (vacances). L'anglais américain écrit *color*, *favorite*, *center*, *traveling* et dit *apartment*, *vacation*. Les deux variantes sont correctes ; nous signalerons les différences utiles, mais restez cohérent dans un même texte.
- **Prononciation.** Faute d'audio, les sons sont décrits avec des repères en français entre guillemets, par exemple *worked* « weurkt ». Ce sont des **approximations**.
- **Méthode.** Lisez chaque exemple **à voix haute** et recopiez les phrases qui vous concernent en les adaptant à votre vie.

Cette première leçon révise rapidement les deux présents, indispensables pour tout le reste.

## Le présent simple : habitudes et vérités générales

Le **présent simple** (*present simple*) sert pour ce qui est habituel, régulier ou toujours vrai.

```text
I live in Nantes.                    J'habite à Nantes.
She works in a hospital.             Elle travaille dans un hôpital.
We usually have lunch at one.        Nous déjeunons généralement à une heure.
Water boils at 100 degrees.          L'eau bout à 100 degrés.
```

| | Affirmation | Négation | Question |
|---|---|---|---|
| I / you / we / they | I **work** | I **don't** work | **Do** you work…? |
| he / she / it | she work**s** | she **doesn't** work | **Does** she work…? |

Rappels :

- le **-s** de la 3e personne : *he lives*, *she watches*, *it goes*, *he studies*, *she has* ;
- après *does* / *doesn't*, le verbe perd son -s : *Does she **work**?* (et non *works*) ;
- réponses courtes : *Yes, I do. / No, she doesn't.*

## Le présent continu : ce qui se passe maintenant

Le **présent continu** (*present continuous*) se forme avec **be + verbe en -ing**. Il décrit une action **en cours** au moment où l'on parle, ou une situation **temporaire**.

```text
I'm cooking dinner. Can I call you back?     Je prépare le dîner. Je peux vous rappeler ?
Tom is working from home this week.          Tom travaille de chez lui cette semaine.
Are you watching this film?                  Vous regardez ce film ?
It isn't raining now.                        Il ne pleut pas en ce moment.
```

| | Affirmation | Négation | Question |
|---|---|---|---|
| I | I'**m** read**ing** | I'm **not** reading | **Am** I reading…? |
| he / she / it | she'**s** read**ing** | she **isn't** reading | **Is** she reading…? |
| you / we / they | they'**re** read**ing** | they **aren't** reading | **Are** they reading…? |

Orthographe du -ing : *make → making* (le e muet disparaît), *sit → sitting*, *run → running*, *swim → swimming* (consonne doublée après une voyelle courte accentuée), *lie → lying*.

## Choisir entre les deux présents

Le français n'a qu'un présent : « je travaille » peut se traduire de deux façons. Posez-vous la question : **habitude** ou **en ce moment** ?

| Présent simple | Présent continu |
|---|---|
| *I **work** in an office.* (en général) | *I'**m working** from home today.* (aujourd'hui seulement) |
| *She **plays** tennis on Saturdays.* | *She'**s playing** tennis right now.* |
| *It **rains** a lot in Brittany.* | *Look! It'**s raining**.* |

Les petits mots qui aident :

- présent simple : *every day*, *usually*, *often*, *sometimes*, *never*, *on Mondays*, *once a week* ;
- présent continu : *now*, *right now*, *at the moment*, *today*, *this week*, *these days*, *Look!*, *Listen!*

> Piège fréquent : *What do you do?* signifie « Quel est votre métier ? ». *What are you doing?* signifie « Qu'est-ce que vous faites (en ce moment) ? ».

## Les verbes d'état

Certains verbes décrivent un **état** (une pensée, un sentiment, une possession) et non une action. Ils restent **au présent simple**, même pour parler de maintenant :

| Catégorie | Verbes |
|---|---|
| goûts | *like, love, hate, prefer, want, need* |
| pensée | *know, understand, think* (= penser que), *believe, remember, forget, mean* |
| possession | *have* (= posséder), *own, belong* |

```text
I want a coffee.                 (et non : I'm wanting a coffee.)
Do you understand?               (et non : Are you understanding?)
This bag belongs to Sarah.       Ce sac appartient à Sarah.
```

Certains verbes changent de sens : *I **think** it's a good idea* (opinion, présent simple) mais *I'm **thinking** about my holiday* (je réfléchis, action en cours). De même, *I **have** a car* (possession) mais *I'm **having** lunch* (je déjeune).

## Les pièges des francophones

| Erreur fréquente | Correct | Pourquoi |
|---|---|---|
| *I am agree.* | *I agree.* | *agree* est un verbe, pas un adjectif. |
| *You like coffee?* | *Do you like coffee?* | La question a besoin de *do / does*. |
| *She don't work.* | *She doesn't work.* | 3e personne : *does / doesn't*. |
| *I'm knowing him.* | *I know him.* | *know* est un verbe d'état. |
| *I am work in Lyon.* | *I work in Lyon.* | On ne mélange pas *be* et présent simple. |

Prononciation du -s de la 3e personne : « s » après un son sourd (*works* « weurks »), « z » après un son sonore (*plays* « pléïz »), « iz » après s, z, ch, sh (*watches* « wotchiz », *uses* « youziz »).

## À retenir

- Présent simple : habitudes, vérités générales, verbes d'état ; *do / does* pour les questions et les négations.
- Présent continu (*be* + -ing) : action en cours ou situation temporaire.
- Mots repères : *usually, every day* (simple) ; *now, at the moment, this week* (continu).
- *like, want, know, understand, need* restent au présent simple.
- *What do you do?* = votre métier ; *What are you doing?* = maintenant.

## Exercices

### Exercice 1 — Simple ou continu ?

Mettez le verbe au bon présent : (a) My brother ___ (live) in Bristol. (b) Be quiet! The baby ___ (sleep). (c) I ___ (not / understand) this word. (d) We ___ (stay) with friends this week. (e) ___ you often ___ (go) to the cinema?

```solution-text
(a) My brother lives in Bristol.          → situation stable
(b) The baby is sleeping.                 → en ce moment
(c) I don't understand this word.         → « understand » est un verbe d'état
(d) We're staying with friends this week. → situation temporaire
(e) Do you often go to the cinema?        → habitude (« often »)
```

### Exercice 2 — Corrigez les erreurs

(a) *I am agree with you.* (b) *Are you wanting some tea?* (c) *She work at the station.* (d) *What do you do now? — I'm cooking.*

```solution-text
(a) I agree with you.
(b) Do you want some tea?
(c) She works at the station.
(d) What are you doing now? — I'm cooking.
```

### Exercice 3 — Votre semaine

Écrivez quatre phrases : deux sur vos habitudes (présent simple), deux sur ce qui est différent cette semaine (présent continu).

```solution-text
Exemple de réponse :
I usually take the bus to work. I play football on Wednesdays.
This week I'm driving because the buses are on strike. I'm also reading a great book.
(Le bus est en grève = the buses are on strike.)
```
"""

M1_L2 = r"""
## Parler de son logement

Décrire l'endroit où l'on vit est l'une des compétences du niveau A2. Commençons par le vocabulaire de base.

| Anglais | Français | Remarque |
|---|---|---|
| *a house* | une maison | |
| *a flat* | un appartement | américain : *an apartment* |
| *a studio (flat)* | un studio | |
| *a bedroom* | une chambre | |
| *a living room* | un salon, un séjour | aussi *a sitting room* |
| *a kitchen* | une cuisine | « kitch-ine » |
| *a bathroom* | une salle de bains | |
| *the toilet* | les toilettes | singulier en anglais |
| *a garden* | un jardin | américain : *a yard* |
| *a balcony* | un balcon | |
| *the stairs* / *a lift* | l'escalier / un ascenseur | américain : *an elevator* |
| *the rent* / *the landlord* | le loyer / le propriétaire | |

```text
I live in a two-bedroom flat on the third floor.
J'habite un appartement avec deux chambres au troisième étage.

We rent a small house with a garden.
Nous louons une petite maison avec un jardin.
```

## Les étages : un piège britannique

| Français | Britannique | Américain |
|---|---|---|
| rez-de-chaussée | *ground floor* | *first floor* |
| 1er étage | *first floor* | *second floor* |
| 2e étage | *second floor* | *third floor* |

Le système britannique correspond au système français : *on the first floor* = au premier étage. Notez la préposition : on dit **on** the first floor.

## Décrire avec *there is* / *there are* et *has got*

```text
There's a big kitchen and there are two bedrooms.
Il y a une grande cuisine et il y a deux chambres.

Is there a lift? — No, there isn't.
Y a-t-il un ascenseur ? — Non.

The flat has got a balcony. / The flat has a balcony.
L'appartement a un balcon.
```

*There is* (contracté en *there's*) devant un singulier ou un indénombrable ; *there are* devant un pluriel. *Have got* est très courant en anglais britannique pour la possession ; *have* seul est correct partout.

## Les adjectifs pour décrire

| Adjectif | Contraire | Sens |
|---|---|---|
| *big, large* | *small* | grand / petit |
| *bright* | *dark* | lumineux / sombre |
| *quiet* | *noisy* | calme / bruyant |
| *modern* | *old* | moderne / ancien |
| *cheap* | *expensive* | bon marché / cher |
| *comfortable* | *uncomfortable* | confortable |
| *clean* | *dirty* | propre / sale |
| *cosy* | — | douillet, chaleureux (américain : *cozy*) |

Deux règles qui piègent les francophones :

1. L'adjectif se place **avant** le nom : *a quiet street* (et non *a street quiet*).
2. L'adjectif est **invariable** : *two big rooms* (et non *bigs rooms*).

> Attention à *quiet* « kwaï-eut » (calme) et *quite* « kwaït » (assez) : deux mots différents.

## Les prépositions de lieu

| Préposition | Sens | Exemple |
|---|---|---|
| *in* | dans | *The keys are **in** the drawer.* |
| *on* | sur (en contact) | *The lamp is **on** the table.* |
| *under* | sous | *The cat is **under** the bed.* |
| *above* | au-dessus de | *There's a mirror **above** the sink.* |
| *next to* | à côté de | *The bathroom is **next to** my bedroom.* |
| *between* | entre | *The sofa is **between** the two windows.* |
| *behind* | derrière | *The garden is **behind** the house.* |
| *in front of* | devant | *There's a tree **in front of** the house.* |
| *opposite* | en face de | *The bakery is **opposite** the bank.* |
| *near* | près de | *We live **near** the station.* |

> Piège classique : « en face de » se dit ***opposite***, pas *in front of*. Si la boulangerie est de l'autre côté de la rue, elle est *opposite the bank* ; si elle est juste devant, elle est *in front of* la banque.

## Le quartier

| Anglais | Français |
|---|---|
| *neighbourhood* (US *neighborhood*) | quartier |
| *neighbour* | voisin |
| *a bakery* | une boulangerie |
| *a chemist's* / *a pharmacy* | une pharmacie |
| *a supermarket*, *a corner shop* | un supermarché, une épicerie de quartier |
| *a bus stop*, *a station* | un arrêt de bus, une gare |
| *a park*, *a playground* | un parc, une aire de jeux |
| *the town centre* | le centre-ville |

Pour l'adresse : *I live **in** Leeds* (ville), *I live **on** Park Road* (rue ; les Britanniques disent aussi *in Park Road*), *I live **at** 12 Park Road* (adresse précise).

## Un exemple de description

```text
I live in a flat in the centre of Rennes. It's on the second floor of an old building.
There are two bedrooms, a small kitchen and a bright living room. There isn't a lift,
but that's OK. My neighbourhood is quite noisy, but it's very practical: there's a
bakery opposite my building and the metro station is next to the park.
```

Traduction : « J'habite un appartement dans le centre de Rennes. Il est au deuxième étage d'un vieil immeuble. Il y a deux chambres, une petite cuisine et un séjour lumineux. Il n'y a pas d'ascenseur, mais ça va. Mon quartier est assez bruyant, mais il est très pratique : il y a une boulangerie en face de mon immeuble et la station de métro est à côté du parc. »

## À retenir

- *flat* (UK) = *apartment* (US) ; *ground floor* = rez-de-chaussée, *first floor* = 1er étage (UK).
- *There is* + singulier, *there are* + pluriel ; *has got* ou *has* pour la possession.
- Adjectif **avant** le nom et **invariable** : *two big rooms*.
- « En face de » = *opposite* ; « devant » = *in front of*.
- *in* une ville, *on* une rue, *at* une adresse précise.

## Exercices

### Exercice 1 — Prépositions

Complétez : (a) The supermarket is ___ the cinema and the bank (entre). (b) My car is ___ the house (devant). (c) The post office is ___ the station, on the other side of the road (en face). (d) I live ___ 4 Queen Street.

```solution-text
(a) between
(b) in front of
(c) opposite
(d) at  → adresse précise avec numéro
```

### Exercice 2 — Corrigez

(a) *I live in a flat modern.* (b) *There is three bedrooms.* (c) *We have two news sofas.* (d) *My flat is at the first floor.*

```solution-text
(a) I live in a modern flat.          → adjectif avant le nom
(b) There are three bedrooms.         → pluriel
(c) We have two new sofas.            → adjectif invariable
(d) My flat is on the first floor.    → « on » pour un étage
```

### Exercice 3 — Votre logement

Décrivez votre logement et votre quartier en cinq ou six phrases : type de logement, étage, pièces, deux adjectifs, deux lieux du quartier avec une préposition.

```solution-text
Exemple de réponse :
I live in a small house in a village near Angers. There are three bedrooms, a kitchen
and a living room. The house is old but very cosy. There's a garden behind the house.
My neighbourhood is very quiet. There's a bakery next to the church and a bus stop
opposite my house.
```
"""

M1_L3 = r"""
## Parler de son travail

Au niveau A2, on doit pouvoir dire ce que l'on fait, où, et comment se passe une journée de travail.

```text
I'm a nurse. I work at a hospital in Lille.         Je suis infirmière. Je travaille dans un hôpital à Lille.
I work as a receptionist in a hotel.                Je travaille comme réceptionniste dans un hôtel.
He works for a transport company.                   Il travaille pour une entreprise de transport.
I work full-time / part-time.                       Je travaille à temps plein / à temps partiel.
I'm looking for a job.                              Je cherche un emploi.
```

| Anglais | Français |
|---|---|
| *a job* | un emploi, un poste (dénombrable) |
| *work* | le travail (indénombrable) |
| *a boss*, *a manager* | un patron, un responsable |
| *a colleague* | un collègue |
| *a customer* / *a client* | un client (magasin) / un client (services) |
| *a salary* | un salaire |
| *a shift* | un poste, une équipe (horaires) |
| *a day off* | un jour de congé |
| *to earn* | gagner (de l'argent) |
| *to be unemployed* / *retired* | être au chômage / à la retraite |

> Piège : *work* est indénombrable. On dit *I've got a new **job*** ou *I've got a lot of **work*** — jamais *a work*. Et l'article est obligatoire devant un métier : *She's **an** engineer* (et non *She's engineer*).

## Une journée de travail

```text
I start work at 8.30 and I finish at 5. I usually have lunch with my colleagues
in the canteen. On Fridays I work from home. My job is interesting, but I spend
too much time in meetings.
```

« Je commence à 8 h 30 et je finis à 17 h. Je déjeune généralement avec mes collègues à la cantine. Le vendredi, je travaille de chez moi. Mon travail est intéressant, mais je passe trop de temps en réunion. »

Notez : *on Fridays* (le vendredi, chaque semaine), *at* + heure, *spend time* + -ing ou *in* + lieu.

## Les loisirs : *like*, *love*, *enjoy* + -ing

Pour parler de ce que l'on aime faire, on utilise un verbe de goût suivi d'un verbe en **-ing** :

```text
I love cooking.                  J'adore cuisiner.
She enjoys walking in the mountains.
We don't like getting up early.
Do you like dancing?
I hate waiting.
```

| Intensité | Verbe |
|---|---|
| ++ | *love*, *really like* |
| + | *like*, *enjoy* |
| − | *don't like*, *don't really like* |
| −− | *hate*, *can't stand* |

*Enjoy* est toujours suivi de **-ing** ou d'un nom : *I enjoy reading* (et non *I enjoy to read*). Avec *like*, *love* et *hate*, la forme *to* + verbe existe aussi (*I like to read*), mais la forme en -ing est la plus naturelle en anglais britannique pour parler d'un plaisir en général.

## *play*, *go* ou *do* ?

Le français dit « faire » pour presque tout ; l'anglais choisit le verbe selon l'activité :

| Verbe | Activités | Exemples |
|---|---|---|
| *play* | sports avec balle, jeux, instruments | *play football, play chess, play **the** guitar* |
| *go* + -ing | activités où l'on se déplace | *go swimming, go running, go shopping, go cycling* |
| *do* | autres activités, sports sans balle | *do yoga, do judo, do exercise, do sport* |

> Devant un instrument de musique, on met *the* : *I play **the** piano*. Devant un sport, pas d'article : *I play tennis*.

## Les adverbes de fréquence (rappel)

| *always* | *usually* | *often* | *sometimes* | *rarely* | *never* |
|---|---|---|---|---|---|
| toujours | d'habitude | souvent | parfois | rarement | jamais |

Ils se placent **avant le verbe** mais **après** *be* : *I often go swimming.* / *She is never late.* Pour une fréquence précise, on utilise une expression en fin de phrase : *twice a week*, *every weekend*, *once a month*.

## Relier ses idées : *and*, *but*, *because*, *so*, *also*

Une suite de phrases très courtes paraît mécanique. Les **connecteurs** (*linking words*) rendent votre discours plus naturel.

| Connecteur | Sens | Exemple |
|---|---|---|
| *and* | et (ajout) | *I play the guitar **and** I sing in a choir.* |
| *but* | mais (opposition) | *I like my job, **but** it's tiring.* |
| *because* | parce que (cause) | *I take the train **because** it's faster.* |
| *so* | donc, alors (conséquence) | *It was raining, **so** we stayed at home.* |
| *also* / *too* | aussi | *I **also** do yoga.* / *I do yoga **too**.* |

Deux pièges :

- *because* est suivi d'une proposition (sujet + verbe) ; devant un nom seul, on dit ***because of*** : *We stayed at home **because of** the rain.*
- *so* (donc) introduit la conséquence, *because* la cause : *I was tired, so I went to bed* = *I went to bed because I was tired.*

*Also* se place comme un adverbe de fréquence (avant le verbe, après *be*) ; *too* se place en fin de phrase.

## Un exemple complet

```text
I'm a primary school teacher, so I work with children every day. I love my job
because it's never boring, but it's also very tiring. In my free time, I go running
twice a week and I play the piano. I also enjoy cooking for my friends at the weekend.
```

« Je suis professeur des écoles, donc je travaille avec des enfants tous les jours. J'adore mon métier parce qu'il n'est jamais ennuyeux, mais il est aussi très fatigant. Pendant mon temps libre, je cours deux fois par semaine et je joue du piano. J'aime aussi cuisiner pour mes amis le week-end. »

*At the weekend* est la forme britannique ; l'américain dit *on the weekend*.

## À retenir

- *I'm a / an* + métier ; *I work as / at / for* … ; *work* est indénombrable, *a job* est dénombrable.
- *like / love / enjoy / hate* + **-ing** pour les loisirs ; *enjoy* jamais suivi de *to*.
- *play* (balle, jeux, *the* + instrument), *go* + -ing (déplacement), *do* (autres activités).
- Connecteurs : *and, but, because* (+ sujet + verbe), *because of* (+ nom), *so* (conséquence).

## Exercices

### Exercice 1 — play, go ou do ?

(a) I ___ judo on Tuesdays. (b) We ___ skiing every winter. (c) My son ___ the violin. (d) Do you ___ basketball? (e) She ___ yoga before work.

```solution-text
(a) do judo
(b) go skiing
(c) plays the violin
(d) play basketball
(e) does yoga
```

### Exercice 2 — Le bon connecteur

Complétez avec *and*, *but*, *because*, *because of* ou *so* : (a) I was hungry, ___ I made a sandwich. (b) She can't come ___ she's ill. (c) The flight was late ___ the snow. (d) I like tea, ___ I don't like coffee. (e) He speaks English ___ Spanish.

```solution-text
(a) so          → conséquence
(b) because     → cause + sujet + verbe
(c) because of  → cause + nom
(d) but         → opposition
(e) and         → ajout
```

### Exercice 3 — Vous et votre temps libre

Écrivez cinq phrases sur votre travail (ou vos études) et vos loisirs. Utilisez au moins un verbe de goût + -ing, *play / go / do* et trois connecteurs différents.

```solution-text
Exemple de réponse :
I work as an accountant in a small company. My job is quite interesting, but I spend a lot
of time at my computer, so I need exercise. I go swimming on Mondays and I play
badminton with a colleague. I really enjoy reading too, because it helps me relax.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Raconter le passé
# ---------------------------------------------------------------------------
M2_L1 = r"""
## À quoi sert le prétérit ?

Le **prétérit** (*past simple*) est le temps du récit en anglais. Il exprime une action **terminée**, située à un moment **passé** connu ou évident.

```text
I visited my grandparents last weekend.     J'ai rendu visite à mes grands-parents le week-end dernier.
We watched a film yesterday evening.        Nous avons regardé un film hier soir.
She lived in Spain in 2019.                 Elle habitait en Espagne en 2019.
```

Remarquez que le même prétérit traduit un **passé composé** (« j'ai rendu visite ») ou un **imparfait** (« elle habitait »). Le français distingue ces deux temps ; l'anglais utilise souvent le prétérit pour les deux. C'est une bonne nouvelle : une seule forme à maîtriser.

## Le verbe *be* au passé : *was* et *were*

| Sujet | Affirmation | Négation | Question |
|---|---|---|---|
| I / he / she / it | **was** | **wasn't** (was not) | **Was** he…? |
| you / we / they | **were** | **weren't** (were not) | **Were** you…? |

```text
I was at home yesterday.                    J'étais à la maison hier.
The museum wasn't open on Monday.           Le musée n'était pas ouvert lundi.
Were you tired after the trip?              Étiez-vous fatigué après le voyage ?
— Yes, I was. / No, I wasn't.
Where were you last night?                  Où étiez-vous hier soir ?
```

« Il y avait » se dit ***there was*** (singulier) ou ***there were*** (pluriel) :

```text
There was a lot of traffic.                 Il y avait beaucoup de circulation.
There were twenty people at the party.      Il y avait vingt personnes à la fête.
```

Prononciation : *was* « woz » et *were* « weu » (bouche peu ouverte) ; en phrase, ils sont souvent réduits.

## Les verbes réguliers : + *-ed*

Pour les verbes réguliers, on ajoute **-ed** à la base verbale. La forme est **la même à toutes les personnes** : *I worked, she worked, they worked*.

| Règle | Exemples |
|---|---|
| cas général : + *-ed* | *work → worked*, *play → played*, *watch → watched* |
| verbe terminé par *-e* : + *-d* | *live → lived*, *like → liked*, *arrive → arrived* |
| consonne + *-y* : *-ied* | *study → studied*, *try → tried*, *carry → carried* |
| voyelle + *-y* : + *-ed* | *stay → stayed*, *enjoy → enjoyed* |
| une voyelle + une consonne, syllabe accentuée : consonne doublée | *stop → stopped*, *plan → planned*, *prefer → preferred* |
| britannique : *-l* doublé | *travel → travelled*, *cancel → cancelled* (américain : *traveled*, *canceled*) |

## Prononcer le *-ed*

C'est une erreur très fréquente chez les francophones : on ne prononce **pas** « èd » à chaque fois. Il y a trois sons.

| Son | Quand ? | Exemples |
|---|---|---|
| « t » | après un son sourd : p, k, s, f, sh, ch | *stopped* « stopt », *worked* « weurkt », *watched* « wotcht », *laughed* « laaft » |
| « d » | après un son sonore (voyelles, b, g, l, m, n, v, z…) | *played* « pléïd », *lived* « livd », *called* « kôld », *cleaned* « kliind » |
| « id » | après t ou d | *wanted* « wonn-tid », *visited* « vi-zi-tid », *needed* « nii-did » |

> Règle pratique : le *-ed* ne forme une syllabe en plus que si le verbe se termine par le son **t** ou **d**. *Worked* a une seule syllabe, *visited* en a trois.

## Les marqueurs de temps

| Expression | Sens | Remarque |
|---|---|---|
| *yesterday*, *yesterday morning* | hier, hier matin | mais *last night* (hier soir) |
| *last week / month / year / Monday* | la semaine dernière… | **pas** de *the* : *last week* |
| *two days ago*, *a year ago* | il y a deux jours, il y a un an | *ago* se place **après** la durée |
| *in 2020*, *in May* | en 2020, en mai | |
| *on Saturday*, *on 3 June* | samedi, le 3 juin | |
| *at 7 o'clock*, *at the weekend* | à 7 h, le week-end | |
| *when I was a child* | quand j'étais enfant | |

```text
I started this job three months ago.        J'ai commencé ce travail il y a trois mois.
We moved to Toulouse last year.             Nous avons déménagé à Toulouse l'année dernière.
```

> Piège : « la semaine dernière » se dit ***last week***, jamais *the last week* (qui signifierait « la dernière semaine », par exemple d'un séjour). Et « il y a » temporel se dit ***ago***, jamais *there is* : *ten minutes ago*.

## Un petit récit

```text
Last Saturday was a lovely day. In the morning I cleaned the flat and I called my sister.
In the afternoon we walked along the river and we stopped at a café. The weather was
warm and there were a lot of people outside. In the evening I watched a film and I
cooked pasta. I was tired, but happy.
```

« Samedi dernier a été une très belle journée. Le matin, j'ai fait le ménage dans l'appartement et j'ai appelé ma sœur. L'après-midi, nous nous sommes promenées le long de la rivière et nous nous sommes arrêtées dans un café. Il faisait doux et il y avait beaucoup de monde dehors. Le soir, j'ai regardé un film et j'ai fait des pâtes. J'étais fatiguée, mais contente. »

## À retenir

- Prétérit = action terminée dans le passé ; il traduit souvent le passé composé **et** l'imparfait.
- *was* (I, he, she, it) / *were* (you, we, they) ; *there was / there were* = il y avait.
- Verbes réguliers : + *-ed*, même forme à toutes les personnes ; attention à l'orthographe (*studied*, *stopped*, *travelled*).
- Trois prononciations du -ed : « t », « d », « id » (seulement après t et d).
- *last week* sans *the* ; *two days ago* = il y a deux jours.

## Exercices

### Exercice 1 — was ou were ?

(a) My parents ___ in Italy last month. (b) The film ___ really good. (c) ___ you at work yesterday? (d) There ___ two messages for you. (e) I ___ (négation) hungry.

```solution-text
(a) were
(b) was
(c) Were
(d) were   → « two messages » est pluriel
(e) wasn't
```

### Exercice 2 — Mettez au prétérit

(a) We (stay) in a small hotel. (b) She (study) English at university. (c) They (plan) a party. (d) I (travel) by train. (e) He (arrive) late.

```solution-text
(a) stayed       → voyelle + y : + ed
(b) studied      → consonne + y : ied
(c) planned      → consonne doublée
(d) travelled    → orthographe britannique (traveled en américain)
(e) arrived      → verbe en -e : + d
```

### Exercice 3 — Prononciation

Classez selon la prononciation du -ed (« t », « d » ou « id ») : *helped, wanted, opened, finished, decided, enjoyed, asked, waited*.

```solution-text
« t »  : helped, finished, asked
« d »  : opened, enjoyed
« id » : wanted, decided, waited   → verbes terminés par le son t ou d
```
"""

M2_L2 = r"""
## Les verbes irréguliers

Beaucoup de verbes très courants ne prennent pas *-ed* au prétérit : ce sont les **verbes irréguliers** (*irregular verbs*). Il faut les apprendre par cœur, mais rassurez-vous : une trentaine suffit pour la plupart des conversations de niveau A2. Comme pour les verbes réguliers, la forme est **identique à toutes les personnes**.

| Base | Prétérit | Sens | | Base | Prétérit | Sens |
|---|---|---|---|---|---|---|
| *be* | *was / were* | être | | *leave* | *left* | partir, quitter |
| *have* | *had* | avoir | | *lose* | *lost* | perdre |
| *do* | *did* | faire | | *make* | *made* | faire, fabriquer |
| *go* | *went* | aller | | *meet* | *met* | rencontrer |
| *come* | *came* | venir | | *pay* | *paid* | payer |
| *get* | *got* | obtenir, arriver | | *put* | *put* | mettre |
| *buy* | *bought* | acheter | | *read* | *read* | lire |
| *bring* | *brought* | apporter | | *say* | *said* | dire |
| *drink* | *drank* | boire | | *see* | *saw* | voir |
| *drive* | *drove* | conduire | | *sleep* | *slept* | dormir |
| *eat* | *ate* | manger | | *speak* | *spoke* | parler |
| *feel* | *felt* | (se) sentir | | *spend* | *spent* | dépenser, passer (du temps) |
| *find* | *found* | trouver | | *swim* | *swam* | nager |
| *fly* | *flew* | voler, prendre l'avion | | *take* | *took* | prendre |
| *forget* | *forgot* | oublier | | *tell* | *told* | raconter, dire à |
| *give* | *gave* | donner | | *think* | *thought* | penser |
| *know* | *knew* | savoir, connaître | | *write* | *wrote* | écrire |

Repères de prononciation :

- *bought*, *brought*, *thought* riment ensemble : « bôt », « brôt », « thôt » (le *gh* est muet) ;
- *read* au prétérit se prononce « rèd » (comme la couleur *red*), alors que la base se dit « riid » ;
- *said* se dit « sèd », *paid* « péïd » ;
- *ate* se dit « èt » ou « éït » selon les régions.

> Conseil : apprenez les verbes par **familles de sons** (*buy / bought*, *think / thought*, *bring / brought*) et faites des phrases sur votre propre vie : *Yesterday I **went** to work, I **had** lunch with Léa and I **bought** a book.*

## La négation : *didn't* + base verbale

Au prétérit, la négation se forme avec ***didn't*** (*did not*) suivi de la **base verbale**, pour tous les verbes sauf *be*.

```text
I didn't go out last night.             Je ne suis pas sorti hier soir.
She didn't like the film.               Elle n'a pas aimé le film.
We didn't have time.                    Nous n'avons pas eu le temps.
```

Le passé est déjà « porté » par *did* : le verbe principal revient donc à sa base.

| Erreur fréquente | Correct |
|---|---|
| *I didn't went.* | *I didn't **go**.* |
| *She didn't liked it.* | *She didn't **like** it.* |
| *I didn't was tired.* | *I **wasn't** tired.* (avec *be*, pas de *did*) |

## Les questions : *Did* + sujet + base verbale

```text
Did you have a good weekend?            Avez-vous passé un bon week-end ?
— Yes, I did. / No, I didn't.
Did she call you?                       Est-ce qu'elle vous a appelé ?
```

Avec un mot interrogatif, l'ordre est : **mot interrogatif + did + sujet + base verbale**.

```text
Where did you go?                       Où êtes-vous allé ?
What did you eat?                       Qu'avez-vous mangé ?
When did they arrive?                   Quand sont-ils arrivés ?
How did you get there?                  Comment y êtes-vous allé ?
Who did you meet?                       Qui avez-vous rencontré ?
How long did you stay?                  Combien de temps êtes-vous resté ?
How much did it cost?                   Combien est-ce que ça a coûté ?
```

Avec *be*, pas de *did* : on inverse simplement le sujet et *was / were* : *Where **were** you? Was it expensive?*

> Cas particulier : quand *who* ou *what* est le **sujet** de la phrase, il n'y a pas de *did* : ***Who called** you?* (Qui vous a appelé ?) mais ***Who did** you call?* (Qui avez-vous appelé ?). Au niveau A2, retenez surtout la forme avec *did*, de loin la plus fréquente.

## Raconter son week-end : un dialogue

```text
Anna:  Hi Marc! Did you have a nice weekend?
Marc:  Yes, thanks. I went to Bordeaux with some friends.
Anna:  Oh, lovely! How did you get there?
Marc:  We took the train on Friday evening. It was quick.
Anna:  What did you do there?
Marc:  On Saturday we visited the old town and we ate in a really good restaurant.
       On Sunday it rained, so we didn't do much. We went to a museum and we came back
       in the evening.
Anna:  Did you spend a lot of money?
Marc:  No, not really. The hotel wasn't expensive. What about you?
Anna:  Oh, I stayed at home. I read a book and I slept a lot!
```

Points à observer : *Did you have…?* (question), *I went*, *we took*, *we ate*, *we came back* (irréguliers), *we didn't do much* (négation avec *didn't* + base), *The hotel wasn't expensive* (*be* sans *did*), *What about you?* (Et vous ?).

## Les pièges des francophones

- **Le passé composé n'est pas le present perfect.** « Je suis allé à Londres l'an dernier » se dit *I **went** to London last year* (prétérit), car le moment est terminé et précisé. Nous verrons le *present perfect* au module 4.
- **« Faire » = *do* ou *make*.** *I did my homework* (faire une tâche), *I made a cake* (fabriquer). Au prétérit : *did / made*.
- **« Passer » du temps = *spend*.** *We spent a week in Greece* (et non *passed*).
- **Raconter = *tell*.** *She told me a story* ; avec une personne, on utilise *tell* (*He told me*), sinon *say* (*He said it was late*).

## À retenir

- Une trentaine de verbes irréguliers couvrent l'essentiel : apprenez-les en faisant des phrases.
- Négation : *didn't* + **base verbale** (*I didn't go*) ; avec *be* : *wasn't / weren't*.
- Question : (mot interrogatif) + *did* + sujet + **base verbale** (*Where did you go?*).
- Réponses courtes : *Yes, I did. / No, I didn't.*
- Le passé composé français se traduit le plus souvent par le prétérit quand le moment est passé.

## Exercices

### Exercice 1 — Prétérit des irréguliers

Complétez : (a) Yesterday I ___ (buy) a new phone. (b) We ___ (meet) our neighbours. (c) She ___ (write) a long email. (d) They ___ (fly) to Lisbon. (e) I ___ (forget) my keys.

```solution-text
(a) bought
(b) met
(c) wrote
(d) flew
(e) forgot
```

### Exercice 2 — Négation et questions

Transformez : (a) *He went to work.* → négation. (b) *You saw the match.* → question. (c) *They were at home.* → question. (d) *She paid by card.* → question avec *How*.

```solution-text
(a) He didn't go to work.
(b) Did you see the match?
(c) Were they at home?            → pas de « did » avec « be »
(d) How did she pay?
```

### Exercice 3 — Posez les questions

Voici des réponses ; écrivez les questions : (a) *I went to Scotland.* (b) *We stayed for ten days.* (c) *It cost 80 euros.* (d) *I met Paul at the station.*

```solution-text
(a) Where did you go?
(b) How long did you stay?
(c) How much did it cost?
(d) Who did you meet at the station? / Where did you meet Paul?
```
"""

M2_L3 = r"""
## *Used to* : les habitudes du passé

Pour parler d'une **habitude** ou d'une **situation** passée **qui n'existe plus**, l'anglais utilise ***used to*** + base verbale. C'est souvent l'équivalent de l'imparfait français d'habitude.

```text
I used to live in Marseille.            Avant, j'habitais à Marseille.
She used to play the violin.            Elle jouait du violon (autrefois).
We used to go camping every summer.     Nous allions camper chaque été.
There used to be a cinema here.         Il y avait un cinéma ici (avant).
```

| Forme | Exemple |
|---|---|
| affirmation | *I **used to** smoke.* |
| négation | *I **didn't use to** like vegetables.* |
| question | ***Did** you **use to** walk to school?* |

Notez : à la négation et à la question, *did* porte le passé, donc on écrit ***use to*** (sans *d*). Prononciation : « youss-tou », avec un **s** (et non « z »).

> Piège : *used to* n'existe qu'au **passé**. Pour une habitude actuelle, on utilise le présent simple avec *usually* : *I **usually** walk to work* (et non *I use to walk*).

*Used to* ou prétérit ? Le prétérit peut aussi exprimer une habitude passée (*When I was a child, I walked to school*), mais *used to* insiste sur le contraste avec aujourd'hui. Pour une action **unique**, seul le prétérit convient : *I went to Rome in 2018* (et non *I used to go*).

> Ne confondez pas avec *be used to* + -ing (« être habitué à »), que vous verrez au niveau B1 : *I'm used to getting up early.*

## Raconter dans l'ordre : les connecteurs de séquence

Un récit clair indique l'ordre des événements :

| Connecteur | Sens |
|---|---|
| *first* / *first of all* | d'abord |
| *then* | puis, ensuite |
| *after that* / *afterwards* | après ça, ensuite |
| *later* | plus tard |
| *when* | quand, lorsque |
| *finally* / *in the end* | finalement, à la fin |

```text
First, we checked in at the hotel. Then we had a quick lunch. After that, we visited
the castle. Later, it started to rain, so we went back to the hotel. In the end,
we had dinner in a small restaurant near the station.
```

« D'abord, nous nous sommes enregistrés à l'hôtel. Puis nous avons déjeuné rapidement. Après ça, nous avons visité le château. Plus tard, il a commencé à pleuvoir, alors nous sommes rentrés à l'hôtel. Finalement, nous avons dîné dans un petit restaurant près de la gare. »

Combinez-les avec les connecteurs déjà vus : *and*, *but*, *because*, *so*. Une virgule suit généralement *First*, *After that* et *In the end* en début de phrase.

> Piège : *after* est suivi d'un nom ou d'une proposition (*after lunch*, *after we arrived*). Seul, en début de phrase, dites ***After that*** ou ***Afterwards*** : *After that, we went home* (et non *After, we went home*).

## Durées et moments : *for*, *during*, *ago*, *when*

| Mot | Sens | Exemple |
|---|---|---|
| *for* + durée | pendant (combien de temps) | *We stayed there **for** two weeks.* |
| *during* + nom | pendant (quel moment) | *It rained **during** the night.* |
| durée + *ago* | il y a | *I went there three years **ago**.* |
| *when* + proposition | quand | ***When** I arrived, it was dark.* |

> Piège : « pendant deux semaines » = ***for*** two weeks, pas *during*. *During* répond à la question « quand ? » (*during the holidays*, *during the film*), *for* à « combien de temps ? ».

## Le vocabulaire du voyage

| Anglais | Français | Remarque |
|---|---|---|
| *a holiday* | des vacances | américain : *a vacation* ; *on holiday* = en vacances |
| *a trip* | un voyage, une excursion | *a business trip*, *a day trip* |
| *a journey* | un trajet, un voyage (le déplacement) | *The journey took six hours.* |
| *a flight* | un vol | |
| *luggage* | les bagages | indénombrable : *a lot of luggage* |
| *a suitcase* | une valise | |
| *to book* | réserver | *I booked a room.* |
| *to check in / out* | s'enregistrer / quitter (hôtel, aéroport) | |
| *to go sightseeing* | faire du tourisme, visiter | |
| *to go abroad* | partir à l'étranger | sans *to* : *go abroad* |
| *by train / by car / by plane* | en train / en voiture / en avion | mais *on foot* = à pied |

> Piège : *travel* est surtout un verbe (*I love travelling*). Pour « un voyage », dites ***a trip*** ou ***a journey*** : *We had a great trip* (et non *a great travel*).

## Un récit complet

```text
When I was a student, I used to spend my summers in Brittany with my cousins. We didn't
use to travel abroad because we didn't have much money. But two years ago, I went to
Ireland with a friend. First, we flew to Dublin and we spent three days there. Then we
took a bus to Galway. The journey took about three hours. The weather was terrible:
it rained every day, but the people were really friendly. In the end, we stayed for
ten days and we didn't want to come home!
```

« Quand j'étais étudiant, je passais mes étés en Bretagne avec mes cousins. Nous ne partions pas à l'étranger parce que nous n'avions pas beaucoup d'argent. Mais il y a deux ans, je suis allé en Irlande avec un ami. D'abord, nous avons pris l'avion pour Dublin et nous y avons passé trois jours. Puis nous avons pris un bus pour Galway. Le trajet a duré environ trois heures. Le temps était affreux : il a plu tous les jours, mais les gens étaient vraiment sympathiques. Finalement, nous sommes restés dix jours et nous ne voulions pas rentrer ! »

Repérez : *used to* / *didn't use to* (habitudes révolues), le prétérit pour les événements uniques, *two years ago*, *for ten days*, *First / Then / In the end*, et *but*, *because*, *so*.

## À retenir

- *used to* + base : habitude ou état passé qui n'existe plus ; *didn't use to*, *Did you use to…?*
- Pas de *use to* au présent : *I usually…*
- Séquence : *First, Then, After that, Later, In the end* ; *after* seul ne s'emploie pas en début de phrase.
- *for* + durée (pendant combien de temps), *during* + nom (à quel moment), durée + *ago*.
- *a trip* / *a journey* (nom), *travel* (verbe) ; *luggage* est indénombrable.

## Exercices

### Exercice 1 — used to

Transformez avec *used to* : (a) Avant, j'avais les cheveux longs. (b) Avant, il n'aimait pas le poisson. (c) Est-ce que vous habitiez à Paris avant ? (d) Il y avait une boulangerie ici.

```solution-text
(a) I used to have long hair.
(b) He didn't use to like fish.
(c) Did you use to live in Paris?
(d) There used to be a bakery here.
```

### Exercice 2 — for, during ou ago ?

(a) I lived in London ___ three years. (b) She called me ten minutes ___. (c) We met ___ the conference. (d) I slept ___ the flight. (e) They stayed with us ___ a week.

```solution-text
(a) for        → durée
(b) ago        → il y a
(c) during     → à quel moment (+ nom)
(d) during
(e) for
```

### Exercice 3 — Racontez un souvenir

Racontez en six à huit phrases une journée de vacances : utilisez au moins quatre verbes irréguliers, deux connecteurs de séquence, *because* ou *so*, et une expression avec *ago* ou *for*.

```solution-text
Exemple de réponse :
Last summer I went to the Alps with my family. We stayed in a small village for a week.
One day, we got up very early because we wanted to climb a mountain. First, we took
a small train. Then we walked for four hours. It was hard, but the view was amazing.
After that, we ate our sandwiches by a lake. In the end, we came back very late and
we slept for ten hours!
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices corrects], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Votre collègue vous appelle pendant que vous cuisinez. Que dites-vous ?", None,
     ["I'm cooking dinner.", "I cook dinner.", "I am cook dinner.", "I cooking dinner."], [0],
     "L'action est en cours au moment où l'on parle : présent continu, be + verbe en -ing (I'm cooking)."),
    ("single", "Quelle phrase est correcte ?", None,
     ["I'm wanting a glass of water.", "I am want a glass of water.", "I wants a glass of water.", "I want a glass of water."], [3],
     "« want » est un verbe d'état : il reste au présent simple, même pour parler de maintenant."),
    ("single", "Quelqu'un vous demande « What do you do? ». Quelle réponse convient ?", None,
     ["I'm watching TV.", "I do my homework.", "I'm a pharmacist.", "Yes, I do."], [2],
     "« What do you do? » demande votre métier. « What are you doing? » demanderait ce que vous faites en ce moment."),
    ("single", "La boulangerie est de l'autre côté de la rue, face à la banque. Comment le dire ?", None,
     ["The bakery is in front of the bank.", "The bakery is opposite the bank.", "The bakery is behind the bank.", "The bakery is between the bank."], [1],
     "« En face de » (de l'autre côté de la rue) se dit « opposite ». « In front of » signifie « devant », juste à côté de la façade."),
    ("single", "Votre appartement est au premier étage, au-dessus du rez-de-chaussée. En anglais britannique :", None,
     ["It's on the ground floor.", "It's in the first floor.", "It's on the first floor.", "It's at the floor one."], [2],
     "Au Royaume-Uni, « ground floor » = rez-de-chaussée et « first floor » = 1er étage, avec la préposition « on »."),
    ("multiple", "Quelles phrases sont correctes ?", None,
     ["We have two big bedrooms.", "There are three windows in the kitchen.", "I live in a flat modern.", "It's a quiet street."], [0, 1, 3],
     "L'adjectif est invariable et se place avant le nom (« two big bedrooms », « a quiet street ») ; « a flat modern » est donc incorrect. « There are » s'emploie devant un pluriel."),
    ("single", "Complétez : « I really enjoy ___ in the mountains. »", None,
     ["to walk", "walk", "walking", "walked"], [2],
     "« enjoy » est toujours suivi d'un verbe en -ing (ou d'un nom) : I enjoy walking."),
    ("single", "Comment dire « je joue de la guitare » ?", None,
     ["I play guitar the.", "I do the guitar.", "I go guitar.", "I play the guitar."], [3],
     "On utilise « play » pour un instrument, avec l'article « the » : I play the guitar."),
    ("single", "Complétez : « The match was cancelled ___ the rain. »", None,
     ["because", "because of", "so", "but"], [1],
     "Devant un nom seul (the rain), on utilise « because of ». « because » est suivi d'un sujet et d'un verbe : because it was raining."),
    ("true_false", "On peut dire « I've got a new work » pour annoncer qu'on a un nouvel emploi.", None,
     ["Vrai", "Faux"], [1],
     "« work » est indénombrable : on ne dit pas « a work ». Pour un emploi, on dit « a job » : I've got a new job."),
]

QUIZ_M2 = [
    ("single", "Complétez : « We ___ in Scotland last summer. »", None,
     ["was", "are", "been", "were"], [3],
     "Au prétérit, « be » devient « were » avec you, we, they, et « was » avec I, he, she, it."),
    ("single", "Comment se prononce le -ed de « worked » ?", None,
     ["« id », en deux syllabes : « weur-kid »", "« t » : « weurkt »", "« èd » : « weur-kèd »", "Il ne se prononce pas du tout."], [1],
     "Après un son sourd comme k, le -ed se prononce « t » et n'ajoute pas de syllabe. Le son « id » n'apparaît qu'après t ou d (wanted, needed)."),
    ("single", "Comment dire « la semaine dernière » ?", None,
     ["the last week", "in last week", "last week", "the week last"], [2],
     "Avec last (week, month, year), on n'utilise ni article ni préposition : last week. « The last week » signifie « la dernière semaine » d'une période."),
    ("single", "Quelle phrase est correcte ?", None,
     ["I didn't go to the party.", "I didn't went to the party.", "I don't went to the party.", "I not went to the party."], [0],
     "Après « didn't », le verbe reprend sa base verbale : I didn't go. C'est « did » qui porte le passé."),
    ("single", "Quelle question est correcte ?", None,
     ["Where you went last weekend?", "Where did you went last weekend?", "Where went you last weekend?", "Where did you go last weekend?"], [3],
     "Ordre de la question : mot interrogatif + did + sujet + base verbale : Where did you go?"),
    ("single", "Comment traduire « Il y a trois ans, j'ai habité à Londres » ?", None,
     ["There are three years, I lived in London.", "Three years ago, I lived in London.", "Ago three years, I lived in London.", "Since three years, I lived in London."], [1],
     "« Il y a » + durée passée se dit avec « ago », placé après la durée : three years ago."),
    ("multiple", "Quels prétérits sont corrects ?", None,
     ["buy → bought", "think → thought", "go → goed", "write → wrote"], [0, 1, 3],
     "« go » est irrégulier : son prétérit est « went ». Les trois autres formes sont correctes."),
    ("single", "Vous parlez d'une habitude passée qui n'existe plus : « Avant, je fumais. »", None,
     ["I use to smoke.", "I was used to smoke.", "I used smoking.", "I used to smoke."], [3],
     "« used to » + base verbale exprime une habitude passée révolue. À la négation et à la question : didn't use to, Did you use to…?"),
    ("single", "Complétez : « We stayed in Rome ___ five days. »", None,
     ["during", "since", "for", "ago"], [2],
     "Pour une durée (combien de temps ?), on utilise « for ». « during » s'emploie devant un nom de période : during the holidays."),
    ("true_false", "Pour raconter un voyage, on peut dire « It was a wonderful travel ».", None,
     ["Vrai", "Faux"], [1],
     "« travel » s'emploie surtout comme verbe. Pour « un voyage », on dit « a trip » ou « a journey » : It was a wonderful trip."),
]

MODULES = [
    {
        "position": 1,
        "title": "Mon environnement au présent",
        "description": "Réviser les deux présents, décrire son logement et son quartier, parler de son travail et de ses loisirs.",
        "status": "published",
        "lessons": [
            ("revision-presents", "Révision : présent simple et présent continu",
             "Habitudes ou action en cours, verbes d'état et pièges des francophones.", M1_L1, 45),
            ("logement-quartier", "Mon logement et mon quartier",
             "Vocabulaire du logement, étages, adjectifs et prépositions de lieu.", M1_L2, 45),
            ("travail-loisirs", "Travail, loisirs et connecteurs",
             "Parler de son métier et de ses loisirs, play / go / do, and, but, because, so.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Mon environnement au présent", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Raconter le passé",
        "description": "Le prétérit des verbes réguliers et irréguliers, la négation, les questions, used to et le récit.",
        "status": "published",
        "lessons": [
            ("preterit-reguliers", "Le prétérit : was / were et verbes réguliers",
             "Former et prononcer le prétérit, marqueurs de temps et « ago ».", M2_L1, 45),
            ("preterit-irreguliers", "Verbes irréguliers, négation et questions",
             "Les irréguliers courants, didn't + base verbale et questions avec did.", M2_L2, 45),
            ("used-to-recit", "Used to et raconter un voyage",
             "Habitudes passées, connecteurs de séquence, for / during / ago et vocabulaire du voyage.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Raconter le passé", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Comparer, quantifier, décrire",
        "description": "Comparatifs et superlatifs, dénombrables et quantifieurs, adverbes et météo.",
        "status": "published",
        "lessons": [
            ("comparatifs-superlatifs", "Comparatifs et superlatifs",
             "Comparer des villes, des logements, des moyens de transport.", _m35.M3_L1, 45),
            ("quantifieurs", "Dénombrables, indénombrables et quantifieurs",
             "some / any, much / many, a lot of, a few / a little et les courses.", _m35.M3_L2, 45),
            ("adverbes-meteo", "Les adverbes et la météo",
             "Adverbes de manière et de degré, too / enough, parler du temps qu'il fait.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Comparer, quantifier, décrire", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Projets, conseils et expériences",
        "description": "Le futur, les modaux d'obligation et de conseil, la santé et l'initiation au present perfect.",
        "status": "published",
        "lessons": [
            ("futur", "Parler de l'avenir",
             "will, be going to et présent continu pour les rendez-vous.", _m35.M4_L1, 45),
            ("modaux-sante", "Obligations, conseils et santé",
             "must, have to, should, could et le vocabulaire de la santé.", _m35.M4_L2, 45),
            ("present-perfect", "Initiation au present perfect",
             "Expériences avec ever / never, just, already et yet.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Projets, conseils et expériences", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Communiquer au quotidien",
        "description": "Écrire un message ou un e-mail simple, demander son chemin, réserver, puis mini-projet.",
        "status": "published",
        "lessons": [
            ("messages-emails", "Écrire un message ou un e-mail simple",
             "Structure, formules d'ouverture et de clôture, inviter, accepter, refuser.", _m35.M5_L1, 45),
            ("informations-reservations", "Informations, directions et réservations",
             "Questions polies, indiquer un chemin, réserver une chambre, une table, un billet.", _m35.M5_L2, 45),
            ("mini-projet-voyage", "Mini-projet : raconter un voyage et organiser le suivant",
             "Récit au passé, e-mails et dialogues pour préparer un nouveau voyage.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Communiquer au quotidien", _m35.QUIZ_M5),
    },
]
