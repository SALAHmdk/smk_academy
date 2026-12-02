"""Modules 3 à 5 de « PostgreSQL » (importé par content/postgresql.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Requêtes avancées
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Nommer une étape de calcul : WITH

Une **expression de table commune** (*Common Table Expression*, CTE) est une requête nommée, définie avec `WITH` au début d'une instruction et utilisable ensuite comme une table. Elle remplace avantageusement les sous-requêtes imbriquées : chaque étape porte un nom et se lit de haut en bas.

```sql
WITH totaux AS (
  SELECT commande_id, sum(quantite * prix_unitaire) AS total
  FROM lignes_commande
  GROUP BY commande_id
)
SELECT c.id, cl.nom, t.total
FROM commandes c
JOIN clients cl ON cl.id = c.client_id
JOIN totaux t   ON t.commande_id = c.id
ORDER BY t.total DESC;
```

```text
 id |     nom      |  total
----+--------------+---------
  4 | Julie Caron  | 1499.00
  1 | Inès Garnier |  923.90
  3 | Inès Garnier |  128.80
  6 | Inès Garnier |   79.00
  5 | Marc Lemoine |   74.40
  2 | Marc Lemoine |   69.00
(6 rows)
```

La CTE `totaux` n'existe que pendant l'exécution de la requête : ce n'est ni une table ni une vue.

## Enchaîner plusieurs étapes

Plusieurs CTE se séparent par des virgules, et chacune peut utiliser les précédentes. Calculons le **panier moyen** de chaque client :

```sql
WITH totaux AS (
  SELECT commande_id, sum(quantite * prix_unitaire) AS total
  FROM lignes_commande
  GROUP BY commande_id
),
par_client AS (
  SELECT c.client_id, t.total
  FROM commandes c
  JOIN totaux t ON t.commande_id = c.id
)
SELECT cl.nom,
       count(*)               AS nb_commandes,
       round(avg(p.total), 2) AS panier_moyen
FROM par_client p
JOIN clients cl ON cl.id = p.client_id
GROUP BY cl.nom
ORDER BY panier_moyen DESC;
```

```text
     nom      | nb_commandes | panier_moyen
--------------+--------------+--------------
 Julie Caron  |            1 |      1499.00
 Inès Garnier |            3 |       377.23
 Marc Lemoine |            2 |        71.70
(3 rows)
```

Pourquoi une étape intermédiaire ? Parce qu'une jointure directe `commandes → lignes_commande` produirait une ligne **par article**, et `count(*)` compterait les articles au lieu des commandes (5 pour Inès au lieu de 3). Calculer d'abord un total par commande évite ce piège classique.

> `avg` sur un `numeric` renvoie un `numeric` avec beaucoup de décimales : `round(…, 2)` le ramène à deux. `round(x, 2)` n'existe pas pour `double precision` ; convertissez d'abord avec `x::numeric`.

## CTE et performances

Depuis PostgreSQL 12, une CTE non récursive, sans effet de bord et utilisée une seule fois est **intégrée** à la requête principale : le planificateur l'optimise comme une sous-requête. Vous pouvez forcer le comportement :

- `WITH t AS MATERIALIZED (…)` : la CTE est calculée une fois et stockée temporairement ;
- `WITH t AS NOT MATERIALIZED (…)` : elle est intégrée même si elle est utilisée plusieurs fois.

Dans la grande majorité des cas, laissez PostgreSQL décider et vérifiez avec `EXPLAIN` en cas de doute.

## Les CTE récursives

Notre table `categories` forme un **arbre** : chaque catégorie peut avoir un parent (`parent_id`). Combien de niveaux ? On ne le sait pas à l'avance, et une jointure par niveau ne suffit pas. `WITH RECURSIVE` résout ce problème :

```sql
WITH RECURSIVE arbre AS (
  -- 1. point de départ : les catégories racines
  SELECT id, nom, nom AS chemin, 1 AS niveau
  FROM categories
  WHERE parent_id IS NULL
  UNION ALL
  -- 2. étape récursive : les enfants des lignes déjà trouvées
  SELECT c.id, c.nom, a.chemin || ' > ' || c.nom, a.niveau + 1
  FROM categories c
  JOIN arbre a ON c.parent_id = a.id
)
SELECT id, chemin, niveau
FROM arbre
ORDER BY chemin;
```

```text
 id |                chemin                | niveau
----+--------------------------------------+--------
  1 | Informatique                         |      1
  3 | Informatique > Accessoires           |      2
  4 | Informatique > Accessoires > Souris  |      3
  2 | Informatique > Ordinateurs portables |      2
  5 | Maison                               |      1
  6 | Maison > Cuisine                     |      2
(6 rows)
```

Le fonctionnement :

1. la **partie initiale** (avant `UNION ALL`) est exécutée une fois ;
2. la **partie récursive** est exécutée sur les lignes produites à l'étape précédente, puis à nouveau sur les nouvelles lignes, et ainsi de suite ;
3. l'exécution s'arrête quand une étape ne produit plus aucune ligne.

Les types des colonnes doivent correspondre entre les deux parties : ici `chemin` est un `text` dans les deux cas.

> Une CTE récursive mal écrite peut tourner indéfiniment, par exemple si les données contiennent un cycle (A parent de B, B parent de A). Ajoutez une garde comme `WHERE a.niveau < 20`, ou utilisez `UNION` (qui élimine les doublons) au lieu de `UNION ALL`.

## Les CTE qui modifient des données

Spécificité PostgreSQL : une CTE peut contenir un `INSERT`, un `UPDATE` ou un `DELETE` avec `RETURNING`. La requête principale exploite les lignes renvoyées. Exemple : annuler les commandes en attente depuis plus de 30 jours et compter combien ont été annulées, en une seule instruction.

```sql
WITH annulees AS (
  UPDATE commandes
  SET statut = 'annulee'
  WHERE statut = 'en_attente'
    AND passee_le < now() - interval '30 days'
  RETURNING id, client_id
)
SELECT count(*) AS nb_annulees,
       count(DISTINCT client_id) AS clients_concernes
FROM annulees;
```

Autre usage classique, l'**archivage** : déplacer des lignes d'une table vers une autre de façon atomique.

```sql
CREATE TABLE commandes_archive (LIKE commandes);

WITH deplacees AS (
  DELETE FROM commandes
  WHERE statut = 'annulee'
  RETURNING *
)
INSERT INTO commandes_archive
SELECT * FROM deplacees;
```

Toute l'instruction est une seule transaction : soit les lignes sont à la fois supprimées et archivées, soit rien ne change. (Avec notre base, les lignes de commande d'une commande supprimée disparaissent par `ON DELETE CASCADE` : archivez-les aussi dans un vrai projet.)

## À retenir

- `WITH nom AS (…)` nomme une étape ; plusieurs CTE s'enchaînent avec des virgules.
- Calculez les totaux par commande **avant** de compter les commandes, pour ne pas compter les articles.
- Depuis PostgreSQL 12, les CTE simples sont intégrées et optimisées ; `MATERIALIZED` force le calcul séparé.
- `WITH RECURSIVE` : partie initiale `UNION ALL` partie récursive, jusqu'à ce qu'aucune ligne ne soit produite.
- Une CTE peut contenir `INSERT`, `UPDATE` ou `DELETE … RETURNING` : utile pour archiver de façon atomique.

## Exercices

### Exercice 1 — Meilleurs clients

Avec une CTE, affichez les clients dont le total dépensé (toutes commandes non annulées) dépasse 1 000 €.

```solution-sql
WITH depenses AS (
  SELECT c.client_id, sum(l.quantite * l.prix_unitaire) AS total
  FROM commandes c
  JOIN lignes_commande l ON l.commande_id = c.id
  WHERE c.statut <> 'annulee'
  GROUP BY c.client_id
)
SELECT cl.nom, d.total
FROM depenses d
JOIN clients cl ON cl.id = d.client_id
WHERE d.total > 1000
ORDER BY d.total DESC;
-- Julie Caron 1499.00, Inès Garnier 1131.70
```

### Exercice 2 — Produits d'une branche

Listez tous les produits rangés dans la catégorie « Informatique » **ou dans l'une de ses sous-catégories**, à n'importe quelle profondeur.

```solution-sql
WITH RECURSIVE branche AS (
  SELECT id FROM categories WHERE nom = 'Informatique'
  UNION ALL
  SELECT c.id
  FROM categories c
  JOIN branche b ON c.parent_id = b.id
)
SELECT p.nom
FROM produits p
WHERE p.categorie_id IN (SELECT id FROM branche)
ORDER BY p.id;
-- Portable Air 14, Portable Pro 16, Souris sans fil, Clavier mécanique
```

### Exercice 3 — Compter jusqu'à 5

Écrivez une CTE récursive qui produit les nombres de 1 à 5, puis indiquez la fonction PostgreSQL qui fait la même chose directement.

```solution-sql
WITH RECURSIVE n AS (
  SELECT 1 AS i
  UNION ALL
  SELECT i + 1 FROM n WHERE i < 5
)
SELECT i FROM n;
-- 1, 2, 3, 4, 5 ; la condition i < 5 arrête la récursion.

SELECT i FROM generate_series(1, 5) AS i;
```
"""

