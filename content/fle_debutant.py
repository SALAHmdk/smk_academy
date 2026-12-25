"""Contenu de la formation « Français langue étrangère A1–B1 » (SMK Academy).

Public : adultes non francophones qui s'installent ou travaillent en France.
Explications en français simple (vouvoiement), avec quelques équivalents anglais entre parenthèses
pour les mots clés. Fil rouge : Daniel, Brésilien de 32 ans, arrive à Lyon pour travailler comme
cuisinier dans un restaurant. Blocs ```text pour les exemples et dialogues, ```solution-text pour les
corrections. Niveaux visés : A1 (modules 1-2), A2 (modules 3-4), B1 (module 5) du CECRL.
`scripts/build_seed.py --content fle_debutant --json` produit content/build/fle-debutant.json.
"""

COURSE = {
    "slug": "fle-debutant",
    "title": "Français langue étrangère A1–B1",
    "subtitle": "Parler français au quotidien et au travail.",
    "description": (
        "Apprenez le français pour vivre et travailler en France : se présenter, parler de sa famille et "
        "de sa journée, faire des courses, se déplacer, se loger, se soigner, raconter au passé, parler du "
        "futur, communiquer au travail, comprendre des documents simples et donner son opinion. Vous suivez "
        "Daniel, cuisinier brésilien qui s'installe à Lyon. Chaque leçon propose des dialogues, du "
        "vocabulaire, de la grammaire expliquée simplement et des exercices corrigés ; chaque module se "
        "termine par un quiz noté sur 20."
    ),
    "category": "Langues",
    "category_slug": "langues",
    "topic": "Français",
    "cover_label": "FLE",
    "level": "debutant",
    "duration_minutes": 900,
    "objectives": [
        "Se présenter et échanger sur la vie quotidienne",
        "Se débrouiller pour les courses, les transports, le logement et la santé",
        "Raconter au passé et parler de ses projets",
        "Comprendre des documents simples",
        "Communiquer au travail et donner son opinion",
    ],
    "prerequisites": ["Savoir lire l'alphabet latin"],
    "status": "published",
    "is_premium": True,
    "position": 91,
}

M1_L1 = r"""
## Saluer et se présenter

Daniel arrive à Lyon. Le premier jour, il rencontre sa voisine, Madame Morel.

```text
Mme Morel : Bonjour, monsieur !
Daniel : Bonjour, madame. Je m'appelle Daniel. Je suis votre nouveau voisin.
Mme Morel : Enchantée, Daniel. Moi, c'est Claire Morel. Vous êtes d'où ?
Daniel : Je suis brésilien. Je viens de São Paulo.
Mme Morel : Bienvenue à Lyon ! Vous travaillez ici ?
Daniel : Oui, je suis cuisinier. Je travaille dans un restaurant, rue Mercière.
Mme Morel : Très bien. Bonne journée, Daniel !
Daniel : Merci, bonne journée, madame. Au revoir !
```

## Les salutations

| Situation | Expression |
|---|---|
| Le matin et l'après-midi | **Bonjour** (Hello / Good morning) |
| Le soir | **Bonsoir** (Good evening) |
| Avec un ami | **Salut** (Hi) – familier |
| Pour partir | **Au revoir** (Goodbye), **À bientôt** (See you soon), **À demain** (See you tomorrow) |
| Souhaiter | **Bonne journée**, **Bonne soirée**, **Bon week-end** |

En France, on dit **toujours bonjour** en entrant dans un magasin, une boulangerie ou un bureau. C'est très important pour la politesse.

## Tu ou vous ?

- **Vous** : avec une personne inconnue, un client, un supérieur, une personne âgée. C'est la forme **polie**. On utilise aussi « vous » pour plusieurs personnes.
- **Tu** : avec un ami, la famille, un enfant, parfois les collègues (si on vous le propose : « On se tutoie ? »).

Dans le doute, utilisez **vous**.

## Se présenter

```text
Je m'appelle Daniel.          (My name is Daniel.)
Je suis brésilien.             (I am Brazilian.)
Je viens du Brésil / de São Paulo.
J'ai 32 ans.                   (I am 32 years old.) Attention : en français, on dit « j'ai » + âge.
J'habite à Lyon.               (I live in Lyon.)
Je suis cuisinier.             (I am a cook.) Pas d'article devant le métier.
Je parle portugais, anglais et un peu français.
```

## Les nationalités

Le masculin et le féminin sont souvent différents :

| Masculin | Féminin |
|---|---|
| brésilien | brésilienne |
| français | française |
| espagnol | espagnole |
| marocain | marocaine |
| américain | américaine |
| chinois | chinoise |
| ukrainien | ukrainienne |

Règle générale : on ajoute **-e** au féminin. Les nationalités s'écrivent avec une **minuscule** (« il est français »), mais les habitants avec une majuscule (« un Français »).

## Les formules de politesse

- **S'il vous plaît** (please, avec vous) / **s'il te plaît** (avec tu)
- **Merci** (thank you), **merci beaucoup**
- **De rien** / **Je vous en prie** (you're welcome)
- **Excusez-moi** / **Pardon** (excuse me, sorry)
- **Enchanté(e)** (nice to meet you)

## À retenir

- On salue avec « bonjour » la journée, « bonsoir » le soir, et on dit toujours bonjour en entrant dans un lieu.
- « Vous » est la forme polie ; dans le doute, on utilise « vous ».
- Se présenter : je m'appelle, je suis + nationalité, j'ai + âge, j'habite à, je suis + métier (sans article).
- Les nationalités ont souvent un féminin en -e et s'écrivent avec une minuscule.

## Exercices

### Exercice 1 — Présentez-vous

Complétez la présentation d'Ana, une Espagnole de 28 ans, infirmière, qui habite à Lyon et parle espagnol et anglais.

```solution-text
Bonjour, je m'appelle Ana. Je suis espagnole. J'ai 28 ans. J'habite à Lyon. Je suis infirmière.
Je parle espagnol, anglais et un peu français.
```

### Exercice 2 — Tu ou vous ?

Choisissez : (a) parler au directeur du restaurant ; (b) parler à un enfant ; (c) parler à deux clients ; (d) parler à un ami.

```solution-text
(a) vous (forme polie) ; (b) tu ; (c) vous (pluriel) ; (d) tu.
```
"""

M1_L2 = r"""
## Les verbes être et avoir

Les verbes **être** (to be) et **avoir** (to have) sont les plus importants du français. On les utilise tout le temps, et ils servent aussi à former le passé (module 3).

## Le verbe être

| Pronom | être | Exemple |
|---|---|---|
| je | **suis** | Je suis cuisinier. |
| tu | **es** | Tu es fatigué ? |
| il / elle / on | **est** | Elle est française. |
| nous | **sommes** | Nous sommes à Lyon. |
| vous | **êtes** | Vous êtes brésilien ? |
| ils / elles | **sont** | Ils sont gentils. |

On utilise **être** pour la nationalité, le métier, la description, le lieu :

```text
Je suis brésilien. Je suis cuisinier. Je suis grand. Je suis au restaurant.
```

## Le verbe avoir

| Pronom | avoir | Exemple |
|---|---|---|
| j' | **ai** | J'ai 32 ans. |
| tu | **as** | Tu as un frère ? |
| il / elle / on | **a** | Il a une voiture. |
| nous | **avons** | Nous avons un rendez-vous. |
| vous | **avez** | Vous avez des enfants ? |
| ils / elles | **ont** | Elles ont faim. |

On utilise **avoir** pour l'âge, la possession, et des expressions courantes :

```text
J'ai 32 ans.          (I am 32.)
J'ai faim.            (I am hungry.)
J'ai soif.            (I am thirsty.)
J'ai froid / chaud.   (I am cold / hot.)
J'ai mal à la tête.   (I have a headache.)
```

Attention : devant une voyelle ou un h muet, **je** devient **j'** : j'ai, j'habite.

## Les pronoms sujets

- **je** (I), **tu** (you, familier), **il** (he), **elle** (she), **on** (we, familier / one), **nous** (we), **vous** (you, poli ou pluriel), **ils** (they, masculin ou mixte), **elles** (they, féminin).
- **On** est très utilisé à l'oral à la place de « nous » : « On va au cinéma ? » (Shall we go to the cinema?). Il se conjugue comme « il ».

## La négation

Pour dire non, on met **ne … pas** autour du verbe :

```text
Je suis français. → Je ne suis pas français.
J'ai une voiture. → Je n'ai pas de voiture.   (« un, une, des » deviennent « de » après la négation)
Il est marié. → Il n'est pas marié.
```

**Ne** devient **n'** devant une voyelle. À l'oral, les Français disent souvent seulement « pas » : « Je suis pas fatigué ». À l'écrit et dans un contexte formel, on garde **ne … pas**.

## La question simple

À l'oral, la façon la plus simple de poser une question est de monter la voix à la fin :

```text
Vous êtes brésilien ?   ↗
Tu as faim ?            ↗
```

On peut aussi utiliser **est-ce que** : « Est-ce que vous êtes brésilien ? ».

## À retenir

- Être : je suis, tu es, il est, nous sommes, vous êtes, ils sont.
- Avoir : j'ai, tu as, il a, nous avons, vous avez, ils ont ; on dit « j'ai 32 ans », « j'ai faim ».
- La négation : ne … pas autour du verbe ; « un, une, des » deviennent « de ».
- La question simple : intonation montante ou « est-ce que ».

## Exercices

### Exercice 1 — Conjuguez

Complétez avec être ou avoir : (a) Nous ___ cuisiniers. (b) Elle ___ 25 ans. (c) Vous ___ des enfants ? (d) Je ___ fatigué. (e) Ils ___ faim.

```solution-text
(a) Nous sommes cuisiniers. (b) Elle a 25 ans. (c) Vous avez des enfants ? (d) Je suis fatigué.
(e) Ils ont faim.
```

### Exercice 2 — Mettez à la forme négative

(a) Je suis marié. (b) J'ai une voiture. (c) Elle est française.

```solution-text
(a) Je ne suis pas marié. (b) Je n'ai pas de voiture. (c) Elle n'est pas française.
```
"""

