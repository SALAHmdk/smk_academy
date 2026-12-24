"""Contenu de la formation « Grands modèles de langage (LLM) » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content llm`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (Python 3.13,
NumPy 2.x, PyTorch 2.x sur CPU), ```solution-python pour les corrections (affichées repliées).
Chaque bloc est autonome, fixe ses graines et n'effectue aucun accès réseau ni téléchargement.
Les appels d'API sont simulés par une fonction locale (« modèle factice »), signalée comme telle.
Aucun prix, nom de modèle ou taille de fenêtre de contexte n'est présenté comme un fait actuel.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("llm_m3_m5", _Path(__file__).with_name("llm_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "llm",
    "title": "Grands modèles de langage (LLM)",
    "subtitle": "Comprendre et utiliser les LLM.",
    "description": (
        "Cette formation explique ce qui se passe réellement dans un grand modèle de langage : prédiction du "
        "jeton suivant, tokenisation BPE, plongements, attention, pré-entraînement, ajustement par instructions "
        "et échantillonnage, avec de petits programmes Python que vous exécutez vous-même. Vous apprendrez ensuite "
        "à rédiger des prompts efficaces, à obtenir des sorties JSON validées et à appeler un modèle par API en "
        "gérant clés, erreurs, limites de débit et coûts. Les deux derniers modules traitent de l'utilisation "
        "d'outils, de l'évaluation, de la sécurité et de l'usage responsable, puis d'un mini-projet : un assistant "
        "qui résume et classe des messages."
    ),
    "category": "Intelligence artificielle",
    "category_slug": "intelligence-artificielle",
    "topic": "LLM",
    "cover_label": "LLM",
    "level": "intermediaire",
    "duration_minutes": 480,
    "objectives": [
        "Comprendre le fonctionnement des LLM : jetons, attention, entraînement et échantillonnage",
        "Rédiger des prompts efficaces et obtenir des sorties structurées validées",
        "Appeler un modèle par API de façon sûre et maîtrisée (clés, erreurs, débit, coûts, outils)",
    ],
    "prerequisites": [
        "Python pour débutants (fonctions, listes, dictionnaires, boucles)",
        "La formation « Traitement du langage (NLP) » est utile mais pas indispensable",
    ],
    "status": "published",
    "is_premium": False,
    "position": 36,
}

# ---------------------------------------------------------------------------
# Module 1 — Comment fonctionne un modèle de langage
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Une seule question : quel est le jeton suivant ?

Un **modèle de langage** est un programme qui, à partir d'un début de texte, attribue une **probabilité** à chaque suite possible. Toute sa mécanique répond à une seule question : « étant donné ce qui précède, quel est le prochain **jeton** ? » Un jeton (en anglais *token*) est un morceau de texte : un mot, un bout de mot, un signe de ponctuation. La leçon suivante explique comment le texte est découpé ; pour l'instant, imaginez qu'un jeton est un mot.

Face au début « Le chat dort sur le… », un modèle de langage ne « sait » pas où dort le chat : il calcule une distribution de probabilités, par exemple 40 % pour « canapé », 25 % pour « lit », 10 % pour « tapis », et une petite probabilité pour des milliers d'autres jetons.

Les **grands modèles de langage** (*Large Language Models*, **LLM**) qui animent les assistants conversationnels fonctionnent exactement sur ce principe. Ce qui les rend impressionnants, c'est l'échelle : ils ont été entraînés sur d'énormes quantités de texte et comptent un très grand nombre de paramètres. Pour bien comprendre le principe, commençons par le plus petit modèle de langage possible.

## Un modèle minuscule : compter les successions

Le modèle le plus simple est le **modèle bigramme** : il estime la probabilité d'un mot à partir du seul mot précédent, en comptant dans un corpus combien de fois chaque mot en suit un autre.

```python
from collections import Counter, defaultdict

corpus = (
    "le chat dort sur le canapé . le chien dort sur le tapis . "
    "le chat mange sa pâtée . le chien mange sa pâtée . le chat dort sur le lit ."
)
mots = corpus.split()
suivants = defaultdict(Counter)
for a, b in zip(mots, mots[1:]):
    suivants[a][b] += 1

def probas(mot):
    total = sum(suivants[mot].values())
    return {m: round(n / total, 2) for m, n in suivants[mot].most_common()}

for mot in ["le", "dort", "chat"]:
    print(mot, "->", probas(mot))
```

```text
le -> {'chat': 0.38, 'chien': 0.25, 'canapé': 0.12, 'tapis': 0.12, 'lit': 0.12}
dort -> {'sur': 1.0}
chat -> {'dort': 0.67, 'mange': 0.33}
```

Après « le », le modèle a vu « chat » trois fois, « chien » deux fois, et une fois chacun « canapé », « tapis » et « lit » : il en déduit une distribution de probabilités. Après « dort », il n'a jamais vu que « sur » : la probabilité vaut 1.

## Générer du texte : la boucle autorégressive

Pour **générer** un texte, on répète trois étapes : calculer la distribution du jeton suivant, en **choisir** un, l'ajouter au texte. Le jeton choisi devient une partie de l'entrée de l'étape suivante : on dit que la génération est **autorégressive**.

```python
import random
from collections import Counter, defaultdict

corpus = (
    "le chat dort sur le canapé . le chien dort sur le tapis . "
    "le chat mange sa pâtée . le chien mange sa pâtée . le chat dort sur le lit ."
)
mots = corpus.split()
suivants = defaultdict(Counter)
for a, b in zip(mots, mots[1:]):
    suivants[a][b] += 1

def generer(debut, n, rng=None):
    texte = debut.split()
    for _ in range(n):
        candidats = suivants[texte[-1]]
        if rng is None:                      # choix « glouton » : le plus probable
            mot = candidats.most_common(1)[0][0]
        else:                                # tirage selon les probabilités
            mot = rng.choices(list(candidats), weights=list(candidats.values()))[0]
        texte.append(mot)
    return " ".join(texte)

print("glouton  :", generer("le", 8))
for graine in [1, 2, 3]:
    print(f"graine {graine} :", generer("le", 8, random.Random(graine)))
```

```text
glouton  : le chat dort sur le chat dort sur le
graine 1 : le chat mange sa pâtée . le chien mange
graine 2 : le lit . le chat mange sa pâtée .
graine 3 : le chat dort sur le chien dort sur le
```

Deux enseignements, valables aussi pour les LLM :

- le choix **glouton** (toujours le jeton le plus probable) est déterministe mais tourne vite en boucle ;
- le **tirage aléatoire** donne des textes variés, différents d'une graine à l'autre. Le texte produit est plausible localement, sans aucune garantie de sens ni de vérité.

Le module 2 détaille ces stratégies de choix (température, top-p).

## Mesurer la qualité : perte et perplexité

Comment savoir si un modèle de langage est bon ? On lui présente un texte qu'il n'a pas vu et l'on regarde quelle probabilité il attribuait à chaque jeton **réellement** présent. La **perte d'entropie croisée** (*cross-entropy loss*) est la moyenne de `-log(p)` sur tous les jetons : elle vaut 0 si le modèle était certain de chaque bonne réponse, et augmente quand il est surpris. La **perplexité**, `exp(perte)`, s'interprète comme le nombre de choix entre lesquels le modèle hésite en moyenne.

Un mot jamais vu après un autre aurait une probabilité nulle (et une perte infinie). On ajoute donc 1 à tous les comptes : c'est le **lissage de Laplace**.

```python
import math
from collections import Counter, defaultdict

corpus = (
    "le chat dort sur le canapé . le chien dort sur le tapis . "
    "le chat mange sa pâtée . le chien mange sa pâtée . le chat dort sur le lit ."
)
mots = corpus.split()
vocab = sorted(set(mots))
suivants = defaultdict(Counter)
for a, b in zip(mots, mots[1:]):
    suivants[a][b] += 1

def p(b, a):  # probabilité lissée de b après a
    return (suivants[a][b] + 1) / (sum(suivants[a].values()) + len(vocab))

def perte(phrase):
    m = phrase.split()
    return sum(-math.log(p(b, a)) for a, b in zip(m, m[1:])) / (len(m) - 1)

print("taille du vocabulaire :", len(vocab))
for phrase in ["le chien dort sur le lit .", "le lit mange sa chien ."]:
    l = perte(phrase)
    print(f"{phrase:28} perte {l:.2f}  perplexité {math.exp(l):.1f}")
```

```text
taille du vocabulaire : 12
le chien dort sur le lit .   perte 1.78  perplexité 5.9
le lit mange sa chien .      perte 2.34  perplexité 10.4
```

La phrase plausible obtient une perplexité bien plus faible que la phrase absurde. L'**entraînement** d'un LLM consiste précisément à ajuster ses paramètres pour faire baisser cette perte sur d'immenses quantités de texte.

## Du bigramme au grand modèle de langage

| | Modèle bigramme | Grand modèle de langage |
|---|---|---|
| Contexte pris en compte | le mot précédent | des milliers de jetons précédents (la **fenêtre de contexte**) |
| Mécanisme | une table de comptes | un réseau de neurones (transformer) |
| Paramètres | un compte par paire de mots | un très grand nombre de poids appris |
| Suite jamais vue | probabilité nulle ou lissée | généralisation à partir de régularités apprises |
| Tâche d'entraînement | compter | prédire le jeton suivant |

La tâche est la même ; seuls changent la quantité de contexte et la capacité du modèle. C'est en apprenant à bien prédire le jeton suivant sur des textes très variés que le modèle acquiert, comme effet secondaire, des connaissances sur la grammaire, les faits du monde ou la structure d'un raisonnement.

> Retenez dès maintenant la conséquence principale : un LLM produit le texte **le plus plausible**, pas le texte **le plus vrai**. Quand la bonne réponse est rare ou absente de ses données, il peut produire avec assurance une réponse fausse mais vraisemblable : c'est l'**hallucination** (module 3).

## À retenir

- Un modèle de langage attribue une probabilité à chaque **jeton suivant** possible.
- La génération est **autorégressive** : choisir un jeton, l'ajouter, recommencer.
- Choix glouton = déterministe et répétitif ; tirage aléatoire = varié, dépendant de la graine.
- La **perte d'entropie croisée** (et la perplexité) mesure la surprise du modèle face à un vrai texte ; l'entraînement la fait baisser.
- Un LLM est un modèle de langage géant : même tâche, beaucoup plus de contexte et de paramètres.

## Exercices

### Exercice 1 — Une distribution à la main

Dans le corpus de la leçon, quelle est la probabilité (sans lissage) que « sa » suive « mange », et que « chien » suive « le » ? Vérifiez avec Python.

```solution-python
from collections import Counter, defaultdict

corpus = (
    "le chat dort sur le canapé . le chien dort sur le tapis . "
    "le chat mange sa pâtée . le chien mange sa pâtée . le chat dort sur le lit ."
)
mots = corpus.split()
suivants = defaultdict(Counter)
for a, b in zip(mots, mots[1:]):
    suivants[a][b] += 1

for a, b in [("mange", "sa"), ("le", "chien")]:
    print(f"P({b} | {a}) = {suivants[a][b]} / {sum(suivants[a].values())}")
```

```text
P(sa | mange) = 2 / 2
P(chien | le) = 2 / 8
```

### Exercice 2 — Les limites du bigramme

Pourquoi un modèle bigramme, même entraîné sur toute une encyclopédie, ne peut-il pas compléter correctement « La capitale de l'Italie est » ?

```solution-text
Il ne regarde que le dernier mot : « est ». La distribution des mots qui suivent « est »
mélange toutes les phrases du corpus (« est grand », « est né », « est Paris »…) et ignore
complètement « capitale » et « Italie ». Pour répondre, il faut tenir compte d'un contexte
long : c'est ce que permettent les transformers et leur fenêtre de contexte.
```

### Exercice 3 — Un trigramme

Adaptez le modèle pour prédire un mot à partir des **deux** mots précédents. Quelle est la distribution après « dort sur » ? après « sur le » ?

```solution-python
from collections import Counter, defaultdict

corpus = (
    "le chat dort sur le canapé . le chien dort sur le tapis . "
    "le chat mange sa pâtée . le chien mange sa pâtée . le chat dort sur le lit ."
)
mots = corpus.split()
suivants = defaultdict(Counter)
for a, b, c in zip(mots, mots[1:], mots[2:]):
    suivants[(a, b)][c] += 1

for contexte in [("dort", "sur"), ("sur", "le")]:
    print(contexte, dict(suivants[contexte]))
```

```text
('dort', 'sur') {'le': 3}
('sur', 'le') {'canapé': 1, 'tapis': 1, 'lit': 1}
```

Avec deux mots de contexte, « sur le » n'est plus suivi que de lieux : le modèle devient plus précis, mais chaque contexte est vu moins souvent. Allonger le contexte d'un modèle à comptes fait exploser le nombre de cas jamais vus ; les réseaux de neurones contournent ce problème en généralisant.
"""

