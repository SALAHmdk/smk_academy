"""Contenu de la formation « Oracle et PL/SQL » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content oracle_sql --json`
le transforme en content/build/oracle-sql.json.

Oracle n'est pas disponible dans l'environnement de rédaction : aucun bloc SQL ou PL/SQL n'a été
exécuté sur Oracle. Les résultats de requêtes affichés (données de la base RH de la leçon 1) ont
été recalculés avec un autre moteur SQL sur les mêmes données ; la syntaxe Oracle a été relue à la main.

Markdown : ```sql pour le SQL Oracle, ```plsql pour les blocs PL/SQL, ```text pour les résultats,
```solution-sql / ```solution-plsql / ```solution-text pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("oracle_sql_m3_m5", _Path(__file__).with_name("oracle_sql_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "oracle-sql",
    "title": "Oracle et PL/SQL",
    "subtitle": "Bases Oracle et programmation PL/SQL.",
    "description": (
        "Découvrez les spécificités d'Oracle Database : schémas, types de données, séquences, "
        "dictionnaire de données et SQL avancé (requêtes hiérarchiques, fonctions analytiques, MERGE). "
        "Apprenez ensuite à programmer en PL/SQL : blocs, curseurs, exceptions, procédures, fonctions, "
        "packages et déclencheurs. La formation se termine par les performances, la sécurité et un "
        "mini-projet de gestion des congés, avec un quiz noté sur 20 à la fin de chaque module."
    ),
    "category": "Bases de données",
    "category_slug": "bases-de-donnees",
    "topic": "Oracle",
    "cover_label": "Or",
    "level": "avance",
    "duration_minutes": 720,
    "objectives": [
        "Écrire des requêtes Oracle",
        "Programmer en PL/SQL",
        "Créer procédures et déclencheurs",
    ],
    "prerequisites": [
        "SQL pour débutants",
    ],
    "status": "published",
    "is_premium": False,
    "position": 29,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir Oracle Database
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Oracle Database en quelques mots

**Oracle Database** est un SGBD relationnel (système de gestion de bases de données) édité par la société Oracle. Il est très présent dans les grandes organisations : banques, assurances, administrations, industrie. Vous y retrouverez tout le SQL que vous connaissez déjà (`SELECT`, jointures, `GROUP BY`…), avec en plus :

- des **types et fonctions propres** à Oracle (`VARCHAR2`, `NUMBER`, `NVL`, `DECODE`, `TO_DATE`…) ;
- des extensions SQL puissantes : requêtes hiérarchiques, fonctions analytiques, `MERGE` ;
- **PL/SQL** (*Procedural Language/SQL*), un langage de programmation exécuté *dans* la base : variables, conditions, boucles, procédures, déclencheurs.

> Cette formation suppose que vous maîtrisez les bases de SQL (formation « SQL pour débutants »). Les notions générales ne sont pas réexpliquées ; l'accent est mis sur ce qu'Oracle fait différemment.

## Instance, base et conteneurs

Deux mots reviennent sans cesse dans la documentation Oracle :

| Terme | Ce que c'est |
|---|---|
| **Base de données** (*database*) | les fichiers sur disque : fichiers de données, fichiers de contrôle, journaux de reprise (*redo logs*) |
| **Instance** | ce qui tourne en mémoire : une zone partagée (la **SGA**, *System Global Area*) et des processus d'arrière-plan |

L'instance « ouvre » la base : elle lit et écrit les fichiers pour le compte des utilisateurs connectés.

Depuis Oracle 12c, l'architecture est **mutualisée** (*multitenant*) : une base conteneur (**CDB**) héberge une ou plusieurs bases « enfichables » (**PDB**, *pluggable database*). Une application travaille en pratique dans une PDB, qui se comporte pour elle comme une base indépendante. Le nom du **service** de connexion à cette PDB dépend de votre installation.

## Utilisateur = schéma

C'est la première vraie différence avec PostgreSQL ou MySQL : dans Oracle, **un utilisateur et son schéma sont la même chose**. Créer l'utilisateur `RH` crée automatiquement le schéma `RH`, c'est-à-dire l'ensemble des objets qui lui appartiennent : tables, vues, séquences, index, procédures, packages, déclencheurs…

Un objet se désigne par `schéma.objet` :

```sql
SELECT nom FROM rh.departements;
```

Si vous êtes connecté en tant que `RH`, le préfixe est inutile : `SELECT nom FROM departements;`.

Les données sont rangées dans des **tablespaces**, des espaces de stockage logiques eux-mêmes constitués de fichiers de données. Un utilisateur a un tablespace par défaut et un **quota** d'espace sur ce tablespace.

## Les outils

| Outil | Usage |
|---|---|
| **SQL*Plus** | client en ligne de commande historique, fourni avec Oracle |
| **SQLcl** | client en ligne de commande plus moderne, compatible avec les commandes SQL*Plus |
| **SQL Developer** | environnement graphique gratuit : navigation dans les schémas, éditeur, débogueur PL/SQL |

Pour pratiquer, deux solutions gratuites : installer l'édition **Oracle Database Free** sur votre poste (ou dans un conteneur), ou utiliser le service en ligne **Oracle Live SQL** depuis un navigateur. Les conditions d'accès et les versions proposées évoluent : vérifiez-les sur le site d'Oracle.

## La table DUAL

En Oracle, un `SELECT` a traditionnellement besoin d'une clause `FROM`. Pour calculer une expression qui ne dépend d'aucune table, on interroge **`DUAL`**, une table spéciale d'une seule ligne et d'une seule colonne :

```sql
SELECT 6 * 7 AS reponse FROM DUAL;
```

```text
REPONSE
-------
42
```

```sql
SELECT SYSDATE, USER FROM DUAL;
-- SYSDATE : date et heure du serveur ; USER : utilisateur connecté (par exemple RH)
```

Remarquez l'en-tête `REPONSE` en majuscules : Oracle range les noms non entourés de guillemets **en majuscules**. Les versions récentes (23ai et suivantes) acceptent `SELECT 6 * 7;` sans `FROM`, mais `FROM DUAL` fonctionne partout : c'est l'écriture utilisée dans cette formation.

## Transactions : rien n'est définitif sans COMMIT

Dans SQL*Plus, SQLcl et SQL Developer, les modifications (`INSERT`, `UPDATE`, `DELETE`) ne sont **pas validées automatiquement** par défaut : il faut `COMMIT` pour les rendre définitives et visibles des autres sessions, ou `ROLLBACK` pour les annuler.

> Piège classique : les ordres de définition (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`…) provoquent un **COMMIT implicite**, avant et après leur exécution. Un `CREATE TABLE` exécuté au milieu de vos modifications valide donc tout ce qui précède.

## La base de la formation : le schéma RH

Toute la formation utilise la base des ressources humaines d'une entreprise fictive : des départements et des employés. Chaque employé a un **manager** (`manager_id`), lui-même employé : c'est cette relation qui servira aux requêtes hiérarchiques.

```sql
CREATE TABLE departements (
  dept_id  NUMBER(4)     CONSTRAINT pk_departements PRIMARY KEY,
  nom      VARCHAR2(40)  NOT NULL,
  ville    VARCHAR2(40)  NOT NULL
);

CREATE TABLE employes (
  emp_id         NUMBER(6)     CONSTRAINT pk_employes PRIMARY KEY,
  prenom         VARCHAR2(30)  NOT NULL,
  nom            VARCHAR2(30)  NOT NULL,
  email          VARCHAR2(60)  CONSTRAINT uq_employes_email UNIQUE,
  poste          VARCHAR2(40)  NOT NULL,
  salaire        NUMBER(8,2)   NOT NULL CONSTRAINT ck_employes_salaire CHECK (salaire > 0),
  commission     NUMBER(8,2),
  date_embauche  DATE          NOT NULL,
  manager_id     NUMBER(6)     CONSTRAINT fk_employes_manager REFERENCES employes (emp_id),
  dept_id        NUMBER(4)     NOT NULL CONSTRAINT fk_employes_dept REFERENCES departements (dept_id)
);

INSERT INTO departements VALUES (10, 'Direction', 'Paris');
INSERT INTO departements VALUES (20, 'Informatique', 'Lyon');
INSERT INTO departements VALUES (30, 'Commercial', 'Paris');
INSERT INTO departements VALUES (40, 'Ressources humaines', 'Lille');
INSERT INTO departements VALUES (50, 'Juridique', 'Nantes');

INSERT INTO employes VALUES (1, 'Claire', 'Fontaine', 'claire.fontaine@exemple.fr', 'Directrice générale', 9500, NULL, DATE '2015-03-02', NULL, 10);
INSERT INTO employes VALUES (2, 'Hugo', 'Lemaire', 'hugo.lemaire@exemple.fr', 'DSI', 7200, NULL, DATE '2016-09-12', 1, 20);
INSERT INTO employes VALUES (3, 'Nadia', 'Cherif', 'nadia.cherif@exemple.fr', 'Directrice commerciale', 6800, NULL, DATE '2017-01-16', 1, 30);
INSERT INTO employes VALUES (4, 'Sarah', 'Lambert', 'sarah.lambert@exemple.fr', 'Responsable RH', 5200, NULL, DATE '2016-04-04', 1, 40);
INSERT INTO employes VALUES (5, 'Inès', 'Moreau', 'ines.moreau@exemple.fr', 'Cheffe de projet', 4800, NULL, DATE '2018-11-19', 2, 20);
INSERT INTO employes VALUES (6, 'Thomas', 'Girard', 'thomas.girard@exemple.fr', 'Développeur', 4200, NULL, DATE '2019-05-06', 5, 20);
INSERT INTO employes VALUES (7, 'Camille', 'Roux', 'camille.roux@exemple.fr', 'Développeuse', 4200, NULL, DATE '2024-01-08', 5, 20);
INSERT INTO employes VALUES (8, 'Julien', 'Petit', 'julien.petit@exemple.fr', 'Administrateur systèmes', 3900, NULL, DATE '2021-02-01', 2, 20);
INSERT INTO employes VALUES (9, 'Léa', 'Garnier', 'lea.garnier@exemple.fr', 'Commerciale', 3500, 500, DATE '2020-06-15', 3, 30);
INSERT INTO employes VALUES (10, 'Mehdi', 'Bouaziz', 'mehdi.bouaziz@exemple.fr', 'Commercial', 3500, 300, DATE '2022-03-07', 3, 30);
INSERT INTO employes VALUES (11, 'Paul', 'Robin', 'paul.robin@exemple.fr', 'Chargé de recrutement', 3200, NULL, DATE '2023-09-04', 4, 40);

COMMIT;
```

Quelques remarques sur ce script :

- `DATE '2015-03-02'` est un **littéral de date** à la norme ANSI : il ne dépend d'aucun paramètre de langue, contrairement à une chaîne comme `'02/03/2015'`.
- Un `INSERT … VALUES` n'insère qu'**une ligne** à la fois dans les versions antérieures à 23ai : d'où une instruction par ligne.
- Les contraintes portent un **nom explicite** (`pk_employes`, `fk_employes_dept`…). Sans nom, Oracle en génère un du type `SYS_C0012345`, bien moins parlant dans un message d'erreur.
- Les employés sont insérés dans l'ordre hiérarchique : le manager de chacun existe déjà au moment de l'insertion, la clé étrangère `fk_employes_manager` est donc respectée.
- Le département 50 (Juridique) n'a aucun employé : il servira pour les jointures externes.

Voici l'organigramme correspondant :

| emp_id | Employé | Poste | Manager | Département |
|---|---|---|---|---|
| 1 | Claire Fontaine | Directrice générale | — | Direction |
| 2 | Hugo Lemaire | DSI | Claire | Informatique |
| 3 | Nadia Cherif | Directrice commerciale | Claire | Commercial |
| 4 | Sarah Lambert | Responsable RH | Claire | Ressources humaines |
| 5 | Inès Moreau | Cheffe de projet | Hugo | Informatique |
| 6 | Thomas Girard | Développeur | Inès | Informatique |
| 7 | Camille Roux | Développeuse | Inès | Informatique |
| 8 | Julien Petit | Administrateur systèmes | Hugo | Informatique |
| 9 | Léa Garnier | Commerciale | Nadia | Commercial |
| 10 | Mehdi Bouaziz | Commercial | Nadia | Commercial |
| 11 | Paul Robin | Chargé de recrutement | Sarah | Ressources humaines |

Les résultats de requêtes affichés dans la formation sont présentés sous forme de tableau simplifié ; la mise en forme exacte dépend de l'outil (SQL*Plus, SQL Developer…).

## À retenir

- Une **instance** (mémoire et processus) ouvre une **base** (fichiers) ; depuis 12c, on travaille dans une **PDB** hébergée par une CDB.
- Dans Oracle, **utilisateur = schéma** ; un objet se désigne par `schéma.objet`.
- `DUAL` est une table d'une ligne qui sert à évaluer des expressions.
- Les noms non entourés de guillemets sont stockés **en majuscules**.
- Pas de validation automatique : `COMMIT` ou `ROLLBACK` ; les ordres DDL valident implicitement la transaction.

## Exercices

### Exercice 1 — Calculer avec DUAL

Affichez, en une seule requête, le nombre de minutes dans une semaine (colonne `minutes_semaine`) et le nom de l'utilisateur connecté (colonne `moi`).

```solution-sql
SELECT 7 * 24 * 60 AS minutes_semaine,
       USER        AS moi
FROM DUAL;
-- MINUTES_SEMAINE : 10080 ; MOI : votre nom d'utilisateur, en majuscules (par exemple RH)
```

### Exercice 2 — Lire l'organigramme

Sans écrire de requête, en vous aidant du tableau : qui est le manager du manager de Thomas Girard ? Combien de personnes travaillent, directement ou indirectement, sous la responsabilité de Hugo Lemaire ?

```solution-text
- Le manager de Thomas (6) est Inès Moreau (5), dont le manager est Hugo Lemaire (2).
- Sous Hugo : Inès et Julien directement, puis Thomas et Camille via Inès, soit 4 personnes.
Vous apprendrez à obtenir ces réponses par une requête hiérarchique (CONNECT BY) au module 2.
```

### Exercice 3 — Transaction et DDL

Une session exécute dans l'ordre : `INSERT` d'un département 60, `CREATE TABLE essai (x NUMBER)`, puis `ROLLBACK`. Le département 60 existe-t-il encore ? Pourquoi ?

```solution-text
Oui. Le CREATE TABLE est un ordre DDL : il provoque un COMMIT implicite avant de s'exécuter,
ce qui valide l'INSERT du département 60. Le ROLLBACK final n'a plus rien à annuler
(la table ESSAI, elle, existe aussi : un DDL ne s'annule pas par ROLLBACK).
```
"""

