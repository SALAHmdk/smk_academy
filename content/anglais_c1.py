"""Contenu de la formation « Anglais C1 » (SMK Academy).

Explications en français (vouvoiement), exemples et textes longs en anglais britannique.
Niveau visé : C1 du CECRL, orienté professionnel, pour des francophones ayant le niveau B2
(suite de « Anglais B2 », dont on ne refait pas les points : inversion, phrases clivées de base,
conditionnels mixtes, hedging, essai d'opinion, lettre de réclamation, rapport).
Blocs ```text pour les exemples, dialogues et textes, ```solution-text pour les corrections.
Tous les textes, entreprises et personnes sont fictifs.
`scripts/build_seed.py --content anglais_c1 --json` produit content/build/anglais-c1.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("anglais_c1_m3_m5", _Path(__file__).with_name("anglais_c1_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "anglais-c1",
    "title": "Anglais C1",
    "subtitle": "S'exprimer avec fluidité dans un cadre professionnel.",
    "description": (
        "Passez d'un anglais efficace à un anglais nuancé, capable de convaincre et de ménager vos "
        "interlocuteurs. Vous apprendrez à lire entre les lignes (ton, ironie, euphémismes), à analyser "
        "des textes longs, à mettre la grammaire au service du style (nominalisation, emphase, subjonctif, "
        "ellipse) et à choisir le bon registre. La formation vous entraîne ensuite à animer une réunion, "
        "présenter, négocier, écrire des e-mails délicats et rédiger synthèses, propositions et notes de "
        "recommandation ; un mini-projet final réunit analyse d'un dossier, note écrite et présentation orale."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Anglais",
    "cover_label": "C1",
    "level": "avance",
    "duration_minutes": 1200,
    "objectives": [
        "Comprendre des contenus longs et implicites",
        "Argumenter avec nuance",
        "Rédiger des textes structurés",
    ],
    "prerequisites": ["Niveau B2"],
    "status": "published",
    "is_premium": False,
    "position": 60,
}

# ---------------------------------------------------------------------------
# Module 1 — Comprendre l'implicite et les textes longs
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue au niveau C1

Le niveau **C1** du CECRL est celui de l'**utilisateur expérimenté**. Vous comprenez des textes longs et exigeants, vous saisissez les significations **implicites**, vous vous exprimez spontanément sans chercher vos mots et vous adaptez votre langue à la situation : réunion tendue, e-mail délicat, note destinée à une direction.

Quelques repères pour toute la formation :

- **Anglais britannique**, comme dans les niveaux précédents de SMK Academy : *organise*, *analyse*, *programme*, *behaviour*, *judgement*.
- **Ce qui est acquis.** Le niveau B2 a traité l'inversion après une expression négative, les phrases clivées de base (*It was Anna who…*, *What we need is…*), les conditionnels mixtes et le *hedging*. Nous nous appuyons dessus sans les refaire.
- **Méthode.** Au niveau C1, on progresse surtout par **l'observation** (pourquoi l'auteur a-t-il choisi cette formulation ?) et par **la réécriture** (comment dire la même chose plus brièvement, plus poliment, plus fermement ?). Tenez un carnet de formulations que vous voulez réutiliser.

Nous commençons par une compétence typique du C1 : comprendre ce qui **n'est pas dit**.

## Ce que l'on dit et ce que l'on veut dire

Dans le monde professionnel anglophone, et tout particulièrement au Royaume-Uni, une critique est souvent formulée de façon **indirecte**. Le sens réel se déduit de trois indices : le **contexte** (qui écrit à qui, à quel moment), la **forme choisie** (ce que l'auteur aurait pu dire plus directement) et **ce qui manque**.

```text
Thanks for sending the draft over. I've had a quick look and there are some
interesting ideas in there. It might be worth having a chat before it goes
to the board.
```

Lecture attentive :

- *a quick look* : l'auteur ne s'engage pas sur l'ensemble du document ;
- *some interesting ideas* : **certaines** idées, donc pas toutes ; *interesting* reste un compliment très prudent ;
- *It might be worth having a chat before it goes to the board* : la recommandation est enrobée, mais claire.

Message probable : **« Le document n'est pas prêt ; ne l'envoyez pas au conseil d'administration en l'état. »**

## L'euphémisme professionnel et la litote

La **litote** (*understatement*) consiste à dire moins pour faire entendre plus. Les tournures suivantes sont fréquentes ; leur sens dépend toujours du contexte et de l'intonation.

| Formulation | Sens littéral | Sens fréquent en contexte |
|---|---|---|
| *That's not ideal.* | Ce n'est pas idéal. | C'est un vrai problème. |
| *We've had a few challenges with the rollout.* | Quelques difficultés. | Le déploiement a pris du retard ou dérape. |
| *With the greatest respect, …* | Avec tout le respect… | Je suis en total désaccord. |
| *I hear what you're saying.* | J'entends ce que vous dites. | Vous ne m'avez pas convaincu. |
| *I'll bear that in mind.* | Je le garderai à l'esprit. | Je ne compte probablement rien changer. |
| *It's an ambitious timeline.* | Le calendrier est ambitieux. | Le calendrier est irréaliste. |
| *Could we revisit this?* | Pourrions-nous y revenir ? | Cela ne convient pas en l'état. |
| *Let's park that for now.* | Mettons cela de côté. | Pas maintenant, peut-être jamais. |
| *She's no longer with the company.* | Elle n'est plus chez nous. | Elle est partie, sans que l'on dise pourquoi. |

Le vocabulaire des entreprises contient aussi des **euphémismes institutionnels** : *restructuring* ou *rightsizing* pour des suppressions de postes, *let someone go* pour licencier, *a learning opportunity* pour un échec, *a difficult trading environment* pour de mauvais résultats.

> Piège : ne transformez pas ce tableau en dictionnaire automatique. *That's not ideal* peut aussi désigner un petit contretemps. Interprétez toujours en fonction de la relation, de l'enjeu et de ce qui suit.

## *Quite*, *rather*, *not bad* : l'intensité trompeuse

Certains adverbes britanniques trompent les francophones :

- *quite* + adjectif gradable signifie souvent **« assez »**, voire « plutôt, sans plus » : *The presentation was quite good.* (correcte, pas brillante). Avec un adjectif absolu, il signifie **« tout à fait »** : *You're quite right.*, *That's quite impossible.* Et *not quite* signifie « pas tout à fait » : *The figures don't quite add up.* (« les chiffres ne collent pas »).
- *rather* + adjectif négatif renforce discrètement : *The results were rather disappointing.* (franchement décevants).
- *not bad* peut être un vrai compliment : *Not bad at all!* (« pas mal du tout »).
- *slightly concerned*, *a little surprised* : l'inquiétude ou la surprise réelles sont souvent plus fortes que les mots.

## Ironie et agacement voilé

L'**ironie** dit le contraire de ce que l'on pense. Elle se reconnaît au décalage avec la situation :

```text
The server crashes ten minutes before the client demo.
— Well, that's perfect timing.
```

À l'écrit, deux marqueurs fréquents :

- les **guillemets de distance** (*scare quotes*) : *The 'temporary' fix has now been in place for two years.* (le correctif n'a rien de temporaire) ;
- l'**exagération** : *Thanks for the 'quick' meeting — all three hours of it.*

Dans les e-mails, certaines formules signalent un **agacement poli** :

| Formule | Message implicite |
|---|---|
| *As per my previous email, …* | Je l'ai déjà écrit ; lisez vos messages. |
| *Just to clarify, …* | Vous avez mal compris (ou fait semblant). |
| *As discussed, …* | Nous en avons déjà parlé ; ne revenez pas dessus. |
| *Going forward, …* | Que cela ne se reproduise pas. |
| *Thanks in advance for your prompt reply.* | J'attends une réponse rapide. |

Ces formules ne sont pas impolies en soi : *As discussed* est parfaitement neutre dans un compte rendu. C'est l'accumulation et le contexte qui créent le ton.

## Les sous-entendus : ce qui manque

Le silence est parfois le message le plus clair :

```text
— Has the client signed the contract?
— They were very positive about the demo.
```

La réponse ne dit pas « non », mais elle n'aurait aucune raison d'éviter la question si le contrat était signé. De même, une lettre de référence qui affirme seulement *Daniel was always punctual and kept his desk very tidy* ne dit **rien** de ses compétences, et c'est précisément ce qu'elle communique.

## Une méthode en quatre questions

1. **Qui parle à qui ?** Relation hiérarchique, enjeu, historique.
2. **Qu'aurait-on pu dire plus directement ?** L'écart entre la formulation directe et la formulation choisie révèle l'intention.
3. **Qu'est-ce qui manque ?** Une réponse à la question posée, une date, un engagement.
4. **Quels marqueurs ?** Modaux (*might*, *could*), minimiseurs (*a bit*, *slightly*), guillemets, formules toutes faites.

## À retenir

- Au niveau C1, on interprète l'**intention** à partir du contexte, de la forme choisie et de ce qui manque.
- La litote britannique dit moins pour faire entendre plus : *not ideal*, *a few challenges*, *an ambitious timeline*.
- *quite* + adjectif gradable = « assez, sans plus » ; *quite* + adjectif absolu = « tout à fait ».
- Ironie : décalage avec la situation, guillemets de distance, exagération.
- Certaines formules d'e-mail (*As per my previous email*, *Just to clarify*) signalent un agacement poli.

## Exercices

### Exercice 1 — Que veut-on vraiment dire ?

Interprétez chaque phrase dans son contexte. (a) Un directeur, à propos d'un calendrier : *It's certainly an ambitious timeline.* (b) Une cliente, après votre proposition : *I'll bear it in mind.* (c) Un collègue, en réunion : *With the greatest respect, I don't think the data supports that.* (d) Votre responsable, sur votre rapport : *It's quite good.*

```solution-text
(a) Le calendrier paraît irréaliste ; le directeur doute qu'il soit tenu.
(b) Elle ne s'engage à rien ; la proposition a peu de chances d'être retenue.
(c) Désaccord net, presque sec, malgré la formule de respect.
(d) « Correct, sans plus » : le rapport peut sans doute être amélioré.
    Demandez ce qui pourrait le rendre meilleur.
```

### Exercice 2 — Repérer le ton

Lisez cet e-mail. Relevez trois marqueurs d'agacement, puis réécrivez le message de façon neutre et efficace.

```text
Hi Tom,
As per my previous email, the figures need to be with Finance by Friday.
Just to clarify, that means this Friday. Thanks in advance for your prompt reply.
Sarah
```

```solution-text
Marqueurs : « As per my previous email », « Just to clarify, that means this Friday »
(sous-entend que Tom n'a pas compris), « Thanks in advance for your prompt reply ».

Version neutre :
Hi Tom,
A quick reminder that Finance needs the figures by the end of this Friday.
Could you let me know if anything might hold them up? Happy to help if needed.
Thanks,
Sarah
```

### Exercice 3 — Lire le silence

Que comprenez-vous ? (a) *— Is the new supplier reliable? — Their prices are certainly very competitive.* (b) *— How did the interview go? — He was very well dressed.*

```solution-text
(a) La réponse évite la fiabilité et ne parle que du prix : le fournisseur n'est sans doute
    pas très fiable, ou l'interlocuteur a des doutes.
(b) Rien n'est dit sur ses compétences ou ses réponses : l'entretien ne s'est probablement
    pas bien passé.
```
"""

