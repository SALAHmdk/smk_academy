"""Modules 3 à 5 de « MySQL » (importé par content/mysql.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Manipuler et interroger les données
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Remplir la librairie

Les tables du module 2 sont vides. Exécutez ce script une fois (dans Workbench ou avec `SOURCE`) : il servira à tous les exemples de la suite.

```sql
USE librairie;

INSERT INTO clients (prenom, nom, email, ville, inscrit_le) VALUES
  ('Amina', 'Benali', 'amina@exemple.fr', 'Paris',     '2025-01-12'),
  ('Lucas', 'Martin', 'lucas@exemple.fr', 'Lyon',      '2025-02-03'),
  ('Sofia', 'Rossi',  'sofia@exemple.fr', 'Paris',     '2025-03-18'),
  ('Karim', 'Haddad', 'karim@exemple.fr', 'Marseille', '2025-05-07'),
  ('Emma',  'Dubois', 'emma@exemple.fr',  'Lille',     '2025-06-21'),
  ('Yanis', 'Morel',  'yanis@exemple.fr', NULL,        '2025-09-30');

INSERT INTO livres (titre, auteur, genre, prix, stock) VALUES
  ('Le Petit Prince',          'Antoine de Saint-Exupéry', 'Jeunesse',     8.90, 12),
  ('Les Misérables',           'Victor Hugo',              'Roman',       12.50,  5),
  ('Germinal',                 'Émile Zola',               'Roman',        9.80,  0),
  ('Apprendre SQL',            'Claire Petit',             'Informatique', 34.00, 7),
  ('Python facile',            'Marc Leroy',               'Informatique', 29.90, 3),
  ('Astérix le Gaulois',       'Goscinny et Uderzo',       'BD',          10.95,  9),
  ('Le Comte de Monte-Cristo', 'Alexandre Dumas',          'Roman',       14.20,  4);

INSERT INTO commandes (client_id, date_commande, statut) VALUES
  (1, '2026-09-02 10:15:00', 'expediee'),
  (2, '2026-09-05 14:30:00', 'expediee'),
  (1, '2026-09-20 09:05:00', 'payee'),
  (3, '2026-10-01 18:45:00', 'expediee'),
  (4, '2026-10-03 11:20:00', 'annulee'),
  (5, '2026-10-15 16:00:00', 'payee'),
  (2, '2026-10-28 08:50:00', 'en_attente');

INSERT INTO lignes_commande (commande_id, livre_id, quantite, prix_unitaire) VALUES
  (1, 1, 1,  8.90), (1, 4, 1, 34.00),
  (2, 2, 2, 12.50),
  (3, 5, 1, 29.90), (3, 6, 2, 10.95),
  (4, 7, 1, 14.20), (4, 1, 1,  8.90),
  (5, 3, 1,  9.80),
  (6, 4, 1, 34.00), (6, 5, 1, 29.90),
  (7, 6, 3, 10.95);
```

Aucune colonne `id` n'est fournie pour `clients`, `livres` et `commandes` : `AUTO_INCREMENT` numérote les lignes 1, 2, 3… dans l'ordre d'insertion. C'est pourquoi les commandes peuvent référencer le client 1 (Amina) ou le livre 4 (*Apprendre SQL*).

> Sur une base qui a déjà servi (lignes supprimées, insertions annulées), les numéros pourraient commencer plus loin. Pour repartir de zéro, supprimez et recréez la base avec le script du module 2.

## INSERT : les formes à connaître

> Les exemples d'insertion de cette leçon qui suivent le script modifieraient les résultats affichés plus loin. Pour garder la librairie identique, exécutez-les entre `START TRANSACTION;` et `ROLLBACK;` (expliqué à la leçon suivante), ou contentez-vous de les lire.

**Toujours lister les colonnes** : la requête reste juste si l'on ajoute une colonne à la table plus tard. Une seule instruction peut insérer **plusieurs lignes**, ce qui est bien plus rapide que de multiples `INSERT`.

MySQL accepte aussi une syntaxe propre, `INSERT … SET`, lisible pour une seule ligne :

```sql
INSERT INTO livres SET titre = 'Le Horla', auteur = 'Guy de Maupassant',
                       genre = 'Nouvelles', prix = 4.50, stock = 6;
```

## Récupérer l'identifiant généré

Après une insertion, `LAST_INSERT_ID()` renvoie l'identifiant que vient de générer **votre connexion**, même si d'autres clients insèrent en même temps :

```sql
INSERT INTO commandes (client_id) VALUES (6);
SELECT LAST_INSERT_ID();
```

Pour un `INSERT` de plusieurs lignes, elle renvoie l'identifiant de la **première** ligne insérée. Les applications l'utilisent pour enchaîner les insertions : créer une commande, puis ses lignes (module 5).

> **Différence avec PostgreSQL.** PostgreSQL renvoie l'identifiant directement avec `INSERT … RETURNING id`. MySQL ne connaît pas `RETURNING` : on utilise `LAST_INSERT_ID()` (ou la fonction équivalente du connecteur, comme `lastInsertId()` en PHP).

## Insérer ou mettre à jour : ON DUPLICATE KEY UPDATE

Imaginons une table qui compte les consultations de chaque fiche livre :

```sql
CREATE TABLE vues_livres (
  livre_id INT UNSIGNED NOT NULL PRIMARY KEY,
  nb       INT UNSIGNED NOT NULL,
  CONSTRAINT fk_vues_livre FOREIGN KEY (livre_id) REFERENCES livres (id)
) ENGINE = InnoDB;

INSERT INTO vues_livres (livre_id, nb) VALUES (4, 1)
ON DUPLICATE KEY UPDATE nb = nb + 1;
```

La première exécution insère la ligne `(4, 1)`. Les suivantes provoquent un conflit sur la clé primaire : au lieu d'une erreur, MySQL exécute la partie `UPDATE` et incrémente `nb`. Le client indique 1 ligne affectée pour une insertion et 2 pour une mise à jour.

Deux variantes à manier avec prudence :

- `INSERT IGNORE` transforme les erreurs (doublon, valeur invalide…) en simples avertissements : la ligne fautive est **silencieusement** abandonnée ;
- `REPLACE` **supprime** la ligne existante puis en insère une nouvelle : les colonnes non fournies reprennent leur valeur par défaut, et les clés étrangères en `ON DELETE CASCADE` peuvent supprimer des lignes liées.

> **Différence avec PostgreSQL.** L'équivalent PostgreSQL s'écrit `INSERT … ON CONFLICT (livre_id) DO UPDATE SET nb = vues_livres.nb + 1`.

## Lire les données : rappel et particularités MySQL

`SELECT` fonctionne comme dans tout SGBD. Les clients :

```sql
SELECT id, prenom, nom, ville FROM clients;
```

```text
+----+--------+--------+-----------+
| id | prenom | nom    | ville     |
+----+--------+--------+-----------+
|  1 | Amina  | Benali | Paris     |
|  2 | Lucas  | Martin | Lyon      |
|  3 | Sofia  | Rossi  | Paris     |
|  4 | Karim  | Haddad | Marseille |
|  5 | Emma   | Dubois | Lille     |
|  6 | Yanis  | Morel  | NULL      |
+----+--------+--------+-----------+
```

Les résultats sont présentés tels que les affiche le client `mysql` en format tableau (option `-t`, ou en mode interactif). Ce client calcule la largeur des colonnes en octets : une colonne qui contient des lettres accentuées peut paraître un peu plus large que nécessaire.

**Concaténer.** Par défaut, MySQL n'utilise pas `||` pour concaténer (c'est un ancien synonyme de `OR`) : on écrit `CONCAT`. Attention, `CONCAT` renvoie `NULL` dès qu'un argument est `NULL` ; `CONCAT_WS` (*with separator*) ignore les `NULL`.

```sql
SELECT CONCAT(prenom, ' ', nom) AS client,
       IFNULL(ville, 'non renseignée') AS ville
FROM clients
ORDER BY nom
LIMIT 3;
```

```text
+--------------+-----------+
| client       | ville     |
+--------------+-----------+
| Amina Benali | Paris     |
| Emma Dubois  | Lille     |
| Karim Haddad | Marseille |
+--------------+-----------+
```

`IFNULL(a, b)` est la version MySQL à deux arguments de `COALESCE`, qui fonctionne aussi.

**Paginer.** MySQL accepte `LIMIT n OFFSET d` et une forme courte, `LIMIT d, n`, où le **décalage vient en premier** :

```sql
SELECT titre, prix
FROM livres
ORDER BY prix DESC
LIMIT 2, 2;      -- identique à LIMIT 2 OFFSET 2 : saute 2 lignes, en garde 2
```

```text
+--------------------------+-------+
| titre                    | prix  |
+--------------------------+-------+
| Le Comte de Monte-Cristo | 14.20 |
| Les Misérables           | 12.50 |
+--------------------------+-------+
```

**Casse.** Avec la collation par défaut, `WHERE ville = 'paris'` trouve les clients de Paris (module 2).

**Division.** En MySQL, `/` donne toujours un résultat décimal : `7 / 2` vaut `3.5000`. La division entière s'écrit `7 DIV 2` (3). En PostgreSQL, `7 / 2` vaut 3.

## À retenir

- Listez toujours les colonnes dans `INSERT` ; insérez plusieurs lignes en une instruction.
- `LAST_INSERT_ID()` renvoie le dernier identifiant généré par **votre** connexion ; pas de `RETURNING` en MySQL.
- `ON DUPLICATE KEY UPDATE` insère ou met à jour ; `INSERT IGNORE` et `REPLACE` sont à manier avec prudence.
- Concaténation avec `CONCAT` / `CONCAT_WS`, valeur par défaut avec `IFNULL` ou `COALESCE`.
- `LIMIT d, n` : le décalage d'abord, le nombre de lignes ensuite.

## Exercices

### Exercice 1 — Nouveau client

Inscrivez la cliente Léa Fabre (`lea@exemple.fr`, Nantes, inscrite le 1er décembre 2026), puis affichez l'identifiant qui lui a été attribué.

```solution-sql
INSERT INTO clients (prenom, nom, email, ville, inscrit_le)
VALUES ('Léa', 'Fabre', 'lea@exemple.fr', 'Nantes', '2026-12-01');
SELECT LAST_INSERT_ID();
-- 7 sur une base fraîchement remplie (les identifiants 1 à 6 sont pris).
```

### Exercice 2 — Doublon d'email

Que se passe-t-il si vous réexécutez exactement la même insertion ? Et avec `'LEA@exemple.fr'` ?

```solution-text
Les deux insertions échouent avec l'erreur 1062 (Duplicate entry) sur la contrainte uq_clients_email.
Pour la seconde, la collation utf8mb4_0900_ai_ci ignore la casse : 'LEA@exemple.fr' est considéré
comme identique à 'lea@exemple.fr'. Et comme l'erreur a pu consommer un numéro AUTO_INCREMENT,
le prochain client n'aura pas forcément l'identifiant suivant.
```

### Exercice 3 — Catalogue paginé

Affichez la deuxième page du catalogue trié par titre, à raison de 3 livres par page, avec la syntaxe courte de `LIMIT`.

```solution-sql
SELECT titre, prix
FROM livres
ORDER BY titre
LIMIT 3, 3;
-- Page p avec n lignes : LIMIT (p - 1) * n, n
```
"""

