# MongoDB — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 490 min pour 480 annoncées)
- `validate_course.py` : OK
- Code exécuté : 16 blocs vérifiés, 8 avertissements, 0 échec (`check_code_blocks.py`)
  - Les 16 blocs vérifiés sont des simulations en JavaScript pur (Node.js) : objets-documents, flottants contre centimes,
    date d'un ObjectId, filtre `$in` + ET, « index » par `Map`, référence suivie côté application, transaction
    « tout ou rien », `$match` + `$group`, CA par mois, injection NoSQL et sa parade, échappement de `$regex`,
    construction d'un filtre sûr (mini-projet). Leurs sorties ```text sont comparées à l'exécution réelle.
  - 8 avertissements, tous attendus : code du pilote Node.js (7 blocs `import { MongoClient } from "mongodb"`
    ou `import ... from "./db.mjs"`, paquet absent et pas de serveur) et 1 fragment (`clients` défini dans un bloc
    précédent). Aucun de ces blocs n'est suivi d'un bloc ```text ; les résultats attendus sont en commentaire.

## Non exécuté sur un vrai MongoDB (à vérifier en priorité)

MongoDB et mongosh ne sont pas disponibles ici. **Aucune commande ```mongodb (115 blocs, corrections comprises)
n'a été exécutée sur un serveur.**
- Les résultats (contenu des documents, compteurs, sommes, moyennes, ordres de tri) ont été recalculés en
  JavaScript à partir du jeu de données de la leçon M1 L1 (script de travail hors dépôt), puis relus à la main.
- La **mise en forme** des sorties mongosh (retours à la ligne, `ObjectId('…')` et `ISODate('…')` avec
  apostrophes, comme dans mongosh 2.x) est plausible mais non vérifiée ; la leçon M1 L2 prévient que la mise en
  page peut varier selon la version et la largeur du terminal.
- Le code du pilote Node.js (M5 L1, M5 L3) n'a pas été exécuté (pas de paquet `mongodb`, pas de serveur).
- Les commandes d'administration (`createUser`, `mongod.conf`, `collMod`, transactions, `$merge`) n'ont pas été testées.

## Points d'attention pour la relecture

- **Ordre des champs** dans les sorties de `$project` qui mélangent champs inclus et champs calculés (M4 L3 :
  `{ ca, prenom, nbCommandes }`, `{ quantite, nom }`) : écrit en supposant que les champs inclus gardent l'ordre du
  document et que les champs calculés suivent. À confirmer sur un serveur.
- **Ordre « naturel »** des résultats sans tri : les exemples montrent l'ordre d'insertion, avec un avertissement
  dans le texte. `distinct` est montré trié, sans garantie (non affirmée dans le texte).
- **Types numériques dans mongosh** : il est affirmé qu'un entier tenant sur 32 bits est stocké en Int32, sinon
  en Double (comportement documenté de mongosh) ; les validateurs acceptent `int` et `long` pour stock et prix.
- Faits relus de mémoire, non vérifiables ici : limite de 16 Mo par document, structure de l'ObjectId
  (4 + 5 + 3 octets), durée maximale par défaut d'une transaction (60 s), passage du moniteur TTL (environ toutes
  les 60 s), limite mémoire de 100 Mo par étape d'agrégation (la valeur par défaut d'`allowDiskUse` dépend de la
  version, formulé comme tel), `findOneAndUpdate` du pilote v6 renvoyant directement le document (signalé
  comme dépendant de la version), `returnNewDocument` dans mongosh, `node --env-file`.
- Messages d'erreur (E11000, « Document failed validation », document de mise à jour sans opérateur) décrits en
  prose et pas reproduits mot pour mot, la forme exacte variant selon la version de mongosh.
- Le tri binaire des chaînes (« Écran » classé après « Webcam ») est expliqué dans une correction (M2 L2, exercice 2),
  avec la mention de la collation française.
- Atlas (offre gratuite, liste d'adresses IP, Atlas Search) et le chiffrement au repos sont décrits sans
  détails de tarifs ni d'interface, en précisant que les offres évoluent.
- Le mini-projet (M5 L3) fait 13 941 caractères : au-dessus des 11 000 conseillés, sous la limite de 16 000 du validateur.