M1_L2 = r"""
## Lire un texte long sans s'y perdre

Un rapport de plusieurs pages ne se lit pas comme un roman. Au niveau C1, vous adaptez votre lecture à votre objectif :

| Stratégie | Objectif | Comment |
|---|---|---|
| **Skimming** (lecture d'écrémage) | Saisir l'idée générale en quelques minutes | Titre, résumé, intertitres, première phrase de chaque paragraphe, conclusion |
| **Scanning** (lecture de repérage) | Trouver une information précise | Chercher un chiffre, un nom, une date, un mot-clé |
| **Lecture analytique** | Évaluer le raisonnement | Distinguer faits, interprétations, réserves et recommandations |

> Conseil : avant la lecture détaillée, formulez en une phrase ce que vous pensez être la position de l'auteur. Vous vérifierez ensuite cette hypothèse.

## La structure d'un rapport

La plupart des rapports britanniques suivent un plan proche de celui-ci : *Summary* (ou *Executive summary*), *Background*, *Findings*, *Discussion*, *Recommendations*, parfois *Appendices*. Chaque partie a une fonction :

- **Findings** : ce que l'on a constaté (faits, chiffres) ;
- **Discussion** : ce que l'on en pense (interprétation, limites) ;
- **Recommendations** : ce qu'il faut faire.

Une erreur fréquente consiste à confondre ces niveaux, par exemple à présenter une interprétation comme un fait.

## Le degré de certitude

L'auteur signale en permanence à quel point il est sûr de ce qu'il avance. Repérez ces marqueurs, du plus certain au plus prudent :

| Degré | Marqueurs |
|---|---|
| Certitude | *clearly*, *evidently*, *the data shows*, *there is no doubt that* |
| Forte probabilité | *it is likely that*, *in all likelihood*, *strongly suggests* |
| Prudence | *appears to*, *seems to*, *tends to*, *there is some evidence that* |
| Doute explicite | *it is too early to say*, *it remains unclear whether*, *it would be premature to* |

## Texte : un rapport interne

Lisez ce rapport fictif une première fois en *skimming* (deux minutes), puis une seconde fois en lecture analytique.

```text
FENWICK INSURANCE — REVIEW OF THE HYBRID WORKING PILOT (CUSTOMER OPERATIONS)
Prepared for: Senior Leadership Team
Prepared by: People & Workplace

1. Summary
Between March and August, 140 staff in Customer Operations took part in a
six-month pilot in which they worked from the office on two fixed 'anchor'
days a week and remotely on the remaining three. Overall, the pilot has met
most of its objectives: productivity held steady, satisfaction rose markedly
and absence fell. The picture is not, however, uniformly positive. Newer
employees report feeling less supported, and the benefits of anchor days
appear to depend heavily on how well teams coordinate them. We recommend
extending the scheme, subject to the changes set out in Section 5.

2. Background
The pilot was introduced in response to last year's staff survey, in which
flexibility was the most frequently requested improvement. It also offered
an opportunity to assess whether the second floor of the Leeds office,
currently under-used, could be released.

3. Findings
3.1 Productivity. The average number of cases resolved per agent per day
remained broadly stable (31.2 before the pilot, 30.8 during it). The small
dip is within normal monthly variation and should not, in our view, be read
as a decline.
3.2 Wellbeing. Satisfaction with work-life balance rose from 58% to 79% in
the pulse survey, and sickness absence fell by around a fifth. It is too
early to say whether the pilot has had any effect on staff turnover,
although only two participants left during the period.
3.3 Onboarding. This is the area of most concern. Of the 22 participants
who had joined less than a year earlier, 15 said they found it harder to
ask for help when working remotely. Several team leaders noted that informal
learning, such as overhearing how a colleague handles a difficult call, had
been 'largely lost'.
3.4 Use of space. Occupancy on anchor days averaged 85%, but on other days
it rarely exceeded 20%. This suggests that releasing part of the building
would be feasible, though not without some reorganisation.

4. Discussion
The headline results are encouraging, but they should be interpreted with
caution. Participants volunteered for the pilot, so they may have been more
favourable to remote working than the department as a whole. Moreover, the
pilot ran through spring and summer, when call volumes are traditionally
lower. It would therefore be premature to assume that the same results
would be obtained in winter, or across the organisation.

5. Recommendations
5.1 Extend the pilot for a further six months, to include October to March.
5.2 Require new starters to spend at least three days a week in the office
    during their first three months, paired with a designated 'buddy'.
5.3 Defer any decision on releasing office space until the extended pilot
    has been evaluated.
```

Vocabulaire : *anchor days* (jours de présence fixes), *broadly stable* (globalement stable), *markedly* (nettement), *pulse survey* (enquête courte et fréquente), *onboarding* (intégration des nouveaux), *new starters* (nouveaux arrivants, terme britannique), *defer* (reporter), *premature* (prématuré).

## Analyser le raisonnement

Remarquez trois procédés typiques d'un rapport bien écrit :

- **La concession placée tôt** : dès le résumé, *The picture is not, however, uniformly positive* annonce les réserves. C'est une litote : la situation des nouveaux arrivants est en réalité préoccupante (*the area of most concern*).
- **La distinction fait / interprétation** : en 3.1, les chiffres sont des faits ; *should not, in our view, be read as a decline* est une interprétation, signalée par *in our view*.
- **Les limites méthodologiques** (section 4) : volontariat des participants et saisonnalité. Elles justifient la prudence des recommandations.

## À retenir

- Adaptez la lecture à l'objectif : *skimming*, *scanning*, lecture analytique.
- *Findings* = faits ; *Discussion* = interprétation et limites ; *Recommendations* = actions.
- Repérez les marqueurs de certitude : *clearly* ≠ *appears to* ≠ *it is too early to say*.
- Une concession précoce (*not uniformly positive*) annonce souvent le point faible principal.
- Les limites méthodologiques expliquent la prudence des recommandations.

## Exercices

### Exercice 1 — Questions de compréhension

(a) Quelle est la position globale des auteurs ? (b) Quelles sont les deux limites méthodologiques citées ? (c) Pourquoi la phrase sur le *staff turnover* est-elle prudente ?

```solution-text
(a) Favorable mais conditionnelle : ils recommandent de prolonger l'expérimentation
    (« subject to the changes set out in Section 5 »), pas de la généraliser.
(b) Les participants étaient volontaires (biais de sélection) et l'expérimentation
    s'est déroulée au printemps et en été, période de moindre activité.
(c) Six mois ne suffisent pas pour mesurer un effet sur les départs ; deux départs
    seulement ne permettent pas de conclure. D'où « It is too early to say ».
```

### Exercice 2 — Lire l'implicite

(a) Que laisse entendre *though not without some reorganisation* (3.4) ? (b) La section 2 mentionne la libération d'un étage. Pourquoi la recommandation 5.3 est-elle significative au regard de cette information ?

```solution-text
(a) La libération d'espace est possible, mais elle aurait un coût : déménagements,
    réaménagement des équipes, contraintes sur les jours de présence.
(b) L'un des objectifs implicites de la direction était sans doute de réaliser des
    économies immobilières. En recommandant de reporter cette décision, les auteurs
    freinent poliment une conclusion trop rapide ; ils protègent l'expérimentation
    d'une décision guidée par les coûts.
```

### Exercice 3 — Fait, interprétation ou recommandation ?

Classez : (a) *Occupancy on anchor days averaged 85%.* (b) *The small dip should not be read as a decline.* (c) *Require new starters to spend at least three days a week in the office.* (d) *They may have been more favourable to remote working than the department as a whole.*

```solution-text
(a) Fait (chiffre constaté).
(b) Interprétation (« in our view »).
(c) Recommandation (impératif, section 5).
(d) Interprétation prudente, une hypothèse sur une limite (« may have been »).
```
"""

