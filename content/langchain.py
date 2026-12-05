"""Contenu de la formation « LangChain » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content langchain`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles, ```solution-python
pour les corrections (affichées repliées). Versions utilisées : Python 3.13, langchain-core 1.9.1,
langchain-text-splitters 1.2.0, langgraph 1.2.25, pydantic 2.13, scikit-learn 1.9, starlette 1.7.
Aucun accès réseau, aucun fournisseur de modèle : les modèles sont des doubles de test de
langchain_core (GenericFakeChatModel, FakeListChatModel…) ou de petites classes écrites dans la leçon,
toujours signalés comme tels. Les exemples de branchement d'un vrai fournisseur (paquet d'intégration
+ clé en variable d'environnement) ne sont pas exécutés et le texte le dit.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("langchain_m3_m5", _Path(__file__).with_name("langchain_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "langchain",
    "title": "LangChain",
    "subtitle": "Construire des applications avec des LLM.",
    "description": (
        "Cette formation vous apprend à construire de vraies applications autour des grands modèles de langage "
        "avec LangChain : modèles de chat et messages, gabarits de prompts, composition de chaînes avec LCEL, "
        "sorties structurées validées par Pydantic, découpage de documents, base vectorielle en mémoire et chaîne RAG. "
        "Vous donnerez ensuite des outils et une mémoire conversationnelle à vos assistants, les rendrez robustes "
        "(retries, solutions de repli), les testerez, les observerez et les exposerez derrière une API. "
        "Tout le code s'exécute sans réseau grâce aux modèles factices de LangChain, et un mini-projet final "
        "réunit RAG, outil et historique dans un assistant documentaire testé."
    ),
    "category": "Intelligence artificielle",
    "category_slug": "intelligence-artificielle",
    "topic": "LangChain",
    "cover_label": "LC",
    "level": "avance",
    "duration_minutes": 420,
    "objectives": [
        "Composer des chaînes de traitement (prompts, modèles, analyseurs, LCEL)",
        "Gérer la mémoire et les outils d'un assistant conversationnel",
        "Déployer une application : tests, observabilité, API et configuration",
    ],
    "prerequisites": [
        "Grands modèles de langage (LLM)",
        "Python à l'aise : fonctions, classes, dictionnaires ; notions d'asyncio utiles",
        "La formation « RAG : recherche augmentée » est recommandée pour le module 3",
    ],
    "status": "published",
    "is_premium": False,
    "position": 38,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas : modèles, messages et prompts
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Pourquoi un cadriciel pour les LLM ?

Dans la formation « Grands modèles de langage », vous avez appelé un modèle par HTTP, validé des sorties JSON et écrit à la main une boucle d'appels d'outils. Cela fonctionne, mais dès qu'une application grandit, les mêmes problèmes reviennent :

- chaque fournisseur (OpenAI, Anthropic, Mistral, Google, un modèle local…) a son propre format de requête et de réponse ;
- un prompt, une recherche documentaire, un appel au modèle et une validation forment une **chaîne** d'étapes qu'il faut relier, tester, relancer en cas d'erreur et observer ;
- les besoins transverses (diffusion progressive de la réponse, traitement par lots, journalisation, coûts) sont à recoder pour chaque projet.

**LangChain** est un **cadriciel** (en anglais *framework*) open source, en Python et en JavaScript, qui répond à ces besoins. Il apporte trois choses :

1. des **interfaces communes** : un modèle de chat, un gabarit de prompt, un outil, un moteur de recherche documentaire (*retriever*) s'utilisent tous de la même façon, quel que soit le fournisseur ;
2. un langage de **composition**, LCEL (*LangChain Expression Language*), qui assemble ces briques avec l'opérateur `|` ;
3. des **intégrations** prêtes à l'emploi avec des centaines de fournisseurs de modèles, de bases vectorielles et d'outils.

> LangChain n'est pas indispensable. Pour un unique appel à un modèle, le SDK du fournisseur suffit. Le cadriciel devient rentable quand l'application enchaîne plusieurs étapes, doit pouvoir changer de fournisseur ou être testée sans réseau.

## Les paquets de l'écosystème

LangChain n'est pas un seul paquet mais une famille. Comprendre qui fait quoi évite bien des erreurs d'installation.

| Paquet | Rôle |
|---|---|
| `langchain-core` | les abstractions de base : messages, modèles, prompts, analyseurs, Runnables et LCEL, outils, documents, base vectorielle en mémoire, modèles factices |
| `langchain` | les briques de plus haut niveau, notamment la création d'agents et une fonction pour instancier un modèle à partir de son nom |
| `langchain-openai`, `langchain-anthropic`, `langchain-mistralai`, `langchain-ollama`… | les **paquets d'intégration** : un par fournisseur, chacun fournit sa classe de modèle (`ChatOpenAI`, `ChatAnthropic`…) |
| `langchain-text-splitters` | le découpage de documents en passages |
| `langchain-community` | des intégrations maintenues par la communauté |
| `langgraph` | l'orchestration d'applications à états : agents, boucles, persistance des conversations |
| `langsmith` | le client du service de traçage et d'évaluation LangSmith |

Toute la formation repose sur `langchain-core` : c'est lui qui définit les interfaces que tous les autres paquets implémentent. Vous utiliserez aussi `langchain-text-splitters` (module 3) et `langgraph` (module 4).

## Une API qui évolue vite

LangChain change rapidement : des classes sont renommées, d'autres sont **dépréciées** (marquées comme vouées à disparaître) d'une version à l'autre, et beaucoup de tutoriels en ligne montrent d'anciennes façons de faire (`LLMChain`, `ConversationChain`, `ConversationBufferMemory`…). Cette formation a été écrite et exécutée avec les versions suivantes :

```python
from importlib.metadata import version

for paquet in ["langchain-core", "langchain-text-splitters", "langgraph", "pydantic"]:
    print(f"{paquet:26} {version(paquet)}")
```

```text
langchain-core             1.9.1
langchain-text-splitters   1.2.0
langgraph                  1.2.25
pydantic                   2.13.5
```

> Prenez l'habitude de vérifier une API dans **la version installée** avant de l'utiliser : `help(objet)`, `inspect.signature(fonction)`, et les avertissements `LangChainDeprecationWarning` affichés à l'exécution. La documentation en ligne décrit souvent la toute dernière version, qui n'est pas forcément la vôtre.

## Un premier modèle… factice

Ce bac à sable n'a pas accès à Internet ni à aucune clé d'API. Heureusement, `langchain-core` fournit des **modèles factices** (*fake models*) : des **doubles de test** qui respectent exactement l'interface d'un vrai modèle de chat, mais renvoient des réponses écrites à l'avance. Ils servent d'abord à **tester** une application sans réseau et sans coût ; ici, ils vous permettent d'exécuter réellement chaque exemple.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel

# Double de test : renvoie, dans l'ordre, les réponses fournies à l'avance.
modele = GenericFakeChatModel(messages=iter(["Bonjour ! Comment puis-je vous aider ?"]))

reponse = modele.invoke("Bonjour")
print(type(reponse).__name__)
print(reponse.content)
```

```text
AIMessage
Bonjour ! Comment puis-je vous aider ?
```

La méthode `invoke` envoie une entrée au modèle et renvoie un `AIMessage`, le message de l'assistant. **Un vrai modèle s'utilise exactement de la même façon** : seule la ligne de création change. Gardez toujours à l'esprit que la réponse ci-dessus n'a pas été « générée » : elle a été écrite dans le code.

Les principaux doubles de test de `langchain-core` :

| Classe | Comportement |
|---|---|
| `GenericFakeChatModel` | renvoie les messages d'un itérateur, un par appel ; sait diffuser la réponse mot par mot |
| `FakeListChatModel` | renvoie les réponses d'une liste, dans l'ordre, et recommence au début une fois la liste épuisée |
| `ParrotFakeChatModel` | renvoie le dernier message reçu (un « perroquet ») |
| `DeterministicFakeEmbedding` | produit des vecteurs de plongement pseudo-aléatoires mais reproductibles (module 3) |

## Brancher un vrai fournisseur

Pour passer à un vrai modèle, on installe le paquet d'intégration du fournisseur et on fournit la clé d'API par une **variable d'environnement**, jamais dans le code. Le bloc suivant n'est **pas exécuté** dans cette formation (pas de réseau, paquet non installé) ; il montre la forme générale.

```bash
pip install langchain-openai          # ou langchain-anthropic, langchain-mistralai, langchain-ollama…
export OPENAI_API_KEY="..."            # la clé reste hors du code et hors du dépôt Git
```

```python
# NON EXÉCUTÉ ICI : nécessite le paquet langchain-openai, une clé et un accès réseau.
from langchain_openai import ChatOpenAI

modele = ChatOpenAI(model="nom-du-modele", temperature=0)  # lit OPENAI_API_KEY dans l'environnement
print(modele.invoke("Bonjour").content)
```

Les autres intégrations suivent le même schéma : `ChatAnthropic` (paquet `langchain-anthropic`, variable `ANTHROPIC_API_KEY`), `ChatOllama` (paquet `langchain-ollama`, modèle exécuté localement, sans clé). Les noms de modèles, les paramètres disponibles et les tarifs changent souvent : reportez-vous à la documentation du fournisseur au moment où vous écrivez votre code.

## Une interface, plusieurs modèles

Puisque tous les modèles partagent la même interface, vous pouvez écrire votre logique **une seule fois** et lui passer le modèle en paramètre : un double de test dans vos tests, un vrai modèle en production.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel, ParrotFakeChatModel

def repondre(modele, question):
    '''Logique métier : ne dépend d'aucun fournisseur en particulier.'''
    return modele.invoke(question).content.strip()

modeles = {
    "liste": FakeListChatModel(responses=["Réponse préparée n° 1", "Réponse préparée n° 2"]),
    "perroquet": ParrotFakeChatModel(),
}
for nom, modele in modeles.items():
    print(f"{nom:10} -> {repondre(modele, 'Quels sont vos horaires ?')}")
```

```text
liste      -> Réponse préparée n° 1
perroquet  -> Quels sont vos horaires ?
```

Le perroquet renvoie la question elle-même : pratique pour vérifier **ce que reçoit** le modèle dans une chaîne complexe.

## À retenir

- LangChain fournit des **interfaces communes**, un langage de composition (**LCEL**) et des **intégrations** avec de nombreux fournisseurs.
- `langchain-core` contient les abstractions ; chaque fournisseur a son **paquet d'intégration** ; `langgraph` orchestre les applications à états.
- L'API évolue vite : vérifiez chaque fonction dans la **version installée** et surveillez les avertissements de dépréciation.
- Les **modèles factices** sont des doubles de test : même interface qu'un vrai modèle, réponses écrites à l'avance.
- Un vrai fournisseur se branche avec son paquet et une **clé en variable d'environnement**, jamais écrite dans le code.

## Exercices

### Exercice 1 — Choisir le bon paquet

Pour chaque besoin, indiquez le paquet à installer : (a) utiliser un modèle Claude d'Anthropic ; (b) découper des documents en passages ; (c) écrire un gabarit de prompt ; (d) conserver l'état d'une conversation entre deux requêtes d'un agent.

```solution-text
(a) langchain-anthropic, le paquet d'intégration du fournisseur (classe ChatAnthropic).
(b) langchain-text-splitters.
(c) langchain-core : ChatPromptTemplate et PromptTemplate y sont définis.
(d) langgraph, qui gère la persistance de l'état (on le verra au module 4).
```

### Exercice 2 — Un modèle qui se répète

Créez un `FakeListChatModel` avec les réponses « oui » et « non », appelez-le quatre fois avec la question « Est-il ouvert ? » et affichez les réponses sur une ligne. Que constatez-vous ?

```solution-python
from langchain_core.language_models.fake_chat_models import FakeListChatModel

modele = FakeListChatModel(responses=["oui", "non"])
reponses = [modele.invoke("Est-il ouvert ?").content for _ in range(4)]
print(reponses)
```

```text
['oui', 'non', 'oui', 'non']
```

Les réponses défilent dans l'ordre puis la liste recommence au début. Le modèle ne lit pas la question : c'est un double de test, utile pour simuler une suite de réponses connues.

### Exercice 3 — Où mettre la clé ?

Un collègue écrit `ChatOpenAI(api_key="sk-...")` dans un fichier commité. Expliquez le risque et proposez une correction.

```solution-text
La clé se retrouve dans l'historique Git : toute personne ayant accès au dépôt (ou à une copie, une capture,
un journal) peut l'utiliser à vos frais, et la supprimer dans un commit suivant ne l'efface pas de l'historique.
Correction : révoquer immédiatement la clé auprès du fournisseur, en créer une nouvelle, la placer dans une
variable d'environnement (OPENAI_API_KEY) définie sur le poste ou dans le gestionnaire de secrets de l'hébergeur,
et créer le modèle sans argument api_key : ChatOpenAI(model="...") lit la variable automatiquement.
Ajouter aussi le fichier .env au .gitignore si vous en utilisez un.
```
"""