M1_L3 = r"""
## La famille, les nombres et la description

Daniel parle de sa famille avec un collègue, Karim.

```text
Karim : Tu as de la famille en France ?
Daniel : Non, ma famille est au Brésil. J'ai deux sœurs et un frère.
Karim : Tu es marié ?
Daniel : Oui, ma femme s'appelle Lucia. Elle arrive à Lyon en juin avec notre fils.
Karim : Il a quel âge, ton fils ?
Daniel : Il a six ans. Il est très drôle !
```

## La famille

| Masculin | Féminin |
|---|---|
| le père (father) | la mère (mother) |
| le mari (husband) | la femme (wife) |
| le fils (son) | la fille (daughter) |
| le frère (brother) | la sœur (sister) |
| le grand-père | la grand-mère |
| l'oncle | la tante |
| le cousin | la cousine |

Les **parents** = le père et la mère (mais aussi la famille en général).

## Les possessifs

| | Masculin | Féminin | Pluriel |
|---|---|---|---|
| je | **mon** frère | **ma** sœur | **mes** parents |
| tu | **ton** frère | **ta** sœur | **tes** parents |
| il / elle | **son** frère | **sa** sœur | **ses** parents |
| nous | **notre** fils | **notre** fille | **nos** enfants |
| vous | **votre** fils | **votre** fille | **vos** enfants |
| ils / elles | **leur** fils | **leur** fille | **leurs** enfants |

Attention : devant un mot féminin qui commence par une voyelle, on dit **mon, ton, son** : « mon amie », « son école ».

## Les nombres de 0 à 69

```text
0 zéro   1 un    2 deux   3 trois   4 quatre   5 cinq   6 six   7 sept   8 huit   9 neuf
10 dix   11 onze   12 douze   13 treize   14 quatorze   15 quinze   16 seize
17 dix-sept   18 dix-huit   19 dix-neuf   20 vingt   21 vingt et un   22 vingt-deux
30 trente   40 quarante   50 cinquante   60 soixante   69 soixante-neuf
```

## Les nombres de 70 à 100

Les nombres de 70 à 99 sont particuliers en France :

```text
70 soixante-dix (60 + 10)        71 soixante et onze      79 soixante-dix-neuf
80 quatre-vingts (4 x 20)        81 quatre-vingt-un       89 quatre-vingt-neuf
90 quatre-vingt-dix (4 x 20 + 10)  95 quatre-vingt-quinze  100 cent
```

(En Belgique et en Suisse, on dit souvent septante, nonante, et parfois huitante en Suisse.)

Les **numéros de téléphone** se disent par deux chiffres : 06 12 34 56 78 = « zéro six, douze, trente-quatre, cinquante-six, soixante-dix-huit ».

## Décrire une personne

```text
Il est grand / petit.          Elle est jeune / âgée.
Il est mince / fort.           Elle a les cheveux bruns / blonds / longs / courts.
Il a les yeux bleus / marron / verts.
Il est gentil / sympathique / drôle / timide / sérieux.
```

L'**adjectif** s'accorde avec le nom : un homme grand, une femme grand**e**, des enfants grand**s**. La plupart des adjectifs se placent **après** le nom (une voiture rouge), mais quelques adjectifs courts se placent avant (un petit appartement, une belle ville, un grand restaurant).

## À retenir

- Le vocabulaire de la famille : père, mère, frère, sœur, fils, fille, mari, femme.
- Les possessifs s'accordent avec la chose possédée : mon frère, ma sœur, mes parents.
- Les nombres 70 à 99 se construisent avec 60 et 4 x 20 : soixante-dix, quatre-vingts, quatre-vingt-dix.
- Les adjectifs s'accordent et se placent en général après le nom.

## Exercices

### Exercice 1 — Écrivez les nombres

Écrivez en lettres : 17, 45, 72, 80, 93.

```solution-text
17 dix-sept ; 45 quarante-cinq ; 72 soixante-douze ; 80 quatre-vingts ; 93 quatre-vingt-treize.
```

### Exercice 2 — Possessifs

Complétez : (a) C'est ___ (je) mère. (b) Ce sont ___ (vous) enfants ? (c) ___ (il) sœur habite à Paris. (d) C'est ___ (je) amie Sofia.

```solution-text
(a) C'est ma mère. (b) Ce sont vos enfants ? (c) Sa sœur habite à Paris. (d) C'est mon amie Sofia
(« mon » devant un mot féminin qui commence par une voyelle).
```
"""

M2_L1 = r"""
## La journée et les verbes en -er

Daniel décrit sa journée de travail.

```text
Je me lève à 7 heures. Je prends une douche et je mange une tartine avec un café.
Je commence le travail à 9 heures. Je prépare les légumes et je cuisine pour le déjeuner.
À 15 heures, je fais une pause. Le soir, je travaille jusqu'à 22 heures.
Le lundi, le restaurant est fermé : je me repose, je regarde des séries et je téléphone à ma famille.
```

## Les verbes en -er au présent

La majorité des verbes français se terminent par **-er** (parler, travailler, manger, habiter, aimer). Ils se conjuguent de la même façon :

| Pronom | parler | Terminaison |
|---|---|---|
| je | parl**e** | -e |
| tu | parl**es** | -es |
| il / elle / on | parl**e** | -e |
| nous | parl**ons** | -ons |
| vous | parl**ez** | -ez |
| ils / elles | parl**ent** | -ent |

À l'oral, **je parle, tu parles, il parle, ils parlent** se prononcent de la même façon : le -s et le -ent ne se prononcent pas.

Quelques verbes utiles : travailler, commencer, terminer, cuisiner, manger, aimer, regarder, écouter, téléphoner, habiter, arriver, rentrer.

Attention : **manger** → nous mang**e**ons ; **commencer** → nous commen**ç**ons.

## Les verbes pronominaux

Certains verbes ont un pronom en plus : **se lever, se laver, se reposer, s'habiller, se coucher**.

```text
je me lève        nous nous levons
tu te lèves       vous vous levez
il se lève        ils se lèvent
```

## L'heure

```text
Quelle heure est-il ?   Il est…
8 h 00 : huit heures              8 h 15 : huit heures et quart / huit heures quinze
8 h 30 : huit heures et demie     8 h 45 : neuf heures moins le quart / huit heures quarante-cinq
12 h 00 : midi                     0 h 00 : minuit
14 h 00 : quatorze heures (ou deux heures de l'après-midi)
```

En France, on utilise souvent l'heure sur **24 heures** pour les horaires officiels (train, magasin, rendez-vous) : « Le magasin ferme à 19 h ».

## Les jours et les moments

- Les jours : **lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche** (sans majuscule).
- Les moments : **le matin, le midi, l'après-midi, le soir, la nuit**.
- L'habitude : « **le** lundi, je me repose » (= tous les lundis).
- La fréquence : **toujours, souvent, parfois, rarement, jamais** (ne … jamais).

## Les goûts

```text
J'aime le football.          J'adore la cuisine.
Je n'aime pas le froid.      Je déteste attendre.
Je préfère le thé au café.
```

Après aimer, adorer, détester, préférer, on utilise **le, la, les** : « J'aime **le** fromage ».

## À retenir

- Les verbes en -er : -e, -es, -e, -ons, -ez, -ent ; plusieurs formes se prononcent de la même façon.
- Les verbes pronominaux ont un pronom : je me lève, tu te lèves, il se lève.
- L'heure : il est huit heures et quart, et demie, moins le quart ; on utilise souvent l'heure sur 24 heures.
- Les jours s'écrivent sans majuscule ; « le lundi » exprime l'habitude ; aimer + le, la, les.

## Exercices

### Exercice 1 — Conjuguez au présent

(a) Nous (travailler) le samedi. (b) Elle (habiter) à Villeurbanne. (c) Vous (parler) anglais ? (d) Je (se lever) à 6 heures. (e) Ils (manger) au restaurant.

```solution-text
(a) Nous travaillons le samedi. (b) Elle habite à Villeurbanne. (c) Vous parlez anglais ?
(d) Je me lève à 6 heures. (e) Ils mangent au restaurant.
```

### Exercice 2 — Dites l'heure

Écrivez en lettres : 7 h 30, 10 h 15, 12 h 00, 18 h 45.

```solution-text
7 h 30 : sept heures et demie ; 10 h 15 : dix heures et quart ; 12 h 00 : midi ;
18 h 45 : dix-neuf heures moins le quart (ou dix-huit heures quarante-cinq).
```
"""

