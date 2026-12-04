"""Contenu de la formation « Traitement du langage (NLP) » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content nlp`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (Python 3.13,
scikit-learn 1.9, NumPy 2.x, PyTorch 2.x sur CPU), ```solution-python pour les corrections
(affichées repliées). Chaque bloc est autonome : il écrit lui-même son petit corpus en français
(avis clients, messages fictifs), fixe ses graines et n'effectue aucun téléchargement.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("nlp_m3_m5", _Path(__file__).with_name("nlp_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "nlp",
    "title": "Traitement du langage (NLP)",
    "subtitle": "Analyser et représenter du texte.",
    "description": (
        "Cette formation vous apprend à transformer du texte brut en données exploitables par un programme, "
        "avec Python, scikit-learn et PyTorch. Vous nettoierez et découperez des textes en français, construirez "
        "des représentations vectorielles (sac de mots, n-grammes, TF-IDF, plongements de mots) et entraînerez "
        "des classifieurs de documents évalués avec rigueur. Le parcours se termine par une introduction aux "
        "transformers et aux grands modèles de langage, puis par un mini-projet de tri automatique de messages "
        "clients ; chaque leçon propose des exemples exécutés et des exercices corrigés."
    ),
    "category": "Intelligence artificielle",
    "category_slug": "intelligence-artificielle",
    "topic": "NLP",
    "cover_label": "NLP",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Prétraiter du texte : normalisation, tokenisation, mots vides, racinisation et n-grammes",
        "Utiliser des représentations vectorielles : sac de mots, TF-IDF, similarité cosinus et plongements de mots",
        "Classer des documents avec un pipeline scikit-learn et évaluer le résultat avec des métriques adaptées",
    ],
    "prerequisites": [
        "Python pour débutants (fonctions, listes, dictionnaires, boucles)",
        "Des notions de Machine Learning (entraînement/test) sont utiles mais rappelées au besoin",
    ],
    "status": "published",
    "is_premium": False,
    "position": 35,
}

# ---------------------------------------------------------------------------
# Module 1 — Le texte comme donnée
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que le traitement du langage ?

Le **traitement automatique du langage naturel** (en anglais *Natural Language Processing*, **NLP**) regroupe les techniques qui permettent à un programme d'analyser, de représenter ou de produire du texte écrit par des humains. « Naturel » s'oppose ici aux langages artificiels comme Python ou SQL : le français, l'anglais ou l'arabe n'ont pas été conçus pour être lus par une machine.

Vous utilisez le NLP tous les jours sans y penser :

| Tâche | Exemple concret |
|---|---|
| Classification de documents | ranger un courriel dans « indésirables », détecter un avis négatif |
| Extraction d'information | repérer une date, un montant ou un numéro de commande dans un message |
| Recherche d'information | trouver la question de FAQ la plus proche d'une demande client |
| Traduction automatique | passer d'une langue à une autre |
| Résumé, génération | produire un texte court à partir d'un texte long, répondre à une question |

Cette formation se concentre sur les trois premières tâches, celles que l'on rencontre le plus souvent en entreprise, et termine par une introduction aux modèles de langage qui permettent les deux dernières.

## Pourquoi le texte est-il difficile pour une machine ?

Un tableau de nombres se prête directement au calcul. Un texte, non : c'est une suite de caractères dont le sens dépend de nombreux facteurs.

- **Variations de forme** : « Livraison », « livraison », « LIVRAISON » et « livraisons » désignent la même idée.
- **Ambiguïté** : « avocat » peut être un fruit ou un juriste ; seul le contexte tranche.
- **Négation et nuance** : « pas mal » est plutôt positif, « je ne recommande pas » est négatif malgré le mot « recommande ».
- **Fautes et abréviations** : « livraizon », « svp », « bjr » sont fréquents dans les messages réels.

> Tout le travail du NLP consiste à passer d'un texte à une **représentation numérique** (des vecteurs) qui conserve l'essentiel du sens, puis à appliquer des méthodes de calcul ou d'apprentissage automatique à ces vecteurs.

## La chaîne de traitement de la formation

| Étape | Rôle | Module |
|---|---|---|
| Normalisation | uniformiser la casse, les accents, la ponctuation | 1 |
| Tokenisation | découper le texte en unités (mots, ponctuation…) | 2 |
| Réduction du vocabulaire | mots vides, racinisation, n-grammes | 2 |
| Vectorisation | sac de mots, TF-IDF, similarité | 3 |
| Classification | apprendre à étiqueter des documents, évaluer | 4 |
| Représentations denses | plongements de mots, transformers | 5 |

## Le texte en Python : rappels utiles

En Python, un texte est une chaîne de caractères (`str`). Depuis Python 3, chaque caractère est un caractère **Unicode** : les accents, l'euro ou les émojis sont des caractères comme les autres.

```python
avis = "Livraison rapide, produit conforme. Je recommande !"

print(len(avis))                # nombre de caractères
print(avis.lower())             # tout en minuscules
print(avis.split())             # découpage sur les espaces
print("produit" in avis)        # recherche d'une sous-chaîne
print(avis.count("e"))          # nombre de « e »
```

```text
51
livraison rapide, produit conforme. je recommande !
['Livraison', 'rapide,', 'produit', 'conforme.', 'Je', 'recommande', '!']
True
5
```

Remarquez que `split()` laisse la ponctuation collée aux mots (`"rapide,"`, `"conforme."`) : c'est l'un des problèmes que la tokenisation résoudra au module 2.

## Caractères et octets

Quand un texte est enregistré dans un fichier ou envoyé sur le réseau, il est **encodé** en octets. L'encodage universel aujourd'hui est **UTF-8** : les lettres sans accent y occupent un octet, les lettres accentuées deux, certains symboles trois ou quatre.

```python
mot = "élève"
octets = mot.encode("utf-8")
print(len(mot), "caractères")
print(len(octets), "octets")
print(octets)
print(octets.decode("utf-8"))
print("€".encode("utf-8"))
```

```text
5 caractères
7 octets
b'\xc3\xa9l\xc3\xa8ve'
élève
b'\xe2\x82\xac'
```

Si un fichier est lu avec le mauvais encodage, on voit apparaître des caractères parasites comme « Ã© » à la place de « é ». Précisez donc toujours l'encodage à la lecture : `open("avis.txt", encoding="utf-8")`.

## Un premier aperçu : compter des mots

Même sans technique avancée, quelques lignes de Python donnent déjà une idée du contenu d'un ensemble de textes, que l'on appelle un **corpus**.

```python
from collections import Counter

corpus = [
    "livraison rapide et produit conforme",
    "produit cassé, livraison en retard",
    "service client rapide et efficace",
]
mots = " ".join(corpus).replace(",", "").split()
compte = Counter(mots)
print(compte.most_common(4))
print(len(compte), "mots différents sur", len(mots))
```

```text
[('livraison', 2), ('rapide', 2), ('et', 2), ('produit', 2)]
11 mots différents sur 15
```

`Counter` (module `collections`) compte les occurrences de chaque élément ; `most_common(k)` renvoie les `k` plus fréquents. Les mots « livraison », « produit », « rapide » et « et » ressortent : le premier est porteur de sens, le dernier beaucoup moins. Vous apprendrez à faire ce tri avec les **mots vides** (module 2).

## À retenir

- Le NLP transforme du texte en données exploitables : classification, extraction, recherche, traduction, génération.
- Le texte est difficile à traiter : variations de forme, ambiguïté, négation, fautes.
- La démarche générale : nettoyer, découper, **vectoriser**, puis calculer ou apprendre sur les vecteurs.
- En Python 3, une `str` est une suite de caractères Unicode ; lisez et écrivez vos fichiers en **UTF-8**.
- `Counter` donne en une ligne les mots les plus fréquents d'un corpus.

## Exercices

### Exercice 1 — Identifier la tâche

Pour chaque besoin, indiquez la tâche de NLP correspondante : (a) repérer automatiquement les numéros de commande dans des courriels ; (b) trier les avis en « positif » et « négatif » ; (c) proposer à un client l'article d'aide le plus proche de sa question ; (d) rédiger une réponse polie à partir de quelques mots-clés.

```solution-text
(a) Extraction d'information : on cherche des éléments précis dans le texte.
(b) Classification de documents (ici, analyse de sentiment à deux classes).
(c) Recherche d'information : on compare la question à des documents existants.
(d) Génération de texte : c'est le domaine des modèles de langage (module 5).
```

### Exercice 2 — Caractères et octets

Pour le mot `"Noël à Besançon"`, affichez le nombre de caractères, le nombre d'octets en UTF-8 et la différence entre les deux. Expliquez cette différence.

```solution-python
texte = "Noël à Besançon"
nb_car = len(texte)
nb_octets = len(texte.encode("utf-8"))
print(nb_car, nb_octets, nb_octets - nb_car)
```

```text
15 18 3
```

Les trois caractères accentués (« ë », « à », « ç ») occupent chacun deux octets en UTF-8 au lieu d'un : d'où trois octets de plus que de caractères.

### Exercice 3 — Les mots les plus fréquents

Avec la liste `messages = ["colis reçu, merci", "colis abîmé", "merci pour le suivi du colis"]`, affichez les deux mots les plus fréquents après avoir retiré les virgules.

```solution-python
from collections import Counter

messages = ["colis reçu, merci", "colis abîmé", "merci pour le suivi du colis"]
mots = " ".join(messages).replace(",", "").split()
print(Counter(mots).most_common(2))
```

```text
[('colis', 3), ('merci', 2)]
```
"""

