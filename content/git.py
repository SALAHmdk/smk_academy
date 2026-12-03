"""Contenu de la formation « Git et GitHub » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content git`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Fil rouge : Camille Martin versionne le petit site vitrine « site-smk », puis collabore
avec Lucas (dépôt distant, branches, pull requests) et Nadia (fork).

Toutes les commandes ```bash ont été exécutées dans l'ordre, dans des dépôts jetables sous /tmp ;
les blocs ```text sont les vraies sorties (terminal en anglais). Les hachages proviennent de ces
exécutions (dates figées) et seront différents chez l'apprenant ; le dossier personnel est affiché
/home/camille. Les étapes qui contactent GitHub sont décrites sans être exécutées.

Markdown : ```bash pour les commandes, ```text pour les sorties, ```solution-bash / ```solution-text
pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("git_m3_m5", _Path(__file__).with_name("git_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "git",
    "title": "Git et GitHub",
    "subtitle": "Versionner son code et collaborer.",
    "description": (
        "Apprenez à enregistrer l'histoire de vos projets avec Git, le système de gestion de versions "
        "le plus utilisé, puis à collaborer grâce à GitHub. Un fil rouge unique, le petit site d'un "
        "organisme de formation, vous accompagne du premier commit jusqu'aux branches, aux conflits, "
        "aux dépôts distants et aux pull requests. Chaque leçon propose des exercices corrigés et "
        "chaque module se termine par un quiz noté sur 20."
    ),
    "category": "Cloud et DevOps",
    "category_slug": "cloud-devops",
    "topic": "Git",
    "cover_label": "Git",
    "level": "debutant",
    "duration_minutes": 300,
    "objectives": [
        "Enregistrer des versions",
        "Travailler avec des branches",
        "Collaborer avec des pull requests",
    ],
    "prerequisites": ["Aucun prérequis"],
    "status": "published",
    "is_premium": False,
    "position": 41,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas avec Git
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Le problème : « rapport_final_v3_corrigé_VRAIMENT_final.docx »

Vous avez sans doute déjà vu (ou créé) ce genre de dossier : plusieurs copies d'un même fichier, chacune avec un suffixe différent, sans que l'on sache vraiment ce qui a changé entre deux versions ni laquelle est la bonne. Dès que l'on travaille à plusieurs, la situation empire : deux personnes modifient le même fichier, s'envoient des pièces jointes par courriel, et l'une écrase sans le vouloir le travail de l'autre.

Un **système de gestion de versions** (en anglais *version control system*, VCS) résout ce problème. Il enregistre l'**historique** complet d'un projet : chaque version, qui l'a produite, quand, et pourquoi. Vous pouvez ainsi :

- revenir à une version antérieure si une modification a tout cassé ;
- comparer deux versions ligne par ligne ;
- travailler sur une nouvelle fonctionnalité sans toucher à la version stable ;
- fusionner le travail de plusieurs personnes de manière contrôlée.

## Git, un gestionnaire de versions distribué

**Git** est le gestionnaire de versions le plus répandu aujourd'hui. C'est un logiciel libre et gratuit, créé en 2005 par Linus Torvalds pour développer le noyau Linux.

Git est **distribué** : chaque personne possède sur son ordinateur une copie **complète** du projet et de tout son historique. Vous pouvez donc enregistrer des versions, consulter l'historique ou créer des branches **sans connexion Internet**. La synchronisation avec les autres se fait ensuite, quand vous le décidez.

Le vocabulaire de base :

| Terme | Signification |
|---|---|
| **dépôt** (*repository*, souvent abrégé *repo*) | le dossier du projet, plus l'historique que Git conserve dans un sous-dossier caché `.git` |
| **commit** | une version enregistrée du projet : un instantané de tous les fichiers suivis, accompagné d'un message |
| **branche** (*branch*) | une ligne de développement indépendante |
| **dépôt distant** (*remote*) | une copie du dépôt hébergée ailleurs (un serveur, GitHub…) |

## Git n'est pas GitHub

On confond souvent les deux, mais ce sont deux choses différentes :

| | Git | GitHub |
|---|---|---|
| Nature | un logiciel installé sur votre ordinateur | un service en ligne |
| Rôle | gérer l'historique d'un projet | héberger des dépôts Git et faciliter la collaboration |
| Fonctionne hors ligne ? | oui | non |
| Alternatives | (Git est le standard) | GitLab, Bitbucket, serveurs Git auto-hébergés |

GitHub ajoute à Git des outils de collaboration : interface web, *pull requests* (propositions de modifications relues par l'équipe), suivi des tâches (*issues*), etc. Les modules 1 à 3 de cette formation n'utilisent que Git, sur votre ordinateur ; GitHub arrive au module 4.

> Les services en ligne comme GitHub font évoluer leur interface et leurs offres. Cette formation décrit les concepts durables ; si un bouton a changé de place, cherchez la même fonction dans l'interface actuelle.

## Installer Git

- **Windows** : installez *Git for Windows* depuis le site officiel `git-scm.com`. Il fournit **Git Bash**, un terminal dans lequel toutes les commandes de cette formation fonctionnent à l'identique.
- **macOS** : tapez `git --version` dans le Terminal ; si Git est absent, macOS propose d'installer les outils de développement en ligne de commande, qui l'incluent. Vous pouvez aussi passer par Homebrew (`brew install git`).
- **Linux** : utilisez le gestionnaire de paquets de votre distribution, par exemple `sudo apt install git` sur Debian ou Ubuntu.

Vérifiez ensuite l'installation dans un terminal :

```bash
git --version
```

```text
git version 2.43.0
```

Votre numéro de version sera probablement différent : ce n'est pas grave, les commandes de cette formation fonctionnent avec toute version récente de Git.

> **Le terminal** (ou *ligne de commande*) est une fenêtre où l'on tape des commandes au lieu de cliquer. Dans cette formation, chaque commande est donnée dans un bloc gris ; le bloc qui suit montre ce que Git affiche. Git affiche ses messages en anglais par défaut ; selon la langue de votre système, ils peuvent apparaître en français.

## Se présenter à Git

Chaque commit enregistre le nom et l'adresse électronique de son auteur. Avant votre premier commit, indiquez-les une fois pour toutes :

```bash
git config --global user.name "Camille Martin"
git config --global user.email "camille@exemple.fr"
```

Ces commandes n'affichent rien : sous Unix, l'absence de message signifie que tout s'est bien passé. L'option `--global` enregistre le réglage pour **tous** vos dépôts, dans le fichier `.gitconfig` de votre dossier personnel.

Configurez aussi le nom de la branche principale des nouveaux dépôts. Historiquement, Git l'appelait `master` ; GitHub et de nombreux projets utilisent désormais `main`, comme cette formation :

```bash
git config --global init.defaultBranch main
```

Vérifiez vos réglages :

```bash
git config --global --list
```

```text
user.name=Camille Martin
user.email=camille@exemple.fr
init.defaultbranch=main
```

Et pour lire un seul réglage :

```bash
git config user.email
```

```text
camille@exemple.fr
```

> Utilisez l'adresse que vous comptez associer à votre compte GitHub : c'est grâce à elle que GitHub reliera vos commits à votre profil. Si vous ne voulez pas rendre votre adresse publique, GitHub propose une adresse de substitution dans les paramètres de votre compte.

## Réglages globaux et réglages locaux

Sans `--global`, `git config` modifie uniquement le dépôt dans lequel vous vous trouvez (fichier `.git/config`). C'est utile pour utiliser une adresse professionnelle dans les projets de votre entreprise et une adresse personnelle ailleurs : le réglage local l'emporte sur le réglage global.

| Commande | Portée | Fichier modifié |
|---|---|---|
| `git config --global user.email …` | tous vos dépôts | `~/.gitconfig` |
| `git config user.email …` (dans un dépôt) | ce dépôt seulement | `.git/config` |

## Choisir son éditeur

Certaines commandes (un commit sans message, une fusion) ouvrent un **éditeur de texte** pour vous laisser écrire un message. Par défaut, c'est souvent **Vim**, déroutant pour un débutant (pour en sortir : touche Échap, puis `:wq` et Entrée). Vous pouvez choisir un éditeur plus simple, par exemple `nano` (`git config --global core.editor nano`) ou Visual Studio Code (`git config --global core.editor "code --wait"`). L'installateur de Git for Windows propose aussi ce choix.

## À retenir

- Un gestionnaire de versions enregistre l'historique d'un projet : qui a changé quoi, quand et pourquoi.
- Git est un logiciel **distribué** : chaque copie du dépôt contient tout l'historique et fonctionne hors ligne.
- **GitHub** est un service en ligne qui héberge des dépôts Git et ajoute des outils de collaboration.
- `git config --global user.name` et `user.email` identifient l'auteur de vos commits.
- `--global` vaut pour tous vos dépôts ; sans cette option, le réglage ne concerne que le dépôt courant et l'emporte sur le global.

## Exercices

### Exercice 1 — Git ou GitHub ?

Pour chaque phrase, dites s'il s'agit de Git ou de GitHub : (a) fonctionne sans connexion Internet ; (b) propose une page web pour chaque projet ; (c) enregistre les commits dans le dossier `.git` ; (d) permet de discuter une proposition de modification avant de l'accepter.

```solution-text
(a) Git : c'est un logiciel local, tout l'historique est sur votre disque.
(b) GitHub : c'est un service web d'hébergement.
(c) Git : le dossier .git est créé et géré par Git sur votre ordinateur.
(d) GitHub : c'est le rôle des pull requests, une fonction de la plateforme (GitLab parle de merge requests).
```

### Exercice 2 — Vérifier sa configuration

Affichez uniquement le nom d'auteur configuré, puis la branche par défaut des nouveaux dépôts.

```solution-bash
git config user.name
git config init.defaultBranch
```

```text
Camille Martin
main
```

### Exercice 3 — Une adresse par projet

Vous travaillez sur un projet professionnel dans le dossier `~/travail/intranet` (déjà un dépôt Git) et vous voulez que vos commits y soient signés `camille.martin@entreprise.exemple.fr`, sans changer votre adresse personnelle ailleurs. Quelle commande tapez-vous, et où ?

```solution-text
Dans le dossier du projet (cd ~/travail/intranet), sans --global :

    git config user.email "camille.martin@entreprise.exemple.fr"

Le réglage est écrit dans .git/config de ce dépôt et l'emporte sur le réglage global ;
vos autres dépôts continuent d'utiliser camille@exemple.fr.
```
"""