M1_L2 = r"""
## Pourquoi découper le texte en jetons ?

Un réseau de neurones ne manipule que des nombres. Avant tout calcul, le texte est donc découpé en **jetons**, et chaque jeton reçoit un **identifiant** entier pris dans un **vocabulaire** fixe. Trois découpages sont envisageables :

| Découpage | Avantage | Inconvénient |
|---|---|---|
| Mots entiers | séquences courtes | vocabulaire énorme, mots inconnus (fautes, noms propres, néologismes) |
| Caractères | vocabulaire minuscule, aucun mot inconnu | séquences très longues, chaque caractère porte peu de sens |
| **Sous-mots** | compromis : mots fréquents entiers, mots rares découpés | le découpage n'est pas toujours intuitif |

Les LLM utilisent des sous-mots, le plus souvent appris avec l'algorithme **BPE** (*Byte Pair Encoding*) ou l'une de ses variantes. La formation NLP en montre les premières fusions ; nous construisons ici un tokeniseur complet : entraînement, encodage et décodage.

## Entraîner un tokeniseur BPE

Le principe : on part des caractères, puis on fusionne pas à pas la **paire de symboles voisins la plus fréquente** du corpus. Chaque fusion crée un nouveau symbole et est mémorisée dans l'ordre. On marque la fin de chaque mot par `_` pour que le tokeniseur sache où les mots se terminent.

```python
from collections import Counter

def entrainer_bpe(textes, n_fusions):
    mots = Counter(m for t in textes for m in t.lower().split())
    decoupage = {m: list(m) + ["_"] for m in mots}
    fusions = []
    for _ in range(n_fusions):
        paires = Counter()
        for m, freq in mots.items():
            s = decoupage[m]
            for a, b in zip(s, s[1:]):
                paires[a, b] += freq
        if not paires:
            break
        (a, b), _ = paires.most_common(1)[0]
        fusions.append((a, b))
        for m in mots:
            s, i = decoupage[m], 0
            while i < len(s) - 1:
                if (s[i], s[i + 1]) == (a, b):
                    s[i:i + 2] = [a + b]
                else:
                    i += 1
    return fusions

corpus = [
    "le modèle prédit le jeton suivant",
    "les modèles de langage prédisent les jetons suivants",
    "un jeton est un morceau de texte",
    "le texte est découpé en jetons",
]
fusions = entrainer_bpe(corpus, 15)
for i, (a, b) in enumerate(fusions, 1):
    print(f"{i:2d}. {a} + {b} -> {a + b}")
```

```text
 1. e + _ -> e_
 2. s + _ -> s_
 3. t + _ -> t_
 4. n + _ -> n_
 5. l + e_ -> le_
 6. j + e -> je
 7. je + t -> jet
 8. jet + o -> jeto
 9. m + o -> mo
10. a + n -> an
11. l + e -> le
12. le + s_ -> les_
13. mo + d -> mod
14. mod + è -> modè
15. p + r -> pr
```

Les premières fusions forment les fins de mots fréquentes ; viennent ensuite des morceaux qui reviennent souvent, comme `le_`, `les_` ou `jeto` (le début commun de « jeton » et « jetons »). Un vrai tokeniseur apprend ainsi des dizaines de milliers de fusions sur un corpus gigantesque et multilingue.

## Encoder un texte nouveau

Pour **encoder** un mot, on le découpe en caractères puis on rejoue les fusions **dans l'ordre où elles ont été apprises**. Le vocabulaire contient les caractères de base et tous les symboles créés ; chaque symbole reçoit un identifiant.

```python
from collections import Counter

def entrainer_bpe(textes, n_fusions):
    mots = Counter(m for t in textes for m in t.lower().split())
    decoupage = {m: list(m) + ["_"] for m in mots}
    fusions = []
    for _ in range(n_fusions):
        paires = Counter()
        for m, freq in mots.items():
            s = decoupage[m]
            for a, b in zip(s, s[1:]):
                paires[a, b] += freq
        if not paires:
            break
        (a, b), _ = paires.most_common(1)[0]
        fusions.append((a, b))
        for m in mots:
            s, i = decoupage[m], 0
            while i < len(s) - 1:
                if (s[i], s[i + 1]) == (a, b):
                    s[i:i + 2] = [a + b]
                else:
                    i += 1
    return fusions

def encoder_mot(mot, fusions):
    s = list(mot) + ["_"]
    for a, b in fusions:
        i = 0
        while i < len(s) - 1:
            if (s[i], s[i + 1]) == (a, b):
                s[i:i + 2] = [a + b]
            else:
                i += 1
    return s

corpus = [
    "le modèle prédit le jeton suivant",
    "les modèles de langage prédisent les jetons suivants",
    "un jeton est un morceau de texte",
    "le texte est découpé en jetons",
]
fusions = entrainer_bpe(corpus, 15)
alphabet = sorted({c for t in corpus for c in t.replace(" ", "")} | {"_"})
vocab = alphabet + [a + b for a, b in fusions]
ids = {s: i for i, s in enumerate(vocab)}
print("taille du vocabulaire :", len(vocab))

for phrase in ["les jetons du texte", "le jetonnage"]:
    jetons = [j for m in phrase.split() for j in encoder_mot(m, fusions)]
    print(phrase, "->", jetons)
    print("   identifiants :", [ids[j] for j in jetons])

decode = "".join(vocab[i] for i in [ids["les_"], ids["jeto"], ids["n"], ids["s_"]]).replace("_", " ").strip()
print("décodage :", decode)
```

```text
taille du vocabulaire : 36
les jetons du texte -> ['les_', 'jeto', 'n', 's_', 'd', 'u', '_', 't', 'e', 'x', 't', 'e_']
   identifiants : [32, 28, 10, 22, 3, 16, 0, 15, 4, 18, 15, 21]
le jetonnage -> ['le_', 'jeto', 'n', 'n', 'a', 'g', 'e_']
   identifiants : [25, 28, 10, 10, 1, 5, 21]
décodage : les jetons
```

« jetonnage » n'a jamais été vu, mais il est découpé en morceaux connus (`jeto`, puis des caractères isolés) : il n'y a **pas de mot inconnu**. Le **décodage** est simple : on recolle les symboles et on remplace les marqueurs de fin de mot par des espaces.

## Les octets plutôt que les caractères

Notre tokeniseur échouerait sur un caractère absent de son alphabet (un emoji, une lettre d'une autre écriture). Beaucoup de tokeniseurs de LLM appliquent donc BPE non pas aux caractères mais aux **octets** du texte encodé en UTF-8 : il n'existe que 256 octets possibles, si bien que **tout texte** est encodable.

```python
for texte in ["e", "é", "€", "jeton"]:
    octets = texte.encode("utf-8")
    print(f"{texte!r:8} {len(texte)} caractère(s) -> {len(octets)} octet(s) : {list(octets)}")
```

```text
'e'      1 caractère(s) -> 1 octet(s) : [101]
'é'      1 caractère(s) -> 2 octet(s) : [195, 169]
'€'      1 caractère(s) -> 3 octet(s) : [226, 130, 172]
'jeton'  5 caractère(s) -> 5 octet(s) : [106, 101, 116, 111, 110]
```

Une lettre accentuée occupe deux octets, le symbole euro trois. Les fusions apprises regroupent ensuite ces octets en symboles plus longs.

## Pourquoi les jetons vous concernent

Le découpage en jetons a des conséquences pratiques directes :

- **le coût et les limites se comptent en jetons**, pas en mots ni en caractères : la longueur maximale d'un échange et la facturation des API en dépendent ;
- **le nombre de jetons varie selon la langue** : un tokeniseur entraîné surtout sur de l'anglais découpe souvent le français, et plus encore des langues peu représentées, en davantage de jetons pour le même contenu ;
- **les nombres et le code** sont découpés de façon parfois surprenante, ce qui explique certaines erreurs de calcul ou de comptage de lettres ;
- **chaque modèle a son propre tokeniseur** : le même texte ne donne pas le même nombre de jetons d'un modèle à l'autre.

> Ne vous fiez pas à une règle de conversion « mots → jetons » trouvée sur Internet : elle dépend du tokeniseur et de la langue. Les fournisseurs proposent en général un outil ou une fonction pour compter les jetons ; c'est la seule mesure fiable.

Enfin, le vocabulaire contient des **jetons spéciaux** qui ne correspondent à aucun texte : début et fin de séquence, séparation des messages d'une conversation, etc. Ils structurent les échanges (module 2).

## À retenir

- Le texte est découpé en **jetons**, chacun associé à un identifiant entier d'un vocabulaire fixe.
- **BPE** fusionne itérativement la paire de symboles voisins la plus fréquente ; l'encodage rejoue les fusions dans l'ordre.
- Grâce aux sous-mots (et aux octets), **aucun texte n'est inconnu**.
- Coûts et limites se comptent **en jetons** ; le compte dépend du tokeniseur et de la langue.
- Des **jetons spéciaux** marquent le début, la fin et la structure des conversations.

## Exercices

### Exercice 1 — Compter des jetons

Avec le tokeniseur de la leçon (15 fusions), combien de jetons produisent « le modèle » et « le paramétrage » ? Expliquez la différence.

```solution-python
from collections import Counter

def entrainer_bpe(textes, n_fusions):
    mots = Counter(m for t in textes for m in t.lower().split())
    decoupage = {m: list(m) + ["_"] for m in mots}
    fusions = []
    for _ in range(n_fusions):
        paires = Counter()
        for m, freq in mots.items():
            s = decoupage[m]
            for a, b in zip(s, s[1:]):
                paires[a, b] += freq
        if not paires:
            break
        (a, b), _ = paires.most_common(1)[0]
        fusions.append((a, b))
        for m in mots:
            s, i = decoupage[m], 0
            while i < len(s) - 1:
                if (s[i], s[i + 1]) == (a, b):
                    s[i:i + 2] = [a + b]
                else:
                    i += 1
    return fusions

def encoder_mot(mot, fusions):
    s = list(mot) + ["_"]
    for a, b in fusions:
        i = 0
        while i < len(s) - 1:
            if (s[i], s[i + 1]) == (a, b):
                s[i:i + 2] = [a + b]
            else:
                i += 1
    return s

corpus = [
    "le modèle prédit le jeton suivant",
    "les modèles de langage prédisent les jetons suivants",
    "un jeton est un morceau de texte",
    "le texte est découpé en jetons",
]
fusions = entrainer_bpe(corpus, 15)
for phrase in ["le modèle", "le paramétrage"]:
    jetons = [j for m in phrase.split() for j in encoder_mot(m, fusions)]
    print(len(jetons), jetons)
```

```text
3 ['le_', 'modè', 'le_']
12 ['le_', 'p', 'a', 'r', 'a', 'm', 'é', 't', 'r', 'a', 'g', 'e_']
```

« modèle » apparaît dans le corpus d'entraînement : ses morceaux ont été fusionnés. « paramétrage » n'y figure pas : il est découpé en nombreux petits morceaux. Un mot rare coûte donc plus de jetons qu'un mot fréquent.

### Exercice 2 — Octets et langues

Affichez le nombre de caractères et d'octets UTF-8 de « bonjour », « こんにちは » et « 👋 ». Pourquoi un tokeniseur à octets ne connaît-il jamais de caractère inconnu ?

```solution-python
for texte in ["bonjour", "こんにちは", "👋"]:
    print(texte, len(texte), len(texte.encode("utf-8")))
```

```text
bonjour 7 7
こんにちは 5 15
👋 1 4
```

Tout texte, quelle que soit son écriture, se décompose en octets, et il n'existe que 256 valeurs d'octet possibles, toutes présentes dans le vocabulaire de base. Au pire, un caractère rare est représenté par plusieurs jetons d'un octet.
"""

