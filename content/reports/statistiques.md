# Statistiques pour la data — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 600 min)
- Fichiers : `content/statistiques.py` (COURSE, M1–M2, QUIZ_M1–M2, MODULES), `content/statistiques_m3_m5.py` (M3–M5, QUIZ_M3–M5), export `content/build/statistiques.json`
- Code exécuté : 102 blocs vérifiés, 0 avertissement, 0 échec (`scripts/check_code_blocks.py`) ; `scripts/validate_course.py` : OK.
  Environnement de vérification : Python 3.13, numpy 2.5.3, pandas 3.0.5, scipy 1.18.1.
- Non exécutable ici : rien. Tous les blocs ```python sont autonomes (chacun recrée ses données). Les blocs
  ```solution-text sont des réponses rédigées relues à la main.

## Contenu

1. Décrire des données : types de variables, fréquences (cumulées), moyenne / médiane / mode, moyenne pondérée,
   variance et écart-type (population ÷ n vs échantillon ÷ n − 1, `ddof` : numpy 0 par défaut, pandas 1), CV.
2. Distributions et probabilités : quantiles (méthodes de calcul), IQR, Tukey vs score z, asymétrie,
   règles de probabilité, conditionnelle, Bayes (dépistage), binomiale, Poisson.
3. Loi normale (cdf / sf / ppf, z), échantillonnage, erreur standard, TCL par simulation, IC d'une moyenne
   (Student) et d'une proportion (Wald, Wilson), taille d'échantillon ; interprétation correcte des IC
   (tableau des formulations justes / fausses + simulation de couverture : 951 / 1000).
4. Tests : définition correcte de la p-valeur, erreurs de type I / II, puissance (simulées), t à un échantillon,
   Welch, apparié, d de Cohen, tests multiples / Bonferroni, khi-deux d'ajustement et d'indépendance, V de Cramér,
   correction de Yates.
5. Corrélation (Pearson, Spearman, facteur de confusion simulé, corrélation ≠ causalité), régression linéaire
   simple (moindres carrés, R², résidus, IC de la pente, extrapolation), mini-projet (test A/B fictif simulé :
   description, IC, Welch, khi-deux, régression, synthèse rédigée, comparaison avec la « vérité » simulée,
   dont une erreur de type II illustrée).

## Points d'attention pour la relecture

- Mini-projet (M5 L3) : 14 803 caractères, au-dessus de la cible de 11 000 (sous la limite de 16 000 du validateur) ;
  environ 2 000 caractères viennent de la répétition du bloc de création des données, nécessaire pour que chaque
  bloc s'exécute seul.
- Plusieurs exemples utilisent des simulations (`np.random.default_rng(graine)`) : les sorties sont reproductibles
  avec cette version de numpy, mais les flux aléatoires peuvent changer entre versions majeures de numpy ;
  les textes le précisent (« avec la même version de numpy »).
- pandas 3 affiche `str` pour les colonnes texte (`object` avant la 3.0) : signalé dans M1 L1.
- Noms de fonctions Excel en français (`ECARTYPE.PEARSON` / `ECARTYPE.STANDARD`) donnés de mémoire, non vérifiables ici.
- Aucune formule en LaTeX : notation texte (√, Σ, x̄, μ, σ, p̂). Vérifier qu'ils s'affichent bien avec la police du site.
- Les quiz ont la bonne réponse répartie sur les positions 0 à 3 ; les questions `multiple` ont surtout les réponses 0–2.