M1_L2 = r"""
## Créer un dépôt avec git init

Tout au long de la formation, vous allez versionner le petit site vitrine de *SMK Formation*, un organisme de formation fictif. Commencez par créer le dossier du projet dans votre dossier personnel (`~`), puis transformez-le en dépôt Git :

```bash
cd ~
mkdir site-smk
cd site-smk
git init
```

```text
Initialized empty Git repository in /home/camille/site-smk/.git/
```

`git init` a créé un sous-dossier caché `.git` : c'est **le dépôt** proprement dit, où Git rangera tout l'historique. L'option `-a` de `ls` affiche les fichiers cachés :

```bash
ls -a
```

```text
.  ..  .git
```

> Ne modifiez jamais le contenu de `.git` à la main, et ne le supprimez pas : vous perdriez tout l'historique. Si vous supprimez le dossier `.git`, il ne reste qu'un dossier ordinaire.

## Interroger Git avec git status

`git status` est la commande que vous taperez le plus souvent : elle décrit l'état du dépôt.

```bash
git status
```

```text
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

Git indique la branche courante (`main`), qu'il n'y a encore aucun commit, et qu'il n'y a rien à enregistrer.

## Les trois zones de Git

Pour comprendre Git, il faut connaître les trois endroits où peut se trouver une modification :

| Zone | Nom anglais | Rôle |
|---|---|---|
| **Répertoire de travail** | *working directory* | vos fichiers, tels que vous les voyez et les modifiez |
| **Index** (ou zone de préparation) | *staging area* | la liste de ce qui entrera dans le **prochain** commit |
| **Dépôt** | *repository* | l'historique des commits, rangé dans `.git` |

Le cycle est toujours le même : vous **modifiez** des fichiers, vous **ajoutez à l'index** (`git add`) ceux que vous voulez enregistrer, puis vous **validez** (`git commit`) : Git crée alors un commit à partir du contenu de l'index.

Pourquoi une étape intermédiaire ? Parce qu'elle vous permet de choisir précisément ce que contient chaque commit. Si vous avez corrigé une faute dans un fichier et commencé une nouvelle fonctionnalité dans un autre, vous pouvez enregistrer la correction seule, dans un commit clair.

## Un premier fichier

Créez un fichier `README.md`, qui présentera le projet (l'extension `.md` désigne le format Markdown ; GitHub affiche automatiquement ce fichier sur la page du projet). Vous pouvez le créer avec votre éditeur ou directement dans le terminal :

```bash
echo "# Site de SMK Formation" > README.md
git status
```

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
```

Le fichier est **non suivi** (*untracked*) : Git voit qu'il existe, mais ne l'enregistrera pas tant que vous ne le lui demanderez pas.

## Ajouter à l'index avec git add

```bash
git add README.md
git status
```

```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   README.md
```

Le fichier est maintenant dans l'index, sous la rubrique *Changes to be committed* (« modifications qui seront validées »). Git rappelle au passage comment l'en retirer ; vous apprendrez à le faire au module 2.

Quelques variantes utiles de `git add` :

| Commande | Effet |
|---|---|
| `git add fichier` | ajoute un fichier précis |
| `git add dossier/` | ajoute tout le contenu d'un dossier |
| `git add .` | ajoute tout ce qui a changé dans le dossier courant et ses sous-dossiers |

> `git add .` est pratique, mais vérifiez toujours avec `git status` ce que vous avez ajouté : il est facile d'embarquer par erreur un fichier temporaire ou un fichier contenant un mot de passe.

## Valider avec git commit

```bash
git commit -m "Ajoute le README du projet"
```

```text
[main (root-commit) fcc7423] Ajoute le README du projet
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
```

L'option `-m` (*message*) donne le message du commit. Git répond par un résumé :

- `main` est la branche sur laquelle le commit a été créé ; `root-commit` signale que c'est le tout premier commit ;
- la suite de 7 caractères hexadécimaux est le début de l'**identifiant** du commit ;
- la dernière partie résume les changements : un fichier, une ligne ajoutée.

Sans `-m`, Git ouvre votre éditeur pour que vous écriviez le message ; le commit est créé quand vous enregistrez et fermez le fichier.

## Consulter l'historique avec git log

```bash
git log
```

```text
commit fcc7423623798afcce3d4df8da9e78e7d39ec578 (HEAD -> main)
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:11:00 2026 +0100

    Ajoute le README du projet
```

Chaque commit possède un identifiant de 40 caractères, appelé **hachage** (*hash*, ou *SHA*) : il est calculé à partir du contenu du commit (fichiers, auteur, date, message, commit parent). Deux commits différents ont donc des hachages différents, et **vos hachages ne seront pas les mêmes que ceux affichés ici**, puisque vos dates diffèrent. `HEAD -> main` signifie que vous êtes sur la branche `main` et que ce commit en est le dernier.

Dans la plupart des commandes, les 7 premiers caractères suffisent pour désigner un commit.

> Si `git log` affiche un long historique, Git l'ouvre dans un visualiseur (le *pager*) : utilisez les flèches pour défiler et tapez `q` pour quitter.

Le dépôt est maintenant propre :

```bash
git status
```

```text
On branch main
nothing to commit, working tree clean
```

## À retenir

- `git init` transforme un dossier en dépôt Git en créant le sous-dossier caché `.git`.
- `git status` décrit l'état du dépôt : tapez-la souvent, avant et après chaque action.
- Trois zones : le répertoire de travail, l'index (préparation du prochain commit) et le dépôt (l'historique).
- `git add` place des modifications dans l'index ; `git commit -m "message"` crée un commit avec le contenu de l'index.
- `git log` affiche l'historique ; chaque commit est identifié par un hachage unique.

## Exercices

### Exercice 1 — Un dépôt d'entraînement

Créez dans votre dossier personnel un dépôt `entrainement` contenant un fichier `notes.txt` (avec la ligne « Mes notes Git »), puis enregistrez-le dans un premier commit intitulé « Ajoute mes notes ».

```solution-bash
cd ~
mkdir entrainement
cd entrainement
git init
echo "Mes notes Git" > notes.txt
git add notes.txt
git commit -m "Ajoute mes notes"
```

```text
Initialized empty Git repository in /home/camille/entrainement/.git/
[main (root-commit) 6de75e4] Ajoute mes notes
 1 file changed, 1 insertion(+)
 create mode 100644 notes.txt
```

### Exercice 2 — Lire git status

Après `echo "Bonjour" > a.txt`, `echo "Salut" > b.txt` puis `git add a.txt` dans un dépôt neuf, que montre `git status` pour chacun des deux fichiers ? Que contiendra le commit si vous tapez ensuite `git commit -m "Essai"` ?

```solution-text
a.txt apparaît sous « Changes to be committed » (new file) : il est dans l'index.
b.txt apparaît sous « Untracked files » : Git le voit mais ne le suit pas.
Le commit « Essai » ne contiendra que a.txt ; b.txt restera non suivi dans le répertoire de travail.
```

### Exercice 3 — Vrai ou faux ?

« Supprimer le dossier `.git` supprime aussi mes fichiers de travail. »

```solution-text
Faux. Vos fichiers (README.md…) restent en place, mais tout l'historique est perdu :
le dossier redevient un dossier ordinaire, que git status ne reconnaît plus comme dépôt.
```
"""

