"""Modules 3 à 5 de « Oracle et PL/SQL » (importé par content/oracle_sql.py).

Aucun bloc n'a été exécuté sur Oracle (non disponible) : syntaxe relue à la main. Les sorties
DBMS_OUTPUT indiquées ne portent que sur des chaînes et des entiers, indépendants des paramètres NLS.
"""

# ---------------------------------------------------------------------------
# Module 3 — Programmer en PL/SQL
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Pourquoi PL/SQL ?

SQL décrit **quelles** données lire ou modifier, mais il ne sait pas enchaîner des étapes, tester une condition ou répéter une action. **PL/SQL** ajoute ces capacités : variables, conditions, boucles, gestion d'erreurs. Son grand avantage est de s'exécuter **dans la base**, au plus près des données : une procédure qui traite mille lignes ne fait pas mille allers-retours sur le réseau.

PL/SQL sert à écrire des traitements par lots, des règles métier centralisées (procédures, packages) et des déclencheurs. Dans ce module, vous écrivez des **blocs anonymes**, c'est-à-dire des programmes non enregistrés dans la base ; le module 4 les transformera en procédures stockées.

## La structure d'un bloc

```plsql
DECLARE
  -- déclarations (facultatif) : variables, constantes, curseurs
BEGIN
  -- instructions (obligatoire)
  NULL;
EXCEPTION
  -- traitement des erreurs (facultatif)
  WHEN OTHERS THEN
    RAISE;
END;
/
```

