"""Contenu de la formation « Espagnol pour débutants » (SMK Academy).

Explications en français (vouvoiement), exemples en espagnol d'Espagne avec traduction ;
les principales différences avec l'Amérique latine sont signalées.
Niveau visé : A1 du CECRL (avec des ouvertures vers A2), pour des francophones grands débutants.
Blocs ```text pour les exemples et dialogues, ```solution-text pour les corrections.
`scripts/build_seed.py --content espagnol_debutant --json` produit content/build/espagnol-debutant.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("espagnol_debutant_m3_m5", _Path(__file__).with_name("espagnol_debutant_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "espagnol-debutant",
    "title": "Espagnol pour débutants",
    "subtitle": "Les bases pour communiquer en espagnol.",
    "description": (
        "Commencez l'espagnol à partir de zéro : prononcer correctement, saluer, vous présenter, parler de "
        "votre famille et de votre quotidien, dire l'heure et la date, exprimer vos goûts, poser des questions, "
        "commander au restaurant, faire des achats, prendre les transports et demander votre chemin. "
        "Chaque leçon explique la grammaire en français, donne des exemples en espagnol d'Espagne traduits, "
        "des repères de prononciation, les différences avec l'Amérique latine et les faux amis à éviter. "
        "Des exercices corrigés, un quiz par module et un mini-projet final vous amènent à tenir un dialogue complet."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Espagnol",
    "cover_label": "ES",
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
    "position": 61,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas : sons, salutations et présentations
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Bienvenue dans votre première leçon d'espagnol

Cette formation correspond au niveau **A1** du CECRL (Cadre européen commun de référence pour les langues), avec quelques ouvertures vers le niveau A2 : comprendre et utiliser des phrases simples de la vie quotidienne, vous présenter, poser des questions et vous débrouiller au restaurant, dans un magasin ou en voyage. Aucune connaissance préalable n'est nécessaire.

Quelques repères valables pour toute la formation :

- **Espagnol d'Espagne.** Les exemples suivent l'usage de l'Espagne (on parle aussi de « castillan », *castellano*). L'espagnol d'Amérique latine est tout aussi correct, et les hispanophones des deux côtés de l'Atlantique se comprennent sans difficulté. Les principales différences sont présentées ci-dessous, puis signalées au fil des leçons.
- **Traductions.** Les exemples sont suivis de leur traduction en français.
- **Prononciation.** Il n'y a pas d'audio : les sons sont décrits avec des repères français entre guillemets. La syllabe sur laquelle on appuie est écrite en MAJUSCULES : *hola* se dit « O-la ». Ce sont des **approximations** pour démarrer, pas une transcription exacte.
- **Méthode.** Lisez chaque exemple **à voix haute**, plusieurs fois. C'est le moyen le plus rapide de progresser.

## Espagne et Amérique latine : les différences à connaître

| Point | Espagne | Amérique latine (la plupart des pays) |
|---|---|---|
| « vous » pluriel entre amis | *vosotros* : *¿Habláis español?* | *ustedes* : *¿Hablan español?* |
| *c* devant e, i, et la lettre *z* | son du *th* anglais : *gracias* « GRA-thias » | son « s » : « GRA-ssias » (c'est le **seseo**) |
| voiture | *el coche* | *el carro*, *el auto* |
| téléphone portable | *el móvil* | *el celular* |
| ordinateur | *el ordenador* | *la computadora* |
| jus de fruits | *el zumo* | *el jugo* |
| pomme de terre | *la patata* | *la papa* |
| prendre (le bus) | *coger el autobús* | *tomar el autobús* |

> Attention : le verbe *coger* (prendre, attraper) est tout à fait neutre en Espagne, mais il est grossier dans plusieurs pays d'Amérique latine. Là-bas, dites *tomar*.

Le *seseo* existe aussi aux Canaries et dans une partie de l'Andalousie, et les Canariens emploient *ustedes* comme en Amérique. Dans certains pays (Argentine, Uruguay…), on utilise *vos* à la place de *tú* : vous le reconnaîtrez si vous l'entendez, mais nous ne l'utiliserons pas.

## Une bonne nouvelle : l'espagnol se lit comme il s'écrit

À de rares exceptions près, une lettre se prononce toujours de la même manière. Une fois les règles de cette leçon connues, vous pouvez lire à voix haute n'importe quel mot, même inconnu. Et toutes les lettres se prononcent, y compris en fin de mot (sauf le *h*).

## Les cinq voyelles

| Lettre | Son | Exemple | Repère |
|---|---|---|---|
| a | « a » | *casa* (maison) | « CA-ssa » |
| e | « é », jamais muet | *leche* (lait) | « LÉ-tché » |
| i | « i » | *sí* (oui) | « si » |
| o | « o » | *foto* (photo) | « FO-to » |
| u | « ou » | *luna* (lune) | « LOU-na » |

Trois pièges pour les francophones :

- Le **e final se prononce** : *noche* (nuit) « NO-tché », *grande* (grand) « GRAN-dé ».
- Le **u se dit « ou »** : *mucho* (beaucoup) « MOU-tcho ».
- Il n'y a **pas de voyelles nasales** : *un* se dit « oun », *pan* (pain) « pann », *bien* « biènn ». On entend bien le *n*.

Quand deux voyelles se suivent, on prononce les deux : *auto* « AOU-to », *euro* « É-ou-ro », *bueno* (bon) « BOUÉ-no ».

## Les consonnes qui diffèrent du français

| Lettre | Son | Exemples |
|---|---|---|
| b et v | les deux se disent « b » | *vino* (vin) « BI-no », *bien* |
| c + a, o, u | « k » | *café*, *cosa* (chose) |
| c + e, i | *th* anglais (Espagne) ou « s » (Amérique) | *cena* (dîner), *cine* (cinéma) |
| z | comme *c* + e, i | *zumo* (jus), *azul* (bleu) |
| ch | « tch » | *chocolate*, *mucho* |
| g + a, o, u | g dur, comme « gare » | *gato* (chat), *amigo* (ami) |
| g + e, i | la *jota* (voir plus bas) | *gente* (les gens), *girar* (tourner) |
| gu + e, i | g dur, le u ne se prononce pas | *guitarra*, *guerra* (guerre) |
| gü + e, i | « gou » : le tréma fait prononcer le u | *pingüino* (pingouin) « pin-GOUI-no » |
| h | toujours **muet** | *hola* « O-la », *hotel* « o-TÈL » |
| j | la *jota* | *jamón* (jambon), *Juan* |
| ll | « y » de « yeux » | *calle* (rue) « CA-yé », *llamar* (appeler) |
| ñ | « gn » de « montagne » | *España* « es-PA-gna », *mañana* (demain) |
| qu + e, i | « k », le u ne se prononce pas | *queso* (fromage) « KÉ-sso », *aquí* (ici) « a-KI » |
| s | toujours « ss », jamais « z » | *casa* « CA-ssa », *mesa* (table) « MÉ-ssa » |
| x | « ks » | *taxi*, *examen* |
| y | comme *ll* ; seul, *y* (et) se dit « i » | *yo* (je) « yo » |

Le *d* en fin de mot est très faible, presque muet : *Madrid*, *ciudad* (ville). Le nom *México* s'écrit avec un *x* mais se prononce avec la *jota* : « MÉ-ji-co ».

> En Argentine et en Uruguay, *ll* et *y* se prononcent souvent comme le « ch » ou le « j » français : *calle* « CA-ché ». C'est normal, ce n'est pas une erreur.

## La jota : un son nouveau

Le son du *j* (et du *g* devant e, i) n'existe pas en français. Repère : c'est un souffle **rauque**, produit au fond de la gorge, proche du *ch* allemand de *Bach*, ou d'un « r » français très raclé et sans voix.

```text
jamón       ja-MONN       jambon
trabajo     tra-BA-jo     travail
joven       JO-bén        jeune
gente       JÉN-té        les gens
Jorge       JOR-jé        (prénom)
```

En Amérique latine et dans le sud de l'Espagne, la *jota* est souvent plus douce, proche d'un simple « h » expiré.

## Le r simple et le r roulé

L'espagnol a deux sons r, et ils distinguent des mots :

- **r simple** (entre deux voyelles ou en fin de mot) : la pointe de la langue tape **une seule fois** derrière les dents du haut, très vite, un peu comme un « d » très bref. *pero* (mais), *caro* (cher), *hablar* (parler).
- **r roulé** (écrit *rr*, ou *r* en début de mot, ou après *n*, *l*, *s*) : la pointe de la langue vibre plusieurs fois. *perro* (chien), *rojo* (rouge), *Roma*, *Enrique*.

```text
pero  « PÉ-ro »   mais         perro  « PÉ-rro »  chien
caro  « CA-ro »   cher         carro  « CA-rro »  chariot (voiture en Amérique)
```

> Si vous n'arrivez pas encore à rouler le r, ce n'est pas grave : faites au moins un r court pour *pero* et un r plus long et plus appuyé pour *perro*. On vous comprendra.

## L'accent tonique et les accents écrits

Dans chaque mot, une syllabe est prononcée **plus fort**. Trois règles permettent de la trouver :

1. Le mot se termine par une **voyelle**, **n** ou **s** → on appuie sur l'**avant-dernière** syllabe : *CA-sa*, *HA-blan*, *LI-bros*.
2. Le mot se termine par une **autre consonne** → on appuie sur la **dernière** syllabe : *ha-BLAR*, *ciu-DAD*, *es-pa-ÑOL*.
3. Si le mot ne suit pas ces règles, un **accent écrit** (toujours aigu : á, é, í, ó, ú) indique la syllabe accentuée : *ca-FÉ*, *can-CIÓN*, *ÁR-bol*, *te-LÉ-fo-no*, *LÁ-piz* (crayon).

L'accent écrit **ne change pas le son** de la voyelle : *é* se prononce comme *e*. Il indique seulement où appuyer. Il distingue aussi certains mots courts : *tú* (toi) / *tu* (ton), *él* (il) / *el* (le), *sí* (oui) / *si* (si), et les mots interrogatifs : *¿qué?* (quoi ?), *¿cómo?* (comment ?), *¿dónde?* (où ?).

> L'accent écrit peut apparaître ou disparaître au pluriel pour respecter les règles : *canción* → *canciones*, *joven* → *jóvenes*. Il se garde sur les majuscules : *Álvaro*, *Ángela*.

## Les signes ¿ et ¡

L'espagnol ouvre les questions et les exclamations par un signe **à l'envers** :

```text
¿Cómo te llamas?          Comment t'appelles-tu ?
¡Hola!                    Bonjour ! / Salut !
Y tú, ¿de dónde eres?     Et toi, d'où es-tu ?
```

Le signe d'ouverture se place là où commence réellement la question, parfois au milieu de la phrase.

## L'alphabet : épeler son nom

L'alphabet espagnol compte **27 lettres** : celles du français plus le *ñ*. Noms des lettres : a, be, ce, de, e, efe, ge, hache, i, jota, ka, ele, eme, ene, eñe, o, pe, cu, erre, ese, te, u, uve, uve doble (w), equis (x), ye (y), zeta. Attention : *e* se dit « é », *g* « jé » (avec la *jota*), *j* « JO-ta », *u* « ou ».

```text
— ¿Cómo se escribe tu apellido?     — Comment s'écrit ton nom de famille ?
— Se escribe D-U-P-O-N-T.           — Ça s'écrit D-U-P-O-N-T.
  « dé - ou - pé - o - éné - té »
```

En Amérique latine, on entend souvent « be larga » pour *b*, « ve corta » pour *v* et « doble ve » ou « doble u » pour *w*.

## À retenir

- Exemples en espagnol d'Espagne ; en Amérique latine : *ustedes* au lieu de *vosotros*, *seseo*, et un vocabulaire parfois différent (*coche* / *carro*, *móvil* / *celular*).
- Toutes les lettres se prononcent, sauf le *h* ; le *e* final se prononce ; le *u* se dit « ou » ; pas de voyelles nasales.
- *j* et *g* + e, i = la *jota* ; *ll* = « y » ; *ñ* = « gn » ; *c* + e, i et *z* = *th* anglais en Espagne.
- *r* simple (*pero*) et *r* roulé (*perro*, *rojo*) distinguent des mots.
- Accent tonique : avant-dernière syllabe après voyelle, n, s ; dernière syllabe après une autre consonne ; sinon accent écrit.
- Questions et exclamations s'ouvrent par ¿ et ¡.

## Exercices

### Exercice 1 — Où appuyer ?

Indiquez la syllabe accentuée et la règle qui s'applique : (a) *hablar* (b) *mesa* (c) *ciudad* (d) *teléfono* (e) *examen* (f) *canción* (g) *lápiz* (h) *hablan*.

```solution-text
(a) ha-BLAR      → finit par r (consonne) : dernière syllabe
(b) ME-sa        → finit par une voyelle : avant-dernière
(c) ciu-DAD      → finit par d : dernière syllabe
(d) te-LÉ-fo-no  → accent écrit
(e) e-XA-men     → finit par n : avant-dernière (pas d'accent écrit)
(f) can-CIÓN     → finit par n mais accentué à la fin : accent écrit obligatoire
(g) LÁ-piz       → finit par z mais accentué avant : accent écrit obligatoire
(h) HA-blan      → finit par n : avant-dernière
```

### Exercice 2 — Quel son ?

Classez ces mots selon le son de leur *g* ou de leur *j* : g dur ou *jota* ? *gato*, *gente*, *jamón*, *guitarra*, *girar*, *amigo*, *joven*, *agua*.

```solution-text
g dur : gato, guitarra, amigo, agua   (g + a, o, u, ou gu + i)
jota  : gente, girar, jamón, joven    (g + e, i, ou j)
```

### Exercice 3 — Lisez à voix haute

Lisez ces mots en appliquant les règles, puis vérifiez avec les repères : *hola*, *España*, *calle*, *queso*, *perro*, *pero*, *zumo*, *noche*.

```solution-text
hola    « O-la »       (h muet)
España  « es-PA-gna »  (ñ = gn)
calle   « CA-yé »      (ll = y, e final prononcé)
queso   « KÉ-sso »     (qu = k, s = ss)
perro   « PÉ-rro »     (r roulé)
pero    « PÉ-ro »      (r simple)
zumo    « THOU-mo » en Espagne, « SOU-mo » en Amérique
noche   « NO-tché »    (ch = tch, e final prononcé)
```
"""

