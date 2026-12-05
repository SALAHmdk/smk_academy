"""Contenu de la formation « Agents IA » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content agents_ia`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Markdown : blocs ```python pour les exemples, ```text pour les sorties réelles (Python 3.13,
NumPy 2.x, scikit-learn 1.x), ```solution-python / ```solution-text pour les corrections.
Chaque bloc est autonome, déterministe et n'effectue aucun accès réseau.
Le « modèle » des exemples est un DOUBLE DE TEST local (règles fixes) qui produit des appels
d'outils au format JSON ; il est signalé comme tel à chaque fois. Le seul squelette d'appel à un
vrai fournisseur (module 1, leçon 2) n'est jamais appelé. Aucun prix ni nom de modèle n'est
présenté comme un fait actuel. La formation est écrite en Python pur, sans framework.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("agents_ia_m3_m5", _Path(__file__).with_name("agents_ia_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "agents-ia",
    "title": "Agents IA",
    "subtitle": "Des assistants capables d'agir avec des outils.",
    "description": (
        "Un agent IA est un programme dans lequel un modèle de langage choisit, en boucle, les outils à "
        "appeler pour atteindre un objectif. Vous écrirez une boucle d'agent en Python pur, concevrez des "
        "outils robustes, puis ajouterez planification, mémoire, recherche documentaire et coordination de "
        "plusieurs agents. La formation insiste sur ce qui rend un agent utilisable en production : "
        "évaluation sur des tâches de référence, garde-fous de sécurité, confirmation humaine, traces et "
        "supervision. Tous les exemples s'exécutent hors ligne grâce à un modèle simulé, clairement signalé."
    ),
    "category": "Intelligence artificielle",
    "category_slug": "intelligence-artificielle",
    "topic": "Agents IA",
    "cover_label": "AI",
    "level": "avance",
    "duration_minutes": 480,
    "objectives": [
        "Concevoir un agent outillé : boucle, outils, planification et mémoire",
        "Évaluer et sécuriser ses actions : tâches de référence, garde-fous, confirmation humaine",
        "Superviser un agent en production : traces, indicateurs et mise en service progressive",
    ],
    "prerequisites": [
        "Grands modèles de langage (LLM) : prompting, sorties JSON et utilisation d'outils",
        "Bonne pratique de Python (fonctions, dictionnaires, classes simples)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 40,
}

# ---------------------------------------------------------------------------
# Module 1 — Comprendre les agents
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Du modèle qui répond au système qui agit

Dans la formation « Grands modèles de langage (LLM) », vous avez appelé un modèle pour qu'il **réponde** : on lui envoie un texte, il renvoie un texte. Vous avez aussi vu l'**utilisation d'outils** (*function calling*) : le modèle peut demander à votre programme d'exécuter une fonction, puis rédiger sa réponse avec le résultat.

Un **agent** pousse cette idée plus loin. C'est un système dans lequel un modèle de langage :

1. reçoit un **objectif** (« résoudre le problème de facturation de ce client ») ;
2. **décide lui-même** quelle action entreprendre (consulter une base, calculer, créer un ticket…) ;
3. **observe** le résultat de cette action ;
4. recommence, jusqu'à juger l'objectif atteint ou jusqu'à ce qu'une limite l'arrête.

La différence avec un programme classique tient au point 2 : l'**enchaînement des étapes n'est pas écrit à l'avance** par le développeur, il est choisi pendant l'exécution par le modèle. C'est ce qui rend les agents souples… et ce qui les rend plus difficiles à tester et à sécuriser.

> Le mot « agent » est employé de façon très large dans les articles et les offres commerciales. Dans cette formation, il désigne précisément : **un modèle qui choisit, en boucle, des actions parmi des outils, sous le contrôle d'un programme**.

## La boucle percevoir – raisonner – agir

L'idée d'agent est bien plus ancienne que les LLM. En intelligence artificielle classique, un agent est tout système qui **perçoit** son environnement, **raisonne** sur ce qu'il perçoit et **agit** sur cet environnement, en boucle. Un thermostat en est la version la plus simple : ici, le « raisonnement » est une règle écrite à la main.

```python
# Un agent minimal, sans LLM : garder une pièce entre 19 et 21 °C
temperature = 17.0            # l'environnement (simulé)

def percevoir():
    return round(temperature, 1)

def raisonner(t):
    if t < 19:
        return "chauffer"
    if t > 21:
        return "ventiler"
    return "attendre"

def agir(action):
    global temperature
    effet = {"chauffer": 1.5, "ventiler": -1.0, "attendre": -0.3}
    temperature += effet[action]

for cycle in range(1, 8):
    t = percevoir()
    action = raisonner(t)
    agir(action)
    print(f"cycle {cycle} : perçu {t} °C -> {action}")
```

```text
cycle 1 : perçu 17.0 °C -> chauffer
cycle 2 : perçu 18.5 °C -> chauffer
cycle 3 : perçu 20.0 °C -> attendre
cycle 4 : perçu 19.7 °C -> attendre
cycle 5 : perçu 19.4 °C -> attendre
cycle 6 : perçu 19.1 °C -> attendre
cycle 7 : perçu 18.8 °C -> chauffer
```

Dans un agent LLM, la structure est identique, mais chaque étape change de nature :

| Étape | Thermostat | Agent LLM |
|---|---|---|
| Percevoir | lire un capteur | lire la conversation et les **résultats d'outils** |
| Raisonner | une règle `if` | le **modèle** choisit l'action suivante |
| Agir | allumer le chauffage | **appeler un outil** (fonction, API, base de données) |
| S'arrêter | jamais | réponse finale, ou limite d'étapes, de budget, d'erreurs |

## Les composants d'un agent

| Composant | Rôle | Où vous le retrouverez |
|---|---|---|
| Modèle | choisir l'action suivante et rédiger | tout au long de la formation |
| Instructions (prompt système) | objectif, règles, ton, limites | module 1 |
| Outils | agir sur le monde : lire, calculer, écrire | module 2 |
| Planification | découper un objectif en étapes | module 3 |
| Mémoire | garder le fil d'une conversation, retenir des faits | module 3 |
| Boucle d'orchestration | **votre code** : exécute, contrôle, arrête | modules 1 et 5 |
| Garde-fous et traces | permissions, confirmations, journal | module 5 |

Retenez surtout le rôle de la **boucle d'orchestration** : c'est un programme ordinaire, que vous écrivez et maîtrisez. Le modèle **propose** des actions ; votre code **décide** de les exécuter ou non.

## L'autonomie graduée

Il n'y a pas d'un côté les « simples appels » et de l'autre les « agents », mais un **continuum** : plus on laisse le modèle décider, plus le système est souple, et plus il faut de garde-fous.

| Niveau | Qui décide de l'enchaînement ? | Exemple |
|---|---|---|
| 0. Appel unique | le développeur | résumer un courriel |
| 1. Chaîne fixe (*workflow*) | le développeur, étapes figées | classer un message, puis rédiger une réponse type |
| 2. Routeur | le modèle choisit **une** branche parmi plusieurs | orienter vers « facturation » ou « technique » |
| 3. Agent outillé | le modèle choisit les outils **et leur ordre**, en boucle | diagnostiquer un problème client en consultant plusieurs sources |
| 4. Agent autonome de longue durée | le modèle se fixe des sous-objectifs sur de longues périodes | assistant qui traite une file de demandes sans supervision directe |

On distingue aussi la place de l'humain :

- **humain dans la boucle** (*human-in-the-loop*) : une personne valide certaines actions avant qu'elles soient exécutées ;
- **humain sur la boucle** (*human-on-the-loop*) : l'agent agit seul, une personne surveille et peut l'interrompre ;
- **humain hors de la boucle** : aucune supervision en temps réel. À réserver aux actions sans risque.

> Commencez toujours au niveau le plus bas qui résout le problème. Montez d'un niveau seulement quand vous pouvez **mesurer** le gain (module 4).

## Pourquoi chaque étape compte

Un agent enchaîne des étapes, et chacune peut échouer : mauvais choix d'outil, argument erroné, résultat mal interprété. Si l'on suppose, pour simplifier, que chaque étape réussit avec une probabilité `p` indépendamment des autres, la probabilité de réussir `n` étapes d'affilée vaut `p` puissance `n` :

```python
for p in (0.99, 0.95, 0.90):
    cases = "  ".join(f"{n:>2} étapes : {p ** n:6.1%}" for n in (1, 5, 10, 20))
    print(f"p = {p:.2f} | {cases}")
```

```text
p = 0.99 |  1 étapes :  99.0%   5 étapes :  95.1%  10 étapes :  90.4%  20 étapes :  81.8%
p = 0.95 |  1 étapes :  95.0%   5 étapes :  77.4%  10 étapes :  59.9%  20 étapes :  35.8%
p = 0.90 |  1 étapes :  90.0%   5 étapes :  59.0%  10 étapes :  34.9%  20 étapes :  12.2%
```

Avec 95 % de réussite par étape, une tâche de 20 étapes n'aboutit qu'environ une fois sur trois. L'hypothèse d'indépendance est simplificatrice (un agent peut aussi **corriger** une erreur à l'étape suivante), mais l'ordre de grandeur est parlant : **moins d'étapes et des étapes plus fiables** valent mieux qu'un agent très autonome.

## Quand ne pas utiliser d'agent

Un agent coûte plus cher (plusieurs appels au modèle par demande), répond plus lentement, se teste plus difficilement et ouvre davantage de risques. Préférez une solution plus simple dans les cas suivants :

| Situation | Meilleure option |
|---|---|
| Les étapes sont connues et toujours les mêmes | une chaîne fixe, voire un programme sans LLM |
| Le résultat doit être exactement reproductible (calcul de paie, facture) | du code déterministe |
| Une réponse en quelques centaines de millisecondes est exigée | un appel unique ou une règle |
| Les actions sont irréversibles et personne ne peut superviser | pas d'agent, ou confirmation humaine systématique |
| Vous n'avez aucun moyen de vérifier si la tâche est réussie | construisez d'abord l'évaluation |
| Le volume est énorme et le budget serré | chaîne fixe, modèle plus petit, règles |

À l'inverse, un agent se justifie quand le chemin vers la solution **varie d'une demande à l'autre**, que plusieurs sources ou outils doivent être combinés selon le cas, et que l'on peut **vérifier** le résultat ou faire valider les actions sensibles.

## Exemple : une chaîne fixe suffit souvent

Voici une demande courante traitée **sans** agent : la suite d'étapes est écrite par le développeur. Les fonctions `classer` et `repondre` pourraient chacune appeler un modèle ; ici ce sont des règles, pour rester exécutable.

```python
def classer(message):
    texte = message.lower()
    if "facture" in texte or "paiement" in texte:
        return "facturation"
    if "mot de passe" in texte or "connect" in texte:
        return "acces"
    return "autre"

REPONSES = {
    "facturation": "Vos factures sont disponibles dans Espace client > Factures.",
    "acces": "Utilisez le lien « Mot de passe oublié » sur la page de connexion.",
    "autre": "Votre demande est transmise à un conseiller.",
}

def repondre(message):                 # chaîne fixe : classer, puis répondre
    return REPONSES[classer(message)]

for m in ["Où trouver ma facture de mars ?", "Je n'arrive plus à me connecter", "Question sur l'API"]:
    print(f"{m:35} -> {repondre(m)}")
```

```text
Où trouver ma facture de mars ?     -> Vos factures sont disponibles dans Espace client > Factures.
Je n'arrive plus à me connecter     -> Utilisez le lien « Mot de passe oublié » sur la page de connexion.
Question sur l'API                  -> Votre demande est transmise à un conseiller.
```

Si 90 % de vos demandes se traitent ainsi, gardez cette chaîne et réservez un agent aux 10 % restants.

## À retenir

- Un **agent** est un système où un modèle choisit, **en boucle**, les actions (appels d'outils) à effectuer pour atteindre un objectif, puis s'arrête.
- La boucle **percevoir – raisonner – agir** existe depuis longtemps ; le LLM remplace l'étape « raisonner ».
- Le modèle **propose**, votre code d'orchestration **décide** : c'est là que se placent les contrôles.
- L'autonomie est **graduée** : appel unique, chaîne fixe, routeur, agent outillé, agent autonome. Choisissez le niveau le plus bas qui suffit.
- Les erreurs s'accumulent avec le nombre d'étapes : visez des étapes peu nombreuses et fiables.
- Pas d'agent quand le chemin est connu, que le résultat doit être exact et reproductible, ou que l'on ne sait pas mesurer la réussite.

## Exercices

### Exercice 1 — Agent ou pas ?

Pour chaque besoin, indiquez le niveau d'autonomie le plus adapté (appel unique, chaîne fixe, routeur, agent outillé) et justifiez en une phrase.

1. Traduire en anglais les fiches produits d'un catalogue.
2. Calculer chaque mois les commissions des commerciaux.
3. Aider un client dont l'imprimante ne s'allume plus, en consultant la documentation, l'historique de ses tickets et l'état de sa garantie selon le cas.
4. Orienter chaque courriel entrant vers l'un des quatre services de l'entreprise.

```solution-text
1. Appel unique (un appel par fiche) : la tâche est toujours la même et ne demande aucun outil.
2. Aucun LLM : un calcul de commissions doit être exact et reproductible, c'est du code classique.
3. Agent outillé : les sources à consulter et leur ordre dépendent du problème décrit par le client.
4. Routeur : le modèle choisit une branche parmi quatre ; la suite du traitement est fixe.
```

### Exercice 2 — Fiabilité par étape

Une équipe veut qu'une tâche de 8 étapes réussisse au moins 90 % du temps. Sous l'hypothèse simplificatrice d'étapes indépendantes, quelle fiabilité minimale faut-il pour chaque étape ?

```solution-python
objectif, n = 0.90, 8
p_min = objectif ** (1 / n)          # p ** n >= objectif  <=>  p >= objectif ** (1/n)
print(f"fiabilité minimale par étape : {p_min:.4f}")
print(f"vérification : {p_min ** n:.4f}")
```

```text
fiabilité minimale par étape : 0.9869
vérification : 0.9000
```

Chaque étape doit réussir dans environ 98,7 % des cas : c'est une exigence élevée, qui pousse à réduire le nombre d'étapes.

### Exercice 3 — Un thermostat qui s'arrête

Modifiez le thermostat pour qu'il **s'arrête** dès que la température perçue est restée dans l'intervalle [19 ; 21] pendant deux cycles consécutifs, avec au plus 10 cycles. Affichez la raison de l'arrêt.

```solution-python
temperature = 17.0

def raisonner(t):
    return "chauffer" if t < 19 else "ventiler" if t > 21 else "attendre"

effet = {"chauffer": 1.5, "ventiler": -1.0, "attendre": -0.3}
stables = 0
for cycle in range(1, 11):
    t = round(temperature, 1)
    stables = stables + 1 if 19 <= t <= 21 else 0
    if stables == 2:
        print(f"arrêt au cycle {cycle} : objectif atteint ({t} °C)")
        break
    temperature += effet[raisonner(t)]
else:
    print("arrêt : nombre maximal de cycles atteint")
```

```text
arrêt au cycle 4 : objectif atteint (19.7 °C)
```

Un agent sans condition d'arrêt claire tourne indéfiniment : c'est vrai pour un thermostat comme pour un agent LLM (leçon 3).
"""

