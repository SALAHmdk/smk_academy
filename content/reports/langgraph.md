# LangGraph — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 384 min pour 360 annoncées)
- Code exécuté : `check_code_blocks.py` → 85 blocs vérifiés, 0 avertissement, 0 échec (identique sur quatre exécutions, et en `--strict`). 81 blocs `python` sont comparés à leur sortie `text` réelle. Les 4 autres sont exécutés sans sortie attendue : une déclaration de `TypedDict`, le fragment fautif de l'exercice M4 L1, et deux fonctions définies mais jamais appelées (voir ci-dessous). `validate_course.py` : OK.
- Environnement : Python 3.13, langgraph 1.2.25 (langgraph-checkpoint 4.3.2, langgraph-prebuilt 1.1.3), langchain-core 1.9.1. La version est indiquée une seule fois (M1 L1), avec un avertissement : l'API évolue vite. Aucun réseau. Les modèles sont des doubles de test : `GenericFakeChatModel` scripté, ou des fonctions à règles présentées comme telles. Chaque API a été vérifiée sur la version installée (`inspect.signature` et essais). Rien de déprécié n'est utilisé : `create_react_agent` (déprécié, déplacé vers `langchain.agents.create_agent` selon son avertissement) est seulement mentionné.
- Non exécutable ici : `construire_agent_reel` (M3 L1, `langchain.chat_models.init_chat_model(...).bind_tools`) et `executer_avec_postgres` (M5 L2, `PostgresSaver.from_conn_string` + `setup()`). Les paquets `langchain`, `langchain-openai` et `langgraph-checkpoint-postgres` ne sont pas installés. Ces fonctions sont définies mais pas appelées, le texte le dit, et leur exécution ne prouve que la syntaxe. Les blocs `bash` (`pip install`) et les trois fragments de syntaxe en bloc `text` ne sont pas exécutés.
- Renvois à la formation LangChain (prompts, LCEL, messages, `@tool`, sorties structurées) et à la formation LLM (appel d'outils, fenêtre de contexte, limites de débit, injection de prompt), sans les répéter.

## Comportements de la version installée, constatés en exécutant le code et enseignés comme tels
- Une clé absente du schéma dans la mise à jour d'un nœud est **ignorée sans erreur**. En revanche, renvoyer autre chose qu'un dictionnaire lève `InvalidUpdateError`.
- Limite de récursion : *n* nœuds traversés en séquence demandent `recursion_limit >= n + 1`, car la super-étape d'entrée compte. Démontré en M2 L2.
- Un sous-graphe utilisé comme nœud renvoie ses valeurs finales : une liste partagée qui a un réducteur `operator.add` est dupliquée. Une sortie par `Command.PARENT` n'applique que l'`update` du `Command`.
- Par défaut, `ToolNode` renvoie au modèle les erreurs de validation et les outils inconnus (`status="error"`), mais propage les exceptions levées par l'outil lui-même.
- `interrupt` est avalé par un `try/except Exception` (`GraphInterrupt`). À la reprise, le nœud est réexécuté depuis le début.
- `timeout=` dans `add_node` n'est accepté que pour les nœuds `async`.

## Points d'attention pour la relecture
- Longueur : 9 leçons dépassent les 11 000 caractères recommandés, avec un maximum de 15 870 (M3 L1). Le validateur accepte jusqu'à 16 000.
- Ordre de fusion des branches parallèles : l'état final ne dépend pas de l'ordre de fin des branches (vérifié avec une branche ralentie). L'ordre des événements `stream` varie, lui ; il n'est donc jamais affiché pour des nœuds parallèles. L'ordre de fusion observé (par exemple `['dossier…', 'historique…', 'politique…', 'statut…']`) n'est pas présenté comme garanti par la documentation.
- `durability` (`"sync"`, `"async"`, `"exit"`), `version="v2"` de `stream`, `timeout` par nœud et `max_concurrency` : leur présence et leur effet ont été vérifiés ici. La description de `"async"` (sauvegarde en arrière-plan) vient de la sémantique annoncée et n'a pas été démontrée.
- Noms donnés sans exécution, à confirmer dans la documentation : les paquets `langgraph-checkpoint-sqlite` / `langgraph-checkpoint-postgres`, `PostgresSaver.from_conn_string` / `setup()`, `init_chat_model(..., model_provider=...)`, les variables `LANGSMITH_TRACING` / `LANGSMITH_API_KEY` (`LANGSMITH_TRACING` est lue par le paquet langsmith installé). L'offre d'hébergement de l'éditeur est évoquée sans détail ni prix.
- Valeur par défaut de `recursion_limit` : volontairement non citée ; le texte conseille de la fixer explicitement.
