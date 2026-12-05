"""Modules 3 à 5 de « LangGraph » (importé par content/langgraph.py).

Même conventions que langgraph.py : chaque bloc ```python suivi d'un ```text est autonome, déterministe
et sa sortie est réelle (langgraph 1.2.25, langchain-core 1.9.1). Aucun réseau ; les modèles sont des
doubles de test (GenericFakeChatModel ou fonctions à règles). Les fonctions qui branchent un vrai modèle
ou un point de contrôle durable sont définies mais jamais appelées, et le texte le signale.
"""

# ---------------------------------------------------------------------------
# Module 3 — Outils, persistance et reprise
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Rappel : un modèle demande, votre code exécute

Vous avez vu dans les formations LLM et LangChain le principe de l'**appel d'outils** (*tool calling*) : on décrit des outils au modèle ; face à une question, celui-ci peut répondre par un `AIMessage` contenant des **demandes d'appel** (`tool_calls`) au lieu d'un texte. Votre application exécute les outils, renvoie chaque résultat dans un `ToolMessage` (relié à la demande par son `tool_call_id`), puis rappelle le modèle, qui rédige sa réponse ou demande un autre outil.

Ce va-et-vient est exactement une **boucle** : c'est le cas d'usage historique de LangGraph. On le construit avec deux nœuds et une arête conditionnelle :

- le nœud `agent` appelle le modèle et ajoute sa réponse aux messages ;
- le nœud `tools` exécute les demandes d'appel ;
- après `agent`, on va vers `tools` s'il y a des demandes, sinon on termine ; après `tools`, on revient toujours à `agent`.

LangGraph fournit les deux pièces génériques : `ToolNode`, un nœud qui exécute les outils demandés dans le dernier message, et `tools_condition`, la fonction de routage correspondante.

## Un modèle factice qui demande des outils

Pour exécuter les exemples sans réseau, on utilise `GenericFakeChatModel` de `langchain_core`. C'est un **double de test** : il ne lit pas la question et renvoie, à chaque appel, le message suivant d'une liste écrite à l'avance. On peut donc lui faire « demander » un outil, puis « répondre » une fois le résultat reçu. Cela permet de tester toute la mécanique du graphe de façon reproductible ; la qualité des décisions, elle, dépend du vrai modèle que vous brancherez. Dans l'exemple suivant, le premier message scripté contient une demande d'appel (`tool_calls`), le second la réponse finale.

## L'agent complet

Les outils sont créés avec le décorateur `@tool` de `langchain_core` (formation LangChain). On passe ici la description en paramètre ; une docstring ferait le même office. Le **schéma des arguments** est déduit des annotations de type.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.tools import tool
from langgraph.graph import MessagesState, StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition

COMMANDES = {"CMD-1042": "expédiée, livraison prévue jeudi"}

@tool(description="Renvoie le statut d'une commande à partir de son numéro (format CMD-1234).")
def statut_commande(numero: str) -> str:
    return COMMANDES.get(numero, "commande introuvable")

# Double de test : réponses écrites à l'avance (voir plus bas pour un vrai modèle).
modele = GenericFakeChatModel(messages=iter([
    AIMessage(content="", tool_calls=[{"name": "statut_commande", "args": {"numero": "CMD-1042"}, "id": "appel-1"}]),
    AIMessage(content="Votre commande CMD-1042 est expédiée ; livraison prévue jeudi."),
]))

def agent(etat: MessagesState) -> dict:
    return {"messages": [modele.invoke(etat["messages"])]}

constructeur = StateGraph(MessagesState)
constructeur.add_node("agent", agent)
constructeur.add_node("tools", ToolNode([statut_commande]))
constructeur.add_edge(START, "agent")
constructeur.add_conditional_edges("agent", tools_condition)   # "tools" ou fin
constructeur.add_edge("tools", "agent")
app = constructeur.compile()

resultat = app.invoke({"messages": [HumanMessage("Où en est ma commande CMD-1042 ?")]})
for message in resultat["messages"]:
    detail = message.tool_calls if getattr(message, "tool_calls", None) else message.content
    print(f"{type(message).__name__:<12}", detail)
print(statut_commande.args)
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
HumanMessage Où en est ma commande CMD-1042 ?
AIMessage    [{'name': 'statut_commande', 'args': {'numero': 'CMD-1042'}, 'id': 'appel-1', 'type': 'tool_call'}]
ToolMessage  expédiée, livraison prévue jeudi
AIMessage    Votre commande CMD-1042 est expédiée ; livraison prévue jeudi.
{'numero': {'title': 'Numero', 'type': 'string'}}
graph TD;
    __start__ --> agent;
    agent -.-> __end__;
    agent -.-> tools;
    tools --> agent;

```

Lisez la conversation de haut en bas : la question, la demande d'appel (avec son identifiant `appel-1`), le résultat de l'outil, puis la réponse finale. Dans le dessin, `agent` a deux sorties conditionnelles (`tools` ou `__end__`), et `tools` revient toujours vers `agent` : c'est la boucle « agir puis observer ».

## Ce que fait tools_condition

`tools_condition` regarde le **dernier message** de l'état : s'il contient des `tool_calls`, elle renvoie `"tools"`, sinon `"__end__"` (la valeur de `END`). Votre nœud d'outils doit donc s'appeler `"tools"`, ou bien vous fournissez une table de correspondance. C'est une fonction ordinaire, que l'on peut tester seule :

```python
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.prebuilt import tools_condition

avec_appel = AIMessage(content="", tool_calls=[{"name": "statut_commande", "args": {"numero": "CMD-1"}, "id": "a1"}])
sans_appel = AIMessage(content="Bonjour !")
print(tools_condition({"messages": [HumanMessage("?"), avec_appel]}))
print(tools_condition({"messages": [HumanMessage("?"), sans_appel]}))
```

```text
tools
__end__
```

## Plusieurs demandes dans un même message

Un modèle peut demander **plusieurs outils à la fois**. `ToolNode` les exécute tous (en parallèle) et renvoie un `ToolMessage` par demande, dans l'ordre des demandes, chacun portant le `tool_call_id` correspondant.

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.graph import MessagesState, StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition

@tool(description="Renvoie le statut d'une commande.")
def statut_commande(numero: str) -> str:
    return {"CMD-1": "livrée", "CMD-2": "en préparation"}.get(numero, "introuvable")

@tool(description="Renvoie le délai de remboursement en jours ouvrés selon le moyen de paiement.")
def delai_remboursement(moyen: str) -> int:
    return {"carte": 5, "virement": 10}.get(moyen, 15)

modele = GenericFakeChatModel(messages=iter([
    AIMessage(content="", tool_calls=[
        {"name": "statut_commande", "args": {"numero": "CMD-2"}, "id": "a1"},
        {"name": "delai_remboursement", "args": {"moyen": "carte"}, "id": "a2"},
    ]),
    AIMessage(content="CMD-2 est en préparation ; un remboursement par carte prend 5 jours ouvrés."),
]))

constructeur = StateGraph(MessagesState)
constructeur.add_node("agent", lambda etat: {"messages": [modele.invoke(etat["messages"])]})
constructeur.add_node("tools", ToolNode([statut_commande, delai_remboursement]))
constructeur.add_edge(START, "agent")
constructeur.add_conditional_edges("agent", tools_condition)
constructeur.add_edge("tools", "agent")
resultat = constructeur.compile().invoke({"messages": [HumanMessage("CMD-2 et délai si j'annule ?")]})
for message in resultat["messages"]:
    if isinstance(message, ToolMessage):
        print(message.tool_call_id, message.name, "->", message.content)
print(resultat["messages"][-1].content)
```

```text
a1 statut_commande -> en préparation
a2 delai_remboursement -> 5
CMD-2 est en préparation ; un remboursement par carte prend 5 jours ouvrés.
```

## Les erreurs d'outils

Les arguments sont produits par le modèle : ils peuvent être faux. Par défaut, `ToolNode` distingue deux cas :

- **arguments invalides** (type incorrect, paramètre manquant) ou **outil inconnu** : l'erreur est renvoyée au modèle dans un `ToolMessage` de statut `"error"`, pour qu'il corrige sa demande ;
- **exception levée par l'outil lui-même** (division par zéro, service en panne) : elle est **propagée** et interrompt le graphe.

Le paramètre `handle_tool_errors` change ce comportement : `True` transforme toute exception en message d'erreur, une chaîne fournit un message fixe, `False` propage tout.

```python
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langgraph.graph import MessagesState, StateGraph, START
from langgraph.prebuilt import ToolNode

@tool(description="Calcule le montant remboursé par article.")
def montant_par_article(total: float, articles: int) -> float:
    return round(total / articles, 2)

def executer(noeud_outils, appel):
    constructeur = StateGraph(MessagesState)
    constructeur.add_node("tools", noeud_outils)
    constructeur.add_edge(START, "tools")
    etat = constructeur.compile().invoke({"messages": [AIMessage(content="", tool_calls=[appel])]})
    return etat["messages"][-1]

defaut = ToolNode([montant_par_article])
for appel in [{"name": "montant_par_article", "args": {"total": 60, "articles": 4}, "id": "a"},
              {"name": "montant_par_article", "args": {"total": "soixante"}, "id": "b"},
              {"name": "supprimer_client", "args": {}, "id": "c"}]:
    message = executer(defaut, appel)
    print(f"[{message.status}]", message.content.replace("\n", " | "))

appel_fautif = {"name": "montant_par_article", "args": {"total": 60, "articles": 0}, "id": "d"}
try:
    executer(defaut, appel_fautif)
except ZeroDivisionError:
    print("Exception de l'outil propagée : ZeroDivisionError")
tolerant = ToolNode([montant_par_article], handle_tool_errors="Calcul impossible : vérifiez le nombre d'articles.")
message = executer(tolerant, appel_fautif)
print(f"[{message.status}]", message.content)
```

```text
[success] 15.0
[error] Error invoking tool 'montant_par_article' with kwargs {'total': 'soixante'} with error: |  total: Input should be a valid number, unable to parse string as a number | articles: Field required |  Please fix the error and try again.
[error] Error: supprimer_client is not a valid tool, try one of [montant_par_article].
Exception de l'outil propagée : ZeroDivisionError
[error] Calcul impossible : vérifiez le nombre d'articles.
```

Remarquez la troisième ligne : l'outil `supprimer_client` n'existe pas, il n'est **jamais exécuté**. `ToolNode` ne connaît que les outils que vous lui donnez : c'est une **liste blanche**. Gardez-la courte et n'y mettez pas d'outil irréversible sans validation humaine (module 4).

## Brancher un vrai modèle (non exécuté ici)

Avec un vrai fournisseur, deux choses changent : le modèle doit **connaître les outils**, ce que fait `bind_tools`, et il faut une clé d'API, lue dans une variable d'environnement (jamais écrite dans le code). Le reste du graphe est identique. La fonction ci-dessous est **définie mais pas appelée** : le paquet `langchain` et le paquet du fournisseur ne sont pas installés dans l'environnement de cette formation, et aucun réseau n'est disponible. Le nom du modèle est un exemple à remplacer.

```python
def construire_agent_reel(outils):
    # Non exécuté dans cette formation : nécessite `pip install langchain langchain-openai`
    # (ou le paquet d'un autre fournisseur) et une clé dans la variable d'environnement prévue.
    from langchain.chat_models import init_chat_model
    from langgraph.graph import MessagesState, StateGraph, START
    from langgraph.prebuilt import ToolNode, tools_condition

    modele = init_chat_model("nom-du-modele", model_provider="openai").bind_tools(outils)

    def agent(etat: MessagesState) -> dict:
        return {"messages": [modele.invoke(etat["messages"])]}

    constructeur = StateGraph(MessagesState)
    constructeur.add_node("agent", agent)
    constructeur.add_node("tools", ToolNode(outils))
    constructeur.add_edge(START, "agent")
    constructeur.add_conditional_edges("agent", tools_condition)
    constructeur.add_edge("tools", "agent")
    return constructeur.compile()
```