M1_L2 = r"""
## Le contrat entre le modèle et votre programme

Un agent LLM repose sur un échange très codifié. À chaque tour, votre programme envoie au modèle :

- une **liste de messages** : instructions (`system`), demande de l'utilisateur (`user`), décisions précédentes du modèle (`assistant`) et résultats d'outils (`tool`) ;
- la **description des outils** disponibles (module 2).

Le modèle renvoie **soit** une réponse finale en texte, **soit** une demande d'appel d'outil. Dans cette formation, nous utilisons un format JSON volontairement simple :

```json
{"type": "appel_outil", "nom": "consulter_stock", "arguments": {"produit": "clavier"}}
```

```json
{"type": "reponse", "texte": "12 claviers sont en stock."}
```

Chaque fournisseur de modèles a son propre format (noms de champs, identifiants d'appels, plusieurs appels par réponse…), et ces formats évoluent. Les **concepts** restent les mêmes : il suffit d'une petite fonction de conversion entre le format du fournisseur et le vôtre.

## Le double de test : un « modèle » sans réseau

Pour écrire et tester la boucle, nous remplaçons le modèle par un **double de test** (*test double*) : une fonction locale, à règles fixes, qui reçoit les messages et renvoie une décision au même format JSON qu'un vrai modèle. Ce n'est **pas** de l'intelligence artificielle, et c'est voulu :

- le résultat est **déterministe** : la même entrée donne toujours la même sortie, donc les tests sont reproductibles ;
- il ne coûte rien et fonctionne **hors ligne** ;
- on peut lui faire produire exprès des comportements difficiles (argument invalide, boucle, injection) pour vérifier que la boucle y résiste.

Les équipes qui construisent de vrais agents font de même : leurs tests automatiques utilisent des doubles de test, et le vrai modèle n'est appelé que dans les évaluations (module 4).

## Une boucle d'agent complète

L'exemple suivant met en place une petite boutique : deux outils (`consulter_stock` et `consulter_prix`), un double de test qui les enchaîne selon les résultats obtenus, et la boucle d'orchestration.

```python
import json

# --- Outils : de simples fonctions Python ---------------------------------
STOCK = {"clavier": 12, "souris": 0, "ecran": 4}
PRIX = {"clavier": 39.9, "souris": 19.5, "ecran": 189.0}

def consulter_stock(produit):
    if produit not in STOCK:
        return {"erreur": f"produit inconnu : {produit}"}
    return {"produit": produit, "quantite": STOCK[produit]}

def consulter_prix(produit):
    if produit not in PRIX:
        return {"erreur": f"produit inconnu : {produit}"}
    return {"produit": produit, "prix_unitaire": PRIX[produit]}

OUTILS = {"consulter_stock": consulter_stock, "consulter_prix": consulter_prix}

# --- Double de test : règles fixes, AUCUN vrai modèle ----------------------
def modele_double(messages):
    question = messages[1]["content"]
    produit = next((p for p in STOCK if p in question), None)
    resultats = [json.loads(m["content"]) for m in messages if m["role"] == "tool"]
    if produit is None:
        decision = {"type": "reponse", "texte": "De quel produit parlez-vous ?"}
    elif not resultats:
        decision = {"type": "appel_outil", "nom": "consulter_stock", "arguments": {"produit": produit}}
    elif len(resultats) == 1 and resultats[0]["quantite"] == 0:
        decision = {"type": "reponse", "texte": f"Désolé, il n'y a plus de {produit} en stock."}
    elif len(resultats) == 1:
        decision = {"type": "appel_outil", "nom": "consulter_prix", "arguments": {"produit": produit}}
    else:
        q, p = resultats[0]["quantite"], resultats[1]["prix_unitaire"]
        decision = {"type": "reponse", "texte": f"Il reste {q} {produit}(s), à {p} € l'unité."}
    return json.dumps(decision, ensure_ascii=False)     # un vrai modèle renvoie aussi du texte

# --- Boucle d'orchestration : VOTRE code -----------------------------------
SYSTEME = "Vous êtes l'assistant d'une boutique. Utilisez les outils, n'inventez rien."

def executer_agent(question, max_etapes=5):
    messages = [{"role": "system", "content": SYSTEME}, {"role": "user", "content": question}]
    for etape in range(1, max_etapes + 1):
        decision = json.loads(modele_double(messages))           # 1. le modèle décide
        if decision["type"] == "reponse":                         # 2. réponse finale : fin
            print(f"  étape {etape} : réponse finale")
            return decision["texte"]
        nom, args = decision["nom"], decision["arguments"]        # 3. appel d'outil demandé
        if nom in OUTILS:
            resultat = OUTILS[nom](**args)
        else:
            resultat = {"erreur": f"outil inconnu : {nom}"}
        print(f"  étape {etape} : {nom}({args}) -> {resultat}")
        messages.append({"role": "assistant", "content": json.dumps(decision, ensure_ascii=False)})
        messages.append({"role": "tool", "content": json.dumps(resultat, ensure_ascii=False)})
    return "Arrêt : nombre maximal d'étapes atteint."

for q in ["Avez-vous des claviers ?", "Il me faut une souris.", "Bonjour"]:
    print(q)
    print("  =>", executer_agent(q))
```

```text
Avez-vous des claviers ?
  étape 1 : consulter_stock({'produit': 'clavier'}) -> {'produit': 'clavier', 'quantite': 12}
  étape 2 : consulter_prix({'produit': 'clavier'}) -> {'produit': 'clavier', 'prix_unitaire': 39.9}
  étape 3 : réponse finale
  => Il reste 12 clavier(s), à 39.9 € l'unité.
Il me faut une souris.
  étape 1 : consulter_stock({'produit': 'souris'}) -> {'produit': 'souris', 'quantite': 0}
  étape 2 : réponse finale
  => Désolé, il n'y a plus de souris en stock.
Bonjour
  étape 1 : réponse finale
  => De quel produit parlez-vous ?
```

Observez le déroulement : pour les claviers, le double demande le stock, **observe** qu'il y en a, demande le prix, puis répond. Pour les souris, il observe un stock nul et s'arrête plus tôt. Le chemin dépend des **observations** : c'est la marque d'un agent, même minuscule.

## Les quatre responsabilités de la boucle

| Responsabilité | Dans le code ci-dessus | Amélioré dans |
|---|---|---|
| Transmettre le contexte au modèle | liste `messages` complétée à chaque tour | module 3 (mémoire) |
| N'exécuter que des outils autorisés | `if nom in OUTILS` (liste blanche) | module 5 (permissions) |
| Renvoyer **tous** les résultats, y compris les erreurs | messages `tool`, erreurs en JSON | module 2 |
| S'arrêter | réponse finale ou `max_etapes` | leçon suivante |

> Point faible volontaire : les arguments proposés par le modèle sont passés tels quels à la fonction (`**args`). Un argument manquant ou inattendu ferait planter le programme. Le module 2 corrige cela avec une validation systématique.

## Où brancher un vrai modèle

Pour passer du double de test à un vrai LLM, on remplace **une seule fonction** : `modele_double`. Le bloc ci-dessous montre un squelette générique. **Il n'est pas exécuté dans cette formation** : la fonction `modele_reel` n'est jamais appelée, l'adresse `api.fournisseur.example` est fictive, et les noms de champs sont à adapter à la documentation de votre fournisseur.

```python
# SQUELETTE NON EXÉCUTÉ : aucune requête n'est envoyée dans cette formation.
import json
import os
import urllib.request

def modele_reel(messages, schemas_outils):
    corps = {
        "model": os.environ.get("NOM_DU_MODELE", "a-definir"),  # choisi par configuration
        "messages": messages,
        "tools": schemas_outils,
        "max_tokens": 1024,
    }
    requete = urllib.request.Request(
        "https://api.fournisseur.example/v1/messages",           # adresse fictive
        data=json.dumps(corps).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + os.environ["CLE_API_LLM"]},  # jamais de clé dans le code
    )
    with urllib.request.urlopen(requete, timeout=30) as reponse:
        brut = json.load(reponse)
    return json.dumps(convertir(brut), ensure_ascii=False)

def convertir(brut):
    # Traduit le format du fournisseur vers {"type": "appel_outil" | "reponse", ...}.
    # À écrire d'après la documentation du fournisseur choisi.
    raise NotImplementedError
```

Tout le reste (boucle, outils, validation, garde-fous, traces, évaluation) **ne change pas**. C'est l'intérêt de construire l'agent autour d'un contrat clair : vous pouvez changer de fournisseur ou de modèle, ou revenir au double de test pour les tests automatiques, sans réécrire l'application.

## Et les frameworks ?

Des bibliothèques comme LangChain ou LangGraph (voir les formations correspondantes de SMK Academy) fournissent toutes faites la boucle, les conversions de formats et la gestion de l'état. Elles font gagner du temps, mais elles reposent sur les mêmes mécanismes que ceux que vous écrivez ici. Les avoir codés une fois en Python pur vous permettra de comprendre ce qu'elles font, de les déboguer et de juger quand elles sont utiles.

## À retenir

- À chaque tour, le programme envoie des **messages** et la description des **outils** ; le modèle renvoie une **réponse finale** ou une **demande d'appel d'outil**.
- Un **double de test** est un faux modèle déterministe : il rend la boucle testable, gratuite et reproductible.
- La boucle d'orchestration exécute l'outil demandé, ajoute le **résultat** aux messages et rappelle le modèle, jusqu'à la réponse finale ou une limite.
- Le chemin suivi dépend des **observations** : c'est ce qui distingue un agent d'une chaîne fixe.
- Brancher un vrai modèle revient à remplacer **une fonction** et à convertir son format de réponse.

## Exercices

### Exercice 1 — Un troisième outil

Ajoutez un outil `calculer_total(produit, quantite)` qui renvoie le prix total arrondi au centime, ou une erreur si la quantité demandée dépasse le stock. Testez-le directement, sans la boucle.

```solution-python
STOCK = {"clavier": 12, "souris": 0, "ecran": 4}
PRIX = {"clavier": 39.9, "souris": 19.5, "ecran": 189.0}

def calculer_total(produit, quantite):
    if produit not in PRIX:
        return {"erreur": f"produit inconnu : {produit}"}
    if quantite > STOCK[produit]:
        return {"erreur": f"stock insuffisant : {STOCK[produit]} disponible(s)"}
    return {"produit": produit, "quantite": quantite, "total": round(PRIX[produit] * quantite, 2)}

print(calculer_total("clavier", 3))
print(calculer_total("ecran", 5))
print(calculer_total("tapis", 1))
```

```text
{'produit': 'clavier', 'quantite': 3, 'total': 119.7}
{'erreur': 'stock insuffisant : 4 disponible(s)'}
{'erreur': 'produit inconnu : tapis'}
```

### Exercice 2 — Un modèle qui ne s'arrête jamais

Écrivez un double de test `modele_bavard` qui demande **toujours** `consulter_stock` pour le clavier, et vérifiez que la boucle s'arrête grâce à `max_etapes=3`. Comptez les appels d'outils effectués.

```solution-python
import json

def consulter_stock(produit):
    return {"produit": produit, "quantite": 12}

def modele_bavard(messages):           # double de test volontairement défaillant
    return json.dumps({"type": "appel_outil", "nom": "consulter_stock", "arguments": {"produit": "clavier"}})

def executer_agent(question, max_etapes=3):
    messages = [{"role": "user", "content": question}]
    appels = 0
    for _ in range(max_etapes):
        decision = json.loads(modele_bavard(messages))
        if decision["type"] == "reponse":
            return decision["texte"], appels
        resultat = consulter_stock(**decision["arguments"])
        appels += 1
        messages += [{"role": "assistant", "content": json.dumps(decision)},
                     {"role": "tool", "content": json.dumps(resultat)}]
    return "Arrêt : nombre maximal d'étapes atteint.", appels

print(executer_agent("Des claviers ?"))
```

```text
("Arrêt : nombre maximal d'étapes atteint.", 3)
```

### Exercice 3 — Pourquoi un double de test ?

Citez trois raisons de tester la boucle d'un agent avec un double de test plutôt qu'avec un vrai modèle, et une chose que le double de test ne permet **pas** de vérifier.

```solution-text
Avantages : 1) résultats déterministes, donc des tests reproductibles qui échouent pour une
raison précise ; 2) aucun coût ni réseau, donc des tests rapides lancés à chaque modification ;
3) on provoque à volonté les cas difficiles (argument invalide, outil inconnu, boucle infinie,
texte malveillant) pour vérifier les protections de la boucle.
Limite : le double ne dit rien de la qualité des décisions d'un vrai modèle (choix des outils,
pertinence des réponses). Cela se mesure par une évaluation sur des tâches de référence avec
le vrai modèle (module 4).
```
"""