M2_L2 = r"""
## Faire les courses

Daniel fait ses courses au marché et à la boulangerie.

```text
À la boulangerie
Daniel : Bonjour, madame !
Boulangère : Bonjour, monsieur. Qu'est-ce que je vous sers ?
Daniel : Je voudrais une baguette et deux croissants, s'il vous plaît.
Boulangère : Voilà. Ce sera tout ?
Daniel : Oui, merci. C'est combien ?
Boulangère : Ça fait 3,40 euros.
Daniel : Je peux payer par carte ?
Boulangère : Oui, bien sûr. … Merci, bonne journée !
Daniel : Merci, au revoir !
```

## Demander poliment

- **Je voudrais…** (I would like…) : la formule la plus polie.
- **Je vais prendre…** (I'll have…)
- **Vous avez… ?** (Do you have…?)
- **C'est combien ?** / **Ça fait combien ?** (How much is it?)
- **Je peux payer par carte / en espèces ?** (Can I pay by card / in cash?)

## Les articles

| | Masculin | Féminin | Pluriel |
|---|---|---|---|
| Indéfini (un, quelque chose) | **un** croissant | **une** baguette | **des** pommes |
| Défini (le, déterminé) | **le** pain | **la** viande | **les** légumes |
| Partitif (une quantité non comptée) | **du** pain | **de la** viande | **des** légumes |

- **le, la** deviennent **l'** devant une voyelle : l'eau, l'huile.
- Le **partitif** exprime une quantité indéterminée : « Je mange **du** pain, je bois **de l'**eau ».
- Après une négation : « Je ne mange pas **de** viande ».

## Les quantités

```text
un kilo de pommes          une livre (500 g) de cerises     200 grammes de fromage
un litre de lait           une bouteille d'eau              une boîte de thon
un paquet de pâtes         une tranche de jambon             une douzaine d'œufs
un peu de sucre            beaucoup de légumes               assez de pain
```

Après une quantité, on utilise **de** (ou **d'**) : « un kilo **de** tomates », « beaucoup **d'**eau ».

## Les prix et la monnaie

En France, la monnaie est l'**euro** (€). On écrit les prix avec une **virgule** : 3,40 € = « trois euros quarante ».

## Les commerces

- la **boulangerie** (pain, croissants) ; la **pâtisserie** (gâteaux)
- la **boucherie** (viande) ; la **charcuterie** (jambon, saucisson)
- la **fromagerie** (fromages) ; la **poissonnerie** (poisson)
- l'**épicerie** (produits variés) ; le **supermarché**
- le **marché** (fruits, légumes, produits locaux)
- la **pharmacie** (médicaments)

## Au restaurant

```text
Serveur : Vous avez choisi ?
Cliente : Oui, comme entrée, je vais prendre la salade. Comme plat, le poulet avec des frites.
Serveur : Et comme boisson ?
Cliente : Une carafe d'eau, s'il vous plaît.
… L'addition, s'il vous plaît !
```

En France, la **carafe d'eau** du robinet est gratuite au restaurant, et le service est compris dans les prix.

## À retenir

- « Je voudrais… » est la formule la plus polie pour demander ; « C'est combien ? » pour le prix.
- Articles indéfinis (un, une, des), définis (le, la, les) et partitifs (du, de la, des).
- Après une quantité ou une négation : de (d') ; un kilo de tomates, pas de viande.
- Les prix s'écrivent avec une virgule ; on connaît les principaux commerces.

## Exercices

### Exercice 1 — Complétez avec un article

(a) Je voudrais ___ baguette. (b) Je mange ___ pain le matin. (c) Elle boit ___ eau. (d) Je ne mange pas ___ viande. (e) Un kilo ___ pommes, s'il vous plaît.

```solution-text
(a) une baguette. (b) du pain. (c) de l'eau. (d) de viande (négation). (e) de pommes (quantité).
```

### Exercice 2 — Écrivez un dialogue

Écrivez un court dialogue au marché : vous achetez un kilo de tomates et deux cents grammes de fromage, vous demandez le prix et vous payez par carte.

```solution-text
— Bonjour, monsieur ! Je voudrais un kilo de tomates, s'il vous plaît.
— Voilà. Et avec ceci ?
— Deux cents grammes de fromage, s'il vous plaît.
— Voilà. Ce sera tout ?
— Oui, merci. C'est combien ?
— Ça fait 7,50 euros.
— Je peux payer par carte ?
— Bien sûr. Merci, bonne journée !
— Merci, au revoir !
```
"""

M2_L3 = r"""
## Se déplacer en ville

Daniel cherche son chemin et prend les transports en commun.

```text
Daniel : Excusez-moi, madame, pour aller à la gare Part-Dieu, s'il vous plaît ?
Une passante : Vous pouvez prendre le métro, ligne B. La station est au bout de la rue.
Daniel : C'est loin à pied ?
La passante : Oui, assez loin, environ trente minutes. Le métro, c'est plus rapide.
Daniel : Merci beaucoup !
La passante : Je vous en prie.
```

## Demander son chemin

```text
Excusez-moi, où est la poste, s'il vous plaît ?
Pour aller à la gare, s'il vous plaît ?
Il y a une pharmacie près d'ici ?
C'est loin ? C'est près ?
```

## Indiquer le chemin

```text
Allez tout droit.               (Go straight ahead.)
Tournez à droite / à gauche.    (Turn right / left.)
Prenez la première rue à droite.
Traversez la place / le pont.
Continuez jusqu'au feu.         (Continue to the traffic lights.)
C'est à côté de la banque.      (It's next to the bank.)
C'est en face de l'église.      (It's opposite the church.)
C'est entre la poste et le café.
```

**L'impératif** sert à donner une instruction : on utilise le verbe sans pronom. Avec vous : allez, tournez, prenez. Avec tu : va, tourne, prends.

## Les prépositions de lieu

- **à côté de** (next to), **en face de** (opposite), **près de** (near), **loin de** (far from)
- **devant** (in front of), **derrière** (behind), **entre** (between)
- **à droite de**, **à gauche de**
- **au coin de** (at the corner of)

Attention : **de + le = du** (à côté du café), **de + les = des** (près des magasins).

## Les villes et les pays

- **à** + ville : à Lyon, à Paris, à São Paulo.
- **en** + pays féminin (souvent terminé par -e) : en France, en Espagne, en Italie.
- **au** + pays masculin : au Brésil, au Maroc, au Canada, au Portugal.
- **aux** + pays pluriel : aux États-Unis.

## Les transports

| Transport | Phrase |
|---|---|
| le métro, le bus, le tramway, le train | **prendre** le métro, **aller en** bus |
| la voiture, le taxi | aller **en** voiture |
| le vélo | aller **à** vélo (ou en vélo à l'oral) |
| à pied | aller **à pied** (on foot) |

```text
Un ticket, s'il vous plaît.
Un aller simple / un aller-retour pour Grenoble.
À quelle heure part le prochain train ?
Le train part de quelle voie ?
```

Dans les grandes villes, on peut acheter un **abonnement** mensuel de transports. Beaucoup d'employeurs remboursent une partie de l'abonnement de transports en commun de leurs salariés.

## Le verbe aller

| Pronom | aller |
|---|---|
| je | vais |
| tu | vas |
| il / elle / on | va |
| nous | allons |
| vous | allez |
| ils / elles | vont |

**aller + à** : je vais **à la** gare, **au** restaurant (à + le = au), **aux** toilettes (à + les = aux).

## À retenir

- Demander son chemin : « Excusez-moi, pour aller à…, s'il vous plaît ? ».
- Indiquer : allez tout droit, tournez à droite, prenez la première rue ; prépositions à côté de, en face de, entre.
- à + ville, en + pays féminin, au + pays masculin, aux + pays pluriel.
- Aller : je vais, tu vas, il va, nous allons, vous allez, ils vont ; à + le = au, à + les = aux.

## Exercices

### Exercice 1 — Complétez

(a) J'habite ___ Lyon. (b) Ma famille est ___ Brésil. (c) Elle travaille ___ France. (d) Nous allons ___ restaurant. (e) Ils vont ___ États-Unis.

```solution-text
(a) à Lyon. (b) au Brésil. (c) en France. (d) au restaurant. (e) aux États-Unis.
```

### Exercice 2 — Indiquez le chemin

Un touriste vous demande la pharmacie. Elle est : tout droit, puis deuxième rue à gauche, à côté de la boulangerie. Écrivez votre réponse.

```solution-text
« Allez tout droit, puis prenez la deuxième rue à gauche. La pharmacie est à côté de la boulangerie. »
```
"""

M3_L1 = r"""
## Raconter au passé : le passé composé

Le lundi, Daniel raconte son week-end à Karim.

```text
Karim : Tu as passé un bon week-end ?
Daniel : Oui, très bon ! Samedi, j'ai travaillé le midi. Le soir, je suis allé au cinéma avec des
collègues. Dimanche, je me suis levé tard, j'ai visité le Vieux-Lyon et j'ai mangé une spécialité
lyonnaise. Et toi ?
Karim : Moi, je suis resté à la maison. J'ai regardé un match de football.
```

## La formation du passé composé

Le **passé composé** exprime une action terminée dans le passé. Il se forme avec :

**avoir** ou **être** au présent + **participe passé**

```text
J'ai travaillé.      (I worked / I have worked.)
Je suis allé.        (I went.)
```

## Le participe passé

| Infinitif | Participe passé |
|---|---|
| Verbes en **-er** : parler, manger, visiter | parl**é**, mang**é**, visit**é** |
| finir, choisir | fin**i**, chois**i** |
| avoir, être | **eu**, **été** |
| faire | **fait** |
| prendre, comprendre | **pris**, **compris** |
| voir | **vu** |
| boire | **bu** |
| lire | **lu** |
| venir | **venu** |
| mettre | **mis** |
| écrire | **écrit** |
| pouvoir, vouloir, devoir | **pu**, **voulu**, **dû** |

## Avec avoir

La plupart des verbes utilisent **avoir** :

```text
J'ai mangé.   Tu as vu le film ?   Il a pris le métro.   Nous avons fini.
Vous avez compris ?   Elles ont fait les courses.
```

## Avec être

Une quinzaine de verbes de **mouvement** ou de **changement d'état** utilisent **être** : aller, venir, arriver, partir, entrer, sortir, monter, descendre, naître, mourir, rester, tomber, retourner, devenir, revenir.

Avec **être**, le participe passé **s'accorde** avec le sujet :

```text
Il est allé au cinéma.         Elle est allée au cinéma.
Ils sont arrivés hier.         Elles sont arrivées hier.
```

Les **verbes pronominaux** utilisent aussi être : je me suis levé(e), elle s'est reposée.

## La négation au passé composé

**Ne … pas** se place autour de l'**auxiliaire** :

```text
Je n'ai pas mangé.      Elle n'est pas venue.     Nous ne sommes pas sortis.
```

## Les indicateurs de temps du passé

- **hier** (yesterday), **avant-hier**
- **la semaine dernière**, **le mois dernier**, **l'année dernière**
- **il y a** deux jours (two days ago)
- **samedi dernier**
- **d'abord, ensuite, puis, après, enfin** (pour raconter dans l'ordre)

## À retenir

- Le passé composé = avoir ou être au présent + participe passé ; il exprime une action terminée.
- Participe passé : -er → -é ; et des participes irréguliers à apprendre (fait, pris, vu, eu, été…).
- Les verbes de mouvement et pronominaux utilisent être ; le participe s'accorde alors avec le sujet.
- La négation entoure l'auxiliaire : je n'ai pas mangé.

## Exercices

### Exercice 1 — Conjuguez au passé composé

(a) Nous (visiter) le musée. (b) Elle (aller) au marché. (c) Je (prendre) le bus. (d) Ils (arriver) en retard. (e) Tu (faire) les courses ?

```solution-text
(a) Nous avons visité le musée. (b) Elle est allée au marché. (c) J'ai pris le bus.
(d) Ils sont arrivés en retard. (e) Tu as fait les courses ?
```

### Exercice 2 — Racontez

Racontez votre dernier week-end en quatre phrases au passé composé.

```solution-text
Exemple : Samedi matin, je suis allé au marché. J'ai acheté des fruits et des légumes. L'après-midi,
j'ai téléphoné à ma famille. Dimanche, je suis resté à la maison et j'ai lu un livre.
```
"""