M3_L2 = r"""
## Travailler sans abîmer la base

Cette leçon modifie et supprime des données. Pour garder la librairie intacte pour la suite, exécutez les exemples **dans une transaction que vous annulez** :

```sql
START TRANSACTION;
-- … vos UPDATE et DELETE, suivis de SELECT pour observer le résultat …
ROLLBACK;
```

Vous comprendrez précisément ce mécanisme en fin de leçon.

## UPDATE

```sql
UPDATE livres
SET prix = 13.00, stock = stock + 10
WHERE id = 2;
```

La règle d'or est la même qu'avec tout SGBD : **sans `WHERE`, toutes les lignes sont modifiées**. Avant un `UPDATE` important, exécutez le `SELECT` qui a le même `WHERE` pour voir les lignes concernées.

```sql
-- Hausse de 5 % des romans, arrondie au centime
SELECT id, titre, prix FROM livres WHERE genre = 'Roman';
UPDATE livres SET prix = ROUND(prix * 1.05, 2) WHERE genre = 'Roman';
```

MySQL autorise un `UPDATE` **sur plusieurs tables** avec une jointure. Remettre en stock les livres de la commande annulée n° 5 :

```sql
UPDATE livres l
JOIN lignes_commande lc ON lc.livre_id = l.id
SET l.stock = l.stock + lc.quantite
WHERE lc.commande_id = 5;
```

> **Différence avec PostgreSQL.** PostgreSQL écrit la jointure avec `FROM` : `UPDATE livres l SET stock = l.stock + lc.quantite FROM lignes_commande lc WHERE lc.livre_id = l.id AND lc.commande_id = 5;`

Pour une seule table, MySQL accepte aussi `ORDER BY` et `LIMIT` dans un `UPDATE` ou un `DELETE` (par exemple pour traiter un gros volume par paquets de 1000 lignes).

## DELETE et TRUNCATE

```sql
DELETE FROM lignes_commande
WHERE commande_id = 5 AND livre_id = 3;
```

Supprimer avec une jointure : toutes les lignes des commandes annulées. On indique après `DELETE` la table dont on supprime les lignes :

```sql
DELETE lc
FROM lignes_commande lc
JOIN commandes co ON co.id = lc.commande_id
WHERE co.statut = 'annulee';
```

`TRUNCATE TABLE t` vide une table d'un coup et **remet son compteur `AUTO_INCREMENT` à 1**. Mais c'est une instruction de structure : elle valide implicitement la transaction et ne s'annule pas. InnoDB refuse aussi de vider une table référencée par une clé étrangère. Ne l'utilisez pas ici.

## Les garde-fous

**Le mode Safe Updates.** Workbench active par défaut l'option `sql_safe_updates` : un `UPDATE` ou un `DELETE` dont le `WHERE` n'utilise pas une colonne indexée (ou qui n'a pas de `LIMIT`) est refusé avec l'**erreur 1175**. Ce n'est pas un bug, c'est une protection : ajoutez une condition sur la clé, ou désactivez-la ponctuellement en connaissance de cause :

```sql
SET SQL_SAFE_UPDATES = 0;   -- pour la session en cours seulement
-- … modification massive vérifiée au préalable …
SET SQL_SAFE_UPDATES = 1;
```

**Les clés étrangères.** InnoDB refuse les opérations qui casseraient une relation :

| Opération | Erreur |
|---|---|
| Supprimer le client 1, qui a des commandes (`ON DELETE RESTRICT`) | 1451 : *Cannot delete or update a parent row* |
| Créer une commande pour le client 42, inexistant | 1452 : *Cannot add or update a child row* |
| Insérer un email déjà utilisé | 1062 : *Duplicate entry* |

En revanche, `DELETE FROM commandes WHERE id = 7;` réussit et supprime aussi la ligne de cette commande, grâce à `ON DELETE CASCADE`.

## Les transactions

Une **transaction** regroupe plusieurs instructions en un bloc **tout ou rien**. Exemple : passer une commande, c'est créer la commande, créer ses lignes et diminuer le stock. Si l'une des étapes échoue, aucune ne doit rester.

```sql
START TRANSACTION;

INSERT INTO commandes (client_id) VALUES (6);
SET @cmd = LAST_INSERT_ID();

INSERT INTO lignes_commande (commande_id, livre_id, quantite, prix_unitaire)
SELECT @cmd, id, 1, prix FROM livres WHERE id = 2;

UPDATE livres SET stock = stock - 1 WHERE id = 2;

SELECT * FROM lignes_commande WHERE commande_id = @cmd;   -- la ligne est visible…

ROLLBACK;   -- … mais tout est annulé : remplacez par COMMIT pour valider
```

`@cmd` est une **variable de session** : elle garde une valeur le temps de la connexion. `SELECT … FROM livres` recopie le prix courant dans la ligne de commande.

Les points à connaître :

- **autocommit** : hors transaction explicite, MySQL valide chaque instruction **immédiatement** (`autocommit = 1`) ;
- `START TRANSACTION` (ou `BEGIN`) ouvre une transaction ; `COMMIT` la valide ; `ROLLBACK` l'annule ;
- les instructions de structure (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`) **valident implicitement** la transaction en cours ;
- les transactions n'existent qu'avec InnoDB ;
- tant qu'une transaction n'est pas validée, les autres connexions ne voient pas ses modifications.

## Verrouiller une ligne

Deux clients achètent le dernier exemplaire de *Python facile* à la même seconde. Pour éviter de vendre deux fois le même livre, on **verrouille** la ligne lue :

```sql
START TRANSACTION;
SELECT stock FROM livres WHERE id = 5 FOR UPDATE;   -- la seconde transaction attend ici
UPDATE livres SET stock = stock - 1 WHERE id = 5 AND stock > 0;
COMMIT;
```

`FOR UPDATE` bloque les autres transactions qui veulent modifier ou verrouiller cette ligne jusqu'au `COMMIT` ou au `ROLLBACK`.

> **Différence avec PostgreSQL.** Le niveau d'isolation par défaut d'InnoDB est `REPEATABLE READ` (`SELECT @@transaction_isolation;`), celui de PostgreSQL `READ COMMITTED`. Pour des transactions courtes comme celles-ci, la différence se voit rarement, mais elle explique certains écarts de comportement en cas d'accès concurrents.

## À retenir

- `UPDATE` et `DELETE` sans `WHERE` touchent toutes les lignes : vérifiez d'abord avec un `SELECT`.
- MySQL permet `UPDATE` et `DELETE` avec jointure, et `ORDER BY … LIMIT` sur une seule table.
- Safe Updates (erreur 1175) et clés étrangères (1451, 1452) sont des protections, pas des obstacles.
- `START TRANSACTION` … `COMMIT` / `ROLLBACK` ; hors transaction, chaque instruction est validée aussitôt.
- `SELECT … FOR UPDATE` verrouille les lignes lues jusqu'à la fin de la transaction.

## Exercices

### Exercice 1 — Solde sur la BD

Dans une transaction, baissez de 10 % le prix des livres du genre « BD », vérifiez le résultat, puis annulez.

```solution-sql
START TRANSACTION;
UPDATE livres SET prix = ROUND(prix * 0.90, 2) WHERE genre = 'BD';
SELECT titre, prix FROM livres WHERE genre = 'BD';   -- Astérix le Gaulois : 9.86
ROLLBACK;
SELECT titre, prix FROM livres WHERE genre = 'BD';   -- de nouveau 10.95
```

### Exercice 2 — Expliquer un refus

`DELETE FROM clients WHERE id = 2;` échoue avec l'erreur 1451. Pourquoi ? Comment supprimer Lucas si c'est vraiment nécessaire ?

```solution-text
Lucas a des commandes (les commandes 2 et 7), et la clé étrangère
fk_commandes_client est en ON DELETE RESTRICT : InnoDB refuse de laisser des commandes orphelines.
Pour le supprimer, il faudrait d'abord traiter ses commandes (les supprimer, ce qui supprime aussi
leurs lignes par CASCADE, ou les rattacher à un autre compte), dans une transaction. En pratique,
on préfère souvent anonymiser le client (vider nom et email) pour conserver l'historique comptable.
```

### Exercice 3 — Stock épuisé

Dans une transaction, mettez à zéro le stock de tous les livres qui figurent dans une commande « en_attente », en une seule instruction, puis annulez.

```solution-sql
START TRANSACTION;
UPDATE livres l
JOIN lignes_commande lc ON lc.livre_id = l.id
JOIN commandes co ON co.id = lc.commande_id
SET l.stock = 0
WHERE co.statut = 'en_attente';
SELECT titre, stock FROM livres WHERE id = 6;   -- Astérix le Gaulois : 0
ROLLBACK;
```
"""