M1_L3 = r"""
## Pourquoi un agent doit savoir s'arrêter

Dans la leçon précédente, la boucle s'arrêtait dans deux cas : le modèle donnait une réponse finale, ou le nombre maximal d'étapes était atteint. En pratique, il faut davantage de **conditions d'arrêt**, car un agent peut :

- **tourner en rond** : rappeler le même outil avec les mêmes arguments en espérant un autre résultat ;
- **s'enliser dans les erreurs** : enchaîner des appels invalides sans progresser ;
- **consommer trop** : chaque tour renvoie tout l'historique au modèle, donc le volume de texte (et la facture) grandit à chaque étape ;
- **durer trop longtemps** pour l'utilisateur qui attend.

| Condition d'arrêt | Ce qu'elle protège | Réaction conseillée |
|---|---|---|
| Réponse finale | — (fin normale) | renvoyer la réponse |
| Nombre maximal d'étapes | boucle infinie | réponse prudente + transfert à un humain |
| Appel identique répété | « tourner en rond » | arrêter ou signaler au modèle |
| Erreurs consécutives | enlisement | arrêter, journaliser |
| Budget (volume de texte, coût) | facture | arrêter, alerter |
| Délai total | attente de l'utilisateur | réponse partielle |

## L'état de l'agent

Pour appliquer ces règles, la boucle tient à jour un **état** : nombre d'étapes, d'appels, d'erreurs consécutives, volume de texte envoyé, et la liste des appels déjà faits. Une `dataclass` (classe de données) suffit.

Le volume de texte est mesuré ici en **caractères** : c'est une approximation. Les fournisseurs facturent en **jetons** (*tokens*), dont le nombre dépend du tokeniseur de chaque modèle ; en production, utilisez le décompte renvoyé par l'API.

```python
import json
from dataclasses import dataclass, field

@dataclass
class Limites:
    max_etapes: int = 6
    max_caracteres: int = 3000
    max_erreurs_consecutives: int = 2

@dataclass
class Etat:
    etapes: int = 0
    caracteres: int = 0
    erreurs_consecutives: int = 0
    deja_faits: set = field(default_factory=set)

def signature(nom, args):
    return nom + json.dumps(args, sort_keys=True)   # même appel = même signature

def verifier(etat, limites, nom, args):
    if etat.etapes >= limites.max_etapes:
        return "nombre maximal d'étapes atteint"
    if etat.caracteres > limites.max_caracteres:
        return "budget de texte dépassé"
    if etat.erreurs_consecutives >= limites.max_erreurs_consecutives:
        return "trop d'erreurs consécutives"
    if signature(nom, args) in etat.deja_faits:
        return f"appel répété à l'identique : {nom}{args}"
    return None

# Un outil et deux doubles de test volontairement défaillants
def rechercher(requete):
    if not requete.strip():
        return {"erreur": "requête vide"}
    return {"resultats": [f"article sur « {requete} »"]}

def double_qui_tourne_en_rond(messages):
    return {"type": "appel_outil", "nom": "rechercher", "arguments": {"requete": "facture"}}

def double_qui_se_trompe(messages):
    return {"type": "appel_outil", "nom": "rechercher", "arguments": {"requete": " " * len(messages)}}

def executer(modele, question, limites=Limites()):
    etat = Etat()
    messages = [{"role": "user", "content": question}]
    while True:
        decision = modele(messages)
        if decision["type"] == "reponse":
            return decision["texte"]
        nom, args = decision["nom"], decision["arguments"]
        raison = verifier(etat, limites, nom, args)
        if raison:
            return f"ARRÊT après {etat.etapes} étape(s) : {raison}"
        resultat = rechercher(**args)
        etat.etapes += 1
        etat.deja_faits.add(signature(nom, args))
        etat.erreurs_consecutives = etat.erreurs_consecutives + 1 if "erreur" in resultat else 0
        messages += [{"role": "assistant", "content": json.dumps(decision)},
                     {"role": "tool", "content": json.dumps(resultat, ensure_ascii=False)}]
        etat.caracteres = sum(len(m["content"]) for m in messages)

print(executer(double_qui_tourne_en_rond, "Où est ma facture ?"))
print(executer(double_qui_se_trompe, "Où est ma facture ?"))
```

```text
ARRÊT après 1 étape(s) : appel répété à l'identique : rechercher{'requete': 'facture'}
ARRÊT après 2 étape(s) : trop d'erreurs consécutives
```

Le premier double est arrêté dès qu'il répète un appel identique ; le second après deux erreurs consécutives. Sans ces règles, les deux auraient consommé les six étapes autorisées.

> Arrêter un appel répété n'est pas toujours la bonne réaction : relire l'état d'une commande après avoir lancé une action peut légitimement donner un autre résultat. Une variante consiste à **renvoyer au modèle** un message d'erreur (« vous avez déjà fait cet appel, voici son résultat ») et à n'arrêter qu'à la répétition suivante.

## La croissance du contexte

À chaque étape, la boucle renvoie au modèle **tout** l'historique. Le volume envoyé croît donc à chaque tour, et le volume **cumulé** sur toute la tâche croît encore plus vite. Calculons-le pour des messages de taille fixe :

```python
taille_initiale = 800       # caractères : instructions + description des outils + question
par_etape = 300             # caractères ajoutés à chaque étape (décision + résultat d'outil)

cumul = 0
for etape in range(1, 9):
    envoye = taille_initiale + (etape - 1) * par_etape
    cumul += envoye
    if etape in (1, 2, 4, 8):
        print(f"étape {etape} : {envoye:5} caractères envoyés, cumul {cumul:6}")
```

```text
étape 1 :   800 caractères envoyés, cumul    800
étape 2 :  1100 caractères envoyés, cumul   1900
étape 4 :  1700 caractères envoyés, cumul   5000
étape 8 :  2900 caractères envoyés, cumul  14800
```

Doubler le nombre d'étapes (de 4 à 8) fait bien plus que doubler le volume total envoyé : ici, on passe de 5 000 à 14 800 caractères. C'est pourquoi les limites d'étapes sont aussi des **limites de coût**, et pourquoi le module 3 aborde la gestion de la mémoire courte.

## Plusieurs appels dans une même réponse

Beaucoup de modèles peuvent demander **plusieurs outils à la fois** quand les appels sont indépendants (par exemple le stock de deux produits). Chaque appel porte alors un **identifiant**, et chaque résultat doit rappeler l'identifiant de l'appel auquel il répond, pour que le modèle ne les confonde pas.

```python
import json

STOCK = {"clavier": 12, "ecran": 4}

def consulter_stock(produit):
    return {"produit": produit, "quantite": STOCK.get(produit, 0)}

# Réponse d'un double de test demandant deux appels indépendants
decision = {"type": "appel_outil", "appels": [
    {"id": "appel_1", "nom": "consulter_stock", "arguments": {"produit": "clavier"}},
    {"id": "appel_2", "nom": "consulter_stock", "arguments": {"produit": "ecran"}},
]}

messages = [{"role": "assistant", "content": json.dumps(decision)}]
for appel in decision["appels"]:                     # on exécute TOUS les appels…
    resultat = consulter_stock(**appel["arguments"])
    messages.append({"role": "tool", "id_appel": appel["id"],   # …et on relie chaque résultat
                     "content": json.dumps(resultat)})

for m in messages[1:]:
    print(m["id_appel"], "->", m["content"])
```

```text
appel_1 -> {"produit": "clavier", "quantite": 12}
appel_2 -> {"produit": "ecran", "quantite": 4}
```

Exécuter les appels un par un (comme ici) est le plus simple et le plus sûr. On peut les exécuter en parallèle (threads, `asyncio`) pour gagner du temps, à condition qu'ils soient réellement indépendants et en **lecture seule** : deux actions d'écriture lancées en même temps peuvent se gêner.

## Que répondre quand on s'arrête ?

Un arrêt sur limite ne doit pas laisser l'utilisateur sans réponse. Prévoyez un message honnête, qui ne présente pas comme résolu ce qui ne l'est pas :

| Raison | Exemple de réponse |
|---|---|
| Étapes ou délai | « Je n'ai pas pu terminer l'analyse. J'ai transmis votre demande à un conseiller. » |
| Erreurs d'outils | « Un service est momentanément indisponible. Votre demande est enregistrée. » |
| Budget | réponse partielle avec ce qui a été trouvé, et alerte pour l'équipe |

Et **journalisez** chaque arrêt anormal avec sa raison : un taux d'arrêts sur limite qui augmente est un excellent signal d'alerte (module 5).

## À retenir

- Un agent doit avoir **plusieurs conditions d'arrêt** : réponse finale, étapes, appels répétés, erreurs consécutives, budget, délai.
- La boucle tient un **état** (compteurs, appels déjà faits) qu'elle consulte **avant** chaque exécution d'outil.
- Le contexte renvoyé au modèle grandit à chaque étape : le volume cumulé, donc le coût, croît plus vite que le nombre d'étapes.
- Les appels multiples portent des **identifiants** ; chaque résultat rappelle l'identifiant de son appel.
- Un arrêt sur limite produit une réponse honnête, un éventuel transfert à un humain, et une entrée de journal.

## Exercices

### Exercice 1 — Une limite de durée

Ajoutez une condition d'arrêt sur la **durée totale**. Pour rester déterministe, simulez l'horloge : chaque appel d'outil « dure » un nombre de secondes donné par la liste `durees = [2.0, 3.5, 4.0, 1.0]`, et la limite est de 8 secondes. Affichez après combien d'étapes l'agent s'arrête.

```solution-python
durees = [2.0, 3.5, 4.0, 1.0]
limite = 8.0
ecoule = 0.0
for etape, duree in enumerate(durees, start=1):
    if ecoule >= limite:
        print(f"arrêt avant l'étape {etape} : {ecoule} s écoulées")
        break
    ecoule += duree
    print(f"étape {etape} terminée, {ecoule} s écoulées")
else:
    print("toutes les étapes ont été exécutées")
```

```text
étape 1 terminée, 2.0 s écoulées
étape 2 terminée, 5.5 s écoulées
étape 3 terminée, 9.5 s écoulées
arrêt avant l'étape 4 : 9.5 s écoulées
```

La limite est vérifiée **avant** chaque étape : une étape commencée sous la limite peut la dépasser. En production, on ajoute donc aussi un délai maximal **par appel** d'outil.

### Exercice 2 — Signature des appels

Pourquoi la fonction `signature` utilise-t-elle `json.dumps(args, sort_keys=True)` plutôt que `str(args)` ? Vérifiez-le sur deux dictionnaires contenant les mêmes paires dans un ordre différent.

```solution-python
import json

a = {"produit": "clavier", "magasin": "Lyon"}
b = {"magasin": "Lyon", "produit": "clavier"}
print(str(a) == str(b))
print(json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True))
```

```text
False
True
```

`str` conserve l'ordre d'insertion des clés : deux appels identiques écrits dans un ordre différent ne seraient pas reconnus. `sort_keys=True` donne une représentation unique.

### Exercice 3 — Choisir les limites

Une équipe fixe `max_etapes = 50` « pour ne jamais bloquer l'agent ». Les tâches réussies de son jeu de test utilisent entre 2 et 6 étapes. Que lui conseillez-vous ?

```solution-text
Une limite de 50 étapes ne protège presque de rien : un agent qui tourne en rond consommera
50 appels au modèle, avec un historique de plus en plus long, avant d'être arrêté.
Comme les tâches réussies utilisent au plus 6 étapes, une limite de l'ordre de 10 laisse
une marge confortable. Il faut ensuite mesurer : si des tâches légitimes atteignent la limite,
on l'ajuste ; sinon, chaque arrêt sur limite signale un comportement anormal à examiner.
On complète par la détection des appels répétés et une limite d'erreurs consécutives.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Concevoir des outils
# ---------------------------------------------------------------------------
M2_L1 = r"""
## L'outil, interface entre le modèle et votre système