M1_L3 = r"""
## Le cycle quotidien

Une fois le dépôt créé, votre travail suit toujours le même rythme :

1. vous **modifiez** des fichiers ;
2. vous **vérifiez** ce qui a changé (`git status`, `git diff`) ;
3. vous **ajoutez à l'index** ce qui forme un tout cohérent (`git add`) ;
4. vous **validez** avec un message clair (`git commit`).

Reprenez le dépôt `site-smk` et créez la page d'accueil du site, tout en complétant le README :

```bash
cd ~/site-smk
cat > index.html <<'EOF'
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>SMK Formation</title>
</head>
<body>
  <h1>Bienvenue chez SMK Formation</h1>
  <p>Des formations en informatique, à votre rythme.</p>
</body>
</html>
EOF
echo "Petit site vitrine d'un organisme de formation." >> README.md
```

> La commande `cat > fichier <<'EOF'` écrit dans `fichier` toutes les lignes qui suivent, jusqu'à la ligne `EOF`. Vous pouvez tout aussi bien créer le fichier avec votre éditeur de code ; seul le contenu compte. `>>` ajoute une ligne à la fin d'un fichier existant (alors que `>` le remplace).

## Deux sortes de changements

```bash
git status
```

```text
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	index.html

no changes added to commit (use "git add" and/or "git commit -a")
```

Git distingue :

- les fichiers **suivis et modifiés** (*Changes not staged for commit*) : `README.md` existe dans le dernier commit et a changé depuis ;
- les fichiers **non suivis** (*Untracked files*) : `index.html` n'a jamais été ajouté.

La version courte de `git status`, avec l'option `-s` (*short*), est plus compacte :

```bash
git status -s
```

```text
 M README.md
?? index.html
```

| Code | Signification |
|---|---|
| `??` | fichier non suivi |
| ` M` (espace puis M) | modifié, pas encore dans l'index |
| `M ` (M puis espace) | modifié et ajouté à l'index |
| `A ` | nouveau fichier ajouté à l'index |
| ` D` | supprimé du répertoire de travail |

La colonne de gauche décrit l'index, celle de droite le répertoire de travail.

## Voir les modifications avec git diff

`git diff` montre, ligne par ligne, ce qui a changé dans les fichiers suivis **et pas encore ajoutés à l'index** :

```bash
git diff
```

```text
diff --git a/README.md b/README.md
index 9270fbe..b994c2e 100644
--- a/README.md
+++ b/README.md
@@ -1 +1,2 @@
 # Site de SMK Formation
+Petit site vitrine d'un organisme de formation.
```

Comment lire ce résultat (appelé un *diff*) :

- `--- a/README.md` et `+++ b/README.md` désignent l'ancienne et la nouvelle version du fichier ;
- `@@ -1 +1,2 @@` indique la zone concernée : la ligne 1 de l'ancienne version, les lignes 1 à 2 de la nouvelle ;
- les lignes précédées de `+` sont ajoutées, celles précédées de `-` supprimées, les autres servent de contexte.

`index.html` n'apparaît pas : `git diff` ignore les fichiers non suivis.

## Des commits atomiques

Vous avez fait deux choses différentes : créer la page d'accueil et compléter la description du projet. Une bonne pratique consiste à créer **un commit par changement logique** (on parle de commit *atomique*) : l'historique est plus lisible et un changement peut être annulé sans toucher aux autres.

Commencez par la page d'accueil :

```bash
git add index.html
git status -s
```

```text
 M README.md
A  index.html
```

`git diff --staged` (synonyme : `--cached`) montre ce qui **est** dans l'index, donc ce que contiendra le prochain commit :

```bash
git diff --staged
```

```text
diff --git a/index.html b/index.html
new file mode 100644
index 0000000..0cde10e
--- /dev/null
+++ b/index.html
@@ -0,0 +1,11 @@
+<!DOCTYPE html>
+<html lang="fr">
+<head>
+  <meta charset="utf-8">
+  <title>SMK Formation</title>
+</head>
+<body>
+  <h1>Bienvenue chez SMK Formation</h1>
+  <p>Des formations en informatique, à votre rythme.</p>
+</body>
+</html>
```

`/dev/null` signifie que le fichier n'existait pas auparavant. Validez :

```bash
git commit -m "Crée la page d'accueil"
```

```text
[main 2b8a452] Crée la page d'accueil
 1 file changed, 11 insertions(+)
 create mode 100644 index.html
```

Puis le README, dans un second commit :

```bash
git add README.md
git commit -m "Décrit le projet dans le README"
```

```text
[main bc5228d] Décrit le projet dans le README
 1 file changed, 1 insertion(+)
```

## Raccourci : git commit -a

L'option `-a` (*all*) ajoute automatiquement à l'index **tous les fichiers déjà suivis** qui ont été modifiés, puis valide. Ajoutez une ligne au README et enregistrez-la en une seule commande :

```bash
echo "Contact : contact@exemple.fr" >> README.md
git commit -am "Ajoute l'adresse de contact au README"
```

```text
[main e9cde7e] Ajoute l'adresse de contact au README
 1 file changed, 1 insertion(+)
```

> `git commit -a` n'ajoute **jamais** les fichiers non suivis : un nouveau fichier doit toujours passer par `git add`. Et comme il ajoute tout ce qui est modifié, réservez-le aux cas où vous savez exactement ce qui a changé.

## Écrire de bons messages de commit

Dans six mois, l'historique sera votre meilleure documentation… à condition que les messages soient clairs. Quelques conventions largement suivies :

- une **première ligne courte** (une cinquantaine de caractères au plus) qui résume le changement ;
- un verbe d'action au **présent** : « Ajoute », « Corrige », « Supprime », « Renomme » ;
- décrire **ce que fait** le commit et, si ce n'est pas évident, **pourquoi** ;
- pour un message plus long, laisser une ligne vide après la première ligne puis détailler (dans l'éditeur, ou avec un second `-m`).

| À éviter | Préférer |
|---|---|
| `modif` | `Corrige le lien vers la page contact` |
| `wip` | `Ajoute le formulaire d'inscription (sans validation)` |
| `correction de trucs` | `Corrige l'encodage des accents dans le titre` |

Les équipes adoptent souvent leurs propres règles (langue, préfixes comme `fix:` ou `feat:`) : suivez celles du projet sur lequel vous travaillez.

L'historique compte maintenant quatre commits :

```bash
git log --oneline
```

```text
e9cde7e (HEAD -> main) Ajoute l'adresse de contact au README
bc5228d Décrit le projet dans le README
2b8a452 Crée la page d'accueil
fcc7423 Ajoute le README du projet
```

L'option `--oneline` affiche un commit par ligne : le hachage abrégé, puis le message. Vous l'utiliserez constamment.

## À retenir

- Le cycle : modifier, vérifier (`git status`, `git diff`), ajouter (`git add`), valider (`git commit`).
- `git status -s` donne un résumé compact : `??` non suivi, ` M` modifié, `A ` ajouté à l'index.
- `git diff` montre les changements pas encore indexés ; `git diff --staged` ceux qui entreront dans le prochain commit.
- Un commit = un changement logique, avec un message court, au présent, qui dit ce qu'il fait.
- `git commit -am` indexe et valide les fichiers **déjà suivis** ; les nouveaux fichiers passent toujours par `git add`.

## Exercices

### Exercice 1 — Deux changements, deux commits

Dans `site-smk`, ajoutez la ligne `  <p>Paris et Lyon.</p>` n'importe où dans `index.html` (avec votre éditeur), et créez un fichier `plan.txt`. Comment obtenir deux commits séparés ?

```solution-text
git add index.html
git commit -m "Indique les villes sur la page d'accueil"
git add plan.txt
git commit -m "Ajoute le plan du site"

Chaque git add ne place dans l'index qu'un seul fichier : chaque commit ne contient donc
qu'un seul changement logique.
```

### Exercice 2 — Lire un diff

Que signifie ce diff ?

```text
@@ -3,2 +3,2 @@
-Ouvert du lundi au vendredi.
+Ouvert du lundi au samedi.
 Fermé le dimanche.
```

```solution-text
Dans la zone qui commence à la ligne 3, la ligne « Ouvert du lundi au vendredi. » a été remplacée
par « Ouvert du lundi au samedi. » (une ligne supprimée « - », une ligne ajoutée « + »).
La ligne « Fermé le dimanche. », sans signe, n'a pas changé : c'est du contexte.
```

### Exercice 3 — Le piège de commit -a

Dans un dépôt où `README.md` est suivi, vous modifiez `README.md` et créez `contact.html`, puis vous tapez `git commit -am "Ajoute la page contact"`. Que contient le commit ? Comment corriger votre façon de faire ?

```solution-bash
cd ~/site-smk
echo "Horaires : 9 h - 18 h" >> README.md
echo "<h1>Contact</h1>" > contact.html
git commit -am "Ajoute la page contact"
git status -s
```

```text
[main d0c2c62] Ajoute la page contact
 1 file changed, 1 insertion(+)
?? contact.html
```

```solution-text
Le commit ne contient que la modification de README.md : contact.html, non suivi, est resté
en dehors (git status -s l'affiche toujours avec ??). Il fallait d'abord taper git add contact.html,
puis faire deux commits distincts, puisque ce sont deux changements différents.
```
"""