M3_L3 = r"""
## Les jointures : rappel

Une jointure associe les lignes de plusieurs tables grâce à leurs clés. La syntaxe est identique à celle de PostgreSQL :

- `JOIN` (ou `INNER JOIN`) ne garde que les lignes qui ont une correspondance des deux côtés ;
- `LEFT JOIN` garde **toutes** les lignes de la table de gauche, avec des `NULL` à droite quand il n'y a pas de correspondance.

Les clients qui n'ont jamais commandé :

```sql
SELECT c.prenom, c.nom
FROM clients c
LEFT JOIN commandes co ON co.client_id = c.id
WHERE co.id IS NULL;
```

```text
+--------+-------+
| prenom | nom   |
+--------+-------+
| Yanis  | Morel |
+--------+-------+
```

## Agréger : chiffre d'affaires par client

Quatre tables sont reliées ici : chaque client, ses commandes non annulées et leurs lignes.

```sql
SELECT c.prenom,
       COUNT(DISTINCT co.id)              AS nb_commandes,
       SUM(lc.quantite * lc.prix_unitaire) AS total
FROM clients c
JOIN commandes co       ON co.client_id = c.id
JOIN lignes_commande lc ON lc.commande_id = co.id
WHERE co.statut <> 'annulee'
GROUP BY c.id, c.prenom
ORDER BY total DESC;
```

```text
+--------+--------------+-------+
| prenom | nb_commandes | total |
+--------+--------------+-------+
| Amina  |            2 | 94.70 |
| Emma   |            1 | 63.90 |
| Lucas  |            2 | 57.85 |
| Sofia  |            1 | 23.10 |
+--------+--------------+-------+
```

`COUNT(DISTINCT co.id)` est indispensable : la jointure avec les lignes répète chaque commande autant de fois qu'elle contient de livres. Karim n'apparaît pas : sa seule commande est annulée. Les montants s'affichent avec deux décimales car ils sont calculés sur des `DECIMAL(6, 2)`.

## ONLY_FULL_GROUP_BY

Avec le mode `ONLY_FULL_GROUP_BY` (actif par défaut), chaque colonne du `SELECT` doit être groupée, agrégée ou **dépendre fonctionnellement** des colonnes groupées. Grouper par `c.id`, la clé primaire, suffit donc pour afficher `c.prenom`. En revanche :

```sql
SELECT ville, prenom, COUNT(*) FROM clients GROUP BY ville;   -- erreur 1055
```

est refusée : quel prénom afficher pour Paris, Amina ou Sofia ? D'anciennes versions de MySQL (ou un serveur où ce mode est désactivé) choisissaient un prénom **au hasard** sans prévenir. PostgreSQL applique la même règle stricte.

## GROUP_CONCAT : une liste par groupe

`GROUP_CONCAT`, propre à MySQL, assemble les valeurs d'un groupe en une seule chaîne :

```sql
SELECT genre,
       COUNT(*) AS nb,
       GROUP_CONCAT(titre ORDER BY titre SEPARATOR ', ') AS titres
FROM livres
GROUP BY genre
ORDER BY genre;
```

```text
+--------------+----+-----------------------------------------------------+
| genre        | nb | titres                                              |
+--------------+----+-----------------------------------------------------+
| BD           |  1 | Astérix le Gaulois                                  |
| Informatique |  2 | Apprendre SQL, Python facile                        |
| Jeunesse     |  1 | Le Petit Prince                                     |
| Roman        |  3 | Germinal, Le Comte de Monte-Cristo, Les Misérables  |
+--------------+----+-----------------------------------------------------+
```

Le résultat est tronqué au-delà de `group_concat_max_len` (1024 octets par défaut), avec un simple avertissement. L'équivalent PostgreSQL est `string_agg(titre, ', ' ORDER BY titre)`.

`HAVING` filtre les groupes, comme ailleurs :

```sql
SELECT genre, COUNT(*) AS nb, ROUND(AVG(prix), 2) AS prix_moyen
FROM livres
GROUP BY genre
HAVING COUNT(*) >= 2
ORDER BY genre;
```

```text
+--------------+----+------------+
| genre        | nb | prix_moyen |
+--------------+----+------------+
| Informatique |  2 |      31.95 |
| Roman        |  3 |      12.17 |
+--------------+----+------------+
```

## Le tri des ENUM

Piège propre à MySQL : une colonne `ENUM` se trie selon l'**ordre de déclaration** des valeurs, pas selon l'ordre alphabétique. La colonne `statut` a été déclarée `ENUM('en_attente', 'payee', 'expediee', 'annulee')` :

```sql
SELECT statut, COUNT(*) AS nb
FROM commandes
GROUP BY statut
ORDER BY statut;
```

```text
+------------+----+
| statut     | nb |
+------------+----+
| en_attente |  1 |
| payee      |  2 |
| expediee   |  3 |
| annulee    |  1 |
+------------+----+
```

C'est souvent pratique (l'ordre suit le cycle de vie d'une commande). Pour un tri alphabétique, écrivez `ORDER BY CAST(statut AS CHAR)`.

## Les dates en MySQL

| Besoin | MySQL | PostgreSQL |
|---|---|---|
| Maintenant / aujourd'hui | `NOW()`, `CURDATE()` | `now()`, `current_date` |
| Année, mois | `YEAR(d)`, `MONTH(d)` (ou `EXTRACT`) | `EXTRACT(YEAR FROM d)` |
| Mettre en forme | `DATE_FORMAT(d, '%d/%m/%Y')` | `to_char(d, 'DD/MM/YYYY')` |
| Ajouter 30 jours | `DATE_ADD(d, INTERVAL 30 DAY)` | `d + INTERVAL '30 days'` |
| Écart en jours | `DATEDIFF(fin, debut)` | `fin - debut` (pour des `date`) |

Le chiffre d'affaires par mois, hors commandes annulées :

```sql
SELECT DATE_FORMAT(co.date_commande, '%Y-%m') AS mois,
       COUNT(DISTINCT co.id) AS commandes,
       SUM(lc.quantite * lc.prix_unitaire) AS chiffre_affaires
FROM commandes co
JOIN lignes_commande lc ON lc.commande_id = co.id
WHERE co.statut <> 'annulee'
GROUP BY mois
ORDER BY mois;
```

```text
+---------+-----------+------------------+
| mois    | commandes | chiffre_affaires |
+---------+-----------+------------------+
| 2026-09 |         3 |           119.70 |
| 2026-10 |         3 |           119.85 |
+---------+-----------+------------------+
```

MySQL accepte ici l'alias `mois` dans le `GROUP BY` ; PostgreSQL aussi.

## Ce qui existe… et ce qui manque

Depuis MySQL 8.0, vous disposez des **expressions de table communes** (`WITH`, y compris récursives) et des **fonctions de fenêtrage** (`ROW_NUMBER`, `RANK`, `SUM(...) OVER`…). Le classement des livres par chiffre d'affaires :

```sql
SELECT l.titre,
       SUM(lc.quantite * lc.prix_unitaire) AS ca,
       RANK() OVER (ORDER BY SUM(lc.quantite * lc.prix_unitaire) DESC) AS rang
FROM livres l
JOIN lignes_commande lc ON lc.livre_id = l.id
JOIN commandes co       ON co.id = lc.commande_id
WHERE co.statut <> 'annulee'
GROUP BY l.id, l.titre
ORDER BY rang;
```

```text
+--------------------------+-------+------+
| titre                    | ca    | rang |
+--------------------------+-------+------+
| Apprendre SQL            | 68.00 |    1 |
| Python facile            | 59.80 |    2 |
| Astérix le Gaulois       | 54.75 |    3 |
| Les Misérables           | 25.00 |    4 |
| Le Petit Prince          | 17.80 |    5 |
| Le Comte de Monte-Cristo | 14.20 |    6 |
+--------------------------+-------+------+
```

En revanche, **MySQL ne connaît pas `FULL OUTER JOIN`**. On l'émule en réunissant un `LEFT JOIN` et un `RIGHT JOIN` :

```sql
SELECT c.id AS client_id, co.id AS commande_id
FROM clients c LEFT JOIN commandes co ON co.client_id = c.id
UNION
SELECT c.id, co.id
FROM clients c RIGHT JOIN commandes co ON co.client_id = c.id;
```

## À retenir

- Jointures, `GROUP BY` et `HAVING` s'écrivent comme en PostgreSQL ; `COUNT(DISTINCT …)` évite les doubles comptes après une jointure.
- `ONLY_FULL_GROUP_BY` (erreur 1055) interdit les colonnes ambiguës : gardez-le activé.
- `GROUP_CONCAT` assemble une liste par groupe (équivalent de `string_agg`).
- Une colonne `ENUM` se trie dans l'ordre de déclaration de ses valeurs.
- Dates : `DATE_FORMAT`, `DATE_ADD`, `DATEDIFF` ; pas de `FULL OUTER JOIN` (émulation par `UNION`).

## Exercices

### Exercice 1 — Livres jamais vendus

Affichez les livres qui ne figurent dans aucune commande non annulée.

```solution-sql
SELECT l.titre
FROM livres l
WHERE NOT EXISTS (
  SELECT 1
  FROM lignes_commande lc
  JOIN commandes co ON co.id = lc.commande_id
  WHERE lc.livre_id = l.id AND co.statut <> 'annulee'
);
-- Germinal (sa seule commande, la n° 5, est annulée)
```

### Exercice 2 — Fiche client

Pour chaque client, affichez son nom complet et la liste de ses numéros de commande séparés par des virgules ; les clients sans commande affichent « aucune ».

```solution-sql
SELECT CONCAT(c.prenom, ' ', c.nom) AS client,
       IFNULL(GROUP_CONCAT(co.id ORDER BY co.id SEPARATOR ', '), 'aucune') AS commandes
FROM clients c
LEFT JOIN commandes co ON co.client_id = c.id
GROUP BY c.id, c.prenom, c.nom
ORDER BY c.id;
-- Amina Benali : 1, 3 ; Lucas Martin : 2, 7 ; Sofia Rossi : 4 ; Karim Haddad : 5 ;
-- Emma Dubois : 6 ; Yanis Morel : aucune
```

### Exercice 3 — Commandes à relancer

Affichez les commandes « en_attente » avec leur date au format `JJ/MM/AAAA` et la date limite de paiement, 7 jours après la commande.

```solution-sql
SELECT id,
       DATE_FORMAT(date_commande, '%d/%m/%Y') AS passee_le,
       DATE_FORMAT(DATE_ADD(date_commande, INTERVAL 7 DAY), '%d/%m/%Y') AS a_payer_avant
FROM commandes
WHERE statut = 'en_attente';
-- 7 | 28/10/2026 | 04/11/2026
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Index, EXPLAIN, vues et procédures
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le problème : chercher sans index

Imaginez un annuaire de 500 000 clients **non trié**. Pour trouver « Haddad », il faut lire toutes les pages. C'est exactement ce que fait MySQL quand aucune structure ne l'aide : un **parcours complet de la table** (*full table scan*). Sur nos quelques lignes, c'est instantané ; sur des millions, une requête peut prendre plusieurs secondes et ralentir tout le site.

Un **index** joue le rôle de l'index alphabétique d'un livre : une structure triée, séparée de la table, qui permet d'aller directement aux lignes cherchées.

## Comment InnoDB range les données

InnoDB utilise des index en **B-tree** (arbre équilibré) : les valeurs y sont triées, et quelques lectures suffisent pour retrouver une valeur parmi des millions. Le B-tree sert pour l'égalité (`=`), les intervalles (`<`, `BETWEEN`), les préfixes (`LIKE 'Ha%'`) et le tri (`ORDER BY`).

Deux sortes d'index coexistent :

- l'**index de clé primaire** est *clusterisé* (*clustered index*) : les lignes elles-mêmes sont rangées dans l'ordre de la clé primaire. Chercher par `id` est donc toujours rapide ;
- les **index secondaires** (tous les autres) contiennent la valeur indexée **et la clé primaire** de la ligne ; MySQL retrouve ensuite la ligne complète grâce à cette clé.

Conséquence : une clé primaire courte (un `INT UNSIGNED`) rend aussi tous les index secondaires plus compacts.

## Les index que vous avez déjà

Sans le savoir, vous avez créé des index au module 2 :

- `PRIMARY KEY` crée l'index `PRIMARY` ;
- `UNIQUE KEY uq_clients_email` crée un index unique ;
- chaque clé étrangère a besoin d'un index : InnoDB a créé `fk_commandes_client` sur `commandes.client_id`.

```sql
SHOW INDEX FROM commandes;
```

Les colonnes utiles du résultat : `Key_name` (nom de l'index), `Seq_in_index` (position de la colonne dans l'index), `Column_name`, `Non_unique` (0 pour un index unique) et `Cardinality` (estimation du nombre de valeurs distinctes).

## Créer et supprimer un index

```sql
-- Les commandes d'une période sont souvent recherchées
CREATE INDEX idx_commandes_date ON commandes (date_commande);

-- Un index unique empêche aussi les doublons
CREATE UNIQUE INDEX uq_livres_titre_auteur ON livres (titre, auteur);

-- Supprimer un index
DROP INDEX idx_commandes_date ON commandes;
```

On peut aussi déclarer les index directement dans le `CREATE TABLE` (`INDEX idx_nom (colonne)`) ou les ajouter avec `ALTER TABLE t ADD INDEX …`.

Pour une longue colonne texte, on peut n'indexer qu'un **préfixe** : `CREATE INDEX idx_livres_titre ON livres (titre(50));`. Les colonnes `TEXT` l'exigent.

## Les index composés et la règle du préfixe gauche

Un **index composé** porte sur plusieurs colonnes, dans un ordre précis. Il est trié par la première colonne, puis par la deuxième à valeur égale de la première, comme un annuaire trié par nom puis par prénom.

```sql
CREATE INDEX idx_livres_genre_prix ON livres (genre, prix);
```

| Requête | L'index aide-t-il ? |
|---|---|
| `WHERE genre = 'Roman'` | oui : première colonne |
| `WHERE genre = 'Roman' AND prix < 12` | oui : les deux colonnes |
| `WHERE genre = 'Roman' ORDER BY prix` | oui : les prix sont déjà triés dans chaque genre |
| `WHERE prix < 12` | mal ou pas du tout : `prix` n'est pas la première colonne |

C'est la **règle du préfixe gauche** : un index `(a, b, c)` sert pour `a`, pour `a, b` et pour `a, b, c`, mais pas efficacement pour `b` ou `c` seules. L'ordre des colonnes se choisit donc d'après les requêtes : d'abord les colonnes testées par égalité, ensuite celles testées par intervalle ou utilisées pour trier.

Un index `(genre, prix)` rend d'ailleurs inutile un index sur `genre` seul : c'est son préfixe.

## Le coût des index

Les index ne sont pas gratuits :

- chaque `INSERT`, `UPDATE` ou `DELETE` doit aussi mettre à jour **tous** les index concernés ;
- ils occupent de l'espace disque et de la mémoire ;
- un index rarement utilisé ne fait que ralentir les écritures.

Un index est utile sur une colonne **souvent filtrée, jointe ou triée** et **sélective** (beaucoup de valeurs différentes). Une colonne à deux valeurs (`newsletter` oui/non) en tire rarement profit.

MySQL 8 permet de rendre un index **invisible** : il est maintenu mais ignoré par l'optimiseur. On vérifie ainsi, sans risque, qu'un index peut être supprimé :

```sql
ALTER TABLE livres ALTER INDEX idx_livres_genre_prix INVISIBLE;
-- … observer les performances …
ALTER TABLE livres ALTER INDEX idx_livres_genre_prix VISIBLE;
```

> **Différence avec PostgreSQL.** PostgreSQL ne range pas les lignes selon la clé primaire (pas d'index clusterisé maintenu automatiquement) et **ne crée pas** d'index pour les clés étrangères : il faut les créer soi-même. Il propose aussi d'autres types d'index (GIN, GiST, BRIN) et les index partiels (`WHERE …`), absents de MySQL.

## À retenir

- Un index est une structure triée (B-tree) qui évite de parcourir toute la table.
- InnoDB range les lignes selon la clé primaire ; les index secondaires contiennent la clé primaire.
- Clés primaires, contraintes `UNIQUE` et clés étrangères créent des index automatiquement.
- Index composé : règle du **préfixe gauche** ; égalités d'abord, intervalles et tri ensuite.
- Chaque index ralentit les écritures : n'indexez que ce qui est souvent recherché.

## Exercices

### Exercice 1 — Choisir des index

Le site exécute très souvent : 1) les commandes d'un client triées de la plus récente à la plus ancienne ; 2) les livres d'un genre dont le stock est positif. Proposez des index.

```solution-sql
-- 1) client_id par égalité, puis date pour le tri
CREATE INDEX idx_commandes_client_date ON commandes (client_id, date_commande);
-- Il commence par client_id : il peut aussi servir à la clé étrangère.

-- 2) genre par égalité, stock par intervalle
CREATE INDEX idx_livres_genre_stock ON livres (genre, stock);
```

### Exercice 2 — Préfixe gauche

Avec l'index `(nom, prenom, ville)` sur `clients`, quelles conditions en profitent ? a) `nom = 'Rossi'` ; b) `prenom = 'Sofia'` ; c) `nom = 'Rossi' AND prenom = 'Sofia'` ; d) `ville = 'Paris' AND nom = 'Rossi'`.

```solution-text
a) Oui : nom est la première colonne.
b) Non (ou très mal) : prenom seul n'est pas un préfixe gauche de l'index.
c) Oui : nom puis prenom, les deux premières colonnes.
d) Oui pour nom : l'ordre d'écriture dans le WHERE n'a pas d'importance ; MySQL utilise
   nom = 'Rossi' via l'index, puis filtre la ville (qui n'est pas contiguë, puisque prenom manque).
```

### Exercice 3 — Index superflus

Une table possède les index `(email)`, `(email, ville)` et `(ville)`. Lequel peut probablement être supprimé, et pourquoi pas les autres ?

```solution-text
(email) est le préfixe gauche de (email, ville) : les requêtes sur email peuvent utiliser ce dernier.
On peut donc le supprimer — sauf s'il est UNIQUE, car il garantit alors l'unicité des emails.
(ville) est utile seul : ville n'est pas un préfixe gauche de (email, ville).
Avant de supprimer, rendez l'index INVISIBLE pour vérifier qu'aucune requête ne ralentit.
```
"""