Le modèle ne voit jamais le code de vos outils. Il ne connaît que ce que vous lui **décrivez** : un nom, une description et un schéma de paramètres. De la qualité de cette description dépendent trois choses : le modèle choisit-il le **bon outil**, au **bon moment**, avec les **bons arguments** ?

Concevoir un outil pour un agent, c'est donc concevoir une **API pour un utilisateur un peu particulier** : très rapide, qui lit attentivement la documentation, mais qui ne peut pas vous poser de question et qui se trompe parfois.

## Anatomie d'une description d'outil

Le format le plus répandu décrit les paramètres avec **JSON Schema**, un vocabulaire standard pour décrire la forme d'un document JSON (types, champs obligatoires, valeurs permises).

```json
{
  "name": "rechercher_aide",
  "description": "Recherche des articles du centre d'aide à partir de mots-clés. À utiliser pour toute question sur le fonctionnement du logiciel. Ne contient aucune donnée propre à un client.",
  "parameters": {
    "type": "object",
    "properties": {
      "requete": {"type": "string", "description": "mots-clés en français, par exemple « export PDF facture »"},
      "nb_resultats": {"type": "integer", "minimum": 1, "maximum": 5, "default": 3}
    },
    "required": ["requete"],
    "additionalProperties": false
  }
}
```

| Élément | Conseil |
|---|---|
| Nom | verbe + objet, explicite : `rechercher_aide`, `creer_ticket`, pas `outil2` ni `aide` |
| Description | **ce que fait** l'outil, **quand** l'utiliser, **quand ne pas** l'utiliser, ce qu'il renvoie |
| Paramètres | types précis, description et exemple pour chacun, `enum` quand les valeurs sont limitées |
| Obligatoires | uniquement ce qui est vraiment indispensable ; des valeurs par défaut pour le reste |
| `additionalProperties: false` | refuse les paramètres inventés par le modèle |

## Bonnes et mauvaises descriptions

| Mauvais | Pourquoi | Meilleur |
|---|---|---|
| `"description": "Gère les tickets"` | trop vague : créer ? lire ? fermer ? | « Crée un ticket de support pour le client connecté. À utiliser seulement quand la base d'aide ne résout pas le problème. Renvoie le numéro du ticket. » |
| paramètre `date` de type `string`, sans précision | `15/03`, `mars`, `2027-03-15` ? | « date au format AAAA-MM-JJ, par exemple 2027-03-15 » |
| paramètre `client_id` | le modèle pourrait viser un autre client | ne pas l'exposer : l'application connaît le client connecté |
| `priorite` de type `string` | valeurs inventées (« urgente !!! ») | `enum: ["basse", "normale", "haute"]` |

Le troisième cas est essentiel pour la sécurité : **ne demandez jamais au modèle une information que l'application connaît déjà** (identité de l'utilisateur, droits, identifiant de session). Sinon, un texte malveillant pourrait l'amener à fournir une autre valeur.

## Générer le schéma à partir du code

Écrire les schémas à la main entraîne des écarts entre la description et la fonction réelle. Une solution courante consiste à **générer le schéma à partir de la signature Python** : nom de la fonction, annotations de type, valeurs par défaut. Le module `inspect` de la bibliothèque standard fournit ces informations.

```python
import inspect
import json
from typing import Literal, get_args, get_origin

TYPES = {str: "string", int: "integer", float: "number", bool: "boolean"}
REGISTRE = {}

def outil(description, **aides):
    # Décorateur : enregistre la fonction et construit son schéma JSON.
    def enregistrer(fonction):
        proprietes, requis = {}, []
        for nom, p in inspect.signature(fonction).parameters.items():
            if get_origin(p.annotation) is Literal:
                prop = {"type": "string", "enum": list(get_args(p.annotation))}
            else:
                prop = {"type": TYPES[p.annotation]}
            if nom in aides:
                prop["description"] = aides[nom]
            if p.default is inspect.Parameter.empty:
                requis.append(nom)
            else:
                prop["default"] = p.default
            proprietes[nom] = prop
        REGISTRE[fonction.__name__] = {"fonction": fonction, "schema": {
            "name": fonction.__name__, "description": description,
            "parameters": {"type": "object", "properties": proprietes,
                           "required": requis, "additionalProperties": False}}}
        return fonction
    return enregistrer

@outil("Recherche des articles du centre d'aide. À utiliser pour les questions sur le logiciel.",
       requete="mots-clés en français", nb_resultats="nombre d'articles, de 1 à 5")
def rechercher_aide(requete: str, nb_resultats: int = 3):
    return {"articles": []}

@outil("Change la priorité d'un ticket existant du client connecté.",
       numero="numéro du ticket, par exemple T-1024")
def changer_priorite(numero: str, priorite: Literal["basse", "normale", "haute"]):
    return {"numero": numero, "priorite": priorite}

print(sorted(REGISTRE))
print(json.dumps(REGISTRE["changer_priorite"]["schema"], indent=2, ensure_ascii=False))
```

```text
['changer_priorite', 'rechercher_aide']
{
  "name": "changer_priorite",
  "description": "Change la priorité d'un ticket existant du client connecté.",
  "parameters": {
    "type": "object",
    "properties": {
      "numero": {
        "type": "string",
        "description": "numéro du ticket, par exemple T-1024"
      },
      "priorite": {
        "type": "string",
        "enum": [
          "basse",
          "normale",
          "haute"
        ]
      }
    },
    "required": [
      "numero",
      "priorite"
    ],
    "additionalProperties": false
  }
}
```