QUIZ_M1 = [
    ("single", "Quelle est la différence entre Git et GitHub ?", None,
     ["Ce sont deux noms du même logiciel", "Git est un logiciel de gestion de versions ; GitHub est un service en ligne qui héberge des dépôts Git",
      "GitHub est la version payante de Git", "Git fonctionne seulement en ligne, GitHub hors ligne"], [1],
     "Git s'installe sur votre ordinateur et gère l'historique, même hors ligne. GitHub est une plateforme web qui héberge des dépôts Git et ajoute des outils de collaboration (pull requests, issues…)."),
    ("true_false", "Avec Git, chaque copie d'un dépôt contient l'historique complet du projet.", None,
     ["Vrai", "Faux"], [0],
     "Git est distribué : un clone contient tout l'historique. C'est pourquoi on peut consulter le log, créer des commits ou des branches sans connexion."),
    ("single", "Que fait la commande git init ?", None,
     ["Elle télécharge un projet depuis GitHub", "Elle crée le premier commit",
      "Elle crée le sous-dossier .git qui transforme le dossier courant en dépôt", "Elle configure le nom de l'auteur"], [2],
     "git init crée le dépôt (le dossier caché .git) dans le dossier courant. Aucun fichier n'est encore suivi et aucun commit n'existe."),
    ("single", "Après git config --global user.email \"camille@exemple.fr\", où ce réglage est-il enregistré ?", None,
     ["Dans le fichier .gitconfig du dossier personnel, pour tous les dépôts", "Dans .git/config du dépôt courant uniquement",
      "Sur les serveurs de GitHub", "Dans le dernier commit"], [0],
     "--global écrit dans ~/.gitconfig : le réglage s'applique à tous vos dépôts, sauf ceux qui définissent un réglage local (sans --global), qui l'emporte."),
    ("multiple", "Quelles affirmations sur l'index (staging area) sont exactes ?", None,
     ["Il contient ce qui entrera dans le prochain commit", "git add y place des modifications",
      "Il est synchronisé automatiquement avec GitHub", "Il permet de ne valider qu'une partie des fichiers modifiés"], [0, 1, 3],
     "L'index est une zone locale de préparation : git add y place des modifications, et git commit crée le commit à partir de son contenu, ce qui permet de choisir précisément ce qu'on enregistre. Il n'a rien à voir avec GitHub."),
    ("single", "Dans la sortie de git status -s, que signifie « ?? index.html » ?", None,
     ["Le fichier est en conflit", "Le fichier est ajouté à l'index", "Le fichier est supprimé", "Le fichier n'est pas suivi par Git"], [3],
     "?? désigne un fichier non suivi (untracked) : Git le voit mais ne l'a jamais enregistré. Il faut git add pour qu'il entre dans un commit."),
    ("single", "Quelle commande montre les modifications qui entreront dans le prochain commit ?", None,
     ["git diff", "git diff --staged", "git log", "git status --all"], [1],
     "git diff --staged (ou --cached) compare l'index au dernier commit. git diff seul montre les modifications pas encore indexées."),
    ("single", "Vous avez modifié README.md (suivi) et créé contact.html (non suivi). Que contient le commit créé par git commit -am \"Mise à jour\" ?", None,
     ["Les deux fichiers", "Uniquement contact.html", "Uniquement la modification de README.md", "Rien : -a et -m sont incompatibles"], [2],
     "-a ajoute à l'index les fichiers déjà suivis qui ont été modifiés, jamais les fichiers non suivis. contact.html reste en dehors du commit."),
    ("single", "Quel message de commit est le plus utile ?", None,
     ["modifs", "Corrige le lien vers la page contact", "wip", "commit du 2 novembre"], [1],
     "Un bon message résume en une ligne courte, avec un verbe au présent, ce que fait le commit. La date et l'auteur sont déjà enregistrés automatiquement."),
    ("true_false", "Les hachages de vos commits seront identiques à ceux affichés dans les exemples de la formation si vous tapez les mêmes commandes.", None,
     ["Vrai", "Faux"], [1],
     "Le hachage est calculé à partir de tout le contenu du commit, y compris l'auteur et la date : vos commits ont donc des hachages différents de ceux des exemples."),
]

# ---------------------------------------------------------------------------
# Module 2 — Historique, fichiers ignorés et retours en arrière
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Un commit de plus

Ajoutez une feuille de style au site, dans un nouveau commit :

```bash
cd ~/site-smk
cat > style.css <<'EOF'
body {
  font-family: sans-serif;
  margin: 2rem;
}
EOF
git add style.css
git commit -m "Ajoute la feuille de style"
```

```text
[main 320386c] Ajoute la feuille de style
 1 file changed, 4 insertions(+)
 create mode 100644 style.css
```

L'historique compte maintenant cinq commits. Voyons comment l'explorer.

## git log et ses options

`git log` affiche les commits du plus récent au plus ancien. Ses options permettent d'adapter l'affichage :

```bash
git log --oneline
```

```text
320386c (HEAD -> main) Ajoute la feuille de style
e9cde7e Ajoute l'adresse de contact au README
bc5228d Décrit le projet dans le README
2b8a452 Crée la page d'accueil
fcc7423 Ajoute le README du projet
```

L'option `-n` (ou simplement `-2`, `-3`…) limite le nombre de commits affichés :

```bash
git log -n 2
```

```text
commit 320386cdaaa1a7132356fec28621dd3d607ded34 (HEAD -> main)
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:26:00 2026 +0100

    Ajoute la feuille de style

commit e9cde7e95d1f75a25e3894f2570d3918bb509df1
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:23:00 2026 +0100

    Ajoute l'adresse de contact au README
```

L'option `--stat` ajoute la liste des fichiers modifiés par chaque commit :

```bash
git log --stat -n 2
```