- Seule la partie `BEGIN … END;` est obligatoire ; elle doit contenir au moins une instruction (`NULL;` est l'instruction « ne rien faire »).
- Chaque instruction se termine par un point-virgule.
- Dans SQL*Plus, SQLcl ou un script SQL Developer, la **barre oblique `/`** seule sur sa ligne envoie le bloc à la base pour exécution.

## Afficher un message : DBMS_OUTPUT

Le package fourni `DBMS_OUTPUT` écrit des lignes dans un tampon que l'outil affiche à la fin de l'exécution, à condition de l'avoir activé :

```plsql
SET SERVEROUTPUT ON

BEGIN
  DBMS_OUTPUT.PUT_LINE('Bonjour depuis PL/SQL');
END;
/
```

`SET SERVEROUTPUT ON` est une commande de SQL*Plus et SQLcl (SQL Developer l'accepte dans un script). `DBMS_OUTPUT` sert à **déboguer et à apprendre** : une application ne lit pas ce tampon, elle reçoit des résultats par des paramètres ou des requêtes.

## Déclarer des variables

```plsql
DECLARE
  v_compteur   PLS_INTEGER := 0;
  v_libelle    VARCHAR2(100);
  v_embauche   DATE := DATE '2026-11-02';
  v_actif      BOOLEAN := TRUE;
  c_taux       CONSTANT NUMBER := 0.03;
  v_dept       NUMBER(4) NOT NULL := 20;
BEGIN
  v_libelle := 'Augmentation de ' || (c_taux * 100) || ' %';
  DBMS_OUTPUT.PUT_LINE(v_libelle);
END;
/
```

- La syntaxe est `nom type [:= valeur];` ; l'affectation s'écrit **`:=`** (le `=` seul sert à comparer).
- Une variable non initialisée vaut `NULL`.
- `CONSTANT` interdit toute modification ; `NOT NULL` impose une valeur initiale.
- `BOOLEAN` (`TRUE`, `FALSE`, `NULL`) existe en PL/SQL ; `DBMS_OUTPUT.PUT_LINE` attend du texte et n'affiche pas directement un booléen.
- `PLS_INTEGER` est un entier efficace pour les compteurs.

> Convention répandue : préfixer les variables par `v_`, les constantes par `c_`, les paramètres par `p_`. Cela évite surtout qu'une variable porte le même nom qu'une colonne, source de bugs silencieux (voir plus bas).

## Ancrer les types : %TYPE et %ROWTYPE

Plutôt que de recopier `VARCHAR2(30)` en espérant qu'il corresponde à la colonne, **ancrez** la variable sur la colonne :

```plsql
DECLARE
  v_nom     employes.nom%TYPE;        -- même type que la colonne NOM
  v_salaire employes.salaire%TYPE;
  r_emp     employes%ROWTYPE;         -- un enregistrement avec toutes les colonnes
BEGIN
  NULL;
END;
/
```

Si la colonne est un jour agrandie, le code s'adapte sans modification. `r_emp.prenom`, `r_emp.salaire`… désignent les champs de l'enregistrement.

## Lire une ligne : SELECT … INTO

En PL/SQL, un `SELECT` doit dire **où ranger** le résultat, avec `INTO` :

```plsql
DECLARE
  v_prenom  employes.prenom%TYPE;
  v_nom     employes.nom%TYPE;
  v_salaire employes.salaire%TYPE;
BEGIN
  SELECT prenom, nom, salaire
  INTO v_prenom, v_nom, v_salaire
  FROM employes
  WHERE emp_id = 6;

  DBMS_OUTPUT.PUT_LINE(v_prenom || ' ' || v_nom || ' gagne ' || v_salaire);
END;
/
```

```text
Thomas Girard gagne 4200
```

`SELECT … INTO` doit renvoyer **exactement une ligne** : aucune ligne lève l'exception `NO_DATA_FOUND`, plusieurs lignes lèvent `TOO_MANY_ROWS` (leçon 3). Pour plusieurs lignes, on utilise un curseur (leçon 2).

Avec `%ROWTYPE`, on récupère toute la ligne d'un coup :

```plsql
DECLARE
  r_emp employes%ROWTYPE;
BEGIN
  SELECT * INTO r_emp FROM employes WHERE emp_id = 9;
  DBMS_OUTPUT.PUT_LINE(r_emp.prenom || ' : commission ' || NVL(r_emp.commission, 0));
END;
/
```

```text
Léa : commission 500
```

> Piège des noms : dans `WHERE nom = nom`, PL/SQL comprend **deux fois la colonne** si une variable s'appelle aussi `nom` ; la condition est toujours vraie (sauf NULL). D'où l'intérêt des préfixes `v_` et `p_`.

Les instructions `INSERT`, `UPDATE`, `DELETE` et `COMMIT` s'écrivent directement dans un bloc, en utilisant les variables comme valeurs.

## Conditions : IF et CASE

```plsql
DECLARE
  v_salaire employes.salaire%TYPE;
  v_tranche VARCHAR2(20);
BEGIN
  SELECT salaire INTO v_salaire FROM employes WHERE emp_id = 4;

  IF v_salaire >= 6000 THEN
    v_tranche := 'haute';
  ELSIF v_salaire >= 4000 THEN
    v_tranche := 'intermédiaire';
  ELSE
    v_tranche := 'standard';
  END IF;

  DBMS_OUTPUT.PUT_LINE('Tranche : ' || v_tranche);
END;
/
```

```text
Tranche : intermédiaire
```

Attention à l'orthographe : **`ELSIF`** (sans E au milieu) et `END IF;` en deux mots.

L'instruction `CASE` est pratique pour les choix multiples ; elle se termine par `END CASE;` :

```plsql
CASE v_dept
  WHEN 20 THEN v_libelle := 'Informatique';
  WHEN 30 THEN v_libelle := 'Commercial';
  ELSE v_libelle := 'Autre';
END CASE;
```

> Sans `ELSE`, une instruction `CASE` dont aucune branche ne correspond lève l'exception `CASE_NOT_FOUND`, contrairement à l'expression `CASE` de SQL qui renvoie NULL.

## Les boucles

| Boucle | Usage |
|---|---|
| `LOOP … EXIT WHEN cond; … END LOOP;` | boucle de base, sortie explicite |
| `WHILE cond LOOP … END LOOP;` | tant que la condition est vraie |
| `FOR i IN a..b LOOP … END LOOP;` | compteur de `a` à `b` (`REVERSE` pour décompter) |

```plsql
BEGIN
  FOR i IN 1..3 LOOP
    DBMS_OUTPUT.PUT_LINE('Tour ' || i);
  END LOOP;
END;
/
```

```text
Tour 1
Tour 2
Tour 3
```

La variable `i` est déclarée automatiquement, n'existe que dans la boucle et ne peut pas être modifiée. `CONTINUE WHEN cond;` passe directement au tour suivant.

## À retenir

- Un bloc : `DECLARE` (facultatif), `BEGIN … END;` (obligatoire), `EXCEPTION` (facultatif) ; `/` l'exécute dans SQL*Plus.
- Affectation `:=`, `CONSTANT`, `NOT NULL` ; une variable non initialisée vaut NULL.
- `%TYPE` et `%ROWTYPE` ancrent les types sur la table.
- `SELECT … INTO` doit renvoyer exactement une ligne.
- `IF … ELSIF … ELSE … END IF;`, `CASE … END CASE;`, boucles `LOOP`, `WHILE`, `FOR`.

## Exercices

### Exercice 1 — Fiche d'un employé

Écrivez un bloc qui lit l'employé 10 dans un enregistrement `%ROWTYPE` et affiche son prénom, son nom et sa rémunération mensuelle totale (salaire + commission).

```solution-plsql
DECLARE
  r_emp employes%ROWTYPE;
BEGIN
  SELECT * INTO r_emp FROM employes WHERE emp_id = 10;
  DBMS_OUTPUT.PUT_LINE(r_emp.prenom || ' ' || r_emp.nom || ' : '
                       || (r_emp.salaire + NVL(r_emp.commission, 0)));
END;
/
-- Affiche : Mehdi Bouaziz : 3800
```

### Exercice 2 — Table de multiplication

Affichez la table de multiplication de 7, de 7 × 1 à 7 × 5, avec une boucle `FOR`.

```solution-plsql
BEGIN
  FOR i IN 1..5 LOOP
    DBMS_OUTPUT.PUT_LINE('7 x ' || i || ' = ' || 7 * i);
  END LOOP;
END;
/
-- 7 x 1 = 7 … 7 x 5 = 35
```

### Exercice 3 — Prime selon l'ancienneté

Écrivez un bloc qui lit la date d'embauche de l'employé 5 et calcule une prime : 500 si plus de 5 ans d'ancienneté au 1er novembre 2026, 200 sinon. Affichez le résultat.

```solution-plsql
DECLARE
  v_embauche employes.date_embauche%TYPE;
  v_annees   NUMBER;
  v_prime    NUMBER;
BEGIN
  SELECT date_embauche INTO v_embauche FROM employes WHERE emp_id = 5;
  v_annees := TRUNC(MONTHS_BETWEEN(DATE '2026-11-01', v_embauche) / 12);
  IF v_annees > 5 THEN
    v_prime := 500;
  ELSE
    v_prime := 200;
  END IF;
  DBMS_OUTPUT.PUT_LINE('Ancienneté ' || v_annees || ' ans, prime ' || v_prime);
END;
/
-- Inès Moreau, embauchée le 19/11/2018 : Ancienneté 7 ans, prime 500
```
"""

M3_L2 = r"""
## Qu'est-ce qu'un curseur ?

Un **curseur** est une zone de travail dans laquelle Oracle exécute une requête et conserve son résultat, que le programme parcourt ensuite **ligne par ligne**. Il en existe deux sortes :

- les curseurs **implicites**, créés automatiquement pour chaque `SELECT … INTO`, `INSERT`, `UPDATE`, `DELETE` ;
- les curseurs **explicites**, que vous déclarez pour parcourir une requête qui renvoie plusieurs lignes.

## Le curseur implicite et ses attributs

Après un ordre DML, les attributs du curseur implicite `SQL` renseignent sur ce qui s'est passé :

| Attribut | Signification |
|---|---|
| `SQL%ROWCOUNT` | nombre de lignes traitées par le dernier ordre |
| `SQL%FOUND` | vrai si au moins une ligne a été traitée |
| `SQL%NOTFOUND` | vrai si aucune ligne n'a été traitée |

```plsql
BEGIN
  UPDATE employes
  SET salaire = salaire * 1.02
  WHERE dept_id = 20;

  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' salaire(s) modifié(s)');
  ROLLBACK;   -- simple démonstration : on annule
END;
/
```

```text
5 salaire(s) modifié(s)
```

C'est le moyen standard de vérifier qu'un `UPDATE` ou un `DELETE` a bien trouvé sa cible :

```plsql
UPDATE employes SET poste = 'Développeur senior' WHERE emp_id = 99;
IF SQL%NOTFOUND THEN
  DBMS_OUTPUT.PUT_LINE('Aucun employé 99');
END IF;
```

> Un `UPDATE` qui ne trouve aucune ligne **n'est pas une erreur** : aucune exception n'est levée. Testez `SQL%ROWCOUNT` si ce cas doit être signalé.

Lisez ces attributs **immédiatement** après l'ordre concerné : l'ordre SQL suivant les écrase.

## Le curseur explicite : OPEN, FETCH, CLOSE

```plsql
DECLARE
  CURSOR c_commerciaux IS
    SELECT prenom, nom, salaire
    FROM employes
    WHERE dept_id = 30
    ORDER BY nom;
  r_com c_commerciaux%ROWTYPE;
BEGIN
  OPEN c_commerciaux;
  LOOP
    FETCH c_commerciaux INTO r_com;
    EXIT WHEN c_commerciaux%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(r_com.prenom || ' ' || r_com.nom);
  END LOOP;
  DBMS_OUTPUT.PUT_LINE(c_commerciaux%ROWCOUNT || ' ligne(s) lue(s)');
  CLOSE c_commerciaux;
END;
/
```

```text
Mehdi Bouaziz
Nadia Cherif
Léa Garnier
3 ligne(s) lue(s)
```

Les quatre étapes :

1. **déclarer** le curseur (`CURSOR nom IS requête;`) ;
2. **ouvrir** (`OPEN`) : la requête est exécutée ;
3. **lire** (`FETCH … INTO`) une ligne à chaque appel, jusqu'à `%NOTFOUND` ;
4. **fermer** (`CLOSE`) pour libérer les ressources.

Les attributs `%FOUND`, `%NOTFOUND`, `%ROWCOUNT` et `%ISOPEN` existent aussi pour les curseurs explicites. Le `EXIT WHEN` doit suivre **immédiatement** le `FETCH` : sinon la dernière ligne serait traitée deux fois.

## La boucle FOR de curseur : la forme à préférer

La boucle `FOR` ouvre le curseur, lit chaque ligne dans un enregistrement déclaré automatiquement et ferme le curseur, même en cas de sortie anticipée :

```plsql
BEGIN
  FOR r IN (SELECT prenom, nom, salaire
            FROM employes
            WHERE dept_id = 30
            ORDER BY nom) LOOP
    DBMS_OUTPUT.PUT_LINE(r.prenom || ' ' || r.nom || ' : ' || r.salaire);
  END LOOP;
END;
/
```

```text
Mehdi Bouaziz : 3500
Nadia Cherif : 6800
Léa Garnier : 3500
```

Moins de code, aucun oubli de `CLOSE` possible : c'est la forme recommandée pour parcourir un résultat.

## Curseurs paramétrés

Un curseur peut recevoir des **paramètres**, ce qui permet de le réutiliser :

```plsql
DECLARE
  CURSOR c_equipe (p_manager_id employes.manager_id%TYPE) IS
    SELECT prenom, nom FROM employes
    WHERE manager_id = p_manager_id
    ORDER BY nom;
BEGIN
  FOR r IN c_equipe(5) LOOP
    DBMS_OUTPUT.PUT_LINE('Équipe d''Inès : ' || r.prenom);
  END LOOP;
  FOR r IN c_equipe(4) LOOP
    DBMS_OUTPUT.PUT_LINE('Équipe de Sarah : ' || r.prenom);
  END LOOP;
END;
/
```

```text
Équipe d'Inès : Thomas
Équipe d'Inès : Camille
Équipe de Sarah : Paul
```

(Girard précède Roux dans l'ordre alphabétique des noms, d'où Thomas avant Camille.)

## Modifier les lignes parcourues : FOR UPDATE

Pour modifier chaque ligne lue, déclarez le curseur `FOR UPDATE` : les lignes sont **verrouillées** à l'ouverture, et `WHERE CURRENT OF` désigne la ligne courante.

```plsql
DECLARE
  CURSOR c_dev IS
    SELECT emp_id, salaire FROM employes
    WHERE poste LIKE 'Développeu%'
    FOR UPDATE OF salaire;
BEGIN
  FOR r IN c_dev LOOP
    UPDATE employes
    SET salaire = r.salaire + 100
    WHERE CURRENT OF c_dev;
  END LOOP;
  ROLLBACK;   -- démonstration : en production, l'appelant validerait par COMMIT
END;
/
```

> Quand la règle est la même pour toutes les lignes, un seul `UPDATE … WHERE poste LIKE 'Développeu%'` est plus simple et bien plus rapide. Réservez la boucle aux traitements qui diffèrent vraiment d'une ligne à l'autre. Règle d'or : **ce qui peut s'écrire en un seul ordre SQL doit s'écrire en un seul ordre SQL**.

## Traiter par lots : BULK COLLECT et FORALL

Chaque `FETCH` ligne à ligne provoque un aller-retour entre le moteur PL/SQL et le moteur SQL (un *changement de contexte*). Sur de gros volumes, on charge les lignes **par lots** dans une **collection** :

```plsql
DECLARE
  TYPE t_ids IS TABLE OF employes.emp_id%TYPE;
  v_ids t_ids;
BEGIN
  SELECT emp_id BULK COLLECT INTO v_ids
  FROM employes
  WHERE dept_id = 20;

  DBMS_OUTPUT.PUT_LINE(v_ids.COUNT || ' employés chargés');

  FORALL i IN 1..v_ids.COUNT
    UPDATE employes SET salaire = salaire + 50 WHERE emp_id = v_ids(i);

  ROLLBACK;   -- démonstration
END;
/
```

```text
5 employés chargés
```

- `BULK COLLECT INTO` remplit la collection en une seule opération ; `v_ids(1)` est le premier élément, `.COUNT` leur nombre.
- `FORALL` envoie tous les ordres DML en une seule fois au moteur SQL.
- Sur une très grande table, combinez `FETCH … BULK COLLECT INTO … LIMIT 1000` dans une boucle pour ne pas saturer la mémoire.

## Renvoyer un résultat : SYS_REFCURSOR

Une **variable curseur** (`SYS_REFCURSOR`) pointe vers un curseur ouvert que l'on peut transmettre à un autre programme, par exemple à une application Java ou Python qui lira les lignes. Vous la rencontrerez comme paramètre de sortie de procédures :

```plsql
DECLARE
  v_cur SYS_REFCURSOR;
BEGIN
  OPEN v_cur FOR SELECT prenom, nom FROM employes WHERE dept_id = 40;
  -- v_cur peut être transmis à l'appelant, qui le lira puis le fermera
  CLOSE v_cur;
END;
/
```

## À retenir

- Curseur implicite : `SQL%ROWCOUNT`, `SQL%FOUND`, `SQL%NOTFOUND`, à lire juste après l'ordre DML.
- Curseur explicite : `CURSOR … IS`, `OPEN`, `FETCH … INTO`, `EXIT WHEN %NOTFOUND`, `CLOSE`.
- La boucle `FOR r IN (requête)` ou `FOR r IN curseur` est la forme la plus sûre.
- `FOR UPDATE` + `WHERE CURRENT OF` pour modifier la ligne courante ; mais un seul ordre SQL vaut mieux qu'une boucle.
- `BULK COLLECT` et `FORALL` traitent par lots les gros volumes.

## Exercices

### Exercice 1 — Liste des managers

Avec une boucle `FOR` sur une requête, affichez le prénom de chaque employé qui encadre au moins une personne, avec le nombre de personnes qu'il encadre directement, triés par `emp_id`.

```solution-plsql
BEGIN
  FOR r IN (SELECT m.emp_id, m.prenom, COUNT(*) AS nb
            FROM employes m
            JOIN employes e ON e.manager_id = m.emp_id
            GROUP BY m.emp_id, m.prenom
            ORDER BY m.emp_id) LOOP
    DBMS_OUTPUT.PUT_LINE(r.prenom || ' encadre ' || r.nb || ' personne(s)');
  END LOOP;
END;
/
-- Claire 3, Hugo 2, Nadia 2, Sarah 1, Inès 2
```

### Exercice 2 — Vérifier une suppression

Écrivez un bloc qui supprime les départements sans aucun employé, affiche le nombre de départements supprimés, puis annule la suppression.

```solution-plsql
BEGIN
  DELETE FROM departements d
  WHERE NOT EXISTS (SELECT 1 FROM employes e WHERE e.dept_id = d.dept_id);
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' département(s) supprimé(s)');
  ROLLBACK;
END;
/
-- 1 département(s) supprimé(s) : le 50, Juridique, qui n'a aucun employé
```

### Exercice 3 — Curseur paramétré

Déclarez un curseur paramétré par un numéro de département qui renvoie les employés gagnant plus que la moyenne de ce département. Parcourez-le pour les départements 20 et 30.

```solution-plsql
DECLARE
  CURSOR c_au_dessus (p_dept NUMBER) IS
    SELECT prenom, salaire FROM employes
    WHERE dept_id = p_dept
      AND salaire > (SELECT AVG(salaire) FROM employes WHERE dept_id = p_dept);
BEGIN
  FOR r IN c_au_dessus(20) LOOP
    DBMS_OUTPUT.PUT_LINE('20 : ' || r.prenom || ' (' || r.salaire || ')');
  END LOOP;
  FOR r IN c_au_dessus(30) LOOP
    DBMS_OUTPUT.PUT_LINE('30 : ' || r.prenom || ' (' || r.salaire || ')');
  END LOOP;
END;
/
-- 20 : Hugo (7200) ; 30 : Nadia (6800). Moyennes : 4860 et 4600.
```
"""

M3_L3 = r"""
## Quand quelque chose tourne mal

Une erreur à l'exécution (ligne introuvable, division par zéro, violation de contrainte…) lève une **exception** : l'exécution normale s'interrompt et le contrôle passe à la section `EXCEPTION` du bloc. Si le bloc ne la traite pas, l'exception **remonte** au bloc englobant, puis à l'appelant (l'outil ou l'application), qui affiche l'erreur `ORA-…`.

```plsql
DECLARE
  v_nom employes.nom%TYPE;
BEGIN
  SELECT nom INTO v_nom FROM employes WHERE emp_id = 99;
  DBMS_OUTPUT.PUT_LINE('Trouvé : ' || v_nom);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('Employé 99 introuvable');
END;
/
```

```text
Employé 99 introuvable
```

La ligne « Trouvé » n'est jamais exécutée : dès l'exception, le contrôle saute au gestionnaire correspondant.

## Les exceptions prédéfinies

Oracle nomme les erreurs les plus courantes :

| Exception | Code | Cause |
|---|---|---|
| `NO_DATA_FOUND` | ORA-01403 | `SELECT … INTO` sans aucune ligne |
| `TOO_MANY_ROWS` | ORA-01422 | `SELECT … INTO` avec plusieurs lignes |
| `ZERO_DIVIDE` | ORA-01476 | division par zéro |
| `DUP_VAL_ON_INDEX` | ORA-00001 | doublon sur une clé primaire ou unique |
| `VALUE_ERROR` | ORA-06502 | conversion ou taille incorrecte (texte trop long pour la variable…) |
| `INVALID_NUMBER` | ORA-01722 | texte non numérique converti en nombre dans un ordre SQL |
| `CASE_NOT_FOUND` | ORA-06592 | instruction `CASE` sans branche correspondante ni `ELSE` |

```plsql
DECLARE
  v_salaire employes.salaire%TYPE;
BEGIN
  SELECT salaire INTO v_salaire FROM employes WHERE dept_id = 20;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('Aucun employé dans ce département');
  WHEN TOO_MANY_ROWS THEN
    DBMS_OUTPUT.PUT_LINE('Plusieurs employés : utilisez un curseur');
END;
/
```

```text
Plusieurs employés : utilisez un curseur
```

Le département 20 compte cinq employés : le `SELECT … INTO` lève `TOO_MANY_ROWS`.

## WHEN OTHERS, SQLCODE et SQLERRM

`WHEN OTHERS` attrape **toutes** les exceptions non traitées par les clauses précédentes ; il se place en dernier. Les fonctions `SQLCODE` (numéro) et `SQLERRM` (message) décrivent l'erreur :

```plsql
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE('Erreur ' || SQLCODE || ' : ' || SQLERRM);
    RAISE;   -- relance l'exception d'origine
```

`SQLCODE` est négatif pour les erreurs Oracle (`-1476` pour ORA-01476), avec une exception notable : `+100` pour `NO_DATA_FOUND`.

> Le pire anti-modèle PL/SQL : `WHEN OTHERS THEN NULL;`. L'erreur disparaît sans trace, le programme continue sur des données incohérentes et personne ne sait pourquoi. Un `WHEN OTHERS` doit **journaliser puis relancer** (`RAISE;`), ou être réservé au niveau le plus haut de l'application.

Pour journaliser, `DBMS_UTILITY.FORMAT_ERROR_BACKTRACE` donne en plus la ligne où l'erreur s'est produite.

## Déclarer ses propres exceptions

Une règle métier violée n'est pas une erreur Oracle : c'est à vous de la signaler. Première manière, une exception **nommée** :

```plsql
DECLARE
  e_salaire_trop_bas EXCEPTION;
  v_salaire employes.salaire%TYPE := 1500;
BEGIN
  IF v_salaire < 1800 THEN
    RAISE e_salaire_trop_bas;
  END IF;
  DBMS_OUTPUT.PUT_LINE('Salaire accepté');
EXCEPTION
  WHEN e_salaire_trop_bas THEN
    DBMS_OUTPUT.PUT_LINE('Salaire inférieur au minimum de l''entreprise');
END;
/
```

```text
Salaire inférieur au minimum de l'entreprise
```

## RAISE_APPLICATION_ERROR

Seconde manière, la plus utilisée dans les procédures : **`RAISE_APPLICATION_ERROR`** lève une erreur avec un numéro et un message **que l'application appelante reçoit** comme n'importe quelle erreur Oracle.

```plsql
BEGIN
  UPDATE employes SET salaire = 3000 WHERE emp_id = 99;
  IF SQL%ROWCOUNT = 0 THEN
    RAISE_APPLICATION_ERROR(-20001, 'Employé 99 inconnu');
  END IF;
END;
/
-- Le bloc échoue avec l'erreur ORA-20001 et le message « Employé 99 inconnu »
```

- Les numéros autorisés vont de **-20000 à -20999** : réservez une plage par domaine (par exemple -20100 à -20199 pour les congés) et documentez-la.
- Le message est limité en taille : restez concis et précis (« Employé 99 inconnu » plutôt que « Erreur »).

## Nommer une erreur Oracle : PRAGMA EXCEPTION_INIT

Beaucoup d'erreurs Oracle n'ont pas de nom prédéfini, comme ORA-02292 (« des lignes enfants existent » : on tente de supprimer un parent encore référencé). `PRAGMA EXCEPTION_INIT` associe un nom à un code :

```plsql
DECLARE
  e_enfants_existants EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_enfants_existants, -2292);
BEGIN
  DELETE FROM departements WHERE dept_id = 20;
EXCEPTION
  WHEN e_enfants_existants THEN
    DBMS_OUTPUT.PUT_LINE('Département 20 non supprimé : il a encore des employés');
END;
/
```

```text
Département 20 non supprimé : il a encore des employés
```

Le code s'écrit **sans les zéros de tête** et en négatif : `-2292` pour ORA-02292.

## Propagation et blocs imbriqués

Un bloc peut contenir d'autres blocs, chacun avec sa section `EXCEPTION`. Une exception traitée dans un bloc interne n'interrompt **pas** le bloc externe : c'est la technique pour « ignorer » proprement une erreur prévue, ligne par ligne, dans une boucle.

```plsql
BEGIN
  FOR i IN 1..3 LOOP
    BEGIN
      IF i = 2 THEN
        RAISE_APPLICATION_ERROR(-20002, 'Ligne ' || i || ' rejetée');
      END IF;
      DBMS_OUTPUT.PUT_LINE('Ligne ' || i || ' traitée');
    EXCEPTION
      WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE('Rejet : ' || i);
    END;
  END LOOP;
END;
/
```

```text
Ligne 1 traitée
Rejet : 2
Ligne 3 traitée
```

(Dans une vraie reprise de données, le gestionnaire écrirait le rejet et `SQLERRM` dans une table de journal.)

Trois règles à connaître :

- une exception levée dans la section `DECLARE` (initialisation impossible) n'est **pas** traitée par la section `EXCEPTION` du même bloc : elle remonte au bloc englobant ;
- une exception levée **dans** un gestionnaire remonte, elle aussi, au bloc englobant ;
- si une exception n'est traitée nulle part, Oracle annule les modifications effectuées par l'appel qui a échoué ; les modifications antérieures de la transaction, elles, restent en attente de `COMMIT` ou de `ROLLBACK`.

## À retenir

- Une exception interrompt le bloc et passe à la section `EXCEPTION` ; non traitée, elle remonte à l'appelant.
- Prédéfinies : `NO_DATA_FOUND`, `TOO_MANY_ROWS`, `ZERO_DIVIDE`, `DUP_VAL_ON_INDEX`, `VALUE_ERROR`…
- `RAISE_APPLICATION_ERROR(-20000 à -20999, message)` signale une règle métier à l'application.
- `PRAGMA EXCEPTION_INIT` nomme une erreur Oracle ; `SQLCODE` et `SQLERRM` la décrivent.
- Jamais de `WHEN OTHERS THEN NULL;` : journalisez et relancez avec `RAISE;`.

## Exercices

### Exercice 1 — Recherche par e-mail

Écrivez un bloc qui recherche l'employé dont l'e-mail est `paul.robin@exemple.fr` et affiche son poste. Prévoyez le cas où l'adresse n'existe pas.

```solution-plsql
DECLARE
  v_poste employes.poste%TYPE;
BEGIN
  SELECT poste INTO v_poste
  FROM employes
  WHERE email = 'paul.robin@exemple.fr';
  DBMS_OUTPUT.PUT_LINE('Poste : ' || v_poste);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('Adresse inconnue');
END;
/
-- Poste : Chargé de recrutement
-- TOO_MANY_ROWS est impossible ici : la contrainte UNIQUE garantit au plus une ligne.
```

### Exercice 2 — Doublon de clé

Tentez d'insérer un département 10 (qui existe déjà) et traitez l'erreur avec l'exception prédéfinie appropriée.

```solution-plsql
BEGIN
  INSERT INTO departements (dept_id, nom, ville) VALUES (10, 'Doublon', 'Paris');
EXCEPTION
  WHEN DUP_VAL_ON_INDEX THEN
    DBMS_OUTPUT.PUT_LINE('Le département 10 existe déjà');
END;
/
```

### Exercice 3 — Règle métier

Écrivez un bloc qui augmente de 10 % le salaire de l'employé 8, mais lève une erreur applicative -20003 si le nouveau salaire dépasse celui de son manager. Testez-le.

```solution-plsql
DECLARE
  v_nouveau  employes.salaire%TYPE;
  v_manager  employes.salaire%TYPE;
BEGIN
  SELECT e.salaire * 1.10, m.salaire
  INTO v_nouveau, v_manager
  FROM employes e
  JOIN employes m ON m.emp_id = e.manager_id
  WHERE e.emp_id = 8;

  IF v_nouveau > v_manager THEN
    RAISE_APPLICATION_ERROR(-20003, 'Le salaire dépasserait celui du manager');
  END IF;

  UPDATE employes SET salaire = v_nouveau WHERE emp_id = 8;
  DBMS_OUTPUT.PUT_LINE('Nouveau salaire : ' || v_nouveau);
END;
/
-- Julien : 3900 × 1,10 = 4290, inférieur aux 7200 de Hugo → mise à jour effectuée
-- Affiche : Nouveau salaire : 4290. Faites ensuite ROLLBACK pour conserver la base de la formation.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Procédures, packages et déclencheurs
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Des blocs anonymes aux sous-programmes stockés

Un bloc anonyme disparaît après exécution. Une **procédure** ou une **fonction stockée** est compilée et **enregistrée dans le schéma** : on l'appelle par son nom, depuis un autre bloc, un déclencheur, une application ou un outil de planification. Avantages :

- la règle métier est écrite **une seule fois**, au plus près des données ;
- l'application n'a besoin que du droit d'**exécuter** la procédure, pas d'accéder aux tables (module 5) ;
- le code est compilé et ses dépendances sont suivies par Oracle (`USER_OBJECTS.STATUS`).

| | Procédure | Fonction |
|---|---|---|
| Rôle | effectue une action | calcule et **renvoie une valeur** |
| Appel | instruction : `augmenter_salaire(6, 3);` | expression : `v := anciennete(…);` |
| Dans un `SELECT` | non | oui (sous conditions) |

## Créer une procédure

```plsql
CREATE OR REPLACE PROCEDURE augmenter_salaire (
  p_emp_id IN employes.emp_id%TYPE,
  p_pct    IN NUMBER DEFAULT 5
) IS
BEGIN
  IF p_pct <= 0 OR p_pct > 20 THEN
    RAISE_APPLICATION_ERROR(-20010, 'Pourcentage hors limites : ' || p_pct);
  END IF;

  UPDATE employes
  SET salaire = ROUND(salaire * (1 + p_pct / 100), 2)
  WHERE emp_id = p_emp_id;

  IF SQL%ROWCOUNT = 0 THEN
    RAISE_APPLICATION_ERROR(-20011, 'Employé inconnu : ' || p_emp_id);
  END IF;
END augmenter_salaire;
/
```

Points de syntaxe :

- `CREATE OR REPLACE` crée la procédure ou remplace la version existante (en conservant les privilèges accordés dessus) ;
- `IS` (ou `AS`, équivalent) remplace le mot `DECLARE` : les variables locales se déclarent entre `IS` et `BEGIN` ;
- les types des paramètres s'écrivent **sans taille** : `VARCHAR2`, `NUMBER`, et non `VARCHAR2(30)` ; `%TYPE` est encore mieux ;
- `DEFAULT` rend un paramètre facultatif ;
- répéter le nom après `END` est facultatif mais aide à la lecture.

Si la compilation échoue, l'outil affiche un avertissement : `SHOW ERRORS` (SQL*Plus, SQLcl) ou la vue `USER_ERRORS` donnent le détail.

## Appeler une procédure

```plsql
-- Dans SQL*Plus / SQLcl : raccourci pour un bloc d'une ligne
EXEC augmenter_salaire(6, 3)
ROLLBACK

-- Dans un bloc : notation par position, puis par nom
BEGIN
  augmenter_salaire(7);                          -- p_pct prend sa valeur par défaut (5)
  augmenter_salaire(p_emp_id => 8, p_pct => 2);  -- notation nommée, plus lisible
  ROLLBACK;                                      -- démonstration : on annule
END;
/
```

> La procédure ne fait **pas** de `COMMIT` : c'est l'appelant qui décide de la fin de la transaction. Ainsi, plusieurs appels peuvent être validés ou annulés **ensemble**. C'est la règle à suivre pour la quasi-totalité de vos procédures.

## Les modes de paramètres : IN, OUT, IN OUT

| Mode | Sens | Dans la procédure |
|---|---|---|
| `IN` (par défaut) | appelant → procédure | lecture seule |
| `OUT` | procédure → appelant | à affecter (NULL au départ) |
| `IN OUT` | dans les deux sens | lu puis modifié |

```plsql
CREATE OR REPLACE PROCEDURE stats_departement (
  p_dept_id IN  departements.dept_id%TYPE,
  p_nb      OUT NUMBER,
  p_masse   OUT NUMBER
) IS
BEGIN
  SELECT COUNT(*), NVL(SUM(salaire), 0)
  INTO p_nb, p_masse
  FROM employes
  WHERE dept_id = p_dept_id;
END stats_departement;
/

DECLARE
  v_nb    NUMBER;
  v_masse NUMBER;
BEGIN
  stats_departement(20, v_nb, v_masse);
  DBMS_OUTPUT.PUT_LINE(v_nb || ' employés, masse salariale ' || v_masse);
END;
/
```

```text
5 employés, masse salariale 24300
```

Un paramètre `OUT` exige une **variable** à l'appel : on ne peut pas passer une constante comme `20` à sa place. Ici, `COUNT(*)` sans `GROUP BY` renvoie toujours une ligne, donc pas de `NO_DATA_FOUND`, même pour un département vide (0 et 0).

## Créer une fonction

Une fonction déclare le type de son résultat avec `RETURN` et doit exécuter une instruction `RETURN valeur;` :

```plsql
CREATE OR REPLACE FUNCTION remuneration_annuelle (
  p_emp_id IN employes.emp_id%TYPE
) RETURN NUMBER IS
  v_total NUMBER;
BEGIN
  SELECT (salaire + NVL(commission, 0)) * 12
  INTO v_total
  FROM employes
  WHERE emp_id = p_emp_id;
  RETURN v_total;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RETURN NULL;
END remuneration_annuelle;
/
```

Elle s'utilise dans une expression PL/SQL **ou directement en SQL** :

```sql
SELECT prenom, nom, remuneration_annuelle(emp_id) AS annuel
FROM employes
WHERE dept_id = 30
ORDER BY emp_id;
```

```text
PRENOM | NOM     | ANNUEL
-------+---------+-------
Nadia  | Cherif  | 81600
Léa    | Garnier | 48000
Mehdi  | Bouaziz | 45600
```

Une fonction appelée depuis SQL doit respecter quelques règles : ne pas modifier de données (sinon erreur à l'exécution), n'utiliser que des paramètres `IN` et des types connus de SQL.

> Une fonction qui exécute elle-même un `SELECT`, appelée pour chaque ligne d'une grosse requête, coûte cher (une requête par ligne). Ici, une simple expression `(salaire + NVL(commission, 0)) * 12` dans la requête serait plus efficace. Une fonction se justifie quand la règle est complexe ou doit être partagée.

## Une fonction de calcul pure

Les fonctions sans accès aux tables sont idéales pour factoriser un calcul :

```plsql
CREATE OR REPLACE FUNCTION anciennete_ans (
  p_embauche  IN DATE,
  p_reference IN DATE DEFAULT SYSDATE
) RETURN NUMBER DETERMINISTIC IS
BEGIN
  RETURN TRUNC(MONTHS_BETWEEN(p_reference, p_embauche) / 12);
END anciennete_ans;
/

SELECT prenom, anciennete_ans(date_embauche, DATE '2026-11-01') AS anciennete
FROM employes
WHERE emp_id IN (1, 7);
-- Claire : 11 ; Camille : 2
```

`DETERMINISTIC` indique que la fonction renvoie toujours le même résultat pour les mêmes arguments. Ce n'est vrai que si `p_reference` est fourni : avec la valeur par défaut `SYSDATE`, le résultat change avec le temps. Ne déclarez `DETERMINISTIC` que ce qui l'est réellement.

## Gérer les sous-programmes

```sql
SELECT object_name, object_type, status
FROM user_objects
WHERE object_type IN ('PROCEDURE', 'FUNCTION')
ORDER BY object_name;

SELECT text FROM user_source
WHERE name = 'AUGMENTER_SALAIRE'
ORDER BY line;

DROP FUNCTION anciennete_ans;
```

Si une table utilisée par une procédure est modifiée, la procédure peut devenir `INVALID` ; Oracle la recompile automatiquement au prochain appel, ou vous pouvez forcer : `ALTER PROCEDURE augmenter_salaire COMPILE;`.

## À retenir

- `CREATE OR REPLACE PROCEDURE … IS … BEGIN … END;` puis `/` ; une fonction ajoute `RETURN type` et `RETURN valeur;`.
- Paramètres sans taille, modes `IN` (défaut), `OUT`, `IN OUT` ; `DEFAULT` pour les rendre facultatifs.
- Appel par position ou par nom (`p_pct => 3`) ; `EXEC` dans SQL*Plus.
- La procédure ne valide pas : l'appelant fait `COMMIT` ou `ROLLBACK`.
- Une fonction s'utilise en SQL si elle ne modifie pas de données ; `SHOW ERRORS` et `USER_ERRORS` pour la compilation.

## Exercices

### Exercice 1 — Changer de département

Écrivez une procédure `muter_employe(p_emp_id, p_dept_id)` qui change le département d'un employé et lève une erreur -20012 si l'employé n'existe pas.

```solution-plsql
CREATE OR REPLACE PROCEDURE muter_employe (
  p_emp_id  IN employes.emp_id%TYPE,
  p_dept_id IN employes.dept_id%TYPE
) IS
BEGIN
  UPDATE employes SET dept_id = p_dept_id WHERE emp_id = p_emp_id;
  IF SQL%ROWCOUNT = 0 THEN
    RAISE_APPLICATION_ERROR(-20012, 'Employé inconnu : ' || p_emp_id);
  END IF;
END muter_employe;
/
-- Un département inexistant est déjà refusé par la clé étrangère (ORA-02291).
```

### Exercice 2 — Nombre de subordonnés

Écrivez une fonction `nb_subordonnes(p_emp_id)` qui renvoie le nombre de personnes placées, directement ou indirectement, sous un employé. Utilisez-la dans un `SELECT` sur tous les employés.

```solution-plsql
CREATE OR REPLACE FUNCTION nb_subordonnes (
  p_emp_id IN employes.emp_id%TYPE
) RETURN NUMBER IS
  v_nb NUMBER;
BEGIN
  SELECT COUNT(*) - 1 INTO v_nb
  FROM employes
  START WITH emp_id = p_emp_id
  CONNECT BY PRIOR emp_id = manager_id;
  RETURN v_nb;
END nb_subordonnes;
/

SELECT prenom, nb_subordonnes(emp_id) AS equipe FROM employes ORDER BY emp_id;
-- Claire 10, Hugo 4, Nadia 2, Sarah 1, Inès 2, les autres 0
-- (pour un emp_id inexistant, COUNT(*) vaut 0 et la fonction renvoie -1 : à traiter si besoin)
```
"""

M4_L2 = r"""
## Pourquoi regrouper le code en packages ?

Après quelques semaines, un schéma compte des dizaines de procédures et fonctions isolées. Un **package** les regroupe par thème (`pkg_rh`, `pkg_paie`, `pkg_conges`) dans une seule unité. C'est la façon standard d'organiser le code PL/SQL professionnel :

- **encapsulation** : on expose une interface publique et on cache les détails ;
- **état de session** : un package peut contenir des variables qui durent pendant toute la session ;
- **dépendances maîtrisées** : modifier l'implémentation sans changer l'interface n'invalide pas les programmes appelants ;
- **droits simplifiés** : un seul `GRANT EXECUTE ON pkg_rh` donne accès à tout le package.

Oracle lui-même fournit des centaines de packages : `DBMS_OUTPUT`, `DBMS_STATS`, `DBMS_XPLAN`, `DBMS_SCHEDULER`, `DBMS_LOB`…

## Spécification et corps

Un package se compose de **deux objets** compilés séparément :

| Partie | Contenu | Visible de l'extérieur |
|---|---|---|
| **Spécification** (`PACKAGE`) | déclarations publiques : en-têtes de procédures et fonctions, types, constantes, exceptions | oui |
| **Corps** (`PACKAGE BODY`) | code de tout ce qui est déclaré dans la spécification, plus des éléments **privés** | non |

### La spécification

```plsql
CREATE OR REPLACE PACKAGE pkg_rh IS
  c_pct_max CONSTANT NUMBER := 20;

  e_employe_inconnu EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_employe_inconnu, -20021);

  FUNCTION remuneration_annuelle (p_emp_id IN employes.emp_id%TYPE) RETURN NUMBER;

  PROCEDURE augmenter (p_emp_id IN employes.emp_id%TYPE, p_pct IN NUMBER);
  PROCEDURE augmenter (p_dept_id IN departements.dept_id%TYPE, p_pct IN NUMBER, p_tout_le_dept IN BOOLEAN);

  PROCEDURE embaucher (
    p_prenom  IN employes.prenom%TYPE,
    p_nom     IN employes.nom%TYPE,
    p_email   IN employes.email%TYPE,
    p_poste   IN employes.poste%TYPE,
    p_salaire IN employes.salaire%TYPE,
    p_manager IN employes.manager_id%TYPE,
    p_dept    IN employes.dept_id%TYPE,
    p_emp_id  OUT employes.emp_id%TYPE
  );

  FUNCTION nb_augmentations RETURN PLS_INTEGER;
END pkg_rh;
/
```

La spécification est le **contrat** : les autres développeurs n'ont besoin de lire qu'elle.

### Le corps

```plsql
CREATE OR REPLACE PACKAGE BODY pkg_rh IS

  -- Variable privée : état propre à chaque session
  g_nb_augmentations PLS_INTEGER := 0;

  -- Procédure privée : absente de la spécification, invisible de l'extérieur
  PROCEDURE verifier_pct (p_pct IN NUMBER) IS
  BEGIN
    IF p_pct <= 0 OR p_pct > c_pct_max THEN
      RAISE_APPLICATION_ERROR(-20020, 'Pourcentage hors limites : ' || p_pct);
    END IF;
  END verifier_pct;

  FUNCTION remuneration_annuelle (p_emp_id IN employes.emp_id%TYPE) RETURN NUMBER IS
    v_total NUMBER;
  BEGIN
    SELECT (salaire + NVL(commission, 0)) * 12 INTO v_total
    FROM employes WHERE emp_id = p_emp_id;
    RETURN v_total;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20021, 'Employé inconnu : ' || p_emp_id);
  END remuneration_annuelle;

  PROCEDURE augmenter (p_emp_id IN employes.emp_id%TYPE, p_pct IN NUMBER) IS
  BEGIN
    verifier_pct(p_pct);
    UPDATE employes SET salaire = ROUND(salaire * (1 + p_pct / 100), 2)
    WHERE emp_id = p_emp_id;
    IF SQL%ROWCOUNT = 0 THEN
      RAISE_APPLICATION_ERROR(-20021, 'Employé inconnu : ' || p_emp_id);
    END IF;
    g_nb_augmentations := g_nb_augmentations + 1;
  END augmenter;

  PROCEDURE augmenter (p_dept_id IN departements.dept_id%TYPE, p_pct IN NUMBER, p_tout_le_dept IN BOOLEAN) IS
  BEGIN
    verifier_pct(p_pct);
    IF p_tout_le_dept THEN
      UPDATE employes SET salaire = ROUND(salaire * (1 + p_pct / 100), 2)
      WHERE dept_id = p_dept_id;
      g_nb_augmentations := g_nb_augmentations + SQL%ROWCOUNT;
    END IF;
  END augmenter;

  PROCEDURE embaucher (
    p_prenom  IN employes.prenom%TYPE,
    p_nom     IN employes.nom%TYPE,
    p_email   IN employes.email%TYPE,
    p_poste   IN employes.poste%TYPE,
    p_salaire IN employes.salaire%TYPE,
    p_manager IN employes.manager_id%TYPE,
    p_dept    IN employes.dept_id%TYPE,
    p_emp_id  OUT employes.emp_id%TYPE
  ) IS
  BEGIN
    INSERT INTO employes (emp_id, prenom, nom, email, poste, salaire, date_embauche, manager_id, dept_id)
    VALUES (seq_employes.NEXTVAL, p_prenom, p_nom, LOWER(p_email), p_poste, p_salaire,
            TRUNC(SYSDATE), p_manager, p_dept)
    RETURNING emp_id INTO p_emp_id;
  END embaucher;

  FUNCTION nb_augmentations RETURN PLS_INTEGER IS
  BEGIN
    RETURN g_nb_augmentations;
  END nb_augmentations;

