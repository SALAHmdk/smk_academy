# Oracle et PL/SQL — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 675 min pour 720 annoncées, 15 × 45 min)
- `validate_course.py` : OK
- `check_code_blocks.py` : 0 bloc vérifié, 0 avertissement, 0 échec. La formation ne contient que des blocs `sql`, `plsql` et `text` (149 blocs `sql`/`plsql`, corrections comprises), que le vérificateur ne sait pas exécuter.

## Non exécuté : aucun serveur Oracle disponible

**Aucune requête SQL et aucun bloc PL/SQL n'ont été exécutés sur Oracle.** La syntaxe a été relue à la main, en particulier : DUAL, VARCHAR2/NUMBER/DATE, chaîne vide = NULL, séquences (NEXTVAL/CURRVAL), IDENTITY, FETCH FIRST/OFFSET/WITH TIES, ROWNUM, NVL/NVL2/DECODE/CASE, TO_DATE/TO_CHAR/ADD_MONTHS/MONTHS_BETWEEN/LAST_DAY/TRUNC, CONNECT BY, fonctions analytiques, LISTAGG, MERGE, blocs, curseurs, exceptions, procédures, packages, déclencheurs, EXPLAIN PLAN/DBMS_XPLAN, GRANT/rôles, EXECUTE IMMEDIATE … USING.

Résultats affichés en ```text :
- Les tableaux de résultats sur les données RH (agrégats, rangs, cumuls, moyennes par département, LISTAGG, top 1 par groupe, OFFSET/FETCH, ancienneté) ont été recalculés avec SQLite sur les mêmes données.
- L'arbre CONNECT BY, la remontée hiérarchique et SYS_CONNECT_BY_PATH ont été construits à la main puis contrôlés. Les calculs de dates ont été vérifiés en Python (jours de la semaine, jours ouvrés du mini-projet).
- La présentation des tableaux est simplifiée, et la leçon 1 le signale. Les en-têtes sont en majuscules comme dans Oracle, mais ce n'est pas la mise en forme exacte de SQL*Plus.
- Les sorties DBMS_OUTPUT affichées ne portent que sur des chaînes et des entiers, indépendants des paramètres NLS. Aucune date, aucun décimal, aucun texte de SQLERRM n'est affiché.
- Aucun plan d'exécution n'est affiché : les opérations sont décrites dans un tableau. Les identifiants IDENTITY du mini-projet (1, 2, 3) sont annoncés en commentaire comme « normalement », pas comme une sortie.

Cohérence des données : les exemples qui modifient la base RH se terminent par ROLLBACK (insertion par séquence en M1 L2, boucles de démonstration, appels de procédures, audit). Les résultats des leçons suivantes restent ainsi valables. Les seules modifications validées portent sur des tables annexes (formations_internes, stats_departements, tables du mini-projet).

## Points d'attention pour la relecture

1. **Faits de version** (de mémoire, non vérifiés sur un serveur) :
   - `SELECT` sans `FROM` et `INSERT … VALUES` multi-lignes à partir de 23ai ;
   - IDENTITY, `DEFAULT seq.NEXTVAL` et FETCH FIRST depuis 12c ;
   - WITH récursif depuis 11gR2.
2. **Codes d'erreur cités** : ORA-01438, 01403, 01422, 01476, 00001, 06502, 01722, 06592, 02291, 02292, 01436, 30926, 04068, 04091, 04092. À vérifier rapidement si Oracle devient disponible.
3. **Table mutante (correction de l'exercice M4 L3)** : Oracle tolère qu'un déclencheur BEFORE ROW lise sa propre table lors d'un `INSERT … VALUES` d'une seule ligne. C'est le comportement documenté, mais il n'a pas été testé ici.
4. **Mini-projet** : environ 15 000 caractères. C'est au-dessus de la cible de 11 000, mais sous la limite de 16 000 du validateur. Le package `pkg_conges` (≈ 130 lignes) et ses deux déclencheurs n'ont jamais été compilés : c'est le bloc à tester en priorité.
5. **Coloration** : rehype-highlight 7 ne connaît pas `plsql`. Ces blocs devraient s'afficher sans coloration, sans erreur : la v7 émet un simple avertissement de fichier. Les corrections `solution-plsql` ne sont pas dans la liste d'alias de `src/components/markdown.tsx`. Je n'ai pas vérifié leur rendu dans l'interface.
6. **Mentions d'outils et services** : SQL Developer, SQLcl, Oracle Database Free, Oracle Live SQL, sans versions ni conditions d'accès (« peuvent évoluer »).