```text
commit 320386cdaaa1a7132356fec28621dd3d607ded34 (HEAD -> main)
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:26:00 2026 +0100

    Ajoute la feuille de style

 style.css | 4 ++++
 1 file changed, 4 insertions(+)

commit e9cde7e95d1f75a25e3894f2570d3918bb509df1
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:23:00 2026 +0100

    Ajoute l'adresse de contact au README

 README.md | 1 +
 1 file changed, 1 insertion(+)
```

| Option | Effet |
|---|---|
| `--oneline` | un commit par ligne |
| `-n 3` ou `-3` | les 3 derniers commits |
| `--stat` | fichiers modifiés et nombre de lignes |
| `-p` | le diff complet de chaque commit |
| `--author="Camille"` | les commits d'un auteur |
| `--grep="README"` | les commits dont le message contient un mot |
| `-- fichier` | les commits qui ont modifié ce fichier |
| `--graph --all` | toutes les branches, sous forme de graphe (module 3) |

Les options se combinent. Quels commits ont modifié `README.md` ?

```bash
git log --oneline -- README.md
```

```text
e9cde7e Ajoute l'adresse de contact au README
bc5228d Décrit le projet dans le README
fcc7423 Ajoute le README du projet
```

> Les deux tirets `--` séparent les options des noms de fichiers. Ils évitent toute ambiguïté si un fichier porte le même nom qu'une branche.

Et quels commits parlent du README dans leur message ?

```bash
git log --oneline --grep="README"
```

```text
e9cde7e Ajoute l'adresse de contact au README
bc5228d Décrit le projet dans le README
fcc7423 Ajoute le README du projet
```

## Examiner un commit avec git show

`git show` affiche un commit : ses informations, puis le diff qu'il a introduit. Sans argument, il montre le dernier commit :

```bash
git show
```

```text
commit 320386cdaaa1a7132356fec28621dd3d607ded34 (HEAD -> main)
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:26:00 2026 +0100

    Ajoute la feuille de style

diff --git a/style.css b/style.css
new file mode 100644
index 0000000..c122d88
--- /dev/null
+++ b/style.css
@@ -0,0 +1,4 @@
+body {
+  font-family: sans-serif;
+  margin: 2rem;
+}
```

## HEAD et les références relatives

Plutôt que de recopier un hachage, Git permet de désigner un commit par rapport à **HEAD**, le commit sur lequel vous vous trouvez (en général, le dernier commit de la branche courante) :

| Référence | Désigne |
|---|---|
| `HEAD` | le commit courant |
| `HEAD~1` | son parent (le commit précédent) |
| `HEAD~2` | deux commits avant HEAD |
| `a3f9c21` | un commit précis, par le début de son hachage |

```bash
git show --stat HEAD~3
```

```text
commit 2b8a452e0c14f2b83ecfcefd5210b45e0fbb81ad
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 09:20:00 2026 +0100

    Crée la page d'accueil

 index.html | 11 +++++++++++
 1 file changed, 11 insertions(+)
```

`--stat` remplace le diff complet par un résumé. Pour n'afficher que le contenu d'un fichier dans une version donnée, utilisez la syntaxe `référence:chemin` :

```bash
git show HEAD~2:README.md
```

```text
# Site de SMK Formation
Petit site vitrine d'un organisme de formation.
```

C'est le README tel qu'il était lors du commit « Décrit le projet dans le README », avant l'ajout de l'adresse de contact.

## Comparer deux versions

`git diff` accepte deux références : il montre alors ce qui a changé entre elles.

```bash
git diff HEAD~2 HEAD
```

```text
diff --git a/README.md b/README.md
index b994c2e..c2a0bdb 100644
--- a/README.md
+++ b/README.md
@@ -1,2 +1,3 @@
 # Site de SMK Formation
 Petit site vitrine d'un organisme de formation.
+Contact : contact@exemple.fr
diff --git a/style.css b/style.css
new file mode 100644
index 0000000..c122d88
--- /dev/null
+++ b/style.css
@@ -0,0 +1,4 @@
+body {
+  font-family: sans-serif;
+  margin: 2rem;
+}
```

Entre `HEAD~2` et `HEAD`, deux commits ont eu lieu : l'ajout de l'adresse de contact et la création de `style.css`. Le diff les cumule.

Et pour seulement connaître les fichiers touchés :

```bash
git diff --stat HEAD~4 HEAD
```

```text
 README.md  |  2 ++
 index.html | 11 +++++++++++
 style.css  |  4 ++++
 3 files changed, 17 insertions(+)
```

## Retrouver qui a écrit une ligne : git blame

`git blame` affiche, pour chaque ligne d'un fichier, le commit, l'auteur et la date de sa dernière modification :

```bash
git blame README.md
```

```text
^fcc7423 (Camille Martin 2026-11-02 09:11:00 +0100 1) # Site de SMK Formation
bc5228df (Camille Martin 2026-11-02 09:22:00 +0100 2) Petit site vitrine d'un organisme de formation.
e9cde7e9 (Camille Martin 2026-11-02 09:23:00 +0100 3) Contact : contact@exemple.fr
```

Malgré son nom (*blame* signifie « reproche »), c'est surtout un outil d'enquête : retrouver le commit qui a introduit une ligne, puis lire son message pour comprendre **pourquoi** elle existe.

## À retenir

- `git log --oneline` donne une vue d'ensemble ; `-n`, `--stat`, `-p`, `--author`, `--grep` et `-- fichier` affinent la recherche.
- `git show` affiche un commit et son diff ; `git show réf:fichier` affiche un fichier dans une version donnée.
- `HEAD` désigne le commit courant, `HEAD~1` son parent, `HEAD~2` le commit d'avant, etc.
- `git diff A B` compare deux versions ; `--stat` en donne le résumé.
- `git blame` indique pour chaque ligne le commit qui l'a modifiée en dernier.

## Exercices

### Exercice 1 — Les commits de la page d'accueil

Affichez, un par ligne, les commits qui ont modifié `index.html`.

```solution-bash
cd ~/site-smk
git log --oneline -- index.html
```

```text
2b8a452 Crée la page d'accueil
```

### Exercice 2 — Le premier README

Affichez le contenu de `README.md` tel qu'il était dans le tout premier commit (le cinquième en partant de HEAD).

```solution-bash
cd ~/site-smk
git show HEAD~4:README.md
```

```text
# Site de SMK Formation
```

### Exercice 3 — Choisir la bonne commande

Associez chaque besoin à une commande : (a) voir le diff du dernier commit ; (b) savoir quels fichiers ont changé entre HEAD~3 et HEAD ; (c) savoir qui a modifié en dernier la ligne 2 d'un fichier.

```solution-text
(a) git show (ou git show HEAD)
(b) git diff --stat HEAD~3 HEAD
(c) git blame fichier (puis lire la ligne 2)
```
"""

M2_L2 = r"""
## Tous les fichiers ne doivent pas être versionnés

Un projet contient souvent des fichiers qui n'ont rien à faire dans l'historique :

- des fichiers **générés** automatiquement : journaux (`*.log`), fichiers compilés, dossier `node_modules/` d'un projet JavaScript, dossier `__pycache__/` en Python ;
- des fichiers **personnels** : notes, réglages de votre éditeur, fichiers système comme `.DS_Store` sur macOS ;
- des fichiers **secrets** : mots de passe, clés d'API, fichier `.env`.

Créez-en quelques-uns dans le projet :

```bash
cd ~/site-smk
echo "Penser à ajouter la page tarifs" > notes-perso.txt
echo "erreur 404 sur /contact" > serveur.log
echo "CLE_API=valeur-de-demonstration" > .env
git status -s
```

```text
?? .env
?? notes-perso.txt
?? serveur.log
```

Ils apparaissent tous comme non suivis : un `git add .` un peu rapide les enverrait dans l'historique.

## Le fichier .gitignore

Un fichier nommé `.gitignore`, placé à la racine du dépôt, liste les fichiers que Git doit **ignorer** :

```bash
cat > .gitignore <<'EOF'
# Notes personnelles
notes-perso.txt

# Journaux
*.log

# Secrets : ne jamais les versionner
.env
EOF
git status -s
```

```text
?? .gitignore
```

Les trois fichiers ont disparu de `git status` ; seul `.gitignore` reste à ajouter. Le `.gitignore` lui-même **doit** être versionné, pour que toute l'équipe partage les mêmes règles :