M3_L2 = r"""
## Calculer sur un groupe sans perdre les lignes

`GROUP BY` résume plusieurs lignes en une seule. Mais comment afficher **chaque** commande et, à côté, le total de son client ? Les **fonctions de fenêtrage** (*window functions*) répondent à ce besoin : elles calculent une valeur sur un ensemble de lignes liées à la ligne courante (la **fenêtre**), sans regrouper le résultat.

On les reconnaît à la clause `OVER` :

```sql
fonction(...) OVER (PARTITION BY ... ORDER BY ... cadre)
```

- `PARTITION BY` découpe les lignes en groupes indépendants (facultatif) ;
- `ORDER BY` ordonne les lignes à l'intérieur de chaque partition (facultatif) ;
- le **cadre** précise quelles lignes de la partition entrent dans le calcul (voir plus bas).

Dans les exemples de cette leçon, on part des totaux par commande. Pour ne pas répéter ce calcul, créez une **vue temporaire** (elle disparaît à la fin de votre session ; les vues sont détaillées dans la leçon suivante) :

```sql
CREATE TEMP VIEW totaux AS
SELECT c.id, c.client_id, c.passee_le,
       sum(l.quantite * l.prix_unitaire) AS total
FROM commandes c
JOIN lignes_commande l ON l.commande_id = c.id
GROUP BY c.id, c.client_id, c.passee_le;
```

## Une agrégation comme fenêtre

N'importe quelle fonction d'agrégation (`sum`, `avg`, `count`…) devient une fonction de fenêtrage avec `OVER`. Part de chaque commande dans le total de son client :

```sql
SELECT client_id, id, total,
       round(100.0 * total / sum(total) OVER (PARTITION BY client_id), 1) AS part_pct
FROM totaux
ORDER BY client_id, id;
```

```text
 client_id | id |  total  | part_pct
-----------+----+---------+----------
         1 |  1 |  923.90 |     81.6
         1 |  3 |  128.80 |     11.4
         1 |  6 |   79.00 |      7.0
         2 |  2 |   69.00 |     48.1
         2 |  5 |   74.40 |     51.9
         3 |  4 | 1499.00 |    100.0
(6 rows)
```

Les six commandes restent présentes ; `sum(total) OVER (PARTITION BY client_id)` vaut 1131.70 sur les trois lignes d'Inès, 143.40 sur celles de Marc. Avec `OVER ()` (fenêtre vide), la somme porterait sur toutes les lignes du résultat.

## Classer : row_number, rank, dense_rank

Ces trois fonctions numérotent les lignes selon l'ordre de la fenêtre. Elles diffèrent en cas d'**égalité** :

```sql
SELECT vendeur, ventes,
       row_number() OVER (ORDER BY ventes DESC, vendeur) AS rn,
       rank()       OVER (ORDER BY ventes DESC)          AS rk,
       dense_rank() OVER (ORDER BY ventes DESC)          AS drk
FROM (VALUES ('Alice', 120), ('Bruno', 95), ('Chloé', 120), ('David', 80))
     AS v (vendeur, ventes)
ORDER BY ventes DESC, vendeur;
```

```text
 vendeur | ventes | rn | rk | drk
---------+--------+----+----+-----
 Alice   |    120 |  1 |  1 |   1
 Chloé   |    120 |  2 |  1 |   1
 Bruno   |     95 |  3 |  3 |   2
 David   |     80 |  4 |  4 |   3
(4 rows)
```

| Fonction | Égalité | Après une égalité |
|---|---|---|
| `row_number()` | numéros différents | continue (1, 2, 3, 4) |
| `rank()` | même rang | saute des rangs (1, 1, 3) |
| `dense_rank()` | même rang | ne saute pas (1, 1, 2) |

> Avec `row_number()`, l'ordre entre deux ex aequo n'est pas garanti : ajoutez un critère de départage (ici `vendeur`) pour un résultat stable.

## Le « top N par groupe »

Question fréquente : le produit le plus cher de **chaque** catégorie. Une fonction de fenêtrage ne peut pas apparaître dans le `WHERE` (il est évalué avant elle) : on numérote dans une sous-requête ou une CTE, puis on filtre.

```sql
SELECT nom, categorie_id, prix
FROM (
  SELECT nom, categorie_id, prix,
         row_number() OVER (PARTITION BY categorie_id ORDER BY prix DESC) AS rn
  FROM produits
) t
WHERE rn = 1
ORDER BY categorie_id;
```

```text
        nom        | categorie_id |  prix
-------------------+--------------+---------
 Portable Pro 16   |            2 | 1499.00
 Clavier mécanique |            3 |   79.00
 Souris sans fil   |            4 |   24.90
 Bouilloire        |            6 |   39.90
(4 rows)
```

Remplacez `rn = 1` par `rn <= 3` pour obtenir les trois premiers de chaque catégorie.

## Cumuls et lignes voisines : lag et lead

Avec un `ORDER BY` dans la fenêtre, `sum` devient un **cumul**. `lag` lit la valeur de la ligne **précédente** de la partition, `lead` celle de la suivante :

```sql
SELECT client_id, id, total,
       sum(total) OVER (PARTITION BY client_id ORDER BY passee_le) AS cumul,
       lag(total) OVER (PARTITION BY client_id ORDER BY passee_le) AS precedente
FROM totaux
ORDER BY client_id, passee_le;
```

```text
 client_id | id |  total  |  cumul  | precedente
-----------+----+---------+---------+------------
         1 |  1 |  923.90 |  923.90 |       NULL
         1 |  3 |  128.80 | 1052.70 |     923.90
         1 |  6 |   79.00 | 1131.70 |     128.80
         2 |  2 |   69.00 |   69.00 |       NULL
         2 |  5 |   74.40 |  143.40 |      69.00
         3 |  4 | 1499.00 | 1499.00 |       NULL
(6 rows)
```

La première commande de chaque client n'a pas de précédente : `lag` renvoie `NULL` (ou la valeur par défaut donnée en troisième argument : `lag(total, 1, 0)`). `total - lag(total) OVER (…)` donne l'évolution d'une commande à l'autre.

## Le cadre de la fenêtre

Quand la fenêtre a un `ORDER BY`, le cadre par défaut est `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` : du début de la partition jusqu'à la ligne courante **et ses ex aequo** (les lignes de même valeur de tri). C'est ce qui produit le cumul ci-dessus. On peut le préciser :

```sql
-- Moyenne mobile sur la commande courante et les deux précédentes du client
avg(total) OVER (
  PARTITION BY client_id
  ORDER BY passee_le
  ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
)
```

`ROWS` compte des lignes physiques ; `RANGE` raisonne sur les valeurs de tri. En cas d'ex aequo sur la clé de tri, un cumul en `RANGE` donne la même valeur à toutes les lignes ex aequo : utilisez `ROWS` ou ajoutez un critère de départage si ce n'est pas ce que vous voulez.

## Nommer une fenêtre : WINDOW

Quand plusieurs fonctions partagent la même fenêtre, nommez-la une fois :

```sql
SELECT client_id, id, total,
       sum(total) OVER w AS cumul,
       row_number() OVER w AS rang_commande
FROM totaux
WINDOW w AS (PARTITION BY client_id ORDER BY passee_le);
```

D'autres fonctions utiles : `first_value`, `last_value`, `ntile(n)` (répartir en `n` groupes de taille égale, par exemple des quartiles), `percent_rank`.

## À retenir

- `fonction OVER (PARTITION BY … ORDER BY …)` calcule sur des lignes liées **sans** les regrouper.
- `row_number` numérote, `rank` saute des rangs après une égalité, `dense_rank` n'en saute pas.
- Pour filtrer sur un rang, calculez-le dans une sous-requête ou une CTE, puis filtrez dehors.
- Avec `ORDER BY`, `sum … OVER` donne un cumul ; `lag` et `lead` lisent les lignes voisines.
- Le cadre par défaut inclut les ex aequo (`RANGE`) ; `ROWS BETWEEN n PRECEDING AND CURRENT ROW` pour une moyenne mobile.

## Exercices

### Exercice 1 — Classement des ventes

Pour chaque produit commandé, affichez la quantité totale vendue et son rang (les ex aequo partagent le même rang, avec saut).

```solution-sql
SELECT p.nom,
       sum(l.quantite) AS qte,
       rank() OVER (ORDER BY sum(l.quantite) DESC) AS rang
FROM lignes_commande l
JOIN produits p ON p.id = l.produit_id
GROUP BY p.nom
ORDER BY rang, p.nom;
-- Cafetière italienne 3 (1), Souris sans fil 3 (1), Clavier mécanique 2 (3),
-- puis Bouilloire, Portable Air 14, Portable Pro 16 : 1 (4)
-- Une fonction de fenêtrage peut s'appliquer au résultat d'un GROUP BY.
```

### Exercice 2 — Dernière commande de chaque client

Affichez, pour chaque client ayant commandé, l'identifiant et la date de sa commande la plus récente.

```solution-sql
WITH numerotees AS (
  SELECT client_id, id, passee_le,
         row_number() OVER (PARTITION BY client_id ORDER BY passee_le DESC) AS rn
  FROM commandes
)
SELECT client_id, id, passee_le
FROM numerotees
WHERE rn = 1
ORDER BY client_id;
-- client 1 : commande 6 ; client 2 : commande 5 ; client 3 : commande 4
```

### Exercice 3 — Écart avec la commande précédente

Pour chaque commande, affichez le nombre de jours écoulés depuis la commande précédente du même client.

```solution-sql
SELECT client_id, id,
       passee_le::date
         - lag(passee_le::date) OVER (PARTITION BY client_id ORDER BY passee_le) AS jours_depuis_precedente
FROM commandes
ORDER BY client_id, passee_le;
-- Inès : NULL, 29, 33 ; Marc : NULL, 49 ; Julie : NULL
-- (dates calculées dans le fuseau de la session, ici Europe/Paris)
```
"""

