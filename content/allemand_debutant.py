"""Contenu de la formation « Allemand pour débutants » (SMK Academy).

Explications en français, exemples en allemand standard d'Allemagne (orthographe actuelle).
Niveau visé : A1 pour francophones grands débutants.
Blocs ```text pour les exemples et dialogues, ```solution-text pour les corrections.
`scripts/build_seed.py --content allemand_debutant --json` produit content/build/allemand-debutant.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("allemand_debutant_m3_m5", _Path(__file__).with_name("allemand_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "allemand-debutant",
    "title": "Allemand pour débutants",
    "subtitle": "Les bases pour communiquer en allemand.",
    "description": (
        "Commencez l'allemand à partir de zéro : saluer, vous présenter, compter, dire l'heure, parler "
        "de votre famille et de votre journée, commander au café, faire des achats, demander votre chemin "
        "et parler de votre logement et de votre travail. Chaque leçon explique la grammaire en français "
        "(genres, cas, place du verbe), donne des exemples traduits, des repères de prononciation et les "
        "pièges typiques des francophones. Des exercices corrigés, un quiz par module et un mini-projet "
        "final vous permettent de tenir un dialogue complet au café ou en voyage."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Allemand",
    "cover_label": "DE",
    "level": "debutant",
    "duration_minutes": 900,
    "objectives": [
        "Se présenter",
        "Comprendre des phrases courantes",
        "Échanger dans des situations simples",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": False,
    "position": 62,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers contacts
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue dans votre première leçon d'allemand

Cette formation correspond au niveau **A1** du CECRL (Cadre européen commun de référence pour les langues), le tout premier niveau : comprendre et utiliser des phrases simples du quotidien, vous présenter, poser des questions faciles et y répondre. Vous n'avez besoin d'aucune connaissance préalable.

Quelques repères valables pour toute la formation :

- **Allemand standard d'Allemagne.** Nous utilisons l'allemand standard (*Hochdeutsch*) tel qu'on le parle en Allemagne. L'Autriche et la Suisse ont leurs propres mots et habitudes ; nous signalerons les différences les plus utiles.
- **Orthographe actuelle.** L'orthographe allemande a été réformée en 1996, puis ajustée en 2006. Nous écrivons donc *dass* (que), *muss* (doit) ou *Fluss* (fleuve). Dans des livres anciens, vous verrez *daß* ou *muß* : c'est l'ancienne orthographe.
- **Majuscules.** En allemand, **tous les noms communs** prennent une majuscule : *der Tag* (le jour), *die Frau* (la femme), *das Haus* (la maison). Ce n'est pas une faute de frappe !
- **Prononciation.** Comme il n'y a pas d'audio, nous décrivons les sons avec des repères en français, entre guillemets : *Guten Tag* ≈ « goû-tenn taak ». Ce sont des **approximations** pour démarrer, pas une transcription exacte.
- **Méthode.** Lisez chaque exemple **à voix haute**, plusieurs fois. Parler, même seul, est le moyen le plus rapide de progresser.

## Dire bonjour

| Allemand | Quand l'utiliser | Traduction |
|---|---|---|
| *Guten Morgen!* | le matin | Bonjour ! |
| *Guten Tag!* | dans la journée, neutre ou formel | Bonjour ! |
| *Guten Abend!* | le soir, en arrivant | Bonsoir ! |
| *Hallo!* | à tout moment, neutre ou familier, très courant | Bonjour ! / Salut ! |
| *Hi!* | entre amis, très familier | Salut ! |

Prononciation : *Guten Morgen* ≈ « goû-tenn mor-guenn » (le **g** est toujours dur, comme dans « gare ») ; *Guten Abend* ≈ « goû-tenn aa-bent » ; *Hallo* ≈ « ha-lo », avec un **h soufflé**, comme si vous faisiez de la buée sur une vitre.

Selon la région, vous entendrez aussi d'autres salutations. Il est utile de les reconnaître, même si vous ne les employez pas tout de suite :

| Salutation | Où ? |
|---|---|
| *Moin!* | dans le nord de l'Allemagne (Hambourg, Brême…), à toute heure |
| *Grüß Gott!* | en Bavière et en Autriche |
| *Servus!* | dans le sud et en Autriche, entre proches ; sert aussi à dire au revoir |
| *Grüezi!* | en Suisse alémanique |

> Conseil : *Guten Tag* et *Hallo* fonctionnent partout. Commencez par eux.

## Dire au revoir

```text
Auf Wiedersehen!       Au revoir ! (formel)
Tschüss!               Salut ! / Au revoir ! (familier, très courant)
Bis später!            À plus tard !
Bis morgen!            À demain !
Bis bald!              À bientôt !
Schönen Tag noch!      Bonne journée !
Schönes Wochenende!    Bon week-end !
Gute Nacht!            Bonne nuit !
```

Prononciation : *Auf Wiedersehen* ≈ « aof vii-da-zé-enn » ; *Tschüss* ≈ « tchuss », avec le **u** français de « tu » ; *Bis* ≈ « biss ».

- *Tschüss* s'écrit aussi *Tschüs* : les deux orthographes sont admises.
- Au téléphone, on ne dit pas *Auf Wiedersehen* (« au revoir » = « jusqu'à se revoir ») mais *Auf Wiederhören* (« jusqu'à s'entendre à nouveau »).
- À *Schönen Tag noch!*, on répond souvent *Danke, gleichfalls!* (Merci, pareillement !) ou *Danke, Ihnen auch!* (Merci, à vous aussi !).

> Piège : *Gute Nacht* ne sert **pas** à dire bonsoir. On le dit en partant tard le soir ou avant d'aller dormir. En arrivant le soir, dites *Guten Abend*.

## Tu ou vous : *du* ou *Sie* ?

L'allemand distingue, comme le français, le tutoiement et le vouvoiement :

| Pronom | Équivalent | Emploi |
|---|---|---|
| *du* | tu | une personne, relation familière |
| *ihr* | vous (pluriel familier) | plusieurs personnes que l'on tutoie |
| *Sie* | vous (politesse) | une ou plusieurs personnes que l'on vouvoie |

Le *Sie* de politesse s'écrit **toujours avec une majuscule**, même au milieu d'une phrase. C'est ce qui le distingue de *sie* (elle, ou ils/elles).

Quand utiliser *Sie* ? Avec les adultes que vous ne connaissez pas, dans les magasins, les administrations, et par défaut au travail. Quand utiliser *du* ? Avec la famille, les amis, les enfants, et souvent entre jeunes ou entre collègues dans les entreprises qui en ont l'habitude.

- Avec *Sie*, on utilise *Herr* (Monsieur) ou *Frau* (Madame) + le **nom de famille** : *Guten Tag, Herr Becker!*, *Guten Tag, Frau Schneider!*
- *Frau* s'emploie pour toutes les femmes adultes, mariées ou non. Le mot *Fräulein* (mademoiselle) est désuet : évitez-le.
- Les verbes *duzen* (tutoyer) et *siezen* (vouvoyer) sont très courants. Pour proposer le tutoiement : *Wollen wir uns duzen?* (On se tutoie ?). En général, c'est la personne la plus âgée ou la plus haut placée qui le propose.

> Conseil : dans le doute, vouvoyez. On vous proposera le *du* si c'est l'usage.

## Demander des nouvelles

Avec *Sie* (formel) :

```text
— Guten Tag, Frau Schneider! Wie geht es Ihnen?
— Danke, gut. Und Ihnen?
— Auch gut, danke.
```

Traduction : « — Bonjour, Madame Schneider ! Comment allez-vous ? — Bien, merci. Et vous ? — Bien aussi, merci. »

Avec *du* (familier) :

```text
— Hallo, Jonas! Wie geht's?
— Gut, danke. Und dir?
— Super!
```

Traduction : « — Salut, Jonas ! Ça va ? — Bien, merci. Et toi ? — Super ! »

*Wie geht's?* est la forme courte de *Wie geht es dir?* (Comment vas-tu ?). On renvoie la question avec *Und dir?* (tutoiement) ou *Und Ihnen?* (vouvoiement).

| Réponse | Sens |
|---|---|
| *Sehr gut, danke.* | Très bien, merci. |
| *Gut, danke.* | Bien, merci. |
| *Es geht.* | Comme ci, comme ça. |
| *Nicht so gut.* | Pas très bien. |

Prononciation : *Wie geht's* ≈ « vii guéts » (le **w** allemand se prononce comme un **v** français).

## Les mots de politesse

| Allemand | Traduction | Usage |
|---|---|---|
| *bitte* | s'il vous plaît | pour demander : *Ein Wasser, bitte.* |
| *danke* / *danke schön* / *vielen Dank* | merci / merci beaucoup | du plus simple au plus appuyé |
| *bitte* / *bitte schön* / *gern geschehen* | de rien / je vous en prie | pour répondre à un remerciement |
| *Entschuldigung!* | Excusez-moi ! / Pardon ! | pour attirer l'attention ou s'excuser |
| *Entschuldigen Sie!* | Excusez-moi ! | plus formel |
| *Es tut mir leid.* | Je suis désolé(e). | pour s'excuser vraiment |
| *Wie bitte?* | Pardon ? Comment ? | pour faire répéter |
| *ja* / *nein* | oui / non | |

Le petit mot *bitte* sert donc à la fois à demander (« s'il vous plaît »), à répondre à un merci (« de rien ») et à faire répéter (*Wie bitte?*). Prononciation : *bitte* ≈ « bi-te », *danke* ≈ « dann-ke », *Entschuldigung* ≈ « ènt-choul-di-goung ».

> Piège : le **e** final se prononce toujours en allemand, faiblement, comme le « e » de « le » : *danke*, *bitte*, *Name*. Ne le supprimez pas comme en français.

## Deux dialogues complets

À la réception d'un hôtel (formel) :

```text
— Guten Abend!
— Guten Abend! Ich bin Camille Martin.
— Ah, Frau Martin! Willkommen! Wie geht es Ihnen?
— Danke, gut. Und Ihnen?
— Sehr gut, danke. Hier ist Ihr Schlüssel. Zimmer 12.
— Vielen Dank!
— Bitte schön. Gute Nacht, Frau Martin!
— Gute Nacht!
```

Traduction : « — Bonsoir ! — Bonsoir ! Je suis Camille Martin. — Ah, Madame Martin ! Bienvenue ! Comment allez-vous ? — Bien, merci. Et vous ? — Très bien, merci. Voici votre clé. Chambre 12. — Merci beaucoup ! — Je vous en prie. Bonne nuit, Madame Martin ! — Bonne nuit ! »

Entre deux étudiants (familier) :

```text
— Hallo, Jonas!
— Hi, Camille! Wie geht's?
— Gut, danke. Und dir?
— Es geht. Ich bin müde.
— Oh! Bis später?
— Ja, bis später! Tschüss!
```

Traduction : « — Salut, Jonas ! — Salut, Camille ! Ça va ? — Bien, merci. Et toi ? — Comme ci, comme ça. Je suis fatigué. — Oh ! À plus tard ? — Oui, à plus tard ! Salut ! »

## À retenir

- *Guten Morgen / Guten Tag / Guten Abend* (formel), *Hallo* (partout) ; *Gute Nacht* = bonne nuit.
- *Auf Wiedersehen* (formel), *Tschüss* (familier), *Bis später / Bis morgen / Bis bald*.
- *du* pour tutoyer, *ihr* pour plusieurs personnes tutoyées, *Sie* (majuscule) pour vouvoyer ; dans le doute, *Sie*.
- *Wie geht es Ihnen?* (formel) / *Wie geht's?* (familier) → *Gut, danke. Und Ihnen? / Und dir?*
- *bitte* = s'il vous plaît, de rien ; *danke* = merci ; *Entschuldigung* = pardon ; *Wie bitte?* = pardon ?
- Tous les noms communs prennent une majuscule ; le **e** final se prononce.

## Exercices

### Exercice 1 — *du* ou *Sie* ?

Choisissez *du* ou *Sie* pour vous adresser à chaque personne : (a) votre petite sœur ; (b) la pharmacienne ; (c) un ami de votre âge ; (d) un policier ; (e) le directeur d'une entreprise lors d'un premier rendez-vous ; (f) un enfant de huit ans.

```solution-text
(a) du — famille
(b) Sie — commerce, adulte inconnue
(c) du — ami
(d) Sie — adulte inconnu, situation officielle
(e) Sie — relation professionnelle, premier contact
(f) du — on tutoie les enfants
```

### Exercice 2 — Complétez le dialogue

Complétez : *— Guten ___, Herr Wagner! Wie geht es ___? — Danke, gut. Und ___? — Auch gut, danke. … — Auf ___, Herr Wagner! — Auf Wiedersehen! Schönen Tag ___!*

```solution-text
— Guten Tag (ou Morgen / Abend), Herr Wagner! Wie geht es Ihnen?
— Danke, gut. Und Ihnen?
— Auch gut, danke. …
— Auf Wiedersehen, Herr Wagner!
— Auf Wiedersehen! Schönen Tag noch!
On vouvoie Herr Wagner : « Ihnen » et non « dir ».
```

### Exercice 3 — Que dites-vous ?

Que dites-vous dans chaque situation ? (a) Vous entrez dans une boulangerie à 8 heures du matin. (b) Vous n'avez pas compris ce que dit la vendeuse. (c) Vous bousculez quelqu'un. (d) On vous dit *Danke schön!* (e) Vous quittez des amis à 23 heures pour aller dormir. (f) Vous raccrochez le téléphone après un appel formel.

```solution-text
(a) Guten Morgen!
(b) Wie bitte?
(c) Entschuldigung! (ou Entschuldigen Sie! / Es tut mir leid.)
(d) Bitte schön! (ou Gern geschehen!)
(e) Gute Nacht! (ou Tschüss! Bis morgen!)
(f) Auf Wiederhören!
```
"""

