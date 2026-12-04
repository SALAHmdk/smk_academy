"""Contenu de la formation « Anglais A1 » (SMK Academy).

Explications en français (vouvoiement), exemples en anglais britannique avec traduction.
Niveau visé : A1 du CECRL, pour des francophones grands débutants.
Blocs ```text pour les exemples et dialogues, ```solution-text pour les corrections.
`scripts/build_seed.py --content anglais_a1 --json` produit content/build/anglais-a1.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("anglais_a1_m3_m5", _Path(__file__).with_name("anglais_a1_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "anglais-a1",
    "title": "Anglais A1",
    "subtitle": "Comprendre et utiliser des expressions du quotidien.",
    "description": (
        "Faites vos premiers pas en anglais, même si vous partez de zéro : saluer, vous présenter, "
        "parler de votre famille et de votre journée, poser des questions simples, dire l'heure et la date, "
        "faire des achats et demander votre chemin. Chaque leçon explique la grammaire en français, donne "
        "des exemples traduits, des repères de prononciation et les pièges typiques des francophones. "
        "Des exercices corrigés, un quiz par module et un mini-projet final vous permettent de tenir "
        "une petite conversation complète."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Anglais",
    "cover_label": "A1",
    "level": "debutant",
    "duration_minutes": 900,
    "objectives": [
        "Se présenter et présenter quelqu'un",
        "Poser des questions simples",
        "Comprendre des phrases courantes",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": False,
    "position": 56,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas : saluer et se présenter
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue dans votre première leçon d'anglais

Cette formation correspond au niveau **A1** du CECRL (Cadre européen commun de référence pour les langues), c'est-à-dire le tout premier niveau : comprendre et utiliser des phrases simples de la vie de tous les jours, se présenter, poser des questions faciles et y répondre. Vous n'avez besoin d'aucune connaissance préalable.

Quelques repères pour toute la formation :

- **Anglais britannique.** Nous utilisons l'orthographe et le vocabulaire du Royaume-Uni : *colour* (couleur), *favourite* (préféré), *centre* (centre), *flat* (appartement), *mobile* (téléphone portable). L'anglais américain écrit *color*, *favorite*, *center* et dit *apartment*, *cell phone*. Les deux sont corrects ; l'important est de rester cohérent. Nous signalerons les différences utiles.
- **Prononciation.** Comme il n'y a pas d'audio, nous décrivons les sons avec des repères en français, entre guillemets : « hè-lo-ou ». Ce sont des **approximations** pour vous aider à démarrer, pas une transcription exacte.
- **Méthode.** Lisez chaque exemple **à voix haute**, plusieurs fois. Parler, même seul, est le moyen le plus rapide de progresser.

## Dire bonjour

| Anglais | Quand l'utiliser | Traduction |
|---|---|---|
| *Hello!* | à tout moment, neutre | Bonjour ! |
| *Hi!* | entre amis, collègues, familier | Salut ! |
| *Good morning.* | le matin, jusqu'à midi environ | Bonjour. |
| *Good afternoon.* | l'après-midi | Bonjour. |
| *Good evening.* | le soir, en arrivant | Bonsoir. |

Prononciation : *Hello* se dit à peu près « hè-lo-ou », avec un **h soufflé** au début, comme si vous faisiez de la buée sur une vitre. *Hi* se dit « haï ».

> Piège : *Good night* ne sert **pas** à dire bonsoir. Il signifie « bonne nuit » et se dit en partant, tard le soir, ou avant d'aller dormir.

## Dire au revoir

```text
Goodbye.              Au revoir.
Bye!                  Salut ! / Au revoir ! (familier)
See you later.        À plus tard.
See you tomorrow.     À demain.
Have a nice day!      Bonne journée !
```

## Demander et dire son nom

```text
— Hello! What's your name?
— My name's Léa. And you?
— I'm Tom. Nice to meet you, Léa.
— Nice to meet you too.
```

Traduction : « — Bonjour ! Comment vous appelez-vous ? — Je m'appelle Léa. Et vous ? — Je suis Tom. Enchanté, Léa. — Enchantée également. »

- *What's your name?* : littéralement « Quel est votre nom ? ». *What's* est la contraction de *What is* et se prononce « wots ».
- *My name's…* ou *I'm…* : les deux sont courants. *My name is…* (sans contraction) est un peu plus formel.
- *Nice to meet you* : « Enchanté(e) », à la **première** rencontre seulement. On répond *Nice to meet you too*.
- *first name* = prénom ; *surname* = nom de famille.

> En anglais, *you* sert à la fois pour « tu » et pour « vous ». Il n'y a pas de différence de politesse dans le pronom : la politesse passe par le ton et par des mots comme *please* et *thank you*.

## Demander des nouvelles

```text
— Hi, Tom! How are you?
— I'm fine, thanks. And you?
— Very well, thank you.
```

| Réponse | Sens |
|---|---|
| *I'm fine, thanks.* | Je vais bien, merci. |
| *Very well, thank you.* | Très bien, merci. |
| *Not bad.* | Pas mal. |
| *I'm OK.* | Ça va. |

> Piège : *How are you?* signifie « Comment allez-vous ? / Ça va ? ». C'est une question de politesse : on attend une réponse courte et positive, puis on renvoie la question avec *And you?*.

## Dire d'où l'on vient

```text
— Where are you from?
— I'm from France. I'm from Lyon.
— Oh, so you're French!
— Yes, I am.
```

Traduction : « — D'où venez-vous ? — Je viens de France. Je viens de Lyon. — Ah, donc vous êtes français(e) ! — Oui. »

| Pays | Nationalité |
|---|---|
| France | French |
| Belgium | Belgian |
| Switzerland | Swiss |
| Canada | Canadian |
| Morocco | Moroccan |
| Algeria | Algerian |
| Spain | Spanish |
| Italy | Italian |
| Germany | German |
| England / the UK | English / British |
| the USA | American |

> Piège : en anglais, les nationalités et les langues prennent **toujours une majuscule** : *I'm French*, *I speak English*. On écrit aussi *I'm French* sans article (et non *I'm a French*).

## Les mots de politesse

| Anglais | Traduction | Usage |
|---|---|---|
| *please* | s'il vous plaît | pour demander |
| *thank you* / *thanks* | merci | *thanks* est plus familier |
| *you're welcome* | de rien | pour répondre à *thank you* |
| *excuse me* | excusez-moi | pour attirer l'attention de quelqu'un |
| *sorry* | pardon, désolé(e) | pour s'excuser |
| *Sorry?* | Pardon ? | pour faire répéter |

```text
Excuse me, where's the station?     Excusez-moi, où est la gare ?
Sorry, I'm late.                    Désolé(e), je suis en retard.
Sorry? Can you repeat that, please?    Pardon ? Pouvez-vous répéter, s'il vous plaît ?
```

## Prononciation : le « h » et le « th »

Deux sons posent problème aux francophones dès la première leçon :

- **Le h** se prononce presque toujours en anglais : on souffle légèrement, comme un soupir. *hello*, *hi*, *how*, *home*. Si vous ne le prononcez pas, *how* ressemble à un autre mot.
- **Le th** n'existe pas en français. Placez le bout de la langue **entre les dents** et soufflez : *thank you*, *thanks*. Évitez « sank you » (avec un s) ou « fank you » (avec un f). Le *th* de *the*, *this* ou *they* est le même geste, mais avec la voix qui vibre.

## À retenir

- *Hello* (neutre), *Hi* (familier), *Good morning / afternoon / evening* ; *Good night* = bonne nuit.
- *What's your name? — My name's… / I'm…* puis *Nice to meet you*.
- *How are you? — I'm fine, thanks. And you?*
- *Where are you from? — I'm from France. I'm French.* : majuscule aux nationalités.
- *Excuse me* pour attirer l'attention, *sorry* pour s'excuser ou faire répéter.
- Le h se souffle ; le th se prononce la langue entre les dents.

## Exercices

### Exercice 1 — Complétez le dialogue

Complétez avec les mots qui manquent : *Hi, Sam! How ___ you? — I'm ___, thanks. And ___? — Very well. Sam, where are you ___? — I'm from Canada. I'm ___.*

```solution-text
Hi, Sam! How are you? — I'm fine, thanks. And you? — Very well.
Sam, where are you from? — I'm from Canada. I'm Canadian.
```

### Exercice 2 — Que dites-vous ?

Que dites-vous dans chaque situation ? (a) Vous rencontrez quelqu'un pour la première fois. (b) Vous voulez demander quelque chose à un passant. (c) Vous n'avez pas compris une phrase. (d) Vous quittez des amis à 23 h pour aller dormir. (e) On vous dit *thank you*.

```solution-text
(a) Nice to meet you.
(b) Excuse me, …
(c) Sorry? (Can you repeat that, please?)
(d) Good night! (ou Bye! See you tomorrow.)
(e) You're welcome.
```

### Exercice 3 — Votre première présentation

Écrivez quatre phrases : saluez, donnez votre nom, votre pays et votre ville, puis demandez le nom de votre interlocuteur.

```solution-text
Exemple de réponse :
Hello! My name's Karim. I'm from Morocco. I'm from Rabat. What's your name?
Vérifiez : majuscule à « Morocco », contraction « name's », point d'interrogation à la question.
```
"""