M3_L3 = r"""
## Une vue, c'est une requête enregistrée

Une **vue** est une requête `SELECT` à laquelle on donne un nom. On l'interroge ensuite comme une table, mais elle ne stocke **aucune donnée** : à chaque utilisation, PostgreSQL exécute la requête sous-jacente sur les données du moment.

```sql
CREATE VIEW v_ventes_par_categorie AS
SELECT ca.nom AS categorie,
       sum(l.quantite) AS articles,
       sum(l.quantite * l.prix_unitaire) AS chiffre_affaires
FROM lignes_commande l
JOIN commandes c   ON c.id = l.commande_id
JOIN produits p    ON p.id = l.produit_id
JOIN categories ca ON ca.id = p.categorie_id
WHERE c.statut <> 'annulee'
GROUP BY ca.nom;

SELECT * FROM v_ventes_par_categorie ORDER BY chiffre_affaires DESC;
```

```text
       categorie       | articles | chiffre_affaires
-----------------------+----------+------------------
 Ordinateurs portables |        2 |          2398.00
 Accessoires           |        2 |           158.00
 Cuisine               |        4 |           143.40
 Souris                |        3 |            74.70
(4 rows)
```

Le préfixe `v_` n'est qu'une convention pour reconnaître les vues ; `\dv` les liste dans psql.

## À quoi servent les vues ?

- **Simplifier** : une jointure complexe écrite une fois, réutilisée partout ;
- **stabiliser une interface** : les applications ou les outils de reporting interrogent la vue ; vous pouvez réorganiser les tables en conservant la vue ;
- **restreindre l'accès** : donner accès à une vue qui n'expose que certaines colonnes ou certaines lignes, sans donner accès à la table (module 5).

Une vue n'apporte en revanche **aucun gain de performance** par elle-même : la requête est réexécutée à chaque fois. Le planificateur l'intègre dans la requête qui l'utilise, si bien qu'un filtre externe peut profiter des index des tables.

## Modifier et supprimer une vue

```sql
CREATE OR REPLACE VIEW v_ventes_par_categorie AS
SELECT ...;   -- même liste de colonnes, éventuellement complétée à la fin

DROP VIEW v_ventes_par_categorie;
```

`CREATE OR REPLACE VIEW` n'accepte que l'ajout de colonnes **à la fin**, sans renommer ni changer le type des colonnes existantes ; sinon il faut supprimer puis recréer la vue.

PostgreSQL suit les **dépendances** : il refuse de supprimer une table ou une colonne utilisée par une vue. `DROP … CASCADE` supprime aussi les vues dépendantes ; utilisez-le en connaissance de cause.

## Les vues modifiables

Une vue **simple** (une seule table dans le `FROM`, sans `GROUP BY`, `DISTINCT`, agrégation, `LIMIT` ni opération ensembliste) est **automatiquement modifiable** : un `INSERT`, `UPDATE` ou `DELETE` sur la vue est appliqué à la table.

```sql
CREATE VIEW v_produits_en_stock AS
SELECT id, nom, prix, stock
FROM produits
WHERE stock > 0
WITH CHECK OPTION;

UPDATE v_produits_en_stock SET prix = 22.90 WHERE id = 3;   -- modifie produits
UPDATE v_produits_en_stock SET stock = 0 WHERE id = 3;
-- ERROR:  new row violates check option for view "v_produits_en_stock"
```

Sans `WITH CHECK OPTION`, la seconde modification passerait et la souris « disparaîtrait » de la vue. L'option interdit d'écrire, à travers la vue, une ligne que la vue ne pourrait plus voir.

Pour des vues plus complexes, des triggers `INSTEAD OF` permettent de définir soi-même l'effet d'une écriture (leçon sur les triggers).

## Vues et sécurité

Par défaut, une vue accède aux tables **avec les droits de son propriétaire**, et non avec ceux de l'utilisateur qui l'interroge. C'est ce qui permet de donner accès à une vue sans donner accès à la table. Mais c'est aussi un piège : une vue créée par un administrateur peut contourner les règles de sécurité par ligne (Row Level Security, module 5) des tables qu'elle lit.

Depuis PostgreSQL 15, l'option `security_invoker` fait au contraire vérifier les droits de l'utilisateur qui interroge la vue :

```sql
CREATE VIEW v_mes_commandes
WITH (security_invoker = true) AS
SELECT id, passee_le, statut FROM commandes;
```

> Pour une vue exposée à des utilisateurs soumis à la Row Level Security, utilisez `security_invoker = true` : la vue respecte alors les politiques de la table.

## Les vues matérialisées

Une **vue matérialisée** stocke physiquement le résultat de sa requête, comme une table. La lecture est immédiate, mais les données sont figées jusqu'au prochain rafraîchissement.

```sql
CREATE MATERIALIZED VIEW mv_ventes_mensuelles AS
SELECT date_trunc('month', c.passee_le) AS mois,
       count(DISTINCT c.id)               AS commandes,
       sum(l.quantite * l.prix_unitaire)  AS chiffre_affaires
FROM commandes c
JOIN lignes_commande l ON l.commande_id = c.id
WHERE c.statut <> 'annulee'
GROUP BY 1;

REFRESH MATERIALIZED VIEW mv_ventes_mensuelles;
```

`REFRESH` recalcule tout et bloque les lectures pendant le calcul. `REFRESH MATERIALIZED VIEW CONCURRENTLY` laisse lire l'ancienne version pendant le recalcul, à condition que la vue matérialisée possède un **index unique** :

```sql
CREATE UNIQUE INDEX mv_ventes_mensuelles_mois_uidx ON mv_ventes_mensuelles (mois);
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_ventes_mensuelles;
```

On peut indexer une vue matérialisée comme une table. Le rafraîchissement n'est jamais automatique : planifiez-le (tâche planifiée, extension `pg_cron` si elle est disponible) ou déclenchez-le après un chargement de données.

| | Vue | Vue matérialisée |
|---|---|---|
| Stocke des données | non | oui |
| Données à jour | toujours | au dernier `REFRESH` |
| Coût de lecture | celui de la requête | celui d'une lecture de table |
| Indexable | non (les index des tables servent) | oui |
| Usage typique | simplifier, sécuriser | tableaux de bord, calculs lourds |

## À retenir

- Une vue est une requête nommée : elle ne stocke rien et reflète toujours les données actuelles.
- `CREATE OR REPLACE VIEW` n'ajoute des colonnes qu'à la fin ; PostgreSQL protège les dépendances.
- Une vue simple est modifiable ; `WITH CHECK OPTION` empêche d'écrire des lignes hors de la vue.
- Par défaut, une vue lit les tables avec les droits de son propriétaire ; `security_invoker = true` (PostgreSQL 15+) utilise ceux de l'appelant.
- Une vue matérialisée stocke son résultat ; `REFRESH … CONCURRENTLY` exige un index unique.

## Exercices

### Exercice 1 — Vue de suivi

Créez une vue `v_commandes_detail` qui affiche, pour chaque commande : son identifiant, le nom du client, la date, le statut et le total. Utilisez-la pour afficher les commandes de Marc Lemoine.

```solution-sql
CREATE VIEW v_commandes_detail AS
SELECT c.id, cl.nom AS client, c.passee_le, c.statut,
       sum(l.quantite * l.prix_unitaire) AS total
FROM commandes c
JOIN clients cl        ON cl.id = c.client_id
JOIN lignes_commande l ON l.commande_id = c.id
GROUP BY c.id, cl.nom, c.passee_le, c.statut;

SELECT id, statut, total
FROM v_commandes_detail
WHERE client = 'Marc Lemoine'
ORDER BY id;
-- 2 | livree | 69.00
-- 5 | payee  | 74.40
```

### Exercice 2 — Vue ou vue matérialisée ?

Pour chacun des besoins suivants, choisissez entre vue et vue matérialisée : (a) la page « Mes commandes » d'un client, qui doit refléter un paiement immédiatement ; (b) un tableau de bord des ventes annuelles consulté par la direction chaque matin, sur des millions de lignes.

```solution-text
(a) Une vue (ou une simple requête) : les données doivent être à jour à la seconde près,
    et la requête ne porte que sur les commandes d'un client, servie par un index.
(b) Une vue matérialisée rafraîchie chaque nuit : le calcul est lourd, un décalage de quelques
    heures est acceptable, et la lecture devient instantanée. Ajoutez un index unique pour
    pouvoir utiliser REFRESH MATERIALIZED VIEW CONCURRENTLY.
```

### Exercice 3 — Vue protégée

Créez une vue modifiable `v_produits_cuisine` limitée aux produits de la catégorie 6, qui interdit de déplacer un produit vers une autre catégorie à travers la vue.

```solution-sql
CREATE VIEW v_produits_cuisine AS
SELECT id, nom, categorie_id, prix, stock
FROM produits
WHERE categorie_id = 6
WITH CHECK OPTION;

UPDATE v_produits_cuisine SET stock = stock + 5 WHERE id = 5;       -- accepté
UPDATE v_produits_cuisine SET categorie_id = 3 WHERE id = 5;        -- refusé par CHECK OPTION
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Transactions et programmation serveur
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Rappel : ACID

Une **transaction** regroupe plusieurs instructions en une unité indivisible. PostgreSQL garantit les quatre propriétés **ACID** :

| Propriété | Signification |
|---|---|
| **Atomicité** | tout ou rien : en cas d'erreur, aucune modification n'est conservée |
| **Cohérence** | les contraintes sont respectées à la fin de chaque transaction |
| **Isolation** | les transactions concurrentes ne se perturbent pas (selon le niveau choisi) |
| **Durabilité** | une fois le `COMMIT` confirmé, les données survivent à une panne |

Dans psql, chaque instruction isolée est une transaction validée automatiquement (*autocommit*). `BEGIN` ouvre une transaction explicite, `COMMIT` la valide, `ROLLBACK` l'annule.

## Une erreur annule toute la transaction

Particularité de PostgreSQL : après une erreur, la transaction est **bloquée** ; toutes les instructions suivantes sont refusées jusqu'au `ROLLBACK`.

```sql
BEGIN;
UPDATE produits SET stock = stock - 1 WHERE id = 1;
UPDATE produits SET stock = stock - 1 WHERE id = 4;
-- ERROR:  new row for relation "produits" violates check constraint "produits_stock_check"
SELECT stock FROM produits WHERE id = 1;
-- ERROR:  current transaction is aborted, commands ignored until end of transaction block
ROLLBACK;
```

Le Clavier mécanique (id 4) est en rupture : la deuxième mise à jour viole la contrainte. Le stock du produit 1 n'est donc pas modifié non plus : c'est l'atomicité. (Même `COMMIT` se comporterait ici comme un `ROLLBACK`.)

## Les points de sauvegarde

Un `SAVEPOINT` marque une étape à l'intérieur d'une transaction ; `ROLLBACK TO SAVEPOINT` annule seulement ce qui suit :

```sql
BEGIN;
INSERT INTO clients (email, nom, ville) VALUES ('nina@exemple.fr', 'Nina Roy', 'Lille');
SAVEPOINT avant_commande;
INSERT INTO commandes (client_id, statut) VALUES (999, 'payee');   -- client inexistant : erreur
ROLLBACK TO SAVEPOINT avant_commande;
COMMIT;   -- la cliente Nina est bien enregistrée
```

## MVCC : lire sans bloquer

PostgreSQL gère la concurrence par **MVCC** (*Multi-Version Concurrency Control*) : une modification ne remplace pas la ligne en place, elle crée une **nouvelle version**. Chaque transaction lit les versions visibles pour son **instantané** (*snapshot*) des données.

Conséquences pratiques :

- **les lectures ne bloquent jamais les écritures, et inversement** ;
- seules deux écritures sur **la même ligne** s'attendent mutuellement ;
- les anciennes versions devenues invisibles sont nettoyées plus tard par `VACUUM`, lancé automatiquement par l'**autovacuum**. Une transaction laissée ouverte des heures empêche ce nettoyage : gardez vos transactions **courtes**.

## Les niveaux d'isolation

La norme SQL définit des anomalies que l'isolation doit empêcher :

- **lecture sale** : lire une donnée non validée par une autre transaction ;
- **lecture non répétable** : relire une ligne et la trouver modifiée par une transaction validée entre-temps ;
- **lecture fantôme** : relancer une requête et obtenir de nouvelles lignes ;
- **anomalie de sérialisation** : un résultat impossible à obtenir en exécutant les transactions l'une après l'autre.

| Niveau dans PostgreSQL | Instantané | Anomalies possibles |
|---|---|---|
| `READ UNCOMMITTED` | se comporte comme `READ COMMITTED` | — |
| `READ COMMITTED` (**par défaut**) | nouveau à chaque instruction | lecture non répétable, fantôme, sérialisation |
| `REPEATABLE READ` | un seul, pris à la première requête de la transaction | anomalie de sérialisation |
| `SERIALIZABLE` | un seul, plus détection des conflits | aucune |

PostgreSQL n'autorise **jamais** les lectures sales. On choisit le niveau à l'ouverture :

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
-- … requêtes qui doivent voir des données cohérentes entre elles (un rapport, par exemple)
COMMIT;
```

En `REPEATABLE READ` et `SERIALIZABLE`, PostgreSQL peut **refuser** une transaction plutôt que de produire un résultat incohérent, avec une erreur de sérialisation (code SQLSTATE `40001`) : `could not serialize access due to concurrent update`. L'application doit alors **recommencer toute la transaction**. Prévoyez cette boucle de nouvelle tentative si vous utilisez ces niveaux.

## Le piège de la mise à jour perdue

Deux clients achètent le dernier Portable Pro 16 (stock 2) en même temps. L'application lit le stock, calcule, puis écrit :

| Instant | Session A | Session B |
|---|---|---|
| 1 | `SELECT stock … WHERE id = 2;` → 2 | |
| 2 | | `SELECT stock … WHERE id = 2;` → 2 |
| 3 | `UPDATE produits SET stock = 1 WHERE id = 2;` | |
| 4 | `COMMIT;` | |
| 5 | | `UPDATE produits SET stock = 1 WHERE id = 2;` |
| 6 | | `COMMIT;` |

Deux ventes, mais le stock vaut 1 au lieu de 0 : la mise à jour de A est **perdue**. En `READ COMMITTED`, aucune erreur n'est signalée. Trois solutions :

**1. Une mise à jour atomique** (la meilleure quand c'est possible) : le calcul se fait dans la base, sur la valeur la plus récente.

```sql
UPDATE produits
SET stock = stock - 1
WHERE id = 2 AND stock >= 1
RETURNING stock;
-- 0 ligne renvoyée = plus de stock
```

**2. Un verrou explicite** avec `SELECT … FOR UPDATE` : la ligne est verrouillée jusqu'à la fin de la transaction, et la session B attend.

```sql
BEGIN;
SELECT stock FROM produits WHERE id = 2 FOR UPDATE;
-- … vérifications dans l'application …
UPDATE produits SET stock = stock - 1 WHERE id = 2;
COMMIT;
```

**3. Le niveau `REPEATABLE READ`** : la session B reçoit une erreur de sérialisation à l'instant 5 et doit recommencer.

## Les verrous et les interblocages

Les verrous de ligne sont posés automatiquement par `UPDATE`, `DELETE` et `SELECT … FOR UPDATE`, et libérés à la fin de la transaction. Un **interblocage** (*deadlock*) survient quand A attend une ligne verrouillée par B, et B une ligne verrouillée par A. PostgreSQL le détecte au bout d'un court délai et annule l'une des deux transactions (`ERROR:  deadlock detected`).

Pour les éviter, **verrouillez toujours les lignes dans le même ordre** (par exemple par identifiant croissant) et gardez les transactions courtes. Certaines opérations sur la structure (`ALTER TABLE`, `DROP`) posent des verrous de table plus forts : planifiez-les hors des heures chargées.

> Le paramètre `idle_in_transaction_session_timeout` coupe les sessions restées « en transaction » sans activité : une protection utile contre les transactions oubliées.

## À retenir

- `BEGIN … COMMIT / ROLLBACK` ; après une erreur, la transaction doit être annulée (ou revenir à un `SAVEPOINT`).
- MVCC : les lectures ne bloquent pas les écritures ; `VACUUM` nettoie les anciennes versions.
- `READ COMMITTED` est le niveau par défaut ; `REPEATABLE READ` et `SERIALIZABLE` peuvent exiger de recommencer (erreur `40001`).
- Contre les mises à jour perdues : `UPDATE … SET x = x - 1 WHERE …`, ou `SELECT … FOR UPDATE`.
- Verrouillez dans un ordre constant et gardez les transactions courtes pour éviter les interblocages.

## Exercices

### Exercice 1 — Transfert de stock

Deux entrepôts sont représentés par une table `stocks_entrepot (entrepot text, produit_id bigint, quantite integer CHECK (quantite >= 0), PRIMARY KEY (entrepot, produit_id))`. Écrivez la transaction qui déplace 3 Souris sans fil (produit 3) de l'entrepôt `Lyon` vers `Lille`.

```solution-sql
CREATE TABLE stocks_entrepot (
  entrepot   text NOT NULL,
  produit_id bigint NOT NULL REFERENCES produits (id),
  quantite   integer NOT NULL CHECK (quantite >= 0),
  PRIMARY KEY (entrepot, produit_id)
);
INSERT INTO stocks_entrepot VALUES ('Lyon', 3, 10), ('Lille', 3, 0);

BEGIN;
UPDATE stocks_entrepot SET quantite = quantite - 3
WHERE entrepot = 'Lyon' AND produit_id = 3;
UPDATE stocks_entrepot SET quantite = quantite + 3
WHERE entrepot = 'Lille' AND produit_id = 3;
COMMIT;
-- Si Lyon n'a pas 3 souris, la contrainte CHECK fait échouer le premier UPDATE :
-- la transaction est annulée et Lille ne reçoit rien.
-- (Dans une application, vérifiez aussi que chaque UPDATE a bien touché une ligne.)
```

### Exercice 2 — Diagnostiquer

Une session a exécuté `BEGIN;`, puis une requête erronée, puis plusieurs `SELECT` qui renvoient tous « current transaction is aborted ». Que se passe-t-il et que faire ?

```solution-text
Après une erreur, PostgreSQL refuse toute instruction dans la transaction en cours jusqu'à sa
fin. Il faut exécuter ROLLBACK (ou ROLLBACK TO SAVEPOINT si un point de sauvegarde avait été posé
avant l'erreur), puis recommencer les instructions utiles.
```

### Exercice 3 — Réservation sûre

Écrivez une seule instruction qui décrémente de 2 le stock de la Cafetière italienne (id 5) uniquement s'il en reste au moins 2, et renvoie le nouveau stock.

```solution-sql
UPDATE produits
SET stock = stock - 2
WHERE id = 5 AND stock >= 2
RETURNING stock;
-- 10 avec les données d'origine (12 - 2). Aucune ligne renvoyée si le stock est insuffisant.
-- Deux sessions concurrentes ne peuvent pas « perdre » une mise à jour : la seconde attend
-- la fin de la première puis réévalue la condition sur la nouvelle valeur.
```
"""