END pkg_rh;
/
```

Plusieurs notions apparaissent :

- **`RETURNING emp_id INTO p_emp_id`** récupère la valeur générée par l'`INSERT` (ici par la séquence `seq_employes` du module 1 ; cela fonctionne aussi avec une colonne `IDENTITY`) ;
- **`verifier_pct`** est privée : on ne peut pas l'appeler en dehors du package. Elle doit être définie avant d'être utilisée dans le corps (ou déclarée en tête du corps) ;
- **`g_nb_augmentations`** est une variable de package déclarée dans le corps, donc privée ; on la lit grâce à la fonction publique `nb_augmentations`.

## Appeler un package

On préfixe chaque élément par le nom du package :

```plsql
DECLARE
  v_id employes.emp_id%TYPE;
BEGIN
  pkg_rh.augmenter(p_emp_id => 6, p_pct => 3);
  pkg_rh.augmenter(p_dept_id => 30, p_pct => 2, p_tout_le_dept => TRUE);
  DBMS_OUTPUT.PUT_LINE('Augmentations : ' || pkg_rh.nb_augmentations);

  pkg_rh.embaucher('Lucie', 'Perrin', 'Lucie.Perrin@exemple.fr', 'Juriste',
                   4100, 1, 50, v_id);
  DBMS_OUTPUT.PUT_LINE('Nouvel employé n° ' || v_id);
  ROLLBACK;   -- démonstration
