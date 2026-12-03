# C# pour débutants — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 670 min pour 780 annoncées ;
  les leçons sont plafonnées à 45 min selon les consignes ; `validate_course.py` accepte l'écart).
- Code exécuté avec le SDK .NET 10 (10.0.114), projet console `net10.0`, `ImplicitUsings` et `Nullable` activés :
  **148 blocs `csharp` / `solution-csharp`, 139 exécutés avec succès, 9 avertissements, 0 échec.**
  Toutes les sorties ```` ```text ```` qui suivent un bloc C# sont les sorties réelles.
  `validate_course.py` : OK.
  Les lancements complets de `scripts/check_code_blocks.py` étaient interrompus par un arrêt externe au bout de
  quelques minutes. Le script a donc été exécuté module par module, sur des extraits temporaires du JSON
  (le module 2 leçon par leçon, car la boucle de saisie attend 120 s) : 30 + 33 + 27 + 31 + 18 =
  139 blocs vérifiés, 9 avertissements, 0 échec.
- Les 9 avertissements sont volontaires (blocs non autonomes) :
  - 2 erreurs de compilation volontaires (M1 L1 : point-virgule oublié, exercice « Trouvez les erreurs »). Le
    message réel est bien `Program.cs(1,29): error CS1002: ; expected`, comme indiqué dans la leçon ;
  - 1 saisie au clavier en boucle `do … while` (M2 L2) : sans entrée, `ReadLine` renvoie `null` et la boucle
    attend jusqu'au délai maximal ;
  - 1 fragment de classes sans instruction (`protected`, M3 L2) ;
  - 1 exercice où l'erreur est le sujet (M4 L3 : `catch (Exception)` avant `catch (FormatException)`, erreur CS0160) ;
  - 4 étapes du mini-projet (M5 L3), présentées séparément.
- Mini-projet testé en entier : les 4 blocs ont été assemblés dans un seul `Program.cs`, compilés, puis exécutés
  avec des saisies scriptées. La session d'exemple, le contenu de `taches.txt`, le rechargement (« 3 tâche(s)
  chargée(s). »), les erreurs (titre vide, point-virgule, numéro invalide, tâche inexistante) et le fichier abîmé
  (« Fichier de tâches illisible… ») correspondent exactement au texte de la leçon.
- Corrections apportées après exécution : 6 exemples dépendaient de types déclarés dans un bloc précédent
  (`Produit`, `Livre`, `Priorite`, `Animal`/`Chien`/`Chat`, `stock`, `employes`). Ils sont devenus autonomes,
  avec une version abrégée du type. Sorties réelles ajoutées pour la forme classique `Main`, le test `is Chien`,
  `GroupBy`, la syntaxe de requête et la lecture d'un fichier absent.
- Restent décrites dans le texte, sans bloc ```` ```text ````, les sorties instables : nombres décimaux (format
  selon la culture du système : `3.4` ici en culture invariante, `3,4` sur un poste en français), durée mesurée
  par `Stopwatch` (≈ 1 517 ms observées pour 1 500 ms attendues), ordre de parcours d'un `Dictionary`,
  programmes interactifs (`Console.ReadLine`) et appel `HttpClient` vers une adresse fictive.
- Confirmé à l'exécution : `Math.Round(2.5)` = 2 et `Math.Round(3.5)` = 4 ; `int.MaxValue + 1` → `-2147483648` ;
  `ToString` d'un record `Produit { Nom = Stylo, Prix = 2 }` ; avertissement `CS4014` pour un appel asynchrone non
  attendu ; ordre des groupes de `GroupBy` ; moyenne `3200`.
- Points d'attention pour la relecture :
  - M1 L1 : `net8.0` dans le `.csproj` n'est qu'un exemple de version cible (la vérification a utilisé `net10.0`).
  - M3 L3 : population de Lyon donnée comme valeur arrondie d'exemple.
  - M4 L2 : identifiant accentué `aisés`, utilisé volontairement et commenté (il compile).
  - M5 L3 (13 000 caractères environ) dépasse la cible de 11 000, mais reste sous la limite de 16 000 du validateur.
  - Toutes les personnes, entreprises et données sont fictives ; aucune adresse e-mail réelle.
