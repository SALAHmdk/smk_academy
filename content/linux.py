"""Contenu de la formation « Linux » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content linux`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Toutes les commandes s'exécutent dans un dossier d'exercice, ~/atelier, recréé au début de
chaque leçon. Les sorties affichées ont été obtenues en exécutant réellement les commandes
sur Ubuntu 24.04 (utilisateur non privilégié, messages en anglais : LANG=C.UTF-8) ; seuls le nom
d'utilisateur, le dossier personnel, les dates et les PID varient d'une machine à l'autre.
Les commandes d'administration (sudo, apt, useradd, systemctl…) sont décrites mais n'ont pas été
exécutées : elles modifieraient le système.

Markdown : blocs ```bash pour les commandes, ```text pour leur sortie,
```solution-bash / ```solution-text pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("linux_m3_m5", _Path(__file__).with_name("linux_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "linux",
    "title": "Linux",
    "subtitle": "La ligne de commande et l'administration système.",
    "description": (
        "Prenez en main Linux par la ligne de commande, l'outil quotidien des administrateurs système et des "
        "équipes de cybersécurité. Vous apprendrez à naviguer dans l'arborescence, à manipuler et rechercher "
        "des fichiers, à enchaîner les commandes avec les redirections et les pipes, puis à gérer utilisateurs, "
        "droits, processus et paquets. La formation se termine par l'écriture de scripts Bash et un mini-projet : "
        "une petite boîte à outils d'administration et d'analyse de journaux."
    ),
    "category": "Cybersécurité",
    "category_slug": "cybersecurite",
    "topic": "Linux",
    "cover_label": "Lx",
    "level": "debutant",
    "duration_minutes": 480,
    "objectives": [
        "Naviguer et gérer des fichiers",
        "Gérer utilisateurs et droits",
        "Écrire des scripts Bash",
    ],
    "prerequisites": [
        "Aucun prérequis",
    ],
    "status": "published",
    "is_premium": False,
    "position": 47,
}

# ---------------------------------------------------------------------------
# Module 1 — Premiers pas dans le terminal
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Linux, qu'est-ce que c'est ?

**Linux** est, au sens strict, un **noyau** (en anglais *kernel*) : le cœur du système d'exploitation, qui gère le processeur, la mémoire, les disques et le réseau. Linus Torvalds l'a publié en 1991. Autour de ce noyau, on assemble des outils (beaucoup proviennent du projet GNU), un gestionnaire de paquets et souvent une interface graphique : l'ensemble forme une **distribution**.

| Distribution | Usage typique |
|---|---|
| Ubuntu, Linux Mint | postes de travail et serveurs, très répandues pour débuter |
| Debian | serveurs, réputée pour sa stabilité ; Ubuntu en dérive |
| Fedora, Red Hat Enterprise Linux, Rocky Linux | postes de développement et serveurs d'entreprise |
| Kali Linux | distribution dérivée de Debian, outillée pour les tests d'intrusion |

Linux fait tourner l'immense majorité des serveurs web, les infrastructures cloud, de nombreux équipements réseau et le système Android. Pour un administrateur ou un professionnel de la cybersécurité, savoir s'en servir est indispensable : les journaux à analyser, les serveurs à durcir et beaucoup d'outils de sécurité vivent sous Linux.

Cette formation utilise **Ubuntu**, mais presque tout ce que vous apprendrez s'applique aux autres distributions.

## Où pratiquer ?

Plusieurs solutions, toutes gratuites :

- **Ubuntu installé** sur un ordinateur, ou en double démarrage à côté de Windows ;
- une **machine virtuelle** (*virtual machine*, un ordinateur simulé) avec VirtualBox, par exemple : idéal pour expérimenter sans risque ;
- sous Windows, **WSL** (*Windows Subsystem for Linux*), qui installe un vrai Ubuntu accessible depuis un terminal Windows ;
- un petit serveur loué chez un hébergeur, auquel on se connecte à distance.

> Le terminal de macOS ressemble beaucoup à celui de Linux, mais ce n'est pas Linux : certaines options de commandes diffèrent. Pour suivre la formation, préférez une machine virtuelle ou WSL.

## Le terminal et le shell

Le **terminal** est la fenêtre dans laquelle vous tapez des commandes (sous Ubuntu : raccourci `Ctrl` + `Alt` + `T`). Le programme qui lit et exécute ces commandes s'appelle le **shell** (« coquille » autour du noyau). Sur Ubuntu, le shell par défaut est **Bash** (*Bourne Again SHell*).

En ouvrant un terminal, vous voyez une **invite de commande** (*prompt*) :

```text
sophie@pc-sophie:~$
```

| Partie | Signification |
|---|---|
| `sophie` | l'utilisateur connecté |
| `pc-sophie` | le nom de la machine |
| `~` | le dossier courant (`~` désigne votre dossier personnel) |
| `$` | vous êtes un utilisateur ordinaire ; `#` signalerait l'administrateur `root` |

Dans cette formation, les commandes sont écrites **sans l'invite**, pour que vous puissiez les copier directement. Leur résultat apparaît dans le bloc suivant. Les sorties ont été obtenues sur Ubuntu avec un système configuré en anglais : sur un système en français, certains messages sont traduits. Votre nom d'utilisateur, vos dates et vos tailles de fichiers seront différents.

## Vos premières commandes

`echo` affiche le texte qu'on lui donne :

```bash
echo Bonjour Linux
```

```text
Bonjour Linux
```

`whoami` (« qui suis-je ? ») affiche votre nom d'utilisateur et `pwd` (*print working directory*) le dossier dans lequel vous vous trouvez :

```bash
whoami
pwd
```

```text
sophie
/home/sophie
```

`date` affiche la date et l'heure (la vôtre sera évidemment différente), et `uname -s` le nom du noyau :

```bash
uname -s
```

```text
Linux
```

## Anatomie d'une commande

Une commande suit presque toujours la même structure :

```text
commande  -options  arguments
```

- la **commande** est le programme à lancer (`echo`, `ls`, `uname`…) ;
- les **options** modifient son comportement. Les options courtes commencent par un tiret (`-s`) et peuvent souvent se regrouper (`-sm` équivaut à `-s -m`) ; les options longues commencent par deux tirets (`--help`) ;
- les **arguments** indiquent sur quoi agir : un texte, un fichier, un dossier.

```bash
uname -sm
```

```text
Linux x86_64
```

`-m` ajoute l'architecture du processeur : `x86_64` sur la plupart des PC, `aarch64` sur un processeur ARM.

> Linux distingue les majuscules des minuscules : `echo` est une commande, `Echo` n'en est pas une. Il en va de même pour les noms de fichiers : `Notes.txt` et `notes.txt` sont deux fichiers différents.

## Obtenir de l'aide

Personne ne retient toutes les options. Trois réflexes :

1. `commande --help` affiche un résumé de l'aide (ici, on garde seulement les trois premières lignes grâce à `| head -3`, expliqué au module 2) ;
2. `man commande` ouvre le **manuel** complet ; on le parcourt avec les flèches, on cherche avec `/mot` et on quitte avec `q` ;
3. `type commande` indique de quel genre de commande il s'agit.

```bash
ls --help | head -3
```

```text
Usage: ls [OPTION]... [FILE]...
List information about the FILEs (the current directory by default).
Sort entries alphabetically if none of -cftuvSUX nor --sort is specified.
```

```bash
type cd
type mkdir
```

```text
cd is a shell builtin
mkdir is /usr/bin/mkdir
```

`cd` est intégré au shell (*builtin*), tandis que `mkdir` est un programme rangé dans le dossier `/usr/bin`.

## Les raccourcis qui font gagner du temps

| Raccourci | Effet |
|---|---|
| `Tab` | complète un nom de commande ou de fichier ; deux fois : affiche les possibilités |
| flèches haut / bas | parcourent les commandes déjà tapées |
| `Ctrl` + `R` | recherche dans l'historique |
| `Ctrl` + `C` | interrompt la commande en cours |
| `Ctrl` + `L` (ou `clear`) | efface l'écran |
| `Ctrl` + `Maj` + `C` / `V` | copier / coller dans la plupart des terminaux |

La commande `history` affiche la liste numérotée de vos commandes précédentes.

> Utilisez `Tab` en permanence : cela évite les fautes de frappe dans les noms de fichiers, la cause d'erreur la plus fréquente des débutants.

## À retenir

- Linux est un noyau ; une distribution (Ubuntu, Debian, Fedora…) y ajoute outils et logiciels.
- Le terminal affiche une invite ; le shell (Bash sur Ubuntu) exécute les commandes tapées.
- Une commande s'écrit `commande -options arguments` ; Linux respecte la casse.
- `--help`, `man` et `type` sont vos premières sources d'aide.
- `Tab`, les flèches et `Ctrl` + `C` sont les raccourcis à utiliser dès maintenant.

## Exercices

### Exercice 1 — Se présenter

Affichez la phrase « Je découvre Linux », puis votre nom d'utilisateur et le dossier courant.

```solution-bash
echo Je découvre Linux
whoami
pwd
```

### Exercice 2 — Lire une invite

Que vous apprend l'invite `admin@serveur-web:/var/log#` ?

```solution-text
- L'utilisateur connecté s'appelle admin.
- La machine s'appelle serveur-web.
- Le dossier courant est /var/log (le dossier des journaux).
- Le symbole # indique un shell administrateur (root) : chaque commande peut modifier tout le système, prudence.
```

### Exercice 3 — Chercher une option

En utilisant l'aide de `uname`, trouvez l'option qui affiche **toutes** les informations disponibles, puis essayez-la.

```solution-bash
uname --help | head -5
# L'option -a (ou --all) affiche toutes les informations :
uname -a
# La sortie (version du noyau, nom de la machine, date de compilation…) varie selon chaque ordinateur.
```
"""

