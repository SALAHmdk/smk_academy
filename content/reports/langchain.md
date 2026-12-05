# LangChain — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50. Durée cumulée des leçons : 450 min pour 420 annoncées.
- Code exécuté : `check_code_blocks.py` donne 110 blocs vérifiés, 6 avertissements et 0 échec (même résultat sur deux exécutions). Sur 116 blocs Python, 108 sont comparés à leur sortie (paires `python` + `text`). Les 2 blocs restants qui s'exécutent sans sortie comparée sont le fichier de test de style pytest (M5 L1) et le bloc à reprendre de l'exercice 2 de M1 L3. `validate_course.py` : OK.
- Les 6 avertissements sont tous voulus. Ce sont des blocs « NON EXÉCUTÉ ICI », signalés comme tels dans le texte, qui montrent le branchement d'un vrai fournisseur ou de FastAPI, absents du bac à sable :
  - M1 L1 : `ChatOpenAI` (langchain-openai) ;
  - M1 L2 : `ChatAnthropic` (langchain-anthropic) ;
  - M3 L1 : `with_structured_output` avec `ChatOpenAI` ;
  - M3 L2 : `OpenAIEmbeddings` ;
  - M4 L3 : `timeout` et `max_retries` de `ChatOpenAI` ;
  - M5 L2 : la version FastAPI de l'API (la même API est exécutée et testée avec Starlette et `TestClient`).
- Versions utilisées (citées une fois en M1 L1, avec la mention que l'API évolue vite) : Python 3.13, langchain-core 1.9.1, langchain-text-splitters 1.2.0, langgraph 1.2.25, pydantic 2.13.5, scikit-learn 1.9, starlette 1.7.
- Dépréciations : chaque bloc a aussi été exécuté avec `-W always`. Aucun avertissement de dépréciation ni aucun autre avertissement n'apparaît. `RunnableWithMessageHistory` et `InMemoryChatMessageHistory` sont dépréciés dans langchain-core 1.9.1 (vérifié à l'exécution). Ils ne sont donc pas utilisés : le texte de M4 L2 le signale et utilise un historique explicite, `trim_messages` et la persistance LangGraph (`InMemorySaver`). `create_react_agent` (LangGraph) est déprécié lui aussi. Le message d'avertissement renvoie vers `langchain.agents.create_agent`, simplement mentionné.
- Non exécutable ici, relu à la main : les 6 blocs ci-dessus, les blocs `bash` (`pip install`, `export`, `.env`, `uvicorn`, `pytest -q`) et les corrections rédigées (`solution-text`).

## Doubles de test (signalés dans le texte à chaque usage)
- Modèles de chat : `GenericFakeChatModel`, `FakeListChatModel` et `ParrotFakeChatModel` de langchain-core. Trois sous-classes écrites dans les leçons s'y ajoutent :
  - `ModeleFacticeOutils` implémente `bind_tools`. Les doubles fournis ne l'implémentent pas, alors que `with_structured_output` et les appels d'outils en ont besoin.
  - `ModeleEnPanne` simule une panne, pour illustrer retries et solutions de repli.
  - `ModeleRegles` (mini-projet) est un modèle à règles qui émet des `tool_calls`.
- Plongements : `DeterministicFakeEmbedding` sert à montrer qu'un plongement factice est reproductible mais sans aucun sens. `PlongementsLexicaux` est une classe `Embeddings` écrite dans la leçon (n-grammes de caractères hachés avec `HashingVectorizer`) : le texte précise qu'elle n'est que lexicale.

## Points d'attention pour la relecture
- Longueur : plusieurs leçons dépassent les 11 000 caractères recommandés (M3 à M5 : de 11 800 à 15 900). Le mini-projet en fait 15 932, juste sous la limite de 16 000 du validateur : toute addition devra être compensée.
- Ces affirmations n'ont pas pu être vérifiées sur une version installée (paquets absents) et sont formulées sans détail de version :
  - le paquet `langchain` fournit `create_agent` (`langchain.agents`, confirmé indirectement par l'avertissement de LangGraph) et une fonction pour instancier un modèle à partir de son nom (non nommée dans le texte) ;
  - noms des classes d'intégration : `ChatOpenAI`, `ChatAnthropic`, `ChatOllama`, `OpenAIEmbeddings` ;
  - variables `OPENAI_API_KEY` et `ANTHROPIC_API_KEY` ;
  - paramètres `timeout`, `max_retries`, `max_tokens` et `method` ;
  - existence de checkpointers LangGraph pour SQLite et PostgreSQL ;
  - LangServe présenté seulement comme une solution qu'on trouve dans d'anciens tutoriels.
- Les variables `LANGSMITH_TRACING`, `LANGSMITH_API_KEY` et `LANGSMITH_PROJECT` ont été vérifiées dans le code du client `langsmith` 0.16.8 installé.
- Le seuil de pertinence (0,25) et les scores affichés dépendent du double `PlongementsLexicaux`. Le texte rappelle qu'avec un vrai modèle de plongement il faut régler le seuil sur des questions annotées. Une autre version de scikit-learn pourrait changer légèrement les scores (le hachage est déterministe).
- `StrOutputParser` renvoie dans cette version un objet de type `TextAccessor` (sous-classe de `str`). Les exemples affichent donc `isinstance(resultat, str)` plutôt que le nom du type.
- Ordre des clés : `get_usage_metadata_callback` ne garantit pas l'ordre des clés du dictionnaire d'usage (un premier essai a échoué pour cette raison). L'exemple affiche maintenant les valeurs une par une.
- Aucun prix, nom de modèle réel ni taille de contexte n'est donné. Les exemples utilisent `model="nom-du-modele"`, et les prix de l'exercice M5 L2 sont explicitement fictifs.