M1_L2 = r"""
## Des messages plutôt que du texte brut

Les modèles de chat ne reçoivent pas un simple texte mais une **liste de messages**, chacun associé à un **rôle**. LangChain représente chaque rôle par une classe du module `langchain_core.messages` :

| Classe | Rôle | Contenu typique |
|---|---|---|
| `SystemMessage` | consignes générales | « Vous êtes l'assistant du support de Facturo. Répondez en français. » |
| `HumanMessage` | l'utilisateur | la question posée |
| `AIMessage` | le modèle | sa réponse, ou ses demandes d'appels d'outils |
| `ToolMessage` | le résultat d'un outil | la valeur renvoyée par une fonction appelée (module 4) |

Tout au long de la formation, nos exemples concernent **Facturo**, un logiciel de facturation édité par **Pixelune**, une entreprise fictive.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import HumanMessage, SystemMessage

messages = [
    SystemMessage("Vous êtes l'assistant du support de Facturo. Répondez en une phrase."),
    HumanMessage("Comment exporter mes factures ?"),
]
modele = GenericFakeChatModel(messages=iter(["Menu Factures, puis bouton Exporter."]))  # double de test
reponse = modele.invoke(messages)

for m in messages + [reponse]:
    print(f"{m.type:6} | {m.content}")
```

```text
system | Vous êtes l'assistant du support de Facturo. Répondez en une phrase.
human  | Comment exporter mes factures ?
ai     | Menu Factures, puis bouton Exporter.
```

L'attribut `type` donne le rôle sous forme de texte : `system`, `human`, `ai` ou `tool`.

## Les raccourcis acceptés par `invoke`

`invoke` accepte plusieurs formes d'entrée, toutes converties en liste de messages :

- une **chaîne** : elle devient un unique `HumanMessage` ;
- une liste de **tuples** `(rôle, texte)` : les rôles `"system"`, `"human"` ou `"user"`, `"ai"` ou `"assistant"` sont reconnus ;
- une liste de **dictionnaires** `{"role": ..., "content": ...}`, le format utilisé par de nombreuses API.

La fonction `convert_to_messages` montre la conversion, et `get_buffer_string` affiche une conversation lisible :

```python
from langchain_core.messages import convert_to_messages, get_buffer_string

brut = [
    ("system", "Répondez brièvement."),
    {"role": "user", "content": "Quel est le prix de l'offre Essentiel ?"},
    ("assistant", "Consultez la page Tarifs, les prix peuvent évoluer."),
    ("human", "Merci !"),
]
messages = convert_to_messages(brut)
print([type(m).__name__ for m in messages])
print(get_buffer_string(messages))
```

```text
['SystemMessage', 'HumanMessage', 'AIMessage', 'HumanMessage']
System: Répondez brièvement.
Human: Quel est le prix de l'offre Essentiel ?
AI: Consultez la page Tarifs, les prix peuvent évoluer.
Human: Merci !
```

> Dans le code d'une application, préférez les classes explicites (`SystemMessage`, `HumanMessage`…) : elles sont plus lisibles et votre éditeur détecte les fautes de frappe. Les tuples sont surtout pratiques dans les gabarits de prompts (leçon suivante).

## Ce que contient un `AIMessage`

La réponse d'un modèle porte bien plus que son texte :

| Attribut | Contenu |
|---|---|
| `content` | le contenu brut : une chaîne, ou une liste de blocs (texte, image, raisonnement…) selon le fournisseur |
| `text` | le texte seul, extrait de `content` quelle que soit sa forme |
| `tool_calls` | les demandes d'appels d'outils (liste vide s'il n'y en a pas) |
| `usage_metadata` | le nombre de jetons consommés en entrée et en sortie, si le fournisseur le transmet |
| `response_metadata` | des informations propres au fournisseur (nom du modèle, raison de fin…) |

Avec un double de test, c'est vous qui fixez ces valeurs. C'est très utile pour tester le calcul des coûts (module 5) :

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage

prepare = AIMessage(
    content="Votre facture F-2026-118 est payée.",
    usage_metadata={"input_tokens": 42, "output_tokens": 9, "total_tokens": 51},
)
reponse = GenericFakeChatModel(messages=iter([prepare])).invoke("Où en est ma facture ?")
print(reponse.text)
print(reponse.tool_calls)
print(reponse.usage_metadata)
```

```text
Votre facture F-2026-118 est payée.
[]
{'input_tokens': 42, 'output_tokens': 9, 'total_tokens': 51}
```

Les **blocs de contenu** (`content_blocks`) donnent une vue normalisée du contenu, la même pour tous les fournisseurs. C'est ainsi qu'on envoie aussi une image ou un fichier à un modèle multimodal :

```python
from langchain_core.messages import AIMessage, HumanMessage

print(AIMessage("Bonjour").content_blocks)

question = HumanMessage(content=[
    {"type": "text", "text": "Que montre cette capture d'écran ?"},
    {"type": "image", "url": "https://exemple.fr/capture.png"},
])
print([bloc["type"] for bloc in question.content_blocks])
```

```text
[{'type': 'text', 'text': 'Bonjour'}]
['text', 'image']
```

Ici, l'image n'est pas téléchargée : on construit seulement le message. Seul un vrai modèle multimodal saurait la lire.

## Un modèle n'a pas de mémoire

Point essentiel : **un modèle de chat est sans état**. Chaque appel est indépendant ; pour qu'il « se souvienne », votre application doit lui renvoyer **tout l'historique** à chaque tour. Dans l'exemple suivant, le double de test répond par des phrases préparées ; ce qui compte est le nombre de messages envoyés à chaque appel.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.messages import HumanMessage, SystemMessage

modele = FakeListChatModel(responses=["Enchanté, Nadia.", "Vous vous appelez Nadia."])  # double de test
historique = [SystemMessage("Vous êtes un assistant poli.")]

for question in ["Je m'appelle Nadia.", "Comment je m'appelle ?"]:
    historique.append(HumanMessage(question))
    reponse = modele.invoke(historique)       # on envoie TOUT l'historique
    historique.append(reponse)                # et on y ajoute la réponse
    print(f"{len(historique) - 1} messages envoyés -> {reponse.content}")
```

```text
2 messages envoyés -> Enchanté, Nadia.
4 messages envoyés -> Vous vous appelez Nadia.
```

Un vrai modèle ne pourrait répondre « Nadia » au second tour que parce que le premier échange figure dans la liste envoyée. Le module 4 montre comment gérer cet historique proprement (sessions, troncature, persistance).

## Paramètres d'un vrai modèle

Les paramètres de génération se donnent à la **création** du modèle. Leurs noms exacts dépendent du paquet d'intégration ; les plus courants sont `model`, `temperature`, `max_tokens`, `timeout` et `max_retries`. Bloc **non exécuté** :

```python
# NON EXÉCUTÉ ICI : paquet langchain-anthropic, clé ANTHROPIC_API_KEY et réseau nécessaires.
from langchain_anthropic import ChatAnthropic

modele = ChatAnthropic(model="nom-du-modele", temperature=0, max_tokens=500, timeout=30, max_retries=2)
```

> La température, vue dans la formation LLM, contrôle la part d'aléatoire : `0` pour des réponses aussi stables que possible (extraction, classement), une valeur plus haute pour de la créativité. Même à `0`, ne supposez pas qu'un vrai modèle répondra toujours mot pour mot la même chose.

## À retenir

- Un modèle de chat reçoit une **liste de messages** typés : `SystemMessage`, `HumanMessage`, `AIMessage`, `ToolMessage`.
- `invoke` accepte aussi une chaîne, des tuples `(rôle, texte)` ou des dictionnaires `{"role", "content"}`.
- Un `AIMessage` contient le texte (`content`, `text`), les `tool_calls`, l'`usage_metadata` et des métadonnées du fournisseur.
- `content_blocks` normalise le contenu, y compris les images et fichiers des modèles multimodaux.
- Un modèle est **sans état** : l'application renvoie l'historique complet à chaque appel.

## Exercices

### Exercice 1 — Construire une conversation

Construisez avec des classes explicites une conversation : consigne système « Répondez en anglais. », question « Bonjour », réponse de l'assistant « Hello! », question « Merci ». Affichez-la avec `get_buffer_string`.

```solution-python
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, get_buffer_string

conversation = [
    SystemMessage("Répondez en anglais."),
    HumanMessage("Bonjour"),
    AIMessage("Hello!"),
    HumanMessage("Merci"),
]
print(get_buffer_string(conversation))
```

```text
System: Répondez en anglais.
Human: Bonjour
AI: Hello!
Human: Merci
```

### Exercice 2 — Compter les jetons d'une session

Un double de test renvoie deux réponses préparées avec `usage_metadata` (12 + 5 jetons, puis 30 + 8 jetons). Appelez-le deux fois et calculez le total des jetons d'entrée et de sortie.

```solution-python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage

def preparer(texte, entree, sortie):
    return AIMessage(texte, usage_metadata={"input_tokens": entree, "output_tokens": sortie,
                                            "total_tokens": entree + sortie})

modele = GenericFakeChatModel(messages=iter([preparer("Oui.", 12, 5), preparer("C'est fait.", 30, 8)]))
total_entree = total_sortie = 0
for question in ["Question 1", "Question 2"]:
    usage = modele.invoke(question).usage_metadata
    total_entree += usage["input_tokens"]
    total_sortie += usage["output_tokens"]
print(f"entrée : {total_entree} jetons, sortie : {total_sortie} jetons")
```

```text
entrée : 42 jetons, sortie : 13 jetons
```

### Exercice 3 — Vrai ou faux ?

« Si je pose deux questions successives au même objet modèle, il se souvient de la première. » Justifiez.

```solution-text
Faux. L'objet modèle ne conserve aucune conversation : chaque invoke est indépendant et le modèle ne voit que
les messages qu'on lui passe lors de cet appel. Pour qu'il « se souvienne », l'application doit stocker
l'historique et le renvoyer à chaque appel (ou utiliser un mécanisme de persistance, comme celui de LangGraph).
```
"""