M4_L2 = r"""
## Demander son plan à MySQL

Avant d'exécuter une requête, l'**optimiseur** de MySQL choisit un **plan d'exécution** : dans quel ordre lire les tables, avec quels index. `EXPLAIN` affiche ce plan **sans exécuter** la requête :

```sql
EXPLAIN SELECT id, date_commande FROM commandes WHERE client_id = 2;
```

Résultat obtenu sur la librairie (MySQL 8.0) :

```text
+----+-------------+-----------+------------+------+---------------------+---------------------+---------+-------+------+----------+-------+
| id | select_type | table     | partitions | type | possible_keys       | key                 | key_len | ref   | rows | filtered | Extra |
+----+-------------+-----------+------------+------+---------------------+---------------------+---------+-------+------+----------+-------+
|  1 | SIMPLE      | commandes | NULL       | ref  | fk_commandes_client | fk_commandes_client | 4       | const |    2 |   100.00 | NULL  |
+----+-------------+-----------+------------+------+---------------------+---------------------+---------+-------+------+----------+-------+
```

Lecture : MySQL lit la table `commandes` en utilisant l'index `fk_commandes_client` (accès `ref`) et estime qu'il examinera environ 2 lignes.

> Sur une table de quelques lignes, l'optimiseur préfère parfois tout lire : c'est plus rapide que de passer par un index. Les plans prennent leur sens sur des volumes réalistes, et les nombres de `rows` sont des **estimations** qui varient d'un serveur à l'autre.

## Les colonnes à regarder

| Colonne | Ce qu'elle indique |
|---|---|
| `table` | la table lue à cette étape (une ligne par table dans une jointure) |
| `type` | la méthode d'accès : **la colonne la plus importante** |
| `possible_keys` | les index envisagés |
| `key` | l'index réellement choisi (`NULL` : aucun) |
| `rows` | le nombre estimé de lignes examinées |
| `filtered` | le pourcentage estimé de ces lignes qui passe les conditions |
| `Extra` | des informations complémentaires |

Les valeurs de `type`, de la meilleure à la pire :

| type | Signification |
|---|---|
| `const` | au plus une ligne, trouvée par la clé primaire ou un index unique (`WHERE id = 3`) |
| `eq_ref` | dans une jointure, une seule ligne par ligne précédente, par clé primaire ou unique |
| `ref` | plusieurs lignes possibles pour une valeur d'index (`WHERE client_id = 2`) |
| `range` | un intervalle d'index (`BETWEEN`, `<`, `IN`, `LIKE 'abc%'`) |
| `index` | parcours de **tout** l'index |
| `ALL` | parcours de **toute** la table : à surveiller sur les grosses tables |

Et les mentions fréquentes de `Extra` :

- `Using index` : la réponse est entièrement dans l'index (**index couvrant**), sans lire la table : excellent ;
- `Using where` : un filtre est appliqué aux lignes lues ;
- `Using filesort` : un tri supplémentaire est nécessaire (aucun index ne fournit l'ordre voulu) ;
- `Using temporary` : une table temporaire est créée (souvent pour un `GROUP BY` ou un `DISTINCT`).

## Plan en arbre et mesure réelle

Deux variantes plus récentes donnent davantage de détails :

```sql
EXPLAIN FORMAT=TREE
SELECT c.prenom, co.id
FROM clients c JOIN commandes co ON co.client_id = c.id
WHERE c.ville = 'Paris';

EXPLAIN ANALYZE
SELECT c.prenom, co.id
FROM clients c JOIN commandes co ON co.client_id = c.id
WHERE c.ville = 'Paris';
```

- `FORMAT=TREE` présente le plan sous forme d'arbre, en partant des opérations les plus internes ;
- `EXPLAIN ANALYZE` (MySQL 8.0.18 et suivants) **exécute réellement** la requête et affiche, pour chaque étape, le temps mesuré et le nombre de lignes réel à côté de l'estimation. Attention : avec une requête de modification, elle serait réellement exécutée.

> **Différence avec PostgreSQL.** PostgreSQL offre `EXPLAIN` et `EXPLAIN ANALYZE` avec un plan en arbre (Seq Scan, Index Scan…), mais pas de tableau `type` / `key` / `Extra`. La démarche reste identique : repérer les parcours complets sur de grosses tables et les estimations très éloignées de la réalité.

## Les conditions qui empêchent l'usage d'un index

Un index sur `date_commande` existe (créé à la leçon précédente). Comparez :

```sql
-- L'index ne permet pas d'aller directement aux bonnes lignes : la fonction est appliquée à la colonne
SELECT id FROM commandes WHERE YEAR(date_commande) = 2026;

-- L'index permet un accès direct à l'intervalle : la colonne est laissée telle quelle (accès range)
SELECT id FROM commandes
WHERE date_commande >= '2026-01-01' AND date_commande < '2027-01-01';
```

L'index contient les valeurs de `date_commande`, pas celles de `YEAR(date_commande)` : au mieux, MySQL parcourt l'index en entier pour calculer `YEAR` sur chaque valeur (`type = index`), au pire la table entière. Sur notre petite table, l'optimiseur choisit d'ailleurs un parcours d'index (`index`) pour les deux requêtes ; sur un volume réaliste, la seconde obtient un accès `range`. Règle générale : **laissez la colonne seule d'un côté de la comparaison**. Une condition qui peut utiliser un index est dite *sargable*.

Autres pièges classiques :

| Condition | Problème | Réécriture |
|---|---|---|
| `WHERE prix * 1.2 > 30` | calcul sur la colonne | `WHERE prix > 30 / 1.2` |
| `WHERE titre LIKE '%Prince'` | joker au début : pas de préfixe | recherche plein texte (`FULLTEXT`) si c'est un besoin réel |
| `WHERE code_postal = 75001` sur un `VARCHAR` | conversion implicite de chaque valeur | `WHERE code_postal = '75001'` |
| `WHERE email = ? OR ville = ?` | deux colonnes différentes | souvent deux requêtes réunies par `UNION` |

Si vous avez vraiment besoin de filtrer sur une expression, MySQL 8.0.13 et suivants acceptent les **index fonctionnels** : `CREATE INDEX idx_annee ON commandes ((YEAR(date_commande)));` (notez la double parenthèse).

## Autres bonnes habitudes

- **Ne sélectionnez que les colonnes utiles.** `SELECT *` lit et transfère tout ; il empêche aussi l'index couvrant.
- **Paginez par clé sur les grosses tables.** `LIMIT 100000, 20` doit lire puis jeter 100 000 lignes. Si l'on retient le dernier identifiant affiché, `WHERE id > 100020 ORDER BY id LIMIT 20` va directement au bon endroit (pagination *keyset*).
- **Mettez à jour les statistiques** après de gros changements de données : `ANALYZE TABLE commandes;`. L'optimiseur s'appuie sur elles pour estimer `rows`.
- **Trouvez les requêtes lentes** grâce au journal des requêtes lentes (*slow query log*) : variables `slow_query_log` et `long_query_time` (en secondes).

## La démarche d'optimisation

1. Repérer une requête lente (journal, plainte d'un utilisateur, outil de supervision).
2. Lancer `EXPLAIN` : `type = ALL` sur une grosse table ? `key = NULL` ? `Using filesort` ?
3. Réécrire la condition (sargable) ou créer l'index adapté, en respectant le préfixe gauche.
4. Relancer `EXPLAIN` (ou `EXPLAIN ANALYZE`) et mesurer.
5. Vérifier que l'index ajouté ne pénalise pas trop les écritures.

## À retenir

- `EXPLAIN` affiche le plan sans exécuter ; `EXPLAIN ANALYZE` exécute et mesure.
- Regardez d'abord `type` (`const` > `eq_ref` > `ref` > `range` > `index` > `ALL`), `key` et `rows`.
- `Using index` est une bonne nouvelle ; `Using filesort` et `Using temporary` méritent un examen.
- Une fonction ou un calcul sur une colonne, un `LIKE '%…'` ou une conversion implicite empêchent l'usage de l'index.
- Pour les grosses tables : colonnes utiles seulement, pagination par clé, statistiques à jour.

## Exercices

### Exercice 1 — Réécrire pour l'index

Réécrivez ces conditions pour qu'un index sur la colonne puisse servir : a) `WHERE DATE(date_commande) = '2026-10-01'` ; b) `WHERE prix + 5 < 20` ; c) `WHERE LEFT(nom, 2) = 'Ro'`.

```solution-sql
-- a) toute la journée du 1er octobre
WHERE date_commande >= '2026-10-01' AND date_commande < '2026-10-02'
-- b) on isole la colonne
WHERE prix < 15
-- c) un préfixe s'écrit avec LIKE, sans joker au début
WHERE nom LIKE 'Ro%'
```

### Exercice 2 — Lire un plan

`EXPLAIN` sur une requête de jointure affiche, pour la table `lignes_commande`, `type = ALL`, `key = NULL`, `rows = 2400000`. Que concluez-vous et que faites-vous ?

```solution-text
MySQL parcourt les 2,4 millions de lignes de lignes_commande sans index : c'est probablement la
cause de la lenteur. Il faut regarder la condition de jointure (par exemple ON lc.livre_id = l.id)
et vérifier qu'un index commence par cette colonne. Avec une clé étrangère sur livre_id, InnoDB
en a créé un : si key reste NULL, cherchez un type différent entre les deux colonnes (conversion
implicite) ou une fonction appliquée à la colonne. Puis relancez EXPLAIN pour contrôler.
```

### Exercice 3 — Index couvrant

Quel index permettrait d'obtenir `Using index` pour `SELECT prix FROM livres WHERE genre = 'Roman' ORDER BY prix;` ?

```solution-sql
CREATE INDEX idx_livres_genre_prix ON livres (genre, prix);
-- genre sert au filtre, prix est déjà trié dans chaque genre (pas de filesort)
-- et la seule colonne demandée (prix) est dans l'index : la table n'est pas lue.
```
"""