EXCEPTION
  WHEN pkg_rh.e_employe_inconnu THEN
    DBMS_OUTPUT.PUT_LINE('Employé inconnu');
    ROLLBACK;
END;
/
-- La première ligne affichée est « Augmentations : 4 » (1 + les 3 employés du département 30),
-- dans une session neuve. Le numéro du nouvel employé dépend de l'état de la séquence.
```

L'exception publique `pkg_rh.e_employe_inconnu`, liée au code -20021 par `PRAGMA EXCEPTION_INIT`, permet à l'appelant de traiter cette erreur **par son nom**.

## La surcharge

Les deux procédures `augmenter` portent le même nom mais des paramètres différents : c'est la **surcharge** (*overloading*). Oracle choisit la bonne version d'après les arguments. Elle n'est possible que dans un package, et les versions doivent se distinguer par le nombre, l'ordre ou la **famille** de types des paramètres ; ici, la seconde a trois paramètres dont un `BOOLEAN`. Comme `p_emp_id` et `p_dept_id` sont tous deux des `NUMBER`, la notation nommée lève toute ambiguïté.

## L'état de session

Une variable déclarée au niveau du package (dans la spécification ou le corps) est initialisée au **premier appel** du package dans la session, puis conserve sa valeur jusqu'à la fin de la session. Chaque session a sa propre copie : deux utilisateurs ne partagent pas `g_nb_augmentations`.

Le corps peut se terminer par une section d'initialisation, exécutée une fois par session :

```plsql
CREATE OR REPLACE PACKAGE BODY pkg_exemple IS
  g_debut DATE;
  -- … sous-programmes …
BEGIN
  g_debut := SYSDATE;   -- exécuté au premier appel dans la session
END pkg_exemple;
/
```

> Si un package qui possède un état est recompilé pendant qu'une session l'utilise, cette session reçoit une erreur à son appel suivant (ORA-04068 : l'état du package a été réinitialisé). Évitez les états de package inutiles dans les applications qui gardent leurs connexions longtemps ouvertes.

## Dépendances : l'avantage décisif

Les programmes appelants dépendent de la **spécification**, pas du corps. Vous pouvez corriger le code du corps et le recompiler sans invalider les procédures, vues ou déclencheurs qui appellent le package. Modifier la spécification, en revanche, invalide les appelants, qui seront recompilés à leur prochain appel.

Pour supprimer : `DROP PACKAGE BODY pkg_rh;` (le corps seul) ou `DROP PACKAGE pkg_rh;` (les deux).

## À retenir

- Un package = une **spécification** publique + un **corps** qui l'implémente et peut contenir des éléments privés.
- On appelle `package.element` ; un seul `GRANT EXECUTE` couvre tout le package.
- Les variables de package forment un **état de session**, propre à chaque session.
- La surcharge permet plusieurs sous-programmes de même nom avec des paramètres différents.
- Modifier le corps n'invalide pas les appelants ; modifier la spécification, si.

## Exercices

### Exercice 1 — Lire la spécification

Dans `pkg_rh`, la procédure `verifier_pct` peut-elle être appelée depuis un bloc anonyme ? Et la constante `c_pct_max` ? Pourquoi ?

```solution-text
- verifier_pct : non. Elle n'est déclarée que dans le corps, elle est donc privée au package.
- c_pct_max : oui, sous le nom pkg_rh.c_pct_max, car elle est déclarée dans la spécification.
Tout ce qui figure dans la spécification est public ; tout ce qui n'est que dans le corps est privé.
```

### Exercice 2 — Un package de départements

Écrivez la spécification et le corps d'un package `pkg_dept` qui expose une fonction `effectif(p_dept_id)` renvoyant le nombre d'employés d'un département, et une procédure `renommer(p_dept_id, p_nom)` qui lève l'erreur -20030 si le département n'existe pas.

```solution-plsql
CREATE OR REPLACE PACKAGE pkg_dept IS
  FUNCTION effectif (p_dept_id IN departements.dept_id%TYPE) RETURN NUMBER;
  PROCEDURE renommer (p_dept_id IN departements.dept_id%TYPE, p_nom IN departements.nom%TYPE);
END pkg_dept;
/

CREATE OR REPLACE PACKAGE BODY pkg_dept IS
  FUNCTION effectif (p_dept_id IN departements.dept_id%TYPE) RETURN NUMBER IS
    v_nb NUMBER;
  BEGIN
    SELECT COUNT(*) INTO v_nb FROM employes WHERE dept_id = p_dept_id;
    RETURN v_nb;
  END effectif;

  PROCEDURE renommer (p_dept_id IN departements.dept_id%TYPE, p_nom IN departements.nom%TYPE) IS
  BEGIN
    UPDATE departements SET nom = p_nom WHERE dept_id = p_dept_id;
    IF SQL%ROWCOUNT = 0 THEN
      RAISE_APPLICATION_ERROR(-20030, 'Département inconnu : ' || p_dept_id);
    END IF;
  END renommer;
END pkg_dept;
/
-- SELECT nom, pkg_dept.effectif(dept_id) FROM departements;  → Informatique 5, Juridique 0…
```
"""

M4_L3 = r"""
## Qu'est-ce qu'un déclencheur ?

Un **déclencheur** (*trigger*) est un bloc PL/SQL stocké qu'Oracle exécute **automatiquement** quand un événement se produit : un `INSERT`, un `UPDATE` ou un `DELETE` sur une table, et aussi des événements de schéma ou de base (connexion, `CREATE`…). Personne ne l'appelle : il se déclenche, quelle que soit l'application à l'origine de la modification.

Usages typiques :

- **compléter** automatiquement des colonnes (date de modification, valeur normalisée) ;
- **auditer** : garder l'historique des modifications sensibles ;
- **contrôler** une règle qu'une contrainte `CHECK` ne sait pas exprimer.

## Anatomie d'un déclencheur

```plsql
CREATE OR REPLACE TRIGGER trg_employes_normaliser
BEFORE INSERT OR UPDATE OF email, nom ON employes
FOR EACH ROW
BEGIN
  :NEW.email := LOWER(TRIM(:NEW.email));
  :NEW.nom   := INITCAP(:NEW.nom);
END;
/
```

| Élément | Choix possibles |
|---|---|
| Moment | `BEFORE` (avant la modification) ou `AFTER` (après) |
| Événement | `INSERT`, `UPDATE` (éventuellement `OF colonne`), `DELETE`, combinables avec `OR` |
| Niveau | `FOR EACH ROW` : une fois **par ligne** ; sans cette clause : une fois **par ordre SQL** |

Avec ce déclencheur, `INSERT … VALUES (…, 'Lucie.PERRIN@Exemple.fr', …)` stocke `lucie.perrin@exemple.fr`, quelle que soit l'application qui insère.

## :NEW et :OLD

Dans un déclencheur de niveau ligne, deux pseudo-enregistrements donnent accès aux valeurs de la ligne :

| | `:OLD` | `:NEW` |
|---|---|---|
| `INSERT` | NULL partout | valeurs insérées |
| `UPDATE` | valeurs avant | valeurs après |
| `DELETE` | valeurs supprimées | NULL partout |

- On ne peut **modifier `:NEW`** que dans un déclencheur `BEFORE … FOR EACH ROW` : en `AFTER`, la ligne est déjà écrite.
- Dans la clause `WHEN` (voir plus bas), on écrit `NEW` et `OLD` **sans les deux-points**.

## Un déclencheur d'audit

Gardons l'historique de toutes les modifications de salaire :

```sql
CREATE TABLE historique_salaires (
  hist_id         NUMBER GENERATED ALWAYS AS IDENTITY CONSTRAINT pk_historique_salaires PRIMARY KEY,
  emp_id          NUMBER(6)     NOT NULL,
  ancien_salaire  NUMBER(8,2),
  nouveau_salaire NUMBER(8,2),
  modifie_par     VARCHAR2(128) NOT NULL,
  modifie_le      DATE          NOT NULL
);
```

```plsql
CREATE OR REPLACE TRIGGER trg_employes_audit_salaire
AFTER UPDATE OF salaire ON employes
FOR EACH ROW
WHEN (NEW.salaire <> OLD.salaire)
BEGIN
  INSERT INTO historique_salaires (emp_id, ancien_salaire, nouveau_salaire, modifie_par, modifie_le)
  VALUES (:OLD.emp_id, :OLD.salaire, :NEW.salaire, USER, SYSDATE);
END;
/
```

- `AFTER UPDATE OF salaire` : le déclencheur ne s'exécute que si la colonne `salaire` figure dans le `SET` de l'`UPDATE` ;
- `WHEN (NEW.salaire <> OLD.salaire)` : il ne s'exécute que si la valeur change réellement ;
- l'`INSERT` d'audit fait partie de la **même transaction** : si l'`UPDATE` est annulé par `ROLLBACK`, la ligne d'historique l'est aussi.

Après `UPDATE employes SET salaire = salaire + 100 WHERE dept_id = 40;`, la table d'historique contient deux nouvelles lignes, une pour Sarah et une pour Paul. Faites ensuite `ROLLBACK` : l'augmentation et les lignes d'historique sont annulées ensemble, et la base de la formation reste intacte.

## Un seul déclencheur pour plusieurs événements

Les prédicats `INSERTING`, `UPDATING` et `DELETING` indiquent l'événement en cours :

```plsql
CREATE OR REPLACE TRIGGER trg_departements_journal
AFTER INSERT OR UPDATE OR DELETE ON departements
FOR EACH ROW
DECLARE
  v_action VARCHAR2(10);
BEGIN
  IF INSERTING THEN
    v_action := 'CREATION';
  ELSIF UPDATING THEN
    v_action := 'MODIF';
  ELSE
    v_action := 'SUPPR';
  END IF;
  DBMS_OUTPUT.PUT_LINE(v_action || ' département ' || NVL(:NEW.dept_id, :OLD.dept_id));
END;
/
```

`UPDATING('NOM')` teste en plus si une colonne précise est modifiée. Notez que la section de déclaration d'un déclencheur commence par `DECLARE`.

## Contrôler une règle métier

Un déclencheur `BEFORE` peut **refuser** une modification en levant une erreur ; l'ordre SQL entier échoue alors.

```plsql
CREATE OR REPLACE TRIGGER trg_employes_baisse_salaire
BEFORE UPDATE OF salaire ON employes
FOR EACH ROW
WHEN (NEW.salaire < OLD.salaire)
BEGIN
  RAISE_APPLICATION_ERROR(-20040,
    'Baisse de salaire interdite pour l''employé ' || :OLD.emp_id);
END;
/
```

> Quand une contrainte déclarative suffit (`CHECK (salaire > 0)`, clé étrangère, `UNIQUE`), utilisez-la plutôt qu'un déclencheur : elle est plus rapide, toujours active et visible dans le dictionnaire.

## Déclencheur de niveau ordre

Sans `FOR EACH ROW`, le déclencheur s'exécute **une seule fois** par ordre SQL, même si l'ordre touche mille lignes (ou aucune). `:NEW` et `:OLD` n'y sont pas disponibles. Exemple : interdire les modifications de la table des employés le dimanche.

```plsql
CREATE OR REPLACE TRIGGER trg_employes_horaires
BEFORE INSERT OR UPDATE OR DELETE ON employes
BEGIN
  IF TRUNC(SYSDATE) - TRUNC(SYSDATE, 'IW') = 6 THEN
    RAISE_APPLICATION_ERROR(-20041, 'Modifications interdites le dimanche');
  END IF;