`GenericFakeChatModel` ne prend pas en charge `bind_tools` (l'appel lève `NotImplementedError`) : c'est pourquoi les exemples l'utilisent sans. Dans vos tests, vous pouvez rendre le modèle **injectable** (un paramètre de la fonction qui construit le graphe) pour passer le vrai modèle en production et le double en test.

> LangGraph proposait une fonction prête à l'emploi, `create_react_agent`, qui construit exactement ce graphe. Dans la version utilisée, elle est **dépréciée** : son avertissement indique qu'elle a été déplacée vers `langchain.agents` sous le nom `create_agent`. Construire la boucle vous-même, comme ici, reste le meilleur moyen de la comprendre et de la personnaliser.

## À retenir

- La boucle d'outils = `agent` → `tools_condition` → `tools` (`ToolNode`) → `agent`.
- `tools_condition` renvoie `"tools"` si le dernier message contient des `tool_calls`, sinon `"__end__"`.
- `ToolNode` exécute toutes les demandes du dernier message et renvoie un `ToolMessage` par demande (`tool_call_id`).
- Par défaut : arguments invalides et outil inconnu → message d'erreur au modèle ; exception de l'outil → propagée. `handle_tool_errors` ajuste ce comportement.
- `GenericFakeChatModel` est un double de test scripté ; en production, `bind_tools` sur un vrai modèle, clé dans l'environnement.

## Exercices

### Exercice 1 — Scénario à deux outils successifs

Écrivez un agent factice qui demande d'abord `statut_commande("CMD-7")`, puis, après avoir lu le résultat, `delai_remboursement("virement")`, puis répond. Affichez le nom de chaque nœud exécuté grâce à `stream`.

```solution-python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.tools import tool
from langgraph.graph import MessagesState, StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition

@tool(description="Renvoie le statut d'une commande.")
def statut_commande(numero: str) -> str:
    return "annulée" if numero == "CMD-7" else "introuvable"

@tool(description="Renvoie le délai de remboursement en jours ouvrés.")
def delai_remboursement(moyen: str) -> int:
    return {"carte": 5, "virement": 10}.get(moyen, 15)

modele = GenericFakeChatModel(messages=iter([
    AIMessage(content="", tool_calls=[{"name": "statut_commande", "args": {"numero": "CMD-7"}, "id": "a1"}]),
    AIMessage(content="", tool_calls=[{"name": "delai_remboursement", "args": {"moyen": "virement"}, "id": "a2"}]),
    AIMessage(content="CMD-7 est annulée ; remboursement par virement sous 10 jours ouvrés."),
]))

constructeur = StateGraph(MessagesState)
constructeur.add_node("agent", lambda etat: {"messages": [modele.invoke(etat["messages"])]})
constructeur.add_node("tools", ToolNode([statut_commande, delai_remboursement]))
constructeur.add_edge(START, "agent")
constructeur.add_conditional_edges("agent", tools_condition)
constructeur.add_edge("tools", "agent")
app = constructeur.compile()

for etape in app.stream({"messages": [HumanMessage("Ma commande CMD-7 ?")]}):
    nom, maj = next(iter(etape.items()))
    print(nom, "->", maj["messages"][-1].content or maj["messages"][-1].tool_calls[0]["name"])
```

```text
agent -> statut_commande
tools -> annulée
agent -> delai_remboursement
tools -> 10
agent -> CMD-7 est annulée ; remboursement par virement sous 10 jours ouvrés.
```

### Exercice 2 — Comprendre les statuts

Sans exécuter de code : pour chacun des appels suivants envoyés à un `ToolNode([montant_par_article])` par défaut, dites si le résultat est un `ToolMessage` de statut `success`, un `ToolMessage` de statut `error`, ou une exception : (a) `{"total": 30, "articles": 3}` ; (b) `{"total": 30}` ; (c) `{"total": 30, "articles": 0}` ; (d) un appel à `rembourser_tout`.

```solution-text
(a) success : « 10.0 ».
(b) error : argument « articles » manquant, l'erreur de validation est renvoyée au modèle.
(c) exception ZeroDivisionError propagée : l'erreur vient de l'outil lui-même (comportement par défaut).
(d) error : outil inconnu, jamais exécuté (liste blanche).
```
"""

M3_L2 = r"""
## Sans mémoire, chaque appel repart de zéro

Un graphe compilé sans option ne garde **rien** entre deux appels : `invoke` part de l'entrée fournie et l'état disparaît à la fin. Pour un assistant conversationnel, c'est rédhibitoire : le client devrait répéter son nom et son numéro de commande à chaque message.

La solution de LangGraph est le **point de contrôle** (*checkpoint*) : une sauvegarde de l'état prise automatiquement après **chaque super-étape**. L'objet qui enregistre ces sauvegardes s'appelle un *checkpointer*. On le fournit à la compilation :

```text
app = constructeur.compile(checkpointer=InMemorySaver())
```

`InMemorySaver` (du module `langgraph.checkpoint.memory`) garde les points de contrôle dans la mémoire du processus : parfait pour apprendre et tester, mais tout est perdu à l'arrêt du programme. La leçon 5.2 présente les versions durables.

## Le thread : un fil de conversation

Les points de contrôle sont rangés par **thread** (fil d'exécution), identifié par un `thread_id` que vous choisissez : un identifiant de conversation, de ticket, de dossier client… Il se passe dans la **configuration** de chaque appel :

```text
config = {"configurable": {"thread_id": "ticket-1042"}}
app.invoke(entree, config)
```

Avec un checkpointer, le `thread_id` est **obligatoire** :

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver

class Etat(TypedDict):
    texte: str

constructeur = StateGraph(Etat)
constructeur.add_node("echo", lambda etat: {})
constructeur.add_edge(START, "echo")
app = constructeur.compile(checkpointer=InMemorySaver())
try:
    app.invoke({"texte": "bonjour"})
except ValueError as erreur:
    print(erreur)
```

```text
Checkpointer requires one or more of the following 'configurable' keys: thread_id, checkpoint_ns, checkpoint_id
```

## Un assistant qui se souvient

L'assistant ci-dessous est une fonction à règles, déterministe (un double de test à la place d'un LLM) : il retient un prénom quand on le lui donne et le retrouve dans l'historique quand on le lui demande. Le point important est ailleurs : à chaque appel, on ne transmet **que le nouveau message**. Le réducteur `add_messages` l'ajoute à l'historique **restauré depuis le dernier point de contrôle** du thread.

```python
import re
from langchain_core.messages import AIMessage
from langgraph.graph import MessagesState, StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver

def assistant(etat: MessagesState) -> dict:
    dernier = etat["messages"][-1].content
    nom = re.search(r"je m'appelle (\w+)", dernier, re.I)
    if nom:
        return {"messages": [AIMessage(f"Enchanté, {nom.group(1)} !")]}
    if "comment je m'appelle" in dernier.lower():
        for message in reversed(etat["messages"]):
            trouve = re.search(r"je m'appelle (\w+)", message.content, re.I)
            if trouve:
                return {"messages": [AIMessage(f"Vous vous appelez {trouve.group(1)}.")]}
        return {"messages": [AIMessage("Je ne connais pas encore votre prénom.")]}
    return {"messages": [AIMessage("Je vous écoute.")]}

constructeur = StateGraph(MessagesState)
constructeur.add_node(assistant)
constructeur.add_edge(START, "assistant")
app = constructeur.compile(checkpointer=InMemorySaver())

def dire(texte, thread):
    etat = app.invoke({"messages": [("user", texte)]}, {"configurable": {"thread_id": thread}})
    print(f"[{thread}] {texte} -> {etat['messages'][-1].content} ({len(etat['messages'])} messages)")

dire("Bonjour, je m'appelle Amina", "conv-1")
dire("Ma commande est en retard", "conv-1")
dire("Au fait, comment je m'appelle ?", "conv-1")
dire("Comment je m'appelle ?", "conv-2")
```

```text
[conv-1] Bonjour, je m'appelle Amina -> Enchanté, Amina ! (2 messages)
[conv-1] Ma commande est en retard -> Je vous écoute. (4 messages)
[conv-1] Au fait, comment je m'appelle ? -> Vous vous appelez Amina. (6 messages)
[conv-2] Comment je m'appelle ? -> Je ne connais pas encore votre prénom. (2 messages)
```

Le thread `conv-1` accumule les messages (2, 4, puis 6) et retrouve le prénom donné deux échanges plus tôt. Le thread `conv-2` est **isolé** : il ne voit rien de `conv-1`. Dans une application, un `thread_id` mal choisi (partagé entre deux clients) serait donc une **fuite de données** : dérivez-le d'identifiants que vous contrôlez côté serveur, jamais d'une valeur fournie librement par le client.

## Lire l'état sauvegardé : get_state

`app.get_state(config)` renvoie un instantané (`StateSnapshot`) du dernier point de contrôle du thread :

| Attribut | Contenu |
|---|---|
| `values` | les valeurs de l'état |
| `next` | les nœuds qui restent à exécuter (vide si le graphe est terminé) |
| `config` | la configuration qui désigne ce point de contrôle précis (`thread_id`, `checkpoint_id`…) |
| `metadata` | notamment `step` (numéro de super-étape) et `source` (`"input"`, `"loop"`, `"update"`…) |
| `tasks` | les tâches en attente, avec leur éventuelle erreur ou interruption |
| `created_at`, `parent_config` | la date de création et le point de contrôle précédent |

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Ticket(TypedDict):
    texte: str
    journal: Annotated[list[str], operator.add]

constructeur = StateGraph(Ticket)
constructeur.add_node("recevoir", lambda etat: {"journal": ["reçu"]})
constructeur.add_node("classer", lambda etat: {"journal": ["classé"]})
constructeur.add_edge(START, "recevoir")
constructeur.add_edge("recevoir", "classer")
constructeur.add_edge("classer", END)
app = constructeur.compile(checkpointer=InMemorySaver())

config = {"configurable": {"thread_id": "ticket-7"}}
app.invoke({"texte": "Colis abîmé", "journal": []}, config)
instantane = app.get_state(config)
print(instantane.values)
print("next :", instantane.next)
print("step :", instantane.metadata["step"], "| source :", instantane.metadata["source"])
print(sorted(instantane.config["configurable"]))
print("points de contrôle :", len(list(app.get_state_history(config))))
```

```text
{'texte': 'Colis abîmé', 'journal': ['reçu', 'classé']}
next : ()
step : 2 | source : loop
['checkpoint_id', 'checkpoint_ns', 'thread_id']
points de contrôle : 4
```

Quatre points de contrôle pour deux nœuds : un pour l'entrée (étape −1), un après l'écriture de l'entrée dans l'état depuis `START` (étape 0), puis un après chaque nœud. Les identifiants de point de contrôle (`checkpoint_id`) changent à chaque exécution : ne les écrivez jamais en dur, lisez-les dans les instantanés (leçon suivante).

## Continuer un graphe terminé

Que se passe-t-il si l'on rappelle `invoke` sur un thread dont le graphe est terminé ? L'exécution **repart de START** avec l'état sauvegardé, auquel s'applique la nouvelle entrée (via les réducteurs). C'est exactement ce qui fait fonctionner la conversation : chaque message relance le graphe sur l'historique existant.

## Garder un historique raisonnable

Un historique qui grossit sans fin coûte cher (chaque appel au modèle relit tous les messages) et finit par dépasser la fenêtre de contexte (formation LLM). Un nœud peut **supprimer** les anciens messages grâce à `RemoveMessage`, que `add_messages` sait interpréter. Les messages reçoivent automatiquement un identifiant quand ils n'en ont pas, ce qui permet de les désigner.

```python
from langchain_core.messages import AIMessage, RemoveMessage
from langgraph.graph import MessagesState, StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

GARDER = 4

def repondre(etat: MessagesState) -> dict:
    return {"messages": [AIMessage(f"Réponse à « {etat['messages'][-1].content} »")]}

def elaguer(etat: MessagesState) -> dict:
    anciens = etat["messages"][:-GARDER]
    return {"messages": [RemoveMessage(id=m.id) for m in anciens]}

constructeur = StateGraph(MessagesState)
constructeur.add_node(repondre)
constructeur.add_node(elaguer)
constructeur.add_edge(START, "repondre")
constructeur.add_edge("repondre", "elaguer")
constructeur.add_edge("elaguer", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "long"}}
for question in ["Q1", "Q2", "Q3", "Q4"]:
    etat = app.invoke({"messages": [("user", question)]}, config)
print([m.content for m in etat["messages"]])
```

```text
['Q3', 'Réponse à « Q3 »', 'Q4', 'Réponse à « Q4 »']
```

Supprimer brutalement les anciens messages fait perdre des informations (le prénom donné au début, par exemple). Une variante courante consiste à les **résumer** dans une clé de l'état avant de les supprimer ; le résumé est alors ajouté au prompt du modèle.

## Oublier un thread

Les points de contrôle contiennent **tout l'état**, y compris des données personnelles. Le checkpointer propose `delete_thread(thread_id)` pour effacer un thread entier, par exemple à la demande d'un client ou à l'expiration d'une durée de conservation.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver

class Etat(TypedDict):
    email: str

constructeur = StateGraph(Etat)
constructeur.add_node("noter", lambda etat: {})
constructeur.add_edge(START, "noter")
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "client-42"}}
app.invoke({"email": "amina@exemple.fr"}, config)
print("avant :", app.get_state(config).values)
app.checkpointer.delete_thread("client-42")
print("après :", app.get_state(config).values, "| points de contrôle :", len(list(app.get_state_history(config))))
```

```text
avant : {'email': 'amina@exemple.fr'}
après : {} | points de contrôle : 0
```

## À retenir

- Un **checkpointer** (`compile(checkpointer=...)`) sauvegarde l'état après chaque super-étape ; `InMemorySaver` est réservé aux essais.
- Les points de contrôle sont rangés par **thread** ; le `thread_id` se passe dans `{"configurable": {"thread_id": ...}}` et devient obligatoire.
- Avec `add_messages`, on n'envoie que le nouveau message : l'historique est restauré depuis le thread.
- `get_state(config)` donne `values`, `next`, `metadata`, `tasks`… ; `get_state_history` liste tous les points de contrôle.
- Élaguez ou résumez les longs historiques (`RemoveMessage`) ; effacez un thread avec `delete_thread`.

## Exercices

### Exercice 1 — Un compteur par client

Écrivez un graphe dont l'état contient `visites: Annotated[int, operator.add]` et un nœud qui renvoie `{"visites": 1}`. Appelez-le trois fois pour le thread `"amina"` et une fois pour `"lucas"`, en passant `{"visites": 0}` en entrée. Affichez le compteur de chaque thread.

```solution-python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver

class Etat(TypedDict):
    visites: Annotated[int, operator.add]

constructeur = StateGraph(Etat)
constructeur.add_node("compter", lambda etat: {"visites": 1})
constructeur.add_edge(START, "compter")
app = constructeur.compile(checkpointer=InMemorySaver())

for thread in ["amina", "amina", "amina", "lucas"]:
    app.invoke({"visites": 0}, {"configurable": {"thread_id": thread}})
for thread in ["amina", "lucas"]:
    print(thread, app.get_state({"configurable": {"thread_id": thread}}).values)
```

```text
amina {'visites': 3}
lucas {'visites': 1}
```

```solution-text
L'entrée {"visites": 0} passe elle aussi par le réducteur : elle ajoute 0, puis le nœud ajoute 1.
Amina : 3 appels → 3 ; Lucas : 1 appel → 1. Les deux threads sont indépendants.
```

### Exercice 2 — Choisir le thread_id

Une boutique veut un assistant où chaque client peut avoir plusieurs conversations, et où un conseiller reprend une conversation précise. Proposez une construction du `thread_id` et dites ce qu'il ne faut surtout pas faire.

```solution-text
thread_id = identifiant interne du client + identifiant de la conversation, par exemple « client-1842:conv-3 »,
tous deux générés et vérifiés côté serveur (le client authentifié ne peut accéder qu'à ses propres conversations).
À éviter : utiliser une valeur fournie librement par le navigateur (un client pourrait lire la conversation d'un autre),
ou un identifiant unique partagé par tous les clients (les historiques se mélangeraient).
```
"""

M3_L3 = r"""
## Une panne au milieu du traitement

Un traitement à plusieurs étapes finit toujours par rencontrer une panne : un service externe indisponible, un délai dépassé, une exception imprévue. Sans sauvegarde, il faut tout recommencer, y compris les étapes coûteuses (appels au modèle) ou déjà visibles (un courriel envoyé). Avec un checkpointer, l'état est sauvegardé après chaque super-étape réussie : on peut **reprendre** à l'étape qui a échoué.

## Reprendre après une erreur

Le graphe ci-dessous charge un dossier, puis appelle un service de remboursement qui est en panne au premier essai. On compte les exécutions de chaque nœud pour vérifier ce qui est rejoué.

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Dossier(TypedDict):
    client: str
    journal: Annotated[list[str], operator.add]

executions = {"charger": 0, "rembourser": 0}
service_disponible = False

def charger(etat: Dossier) -> dict:
    executions["charger"] += 1
    return {"journal": [f"dossier de {etat['client']} chargé"]}

def rembourser(etat: Dossier) -> dict:
    executions["rembourser"] += 1
    if not service_disponible:
        raise ConnectionError("service de remboursement indisponible")
    return {"journal": ["remboursement effectué"]}

constructeur = StateGraph(Dossier)
constructeur.add_node(charger)
constructeur.add_node(rembourser)
constructeur.add_edge(START, "charger")
constructeur.add_edge("charger", "rembourser")
constructeur.add_edge("rembourser", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "dossier-12"}}

try:
    app.invoke({"client": "Karim", "journal": []}, config)
except ConnectionError as erreur:
    print("Échec :", erreur)

instantane = app.get_state(config)
print("Sauvegardé :", instantane.values["journal"], "| next :", instantane.next)
print("Erreur enregistrée :", [(t.name, t.error) for t in instantane.tasks])

service_disponible = True                      # le service est rétabli
print("Reprise :", app.invoke(None, config)["journal"])
print("Exécutions :", executions)
```

```text
Échec : service de remboursement indisponible
Sauvegardé : ['dossier de Karim chargé'] | next : ('rembourser',)
Erreur enregistrée : [('rembourser', "ConnectionError('service de remboursement indisponible')")]
Reprise : ['dossier de Karim chargé', 'remboursement effectué']
Exécutions : {'charger': 1, 'rembourser': 2}
```

La clé est l'appel `app.invoke(None, config)` : l'entrée `None` signifie « ne rien ajouter, **continuer** depuis le dernier point de contrôle ». Le nœud `charger` n'a été exécuté qu'**une fois** ; seul `rembourser` a été rejoué.

> Une reprise rejoue le nœud qui a échoué **depuis son début**. Si ce nœud avait déjà produit un effet extérieur avant de lever l'exception (un premier courriel, un premier paiement), cet effet se reproduira. Rendez les effets **idempotents** (une clé d'idempotence côté service de paiement, par exemple) ou isolez chaque effet dans son propre nœud, placé après les étapes susceptibles d'échouer.

## Les branches parallèles réussies sont conservées

Quand plusieurs nœuds s'exécutent dans la même super-étape et que l'un d'eux échoue, les écritures des nœuds qui ont réussi sont enregistrées (on parle d'écritures en attente, *pending writes*). À la reprise, seul le nœud en échec est rejoué :

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver

class Etat(TypedDict):
    avis: Annotated[list[str], operator.add]

executions = {"juridique": 0, "comptable": 0}
panne = True

def juridique(etat: Etat) -> dict:
    executions["juridique"] += 1
    return {"avis": ["juridique : conforme"]}

def comptable(etat: Etat) -> dict:
    executions["comptable"] += 1
    if panne:
        raise TimeoutError("délai dépassé")
    return {"avis": ["comptable : budget disponible"]}

constructeur = StateGraph(Etat)
constructeur.add_node(juridique)
constructeur.add_node(comptable)
constructeur.add_edge(START, "juridique")
constructeur.add_edge(START, "comptable")
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "avis-3"}}
try:
    app.invoke({"avis": []}, config)
except TimeoutError:
    print("Échec de la super-étape")
panne = False
print(sorted(app.invoke(None, config)["avis"]))
print(executions)
```

```text
Échec de la super-étape
['comptable : budget disponible', 'juridique : conforme']
{'juridique': 1, 'comptable': 2}
```

## Réessayer automatiquement : RetryPolicy

Pour les pannes **passagères** (réseau, limite de débit), inutile d'attendre une reprise manuelle : une **politique de nouvelles tentatives** se déclare par nœud, avec `add_node(..., retry_policy=RetryPolicy(...))`. Ses principaux paramètres : `max_attempts` (nombre total de tentatives), `initial_interval` (attente avant la deuxième tentative, en secondes), `backoff_factor` (multiplicateur de l'attente à chaque échec), `max_interval`, `jitter` (variation aléatoire de l'attente) et `retry_on` (les exceptions qui justifient une nouvelle tentative).

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START
from langgraph.types import RetryPolicy

class Etat(TypedDict):
    journal: Annotated[list[str], operator.add]

tentatives = {"n": 0}

def appeler_transporteur(etat: Etat) -> dict:
    tentatives["n"] += 1
    if tentatives["n"] < 3:
        raise ConnectionError(f"échec réseau n° {tentatives['n']}")
    return {"journal": [f"suivi obtenu à la tentative {tentatives['n']}"]}

politique = RetryPolicy(max_attempts=3, initial_interval=0.01, backoff_factor=2.0,
                        jitter=False, retry_on=ConnectionError)
constructeur = StateGraph(Etat)
constructeur.add_node("transporteur", appeler_transporteur, retry_policy=politique)
constructeur.add_edge(START, "transporteur")
print(constructeur.compile().invoke({"journal": []}))
```

```text
{'journal': ['suivi obtenu à la tentative 3']}
```

Limitez `retry_on` aux erreurs **passagères**. Réessayer une erreur de programmation (`KeyError`, `TypeError`) ou un refus définitif ne fait que retarder l'échec et multiplier les coûts. Les petites valeurs d'attente ci-dessus servent à l'exemple ; en production, on attend plutôt de l'ordre de la seconde, en augmentant à chaque échec.

## L'historique d'un thread

`get_state_history(config)` parcourt tous les points de contrôle d'un thread, **du plus récent au plus ancien**. Chaque instantané indique l'étape, la source et les nœuds qui restaient à exécuter.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Remboursement(TypedDict):
    montant: float
    taux: float
    rembourse: float