M4_L3 = r"""
## Les vues : enregistrer une requête

Une **vue** est une requête enregistrée sous un nom, que l'on interroge comme une table. Elle ne stocke pas de données : chaque lecture réexécute la requête.

```sql
CREATE VIEW v_ventes AS
SELECT co.id AS commande_id,
       co.date_commande,
       co.statut,
       c.id AS client_id,
       CONCAT(c.prenom, ' ', c.nom) AS client,
       l.titre,
       lc.quantite,
       lc.quantite * lc.prix_unitaire AS montant
FROM commandes co
JOIN clients c          ON c.id = co.client_id
JOIN lignes_commande lc ON lc.commande_id = co.id
JOIN livres l           ON l.id = lc.livre_id;
```

Les requêtes d'analyse deviennent bien plus simples :

```sql
SELECT client, SUM(montant) AS total
FROM v_ventes
WHERE statut <> 'annulee'
GROUP BY client_id, client
ORDER BY total DESC;
```

```text
+--------------+-------+
| client       | total |
+--------------+-------+
| Amina Benali | 94.70 |
| Emma Dubois  | 63.90 |
| Lucas Martin | 57.85 |
| Sofia Rossi  | 23.10 |
+--------------+-------+
```

Les vues servent à :

- **simplifier** : une jointure complexe écrite une fois ;
- **sécuriser** : donner accès à une vue qui ne montre pas les emails, sans accès à la table (module 5) ;
- **stabiliser** : l'application lit la vue, même si les tables évoluent.

Pour modifier une vue : `CREATE OR REPLACE VIEW v_ventes AS …` ; pour la supprimer : `DROP VIEW v_ventes;`. Une vue simple (une table, sans agrégation) peut même recevoir des `UPDATE` ; `WITH CHECK OPTION` refuse alors les modifications qui feraient sortir la ligne de la vue.

> **Différence avec PostgreSQL.** PostgreSQL propose aussi des **vues matérialisées** (`CREATE MATERIALIZED VIEW`), qui stockent le résultat et se rafraîchissent à la demande. MySQL n'en a pas : on les remplace par une table remplie régulièrement.

## Les procédures stockées

Une **procédure stockée** est un programme enregistré **dans le serveur** : une suite d'instructions SQL, avec variables, conditions et gestion d'erreurs, que l'on exécute avec `CALL`.

Le corps d'une procédure contient des points-virgules. Pour que le client `mysql` n'envoie pas la définition au premier `;`, on change temporairement le **délimiteur** de fin d'instruction avec `DELIMITER` (une commande du client, comprise aussi par Workbench) :

```sql
DELIMITER //

CREATE PROCEDURE commandes_client(IN p_client_id INT UNSIGNED)
BEGIN
  SELECT co.id, co.date_commande, co.statut,
         SUM(lc.quantite * lc.prix_unitaire) AS montant
  FROM commandes co
  JOIN lignes_commande lc ON lc.commande_id = co.id
  WHERE co.client_id = p_client_id
  GROUP BY co.id, co.date_commande, co.statut
  ORDER BY co.date_commande;
END //

DELIMITER ;

CALL commandes_client(1);
```

```text
+----+---------------------+----------+---------+
| id | date_commande       | statut   | montant |
+----+---------------------+----------+---------+
|  1 | 2026-09-02 10:15:00 | expediee |   42.90 |
|  3 | 2026-09-20 09:05:00 | payee    |   51.80 |
+----+---------------------+----------+---------+
```

Le préfixe `p_` distingue les paramètres des colonnes : sans lui, un paramètre nommé `client_id` serait confondu avec la colonne.

## Paramètres, variables, conditions et erreurs

Une procédure plus complète : annuler une commande, remettre les livres en stock et renvoyer le nombre d'articles restitués dans un paramètre de sortie (`OUT`).

```sql
DELIMITER //

CREATE PROCEDURE annuler_commande(IN p_commande_id INT UNSIGNED, OUT p_articles INT)
BEGIN
  DECLARE v_statut VARCHAR(20);
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    RESIGNAL;
  END;

  START TRANSACTION;

  SELECT statut INTO v_statut FROM commandes WHERE id = p_commande_id FOR UPDATE;

  IF v_statut IS NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Commande introuvable';
  ELSEIF v_statut IN ('expediee', 'annulee') THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Cette commande ne peut plus être annulée';
  END IF;

  UPDATE livres l
  JOIN lignes_commande lc ON lc.livre_id = l.id
  SET l.stock = l.stock + lc.quantite
  WHERE lc.commande_id = p_commande_id;

  SELECT COALESCE(SUM(quantite), 0) INTO p_articles
  FROM lignes_commande WHERE commande_id = p_commande_id;

  UPDATE commandes SET statut = 'annulee' WHERE id = p_commande_id;

  COMMIT;
END //

DELIMITER ;
```

Décortiquons :

- `DECLARE` crée une variable locale ; les déclarations se placent **au début** du bloc `BEGIN … END` ;
- `SELECT … INTO` range un résultat dans une variable ;
- `IF … THEN … ELSEIF … END IF` : les conditions ;
- `SIGNAL SQLSTATE '45000'` lève une **erreur personnalisée** (code 45000 : « exception définie par l'utilisateur ») avec un message clair ;
- le **gestionnaire** `EXIT HANDLER FOR SQLEXCEPTION` intercepte toute erreur : il annule la transaction puis relance l'erreur (`RESIGNAL`) pour que l'appelant la reçoive. Ainsi, jamais de stock modifié sans commande annulée.

Appel, avec une **variable de session** pour récupérer le paramètre de sortie :

```sql
CALL annuler_commande(7, @nb);
SELECT @nb;          -- 3 : les trois Astérix de la commande 7 retournent en stock
CALL annuler_commande(1, @nb);
-- ERROR 1644 (45000): Cette commande ne peut plus être annulée
```

Cet appel modifie vraiment la base : la commande 7 est désormais annulée.

## Les fonctions stockées

Une **fonction** renvoie une seule valeur et s'utilise dans une requête :

```sql
DELIMITER //

CREATE FUNCTION montant_commande(p_commande_id INT UNSIGNED)
RETURNS DECIMAL(10, 2)
READS SQL DATA
BEGIN
  DECLARE v_total DECIMAL(10, 2);
  SELECT COALESCE(SUM(quantite * prix_unitaire), 0) INTO v_total
  FROM lignes_commande WHERE commande_id = p_commande_id;
  RETURN v_total;
END //

DELIMITER ;

SELECT id, montant_commande(id) AS montant FROM commandes WHERE client_id = 1 ORDER BY id;
-- 1 | 42.90 et 3 | 51.80
```

La caractéristique `READS SQL DATA` (ou `DETERMINISTIC`, `NO SQL`) est **exigée** lorsque la journalisation binaire est active, ce qui est le cas par défaut dans MySQL 8 : sans elle, la création échoue avec l'erreur 1418.

## Les déclencheurs (triggers)

Un **déclencheur** s'exécute automatiquement avant ou après un `INSERT`, `UPDATE` ou `DELETE`, **pour chaque ligne**. `NEW` désigne la nouvelle ligne, `OLD` l'ancienne. Diminuer le stock à chaque ligne de commande ajoutée :

```sql
CREATE TRIGGER trg_lignes_stock
AFTER INSERT ON lignes_commande
FOR EACH ROW
  UPDATE livres SET stock = stock - NEW.quantite WHERE id = NEW.livre_id;
```

Comme `stock` est `UNSIGNED`, commander plus que le stock disponible provoque une erreur « valeur hors limites » (erreur 1690) : l'insertion de la ligne échoue avec le déclencheur.

Une limite à connaître : un déclencheur ne peut pas modifier une table que l'instruction déclenchante lit déjà (erreur 1442). Avec `trg_lignes_stock`, `INSERT INTO lignes_commande … SELECT … FROM livres` (la forme utilisée au module 3) échoue donc : lisez d'abord le prix, puis insérez la ligne avec `VALUES`. Utilisez les déclencheurs avec parcimonie : leur logique est invisible dans le code de l'application.

> **Différence avec PostgreSQL.** PostgreSQL écrit ses fonctions dans le langage PL/pgSQL, avec un corps entre `$$` (pas de `DELIMITER`) ; ses procédures (`CREATE PROCEDURE`, `CALL`) existent depuis la version 11. Un déclencheur PostgreSQL appelle une **fonction** de déclencheur créée au préalable, et peut s'exécuter une fois par instruction (`FOR EACH STATEMENT`), ce que MySQL ne sait pas faire.

## À retenir

- Une **vue** est une requête nommée ; elle simplifie et sécurise l'accès aux données.
- `DELIMITER //` est nécessaire dans le client pour définir procédures, fonctions et déclencheurs à plusieurs instructions.
- Procédure : `CALL`, paramètres `IN` / `OUT`, `DECLARE`, `IF`, `SIGNAL SQLSTATE '45000'`.
- Un `EXIT HANDLER` avec `ROLLBACK` et `RESIGNAL` garantit le tout ou rien.
- Fonction : `RETURNS` et une caractéristique (`READS SQL DATA`…) ; déclencheur : `NEW` / `OLD`, pour chaque ligne.

## Exercices

### Exercice 1 — Vue du catalogue

Créez une vue `v_catalogue` qui montre le titre, l'auteur, le prix et une colonne `disponibilite` valant « En stock », « Dernier exemplaire » ou « Épuisé ».

```solution-sql
CREATE OR REPLACE VIEW v_catalogue AS
SELECT titre, auteur, prix,
       CASE
         WHEN stock = 0 THEN 'Épuisé'
         WHEN stock = 1 THEN 'Dernier exemplaire'
         ELSE 'En stock'
       END AS disponibilite
FROM livres;

SELECT * FROM v_catalogue WHERE disponibilite = 'Épuisé';   -- Germinal
```

### Exercice 2 — Procédure de réassort

Écrivez une procédure `reassort(p_livre_id, p_quantite)` qui ajoute la quantité au stock, refuse une quantité nulle et signale un livre inexistant.

```solution-sql
DELIMITER //
CREATE PROCEDURE reassort(IN p_livre_id INT UNSIGNED, IN p_quantite SMALLINT UNSIGNED)
BEGIN
  IF p_quantite = 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La quantité doit être positive';
  END IF;

  UPDATE livres SET stock = stock + p_quantite WHERE id = p_livre_id;

  IF ROW_COUNT() = 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Livre introuvable';
  END IF;
END //
DELIMITER ;

CALL reassort(3, 10);   -- Germinal repasse à 10 exemplaires
-- ROW_COUNT() renvoie le nombre de lignes modifiées par l'instruction précédente.
```

### Exercice 3 — Vue ou procédure ?

Pour chaque besoin, choisissez entre vue, procédure, fonction ou déclencheur : a) afficher partout le prix TTC d'un montant HT ; b) offrir au service comptable une liste des ventes sans les emails ; c) enregistrer une réservation en vérifiant plusieurs règles dans une transaction ; d) remplir une table d'historique à chaque modification de prix.

```solution-text
a) Une fonction : elle renvoie une valeur utilisable dans n'importe quelle requête.
b) Une vue : une requête nommée, sur laquelle on donne des droits de lecture.
c) Une procédure : plusieurs instructions, des conditions, SIGNAL et une transaction.
d) Un déclencheur AFTER UPDATE ON livres, qui compare OLD.prix et NEW.prix.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Sécuriser, sauvegarder et connecter une application
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Les comptes MySQL

Jusqu'ici, vous avez tout fait avec `root`, qui a **tous les droits** sur **toutes les bases**. C'est acceptable sur votre poste d'apprentissage, jamais pour une application : une faille dans le site donnerait le contrôle complet du serveur.

Un compte MySQL est identifié par un **nom et un hôte** : `'utilisateur'@'hôte'`. L'hôte indique d'où la connexion est autorisée :

| Compte | Connexions acceptées |
|---|---|
| `'librairie_app'@'localhost'` | depuis la machine du serveur uniquement |
| `'compta'@'192.168.1.%'` | depuis le réseau local 192.168.1.x (`%` est un joker) |
| `'admin'@'%'` | depuis n'importe où : à éviter |

`'app'@'localhost'` et `'app'@'%'` sont deux comptes **différents**, avec leurs propres mots de passe et droits.

## Créer, modifier, supprimer un compte

```sql
CREATE USER 'librairie_app'@'localhost' IDENTIFIED BY 'remplacez-par-un-mot-de-passe-long';

ALTER USER 'librairie_app'@'localhost' IDENTIFIED BY 'un-autre-mot-de-passe-long';
ALTER USER 'librairie_app'@'localhost' ACCOUNT LOCK;     -- bloque le compte
ALTER USER 'librairie_app'@'localhost' ACCOUNT UNLOCK;
```

Pour supprimer un compte : `DROP USER 'nom'@'hôte';`.

Le mot de passe n'est jamais stocké en clair : MySQL n'en garde qu'une empreinte. Générez des mots de passe longs et aléatoires et conservez-les dans un gestionnaire de secrets, jamais dans le code source.

## Donner des droits avec GRANT

Un compte neuf ne peut presque rien faire. `GRANT` lui accorde des **privilèges** à un niveau précis. Depuis MySQL 8.0, `GRANT` ne crée plus de compte (erreur 1410) : chaque compte doit d'abord exister.

```sql
CREATE USER 'compta'@'192.168.1.%' IDENTIFIED BY 'mot-de-passe-long-pour-compta';
CREATE USER 'stagiaire'@'localhost' IDENTIFIED BY 'mot-de-passe-long-pour-stagiaire';

-- Toutes les tables de la base librairie
GRANT SELECT, INSERT, UPDATE, DELETE ON librairie.* TO 'librairie_app'@'localhost';

-- Une seule table, ou une seule vue
GRANT SELECT ON librairie.v_ventes TO 'compta'@'192.168.1.%';

-- Certaines colonnes seulement
GRANT SELECT (id, prenom, ville) ON librairie.clients TO 'stagiaire'@'localhost';

-- Une procédure stockée
GRANT EXECUTE ON PROCEDURE librairie.annuler_commande TO 'librairie_app'@'localhost';
```

| Niveau | Syntaxe |
|---|---|
| global (tout le serveur) | `ON *.*` |
| une base | `ON librairie.*` |
| une table ou une vue | `ON librairie.clients` |
| des colonnes | `GRANT SELECT (col1, col2) ON librairie.clients` |
| une routine | `ON PROCEDURE librairie.nom` ou `ON FUNCTION librairie.nom` |

Les privilèges courants : `SELECT`, `INSERT`, `UPDATE`, `DELETE` (données) ; `CREATE`, `ALTER`, `DROP`, `INDEX` (structure) ; `EXECUTE` (routines) ; `ALL PRIVILEGES` (tout, à réserver aux administrateurs).

Vérifier et retirer :

```sql
SHOW GRANTS FOR 'librairie_app'@'localhost';
REVOKE DELETE ON librairie.* FROM 'librairie_app'@'localhost';
```

Les changements faits avec `GRANT` et `REVOKE` s'appliquent sans `FLUSH PRIVILEGES` (cette commande n'est utile qu'après une modification directe des tables système, à proscrire). Une session déjà ouverte peut toutefois conserver certains droits de niveau base jusqu'à sa reconnexion.

## Le principe du moindre privilège

Chaque compte ne reçoit **que** les droits nécessaires à sa tâche :

| Compte | Droits | Pourquoi |
|---|---|---|
| application web | `SELECT`, `INSERT`, `UPDATE` sur ses tables, `EXECUTE` sur ses procédures | jamais `DROP`, `ALTER` ou `GRANT` |
| tableau de bord | `SELECT` sur quelques vues | lecture seule, sans données personnelles |
| migrations | `CREATE`, `ALTER`, `INDEX`… sur la base | utilisé seulement lors des mises en production |
| sauvegarde | lecture et verrouillage (voir plus bas) | aucune écriture |

Avantage décisif : si l'application est compromise, l'attaquant ne peut ni supprimer les tables, ni lire les autres bases.

Une procédure s'exécute par défaut avec les droits de son **créateur** (`SQL SECURITY DEFINER`). On peut donc donner à l'application le seul droit `EXECUTE` sur une procédure qui modifie des tables, sans lui donner de droit direct sur ces tables : elle ne pourra les modifier **qu'à travers** les règles de la procédure.

## Les rôles

Un **rôle** est un ensemble nommé de privilèges, attribué à plusieurs comptes :

```sql
CREATE ROLE 'lecture_librairie';
GRANT SELECT ON librairie.* TO 'lecture_librairie';

CREATE USER 'nadia'@'localhost' IDENTIFIED BY 'mot-de-passe-de-nadia';
GRANT 'lecture_librairie' TO 'nadia'@'localhost';
SET DEFAULT ROLE ALL TO 'nadia'@'localhost';
```

Attention : un rôle attribué n'est **pas actif** par défaut à la connexion. `SET DEFAULT ROLE` l'active automatiquement ; sinon, l'utilisateur doit taper `SET ROLE 'lecture_librairie';`.

> **Différence avec PostgreSQL.** PostgreSQL ne distingue pas utilisateurs et rôles (un utilisateur est un rôle qui peut se connecter), et les règles d'accès par adresse se configurent dans le fichier `pg_hba.conf`, pas dans le nom du compte.

## Sauvegarder avec mysqldump

`mysqldump` produit un **fichier SQL** qui recrée les tables et réinsère les données. On le lance depuis le terminal :

```bash
mysqldump -u root -p --single-transaction --routines --events librairie > librairie_2026-12-01.sql
```

| Option | Rôle |
|---|---|
| `--single-transaction` | copie cohérente des tables InnoDB **sans bloquer** les écritures |
| `--routines` | inclut procédures et fonctions (absentes par défaut) |
| `--events` | inclut les événements planifiés (absents par défaut) |
| `--databases a b` | plusieurs bases ; ajoute aussi `CREATE DATABASE` et `USE` |
| `--no-data` | la structure seule, sans les données |

Les déclencheurs sont inclus par défaut. Pour gagner de la place, compressez au passage :

```bash
mysqldump -u root -p --single-transaction --routines librairie | gzip > librairie.sql.gz
```

## Restaurer

On restaure en exécutant le fichier avec le client `mysql`. Restaurez d'abord dans une **nouvelle base** pour contrôler le résultat :

```bash
mysql -u root -p -e "CREATE DATABASE librairie_test CHARACTER SET utf8mb4"
mysql -u root -p librairie_test < librairie_2026-12-01.sql
gunzip < librairie.sql.gz | mysql -u root -p librairie_test
```

Une sauvegarde **jamais testée** n'est pas une sauvegarde : planifiez des essais de restauration réguliers. Dans Workbench, les menus *Server > Data Export* et *Server > Data Import* offrent les mêmes fonctions de manière graphique.

## Automatiser sans exposer le mot de passe

Un script de sauvegarde ne peut pas taper le mot de passe. Ne l'écrivez pas dans la commande : créez un compte dédié et stockez ses identifiants avec `mysql_config_editor`, qui les range dans un fichier `.mylogin.cnf` **obscurci** (pas chiffré : protégez l'accès au compte système) :

```bash
mysql_config_editor set --login-path=sauvegarde --user=sauvegarde --password
mysqldump --login-path=sauvegarde --single-transaction --routines librairie > librairie.sql
```

Un compte de sauvegarde n'a besoin que de droits de lecture :

```sql
CREATE USER 'sauvegarde'@'localhost' IDENTIFIED BY 'mot-de-passe-de-sauvegarde';
GRANT SELECT, SHOW VIEW, TRIGGER, LOCK TABLES, EVENT ON librairie.* TO 'sauvegarde'@'localhost';
GRANT PROCESS, SHOW_ROUTINE ON *.* TO 'sauvegarde'@'localhost';
```

> **Piège vérifié.** Sans le privilège `SHOW_ROUTINE` (MySQL 8.0.20 et suivants), `mysqldump --routines` lancé par ce compte **n'exporte aucune procédure ni fonction, sans afficher la moindre erreur**. Contrôlez toujours le contenu d'une sauvegarde, par exemple avec `grep -c "CREATE DEFINER" librairie.sql`.

Enfin, appliquez la règle **3-2-1** : 3 copies, sur 2 supports différents, dont 1 hors du site. Pour pouvoir revenir à un instant précis entre deux sauvegardes, MySQL s'appuie sur les **journaux binaires** (*binary logs*), qui enregistrent chaque modification : c'est un sujet d'administration avancée.

> **Différence avec PostgreSQL.** Les équivalents sont `pg_dump` (sauvegarde d'une base), `pg_dumpall` (tout le serveur) et `pg_restore` (restauration d'une sauvegarde au format personnalisé) ; le fichier `.pgpass` joue le rôle de `.mylogin.cnf`.

## À retenir

- Un compte est `'nom'@'hôte'` ; évitez `'%'` et n'utilisez jamais `root` dans une application.
- `GRANT … ON base.objet TO compte` et `REVOKE` ; vérifiez avec `SHOW GRANTS`.
- Moindre privilège : chaque compte n'a que les droits de sa tâche ; les rôles regroupent des droits.
- `mysqldump --single-transaction --routines --events base > fichier.sql`, restauration avec `mysql base < fichier.sql`.
- Testez vos restaurations et ne mettez jamais de mot de passe dans une commande.

## Exercices

### Exercice 1 — Compte en lecture seule

Créez un compte `analyste` connecté depuis la machine du serveur, qui peut seulement lire la vue `v_ventes` de la librairie. Vérifiez ses droits.

```solution-sql
CREATE USER 'analyste'@'localhost' IDENTIFIED BY 'mot-de-passe-long-pour-analyste';
GRANT SELECT ON librairie.v_ventes TO 'analyste'@'localhost';
SHOW GRANTS FOR 'analyste'@'localhost';
-- SELECT * FROM librairie.clients refusera la lecture : seule la vue est autorisée.
```

### Exercice 2 — Retirer un droit dangereux

Le compte `librairie_app` a reçu `ALL PRIVILEGES ON librairie.*`. Ramenez-le aux seuls droits nécessaires à un site qui lit le catalogue et enregistre des commandes.

```solution-sql
REVOKE ALL PRIVILEGES ON librairie.* FROM 'librairie_app'@'localhost';
GRANT SELECT ON librairie.livres TO 'librairie_app'@'localhost';
GRANT SELECT, INSERT, UPDATE ON librairie.clients TO 'librairie_app'@'localhost';
GRANT SELECT, INSERT ON librairie.commandes TO 'librairie_app'@'localhost';
GRANT SELECT, INSERT ON librairie.lignes_commande TO 'librairie_app'@'localhost';
SHOW GRANTS FOR 'librairie_app'@'localhost';
```

### Exercice 3 — Plan de sauvegarde

Écrivez la commande qui sauvegarde la base `librairie` (avec ses procédures) dans un fichier compressé, puis celle qui la restaure dans une base `librairie_verif` pour contrôle.

```solution-bash
mysqldump --login-path=sauvegarde --single-transaction --routines --events librairie \
  | gzip > librairie_$(date +%F).sql.gz

mysql -u root -p -e "CREATE DATABASE librairie_verif CHARACTER SET utf8mb4"
gunzip < librairie_2026-12-01.sql.gz | mysql -u root -p librairie_verif
```
"""