END;
/
-- Après vos essais, supprimez-le (DROP TRIGGER trg_employes_horaires;) pour ne pas être bloqué.
```

`TRUNC(date, 'IW')` renvoie le lundi de la semaine ISO : la différence vaut 0 le lundi et 6 le dimanche, quels que soient la langue et les paramètres régionaux de la session (ce qui n'est pas le cas de `TO_CHAR(SYSDATE, 'D')` ou `'DAY'`).

## Les pièges des déclencheurs

**La table mutante (ORA-04091).** Un déclencheur de niveau ligne ne peut pas **lire ni modifier la table sur laquelle il est défini** pendant que celle-ci est en cours de modification. Par exemple, un déclencheur `FOR EACH ROW` sur `employes` qui calcule `SELECT AVG(salaire) FROM employes` échoue. Solutions : déplacer la règle dans une procédure appelée par l'application, ou utiliser un déclencheur composé (*compound trigger*), qui permet de mémoriser les lignes puis de faire le contrôle une fois l'ordre terminé.

**Pas de COMMIT.** Un déclencheur ne peut pas exécuter `COMMIT` ou `ROLLBACK` (ORA-04092) : il fait partie de la transaction de l'ordre qui l'a déclenché.

**La logique cachée.** Un développeur qui lit `UPDATE employes SET salaire = …` ne voit pas les trois déclencheurs qui s'exécutent derrière. Trop de déclencheurs, ou des déclencheurs qui en déclenchent d'autres, rendent le comportement difficile à comprendre et à déboguer. Gardez-les courts, documentés, et réservez-les à ce qui doit s'appliquer **quelle que soit l'application** : audit, normalisation, contrôles transverses.

## Gérer les déclencheurs

```sql
ALTER TRIGGER trg_employes_horaires DISABLE;   -- désactiver (par exemple pour une reprise de données)
ALTER TRIGGER trg_employes_horaires ENABLE;
ALTER TABLE employes DISABLE ALL TRIGGERS;
DROP TRIGGER trg_employes_horaires;

SELECT trigger_name, trigger_type, triggering_event, status
FROM user_triggers
WHERE table_name = 'EMPLOYES';
```

Il existe aussi des déclencheurs **`INSTEAD OF`**, définis sur une vue, qui remplacent un `INSERT`, `UPDATE` ou `DELETE` impossible sur la vue par vos propres ordres sur les tables sous-jacentes.

## À retenir

- Un déclencheur s'exécute automatiquement sur un événement : `BEFORE`/`AFTER`, `INSERT`/`UPDATE [OF col]`/`DELETE`.
- `FOR EACH ROW` : une fois par ligne, avec `:OLD` et `:NEW` ; sinon une fois par ordre.
- `:NEW` ne se modifie qu'en `BEFORE … FOR EACH ROW` ; dans `WHEN`, pas de deux-points.
- `INSERTING`, `UPDATING`, `DELETING` identifient l'événement ; `RAISE_APPLICATION_ERROR` refuse la modification.
- Pièges : table mutante (ORA-04091), pas de `COMMIT`, logique cachée ; préférez les contraintes quand elles suffisent.

## Exercices

### Exercice 1 — Date de dernière modification

Ajoutez une colonne `maj_le DATE` à `departements` et écrivez un déclencheur qui la remplit automatiquement à chaque insertion ou modification.

```solution-plsql
ALTER TABLE departements ADD (maj_le DATE);

CREATE OR REPLACE TRIGGER trg_departements_maj
BEFORE INSERT OR UPDATE ON departements
FOR EACH ROW
BEGIN
  :NEW.maj_le := SYSDATE;
END;
/
-- BEFORE, car on modifie :NEW ; FOR EACH ROW, car :NEW n'existe qu'au niveau ligne.
```

### Exercice 2 — Trouver l'erreur

Ce déclencheur ne compile pas ou échoue à l'exécution. Expliquez pourquoi et corrigez-le.

```plsql
CREATE OR REPLACE TRIGGER trg_commission
AFTER INSERT ON employes
FOR EACH ROW
WHEN (:NEW.dept_id <> 30)
BEGIN
  :NEW.commission := NULL;
END;
/
```

```solution-plsql
-- Deux erreurs :
-- 1. Dans la clause WHEN, on écrit NEW sans deux-points.
-- 2. On ne peut pas modifier :NEW dans un déclencheur AFTER : il faut BEFORE.
CREATE OR REPLACE TRIGGER trg_commission
BEFORE INSERT ON employes
FOR EACH ROW
WHEN (NEW.dept_id <> 30)
BEGIN
  :NEW.commission := NULL;
END;
/
```

### Exercice 3 — Table mutante

Un collègue veut empêcher, par un déclencheur `BEFORE INSERT … FOR EACH ROW` sur `employes`, qu'un département dépasse 10 employés, en comptant les lignes de `employes` dans le déclencheur. Que va-t-il se passer et que proposez-vous ?

```solution-text
Pour un INSERT … VALUES d'une seule ligne, Oracle tolère la lecture de la table ; mais dès qu'un
ordre insère plusieurs lignes (INSERT … SELECT), la lecture de EMPLOYES dans un déclencheur de
niveau ligne lève ORA-04091 (table mutante). De plus, un UPDATE qui change dept_id échappe au
contrôle, et deux sessions qui embauchent en même temps ne voient pas les insertions non validées
l'une de l'autre. La règle n'est donc pas fiable.

Solutions : effectuer le contrôle dans la procédure d'embauche (pkg_rh.embaucher) en verrouillant
la ligne du département (SELECT … FOR UPDATE) pour éviter que deux sessions embauchent en même temps,
ou utiliser un déclencheur composé qui fait le comptage dans sa section AFTER STATEMENT.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Performances, sécurité et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Comment Oracle exécute une requête

Quand vous envoyez une requête, Oracle ne l'exécute pas « tel quel ». Il passe par plusieurs étapes :

1. **l'analyse** (*parse*) : vérification de la syntaxe, des noms et des droits ;
2. **l'optimisation** : l'**optimiseur** (*CBO*, *cost-based optimizer*) envisage plusieurs façons d'obtenir le résultat (lire toute la table, passer par un index, joindre dans tel ou tel ordre…) et choisit celle dont le **coût estimé** est le plus faible ;
3. **l'exécution** selon ce **plan d'exécution**.

Le choix de l'optimiseur repose sur des **statistiques** : nombre de lignes des tables, nombre de valeurs distinctes des colonnes, répartition des valeurs… Des statistiques absentes ou périmées sont l'une des premières causes de mauvais plans.

## Les index B-tree

Sans index, trouver l'employé dont l'e-mail est `lea.garnier@exemple.fr` oblige à lire **toute la table** (*full table scan*). Un **index** est une structure triée, séparée de la table, qui associe chaque valeur à l'adresse physique de la ligne (le **ROWID**). Le type par défaut est l'arbre équilibré, ou **B-tree** : on trouve une valeur en quelques lectures, même parmi des millions de lignes.

```sql
CREATE INDEX idx_employes_dept ON employes (dept_id);
CREATE INDEX idx_employes_manager ON employes (manager_id);
```

Points importants :

- les clés **primaires** et **uniques** reçoivent automatiquement un index ;
- les **clés étrangères ne sont pas indexées automatiquement**. Indexez-les presque toujours : elles servent aux jointures, et un index manquant sur une clé étrangère provoque des verrous plus larges lors des suppressions ou modifications de la table parente ;
- chaque index **ralentit** les `INSERT`, `UPDATE` et `DELETE` (il faut le tenir à jour) et occupe de la place : n'indexez que ce qui sert.

> Un index B-tree ne contient pas les lignes dont **toutes** les colonnes indexées sont NULL. Une condition `WHERE commission IS NULL` ne peut donc pas utiliser un index portant sur la seule colonne `commission`.

## Index composites

Un index peut porter sur plusieurs colonnes, dans un ordre qui compte :

```sql
CREATE INDEX idx_employes_dept_embauche ON employes (dept_id, date_embauche);
```

Il est très efficace pour `WHERE dept_id = 20 AND date_embauche >= DATE '2020-01-01'`, et aussi pour `WHERE dept_id = 20` seul (colonne de **tête**). Pour `WHERE date_embauche >= …` seul, il est beaucoup moins utile : les entrées sont classées d'abord par département. Mettez en tête la colonne la plus souvent filtrée par égalité. Notez qu'avec cet index, `idx_employes_dept` devient redondant.

## Ce qui empêche d'utiliser un index

| Écriture | Problème | Alternative |
|---|---|---|
| `WHERE UPPER(nom) = 'ROUX'` | fonction appliquée à la colonne indexée | index sur fonction (ci-dessous) |
| `WHERE TRUNC(date_embauche) = DATE '2024-01-08'` | idem | intervalle `>= … AND < … + 1` |
| `WHERE nom LIKE '%oux'` | joker en tête : pas de point d'entrée dans l'arbre | recherche plein texte |
| `WHERE code_postal = 69001` sur une colonne `VARCHAR2` | conversion implicite de la colonne en nombre | `WHERE code_postal = '69001'` |

Un **index sur fonction** (*function-based index*) indexe le résultat d'une expression :

```sql
CREATE INDEX idx_employes_nom_maj ON employes (UPPER(nom));

SELECT prenom, nom FROM employes WHERE UPPER(nom) = 'ROUX';
```

La requête doit utiliser **exactement** la même expression que l'index.

Il existe aussi des **index bitmap**, adaptés aux entrepôts de données (colonnes à peu de valeurs distinctes, peu de modifications concurrentes). Ils sont à proscrire sur des tables très modifiées en parallèle, car ils verrouillent de larges plages de lignes.

## Lire un plan d'exécution

`EXPLAIN PLAN` calcule le plan **estimé** d'une requête sans l'exécuter, et le package `DBMS_XPLAN` l'affiche :

```sql
EXPLAIN PLAN FOR
SELECT e.prenom, e.nom, d.nom AS departement
FROM employes e
JOIN departements d ON d.dept_id = e.dept_id
WHERE e.dept_id = 20;

SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
```

Le résultat est un tableau d'**opérations** indentées, avec pour chacune une estimation du nombre de lignes (`Rows`) et du coût (`Cost`). On le lit de l'opération la plus indentée vers la moins indentée : les opérations « enfants » alimentent leur « parent ». Les opérations les plus courantes :

| Opération | Signification |
|---|---|
| `TABLE ACCESS FULL` | lecture complète de la table |
| `INDEX UNIQUE SCAN` | recherche d'une seule valeur dans un index unique (clé primaire) |
| `INDEX RANGE SCAN` | parcours d'une plage de valeurs d'un index |
| `TABLE ACCESS BY INDEX ROWID` (ou `… BATCHED`) | lecture des lignes de la table à partir des ROWID trouvés dans l'index |
| `NESTED LOOPS` | jointure : pour chaque ligne de la première source, recherche dans la seconde (efficace pour peu de lignes) |
| `HASH JOIN` | jointure par table de hachage (efficace pour de gros volumes) |
| `SORT ORDER BY`, `HASH GROUP BY` | tri, regroupement |

> Sur notre table de 11 lignes, l'optimiseur choisira probablement `TABLE ACCESS FULL` même avec un index : lire un seul bloc de données coûte moins cher que passer par l'index. Un *full scan* n'est pas un défaut en soi ; il le devient sur une grande table quand la requête ne cherche que quelques lignes.

`EXPLAIN PLAN` donne le plan **prévu**. Pour le plan **réellement utilisé** par une requête déjà exécutée, avec les nombres de lignes réels, on utilise `DBMS_XPLAN.DISPLAY_CURSOR`, qui nécessite des droits de lecture sur des vues `V$`. L'écart entre lignes estimées et réelles est un excellent indicateur de statistiques défaillantes.

## Les statistiques

Oracle collecte automatiquement les statistiques lors d'une tâche de maintenance planifiée. Après un chargement massif, il est utile de les recalculer sans attendre :

```plsql
BEGIN
  DBMS_STATS.GATHER_TABLE_STATS(ownname => 'RH', tabname => 'EMPLOYES');
END;
/
```

```sql
SELECT table_name, num_rows, last_analyzed
FROM user_tables
WHERE table_name IN ('EMPLOYES', 'DEPARTEMENTS');
```

## Les variables liées

Chaque texte de requête **différent** doit être analysé et optimisé (*hard parse*), une opération coûteuse en CPU. Ces deux requêtes sont différentes pour Oracle :

```sql
SELECT nom FROM employes WHERE emp_id = 6;
SELECT nom FROM employes WHERE emp_id = 7;
```

Avec une **variable liée** (*bind variable*), le texte est identique et le plan est **réutilisé** depuis la mémoire partagée (*shared pool*) :

```sql
SELECT nom FROM employes WHERE emp_id = :id;
```

- En PL/SQL statique, les variables utilisées dans les requêtes sont **automatiquement** des variables liées.
- Dans une application (Java, Python, PHP…), utilisez les requêtes paramétrées de votre pilote.
- En SQL dynamique PL/SQL, utilisez `EXECUTE IMMEDIATE … USING` (leçon suivante).

Les variables liées améliorent les performances **et** protègent contre l'injection SQL : deux bonnes raisons de ne jamais concaténer des valeurs dans le texte d'une requête.

## Quelques réflexes de performance

- Écrire en un **seul ordre SQL** ce qui peut l'être, plutôt qu'une boucle PL/SQL ligne à ligne.
- Ne sélectionner que les colonnes utiles (pas de `SELECT *` dans le code applicatif).
- Indexer les clés étrangères et les colonnes très filtrées ; supprimer les index inutilisés.
- Vérifier le plan d'une requête lente avant de « deviner » ; comparer lignes estimées et réelles.
- Garder des statistiques à jour.

## À retenir

- L'optimiseur choisit un **plan** selon un coût estimé à partir des **statistiques**.
- Index B-tree automatiques sur clés primaires et uniques ; **indexez les clés étrangères** vous-même.
- Une fonction sur la colonne, un joker en tête ou une conversion implicite empêchent l'usage d'un index ; un index sur fonction peut aider.
- `EXPLAIN PLAN FOR …` puis `DBMS_XPLAN.DISPLAY` ; `TABLE ACCESS FULL`, `INDEX RANGE SCAN`, `NESTED LOOPS`, `HASH JOIN`.
- Les **variables liées** évitent les analyses répétées et l'injection SQL.

## Exercices

### Exercice 1 — Quels index créer ?

Une table `conges (conge_id PK, emp_id FK, type_code FK, date_debut, date_fin, statut)` est interrogée surtout par « les congés d'un employé, triés par date de début ». Quels index proposez-vous ?

```solution-sql
-- La clé primaire est déjà indexée automatiquement.
-- Index composite : filtre par employé (égalité) puis plage/tri par date ; il indexe aussi la clé étrangère emp_id.
CREATE INDEX idx_conges_emp_debut ON conges (emp_id, date_debut);
-- Index sur l'autre clé étrangère
CREATE INDEX idx_conges_type ON conges (type_code);
```

### Exercice 2 — Réécrire pour l'index

Réécrivez cette requête pour qu'elle puisse utiliser un index ordinaire sur `date_embauche`.

```sql
SELECT prenom FROM employes
WHERE TO_CHAR(date_embauche, 'YYYY') = '2016';
```

```solution-sql
SELECT prenom FROM employes
WHERE date_embauche >= DATE '2016-01-01'
  AND date_embauche <  DATE '2017-01-01';
-- Sarah et Hugo. La colonne n'est plus transformée : l'index peut servir.
```

### Exercice 3 — Analyser un plan