M1_L2 = r"""
## Pourquoi normaliser ?

Pour un ordinateur, « Livraison », « livraison » et « LIVRAISON » sont trois chaînes différentes. Si l'on compte les mots sans précaution, un même mot sera éclaté en plusieurs entrées et les statistiques seront faussées. La **normalisation** consiste à ramener les variantes d'écriture d'un même mot à une forme unique.

```python
mots = ["Livraison", "livraison", "LIVRAISON", "livraison"]
print(len(set(mots)))
print(len({m.lower() for m in mots}))
```

```text
3
1
```

Avant normalisation, l'ensemble contient trois formes distinctes ; après passage en minuscules, une seule.

## La casse : `lower()` et `casefold()`

`lower()` met le texte en minuscules. `casefold()` va un peu plus loin : il est conçu pour **comparer** des chaînes sans tenir compte de la casse et applique quelques règles supplémentaires (la lettre allemande « ß » devient « ss », par exemple). Pour du français, les deux donnent presque toujours le même résultat.

```python
texte = "ÉTÉ Œuvre Straße"
print(texte.lower())
print(texte.casefold())
```

```text
été œuvre straße
été œuvre strasse
```

> Mettre en minuscules fait perdre une information : « Orange » (l'entreprise) et « orange » (le fruit) deviennent identiques. Pour la plupart des tâches de classification, ce n'est pas grave ; pour repérer des noms propres, il vaut mieux garder la casse.

## Les accents et la normalisation Unicode

Un même caractère accentué peut être stocké de deux façons en Unicode : en **un seul** point de code (« é ») ou en **deux** (« e » suivi d'un accent aigu combinant). Les deux s'affichent pareil mais ne sont pas égaux pour Python. Le module `unicodedata` permet d'harmoniser :

- la forme **NFC** (composée) regroupe lettre et accent en un seul caractère quand c'est possible ;
- la forme **NFD** (décomposée) sépare la lettre de ses accents.

```python
import unicodedata

compose = "café"
decompose = "cafe\u0301"          # « e » suivi de l'accent aigu combinant
print(compose, decompose, compose == decompose)
print(len(compose), len(decompose))
print(unicodedata.normalize("NFC", decompose) == compose)
```

```text
café café False
4 5
True
```

Les textes copiés depuis des sources différentes (pages web, PDF, systèmes macOS) mélangent parfois les deux formes. Appliquer `unicodedata.normalize("NFC", texte)` dès la lecture évite des doublons invisibles.

## Retirer les accents

Pour retirer les accents, on décompose le texte (NFD) puis on supprime les caractères dont la catégorie Unicode est `Mn` (*Mark, nonspacing*), c'est-à-dire les accents combinants.

```python
import unicodedata

def sans_accents(texte):
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")

for mot in ["élève", "Noël", "garçon", "œuf", "où"]:
    print(mot, "->", sans_accents(mot))
```

```text
élève -> eleve
Noël -> Noel
garçon -> garcon
œuf -> œuf
où -> ou
```

Le « ç » devient « c » (sa cédille est un caractère combinant), mais la ligature « œ » reste intacte : ce n'est pas une lettre accentuée, c'est une lettre à part entière. Retirer les accents aide à rapprocher « reçu » et « recu » (fréquent dans les messages tapés vite), mais confond « où » et « ou », « pâte » et « pate ».

## La ponctuation

Le module `string` fournit `string.punctuation`, mais cette constante ne contient que la ponctuation **ASCII** : elle oublie les guillemets français « », l'apostrophe typographique ’ ou les points de suspension …. Une expression régulière est plus robuste : `[^\w\s]` désigne tout caractère qui n'est ni une lettre/chiffre (`\w`, qui inclut les lettres accentuées en Python 3) ni un espace (`\s`).

```python
import re
import string

texte = "« Super ! » C’est arrivé… en 2 jours ; merci :)"
print(string.punctuation)
print(texte.translate(str.maketrans("", "", string.punctuation)))
print(re.sub(r"[^\w\s]", " ", texte))
```

```text
!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
« Super  » C’est arrivé… en 2 jours  merci
  Super     C est arrivé  en 2 jours   merci
```

La première méthode laisse passer « », ’ et … ; l'expression régulière les remplace tous par une espace. Remarquez aussi le smiley `:)` qui disparaît : dans des avis clients, c'est parfois un indice précieux de sentiment.

## Les espaces superflues

Après suppression de la ponctuation, il reste souvent des espaces multiples. L'astuce la plus simple : `" ".join(texte.split())`, car `split()` sans argument découpe sur n'importe quelle suite d'espaces, de tabulations ou de retours à la ligne.

## Une fonction de normalisation complète

On regroupe les étapes dans une fonction réutilisable. L'ordre compte : on harmonise d'abord l'Unicode, puis on traite la casse, les accents, la ponctuation et enfin les espaces.

```python
import re
import unicodedata

def normaliser(texte, garder_accents=True):
    texte = unicodedata.normalize("NFC", texte).lower()
    if not garder_accents:
        texte = unicodedata.normalize("NFD", texte)
        texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    texte = texte.replace("’", "'")                 # apostrophe typographique
    texte = re.sub(r"[^\w\s']", " ", texte)         # ponctuation (on garde l'apostrophe)
    return " ".join(texte.split())

avis = "  Reçu HIER, l’emballage était abîmé…   Très DÉÇU !!! "
print(repr(normaliser(avis)))
print(repr(normaliser(avis, garder_accents=False)))
```

```text
"reçu hier l'emballage était abîmé très déçu"
"recu hier l'emballage etait abime tres decu"
```

L'apostrophe est conservée volontairement : elle sera utile pour découper « l'emballage » en « l' » et « emballage » au module 2.

## Ce que l'on gagne, ce que l'on perd

| Opération | Gain | Perte possible |
|---|---|---|
| Minuscules | « Livraison » = « livraison » | noms propres (« Orange », « Apple ») |
| Retrait des accents | « reçu » = « recu » | « où » = « ou », « pâte » = « pate » |
| Retrait de la ponctuation | mots isolés proprement | « ! », « ? », smileys porteurs d'émotion |
| Retrait des chiffres | moins de bruit | prix, quantités, dates |

> Il n'existe pas de normalisation universelle. Choisissez les étapes en fonction de la tâche, et vérifiez toujours le résultat sur quelques exemples réels avant de traiter tout un corpus.

## À retenir

- Normaliser, c'est ramener les variantes d'écriture d'un mot à une forme unique.
- `lower()` suffit en général ; `casefold()` est fait pour les comparaisons insensibles à la casse.
- `unicodedata.normalize("NFC", …)` évite les doublons invisibles ; NFD + suppression des `Mn` retire les accents.
- `string.punctuation` ignore la ponctuation française ; préférez `re.sub(r"[^\w\s]", " ", texte)`.
- Chaque opération fait perdre une information : adaptez la normalisation à la tâche.

## Exercices

### Exercice 1 — Doublons cachés

La liste `villes = ["Besançon", "besancon", "BESANÇON", "Besanc\u0327on"]` contient la même ville écrite de quatre façons (la dernière avec une cédille combinante). Combien de valeurs distinctes obtenez-vous avec `lower()` seul ? Et en ajoutant le retrait des accents ?

```solution-python
import unicodedata

def sans_accents(texte):
    texte = unicodedata.normalize("NFD", texte)
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")

villes = ["Besançon", "besancon", "BESANÇON", "Besanc\u0327on"]
print(len({v.lower() for v in villes}))
print(len({sans_accents(v.lower()) for v in villes}))
```

```text
3
1
```

Avec `lower()` seul, la forme sans cédille et la forme décomposée restent distinctes de « besançon ». Le retrait des accents ramène les quatre écritures à « besancon ».

### Exercice 2 — Nettoyer des messages

Écrivez une fonction `nettoyer(texte)` qui met en minuscules, remplace toute ponctuation par une espace et supprime les espaces en trop. Testez-la sur `"Bonjour,,, ma commande n°4521 n'est PAS arrivée ?!"`.

```solution-python
import re

def nettoyer(texte):
    texte = texte.lower()
    texte = re.sub(r"[^\w\s]", " ", texte)
    return " ".join(texte.split())

print(nettoyer("Bonjour,,, ma commande n°4521 n'est PAS arrivée ?!"))
```

```text
bonjour ma commande n 4521 n est pas arrivée
```

Le symbole « ° » est traité comme une ponctuation, et l'apostrophe de « n'est » aussi : on obtient « n est ». C'est acceptable pour compter des mots, mais vous verrez au module 2 comment mieux gérer les élisions.

### Exercice 3 — Choisir sa normalisation

Vous devez détecter les messages clients qui contiennent un montant (par exemple « 49,90 € »). Quelles étapes de la fonction `normaliser` faut-il éviter ?

```solution-text
Il ne faut pas supprimer les chiffres, évidemment, ni la ponctuation avant l'extraction :
la virgule décimale et le symbole « € » font partie du motif recherché.
La bonne démarche est d'extraire d'abord les montants sur le texte brut
(avec une expression régulière, voir la leçon suivante), puis de normaliser le reste du texte.
```
"""