```bash
git add .gitignore
git commit -m "Ignore les notes, les journaux et les secrets"
```

```text
[main 6982fe1] Ignore les notes, les journaux et les secrets
 1 file changed, 8 insertions(+)
 create mode 100644 .gitignore
```

## La syntaxe des motifs

| Motif | Ignore |
|---|---|
| `notes-perso.txt` | tout fichier ou dossier portant ce nom, où qu'il soit |
| `*.log` | tous les fichiers se terminant par `.log` |
| `build/` | le dossier `build` et tout son contenu |
| `/config.local` | `config.local` à la racine uniquement |
| `!important.log` | **exception** : ne pas ignorer ce fichier |
| `# texte` | un commentaire |

Pour savoir quelle règle ignore un fichier, utilisez `git check-ignore -v` :

```bash
git check-ignore -v serveur.log
```

```text
.gitignore:5:*.log	serveur.log
```

Git répond : la règle de la ligne 5 de `.gitignore`, `*.log`, ignore `serveur.log`.

> Des modèles de `.gitignore` adaptés à chaque langage existent (GitHub en propose à la création d'un dépôt). Partez de l'un d'eux plutôt que d'une page blanche.

## Un secret déjà commité ?

`.gitignore` n'agit que sur les fichiers **non suivis**. Si un fichier a déjà été commité, l'ajouter au `.gitignore` ne suffit pas. Et si ce fichier contenait un secret, le retirer ne l'efface pas des commits précédents : considérez le secret comme **compromis** et changez-le (régénérez la clé, modifiez le mot de passe). Nettoyer l'historique est possible, mais délicat, et ne sert à rien si le dépôt a déjà été partagé.

## Arrêter de suivre un fichier : git rm --cached

Imaginez que vous ayez commité par erreur un fichier de brouillon :

```bash
echo "Idées en vrac" > brouillon.txt
git add brouillon.txt
git commit -m "Ajoute un brouillon"
```

```text
[main edce98e] Ajoute un brouillon
 1 file changed, 1 insertion(+)
 create mode 100644 brouillon.txt
```

Pour que Git cesse de le suivre **sans le supprimer de votre disque**, utilisez `git rm --cached`, puis ajoutez-le au `.gitignore` :

```bash
git rm --cached brouillon.txt
echo "brouillon.txt" >> .gitignore
git status -s
```

```text
rm 'brouillon.txt'
 M .gitignore
D  brouillon.txt
```

`D ` signifie que la suppression du fichier **dans le dépôt** est prête à être validée ; `.gitignore` est modifié. Le fichier, lui, est toujours là :

```bash
git commit -am "Ne suit plus le brouillon"
ls
```

```text
[main 0079643] Ne suit plus le brouillon
 2 files changed, 1 insertion(+), 1 deletion(-)
 delete mode 100644 brouillon.txt
README.md  brouillon.txt  index.html  notes-perso.txt  serveur.log  style.css
```

## Supprimer et renommer : git rm et git mv

Pour supprimer un fichier suivi à la fois du disque et du dépôt, utilisez `git rm fichier`. Pour le renommer ou le déplacer, `git mv ancien nouveau`. Rangez la feuille de style dans un dossier `css` :

```bash
mkdir css
git mv style.css css/style.css
git status
```

```text
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	renamed:    style.css -> css/style.css
```

Git a reconnu le **renommage** (*renamed*). Si vous déplacez le fichier avec votre explorateur de fichiers au lieu de `git mv`, ce n'est pas grave : après un `git add` des deux chemins (ou `git add -A`), Git détecte qu'il s'agit du même contenu et affiche aussi *renamed*.

Reliez maintenant la feuille de style à la page d'accueil : dans `index.html`, ajoutez la ligne `<link rel="stylesheet" href="css/style.css">` juste après la ligne `<title>`. Avec votre éditeur, c'est une seule ligne à insérer ; la commande ci-dessous réécrit le fichier complet avec ce nouveau contenu :

```bash
cat > index.html <<'EOF'
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>SMK Formation</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <h1>Bienvenue chez SMK Formation</h1>
  <p>Des formations en informatique, à votre rythme.</p>
</body>
</html>
EOF
git diff
```

```text
diff --git a/index.html b/index.html
index 0cde10e..72a5832 100644
--- a/index.html
+++ b/index.html
@@ -3,6 +3,7 @@
 <head>
   <meta charset="utf-8">
   <title>SMK Formation</title>
+  <link rel="stylesheet" href="css/style.css">
 </head>
 <body>
   <h1>Bienvenue chez SMK Formation</h1>
```

```bash
git commit -am "Range la feuille de style dans css/ et la relie à l'accueil"
```

```text
[main 0e71feb] Range la feuille de style dans css/ et la relie à l'accueil
 2 files changed, 1 insertion(+)
 rename style.css => css/style.css (100%)
```

## À retenir

- Le fichier `.gitignore` liste les fichiers à ignorer : fichiers générés, personnels et surtout **secrets**.
- `.gitignore` se versionne, et n'agit que sur les fichiers **non suivis**.
- `git check-ignore -v fichier` indique la règle qui ignore un fichier.
- `git rm --cached fichier` arrête le suivi en conservant le fichier ; `git rm` le supprime aussi du disque.
- `git mv` renomme ou déplace un fichier suivi ; Git détecte aussi les renommages faits à la main.
- Un secret commité doit être considéré comme compromis : changez-le.

## Exercices

### Exercice 1 — Écrire un .gitignore

Un projet Python produit des dossiers `__pycache__/`, un environnement virtuel `venv/`, des fichiers `*.pyc` et utilise un fichier `.env`. Écrivez le `.gitignore`.

```solution-text
# Fichiers générés par Python
__pycache__/
*.pyc

# Environnement virtuel
venv/

# Secrets
.env
```

### Exercice 2 — Pourquoi est-il encore suivi ?

Dans `site-smk`, vous ajoutez `index.html` au `.gitignore`, puis vous le modifiez. `git status` le montre toujours comme modifié. Pourquoi ? Vérifiez-le.

```solution-bash
cd ~/site-smk
echo "index.html" >> .gitignore
echo "<!-- test -->" >> index.html
git status -s
```

```text
 M .gitignore
 M index.html
```

```solution-text
.gitignore ne concerne que les fichiers non suivis : index.html est suivi depuis longtemps,
Git continue donc de surveiller ses modifications. Pour l'ignorer vraiment, il faudrait
git rm --cached index.html (ce qui, ici, n'aurait évidemment aucun sens pour la page d'accueil).
```

### Exercice 3 — Une exception

Vous voulez ignorer tous les fichiers `.log` sauf `important.log`. Quelles lignes écrivez-vous dans `.gitignore`, et dans quel ordre ?

```solution-text
*.log
!important.log

L'ordre compte : la règle d'exception (!) doit venir après la règle qui ignore les .log,
car la dernière règle qui correspond à un fichier l'emporte.
```
"""

M2_L3 = r"""
## Plusieurs façons d'annuler

Avec Git, presque tout se rattrape. Mais « annuler » peut vouloir dire beaucoup de choses : abandonner une modification en cours, retirer un fichier de l'index, corriger le dernier commit, ou défaire un commit ancien. Chaque situation a sa commande.

| Situation | Commande |
|---|---|
| Abandonner les modifications d'un fichier (pas encore indexées) | `git restore fichier` |
| Retirer un fichier de l'index (en gardant les modifications) | `git restore --staged fichier` |
| Corriger le message ou le contenu du **dernier** commit | `git commit --amend` |
| Annuler un commit en créant un commit inverse | `git revert <commit>` |
| Déplacer la branche vers un commit antérieur | `git reset` |

## Abandonner une modification : git restore

Vous modifiez la page d'accueil… et le résultat ne vous plaît pas :

```bash
cd ~/site-smk
echo "<p>Texte de test à jeter</p>" >> index.html
git status -s
```

```text
 M index.html
```

`git restore` remet le fichier dans l'état du dernier commit (plus exactement, de l'index) :

```bash
git restore index.html
git status -s
```

`git status -s` n'affiche plus rien : le dépôt est propre.

> **Attention** : `git restore` efface définitivement les modifications non enregistrées du fichier. Elles n'ont jamais été commitées : Git ne peut pas les retrouver.