M1_L3 = r"""
## Pourquoi des gabarits de prompts ?

Écrire les prompts avec des f-strings dispersées dans le code devient vite ingérable : on ne sait plus quelles variables sont attendues, on mélange la mise en forme et la logique, on ne peut pas réutiliser ni tester le prompt seul. Un **gabarit de prompt** (*prompt template*) est un objet qui contient le texte du prompt avec des **variables** entre accolades, et qui produit les messages une fois les variables remplies.

## `PromptTemplate` : un texte à trous

Le gabarit le plus simple produit un texte.

```python
from langchain_core.prompts import PromptTemplate

gabarit = PromptTemplate.from_template("Résumez en {n} mots le message suivant :\n{message}")
print(gabarit.input_variables)
print(gabarit.format(n=10, message="Bonjour, ma facture de mars est introuvable."))
```

```text
['message', 'n']
Résumez en 10 mots le message suivant :
Bonjour, ma facture de mars est introuvable.
```

`from_template` détecte automatiquement les variables. Si vous en oubliez une, une erreur claire est levée au lieu d'un prompt incomplet envoyé au modèle :

```python
from langchain_core.prompts import PromptTemplate

gabarit = PromptTemplate.from_template("Traduisez en {langue} : {texte}")
try:
    gabarit.invoke({"texte": "Bonjour"})
except KeyError as erreur:
    print(type(erreur).__name__)
    print(erreur.args[0].split(".")[0])
```

```text
KeyError
Input to PromptTemplate is missing variables {'langue'}
```

## `ChatPromptTemplate` : une liste de messages à trous

Pour les modèles de chat, on utilise `ChatPromptTemplate`, qui produit une **liste de messages**. On le décrit le plus souvent avec des tuples `(rôle, gabarit)`.

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "Vous êtes l'assistant du support de {produit}. Répondez en {langue}."),
    ("human", "{question}"),
])
print(prompt.input_variables)

valeur = prompt.invoke({"produit": "Facturo", "langue": "français", "question": "Où trouver mes devis ?"})
print(type(valeur).__name__)
for m in valeur.to_messages():
    print(f"{m.type:6} | {m.content}")
```

```text
['langue', 'produit', 'question']
ChatPromptValue
system | Vous êtes l'assistant du support de Facturo. Répondez en français.
human  | Où trouver mes devis ?
```

`invoke` renvoie un `ChatPromptValue`, que le modèle sait lire directement. Vous pouvez aussi obtenir la liste de messages avec `to_messages()` ou un texte avec `to_string()`.

## Fixer certaines variables à l'avance : `partial`

Quand une variable a toujours la même valeur dans une partie de l'application (le nom du produit, la langue), on la fixe une fois avec `partial` :

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "Assistant de {produit}. Langue : {langue}."),
    ("human", "{question}"),
])
prompt_facturo = prompt.partial(produit="Facturo", langue="français")
print(prompt_facturo.input_variables)
print(prompt_facturo.invoke({"question": "Bonjour"}).to_string())
```

```text
['question']
System: Assistant de Facturo. Langue : français.
Human: Bonjour
```

## Insérer une liste de messages : `MessagesPlaceholder`

Un historique de conversation n'est pas une simple chaîne : c'est une liste de messages de longueur variable. `MessagesPlaceholder` réserve un emplacement pour une telle liste. Avec `optional=True`, la variable peut être omise.

```python
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

prompt = ChatPromptTemplate.from_messages([
    ("system", "Vous êtes un assistant concis."),
    MessagesPlaceholder("historique", optional=True),
    ("human", "{question}"),
])
historique = [HumanMessage("Je cherche ma facture F-118."), AIMessage("Elle est dans Factures > Payées.")]

for variables in [{"question": "Et la F-119 ?", "historique": historique}, {"question": "Bonjour"}]:
    messages = prompt.invoke(variables).to_messages()
    print([m.type for m in messages])
```

```text
['system', 'human', 'ai', 'human']
['system', 'human']
```

## Donner des exemples : le *few-shot*

Vous avez vu dans la formation LLM qu'un ou plusieurs **exemples** dans le prompt (*few-shot prompting*) guident fortement le format de la réponse. `FewShotChatMessagePromptTemplate` transforme une liste d'exemples en paires de messages humain / assistant :

```python
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate

exemples = [
    {"message": "Je n'arrive plus à me connecter.", "categorie": "connexion"},
    {"message": "J'ai été prélevé deux fois ce mois-ci.", "categorie": "facturation"},
]
gabarit_exemple = ChatPromptTemplate.from_messages([("human", "{message}"), ("ai", "{categorie}")])
few_shot = FewShotChatMessagePromptTemplate(examples=exemples, example_prompt=gabarit_exemple)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Classez chaque message dans : connexion, facturation, autre. Répondez par un seul mot."),
    few_shot,
    ("human", "{message}"),
])
for m in prompt.invoke({"message": "Où télécharger ma facture ?"}).to_messages():
    print(f"{m.type:6} | {m.content}")
```

```text
system | Classez chaque message dans : connexion, facturation, autre. Répondez par un seul mot.
human  | Je n'arrive plus à me connecter.
ai     | connexion
human  | J'ai été prélevé deux fois ce mois-ci.
ai     | facturation
human  | Où télécharger ma facture ?
```

## Le piège des accolades

Dans un gabarit, `{x}` désigne une variable. Pour écrire une **accolade littérale**, par exemple un exemple de JSON, il faut la **doubler** : `{{` et `}}`.

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", 'Répondez uniquement en JSON, par exemple {{"categorie": "connexion"}}.'),
    ("human", "{message}"),
])
print(prompt.input_variables)
print(prompt.invoke({"message": "Mot de passe perdu"}).to_messages()[0].content)
```

```text
['message']
Répondez uniquement en JSON, par exemple {"categorie": "connexion"}.
```

Sans le doublement, LangChain aurait cherché une variable nommée `"categorie"` et levé une erreur.

> Ne construisez jamais un gabarit à partir d'un texte fourni par l'utilisateur : passez ce texte comme **valeur** d'une variable. Évitez aussi le format `jinja2`, qui exécute une logique de gabarit : n'y placez jamais de contenu dont vous ne maîtrisez pas l'origine.

## Brancher le prompt sur un modèle

Un gabarit et un modèle se relient avec l'opérateur `|`, que le module 2 détaille. Le modèle reçoit directement le `ChatPromptValue` :

```python
from langchain_core.language_models.fake_chat_models import ParrotFakeChatModel
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([("system", "Soyez bref."), ("human", "Question : {question}")])
chaine = prompt | ParrotFakeChatModel()   # le perroquet renvoie le dernier message reçu
print(chaine.invoke({"question": "Quels moyens de paiement acceptez-vous ?"}).content)
```

```text
Question : Quels moyens de paiement acceptez-vous ?
```

## À retenir

- Un **gabarit** sépare le texte du prompt des valeurs ; ses `input_variables` sont détectées automatiquement.
- `ChatPromptTemplate.from_messages` décrit une liste de messages avec des tuples `(rôle, gabarit)` ; `invoke` renvoie un `ChatPromptValue`.
- `partial` fixe des variables à l'avance ; `MessagesPlaceholder` insère une liste de messages (l'historique).
- `FewShotChatMessagePromptTemplate` transforme des exemples en paires humain / assistant.
- Les accolades littérales se doublent : `{{` et `}}`.

## Exercices

### Exercice 1 — Un prompt de traduction

Écrivez un `ChatPromptTemplate` avec un message système « Vous traduisez du français vers {langue}. » et un message humain contenant le texte. Fixez la langue à « l'espagnol » avec `partial`, puis affichez les messages produits pour le texte « Votre facture est disponible. ».

```solution-python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "Vous traduisez du français vers {langue}."),
    ("human", "{texte}"),
]).partial(langue="l'espagnol")

for m in prompt.invoke({"texte": "Votre facture est disponible."}).to_messages():
    print(f"{m.type:6} | {m.content}")
```

```text
system | Vous traduisez du français vers l'espagnol.
human  | Votre facture est disponible.
```

### Exercice 2 — Trouver l'erreur

Ce gabarit lève une erreur quand on l'utilise avec la seule variable `texte`. Pourquoi, et comment le corriger ?

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", 'Répondez au format {"resume": "..."}'),
    ("human", "{texte}"),
])
```

```solution-python
from langchain_core.prompts import ChatPromptTemplate

# Les accolades de l'exemple JSON sont interprétées comme une variable : il faut les doubler.
prompt = ChatPromptTemplate.from_messages([
    ("system", 'Répondez au format {{"resume": "..."}}'),
    ("human", "{texte}"),
])
print(prompt.input_variables)
```

```text
['texte']
```

### Exercice 3 — Ajouter un exemple

Reprenez le prompt *few-shot* de la leçon et ajoutez un troisième exemple de la catégorie « autre ». Combien de messages le prompt final contient-il ?

```solution-text
Chaque exemple produit deux messages (humain puis assistant). Avec trois exemples, on obtient :
1 message système + 3 × 2 messages d'exemples + 1 message humain final = 8 messages.
Exemple ajouté : {"message": "Proposez-vous une formation à Facturo ?", "categorie": "autre"}.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Composer des chaînes avec LCEL
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Tout est Runnable

Les briques que vous avez rencontrées (gabarits, modèles) ont un point commun : ce sont des **Runnables**. Un Runnable est un objet qui implémente une interface unique :

| Méthode | Rôle |
|---|---|
| `invoke(entree)` | traite une entrée et renvoie une sortie |
| `batch([entrees])` | traite une liste d'entrées, en parallèle si possible |
| `stream(entree)` | renvoie la sortie morceau par morceau, au fur et à mesure |
| `ainvoke`, `abatch`, `astream` | les mêmes, en version asynchrone (`async`) |

Comme toutes les briques parlent la même langue, on peut les **enchaîner** : la sortie de l'une devient l'entrée de la suivante. C'est le principe de **LCEL** (*LangChain Expression Language*).

## L'opérateur `|`

L'opérateur `|` (le « tube », comme dans un terminal Linux) relie deux Runnables et produit un nouveau Runnable, une `RunnableSequence`.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "Résumez le message du client en une phrase."),
    ("human", "{message}"),
])
modele = GenericFakeChatModel(messages=iter(["Le client ne trouve pas sa facture de mars."]))  # double de test
chaine = prompt | modele | StrOutputParser()

print(type(chaine).__name__)
resultat = chaine.invoke({"message": "Bonjour, impossible de retrouver ma facture de mars, pouvez-vous m'aider ?"})
print(isinstance(resultat, str), "->", resultat)
```

```text
RunnableSequence
True -> Le client ne trouve pas sa facture de mars.
```

Les trois étapes :

1. le **prompt** reçoit un dictionnaire et produit un `ChatPromptValue` ;
2. le **modèle** reçoit ces messages et produit un `AIMessage` ;
3. l'**analyseur de sortie** `StrOutputParser` extrait le texte de l'`AIMessage` et renvoie une simple chaîne.

On peut inspecter une séquence : `chaine.first`, `chaine.last` et `chaine.steps` donnent ses étapes.

```python
from langchain_core.language_models.fake_chat_models import ParrotFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

chaine = ChatPromptTemplate.from_template("{x}") | ParrotFakeChatModel() | StrOutputParser()
print([type(etape).__name__ for etape in chaine.steps])
```

```text
['ChatPromptTemplate', 'ParrotFakeChatModel', 'StrOutputParser']
```

## Vos propres fonctions : `RunnableLambda`

N'importe quelle fonction Python à **un argument** peut devenir un Runnable avec `RunnableLambda`. C'est ainsi qu'on insère un nettoyage, un calcul ou un appel à votre propre code dans une chaîne.

```python
from langchain_core.runnables import RunnableLambda

def nettoyer(texte: str) -> str:
    return " ".join(texte.split()).strip()

def compter_mots(texte: str) -> int:
    return len(texte.split())

chaine = RunnableLambda(nettoyer) | RunnableLambda(compter_mots)
print(chaine.invoke("   Bonjour,    ma facture   est   introuvable.  "))
print(chaine.batch(["un deux", "  trois  ", "quatre cinq six"]))
```

```text
5
[2, 1, 3]
```

Remarquez que `batch` est disponible « gratuitement » : toute la chaîne hérite de l'interface Runnable.

## La coercition automatique

Dans une chaîne, vous n'êtes pas obligé d'envelopper vos fonctions : dès qu'un des deux côtés de `|` est un Runnable, LangChain **convertit** l'autre automatiquement :

- une **fonction** devient un `RunnableLambda` ;
- un **dictionnaire** devient un `RunnableParallel` (leçon suivante) : chaque valeur est calculée à partir de la même entrée.

```python
from langchain_core.language_models.fake_chat_models import ParrotFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("Question reformulée : {question}")
chaine = (
    (lambda texte: {"question": texte.strip().rstrip("?") + " ?"})  # fonction -> RunnableLambda
    | prompt
    | ParrotFakeChatModel()                                          # double de test (écho)
    | StrOutputParser()
    | str.upper                                                      # fonction -> RunnableLambda
)
print(chaine.invoke("  où est ma facture??  "))
```

```text
QUESTION REFORMULÉE : OÙ EST MA FACTURE ?
```

> La première étape est une fonction et non un Runnable : la coercition fonctionne quand même, car le `|` suivant a un Runnable (le prompt) à droite. En cas de doute, enveloppez explicitement avec `RunnableLambda` : le code est plus lisible.

## Le décorateur `@chain`

Pour une étape un peu longue, le décorateur `@chain` transforme une fonction en Runnable nommé. À l'intérieur, vous pouvez appeler d'autres Runnables avec `invoke`.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.runnables import chain

modele = FakeListChatModel(responses=["facturation"])  # double de test

@chain
def classer(message: str) -> dict:
    nettoye = message.strip()
    if not nettoye:
        return {"message": message, "categorie": "vide"}
    categorie = modele.invoke(f"Catégorie de : {nettoye}").content
    return {"message": nettoye, "categorie": categorie}

print(type(classer).__name__, classer.name)
print(classer.invoke("  Double prélèvement en mars  "))
print(classer.invoke("   "))
```

```text
RunnableLambda classer
{'message': 'Double prélèvement en mars', 'categorie': 'facturation'}
{'message': '   ', 'categorie': 'vide'}
```

## Connaître l'entrée et la sortie attendues

Chaque Runnable décrit son entrée et sa sortie par un schéma. C'est utile pour documenter une chaîne et pour valider automatiquement les requêtes quand on l'expose derrière une API (module 5).

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([("system", "Langue : {langue}"), ("human", "{question}")])
schema = prompt.get_input_jsonschema()
print(schema["title"], sorted(schema["properties"]), schema["required"])
```

```text
PromptInput ['langue', 'question'] ['langue', 'question']
```

## À retenir

- Un **Runnable** offre `invoke`, `batch`, `stream` et leurs versions asynchrones ; gabarits, modèles, analyseurs et chaînes en sont tous.
- `a | b` crée une `RunnableSequence` : la sortie de `a` devient l'entrée de `b`.
- `StrOutputParser` transforme l'`AIMessage` en simple chaîne.
- `RunnableLambda` (ou la coercition automatique) intègre vos fonctions ; un dictionnaire devient un `RunnableParallel`.
- `@chain` crée un Runnable nommé à partir d'une fonction plus longue.

## Exercices

### Exercice 1 — Une chaîne de nettoyage

Écrivez une chaîne de trois `RunnableLambda` qui (1) met le texte en minuscules, (2) retire la ponctuation `.,!?`, (3) renvoie la liste des mots. Testez-la avec `invoke` sur « Bonjour, ma FACTURE est fausse ! » puis avec `batch` sur deux phrases de votre choix.

```solution-python
from langchain_core.runnables import RunnableLambda

minuscules = RunnableLambda(str.lower)
sans_ponctuation = RunnableLambda(lambda t: t.translate(str.maketrans("", "", ".,!?")))
mots = RunnableLambda(str.split)

chaine = minuscules | sans_ponctuation | mots
print(chaine.invoke("Bonjour, ma FACTURE est fausse !"))
print(chaine.batch(["Merci !", "Un devis, SVP."]))
```

```text
['bonjour', 'ma', 'facture', 'est', 'fausse']
[['merci'], ['un', 'devis', 'svp']]
```

### Exercice 2 — Prompt, modèle, analyseur

Construisez une chaîne `prompt | modèle | StrOutputParser()` où le prompt demande « Donnez un titre court au message : {message} » et où le modèle est un `FakeListChatModel` qui répond « Facture introuvable ». Affichez le résultat et son type.

```solution-python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("Donnez un titre court au message : {message}")
chaine = prompt | FakeListChatModel(responses=["Facture introuvable"]) | StrOutputParser()
resultat = chaine.invoke({"message": "Je ne trouve plus ma facture de mars."})
print(resultat, "| est une chaîne :", isinstance(resultat, str))
```

```text
Facture introuvable | est une chaîne : True
```

### Exercice 3 — Prévoir le comportement

Que se passe-t-il si l'on écrit `chaine = str.strip | str.upper` (deux fonctions, aucun Runnable) ? Et `RunnableLambda(str.strip) | str.upper` ?

```solution-text
str.strip | str.upper lève une TypeError : ni l'un ni l'autre n'est un Runnable, Python ne sait pas appliquer |
à deux fonctions et la coercition de LangChain n'a jamais lieu.
RunnableLambda(str.strip) | str.upper fonctionne : le côté gauche est un Runnable, donc LangChain convertit
str.upper en RunnableLambda et crée une RunnableSequence.
```
"""