M1_L3 = r"""
## Des motifs plutôt que des mots exacts

Chercher le mot « commande » dans un texte est facile avec `in`. Mais comment trouver **tous les numéros de commande**, toutes les adresses électroniques ou tous les prix, quelle que soit leur valeur ? Il faut décrire un **motif**. C'est le rôle des **expressions régulières** (*regular expressions*, souvent abrégées *regex*), disponibles en Python dans le module `re`.

| Élément | Signification | Exemple de correspondance |
|---|---|---|
| `\d` | un chiffre | `7` |
| `\w` | une lettre (accents compris), un chiffre ou `_` | `é`, `a`, `3` |
| `\s` | un espace, une tabulation, un retour à la ligne | ` ` |
| `.` | n'importe quel caractère (sauf retour à la ligne) | `x` |
| `[abc]` | un caractère parmi ceux listés | `b` |
| `[^abc]` | un caractère sauf ceux listés | `z` |
| `+`, `*`, `?` | 1 ou plus, 0 ou plus, 0 ou 1 | `\d+` → `4521` |
| `{n}`, `{n,m}` | exactement n, entre n et m | `\d{5}` → `75011` |
| `\b` | une frontière de mot | |
| `( … )` | un groupe à capturer | |

> Écrivez toujours vos motifs dans des **chaînes brutes** `r"…"` : sans le préfixe `r`, Python interpréterait certaines barres obliques inverses avant même que `re` ne les voie.

## Trouver toutes les occurrences : `re.findall`

`re.findall(motif, texte)` renvoie la liste de toutes les correspondances.

```python
import re

message = "Bonjour, ma commande CMD-4521 est arrivée, mais pas la CMD-4533. Merci !"
print(re.findall(r"CMD-\d+", message))
print(re.findall(r"CMD-(\d+)", message))      # avec un groupe : seule la partie capturée
print(re.findall(r"\b\w{7,}\b", message))     # les mots d'au moins 7 caractères
```

```text
['CMD-4521', 'CMD-4533']
['4521', '4533']
['Bonjour', 'commande', 'arrivée']
```

Quand le motif contient un groupe entre parenthèses, `findall` ne renvoie que le contenu du groupe : pratique pour récupérer directement les numéros.

## Extraire des informations structurées

Les messages clients contiennent souvent des informations utiles : adresses électroniques, prix, dates. Voici trois motifs simples, suffisants pour des textes courants (des motifs « parfaits » pour les adresses électroniques existent mais sont très longs).

```python
import re

texte = (
    "Commande du 12/03/2026 : 2 articles à 19,90 € et 1 à 5 €. "
    "Contact : lea.martin@exemple.fr ou support@exemple.fr. Livraison prévue le 15/03/2026."
)
emails = re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", texte)
prix = re.findall(r"\d+(?:,\d{2})? €", texte)
dates = re.findall(r"\b(\d{2})/(\d{2})/(\d{4})\b", texte)
print(emails)
print(prix)
print(dates)
```

```text
['lea.martin@exemple.fr', 'support@exemple.fr']
['19,90 €', '5 €']
[('12', '03', '2026'), ('15', '03', '2026')]
```

Deux remarques sur ces motifs :

- `(?:…)` est un groupe **non capturant** : il regroupe `,\d{2}` pour le rendre facultatif avec `?`, sans modifier ce que renvoie `findall`.
- Avec plusieurs groupes capturants, `findall` renvoie des **tuples** : ici (jour, mois, année), prêts à être convertis en nombres.

## Remplacer : `re.sub` et l'anonymisation

`re.sub(motif, remplacement, texte)` remplace chaque correspondance. Un usage très courant en NLP est l'**anonymisation** : avant d'analyser ou de partager des messages, on masque les données personnelles (adresses, numéros de téléphone).

```python
import re

message = "Rappelez-moi au 06 12 34 56 78 ou écrivez à karim.haddad@exemple.fr, merci."
masque = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "<EMAIL>", message)
masque = re.sub(r"\b0\d(?:[ .]?\d{2}){4}\b", "<TEL>", masque)
print(masque)
```

```text
Rappelez-moi au <TEL> ou écrivez à <EMAIL>, merci.
```

Le motif du téléphone décrit un numéro français à dix chiffres commençant par 0, avec des groupes de deux chiffres éventuellement séparés par une espace ou un point. Remplacer par une étiquette (`<EMAIL>`, `<TEL>`) plutôt que supprimer garde l'information « il y avait un e-mail ici », parfois utile pour un modèle.

> Masquer des données personnelles est une bonne pratique, mais un motif simple ne garantit pas une anonymisation complète (noms, adresses postales…). Vérifiez toujours sur un échantillon.

## Découper : `re.split` et les phrases

`re.split` découpe un texte selon un motif. Pour séparer des phrases, on coupe après `.`, `!` ou `?` suivis d'espaces :

```python
import re

texte = "Colis reçu ce matin. Il était abîmé ! Pouvez-vous m'aider ? Merci."
phrases = re.split(r"(?<=[.!?])\s+", texte)
for p in phrases:
    print("-", p)
```

```text
- Colis reçu ce matin.
- Il était abîmé !
- Pouvez-vous m'aider ?
- Merci.
```

`(?<=[.!?])` est une **assertion arrière** (*lookbehind*) : elle exige que la position soit précédée d'un signe de fin de phrase, sans le consommer ; le signe reste donc attaché à sa phrase. Ce découpage naïf se trompe sur les abréviations (« M. Dupont », « etc. ») : les bibliothèques spécialisées utilisent des règles ou des modèles plus fins.

## Options et compilation

- `re.IGNORECASE` (ou `re.I`) rend la recherche insensible à la casse.
- `re.compile(motif)` prépare un motif une fois pour toutes, utile quand on l'applique à des milliers de textes.

```python
import re

remboursement = re.compile(r"\brembours\w*", re.IGNORECASE)
messages = [
    "Je souhaite être REMBOURSÉ rapidement.",
    "Remboursement toujours pas reçu.",
    "Merci pour la livraison rapide.",
]
for m in messages:
    print(bool(remboursement.search(m)), remboursement.findall(m))
```

```text
True ['REMBOURSÉ']
True ['Remboursement']
False []
```

`search` renvoie la première correspondance (ou `None`), ce qui permet de **filtrer** des messages. Le motif `rembours\w*` attrape « remboursé », « remboursement », « rembourser »… : c'est une forme rudimentaire du regroupement de mots de la même famille, que vous approfondirez avec la racinisation.

## À retenir

- Une expression régulière décrit un **motif** ; le module `re` permet de chercher, extraire, remplacer et découper.
- `findall` renvoie toutes les correspondances (ou le contenu des groupes) ; `search` la première ; `sub` remplace ; `split` découpe.
- Écrivez les motifs en chaînes brutes `r"…"` ; `(?:…)` regroupe sans capturer.
- Extrayez les informations structurées (prix, dates, e-mails) **avant** de normaliser le texte.
- Masquer les données personnelles par des étiquettes est une bonne pratique, à vérifier sur échantillon.

## Exercices

### Exercice 1 — Codes postaux

Extrayez les codes postaux (cinq chiffres isolés) du texte `"Livraison au 12 rue des Lilas, 69003 Lyon, puis 13001 Marseille. Tél 0612345678."`.

```solution-python
import re

texte = "Livraison au 12 rue des Lilas, 69003 Lyon, puis 13001 Marseille. Tél 0612345678."
print(re.findall(r"\b\d{5}\b", texte))
```

```text
['69003', '13001']
```

Les frontières de mot `\b` empêchent de capturer cinq chiffres au milieu du numéro de téléphone.

### Exercice 2 — Hashtags et mentions

Dans `"Merci @SMK_Academy pour la formation #NLP #Python ! Bravo @lea_m"`, extrayez séparément les hashtags (sans le `#`) et les mentions (sans le `@`).

```solution-python
import re

texte = "Merci @SMK_Academy pour la formation #NLP #Python ! Bravo @lea_m"
print(re.findall(r"#(\w+)", texte))
print(re.findall(r"@(\w+)", texte))
```

```text
['NLP', 'Python']
['SMK_Academy', 'lea_m']
```

### Exercice 3 — Masquer les numéros de commande

Remplacez chaque numéro de commande de la forme `CMD-` suivie de chiffres par `CMD-XXXX` dans `"Les commandes CMD-4521 et CMD-98 sont en retard."`.

```solution-python
import re

texte = "Les commandes CMD-4521 et CMD-98 sont en retard."
print(re.sub(r"CMD-\d+", "CMD-XXXX", texte))
```

```text
Les commandes CMD-XXXX et CMD-XXXX sont en retard.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Tokens et vocabulaire
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Qu'est-ce qu'un token ?

La **tokenisation** découpe un texte en unités élémentaires appelées **tokens** (on parle aussi d'**unités lexicales** ou de *jetons*). Le plus souvent, un token est un mot, mais ce peut être un signe de ponctuation, un nombre, un émoji, ou un morceau de mot (vous verrez les **sous-mots** au module 5). Toutes les étapes suivantes (comptage, vectorisation, classification) travaillent sur ces tokens : un mauvais découpage se répercute partout.

## Le découpage naïf et ses limites

```python
texte = "L'emballage était abîmé, mais le service client a répondu aujourd'hui."
print(texte.split())
```

```text
["L'emballage", 'était', 'abîmé,', 'mais', 'le', 'service', 'client', 'a', 'répondu', "aujourd'hui."]
```

Avec `split()`, la ponctuation reste collée (`"abîmé,"`, `"aujourd'hui."`) et l'élision (`"L'emballage"`) forme un seul token. Le mot « emballage » ne serait donc jamais compté comme tel.

## Tokeniser avec une expression régulière

La solution la plus courante est de **chercher les mots** plutôt que de couper sur les espaces : `re.findall(r"\w+", texte)` renvoie toutes les suites de caractères de mot.

```python
import re

texte = "L'emballage était abîmé, mais le service client a répondu aujourd'hui."
print(re.findall(r"\w+", texte.lower()))
```

```text
['l', 'emballage', 'était', 'abîmé', 'mais', 'le', 'service', 'client', 'a', 'répondu', 'aujourd', 'hui']
```

C'est bien mieux, mais deux défauts apparaissent : « l » est séparé de son apostrophe (on ne sait plus qu'il s'agissait d'une élision), et « aujourd'hui » est coupé en deux.

## Un tokeniseur adapté au français

Le français utilise beaucoup l'**élision** (l', d', j', qu', n', c', s'…) et les **mots composés** à trait d'union (porte-monnaie, peut-être). On peut écrire un motif qui en tient compte : on garde d'abord les quelques mots qui contiennent une apostrophe interne, puis les élisions avec leur apostrophe, puis les mots avec traits d'union éventuels.

```python
import re

MOTIF = re.compile(r"aujourd'hui|\w+'|\w+(?:-\w+)*")

def tokeniser(texte):
    texte = texte.lower().replace("’", "'")
    return MOTIF.findall(texte)

print(tokeniser("L'emballage était abîmé, mais le service client a répondu aujourd'hui."))
print(tokeniser("Qu’en est-il du porte-monnaie ? J'attends peut-être trop."))
```

```text
["l'", 'emballage', 'était', 'abîmé', 'mais', 'le', 'service', 'client', 'a', 'répondu', "aujourd'hui"]
["qu'", 'en', 'est-il', 'du', 'porte-monnaie', "j'", 'attends', 'peut-être', 'trop']
```

L'ordre des alternatives compte : `re` essaie la première, puis la deuxième, etc. C'est pour cela qu'« aujourd'hui » est placé en tête. Remarquez « est-il » conservé comme un seul token : c'est un compromis acceptable, la perfection n'existe pas en tokenisation.

> Ne cherchez pas le tokeniseur parfait : cherchez un tokeniseur **cohérent**, appliqué de la même façon aux données d'entraînement et aux nouveaux textes.

## Vocabulaire et fréquences

Une fois les tokens obtenus, on peut construire le **vocabulaire** du corpus (l'ensemble des tokens distincts, appelés **types**) et compter leurs occurrences.

```python
import re
from collections import Counter

corpus = [
    "Livraison rapide, produit conforme, je recommande.",
    "Produit cassé à la livraison, je suis déçu.",
    "Le service client a été rapide et le produit est conforme.",
    "Livraison en retard mais produit de bonne qualité.",
    "Je recommande ce vendeur, livraison rapide et soignée.",
]
tokens = [t for doc in corpus for t in re.findall(r"\w+", doc.lower())]
frequences = Counter(tokens)
print(len(tokens), "tokens,", len(frequences), "types")
print(frequences.most_common(6))
hapax = [m for m, n in frequences.items() if n == 1]
print(len(hapax), "mots n'apparaissent qu'une fois, par exemple", hapax[:4])
```

```text
41 tokens, 27 types
[('livraison', 4), ('produit', 4), ('rapide', 3), ('je', 3), ('conforme', 2), ('recommande', 2)]
19 mots n'apparaissent qu'une fois, par exemple ['cassé', 'à', 'la', 'suis']
```

Deux observations, vraies pour pratiquement tous les corpus :

1. **Quelques mots sont très fréquents** (ici « livraison », « produit »), mais dans un corpus plus grand ce sont surtout les petits mots grammaticaux (« le », « de », « et ») qui dominent. C'est un phénomène bien connu en linguistique, souvent décrit par la **loi de Zipf** : la fréquence d'un mot décroît à peu près comme l'inverse de son rang.
2. **Beaucoup de mots n'apparaissent qu'une fois** : on les appelle des **hapax**. Ils sont trop rares pour qu'un modèle en tire des conclusions fiables.

## Les tokens dans leur document

Pour la suite, on garde en général une **liste de tokens par document**, et non un seul grand sac. On peut ainsi savoir dans combien de documents un mot apparaît (sa **fréquence documentaire**), une notion centrale de TF-IDF au module 3.

```python
import re
from collections import Counter

corpus = [
    "Livraison rapide, produit conforme, je recommande.",
    "Produit cassé à la livraison, je suis déçu.",
    "Le service client a été rapide et le produit est conforme.",
]
docs = [re.findall(r"\w+", d.lower()) for d in corpus]
freq_doc = Counter(m for doc in docs for m in set(doc))
for mot in ["produit", "livraison", "rapide", "cassé"]:
    print(f"{mot:10} présent dans {freq_doc[mot]} document(s) sur {len(docs)}")
```

```text
produit    présent dans 3 document(s) sur 3
livraison  présent dans 2 document(s) sur 3
rapide     présent dans 2 document(s) sur 3
cassé      présent dans 1 document(s) sur 3
```

L'astuce `set(doc)` compte chaque mot **une seule fois par document**, quelle que soit sa répétition.

## À retenir

- Un **token** est une unité de texte (mot, ponctuation, nombre…) ; la tokenisation conditionne toute la suite.
- `split()` laisse la ponctuation collée ; `re.findall(r"\w+", …)` est un bon point de départ.
- Le français demande d'adapter le motif : élisions (l', qu'…), traits d'union, cas particuliers comme « aujourd'hui ».
- Le **vocabulaire** est l'ensemble des types ; quelques mots sont très fréquents, beaucoup sont des **hapax**.
- La fréquence documentaire compte le nombre de documents contenant un mot (`set` par document).

## Exercices

### Exercice 1 — Comparer deux tokeniseurs

Pour la phrase `"C'est l'avis d'une cliente : très bon rapport qualité-prix !"`, affichez les tokens obtenus avec `split()` puis avec `re.findall(r"\w+(?:-\w+)*", …)` après passage en minuscules. Combien de tokens chaque méthode produit-elle ?

```solution-python
import re

phrase = "C'est l'avis d'une cliente : très bon rapport qualité-prix !"
a = phrase.lower().split()
b = re.findall(r"\w+(?:-\w+)*", phrase.lower())
print(len(a), a)
print(len(b), b)
```

```text
10 ["c'est", "l'avis", "d'une", 'cliente', ':', 'très', 'bon', 'rapport', 'qualité-prix', '!']
11 ['c', 'est', 'l', 'avis', 'd', 'une', 'cliente', 'très', 'bon', 'rapport', 'qualité-prix']
```

`split()` garde « : » et « ! » comme tokens et colle les élisions ; le motif sépare les élisions (au prix de tokens d'une lettre comme « c », « l », « d ») et conserve « qualité-prix » d'un seul tenant.

### Exercice 2 — Mots les plus longs

Avec la fonction `tokeniser` de la leçon, trouvez les trois tokens les plus longs du texte `"Remboursement demandé : l'appareil était défectueux dès l'installation."`.

```solution-python
import re

MOTIF = re.compile(r"aujourd'hui|\w+'|\w+(?:-\w+)*")

def tokeniser(texte):
    return MOTIF.findall(texte.lower().replace("’", "'"))

tokens = tokeniser("Remboursement demandé : l'appareil était défectueux dès l'installation.")
print(tokens)
print(sorted(tokens, key=len, reverse=True)[:3])
```

```text
['remboursement', 'demandé', "l'", 'appareil', 'était', 'défectueux', 'dès', "l'", 'installation']
['remboursement', 'installation', 'défectueux']
```

### Exercice 3 — Fréquence documentaire

Avec `docs = ["colis reçu", "colis abîmé colis perdu", "merci"]`, calculez pour chaque mot le nombre de documents qui le contiennent. Que vaut-il pour « colis » ? Et son nombre total d'occurrences ?

```solution-python
from collections import Counter

docs = ["colis reçu", "colis abîmé colis perdu", "merci"]
tokens = [d.split() for d in docs]
freq_doc = Counter(m for doc in tokens for m in set(doc))
occurrences = Counter(m for doc in tokens for m in doc)
print(freq_doc["colis"], occurrences["colis"])
```

```text
2 3
```

« colis » apparaît dans 2 documents, mais 3 fois au total, car il est répété dans le deuxième.
"""