M1_L2 = r"""
## Dire bonjour

| Espagnol | Quand l'utiliser | Traduction |
|---|---|---|
| *¡Hola!* | à tout moment, très courant | Bonjour ! / Salut ! |
| *Buenos días.* | le matin, jusqu'au déjeuner | Bonjour. |
| *Buenas tardes.* | l'après-midi, jusqu'à la tombée du jour | Bonjour. |
| *Buenas noches.* | le soir **et** la nuit | Bonsoir. / Bonne nuit. |

Remarques utiles :

- *¡Hola!* convient dans presque toutes les situations, même avec des inconnus. On le combine souvent : *¡Hola, buenos días!*
- En Espagne, le déjeuner est tardif (souvent vers 14 h) : on dit donc *buenos días* plus longtemps qu'en France, et *buenas tardes* jusqu'au soir.
- *Buenas noches* sert à la fois pour saluer en arrivant le soir et pour prendre congé avant d'aller dormir.
- Remarquez l'accord : *buenos días* (masculin pluriel, car *día* est masculin) mais *buenas tardes*, *buenas noches* (féminin pluriel).

## Dire au revoir

```text
Adiós.               Au revoir. / Adieu (sans valeur dramatique).
Hasta luego.         À plus tard. / Au revoir (très courant).
Hasta mañana.        À demain.
Hasta pronto.        À bientôt.
Nos vemos.           On se voit. / À plus.
¡Que tengas un buen día!   Bonne journée ! (à quelqu'un que vous tutoyez)
```

> *Hasta luego* s'emploie même quand on ne compte pas revoir la personne le jour même : c'est la formule passe-partout pour quitter un commerçant ou un collègue.

## Demander des nouvelles

```text
— ¡Hola, Lucía! ¿Qué tal?        — Salut, Lucía ! Ça va ?
— Bien, gracias. ¿Y tú?          — Bien, merci. Et toi ?
— Muy bien.                      — Très bien.
```

| Question | Registre |
|---|---|
| *¿Qué tal?* | courant, entre collègues ou amis |
| *¿Cómo estás?* | « Comment vas-tu ? » (tutoiement) |
| *¿Cómo está usted?* | « Comment allez-vous ? » (vouvoiement) |

| Réponse | Traduction |
|---|---|
| *Muy bien, gracias.* | Très bien, merci. |
| *Bien.* | Bien. |
| *Regular.* / *Así así.* | Bof. / Comme ci comme ça. |
| *Fatal.* | Très mal. (familier) |

Le verbe utilisé ici est *estar* (être, pour un état) : *estoy bien*, je vais bien. Vous le verrez en détail au module 2.

## Tú ou usted ? Vosotros ou ustedes ?

L'espagnol distingue, comme le français, le tutoiement et le vouvoiement, mais avec **quatre** formes :

| | Familier | Poli |
|---|---|---|
| une personne | *tú* | *usted* |
| plusieurs personnes | *vosotros* / *vosotras* (Espagne) | *ustedes* |

Deux points importants :

- *Usted* et *ustedes* se conjuguent comme **il / elle** et **ils / elles** (3e personne) : *¿Cómo está usted?* (et non *estás*). À l'écrit, on les abrège souvent en *Ud.* et *Uds.*
- En Espagne, on tutoie plus vite qu'en France : entre collègues, entre jeunes, souvent avec les commerçants. On garde *usted* avec les personnes âgées, dans un cadre officiel ou très formel. En Amérique latine, *ustedes* sert pour tous les pluriels, familiers ou polis, et *usted* est souvent plus fréquent qu'en Espagne.

> Dans le doute, commencez par *usted* : personne ne vous le reprochera, et votre interlocuteur vous proposera vite de le tutoyer (*Puedes tutearme*, « Tu peux me tutoyer »).

## Dire son nom

```text
— ¿Cómo te llamas?               — Comment t'appelles-tu ?
— Me llamo Claire. ¿Y tú?        — Je m'appelle Claire. Et toi ?
— Me llamo Javier. Encantado.    — Je m'appelle Javier. Enchanté.
— Encantada.                     — Enchantée.
```

- *Me llamo…* : « je m'appelle… ». On peut aussi dire *Soy Claire* (« Je suis Claire »).
- Version polie : *¿Cómo se llama usted?* — Comment vous appelez-vous ?
- *Encantado* (si vous êtes un homme) / *Encantada* (si vous êtes une femme) : « enchanté(e) ». L'adjectif s'accorde avec **la personne qui parle**. *Mucho gusto* (« très heureux ») ne varie pas.
- *el nombre* = le prénom ; *el apellido* = le nom de famille. En Espagne, chacun porte en général deux noms de famille : celui de son père et celui de sa mère (*Javier Ruiz Moreno*).

> Faux ami : *el nombre* veut dire « le prénom » ou « le nom », pas « le nombre ». Le nombre se dit *el número*.

## Dire d'où l'on vient

```text
— ¿De dónde eres?                — D'où es-tu ?
— Soy de Francia, de Lyon.       — Je suis de France, de Lyon.
— Entonces eres francesa.        — Alors tu es française.
— Sí, soy francesa. ¿Y tú?       — Oui, je suis française. Et toi ?
— Soy español, de Sevilla.       — Je suis espagnol, de Séville.
```

| Pays | Masculin | Féminin |
|---|---|---|
| Francia | francés | francesa |
| España | español | española |
| Bélgica | belga | belga |
| Suiza | suizo | suiza |
| Canadá | canadiense | canadiense |
| Marruecos | marroquí | marroquí |
| Argelia | argelino | argelina |
| Alemania | alemán | alemana |
| Inglaterra | inglés | inglesa |
| Italia | italiano | italiana |
| México | mexicano | mexicana |

Les nationalités et les langues s'écrivent **sans majuscule**, comme en français : *soy francés*, *hablo español*. L'accent écrit disparaît au féminin, car le mot se termine alors par une voyelle : *francés* → *francesa*, *alemán* → *alemana*.

## Les mots de politesse

| Espagnol | Traduction | Usage |
|---|---|---|
| *por favor* | s'il vous plaît | pour demander |
| *gracias* / *muchas gracias* | merci / merci beaucoup | |
| *de nada* | de rien | réponse à *gracias* |
| *perdón* / *perdone* | pardon / excusez-moi | pour s'excuser ou attirer l'attention (*perdone* : vouvoiement) |
| *perdona* | excuse-moi | même chose en tutoyant |
| *lo siento* | je suis désolé(e) | regret sincère |
| *¿Cómo?* / *¿Perdón?* | Pardon ? Comment ? | pour faire répéter |

```text
Perdone, ¿dónde está la estación?   Excusez-moi, où est la gare ?
Lo siento, no hablo bien español.   Je suis désolé(e), je ne parle pas bien espagnol.
¿Puede repetir, por favor?          Pouvez-vous répéter, s'il vous plaît ?
Más despacio, por favor.            Plus lentement, s'il vous plaît.
```

## Un premier dialogue complet

```text
Javier: ¡Hola, buenas tardes!
Claire: ¡Hola! ¿Qué tal?
Javier: Muy bien. Me llamo Javier. ¿Y tú, cómo te llamas?
Claire: Me llamo Claire. Encantada.
Javier: Encantado. ¿De dónde eres, Claire?
Claire: Soy francesa, de Lyon. ¿Y tú?
Javier: Soy de Valencia. Bueno, hasta luego.
Claire: ¡Hasta luego!
```

Traduction : « — Bonjour ! — Bonjour ! Ça va ? — Très bien. Je m'appelle Javier. Et toi, comment t'appelles-tu ? — Je m'appelle Claire. Enchantée. — Enchanté. D'où es-tu, Claire ? — Je suis française, de Lyon. Et toi ? — Je suis de Valence. Bon, à plus tard. — À plus tard ! »

## À retenir

- *¡Hola!* partout ; *buenos días*, *buenas tardes*, *buenas noches* (ce dernier sert aussi à dire bonsoir).
- *Adiós*, *hasta luego* (le plus courant), *hasta mañana*, *hasta pronto*.
- *¿Qué tal? / ¿Cómo estás?* — *Bien, gracias. ¿Y tú?*
- *tú / usted* pour une personne ; *vosotros / ustedes* pour plusieurs ; *usted(es)* se conjugue à la 3e personne.
- *Me llamo…*, *Soy de…*, *Encantado / Encantada*.
- Nationalités et langues sans majuscule ; *francés* → *francesa*.

## Exercices

### Exercice 1 — Que dites-vous ?

Que dites-vous dans chaque situation ? (a) Vous entrez dans une boulangerie à 10 h. (b) Vous quittez des amis à 23 h. (c) Vous rencontrez quelqu'un pour la première fois (vous êtes une femme). (d) Vous n'avez pas compris. (e) On vous dit *gracias*.

```solution-text
(a) ¡Hola, buenos días!
(b) ¡Buenas noches! / ¡Hasta mañana!
(c) Encantada. (ou Mucho gusto.)
(d) ¿Cómo? / ¿Perdón? ¿Puede repetir, por favor?
(e) De nada.
```

### Exercice 2 — Tutoiement ou vouvoiement

Transformez ces questions au vouvoiement (*usted*) : (a) *¿Cómo te llamas?* (b) *¿De dónde eres?* (c) *¿Cómo estás?*

```solution-text
(a) ¿Cómo se llama usted?
(b) ¿De dónde es usted?
(c) ¿Cómo está usted?
Le verbe passe à la 3e personne du singulier, comme avec « él » ou « ella ».
```

### Exercice 3 — Les nationalités

Complétez : (a) Ana es de Madrid. Es ___. (b) Hans es de Berlín. Es ___. (c) Sophie es de Bruselas. Es ___. (d) Emma es de Londres. Es ___.

```solution-text
(a) española
(b) alemán
(c) belga (invariable)
(d) inglesa (l'accent de « inglés » disparaît au féminin)
```
"""