M2_L2 = r"""
## Plusieurs calculs à partir d'une même entrée : `RunnableParallel`

Il est fréquent de devoir calculer **plusieurs choses à partir de la même entrée** : un résumé et une catégorie, ou, dans un RAG, le contexte documentaire et la question. `RunnableParallel` exécute plusieurs Runnables sur la même entrée et rassemble leurs sorties dans un **dictionnaire**. Lors d'un `invoke`, les branches s'exécutent en parallèle (dans des fils d'exécution distincts).

```python
from langchain_core.runnables import RunnableLambda, RunnableParallel

analyse = RunnableParallel(
    longueur=RunnableLambda(len),
    mots=RunnableLambda(lambda t: len(t.split())),
    urgent=RunnableLambda(lambda t: "urgent" in t.lower()),
)
print(analyse.invoke("URGENT : facture en double ce mois-ci"))
```

```text
{'longueur': 37, 'mots': 7, 'urgent': True}
```

Un simple dictionnaire placé dans une chaîne est converti en `RunnableParallel` : c'est la forme la plus courante.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# Doubles de test : un modèle par tâche, réponses écrites à l'avance.
resumeur = FakeListChatModel(responses=["Facture de mars facturée deux fois."])
classeur = FakeListChatModel(responses=["facturation"])

resumer = ChatPromptTemplate.from_template("Résumez : {message}") | resumeur | StrOutputParser()
classer = ChatPromptTemplate.from_template("Catégorie de : {message}") | classeur | StrOutputParser()

fiche = {"resume": resumer, "categorie": classer} | ChatPromptTemplate.from_template(
    "[{categorie}] {resume}"
)
print(fiche.invoke({"message": "Bonjour, vous m'avez facturé mars deux fois !"}).to_string())
```

```text
Human: [facturation] Facture de mars facturée deux fois.
```

Le dictionnaire `{"resume": ..., "categorie": ...}` reçoit l'entrée `{"message": ...}`, la transmet aux deux chaînes, puis le gabarit final reçoit leurs deux résultats.

## Faire suivre l'entrée : `RunnablePassthrough`

Souvent, une étape a besoin à la fois d'un **résultat calculé** et de l'**entrée d'origine**. `RunnablePassthrough()` renvoie son entrée telle quelle : placé dans un `RunnableParallel`, il « fait suivre » la donnée.

```python
from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnablePassthrough

def chercher_contexte(question: str) -> str:
    base = {"export": "Menu Factures > Exporter.", "mot de passe": "Lien « Mot de passe oublié »."}
    return next((v for k, v in base.items() if k in question.lower()), "Aucun document.")

preparation = RunnableParallel(contexte=RunnableLambda(chercher_contexte), question=RunnablePassthrough())
print(preparation.invoke("Comment faire un export ?"))
```

```text
{'contexte': 'Menu Factures > Exporter.', 'question': 'Comment faire un export ?'}
```

C'est exactement la structure d'une chaîne RAG, que vous construirez au module 3.

## Ajouter des clés : `RunnablePassthrough.assign`

Quand l'entrée est déjà un dictionnaire, `RunnablePassthrough.assign(...)` **conserve toutes ses clés** et en **ajoute** de nouvelles, calculées à partir de ce dictionnaire. On peut enchaîner plusieurs `assign` : chacun voit les clés ajoutées par le précédent.

```python
from langchain_core.runnables import RunnablePassthrough

chaine = (
    RunnablePassthrough.assign(ht=lambda d: d["quantite"] * d["prix_unitaire"])
    | RunnablePassthrough.assign(ttc=lambda d: round(d["ht"] * (1 + d["taux_tva"]), 2))
)
print(chaine.invoke({"quantite": 3, "prix_unitaire": 19.5, "taux_tva": 0.2}))
```

```text
{'quantite': 3, 'prix_unitaire': 19.5, 'taux_tva': 0.2, 'ht': 58.5, 'ttc': 70.2}
```

Pour ne garder que certaines clés en sortie, utilisez `.pick` :

```python
from langchain_core.runnables import RunnablePassthrough

chaine = RunnablePassthrough.assign(total=lambda d: d["a"] + d["b"]).pick(["total"])
print(chaine.invoke({"a": 2, "b": 5}))
```

```text
{'total': 7}
```

> `operator.itemgetter("cle")` est une autre façon courante d'extraire une valeur d'un dictionnaire dans une chaîne : c'est une fonction, donc convertie automatiquement en `RunnableLambda`.

## Choisir un chemin : le routage

Selon l'entrée, on veut parfois exécuter des chaînes différentes : une réponse technique pour une question de connexion, une réponse commerciale pour une question de tarif. La façon recommandée est une **fonction de routage** qui **renvoie un Runnable** : quand une `RunnableLambda` renvoie un Runnable, LangChain l'exécute avec la même entrée.

```python
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

# Doubles de test : chaque spécialiste a sa réponse préparée.
technique = ChatPromptTemplate.from_template("{question}") | FakeListChatModel(responses=["[technique] Videz le cache puis reconnectez-vous."]) | StrOutputParser()
commercial = ChatPromptTemplate.from_template("{question}") | FakeListChatModel(responses=["[commercial] Consultez la page Tarifs."]) | StrOutputParser()
general = ChatPromptTemplate.from_template("{question}") | FakeListChatModel(responses=["[général] Pouvez-vous préciser votre demande ?"]) | StrOutputParser()

def router(entree: dict):
    q = entree["question"].lower()
    if "connexion" in q or "mot de passe" in q:
        return technique
    if "prix" in q or "tarif" in q:
        return commercial
    return general

chaine = RunnableLambda(router)
for question in ["Problème de connexion", "Quel est le prix ?", "Bonjour"]:
    print(chaine.invoke({"question": question}))
```

```text
[technique] Videz le cache puis reconnectez-vous.
[commercial] Consultez la page Tarifs.
[général] Pouvez-vous préciser votre demande ?
```

Il existe aussi `RunnableBranch`, qui prend des paires `(condition, Runnable)` et un Runnable par défaut. Il fonctionne, mais la fonction de routage est plus lisible et plus souple :

```python
from langchain_core.runnables import RunnableBranch

branche = RunnableBranch(
    (lambda montant: montant < 0, lambda montant: "avoir"),
    (lambda montant: montant == 0, lambda montant: "gratuit"),
    lambda montant: "facture",
)
print([branche.invoke(m) for m in (-20, 0, 99)])
```

```text
['avoir', 'gratuit', 'facture']
```

## À retenir

- `RunnableParallel` (ou un simple dictionnaire dans une chaîne) exécute plusieurs Runnables sur la **même entrée** et renvoie un dictionnaire.
- `RunnablePassthrough()` fait suivre l'entrée telle quelle ; il sert à garder la question à côté du contexte.
- `RunnablePassthrough.assign(...)` **ajoute** des clés à un dictionnaire sans perdre les autres ; `.pick` en sélectionne.
- Pour router, une fonction qui **renvoie un Runnable** est la solution la plus lisible ; `RunnableBranch` existe aussi.

## Exercices

### Exercice 1 — Statistiques d'un message

Avec un dictionnaire de trois fonctions (converti en `RunnableParallel`) placé après un `RunnableLambda(str.strip)`, calculez pour un message : le nombre de caractères, le nombre de points d'exclamation et le premier mot.

```solution-python
from langchain_core.runnables import RunnableLambda

chaine = RunnableLambda(str.strip) | {
    "caracteres": len,
    "exclamations": lambda t: t.count("!"),
    "premier_mot": lambda t: t.split()[0],
}
print(chaine.invoke("  Bonjour ! Ma facture est fausse !  "))
```

```text
{'caracteres': 33, 'exclamations': 2, 'premier_mot': 'Bonjour'}
```

### Exercice 2 — Enrichir une commande

Partez de `{"articles": [12.0, 30.5, 7.5]}`. Avec deux `assign` successifs, ajoutez `total` (somme des articles) puis `livraison_offerte` (vrai si le total dépasse 40). Ne gardez en sortie que ces deux clés.

```solution-python
from langchain_core.runnables import RunnablePassthrough

chaine = (
    RunnablePassthrough.assign(total=lambda d: sum(d["articles"]))
    | RunnablePassthrough.assign(livraison_offerte=lambda d: d["total"] > 40)
).pick(["total", "livraison_offerte"])
print(chaine.invoke({"articles": [12.0, 30.5, 7.5]}))
```

```text
{'total': 50.0, 'livraison_offerte': True}
```

### Exercice 3 — Un routeur par langue

Écrivez une fonction de routage qui renvoie une chaîne « anglais » si le message contient « hello » ou « thanks », sinon une chaîne « français ». Chaque chaîne est un `RunnableLambda` qui renvoie une réponse fixe. Testez avec deux messages.

```solution-python
from langchain_core.runnables import RunnableLambda

anglais = RunnableLambda(lambda m: "Hello! How can I help you?")
francais = RunnableLambda(lambda m: "Bonjour ! Comment puis-je vous aider ?")

def router(message: str):
    mots = message.lower()
    return anglais if ("hello" in mots or "thanks" in mots) else francais

chaine = RunnableLambda(router)
print(chaine.invoke("Hello, I need an invoice"))
print(chaine.invoke("Bonjour, il me faut une facture"))
```

```text
Hello! How can I help you?
Bonjour ! Comment puis-je vous aider ?
```
"""