M1_L2 = r"""
## Les types de données Oracle

Oracle possède ses propres types, qu'il faut connaître pour lire et créer des tables :

| Type | Contenu | Remarques |
|---|---|---|
| `VARCHAR2(n)` | texte de longueur variable | **le** type texte d'Oracle ; limite usuelle 4 000 octets |
| `CHAR(n)` | texte de longueur fixe | complété par des espaces : à réserver aux codes de taille fixe |
| `NUMBER(p, s)` | nombre exact, `p` chiffres dont `s` après la virgule | `NUMBER` seul : précision maximale |
| `INTEGER` | entier | synonyme de `NUMBER(38)` |
| `DATE` | date **et heure** à la seconde | pas de type « date seule » |
| `TIMESTAMP` | date et heure avec fractions de seconde | variante `TIMESTAMP WITH TIME ZONE` |
| `CLOB` / `BLOB` | grand texte / grand objet binaire | documents, images |

### VARCHAR2 et la longueur

`VARCHAR2(30)` signifie par défaut « 30 **octets** ». Avec un jeu de caractères comme UTF-8, une lettre accentuée occupe plusieurs octets : `'Inès'` fait 4 caractères mais 5 octets. Pour raisonner en caractères, précisez-le :

```sql
CREATE TABLE villes (nom VARCHAR2(30 CHAR));
```

> Oracle accepte aussi le mot `VARCHAR`, mais il recommande `VARCHAR2` : utilisez toujours ce dernier.

### La chaîne vide est NULL

C'est la particularité Oracle la plus surprenante : **une chaîne vide `''` est traitée comme `NULL`**.

```sql
SELECT CASE WHEN '' IS NULL THEN 'vide = NULL' ELSE 'différent' END AS test
FROM DUAL;
```

```text
TEST
-----------
vide = NULL
```

Conséquence : une colonne `VARCHAR2 NOT NULL` refuse la chaîne vide, et `WHERE email = ''` ne trouve jamais rien (on compare à `NULL`). Écrivez `WHERE email IS NULL`.

### NUMBER(p, s)

`salaire NUMBER(8,2)` accepte 8 chiffres au total, dont 2 décimales : jusqu'à 999 999,99.

- Une valeur avec trop de décimales est **arrondie** à l'échelle : `1234.567` est stocké `1234.57`.
- Une valeur avec trop de chiffres avant la virgule est **refusée** (erreur ORA-01438).

Pour l'argent, `NUMBER(p, s)` est le bon choix : il est exact, contrairement aux types à virgule flottante `BINARY_FLOAT` et `BINARY_DOUBLE`.

### DATE contient l'heure

Une valeur `DATE` contient toujours une heure, minuit par défaut. `SYSDATE` renvoie la date **et l'heure** courantes : comparer `date_embauche = SYSDATE` ne fonctionne donc presque jamais. Vous verrez au module 2 comment tronquer une date avec `TRUNC`.

## Les contraintes

Les contraintes d'intégrité sont celles du SQL standard :

| Contrainte | Rôle |
|---|---|
| `PRIMARY KEY` | identifiant unique et non NULL |
| `UNIQUE` | pas de doublon (plusieurs NULL autorisés) |
| `NOT NULL` | valeur obligatoire |
| `CHECK (condition)` | règle sur la valeur |
| `REFERENCES table (col)` | clé étrangère |

Pour les clés étrangères, Oracle propose `ON DELETE CASCADE` (supprimer les lignes enfants avec le parent) et `ON DELETE SET NULL` ; il n'existe **pas** d'`ON UPDATE CASCADE`.

Nommez vos contraintes et ajoutez-les après coup avec `ALTER TABLE` :

```sql
ALTER TABLE employes
  ADD CONSTRAINT ck_employes_commission CHECK (commission >= 0);
```

## Générer des identifiants : les séquences

Historiquement, Oracle n'avait pas de colonne auto-incrémentée : on utilise une **séquence**, un objet indépendant qui distribue des nombres croissants.

```sql
CREATE SEQUENCE seq_employes
  START WITH 12
  INCREMENT BY 1
  NOCACHE;

INSERT INTO employes (emp_id, prenom, nom, email, poste, salaire, date_embauche, manager_id, dept_id)
VALUES (seq_employes.NEXTVAL, 'Lina', 'Aubert', 'lina.aubert@exemple.fr', 'Juriste', 4000,
        DATE '2026-11-02', 1, 50);

SELECT seq_employes.CURRVAL FROM DUAL;
-- 12 : la dernière valeur obtenue par VOTRE session

ROLLBACK;
-- On annule l'insertion : la base de la formation garde ses 11 employés.
-- Le numéro 12 est perdu : le prochain NEXTVAL donnera 13.
```

- `NEXTVAL` fournit la valeur suivante ; `CURRVAL` redonne la dernière valeur obtenue **dans la session**, et provoque une erreur si `NEXTVAL` n'a pas encore été appelé dans cette session.
- Une valeur consommée n'est **jamais rendue** : après un `ROLLBACK`, le numéro 12 est perdu. Les séquences garantissent l'unicité, pas l'absence de trous.
- Par défaut, une séquence garde en mémoire un lot de valeurs (`CACHE`) ; un redémarrage peut faire « sauter » des numéros. `NOCACHE` limite ce phénomène, au prix de performances moindres.

Depuis 12c, une séquence peut servir de **valeur par défaut** de colonne :

```sql
CREATE SEQUENCE seq_projets;

CREATE TABLE projets (
  projet_id  NUMBER DEFAULT seq_projets.NEXTVAL CONSTRAINT pk_projets PRIMARY KEY,
  libelle    VARCHAR2(80) NOT NULL
);
```

## Les colonnes IDENTITY (12c et plus)

Plus simple encore, une colonne **IDENTITY** crée et utilise une séquence interne :

```sql
CREATE TABLE formations_internes (
  formation_id  NUMBER GENERATED ALWAYS AS IDENTITY CONSTRAINT pk_formations_internes PRIMARY KEY,
  titre         VARCHAR2(80)  NOT NULL,
  duree_jours   NUMBER(3)     NOT NULL CONSTRAINT ck_fi_duree CHECK (duree_jours > 0),
  cout          NUMBER(8,2)   DEFAULT 0 NOT NULL
);

INSERT INTO formations_internes (titre, duree_jours, cout) VALUES ('Management d''équipe', 2, 1200);
INSERT INTO formations_internes (titre, duree_jours) VALUES ('Sécurité informatique', 1);
COMMIT;
```

Notez au passage l'**apostrophe doublée** dans `'Management d''équipe'` : c'est ainsi qu'on écrit une apostrophe à l'intérieur d'une chaîne SQL.

Trois variantes existent :

| Clause | Comportement |
|---|---|
| `GENERATED ALWAYS AS IDENTITY` | Oracle fournit **toujours** la valeur ; fournir une valeur explicite est une erreur |
| `GENERATED BY DEFAULT AS IDENTITY` | valeur générée seulement si la colonne est absente de l'`INSERT` |
| `GENERATED BY DEFAULT ON NULL AS IDENTITY` | idem, et aussi quand on fournit explicitement `NULL` |

> `ALWAYS` protège contre les identifiants saisis à la main ; `BY DEFAULT` facilite les reprises de données où l'on veut conserver des identifiants existants.

## Modifier une table

```sql
ALTER TABLE formations_internes ADD (lieu VARCHAR2(40));        -- ajouter une colonne
ALTER TABLE formations_internes MODIFY (titre VARCHAR2(120));   -- agrandir une colonne
ALTER TABLE formations_internes DROP COLUMN lieu;               -- supprimer une colonne
```

Rappel : chacun de ces ordres valide implicitement la transaction en cours.

## À retenir

- `VARCHAR2` pour le texte (en octets par défaut, `CHAR` pour raisonner en caractères), `NUMBER(p, s)` pour les nombres exacts, `DATE` pour date **et** heure.
- En Oracle, `''` est `NULL` : testez toujours avec `IS NULL`.
- Les séquences (`NEXTVAL`, `CURRVAL`) garantissent l'unicité, pas la continuité.
- Depuis 12c : `GENERATED … AS IDENTITY` et `DEFAULT seq.NEXTVAL`.
- Nommez vos contraintes ; pas d'`ON UPDATE CASCADE` en Oracle.

## Exercices

### Exercice 1 — Table des compétences

Créez une table `competences` avec un identifiant `IDENTITY` toujours généré, un libellé obligatoire et unique de 50 caractères (et non octets), et un niveau entier compris entre 1 et 5. Insérez deux compétences.

```solution-sql
CREATE TABLE competences (
  competence_id  NUMBER GENERATED ALWAYS AS IDENTITY CONSTRAINT pk_competences PRIMARY KEY,
  libelle        VARCHAR2(50 CHAR) NOT NULL CONSTRAINT uq_competences_libelle UNIQUE,
  niveau         NUMBER(1) NOT NULL CONSTRAINT ck_competences_niveau CHECK (niveau BETWEEN 1 AND 5)
);

INSERT INTO competences (libelle, niveau) VALUES ('PL/SQL', 4);
INSERT INTO competences (libelle, niveau) VALUES ('Négociation', 3);
COMMIT;
```

### Exercice 2 — Prévoir le comportement

Pour chaque instruction, indiquez si elle réussit, en supposant la table `formations_internes` ci-dessus :

1. `INSERT INTO formations_internes (formation_id, titre, duree_jours) VALUES (100, 'Excel', 1);`
2. `INSERT INTO formations_internes (titre, duree_jours) VALUES ('', 2);`
3. `INSERT INTO formations_internes (titre, duree_jours, cout) VALUES ('Anglais', 3, 999.999);`

```solution-text
1. Échec : la colonne est GENERATED ALWAYS, on ne peut pas fournir de valeur explicite.
2. Échec : '' est NULL en Oracle, et la colonne titre est NOT NULL.
3. Réussite : cout est NUMBER(8,2), la valeur est arrondie à 1000 (999.999 arrondi à 2 décimales
   donne 1000.00), qui tient dans 8 chiffres.
```

### Exercice 3 — Séquence et trous

Une session appelle trois fois `seq_employes.NEXTVAL` dans des `INSERT`, puis fait `ROLLBACK`. Une autre session insère ensuite un employé avec `NEXTVAL`. Les numéros sont-ils réutilisés ?

```solution-text
Non. Une valeur de séquence consommée n'est jamais rendue, même après ROLLBACK :
l'employé suivant recevra un numéro plus grand, et la table présentera un « trou ».
C'est normal : un identifiant technique doit être unique, pas continu. Si la numérotation
continue est une exigence métier (numéros de facture), elle se gère autrement.
```
"""

