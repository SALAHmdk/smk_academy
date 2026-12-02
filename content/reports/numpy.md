# NumPy — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 360 min)
- Code exécuté : 171 blocs vérifiés, 0 avertissement, 0 échec (`python3 scripts/check_code_blocks.py content/build/numpy.json`).
  Chaque sortie ```` ```text ```` a été produite en exécutant réellement le bloc avec NumPy 2.5.3 (CPython 64 bits) ;
  toutes les démos d'erreur (forme non rectangulaire, reshape impossible, IndexError, `and` sur un tableau,
  `+=` int/float, broadcasting incompatible, matmul, LinAlgError) sont vérifiées par leur dernière ligne.
  Aléatoire : toujours `np.random.default_rng(42)` (ou 7 pour montrer une autre graine).
- `python3 scripts/validate_course.py content/build/numpy.json` : OK.
- Quiz : les 50 réponses ont été vérifiées (les extraits de code et les résultats annoncés ont été exécutés).
- Non exécutable ici : rien. Seul `pip install numpy` (bloc bash) n'a pas été exécuté.

## Points d'attention pour la relecture

- **Durées mesurées (M5 L2)** : les deux programmes de chronométrage n'ont volontairement pas de bloc ```` ```text ```` (sortie variable).
  Le texte cite les ordres de grandeur mesurés sur la machine de rédaction : ≈ 10× (une mesure, 9 à 12× sur 3 essais)
  et ≈ 50× (meilleur temps `timeit`, 55× mesuré), avec la mention que cela dépend de la machine.
- **Mémoire (M5 L2)** : `sys.getsizeof(500)` = 28 octets et 8 octets par référence de liste sont propres à CPython 64 bits ;
  le texte le précise.
- **Affichage NumPy 2.x** : la leçon M1 L1 explique `np.float64(13.6)` (repr depuis NumPy 2.0). Avec NumPy 1.x,
  quelques sorties `repr` différeraient ; les sorties `print()` utilisées partout ailleurs sont stables.
- **Message d'erreur `a += 0.5`** (M2 L2) : la dernière ligne affichée est le nom interne
  `numpy._core._exceptions._UFuncOutputCastingError` ; il peut changer d'une version à l'autre.
- **Tirages aléatoires** : les valeurs dépendent de l'algorithme de `default_rng` (PCG64) ; stables d'une version à l'autre
  en pratique, mais non garanties par contrat par NumPy.
- **Affirmations à vérifier** : « la documentation de NumPy recommande `default_rng` pour tout nouveau code » et
  « `np.vectorize` n'est pas conçu pour la performance » (formulations reprises de mémoire, sans citation).
- **Longueurs** : M5 L3 (mini-projet) fait ≈ 13 300 caractères, au-dessus des 11 000 indicatifs (le contrôle accepte
  jusqu'à 16 000) ; les données sont répétées dans chaque étape pour que chaque bloc soit autonome et vérifiable.
  M2 L1 est juste au-dessus du minimum (≈ 6 000).
- Le mini-projet M5 L3 a une section « Pour aller plus loin » (2 défis corrigés) au lieu de « Exercices ».
- Les fichiers s'appellent `numpy_cours.py` / `numpy_cours_m3_m5.py` (pas `numpy.py`, qui masquerait la bibliothèque) ;
  slug de la formation : `numpy`.