M2_L3 = r"""
## Traiter plusieurs entrées : `batch`

`batch` applique un Runnable à une **liste d'entrées** et renvoie la liste des sorties, **dans le même ordre**. Par défaut, les entrées sont traitées en parallèle dans des fils d'exécution : avec un vrai modèle, c'est beaucoup plus rapide qu'une boucle d'`invoke`, car on attend plusieurs réponses du réseau en même temps.

```python
from langchain_core.language_models.fake_chat_models import ParrotFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

chaine = ChatPromptTemplate.from_template("Catégorie ? {m}") | ParrotFakeChatModel() | StrOutputParser()
messages = [{"m": "mot de passe perdu"}, {"m": "facture en double"}, {"m": "export CSV"}]
for sortie in chaine.batch(messages):
    print(sortie)
```

```text
Catégorie ? mot de passe perdu
Catégorie ? facture en double
Catégorie ? export CSV
```

Le paramètre de configuration `max_concurrency` limite le nombre d'appels simultanés. C'est indispensable avec un vrai fournisseur, qui impose des **limites de débit** (nombre de requêtes ou de jetons par minute) :

```python
from langchain_core.runnables import RunnableLambda

chaine = RunnableLambda(lambda n: n * n)
print(chaine.batch(list(range(8)), config={"max_concurrency": 2}))
```

```text
[0, 1, 4, 9, 16, 25, 36, 49]
```

## Ne pas tout perdre pour une erreur : `return_exceptions`

Par défaut, une seule entrée en erreur fait échouer tout le lot. Avec `return_exceptions=True`, `batch` renvoie l'exception **à la place** de la sortie concernée et traite les autres normalement.

```python
from langchain_core.runnables import RunnableLambda

def prix_ttc(prix_ht):
    if prix_ht < 0:
        raise ValueError(f"prix négatif : {prix_ht}")
    return round(prix_ht * 1.2, 2)

resultats = RunnableLambda(prix_ttc).batch([10, -5, 99.99], return_exceptions=True)
for r in resultats:
    print("ERREUR" if isinstance(r, Exception) else "OK    ", r)
```

```text
OK     12.0
ERREUR prix négatif : -5
OK     119.99
```

## Afficher la réponse au fil de l'eau : `stream`

Un vrai modèle produit sa réponse jeton par jeton, et une réponse longue peut prendre plusieurs secondes. Plutôt que de faire attendre l'utilisateur, on **diffuse** (*stream*) chaque morceau dès qu'il arrive. `stream` renvoie un **itérateur** de morceaux (*chunks*). Le double `GenericFakeChatModel` imite ce comportement en découpant sa réponse aux espaces.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser

modele = GenericFakeChatModel(messages=iter(["Votre export est prêt dans le menu Factures."]))
chaine = modele | StrOutputParser()

morceaux = []
for morceau in chaine.stream("Mon export ?"):
    morceaux.append(morceau)
print(morceaux)
print("".join(morceaux))
```

```text
['Votre', ' ', 'export', ' ', 'est', ' ', 'prêt', ' ', 'dans', ' ', 'le', ' ', 'menu', ' ', 'Factures.']
Votre export est prêt dans le menu Factures.
```

Dans une vraie interface, on affiche chaque morceau au lieu de le stocker, avec `print(morceau, end="", flush=True)` dans un terminal ou un envoi au navigateur dans une application web (module 5).

Sans l'analyseur, chaque morceau est un `AIMessageChunk` ; les morceaux s'additionnent avec `+` pour reconstituer le message :

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel

modele = GenericFakeChatModel(messages=iter(["Bonjour et bienvenue"]))
total = None
for morceau in modele.stream("Salut"):
    total = morceau if total is None else total + morceau
print(type(total).__name__, "|", total.content)
```

```text
AIMessageChunk | Bonjour et bienvenue
```

## Ce qui bloque la diffusion

Une chaîne ne diffuse que si **chaque étape** sait traiter un flux. Une fonction ordinaire (`RunnableLambda`) attend son entrée complète : placée en fin de chaîne, elle **bloque** la diffusion et vous ne recevez qu'un seul morceau. Pour transformer un flux, écrivez un **générateur** qui reçoit les morceaux un par un et les renvoie avec `yield` : LangChain le convertit en Runnable de flux.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser

def modele_factice():
    return GenericFakeChatModel(messages=iter(["un deux trois"]))  # double de test

bloquante = modele_factice() | StrOutputParser() | (lambda texte: texte.upper())
print(list(bloquante.stream("x")))

def majuscules(morceaux):            # générateur : traite le flux morceau par morceau
    for morceau in morceaux:
        yield morceau.upper()

fluide = modele_factice() | StrOutputParser() | majuscules
print(list(fluide.stream("x")))
```

```text
['UN DEUX TROIS']
['UN', ' ', 'DEUX', ' ', 'TROIS']
```

## La version asynchrone

Dans un serveur web asynchrone (FastAPI, Starlette…), on utilise les méthodes préfixées par `a` : `ainvoke`, `abatch`, `astream`. Elles s'utilisent avec `await` et laissent le serveur traiter d'autres requêtes pendant l'attente du modèle. `asyncio.gather` lance plusieurs appels en même temps.

```python
import asyncio

from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

async def main():
    chaine = RunnableLambda(lambda q: f"[{q}]") | RunnableLambda(str.upper)
    print(await chaine.ainvoke("export"))
    print(await asyncio.gather(chaine.ainvoke("a"), chaine.ainvoke("b")))
    print(await chaine.abatch(["x", "y"]))

    modele = GenericFakeChatModel(messages=iter(["Réponse diffusée en asynchrone"]))
    morceaux = [m async for m in (modele | StrOutputParser()).astream("question")]
    print(morceaux)

asyncio.run(main())
```

```text
[EXPORT]
['[A]', '[B]']
['[X]', '[Y]']
['Réponse', ' ', 'diffusée', ' ', 'en', ' ', 'asynchrone']
```

> Ne mélangez pas les deux mondes : dans une fonction `async`, appelez `ainvoke` et non `invoke`, sinon vous bloquez la boucle d'événements et tout le serveur attend.

## La configuration d'exécution

Chaque méthode accepte un second argument, `config`, un dictionnaire qui ne fait pas partie des données mais règle l'exécution : `max_concurrency`, `run_name` (le nom de l'exécution dans les traces), `tags` et `metadata` (étiquettes pour filtrer les traces), `callbacks` (module 5). `with_config` attache une configuration une fois pour toutes. Une fonction peut recevoir cette configuration en déclarant un second paramètre `config`.

```python
from langchain_core.runnables import RunnableConfig, RunnableLambda

def etape(texte: str, config: RunnableConfig) -> str:
    return f"{texte} | tags={config['tags']} | metadata={config['metadata']}"

chaine = RunnableLambda(etape).with_config(
    run_name="resume_ticket", tags=["support", "v2"], metadata={"client": "pixelune"}
)
print(chaine.invoke("ticket 42"))
```

```text
ticket 42 | tags=['support', 'v2'] | metadata={'client': 'pixelune'}
```

## À retenir

- `batch` traite une liste d'entrées en parallèle et renvoie les sorties **dans l'ordre** ; `max_concurrency` limite la charge.
- `return_exceptions=True` isole les erreurs d'un lot au lieu de tout faire échouer.
- `stream` renvoie les morceaux au fil de l'eau ; une fonction ordinaire en fin de chaîne bloque la diffusion, un **générateur** la préserve.
- `ainvoke`, `abatch`, `astream` sont les versions asynchrones, à utiliser dans un serveur asynchrone.
- Le dictionnaire `config` (`run_name`, `tags`, `metadata`, `callbacks`, `max_concurrency`) règle l'exécution sans toucher aux données.

## Exercices

### Exercice 1 — Un lot robuste

Écrivez une chaîne qui convertit une chaîne de caractères en entier puis le double. Appliquez-la en lot à `["4", "dix", "21"]` sans faire échouer tout le lot, et affichez pour chaque entrée soit le résultat, soit le type de l'erreur.

```solution-python
from langchain_core.runnables import RunnableLambda

chaine = RunnableLambda(int) | RunnableLambda(lambda n: n * 2)
entrees = ["4", "dix", "21"]
for entree, r in zip(entrees, chaine.batch(entrees, return_exceptions=True)):
    print(entree, "->", type(r).__name__ if isinstance(r, Exception) else r)
```

```text
4 -> 8
dix -> ValueError
21 -> 42
```

### Exercice 2 — Diffuser en ajoutant un préfixe

À partir d'un `GenericFakeChatModel` qui répond « Votre facture est disponible », construisez une chaîne qui diffuse la réponse avec le préfixe `>> ` ajouté **uniquement au premier morceau**, sans bloquer la diffusion.

```solution-python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.output_parsers import StrOutputParser

def prefixer(morceaux):
    premier = True
    for morceau in morceaux:
        yield (">> " + morceau) if premier else morceau
        premier = False

modele = GenericFakeChatModel(messages=iter(["Votre facture est disponible"]))  # double de test
chaine = modele | StrOutputParser() | prefixer
print(list(chaine.stream("x")))
```

```text
['>> Votre', ' ', 'facture', ' ', 'est', ' ', 'disponible']
```

### Exercice 3 — Asynchrone

Écrivez une fonction `async` qui lance avec `asyncio.gather` trois appels `ainvoke` d'une chaîne qui renverse une chaîne de caractères (`texte[::-1]`), puis affiche la liste des résultats.

```solution-python
import asyncio

from langchain_core.runnables import RunnableLambda

async def main():
    renverser = RunnableLambda(lambda texte: texte[::-1])
    resultats = await asyncio.gather(*(renverser.ainvoke(m) for m in ["abc", "Facturo", "été"]))
    print(resultats)

asyncio.run(main())
```

```text
['cba', 'orutcaF', 'été']
```
"""