M3_L2 = r"""
## Parler du futur et de ses projets

Daniel parle de ses projets avec Madame Morel.

```text
Mme Morel : Votre femme arrive bientôt ?
Daniel : Oui, elle va arriver en juin avec notre fils. Nous allons chercher un appartement plus grand.
Mme Morel : Et votre fils ira à l'école ici ?
Daniel : Oui, il commencera l'école en septembre. Moi, je vais suivre des cours de français le soir.
Plus tard, j'aimerais ouvrir mon propre restaurant.
Mme Morel : Quel beau projet !
```

## Le futur proche

Le **futur proche** exprime une action prévue, souvent proche. C'est la forme la plus utilisée à l'oral :

**aller** au présent + **infinitif**

```text
Je vais travailler demain.        (I'm going to work tomorrow.)
Nous allons chercher un appartement.
Il va pleuvoir.
Tu vas venir à la fête ?
```

Négation : « Je **ne** vais **pas** travailler demain. »

## Le futur simple

Le **futur simple** exprime une action future, des projets, des prévisions, souvent à l'écrit ou pour un futur plus lointain.

Formation : **infinitif** + terminaisons **-ai, -as, -a, -ons, -ez, -ont**

| Pronom | travailler | finir |
|---|---|---|
| je | travailler**ai** | finir**ai** |
| tu | travailler**as** | finir**as** |
| il / elle | travailler**a** | finir**a** |
| nous | travailler**ons** | finir**ons** |
| vous | travailler**ez** | finir**ez** |
| ils / elles | travailler**ont** | finir**ont** |

Pour les verbes en **-re**, on enlève le **e** final : prendre → je **prendr**ai.

Quelques verbes irréguliers fréquents :

```text
être → je serai      avoir → j'aurai      aller → j'irai      faire → je ferai
venir → je viendrai  pouvoir → je pourrai voir → je verrai    vouloir → je voudrai
devoir → je devrai   savoir → je saurai
```

## Les indicateurs de temps du futur

- **demain** (tomorrow), **après-demain**
- **la semaine prochaine**, **le mois prochain**, **l'année prochaine**
- **dans** deux jours (in two days)
- **bientôt** (soon), **plus tard** (later)

## Exprimer un souhait ou un projet

```text
J'aimerais ouvrir un restaurant.   (I would like to…)
Je voudrais apprendre à conduire.
J'ai envie de voyager.              (I feel like…)
J'espère trouver un appartement.    (I hope to…)
Mon objectif, c'est de passer le niveau B1.
```

## Faire des projets ensemble

```text
On va au cinéma samedi ?
Tu es libre demain soir ?
Ça te dit d'aller au parc ?         (Do you fancy…?)
— Oui, avec plaisir ! / D'accord ! / Désolé, je ne peux pas, je travaille.
On se retrouve à quelle heure ? À 18 heures devant la station.
```

## À retenir

- Le futur proche (aller + infinitif) exprime une action prévue ; c'est la forme la plus courante à l'oral.
- Le futur simple : infinitif + -ai, -as, -a, -ons, -ez, -ont ; verbes irréguliers à apprendre (serai, aurai, irai, ferai).
- Indicateurs : demain, la semaine prochaine, dans deux jours, bientôt.
- Souhaits et projets : j'aimerais, je voudrais, j'ai envie de, j'espère.

## Exercices

### Exercice 1 — Futur proche

Transformez au futur proche : (a) Je travaille samedi. (b) Nous visitons Paris. (c) Elle cherche un appartement.

```solution-text
(a) Je vais travailler samedi. (b) Nous allons visiter Paris. (c) Elle va chercher un appartement.
```

### Exercice 2 — Futur simple

Conjuguez au futur simple : (a) Nous (être) à Lyon en juin. (b) Il (avoir) 7 ans en mars. (c) Je (aller) à la préfecture lundi. (d) Vous (pouvoir) venir ?

```solution-text
(a) Nous serons à Lyon en juin. (b) Il aura 7 ans en mars. (c) J'irai à la préfecture lundi.
(d) Vous pourrez venir ?
```
"""

M3_L3 = r"""
## Se loger

Daniel cherche un appartement pour sa famille. Il lit une annonce et appelle l'agence.

```text
Annonce : Lyon 7e – T3, 65 m², 2 chambres, salon, cuisine équipée, salle de bain, balcon.
3e étage avec ascenseur. Proche métro et commerces. Loyer : 950 € charges comprises.
Libre au 1er juin.

Daniel : Bonjour, je vous appelle pour l'annonce du T3 dans le 7e arrondissement. Il est toujours libre ?
Agent : Oui, monsieur. Vous voulez le visiter ?
Daniel : Oui, avec plaisir. Les charges comprennent le chauffage ?
Agent : Oui, le chauffage collectif est compris. Vous êtes disponible jeudi à 17 heures ?
Daniel : Parfait. Quels documents faut-il pour le dossier ?
Agent : Une pièce d'identité, vos trois derniers bulletins de salaire, votre contrat de travail et
votre dernier avis d'imposition si vous en avez un.
```

## Le vocabulaire du logement

| Mot | Sens |
|---|---|
| un **appartement**, une **maison** | apartment, house |
| un **studio** | une seule pièce principale |
| un **T2 / F2**, **T3 / F3** | appartement avec 2 ou 3 pièces principales (sans compter cuisine et salle de bain) |
| le **salon**, la **chambre**, la **cuisine**, la **salle de bain**, les **toilettes** | living room, bedroom, kitchen, bathroom, toilet |
| le **loyer** | rent |
| les **charges** | frais en plus du loyer (eau, entretien de l'immeuble, parfois chauffage) |
| **charges comprises (CC)** | charges incluses dans le prix |
| la **caution** / le **dépôt de garantie** | somme versée à l'entrée, rendue au départ si le logement est en bon état |
| le **bail** | le contrat de location |
| le **propriétaire**, le **locataire** | landlord, tenant |
| meublé / vide | furnished / unfurnished |

## Le dossier de location

Pour louer, le propriétaire ou l'agence demande souvent un **dossier** : pièce d'identité, justificatifs de revenus (bulletins de salaire), contrat de travail, parfois un **garant** (une personne qui paiera si le locataire ne paie pas). Il existe des garanties publiques gratuites, comme la **garantie Visale**, qui peuvent remplacer un garant personnel sous conditions. Certains documents ne peuvent pas être demandés par la loi (par exemple un relevé de compte bancaire ou un dossier médical).

## L'état des lieux

À l'entrée et à la sortie, le propriétaire et le locataire font un **état des lieux** : ils vérifient ensemble l'état du logement (murs, sols, équipements) et l'écrivent dans un document signé. C'est important pour récupérer le dépôt de garantie.

## Les aides au logement

Selon ses revenus, on peut demander une **aide au logement** à la Caisse d'allocations familiales (**CAF**). La demande se fait sur le site caf.fr.

## Décrire son logement

```text
J'habite dans un appartement de trois pièces.
Il y a deux chambres, un salon et une petite cuisine.
L'appartement est au troisième étage, il est clair et calme.
Il y a un balcon mais il n'y a pas de parking.
```

**Il y a** (there is / there are) ; négation : **il n'y a pas de**.

## Les problèmes dans le logement

```text
Le chauffage ne marche pas.         Il y a une fuite d'eau.
La lumière ne fonctionne pas.       La serrure est cassée.
Je dois appeler le propriétaire / le syndic / un plombier.
```

## À retenir

- Vocabulaire : loyer, charges comprises, dépôt de garantie, bail, propriétaire, locataire, T2/T3.
- Le dossier de location contient pièce d'identité, justificatifs de revenus, contrat de travail, parfois un garant ou une garantie Visale.
- L'état des lieux d'entrée et de sortie est essentiel ; la CAF verse des aides au logement selon les revenus.
- « Il y a » sert à décrire ; on sait signaler un problème dans le logement.

## Exercices

### Exercice 1 — Comprendre une annonce

Lisez l'annonce : « Villeurbanne – Studio meublé 25 m², 4e sans ascenseur, 520 € + 40 € de charges, dépôt de garantie 1 mois. » Répondez : (a) Combien de pièces principales ? (b) Le logement est-il meublé ? (c) Quel est le montant total à payer chaque mois ? (d) Y a-t-il un ascenseur ?

```solution-text
(a) Une seule pièce principale (studio). (b) Oui, il est meublé. (c) 520 + 40 = 560 € par mois.
(d) Non, il n'y a pas d'ascenseur (4e étage sans ascenseur).
```

### Exercice 2 — Signalez un problème

Écrivez un court message à votre propriétaire : le chauffage ne fonctionne pas depuis hier.

```solution-text
« Bonjour Monsieur Durand, je vous écris parce que le chauffage de mon appartement ne fonctionne pas
depuis hier soir. Pouvez-vous envoyer un technicien rapidement, s'il vous plaît ? Je suis disponible
tous les jours après 16 heures. Merci beaucoup. Cordialement, Daniel Souza (3e étage, porte gauche). »
```
"""