M1_L2 = r"""
## L'allemand se lit comme il s'écrit… presque

Bonne nouvelle : l'allemand est beaucoup plus régulier que le français ou l'anglais. Une fois que vous connaissez une quinzaine de règles, vous pouvez lire à voix haute presque n'importe quel mot. Deux principes généraux :

- **Toutes les lettres se prononcent**, y compris le **e** final (*Name* ≈ « naa-me ») et la plupart des consonnes finales.
- L'**accent** tombe le plus souvent sur la **première syllabe** du mot, alors qu'en français on accentue la dernière. Nous y revenons en fin de leçon.

Rappel : les repères entre guillemets sont des **approximations** en français.

## Les voyelles et les Umlaute

Les **Umlaute** sont les voyelles surmontées de deux points : **ä, ö, ü**. Ce sont des lettres à part entière, qui changent le sens des mots.

| Lettre | Repère | Exemples |
|---|---|---|
| a | « a » | *Mann* (homme), *Name* (nom) |
| e | « é » ou « è » ; « e » faible en fin de mot | *See* (lac), *Bett* (lit), *Name* |
| i | « i » | *Kind* (enfant), *wir* (nous) |
| o | « o » | *Sohn* (fils), *kommen* (venir) |
| u | « ou » | *gut* (bien), *Mutter* (mère) |
| ä | « è » | *Käse* (fromage), *Männer* (hommes) |
| ö | « eu » | *schön* (beau), *zwölf* (douze) |
| ü | « u » français, comme dans « tu » | *fünf* (cinq), *müde* (fatigué), *Tür* (porte) |

> Piège : le **u** allemand se prononce « ou » (*gut* ≈ « goût »), et c'est le **ü** qui se prononce comme le « u » français. *Mutter* (mère) et *Mütter* (mères) sont deux mots différents.

Sans clavier allemand, on remplace parfois les Umlaute par **ae, oe, ue** : *Mueller* pour *Müller*. C'est admis dans les adresses email ou les noms de fichiers, mais dans un texte, écrivez les vraies lettres.

## Les diphtongues

Une diphtongue est une suite de deux voyelles prononcées d'un seul élan.

| Graphie | Repère | Exemples |
|---|---|---|
| ei, ai | « aï » | *drei* (trois), *mein* (mon), *Mai* (mai) |
| ie | « i » long | *vier* (quatre), *Bier* (bière), *sie* (elle) |
| eu, äu | « oï » | *neu* (nouveau), *heute* (aujourd'hui), *Häuser* (maisons) |
| au | « aou » | *Haus* (maison), *Frau* (femme), *auch* (aussi) |

> Piège : **ei** et **ie** sont faciles à confondre. *Wein* ≈ « vaïn » signifie « vin », *Wien* ≈ « viin » signifie « Vienne ». Lisez toujours la **deuxième** lettre avec attention.

## Les consonnes qui surprennent

| Graphie | Repère | Exemples |
|---|---|---|
| w | « v » | *Wasser* (eau), *wie* (comment), *Wein* |
| v | « f » (le plus souvent) | *Vater* (père), *vier*, *viel* (beaucoup) |
| z, tz | « ts » | *Zeit* (temps), *zehn* (dix), *Platz* (place) |
| j | « y » | *ja* (oui), *Juli* (juillet), *jung* (jeune) |
| s + voyelle | « z » | *Sonne* (soleil), *sieben* (sept), *Käse* |
| ss, ß | « s » | *Wasser*, *Straße* (rue), *heißen* (s'appeler) |
| sch | « ch » français | *Schule* (école), *Tisch* (table) |
| sp-, st- en début de mot | « chp », « cht » | *Sport*, *Straße*, *Stadt* (ville), *verstehen* (comprendre) |
| g | toujours dur, « gu » | *gut*, *Geld* (argent), *Gemüse* (légumes) |
| h en début de mot | soufflé | *Haus*, *heute*, *Hallo* |
| h après une voyelle | muet, allonge la voyelle | *Uhr* (heure), *Jahr* (année), *Sohn* |
| qu | « kv » | *Qualität* (qualité) |

Quelques précisions :

- Le **v** se prononce « v » dans certains mots d'origine étrangère : *Video*, *Vase*, *Klavier* (piano).
- **sp** et **st** se prononcent « chp » et « cht » au début d'un mot ou d'une partie de mot (*Bahnhofstraße*, la rue de la gare, se dit « …hof-chtraa-sse »). Ailleurs, on dit « st » : *ist*, *Fenster* (fenêtre).
- Dans quelques mots empruntés au français, le **g** garde le son français : *Garage*, *Ingenieur* (ingénieur).

## Le *ch* : deux sons à apprendre

Le **ch** allemand ne se prononce jamais comme le « ch » de « chat ». Il a deux prononciations, selon la voyelle qui précède.

**Après a, o, u, au** : un son **raclé** au fond de la gorge, proche de la *jota* espagnole, ou d'un « r » français que l'on soufflerait sans voix.

```text
acht      huit
Buch      livre
noch      encore
auch      aussi
Nacht     nuit
```

**Partout ailleurs** (après e, i, ä, ö, ü, ei, eu, après l, n, r, et dans la terminaison *-chen*) : un son **doux**, soufflé à l'avant de la bouche. Placez la langue comme pour dire « i », puis soufflez sans voix, un peu comme un chat qui feule doucement.

```text
ich        je
nicht      ne… pas
Milch      lait
München    Munich
Mädchen    fille
sprechen   parler
```

Deux cas particuliers :

- **chs** se prononce « ks » : *sechs* (six) ≈ « zèks ».
- La terminaison **-ig** se prononce comme *ich* en allemand standard : *zwanzig* (vingt) ≈ « tsvan-tsich ». Dans le sud de l'Allemagne, en Autriche et en Suisse, on entend souvent « tsvan-tsik ».

> Piège : ne dites ni « ich » avec le « ch » de « chat », ni « ik ». Entraînez-vous sur la paire *ich* / *acht* jusqu'à sentir la différence.

## Le *r* et les consonnes finales

**Le r.** En début de syllabe, il ressemble au « r » français, produit au fond de la gorge : *rot* (rouge), *Brot* (pain), *drei*. En fin de syllabe, après une voyelle, il s'affaiblit en un léger « a » : *vier* ≈ « fia », *hier* (ici) ≈ « hia », *Uhr* ≈ « oua ». La terminaison **-er** se prononce donc comme un « a » bref : *Vater* ≈ « faa-ta », *Lehrer* (professeur) ≈ « lé-ra ». Dans le sud et en Autriche, beaucoup de gens roulent le r : c'est tout aussi correct.

**Les consonnes finales s'assourdissent.** En fin de mot ou de syllabe, **b, d, g** se prononcent **p, t, k** :

```text
halb     ≈ « halp »     demi
und      ≈ « ount »     et
Tag      ≈ « taak »     jour
Abend    ≈ « aa-bent »  soir
```

Mais au pluriel, la consonne retrouve sa voix, car elle n'est plus en fin de syllabe : *Tage* (jours) ≈ « taa-gue ».

## Voyelles longues et courtes, *ß* et *ss*

La longueur des voyelles change le sens des mots. Repères simples :

- **Voyelle longue** devant une seule consonne (*Name*, *Tag*), devant un **h** muet (*Uhr*, *Sohn*), quand elle est doublée (*Tee*, *Boot*), et pour **ie**.
- **Voyelle courte** devant une consonne doublée ou plusieurs consonnes (*Bett*, *Mann*, *kommen*, *Stadt*).

Paires utiles : *Staat* (État, long) / *Stadt* (ville, court) ; *Miete* (loyer, long) / *Mitte* (milieu, court).

Cette règle explique l'emploi de **ß** (appelé *Eszett* ou « s dur ») :

| Après une voyelle longue ou une diphtongue : **ß** | Après une voyelle courte : **ss** |
|---|---|
| *Straße* (rue), *groß* (grand), *Fuß* (pied) | *Wasser* (eau), *essen* (manger), *Fluss* (fleuve) |
| *heißen* (s'appeler), *weiß* (blanc ; je sais) | *dass* (que), *muss* (doit), *Kuss* (baiser) |

- Le **ß** n'existe pas en Suisse, où l'on écrit toujours *ss* (*Strasse*).
- En majuscules, on écrit traditionnellement **SS** (*STRASSE*) ; il existe aussi une majuscule **ẞ**, plus rare.

## L'accent de mot

En allemand, une syllabe est nettement plus forte que les autres. En règle générale, c'est la **première syllabe** du radical (ici en majuscules) : *VA-ter*, *AR-bei-ten* (travailler), *SPRE-chen*, *MOR-gen*. Les mots composés sont accentués sur leur premier élément : *BAHN-hof* (gare).

Exceptions courantes :

- Les préfixes **be-, ge-, ver-, er-, ent-** ne sont jamais accentués : *be-ZAH-len* (payer), *ver-STE-hen* (comprendre), *Ge-MÜ-se*.
- Beaucoup de mots d'origine étrangère sont accentués à la fin : *Stu-DENT*, *Mu-SIK*, *Ho-TEL*, *Bü-RO*, *U-ni-ver-si-TÄT*.

## L'alphabet et l'épellation

| Lettre | Nom ≈ | Lettre | Nom ≈ | Lettre | Nom ≈ |
|---|---|---|---|---|---|
| A | a | K | ka | U | ou |
| B | bé | L | èl | V | faou |
| C | tsé | M | èm | W | vé |
| D | dé | N | èn | X | iks |
| E | é | O | o | Y | upsilonne |
| F | èf | P | pé | Z | tsètt |
| G | gué | Q | kou | Ä | è |
| H | ha | R | èr | Ö | eu |
| I | i | S | ès | Ü | u |
| J | yott | T | té | ß | ès-tsètt |

Pour épeler, on dit aussi *a Umlaut*, *o Umlaut*, *u Umlaut*, et *Doppel-* devant une lettre doublée.

```text
— Wie heißen Sie?
— Müller.
— Wie schreibt man das?
— M – U Umlaut – Doppel-L – E – R.
```

Traduction : « — Comment vous appelez-vous ? — Müller. — Comment ça s'écrit ? — M, U tréma, deux L, E, R. »

> Piège : les lettres **E** (« é ») et **I** (« i »), **J** (« yott »), **V** (« faou ») et **W** (« vé ») sont les plus souvent confondues par les francophones au téléphone.

## À retenir

- Tout se prononce, y compris le **e** final ; l'accent tombe en général sur la première syllabe.
- **u** = « ou », **ü** = « u » ; **ö** = « eu » ; **ä** = « è » ; **ei** = « aï », **ie** = « i », **eu/äu** = « oï ».
- **w** = « v », **v** = « f », **z** = « ts », **j** = « y », **sch** = « ch », **sp/st** initiaux = « chp/cht ».
- **ch** raclé après a, o, u, au (*acht*) ; doux ailleurs (*ich*) ; **-ig** final ≈ *ich*.
- **b, d, g** finaux se prononcent **p, t, k** ; le **r** final s'affaiblit en « a ».
- **ß** après une voyelle longue ou une diphtongue (*Straße*), **ss** après une voyelle courte (*dass*).

## Exercices

### Exercice 1 — Quel *ch* ?

Classez ces mots selon leur *ch* : raclé (comme *acht*) ou doux (comme *ich*) : *Buch, Milch, Nacht, Küche, auch, sprechen, Mädchen, noch, nicht, Kuchen*.

```solution-text
Raclé (après a, o, u, au) : Buch, Nacht, auch, noch, Kuchen
Doux (ailleurs) : Milch, Küche, sprechen, Mädchen, nicht
Kuchen (gâteau) : « ch » après « u » → raclé ; Küche (cuisine) : après « ü » → doux.
```

### Exercice 2 — *ß* ou *ss* ?

Complétez avec *ß* ou *ss*, en vous aidant de la longueur de la voyelle indiquée : (a) *gro_* (voyelle longue) ; (b) *e_en* (courte) ; (c) *Stra_e* (longue) ; (d) *da_* (courte) ; (e) *hei_en* (diphtongue) ; (f) *Wa_er* (courte).

```solution-text
(a) groß   (b) essen   (c) Straße   (d) dass   (e) heißen   (f) Wasser
Règle : ß après une voyelle longue ou une diphtongue, ss après une voyelle courte.
```

### Exercice 3 — Lire et épeler

1. Comment prononce-t-on approximativement *Wein*, *Wien*, *vier*, *zehn* et *Tag* ?
2. Épelez à l'allemande le nom de famille *Schröder*.

```solution-text
1. Wein ≈ « vaïn » (vin) ; Wien ≈ « viin » (Vienne) ; vier ≈ « fia » (quatre) ;
   zehn ≈ « tséén » (dix) ; Tag ≈ « taak » (jour).
2. S – C – H – R – O Umlaut – D – E – R
   ≈ « ès – tsé – ha – èr – o Umlaut – dé – é – èr »
```
"""