Le registre contient à la fois la **fonction** à exécuter et le **schéma** à envoyer au modèle : ils ne peuvent plus diverger. Les frameworks d'agents proposent ce mécanisme sous diverses formes ; le principe est celui-ci.

## La bonne granularité

Combien d'outils, et de quelle taille ?

- **Trop généraux** (`executer_sql`, `appeler_api(url)`) : puissants mais dangereux et difficiles à utiliser correctement. Le modèle doit connaître votre schéma de base de données ou vos adresses internes.
- **Trop nombreux et trop fins** (`lire_nom_client`, `lire_email_client`, `lire_ville_client`…) : le modèle hésite entre des outils proches, la description de tous les outils alourdit chaque appel, et il faut plus d'étapes.
- **Le bon niveau** : un outil par **intention métier** (« consulter les factures du client », « créer un ticket »), qui renvoie directement ce dont le modèle a besoin pour l'étape suivante.

> Si vous hésitez vous-même entre deux outils pour une demande donnée, le modèle hésitera aussi. Fusionnez-les ou précisez leurs descriptions.

## Concevoir le résultat d'un outil

Le résultat est lu par le modèle : il doit être **court, structuré et utile pour la suite**.

- Renvoyez du JSON avec des noms de champs explicites (`"montant_ttc"` plutôt que `"m"`).
- Incluez les **identifiants** dont l'étape suivante aura besoin (numéro de ticket, identifiant d'article pour citer la source).
- Limitez la taille : 5 articles résumés plutôt que 200 lignes brutes (leçon 3).
- En cas d'échec, renvoyez une **erreur explicite et exploitable** : « date au format AAAA-MM-JJ attendue » plutôt que « Erreur 42 » (leçon 2).
- Ne renvoyez pas de données inutiles ou sensibles : tout ce que vous renvoyez entre dans le contexte du modèle, et peut se retrouver dans sa réponse.

## À retenir

- Le modèle ne connaît vos outils que par leur **nom**, leur **description** et leur **schéma** : soignez-les comme une documentation.
- Une bonne description dit **quoi**, **quand**, **quand ne pas** et **ce qui est renvoyé** ; chaque paramètre a un type précis, une description et, si possible, un `enum`.
- Ne faites jamais fournir par le modèle ce que l'application connaît (identité, droits).
- Générer le schéma à partir de la signature évite les écarts entre description et code.
- Un outil par intention métier ; des résultats courts, structurés, avec les identifiants utiles.

## Exercices

### Exercice 1 — Réécrire une description

Améliorez cet outil : nom `ticket`, description « tickets », paramètres `id` (string), `txt` (string), `urgent` (string), `user` (string).

```solution-text
Nom : creer_ticket
Description : « Crée un ticket de support pour le client connecté quand la base d'aide ne
permet pas de résoudre son problème. Demande une confirmation à l'utilisateur avant création.
Renvoie le numéro du ticket (par exemple T-1024). Ne pas utiliser pour une simple question. »
Paramètres :
- sujet (string, obligatoire) : résumé du problème en une phrase ;
- description (string, obligatoire) : détails utiles (messages d'erreur, étapes déjà tentées) ;
- priorite (string, enum ["basse", "normale", "haute"], par défaut "normale").
Supprimés : id (attribué par le système), user (connu de l'application : le demander au
modèle permettrait de créer un ticket au nom d'un autre client).
additionalProperties: false.
```

### Exercice 2 — Un contrôle automatique des descriptions

Écrivez une fonction `controler(schema)` qui renvoie la liste des problèmes d'un schéma : description de moins de 40 caractères, paramètre sans description, absence de `additionalProperties: false`. Testez-la sur un schéma défaillant.

```solution-python
def controler(schema):
    problemes = []
    if len(schema.get("description", "")) < 40:
        problemes.append("description trop courte")
    params = schema["parameters"]
    for nom, prop in params["properties"].items():
        if "description" not in prop and "enum" not in prop:
            problemes.append(f"paramètre sans description : {nom}")
    if params.get("additionalProperties") is not False:
        problemes.append("additionalProperties: false absent")
    return problemes

schema = {"name": "ticket", "description": "tickets",
          "parameters": {"type": "object", "properties": {"txt": {"type": "string"},
                         "priorite": {"type": "string", "enum": ["basse", "haute"]}}}}
for p in controler(schema):
    print("-", p)
```

```text
- description trop courte
- paramètre sans description : txt
- additionalProperties: false absent
```

Ce type de contrôle peut tourner dans les tests automatiques du projet, à chaque ajout d'outil.

### Exercice 3 — Granularité

Une équipe expose 14 outils de lecture sur le client (`lire_nom`, `lire_adresse`, `lire_forfait`, `lire_date_inscription`…). Les traces montrent des agents qui enchaînent 6 à 8 appels pour répondre à « quel est mon forfait et depuis quand ? ». Que proposez-vous ?

```solution-text
Regrouper ces lectures en un outil par intention, par exemple consulter_abonnement(), qui
renvoie en un seul appel le forfait, la date de début, l'échéance et les options du client
connecté (sans paramètre d'identité : l'application connaît le client). La question se traite
alors en une étape, la liste d'outils envoyée au modèle est plus courte et le risque de
confusion entre outils proches disparaît. On vérifie le gain sur le jeu de tâches de référence
(nombre d'étapes et taux de réussite avant et après).
```
"""

M2_L2 = r"""
## Les arguments du modèle sont des données non fiables

Les arguments d'un appel d'outil sont **générés** par le modèle. Ils peuvent être absents, mal typés, hors des valeurs permises, ou orientés par un texte malveillant lu plus tôt dans la conversation. Même si les fournisseurs proposent des modes qui imposent un schéma, votre code doit **valider chaque appel** avant de l'exécuter, exactement comme une saisie dans un formulaire web.

La validation a deux objectifs :

1. **protéger** le système : ne jamais exécuter un appel incorrect ou dangereux ;
2. **aider le modèle à se corriger** : un message d'erreur précis, renvoyé comme résultat d'outil, lui permet de reformuler l'appel au tour suivant.

## Un validateur minimal

En production, on utilise une bibliothèque de validation JSON Schema ou des classes de validation. Pour comprendre le mécanisme, en voici un sous-ensemble écrit en Python pur : types, champs obligatoires, paramètres inconnus, `enum`, motif (`pattern`), bornes numériques.

```python
import re

PYTHON = {"string": str, "integer": int, "number": (int, float), "boolean": bool}

def valider(args, schema):
    if not isinstance(args, dict):
        return ["les arguments doivent former un objet JSON"]
    erreurs, props = [], schema["properties"]
    for nom in schema.get("required", []):
        if nom not in args:
            erreurs.append(f"paramètre obligatoire manquant : {nom}")
    for nom, valeur in args.items():
        if nom not in props:
            erreurs.append(f"paramètre inconnu : {nom}")
            continue
        regle = props[nom]
        mauvais_type = not isinstance(valeur, PYTHON[regle["type"]])
        if isinstance(valeur, bool) and regle["type"] != "boolean":
            mauvais_type = True              # en Python, True est aussi un int
        if mauvais_type:
            erreurs.append(f"{nom} : type {regle['type']} attendu")
            continue
        if "enum" in regle and valeur not in regle["enum"]:
            erreurs.append(f"{nom} : valeurs permises {regle['enum']}")
        if "pattern" in regle and not re.fullmatch(regle["pattern"], valeur):
            erreurs.append(f"{nom} : {regle.get('description', 'format invalide')}")
        if "minimum" in regle and valeur < regle["minimum"]:
            erreurs.append(f"{nom} : minimum {regle['minimum']}")
        if "maximum" in regle and valeur > regle["maximum"]:
            erreurs.append(f"{nom} : maximum {regle['maximum']}")
    return erreurs

SCHEMA = {"properties": {
    "date": {"type": "string", "pattern": r"\d{4}-\d{2}-\d{2}", "description": "format AAAA-MM-JJ attendu"},
    "motif": {"type": "string", "enum": ["facturation", "technique", "autre"]},
    "duree_minutes": {"type": "integer", "minimum": 15, "maximum": 60}},
    "required": ["date", "motif"]}

essais = [
    {"date": "2027-03-15", "motif": "technique", "duree_minutes": 30},
    {"date": "15/03/2027", "motif": "technique"},
    {"date": "2027-03-15", "motif": "urgent", "duree_minutes": 5},
    {"motif": "autre", "duree_minutes": True, "client_id": 42},
]
for args in essais:
    print(args, "->", valider(args, SCHEMA) or "valide")
```

```text
{'date': '2027-03-15', 'motif': 'technique', 'duree_minutes': 30} -> valide
{'date': '15/03/2027', 'motif': 'technique'} -> ['date : format AAAA-MM-JJ attendu']
{'date': '2027-03-15', 'motif': 'urgent', 'duree_minutes': 5} -> ["motif : valeurs permises ['facturation', 'technique', 'autre']", 'duree_minutes : minimum 15']
{'motif': 'autre', 'duree_minutes': True, 'client_id': 42} -> ['paramètre obligatoire manquant : date', 'duree_minutes : type integer attendu', 'paramètre inconnu : client_id']
```

Remarquez la dernière ligne : le modèle a inventé un paramètre `client_id`. Le refuser est une protection essentielle (leçon 1 : l'identité du client vient de l'application, jamais du modèle).

> Le motif `\d{4}-\d{2}-\d{2}` vérifie la forme, pas la validité : `2027-02-31` passerait. Pour une date, complétez par un vrai contrôle (`datetime.date.fromisoformat`) dans la fonction de l'outil.

## Renvoyer l'erreur au modèle

Quand un appel est invalide, la boucle **n'exécute pas** l'outil et renvoie au modèle un résultat d'erreur structuré. Un bon message d'erreur dit **ce qui ne va pas** et **comment corriger**. Le double de test ci-dessous imite un modèle qui écrit d'abord la date au format français, puis se corrige après avoir lu l'erreur.

```python
import json
import re
from datetime import date

def planifier_rappel(date_iso, motif):
    jour = date.fromisoformat(date_iso)                       # contrôle de validité réel
    return {"rappel": f"{motif} le {jour.strftime('%d/%m/%Y')}", "statut": "planifié"}

def valider(args):
    erreurs = []
    if set(args) != {"date_iso", "motif"}:
        erreurs.append("paramètres attendus : date_iso, motif")
    elif not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(args["date_iso"])):
        erreurs.append("date_iso : format AAAA-MM-JJ attendu, par exemple 2027-03-15")
    return erreurs

def double_de_test(messages):          # règles fixes, aucun vrai modèle
    derniers = [json.loads(m["content"]) for m in messages if m["role"] == "tool"]
    if not derniers:
        args = {"date_iso": "15/03/2027", "motif": "rappel facture"}       # première tentative
    elif "erreur" in derniers[-1]:
        j, m, a = "15/03/2027".split("/")                                  # « se corrige »
        args = {"date_iso": f"{a}-{m}-{j}", "motif": "rappel facture"}
    else:
        return {"type": "reponse", "texte": f"C'est noté : {derniers[-1]['rappel']}."}
    return {"type": "appel_outil", "nom": "planifier_rappel", "arguments": args}

messages = [{"role": "user", "content": "Rappelez-moi la facture le 15 mars 2027."}]
for etape in range(1, 5):
    decision = double_de_test(messages)
    if decision["type"] == "reponse":
        print("réponse :", decision["texte"])
        break
    erreurs = valider(decision["arguments"])
    if erreurs:
        resultat = {"erreur": {"code": "argument_invalide", "details": erreurs}}
    else:
        resultat = planifier_rappel(**decision["arguments"])
    print(f"étape {etape} : {decision['arguments']} -> {resultat}")
    messages += [{"role": "assistant", "content": json.dumps(decision)},
                 {"role": "tool", "content": json.dumps(resultat, ensure_ascii=False)}]
```

