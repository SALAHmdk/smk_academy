# Rapport de tests — Livaréo

## Version 1.4.0 (20/12/2026) — planification rapide, Waze/Maps, scan IA

### Exécuté

| Vérification | Résultat |
|---|---|
| `./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease` puis `bundleRelease` | ✅ BUILD SUCCESSFUL |
| Tests JVM/Robolectric | ✅ **80 / 80 réussis**, 0 échec ; 2 tests de captures ignorés par défaut puis exécutés à part (✅, 24 captures) |
| Nouveau `AiAddressFinderTest` (3 tests) | ✅ découpage d'une adresse en texte libre (numéro, voie, code postal, ville) ; fusion règles + IA sans doublon (adresse « nom + adresse » sur une ligne ajoutée) ; URL Google Maps « Trafic » (9 étapes + destination, coordonnées à 6 décimales, adresse texte si pas de position) |
| `AppStartupTest` (parcours complet) | ✅ adapté à la nouvelle page de tournée (taille d'écran 393×852 dp) |
| Captures `docs/apercu-1.4.0.png` | ✅ page de tournée et mode livreur, clair et sombre ; la carte apparaît grisée (MapLibre ne s'exécute pas sous Robolectric) |
| Lint | ✅ 0 erreur, 17 avertissements de style |
| Signature | ✅ même certificat que les versions précédentes, versionCode 5 |
| Dépendance ML Kit Entity Extraction 16.0.0-beta6 | ✅ publiée le 18/04/2025 (règle des 7 jours respectée) |

### Non exécuté

| Élément | Statut |
|---|---|
| Rendu réel de la carte intégrée et des points numérotés | ⚠️ non testé faute d'appareil (code de rendu inchangé, déjà utilisé par l'écran Carte) |
| Modèle IA de reconnaissance d'adresses sur une vraie feuille | ⚠️ non testé : le modèle s'exécute seulement sur Android ; la fusion des résultats est testée |
| Ouverture réelle de Waze et Google Maps | ⚠️ non testé faute d'appareil (liens officiels `waze.com/ul` et `google.navigation:`/`google.com/maps/dir`) |

---

## Version 1.3.0 (20/12/2026) — recherche Google Places

### Exécuté

| Vérification | Résultat |
|---|---|
| `./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease` | ✅ BUILD SUCCESSFUL (3 min 31 s) |
| `./gradlew bundleRelease` (invocation séparée) | ✅ BUILD SUCCESSFUL |
| Tests JVM/Robolectric | ✅ **77 / 77 réussis**, 0 échec ; 2 tests de captures ignorés par défaut |
| Nouveau `GooglePlacesTest` (6 tests, serveur simulé au format des réponses Google) | ✅ suggestions façon Maps (nom, adresse, distance), en-têtes `X-Goog-Api-Key` / `X-Android-Package` / `X-Android-Cert`, jeton de session, résolution en position (« DBS – le drive du Groupe CGR, 3B Av. des Petites Haies, 94000 Créteil »), champs « Essentials » seuls, messages d'erreur (clé invalide, restriction SHA-1, API désactivée), aucun appel sans clé, cas réel « dbs Créteil » : la commune seule ne suffit plus et l'entreprise passe en tête |
| Point d'accès Google `places.googleapis.com/v1/places:autocomplete` interrogé réellement avec une clé factice | ✅ joignable ; réponse `API_KEY_INVALID` au format attendu par l'analyse des erreurs |
| Sources gratuites réelles pour « dbs Créteil » (IGN adresses et lieux) | ✅ confirment le défaut : aucune ne connaît « DBS » (commune et rues au hasard) |
| Lint | ✅ 0 erreur, 16 avertissements de style |
| Signature | ✅ même certificat que les versions précédentes, versionCode 4 |
| Aucune clé dans l'APK | ✅ `PLACES_API_KEY` vide ; aucune chaîne `AIza…` hormis le libellé du champ |

### Non exécuté

| Élément | Statut |
|---|---|
| Recherche Google Places réelle avec une vraie clé | ⚠️ impossible sans clé SMKTECH (création liée à un compte de facturation Google) |
| Rendu de la liste de suggestions sur téléphone | ⚠️ non testé faute d'appareil |

---

## Version 1.2.0 (19/12/2026) — vue satellite

### Exécuté

| Vérification | Résultat |
|---|---|
| `./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease` | ✅ BUILD SUCCESSFUL (2 min 51 s) |
| `./gradlew bundleRelease` (invocation séparée) | ✅ BUILD SUCCESSFUL |
| Tests JVM/Robolectric | ✅ **71 / 71 réussis**, 0 échec ; 2 tests de captures ignorés par défaut |
| Nouveau `SatelliteSourceTest` (2 tests) | ✅ source IGN en HTTPS, couche ortho, gabarit `{z}/{x}/{y}`, sans clé ; « Plan » reste le fond par défaut (aucun changement visible pour qui met à jour sans toucher au bouton) |
| Lint | ✅ 0 erreur, 14 avertissements de style |
| Signature (`apksigner verify --print-certs`) | ✅ même certificat que 1.0.0 et 1.1.0 (SHA-256 `eeff1207…72 97`), versionCode 3, identifiant `com.smktech.livareo` |
| Schéma de base de données | ✅ inchangé (version 1) |
| Service d'imagerie IGN réellement interrogé avec l'adresse exacte de l'application (`curl`, Lyon centre) | ✅ HTTP 200, `image/jpeg` 256×256 aux zooms 18 et 19 ; photo aérienne nette (tuile conservée dans `docs/tuile-ign-lyon-z18.jpg`) |

### Non exécuté

| Élément | Statut |
|---|---|
| Affichage réel des tuiles satellite IGN dans MapLibre | ⚠️ non testé : pas de téléphone ni d'émulateur, et MapLibre ne s'exécute pas sous Robolectric. Le code compile et le service IGN répond (voir ci-dessus) ; seul le rendu dans l'application reste à voir sur téléphone. |
| Mise à jour réelle par-dessus la 1.1.0 sur un téléphone | ⚠️ non testé faute d'appareil ; conditions Android vérifiées ci-dessus |

---

## Version 1.1.0 (19/12/2026)

### Exécuté

| Vérification | Résultat |
|---|---|
| `./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease` | ✅ BUILD SUCCESSFUL (3 min 06 s) |
| `./gradlew bundleRelease` (invocation séparée) | ✅ BUILD SUCCESSFUL (1 min 13 s) |
| Tests JVM/Robolectric | ✅ **69 / 69 réussis**, 0 échec ; 2 tests de captures ignorés par défaut (activés avec `-Pscreenshots=true`, exécutés à part : ✅) |
| Lint | ✅ 0 erreur, 15 avertissements de style (`UseKtx`, `AutoboxingStateCreation`) |
| Backend `pytest` (code inchangé) | ✅ 10 / 10 |
| Signature des 5 APK 1.1.0 comparée à la 1.0.0 (`apksigner verify --print-certs`) | ✅ **même certificat** (SHA-256 `eeff1207…72 97`), versionCode 2 > 1, même identifiant `com.smktech.livareo` |
| Schéma de base de données | ✅ inchangé (version 1, `schemas/…/1.json` identique) : aucune migration nécessaire |

Nouveaux tests :

| Classe | Tests | Couverture |
|---|---|---|
| AddressNormalizerTest | 5 | retrait étage/bâtiment/appartement/CEDEX/téléphone/« France », ligne « Résidence » ignorée, abréviations, numéro et code postal ; **un défaut trouvé et corrigé** : « rue du Bal » perdait « Bal » |
| GeocodingChainTest | 6 | repli vers la source suivante, arrêt dès un résultat sûr, source hors ligne sans blocage, tout hors ligne = erreur explicite, résultat vide non mis en cache, accord entre sources, classement numéro/code postal, cache |
| UpgradeSafetyTest | 2 | chaque version de schéma exportée ; migration destructive interdite ; migrations obligatoires si la version de base augmente |
| ScreenshotLightTest / ScreenshotDarkTest | 2 | parcours réel avec une tournée fictive, 12 captures en clair et 12 en sombre (aperçus dans `docs/apercu-1.1.0-*.png`) |

### Non exécuté

| Élément | Statut |
|---|---|
| Installation réelle de la 1.1.0 **par-dessus** la 1.0.0 sur un téléphone | ⚠️ non testé faute d'appareil ; les trois conditions d'Android (identifiant, versionCode, certificat) sont vérifiées ci-dessus |
| Appels réels aux sources d'adresses (IGN, géocodeur Google du téléphone, Photon) | ❌ non joignables depuis l'environnement de build ; logique testée avec des sources simulées |
| Rendu exact sur téléphone (ombres, translucidité de la barre d'onglets) | ⚠️ captures produites par Robolectric (rendu logiciel : les ombres n'y apparaissent pas) |

---

## Version 1.0.0 (18/12/2026)

Date : 19/12/2026. Environnement : conteneur Linux, Java 21, Gradle 8.14.3, AGP 8.13.2, Kotlin 2.2.21,
SDK Android 36. **Aucun appareil ni émulateur n'était disponible** (pas de virtualisation matérielle).

Ce rapport sépare les tests **réellement exécutés** de ceux qui sont **seulement préparés ou restant à faire**.

## 1. Exécuté

### Compilation Android

| Commande | Résultat |
|---|---|
| `./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease` | ✅ BUILD SUCCESSFUL (3 min 29 s) |
| `./gradlew bundleRelease` (invocation séparée, voir la note) | ✅ BUILD SUCCESSFUL (1 min 27 s) |

Note : les APK par architecture et le bundle AAB ne peuvent pas être produits dans la même invocation
Gradle (limitation connue d'AGP : « Multiple shrunk-resources files »). Le script de build désactive donc
les découpages par architecture quand une tâche `bundle` est demandée.

Fichiers produits (copiés dans `livareo/dist/`, empreintes dans `SHA256SUMS.txt`) :

| Fichier | Taille | Contenu |
|---|---|---|
| `livareo-1.0.0-arm64-v8a.apk` | 36,5 Mo | release, téléphones récents (64 bits) |
| `livareo-1.0.0-armeabi-v7a.apk` | 27,0 Mo | release, anciens téléphones 32 bits |
| `livareo-1.0.0-x86_64.apk` | 38,3 Mo | release, émulateurs / Chromebook |
| `livareo-1.0.0-universal.apk` | 87,2 Mo | release, toutes architectures |
| `livareo-1.0.0-debug.apk` | 109,3 Mo | debug (`com.smktech.livareo.debug`), installable à côté de la release |
| `livareo-1.0.0.aab` | 43,8 Mo | bundle pour Google Play |

Vérifié avec `apksigner verify` et `aapt2 dump badging` : paquet `com.smktech.livareo`, versionName 1.0.0,
versionCode 1, minSdk 26, targetSdk 36. **Signature : clé de test Android Debug** — aucune clé de
production n'a été fournie. Ces APK s'installent sur un téléphone, mais ne doivent pas être publiés sur
Google Play (voir le README, paragraphe « Signature »).

### Tests unitaires et Robolectric : 56 / 56 réussis, 0 échec, 0 ignoré

| Classe | Tests | Couverture |
|---|---|---|
| LocalOptimizerTest | 19 | 10, 50, 100, 200 et 300 arrêts (300 en < 1 s, 299 km au lieu de 3 321 km dans l'ordre initial) ; créneaux, créneau impossible, conflit, créneau souhaité, premier/dernier, verrous, mode manuel, capacité, pause, point injoignable, urgences, réoptimisation, distance haversine ; **aucun arrêt supprimé sans être signalé** |
| VoiceCommandParserTest | 5 | commandes vocales françaises (adresses, horaires, priorités) |
| AddressExtractorTest | 4 | extraction d'adresse depuis un texte OCR (expéditeur / destinataire, bis, code postal) |
| FrenchTextTest | 2 | nombres écrits en lettres, accents |
| AccentedLabelTest | 1 | majuscules accentuées |
| TabularTest | 5 | import CSV (séparateurs, guillemets, en-têtes FR/EN) |
| DuplicatesTest | 3 | détection des doublons d'adresses |
| GeocodingParsingTest | 4 | lecture des réponses de géocodage IGN Géoplateforme |
| PolylineTest | 1 | décodage des tracés OSRM |
| VroomTest | 3 | requête et réponse VROOM, arrêts non planifiés |
| DatabaseTest | 2 | base Room (Robolectric) : tournées, arrêts, ordre |
| StatsCalculatorTest | 2 | périodes et agrégats des statistiques |
| ComponentsUiTest | 3 | composants Compose (rendu, interactions) |
| AppStartupTest | 2 | lancement réel de `MainActivity` (Robolectric) : onboarding, puis parcours accueil → tournées → création d'une tournée → chargement → scan → statistiques → profil → à propos (© SMKTECH) → confidentialité |

Défauts trouvés par ces tests puis corrigés dans le code : « quatre-vingts », « 16 heures trente »,
« bonjour » pris pour une adresse, « EXPÉDITEUR » non reconnu, « 42 bis » lu comme un code postal,
libellés des choix non cliquables, initialisation de MapLibre au démarrage.

### Lint Android

`lintDebug` : **0 erreur**, 15 avertissements (14 × `UseKtx`, suggestions de style ; 1 × `AutoboxingStateCreation`).

### Backend FastAPI : 10 / 10 réussis

`pytest` (base SQLite en mémoire) : santé, connexion, limitation des tentatives, jeton invalide,
synchronisation idempotente, cloisonnement entre utilisateurs, dernière écriture gagnante, envoi de fichier
de preuve (vérification du type réel et de la taille), export RGPD, suppression des données.

## 2. Non exécuté ou seulement préparé

| Élément | Statut | Pourquoi / comment le tester |
|---|---|---|
| Installation et usage sur un téléphone réel | ❌ non testé | aucun appareil disponible ; suivre `docs/INSTALLATION_TELEPHONE.md` |
| Rendu de la carte MapLibre (tuiles OpenFreeMap) | ❌ non testé | demande un GPU/appareil et le réseau |
| Caméra (CameraX), OCR et codes-barres ML Kit en conditions réelles | ❌ non testé | la logique d'extraction est testée, pas la capture |
| Micro, reconnaissance et synthèse vocales | ❌ non testé | dépendent des services vocaux du téléphone |
| GPS (Fused Location et repli), suivi de distance | ❌ non testé | |
| Notifications d'alerte 30 / 15 min, WorkManager en arrière-plan | ❌ non testé | |
| Appels réels à IGN Géoplateforme, OSRM, VROOM, OpenFreeMap | ❌ non testé | ces hôtes ne sont pas joignables depuis l'environnement de build ; seules les réponses enregistrées sont testées |
| Ouverture de Google Maps / Waze | ❌ non testé | |
| Build release sur appareil (R8, ressources réduites) | ⚠️ compilé, pas exécuté | le lancement n'a été vérifié qu'en debug sous Robolectric |
| `docker compose up` (PostGIS, OSRM, VROOM, Caddy) | ⚠️ préparé | Docker indisponible dans l'environnement ; la route `/v1/stops/near` (PostGIS) n'est testée qu'en réponse 501 sous SQLite |
| Intégration continue GitHub Actions (`.github/workflows/livareo.yml`) | ⚠️ préparé | s'exécutera au premier push sur GitHub |
| Signature avec une clé de production | ⚠️ préparé | à fournir par SMKTECH (voir README) |

## 3. Reproduire

```bash
cd livareo/android
export ANDROID_HOME=/chemin/vers/android-sdk
./gradlew clean assembleDebug testDebugUnitTest lintDebug assembleRelease
./gradlew bundleRelease
# rapports : app/build/reports/tests/testDebugUnitTest/index.html et app/build/reports/lint-results-debug.html

cd ../backend
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt && pytest
```
