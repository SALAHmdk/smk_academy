# C++ pour débutants — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (10 questions par quiz, au moins une `multiple` par quiz, bonnes réponses réparties sur les 4 positions).
- Code exécuté : 109 blocs vérifiés, 0 avertissement, 0 échec (`python3 scripts/check_code_blocks.py content/build/cpp-debutant.json`).
  Tous les blocs `cpp` / `solution-cpp` sont des programmes complets. Ils ont aussi été compilés avec
  `g++ -std=c++20 -Wall -Wextra -Wpedantic -Wshadow` (g++ 13.3) : aucun avertissement.
  `python3 scripts/validate_course.py content/build/cpp-debutant.json` : OK.
- Non exécutable ici : rien, à part les commandes `bash` de compilation (non exécutées par le contrôle) et les blocs `text` qui
  montrent un message d'erreur de g++ (forme indicative, signalée comme telle dans la leçon).
- Points d'attention pour la relecture :
  - Le programme de la leçon M1 L3 qui lit `std::cin` n'a pas de bloc `text` attaché (l'exemple de saisie est séparé par une
    phrase). Il est donc exécuté sans comparaison de sortie. Si l'entrée standard du contrôle est un terminal interactif, il
    attend une saisie et dépasse le délai de 20 s : cela produit alors un avertissement « délai dépassé » (vu une fois pendant
    la rédaction, pas lors du contrôle final). C'est un cas d'entrée clavier, pas une erreur.
  - Les exemples suivants supposent un compilateur C++20 récent : `std::ranges`, `std::erase` / `std::erase_if`, `contains`,
    `starts_with` / `ends_with`, `std::numbers::pi`. Ils sont vérifiés avec g++ 13. Les leçons précisent que ces fonctionnalités
    sont propres à C++20 ; un compilateur plus ancien ne les acceptera pas.
  - `numeric_limits<int>::max()` vaut 2147483647 et `int` fait 32 bits sur la machine de test. La leçon dit « généralement »
    ou « le cas le plus courant », car la norme ne garantit pas cette taille.
  - Avertissements de g++ cités dans les leçons, tous vérifiés avec g++ 13 : `if (n = 10)` (-Wparentheses), ordre de la liste
    d'initialisation (-Wreorder), référence vers une variable locale (-Wreturn-local-addr), `delete` à travers un pointeur vers
    une classe sans destructeur virtuel (-Wdelete-non-virtual-dtor, mais pas déclenché via `unique_ptr` ; c'est précisé dans
    la leçon).
  - Repères historiques volontairement limités : Bjarne Stroustrup, début des années 1980, extension du C, liste des normes
    C++98 à C++23.
  - Durées : la somme des leçons fait 660 min pour 900 min annoncées (les quiz et la pratique comblent l'écart). Le contrôle
    accepte de 540 à 1 260 min. La durée de chaque leçon reste dans 35–45 min, sauf le mini-projet (60 min).
  - Longueur : le mini-projet (M5 L3) fait environ 13 200 caractères, au-dessus de la cible de 11 000 (le programme complet en
    occupe à lui seul près de la moitié). Le contrôle de structure l'accepte (limite 16 000). Les autres leçons font entre
    6 200 et 9 900 caractères.
  - Le mini-projet n'a pas de section « Exercices » avec correction, comme le permettent le contrôle et les modèles. Il propose
    une section « Pour aller plus loin » avec 5 évolutions à faire.