M5_L2 = r"""
## Une application, un serveur, des requêtes

Un site web dynamique se connecte à MySQL grâce à un **connecteur** (on dit aussi *driver*) : PDO ou mysqli en PHP, `mysql-connector-python` ou PyMySQL en Python, `mysql2` en Node.js, JDBC en Java. Le principe est toujours le même :

1. ouvrir une connexion (hôte, port, base, utilisateur, mot de passe, jeu de caractères) ;
2. envoyer des requêtes, en transmettant les valeurs **séparément** du SQL ;
3. lire les résultats ;
4. gérer les erreurs et les transactions.

## Le danger : l'injection SQL

La pire façon d'écrire une requête est de **coller** la saisie d'un utilisateur dans le texte SQL. Un visiteur malveillant peut alors écrire du SQL à la place d'une valeur : c'est l'**injection SQL**, l'une des failles les plus exploitées du web.

La démonstration ci-dessous utilise SQLite, intégré à Python, pour être exécutable sans serveur ; le mécanisme est **exactement le même** avec MySQL.

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE clients (id INTEGER PRIMARY KEY, email TEXT, ville TEXT)")
conn.executemany(
    "INSERT INTO clients (email, ville) VALUES (?, ?)",
    [("amina@exemple.fr", "Paris"), ("lucas@exemple.fr", "Lyon"), ("sofia@exemple.fr", "Paris")],
)

saisie = "x' OR '1'='1"  # texte tapé par un visiteur malveillant dans le champ « ville »

# 1) DANGEREUX : la saisie est collée dans le texte de la requête
requete = "SELECT email FROM clients WHERE ville = '" + saisie + "'"
print(requete)
print("Concaténation :", conn.execute(requete).fetchall())

# 2) SÛR : la saisie est transmise à part, comme une simple valeur
sure = "SELECT email FROM clients WHERE ville = ?"
print("Paramètre     :", conn.execute(sure, (saisie,)).fetchall())
print("Paramètre     :", conn.execute(sure, ("Paris",)).fetchall())
```

```text
SELECT email FROM clients WHERE ville = 'x' OR '1'='1'
Concaténation : [('amina@exemple.fr',), ('lucas@exemple.fr',), ('sofia@exemple.fr',)]
Paramètre     : []
Paramètre     : [('amina@exemple.fr',), ('sofia@exemple.fr',)]
```

Avec la concaténation, l'apostrophe de la saisie **ferme la chaîne** et `OR '1'='1'` devient une condition toujours vraie : tous les emails fuient. Avec un paramètre, la saisie reste une simple valeur, cherchée telle quelle : aucune ville ne s'appelle `x' OR '1'='1`.

## Les requêtes préparées

Une **requête préparée** (*prepared statement*) est envoyée en deux temps :

1. le **modèle** de la requête, avec des marqueurs (`?` ou `:nom`) à la place des valeurs ; le serveur l'analyse ;
2. les **valeurs**, transmises séparément ; elles ne peuvent jamais être interprétées comme du SQL.

MySQL le permet même directement en SQL, ce qui aide à comprendre le mécanisme :

```sql
PREPARE livres_par_genre FROM 'SELECT titre, prix FROM livres WHERE genre = ? AND prix <= ?';
SET @genre = 'Roman', @max = 13;
EXECUTE livres_par_genre USING @genre, @max;   -- Les Misérables, Germinal
DEALLOCATE PREPARE livres_par_genre;
```

Les marqueurs remplacent **des valeurs**, jamais des noms de tables ou de colonnes ni des mots-clés. Pour un tri choisi par l'utilisateur, comparez sa saisie à une **liste blanche** de colonnes autorisées.

## PHP : se connecter avec PDO

PDO (*PHP Data Objects*) est l'interface standard de PHP pour les bases de données. Ce fichier `connexion.php` lit ses paramètres dans des **variables d'environnement** : aucun mot de passe n'est écrit dans le code.

```php
<?php
// connexion.php : ouvre une connexion PDO vers MySQL
$dsn = sprintf(
    'mysql:host=%s;port=%s;dbname=%s;charset=utf8mb4',
    getenv('DB_HOST') ?: '127.0.0.1',
    getenv('DB_PORT') ?: '3306',
    getenv('DB_NAME') ?: 'librairie'
);

try {
    $pdo = new PDO($dsn, getenv('DB_USER') ?: 'librairie_app', getenv('DB_PASSWORD') ?: '', [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES   => false,
    ]);
} catch (PDOException $e) {
    error_log('Connexion MySQL impossible : ' . $e->getMessage());
    exit("Service momentanément indisponible.\n");
}
```

- `charset=utf8mb4` aligne la connexion sur la base (module 2) ;
- `ERRMODE_EXCEPTION` transforme chaque erreur SQL en exception ;
- `EMULATE_PREPARES => false` demande de vraies requêtes préparées côté serveur ;
- en cas d'échec, le détail part dans le **journal** et le visiteur ne voit qu'un message neutre : un message d'erreur technique renseigne un attaquant.

## PHP : lire et écrire

```php
<?php
require __DIR__ . '/connexion.php';

$genre = $_GET['genre'] ?? 'Roman';
$prixMax = (float) ($_GET['prix_max'] ?? 20);

$stmt = $pdo->prepare(
    'SELECT titre, auteur, prix FROM livres WHERE genre = :genre AND prix <= :prix_max ORDER BY prix'
);
$stmt->execute(['genre' => $genre, 'prix_max' => $prixMax]);

foreach ($stmt->fetchAll() as $livre) {
    echo htmlspecialchars($livre['titre']) . ' — ' . $livre['prix'] . " €\n";
}
```

`htmlspecialchars` protège l'affichage HTML (contre l'injection de JavaScript) : c'est une autre protection, complémentaire de la requête préparée.

Pour plusieurs écritures liées, utilisez une **transaction** et `lastInsertId()` (l'équivalent de `LAST_INSERT_ID()`) :

```php
<?php
require __DIR__ . '/connexion.php';

$clientId = 6;
$panier = [2 => 1, 6 => 2];   // identifiant du livre => quantité

try {
    $pdo->beginTransaction();

    $pdo->prepare('INSERT INTO commandes (client_id) VALUES (?)')->execute([$clientId]);
    $commandeId = (int) $pdo->lastInsertId();

    $prix = $pdo->prepare('SELECT prix FROM livres WHERE id = ?');
    $ligne = $pdo->prepare(
        'INSERT INTO lignes_commande (commande_id, livre_id, quantite, prix_unitaire) VALUES (?, ?, ?, ?)'
    );
    foreach ($panier as $livreId => $quantite) {
        $prix->execute([$livreId]);
        $prixUnitaire = $prix->fetchColumn();
        if ($prixUnitaire === false) {
            throw new RuntimeException("Livre $livreId introuvable");
        }
        $ligne->execute([$commandeId, $livreId, $quantite, $prixUnitaire]);
    }

    $pdo->commit();
} catch (Throwable $e) {
    $pdo->rollBack();
    throw $e;
}
```

Si un livre n'existe pas, ou si le déclencheur du module 4 refuse un stock insuffisant, **rien** n'est enregistré.

## Python : mysql-connector-python

Le connecteur officiel s'installe avec `pip install mysql-connector-python`. Ses marqueurs s'écrivent `%s` (ce n'est **pas** un formatage de chaîne Python : les valeurs sont passées à part).

```python
import os

import mysql.connector

cnx = mysql.connector.connect(
    host=os.environ.get("DB_HOST", "127.0.0.1"),
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    database="librairie",
    charset="utf8mb4",
)
try:
    cur = cnx.cursor(prepared=True)
    cur.execute(
        "SELECT titre, prix FROM livres WHERE genre = %s AND prix <= %s ORDER BY prix",
        ("Roman", 20),
    )
    for titre, prix in cur:
        print(titre, prix)

    cur.execute("UPDATE livres SET stock = stock + %s WHERE id = %s", (5, 3))
    cnx.commit()   # le connecteur n'est pas en autocommit : sans commit, rien n'est enregistré
finally:
    cnx.close()
```

`cursor(prepared=True)` utilise de vraies requêtes préparées côté serveur ; avec un curseur ordinaire, le connecteur échappe lui-même les valeurs, ce qui protège aussi de l'injection. Dans les deux cas, **ne construisez jamais** la requête avec `f"…{saisie}…"` ou `+`.

## Les bonnes pratiques

- Un **compte dédié** par application, avec le moindre privilège (leçon précédente), jamais `root`.
- Les identifiants dans des **variables d'environnement** ou un gestionnaire de secrets, jamais dans le dépôt Git.
- `utf8mb4` dans la connexion.
- **Toujours** des requêtes paramétrées pour les valeurs ; une liste blanche pour les noms de colonnes.
- Des **transactions** pour les écritures liées.
- Les erreurs détaillées dans les journaux, un message neutre pour l'utilisateur.
- Un **pool de connexions** (réutilisation des connexions ouvertes) pour les applications très sollicitées : la plupart des frameworks le gèrent pour vous.

> **Différence avec PostgreSQL.** Le code applicatif change peu : PDO accepte les mêmes `?` et `:nom` avec le DSN `pgsql:…`. Les connecteurs natifs diffèrent : psycopg (Python) utilise `%s`, le protocole PostgreSQL et le module `pg` de Node.js utilisent `$1`, `$2`. Pour l'identifiant inséré, on utilise `RETURNING id` plutôt que `lastInsertId()`.

## À retenir

- Ne collez **jamais** une saisie dans le texte SQL : l'injection SQL permet de lire ou détruire des données.
- Une requête préparée envoie le modèle puis les valeurs, séparément ; les marqueurs remplacent des valeurs, pas des noms.
- PDO : DSN avec `charset=utf8mb4`, `ERRMODE_EXCEPTION`, `EMULATE_PREPARES => false`.
- Transactions côté application : `beginTransaction`, `commit`, `rollBack` ; identifiant avec `lastInsertId()`.
- Identifiants hors du code, compte à privilèges limités, erreurs détaillées dans les journaux seulement.

## Exercices

### Exercice 1 — Repérer la faille

Ce code PHP est-il sûr ? Corrigez-le.

```php
<?php
$email = $_POST['email'];
$client = $pdo->query("SELECT id, prenom FROM clients WHERE email = '$email'")->fetch();
```

```solution-php
<?php
// Non : la saisie est insérée dans le texte SQL (injection possible avec une apostrophe).
$stmt = $pdo->prepare('SELECT id, prenom FROM clients WHERE email = ?');
$stmt->execute([$_POST['email'] ?? '']);
$client = $stmt->fetch();
```

### Exercice 2 — Trier sans risque

L'utilisateur choisit le tri du catalogue (`titre`, `prix` ou `auteur`) via le paramètre `tri`. Pourquoi ne peut-on pas écrire `ORDER BY ?` ? Proposez une solution.

```solution-php
<?php
// Un marqueur remplace une valeur, pas un nom de colonne : ORDER BY ? trierait par une constante.
// On compare la saisie à une liste blanche, puis on insère le nom de colonne VÉRIFIÉ.
$colonnes = ['titre' => 'titre', 'prix' => 'prix', 'auteur' => 'auteur'];
$tri = $colonnes[$_GET['tri'] ?? ''] ?? 'titre';
$stmt = $pdo->query("SELECT titre, auteur, prix FROM livres ORDER BY $tri");
```

### Exercice 3 — En Python

Écrivez avec `mysql-connector-python` l'insertion d'un client dont les informations viennent d'un formulaire (variables `prenom`, `nom`, `email`), puis affichez son identifiant.

```solution-text
cur = cnx.cursor()
cur.execute(
    "INSERT INTO clients (prenom, nom, email, inscrit_le) VALUES (%s, %s, %s, CURDATE())",
    (prenom, nom, email),
)
cnx.commit()
print(cur.lastrowid)   # identifiant AUTO_INCREMENT généré (équivalent de LAST_INSERT_ID())
```
"""

