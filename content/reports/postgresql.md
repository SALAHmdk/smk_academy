# PostgreSQL — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée totale 600 min ; leçons de 7 800 à 11 000 caractères environ)
- Fichiers : `content/postgresql.py`, `content/postgresql_m3_m5.py`, `content/build/postgresql.json`
- Contrôles :
  - `python3 scripts/check_code_blocks.py content/build/postgresql.json` → 0 bloc vérifié, 0 avertissement, 0 échec
    (ce script n'exécute ni `sql` ni `bash` ; l'exécution réelle est décrite ci-dessous).
  - `python3 scripts/validate_course.py content/build/postgresql.json` → OK ; structure `5 [3, 3, 3, 3, 3] [10, 10, 10, 10, 10]`.
  - `scripts/check_sql_course.py` ne s'applique pas (codé en dur pour `sql_debutant.py`).

## Exécuté réellement sur PostgreSQL 16.15 (serveur local, bases jetables)

Banc d'essai (hors dépôt) : pour chaque leçon, base `boutique` neuve (fuseau `Europe/Paris`) + script de la leçon 1,
puis **chaque bloc `sql` / `solution-sql` exécuté dans l'ordre** ; le mini-projet dans une base `boutique_projet` vide.

- Tous les blocs passent, sauf les erreurs **voulues** : leurs messages réels (y compris `DETAIL`) correspondent mot
  pour mot à ceux cités (CHECK, UNIQUE, FK, `integer out of range`, `numeric field overflow`, `invalid input syntax`,
  `current transaction is aborted…`, `new row violates check option…`, exceptions PL/pgSQL), et les gabarits de syntaxe
  (`fonction(...) OVER (...)`, `CREATE FUNCTION nom(parametres)`, `SELECT ...;`, fragment `avg(total) OVER (...)`).
  Seul échec de contexte : `REVOKE EXECUTE ON FUNCTION passer_commande(...)` (M5 L1) exige la fonction du module 4,
  ce que la leçon signale.
- Les 15 blocs ```text ont été **remplacés par la sortie réelle de psql** (format aligné, `(n rows)`, `\pset null NULL`).
  Les valeurs étaient déjà justes ; seule la mise en forme a changé. La note de format de la leçon 1 a été mise à jour.
- Les résultats annoncés en commentaire dans les exemples et corrections ont été comparés à la sortie réelle :
  tous conformes (taux 50.0, id 5, 63 jours, 29/33/49 jours, Klik/gris, niveaux de fidélité, 128.80, 29.88,
  commande 7 créée, rangs des ventes, etc.).
- Plans `EXPLAIN` (M2 L3) : remplacés par les vraies sorties sur 1 000 000 de lignes (Gather + Parallel Seq Scan,
  puis Bitmap Heap Scan, puis EXPLAIN (ANALYZE, BUFFERS)) ; la leçon précise que coûts et temps varient.
- Concurrence (M4 L1), testée avec deux sessions psql simultanées : mise à jour perdue en READ COMMITTED (stock 1 au
  lieu de 0), `could not serialize access due to concurrent update` en REPEATABLE READ, mise à jour atomique (la
  seconde session renvoie 0 ligne), `deadlock detected`.
- RLS (M5 L1) : lecture (commandes 2 et 5 pour le client 2 ; 0 ligne sans paramètre), politiques INSERT et UPDATE
  (insertion et transfert vers un autre client refusés, commande livrée non modifiable, commande en attente modifiable).
- Mini-projet (M5 L3) : script complet exécuté sur base vide, puis test fonctionnel avec données : email unique sans
  casse, une seule adresse principale, CHECK du code postal, colonne générée `montant`, trigger de transition,
  horodatage `modifie_le`, vue `security_invoker`, analyses CTE + fenêtrage, RLS de `app_web` (lecture, insertion
  refusée pour un autre client, `DELETE` refusé, `UPDATE (stock)` accepté, `prix` refusé), `app_reporting` voit tout.
- Sauvegarde (M5 L2) : toutes les commandes `pg_dump` (formats p, c, d avec `-j 4`, `--schema-only`, `--data-only`,
  `-t`, `-n`), `pg_restore` (`--clean --if-exists`, `-j`, `-l`, `-t`, `-f`), restauration texte avec
  `ON_ERROR_STOP` et `--single-transaction`, `pg_dumpall --globals-only`, détection d'une archive tronquée par
  `pg_restore -l`, exercice `boutique_recette`. L'avertissement réel de `--data-only` (FK circulaire de `categories`)
  a été ajouté à la leçon.

## Corrections apportées grâce à l'exécution

- M2 L1 : l'exemple `SET NOT NULL` sur `clients.ville` réussissait et cassait les insertions sans ville des leçons
  suivantes → ajout du `DROP NOT NULL` ; l'exemple de doublon d'email fournit une ville pour montrer l'erreur UNIQUE.
- M2 L2 / L3 : les corrections d'exercices recréaient des index déjà créés dans la leçon → `CREATE INDEX IF NOT EXISTS`.
- M3 L2 : les requêtes de fenêtrage utilisaient une CTE `totaux` non autonome → vue temporaire `CREATE TEMP VIEW totaux`.
- M4 L1 : la correction de l'exercice 1 crée maintenant la table `stocks_entrepot`.
- M5 L1 : la correction de l'exercice 1 utilise un nouveau groupe (`lecture_seule`) au lieu de recréer `lecture` ;
  le `GRANT CONNECT` ne mentionne plus un rôle inexistant.
- M1 L1 : ajout de `ALTER DATABASE boutique SET timezone = 'Europe/Paris'` pour que les dates s'affichent comme dans
  la formation.

## Non exécuté / points d'attention

- Les commandes avec `-h localhost -U postgres` ont été exécutées par le socket local (le serveur de test exige un mot
  de passe en TCP) ; la leçon le signale. Le script bash de sauvegarde quotidienne (chemins `/sauvegardes/…`, rôle
  `sauvegarde`) et la sauvegarde nocturne du mini-projet n'ont pas été lancés tels quels ; leurs commandes
  `pg_dump`/`pg_restore`/`createdb`/`dropdb` l'ont été individuellement.
- Méta-commandes interactives non exécutées : `\password`, `\c` (dans les blocs), `\timing`, `\x`.
- `CREATE INDEX CONCURRENTLY` et `REFRESH MATERIALIZED VIEW CONCURRENTLY` exécutés ; leur absence de blocage n'a pas
  été mesurée sous charge.
- L'affirmation « les colonnes d'identité ne demandent pas le droit USAGE sur la séquence » (M5 L1) est confirmée
  indirectement : dans le mini-projet, `app_web` a inséré dans `commandes` (identité) sans aucun droit sur la séquence.
  Le cas `serial` (droit USAGE nécessaire) n'a pas été testé.
- Les résultats dépendent des données d'origine ; certains exemples les modifient (signalé là où c'est utile).
- La collation du serveur de test était `C.UTF-8` ; les tris affichés ne dépendent pas de la collation (pas de cas
  ambigu avec accents ou majuscules).
