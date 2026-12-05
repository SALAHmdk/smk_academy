"""Contenu de la formation « LangGraph » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content langgraph`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles, ```solution-python pour
les corrections (affichées repliées). Versions utilisées : Python 3.13, langgraph 1.2.25,
langchain-core 1.9.1 (signalé une seule fois, en M1 L1). Chaque bloc est autonome et déterministe :
aucun accès réseau, aucun fournisseur de modèle. Les nœuds sont des fonctions Python ou utilisent les
modèles factices de langchain_core (GenericFakeChatModel), présentés comme des doubles de test.
Le branchement d'un vrai modèle et des points de contrôle durables est montré dans des fonctions
définies mais jamais appelées (paquets non installés ici), et le texte le signale.
Les prompts, LCEL, les outils LangChain et le RAG relèvent de la formation « LangChain » : on y renvoie.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("langgraph_m3_m5", _Path(__file__).with_name("langgraph_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "langgraph",
    "title": "LangGraph",
    "subtitle": "Orchestrer des flux d'agents en graphes.",
    "description": (
        "LangGraph décrit une application à base de LLM comme un graphe : des nœuds qui travaillent sur un état "
        "partagé et typé, des arêtes qui décident de la suite, des boucles bornées et des points de contrôle qui "
        "permettent de reprendre un traitement interrompu. Vous apprendrez à router, boucler, appeler des outils, "
        "mémoriser une conversation, revenir en arrière, demander une validation humaine, diffuser les étapes en "
        "continu, paralléliser et faire coopérer plusieurs agents. Tous les exemples s'exécutent sans réseau, avec "
        "des fonctions Python et des modèles factices ; la formation se termine par un flux multi-agents de "
        "traitement de demandes clients, avec validation humaine et reprise après erreur."
    ),
    "category": "Intelligence artificielle",
    "category_slug": "intelligence-artificielle",
    "topic": "LangGraph",
    "cover_label": "LG",
    "level": "avance",
    "duration_minutes": 360,
    "objectives": [
        "Modéliser un flux en graphe : état typé, nœuds, arêtes, routage, boucles et sous-graphes",
        "Gérer l'état et les reprises : points de contrôle, threads, reprise après erreur, retour en arrière et validation humaine",
        "Combiner plusieurs agents : outils, superviseur, transferts, parallélisme, tests et passage en production",
    ],
    "prerequisites": [
        "LangChain (messages, modèles de chat, outils, LCEL)",
        "Python à l'aise : fonctions, dictionnaires, annotations de type",
    ],
    "status": "published",
    "is_premium": False,
    "position": 39,
}

# ---------------------------------------------------------------------------
# Module 1 — Penser en graphes
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Quand une chaîne ne suffit plus

Dans la formation LangChain, vous avez assemblé des **chaînes** : un gabarit de prompt, puis un modèle, puis un analyseur de sortie, reliés par l'opérateur `|` de LCEL. Une chaîne est une **ligne droite** : chaque étape s'exécute une fois, dans un ordre fixé à l'avance. C'est parfait pour « résumer ce texte » ou « extraire ces champs en JSON ».

Les applications plus ambitieuses ne sont pas des lignes droites. Prenez un assistant qui traite les demandes des clients d'une boutique en ligne :

- il doit **décider** : une question de facture ne suit pas le même chemin qu'une panne technique ;
- il doit parfois **recommencer** : si la réponse rédigée ne passe pas la vérification, on la réécrit, mais pas indéfiniment ;
- il doit **attendre un humain** avant d'accorder un remboursement, peut-être pendant des heures ;
- il doit **reprendre** là où il s'était arrêté si un service externe tombe en panne au milieu du traitement ;
- il peut faire **coopérer** plusieurs agents spécialisés.

Tout cela est possible en Python « à la main », avec des `if`, des `while` et des dictionnaires. Mais le contrôle du flux se retrouve alors dispersé dans le code, l'état circule de façon implicite et rien n'est sauvegardé entre deux étapes. **LangGraph** propose un cadre explicite pour ces flux : on décrit l'application comme un **graphe**.

## Le flux écrit à la main

Voici un petit flux « rédiger puis vérifier » écrit sans bibliothèque. Le « rédacteur » est une simple fonction qui produit un brouillon plus long à chaque tentative, et le « vérificateur » exige au moins quatre mots.

```python
def rediger(tentative):
    mots = ["Bonjour,", "votre", "colis", "arrive", "jeudi."]
    return " ".join(mots[: tentative + 2])

def verifier(texte):
    return len(texte.split()) >= 4

etat = {"tentative": 0, "brouillon": ""}
while True:
    etat["tentative"] += 1
    etat["brouillon"] = rediger(etat["tentative"])
    print(etat)
    if verifier(etat["brouillon"]) or etat["tentative"] >= 5:
        break
print("Réponse :", etat["brouillon"])
```

```text
{'tentative': 1, 'brouillon': 'Bonjour, votre colis'}
{'tentative': 2, 'brouillon': 'Bonjour, votre colis arrive'}
Réponse : Bonjour, votre colis arrive
```

Le programme fonctionne, mais posez-vous trois questions. Où voit-on la **structure** du flux (qui appelle qui) ? Que se passe-t-il si le programme plante à la deuxième tentative : peut-on **reprendre** sans tout refaire ? Comment **suspendre** le flux pour qu'un conseiller relise le brouillon demain matin ? Le code ne répond à aucune de ces questions ; il faudrait tout écrire soi-même.

## Les idées de LangGraph

LangGraph sépare clairement trois choses :

| Concept | Rôle | Dans l'exemple |
|---|---|---|
| **État** (*state*) | les données partagées, avec un type déclaré | `tentative`, `brouillon` |
| **Nœud** (*node*) | une fonction qui lit l'état et renvoie une **mise à jour** | `rediger`, `verifier` |
| **Arête** (*edge*) | la règle qui dit quel nœud s'exécute ensuite | « après rédiger, vérifier » |
| **Arête conditionnelle** | une arête qui choisit sa destination selon l'état | « si invalide, retour à rédiger » |
| **Point de contrôle** (*checkpoint*) | une sauvegarde de l'état après chaque étape | reprise, historique, attente d'un humain |

Le moteur exécute le graphe par **super-étapes** (*supersteps*) : à chaque super-étape, les nœuds actifs s'exécutent, leurs mises à jour sont appliquées à l'état, puis les arêtes désignent les nœuds de la super-étape suivante. Ce modèle s'inspire de Pregel, un système de calcul sur graphes ; le nom apparaît d'ailleurs dans le code de la bibliothèque. Entre deux super-étapes, l'état peut être sauvegardé : c'est ce qui rend possibles la reprise, le retour en arrière et l'intervention humaine (module 3 et 4).

## Le même flux en graphe

Voici le même flux avec LangGraph. Ne cherchez pas encore à comprendre chaque ligne : les leçons suivantes détaillent l'état, les nœuds et les arêtes.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Etat(TypedDict):
    tentative: int
    brouillon: str

def rediger(etat: Etat) -> dict:
    mots = ["Bonjour,", "votre", "colis", "arrive", "jeudi."]
    tentative = etat["tentative"] + 1
    return {"tentative": tentative, "brouillon": " ".join(mots[: tentative + 2])}

def apres_redaction(etat: Etat) -> str:
    if len(etat["brouillon"].split()) >= 4 or etat["tentative"] >= 5:
        return END
    return "rediger"

graphe = StateGraph(Etat)
graphe.add_node("rediger", rediger)
graphe.add_edge(START, "rediger")
graphe.add_conditional_edges("rediger", apres_redaction, ["rediger", END])
app = graphe.compile()

for mise_a_jour in app.stream({"tentative": 0, "brouillon": ""}):
    print(mise_a_jour)
print("Réponse :", app.invoke({"tentative": 0, "brouillon": ""})["brouillon"])
```

```text
{'rediger': {'tentative': 1, 'brouillon': 'Bonjour, votre colis'}}
{'rediger': {'tentative': 2, 'brouillon': 'Bonjour, votre colis arrive'}}
Réponse : Bonjour, votre colis arrive
```

La logique est la même, mais la **structure** est désormais une donnée : le graphe sait qu'il existe un nœud `rediger`, une boucle et une sortie. `stream` montre chaque étape au fil de l'exécution, et le module 3 ajoutera la sauvegarde de l'état en une ligne.

## Quand ne pas utiliser LangGraph

Un graphe a un coût : plus de concepts, plus de code. Restez sur une chaîne LCEL (formation LangChain) quand le traitement est linéaire, sans boucle, sans attente humaine et sans reprise nécessaire. Choisissez LangGraph quand vous avez besoin d'au moins une de ces capacités : **branches**, **boucles bornées**, **état explicite et durable**, **intervention humaine**, **plusieurs agents**.

> LangGraph n'impose aucun modèle de langage. Un nœud est une fonction Python quelconque : elle peut appeler un LLM, une base de données, une API… ou rien du tout. Dans cette formation, les nœuds sont des fonctions déterministes ou utilisent des **modèles factices** de `langchain_core`, des doubles de test qui renvoient des réponses écrites à l'avance. Tout s'exécute donc sans réseau et sans clé d'API, avec des sorties reproductibles.

## Installation et versions

```bash
pip install langgraph
```

Les exemples de cette formation ont été exécutés avec **Python 3.13, langgraph 1.2.25 et langchain-core 1.9.1**. L'API de LangGraph évolue vite : des fonctions changent de module, d'autres sont dépréciées d'une version à l'autre. En cas d'écart, la documentation officielle de votre version fait foi ; vérifiez-la avant de copier un exemple dans un projet.

## À retenir

- Une **chaîne** est une ligne droite ; un **graphe** autorise branches, boucles, attentes et reprises.
- LangGraph sépare l'**état** (les données), les **nœuds** (le travail) et les **arêtes** (le contrôle du flux).
- L'exécution procède par **super-étapes** ; l'état peut être sauvegardé entre deux super-étapes.
- Un nœud est une fonction Python ordinaire : le LLM est une option, pas une obligation.
- Pour un traitement simple et linéaire, une chaîne LCEL suffit.

## Exercices

### Exercice 1 — Chaîne ou graphe ?

Pour chaque besoin, dites si une chaîne linéaire suffit ou si un graphe est préférable, et pourquoi : (a) traduire un texte en anglais ; (b) un assistant qui pose des questions jusqu'à disposer d'une adresse de livraison complète ; (c) extraire le nom et le montant d'une facture en JSON ; (d) un flux de remboursement qui doit attendre l'accord d'un responsable.

```solution-text
(a) Chaîne : une seule étape, aucun choix à faire.
(b) Graphe : il faut une boucle (redemander tant que l'adresse est incomplète), bornée par un nombre maximal d'échanges.
(c) Chaîne : prompt → modèle → analyseur JSON, en ligne droite (éventuellement avec une nouvelle tentative en cas de JSON invalide).
(d) Graphe : il faut suspendre le flux, sauvegarder l'état et reprendre plus tard après la décision humaine.
```

### Exercice 2 — Modifier la condition d'arrêt

Dans le graphe de la leçon, exigez au moins **cinq** mots dans le brouillon. Combien de tentatives sont nécessaires, et quelle réponse obtenez-vous ?

```solution-python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Etat(TypedDict):
    tentative: int
    brouillon: str

def rediger(etat: Etat) -> dict:
    mots = ["Bonjour,", "votre", "colis", "arrive", "jeudi."]
    tentative = etat["tentative"] + 1
    return {"tentative": tentative, "brouillon": " ".join(mots[: tentative + 2])}

def apres_redaction(etat: Etat) -> str:
    if len(etat["brouillon"].split()) >= 5 or etat["tentative"] >= 5:
        return END
    return "rediger"

graphe = StateGraph(Etat)
graphe.add_node("rediger", rediger)
graphe.add_edge(START, "rediger")
graphe.add_conditional_edges("rediger", apres_redaction, ["rediger", END])
app = graphe.compile()
resultat = app.invoke({"tentative": 0, "brouillon": ""})
print(resultat["tentative"], "tentatives :", resultat["brouillon"])
```

```text
3 tentatives : Bonjour, votre colis arrive jeudi.
```
"""