M1_L3 = r"""
## Une base qui se décrit elle-même

Oracle enregistre la description de tous ses objets (tables, colonnes, contraintes, index, procédures, utilisateurs, privilèges…) dans le **dictionnaire de données**. Vous l'interrogez avec de simples `SELECT` sur des vues prêtes à l'emploi. C'est l'outil quotidien du développeur et de l'administrateur : « quelles colonnes a cette table ? », « pourquoi ma procédure est-elle invalide ? », « qui a le droit de lire cette table ? ».

## Trois familles de vues : USER_, ALL_, DBA_

La plupart des vues existent en trois versions, selon leur préfixe :

| Préfixe | Contenu | Exemple |
|---|---|---|
| `USER_` | les objets **dont vous êtes propriétaire** (votre schéma) | `USER_TABLES` |
| `ALL_` | les objets **auxquels vous avez accès** (les vôtres et ceux d'autres schémas) | `ALL_TABLES` |
| `DBA_` | **tous** les objets de la base (privilège d'administration nécessaire) | `DBA_TABLES` |

Les vues `ALL_` et `DBA_` ont une colonne `OWNER` (le schéma propriétaire) que les vues `USER_` n'ont pas, puisque le propriétaire, c'est vous.

> La vue `DICTIONARY` (synonyme `DICT`) liste toutes les vues du dictionnaire avec un commentaire : `SELECT table_name, comments FROM dictionary WHERE table_name LIKE 'USER_%';`.

## Les noms sont en majuscules

Oracle stocke les noms non entourés de guillemets **en majuscules**. Dans le dictionnaire, la table `employes` s'appelle donc `EMPLOYES` :

```sql
SELECT table_name FROM user_tables WHERE table_name = 'employes';   -- aucune ligne
SELECT table_name FROM user_tables WHERE table_name = 'EMPLOYES';   -- une ligne
```

> Si vous créez une table avec des guillemets, `CREATE TABLE "Employes" (…)`, le nom est conservé tel quel et il faudra **toujours** écrire `"Employes"` avec guillemets. Évitez cette pratique.

## Décrire une table

La commande `DESCRIBE` (ou `DESC`) de SQL*Plus, SQLcl et SQL Developer affiche les colonnes d'une table :

```sql
DESC employes
```

Ce n'est pas une instruction SQL mais une commande de l'outil. L'équivalent SQL passe par `USER_TAB_COLUMNS` :

```sql
SELECT column_name, data_type, data_length, data_precision, data_scale, nullable
FROM user_tab_columns
WHERE table_name = 'DEPARTEMENTS'
ORDER BY column_id;
```

```text
COLUMN_NAME | DATA_TYPE | DATA_LENGTH | DATA_PRECISION | DATA_SCALE | NULLABLE
------------+-----------+-------------+----------------+------------+---------
DEPT_ID     | NUMBER    | 22          | 4              | 0          | N
NOM         | VARCHAR2  | 40          |                |            | N
VILLE       | VARCHAR2  | 40          |                |            | N
```

`DATA_LENGTH` vaut 22 pour un `NUMBER` : c'est la taille maximale de stockage interne, en octets. Pour un `NUMBER`, ce sont `DATA_PRECISION` et `DATA_SCALE` qui comptent.

## Les contraintes

`USER_CONSTRAINTS` décrit les contraintes, avec un code de type :

| `CONSTRAINT_TYPE` | Signification |
|---|---|
| `P` | clé primaire (*primary key*) |
| `U` | unicité |
| `R` | clé étrangère (*referential*) |
| `C` | `CHECK` (et aussi `NOT NULL`, qui est une contrainte `CHECK` pour Oracle) |

```sql
SELECT constraint_name, constraint_type, r_constraint_name, status
FROM user_constraints
WHERE table_name = 'EMPLOYES'
  AND constraint_type IN ('P', 'U', 'R')
ORDER BY constraint_name;
```

```text
CONSTRAINT_NAME     | CONSTRAINT_TYPE | R_CONSTRAINT_NAME | STATUS
--------------------+-----------------+-------------------+--------
FK_EMPLOYES_DEPT    | R               | PK_DEPARTEMENTS   | ENABLED
FK_EMPLOYES_MANAGER | R               | PK_EMPLOYES       | ENABLED
PK_EMPLOYES         | P               |                   | ENABLED
UQ_EMPLOYES_EMAIL   | U               |                   | ENABLED
```

`R_CONSTRAINT_NAME` désigne la contrainte (clé primaire ou unique) **référencée** par la clé étrangère. Les colonnes concernées se trouvent dans `USER_CONS_COLUMNS`. Les noms explicites choisis à la leçon 1 rendent ce résultat lisible : sans eux, vous verriez des `SYS_C…`.

## Les objets et leur état

`USER_OBJECTS` liste tous les objets du schéma, quel que soit leur type :

```sql
SELECT object_type, COUNT(*) AS nb
FROM user_objects
GROUP BY object_type
ORDER BY object_type;
```

Sa colonne `STATUS` vaut `VALID` ou `INVALID`. Une procédure devient invalide quand elle ne compile pas, ou quand un objet dont elle dépend a été modifié ; Oracle tente de la recompiler à sa prochaine utilisation. Pour trouver les objets invalides et leurs erreurs :

```sql
SELECT object_name, object_type
FROM user_objects
WHERE status = 'INVALID';

SELECT name, type, line, position, text
FROM user_errors
ORDER BY name, sequence;
```

D'autres vues utiles, que vous rencontrerez au fil de la formation :

| Vue | Contenu |
|---|---|
| `USER_INDEXES`, `USER_IND_COLUMNS` | index et colonnes indexées |
| `USER_SEQUENCES` | séquences (dernière valeur, pas, cache) |
| `USER_SOURCE` | code source des procédures, fonctions, packages, déclencheurs |
| `USER_TRIGGERS` | déclencheurs |
| `USER_VIEWS` | texte des vues |
| `USER_TAB_PRIVS`, `USER_ROLE_PRIVS`, `USER_SYS_PRIVS` | privilèges et rôles |

Les vues dites **dynamiques**, préfixées `V$` (`V$SESSION`, `V$SQL`…), décrivent l'activité de l'instance en temps réel ; leur accès demande des privilèges particuliers.

## Documenter avec des commentaires

Un commentaire attaché à une table ou à une colonne est stocké dans le dictionnaire et visible par tous les outils :

```sql
COMMENT ON TABLE employes IS 'Salariés de l''entreprise, un par ligne';
COMMENT ON COLUMN employes.commission IS 'Commission mensuelle des commerciaux, en euros';

SELECT column_name, comments
FROM user_col_comments
WHERE table_name = 'EMPLOYES' AND comments IS NOT NULL;
```

## Schémas, synonymes et utilisateur courant

Pour savoir qui vous êtes et dans quel schéma vous travaillez :

```sql
SELECT USER,
       SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AS schema_courant
FROM DUAL;
```

Un utilisateur applicatif `APP` qui doit lire les tables de `RH` écrit `rh.employes`. Pour éviter ce préfixe, deux solutions :

```sql
-- 1. Changer le schéma par défaut de la session (les droits restent ceux de APP)
ALTER SESSION SET CURRENT_SCHEMA = rh;

-- 2. Créer un synonyme, c'est-à-dire un alias d'objet
CREATE SYNONYM employes FOR rh.employes;
```

Un synonyme ne donne **aucun droit** : `APP` doit toujours avoir reçu le privilège `SELECT` sur `rh.employes` (module 5). Un synonyme `PUBLIC` est visible de tous les utilisateurs ; sa création demande un privilège spécial et on l'utilise avec parcimonie.

## À retenir

- Le **dictionnaire de données** se consulte avec des `SELECT` sur des vues.
- `USER_` : vos objets ; `ALL_` : ceux auxquels vous avez accès ; `DBA_` : tous.
- Les noms y sont **en majuscules** : `WHERE table_name = 'EMPLOYES'`.
- Vues clés : `USER_TABLES`, `USER_TAB_COLUMNS`, `USER_CONSTRAINTS`, `USER_OBJECTS`, `USER_ERRORS`, `USER_SOURCE`.
- Un **synonyme** est un alias ; il ne donne aucun privilège.

## Exercices

### Exercice 1 — Colonnes obligatoires

Listez, dans l'ordre de la table, les colonnes de `EMPLOYES` qui n'acceptent pas `NULL`, avec leur type.

```solution-sql
SELECT column_name, data_type
FROM user_tab_columns
WHERE table_name = 'EMPLOYES'
  AND nullable = 'N'
ORDER BY column_id;
-- EMP_ID, PRENOM, NOM, POSTE, SALAIRE, DATE_EMBAUCHE, DEPT_ID
```

### Exercice 2 — Qui référence qui ?

Écrivez une requête qui affiche, pour chaque clé étrangère de votre schéma, la table enfant, le nom de la contrainte et la **table parente** référencée.

```solution-sql
SELECT fk.table_name      AS table_enfant,
       fk.constraint_name AS contrainte,
       pk.table_name      AS table_parente
FROM user_constraints fk
JOIN user_constraints pk ON pk.constraint_name = fk.r_constraint_name
WHERE fk.constraint_type = 'R'
ORDER BY fk.table_name, fk.constraint_name;
-- EMPLOYES | FK_EMPLOYES_DEPT    | DEPARTEMENTS
-- EMPLOYES | FK_EMPLOYES_MANAGER | EMPLOYES
-- (plus les clés étrangères des tables que vous avez créées vous-même)
```

### Exercice 3 — Diagnostic

Un collègue vous dit : « Ma procédure `CALCUL_PRIMES` ne fonctionne plus depuis qu'on a modifié la table `EMPLOYES`. » Quelles requêtes sur le dictionnaire lancez-vous en premier ?

```solution-sql
-- 1. L'objet est-il invalide ?
SELECT object_name, object_type, status, last_ddl_time
FROM user_objects
WHERE object_name = 'CALCUL_PRIMES';

-- 2. Si oui, quelles erreurs de compilation ?
SELECT line, position, text
FROM user_errors
WHERE name = 'CALCUL_PRIMES'
ORDER BY sequence;
```
"""