M1_L3 = r"""
## Deux genres, deux lectures

Cette leçon vous fait lire deux textes très différents : un **éditorial**, qui cherche à convaincre, et un **compte rendu de réunion** (*minutes*), qui prétend être neutre. Dans les deux cas, l'enjeu au niveau C1 est le même : repérer la **position** et les **tensions** derrière la surface.

## Les procédés de l'éditorial

Un éditorial (*editorial*, *opinion piece*, *leader* dans la presse britannique) utilise des procédés rhétoriques reconnaissables :

| Procédé | Exemple | Effet |
|---|---|---|
| Question rhétorique | *Who, exactly, benefits from this?* | Impose la réponse sans la formuler |
| Concession puis réfutation | *Of course, speed matters. But…* | Paraît équitable avant de contre-attaquer |
| Mots connotés | *bureaucrats* (et non *officials*) | Oriente le jugement du lecteur |
| Ironie | *a 'productivity' tool* | Discrédite par la distance |
| Généralisation | *Everyone knows that…* | Présente une opinion comme une évidence |
| Règle de trois | *faster, cheaper, better* | Rythme et effet de clôture |

> Conseil : pour mesurer le parti pris, remplacez mentalement chaque mot connoté par un mot neutre. Ce que le texte perd alors en force, c'est ce qu'il gagnait en orientation.

## Texte 1 : un éditorial

```text
THE TYRANNY OF THE INSTANT REPLY

Somewhere in your organisation, right now, someone is interrupting a
genuinely important piece of work to answer a message that could easily
have waited until tomorrow. They are not doing so because the message is
urgent. They are doing so because they are afraid of looking slow.

We have built workplaces in which responsiveness is mistaken for
commitment. The green dot beside a name, the 'seen' notification, the
expectation that a question sent at 9.47 will be answered by 9.52: none of
these was ever a deliberate policy. They simply crept in, one convenient
tool at a time, until they became the culture.

Of course, speed sometimes matters. A client whose system has gone down
deserves an immediate answer, and nobody is suggesting otherwise. But how
many of the messages that pinged across your screen this morning were
genuinely of that kind? Two? Perhaps three? The rest were the
organisational equivalent of a colleague tapping you on the shoulder to
ask whether you had seen their previous tap.

The cost is rarely measured, which is precisely why it is so easily
ignored. Deep work (writing a strategy, untangling a complex contract,
thinking) requires long stretches of uninterrupted attention. Every
'quick question' breaks that attention, and it is the work that matters
most that suffers first.

None of this requires a grand programme of transformation. It requires
managers willing to say, out loud and in writing, that a reply within the
day is perfectly acceptable, and then, crucially, to behave as if they
meant it. An organisation that cannot tolerate a three-hour silence has
not become more agile. It has simply become more anxious.
```

Vocabulaire : *crept in* (de *creep in*, s'installer insidieusement), *pinged* (arrivés avec une notification), *untangling* (démêler), *a grand programme of transformation* (un vaste plan de transformation, ironiquement), *agile* (réactif, mot à la mode dans les entreprises).

Observez la construction : une scène concrète (paragraphe 1), une thèse (*responsiveness is mistaken for commitment*), une concession (*Of course, speed sometimes matters*) aussitôt retournée par une question rhétorique, puis le coût caché et une solution modeste. La dernière phrase repose sur une **antithèse** : *more agile* / *more anxious*.

## Le compte rendu de réunion

Un compte rendu (*minutes*) emploie un style impersonnel et des formules fixes :

| Formule | Usage |
|---|---|
| *X noted that…* | Information signalée, sans débat |
| *X raised concerns about…* | Objection exprimée |
| *X undertook to…* | Engagement personnel (= *agreed to do*) |
| *It was agreed that…* | Décision collective |
| *After some discussion, …* | Débat, souvent vif |
| *No decision was reached.* | Désaccord non résolu |
| *The matter was deferred to the next meeting.* | Décision reportée |
| *ACTION: JP — by 15 Jan* | Action, responsable, échéance |

La neutralité est apparente : un rédacteur expérimenté choisit ses verbes avec soin, et *after some discussion* signifie rarement une conversation paisible.

## Texte 2 : extrait de compte rendu

```text
HALDEN PROPERTY SERVICES — PROJECT STEERING GROUP
Minutes of the meeting held on 3 November
Present: Anita Rao (AR, chair), James Porter (JP), Mei Lin (ML), Owen Hughes (OH)

4. Migration to the new booking system
JP reported that the supplier had submitted a revised timeline, with
go-live now planned for late February rather than January. He noted that
the revised date was 'optimistic' given the number of open issues.
AR stated that she had full confidence in the supplier and that the
February date should be communicated to clients without delay.
ML raised concerns about the training plan, which had not yet been shared
with branch staff. OH pointed out that the contract allowed for penalties
in the event of further delays.
After some discussion, it was agreed that the February date would not be
communicated externally until the supplier had confirmed the resolution of
the open issues.
ACTION: JP to request a written status report from the supplier — 10 Nov
ACTION: ML to circulate the draft training plan — 17 Nov

5. Any other business
None.
```

## Analyser les tensions

- **JP** met des guillemets autour de *optimistic* : le rédacteur cite ses mots exacts, ce qui souligne son scepticisme sans le reprendre à son compte.
- **AR** (la présidente) veut communiquer la date tout de suite : elle exprime *full confidence*, une position forte.
- **OH**, en rappelant les pénalités, laisse entendre que la relation avec le fournisseur pourrait devenir contractuelle, donc conflictuelle.
- La décision finale va **contre** la proposition d'AR : la date ne sera pas communiquée. *After some discussion* signale un débat que la présidente a perdu, formulé avec tact.

## À retenir

- L'éditorial convainc par la concession-réfutation, les questions rhétoriques, les mots connotés et l'antithèse.
- Neutralisez mentalement les mots connotés pour mesurer le parti pris.
- Le compte rendu a ses formules : *noted*, *raised concerns*, *undertook to*, *it was agreed that*.
- *After some discussion* et *No decision was reached* signalent souvent un désaccord.
- Des guillemets dans un compte rendu citent les mots exacts d'un participant et en soulignent la portée.

## Exercices

### Exercice 1 — L'éditorial

(a) Formulez la thèse de l'auteur en une phrase anglaise. (b) Relevez la concession et expliquez comment elle est retournée. (c) Pourquoi *thinking* est-il placé en fin d'énumération, dans le quatrième paragraphe ?

```solution-text
(a) Organisations wrongly equate fast replies with commitment, and this damages
    the most important work.
(b) « Of course, speed sometimes matters. » L'auteur reconnaît un cas légitime
    (une panne chez un client), puis le réduit à une exception par une question
    rhétorique : « how many… were genuinely of that kind? Two? Perhaps three? »
(c) Placé en dernier, isolé et très simple, « thinking » crée un effet de chute :
    l'activité la plus fondamentale est aussi celle que l'on sacrifie.
```

### Exercice 2 — Le compte rendu

(a) Qui a obtenu gain de cause sur la communication de la date ? (b) Que signifie *undertook to* et pourquoi n'est-il pas employé ici ? (c) Réécrivez la décision du point 4 dans un registre plus direct.

```solution-text
(a) JP (et implicitement OH et ML) : la date ne sera pas annoncée aux clients,
    contrairement à ce que souhaitait AR.
(b) « undertook to » = s'est engagé à. Les actions sont ici présentées dans un format
    abrégé (« ACTION: JP to… »), plus courant dans les comptes rendus récents.
(c) The group decided not to tell clients about the February date until the supplier
    confirms that the open issues have been fixed.
```

### Exercice 3 — Neutraliser un texte connoté

Réécrivez de façon neutre : *Once again, the bureaucrats at head office have dreamt up a 'simplified' process that nobody asked for.*

```solution-text
Head office has introduced a new process intended to simplify procedures; it was not
requested by the teams concerned.
(« bureaucrats » → head office ; « dreamt up » → introduced ; les guillemets ironiques
disparaissent ; « nobody asked for » devient un constat vérifiable.)
```
"""