M1_L3 = r"""
## Se présenter en trois phrases

Voici comment quelqu'un se présente dans un cours de langue :

```text
Hallo! Ich heiße Camille Martin.
Ich komme aus Frankreich, aus Lyon.
Ich wohne jetzt in Hamburg.
```

Traduction : « Bonjour ! Je m'appelle Camille Martin. Je viens de France, de Lyon. J'habite maintenant à Hambourg. »

Les questions correspondantes :

| Formel (*Sie*) | Familier (*du*) | Sens |
|---|---|---|
| *Wie heißen Sie?* | *Wie heißt du?* | Comment vous appelez-vous ? |
| *Woher kommen Sie?* | *Woher kommst du?* | D'où venez-vous ? |
| *Wo wohnen Sie?* | *Wo wohnst du?* | Où habitez-vous ? |

On peut aussi dire *Mein Name ist Martin* (Mon nom est Martin), un peu plus formel, ou simplement *Ich bin Camille* (Je suis Camille).

> Piège : *wo* signifie « où » (lieu) et *woher* « d'où » (origine). *Wer* signifie « qui » : *Wer ist das?* (Qui est-ce ?). Ne confondez pas *wer* (qui) et *wo* (où).

## Les pronoms personnels sujets

| Allemand | Français |
|---|---|
| *ich* | je |
| *du* | tu |
| *er* / *sie* / *es* | il / elle / « il » neutre |
| *wir* | nous |
| *ihr* | vous (pluriel familier) |
| *sie* | ils, elles |
| *Sie* | vous (politesse, singulier ou pluriel) |

- *ich* ne prend pas de majuscule, sauf en début de phrase (contrairement au *I* anglais).
- *es* est le pronom **neutre**, un troisième genre que le français n'a pas. Nous le verrons au module 2.
- *sie* a trois sens : *sie* (elle), *sie* (ils/elles) et *Sie* (vous). La majuscule et la terminaison du verbe permettent de les distinguer.

## Le verbe *sein* (être)

*Sein* est irrégulier : apprenez-le par cœur.

| | *sein* |
|---|---|
| *ich* | *bin* |
| *du* | *bist* |
| *er / sie / es* | *ist* |
| *wir* | *sind* |
| *ihr* | *seid* |
| *sie / Sie* | *sind* |

```text
Ich bin Camille.               Je suis Camille.
Bist du Studentin?             Es-tu étudiante ?
Jonas ist Student.             Jonas est étudiant.
Wir sind müde.                 Nous sommes fatigués.
Seid ihr aus Berlin?           Êtes-vous (pluriel) de Berlin ?
Sind Sie Frau Schneider?       Êtes-vous Madame Schneider ?
```

> Piège : ne confondez pas *seid* (vous êtes, avec un **d**) et *seit* (depuis, avec un **t**). Ils se prononcent de la même façon.

**Le métier sans article.** Pour dire son métier avec *sein*, l'allemand n'utilise **pas d'article**, comme le français : *Ich bin Lehrerin.* (Je suis professeure.) *Er ist Koch.* (Il est cuisinier.)

La plupart des noms de métiers ont une forme féminine en **-in** :

| Masculin | Féminin | Sens |
|---|---|---|
| *der Lehrer* | *die Lehrerin* | professeur |
| *der Student* | *die Studentin* | étudiant(e) |
| *der Informatiker* | *die Informatikerin* | informaticien(ne) |
| *der Ingenieur* | *die Ingenieurin* | ingénieur(e) |
| *der Arzt* | *die Ärztin* | médecin |
| *der Koch* | *die Köchin* | cuisinier, cuisinière |

Pour demander le métier : *Was sind Sie von Beruf?* / *Was bist du von Beruf?* (Quel est votre / ton métier ?)

## Le verbe *haben* (avoir)

| | *haben* |
|---|---|
| *ich* | *habe* |
| *du* | *hast* |
| *er / sie / es* | *hat* |
| *wir* | *haben* |
| *ihr* | *habt* |
| *sie / Sie* | *haben* |

```text
Ich habe Zeit.                 J'ai le temps.
Hast du Hunger?                As-tu faim ?
Sie hat eine Schwester.        Elle a une sœur.
Wir haben Durst.               Nous avons soif.
Haben Sie eine Frage?          Avez-vous une question ?
```

Comme en français, on dit *Hunger haben* (avoir faim) et *Durst haben* (avoir soif). Mais l'**âge** se dit avec *sein* : *Ich bin 28 Jahre alt.* (J'ai 28 ans ; littéralement « je suis 28 ans vieux ».)

> Piège : ne dites jamais *Ich habe 28 Jahre*. Dites *Ich bin 28* ou *Ich bin 28 Jahre alt*.

## Les verbes réguliers : *kommen*, *wohnen*, *heißen*

La plupart des verbes allemands se terminent par **-en** à l'infinitif. On enlève **-en** pour obtenir le radical, puis on ajoute les terminaisons :

| | *kommen* (venir) | *wohnen* (habiter) | *heißen* (s'appeler) |
|---|---|---|---|
| *ich* | *komme* | *wohne* | *heiße* |
| *du* | *kommst* | *wohnst* | *heißt* |
| *er / sie / es* | *kommt* | *wohnt* | *heißt* |
| *wir* | *kommen* | *wohnen* | *heißen* |
| *ihr* | *kommt* | *wohnt* | *heißt* |
| *sie / Sie* | *kommen* | *wohnen* | *heißen* |

Les terminaisons à retenir : **-e, -st, -t, -en, -t, -en**. Avec *heißen*, le radical se termine déjà par un son « s » (**ß**) : on ajoute seulement **-t** à la 2e personne (*du heißt*, et non *du heißst*).

- *kommen aus* + pays ou ville : *Ich komme aus Frankreich.* (Je viens de France.)
- *wohnen in* + ville ou pays : *Ich wohne in Lyon.* (J'habite à Lyon.)

Le verbe *sprechen* (parler) change de voyelle à certaines personnes : *ich spreche, du sprichst, er spricht, wir sprechen, Sie sprechen*. Nous verrons ce phénomène au module 3 ; pour l'instant, retenez ces formes.

## Pays, nationalités et langues

| Pays | Il est… | Elle est… | Langue |
|---|---|---|---|
| *Frankreich* | *Franzose* | *Französin* | *Französisch* |
| *Belgien* | *Belgier* | *Belgierin* | *Französisch, Niederländisch…* |
| *die Schweiz* | *Schweizer* | *Schweizerin* | *Deutsch, Französisch…* |
| *Kanada* | *Kanadier* | *Kanadierin* | *Englisch, Französisch* |
| *Marokko* | *Marokkaner* | *Marokkanerin* | *Arabisch…* |
| *Algerien* | *Algerier* | *Algerierin* | *Arabisch…* |
| *Deutschland* | *Deutscher* | *Deutsche* | *Deutsch* |
| *Österreich* | *Österreicher* | *Österreicherin* | *Deutsch* |
| *Spanien* | *Spanier* | *Spanierin* | *Spanisch* |

```text
Ich bin Französin. Ich komme aus Frankreich.      Je suis française. Je viens de France.
Er ist Kanadier. Er kommt aus Kanada.              Il est canadien. Il vient du Canada.
Ich spreche Französisch und ein bisschen Deutsch.  Je parle français et un peu allemand.
```

- La plupart des pays s'emploient **sans article** : *aus Frankreich*, *in Deutschland*. Quelques-uns ont un article, comme *die Schweiz* : *Ich komme aus der Schweiz. Ich wohne in der Schweiz.* Retenez ces formes telles quelles ; l'explication viendra au module 5.
- Les noms de langues sont des noms : ils prennent une majuscule (*Ich spreche Deutsch*).

## Poser une question avec un mot interrogatif

Dans une question qui commence par un mot interrogatif (*wie, wo, woher, was, wer*), le **verbe conjugué vient en deuxième position**, juste après le mot interrogatif, puis le sujet :

```text
Wie      heißen    Sie?
Woher    kommst    du?
Was      sind      Sie von Beruf?
```

## Un dialogue complet

Au premier jour d'un cours d'allemand à Hambourg :

```text
— Guten Morgen! Ich heiße Anna Weber. Ich bin Ihre Lehrerin. Wie heißen Sie?
— Ich heiße Camille Martin.
— Woher kommen Sie, Frau Martin?
— Ich komme aus Frankreich, aus Lyon.
— Und wo wohnen Sie jetzt?
— Ich wohne jetzt in Hamburg.
— Was sind Sie von Beruf?
— Ich bin Informatikerin.
— Welche Sprachen sprechen Sie?
— Ich spreche Französisch, Englisch und ein bisschen Deutsch.
```

Traduction : « — Bonjour ! Je m'appelle Anna Weber. Je suis votre professeure. Comment vous appelez-vous ? — Je m'appelle Camille Martin. — D'où venez-vous, Madame Martin ? — Je viens de France, de Lyon. — Et où habitez-vous maintenant ? — J'habite maintenant à Hambourg. — Quel est votre métier ? — Je suis informaticienne. — Quelles langues parlez-vous ? — Je parle français, anglais et un peu allemand. »

## À retenir

- *Wie heißen Sie? — Ich heiße… / Woher kommen Sie? — Ich komme aus… / Wo wohnen Sie? — Ich wohne in…*
- *sein* : *bin, bist, ist, sind, seid, sind* ; *haben* : *habe, hast, hat, haben, habt, haben*.
- Verbes réguliers : terminaisons **-e, -st, -t, -en, -t, -en** (*ich komme, du kommst, er kommt…*).
- Métier sans article : *Ich bin Lehrerin* ; féminin en **-in**.
- L'âge se dit avec *sein* : *Ich bin 28 (Jahre alt)*.
- Dans une question avec *wie, wo, woher, was, wer*, le verbe est en 2e position.

## Exercices

### Exercice 1 — *sein* ou *haben* ?

Complétez avec la bonne forme de *sein* ou de *haben* : (a) *Ich ___ Camille.* (b) *___ du Hunger?* (c) *Jonas ___ 24 Jahre alt.* (d) *Wir ___ Zeit.* (e) *___ ihr aus Köln?* (f) *Frau Weber ___ Lehrerin.* (g) *___ Sie eine Frage?*

```solution-text
(a) Ich bin Camille.
(b) Hast du Hunger?
(c) Jonas ist 24 Jahre alt.     (l'âge avec « sein »)
(d) Wir haben Zeit.
(e) Seid ihr aus Köln?
(f) Frau Weber ist Lehrerin.    (métier sans article)
(g) Haben Sie eine Frage?
```

### Exercice 2 — Conjuguez

Complétez avec le verbe entre parenthèses : (a) *Woher ___ du?* (kommen) (b) *Er ___ in Wien.* (wohnen) (c) *Wie ___ du?* (heißen) (d) *Wir ___ aus Belgien.* (kommen) (e) *Paul ___ Französisch und Deutsch.* (sprechen)

```solution-text
(a) Woher kommst du?
(b) Er wohnt in Wien.
(c) Wie heißt du?             (et non « heißst »)
(d) Wir kommen aus Belgien.
(e) Paul spricht Französisch und Deutsch.
```

### Exercice 3 — Votre présentation

Écrivez cinq phrases pour vous présenter : nom, pays et ville d'origine, ville où vous habitez, métier, langues parlées. Puis écrivez les cinq questions correspondantes au vouvoiement.

```solution-text
Exemple de réponse :
Ich heiße Karim Benali. Ich komme aus Marokko, aus Rabat.
Ich wohne in Marseille. Ich bin Ingenieur.
Ich spreche Arabisch, Französisch und ein bisschen Deutsch.

Questions :
Wie heißen Sie? Woher kommen Sie? Wo wohnen Sie?
Was sind Sie von Beruf? Welche Sprachen sprechen Sie?
Vérifiez : pas d'article devant le métier, majuscule aux langues, verbe en 2e position.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Les mots, les nombres et le temps
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Trois genres : *der*, *die*, *das*

En français, un nom est masculin ou féminin. En allemand, il peut être **masculin**, **féminin** ou **neutre**, et chaque genre a son article défini :

| Genre | Article défini | Exemples |
|---|---|---|
| masculin | *der* | *der Tisch* (la table), *der Stuhl* (la chaise), *der Mann* (l'homme) |
| féminin | *die* | *die Lampe* (la lampe), *die Tür* (la porte), *die Frau* (la femme) |
| neutre | *das* | *das Buch* (le livre), *das Fenster* (la fenêtre), *das Kind* (l'enfant) |

Le genre allemand ne correspond **pas** au genre français : *die Sonne* (le soleil) est féminin, *der Mond* (la lune) est masculin, et *das Mädchen* (la jeune fille) est neutre. Pour les personnes, le genre suit souvent le sexe (*der Mann*, *die Frau*), mais pas toujours (*das Kind*, *das Mädchen*).

> Conseil : apprenez **toujours un nom avec son article**, jamais seul. Notez *der Tisch*, pas *Tisch*. Beaucoup d'apprenants utilisent trois couleurs dans leur carnet : une pour *der*, une pour *die*, une pour *das*.

## Des indices pour deviner le genre

Il n'existe pas de règle absolue, mais certaines terminaisons sont très fiables :

| Genre | Indice | Exemples |
|---|---|---|
| *die* | **-ung, -heit, -keit, -schaft, -tät, -ion** | *die Wohnung* (l'appartement), *die Gesundheit* (la santé), *die Möglichkeit* (la possibilité), *die Mannschaft* (l'équipe), *die Universität*, *die Information* |
| *die* | femmes en **-in** | *die Lehrerin*, *die Ärztin* |
| *das* | **-chen, -lein** (diminutifs) | *das Mädchen*, *das Brötchen* (le petit pain) |
| *das* | **-um** | *das Museum*, *das Zentrum* (le centre) |
| *das* | infinitif employé comme nom | *das Essen* (le repas), *das Leben* (la vie) |
| *der* | jours, mois, saisons | *der Montag*, *der Mai*, *der Sommer* |
| *der* | personnes en **-er** | *der Lehrer*, *der Bäcker* (le boulanger) |

## Les noms composés

L'allemand aime fabriquer de longs mots en collant plusieurs noms. Le mot composé s'écrit **en un seul mot**, et il prend **le genre du dernier élément** :

```text
das Haus + die Tür          → die Haustür        la porte d'entrée
die Hand + der Schuh        → der Handschuh      le gant
die Kartoffel + der Salat   → der Kartoffelsalat la salade de pommes de terre
die Bahn + der Hof          → der Bahnhof        la gare
```

Pour comprendre un mot composé, lisez-le **de droite à gauche** : *der Kartoffelsalat* est une salade (*Salat*) de pommes de terre (*Kartoffel*).

## L'article indéfini : *ein*, *eine*

| Genre | Défini | Indéfini |
|---|---|---|
| masculin | *der Tisch* | *ein Tisch* |
| féminin | *die Lampe* | *eine Lampe* |
| neutre | *das Buch* | *ein Buch* |
| pluriel | *die Bücher* | *Bücher* (pas d'article) |

L'article indéfini n'a **pas de pluriel** : là où le français dit « des livres », l'allemand dit simplement *Bücher*.

```text
Was ist das?                      Qu'est-ce que c'est ?
Das ist ein Stuhl.                C'est une chaise.
Das ist eine Tasche.              C'est un sac.
Das ist ein Handy.                C'est un téléphone portable.
Das sind Stühle.                  Ce sont des chaises.
```

Dans *Das ist… / Das sind…*, le mot *das* signifie « ce, cela » : il ne change pas, quel que soit le genre du nom qui suit.

## *Er*, *sie*, *es* pour les choses

Un pronom remplace un nom **du même genre grammatical**, même si c'est un objet :

```text
Wo ist der Schlüssel? — Er ist hier.         Où est la clé ? — Elle est ici.
Wie ist die Wohnung? — Sie ist schön.        Comment est l'appartement ? — Il est beau.
Ist das Auto neu? — Ja, es ist neu.          La voiture est-elle neuve ? — Oui, elle est neuve.
```

Attention : *der Schlüssel* (la clé) est masculin, donc on dit *er* ; *die Wohnung* est féminin, donc *sie* ; *das Auto* est neutre, donc *es*. Pensez au genre **allemand**, pas au genre français.

## Le pluriel

Bonne nouvelle : au pluriel, l'article défini est **toujours *die***, quel que soit le genre. Moins bonne nouvelle : il existe plusieurs façons de former le pluriel.

| Marque | Exemples |
|---|---|
| **-e** (parfois avec Umlaut) | *der Tag → die Tage*, *der Tisch → die Tische*, *der Stuhl → die Stühle*, *die Stadt → die Städte* |
| **-er** (avec Umlaut si possible) | *das Kind → die Kinder*, *das Buch → die Bücher*, *das Haus → die Häuser*, *der Mann → die Männer* |
| **-n / -en** | *die Frau → die Frauen*, *die Tasche → die Taschen*, *die Lampe → die Lampen* |
| **-nen** (féminins en -in) | *die Lehrerin → die Lehrerinnen*, *die Freundin → die Freundinnen* |
| **-s** | *das Auto → die Autos*, *das Hotel → die Hotels*, *das Handy → die Handys* |
| **aucune** (parfois Umlaut) | *der Lehrer → die Lehrer*, *das Zimmer → die Zimmer*, *der Apfel → die Äpfel*, *die Mutter → die Mütter* |

Quelques tendances aident à mémoriser :

- La plupart des noms **féminins** prennent **-n** ou **-en**.
- Les masculins et neutres en **-er, -el, -en** ne changent souvent pas (*der Lehrer, das Zimmer, der Kuchen*), mais peuvent prendre un Umlaut (*der Apfel → die Äpfel*).
- Le **-s** concerne surtout les mots étrangers et ceux qui finissent par une voyelle autre que **-e** (*Autos, Kinos, Hotels*).

Dans un dictionnaire, le pluriel est indiqué après le nom : *Tisch, der, -e* signifie « *der Tisch*, pluriel *die Tische* ».

> Piège : *die* peut donc être un article féminin singulier **ou** l'article pluriel. *Die Frau* = la femme ; *die Frauen* = les femmes. Regardez la forme du nom et du verbe : *Die Frau ist hier.* / *Die Frauen sind hier.*

## L'adjectif après *sein* ne s'accorde pas

Quand l'adjectif suit le verbe *sein*, il reste **invariable**, contrairement au français :

```text
Der Tisch ist neu.            La table est neuve.
Die Lampe ist neu.            La lampe est neuve.
Das Buch ist neu.             Le livre est neuf.
Die Stühle sind neu.          Les chaises sont neuves.
```

Adjectifs utiles : *neu* (neuf) / *alt* (vieux), *groß* (grand) / *klein* (petit), *teuer* (cher) / *günstig* (bon marché), *schön* (beau), *gut* (bon) / *schlecht* (mauvais). Couleurs : *rot* (rouge), *blau* (bleu), *grün* (vert), *gelb* (jaune), *schwarz* (noir), *weiß* (blanc), *grau* (gris), *braun* (marron).

## À retenir

- Trois genres : *der* (masculin), *die* (féminin), *das* (neutre) ; apprenez chaque nom avec son article.
- Indices : *-ung, -heit, -keit, -tät, -ion* → *die* ; *-chen, -lein* → *das* ; jours, mois, saisons → *der*.
- Un mot composé prend le genre de son **dernier** élément : *die Haustür*.
- *ein / eine / ein* ; pas d'article indéfini au pluriel.
- *er / sie / es* remplacent un nom selon son genre allemand, même pour les objets.
- Pluriel : article *die* pour tous ; formes variées (-e, -er, -(e)n, -s, rien) à apprendre avec le nom.

## Exercices

### Exercice 1 — Devinez l'article

Donnez l'article défini de ces noms à l'aide des indices de la leçon : *Zeitung* (journal), *Brötchen*, *Freiheit* (liberté), *Dienstag* (mardi), *Museum*, *Ärztin*, *Station*, *Kinderzimmer* (*das Kind* + *das Zimmer*), *Hausnummer* (*das Haus* + *die Nummer*).

```solution-text
die Zeitung (-ung)        das Brötchen (-chen)      die Freiheit (-heit)
der Dienstag (jour)       das Museum (-um)          die Ärztin (-in)
die Station (-ion)        das Kinderzimmer (dernier élément : das Zimmer)
die Hausnummer (dernier élément : die Nummer — le numéro de la maison)
```

### Exercice 2 — Mettez au pluriel

Mettez au pluriel, avec l'article : *der Tag, das Kind, die Frau, das Auto, der Lehrer, die Lehrerin, das Buch, der Stuhl*.

```solution-text
die Tage, die Kinder, die Frauen, die Autos,
die Lehrer, die Lehrerinnen, die Bücher, die Stühle
```

### Exercice 3 — *er*, *sie* ou *es* ?

Répondez avec le bon pronom : (a) *Wo ist die Tasche?* — ___ *ist hier.* (b) *Ist der Kaffee gut?* — *Ja,* ___ *ist sehr gut.* (c) *Wie ist das Hotel?* — ___ *ist klein, aber schön.* (d) *Wo sind die Schlüssel?* — ___ *sind im Auto.*

```solution-text
(a) Sie ist hier.             (die Tasche → sie)
(b) Ja, er ist sehr gut.      (der Kaffee → er)
(c) Es ist klein, aber schön. (das Hotel → es)
(d) Sie sind im Auto.         (pluriel → sie + sind)
```
"""

