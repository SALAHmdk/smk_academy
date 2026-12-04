# Traitement du langage (NLP) — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 600 min, de 35 à 45 min par leçon ;
  longueur des leçons : 7 383 à 15 595 caractères)
- Code exécuté : 91 blocs vérifiés, 1 avertissement, 0 échec (`python3 scripts/check_code_blocks.py content/build/nlp.json`).
  Chaque sortie ```` ```text ```` est la sortie réelle du bloc (CPython 3.13, scikit-learn 1.9.1, NumPy 2.5.3,
  PyTorch 2.15 sur CPU). Graines fixées partout (`random.Random(graine)`, `random_state`, `torch.manual_seed(0)`) ;
  le bloc PyTorch le plus long prend environ 6 s. Le résultat de l'entraînement skip-gram est reproductible d'une exécution à l'autre (vérifié).
  - Avertissement unique, voulu : le bloc Hugging Face `transformers` (M5 L2) est explicitement présenté comme
    « non exécuté » (le paquet n'est pas installé et il faudrait télécharger un modèle).
- `python3 scripts/validate_course.py content/build/nlp.json` : OK.
- Non exécutable ici : seulement le bloc `transformers` ci-dessus. Les blocs ```` ```solution-text ```` sont des réponses rédigées.
- Données : aucun téléchargement. Petits corpus français écrits dans les blocs. Pour les modules 4 et 5 (classification),
  les corpus sont **générés** à partir de fragments (`generer_avis`, `generer_messages`) afin de garder des blocs autonomes
  et assez de données (120 avis, 300 messages). Le texte le dit explicitement et rappelle qu'un vrai corpus est plus varié.
  Un essai préalable avec 24 avis écrits à la main donnait des résultats proches du hasard, ce qui justifie ce choix.

## Points d'attention pour la relecture

- **Longueurs** : les leçons M4 (13,4 k à 15,0 k) et le mini-projet (15,6 k) dépassent les 11 000 caractères indicatifs,
  sans franchir la limite de contrôle de 16 000. Cause : chaque bloc recopie le générateur de corpus (environ 1 500 caractères).
  Les étapes 2 et 3 du mini-projet ont été fusionnées en un seul bloc pour passer sous 16 000.
- **Mini-projet** : la section « Pour aller plus loin » (2 défis, corrections rédigées) remplace « Exercices », comme dans les autres formations.
- **Résultats contre-intuitifs, gardés et commentés honnêtement** :
  - le modèle à unigrammes classe déjà bien « je ne recommande pas », parce que « ne » et « pas » n'apparaissent que dans des fragments négatifs.
    La leçon le dit et montre que ce raccourci échoue sur « pas déçu » ; les bigrammes ne corrigent qu'une partie des cas ;
  - une erreur de classification porte sur un avis entièrement positif (« je » et « service client » sont plus fréquents dans les avis négatifs du corpus, ce qui a été vérifié) ;
  - « reçu hier », un fragment neutre, a un coefficient non nul, car il apparaît 11 fois dans des avis positifs et 7 fois dans des avis négatifs (vérifié).
- **`GridSearchCV.score`** renvoie la métrique de `scoring` (F1 macro), pas l'exactitude. Les libellés l'indiquent.
- **Affirmations reprises de mémoire, à relire** : dates (word2vec 2013, article « Attention Is All You Need » 2017,
  hypothèse distributionnelle « au milieu du XXᵉ siècle ») ; familles de modèles (BERT, CamemBERT, FlauBERT, GPT, T5, BART) ;
  disponibilité du raciniseur Snowball français dans NLTK ; description de GloVe (ajustement sur le logarithme des cooccurrences) ;
  fastText et les n-grammes de caractères. Aucun identifiant de modèle Hugging Face n'est cité (placeholder volontaire).
- Une affirmation que j'avais d'abord écrite était fausse et a été retirée : selon elle, scikit-learn émettait un avertissement
  d'incohérence pour des mots vides d'une lettre avec le `token_pattern` par défaut. Le test ne déclenche aucun avertissement dans cette version.
- Les options des quiz ont été réordonnées pour varier la position des bonnes réponses. Les options numériques restent dans l'ordre croissant.
  La correspondance entre chaque bonne réponse et son explication a été revérifiée après le réordonnancement.