M1_L2 = r"""
## Le cycle de vie d'un graphe

Construire une application LangGraph suit toujours les mêmes quatre temps :

1. **déclarer l'état** : un type qui décrit les données partagées ;
2. **créer le constructeur** `StateGraph(Etat)` et y **ajouter les nœuds** avec `add_node` ;
3. **relier les nœuds** avec `add_edge` (et `add_conditional_edges`, leçon 2.1), depuis `START` jusqu'à `END` ;
4. **compiler** avec `compile()`, qui vérifie la structure et renvoie un objet exécutable.

L'objet compilé est un *Runnable* au sens de LangChain : il possède `invoke`, `stream` et leurs variantes asynchrones `ainvoke` et `astream`. Vous pouvez donc l'utiliser comme n'importe quelle chaîne, ou comme nœud d'un autre graphe (leçon 2.3).

## Un premier graphe complet

Prenons un traitement de demandes clients en deux étapes : nettoyer le texte reçu, puis en extraire un numéro de commande.

```python
import re
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Demande(TypedDict):
    texte: str
    commande: str

def nettoyer(etat: Demande) -> dict:
    return {"texte": " ".join(etat["texte"].split())}

def extraire_commande(etat: Demande) -> dict:
    trouve = re.search(r"CMD-\d+", etat["texte"])
    return {"commande": trouve.group(0) if trouve else "inconnue"}

constructeur = StateGraph(Demande)
constructeur.add_node("nettoyer", nettoyer)
constructeur.add_node("extraire", extraire_commande)
constructeur.add_edge(START, "nettoyer")
constructeur.add_edge("nettoyer", "extraire")
constructeur.add_edge("extraire", END)
app = constructeur.compile()

print(app.invoke({"texte": "  Où est   ma commande CMD-1042 ?  ", "commande": ""}))
print(app.invoke({"texte": "Bonjour", "commande": ""}))
```

```text
{'texte': 'Où est ma commande CMD-1042 ?', 'commande': 'CMD-1042'}
{'texte': 'Bonjour', 'commande': 'inconnue'}
```

Observez trois choses :

- un nœud reçoit **tout l'état** mais ne renvoie que les clés qu'il **modifie** (`nettoyer` ne touche pas à `commande`) ;
- `invoke` renvoie l'**état final** complet ;
- `START` et `END` sont deux nœuds virtuels qui marquent l'entrée et la sortie du graphe.

## Les nœuds : des fonctions ordinaires

Un nœud est une fonction (ou un *Runnable*) qui prend l'état et renvoie un dictionnaire de mises à jour. Quelques règles pratiques :

- **Nommez** les nœuds explicitement : `add_node("extraire", extraire_commande)`. Si vous passez seulement la fonction, `add_node(nettoyer)`, son nom (`"nettoyer"`) sert de nom de nœud.
- **Ne modifiez pas l'état reçu en place** (`etat["texte"] = ...`) : renvoyez une mise à jour. C'est elle que le moteur applique, enregistre et diffuse.
- Un nœud qui n'a rien à changer peut renvoyer `{}` (ou `None`).
- Un nœud doit renvoyer un dictionnaire (ou `None`) : renvoyer une chaîne, par exemple, provoque l'erreur `InvalidUpdateError`.
- **Attention aux fautes de frappe** : une clé qui n'existe pas dans l'état est **ignorée sans erreur**. La démonstration ci-dessous le montre ; seuls des tests (module 5) détectent ce genre d'oubli.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.errors import InvalidUpdateError

class Demande(TypedDict):
    texte: str

def faute_de_frappe(etat: Demande) -> dict:
    return {"txt": etat["texte"].upper()}     # la clé « txt » n'existe pas dans l'état

def mauvais_type(etat: Demande):
    return etat["texte"].upper()              # une chaîne au lieu d'un dictionnaire

for fonction in (faute_de_frappe, mauvais_type):
    constructeur = StateGraph(Demande)
    constructeur.add_node("nœud", fonction)
    constructeur.add_edge(START, "nœud")
    try:
        print(fonction.__name__, "->", constructeur.compile().invoke({"texte": "bonjour"}))
    except InvalidUpdateError as erreur:
        print(fonction.__name__, "->", type(erreur).__name__, ":", str(erreur).splitlines()[0])
```

```text
faute_de_frappe -> {'texte': 'bonjour'}
mauvais_type -> InvalidUpdateError : Expected dict, got BONJOUR
```

## Les arêtes simples

`add_edge("a", "b")` signifie : « quand `a` a terminé, exécuter `b` ». Les arêtes simples sont **inconditionnelles**. On peut aussi faire partir plusieurs arêtes d'un même nœud : les nœuds de destination s'exécutent alors **en parallèle** dans la même super-étape (module 5).

La compilation vérifie la cohérence du graphe : un nœud de destination inexistant est refusé avant toute exécution.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START

class Demande(TypedDict):
    texte: str

constructeur = StateGraph(Demande)
constructeur.add_node("nettoyer", lambda etat: {})
constructeur.add_edge(START, "nettoyer")
constructeur.add_edge("nettoyer", "classer")      # « classer » n'a pas été ajouté
try:
    constructeur.compile()
except ValueError as erreur:
    print("Refusé à la compilation :", erreur)
```

```text
Refusé à la compilation : Found edge ending at unknown node `classer`
```

## Exécuter : invoke et stream

`invoke(entree)` exécute le graphe jusqu'au bout et renvoie l'état final. `stream(entree)` renvoie un **itérateur** : par défaut (mode `"updates"`), il produit après chaque nœud un dictionnaire `{nom_du_nœud: mise_à_jour}`. Le mode `"values"` produit l'état complet après chaque super-étape. La leçon 4.2 détaille tous les modes.

```python
import re
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Demande(TypedDict):
    texte: str
    commande: str

def nettoyer(etat: Demande) -> dict:
    return {"texte": " ".join(etat["texte"].split())}

def extraire(etat: Demande) -> dict:
    trouve = re.search(r"CMD-\d+", etat["texte"])
    return {"commande": trouve.group(0) if trouve else "inconnue"}

constructeur = StateGraph(Demande)
constructeur.add_node(nettoyer)
constructeur.add_node(extraire)
constructeur.add_edge(START, "nettoyer")
constructeur.add_edge("nettoyer", "extraire")
constructeur.add_edge("extraire", END)
app = constructeur.compile()

entree = {"texte": " CMD-7  en retard ", "commande": ""}
print("--- updates")
for morceau in app.stream(entree):
    print(morceau)
print("--- values")
for morceau in app.stream(entree, stream_mode="values"):
    print(morceau)
```

```text
--- updates
{'nettoyer': {'texte': 'CMD-7 en retard'}}
{'extraire': {'commande': 'CMD-7'}}
--- values
{'texte': ' CMD-7  en retard ', 'commande': ''}
{'texte': 'CMD-7 en retard', 'commande': ''}
{'texte': 'CMD-7 en retard', 'commande': 'CMD-7'}
```

## Visualiser le graphe en Mermaid

Un graphe compilé sait se décrire. `app.get_graph().draw_mermaid()` renvoie un texte au format **Mermaid**, un langage de diagrammes que de nombreux outils affichent (éditeurs Markdown, wikis, forges logicielles). Le paramètre `with_styles=False` retire les déclarations de style pour ne garder que la structure. La bibliothèque indente avec des tabulations ; `expandtabs(4)` les remplace par des espaces pour l'affichage.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Demande(TypedDict):
    texte: str

constructeur = StateGraph(Demande)
constructeur.add_node("nettoyer", lambda etat: {})
constructeur.add_node("extraire", lambda etat: {})
constructeur.add_edge(START, "nettoyer")
constructeur.add_edge("nettoyer", "extraire")
constructeur.add_edge("extraire", END)
app = constructeur.compile()
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
graph TD;
    __start__ --> nettoyer;
    nettoyer --> extraire;
    extraire --> __end__;

```

Les flèches pleines `-->` sont des arêtes simples ; vous verrez à la leçon 2.1 des flèches pointillées `-.->` pour les arêtes conditionnelles. Collez ce texte dans un éditeur Mermaid pour obtenir le dessin. C'est le premier outil de débogage : avant de chercher pourquoi un nœud ne s'exécute pas, vérifiez qu'il est bien relié.

## À retenir

- Quatre temps : **état** → `StateGraph` + `add_node` → `add_edge` depuis `START` jusqu'à `END` → `compile()`.
- Un nœud reçoit l'état complet et **renvoie seulement les clés modifiées** ; il ne modifie pas l'état en place.
- `compile()` vérifie la structure ; à l'exécution, une clé inconnue est **ignorée sans erreur** (attention aux fautes de frappe).
- `invoke` renvoie l'état final ; `stream` diffuse les étapes (`"updates"` par défaut, `"values"` pour l'état complet).
- `get_graph().draw_mermaid()` décrit le graphe en texte Mermaid, utile pour vérifier les liaisons.

## Exercices

### Exercice 1 — Ajouter un nœud

Ajoutez au graphe « nettoyer → extraire » un troisième nœud `priorite` qui écrit `"haute"` dans une nouvelle clé `priorite` si le texte contient « urgent » (sans tenir compte de la casse), `"normale"` sinon. Testez avec « URGENT : CMD-12 bloquée ».

```solution-python
import re
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Demande(TypedDict):
    texte: str
    commande: str
    priorite: str

def nettoyer(etat: Demande) -> dict:
    return {"texte": " ".join(etat["texte"].split())}

def extraire(etat: Demande) -> dict:
    trouve = re.search(r"CMD-\d+", etat["texte"])
    return {"commande": trouve.group(0) if trouve else "inconnue"}

def priorite(etat: Demande) -> dict:
    return {"priorite": "haute" if "urgent" in etat["texte"].lower() else "normale"}

constructeur = StateGraph(Demande)
constructeur.add_node(nettoyer)
constructeur.add_node(extraire)
constructeur.add_node(priorite)
constructeur.add_edge(START, "nettoyer")
constructeur.add_edge("nettoyer", "extraire")
constructeur.add_edge("extraire", "priorite")
constructeur.add_edge("priorite", END)
app = constructeur.compile()
print(app.invoke({"texte": "URGENT :  CMD-12 bloquée", "commande": "", "priorite": ""}))
```

```text
{'texte': 'URGENT : CMD-12 bloquée', 'commande': 'CMD-12', 'priorite': 'haute'}
```

### Exercice 2 — Lire une trace

Sans l'exécuter, indiquez ce qu'affiche `for m in app.stream(entree): print(m)` pour le graphe de l'exercice 1 et l'entrée « urgent CMD-3 ».

```solution-text
Trois lignes, une par nœud, chacune ne contenant que la mise à jour du nœud :
{'nettoyer': {'texte': 'urgent CMD-3'}}
{'extraire': {'commande': 'CMD-3'}}
{'priorite': {'priorite': 'haute'}}
```
"""