M1_L3 = r"""
## Des identifiants aux vecteurs : les plongements

Après la tokenisation, le texte est une liste d'identifiants, par exemple `[12, 5, 40]`. Ces nombres n'ont aucune signification en eux-mêmes : le jeton 40 n'est pas « plus grand » que le jeton 5. La première couche d'un LLM remplace donc chaque identifiant par un **plongement** (*embedding*) : un vecteur de nombres réels, lu dans une table apprise pendant l'entraînement. Des jetons utilisés dans des contextes semblables finissent par avoir des vecteurs proches (la formation NLP le montre avec word2vec).

Un transformer ajoute à ce vecteur une information de **position**, sans quoi « le chien mord le facteur » et « le facteur mord le chien » seraient indiscernables. Ici, nous utilisons une seconde table apprise, indexée par la position (il existe d'autres méthodes de codage de la position).

```python
import torch
import torch.nn as nn

torch.manual_seed(0)
V, D, T_MAX = 10, 4, 8            # taille du vocabulaire, dimension, longueur maximale
plongement_jeton = nn.Embedding(V, D)
plongement_position = nn.Embedding(T_MAX, D)

ids = torch.tensor([3, 7, 3])     # le jeton 3 apparaît deux fois
x = plongement_jeton(ids) + plongement_position(torch.arange(len(ids)))
print("forme :", tuple(x.shape))
print("jeton 3 seul        :", plongement_jeton(torch.tensor(3)).detach().round(decimals=2))
print("jeton 3, position 0 :", x[0].detach().round(decimals=2))
print("jeton 3, position 2 :", x[2].detach().round(decimals=2))
```

```text
forme : (3, 4)
jeton 3 seul        : tensor([ 0.1200,  1.2400,  1.1200, -0.2500])
jeton 3, position 0 : tensor([ 0.3300,  0.7900,  0.5400, -0.8000])
jeton 3, position 2 : tensor([-1.2100,  1.4300,  1.0500, -0.7400])
```

Le même jeton reçoit deux vecteurs différents selon sa position. Le résultat est une matrice de forme `(nombre de jetons, dimension)` : c'est l'entrée du transformer. Dans un vrai LLM, la dimension se compte en milliers.

## L'attention : laisser chaque jeton consulter les autres

Un plongement seul ne dit rien du contexte : « avocat » a le même vecteur dans « manger un avocat » et « consulter un avocat ». Le mécanisme d'**attention** corrige cela. Pour chaque jeton, trois projections apprises (des multiplications par des matrices `W_q`, `W_k`, `W_v`) produisent :

- une **requête** *Q* : « ce que je cherche » ;
- une **clé** *K* : « ce que je contiens » ;
- une **valeur** *V* : « ce que je transmets si l'on me choisit ».

Le score entre deux jetons est le produit scalaire de la requête de l'un et de la clé de l'autre, divisé par la racine de la dimension. Une **softmax** transforme les scores en poids positifs de somme 1, et la nouvelle représentation du jeton est la moyenne des valeurs pondérée par ces poids.

## Le masque causal

Un LLM est entraîné à prédire le jeton suivant. Pendant l'entraînement, il ne doit donc **jamais voir l'avenir** : le jeton en position 2 ne peut consulter que les positions 0, 1 et 2. On applique pour cela un **masque causal** : les scores vers les positions futures sont remplacés par moins l'infini, ce qui leur donne un poids nul après la softmax.

```python
import torch

torch.manual_seed(0)
jetons = ["Le", "chat", "dort", "."]
T, d = len(jetons), 8
x = torch.randn(T, d)                       # plongements + positions
W_q, W_k, W_v = (torch.randn(d, d) / d ** 0.5 for _ in range(3))
Q, K, V = x @ W_q, x @ W_k, x @ W_v

scores = Q @ K.T / d ** 0.5
masque = torch.triu(torch.ones(T, T, dtype=torch.bool), diagonal=1)
scores = scores.masked_fill(masque, float("-inf"))
poids = torch.softmax(scores, dim=-1)

print("masque (True = interdit) :")
print(masque)
print("poids d'attention :")
for jeton, ligne in zip(jetons, poids):
    print(f"{jeton:>5}", [round(v, 2) for v in ligne.tolist()])
sortie = poids @ V
print("forme de la sortie :", tuple(sortie.shape))
```

```text
masque (True = interdit) :
tensor([[False,  True,  True,  True],
        [False, False,  True,  True],
        [False, False, False,  True],
        [False, False, False, False]])
poids d'attention :
   Le [1.0, 0.0, 0.0, 0.0]
 chat [0.4, 0.6, 0.0, 0.0]
 dort [0.38, 0.59, 0.04, 0.0]
    . [0.09, 0.13, 0.68, 0.1]
forme de la sortie : (4, 8)
```

Lisez le tableau ligne par ligne : « Le » ne voit que lui-même (poids 1), « chat » répartit son attention entre « Le » et lui-même, et ainsi de suite. Chaque ligne somme à 1. Les matrices étant ici tirées au hasard, les poids n'ont pas de sens linguistique ; dans un modèle entraîné, elles sont apprises pour que chaque jeton aille chercher l'information utile.

> Les poids d'une seule ligne dépendent de toute la phrase qui précède : c'est ce qui rend les représentations **contextuelles**. C'est aussi ce qui rend l'attention coûteuse : chaque jeton est comparé à tous les précédents, et le calcul croît avec le carré de la longueur du texte.

## Plusieurs têtes, plusieurs couches

Un vrai transformer ne se contente pas d'une attention :

- **plusieurs têtes** : plusieurs attentions en parallèle, chacune avec ses propres `W_q`, `W_k`, `W_v`, peuvent se spécialiser (l'une suit l'accord sujet-verbe, une autre les références à un nom…). Leurs sorties sont concaténées ;
- **un réseau à propagation avant** (*feed-forward*, une petite couche de neurones appliquée à chaque jeton séparément) suit l'attention ;
- des **connexions résiduelles** (on ajoute l'entrée à la sortie de chaque sous-couche) et une **normalisation** stabilisent l'entraînement ;
- ce **bloc** est empilé de nombreuses fois ;
- une dernière couche projette le vecteur de chaque position sur le vocabulaire : on obtient un score (*logit*) par jeton possible, que la softmax transforme en distribution du **jeton suivant**.

## Un mini-transformer de bout en bout

Assemblons ces pièces dans un modèle minuscule, non entraîné, pour suivre les formes des tenseurs du début à la fin. `nn.MultiheadAttention` de PyTorch réalise l'attention à plusieurs têtes.

```python
import torch
import torch.nn as nn

torch.manual_seed(0)
V, D, TETES, T_MAX = 20, 16, 2, 32

class Bloc(nn.Module):
    def __init__(self):
        super().__init__()
        self.norm1, self.norm2 = nn.LayerNorm(D), nn.LayerNorm(D)
        self.attention = nn.MultiheadAttention(D, TETES, batch_first=True)
        self.ffn = nn.Sequential(nn.Linear(D, 4 * D), nn.GELU(), nn.Linear(4 * D, D))

    def forward(self, x):
        T = x.shape[1]
        masque = torch.triu(torch.ones(T, T, dtype=torch.bool), diagonal=1)
        h = self.norm1(x)
        x = x + self.attention(h, h, h, attn_mask=masque)[0]   # connexion résiduelle
        return x + self.ffn(self.norm2(x))

class MiniTransformer(nn.Module):
    def __init__(self, n_blocs=2):
        super().__init__()
        self.jetons = nn.Embedding(V, D)
        self.positions = nn.Embedding(T_MAX, D)
        self.blocs = nn.Sequential(*[Bloc() for _ in range(n_blocs)])
        self.sortie = nn.Linear(D, V)

    def forward(self, ids):
        x = self.jetons(ids) + self.positions(torch.arange(ids.shape[1]))
        return self.sortie(self.blocs(x))

modele = MiniTransformer()
ids = torch.tensor([[4, 11, 7, 2, 9]])            # 1 séquence de 5 jetons
logits = modele(ids)
print("logits :", tuple(logits.shape))           # (lot, positions, vocabulaire)
proba = torch.softmax(logits[0, -1], dim=-1)      # distribution après le dernier jeton
print("somme des probabilités :", round(proba.sum().item(), 4))
print("nombre de paramètres :", sum(p.numel() for p in modele.parameters()))
```

```text
logits : (1, 5, 20)
somme des probabilités : 1.0
nombre de paramètres : 7732
```

Le modèle produit une distribution sur les 20 jetons du vocabulaire **pour chaque position** : pendant l'entraînement, chaque position sert à prédire le jeton qui la suit, ce qui fournit de nombreux exemples par séquence. À la génération, seule la dernière position est utilisée. Les LLM ont la même structure, avec beaucoup plus de blocs, de têtes, de dimensions et un vocabulaire bien plus grand.

## À retenir

- Chaque jeton devient un **plongement** (vecteur appris), auquel on ajoute une information de **position**.
- L'**attention** combine requêtes, clés et valeurs : chaque jeton fait une moyenne pondérée des autres.
- Le **masque causal** empêche un jeton de voir les positions futures : indispensable pour prédire le jeton suivant.
- Un transformer empile des **blocs** : attention multi-têtes, réseau à propagation avant, connexions résiduelles, normalisation.
- La dernière couche donne un **logit par jeton du vocabulaire**, transformé en probabilités par la softmax.

## Exercices

### Exercice 1 — Sans masque

Reprenez l'exemple du masque causal en supprimant la ligne `masked_fill`. Que devient la première ligne des poids ? Pourquoi serait-ce un problème pendant l'entraînement ?

```solution-python
import torch

torch.manual_seed(0)
T, d = 4, 8
x = torch.randn(T, d)
W_q, W_k, W_v = (torch.randn(d, d) / d ** 0.5 for _ in range(3))
Q, K = x @ W_q, x @ W_k
poids = torch.softmax(Q @ K.T / d ** 0.5, dim=-1)
print([round(v, 2) for v in poids[0].tolist()])
```

```text
[0.1, 0.31, 0.43, 0.16]
```

Sans masque, le premier jeton consulte aussi les jetons 1, 2 et 3. Pendant l'entraînement, la position 0 doit prédire le jeton 1 : si elle peut le « voir », le modèle apprend à recopier la réponse au lieu de la prédire, et il serait incapable de générer un texte nouveau.

### Exercice 2 — Compter les scores

Pour un texte de 1 000 jetons, combien de scores d'attention une tête calcule-t-elle sans masque ? Combien restent utiles avec le masque causal ? Que se passe-t-il si le texte double ?

```solution-python
for n in [1000, 2000]:
    print(n, "jetons :", n * n, "scores ;", n * (n + 1) // 2, "utiles avec le masque")
```

```text
1000 jetons : 1000000 scores ; 500500 utiles avec le masque
2000 jetons : 4000000 scores ; 2001000 utiles avec le masque
```

Doubler la longueur multiplie le nombre de scores par quatre : c'est l'une des raisons pour lesquelles les longs contextes coûtent cher en calcul et en mémoire.
"""