M4_L2 = r"""
## Pourquoi programmer dans la base ?

Une **fonction** stockée dans PostgreSQL s'exécute au plus près des données :

- plusieurs opérations en un seul aller-retour réseau, dans une seule transaction ;
- une règle métier écrite une fois, appliquée quelle que soit l'application qui appelle ;
- la possibilité de n'accorder aux utilisateurs que l'exécution de la fonction, pas l'accès direct aux tables.

En contrepartie, ce code doit être versionné (scripts de migration), testé et documenté comme le reste de l'application. N'y mettez pas toute la logique : réservez-le aux opérations proches des données.

## Une fonction en SQL

La forme la plus simple est une fonction écrite en SQL pur :

```sql
CREATE OR REPLACE FUNCTION total_commande(p_commande_id bigint)
RETURNS numeric
LANGUAGE sql
STABLE
AS $$
  SELECT coalesce(sum(quantite * prix_unitaire), 0)
  FROM lignes_commande
  WHERE commande_id = p_commande_id;
$$;

SELECT total_commande(3);   -- 128.80
```

- `RETURNS` donne le type du résultat ;
- `LANGUAGE sql` indique le langage du corps ;
- `$$ … $$` délimite le corps sans avoir à doubler les apostrophes qu'il contient (*dollar quoting*) ;
- préfixer les paramètres (`p_`) évite toute confusion avec les noms de colonnes.

## La volatilité

Le mot `STABLE` informe le planificateur du comportement de la fonction :

| Catégorie | Garantie | Exemple |
|---|---|---|
| `IMMUTABLE` | même résultat pour les mêmes arguments, pour toujours | `lower(text)`, un calcul de TVA à taux fixe |
| `STABLE` | même résultat pendant une instruction ; lit la base sans la modifier | `total_commande` |
| `VOLATILE` (par défaut) | peut changer à chaque appel ou modifier des données | `random()`, une fonction qui fait un `INSERT` |

Seule une fonction `IMMUTABLE` peut servir dans un index sur expression. Ne mentez pas : déclarer `IMMUTABLE` une fonction qui lit une table produit des résultats faux.

## PL/pgSQL : la structure d'une fonction

**PL/pgSQL** ajoute au SQL des variables, des conditions, des boucles et la gestion des erreurs. Sa structure :

```sql
CREATE OR REPLACE FUNCTION nom(parametres)
RETURNS type
LANGUAGE plpgsql
AS $$
DECLARE
  -- déclarations de variables
BEGIN
  -- instructions
  RETURN valeur;
END;
$$;
```

Exemple : le niveau de fidélité d'un client selon ses dépenses.

```sql
CREATE OR REPLACE FUNCTION niveau_fidelite(p_client_id bigint)
RETURNS text
LANGUAGE plpgsql
STABLE
AS $$
DECLARE
  v_total numeric;
BEGIN
  SELECT coalesce(sum(l.quantite * l.prix_unitaire), 0)
  INTO v_total
  FROM commandes c
  JOIN lignes_commande l ON l.commande_id = c.id
  WHERE c.client_id = p_client_id
    AND c.statut <> 'annulee';

  IF v_total >= 1000 THEN
    RETURN 'or';
  ELSIF v_total >= 100 THEN
    RETURN 'argent';
  ELSE
    RETURN 'bronze';
  END IF;
END;
$$;

SELECT nom, niveau_fidelite(id) AS niveau FROM clients ORDER BY id;
-- Inès Garnier : or ; Marc Lemoine : argent ; Julie Caron : or ; Omar Fadel : bronze
```

- `SELECT … INTO variable` range le résultat d'une requête dans une variable ;
- `IF … ELSIF … ELSE … END IF;` (attention à l'orthographe `ELSIF`) ;
- chaque instruction se termine par un point-virgule.

## Une opération métier complète

Passer une commande d'un produit demande plusieurs étapes qui doivent réussir ensemble : vérifier le stock, créer la commande, créer la ligne au prix actuel, décrémenter le stock.

```sql
CREATE OR REPLACE FUNCTION passer_commande(p_client_id bigint, p_produit_id bigint, p_quantite integer)
RETURNS bigint
LANGUAGE plpgsql
AS $$
DECLARE
  v_prix     numeric(10, 2);
  v_stock    integer;
  v_commande bigint;
BEGIN
  IF p_quantite <= 0 THEN
    RAISE EXCEPTION 'Quantité invalide : %', p_quantite;
  END IF;

  -- Verrouille la ligne du produit jusqu'à la fin de la transaction
  SELECT prix, stock INTO v_prix, v_stock
  FROM produits
  WHERE id = p_produit_id
  FOR UPDATE;

  IF NOT FOUND THEN
    RAISE EXCEPTION 'Produit % introuvable', p_produit_id;
  END IF;
  IF v_stock < p_quantite THEN
    RAISE EXCEPTION 'Stock insuffisant pour le produit % (reste %)', p_produit_id, v_stock;
  END IF;

  INSERT INTO commandes (client_id, statut)
  VALUES (p_client_id, 'en_attente')
  RETURNING id INTO v_commande;

  INSERT INTO lignes_commande (commande_id, produit_id, quantite, prix_unitaire)
  VALUES (v_commande, p_produit_id, p_quantite, v_prix);

  UPDATE produits SET stock = stock - p_quantite WHERE id = p_produit_id;

  RETURN v_commande;
END;
$$;

SELECT passer_commande(4, 3, 2);   -- Omar commande 2 souris : renvoie l'id de la commande
SELECT passer_commande(4, 4, 1);
-- ERROR:  Stock insuffisant pour le produit 4 (reste 0)
```

Points clés :

- `FOUND` est une variable spéciale, vraie si la dernière requête a trouvé au moins une ligne ;
- `RAISE EXCEPTION` interrompt la fonction **et annule tout ce qu'elle a fait** : l'appel s'exécute dans la transaction de l'instruction appelante ;
- dans le message, chaque `%` est remplacé par l'argument suivant ; `RAISE NOTICE` affiche un message sans erreur, pratique pour déboguer.

## Intercepter une erreur

Un bloc `BEGIN … EXCEPTION WHEN … END` rattrape une erreur précise :

```sql
CREATE OR REPLACE FUNCTION inscrire_client(p_email text, p_nom text)
RETURNS bigint
LANGUAGE plpgsql
AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO clients (email, nom) VALUES (p_email, p_nom)
  RETURNING id INTO v_id;
  RETURN v_id;
EXCEPTION
  WHEN unique_violation THEN
    SELECT id INTO v_id FROM clients WHERE email = p_email;
    RETURN v_id;
END;
$$;
```

Un bloc avec `EXCEPTION` crée un point de sauvegarde interne : il a un coût, ne l'utilisez pas dans une boucle sur des millions de lignes. Ici, `INSERT … ON CONFLICT` serait d'ailleurs plus simple.

## Renvoyer un ensemble de lignes

`RETURNS TABLE (…)` fait de la fonction une source de lignes, utilisable dans un `FROM` :

```sql
CREATE OR REPLACE FUNCTION commandes_du_client(p_client_id bigint)
RETURNS TABLE (num_commande bigint, date_commande timestamptz, montant numeric)
LANGUAGE sql
STABLE
AS $$
  SELECT c.id, c.passee_le, sum(l.quantite * l.prix_unitaire)
  FROM commandes c
  JOIN lignes_commande l ON l.commande_id = c.id
  WHERE c.client_id = p_client_id
  GROUP BY c.id, c.passee_le
  ORDER BY c.passee_le;
$$;

SELECT * FROM commandes_du_client(2);
-- deux lignes : commande 2 (69.00) et commande 5 (74.40)
```

> En PL/pgSQL, les noms des colonnes de `RETURNS TABLE` sont aussi des variables : une colonne de table du même nom, non qualifiée, provoque une erreur d'ambiguïté. Choisissez des noms distincts et qualifiez les colonnes (`c.id`).

Dans une fonction PL/pgSQL, on renvoie les lignes avec `RETURN QUERY SELECT …;`.

## Les procédures

Une **procédure** (`CREATE PROCEDURE`, appelée avec `CALL`) ne renvoie pas de valeur, mais peut valider sa propre transaction avec `COMMIT`, ce qu'une fonction ne peut pas faire. C'est utile pour un traitement par lots :

```sql
CREATE OR REPLACE PROCEDURE annuler_vieilles_commandes()
LANGUAGE plpgsql
AS $$
BEGIN
  UPDATE commandes SET statut = 'annulee'
  WHERE statut = 'en_attente' AND passee_le < now() - interval '30 days';
  COMMIT;
END;
$$;

CALL annuler_vieilles_commandes();
```

Le `COMMIT` dans une procédure n'est possible que si `CALL` n'est pas lui-même exécuté à l'intérieur d'une transaction explicite.

## À retenir

- `CREATE OR REPLACE FUNCTION … RETURNS … LANGUAGE sql | plpgsql AS $$ … $$;`
- Déclarez la volatilité honnêtement : `IMMUTABLE`, `STABLE` ou `VOLATILE` (par défaut).
- PL/pgSQL : `DECLARE`, `SELECT … INTO`, `IF / ELSIF`, `FOUND`, `RAISE EXCEPTION` (qui annule tout).
- `RETURNS TABLE` pour renvoyer des lignes ; attention aux conflits de noms en PL/pgSQL.
- Les procédures (`CALL`) peuvent faire `COMMIT` ; les fonctions non.

## Exercices

### Exercice 1 — Prix TTC

Écrivez une fonction SQL `prix_ttc(p_prix_ht numeric)` qui renvoie le prix TTC avec une TVA de 20 %, arrondi au centime. Quelle volatilité choisir ?

```solution-sql
CREATE OR REPLACE FUNCTION prix_ttc(p_prix_ht numeric)
RETURNS numeric
LANGUAGE sql
IMMUTABLE
AS $$
  SELECT round(p_prix_ht * 1.20, 2);
$$;

SELECT prix_ttc(24.90);   -- 29.88
-- IMMUTABLE : le résultat ne dépend que de l'argument (le taux est fixé dans le code).
```

### Exercice 2 — Valider une commande

Écrivez une fonction PL/pgSQL `payer_commande(p_commande_id bigint)` qui passe une commande de `en_attente` à `payee` et lève une erreur si la commande n'existe pas ou n'est pas en attente.

```solution-sql
CREATE OR REPLACE FUNCTION payer_commande(p_commande_id bigint)
RETURNS void
LANGUAGE plpgsql
AS $$
BEGIN
  UPDATE commandes
  SET statut = 'payee'
  WHERE id = p_commande_id AND statut = 'en_attente';

  IF NOT FOUND THEN
    RAISE EXCEPTION 'Commande % introuvable ou déjà traitée', p_commande_id;
  END IF;
END;
$$;

SELECT payer_commande(6);   -- la commande 6 était en attente
SELECT payer_commande(6);   -- ERROR:  Commande 6 introuvable ou déjà traitée
-- Après un UPDATE, FOUND est vrai si au moins une ligne a été modifiée.
```

### Exercice 3 — Lire le code

Pourquoi la fonction `passer_commande` utilise-t-elle `FOR UPDATE` dans son `SELECT` ?

```solution-text
Sans verrou, deux appels simultanés pour le dernier exemplaire pourraient lire le même stock (1),
passer tous les deux la vérification, puis décrémenter : le second UPDATE échouerait sur la
contrainte CHECK (stock >= 0) ou, sans cette contrainte, le stock deviendrait négatif.
FOR UPDATE verrouille la ligne du produit : le second appel attend la fin de la transaction du
premier, puis relit le stock à jour et lève « Stock insuffisant ».
```
"""