M1_L2 = r"""
## Les pronoms personnels sujets

Avant de construire des phrases, il faut savoir dire « je », « tu », « il »… En anglais, ce sont les **pronoms sujets** (*subject pronouns*) :

| Anglais | Français | Remarque |
|---|---|---|
| *I* | je | toujours une **majuscule**, même au milieu d'une phrase |
| *you* | tu / vous | singulier et pluriel, familier et poli |
| *he* | il | pour un homme ou un garçon |
| *she* | elle | pour une femme ou une fille |
| *it* | il / elle | pour un objet, un animal, une idée |
| *we* | nous | |
| *they* | ils / elles | pour des personnes **et** pour des choses |

```text
Tom is English. He is from Bristol.        Tom est anglais. Il est de Bristol.
Léa is French. She is from Lyon.           Léa est française. Elle est de Lyon.
The table is big. It is new.               La table est grande. Elle est neuve.
Tom and Léa are friends. They are nice.    Tom et Léa sont amis. Ils sont gentils.
```

> Piège : en français, une table est « elle » et un livre est « il ». En anglais, les objets n'ont **pas de genre** : on dit toujours *it*. *The book? It's on the table.* (Le livre ? Il est sur la table.)

## Le verbe *to be* (être) à la forme affirmative

*To be* est le verbe le plus important de l'anglais. Au présent, il a trois formes : *am*, *is*, *are*.

| Forme complète | Forme contractée | Prononciation approximative |
|---|---|---|
| I am | I'm | « aïm » |
| you are | you're | « yor » |
| he is | he's | « hiz » |
| she is | she's | « chiz » |
| it is | it's | « its » |
| we are | we're | « wir » |
| they are | they're | « zèr », avec le *th* langue entre les dents |

À l'oral et dans les messages, on utilise presque toujours les **formes contractées**. L'apostrophe remplace la lettre qui disparaît : *I am* → *I'm*.

```text
I'm a student.              Je suis étudiant(e).
You're right.               Vous avez raison.
She's a nurse.              Elle est infirmière.
It's cold today.            Il fait froid aujourd'hui.
We're from Belgium.         Nous venons de Belgique.
They're my friends.         Ce sont mes amis.
```

## *To be* là où le français dit « avoir »

C'est **le** piège classique des francophones. Pour l'âge et pour plusieurs sensations, l'anglais utilise *to be* et non *to have* :

| Français | Anglais | À ne pas dire |
|---|---|---|
| J'ai 25 ans. | *I'm 25.* / *I'm 25 years old.* | ~~I have 25 years.~~ |
| J'ai faim. | *I'm hungry.* | ~~I have hunger.~~ |
| J'ai soif. | *I'm thirsty.* | |
| J'ai froid. / J'ai chaud. | *I'm cold.* / *I'm hot.* | ~~I have cold.~~ |
| J'ai raison. / J'ai tort. | *I'm right.* / *I'm wrong.* | |
| Je suis en retard. | *I'm late.* | |
| J'ai peur. | *I'm scared.* | |

```text
— How old are you?          Quel âge avez-vous ?
— I'm 32. And you?          J'ai 32 ans. Et vous ?
```

> Retenez la question : *How old are you?* littéralement « Combien vieux êtes-vous ? ». La réponse suit la même logique : *I'm 32*.

## La forme négative

On ajoute *not* après le verbe. À l'oral, on contracte :

| Forme complète | Contraction courante | Autre contraction |
|---|---|---|
| I am not | I'm not | — |
| you are not | you aren't | you're not |
| he / she / it is not | he isn't | he's not |
| we are not | we aren't | we're not |
| they are not | they aren't | they're not |

```text
I'm not tired.              Je ne suis pas fatigué(e).
She isn't at home.          Elle n'est pas à la maison.
We aren't English.          Nous ne sommes pas anglais.
It isn't expensive.         Ce n'est pas cher.
```

> Piège : la forme *I amn't* n'existe pas. Avec *I*, on dit seulement *I'm not*.

*Aren't* se prononce à peu près « ânt » en anglais britannique (le r ne se prononce pas), *isn't* se prononce « iz-ent ».

## La forme interrogative et les réponses courtes

Pour poser une question, on **inverse** le sujet et le verbe :

```text
You are French.     →   Are you French?        Êtes-vous français(e) ?
She is a teacher.   →   Is she a teacher?      Est-elle professeure ?
They are at work.   →   Are they at work?      Sont-ils au travail ?
```

On répond rarement par *Yes* ou *No* tout seul, qui peut sembler sec. On utilise une **réponse courte** (*short answer*) qui reprend le verbe :

| Question | Oui | Non |
|---|---|---|
| *Are you French?* | *Yes, I am.* | *No, I'm not.* |
| *Is he tired?* | *Yes, he is.* | *No, he isn't.* |
| *Is it far?* | *Yes, it is.* | *No, it isn't.* |
| *Are they students?* | *Yes, they are.* | *No, they aren't.* |

> Piège : dans une réponse courte affirmative, on **ne contracte pas** : *Yes, I am.* (et non ~~Yes, I'm.~~), *Yes, she is.* (et non ~~Yes, she's.~~).

## Petit dialogue

```text
— Hi! Are you a new student?
— Yes, I am. I'm Hugo. I'm from Switzerland.
— Nice to meet you, Hugo. I'm Anna. Are you tired?
— No, I'm not. But I'm hungry!
— Me too. The café is open. It isn't expensive.
```

Traduction : « — Salut ! Tu es un nouvel étudiant ? — Oui. Je suis Hugo. Je viens de Suisse. — Enchantée, Hugo. Moi, c'est Anna. Tu es fatigué ? — Non. Mais j'ai faim ! — Moi aussi. Le café est ouvert. Ce n'est pas cher. »

## À retenir

- Pronoms : *I* (toujours en majuscule), *you*, *he*, *she*, *it* (objets, animaux), *we*, *they*.
- *To be* : *I am*, *you / we / they are*, *he / she / it is* ; contractions à l'oral.
- Âge, faim, soif, froid, chaud : *to be* en anglais (*I'm 25*, *I'm hungry*).
- Négation : *I'm not*, *isn't*, *aren't*.
- Question : inversion (*Are you…?*) ; réponse courte sans contraction au oui (*Yes, I am*).

## Exercices

### Exercice 1 — Choisissez am, is ou are

(a) I ___ a teacher. (b) My sister ___ 19. (c) We ___ from Algeria. (d) The bus ___ late. (e) Tom and Léa ___ at the café.

```solution-text
(a) I am (I'm) a teacher.
(b) My sister is 19.
(c) We are (We're) from Algeria.
(d) The bus is late.
(e) Tom and Léa are at the café.
```

### Exercice 2 — Traduisez

(a) J'ai 40 ans. (b) Elle a soif. (c) Nous n'avons pas froid. (d) Vous avez raison.

```solution-text
(a) I'm 40. / I'm 40 years old.
(b) She's thirsty.
(c) We aren't cold. / We're not cold.
(d) You're right.
```

### Exercice 3 — Questions et réponses courtes

Transformez en question, puis répondez selon l'indication : (a) *He is Italian.* (non) (b) *You are a student.* (oui) (c) *They are at home.* (non) (d) *It is far.* (oui)

```solution-text
(a) Is he Italian? — No, he isn't.
(b) Are you a student? — Yes, I am.
(c) Are they at home? — No, they aren't.
(d) Is it far? — Yes, it is.
```
"""