M1_L3 = r"""
## Les pronoms sujets

| Espagnol | Français |
|---|---|
| yo | je |
| tú | tu |
| él / ella / usted | il / elle / vous (poli, une personne) |
| nosotros / nosotras | nous (masculin ou mixte / féminin) |
| vosotros / vosotras | vous (familier, plusieurs personnes ; Espagne) |
| ellos / ellas / ustedes | ils / elles / vous (poli, ou tout pluriel en Amérique) |

**Le pronom sujet est le plus souvent omis.** La terminaison du verbe suffit à savoir qui parle : *soy francés* = « je suis français ». On ajoute le pronom seulement pour insister ou pour lever une ambiguïté : *Yo soy francés, y ella es belga* (« Moi, je suis français, et elle est belge »).

> Un groupe mixte prend le masculin : *nosotros* pour un homme et une femme, *nosotras* seulement si le groupe est entièrement féminin.

## Le verbe *ser* (être) au présent

| Pronom | *ser* | Exemple |
|---|---|---|
| yo | soy | Soy Claire. — Je suis Claire. |
| tú | eres | Eres muy simpático. — Tu es très sympathique. |
| él / ella / usted | es | Es de Sevilla. — Il / Elle est de Séville. |
| nosotros / nosotras | somos | Somos estudiantes. — Nous sommes étudiants. |
| vosotros / vosotras | sois | ¿Sois franceses? — Vous êtes français ? |
| ellos / ellas / ustedes | son | Son amigos. — Ce sont des amis. |

*Ser* sert à dire **qui** l'on est : identité, nationalité, origine, profession, caractère. L'espagnol a un deuxième verbe « être », *estar*, pour les états et la localisation : la différence est expliquée au module 2.

## Négation et question

La négation se forme avec **no** placé **devant le verbe** ; il n'y a pas de deuxième mot comme « pas ».

```text
No soy español.            Je ne suis pas espagnol.
No es de Madrid.           Il n'est pas de Madrid.
```

Pour poser une question fermée, on garde l'ordre des mots et on **monte l'intonation** en fin de phrase. À l'écrit, on encadre avec ¿ ?.

```text
¿Eres estudiante?          Tu es étudiant(e) ?
— Sí, soy estudiante.      — Oui, je suis étudiant(e).
— No, no soy estudiante.   — Non, je ne suis pas étudiant(e).
```

Dans *No, no soy…*, le premier *no* répond « non », le second fait la négation du verbe.

## Dire sa profession

Comme en français, on ne met **pas d'article** devant une profession après *ser* : *Soy profesora* (« Je suis professeure »).

| Masculin | Féminin | Traduction |
|---|---|---|
| profesor | profesora | professeur |
| médico | médica | médecin |
| enfermero | enfermera | infirmier / infirmière |
| ingeniero | ingeniera | ingénieur(e) |
| camarero | camarera | serveur / serveuse |
| abogado | abogada | avocat(e) |
| estudiante | estudiante | étudiant(e) |
| periodista | periodista | journaliste |

```text
— ¿A qué te dedicas?           — Qu'est-ce que tu fais dans la vie ?
— Soy enfermera. ¿Y tú?        — Je suis infirmière. Et toi ?
— Soy estudiante de Derecho.   — Je suis étudiant en droit.
```

*¿A qué te dedicas?* (littéralement « À quoi te consacres-tu ? ») est la manière la plus naturelle de demander le métier. Version polie : *¿A qué se dedica usted?*

## Le verbe *tener* (avoir)

| Pronom | *tener* |
|---|---|
| yo | tengo |
| tú | tienes |
| él / ella / usted | tiene |
| nosotros / nosotras | tenemos |
| vosotros / vosotras | tenéis |
| ellos / ellas / ustedes | tienen |

*Tener* est irrégulier : retenez *tengo* à la 1re personne, et le *ie* de *tienes, tiene, tienen*.

```text
Tengo dos hermanos.            J'ai deux frères (ou frères et sœurs).
¿Tienes coche?                 Tu as une voiture ?
No tenemos tiempo.             Nous n'avons pas le temps.
```

**L'âge se dit avec *tener*** : *Tengo treinta años* (« J'ai trente ans »). On ne peut pas omettre *años*.

```text
— ¿Cuántos años tienes?        — Quel âge as-tu ?
— Tengo veinticinco años.      — J'ai vingt-cinq ans.
```

*Tener* sert aussi pour des sensations, comme en français : *tengo hambre* (j'ai faim), *tengo sed* (j'ai soif), *tengo frío* (j'ai froid), *tengo calor* (j'ai chaud), *tengo sueño* (j'ai sommeil). Pour insister, on ajoute *mucho / mucha* : *tengo mucha hambre*, *tengo mucho frío* (*hambre* est féminin, *frío* masculin).

## Les nombres de 0 à 100

| | | | |
|---|---|---|---|
| 0 cero | 6 seis | 12 doce | 18 dieciocho |
| 1 uno | 7 siete | 13 trece | 19 diecinueve |
| 2 dos | 8 ocho | 14 catorce | 20 veinte |
| 3 tres | 9 nueve | 15 quince | 21 veintiuno |
| 4 cuatro | 10 diez | 16 dieciséis | 22 veintidós |
| 5 cinco | 11 once | 17 diecisiete | 23 veintitrés |

De 16 à 29, les nombres s'écrivent **en un seul mot** : *dieciséis*, *veinticuatro*, *veintiocho*. Attention aux accents écrits : *dieciséis*, *veintidós*, *veintitrés*, *veintiséis*.

| Dizaines | |
|---|---|
| 30 treinta | 70 setenta |
| 40 cuarenta | 80 ochenta |
| 50 cincuenta | 90 noventa |
| 60 sesenta | 100 cien |

À partir de 31, on relie avec ***y*** (« et ») : *treinta y uno* (31), *cuarenta y cinco* (45), *noventa y nueve* (99). Contrairement au français, il n'y a pas de « soixante-dix » ni de « quatre-vingts » : *setenta* (70), *ochenta* (80), *noventa* (90) sont réguliers, comme le *septante* et le *nonante* de Belgique et de Suisse.

> *Uno* devient *un* devant un nom masculin et *una* devant un nom féminin : *un hermano*, *una hermana*, *veintiún años* (avec accent écrit), *treinta y un años*, *veintiuna personas*.

## Le numéro de téléphone

En Espagne, on dit souvent le numéro par **groupes** : chiffre par chiffre ou par paires.

```text
— ¿Cuál es tu número de teléfono?     — Quel est ton numéro de téléphone ?
— Es el 612 48 30 75.                 — C'est le 612 48 30 75 (numéro fictif).
  « seis, uno, dos – cuarenta y ocho – treinta – setenta y cinco »
```

## À retenir

- Le pronom sujet est généralement omis : *soy*, *tengo*, *es*.
- *ser* : soy, eres, es, somos, sois, son — identité, nationalité, profession.
- Négation : *no* devant le verbe. Question fermée : même ordre, intonation montante.
- Profession sans article : *Soy médico*.
- *tener* : tengo, tienes, tiene, tenemos, tenéis, tienen — l'âge : *Tengo 30 años*.
- 16 à 29 en un mot (*veintidós*) ; à partir de 31, *y* : *treinta y dos*. *Un* devant un nom masculin.

## Exercices

### Exercice 1 — *ser* ou *tener* ?

Complétez avec la bonne forme : (a) Nosotros ___ franceses. (b) ¿Cuántos años ___ tú? (c) Ella ___ médica. (d) Yo ___ dos hijos. (e) ¿Vosotros ___ de Barcelona? (f) Mis amigos ___ mucha hambre.

```solution-text
(a) somos
(b) tienes
(c) es
(d) tengo
(e) sois
(f) tienen
```

### Exercice 2 — Écrivez les nombres en lettres

(a) 15 (b) 21 (c) 37 (d) 46 (e) 72 (f) 100 (g) 26

```solution-text
(a) quince
(b) veintiuno
(c) treinta y siete
(d) cuarenta y seis
(e) setenta y dos
(f) cien
(g) veintiséis
```

### Exercice 3 — Votre fiche

Répondez par des phrases complètes : (a) ¿Cómo te llamas? (b) ¿De dónde eres? (c) ¿Cuántos años tienes? (d) ¿A qué te dedicas? (e) ¿Tienes hermanos?

```solution-text
Exemple de réponse :
(a) Me llamo Thomas.
(b) Soy francés, de Nantes.
(c) Tengo treinta y cuatro años.
(d) Soy ingeniero.
(e) Sí, tengo una hermana. / No, no tengo hermanos.
Vérifiez : pas de pronom « yo » obligatoire, « años » après l'âge, pas d'article devant le métier.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Les mots et les descriptions
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Masculin ou féminin ?

Comme en français, chaque nom espagnol a un genre : masculin ou féminin. Bonne nouvelle : la terminaison aide beaucoup.

| Terminaison | Genre le plus fréquent | Exemples |
|---|---|---|
| -o | masculin | *el libro* (le livre), *el vaso* (le verre) |
| -a | féminin | *la casa* (la maison), *la mesa* (la table) |
| -ción, -sión | féminin | *la estación* (la gare), *la canción* (la chanson) |
| -dad, -tad | féminin | *la ciudad* (la ville), *la amistad* (l'amitié) |
| -or | masculin (souvent) | *el color* (la couleur), *el ordenador* (l'ordinateur) |
| -e ou autre consonne | à apprendre avec le mot | *el coche* (la voiture), *la leche* (le lait), *el hotel* |

Quelques exceptions très courantes à mémoriser :

- masculins en -a : *el día* (le jour), *el mapa* (la carte), *el problema* (le problème), *el idioma* (la langue), *el sofá* ;
- féminins en -o : *la mano* (la main), *la foto* (la photo), *la moto*, *la radio* ;
- *la flor* (la fleur) est féminine malgré sa terminaison en -or.

> Apprenez toujours un nom **avec son article** : *el coche*, *la leche*. C'est le meilleur moyen de retenir le genre.

## Quand le genre diffère du français

Le genre espagnol correspond souvent au français, mais pas toujours. Ces mots fréquents sont des pièges :

| Espagnol | Français |
|---|---|
| *la leche* | le lait |
| *la sal* | le sel |
| *la miel* | le miel |
| *la nariz* | le nez |
| *la sangre* | le sang |
| *el color* | la couleur |
| *el coche* | la voiture |
| *el equipo* | l'équipe |
| *el dolor* | la douleur |
| *el diente* | la dent |

## Les articles

| | Masculin | Féminin |
|---|---|---|
| défini singulier | *el* libro | *la* casa |
| défini pluriel | *los* libros | *las* casas |
| indéfini singulier | *un* libro | *una* casa |
| indéfini pluriel | *unos* libros | *unas* casas |

Deux contractions **obligatoires** : *a + el = al* et *de + el = del*. Il n'y en a pas avec *la*, *los*, *las*.

```text
Voy al mercado.            Je vais au marché.
Vengo del trabajo.         Je reviens du travail.
Voy a la playa.            Je vais à la plage. (pas de contraction)
```

Remarque : *el* (article, sans accent) ne se confond pas avec *él* (pronom « il », avec accent).

> Les noms féminins qui commencent par un *a* ou *ha* **accentués** prennent *el* au singulier, pour éviter deux « a » qui se suivent : *el agua* (l'eau), *el aula* (la salle de classe). Ils restent féminins : *el agua fría* (l'eau froide), *las aguas*.

Différences d'usage avec le français :

- Avec *señor* / *señora*, on met l'article quand on parle **de** la personne, mais pas quand on s'adresse **à** elle : *El señor García es profesor* / *Buenos días, señor García*.
- Pour les jours de la semaine : *el lunes* = « lundi » (ce lundi-là), *los lunes* = « le lundi » (tous les lundis).
- Pour dire « je n'ai pas de… », on n'emploie pas d'article : *No tengo coche* (« Je n'ai pas de voiture »).

## Former le pluriel

| Règle | Singulier | Pluriel |
|---|---|---|
| voyelle → **+ s** | *la casa*, *el coche* | *las casas*, *los coches* |
| consonne → **+ es** | *la ciudad*, *el hotel* | *las ciudades*, *los hoteles* |
| **z → ces** | *el lápiz*, *la vez* | *los lápices*, *las veces* |
| mot en -s non accentué à la fin → invariable | *el lunes*, *la crisis* | *los lunes*, *las crisis* |

L'accent écrit peut changer au pluriel, car le mot gagne une syllabe : *la canción* → *las canciones*, *el inglés* → *los ingleses*, *el joven* → *los jóvenes*, *el examen* → *los exámenes*.

Le masculin pluriel désigne aussi un groupe mixte : *los hermanos* = « les frères » ou « les frères et sœurs » ; *los padres* = « les pères » ou, le plus souvent, « les parents ».

## Les adjectifs : accord et place

L'adjectif s'accorde en genre et en nombre avec le nom.

| Type | Masculin | Féminin | Pluriel |
|---|---|---|---|
| en -o | *alto* | *alta* | *altos*, *altas* |
| en -e | *grande* | *grande* | *grandes* |
| consonne | *azul*, *fácil* | *azul*, *fácil* | *azules*, *fáciles* |
| nationalité en consonne | *español* | *española* | *españoles*, *españolas* |

L'adjectif se place en général **après** le nom, comme souvent en français :

```text
un coche rojo              une voiture rouge
una casa grande            une grande maison
unos libros interesantes   des livres intéressants
las ciudades españolas     les villes espagnoles
```

Les adjectifs *bueno* et *malo* peuvent se placer avant le nom et perdent alors leur *-o* au masculin singulier : *un buen día* (une bonne journée), *un mal momento* (un mauvais moment). *Grande* devient *gran* devant un nom singulier, avec le sens de « grand, important » : *una gran ciudad*.

## Petit vocabulaire de la classe et de la maison

| Espagnol | Français |
|---|---|
| *el libro* / *el cuaderno* | le livre / le cahier |
| *el bolígrafo* (*el boli*) | le stylo |
| *la mesa* / *la silla* | la table / la chaise |
| *la puerta* / *la ventana* | la porte / la fenêtre |
| *el móvil* | le téléphone portable (Amérique : *el celular*) |
| *el ordenador* | l'ordinateur (Amérique : *la computadora*) |
| *la llave* | la clé |
| *el bolso* / *la mochila* | le sac à main / le sac à dos |

```text
¿Dónde están las llaves?        Où sont les clés ?
Tengo un ordenador nuevo.       J'ai un nouvel ordinateur.
La mochila es azul.             Le sac à dos est bleu.
```

## À retenir

- -o masculin, -a féminin, -ción et -dad féminins ; exceptions : *el día*, *el problema*, *la mano*, *la foto*.
- Articles : *el, la, los, las* ; *un, una, unos, unas*. Contractions : *al*, *del*.
- *el agua* : article masculin mais nom féminin.
- Pluriel : + s après voyelle, + es après consonne, z → ces ; attention aux accents (*canciones*, *jóvenes*).
- L'adjectif s'accorde et se place généralement après le nom ; *buen*, *mal*, *gran* devant le nom.

## Exercices

### Exercice 1 — Le bon article

Ajoutez *el* ou *la* : (a) ___ problema (b) ___ ciudad (c) ___ leche (d) ___ mano (e) ___ coche (f) ___ canción (g) ___ día (h) ___ agua

```solution-text
(a) el problema   (b) la ciudad   (c) la leche   (d) la mano
(e) el coche      (f) la canción  (g) el día     (h) el agua (nom féminin : el agua fría)
```

### Exercice 2 — Au pluriel

Mettez au pluriel : (a) el hotel (b) la vez (c) el lunes (d) la estación (e) un libro interesante (f) la mujer española

```solution-text
(a) los hoteles
(b) las veces
(c) los lunes (invariable)
(d) las estaciones (l'accent écrit disparaît)
(e) unos libros interesantes
(f) las mujeres españolas
```

### Exercice 3 — Traduisez

(a) Je vais au marché. (b) Je n'ai pas d'ordinateur. (c) Une grande ville. (d) Le lait est froid. (e) C'est un bon livre.

```solution-text
(a) Voy al mercado.
(b) No tengo ordenador.   (pas d'article après la négation)
(c) Una gran ciudad.      (ou : una ciudad grande, « une ville de grande taille »)
(d) La leche está fría.   (« leche » est féminin ; « estar » pour un état, voir la leçon suivante)
(e) Es un buen libro.
```
"""