constructeur = StateGraph(Remboursement)
constructeur.add_node("fixer_taux", lambda etat: {"taux": 0.5})
constructeur.add_node("calculer", lambda etat: {"rembourse": etat["montant"] * etat["taux"]})
constructeur.add_edge(START, "fixer_taux")
constructeur.add_edge("fixer_taux", "calculer")
constructeur.add_edge("calculer", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "rb-1"}}
app.invoke({"montant": 80.0, "taux": 0.0, "rembourse": 0.0}, config)

for instantane in app.get_state_history(config):
    print(instantane.metadata["step"], f"{instantane.metadata['source']:<6}", instantane.next, instantane.values)
```

```text
2 loop   () {'montant': 80.0, 'taux': 0.5, 'rembourse': 40.0}
1 loop   ('calculer',) {'montant': 80.0, 'taux': 0.5, 'rembourse': 0.0}
0 loop   ('fixer_taux',) {'montant': 80.0, 'taux': 0.0, 'rembourse': 0.0}
-1 input  ('__start__',) {}
```

## Revenir en arrière : rejouer et bifurquer

L'historique permet le **retour en arrière** (*time travel*), précieux pour déboguer un agent ou corriger une décision :

- **rejouer** : `app.invoke(None, instantane.config)` relance l'exécution **à partir** d'un point de contrôle passé ; les nœuds suivants sont réexécutés ;
- **bifurquer** (*fork*) : `app.update_state(instantane.config, valeurs)` crée un **nouveau** point de contrôle à partir de l'ancien, avec des valeurs modifiées, et renvoie sa configuration ; on reprend ensuite depuis celle-ci.

L'historique n'est jamais réécrit : une bifurcation ajoute une branche, l'ancienne exécution reste consultable.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Remboursement(TypedDict):
    montant: float
    taux: float
    rembourse: float

constructeur = StateGraph(Remboursement)
constructeur.add_node("fixer_taux", lambda etat: {"taux": 0.5})
constructeur.add_node("calculer", lambda etat: {"rembourse": etat["montant"] * etat["taux"]})
constructeur.add_edge(START, "fixer_taux")
constructeur.add_edge("fixer_taux", "calculer")
constructeur.add_edge("calculer", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "rb-1"}}
print("Initial  :", app.invoke({"montant": 80.0, "taux": 0.0, "rembourse": 0.0}, config))

# Retrouver le point de contrôle situé juste avant « calculer »
avant_calcul = next(s for s in app.get_state_history(config) if s.next == ("calculer",))

print("Rejoué   :", app.invoke(None, avant_calcul.config))

# Le taux de 50 % était une erreur : on bifurque avec un taux de 100 %
nouvelle_config = app.update_state(avant_calcul.config, {"taux": 1.0})
print("Bifurqué :", app.invoke(None, nouvelle_config))
print("État courant du thread :", app.get_state(config).values)
print("Points de contrôle :", len(list(app.get_state_history(config))))
```

```text
Initial  : {'montant': 80.0, 'taux': 0.5, 'rembourse': 40.0}
Rejoué   : {'montant': 80.0, 'taux': 0.5, 'rembourse': 40.0}
Bifurqué : {'montant': 80.0, 'taux': 1.0, 'rembourse': 80.0}
État courant du thread : {'montant': 80.0, 'taux': 1.0, 'rembourse': 80.0}
Points de contrôle : 8
```

Trois remarques :

- on a retrouvé le point de contrôle par son contenu (`next == ("calculer",)`), jamais par un identifiant écrit en dur ;
- `update_state` applique les valeurs **comme une mise à jour de nœud**, donc en passant par les réducteurs. Le paramètre `as_node` permet de préciser au nom de quel nœud la mise à jour est faite, ce qui détermine la suite de l'exécution ;
- l'état courant du thread est celui de la **dernière** exécution (la bifurcation) ; l'exécution initiale et le rejeu restent dans l'historique.

> Rejouer réexécute réellement les nœuds : un nœud qui appelle un vrai modèle produira peut-être une réponse différente, et un nœud qui envoie un courriel l'enverra de nouveau. Le retour en arrière est un outil de débogage et de correction, à manier avec les mêmes précautions que la reprise.

## À retenir

- Après une exception, l'état reste sauvegardé jusqu'à la dernière super-étape réussie ; `get_state(config).tasks` montre l'erreur.
- `invoke(None, config)` **reprend** sans ajouter d'entrée ; seul le nœud en échec (et la suite) est réexécuté.
- Les écritures des branches parallèles réussies sont conservées ; seule la branche en échec est rejouée.
- `RetryPolicy` (par nœud) réessaie automatiquement les erreurs passagères ; limitez `retry_on`.
- `get_state_history` liste les points de contrôle ; `invoke(None, ancien.config)` rejoue, `update_state(ancien.config, ...)` bifurque.
- Effets extérieurs : idempotents ou isolés, car reprise et rejeu réexécutent les nœuds.

## Exercices

### Exercice 1 — Reprendre deux fois

Un graphe enchaîne trois nœuds `a → b → c`. `b` échoue au premier essai, `c` échoue au premier essai. Écrivez le programme qui reprend jusqu'à la fin et affiche combien de fois chaque nœud a été exécuté.

```solution-python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Etat(TypedDict):
    journal: Annotated[list[str], operator.add]

executions = {"a": 0, "b": 0, "c": 0}

def fabrique(nom, echecs):
    def noeud(etat: Etat) -> dict:
        executions[nom] += 1
        if executions[nom] <= echecs:
            raise RuntimeError(f"{nom} en panne")
        return {"journal": [nom]}
    return noeud

constructeur = StateGraph(Etat)
for nom, echecs in [("a", 0), ("b", 1), ("c", 1)]:
    constructeur.add_node(nom, fabrique(nom, echecs))
constructeur.add_edge(START, "a")
constructeur.add_edge("a", "b")
constructeur.add_edge("b", "c")
constructeur.add_edge("c", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "x"}}

entree = {"journal": []}
while True:
    try:
        resultat = app.invoke(entree, config)
        break
    except RuntimeError as erreur:
        print("échec :", erreur)
        entree = None                    # les fois suivantes : reprendre
print(resultat["journal"], executions)
```

```text
échec : b en panne
échec : c en panne
['a', 'b', 'c'] {'a': 1, 'b': 2, 'c': 2}
```

### Exercice 2 — Corriger une décision passée

Dans le graphe de remboursement de la leçon, le montant saisi était faux : 120 € au lieu de 80 €. Bifurquez depuis le point de contrôle situé juste avant `fixer_taux` en corrigeant le montant, et affichez le nouveau résultat.

```solution-python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Remboursement(TypedDict):
    montant: float
    taux: float
    rembourse: float

constructeur = StateGraph(Remboursement)
constructeur.add_node("fixer_taux", lambda etat: {"taux": 0.5})
constructeur.add_node("calculer", lambda etat: {"rembourse": etat["montant"] * etat["taux"]})
constructeur.add_edge(START, "fixer_taux")
constructeur.add_edge("fixer_taux", "calculer")
constructeur.add_edge("calculer", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "rb-2"}}
app.invoke({"montant": 80.0, "taux": 0.0, "rembourse": 0.0}, config)

avant_taux = next(s for s in app.get_state_history(config) if s.next == ("fixer_taux",))
corrige = app.update_state(avant_taux.config, {"montant": 120.0})
print(app.invoke(None, corrige))
```

```text
{'montant': 120.0, 'taux': 0.5, 'rembourse': 60.0}
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Humain, streaming et multi-agents
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi un humain dans la boucle ?

Certaines décisions ne doivent pas être prises par un modèle seul : accorder un remboursement important, envoyer un message à tous les clients, supprimer un compte. D'autres fois, l'agent a simplement besoin d'une information que seul l'utilisateur possède. Dans les deux cas, le graphe doit **s'arrêter**, présenter quelque chose à un humain, **attendre** (quelques secondes ou plusieurs jours), puis **reprendre** avec sa réponse.

LangGraph rend cela possible grâce aux points de contrôle : pendant l'attente, rien ne tourne ; l'état est sauvegardé dans le thread. Les trois usages typiques :

| Usage | L'humain… | Exemple |
|---|---|---|
| **Approuver ou refuser** | valide une action avant son exécution | remboursement de 300 € |
| **Corriger** | modifie une proposition de l'agent | brouillon de réponse au client |
| **Compléter** | fournit une information manquante | numéro de commande |

## interrupt et Command(resume=...)

Dans un nœud, la fonction `interrupt(valeur)` **suspend** le graphe. La valeur (un texte, un dictionnaire…) est transmise à l'appelant : c'est ce que votre interface montrera à l'humain. Le résultat de `invoke` contient alors une clé spéciale `"__interrupt__"`, une liste d'objets `Interrupt` dont l'attribut `value` porte cette valeur.

Pour reprendre, on rappelle le graphe sur le **même thread** avec `Command(resume=reponse)`. L'appel à `interrupt` renvoie alors `reponse` dans le nœud, qui continue normalement. Un checkpointer et un `thread_id` sont indispensables : sans eux, il n'y a rien à reprendre.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

class Remboursement(TypedDict):
    client: str
    montant: float
    statut: str

def demander_accord(etat: Remboursement) -> dict:
    decision = interrupt({"question": "Accorder ce remboursement ?",
                          "client": etat["client"], "montant": etat["montant"]})
    return {"statut": "accordé" if decision == "oui" else "refusé"}

def notifier(etat: Remboursement) -> dict:
    print(f"  (message envoyé à {etat['client']} : remboursement {etat['statut']})")
    return {}

constructeur = StateGraph(Remboursement)
constructeur.add_node(demander_accord)
constructeur.add_node(notifier)
constructeur.add_edge(START, "demander_accord")
constructeur.add_edge("demander_accord", "notifier")
constructeur.add_edge("notifier", END)
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "rb-300"}}

resultat = app.invoke({"client": "Emma", "montant": 300.0, "statut": "en attente"}, config)
print("Pour le responsable :", resultat["__interrupt__"][0].value)
print("En attente de :", app.get_state(config).next)

resultat = app.invoke(Command(resume="oui"), config)     # plus tard, la décision arrive
print("Final :", resultat)
```

```text
Pour le responsable : {'question': 'Accorder ce remboursement ?', 'client': 'Emma', 'montant': 300.0}
En attente de : ('demander_accord',)
  (message envoyé à Emma : remboursement accordé)
Final : {'client': 'Emma', 'montant': 300.0, 'statut': 'accordé'}
```

Entre les deux appels, le programme pourrait s'arrêter, le responsable répondre le lendemain depuis une autre machine : tant que le checkpointer est durable (leçon 5.2) et que l'on retrouve le `thread_id`, la reprise fonctionne.

## Le piège : le nœud recommence depuis le début

À la reprise, LangGraph ne reprend pas « au milieu » de la fonction : il **réexécute le nœud depuis sa première ligne**, et cette fois `interrupt` renvoie immédiatement la valeur de reprise. Tout ce qui précède l'appel à `interrupt` s'exécute donc **deux fois**.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

class Etat(TypedDict):
    statut: str

def noeud(etat: Etat) -> dict:
    print("  avant interrupt : exécuté")
    reponse = interrupt("Valider ?")
    print("  après interrupt : reçu", repr(reponse))
    return {"statut": reponse}

constructeur = StateGraph(Etat)
constructeur.add_node(noeud)
constructeur.add_edge(START, "noeud")
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "t"}}
print("Premier appel")
app.invoke({"statut": ""}, config)
print("Reprise")
print(app.invoke(Command(resume="validé"), config))
```

```text
Premier appel
  avant interrupt : exécuté
Reprise
  avant interrupt : exécuté
  après interrupt : reçu 'validé'
{'statut': 'validé'}
```

Conséquences pratiques :

- ne placez **pas d'effet extérieur** (paiement, courriel, écriture en base) avant `interrupt` dans le même nœud ; mettez-le dans un nœud **suivant** ;
- les calculs coûteux avant `interrupt` (un appel au modèle) seront refaits : placez-les dans un nœud **précédent**, dont le résultat est sauvegardé dans l'état ;
- n'entourez pas `interrupt` d'un `try/except Exception` : en interne, `interrupt` suspend le graphe en levant une exception spéciale (`GraphInterrupt`). Si vous l'attrapez, l'interruption n'a pas lieu.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

class Etat(TypedDict):
    statut: str

def noeud_fautif(etat: Etat) -> dict:
    try:
        reponse = interrupt("Valider ?")
    except Exception as erreur:                    # attrape aussi l'interruption !
        print("  exception avalée :", type(erreur).__name__)
        reponse = "valeur par défaut"
    return {"statut": reponse}

constructeur = StateGraph(Etat)
constructeur.add_node(noeud_fautif)
constructeur.add_edge(START, "noeud_fautif")
app = constructeur.compile(checkpointer=InMemorySaver())
print(app.invoke({"statut": ""}, {"configurable": {"thread_id": "t"}}))
```

```text
  exception avalée : GraphInterrupt
{'statut': 'valeur par défaut'}
```

Le graphe ne s'est pas arrêté : le statut a pris la valeur par défaut sans qu'aucun humain ne soit consulté. C'est exactement le genre de bogue silencieux qu'un test doit attraper.

## Approuver, refuser ou corriger

La valeur de reprise peut être un dictionnaire, ce qui permet plusieurs types de réponses. Combinée à `Command(goto=...)` (leçon 2.1), elle oriente le graphe selon la décision :

```python
from typing import Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

class Reponse(TypedDict):
    brouillon: str
    envoye: str

def rediger(etat: Reponse) -> dict:
    return {"brouillon": "Bonjour, votre colis arrive jeudi."}

def relire(etat: Reponse) -> Command[Literal["envoyer", "__end__"]]:
    decision = interrupt({"brouillon": etat["brouillon"]})
    if decision["action"] == "approuver":
        return Command(goto="envoyer")
    if decision["action"] == "corriger":
        return Command(update={"brouillon": decision["texte"]}, goto="envoyer")
    return Command(goto=END)                                   # refus : rien n'est envoyé

def envoyer(etat: Reponse) -> dict:
    return {"envoye": etat["brouillon"]}

constructeur = StateGraph(Reponse)
constructeur.add_node(rediger)
constructeur.add_node(relire)
constructeur.add_node(envoyer)
constructeur.add_edge(START, "rediger")
constructeur.add_edge("rediger", "relire")
constructeur.add_edge("envoyer", END)
app = constructeur.compile(checkpointer=InMemorySaver())

decisions = [{"action": "approuver"},
             {"action": "corriger", "texte": "Bonjour Emma, votre colis CMD-1042 arrive jeudi."},
             {"action": "refuser"}]
for numero, decision in enumerate(decisions, start=1):
    config = {"configurable": {"thread_id": f"rep-{numero}"}}
    app.invoke({"brouillon": "", "envoye": ""}, config)
    final = app.invoke(Command(resume=decision), config)
    print(f"{decision['action']:<10} -> envoyé : {final['envoye'] or '(rien)'}")
```

```text
approuver  -> envoyé : Bonjour, votre colis arrive jeudi.
corriger   -> envoyé : Bonjour Emma, votre colis CMD-1042 arrive jeudi.
refuser    -> envoyé : (rien)
```

> Validez la valeur de reprise comme n'importe quelle saisie : action inconnue, texte vide, montant négatif. Elle vient d'une interface, donc potentiellement d'un utilisateur malveillant ou d'une erreur de manipulation.

## Redemander jusqu'à obtenir une réponse valide

Un nœud peut appeler `interrupt` **plusieurs fois** ; à la reprise, les réponses sont associées aux appels **dans l'ordre**. On peut ainsi redemander une information tant qu'elle est invalide :

```python
import re
from typing import TypedDict
from langgraph.graph import StateGraph, START
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

class Etat(TypedDict):
    commande: str

def demander_commande(etat: Etat) -> dict:
    question = "Quel est votre numéro de commande ?"
    while True:
        reponse = interrupt(question)
        if re.fullmatch(r"CMD-\d+", reponse.strip()):
            return {"commande": reponse.strip()}
        question = f"« {reponse} » n'est pas un numéro valide (format CMD-1234). Réessayez :"

constructeur = StateGraph(Etat)
constructeur.add_node(demander_commande)
constructeur.add_edge(START, "demander_commande")
app = constructeur.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "c1"}}

resultat = app.invoke({"commande": ""}, config)
for saisie in ["je sais plus", "1042", "CMD-1042"]:
    print("Question :", resultat["__interrupt__"][0].value)
    print("Saisie   :", saisie)
    resultat = app.invoke(Command(resume=saisie), config)
print("Résultat :", resultat)
```

```text
Question : Quel est votre numéro de commande ?
Saisie   : je sais plus
Question : « je sais plus » n'est pas un numéro valide (format CMD-1234). Réessayez :
Saisie   : 1042
Question : « 1042 » n'est pas un numéro valide (format CMD-1234). Réessayez :
Saisie   : CMD-1042
Résultat : {'commande': 'CMD-1042'}
```

Comme le nœud est réexécuté à chaque reprise, la boucle `while` « rejoue » les réponses déjà données avant d'atteindre le nouvel `interrupt`. C'est pourquoi l'**ordre** des appels doit être stable : n'appelez pas `interrupt` de façon conditionnelle à une valeur qui change d'une exécution à l'autre (un horaire, un tirage aléatoire).

## Les points d'arrêt statiques