M1_L3 = r"""
## L'état : un contrat entre les nœuds

L'état est la seule chose que les nœuds partagent. Le déclarer avec un type, c'est écrire le **contrat** du graphe : quelles données existent, sous quelle forme, et comment les mises à jour se combinent. La forme la plus courante est un `TypedDict` : un dictionnaire dont les clés et les types sont déclarés.

```python
from typing import TypedDict

class Ticket(TypedDict):
    texte: str
    categorie: str
    tentatives: int
```

LangGraph accepte aussi une `dataclass` ou un modèle Pydantic comme schéma d'état ; Pydantic valide alors les types à l'entrée du graphe, au prix d'un peu de lenteur. Les exemples de cette formation utilisent `TypedDict`, le plus simple.

> Les annotations d'un `TypedDict` ne sont pas vérifiées à l'exécution : `{"tentatives": "trois"}` passera sans erreur. Elles servent à la documentation, aux outils comme mypy et surtout à LangGraph, qui lit les **clés** et les **réducteurs**.

## Comment une mise à jour est appliquée : les réducteurs

Quand un nœud renvoie `{"categorie": "facturation"}`, LangGraph doit combiner cette valeur avec l'ancienne. Par défaut, la nouvelle valeur **remplace** l'ancienne. Pour une liste qui s'allonge (un journal, des messages), on veut au contraire **ajouter**. On l'indique avec un **réducteur** (*reducer*) : une fonction `(ancienne, nouvelle) -> combinée`, attachée à la clé grâce à `Annotated`.

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class Ticket(TypedDict):
    texte: str
    journal: Annotated[list[str], operator.add]   # réducteur : concaténation de listes

def recevoir(etat: Ticket) -> dict:
    return {"journal": ["reçu"]}

def classer(etat: Ticket) -> dict:
    return {"journal": ["classé"]}

constructeur = StateGraph(Ticket)
constructeur.add_node(recevoir)
constructeur.add_node(classer)
constructeur.add_edge(START, "recevoir")
constructeur.add_edge("recevoir", "classer")
constructeur.add_edge("classer", END)
app = constructeur.compile()
print(app.invoke({"texte": "Ma facture est fausse", "journal": ["créé"]}))
```

```text
{'texte': 'Ma facture est fausse', 'journal': ['créé', 'reçu', 'classé']}
```

`operator.add` appliqué à deux listes les concatène : `["créé"] + ["reçu"]`, puis `+ ["classé"]`. Chaque nœud renvoie **seulement le nouvel élément** ; il ne recopie pas la liste entière.

## Écrire son propre réducteur

N'importe quelle fonction à deux paramètres convient. En voici une qui conserve le **maximum** (une priorité ne peut que monter), et une autre qui fusionne des dictionnaires.

```python
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

def garder_max(ancienne: int, nouvelle: int) -> int:
    return max(ancienne, nouvelle)

def fusionner(ancien: dict, nouveau: dict) -> dict:
    return {**ancien, **nouveau}

class Ticket(TypedDict):
    priorite: Annotated[int, garder_max]
    infos: Annotated[dict, fusionner]

def analyse_client(etat: Ticket) -> dict:
    return {"priorite": 3, "infos": {"client": "Amina"}}

def analyse_texte(etat: Ticket) -> dict:
    return {"priorite": 1, "infos": {"commande": "CMD-1042"}}

constructeur = StateGraph(Ticket)
constructeur.add_node(analyse_client)
constructeur.add_node(analyse_texte)
constructeur.add_edge(START, "analyse_client")
constructeur.add_edge("analyse_client", "analyse_texte")
constructeur.add_edge("analyse_texte", END)
app = constructeur.compile()
print(app.invoke({"priorite": 2, "infos": {}}))
```

```text
{'priorite': 3, 'infos': {'client': 'Amina', 'commande': 'CMD-1042'}}
```

La priorité finale vaut 3 : `analyse_texte` a proposé 1, mais le réducteur a gardé le maximum. Les deux dictionnaires ont été fusionnés.

## Pourquoi les réducteurs comptent : les mises à jour simultanées

Les réducteurs ne sont pas qu'une commodité. Quand **deux nœuds s'exécutent dans la même super-étape** (en parallèle), LangGraph doit combiner leurs deux mises à jour. Sans réducteur, il ne sait pas laquelle garder et refuse :

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.errors import InvalidUpdateError

class Ticket(TypedDict):
    avis: str

constructeur = StateGraph(Ticket)
constructeur.add_node("expert_a", lambda etat: {"avis": "rembourser"})
constructeur.add_node("expert_b", lambda etat: {"avis": "refuser"})
constructeur.add_edge(START, "expert_a")      # deux arêtes depuis START :
constructeur.add_edge(START, "expert_b")      # les deux experts s'exécutent ensemble
app = constructeur.compile()
try:
    app.invoke({"avis": ""})
except InvalidUpdateError as erreur:
    print(str(erreur).splitlines()[0])
```

```text
At key 'avis': Can receive only one value per step. Use an Annotated key to handle multiple values.
```

Avec `avis: Annotated[list[str], operator.add]` et des nœuds qui renvoient `{"avis": ["rembourser"]}`, les deux avis seraient conservés. Le module 5 revient en détail sur le parallélisme.

## Les messages et add_messages

Les applications conversationnelles stockent une liste de **messages** (`HumanMessage`, `AIMessage`, `ToolMessage`… vus dans la formation LangChain). LangGraph fournit un réducteur dédié, `add_messages`, plus malin qu'une simple concaténation :

- il **ajoute** les nouveaux messages à la fin ;
- si un message porte le même **identifiant** (`id`) qu'un message existant, il le **remplace** au lieu de l'ajouter ;
- un `RemoveMessage(id=...)` **supprime** le message correspondant ;
- il accepte des formes abrégées comme `("user", "Bonjour")`, converties en objets messages.

```python
from langchain_core.messages import AIMessage, HumanMessage, RemoveMessage
from langgraph.graph.message import add_messages

historique = [HumanMessage("Bonjour", id="m1"), AIMessage("Que puis-je faire ?", id="m2")]

ajout = add_messages(historique, [HumanMessage("Ma facture est fausse", id="m3")])
print([m.content for m in ajout])

correction = add_messages(ajout, [AIMessage("Que puis-je faire pour vous ?", id="m2")])
print([m.content for m in correction])

suppression = add_messages(correction, [RemoveMessage(id="m1")])
print([m.content for m in suppression])
```

```text
['Bonjour', 'Que puis-je faire ?', 'Ma facture est fausse']
['Bonjour', 'Que puis-je faire pour vous ?', 'Ma facture est fausse']
['Que puis-je faire pour vous ?', 'Ma facture est fausse']
```

Comme ce schéma est très courant, LangGraph propose `MessagesState`, un état prêt à l'emploi qui contient une seule clé `messages` munie de `add_messages`. Vous pouvez en hériter pour ajouter vos propres clés :

```python
from langchain_core.messages import AIMessage
from langgraph.graph import MessagesState, StateGraph, START, END

class EtatConversation(MessagesState):
    client: str

def repondre(etat: EtatConversation) -> dict:
    dernier = etat["messages"][-1].content
    return {"messages": [AIMessage(f"{etat['client']}, j'ai bien reçu : « {dernier} »")]}

constructeur = StateGraph(EtatConversation)
constructeur.add_node(repondre)
constructeur.add_edge(START, "repondre")
constructeur.add_edge("repondre", END)
app = constructeur.compile()
resultat = app.invoke({"messages": [("user", "Mon colis est en retard")], "client": "Amina"})
for message in resultat["messages"]:
    print(type(message).__name__, ":", message.content)
```

```text
HumanMessage : Mon colis est en retard
AIMessage : Amina, j'ai bien reçu : « Mon colis est en retard »
```

## Entrée et sortie différentes de l'état interne

L'état interne contient souvent des clés de travail (brouillons, compteurs) que l'appelant n'a pas à connaître. `StateGraph` accepte un `input_schema` et un `output_schema` : l'appelant fournit l'entrée, reçoit la sortie, et les clés internes restent privées.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Entree(TypedDict):
    question: str

class Sortie(TypedDict):
    reponse: str

class Interne(TypedDict):
    question: str
    brouillon: str
    reponse: str

def rediger(etat: Interne) -> dict:
    return {"brouillon": f"Réponse à « {etat['question']} »"}

def finaliser(etat: Interne) -> dict:
    return {"reponse": etat["brouillon"] + ". Cordialement."}

constructeur = StateGraph(Interne, input_schema=Entree, output_schema=Sortie)
constructeur.add_node(rediger)
constructeur.add_node(finaliser)
constructeur.add_edge(START, "rediger")
constructeur.add_edge("rediger", "finaliser")
constructeur.add_edge("finaliser", END)
print(constructeur.compile().invoke({"question": "Où est mon colis ?"}))
```

```text
{'reponse': 'Réponse à « Où est mon colis ? ». Cordialement.'}
```

## À retenir

- L'état est le **contrat** du graphe ; on le déclare le plus souvent avec un `TypedDict`.
- Par défaut, une mise à jour **remplace** la valeur ; `Annotated[type, réducteur]` change cette règle.
- `operator.add` concatène des listes ; un réducteur maison est une simple fonction `(ancienne, nouvelle)`.
- Deux mises à jour simultanées d'une clé **sans réducteur** provoquent `InvalidUpdateError`.
- `add_messages` ajoute, remplace (même `id`) ou supprime (`RemoveMessage`) des messages ; `MessagesState` l'intègre.
- `input_schema` et `output_schema` cachent les clés de travail à l'appelant.

## Exercices

### Exercice 1 — Choisir les réducteurs

Un graphe d'analyse de ticket a quatre clés : `texte` (le texte reçu), `etiquettes` (des mots-clés ajoutés par plusieurs nœuds), `score_risque` (le plus élevé des scores proposés doit l'emporter) et `messages` (la conversation). Écrivez le `TypedDict` correspondant.

```solution-python
import operator
from typing import Annotated, TypedDict
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

def garder_max(ancien: float, nouveau: float) -> float:
    return max(ancien, nouveau)

class Ticket(TypedDict):
    texte: str                                         # remplacement par défaut
    etiquettes: Annotated[list[str], operator.add]      # ajout
    score_risque: Annotated[float, garder_max]          # maximum
    messages: Annotated[list[AnyMessage], add_messages]  # ajout, remplacement par id, suppression

print(sorted(Ticket.__annotations__))
```

```text
['etiquettes', 'messages', 'score_risque', 'texte']
```

### Exercice 2 — Prévoir le résultat

Quel est l'état final ? Vérifiez en exécutant le code.

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class Etat(TypedDict):
    total: int
    vus: Annotated[list[str], operator.add]

def a(etat: Etat) -> dict:
    return {"total": etat["total"] + 10, "vus": ["a"]}

def b(etat: Etat) -> dict:
    return {"total": etat["total"] * 2, "vus": ["b"]}

constructeur = StateGraph(Etat)
constructeur.add_node(a)
constructeur.add_node(b)
constructeur.add_edge(START, "a")
constructeur.add_edge("a", "b")
constructeur.add_edge("b", END)
print(constructeur.compile().invoke({"total": 1, "vus": ["départ"]}))
```

```text
{'total': 22, 'vus': ['départ', 'a', 'b']}
```

```solution-text
total : sans réducteur, chaque valeur remplace la précédente. a lit 1 et écrit 11 ; b lit 11 et écrit 22.
vus : avec operator.add, les listes s'ajoutent : ['départ'] + ['a'] + ['b'].
État final : {'total': 22, 'vus': ['départ', 'a', 'b']}
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Contrôler le flux
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Choisir la suite selon l'état

Une **arête conditionnelle** relie un nœud à **plusieurs** destinations possibles. Après l'exécution du nœud source, LangGraph appelle une **fonction de routage** : elle lit l'état et renvoie le **nom** du nœud suivant (ou `END`).

```text
graphe.add_conditional_edges("classer", router, ["facturation", "livraison", "humain"])
```

- `"classer"` : le nœud source ;
- `router` : la fonction de routage, qui reçoit l'état ;
- la liste (facultative mais recommandée) des destinations possibles. Elle permet à `compile()` de vérifier les noms et à `draw_mermaid()` de dessiner les flèches.

## Un routeur de demandes clients

Le nœud `classer` attribue une catégorie par mots-clés (dans une vraie application, ce serait un LLM avec une sortie structurée, vue dans la formation LangChain). La fonction de routage traduit la catégorie en nom de nœud.

```python
from typing import Literal, TypedDict
from langgraph.graph import StateGraph, START, END

class Demande(TypedDict):
    texte: str
    categorie: str
    reponse: str

MOTS_CLES = {"facturation": ["facture", "remboursement", "prix"],
             "livraison": ["colis", "livraison", "retard"]}

def classer(etat: Demande) -> dict:
    texte = etat["texte"].lower()
    for categorie, mots in MOTS_CLES.items():
        if any(mot in texte for mot in mots):
            return {"categorie": categorie}
    return {"categorie": "autre"}

def router(etat: Demande) -> Literal["facturation", "livraison", "humain"]:
    if etat["categorie"] in ("facturation", "livraison"):
        return etat["categorie"]
    return "humain"

def facturation(etat: Demande) -> dict:
    return {"reponse": "Le service facturation vous répond sous 48 h."}

def livraison(etat: Demande) -> dict:
    return {"reponse": "Voici le lien de suivi de votre colis."}

def humain(etat: Demande) -> dict:
    return {"reponse": "Un conseiller va lire votre message."}

constructeur = StateGraph(Demande)
for nœud in (classer, facturation, livraison, humain):
    constructeur.add_node(nœud)
constructeur.add_edge(START, "classer")
constructeur.add_conditional_edges("classer", router, ["facturation", "livraison", "humain"])
for nœud in ("facturation", "livraison", "humain"):
    constructeur.add_edge(nœud, END)
app = constructeur.compile()

for texte in ["Ma facture est fausse", "Mon colis a du retard", "Je veux changer de mot de passe"]:
    resultat = app.invoke({"texte": texte, "categorie": "", "reponse": ""})
    print(f"{resultat['categorie']:<12} -> {resultat['reponse']}")
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
facturation  -> Le service facturation vous répond sous 48 h.
livraison    -> Voici le lien de suivi de votre colis.
autre        -> Un conseiller va lire votre message.
graph TD;
    __start__ --> classer;
    classer -.-> facturation;
    classer -.-> humain;
    classer -.-> livraison;
    facturation --> __end__;
    humain --> __end__;
    livraison --> __end__;

```

Les arêtes conditionnelles apparaissent en pointillés (`-.->`). Le type de retour `Literal[...]` documente les valeurs possibles ; il est aussi lu par LangGraph pour dessiner le graphe lorsque vous omettez la liste des destinations.

## Une table de correspondance

Le troisième argument peut aussi être un **dictionnaire** qui associe la valeur renvoyée par le routeur à un nom de nœud. Le routeur reste alors indépendant des noms des nœuds, ce qui facilite les renommages et les tests.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Commande(TypedDict):
    montant: float
    decision: str

def evaluer(etat: Commande) -> dict:
    return {}

def niveau_de_risque(etat: Commande) -> str:
    return "élevé" if etat["montant"] > 500 else "faible"

constructeur = StateGraph(Commande)
constructeur.add_node(evaluer)
constructeur.add_node("validation_manuelle", lambda etat: {"decision": "à valider"})
constructeur.add_node("validation_auto", lambda etat: {"decision": "acceptée"})
constructeur.add_edge(START, "evaluer")
constructeur.add_conditional_edges("evaluer", niveau_de_risque,
                                   {"élevé": "validation_manuelle", "faible": "validation_auto"})
constructeur.add_edge("validation_manuelle", END)
constructeur.add_edge("validation_auto", END)
app = constructeur.compile()
for montant in (120, 900):
    print(montant, "->", app.invoke({"montant": montant, "decision": ""})["decision"])
```

```text
120 -> acceptée
900 -> à valider
```

## Router depuis START

Une arête conditionnelle peut partir de `START` : le point d'entrée du graphe dépend alors de l'entrée. Par exemple, un client déjà identifié saute l'étape d'identification.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Session(TypedDict):
    client: str
    journal: str

def entree(etat: Session) -> str:
    return "traiter" if etat["client"] else "identifier"

constructeur = StateGraph(Session)
constructeur.add_node("identifier", lambda etat: {"client": "invité", "journal": "identifié ; "})
constructeur.add_node("traiter", lambda etat: {"journal": etat["journal"] + f"traité pour {etat['client']}"})
constructeur.add_conditional_edges(START, entree, ["identifier", "traiter"])
constructeur.add_edge("identifier", "traiter")
constructeur.add_edge("traiter", END)
app = constructeur.compile()
print(app.invoke({"client": "", "journal": ""}))
print(app.invoke({"client": "Amina", "journal": ""}))
```

```text
{'client': 'invité', 'journal': 'identifié ; traité pour invité'}
{'client': 'Amina', 'journal': 'traité pour Amina'}
```

## Router et mettre à jour en même temps : Command

Une arête conditionnelle sépare deux responsabilités : le nœud met à jour l'état, le routeur choisit la suite. Parfois, il est plus naturel que le **nœud lui-même** décide. Il renvoie alors un objet `Command` qui combine une mise à jour (`update`) et une destination (`goto`). L'annotation de retour `Command[Literal[...]]` déclare les destinations possibles, pour la compilation et le dessin.

```python
from typing import Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class Demande(TypedDict):
    texte: str
    categorie: str
    reponse: str

def classer(etat: Demande) -> Command[Literal["facturation", "humain"]]:
    if "facture" in etat["texte"].lower():
        return Command(update={"categorie": "facturation"}, goto="facturation")
    return Command(update={"categorie": "autre"}, goto="humain")

constructeur = StateGraph(Demande)
constructeur.add_node(classer)
constructeur.add_node("facturation", lambda etat: {"reponse": "Service facturation"})
constructeur.add_node("humain", lambda etat: {"reponse": "Conseiller"})
constructeur.add_edge(START, "classer")
constructeur.add_edge("facturation", END)
constructeur.add_edge("humain", END)
app = constructeur.compile()
print(app.invoke({"texte": "Facture en double", "categorie": "", "reponse": ""}))
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
{'texte': 'Facture en double', 'categorie': 'facturation', 'reponse': 'Service facturation'}
graph TD;
    __start__ --> classer;
    classer -.-> facturation;
    classer -.-> humain;
    facturation --> __end__;
    humain --> __end__;

```

| | Arête conditionnelle | `Command` |
|---|---|---|
| Qui décide ? | une fonction de routage séparée | le nœud lui-même |
| Mise à jour et routage | séparés | dans le même objet |
| Usage typique | routage simple et testable seul | transferts entre agents (leçon 4.3) |

> Ne cumulez pas les deux mécanismes sur le même nœud sans raison : un nœud qui renvoie `Command(goto=...)` **et** possède des arêtes sortantes déclenchera les deux chemins. Choisissez une méthode par nœud.

## À retenir

- `add_conditional_edges(source, routeur, destinations)` : le routeur lit l'état et renvoie un nom de nœud ou `END`.
- Déclarez les destinations (liste, dictionnaire ou `Literal`) : compilation vérifiée et dessin correct.
- Un dictionnaire découple les valeurs du routeur des noms de nœuds.
- Une arête conditionnelle peut partir de `START`.
- `Command(update=..., goto=...)` permet à un nœud de mettre à jour l'état **et** de choisir la suite.

## Exercices

### Exercice 1 — Ajouter une route

Dans le routeur de demandes clients, ajoutez une catégorie `technique` (mots-clés « mot de passe », « connexion », « bug ») avec un nœud qui répond « Le support technique prend en charge votre demande. ». Testez avec les trois phrases de la leçon.

```solution-python
from typing import Literal, TypedDict
from langgraph.graph import StateGraph, START, END

class Demande(TypedDict):
    texte: str
    categorie: str
    reponse: str

MOTS_CLES = {"facturation": ["facture", "remboursement", "prix"],
             "livraison": ["colis", "livraison", "retard"],
             "technique": ["mot de passe", "connexion", "bug"]}
REPONSES = {"facturation": "Le service facturation vous répond sous 48 h.",
            "livraison": "Voici le lien de suivi de votre colis.",
            "technique": "Le support technique prend en charge votre demande.",
            "humain": "Un conseiller va lire votre message."}

def classer(etat: Demande) -> dict:
    texte = etat["texte"].lower()
    for categorie, mots in MOTS_CLES.items():
        if any(mot in texte for mot in mots):
            return {"categorie": categorie}
    return {"categorie": "autre"}

def router(etat: Demande) -> Literal["facturation", "livraison", "technique", "humain"]:
    return etat["categorie"] if etat["categorie"] in MOTS_CLES else "humain"

def fabrique(nom):
    return lambda etat: {"reponse": REPONSES[nom]}

constructeur = StateGraph(Demande)
constructeur.add_node(classer)
for nom in REPONSES:
    constructeur.add_node(nom, fabrique(nom))
    constructeur.add_edge(nom, END)
constructeur.add_edge(START, "classer")
constructeur.add_conditional_edges("classer", router, list(REPONSES))
app = constructeur.compile()
for texte in ["Ma facture est fausse", "Mon colis a du retard", "Je veux changer de mot de passe"]:
    print(app.invoke({"texte": texte, "categorie": "", "reponse": ""})["reponse"])
```

```text
Le service facturation vous répond sous 48 h.
Voici le lien de suivi de votre colis.
Le support technique prend en charge votre demande.
```

### Exercice 2 — Tester un routeur seul

Une fonction de routage est une fonction Python ordinaire. Écrivez trois assertions qui testent `niveau_de_risque` (montants 0, 500 et 501) sans construire de graphe.

```solution-python
def niveau_de_risque(etat):
    return "élevé" if etat["montant"] > 500 else "faible"

assert niveau_de_risque({"montant": 0}) == "faible"
assert niveau_de_risque({"montant": 500}) == "faible"     # la limite est exclue
assert niveau_de_risque({"montant": 501}) == "élevé"
print("3 tests réussis")
```

```text
3 tests réussis
```
"""