M1_L2 = r"""
## Préparer le dossier d'exercice

Toutes les manipulations de cette formation se font dans un dossier d'exercice, `atelier`, placé dans votre dossier personnel. Copiez ce bloc dans votre terminal : il crée quelques dossiers et fichiers vides. Vous comprendrez `mkdir` et `touch` à la leçon suivante.

```bash
mkdir -p ~/atelier/projets/site ~/atelier/projets/scripts ~/atelier/documents/factures ~/atelier/photos
touch ~/atelier/documents/cv.txt ~/atelier/documents/factures/f-001.pdf ~/atelier/photos/plage.jpg
touch ~/atelier/projets/site/index.html ~/atelier/.config-secrete
```

## Une seule arborescence

Sous Windows, chaque disque a sa lettre (`C:`, `D:`). Sous Linux, tout part d'une **racine** unique, notée `/`. Les disques, clés USB et partages réseau sont rattachés (on dit **montés**) quelque part dans cette arborescence.

| Dossier | Contenu |
|---|---|
| `/home` | les dossiers personnels des utilisateurs (`/home/sophie`) |
| `/root` | le dossier personnel de l'administrateur `root` |
| `/etc` | les fichiers de configuration du système |
| `/var` | les données qui varient ; `/var/log` contient les **journaux** (*logs*) |
| `/tmp` | les fichiers temporaires, souvent effacés au redémarrage |
| `/usr` | les programmes et bibliothèques installés (`/usr/bin`) |
| `/bin`, `/sbin` | les commandes essentielles (sur Ubuntu, ce sont des raccourcis vers `/usr/bin` et `/usr/sbin`) |
| `/dev` | les périphériques, représentés comme des fichiers |
| `/proc` | des informations sur les processus et le noyau, générées à la volée |
| `/boot` | le noyau et le chargeur de démarrage |
| `/mnt`, `/media` | les points de montage (disques, clés USB) |

> Sous Linux, « tout est fichier » : un disque, un terminal ou les informations d'un processus se lisent comme des fichiers. C'est ce qui rend les outils en ligne de commande si polyvalents.

Le séparateur des dossiers est la barre oblique `/` (et non `\` comme sous Windows).

## Où suis-je ? `pwd`

```bash
pwd
```

```text
/home/sophie
```

À l'ouverture d'un terminal, vous êtes dans votre dossier personnel, que le shell abrège en `~` (tilde).

## Se déplacer : `cd`

`cd` (*change directory*) change le dossier courant :

```bash
cd ~/atelier/projets
pwd
```

```text
/home/sophie/atelier/projets
```

Quelques raccourcis indispensables :

| Écriture | Signification |
|---|---|
| `.` | le dossier courant |
| `..` | le dossier parent (un niveau au-dessus) |
| `~` | votre dossier personnel |
| `cd` seul | retour au dossier personnel |
| `cd -` | retour au dossier précédent (il l'affiche) |

```bash
cd ~/atelier/projets/site
cd ..
pwd
cd ../documents
pwd
cd -
```

```text
/home/sophie/atelier/projets
/home/sophie/atelier/documents
/home/sophie/atelier/projets
```

## Chemins absolus et relatifs

- Un chemin **absolu** commence par `/` : il part de la racine et fonctionne où que vous soyez (`/home/sophie/atelier/photos`).
- Un chemin **relatif** part du dossier courant (`photos`, `../documents`, `./site`).

Depuis `~/atelier`, les trois dernières commandes suivantes mènent au même endroit (remplacez `sophie` par votre propre nom d'utilisateur dans le chemin absolu) :

```bash
cd ~/atelier
cd photos
cd /home/sophie/atelier/photos
cd ~/atelier/photos
```

Si le dossier n'existe pas, `cd` le signale :

```bash
cd ~/atelier
cd videos
```

```text
bash: cd: videos: No such file or directory
```

## Lister le contenu : `ls`

`ls` (*list*) affiche le contenu d'un dossier, le dossier courant par défaut :

```bash
cd ~/atelier
ls
```

```text
documents  photos  projets
```

On peut lui donner un ou plusieurs chemins :

```bash
cd ~/atelier
ls documents projets
```

```text
documents:
cv.txt  factures

projets:
scripts  site
```

### Les options les plus utiles

| Option | Effet |
|---|---|
| `-l` | format long : droits, propriétaire, taille, date |
| `-a` | affiche aussi les fichiers **cachés** (ceux dont le nom commence par un point) |
| `-h` | tailles lisibles (`4.0K`, `12M`) avec `-l` |
| `-R` | parcourt les sous-dossiers récursivement |
| `-d` | affiche le dossier lui-même et non son contenu |
| `-F` | ajoute `/` après les dossiers |

```bash
cd ~/atelier
ls -a
```

```text
.  ..  .config-secrete  documents  photos  projets
```

Le fichier `.config-secrete` n'apparaissait pas avec `ls` seul : les fichiers commençant par un point sont **cachés**. Ce n'est pas une protection, seulement une convention pour ranger les fichiers de configuration (`.bashrc`, `.ssh`…). `.` et `..` désignent le dossier lui-même et son parent.

```bash
cd ~/atelier
ls -l
```

```text
total 12
drwxrwxr-x 3 sophie sophie 4096 Dec  2 11:20 documents
drwxrwxr-x 2 sophie sophie 4096 Dec  2 11:20 photos
drwxrwxr-x 4 sophie sophie 4096 Dec  2 11:20 projets
```

Le premier caractère indique le type : `d` pour un dossier (*directory*), `-` pour un fichier ordinaire, `l` pour un lien. Les colonnes suivantes (droits, propriétaire, groupe) sont détaillées au module 3. La date est celle de la dernière modification : la vôtre sera différente.

Les options se combinent. Pour voir l'ensemble de l'arborescence :

```bash
cd ~/atelier
ls -RF
```

```text
.:
documents/  photos/  projets/

./documents:
cv.txt  factures/

./documents/factures:
f-001.pdf

./photos:
plage.jpg

./projets:
scripts/  site/

./projets/scripts:

./projets/site:
index.html
```

Enfin, `ls -d` permet de vérifier l'existence de dossiers système sans afficher leur contenu :

```bash
ls -d /etc /home /tmp /usr/bin /var/log
```

```text
/etc  /home  /tmp  /usr/bin  /var/log
```

## À retenir

- Tout part de la racine `/` ; votre dossier personnel est `/home/<nom>`, abrégé `~`.
- `pwd` affiche le dossier courant, `cd` en change, `ls` liste le contenu.
- `.` = ici, `..` = parent, `~` = dossier personnel, `cd -` = dossier précédent.
- Un chemin absolu commence par `/`, un chemin relatif part du dossier courant.
- `ls -l` (détails), `-a` (fichiers cachés), `-h` (tailles lisibles), `-R` (récursif).

## Exercices

### Exercice 1 — Aller-retour

Depuis votre dossier personnel, allez dans `~/atelier/documents/factures` avec un chemin relatif, affichez le dossier courant, puis remontez dans `~/atelier` en une seule commande.

```solution-bash
cd
cd atelier/documents/factures
pwd
# /home/sophie/atelier/documents/factures
cd ../..
pwd
# /home/sophie/atelier
```

### Exercice 2 — Fichiers cachés

Affichez, au format long, **tous** les fichiers de `~/atelier`, y compris les fichiers cachés. Quelle est la taille de `.config-secrete` ?

```solution-bash
ls -la ~/atelier
# .config-secrete a une taille de 0 octet : il a été créé vide par touch.
```

### Exercice 3 — Absolu ou relatif ?

Classez ces chemins : `/var/log`, `../photos`, `~/atelier`, `site/index.html`, `/home/sophie`.

```solution-text
- Absolus : /var/log et /home/sophie (ils commencent par /).
- Relatifs : ../photos et site/index.html (ils dépendent du dossier courant).
- ~/atelier est un cas particulier : le shell remplace ~ par le chemin absolu de votre dossier personnel
  (/home/sophie/atelier), il fonctionne donc où que vous soyez.
```
"""

