# Livaréo 1.4.0 — fonctionnalités réellement terminées

Légende : ✅ terminé et compilé, couvert par un test automatisé · 🟢 terminé et compilé, **non testé sur un
téléphone réel** (aucun appareil ni émulateur disponible dans l'environnement de développement) ·
⚠️ limite connue · ❌ non réalisé dans cette version.

Aucun écran ne contient de bouton sans action. Les données de démonstration sont marquées « EXEMPLE FICTIF ».

## Tournées

| Fonction | État |
|---|---|
| Création, modification, suppression ; date, heure de départ | ✅ (parcours de création testé par Robolectric) |
| Départ : position GPS, dépôt enregistré ou adresse | 🟢 |
| Fin : retour au départ, adresse choisie ou dernier arrêt | 🟢 |
| Dupliquer, archiver, mettre en pause / reprendre | 🟢 |
| Modèles de tournée avec jours de récurrence ; proposition sur l'accueil le jour prévu, création en un geste | 🟢 (jamais créée à l'insu du livreur) |
| Reprise après fermeture de l'application (tout est enregistré immédiatement en base locale) | 🟢 |
| Import en masse, export et partage | voir « Import / export » |
| ⚠️ Le formulaire de création de tournée s'enregistre au bouton « Enregistrer » (pas de brouillon automatique du formulaire) | ⚠️ |

## Livraisons (arrêts)

| Fonction | État |
|---|---|
| Champs : client, adresse, téléphone, code d'accès, bâtiment, étage, appartement, instructions, référence colis, nombre de colis, poids, volume, zone du véhicule, durée sur place, créneau, priorité, premier/dernier, verrou, type (livraison/enlèvement), notes | 🟢 |
| Plusieurs colis à la même adresse = livraisons distinctes, jamais fusionnées ni supprimées | ✅ (doublons : test) |
| Détection de doublons (même référence, doublon probable, même adresse) signalée, jamais supprimée | ✅ |
| Enlèvement lié à une livraison (l'enlèvement passe avant) | ✅ moteur · 🟢 écran |
| Placement manuel du point sur la carte et point d'accès (portail, quai) utilisé pour la navigation | 🟢 |

## Optimisation

| Fonction | État |
|---|---|
| Moteur local hors ligne (TSP/VRPTW) : créneaux stricts et souhaités, priorités, pause, capacité, verrous, premier/dernier, enlèvement avant livraison | ✅ 19 tests, de 10 à 300 arrêts (300 arrêts en < 1 s sur la machine de test) |
| 6 modes : plus rapide, plus court, économique, priorité aux délais, équilibré, manuel | ✅ |
| Arrêts impossibles jamais supprimés : raison + solution affichées (sans coordonnées, sans route, créneau incohérent, inatteignable, conflit, capacité) | ✅ |
| Matrices routières OSRM (par blocs), cache local, repli à vol d'oiseau **signalé comme approximatif** | ✅ calculs · 🟢 appels réseau (non joignables depuis l'environnement de test) |
| VROOM auto-hébergé si configuré, repli automatique sur le moteur local | ✅ format requête/réponse · 🟢 appel réel |
| Réoptimisation en cours de tournée : livraisons faites conservées, verrous respectés, départ depuis la position réelle, changements importants présentés avant validation | ✅ moteur · 🟢 écran |
| Totaux, heures d'arrivée, gain par rapport à l'ordre de saisie, carburant estimé uniquement si le véhicule est renseigné | 🟢 |
| ❌ Google Route Optimization (payant) et OR-Tools : non intégrés (interface prête, voir docs) | ❌ |

## Délais et alertes