M4_L3 = r"""
## Qu'est-ce qu'un trigger ?

Un **trigger** (déclencheur) exécute automatiquement une fonction lorsqu'un événement survient sur une table : `INSERT`, `UPDATE`, `DELETE` (ou `TRUNCATE`). Il garantit qu'une action a lieu **quelle que soit l'application** qui modifie les données.

Un trigger se crée en deux temps :

1. une **fonction trigger**, écrite en PL/pgSQL, qui renvoie le type spécial `trigger` ;
2. l'instruction `CREATE TRIGGER`, qui attache cette fonction à une table et à des événements.

## Moment et granularité

| Option | Signification |
|---|---|
| `BEFORE` | avant l'écriture : on peut modifier la ligne ou l'annuler |
| `AFTER` | après l'écriture : la ligne est définitive (journalisation, propagation) |
| `INSTEAD OF` | à la place de l'écriture, uniquement sur une vue |
| `FOR EACH ROW` | une exécution par ligne touchée |
| `FOR EACH STATEMENT` | une exécution par instruction, même si elle touche 0 ou 10 000 lignes |

Dans une fonction trigger de niveau ligne, des variables spéciales sont disponibles :

- `NEW` : la nouvelle version de la ligne (`INSERT`, `UPDATE`) ;
- `OLD` : l'ancienne version (`UPDATE`, `DELETE`) ; elle vaut `NULL` pour un `INSERT` ;
- `TG_OP` : l'opération (`'INSERT'`, `'UPDATE'`, `'DELETE'`) ; `TG_TABLE_NAME` : le nom de la table.

## Exemple 1 : horodater les modifications

On veut savoir quand chaque produit a été modifié pour la dernière fois, sans compter sur les développeurs pour y penser.

```sql
ALTER TABLE produits ADD COLUMN modifie_le timestamptz NOT NULL DEFAULT now();

CREATE OR REPLACE FUNCTION maj_modifie_le()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
  NEW.modifie_le := now();
  RETURN NEW;
END;
$$;

CREATE TRIGGER produits_modifie_le
BEFORE UPDATE ON produits
FOR EACH ROW
EXECUTE FUNCTION maj_modifie_le();
```

À chaque `UPDATE`, la fonction modifie `NEW` avant l'écriture. Dans un trigger `BEFORE` de niveau ligne :

- `RETURN NEW` écrit la ligne (éventuellement modifiée) ;
- `RETURN NULL` **annule silencieusement** l'opération pour cette ligne : évitez-le sauf intention claire.

La fonction est générique : la même `maj_modifie_le()` peut servir à toutes les tables qui ont une colonne `modifie_le`, avec un `CREATE TRIGGER` par table.

> `EXECUTE FUNCTION` est la syntaxe actuelle ; vous rencontrerez aussi `EXECUTE PROCEDURE` dans d'anciens scripts, qui a le même effet.

## Exemple 2 : un journal d'audit

Gardons une trace de toutes les modifications des commandes, avec l'ancienne et la nouvelle version au format `jsonb` :

```sql
CREATE TABLE audit_commandes (
  id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  operation  text NOT NULL,
  ancienne   jsonb,
  nouvelle   jsonb,
  fait_par   text NOT NULL DEFAULT current_user,
  fait_le    timestamptz NOT NULL DEFAULT now()
);

CREATE OR REPLACE FUNCTION journaliser_commande()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
  INSERT INTO audit_commandes (operation, ancienne, nouvelle)
  VALUES (TG_OP, to_jsonb(OLD), to_jsonb(NEW));
  RETURN NULL;   -- valeur ignorée pour un trigger AFTER
END;
$$;

CREATE TRIGGER commandes_audit
AFTER INSERT OR UPDATE OR DELETE ON commandes
FOR EACH ROW
EXECUTE FUNCTION journaliser_commande();
```

`to_jsonb` convertit une ligne entière en document : pour un `INSERT`, `OLD` vaut `NULL` et la colonne `ancienne` reste vide ; pour un `DELETE`, c'est `nouvelle`. Testons, avec les données d'origine (la commande 6 est en attente) :

```sql
UPDATE commandes SET statut = 'payee' WHERE id = 6;

SELECT operation,
       ancienne ->> 'statut' AS avant,
       nouvelle ->> 'statut' AS apres
FROM audit_commandes;
```

```text
 operation |   avant    | apres
-----------+------------+-------
 UPDATE    | en_attente | payee
(1 row)
```

Le journal est écrit dans la **même transaction** que la modification : si elle est annulée, l'entrée d'audit disparaît aussi. Les données restent cohérentes.

## Ne déclencher que lorsque c'est utile : WHEN

Une clause `WHEN` évite d'appeler la fonction pour rien. Par exemple, n'historiser que les **changements de statut** :

```sql
CREATE TRIGGER commandes_changement_statut
AFTER UPDATE OF statut ON commandes
FOR EACH ROW
WHEN (OLD.statut IS DISTINCT FROM NEW.statut)
EXECUTE FUNCTION journaliser_commande();
```

- `UPDATE OF statut` : seulement si la colonne `statut` figure dans le `SET` ;
- `IS DISTINCT FROM` compare en traitant correctement `NULL` (contrairement à `<>`).

## Exemple 3 : imposer une règle métier

Une contrainte `CHECK` ne voit que la ligne courante. Une règle qui dépend d'autres lignes ou d'une transition demande un trigger. Exemple : une commande livrée ou annulée ne peut plus changer de statut.

```sql
CREATE OR REPLACE FUNCTION verifier_transition_statut()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
  IF OLD.statut IN ('livree', 'annulee') AND NEW.statut <> OLD.statut THEN
    RAISE EXCEPTION 'La commande % est % : son statut ne peut plus changer',
                    OLD.id, OLD.statut;
  END IF;
  RETURN NEW;
END;
$$;

CREATE TRIGGER commandes_transition
BEFORE UPDATE OF statut ON commandes
FOR EACH ROW
EXECUTE FUNCTION verifier_transition_statut();

UPDATE commandes SET statut = 'en_attente' WHERE id = 1;
-- ERROR:  La commande 1 est livree : son statut ne peut plus changer
```

L'exception annule l'instruction entière, comme une violation de contrainte.

## Bonnes pratiques

- **Gardez les triggers courts et prévisibles** : une logique cachée surprend les développeurs qui ne lisent que le code de l'application. Documentez-les.
- **Attention aux performances** : un trigger `FOR EACH ROW` s'exécute pour chaque ligne ; un `UPDATE` d'un million de lignes l'appelle un million de fois.
- **Évitez les cascades** : un trigger qui modifie une table qui possède elle-même des triggers peut provoquer des chaînes difficiles à suivre, voire une récursion.
- Plusieurs triggers sur le même événement s'exécutent dans l'**ordre alphabétique** de leur nom.
- `\d commandes` liste les triggers d'une table ; `ALTER TABLE commandes DISABLE TRIGGER commandes_audit;` en désactive un temporairement (par exemple pendant un import), `ENABLE TRIGGER` le réactive.
- `DROP TRIGGER commandes_audit ON commandes;` le supprime.

## À retenir

- Un trigger = une fonction `RETURNS trigger` + `CREATE TRIGGER … EXECUTE FUNCTION …`.
- `BEFORE` peut modifier `NEW` (retourner `NEW`) ; `AFTER` sert à journaliser ou propager (valeur de retour ignorée).
- `NEW`, `OLD`, `TG_OP`, `TG_TABLE_NAME` décrivent l'événement ; `OLD` vaut `NULL` pour un `INSERT`.
- `WHEN (OLD.x IS DISTINCT FROM NEW.x)` et `UPDATE OF colonne` limitent les déclenchements inutiles.
- Le trigger s'exécute dans la même transaction : une exception annule toute l'instruction.

## Exercices

### Exercice 1 — Email normalisé

Écrivez un trigger qui met automatiquement l'email des clients en minuscules et sans espaces autour, à l'insertion comme à la modification.

```solution-sql
CREATE OR REPLACE FUNCTION normaliser_email()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
  NEW.email := lower(trim(NEW.email));
  RETURN NEW;
END;
$$;

CREATE TRIGGER clients_normaliser_email
BEFORE INSERT OR UPDATE OF email ON clients
FOR EACH ROW
EXECUTE FUNCTION normaliser_email();

INSERT INTO clients (email, nom) VALUES ('  Paul@Exemple.FR ', 'Paul Brun')
RETURNING email;   -- paul@exemple.fr
```

### Exercice 2 — Alerte de rupture

Créez une table `alertes_stock (produit_id bigint, cree_le timestamptz DEFAULT now())` et un trigger qui y ajoute une ligne chaque fois que le stock d'un produit **passe** à 0.

```solution-sql
CREATE TABLE alertes_stock (
  produit_id bigint NOT NULL REFERENCES produits (id),
  cree_le    timestamptz NOT NULL DEFAULT now()
);

CREATE OR REPLACE FUNCTION alerter_rupture()
RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
  INSERT INTO alertes_stock (produit_id) VALUES (NEW.id);
  RETURN NULL;
END;
$$;

CREATE TRIGGER produits_alerte_rupture
AFTER UPDATE OF stock ON produits
FOR EACH ROW
WHEN (NEW.stock = 0 AND OLD.stock > 0)
EXECUTE FUNCTION alerter_rupture();
-- La condition WHEN ne déclenche qu'au passage à 0, pas à chaque mise à jour d'un produit déjà en rupture.
```

### Exercice 3 — BEFORE ou AFTER ?

Pour chaque besoin, choisissez `BEFORE` ou `AFTER` : (a) calculer automatiquement une colonne `slug` à partir du nom d'un produit ; (b) enregistrer chaque suppression de client dans une table d'archives.

```solution-text
(a) BEFORE INSERT OR UPDATE : on modifie NEW avant l'écriture (NEW.slug := …) et on retourne NEW.
    (Une colonne générée STORED est aussi possible si le calcul n'utilise que des fonctions immuables.)
(b) AFTER DELETE : la suppression est effective ; la fonction insère OLD dans l'archive.
    La valeur de retour est ignorée (RETURN NULL).
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Sécurité, sauvegarde et projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Les rôles : utilisateurs et groupes

Dans PostgreSQL, utilisateurs et groupes sont une seule notion : le **rôle**. Un rôle avec l'attribut `LOGIN` peut se connecter (c'est un « utilisateur ») ; un rôle sans `LOGIN` sert de **groupe** de droits.

```sql
CREATE ROLE lecture NOLOGIN;          -- groupe : lecture seule
CREATE ROLE sophie LOGIN;             -- utilisatrice
GRANT lecture TO sophie;              -- sophie hérite des droits de lecture
```

`CREATE USER sophie` est un synonyme de `CREATE ROLE sophie LOGIN`. Pour définir un mot de passe, utilisez dans psql la méta-commande `\password sophie` : le mot de passe est chiffré avant l'envoi et n'apparaît ni dans l'historique ni dans les journaux du serveur, contrairement à `ALTER ROLE sophie PASSWORD '…'`.

Quelques attributs importants :

| Attribut | Effet |
|---|---|
| `LOGIN` | autorise la connexion |
| `SUPERUSER` | contourne toutes les vérifications de droits : à réserver à l'administration |
| `CREATEDB`, `CREATEROLE` | créer des bases, des rôles |
| `BYPASSRLS` | ignore la Row Level Security |

`\du` liste les rôles et leurs attributs.

## Les privilèges : GRANT et REVOKE

Le créateur d'un objet en est le **propriétaire** et possède tous les droits dessus. Les autres rôles n'ont que ce qu'on leur accorde explicitement. Les droits s'accordent à plusieurs niveaux :

```sql
GRANT CONNECT ON DATABASE boutique TO lecture;        -- se connecter à la base
GRANT USAGE ON SCHEMA public TO lecture;              -- « entrer » dans le schéma
GRANT SELECT ON ALL TABLES IN SCHEMA public TO lecture;
```

| Objet | Privilèges courants |
|---|---|
| Base | `CONNECT`, `CREATE`, `TEMPORARY` |
| Schéma | `USAGE`, `CREATE` |
| Table | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE`, `REFERENCES`, `TRIGGER` |
| Séquence | `USAGE`, `SELECT`, `UPDATE` |
| Fonction | `EXECUTE` |

`GRANT SELECT ON ALL TABLES` ne concerne que les tables **existantes**. Pour les tables créées plus tard, définissez des privilèges par défaut ; ils s'appliquent aux objets créés ensuite par le rôle qui exécute la commande :

```sql
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO lecture;
```

On peut même accorder des droits **colonne par colonne** : le service client voit les noms et villes, pas les emails.

```sql
CREATE ROLE support NOLOGIN;
GRANT SELECT (id, nom, ville) ON clients TO support;
```

`REVOKE` retire un droit : `REVOKE DELETE ON commandes FROM app_web;`.

> Avec une colonne `serial`, un rôle qui insère des lignes a aussi besoin du droit `USAGE` sur la séquence associée. Les colonnes d'identité ne demandent pas ce droit supplémentaire.

## Le pseudo-rôle PUBLIC

`PUBLIC` désigne **tous les rôles**. Par défaut, il dispose notamment du droit de se connecter à toute base (`CONNECT`) et d'exécuter toute fonction (`EXECUTE`). Durcissez ces valeurs par défaut :

```sql
REVOKE ALL ON DATABASE boutique FROM PUBLIC;
GRANT CONNECT ON DATABASE boutique TO lecture;
-- fonction créée au module 4 : seuls les rôles autorisés pourront passer commande
REVOKE EXECUTE ON FUNCTION passer_commande(bigint, bigint, integer) FROM PUBLIC;
```

Depuis PostgreSQL 15, `PUBLIC` ne peut plus créer d'objets dans le schéma `public` des nouvelles bases ; sur des bases plus anciennes, ajoutez `REVOKE CREATE ON SCHEMA public FROM PUBLIC;`.

## Le principe du moindre privilège

Chaque composant reçoit **uniquement** les droits dont il a besoin :

| Rôle | Usage | Droits |
|---|---|---|
| propriétaire du schéma | migrations | propriétaire des tables, jamais utilisé par l'application |
| `app_web` | application | `SELECT`, `INSERT`, `UPDATE` sur les tables utiles, pas de `DELETE` ni de `DROP` |
| `lecture` | outils de reporting | `SELECT` uniquement |
| `sauvegarde` | pg_dump | lecture de tout ce qui doit être sauvegardé |

Ainsi, une faille dans l'application (injection SQL, par exemple) ne permet ni de supprimer une table ni de lire ce que le rôle ne voit pas.

## La Row Level Security (RLS)

Les privilèges disent **quelles tables** un rôle peut lire. La **sécurité au niveau des lignes** (*Row Level Security*) dit **quelles lignes**. C'est le mécanisme idéal pour une application où chaque client ne doit voir que ses propres commandes.

On l'active table par table, puis on écrit des **politiques** (*policies*) :

```sql
CREATE ROLE app_client NOLOGIN;
GRANT SELECT ON commandes TO app_client;

ALTER TABLE commandes ENABLE ROW LEVEL SECURITY;

CREATE POLICY commandes_du_client ON commandes
  FOR SELECT
  TO app_client
  USING (client_id = nullif(current_setting('app.client_id', true), '')::bigint);
```

- `FOR SELECT` : la politique concerne les lectures (`ALL`, `INSERT`, `UPDATE`, `DELETE` existent aussi) ;
- `TO app_client` : les rôles concernés ;
- `USING (…)` : la condition que doit vérifier une ligne **existante** pour être visible (ou modifiable, ou supprimable) ;
- `current_setting('app.client_id', true)` lit un paramètre de session personnalisé ; le second argument `true` renvoie `NULL` au lieu d'une erreur s'il n'est pas défini, et `nullif` traite le cas d'une valeur vide.

Testons, connecté en superutilisateur (`postgres`) avec les données d'origine :

```sql
SET ROLE app_client;
SET app.client_id = '2';
SELECT id, statut FROM commandes ORDER BY id;
```

```text
 id | statut
----+--------
  2 | livree
  5 | payee
(2 rows)
```

Marc (client 2) ne voit que ses deux commandes, alors que la requête ne contient aucun `WHERE`. Sans `app.client_id`, la condition vaut `NULL` et **aucune ligne** n'est visible. `RESET ROLE;` revient au rôle initial.

## Les règles à connaître

- Une table avec RLS activée mais **sans politique** ne montre **aucune ligne** (sauf aux rôles qui contournent la RLS) : c'est un refus par défaut.
- Le **propriétaire** de la table n'est pas soumis à la RLS, sauf avec `ALTER TABLE … FORCE ROW LEVEL SECURITY`. Les superutilisateurs et les rôles `BYPASSRLS` l'ignorent toujours.
- Pour les écritures, `WITH CHECK (…)` contrôle les **nouvelles** lignes : un client ne doit pas pouvoir créer une commande au nom d'un autre.

```sql
GRANT INSERT ON commandes TO app_client;

CREATE POLICY commandes_insert_client ON commandes
  FOR INSERT
  TO app_client
  WITH CHECK (client_id = nullif(current_setting('app.client_id', true), '')::bigint);
```

- Plusieurs politiques permissives sur la même opération se combinent par **OU** ; une politique déclarée `AS RESTRICTIVE` s'ajoute par **ET**.
- Indexez les colonnes utilisées par les politiques (`client_id` ici) : la condition est ajoutée à chaque requête.

> Qui définit `app.client_id` ? **Uniquement le serveur d'application**, après avoir authentifié l'utilisateur, idéalement avec `SET LOCAL` dans chaque transaction. Si un utilisateur final pouvait exécuter du SQL arbitraire, il pourrait changer ce paramètre lui-même. Des plateformes comme Supabase s'appuient plutôt sur l'identité contenue dans un jeton signé (fonction `auth.uid()`), que l'utilisateur ne peut pas falsifier.

## À retenir

- Un rôle `LOGIN` est un utilisateur, un rôle `NOLOGIN` un groupe ; `GRANT groupe TO utilisateur`.
- Accordez les droits à chaque niveau : base (`CONNECT`), schéma (`USAGE`), tables, fonctions ; `ALTER DEFAULT PRIVILEGES` pour les futures tables.
- Retirez à `PUBLIC` ce qui n'a pas lieu d'être et appliquez le moindre privilège.
- RLS : `ENABLE ROW LEVEL SECURITY` + `CREATE POLICY … USING (…) WITH CHECK (…)` ; sans politique, rien n'est visible.
- Le propriétaire, les superutilisateurs et `BYPASSRLS` échappent à la RLS ; `FORCE` soumet le propriétaire.

## Exercices

### Exercice 1 — Rôle de reporting

Créez un rôle de connexion `analyste` qui peut lire toutes les tables actuelles et futures du schéma `public` de la base `boutique`, sans pouvoir rien modifier.

```solution-sql
CREATE ROLE lecture_seule NOLOGIN;
GRANT CONNECT ON DATABASE boutique TO lecture_seule;
GRANT USAGE ON SCHEMA public TO lecture_seule;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO lecture_seule;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO lecture_seule;

CREATE ROLE analyste LOGIN;
GRANT lecture_seule TO analyste;
\password analyste
-- ALTER DEFAULT PRIVILEGES vaut pour les tables créées ensuite par le rôle qui l'exécute :
-- lancez-la avec le rôle propriétaire des tables (ou ajoutez FOR ROLE proprietaire).
```

### Exercice 2 — Politique de mise à jour

Un client peut modifier ses commandes en attente (changer l'adresse de livraison, par exemple), mais pas celles des autres, ni transférer une commande à un autre client. Écrivez la politique.

```solution-sql
GRANT UPDATE ON commandes TO app_client;

CREATE POLICY commandes_update_client ON commandes
  FOR UPDATE
  TO app_client
  USING (client_id = nullif(current_setting('app.client_id', true), '')::bigint
         AND statut = 'en_attente')
  WITH CHECK (client_id = nullif(current_setting('app.client_id', true), '')::bigint);
-- USING : quelles lignes existantes peuvent être modifiées.
-- WITH CHECK : la ligne modifiée doit toujours appartenir au client.
-- Un UPDATE doit aussi pouvoir lire les lignes : la politique FOR SELECT vue plus haut est nécessaire.
```

### Exercice 3 — Le piège du propriétaire

Un développeur active la RLS sur `commandes`, crée une politique, puis teste avec son propre compte, propriétaire de la table : il voit toutes les commandes. Pourquoi, et comment tester correctement ?

```solution-text
Le propriétaire d'une table n'est pas soumis à la RLS (de même que les superutilisateurs et les
rôles BYPASSRLS). Pour tester, il faut utiliser le rôle de l'application : SET ROLE app_client;
puis définir app.client_id. On peut aussi exécuter ALTER TABLE commandes FORCE ROW LEVEL SECURITY;
pour soumettre le propriétaire aux politiques (les superutilisateurs, eux, l'ignorent toujours).
```
"""