M2_L2 = r"""
## De 0 à 12

| Chiffre | Allemand | Repère | Chiffre | Allemand | Repère |
|---|---|---|---|---|---|
| 0 | *null* | « noul » | 7 | *sieben* | « zii-benn » |
| 1 | *eins* | « aïns » | 8 | *acht* | « art » (ch raclé) |
| 2 | *zwei* | « tsvaï » | 9 | *neun* | « noïn » |
| 3 | *drei* | « draï » | 10 | *zehn* | « tséén » |
| 4 | *vier* | « fia » | 11 | *elf* | « èlf » |
| 5 | *fünf* | « funf » | 12 | *zwölf* | « tsveulf » |
| 6 | *sechs* | « zèks » | | | |

> Piège : *zehn* (10) se prononce « tséén », avec un **z** = « ts ». Ne dites pas « zène ». Et *sechs* se dit « zèks » : **chs** = « ks ».

## De 13 à 19

On ajoute **-zehn** (dix) à l'unité : *dreizehn* (13), *vierzehn* (14), *fünfzehn* (15), *achtzehn* (18), *neunzehn* (19).

Deux formes perdent une partie de l'unité :

- **16** : *sechzehn* (sans le **s** de *sechs*) ;
- **17** : *siebzehn* (sans le **-en** de *sieben*).

## Les dizaines

| | | | |
|---|---|---|---|
| 20 *zwanzig* | 30 *dreißig* | 40 *vierzig* | 50 *fünfzig* |
| 60 *sechzig* | 70 *siebzig* | 80 *achtzig* | 90 *neunzig* |

- *dreißig* s'écrit avec **ß** (et non *-zig*).
- *sechzig* et *siebzig* perdent les mêmes lettres que 16 et 17.
- Pas de « soixante-dix » ni de « quatre-vingts » : 70 = *siebzig* (sept-dizaines), 80 = *achtzig*, 90 = *neunzig*. Comme en Belgique et en Suisse !

## De 21 à 99 : l'unité d'abord

C'est la grande particularité de l'allemand : on dit **l'unité, puis *und*, puis la dizaine**, le tout en un seul mot.

```text
21   einundzwanzig      « un-et-vingt »
25   fünfundzwanzig     « cinq-et-vingt »
37   siebenunddreißig   « sept-et-trente »
48   achtundvierzig     « huit-et-quarante »
99   neunundneunzig     « neuf-et-quatre-vingt-dix »
```

> Conseil : quand on vous dicte un nombre, écrivez d'abord l'**unité** en laissant une place vide à gauche, puis la dizaine. Pour *dreiundsechzig*, notez « _3 », puis « 63 ».

**eins ou ein ?** On dit *eins* quand on compte (*eins, zwei, drei*) et à la fin d'un nombre (*hunderteins*, 101). Mais devant *und*, on dit *ein* : *einundzwanzig*. Devant *Uhr* aussi : *ein Uhr* (une heure).

## Centaines, milliers, années

```text
100      (ein)hundert
200      zweihundert
365      dreihundertfünfundsechzig
1 000    (ein)tausend
2 500    zweitausendfünfhundert
1 000 000  eine Million
```

Les nombres en dessous du million s'écrivent en **un seul mot** : *dreihundertfünfundsechzig*. En pratique, on les écrit surtout en chiffres.

**Les années** jusqu'à 1999 se disent en centaines : 1989 = *neunzehnhundertneunundachtzig* (« dix-neuf cent quatre-vingt-neuf »). À partir de 2000 : 2026 = *zweitausendsechsundzwanzig*.

Pour situer un événement, on dit simplement l'année, ou *im Jahr* + l'année : *Ich bin 1995 geboren.* (Je suis né(e) en 1995.) *Im Jahr 2020 …* (En 2020 …). L'expression *in 2020*, calquée sur l'anglais, est considérée comme un anglicisme : évitez-la.

**L'écriture.** Comme en français, la virgule sert de séparateur décimal (*3,50*). Pour les milliers, on utilise un point ou une espace : *1.000* ou *1 000*.

## Dire son âge

```text
— Wie alt sind Sie?             — Quel âge avez-vous ?
— Ich bin 34 (Jahre alt).       — J'ai 34 ans.
— Wie alt ist dein Sohn?        — Quel âge a ton fils ?
— Er ist ein Jahr alt.          — Il a un an.
```

Rappel : l'âge se dit avec ***sein***, jamais avec *haben*.

## Les prix

Pour demander un prix : *Was kostet das?* ou *Wie viel kostet das?* (Combien ça coûte ?). Au pluriel : *Was kosten die Äpfel?*

```text
1,00 €     ein Euro
2,80 €     zwei Euro achtzig
0,50 €     fünfzig Cent
12,99 €    zwölf Euro neunundneunzig
```

- *Euro* ne prend pas de **-s** au pluriel : *zehn Euro*.
- On ne dit pas « virgule » : 2,80 € se dit *zwei Euro achtzig*.
- À la caisse, vous entendrez souvent *Das macht…* (Ça fait…) : *Das macht sieben Euro zwanzig.*

*Wie viel* (combien) s'écrit en deux mots. Devant un nom au pluriel, on dit *wie viele* : *Wie viele Kinder haben Sie?* (Combien d'enfants avez-vous ?)

## Téléphone et adresse

```text
— Wie ist Ihre Telefonnummer?
— Null – eins – sieben – drei, vier – fünf – sechs …
```

- Les numéros se disent chiffre par chiffre ou par paires (*dreiundvierzig*).
- Au téléphone, on dit souvent ***zwo*** au lieu de *zwei*, pour éviter la confusion avec *drei*.
- Dans une adresse, le numéro vient **après** le nom de la rue, et le code postal (cinq chiffres) **avant** la ville : *Lindenstraße 14, 12345 Musterstadt* (*Musterstadt*, « ville modèle », est le nom fictif habituel des exemples).
- *Ich wohne in der Lindenstraße 14.* (J'habite 14, rue des Tilleuls.)

## Compter et calculer

```text
Drei plus vier ist sieben.          3 + 4 = 7
Zehn minus zwei ist acht.           10 − 2 = 8
Fünf mal sechs ist dreißig.         5 × 6 = 30
Zwanzig durch vier ist fünf.        20 : 4 = 5
```

## Un dialogue à la boulangerie

```text
— Guten Morgen! Was darf es sein?
— Guten Morgen! Vier Brötchen, bitte.
— Sonst noch etwas?
— Ja, ein Stück Kuchen. Was kostet das?
— Das macht zusammen fünf Euro sechzig.
— Hier sind sechs Euro.
— Danke, und vierzig Cent zurück. Schönen Tag noch!
— Danke, gleichfalls!
```

Traduction : « — Bonjour ! Qu'est-ce que je vous sers ? — Bonjour ! Quatre petits pains, s'il vous plaît. — Autre chose ? — Oui, une part de gâteau. Combien ça coûte ? — Ça fait cinq euros soixante en tout. — Voici six euros. — Merci, et quarante centimes de monnaie. Bonne journée ! — Merci, à vous aussi ! »

*Was darf es sein?* (littéralement « Que peut-il être ? ») est la question habituelle des vendeurs : retenez-la comme une formule.

## À retenir

- 16 = *sechzehn*, 17 = *siebzehn*, 30 = *dreißig*, 60 = *sechzig*, 70 = *siebzig*.
- De 21 à 99 : unité + *und* + dizaine, en un seul mot : *fünfundzwanzig*.
- *eins* pour compter, *ein* devant *und* et devant *Uhr*.
- Années : *neunzehnhundert…* jusqu'à 1999, puis *zweitausend…* ; pas de *in* devant l'année seule.
- Prix : *Was kostet das? — Das kostet zwei Euro achtzig.* ; *Euro* sans -s.
- *zwo* au téléphone ; *wie viel* (deux mots), *wie viele* + pluriel.

## Exercices

### Exercice 1 — Écrivez en lettres

Écrivez en lettres : 13, 16, 17, 21, 34, 58, 67, 99, 101, 1989, 2026.

```solution-text
13 dreizehn                16 sechzehn               17 siebzehn
21 einundzwanzig           34 vierunddreißig         58 achtundfünfzig
67 siebenundsechzig        99 neunundneunzig         101 hunderteins (ou einhunderteins)
1989 neunzehnhundertneunundachtzig
2026 zweitausendsechsundzwanzig
```

### Exercice 2 — Quel nombre entendez-vous ?

Écrivez en chiffres : *dreiundsiebzig, fünfundvierzig, sechsundachtzig, zweiundneunzig, achtzehn, achtzig*.

```solution-text
dreiundsiebzig = 73          fünfundvierzig = 45
sechsundachtzig = 86         zweiundneunzig = 92
achtzehn = 18                achtzig = 80
Attention à la différence entre achtzehn (8 + 10 = 18) et achtzig (8 × 10 = 80).
```

### Exercice 3 — À la caisse

Lisez ces prix à voix haute, puis écrivez-les en lettres : 3,20 € ; 0,90 € ; 15,50 € ; 49,99 €. Puis écrivez la question pour demander le prix de *die Tasche* et celle pour demander le prix de *die Bananen*.

```solution-text
3,20 €  drei Euro zwanzig
0,90 €  neunzig Cent
15,50 € fünfzehn Euro fünfzig
49,99 € neunundvierzig Euro neunundneunzig

Was kostet die Tasche? (ou Wie viel kostet die Tasche?)
Was kosten die Bananen? (pluriel : kosten)
```
"""

