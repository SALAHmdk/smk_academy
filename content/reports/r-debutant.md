# R pour débutants — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 600 min)
- Fichiers : `content/r_debutant.py` (COURSE, M1–M2, QUIZ_M1–M2, MODULES), `content/r_debutant_m3_m5.py` (M3–M5, QUIZ_M3–M5), export `content/build/r-debutant.json`
- Code exécuté : **157 blocs vérifiés, 0 avertissement, 0 échec** (`scripts/check_code_blocks.py`, Rscript 4.3.3 avec dplyr, tidyr, ggplot2) ;
  `scripts/validate_course.py` : OK.
  Chaque bloc ```r / ```solution-r est autonome : il recrée ses données et charge ses packages (`library(dplyr)`, `library(ggplot2)`, `library(tidyr)`).
  Les sorties ```text sont celles de R réel. Deux blocs montrent volontairement une erreur, vérifiée sur la dernière ligne du message :
  `prnt("test")` (M1 L1) et le `+` en début de ligne avec ggplot2 (M5 L1, exercice 3).
- Non exécutable ici : rien côté R. Les blocs ```solution-text sont des réponses rédigées, relues à la main.

## Choix de présentation

- Les résultats de `group_by() |> summarise()` sont des tibbles. Leur affichage dépend de la locale et de la version
  de pillar (`3 x 2` ou `3 × 2`). Ils sont donc présentés en **tableaux Markdown**, avec des valeurs contrôlées sous R.
  Les blocs correspondants sont tout de même exécutés sans erreur. Pour les pivots tidyr, le résultat est affiché via `as.data.frame()`, ce qui est expliqué dans la leçon.
- Les lignes `install.packages()` sont laissées en commentaire dans les blocs de code (pas d'installation ni d'accès réseau
  lors de la vérification), pratique expliquée dans M1 L3.
- Les graphiques ggplot2 sont générés (les blocs passent) mais pas montrés : le rendu attendu est décrit en prose.

## Points d'attention pour la relecture

- Le message d'erreur ggplot2 cité dans M5 L1 (« Cannot use `+` with a single argument ») dépend de la version installée. La leçon le signale.
- Syntaxe récente : pipe natif `|>` (R ≥ 4.1) et `linewidth` (ggplot2 ≥ 3.4). Les deux sont signalés dans le texte.
- Longueur : 4 leçons (M1 L2, M2 L1, M2 L2, M2 L3) sont sous la cible de 6 000 caractères (5 000 à 5 800 ; minimum du validateur : 2 500) ; M4 L1 fait 11 500 caractères. Le mini-projet
  (M5 L3) fait 12 300 caractères, au-dessus de la cible de 11 000 mais sous la limite de 16 000 : chaque bloc recrée les données.
- Les noms de menus RStudio et l'offre Posit Cloud sont présentés comme susceptibles d'évoluer. Aucun prix ni numéro de version d'outil n'est donné.
- Données d'exemple fictives (prénoms, « Boutique Lumière ») ; jeux intégrés `iris` et `mtcars`.