```text
étape 1 : {'date_iso': '15/03/2027', 'motif': 'rappel facture'} -> {'erreur': {'code': 'argument_invalide', 'details': ['date_iso : format AAAA-MM-JJ attendu, par exemple 2027-03-15']}}
étape 2 : {'date_iso': '2027-03-15', 'motif': 'rappel facture'} -> {'rappel': 'rappel facture le 15/03/2027', 'statut': 'planifié'}
réponse : C'est noté : rappel facture le 15/03/2027.
```

Avec un vrai modèle, ce mécanisme d'**autocorrection** fonctionne souvent bien quand le message est précis. Il a cependant un coût (une étape de plus) : si une erreur revient fréquemment dans vos traces, améliorez plutôt la **description** du paramètre.

## Quatre familles d'erreurs

Toutes les erreurs ne se traitent pas de la même manière. Classez-les avec un **code** stable, pour que le modèle (et vos tableaux de bord) puissent réagir correctement.

| Famille | Exemple | Qui peut corriger ? | Réaction |
|---|---|---|---|
| Argument invalide | date au mauvais format | le modèle | renvoyer l'erreur détaillée |
| Erreur métier | commande introuvable, stock insuffisant | le modèle ou l'utilisateur | renvoyer l'erreur ; le modèle peut demander une précision |
| Erreur technique temporaire | délai dépassé, service indisponible | l'application | nouvelles tentatives (leçon 3), puis erreur générique |
| Action interdite | permission refusée, action non confirmée | personne | renvoyer un refus clair ; ne **pas** réessayer |

Pour la dernière famille, dites-le explicitement dans le message (« action non autorisée, ne pas réessayer ») : sinon, certains modèles tentent la même action avec d'autres arguments.

## Ce qu'une erreur ne doit pas contenir

Le message d'erreur entre dans le contexte du modèle et peut être répété à l'utilisateur. N'y mettez jamais :

- de **trace d'exécution** (*stack trace*), de chemin de fichier ou de requête SQL : ce sont des informations utiles à un attaquant ;
- de **données d'autres utilisateurs** (« l'adresse existe déjà pour M. Dupont ») ;
- de **secret** (clé d'API, chaîne de connexion).

Journalisez le détail technique côté serveur, avec un identifiant de corrélation, et renvoyez au modèle un message court et sûr.

```python
import json
import uuid

def executer_en_securite(outil, args, journal):
    try:
        return outil(**args)
    except Exception as exc:                       # erreur imprévue dans le code de l'outil
        ref = uuid.uuid5(uuid.NAMESPACE_URL, json.dumps(args, sort_keys=True)).hex[:8]
        journal.append({"ref": ref, "outil": outil.__name__, "detail": repr(exc)})
        return {"erreur": {"code": "erreur_interne", "message": "Service indisponible.", "ref": ref}}

def lire_facture(numero):
    lignes = {"F-1": 120.0}
    return {"numero": numero, "montant": lignes[numero]}     # KeyError si inconnu

journal = []
print(executer_en_securite(lire_facture, {"numero": "F-1"}, journal))
print(executer_en_securite(lire_facture, {"numero": "F-9"}, journal))
print("journal serveur :", journal)
```

```text
{'numero': 'F-1', 'montant': 120.0}
{'erreur': {'code': 'erreur_interne', 'message': 'Service indisponible.', 'ref': '2862fd86'}}
journal serveur : [{'ref': '2862fd86', 'outil': 'lire_facture', 'detail': "KeyError('F-9')"}]
```

L'identifiant `ref` est dérivé des arguments pour que l'exemple soit déterministe ; en production, on utilise un identifiant aléatoire ou celui de la trace (module 5). Bien sûr, un « introuvable » attendu devrait être traité par l'outil lui-même comme une **erreur métier** explicite ; le filet `except` ne sert qu'aux erreurs imprévues.

## À retenir

- Les arguments du modèle sont des **données non fiables** : validez types, champs obligatoires, paramètres inconnus, valeurs permises et formats **avant** d'exécuter.
- Une erreur de validation est **renvoyée au modèle** comme résultat d'outil, avec un message qui dit comment corriger.
- Classez les erreurs : argument invalide, métier, technique temporaire, action interdite ; chacune appelle une réaction différente.
- Une action interdite se signale clairement, sans inviter à réessayer.
- Pas de trace technique, de secret ni de données d'autrui dans les erreurs : détail au journal, message court au modèle.

## Exercices

### Exercice 1 — Bornes et types

Avec la fonction `valider` de la première section, prédisez puis vérifiez le résultat pour `{"date": "2027-01-10", "motif": "facturation", "duree_minutes": 90.5}`.

```solution-python
import re

PYTHON = {"string": str, "integer": int, "number": (int, float), "boolean": bool}

def valider(args, schema):
    erreurs, props = [], schema["properties"]
    for nom in schema.get("required", []):
        if nom not in args:
            erreurs.append(f"paramètre obligatoire manquant : {nom}")
    for nom, valeur in args.items():
        regle = props.get(nom)
        if regle is None:
            erreurs.append(f"paramètre inconnu : {nom}")
        elif not isinstance(valeur, PYTHON[regle["type"]]) or (isinstance(valeur, bool) and regle["type"] != "boolean"):
            erreurs.append(f"{nom} : type {regle['type']} attendu")
        elif "maximum" in regle and valeur > regle["maximum"]:
            erreurs.append(f"{nom} : maximum {regle['maximum']}")
    return erreurs

SCHEMA = {"properties": {"date": {"type": "string"}, "motif": {"type": "string"},
                         "duree_minutes": {"type": "integer", "minimum": 15, "maximum": 60}},
          "required": ["date", "motif"]}
print(valider({"date": "2027-01-10", "motif": "facturation", "duree_minutes": 90.5}, SCHEMA))
```

```text
['duree_minutes : type integer attendu']
```

Le type est contrôlé en premier : 90.5 n'est pas un entier, donc la borne n'est même pas examinée. Le modèle corrigera le type, puis éventuellement la borne au tour suivant ; on pourrait aussi lister toutes les erreurs d'un coup.

### Exercice 2 — Classer des erreurs

Classez chaque situation dans une famille (argument invalide, métier, technique temporaire, interdite) : a) le service de paiement ne répond pas ; b) le modèle demande un remboursement de 5 000 € alors que la commande vaut 50 € ; c) le paramètre `quantite` vaut `"trois"` ; d) le modèle tente de supprimer un compte sans confirmation de l'utilisateur.

```solution-text
a) Technique temporaire : l'application réessaie quelques fois, puis renvoie une erreur générique.
b) Métier : la règle « remboursement ≤ montant de la commande » est vérifiée par l'outil, qui
   renvoie une erreur explicite (et l'incident mérite d'être journalisé).
c) Argument invalide : erreur de validation « quantite : type integer attendu », que le modèle
   peut corriger.
d) Action interdite : refus clair, sans nouvelle tentative ; la suppression exige une
   confirmation explicite de l'utilisateur (module 5).
```

### Exercice 3 — Un message d'erreur utile

Un outil renvoie `{"erreur": "KO"}` quand le numéro de commande est mal formé. Réécrivez ce résultat pour qu'un modèle puisse se corriger.

```solution-text
{"erreur": {"code": "argument_invalide",
            "parametre": "numero",
            "message": "Format attendu : CMD- suivi de 4 à 8 chiffres, par exemple CMD-1042.",
            "valeur_recue": "1042"}}
Le code permet de classer l'erreur, le message indique la règle et un exemple, et la valeur
reçue aide le modèle à voir ce qu'il a fait. On ne renvoie la valeur reçue que si elle ne
contient pas de donnée sensible.
```
"""

M2_L3 = r"""
## Lire ou agir : deux catégories d'outils

Un outil de **lecture** (consulter un stock, rechercher un article) peut être appelé deux fois sans conséquence. Un outil d'**action** (créer un ticket, envoyer un courriel, rembourser) modifie le monde : l'appeler deux fois peut créer deux tickets, envoyer deux courriels, rembourser deux fois.

Or, dans un agent, les appels en double sont **fréquents** :

- le modèle répète un appel parce qu'il n'a pas « vu » le premier résultat ;
- votre code réessaie après un délai dépassé, alors que la première requête a en réalité abouti ;
- l'utilisateur renvoie sa demande parce que la réponse tardait.

| Catégorie | Exemples | Précautions |
|---|---|---|
| Lecture | rechercher, consulter, calculer | limiter la taille des résultats, nouvelles tentatives libres |
| Action réversible | brouillon, ajout au panier | idempotence, journalisation |
| Action irréversible ou coûteuse | paiement, envoi, suppression | idempotence, **confirmation humaine** (module 5), journalisation |

## L'idempotence

Une opération est **idempotente** si l'exécuter plusieurs fois produit le même effet qu'une seule fois. « Mettre la priorité à haute » est naturellement idempotent ; « créer un ticket » ne l'est pas.

La technique classique est la **clé d'idempotence** : chaque demande d'action porte une clé unique ; le service mémorise les clés déjà traitées et, s'il revoit une clé, renvoie le résultat déjà produit au lieu d'agir à nouveau. Dans un agent, on peut dériver la clé de l'identifiant de la conversation et des arguments.

```python
import hashlib
import json

TICKETS = {}             # base simulée : numéro -> ticket
CLES = {}                # clé d'idempotence -> numéro de ticket

def cle_idempotence(conversation_id, nom, args):
    brut = conversation_id + nom + json.dumps(args, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(brut.encode("utf-8")).hexdigest()[:16]

def creer_ticket(sujet, priorite, cle):
    if cle in CLES:                                   # déjà traité : même résultat, pas de doublon
        return {"numero": CLES[cle], "deja_cree": True}
    numero = f"T-{1000 + len(TICKETS) + 1}"
    TICKETS[numero] = {"sujet": sujet, "priorite": priorite}
    CLES[cle] = numero
    return {"numero": numero, "deja_cree": False}

args = {"sujet": "Export PDF impossible", "priorite": "normale"}
for tentative in range(1, 4):                         # le même appel arrive trois fois
    cle = cle_idempotence("conv-42", "creer_ticket", args)
    print(tentative, creer_ticket(**args, cle=cle))

autre = {"sujet": "Facture en double", "priorite": "haute"}
print(4, creer_ticket(**autre, cle=cle_idempotence("conv-42", "creer_ticket", autre)))
print("tickets en base :", list(TICKETS))
```

```text
1 {'numero': 'T-1001', 'deja_cree': False}
2 {'numero': 'T-1001', 'deja_cree': True}
3 {'numero': 'T-1001', 'deja_cree': True}
4 {'numero': 'T-1002', 'deja_cree': False}
tickets en base : ['T-1001', 'T-1002']
```

Trois appels identiques n'ont créé qu'un ticket ; une demande différente en crée un second. Le champ `deja_cree` informe le modèle qu'il n'a pas besoin de recommencer.

