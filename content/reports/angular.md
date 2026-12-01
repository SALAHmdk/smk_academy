# Angular — rapport de rédaction
- Modules / leçons / questions : 5 / 15 / 50
- Code exécuté : 21 blocs vérifiés (fonctions TypeScript autonomes, compilées avec `tsc --strict` et comparées à leur sortie), 0 avertissement, 0 échec. Blocs HTML : 33 valides (`check_web_course.mjs`, structure des balises seulement, 0 avertissement, 0 échec). `validate_course.py` : OK.
- Non exécutable ici : tout le code Angular (blocs `angular-ts` : composants, services, routes, gardes, intercepteurs, formulaires) et les templates avec `@if`/`@for`/`@let` ; relus à la main, jamais compilés (Angular non installé). Blocs `bash` (commandes ng/npm) non exécutés.
- Points d'attention pour la relecture :
  - Aucun numéro de version cité ; la leçon dit que les détails évoluent. Noms de fichiers : convention récente (`app.ts`, classe `App`, sans suffixe `Component`) avec mention de l'ancienne.
  - À confirmer sur la version visée : `withFetch()` (indiqué comme parfois déjà actif par défaut), `@let` (syntaxe récente), `httpResource`/`resource` et `linkedSignal` (cités comme parfois expérimentaux), `this.fb.nonNullable.array<string>([])`, `withComponentInputBinding()`.
  - Le mini-projet (M5 L3) fait environ 13 900 caractères, au-dessus de la fourchette de 11 000 recommandée (sous la limite de 16 000 de validate_course.py) ; il n'a ni section Exercices ni correction (le contrôle l'autorise pour M5 L3), mais une liste d'extensions.
  - Durée cumulée des leçons : 655 min pour 780 annoncées (dans la tolérance du contrôle).
  - Le site de l'API (`/api/taches`) est fictif ; aucune URL externe citée.