M2_L2 = r"""
## Deux verbes pour « être »

L'espagnol utilise deux verbes là où le français n'en a qu'un : ***ser*** et ***estar***. C'est un point central de la langue. Au niveau débutant, une idée simple suffit pour la grande majorité des cas :

- ***ser*** dit **ce qu'est** une personne ou une chose : son identité, sa nature, ses caractéristiques stables ;
- ***estar*** dit **où** elle est et **comment** elle est en ce moment : localisation et état.

## Rappel : *ser*, et la conjugaison d'*estar*

| Pronom | *ser* | *estar* |
|---|---|---|
| yo | soy | estoy |
| tú | eres | estás |
| él / ella / usted | es | está |
| nosotros / nosotras | somos | estamos |
| vosotros / vosotras | sois | estáis |
| ellos / ellas / ustedes | son | están |

Attention aux accents écrits d'*estar* : *estás*, *está*, *estáis*, *están*. Sans accent, *esta* est un autre mot (« cette »).

## Quand utiliser *ser*

| Usage | Exemple | Traduction |
|---|---|---|
| identité | *Soy Marta.* | Je suis Marta. |
| nationalité, origine | *Es italiano, es de Roma.* | Il est italien, il est de Rome. |
| profession | *Somos profesores.* | Nous sommes professeurs. |
| caractère, description stable | *Eres muy simpática.* | Tu es très sympathique. |
| matière | *La mesa es de madera.* | La table est en bois. |
| possession | *El libro es de Pablo.* | Le livre est à Pablo. |
| heure, date | *Son las tres. Hoy es lunes.* | Il est trois heures. Aujourd'hui, c'est lundi. |

## Quand utiliser *estar*

| Usage | Exemple | Traduction |
|---|---|---|
| localisation | *Madrid está en el centro de España.* | Madrid est au centre de l'Espagne. |
| état physique | *Estoy cansado.* | Je suis fatigué. |
| humeur, émotion | *Ana está contenta.* | Ana est contente. |
| santé | *¿Cómo estás? — Estoy bien.* | Comment vas-tu ? — Je vais bien. |
| état d'une chose | *La puerta está abierta.* | La porte est ouverte. |
| résultat temporaire | *El café está frío.* | Le café est froid. |

```text
Pablo es alto y es muy simpático, pero hoy está cansado.
Pablo est grand et très sympathique, mais aujourd'hui il est fatigué.
```

> Astuce : si vous pouvez dire en français « il **se trouve** à… » ou « il est **en ce moment**… », pensez à *estar*. Si vous décrivez ce qu'est la personne, pensez à *ser*.

Un cas particulier à retenir dès maintenant : un **événement** (fête, réunion, concert) se situe avec *ser* : *La fiesta es en mi casa* (« La fête a lieu chez moi »). En revanche, une personne ou un objet se situe avec *estar* : *Estoy en casa*.

## Quand le sens change selon le verbe

Certains adjectifs changent de sens selon le verbe :

| Avec *ser* | Avec *estar* |
|---|---|
| *Es aburrido.* — Il est ennuyeux. | *Está aburrido.* — Il s'ennuie. |
| *Es listo.* — Il est intelligent. | *Está listo.* — Il est prêt. |
| *Es malo.* — Il est méchant / mauvais. | *Está malo.* — Il est malade (Espagne). / C'est mauvais (au goût). |
| *Es rico.* — Il est riche. | *Está rico.* — C'est délicieux. |

```text
La paella está muy rica.        La paella est délicieuse.
¿Estás listo? Nos vamos.        Tu es prêt ? On y va.
```

## Décrire une personne

**Le physique** (avec *ser*, ou *tener* pour les cheveux et les yeux) :

| Espagnol | Français |
|---|---|
| *alto / alta* — *bajo / baja* | grand(e) — petit(e) |
| *delgado / delgada* | mince |
| *joven* — *mayor* | jeune — âgé(e) (plus poli que *viejo*) |
| *guapo / guapa* | beau / belle |
| *Tiene el pelo largo / corto / rizado.* | Il / Elle a les cheveux longs / courts / bouclés. |
| *Tiene los ojos azules / verdes / marrones.* | Il / Elle a les yeux bleus / verts / marron. |
| *Es moreno / rubio.* | Il est brun / blond. |

**Le caractère** (avec *ser*) : *simpático / simpática* (sympathique), *amable* (aimable), *tímido / tímida* (timide), *trabajador / trabajadora* (travailleur, travailleuse), *divertido / divertida* (drôle, amusant), *serio / seria* (sérieux).

**Les états** (avec *estar*) : *cansado* (fatigué), *contento* (content), *triste*, *nervioso* (nerveux), *enfermo* (malade), *ocupado* (occupé), *enfadado* (fâché ; en Amérique souvent *enojado*).

```text
Mi amiga Laura es alta, morena y muy divertida. Tiene el pelo largo y los ojos verdes.
Hoy no está contenta: está enferma y tiene mucho trabajo.
Mon amie Laura est grande, brune et très drôle. Elle a les cheveux longs et les yeux verts.
Aujourd'hui, elle n'est pas contente : elle est malade et elle a beaucoup de travail.
```

## Les faux amis à connaître dès le début

Certains mots espagnols ressemblent à des mots français mais n'ont **pas le même sens**. Voici les plus dangereux pour un débutant :

| Espagnol | Signifie | Pour dire… | on dit |
|---|---|---|---|
| *embarazada* | enceinte | embarrassé(e), gêné(e) | *avergonzado / avergonzada* |
| *constipado* | enrhumé | constipé | *estreñido* |
| *largo* | long | large | *ancho* |
| *el éxito* | le succès | la sortie | *la salida* |
| *quitar* | enlever, retirer | quitter | *dejar*, *salir de* |
| *contestar* | répondre | contester | *discutir*, *protestar* |
| *la ropa* | les vêtements | la robe | *el vestido* |
| *el vaso* | le verre (pour boire) | le vase | *el jarrón* |
| *la firma* | la signature | la firme, l'entreprise | *la empresa* |
| *subir* | monter | subir | *sufrir* |

```text
Estoy constipado.             Je suis enrhumé.
La película es muy larga.     Le film est très long.
Busco la salida.              Je cherche la sortie.
```

> Le plus célèbre : *Estoy embarazada* signifie « je suis enceinte ». Pour dire que vous êtes gêné(e), dites *Me da vergüenza* ou *Estoy avergonzado / avergonzada*.

## À retenir

- *ser* (soy, eres, es, somos, sois, son) : identité, nationalité, profession, caractère, matière, heure.
- *estar* (estoy, estás, está, estamos, estáis, están) : localisation et état du moment.
- Un événement se situe avec *ser* : *La fiesta es en mi casa*.
- Changements de sens : *ser / estar aburrido*, *listo*, *rico*, *malo*.
- Faux amis : *embarazada*, *constipado*, *largo*, *éxito*, *quitar*, *contestar*, *ropa*.

## Exercices

### Exercice 1 — *ser* ou *estar* ?

Complétez : (a) Yo ___ francés. (b) Barcelona ___ en Cataluña. (c) Hoy ___ muy cansada. (d) Mi hermano ___ médico. (e) La sopa ___ fría. (f) Vosotros ___ muy simpáticos. (g) ¿Dónde ___ los niños? (h) El concierto ___ en el teatro.

```solution-text
(a) soy       → nationalité
(b) está      → localisation
(c) estoy     → état du moment
(d) es        → profession
(e) está      → état temporaire
(f) sois      → caractère
(g) están     → localisation
(h) es        → lieu d'un événement : « ser »
```

### Exercice 2 — Le bon sens

Traduisez : (a) Le dîner est prêt. (b) Ce garçon est intelligent. (c) Les enfants s'ennuient. (d) Ce gâteau est délicieux.

```solution-text
(a) La cena está lista.
(b) Este chico es listo.
(c) Los niños están aburridos.
(d) Este pastel está muy rico.
```

### Exercice 3 — Attention aux faux amis

Corrigez le sens : un Français dit (a) *Estoy embarazado* pour dire qu'il est gêné ; (b) *Busco el éxito* pour chercher la sortie ; (c) *La calle es muy larga* pour dire que la rue est large.

```solution-text
(a) Me da vergüenza. / Estoy avergonzado.   (« embarazada » = enceinte)
(b) Busco la salida.                          (« el éxito » = le succès)
(c) La calle es muy ancha.                    (« larga » = longue)
```
"""

