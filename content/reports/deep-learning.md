# Deep Learning — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 900 min)
- Code exécuté : 114 blocs vérifiés, 1 avertissement, 0 échec (`python3 scripts/check_code_blocks.py content/build/deep-learning.json`).
  Toutes les sorties ```` ```text ```` ont été produites en exécutant réellement chaque bloc (PyTorch 2.15.0, CPU, 2 threads,
  NumPy 2.5.3, scikit-learn 1.9.1). Chaque bloc est autonome, fixe `torch.manual_seed` (et un `torch.Generator` pour
  les DataLoader / augmentations), et s'exécute en 2 à 8 s sur CPU (import de torch ≈ 2 s inclus).
  Démos d'erreur vérifiées par leur dernière ligne : dtype du produit matriciel, `.numpy()` sur un tenseur avec gradient,
  cibles float pour `CrossEntropyLoss`, `nn.Linear` mal dimensionné après une convolution, `load_state_dict` incompatible.
  - Avertissement (1) : M5 L2, bloc `torchvision` (ResNet-18 pré-entraîné) — volontairement non exécuté
    (pas de torchvision ni d'accès réseau) ; le texte le signale explicitement.
- `python3 scripts/validate_course.py content/build/deep-learning.json` : OK.
- Données : uniquement générées (make_moons, make_classification, make_blobs, séries sinusoïdales bruitées,
  séquences aléatoires) ou `load_digits` ; aucun téléchargement. Fichiers écrits uniquement dans `tempfile.TemporaryDirectory`
  (sauf `courbes.png` en M3 L2, écrit dans le dossier courant d'exécution, comme dans un vrai script).
- Non exécutable ici : le bloc torchvision ci-dessus ; `pip install torch` (bash) ; les fragments de schéma
  (boucle type, extraits à corriger) sont en ```` ```text ```` / ```` ```solution-text ```` et ne sont pas exécutés.

## Points d'attention pour la relecture

- **Reproductibilité des sorties** : vérifiées sur cette machine (CPU, 2 threads). Sur un autre nombre de threads / une autre
  version de PyTorch, les derniers chiffres des pertes pourraient varier ; les valeurs sont arrondies à 3 décimales
  (4 pour quelques MSE) et la formation le signale (M1 L1, M5 L3).
- **Temps d'exécution** : la machine était partagée et chargée pendant la vérification (contrôle complet ≈ 5 min) ;
  les blocs les plus lourds (M5 L2 transfert, M5 L3 programme complet, M3 L1 boucle par mini-lots) prennent ~8 s seuls.
  Sous forte charge, ils restent sous la limite de 20 s mais avec moins de marge.
- **Affirmations de mémoire à vérifier** : `weights_only=True` par défaut depuis PyTorch 2.6 (confirmé par le message
  d'erreur de torch.load ici) ; `nn.BCELoss` plafonne le log à −100 (observé : perte 100.0) ; momentum par défaut de
  BatchNorm = 0,1 ; poids d'attention de `nn.MultiheadAttention` moyennés sur les têtes par défaut (observé : forme (2, 5, 5)) ;
  API torchvision `resnet18(weights=ResNet18_Weights.DEFAULT)` / `weights.transforms()` (non exécutée).
- **Démonstration du transfert (M5 L2)** : modèle « pré-entraîné » fabriqué sur 1 000 images de load_digits (10 chiffres),
  puis tâche pair/impair avec 20 exemples, moyenne sur 5 tirages (0,803 de zéro vs 0,852 avec transfert, gain sur les
  5 tirages). L'écart est modeste et sensible aux réglages ; le texte le dit.
- **Longueurs** : plusieurs leçons dépassent les 11 000 caractères indicatifs (max 15 103 pour M5 L2, sous la limite de
  16 000 du contrôle) car chaque bloc répète la préparation des données pour rester autonome.
- **Durées** : 55 à 70 min par leçon (au-dessus de la fourchette 20–45 min) pour atteindre les 900 min annoncées.
- **Quiz** : positions des bonnes réponses réparties automatiquement (réordonnancement des options des questions `single`) ;
  les 50 réponses ont été relues, les calculs des questions (formes, paramètres, MSE, dérivée) vérifiés.
- Le mini-projet (M5 L3) contient « Pour aller plus loin » (3 défis corrigés) au lieu de « Exercices ».
- Pas de rendu LaTeX sur la plateforme : formules écrites en texte/Unicode (aucun `$`).