# ---------------------------------------------------------------------------
# Module 2 — De l'entraînement à la génération
# ---------------------------------------------------------------------------
M2_L1 = r"""
## L'objectif : prédire le caractère suivant

Pour voir un modèle de langage **apprendre**, entraînons-en un vraiment, en quelques secondes et sur processeur. Pour rester minuscule, il travaille sur des **caractères** (le vocabulaire est l'ensemble des caractères du texte) et regarde les 8 caractères précédents pour prédire le suivant. Le principe est exactement celui du pré-entraînement d'un LLM : on découpe un texte en paires (contexte, jeton suivant) et on minimise la perte d'entropie croisée.

## Préparer les données

```python
texte = (
    "le chat dort sur le canapé. le chien dort sur le tapis. "
    "le chat mange sa pâtée. le chien mange sa pâtée. "
    "la souris dort dans le grenier. la souris mange du fromage. "
    "le chat regarde la souris. le chien regarde le chat. "
)
caracteres = sorted(set(texte))
stoi = {c: i for i, c in enumerate(caracteres)}
print("vocabulaire :", repr("".join(caracteres)))
print("taille :", len(caracteres))

CONTEXTE = 8
ids = [stoi[c] for c in texte]
exemples = [(ids[i:i + CONTEXTE], ids[i + CONTEXTE]) for i in range(len(ids) - CONTEXTE)]
print("nombre d'exemples :", len(exemples))
for contexte, cible in exemples[:3]:
    print(repr("".join(caracteres[i] for i in contexte)), "->", repr(caracteres[cible]))
```

```text
vocabulaire : ' .acdefghilmnoprstuâé'
taille : 21
nombre d'exemples : 210
'le chat ' -> 'd'
'e chat d' -> 'o'
' chat do' -> 'r'
```

Un texte de quelques centaines de caractères fournit autant d'exemples d'entraînement, **sans aucune annotation humaine** : la « bonne réponse » est simplement le caractère qui suit. C'est ce qu'on appelle l'apprentissage **auto-supervisé**, et c'est ce qui permet d'entraîner les LLM sur des quantités gigantesques de texte.

## Le modèle et l'entraînement

Le modèle est volontairement simple : une table de plongements, puis un petit réseau de neurones qui lit les 8 plongements à la suite et produit un logit par caractère. Un LLM remplacerait ce réseau par une pile de blocs transformer (leçon précédente), mais la boucle d'entraînement serait la même.

```python
import torch
import torch.nn as nn

torch.manual_seed(0)
texte = (
    "le chat dort sur le canapé. le chien dort sur le tapis. "
    "le chat mange sa pâtée. le chien mange sa pâtée. "
    "la souris dort dans le grenier. la souris mange du fromage. "
    "le chat regarde la souris. le chien regarde le chat. "
)
caracteres = sorted(set(texte))
stoi = {c: i for i, c in enumerate(caracteres)}
V, CONTEXTE = len(caracteres), 8
donnees = torch.tensor([stoi[c] for c in texte])
X = torch.stack([donnees[i:i + CONTEXTE] for i in range(len(donnees) - CONTEXTE)])
Y = donnees[CONTEXTE:]

class MiniLM(nn.Module):
    def __init__(self):
        super().__init__()
        self.emb = nn.Embedding(V, 16)
        self.reseau = nn.Sequential(nn.Linear(CONTEXTE * 16, 128), nn.Tanh(), nn.Linear(128, V))

    def forward(self, x):
        return self.reseau(self.emb(x).flatten(1))

modele = MiniLM()
optimiseur = torch.optim.Adam(modele.parameters(), lr=0.01)
critere = nn.CrossEntropyLoss()
print(f"perte d'un modèle qui choisit au hasard : {torch.log(torch.tensor(float(V))):.3f}")

for etape in range(1, 601):
    lot = torch.randint(0, len(X), (32,))
    perte = critere(modele(X[lot]), Y[lot])
    optimiseur.zero_grad()
    perte.backward()
    optimiseur.step()
    if etape in (1, 50, 100, 300, 600):
        with torch.no_grad():
            print(f"étape {etape:3d} : perte sur tout le texte {critere(modele(X), Y).item():.3f}")

def generer(debut, n):
    g = torch.Generator().manual_seed(1)
    ids = [stoi[c] for c in debut]
    with torch.no_grad():
        for _ in range(n):
            logits = modele(torch.tensor([ids[-CONTEXTE:]]))[0]
            ids.append(torch.multinomial(torch.softmax(logits, -1), 1, generator=g).item())
    return "".join(caracteres[i] for i in ids)

print(generer("la souris", 70))
```

```text
perte d'un modèle qui choisit au hasard : 3.045
étape   1 : perte sur tout le texte 2.752
étape  50 : perte sur tout le texte 0.220
étape 100 : perte sur tout le texte 0.166
étape 300 : perte sur tout le texte 0.129
étape 600 : perte sur tout le texte 0.105
la souris dort dans le grenier. la souris mange du fromage. le chien dort sur l
```

Observez trois points :

1. Au départ, la perte est proche de celle d'un tirage **au hasard** parmi tous les caractères : le modèle ne sait rien.
2. Elle baisse très vite, puis se stabilise : le modèle a appris l'orthographe des mots et la structure des phrases.
3. Le texte généré **recombine** des morceaux du corpus. Avec si peu de données, le modèle a surtout mémorisé ; sur un très grand corpus, il est contraint de généraliser.

## Ce qui change à grande échelle

| Notre mini-modèle | Un LLM |
|---|---|
| quelques centaines de caractères | une part considérable des textes publics disponibles, filtrés et dédupliqués |
| vocabulaire de caractères | vocabulaire de sous-mots (BPE) |
| 8 caractères de contexte | une fenêtre de contexte de milliers de jetons, voire bien plus |
| un petit réseau | des dizaines de blocs transformer |
| quelques secondes sur un processeur | des semaines sur de très nombreux processeurs graphiques spécialisés |

Le coût du pré-entraînement est tel que seuls quelques acteurs entraînent des LLM à partir de zéro. La grande majorité des utilisateurs, et vous dans la suite de cette formation, **utilisent** des modèles déjà entraînés, par une API ou en les exécutant localement.

## Surapprentissage et données de validation

Notre perte d'entraînement est très basse, mais elle est mesurée sur le texte d'entraînement lui-même. Comme pour tout modèle d'apprentissage automatique, on garde une partie du texte de côté (**données de validation**) : si la perte d'entraînement baisse alors que la perte de validation remonte, le modèle **surapprend** (il mémorise au lieu de généraliser). Sur un aussi petit corpus, c'est inévitable ; les LLM s'en protègent surtout par la quantité et la diversité des données.

> La mémorisation n'est pas qu'un problème de qualité : un modèle peut restituer mot pour mot des passages vus à l'entraînement, y compris des données personnelles ou des textes protégés. C'est l'une des raisons pour lesquelles le choix et le filtrage des données d'entraînement sont importants.

## À retenir

- Un modèle de langage s'entraîne sur des paires (contexte, jeton suivant) extraites d'un texte brut : c'est **auto-supervisé**.
- La boucle d'entraînement : lot d'exemples, prédiction, perte d'entropie croisée, rétropropagation, mise à jour des poids.
- La perte part d'environ `log(taille du vocabulaire)` (hasard) et baisse à mesure que le modèle apprend.
- À petite échelle, le modèle mémorise ; une perte de **validation** permet de détecter le surapprentissage.
- Le pré-entraînement d'un LLM suit le même principe, à une échelle qui le réserve à quelques acteurs.

## Exercices

### Exercice 1 — La perte de départ

Le vocabulaire de la leçon compte 21 caractères. Quelle perte obtient un modèle qui attribue la même probabilité à chaque caractère ? Et avec un vocabulaire de 50 000 jetons ?

```solution-python
import math

for v in [21, 50_000]:
    print(v, "jetons -> perte", round(math.log(v), 3), "| perplexité", v)
```

```text
21 jetons -> perte 3.045 | perplexité 21
50000 jetons -> perte 10.82 | perplexité 50000
```

Une probabilité uniforme vaut `1/V`, donc la perte vaut `-log(1/V) = log(V)` et la perplexité vaut exactement `V` : le modèle hésite entre tous les jetons.

### Exercice 2 — Validation

Découpez les exemples de la leçon en 80 % d'entraînement et 20 % de validation (les derniers), entraînez le même modèle 600 étapes et affichez les deux pertes. Qu'observez-vous ?

```solution-python
import torch
import torch.nn as nn

torch.manual_seed(0)
texte = (
    "le chat dort sur le canapé. le chien dort sur le tapis. "
    "le chat mange sa pâtée. le chien mange sa pâtée. "
    "la souris dort dans le grenier. la souris mange du fromage. "
    "le chat regarde la souris. le chien regarde le chat. "
)
caracteres = sorted(set(texte))
stoi = {c: i for i, c in enumerate(caracteres)}
V, CONTEXTE = len(caracteres), 8
donnees = torch.tensor([stoi[c] for c in texte])
X = torch.stack([donnees[i:i + CONTEXTE] for i in range(len(donnees) - CONTEXTE)])
Y = donnees[CONTEXTE:]
coupure = int(0.8 * len(X))
X_ent, Y_ent, X_val, Y_val = X[:coupure], Y[:coupure], X[coupure:], Y[coupure:]

modele = nn.Sequential(nn.Embedding(V, 16), nn.Flatten(1),
                       nn.Linear(CONTEXTE * 16, 128), nn.Tanh(), nn.Linear(128, V))
optimiseur = torch.optim.Adam(modele.parameters(), lr=0.01)
critere = nn.CrossEntropyLoss()
for etape in range(600):
    lot = torch.randint(0, len(X_ent), (32,))
    perte = critere(modele(X_ent[lot]), Y_ent[lot])
    optimiseur.zero_grad()
    perte.backward()
    optimiseur.step()
with torch.no_grad():
    print(f"entraînement : {critere(modele(X_ent), Y_ent).item():.3f}")
    print(f"validation   : {critere(modele(X_val), Y_val).item():.3f}")
```

```text
entraînement : 0.090
validation   : 3.731
```

La perte de validation est nettement plus élevée que la perte d'entraînement : le modèle a mémorisé le début du texte et prédit mal la dernière phrase, qu'il n'a jamais vue en entier. Avec si peu de données, il ne peut pas généraliser.
"""

