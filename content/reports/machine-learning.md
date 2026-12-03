# Machine Learning — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 900 min, de 50 à 75 min par leçon)
- Code exécuté : 108 blocs vérifiés, 0 avertissement, 0 échec (`python3 scripts/check_code_blocks.py content/build/machine-learning.json`).
  107 blocs Python sont suivis d'une sortie ```` ```text ```` produite en exécutant réellement le bloc
  (scikit-learn 1.9.1, NumPy 2.5.3, pandas 3.0.5, matplotlib 3.11.2, CPython 3.13).
  Un seul bloc n'a pas de sortie : le code fautif de l'exercice « Trouver l'erreur » (M2 L3), qui s'exécute sans erreur.
  La démonstration d'erreur `ValueError: Input X contains NaN.` (M2 L1) est vérifiée par sa ligne essentielle ;
  le texte précise que le message complet est plus long.
- `python3 scripts/validate_course.py content/build/machine-learning.json` : OK.
- Données : uniquement des jeux intégrés à scikit-learn (`load_iris`, `load_wine`, `load_diabetes`, `load_breast_cancer`,
  `make_classification`) ou des données fictives générées dans chaque bloc (`np.random.default_rng(graine)`) ;
  aucun téléchargement. `random_state` / graine fixés partout.
- Rigueur méthodologique appliquée dans tous les exemples : séparation entraînement/test avant tout prétraitement,
  `Pipeline` / `ColumnTransformer`, validation croisée sur l'entraînement seul, test utilisé une fois.
  Démonstration chiffrée d'une fuite (SelectKBest hors pipeline sur du bruit : 0,89 contre 0,52).
- Quiz : les calculs annoncés (MAE/MSE/RMSE, précision/rappel, Gini, sigmoïde, nombre de combinaisons) ont été vérifiés ;
  les chiffres cités dans les questions sont ceux des sorties réelles des leçons.
- Non exécutable ici : rien. Les blocs ```` ```solution-text ```` sont des réponses rédigées.

## Points d'attention pour la relecture

- **Durées** : la consigne indique 20–45 min par leçon, mais 15 leçons × 45 min = 675 min, loin des 900 min annoncées.
  J'ai privilégié la somme (900 min) avec des leçons de 50 à 75 min ; à ajuster si la consigne par leçon prime.
- **Longueurs** : 7 leçons dépassent les 11 000 caractères indicatifs (jusqu'à 15 972 pour le mini-projet, limite de
  contrôle 16 000). Cause principale : chaque bloc est autonome et recrée ses données (5 à 20 lignes répétées).
  Le mini-projet a été resserré pour passer sous 16 000 (ses deux défis « Pour aller plus loin » sont des réponses rédigées,
  et une forêt contrainte a été intégrée au tableau comparatif de l'étape 2).
- **Dépendance de version** : `root_mean_squared_error` (scikit-learn ≥ 1.4), `sparse_output` de `OneHotEncoder` (≥ 1.2),
  affichages `repr` de NumPy 2 / pandas 3. Les valeurs numériques (scores, coefficients, tirages `default_rng`)
  peuvent varier légèrement avec d'autres versions.
- **Affirmations reprises de mémoire et vérifiées localement** : régularisation L2 par défaut de `LogisticRegression`
  (`l1_ratio=0.0`, `penalty` déprécié en 1.9 — le cours ne mentionne pas `penalty`), `ConvergenceWarning` sans mise
  à l'échelle sur `load_breast_cancer`, départage des égalités par `GridSearchCV` (premier rang, `argmin`),
  `cv=entier` → `StratifiedKFold` sans mélange pour un classifieur, normalisation des colonnes de `load_diabetes`
  (somme des carrés = 1, vérifiée par un bloc exécuté).
- **Affirmations générales non chiffrées** (à relire) : biais de `feature_importances_` vers les variables à nombreux seuils,
  supériorité de `RandomizedSearchCV` à budget égal sur de grands espaces, effet de `class_weight="balanced"` sur la
  calibration des probabilités.
- Résultats parfois contre-intuitifs laissés tels quels et commentés honnêtement : `k = 1` meilleur en validation croisée
  sur `load_wine` (écart non significatif), `min_samples_leaf=10` n'améliorant pas la forêt sur les tumeurs,
  `Ridge` progressant très légèrement jusqu'à `alpha = 100` sur `load_diabetes`.
- Le bloc matplotlib (M5 L1) utilise le moteur `Agg` et enregistre `courbe_validation.png` dans le dossier courant
  (dossier temporaire lors du contrôle) ; aucune image n'est intégrée au cours.
- Le mini-projet (M5 L3) a une section « Pour aller plus loin » (2 défis corrigés) au lieu de « Exercices ».