> Le choix de la clé est une décision métier. Avec la clé ci-dessus, un client qui veut **vraiment** ouvrir deux tickets identiques dans la même conversation ne le pourra pas : c'est généralement souhaitable, mais à décider explicitement. De nombreuses API de paiement acceptent une clé d'idempotence fournie par l'appelant : utilisez-la quand elle existe.

## Délais et nouvelles tentatives

Les outils appellent souvent des services externes, qui peuvent être lents ou momentanément indisponibles. Deux règles :

1. chaque appel a un **délai maximal** (*timeout*) : un outil bloqué ne doit pas bloquer l'agent ;
2. une erreur **temporaire** peut être retentée par **l'application** (pas par le modèle), quelques fois, avec une attente qui **double** à chaque essai (*exponential backoff*, attente exponentielle). On n'applique cela qu'aux opérations **idempotentes** : sinon, une nouvelle tentative risque de dupliquer l'action.

Pour un exemple déterministe, le service est simulé (il échoue deux fois puis répond) et l'attente est enregistrée au lieu d'être réellement effectuée.

```python
class ErreurTemporaire(Exception):
    pass

class ServiceInstable:                  # simule un service qui échoue deux fois puis répond
    def __init__(self, echecs):
        self.echecs = echecs
    def __call__(self, numero):
        if self.echecs > 0:
            self.echecs -= 1
            raise ErreurTemporaire("délai dépassé")
        return {"numero": numero, "statut": "expédiée"}

def avec_tentatives(fonction, args, max_essais=4, attente_initiale=0.5, attendre=None):
    attente = attente_initiale
    for essai in range(1, max_essais + 1):
        try:
            return fonction(**args)
        except ErreurTemporaire as exc:
            if essai == max_essais:
                return {"erreur": {"code": "service_indisponible", "message": "Réessayez plus tard."}}
            attendre(attente)
            print(f"  essai {essai} échoué ({exc}), nouvelle tentative dans {attente} s")
            attente *= 2

attentes = []                           # remplace time.sleep pour rester déterministe
print(avec_tentatives(ServiceInstable(2), {"numero": "CMD-7"}, attendre=attentes.append))
print(avec_tentatives(ServiceInstable(9), {"numero": "CMD-8"}, attendre=attentes.append))
print("attentes cumulées :", sum(attentes), "s")
```

```text
  essai 1 échoué (délai dépassé), nouvelle tentative dans 0.5 s
  essai 2 échoué (délai dépassé), nouvelle tentative dans 1.0 s
{'numero': 'CMD-7', 'statut': 'expédiée'}
  essai 1 échoué (délai dépassé), nouvelle tentative dans 0.5 s
  essai 2 échoué (délai dépassé), nouvelle tentative dans 1.0 s
  essai 3 échoué (délai dépassé), nouvelle tentative dans 2.0 s
{'erreur': {'code': 'service_indisponible', 'message': 'Réessayez plus tard.'}}
attentes cumulées : 5.0 s
```

En production, on ajoute souvent une petite part de hasard à l'attente (*jitter*) pour que de nombreux clients ne réessaient pas tous au même instant, et on plafonne l'attente maximale.

## Limiter la taille des résultats

Un outil qui renvoie un document entier ou des milliers de lignes remplit le contexte du modèle : coût plus élevé, réponses plus lentes et risque que l'information utile soit noyée. Limitez la taille **dans l'outil**, et dites au modèle que le résultat est tronqué, pour qu'il puisse affiner sa demande.

```python
import json

def limiter(resultats, max_elements=3, max_caracteres=60):
    extraits = []
    for r in resultats[:max_elements]:
        texte = r["texte"]
        if len(texte) > max_caracteres:
            texte = texte[:max_caracteres].rstrip() + "…"
        extraits.append({"id": r["id"], "texte": texte})
    return {"resultats": extraits, "total": len(resultats),
            "tronque": len(resultats) > max_elements,
            "conseil": "affinez la requête pour obtenir d'autres résultats" if len(resultats) > max_elements else None}

articles = [{"id": f"A{i}", "texte": f"Article {i} : procédure détaillée d'export des factures au format PDF et CSV"}
            for i in range(1, 8)]
print(json.dumps(limiter(articles), indent=1, ensure_ascii=False))
```

```text
{
 "resultats": [
  {
   "id": "A1",
   "texte": "Article 1 : procédure détaillée d'export des factures au for…"
  },
  {
   "id": "A2",
   "texte": "Article 2 : procédure détaillée d'export des factures au for…"
  },
  {
   "id": "A3",
   "texte": "Article 3 : procédure détaillée d'export des factures au for…"
  }
 ],
 "total": 7,
 "tronque": true,
 "conseil": "affinez la requête pour obtenir d'autres résultats"
}
```

## Effets de bord cachés

Méfiez-vous des outils présentés comme « de lecture » qui ont des effets : un « consulter » qui marque un message comme lu, une recherche qui déclenche une facturation à l'appel, une API qui envoie une notification. Documentez chaque effet de bord dans la description et classez l'outil en conséquence.

## À retenir

- Distinguez les outils de **lecture** et d'**action** ; les appels en double sont fréquents dans un agent.
- Une opération **idempotente** produit le même effet qu'on l'exécute une ou plusieurs fois ; la **clé d'idempotence** rend une création sûre face aux répétitions.
- Chaque appel a un **délai maximal** ; les erreurs temporaires sont retentées par l'application, avec attente exponentielle, **seulement** pour les opérations idempotentes.
- Limitez la taille des résultats dans l'outil et signalez la troncature au modèle.
- Documentez les effets de bord : un outil « de lecture » qui modifie quelque chose est un outil d'action.

## Exercices

### Exercice 1 — Idempotent ou non ?

Pour chaque opération, dites si elle est naturellement idempotente : a) `fixer_priorite(T-12, "haute")` ; b) `ajouter_commentaire(T-12, "Merci")` ; c) `envoyer_sms(numero, texte)` ; d) `fermer_ticket(T-12)` ; e) `crediter_compte(client, 10)`.

```solution-text
a) Oui : fixer une valeur donne le même état, qu'on le fasse une ou trois fois.
b) Non : chaque appel ajoute un commentaire de plus ; une clé d'idempotence est nécessaire.
c) Non : chaque appel envoie un SMS ; clé d'idempotence et, selon le contexte, confirmation.
d) Oui en général : un ticket fermé reste fermé (le second appel peut renvoyer « déjà fermé »).
e) Non, et c'est une action financière : clé d'idempotence obligatoire et confirmation humaine.
```

### Exercice 2 — Pas de nouvelle tentative pour une action

Modifiez `avec_tentatives` pour qu'elle accepte un paramètre `idempotente` : si l'opération ne l'est pas, une erreur temporaire est renvoyée immédiatement, sans nouvelle tentative.

```solution-python
class ErreurTemporaire(Exception):
    pass

def toujours_en_panne(**args):
    raise ErreurTemporaire("délai dépassé")

def avec_tentatives(fonction, args, idempotente, max_essais=3):
    essais = max_essais if idempotente else 1
    for essai in range(1, essais + 1):
        try:
            return fonction(**args)
        except ErreurTemporaire:
            pass
    return {"erreur": {"code": "service_indisponible", "essais": essais,
                       "message": "Réessayez plus tard." if idempotente
                       else "Résultat incertain : vérifiez avant de relancer l'action."}}

print(avec_tentatives(toujours_en_panne, {}, idempotente=True))
print(avec_tentatives(toujours_en_panne, {}, idempotente=False))
```

```text
{'erreur': {'code': 'service_indisponible', 'essais': 3, 'message': 'Réessayez plus tard.'}}
{'erreur': {'code': 'service_indisponible', 'essais': 1, 'message': "Résultat incertain : vérifiez avant de relancer l'action."}}
```

Pour une action non idempotente, un délai dépassé laisse le résultat **incertain** : l'action a peut-être eu lieu. Il faut vérifier son état (par une lecture) avant de la relancer.

### Exercice 3 — Une recherche trop bavarde

L'outil `historique_client` renvoie en moyenne 400 lignes de journal par appel. Les traces montrent des réponses lentes et des agents qui « oublient » la question initiale. Proposez deux améliorations.

```solution-text
1. Limiter et filtrer dans l'outil : ajouter des paramètres (période, type d'événement) et ne
   renvoyer que les 10 événements les plus récents ou les plus pertinents, avec un indicateur
   « tronque » et le nombre total.
2. Résumer côté outil : renvoyer des agrégats (nombre de connexions, dernière erreur, dernier
   paiement) plutôt que les lignes brutes.
On mesure ensuite l'effet sur le jeu de tâches : volume de texte par tâche, nombre d'étapes et
taux de réussite.
```
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce qui distingue un agent d'une chaîne fixe d'appels à un modèle ?", None,
     ["L'agent utilise un modèle plus grand", "L'agent ne peut pas appeler d'outils", "Dans l'agent, l'enchaînement des actions est choisi pendant l'exécution par le modèle", "La chaîne fixe n'utilise jamais de LLM"], [2],
     "Dans une chaîne fixe, le développeur écrit l'ordre des étapes. Dans un agent, le modèle décide en boucle quelle action entreprendre selon les résultats observés ; la taille du modèle n'a rien à voir."),
    ("single", "Dans la boucle percevoir – raisonner – agir d'un agent LLM, à quoi correspond « agir » ?", None,
     ["Appeler un outil (fonction, API, base de données)", "Lire l'historique de la conversation", "Choisir la température d'échantillonnage", "Rédiger le prompt système"], [0],
     "Un agent LLM agit sur son environnement en appelant des outils ; percevoir consiste à lire la conversation et les résultats d'outils, raisonner à laisser le modèle choisir l'action suivante."),
    ("true_false", "Dans un agent bien conçu, le modèle exécute lui-même les fonctions qu'il choisit.", None,
     ["Vrai", "Faux"], [1],
     "Le modèle produit seulement une demande d'appel (un texte JSON). C'est le code d'orchestration qui décide de l'exécuter ou non, ce qui permet de valider, limiter et journaliser chaque action."),
    ("multiple", "Dans quels cas vaut-il mieux éviter un agent ?", None,
     ["Le calcul mensuel des salaires, qui doit être exact et reproductible", "Un diagnostic dont les sources à consulter varient selon le problème décrit", "Des étapes connues, toujours identiques, pour chaque demande", "Une tâche dont on ne sait pas encore mesurer la réussite"], [0, 2, 3],
     "Un calcul exact relève du code déterministe, des étapes fixes d'une chaîne fixe, et sans mesure de réussite on ne peut ni régler ni surveiller un agent. Le diagnostic au chemin variable est au contraire un bon cas d'usage."),
    ("single", "Si chaque étape réussit avec une probabilité de 0,9, indépendamment des autres, quelle est environ la probabilité de réussir 10 étapes d'affilée ?", None,
     ["90 %", "10 %", "65 %", "35 %"], [3],
     "La probabilité vaut 0,9 puissance 10, soit environ 0,349 : à peu près 35 %. Les erreurs s'accumulent avec le nombre d'étapes, d'où l'intérêt de tâches courtes et d'étapes fiables."),
    ("single", "Qu'est-ce qu'un double de test dans le contexte d'un agent ?", None,
     ["Un second modèle qui vérifie les réponses du premier", "Une fonction locale déterministe qui imite les réponses d'un modèle, au même format", "Une copie de sauvegarde de la base de données", "Un agent qui fonctionne en parallèle du premier"], [1],
     "Un double de test remplace le vrai modèle par des règles fixes renvoyant des décisions au même format JSON. Il rend la boucle testable, gratuite, hors ligne et reproductible."),
    ("multiple", "Quelles conditions d'arrêt une boucle d'agent devrait-elle prévoir ?", None,
     ["Un nombre maximal d'étapes", "Un appel d'outil répété à l'identique", "Plusieurs erreurs d'outils consécutives", "Un budget de volume de texte ou de coût"], [0, 1, 2, 3],
     "Les quatre protègent contre un risque différent : boucle infinie, agent qui tourne en rond, enlisement dans les erreurs et facture qui s'envole. La réponse finale reste la fin normale."),
    ("single", "Pourquoi le volume total de texte envoyé au modèle croît-il plus vite que le nombre d'étapes ?", None,
     ["Parce que le modèle répond de plus en plus longuement", "Parce que les outils renvoient des résultats de plus en plus gros", "Parce que chaque tour renvoie tout l'historique, qui s'allonge à chaque étape", "Parce que le prompt système est répété deux fois à chaque étape"], [2],
     "À chaque étape, la boucle renvoie l'historique complet, qui s'est allongé de la décision précédente et de son résultat. La somme de ces envois successifs croît donc plus vite que le nombre d'étapes."),
    ("single", "Quand un modèle demande plusieurs appels d'outils dans la même réponse, que doit faire la boucle ?", None,
     ["Exécuter les appels et relier chaque résultat à l'identifiant de son appel", "Refuser la réponse et rappeler le modèle", "Exécuter seulement le premier appel", "Fusionner tous les arguments en un seul appel"], [0],
     "Chaque appel porte un identifiant ; chaque résultat le rappelle pour que le modèle sache à quelle demande il correspond. Les appels sont exécutés un par un, ou en parallèle s'ils sont indépendants et en lecture seule."),
    ("true_false", "Passer d'un double de test à un vrai modèle impose de réécrire la boucle d'orchestration et les outils.", None,
     ["Vrai", "Faux"], [1],
     "Si l'agent est construit autour d'un contrat clair (messages en entrée, décision JSON en sortie), seule la fonction qui appelle le modèle change, avec une conversion du format du fournisseur. Boucle, outils et garde-fous restent identiques."),
]