## Retirer un fichier de l'index : git restore --staged

Vous avez ajouté à l'index une modification que vous ne voulez pas encore valider :

```bash
echo "Prochaine session : janvier" >> README.md
git add README.md
git status -s
```

```text
M  README.md
```

```bash
git restore --staged README.md
git status -s
```

```text
 M README.md
```

La modification est sortie de l'index (`M` est passé dans la colonne de droite), mais elle est toujours dans le fichier. Comme vous ne la voulez finalement pas, abandonnez-la :

```bash
git restore README.md
```

> Dans d'anciens tutoriels, vous verrez `git checkout -- fichier` et `git reset HEAD fichier` pour ces deux opérations. Elles fonctionnent toujours, mais `git restore`, plus récent, a été introduit justement pour rendre ces actions plus claires.

## Corriger le dernier commit : git commit --amend

Vous ajoutez un pied de page et validez… avec une faute dans le message, et en oubliant un fichier :

```bash
cat > pied.html <<'EOF'
<footer>© SMK Formation</footer>
EOF
echo "footer { color: gray; }" >> css/style.css
git add pied.html
git commit -m "Ajoute le pied de pgae"
```

```text
[main 78d3a99] Ajoute le pied de pgae
 1 file changed, 1 insertion(+)
 create mode 100644 pied.html
```

`git commit --amend` **remplace** le dernier commit par un nouveau, qui contient l'index actuel et le message de votre choix :

```bash
git add css/style.css
git commit --amend -m "Ajoute le pied de page et son style"
```

```text
[main 62e8ca5] Ajoute le pied de page et son style
 Date: Mon Nov 2 10:01:00 2026 +0100
 2 files changed, 2 insertions(+)
 create mode 100644 pied.html
```

```bash
git log --oneline -n 3
```

```text
62e8ca5 (HEAD -> main) Ajoute le pied de page et son style
0e71feb Range la feuille de style dans css/ et la relie à l'accueil
0079643 Ne suit plus le brouillon
```

Le commit fautif a disparu de la branche : à sa place, un commit avec un **nouveau hachage**. C'est pourquoi la règle d'or est la suivante :

> **Ne modifiez jamais un commit déjà partagé** (envoyé sur un dépôt distant) : vos collègues ont l'ancien commit, et leur historique ne correspondrait plus au vôtre. `--amend` est réservé aux commits encore locaux.

## Annuler un commit partagé : git revert

Pour défaire un commit **sans réécrire l'historique**, `git revert` crée un nouveau commit qui applique l'inverse des changements. Ajoutez un bandeau promotionnel, puis changez d'avis :

```bash
echo "<p>Promotion : -20 % ce mois-ci !</p>" > bandeau.html
git add bandeau.html
git commit -m "Ajoute un bandeau promotionnel"
```

```text
[main 95e3ecd] Ajoute un bandeau promotionnel
 1 file changed, 1 insertion(+)
 create mode 100644 bandeau.html
```

```bash
git revert --no-edit HEAD
```

```text
[main 9b24c9d] Revert "Ajoute un bandeau promotionnel"
 Date: Mon Nov 2 10:07:00 2026 +0100
 1 file changed, 1 deletion(-)
 delete mode 100644 bandeau.html
```

Sans `--no-edit`, Git ouvre l'éditeur pour vous laisser modifier le message proposé, `Revert "…"`. Le commit d'origine **reste** dans l'historique, suivi de son annulation :

```bash
git log --oneline -n 3
```

```text
9b24c9d (HEAD -> main) Revert "Ajoute un bandeau promotionnel"
95e3ecd Ajoute un bandeau promotionnel
62e8ca5 Ajoute le pied de page et son style
```

C'est la méthode sûre pour annuler un changement déjà partagé : personne ne perd rien, et l'historique garde la trace de ce qui s'est passé.

## Revenir en arrière : git reset

`git reset <commit>` déplace la branche courante vers un commit antérieur : les commits suivants ne font plus partie de la branche. Son option détermine ce que deviennent leurs modifications :

| Option | Les modifications des commits retirés… |
|---|---|
| `--soft` | restent **dans l'index**, prêtes à être revalidées |
| `--mixed` (par défaut) | restent dans les fichiers, **hors de l'index** |
| `--hard` | sont **supprimées** des fichiers |

Faites un commit d'essai, puis retirez-le avec `--soft` :

```bash
echo "essai" > essai.txt
git add essai.txt
git commit -m "Essai"
git reset --soft HEAD~1
git status -s
```

```text
[main 6991db8] Essai
 1 file changed, 1 insertion(+)
 create mode 100644 essai.txt
A  essai.txt
```

Le commit « Essai » a disparu de la branche, mais `essai.txt` est toujours dans l'index (`A `). Utile, par exemple, pour regrouper plusieurs petits commits locaux en un seul. Faites le ménage :

```bash
git restore --staged essai.txt
rm essai.txt
git status -s
```

> `git reset --hard` est la commande la plus dangereuse de ce module : elle efface les modifications non commitées **sans possibilité de retour**. Avant de l'utiliser, tapez `git status` et vérifiez qu'il n'y a rien à perdre. Comme `--amend`, `reset` réécrit l'historique : ne l'utilisez pas sur des commits déjà partagés.

## Le filet de sécurité : git reflog

Git garde pendant un certain temps (par défaut plusieurs semaines) la liste des positions successives de `HEAD`, dans le **reflog**. Même un commit retiré par `reset` ou remplacé par `--amend` y figure encore :

```bash
git reflog -n 6
```

```text
9b24c9d (HEAD -> main) HEAD@{0}: reset: moving to HEAD~1
6991db8 HEAD@{1}: commit: Essai
9b24c9d (HEAD -> main) HEAD@{2}: revert: Revert "Ajoute un bandeau promotionnel"
95e3ecd HEAD@{3}: commit: Ajoute un bandeau promotionnel
62e8ca5 HEAD@{4}: commit (amend): Ajoute le pied de page et son style
78d3a99 HEAD@{5}: commit: Ajoute le pied de pgae
```

On y retrouve le commit « Essai » et l'ancien commit « Ajoute le pied de pgae ». Pour récupérer un commit perdu, il suffit de repérer son hachage dans le reflog, puis de créer une branche dessus (`git branch sauvetage <hachage>`) ou de revenir dessus avec `git reset`.

## À retenir

- `git restore fichier` abandonne les modifications non indexées (définitivement).
- `git restore --staged fichier` retire un fichier de l'index sans toucher à son contenu.
- `git commit --amend` remplace le dernier commit : réservé aux commits **non partagés**.
- `git revert` annule un commit en créant un commit inverse : la méthode sûre pour l'historique partagé.
- `git reset --soft | --mixed | --hard` déplace la branche ; `--hard` efface les modifications.
- `git reflog` garde la trace des positions de HEAD et permet de retrouver un commit « perdu ».

## Exercices

### Exercice 1 — Quelle commande ?

Pour chaque situation, donnez la commande : (a) vous venez de valider avec le message « Coriger le titre » (pas encore partagé) ; (b) un commit envoyé hier sur le serveur commun a introduit un bug ; (c) vous avez fait `git add style.css` par erreur.

```solution-text
(a) git commit --amend -m "Corrige le titre" : le commit n'est pas partagé, on peut le remplacer.
(b) git revert <hachage du commit> : on annule sans réécrire l'historique partagé.
(c) git restore --staged style.css : le fichier sort de l'index, ses modifications sont conservées.
```

### Exercice 2 — Un oubli dans le dernier commit

Dans `site-smk`, créez `mentions.html` et validez-le, puis rendez-vous compte que vous vouliez aussi ajouter `cgv.html` dans le même commit. Corrigez sans créer de second commit.

```solution-bash
cd ~/site-smk
echo "<h1>Mentions légales</h1>" > mentions.html
git add mentions.html
git commit -m "Ajoute les pages légales"
echo "<h1>Conditions générales de vente</h1>" > cgv.html
git add cgv.html
git commit --amend --no-edit
git show --stat --oneline HEAD
```