# ---------------------------------------------------------------------------
# Module 2 — La grammaire au service du style
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi la grammaire devient une affaire de style

Au niveau C1, vous connaissez les règles ; l'enjeu est désormais de **choisir** entre plusieurs formulations correctes. Une même information peut être présentée de façon dynamique ou objective, mise en avant ou en retrait. Cette leçon traite de deux outils majeurs de l'écrit professionnel : la **nominalisation** et l'**ordre de l'information**.

## La nominalisation

**Nominaliser**, c'est transformer un verbe ou un adjectif en nom. L'action devient un « objet » dont on peut parler.

```text
Verbal :   We decided to reduce costs because sales had fallen sharply.
Nominal :  The decision to reduce costs followed a sharp fall in sales.
```

La seconde phrase est plus **concise**, plus **impersonnelle** (on ne sait plus qui a décidé) et elle établit une relation (*followed*) entre deux faits. C'est le style des rapports, des notes et des articles spécialisés.

| Verbe / adjectif | Nom | Collocation fréquente |
|---|---|---|
| decide | decision | *reach / make / take a decision* |
| approve | approval | *seek / obtain / give approval* |
| implement | implementation | *oversee the implementation of* |
| assess | assessment | *carry out an assessment* |
| rely on | reliance on | *reduce our reliance on* |
| fail | failure | *the failure to + verbe* |
| withdraw | withdrawal | *announce the withdrawal of* |
| resist | resistance | *meet with resistance* |
| grow | growth | *a slowdown in growth* |
| reluctant | reluctance | *a reluctance to + verbe* |
| available | availability | *subject to availability* |

Notez les prépositions qui accompagnent les noms : *an increase **in** demand*, *a decline **in** sales*, *a demand **for** flexibility*, *the impact **of** X **on** Y*, *the reason **for** the delay*.