QUIZ_M1 = [
    ("single", "Quel paquet définit les interfaces communes (messages, prompts, Runnables) utilisées par toutes les intégrations ?", None,
     ["langchain-community", "langchain-openai", "langchain-core", "langsmith"], [2],
     "langchain-core contient les abstractions de base que tous les autres paquets implémentent. Les paquets d'intégration (langchain-openai…) fournissent des classes concrètes, langsmith est le client du service de traçage."),
    ("multiple", "Quelles affirmations sur les modèles factices de langchain_core sont exactes ?", None,
     ["Ils respectent la même interface qu'un vrai modèle de chat", "Ils génèrent du texte à partir de la question reçue",
      "Ils permettent de tester une chaîne sans réseau ni coût", "FakeListChatModel recommence au début de sa liste une fois celle-ci épuisée"], [0, 2, 3],
     "Ce sont des doubles de test : même interface (invoke, stream, batch), réponses écrites à l'avance, aucun réseau. Ils ne génèrent rien à partir de la question ; FakeListChatModel boucle sur sa liste de réponses."),
    ("single", "Comment fournir la clé d'API d'un fournisseur à une application LangChain ?", None,
     ["L'écrire dans le code, dans le constructeur du modèle", "La placer dans une variable d'environnement lue par le paquet d'intégration",
      "La mettre dans le prompt système", "La stocker dans un fichier commité pour que l'équipe y ait accès"], [1],
     "La clé doit rester hors du code et du dépôt : les paquets d'intégration lisent une variable d'environnement (OPENAI_API_KEY, ANTHROPIC_API_KEY…). Écrite dans le code ou commitée, elle fuit dans l'historique Git."),
    ("single", "Que renvoie modele.invoke(\"Bonjour\") pour un modèle de chat ?", None,
     ["Une chaîne de caractères", "Un HumanMessage", "Un dictionnaire JSON", "Un AIMessage"], [3],
     "Un modèle de chat renvoie un AIMessage, qui porte le texte (content, text), les éventuels tool_calls et les métadonnées d'usage. Pour obtenir une simple chaîne, on ajoute un StrOutputParser."),
    ("true_false", "Un modèle de chat se souvient des appels précédents faits sur le même objet modèle.", None,
     ["Vrai", "Faux"], [1],
     "Un modèle est sans état : chaque appel est indépendant. Pour qu'il tienne compte d'une conversation, l'application doit lui renvoyer l'historique complet à chaque appel."),
    ("multiple", "Quelles entrées invoke accepte-t-il pour un modèle de chat ?", None,
     ["Une chaîne, convertie en HumanMessage", "Une liste de tuples (rôle, texte)",
      "Une liste de dictionnaires {\"role\": ..., \"content\": ...}", "Un fichier PDF ouvert avec open()"], [0, 1, 2],
     "invoke convertit une chaîne, des tuples (rôle, texte) ou des dictionnaires role/content en liste de messages. Un fichier ouvert n'est pas une entrée valide : il faudrait d'abord en extraire le texte ou construire un bloc de contenu."),
    ("single", "Que produit ce gabarit avec input_variables ?", "ChatPromptTemplate.from_messages([\n    (\"system\", 'Répondez en JSON : {{\"ok\": true}}'),\n    (\"human\", \"{question}\"),\n])",
     ["['ok', 'question']", "['question']", "[]", "Une erreur à la création"], [1],
     "Les accolades doublées {{ }} sont des accolades littérales, pas des variables. Seule {question} est une variable du gabarit."),
    ("single", "À quoi sert MessagesPlaceholder dans un ChatPromptTemplate ?", None,
     ["À insérer une liste de messages de longueur variable, comme un historique", "À rendre une variable facultative dans un texte",
      "À afficher un message d'attente pendant la génération", "À traduire automatiquement les messages"], [0],
     "MessagesPlaceholder réserve un emplacement pour une liste de messages (typiquement l'historique de conversation) ; avec optional=True, la variable peut être omise."),
    ("single", "Quel est l'effet de prompt.partial(langue=\"français\") ?", None,
     ["Il traduit le prompt en français", "Il supprime la variable langue du message système",
      "Il crée un nouveau gabarit où langue est déjà remplie, et qui n'attend plus que les autres variables", "Il lève une erreur si langue n'est pas utilisée"], [2],
     "partial renvoie un nouveau gabarit avec certaines variables fixées. Ses input_variables ne contiennent plus que les variables restantes."),
    ("multiple", "Pourquoi utiliser FewShotChatMessagePromptTemplate ?", None,
     ["Pour insérer des exemples sous forme de paires de messages humain / assistant", "Pour réduire le nombre de jetons envoyés au modèle",
      "Pour guider le format des réponses par l'exemple", "Pour entraîner (ajuster) le modèle sur les exemples"], [0, 2],
     "Le few-shot ajoute des exemples dans le prompt, ce qui guide fortement le format. Il augmente au contraire le nombre de jetons envoyés, et il ne modifie pas les poids du modèle : ce n'est pas un entraînement."),
]