```text
[main 2a4b9d9] Ajoute les pages légales
 1 file changed, 1 insertion(+)
 create mode 100644 mentions.html
[main 389f26e] Ajoute les pages légales
 Date: Mon Nov 2 10:17:00 2026 +0100
 2 files changed, 2 insertions(+)
 create mode 100644 cgv.html
 create mode 100644 mentions.html
389f26e (HEAD -> main) Ajoute les pages légales
 cgv.html      | 1 +
 mentions.html | 1 +
 2 files changed, 2 insertions(+)
```

```solution-text
--no-edit conserve le message du commit remplacé. Le nouveau commit contient les deux fichiers.
```

### Exercice 3 — Vrai ou faux ?

« `git revert HEAD` supprime le dernier commit de l'historique. »

```solution-text
Faux. git revert ajoute un nouveau commit qui annule les changements du dernier commit ;
celui-ci reste visible dans l'historique. C'est git reset qui retire des commits de la branche.
```
"""

QUIZ_M2 = [
    ("single", "Quelle commande affiche les trois derniers commits, un par ligne ?", None,
     ["git log --oneline -n 3", "git show -3", "git status -3", "git diff --oneline 3"], [0],
     "--oneline affiche un commit par ligne et -n 3 (ou -3) limite l'affichage aux trois commits les plus récents."),
    ("single", "Que désigne HEAD~2 ?", None,
     ["Le deuxième commit du dépôt", "Le commit situé deux commits avant le commit courant",
      "Les deux derniers commits", "La branche numéro 2"], [1],
     "HEAD est le commit courant, HEAD~1 son parent, HEAD~2 le parent de son parent : deux commits en arrière."),
    ("single", "Quelle commande affiche le contenu de README.md tel qu'il était dans le commit précédent ?", None,
     ["git diff README.md", "git log README.md", "git show HEAD~1:README.md", "git restore README.md"], [2],
     "La syntaxe référence:chemin de git show affiche un fichier dans une version donnée, sans rien modifier."),
    ("multiple", "Quels fichiers est-il raisonnable de mettre dans .gitignore ?", None,
     ["Un fichier .env contenant des clés d'API", "Les journaux *.log", "Le fichier README.md", "Le dossier node_modules/"], [0, 1, 3],
     "On ignore les secrets, les fichiers générés et les dépendances téléchargées. Le README fait partie du projet et doit être versionné."),
    ("true_false", "Ajouter un fichier déjà commité au .gitignore suffit pour que Git cesse de le suivre.", None,
     ["Vrai", "Faux"], [1],
     ".gitignore n'agit que sur les fichiers non suivis. Pour un fichier déjà suivi, il faut aussi git rm --cached fichier, puis valider."),
    ("single", "Vous avez commité et partagé un fichier contenant un mot de passe. Que faut-il faire en priorité ?", None,
     ["Rien, il suffit de supprimer le fichier dans un nouveau commit",
      "Changer le mot de passe, car il reste lisible dans l'historique",
      "Ajouter le fichier au .gitignore", "Renommer le fichier avec git mv"], [1],
     "Le mot de passe reste dans les commits précédents, et d'autres en ont peut-être une copie : il est compromis et doit être changé. Le retirer du dépôt vient ensuite."),
    ("single", "Que fait git restore --staged style.css ?", None,
     ["Il supprime style.css", "Il annule les modifications de style.css",
      "Il crée un commit qui annule style.css", "Il retire style.css de l'index en conservant ses modifications"], [3],
     "--staged agit sur l'index : le fichier n'entrera pas dans le prochain commit, mais son contenu modifié est conservé dans le répertoire de travail."),
    ("single", "Un commit déjà envoyé sur le dépôt partagé de l'équipe a introduit un bug. Quelle commande permet de l'annuler sans réécrire l'historique ?", None,
     ["git reset --hard HEAD~1", "git commit --amend", "git revert <commit>", "git restore ."], [2],
     "git revert crée un nouveau commit qui applique l'inverse du commit visé : l'historique partagé n'est pas modifié, il s'enrichit."),
    ("multiple", "Quelles commandes réécrivent l'historique et sont donc à éviter sur des commits déjà partagés ?", None,
     ["git commit --amend", "git reset --hard HEAD~2", "git revert HEAD", "git log --oneline"], [0, 1],
     "--amend remplace le dernier commit et reset retire des commits de la branche : les copies de vos collègues ne correspondraient plus. revert ajoute un commit et log ne fait que lire."),
    ("single", "Après un git reset --soft HEAD~1, où se trouvent les modifications du commit retiré ?", None,
     ["Dans l'index, prêtes à être revalidées", "Nulle part : elles sont perdues",
      "Dans un nouveau commit", "Sur le dépôt distant"], [0],
     "--soft déplace la branche mais laisse l'index et les fichiers intacts : les changements du commit retiré sont dans l'index. --mixed les laisserait hors de l'index, --hard les supprimerait."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas avec Git",
        "description": "Comprendre la gestion de versions, configurer Git et créer vos premiers commits.",
        "status": "published",
        "lessons": [
            ("pourquoi-git", "Pourquoi versionner son code ?",
             "Gestion de versions, Git et GitHub, installation et configuration.", M1_L1, 20),
            ("premier-depot", "Créer un dépôt et un premier commit",
             "git init, git status, les trois zones, git add, git commit, git log.", M1_L2, 20),
            ("cycle-de-travail", "Le cycle modifier, indexer, valider",
             "git status -s, git diff, commits atomiques et bons messages.", M1_L3, 20),
        ],
        "quiz": ("Quiz — Premiers pas avec Git", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Historique, fichiers ignorés et retours en arrière",
        "description": "Explorer l'historique, ignorer des fichiers et annuler des modifications en toute sécurité.",
        "status": "published",
        "lessons": [
            ("historique", "Explorer l'historique",
             "git log et ses options, git show, HEAD~n, git diff entre versions, git blame.", M2_L1, 20),
            ("gitignore", "Ignorer, renommer et supprimer des fichiers",
             ".gitignore, secrets, git rm --cached, git mv.", M2_L2, 20),
            ("annuler", "Annuler et corriger",
             "git restore, git commit --amend, git revert, git reset et git reflog.", M2_L3, 20),
        ],
        "quiz": ("Quiz — Historique et retours en arrière", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Travailler avec des branches",
        "description": "Créer des branches, les fusionner et résoudre les conflits.",
        "status": "published",
        "lessons": [
            ("branches", "Créer et changer de branche",
             "git branch, git switch, HEAD, et git stash pour mettre de côté.", _m35.M3_L1, 20),
            ("fusionner", "Fusionner des branches",
             "git merge, avance rapide, commit de fusion, supprimer une branche.", _m35.M3_L2, 20),
            ("conflits", "Résoudre un conflit de fusion",
             "Marqueurs de conflit, résolution, git merge --abort.", _m35.M3_L3, 20),
        ],
        "quiz": ("Quiz — Travailler avec des branches", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Dépôts distants et GitHub",
        "description": "Partager un dépôt, publier sur GitHub et synchroniser son travail.",
        "status": "published",
        "lessons": [
            ("depots-distants", "Comprendre les dépôts distants",
             "git remote, git push, git clone et les branches de suivi.", _m35.M4_L1, 20),
            ("github", "Publier sur GitHub",
             "Compte, création d'un dépôt, authentification HTTPS ou SSH, README.", _m35.M4_L2, 20),
            ("synchroniser", "Synchroniser : fetch, pull et push",
             "Récupérer le travail des autres, push refusé, branches divergentes.", _m35.M4_L3, 20),
        ],
        "quiz": ("Quiz — Dépôts distants et GitHub", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Collaborer avec des pull requests",
        "description": "Proposer, relire et fusionner des modifications, contribuer via un fork, publier des versions.",
        "status": "published",
        "lessons": [
            ("pull-requests", "Le flux de travail des pull requests",
             "Branche de fonctionnalité, relecture, fusion et nettoyage.", _m35.M5_L1, 20),
            ("forks-et-versions", "Forks, contributions et versions",
             "Fork, dépôt upstream, synchronisation et étiquettes (tags).", _m35.M5_L2, 20),
            ("mini-projet", "Mini-projet : un projet d'équipe de bout en bout",
             "Dépôt, branches, conflit, dépôt partagé, pull request et version 1.0.", _m35.M5_L3, 20),
        ],
        "quiz": ("Quiz — Collaborer avec des pull requests", _m35.QUIZ_M5),
    },
]