Pour **déboguer**, on peut aussi arrêter le graphe avant ou après certains nœuds sans modifier leur code, avec `compile(interrupt_before=[...])` ou `interrupt_after=[...]`. On inspecte l'état, on le corrige éventuellement avec `update_state`, puis on continue avec `invoke(None, config)`.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Paiement(TypedDict):
    montant: float
    statut: str

constructeur = StateGraph(Paiement)
constructeur.add_node("calculer", lambda etat: {"montant": 1500.0})       # erreur : un zéro de trop
constructeur.add_node("payer", lambda etat: {"statut": f"payé {etat['montant']} €"})
constructeur.add_edge(START, "calculer")
constructeur.add_edge("calculer", "payer")
constructeur.add_edge("payer", END)
app = constructeur.compile(checkpointer=InMemorySaver(), interrupt_before=["payer"])
config = {"configurable": {"thread_id": "pay-1"}}

print(app.invoke({"montant": 0.0, "statut": ""}, config))
print("Arrêté avant :", app.get_state(config).next)
app.update_state(config, {"montant": 150.0})                 # correction manuelle
print(app.invoke(None, config))
```

```text
{'montant': 1500.0, 'statut': ''}
Arrêté avant : ('payer',)
{'montant': 150.0, 'statut': 'payé 150.0 €'}
```

Pour une validation **métier**, préférez `interrupt` dans le nœud : la question posée, les données présentées et la façon d'interpréter la réponse font alors partie du code, et sont testées avec lui.

## À retenir

- `interrupt(valeur)` suspend le graphe ; `invoke` renvoie `"__interrupt__"` avec la valeur à montrer à l'humain.
- On reprend sur le même thread avec `invoke(Command(resume=reponse), config)` : `interrupt` renvoie alors `reponse`.
- Le nœud est **réexécuté depuis le début** : pas d'effet extérieur avant `interrupt`, pas de `try/except Exception` autour.
- Une valeur de reprise structurée (approuver, corriger, refuser) se combine avec `Command(goto=...)` ; validez-la.
- Plusieurs `interrupt` dans un nœud sont associés aux réponses dans l'ordre ; `interrupt_before`/`interrupt_after` servent au débogage.

## Exercices

### Exercice 1 — Seuil de validation

Écrivez un graphe de remboursement qui accorde automatiquement les montants inférieurs ou égaux à 100 € et demande l'accord d'un humain au-delà. Testez 40 € (aucune interruption) et 250 € (interruption, puis reprise avec « non »).

```solution-python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

class Remboursement(TypedDict):
    montant: float
    statut: str

def decider(etat: Remboursement) -> dict:
    if etat["montant"] <= 100:
        return {"statut": "accordé automatiquement"}
    decision = interrupt(f"Accorder {etat['montant']} € ?")
    return {"statut": "accordé par un responsable" if decision == "oui" else "refusé par un responsable"}

constructeur = StateGraph(Remboursement)
constructeur.add_node(decider)
constructeur.add_edge(START, "decider")
constructeur.add_edge("decider", END)
app = constructeur.compile(checkpointer=InMemorySaver())

for montant in (40.0, 250.0):
    config = {"configurable": {"thread_id": f"rb-{montant}"}}
    resultat = app.invoke({"montant": montant, "statut": ""}, config)
    if "__interrupt__" in resultat:
        print("Question :", resultat["__interrupt__"][0].value)
        resultat = app.invoke(Command(resume="non"), config)
    print(montant, "->", resultat["statut"])
```

```text
40.0 -> accordé automatiquement
Question : Accorder 250.0 € ?
250.0 -> refusé par un responsable
```

### Exercice 2 — Trouver le bogue

Ce nœud envoie parfois deux courriels au client pour un seul remboursement. Expliquez pourquoi et proposez une correction.

```python
def valider_et_prevenir(etat):
    envoyer_courriel(etat["client"], "Votre demande est en cours d'examen.")
    decision = interrupt("Accorder le remboursement ?")
    return {"statut": decision}
```

```solution-text
À la reprise, le nœud est réexécuté depuis sa première ligne : envoyer_courriel est donc appelé une
première fois avant l'interruption, puis une seconde fois lors de la reprise.
Correction : déplacer l'envoi dans un nœud séparé placé AVANT le nœud de validation (son exécution
est sauvegardée et ne sera pas rejouée), ou après la validation si le courriel dépend de la décision.
Le nœud de validation ne contient plus que interrupt et le traitement de la réponse.
```
"""

M4_L2 = r"""
## Pourquoi diffuser l'exécution ?

Un agent peut mettre plusieurs secondes, voire minutes, à terminer : appels au modèle, outils, boucles. Attendre la fin de `invoke` sans rien afficher donne à l'utilisateur l'impression que l'application est bloquée. La **diffusion en continu** (*streaming*) permet de montrer la progression : l'étape en cours, les résultats intermédiaires, et la réponse du modèle **jeton par jeton**.

`stream` (et sa version asynchrone `astream`) accepte un paramètre `stream_mode` qui choisit **ce qui est diffusé** :

| Mode | Ce qui est produit | Usage |
|---|---|---|
| `"values"` | l'état complet après chaque super-étape | afficher l'état courant |
| `"updates"` (défaut) | `{nœud: mise_à_jour}` après chaque nœud | journal des étapes |
| `"custom"` | les données que vos nœuds émettent eux-mêmes | progression détaillée |
| `"messages"` | les morceaux de texte produits par les modèles de chat, avec des métadonnées | réponse jeton par jeton |
| `"debug"`, `"checkpoints"`, `"tasks"` | des informations détaillées sur l'exécution | débogage |

Les modes `"values"` et `"updates"` ont été vus à la leçon 1.2. Cette leçon présente les autres et leur combinaison.

## Émettre ses propres événements : le mode custom

Dans un nœud, `get_stream_writer()` (module `langgraph.config`) renvoie une fonction qui émet une donnée quelconque vers le flux `"custom"`. C'est idéal pour signaler la progression d'un traitement long à l'intérieur d'un même nœud.

```python
from typing import TypedDict
from langgraph.config import get_stream_writer
from langgraph.graph import StateGraph, START, END

class Analyse(TypedDict):
    tickets: list[str]
    urgents: int

def analyser(etat: Analyse) -> dict:
    ecrire = get_stream_writer()
    urgents = 0
    for numero, ticket in enumerate(etat["tickets"], start=1):
        urgents += "urgent" in ticket.lower()
        ecrire({"progression": f"{numero}/{len(etat['tickets'])}"})
    return {"urgents": urgents}

constructeur = StateGraph(Analyse)
constructeur.add_node(analyser)
constructeur.add_edge(START, "analyser")
constructeur.add_edge("analyser", END)
app = constructeur.compile()

entree = {"tickets": ["URGENT colis perdu", "facture", "urgent : erreur de paiement"], "urgents": 0}
for donnee in app.stream(entree, stream_mode="custom"):
    print(donnee)
```

```text
{'progression': '1/3'}
{'progression': '2/3'}
{'progression': '3/3'}
```

## Plusieurs modes à la fois

Si `stream_mode` est une **liste**, chaque élément produit est un couple `(mode, donnée)`. On peut ainsi suivre à la fois les étapes et la progression interne.

```python
from typing import TypedDict
from langgraph.config import get_stream_writer
from langgraph.graph import StateGraph, START, END

class Ticket(TypedDict):
    texte: str
    categorie: str
    reponse: str

def classer(etat: Ticket) -> dict:
    get_stream_writer()({"info": "classement par mots-clés"})
    return {"categorie": "livraison" if "colis" in etat["texte"] else "autre"}

def rediger(etat: Ticket) -> dict:
    get_stream_writer()({"info": f"rédaction pour la catégorie {etat['categorie']}"})
    return {"reponse": "Voici le suivi de votre colis."}

constructeur = StateGraph(Ticket)
constructeur.add_node(classer)
constructeur.add_node(rediger)
constructeur.add_edge(START, "classer")
constructeur.add_edge("classer", "rediger")
constructeur.add_edge("rediger", END)
app = constructeur.compile()

for mode, donnee in app.stream({"texte": "Où est mon colis ?", "categorie": "", "reponse": ""},
                               stream_mode=["updates", "custom"]):
    print(f"{mode:<8}", donnee)
```

```text
custom   {'info': 'classement par mots-clés'}
updates  {'classer': {'categorie': 'livraison'}}
custom   {'info': 'rédaction pour la catégorie livraison'}
updates  {'rediger': {'reponse': 'Voici le suivi de votre colis.'}}
```

## La réponse du modèle jeton par jeton : le mode messages

Le mode `"messages"` diffuse les morceaux (*chunks*) de texte au fur et à mesure que les modèles de chat les produisent, **même si le nœud appelle `invoke`** : LangGraph intercepte la génération. Chaque élément est un couple `(morceau, métadonnées)` ; les métadonnées indiquent notamment le nœud d'origine (`langgraph_node`), ce qui permet de n'afficher que la réponse finale et pas les étapes internes.

Le double de test `GenericFakeChatModel` découpe son texte aux espaces pour imiter cette diffusion ; un vrai modèle découpe en jetons (formation LLM).

```python
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langgraph.graph import MessagesState, StateGraph, START, END

modele = GenericFakeChatModel(messages=iter([AIMessage("Votre colis arrive jeudi.")]))

def agent(etat: MessagesState) -> dict:
    return {"messages": [modele.invoke(etat["messages"])]}

constructeur = StateGraph(MessagesState)
constructeur.add_node(agent)
constructeur.add_edge(START, "agent")
constructeur.add_edge("agent", END)
app = constructeur.compile()

for morceau, meta in app.stream({"messages": [("user", "Où est mon colis ?")]}, stream_mode="messages"):
    print(f"{meta['langgraph_node']} | {morceau.content!r}")
```

```text
agent | 'Votre'
agent | ' '
agent | 'colis'
agent | ' '
agent | 'arrive'
agent | ' '
agent | 'jeudi.'
```

Dans une interface web, chaque morceau est envoyé au navigateur dès sa réception, par exemple par *Server-Sent Events* ou WebSocket ; l'utilisateur voit la réponse s'écrire.

## La version asynchrone

Les serveurs web modernes sont souvent asynchrones. Les nœuds peuvent être des fonctions `async def`, et l'on parcourt le flux avec `async for` sur `astream`. Le fonctionnement est identique.

```python
import asyncio
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Etat(TypedDict):
    texte: str

async def nettoyer(etat: Etat) -> dict:
    await asyncio.sleep(0)                 # ici : un appel réseau asynchrone, par exemple
    return {"texte": etat["texte"].strip()}

async def majuscules(etat: Etat) -> dict:
    return {"texte": etat["texte"].upper()}

constructeur = StateGraph(Etat)
constructeur.add_node(nettoyer)
constructeur.add_node(majuscules)
constructeur.add_edge(START, "nettoyer")
constructeur.add_edge("nettoyer", "majuscules")
constructeur.add_edge("majuscules", END)
app = constructeur.compile()

async def principal():
    async for etape in app.astream({"texte": "  colis livré  "}):
        print(etape)
    print(await app.ainvoke({"texte": " ok "}))

asyncio.run(principal())
```

```text
{'nettoyer': {'texte': 'colis livré'}}
{'majuscules': {'texte': 'COLIS LIVRÉ'}}
{'texte': 'OK'}
```

## Un autre format : version="v2"

Dans la version utilisée, `stream` accepte aussi un paramètre `version="v2"` : chaque élément devient alors un dictionnaire uniforme avec les clés `type` (le mode), `ns` (l'espace de noms, utile avec les sous-graphes) et `data` ; les éléments du mode `"values"` portent en plus une clé `interrupts`, qui liste les interruptions en cours. Ce format évite de deviner la forme des éléments selon les options choisies. Comme cette partie de l'API évolue, vérifiez la documentation de votre version avant d'en dépendre.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class Etat(TypedDict):
    n: int

constructeur = StateGraph(Etat)
constructeur.add_node("doubler", lambda etat: {"n": etat["n"] * 2})
constructeur.add_edge(START, "doubler")
constructeur.add_edge("doubler", END)
app = constructeur.compile()
for element in app.stream({"n": 21}, stream_mode=["updates", "values"], version="v2"):
    print(element)
```

```text
{'type': 'values', 'ns': (), 'data': {'n': 21}, 'interrupts': ()}
{'type': 'updates', 'ns': (), 'data': {'doubler': {'n': 42}}}
{'type': 'values', 'ns': (), 'data': {'n': 42}, 'interrupts': ()}
```

## Streaming et ordre des événements

Quand plusieurs nœuds s'exécutent **en parallèle** (module 5), l'ordre dans lequel leurs mises à jour apparaissent dans le flux peut varier d'une exécution à l'autre : il dépend de l'ordre dans lequel ils se terminent. Ne testez donc pas un graphe parallèle en comparant la séquence exacte des événements diffusés ; comparez l'état final, ou l'**ensemble** des nœuds exécutés.

## À retenir

- `stream_mode` choisit ce qui est diffusé : `"values"`, `"updates"` (défaut), `"custom"`, `"messages"`, `"debug"`…
- `get_stream_writer()` émet des données personnalisées depuis un nœud (mode `"custom"`).
- Une liste de modes produit des couples `(mode, donnée)`.
- Le mode `"messages"` diffuse la réponse des modèles morceau par morceau, avec le nœud d'origine dans les métadonnées.
- `astream` et `ainvoke` pour les nœuds asynchrones ; `version="v2"` donne un format uniforme `{type, ns, data}`.
- L'ordre des événements de nœuds parallèles n'est pas garanti.

## Exercices

### Exercice 1 — Une barre de progression

Écrivez un nœud qui « traite » une liste de 4 commandes et émet, pour chacune, un pourcentage d'avancement entier (25, 50, 75, 100) dans le flux `"custom"`. Affichez une ligne `Avancement : n %` par événement, puis l'état final avec le mode `"values"` (dernier élément seulement).

```solution-python
from typing import TypedDict
from langgraph.config import get_stream_writer
from langgraph.graph import StateGraph, START, END

class Lot(TypedDict):
    commandes: list[str]
    traitees: int

def traiter(etat: Lot) -> dict:
    ecrire = get_stream_writer()
    total = len(etat["commandes"])
    for i, _commande in enumerate(etat["commandes"], start=1):
        ecrire(i * 100 // total)
    return {"traitees": total}

constructeur = StateGraph(Lot)
constructeur.add_node(traiter)
constructeur.add_edge(START, "traiter")
constructeur.add_edge("traiter", END)
app = constructeur.compile()

dernier = None
for mode, donnee in app.stream({"commandes": ["CMD-1", "CMD-2", "CMD-3", "CMD-4"], "traitees": 0},
                               stream_mode=["custom", "values"]):
    if mode == "custom":
        print(f"Avancement : {donnee} %")
    else:
        dernier = donnee
print(dernier)
```

```text
Avancement : 25 %
Avancement : 50 %
Avancement : 75 %
Avancement : 100 %
{'commandes': ['CMD-1', 'CMD-2', 'CMD-3', 'CMD-4'], 'traitees': 4}
```

### Exercice 2 — Choisir le mode

Quel mode choisir pour : (a) afficher la réponse du modèle au fur et à mesure dans une fenêtre de discussion ; (b) écrire dans un journal le nom de chaque nœud exécuté et ce qu'il a modifié ; (c) afficher « 3 documents sur 10 analysés » pendant un long nœud ; (d) afficher en permanence l'état complet dans un outil de débogage ?

```solution-text
(a) "messages" : morceaux de texte du modèle, filtrés sur le nœud qui produit la réponse finale.
(b) "updates" : {nœud: mise_à_jour} après chaque nœud.
(c) "custom" : le nœud émet sa progression avec get_stream_writer().
(d) "values" : l'état complet après chaque super-étape (ou "debug" pour encore plus de détails).
```
"""

M4_L3 = r"""
## Pourquoi plusieurs agents ?

Un **agent**, dans cette formation, est un modèle de langage qui choisit lui-même ses actions (répondre, appeler un outil, passer la main) dans une boucle. Quand une application grossit, un agent unique doit connaître trop d'outils et suivre un prompt trop long : ses choix deviennent moins fiables. On le découpe alors en **agents spécialisés** : un agent facturation avec ses outils comptables, un agent livraison avec l'outil du transporteur, etc.

Les avantages : des prompts plus courts, des listes d'outils réduites (donc moins d'erreurs et moins de risques), des agents testables séparément. Les inconvénients : plus d'appels au modèle (coût, latence) et un problème nouveau, la **coordination**. Ne découpez que lorsque l'agent unique montre ses limites.

## Trois architectures

| Architecture | Principe | Contrôle |
|---|---|---|
| **Superviseur** | un agent central choisit, à chaque tour, quel agent travaille | centralisé, facile à suivre |
| **Réseau (transferts)** | chaque agent peut passer la main directement à un autre | souple, plus difficile à borner |
| **Hiérarchique** | des superviseurs d'équipes, eux-mêmes supervisés | pour les grands systèmes |

Dans LangGraph, ces architectures s'expriment avec ce que vous connaissez déjà : des nœuds (ou sous-graphes) pour les agents, et `Command(goto=...)` pour passer la main.

## Un superviseur

