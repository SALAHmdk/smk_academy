# Journal des versions — Livaréo

## 1.4.0 (versionCode 5) — 20/12/2026

Refonte de la planification, sur le modèle des planificateurs de tournées du marché (saisie rapide,
optimisation en un geste, navigation externe). Conception et code propres à SMKTECH. S'installe
par-dessus la 1.3.0 sans désinstallation (même clé, base inchangée).

### Tournée
* **Plan du circuit en tête de page** : points numérotés 1, 2, 3… colorés par état (bleu à livrer,
  orange urgent ou à créneau, vert livré, rouge échec), prochain arrêt cerclé, tracé routier ; la carte se
  recadre à chaque ajout ; un appui l'ouvre en plein écran. Numéros visibles plus tôt (moins de regroupement).
* **« Ajouter un arrêt »** : l'adresse ou le commerce choisi est **enregistré aussitôt**, sans formulaire ;
  le champ se vide pour l'adresse suivante ; « Annuler » retire le dernier ajout. La saisie détaillée
  (créneau, code, instructions) reste disponible par le bouton +.
* **Optimiser** en un geste (mode de la tournée, depuis votre position si autorisée) ; « Options » ouvre
  l'écran détaillé. **Démarrer / Continuer** ouvre le mode livreur.
* **Trafic** : ouvre les 10 prochains arrêts dans Google Maps (circulation en temps réel).

### Mode livreur
* Boutons **Waze** et **Maps** directs (plus de menu intermédiaire).
* **« Livré » en un geste**, sans photo ni signature (réglage « Livraison », activé par défaut) ;
  « Livré avec photo ou signature » reste proposé.

### Scan de feuille
* **Reconnaissance IA des adresses** (ML Kit Entity Extraction, modèle français) en plus de la lecture par
  règles : adresses sur une ligne, listes, tableaux, nom et adresse mélangés. Analyse sur le téléphone
  (modèle téléchargé une fois) ; les adresses trouvées par l'IA sont signalées et vérifiées par le géocodage.

## 1.3.0 (versionCode 4) — 20/12/2026

S'installe par-dessus la 1.2.0 sans désinstallation (même clé, base inchangée).

### Recherche d'adresse : mêmes résultats que Google Maps
* Nouveau : **Google Places** (source des résultats de Google Maps). Le champ « Adresse ou nom du lieu »
  propose commerces, entreprises et enseignes (ex. « dbs creteil » → « DBS – le drive du Groupe CGR,
  avenue des Petites Haies, Créteil »), avec la distance depuis votre position, comme dans Maps.
* Choisir un commerce place le point exactement dessus (adresse validée) et remplit le nom du client s'il est vide.
* Les imports, la dictée et les scans utilisent aussi Google Places en complément de l'IGN.
* Nécessite une clé Google gratuite dans la limite du quota mensuel : Réglages > Recherche de lieux
  Google Maps (procédure pas à pas : `docs/GOOGLE_PLACES.md`). Clé chiffrée dans l'Android Keystore,
  bouton « Tester » avec diagnostic précis.
* Sources gratuites améliorées : un mot de la saisie absent des résultats (nom d'entreprise) n'est
  plus ignoré ; la commune seule ne passe plus en tête et la recherche continue vers les autres sources.
* L'état « À valider (hors connexion) » affiché pendant la saisie devient « À valider ».

## 1.2.0 (versionCode 3) — 19/12/2026

**Mise à jour sans désinstallation** : s'installe par-dessus la 1.1.0 ou la 1.0.0 (même identifiant, même clé,
schéma de base inchangé). Tournées, preuves, historique et réglages sont conservés.

### Carte : vue satellite, comme sur les applications de cartographie grand public
* Bouton « couches » en haut à droite de la carte : **Plan**, **Satellite** ou **Hybride** (photo aérienne
  + rues et noms de rues par-dessus). Le choix est mémorisé.
* Imagerie : **BD ORTHO® de l'IGN** (photographies aériennes d'environ 20 cm par pixel, mises à jour
  régulièrement), Licence Ouverte Etalab 2.0 : gratuite, sans clé, usage commercial autorisé.
  **Couverture : France métropolitaine et outre-mer uniquement.**
* Les arrêts numérotés, l'itinéraire et votre position restent affichés au-dessus de la photo.
* Placement manuel d'un point : vue **hybride par défaut**, pour poser le repère exactement sur l'entrée,
  le portail ou le quai de livraison.
* Réglages > Services cartographiques : adresse des tuiles satellite modifiable (autre fournisseur, par
  exemple hors de France) ; « Rétablir » revient à l'IGN.
* Mention des sources adaptée au fond affiché (© IGN / © OpenStreetMap).

## 1.1.0 (versionCode 2) — 19/12/2026

**Mise à jour sans désinstallation** : s'installe par-dessus la 1.0.0 (même identifiant, même clé de
signature, schéma de base de données inchangé). Tournées, arrêts, preuves, historique et réglages sont
conservés. Une carte « Nouveautés » s'affiche une fois sur l'accueil.

### Adresses
* Recherche en cascade : Géoplateforme IGN, puis géocodeur du téléphone (service Google sur les appareils
  dotés du Play Store, sans clé), puis Photon / OpenStreetMap, puis lieux nommés IGN.
* Nettoyage automatique de la saisie : étage, bâtiment, appartement, digicode, CEDEX, boîte postale,
  téléphone, ligne « Résidence… » ; abréviations développées (av., bd, r., St…) ; variante sans accents.
* Une adresse complète (avec code postal) est cherchée sans autocomplétion : résultats plus précis.
* Fusion des réponses : l'accord de deux sources augmente la confiance ; numéro et code postal saisis en tête.
* Une coupure réseau sur une source n'empêche plus les suivantes ; un résultat vide n'est plus mis en cache
  pendant 30 jours (défaut de la 1.0.0).

### Design
* Langage visuel Apple (HIG) : grands titres, listes groupées sur fond gris, cartes sans ombre, barre
  d'onglets flottante translucide, boutons en gélule, actions rapides, contrôles segmentés, interrupteurs
  et curseur façon iOS, retour au toucher par assombrissement (plus d'onde Material).
* Police Inter (SIL OFL 1.1) à la place de Manrope ; échelle typographique iOS (34 / 28 / 22 / 17 / 15 / 13).
* Mode sombre sur fond noir avec surfaces gris anthracite.
* Couleur d'interaction : bleu Livaréo légèrement approfondi pour un contraste AA ; couleurs d'état
  réservées à l'état (vert livré, orange à risque, rouge retard/échec).

### Technique
* Tests : 69 tests JVM/Robolectric exécutés, tous réussis (dont 13 nouveaux : recherche d'adresse et garde-fous
  de mise à jour), plus 2 tests de captures d'écran désactivés par défaut.
* Captures d'écran de contrôle du design (clair et sombre) : `./gradlew testDebugUnitTest -Pscreenshots=true --tests "*Screenshot*"`.

## 1.0.0 (versionCode 1) — 18/12/2026

Première version : tournées, optimisation locale et VROOM/OSRM, mode livreur, preuves, voix, OCR,
codes-barres, import/export, statistiques, RGPD, backend FastAPI.
