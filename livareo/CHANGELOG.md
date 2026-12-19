# Journal des versions — Livaréo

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