Le superviseur ci-dessous est une fonction à règles (en production, ce serait un modèle à qui l'on demande une sortie structurée « quel agent appeler ensuite ? »). Les agents sont des fonctions déterministes qui jouent le rôle d'agents spécialisés. Chaque agent rend la main au superviseur, qui décide de la suite, jusqu'à ce que tout soit traité. Une limite de tours empêche les boucles infinies.

```python
import operator
from typing import Annotated, Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class Equipe(TypedDict):
    demande: str
    a_traiter: list[str]
    resultats: Annotated[list[str], operator.add]
    tours: int

AGENTS = ("facturation", "livraison")

def superviseur(etat: Equipe) -> Command[Literal["facturation", "livraison", "__end__"]]:
    if etat["tours"] == 0:                                      # premier passage : analyser la demande
        texte = etat["demande"].lower()
        a_traiter = [a for a, mot in (("facturation", "facture"), ("livraison", "colis")) if mot in texte]
    else:
        a_traiter = etat["a_traiter"]
    if not a_traiter or etat["tours"] >= 5:                     # tout est traité, ou garde-fou
        return Command(goto=END)
    suivant, *reste = a_traiter
    return Command(update={"a_traiter": reste, "tours": etat["tours"] + 1}, goto=suivant)

def facturation(etat: Equipe) -> Command[Literal["superviseur"]]:
    return Command(update={"resultats": ["facturation : avoir de 12 € émis"]}, goto="superviseur")

def livraison(etat: Equipe) -> Command[Literal["superviseur"]]:
    return Command(update={"resultats": ["livraison : colis relancé chez le transporteur"]}, goto="superviseur")

constructeur = StateGraph(Equipe)
constructeur.add_node(superviseur)
constructeur.add_node(facturation)
constructeur.add_node(livraison)
constructeur.add_edge(START, "superviseur")
app = constructeur.compile()

etat = app.invoke({"demande": "Facture fausse et colis en retard", "a_traiter": [], "resultats": [], "tours": 0})
print(etat["resultats"], "| tours :", etat["tours"])
for etape in app.stream({"demande": "Mon colis est perdu", "a_traiter": [], "resultats": [], "tours": 0}):
    print(list(etape))
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
['facturation : avoir de 12 € émis', 'livraison : colis relancé chez le transporteur'] | tours : 2
['superviseur']
['livraison']
['superviseur']
graph TD;
    __start__ --> superviseur;
    facturation -.-> superviseur;
    livraison -.-> superviseur;
    superviseur -.-> __end__;
    superviseur -.-> facturation;
    superviseur -.-> livraison;

```

Il n'y a **aucune arête** entre les agents dans le code : tout le routage passe par `Command`, et les annotations `Command[Literal[...]]` suffisent à LangGraph pour dessiner le graphe.

## Des transferts directs entre agents

Dans une architecture en réseau, un agent qui s'aperçoit que la demande ne relève pas de lui la **transfère** (*handoff*) directement au bon collègue, avec une note. Le risque est le « ping-pong » : deux agents qui se renvoient la demande. On le borne par un compteur de transferts dans l'état.

```python
import operator
from typing import Annotated, Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

MAX_TRANSFERTS = 3

class Conversation(TypedDict):
    demande: str
    reponse: str
    transferts: int
    trace: Annotated[list[str], operator.add]

def transferer(vers: str, etat: Conversation, note: str) -> Command:
    if etat["transferts"] >= MAX_TRANSFERTS:
        return Command(update={"trace": ["trop de transferts : conseiller humain"]}, goto="humain")
    return Command(update={"transferts": etat["transferts"] + 1, "trace": [note]}, goto=vers)

def accueil(etat: Conversation) -> Command[Literal["facturation", "technique", "__end__"]]:
    texte = etat["demande"].lower()
    if "facture" in texte:
        return transferer("facturation", etat, "accueil → facturation")
    if "connexion" in texte:
        return transferer("technique", etat, "accueil → technique")
    return Command(update={"reponse": "Bonjour ! Que puis-je faire pour vous ?"}, goto=END)

def facturation(etat: Conversation) -> Command[Literal["technique", "humain", "__end__"]]:
    if "connexion" in etat["demande"].lower():          # la facture est inaccessible : problème technique
        return transferer("technique", etat, "facturation → technique (accès au compte)")
    return Command(update={"reponse": "Votre facture corrigée est disponible."}, goto=END)

def technique(etat: Conversation) -> Command[Literal["__end__"]]:
    return Command(update={"reponse": "Votre accès est rétabli ; vous pouvez télécharger la facture."}, goto=END)

def humain(etat: Conversation) -> dict:
    return {"reponse": "Un conseiller reprend votre demande."}

constructeur = StateGraph(Conversation)
for agent in (accueil, facturation, technique, humain):
    constructeur.add_node(agent)
constructeur.add_edge(START, "accueil")
constructeur.add_edge("humain", END)
app = constructeur.compile()

for demande in ["Ma facture est fausse", "Facture inaccessible, problème de connexion"]:
    etat = app.invoke({"demande": demande, "reponse": "", "transferts": 0, "trace": []})
    print(demande)
    print("  ", etat["trace"])
    print("  ", etat["reponse"])
```

```text
Ma facture est fausse
   ['accueil → facturation']
   Votre facture corrigée est disponible.
Facture inaccessible, problème de connexion
   ['accueil → facturation', 'facturation → technique (accès au compte)']
   Votre accès est rétabli ; vous pouvez télécharger la facture.
```

## Des agents en sous-graphes

En pratique, chaque agent est souvent lui-même un graphe (sa boucle modèle-outils, leçon 3.1). Pour qu'un nœud situé **dans un sous-graphe** transfère vers un autre agent du **graphe parent**, il renvoie `Command(graph=Command.PARENT, goto=...)`. Côté parent, on déclare les destinations possibles du sous-graphe avec le paramètre `destinations` d'`add_node`, pour la vérification et le dessin.

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class Etat(TypedDict):
    demande: str
    trace: Annotated[list[str], operator.add]

# --- agent « livraison », construit comme un sous-graphe de deux étapes
def chercher_suivi(etat: Etat) -> dict:
    return {"trace": ["livraison : suivi consulté"]}

def conclure_livraison(etat: Etat) -> Command:
    if "rembours" in etat["demande"].lower():
        return Command(graph=Command.PARENT, goto="facturation",
                       update={"trace": ["livraison : colis perdu, transfert à facturation"]})
    return Command(graph=Command.PARENT, goto=END, update={"trace": ["livraison : réponse envoyée"]})

sous = StateGraph(Etat)
sous.add_node(chercher_suivi)
sous.add_node(conclure_livraison)
sous.add_edge(START, "chercher_suivi")
sous.add_edge("chercher_suivi", "conclure_livraison")
agent_livraison = sous.compile()

# --- graphe parent
parent = StateGraph(Etat)
parent.add_node("livraison", agent_livraison, destinations=("facturation", END))
parent.add_node("facturation", lambda etat: {"trace": ["facturation : remboursement préparé"]})
parent.add_edge(START, "livraison")
parent.add_edge("facturation", END)
app = parent.compile()

for demande in ["Où est mon colis ?", "Colis perdu, je veux être remboursé"]:
    print(app.invoke({"demande": demande, "trace": []})["trace"])
```

```text
['livraison : réponse envoyée']
['livraison : colis perdu, transfert à facturation', 'facturation : remboursement préparé']
```

Observez la trace : l'étape interne « suivi consulté » n'y figure pas. Quand un sous-graphe sort par `Command.PARENT`, seule la mise à jour portée par ce `Command` est appliquée au parent ; les écritures internes du sous-graphe restent dans le sous-graphe. Cela évite au passage le piège de duplication vu à la leçon 2.3, mais impose de mettre dans l'`update` du transfert tout ce que le parent doit savoir. Si vos agents ont leurs propres historiques, appelez-les plutôt depuis un nœud qui traduit l'état.

## Partager ou isoler l'information

Une question de conception revient sans cesse : que voit chaque agent ?

- **Historique partagé** : tous les agents lisent la même liste de messages. Simple, mais chaque agent relit tout (coût) et peut être perturbé par les échanges des autres.
- **États privés** : chaque agent reçoit seulement ce dont il a besoin (la demande, une note de transfert) et renvoie un résultat synthétique. Plus économe et plus sûr : un agent qui n'a pas besoin de l'adresse du client ne la reçoit pas.

> Garde-fous communs à toutes les architectures : un nombre maximal de tours ou de transferts dans l'état, une sortie vers un humain quand la limite est atteinte, une liste d'outils propre à chaque agent, et une validation humaine (leçon 4.1) avant toute action irréversible, quel que soit l'agent qui la demande.

## À retenir

- Découpez en agents spécialisés quand un agent unique a trop d'outils ou un prompt trop long ; pas avant.
- **Superviseur** : un nœud central choisit l'agent suivant ; chaque agent lui rend la main.
- **Transferts** : `Command(goto=autre_agent, update=...)` ; bornez-les avec un compteur pour éviter le ping-pong.
- Depuis un sous-graphe : `Command(graph=Command.PARENT, goto=...)` et `destinations=` dans `add_node`.
- Choisissez consciemment ce que chaque agent voit : historique partagé ou état privé.

## Exercices

### Exercice 1 — Ajouter un agent au superviseur

Ajoutez au superviseur de la leçon un agent `technique` déclenché par le mot « connexion », qui produit « technique : mot de passe réinitialisé ». Testez la demande « Problème de connexion et facture fausse » et affichez les résultats dans l'ordre de traitement.

```solution-python
import operator
from typing import Annotated, Literal, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class Equipe(TypedDict):
    demande: str
    a_traiter: list[str]
    resultats: Annotated[list[str], operator.add]
    tours: int

DECLENCHEURS = (("facturation", "facture"), ("livraison", "colis"), ("technique", "connexion"))

def superviseur(etat: Equipe) -> Command[Literal["facturation", "livraison", "technique", "__end__"]]:
    if etat["tours"] == 0:
        texte = etat["demande"].lower()
        a_traiter = [agent for agent, mot in DECLENCHEURS if mot in texte]
    else:
        a_traiter = etat["a_traiter"]
    if not a_traiter or etat["tours"] >= 5:
        return Command(goto=END)
    suivant, *reste = a_traiter
    return Command(update={"a_traiter": reste, "tours": etat["tours"] + 1}, goto=suivant)

def agent(nom: str, resultat: str):
    def noeud(etat: Equipe) -> Command[Literal["superviseur"]]:
        return Command(update={"resultats": [f"{nom} : {resultat}"]}, goto="superviseur")
    return noeud

constructeur = StateGraph(Equipe)
constructeur.add_node(superviseur)
constructeur.add_node("facturation", agent("facturation", "avoir de 12 € émis"), destinations=("superviseur",))
constructeur.add_node("livraison", agent("livraison", "colis relancé"), destinations=("superviseur",))
constructeur.add_node("technique", agent("technique", "mot de passe réinitialisé"), destinations=("superviseur",))
constructeur.add_edge(START, "superviseur")
app = constructeur.compile()
etat = app.invoke({"demande": "Problème de connexion et facture fausse", "a_traiter": [], "resultats": [], "tours": 0})
print(etat["resultats"])
```

```text
['facturation : avoir de 12 € émis', 'technique : mot de passe réinitialisé']
```

### Exercice 2 — Repérer le ping-pong

Dans le réseau de transferts de la leçon, que se passerait-il si l'agent `technique` transférait systématiquement vers `facturation` les demandes contenant « facture », et si l'on supprimait le compteur `transferts` ? Quel garde-fou intervient alors en dernier recours ?

```solution-text
La demande « Facture inaccessible, problème de connexion » ferait des allers-retours sans fin :
facturation la renvoie à technique (mot « connexion »), technique la renvoie à facturation (mot « facture »).
Sans compteur, seule la limite de récursion arrêterait le graphe, par une exception GraphRecursionError :
aucune réponse au client et des appels au modèle gaspillés. Le compteur de transferts, lui, produit une
fin propre (transfert à un conseiller humain).
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Parallélisme, tests et production
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Faire plusieurs choses en même temps

Beaucoup d'étapes d'un agent sont **indépendantes** : vérifier le statut d'une commande et consulter la politique de remboursement, analyser dix messages d'un même client, demander l'avis de trois experts. Les exécuter l'une après l'autre additionne les temps d'attente ; les exécuter **en parallèle** ne coûte que le temps de la plus lente.

LangGraph offre deux formes de parallélisme :

| Forme | Quand ? | Moyen |
|---|---|---|
| **Statique** | le nombre de branches est connu à l'écriture du graphe | plusieurs arêtes depuis un même nœud |
| **Dynamique** (*map-reduce*) | le nombre de branches dépend des données | `Send` renvoyé par une arête conditionnelle |

Dans les deux cas, les branches s'exécutent dans la **même super-étape** et leurs mises à jour sont combinées par les **réducteurs** (leçon 1.3).

## Le parallélisme statique : éventail et regroupement

Quand plusieurs arêtes partent d'un même nœud, toutes les destinations s'exécutent ensemble : c'est l'**éventail** (*fan-out*). Pour attendre que **toutes** les branches soient terminées avant de continuer, on passe une **liste** de sources à `add_edge` : c'est le **regroupement** (*fan-in*).

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class Dossier(TypedDict):
    commande: str
    infos: Annotated[list[str], operator.add]
    synthese: str

def recevoir(etat: Dossier) -> dict:
    return {"infos": [f"dossier {etat['commande']} ouvert"]}

def statut(etat: Dossier) -> dict:
    return {"infos": ["statut : livrée le 3"]}

def politique(etat: Dossier) -> dict:
    return {"infos": ["politique : retour possible sous 30 jours"]}

def historique(etat: Dossier) -> dict:
    return {"infos": ["historique : 1 réclamation précédente"]}

def synthetiser(etat: Dossier) -> dict:
    return {"synthese": f"{len(etat['infos'])} informations réunies"}

constructeur = StateGraph(Dossier)
for noeud in (recevoir, statut, politique, historique, synthetiser):
    constructeur.add_node(noeud)
constructeur.add_edge(START, "recevoir")
for branche in ("statut", "politique", "historique"):
    constructeur.add_edge("recevoir", branche)                         # éventail
constructeur.add_edge(["statut", "politique", "historique"], "synthetiser")  # regroupement
constructeur.add_edge("synthetiser", END)
app = constructeur.compile()

etat = app.invoke({"commande": "CMD-1042", "infos": [], "synthese": ""})
print(etat["infos"])
print(etat["synthese"])
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
['dossier CMD-1042 ouvert', 'historique : 1 réclamation précédente', 'politique : retour possible sous 30 jours', 'statut : livrée le 3']
4 informations réunies
graph TD;
    __start__ --> recevoir;
    historique --> synthetiser;
    politique --> synthetiser;
    recevoir --> historique;
    recevoir --> politique;
    recevoir --> statut;
    statut --> synthetiser;
    synthetiser --> __end__;

```

Les trois branches ne consomment qu'**une** super-étape à elles trois, et `synthetiser` ne s'exécute qu'une fois, quand les trois sont terminées.

## Le parallélisme dynamique avec Send

Un client a envoyé plusieurs messages et l'on veut analyser chacun. Leur nombre n'est connu qu'à l'exécution : on ne peut pas dessiner une branche par message à l'avance. La solution est `Send(nœud, données)` : une fonction de routage renvoie une **liste** de `Send`, et LangGraph lance une exécution du nœud cible **par élément**, chacune avec ses propres données (qui ne sont pas l'état du graphe, mais ce que vous avez mis dans le `Send`). Les résultats reviennent dans l'état par un réducteur : c'est le schéma **map-reduce** (répartir, puis rassembler).

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class Lot(TypedDict):
    messages: list[str]
    analyses: Annotated[list[dict], operator.add]
    bilan: str

class Tache(TypedDict):          # ce que reçoit chaque exécution parallèle
    numero: int
    texte: str

def repartir(etat: Lot) -> list[Send]:
    return [Send("analyser", {"numero": i, "texte": t}) for i, t in enumerate(etat["messages"], start=1)]

def analyser(tache: Tache) -> dict:
    negatif = any(mot in tache["texte"].lower() for mot in ("cassé", "retard", "jamais"))
    return {"analyses": [{"numero": tache["numero"], "ton": "négatif" if negatif else "neutre"}]}

def rassembler(etat: Lot) -> dict:
    negatifs = sum(a["ton"] == "négatif" for a in etat["analyses"])
    return {"bilan": f"{negatifs} message(s) négatif(s) sur {len(etat['analyses'])}"}

constructeur = StateGraph(Lot)
constructeur.add_node(analyser)
constructeur.add_node(rassembler)
constructeur.add_conditional_edges(START, repartir, ["analyser"])
constructeur.add_edge("analyser", "rassembler")
constructeur.add_edge("rassembler", END)
app = constructeur.compile()

etat = app.invoke({"messages": ["Colis reçu cassé", "Merci pour le geste", "Toujours en retard", "Question sur la facture"],
                   "analyses": [], "bilan": ""})
for analyse in etat["analyses"]:
    print(analyse)
print(etat["bilan"])
```

```text
{'numero': 1, 'ton': 'négatif'}
{'numero': 2, 'ton': 'neutre'}
{'numero': 3, 'ton': 'négatif'}
{'numero': 4, 'ton': 'neutre'}
2 message(s) négatif(s) sur 4
```

Trois points à noter :

- le nœud `analyser` est annoté avec `Tache`, pas avec `Lot` : il ne reçoit que les données de son `Send` ;
- `rassembler` ne s'exécute qu'**une fois**, après toutes les analyses ;
- la clé `analyses` a un réducteur d'ajout : sans lui, les quatre mises à jour simultanées provoqueraient `InvalidUpdateError`.

## Ordre et déterminisme

Les branches parallèles se terminent dans un ordre imprévisible (selon la durée de chacune). Pourtant, dans la version utilisée, l'**état final** ne dépend pas de cet ordre : les mises à jour d'une super-étape sont appliquées dans un ordre déterministe, celui des tâches, et non celui de leur fin. Vérifions-le avec une première branche volontairement plus lente :

```python
import operator
import time
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class Etat(TypedDict):
    demandes: list[str]
    resultats: Annotated[list[str], operator.add]

def traiter(tache: dict) -> dict:
    if tache["d"] == "A":
        time.sleep(0.05)              # la première tâche se termine en dernier
    return {"resultats": [tache["d"]]}

constructeur = StateGraph(Etat)
constructeur.add_node(traiter)
constructeur.add_conditional_edges(START, lambda etat: [Send("traiter", {"d": d}) for d in etat["demandes"]], ["traiter"])
constructeur.add_edge("traiter", END)
app = constructeur.compile()
print([app.invoke({"demandes": ["A", "B", "C"], "resultats": []})["resultats"] for _ in range(3)])
```

```text
[['A', 'B', 'C'], ['A', 'B', 'C'], ['A', 'B', 'C']]
```

En revanche, l'ordre des **événements diffusés** par `stream` pour des nœuds parallèles peut varier (leçon 4.2). Et surtout, des branches parallèles ne doivent pas dépendre les unes des autres : chacune lit l'état tel qu'il était **au début** de la super-étape et ne voit pas les écritures de ses voisines.

## Limiter la concurrence

Lancer cent appels simultanés à un modèle, c'est rencontrer immédiatement les limites de débit du fournisseur (formation LLM). La clé de configuration `max_concurrency` plafonne le nombre de tâches exécutées en même temps :

```python
import operator
import threading
import time
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

verrou = threading.Lock()
compteur = {"actives": 0, "maximum": 0}

class Etat(TypedDict):
    documents: list[int]
    traites: Annotated[list[int], operator.add]

def traiter(tache: dict) -> dict:
    with verrou:
        compteur["actives"] += 1
        compteur["maximum"] = max(compteur["maximum"], compteur["actives"])
    time.sleep(0.02)                 # simule un appel réseau
    with verrou:
        compteur["actives"] -= 1
    return {"traites": [tache["doc"]]}

constructeur = StateGraph(Etat)
constructeur.add_node(traiter)
constructeur.add_conditional_edges(START, lambda etat: [Send("traiter", {"doc": d}) for d in etat["documents"]], ["traiter"])
constructeur.add_edge("traiter", END)
app = constructeur.compile()
etat = app.invoke({"documents": list(range(10)), "traites": []}, {"max_concurrency": 2})
print(len(etat["traites"]), "documents traités ; au plus 2 en même temps :", compteur["maximum"] <= 2)
```

```text
10 documents traités ; au plus 2 en même temps : True
```

## Combiner Send et état partagé

Une tâche lancée par `Send` peut renvoyer des mises à jour pour **n'importe quelle clé** de l'état du graphe, pas seulement une liste. Si deux tâches écrivent la même clé, il faut un réducteur adapté : `operator.add` pour accumuler, un maximum pour garder le pire score, une fusion de dictionnaires pour indexer les résultats par identifiant. Choisir le réducteur, c'est décider comment les résultats parallèles se combinent.

## À retenir

- Branches **statiques** : plusieurs `add_edge` depuis un nœud ; regroupement avec `add_edge([sources], cible)`.
- Branches **dynamiques** : une arête conditionnelle renvoie une liste de `Send(nœud, données)`, une exécution par élément.
- Les branches parallèles partagent une super-étape ; leurs mises à jour passent par les **réducteurs**.
- L'état final ne dépend pas de l'ordre de fin des branches ; l'ordre des événements diffusés, si.
- Une branche ne voit pas les écritures de ses voisines ; `max_concurrency` limite la concurrence.

## Exercices

### Exercice 1 — Trois experts en parallèle

Écrivez un graphe où trois nœuds (`juridique`, `comptable`, `commercial`) donnent chacun un avis sur un remboursement de 120 € (« accord », « accord », « refus » respectivement) dans une clé `avis` à réducteur d'ajout, puis un nœud `decider` qui accorde si la majorité est d'accord.

```solution-python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class Vote(TypedDict):
    montant: float
    avis: Annotated[list[str], operator.add]
    decision: str

constructeur = StateGraph(Vote)
for expert, avis in [("juridique", "accord"), ("comptable", "accord"), ("commercial", "refus")]:
    constructeur.add_node(expert, lambda etat, nom=expert, a=avis: {"avis": [f"{nom}:{a}"]})
    constructeur.add_edge(START, expert)

def decider(etat: Vote) -> dict:
    accords = sum(a.endswith(":accord") for a in etat["avis"])
    return {"decision": "accordé" if accords > len(etat["avis"]) / 2 else "refusé"}

constructeur.add_node(decider)
constructeur.add_edge(["juridique", "comptable", "commercial"], "decider")
constructeur.add_edge("decider", END)
etat = constructeur.compile().invoke({"montant": 120.0, "avis": [], "decision": ""})
print(sorted(etat["avis"]), "->", etat["decision"])
```

```text
['commercial:refus', 'comptable:accord', 'juridique:accord'] -> accordé
```

### Exercice 2 — Map-reduce sur des commandes

Une liste de commandes est fournie sous la forme `[("CMD-1", 30.0), ("CMD-2", 120.0), ("CMD-3", 75.5)]`. Avec `Send`, calculez en parallèle une TVA de 20 % sur chaque montant (arrondie au centime), puis le total TTC dans un nœud final.

```solution-python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class Factures(TypedDict):
    commandes: list[tuple[str, float]]
    ttc: Annotated[list[tuple[str, float]], operator.add]
    total: float

def repartir(etat: Factures) -> list[Send]:
    return [Send("calculer", {"numero": n, "ht": m}) for n, m in etat["commandes"]]

def calculer(tache: dict) -> dict:
    return {"ttc": [(tache["numero"], round(tache["ht"] * 1.2, 2))]}

def totaliser(etat: Factures) -> dict:
    return {"total": round(sum(m for _, m in etat["ttc"]), 2)}

constructeur = StateGraph(Factures)
constructeur.add_node(calculer)
constructeur.add_node(totaliser)
constructeur.add_conditional_edges(START, repartir, ["calculer"])
constructeur.add_edge("calculer", "totaliser")
constructeur.add_edge("totaliser", END)
etat = constructeur.compile().invoke({"commandes": [("CMD-1", 30.0), ("CMD-2", 120.0), ("CMD-3", 75.5)],
                                      "ttc": [], "total": 0.0})
print(etat["ttc"], etat["total"])
```

```text
[('CMD-1', 36.0), ('CMD-2', 144.0), ('CMD-3', 90.6)] 270.6
```
"""

M5_L2 = r"""
## Tester un graphe

Un graphe LangGraph se teste à trois niveaux, du plus rapide au plus complet :

| Niveau | Ce que l'on teste | Comment |
|---|---|---|
| **Nœud** | une fonction : état en entrée, mise à jour en sortie | appel direct, sans graphe |
| **Routage** | une fonction de routage ou une condition | appel direct avec des états construits à la main |
| **Graphe** | le chemin suivi, l'état final, les interruptions et reprises | graphe compilé + doubles de test + `InMemorySaver` |

Les nœuds étant des fonctions ordinaires, les deux premiers niveaux ne demandent rien de particulier. Pour le troisième, deux outils sont précieux : les **doubles de test** (modèles factices) à la place des vrais modèles, et le mode `"updates"` de `stream` pour reconstituer le **chemin** suivi.

Dans un projet, on écrirait ces tests pour `pytest` (des fonctions `test_...` avec des `assert`). Pour rester exécutable ici sans outil supplémentaire, l'exemple les lance avec une petite boucle.

```python
from typing import Literal, TypedDict
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import MessagesState, StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.types import Command, interrupt

# ---------- code à tester
def router(etat: dict) -> Literal["facturation", "humain"]:
    return "facturation" if "facture" in etat["texte"].lower() else "humain"

@tool(description="Renvoie le statut d'une commande.")
def statut_commande(numero: str) -> str:
    return "expédiée" if numero == "CMD-1" else "introuvable"

def construire_agent(modele):                       # le modèle est injecté : vrai ou factice
    constructeur = StateGraph(MessagesState)
    constructeur.add_node("agent", lambda etat: {"messages": [modele.invoke(etat["messages"])]})
    constructeur.add_node("tools", ToolNode([statut_commande]))
    constructeur.add_edge(START, "agent")
    constructeur.add_conditional_edges("agent", tools_condition)
    constructeur.add_edge("tools", "agent")
    return constructeur.compile()

class Validation(TypedDict):
    statut: str

def construire_validation():
    constructeur = StateGraph(Validation)
    constructeur.add_node("valider", lambda etat: {"statut": interrupt("Valider ?")})
    constructeur.add_edge(START, "valider")
    constructeur.add_edge("valider", END)
    return constructeur.compile(checkpointer=InMemorySaver())

# ---------- tests
def test_router():
    assert router({"texte": "Ma FACTURE est fausse"}) == "facturation"
    assert router({"texte": "Bonjour"}) == "humain"

def test_chemin_agent_avec_outil():
    modele = GenericFakeChatModel(messages=iter([
        AIMessage(content="", tool_calls=[{"name": "statut_commande", "args": {"numero": "CMD-1"}, "id": "t1"}]),
        AIMessage(content="Elle est expédiée."),
    ]))
    app = construire_agent(modele)
    chemin = [nom for etape in app.stream({"messages": [HumanMessage("CMD-1 ?")]}) for nom in etape]
    assert chemin == ["agent", "tools", "agent"], chemin
    assert app.get_graph().nodes.keys() >= {"agent", "tools"}

def test_interruption_puis_reprise():
    app = construire_validation()
    config = {"configurable": {"thread_id": "test"}}
    resultat = app.invoke({"statut": ""}, config)
    assert resultat["__interrupt__"][0].value == "Valider ?"
    assert app.get_state(config).next == ("valider",)
    assert app.invoke(Command(resume="ok"), config) == {"statut": "ok"}

for test in (test_router, test_chemin_agent_avec_outil, test_interruption_puis_reprise):
    test()
    print("réussi :", test.__name__)
```

```text
réussi : test_router
réussi : test_chemin_agent_avec_outil
réussi : test_interruption_puis_reprise
```

Points de méthode :

- **Injectez le modèle** (paramètre de `construire_agent`) : le même code tourne avec le double en test et le vrai modèle en production.
- Testez le **chemin** (`["agent", "tools", "agent"]`) en plus du résultat : un agent qui donne la bonne réponse sans appeler l'outil prévu est un agent qui a eu de la chance.
- Les doubles de test vérifient la **mécanique** du graphe. La **qualité** des décisions d'un vrai modèle s'évalue autrement : jeux d'évaluation, métriques, revue humaine (formation LLM).
- Ajoutez un test par bogue corrigé, en particulier pour les pièges silencieux vus dans cette formation : clé d'état mal orthographiée (ignorée sans erreur), `interrupt` avalé par un `try/except`, réducteur dupliqué par un sous-graphe.

## Déboguer

Quand un graphe ne fait pas ce que vous attendez, procédez dans cet ordre :

1. **Dessinez-le** : `print(app.get_graph().draw_mermaid())` (avec `xray=True` pour les sous-graphes). Un nœud mal relié se voit immédiatement.
2. **Suivez les étapes** : `stream(..., stream_mode="updates")` montre quel nœud a écrit quoi. Le mode `"debug"` donne encore plus de détails.
3. **Inspectez les points de contrôle** : `get_state` et `get_state_history` montrent l'état exact avant et après chaque nœud, ainsi que les erreurs (`tasks`).
4. **Revenez en arrière** : corrigez l'état avec `update_state` et rejouez depuis le point de contrôle fautif (leçon 3.3), ou posez un point d'arrêt avec `interrupt_before`.

## Passer en production : la persistance durable

`InMemorySaver` perd tout à l'arrêt du processus et ne se partage pas entre plusieurs serveurs. En production, on utilise un checkpointer **durable**, fourni par des paquets séparés : par exemple `langgraph-checkpoint-sqlite` (un fichier, pour un seul serveur ou un prototype) ou `langgraph-checkpoint-postgres` (une base partagée par plusieurs instances). La fonction ci-dessous montre la forme générale avec PostgreSQL ; elle est **définie mais pas appelée**, car ni ce paquet ni une base PostgreSQL ne sont disponibles ici. Vérifiez les noms exacts dans la documentation de la version que vous installerez.

```python
def executer_avec_postgres(constructeur, url_base, entree, thread_id):
    # Non exécuté dans cette formation : nécessite `pip install langgraph-checkpoint-postgres`
    # et une base PostgreSQL. L'URL (avec son mot de passe) vient d'une variable d'environnement.
    from langgraph.checkpoint.postgres import PostgresSaver

    with PostgresSaver.from_conn_string(url_base) as checkpointer:
        checkpointer.setup()                   # crée les tables nécessaires (première utilisation)
        app = constructeur.compile(checkpointer=checkpointer)
        return app.invoke(entree, {"configurable": {"thread_id": thread_id}})
```

## Quand sauvegarder : le paramètre durability

Dans la version utilisée, `invoke` et `stream` acceptent un paramètre `durability` qui règle le compromis entre sécurité et vitesse :

| Valeur | Sauvegarde | Compromis |
|---|---|---|
| `"sync"` | après chaque super-étape, avant de passer à la suivante | le plus sûr, le plus lent |
| `"async"` | en arrière-plan pendant la super-étape suivante | rapide ; une sauvegarde peut manquer si le processus s'arrête brutalement |
| `"exit"` | seulement à la sortie du graphe (fin, erreur ou interruption) | le plus rapide ; pas d'historique intermédiaire, rien si le processus est tué en cours |

```python
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class Etat(TypedDict):
    journal: Annotated[list[str], operator.add]

def construire():
    constructeur = StateGraph(Etat)
    for nom in ("a", "b", "c"):
        constructeur.add_node(nom, lambda etat, n=nom: {"journal": [n]})
    constructeur.add_edge(START, "a")
    constructeur.add_edge("a", "b")
    constructeur.add_edge("b", "c")
    constructeur.add_edge("c", END)
    return constructeur.compile(checkpointer=InMemorySaver())

for mode in ("sync", "exit"):
    app = construire()
    config = {"configurable": {"thread_id": "d"}}
    app.invoke({"journal": []}, config, durability=mode)
    print(f"{mode:<5} : {len(list(app.get_state_history(config)))} point(s) de contrôle")
```

```text
sync  : 5 point(s) de contrôle
exit  : 1 point(s) de contrôle
```

## Observer ce qui se passe

En production, il faut pouvoir répondre à « pourquoi l'agent a-t-il fait ça ? » plusieurs jours après. Trois sources d'information se complètent :

- **les points de contrôle** : avec un checkpointer durable, l'historique complet de chaque thread est consultable ;
- **vos journaux** : en consommant `stream(..., stream_mode="updates")`, vous pouvez journaliser chaque étape (nœud, durée, clés modifiées) dans votre outil habituel ;
- **une plateforme de traces** : LangSmith, de l'éditeur de LangGraph, enregistre chaque nœud, chaque appel au modèle et chaque outil quand on l'active par variables d'environnement (par exemple `LANGSMITH_TRACING=true` et une clé `LANGSMITH_API_KEY`). D'autres outils d'observabilité existent ; les offres et tarifs évoluent, vérifiez-les au moment de choisir.

```python
import operator
import time
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class Ticket(TypedDict):
    texte: str
    journal: Annotated[list[str], operator.add]

constructeur = StateGraph(Ticket)
constructeur.add_node("classer", lambda etat: {"journal": ["classé"]})
constructeur.add_node("repondre", lambda etat: {"journal": ["répondu"]})
constructeur.add_edge(START, "classer")
constructeur.add_edge("classer", "repondre")
constructeur.add_edge("repondre", END)
app = constructeur.compile()

def executer_avec_journal(entree, thread="t-1"):
    debut = time.perf_counter()
    for etape in app.stream(entree, stream_mode="updates"):
        for noeud, maj in etape.items():
            duree_ms = (time.perf_counter() - debut) * 1000     # à envoyer à votre outil de journalisation
            print(f"thread={thread} noeud={noeud} cles={sorted(maj)} duree_ms<1000:{duree_ms < 1000}")

executer_avec_journal({"texte": "Colis abîmé", "journal": []})
```

```text
thread=t-1 noeud=classer cles=['journal'] duree_ms<1000:True
thread=t-1 noeud=repondre cles=['journal'] duree_ms<1000:True
```

> Les points de contrôle et les traces contiennent **tout l'état** : messages des clients, données personnelles, résultats d'outils. Appliquez-leur les mêmes règles qu'à votre base principale : chiffrement, accès restreint, durée de conservation, effacement (`delete_thread`), et ne mettez jamais de secret (clé d'API, mot de passe) dans l'état.

