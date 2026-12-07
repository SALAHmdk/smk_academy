# Power BI — rapport de rédaction

- Fichiers : `content/power_bi.py` (COURSE, M1–M2, QUIZ_M1–M2, MODULES), `content/power_bi_m3_m5.py` (M3–M5, QUIZ_M3–M5), export `content/build/power-bi.json`.
- Métadonnées reprises de la mission (`power-bi`, position 51, intermediaire, 540 min, business-intelligence, « BI ») ; objectifs et prérequis précisés sans en changer le sens (ajout de « Avoir accès à Power BI Desktop (application Windows) »).
- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 555 min pour 540 annoncées). Chaque quiz : 7 `single`, 2 `multiple`, 1 `true_false`.
- `python3 scripts/validate_course.py content/build/power-bi.json` : **OK**.
- `python3 scripts/check_code_blocks.py content/build/power-bi.json` : 0 bloc vérifié, 0 avertissement, 0 échec. Attendu : aucun bloc exécutable par ce script
  (27 blocs ```` ```dax ````/```` ```solution-dax ````, 10 blocs ```` ```powerquery ````/```` ```solution-powerquery ```` pour le langage M, le reste en ```` ```text ````).
- Longueurs : de 6 950 à 10 040 caractères, sauf M5 L2 « Concevoir, publier et gouverner » (13 130) et M5 L3 mini-projet (12 850), au-dessus des 11 000 conseillés
  (sous la limite de 16 000 du validateur) : M5 L2 couvre conception, accessibilité, signets, publication, actualisation, passerelle, partage, gouvernance et performances.

## Vérification des chiffres (exécutée, à part)

- Données uniques et fictives : Lumen Café (7 produits, 6 clients, 3 régions, 24 ventes janvier–avril 2025 et 2026), données en entier en M1 L1.
- Pas de bloc Python dans les leçons (public venant d'Excel). Harnais jetable `/tmp/pbi/data.py` + `/tmp/pbi/verif.py` (pandas) : **125 contrôles, 0 écart**,
  couvrant chaque résultat chiffré des leçons, exercices et quiz : totaux (8 124 / 3 651 / 4 473 €), comptages, moyennes (panier 304,25 / 372,75 / 338,50 €),
  comptages distincts (6 au total, non additifs), coût et marge (4 612 / 3 512 €, 43,11 / 43,33 / 43,23 %), parts (catégories, régions, avec et sans filtre 2026),
  CALCULATE/FILTER (grandes ventes 1 140 / 2 478 / 3 618 €, clients > 1 000 € : 5 / 1 / vide), cumul annuel (1 410 → 4 473 ; 1 170 → 3 651),
  N-1 et évolution (20,51 / 33,77 / 4,32 / 44,10 / 22,51 %), mois et trimestre précédents, nettoyage du fichier clients (8 → 7 → 6 lignes, 5 → 3 régions),
  dépivotage (12 lignes) et objectifs (taux d'atteinte 55,20 / 74,38 / 109,00 / 73,33 %), tailles de vente (10 / 8 / 6), propagation des filtres (Sud 3 537 €, Thé par client),
  matrices Région × Année et Client × Année, extraction Ouest 2026, **résultats du rôle RLS Nord** (1 110 / 1 380 €, 4 ventes, 2 clients, marge 476 / 596 €, 24,32 %), nombre de jours des calendriers (730, 366, 485).
- Le harnais n'est pas conservé dans le dépôt (consigne : aucun autre fichier) ; il se reconstruit à partir des tableaux de M1 L1.

## Non exécutable ici (relu à la main)

- **DAX** (toutes les mesures, colonnes et tables, rôles RLS, `LOOKUPVALUE`/`USERPRINCIPALNAME`) et **M** (Éditeur avancé, `Table.*`, `JoinKind.*`) : relus, non exécutés ; le cours le signale (M2 L3, M4 L1).
  Les résultats DAX annoncés reposent sur la sémantique documentée, simulée avec pandas (remplacement de filtre par CALCULATE, ALL ne levant pas la RLS, total recalculé, ligne Épicerie affichée quand une mesure est non vide).
- Manipulations d'interface (Power Query, vues, relations, visuels, interactions, info-bulles, mise en forme conditionnelle, signets, publication, actualisation, passerelle, RLS dans le service) : décrites pas à pas, non testées.

## Points d'attention pour la relecture

- Libellés de l'interface française donnés de mémoire, présentés prudemment (le cours dit que l'interface évolue) : « Tableau »/« Données » (vue), volet « Données »/« Champs »,
  « Dépivoter les autres colonnes », « Colonne pivot », « Mettre en majuscules chaque mot », « Utilisation des paramètres régionaux… », « Afficher la requête native »,
  « Marquer comme table de dates », « Trier par colonne », « Masquer dans la vue rapport », « Modifier les interactions », « Paramètres du segment », « Éléments de cellule »,
  « Extraction »/« Extraire », « Afficher en tant que », « Tester en tant que rôle », « Analyseur de performances » (onglet Affichage ou Optimiser). Emplacement du réglage
  « info-bulle de type Page de rapport » volontairement indiqué comme variable ; option « Switch values to rows » citée en anglais faute de libellé français sûr.
- `FORMAT([Date], "mmm")` : abréviations françaises (« janv. ») annoncées comme dépendant des paramètres régionaux du modèle ; alternative `SWITCH` donnée en exercice.
- Séparateurs DAX : virgule et point par défaut, « une option permet selon les versions d'adopter les séparateurs locaux » (formulation prudente).
- M1 L2 exercice 3 : comportement d'un poste en anglais (États-Unis) sur des dates jj/mm (dates ≤ 12 mal lues, autres en erreur) — logique standard, non testée dans Power Query.
- `TOTALYTD(..., "6/30")` pour un exercice décalé : format de date de fin repris de l'usage documenté.
- RLS : « ne s'applique qu'aux Lecteurs ; Administrateurs, Membres et Contributeurs voient tout » ; « Publier sur le web » public sans authentification ; passerelle nécessaire pour les sources locales — faits stables, à revérifier si la documentation change.
- Aucun prix ni quota de licence cité (nombre d'actualisations par jour renvoyé à la documentation). Statistique citée : daltonisme « environ un homme sur douze ».
- Répartition des bonnes réponses : l'option B (index 1) est la plus fréquente dans plusieurs quiz, sans être systématique.
