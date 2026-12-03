# Excel — rapport de rédaction

- Fichiers : `content/excel.py` (COURSE, M1–M2, QUIZ_M1–M2, MODULES), `content/excel_m3_m5.py` (M3–M5, QUIZ_M3–M5), export `content/build/excel.json`.
- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 495 min pour 480 annoncées).
- `python3 scripts/validate_course.py content/build/excel.json` : **OK**.
- `python3 scripts/check_code_blocks.py content/build/excel.json` : 0 bloc vérifié, 0 avertissement, 0 échec. C'est attendu : la formation
  ne contient aucun code exécutable par ce script (formules en ```` ```text ````, corrections en ```` ```solution-text ````).
- Leçons : de 6 300 à 9 700 caractères. M5 L3 (mini-projet) a une section « Pour aller plus loin » (2 défis corrigés), comme les autres formations.

## Vérification des formules (exécutée)

- Données d'exemple uniques : feuilles Ventes (16 ventes, A1:H17), Produits, Commissions (barème), Clients, toutes données en entier dans les leçons.
- Harnais jetable sous `/tmp/xl` : classeurs créés avec openpyxl (formules françaises traduites automatiquement en anglais : noms de fonctions,
  `;` → `,`, virgule décimale → point), recalculés par `soffice --headless --convert-to xlsx` (LibreOffice 24.2.7.2), puis relus.
  **187 formules contrôlées, 0 écart** (le résultat affiché dans la leçon, l'exercice ou le quiz est égal à la valeur recalculée).
  116 de ces formules figurent mot pour mot dans le cours (leçons et quiz) ; les 71 autres (dont 2 écrites directement en anglais pour TEXTE) sont des variantes par ligne (même formule recopiée, par ex. `H3` au lieu de `H2`)
  ou des contrôles croisés de chiffres cités en prose (par ex. `SOMME.SI.ENS` pour 675 € Nord/Bureau, `SOMMEPROD` pour le total des commissions 76,7 €).
- Totaux des tableaux croisés dynamiques recalculés avec pandas 3.0.5 (`pivot_table`/`groupby`) : tous conformes — région, vendeur, Vendeur × Région,
  Vendeur × Catégorie, Mois × Région, Vendeur × Mois, produits triés, quantités, % du total (47,11 / 52,89 ; 45,62 / 54,38),
  champ calculé (52,59 et 2,525 contre moyenne des prix 71,43), filtre Bureau (675 / 850), top 3 Sud (1 270), actualisation simulée (Nord 1 610), commissions par vendeur.
- Calculs de prose vérifiés à la main : écarts relatifs des graphiques (37 %, ≈ 12 %), rapports de barres d'axe tronqué (≈ 6,7 et ≈ 3,6), numéros de série de dates.

## Non vérifiable avec LibreOffice (relu à la main)

- **RECHERCHEX** : non prise en charge par LibreOffice 24.2 (`#NAME?`). Chaque résultat RECHERCHEX du cours (P04, 3,5, « Introuvable », Papeterie, taux 3 %,
  Lucas) a été vérifié via la formule INDEX/EQUIV (ou SIERREUR) équivalente ; la syntaxe (`[si_non_trouvé]`, mode `-1` en 5e argument) est relue, non exécutée.
- **TEXTE** avec codes de format français (`"jj/mm/aaaa"`, `"mmmm aaaa"` → « janvier 2026 ») : vérifié avec les codes anglais `dd/mm/yyyy` seulement.
- **LIREDONNEESTABCROISDYNAMIQUE**, **références structurées** (`[@Quantité]`, `T_Ventes[Montant]`), **champ calculé**, grouper par mois, segments,
  chronologie, graphiques, sparklines, mise en forme conditionnelle : manipulations d'interface décrites pas à pas, non exécutées. Les chiffres
  qu'elles produisent sont contrôlés par pandas ou par formule.
- `#NOM?`, `#VALEUR!` : LibreOffice renvoie les codes anglais (`#VALUE!` contrôlé) ; les libellés français sont donnés de mémoire.

## Points d'attention pour la relecture

- Libellés d'interface de l'Excel français donnés de mémoire et susceptibles de varier selon la version (le cours le signale) : « Analyse du tableau croisé
  dynamique », « Création de graphique », « Graphiques sparkline », « Connexions de rapport », « Générer GetPivotData », « Abscisses en ordre inverse »,
  « Répéter toutes les étiquettes d'éléments », « Afficher les valeurs ».
- Raccourcis cités (Windows) : F2, F4, Ctrl+1, Ctrl+G (gras), Ctrl+L (créer un tableau, Ctrl+T en anglais), Ctrl+Maj+L (filtre), Alt+= (somme automatique) —
  non testables ici ; Alt+= et Ctrl+L sont les plus à vérifier sur un clavier AZERTY.
- Disponibilité annoncée : SI.CONDITIONS / MAX.SI.ENS « Excel 2019 et suivantes, Microsoft 365 » ; RECHERCHEX « Microsoft 365, Excel 2021 et suivantes, Excel pour le web ».
- Libellés des mois groupés dans un TCD (« janv », « févr », « mars ») : forme courante de l'Excel français, peut différer selon la version.
- Le classeur de travail accumule des colonnes d'essai à droite des données au fil des leçons (TTC en I, Objectif en K, synthèses en N:P et R:S, Stock en T, Commission en U, remise et critères en V:W) ;
  le mini-projet demande de les supprimer avant de créer `T_Ventes` (Commission → I, Objectif → J).
- Objectifs et prérequis précisés sans changer leur sens ; ajout du prérequis « Avoir accès à Microsoft Excel ».