## Les garde-fous

| Risque | Garde-fou |
|---|---|
| Boucle infinie, coût incontrôlé | condition d'arrêt et budget dans l'état ; `recursion_limit` comme filet |
| Nœud qui ne répond plus | délai côté client HTTP ; dans la version utilisée, `add_node(..., timeout=...)` pour les nœuds **asynchrones** (voir ci-dessous) |
| Panne passagère | `RetryPolicy` limitée aux erreurs passagères ; reprise depuis le point de contrôle |
| Action dangereuse | liste blanche d'outils, validation des arguments, `interrupt` avant toute action irréversible |
| Effet en double après reprise | effets idempotents, isolés dans leur propre nœud |
| Fuite entre utilisateurs | `thread_id` construit côté serveur, agents limités aux données nécessaires |
| Injection de prompt via un document ou un outil | traiter tout texte extérieur comme des données, jamais comme des instructions (formation LLM) |
| Changement de schéma | les anciens points de contrôle n'ont pas les nouvelles clés : prévoir des valeurs par défaut (`etat.get(...)`) |

Le délai par nœud ne s'applique, dans la version utilisée, qu'aux nœuds `async` (un nœud synchrone avec `timeout` est refusé avec un message explicite). Démonstration :

```python
import asyncio
from typing import TypedDict
from langgraph.errors import NodeTimeoutError
from langgraph.graph import StateGraph, START, END

class Etat(TypedDict):
    reponse: str

async def service_lent(etat: Etat) -> dict:
    await asyncio.sleep(1)                     # un service qui ne répond pas à temps
    return {"reponse": "trop tard"}

constructeur = StateGraph(Etat)
constructeur.add_node("service", service_lent, timeout=0.1)
constructeur.add_edge(START, "service")
constructeur.add_edge("service", END)
app = constructeur.compile()

async def principal():
    try:
        await app.ainvoke({"reponse": ""})
    except NodeTimeoutError as erreur:
        print("Délai dépassé :", type(erreur).__name__)

asyncio.run(principal())
```

