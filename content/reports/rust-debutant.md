# Rust pour débutants — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 645 min pour 900 annoncées ; le validateur accepte)
- Code exécuté : 120 blocs vérifiés par `check_code_blocks.py` (rustc 1.97.0, édition 2021 ; programmes complets compilés et exécutés,
  sortie comparée au bloc `text`), 0 avertissement, 0 échec. `validate_course.py` : OK.
  Les blocs d'erreurs du compilateur (E0384, E0382, E0499, E0502, E0106, E0004, E0308, E0369, E0616, E0277) et les panics
  (indice hors limites, frontière UTF-8, `unwrap` sur `None`, division par zéro) ont été réellement compilés/exécutés ;
  le contrôle automatique ne compare que leur dernière ligne, le reste a été recopié de la sortie réelle (parfois abrégé,
  les lignes `help:` ou `note:` les plus longues étant retirées). Aucun bloc ne dépend d'une crate externe.
- Non exécutable par le contrôle automatique, mais vérifié à la main hors dépôt (projets temporaires dans /tmp) :
  - `cargo new`, `cargo run`, `cargo check`, `cargo build --release` : sorties de la leçon 1 recopiées d'une exécution réelle ;
  - `cargo test` du projet `outils` (6 tests, dont un `should_panic`) et un test volontairement en échec : sorties recopiées ;
  - mini-projet `bulletin` (leçon M5_L3) : compilé avec Cargo, les 9 sessions de ligne de commande affichées ont été exécutées avec
    `classe.txt`, et `cargo test` a donné 6 tests réussis. Le contrôle automatique n'exécute que le cas sans argument (aide).
  - Blocs `bash`, `toml` et arborescences (`text`) : commandes et fichiers de configuration, non exécutés par le contrôleur.
- Points d'attention pour la relecture :
  - `cargo new` génère `edition = "2024"` avec la version de Cargo installée ici ; la leçon l'indique et précise que les exemples
    fonctionnent en 2021 et 2024 (ils ont été compilés en 2021).
  - Les numéros de fil `(243)`, `(299)`… dans les messages de panic et la durée des tests changent à chaque exécution ; la leçon le signale.
  - Le message d'erreur système « No such file or directory (os error 2) » est celui de Linux ; il diffère sous Windows
    (la leçon précise que le texte dépend du système).
  - Les messages du compilateur peuvent évoluer légèrement avec les versions de Rust (formulation des suggestions `help:`).
  - Rust 1.0 daté de 2015 et sorties tous les six semaines : faits stables, mentionnés sans numéro de version.
  - Longueur : le mini-projet M5_L3 fait environ 12 900 caractères (au-dessus de la cible de 11 000, sous la limite de 16 000
    du validateur) car il contient tout le code de l'outil.
  - Les exemples de HashMap trient leurs résultats avant affichage, l'ordre d'itération n'étant pas garanti.