M5_L2 = r"""
## Pourquoi sauvegarder ?

Une base peut être perdue de bien des façons : panne de disque, erreur humaine (`DELETE` sans `WHERE`, `DROP TABLE` sur le mauvais serveur), bogue applicatif, rançongiciel. La réplication ne protège pas de tout : une suppression accidentelle est répliquée instantanément. Seule une **sauvegarde**, conservée ailleurs et **testée**, permet de revenir en arrière.

PostgreSQL propose deux familles de sauvegardes :

| | Logique (`pg_dump`) | Physique (`pg_basebackup` + WAL) |
|---|---|---|
| Contenu | ordres SQL ou format d'archive recréant les objets et les données | copie des fichiers du serveur |
| Granularité | une base, un schéma, une table | tout le serveur |
| Restauration | sur une autre version ou une autre machine | même version majeure |
| Retour à un instant précis | non : état au moment du dump | oui, avec l'archivage des WAL |
| Usage typique | bases petites ou moyennes, migrations, copies de test | grosses bases, reprise après sinistre |

Cette leçon se concentre sur `pg_dump`, l'outil indispensable à connaître.

## pg_dump : la sauvegarde logique

`pg_dump` est un programme client, lancé depuis le terminal (pas depuis psql). Il se connecte comme n'importe quel client et produit une copie **cohérente** de la base : toutes les tables sont lues dans le même instantané, même si l'application continue d'écrire pendant la sauvegarde. Il ne bloque ni les lectures ni les écritures ; il empêche seulement les modifications de structure (`ALTER TABLE`, `DROP`) pendant son exécution.

```bash
# Format « custom » (recommandé) : compressé, restauration sélective possible
pg_dump -h localhost -U postgres -d boutique -Fc -f boutique.dump

# Format texte : un script SQL lisible
pg_dump -h localhost -U postgres -d boutique -f boutique.sql
```

Les formats disponibles :

| Option | Format | Restauration |
|---|---|---|
| `-Fp` (par défaut) | script SQL en texte | `psql` |
| `-Fc` | archive « custom », compressée | `pg_restore` |
| `-Fd` | un répertoire, un fichier par table ; sauvegarde parallèle avec `-j` | `pg_restore` |
| `-Ft` | archive tar | `pg_restore` |

Options courantes :

```bash
pg_dump -d boutique --schema-only -f schema.sql        # structure seule (-s)
pg_dump -d boutique --data-only -Fc -f donnees.dump    # données seules (-a)
pg_dump -d boutique -t produits -t categories -Fc -f catalogue.dump   # certaines tables
pg_dump -d boutique -n compta -Fc -f compta.dump       # un schéma
pg_dump -d boutique -Fd -j 4 -f boutique_dir           # 4 tâches en parallèle
```

Avec `--data-only`, pg_dump signale ici des clés étrangères circulaires (`there are circular foreign-key constraints on this table: categories`) : la table `categories` se référence elle-même, et une restauration des seules données peut échouer selon l'ordre des lignes. Préférez une sauvegarde complète, ou suivez son conseil (`--disable-triggers` à la restauration).

> Les exemples utilisent `-h localhost -U postgres`. Selon la configuration d'authentification du serveur (fichier `pg_hba.conf`), une connexion locale peut aussi se faire sans `-h`, par le socket du système, avec votre propre utilisateur.

## Restaurer

Un script texte se rejoue avec psql. Utilisez `ON_ERROR_STOP` pour arrêter à la première erreur, et `--single-transaction` pour tout annuler en cas d'échec :

```bash
createdb -h localhost -U postgres boutique_test
psql -h localhost -U postgres -d boutique_test \
     -v ON_ERROR_STOP=1 --single-transaction -f boutique.sql
```

Les formats archive se restaurent avec `pg_restore` :

```bash
# Restaurer dans une base vide existante
pg_restore -h localhost -U postgres -d boutique_test boutique.dump

# Restaurer en remplaçant les objets existants
pg_restore -d boutique_test --clean --if-exists boutique.dump

# Restauration parallèle (formats custom et répertoire)
pg_restore -d boutique_test -j 4 boutique.dump

# Lister le contenu de l'archive, ou restaurer une seule table
pg_restore -l boutique.dump
pg_restore -d boutique_test -t produits boutique.dump

# Convertir une archive en script SQL lisible
pg_restore -f boutique_converti.sql boutique.dump
```

> `pg_restore --clean` supprime les objets avant de les recréer. Vérifiez **trois fois** le nom de la base cible (`-d`) : restaurer sur la production au lieu de la base de test est un accident classique.

## Ce que pg_dump ne sauvegarde pas

`pg_dump` sauvegarde **une base**. Les objets globaux du serveur, partagés entre les bases, n'y figurent pas : **les rôles** (et leurs mots de passe) et les tablespaces. Sauvegardez-les à part :

```bash
pg_dumpall -h localhost -U postgres --globals-only -f globals.sql
```

Sans ce fichier, une restauration sur un serveur neuf échoue sur les `GRANT` et les `OWNER TO` qui mentionnent des rôles inexistants. (`pg_dumpall` sans option sauvegarde tout le serveur en un seul script texte, ce qui est moins souple.)

Les fichiers de configuration (`postgresql.conf`, `pg_hba.conf`) ne sont pas non plus dans le dump : versionnez-les ou sauvegardez-les séparément.

## Les mots de passe dans les scripts

Une sauvegarde automatique ne peut pas taper de mot de passe. N'écrivez jamais le mot de passe dans le script. Utilisez le fichier `~/.pgpass` de l'utilisateur système qui lance la sauvegarde, une ligne par connexion au format `hôte:port:base:utilisateur:mot_de_passe` :

```bash
chmod 600 ~/.pgpass    # obligatoire : psql et pg_dump ignorent le fichier s'il est lisible par d'autres
```

Encore mieux : un rôle dédié aux sauvegardes, avec uniquement les droits de lecture nécessaires, et une authentification sans mot de passe stocké quand l'infrastructure le permet (certificats, authentification locale par le système).

## Un script de sauvegarde quotidienne

```bash
#!/usr/bin/env bash
set -euo pipefail

DOSSIER=/sauvegardes/postgresql
JOUR=$(date +%F)                     # par exemple 2026-11-05

pg_dump -h localhost -U sauvegarde -d boutique -Fc -f "$DOSSIER/boutique_$JOUR.dump"
pg_dumpall -h localhost -U sauvegarde --globals-only -f "$DOSSIER/globals_$JOUR.sql"

# Conserver 14 jours de sauvegardes locales
find "$DOSSIER" -name '*.dump' -mtime +14 -delete
find "$DOSSIER" -name 'globals_*.sql' -mtime +14 -delete
```

`set -euo pipefail` arrête le script à la première erreur, pour ne pas croire à une sauvegarde réussie. Planifiez-le (cron, minuteur systemd ou outil d'orchestration) et **surveillez** son résultat : une sauvegarde qui échoue en silence depuis trois mois est un scénario fréquent.

## Une stratégie, pas seulement une commande

- **Règle 3-2-1** : au moins 3 copies, sur 2 supports différents, dont 1 hors site (autre datacenter, stockage objet d'un autre fournisseur).
- **Testez la restauration** régulièrement, par exemple chaque mois sur une base jetable, et chronométrez-la : ce temps est votre durée d'indisponibilité en cas de sinistre.
- **Définissez vos objectifs** : combien de données pouvez-vous perdre au maximum (une journée ? cinq minutes ?) et en combien de temps devez-vous redémarrer. Un dump quotidien expose à perdre jusqu'à 24 heures ; pour mieux, il faut une sauvegarde physique avec archivage continu des WAL (*Write-Ahead Log*, le journal des modifications), qui permet la restauration à un instant précis (*Point-In-Time Recovery*).
- **Chiffrez** les sauvegardes stockées hors site : elles contiennent toutes vos données personnelles.
- **Versions** : utilisez un `pg_dump` de même version que le serveur, ou plus récent ; un dump peut être restauré sur une version plus récente de PostgreSQL, c'est d'ailleurs une méthode classique de migration.

> Les services PostgreSQL gérés (hébergeurs, clouds) proposent souvent des sauvegardes automatiques et la restauration à un instant donné. Les options et durées de conservation varient selon les offres et évoluent : vérifiez-les, et gardez quand même un `pg_dump` régulier sous votre contrôle.

## À retenir

- `pg_dump` produit une copie cohérente d'une base sans bloquer l'application ; préférez le format `-Fc`.
- Script texte → `psql -v ON_ERROR_STOP=1` ; archives → `pg_restore` (`--clean --if-exists`, `-j`, `-t`).
- Les rôles ne sont pas dans `pg_dump` : `pg_dumpall --globals-only`.
- Jamais de mot de passe dans un script : `~/.pgpass` en `600`, rôle de sauvegarde dédié.
- 3-2-1, restaurations testées, objectifs de perte et de reprise ; WAL archivés pour revenir à un instant précis.

## Exercices

### Exercice 1 — Copie de test

Écrivez les commandes qui créent une copie de la base `boutique` nommée `boutique_recette`, en utilisant le format custom et une restauration parallèle à 2 tâches.

```solution-bash
pg_dump -h localhost -U postgres -d boutique -Fc -f boutique.dump
createdb -h localhost -U postgres boutique_recette
pg_restore -h localhost -U postgres -d boutique_recette -j 2 boutique.dump
```

### Exercice 2 — Restaurer une seule table

Un développeur a vidé par erreur la table `produits` en production. Vous disposez du dump de cette nuit (`boutique.dump`, format custom). Décrivez une démarche sûre.

```solution-text
1. Ne pas restaurer directement sur la production : créer une base temporaire
   (createdb boutique_secours) et y restaurer la table : pg_restore -d boutique_secours -t produits boutique.dump
2. Vérifier le contenu restauré (nombre de lignes, quelques produits connus).
3. Comparer avec la production : les produits créés ou modifiés depuis la nuit dernière
   ne sont pas dans le dump ; décider avec l'équipe ce qu'il faut réintroduire.
4. Recopier les lignes dans une transaction (par exemple via un export COPY puis un INSERT
   ou avec un outil comme postgres_fdw), en tenant compte des contraintes et des triggers.
5. Analyser la cause (droits trop larges ?) et documenter l'incident.
```

### Exercice 3 — Vérifier une sauvegarde

Comment vérifier qu'un fichier `boutique.dump` est exploitable sans toucher à aucune base ?

```solution-bash
pg_restore -l boutique.dump > /dev/null && echo "archive lisible"
# pg_restore -l lit la table des matières de l'archive : il échoue si le fichier est tronqué
# ou n'est pas une archive pg_dump.
# Cela ne remplace pas une vraie restauration de test, seule preuve que la sauvegarde fonctionne.
```
"""