M5_L3 = r"""
## Cahier des charges

Une petite agence loue des logements pour de courts séjours. Vous concevez la base de son futur site :

- des **clients** (prénom, nom, email unique) ;
- des **logements** (nom, ville, capacité, prix par nuit) ;
- des **réservations** : un client, un logement, une date d'arrivée et de départ, un nombre de personnes, un montant, un statut (confirmée ou annulée) ;
- règle essentielle : **un logement ne peut pas être réservé deux fois sur des nuits qui se chevauchent** ;
- l'application ne doit pouvoir créer une réservation **qu'en passant par cette règle**.

Le projet mobilise toute la formation. Essayez chaque étape avant d'ouvrir la correction.

## Étape 1 — La base et les tables

Créez la base `reservations` (utf8mb4) et ses trois tables InnoDB, avec des types adaptés, des contraintes nommées, des clés étrangères, et la règle « départ après arrivée ».

```solution-sql
CREATE DATABASE IF NOT EXISTS reservations CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE reservations;

CREATE TABLE clients (
  id      INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  prenom  VARCHAR(50)  NOT NULL,
  nom     VARCHAR(50)  NOT NULL,
  email   VARCHAR(255) NOT NULL,
  cree_le DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT uq_clients_email UNIQUE (email)
) ENGINE = InnoDB;

CREATE TABLE logements (
  id        INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  nom       VARCHAR(100) NOT NULL,
  ville     VARCHAR(80)  NOT NULL,
  capacite  TINYINT UNSIGNED NOT NULL,
  prix_nuit DECIMAL(7, 2) NOT NULL,
  CONSTRAINT ck_logements_capacite CHECK (capacite BETWEEN 1 AND 20),
  CONSTRAINT ck_logements_prix CHECK (prix_nuit > 0)
) ENGINE = InnoDB;

CREATE TABLE reservations (
  id           INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  client_id    INT UNSIGNED NOT NULL,
  logement_id  INT UNSIGNED NOT NULL,
  arrivee      DATE NOT NULL,
  depart       DATE NOT NULL,
  nb_personnes TINYINT UNSIGNED NOT NULL,
  montant      DECIMAL(9, 2) NOT NULL,
  statut       ENUM('confirmee', 'annulee') NOT NULL DEFAULT 'confirmee',
  cree_le      DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_reservations_dispo (logement_id, arrivee, depart),
  CONSTRAINT ck_reservations_dates CHECK (depart > arrivee),
  CONSTRAINT ck_reservations_personnes CHECK (nb_personnes >= 1),
  CONSTRAINT fk_reservations_client FOREIGN KEY (client_id) REFERENCES clients (id),
  CONSTRAINT fk_reservations_logement FOREIGN KEY (logement_id) REFERENCES logements (id)
) ENGINE = InnoDB;
-- idx_reservations_dispo commence par logement_id : InnoDB s'en sert pour la clé étrangère
-- (pas d'index supplémentaire) et pour la recherche de disponibilité (étape 3).
-- client_id reçoit automatiquement son index de clé étrangère.
```

## Étape 2 — Les données de référence

```sql
INSERT INTO clients (prenom, nom, email) VALUES
  ('Inès',   'Garnier',  'ines@exemple.fr'),
  ('Hugo',   'Lambert',  'hugo@exemple.fr'),
  ('Chloé',  'Fontaine', 'chloe@exemple.fr'),
  ('Nathan', 'Roux',     'nathan@exemple.fr');

INSERT INTO logements (nom, ville, capacite, prix_nuit) VALUES
  ('Studio Vieux-Port',     'Marseille', 2,  65.00),
  ('Appartement Bellecour', 'Lyon',      4,  95.00),
  ('Maison du Lac',         'Annecy',    6, 180.00),
  ('Chambre Montmartre',    'Paris',     2,  80.00);
```

## Étape 3 — La procédure de réservation

Deux séjours sur le même logement se **chevauchent** si chacun commence avant la fin de l'autre : `nouvelle_arrivee < depart_existant AND nouveau_depart > arrivee_existante`. Un départ le 21 et une arrivée le 21 ne se chevauchent pas : le logement est libéré le matin.

Écrivez la procédure `reserver` : contrôles (dates, logement existant, capacité, disponibilité), calcul du montant (nuits × prix), insertion, identifiant renvoyé en `OUT`. Elle doit résister à deux réservations simultanées du même logement.

```solution-sql
DELIMITER //

CREATE PROCEDURE reserver(
  IN  p_client_id      INT UNSIGNED,
  IN  p_logement_id    INT UNSIGNED,
  IN  p_arrivee        DATE,
  IN  p_depart         DATE,
  IN  p_nb_personnes   TINYINT UNSIGNED,
  OUT p_reservation_id INT UNSIGNED
)
BEGIN
  DECLARE v_prix     DECIMAL(7, 2);
  DECLARE v_capacite TINYINT UNSIGNED;
  DECLARE v_conflits INT;
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    RESIGNAL;
  END;

  IF p_depart <= p_arrivee THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Le départ doit être postérieur à l''arrivée';
  END IF;

  START TRANSACTION;

  -- Verrouille le logement : deux réservations simultanées du même logement passent l'une après l'autre
  SELECT prix_nuit, capacite INTO v_prix, v_capacite
  FROM logements WHERE id = p_logement_id FOR UPDATE;

  IF v_prix IS NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Logement inconnu';
  END IF;
  IF p_nb_personnes > v_capacite THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Capacité du logement dépassée';
  END IF;

  SELECT COUNT(*) INTO v_conflits
  FROM reservations
  WHERE logement_id = p_logement_id
    AND statut = 'confirmee'
    AND p_arrivee < depart
    AND p_depart > arrivee;

  IF v_conflits > 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Logement déjà réservé sur ces dates';
  END IF;

  INSERT INTO reservations (client_id, logement_id, arrivee, depart, nb_personnes, montant)
  VALUES (p_client_id, p_logement_id, p_arrivee, p_depart, p_nb_personnes,
          DATEDIFF(p_depart, p_arrivee) * v_prix);
  SET p_reservation_id = LAST_INSERT_ID();

  COMMIT;
END //

DELIMITER ;
```

Testez-la, y compris les cas d'erreur :

```sql
CALL reserver(1, 2, '2026-12-18', '2026-12-21', 2, @id);
CALL reserver(2, 3, '2026-12-24', '2026-12-28', 5, @id);
CALL reserver(3, 2, '2026-12-21', '2026-12-23', 3, @id);   -- accepté : arrivée le jour du départ
CALL reserver(4, 1, '2026-12-26', '2027-01-02', 2, @id);
CALL reserver(1, 4, '2027-01-09', '2027-01-11', 1, @id);
SELECT @id;                                                -- 5

CALL reserver(4, 2, '2026-12-20', '2026-12-22', 2, @id);
-- ERROR 1644 (45000): Logement déjà réservé sur ces dates
CALL reserver(2, 1, '2027-02-01', '2027-02-03', 3, @id);
-- ERROR 1644 (45000): Capacité du logement dépassée

UPDATE reservations SET statut = 'annulee' WHERE id = 5;   -- Inès annule son séjour parisien
```

## Étape 4 — Vue et indicateurs

Créez une vue `v_reservations` des réservations confirmées (client, logement, dates, nuits, montant), puis listez-les par date d'arrivée.

```solution-sql
CREATE VIEW v_reservations AS
SELECT r.id,
       CONCAT(c.prenom, ' ', c.nom) AS client,
       lo.nom AS logement,
       lo.ville,
       r.arrivee,
       r.depart,
       DATEDIFF(r.depart, r.arrivee) AS nuits,
       r.montant
FROM reservations r
JOIN clients c    ON c.id = r.client_id
JOIN logements lo ON lo.id = r.logement_id
WHERE r.statut = 'confirmee';

SELECT id, client, logement, arrivee, nuits, montant
FROM v_reservations
ORDER BY arrivee;
```

```text
+----+-----------------+-----------------------+------------+-------+---------+
| id | client          | logement              | arrivee    | nuits | montant |
+----+-----------------+-----------------------+------------+-------+---------+
|  1 | Inès Garnier    | Appartement Bellecour | 2026-12-18 |     3 |  285.00 |
|  3 | Chloé Fontaine  | Appartement Bellecour | 2026-12-21 |     2 |  190.00 |
|  2 | Hugo Lambert    | Maison du Lac         | 2026-12-24 |     4 |  720.00 |
|  4 | Nathan Roux     | Studio Vieux-Port     | 2026-12-26 |     7 |  455.00 |
+----+-----------------+-----------------------+------------+-------+---------+
```

Le chiffre d'affaires par logement, y compris ceux sans réservation :

```solution-sql
SELECT lo.nom,
       COUNT(r.id) AS reservations,
       COALESCE(SUM(r.montant), 0.00) AS chiffre_affaires
FROM logements lo
LEFT JOIN reservations r ON r.logement_id = lo.id AND r.statut = 'confirmee'
GROUP BY lo.id, lo.nom
ORDER BY chiffre_affaires DESC;
-- Maison du Lac 1 | 720.00 ; Appartement Bellecour 2 | 475.00 ;
-- Studio Vieux-Port 1 | 455.00 ; Chambre Montmartre 0 | 0.00
-- La condition sur le statut est dans le ON : dans le WHERE, elle éliminerait Chambre Montmartre.
```

Les logements libres du 20 au 27 décembre 2026 pour 2 personnes, la recherche que fera le site :

```solution-sql
SELECT lo.nom, lo.ville, lo.prix_nuit
FROM logements lo
WHERE lo.capacite >= 2
  AND NOT EXISTS (
    SELECT 1 FROM reservations r
    WHERE r.logement_id = lo.id
      AND r.statut = 'confirmee'
      AND '2026-12-20' < r.depart
      AND '2026-12-27' > r.arrivee
  )
ORDER BY lo.prix_nuit;
-- Chambre Montmartre (Paris, 80.00) : les trois autres ont une réservation sur la période.
-- EXPLAIN doit montrer l'usage de idx_reservations_dispo pour la sous-requête.
```

## Étape 5 — Le compte de l'application

Créez le compte `resa_app` : il lit les logements et la vue, gère les clients, et ne crée des réservations **que** par la procédure.

```solution-sql
CREATE USER 'resa_app'@'localhost' IDENTIFIED BY 'remplacez-par-un-mot-de-passe-long';
GRANT SELECT ON reservations.logements TO 'resa_app'@'localhost';
GRANT SELECT, INSERT, UPDATE ON reservations.clients TO 'resa_app'@'localhost';
GRANT SELECT ON reservations.v_reservations TO 'resa_app'@'localhost';
GRANT EXECUTE ON PROCEDURE reservations.reserver TO 'resa_app'@'localhost';
SHOW GRANTS FOR 'resa_app'@'localhost';
-- Aucun droit direct sur la table reservations : la procédure (SQL SECURITY DEFINER)
-- s'exécute avec les droits de son créateur, et impose ses contrôles.
```

## Étape 6 — Réserver depuis le site

Côté PHP, avec la connexion PDO de la leçon précédente (configurée pour la base `reservations` et le compte `resa_app`) :

```solution-php
<?php
require __DIR__ . '/connexion.php';

try {
    $stmt = $pdo->prepare('CALL reserver(?, ?, ?, ?, ?, @id)');
    $stmt->execute([$clientId, $logementId, $arrivee, $depart, $nbPersonnes]);
    $stmt->closeCursor();
    $reservationId = (int) $pdo->query('SELECT @id')->fetchColumn();
    echo "Réservation n° $reservationId confirmée.";
} catch (PDOException $e) {
    if (($e->errorInfo[1] ?? null) === 1644) {
        // Erreur métier levée par SIGNAL : le message est prévu pour l'utilisateur
        echo htmlspecialchars($e->errorInfo[2]);
    } else {
        error_log($e->getMessage());
        echo 'Réservation impossible pour le moment.';
    }
}
```

## Étape 7 — Sauvegarder

Sauvegardez la base avec sa procédure, compressée, puis vérifiez la restauration dans une base de contrôle.

```solution-bash
mysqldump -u root -p --single-transaction --routines reservations | gzip > reservations.sql.gz
mysql -u root -p -e "CREATE DATABASE reservations_verif CHARACTER SET utf8mb4"
gunzip < reservations.sql.gz | mysql -u root -p reservations_verif
mysql -u root -p reservations_verif -e "SELECT COUNT(*) FROM reservations"   # 5
```

## À retenir

- Un bon schéma porte les règles simples : types, `NOT NULL`, `UNIQUE`, `CHECK`, clés étrangères.
- Les règles qui touchent plusieurs lignes (chevauchement) se vérifient dans une transaction, avec un verrou `FOR UPDATE`.
- Une procédure + le seul droit `EXECUTE` forcent l'application à respecter ces règles.
- Un index pensé pour la requête principale (`logement_id, arrivee, depart`) sert aussi la clé étrangère.
- Vue pour la lecture, compte à privilèges limités, sauvegarde testée : la base est prête pour la production.

## Exercices

### Exercice 1 — Annuler par procédure

Le compte `resa_app` ne peut pas modifier `reservations`. Écrivez une procédure `annuler_reservation(p_id)` qui passe une réservation confirmée au statut « annulee » et signale une réservation introuvable ou déjà annulée, puis donnez le droit d'exécution à `resa_app`.

```solution-sql
DELIMITER //
CREATE PROCEDURE annuler_reservation(IN p_id INT UNSIGNED)
BEGIN
  UPDATE reservations SET statut = 'annulee' WHERE id = p_id AND statut = 'confirmee';
  IF ROW_COUNT() = 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Réservation introuvable ou déjà annulée';
  END IF;
END //
DELIMITER ;

GRANT EXECUTE ON PROCEDURE reservations.annuler_reservation TO 'resa_app'@'localhost';
```

### Exercice 2 — Fidélité

Affichez, pour chaque client ayant au moins une réservation confirmée, le nombre de nuits réservées et le montant total, du plus gros montant au plus petit.

```solution-sql
SELECT CONCAT(c.prenom, ' ', c.nom) AS client,
       SUM(DATEDIFF(r.depart, r.arrivee)) AS nuits,
       SUM(r.montant) AS total
FROM clients c
JOIN reservations r ON r.client_id = c.id
WHERE r.statut = 'confirmee'
GROUP BY c.id, c.prenom, c.nom
ORDER BY total DESC;
-- Hugo Lambert 4 | 720.00 ; Nathan Roux 7 | 455.00 ; Inès Garnier 3 | 285.00 ; Chloé Fontaine 2 | 190.00
```
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Quelle fonction renvoie l'identifiant AUTO_INCREMENT généré par la dernière insertion de votre connexion ?", None,
     ["MAX(id)", "LAST_INSERT_ID()", "CURRVAL()", "RETURNING id"], [1],
     "LAST_INSERT_ID() est propre à chaque connexion : elle reste juste même si d'autres clients insèrent en même temps. MAX(id) peut renvoyer l'identifiant d'un autre client, et MySQL ne connaît pas RETURNING."),
    ("single", "Que renvoie cette requête ?", "SELECT titre FROM livres ORDER BY prix DESC LIMIT 4, 2;",
     ["Les 4 livres les plus chers", "Les 5e et 6e livres les plus chers", "Les 2e à 4e livres", "Une erreur de syntaxe"], [1],
     "Dans la forme courte LIMIT d, n, le décalage vient en premier : on saute 4 lignes et on en garde 2, soit les 5e et 6e."),
    ("single", "Que vaut CONCAT('Livre : ', NULL) en MySQL ?", None,
     ["'Livre : '", "'Livre : NULL'", "NULL", "Une erreur"], [2],
     "CONCAT renvoie NULL dès qu'un argument est NULL. CONCAT_WS ignore les NULL, ou l'on peut écrire CONCAT('Livre : ', IFNULL(x, ''))."),
    ("multiple", "Quelles instructions peuvent être annulées par ROLLBACK dans une transaction InnoDB ?", None,
     ["INSERT", "UPDATE", "TRUNCATE TABLE", "DELETE"], [0, 1, 3],
     "INSERT, UPDATE et DELETE font partie de la transaction. TRUNCATE est une instruction de structure : elle valide implicitement la transaction et ne s'annule pas."),
    ("single", "Que fait cette instruction si le livre 4 a déjà une ligne dans vues_livres ?", "INSERT INTO vues_livres (livre_id, nb) VALUES (4, 1)\nON DUPLICATE KEY UPDATE nb = nb + 1;",
     ["Elle échoue avec l'erreur 1062", "Elle ajoute une seconde ligne pour le livre 4",
      "Elle incrémente nb de la ligne existante", "Elle remplace la ligne par (4, 1)"], [2],
     "En cas de conflit sur une clé primaire ou unique, MySQL exécute la partie UPDATE au lieu de lever l'erreur de doublon."),
    ("single", "Workbench refuse un UPDATE sans condition sur une clé avec l'erreur 1175. De quoi s'agit-il ?", None,
     ["D'une table corrompue", "Du mode Safe Updates, une protection contre les modifications massives accidentelles",
      "D'un manque de droits", "D'une clé étrangère violée"], [1],
     "sql_safe_updates, activé par défaut dans Workbench, refuse les UPDATE et DELETE dont le WHERE n'utilise pas de colonne indexée (et sans LIMIT)."),
    ("true_false", "Hors transaction explicite, MySQL valide chaque instruction immédiatement.", None,
     ["Vrai", "Faux"], [0],
     "C'est le mode autocommit, actif par défaut. Pour regrouper plusieurs instructions en un bloc tout ou rien, il faut START TRANSACTION … COMMIT."),
    ("single", "Comment MySQL trie-t-il une colonne ENUM('en_attente', 'payee', 'expediee', 'annulee') ?", None,
     ["Par ordre alphabétique", "Par ordre de déclaration des valeurs dans l'ENUM",
      "Par ordre d'insertion des lignes", "Il est impossible de trier un ENUM"], [1],
     "Un ENUM est trié selon la position de la valeur dans sa déclaration : en_attente, payee, expediee, annulee. CAST(statut AS CHAR) permet un tri alphabétique."),
    ("single", "Quel est l'équivalent MySQL de string_agg(titre, ', ') de PostgreSQL ?", None,
     ["GROUP_CONCAT(titre SEPARATOR ', ')", "CONCAT_WS(', ', titre)", "LISTAGG(titre, ', ')", "ARRAY_AGG(titre)"], [0],
     "GROUP_CONCAT assemble les valeurs d'un groupe en une chaîne, avec ORDER BY et SEPARATOR facultatifs. CONCAT_WS travaille sur une seule ligne ; LISTAGG est la syntaxe Oracle."),
    ("multiple", "Quelles affirmations sur les jointures en MySQL 8 sont exactes ?", None,
     ["FULL OUTER JOIN n'existe pas ; on l'émule avec LEFT JOIN, RIGHT JOIN et UNION",
      "Les fonctions de fenêtrage comme RANK() OVER (...) sont disponibles",
      "Un UPDATE peut contenir une jointure", "LEFT JOIN n'est pas supporté"], [0, 1, 2],
     "MySQL ne connaît pas FULL OUTER JOIN, mais offre fonctions de fenêtrage et CTE depuis la version 8.0, ainsi que UPDATE et DELETE avec jointure. LEFT JOIN est bien sûr supporté."),
]

QUIZ_M4 = [
    ("single", "Avec un index composé (genre, prix), quelle condition ne peut PAS l'utiliser efficacement ?", None,
     ["WHERE genre = 'Roman'", "WHERE genre = 'Roman' AND prix < 12", "WHERE prix < 12", "WHERE genre = 'Roman' ORDER BY prix"], [2],
     "Règle du préfixe gauche : l'index est trié d'abord par genre. Une condition sur prix seul ne correspond pas à un préfixe de l'index."),
    ("single", "Dans le résultat d'EXPLAIN, quelle valeur de la colonne type signale un parcours complet de la table ?", None,
     ["const", "ref", "range", "ALL"], [3],
     "ALL signifie que toutes les lignes sont lues. const, ref et range indiquent un accès par index, du plus au moins sélectif."),
    ("single", "Pourquoi WHERE YEAR(date_commande) = 2026 n'utilise-t-il pas l'index sur date_commande ?", None,
     ["YEAR n'existe pas en MySQL", "La fonction est appliquée à la colonne : l'index contient les dates, pas les années",
      "Les index ne fonctionnent pas sur les DATETIME", "Il faudrait écrire 2026 entre apostrophes"], [1],
     "L'index est trié sur les valeurs brutes de la colonne. La réécriture date_commande >= '2026-01-01' AND date_commande < '2027-01-01' permet un accès range."),
    ("true_false", "EXPLAIN ANALYZE exécute réellement la requête.", None,
     ["Vrai", "Faux"], [0],
     "Contrairement à EXPLAIN, EXPLAIN ANALYZE exécute la requête pour mesurer temps et nombres de lignes réels. Prudence avec les requêtes qui modifient des données."),
    ("multiple", "Quelles affirmations sur les index InnoDB sont exactes ?", None,
     ["Les lignes sont rangées selon la clé primaire (index clusterisé)",
      "Chaque index secondaire contient aussi la clé primaire de la ligne",
      "Une clé étrangère sans index provoque la création automatique d'un index",
      "Ajouter un index accélère toujours les INSERT"], [0, 1, 2],
     "InnoDB range les lignes par clé primaire, ses index secondaires pointent vers la clé primaire et il crée l'index nécessaire à une clé étrangère. Chaque index ralentit au contraire les écritures."),
    ("single", "Que signifie « Using index » dans la colonne Extra d'EXPLAIN ?", None,
     ["Aucun index n'est utilisé", "La réponse est obtenue entièrement depuis l'index, sans lire la table",
      "L'index doit être reconstruit", "Un tri supplémentaire est nécessaire"], [1],
     "C'est un index couvrant : toutes les colonnes nécessaires sont dans l'index. Using filesort, lui, signale un tri supplémentaire."),
    ("single", "Pourquoi utilise-t-on DELIMITER // avant de créer une procédure dans le client mysql ?", None,
     ["Pour activer les procédures sur le serveur", "Pour que les ; du corps de la procédure ne terminent pas l'instruction CREATE PROCEDURE",
      "Pour commenter le code", "Pour exécuter la procédure deux fois"], [1],
     "DELIMITER est une commande du client : elle change le symbole de fin d'instruction le temps d'envoyer la définition complète, qui contient elle-même des points-virgules."),
    ("single", "Que fait SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Stock insuffisant'; dans une procédure ?", None,
     ["Il affiche un avertissement et continue", "Il lève une erreur personnalisée qui interrompt la procédure",
      "Il envoie un email", "Il annule la dernière instruction seulement"], [1],
     "SIGNAL lève une erreur (code 1644 côté client) avec le message choisi. Combinée à un EXIT HANDLER qui fait ROLLBACK, elle garantit le tout ou rien."),
    ("true_false", "MySQL propose des vues matérialisées, comme PostgreSQL.", None,
     ["Vrai", "Faux"], [1],
     "Une vue MySQL réexécute sa requête à chaque lecture. Pour stocker un résultat précalculé, on utilise une table remplie régulièrement."),
    ("single", "Dans un déclencheur AFTER UPDATE ON livres, comment désigner l'ancien prix ?", None,
     ["OLD.prix", "NEW.prix", "PREVIOUS.prix", "livres.prix"], [0],
     "OLD désigne la ligne avant modification, NEW la ligne après. Dans un déclencheur d'insertion, seul NEW existe ; dans un déclencheur de suppression, seul OLD."),
]

QUIZ_M5 = [
    ("single", "Que désigne le compte 'app'@'localhost' ?", None,
     ["L'utilisateur app, connecté depuis n'importe quelle machine", "L'utilisateur app, connecté depuis la machine du serveur uniquement",
      "Tous les utilisateurs de la machine locale", "La base app"], [1],
     "Un compte MySQL est un couple nom + hôte. 'app'@'localhost' n'accepte que les connexions locales ; 'app'@'%' serait un compte distinct, ouvert à toutes les adresses."),
    ("single", "Quelle instruction donne à un compte le droit de lire toutes les tables de la base librairie ?", None,
     ["GRANT SELECT ON *.* TO 'lecteur'@'localhost';", "GRANT SELECT ON librairie.* TO 'lecteur'@'localhost';",
      "GRANT READ ON librairie TO 'lecteur'@'localhost';", "ALTER USER 'lecteur'@'localhost' SELECT librairie;"], [1],
     "librairie.* désigne toutes les tables de la base. *.* donnerait la lecture de tout le serveur, bien plus que nécessaire ; READ n'est pas un privilège MySQL."),
    ("multiple", "Quelles pratiques respectent le principe du moindre privilège ?", None,
     ["Utiliser root dans la configuration du site", "Donner à l'application seulement SELECT, INSERT, UPDATE sur ses tables",
      "Donner au tableau de bord un accès SELECT à quelques vues", "Accorder ALL PRIVILEGES ON *.* au compte de sauvegarde"], [1, 2],
     "Chaque compte ne reçoit que les droits de sa tâche. root ou ALL PRIVILEGES ON *.* donneraient le contrôle total du serveur en cas de compromission."),
    ("single", "Quelle option de mysqldump produit une copie cohérente des tables InnoDB sans bloquer les écritures ?", None,
     ["--no-data", "--routines", "--single-transaction", "--events"], [2],
     "--single-transaction lit toutes les tables dans un même instantané transactionnel. --routines et --events ajoutent procédures et événements ; --no-data exclut les données."),
    ("true_false", "Par défaut, mysqldump inclut les procédures stockées dans la sauvegarde.", None,
     ["Vrai", "Faux"], [1],
     "Les procédures et fonctions ne sont exportées qu'avec --routines (et les événements avec --events). Les déclencheurs, eux, sont inclus par défaut."),
    ("single", "Comment restaurer la sauvegarde librairie.sql dans la base existante librairie_test ?", None,
     ["mysqldump librairie_test < librairie.sql", "mysql -u root -p librairie_test < librairie.sql",
      "mysql -u root -p librairie_test > librairie.sql", "RESTORE DATABASE librairie_test FROM 'librairie.sql';"], [1],
     "La restauration exécute le fichier SQL avec le client mysql, en entrée (<). Le sens > écraserait le fichier ; RESTORE DATABASE n'existe pas en MySQL."),
    ("single", "Pourquoi cette requête PHP est-elle dangereuse ?", "$pdo->query(\"SELECT * FROM clients WHERE email = '$email'\");",
     ["Elle est trop lente", "La saisie est insérée dans le texte SQL : injection SQL possible",
      "query() n'existe pas en PDO", "Il manque un point-virgule dans la requête"], [1],
     "Une apostrophe dans $email permet d'ajouter du SQL à la requête. Il faut prepare() avec un marqueur, puis execute() avec la valeur."),
    ("single", "Que peut remplacer un marqueur ? dans une requête préparée ?", None,
     ["Un nom de table", "Un nom de colonne dans ORDER BY", "Une valeur, par exemple dans WHERE email = ?", "Un mot-clé comme ASC"], [2],
     "Les marqueurs ne remplacent que des valeurs. Pour un nom de colonne choisi par l'utilisateur, on compare sa saisie à une liste blanche."),
    ("multiple", "Quelles options sont recommandées pour une connexion PDO à MySQL ?", None,
     ["charset=utf8mb4 dans le DSN", "PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION",
      "Le mot de passe écrit en dur dans le fichier PHP versionné", "PDO::ATTR_EMULATE_PREPARES => false"], [0, 1, 3],
     "utf8mb4 aligne la connexion sur la base, les exceptions rendent les erreurs visibles et EMULATE_PREPARES à false utilise de vraies requêtes préparées. Les identifiants vont dans l'environnement, pas dans le code."),
    ("single", "Dans le mini-projet, pourquoi la procédure reserver verrouille-t-elle le logement avec SELECT … FOR UPDATE ?", None,
     ["Pour accélérer la requête", "Pour que deux réservations simultanées du même logement soient traitées l'une après l'autre",
      "Pour empêcher la lecture du logement par le site", "Parce que SELECT INTO l'exige"], [1],
     "Sans verrou, deux transactions pourraient vérifier la disponibilité en même temps, ne voir aucun conflit et insérer deux séjours qui se chevauchent. Le verrou les sérialise."),
]