M2_L3 = r"""
## La famille

| Masculin | Féminin | Traduction |
|---|---|---|
| *el padre* | *la madre* | le père / la mère |
| *el hermano* | *la hermana* | le frère / la sœur |
| *el hijo* | *la hija* | le fils / la fille |
| *el abuelo* | *la abuela* | le grand-père / la grand-mère |
| *el nieto* | *la nieta* | le petit-fils / la petite-fille |
| *el tío* | *la tía* | l'oncle / la tante |
| *el primo* | *la prima* | le cousin / la cousine |
| *el sobrino* | *la sobrina* | le neveu / la nièce |
| *el marido*, *el esposo* | *la mujer*, *la esposa* | le mari / la femme (épouse) |
| *el novio* | *la novia* | le petit ami / la petite amie (ou le fiancé / la fiancée) |

Rappel : le masculin pluriel englobe les deux sexes.

```text
los padres       les parents
los hermanos     les frères et sœurs
los hijos        les enfants (fils et filles)
los abuelos      les grands-parents
```

> Faux ami : *los parientes* signifie « les proches, la famille » au sens large, pas « les parents ». Les parents se disent *los padres*.

*La pareja* désigne le ou la partenaire (de couple), quel que soit le genre. *Casado / casada* = marié(e), *soltero / soltera* = célibataire, *divorciado / divorciada* = divorcé(e) ; on les utilise avec *estar* (*estoy casado*) ou *ser* (*soy soltera*), les deux se rencontrent.

## Les adjectifs possessifs

| Possesseur | Un objet | Plusieurs objets |
|---|---|---|
| yo | *mi* hermano | *mis* hermanos |
| tú | *tu* casa | *tus* casas |
| él / ella / usted | *su* padre | *sus* padres |
| nosotros / nosotras | *nuestro* tío / *nuestra* tía | *nuestros* tíos / *nuestras* tías |
| vosotros / vosotras | *vuestro* coche / *vuestra* casa | *vuestros* coches / *vuestras* casas |
| ellos / ellas / ustedes | *su* hijo | *sus* hijos |

Points clés :

- *mi, tu, su* ne varient pas en genre : *mi padre*, *mi madre*. Ils prennent seulement un *-s* au pluriel : *mis padres*.
- *nuestro* et *vuestro* s'accordent en genre **et** en nombre avec l'objet possédé : *nuestra madre*, *nuestros amigos*.
- Le possessif *tu* (ton, ta) n'a **pas d'accent** ; le pronom *tú* (toi) en a un : *Tú y tu hermana*.

> *su / sus* peut vouloir dire « son, sa, ses », « leur, leurs » ou « votre, vos » (pour *usted* et *ustedes*). Le contexte suffit en général. Pour préciser, on dit *el coche de él*, *el coche de ella*, *el coche de usted*.

Pour exprimer l'appartenance avec un nom, on utilise *de* : *el coche de Marta* (la voiture de Marta), *la casa de mis padres* (la maison de mes parents). L'espagnol n'a pas de forme comme le « 's » anglais.

## Parler de sa famille

```text
Me llamo Marta. Tengo cuarenta y dos años y estoy casada. Mi marido se llama Andrés.
Tenemos dos hijos: nuestra hija Elena tiene doce años y nuestro hijo Diego tiene ocho.
Mis padres viven en Toledo. Mi hermano es profesor y su mujer es médica.

Je m'appelle Marta. J'ai quarante-deux ans et je suis mariée. Mon mari s'appelle Andrés.
Nous avons deux enfants : notre fille Elena a douze ans et notre fils Diego en a huit.
Mes parents vivent à Tolède. Mon frère est professeur et sa femme est médecin.
```

Questions utiles :

```text
¿Tienes hermanos?                   As-tu des frères et sœurs ?
¿Cuántos hijos tiene usted?         Combien d'enfants avez-vous ?
¿Cómo se llama tu madre?            Comment s'appelle ta mère ?
¿Estás casado?                      Tu es marié ?
Soy hijo único / hija única.        Je suis fils unique / fille unique.
```

## Les démonstratifs : *este*, *ese*, *aquel*

Le français a « ce, cette, ces » (et parfois « -ci / -là »). L'espagnol distingue **trois distances** :

| Distance | Masc. sing. | Fém. sing. | Masc. plur. | Fém. plur. |
|---|---|---|---|---|
| près de moi (ici) | *este* | *esta* | *estos* | *estas* |
| près de vous (là) | *ese* | *esa* | *esos* | *esas* |
| loin des deux (là-bas) | *aquel* | *aquella* | *aquellos* | *aquellas* |

Ces trois distances correspondent aux adverbes *aquí* (ici), *ahí* (là, près de vous) et *allí* (là-bas).

```text
Este libro es muy interesante.       Ce livre(-ci) est très intéressant.
¿Esa chaqueta es nueva?              Cette veste(-là) est neuve ? (celle que vous portez)
Aquella casa es de mis abuelos.      Cette maison là-bas est à mes grands-parents.
Estas manzanas son de Asturias.      Ces pommes viennent des Asturies.
```

Les mêmes formes servent de pronoms (« celui-ci, celle-là… ») : *Quiero este* (« Je veux celui-ci »). Depuis 2010, l'Académie royale espagnole (RAE) recommande de les écrire sans accent ; vous verrez encore parfois *éste* ou *ése* dans des textes plus anciens.

Pour désigner une chose sans la nommer, on utilise les formes **neutres** *esto*, *eso*, *aquello* (jamais devant un nom) :

```text
¿Qué es esto?        Qu'est-ce que c'est (ceci) ?
Eso es verdad.       C'est vrai. / Ça, c'est vrai.
```

> Piège : *esta* (cette) et *está* (il / elle est) ne se prononcent pas pareil. *ES-ta* appuie sur la première syllabe, *es-TÁ* sur la dernière.

## Présenter quelqu'un

Pour présenter une personne, on utilise ***este es*** / ***esta es*** (« voici ») :

```text
Mira, esta es mi hermana Carmen, y este es su novio, Luis.
Regarde, voici ma sœur Carmen, et voici son petit ami, Luis.

— Encantado, Carmen.
— Igualmente.          — De même. / Moi aussi.
```

À l'oral et au vouvoiement, on dit aussi *Le presento a mi marido* (« Je vous présente mon mari ») : remarquez le *a* devant une personne complément d'objet, typique de l'espagnol.

## À retenir

- Famille : *padre, madre, hermano, hijo, abuelo, tío, primo* ; *los padres* = les parents ; *los parientes* = la famille élargie.
- Possessifs : *mi(s), tu(s), su(s)* ; *nuestro/a/os/as*, *vuestro/a/os/as* s'accordent en genre.
- *tu* (ton) sans accent, *tú* (toi) avec accent.
- Démonstratifs selon la distance : *este* (ici), *ese* (là), *aquel* (là-bas) ; neutres *esto, eso, aquello*.
- *Este es… / Esta es…* pour présenter quelqu'un ; réponse : *Encantado/a* — *Igualmente*.

## Exercices

### Exercice 1 — Les possessifs

Complétez : (a) (yo) ___ padres viven en Lyon. (b) (nosotros) ___ casa es pequeña. (c) (tú) ¿Cómo se llama ___ hermana? (d) (vosotros) ___ hijos son muy simpáticos. (e) (ellos) ___ abuela tiene noventa años.

```solution-text
(a) Mis padres
(b) Nuestra casa
(c) tu hermana   (sans accent)
(d) Vuestros hijos
(e) Su abuela
```

### Exercice 2 — Les démonstratifs

Choisissez la forme qui convient : (a) ___ (près de moi) zapatos son cómodos. (b) ¿Cuánto cuesta ___ (près de vous) bolso? (c) ___ (là-bas) montañas son muy altas. (d) ¿Qué es ___ ? (une chose inconnue que je tiens)

```solution-text
(a) Estos zapatos
(b) ese bolso
(c) Aquellas montañas
(d) ¿Qué es esto?
```

### Exercice 3 — Votre famille

Écrivez quatre à cinq phrases pour présenter votre famille : nombre de frères et sœurs, prénoms, âges, professions.

```solution-text
Exemple de réponse :
Tengo un hermano y una hermana. Mi hermano se llama Hugo y tiene veintiocho años: es informático.
Mi hermana se llama Inès; es estudiante. Mis padres viven en Burdeos. Nuestra abuela vive con ellos.
Vérifiez : « tener » pour l'âge, pas d'article devant la profession, « mis » au pluriel, « nuestra » accordé au féminin.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices corrects], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Vous entrez dans un magasin en Espagne à 19 h. Quelle salutation convient le mieux ?", None,
     ["Buenos días.", "Buenas tardes.", "Buenas noches, adiós.", "Hasta luego."], [1],
     "En Espagne, « buenas tardes » s'emploie l'après-midi et jusqu'au soir, car les horaires sont tardifs. « Hasta luego » sert à prendre congé, pas à saluer."),
    ("single", "Comment se prononce le mot « hola » ?", None,
     ["« HO-la », avec un h soufflé", "« O-la », le h est muet", "« JO-la », avec la jota", "« ho-LA », accent sur la fin"], [1],
     "En espagnol, le h est toujours muet. Le mot finit par une voyelle : on appuie sur l'avant-dernière syllabe, « O-la »."),
    ("single", "Vous êtes une femme et vous rencontrez quelqu'un pour la première fois. Que dites-vous ?", None,
     ["Encantado.", "De nada.", "Encantada.", "Lo siento."], [2],
     "« Encantado / Encantada » s'accorde avec la personne qui parle : une femme dit « Encantada »."),
    ("single", "Comment demander poliment son nom à une personne âgée ?", None,
     ["¿Cómo te llamas?", "¿Cómo se llama usted?", "¿Cómo llamas tú?", "¿Cómo os llamáis?"], [1],
     "Au vouvoiement singulier, on emploie « usted », qui se conjugue à la 3e personne : « ¿Cómo se llama usted? »."),
    ("single", "Complétez : « Mi hermana ___ veinte años. »", None,
     ["es", "está", "tiene", "hay"], [2],
     "L'âge se dit avec « tener » : « Tiene veinte años » (elle a vingt ans)."),
    ("single", "Comment écrit-on 22 en lettres ?", None,
     ["veinte y dos", "veintedós", "veintidos", "veintidós"], [3],
     "De 16 à 29, les nombres s'écrivent en un mot, et « veintidós » prend un accent écrit (il finit par s et est accentué sur la dernière syllabe)."),
    ("single", "Quelle phrase est correcte ?", None,
     ["Soy un profesor.", "Soy profesor.", "Estoy profesor.", "Tengo profesor."], [1],
     "La profession se dit avec « ser » et sans article : « Soy profesor »."),
    ("multiple", "Quelles phrases sont correctes ?", None,
     ["Soy francesa.", "Soy Francesa.", "Ella es española.", "Somos de Bélgica."], [0, 2, 3],
     "Les nationalités s'écrivent sans majuscule en espagnol. « De Bélgica » prend une majuscule car c'est le nom d'un pays."),
    ("single", "Dans quel mot entend-on un r roulé ?", None,
     ["pero", "caro", "perro", "hablar"], [2],
     "Le double r (rr) est toujours roulé. Dans « pero », « caro » et « hablar », le r est simple : un seul battement de langue."),
    ("true_false", "En Amérique latine, on utilise couramment « vosotros » pour s'adresser à un groupe d'amis.", None,
     ["Vrai", "Faux"], [1],
     "Faux : en Amérique latine, « ustedes » sert pour tous les pluriels, familiers ou polis. « Vosotros » est propre à l'Espagne (hors Canaries)."),
]

QUIZ_M2 = [
    ("single", "Quel article convient ? « ___ problema es difícil. »", None,
     ["La", "El", "Los", "Una"], [1],
     "« problema » se termine par -a mais il est masculin : « el problema ». Comme « el día » ou « el mapa »."),
    ("single", "Quel est le pluriel de « la ciudad » ?", None,
     ["las ciudads", "las ciudades", "los ciudades", "las ciudadez"], [1],
     "Un nom terminé par une consonne prend -es au pluriel, et « ciudad » est féminin : « las ciudades »."),
    ("single", "Complétez : « Voy ___ mercado. »", None,
     ["a el", "al", "en el", "del"], [1],
     "La contraction « a + el = al » est obligatoire : « Voy al mercado »."),
    ("single", "Complétez : « Hoy Pablo ___ muy cansado. »", None,
     ["es", "está", "tiene", "son"], [1],
     "Un état passager (la fatigue d'aujourd'hui) se dit avec « estar » : « está cansado »."),
    ("single", "Complétez : « Madrid ___ en el centro de España. »", None,
     ["es", "son", "está", "hay"], [2],
     "La localisation d'un lieu, d'une personne ou d'un objet se dit avec « estar »."),
    ("single", "Que signifie « La paella está muy rica » ?", None,
     ["La paella est très chère.", "La paella est très riche en calories.", "La paella est délicieuse.", "La paella est prête."], [2],
     "« estar rico » se dit d'un plat délicieux. « ser rico » signifierait « être riche » pour une personne."),
    ("single", "Une amie vous dit « Estoy constipada ». Que lui arrive-t-il ?", None,
     ["Elle est enrhumée.", "Elle est constipée.", "Elle est enceinte.", "Elle est gênée."], [0],
     "Faux ami : « constipado/a » signifie « enrhumé(e) ». « Constipé » se dit « estreñido »."),
    ("multiple", "Quelles formes sont correctes ?", None,
     ["nuestra madre", "nuestro casa", "mis padres", "vuestros amigos"], [0, 2, 3],
     "« nuestro » et « vuestro » s'accordent avec l'objet possédé : « casa » étant féminin, il faut « nuestra casa »."),
    ("single", "Vous montrez une maison au loin, sur la colline. Que dites-vous ?", None,
     ["Esta casa es bonita.", "Esa casa es bonita.", "Esto casa es bonita.", "Aquella casa es bonita."], [3],
     "« aquel / aquella » désigne ce qui est loin de celui qui parle et de celui qui écoute. « esto » ne s'emploie jamais devant un nom."),
    ("true_false", "« Los padres » peut signifier « les parents » (le père et la mère).", None,
     ["Vrai", "Faux"], [0],
     "Vrai : le masculin pluriel englobe un groupe mixte. « Los padres » = les parents ; « los hermanos » = les frères et sœurs."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas : prononcer, saluer, se présenter",
        "description": "Les sons de l'espagnol, l'accent tonique, les salutations, « ser », « tener » et les nombres jusqu'à 100.",
        "status": "published",
        "lessons": [
            ("sons-et-prononciation", "Les sons de l'espagnol",
             "Voyelles, jota, r et rr, ñ, ll, c et z, accent tonique, alphabet et différences Espagne / Amérique.", M1_L1, 45),
            ("saluer-se-presenter", "Saluer et se présenter",
             "Bonjour et au revoir, tú et usted, dire son nom et sa nationalité, politesse.", M1_L2, 45),
            ("ser-tener-nombres", "Ser, tener et les nombres",
             "Pronoms sujets, « ser » et « tener », profession, âge et nombres de 0 à 100.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Premiers pas", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Les mots et les descriptions",
        "description": "Genre, articles, pluriels, adjectifs, « ser » et « estar », famille, possessifs et démonstratifs.",
        "status": "published",
        "lessons": [
            ("genre-articles-pluriels", "Genre, articles et pluriels",
             "Masculin et féminin, articles, contractions al / del, pluriels et accord des adjectifs.", M2_L1, 45),
            ("ser-et-estar", "Ser et estar : décrire",
             "Les deux verbes « être », décrire une personne et premiers faux amis.", M2_L2, 45),
            ("famille-possessifs-demonstratifs", "La famille, les possessifs et les démonstratifs",
             "Membres de la famille, mi / tu / su, este / ese / aquel et présenter quelqu'un.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Les mots et les descriptions", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Le présent et la vie quotidienne",
        "description": "Verbes réguliers et irréguliers, futur proche, verbes à diphtongue et routine.",
        "status": "published",
        "lessons": [
            ("present-verbes-reguliers", "Le présent des verbes réguliers",
             "Verbes en -ar, -er, -ir, négation, questions et verbes du quotidien.", _m35.M3_L1, 45),
            ("verbes-irreguliers-futur-proche", "Verbes irréguliers fréquents et futur proche",
             "ir, hacer, venir, salir, poner, decir, ver, saber, conocer, la météo et « ir a + infinitif ».", _m35.M3_L2, 45),
            ("diphtongues-routine", "Verbes à diphtongue et routine",
             "querer, poder, pedir, jugar, verbes pronominaux et la journée type.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Le présent et la vie quotidienne", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Le temps, les goûts et les questions",
        "description": "L'heure, les dates, les grands nombres, « gustar », la nourriture et les mots interrogatifs.",
        "status": "published",
        "lessons": [
            ("heure-dates", "L'heure, les jours et les dates",
             "Dire l'heure, horaires, jours, mois, dates et nombres jusqu'à l'année.", _m35.M4_L1, 45),
            ("gustar-nourriture", "Gustar : les goûts et la nourriture",
             "me gusta / me gustan, también / tampoco, repas et aliments.", _m35.M4_L2, 45),
            ("poser-des-questions", "Poser des questions",
             "qué, quién, dónde, cuándo, cuánto, cómo, cuál, por qué et demander une information.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Le temps, les goûts et les questions", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "En situation : restaurant, achats et voyage",
        "description": "Commander, acheter, se repérer en ville, se déplacer, se loger, puis mini-projet de dialogue.",
        "status": "published",
        "lessons": [
            ("restaurant-achats", "Au restaurant et dans les magasins",
             "Commander, demander l'addition, acheter, couleurs, tailles et prix.", _m35.M5_L1, 45),
            ("ville-transports-logement", "En ville : se repérer, se déplacer, se loger",
             "hay / estar, prépositions de lieu, directions, transports, logement et hôtel.", _m35.M5_L2, 45),
            ("mini-projet-dialogue", "Mini-projet : se présenter et tenir un dialogue",
             "Présentation personnelle et dialogue complet de voyage : hôtel, rue et restaurant.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — En situation", _m35.QUIZ_M5),
    },
]
