# Agents IA — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 ; durée cumulée des leçons : 485 min (annoncée : 480).
- Code exécuté : 54 blocs vérifiés, 0 avertissement, 0 échec (`scripts/check_code_blocks.py`, Python 3.13, NumPy 2.5, scikit-learn 1.9). 53 blocs `python` ont leur sortie `text` comparée à la sortie réelle (copiée automatiquement depuis l'exécution, puis relue). `scripts/validate_course.py` : OK. Structure : `5 [3, 3, 3, 3, 3] [10, 10, 10, 10, 10]`.
- Métadonnées : celles de la mission `agents-ia` (missions2.json). Objectifs et prérequis précisés sans en changer le sens.
- Non exécutable ici : aucun appel à un vrai fournisseur. Le « modèle » est toujours un double de test local (règles fixes), et le texte le signale à chaque fois. Le squelette `modele_reel` (M1 L2) est signalé « non exécuté ». Le contrôleur le lance, mais il ne fait que définir des fonctions : rien n'est appelé, l'adresse est fictive (`api.fournisseur.example`) et la clé est lue dans l'environnement. Les blocs `json` (schémas d'outils, format des décisions) et `text` (format ReAct) ont été relus à la main.
- Indépendance des frameworks : tout est écrit en Python pur (bibliothèque standard, NumPy, scikit-learn). LangChain et LangGraph sont seulement cités comme suite possible, sans détail d'API.

## Points d'attention pour la relecture

- Longueurs : 12 leçons dépassent les 11 000 caractères recommandés, à cause des programmes complets et autonomes. M1 L1 fait environ 12 300 caractères, M1 L2 12 600, M1 L3 11 200, M2 L1 11 200, M2 L2 13 700, M2 L3 11 600, M3 L3 12 800, M4 L1 11 800, M4 L2 11 700, M4 L3 11 800, M5 L1 13 000, M5 L2 11 200. Le mini-projet (M5 L3) fait environ 15 600 caractères, après réduction : il en faisait 17 500 au départ. Toutes les leçons restent sous la limite de 16 000 du validateur.
- Mini-projet : la sortie montre volontairement un vrai échec (7/8). La question météo fait remonter l'article TVA à cause du mot « il », faute de mots vides dans TF-IDF. Le texte s'en sert pour montrer à quoi sert l'évaluation. La correction est donnée en exercice 1. L'affirmation « 8/8 après correction » a été vérifiée en exécutant le programme complet avec cette liste de mots vides (exécution hors du cours, non affichée).
- Les scores TF-IDF et la simulation `numpy.random.default_rng(0)` (M4 L3) dépendent des versions installées. Ils sont stables ici, mais pourraient varier légèrement avec une autre version majeure.
- Faits non chiffrés à relire :
  - ReAct est présenté comme « issu de travaux de recherche », sans auteur ni date.
  - OpenTelemetry est cité comme un standard qui définit les segments (*spans*).
  - Le seuil d'« une quinzaine d'outils » (M4 L2) est explicitement donné comme un ordre de grandeur indicatif.
  - Règlement européen sur l'IA : approche par niveaux de risque, exigences renforcées pour le haut risque (exemples : recrutement, accès à certains services essentiels), obligations de transparence et application progressive. Aucune date ni aucun article n'est cité, et le texte renvoie à la vérification des dispositions en vigueur. Le RGPD est présenté dans ses principes généraux.
- Aucun prix ni nom de modèle n'est donné. Le coût est mesuré en caractères, présentés comme une approximation des jetons. Toutes les données sont fictives (Factivo, adresses en `@exemple.fr`, compte `FR00-FICTIF`).
- Quiz : la position des bonnes réponses a été redistribuée automatiquement, par permutation des options sans modifier les textes. Les explications ne font jamais référence à une position.
