# Livaréo — Livrez mieux. Roulez moins.

Application Android native d'optimisation de tournées de livraison du dernier kilomètre.
Éditeur et développeur : **SMKTECH**. © SMKTECH — Tous droits réservés.

* Paquet : `com.smktech.livareo` — version 1.4.0 (code 5) — voir `CHANGELOG.md`
* Android 8.0 minimum (API 26), cible Android 16 (API 36)
* Français (langue principale) et anglais

> Ce dossier est hébergé dans le dépôt `smk_academy` de SMKTECH (règle « dépôt unique »). Il est
> indépendant du site SMK Academy : aucun fichier de celui-ci n'est modifié ni nécessaire.

## Contenu

```
livareo/
├── android/          Projet Android Studio (Kotlin, Jetpack Compose, Gradle KTS)
├── backend/          API FastAPI + PostgreSQL/PostGIS + OSRM + VROOM (Docker Compose), facultatif
├── branding/         Logos officiels fournis (Livaréo, SMKTECH), licences des polices (Inter, OFL 1.1)
├── tools/            Script de génération des icônes et de l'écran de démarrage à partir du logo officiel
├── docs/             Installation sur téléphone, services, clés, quotas et coûts
├── FONCTIONNALITES.md  Ce qui est réellement terminé, et les limites connues
├── PROGRESS.md       Avancement par phase
└── TEST_REPORT.md    Tests exécutés / tests seulement préparés
```

## Architecture de l'application

MVVM en trois couches, injection Hilt, flux Kotlin (`StateFlow`) :

| Couche | Paquet | Contenu |
|---|---|---|
| Interface | `ui/` | 22 écrans Compose Material 3, navigation typée, thème clair/sombre/auto, composants partagés |
| Domaine | `domain/` | Modèles, moteur d'optimisation local (TSP/VRPTW), analyse de la voix, extraction d'adresses (OCR), CSV/XLSX, doublons |
| Données | `data/` | Room (base locale), DataStore (réglages), Géoplateforme IGN, OSRM, VROOM, import/export, preuves, file de synchronisation + WorkManager |
| Plateforme | `platform/` | Localisation (Fused + repli LocationManager), synthèse et reconnaissance vocales, navigation externe, notifications, retour haptique |

Bibliothèques principales : Kotlin 2.2, AGP 8.13, Compose BOM 2025.12, Material 3, Hilt 2.57, Room 2.8,
DataStore, WorkManager, Navigation Compose, Retrofit/OkHttp, Kotlin Serialization, CameraX 1.5,
ML Kit (OCR latin et codes-barres embarqués), MapLibre Native 11, Coil 3.

**Fonctionnement hors ligne d'abord** : toutes les données sont sur le téléphone ; sans réseau, les
statuts, preuves, OCR, scans et la réoptimisation (matrice en cache ou estimation signalée comme
approximative) restent disponibles. Le compte serveur est facultatif.

## Compiler

Prérequis : JDK 17 ou 21, Android SDK (plateforme 36, build-tools 36.0.0). Android Studio les installe.

```bash
cd livareo/android
echo "sdk.dir=/chemin/vers/Android/Sdk" > local.properties   # ou variable ANDROID_HOME
./gradlew clean assembleDebug testDebugUnitTest lintDebug    # APK de test + tests + lint
./gradlew assembleRelease                                    # APK release (par architecture + universel)
./gradlew bundleRelease                                      # AAB (commande séparée : limite d'AGP)
```

Sorties :

* `app/build/outputs/apk/debug/` — APK debug (un par architecture + universel)
* `app/build/outputs/apk/release/` — APK release
* `app/build/outputs/bundle/release/app-release.aab` — bundle pour Google Play

**Signature et mises à jour** : Android n'accepte une mise à jour par-dessus une version installée que si
elle porte le **même identifiant**, un **versionCode supérieur** et la **même clé de signature**. Les
versions 1.0.0 à 1.4.0 sont signées avec la même clé de test (empreinte SHA-256
`EE:FF:12:07:8A:AB:F5:CA:3D:09:01:85:FB:E9:47:B8:93:1E:F4:28:E8:21:26:12:02:1D:A5:2F:EE:85:72:97`).
Ce fichier de clé (`livareo-cle-de-test.keystore`, remis à SMKTECH hors du dépôt Git) doit être réutilisé
pour toutes les versions de test suivantes, sinon les téléphones refuseront la mise à jour :

