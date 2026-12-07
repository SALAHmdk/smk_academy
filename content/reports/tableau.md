# Tableau — rapport de rédaction

- Fichiers : `content/tableau.py` (COURSE, M1–M2, QUIZ_M1–M2, MODULES), `content/tableau_m3_m5.py` (M3–M5, QUIZ_M3–M5), export `content/build/tableau.json`.
- Métadonnées reprises de la mission (`slug` tableau, niveau intermédiaire, 480 min, position 52, catégorie business-intelligence, `Tb`).
  Objectifs et prérequis précisés sans en changer le sens (prérequis « Excel » détaillé, plus l'accès à Tableau Desktop ou à Tableau Public).
- Modules / leçons / questions : 5 / 15 / 50 ; durée cumulée des leçons : 480 min.
- `python3 scripts/validate_course.py content/build/tableau.json` : **OK**.
- `python3 scripts/check_code_blocks.py content/build/tableau.json` : **9 blocs vérifiés, 0 avertissement, 0 échec**.
- Leçons : de 6 989 à 11 181 caractères. M1 L1 (11 181) dépasse un peu les 11 000 conseillés, car elle contient le jeu de données complet (22 lignes × 12 colonnes).
- Mini-projet (M5 L3) : tableau de bord « Ventes et rentabilité » de Nova Bureau (entreprise fictive), avec LOD FIXED, calcul de table (cumul annuel),
  paramètre Top N, action de filtre et action de mise en surbrillance, grille d'autoévaluation et 2 défis corrigés.

## Vérification des chiffres (exécutée)

- Un seul jeu de données fictif : 22 lignes de commande (20 commandes, 6 clients, 2025-2026), plus les tables Objectifs et Retours.
- **9 blocs ```python (pandas 3.0.5) dans le cours, suivis de leur sortie réelle** : pivot (melt), duplication par jointure, agrégations par région,
  Top N avec et sans filtre de contexte, ratio agrégé contre moyenne des ratios, calculs de table (cumuls selon trois adressages, % du total
  par table et par année, différence en % d'une année sur l'autre), LOD FIXED / INCLUDE / EXCLUDE et leur interaction avec les filtres
  (Année = 2026 ; Catégorie sans Fournitures), Top N / ensemble / groupe / classes, indicateurs du mini-projet.
  Les sorties ont été produites en exécutant les blocs, puis contrôlées par `check_code_blocks.py`.
- **Harnais séparé** (`/tmp/tb/verify.py`, hors dépôt, jetable) : **70 contrôles, 0 écart** sur les chiffres cités en prose, dans les exercices
  et dans les quiz (tableau de texte Région × Catégorie, trimestres, parts des catégories, classement des produits, filtres de mesure,
  rangs, différences, part du Sud, villes et ratios, effet d'une action de filtre sur le Sud et sur Lille, objectifs atteints, retours,
  défis du mini-projet…). Il vérifie aussi que le tableau Markdown de la leçon 1 est identique, cellule par cellule, aux données utilisées.
- Fonctions de chaîne et de date (LEFT, MID, SPLIT, REPLACE, DATEDIFF, DATEADD, DATEPART) : résultats recalculés avec leurs équivalents
  Python ; `DATEDIFF('month')` et `DATEDIFF('year')` recalculés selon la règle des frontières franchies.

## Non exécutable ici (relu à la main)

- **Tableau n'est pas disponible** : aucune formule Tableau (blocs ```text : champs calculés, LOD, calculs de table, `LOOKUP(ATTR(...), 0)`,
  `RUNNING_SUM`, `WINDOW_AVG`, `TOTAL`, `IFNULL`, `ZN`…) n'a été exécutée ; la syntaxe a été relue, et les résultats annoncés
  reposent sur le recalcul pandas.
- Toutes les manipulations d'interface (menus, boîtes de dialogue, actions, disposition téléphone, histoires, publication) sont décrites
  de mémoire, sans pouvoir être testées.

## Points d'attention pour la relecture

- **Libellés de l'interface française** donnés de mémoire et formulés prudemment (le cours prévient qu'ils peuvent varier) : « Montre-moi »,
  « Repères », « Ajouter au contexte », « Calcul de table rapide », noms des options d'adressage (« Table (horizontal) », « Table (vers le bas) »,
  « Volet », « Cellule », « Dimensions spécifiques » — signalés comme approximatifs, avec *Compute Using*), « Créer > Classes » (*Bins*),
  « Rôle géographique > Créer à partir de », « Modifier les emplacements », « Couches de carte », « Aperçu de l'appareil »,
  « Utiliser comme filtre », « Fusionner les champs non correspondants », « Options de performances » des relations,
  « Aide > Paramètres et performances > Démarrer l'enregistrement des performances », type de repère Gantt (*Gantt Bar*).
- **Ordre des opérations** : version simplifiée (8 étapes) ; la place exacte des étapes finales (totaux, prévisions, lignes de tendance) n'est pas détaillée.
- **Palette par défaut sur Couleur** : le cours dit « en général » séquentielle si toutes les valeurs sont positives, divergente sinon.
- **EXCLUDE entouré de SUM** dans `SUM([Ventes]) / SUM({ EXCLUDE [Catégorie] : SUM([Ventes]) })` : forme courante ; le cours mentionne
  que MIN/MAX sont souvent préférés. À confirmer par un relecteur ayant Tableau.
- Faits produits cités sans date ni version, hors l'appartenance à Salesforce « depuis 2019 » et l'ancien nom *Tableau Online* de Tableau Cloud.
  Aucun prix, aucune édition ni licence détaillée. Tableau Bridge, abonnements, alertes, vues personnalisées, certification des sources : cités
  comme fonctionnalités, sans détail de disponibilité selon l'offre.
- Équivalences Power BI volontairement prudentes (FIXED ≈ `CALCULATE` + `ALLEXCEPT`, Top N de visuel, Tableau Bridge ≈ passerelle locale).
- Données entièrement fictives (Nova Bureau, Agence Horizon, Mairie de Valbreuil…), sans courriel ni donnée personnelle réelle.