M1_L3 = r"""
## Préparer le dossier d'exercice

Partez d'un dossier `atelier` vide (la commande `rm -rf`, expliquée plus bas, supprime l'ancien s'il existe) :

```bash
rm -rf ~/atelier
mkdir ~/atelier
cd ~/atelier
```

## Créer des dossiers : `mkdir`

`mkdir` (*make directory*) crée un ou plusieurs dossiers :

```bash
cd ~/atelier
mkdir notes archives
ls
```

```text
archives  notes
```

Pour créer une arborescence complète d'un coup, ajoutez `-p` (*parents*) : les dossiers intermédiaires manquants sont créés, et aucune erreur n'est signalée si le dossier existe déjà.

```bash
cd ~/atelier
mkdir clients/2026/janvier
mkdir -p clients/2026/janvier
ls -R clients
```

```text
mkdir: cannot create directory ‘clients/2026/janvier’: No such file or directory
clients:
2026

clients/2026:
janvier

clients/2026/janvier:
```

Sans `-p`, la première commande échoue car `clients` et `clients/2026` n'existent pas encore.

## Créer des fichiers vides : `touch`

`touch` crée un fichier vide s'il n'existe pas (et met simplement à jour sa date de modification s'il existe déjà) :

```bash
cd ~/atelier
touch notes/reunion.txt notes/idees.txt
ls notes
```

```text
idees.txt  reunion.txt
```

> Évitez les espaces et les accents dans les noms de fichiers : ils compliquent l'écriture des commandes. Préférez `compte-rendu.txt` ou `compte_rendu.txt`. Si un nom contient un espace, entourez-le de guillemets : `touch "mon fichier.txt"`.

## Copier : `cp`

`cp source destination` copie un fichier. Si la destination est un dossier existant, la copie y est placée sous le même nom.

```bash
cd ~/atelier
cp notes/idees.txt notes/idees-copie.txt
cp notes/reunion.txt archives/
ls notes archives
```

```text
archives:
reunion.txt

notes:
idees-copie.txt  idees.txt  reunion.txt
```

Pour copier un **dossier** et tout son contenu, il faut l'option `-r` (*recursive*) :

```bash
cd ~/atelier
cp notes archives
cp -r notes archives/notes-sauvegarde
ls archives
```

```text
cp: -r not specified; omitting directory 'notes'
notes-sauvegarde  reunion.txt
```

> Attention : `cp` écrase sans prévenir un fichier de destination qui existe déjà. L'option `-i` (*interactive*) demande confirmation avant d'écraser.

## Déplacer et renommer : `mv`

`mv` (*move*) sert à la fois à **déplacer** et à **renommer**. Contrairement à `cp`, il fonctionne directement sur les dossiers.

```bash
cd ~/atelier
mv notes/idees-copie.txt notes/brouillon.txt
mv notes/brouillon.txt archives/
mv clients clients-2026
ls notes archives
ls -d clients*
```

```text
archives:
brouillon.txt  notes-sauvegarde  reunion.txt

notes:
idees.txt  reunion.txt
clients-2026
```

## Supprimer : `rm` et `rmdir`

- `rm fichier` supprime un fichier ;
- `rmdir dossier` supprime un dossier **vide** ;
- `rm -r dossier` supprime un dossier et tout son contenu ;
- `rm -i` demande confirmation pour chaque fichier ;
- `rm -f` (*force*) ne pose aucune question et ignore les fichiers absents.

```bash
cd ~/atelier
rm archives/brouillon.txt
rmdir archives
rm archives/reunion.txt
rm -r archives/notes-sauvegarde
rmdir archives
ls
```

```text
rmdir: failed to remove 'archives': Directory not empty
clients-2026  notes
```

Le premier `rmdir` échoue car `archives` contient encore `reunion.txt` et le dossier `notes-sauvegarde`. Une fois ceux-ci supprimés, le second `rmdir` réussit. Ce garde-fou fait de `rmdir` un choix prudent : il ne supprime jamais rien d'autre qu'un dossier déjà vide.

> **Il n'y a pas de corbeille** dans le terminal : un fichier supprimé avec `rm` est perdu. La commande `rm -rf` (récursif et sans confirmation) est particulièrement dangereuse : relisez toujours le chemin avant de valider, et ne l'utilisez jamais avec `sudo` sans être certain de ce que vous faites.

## Les jokers

Le shell remplace certains caractères spéciaux par les noms de fichiers qui correspondent, **avant** d'exécuter la commande :

| Joker | Correspond à | Exemple |
|---|---|---|
| `*` | n'importe quelle suite de caractères (même vide) | `*.txt` |
| `?` | exactement un caractère | `photo-?.jpg` |
| `[abc]` | un caractère parmi ceux listés | `f-00[12].pdf` |

```bash
cd ~/atelier
mkdir photos
touch photos/photo-1.jpg photos/photo-2.jpg photos/photo-10.jpg photos/logo.png
ls photos/*.jpg
ls photos/photo-?.jpg
```

```text
photos/photo-1.jpg  photos/photo-10.jpg  photos/photo-2.jpg
photos/photo-1.jpg  photos/photo-2.jpg
```

`photo-10.jpg` n'est pas retenu par `photo-?.jpg`, car `10` compte deux caractères.

## Les accolades

Les accolades `{…}` génèrent plusieurs mots à partir d'un modèle, ce qui évite de répéter un chemin :

```bash
cd ~/atelier
echo rapport-{janvier,fevrier,mars}.txt
mkdir -p projet/{src,docs,tests}
ls projet
```

```text
rapport-janvier.txt rapport-fevrier.txt rapport-mars.txt
docs  src  tests
```

> Avant une suppression avec un joker, remplacez `rm` par `ls` (ou `echo`) : vous verrez exactement quels fichiers seraient touchés. Par exemple `ls photos/*.jpg` avant `rm photos/*.jpg`.

## À retenir

- `mkdir -p` crée une arborescence complète ; `touch` crée un fichier vide.
- `cp` copie (`-r` pour un dossier), `mv` déplace **et** renomme.
- `rm` supprime définitivement ; `rm -r` pour un dossier, `rmdir` pour un dossier vide.
- `*`, `?` et `[…]` sont des jokers développés par le shell ; `{a,b}` génère plusieurs mots.
- Vérifiez avec `ls` avant toute suppression utilisant un joker.

## Exercices

### Exercice 1 — Organiser un projet

Dans `~/atelier`, créez en une seule commande l'arborescence `blog/articles/brouillons` et `blog/images`, puis créez trois fichiers vides `article-1.md`, `article-2.md` et `article-3.md` dans `blog/articles/brouillons`.

```solution-bash
cd ~/atelier
mkdir -p blog/articles/brouillons blog/images
# ou : mkdir -p blog/{articles/brouillons,images}
touch blog/articles/brouillons/article-{1,2,3}.md
ls blog/articles/brouillons
# article-1.md  article-2.md  article-3.md
```

### Exercice 2 — Publier un article

Déplacez `article-1.md` du dossier `brouillons` vers `blog/articles` en le renommant `bienvenue.md`, puis faites-en une copie de sauvegarde `bienvenue.md.bak` dans le même dossier.

```solution-bash
cd ~/atelier/blog/articles
mv brouillons/article-1.md bienvenue.md
cp bienvenue.md bienvenue.md.bak
ls
# bienvenue.md  bienvenue.md.bak  brouillons
```

### Exercice 3 — Nettoyer sans risque

Supprimez tous les fichiers `.jpg` du dossier `~/atelier/photos` en gardant `logo.png`. Vérifiez d'abord la liste des fichiers concernés.

```solution-bash
cd ~/atelier/photos
ls *.jpg
# photo-1.jpg  photo-10.jpg  photo-2.jpg : ce sont bien les fichiers à supprimer
rm *.jpg
ls
# logo.png
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Lire, chercher et enchaîner
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Préparer le dossier d'exercice

Ce module travaille sur un petit **journal d'accès** (*access log*) de site web et sur un fichier de contacts. Copiez ce bloc dans votre terminal : il recrée `~/atelier` et y écrit les deux fichiers. La syntaxe `cat > fichier <<'FIN' … FIN` écrit toutes les lignes situées entre les deux `FIN` dans le fichier ; elle est expliquée à la leçon sur les redirections.

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/journal && cd ~/atelier
cat > journal/acces.log <<'FIN'
2026-11-02 08:01:12 192.0.2.10 GET /index.html 200
2026-11-02 08:01:15 198.51.100.7 GET /contact.html 200
2026-11-02 08:02:01 203.0.113.42 POST /login 401
2026-11-02 08:02:03 203.0.113.42 POST /login 401
2026-11-02 08:02:05 203.0.113.42 POST /login 401
2026-11-02 08:03:44 192.0.2.10 GET /images/logo.png 200
2026-11-02 08:05:09 198.51.100.7 GET /admin 403
2026-11-02 08:06:30 192.0.2.25 GET /index.html 200
2026-11-02 08:07:12 203.0.113.42 POST /login 200
2026-11-02 08:09:55 192.0.2.25 GET /page-inconnue 404
2026-11-02 08:10:02 198.51.100.7 GET /index.html 200
2026-11-02 08:12:40 192.0.2.10 POST /login 401
FIN
cat > contacts.csv <<'FIN'
nom;ville;service
Benali;Paris;Support
Martin;Lyon;Ventes
Rossi;Paris;Technique
Haddad;Marseille;Support
Dubois;Lille;Ventes
FIN
```

Chaque ligne du journal décrit une requête reçue par le serveur : date, heure, adresse IP du visiteur, méthode HTTP, page demandée et **code de réponse** (`200` = succès, `401` = authentification refusée, `403` = accès interdit, `404` = page introuvable). Les adresses `192.0.2.x`, `198.51.100.x` et `203.0.113.x` sont réservées à la documentation : elles n'appartiennent à personne.

## Afficher un fichier : `cat`

`cat` (de *concatenate*) affiche tout le contenu d'un ou plusieurs fichiers :

```bash
cd ~/atelier
cat contacts.csv
```

```text
nom;ville;service
Benali;Paris;Support
Martin;Lyon;Ventes
Rossi;Paris;Technique
Haddad;Marseille;Support
Dubois;Lille;Ventes
```

L'option `-n` numérote les lignes, pratique pour se repérer :

```bash
cd ~/atelier
cat -n contacts.csv
```

```text
     1  nom;ville;service
     2  Benali;Paris;Support
     3  Martin;Lyon;Ventes
     4  Rossi;Paris;Technique
     5  Haddad;Marseille;Support
     6  Dubois;Lille;Ventes
```

`cat` convient aux petits fichiers. Sur un journal de plusieurs milliers de lignes, le texte défilerait trop vite : on utilise alors `head`, `tail` ou `less`.

## Le début et la fin : `head` et `tail`

`head` affiche les 10 premières lignes, `tail` les 10 dernières ; `-n` choisit le nombre de lignes :

```bash
cd ~/atelier
head -n 3 journal/acces.log
```

```text
2026-11-02 08:01:12 192.0.2.10 GET /index.html 200
2026-11-02 08:01:15 198.51.100.7 GET /contact.html 200
2026-11-02 08:02:01 203.0.113.42 POST /login 401
```

```bash
cd ~/atelier
tail -n 2 journal/acces.log
```

```text
2026-11-02 08:10:02 198.51.100.7 GET /index.html 200
2026-11-02 08:12:40 192.0.2.10 POST /login 401
```

Les événements récents se trouvant à la fin d'un journal, `tail` est l'une des commandes les plus utilisées en administration. Avec l'option `-f` (*follow*), il reste ouvert et affiche les nouvelles lignes au fur et à mesure qu'elles sont écrites :

```bash
tail -f /var/log/syslog
```

On l'arrête avec `Ctrl` + `C`. Selon la distribution et la configuration, le journal système peut s'appeler `/var/log/syslog` ou être consultable uniquement avec `journalctl` (module 4). La lecture de certains journaux nécessite des droits d'administration.

## Parcourir un long fichier : `less`

`less fichier` affiche un fichier page par page, sans le charger entièrement :

| Touche | Action |
|---|---|
| `Espace` / `b` | page suivante / précédente |
| flèches | ligne par ligne |
| `/mot` | rechercher « mot » vers le bas ; `n` pour l'occurrence suivante |
| `g` / `G` | début / fin du fichier |
| `q` | quitter |

C'est aussi le programme utilisé par `man` pour afficher les manuels : les mêmes touches y fonctionnent.

## Compter : `wc`

`wc` (*word count*) compte les lignes, les mots et les octets :

```bash
cd ~/atelier
wc journal/acces.log
wc -l journal/acces.log contacts.csv
```

```text
 12  72 611 journal/acces.log
 12 journal/acces.log
  6 contacts.csv
 18 total
```

Le journal compte 12 lignes, 72 mots et 611 octets. Avec plusieurs fichiers, `wc` ajoute un total. `wc -l` (nombre de lignes) est de loin la forme la plus utilisée : combien de requêtes, combien d'erreurs, combien d'utilisateurs…

## Quel type de fichier ? `file`

Sous Linux, l'extension (`.txt`, `.jpg`) n'est qu'une convention. La commande `file` examine le **contenu** pour en déduire le type :

```bash
cd ~/atelier
touch vide.txt
file contacts.csv journal vide.txt /usr/bin/ls
```

```text
contacts.csv: ASCII text
journal:      directory
vide.txt:     empty
/usr/bin/ls:  ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=44900829b39271d878615772bb2a6ffa422f0891, for GNU/Linux 3.2.0, stripped
```

Pour `/usr/bin/ls`, `file` reconnaît un programme compilé (format ELF) ; le détail (architecture, identifiant `BuildID`) varie d'une machine à l'autre.

> En sécurité, ne vous fiez jamais à l'extension : un fichier `facture.pdf` peut très bien être un programme. `file` est un premier réflexe d'analyse.

## Écrire dans un fichier depuis le terminal

L'opérateur `>` envoie la sortie d'une commande dans un fichier **en écrasant** son contenu ; `>>` **ajoute** à la fin :

```bash
cd ~/atelier
echo "Première note" > notes.txt
echo "Deuxième note" >> notes.txt
cat notes.txt
echo "Tout est remplacé" > notes.txt
cat notes.txt
```

```text
Première note
Deuxième note
Tout est remplacé
```

> `>` écrase sans demander de confirmation : une faute de frappe (`>` au lieu de `>>`) peut vider un fichier important.

## Modifier un fichier : `nano`

Pour éditer un fichier, l'éditeur le plus simple est **nano**, installé par défaut sur Ubuntu :

```bash
nano ~/atelier/notes.txt
```

Tapez votre texte, puis :

| Raccourci | Action |
|---|---|
| `Ctrl` + `O` puis `Entrée` | enregistrer (*Write Out*) |
| `Ctrl` + `X` | quitter |
| `Ctrl` + `W` | rechercher |
| `Ctrl` + `K` / `Ctrl` + `U` | couper / coller une ligne |

Les raccourcis sont rappelés en bas de l'écran (`^` signifie `Ctrl`). Les administrateurs utilisent aussi beaucoup **vim**, plus puissant mais déroutant au début : si vous y entrez par erreur, tapez `Échap` puis `:q!` et `Entrée` pour quitter sans enregistrer.

## À retenir

- `cat` affiche un fichier entier (`-n` numérote) ; réservez-le aux petits fichiers.
- `head` et `tail` montrent le début et la fin ; `tail -f` suit un journal en direct.
- `less` parcourt un long fichier (`/` pour chercher, `q` pour quitter).
- `wc -l` compte les lignes ; `file` identifie le type réel d'un fichier.
- `>` écrase, `>>` ajoute ; `nano` permet d'éditer simplement un fichier.

## Exercices

### Exercice 1 — Les dernières requêtes

Affichez les 4 dernières lignes du journal, numérotées de 1 à 4.

```solution-bash
cd ~/atelier
tail -n 4 journal/acces.log | cat -n
# Le | (pipe) envoie la sortie de tail à cat -n : il est présenté à la leçon 3 de ce module.
```

### Exercice 2 — Combien de contacts ?

Le fichier `contacts.csv` commence par une ligne d'en-tête. Combien de contacts contient-il ? Utilisez une commande pour compter les lignes.

```solution-bash
cd ~/atelier
wc -l contacts.csv
# 6 contacts.csv : 6 lignes dont l'en-tête, soit 5 contacts.
```

### Exercice 3 — Un journal de bord

Créez un fichier `bord.txt` contenant trois lignes (« Lundi : installation », « Mardi : configuration », « Mercredi : tests »), en n'utilisant que `echo` et des redirections, puis affichez-le.

```solution-bash
cd ~/atelier
echo "Lundi : installation" > bord.txt
echo "Mardi : configuration" >> bord.txt
echo "Mercredi : tests" >> bord.txt
cat bord.txt
```
"""

