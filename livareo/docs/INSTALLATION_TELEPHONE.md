# Installer Livaréo sur un téléphone Android

Configuration requise : Android 8.0 (Oreo) ou plus récent. Environ 150 Mo d'espace libre.

## 1. Choisir le bon fichier

| Fichier | Pour qui |
|---|---|
| `livareo-1.2.0-arm64-v8a.apk` | **Presque tous les téléphones depuis 2017.** À choisir en priorité. |
| `livareo-1.2.0-armeabi-v7a.apk` | Anciens téléphones 32 bits (si le fichier ARM 64 refuse de s'installer). |
| `livareo-1.2.0-universal.apk` | Fonctionne partout, mais plus volumineux. |
| `livareo-1.2.0-debug.apk` | Version de diagnostic (nom d'application « Livaréo » avec identifiant `.debug`), installable à côté de la version normale. |

Ces fichiers sont signés avec une **clé de test** : ils conviennent aux essais, pas à une diffusion
publique sur Google Play (voir `CONFIGURATION_ET_COUTS.md`, section 4).

## 2. Installer

1. Copiez le fichier APK sur le téléphone (câble USB, Google Drive, e-mail, Bluetooth…).
2. Ouvrez-le depuis l'application **Fichiers** (ou la notification de téléchargement).
3. Android affiche « Pour des raisons de sécurité, votre téléphone n'est pas autorisé à installer des
   applications inconnues de cette source » : touchez **Paramètres**, activez **Autoriser cette source**,
   puis revenez en arrière.
4. Touchez **Installer**. Si Google Play Protect demande une analyse, acceptez : l'application n'est
   simplement pas encore publiée sur le Play Store.
5. Désactivez ensuite l'autorisation « sources inconnues » pour l'application utilisée à l'étape 2.

Installation depuis un ordinateur (développeurs) : activez le **débogage USB** dans les options pour
les développeurs, puis `adb install -r livareo-1.2.0-arm64-v8a.apk`.

## 3. Premier lancement

* L'écran **Livaréo by SMKTECH** s'affiche, puis une courte présentation (bouton « Passer »).
* Aucune autorisation n'est demandée au démarrage. Chacune est demandée au moment où elle sert :
  * **Position** : au démarrage d'une tournée (mode livreur) ou pour se recentrer sur la carte ;
  * **Caméra** : à la première photo d'étiquette ou au premier scan de code-barres ;
  * **Micro** : à la première saisie vocale ;
  * **Notifications** (Android 13 et plus) : au démarrage d'une tournée, pour les alertes de retard.
* Un refus n'empêche pas d'utiliser le reste de l'application.

## 4. Conseils pour une journée de tournée

* Renseignez une fois **Profil > Véhicule** (consommation réelle, prix du carburant) : sans ces
  valeurs, aucun coût n'est affiché, par principe.
* Pour la reconnaissance vocale hors connexion, installez la langue française hors ligne :
  Paramètres Android > Système > Langues > Reconnaissance vocale (le chemin varie selon les marques).
* Si le téléphone limite les applications en arrière-plan (Xiaomi, Huawei, Samsung…), excluez Livaréo
  de l'optimisation de batterie pour que la synchronisation différée s'exécute au retour du réseau.
* Le mode livreur garde l'écran allumé tant qu'il est ouvert.

## 5. Mettre à jour / désinstaller

* **Mise à jour (par exemple de 1.1.0 vers 1.2.0) : NE DÉSINSTALLEZ PAS l'ancienne version.** Ouvrez
  simplement le nouvel APK : Android affiche « Voulez-vous installer une mise à jour de cette
  application ? » → **Mettre à jour**. Tournées, arrêts, preuves, historique et réglages sont conservés.
* Prenez le **même type de fichier** qu'à la première installation (ARM 64 → ARM 64, universel →
  universel, debug → debug). La version debug (`.debug`) est une application distincte : elle ne remplace
  pas la version normale.
* Conditions garanties par SMKTECH à chaque nouvelle version : même identifiant (`com.smktech.livareo`),
  numéro de version supérieur et **même clé de signature**. Si Android répond « Application non
  installée » ou « conflit avec un paquet existant », c'est que le fichier a été signé avec une autre clé :
  exportez vos données (Profil > Confidentialité et données > Exporter), puis contactez SMKTECH avant de
  désinstaller.
* Après une mise à jour, une carte « Nouveautés » s'affiche une fois sur l'accueil.
* Désinstallation : appui long sur l'icône > Désinstaller. Toutes les données locales sont supprimées
  (la sauvegarde automatique Android est volontairement désactivée). Exportez-les avant si besoin :
  Profil > Confidentialité et données > Exporter toutes mes données.