M2_L3 = r"""
## Demander l'heure

Deux questions équivalentes :

```text
Wie spät ist es?          Quelle heure est-il ? (littéralement : « À quel point est-il tard ? »)
Wie viel Uhr ist es?      Quelle heure est-il ?
```

La réponse commence par *Es ist…* (Il est…). Il existe deux façons de dire l'heure : l'heure **officielle** (sur 24 heures) et l'heure **courante** (sur 12 heures).

## L'heure officielle

On l'entend dans les gares, à la radio, dans les horaires et les rendez-vous professionnels. On dit l'heure, puis le mot *Uhr*, puis les minutes :

```text
8:05     acht Uhr fünf
14:30    vierzehn Uhr dreißig
19:45    neunzehn Uhr fünfundvierzig
0:15     null Uhr fünfzehn
```

À l'écrit, on note *8:05 Uhr* ou *8.05 Uhr*.

## L'heure courante

À l'oral, entre amis ou en famille, on utilise *nach* (après), *vor* (avant), *Viertel* (quart) et *halb* (demi) :

| Heure | Allemand | Mot à mot |
|---|---|---|
| 3:00 | *drei (Uhr)* | trois heures |
| 3:05 | *fünf nach drei* | cinq après trois |
| 3:10 | *zehn nach drei* | dix après trois |
| 3:15 | *Viertel nach drei* | quart après trois |
| 3:20 | *zwanzig nach drei* | vingt après trois |
| 3:30 | ***halb vier*** | demi **quatre** |
| 3:40 | *zwanzig vor vier* | vingt avant quatre |
| 3:45 | *Viertel vor vier* | quart avant quatre |
| 3:50 | *zehn vor vier* | dix avant quatre |

> Piège n° 1 des francophones : ***halb vier*** signifie **3 h 30**, et non 4 h 30. L'allemand dit « à moitié vers quatre heures ». Pensez : *halb* + l'heure **suivante**.

Vous entendrez aussi *fünf vor halb vier* (3 h 25 : « cinq avant la demie de quatre ») et *fünf nach halb vier* (3 h 35). Dans certaines régions (en partie dans l'est et le sud de l'Allemagne, et en Autriche), on dit *Viertel vier* pour 3 h 15 et *drei viertel vier* pour 3 h 45 : il suffit de les reconnaître.

Pour une heure pile, on peut dire *Es ist eins* ou *Es ist ein Uhr* (et non *eins Uhr*), *Es ist zwölf* ou *Es ist Mittag* (midi), *Es ist Mitternacht* (minuit).

## À quelle heure ?

```text
— Um wie viel Uhr beginnt der Kurs?    — À quelle heure commence le cours ?
— Um neun Uhr.                          — À neuf heures.
— Wann ist das Büro offen?              — Quand le bureau est-il ouvert ?
— Von acht bis siebzehn Uhr.            — De huit à dix-sept heures.
— Wann kommst du?                       — Quand viens-tu ?
— Gegen sieben.                         — Vers sept heures.
```

- *um* + heure précise ; *von … bis …* (de … à …) ; *gegen* + heure approximative.
- *Wann?* (Quand ?) est la question générale.

> Piège : *Uhr* sert pour l'heure qu'il est (*Es ist zehn Uhr*) ; ***Stunde*** sert pour une **durée** (*Der Film dauert zwei Stunden* : le film dure deux heures). Une demi-heure se dit *eine halbe Stunde*, un quart d'heure *eine Viertelstunde*.

## Les moments de la journée

| Moment | « le … » | Habitude (« le … », chaque jour) |
|---|---|---|
| *der Morgen* (le matin) | *am Morgen* | *morgens* |
| *der Vormittag* (la matinée) | *am Vormittag* | *vormittags* |
| *der Mittag* (midi) | *am Mittag* | *mittags* |
| *der Nachmittag* (l'après-midi) | *am Nachmittag* | *nachmittags* |
| *der Abend* (le soir) | *am Abend* | *abends* |
| *die Nacht* (la nuit) | *in der Nacht* | *nachts* |

Combinés avec *heute* (aujourd'hui), *gestern* (hier) et *morgen* (demain), les noms gardent leur majuscule : *heute Morgen* (ce matin), *heute Abend* (ce soir), *gestern Abend* (hier soir), *morgen Nachmittag* (demain après-midi). Exception à retenir : *morgen früh* (demain matin).

> Piège : *morgen* (minuscule) signifie « demain » ; *der Morgen* (majuscule) signifie « le matin ». *Morgen früh* = demain matin.

## Les jours de la semaine

| Allemand | Français |
|---|---|
| *der Montag* | lundi |
| *der Dienstag* | mardi |
| *der Mittwoch* | mercredi |
| *der Donnerstag* | jeudi |
| *der Freitag* | vendredi |
| *der Samstag* | samedi (dans le nord et l'est : aussi *der Sonnabend*) |
| *der Sonntag* | dimanche |

Les jours sont **masculins**. *Am Montag* = lundi (ce lundi-là) ; *montags* = le lundi (chaque lundi). *Das Wochenende* = le week-end ; *am Wochenende* = ce week-end / le week-end.

## Les mois et les saisons

*Januar, Februar, März, April, Mai, Juni, Juli, August, September, Oktober, November, Dezember*. En Autriche, janvier se dit souvent *Jänner*.

Les saisons : *der Frühling* (le printemps), *der Sommer* (l'été), *der Herbst* (l'automne), *der Winter* (l'hiver).

Mois et saisons sont **masculins**. Prononciation : *Juni* ≈ « you-ni », *Juli* ≈ « you-li » (j = « y »), *März* ≈ « mèrts ».

## *um*, *am*, *im* : quelle préposition ?

| Préposition | Avec… | Exemples |
|---|---|---|
| *um* | une heure | *um acht Uhr*, *um halb zehn* |
| *am* | un jour, un moment de la journée, une date | *am Montag*, *am Abend*, *am 3. Mai*, *am Wochenende* |
| *im* | un mois, une saison | *im Mai*, *im Sommer* |
| *in der* | la nuit | *in der Nacht* |

```text
Am Montag um neun Uhr beginnt der Kurs.        Lundi à neuf heures commence le cours.
Im August sind wir in Berlin.                  En août, nous sommes à Berlin.
```

## Les dates

Pour les dates, on utilise les **nombres ordinaux** (premier, deuxième…). À l'écrit, on met simplement un **point** après le chiffre : *der 3. Mai* (le 3 mai).

| | | |
|---|---|---|
| 1. *der erste* | 2. *der zweite* | 3. *der dritte* |
| 4. *der vierte* | 5. *der fünfte* | 6. *der sechste* |
| 7. *der siebte* | 8. *der achte* | 10. *der zehnte* |
| 19. *der neunzehnte* | 20. *der zwanzigste* | 31. *der einunddreißigste* |

La règle : de 1 à 19, on ajoute **-te** ; à partir de 20, **-ste**. Trois formes irrégulières : *erste*, *dritte*, *siebte* (et *achte* ne prend qu'un seul **t**).

```text
— Welches Datum ist heute?           — Quelle est la date aujourd'hui ?
— Heute ist der vierte Dezember.     — Aujourd'hui, nous sommes le 4 décembre.
```

Après *am*, l'ordinal se termine par **-ten** ou **-sten** :

```text
— Wann hast du Geburtstag?             — Quand est ton anniversaire ?
— Am vierzehnten Februar.              — Le 14 février.
— Wann ist der Termin?                 — Quand est le rendez-vous ?
— Am einundzwanzigsten Juni.           — Le 21 juin.
```

Retenez ces deux moules : *Heute ist der dritte Mai.* / *Am dritten Mai …* Les terminaisons s'expliquent par les cas, que nous découvrirons peu à peu.

À l'écrit, une date complète se note jour, mois, année, séparés par des points : *04.12.2026*. En tête de lettre : *Hamburg, 4. Dezember 2026*.

## Un dialogue : fixer un rendez-vous

```text
— Hast du am Samstag Zeit?
— Am Samstag? Ja. Um wie viel Uhr?
— Um halb drei? Im Café Linde.
— Halb drei, also vierzehn Uhr dreißig. Gut, bis Samstag!
— Bis Samstag! Tschüss!
```

Traduction : « — Tu as le temps samedi ? — Samedi ? Oui. À quelle heure ? — À deux heures et demie ? Au café Linde. — Deux heures et demie, donc quatorze heures trente. D'accord, à samedi ! — À samedi ! Salut ! »

## À retenir

- *Wie spät ist es? / Wie viel Uhr ist es? — Es ist…*
- Heure officielle : *vierzehn Uhr dreißig* ; heure courante : *Viertel nach, Viertel vor*, ***halb vier* = 3 h 30**.
- *Uhr* = l'heure qu'il est ; *Stunde* = une durée.
- *um* + heure, *am* + jour / moment / date, *im* + mois / saison.
- Jours, mois et saisons sont masculins ; *morgen* = demain, *der Morgen* = le matin.
- Dates : *Heute ist der dritte Mai* ; *am dritten Mai* ; écrit *3. Mai*.

## Exercices

### Exercice 1 — L'heure courante

Écrivez ces heures en allemand courant : 7:15, 9:30, 11:45, 12:30, 6:20, 4:50.

```solution-text
7:15  Viertel nach sieben
9:30  halb zehn                 (et non « halb neun »)
11:45 Viertel vor zwölf
12:30 halb eins
6:20  zwanzig nach sechs
4:50  zehn vor fünf
```

### Exercice 2 — *um*, *am* ou *im* ?

Complétez : (a) *Der Kurs beginnt ___ acht Uhr.* (b) *___ Dienstag habe ich Zeit.* (c) *___ Juli sind wir in Wien.* (d) *Ich arbeite ___ Abend.* (e) *___ Winter ist es kalt.* (f) *Mein Geburtstag ist ___ 2. April.*

```solution-text
(a) um acht Uhr     (heure)
(b) Am Dienstag     (jour)
(c) Im Juli         (mois)
(d) am Abend        (moment de la journée)
(e) Im Winter       (saison)
(f) am 2. April     (date ; à lire : am zweiten April)
```

### Exercice 3 — Les dates

Écrivez en toutes lettres : (a) *Heute ist der 1. März.* (b) *Ich habe am 7. Oktober Geburtstag.* (c) *Der Termin ist am 23. Juni.*

```solution-text
(a) Heute ist der erste März.
(b) Ich habe am siebten Oktober Geburtstag.
(c) Der Termin ist am dreiundzwanzigsten Juni.
```
"""

