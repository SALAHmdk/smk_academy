# Pandas — rapport de rédaction

- Fichiers : `content/pandas_cours.py` + `content/pandas_cours_m3_m5.py` (pas `pandas.py`, qui masquerait la bibliothèque) ; slug `pandas` → `content/build/pandas.json`.
- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 540 min, conforme au catalogue).
- `python3 scripts/validate_course.py content/build/pandas.json` : OK.
- Code exécuté : `python3 scripts/check_code_blocks.py content/build/pandas.json` → **148 blocs vérifiés, 2 avertissements, 0 échec**.
  Toutes les sorties ```` ```text ```` ont été produites en exécutant réellement chaque bloc (`python3 -I`, dossier temporaire)
  avec pandas 3.0.5, NumPy 2.5.3, openpyxl 3.1.5, matplotlib 3.11.2, CPython 3.13.
  Les démos d'erreur (KeyError avec `loc`, `and` sur une Series, `astype(int)` sur « dix », `pivot` avec doublons) sont vérifiées par leur dernière ligne.
  - Avertissement 1 (M1 L3) : `pd.read_csv("ventes.csv")`, exemple de syntaxe sur un fichier qui n'existe pas (fragment volontaire).
  - Avertissement 2 (M1 L3) : `pd.read_excel("rapport.xlsx", ...)` / `to_excel`, même chose ; l'aller-retour Excel réel est montré juste après avec `io.BytesIO`.
- Données : toutes créées dans le code (`io.StringIO` pour `read_csv`, `io.BytesIO` pour Excel) ; noms et emails fictifs (`@exemple.fr`).
- Non exécutable ici : rien. Seul `pip install pandas` (bloc bash) n'a pas été exécuté.
- Quiz : les réponses qui dépendent d'un résultat de code (alignement `a + b`, `clip`, `to_numeric`, `Timedelta.days`, `NaT`, `loc[0:2]`, affectation en chaîne, `pivot_table` sans `aggfunc` = moyenne) ont été exécutées.

## Points d'attention pour la relecture

- **Spécificités pandas 3**, décrites d'après l'exécution : dtype `str` pour le texte (avec la mention « `object` avec pandas 2 »),
  dates en `datetime64[us]`, copie à l'écriture par défaut (un sous-tableau modifié n'affecte pas l'original, affectation en chaîne
  sans effet + avertissement `ChainedAssignmentError`). « `SettingWithCopyWarning` n'existe plus en pandas 3 » : vérifié (`pandas.errors` ne contient plus cette classe en 3.0.5).
- **Affichages dépendants de la version** : `memory usage` de `info()`, en-têtes des `describe()`, libellé `Freq: MS` / `Freq: M`,
  message de `MergeError` (on n'en affiche que la première ligne). Avec pandas 2.x, plusieurs sorties différeraient (`object` au lieu de `str`, `[ns]` au lieu de `[us]`).
- **matplotlib** : les blocs de la leçon M5 L2 et du mini-projet importent matplotlib (installé ici, mais absent de la liste des bibliothèques
  garanties de `docs/REDACTION_FORMATIONS.md`). S'il manquait sur la machine de contrôle, ces blocs échoueraient. Ils utilisent `matplotlib.use("Agg")`
  et `savefig` (pas de fenêtre) ; les images ne sont pas intégrées aux leçons.
- **Message d'erreur `and` sur une Series** (M2 L2) : le texte cite la vraie sortie, qui mentionne `a.bool()` ; c'est le message de pandas 3.0.5, il pourrait évoluer.
- **Longueurs** : M5 L3 (mini-projet) ≈ 13 100 caractères, au-dessus des 11 000 indicatifs (le contrôle accepte 16 000), car les données sont
  répétées dans chaque étape pour garder des blocs autonomes et vérifiables. Les autres leçons font entre 7 800 et 10 600 caractères.
- Le mini-projet a une section « Pour aller plus loin » (2 défis corrigés) au lieu de « Exercices », comme les autres formations.
- Objectifs et prérequis du catalogue légèrement précisés (sens inchangé) : ex. « Charger et explorer des données (CSV, Excel, Series et DataFrame) ».