M2_L2 = r"""
## Une boucle, c'est une arête qui revient en arrière

Contrairement à une chaîne, un graphe LangGraph peut contenir des **cycles** : une arête (souvent conditionnelle) qui renvoie vers un nœud déjà exécuté. C'est ainsi que l'on construit les motifs les plus utiles des agents :

- **générer puis vérifier** : rédiger, contrôler, réécrire si nécessaire ;
- **agir puis observer** : le modèle demande un outil, on l'exécute, le modèle relit le résultat (leçon 3.1) ;
- **redemander** : poser une question tant que l'information manque.

Toute boucle a besoin d'une **condition d'arrêt**. Le danger d'une boucle mal bornée n'est pas seulement un programme qui ne s'arrête pas : avec un LLM, chaque tour coûte du temps et de l'argent.

## Générer, vérifier, recommencer

Le rédacteur ci-dessous est un double de test : il produit un brouillon de plus en plus complet. Le vérificateur liste les défauts. La boucle s'arrête quand le brouillon est valide **ou** quand le nombre maximal de tentatives est atteint : c'est la **double condition d'arrêt**, à toujours prévoir.

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

BROUILLONS = ["Votre colis arrive.",
              "Bonjour, votre colis arrive jeudi.",
              "Bonjour, votre colis CMD-1042 arrive jeudi. Cordialement."]
MAX_TENTATIVES = 3

class Redaction(TypedDict):
    tentative: int
    brouillon: str
    defauts: list[str]
    journal: Annotated[list[str], operator.add]

def rediger(etat: Redaction) -> dict:
    texte = BROUILLONS[min(etat["tentative"], len(BROUILLONS) - 1)]
    return {"tentative": etat["tentative"] + 1, "brouillon": texte,
            "journal": [f"tentative {etat['tentative'] + 1}"]}

def verifier(etat: Redaction) -> dict:
    defauts = []
    if not etat["brouillon"].startswith("Bonjour"):
        defauts.append("salutation absente")
    if "CMD-" not in etat["brouillon"]:
        defauts.append("numéro de commande absent")
    return {"defauts": defauts, "journal": [f"défauts : {defauts or 'aucun'}"]}

def continuer(etat: Redaction) -> str:
    if not etat["defauts"]:
        return "valide"
    if etat["tentative"] >= MAX_TENTATIVES:
        return "abandon"
    return "recommencer"

constructeur = StateGraph(Redaction)
constructeur.add_node(rediger)
constructeur.add_node(verifier)
constructeur.add_node("escalader", lambda etat: {"journal": ["transmis à un conseiller"]})
constructeur.add_edge(START, "rediger")
constructeur.add_edge("rediger", "verifier")
constructeur.add_conditional_edges("verifier", continuer,
                                   {"valide": END, "recommencer": "rediger", "abandon": "escalader"})
constructeur.add_edge("escalader", END)
app = constructeur.compile()

resultat = app.invoke({"tentative": 0, "brouillon": "", "defauts": [], "journal": []})
print("\n".join(resultat["journal"]))
print("Final :", resultat["brouillon"])
```

```text
tentative 1
défauts : ['salutation absente', 'numéro de commande absent']
tentative 2
défauts : ['numéro de commande absent']
tentative 3
défauts : aucun
Final : Bonjour, votre colis CMD-1042 arrive jeudi. Cordialement.
```

Remarquez la branche `abandon` : quand la qualité n'est pas atteinte, on ne boucle pas éternellement, on **escalade** vers un humain. C'est un garde-fou métier, distinct du garde-fou technique qui suit.

## Le garde-fou technique : la limite de récursion

LangGraph compte les **super-étapes**. Au-delà d'une limite, l'exécution s'arrête avec l'exception `GraphRecursionError`. La limite se règle à l'appel, dans la configuration : `{"recursion_limit": n}`. Voici une boucle volontairement sans condition d'arrêt :

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.errors import GraphRecursionError

class Compteur(TypedDict):
    n: int

constructeur = StateGraph(Compteur)
constructeur.add_node("incrementer", lambda etat: {"n": etat["n"] + 1})
constructeur.add_edge(START, "incrementer")
constructeur.add_conditional_edges("incrementer", lambda etat: "incrementer", ["incrementer", END])
app = constructeur.compile()
try:
    app.invoke({"n": 0}, {"recursion_limit": 5})
except GraphRecursionError as erreur:
    print(str(erreur).splitlines()[0])
```

```text
Recursion limit of 5 reached without hitting a stop condition. You can increase the limit by setting the `recursion_limit` config key.
```

La valeur par défaut de cette limite dépend de la version ; ne comptez pas dessus et fixez-la explicitement quand le nombre d'étapes est prévisible. Mais retenez surtout ceci : **la limite de récursion est un filet de sécurité, pas une condition d'arrêt**. Elle interrompt brutalement le graphe par une exception ; une condition d'arrêt dans l'état (compteur, budget, qualité atteinte) produit une fin propre et une réponse utile.

## Compter les étapes dans l'état

Pour savoir combien de tours il reste, le plus simple est de tenir un compteur dans l'état, comme `tentative` ci-dessus. On peut aussi plafonner un **budget** : nombre d'appels au modèle, nombre d'outils exécutés, jetons consommés (formation LLM). Le routeur compare alors l'état au budget.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Recherche(TypedDict):
    question: str
    pages_lues: int
    trouve: bool

PAGES = {1: "horaires", 2: "tarifs", 3: "retours et remboursements", 4: "garantie"}

def lire_page(etat: Recherche) -> dict:
    page = etat["pages_lues"] + 1
    trouve = etat["question"] in PAGES.get(page, "")
    print(f"page {page} : {PAGES.get(page, '(vide)')}")
    return {"pages_lues": page, "trouve": trouve}

def suite(etat: Recherche) -> str:
    if etat["trouve"] or etat["pages_lues"] >= 3:     # budget : 3 pages au plus
        return END
    return "lire_page"

constructeur = StateGraph(Recherche)
constructeur.add_node(lire_page)
constructeur.add_edge(START, "lire_page")
constructeur.add_conditional_edges("lire_page", suite, ["lire_page", END])
app = constructeur.compile()
print(app.invoke({"question": "remboursement", "pages_lues": 0, "trouve": False}))
print(app.invoke({"question": "garantie", "pages_lues": 0, "trouve": False}))
```

```text
page 1 : horaires
page 2 : tarifs
page 3 : retours et remboursements
{'question': 'remboursement', 'pages_lues': 3, 'trouve': True}
page 1 : horaires
page 2 : tarifs
page 3 : retours et remboursements
{'question': 'garantie', 'pages_lues': 3, 'trouve': False}
```

La seconde recherche échoue proprement : la garantie est en page 4, au-delà du budget. L'état final (`trouve: False`) permet au reste de l'application de réagir, par exemple en transmettant à un humain.

## Combien de super-étapes consomme une boucle ?

Chaque passage dans un nœud compte pour une super-étape (les nœuds parallèles d'une même super-étape ne comptent qu'une fois). S'y ajoute la super-étape d'**entrée**, celle où l'entrée est écrite dans l'état depuis `START`. Un graphe qui traverse *n* nœuds l'un après l'autre a donc besoin d'une limite d'au moins *n* + 1. Vérifions-le sur une boucle `rediger → verifier` qui fait trois tours, soit six nœuds traversés :

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.errors import GraphRecursionError

class Redaction(TypedDict):
    tour: int

constructeur = StateGraph(Redaction)
constructeur.add_node("rediger", lambda etat: {"tour": etat["tour"] + 1})
constructeur.add_node("verifier", lambda etat: {})
constructeur.add_edge(START, "rediger")
constructeur.add_edge("rediger", "verifier")
constructeur.add_conditional_edges("verifier", lambda etat: END if etat["tour"] >= 3 else "rediger",
                                   ["rediger", END])
app = constructeur.compile()
for limite in (6, 7):
    try:
        print(limite, "->", app.invoke({"tour": 0}, {"recursion_limit": limite}))
    except GraphRecursionError:
        print(limite, "-> GraphRecursionError")
```

```text
6 -> GraphRecursionError
7 -> {'tour': 3}
```

Avec une limite de 6, le graphe est interrompu juste avant la fin. Gardez une marge et préférez un compteur explicite dans l'état.

## À retenir

- Une boucle est une arête, souvent conditionnelle, qui revient vers un nœud déjà exécuté.
- Toute boucle a une **double condition d'arrêt** : objectif atteint **ou** budget épuisé (tentatives, pages, appels).
- Prévoyez une sortie de secours (escalade vers un humain) plutôt qu'un échec muet.
- `recursion_limit` (dans la configuration de l'appel) lève `GraphRecursionError` : c'est un filet de sécurité, pas une logique métier.
- Chaque nœud traversé consomme une super-étape, plus une pour l'entrée : *n* nœuds en séquence demandent une limite d'au moins *n* + 1.

## Exercices

### Exercice 1 — Calculer la limite

Une boucle passe par trois nœuds à chaque tour (`planifier → agir → observer`) et doit pouvoir faire 4 tours, plus un nœud final `conclure`. Quelle est la plus petite limite de récursion qui laisse le graphe se terminer ? Vérifiez en exécutant le graphe avec cette limite, puis avec une unité de moins.

```solution-python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.errors import GraphRecursionError

class Etat(TypedDict):
    tour: int

constructeur = StateGraph(Etat)
constructeur.add_node("planifier", lambda etat: {})
constructeur.add_node("agir", lambda etat: {})
constructeur.add_node("observer", lambda etat: {"tour": etat["tour"] + 1})
constructeur.add_node("conclure", lambda etat: {})
constructeur.add_edge(START, "planifier")
constructeur.add_edge("planifier", "agir")
constructeur.add_edge("agir", "observer")
constructeur.add_conditional_edges("observer",
                                   lambda etat: "conclure" if etat["tour"] >= 4 else "planifier",
                                   ["planifier", "conclure"])
constructeur.add_edge("conclure", END)
app = constructeur.compile()

for limite in (14, 13):
    try:
        print(limite, "->", app.invoke({"tour": 0}, {"recursion_limit": limite}))
    except GraphRecursionError:
        print(limite, "-> GraphRecursionError")
```

```text
14 -> {'tour': 4}
13 -> GraphRecursionError
```

```solution-text
4 tours × 3 nœuds = 12 nœuds, plus « conclure » = 13 nœuds traversés, plus la super-étape d'entrée : 14.
Avec une limite de 14, le graphe se termine ; avec 13, il est interrompu juste avant « conclure ».
```

### Exercice 2 — Ajouter un budget

Modifiez la recherche de la leçon pour que le budget de pages soit une clé `budget` de l'état (au lieu de la constante 3). Cherchez « garantie » avec un budget de 4.

```solution-python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Recherche(TypedDict):
    question: str
    pages_lues: int
    budget: int
    trouve: bool

PAGES = {1: "horaires", 2: "tarifs", 3: "retours et remboursements", 4: "garantie"}

def lire_page(etat: Recherche) -> dict:
    page = etat["pages_lues"] + 1
    return {"pages_lues": page, "trouve": etat["question"] in PAGES.get(page, "")}

def suite(etat: Recherche) -> str:
    return END if etat["trouve"] or etat["pages_lues"] >= etat["budget"] else "lire_page"

constructeur = StateGraph(Recherche)
constructeur.add_node(lire_page)
constructeur.add_edge(START, "lire_page")
constructeur.add_conditional_edges("lire_page", suite, ["lire_page", END])
app = constructeur.compile()
print(app.invoke({"question": "garantie", "pages_lues": 0, "budget": 4, "trouve": False}))
```

```text
{'question': 'garantie', 'pages_lues': 4, 'budget': 4, 'trouve': True}
```
"""