M2_L2 = r"""
## Préparer le dossier d'exercice

Cette leçon reprend le journal et les contacts de la leçon précédente, et ajoute quelques fichiers pour les recherches :

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/journal ~/atelier/docs/anciens && cd ~/atelier
cat > journal/acces.log <<'FIN'
2026-11-02 08:01:12 192.0.2.10 GET /index.html 200
2026-11-02 08:01:15 198.51.100.7 GET /contact.html 200
2026-11-02 08:02:01 203.0.113.42 POST /login 401
2026-11-02 08:02:03 203.0.113.42 POST /login 401
2026-11-02 08:02:05 203.0.113.42 POST /login 401
2026-11-02 08:03:44 192.0.2.10 GET /images/logo.png 200
2026-11-02 08:05:09 198.51.100.7 GET /admin 403
2026-11-02 08:06:30 192.0.2.25 GET /index.html 200
2026-11-02 08:07:12 203.0.113.42 POST /login 200
2026-11-02 08:09:55 192.0.2.25 GET /page-inconnue 404
2026-11-02 08:10:02 198.51.100.7 GET /index.html 200
2026-11-02 08:12:40 192.0.2.10 POST /login 401
FIN
cat > contacts.csv <<'FIN'
nom;ville;service
Benali;Paris;Support
Martin;Lyon;Ventes
Rossi;Paris;Technique
Haddad;Marseille;Support
Dubois;Lille;Ventes
FIN
echo "Réunion support : mardi" > docs/reunion.txt
echo "Ancien rapport du service Support" > docs/anciens/rapport-2025.txt
touch docs/vide.txt journal/erreurs.log
```

## Chercher dans le contenu : `grep`

`grep motif fichier` affiche les lignes qui **contiennent** le motif. C'est l'outil de base pour fouiller un journal :

```bash
cd ~/atelier
grep 401 journal/acces.log
```

```text
2026-11-02 08:02:01 203.0.113.42 POST /login 401
2026-11-02 08:02:03 203.0.113.42 POST /login 401
2026-11-02 08:02:05 203.0.113.42 POST /login 401
2026-11-02 08:12:40 192.0.2.10 POST /login 401
```

### Les options essentielles

| Option | Effet |
|---|---|
| `-i` | ignore la casse (majuscules / minuscules) |
| `-v` | inverse : affiche les lignes qui **ne** contiennent **pas** le motif |
| `-c` | compte les lignes trouvées au lieu de les afficher |
| `-n` | affiche le numéro de chaque ligne trouvée |
| `-w` | le motif doit être un mot entier |
| `-r` | cherche dans tous les fichiers d'un dossier, récursivement |
| `-l` | affiche seulement le nom des fichiers qui contiennent le motif |

```bash
cd ~/atelier
grep -c 401 journal/acces.log
grep -n admin journal/acces.log
grep -i paris contacts.csv
```

```text
4
7:2026-11-02 08:05:09 198.51.100.7 GET /admin 403
Benali;Paris;Support
Rossi;Paris;Technique
```

`-v` est précieux pour écarter le « bruit » : ici, toutes les requêtes qui n'ont **pas** réussi (le motif `" 200"` contient une espace, d'où les guillemets) :

```bash
cd ~/atelier
grep -v " 200" journal/acces.log
```

```text
2026-11-02 08:02:01 203.0.113.42 POST /login 401
2026-11-02 08:02:03 203.0.113.42 POST /login 401
2026-11-02 08:02:05 203.0.113.42 POST /login 401
2026-11-02 08:05:09 198.51.100.7 GET /admin 403
2026-11-02 08:09:55 192.0.2.25 GET /page-inconnue 404
2026-11-02 08:12:40 192.0.2.10 POST /login 401
```

`-r` explore un dossier entier ; combiné à `-i` et `-l`, il répond à la question « quels fichiers parlent du support ? » :

```bash
cd ~/atelier
grep -ril support .
```

```text
./contacts.csv
./docs/reunion.txt
./docs/anciens/rapport-2025.txt
```

## Des motifs plus précis : les expressions régulières

Le motif de `grep` est une **expression régulière** (*regular expression*, ou *regex*) : un petit langage pour décrire du texte.

| Symbole | Signification | Exemple |
|---|---|---|
| `^` | début de ligne | `^Rossi` |
| `$` | fin de ligne | `401$` |
| `.` | n'importe quel caractère | `f.l` |
| `[0-9]` | un caractère de l'intervalle | `4[0-9][0-9]$` |
| `a\|b` (avec `-E`) | `a` ou `b` | `-E "403\|404"` |

Le motif `4[0-9][0-9]$` désigne un code d'erreur client (400 à 499) **en fin de ligne** :

```bash
cd ~/atelier
grep "4[0-9][0-9]$" journal/acces.log
```

```text
2026-11-02 08:02:01 203.0.113.42 POST /login 401
2026-11-02 08:02:03 203.0.113.42 POST /login 401
2026-11-02 08:02:05 203.0.113.42 POST /login 401
2026-11-02 08:05:09 198.51.100.7 GET /admin 403
2026-11-02 08:09:55 192.0.2.25 GET /page-inconnue 404
2026-11-02 08:12:40 192.0.2.10 POST /login 401
```

Avec `-E` (*extended*), la barre verticale `|` signifie « ou » :

```bash
cd ~/atelier
grep -E "403|404" journal/acces.log
```

```text
2026-11-02 08:05:09 198.51.100.7 GET /admin 403
2026-11-02 08:09:55 192.0.2.25 GET /page-inconnue 404
```

> Entourez toujours le motif de guillemets dès qu'il contient des caractères spéciaux (`*`, `$`, `|`, espace) : sinon le shell risque de les interpréter avant `grep`.

## Chercher des fichiers : `find`

`grep` cherche **dans** les fichiers ; `find` cherche **des** fichiers, selon leur nom, leur type, leur taille ou leur date. Sa forme générale : `find dossier critères`.

```bash
cd ~/atelier
find . -name "*.log"
```

```text
./journal/acces.log
./journal/erreurs.log
```

| Critère | Signification |
|---|---|
| `-name "motif"` | nom correspondant au motif (`-iname` : sans tenir compte de la casse) |
| `-type f` / `-type d` | fichiers ordinaires / dossiers |
| `-size +10M` | taille supérieure à 10 Mio (`-size -1k` : moins de 1 Kio) |
| `-mtime -7` | modifié il y a moins de 7 jours |
| `-empty` | fichier ou dossier vide |
| `-user sophie` | appartenant à l'utilisateur sophie |

Les critères se cumulent (ils doivent tous être vrais) :

```bash
cd ~/atelier
find . -type d
find . -type f -empty
```

```text
.
./journal
./docs
./docs/anciens
./journal/erreurs.log
./docs/vide.txt
```

> L'ordre des lignes renvoyées par `find` dépend de l'organisation interne du disque : chez vous, il peut être différent. Ajoutez `| sort` pour obtenir un ordre alphabétique.

### Agir sur les fichiers trouvés

L'action `-exec commande {} \;` exécute une commande pour chaque fichier trouvé ; `{}` est remplacé par son chemin. Remplacer `\;` par `+` passe tous les fichiers en une seule fois :

```bash
cd ~/atelier
find . -name "*.txt" -exec wc -l {} + | sort
```

```text
 0 ./docs/vide.txt
 1 ./docs/anciens/rapport-2025.txt
 1 ./docs/reunion.txt
 2 total
```

Il existe aussi l'action `-delete`, qui supprime les fichiers trouvés : lancez toujours la commande **sans** `-delete` d'abord pour vérifier la liste.

### Chercher sur tout le système

En parcourant des dossiers système, `find` rencontre des dossiers interdits et affiche des messages `Permission denied`. On les masque en redirigeant les erreurs vers `/dev/null`, une « poubelle » qui avale tout ce qu'on lui envoie (détails à la leçon suivante) :

```bash
find /etc -name "*.conf" 2>/dev/null | head -n 3
```

Le résultat dépend des logiciels installés sur votre machine.

## À retenir

- `grep motif fichier` affiche les lignes qui contiennent le motif.
- Options clés de `grep` : `-i`, `-v`, `-c`, `-n`, `-r`, `-l`, `-E`.
- Dans une regex : `^` début, `$` fin, `.` un caractère, `[0-9]` un intervalle.
- `find dossier -name … -type … -size … -mtime …` cherche des fichiers ; `-exec` agit sur chacun.
- Vérifiez toujours une recherche avant d'y ajouter `-delete`.

## Exercices

### Exercice 1 — Les échecs de connexion

Combien de tentatives de connexion ont échoué (requêtes `POST /login` avec le code `401`) ? Affichez-les avec leur numéro de ligne.

```solution-bash
cd ~/atelier
grep -n "POST /login 401" journal/acces.log
grep -c "POST /login 401" journal/acces.log
# 4 : trois depuis 203.0.113.42 et une depuis 192.0.2.10.
```

### Exercice 2 — Le service Ventes

Affichez les contacts du service Ventes, puis ceux qui ne sont **pas** à Paris (sans l'en-tête).

```solution-bash
cd ~/atelier
grep ";Ventes$" contacts.csv
# Martin;Lyon;Ventes et Dubois;Lille;Ventes
grep -v ";Paris;" contacts.csv | grep -v "^nom;"
# Martin, Haddad, Dubois
```

### Exercice 3 — Retrouver des fichiers

Trouvez dans `~/atelier` tous les fichiers dont le nom contient « rapport » quelle que soit la casse, puis tous les fichiers vides.

```solution-bash
cd ~/atelier
find . -iname "*rapport*"
# ./docs/anciens/rapport-2025.txt
find . -type f -empty
# ./docs/vide.txt et ./journal/erreurs.log (ordre variable)
```
"""