# ---------------------------------------------------------------------------
# Quiz des modules 1 et 2
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Vous entrez dans une pharmacie à 15 heures. Que dites-vous ?", None,
     ["Gute Nacht!", "Guten Tag!", "Tschüss!", "Auf Wiederhören!"], [1],
     "« Guten Tag » est la salutation neutre de la journée. « Gute Nacht » signifie « bonne nuit », « Tschüss » sert à partir et « Auf Wiederhören » s'emploie au téléphone."),
    ("single", "Vous demandez à Madame Schneider, que vous vouvoyez, comment elle va. Quelle phrase est correcte ?", None,
     ["Wie geht's dir, Frau Schneider?", "Wie heißt du, Frau Schneider?", "Wie geht es Ihnen, Frau Schneider?", "Wie geht es sie, Frau Schneider?"], [2],
     "Avec « Frau » + nom de famille, on vouvoie : « Wie geht es Ihnen? ». « dir » correspond au tutoiement, et « Wie heißt du? » demande le prénom."),
    ("multiple", "Quelles formules servent à prendre congé ?", None,
     ["Auf Wiedersehen!", "Grüß Gott!", "Bis morgen!", "Tschüss!"], [0, 2, 3],
     "« Auf Wiedersehen » (formel), « Bis morgen » (à demain) et « Tschüss » (familier) servent à dire au revoir. « Grüß Gott » est une salutation d'arrivée, en Bavière et en Autriche."),
    ("single", "Comment se prononce le « w » de « Wasser » ou de « wie » ?", None,
     ["Comme un « v » français", "Comme le « w » anglais (« ou »)", "Comme un « f »", "Il ne se prononce pas"], [0],
     "En allemand, la lettre w se prononce « v » : Wasser ≈ « va-ssa », wie ≈ « vii ». C'est la lettre v qui se prononce le plus souvent « f » (vier, Vater)."),
    ("single", "Dans quel mot le « ch » se prononce-t-il raclé, au fond de la gorge, comme dans « acht » ?", None,
     ["ich", "Milch", "Buch", "Mädchen"], [2],
     "Le ch est raclé après a, o, u et au : Buch (après u). Dans ich, Milch et Mädchen, il suit i, l ou se trouve dans -chen : c'est le ch doux."),
    ("single", "Complétez : « Wie ___ du? »", None,
     ["heißst", "heißt", "heiße", "heißen"], [1],
     "La 2e personne prend normalement -st, mais le radical de heißen finit déjà par un son « s » (ß) : on ajoute seulement -t, d'où « du heißt »."),
    ("single", "Comment dites-vous « J'ai 30 ans » ?", None,
     ["Ich habe 30 Jahre.", "Ich habe 30 alt.", "Mein Alter hat 30.", "Ich bin 30 Jahre alt."], [3],
     "L'âge se dit avec le verbe sein : « Ich bin 30 Jahre alt » ou simplement « Ich bin 30 ». « Ich habe 30 Jahre » est un calque du français, incorrect en allemand."),
    ("single", "Quelle phrase est la plus naturelle pour dire « Elle est ingénieure » ?", None,
     ["Sie ist eine Ingenieurin.", "Es ist Ingenieurin.", "Sie hat Ingenieurin.", "Sie ist Ingenieurin."], [3],
     "Pour indiquer un métier avec sein, l'allemand n'emploie pas d'article : « Sie ist Ingenieurin », avec la forme féminine en -in."),
    ("true_false", "On écrit « ß » après une voyelle courte, comme dans « dass ».", None,
     ["Vrai", "Faux"], [1],
     "C'est l'inverse : ß s'écrit après une voyelle longue ou une diphtongue (Straße, heißen), et ss après une voyelle courte (dass, Wasser, muss)."),
    ("single", "Que signifie « Woher kommen Sie? » ?", None,
     ["Où habitez-vous ?", "Qui êtes-vous ?", "Quand venez-vous ?", "D'où venez-vous ?"], [3],
     "« woher » signifie « d'où » ; avec « kommen », on demande l'origine. « Où habitez-vous ? » se dit « Wo wohnen Sie? » et « Qui êtes-vous ? » « Wer sind Sie? »."),
]