```text
Délai dépassé : NodeTimeoutError
```

Enfin, le **déploiement** : un graphe compilé est un objet Python ; on peut l'exposer derrière n'importe quel serveur web (une route qui appelle `invoke` ou diffuse `stream`, le `thread_id` étant dérivé de la session). L'éditeur de LangGraph propose aussi un serveur et une offre d'hébergement dédiés ; leurs fonctionnalités et conditions évoluent, consultez leur documentation avant de choisir.

## À retenir

- Testez les nœuds et les routeurs comme des fonctions, puis le graphe entier avec des doubles de test, `InMemorySaver` et le chemin reconstitué par `stream`.
- Injectez le modèle pour basculer entre double de test et vrai modèle.
- Déboguez dans l'ordre : dessin Mermaid, étapes diffusées, points de contrôle, retour en arrière.
- En production : checkpointer durable (SQLite, PostgreSQL…), `durability` adaptée, traces et journaux.
- Garde-fous : budgets, `recursion_limit`, `RetryPolicy`, délais, liste blanche d'outils, `interrupt` avant l'irréversible, protection des données des points de contrôle.

## Exercices

### Exercice 1 — Tester un routeur de boucle

Écrivez la fonction de routage `continuer(etat)` d'une boucle « rédiger-vérifier » : `"fin"` si `etat["defauts"]` est vide, `"abandon"` si `etat["tentative"] >= 3`, `"recommencer"` sinon. Écrivez au moins quatre assertions, dont une qui vérifie qu'un brouillon sans défaut à la 3ᵉ tentative donne bien `"fin"`.

```solution-python
def continuer(etat):
    if not etat["defauts"]:
        return "fin"
    if etat["tentative"] >= 3:
        return "abandon"
    return "recommencer"

assert continuer({"defauts": [], "tentative": 1}) == "fin"
assert continuer({"defauts": ["salutation"], "tentative": 1}) == "recommencer"
assert continuer({"defauts": ["salutation"], "tentative": 3}) == "abandon"
assert continuer({"defauts": [], "tentative": 3}) == "fin"      # la qualité prime sur le budget
print("4 assertions vérifiées")
```

```text
4 assertions vérifiées
```

### Exercice 2 — Préparer la mise en production

Votre graphe de traitement des demandes clients tourne sur deux serveurs derrière un répartiteur de charge, utilise `InMemorySaver` et un nœud qui appelle `rembourser()` puis `interrupt()` pour confirmation. Listez les problèmes et leurs corrections.

```solution-text
1. InMemorySaver : chaque serveur a sa propre mémoire. Une reprise (Command(resume=...)) arrivant sur
   l'autre serveur ne trouve pas le thread, et tout est perdu au redémarrage. → Checkpointer durable
   partagé (PostgreSQL, par exemple).
2. rembourser() avant interrupt() dans le même nœud : le nœud est réexécuté à la reprise, donc le
   remboursement serait fait deux fois, et AVANT la confirmation. → interrupt dans un nœud de
   validation, puis rembourser() dans un nœud suivant, avec une clé d'idempotence.
3. Garde-fous à ajouter : recursion_limit et budget, RetryPolicy sur les appels réseau passagers,
   traces et journaux, protection et durée de conservation des points de contrôle, thread_id dérivé
   de la session côté serveur.
```
"""

M5_L3 = r"""
## Le projet

Vous allez assembler toute la formation dans un flux multi-agents qui traite les demandes des clients d'une boutique en ligne fictive. Le flux doit :

1. **classer** la demande (livraison, remboursement, technique ou autre) et extraire un éventuel montant ;
2. **rechercher** l'information utile dans une base de connaissances, grâce à un agent qui appelle un outil ;
3. **rédiger** une réponse ;
4. faire **valider par un humain** les remboursements de plus de 50 €, qui peut approuver, corriger ou refuser ;
5. **envoyer** la réponse, une seule fois, même en cas de reprise ;
6. **reprendre** après une panne du service de recherche, sans refaire les étapes déjà réussies.

Un **superviseur** orchestre les agents : il regarde l'état et choisit l'étape suivante (leçon 4.3). Les demandes sans catégorie connue sont transmises à un conseiller.

## L'architecture

| Nœud | Rôle | Notions mobilisées |
|---|---|---|
| `superviseur` | choisit l'agent suivant selon l'état ; garde-fou de tours | `Command(goto=...)`, boucle bornée |
| `classer` | agent de classement (règles à la place d'un modèle) | mise à jour partielle de l'état |
| `rechercher` | appelle un **sous-graphe** agent + outils, avec son propre état | `ToolNode`, `tools_condition`, sous-graphe appelé dans un nœud |
| `rediger` | agent de rédaction (gabarit à la place d'un modèle) | état typé |
| `valider` | validation humaine si remboursement > 50 € | `interrupt`, `Command(resume=...)` |
| `envoyer` | effet extérieur idempotent | effet isolé dans son nœud |
| `conseiller` | escalade vers un humain | sortie de secours |

L'agent de recherche utilise un **modèle factice à règles** : une fonction qui renvoie un `AIMessage` demandant l'outil `chercher_faq` tant qu'aucun résultat n'est disponible, puis un message de synthèse. Comme les autres doubles de cette formation, il remplace un vrai modèle pour que tout soit reproductible ; pour brancher un vrai modèle, reprenez la fonction `construire_agent_reel` de la leçon 3.1. L'outil simule un service externe qui peut tomber en panne.

## Le programme complet

```python
import operator
import re
from typing import Annotated, Literal, TypedDict
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import MessagesState, StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.types import Command, interrupt

# ======================= Données et services simulés =======================
FAQ = {
    "livraison": "Les colis sont livrés sous 3 à 5 jours ouvrés ; le suivi est dans votre espace client.",
    "remboursement": "Un article défectueux est remboursé sous 10 jours après réception du retour.",
    "technique": "Le mot de passe se réinitialise depuis la page de connexion.",
}
SERVICE = {"pannes_restantes": 0}       # nombre d'échecs à simuler
ENVOIS = {}                             # messages réellement envoyés : thread_id -> texte
EXECUTIONS_ENVOI = {"n": 0}

@tool(description="Cherche la réponse officielle de la base de connaissances pour un sujet.")
def chercher_faq(sujet: str) -> str:
    if SERVICE["pannes_restantes"] > 0:
        SERVICE["pannes_restantes"] -= 1
        raise ConnectionError("base de connaissances indisponible")
    return FAQ.get(sujet, "aucune entrée")

# ======================= Sous-graphe : agent de recherche =======================
def modele_recherche_factice(etat: MessagesState) -> dict:
    # Double de test à règles : demande l'outil, puis synthétise son résultat.
    resultats = [m for m in etat["messages"] if isinstance(m, ToolMessage)]
    if not resultats:
        sujet = etat["messages"][0].content.split(":")[0]
        return {"messages": [AIMessage(content="", tool_calls=[
            {"name": "chercher_faq", "args": {"sujet": sujet}, "id": "faq-1"}])]}
    return {"messages": [AIMessage(content=resultats[-1].content)]}

sous = StateGraph(MessagesState)
sous.add_node("agent", modele_recherche_factice)
sous.add_node("tools", ToolNode([chercher_faq]))
sous.add_edge(START, "agent")
sous.add_conditional_edges("agent", tools_condition)
sous.add_edge("tools", "agent")
agent_recherche = sous.compile()

# ======================= Graphe principal =======================
class Dossier(TypedDict):
    client: str
    demande: str
    categorie: str
    montant: float
    information: str
    brouillon: str
    decision: str
    tours: int
    journal: Annotated[list[str], operator.add]

MOTS = {"remboursement": ("rembours",), "livraison": ("colis", "livraison"),
        "technique": ("connexion", "mot de passe")}

def superviseur(etat: Dossier) -> Command[Literal["classer", "rechercher", "rediger", "valider",
                                                  "envoyer", "conseiller", "__end__"]]:
    if etat["decision"] in ("transmis", "refusé"):
        suivant = END                                           # dossier clos sans envoi automatique
    elif etat["tours"] >= 10:
        suivant = "conseiller"                                  # garde-fou
    elif not etat["categorie"]:
        suivant = "classer"
    elif etat["categorie"] == "autre":
        suivant = "conseiller"
    elif not etat["information"]:
        suivant = "rechercher"
    elif not etat["brouillon"]:
        suivant = "rediger"
    elif not etat["decision"]:
        suivant = "valider"
    elif etat["decision"] in ("approuvé", "corrigé") and "envoyé" not in etat["journal"]:
        suivant = "envoyer"
    else:
        suivant = END
    return Command(update={"tours": etat["tours"] + 1}, goto=suivant)

def classer(etat: Dossier) -> dict:
    texte = etat["demande"].lower()
    categorie = next((c for c, mots in MOTS.items() if any(m in texte for m in mots)), "autre")
    montant = re.search(r"(\d+(?:[.,]\d+)?) ?€", etat["demande"])
    valeur = float(montant.group(1).replace(",", ".")) if montant else 0.0
    return {"categorie": categorie, "montant": valeur, "journal": [f"classé : {categorie}"]}

def rechercher(etat: Dossier) -> dict:
    resultat = agent_recherche.invoke(
        {"messages": [HumanMessage(f"{etat['categorie']}: {etat['demande']}")]})
    return {"information": resultat["messages"][-1].content, "journal": ["information trouvée"]}

def rediger(etat: Dossier) -> dict:
    texte = f"Bonjour {etat['client']}, {etat['information'][0].lower()}{etat['information'][1:]}"
    if etat["categorie"] == "remboursement":
        texte += f" Montant concerné : {etat['montant']:.2f} €."
    return {"brouillon": texte + " Cordialement, le service client.", "journal": ["brouillon rédigé"]}

def valider(etat: Dossier) -> dict:
    if etat["categorie"] != "remboursement" or etat["montant"] <= 50:
        return {"decision": "approuvé", "journal": ["validation automatique"]}
    reponse = interrupt({"client": etat["client"], "montant": etat["montant"], "brouillon": etat["brouillon"]})
    if reponse.get("action") == "approuver":
        return {"decision": "approuvé", "journal": ["approuvé par un responsable"]}
    if reponse.get("action") == "corriger" and reponse.get("texte", "").strip():
        return {"decision": "corrigé", "brouillon": reponse["texte"].strip(), "journal": ["corrigé par un responsable"]}
    return {"decision": "refusé", "journal": ["refusé par un responsable"]}

def envoyer(etat: Dossier, config) -> dict:
    EXECUTIONS_ENVOI["n"] += 1
    thread_id = config["configurable"]["thread_id"]
    if thread_id not in ENVOIS:                                # idempotent : un envoi par dossier
        ENVOIS[thread_id] = etat["brouillon"]
    return {"journal": ["envoyé"]}

def conseiller(etat: Dossier) -> dict:
    return {"decision": "transmis", "journal": ["transmis à un conseiller"]}

constructeur = StateGraph(Dossier)
constructeur.add_node(superviseur)
for agent in (classer, rechercher, rediger, valider, envoyer, conseiller):
    constructeur.add_node(agent)
    constructeur.add_edge(agent.__name__, "superviseur")       # chaque agent rend la main
constructeur.add_edge(START, "superviseur")
app = constructeur.compile(checkpointer=InMemorySaver())

def nouveau(client, demande):
    return {"client": client, "demande": demande, "categorie": "", "montant": 0.0, "information": "",
            "brouillon": "", "decision": "", "tours": 0, "journal": []}

def bilan(config):
    etat = app.get_state(config).values
    print("   journal :", " → ".join(etat["journal"]))
    print("   envoyé  :", ENVOIS.get(config["configurable"]["thread_id"], "(rien)"))

# ======================= Scénario 1 : livraison, traitement automatique =======================
print("1) Livraison")
c1 = {"configurable": {"thread_id": "dossier-1"}}
app.invoke(nouveau("Amina", "Bonjour, où est mon colis CMD-1042 ?"), c1)
bilan(c1)

# ======================= Scénario 2 : remboursement de 80 €, validation humaine =======================
print("2) Remboursement de 80 €")
c2 = {"configurable": {"thread_id": "dossier-2"}}
resultat = app.invoke(nouveau("Karim", "Je demande le remboursement de 80 € pour CMD-2001, article cassé."), c2)
print("   à valider :", resultat["__interrupt__"][0].value["montant"], "€ pour",
      resultat["__interrupt__"][0].value["client"])
correction = "Bonjour Karim, nous vous remboursons 80,00 € dès réception de l'article. Cordialement."
app.invoke(Command(resume={"action": "corriger", "texte": correction}), c2)
bilan(c2)

# ======================= Scénario 3 : panne du service, puis reprise =======================
print("3) Remboursement de 30 € avec panne")
c3 = {"configurable": {"thread_id": "dossier-3"}}
SERVICE["pannes_restantes"] = 1
try:
    app.invoke(nouveau("Emma", "Remboursement de 30 € pour CMD-3003 s'il vous plaît"), c3)
except ConnectionError as erreur:
    print("   panne :", erreur, "| reprise prévue à :", app.get_state(c3).next)
app.invoke(None, c3)                                          # le service est rétabli : on reprend
bilan(c3)

# ======================= Scénario 4 : demande hors périmètre =======================
print("4) Demande inconnue")
c4 = {"configurable": {"thread_id": "dossier-4"}}
app.invoke(nouveau("Lucas", "Vendez-vous des cartes cadeaux ?"), c4)
bilan(c4)

# ======================= Vérifications finales =======================
avant_envoi = next(s for s in app.get_state_history(c2) if s.next == ("envoyer",))
app.invoke(None, avant_envoi.config)                          # rejouer l'envoi du dossier 2
print("Nœud envoyer exécuté", EXECUTIONS_ENVOI["n"], "fois ; messages réellement envoyés :", len(ENVOIS))
print(app.get_graph().draw_mermaid(with_styles=False).expandtabs(4))
```

```text
1) Livraison
   journal : classé : livraison → information trouvée → brouillon rédigé → validation automatique → envoyé
   envoyé  : Bonjour Amina, les colis sont livrés sous 3 à 5 jours ouvrés ; le suivi est dans votre espace client. Cordialement, le service client.
2) Remboursement de 80 €
   à valider : 80.0 € pour Karim
   journal : classé : remboursement → information trouvée → brouillon rédigé → corrigé par un responsable → envoyé
   envoyé  : Bonjour Karim, nous vous remboursons 80,00 € dès réception de l'article. Cordialement.
3) Remboursement de 30 € avec panne
   panne : base de connaissances indisponible | reprise prévue à : ('rechercher',)
   journal : classé : remboursement → information trouvée → brouillon rédigé → validation automatique → envoyé
   envoyé  : Bonjour Emma, un article défectueux est remboursé sous 10 jours après réception du retour. Montant concerné : 30.00 €. Cordialement, le service client.
4) Demande inconnue
   journal : classé : autre → transmis à un conseiller
   envoyé  : (rien)
Nœud envoyer exécuté 4 fois ; messages réellement envoyés : 3
graph TD;
    __start__ --> superviseur;
    classer --> superviseur;
    conseiller --> superviseur;
    envoyer --> superviseur;
    rechercher --> superviseur;
    rediger --> superviseur;
    superviseur -.-> __end__;
    superviseur -.-> classer;
    superviseur -.-> conseiller;
    superviseur -.-> envoyer;
    superviseur -.-> rechercher;
    superviseur -.-> rediger;
    superviseur -.-> valider;
    valider --> superviseur;

```

## Lire les résultats

- **Scénario 1** : le superviseur enchaîne classement, recherche, rédaction, validation automatique et envoi. L'agent de recherche a appelé l'outil `chercher_faq` via `ToolNode`, à l'intérieur de son sous-graphe.
- **Scénario 2** : le montant dépasse 50 €, le graphe s'arrête dans `valider`. Le responsable voit le montant et le client, corrige le texte, et c'est la version corrigée qui part.
- **Scénario 3** : l'outil lève `ConnectionError` ; le comportement par défaut de `ToolNode` propage l'exception et le graphe s'arrête avec un point de contrôle juste avant `rechercher`. `invoke(None, c3)` reprend à cet endroit : le classement n'est pas refait.
- **Scénario 4** : catégorie inconnue, escalade directe vers un conseiller ; aucun message automatique n'est envoyé.
- **Vérifications** : on rejoue le dossier 2 depuis le point de contrôle situé juste avant `envoyer` (retour en arrière, leçon 3.3). Le nœud s'exécute une quatrième fois, mais aucun second message ne part, car l'envoi vérifie d'abord si ce dossier a déjà reçu sa réponse : il est **idempotent**. Dans un vrai système, cette vérification se fait côté service d'envoi, avec une clé d'idempotence.

Dans le dessin Mermaid, tous les agents sont reliés au superviseur, et le superviseur peut aller vers chacun d'eux ou vers `__end__` : c'est la forme typique d'une architecture à superviseur.

## Pour aller plus loin

Prolongez le projet ; chaque piste mobilise une leçon de la formation :

1. **Vrai modèle** (leçon 3.1) : remplacez `modele_recherche_factice` par un modèle réel avec `bind_tools([chercher_faq])`, en gardant le double pour vos tests (injection du modèle, leçon 5.2).
2. **Nouvelles tentatives** (leçon 3.3) : ajoutez une `RetryPolicy` sur le nœud `rechercher` limitée à `ConnectionError`, et vérifiez que le scénario 3 se termine sans reprise manuelle.
3. **Diffusion** (leçon 4.2) : affichez la progression avec `stream_mode=["updates", "custom"]` et un `get_stream_writer()` dans `rediger`.
4. **Parallélisme** (leçon 5.1) : pour une demande qui mentionne plusieurs commandes, lancez une recherche par commande avec `Send`, puis regroupez.
5. **Tests** (leçon 5.2) : écrivez un test par scénario qui vérifie le journal, l'interruption et le nombre d'envois.
6. **Production** (leçon 5.2) : checkpointer durable, `thread_id` dérivé du dossier côté serveur, durée de conservation des points de contrôle et effacement avec `delete_thread`.

## À retenir

- Un flux multi-agents se construit avec les briques de la formation : état typé, nœuds, `Command`, sous-graphes, outils, points de contrôle et `interrupt`.
- Le **superviseur** rend le flux lisible : toute la logique de routage est au même endroit, bornée par un compteur de tours.
- Les **points de contrôle** apportent à la fois la validation humaine (attente) et la reprise après panne.
- Les effets extérieurs sont **isolés** et **idempotents** ; les décisions sensibles passent par un humain.
- Les doubles de test rendent tout le flux reproductible ; la qualité d'un vrai modèle s'évalue à part.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Que renvoie tools_condition quand le dernier message de l'état est un AIMessage sans tool_calls ?", None,
     ["\"__end__\"", "\"tools\"", "\"agent\"", "None"], [0],
     "tools_condition renvoie \"tools\" seulement si le dernier message contient des demandes d'appel ; sinon elle renvoie \"__end__\" (la valeur de END) et le graphe se termine."),
    ("multiple", "Avec la configuration par défaut de ToolNode, quels cas produisent un ToolMessage de statut « error » renvoyé au modèle ?", None,
     ["Un argument obligatoire manquant", "Un outil demandé qui n'existe pas dans la liste",
      "Une ZeroDivisionError levée dans le code de l'outil", "Un argument du mauvais type"], [0, 1, 3],
     "Par défaut, les erreurs de validation des arguments et les outils inconnus sont renvoyés au modèle pour qu'il se corrige. Une exception levée par l'outil lui-même est propagée, sauf si handle_tool_errors le demande."),
    ("single", "Pourquoi les exemples n'appellent-ils pas bind_tools sur GenericFakeChatModel ?", None,
     ["Parce que bind_tools est déprécié", "Parce que bind_tools nécessite un checkpointer",
      "Parce que ToolNode appelle bind_tools automatiquement", "Parce que ce double de test ne le prend pas en charge (NotImplementedError)"], [3],
     "GenericFakeChatModel renvoie des messages écrits à l'avance et ne prend pas en charge bind_tools. Avec un vrai modèle, bind_tools est nécessaire pour qu'il connaisse les outils."),
    ("single", "Que se passe-t-il si l'on appelle invoke sans thread_id sur un graphe compilé avec un checkpointer ?", None,
     ["Un thread par défaut est créé", "Une erreur ValueError indique qu'une clé configurable est requise",
      "L'état n'est simplement pas sauvegardé", "Le graphe s'exécute deux fois"], [1],
     "Avec un checkpointer, la configuration doit désigner un thread : sans thread_id, LangGraph lève une ValueError qui liste les clés attendues."),
    ("true_false", "Avec un checkpointer et add_messages, il suffit d'envoyer le nouveau message à chaque appel : l'historique du thread est restauré automatiquement.", None,
     ["Vrai", "Faux"], [0],
     "L'état du thread est restauré depuis le dernier point de contrôle, puis le nouveau message y est ajouté par le réducteur add_messages."),
    ("single", "Après une exception dans un nœud, quel appel reprend l'exécution là où elle s'est arrêtée ?", None,
     ["app.invoke(None, config)", "app.invoke(entree_initiale, config)", "app.get_state(config)", "app.update_state(config, None)"], [0],
     "L'entrée None signifie « ne rien ajouter et continuer depuis le dernier point de contrôle ». Renvoyer l'entrée initiale relancerait le graphe depuis START avec cette entrée."),
    ("multiple", "Deux nœuds s'exécutent en parallèle ; l'un réussit, l'autre lève une exception. Qu'est-il vrai à la reprise, avec un checkpointer ?", None,
     ["Le nœud qui a réussi est réexécuté", "Les écritures du nœud qui a réussi ont été conservées",
      "Seul le nœud en échec est rejoué", "Il faut tout recommencer depuis START"], [1, 2],
     "Les écritures des tâches réussies d'une super-étape sont enregistrées (pending writes) : à la reprise, seul le nœud en échec s'exécute de nouveau."),
    ("single", "À quoi sert le paramètre retry_on de RetryPolicy ?", None,
     ["À fixer le nombre de tentatives", "À choisir les exceptions qui justifient une nouvelle tentative",
      "À choisir le nœud à rejouer", "À définir le délai d'expiration du nœud"], [1],
     "retry_on désigne les erreurs à réessayer (par exemple ConnectionError). On le limite aux erreurs passagères : réessayer une erreur de programmation ne fait que retarder l'échec."),
    ("single", "Que fait app.update_state(ancien.config, {\"taux\": 1.0}) ?", None,
     ["Elle crée un nouveau point de contrôle à partir de l'ancien, avec la valeur modifiée", "Elle réécrit le point de contrôle passé",
      "Elle supprime l'historique après ce point", "Elle exécute immédiatement la suite du graphe"], [0],
     "update_state crée une bifurcation : un nouveau point de contrôle, renvoyé sous forme de configuration. L'historique n'est pas réécrit et la suite ne s'exécute qu'avec invoke(None, nouvelle_config)."),
    ("single", "Dans quel ordre get_state_history renvoie-t-il les points de contrôle ?", None,
     ["Du plus ancien au plus récent", "Par ordre alphabétique des nœuds", "Du plus récent au plus ancien", "Dans un ordre aléatoire"], [2],
     "L'historique commence par le dernier point de contrôle et remonte jusqu'à l'entrée (étape -1). On y retrouve un point précis par son contenu, par exemple next == (\"calculer\",)."),
]