> Piège : *the failure of the project* (l'échec du projet) ≠ *the failure to deliver the project* (le fait de ne pas livrer). Après *failure*, *reluctance*, *decision*, *attempt*, *refusal*, on emploie *to* + base verbale.

## Les excès de la nominalisation

Trop de noms abstraits rendent un texte lourd et flou. On parle parfois de *zombie nouns* : des noms qui ont « aspiré » l'action des verbes.

```text
Lourd :  The implementation of the recommendations will be subject to the
         availability of funding and the completion of a review of the
         current process.
Clair :  We will implement the recommendations once funding is available
         and we have reviewed the current process.
```

Règle pratique : nominalisez pour **résumer** une idée déjà exposée ou pour **relier** deux faits ; gardez des verbes pour **raconter** et pour dire **qui fait quoi**.

## L'ordre de l'information

En anglais, une phrase neutre suit généralement deux principes :

1. **Du connu au nouveau** (*given → new*) : on commence par ce que le lecteur sait déjà, on finit par l'information nouvelle.
2. **Le poids en fin de phrase** (*end-weight*, *end-focus*) : les éléments longs et importants vont à la fin, là où l'accent tombe naturellement.

```text
Moins fluide :  A 12% rise in operating costs was reported by the Finance team.
                This rise...
Plus fluide :   The Finance team has reported its quarterly figures.
                They show a 12% rise in operating costs.
                This rise is largely due to energy prices.
```

Chaque phrase reprend en tête l'information de la fin de la phrase précédente : le lecteur avance sans effort.

## Le passif au service de l'ordre de l'information

Le passif n'est pas qu'une question de formalité : il permet de garder le **même thème** en tête de phrase.

```text
The report was commissioned by the board in May. It was written by an
external consultant and was published last week. It recommends...
```

Le thème (*the report*) reste en position de sujet ; le passif évite de faire sauter l'attention du lecteur d'un acteur à l'autre.

## L'extraposition avec *it*

Un sujet long en tête de phrase est maladroit en anglais. On le déplace en fin de phrase et on met *it* à sa place :

```text
Maladroit :  That the project was delivered on time despite the cuts is remarkable.
Naturel :    It is remarkable that the project was delivered on time despite the cuts.

Fautif :     We consider to raise prices again now risky.
Naturel :    We consider it risky to raise prices again now.
```

La seconde structure (*consider / find / make it* + adjectif + *to* / *that*) est fréquente : *We would appreciate it if…*, *I find it hard to believe that…*, *The new tool makes it easier to track orders.*

## L'antéposition pour souligner un contraste

À l'inverse, on peut placer un élément **en tête** pour le mettre en valeur. Avec un adjectif ou un groupe prépositionnel, le sujet passe alors après le verbe :

```text
Particularly worrying is the fall in repeat orders.
Of greater concern are the delays in the Northern region.
Attached is the revised schedule.
```

Ces structures, plus fréquentes à l'écrit soutenu, annoncent l'élément principal en créant une attente. Elles diffèrent de l'inversion après une expression négative vue au niveau B2 (*Never have we…*) : il n'y a ni négation ni auxiliaire *do*.

## À retenir

- La nominalisation rend le texte concis et impersonnel ; elle sert à résumer et à relier.
- Ses excès rendent le texte flou : gardez des verbes pour dire qui fait quoi.
- Ordre neutre : du connu au nouveau, les éléments longs et importants à la fin.
- Le passif et l'extraposition (*It is essential that…*, *We find it difficult to…*) servent l'ordre de l'information.
- L'antéposition (*Of greater concern is…*) met un élément en relief à l'écrit soutenu.

## Exercices

### Exercice 1 — Nominalisez

Réécrivez avec un nom à la place du verbe souligné par le sens : (a) *Because the supplier delivered late, we missed the deadline.* (b) *Customers are increasingly demanding faster delivery.* (c) *The board approved the budget, so we can start in March.*

```solution-text
(a) The supplier's late delivery caused us to miss the deadline.
    (ou : Owing to late delivery by the supplier, we missed the deadline.)
(b) There is a growing demand among customers for faster delivery.
(c) Following the board's approval of the budget, we can start in March.
```

### Exercice 2 — Allégez

Dénominalisez cette phrase pour la rendre plus claire : *The achievement of a reduction in waste will require the involvement of all staff in the identification of improvements.*

```solution-text
We will only reduce waste if all staff help to identify improvements.
(ou : To reduce waste, we need every member of staff to help identify improvements.)
```

### Exercice 3 — Réordonnez

Améliorez l'enchaînement : *We launched a customer survey in June. Delivery times were the main source of dissatisfaction, according to 1,200 responses. Our logistics partner is responsible for a large part of these delays.*

```solution-text
We launched a customer survey in June and received 1,200 responses. They show that
delivery times are the main source of dissatisfaction. Many of these delays are due
to our logistics partner.
(Chaque phrase commence par une information connue — the survey → the responses →
these delays — et se termine par l'information nouvelle.)
```
"""

M2_L2 = r"""
## Insister avec précision

Au niveau B2, vous avez vu les phrases clivées de base (*It was the client who…*, *What we need is…*) et l'inversion après une expression négative. Le niveau C1 élargit la palette de l'**emphase** et y ajoute un outil propre à l'écrit formel : le **subjonctif**.

## Le *do* emphatique

Dans une phrase affirmative, *do / does / did* + base verbale insiste sur la **vérité** de l'affirmation, souvent pour corriger une impression :

```text
— You never considered outsourcing.
— We did consider it. We decided against it for cost reasons.

The new process does take longer, but it is far more reliable.
```

À l'impératif, *do* rend une invitation plus chaleureuse et plus insistante : *Do take a seat.*, *Do let me know if you have any questions.* C'est une marque de politesse britannique fréquente à l'écrit.

> Prononciation : à l'oral, *do / did* porte l'accent principal de la phrase : « we **DID** consider it ».

## D'autres phrases clivées

Au-delà de *It is… that* et *What… is*, l'anglais dispose de variantes qui précisent l'intention :

| Structure | Exemple | Nuance |
|---|---|---|
| *All (that)… is / was* | *All we need is a decision.* | « tout ce qu'il nous faut » : réduit à l'essentiel |
| *The thing / The one thing…* | *The one thing we can't afford is another delay.* | désigne la priorité absolue |
| *The last thing…* | *The last thing we want is to lose this client.* | « la dernière chose » : ce qu'il faut éviter |
| *The reason (why)… is that* | *The reason we changed supplier is that quality had dropped.* | met la cause en relief |
| *What happened was (that)…* | *What happened was that the file was overwritten.* | introduit un récit explicatif |
| *It was only when… that* | *It was only when we checked the logs that we saw the error.* | souligne le moment de la découverte |
| clivée inversée | *A clear decision is what we need.* | met l'élément en tête, ton conclusif |

> Piège : *The reason is because…* est fréquent à l'oral mais critiqué à l'écrit soigné. Écrivez *The reason is that…*

## Le contraste explicite

Pour corriger une idée reçue, opposez deux éléments dans une même structure :

```text
It is not the budget that worries me but the timeline.
What matters is not how fast we respond but how well.
Far from reducing costs, the new system has increased them.
```

## Les intensifs à l'écrit soigné

| Intensif | Exemple |
|---|---|
| *the very* | *This is the very issue we raised in March.* (« précisément ») |
| *at all / whatsoever* (après une négation) | *There is no evidence whatsoever of fraud.* |
| *by far* | *This is by far the most cost-effective option.* |
| *nothing short of* | *The turnaround has been nothing short of remarkable.* |
| *if anything* | *The situation has, if anything, got worse.* (« si cela change quelque chose, c'est en pire ») |

## Le subjonctif mandatif

Après certains verbes, adjectifs et noms qui expriment une **demande**, une **recommandation** ou une **nécessité**, l'anglais formel emploie le subjonctif : la **base verbale**, identique pour toutes les personnes.

```text
We recommend that the contract be renewed for a further year.
The board has insisted that every manager attend the training.
It is essential that she receive the documents before Monday.
Our proposal is that the launch not be delayed.
```

Remarquez : *be* (et non *is*), *attend* (sans -s à la troisième personne), *receive*, et la négation **not** + base verbale, sans *do*.

| Déclencheurs fréquents | |
|---|---|
| Verbes | *recommend, suggest, propose, insist, request, require, demand, ask, urge* |
| Adjectifs | *essential, vital, crucial, imperative, important, necessary* |
| Noms | *recommendation, proposal, requirement, request, insistence* |

**Variantes britanniques.** En anglais britannique, deux autres formes sont courantes :

```text
Subjonctif (formel) :     We recommend that he attend the meeting.
should + base (formel) :  We recommend that he should attend the meeting.
indicatif (courant) :     We recommend that he attends the meeting.
```

Les trois sont correctes en anglais britannique ; le subjonctif domine en anglais américain et il est aujourd'hui très présent dans les écrits britanniques formels. Dans une note de recommandation, le subjonctif ou *should* sont les choix les plus sûrs.

> Piège : *suggest* et *recommend* ne se construisent jamais avec un complément + infinitif. ~~*I suggest you to call him*~~ → *I suggest (that) you call him* / *I suggest calling him*. Le français « suggérer à quelqu'un de » n'a pas d'équivalent direct.

## Le subjonctif en *were* et les formules figées

*Were* s'emploie pour toutes les personnes dans l'irréel : *If I were in your position…*, *She talks as if the deal were already signed.*, *I wish it were that simple.* À l'écrit formel, il permet aussi l'inversion conditionnelle : *Were the board to reject the plan, we would need an alternative.*

Quelques formules figées au subjonctif, utiles en argumentation :

- *Be that as it may, …* : quoi qu'il en soit ;
- *Suffice it to say that…* : qu'il suffise de dire que ;
- *if need be* : si nécessaire ;
- *Far be it from me to criticise, but…* : loin de moi l'idée de critiquer, mais (souvent ironique : on critique quand même) ;
- *So be it.* : soit, qu'il en soit ainsi.

## À retenir

- *do / did* emphatique insiste sur la vérité d'une affirmation ; *Do let me know* est une invitation chaleureuse.
- Clivées C1 : *All we need is…*, *The last thing we want is…*, *The reason… is that…*, *It was only when… that…*
- Contraste : *It is not X that… but Y*, *Far from + -ing*.
- Subjonctif mandatif : *recommend / essential that + sujet + base verbale* (*be*, *attend*, *not be*).
- En britannique, *should* + base et l'indicatif sont aussi possibles ; jamais *suggest someone to do*.

## Exercices

### Exercice 1 — Subjonctif

Complétez au subjonctif : (a) *The auditors require that every invoice ___ (be) signed.* (b) *It is vital that the client ___ (not / find out) from the press.* (c) *I propose that Mark ___ (lead) the next phase.*

```solution-text
(a) be
(b) not find out  → négation : not + base verbale, sans « does »
(c) lead          → pas de -s à la troisième personne
```

### Exercice 2 — Mettez en relief

Réécrivez avec la structure indiquée : (a) *We only need two more weeks.* (All…) (b) *We must not lose the client's trust.* (The last thing…) (c) *We discovered the problem when the client called.* (It was only when…)

```solution-text
(a) All we need is two more weeks.
(b) The last thing we want is to lose the client's trust.
(c) It was only when the client called that we discovered the problem.
```

### Exercice 3 — Corrigez

Chaque phrase contient une erreur : (a) *I suggest you to postpone the launch.* (b) *The reason of the delay is because the parts arrived late.* (c) *It is essential that he signs and does not forgets the annex.* (dans un écrit très formel)

```solution-text
(a) I suggest (that) you postpone the launch. / I suggest postponing the launch.
(b) The reason for the delay is that the parts arrived late.
(c) It is essential that he sign and not forget the annex.
    (« signs and does not forget » est acceptable en anglais britannique courant,
    mais « forgets » après « does not » est fautif dans tous les registres.)
```
"""

M2_L3 = r"""
## Dire plus avec moins

Un anglais de niveau C1 évite les répétitions inutiles. Trois outils y contribuent : l'**ellipse** (on omet ce que le contexte permet de retrouver), la **substitution** (on remplace un groupe par un mot court) et les **propositions participiales** (on condense deux phrases en une).

## L'ellipse après un auxiliaire

En anglais, on s'arrête volontiers sur l'auxiliaire ou le modal, sans répéter le verbe :

```text
— Has the client replied?
— Not yet, but she should have by Friday.

We hoped to finish by May, but we didn't.
I'd like to help with the audit, but I'm afraid I can't.
— Could you send me the file? — Of course I will.
```

Avec un infinitif, on garde *to* seul : *— Would you like to join us? — I'd love to.*, *I didn't want to raise the issue, but I had to.*

> Piège : le français dit « je le pense », « je l'espère », « je le crains » ; l'anglais n'emploie pas *it* dans ces réponses. On dit *I think so*, *I hope so*, *I'm afraid so* (voir ci-dessous), jamais ~~*I think it*~~ ou ~~*I hope it*~~.

## La substitution : *one*, *so*, *not*, *do so*

| Outil | Remplace | Exemple |
|---|---|---|
| *one / ones* | un nom dénombrable | *The old contract was clearer than the new one.* |
| *so* | une proposition affirmative | *— Will the budget be approved? — I think so. / I hope so.* |
| *not* | une proposition négative | *— Is there a risk of delay? — I hope not. / I'm afraid not.* |
| *do so* | un groupe verbal (formel) | *Staff wishing to work remotely may do so on Fridays.* |
| *the same* | une action ou une demande | *Others are likely to do the same.* |
| *if so / if not* | une condition déjà exprimée | *Is the room available? If so, please book it. If not, let me know.* |

Remarquez les deux négations possibles : *I don't think so* (courant) et *I think not* (rare et très formel). Avec *hope* et *afraid*, seule la forme *not* est possible : *I hope not*, *I'm afraid not*.

## L'ellipse dans les comparaisons et les coordinations

```text
Costs are higher than (they were) last year.
The East team met its target; the West team did not (meet its target).
Some clients prefer email, others (prefer) phone calls.
```

## Le style télégraphique : un registre à part

Dans les messages internes rapides, le sujet (et parfois l'auxiliaire) disparaît : *Will confirm tomorrow.*, *Hope this helps.*, *Sounds good.*, *Attached the latest version.* C'est naturel entre collègues, mais déplacé dans un e-mail formel à un client. Au niveau C1, l'important est de **savoir quand** l'employer.

## Les propositions participiales

Elles condensent deux propositions en une et donnent un style soutenu, très fréquent dans les rapports.

| Forme | Exemple | Équivalent développé |
|---|---|---|
| participe présent | *Working closely with Legal, we drafted a new policy.* | *We worked closely with Legal and drafted…* |
| participe passé (passif) | *Once approved, the plan will be rolled out in March.* | *Once it has been approved, …* |
| participe parfait | *Having reviewed the figures, we recommend option B.* | *After we had reviewed the figures, …* |
| négatif | *Not having received a reply, we contacted the client again.* | *As we had not received a reply, …* |
| conjonction + participe | *When asked about the delay, the supplier declined to comment.* | *When he was asked…* |
| *Given* / *Provided* | *Given the delay, we must revise the budget.* | *Since there has been a delay, …* |

Les propositions relatives se réduisent de la même façon : *The figures (which are) quoted in the report are provisional.*, *Anyone (who is) wishing to attend should register by Friday.*

## Le piège du participe « en suspens »

Le sujet implicite du participe doit être **le même** que celui de la proposition principale. Sinon, la phrase devient absurde (*dangling participle*) :

```text
Fautif :   Having reviewed the figures, the budget was cut.
           (Le budget n'a pas relu les chiffres.)
Correct :  Having reviewed the figures, the board cut the budget.
Correct :  After the figures had been reviewed, the budget was cut.
```

Exceptions admises : quelques participes devenus prépositions ou conjonctions (*given*, *provided*, *considering*, *assuming*, *generally speaking*) : *Considering the circumstances, the result is good.*

## À retenir

- Ellipse : on s'arrête sur l'auxiliaire (*she should have*, *we didn't*) ou sur *to* (*I'd love to*).
- Substitution : *one(s)*, *so* / *not* (*I hope not*), *do so* (formel), *if so / if not*.
- Le style télégraphique (*Will confirm tomorrow*) est réservé aux échanges internes informels.
- Les participiales (*Having reviewed…*, *Once approved…*, *When asked…*) condensent et élèvent le registre.
- Le sujet du participe doit être celui de la principale, sauf *given*, *provided*, *considering*.

## Exercices

### Exercice 1 — Évitez les répétitions

Allégez : (a) *— Will the new version be ready on Monday? — I think the new version will be ready on Monday.* (b) *— Is there any problem with the invoice? — I hope there isn't any problem with the invoice.* (c) *We wanted to finish the audit before Christmas, but we couldn't finish the audit before Christmas.*

```solution-text
(a) — I think so.
(b) — I hope not.
(c) We wanted to finish the audit before Christmas, but we couldn't.
```

### Exercice 2 — Condensez avec une participiale

(a) *We analysed the survey results and then we decided to change supplier.* (b) *The proposal was approved by the board. It will be implemented in April.* (c) *She was asked about the budget. She said that it was under review.*

```solution-text
(a) Having analysed the survey results, we decided to change supplier.
(b) Approved by the board, the proposal will be implemented in April.
    (ou : Once approved by the board, … si l'approbation est à venir)
(c) When asked about the budget, she said that it was under review.
```

### Exercice 3 — Repérez le participe en suspens

Laquelle de ces phrases est fautive ? Corrigez-la. (a) *Having missed the train, the meeting started without me.* (b) *Given the circumstances, we have postponed the launch.* (c) *Looking at the figures again, I noticed an error.*

```solution-text
(a) est fautive : la réunion n'a pas raté le train.
    Correction : Having missed the train, I arrived after the meeting had started.
    (ou : Because I had missed the train, the meeting started without me.)
(b) est correcte : « given » fonctionne comme une préposition.
(c) est correcte : « I » est bien le sujet de « looking ».
```
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Votre directrice écrit à propos de votre plan de déploiement : « It's certainly an ambitious timeline. » Que comprenez-vous le plus probablement ?", None,
     ["Elle vous félicite pour votre audace.", "Elle doute que le calendrier soit tenable.",
      "Elle vous demande d'accélérer.", "Elle valide le calendrier sans réserve."], [1],
     "« ambitious » appliqué à un calendrier est une litote fréquente : l'auteur ne dit pas « irréaliste », mais le laisse entendre. "
     "« certainly » renforce la prudence plutôt que l'enthousiasme."),
    ("single", "Un collègue britannique dit, sur un ton neutre : « Your presentation was quite good. » Quel est le sens le plus probable ?", None,
     ["Elle était excellente.", "Elle était très originale.", "Elle était correcte, sans plus.", "Elle était mauvaise."], [2],
     "Avec un adjectif gradable comme « good », « quite » signifie en anglais britannique « assez » : l'appréciation est positive mais modérée."),
    ("multiple", "Quelles formules signalent souvent un agacement poli dans un e-mail ?", None,
     ["As per my previous email, …", "Just to clarify, …", "Hope you had a lovely weekend.", "Thanks in advance for your prompt reply."], [0, 1, 3],
     "« As per my previous email » rappelle que l'information a déjà été donnée, « Just to clarify » suggère une incompréhension, "
     "et « Thanks in advance for your prompt reply » met la pression. Souhaiter un bon week-end est simplement cordial."),
    ("true_false", "« You're quite right » signifie « Vous avez plutôt raison » (accord partiel).", None,
     ["Vrai", "Faux"], [1],
     "Avec un adjectif absolu comme « right », « quite » signifie « tout à fait » : c'est un accord complet."),
    ("single", "— Has the client signed the contract? — They were very positive about the demo. Que déduisez-vous ?", None,
     ["Le contrat n'est probablement pas encore signé.", "Le contrat est signé.",
      "Le client a refusé la démonstration.", "La démonstration a été annulée."], [0],
     "La réponse évite la question posée. Si le contrat était signé, rien n'empêcherait de le dire : ce silence est le message."),
    ("single", "Dans un rapport, laquelle de ces phrases est une interprétation et non un fait ?", None,
     ["Occupancy on anchor days averaged 85%.", "15 of the 22 new starters said they found it harder to ask for help.",
      "The small dip should not, in our view, be read as a decline.", "Satisfaction rose from 58% to 79%."], [2],
     "« in our view » signale un jugement des auteurs sur la signification d'un chiffre. Les autres phrases rapportent des données constatées."),
    ("single", "Vous devez retrouver en deux minutes le coût total d'un projet dans un rapport de quarante pages. Quelle stratégie de lecture adoptez-vous ?", None,
     ["Le skimming", "Le scanning", "La lecture analytique", "La lecture intégrale à voix haute"], [1],
     "Le scanning consiste à parcourir le texte à la recherche d'une information précise (un chiffre, un mot-clé). "
     "Le skimming vise l'idée générale."),
    ("multiple", "Quels procédés relèvent de la rhétorique d'un éditorial ?", None,
     ["La question rhétorique", "La concession suivie d'une réfutation",
      "La liste d'actions avec responsable et échéance", "L'emploi de mots connotés"], [0, 1, 3],
     "Questions rhétoriques, concession-réfutation et mots connotés orientent le lecteur. "
     "Une liste d'actions datées appartient au compte rendu de réunion, pas à l'éditorial."),
    ("single", "Dans un compte rendu, « After some discussion, it was agreed that… » indique le plus souvent :", None,
     ["une approbation immédiate et unanime", "qu'aucune décision n'a été prise",
      "que la réunion a été écourtée", "qu'un débat, parfois vif, a précédé la décision"], [3],
     "La formule est volontairement neutre, mais elle signale que la décision n'allait pas de soi. "
     "Si aucune décision n'avait été prise, on écrirait « No decision was reached »."),
    ("single", "Que signifie « ML undertook to circulate the draft training plan » ?", None,
     ["ML s'est engagée à diffuser le projet de plan de formation.", "ML a refusé de diffuser le plan.",
      "ML a déjà diffusé le plan.", "ML a confié la diffusion à un tiers."], [0],
     "« to undertake to do something » signifie s'engager à faire quelque chose. C'est une formule classique des comptes rendus pour attribuer une action."),
]

QUIZ_M2 = [
    ("single", "Complétez dans un registre formel : « The committee recommended that the CEO ___ the report in person. »", None,
     ["presents", "present", "to present", "presenting"], [1],
     "Après « recommend that », le subjonctif emploie la base verbale pour toutes les personnes : « that the CEO present », sans -s."),
    ("single", "Complétez : « It is essential that the personal data ___ deleted after the audit. » (registre formel)", None,
     ["be not", "doesn't be", "not be", "is not being"], [2],
     "Au subjonctif, la négation se forme avec « not » + base verbale, sans auxiliaire « do » : « that the data not be deleted »."),
    ("true_false", "« I suggest you to contact the supplier » est correct.", None,
     ["Vrai", "Faux"], [1],
     "« suggest » ne se construit pas avec un complément + infinitif. On dit « I suggest (that) you contact the supplier » ou « I suggest contacting the supplier »."),
    ("multiple", "Lesquelles de ces phrases sont correctes en anglais britannique ?", None,
     ["We recommend that he attend the meeting.", "We recommend that he should attend the meeting.",
      "We recommend that he attends the meeting.", "We recommend that he to attend the meeting."], [0, 1, 2],
     "Le subjonctif (attend), « should » + base et, dans un registre courant, l'indicatif (attends) sont tous admis en anglais britannique. "
     "« that he to attend » est agrammatical."),
    ("single", "Quelle nominalisation est correcte et naturelle pour « Because demand fell, we closed the site » ?", None,
     ["The fall in demand led to the closure of the site.", "The falling of the demand made close the site.",
      "Demand's fall closed us the site.", "The fall of demand has led the closing on the site."], [0],
     "« a fall in demand » (et non « of ») et « the closure of the site » sont les collocations attendues ; « led to » relie la cause et la conséquence."),
    ("single", "Quelle phrase est la plus naturelle ?", None,
     ["To meet the deadline was difficult for us.", "We found difficult to meet the deadline.",
      "We found it difficult to meet the deadline.", "We found that difficult meeting the deadline."], [2],
     "Avec « find / consider / make » + adjectif, l'anglais exige « it » comme objet provisoire, l'infinitif étant rejeté en fin de phrase (extraposition)."),
    ("single", "Laquelle de ces phrases est correcte ?", None,
     ["Having checked the contract, the error was obvious.", "Having checked the contract, we noticed an error.",
      "Having checked the contract, an error appeared.", "Checking the contract, the error was found by us."], [1],
     "Le sujet implicite du participe doit être le sujet de la principale. Seul « we » a pu vérifier le contrat ; "
     "dans les autres phrases, c'est l'erreur qui « vérifie » le contrat."),
    ("single", "— Will the merger go ahead? Vous souhaitez que non. Que répondez-vous ?", None,
     ["I hope not.", "I don't hope so.", "I hope no.", "I hope it not."], [0],
     "Avec « hope », la substitution négative se fait avec « not » : « I hope not ». « I don't hope so » n'est pas idiomatique."),
    ("multiple", "Quelles phrases mettent correctement un élément en relief ?", None,
     ["All we need is more time.", "The reason of the delay is because the parts arrived late.",
      "It was only when the auditors arrived that we realised the scale of the problem.",
      "Far from reducing costs, the merger has increased them."], [0, 2, 3],
     "« All… is », « It was only when… that » et « Far from + -ing » sont des structures emphatiques correctes. "
     "La deuxième phrase cumule deux fautes : « reason for » et « the reason is that »."),
    ("single", "Quel est l'effet de « did » dans « We did consider that option » ?", None,
     ["Il forme une question.", "Il marque une action future.",
      "Il est fautif : il faut écrire « We considered ».", "Il insiste sur le fait que l'option a bel et bien été envisagée."], [3],
     "Le « do » emphatique dans une phrase affirmative souligne la vérité de l'affirmation, souvent pour corriger une impression de l'interlocuteur."),
]

MODULES = [
    {
        "position": 1,
        "title": "Comprendre l'implicite et les textes longs",
        "description": "Ton, ironie, euphémismes et sous-entendus ; lecture analytique d'un rapport, d'un éditorial et d'un compte rendu.",
        "status": "published",
        "lessons": [
            ("comprendre-implicite", "Comprendre l'implicite",
             "Litote, euphémismes professionnels, ironie, agacement voilé et sous-entendus.", M1_L1, 80),
            ("lire-rapport-long", "Lire et analyser un rapport long",
             "Stratégies de lecture, structure d'un rapport, faits, interprétations et degrés de certitude.", M1_L2, 80),
            ("editorial-compte-rendu", "Éditorial et compte rendu de réunion",
             "Procédés rhétoriques, parti pris, formules des comptes rendus et tensions implicites.", M1_L3, 80),
        ],
        "quiz": ("Quiz — Comprendre l'implicite et les textes longs", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "La grammaire au service du style",
        "description": "Nominalisation, ordre de l'information, emphase, subjonctif formel, ellipse, substitution et participiales.",
        "status": "published",
        "lessons": [
            ("nominalisation-ordre-information", "Nominalisation et ordre de l'information",
             "Du verbe au nom, du connu au nouveau, extraposition et antéposition.", M2_L1, 80),
            ("emphase-subjonctif", "Emphase et subjonctif formel",
             "« do » emphatique, clivées avancées, intensifs et subjonctif mandatif.", M2_L2, 80),
            ("ellipse-substitution-participiales", "Ellipse, substitution et participiales",
             "Éviter les répétitions et condenser l'information sans perdre en clarté.", M2_L3, 80),
        ],
        "quiz": ("Quiz — La grammaire au service du style", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Cohésion, registre et lexique professionnel",
        "description": "Relier les idées, calibrer le registre et la diplomatie, maîtriser collocations et expressions idiomatiques.",
        "status": "published",
        "lessons": [
            ("cohesion-coherence", "Cohésion et cohérence",
             "Référence, connecteurs de niveau C1, signposting et structure du paragraphe.", _m35.M3_L1, 80),
            ("registre-diplomatie-feedback", "Registre, diplomatie et feedback",
             "Adoucir, exprimer un désaccord poli, dire non, donner et recevoir un feedback.", _m35.M3_L2, 80),
            ("collocations-idiomes", "Collocations et expressions idiomatiques",
             "Associations de mots, idiomes professionnels, jargon d'entreprise et faux amis.", _m35.M3_L3, 80),
        ],
        "quiz": ("Quiz — Cohésion, registre et lexique professionnel", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Réunions, présentations et négociation",
        "description": "Animer une réunion et en résumer les décisions, présenter avec impact, négocier avec méthode.",
        "status": "published",
        "lessons": [
            ("animer-reunion", "Animer une réunion et conclure",
             "Ouvrir, distribuer la parole, recentrer, obtenir une décision et la résumer.", _m35.M4_L1, 80),
            ("presenter-avec-impact", "Présenter avec impact",
             "Structure, signposting oral, commenter des données et gérer les questions.", _m35.M4_L2, 80),
            ("negocier", "Négocier",
             "Préparer, explorer les intérêts, proposer sous condition, refuser et conclure.", _m35.M4_L3, 80),
        ],
        "quiz": ("Quiz — Réunions, présentations et négociation", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Écrire en contexte professionnel",
        "description": "E-mails délicats, synthèse, proposition, note de recommandation et relecture ; mini-projet final.",
        "status": "published",
        "lessons": [
            ("emails-delicats", "E-mails délicats",
             "Refuser, relancer, annoncer une mauvaise nouvelle et présenter des excuses.", _m35.M5_L1, 80),
            ("synthese-proposition-recommandation", "Synthèse, proposition, recommandation et relecture",
             "Synthétiser des sources, executive summary, proposal, note de recommandation et révision.", _m35.M5_L2, 80),
            ("mini-projet-recommandation", "Mini-projet : du dossier à la recommandation",
             "Analyser un dossier fictif, rédiger une note de recommandation et préparer sa présentation orale.", _m35.M5_L3, 80),
        ],
        "quiz": ("Quiz — Écrire en contexte professionnel", _m35.QUIZ_M5),
    },
]