M2_L2 = r"""
## Trois étapes d'entraînement

Un modèle qui sort du pré-entraînement n'est pas encore un assistant. Si vous lui écrivez « Résume ce texte : … », il peut très bien poursuivre par « … et traduis-le en anglais », comme dans une liste d'exercices vue sur Internet : il **complète** le texte, il ne **répond** pas. Les assistants que vous utilisez résultent en général de trois étapes successives.

| Étape | Données | Ce que le modèle apprend |
|---|---|---|
| 1. **Pré-entraînement** | très grande quantité de texte brut | la langue, des connaissances, des régularités ; prédire le jeton suivant |
| 2. **Ajustement par instructions** (*instruction tuning*, ou SFT, *supervised fine-tuning*) | des milliers d'exemples (consigne, bonne réponse) rédigés ou relus par des humains | le format d'un dialogue : répondre à une demande plutôt que la prolonger |
| 3. **Alignement sur des préférences** (par exemple RLHF) | des comparaisons humaines entre deux réponses | préférer les réponses utiles, honnêtes et sans danger |

On parle de **modèle de base** pour le résultat de l'étape 1, et de modèle **ajusté par instructions** (ou modèle « conversationnel ») après les étapes 2 et 3.

## L'ajustement par instructions

L'étape 2 reprend exactement la tâche du pré-entraînement (prédire le jeton suivant), mais sur des **conversations** mises en forme. Chaque message est entouré de jetons spéciaux qui indiquent qui parle. Le format exact varie d'un modèle à l'autre ; voici un format inventé pour l'illustration :

```python
conversation = [
    {"role": "system", "content": "Vous êtes un assistant concis."},
    {"role": "user", "content": "Capitale de la France ?"},
    {"role": "assistant", "content": "Paris."},
]

def mettre_en_forme(messages):
    morceaux, a_apprendre = [], []
    for m in messages:
        texte = f"<|{m['role']}|>{m['content']}<|fin|>"
        morceaux.append(texte)
        a_apprendre.append(m["role"] == "assistant")
    return morceaux, a_apprendre

morceaux, a_apprendre = mettre_en_forme(conversation)
print("".join(morceaux))
for texte, appris in zip(morceaux, a_apprendre):
    print(f"{'perte calculée' if appris else 'ignoré        '} | {texte}")
```

```text
<|system|>Vous êtes un assistant concis.<|fin|><|user|>Capitale de la France ?<|fin|><|assistant|>Paris.<|fin|>
ignoré         | <|system|>Vous êtes un assistant concis.<|fin|>
ignoré         | <|user|>Capitale de la France ?<|fin|>
perte calculée | <|assistant|>Paris.<|fin|>
```

Deux idées importantes :

- le modèle voit toute la conversation, mais la perte n'est calculée **que sur les jetons de la réponse** de l'assistant : on lui apprend à répondre, pas à imiter les questions de l'utilisateur ;
- les **rôles** (`system`, `user`, `assistant`) que vous retrouverez dans les API (module 4) correspondent à cette mise en forme. Le message **système** fixe le cadre général de la conversation.

## L'alignement : apprendre des préférences

Rédiger la réponse parfaite est difficile ; **comparer** deux réponses est bien plus facile. L'apprentissage par renforcement à partir de retours humains (*Reinforcement Learning from Human Feedback*, **RLHF**) exploite cette idée :

1. le modèle produit plusieurs réponses à une même demande ;
2. des annotateurs indiquent laquelle ils préfèrent ;
3. on entraîne un **modèle de récompense** qui attribue un score à une réponse, de sorte que la réponse préférée obtienne un score plus élevé ;
4. on ajuste le LLM pour qu'il produise des réponses à score élevé, tout en l'empêchant de trop s'éloigner du modèle de départ.

L'étape 3 repose sur une perte simple : la probabilité que la réponse préférée l'emporte est modélisée par `sigmoïde(score_préféré - score_rejeté)`, et l'on minimise `-log` de cette probabilité.

```python
import torch
import torch.nn.functional as F

# Scores donnés par un modèle de récompense (valeurs inventées pour l'exemple)
paires = {
    "bien classées, grand écart": (2.0, -1.0),
    "bien classées, petit écart": (0.6, 0.4),
    "mal classées": (-0.5, 1.5),
}
for nom, (prefere, rejete) in paires.items():
    ecart = torch.tensor(prefere - rejete)
    proba = torch.sigmoid(ecart).item()
    perte = -F.logsigmoid(ecart).item()
    print(f"{nom:28} P(préférée gagne) = {proba:.2f}  perte = {perte:.2f}")
```

```text
bien classées, grand écart   P(préférée gagne) = 0.95  perte = 0.05
bien classées, petit écart   P(préférée gagne) = 0.55  perte = 0.60
mal classées                 P(préférée gagne) = 0.12  perte = 2.13
```

La perte est faible quand le modèle de récompense classe nettement la réponse préférée en tête, et forte quand il se trompe : l'entraînement corrige ses scores. D'autres méthodes, comme l'optimisation directe des préférences (*Direct Preference Optimization*, DPO), apprennent des mêmes comparaisons sans modèle de récompense séparé. Certains fournisseurs complètent les retours humains par des principes écrits et par des évaluations produites par des modèles. Les détails changent, l'idée reste : **apprendre de comparaisons**.

## Ce que l'alignement change, et ce qu'il ne change pas

L'ajustement et l'alignement rendent un modèle plus **utile** (il suit les consignes, adopte un format clair) et plus **prudent** (il refuse certaines demandes dangereuses, signale ses incertitudes). Mais :

- ils n'ajoutent presque pas de **connaissances** : l'essentiel vient du pré-entraînement ;
- ils ne suppriment pas les **hallucinations** ni les **biais** ; ils peuvent même encourager des réponses qui *paraissent* satisfaisantes, par exemple trop complaisantes envers l'utilisateur ;
- ils ne rendent pas un modèle **invulnérable** : des formulations détournées peuvent contourner les refus (module 5).

## Des connaissances arrêtées à une date

Le pré-entraînement utilise des textes collectés jusqu'à une certaine date, la **date de coupure** des connaissances (*knowledge cutoff*). Le modèle ignore tout ce qui s'est passé après, et peut présenter comme actuelles des informations périmées (version d'un logiciel, réglementation, actualité). Il ne connaît pas non plus la date du jour, sauf si on la lui donne dans le prompt.

> Les fournisseurs indiquent en général la date de coupure dans la documentation de chaque modèle. Pour des informations récentes ou internes à votre organisation, fournissez-les vous-même dans le contexte (documents, résultats de recherche) : c'est le principe de la **génération augmentée par recherche** (*Retrieval-Augmented Generation*, RAG).

## Affiner soi-même un modèle ?

Les étapes 2 et 3 peuvent aussi être réalisées par vous, sur un modèle existant : c'est l'**affinage** (*fine-tuning*). Il est utile pour imposer un style ou un format très spécifique, ou pour une tâche répétitive avec beaucoup d'exemples. Il demande des données de qualité, du calcul et une évaluation rigoureuse. Pour la majorité des usages, commencez par un **bon prompt** (module 3) et, si le modèle manque d'informations, par la recherche de documents : c'est plus simple, moins coûteux et plus facile à mettre à jour.

## À retenir

- Pré-entraînement (texte brut) → **ajustement par instructions** (exemples consigne/réponse) → **alignement** (préférences).
- Un **modèle de base** complète du texte ; un modèle ajusté **répond** à des consignes.
- Les conversations sont mises en forme avec des **rôles** et des jetons spéciaux ; la perte porte sur les réponses de l'assistant.
- Le **RLHF** apprend un modèle de récompense à partir de comparaisons, puis ajuste le LLM pour maximiser ce score.
- Les connaissances d'un modèle s'arrêtent à sa **date de coupure** ; l'alignement n'élimine ni les hallucinations ni les biais.

## Exercices

### Exercice 1 — Masque de perte

Mettez en forme la conversation suivante avec la fonction de la leçon et affichez le nombre de caractères sur lesquels la perte est calculée : un message système « Répondez en un mot. », une question « Couleur du ciel par beau temps ? », la réponse « Bleu. ».

```solution-python
conversation = [
    {"role": "system", "content": "Répondez en un mot."},
    {"role": "user", "content": "Couleur du ciel par beau temps ?"},
    {"role": "assistant", "content": "Bleu."},
]
morceaux = [(f"<|{m['role']}|>{m['content']}<|fin|>", m["role"] == "assistant") for m in conversation]
total = sum(len(t) for t, _ in morceaux)
appris = sum(len(t) for t, a in morceaux if a)
print(f"{appris} caractères appris sur {total}")
```

```text
25 caractères appris sur 108
```

Seule la réponse de l'assistant (balises comprises dans notre format) compte dans la perte : la plus grande partie de la conversation sert de contexte.

### Exercice 2 — Modèle de base ou modèle ajusté ?

Un collègue envoie « Écris un courriel d'excuse pour un retard de livraison. » à un modèle de base et obtient « Écris un courriel de relance pour une facture impayée. Écris un courriel… ». Expliquez ce comportement et proposez deux solutions.

```solution-text
Un modèle de base complète le texte le plus plausible : une consigne isolée ressemble au
début d'une liste d'exercices, il continue donc la liste au lieu d'y répondre.
Solutions : 1) utiliser un modèle ajusté par instructions (conversationnel), qui a appris à
répondre aux consignes ; 2) avec un modèle de base, écrire le début du document attendu,
par exemple « Objet : excuses pour le retard de votre commande\n\nMadame, Monsieur,\n »,
pour que la suite la plus plausible soit le courriel lui-même.
```
"""