M4_L1 = r"""
## La santé et les démarches

Le fils de Daniel a de la fièvre. Daniel appelle le médecin.

```text
Secrétaire : Cabinet du docteur Lambert, bonjour.
Daniel : Bonjour, madame. Je voudrais prendre un rendez-vous pour mon fils, s'il vous plaît.
Il a de la fièvre et il a mal à la gorge.
Secrétaire : Il a quel âge ?
Daniel : Six ans.
Secrétaire : Le docteur peut le voir aujourd'hui à 17 h 30. Ça vous convient ?
Daniel : Oui, parfait. Merci beaucoup.
Secrétaire : C'est à quel nom ?
Daniel : Souza. S-O-U-Z-A.
```

## Le corps et la douleur

Pour dire où on a mal : **avoir mal à** + partie du corps.

```text
J'ai mal à la tête.     (à + la)         J'ai mal au ventre.     (à + le = au)
J'ai mal au dos.                         J'ai mal aux dents.     (à + les = aux)
J'ai mal à l'oreille.   (à + l')         J'ai mal à la gorge.
```

Autres expressions :

```text
J'ai de la fièvre.      (I have a fever.)
Je tousse.              (I'm coughing.)
J'ai un rhume.          (I have a cold.)
Je suis malade.         (I'm ill.)
Je suis fatigué(e).
Je me suis coupé(e) / brûlé(e).
Je suis allergique à…
```

## Chez le médecin

```text
Médecin : Qu'est-ce qui ne va pas ?
Daniel : Mon fils a de la fièvre depuis hier.
Médecin : Combien de degrés ?
Daniel : 38,5.
Médecin : Il prend des médicaments ?
Daniel : Non, rien.
Médecin : C'est une angine. Je vous fais une ordonnance. Il doit prendre ce médicament trois fois
par jour pendant six jours.
```

L'**ordonnance** est le document du médecin pour acheter des médicaments à la **pharmacie**.

## Le système de santé en France

- La **carte Vitale** est la carte d'assurance maladie. Elle permet le remboursement des soins par la **Sécurité sociale** (Assurance maladie). On s'inscrit auprès de la **CPAM** ; les informations sont sur **ameli.fr**.
- Une **mutuelle** (complémentaire santé) rembourse une partie des frais non pris en charge par la Sécurité sociale. Les salariés du secteur privé ont en général une mutuelle d'entreprise.
- Il est conseillé de déclarer un **médecin traitant** (médecin habituel) pour être mieux remboursé.
- On peut prendre rendez-vous par téléphone ou sur des plateformes en ligne.

## Les urgences

```text
15 : SAMU (urgence médicale)
17 : police
18 : pompiers
112 : numéro d'urgence européen (depuis tout téléphone)
114 : numéro d'urgence par SMS pour les personnes sourdes ou malentendantes
```

En cas d'urgence, on explique : **qui** (« mon fils de six ans »), **quoi** (« il ne respire pas bien »), **où** (adresse précise). Pour un conseil médical en dehors des heures d'ouverture, on peut appeler le **médecin de garde** ou le service d'accès aux soins selon les organisations locales.

## Les démarches administratives

Daniel fait aussi des démarches : titre de séjour, ouverture d'un compte bancaire, inscription de son fils à l'école. Phrases utiles :

```text
Je voudrais prendre rendez-vous.
Quels documents faut-il apporter ?
Pouvez-vous répéter plus lentement, s'il vous plaît ?
Je ne comprends pas ce mot. Qu'est-ce que ça veut dire ?
Comment ça s'écrit ?
Est-ce que je peux faire la démarche en ligne ?
```

Les sites officiels **service-public.fr** et **france-visas.gouv.fr** (ainsi que le site de l'administration des étrangers en France) expliquent les démarches.

## À retenir

- Avoir mal à + partie du corps : à la tête, au ventre, aux dents, à l'oreille.
- Chez le médecin : symptômes, ordonnance, pharmacie ; carte Vitale, Sécurité sociale, mutuelle, médecin traitant.
- Numéros d'urgence : 15, 17, 18, 112 (et 114 par SMS) ; on dit qui, quoi, où.
- Pour les démarches : demander les documents, faire répéter, faire épeler ; s'appuyer sur les sites officiels.

## Exercices

### Exercice 1 — Avoir mal à

Complétez : (a) J'ai mal ___ tête. (b) Il a mal ___ ventre. (c) Elle a mal ___ dents. (d) J'ai mal ___ oreille.

```solution-text
(a) à la tête. (b) au ventre. (c) aux dents. (d) à l'oreille.
```

### Exercice 2 — Appeler les urgences

Votre voisin est tombé dans l'escalier et ne peut plus se lever. Quel numéro appelez-vous et que dites-vous ?

```solution-text
J'appelle le 15 (SAMU) ou le 112. « Bonjour, mon voisin, un homme d'environ 70 ans, est tombé dans
l'escalier. Il ne peut pas se lever et il a très mal à la jambe. Il est conscient et il parle.
L'adresse est 12 rue Paul Bert, Lyon 3e, au deuxième étage. Je m'appelle Daniel Souza, mon numéro est
le 06 … » Puis je reste en ligne et je suis les conseils.
```
"""

M4_L2 = r"""
## Le français au travail

Daniel commence son travail au restaurant. Il doit comprendre les consignes, poser des questions et communiquer avec ses collègues.

```text
Chef : Daniel, tu peux éplucher les pommes de terre et couper les oignons, s'il te plaît ?
Daniel : Oui, chef. Je coupe les oignons comment ? En rondelles ?
Chef : Non, émincés, finement. Après, tu prépares la sauce pour le poisson.
Daniel : D'accord. Excuse-moi, je n'ai pas compris le mot « émincés ».
Chef : Émincé, ça veut dire coupé en lamelles très fines. Regarde, comme ça.
Daniel : Ah, d'accord, merci !
```

## Comprendre et faire répéter

Il est **normal** de ne pas tout comprendre. Il vaut mieux demander que faire une erreur :

```text
Pardon, je n'ai pas compris.
Vous pouvez répéter, s'il vous plaît ? / Tu peux répéter ?
Vous pouvez parler plus lentement ?
Qu'est-ce que ça veut dire, « … » ?
Comment on dit « … » en français ?
Vous pouvez me montrer ?
Si j'ai bien compris, je dois… ?
```

La dernière phrase (**reformuler**) permet de vérifier qu'on a bien compris une consigne importante.

## Les consignes et l'impératif

Au travail, les consignes utilisent souvent l'**impératif** :

```text
Lavez-vous les mains avant de commencer.
Mettez la tenue de travail.
Ne touchez pas la machine sans formation.
Rangez les produits dans la chambre froide.
Attention, c'est chaud !
```

Négatif : **ne + verbe + pas** (Ne touchez pas).

## Le vocabulaire du travail

| Mot | Sens |
|---|---|
| le **contrat de travail** (CDI, CDD) | employment contract (permanent, fixed-term) |
| le **salaire**, le **bulletin de paie** | salary, payslip |
| les **horaires**, le **planning** | working hours, schedule |
| les **congés** | holidays |
| le **responsable**, le **chef**, le **collègue** | manager, boss, colleague |
| la **pause** | break |
| la **réunion** | meeting |
| la **formation** | training |
| un **arrêt maladie** | sick leave |

## Les relations au travail

- On dit **bonjour** à ses collègues en arrivant, souvent avec une poignée de main ou simplement à l'oral (la bise dépend des habitudes de l'équipe).
- On utilise **vous** avec le directeur et les clients, sauf si on vous propose le « tu ». En cuisine, le tutoiement est fréquent entre collègues.
- On prévient si on est **en retard** ou **absent** :

```text
Bonjour chef, c'est Daniel. Je suis désolé, mon métro est bloqué. Je vais arriver avec 20 minutes de
retard.
Bonjour, je suis malade aujourd'hui, je ne peux pas venir. Je vais voir le médecin et je vous envoie
l'arrêt de travail.
```

## Poser des questions sur son travail

```text
À quelle heure je commence demain ?
Quand est-ce que je peux prendre mes congés ?
Je n'ai pas reçu mon bulletin de paie, à qui je dois demander ?
Est-ce que je peux suivre une formation ?
```

## La sécurité

Daniel apprend les mots de la **sécurité** : « Attention ! », « Danger », « Interdit », « Sortie de secours », « extincteur », « chaussures de sécurité », « gants ». Il demande toujours une explication s'il ne comprend pas une consigne de sécurité.

## À retenir

- Il est normal de faire répéter : « Vous pouvez répéter ? », « Qu'est-ce que ça veut dire ? », « Si j'ai bien compris… ».
- Les consignes utilisent l'impératif : lavez-vous les mains, ne touchez pas.
- Vocabulaire : contrat, salaire, bulletin de paie, horaires, congés, collègue, formation, arrêt maladie.
- On prévient en cas de retard ou d'absence et on demande toujours une explication pour la sécurité.

## Exercices

### Exercice 1 — Faites répéter

Votre responsable parle très vite et utilise un mot que vous ne connaissez pas : « inventaire ». Écrivez deux phrases pour réagir.

```solution-text
« Excusez-moi, vous pouvez parler plus lentement, s'il vous plaît ? » et « Qu'est-ce que ça veut dire,
« inventaire » ? » (On peut aussi reformuler : « Si j'ai bien compris, je dois compter les produits ? »)
```

### Exercice 2 — Prévenez d'un retard

Écrivez un message à votre responsable : votre bus est en panne, vous arriverez avec 30 minutes de retard.

```solution-text
« Bonjour Madame Leroy, c'est Daniel. Je suis désolé, mon bus est en panne. Je vais arriver avec
30 minutes de retard. Merci de votre compréhension. »
```
"""

