# MySQL — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 540 min)
- `validate_course.py` : OK
- `check_code_blocks.py` : 2 blocs vérifiés, 7 avertissements, 0 échec
  - Les 2 blocs vérifiés :
    - la démonstration d'injection SQL en Python/sqlite3, dont la sortie est comparée ;
    - `connexion.php`, qui s'exécute sans erreur dans l'environnement du vérificateur.
  - Les 7 avertissements sont des fragments qui ont besoin d'une connexion :
    - 6 blocs PHP qui utilisent `$pdo` ou `require 'connexion.php'` ;
    - 1 bloc Python avec `import mysql.connector`, module absent ici.
  - Tous les blocs PHP passent `php -l` et les blocs Python compilent.

## Tests réels sur MySQL 8.0.46 (serveur local fourni par le coordinateur)

Toutes les requêtes ```sql / ```solution-sql de la formation ont été exécutées dans l'ordre des leçons, dans des bases jetables. Celles-ci portaient les noms du cours (`librairie`, `reservations`, `essai`…) sur un serveur vierge. Bases et comptes de test ont été **supprimés** à la fin : le serveur est revenu à son état initial (4 bases système, comptes d'origine).

- **Sorties `text`.** Les 13 sorties SQL et la sortie EXPLAIN ont été remplacées par la sortie réelle de `mysql -t`. Chaque requête a été exécutée sur une base remise à l'état de la formation (schéma du module 2 + données du module 3).
  - Valeurs identiques aux prévisions : GROUP_CONCAT, HAVING/AVG, tri des ENUM, fonctions de fenêtrage, vue, procédure, vue du mini-projet.
  - Le client calcule la largeur des colonnes en octets : les colonnes accentuées sont un peu plus larges. La leçon le signale.
- **Exécuté avec succès** :
  - les procédures `commandes_client`, `annuler_commande` (OUT = 3, erreur 1644 sur une commande expédiée), `reassort`, `reserver` et `annuler_reservation` ;
  - la fonction `montant_commande` (42.90 / 51.80) ;
  - le déclencheur `trg_lignes_stock` (décrément du stock, erreur 1690 si le stock est insuffisant) ;
  - `COALESCE(SUM(...), 0.00)` → `0.00` ;
  - le script complet du mini-projet : réservations 1 à 5, erreurs 1644 sur chevauchement et sur capacité, vue, chiffre d'affaires, recherche de disponibilité ;
  - les comptes et GRANT ;
  - `mysqldump` + restauration (5 réservations, 2 procédures restaurées) ;
  - les commentaires de résultats des corrections, recontrôlés (Léa = 7, Astérix 9.86, PREPARE, erreurs 1451/1452/1175, REPEATABLE-READ…).
- **Code PHP testé avec PDO sur le serveur réel** :
  - réservation du mini-projet : succès, puis message métier en cas de conflit ;
  - lecture paramétrée ;
  - transaction de commande : succès, rollback si un livre est inconnu, rollback si le déclencheur refuse un stock insuffisant.
- **Corrections faites grâce aux tests** :
  1. Transaction PHP (M5 L2) : `INSERT … SELECT … FROM livres` échouait avec l'erreur 1442 une fois le déclencheur du module 4 en place. Le prix est maintenant lu d'abord, puis la ligne est insérée avec `VALUES`. M4 L3 explique cette limite.
  2. Compte de sauvegarde (M5 L1) : sans `SHOW_ROUTINE`, `mysqldump --routines` **n'exporte aucune procédure, sans erreur**. Le privilège est ajouté, avec un encadré « piège vérifié ».
  3. Comptes (M5 L1) : le bloc d'exemple supprimait `librairie_app` avant les GRANT, et `compta`/`stagiaire` n'étaient pas créés. Comme GRANT ne crée plus de compte en 8.0 (erreur 1410), j'ai ajouté les `CREATE USER` et sorti `DROP USER` du bloc.
  4. EXPLAIN (M4 L2) : le tableau simplifié est remplacé par la vraie sortie. Le texte sur `YEAR(date_commande)` est nuancé : sur la petite table, MySQL parcourt tout l'index (`type = index`) pour les deux requêtes.
  5. Ajout d'une astuce `--default-character-set=utf8mb4` (M1 L3). Avec un client en latin1, les messages SIGNAL accentués s'affichaient mal.
- **Erreurs restantes à l'exécution, toutes voulues** :
  - fragments de définition de colonnes ;
  - exemples d'erreur : 1055, 3780, 1264/1406, 1644 ;
  - `SOURCE /chemin/vers/…` ;
  - affichage de l'invite `mysql>` ;
  - un exercice M4 L2 qui recrée un index déjà créé en M4 L1.

## Non testé / différences de version

- **Tests faits sur 8.0.46, pas sur 8.4.** Rien dans la formation ne dépend d'une particularité de la 8.4 : celle-ci est seulement recommandée comme version LTS (installation, image Docker `mysql:8.4`, chemin Windows `MySQL Server 8.4`). Points à garder en tête pour la 8.4 :
  - `mysql_native_password` y est désactivé par défaut (non utilisé dans le cours) ;
  - les privilèges de `mysqldump` sont à revérifier.
- **Non testés** :
  - Python `mysql-connector-python` (module absent) ;
  - `mysql_config_editor` et la planification ;
  - les étapes des installateurs Windows/macOS/Docker et l'interface de Workbench (décrites de façon générique) ;
  - le mode Safe Updates *de Workbench* (seul `SET SQL_SAFE_UPDATES` a été testé, erreur 1175 obtenue).
- **Longueur** : la leçon mini-projet fait environ 12 700 caractères. C'est au-dessus de la cible de 11 000, mais sous la limite de 16 000 du validateur.