M1_L3 = r"""
## Présenter quelqu'un

Pour présenter une personne, l'anglais utilise **This is…** (« Voici… », « Je vous présente… ») :

```text
— Anna, this is my friend Sam.
— Hi, Sam. Nice to meet you.
— Nice to meet you too.
```

Traduction : « — Anna, voici mon ami Sam. — Salut, Sam. Enchantée. — Enchanté également. »

Pour présenter plusieurs personnes, on dit **These are…** : *These are my parents.* (Voici mes parents.)

> Piège : on ne dit pas ~~He is Sam~~ pour présenter quelqu'un. *This is Sam* est la formule naturelle, même si la personne est un homme ou une femme.

## Les adjectifs possessifs

| Pronom | Possessif | Français |
|---|---|---|
| I | *my* | mon, ma, mes |
| you | *your* | ton, ta, tes / votre, vos |
| he | *his* | son, sa, ses (à lui) |
| she | *her* | son, sa, ses (à elle) |
| it | *its* | son, sa, ses (objet, animal) |
| we | *our* | notre, nos |
| they | *their* | leur, leurs |

Bonne nouvelle : le possessif anglais **ne change pas** selon ce qui est possédé. *My brother*, *my sister*, *my friends* : toujours *my*.

```text
This is my sister. Her name's Inès.      Voici ma sœur. Elle s'appelle Inès.
This is my brother. His name's Yanis.    Voici mon frère. Il s'appelle Yanis.
What's your phone number?                Quel est votre numéro de téléphone ?
Our flat is small.                       Notre appartement est petit.
```

> Piège important : en anglais, *his* ou *her* dépend du **possesseur**, pas de l'objet possédé. « Paul et sa sœur » se dit *Paul and **his** sister* (la sœur de Paul, un homme). « Marie et son frère » se dit *Marie and **her** brother* (le frère de Marie, une femme).

> Autre piège : *its* (possessif, sans apostrophe) et *it's* (= *it is*) se prononcent de la même façon. *The cat is in its bed. It's very cute.* (Le chat est dans son panier. Il est très mignon.)

## Dire son métier

```text
— What's your job?
— I'm a nurse. And you?
— I'm an engineer.
```

Devant un métier, l'article **a / an** est **obligatoire** en anglais : *I'm a teacher* (et non ~~I'm teacher~~). On utilise *an* devant un son de voyelle : *an engineer*, *an architect*.

| Métier | Traduction |
|---|---|
| *a teacher* | un(e) enseignant(e) |
| *a doctor* | un médecin |
| *a nurse* | un(e) infirmier(ère) |
| *a student* | un(e) étudiant(e) |
| *a shop assistant* | un(e) vendeur(se) |
| *a cook* | un(e) cuisinier(ère) |
| *a driver* | un chauffeur |
| *an engineer* | un ingénieur |

## L'alphabet anglais

Pour épeler votre nom au téléphone, à l'hôtel ou au guichet, vous devez connaître l'alphabet. Voici une prononciation approximative de chaque lettre :

| Lettre | Son | Lettre | Son | Lettre | Son |
|---|---|---|---|---|---|
| A | « eï » | J | « djeï » | S | « èss » |
| B | « bi » | K | « keï » | T | « ti » |
| C | « si » | L | « èl » | U | « you » |
| D | « di » | M | « èm » | V | « vi » |
| E | « i » | N | « èn » | W | « dabeul-you » |
| F | « èf » | O | « o-ou » | X | « èks » |
| G | « dji » | P | « pi » | Y | « waï » |
| H | « eïtch » | Q | « kyou » | Z | « zèd » |
| I | « aï » | R | « âr » | | |

Les pièges pour un francophone :

- **E** se dit « i » et **I** se dit « aï » : ce sont les lettres qu'on confond le plus.
- **G** se dit « dji » et **J** se dit « djeï » : c'est presque l'inverse du français.
- **A** se dit « eï », pas « a ». **R** se dit « âr », sans rouler.
- **Z** se dit « zèd » au Royaume-Uni et « zi » aux États-Unis.

Pour deux lettres identiques, on dit **double** : *Anna* = « A, double N, A ».

## Épeler son nom et son adresse email

```text
— What's your surname, please?
— Moreau.
— How do you spell that?
— M-O-R-E-A-U.
— Thank you. And what's your email address?
— It's lea.moreau@exemple.fr. That's L-E-A dot M-O-R-E-A-U at exemple dot F-R.
```

Traduction : « — Quel est votre nom de famille, s'il vous plaît ? — Moreau. — Comment ça s'écrit ? — M-O-R-E-A-U. — Merci. Et quelle est votre adresse email ? — C'est lea.moreau@exemple.fr. »

| Symbole | En anglais |
|---|---|
| @ | *at* |
| . | *dot* |
| - | *dash* ou *hyphen* |
| _ | *underscore* |

## Un dialogue complet

```text
— Good morning. Are you Ms Moreau?
— Yes, I am. Good morning.
— I'm Mr Davies. Welcome to the school. This is Priya. She's your teacher.
— Hello, Priya. Nice to meet you.
— Nice to meet you too, Léa. And this is Daniel. He's a student here. His family is from Spain.
— Hi, Daniel!
```

Traduction : « — Bonjour. Vous êtes Mme Moreau ? — Oui. Bonjour. — Je suis M. Davies. Bienvenue à l'école. Voici Priya. C'est votre professeure. — Bonjour, Priya. Enchantée. — Enchantée également, Léa. Et voici Daniel. Il est étudiant ici. Sa famille vient d'Espagne. — Salut, Daniel ! »

*Mr* (« mis-teur ») = Monsieur ; *Ms* (« miz ») = Madame, sans indiquer si la femme est mariée. En anglais britannique, on les écrit sans point.

## À retenir

- *This is…* pour présenter une personne, *These are…* pour plusieurs.
- Possessifs : *my*, *your*, *his*, *her*, *its*, *our*, *their* ; *his / her* selon le possesseur.
- Métier : *I'm a / an…*, l'article est obligatoire.
- Alphabet : attention à E « i », I « aï », G « dji », J « djeï », A « eï ».
- *How do you spell that?* ; *double* pour deux lettres identiques ; *at* et *dot* dans un email.

## Exercices

### Exercice 1 — His ou her ?

Complétez : (a) This is Tom and ___ wife, Sarah. (b) This is Sarah and ___ husband, Tom. (c) Inès is with ___ brother. (d) Yanis is with ___ mother.

```solution-text
(a) his wife   → la femme de Tom (possesseur masculin)
(b) her husband → le mari de Sarah (possesseur féminin)
(c) her brother
(d) his mother
```

### Exercice 2 — Corrigez

Chaque phrase contient une erreur : (a) *I'm teacher.* (b) *She is my friend Anna* (pour présenter Anna). (c) *It's bed is small* (le lit du chien). (d) *I'm a engineer.*

```solution-text
(a) I'm a teacher.
(b) This is my friend Anna.
(c) Its bed is small.     → possessif « its », sans apostrophe
(d) I'm an engineer.      → « an » devant un son voyelle
```

### Exercice 3 — Épelez

Écrivez comment vous épelez à voix haute : (a) le prénom *Jérôme* (sans accents) (b) le nom *Ellis* (c) l'adresse *sam_g@exemple.fr*.

```solution-text
(a) J-E-R-O-M-E   → « djeï, i, âr, o-ou, èm, i »
(b) E, double L, I, S
(c) S-A-M underscore G at exemple dot F-R
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Les choses, les nombres et le temps
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Les articles *a* et *an*

*A* et *an* correspondent à « un » et « une ». Ils ne changent pas selon le genre, puisque les noms anglais n'ont pas de genre : *a bag* (un sac), *a car* (une voiture).

On choisit selon le **son** qui suit, pas selon la lettre :

| Article | Devant… | Exemples |
|---|---|---|
| *a* | un son de consonne | *a book*, *a house*, *a university* (« you-ni… ») |
| *an* | un son de voyelle | *an apple*, *an egg*, *an hour* (le h est muet) |

```text
I've got a cat and a dog.         J'ai un chat et un chien.
She's an English teacher.         Elle est professeure d'anglais.
It's an old house.                C'est une vieille maison.
```

> *A* se prononce généralement « eu », très bref, dans une phrase : *a cat* ≈ « eu kat ». On ne dit « eï » que si l'on insiste.

## L'article *the*

*The* correspond à « le », « la », « les ». Il est **invariable** : *the boy*, *the girl*, *the children*.

On l'utilise quand on parle d'une chose **précise**, déjà connue, ou unique :

```text
I've got a car. The car is red.        J'ai une voiture. La voiture est rouge.
Where's the station?                   Où est la gare ?
The sun is hot today.                  Le soleil est chaud aujourd'hui.
```

Prononciation : *the* se dit avec le *th* « vibrant », langue entre les dents, à peu près « zeu » avant une consonne (*the car*) et « zi » avant une voyelle (*the apple*).

## Pas d'article pour parler en général

Voici une grande différence avec le français. Quand on parle d'une chose **en général**, l'anglais n'utilise **pas d'article** :

| Français | Anglais | Sens |
|---|---|---|
| J'aime **les** chats. | *I like cats.* | les chats en général |
| **Le** café est bon pour moi. | *Coffee is good for me.* | le café en général |
| **Les** enfants aiment le chocolat. | *Children like chocolate.* | tous les enfants |

> Piège : *I like the cats* signifie « J'aime les chats » au sens de **ces** chats-là, des chats précis. Pour une préférence générale, dites *I like cats*.

## Le pluriel des noms

La règle générale est simple : on ajoute **-s**.

```text
a book → two books        a car → three cars        a friend → my friends
```

Quelques règles d'orthographe :

| Terminaison du nom | Pluriel | Exemples |
|---|---|---|
| -s, -ss, -sh, -ch, -x | **-es** | *bus → buses*, *class → classes*, *dish → dishes*, *watch → watches*, *box → boxes* |
| consonne + -y | **-ies** | *city → cities*, *baby → babies*, *family → families* |
| voyelle + -y | **-s** | *day → days*, *boy → boys*, *key → keys* |
| -f / -fe (souvent) | **-ves** | *knife → knives*, *wife → wives*, *shelf → shelves* |
| -o (quelques mots) | **-es** | *tomato → tomatoes*, *potato → potatoes* (mais *photo → photos*) |

Et quelques pluriels **irréguliers** très courants, à apprendre par cœur :

| Singulier | Pluriel | Traduction |
|---|---|---|
| *man* | *men* | homme(s) |
| *woman* | *women* | femme(s) |
| *child* | *children* | enfant(s) |
| *person* | *people* | personne(s), gens |
| *foot* | *feet* | pied(s) |
| *tooth* | *teeth* | dent(s) |
| *mouse* | *mice* | souris |

> Prononciation : *woman* se dit « wou-meunn », mais *women* se dit « wi-minn ». Le changement s'entend surtout dans la première syllabe.

> Piège : *people* est un **pluriel**. On dit *People are nice here* (Les gens sont gentils ici), et non ~~People is nice~~.

## Prononcer le -s du pluriel

Contrairement au français, le -s final **se prononce**. Il a trois sons possibles :

| Son | Après… | Exemples |
|---|---|---|
| « s » | p, t, k, f | *cats*, *books*, *shops* |
| « z » | la plupart des autres sons | *dogs*, *cars*, *days*, *friends* |
| « iz » (une syllabe de plus) | s, z, ch, sh, x, ge | *buses*, *boxes*, *watches*, *oranges* |

## L'adjectif : avant le nom et invariable

L'adjectif anglais se place **avant** le nom et ne prend **jamais** de -s :

```text
a red car                  une voiture rouge
two red cars               deux voitures rouges      (et non « reds cars »)
an old man                 un vieil homme
big houses                 de grandes maisons
```

Quelques couleurs (*colours*) : *red* (rouge), *blue* (bleu), *green* (vert), *yellow* (jaune), *black* (noir), *white* (blanc), *grey* (gris), *brown* (marron), *pink* (rose), *orange* (orange).

## *This*, *that*, *these*, *those*

| | Proche | Éloigné |
|---|---|---|
| Singulier | *this* (ce…ci) | *that* (ce…là) |
| Pluriel | *these* (ces…ci) | *those* (ces…là) |

```text
— What's this?                   Qu'est-ce que c'est (ici) ?
— It's a key.                    C'est une clé.
— And what are those?            Et qu'est-ce que c'est (là-bas) ?
— They're apples.                Ce sont des pommes.
This bag is blue. That bag is black.    Ce sac-ci est bleu. Ce sac-là est noir.
```

> Prononciation : *this* a un « i » **court** (« ziss ») ; *these* a un « i » **long** (« ziiiz »). Les confondre change le nombre !

## À retenir

- *a* devant un son consonne, *an* devant un son voyelle : *a university*, *an hour*.
- *the* pour une chose précise ; **pas d'article** pour une généralité (*I like cats*).
- Pluriel en -s, -es, -ies ; irréguliers : *men*, *women*, *children*, *people*, *feet*, *teeth*.
- Le -s final se prononce (« s », « z » ou « iz »).
- Adjectif avant le nom, invariable : *two red cars*.
- *this / these* (proche), *that / those* (loin).

## Exercices

### Exercice 1 — A ou an ?

(a) ___ orange (b) ___ hotel (c) ___ hour (d) ___ umbrella (e) ___ university (f) ___ egg

```solution-text
(a) an orange      (b) a hotel (h prononcé)     (c) an hour (h muet)
(d) an umbrella    (e) a university (« you »)   (f) an egg
```

### Exercice 2 — Mettez au pluriel

(a) a baby (b) a box (c) a man (d) a day (e) a knife (f) a child (g) a bus

```solution-text
(a) babies   (b) boxes   (c) men   (d) days   (e) knives   (f) children   (g) buses
```

### Exercice 3 — Traduisez

(a) J'aime les chiens. (b) Les clés sont sur la table. (c) Ces voitures-là sont vertes. (d) Les gens sont gentils.

```solution-text
(a) I like dogs.                    → généralité, pas d'article
(b) The keys are on the table.      → des clés précises
(c) Those cars are green.           → adjectif invariable
(d) People are nice.                → « people » est pluriel
```
"""

