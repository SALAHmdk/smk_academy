# RAG : recherche augmentée — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 430 min pour 420 annoncées)
- Code exécuté : 55 blocs vérifiés par `check_code_blocks.py`, dont 38 comparés à leur sortie (paires `python` + `text`), 0 avertissement, 0 échec (même résultat sur deux exécutions). `validate_course.py` : OK.
- Non exécutable ici : 2 blocs SQL pgvector (M3 L2, exemple et correction). Le texte dit qu'ils ne sont pas exécutés. Ils ont été relus : `vector(n)`, `<=>` / `<->` / `<#>`, `USING hnsw (… vector_cosine_ops) WITH (m, ef_construction)`, `SET hnsw.ef_search`, `ivfflat … WITH (lists)`, `SET ivfflat.probes`, `&&` sur `text[]`. Le prompt de LLM juge (M5 L2) est un bloc `text` qui n'est pas exécuté non plus.
- Simulations signalées dans le texte : les plongements sont simulés par TF-IDF, LSA, un lexique de concepts écrit à la main ou une LSA sur n-grammes de caractères. La génération (`llm_simule`) et le reclasseur (`reclasseur_simule`, une règle écrite à la main) sont simulés eux aussi. Aucun réseau, aucun modèle téléchargé. PyTorch n'est pas utilisé.

## Corrections apportées à rag.py (rédacteur précédent)
- M1 L2 : la sortie affichée était fausse (« prime … 0.45 : répondre ») et contredisait le texte. Elle est remplacée par la sortie réelle (« 0.00 : refuser », « 0.45 »), qui confirme maintenant le texte.
- M2 L2 : « près de quatre fois plus » est devenu « trois fois plus » (1,29 contre 0,43).
- Le reste a été relu et vérifié (sorties, calculs des exercices, renvois aux modules 3 à 5) : il est cohérent avec la mission et avec les modules 3 à 5 rédigés.

## Points d'attention pour la relecture
- Longueur : les leçons M3 à M5 font entre 11 500 et 14 600 caractères, au-dessus des 11 000 recommandés. Le validateur accepte jusqu'à 16 000. Dans rag.py, M1 L2, M1 L3 et M2 L1 dépassent aussi légèrement 11 000.
- Résultats volontairement imparfaits, commentés dans le texte : en M5 L1, l'hybride fait jeu égal avec la recherche vectorielle (il gagne une question et en perd une). En M5 L3, une question sans réponse (« Congés pour un mariage ? ») reçoit une réponse hors sujet, ce qui sert à montrer l'intérêt de l'évaluation.
- Biais de l'exemple, signalé dans M5 L1 : le lexique du plongement simulé a été écrit en connaissant le corpus.
- Affirmations générales à confirmer : k = 60 comme valeur d'origine de la RRF ; des études sur la moindre exploitation d'une information placée au milieu d'un long contexte ; les biais des LLM juges. Elles sont formulées de façon prudente, sans chiffres.
- Le comportement des filtres pgvector avec les index approximatifs dépend des versions. Le texte le dit et renvoie à la documentation, sans citer de version.
- Résultats aléatoires fixés par graine (`default_rng(0)`, `random_state=0`) : KMeans, TruncatedSVD. Ils sont stables sur deux exécutions ici. Une autre version de NumPy ou de scikit-learn pourrait changer légèrement les chiffres de M3 L1 et de M5 L3.