QUIZ_M4 = [
    ("single", "Que contient le résultat de invoke quand un nœud appelle interrupt(...) ?", None,
     ["Une clé \"__interrupt__\" listant des objets Interrupt dont value porte la valeur transmise", "Une exception GraphInterrupt à attraper",
      "Uniquement la valeur passée à interrupt", "Rien : invoke attend la réponse de l'humain"], [0],
     "invoke rend la main immédiatement avec l'état courant et une clé \"__interrupt__\" ; la valeur à présenter à l'humain se trouve dans l'attribut value de chaque Interrupt."),
    ("single", "Comment reprend-on un graphe suspendu par interrupt ?", None,
     ["app.invoke(reponse, config)", "app.update_state(config, reponse) uniquement",
      "app.invoke(Command(resume=reponse), config) sur le même thread", "En recompilant le graphe"], [2],
     "Command(resume=...) transmet la réponse ; dans le nœud, l'appel à interrupt renvoie cette valeur et l'exécution continue. Le thread doit être le même."),
    ("true_false", "À la reprise après un interrupt, le nœud continue exactement à la ligne où il s'était arrêté, sans réexécuter ce qui précède.", None,
     ["Vrai", "Faux"], [1],
     "Le nœud est réexécuté depuis sa première ligne ; cette fois, interrupt renvoie directement la valeur de reprise. Ce qui précède interrupt s'exécute donc deux fois."),
    ("multiple", "Quelles pratiques évitent les bogues liés à interrupt ?", None,
     ["Placer les effets extérieurs dans un nœud séparé, après la validation", "Entourer interrupt d'un try/except Exception par prudence",
      "Garder un ordre d'appels à interrupt stable d'une exécution à l'autre", "Valider la valeur de reprise comme une saisie utilisateur"], [0, 2, 3],
     "Un try/except Exception attrape l'exception interne GraphInterrupt et empêche l'interruption. Les trois autres pratiques protègent contre les effets en double, les réponses mal associées et les saisies invalides."),
    ("single", "À quoi servent interrupt_before et interrupt_after passés à compile() ?", None,
     ["À valider une décision métier dans le code du nœud", "À limiter le nombre de super-étapes",
      "À poser des points d'arrêt statiques, surtout pour le débogage", "À diffuser les événements en continu"], [2],
     "Ces options arrêtent le graphe avant ou après des nœuds donnés sans modifier leur code. Pour une validation métier, on préfère interrupt dans le nœud."),
    ("single", "Quel mode de stream diffuse la réponse d'un modèle de chat morceau par morceau ?", None,
     ["\"messages\"", "\"updates\"", "\"values\"", "\"custom\""], [0],
     "Le mode \"messages\" produit des couples (morceau, métadonnées) au fil de la génération ; les métadonnées indiquent le nœud d'origine (langgraph_node)."),
    ("single", "Que produit app.stream(entree, stream_mode=[\"updates\", \"custom\"]) ?", None,
     ["Deux itérateurs séparés", "Une erreur : un seul mode est autorisé", "Seulement les événements custom", "Des couples (mode, donnée)"], [3],
     "Avec une liste de modes, chaque élément est un couple dont le premier terme indique le mode d'origine."),
    ("single", "Dans un nœud, comment émet-on une donnée de progression vers le mode \"custom\" ?", None,
     ["print(...)", "get_stream_writer() puis appel de la fonction obtenue", "return {\"custom\": ...}", "interrupt(...)"], [1],
     "get_stream_writer(), du module langgraph.config, renvoie une fonction qui envoie n'importe quelle donnée dans le flux \"custom\"."),
    ("multiple", "Dans une architecture à superviseur, qu'est-il vrai ?", None,
     ["Un nœud central choisit l'agent suivant", "Chaque agent rend la main au superviseur",
      "Les agents doivent tous partager le même modèle", "Un compteur de tours borne les allers-retours"], [0, 1, 3],
     "Le superviseur centralise le routage, les agents lui rendent la main, et un compteur de tours évite les boucles. Chaque agent peut utiliser le modèle et les outils qui lui conviennent."),
    ("single", "Comment un nœud situé dans le sous-graphe d'un agent transfère-t-il la main à un autre agent du graphe parent ?", None,
     ["Command(goto=\"agent\")", "Send(\"agent\", etat)", "Command(graph=Command.PARENT, goto=\"agent\")", "interrupt(\"agent\")"], [2],
     "graph=Command.PARENT indique que la destination appartient au graphe parent. Côté parent, le paramètre destinations d'add_node déclare les cibles possibles du sous-graphe."),
]

QUIZ_M5 = [
    ("single", "Comment fait-on attendre un nœud jusqu'à la fin de trois branches parallèles b, c et d ?", None,
     ["add_edge([\"b\", \"c\", \"d\"], \"e\")",
      "Trois appels add_edge(\"b\", \"e\"), add_edge(\"c\", \"e\"), add_edge(\"d\", \"e\") suffisent toujours", "add_conditional_edges(\"e\", ...)", "En augmentant recursion_limit"], [0],
     "Une liste de sources dans add_edge exprime un regroupement (fan-in) : le nœud cible ne s'exécute qu'une fois, quand toutes les sources sont terminées."),
    ("single", "Que renvoie la fonction de routage qui lance un traitement par élément d'une liste ?", None,
     ["Une liste de noms de nœuds", "Un Command(goto=...)", "Une liste d'objets Send(nœud, données)", "Un dictionnaire de mises à jour"], [2],
     "Chaque Send lance une exécution du nœud cible avec ses propres données ; leur nombre dépend de l'état. C'est le schéma map-reduce."),
    ("single", "Quatre tâches lancées par Send écrivent toutes la clé analyses. Que faut-il pour que cela fonctionne ?", None,
     ["Rien de particulier", "Que les tâches s'exécutent l'une après l'autre",
      "Un checkpointer", "Un réducteur sur la clé analyses, par exemple operator.add"], [3],
     "Des mises à jour simultanées d'une même clé exigent un réducteur ; sans lui, LangGraph lève InvalidUpdateError."),
    ("true_false", "Dans une même super-étape, une branche parallèle voit immédiatement les écritures de ses voisines.", None,
     ["Vrai", "Faux"], [1],
     "Chaque branche lit l'état tel qu'il était au début de la super-étape. Les écritures ne sont combinées qu'à la fin de celle-ci, par les réducteurs."),
    ("single", "Quelle clé de configuration plafonne le nombre de tâches exécutées en même temps ?", None,
     ["recursion_limit", "thread_id", "max_concurrency", "durability"], [2],
     "max_concurrency limite la concurrence, utile pour respecter les limites de débit d'un fournisseur. recursion_limit borne le nombre de super-étapes."),
    ("multiple", "Que vérifie utilement un test de graphe avec des doubles de test ?", None,
     ["Le chemin suivi (liste des nœuds exécutés)", "L'état final",
      "La qualité des réponses d'un vrai modèle en production", "L'interruption puis la reprise d'un thread"], [0, 1, 3],
     "Les doubles de test vérifient la mécanique du graphe : chemin, état, interruptions. La qualité d'un vrai modèle s'évalue avec des jeux d'évaluation et des revues, pas avec un modèle factice."),
    ("single", "Pourquoi injecter le modèle (paramètre de la fonction qui construit le graphe) ?", None,
     ["Pour accélérer la compilation", "Pour éviter d'avoir à définir un état",
      "Parce que LangGraph l'exige", "Pour utiliser le double de test en test et le vrai modèle en production avec le même code"], [3],
     "L'injection de dépendance permet de tester exactement le code de production en remplaçant seulement le modèle."),
    ("single", "Pourquoi InMemorySaver ne convient-il pas à une application déployée sur plusieurs serveurs ?", None,
     ["Il est trop lent", "Les points de contrôle sont perdus au redémarrage et ne sont pas partagés entre serveurs",
      "Il ne gère pas les threads", "Il ne fonctionne qu'avec MessagesState"], [1],
     "Les points de contrôle vivent dans la mémoire d'un processus : une reprise arrivant sur un autre serveur ne trouve pas le thread. Il faut un checkpointer durable et partagé, par exemple PostgreSQL."),
    ("single", "Avec durability=\"exit\", que se passe-t-il ?", None,
     ["L'état n'est sauvegardé qu'à la sortie du graphe : pas d'historique intermédiaire", "L'état est sauvegardé après chaque super-étape",
      "Rien n'est jamais sauvegardé", "Le graphe s'arrête à la première erreur sans sauvegarde possible"], [0],
     "Le mode \"exit\" ne sauvegarde qu'à la fin (succès, erreur ou interruption) : c'est le plus rapide, mais on perd l'historique intermédiaire et tout est perdu si le processus est tué en cours."),
    ("multiple", "Dans le mini-projet, quels mécanismes empêchent d'envoyer deux fois la réponse à un client ?", None,
     ["L'envoi est isolé dans son propre nœud, après la validation", "Le nœud envoyer vérifie si un message a déjà été envoyé pour ce thread",
      "Le superviseur vérifie que « envoyé » n'est pas déjà dans le journal", "La limite de récursion"], [0, 1, 2],
     "L'envoi n'est pas rejoué avec la validation (nœud séparé), le superviseur ne l'appelle qu'une fois, et la vérification par identifiant de thread rend l'opération idempotente, même lors d'un rejeu. La limite de récursion n'a rien à voir avec les doublons."),
]