M2_L2 = r"""
## Les nombres de 0 à 20

| | | | |
|---|---|---|---|
| 0 *zero* | 1 *one* | 2 *two* | 3 *three* |
| 4 *four* | 5 *five* | 6 *six* | 7 *seven* |
| 8 *eight* | 9 *nine* | 10 *ten* | 11 *eleven* |
| 12 *twelve* | 13 *thirteen* | 14 *fourteen* | 15 *fifteen* |
| 16 *sixteen* | 17 *seventeen* | 18 *eighteen* | 19 *nineteen* |
| 20 *twenty* | | | |

Repères de prononciation : *one* se dit « wann » ; *two* « tou » ; *three* « thrii » (th langue entre les dents) ; *eight* « eït » ; *twelve* « twèlv ».

De 13 à 19, les nombres se terminent par **-teen**. Remarquez les formes un peu irrégulières : *thirteen* (et non « threeteen ») et *fifteen* (et non « fiveteen »).

## Les dizaines et les nombres composés

| | | |
|---|---|---|
| 20 *twenty* | 30 *thirty* | 40 *forty* |
| 50 *fifty* | 60 *sixty* | 70 *seventy* |
| 80 *eighty* | 90 *ninety* | 100 *a hundred* / *one hundred* |

Les dizaines se terminent par **-ty**. Attention à l'orthographe de *forty* (sans « u », contrairement à *four*).

Pour les nombres composés, on relie la dizaine et l'unité par un **trait d'union** : *twenty-one* (21), *thirty-five* (35), *ninety-nine* (99).

> Grande simplification par rapport au français : pas de « soixante-dix » ni de « quatre-vingts ». 70 = *seventy*, 80 = *eighty*, 97 = *ninety-seven*.

## Ne pas confondre *-teen* et *-ty*

*Thirteen* (13) et *thirty* (30) se ressemblent beaucoup. La différence est dans l'**accent tonique** (la syllabe que l'on prononce plus fort) :

| Nombre | Accent | Repère |
|---|---|---|
| 13 *thirteen* | sur la fin : thir-**TEEN** | « teen » long et fort |
| 30 *thirty* | sur le début : **THIR**-ty | fin courte, « ti » |
| 14 *fourteen* / 40 *forty* | four-**TEEN** / **FOR**-ty | |
| 15 *fifteen* / 50 *fifty* | fif-**TEEN** / **FIF**-ty | |

> Conseil : si vous avez un doute, demandez *Sorry, is that one-three or three-zero?* (Pardon, c'est un-trois ou trois-zéro ?)

## Au-delà de 100

```text
101    a hundred and one
250    two hundred and fifty
1,000  a thousand / one thousand
2,600  two thousand six hundred
```

- En anglais britannique, on ajoute **and** entre les centaines et le reste : *two hundred **and** fifty*. L'anglais américain l'omet souvent.
- *hundred* et *thousand* ne prennent **pas de -s** après un nombre : *three hundred* (et non ~~three hundreds~~).
- Dans les chiffres, l'anglais sépare les milliers par une **virgule** : 2,600 (le français écrit 2 600).

## Les nombres ordinaux

Les ordinaux servent pour les dates, les étages, les classements : premier, deuxième…

| | | |
|---|---|---|
| 1st *first* | 2nd *second* | 3rd *third* |
| 4th *fourth* | 5th *fifth* | 6th *sixth* |
| 7th *seventh* | 8th *eighth* | 9th *ninth* |
| 10th *tenth* | 11th *eleventh* | 12th *twelfth* |
| 20th *twentieth* | 21st *twenty-first* | 22nd *twenty-second* |
| 23rd *twenty-third* | 30th *thirtieth* | 31st *thirty-first* |

La plupart prennent **-th** ; *first*, *second*, *third* sont irréguliers, et on les retrouve dans *twenty-first*, *thirty-second*, etc. Attention à l'orthographe de *fifth*, *ninth* et *twelfth*.

```text
It's my first day.          C'est mon premier jour.
Our flat is on the third floor.    Notre appartement est au troisième étage.
```

## Dire son âge et parler de prix

```text
— How old is your son?        Quel âge a votre fils ?
— He's seven.                 Il a sept ans.

— How much is this bag?       Combien coûte ce sac ?
— It's twenty-five pounds.    Il coûte vingt-cinq livres.
```

Au Royaume-Uni, la monnaie est la **livre sterling** (*pound*, symbole £). Une livre vaut cent *pence* (abrégé *p*, prononcé « pi »).

| Écrit | Oral |
|---|---|
| £1 | *one pound* |
| £5 | *five pounds* |
| 80p | *eighty p* ou *eighty pence* |
| £3.50 | *three pounds fifty* ou *three fifty* |
| €12 | *twelve euros* |

> Remarquez : le symbole £ ou € s'écrit **avant** le nombre (£3.50), et la décimale est un **point**, pas une virgule.

## Les numéros de téléphone

On lit un numéro de téléphone **chiffre par chiffre**, avec de petites pauses entre les groupes :

- en anglais britannique, *0* se dit souvent « oh » (comme la lettre O) ;
- deux chiffres identiques qui se suivent : *double* (*double five* = 55).

```text
— What's your phone number?
— It's 07700 900418.
   (oh seven seven double oh, nine double oh, four one eight)
```

Traduction : « — Quel est votre numéro de téléphone ? — C'est le 07700 900418. »

> Ce numéro est fictif. En français, on lit souvent les numéros deux chiffres par deux chiffres (« zéro six, quarante-deux… ») ; en anglais, c'est presque toujours chiffre par chiffre.

## Les nombres dans la vie courante

```text
I live at 42 Mill Street.          J'habite au 42, Mill Street.
Take the number 8 bus.             Prenez le bus numéro 8 (« the number eight bus »).
My room is number 215.             Ma chambre porte le numéro 215 (« two one five »).
```

- Dans une adresse, le numéro se place **avant** le nom de la rue, sans virgule : *42 Mill Street* (« forty-two Mill Street »).
- Les numéros de chambre, de bus ou de vol se lisent souvent chiffre par chiffre : *room 215* = « room two one five ».

## À retenir

- 13 à 19 en *-teen*, dizaines en *-ty* ; *thirteen*, *fifteen*, *forty* : orthographe à surveiller.
- *-teen* accentué à la fin, *-ty* accentué au début.
- *two hundred and fifty* ; jamais de -s à *hundred* ou *thousand* après un nombre ; virgule pour les milliers.
- Ordinaux : *first*, *second*, *third*, puis *-th* (*fourth*, *fifth*, *twelfth*…).
- *How old…?*, *How much…?* ; £3.50 = *three pounds fifty*.
- Téléphone chiffre par chiffre, *oh* pour 0, *double* pour deux chiffres identiques.

## Exercices

### Exercice 1 — Écrivez en lettres

(a) 14 (b) 40 (c) 72 (d) 99 (e) 365 (f) 1,200

```solution-text
(a) fourteen
(b) forty
(c) seventy-two
(d) ninety-nine
(e) three hundred and sixty-five
(f) one thousand two hundred (ou a thousand two hundred)
```

### Exercice 2 — Les ordinaux

Écrivez en lettres : (a) 1st (b) 3rd (c) 5th (d) 12th (e) 21st (f) 30th

```solution-text
(a) first   (b) third   (c) fifth   (d) twelfth   (e) twenty-first   (f) thirtieth
```

### Exercice 3 — Lisez à voix haute

Écrivez comment vous lisez : (a) le prix £7.20 (b) le prix 60p (c) le numéro 01632 960455 (numéro fictif).

```solution-text
(a) seven pounds twenty (ou seven twenty)
(b) sixty p (ou sixty pence)
(c) oh one six three two, nine six oh, four double five
```
"""

