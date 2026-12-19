# Recherche de lieux Google Maps dans Livaréo (version 1.3.0)

Avec une clé Google Places, le champ d'adresse propose **les mêmes résultats que Google Maps** :
commerces, entreprises, enseignes (« DBS – le drive du Groupe CGR »), adresses, avec la distance
depuis votre position. Choisir un commerce place le point exactement dessus et renseigne le nom du
client s'il est vide. Les imports, la dictée et les scans en profitent aussi.

Sans clé, Livaréo fonctionne comme avant avec les sources gratuites (IGN, géocodeur du téléphone,
OpenStreetMap), qui connaissent les adresses mais pas les noms de commerces.

Waze n'offre aucun service de recherche ouvert aux autres applications. Google Places est la
source des résultats de Google Maps.

## Obtenir la clé (environ 10 minutes, une seule fois)

1. Ouvrez https://console.cloud.google.com/ avec le compte Google de SMKTECH.
2. Créez un projet (menu en haut : « Sélectionner un projet » > « Nouveau projet »), par exemple « Livareo ».
3. **Facturation** : menu ☰ > « Facturation » > associez un compte de facturation (carte bancaire).
   Google l'exige même pour rester dans le quota gratuit.
4. **Activer l'API** : menu ☰ > « API et services » > « Bibliothèque » > cherchez **« Places API (New) »**
   > « Activer ». (Pas l'ancienne « Places API ».)
5. **Créer la clé** : « API et services » > « Identifiants » > « Créer des identifiants » > « Clé API ».
6. **Restreindre la clé** (indispensable, c'est ce qui la rend inutilisable par un tiers) : cliquez sur la clé, puis
   * « Restrictions relatives aux applications » > **« Applications Android »** > « Ajouter » :
     * nom du package : `com.smktech.livareo`
     * empreinte SHA-1 : `FC:23:C0:7C:80:7F:54:14:6E:D0:F1:5F:4A:77:C5:4D:B6:BF:B1:55`
       (affichée aussi dans l'application : Réglages > Recherche de lieux Google Maps).
       Pour la version de diagnostic, ajoutez une seconde ligne `com.smktech.livareo.debug` avec la même empreinte.
   * « Restrictions relatives aux API » > « Restreindre la clé » > cochez uniquement **Places API (New)**.
   * Enregistrez.
7. Facultatif mais conseillé : « API et services » > « Places API (New) » > « Quotas » : plafonnez le nombre de
   requêtes par jour (par exemple 1 000) pour ne jamais avoir de mauvaise surprise.

> Si vous signez un jour l'application avec la clé de production (Google Play), ajoutez son empreinte
> SHA-1 à la restriction (Play Console > Intégrité de l'application > Certificat de la clé de signature).

## Configurer la clé dans l'application

Réglages > **Recherche de lieux Google Maps** > collez la clé (`AIza…`) > « Enregistrer » > « Tester ».
Le test cherche « Tour Eiffel » et affiche soit « ✓ Clé valide », soit la cause exacte
(clé invalide, API non activée, restriction SHA-1 incorrecte, facturation absente, quota atteint).

La clé est chiffrée sur le téléphone (AES-256-GCM, clé non exportable de l'Android Keystore),
n'apparaît jamais en entier à l'écran, n'est ni journalisée ni incluse dans les exports.
Ne l'envoyez pas par messagerie et ne la commitez jamais dans le dépôt.

Alternative pour un parc de téléphones : compiler avec la clé
(`./gradlew assembleRelease -Plivareo.placesApiKey=AIza…` ou variable d'environnement
`LIVAREO_PLACES_API_KEY`). Elle est alors intégrée à l'APK ; c'est la pratique prévue par Google pour
les clés restreintes à une application Android, mais toute personne disposant de l'APK peut la lire :
la restriction Android + API et le plafond de quota sont alors indispensables.

## Coût

Grille Google en vigueur fin 2026 (à vérifier sur https://developers.google.com/maps/billing-and-pricing/pricing) :

* **Autocomplétion** : les requêtes d'une saisie terminée par le choix d'une suggestion ne sont pas facturées
  (« session ») ; hors session, quota gratuit mensuel puis facturation au millier.
* **Détail du lieu choisi** : Livaréo ne demande que des champs « Essentials » (adresse, position),
  le palier le moins cher, avec un quota gratuit mensuel (de l'ordre de 10 000 appels).

Pour un livreur qui saisit 50 à 150 arrêts par jour, l'usage reste en pratique dans le quota gratuit.
Livaréo attend 0,3 s après la dernière lettre avant d'interroger Google et annule les requêtes dépassées.