M2_L3 = r"""
## Découper un grand graphe

Quand un graphe grossit, on le découpe en **sous-graphes** : des graphes compilés utilisés comme nœuds d'un graphe parent. Les avantages sont ceux des fonctions en programmation :

- chaque sous-graphe se **teste seul** ;
- une équipe peut développer un sous-graphe (par exemple « relecture ») sans connaître le reste ;
- c'est la brique de base des systèmes **multi-agents** : chaque agent est souvent un sous-graphe (leçon 4.3).

Il existe deux façons de brancher un sous-graphe, selon que les deux graphes partagent ou non leurs clés d'état.

## Cas 1 : des clés partagées, le sous-graphe comme nœud

Si le sous-graphe et le parent ont des clés en commun, on passe directement le sous-graphe **compilé** à `add_node`. Le sous-graphe reçoit l'état du parent, s'exécute entièrement, et ses valeurs finales pour les clés communes sont renvoyées au parent comme mise à jour.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Texte(TypedDict):
    texte: str
    remarques: str

# --- sous-graphe « relecture »
def corriger(etat: Texte) -> dict:
    return {"texte": etat["texte"].replace("recu", "reçu").replace("ca ", "ça ")}

def signer(etat: Texte) -> dict:
    return {"texte": etat["texte"] + " — Service client", "remarques": "relu"}

sous = StateGraph(Texte)
sous.add_node(corriger)
sous.add_node(signer)
sous.add_edge(START, "corriger")
sous.add_edge("corriger", "signer")
relecture = sous.compile()

# --- graphe parent
def rediger(etat: Texte) -> dict:
    return {"texte": "Nous avons bien recu votre demande, ca avance."}

parent = StateGraph(Texte)
parent.add_node(rediger)
parent.add_node("relecture", relecture)          # un graphe compilé utilisé comme nœud
parent.add_edge(START, "rediger")
parent.add_edge("rediger", "relecture")
parent.add_edge("relecture", END)
app = parent.compile()
print(app.invoke({"texte": "", "remarques": ""}))
print(app.get_graph(xray=True).draw_mermaid(with_styles=False).expandtabs(4))
```

```text
{'texte': 'Nous avons bien reçu votre demande, ça avance. — Service client', 'remarques': 'relu'}
graph TD;
    __start__ --> rediger;
    rediger --> relecture\3acorriger;
    relecture\3asigner --> __end__;
    subgraph relecture
    relecture\3acorriger --> relecture\3asigner;
    end

```

Avec `get_graph(xray=True)`, le dessin montre l'intérieur du sous-graphe (bloc `subgraph`). Les noms internes sont préfixés par le nom du nœud parent ; le caractère `:` y est encodé en `\3a`.

## Le piège des réducteurs partagés

Le sous-graphe renvoie au parent les valeurs **finales** de ses clés, pas seulement ce qu'il a ajouté. Si une clé partagée a un réducteur d'ajout, le contenu reçu du parent est donc ajouté **une seconde fois**. Démonstration :

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START

class Etat(TypedDict):
    journal: Annotated[list[str], operator.add]

sous = StateGraph(Etat)
sous.add_node("verifier", lambda etat: {"journal": ["sous-graphe : vérifié"]})
sous.add_edge(START, "verifier")

parent = StateGraph(Etat)
parent.add_node("preparer", lambda etat: {"journal": ["parent : préparé"]})
parent.add_node("relecture", sous.compile())
parent.add_edge(START, "preparer")
parent.add_edge("preparer", "relecture")
print(parent.compile().invoke({"journal": []}))
```

```text
{'journal': ['parent : préparé', 'parent : préparé', 'sous-graphe : vérifié']}
```

« parent : préparé » apparaît deux fois. Avec `add_messages`, ce problème ne se pose pas pour les messages, car un message déjà présent (même `id`) est remplacé et non dupliqué. Pour les autres listes, deux solutions : donner au sous-graphe ses **propres clés** (cas 2), ou écrire un réducteur qui ignore les doublons.

## Cas 2 : des schémas différents, le sous-graphe appelé dans un nœud

Quand le sous-graphe a son propre schéma, on l'appelle **depuis un nœud** du parent, qui fait la traduction dans les deux sens. Le sous-graphe ne voit que ce qu'on lui transmet : c'est aussi une bonne pratique d'**isolation** (un agent n'a pas à lire tout l'état du système).

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

# --- sous-graphe « analyse », avec son propre schéma
class Analyse(TypedDict):
    phrase: str
    mots: int
    ton: str

def compter(etat: Analyse) -> dict:
    return {"mots": len(etat["phrase"].split())}

def evaluer_ton(etat: Analyse) -> dict:
    negatifs = ("inadmissible", "furieux", "honte")
    return {"ton": "mécontent" if any(m in etat["phrase"].lower() for m in negatifs) else "neutre"}

sous = StateGraph(Analyse)
sous.add_node(compter)
sous.add_node(evaluer_ton)
sous.add_edge(START, "compter")
sous.add_edge("compter", "evaluer_ton")
sous.add_edge("evaluer_ton", END)
analyse = sous.compile()

# --- graphe parent
class Ticket(TypedDict):
    texte: str
    journal: Annotated[list[str], operator.add]

def analyser(etat: Ticket) -> dict:
    resultat = analyse.invoke({"phrase": etat["texte"], "mots": 0, "ton": ""})   # traduction aller
    return {"journal": [f"{resultat['mots']} mots, ton {resultat['ton']}"]}        # traduction retour

parent = StateGraph(Ticket)
parent.add_node(analyser)
parent.add_edge(START, "analyser")
parent.add_edge("analyser", END)
app = parent.compile()
print(app.invoke({"texte": "Colis perdu, c'est inadmissible !", "journal": ["reçu"]}))
```

```text
{'texte': "Colis perdu, c'est inadmissible !", 'journal': ['reçu', '5 mots, ton mécontent']}
```

| | Sous-graphe comme nœud | Sous-graphe appelé dans un nœud |
|---|---|---|
| Schémas | clés communes | schémas libres |
| Traduction de l'état | automatique | écrite à la main |
| Isolation | le sous-graphe voit tout l'état | il ne voit que ce qu'on lui passe |
| Piège | réducteurs d'ajout dupliqués | oublier une clé au retour |

## Voir l'intérieur pendant l'exécution

Par défaut, `stream` ne montre que les nœuds du graphe parent. Avec `subgraphs=True`, il produit des couples `(espace_de_noms, mise_à_jour)` : l'espace de noms est vide `()` pour le parent et contient le nom du nœud qui héberge le sous-graphe, suivi d'un identifiant de tâche, pour les étapes internes. On n'affiche ici que la partie avant `:`, l'identifiant changeant à chaque exécution.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Texte(TypedDict):
    texte: str

sous = StateGraph(Texte)
sous.add_node("corriger", lambda etat: {"texte": etat["texte"].capitalize()})
sous.add_node("signer", lambda etat: {"texte": etat["texte"] + " — Service client"})
sous.add_edge(START, "corriger")
sous.add_edge("corriger", "signer")

parent = StateGraph(Texte)
parent.add_node("rediger", lambda etat: {"texte": "votre demande est enregistrée."})
parent.add_node("relecture", sous.compile())
parent.add_edge(START, "rediger")
parent.add_edge("rediger", "relecture")
parent.add_edge("relecture", END)

for espace, maj in parent.compile().stream({"texte": ""}, subgraphs=True):
    origine = espace[0].split(":")[0] if espace else "parent"
    print(f"{origine:<9}", maj)
```

```text
parent    {'rediger': {'texte': 'votre demande est enregistrée.'}}
relecture {'corriger': {'texte': 'Votre demande est enregistrée.'}}
relecture {'signer': {'texte': 'Votre demande est enregistrée. — Service client'}}
parent    {'relecture': {'texte': 'Votre demande est enregistrée. — Service client'}}
```

## À retenir

- Un **sous-graphe** est un graphe compilé utilisé dans un autre graphe : testable seul, réutilisable, base des multi-agents.
- Clés communes : `add_node("nom", sous_graphe_compile)` ; l'état est transmis et renvoyé automatiquement.
- Le sous-graphe renvoie ses valeurs **finales** : une liste à réducteur d'ajout partagée est dupliquée.
- Schémas différents : appelez `sous_graphe.invoke(...)` dans un nœud et traduisez l'état à l'aller et au retour.
- `get_graph(xray=True)` dessine l'intérieur ; `stream(..., subgraphs=True)` diffuse les étapes internes.

## Exercices

### Exercice 1 — Corriger la duplication

Reprenez la démonstration du piège des réducteurs. Corrigez-la en donnant au sous-graphe sa propre clé `controle: str` et en appelant le sous-graphe depuis un nœud `relecture` du parent, qui ajoute `"sous-graphe : " + controle` au journal. Le journal final ne doit contenir chaque entrée qu'une fois.

```solution-python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START

class EtatSous(TypedDict):
    controle: str

sous = StateGraph(EtatSous)
sous.add_node("verifier", lambda etat: {"controle": "vérifié"})
sous.add_edge(START, "verifier")
verification = sous.compile()

class Etat(TypedDict):
    journal: Annotated[list[str], operator.add]

def relecture(etat: Etat) -> dict:
    resultat = verification.invoke({"controle": ""})
    return {"journal": ["sous-graphe : " + resultat["controle"]]}

parent = StateGraph(Etat)
parent.add_node("preparer", lambda etat: {"journal": ["parent : préparé"]})
parent.add_node(relecture)
parent.add_edge(START, "preparer")
parent.add_edge("preparer", "relecture")
print(parent.compile().invoke({"journal": []}))
```

```text
{'journal': ['parent : préparé', 'sous-graphe : vérifié']}
```

### Exercice 2 — Choisir le branchement

Pour chaque cas, choisissez « sous-graphe comme nœud » ou « appelé dans un nœud » : (a) un agent de recherche qui ne doit voir que la question, pas les données personnelles du client présentes dans l'état ; (b) une étape de relecture qui travaille sur la même clé `texte` que le parent ; (c) un sous-graphe réutilisé par trois graphes parents aux schémas différents.

```solution-text
(a) Appelé dans un nœud : on ne lui transmet que la question (isolation des données personnelles).
(b) Comme nœud : la clé « texte » est commune, la transmission est automatique (et ce n'est pas une liste à réducteur d'ajout).
(c) Appelé dans un nœud : chaque parent écrit sa propre traduction vers le schéma du sous-graphe.
```
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("multiple", "Quels besoins justifient de passer d'une chaîne linéaire à un graphe LangGraph ?", None,
     ["Recommencer une étape tant qu'une vérification échoue", "Traduire un texte en une seule étape",
      "Suspendre le flux en attendant la décision d'un humain", "Reprendre un traitement après une panne"], [0, 2, 3],
     "Boucles, attente humaine et reprise demandent un contrôle du flux et un état sauvegardé : c'est le rôle d'un graphe. Une traduction en une étape est une ligne droite, une chaîne LCEL suffit."),
    ("single", "Que doit renvoyer un nœud LangGraph ?", None,
     ["L'état complet, recopié et modifié", "Le nom du nœud suivant",
      "Un dictionnaire contenant seulement les clés qu'il modifie", "Rien : il modifie l'état en place"], [2],
     "Un nœud renvoie une mise à jour partielle. LangGraph l'applique à l'état (avec les réducteurs), l'enregistre et la diffuse. Modifier l'état en place contourne ce mécanisme."),
    ("single", "Que se passe-t-il si un nœud renvoie {\"txt\": \"...\"} alors que l'état ne déclare pas de clé « txt » ?", None,
     ["La clé est ajoutée à l'état", "Le graphe s'arrête à ce nœud",
      "Une erreur InvalidUpdateError est levée", "La valeur est ignorée, sans erreur"], [3],
     "Avec la version utilisée, une clé absente du schéma est simplement ignorée : l'état n'est pas modifié et aucune erreur n'apparaît. C'est pourquoi une faute de frappe dans un nom de clé doit être détectée par des tests."),
    ("single", "À quoi servent START et END ?", None,
     ["À mesurer la durée d'exécution", "À marquer le point d'entrée et la sortie du graphe",
      "À démarrer et arrêter le serveur", "À déclarer les nœuds parallèles"], [1],
     "START et END sont des nœuds virtuels : add_edge(START, \"a\") désigne le premier nœud, et une arête vers END termine l'exécution."),
    ("single", "Quel est l'état final ?", "class Etat(TypedDict):\n    vus: Annotated[list[str], operator.add]\n\n# entrée : {\"vus\": [\"x\"]}\n# nœud a renvoie {\"vus\": [\"a\"]}, puis nœud b renvoie {\"vus\": [\"b\"]}",
     ["{'vus': ['b']}", "{'vus': ['a', 'b']}", "{'vus': ['x', 'a', 'b']}", "{'vus': [['x'], ['a'], ['b']]}"], [2],
     "Le réducteur operator.add concatène l'ancienne liste et la nouvelle : ['x'] + ['a'] + ['b']. Sans réducteur, seule la dernière valeur ['b'] resterait."),
    ("true_false", "Deux nœuds exécutés dans la même super-étape peuvent écrire la même clé sans réducteur : la dernière valeur l'emporte.", None,
     ["Vrai", "Faux"], [1],
     "Sans réducteur, LangGraph ne sait pas combiner deux valeurs reçues dans la même super-étape et lève InvalidUpdateError. Il faut déclarer un réducteur avec Annotated."),
    ("single", "Que fait add_messages quand il reçoit un message dont l'id existe déjà dans l'historique ?", None,
     ["Il l'ajoute en double", "Il ignore le nouveau message", "Il lève une erreur", "Il remplace l'ancien message"], [3],
     "add_messages ajoute les messages nouveaux, remplace ceux qui ont le même id et supprime ceux visés par RemoveMessage. C'est ce qui permet de corriger un message existant."),
    ("single", "Quelle est la différence entre stream_mode=\"updates\" et stream_mode=\"values\" ?", None,
     ["Aucune, ce sont deux noms pour le même mode", "\"updates\" diffuse la mise à jour de chaque nœud, \"values\" l'état complet après chaque super-étape",
      "\"updates\" ne fonctionne qu'avec un point de contrôle", "\"values\" ne diffuse que l'état final"], [1],
     "Le mode \"updates\" produit {nom_du_nœud: mise_à_jour} ; le mode \"values\" produit l'état complet, y compris l'entrée initiale, après chaque super-étape."),
    ("multiple", "Que permettent input_schema et output_schema ?", None,
     ["Cacher à l'appelant les clés de travail internes", "Accélérer l'exécution des nœuds",
      "Définir ce que l'appelant fournit et ce qu'il reçoit", "Remplacer les réducteurs"], [0, 2],
     "L'appelant fournit l'entrée selon input_schema et reçoit seulement les clés d'output_schema ; les brouillons et compteurs internes restent privés. Cela ne change ni la vitesse ni les réducteurs."),
    ("single", "Que renvoie app.get_graph().draw_mermaid() ?", None,
     ["Une image PNG du graphe", "La liste des états successifs",
      "Un texte décrivant le graphe en langage Mermaid", "Le code Python du graphe"], [2],
     "draw_mermaid() produit un texte Mermaid (flèches --> pour les arêtes simples, -.-> pour les conditionnelles) que de nombreux outils savent dessiner. C'est un outil de vérification des liaisons."),
]

QUIZ_M2 = [
    ("single", "Que doit renvoyer la fonction de routage d'une arête conditionnelle ?", None,
     ["Le nom du nœud suivant (ou END), ou une clé de la table de correspondance", "Une mise à jour de l'état",
      "True ou False", "Un nouvel état complet"], [0],
     "Le routeur lit l'état et désigne la suite : un nom de nœud, END, ou une valeur traduite en nom de nœud par le dictionnaire passé en troisième argument."),
    ("multiple", "Pourquoi déclarer les destinations possibles d'une arête conditionnelle (liste, dictionnaire ou Literal) ?", None,
     ["Pour que compile() vérifie les noms de nœuds", "Pour que draw_mermaid() dessine les flèches",
      "Pour rendre le routage plus rapide", "Pour que les nœuds de destination s'exécutent en parallèle"], [0, 1],
     "Sans déclaration, LangGraph ne connaît pas les cibles à l'avance : ni vérification, ni dessin fiable. La déclaration ne change ni la vitesse ni le parallélisme."),
    ("single", "Que renvoie un nœud qui veut à la fois mettre à jour l'état et choisir le nœud suivant ?", None,
     ["Un tuple (mise_à_jour, nom)", "interrupt(nom)", "Send(nom, mise_à_jour)", "Command(update=..., goto=...)"], [3],
     "Command combine une mise à jour et une destination. Send sert au parallélisme (module 5) et interrupt à l'intervention humaine (module 4)."),
    ("true_false", "La limite de récursion (recursion_limit) est une bonne façon d'arrêter normalement une boucle.", None,
     ["Vrai", "Faux"], [1],
     "Elle lève GraphRecursionError : c'est un filet de sécurité. Une boucle doit s'arrêter par une condition explicite dans l'état (objectif atteint ou budget épuisé), qui donne une fin propre."),
    ("single", "Où règle-t-on la limite de récursion ?", None,
     ["Dans le TypedDict de l'état", "Dans add_edge",
      "Dans la configuration de l'appel : invoke(entree, {\"recursion_limit\": 10})", "Dans une variable d'environnement obligatoire"], [2],
     "recursion_limit est une clé de la configuration passée à invoke ou stream. Fixez-la explicitement plutôt que de dépendre de la valeur par défaut."),
    ("single", "Un graphe ne contient qu'une boucle « rediger → verifier » qui fait 3 tours avant de se terminer. Quelle est la plus petite recursion_limit qui le laisse finir ?", None,
     ["3", "6", "7", "9"], [2],
     "Chaque nœud traversé consomme une super-étape (2 nœuds × 3 tours = 6), et l'écriture de l'entrée depuis START en consomme une de plus : 7. Avec 6, GraphRecursionError est levée juste avant la fin."),
    ("multiple", "Quelles conditions d'arrêt sont adaptées à une boucle « générer puis vérifier » ?", None,
     ["Le brouillon ne présente plus de défaut", "Le nombre maximal de tentatives est atteint",
      "Aucune : la limite de récursion s'en charge", "Le budget d'appels au modèle est épuisé"], [0, 1, 3],
     "Une boucle a une double condition d'arrêt : objectif atteint ou budget épuisé (tentatives, appels). S'en remettre à la limite de récursion produit une exception au lieu d'une fin propre."),
    ("single", "Un sous-graphe et son parent partagent la clé journal: Annotated[list[str], operator.add]. Le parent contient [\"préparé\"] et le sous-graphe ajoute [\"vérifié\"]. Quel journal obtient le parent ?", None,
     ["['préparé', 'vérifié']", "['préparé', 'préparé', 'vérifié']", "['vérifié']", "['préparé']"], [1],
     "Le sous-graphe renvoie la valeur finale de la clé, ['préparé', 'vérifié'], que le réducteur ajoute à ['préparé'] : l'entrée du parent est dupliquée."),
    ("single", "Quand faut-il appeler un sous-graphe depuis un nœud plutôt que l'ajouter directement comme nœud ?", None,
     ["Quand son schéma d'état est différent de celui du parent", "Quand il partage toutes ses clés avec le parent",
      "Jamais, les deux méthodes sont équivalentes", "Quand il ne contient qu'un seul nœud"], [0],
     "Avec des schémas différents, un nœud du parent traduit l'état à l'aller et au retour. Cela permet aussi d'isoler le sous-graphe en ne lui transmettant que le nécessaire."),
    ("single", "Que produit app.stream(entree, subgraphs=True) ?", None,
     ["Uniquement les étapes des sous-graphes", "Une image de chaque sous-graphe",
      "Des couples (espace_de_noms, mise_à_jour) pour le parent et les sous-graphes", "L'état final de chaque sous-graphe, sans les étapes"], [2],
     "Avec subgraphs=True, chaque élément est un couple : l'espace de noms vaut () pour le parent et désigne le nœud hôte pour les étapes internes d'un sous-graphe."),
]

MODULES = [
    {
        "position": 1,
        "title": "Penser en graphes",
        "description": "Pourquoi des graphes, StateGraph, nœuds, arêtes, START/END et état typé avec réducteurs.",
        "status": "published",
        "lessons": [
            ("chaines-et-graphes", "Des chaînes aux graphes",
             "Contrôle, boucles et état explicite : ce que LangGraph apporte aux chaînes linéaires.", M1_L1, 22),
            ("stategraph-noeuds-aretes", "StateGraph, nœuds et arêtes",
             "Construire, compiler, exécuter et visualiser un premier graphe.", M1_L2, 24),
            ("etat-et-reducteurs", "L'état typé et les réducteurs",
             "TypedDict, Annotated, réducteurs, add_messages, MessagesState et schémas d'entrée-sortie.", M1_L3, 26),
        ],
        "quiz": ("Quiz — Penser en graphes", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Contrôler le flux",
        "description": "Arêtes conditionnelles, routage, Command, boucles bornées, limite de récursion et sous-graphes.",
        "status": "published",
        "lessons": [
            ("aretes-conditionnelles", "Arêtes conditionnelles et routage",
             "Choisir la suite selon l'état, table de correspondance et Command.", M2_L1, 24),
            ("boucles-et-recursion", "Boucles et limite de récursion",
             "Générer-vérifier, double condition d'arrêt, budget et GraphRecursionError.", M2_L2, 24),
            ("sous-graphes", "Les sous-graphes",
             "Composer des graphes, partager ou traduire l'état, observer l'intérieur.", M2_L3, 24),
        ],
        "quiz": ("Quiz — Contrôler le flux", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Outils, persistance et reprise",
        "description": "ToolNode et tools_condition, points de contrôle, threads, reprise après erreur et retour en arrière.",
        "status": "published",
        "lessons": [
            ("outils-toolnode", "Appeler des outils",
             "Un modèle factice qui demande des outils, ToolNode, tools_condition et erreurs d'outils.", _m35.M3_L1, 26),
            ("points-de-controle-threads", "Points de contrôle et threads",
             "InMemorySaver, thread_id, état sauvegardé et conversations à plusieurs tours.", _m35.M3_L2, 24),
            ("reprise-et-retour-arriere", "Reprise après erreur et retour en arrière",
             "Reprendre après une panne, RetryPolicy, historique, rejouer et bifurquer.", _m35.M3_L3, 26),
        ],
        "quiz": ("Quiz — Outils, persistance et reprise", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Humain, streaming et multi-agents",
        "description": "Interruptions et validation humaine, diffusion des étapes, superviseur et transferts entre agents.",
        "status": "published",
        "lessons": [
            ("intervention-humaine", "L'humain dans la boucle",
             "interrupt, Command(resume=...), approuver, refuser ou corriger.", _m35.M4_L1, 26),
            ("streaming", "Diffuser l'exécution en continu",
             "Les modes updates, values, custom et messages, combinés ou non.", _m35.M4_L2, 22),
            ("multi-agents", "Plusieurs agents qui coopèrent",
             "Superviseur, transferts avec Command, agents en sous-graphes.", _m35.M4_L3, 28),
        ],
        "quiz": ("Quiz — Humain, streaming et multi-agents", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Parallélisme, tests et production",
        "description": "Fan-out et Send, tests et débogage, passage en production, puis un mini-projet multi-agents.",
        "status": "published",
        "lessons": [
            ("parallelisme-send", "Parallélisme et Send",
             "Branches parallèles, map-reduce dynamique avec Send et déterminisme.", _m35.M5_L1, 24),
            ("tests-et-production", "Tester, déboguer et passer en production",
             "Tests avec doubles, Mermaid, persistance durable, observabilité et garde-fous.", _m35.M5_L2, 28),
            ("mini-projet-demandes-clients", "Mini-projet : traiter des demandes clients",
             "Classement, recherche, rédaction, validation humaine et reprise après erreur.", _m35.M5_L3, 36),
        ],
        "quiz": ("Quiz — Parallélisme, tests et production", _m35.QUIZ_M5),
    },
]