M2_L3 = r"""
## Préparer le dossier d'exercice

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/journal && cd ~/atelier
cat > journal/acces.log <<'FIN'
2026-11-02 08:01:12 192.0.2.10 GET /index.html 200
2026-11-02 08:01:15 198.51.100.7 GET /contact.html 200
2026-11-02 08:02:01 203.0.113.42 POST /login 401
2026-11-02 08:02:03 203.0.113.42 POST /login 401
2026-11-02 08:02:05 203.0.113.42 POST /login 401
2026-11-02 08:03:44 192.0.2.10 GET /images/logo.png 200
2026-11-02 08:05:09 198.51.100.7 GET /admin 403
2026-11-02 08:06:30 192.0.2.25 GET /index.html 200
2026-11-02 08:07:12 203.0.113.42 POST /login 200
2026-11-02 08:09:55 192.0.2.25 GET /page-inconnue 404
2026-11-02 08:10:02 198.51.100.7 GET /index.html 200
2026-11-02 08:12:40 192.0.2.10 POST /login 401
FIN
cat > contacts.csv <<'FIN'
nom;ville;service
Benali;Paris;Support
Martin;Lyon;Ventes
Rossi;Paris;Technique
Haddad;Marseille;Support
Dubois;Lille;Ventes
FIN
```

## Les trois flux d'une commande

Chaque commande dispose de trois canaux, appelés **flux** (*streams*), identifiés par un numéro :

| Numéro | Nom | Rôle | Par défaut |
|---|---|---|---|
| 0 | entrée standard (*stdin*) | ce que la commande lit | le clavier |
| 1 | sortie standard (*stdout*) | les résultats | l'écran |
| 2 | sortie d'erreur (*stderr*) | les messages d'erreur | l'écran |

Les résultats et les erreurs s'affichent tous deux à l'écran, mais ce sont deux flux distincts : on peut les rediriger séparément.

## Rediriger les sorties

| Écriture | Effet |
|---|---|
| `> fichier` | stdout vers le fichier (écrase) |
| `>> fichier` | stdout ajoutée à la fin du fichier |
| `2> fichier` | stderr vers le fichier |
| `2>/dev/null` | stderr jetée |
| `> fichier 2>&1` | stdout **et** stderr dans le même fichier |
| `< fichier` | le fichier devient l'entrée standard |

Démonstration avec un fichier qui existe et un autre qui n'existe pas :

```bash
cd ~/atelier
ls contacts.csv absent.txt
```

```text
ls: cannot access 'absent.txt': No such file or directory
contacts.csv
```

```bash
cd ~/atelier
ls contacts.csv absent.txt > resultat.txt 2> erreurs.txt
cat resultat.txt
cat erreurs.txt
```

```text
contacts.csv
ls: cannot access 'absent.txt': No such file or directory
```

Le résultat et l'erreur ont été séparés. Pour tout garder dans un seul fichier, on écrit `2>&1` (« envoie le flux 2 là où va le flux 1 ») **après** la redirection de la sortie :

```bash
cd ~/atelier
ls contacts.csv absent.txt > tout.txt 2>&1
wc -l tout.txt
```

```text
2 tout.txt
```

`/dev/null` est un fichier spécial qui fait disparaître tout ce qu'on y écrit. `2>/dev/null` est très courant pour masquer des erreurs attendues, comme les `Permission denied` d'un `find` sur tout le système.

## L'entrée standard et les « here documents »

`<` fournit un fichier comme entrée. `wc -l < fichier` affiche le nombre seul, sans le nom du fichier :

```bash
cd ~/atelier
wc -l < contacts.csv
```

```text
6
```

La syntaxe utilisée pour préparer l'atelier, `cat > fichier <<'FIN'`, est un **here document** : les lignes jusqu'au mot `FIN` deviennent l'entrée standard de `cat`, dont la sortie est redirigée vers le fichier. Les apostrophes autour de `FIN` empêchent le shell d'interpréter les caractères spéciaux du texte.

## Enchaîner les commandes : le pipe `|`

Le **pipe** (tube) `|` branche la sortie standard d'une commande sur l'entrée standard de la suivante. On construit ainsi des traitements puissants à partir de petites commandes spécialisées, sans fichier intermédiaire :

```bash
cd ~/atelier
grep 401 journal/acces.log | wc -l
```

```text
4
```

## La boîte à outils du texte

| Commande | Rôle |
|---|---|
| `sort` | trie les lignes (`-n` numérique, `-r` inverse, `-t` séparateur, `-k` colonne) |
| `uniq` | supprime les doublons **consécutifs** (`-c` : les compte) |
| `cut` | extrait des colonnes (`-d` séparateur, `-f` numéros de champs) |
| `tr` | remplace ou supprime des caractères |
| `head` / `tail` | gardent le début / la fin |
| `tee` | écrit dans un fichier **et** transmet à la suite du pipe |

`cut` extrait la 2ᵉ colonne du CSV (séparateur `;`), `tail -n +2` saute l'en-tête (il affiche à partir de la ligne 2), et `sort` trie :

```bash
cd ~/atelier
cut -d ";" -f 2 contacts.csv | tail -n +2 | sort
```

```text
Lille
Lyon
Marseille
Paris
Paris
```

`uniq` ne supprime que les doublons **qui se suivent** : il faut donc trier avant. Avec `-c`, il compte les occurrences :

```bash
cd ~/atelier
cut -d ";" -f 2 contacts.csv | tail -n +2 | sort | uniq -c
```

```text
      1 Lille
      1 Lyon
      1 Marseille
      2 Paris
```

`tr` transforme les caractères un par un, par exemple pour passer en majuscules :

```bash
cd ~/atelier
head -n 2 contacts.csv | tr "a-z" "A-Z"
```

```text
NOM;VILLE;SERVICE
BENALI;PARIS;SUPPORT
```

## Un vrai cas d'analyse : qui interroge le serveur ?

Question d'un responsable sécurité : « quelles adresses IP ont envoyé le plus de requêtes ? ». Construisons la réponse étape par étape, en ajoutant une commande à la fois.

1. Extraire l'adresse IP, 3ᵉ champ séparé par des espaces :

```bash
cd ~/atelier
cut -d " " -f 3 journal/acces.log | head -n 4
```

```text
192.0.2.10
198.51.100.7
203.0.113.42
203.0.113.42
```

2. Trier, compter les doublons, puis trier les compteurs du plus grand au plus petit (`sort -nr`) :

```bash
cd ~/atelier
cut -d " " -f 3 journal/acces.log | sort | uniq -c | sort -nr
```

```text
      4 203.0.113.42
      3 198.51.100.7
      3 192.0.2.10
      2 192.0.2.25
```

Même démarche pour repérer une attaque par force brute (*brute force*, essais répétés de mots de passe) : on ne garde que les connexions refusées.

```bash
cd ~/atelier
grep "POST /login 401" journal/acces.log | cut -d " " -f 3 | sort | uniq -c | sort -nr
```

```text
      3 203.0.113.42
      1 192.0.2.10
```

L'adresse `203.0.113.42` a échoué trois fois de suite… puis a réussi à 08:07:12 (ligne `POST /login 200`). Dans un vrai journal, c'est exactement le type de séquence qui doit déclencher une enquête.

`tee` permet d'enregistrer un résultat tout en l'affichant :

```bash
cd ~/atelier
grep -c " 404$" journal/acces.log | tee nb-404.txt
cat nb-404.txt
```

```text
1
1
```

> Construisez un pipeline **progressivement** : exécutez la première commande, regardez le résultat, ajoutez la suivante. C'est la façon la plus sûre de trouver où un traitement se trompe.

## Enchaîner selon le succès : `&&`, `||` et `;`

| Opérateur | La seconde commande s'exécute… |
|---|---|
| `a ; b` | toujours |
| `a && b` | seulement si `a` a réussi |
| `a \|\| b` | seulement si `a` a échoué |

```bash
cd ~/atelier
mkdir rapports && echo "Dossier créé"
mkdir rapports && echo "Dossier créé"
grep -q 500 journal/acces.log || echo "Aucune erreur serveur (500)"
```

```text
Dossier créé
mkdir: cannot create directory ‘rapports’: File exists
Aucune erreur serveur (500)
```

Le second `mkdir` échoue (le dossier existe déjà), donc `echo` ne s'exécute pas. L'option `-q` (*quiet*) de `grep` n'affiche rien : seul compte le succès ou l'échec de la recherche.

## À retenir

- Trois flux : stdin (0), stdout (1), stderr (2).
- `>` écrase, `>>` ajoute, `2>` redirige les erreurs, `2>&1` regroupe les deux sorties, `2>/dev/null` masque les erreurs.
- `|` envoie la sortie d'une commande vers l'entrée de la suivante.
- `sort | uniq -c | sort -nr` est le pipeline classique pour compter et classer.
- `&&` enchaîne en cas de succès, `||` en cas d'échec.

## Exercices

### Exercice 1 — Les pages les plus demandées

Affichez les pages demandées (5ᵉ champ du journal) avec leur nombre de requêtes, de la plus demandée à la moins demandée.

```solution-bash
cd ~/atelier
cut -d " " -f 5 journal/acces.log | sort | uniq -c | sort -nr
# /login arrive en tête avec 5 requêtes, puis /index.html avec 3.
```

### Exercice 2 — Répartition par code de réponse

Comptez les requêtes par code de réponse (dernier champ, le 6ᵉ) et enregistrez le résultat dans `codes.txt` tout en l'affichant.

```solution-bash
cd ~/atelier
cut -d " " -f 6 journal/acces.log | sort | uniq -c | tee codes.txt
# 6 requêtes en 200, 4 en 401, 1 en 403, 1 en 404.
```

### Exercice 3 — Les services de l'entreprise

À partir de `contacts.csv`, affichez la liste des services sans doublon, en majuscules, sans l'en-tête.

```solution-bash
cd ~/atelier
tail -n +2 contacts.csv | cut -d ";" -f 3 | sort -u | tr "a-z" "A-Z"
# SUPPORT, TECHNIQUE, VENTES (sort -u trie et supprime les doublons en une seule commande)
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Qu'est-ce que Linux, au sens strict ?", None,
     ["Une distribution complète avec interface graphique", "Un noyau de système d'exploitation",
      "Un langage de script", "Un logiciel de virtualisation"], [1],
     "Linux désigne le noyau, qui gère le matériel. Une distribution (Ubuntu, Debian, Fedora…) ajoute autour de lui les outils, le gestionnaire de paquets et souvent une interface graphique."),
    ("single", "Que signifie le symbole # à la fin de l'invite root@serveur:~# ?", None,
     ["Une erreur dans la commande précédente", "Un commentaire", "Le shell est celui de l'administrateur root",
      "Le dossier courant est la racine"], [2],
     "Par convention, l'invite se termine par $ pour un utilisateur ordinaire et par # pour root, l'administrateur. C'est un signal pour redoubler de prudence."),
    ("multiple", "Quels moyens permettent d'obtenir de l'aide sur une commande ?", None,
     ["commande --help", "man commande", "help --commande", "type commande"], [0, 1, 3],
     "--help affiche un résumé des options, man ouvre le manuel complet et type indique la nature de la commande (intégrée au shell ou programme). help --commande n'est pas une syntaxe valide."),
    ("single", "Vous êtes dans /home/sophie/atelier/projets. Où vous mène cd ../documents ?", None,
     ['/home/sophie/documents', '/documents', '/home/sophie/atelier/projets/documents', '/home/sophie/atelier/documents'], [3],
     ".. désigne le dossier parent, /home/sophie/atelier ; on y entre ensuite dans documents."),
    ("single", "Lequel de ces chemins est absolu ?", None,
     ["../photos", "photos/plage.jpg", "/var/log", "./script.sh"], [2],
     "Un chemin absolu commence par la racine /. Les autres partent du dossier courant et dépendent donc de l'endroit où vous vous trouvez."),
    ("single", "Quelle option de ls affiche les fichiers cachés ?", None,
     ["-l", "-h", "-R", "-a"], [3],
     "-a (all) affiche aussi les fichiers dont le nom commence par un point. -l donne le format long, -h des tailles lisibles, -R parcourt les sous-dossiers."),
    ("true_false", "La commande rm place les fichiers supprimés dans une corbeille d'où l'on peut les restaurer.", None,
     ["Vrai", "Faux"], [1],
     "Dans le terminal, rm supprime définitivement : il n'y a pas de corbeille. D'où l'importance de vérifier avec ls avant de supprimer, surtout avec des jokers."),
    ("single", "Que fait mv rapport.txt bilan.txt dans un dossier où bilan.txt n'existe pas ?", None,
     ['Renomme rapport.txt en bilan.txt', 'Copie rapport.txt sous le nom bilan.txt', "Provoque une erreur car bilan.txt n'existe pas", 'Crée un dossier bilan.txt'], [0],
     "mv déplace et renomme. Ici, source et destination sont dans le même dossier : le fichier est simplement renommé, sans copie."),
    ("single", "Dans un dossier contenant photo-1.jpg, photo-2.jpg et photo-10.jpg, que liste ls photo-?.jpg ?", None,
     ["Les trois fichiers", "photo-1.jpg et photo-2.jpg", "photo-10.jpg seulement", "Aucun fichier"], [1],
     "? remplace exactement un caractère. Dans photo-10.jpg, la partie variable compte deux caractères (10), il n'est donc pas retenu."),
    ("multiple", "Quelles commandes peuvent créer un dossier avec ses sous-dossiers manquants en une fois ?", None,
     ["mkdir -p a/b/c", "mkdir a/b/c", "mkdir -p projet/{src,docs}", "touch -p a/b/c"], [0, 2],
     "L'option -p crée les dossiers intermédiaires manquants ; les accolades génèrent plusieurs chemins. Sans -p, mkdir échoue si a et a/b n'existent pas ; touch crée des fichiers, pas des dossiers."),
]

QUIZ_M2 = [
    ("single", "Quelle commande affiche les 20 dernières lignes d'un journal ?", None,
     ['head -n 20 journal.log', 'less -20 journal.log', 'cat -n 20 journal.log', 'tail -n 20 journal.log'], [3],
     "tail affiche la fin d'un fichier et -n choisit le nombre de lignes. head affiche le début ; cat -n numérote toutes les lignes."),
    ("single", "Quelle est la différence entre > et >> ?", None,
     ["Aucune", "> ajoute à la fin, >> écrase", "> écrase le fichier, >> ajoute à la fin",
      ">> redirige les erreurs"], [2],
     "> remplace tout le contenu du fichier par la sortie de la commande ; >> l'ajoute à la fin. Les erreurs se redirigent avec 2>."),
    ("single", "Que fait grep -v \" 200\" acces.log ?", None,
     ["Affiche les lignes contenant « 200 »", "Compte les lignes contenant « 200 »",
      "Affiche les lignes ne contenant pas « 200 »", "Affiche la version de grep"], [2],
     "-v inverse la sélection : seules les lignes qui ne contiennent pas le motif sont affichées. Pour compter, on utilise -c."),
    ("single", "Que désigne l'expression régulière ^root ?", None,
     ["Les lignes qui se terminent par root", "Les lignes qui commencent par root",
      "Les lignes qui ne contiennent pas root", "Le mot root n'importe où"], [1],
     "^ ancre le motif au début de la ligne ; $ l'ancrerait à la fin. ^root trouve donc la ligne de root dans /etc/passwd sans attraper les autres lignes qui contiennent ce mot."),
    ("multiple", "Quelles commandes trouvent les fichiers .log du dossier courant et de ses sous-dossiers ?", None,
     ["find . -name \"*.log\"", "find . -type f -name \"*.log\"", "grep -r .log", "find . -type d -name \"*.log\""], [0, 1],
     "find . -name cherche par nom ; -type f restreint aux fichiers ordinaires. grep -r cherche dans le contenu, pas les noms ; -type d ne garderait que des dossiers."),
    ("single", "À quoi sert 2>/dev/null à la fin d'une commande ?", None,
     ["À jeter la sortie d'erreur", "À jeter tous les résultats", "À enregistrer les erreurs dans un fichier null",
      "À exécuter la commande deux fois"], [0],
     "2 désigne le flux d'erreur et /dev/null fait disparaître ce qu'on y écrit : les messages d'erreur sont masqués, les résultats (flux 1) restent affichés."),
    ("single", "Pourquoi faut-il trier avant d'utiliser uniq -c ?", None,
     ['uniq ne regroupe que les lignes identiques consécutives', 'uniq ne fonctionne que sur des nombres', 'sort supprime les lignes vides', "Ce n'est pas nécessaire"], [0],
     "uniq compare chaque ligne à la précédente. Sans tri, deux occurrences séparées par une autre ligne seraient comptées séparément."),
    ("single", "Que produit ce pipeline sur le journal de la leçon ?", "cut -d \" \" -f 3 acces.log | sort | uniq -c | sort -nr | head -n 1",
     ['La première ligne du journal', "L'adresse IP la moins fréquente", "Le nombre total d'adresses IP", "L'adresse IP la plus fréquente avec son nombre de requêtes"], [3],
     "cut extrait l'IP, sort | uniq -c compte chaque adresse, sort -nr classe du plus grand compteur au plus petit et head -n 1 garde la première : 4 requêtes pour 203.0.113.42."),
    ("true_false", "Dans « mkdir rapports && echo OK », echo s'exécute même si mkdir échoue.", None,
     ["Vrai", "Faux"], [1],
     "&& n'exécute la seconde commande qu'en cas de succès de la première. Pour exécuter une commande en cas d'échec, on utilise || ; le ; exécute dans tous les cas."),
    ("single", "Quelle écriture envoie la sortie standard et les erreurs dans le même fichier ?", None,
     ["commande 2>&1 > tout.txt", "commande > tout.txt 2>&1", "commande | tout.txt", "commande 2> tout.txt"], [1],
     "Les redirections s'appliquent de gauche à droite : > tout.txt oriente d'abord la sortie vers le fichier, puis 2>&1 envoie les erreurs au même endroit. Dans l'autre ordre, les erreurs resteraient à l'écran."),
]

MODULES = [
    {
        "position": 1,
        "title": "Premiers pas dans le terminal",
        "description": "Découvrir Linux et le shell, se repérer dans l'arborescence, gérer fichiers et dossiers.",
        "status": "published",
        "lessons": [
            ("decouvrir-linux-terminal", "Découvrir Linux et le terminal",
             "Noyau, distributions, shell, structure d'une commande et premiers réflexes d'aide.", M1_L1, 30),
            ("arborescence-navigation", "Se repérer dans l'arborescence",
             "La racine /, les dossiers système, pwd, cd, chemins absolus et relatifs, ls.", M1_L2, 30),
            ("gerer-fichiers-dossiers", "Créer, copier, déplacer et supprimer",
             "mkdir, touch, cp, mv, rm, rmdir, jokers et accolades.", M1_L3, 35),
        ],
        "quiz": ("Quiz — Premiers pas dans le terminal", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Lire, chercher et enchaîner",
        "description": "Lire des fichiers et des journaux, chercher avec grep et find, combiner les commandes.",
        "status": "published",
        "lessons": [
            ("lire-ecrire-fichiers", "Lire et écrire dans des fichiers",
             "cat, head, tail, less, wc, file, redirections simples et éditeur nano.", M2_L1, 30),
            ("rechercher-grep-find", "Rechercher avec grep et find",
             "Filtrer des lignes, expressions régulières, retrouver des fichiers et agir dessus.", M2_L2, 35),
            ("redirections-pipes", "Redirections et pipes",
             "stdin, stdout, stderr, |, sort, uniq, cut, tr, tee et analyse d'un journal.", M2_L3, 35),
        ],
        "quiz": ("Quiz — Lire, chercher et enchaîner", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Utilisateurs, groupes et droits",
        "description": "Comprendre les comptes et sudo, lire et modifier les permissions, appliquer le moindre privilège.",
        "status": "published",
        "lessons": [
            ("utilisateurs-groupes-sudo", "Utilisateurs, groupes et sudo",
             "root, /etc/passwd, /etc/group, sudo et la gestion des comptes.", _m35.M3_L1, 30),
            ("permissions-rwx", "Les permissions rwx",
             "Lire ls -l, chmod symbolique et octal, droits des dossiers, umask.", _m35.M3_L2, 35),
            ("proprietaires-droits-speciaux", "Propriétaires, droits spéciaux et bonnes pratiques",
             "chown, chgrp, setuid, setgid, sticky bit et audit des droits.", _m35.M3_L3, 30),
        ],
        "quiz": ("Quiz — Utilisateurs, groupes et droits", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Processus, paquets et système",
        "description": "Surveiller les processus, installer des logiciels, gérer les services, le disque et le réseau.",
        "status": "published",
        "lessons": [
            ("processus-signaux", "Processus et signaux",
             "ps, top, tâches de fond, jobs, kill et les principaux signaux.", _m35.M4_L1, 30),
            ("paquets-services-journaux", "Paquets, services et journaux",
             "apt, systemctl, journalctl et planification avec cron.", _m35.M4_L2, 30),
            ("disque-archives-reseau", "Disque, archives et réseau",
             "df, du, tar, puis ip, ping, ss, ssh et pare-feu ufw.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Processus, paquets et système", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Scripts Bash",
        "description": "Automatiser avec des scripts : variables, arguments, conditions, boucles, fonctions et mini-projet.",
        "status": "published",
        "lessons": [
            ("premiers-scripts-bash", "Premiers scripts Bash",
             "Shebang, exécution, variables, guillemets, arguments, read et codes de retour.", _m35.M5_L1, 35),
            ("conditions-boucles-fonctions", "Conditions, boucles et fonctions",
             "if, tests, case, for, while read, fonctions et mode strict.", _m35.M5_L2, 40),
            ("mini-projet-boite-a-outils", "Mini-projet : une boîte à outils d'administration",
             "Analyse de journal, sauvegarde avec rotation et audit des droits en Bash.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Scripts Bash", _m35.QUIZ_M5),
    },
]