Obtenez le plan d'exécution de `SELECT * FROM employes WHERE emp_id = 7`. Quelle opération d'accès attendez-vous et pourquoi ?

```solution-sql
EXPLAIN PLAN FOR SELECT * FROM employes WHERE emp_id = 7;
SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
-- On attend un INDEX UNIQUE SCAN sur PK_EMPLOYES suivi d'un TABLE ACCESS BY INDEX ROWID :
-- emp_id est la clé primaire, l'égalité désigne au plus une ligne.
```
"""

M5_L2 = r"""
## Authentification et autorisation

La sécurité d'une base Oracle repose sur deux questions :

- **qui êtes-vous ?** : l'**authentification**, assurée par un compte utilisateur et son mot de passe (ou une autre méthode : certificats, annuaire d'entreprise…) ;
- **qu'avez-vous le droit de faire ?** : l'**autorisation**, assurée par des **privilèges**, regroupés en **rôles**.

Le principe directeur est celui du **moindre privilège** : chaque compte reçoit exactement les droits nécessaires à sa fonction, et rien de plus.

## Créer un utilisateur

Ces ordres sont exécutés par un administrateur :

```sql
CREATE USER rh_app IDENTIFIED BY "<mot_de_passe_fort>";
GRANT CREATE SESSION TO rh_app;
```

- `CREATE USER` crée le compte (et son schéma, vide). Remplacez `<mot_de_passe_fort>` par un vrai mot de passe long et unique, **jamais écrit en clair** dans un script versionné ni dans le code d'une application : utilisez un coffre-fort de secrets ou un fichier de configuration protégé.
- Sans `CREATE SESSION`, le compte ne peut même pas se connecter.
- Un compte qui doit créer des tables a besoin du privilège `CREATE TABLE` et d'un **quota** sur un tablespace : `ALTER USER rh QUOTA 100M ON users;`.

```sql
ALTER USER rh_app ACCOUNT LOCK;     -- verrouiller un compte
ALTER USER rh_app ACCOUNT UNLOCK;
```

Les **profils** (`CREATE PROFILE … LIMIT FAILED_LOGIN_ATTEMPTS 5 PASSWORD_LIFE_TIME 90`) imposent des règles de mots de passe et de ressources à un ensemble de comptes.

## Deux familles de privilèges

| Famille | Porte sur | Exemples |
|---|---|---|
| **Privilèges système** | une action dans la base | `CREATE SESSION`, `CREATE TABLE`, `CREATE PROCEDURE`, `CREATE VIEW`, `SELECT ANY TABLE` |
| **Privilèges objet** | un objet précis | `SELECT`, `INSERT`, `UPDATE`, `DELETE` sur une table ou une vue ; `EXECUTE` sur une procédure ou un package |

Le propriétaire d'un objet a tous les droits dessus et peut les accorder :

```sql
-- Exécuté par RH, propriétaire des tables
GRANT SELECT ON departements TO rh_app;
GRANT SELECT, INSERT ON employes TO rh_app;
GRANT UPDATE (poste, dept_id) ON employes TO rh_app;    -- limité à certaines colonnes
GRANT EXECUTE ON pkg_rh TO rh_app;

REVOKE INSERT ON employes FROM rh_app;
```

> Méfiez-vous des privilèges `ANY` (`SELECT ANY TABLE`, `DROP ANY TABLE`…) : ils s'appliquent à **tous les schémas** de la base. Ils sont réservés à l'administration.

## Les rôles

Accorder les droits un par un à chaque utilisateur devient vite ingérable. Un **rôle** est un ensemble nommé de privilèges, que l'on accorde ensuite aux utilisateurs :

```sql
CREATE ROLE r_rh_lecture;
GRANT SELECT ON rh.departements TO r_rh_lecture;
GRANT SELECT ON rh.v_annuaire TO r_rh_lecture;

CREATE ROLE r_rh_gestion;
GRANT r_rh_lecture TO r_rh_gestion;                  -- un rôle peut contenir un rôle
GRANT EXECUTE ON rh.pkg_rh TO r_rh_gestion;

GRANT r_rh_gestion TO rh_app;
```

- Quand une personne change de poste, on change ses rôles, pas des dizaines de privilèges.
- Les rôles fournis `CONNECT`, `RESOURCE` et surtout `DBA` sont très larges : n'accordez **jamais** `DBA` à un compte applicatif.
- Un rôle accordé est actif par défaut aux connexions suivantes ; `SET ROLE` permet d'activer ou de désactiver des rôles dans la session.

### Transmettre des droits

| Clause | S'applique à | Effet |
|---|---|---|
| `WITH GRANT OPTION` | privilèges objet | le bénéficiaire peut accorder ce privilège à d'autres |
| `WITH ADMIN OPTION` | privilèges système et rôles | le bénéficiaire peut accorder, et retirer, ce privilège ou ce rôle |

Différence importante : la révocation d'un privilège **objet** se propage aux personnes à qui le bénéficiaire l'avait transmis ; celle d'un privilège système accordé `WITH ADMIN OPTION`, non. Utilisez ces options avec parcimonie.

## Restreindre les données visibles : les vues

Un privilège porte sur un objet entier. Pour ne montrer qu'une partie des données, on crée une **vue** et on accorde le droit sur la vue, pas sur la table :

```sql
CREATE OR REPLACE VIEW v_annuaire AS
SELECT e.emp_id, e.prenom, e.nom, e.email, e.poste, d.nom AS departement
FROM employes e
JOIN departements d ON d.dept_id = e.dept_id;

GRANT SELECT ON v_annuaire TO r_rh_lecture;
```

Les membres de `r_rh_lecture` consultent l'annuaire sans jamais voir les salaires ni les commissions. Pour filtrer les **lignes** selon l'utilisateur connecté (chaque manager ne voit que son équipe), Oracle propose aussi des politiques de sécurité au niveau ligne (*Virtual Private Database*, package `DBMS_RLS`), selon l'édition et les options de votre base.

## Les procédures comme barrière de sécurité

Par défaut, une procédure s'exécute avec les **droits de son propriétaire** (*definer's rights*, `AUTHID DEFINER`). Conséquence très utile : un utilisateur qui a seulement `EXECUTE` sur `pkg_rh` peut augmenter un salaire **à travers** le package, avec ses contrôles, sans avoir le droit `UPDATE` sur la table. L'application ne peut alors faire que ce que l'API PL/SQL autorise.

Deux subtilités :