# ---------------------------------------------------------------------------
# Module 2 — SQL Oracle avancé
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Gérer NULL : NVL, NVL2, COALESCE, NULLIF

Oracle propose, en plus du standard `COALESCE`, ses propres fonctions :

| Fonction | Résultat |
|---|---|
| `NVL(a, b)` | `a` s'il n'est pas NULL, sinon `b` |
| `NVL2(a, b, c)` | `b` si `a` n'est **pas** NULL, sinon `c` |
| `COALESCE(a, b, c…)` | la première valeur non NULL (standard SQL) |
| `NULLIF(a, b)` | NULL si `a = b`, sinon `a` |

Seuls les commerciaux ont une commission (mensuelle). Pour calculer une rémunération annuelle, il faut neutraliser le NULL, sinon tout le calcul vaut NULL :

```sql
SELECT prenom, nom, salaire, commission,
       (salaire + NVL(commission, 0)) * 12 AS annuel,
       NVL2(commission, 'variable', 'fixe') AS type_remuneration
FROM employes
WHERE dept_id = 30
ORDER BY emp_id;
```

```text
PRENOM | NOM     | SALAIRE | COMMISSION | ANNUEL | TYPE_REMUNERATION
-------+---------+---------+------------+--------+------------------
Nadia  | Cherif  | 6800    |            | 81600  | fixe
Léa    | Garnier | 3500    | 500        | 48000  | variable
Mehdi  | Bouaziz | 3500    | 300        | 45600  | variable
```

> Différence subtile : `NVL` évalue toujours ses deux arguments, alors que `COALESCE` s'arrête au premier non NULL. Avec un second argument coûteux (appel de fonction), `COALESCE` peut être plus efficace.

Autre spécificité : la concaténation `||` **ignore** les NULL en Oracle (`'Léa' || NULL` vaut `'Léa'`), alors qu'en PostgreSQL le résultat serait NULL.

## DECODE et CASE

`DECODE` est l'ancêtre Oracle de `CASE` : il compare une expression à une liste de valeurs.

```sql
SELECT nom,
       DECODE(dept_id, 10, 'Direction', 20, 'IT', 30, 'Ventes', 'Autre') AS service
FROM employes;
```

Sa syntaxe est `DECODE(expr, valeur1, résultat1, valeur2, résultat2, …, défaut)`. L'équivalent standard :

```sql
SELECT nom,
       CASE dept_id
         WHEN 10 THEN 'Direction'
         WHEN 20 THEN 'IT'
         WHEN 30 THEN 'Ventes'
         ELSE 'Autre'
       END AS service
FROM employes;
```

| | `DECODE` | `CASE` |
|---|---|---|
| Norme | propre à Oracle | SQL standard |
| Conditions | égalité uniquement | toute condition (`>`, `LIKE`, `IS NULL`…) |
| NULL | `DECODE(x, NULL, …)` **reconnaît** NULL | `CASE x WHEN NULL` ne le reconnaît jamais |
| Utilisable en PL/SQL hors requête | non | oui |

> Préférez `CASE` dans le code neuf ; vous rencontrerez `DECODE` dans beaucoup de code existant.

## Les dates : SYSDATE, TO_DATE, TO_CHAR

| Fonction | Rôle |
|---|---|
| `SYSDATE` | date et heure du serveur (type `DATE`) |
| `SYSTIMESTAMP` | idem avec fractions de seconde et fuseau |
| `TO_DATE(texte, format)` | convertit un texte en date |
| `TO_CHAR(date, format)` | convertit une date en texte |
| `TRUNC(date)` | ramène à minuit ; `TRUNC(date, 'MM')` au 1er du mois |
| `ADD_MONTHS(date, n)` | ajoute `n` mois |
| `MONTHS_BETWEEN(d1, d2)` | nombre de mois entre `d2` et `d1` (peut être décimal) |
| `LAST_DAY(date)` | dernier jour du mois |
| `EXTRACT(YEAR FROM date)` | extrait l'année (ou `MONTH`, `DAY`) |

Les éléments de format les plus courants : `YYYY` (année), `MM` (mois), `DD` (jour), `HH24` (heure 0–23), `MI` (minutes), `SS` (secondes).

```sql
SELECT TO_CHAR(TO_DATE('15/03/2026', 'DD/MM/YYYY') + 30, 'DD/MM/YYYY') AS echeance,
       TO_CHAR(ADD_MONTHS(DATE '2026-01-31', 1), 'DD/MM/YYYY')          AS fin_fevrier,
       TO_CHAR(LAST_DAY(DATE '2028-02-10'), 'DD/MM/YYYY')               AS bissextile,
       MONTHS_BETWEEN(DATE '2026-07-01', DATE '2026-01-01')              AS nb_mois
FROM DUAL;
```

```text
ECHEANCE   | FIN_FEVRIER | BISSEXTILE | NB_MOIS
-----------+-------------+------------+--------
14/04/2026 | 28/02/2026  | 29/02/2028 | 6
```

Observez :

- **Ajouter un nombre à une date ajoute des jours** : `date + 30`, `date + 1/24` (une heure). La différence de deux dates donne un nombre de jours.
- `ADD_MONTHS` reste dans le mois : ajouter un mois au 31 janvier donne le dernier jour de février.

> N'écrivez jamais `WHERE date_embauche = '02/03/2015'` : la conversion implicite du texte dépend du paramètre de session `NLS_DATE_FORMAT`, qui varie d'un poste à l'autre. Utilisez `DATE '2015-03-02'` ou `TO_DATE('02/03/2015', 'DD/MM/YYYY')`. De même, les noms de jours et de mois (`TO_CHAR(d, 'Day')`) dépendent de la langue de la session.

### Calculer une ancienneté