QUIZ_M2 = [
    ("single", "Comment le modèle sait-il à quoi sert un outil ?", None,
     ["Par le nom, la description et le schéma de paramètres que vous lui fournissez", "Il le devine à partir des résultats des appels précédents", "Il lit le code source de la fonction", "Par la documentation publique du fournisseur"], [0],
     "Le modèle ne voit jamais le code : il ne connaît l'outil que par sa description. C'est pourquoi le nom, la description et le schéma doivent être rédigés avec soin, comme une documentation."),
    ("multiple", "Que doit contenir une bonne description d'outil ?", None,
     ["Le mot de passe de la base de données utilisée", "Quand l'utiliser et quand ne pas l'utiliser", "Ce que l'outil renvoie", "Ce que fait l'outil"], [1, 2, 3],
     "Une bonne description explique quoi, quand, quand ne pas et ce qui est renvoyé. Un secret n'a jamais sa place dans une description, qui est envoyée au modèle à chaque appel."),
    ("single", "Pourquoi ne pas exposer de paramètre client_id dans un outil qui consulte les factures du client connecté ?", None,
     ["Parce que JSON Schema n'accepte pas les identifiants", "Parce que les identifiants doivent toujours être numériques", "Parce que cela allonge la description", "Parce que le modèle pourrait fournir l'identifiant d'un autre client, par erreur ou sous l'influence d'un texte malveillant"], [3],
     "L'application connaît déjà le client authentifié. Demander cette valeur au modèle ouvre la porte à l'accès aux données d'autrui ; l'outil doit utiliser l'identité de la session."),
    ("single", "À quoi sert « additionalProperties: false » dans le schéma des paramètres ?", None,
     ["À rendre tous les paramètres obligatoires", "À refuser les paramètres non déclarés, par exemple inventés par le modèle", "À accepter n'importe quel type de valeur", "À masquer l'outil au modèle"], [1],
     "Cette règle rejette tout paramètre absent du schéma. Le validateur refuse alors un appel contenant un champ inventé, comme un client_id ajouté par le modèle."),
    ("true_false", "Si le fournisseur garantit que les arguments respectent le schéma, il devient inutile de les valider dans votre code.", None,
     ["Vrai", "Faux"], [1],
     "Un schéma vérifie la forme, pas les règles métier (montant cohérent, droits, existence de la commande). De plus, les arguments restent des données non fiables, potentiellement influencées par un texte malveillant : la validation côté application reste indispensable."),
    ("single", "Un appel est invalide (date au format 15/03/2027 au lieu de 2027-03-15). Que fait la boucle ?", None,
     ["Elle exécute l'outil quand même et laisse la fonction échouer", "Elle arrête l'agent immédiatement", "Elle n'exécute pas l'outil et renvoie au modèle une erreur précise indiquant le format attendu", "Elle corrige elle-même la date et exécute l'outil sans prévenir"], [2],
     "Une erreur de validation est renvoyée comme résultat d'outil, avec un message qui dit comment corriger. Le modèle peut alors reformuler son appel au tour suivant, et rien d'incorrect n'a été exécuté."),
    ("multiple", "Qu'est-ce qu'un message d'erreur renvoyé au modèle ne doit PAS contenir ?", None,
     ["Une trace d'exécution complète avec les chemins de fichiers", "Une clé d'API ou une chaîne de connexion", "Le format attendu pour le paramètre fautif", "Des données appartenant à d'autres utilisateurs"], [0, 1, 3],
     "Le message entre dans le contexte du modèle et peut être répété à l'utilisateur : pas de détails techniques exploitables, de secrets ni de données d'autrui. Le format attendu, lui, est exactement ce qui aide le modèle à se corriger."),
    ("single", "Qu'est-ce qu'une opération idempotente ?", None,
     ["Une opération qui produit le même effet, qu'on l'exécute une ou plusieurs fois", "Une opération qui ne modifie jamais rien", "Une opération qui ne peut être exécutée qu'une seule fois", "Une opération exécutée en parallèle"], [0],
     "Une opération idempotente peut être répétée sans effet supplémentaire, comme fixer une priorité à « haute ». Créer un ticket ne l'est pas naturellement, d'où l'usage d'une clé d'idempotence."),
    ("single", "Après une erreur temporaire, quelles opérations l'application peut-elle retenter automatiquement sans risque de doublon ?", None,
     ["Toutes les opérations", "Uniquement les paiements", "Aucune opération", "Les opérations idempotentes, comme les lectures"], [3],
     "Une nouvelle tentative sur une action non idempotente peut la dupliquer, car la première a peut-être abouti malgré l'erreur. Les lectures et opérations idempotentes peuvent être retentées, avec attente exponentielle."),
    ("true_false", "Un outil qui renvoie un résultat tronqué devrait le signaler au modèle.", None,
     ["Vrai", "Faux"], [0],
     "Signaler la troncature (nombre total, indicateur « tronqué », conseil d'affiner) permet au modèle de savoir que d'autres résultats existent et de préciser sa demande, au lieu de conclure à tort sur une partie des données."),
]

MODULES = [
    {
        "position": 1,
        "title": "Comprendre les agents",
        "description": "Ce qu'est un agent, l'autonomie graduée, quand s'en passer, et une boucle d'agent écrite en Python pur.",
        "status": "published",
        "lessons": [
            ("qu-est-ce-qu-un-agent", "Qu'est-ce qu'un agent ?",
             "Percevoir, raisonner, agir ; niveaux d'autonomie ; quand ne pas utiliser d'agent.", M1_L1, 30),
            ("boucle-agent-python", "Une boucle d'agent en Python pur",
             "Messages, décisions JSON, double de test et point de branchement d'un vrai modèle.", M1_L2, 35),
            ("etat-et-conditions-d-arret", "État, limites et conditions d'arrêt",
             "Étapes, appels répétés, erreurs, budget, appels multiples et réponses d'arrêt.", M1_L3, 30),
        ],
        "quiz": ("Quiz — Comprendre les agents", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Concevoir des outils",
        "description": "Décrire, valider et fiabiliser les outils qu'un agent peut appeler.",
        "status": "published",
        "lessons": [
            ("schemas-et-descriptions", "Schémas et descriptions d'outils",
             "Nom, description, JSON Schema, génération depuis la signature et granularité.", M2_L1, 30),
            ("validation-et-erreurs", "Valider les arguments et renvoyer les erreurs",
             "Validateur, autocorrection du modèle, familles d'erreurs et messages sûrs.", M2_L2, 35),
            ("idempotence-et-fiabilite", "Idempotence, délais et nouvelles tentatives",
             "Lecture ou action, clé d'idempotence, attente exponentielle, résultats limités.", M2_L3, 30),
        ],
        "quiz": ("Quiz — Concevoir des outils", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Planifier et se souvenir",
        "description": "Faire raisonner l'agent pas à pas, planifier des tâches en plusieurs étapes et gérer sa mémoire.",
        "status": "published",
        "lessons": [
            ("react", "Raisonner et agir : le schéma ReAct",
             "Pensée, action, observation ; traces lisibles et limites du raisonnement affiché.", _m35.M3_L1, 30),
            ("plan-puis-execution", "Planifier puis exécuter",
             "Décomposition, dépendances entre étapes, exécution et replanification.", _m35.M3_L2, 35),
            ("memoire-courte-et-longue", "Mémoire courte et mémoire longue",
             "Fenêtre de contexte, résumé, stockage de faits et recherche dans la mémoire.", _m35.M3_L3, 30),
        ],
        "quiz": ("Quiz — Planifier et se souvenir", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Connaissances, multi-agents et évaluation",
        "description": "Utiliser le RAG comme outil, répartir le travail entre agents et mesurer la qualité d'un agent.",
        "status": "published",
        "lessons": [
            ("rag-comme-outil", "Le RAG comme outil de l'agent",
             "Recherche documentaire à la demande, reformulation, citations vérifiées.", _m35.M4_L1, 30),
            ("multi-agents", "Systèmes multi-agents",
             "Orchestrateur et exécutants, transferts, et quand plusieurs agents ne valent pas mieux qu'un.", _m35.M4_L2, 30),
            ("evaluer-un-agent", "Évaluer un agent",
             "Tâches de référence, taux de réussite, coût, nombre d'étapes et lecture des traces.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Connaissances, multi-agents et évaluation", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Sécuriser et mettre en production",
        "description": "Garde-fous, observabilité, mise en service, enjeux éthiques et réglementaires, puis un mini-projet complet.",
        "status": "published",
        "lessons": [
            ("securite-et-garde-fous", "Sécurité et garde-fous",
             "Moindre privilège, bac à sable, confirmation humaine, injection indirecte, budgets, journal.", _m35.M5_L1, 30),
            ("observabilite-et-production", "Observabilité, production et responsabilité",
             "Traces, indicateurs, déploiement progressif, données personnelles et cadre réglementaire.", _m35.M5_L2, 30),
            ("mini-projet-agent-assistance", "Mini-projet : un agent d'assistance évalué",
             "Base de connaissances, calcul, ticket avec confirmation, garde-fous et évaluation.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Sécuriser et mettre en production", _m35.QUIZ_M5),
    },
]