M2_L2 = r"""
## Les mots vides

Dans tout corpus, les mots les plus fréquents sont des mots grammaticaux : articles, prépositions, pronoms, conjonctions (« le », « de », « et », « je »…). On les appelle **mots vides** (*stop words*). Ils structurent la phrase mais disent peu de choses sur le **sujet** d'un document. Les retirer réduit la taille du vocabulaire et fait ressortir les mots porteurs de sens.

```python
import re
from collections import Counter

MOTS_VIDES = {"le", "la", "les", "l", "un", "une", "des", "de", "du", "d", "et", "à", "a",
              "en", "je", "j", "il", "elle", "est", "été", "ce", "mais", "pour", "très",
              "au", "suis", "qui", "que", "qu"}

corpus = [
    "Le colis est arrivé en retard et la boîte était abîmée.",
    "Je suis très satisfait de la qualité, je recommande.",
    "Le service client a été très rapide pour le remboursement.",
    "La livraison a été rapide et le produit est de bonne qualité.",
]
tokens = [t for d in corpus for t in re.findall(r"\w+", d.lower())]
utiles = [t for t in tokens if t not in MOTS_VIDES]
print(Counter(tokens).most_common(5))
print(Counter(utiles).most_common(5))
print(len(set(tokens)), "->", len(set(utiles)), "types")
```

```text
[('le', 4), ('la', 3), ('est', 2), ('et', 2), ('je', 2)]
[('qualité', 2), ('rapide', 2), ('colis', 1), ('arrivé', 1), ('retard', 1)]
28 -> 16 types
```

Après filtrage, les mots les plus fréquents (« rapide », « qualité »…) décrivent réellement le contenu des avis.

> Utilisez un **ensemble** (`set`) pour la liste de mots vides : le test `t not in MOTS_VIDES` est alors quasi instantané, quelle que soit la taille de la liste.

## Attention à la négation

Une liste de mots vides n'est **jamais neutre**. Beaucoup de listes toutes faites pour le français contiennent « ne », « pas » ou « sans ». Pour une recherche par thème, c'est sans conséquence ; pour l'**analyse de sentiment**, c'est une catastrophe :

```python
import re

MOTS_VIDES = {"je", "ne", "pas", "le", "la", "ce", "est", "plus"}

for avis in ["Je recommande ce vendeur", "Je ne recommande pas ce vendeur"]:
    tokens = [t for t in re.findall(r"\w+", avis.lower()) if t not in MOTS_VIDES]
    print(avis, "->", tokens)
```

```text
Je recommande ce vendeur -> ['recommande', 'vendeur']
Je ne recommande pas ce vendeur -> ['recommande', 'vendeur']
```

Les deux avis, de sens opposés, deviennent identiques. Pour une tâche de sentiment, retirez « ne », « pas », « jamais », « plus », « sans » de votre liste, ou ne filtrez pas du tout.

## Les listes de mots vides dans les bibliothèques

Des listes de mots vides pour le français existent dans plusieurs bibliothèques (NLTK, spaCy…), mais elles diffèrent entre elles et doivent souvent être téléchargées. Dans scikit-learn, le paramètre `stop_words="english"` des vectoriseurs ne fournit qu'une liste **anglaise** ; pour le français, on passe sa propre liste : `CountVectorizer(stop_words=liste)`. Dans cette formation, nous écrivons nos listes nous-mêmes, ce qui a l'avantage de rendre chaque choix explicite.

## Racinisation : regrouper les familles de mots

« livraison », « livraisons », « livré », « livrée », « livrer » expriment la même idée. La **racinisation** (*stemming*) coupe la fin des mots selon des règles pour obtenir une **racine** commune (*stem*). La racine n'est pas forcément un vrai mot : c'est seulement une clé de regroupement.

Voici un raciniseur volontairement simple : il retire le plus long suffixe connu, à condition de laisser au moins trois lettres.

```python
SUFFIXES = sorted(["issements", "issement", "ements", "ement", "ations", "ation", "aisons",
                   "aison", "euses", "euse", "eurs", "eur", "ables", "able", "ités", "ité",
                   "ées", "ée", "és", "é", "er", "ez", "es", "e", "s"], key=len, reverse=True)

def raciner(mot):
    for suffixe in SUFFIXES:
        if mot.endswith(suffixe) and len(mot) - len(suffixe) >= 3:
            return mot[: -len(suffixe)]
    return mot

for mot in ["livraison", "livraisons", "livré", "livrée", "livrer",
            "rapide", "rapidement", "remboursement", "rembourser", "remboursé"]:
    print(f"{mot:14} -> {raciner(mot)}")
```

```text
livraison      -> livr
livraisons     -> livr
livré          -> livr
livrée         -> livr
livrer         -> livr
rapide         -> rapid
rapidement     -> rapid
remboursement  -> rembours
rembourser     -> rembours
remboursé      -> rembours
```

Le regroupement fonctionne bien pour « remboursement / rembourser / remboursé » et pour les formes de « livrer », mais « livraison » donne « livr » comme « livré » seulement parce que le suffixe « aison » figure dans la liste : chaque règle doit être pensée.

## Les deux erreurs de la racinisation

Un raciniseur peut se tromper de deux façons :

- **sur-racinisation** : deux mots de sens différents reçoivent la même racine ;
- **sous-racinisation** : deux mots de la même famille reçoivent des racines différentes.

```python
SUFFIXES = sorted(["issements", "issement", "ements", "ement", "ations", "ation", "aisons",
                   "aison", "euses", "euse", "eurs", "eur", "ables", "able", "ités", "ité",
                   "ées", "ée", "és", "é", "er", "ez", "es", "e", "s"], key=len, reverse=True)

def raciner(mot):
    for suffixe in SUFFIXES:
        if mot.endswith(suffixe) and len(mot) - len(suffixe) >= 3:
            return mot[: -len(suffixe)]
    return mot

print("sur-racinisation :", raciner("marche"), raciner("marché"), raciner("marcher"))
print("sous-racinisation :", raciner("cheval"), raciner("chevaux"))
print("verbe irrégulier :", raciner("aller"), raciner("vais"), raciner("irai"))
```

```text
sur-racinisation : march march march
sous-racinisation : cheval chevaux
verbe irrégulier : all vai irai
```

« marche » (le nom), « marché » (le lieu de commerce) et « marcher » sont confondus ; à l'inverse « cheval » et « chevaux », ou les formes du verbe « aller », restent séparés. Des algorithmes beaucoup plus complets existent, comme le raciniseur **Snowball** pour le français (disponible par exemple dans la bibliothèque NLTK), mais aucun n'évite totalement ces deux erreurs.

## Lemmatisation : retrouver la forme du dictionnaire

La **lemmatisation** ramène chaque mot à son **lemme**, c'est-à-dire sa forme de dictionnaire : l'infinitif pour un verbe, le masculin singulier pour un adjectif, le singulier pour un nom. « vais », « irai », « allions » deviennent « aller » ; « chevaux » devient « cheval ». Pour cela, il faut un **dictionnaire** des formes et, souvent, une analyse grammaticale de la phrase (« marche » est-il un nom ou un verbe ?).

Le principe, sur un dictionnaire minuscule :

```python
LEMMES = {"vais": "aller", "irai": "aller", "allions": "aller", "chevaux": "cheval",
          "livrée": "livrer", "livrés": "livrer", "satisfaite": "satisfait", "yeux": "œil"}

def lemmatiser(tokens):
    return [LEMMES.get(t, t) for t in tokens]

print(lemmatiser(["je", "vais", "voir", "les", "chevaux"]))
print(lemmatiser(["commandes", "livrés", "cliente", "satisfaite"]))
```

```text
['je', 'aller', 'voir', 'les', 'cheval']
['commandes', 'livrer', 'cliente', 'satisfait']
```

Les mots absents du dictionnaire (« commandes ») restent tels quels. Les vrais lemmatiseurs, comme ceux de spaCy, s'appuient sur de grands dictionnaires et des modèles entraînés, à télécharger séparément ; ils ne sont pas utilisés dans cette formation, qui fonctionne sans téléchargement.

| | Racinisation | Lemmatisation |
|---|---|---|
| Résultat | une racine (« rembours ») | un mot du dictionnaire (« rembourser ») |
| Méthode | règles de suppression de suffixes | dictionnaire + analyse grammaticale |
| Vitesse | très rapide | plus lente |
| Formes irrégulières | mal gérées | bien gérées |

> Sur de petits corpus, racinisation et lemmatisation réduisent le nombre de mots rares et aident souvent les modèles simples. Avec beaucoup de données ou des modèles récents (module 5), elles deviennent moins utiles, voire nuisibles. Comme toujours : mesurez.

## À retenir

- Les **mots vides** sont des mots très fréquents et peu informatifs ; on les stocke dans un `set`.
- Une liste de mots vides doit être adaptée à la tâche : ne supprimez jamais la **négation** pour l'analyse de sentiment.
- La **racinisation** coupe les suffixes par règles : rapide, mais sujette à la sur- et à la sous-racinisation.
- La **lemmatisation** ramène au mot du dictionnaire, gère les formes irrégulières mais demande des ressources.
- Ces réductions de vocabulaire sont des options à évaluer, pas des étapes obligatoires.

## Exercices

### Exercice 1 — Filtrer les mots vides

Avec la liste `MOTS_VIDES = {"le", "la", "de", "et", "je", "en", "un", "une", "a", "été"}`, filtrez les tokens de `"Le colis a été livré en avance et je suis ravi de la qualité"`. Combien de tokens restent-ils ?

```solution-python
import re

MOTS_VIDES = {"le", "la", "de", "et", "je", "en", "un", "une", "a", "été"}
texte = "Le colis a été livré en avance et je suis ravi de la qualité"
tokens = [t for t in re.findall(r"\w+", texte.lower()) if t not in MOTS_VIDES]
print(len(tokens), tokens)
```

```text
6 ['colis', 'livré', 'avance', 'suis', 'ravi', 'qualité']
```

### Exercice 2 — Mesurer l'effet de la racinisation

Avec la fonction `raciner` de la leçon, comptez le nombre de types distincts dans la liste `["remboursement", "remboursé", "rembourser", "livraison", "livrer", "livrée", "client", "clients", "cliente"]` avant et après racinisation.

```solution-python
SUFFIXES = sorted(["issements", "issement", "ements", "ement", "ations", "ation", "aisons",
                   "aison", "euses", "euse", "eurs", "eur", "ables", "able", "ités", "ité",
                   "ées", "ée", "és", "é", "er", "ez", "es", "e", "s"], key=len, reverse=True)

def raciner(mot):
    for suffixe in SUFFIXES:
        if mot.endswith(suffixe) and len(mot) - len(suffixe) >= 3:
            return mot[: -len(suffixe)]
    return mot

mots = ["remboursement", "remboursé", "rembourser", "livraison", "livrer", "livrée",
        "client", "clients", "cliente"]
racines = [raciner(m) for m in mots]
print(len(set(mots)), "->", len(set(racines)), sorted(set(racines)))
```

```text
9 -> 3 ['client', 'livr', 'rembours']
```

Les neuf formes se ramènent à trois racines : une par famille de mots.

### Exercice 3 — Racinisation ou lemmatisation ?

Un moteur de recherche interne doit retrouver « je suis allé » quand on tape « aller ». Quelle technique choisir, et pourquoi ?

```solution-text
La lemmatisation : « allé », « vais », « irai » sont des formes irrégulières du verbe « aller ».
Aucune règle de suppression de suffixes ne relie « vais » ou « irai » à « aller » ;
seul un dictionnaire de formes (et donc un lemmatiseur) le permet.
```
"""