M4_L3 = r"""
## Comprendre des documents simples

Dans la vie quotidienne, Daniel doit lire de nombreux **documents** : affiches, horaires, courriers, formulaires, messages. Il apprend à trouver rapidement les informations importantes.

## Les stratégies de lecture

1. **Regarder** le document : de quel type de document s'agit-il ? (une affiche, une facture, un courrier, un formulaire)
2. **Repérer** les informations principales : qui ? quoi ? quand ? où ? combien ?
3. **Chercher** les mots connus et les chiffres (dates, horaires, prix).
4. **Deviner** le sens des mots inconnus grâce au contexte.
5. **Utiliser** un dictionnaire ou une application de traduction pour les mots importants.

Il n'est pas nécessaire de comprendre **tous** les mots pour comprendre le message.

## Une affiche

```text
MAIRIE DE LYON 7e
Fête de quartier
Samedi 14 juin, de 14 h à 22 h
Place Jean-Macé
Concerts – Repas partagé – Jeux pour enfants
Entrée libre
Renseignements : mairie7@exemple.fr
```

Questions : Quoi ? Une fête de quartier. Quand ? Samedi 14 juin, de 14 h à 22 h. Où ? Place Jean-Macé. Combien ? Gratuit (« entrée libre »).

## Un courrier administratif

Les courriers officiels ont une structure habituelle :

```text
[Expéditeur : nom et adresse de l'organisme]
[Destinataire : votre nom et adresse]
[Lieu et date]
Objet : Rendez-vous pour le renouvellement de votre titre de séjour
Madame, Monsieur,
Nous vous informons que votre rendez-vous est fixé au mardi 3 mars à 9 h 30.
Merci de vous présenter avec les documents suivants : passeport, justificatif de domicile de moins
de trois mois, trois photos d'identité.
En cas d'empêchement, merci de nous prévenir au moins 48 heures à l'avance.
Veuillez agréer, Madame, Monsieur, l'expression de nos salutations distinguées.
```

Les informations clés sont souvent dans l'**objet**, les **dates** et la liste des **documents** à apporter. « Justificatif de domicile » = un document qui prouve votre adresse (facture d'électricité, quittance de loyer).

## Un formulaire

Mots fréquents dans les formulaires :

| Mot | Sens |
|---|---|
| Nom | last name (en France, le nom de famille) |
| Prénom | first name |
| Date de naissance | date of birth (format JJ/MM/AAAA : 25/03/1993) |
| Lieu de naissance | place of birth |
| Nationalité | nationality |
| Adresse, code postal, ville | address, postcode, city |
| Situation familiale | célibataire, marié(e), pacsé(e), divorcé(e), veuf (veuve) |
| Profession | job |
| Signature | signature |
| Cocher la case | tick the box |

En France, la date s'écrit dans l'ordre **jour / mois / année**.

## Une facture

Sur une facture (électricité, téléphone), on repère : le **montant à payer**, la **date limite** de paiement, la **période** concernée et le **mode de paiement** (prélèvement automatique, carte, virement).

## Les messages et emails

```text
Bonjour Daniel,
La réunion d'équipe de lundi est déplacée à mardi 10 h, dans le bureau du directeur.
Merci de confirmer votre présence.
Bonne journée,
Sophie
```

Informations : la réunion change de jour (mardi), heure (10 h), lieu (bureau du directeur) ; action demandée : confirmer.

## À retenir

- Pour lire un document : identifier son type, repérer qui, quoi, quand, où, combien, s'appuyer sur les mots connus et le contexte.
- Les courriers officiels contiennent un objet, des dates et une liste de documents à apporter.
- Les formulaires utilisent des mots fréquents (nom, prénom, date de naissance) ; la date s'écrit jour/mois/année.
- Sur une facture, on repère le montant, la date limite et le mode de paiement.

## Exercices

### Exercice 1 — Lisez le message

« Bonjour, la pharmacie sera fermée le lundi 1er mai (jour férié). Pharmacie de garde : Pharmacie du Centre, 5 place Bellecour. » Répondez : (a) Quel jour la pharmacie est-elle fermée ? (b) Pourquoi ? (c) Où aller ce jour-là ?

```solution-text
(a) Le lundi 1er mai. (b) Parce que c'est un jour férié. (c) À la pharmacie de garde, la Pharmacie du
Centre, 5 place Bellecour.
```

### Exercice 2 — Remplissez un formulaire

Daniel Souza est né le 12 août 1993 à São Paulo, il est marié et cuisinier. Écrivez sa date de naissance au format français, sa situation familiale et sa profession.

```solution-text
Date de naissance : 12/08/1993 ; situation familiale : marié ; profession : cuisinier.
Nom : SOUZA ; prénom : Daniel ; lieu de naissance : São Paulo (Brésil).
```
"""

M5_L1 = r"""
## Donner son opinion

Au niveau **B1**, on apprend à exprimer son opinion, à argumenter simplement et à participer à une discussion. Au restaurant, l'équipe discute d'un nouveau menu.

```text
Chef : Qu'est-ce que vous pensez de ce nouveau plat végétarien ?
Daniel : À mon avis, c'est une très bonne idée. Beaucoup de clients demandent des plats sans viande.
Karim : Je suis d'accord avec Daniel, mais je pense que le prix est un peu élevé.
Lucie : Moi, je ne suis pas d'accord. Les produits sont bio, c'est normal que ce soit plus cher.
Daniel : C'est vrai. Par contre, on pourrait proposer une portion plus petite à un prix plus bas.
Chef : Bonne idée !
```

## Exprimer son opinion

```text
Je pense que…         Je crois que…          Je trouve que…
À mon avis, …         Pour moi, …            Selon moi, …
J'ai l'impression que…
Je ne pense pas que… (+ subjonctif, à reconnaître au niveau B1)
```

## Être d'accord ou pas

| D'accord | Pas d'accord | Nuancer |
|---|---|---|
| Je suis d'accord (avec toi / vous). | Je ne suis pas d'accord. | Oui, mais… |
| Tout à fait. / Exactement. | Je ne suis pas sûr(e). | C'est vrai, par contre… |
| Tu as raison. | Je ne pense pas. | Ça dépend. |
| C'est une bonne idée. | Je vois les choses autrement. | D'un côté…, de l'autre… |

En France, on aime **discuter** et débattre : exprimer un désaccord poliment est normal et ne signifie pas un conflit.

## Argumenter simplement

Pour justifier son opinion, on utilise des **connecteurs** :

```text
Cause : parce que, car, comme
  Je préfère le tram parce que c'est plus rapide.
Conséquence : donc, alors, c'est pourquoi
  Il pleut, donc je prends le bus.
Opposition : mais, par contre, pourtant, cependant
  Le loyer est cher, mais l'appartement est grand.
Addition : et, aussi, de plus, en plus
  Le quartier est calme. De plus, il y a une école à côté.
Exemple : par exemple
Conclusion : enfin, finalement, en conclusion
```

## Comparer

```text
plus … que     Le tram est plus rapide que le bus.
moins … que    Le bus est moins cher que le taxi.
aussi … que    Lyon est aussi agréable que Marseille.
meilleur(e)    La cuisine de ma mère est meilleure que la mienne.   (bon → meilleur)
mieux          Je parle mieux français maintenant.                    (bien → mieux)
```

## Le conditionnel pour suggérer

Le **conditionnel** sert à faire une suggestion polie ou à exprimer un souhait :

```text
On pourrait proposer une portion plus petite.     (We could…)
Tu devrais demander une formation.                 (You should…)
Ce serait bien d'avoir une pause plus longue.     (It would be nice…)
Je voudrais / J'aimerais…
```

Formation : radical du futur + terminaisons de l'imparfait (**-ais, -ais, -ait, -ions, -iez, -aient**) : je pourr**ais**, tu devr**ais**, ce ser**ait**.

## À retenir

- Opinion : je pense que, je trouve que, à mon avis, selon moi.
- Accord et désaccord : je suis d'accord, tu as raison, je ne suis pas d'accord, oui mais, ça dépend.
- Connecteurs : parce que, donc, mais, par contre, de plus, par exemple, enfin.
- Comparaisons (plus, moins, aussi… que ; meilleur, mieux) et conditionnel pour suggérer (on pourrait, tu devrais).

## Exercices

### Exercice 1 — Donnez votre opinion

Donnez votre opinion sur la question « Est-il préférable de vivre en ville ou à la campagne ? » en trois phrases avec au moins deux connecteurs.

```solution-text
Exemple : À mon avis, il est préférable de vivre en ville parce qu'il y a plus de transports et de
travail. De plus, on trouve facilement des écoles et des médecins. Par contre, la vie est plus chère et
plus bruyante, donc la campagne peut être agréable pour les familles.
```

### Exercice 2 — Comparez

Comparez le métro et le vélo avec trois phrases (plus … que, moins … que, aussi … que).

```solution-text
Le métro est plus rapide que le vélo pour les longues distances. Le vélo est moins cher que le métro.
Le vélo est aussi pratique que le métro pour aller au travail dans le centre-ville.
```
"""

M5_L2 = r"""
## Raconter et décrire au passé : l'imparfait

Pour raconter une histoire au passé, on utilise deux temps : le **passé composé** (vu au module 3) et l'**imparfait**. Daniel raconte son arrivée en France.

```text
Quand je suis arrivé à Lyon, il faisait froid et il pleuvait. Je ne connaissais personne et je ne
parlais pas bien français. J'avais un peu peur. Le premier jour, je suis allé au restaurant et le chef
m'a présenté à l'équipe. Les collègues étaient très gentils. Petit à petit, j'ai appris le vocabulaire
de la cuisine et maintenant, je me sens chez moi ici.
```

## La formation de l'imparfait

On prend le radical de **nous** au présent, on enlève **-ons**, et on ajoute : **-ais, -ais, -ait, -ions, -iez, -aient**.

```text
parler → nous parlons → parl-     je parlais, tu parlais, il parlait, nous parlions, vous parliez,
                                   ils parlaient
faire → nous faisons → fais-      je faisais
avoir → nous avons → av-          j'avais
aller → nous allons → all-        j'allais
```

Seule exception : **être** → **ét-** : j'étais, tu étais, il était, nous étions, vous étiez, ils étaient.

## Imparfait ou passé composé ?

| Imparfait | Passé composé |
|---|---|
| La **description**, le décor : « Il faisait froid. » | Une **action** précise et terminée : « Je suis arrivé. » |
| Les **sentiments**, l'état : « J'avais peur. » | Un **événement** : « Le chef m'a présenté. » |
| L'**habitude** dans le passé : « Au Brésil, je travaillais à la plage. » | Une action avec une **durée limitée** : « J'ai travaillé trois ans à São Paulo. » |
| Une action **en cours** interrompue : « Je cuisinais… » | L'action qui **interrompt** : « … quand le téléphone a sonné. » |

On peut imaginer un film : l'**imparfait** décrit le décor et la situation ; le **passé composé** raconte les actions qui font avancer l'histoire.

## Les indicateurs de l'habitude

**Avant**, **autrefois**, **quand j'étais petit**, **tous les jours**, **le samedi**, **d'habitude** introduisent souvent l'imparfait :

```text
Quand j'étais petit, j'habitais près de la mer. Tous les étés, nous allions chez mes grands-parents.
```

## Raconter une expérience

Pour raconter de façon claire :

```text
Situer : L'année dernière, … / Il y a deux ans, … / Quand je suis arrivé en France, …
Décrire (imparfait) : Il faisait beau. J'étais content.
Raconter (passé composé) : D'abord, j'ai… Ensuite, je suis allé… Tout à coup, …
Conclure : Finalement, … / C'était une belle expérience.
```

## Exprimer ses sentiments

```text
J'étais content(e) / heureux (heureuse) / triste / inquiet (inquiète) / surpris(e) / fier (fière).
Ça m'a fait plaisir.     J'ai eu peur.     J'étais stressé(e).     C'était difficile, mais…
```

## À retenir

- L'imparfait : radical de nous au présent + -ais, -ais, -ait, -ions, -iez, -aient ; être → j'étais.
- Imparfait : description, sentiments, habitudes, action en cours ; passé composé : actions et événements terminés.
- Les indicateurs d'habitude (avant, quand j'étais petit, tous les jours) introduisent souvent l'imparfait.
- Raconter : situer, décrire, raconter dans l'ordre, conclure.

## Exercices

### Exercice 1 — Conjuguez à l'imparfait

(a) Avant, je (habiter) à São Paulo. (b) Nous (être) très jeunes. (c) Il (faire) chaud. (d) Ils (avoir) un chien.

```solution-text
(a) Avant, j'habitais à São Paulo. (b) Nous étions très jeunes. (c) Il faisait chaud. (d) Ils avaient
un chien.
```

### Exercice 2 — Imparfait ou passé composé ?

Complétez : « Hier, je (préparer) le dîner quand mon ami (téléphoner). Il (être) très content : il (trouver) un nouveau travail. »

```solution-text
« Hier, je préparais le dîner (action en cours) quand mon ami a téléphoné (action qui interrompt). Il
était très content (sentiment) : il a trouvé un nouveau travail (événement). »
```
"""