```sql
SELECT prenom, TO_CHAR(date_embauche, 'DD/MM/YYYY') AS embauche,
       TRUNC(MONTHS_BETWEEN(DATE '2026-11-01', date_embauche) / 12) AS anciennete_ans
FROM employes
WHERE dept_id = 20
ORDER BY date_embauche;
```

```text
PRENOM  | EMBAUCHE   | ANCIENNETE_ANS
--------+------------+---------------
Hugo    | 12/09/2016 | 10
Inès    | 19/11/2018 | 7
Thomas  | 06/05/2019 | 7
Julien  | 01/02/2021 | 5
Camille | 08/01/2024 | 2
```

On utilise ici une date fixe pour obtenir un résultat reproductible ; en production, on écrirait `SYSDATE`. `TRUNC` appliqué à un nombre supprime sa partie décimale.

### Rechercher sur une journée

Comme `DATE` contient l'heure, pour sélectionner « tout ce qui s'est passé le 2 novembre 2026 », écrivez un intervalle :

```sql
WHERE date_evenement >= DATE '2026-11-02'
  AND date_evenement <  DATE '2026-11-03'
```

C'est préférable à `WHERE TRUNC(date_evenement) = DATE '2026-11-02'`, qui empêche l'utilisation d'un index ordinaire sur la colonne (module 5).

## Limiter le nombre de lignes : ROWNUM et FETCH FIRST

Avant 12c, Oracle n'avait ni `LIMIT` ni `FETCH FIRST` : on utilisait la pseudo-colonne **`ROWNUM`**, un numéro attribué à chaque ligne **au moment où elle est retenue**, **avant** le tri `ORDER BY`.

```sql
-- FAUX : prend 3 lignes quelconques, puis les trie
SELECT prenom, salaire FROM employes WHERE ROWNUM <= 3 ORDER BY salaire DESC;

-- JUSTE : trier dans une sous-requête, puis numéroter
SELECT prenom, salaire
FROM (SELECT prenom, salaire FROM employes ORDER BY salaire DESC)
WHERE ROWNUM <= 3;
```

> `WHERE ROWNUM = 2` ne renvoie **jamais** rien : la première ligne candidate reçoit le numéro 1, échoue au test, est rejetée ; la suivante reçoit à nouveau le numéro 1, et ainsi de suite.

Depuis 12c, la syntaxe standard est bien plus claire :

```sql
SELECT prenom, nom, salaire
FROM employes
ORDER BY salaire DESC, emp_id
OFFSET 3 ROWS FETCH NEXT 3 ROWS ONLY;
```

```text
PRENOM | NOM     | SALAIRE
-------+---------+--------
Sarah  | Lambert | 5200
Inès   | Moreau  | 4800
Thomas | Girard  | 4200
```

`FETCH FIRST n ROWS WITH TIES` garde en plus les lignes à égalité avec la dernière : `ORDER BY salaire DESC FETCH FIRST 6 ROWS WITH TIES` renvoie **7** lignes, car Thomas et Camille gagnent tous deux 4 200.

## À retenir

- `NVL`, `NVL2`, `COALESCE`, `NULLIF` gèrent les NULL ; `||` ignore les NULL en Oracle.
- `DECODE` (Oracle, égalités) ou `CASE` (standard, toute condition) : préférez `CASE`.
- Dates : littéral `DATE 'AAAA-MM-JJ'`, `TO_DATE`/`TO_CHAR` **avec un format explicite**, `date + n` ajoute des jours.
- `ADD_MONTHS`, `MONTHS_BETWEEN`, `LAST_DAY`, `TRUNC` couvrent l'essentiel des calculs.
- `ROWNUM` est attribué avant le tri ; préférez `FETCH FIRST … ROWS ONLY` (12c et plus).

## Exercices

### Exercice 1 — Fiche de paie

Affichez pour chaque employé du département 30 son nom complet (`prenom nom`), et sa commission en texte : le montant s'il existe, sinon « aucune ».

```solution-sql
SELECT prenom || ' ' || nom AS nom_complet,
       NVL(TO_CHAR(commission), 'aucune') AS commission
FROM employes
WHERE dept_id = 30;
-- Nadia Cherif : aucune ; Léa Garnier : 500 ; Mehdi Bouaziz : 300
-- TO_CHAR est nécessaire : NVL attend deux arguments du même type.
```

### Exercice 2 — Fin de période d'essai

La période d'essai dure 4 mois. Affichez le prénom et la date de fin d'essai (format `JJ/MM/AAAA`) des employés embauchés depuis le 1er janvier 2022.

```solution-sql
SELECT prenom,
       TO_CHAR(ADD_MONTHS(date_embauche, 4), 'DD/MM/YYYY') AS fin_essai
FROM employes
WHERE date_embauche >= DATE '2022-01-01'
ORDER BY date_embauche;
-- Mehdi 07/07/2022, Paul 04/01/2024, Camille 08/05/2024
```

### Exercice 3 — Les deux plus anciens

Affichez les deux employés les plus anciens, d'abord avec `FETCH FIRST`, puis avec `ROWNUM` (syntaxe compatible avec les versions antérieures à 12c).

```solution-sql
SELECT prenom, date_embauche
FROM employes
ORDER BY date_embauche
FETCH FIRST 2 ROWS ONLY;

SELECT prenom, date_embauche
FROM (SELECT prenom, date_embauche FROM employes ORDER BY date_embauche)
WHERE ROWNUM <= 2;
-- Claire (2015-03-02), Sarah (2016-04-04)
```
"""

M2_L2 = r"""
## Des données en arbre

Beaucoup de données sont **hiérarchiques** : un organigramme, des catégories et sous-catégories, une nomenclature de pièces, des messages et leurs réponses. On les stocke dans une seule table où chaque ligne pointe vers son « parent » : chez nous, `employes.manager_id` référence `employes.emp_id`.

Une jointure de la table avec elle-même donne le manager **direct**. Mais pour parcourir tout l'arbre (le manager du manager, tous les subordonnés quel que soit le niveau…), il faut une requête **récursive**. Oracle propose depuis longtemps une syntaxe dédiée : `CONNECT BY`.

## START WITH et CONNECT BY PRIOR

```sql
SELECT LEVEL AS niveau,
       LPAD(' ', 2 * (LEVEL - 1)) || prenom || ' ' || nom AS organigramme
FROM employes
START WITH manager_id IS NULL
CONNECT BY PRIOR emp_id = manager_id
ORDER SIBLINGS BY nom;
```

```text
NIVEAU | ORGANIGRAMME
-------+-------------------
1      | Claire Fontaine
2      |   Nadia Cherif
3      |     Mehdi Bouaziz
3      |     Léa Garnier
2      |   Sarah Lambert
3      |     Paul Robin
2      |   Hugo Lemaire
3      |     Inès Moreau
4      |       Thomas Girard
4      |       Camille Roux
3      |     Julien Petit
```

Lisons la requête clause par clause :

| Clause | Rôle |
|---|---|
| `START WITH manager_id IS NULL` | les **racines** de l'arbre : ici l'employée sans manager |
| `CONNECT BY PRIOR emp_id = manager_id` | le lien parent → enfant : la ligne enfant a pour `manager_id` l'`emp_id` de la ligne **précédente** (`PRIOR`) |
| `LEVEL` | pseudo-colonne : profondeur dans l'arbre (1 pour la racine) |
| `ORDER SIBLINGS BY nom` | trie les « frères » entre eux **sans casser** l'ordre de parcours de l'arbre |

`LPAD(' ', 2 * (LEVEL - 1))` produit 2 espaces par niveau : de quoi indenter l'affichage. Pour la racine, `LPAD(' ', 0)` renvoie une chaîne vide, donc NULL, et la concaténation ignore ce NULL.

> Un `ORDER BY nom` ordinaire trierait toutes les lignes par nom et détruirait la présentation en arbre. Utilisez `ORDER SIBLINGS BY`.

## Le sens de PRIOR

La position de `PRIOR` détermine le **sens** du parcours :