M2_L3 = r"""
## Au-delà des mots isolés

Les mots isolés perdent l'information d'**ordre** et de **voisinage**. « pas bon » et « bon » contiennent tous deux le mot « bon », « service client » désigne une notion précise que « service » et « client » séparés n'expriment qu'imparfaitement. Les **n-grammes** répondent à ce problème : un n-gramme est une suite de *n* tokens consécutifs.

| n | Nom | Exemples tirés de « le service client est très réactif » |
|---|---|---|
| 1 | unigramme | « service », « client », « réactif » |
| 2 | bigramme | « service client », « très réactif » |
| 3 | trigramme | « le service client », « est très réactif » |

## Calculer des n-grammes en Python

L'idiome classique utilise `zip` sur des décalages de la liste de tokens : `zip(tokens, tokens[1:])` associe chaque token à son suivant.

```python
tokens = "le service client est très réactif".split()

bigrammes = list(zip(tokens, tokens[1:]))
print(bigrammes)

def ngrammes(tokens, n):
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]

print(ngrammes(tokens, 2))
print(ngrammes(tokens, 3))
print(len(tokens), "tokens ->", len(ngrammes(tokens, 3)), "trigrammes")
```

```text
[('le', 'service'), ('service', 'client'), ('client', 'est'), ('est', 'très'), ('très', 'réactif')]
['le service', 'service client', 'client est', 'est très', 'très réactif']
['le service client', 'service client est', 'client est très', 'est très réactif']
6 tokens -> 4 trigrammes
```

Un texte de *T* tokens contient *T − n + 1* n-grammes. La fonction `ngrammes` renvoie des chaînes, plus faciles à compter et à afficher que des tuples.

## Capturer la négation et les expressions

Les bigrammes distinguent des avis que les unigrammes confondent.

```python
from collections import Counter

def ngrammes(tokens, n):
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]

avis = ["pas bon du tout", "très bon produit", "service client pas réactif",
        "service client très réactif", "pas réactif et pas bon"]
bigrammes = Counter(b for a in avis for b in ngrammes(a.split(), 2))
print(bigrammes.most_common(4))
print("bon :", sum(a.split().count("bon") for a in avis), "fois en unigramme")
```

```text
[('pas bon', 2), ('service client', 2), ('pas réactif', 2), ('bon du', 1)]
bon : 3 fois en unigramme
```

Le mot « bon » apparaît trois fois, dont deux fois précédé de « pas » : seul le bigramme révèle que la majorité de ces occurrences sont négatives. Le bigramme fréquent « service client » montre aussi comment les n-grammes repèrent les **expressions figées** (on parle de **collocations**).

## Le prix des n-grammes : l'explosion du vocabulaire

Chaque nouvelle valeur de *n* ajoute beaucoup de types, presque tous rares.

```python
import re
from collections import Counter

corpus = [
    "La livraison a été rapide et le produit est conforme à la description.",
    "Le produit est arrivé cassé, la livraison a pris trop de temps.",
    "Service client rapide et efficace, le produit est de bonne qualité.",
    "Je recommande ce vendeur, la livraison a été très rapide.",
]

def ngrammes(tokens, n):
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]

docs = [re.findall(r"\w+", d.lower()) for d in corpus]
for n in (1, 2, 3):
    compte = Counter(g for d in docs for g in ngrammes(d, n))
    rares = sum(1 for c in compte.values() if c == 1)
    print(f"n={n} : {len(compte):3d} types, dont {rares:3d} vus une seule fois")
```

```text
n=1 :  28 types, dont  18 vus une seule fois
n=2 :  32 types, dont  26 vus une seule fois
n=3 :  33 types, dont  30 vus une seule fois
```

Plus *n* grandit, plus la proportion de n-grammes vus une seule fois augmente : le modèle dispose de nombreuses colonnes, mais de peu d'exemples pour chacune. En pratique, on combine souvent **unigrammes et bigrammes**, et on écarte les n-grammes trop rares (paramètre `min_df` au module 3).

## Les n-grammes de caractères

On peut aussi découper en **n-grammes de caractères**. « livraison » en trigrammes de caractères donne « liv », « ivr », « vra »… Deux mots qui partagent beaucoup de trigrammes de caractères se ressemblent, même avec une faute de frappe.

```python
def ngrammes_car(mot, n=3):
    mot = f" {mot} "                  # espaces pour marquer le début et la fin du mot
    return {mot[i:i + n] for i in range(len(mot) - n + 1)}

def ressemblance(a, b):
    ga, gb = ngrammes_car(a), ngrammes_car(b)
    return len(ga & gb) / len(ga | gb)   # indice de Jaccard

print(sorted(ngrammes_car("colis")))
for a, b in [("livraison", "livraizon"), ("livraison", "livrer"), ("livraison", "remboursement")]:
    print(f"{a} / {b} : {ressemblance(a, b):.2f}")
```

```text
[' co', 'col', 'is ', 'lis', 'oli']
livraison / livraizon : 0.50
livraison / livrer : 0.25
livraison / remboursement : 0.00
```

L'**indice de Jaccard** mesure la part de n-grammes communs entre deux ensembles (taille de l'intersection divisée par celle de l'union). La faute « livraizon » partage la moitié de ses trigrammes avec « livraison », « livrer » en partage une partie, et « remboursement » aucun : les n-grammes de caractères donnent une forme de racinisation automatique, robuste aux fautes. scikit-learn les propose avec `analyzer="char_wb"` (module 3).

## Choisir sa représentation

| Unités | Atouts | Limites |
|---|---|---|
| Unigrammes de mots | simples, peu nombreux | perdent l'ordre et la négation |
| Uni + bigrammes | captent « pas bon », « service client » | vocabulaire bien plus grand |
| Trigrammes et plus | expressions longues | très rares, beaucoup de bruit |
| N-grammes de caractères | robustes aux fautes et aux variantes | nombreux, moins lisibles |

## À retenir

- Un **n-gramme** est une suite de *n* tokens consécutifs ; un texte de *T* tokens en contient *T − n + 1*.
- `zip(tokens, tokens[1:])` ou un découpage par tranches produisent les bigrammes.
- Les bigrammes captent la **négation** (« pas bon ») et les **collocations** (« service client »).
- Plus *n* augmente, plus le vocabulaire explose et plus les n-grammes sont rares.
- Les n-grammes de **caractères** rapprochent les mots d'une même famille et résistent aux fautes de frappe.

## Exercices

### Exercice 1 — Bigrammes d'une phrase

Affichez les bigrammes de `"je ne recommande pas ce vendeur"`. Lequel porte la négation du verbe ?

```solution-python
def ngrammes(tokens, n):
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]

print(ngrammes("je ne recommande pas ce vendeur".split(), 2))
```

```text
['je ne', 'ne recommande', 'recommande pas', 'pas ce', 'ce vendeur']
```

Les bigrammes « ne recommande » et « recommande pas » portent tous deux la négation ; un modèle à bigrammes pourra les associer aux avis négatifs, alors que l'unigramme « recommande » est plutôt positif.

### Exercice 2 — Bigrammes les plus fréquents

Pour le corpus `["service client injoignable", "le service client a répondu", "délai de livraison trop long", "service client efficace et délai de livraison court"]`, affichez les deux bigrammes les plus fréquents.

```solution-python
from collections import Counter

def ngrammes(tokens, n):
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]

corpus = ["service client injoignable", "le service client a répondu",
          "délai de livraison trop long", "service client efficace et délai de livraison court"]
compte = Counter(b for doc in corpus for b in ngrammes(doc.split(), 2))
print(compte.most_common(2))
```

```text
[('service client', 3), ('délai de', 2)]
```

### Exercice 3 — Corriger une faute de frappe

Avec les fonctions `ngrammes_car` et `ressemblance` de la leçon, trouvez dans le vocabulaire `["livraison", "remboursement", "commande", "facture", "colis"]` le mot le plus proche de la saisie `"rembousement"`.

```solution-python
def ngrammes_car(mot, n=3):
    mot = f" {mot} "
    return {mot[i:i + n] for i in range(len(mot) - n + 1)}

def ressemblance(a, b):
    ga, gb = ngrammes_car(a), ngrammes_car(b)
    return len(ga & gb) / len(ga | gb)

vocabulaire = ["livraison", "remboursement", "commande", "facture", "colis"]
saisie = "rembousement"
print(max(vocabulaire, key=lambda m: ressemblance(saisie, m)))
print({m: round(ressemblance(saisie, m), 2) for m in vocabulaire})
```

```text
remboursement
{'livraison': 0.0, 'remboursement': 0.67, 'commande': 0.0, 'facture': 0.0, 'colis': 0.0}
```

C'est le principe de nombreux correcteurs simples : proposer le mot du vocabulaire qui partage le plus de n-grammes de caractères avec la saisie.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ('single', "Que désigne l'abréviation NLP ?", None,
     ["Un langage de programmation pour l'IA", 'Un format de fichier texte', 'Le traitement automatique du langage naturel', 'Une bibliothèque Python'], [2],
     "NLP signifie Natural Language Processing : l'ensemble des techniques qui permettent à un programme d'analyser, de représenter ou de produire des langues humaines."),
    ('single', 'Que vaut len("élève".encode("utf-8")) ?', None,
     ['5', '6', '7', '10'], [2],
     '« élève » compte 5 caractères, dont deux accentués. En UTF-8, chaque lettre accentuée occupe 2 octets : 3 + 2 × 2 = 7 octets.'),
    ('multiple', 'Quelles situations rendent le texte difficile à traiter automatiquement ?', None,
     ['Un texte Python est une suite de caractères Unicode', '« Livraison » et « livraison » sont des chaînes différentes', '« je ne recommande pas » contient le mot « recommande »', '« avocat » peut désigner un fruit ou un juriste'], [1, 2, 3],
     "Ambiguïté, négation et variations de forme compliquent l'analyse. Le fait qu'une str soit une suite de caractères Unicode est au contraire une facilité : tous les alphabets sont gérés de la même façon."),
    ('true_false', '"café" écrit avec un « é » composé et "cafe\\u0301" (e + accent combinant) sont égaux pour Python sans normalisation.', None,
     ['Vrai', 'Faux'], [1],
     'Les deux s\'affichent pareil, mais la première chaîne compte 4 caractères et la seconde 5 : == renvoie False. unicodedata.normalize("NFC", …) harmonise les deux formes.'),
    ('single', 'Pourquoi string.punctuation ne suffit-il pas pour nettoyer un texte français ?', None,
     ['Il ne contient que la ponctuation ASCII et oublie « », ’ ou …', 'Il supprime les lettres accentuées', "Il ne fonctionne qu'avec str.lower()", 'Il supprime aussi les chiffres'], [0],
     "string.punctuation ne liste que les signes ASCII. Les guillemets français, l'apostrophe typographique et les points de suspension passent au travers ; une expression régulière comme [^\\w\\s] les traite tous."),
    ('single', 'Que produit ce code ?', 'import unicodedata\nt = unicodedata.normalize("NFD", "Noël")\nprint("".join(c for c in t if unicodedata.category(c) != "Mn"))',
     ['Noël', 'noel', 'Nol', 'Noel'], [3],
     "NFD sépare le « e » de son tréma, puis le filtre retire les caractères de catégorie Mn (les accents combinants). La casse n'est pas modifiée : on obtient « Noel »."),
    ('single', 'Que renvoie re.findall(r"CMD-(\\d+)", "CMD-12 et CMD-345") ?', None,
     ["['CMD-12', 'CMD-345']", "['12', '345']", "['12']", "[('CMD', '12'), ('CMD', '345')]"], [1],
     'Avec un groupe capturant, findall renvoie uniquement le contenu du groupe pour chaque correspondance : les chiffres seuls.'),
    ('multiple', 'Quelles chaînes correspondent entièrement au motif r"\\d+(?:,\\d{2})? €" ?', None,
     ['19,90 €', '5 €', '19,9 €', '€ 12'], [0, 1],
     "Le motif exige des chiffres, éventuellement une virgule suivie d'exactement deux chiffres, puis une espace et « € ». « 19,9 € » n'a qu'un chiffre après la virgule et « € 12 » place le symbole avant."),
    ('single', 'Dans quel ordre vaut-il mieux procéder pour analyser des messages contenant des prix ?', None,
     ['Normaliser (sans ponctuation), puis extraire les prix', 'Supprimer les chiffres, puis extraire les prix', 'Extraire les prix sur le texte brut, puis normaliser', "L'ordre n'a aucune importance"], [2],
     "La normalisation supprime la virgule décimale et le symbole €, qui font partie du motif. On extrait donc d'abord les informations structurées sur le texte brut."),
    ('true_false', "Remplacer les adresses e-mail par l'étiquette <EMAIL> avec re.sub garantit une anonymisation complète des messages.", None,
     ['Vrai', 'Faux'], [1],
     "C'est une bonne pratique, mais d'autres données personnelles subsistent (noms, adresses postales, numéros dans un format inattendu). Il faut vérifier sur échantillon et compléter les règles."),
]

QUIZ_M2 = [
    ('single', 'Que renvoie re.findall(r"\\w+", "l\'avis d\'Amina".lower()) ?', None,
     ['["l\'avis", "d\'amina"]', "['avis', 'amina']", '["l\'", \'avis\', "d\'", \'amina\']', "['l', 'avis', 'd', 'amina']"], [3],
     "\\w ne contient pas l'apostrophe : chaque élision est coupée en deux tokens, et la lettre élidée devient un token d'un seul caractère sans apostrophe."),
    ('single', 'Un document contient 12 tokens. Combien de bigrammes contient-il ?', None,
     ['6', '11', '12', '24'], [1],
     'Un texte de T tokens contient T − n + 1 n-grammes : 12 − 2 + 1 = 11 bigrammes, car chaque token sauf le dernier commence un bigramme.'),
    ('multiple', 'Pour une analyse de sentiment, quels mots ne faut-il surtout pas mettre dans la liste de mots vides ?', None,
     ['ne', 'jamais', 'le', 'pas'], [0, 1, 3],
     "« ne », « pas » et « jamais » portent la négation : les retirer rendrait « je ne recommande pas » identique à « je recommande ». L'article « le » peut être retiré sans perte de sens."),
    ('single', 'Pourquoi stocker les mots vides dans un set plutôt que dans une liste ?', None,
     ['Pour que le test « in » soit quasi instantané', 'Pour les trier automatiquement', 'Parce que scikit-learn refuse les listes', 'Pour autoriser les doublons'], [0],
     "La recherche dans un set se fait en temps quasi constant grâce au hachage, alors qu'une liste est parcourue élément par élément. Un set élimine aussi les doublons au lieu de les autoriser."),
    ('single', 'Quel est le lemme de « chevaux » ?', None,
     ['cheva', 'chevaux', 'chev', 'cheval'], [3],
     'Le lemme est la forme de dictionnaire : le singulier « cheval ». Une racinisation par suffixes, elle, ne relie pas facilement « chevaux » à « cheval ».'),
    ('single', "« marche », « marché » et « marcher » reçoivent la même racine. Comment s'appelle cette erreur ?", None,
     ['La sous-racinisation', 'La sur-racinisation', 'La lemmatisation', 'La tokenisation'], [1],
     'On parle de sur-racinisation quand des mots de sens différents (un pas, un lieu de commerce) sont regroupés sous la même racine.'),
    ('true_false', 'La racine produite par un raciniseur est toujours un mot du dictionnaire.', None,
     ['Vrai', 'Faux'], [1],
     "Une racine comme « rembours » ou « livr » n'est pas un mot : c'est seulement une clé de regroupement. C'est la lemmatisation qui produit un mot du dictionnaire."),
    ('single', 'Que produit ce code ?', 't = "pas bon du tout".split()\nprint(list(zip(t, t[1:]))[0])',
     ["('pas',)", "'pas bon'", "('pas', 'bon')", "('bon', 'du')"], [2],
     'zip associe chaque token à son suivant ; le premier élément est le tuple (\'pas\', \'bon\'). Les chaînes « pas bon » s\'obtiennent avec " ".join.'),
    ('multiple', 'Quels sont les avantages des n-grammes de caractères ?', None,
     ['Ils sont plus lisibles que les mots', 'Ils réduisent le nombre de colonnes par rapport aux mots', "Ils rapprochent les mots d'une même famille", 'Ils résistent aux fautes de frappe'], [2, 3],
     'Deux mots proches partagent beaucoup de n-grammes de caractères, même avec une faute ou un suffixe différent. En revanche, ils sont plus nombreux et moins lisibles que les mots.'),
    ('single', "Quel est l'effet principal de passer des unigrammes aux trigrammes de mots ?", None,
     ['Le vocabulaire diminue', 'Les mots vides disparaissent', 'Le vocabulaire augmente et la plupart des trigrammes sont rares', 'Les accents sont supprimés'], [2],
     "Chaque combinaison de trois mots devient une entrée : le nombre de types augmente fortement et la plupart ne sont vus qu'une seule fois, ce qui laisse peu d'exemples par colonne."),
]

MODULES = [
    {
        "position": 1,
        "title": "Le texte comme donnée",
        "description": "Découvrir le NLP, manipuler du texte en Python, le normaliser et y chercher des motifs.",
        "status": "published",
        "lessons": [
            ("decouvrir-le-nlp", "Découvrir le traitement du langage",
             "Tâches du NLP, difficultés du texte, chaînes Unicode et premiers comptages.", M1_L1, 35),
            ("normalisation", "Normaliser le texte",
             "Casse, accents, normalisation Unicode, ponctuation et espaces.", M1_L2, 40),
            ("expressions-regulieres", "Expressions régulières pour le texte",
             "Extraire, remplacer et découper avec le module re ; anonymiser des messages.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Le texte comme donnée", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Tokens et vocabulaire",
        "description": "Découper le texte en tokens, réduire le vocabulaire et capturer le contexte avec les n-grammes.",
        "status": "published",
        "lessons": [
            ("tokenisation", "Tokenisation et fréquences",
             "Découper un texte français en tokens, construire un vocabulaire, compter.", M2_L1, 40),
            ("mots-vides-racinisation", "Mots vides, racinisation et lemmatisation",
             "Filtrer les mots peu informatifs et regrouper les familles de mots.", M2_L2, 40),
            ("n-grammes", "Les n-grammes",
             "Bigrammes, trigrammes, négation, collocations et n-grammes de caractères.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Tokens et vocabulaire", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Représenter les textes par des vecteurs",
        "description": "Sac de mots avec CountVectorizer, pondération TF-IDF et similarité cosinus.",
        "status": "published",
        "lessons": [
            ("sac-de-mots", "Le sac de mots",
             "Transformer des documents en vecteurs de comptage avec CountVectorizer.", _m35.M3_L1, 40),
            ("tf-idf", "La pondération TF-IDF",
             "Donner plus de poids aux mots caractéristiques d'un document.", _m35.M3_L2, 40),
            ("similarite-cosinus", "Similarité cosinus et recherche",
             "Comparer des documents et construire un petit moteur de recherche.", _m35.M3_L3, 40),
        ],
        "quiz": ("Quiz — Représenter les textes par des vecteurs", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Classer des documents",
        "description": "Entraîner un classifieur de textes dans un pipeline, l'évaluer et l'améliorer.",
        "status": "published",
        "lessons": [
            ("premier-classifieur", "Un premier classifieur de textes",
             "Pipeline TF-IDF + régression logistique pour l'analyse de sentiment.", _m35.M4_L1, 40),
            ("evaluer-un-classifieur", "Évaluer un classifieur de textes",
             "Référence naïve, matrice de confusion, précision, rappel, validation croisée.", _m35.M4_L2, 40),
            ("ameliorer-interpreter", "Améliorer et interpréter le modèle",
             "Recherche d'hyperparamètres, n-grammes, mots les plus influents.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Classer des documents", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Plongements, transformers et projet",
        "description": "Représentations denses, entraînement de plongements avec PyTorch, transformers et mini-projet.",
        "status": "published",
        "lessons": [
            ("plongements-de-mots", "Les plongements de mots",
             "Vecteurs denses, cooccurrences et entraînement d'un petit modèle avec PyTorch.", _m35.M5_L1, 45),
            ("transformers-llm", "Transformers et modèles de langage",
             "Attention, sous-mots, préentraînement et usages des grands modèles de langage.", _m35.M5_L2, 40),
            ("mini-projet-tri-messages", "Mini-projet : trier des messages clients",
             "Une chaîne complète : nettoyage, vectorisation, classification, recherche et routage.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Plongements, transformers et projet", _m35.QUIZ_M5),
    },
]
