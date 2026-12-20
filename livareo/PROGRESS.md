# Livaréo — avancement

Projet mené en cinq phases. Mis à jour à la fin de chaque phase.

## Phase 1 — Fondations ✅

* Dossier `livareo/` dans le dépôt unique SMKTECH, branche de travail dédiée.
* Android SDK 36 installé dans l'environnement de compilation ; Gradle 8.14.3 (wrapper), AGP 8.13, Kotlin 2.2, catalogue de versions.
* Identité visuelle : icônes adaptatives, monochrome, écran de démarrage, icône de notification générés
  à partir des pixels du logo officiel (`tools/generate_brand_assets.py`) ; police Manrope.
* Modèle de domaine, base Room (8 tables, schéma exporté), DataStore, injection Hilt, manifeste
  (autorisations, partage entrant, FileProvider, sécurité réseau, exclusion des sauvegardes).

## Phase 2 — Cœur métier ✅

* Moteur d'optimisation local (insertion + recherche locale, 6 modes, toutes contraintes, raisons des arrêts impossibles).
* Géocodage IGN (vérification du numéro, ambiguïtés), matrices OSRM par blocs + cache, VROOM + repli.
* Analyseur vocal français, extraction d'adresses OCR, CSV/XLSX, détection de doublons.
* Dépôts de données, file de synchronisation, stockage chiffré du jeton.

## Phase 3 — Interface ✅

* 22 écrans Compose (démarrage, présentation, accueil, tournées, création, liste, ajout manuel, voix,
  OCR, codes-barres, import, carte, résultat d'optimisation, mode livreur, détail, preuve, chargement,
  historique, statistiques, réglages, profil et véhicule, à propos, confidentialité) + placement manuel sur carte.
* Navigation typée, barre inférieure à 5 onglets, thème clair/sombre/auto, français/anglais.

## Phase 4 — Tests et corrections ✅

* 56 tests JVM/Robolectric (optimisation 10 à 300 arrêts, analyseurs, géocodage, VROOM, base Room,
  statistiques, composants d'interface, démarrage de l'application et parcours de navigation).
* Défauts trouvés par les tests et corrigés : « quatre-vingts », « 16 heures 30 » (alternance de l'expression
  régulière), « bonjour » pris pour une adresse, majuscules accentuées non reconnues (« EXPÉDITEUR »),
  « 42 bis » lu comme code postal, libellés des choix non cliquables, MapLibre initialisé au démarrage
  (désormais à l'ouverture de la carte).
* Lint : 0 erreur (15 avertissements : suggestions de style `UseKtx`, `AutoboxingStateCreation`).
* Backend FastAPI : 10 tests (authentification, limitation, idempotence, cloisonnement, preuves, RGPD).

## Phase 5 — Livraison ✅

* `./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease` puis `./gradlew bundleRelease`
  (invocation séparée, limitation d'AGP sur les APK par architecture) : succès le 19/12/2026.
* APK par architecture + universel, AAB ; release signée avec la clé de test (pas de clé de production fournie).
* Intégration continue GitHub Actions, documentation (README, installation, services/coûts),
  rapport de tests, liste des fonctionnalités.

## Phase 6 — Version 1.1.0 ✅ (19/12/2026)

* Recherche d'adresse multi-sources (IGN → téléphone/Google → Photon → lieux IGN), nettoyage de la saisie,
  fusion et classement des réponses, plus de mise en cache des échecs.
* Design Apple (HIG) : thème, police Inter, composants (boutons, interrupteurs, curseur, puces, contrôle
  segmenté, actions rapides, listes groupées), barre d'onglets flottante, accueil et détail de tournée revus.
* Mise à jour sans désinstallation : versionCode 2, même clé de signature vérifiée, base inchangée,
  test de garde contre toute migration destructive, carte « Nouveautés » après mise à jour.
* 69 tests réussis, lint sans erreur, APK + AAB compilés (voir `TEST_REPORT.md`, `CHANGELOG.md`).

## Phase 7 — Version 1.2.0 ✅ (19/12/2026)

* Carte : fonds Plan / Satellite / Hybride (imagerie aérienne IGN BD ORTHO®, gratuite, sans clé),
  bouton « couches », choix mémorisé, hybride par défaut pour placer un point, source configurable.
* versionCode 3, même clé de signature, base inchangée : mise à jour par-dessus la 1.1.0.
* 71 tests réussis (2 captures ignorées par défaut), lint sans erreur, APK + AAB compilés.

## Phase 8 — Version 1.3.0 ✅ (20/12/2026)

* Recherche Google Places (mêmes résultats que Google Maps) avec clé chiffrée de l'utilisateur, test et diagnostic.
* Classement par mots retrouvés pour les sources gratuites ; libellé « À valider » corrigé.
* 77 tests réussis, lint sans erreur, APK + AAB compilés et signés avec la même clé.

## Phase 9 — Version 1.4.0 ✅ (20/12/2026)

* Page de tournée façon planificateur : plan du circuit numéroté en tête, ajout d'arrêt à enregistrement immédiat,
  Optimiser / Démarrer en un geste, Trafic dans Google Maps.
* Mode livreur : Waze et Maps directs, « Livré » en un geste sans photo ni signature (réglable).
* Scan : reconnaissance IA des adresses sur l'appareil (ML Kit), fusionnée avec la lecture par règles.
* 80 tests réussis, lint sans erreur, APK + AAB signés avec la même clé.

## Suite recommandée

1. **Essai sur téléphones réels** (au moins un Android 8, un Android 14+) : caméra, micro, GPS, carte,
   notifications, voir la liste « non testé sur appareil » dans `TEST_REPORT.md`.
2. Déployer le backend chez un hébergeur UE et remplacer le serveur OSRM de démonstration.
3. Fournir la clé de signature de production, publier sur Google Play (test interne d'abord).
4. Évolutions : synchronisation descendante, envoi des photos de preuve, cartes hors ligne.