- `CONNECT BY PRIOR emp_id = manager_id` : du haut vers le bas (des managers vers leurs équipes) ;
- `CONNECT BY PRIOR manager_id = emp_id` : du bas vers le haut (d'un employé vers sa chaîne hiérarchique).

```sql
SELECT LEVEL AS niveau, prenom, nom, poste
FROM employes
START WITH emp_id = 7
CONNECT BY PRIOR manager_id = emp_id;
```

```text
NIVEAU | PRENOM  | NOM      | POSTE
-------+---------+----------+--------------------
1      | Camille | Roux     | Développeuse
2      | Inès    | Moreau   | Cheffe de projet
3      | Hugo    | Lemaire  | DSI
4      | Claire  | Fontaine | Directrice générale
```

C'est exactement ce qu'il faudra pour savoir qui peut valider une demande de congé dans le mini-projet.

## Fonctions et pseudo-colonnes utiles

| Élément | Résultat |
|---|---|
| `SYS_CONNECT_BY_PATH(col, '/')` | le chemin depuis la racine : `/Fontaine/Lemaire/Moreau/Roux` |
| `CONNECT_BY_ROOT col` | la valeur de `col` pour la racine de la branche |
| `CONNECT_BY_ISLEAF` | 1 si la ligne n'a pas d'enfant, 0 sinon |

```sql
SELECT nom,
       SYS_CONNECT_BY_PATH(nom, '/') AS chemin,
       CONNECT_BY_ISLEAF              AS est_feuille
FROM employes
START WITH emp_id = 2
CONNECT BY PRIOR emp_id = manager_id
ORDER SIBLINGS BY nom;
```

```text
NOM     | CHEMIN                  | EST_FEUILLE
--------+-------------------------+------------
Lemaire | /Lemaire                | 0
Moreau  | /Lemaire/Moreau         | 0
Girard  | /Lemaire/Moreau/Girard  | 1
Roux    | /Lemaire/Moreau/Roux    | 1
Petit   | /Lemaire/Petit          | 1
```

Le chemin part de la racine choisie par `START WITH` (ici Hugo Lemaire), pas forcément du sommet de l'organigramme.

## Filtrer : WHERE ou CONNECT BY ?

C'est la subtilité principale des requêtes hiérarchiques :

- une condition dans **`WHERE`** est appliquée **après** la construction de l'arbre : elle retire des lignes du résultat, mais leurs descendants restent présents ;
- une condition dans **`CONNECT BY`** **élague** la branche : la ligne et toute sa descendance disparaissent.

```sql
-- Toute l'équipe de Hugo sauf Inès ; Thomas et Camille restent
SELECT prenom FROM employes
WHERE emp_id <> 5
START WITH emp_id = 2
CONNECT BY PRIOR emp_id = manager_id;
-- Hugo, Thomas, Camille, Julien (ordre de parcours)

-- L'équipe de Hugo sans la branche d'Inès
SELECT prenom FROM employes
START WITH emp_id = 2
CONNECT BY PRIOR emp_id = manager_id AND emp_id <> 5;
-- Hugo, Julien
```

## Boucles : NOCYCLE

Si les données contiennent une boucle (A manager de B, B manager de A), Oracle s'arrête avec une erreur de boucle (ORA-01436). `CONNECT BY NOCYCLE` permet de poursuivre en ignorant la boucle, et la pseudo-colonne `CONNECT_BY_ISCYCLE` signale les lignes concernées. Une contrainte ou un contrôle applicatif doit normalement empêcher ces boucles.

## Générer des lignes avec CONNECT BY LEVEL

Une astuce très répandue : sur `DUAL`, `CONNECT BY LEVEL <= n` génère `n` lignes numérotées.

```sql
SELECT LEVEL AS n FROM DUAL CONNECT BY LEVEL <= 5;
-- 1, 2, 3, 4, 5

-- Les 7 jours qui suivent le 2 novembre 2026
SELECT DATE '2026-11-02' + LEVEL - 1 AS jour
FROM DUAL
CONNECT BY LEVEL <= 7;
```

Vous en aurez besoin pour construire un calendrier dans le mini-projet.

## L'équivalent standard : WITH récursif

Depuis 11g Release 2, Oracle accepte aussi la requête récursive de la norme SQL (*recursive subquery factoring*). En Oracle, on n'écrit pas le mot `RECURSIVE`, mais la liste des colonnes est **obligatoire** :

```sql
WITH hierarchie (emp_id, prenom, nom, niveau) AS (
  SELECT emp_id, prenom, nom, 1
  FROM employes
  WHERE manager_id IS NULL
  UNION ALL
  SELECT e.emp_id, e.prenom, e.nom, h.niveau + 1
  FROM employes e
  JOIN hierarchie h ON e.manager_id = h.emp_id
)
SEARCH DEPTH FIRST BY nom SET ordre
SELECT niveau, prenom, nom
FROM hierarchie
ORDER BY ordre;
```

La clause `SEARCH DEPTH FIRST BY nom SET ordre` produit l'ordre « en profondeur d'abord », comme `CONNECT BY` avec `ORDER SIBLINGS BY nom`. Cette écriture est plus longue, mais portable vers PostgreSQL ou SQL Server (avec quelques adaptations).

## À retenir

- `START WITH` choisit les racines, `CONNECT BY PRIOR parent = enfant` décrit le lien ; la place de `PRIOR` fixe le sens.
- `LEVEL` donne la profondeur ; `ORDER SIBLINGS BY` trie sans casser l'arbre.
- `SYS_CONNECT_BY_PATH`, `CONNECT_BY_ROOT`, `CONNECT_BY_ISLEAF` enrichissent l'affichage.
- `WHERE` filtre des lignes ; une condition dans `CONNECT BY` élague des branches.
- `CONNECT BY LEVEL <= n` sur `DUAL` génère `n` lignes ; `WITH` récursif est l'équivalent standard.

## Exercices

### Exercice 1 — L'équipe de Nadia

Affichez Nadia Cherif (emp_id 3) et tous ses subordonnés, avec leur niveau relatif et le nom de la racine de la branche.

```solution-sql
SELECT LEVEL AS niveau, prenom, nom,
       CONNECT_BY_ROOT nom AS responsable
FROM employes
START WITH emp_id = 3
CONNECT BY PRIOR emp_id = manager_id
ORDER SIBLINGS BY nom;
-- 1 Nadia Cherif, 2 Mehdi Bouaziz, 2 Léa Garnier ; responsable : Cherif
```

### Exercice 2 — Compter les subordonnés

Combien de personnes travaillent, directement ou indirectement, sous la responsabilité de Hugo Lemaire (sans le compter lui-même) ?

```solution-sql
SELECT COUNT(*) - 1 AS nb_subordonnes
FROM employes
START WITH emp_id = 2
CONNECT BY PRIOR emp_id = manager_id;
-- 4 (Inès, Thomas, Camille, Julien)
```

### Exercice 3 — Les employés sans équipe

Affichez les employés qui n'encadrent personne, en utilisant une requête hiérarchique.

```solution-sql
SELECT prenom, nom
FROM employes
WHERE CONNECT_BY_ISLEAF = 1
START WITH manager_id IS NULL
CONNECT BY PRIOR emp_id = manager_id;
-- Mehdi, Léa, Paul, Thomas, Camille, Julien (6 personnes)
-- Variante sans hiérarchie : WHERE NOT EXISTS (SELECT 1 FROM employes s WHERE s.manager_id = e.emp_id)
```
"""

M2_L3 = r"""
## Agrégation ou fonction analytique ?

`GROUP BY` **réduit** les lignes : une ligne par groupe. Une **fonction analytique** (on dit aussi *fonction de fenêtrage*, *window function*) calcule elle aussi sur un groupe de lignes, mais **conserve chaque ligne** et lui ajoute le résultat. On la reconnaît à la clause `OVER (…)`.

```sql
SELECT prenom, nom, dept_id, salaire,
       ROUND(AVG(salaire) OVER (PARTITION BY dept_id)) AS moy_dept,
       salaire - ROUND(AVG(salaire) OVER (PARTITION BY dept_id)) AS ecart
FROM employes
ORDER BY dept_id, salaire DESC, emp_id;
```

```text
PRENOM  | NOM      | DEPT_ID | SALAIRE | MOY_DEPT | ECART
--------+----------+---------+---------+----------+------
Claire  | Fontaine | 10      | 9500    | 9500     | 0
Hugo    | Lemaire  | 20      | 7200    | 4860     | 2340
Inès    | Moreau   | 20      | 4800    | 4860     | -60
Thomas  | Girard   | 20      | 4200    | 4860     | -660
Camille | Roux     | 20      | 4200    | 4860     | -660
Julien  | Petit    | 20      | 3900    | 4860     | -960
Nadia   | Cherif   | 30      | 6800    | 4600     | 2200
Léa     | Garnier  | 30      | 3500    | 4600     | -1100
Mehdi   | Bouaziz  | 30      | 3500    | 4600     | -1100
Sarah   | Lambert  | 40      | 5200    | 4200     | 1000
Paul    | Robin    | 40      | 3200    | 4200     | -1000
```

Chaque employé garde sa ligne, à côté de la moyenne de **son** département. Sans fonction analytique, il faudrait une sous-requête corrélée ou une jointure avec un `GROUP BY`.

La clause `OVER` comporte jusqu'à trois parties :

| Partie | Rôle |
|---|---|
| `PARTITION BY` | découpe les lignes en groupes indépendants (absente : une seule partition) |
| `ORDER BY` | ordonne les lignes dans chaque partition |
| fenêtre (`ROWS BETWEEN …`) | précise les lignes prises en compte autour de la ligne courante |

> Les fonctions analytiques sont calculées **après** `WHERE`, `GROUP BY` et `HAVING`, juste avant l'`ORDER BY` final. On ne peut donc pas les utiliser dans un `WHERE` : il faut passer par une sous-requête.

## Classer : ROW_NUMBER, RANK, DENSE_RANK

```sql
SELECT prenom, salaire,
       ROW_NUMBER() OVER (ORDER BY salaire DESC, emp_id) AS rn,
       RANK()       OVER (ORDER BY salaire DESC)         AS rang,
       DENSE_RANK() OVER (ORDER BY salaire DESC)         AS rang_dense
FROM employes
ORDER BY rn;
```

```text
PRENOM  | SALAIRE | RN | RANG | RANG_DENSE
--------+---------+----+------+-----------
Claire  | 9500    | 1  | 1    | 1
Hugo    | 7200    | 2  | 2    | 2
Nadia   | 6800    | 3  | 3    | 3
Sarah   | 5200    | 4  | 4    | 4
Inès    | 4800    | 5  | 5    | 5
Thomas  | 4200    | 6  | 6    | 6
Camille | 4200    | 7  | 6    | 6
Julien  | 3900    | 8  | 8    | 7
Léa     | 3500    | 9  | 9    | 8
Mehdi   | 3500    | 10 | 9    | 8
Paul    | 3200    | 11 | 11   | 9
```

- `ROW_NUMBER` numérote sans jamais d'égalité (on ajoute `emp_id` pour départager de façon déterministe) ;
- `RANK` donne le même rang aux ex æquo puis **saute** des rangs (6, 6, 8) ;
- `DENSE_RANK` donne le même rang sans trou (6, 6, 7).

### Le meilleur salaire de chaque département

Un cas d'usage classique, le « top 1 par groupe » :

```sql
SELECT dept_id, prenom, nom, salaire
FROM (
  SELECT e.*,
         ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salaire DESC, emp_id) AS rn
  FROM employes e
)
WHERE rn = 1
ORDER BY dept_id;
```

```text
DEPT_ID | PRENOM | NOM      | SALAIRE
--------+--------+----------+--------
10      | Claire | Fontaine | 9500
20      | Hugo   | Lemaire  | 7200
30      | Nadia  | Cherif   | 6800
40      | Sarah  | Lambert  | 5200
```

## Cumuls et moyennes glissantes

Avec un `ORDER BY` dans `OVER`, `SUM` devient un **cumul** : par défaut, la fenêtre va du début de la partition jusqu'à la ligne courante.

```sql
SELECT TO_CHAR(date_embauche, 'YYYY-MM-DD') AS embauche, prenom, salaire,
       SUM(salaire) OVER (ORDER BY date_embauche) AS masse_cumulee
FROM employes
ORDER BY date_embauche;
```

```text
EMBAUCHE   | PRENOM  | SALAIRE | MASSE_CUMULEE
-----------+---------+---------+--------------
2015-03-02 | Claire  | 9500    | 9500
2016-04-04 | Sarah   | 5200    | 14700
2016-09-12 | Hugo    | 7200    | 21900
2017-01-16 | Nadia   | 6800    | 28700
2018-11-19 | Inès    | 4800    | 33500
2019-05-06 | Thomas  | 4200    | 37700
2020-06-15 | Léa     | 3500    | 41200
2021-02-01 | Julien  | 3900    | 45100
2022-03-07 | Mehdi   | 3500    | 48600
2023-09-04 | Paul    | 3200    | 51800
2024-01-08 | Camille | 4200    | 56000
```

On lit l'évolution de la masse salariale mensuelle au fil des embauches (en ignorant les départs). Pour une fenêtre explicite, par exemple la moyenne des 3 dernières embauches :

```sql
AVG(salaire) OVER (ORDER BY date_embauche ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
```

> Avec `ORDER BY` mais sans fenêtre explicite, Oracle utilise `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` : les lignes ex æquo sur la clé de tri sont cumulées **ensemble**. Ici, les dates d'embauche sont toutes différentes, le problème ne se pose pas.

## Regarder la ligne d'avant : LAG et LEAD

`LAG(col)` renvoie la valeur de la ligne **précédente** dans l'ordre indiqué, `LEAD(col)` celle de la ligne **suivante** :

```sql
SELECT prenom, TO_CHAR(date_embauche, 'YYYY-MM-DD') AS embauche,
       LAG(prenom) OVER (ORDER BY date_embauche) AS embauche_precedente,
       date_embauche - LAG(date_embauche) OVER (ORDER BY date_embauche) AS jours_ecart
FROM employes
WHERE dept_id = 20
ORDER BY date_embauche;
```

Pour Hugo, premier embauché du département, `LAG` renvoie NULL ; pour Inès, il renvoie « Hugo ». Un deuxième argument donne le décalage, un troisième la valeur par défaut : `LAG(salaire, 1, 0)`.

## Concaténer un groupe : LISTAGG

`LISTAGG` est une fonction d'**agrégation** (avec `GROUP BY`) qui assemble les valeurs d'un groupe en une seule chaîne :

```sql
SELECT dept_id,
       LISTAGG(prenom, ', ') WITHIN GROUP (ORDER BY prenom) AS equipe
FROM employes
GROUP BY dept_id
ORDER BY dept_id;
```

```text
DEPT_ID | EQUIPE
--------+------------------------------------
10      | Claire
20      | Camille, Hugo, Inès, Julien, Thomas
30      | Léa, Mehdi, Nadia
40      | Paul, Sarah
```

## MERGE : insérer ou mettre à jour en une instruction

Un besoin fréquent : synchroniser une table cible avec une source. Si la ligne existe, on la met à jour ; sinon, on l'insère. C'est ce que fait `MERGE` (souvent appelé *upsert*).

Créons une table de statistiques à tenir à jour :

```sql
CREATE TABLE stats_departements (
  dept_id          NUMBER(4) CONSTRAINT pk_stats_departements PRIMARY KEY,
  nb_employes      NUMBER(5)    NOT NULL,
  masse_salariale  NUMBER(12,2) NOT NULL,
  maj_le           DATE         NOT NULL
);

MERGE INTO stats_departements t
USING (
  SELECT dept_id, COUNT(*) AS nb, SUM(salaire) AS masse
  FROM employes
  GROUP BY dept_id
) s
ON (t.dept_id = s.dept_id)
WHEN MATCHED THEN
  UPDATE SET t.nb_employes = s.nb,
             t.masse_salariale = s.masse,
             t.maj_le = SYSDATE
WHEN NOT MATCHED THEN
  INSERT (dept_id, nb_employes, masse_salariale, maj_le)
  VALUES (s.dept_id, s.nb, s.masse, SYSDATE);

COMMIT;
```

Au premier passage, la table est vide : les quatre départements ayant des employés sont **insérés** (10, 20, 30, 40). Aux passages suivants, ils sont **mis à jour**, et un nouveau département serait inséré.

Règles à connaître :

- la condition `ON` est **entre parenthèses** (obligatoire en Oracle) ;
- les colonnes utilisées dans `ON` ne peuvent pas être modifiées dans le `UPDATE SET` ;
- chaque branche est facultative et peut avoir son propre `WHERE` : `WHEN MATCHED THEN UPDATE SET … WHERE s.masse <> t.masse_salariale` ;
- une branche `DELETE WHERE …` peut suivre le `UPDATE` pour supprimer les lignes mises à jour qui vérifient une condition ;
- la source doit fournir **au plus une ligne** par ligne cible, sinon Oracle lève une erreur (ORA-30926).

## À retenir

- Une fonction analytique (`OVER`) calcule sur un groupe de lignes **sans les regrouper**.
- `PARTITION BY` découpe, `ORDER BY` ordonne, `ROWS BETWEEN` délimite la fenêtre.
- `ROW_NUMBER` (sans égalité), `RANK` (avec trous), `DENSE_RANK` (sans trous) ; le « top N par groupe » passe par une sous-requête.
- `SUM … OVER (ORDER BY …)` produit un cumul ; `LAG`/`LEAD` lisent la ligne précédente ou suivante ; `LISTAGG` concatène un groupe.
- `MERGE INTO … USING … ON (…)` met à jour ou insère en une instruction.

## Exercices

### Exercice 1 — Part du salaire dans le département

Affichez pour chaque employé son salaire et la part (en %, arrondie à l'unité) qu'il représente dans la masse salariale de son département.

```solution-sql
SELECT prenom, dept_id, salaire,
       ROUND(100 * salaire / SUM(salaire) OVER (PARTITION BY dept_id)) AS part_pct
FROM employes
ORDER BY dept_id, salaire DESC;
-- Par exemple Hugo : 7200 / 24300 ≈ 30 % ; Sarah : 5200 / 8400 ≈ 62 %
```

### Exercice 2 — Les deux plus anciens de chaque département

Affichez, pour chaque département, les deux employés les plus anciens.

```solution-sql
SELECT dept_id, prenom, date_embauche
FROM (
  SELECT dept_id, prenom, date_embauche,
         ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY date_embauche) AS rn
  FROM employes
)
WHERE rn <= 2
ORDER BY dept_id, date_embauche;
-- 10 : Claire ; 20 : Hugo, Inès ; 30 : Nadia, Léa ; 40 : Sarah, Paul
```

### Exercice 3 — Appliquer des augmentations

Une table `augmentations (emp_id, nouveau_salaire)` contient les nouveaux salaires validés. Écrivez le `MERGE` qui met à jour les salaires des employés concernés, seulement si le nouveau salaire est supérieur à l'actuel.

```solution-sql
MERGE INTO employes e
USING augmentations a
ON (e.emp_id = a.emp_id)
WHEN MATCHED THEN
  UPDATE SET e.salaire = a.nouveau_salaire
  WHERE a.nouveau_salaire > e.salaire;

COMMIT;
-- Pas de branche WHEN NOT MATCHED : on ne crée pas d'employé à partir d'une augmentation.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ('single', 'Dans Oracle, quelle est la relation entre un utilisateur et un schéma ?', None,
     ['Un utilisateur peut posséder plusieurs schémas', "L'utilisateur et son schéma sont la même chose", 'Un schéma regroupe plusieurs bases de données', "Il n'y a aucun lien entre les deux"], [1],
     "Créer l'utilisateur RH crée le schéma RH : l'ensemble des objets dont RH est propriétaire. On désigne un objet par schéma.objet."),
    ('single', 'À quoi sert la table DUAL ?', None,
     ['À dupliquer une table', 'À journaliser les transactions', 'À stocker les doublons supprimés', 'À évaluer une expression dans un SELECT qui ne lit aucune table'], [3],
     "DUAL contient une seule ligne : SELECT SYSDATE FROM DUAL renvoie donc une seule valeur. Elle comble l'obligation historique d'écrire une clause FROM."),
    ('single', 'Que renvoie cette requête en Oracle ?', "SELECT CASE WHEN '' IS NULL THEN 'oui' ELSE 'non' END FROM DUAL;",
     ["'oui'", "'non'", 'NULL', 'Une erreur'], [0],
     "Oracle traite la chaîne vide comme NULL : '' IS NULL est vrai. C'est une différence importante avec PostgreSQL."),
    ('multiple', 'Quelles instructions valident implicitement la transaction en cours ?', None,
     ['CREATE TABLE', 'UPDATE', 'ALTER TABLE', 'SELECT'], [0, 2],
     'Les ordres DDL (CREATE, ALTER, DROP, TRUNCATE…) provoquent un COMMIT implicite. UPDATE fait partie de la transaction et SELECT ne modifie rien.'),
    ('single', "Une colonne est déclarée NUMBER(6,2). Que se passe-t-il si l'on insère 12.345 ?", None,
     ['La valeur est refusée', 'La valeur est stockée 12.34 (tronquée)', 'La valeur est stockée 12.35 (arrondie)', 'La valeur est stockée 12.345'], [2],
     "Les décimales en trop sont arrondies à l'échelle (2 décimales). Seul un dépassement du nombre de chiffres avant la virgule provoque une erreur (ORA-01438)."),
    ('single', 'Que se passe-t-il pour une valeur de séquence obtenue par NEXTVAL dans une transaction annulée par ROLLBACK ?', None,
     ['Elle est perdue : la séquence ne revient jamais en arrière', 'Elle est rendue à la séquence et réutilisée', 'Le ROLLBACK échoue', 'La séquence est réinitialisée'], [0],
     "Les séquences garantissent l'unicité, pas la continuité : une valeur consommée n'est jamais rendue, ce qui crée des trous."),
    ('single', "Quelle déclaration interdit de fournir soi-même la valeur de l'identifiant ?", None,
     ['id NUMBER GENERATED BY DEFAULT AS IDENTITY', 'id NUMBER GENERATED ALWAYS AS IDENTITY', 'id NUMBER DEFAULT seq.NEXTVAL', 'id NUMBER GENERATED BY DEFAULT ON NULL AS IDENTITY'], [1],
     'Avec ALWAYS, Oracle fournit toujours la valeur et refuse une valeur explicite. Les variantes BY DEFAULT et DEFAULT seq.NEXTVAL acceptent une valeur fournie.'),
    ('single', 'Pourquoi cette requête ne renvoie-t-elle aucune ligne ?', "SELECT * FROM user_tables WHERE table_name = 'employes';",
     ["user_tables ne contient pas les tables de l'utilisateur", 'Il faut écrire USER_TABLES en majuscules', 'Les noms sont stockés en majuscules dans le dictionnaire', "La table employes n'a pas de commentaire"], [2],
     "Les noms non entourés de guillemets sont stockés en majuscules : il faut écrire WHERE table_name = 'EMPLOYES'. Les mots-clés et noms de vues, eux, ne sont pas sensibles à la casse."),
    ('multiple', 'Quelles affirmations sur le dictionnaire de données sont exactes ?', None,
     ['USER_TABLES liste les tables dont vous êtes propriétaire', 'ALL_TABLES liste les tables auxquelles vous avez accès', 'DBA_TABLES est accessible à tout utilisateur', 'Dans USER_CONSTRAINTS, le type R désigne une clé étrangère'], [0, 1, 3],
     "USER_ = vos objets, ALL_ = ceux auxquels vous avez accès, DBA_ = tous (privilège d'administration requis). R (referential) désigne une clé étrangère."),
    ('true_false', 'Créer un synonyme sur rh.employes donne le droit de lire cette table.', None,
     ['Vrai', 'Faux'], [1],
     "Un synonyme n'est qu'un alias de nom. Le privilège SELECT sur rh.employes doit être accordé séparément, sinon l'accès est refusé."),
]

QUIZ_M2 = [
    ('single', "Que vaut NVL2(commission, 'variable', 'fixe') pour un employé sans commission ?", None,
     ["'variable'", "'fixe'", 'NULL', '0'], [1],
     "NVL2(a, b, c) renvoie b si a n'est pas NULL et c sinon. Sans commission (NULL), le résultat est 'fixe'."),
    ('single', 'Que renvoie cette expression ?', "TO_CHAR(ADD_MONTHS(DATE '2026-01-31', 1), 'DD/MM/YYYY')",
     ["'31/02/2026'", "'03/03/2026'", "'28/02/2026'", 'Une erreur'], [2],
     'ADD_MONTHS reste dans le mois cible : le 31 janvier plus un mois donne le dernier jour de février, le 28 en 2026.'),
    ('single', "Que vaut DATE '2026-11-02' + 7 ?", None,
     ['Le 9 novembre 2026', 'Le 2 juin 2027', 'Le 2 novembre 2033', 'Une erreur de type'], [0],
     'En Oracle, ajouter un nombre à une date ajoute des jours : 7 jours après le 2 novembre, soit le 9 novembre 2026.'),
    ('single', 'Pourquoi cette requête ne renvoie-t-elle pas forcément les 3 plus gros salaires ?', 'SELECT prenom, salaire FROM employes\nWHERE ROWNUM <= 3\nORDER BY salaire DESC;',
     ["ROWNUM n'existe pas en Oracle", 'ORDER BY est interdit avec ROWNUM', 'Il faut écrire ROWNUM < 3', 'ROWNUM est attribué avant le tri : on trie 3 lignes quelconques'], [3],
     'ROWNUM numérote les lignes au moment où elles sont retenues, avant ORDER BY. Il faut trier dans une sous-requête, ou utiliser FETCH FIRST 3 ROWS ONLY.'),
    ('multiple', 'Quelles écritures renvoient correctement les 3 employés les mieux payés ?', None,
     ['SELECT * FROM employes ORDER BY salaire DESC FETCH FIRST 3 ROWS ONLY;', 'SELECT * FROM (SELECT * FROM employes ORDER BY salaire DESC) WHERE ROWNUM <= 3;', 'SELECT * FROM employes ORDER BY salaire DESC LIMIT 3;', 'SELECT * FROM employes WHERE ROWNUM BETWEEN 1 AND 3 ORDER BY salaire DESC;'], [0, 1],
     "FETCH FIRST (12c et plus) et ROWNUM appliqué à une sous-requête triée sont corrects. LIMIT n'est pas une syntaxe Oracle et la dernière requête numérote avant de trier."),
    ('single', 'Dans une requête hiérarchique, que fait la clause suivante ?', 'CONNECT BY PRIOR emp_id = manager_id',
     ["Elle parcourt l'arbre d'un employé vers ses managers", "Elle parcourt l'arbre des managers vers leurs subordonnés", 'Elle supprime les boucles', 'Elle trie les frères par identifiant'], [1],
     "La ligne enfant a pour manager_id l'emp_id de la ligne précédente (PRIOR) : on descend des managers vers leurs équipes. PRIOR manager_id = emp_id remonterait la hiérarchie."),
    ('single', 'Comment trier les employés par nom à chaque niveau sans casser la présentation en arbre ?', None,
     ['ORDER SIBLINGS BY nom', 'ORDER BY LEVEL, nom', 'ORDER BY nom', 'GROUP BY LEVEL'], [0],
     "ORDER SIBLINGS BY trie les lignes qui ont le même parent, en conservant l'ordre de parcours. ORDER BY nom trierait toutes les lignes et détruirait l'arbre."),
    ('true_false', 'Dans une requête CONNECT BY, une condition placée dans WHERE retire aussi tous les descendants des lignes éliminées.', None,
     ['Vrai', 'Faux'], [1],
     "WHERE est appliqué après la construction de l'arbre : il retire des lignes, mais leurs descendants restent. Pour élaguer une branche, il faut placer la condition dans CONNECT BY."),
    ('single', 'Avec des salaires 4200, 4200, 3900 classés par ordre décroissant après 5 autres employés, quels rangs donne DENSE_RANK ?', None,
     ['6, 7, 8', '6, 6, 8', '6, 6, 7', '6, 7, 7'], [2],
     'DENSE_RANK attribue le même rang aux ex æquo sans laisser de trou : 6, 6, puis 7. RANK donnerait 6, 6, 8 et ROW_NUMBER 6, 7, 8.'),
    ('multiple', 'Quelles affirmations sur MERGE en Oracle sont exactes ?', None,
     ['La condition ON doit être écrite entre parenthèses', 'On peut modifier dans UPDATE SET une colonne utilisée dans ON', 'Les branches WHEN MATCHED et WHEN NOT MATCHED sont chacune facultatives', 'MERGE peut insérer et mettre à jour dans la même instruction'], [0, 2, 3],
     'MERGE combine mise à jour et insertion ; chaque branche est facultative et la condition ON est entre parenthèses. Les colonnes de la condition ON ne peuvent pas être mises à jour.'),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir Oracle Database",
        "description": "Architecture, schémas, types de données, séquences, IDENTITY et dictionnaire de données.",
        "status": "published",
        "lessons": [
            ("decouvrir-oracle", "Oracle Database : architecture et premiers pas",
             "Instance, base, PDB, utilisateur = schéma, DUAL, transactions et la base RH.", M1_L1, 45),
            ("types-sequences-identity", "Types, contraintes, séquences et IDENTITY",
             "VARCHAR2, NUMBER, DATE, chaîne vide, séquences et colonnes IDENTITY.", M1_L2, 45),
            ("dictionnaire-de-donnees", "Le dictionnaire de données",
             "Vues USER_, ALL_, DBA_, colonnes, contraintes, objets invalides et synonymes.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Découvrir Oracle Database", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "SQL Oracle avancé",
        "description": "Fonctions Oracle, dates, ROWNUM, requêtes hiérarchiques, fonctions analytiques et MERGE.",
        "status": "published",
        "lessons": [
            ("fonctions-oracle-dates", "Fonctions Oracle, dates et limitation des lignes",
             "NVL, NVL2, DECODE, CASE, TO_DATE, TO_CHAR, ADD_MONTHS, ROWNUM et FETCH FIRST.", M2_L1, 45),
            ("requetes-hierarchiques", "Requêtes hiérarchiques avec CONNECT BY",
             "START WITH, PRIOR, LEVEL, SYS_CONNECT_BY_PATH et WITH récursif.", M2_L2, 45),
            ("fonctions-analytiques-merge", "Fonctions analytiques et MERGE",
             "OVER, PARTITION BY, RANK, cumuls, LAG, LISTAGG et MERGE.", M2_L3, 45),
        ],
        "quiz": ("Quiz — SQL Oracle avancé", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Programmer en PL/SQL",
        "description": "Blocs, variables, structures de contrôle, curseurs et gestion des exceptions.",
        "status": "published",
        "lessons": [
            ("blocs-plsql", "Blocs PL/SQL, variables et structures de contrôle",
             "DECLARE, BEGIN, %TYPE, %ROWTYPE, SELECT INTO, IF, CASE et boucles.", _m35.M3_L1, 45),
            ("curseurs", "Les curseurs",
             "Curseurs implicites et explicites, boucle FOR, paramètres et BULK COLLECT.", _m35.M3_L2, 45),
            ("exceptions", "Gérer les exceptions",
             "Exceptions prédéfinies et personnalisées, RAISE_APPLICATION_ERROR, SQLERRM.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Programmer en PL/SQL", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Procédures, packages et déclencheurs",
        "description": "Stocker la logique dans la base : procédures, fonctions, packages et triggers.",
        "status": "published",
        "lessons": [
            ("procedures-fonctions", "Procédures et fonctions stockées",
             "CREATE PROCEDURE, paramètres IN/OUT, fonctions appelées depuis SQL.", _m35.M4_L1, 45),
            ("packages", "Les packages",
             "Spécification et corps, éléments privés, état de session et surcharge.", _m35.M4_L2, 45),
            ("triggers", "Les déclencheurs (triggers)",
             "BEFORE/AFTER, FOR EACH ROW, :NEW et :OLD, audit et table mutante.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Procédures, packages et déclencheurs", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Performances, sécurité et mini-projet",
        "description": "Index, plans d'exécution, rôles et privilèges, puis la gestion des congés d'une entreprise.",
        "status": "published",
        "lessons": [
            ("index-plans-execution", "Index et plans d'exécution",
             "Index B-tree, composites et sur fonction, EXPLAIN PLAN, statistiques et variables liées.", _m35.M5_L1, 45),
            ("securite-roles-privileges", "Sécurité : utilisateurs, rôles et privilèges",
             "CREATE USER, GRANT, REVOKE, rôles, droits du définisseur et injection SQL.", _m35.M5_L2, 45),
            ("mini-projet-conges", "Mini-projet : gestion des congés",
             "Tables, package, déclencheur, requêtes analytiques et rôles pour gérer les congés.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Performances, sécurité et mini-projet", _m35.QUIZ_M5),
    },
]
