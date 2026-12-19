# Rapport de tests — Livaréo 1.0.0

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