M5_L3 = r"""
## Écrire et s'exprimer au niveau B1

Au niveau B1, on doit pouvoir **écrire** des textes simples et cohérents (email, message, récit, lettre de motivation courte) et **parler** de façon continue sur des sujets familiers. Daniel prépare une candidature pour un poste de chef de partie.

## L'email formel

```text
Objet : Candidature au poste de chef de partie

Madame, Monsieur,

Je me permets de vous adresser ma candidature pour le poste de chef de partie que vous proposez sur
votre site.

Cuisinier depuis huit ans, j'ai travaillé dans plusieurs restaurants au Brésil et, depuis deux ans,
au restaurant Les Trois Chefs à Lyon. J'ai appris à gérer une équipe en cuisine et à préparer des plats
de la cuisine française et brésilienne.

Je suis motivé, rigoureux et j'aime le travail en équipe. Je serais très heureux de mettre mon
expérience au service de votre restaurant.

Je reste à votre disposition pour un entretien. Vous trouverez mon CV en pièce jointe.

Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées.

Daniel Souza
06 00 00 00 00
```

## Les formules de l'écrit formel

| Partie | Formules |
|---|---|
| Début | Madame, Monsieur, / Madame Dupont, |
| Introduction | Je vous écris pour… / Je me permets de vous contacter au sujet de… |
| Demande | Pourriez-vous… ? / Je vous serais reconnaissant(e) de… |
| Fin | Je reste à votre disposition. / Dans l'attente de votre réponse, … |
| Salutation | Cordialement. (courant) / Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées. (très formel) |

## L'email informel

```text
Salut Karim,
Merci pour la soirée de samedi, c'était super ! On se voit au travail lundi ?
À bientôt,
Daniel
```

## Parler de façon continue

Pour un exposé ou un entretien (par exemple pour un examen de langue ou un entretien d'embauche), on organise ses idées :

```text
Introduction : Je vais vous parler de… / Aujourd'hui, je voudrais présenter…
Développement : Premièrement, … Deuxièmement, … Par exemple, …
Conclusion : Pour conclure, … / En résumé, …
```

## Les diplômes et certifications de français

Pour prouver son niveau (travail, études, démarches administratives), on peut passer des examens reconnus comme le **DELF** (diplôme d'études en langue française, du A1 au B2), le **TCF** ou le **TEF**. Certaines démarches, comme certaines cartes de séjour ou la naturalisation, demandent un niveau minimum de français, fixé par la réglementation et révisé régulièrement : il faut vérifier les exigences actuelles sur les sites officiels.

## Continuer à progresser

- **Écouter** la radio, des podcasts, regarder des séries en français (avec sous-titres en français).
- **Lire** des articles simples, des livres en français facile.
- **Parler** le plus possible : collègues, voisins, associations, échanges linguistiques.
- **Noter** les nouveaux mots dans un carnet et les réviser.
- **Suivre des cours** : les associations, les mairies, les organismes de formation proposent des cours de français ; le **compte personnel de formation** peut financer certaines formations certifiantes en langue.

## Le mini-projet

Préparez votre **présentation personnelle complète** (oral de deux minutes et écrit de 150 mots) : qui vous êtes, votre parcours (au passé), votre vie aujourd'hui, vos projets (au futur), votre opinion sur la vie en France (avec arguments et connecteurs). Écrivez ensuite un email formel de candidature à un emploi ou à une formation.

## À retenir

- L'email formel suit une structure : objet, formule d'appel, introduction, développement, demande, salutation.
- On distingue les formules formelles (Je vous prie d'agréer…, Cordialement) et informelles (Salut, À bientôt).
- Pour parler de façon continue : introduction, développement organisé, conclusion.
- Le DELF, le TCF et le TEF certifient le niveau ; on progresse en écoutant, lisant, parlant et suivant des cours.

## Exercices

### Exercice 1 — Écrivez un email formel

Écrivez un email à une école de langues pour demander les horaires et le prix des cours du soir de niveau B1.

```solution-text
Objet : Demande d'informations sur les cours du soir de niveau B1

Madame, Monsieur,

Je vous écris pour avoir des informations sur vos cours de français du soir de niveau B1. Pourriez-vous
m'indiquer les jours et les horaires des cours, leur prix et la date de début de la prochaine session ?
Je travaille la journée, je suis donc disponible uniquement après 19 heures.

Dans l'attente de votre réponse, je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées.

Daniel Souza
```

### Exercice 2 — Corrigé indicatif du mini-projet

Vérifiez votre présentation personnelle avec cette liste.

```solution-text
Une présentation réussie contient : une introduction (nom, origine, âge, métier) ; le parcours raconté au
passé avec le passé composé pour les événements et l'imparfait pour les descriptions et habitudes ; la vie
actuelle au présent (logement, travail, journée) ; les projets au futur proche et au futur simple
(j'aimerais, je vais, je passerai) ; une opinion argumentée avec au moins trois connecteurs (parce que,
mais, de plus, donc) ; une conclusion. L'email de candidature respecte la structure formelle (objet,
formule d'appel, présentation, motivation, disponibilité, salutation).
```

Bravo : vous avez acquis les bases pour vivre, travailler et vous exprimer en français au quotidien. Continuez à pratiquer !
"""

QUIZ_M1 = [
    ("single", "Que dit-on en entrant dans une boulangerie le matin ?", None,
     ["Salut", "Bonjour", "Bonsoir", "Au revoir"], [1],
     "En France, on dit toujours bonjour en entrant dans un magasin."),
    ("single", "Avec qui utilise-t-on « vous » ?", None,
     ["Un enfant", "Un ami", "Une personne inconnue ou un client", "Son frère"], [2],
     "« Vous » est la forme polie ; on l'utilise aussi au pluriel."),
    ("single", "Comment dire son âge ?", None,
     ["Je suis 32 ans.", "J'ai 32 ans.", "Je fais 32 ans.", "Je 32 ans."], [1],
     "En français, on utilise le verbe avoir pour l'âge : j'ai 32 ans."),
    ("single", "Quel est le féminin de « brésilien » ?", None,
     ["brésiliene", "brésilienne", "brésilien", "brésilia"], [1],
     "Les adjectifs en -ien doublent le n au féminin : brésilienne."),
    ("single", "Complétez : « Nous ___ à Lyon. »", None,
     ["est", "sommes", "êtes", "suis"], [1],
     "Le verbe être se conjugue « nous sommes » avec nous."),
    ("single", "Mettez à la négation : « J'ai une voiture. »", None,
     ["Je n'ai pas une voiture.", "Je n'ai pas de voiture.", "Je ne pas ai voiture.", "Je ai pas voiture."], [1],
     "Après la négation, « un, une, des » deviennent « de »."),
    ("single", "Comment écrit-on 80 en lettres ?", None,
     ["huitante", "quatre-vingts", "octante", "soixante-vingt"], [1],
     "En France, 80 se dit « quatre-vingts » (quatre fois vingt)."),
    ("single", "Complétez : « C'est ___ amie Sofia. »", None,
     ["ma", "mon", "mes", "me"], [1],
     "On utilise « mon » devant un mot féminin qui commence par une voyelle."),
    ("multiple", "Quelles sont des formules de politesse ?", None,
     ["S'il vous plaît", "Merci", "Excusez-moi", "Tais-toi"], [0, 1, 2],
     "« De rien » et « Je vous en prie » répondent à un remerciement."),
    ("true_false", "Les noms des nationalités s'écrivent avec une minuscule quand ce sont des adjectifs : « il est français ».", None,
     ["Vrai", "Faux"], [0],
     "Vrai : mais les habitants prennent une majuscule (« un Français »)."),
]

QUIZ_M2 = [
    ("single", "Conjuguez « parler » avec nous :", None,
     ["nous parle", "nous parlons", "nous parlez", "nous parlent"], [1],
     "Les verbes en -er prennent la terminaison -ons avec nous."),
    ("single", "Comment dit-on 8 h 30 ?", None,
     ["huit heures et quart", "huit heures et demie", "huit heures moins le quart", "neuf heures"], [1],
     "« Et demie » signifie trente minutes après l'heure."),
    ("single", "Conjuguez « se lever » avec je :", None,
     ["je lève", "je me lève", "je se lève", "me je lève"], [1],
     "Les verbes pronominaux ont un pronom : je me lève, tu te lèves."),
    ("single", "Quelle est la formule la plus polie pour demander au magasin ?", None,
     ["Donne-moi", "Je veux", "Je voudrais", "Il faut"], [2],
     "« Je voudrais » est la formule polie de demande."),
    ("single", "Complétez : « Je bois ___ eau. »", None,
     ["du", "de l'", "le", "un"], [1],
     "Partitif devant une voyelle : de l'eau."),
    ("single", "Complétez : « Un kilo ___ tomates. »", None,
     ["des", "de", "les", "du"], [1],
     "Après une quantité, on utilise « de » : un kilo de tomates."),
    ("single", "Complétez : « Ma famille habite ___ Brésil. »", None,
     ["en", "au", "à", "aux"], [1],
     "On utilise « au » devant un pays masculin : au Brésil."),
    ("single", "Conjuguez « aller » avec ils :", None,
     ["ils allent", "ils vont", "ils vas", "ils allons"], [1],
     "Le verbe aller est irrégulier : ils vont."),
    ("multiple", "Quelles phrases indiquent le chemin ?", None,
     ["Allez tout droit.", "Tournez à gauche.", "C'est en face de la banque.", "J'ai faim."], [0, 1, 2],
     "L'impératif et les prépositions de lieu servent à indiquer le chemin."),
    ("true_false", "Au restaurant en France, la carafe d'eau du robinet est gratuite.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : on peut la demander gratuitement, et le service est compris dans les prix."),
]

