# Grands modèles de langage (LLM) — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 ; durée cumulée des leçons : 480 min
- Code exécuté : 68 blocs vérifiés, 0 avertissement, 0 échec (`scripts/check_code_blocks.py`, Python 3.13, NumPy 2.5, PyTorch 2.15 CPU). `scripts/validate_course.py` : OK.
- Non exécutable ici : aucun appel à un vrai fournisseur. Les réponses de modèle (M3 L3, M4, M5) viennent de fonctions locales (« modèle factice »), et le texte le signale à chaque fois. Les requêtes HTTP sont construites avec `urllib.request.Request` mais jamais envoyées (adresse fictive en `.example`). Les blocs `json` (descriptions d'outils, schéma JSON) et `text` (exemples de prompts) ont été relus à la main.
- Reprise de `content/llm.py` (modules 1–2, rédacteur précédent) : contenu complet et cohérent avec la mission, tous ses blocs passent le contrôle. Seule modification : les durées des leçons des modules 3 à 5 (total ramené de 505 à 480 min). Les métadonnées de COURSE restent celles de la mission (objectifs et prérequis précisés, sens inchangé).
- Points d'attention pour la relecture :
  - Longueurs : le mini-projet (M5 L3) fait environ 15 500 caractères, parce qu'il contient un programme complet et autonome. Cinq leçons dépassent légèrement les 11 000 caractères recommandés (M3 L2 environ 11 300, M4 L1 environ 11 800, M4 L2 environ 12 200, M4 L3 environ 11 400, M5 L2 environ 11 100). Toutes restent sous la limite de 16 000 du validateur.
  - Le format de requête et de réponse (`model`, `messages`, `max_tokens`, `usage.input_tokens`…) est générique. Il est présenté comme variable selon les fournisseurs. Aucun prix réel, nom de modèle ni taille de contexte chiffrée n'est donné, et les prix de l'exemple sont signalés comme fictifs.
  - Le règlement européen sur l'IA est mentionné sans date ni détail (« obligations graduées selon le niveau de risque »). Le RGPD est cité comme cadre général.
  - Les sorties aléatoires (vote majoritaire, variabilité d'évaluation) dépendent de `numpy.random.default_rng(0)`. Elles sont stables sur NumPy 2.x mais pourraient changer sur une autre version majeure.
  - La démonstration d'injection de prompt utilise un modèle naïf simulé. Le texte précise que les vrais modèles résistent mieux à des attaques aussi grossières, sans jamais garantir une résistance totale.