M5_L3 = r"""
## Le projet

Une jeune marque vous confie la conception de la base de sa **boutique en ligne**. Vous partez d'une base vide (`CREATE DATABASE boutique_projet;`) et mobilisez toute la formation : types, contraintes, index, vues, fonctions, triggers, fenêtrage, rôles, RLS et sauvegarde.

Le cahier des charges :

1. Un **client** a un email unique (sans tenir compte de la casse), un identifiant public non devinable et plusieurs **adresses**, dont une seule principale.
2. Un **produit** a une référence unique (SKU), un prix, un stock, appartient à une catégorie (arborescente), peut être masqué et possède des attributs variables.
3. Une **commande** appartient à un client, est livrée à une de ses adresses, suit les statuts `en_attente → payee → expediee → livree` (ou `annulee`) et contient des lignes au prix du moment.
4. L'application web ne doit jamais pouvoir supprimer de données ; chaque client ne voit que ses commandes.
5. La base est sauvegardée chaque nuit.

Faites chaque étape vous-même avant d'ouvrir la correction.

## Étape 1 — Le schéma

Écrivez les `CREATE TABLE` : `clients`, `adresses`, `categories`, `produits`, `commandes`, `lignes_commande`. Choisissez soigneusement les types et les contraintes.

```solution-sql
CREATE TABLE clients (
  id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  public_id uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
  email     text NOT NULL CHECK (email LIKE '%_@_%'),
  nom       text NOT NULL,
  cree_le   timestamptz NOT NULL DEFAULT now()
);
CREATE UNIQUE INDEX clients_email_lower_uidx ON clients (lower(email));

CREATE TABLE adresses (
  id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  client_id     bigint NOT NULL REFERENCES clients (id) ON DELETE CASCADE,
  ligne1        text NOT NULL,
  code_postal   text NOT NULL CHECK (code_postal ~ '^[0-9]{5}$'),
  ville         text NOT NULL,
  est_principale boolean NOT NULL DEFAULT false
);
CREATE INDEX adresses_client_idx ON adresses (client_id);
CREATE UNIQUE INDEX adresses_une_principale_uidx ON adresses (client_id) WHERE est_principale;

CREATE TABLE categories (
  id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nom       text NOT NULL,
  parent_id bigint REFERENCES categories (id)
);

CREATE TABLE produits (
  id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  sku          text NOT NULL UNIQUE,
  nom          text NOT NULL,
  categorie_id bigint NOT NULL REFERENCES categories (id),
  prix         numeric(10, 2) NOT NULL CHECK (prix > 0),
  stock        integer NOT NULL DEFAULT 0 CHECK (stock >= 0),
  actif        boolean NOT NULL DEFAULT true,
  attributs    jsonb NOT NULL DEFAULT '{}',
  modifie_le   timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE commandes (
  id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  client_id  bigint NOT NULL REFERENCES clients (id),
  adresse_id bigint NOT NULL REFERENCES adresses (id),
  statut     text NOT NULL DEFAULT 'en_attente'
             CHECK (statut IN ('en_attente', 'payee', 'expediee', 'livree', 'annulee')),
  passee_le  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE lignes_commande (
  commande_id   bigint NOT NULL REFERENCES commandes (id) ON DELETE CASCADE,
  produit_id    bigint NOT NULL REFERENCES produits (id),
  quantite      integer NOT NULL CHECK (quantite > 0),
  prix_unitaire numeric(10, 2) NOT NULL CHECK (prix_unitaire >= 0),
  montant       numeric(12, 2) GENERATED ALWAYS AS (quantite * prix_unitaire) STORED,
  PRIMARY KEY (commande_id, produit_id)
);
```

Les choix à justifier : `uuid` pour l'identifiant visible dans les URL, index unique sur `lower(email)`, index unique **partiel** pour « une seule adresse principale », `numeric` pour l'argent, colonne générée pour le montant, `ON DELETE CASCADE` seulement là où l'enfant n'a pas de sens sans son parent. Le prix est recopié dans la ligne pour figer l'historique.

## Étape 2 — Les index

Ajoutez les index nécessaires aux requêtes prévues : historique des commandes d'un client, commandes à traiter, lignes d'un produit, recherche par attribut.

```solution-sql
CREATE INDEX commandes_client_date_idx ON commandes (client_id, passee_le);
CREATE INDEX commandes_adresse_idx     ON commandes (adresse_id);
CREATE INDEX commandes_a_traiter_idx   ON commandes (passee_le)
  WHERE statut IN ('en_attente', 'payee');
CREATE INDEX lignes_commande_produit_idx ON lignes_commande (produit_id);
CREATE INDEX produits_categorie_idx      ON produits (categorie_id);
CREATE INDEX produits_attributs_gin      ON produits USING gin (attributs jsonb_path_ops);
-- Toutes les clés étrangères sont indexées (commande_id l'est par la clé primaire).
-- Vérifiez ensuite vos requêtes réelles avec EXPLAIN ANALYZE sur un jeu de données volumineux.
```

## Étape 3 — Les automatismes

Ajoutez : (a) la mise à jour automatique de `produits.modifie_le` ; (b) l'interdiction de modifier le statut d'une commande livrée ou annulée ; (c) une vue `v_commandes` avec le total de chaque commande, qui respecte la sécurité de l'utilisateur qui l'interroge.

```solution-sql
CREATE OR REPLACE FUNCTION maj_modifie_le() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  NEW.modifie_le := now();
  RETURN NEW;
END;
$$;
CREATE TRIGGER produits_modifie_le BEFORE UPDATE ON produits
FOR EACH ROW EXECUTE FUNCTION maj_modifie_le();

CREATE OR REPLACE FUNCTION verifier_transition_statut() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  IF OLD.statut IN ('livree', 'annulee') AND NEW.statut <> OLD.statut THEN
    RAISE EXCEPTION 'Commande % : statut % définitif', OLD.id, OLD.statut;
  END IF;
  RETURN NEW;
END;
$$;
CREATE TRIGGER commandes_transition BEFORE UPDATE OF statut ON commandes
FOR EACH ROW EXECUTE FUNCTION verifier_transition_statut();

CREATE VIEW v_commandes WITH (security_invoker = true) AS
SELECT c.id, c.client_id, c.statut, c.passee_le,
       coalesce(sum(l.montant), 0) AS total
FROM commandes c
LEFT JOIN lignes_commande l ON l.commande_id = c.id
GROUP BY c.id;
-- GROUP BY c.id suffit : PostgreSQL sait que les autres colonnes de c dépendent de la clé primaire.
```

## Étape 4 — Les analyses

Écrivez deux requêtes pour la direction : (a) le chiffre d'affaires mensuel des commandes non annulées, avec le cumul depuis le début ; (b) les 3 produits qui rapportent le plus dans chaque catégorie.

```solution-sql
-- (a) CTE + fenêtre de cumul
WITH mensuel AS (
  SELECT date_trunc('month', passee_le) AS mois, sum(total) AS ca
  FROM v_commandes
  WHERE statut <> 'annulee'
  GROUP BY 1
)
SELECT to_char(mois, 'YYYY-MM') AS mois, ca,
       sum(ca) OVER (ORDER BY mois) AS ca_cumule
FROM mensuel
ORDER BY mois;

-- (b) classement par catégorie, filtré dans une requête englobante
WITH ventes AS (
  SELECT p.categorie_id, p.nom, sum(l.montant) AS ca,
         rank() OVER (PARTITION BY p.categorie_id ORDER BY sum(l.montant) DESC) AS rang
  FROM lignes_commande l
  JOIN produits p  ON p.id = l.produit_id
  JOIN commandes c ON c.id = l.commande_id
  WHERE c.statut <> 'annulee'
  GROUP BY p.categorie_id, p.nom
)
SELECT categorie_id, nom, ca, rang
FROM ventes
WHERE rang <= 3
ORDER BY categorie_id, rang;
```

## Étape 5 — Les rôles et la sécurité

Créez : un rôle `app_web` (lecture et écriture sans suppression), un rôle `app_reporting` (lecture seule), et une politique RLS qui limite les commandes visibles par `app_web` au client désigné par `app.client_id`.

```solution-sql
REVOKE ALL ON DATABASE boutique_projet FROM PUBLIC;

CREATE ROLE app_web LOGIN;        -- mot de passe avec \password app_web
CREATE ROLE app_reporting LOGIN;
GRANT CONNECT ON DATABASE boutique_projet TO app_web, app_reporting;
GRANT USAGE ON SCHEMA public TO app_web, app_reporting;

GRANT SELECT ON ALL TABLES IN SCHEMA public TO app_reporting;
GRANT SELECT ON clients, adresses, categories, produits, commandes, lignes_commande, v_commandes TO app_web;
GRANT INSERT, UPDATE ON clients, adresses, commandes, lignes_commande TO app_web;
GRANT UPDATE (stock) ON produits TO app_web;
-- Aucun DELETE, aucun droit sur la structure : app_web n'est propriétaire de rien.

ALTER TABLE commandes ENABLE ROW LEVEL SECURITY;
CREATE POLICY commandes_web ON commandes
  FOR ALL TO app_web
  USING (client_id = nullif(current_setting('app.client_id', true), '')::bigint)
  WITH CHECK (client_id = nullif(current_setting('app.client_id', true), '')::bigint);
CREATE POLICY commandes_reporting ON commandes
  FOR SELECT TO app_reporting
  USING (true);
-- Avec FOR ALL et sans DELETE accordé, la politique couvre lectures, insertions et mises à jour.
-- Sans la seconde politique, app_reporting ne verrait plus aucune commande.
-- Dans un vrai projet, appliquez la même démarche à adresses et lignes_commande.
```

## Étape 6 — La sauvegarde

Écrivez les commandes de la sauvegarde nocturne et de la vérification mensuelle de restauration.

```solution-bash
# Chaque nuit (identifiants dans ~/.pgpass, droits 600)
pg_dump -h localhost -U sauvegarde -d boutique_projet -Fc -f "/sauvegardes/boutique_projet_$(date +%F).dump"
pg_dumpall -h localhost -U sauvegarde --globals-only -f "/sauvegardes/globals_$(date +%F).sql"

# Chaque mois : restauration de test sur une base jetable
createdb -h localhost -U postgres verif_restauration
pg_restore -h localhost -U postgres -d verif_restauration -j 2 /sauvegardes/boutique_projet_AAAA-MM-JJ.dump
psql -h localhost -U postgres -d verif_restauration -c "SELECT count(*) FROM commandes;"
dropdb -h localhost -U postgres verif_restauration
```

## Grille d'auto-évaluation

| Critère | Vérification |
|---|---|
| Types | argent en `numeric`, dates en `timestamptz`, identifiants `bigint` ou `uuid` |
| Intégrité | chaque règle du cahier des charges est garantie par une contrainte, un index unique ou un trigger |
| Performances | toutes les clés étrangères et tous les filtres fréquents sont indexés, sans index inutile |
| Requêtes | CTE lisibles, fenêtrage correct, aucun double comptage après jointure |
| Sécurité | moindre privilège, aucun `DELETE` pour l'application, RLS testée avec `SET ROLE` |
| Exploitation | sauvegarde automatique, rôles sauvegardés, restauration testée |

## Et après ?

Pour aller plus loin : le partitionnement des très grandes tables, la réplication et la haute disponibilité, l'archivage continu des WAL, les extensions (`pg_stat_statements` pour repérer les requêtes lentes, `pg_trgm`, PostGIS pour les données géographiques) et le réglage de la configuration du serveur. La documentation officielle de PostgreSQL, très complète, reste la référence.

## À retenir

- Un bon schéma traduit chaque règle métier en type, contrainte, index unique ou trigger.
- Indexez les clés étrangères et les filtres fréquents, puis validez avec `EXPLAIN ANALYZE`.
- Vues `security_invoker`, CTE et fonctions de fenêtrage rendent les analyses lisibles et sûres.
- L'application travaille avec un rôle restreint, et la RLS isole les données de chaque client.
- Une sauvegarde n'existe vraiment que lorsque sa restauration a été testée.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ('single', 'Que se passe-t-il pour une CTE définie avec WITH à la fin de la requête ?', None, ["Elle disparaît : elle n'existe que pendant l'exécution de l'instruction", 'Elle est enregistrée comme une vue', "Elle devient une table temporaire jusqu'à la fin de la session", "Elle est conservée jusqu'au prochain ANALYZE"], [0], 'Une CTE est une requête nommée locale à une instruction. Pour réutiliser une requête, il faut créer une vue.'),
    ("single", "Pourquoi cette requête surestime-t-elle le nombre de commandes d'Inès (5 au lieu de 3) ?",
     "SELECT cl.nom, count(*)\nFROM clients cl\nJOIN commandes c ON c.client_id = cl.id\nJOIN lignes_commande l ON l.commande_id = c.id\nGROUP BY cl.nom;",
     ["count(*) compte les valeurs NULL", "La jointure avec lignes_commande produit une ligne par article",
      "Il manque un ORDER BY", "GROUP BY cl.nom regroupe plusieurs clients"], [1],
     "Après la jointure, chaque commande apparaît autant de fois qu'elle a de lignes. Il faut compter count(DISTINCT c.id) ou calculer les totaux par commande dans une CTE avant de joindre."),
    ("multiple", "Quelles parties sont nécessaires dans une CTE récursive ?", None,
     ["Le mot-clé WITH RECURSIVE", "Une partie initiale, puis UNION ou UNION ALL, puis une partie qui fait référence à la CTE",
      "Une clause LIMIT obligatoire", "Un index sur la colonne parent_id"], [0, 1],
     "Une CTE récursive s'écrit WITH RECURSIVE nom AS (initiale UNION ALL récursive). LIMIT et index ne sont pas obligatoires, même si une garde contre les cycles est prudente."),
    ('single', 'Quelle différence entre rank() et dense_rank() pour les valeurs 120, 120, 95 triées par ordre décroissant ?', None, ['rank : 1, 2, 3 ; dense_rank : 1, 1, 2', 'Aucune différence', 'rank : 1, 1, 2 ; dense_rank : 1, 1, 3', 'rank : 1, 1, 3 ; dense_rank : 1, 1, 2'], [3], 'Les deux donnent le même rang aux ex aequo. rank saute ensuite les rangs occupés (3), dense_rank continue sans trou (2). row_number donnerait 1, 2, 3.'),
    ('single', 'Pourquoi ne peut-on pas écrire WHERE row_number() OVER (...) = 1 ?', None, ["row_number n'existe pas en PostgreSQL", 'Il faut écrire HAVING', 'Les fonctions de fenêtrage sont calculées après le WHERE', "WHERE n'accepte que des colonnes"], [2], 'WHERE est évalué avant le calcul des fenêtres. On calcule le rang dans une sous-requête ou une CTE, puis on filtre dans la requête englobante.'),
    ("single", "Que calcule sum(total) OVER (PARTITION BY client_id ORDER BY passee_le) ?", None,
     ["Le total général de toutes les commandes", "Le total de chaque client, identique sur toutes ses lignes",
      "Le cumul des commandes de chaque client, dans l'ordre chronologique", "Le total de la commande précédente"], [2],
     "Avec ORDER BY, le cadre par défaut va du début de la partition à la ligne courante : on obtient un cumul. Sans ORDER BY, on obtiendrait le total du client sur chaque ligne."),
    ("true_false", "Une vue ordinaire stocke le résultat de sa requête et doit être rafraîchie.", None,
     ["Vrai", "Faux"], [1],
     "Une vue ne stocke rien : sa requête est exécutée à chaque utilisation. C'est la vue matérialisée qui stocke le résultat et se met à jour avec REFRESH MATERIALIZED VIEW."),
    ('single', 'Quelle condition faut-il remplir pour utiliser REFRESH MATERIALIZED VIEW CONCURRENTLY ?', None, ['La vue doit être vide', 'La vue doit utiliser security_invoker', 'La base doit être en lecture seule', 'La vue matérialisée doit avoir un index unique'], [3], "Le rafraîchissement concurrent compare l'ancien et le nouveau résultat ligne par ligne : il a besoin d'un index unique pour les identifier. Il laisse lire l'ancienne version pendant le calcul."),
    ('single', 'À quoi sert WITH CHECK OPTION sur une vue modifiable ?', None, ["À interdire d'écrire, à travers la vue, une ligne que la vue ne verrait plus", 'À vérifier la syntaxe de la vue', 'À rendre la vue accessible en lecture seule', 'À rafraîchir la vue automatiquement'], [0], "Sans l'option, un UPDATE peut faire sortir une ligne du périmètre de la vue. WITH CHECK OPTION refuse ces écritures."),
    ("single", "Par défaut, avec quels droits une vue lit-elle les tables sous-jacentes ?", None,
     ["Ceux de l'utilisateur qui interroge la vue", "Ceux du propriétaire de la vue",
      "Ceux du superutilisateur", "Aucun : il faut des droits sur chaque table"], [1],
     "Une vue s'exécute par défaut avec les droits de son propriétaire, ce qui peut contourner la RLS. L'option security_invoker = true (PostgreSQL 15+) utilise les droits de l'appelant."),
]

QUIZ_M4 = [
    ('single', 'Dans une transaction, une instruction échoue. Que se passe-t-il pour les instructions suivantes ?', None, ["Elles s'exécutent normalement", 'Seules les lectures sont acceptées', "Elles sont refusées jusqu'au ROLLBACK (ou ROLLBACK TO SAVEPOINT)", 'La transaction est validée automatiquement'], [2], "PostgreSQL marque la transaction comme abandonnée : toute instruction renvoie « current transaction is aborted » jusqu'à la fin de la transaction ou le retour à un point de sauvegarde."),
    ("single", "Quel est le niveau d'isolation par défaut de PostgreSQL ?", None,
     ["READ UNCOMMITTED", "READ COMMITTED", "REPEATABLE READ", "SERIALIZABLE"], [1],
     "READ COMMITTED est le niveau par défaut : chaque instruction voit les données validées au moment où elle commence."),
    ("true_false", "Grâce à MVCC, une lecture n'est jamais bloquée par une écriture en cours sur la même ligne.", None,
     ["Vrai", "Faux"], [0],
     "La lecture voit la version de la ligne visible dans son instantané. Seules deux écritures sur la même ligne s'attendent l'une l'autre."),
    ("multiple", "Quelles solutions évitent la mise à jour perdue sur un stock ?", None,
     ["UPDATE produits SET stock = stock - 1 WHERE id = 2 AND stock >= 1",
      "Lire le stock avec SELECT … FOR UPDATE avant de le modifier",
      "Lire le stock, calculer dans l'application, puis écrire la valeur calculée en READ COMMITTED",
      "Utiliser REPEATABLE READ et recommencer la transaction en cas d'erreur de sérialisation"], [0, 1, 3],
     "La mise à jour atomique calcule sur la valeur la plus récente ; FOR UPDATE verrouille la ligne ; REPEATABLE READ détecte le conflit. Lire puis écrire une valeur calculée en READ COMMITTED permet justement la mise à jour perdue."),
    ('single', "Que doit faire l'application quand elle reçoit une erreur de sérialisation (SQLSTATE 40001) ?", None, ["Ignorer l'erreur", 'Passer en READ UNCOMMITTED', 'Faire COMMIT malgré tout', 'Recommencer toute la transaction depuis le début'], [3], "L'erreur signale que la transaction ne peut pas être validée sans incohérence. Il faut l'annuler et la rejouer entièrement : la nouvelle tentative verra les données à jour."),
    ('single', 'Quelle volatilité déclarer pour une fonction qui lit des tables sans les modifier ?', None, ['IMMUTABLE', 'VOLATILE obligatoirement', 'STABLE', "Aucune, c'est interdit"], [2], "STABLE garantit le même résultat au sein d'une instruction, sans modification de la base. IMMUTABLE serait faux, car le contenu des tables peut changer d'une instruction à l'autre."),
    ('single', 'Dans une fonction PL/pgSQL, que provoque RAISE EXCEPTION ?', None, ["L'arrêt de la fonction et l'annulation de tout ce que l'instruction appelante a fait", "Un simple message d'information", 'La validation immédiate de la transaction', 'Un redémarrage du serveur'], [0], "RAISE EXCEPTION lève une erreur : la fonction s'interrompt et les modifications de l'instruction sont annulées. RAISE NOTICE se contente d'afficher un message."),
    ('single', 'Dans un trigger BEFORE UPDATE FOR EACH ROW, que se passe-t-il si la fonction renvoie NULL ?', None, ['La ligne est mise à jour avec des NULL', 'Le trigger est désactivé', 'Une erreur est levée', 'La mise à jour de cette ligne est annulée silencieusement'], [3], "Dans un trigger BEFORE de niveau ligne, renvoyer NULL saute l'opération pour la ligne, sans erreur. Il faut renvoyer NEW pour que l'écriture ait lieu."),
    ("multiple", "Quelles affirmations sur les triggers sont exactes ?", None,
     ["Un trigger AFTER peut modifier NEW avant l'écriture", "Dans un trigger sur INSERT, OLD vaut NULL",
      "Le trigger s'exécute dans la même transaction que l'instruction qui le déclenche",
      "WHEN (OLD.statut IS DISTINCT FROM NEW.statut) évite des déclenchements inutiles"], [1, 2, 3],
     "Seul un trigger BEFORE peut modifier NEW avant l'écriture. OLD est NULL pour un INSERT, le trigger partage la transaction (une exception annule tout) et WHEN filtre les déclenchements."),
    ("single", "Qu'est-ce qu'une procédure (CREATE PROCEDURE) permet de faire qu'une fonction ne permet pas ?", None,
     ["Renvoyer une valeur", "Valider la transaction avec COMMIT dans son corps",
      "Être écrite en PL/pgSQL", "Lire des tables"], [1],
     "Appelée avec CALL hors d'une transaction explicite, une procédure peut faire COMMIT, par exemple pour traiter de gros volumes par lots. Une fonction s'exécute toujours dans la transaction de l'appelant."),
]

QUIZ_M5 = [
    ('single', 'Dans PostgreSQL, quelle est la différence entre un utilisateur et un groupe ?', None, ['Ce sont deux objets totalement différents', 'Un utilisateur est forcément superutilisateur', 'Un groupe ne peut pas recevoir de privilèges', "Ce sont des rôles ; un utilisateur a l'attribut LOGIN"], [3], 'Tout est rôle. Un rôle LOGIN peut se connecter ; un rôle NOLOGIN sert de groupe dont on transmet les droits avec GRANT groupe TO utilisateur.'),
    ('single', 'Un rôle a SELECT sur une table mais obtient « permission denied for schema compta ». Que manque-t-il ?', None, ['Le droit USAGE sur le schéma compta', 'Le droit CONNECT sur la table', "L'attribut SUPERUSER", 'Un index sur la table'], [0], "Pour atteindre un objet d'un schéma, il faut le droit USAGE sur ce schéma, en plus du droit sur l'objet lui-même."),
    ("multiple", "Quelles affirmations sur la Row Level Security sont exactes ?", None,
     ["Une table avec RLS activée et sans politique ne montre aucune ligne aux rôles ordinaires",
      "Le propriétaire de la table y est soumis par défaut",
      "Les superutilisateurs l'ignorent",
      "WITH CHECK contrôle les lignes insérées ou modifiées"], [0, 2, 3],
     "Sans politique, l'accès est refusé par défaut. Le propriétaire n'est soumis à la RLS qu'avec FORCE ROW LEVEL SECURITY ; superutilisateurs et rôles BYPASSRLS l'ignorent toujours ; WITH CHECK valide les nouvelles lignes."),
    ('single', 'Dans une politique, à quoi sert la clause USING ?', None, ["À choisir l'index utilisé", 'À indiquer le rôle propriétaire', 'À définir quelles lignes existantes sont visibles ou modifiables', 'À valider uniquement les nouvelles lignes insérées'], [2], 'USING filtre les lignes existantes (lecture, mise à jour, suppression). WITH CHECK contrôle les lignes écrites par INSERT ou UPDATE.'),
    ("single", "Pourquoi utiliser \\password dans psql plutôt que ALTER ROLE … PASSWORD 'secret' ?", None,
     ["\\password est plus rapide", "Le mot de passe n'apparaît ni dans l'historique ni dans les journaux du serveur",
      "ALTER ROLE ne fonctionne pas", "\\password crée aussi le rôle"], [1],
     "\\password chiffre le mot de passe côté client avant l'envoi. Un ALTER ROLE avec le mot de passe en clair peut se retrouver dans l'historique de psql ou les journaux."),
    ('single', 'Quel format de pg_dump permet une restauration sélective et parallèle avec pg_restore, dans un seul fichier compressé ?', None, ['-Fc (custom)', '-Fp (texte)', '--schema-only', '--globals-only'], [0], "Le format custom (-Fc) est compressé et se restaure avec pg_restore, qui permet de choisir des objets (-t) et de paralléliser (-j). Le format texte se rejoue d'un bloc avec psql."),
    ("true_false", "pg_dump sauvegarde aussi les rôles et leurs mots de passe.", None,
     ["Vrai", "Faux"], [1],
     "Les rôles sont des objets globaux du serveur, partagés entre les bases. pg_dump ne sauvegarde qu'une base : il faut pg_dumpall --globals-only pour les rôles."),
    ('single', "Pendant un pg_dump, l'application continue d'écrire. Que contient la sauvegarde ?", None, ["Un mélange incohérent d'anciennes et de nouvelles données", 'Rien : pg_dump bloque les écritures', 'Uniquement les données écrites pendant la sauvegarde', 'Un état cohérent de la base au début de la sauvegarde'], [3], 'pg_dump lit toutes les tables dans un même instantané MVCC : la copie est cohérente, sans bloquer les lectures ni les écritures.'),
    ("multiple", "Quelles pratiques font partie d'une bonne stratégie de sauvegarde ?", None,
     ["Tester régulièrement la restauration", "Conserver une copie hors site",
      "Écrire le mot de passe dans le script de sauvegarde", "Surveiller le résultat des sauvegardes automatiques"], [0, 1, 3],
     "Une sauvegarde non testée n'est pas fiable, une copie hors site protège des sinistres et la surveillance détecte les échecs. Un mot de passe dans un script est une faille : utilisez ~/.pgpass en 600 ou une authentification sans secret stocké."),
    ('single', "Une boutique ne peut pas perdre plus de quelques minutes de commandes. Que faut-il en plus d'un pg_dump quotidien ?", None, ['Rien, le dump quotidien suffit', 'Un second pg_dump chaque semaine', 'Une sauvegarde physique avec archivage continu des WAL', 'Une vue matérialisée des commandes'], [2], "Un dump quotidien peut faire perdre jusqu'à une journée. L'archivage continu des WAL, avec une sauvegarde physique, permet de restaurer jusqu'à un instant précis (Point-In-Time Recovery)."),
]
