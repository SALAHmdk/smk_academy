# Livaréo : services, clés, quotas, licences et coûts

Ce document recense chaque service externe utilisé, ce qu'il coûte et la façon de le configurer.
Principe retenu : **aucune clé ni aucun secret n'est intégré à l'APK.** L'application fonctionne sans
compte, sans clé et sans abonnement.

## 1. Services utilisés par défaut (aucune clé nécessaire)

| Service | Rôle | Clé | Coût | Limites et licence |
|---|---|---|---|---|
| **Géoplateforme IGN** (`https://data.geopf.fr/geocodage/`) | Autocomplétion, géocodage, géocodage inverse des adresses françaises | Non | Gratuit (service public) | Limite de fréquence (environ 50 requêtes/s par IP, susceptible d'évoluer). Données Base Adresse Nationale sous Licence Ouverte Etalab 2.0. L'application met les résultats en cache 30 jours et attend 350 ms entre deux frappes. |
| **ML Kit Entity Extraction** (Google, sur l'appareil) | Reconnaissance IA des adresses dans les feuilles scannées (1.4.0) | Non | Gratuit | Modèle français (quelques Mo) téléchargé une fois depuis les serveurs de Google ; le texte scanné est analysé sur le téléphone et n'est envoyé à aucun serveur. Sans modèle (hors connexion au premier usage), la lecture par règles reste utilisée. |
| **Google Places API (New)** (`places.googleapis.com`) | Recherche de lieux comme Google Maps (1.3.0) | **Oui** (clé de l'utilisateur, facultative) | Quota gratuit mensuel puis payant ; sessions d'autocomplétion non facturées si un lieu est choisi | Procédure complète : `docs/GOOGLE_PLACES.md`. Clé restreinte à `com.smktech.livareo` + empreinte SHA-1 et à Places API (New), chiffrée sur le téléphone. Sans clé, les sources gratuites restent utilisées. |
| **IGN BD ORTHO®** (`https://data.geopf.fr/wmts`, couche `ORTHOIMAGERY.ORTHOPHOTOS`) | Vue satellite / hybride (1.2.0) | Non | Gratuit, Licence Ouverte Etalab 2.0, usage commercial autorisé | Couvre **uniquement la France** (métropole et outre-mer). Attribution « © IGN – BD ORTHO® » affichée sur la carte. Hors de France : saisir dans Réglages > Services cartographiques l'adresse de tuiles d'un fournisseur commercial (ex. MapTiler Satellite ou Esri World Imagery, compte et clé requis, payants au-delà d'un quota) au format `https://…/{z}/{x}/{y}…`. |
| **OpenFreeMap** (`https://tiles.openfreemap.org/styles/liberty`) | Fond de carte vectoriel | Non | Gratuit, usage commercial autorisé | Pas de garantie de service (projet communautaire financé par dons). Attribution obligatoire « © OpenStreetMap contributors », affichée sur la carte. Auto-hébergeable si nécessaire. |
| **OSRM, serveur public de démonstration** (`https://router.project-osrm.org/`) | Temps de trajet et distances routières, tracé de l'itinéraire | Non | Gratuit | **Réservé aux tests** : aucune garantie, débit limité, interdit pour un usage de production intensif. L'application affiche un avertissement tant que ce serveur est configuré. À remplacer par le serveur OSRM de SMKTECH (section 3). |
| **Géocodeur du téléphone** (`android.location.Geocoder`) | 2ᵉ source de recherche d'adresses quand l'IGN ne trouve pas (adresses récentes, lieux-dits, entreprises) | Non | Gratuit | Sur les téléphones dotés des services Google, la requête est traitée par le service de géocodage de Google, sans clé ni facturation pour SMKTECH. Absent sur certains appareils sans Play Store : il est alors ignoré. |
| **Photon** (`https://photon.komoot.io`) | 3ᵉ source (et recherche hors de France) | Non | Gratuit | Usage modéré : l'application ne lui envoie que les deux formes les plus fidèles d'une adresse, et seulement si les sources précédentes n'ont rien donné de sûr. Données OpenStreetMap (ODbL). |
| **Géoplateforme IGN, index des lieux** | 4ᵉ source : noms de lieux (zone d'activité, mairie, commerce) | Non | Gratuit | Même service et mêmes conditions que la ligne IGN ci-dessus. |
| **ML Kit** (reconnaissance de texte latin, codes-barres) | OCR des étiquettes, lecture des codes-barres | Non | Gratuit | Modèles intégrés à l'APK, **traitement entièrement local**, aucune image envoyée. |
| **Reconnaissance vocale Android** | Saisie vocale | Non | Gratuit | Utilise le modèle hors ligne du téléphone s'il est installé, sinon le service vocal Google du téléphone. Aucun enregistrement conservé par Livaréo. |
| **Synthèse vocale Android** | Annonces | Non | Gratuit | Moteur du téléphone. |

Quand le réseau manque, Livaréo bascule sur des temps estimés à vol d'oiseau (30 km/h, facteur de
détour 1,3). Le classement est alors **signalé comme approximatif** à l'écran.

### Recherche d'adresse : comment l'application cherche (version 1.1.0)

1. La saisie est nettoyée : étage, bâtiment, appartement, digicode, CEDEX, boîte postale, téléphone et
   « France » sont retirés ; les abréviations (av., bd, r., St…) sont développées ; une variante sans accents
   et une variante « voie seule » sont préparées. Rien n'est inventé.
2. Les sources sont interrogées dans l'ordre (IGN → téléphone → Photon → lieux IGN) et la recherche s'arrête
   dès qu'un résultat sûr est trouvé (numéro identique, score ≥ 0,8). Une source injoignable n'interrompt pas
   les suivantes.
3. Les réponses sont fusionnées : deux sources qui donnent le même point (moins de 40 m) renforcent la
   confiance ; le numéro demandé et le code postal saisi passent en tête.
4. Une adresse incertaine n'est jamais acceptée en silence : confirmation, choix entre plusieurs
   propositions ou placement manuel sur la carte. Un résultat vide n'est pas mis en cache.

**Option payante non activée** : l'API Google Geocoding (clé obligatoire, facturation à l'usage) n'est pas
nécessaire grâce au géocodeur du téléphone. Si SMKTECH la souhaitait un jour, elle devrait passer par le
serveur SMKTECH (clé jamais intégrée à l'APK).

## 2. Moteur d'optimisation

* **Moteur local Livaréo** (inclus dans l'application, hors ligne) : insertion la moins coûteuse puis
  recherche locale (déplacement, 2-opt, échange) avec créneaux stricts ou souhaités, priorités, pause,
  capacité, arrêts verrouillés, premier/dernier, enlèvement avant livraison. Testé jusqu'à 300 arrêts
  (moins d'une seconde sur la machine de test).
* **VROOM** (BSD-2, auto-hébergé, optionnel) : utilisé automatiquement si une URL est renseignée dans
  Réglages > Services et que la tournée n'utilise pas de contrainte avancée qu'il ne sait pas traiter
  (verrous, premier/dernier, créneaux souhaités). Sinon, ou s'il est injoignable, le moteur local prend
  le relais et l'écran l'indique.
* **Google Route Optimization API** (payante) : **non intégrée dans cette version.** L'interface
  `RouteOptimizer` permet de l'ajouter. Si SMKTECH le souhaite, elle doit être appelée **uniquement
  depuis le backend** (jamais depuis l'APK) :
  1. Créer un projet sur https://console.cloud.google.com, activer la facturation.
  2. Activer « Route Optimization API ».
  3. Créer un compte de service avec le rôle « Route Optimization Editor », générer une clé JSON.
  4. Stocker ce fichier sur le serveur (variable `GOOGLE_APPLICATION_CREDENTIALS`), jamais dans Git
     ni dans l'application.
  5. Tarification à l'envoi, par « shipment » optimisé : consulter https://cloud.google.com/maps-platform/pricing
     et fixer un plafond de budget dans la console Google Cloud.
* **OR-Tools** : non utilisé. Le moteur local et VROOM couvrent le besoin sans dépendance native supplémentaire.

## 3. Serveur SMKTECH (facultatif)

Le dossier `backend/` contient une pile Docker Compose prête à déployer chez un hébergeur situé dans
l'Union européenne :

| Composant | Rôle | Licence |
|---|---|---|
| API FastAPI | Comptes livreurs, synchronisation idempotente, preuves, relais VROOM, export/effacement RGPD | Code SMKTECH |
| PostgreSQL 17 + PostGIS 3.5 | Données, index géographique | PostgreSQL / GPL-2 (PostGIS, utilisé comme service) |
| OSRM | Matrices et tracés routiers | BSD-2 |
| VROOM | Optimisation multi-contraintes | BSD-2 |
| Caddy | HTTPS automatique (Let's Encrypt) | Apache 2.0 |

### Secrets du serveur

Tous les secrets sont dans `backend/.env` (copie de `.env.example`, **jamais versionné**) :

* `LIVAREO_JWT_SECRET` : `openssl rand -hex 32`
* `POSTGRES_PASSWORD` : `openssl rand -base64 24`

Les comptes livreurs sont créés par l'administrateur :
`docker compose exec api python -m app.cli create-user livreur@domaine.fr "Nom"` (mot de passe demandé
de façon masquée, 12 caractères minimum). Il n'existe pas d'inscription publique.

### Coûts d'hébergement indicatifs (décembre 2026, à vérifier auprès des hébergeurs)

| Périmètre | Ressources conseillées | Ordre de grandeur |
|---|---|---|
| API + base, sans OSRM (OSRM tiers) | 2 vCPU, 4 Go RAM, 40 Go SSD | 10 à 20 € HT/mois (OVHcloud, Scaleway, Hetzner, zones UE) |
| + OSRM Île-de-France ou une région | 4 vCPU, 8 Go RAM, 60 Go SSD | 20 à 40 € HT/mois |
| + OSRM France entière | 8 vCPU, 32 à 64 Go RAM (préparation), 150 Go SSD | 60 à 150 € HT/mois |
| Sauvegardes de la base | Stockage objet UE | 1 à 5 €/mois |

La préparation OSRM de la France entière demande beaucoup de mémoire une fois (prévoir une machine
temporaire plus puissante) ; le service ensuite tourne avec moins de RAM.

## 4. Ce que SMKTECH doit fournir pour une publication sur Google Play

* **Clé de signature de production** (keystore) : générer avec
  `keytool -genkeypair -v -keystore livareo-release.jks -keyalg RSA -keysize 4096 -validity 10000 -alias livareo`,
  la conserver hors du dépôt (coffre-fort de mots de passe + sauvegarde chiffrée), puis la fournir via
  `android/keystore.properties` (local, ignoré par Git) ou les secrets GitHub Actions
  `LIVAREO_KEYSTORE_BASE64`, `LIVAREO_KEYSTORE_PASSWORD`, `LIVAREO_KEY_ALIAS`, `LIVAREO_KEY_PASSWORD`.
* **Compte Google Play Console** : 25 USD une fois.
* **Politique de confidentialité publiée** sur une URL publique (modèle : `android/app/src/main/assets/privacy_policy_fr.md`,
  à faire valider juridiquement).

## 5. Ne pas utiliser en production

* Le serveur OSRM de démonstration (`router.project-osrm.org`).
* Photon public pour un volume important.
* La variante release signée avec la clé de test (APK fourni dans cette livraison) : installable pour
  des essais, **non publiable** sur Google Play.