QUIZ_M2 = [
    ("single", "Quel est l'article de « Zeitung » (journal) ?", None,
     ["der", "das", "die", "den"], [2],
     "Les noms en -ung sont toujours féminins : die Zeitung, die Wohnung, die Rechnung."),
    ("single", "Quel est le genre de « Haustür » (das Haus + die Tür) ?", None,
     ["Féminin : die Haustür", "Neutre : das Haustür", "Masculin : der Haustür", "Cela dépend du contexte"], [0],
     "Un nom composé prend le genre de son dernier élément. Le dernier élément est « die Tür », donc « die Haustür »."),
    ("single", "Quel est le pluriel de « das Kind » ?", None,
     ["die Kinds", "die Kinder", "die Kinde", "die Kindern"], [1],
     "« das Kind » fait « die Kinder » (pluriel en -er). Au pluriel, l'article est toujours « die »."),
    ("single", "« Wo ist der Schlüssel? » — « ___ ist hier. »", None,
     ["Sie", "Es", "Ihr", "Er"], [3],
     "« der Schlüssel » est masculin en allemand : on le remplace par « er », même si « clé » est féminin en français."),
    ("single", "Comment dit-on 47 ?", None,
     ["vierzigsieben", "siebzigvier", "siebenundvierzig", "viersiebzig"], [2],
     "De 21 à 99, on dit l'unité, puis « und », puis la dizaine, en un seul mot : sieben-und-vierzig."),
    ("single", "Votre amie vous propose de vous retrouver « um halb neun ». À quelle heure arrivez-vous ?", None,
     ["8 h 30", "9 h 30", "8 h 50", "9 h 15"], [0],
     "« halb neun » signifie « à moitié vers neuf heures », soit 8 h 30. Avec « halb », on pense toujours à l'heure suivante."),
    ("multiple", "Quelles expressions sont correctes ?", None,
     ["im Mai", "am Montag", "um acht Uhr", "im Montag"], [0, 1, 2],
     "On dit « im » + mois ou saison, « am » + jour et « um » + heure. Un jour de la semaine se construit avec « am » : « am Montag », jamais « im Montag »."),
    ("single", "Comment traduire « Le film dure deux heures » ?", None,
     ["Der Film dauert zwei Uhr.", "Der Film ist zwei Uhr.", "Der Film dauert um zwei.", "Der Film dauert zwei Stunden."], [3],
     "Une durée s'exprime avec « Stunde » (pluriel « Stunden »). « Uhr » sert uniquement à dire l'heure qu'il est : « Es ist zwei Uhr »."),
    ("true_false", "Après le verbe « sein », l'adjectif s'accorde : on dit « Die Stühle sind neue ».", None,
     ["Vrai", "Faux"], [1],
     "Après sein, l'adjectif attribut reste invariable : « Der Tisch ist neu », « Die Lampe ist neu », « Die Stühle sind neu »."),
    ("single", "Comment lit-on « am 3. Mai » ?", None,
     ["am drei Mai", "am dritten Mai", "am dritte Mai", "am dreiten Mai"], [1],
     "Le point indique un nombre ordinal. 3. = « dritte » (forme irrégulière), et après « am » l'ordinal prend -ten : « am dritten Mai »."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers contacts",
        "description": "Saluer, tutoyer ou vouvoyer, prononcer et épeler, se présenter avec « sein » et « haben ».",
        "status": "published",
        "lessons": [
            ("saluer-prendre-conge", "Saluer et prendre congé",
             "Bonjour, au revoir, « du » ou « Sie », nouvelles et mots de politesse.", M1_L1, 40),
            ("prononciation-alphabet", "Prononcer et épeler",
             "Umlaute, ei / ie, ch, sch, r, consonnes finales, ß, accent de mot et alphabet.", M1_L2, 45),
            ("se-presenter", "Se présenter",
             "Pronoms sujets, « sein », « haben », verbes réguliers, pays et nationalités.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Premiers contacts", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Les mots, les nombres et le temps",
        "description": "Genres et articles, pluriel, nombres et prix, heure, jours, mois et dates.",
        "status": "published",
        "lessons": [
            ("genre-articles-pluriel", "Genre, articles et pluriel",
             "« der / die / das », « ein / eine », noms composés, pronoms et pluriels courants.", M2_L1, 45),
            ("nombres-prix", "Les nombres, l'âge et les prix",
             "De 0 à un million, années, âge, prix, téléphone et adresse.", M2_L2, 40),
            ("heure-dates", "L'heure, les jours et les dates",
             "Heure officielle et courante, « um / am / im », jours, mois et ordinaux.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Les mots, les nombres et le temps", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Le quotidien et la famille",
        "description": "Présent des verbes, place du verbe dans la phrase, famille, possessifs et accusatif.",
        "status": "published",
        "lessons": [
            ("present-des-verbes", "Le présent des verbes",
             "Verbes réguliers, changements de voyelle, « wissen », « mögen » et « gern ».", _m35.M3_L1, 45),
            ("place-du-verbe", "La place du verbe",
             "Verbe en 2e position, questions fermées, « doch », « weil » et « dass ».", _m35.M3_L2, 45),
            ("famille-accusatif", "La famille et l'accusatif",
             "Membres de la famille, possessifs, accusatif et pronoms compléments.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Le quotidien et la famille", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Au café, dans les magasins, au fil de la journée",
        "description": "Commander et payer, dire non avec « nicht » et « kein », verbes de modalité et verbes à particule.",
        "status": "published",
        "lessons": [
            ("cafe-restaurant", "Au café et au restaurant",
             "Nourriture et boissons, commander, payer, « nicht » et « kein ».", _m35.M4_L1, 45),
            ("achats-verbes-modalite", "Faire des achats",
             "Magasins, vêtements, quantités et verbes « können, müssen, wollen, möchten ».", _m35.M4_L2, 45),
            ("verbes-separables", "Les verbes à particule séparable",
             "« aufstehen, anrufen, einkaufen… », journée type et préfixes inséparables.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Au café, dans les magasins, au fil de la journée", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "En ville, chez soi, au travail",
        "description": "Transports et directions avec le datif, logement, travail, puis mini-projet de dialogue complet.",
        "status": "published",
        "lessons": [
            ("transports-directions", "Transports et directions",
             "Billets, gare, demander son chemin, datif et prépositions fréquentes.", _m35.M5_L1, 45),
            ("logement-travail", "Le logement et le travail",
             "Décrire son logement, « es gibt », parler de son métier et de ses horaires.", _m35.M5_L2, 45),
            ("mini-projet-dialogue", "Mini-projet : en voyage et au café",
             "Se présenter et tenir un dialogue complet, de la gare au café.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — En ville, chez soi, au travail", _m35.QUIZ_M5),
    },
]