M2_L3 = r"""
## Des logits aux probabilités

À chaque étape de génération, le modèle fournit un **logit** (un score réel) par jeton du vocabulaire. La softmax les transforme en probabilités. Reste à **choisir** le jeton : c'est l'**échantillonnage** (*sampling*). Les paramètres que vous réglez dans les API (température, top-p…) agissent à cette étape, sans rien changer au modèle lui-même.

Dans toute la leçon, imaginons que le modèle doive compléter « Le chat dort sur le… » avec les logits suivants :

```python
import numpy as np

jetons = ["canapé", "lit", "tapis", "toit", "clavier", "nuage"]
logits = np.array([3.0, 2.5, 2.0, 1.0, 0.5, -1.0])

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

for jeton, p in zip(jetons, softmax(logits)):
    print(f"{jeton:8} {p:.3f}")
```

```text
canapé   0.452
lit      0.274
tapis    0.166
toit     0.061
clavier  0.037
nuage    0.008
```

## Le choix glouton

Le plus simple est de prendre toujours le jeton le plus probable : c'est le **décodage glouton** (*greedy decoding*). Il est reproductible, mais il produit des textes plats et répétitifs, et le jeton le plus probable à chaque étape ne donne pas forcément la meilleure phrase.

## La température

La **température** `T` divise les logits avant la softmax : `softmax(logits / T)`.

- `T < 1` **accentue** les écarts : la distribution se concentre sur les jetons les plus probables (réponses plus prévisibles) ;
- `T = 1` laisse la distribution du modèle inchangée ;
- `T > 1` **aplatit** la distribution : les jetons improbables gagnent des chances (réponses plus variées, mais plus d'erreurs) ;
- quand `T` tend vers 0, on retrouve le choix glouton.

```python
import numpy as np

jetons = ["canapé", "lit", "tapis", "toit", "clavier", "nuage"]
logits = np.array([3.0, 2.5, 2.0, 1.0, 0.5, -1.0])

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

print("T     " + " ".join(f"{j:>8}" for j in jetons))
for T in [0.2, 0.5, 1.0, 2.0]:
    print(f"{T:<5} " + " ".join(f"{p:8.3f}" for p in softmax(logits / T)))

rng = np.random.default_rng(0)
for T in [0.2, 1.0, 2.0]:
    tirages = rng.choice(jetons, size=1000, p=softmax(logits / T))
    valeurs, comptes = np.unique(tirages, return_counts=True)
    print(f"T={T} sur 1000 tirages :", dict(zip(valeurs.tolist(), comptes.tolist())))
```

```text
T       canapé      lit    tapis     toit  clavier    nuage
0.2      0.918    0.075    0.006    0.000    0.000    0.000
0.5      0.654    0.241    0.089    0.012    0.004    0.000
1.0      0.452    0.274    0.166    0.061    0.037    0.008
2.0      0.315    0.245    0.191    0.116    0.090    0.043
T=0.2 sur 1000 tirages : {'canapé': 920, 'lit': 73, 'tapis': 7}
T=1.0 sur 1000 tirages : {'canapé': 486, 'clavier': 41, 'lit': 254, 'nuage': 7, 'tapis': 152, 'toit': 60}
T=2.0 sur 1000 tirages : {'canapé': 308, 'clavier': 91, 'lit': 274, 'nuage': 36, 'tapis': 177, 'toit': 114}
```

À `T = 0.2`, « canapé » est choisi presque à chaque fois ; à `T = 2`, même « nuage » apparaît régulièrement.

## Top-k et top-p : couper la queue de la distribution

Même avec une température raisonnable, des milliers de jetons très improbables gardent ensemble une probabilité non négligeable. Deux techniques les écartent avant le tirage :

- **top-k** : on ne garde que les `k` jetons les plus probables ;
- **top-p** (ou *nucleus sampling*) : on garde le plus petit ensemble de jetons les plus probables dont la probabilité cumulée atteint `p`. Le nombre de jetons gardés s'adapte : peu quand le modèle est sûr de lui, beaucoup quand il hésite.

Dans les deux cas, on **renormalise** les probabilités gardées pour qu'elles somment à 1.

```python
import numpy as np

jetons = ["canapé", "lit", "tapis", "toit", "clavier", "nuage"]
logits = np.array([3.0, 2.5, 2.0, 1.0, 0.5, -1.0])

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

def top_k(p, k):
    garde = np.zeros_like(p)
    idx = np.argsort(p)[::-1][:k]
    garde[idx] = p[idx]
    return garde / garde.sum()

def top_p(p, seuil):
    ordre = np.argsort(p)[::-1]
    cumul = np.cumsum(p[ordre])
    n = int(np.searchsorted(cumul, seuil) + 1)   # premier rang où le cumul atteint le seuil
    garde = np.zeros_like(p)
    garde[ordre[:n]] = p[ordre[:n]]
    return garde / garde.sum()

p = softmax(logits)
print("cumul :", np.round(np.cumsum(np.sort(p)[::-1]), 3))
for nom, q in [("top-k k=2", top_k(p, 2)), ("top-p p=0.8", top_p(p, 0.8)), ("top-p p=0.95", top_p(p, 0.95))]:
    gardes = {j: round(float(x), 3) for j, x in zip(jetons, q) if x > 0}
    print(f"{nom:13}", gardes)
```

```text
cumul : [0.452 0.727 0.893 0.955 0.992 1.   ]
top-k k=2     {'canapé': 0.622, 'lit': 0.378}
top-p p=0.8   {'canapé': 0.506, 'lit': 0.307, 'tapis': 0.186}
top-p p=0.95  {'canapé': 0.474, 'lit': 0.287, 'tapis': 0.174, 'toit': 0.064}
```

Avec `p = 0.8`, seuls les trois premiers jetons restent en lice ; avec `p = 0.95`, « toit » est également admis. « clavier » et « nuage » ne peuvent plus jamais être choisis.

## Quels réglages choisir ?

| Usage | Réglage indicatif |
|---|---|
| Extraction, classification, sortie JSON, code | température basse (proche de 0) |
| Rédaction courante, reformulation | réglages par défaut du fournisseur |
| Remue-méninges, propositions variées | température plus élevée |

> Les plages acceptées et les valeurs par défaut diffèrent selon les fournisseurs et les modèles, et certains modèles n'acceptent pas tous ces paramètres : consultez leur documentation. En général, on modifie **soit** la température, **soit** top-p, pas les deux à la fois.

Même à température nulle, une réponse n'est pas toujours parfaitement reproductible avec un service en ligne (détails de calcul, mises à jour du modèle). Ne bâtissez pas un traitement sur l'hypothèse d'une sortie identique au caractère près : **validez** les réponses (module 4).

Les API proposent aussi d'autres paramètres de génération : un **nombre maximal de jetons** à produire (la réponse est coupée au-delà), des **séquences d'arrêt** (la génération s'interrompt dès qu'elles apparaissent), parfois des pénalités contre les répétitions.

## La fenêtre de contexte

Un modèle ne peut traiter qu'un nombre limité de jetons à la fois : c'est sa **fenêtre de contexte**. Elle doit contenir **tout** ce que le modèle lit et produit lors d'un appel : message système, historique de la conversation, documents fournis **et** réponse générée. Sa taille dépend du modèle (consultez la documentation du fournisseur) ; elle a fortement augmenté ces dernières années, mais reste une limite.

Point essentiel : **un LLM n'a pas de mémoire entre deux appels**. Une application de discussion renvoie à chaque tour l'historique complet. Quand il devient trop long, il faut le **réduire** : supprimer les messages les plus anciens, les remplacer par un résumé, ou ne garder que les passages pertinents.

```python
def compter_jetons(texte):
    # Approximation pour l'exemple : un jeton par mot. Utilisez l'outil du fournisseur en pratique.
    return len(texte.split())

def tronquer(systeme, historique, budget):
    gardes, total = [], compter_jetons(systeme)
    for message in reversed(historique):          # on part des messages les plus récents
        n = compter_jetons(message["content"])
        if total + n > budget:
            break
        gardes.insert(0, message)
        total += n
    return gardes, total

systeme = "Vous êtes l'assistant de la boutique."
historique = [
    {"role": "user", "content": "Bonjour, je cherche un sac à dos pour la randonnée."},
    {"role": "assistant", "content": "Avec plaisir. Quel volume et quel budget envisagez-vous ?"},
    {"role": "user", "content": "Environ trente litres et moins de cent euros."},
    {"role": "assistant", "content": "Je vous propose trois modèles légers et imperméables."},
    {"role": "user", "content": "Lequel est le plus léger ?"},
]
for budget in [100, 30]:
    gardes, total = tronquer(systeme, historique, budget)
    print(f"budget {budget} : {len(gardes)} messages gardés, {total} jetons")
    print("   premier gardé :", gardes[0]["content"])
```

```text
budget 100 : 5 messages gardés, 47 jetons
   premier gardé : Bonjour, je cherche un sac à dos pour la randonnée.
budget 30 : 3 messages gardés, 28 jetons
   premier gardé : Environ trente litres et moins de cent euros.
```

Avec un budget de 30 jetons, le modèle ne voit plus la demande initiale (« sac à dos pour la randonnée ») : la question « Lequel est le plus léger ? » perd une partie de son sens. D'où l'intérêt de **résumer** les anciens échanges plutôt que de les supprimer, et de réserver une partie du budget pour la réponse.

> Une grande fenêtre de contexte ne garantit pas que tout soit bien exploité : un modèle peut négliger une information noyée dans un très long texte. Fournissez des contextes ciblés, et placez les consignes importantes de façon visible.

## À retenir

- L'échantillonnage choisit un jeton à partir des probabilités ; il ne modifie pas le modèle.
- **Température** basse = prévisible, haute = varié ; proche de 0 ≈ choix glouton.
- **Top-k** garde les `k` meilleurs jetons, **top-p** le plus petit ensemble dont la probabilité cumulée atteint `p`.
- La **fenêtre de contexte** contient tout : système, historique, documents et réponse ; elle se compte en jetons.
- Un LLM n'a **pas de mémoire** entre deux appels : l'application renvoie l'historique, et doit le réduire quand il déborde.

## Exercices

### Exercice 1 — Température extrême

Calculez les probabilités des six jetons de la leçon pour `T = 0.05` et `T = 100`. À quelles stratégies ces deux cas correspondent-ils ?

```solution-python
import numpy as np

logits = np.array([3.0, 2.5, 2.0, 1.0, 0.5, -1.0])

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

for T in [0.05, 100]:
    print(T, np.round(softmax(logits / T), 3))
```

```text
0.05 [1. 0. 0. 0. 0. 0.]
100 [0.169 0.169 0.168 0.166 0.165 0.163]
```

À `T = 0.05`, tout le poids est sur « canapé » : c'est le choix glouton. À `T = 100`, la distribution est presque uniforme : le modèle tire au hasard parmi tous les jetons, ce qui produit un texte incohérent.

### Exercice 2 — Top-p adaptatif

Avec `p = 0.9`, combien de jetons garde top-p pour une distribution « sûre » `[0.92, 0.05, 0.02, 0.01]` et pour une distribution « hésitante » `[0.3, 0.25, 0.25, 0.2]` ?

```solution-python
import numpy as np

def nb_gardes(p, seuil):
    cumul = np.cumsum(np.sort(p)[::-1])
    return int(np.searchsorted(cumul, seuil) + 1)

print("sûre      :", nb_gardes(np.array([0.92, 0.05, 0.02, 0.01]), 0.9))
print("hésitante :", nb_gardes(np.array([0.3, 0.25, 0.25, 0.2]), 0.9))
```

```text
sûre      : 1
hésitante : 4
```

Un seul jeton quand le modèle est sûr, les quatre quand il hésite : contrairement à top-k, top-p adapte le nombre de candidats à la situation.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Quelle est la tâche fondamentale d'un modèle de langage comme ceux qui animent les assistants ?", None,
     ["Rechercher la réponse dans une base de données", "Prédire le jeton suivant à partir des jetons précédents",
      "Traduire le texte en logique formelle", "Recopier la phrase la plus proche de son corpus"], [1],
     "Un modèle de langage calcule une distribution de probabilités sur le jeton suivant ; générer un texte revient à répéter ce choix. Il ne consulte aucune base de données."),
    ("single", "Que signifie « génération autorégressive » ?", None,
     ["Le modèle se réentraîne après chaque réponse", "Le modèle génère tous les jetons en même temps",
      "Chaque jeton produit est ajouté à l'entrée pour prédire le suivant", "Le modèle corrige automatiquement ses erreurs"], [2],
     "Le modèle choisit un jeton, l'ajoute au texte, puis recommence avec ce texte allongé. Ses poids ne changent pas pendant la génération."),
    ("true_false", "Un texte généré par un LLM est le plus plausible selon le modèle, ce qui ne garantit pas qu'il soit vrai.", None,
     ["Vrai", "Faux"], [0],
     "Le modèle optimise la vraisemblance du texte, pas sa véracité. C'est l'origine des hallucinations : une réponse fausse peut être très plausible."),
    ("single", "Un modèle attribue la probabilité 1 à chaque bon jeton d'un texte de test. Que vaut sa perte d'entropie croisée ?", None,
     ["0", "1", "log(taille du vocabulaire)", "Elle est infinie"], [0],
     "La perte est la moyenne de -log(p) ; -log(1) = 0. Elle augmente quand le modèle est surpris, et devient infinie si un bon jeton a une probabilité nulle."),
    ("multiple", "Quels sont les avantages d'une tokenisation en sous-mots (BPE) par rapport aux mots entiers ?", None,
     ["Aucun mot n'est inconnu : un mot rare est découpé en morceaux connus", "Chaque jeton correspond toujours à une syllabe",
      "Le vocabulaire reste de taille maîtrisée", "Les mots fréquents tiennent souvent en un seul jeton"], [0, 2, 3],
     "BPE garde les morceaux fréquents entiers et découpe les mots rares, avec un vocabulaire de taille fixée à l'avance. Les jetons ne suivent pas les syllabes : ils résultent de fusions statistiques."),
    ("single", "Lors de l'encodage d'un mot nouveau, comment un tokeniseur BPE applique-t-il ses fusions ?", None,
     ["Dans un ordre aléatoire", "En commençant par les plus longues",
      "Uniquement les fusions qui donnent un mot entier", "Dans l'ordre où elles ont été apprises"], [3],
     "L'encodage part des caractères (ou des octets) et rejoue les fusions dans leur ordre d'apprentissage, ce qui reproduit le découpage vu à l'entraînement."),
    ("single", "Pourquoi de nombreux tokeniseurs de LLM travaillent-ils sur les octets UTF-8 plutôt que sur les caractères ?", None,
     ["Pour pouvoir encoder n'importe quel texte, quelle que soit son écriture", "Parce que les octets sont plus courts que les caractères",
      "Pour supprimer les accents", "Pour compter plus facilement les mots"], [0],
     "Il n'existe que 256 octets possibles, tous présents dans le vocabulaire de base : aucun caractère ne peut être inconnu. Les accents sont conservés (é occupe deux octets)."),
    ("single", "Quel est le rôle du masque causal dans un transformer de type décodeur ?", None,
     ["Masquer les mots vides", "Empêcher chaque jeton de consulter les jetons qui le suivent",
      "Cacher les données personnelles", "Réduire la taille du vocabulaire"], [1],
     "Le modèle apprend à prédire le jeton suivant : s'il voyait les positions futures, il recopierait la réponse. Le masque met leurs scores à moins l'infini, donc leurs poids à zéro."),
    ("multiple", "Dans le mécanisme d'attention, quelles affirmations sont exactes ?", None,
     ["Les poids d'attention d'un jeton sont positifs et somment à 1", "Le score entre deux jetons est le produit scalaire d'une requête et d'une clé",
      "Le coût du calcul croît avec le carré de la longueur du texte", "Chaque jeton ne regarde que son voisin immédiat"], [0, 1, 2],
     "Les scores requête-clé passent par une softmax (poids positifs de somme 1). Chaque jeton est comparé à tous les autres jetons visibles, d'où un nombre de scores proportionnel au carré de la longueur."),
    ("single", "Que produit la dernière couche d'un transformer pour une position donnée ?", None,
     ["Le mot suivant, directement", "Un plongement de position",
      "Un logit pour chaque jeton du vocabulaire, transformé en probabilités par la softmax", "La liste des fusions BPE"], [2],
     "La couche de sortie projette le vecteur de la position sur tout le vocabulaire ; la softmax donne la distribution du jeton suivant, dans laquelle on choisit ensuite un jeton."),
]

QUIZ_M2 = [
    ("single", "Pourquoi dit-on que le pré-entraînement d'un modèle de langage est auto-supervisé ?", None,
     ["Le modèle choisit lui-même ses données", "Des humains annotent chaque phrase",
      "La bonne réponse (le jeton suivant) est fournie par le texte lui-même", "Il n'utilise aucune fonction de perte"], [2],
     "Chaque position d'un texte brut donne un exemple (contexte, jeton suivant) sans annotation humaine : c'est ce qui permet d'utiliser d'énormes quantités de texte."),
    ("single", "Au tout début de l'entraînement, la perte d'un modèle à 21 caractères vaut environ 3,04. Pourquoi ?", None,
     ["C'est log(21) : le modèle répartit ses probabilités à peu près uniformément", "C'est une valeur fixée par PyTorch",
      "C'est le nombre moyen de lettres par mot", "C'est la perte minimale atteignable"], [0],
     "Un modèle non entraîné attribue des probabilités presque uniformes ; -log(1/21) = log(21) ≈ 3,04. L'entraînement fait ensuite baisser cette perte."),
    ("multiple", "Quelles affirmations sur l'ajustement par instructions (SFT) sont exactes ?", None,
     ["Il utilise des exemples de consignes associées à de bonnes réponses", "Il remplace complètement le pré-entraînement",
      "La perte est en général calculée sur les jetons de la réponse de l'assistant", "Il apprend au modèle à répondre plutôt qu'à prolonger le texte"], [0, 2, 3],
     "Le SFT part d'un modèle pré-entraîné et l'ajuste sur des conversations ; on calcule la perte sur les réponses pour lui apprendre à répondre. L'essentiel des connaissances vient du pré-entraînement."),
    ("single", "Dans le RLHF, que fournissent principalement les annotateurs humains ?", None,
     ["Le code du modèle", "Des comparaisons entre plusieurs réponses à une même demande",
      "Les poids du réseau", "La liste des jetons du vocabulaire"], [1],
     "Comparer deux réponses est plus facile que rédiger la réponse idéale. Ces préférences servent à entraîner un modèle de récompense, puis à ajuster le LLM."),
    ("true_false", "L'alignement par préférences supprime les hallucinations d'un modèle.", None,
     ["Vrai", "Faux"], [1],
     "L'alignement rend le modèle plus utile et plus prudent, mais il n'ajoute presque pas de connaissances et n'élimine ni les hallucinations ni les biais."),
    ("single", "Un modèle ignore un événement survenu l'an dernier. Quelle est l'explication la plus probable ?", None,
     ["Sa température est trop basse", "Sa fenêtre de contexte est trop petite",
      "L'événement est postérieur à la date de coupure de ses données d'entraînement", "Le top-p est mal réglé"], [2],
     "Les connaissances d'un modèle s'arrêtent à la date de coupure de ses données. Pour des informations récentes, il faut les fournir dans le contexte."),
    ("single", "Que se passe-t-il quand on abaisse la température vers 0 ?", None,
     ["La distribution s'aplatit et les réponses deviennent plus variées", "Le modèle génère plus de jetons",
      "Le modèle est réentraîné", "La distribution se concentre sur le jeton le plus probable"], [3],
     "Diviser les logits par une petite température accentue les écarts : la probabilité se concentre sur le meilleur jeton, ce qui se rapproche du choix glouton."),
    ("single", "Avec top-p = 0,9, que fait l'échantillonnage ?", None,
     ["Il garde les 90 % de jetons les plus fréquents du vocabulaire",
      "Il garde le plus petit ensemble des jetons les plus probables dont la probabilité cumulée atteint 0,9, puis renormalise",
      "Il choisit le jeton le plus probable dans 90 % des cas", "Il multiplie toutes les probabilités par 0,9"], [1],
     "Top-p trie les jetons par probabilité décroissante et s'arrête dès que le cumul atteint le seuil ; le nombre de jetons gardés s'adapte à l'incertitude du modèle."),
    ("multiple", "Que doit contenir la fenêtre de contexte lors d'un appel ?", None,
     ["Le message système", "L'historique de la conversation renvoyé par l'application",
      "Les documents fournis au modèle", "La réponse générée"], [0, 1, 2, 3],
     "Tout ce que le modèle lit et produit pendant l'appel doit tenir dans la fenêtre de contexte, y compris la réponse : il faut donc lui réserver une partie du budget."),
    ("true_false", "Un LLM se souvient automatiquement des conversations précédentes, d'un appel d'API à l'autre.", None,
     ["Vrai", "Faux"], [1],
     "Chaque appel est indépendant : le modèle ne voit que ce qui est envoyé. Une application de discussion renvoie l'historique à chaque tour, et doit le réduire quand il devient trop long."),
]

MODULES = [
    {
        "position": 1,
        "title": "Comment fonctionne un modèle de langage",
        "description": "Prédiction du jeton suivant, tokenisation BPE, plongements, attention et architecture transformer.",
        "status": "published",
        "lessons": [
            ("predire-le-jeton-suivant", "Prédire le jeton suivant",
             "Probabilités, génération autorégressive, perte et perplexité avec un modèle minuscule.", M1_L1, 30),
            ("tokenisation-bpe", "La tokenisation BPE",
             "Entraîner, encoder et décoder avec un tokeniseur BPE écrit en Python.", M1_L2, 35),
            ("plongements-attention-transformer", "Plongements, attention et transformer",
             "Vecteurs de jetons, positions, attention à masque causal et bloc transformer.", M1_L3, 35),
        ],
        "quiz": ("Quiz — Comment fonctionne un modèle de langage", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "De l'entraînement à la génération",
        "description": "Entraîner un mini-modèle, pré-entraînement, instructions, alignement, échantillonnage et contexte.",
        "status": "published",
        "lessons": [
            ("entrainer-un-mini-modele", "Entraîner un mini-modèle de langage",
             "Un modèle par caractères entraîné en quelques secondes avec PyTorch.", M2_L1, 35),
            ("instructions-et-alignement", "Pré-entraînement, instructions et alignement",
             "Modèle de base, ajustement par instructions, RLHF et date de coupure.", M2_L2, 30),
            ("echantillonnage-et-contexte", "Échantillonnage et fenêtre de contexte",
             "Température, top-k, top-p, limites de génération et gestion de l'historique.", M2_L3, 35),
        ],
        "quiz": ("Quiz — De l'entraînement à la génération", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Rédiger des prompts efficaces",
        "description": "Limites des LLM, anatomie d'un bon prompt, exemples, découpage des tâches et raisonnement.",
        "status": "published",
        "lessons": [
            ("limites-des-llm", "Les limites des LLM",
             "Hallucinations, biais, données datées, coût, latence et variabilité.", _m35.M3_L1, 25),
            ("bases-du-prompting", "Les bases du prompting",
             "Rôle, consignes claires, contexte délimité, format de sortie et exemples.", _m35.M3_L2, 30),
            ("prompting-avance", "Découper les tâches et faire raisonner",
             "Chaînage de prompts, raisonnement étape par étape, vérification et gabarits.", _m35.M3_L3, 30),
        ],
        "quiz": ("Quiz — Rédiger des prompts efficaces", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Appeler un modèle par API",
        "description": "Sorties JSON validées, requêtes HTTP, clés, erreurs, limites de débit, coûts et outils.",
        "status": "published",
        "lessons": [
            ("sorties-json-validees", "Sorties structurées en JSON",
             "Demander du JSON, l'extraire, le valider et réessayer en cas d'erreur.", _m35.M4_L1, 30),
            ("appel-api-http", "Appeler un modèle par HTTP",
             "Requête, clé dans une variable d'environnement, erreurs, réessais et coûts.", _m35.M4_L2, 35),
            ("utilisation-d-outils", "L'utilisation d'outils (function calling)",
             "Décrire des outils, exécuter les appels demandés par le modèle, en sécurité.", _m35.M4_L3, 30),
        ],
        "quiz": ("Quiz — Appeler un modèle par API", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Évaluer, sécuriser et construire",
        "description": "Évaluation, injection de prompt, données sensibles, usage responsable et mini-projet.",
        "status": "published",
        "lessons": [
            ("evaluer-une-application-llm", "Évaluer une application LLM",
             "Jeu d'évaluation, métriques automatiques, comparaison de prompts et relecture humaine.", _m35.M5_L1, 30),
            ("securite-et-usage-responsable", "Sécurité et usage responsable",
             "Injection de prompt, données sensibles, supervision humaine et transparence.", _m35.M5_L2, 30),
            ("mini-projet-assistant-messages", "Mini-projet : un assistant qui résume et classe",
             "Prompt, client d'API, sortie JSON validée, réessais et évaluation.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — Évaluer, sécuriser et construire", _m35.QUIZ_M5),
    },
]
