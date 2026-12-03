# Git et GitHub — rapport de rédaction

- Modules / leçons / questions : 5 / 15 / 50 (durée cumulée des leçons : 300 min pour 300 annoncées, 15 × 20 min).
  Métadonnées reprises de la mission (titre, sous-titre, niveau, durée, position 41, catégorie `cloud-devops`,
  3 objectifs et prérequis inchangés).
- `validate_course.py` : OK. `check_code_blocks.py` : 0 bloc vérifié, 0 avertissement, 0 échec (ce script
  n'exécute pas `bash` ; la formation ne contient que des blocs `bash`, `text`, `solution-bash` et `solution-text`).
- Exécution réelle des commandes Git (git 2.43.0), avec un script de contrôle écrit pour l'occasion et gardé hors du dépôt
  (`/tmp/smk-git-check/check_git.py`) :
  - les 158 blocs `bash` / `solution-bash` de l'export ont été exécutés **dans l'ordre de la formation** (le fil rouge
    continue d'une leçon à l'autre), dans un dossier personnel jetable `/tmp/smk-git-run/home` ; chaque correction
    `solution-bash` tourne sur une copie de l'état de fin de leçon, puis l'état est restauré ;
  - résultat : **144 sorties identiques au bloc `text` qui suit, 0 écart**, 11 blocs exécutés sans sortie affichée
    (commandes silencieuses : `git config`, écriture de fichiers, `git restore`, et deux étapes du mini-projet dont la sortie
    n'est pas reproduite), 3 blocs non exécutés (voir plus bas). Cinq exécutions successives donnent le même résultat (avec les normalisations ci-dessous) ;
  - terminal simulé (`script`) pour obtenir l'affichage réel d'un terminal (décorations `HEAD -> main`, progression
    finale de `push`/`fetch`), messages en anglais (`LANG=C`), couleurs retirées.
- Normalisations (signalées dans la leçon 1.2 pour les hachages) :
  - **hachages et dates** : chaque appel à `git` avançait une horloge figée d'une minute à partir du 2 novembre 2026, 9 h
    (+0100) ; les hachages affichés sont donc les vrais hachages de cette exécution, reproductibles, mais différents chez
    l'apprenant ;
  - **chemins** : le dossier personnel jetable est affiché `/home/camille` (y compris dans le message de fusion
    `Merge branch 'main' of /home/camille/serveur/site-smk`, dont le hachage a été calculé avec le vrai chemin `/tmp/…`) ;
  - **progression de `push`/`fetch`** : le débit (`| 2.08 MiB/s`) et `using up to 2 threads` dépendent de la machine ;
    pour le gros envoi de 62 objets (M4 L1, leçon et exercice 1), la taille du paquet et le nombre de deltas changent aussi
    d'une exécution à l'autre (compression multithread : 6.25 KiB / delta 21 ou 6.36 KiB / delta 19). Le contrôle ignore
    ces quatre valeurs ; la leçon précise que ces lignes varient.
- Configuration : aucune modification de `~/.gitconfig` ni du dépôt `smk_academy`. Les commandes `git config --global` de la
  leçon 1.1 (identité fictive Camille Martin, `camille@exemple.fr`, `init.defaultBranch main`) et `pull.rebase false`
  (leçon 4.3) ont écrit dans le `.gitconfig` du dossier personnel jetable sous `/tmp` (`HOME` redirigé,
  `GIT_CONFIG_NOSYSTEM=1`). Les identités de Lucas et Nadia sont configurées localement dans leurs dépôts jetables.
  `GIT_EDITOR=true` remplace l'éditeur (les leçons expliquent que l'éditeur s'ouvre lors d'une fusion).
- Non exécuté (aucun appel réseau) : tout ce qui touche GitHub. Les 3 blocs ignorés sont `ssh-keygen` (avec espace
  réservé `<votre-email>`), `git remote add github https://github.com/…` + `git push -u github main`, et
  `git clone https://github.com/…` (leçon 4.2, présentés sans sortie). Pull requests, relecture, boutons de fusion
  (merge / squash / rebase), fork, *Sync fork*, releases, `Closes #12` sont **décrits** ; push, PR et fork sont
  **simulés** avec des dépôts nus locaux (`git init --bare`, `git clone --bare`) et `git merge --no-ff` pour le bouton
  *Create a merge commit*, ce que les leçons disent explicitement.
- Points d'attention pour la relecture :
  - Interface GitHub décrite de mémoire, en termes durables (*New repository*, *Pull requests*, *Request changes*,
    *Approve*, *Delete branch*, *Sync fork*, bandeau proposant d'ouvrir une PR après un push, message `remote:` avec lien) ;
    chaque leçon concernée prévient que l'interface peut changer. Aucun prix ni limite d'offre n'est cité.
  - Authentification : le mot de passe du compte n'est plus accepté pour Git en HTTPS ; Git Credential Manager (fourni avec
    Git for Windows), `gh auth login`, jeton d'accès personnel, clé `ed25519`, `ssh -T git@github.com` — affirmations
    durables mais non vérifiées ici.
  - Le message `fatal: Need to specify how to reconcile divergent branches.` est celui de git 2.43 ; la leçon parle de
    « versions récentes de Git » sans numéro. Avec une autre version, les messages (et les hints) peuvent différer
    légèrement, et un Git en français affiche des messages traduits (signalé en leçon 1.1).
  - Faits historiques cités : Git créé en 2005 par Linus Torvalds pour le noyau Linux ; renommage `master` → `main`
    présenté comme une convention, pas une obligation.
  - Portabilité : les fichiers sont écrits avec `echo`, `cat > f <<'EOF'` (fonctionnent dans Git Bash, macOS et Linux) ;
    chaque fois, la leçon indique qu'on peut faire la même chose avec un éditeur. Pas de `sed -i`. En M5 L1, une astuce de
    guillemets shell (`'"'"'`) écrit une apostrophe ; elle est expliquée et doublée d'une consigne « avec votre éditeur ».
  - Longueur : 3 leçons dépassent la cible de 11 000 caractères (M4 L3 ~11 300, M5 L1 ~12 000, mini-projet ~12 300 ;
    le validateur accepte 16 000), surtout à cause des sorties réelles de `push`/`fetch`.
  - Le graphe final du mini-projet (fusion de `main` dans la branche puis `--no-ff`) est un peu touffu ; il est commenté
    de bas en haut dans la leçon.