```properties
# android/keystore.properties (ignoré par Git)
storeFile=/chemin/vers/livareo-cle-de-test.keystore
storePassword=android
keyAlias=androiddebugkey
keyPassword=android
```

Cette clé de test n'est pas confidentielle (mot de passe standard Android) : elle convient aux essais, pas à
Google Play. Pour la publication, créez une clé de production (voir `docs/CONFIGURATION_ET_COUTS.md`,
section 4) ; les testeurs déjà équipés devront alors réinstaller une fois, après export de leurs données.
Avant chaque livraison, vérifiez l'empreinte : `apksigner verify --print-certs livareo-x.y.z-universal.apk`.

Pour signer en production, créez
`android/keystore.properties` (ignoré par Git) :

```properties
storeFile=/chemin/securise/livareo-release.jks
storePassword=…
keyAlias=livareo
keyPassword=…
```

ou définissez `LIVAREO_KEYSTORE_FILE`, `LIVAREO_KEYSTORE_PASSWORD`, `LIVAREO_KEY_ALIAS`, `LIVAREO_KEY_PASSWORD`.

**Intégration continue** : `.github/workflows/livareo.yml` (racine du dépôt) compile, teste, lance le lint
et publie les APK/AAB en artefacts à chaque modification de `livareo/`.

## Identité visuelle

Les icônes adaptatives (avant-plan, fond, monochrome Android 13), l'écran de démarrage et l'icône de
notification sont générés **à partir des pixels du logo officiel**, sans le redessiner :

```bash
python3 livareo/tools/generate_brand_assets.py   # nécessite Pillow et NumPy
```

Couleurs : Navy `#081E33`, Bleu `#087EBE` (interactif), Turquoise `#3DE8BA`, fond clair `#F5F7FA`,
texte `#111827` ; vert = livré, orange = à risque, rouge = retard/erreur (toujours accompagnés d'un
libellé). Police Inter (SIL OFL 1.1, rsms.me/inter), design inspiré des recommandations Apple (HIG).

## Configuration

Rien n'est obligatoire. Réglages > Services cartographiques permet de remplacer :

* le serveur OSRM (par défaut : serveur public de démonstration, **tests uniquement**) ;
* le serveur VROOM (vide = moteur local) ;
* le style de carte (par défaut OpenFreeMap) ;
* la clé Google Places facultative (recherche comme Google Maps, voir `docs/GOOGLE_PLACES.md`) ;
* les tuiles satellite (par défaut BD ORTHO® IGN, France uniquement) ;
* le serveur Livaréo de l'entreprise (Profil > Compte).

Détail des services, quotas, licences et coûts : [`docs/CONFIGURATION_ET_COUTS.md`](docs/CONFIGURATION_ET_COUTS.md).
Installation sur téléphone : [`docs/INSTALLATION_TELEPHONE.md`](docs/INSTALLATION_TELEPHONE.md).

## Backend (facultatif)

```bash
cd livareo/backend
cp .env.example .env        # renseigner LIVAREO_JWT_SECRET, POSTGRES_PASSWORD, LIVAREO_DOMAIN
./osrm/prepare.sh           # données routières OpenStreetMap de la région choisie
docker compose up -d
docker compose exec api python -m app.cli create-user livreur@domaine.fr "Nom"
```

Documentation de l'API (OpenAPI) : `https://<domaine>/docs`. Tests : `pip install -r requirements-dev.txt && pytest`.

## Sécurité et données personnelles

* Aucune clé ni secret dans l'APK ; jeton de session chiffré (AES-256-GCM, clé dans Android Keystore).
* HTTPS obligatoire (trafic en clair refusé sauf `localhost`/émulateur pour le développement).
* Sauvegarde Android désactivée pour les données ; journaux de débogage retirés de la version release.
* Position suivie uniquement pendant une tournée, mode livreur ouvert ; arrêt en fin de tournée.
* Micro actif uniquement à l'appui sur le bouton ; aucun enregistrement conservé.
* Photos d'étiquettes supprimées après lecture (option pour les garder) ; OCR 100 % local.
* Annonces vocales sans nom, téléphone ni code d'accès.
* Export JSON, suppression totale, durée de conservation réglable (90 jours par défaut).
* Politique de confidentialité modifiable : `android/app/src/main/assets/privacy_policy_fr.md` (et `_en.md`).

## Données de démonstration

Les exemples (modèle d'import, tests) sont fictifs et marqués « EXEMPLE FICTIF ». Aucune donnée réelle
n'est incluse.