M2_L3 = r"""
## Demander et dire l'heure

```text
— Excuse me, what time is it?      Excusez-moi, quelle heure est-il ?
— It's nine o'clock.               Il est neuf heures.
```

On peut aussi demander *What's the time?*. La réponse commence toujours par **It's…** (et non ~~Is…~~ ni ~~There is…~~).

## L'heure « traditionnelle »

À l'oral, on utilise souvent *past* (après) et *to* (avant) :

| Heure | En anglais | Traduction |
|---|---|---|
| 9:00 | *nine o'clock* | neuf heures |
| 9:05 | *five past nine* | neuf heures cinq |
| 9:15 | *quarter past nine* | neuf heures et quart |
| 9:30 | *half past nine* | neuf heures et demie |
| 9:40 | *twenty to ten* | dix heures moins vingt |
| 9:45 | *quarter to ten* | dix heures moins le quart |

On dit aussi *a quarter past nine*, avec *a* : les deux formes existent.

> Piège : *half past nine* = 9 h 30 (« la demie **après** neuf heures »). Avec *past*, on part de l'heure qui vient de passer ; avec *to*, on compte les minutes qui manquent avant l'heure suivante : *twenty to ten* = 9 h 40. Après la demie, on utilise *to*.

## L'heure « digitale »

On peut aussi lire les chiffres simplement, comme sur un écran :

```text
9:15  → nine fifteen
9:30  → nine thirty
9:45  → nine forty-five
7:05  → seven oh five
```

Au Royaume-Uni, dans la conversation, on compte en général sur **12 heures** :

- *a.m.* = du matin (de minuit à midi) : *7 a.m.* = 7 h ;
- *p.m.* = de l'après-midi ou du soir : *7 p.m.* = 19 h.
- *midday* ou *noon* = midi ; *midnight* = minuit.

Le système sur 24 heures existe (horaires de train, d'avion), mais on dit plus naturellement *seven p.m.* ou *seven in the evening* que « nineteen hundred ».

## Les jours de la semaine

| Anglais | Français | Prononciation approximative |
|---|---|---|
| *Monday* | lundi | « mann-deï » |
| *Tuesday* | mardi | « tiouz-deï » |
| *Wednesday* | mercredi | « wènz-deï » (le premier d ne se prononce pas) |
| *Thursday* | jeudi | « theuz-deï », th langue entre les dents |
| *Friday* | vendredi | « fraï-deï » |
| *Saturday* | samedi | « sa-teu-deï » |
| *Sunday* | dimanche | « sann-deï » |

*The weekend* = le week-end (samedi et dimanche).

> Piège : en anglais, les jours **et** les mois prennent **toujours une majuscule** : *Monday*, *May*.

## Les mois et les saisons

| | | |
|---|---|---|
| *January* — janvier | *February* — février | *March* — mars |
| *April* — avril | *May* — mai | *June* — juin |
| *July* — juillet | *August* — août | *September* — septembre |
| *October* — octobre | *November* — novembre | *December* — décembre |

Les saisons : *spring* (printemps), *summer* (été), *autumn* (automne ; en américain *fall*), *winter* (hiver). Elles s'écrivent **sans** majuscule.

## Dire la date

À l'écrit, en anglais britannique : *3 May* ou *3rd May*. À l'oral, on utilise l'**ordinal** :

```text
3 May      → the third of May
21 June    → the twenty-first of June
```

> Attention : aux États-Unis, la date s'écrit *May 3* et se dit souvent « May third ». En chiffres, 04/05 signifie 4 mai au Royaume-Uni mais 5 avril aux États-Unis. Dans un message à l'étranger, écrivez le mois en lettres.

Les années se lisent souvent par paires :

```text
1998 → nineteen ninety-eight
2026 → twenty twenty-six
2008 → two thousand and eight
```

```text
— When's your birthday?               Quand est votre anniversaire ?
— It's on the twelfth of October.     C'est le 12 octobre.
— What's the date today?              Quelle est la date aujourd'hui ?
— It's the fifth of March.            Nous sommes le 5 mars.
```

## Les prépositions de temps : *at*, *on*, *in*

| Préposition | Devant… | Exemples |
|---|---|---|
| *at* | une heure précise, certains moments | *at 8 o'clock*, *at midday*, *at night*, *at the weekend* |
| *on* | un jour, une date | *on Monday*, *on 3 May*, *on my birthday* |
| *in* | un mois, une saison, une année, une partie de la journée | *in June*, *in summer*, *in 2026*, *in the morning*, *in the evening* |

```text
The class is on Tuesday at 6 p.m.     Le cours est mardi à 18 h.
My birthday is in April.              Mon anniversaire est en avril.
I'm at home in the evening.           Je suis à la maison le soir.
```

Retenez aussi :

- **pas de préposition** devant *today* (aujourd'hui), *tomorrow* (demain), *tonight* (ce soir), *every day* (tous les jours), *this morning* (ce matin), *next week* (la semaine prochaine) ;
- *from… to…* pour une durée : *The shop is open from 9 to 6.* (Le magasin est ouvert de 9 h à 18 h.)

> Piège : on dit *on Monday* (et non ~~in Monday~~), et *on Mondays* pour « le lundi » au sens de « tous les lundis ».

## Un rendez-vous

```text
— Are you free on Friday?
— Yes, I am. What time?
— At half past seven, at the café near the station?
— OK! See you on Friday at seven thirty.
```

Traduction : « — Tu es libre vendredi ? — Oui. À quelle heure ? — À sept heures et demie, au café près de la gare ? — D'accord ! À vendredi, sept heures et demie. »

## À retenir

- *What time is it? — It's…* ; *past* (et), *to* (moins), *quarter*, *half past* (et demie).
- *a.m.* le matin, *p.m.* l'après-midi et le soir ; *midday*, *midnight*.
- Jours et mois avec majuscule ; saisons sans majuscule ; *autumn* (britannique) = *fall* (américain).
- Date à l'oral : *the third of May* ; année : *twenty twenty-six*.
- *at* + heure, *on* + jour ou date, *in* + mois, année, saison, partie de la journée.

## Exercices

### Exercice 1 — Quelle heure est-il ?

Écrivez en anglais « traditionnel » : (a) 4:00 (b) 6:15 (c) 11:30 (d) 2:45 (e) 8:50

```solution-text
(a) It's four o'clock.
(b) It's (a) quarter past six.
(c) It's half past eleven.
(d) It's (a) quarter to three.
(e) It's ten to nine.
```

### Exercice 2 — At, on ou in ?

(a) ___ Sunday (b) ___ 7 p.m. (c) ___ July (d) ___ the morning (e) ___ 14 February (f) ___ winter

```solution-text
(a) on Sunday    (b) at 7 p.m.        (c) in July
(d) in the morning   (e) on 14 February   (f) in winter
```

### Exercice 3 — Dates

Écrivez comment vous dites : (a) 1 January (b) 22 August (c) votre date d'anniversaire, dans une phrase complète.

```solution-text
(a) the first of January
(b) the twenty-second of August
(c) Exemple : My birthday is on the ninth of November.
    Vérifiez : « on » devant la date, ordinal, majuscule au mois.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices corrects], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Vous rencontrez quelqu'un pour la première fois. Que dites-vous ?", None,
     ["Good night.", "See you later.", "Nice to meet you.", "You're welcome."], [2],
     "« Nice to meet you » signifie « Enchanté(e) » et se dit à la première rencontre. « Good night » veut dire « bonne nuit »."),
    ("single", "Comment dit-on « J'ai 30 ans » ?", None,
     ["I have 30 years.", "I'm 30.", "I have 30.", "I'm 30 years."], [1],
     "Pour l'âge, l'anglais utilise « to be » : I'm 30 ou I'm 30 years old. « years » seul, sans « old », n'est pas correct."),
    ("single", "Complétez : « Tom and Léa ___ my friends. »", None,
     ["is", "am", "be", "are"], [3],
     "Tom and Léa = they, donc « are ». « is » s'emploie avec he, she, it et « am » seulement avec I."),
    ("single", "Quelle est la bonne réponse courte à « Are you French? » ?", None,
     ["Yes, I am.", "Yes, I'm.", "Yes, I is.", "Yes, you are."], [0],
     "Dans une réponse courte affirmative, on ne contracte pas : Yes, I am. On répond avec « I », puisque la question est posée à « you »."),
    ("single", "Comment présentez-vous votre amie Anna à Tom ?", None,
     ["Tom, she is Anna.", "Tom, it's Anna.", "Tom, this is Anna.", "Tom, here Anna."], [2],
     "Pour présenter une personne, on dit « This is… »."),
    ("single", "Complétez : « Marie is with ___ brother. »", None,
     ["his", "her", "its", "their"], [1],
     "Le possessif dépend du possesseur : le frère de Marie (une femme) → her brother."),
    ("single", "Quelle phrase est correcte ?", None,
     ["I'm teacher.", "I'm a teacher.", "I'm the teacher of.", "I teacher."], [1],
     "Devant un métier, l'article « a / an » est obligatoire en anglais : I'm a teacher."),
    ("multiple", "Quelles phrases sont correctes ?", None,
     ["She isn't at home.", "I amn't tired.", "We aren't English.", "They're not late."], [0, 2, 3],
     "« isn't », « aren't » et « 're not » sont des négations correctes. « I amn't » n'existe pas : on dit « I'm not »."),
    ("single", "Comment épelle-t-on à voix haute les lettres G et J ?", None,
     ["« ji » et « ji »", "« dji » et « djeï »", "« djeï » et « dji »", "« gué » et « ji »"], [1],
     "En anglais, G se dit « dji » et J se dit « djeï » : c'est presque l'inverse du français, d'où des confusions fréquentes."),
    ("true_false", "En anglais, on écrit « I'm french » avec une minuscule, comme en français.", None,
     ["Vrai", "Faux"], [1],
     "Faux : les nationalités et les langues prennent toujours une majuscule en anglais (I'm French, I speak English)."),
]

QUIZ_M2 = [
    ("single", "Complétez : « It's ___ hour. »", None,
     ["a", "an", "the a", "one an"], [1],
     "Le h de « hour » est muet : le mot commence par un son voyelle, donc « an hour »."),
    ("single", "Comment traduire « J'aime les chiens » (en général) ?", None,
     ["I like the dogs.", "I like dog.", "I like dogs.", "I like a dogs."], [2],
     "Pour une généralité, l'anglais n'utilise pas d'article : I like dogs. « the dogs » désigne des chiens précis."),
    ("multiple", "Quels pluriels sont corrects ?", None,
     ["childs", "women", "cities", "boxs"], [1, 2],
     "« women » (irrégulier) et « cities » (consonne + y → ies) sont corrects. On écrit « children » et « boxes »."),
    ("single", "Quelle phrase est correcte ?", None,
     ["Two reds cars.", "Two cars reds.", "Two red cars.", "Two car red."], [2],
     "L'adjectif se place avant le nom et reste invariable ; seul le nom prend la marque du pluriel."),
    ("single", "Comment écrit-on 40 en lettres ?", None,
     ["fourty", "forty", "fourteen", "fortee"], [1],
     "40 s'écrit « forty », sans « u », même si 4 s'écrit « four ». « fourteen » vaut 14."),
    ("single", "Sur quelle syllabe porte l'accent dans « thirteen » (13) ?", None,
     ["Sur la fin : thir-TEEN", "Sur le début : THIR-teen", "Il n'y a pas d'accent", "Sur le « th » initial"], [0],
     "Les nombres en -teen sont accentués à la fin, ceux en -ty au début (THIR-ty), ce qui permet de distinguer 13 et 30."),
    ("single", "Que signifie « It's half past seven » ?", None,
     ["Il est 6 h 30.", "Il est 7 h 15.", "Il est 7 h 30.", "Il est 7 h 45."], [2],
     "« half past seven » = la moitié après sept heures, donc 7 h 30."),
    ("single", "Complétez : « My birthday is ___ the fourth of July. »", None,
     ["in", "at", "on", "—"], [2],
     "On utilise « on » devant une date ou un jour, « in » devant un mois seul et « at » devant une heure."),
    ("multiple", "Quelles phrases sont correctes ?", None,
     ["The class is on Monday.", "I'm at home in the evening.", "See you in Friday.", "The film is at 8 p.m."], [0, 1, 3],
     "« on » + jour, « in the evening », « at » + heure. « in Friday » est incorrect : on dit « on Friday »."),
    ("true_false", "Au Royaume-Uni, on dit souvent « oh » pour le chiffre 0 dans un numéro de téléphone.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : en anglais britannique, on lit les numéros chiffre par chiffre et 0 se dit souvent « oh », comme la lettre O."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas : saluer et se présenter",
        "description": "Saluer, se présenter, le verbe « to be », les pronoms, les possessifs et l'alphabet.",
        "status": "published",
        "lessons": [
            ("saluer-se-presenter", "Saluer et se présenter",
             "Bonjour, au revoir, nom, nouvelles, nationalités et mots de politesse.", M1_L1, 45),
            ("to-be-pronoms", "Les pronoms et le verbe « to be »",
             "Pronoms sujets, « to be » affirmatif, négatif, interrogatif et réponses courtes.", M1_L2, 45),
            ("presenter-quelquun-alphabet", "Présenter quelqu'un et épeler",
             "« This is… », possessifs, métiers, alphabet et adresses email.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Saluer et se présenter", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Les choses, les nombres et le temps",
        "description": "Articles, pluriels, adjectifs, nombres, prix, heure, jours, mois et dates.",
        "status": "published",
        "lessons": [
            ("articles-pluriels", "Articles, pluriels et démonstratifs",
             "« a / an / the », pluriels réguliers et irréguliers, couleurs, « this / that ».", M2_L1, 45),
            ("les-nombres", "Les nombres, les prix et le téléphone",
             "Cardinaux, ordinaux, âge, prix en livres et numéros de téléphone.", M2_L2, 40),
            ("heure-dates", "L'heure, les jours et les dates",
             "Dire l'heure, jours, mois, saisons, dates et « at / on / in ».", M2_L3, 45),
        ],
        "quiz": ("Quiz — Les choses, les nombres et le temps", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Ma famille et mon quotidien",
        "description": "La famille, « have got », le présent simple, les questions avec do / does et la fréquence.",
        "status": "published",
        "lessons": [
            ("famille-have-got", "La famille et « have got »",
             "Membres de la famille, génitif « 's », « have got » et « have », décrire quelqu'un.", _m35.M3_L1, 45),
            ("present-simple", "Le présent simple : ma journée",
             "Affirmation, -s de la 3e personne, négation et verbes de la routine.", _m35.M3_L2, 45),
            ("questions-frequence", "Questions avec do / does et fréquence",
             "Questions fermées, réponses courtes, adverbes de fréquence et goûts.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Ma famille et mon quotidien", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Autour de moi : lieux, questions et capacités",
        "description": "La maison, « there is / there are », les prépositions de lieu, les questions en wh- et « can ».",
        "status": "published",
        "lessons": [
            ("maison-there-is", "La maison, « there is » et les prépositions de lieu",
             "Pièces, meubles, « there is / there are », « some / any » et prépositions de lieu.", _m35.M4_L1, 45),
            ("questions-wh", "Poser des questions en wh-",
             "What, where, when, who, why, how… et l'ordre des mots dans la question.", _m35.M4_L2, 45),
            ("can", "Can : capacités et demandes",
             "Dire ce que l'on sait faire, demander un service ou une permission.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Autour de moi", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "En ville et en situation",
        "description": "Le présent continu, la nourriture, les achats, les directions et un mini-projet de dialogue.",
        "status": "published",
        "lessons": [
            ("present-continu", "Le présent continu : ce qui se passe maintenant",
             "be + -ing, orthographe, questions et contraste avec le présent simple.", _m35.M5_L1, 45),
            ("courses-directions", "Au café, dans les magasins et dans la rue",
             "Nourriture, commander, demander un prix et demander son chemin.", _m35.M5_L2, 45),
            ("mini-projet-dialogue", "Mini-projet : se présenter et tenir un dialogue",
             "Fiche d'identité, présentation écrite et dialogue complet avec un voisin.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — En ville et en situation", _m35.QUIZ_M5),
    },
]