QUIZ_M3 = [
    ("single", "Comment forme-t-on le passé composé ?", None,
     ["avoir ou être + infinitif", "avoir ou être au présent + participe passé", "aller + infinitif", "infinitif + -ai"], [1],
     "Le passé composé exprime une action terminée dans le passé."),
    ("single", "Quel est le participe passé de « prendre » ?", None,
     ["prendu", "pris", "prené", "prenait"], [1],
     "Prendre est irrégulier : j'ai pris."),
    ("single", "Complétez : « Elle ___ allée au marché. »", None,
     ["a", "est", "ai", "sont"], [1],
     "Aller se conjugue avec être au passé composé."),
    ("single", "Pourquoi écrit-on « elle est allée » avec -e ?", None,
     ["C'est une erreur", "Avec être, le participe passé s'accorde avec le sujet", "Par habitude", "Parce que c'est au futur"], [1],
     "Avec avoir, le participe ne s'accorde pas avec le sujet."),
    ("single", "Négation au passé composé : « J'ai mangé. »", None,
     ["Je n'ai pas mangé.", "Je ne mangé pas.", "Je ai pas mangé ne.", "Je n'ai mangé pas."], [0],
     "Ne … pas se place autour de l'auxiliaire."),
    ("single", "Comment forme-t-on le futur proche ?", None,
     ["être + infinitif", "aller au présent + infinitif", "avoir + participe", "infinitif + -ons"], [1],
     "Par exemple : je vais travailler demain."),
    ("single", "Futur simple de « être » avec nous :", None,
     ["nous êtrerons", "nous serons", "nous sommes", "nous étions"], [1],
     "Être est irrégulier au futur : je serai, nous serons."),
    ("single", "Que signifie « charges comprises » dans une annonce ?", None,
     ["Le loyer est gratuit", "Les charges sont incluses dans le prix", "Il n'y a pas de charges", "Il faut payer deux loyers"], [1],
     "Le prix indiqué inclut alors les charges (eau, entretien…)."),
    ("multiple", "Quels documents peut-on demander pour un dossier de location ?", None,
     ["Une pièce d'identité", "Des bulletins de salaire", "Un contrat de travail", "Un dossier médical"], [0, 1, 2],
     "La loi interdit de demander certains documents, comme un dossier médical."),
    ("true_false", "L'état des lieux se fait à l'entrée et à la sortie du logement.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : il est important pour récupérer le dépôt de garantie."),
]

QUIZ_M4 = [
    ("single", "Complétez : « J'ai mal ___ ventre. »", None,
     ["à la", "au", "aux", "à le"], [1],
     "À + le devient « au » : j'ai mal au ventre."),
    ("single", "Quel numéro appeler pour une urgence médicale ?", None,
     ["17", "15", "18", "36"], [1],
     "Le 15 est le SAMU ; le 112 est le numéro d'urgence européen."),
    ("single", "Qu'est-ce qu'une ordonnance ?", None,
     ["Une facture", "Le document du médecin pour obtenir des médicaments", "Un contrat de travail", "Un ticket de métro"], [1],
     "On la présente à la pharmacie."),
    ("single", "À quoi sert la carte Vitale ?", None,
     ["À prendre le métro", "Au remboursement des soins par l'Assurance maladie", "À payer ses courses", "À voter"], [1],
     "Une mutuelle rembourse en complément une partie des frais."),
    ("single", "Votre chef parle trop vite. Que dites-vous ?", None,
     ["Rien", "Vous pouvez parler plus lentement, s'il vous plaît ?", "Tais-toi", "Je pars"], [1],
     "Il est normal de demander de répéter ou de ralentir."),
    ("single", "Pourquoi reformuler une consigne importante ?", None,
     ["Pour perdre du temps", "Pour vérifier qu'on a bien compris", "Pour corriger le chef", "Par obligation légale"], [1],
     "Par exemple : « Si j'ai bien compris, je dois… »"),
    ("single", "Comment s'écrit la date du 12 août 1993 en France ?", None,
     ["08/12/1993", "12/08/1993", "1993/12/08", "12-1993-08"], [1],
     "En France, on écrit la date dans l'ordre jour / mois / année."),
    ("single", "Qu'est-ce qu'un justificatif de domicile ?", None,
     ["Une carte d'identité", "Un document qui prouve votre adresse", "Un billet de train", "Un diplôme"], [1],
     "Par exemple une facture d'électricité ou une quittance de loyer."),
    ("multiple", "Que repère-t-on sur une facture ?", None,
     ["Le montant à payer", "La date limite de paiement", "Le mode de paiement", "La couleur préférée du client"], [0, 1, 2],
     "La période concernée figure aussi sur la facture."),
    ("true_false", "Pour comprendre un document, il faut absolument comprendre tous les mots.", None,
     ["Vrai", "Faux"], [1],
     "Faux : on peut comprendre le message grâce aux mots connus, aux chiffres et au contexte."),
]

QUIZ_M5 = [
    ("single", "Quelle expression sert à donner son opinion ?", None,
     ["À mon avis", "Au revoir", "S'il vous plaît", "Bon appétit"], [0],
     "On peut aussi dire : je pense que, je trouve que, selon moi."),
    ("single", "Quel connecteur exprime la cause ?", None,
     ["donc", "parce que", "mais", "enfin"], [1],
     "« Donc » exprime la conséquence, « mais » l'opposition."),
    ("single", "Complétez : « Le tram est ___ rapide ___ le bus. »", None,
     ["plus … que", "plus … de", "plus … comme", "le plus … que"], [0],
     "On compare avec plus, moins ou aussi … que."),
    ("single", "Quel est le comparatif de « bon » ?", None,
     ["plus bon", "meilleur", "mieux", "bonner"], [1],
     "Bon devient meilleur ; bien devient mieux."),
    ("single", "Quelle phrase fait une suggestion polie ?", None,
     ["Tu dois venir !", "On pourrait proposer une portion plus petite.", "Viens !", "C'est obligatoire."], [1],
     "Le conditionnel (on pourrait, tu devrais) adoucit la suggestion."),
    ("single", "Imparfait de « être » avec je :", None,
     ["je serai", "j'étais", "je suis", "j'ai été"], [1],
     "Être a un radical irrégulier à l'imparfait : ét-."),
    ("single", "On utilise l'imparfait pour :", None,
     ["Une action précise et terminée", "La description, les sentiments et les habitudes passées", "Le futur", "Les ordres"], [1],
     "Le passé composé raconte les actions et les événements terminés."),
    ("single", "Complétez : « Je ___ le dîner quand le téléphone ___. »", None,
     ["préparais / a sonné", "ai préparé / sonnait", "prépare / sonne", "préparerai / sonnera"], [0],
     "L'imparfait décrit l'action en cours, le passé composé l'action qui interrompt."),
    ("multiple", "Quels diplômes ou tests certifient le niveau de français ?", None,
     ["Le DELF", "Le TCF", "Le TEF", "Le permis de conduire"], [0, 1, 2],
     "Certaines démarches exigent un niveau minimum à vérifier sur les sites officiels."),
    ("true_false", "« Cordialement » est une formule de fin d'email courante dans un contexte professionnel.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : la formule « Je vous prie d'agréer… » est plus formelle encore."),
]

MODULES = [
    {"position": 1, "title": "Premiers pas (A1)", "status": "published",
     "description": "Saluer, se présenter, être et avoir, la famille et les nombres.",
     "lessons": [
         ("se-presenter", "Saluer et se présenter", "Salutations, tu ou vous, nationalités.", M1_L1, 60),
         ("etre-avoir", "Les verbes être et avoir", "Conjugaison, négation, question.", M1_L2, 60),
         ("famille-nombres", "La famille, les nombres et la description", "Possessifs, nombres, adjectifs.", M1_L3, 60),
     ], "quiz": ("Quiz — Premiers pas", QUIZ_M1)},
    {"position": 2, "title": "La vie quotidienne (A1)", "status": "published",
     "description": "La journée, les courses et les déplacements.",
     "lessons": [
         ("journee", "La journée et les verbes en -er", "Présent, heure, jours, goûts.", M2_L1, 60),
         ("courses", "Faire les courses", "Articles, quantités, commerces, restaurant.", M2_L2, 60),
         ("deplacements", "Se déplacer en ville", "Chemin, prépositions, transports, aller.", M2_L3, 60),
     ], "quiz": ("Quiz — La vie quotidienne", QUIZ_M2)},
    {"position": 3, "title": "Passé, futur et logement (A2)", "status": "published",
     "description": "Raconter au passé, parler du futur et se loger.",
     "lessons": [
         ("passe-compose", "Raconter au passé", "Le passé composé avec avoir et être.", M3_L1, 60),
         ("futur", "Parler du futur et de ses projets", "Futur proche, futur simple, souhaits.", M3_L2, 60),
         ("logement", "Se loger", "Annonces, dossier, état des lieux, problèmes.", M3_L3, 60),
     ], "quiz": ("Quiz — Passé, futur et logement", QUIZ_M3)},
    {"position": 4, "title": "Santé, travail et documents (A2)", "status": "published",
     "description": "Se soigner, communiquer au travail, comprendre des documents.",
     "lessons": [
         ("sante", "La santé et les démarches", "Corps, médecin, urgences, administration.", M4_L1, 60),
         ("travail", "Le français au travail", "Consignes, faire répéter, relations.", M4_L2, 60),
         ("documents", "Comprendre des documents simples", "Affiches, courriers, formulaires.", M4_L3, 60),
     ], "quiz": ("Quiz — Santé, travail et documents", QUIZ_M4)},
    {"position": 5, "title": "S'exprimer (B1)", "status": "published",
     "description": "Donner son opinion, raconter avec l'imparfait, écrire et mini-projet.",
     "lessons": [
         ("opinion", "Donner son opinion", "Accord, connecteurs, comparaisons, conditionnel.", M5_L1, 60),
         ("imparfait", "Raconter et décrire au passé", "Imparfait et passé composé.", M5_L2, 60),
         ("ecrire-b1", "Écrire et s'exprimer au niveau B1", "Emails, exposé, certifications, mini-projet.", M5_L3, 60),
     ], "quiz": ("Quiz — S'exprimer", QUIZ_M5)},
]