| Fonction | État |
|---|---|
| Créneau strict ou souhaité, « avant », « après », « entre », rendez-vous | ✅ |
| Alertes à 30 et 15 min (réglables) : notification, vibration, annonce ; une seule fois par seuil | 🟢 |
| Orange = échéance proche, rouge = retard, toujours avec un libellé | ✅ (test d'interface) |
| ⚠️ Heures estimées sans trafic temps réel (mention affichée) | ⚠️ |

## Voix

| Fonction | État |
|---|---|
| Saisie vocale (reconnaissance Android, hors ligne si disponible), analyse locale en français : adresse, créneaux, priorité, colis, bâtiment, étage, code, premier/dernier | ✅ analyseur (5 tests) · 🟢 micro |
| Commandes : prochaine livraison, livraisons restantes, répéter, réoptimiser, pause, reprise, note | ✅ |
| Confirmation avant ajout ; micro actif uniquement à l'appui | 🟢 |
| Annonces vocales réglables (débit, niveau de détail, répétition, silence), sans nom, téléphone ni code | 🟢 |

## Photos, OCR et codes-barres

| Fonction | État |
|---|---|
| Photo d'étiquette (CameraX), galerie, PDF (20 pages max), série de photos, recadrage, nouvel essai amélioré | 🟢 |
| Extraction d'adresses : plusieurs adresses, expéditeur ignoré, corrections OCR signalées, rien d'inventé | ✅ (5 tests) |
| Vérification des adresses lues, écran de validation, doublons | 🟢 |
| Photos supprimées après lecture par défaut ; traitement 100 % local (ML Kit embarqué) | 🟢 |
| Codes-barres Code 128, Code 39, EAN-13, QR, Data Matrix, PDF417 : retrouver un colis, contrôle du chargement, associer, confirmer à la livraison ; jamais d'adresse déduite d'un code | 🟢 |

## Adresses

| Fonction | État |
|---|---|
| Autocomplétion, géocodage, géocodage inverse Géoplateforme IGN, cache 30 jours, temporisation 350 ms | ✅ analyse des réponses · 🟢 appels réels |
| **1.4.0** Page de tournée : plan du circuit intégré (points numérotés colorés, tracé, recadrage à chaque ajout), champ « Ajouter un arrêt » à enregistrement immédiat avec « Annuler », Optimiser en un geste, Démarrer, Trafic (Google Maps) | ✅ compilé, test de navigation et captures (carte grisée sous Robolectric) · 🟢 rendu de la carte sur téléphone |
| **1.4.0** Mode livreur : boutons Waze et Maps directs, « Livré » en un geste sans photo ni signature (réglable) | ✅ capture · 🟢 lancement réel de Waze/Maps |
| **1.4.0** Scan : reconnaissance IA des adresses (ML Kit Entity Extraction, sur l'appareil) fusionnée avec la lecture par règles | ✅ fusion et découpage testés (3 tests) · 🟢 modèle IA réel sur téléphone |
| **1.3.0** Recherche Google Places (clé de l'utilisateur) : suggestions identiques à Google Maps (commerces, enseignes, adresses) avec distance, résolution en position exacte, nom du client rempli, attribution Google ; aussi dans la chaîne de géocodage (imports, dictée, scans) ; clé chiffrée (Keystore), test et diagnostic d'erreur | ✅ (6 tests sur serveur simulé au format Google) · 🟢 appel réel avec une vraie clé |
| **1.3.0** Classement par mots retrouvés : un nom absent des résultats n'est plus ignoré, la commune seule ne suffit plus | ✅ |
| **1.1.0** Recherche en cascade : IGN → géocodeur du téléphone (Google, sans clé) → Photon/OpenStreetMap → lieux nommés IGN ; arrêt dès un résultat sûr ; source injoignable sans blocage | ✅ (6 tests avec sources simulées) · 🟢 appels réels |
| **1.1.0** Nettoyage de la saisie (étage, bâtiment, appartement, CEDEX, BP, téléphone, résidence), abréviations développées, variante sans accents, variante voie seule | ✅ (5 tests) |
| **1.1.0** Fusion des réponses : accord entre sources = confiance accrue ; numéro et code postal saisis en tête ; résultat vide jamais mis en cache | ✅ |
| Vérification du numéro ; ambiguïtés jamais corrigées en silence ; correction manuelle | ✅ (4 tests) |
| Recherche internationale optionnelle (Photon) | 🟢 |

## Import / export

| Fonction | État |
|---|---|
| Import CSV (séparateur détecté, BOM, Windows-1252), XLSX, PDF, TXT, JPEG/PNG, presse-papiers, partage depuis une autre application | ✅ CSV/XLSX · 🟢 autres sources |
| Correspondance des colonnes devinée puis modifiable, aperçu, erreurs, géocodage en parallèle hors interface | 🟢 |
| Modèles CSV et XLSX à remplir | ✅ |
| Export CSV, XLSX, PDF, texte ; partage | 🟢 |

## Carte et navigation

| Fonction | État |
|---|---|
| **1.2.0** Fond de carte au choix : Plan, Satellite (photographies aériennes IGN BD ORTHO®, ~20 cm, gratuit, France uniquement), Hybride (photo + rues et noms) ; choix mémorisé ; arrêts et itinéraire toujours au-dessus ; hybride par défaut pour le placement manuel ; source satellite configurable | ✅ compilé + 2 tests (source, valeur par défaut) · 🟢 affichage réel des tuiles |
| MapLibre, fond OpenFreeMap, attribution OpenStreetMap, marqueurs numérotés colorés par statut, regroupement, itinéraire (tracé routier OSRM ou lignes droites indiquées comme telles), plein écran, recentrage, fiche de l'arrêt, « livrer ensuite », verrouillage | 🟢 |
| Navigation externe : Google Maps, Waze, autre application, avec solutions de repli | 🟢 |
| ⚠️ Pas de cartes hors ligne téléchargeables : le fond de carte nécessite le réseau (la liste, le mode livreur et l'optimisation fonctionnent hors ligne) | ⚠️ |

## Mode livreur et preuves

| Fonction | État |
|---|---|
| Grands boutons : naviguer, livré, absent, reporter, appeler, problème (6 motifs + commentaire), instructions, répéter ; écran maintenu allumé | 🟢 (boîte « problème » testée) |
| Prochain arrêt : adresse, accès, créneau, heure estimée, risque, colis, zone, progression ; 3 arrêts suivants | 🟢 |
| Distance réellement parcourue mesurée par GPS (filtre précision et sauts) pendant le mode livreur uniquement, arrêt en fin de tournée | 🟢 |
| Preuve : signature, photo, réceptionnaire, heure, position (désactivable), commentaire, colis | 🟢 |
| Nouvelle tentative, historique de chaque changement, correction de statut | 🟢 |
| Assistant de chargement : ordre inverse de livraison, regroupement par adresse, par zone, liste à cocher, contrôle par scan | ✅ écran ouvert dans le test de parcours · 🟢 scan |

## Statistiques et historique

| Fonction | État |
|---|---|
| Jour / semaine / mois : livraisons, échecs, taux de réussite, ponctualité, km mesurés (réel) séparés des km planifiés et économisés (estimés) | ✅ (calcul testé) |
| Graphique à barres, valeur au toucher, tableau des valeurs | ✅ (test d'interface) |
| Historique des tournées et des événements | 🟢 |

## Hors ligne et synchronisation

| Fonction | État |
|---|---|
| Fonctionnement complet sans compte ni réseau ; file de synchronisation persistante (WorkManager) quand un compte serveur est configuré | 🟢 |
| Backend : connexion, synchronisation idempotente, dernière écriture gagnante, cloisonnement des comptes | ✅ 10 tests |
| ⚠️ Synchronisation montante uniquement (téléphone → serveur) ; pas encore de récupération des tournées depuis le serveur | ⚠️ |
| ⚠️ Les fichiers photo/signature des preuves ne sont pas encore envoyés par l'application (le serveur sait les recevoir) | ⚠️ |

## Interface, confidentialité, sécurité

| Fonction | État |
|---|---|
| 22 écrans ; thème clair/sombre/auto ; français/anglais ; retour haptique réglable ; squelettes de chargement | ✅ démarrage + parcours testés |
| **1.1.0** Design inspiré d'Apple (HIG) : grands titres, listes groupées, barre d'onglets flottante translucide, boutons en gélule sans effet d'onde (léger assombrissement au toucher), interrupteurs, curseur et contrôle segmenté façon iOS, police Inter (OFL), fonds noirs et gris anthracite en sombre | ✅ captures clair/sombre générées · 🟢 rendu sur téléphone réel |
| **1.1.0** Mise à jour par-dessus la version précédente sans perte de données (même clé, schéma de base inchangé, migration destructive interdite par un test) ; carte « Nouveautés » une fois après mise à jour | ✅ (2 tests de garde) · 🟢 installation réelle par-dessus 1.0.0 |
| Icônes adaptatives, monochrome, écran de démarrage générés depuis le logo officiel ; logo SMKTECH sur démarrage, profil, à propos | ✅ |
| Autorisations demandées au moment du besoin ; aucun suivi caché | 🟢 |
| Jeton chiffré (Android Keystore), HTTPS imposé, sauvegarde désactivée, journaux retirés en release | 🟢 |
| Export JSON, suppression totale, rétention réglable, politique modifiable | ✅ écran ouvert dans le test de parcours |

## Livrables de compilation

| Élément | État |
|---|---|
| APK debug (par architecture + universel) | ✅ compilé |
| APK release + AAB | ✅ compilés, **signés avec la clé de test** (aucune clé de production fournie) |
| R8 (réduction, obfuscation) en release | ✅ compilé · 🟢 non exécuté sur téléphone |