- dans une procédure à droits du définisseur, les privilèges reçus **par un rôle** ne sont pas pris en compte : le propriétaire doit avoir reçu **directement** les droits sur les objets d'autres schémas qu'utilise sa procédure ;
- `AUTHID CURRENT_USER` (droits de l'appelant) fait au contraire s'exécuter la procédure avec les droits de l'utilisateur qui l'appelle ; on l'utilise pour des utilitaires génériques.

```plsql
CREATE OR REPLACE PROCEDURE outil_compter (p_table IN VARCHAR2)
AUTHID CURRENT_USER IS
BEGIN
  NULL;   -- s'exécute avec les privilèges de l'appelant
END outil_compter;
/
```

## L'injection SQL en PL/SQL dynamique

`EXECUTE IMMEDIATE` exécute une requête construite à l'exécution (SQL **dynamique**). Si l'on y **concatène** une valeur saisie par un utilisateur, on ouvre la porte à l'injection SQL :

```plsql
-- DANGEREUX : p_nom est collé dans le texte de la requête
CREATE OR REPLACE FUNCTION compter_par_nom_dangereux (p_nom IN VARCHAR2) RETURN NUMBER IS
  v_nb NUMBER;
BEGIN
  EXECUTE IMMEDIATE
    'SELECT COUNT(*) FROM employes WHERE nom = ''' || p_nom || ''''
    INTO v_nb;
  RETURN v_nb;
END;
/
-- Avec p_nom = 'x'' OR ''1''=''1', la condition devient toujours vraie : la fonction compte toute la table.
```

La correction : une **variable liée**, transmise par `USING`. La valeur n'est jamais interprétée comme du code SQL.

```plsql
CREATE OR REPLACE FUNCTION compter_par_nom (p_nom IN VARCHAR2) RETURN NUMBER IS
  v_nb NUMBER;
BEGIN
  EXECUTE IMMEDIATE
    'SELECT COUNT(*) FROM employes WHERE nom = :nom'
    INTO v_nb
    USING p_nom;
  RETURN v_nb;
END compter_par_nom;
/
```

Ici, du SQL **statique** (`SELECT COUNT(*) INTO v_nb FROM employes WHERE nom = p_nom;`) suffirait d'ailleurs : réservez le SQL dynamique aux cas où la structure de la requête change vraiment. Un **nom d'objet** (table, colonne) ne peut pas être une variable liée : validez-le avec `DBMS_ASSERT.SIMPLE_SQL_NAME` ou comparez-le à une liste autorisée.

## Contrôler les droits

```sql
SELECT * FROM session_privs;                 -- privilèges système actifs dans ma session
SELECT * FROM session_roles;                 -- rôles actifs
SELECT grantee, table_name, privilege
FROM user_tab_privs_made;                    -- privilèges que j'ai accordés sur mes objets
SELECT granted_role, admin_option
FROM user_role_privs;                        -- rôles qui m'ont été accordés
```

Pour la traçabilité, Oracle dispose d'un **audit** intégré (audit unifié dans les versions récentes) configurable par l'administrateur, qui enregistre connexions, ordres sensibles et accès à certains objets.

## À retenir

- Authentification (compte) puis autorisation (privilèges) ; principe du **moindre privilège**.
- Privilèges **système** (`CREATE SESSION`, `CREATE TABLE`…) et **objet** (`SELECT`, `UPDATE (col)`, `EXECUTE`…), accordés par `GRANT`, retirés par `REVOKE`.
- Les **rôles** regroupent des privilèges ; jamais `DBA` pour une application.
- Vues et procédures (droits du définisseur) limitent ce que voit et fait un compte.
- SQL dynamique : `EXECUTE IMMEDIATE … USING` avec variables liées, jamais de concaténation de saisies.

## Exercices

### Exercice 1 — Un compte de consultation

Créez un rôle `r_annuaire` qui permet de consulter la vue `v_annuaire` du schéma RH, puis un utilisateur `stagiaire` qui ne peut que se connecter et consulter l'annuaire.

```solution-sql
CREATE ROLE r_annuaire;
GRANT SELECT ON rh.v_annuaire TO r_annuaire;

CREATE USER stagiaire IDENTIFIED BY "<mot_de_passe_fort>";
GRANT CREATE SESSION TO stagiaire;
GRANT r_annuaire TO stagiaire;
-- stagiaire ne peut ni lire EMPLOYES (pas de droit sur la table), ni modifier quoi que ce soit.
```

### Exercice 2 — Diagnostiquer un refus

L'utilisateur `rh_app` a reçu le rôle `r_rh_gestion`, qui contient `GRANT EXECUTE ON rh.pkg_rh`. Il exécute `UPDATE rh.employes SET salaire = 5000 WHERE emp_id = 7;` et reçoit une erreur de privilège. Est-ce normal ? Comment doit-il procéder ?

```solution-text
C'est normal et souhaitable : rh_app n'a pas le privilège UPDATE sur la table EMPLOYES.
Il doit passer par l'API prévue, par exemple BEGIN rh.pkg_rh.augmenter(p_emp_id => 7, p_pct => 5); END;
Le package s'exécute avec les droits de son propriétaire (RH) et applique ses contrôles
(pourcentage maximum, employé existant). C'est le principe du moindre privilège.
```

### Exercice 3 — Corriger une injection

Réécrivez sans risque d'injection ce fragment, qui supprime les congés d'un statut choisi par l'utilisateur.

```plsql
EXECUTE IMMEDIATE 'DELETE FROM conges WHERE statut = ''' || p_statut || '''';
```

```solution-plsql
-- Variable liée en SQL dynamique :
EXECUTE IMMEDIATE 'DELETE FROM conges WHERE statut = :s' USING p_statut;
-- Encore mieux, puisque la structure ne change pas : du SQL statique.
DELETE FROM conges WHERE statut = p_statut;
```
"""

M5_L3 = r"""
## Le projet

Vous allez construire le module de **gestion des congés** de l'entreprise du schéma RH, en mobilisant toute la formation : types et contraintes Oracle, séquences IDENTITY, requêtes hiérarchiques et analytiques, package PL/SQL, exceptions, déclencheurs, index et rôles.

Règles de gestion :

1. Un employé demande un congé d'un **type** (congés payés, RTT, sans solde) entre deux dates.
2. Le nombre de jours décomptés est le nombre de **jours ouvrés** (du lundi au vendredi ; les jours fériés sont ignorés dans cette version).
3. Une demande ne doit pas **chevaucher** une autre demande en attente ou validée du même employé.
4. Le **solde** annuel du type ne doit pas être dépassé (sauf pour les types sans plafond).
5. Seul un **supérieur hiérarchique** (direct ou indirect) peut valider ou refuser une demande en attente.
6. Chaque changement de statut est **historisé**.

## Étape 1 — Les tables

```sql
CREATE TABLE types_conge (
  type_code      VARCHAR2(10) CONSTRAINT pk_types_conge PRIMARY KEY,
  libelle        VARCHAR2(50) NOT NULL,
  jours_annuels  NUMBER(3)                -- NULL : pas de plafond
);

INSERT INTO types_conge VALUES ('CP', 'Congés payés', 25);
INSERT INTO types_conge VALUES ('RTT', 'Réduction du temps de travail', 10);
INSERT INTO types_conge VALUES ('SANS', 'Congé sans solde', NULL);

CREATE TABLE conges (
  conge_id    NUMBER GENERATED ALWAYS AS IDENTITY CONSTRAINT pk_conges PRIMARY KEY,
  emp_id      NUMBER(6)    NOT NULL CONSTRAINT fk_conges_employe REFERENCES employes (emp_id),
  type_code   VARCHAR2(10) NOT NULL CONSTRAINT fk_conges_type REFERENCES types_conge (type_code),
  date_debut  DATE         NOT NULL,
  date_fin    DATE         NOT NULL,
  nb_jours    NUMBER(3)    NOT NULL,
  statut      VARCHAR2(10) DEFAULT 'DEMANDE' NOT NULL
              CONSTRAINT ck_conges_statut CHECK (statut IN ('DEMANDE', 'VALIDE', 'REFUSE', 'ANNULE')),
  demande_le  DATE         DEFAULT SYSDATE NOT NULL,
  valide_par  NUMBER(6)    CONSTRAINT fk_conges_valideur REFERENCES employes (emp_id),
  CONSTRAINT ck_conges_dates CHECK (date_fin >= date_debut),
  CONSTRAINT ck_conges_jours_entiers CHECK (date_debut = TRUNC(date_debut) AND date_fin = TRUNC(date_fin))
);

CREATE TABLE historique_conges (
  hist_id         NUMBER GENERATED ALWAYS AS IDENTITY CONSTRAINT pk_historique_conges PRIMARY KEY,
  conge_id        NUMBER       NOT NULL,
  ancien_statut   VARCHAR2(10),
  nouveau_statut  VARCHAR2(10) NOT NULL,
  modifie_par     VARCHAR2(128) NOT NULL,
  modifie_le      DATE          NOT NULL
);

-- Index : les clés étrangères et l'accès « congés d'un employé par date »
CREATE INDEX idx_conges_emp_debut ON conges (emp_id, date_debut);
CREATE INDEX idx_conges_type ON conges (type_code);
CREATE INDEX idx_conges_valideur ON conges (valide_par);
COMMIT;
```

La contrainte `ck_conges_jours_entiers` garantit que les dates n'ont pas d'heure (rappel : une `DATE` Oracle en contient toujours une). `nb_jours` est obligatoire mais ne sera jamais saisi : un déclencheur le calculera.

## Étape 2 — Le package pkg_conges

La spécification présente l'API publique :

```plsql
CREATE OR REPLACE PACKAGE pkg_conges IS
  -- Erreurs : -20100 à -20199
  FUNCTION jours_ouvres (p_debut IN DATE, p_fin IN DATE) RETURN NUMBER DETERMINISTIC;
  FUNCTION solde (p_emp_id IN NUMBER, p_type IN VARCHAR2, p_annee IN NUMBER) RETURN NUMBER;
  PROCEDURE demander (p_emp_id IN NUMBER, p_type IN VARCHAR2, p_debut IN DATE, p_fin IN DATE,
                      p_conge_id OUT NUMBER);
  PROCEDURE valider (p_conge_id IN NUMBER, p_valideur IN NUMBER);
  PROCEDURE refuser (p_conge_id IN NUMBER, p_valideur IN NUMBER);
END pkg_conges;
/
```

Le corps :

```plsql
CREATE OR REPLACE PACKAGE BODY pkg_conges IS

  FUNCTION jours_ouvres (p_debut IN DATE, p_fin IN DATE) RETURN NUMBER DETERMINISTIC IS
    v_nb   NUMBER := 0;
    v_jour DATE := TRUNC(p_debut);
  BEGIN
    WHILE v_jour <= TRUNC(p_fin) LOOP
      IF v_jour - TRUNC(v_jour, 'IW') < 5 THEN     -- 0 = lundi … 4 = vendredi
        v_nb := v_nb + 1;
      END IF;
      v_jour := v_jour + 1;
    END LOOP;
    RETURN v_nb;
  END jours_ouvres;

  FUNCTION solde (p_emp_id IN NUMBER, p_type IN VARCHAR2, p_annee IN NUMBER) RETURN NUMBER IS
    v_droits types_conge.jours_annuels%TYPE;
    v_pris   NUMBER;
  BEGIN
    SELECT jours_annuels INTO v_droits FROM types_conge WHERE type_code = p_type;
    IF v_droits IS NULL THEN
      RETURN NULL;                                  -- type sans plafond
    END IF;
    SELECT NVL(SUM(nb_jours), 0) INTO v_pris
    FROM conges
    WHERE emp_id = p_emp_id
      AND type_code = p_type
      AND statut IN ('DEMANDE', 'VALIDE')
      AND date_debut >= TO_DATE(p_annee || '-01-01', 'YYYY-MM-DD')
      AND date_debut <  TO_DATE((p_annee + 1) || '-01-01', 'YYYY-MM-DD');
    RETURN v_droits - v_pris;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20101, 'Type de congé inconnu : ' || p_type);
  END solde;

  -- Privée : p_valideur est-il au-dessus de p_emp_id dans la hiérarchie ?
  FUNCTION est_superieur (p_valideur IN NUMBER, p_emp_id IN NUMBER) RETURN BOOLEAN IS
    v_nb NUMBER;
  BEGIN
    SELECT COUNT(*) INTO v_nb
    FROM employes
    WHERE emp_id = p_valideur
      AND LEVEL > 1
    START WITH emp_id = p_emp_id
    CONNECT BY PRIOR manager_id = emp_id;
    RETURN v_nb > 0;
  END est_superieur;

  PROCEDURE demander (p_emp_id IN NUMBER, p_type IN VARCHAR2, p_debut IN DATE, p_fin IN DATE,
                      p_conge_id OUT NUMBER) IS
    v_verrou   employes.emp_id%TYPE;
    v_jours    NUMBER;
    v_conflits NUMBER;
    v_solde    NUMBER;
  BEGIN
    IF p_fin < p_debut THEN
      RAISE_APPLICATION_ERROR(-20100, 'La date de fin précède la date de début');
    END IF;
    v_jours := jours_ouvres(p_debut, p_fin);
    IF v_jours = 0 THEN
      RAISE_APPLICATION_ERROR(-20100, 'Aucun jour ouvré sur la période');
    END IF;

    -- Verrouille la ligne de l'employé : deux demandes simultanées sont traitées l'une après l'autre
    BEGIN
      SELECT emp_id INTO v_verrou FROM employes WHERE emp_id = p_emp_id FOR UPDATE;
    EXCEPTION
      WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20103, 'Employé inconnu : ' || p_emp_id);
    END;

    SELECT COUNT(*) INTO v_conflits
    FROM conges
    WHERE emp_id = p_emp_id
      AND statut IN ('DEMANDE', 'VALIDE')
      AND date_debut <= TRUNC(p_fin)
      AND date_fin   >= TRUNC(p_debut);
    IF v_conflits > 0 THEN
      RAISE_APPLICATION_ERROR(-20102, 'Chevauchement avec une autre demande');
    END IF;

    v_solde := solde(p_emp_id, p_type, EXTRACT(YEAR FROM p_debut));
    IF v_solde IS NOT NULL AND v_solde < v_jours THEN
      RAISE_APPLICATION_ERROR(-20105, 'Solde insuffisant : ' || v_solde || ' jour(s) disponible(s)');
    END IF;

    INSERT INTO conges (emp_id, type_code, date_debut, date_fin)
    VALUES (p_emp_id, p_type, TRUNC(p_debut), TRUNC(p_fin))
    RETURNING conge_id INTO p_conge_id;
  END demander;

  -- Privée : logique commune à valider et refuser
  PROCEDURE decider (p_conge_id IN NUMBER, p_valideur IN NUMBER, p_statut IN VARCHAR2) IS
    v_emp_id conges.emp_id%TYPE;
    v_statut conges.statut%TYPE;
  BEGIN
    SELECT emp_id, statut INTO v_emp_id, v_statut
    FROM conges
    WHERE conge_id = p_conge_id
    FOR UPDATE;

    IF v_statut <> 'DEMANDE' THEN
      RAISE_APPLICATION_ERROR(-20106, 'Demande déjà traitée (statut ' || v_statut || ')');
    END IF;
    IF NOT est_superieur(p_valideur, v_emp_id) THEN
      RAISE_APPLICATION_ERROR(-20104, 'Le valideur n''est pas un supérieur hiérarchique');
    END IF;

    UPDATE conges
    SET statut = p_statut, valide_par = p_valideur
    WHERE conge_id = p_conge_id;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20107, 'Demande inconnue : ' || p_conge_id);
  END decider;

  PROCEDURE valider (p_conge_id IN NUMBER, p_valideur IN NUMBER) IS
  BEGIN
    decider(p_conge_id, p_valideur, 'VALIDE');
  END valider;

  PROCEDURE refuser (p_conge_id IN NUMBER, p_valideur IN NUMBER) IS
  BEGIN
    decider(p_conge_id, p_valideur, 'REFUSE');
  END refuser;

END pkg_conges;
/
```

Ce que mobilise ce corps :

- `TRUNC(v_jour, 'IW')` (lundi de la semaine ISO) rend le calcul des jours ouvrés **indépendant** de la langue de la session ;
- la requête hiérarchique remonte de l'employé vers ses supérieurs ; `LEVEL > 1` exclut l'employé lui-même, qui ne peut donc pas valider sa propre demande ;
- le test de chevauchement de deux périodes : « début existant ≤ nouvelle fin **et** fin existante ≥ nouveau début » ;
- les verrous `FOR UPDATE` évitent que deux sessions concurrentes acceptent deux demandes incompatibles ;
- aucun `COMMIT` : l'appelant valide la transaction.

## Étape 3 — Les déclencheurs

```plsql
CREATE OR REPLACE TRIGGER trg_conges_nb_jours
BEFORE INSERT OR UPDATE OF date_debut, date_fin ON conges
FOR EACH ROW
BEGIN
  :NEW.nb_jours := pkg_conges.jours_ouvres(:NEW.date_debut, :NEW.date_fin);
END;
/

CREATE OR REPLACE TRIGGER trg_conges_historique
AFTER INSERT OR UPDATE OF statut ON conges
FOR EACH ROW
BEGIN
  IF INSERTING OR :NEW.statut <> :OLD.statut THEN
    INSERT INTO historique_conges (conge_id, ancien_statut, nouveau_statut, modifie_par, modifie_le)
    VALUES (:NEW.conge_id, :OLD.statut, :NEW.statut, USER, SYSDATE);
  END IF;
END;
/
```

Aucun des deux ne lit la table `conges` : pas de risque de table mutante. Le premier garantit que `nb_jours` est toujours cohérent avec les dates, même en cas de modification directe ; le second trace la création (ancien statut NULL) et chaque décision.

## Étape 4 — Scénario de test

```plsql
DECLARE
  v_id1 NUMBER;
  v_id2 NUMBER;
  v_id3 NUMBER;
BEGIN
  pkg_conges.demander(6, 'CP', DATE '2026-12-21', DATE '2026-12-31', v_id1);    -- Thomas : 9 jours
  pkg_conges.demander(7, 'CP', DATE '2026-12-24', DATE '2026-12-28', v_id2);    -- Camille : 3 jours
  pkg_conges.demander(11, 'RTT', DATE '2027-01-04', DATE '2027-01-08', v_id3);  -- Paul : 5 jours
  COMMIT;
  DBMS_OUTPUT.PUT_LINE('Demandes créées : ' || v_id1 || ', ' || v_id2 || ', ' || v_id3);
END;
/
-- Sur une table neuve, les identifiants sont normalement 1, 2 et 3.
```

Le 21 décembre 2026 est un lundi : du 21 au 31, on compte 9 jours ouvrés (deux semaines moins le vendredi 1er janvier, hors période). Du jeudi 24 au lundi 28 : jeudi, vendredi, lundi, soit 3 jours.

Vérifiez maintenant les refus attendus :

```plsql
DECLARE
  v_id NUMBER;
BEGIN
  pkg_conges.demander(6, 'CP', DATE '2026-12-28', DATE '2027-01-01', v_id);
END;
/
-- ORA-20102 : chevauchement avec la demande de Thomas du 21 au 31 décembre

BEGIN
  pkg_conges.valider(1, 8);
END;
/
-- ORA-20104 : Julien (8) n'est pas un supérieur de Thomas (6)
```

Puis les décisions légitimes :

```plsql
BEGIN
  pkg_conges.valider(1, 5);   -- Inès, manager directe de Thomas
  pkg_conges.refuser(2, 2);   -- Hugo, supérieur indirect de Camille
  COMMIT;
END;
/
```

## Étape 5 — Les tableaux de bord

**Soldes 2026** (fonction PL/SQL appelée en SQL) :

```sql
SELECT e.prenom, t.type_code, pkg_conges.solde(e.emp_id, t.type_code, 2026) AS solde_2026
FROM employes e
CROSS JOIN types_conge t
WHERE t.jours_annuels IS NOT NULL
  AND e.emp_id IN (6, 7)
ORDER BY e.emp_id, t.type_code;
-- Thomas : CP 16, RTT 10 ; Camille : CP 25 (sa demande refusée ne compte pas), RTT 10
```

**Calendrier des absents** de la semaine du 21 décembre (génération de jours avec `CONNECT BY LEVEL`, jointure externe et `LISTAGG`) :

```sql
WITH jours AS (
  SELECT DATE '2026-12-21' + LEVEL - 1 AS jour
  FROM DUAL
  CONNECT BY LEVEL <= 5
)
SELECT TO_CHAR(j.jour, 'DD/MM/YYYY') AS jour,
       COUNT(c.conge_id) AS nb_absents,
       LISTAGG(e.prenom, ', ') WITHIN GROUP (ORDER BY e.prenom) AS absents
FROM jours j
LEFT JOIN conges c
       ON j.jour BETWEEN c.date_debut AND c.date_fin
      AND c.statut = 'VALIDE'
LEFT JOIN employes e ON e.emp_id = c.emp_id
GROUP BY j.jour
ORDER BY j.jour;
-- Du 21/12 au 25/12 : 1 absent chaque jour, Thomas
```

La condition `c.statut = 'VALIDE'` est placée dans le `ON` : dans le `WHERE`, elle supprimerait les jours sans absent.

**Jours validés par département**, avec un classement analytique :

```sql
SELECT d.nom AS departement,
       SUM(c.nb_jours) AS jours_valides,
       RANK() OVER (ORDER BY SUM(c.nb_jours) DESC) AS rang
FROM conges c
JOIN employes e     ON e.emp_id = c.emp_id
JOIN departements d ON d.dept_id = e.dept_id
WHERE c.statut = 'VALIDE'
GROUP BY d.nom;
```

**Demandes en attente** et manager direct à qui les signaler :

```sql
SELECT c.conge_id, e.prenom || ' ' || e.nom AS demandeur,
       m.prenom || ' ' || m.nom AS manager_direct,
       TO_CHAR(c.date_debut, 'DD/MM/YYYY') AS debut, c.nb_jours
FROM conges c
JOIN employes e      ON e.emp_id = c.emp_id
LEFT JOIN employes m ON m.emp_id = e.manager_id
WHERE c.statut = 'DEMANDE'
ORDER BY c.date_debut;
-- Demande 3 : Paul Robin, manager direct Sarah Lambert, 04/01/2027, 5 jours
```

## Étape 6 — Les droits

```sql
-- Par un compte disposant du privilège CREATE ROLE
CREATE ROLE r_conges_employe;
CREATE ROLE r_conges_rh;

-- Par RH, propriétaire des objets
GRANT EXECUTE ON pkg_conges TO r_conges_employe;
GRANT SELECT ON conges TO r_conges_rh;
GRANT SELECT ON historique_conges TO r_conges_rh;
GRANT SELECT ON types_conge TO r_conges_rh;
GRANT r_conges_employe TO r_conges_rh;
```

Les comptes applicatifs reçoivent `r_conges_employe` : ils ne peuvent créer ou décider des congés **qu'à travers** le package et ses contrôles, jamais par un `INSERT` ou un `UPDATE` direct.

## Pour aller plus loin

- Ajoutez une procédure `annuler(p_conge_id, p_emp_id)` : seul le demandeur annule, et seulement une demande en attente ou un congé validé qui n'a pas commencé.
- Gérez les jours fériés avec une table `jours_feries` consultée par `jours_ouvres` (attention : la fonction ne serait plus `DETERMINISTIC`).
- Répartissez un congé à cheval sur deux années entre les deux soldes (ici, tout est compté sur l'année de début).
- Dans une vraie application, l'identifiant de l'employé connecté ne doit pas être un simple paramètre fourni par le client : récupérez-le côté serveur, par exemple à partir du contexte de session (`SYS_CONTEXT`).
- Vérifiez avec `EXPLAIN PLAN` que la recherche de chevauchement utilise `idx_conges_emp_debut` une fois la table remplie.

## À retenir

- Un modèle solide commence par des **contraintes** : types, `CHECK`, clés étrangères, colonnes IDENTITY, index sur les clés étrangères.
- Les règles métier vivent dans un **package** : API publique courte, fonctions privées, erreurs applicatives dans une plage dédiée, pas de `COMMIT`.
- Les **déclencheurs** se limitent au calcul automatique et à l'historique, sans lire la table qu'ils surveillent.
- SQL avancé au service du métier : `CONNECT BY` pour la hiérarchie, `CONNECT BY LEVEL` pour un calendrier, `LISTAGG` et `RANK() OVER` pour les tableaux de bord.
- La sécurité passe par des **rôles** qui donnent `EXECUTE` sur le package plutôt que des droits directs sur les tables.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ('single', "Quelle partie d'un bloc PL/SQL est obligatoire ?", None,
     ['DECLARE', 'Les trois', 'EXCEPTION', 'BEGIN … END;'], [3],
     'Seule la section exécutable BEGIN … END; est obligatoire (avec au moins une instruction, éventuellement NULL;). DECLARE et EXCEPTION sont facultatives.'),
    ('single', "Comment s'écrit l'affectation d'une valeur à une variable en PL/SQL ?", None,
     ['v_total = 10;', 'v_total := 10;', 'SET v_total = 10;', 'v_total <- 10;'], [1],
     "L'affectation utilise := ; le signe = seul sert à la comparaison, comme en SQL."),
    ('single', "Quel est l'intérêt de déclarer v_nom employes.nom%TYPE ?", None,
     ['La variable a toujours le même type que la colonne, même si celle-ci change', 'La variable est automatiquement remplie', 'La variable devient une clé étrangère', 'La variable ne peut pas être NULL'], [0],
     '%TYPE ancre le type de la variable sur celui de la colonne : si la colonne est agrandie, le code reste correct sans modification.'),
    ('multiple', 'Quelles exceptions un SELECT … INTO peut-il lever à cause du nombre de lignes renvoyées ?', None,
     ['NO_DATA_FOUND', 'ZERO_DIVIDE', 'TOO_MANY_ROWS', 'DUP_VAL_ON_INDEX'], [0, 2],
     "SELECT … INTO exige exactement une ligne : zéro ligne lève NO_DATA_FOUND, plusieurs lignes lèvent TOO_MANY_ROWS. Les deux autres concernent la division et l'unicité."),
    ('single', "Que vaut SQL%ROWCOUNT après cet ordre, si aucun employé n'a l'identifiant 99 ?", 'UPDATE employes SET salaire = 3000 WHERE emp_id = 99;',
     ['NULL', '0', '1', "L'ordre lève NO_DATA_FOUND"], [1],
     "Un UPDATE qui ne trouve aucune ligne n'est pas une erreur : il ne lève aucune exception et SQL%ROWCOUNT vaut 0. NO_DATA_FOUND ne concerne que SELECT … INTO."),
    ('single', "Quel est l'avantage principal d'une boucle FOR sur un curseur par rapport à OPEN/FETCH/CLOSE ?", None,
     ['Elle est la seule à permettre ORDER BY', 'Elle verrouille les lignes', 'Elle ouvre, lit et ferme le curseur automatiquement', 'Elle lit les lignes en ordre aléatoire'], [2],
     "La boucle FOR déclare l'enregistrement, ouvre le curseur, lit chaque ligne et le ferme, même en cas de sortie anticipée : moins de code et pas d'oubli de CLOSE."),
    ('true_false', "Dans une boucle OPEN/FETCH, l'instruction EXIT WHEN c%NOTFOUND doit suivre immédiatement le FETCH.", None,
     ['Vrai', 'Faux'], [0],
     "Si l'on traite la ligne avant de tester %NOTFOUND, le dernier FETCH (qui échoue) laisse la variable inchangée et la dernière ligne est traitée deux fois."),
    ('single', 'Quelle plage de numéros RAISE_APPLICATION_ERROR accepte-t-il ?', None,
     ['1 à 999', '-1 à -999', '-20000 à -20999', 'Tout nombre négatif'], [2],
     'Les erreurs applicatives utilisent la plage -20000 à -20999, réservée par Oracle aux programmes des utilisateurs.'),
    ('single', 'Pourquoi « WHEN OTHERS THEN NULL; » est-il considéré comme une mauvaise pratique ?', None,
     ['Il ne compile pas', 'Il masque toutes les erreurs : le programme continue sans que personne ne sache ce qui a échoué', 'Il provoque un COMMIT', "Il relance l'exception deux fois"], [1],
     "L'erreur disparaît sans trace et les traitements suivants s'exécutent sur des données peut-être incohérentes. Il faut journaliser puis relancer avec RAISE;."),
    ('single', 'À quoi sert PRAGMA EXCEPTION_INIT(e_enfants, -2292) ?', None,
     ['À créer une nouvelle erreur Oracle', "À relancer l'exception", "À ignorer l'erreur ORA-02292", "À associer le nom e_enfants à l'erreur ORA-02292 pour la traiter par son nom"], [3],
     "PRAGMA EXCEPTION_INIT donne un nom à une erreur Oracle qui n'en a pas : on peut alors écrire WHEN e_enfants THEN dans la section EXCEPTION."),
]

QUIZ_M4 = [
    ('single', 'Quelle déclaration de paramètre est correcte dans une procédure ?', None,
     ['p_nom IN VARCHAR2(30)', 'IN p_nom VARCHAR2', 'p_nom VARCHAR2(30) IN', 'p_nom IN VARCHAR2'], [3],
     "Les paramètres se déclarent nom, mode, type, et le type s'écrit sans taille : VARCHAR2, NUMBER. On peut aussi utiliser %TYPE."),
    ('single', 'Pourquoi une procédure ne doit-elle généralement pas faire de COMMIT ?', None,
     ["Pour laisser l'appelant valider ou annuler plusieurs appels ensemble", 'COMMIT est interdit dans une procédure', 'Parce que COMMIT ralentit la compilation', 'Parce que la procédure ne voit pas ses propres modifications'], [0],
     "L'appelant connaît la frontière de la transaction : si une procédure valide elle-même, il devient impossible d'annuler un ensemble d'opérations en cas d'échec."),
    ('multiple', 'Quelles affirmations sur les modes de paramètres sont exactes ?', None,
     ['IN est le mode par défaut', 'Un paramètre OUT vaut NULL au début de la procédure', 'On peut passer la constante 20 à un paramètre OUT', 'IN OUT permet de lire puis de modifier la valeur transmise'], [0, 1, 3],
     "IN est le mode par défaut ; OUT démarre à NULL et IN OUT transmet une valeur qui peut être modifiée. Un paramètre OUT exige une variable à l'appel, pas une constante."),
    ('single', 'À quelle condition une fonction PL/SQL peut-elle être appelée dans un SELECT ?', None,
     ['Elle doit être dans un package', 'Elle ne doit pas modifier de données', 'Elle doit être déclarée DETERMINISTIC', 'Elle ne doit pas avoir de paramètre'], [1],
     "Une fonction appelée depuis une requête ne doit pas modifier de données et n'utilise que des types connus de SQL. DETERMINISTIC et les packages sont facultatifs."),
    ('single', 'Dans un package, que se passe-t-il pour une procédure définie dans le corps mais absente de la spécification ?', None,
     ['Le package ne compile pas', 'Elle est publique', 'Elle est privée : appelable seulement depuis le package', 'Elle est exécutée automatiquement'], [2],
     "La spécification définit l'interface publique. Ce qui n'existe que dans le corps est privé : c'est le principe d'encapsulation."),
    ('true_false', "Recompiler le corps d'un package sans modifier sa spécification invalide toutes les procédures qui l'appellent.", None,
     ['Vrai', 'Faux'], [1],
     "Les appelants dépendent de la spécification. Tant qu'elle ne change pas, on peut modifier et recompiler le corps sans invalider les appelants."),
    ('single', "Une variable déclarée au niveau d'un package conserve sa valeur…", None,
     ['Pour toujours, partagée entre tous les utilisateurs', 'Pendant un seul appel', "Jusqu'au prochain COMMIT", 'Pendant toute la session, avec une copie par session'], [3],
     "L'état d'un package est propre à chaque session : il est initialisé au premier appel et dure jusqu'à la fin de la session (ou la recompilation du package)."),
    ('single', 'Dans quel type de déclencheur peut-on modifier :NEW.salaire ?', None,
     ['AFTER UPDATE … FOR EACH ROW', 'BEFORE UPDATE … FOR EACH ROW', 'AFTER UPDATE (niveau ordre)', 'BEFORE UPDATE (niveau ordre)'], [1],
     ":NEW n'existe qu'au niveau ligne, et on ne peut le modifier qu'avant l'écriture de la ligne, donc dans un déclencheur BEFORE … FOR EACH ROW."),
    ('single', 'Quelle clause WHEN est correctement écrite ?', None,
     ['WHEN (:NEW.salaire > :OLD.salaire)', 'WHEN NEW.salaire > OLD.salaire', 'WHEN (NEW.salaire > OLD.salaire)', 'IF (:NEW.salaire > :OLD.salaire)'], [2],
     "Dans la clause WHEN d'un déclencheur, la condition est entre parenthèses et NEW/OLD s'écrivent sans deux-points (contrairement au corps du déclencheur)."),
    ('multiple', 'Quelles affirmations sur les déclencheurs sont exactes ?', None,
     ["Un déclencheur de niveau ligne qui lit sa propre table peut provoquer l'erreur de table mutante", "Un déclencheur peut exécuter COMMIT pour valider l'audit", "INSERTING, UPDATING et DELETING indiquent l'événement en cours", 'Une contrainte CHECK est préférable à un déclencheur quand elle suffit'], [0, 2, 3],
     "La table mutante (ORA-04091) et les prédicats INSERTING/UPDATING/DELETING sont bien réels, et une contrainte déclarative est plus sûre et plus rapide. Un déclencheur ne peut pas faire de COMMIT : il appartient à la transaction de l'ordre qui l'a déclenché."),
]

QUIZ_M5 = [
    ('single', 'Quelles colonnes Oracle indexe-t-il automatiquement ?', None,
     ['Toutes les colonnes NOT NULL', 'Les colonnes utilisées dans WHERE', 'Les clés étrangères', 'Les clés primaires et les colonnes UNIQUE'], [3],
     "Les contraintes PRIMARY KEY et UNIQUE s'appuient sur un index créé automatiquement. Les clés étrangères, elles, ne sont pas indexées automatiquement : c'est à vous de le faire."),
    ('single', "Pourquoi cette condition empêche-t-elle l'utilisation d'un index ordinaire sur nom ?", "WHERE UPPER(nom) = 'ROUX'",
     ['UPPER est interdit dans WHERE', 'Une fonction est appliquée à la colonne indexée', 'Les index ne gèrent pas les majuscules', "'ROUX' devrait être entre guillemets doubles"], [1],
     "L'index contient les valeurs de nom, pas celles de UPPER(nom). Il faut un index sur fonction, CREATE INDEX … ON employes (UPPER(nom)), ou une autre écriture."),
    ('single', 'Avec un index sur (dept_id, date_embauche), quelle condition en profite le moins ?', None,
     ['WHERE dept_id = 20', "WHERE dept_id = 20 AND date_embauche >= DATE '2020-01-01'", "WHERE date_embauche >= DATE '2020-01-01'", "WHERE dept_id = 30 AND date_embauche < DATE '2018-01-01'"], [2],
     "Les entrées sont classées d'abord par dept_id, la colonne de tête. Un filtre sur la seule seconde colonne ne permet pas d'entrer directement dans l'index."),
    ('multiple', "Quelles affirmations sur les plans d'exécution sont exactes ?", None,
     ['EXPLAIN PLAN donne le plan estimé sans exécuter la requête', 'DBMS_XPLAN.DISPLAY affiche le plan calculé par EXPLAIN PLAN', 'Un TABLE ACCESS FULL est toujours une erreur', "L'optimiseur choisit le plan selon un coût estimé à partir des statistiques"], [0, 1, 3],
     "EXPLAIN PLAN calcule le plan prévu, DBMS_XPLAN l'affiche, et le CBO s'appuie sur les statistiques. Un full scan est souvent le meilleur choix sur une petite table ou pour une grande partie des lignes."),
    ('single', 'Quel est le double avantage des variables liées ?', None,
     ["Elles réutilisent les plans déjà analysés et protègent contre l'injection SQL", 'Elles chiffrent les données et accélèrent les COMMIT', 'Elles créent des index et des statistiques', 'Elles évitent les verrous et les NULL'], [0],
     'Un texte de requête identique évite une nouvelle analyse complète (hard parse), et la valeur transmise séparément ne peut jamais être interprétée comme du code SQL.'),
    ('single', 'Quel privilège faut-il au minimum à un nouvel utilisateur pour pouvoir se connecter ?', None,
     ['CONNECT ANY', 'SELECT ANY TABLE', 'CREATE SESSION', 'DBA'], [2],
     'CREATE SESSION est le privilège système qui autorise la connexion. Les privilèges ANY et le rôle DBA sont beaucoup trop larges pour un usage courant.'),
    ('true_false', 'Un utilisateur qui a seulement EXECUTE sur un package à droits du définisseur peut modifier une table à travers ce package, sans privilège UPDATE sur la table.', None,
     ['Vrai', 'Faux'], [0],
     "Par défaut (AUTHID DEFINER), le package s'exécute avec les droits de son propriétaire. L'utilisateur agit donc sur la table uniquement à travers l'API et ses contrôles : c'est un moyen efficace d'appliquer le moindre privilège."),
    ('single', "Quelle écriture protège contre l'injection SQL ?", None,
     ["EXECUTE IMMEDIATE 'DELETE FROM conges WHERE statut = ''' || p_statut || '''';", "EXECUTE IMMEDIATE 'DELETE FROM conges WHERE statut = ' || UPPER(p_statut);", "EXECUTE IMMEDIATE 'DELETE FROM conges WHERE statut = :s' USING p_statut;", 'EXECUTE IMMEDIATE \'DELETE FROM conges WHERE statut = "\' || p_statut || \'"\';'], [2],
     "Avec USING, la valeur est transmise comme variable liée et n'est jamais interprétée comme du code. Toutes les autres versions concatènent la saisie dans le texte SQL."),
    ('single', 'Dans le mini-projet, pourquoi la fonction est_superieur filtre-t-elle sur LEVEL > 1 ?', None,
     ['Pour exclure la directrice générale', 'Pour éviter une boucle dans la hiérarchie', 'Pour ne garder que le manager direct', "Pour qu'un employé ne puisse pas valider sa propre demande"], [3],
     "La remontée hiérarchique commence par l'employé lui-même, au niveau 1. Exclure ce niveau garantit que seul un supérieur, direct ou indirect, peut décider."),
    ('multiple', "Dans le mini-projet, quels choix évitent l'erreur de table mutante ?", None,
     ['Le contrôle de chevauchement est fait dans le package, pas dans un déclencheur', 'Le déclencheur trg_conges_nb_jours appelle une fonction qui ne lit pas la table conges', "Le déclencheur d'historique écrit dans une autre table, historique_conges", 'Les déclencheurs contiennent un COMMIT'], [0, 1, 2],
     "Aucun déclencheur ne lit la table conges : le contrôle de chevauchement est dans la procédure demander, jours_ouvres est un calcul pur et l'historique va dans une autre table. Un COMMIT est de toute façon interdit dans un déclencheur."),
]