QUIZ_M2 = [
    ("single", "Que crée l'expression prompt | modele | StrOutputParser() ?", None,
     ["Une liste de trois Runnables exécutés en parallèle", "Une RunnableSequence où la sortie de chaque étape devient l'entrée de la suivante",
      "Un dictionnaire de résultats", "Un appel immédiat au modèle"], [1],
     "L'opérateur | construit une RunnableSequence ; rien n'est exécuté tant qu'on n'appelle pas invoke, batch ou stream. Chaque sortie est passée à l'étape suivante."),
    ("multiple", "Quelles méthodes toute chaîne LCEL possède-t-elle ?", None,
     ["invoke", "batch", "stream", "ainvoke"], [0, 1, 2, 3],
     "Toute chaîne est un Runnable et hérite donc de l'interface complète : invoke, batch, stream et leurs versions asynchrones (ainvoke, abatch, astream)."),
    ("single", "Que devient un dictionnaire placé dans une chaîne, par exemple {\"resume\": r, \"categorie\": c} | prompt ?", None,
     ["Une erreur de type", "Un RunnableParallel qui calcule chaque valeur à partir de la même entrée",
      "Un RunnableLambda qui renvoie le dictionnaire", "Un RunnableBranch"], [1],
     "La coercition automatique convertit un dictionnaire en RunnableParallel : chaque valeur reçoit la même entrée et le résultat est un dictionnaire avec les mêmes clés."),
    ("single", "Que renvoie cette chaîne ?", "chaine = RunnablePassthrough.assign(total=lambda d: d[\"a\"] + d[\"b\"])\nchaine.invoke({\"a\": 2, \"b\": 3})",
     ["5", "{'total': 5}", "{'a': 2, 'b': 3, 'total': 5}", "{'a': 2, 'b': 3}"], [2],
     "assign conserve toutes les clés de l'entrée et en ajoute de nouvelles. Pour ne garder que total, il faudrait ajouter .pick([\"total\"])."),
    ("single", "Dans une chaîne RAG, à quoi sert RunnablePassthrough() dans {\"contexte\": retriever, \"question\": RunnablePassthrough()} ?", None,
     ["À ignorer la question", "À faire suivre la question d'origine à côté du contexte calculé",
      "À mettre en cache le résultat du retriever", "À diffuser la réponse"], [1],
     "RunnablePassthrough renvoie son entrée inchangée : la question reste disponible pour le gabarit, à côté du contexte calculé par le retriever."),
    ("true_false", "Une RunnableLambda qui renvoie un Runnable déclenche l'exécution de ce Runnable avec la même entrée.", None,
     ["Vrai", "Faux"], [0],
     "C'est le mécanisme de routage recommandé : la fonction choisit une chaîne selon l'entrée, la renvoie, et LangChain l'exécute avec cette même entrée."),
    ("single", "Pourquoi utiliser config={\"max_concurrency\": 2} avec batch ?", None,
     ["Pour traiter seulement deux entrées", "Pour limiter le nombre d'appels simultanés et respecter les limites de débit du fournisseur",
      "Pour répéter chaque appel deux fois", "Pour forcer un traitement séquentiel inversé"], [1],
     "batch traite les entrées en parallèle ; max_concurrency borne le nombre d'appels en cours, ce qui évite de dépasser les limites de requêtes ou de jetons par minute."),
    ("multiple", "Une chaîne modele | StrOutputParser() | f est diffusée avec stream. Qu'est-ce qui est exact ?", None,
     ["Si f est une fonction ordinaire, on ne reçoit qu'un seul morceau à la fin", "Si f est un générateur qui fait yield pour chaque morceau, la diffusion est préservée",
      "stream renvoie toujours un seul morceau, quel que soit f", "Une fonction ordinaire fait échouer la chaîne"], [0, 1],
     "Une fonction ordinaire attend son entrée complète et bloque donc la diffusion (un seul morceau final), sans erreur. Un générateur traite le flux morceau par morceau et le préserve."),
    ("single", "Dans une fonction async d'un serveur web, comment appeler une chaîne ?", None,
     ["chaine.invoke(x)", "await chaine.ainvoke(x)", "chaine.batch([x])", "asyncio.run(chaine.invoke(x))"], [1],
     "Dans du code asynchrone, on utilise ainvoke avec await : la boucle d'événements peut traiter d'autres requêtes pendant l'attente. invoke bloquerait tout le serveur."),
    ("single", "Que fait batch([...], return_exceptions=True) si une entrée provoque une erreur ?", None,
     ["Tout le lot échoue", "L'entrée fautive est ignorée et la liste de sorties est plus courte",
      "L'exception est renvoyée à la place de la sortie de cette entrée, les autres sont traitées normalement", "L'entrée est relancée indéfiniment"], [2],
     "Avec return_exceptions=True, la liste de sorties garde la même longueur et le même ordre ; l'exception prend la place de la sortie concernée, ce qui permet de la traiter à part."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas : modèles, messages et prompts",
        "description": "Le rôle de LangChain et de ses paquets, les modèles de chat et leurs messages, les gabarits de prompts.",
        "status": "published",
        "lessons": [
            ("role-et-paquets", "Le rôle de LangChain et ses paquets",
             "Pourquoi un cadriciel, les paquets de l'écosystème, modèles factices et vrais fournisseurs.", M1_L1, 25),
            ("modeles-de-chat-et-messages", "Modèles de chat et messages",
             "SystemMessage, HumanMessage, AIMessage, métadonnées d'usage et modèle sans état.", M1_L2, 30),
            ("gabarits-de-prompts", "Les gabarits de prompts",
             "PromptTemplate, ChatPromptTemplate, partial, MessagesPlaceholder et exemples few-shot.", M1_L3, 30),
        ],
        "quiz": ("Quiz — Premiers pas : modèles, messages et prompts", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Composer des chaînes avec LCEL",
        "description": "L'interface Runnable, l'opérateur |, les exécutions parallèles, le routage, les lots, la diffusion et l'asynchrone.",
        "status": "published",
        "lessons": [
            ("lcel-et-runnables", "LCEL et l'interface Runnable",
             "L'opérateur |, StrOutputParser, RunnableLambda, coercition et décorateur @chain.", M2_L1, 30),
            ("parallele-passthrough-routage", "Parallélisme, passthrough et routage",
             "RunnableParallel, RunnablePassthrough, assign, pick et fonctions de routage.", M2_L2, 30),
            ("batch-stream-async", "Lots, diffusion et asynchrone",
             "batch, max_concurrency, stream, générateurs, ainvoke et configuration d'exécution.", M2_L3, 25),
        ],
        "quiz": ("Quiz — Composer des chaînes avec LCEL", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Sorties structurées et RAG",
        "description": "Analyseurs de sortie et modèles Pydantic, découpage, plongements, base vectorielle en mémoire et chaîne RAG.",
        "status": "published",
        "lessons": [
            ("sorties-structurees", "Analyseurs et sorties structurées",
             "StrOutputParser, JsonOutputParser, PydanticOutputParser et with_structured_output.", _m35.M3_L1, 30),
            ("decoupage-plongements-vector-store", "Découpage, plongements et base vectorielle",
             "Documents, découpeurs de texte, interface Embeddings et InMemoryVectorStore.", _m35.M3_L2, 30),
            ("chaine-rag", "Construire une chaîne RAG",
             "Retriever, mise en forme du contexte, sources, seuil de pertinence et refus.", _m35.M3_L3, 30),
        ],
        "quiz": ("Quiz — Sorties structurées et RAG", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Outils, mémoire et robustesse",
        "description": "Définir des outils et traiter les appels d'outils, gérer l'historique et la mémoire, gérer erreurs, retries et solutions de repli.",
        "status": "published",
        "lessons": [
            ("outils-et-appels-d-outils", "Outils et appels d'outils",
             "@tool, schémas, bind_tools, tool_calls, ToolMessage et boucle d'exécution.", _m35.M4_L1, 30),
            ("historique-et-memoire", "Historique de conversation et mémoire",
             "Historique explicite, sessions, trim_messages et persistance avec LangGraph.", _m35.M4_L2, 30),
            ("erreurs-retries-fallbacks", "Erreurs, retries et solutions de repli",
             "with_retry, with_fallbacks, délais, limiteur de débit et erreurs d'analyse.", _m35.M4_L3, 25),
        ],
        "quiz": ("Quiz — Outils, mémoire et robustesse", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Tester, observer et déployer",
        "description": "Callbacks et traçage local, tests automatisés d'une chaîne, exposition derrière une API, puis un mini-projet complet.",
        "status": "published",
        "lessons": [
            ("callbacks-tracage-tests", "Callbacks, traçage et tests",
             "Gestionnaires de callbacks, suivi des jetons, événements et tests avec des doubles.", _m35.M5_L1, 30),
            ("deployer-une-chaine", "Déployer une chaîne derrière une API",
             "Une API HTTP testée, variables d'environnement, coûts et observabilité.", _m35.M5_L2, 30),
            ("mini-projet-assistant-documentaire", "Mini-projet : l'assistant documentaire de Facturo",
             "RAG, outil et historique réunis dans un assistant testé.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Tester, observer et déployer", _m35.QUIZ_M5),
    },
]
