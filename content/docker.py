"""Contenu de la formation « Docker » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content docker`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Fil rouge : une petite API « notes » écrite en Go (fournie, aucune connaissance de Go requise),
conteneurisée pas à pas, puis complétée par un service « tableau » orchestré avec Docker Compose.
Toutes les ressources créées portent le préfixe smkcours- pour être retrouvées et supprimées facilement.

Les sorties ```text ont été obtenues en exécutant réellement les commandes (Docker Engine 29.9,
Docker Compose v5.6). Les identifiants, dates, durées et tailles varient d'une machine à l'autre.

Markdown : ```bash pour les commandes, ```text pour les sorties, ```dockerfile et ```yaml pour les
fichiers, ```solution-<langage> pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("docker_m3_m5", _Path(__file__).with_name("docker_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "docker",
    "title": "Docker",
    "subtitle": "Conteneuriser vos applications.",
    "description": (
        "Apprenez à empaqueter une application et tout ce dont elle a besoin dans une image Docker, "
        "puis à l'exécuter de façon identique sur n'importe quelle machine. Vous lancerez vos premiers "
        "conteneurs, écrirez des Dockerfile de plus en plus soignés (cache, multi-étapes, utilisateur "
        "non root), gérerez réseaux, volumes et configuration, puis orchestrerez plusieurs services "
        "avec Docker Compose. Un fil rouge unique, une petite API de notes, vous accompagne jusqu'au "
        "mini-projet final ; chaque leçon propose des exercices corrigés et chaque module un quiz noté sur 20."
    ),
    "category": "Cloud et DevOps",
    "category_slug": "cloud-devops",
    "topic": "Docker",
    "cover_label": "Dk",
    "level": "intermediaire",
    "duration_minutes": 420,
    "objectives": [
        "Comprendre images et conteneurs",
        "Écrire un Dockerfile",
        "Orchestrer avec Docker Compose",
    ],
    "prerequisites": [
        "Bases de la ligne de commande",
    ],
    "status": "published",
    "is_premium": False,
    "position": 42,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir Docker
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Le problème : « ça marche sur ma machine »

Une application ne vit jamais seule. Elle a besoin d'un interpréteur ou d'un environnement d'exécution (Python, Node.js, Java…), de bibliothèques dans des versions précises, de fichiers de configuration, parfois d'outils système. Sur le poste du développeur, tout est installé ; sur le serveur de production, une version diffère, une bibliothèque manque… et l'application plante.

**Docker** répond à ce problème en empaquetant l'application **avec tout ce dont elle a besoin** dans un format standard, l'**image**, que l'on exécute ensuite de la même façon partout : sur votre ordinateur, sur celui d'un collègue, sur un serveur ou dans le cloud.

## Qu'est-ce qu'un conteneur ?

Un **conteneur** (*container*) est un processus ordinaire du système, mais **isolé** :

- il voit son propre système de fichiers (celui de l'image), et non celui de la machine ;
- il a ses propres processus, son propre nom d'hôte et sa propre interface réseau ;
- ses ressources (mémoire, processeur) peuvent être limitées.

Sous Linux, cette isolation repose sur deux mécanismes du noyau : les **namespaces** (ce que le processus peut *voir*) et les **cgroups** (ce qu'il peut *consommer*). Docker ne réinvente pas ces mécanismes : il les rend simples à utiliser.

> Point essentiel : tous les conteneurs d'une machine **partagent le noyau** de cette machine. Un conteneur n'embarque pas de système d'exploitation complet, seulement les fichiers dont l'application a besoin.

## Conteneur ou machine virtuelle ?

Une **machine virtuelle** (VM) émule un ordinateur complet, avec son propre noyau. Un conteneur, lui, n'est qu'un processus isolé.

| | Machine virtuelle | Conteneur |
|---|---|---|
| Ce qui est isolé | un ordinateur entier (noyau compris) | un ou quelques processus |
| Démarrage | de l'ordre de la minute | de l'ordre de la seconde, souvent moins |
| Taille typique | plusieurs gigaoctets | de quelques mégaoctets à quelques centaines |
| Système invité | n'importe lequel | utilise le noyau de l'hôte |
| Isolation | très forte | forte, mais noyau partagé |

Les deux approches se complètent : dans le cloud, vos conteneurs tournent très souvent… dans des machines virtuelles.

## Image et conteneur : la recette et le plat

Ces deux mots reviennent sans cesse ; ne les confondez pas.

- Une **image** est un modèle **en lecture seule** : un système de fichiers (l'application, ses bibliothèques, ses outils) accompagné de métadonnées (commande à lancer, variables d'environnement, port utilisé…). Elle est construite une fois, puis partagée.
- Un **conteneur** est une **instance en cours d'exécution** (ou arrêtée) d'une image. Docker ajoute au-dessus de l'image une fine couche **inscriptible** propre à ce conteneur.

À partir d'une seule image, vous pouvez lancer autant de conteneurs que vous le souhaitez, exactement comme on cuisine plusieurs plats à partir d'une même recette. Si vous connaissez la programmation objet : l'image est la classe, le conteneur est l'objet.

## L'architecture de Docker

Quand vous tapez une commande `docker`, plusieurs composants travaillent ensemble :

```text
  vous ──► client « docker » ──(API)──► démon « dockerd » ──► containerd / runc ──► conteneurs
                                              │
                                              └──► registre (Docker Hub…) : télécharger / publier des images
```

| Composant | Rôle |
|---|---|
| **Client** `docker` | l'outil en ligne de commande que vous utilisez ; il envoie vos demandes au démon |
| **Démon** `dockerd` | le service qui construit les images, gère les conteneurs, réseaux et volumes |
| **containerd** et **runc** | les briques de bas niveau qui créent réellement les processus isolés |
| **Registre** | un serveur qui stocke des images : Docker Hub (le registre public par défaut), GitHub Container Registry, les registres des fournisseurs cloud ou un registre privé |

Le client et le démon peuvent même se trouver sur des machines différentes : le client ne fait que transmettre vos ordres.

## Installer Docker

- **Windows et macOS** : installez **Docker Desktop**. Comme les conteneurs Linux ont besoin d'un noyau Linux, Docker Desktop fait tourner une petite machine virtuelle Linux de façon transparente (sous Windows, elle s'appuie sur WSL 2). Docker Desktop existe aussi pour Linux.
- **Linux (serveur ou poste)** : installez **Docker Engine** depuis le dépôt officiel de Docker, en suivant la documentation de votre distribution.

> Les conditions d'utilisation de Docker Desktop diffèrent selon la taille de l'organisation (usage gratuit pour les particuliers et l'enseignement, abonnement exigé pour certaines entreprises). Vérifiez-les sur le site de Docker avant un usage professionnel : elles peuvent évoluer.

Sous Linux, une remarque de sécurité importante : ajouter un utilisateur au groupe `docker` lui permet d'utiliser Docker sans `sudo`, mais lui donne **en pratique les droits de l'administrateur** sur la machine. Réservez ce groupe aux personnes de confiance.

## Vérifier l'installation

La commande `docker version` interroge à la fois le client et le démon :

```bash
docker version
```

```text
Client: Docker Engine - Community
 Version:           29.9.2
 API version:       1.56
 Go version:        go1.26.10
 Git commit:        a82e528
 Built:             Tue Oct 20 18:44:40 2026
 OS/Arch:           linux/amd64
 Context:           default

Server: Docker Engine - Community
 Engine:
  Version:          29.9.2
  API version:      1.56 (minimum version 1.40)
  Go version:       go1.26.10
  Git commit:       0367cbe
  Built:            Tue Oct 20 18:44:40 2026
  OS/Arch:          linux/amd64
  Experimental:     false
 containerd:
  Version:          v2.4.2
  GitCommit:        b7a25261e029d68978bbf290df0a62fc819b3c51
 runc:
  Version:          1.5.2
  GitCommit:        v1.5.2-0-g29dd3dc2
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0
```

Les numéros de version seront différents chez vous ; l'important est de voir **deux parties**, `Client` et `Server`. Si la partie `Server` affiche une erreur du type *Cannot connect to the Docker daemon*, le démon n'est pas démarré (lancez Docker Desktop, ou démarrez le service sous Linux).

Vous retrouverez ainsi les composants présentés plus haut : le client, le moteur (*Engine*), containerd et runc. `docker info` donne un état plus complet (nombre de conteneurs et d'images, pilote de stockage…).

## Votre premier conteneur

L'image officielle `hello-world` existe précisément pour tester une installation :

```bash
docker run hello-world
```

Lors du premier lancement, Docker indique qu'il ne trouve pas l'image localement (`Unable to find image 'hello-world:latest' locally`), la télécharge depuis Docker Hub, crée un conteneur, l'exécute : le programme affiche un message commençant par **Hello from Docker!** qui résume justement les étapes que vous venez de lire, puis le conteneur s'arrête. Lancée une seconde fois, la commande ne télécharge plus rien : l'image est désormais en cache sur votre machine.

## Le vocabulaire de la formation

| Terme | Signification |
|---|---|
| image | modèle en lecture seule, construit puis partagé |
| conteneur | instance d'une image, avec sa couche inscriptible |
| Dockerfile | fichier texte décrivant comment construire une image (module 2) |
| registre | serveur qui stocke et distribue des images |
| volume | espace de stockage qui survit aux conteneurs (module 3) |
| Compose | outil qui décrit et lance plusieurs conteneurs ensemble (module 5) |

Tout au long de la formation, les images, conteneurs, volumes et réseaux que vous créerez porteront le préfixe **`smkcours-`** : vous les reconnaîtrez du premier coup d'œil et pourrez les supprimer sans toucher au reste.

## À retenir

- Un **conteneur** est un processus isolé qui partage le noyau de la machine hôte ; il est bien plus léger qu'une machine virtuelle.
- Une **image** est un modèle en lecture seule ; un **conteneur** en est une instance, avec une couche inscriptible.
- Le **client** `docker` envoie vos ordres au **démon** `dockerd`, qui télécharge les images depuis un **registre**.
- Docker Desktop (Windows, macOS) exécute les conteneurs Linux dans une petite VM ; sous Linux, Docker Engine suffit.
- `docker version` doit afficher une partie Client **et** une partie Server.

## Exercices

### Exercice 1 — Image ou conteneur ?

Pour chaque phrase, dites s'il s'agit d'une image ou d'un conteneur : (a) « Il est en cours d'exécution depuis 3 heures » ; (b) « On l'a téléchargé depuis Docker Hub » ; (c) « On en a lancé cinq exemplaires » ; (d) « Il a écrit un fichier de log dans sa couche inscriptible ».

```solution-text
(a) Conteneur : seule une instance s'exécute ; une image ne « tourne » jamais.
(b) Image : les registres stockent et distribuent des images.
(c) Image : on lance cinq conteneurs à partir de la même image.
(d) Conteneur : la couche inscriptible appartient à chaque conteneur, l'image reste en lecture seule.
```

### Exercice 2 — Conteneur ou VM ?

Une équipe veut (a) exécuter dix petites API web sur un même serveur Linux et (b) faire tourner un logiciel qui n'existe que pour Windows sur ce même serveur Linux. Quelle technologie conseillez-vous pour chaque besoin, et pourquoi ?

```solution-text
(a) Des conteneurs : les dix API partagent le noyau Linux du serveur, démarrent vite et consomment peu.
(b) Une machine virtuelle : un conteneur utilise le noyau de l'hôte, il ne peut donc pas exécuter un
    logiciel qui exige un noyau Windows sur un hôte Linux. Une VM embarque son propre système.
```

### Exercice 3 — Diagnostic

Un collègue lance `docker version` : la partie `Client` s'affiche, puis un message *Cannot connect to the Docker daemon*. Que se passe-t-il ?

```solution-text
Le client est installé, mais il ne parvient pas à joindre le démon dockerd : celui-ci n'est pas démarré
(Docker Desktop fermé, service arrêté sous Linux) ou l'utilisateur n'a pas le droit d'accéder à son socket.
Il faut démarrer Docker Desktop ou le service Docker, puis relancer la commande.
```
"""

M1_L2 = r"""
## Anatomie de `docker run`

`docker run` est la commande centrale de Docker : elle **crée** un conteneur à partir d'une image, puis le **démarre**. Sa forme générale est :

```bash
docker run [options] image [commande] [arguments]
```

- `image` : l'image à utiliser, par exemple `ubuntu:24.04` ou `nginx` ;
- `commande` (facultative) : remplace la commande prévue par l'image ;
- `options` : placées **avant** le nom de l'image ; tout ce qui suit l'image est transmis au conteneur.

Si l'image n'est pas présente localement, Docker la télécharge d'abord automatiquement.

## Une commande ponctuelle

```bash
docker run --rm ubuntu:24.04 echo "Bonjour depuis Ubuntu"
```

Docker crée un conteneur à partir de l'image Ubuntu 24.04, y exécute `echo`, qui affiche `Bonjour depuis Ubuntu`, puis le conteneur s'arrête, car **un conteneur vit aussi longtemps que son processus principal**. L'option `--rm` le supprime automatiquement à l'arrêt : sans elle, les conteneurs arrêtés s'accumulent.

Essayez une autre commande, par exemple `cat /etc/os-release` : vous lirez les informations d'Ubuntu, quel que soit le système de votre machine. Le conteneur voit le système de fichiers **de l'image**, pas le vôtre.

## Un shell interactif : `-it`

Pour « entrer » dans un conteneur et y taper des commandes, combinez deux options :

- `-i` (*interactive*) garde l'entrée standard ouverte ;
- `-t` (*tty*) alloue un pseudo-terminal, pour un affichage correct.

```bash
docker run -it --rm ubuntu:24.04 bash
```

L'invite change et ressemble à `root@3f2a9c1d7b04:/#` : vous êtes `root` **dans le conteneur**, et le nom d'hôte est l'identifiant court du conteneur. Vous pouvez explorer (`ls`, `cat`, `ps`…) ; tapez `exit` pour quitter : le shell se termine, donc le conteneur aussi.

> Les modifications faites dans ce conteneur (fichiers créés, paquets installés) disparaissent avec lui. Pour une modification durable, on écrit un **Dockerfile** (module 2).

## Un service en arrière-plan : `-d`, `--name`, `-p`

Un serveur web doit tourner en continu. On le lance en mode **détaché** (`-d`) : Docker rend la main immédiatement et affiche l'identifiant du conteneur.

```bash
docker run -d --name smkcours-web -p 8080:80 nginx
```

- `--name smkcours-web` donne un nom lisible (sinon Docker en invente un, du type `elated_swartz`) ;
- `-p 8080:80` **publie** un port : les connexions au port 8080 de votre machine sont transmises au port 80 du conteneur, celui où écoute nginx.

Ouvrez `http://localhost:8080` dans votre navigateur : la page d'accueil de nginx (*Welcome to nginx!*) s'affiche. Le format est toujours `-p PORT_HÔTE:PORT_CONTENEUR` ; le module 3 détaille les ports et les réseaux.

## Lister les conteneurs

```bash
docker ps                                # conteneurs en cours d'exécution
docker ps -a                             # tous, y compris les conteneurs arrêtés
docker ps -a --filter name=smkcours      # seulement ceux de la formation
```

Chaque ligne décrit un conteneur :

| Colonne | Contenu |
|---|---|
| `CONTAINER ID` | identifiant court (12 caractères) ; quelques premiers caractères suffisent pour le désigner |
| `IMAGE` | image utilisée |
| `COMMAND` | processus principal |
| `CREATED` | ancienneté |
| `STATUS` | `Up 3 minutes` (en marche) ou `Exited (0) 2 seconds ago` (arrêté, avec son code de sortie) |
| `PORTS` | ports publiés, par exemple `0.0.0.0:8080->80/tcp` |
| `NAMES` | nom du conteneur |

Un code de sortie `0` signifie que le processus s'est terminé normalement ; toute autre valeur signale une erreur ou un arrêt forcé.

## Consulter les journaux

Ce qu'un conteneur écrit sur sa sortie standard est conservé par Docker :

```bash
docker logs smkcours-web             # tout le journal
docker logs --tail 5 smkcours-web    # les 5 dernières lignes
docker logs -f smkcours-web          # suivre en direct (Ctrl+C pour arrêter de suivre)
```

Rechargez la page dans le navigateur : nginx écrit une ligne par requête reçue, qui apparaît dans le journal.

## Arrêter, redémarrer, supprimer

```bash
docker stop smkcours-web      # arrêt propre
docker start smkcours-web     # redémarre le même conteneur (mêmes options, même couche inscriptible)
docker restart smkcours-web   # stop puis start
docker rm smkcours-web        # supprime un conteneur arrêté
docker rm -f smkcours-web     # force : arrête puis supprime
```

On désigne un conteneur par son **nom** ou par le début de son **identifiant**. Un conteneur arrêté existe toujours (`docker ps -a`) : il occupe de la place et son nom reste réservé tant qu'il n'est pas supprimé.

## Les options essentielles

| Option | Effet |
|---|---|
| `--rm` | supprime le conteneur dès qu'il s'arrête |
| `-d` | détaché : tourne en arrière-plan |
| `-it` | interactif avec terminal (pour un shell) |
| `--name NOM` | nom lisible et unique |
| `-p HÔTE:CONTENEUR` | publie un port |
| `-e CLÉ=VALEUR` | définit une variable d'environnement (module 3) |

Combinaisons typiques : `-it --rm` pour explorer ; `-d --name … -p …` pour un service.

## Pièges fréquents

- **Placer une option après l'image** : dans `docker run nginx -p 8080:80`, l'option `-p` est transmise à nginx, pas à Docker. Les options de Docker se placent avant l'image.
- **Lancer `-d` une image sans service** : `docker run -d ubuntu:24.04` s'arrête aussitôt, car le processus par défaut (un shell sans terminal) n'a rien à faire. Un conteneur sans processus actif s'arrête.
- **Port déjà utilisé** : si un autre programme écoute déjà sur le port 8080 de votre machine, Docker refuse de publier ce port. Choisissez-en un autre (`-p 8081:80`).

## À retenir

- `docker run [options] image [commande]` crée puis démarre un conteneur ; les options se placent avant l'image.
- Un conteneur s'arrête quand son processus principal se termine.
- `-it` pour un shell interactif, `-d` pour un service, `--rm` pour ne pas laisser de conteneurs arrêtés.
- `-p 8080:80` relie le port 8080 de la machine au port 80 du conteneur.
- `docker ps -a`, `docker logs`, `docker stop`, `docker start` et `docker rm` gèrent le cycle de vie.

## Exercices

### Exercice 1 — Un deuxième serveur web

Lancez un second conteneur nginx nommé `smkcours-web2`, accessible sur le port 8081 de votre machine, en arrière-plan. Vérifiez qu'il apparaît dans la liste, affichez ses 3 dernières lignes de journal, puis supprimez-le en une seule commande.

```solution-bash
docker run -d --name smkcours-web2 -p 8081:80 nginx
docker ps --filter name=smkcours-web2
docker logs --tail 3 smkcours-web2
docker rm -f smkcours-web2
```

### Exercice 2 — Lire une commande

Expliquez chaque partie de : `docker run -it --rm --name smkcours-essai ubuntu:24.04 bash`. Que devient le conteneur quand vous tapez `exit` ?

```solution-text
- docker run : crée puis démarre un conteneur ;
- -it : entrée standard ouverte et pseudo-terminal, pour utiliser un shell ;
- --rm : supprime le conteneur à l'arrêt ;
- --name smkcours-essai : nom lisible ;
- ubuntu:24.04 : l'image (dépôt ubuntu, tag 24.04) ;
- bash : la commande lancée dans le conteneur, à la place de celle de l'image.
En tapant exit, bash se termine : le processus principal s'arrête, donc le conteneur s'arrête,
et --rm le supprime aussitôt. Il n'apparaît plus dans docker ps -a.
```

### Exercice 3 — Pourquoi s'arrête-t-il ?

`docker run -d --name smkcours-ubuntu ubuntu:24.04` affiche un identifiant, mais `docker ps` ne montre rien. Expliquez, puis nettoyez.

```solution-text
Le conteneur a bien été créé et démarré, mais son processus par défaut (bash) n'a ni terminal ni
commande à exécuter : il se termine immédiatement, et le conteneur s'arrête avec lui. Il apparaît
dans docker ps -a avec un statut « Exited (0) ». Nettoyage : docker rm smkcours-ubuntu
```
"""

M1_L3 = r"""
## Le nom complet d'une image

Quand vous écrivez `nginx` ou `ubuntu:24.04`, Docker complète le nom. Le nom complet d'une image comporte jusqu'à quatre parties :

```text
registre / espace de noms / dépôt : tag
docker.io / library       / ubuntu : 24.04
```

| Partie | Rôle | Valeur par défaut |
|---|---|---|
| registre | serveur qui héberge l'image | `docker.io` (Docker Hub) |
| espace de noms | compte ou organisation propriétaire | `library` (images officielles) |
| dépôt | nom de l'image | obligatoire |
| tag | variante ou version | `latest` |

Quelques exemples :

| Vous écrivez | Docker comprend |
|---|---|
| `nginx` | `docker.io/library/nginx:latest` |
| `python:3.12-slim` | `docker.io/library/python:3.12-slim` |
| `amina/notes:2.0` | `docker.io/amina/notes:2.0` (image d'un compte personnel) |
| `ghcr.io/smk/notes:2.0` | image hébergée sur GitHub Container Registry |

## Les tags : versions et variantes

Un **tag** est une étiquette qui désigne une version précise d'une image. Les images officielles en proposent souvent beaucoup : `python:3.12`, `python:3.12-slim`, `python:3.12-alpine`…

- **version** : `3.12` suit les correctifs de la branche 3.12, `3` suit la dernière version 3.x ;
- **variante** : `slim` (Debian allégée), `alpine` (basée sur Alpine Linux, très petite), un nom de version Debian comme `bookworm`…

> Le tag `latest` ne signifie pas « la plus récente » au sens strict : c'est simplement le tag utilisé quand vous n'en précisez pas, et il peut changer de contenu à tout moment. Dans un projet, **fixez toujours une version** (`python:3.12-slim` plutôt que `python`) pour obtenir des constructions reproductibles.

Les variantes Alpine sont très petites, mais elles utilisent une bibliothèque C différente (musl) de celle de Debian ou Ubuntu (glibc) : certains programmes compilés s'y comportent différemment. En cas de doute, commencez par une variante `slim`.

## Le digest : une empreinte immuable

Un tag peut être déplacé vers une autre image ; un **digest**, non. C'est l'empreinte SHA-256 du contenu de l'image, sous la forme `sha256:` suivie de 64 caractères hexadécimaux. On peut l'utiliser à la place du tag :

```bash
docker pull ubuntu@sha256:<empreinte>
```

Le digest garantit que vous obtenez **exactement** la même image, octet pour octet. Il s'affiche lors d'un `docker pull` et avec `docker image ls --digests`.

## Télécharger et lister les images

```bash
docker pull python:3.12-slim      # télécharge sans lancer de conteneur
docker image ls                    # liste les images locales (alias : docker images)
docker image ls python             # seulement le dépôt python
```

`docker pull` affiche une ligne par **couche** téléchargée, puis le digest et le nom complet de l'image. `docker image ls` affiche pour chaque image son nom et son tag, son identifiant (`IMAGE ID`) et sa taille. Selon la version de Docker et le stockage utilisé, la taille apparaît dans une colonne `SIZE` ou dans deux colonnes, `DISK USAGE` (place occupée sur le disque, image décompressée) et `CONTENT SIZE` (taille des données compressées).

## Les couches

Une image n'est pas un bloc unique : c'est une **pile de couches** en lecture seule. Chaque couche contient les fichiers ajoutés, modifiés ou supprimés par une étape de construction.

```text
┌────────────────────────────┐
│ couche inscriptible         │  ← propre à chaque conteneur
├────────────────────────────┤
│ couche 3 : votre application │
│ couche 2 : bibliothèques     │  ← image (lecture seule, partagée)
│ couche 1 : système de base   │
└────────────────────────────┘
```

Deux avantages majeurs :

1. **Partage** : si dix images reposent sur la même image de base, ses couches ne sont stockées et téléchargées qu'une fois.
2. **Cache** : lors d'une reconstruction, les couches inchangées sont réutilisées (module 4).

`docker history image` montre les couches d'une image et l'instruction qui a produit chacune d'elles.

## Docker Hub et la confiance

Docker Hub héberge des images de toute provenance. Pour choisir :

- les **images officielles** (badge *Docker Official Image*, espace de noms `library`) sont maintenues et documentées ;
- les **éditeurs vérifiés** publient les images de leurs propres produits ;
- les autres images, publiées par n'importe qui, peuvent être obsolètes ou malveillantes : lisez leur Dockerfile, regardez leur date de mise à jour, préférez une image officielle.

Chaque image officielle a une page de documentation qui liste ses tags, ses variables d'environnement et ses ports : lisez-la avant d'utiliser une image.

## Plusieurs architectures

Un processeur Intel ou AMD (`amd64`) et un processeur ARM (`arm64`, par exemple les Mac récents ou certains serveurs cloud) n'exécutent pas les mêmes binaires. Beaucoup d'images sont **multi-architectures** : sous un même tag, le registre propose une version par plateforme, et Docker télécharge automatiquement celle qui convient. L'option `--platform linux/amd64` force une plateforme précise, au prix d'une émulation plus lente si elle ne correspond pas à votre processeur.

## Supprimer des images

```bash
docker image rm python:3.12-slim   # alias : docker rmi
docker image prune                 # supprime les images « pendantes »
```

Une image utilisée par un conteneur, même arrêté, ne peut pas être supprimée sans forcer : supprimez d'abord le conteneur. Une image **pendante** (*dangling*) est une image qui n'a plus de nom, typiquement l'ancienne version d'une image reconstruite sous le même tag.

> `docker image prune -a`, `docker system prune` et leurs cousins suppriment des ressources **de toute la machine**, pas seulement les vôtres. Lisez le message de confirmation avant de valider, surtout sur une machine partagée.

## À retenir

- Nom complet : `registre/espace/dépôt:tag` ; par défaut `docker.io`, `library` et `latest`.
- Fixez une version précise ; `latest` est une étiquette mobile.
- Le **digest** `sha256:…` identifie un contenu de façon immuable.
- Une image est une pile de **couches** en lecture seule, partagées entre images ; le conteneur ajoute une couche inscriptible.
- Privilégiez les images officielles et lisez leur documentation.

## Exercices

### Exercice 1 — Compléter les noms

Donnez le nom complet de : `redis`, `node:22-alpine`, `amina/notes`, `ghcr.io/smk/tableau:1.0`.

```solution-text
redis                    → docker.io/library/redis:latest
node:22-alpine           → docker.io/library/node:22-alpine
amina/notes              → docker.io/amina/notes:latest
ghcr.io/smk/tableau:1.0  → déjà complet : registre ghcr.io, espace smk, dépôt tableau, tag 1.0
```

### Exercice 2 — Choisir un tag

Votre application Python 3.12 doit être reconstruite à l'identique dans six mois. Classez du moins reproductible au plus reproductible : `python:3.12-slim`, `python`, `python@sha256:…`, `python:3`.

```solution-text
1. python            : latest, qui change à chaque nouvelle version de Python ;
2. python:3          : reste en Python 3, mais passera à 3.13, 3.14… ;
3. python:3.12-slim  : reste en 3.12 (variante slim), mais reçoit les correctifs ;
4. python@sha256:…   : désigne un contenu précis, qui ne changera jamais.
En pratique, un tag de version précise suffit souvent ; le digest sert quand la reproductibilité
doit être totale (production, audits).
```

### Exercice 3 — Nettoyage prudent

Vous voulez supprimer l'image `nginx`, mais Docker refuse car un conteneur l'utilise. Que faites-vous ?

```solution-bash
docker ps -a --filter ancestor=nginx   # trouver les conteneurs créés à partir de cette image
docker rm -f smkcours-web              # supprimer le conteneur concerné
docker image rm nginx
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Construire des images
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le fil rouge : une API de notes

Pour toute la suite, vous conteneuriserez une petite **API web** (une application qui répond à des requêtes HTTP) : elle enregistre des notes de révision dans un fichier. Elle est écrite en **Go**, un langage dont les programmes se compilent en un seul fichier exécutable, ce qui se prête très bien à Docker. **Vous n'avez pas besoin de connaître Go** : le code vous est fourni, seuls comptent son comportement et sa configuration.

| Requête | Réponse |
|---|---|
| `GET /` | le message d'accueil (variable `MESSAGE`) |
| `GET /sante` | `ok` (sert à vérifier que l'API répond) |
| `GET /notes` | la liste des notes, ou `(aucune note)` |
| `POST /notes` | ajoute une note et répond `note enregistrée` |

L'API se configure par **variables d'environnement** : `PORT` (8080 par défaut), `MESSAGE`, `DATA_DIR` (dossier des données, `/data` par défaut) et `APP_VERSION`.

Créez un dossier `smkcours/notes` contenant deux fichiers. D'abord `go.mod`, qui déclare le module Go :

```text
module smkcours/notes

go 1.24
```

Puis `main.go` :

```go
// API « notes » de la formation Docker de SMK Academy.
package main

import (
	"context"
	"fmt"
	"io"
	"log"
	"net/http"
	"os"
	"os/signal"
	"path/filepath"
	"strings"
	"syscall"
)

// env lit une variable d'environnement, avec une valeur par défaut.
func env(nom, defaut string) string {
	if v := os.Getenv(nom); v != "" {
		return v
	}
	return defaut
}

func main() {
	port := env("PORT", "8080")

	// « notes -get URL » : petit client HTTP, utile car l'image finale
	// ne contiendra ni curl ni shell (healthcheck, tests entre conteneurs).
	if len(os.Args) == 3 && os.Args[1] == "-get" {
		rep, err := http.Get(os.Args[2])
		if err != nil {
			fmt.Fprintln(os.Stderr, err)
			os.Exit(1)
		}
		io.Copy(os.Stdout, rep.Body)
		if rep.StatusCode != http.StatusOK {
			os.Exit(1)
		}
		return
	}

	fichier := filepath.Join(env("DATA_DIR", "/data"), "notes.txt")
	log.SetFlags(0)

	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, env("MESSAGE", "Bonjour depuis un conteneur Docker !"))
	})
	http.HandleFunc("/sante", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "ok")
	})
	http.HandleFunc("/notes", func(w http.ResponseWriter, r *http.Request) {
		log.Println(r.Method, r.URL.Path)
		if r.Method == http.MethodPost {
			texte, _ := io.ReadAll(r.Body)
			os.MkdirAll(filepath.Dir(fichier), 0o755)
			f, err := os.OpenFile(fichier, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
			if err != nil {
				http.Error(w, "écriture impossible : "+err.Error(), http.StatusInternalServerError)
				return
			}
			defer f.Close()
			fmt.Fprintln(f, strings.TrimSpace(string(texte)))
			fmt.Fprintln(w, "note enregistrée")
			return
		}
		contenu, err := os.ReadFile(fichier)
		if err != nil {
			fmt.Fprintln(w, "(aucune note)")
			return
		}
		w.Write(contenu)
	})

	srv := &http.Server{Addr: ":" + port}
	go func() {
		// docker stop envoie SIGTERM : on termine proprement.
		arret := make(chan os.Signal, 1)
		signal.Notify(arret, syscall.SIGTERM, os.Interrupt)
		<-arret
		log.Println("arrêt demandé, fermeture propre")
		srv.Shutdown(context.Background())
	}()

	log.Printf("API notes %s à l'écoute sur le port %s", env("APP_VERSION", "dev"), port)
	if err := srv.ListenAndServe(); err != http.ErrServerClosed {
		log.Fatal(err)
	}
}
```

Remarquez que vous n'avez **pas besoin d'installer Go** sur votre machine : la compilation aura lieu dans un conteneur.

## Le Dockerfile

Un **Dockerfile** est un fichier texte, nommé exactement `Dockerfile` (sans extension), qui décrit **étape par étape** comment construire une image. Créez-le dans le dossier `smkcours/notes` :

```dockerfile
FROM golang:1.24
WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -o /usr/local/bin/notes .
EXPOSE 8080
CMD ["notes"]
```

Lisons-le ligne par ligne :

| Instruction | Rôle ici |
|---|---|
| `FROM golang:1.24` | part de l'image officielle Go 1.24, qui contient le compilateur |
| `WORKDIR /src` | se place dans le dossier `/src` de l'image (créé s'il n'existe pas) |
| `COPY go.mod main.go ./` | copie les deux fichiers de votre dossier vers `/src` |
| `RUN CGO_ENABLED=0 go build …` | **exécute** une commande pendant la construction : ici, compile le programme |
| `EXPOSE 8080` | documente le port sur lequel l'application écoute |
| `CMD ["notes"]` | commande lancée **au démarrage** de chaque conteneur |

Distinction essentielle : `RUN` s'exécute **une fois, à la construction** de l'image ; `CMD` s'exécute **à chaque démarrage** d'un conteneur. `CGO_ENABLED=0` demande à Go de produire un exécutable autonome, sans dépendance à la bibliothèque C du système (cela servira au module 4).

## Construire l'image

Depuis le dossier `smkcours/notes` :

```bash
docker build -t smkcours-notes:1.0 .
```

- `-t smkcours-notes:1.0` (*tag*) nomme l'image : dépôt `smkcours-notes`, tag `1.0` ;
- le point final `.` est le **contexte de construction** : le dossier dont le contenu est envoyé au démon. `COPY` ne peut copier que des fichiers de ce contexte.

Docker affiche chaque étape numérotée (`[1/4] FROM …`, `[2/4] WORKDIR /src`, `[3/4] COPY go.mod main.go ./`, `[4/4] RUN CGO_ENABLED=0 go build …`) puis termine par une ligne `naming to docker.io/library/smkcours-notes:1.0`. La première construction est la plus longue : il faut télécharger l'image `golang`, puis compiler.

Vérifiez que l'image existe avec `docker image ls smkcours-notes`. Elle pèse **plusieurs centaines de mégaoctets**, car elle contient tout le compilateur Go alors que l'application n'a besoin que de son exécutable : le module 4 réduira cette taille à quelques mégaoctets.

## Lancer l'API

```bash
docker run -d --name smkcours-api -p 8080:8080 smkcours-notes:1.0
curl http://localhost:8080/
```

```text
Bonjour depuis un conteneur Docker !
```

`curl` est un outil en ligne de commande qui envoie des requêtes HTTP ; vous pouvez aussi ouvrir l'adresse dans un navigateur. Ajoutons deux notes avec des requêtes `POST` (`-X POST`), dont le contenu est passé avec `-d`, puis lisons-les :

```bash
curl -X POST -d "Lire la leçon sur les volumes" http://localhost:8080/notes
curl -X POST -d "Faire le quiz du module 2" http://localhost:8080/notes
curl http://localhost:8080/notes
```

```text
note enregistrée
note enregistrée
Lire la leçon sur les volumes
Faire le quiz du module 2
```

Votre application tourne dans un conteneur, sans que Go soit installé sur votre machine. Laissez ce conteneur en marche : la leçon suivante s'en sert.

## Le même principe dans d'autres langages

La structure d'un Dockerfile est toujours la même : une image de base qui fournit l'environnement d'exécution, la copie du code, l'installation des dépendances, la commande de démarrage. Voici, à titre d'exemple, une petite application Python dont les dépendances sont listées dans `requirements.txt` :

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "app.py"]
```

Pour Node.js, on partirait de `node:22-slim` avec `COPY package*.json ./`, `RUN npm ci` et `CMD ["node", "server.js"]`. Le module 4 expliquera pourquoi on copie la liste des dépendances **avant** le reste du code.

## Pièges fréquents

- **Oublier le point** : `docker build -t smkcours-notes:1.0` sans contexte provoque une erreur indiquant qu'un argument est attendu (`requires 1 argument`).
- **Fichier hors du contexte** : `COPY ../secret.txt .` échoue avec un message `"/secret.txt": not found`, car Docker ne cherche les fichiers que dans le contexte.
- **Confondre `RUN` et `CMD`** : `RUN notes` lancerait le serveur pendant la construction, qui ne se terminerait jamais.
- **Reconstruire sans changer de tag** : l'ancienne image perd son nom et devient « pendante ». Ce n'est pas grave, mais pensez à faire le ménage (`docker image prune`).

## À retenir

- Un **Dockerfile** décrit la construction d'une image, une instruction par ligne, en partant d'une image de base (`FROM`).
- `RUN` s'exécute à la construction ; `CMD` au démarrage de chaque conteneur.
- `docker build -t nom:tag .` construit l'image à partir du **contexte** `.`.
- `COPY` ne voit que les fichiers du contexte de construction.
- `EXPOSE` documente un port ; c'est `-p` qui le publie réellement.

## Exercices

### Exercice 1 — Version 1.0.1

Modifiez le message par défaut de `main.go` en `Bonjour depuis SMK Academy !`, construisez l'image `smkcours-notes:1.0.1` et lancez-la sur le port 8081 sous le nom `smkcours-api-101`, sans arrêter `smkcours-api`. Vérifiez avec `curl`, puis supprimez ce nouveau conteneur.

```solution-bash
docker build -t smkcours-notes:1.0.1 .
docker run -d --name smkcours-api-101 -p 8081:8080 smkcours-notes:1.0.1
curl http://localhost:8081/        # affiche : Bonjour depuis SMK Academy !
docker rm -f smkcours-api-101
```

Le port du conteneur reste 8080 ; seul le port de l'hôte change, pour ne pas entrer en conflit avec `smkcours-api`. Les deux images coexistent, chacune sous son tag.

### Exercice 2 — Dockerfile pour un script Python

Écrivez le Dockerfile d'un script `rapport.py` sans dépendance externe, qui doit être exécuté avec Python 3.12 au démarrage du conteneur.

```solution-dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY rapport.py .
CMD ["python", "rapport.py"]
```

### Exercice 3 — Trouver l'erreur

Ce Dockerfile construit sans erreur, mais le conteneur s'arrête immédiatement sans rien afficher. Pourquoi ?

```dockerfile
FROM golang:1.24
WORKDIR /src
COPY go.mod main.go ./
CMD CGO_ENABLED=0 go build -o /usr/local/bin/notes .
```

```solution-text
La compilation a été placée dans CMD au lieu de RUN : elle n'a pas lieu pendant la construction,
mais à chaque démarrage du conteneur. Celui-ci compile le programme (en silence), puis la commande
se termine, et le conteneur s'arrête sans avoir jamais lancé l'API. Il faut compiler avec
RUN, puis lancer le programme avec CMD ["notes"].
```
"""

M2_L2 = r"""
## Les états d'un conteneur

Un conteneur passe par plusieurs états :

```text
 docker create         docker start              arrêt du processus
──────────────► créé ───────────────► en marche ───────────────────────► arrêté
                                        ▲   │  docker stop / docker kill     │
                                        │   └───────────────────────────────┤
                                        └──────────── docker start ─────────┘
                                                        docker rm ──► supprimé
```

`docker run` enchaîne `create` et `start`. Un conteneur arrêté conserve sa couche inscriptible : on peut le redémarrer tant qu'il n'est pas supprimé. Cette leçon utilise le conteneur `smkcours-api` lancé à la leçon précédente.

## Observer les conteneurs

```bash
docker ps
```

```text
CONTAINER ID   IMAGE                COMMAND   CREATED        STATUS        PORTS                    NAMES
5be758e4eace   smkcours-notes:1.0   "notes"   1 second ago   Up 1 second   0.0.0.0:8080->8080/tcp   smkcours-api
```

L'identifiant, la date et la durée seront différents chez vous. Selon la configuration de votre machine, la colonne `PORTS` peut aussi afficher une seconde adresse `[::]:8080->8080/tcp` (IPv6).

Quand il y a beaucoup de colonnes, `--format` choisit celles à afficher (la syntaxe `{{.Champ}}` vient des modèles du langage Go) :

```bash
docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}'
```

```text
NAMES          IMAGE                STATUS        PORTS
smkcours-api   smkcours-notes:1.0   Up 1 second   0.0.0.0:8080->8080/tcp
```

## Lire les journaux

L'API écrit une ligne au démarrage, puis une ligne par requête sur `/notes` :

```bash
docker logs smkcours-api
```

```text
API notes dev à l'écoute sur le port 8080
POST /notes
POST /notes
GET /notes
```

`--tail N` limite l'affichage aux N dernières lignes, `-t` ajoute l'horodatage de chaque ligne, et `-f` suit le journal en direct :

```bash
docker logs --tail 2 smkcours-api
```

```text
POST /notes
GET /notes
```

> Règle d'or : une application conteneurisée écrit ses journaux sur la **sortie standard** (et la sortie d'erreur), pas dans des fichiers. Docker les collecte, et les outils de supervision les récupèrent à partir de là.

## Arrêter proprement : `docker stop`

`docker stop` envoie le signal **SIGTERM** au processus principal du conteneur, qui a ainsi l'occasion de terminer proprement (finir les requêtes en cours, fermer ses fichiers). S'il ne s'est pas arrêté au bout de **10 secondes** (délai réglable avec `-t`), Docker envoie **SIGKILL**, qui le tue sans négociation.

Notre API intercepte SIGTERM : l'arrêt est quasi immédiat, et le journal le confirme.

```bash
docker stop smkcours-api
docker logs --tail 1 smkcours-api
```

```text
smkcours-api
arrêt demandé, fermeture propre
```

```bash
docker ps -a --filter name=smkcours --format 'table {{.Names}}\t{{.Status}}'
```

```text
NAMES          STATUS
smkcours-api   Exited (0) Less than a second ago
```

Le code de sortie `0` indique un arrêt normal. Un programme qui ignore SIGTERM n'est arrêté qu'après 10 secondes, par SIGKILL, et son statut affiche alors `Exited (137)` : 137 = 128 + 9, le numéro de SIGKILL. Si `docker stop` prend systématiquement 10 secondes, l'application ne gère pas SIGTERM.

## Redémarrer : les données de la couche inscriptible

```bash
docker start smkcours-api
curl http://localhost:8080/notes
```

```text
smkcours-api
Lire la leçon sur les volumes
Faire le quiz du module 2
```

Les notes sont toujours là : elles sont écrites dans `/data/notes.txt`, dans la **couche inscriptible** du conteneur, qui survit à un arrêt. En revanche, elles disparaîtront avec `docker rm`. Le module 3 montre comment les conserver dans un **volume**.

## Supprimer un conteneur

Docker refuse de supprimer un conteneur en marche :

```bash
docker rm smkcours-api
```

```text
Error response from daemon: cannot remove container "smkcours-api": container is running: stop the container before removing or force remove
```

Il faut l'arrêter d'abord, ou forcer avec `-f`. De même, un nom ne peut être porté que par un seul conteneur. Si vous relancez `docker run --name smkcours-api …` alors qu'un conteneur de ce nom existe encore (même arrêté) :

```text
docker: Error response from daemon: Conflict. The container name "/smkcours-api" is already in use by container "20767db6ad75770c0b3917fe99ce8a00d7b013f5c2bd83a663ef1e27acbe0c92". You have to remove (or rename) that container to be able to reuse that name.

Run 'docker run --help' for more information
```

## Entrer dans un conteneur : `docker exec`

`docker exec` lance une **commande supplémentaire** dans un conteneur **en marche**, sans le redémarrer. C'est l'outil de diagnostic par excellence.

```bash
docker exec smkcours-api ls /src
docker exec smkcours-api cat /data/notes.txt
```

```text
go.mod
main.go
Lire la leçon sur les volumes
Faire le quiz du module 2
```

Pour ouvrir un shell interactif, ajoutez `-it` : `docker exec -it smkcours-api bash` (l'image `golang` contient `bash`). Tapez `exit` pour sortir : contrairement à `docker run -it`, cela ne termine que le shell, pas le processus principal, et le conteneur continue de tourner.

`exec` ne peut lancer que des programmes **présents dans l'image** :

```bash
docker exec smkcours-api whoami
```

```text
OCI runtime exec failed: exec failed: unable to start container process: exec: "whoami": executable file not found in $PATH
```

## Inspecter un conteneur

`docker inspect` affiche toute la configuration d'un conteneur au format JSON (plusieurs centaines de lignes). Avec `--format` (ou `-f`), on en extrait des champs précis :

```bash
docker inspect --format '{{.State.Status}} | {{.Config.Image}} | {{json .Config.Cmd}} | {{json .Config.ExposedPorts}}' smkcours-api
docker inspect -f '{{.Config.WorkingDir}}' smkcours-api
docker port smkcours-api
```

```text
running | smkcours-notes:1.0 | ["notes"] | {"8080/tcp":{}}
/src
8080/tcp -> 0.0.0.0:8080
```

Vous y retrouvez les instructions du Dockerfile : `CMD`, `EXPOSE`, `WORKDIR`. `docker port` résume les ports publiés.

## Le ménage

```bash
docker rm -f smkcours-api
docker ps -a --filter name=smkcours
```

```text
smkcours-api
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```

> `docker container prune` supprime **tous** les conteneurs arrêtés de la machine. Pour ne viser qu'une partie d'entre eux, ajoutez un filtre, par exemple `--filter label=…` (les labels sont présentés à la leçon suivante).

## À retenir

- Un conteneur arrêté existe toujours et conserve sa couche inscriptible ; `docker rm` le supprime définitivement.
- `docker stop` envoie SIGTERM, puis SIGKILL après 10 secondes ; `Exited (137)` trahit un arrêt forcé.
- `docker logs` (avec `--tail`, `-f`, `-t`) lit la sortie standard du conteneur.
- `docker exec` lance une commande dans un conteneur en marche, à condition qu'elle existe dans l'image.
- `docker inspect -f '{{…}}'` extrait un champ précis de la configuration.

## Exercices

### Exercice 1 — Cycle complet

Relancez l'API (`smkcours-api`, port 8080), ajoutez une note, arrêtez le conteneur, redémarrez-le et vérifiez que la note est toujours là. Supprimez ensuite le conteneur, recréez-le avec la même commande `docker run` et consultez les notes. Qu'observez-vous ?

```solution-bash
docker run -d --name smkcours-api -p 8080:8080 smkcours-notes:1.0
curl -X POST -d "Note de test" http://localhost:8080/notes
docker stop smkcours-api
docker start smkcours-api
curl http://localhost:8080/notes        # Note de test : conservée après stop/start
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 smkcours-notes:1.0
curl http://localhost:8080/notes        # (aucune note) : nouveau conteneur, nouvelle couche inscriptible
```

La couche inscriptible appartient à un conteneur : elle survit à l'arrêt mais disparaît avec sa suppression. Un nouveau conteneur repart de l'image, qui ne contient aucune note.

### Exercice 2 — Extraire une information

Avec `docker inspect`, affichez uniquement le nom de l'image et l'état (`running`, `exited`…) du conteneur `smkcours-api`, séparés par un tiret.

```solution-bash
docker inspect -f '{{.Config.Image}} - {{.State.Status}}' smkcours-api
```

### Exercice 3 — Un arrêt trop lent

Un collègue se plaint : `docker stop` met toujours 10 secondes sur son conteneur, qui finit en `Exited (137)`. Expliquez la cause et deux pistes.

```solution-text
Son processus principal ignore le signal SIGTERM envoyé par docker stop : Docker attend le délai
de 10 secondes, puis envoie SIGKILL (137 = 128 + 9). Pistes :
- faire gérer SIGTERM par l'application (comme notre API, qui ferme proprement son serveur) ;
- vérifier que l'application est bien le processus principal : avec la forme « shell » de CMD,
  c'est /bin/sh qui reçoit le signal (voir la leçon suivante) ; la forme exec ["prog", "arg"] l'évite.
Réduire le délai avec docker stop -t ne règle pas le problème : l'arrêt reste brutal.
```
"""

M2_L3 = r"""
## Panorama des instructions

| Instruction | Rôle |
|---|---|
| `FROM` | image de départ |
| `WORKDIR` | dossier courant pour les instructions suivantes et pour le conteneur |
| `COPY` | copie des fichiers du contexte vers l'image |
| `ADD` | comme `COPY`, avec en plus l'extraction d'archives locales et le téléchargement d'URL |
| `RUN` | exécute une commande pendant la construction |
| `ENV` | définit une variable d'environnement (construction **et** exécution) |
| `ARG` | définit une variable de construction seulement |
| `LABEL` | ajoute des métadonnées |
| `USER` | utilisateur qui exécute les instructions suivantes et le conteneur |
| `EXPOSE` | documente un port |
| `ENTRYPOINT` | programme lancé au démarrage |
| `CMD` | commande (ou arguments) par défaut au démarrage |
| `HEALTHCHECK` | commande qui vérifie la santé du conteneur (module 3) |

> Préférez `COPY` à `ADD` : son comportement est prévisible. Réservez `ADD` aux cas où vous voulez précisément son comportement particulier.

## Une image d'exemple

Pour observer ces instructions, construisons une petite image autour d'un script Bash. Créez un dossier `smkcours/salut` avec ce script `salut.sh` :

```bash
#!/bin/bash
echo "Bonjour, $1 ! (promo $PROMO, utilisateur $(whoami))"
```

et ce `Dockerfile` :

```dockerfile
FROM ubuntu:24.04
ARG PROMO=2026
ENV PROMO=${PROMO}
LABEL org.opencontainers.image.title="smkcours-salut" \
      org.opencontainers.image.authors="formation@exemple.fr"
COPY --chmod=755 salut.sh /usr/local/bin/salut
USER nobody
ENTRYPOINT ["salut"]
CMD ["le monde"]
```

`COPY --chmod=755` rend le script exécutable au moment de la copie. La barre oblique inverse `\` en fin de ligne poursuit une instruction sur la ligne suivante.

```bash
docker build -t smkcours-salut:1.0 .
docker run --rm smkcours-salut:1.0
```

```text
Bonjour, le monde ! (promo 2026, utilisateur nobody)
```

## ENTRYPOINT et CMD

Au démarrage, Docker lance **ENTRYPOINT suivi de CMD** : ici `salut "le monde"`. Les deux instructions ont des rôles complémentaires :

- `ENTRYPOINT` fixe **le programme** ;
- `CMD` fournit **les arguments par défaut**, que l'on remplace en ajoutant des arguments après le nom de l'image.

```bash
docker run --rm smkcours-salut:1.0 Amina
```

```text
Bonjour, Amina ! (promo 2026, utilisateur nobody)
```

Pour remplacer le programme lui-même, il faut l'option explicite `--entrypoint` :

```bash
docker run --rm --entrypoint id smkcours-salut:1.0
```

```text
uid=65534(nobody) gid=65534(nogroup) groups=65534(nogroup)
```

| Dockerfile | `docker run image` | `docker run image Amina` |
|---|---|---|
| `CMD ["salut", "le monde"]` seul | `salut "le monde"` | `Amina` (la commande entière est remplacée) |
| `ENTRYPOINT ["salut"]` + `CMD ["le monde"]` | `salut "le monde"` | `salut Amina` |

Utilisez `ENTRYPOINT` quand l'image est « un programme » que l'on appelle avec des arguments ; `CMD` seul quand l'image doit rester polyvalente (comme `ubuntu`, dont on remplace souvent la commande).

## Forme exec et forme shell

`CMD`, `ENTRYPOINT` et `RUN` acceptent deux syntaxes :

- **forme exec**, un tableau JSON : `CMD ["echo", "Promo $PROMO"]`. Le programme est lancé directement ;
- **forme shell**, du texte : `CMD echo "Promo $PROMO"`. Docker lance en réalité `/bin/sh -c "…"`.

Comparons-les avec deux petits Dockerfile, dans un dossier `smkcours/formes`. `Dockerfile.shell` :

```dockerfile
FROM ubuntu:24.04
ENV PROMO=2026
CMD echo "Promo $PROMO"
```

et `Dockerfile.exec`, identique sauf la dernière ligne : `CMD ["echo", "Promo $PROMO"]`. L'option `-f` indique le Dockerfile à utiliser :

```bash
docker build -f Dockerfile.shell -t smkcours-forme:shell .
docker build -f Dockerfile.exec -t smkcours-forme:exec .
docker run --rm smkcours-forme:shell
docker run --rm smkcours-forme:exec
```

```text
Promo 2026
Promo $PROMO
```

La première ligne vient de la forme shell : c'est le shell qui remplace `$PROMO` par sa valeur. La forme exec, sans shell, transmet le texte tel quel. L'inspection de l'image en forme shell révèle le shell intermédiaire :

```bash
docker image inspect -f '{{json .Config.Cmd}}' smkcours-forme:shell
```

```text
["/bin/sh","-c","echo \"Promo $PROMO\""]
```

Avec la forme shell, le processus principal est donc `/bin/sh`, et c'est lui qui reçoit le SIGTERM de `docker stop`, sans forcément le transmettre à votre programme. Docker le signale d'ailleurs à la construction par un avertissement :

```text
 - JSONArgsRecommended: JSON arguments recommended for CMD to prevent unintended behavior related to OS signals (line 3)
```

> Règle pratique : **forme exec** pour `CMD` et `ENTRYPOINT` ; forme shell pour `RUN`, où l'on a souvent besoin du shell (`&&`, variables, redirections).

## ARG et ENV

- `ARG` existe **seulement pendant la construction** ; on la modifie avec `--build-arg`.
- `ENV` est enregistrée dans l'image et visible **dans les conteneurs** ; on la remplace au lancement avec `-e`.

Notre Dockerfile recopie l'argument dans une variable d'environnement (`ENV PROMO=${PROMO}`) pour qu'il soit visible à l'exécution :

```bash
docker build --build-arg PROMO=2027 -t smkcours-salut:2027 .
docker run --rm smkcours-salut:2027 Sofia
docker run --rm -e PROMO=2030 smkcours-salut:1.0 Lucas
```

```text
Bonjour, Sofia ! (promo 2027, utilisateur nobody)
Bonjour, Lucas ! (promo 2030, utilisateur nobody)
```

> Ne passez **jamais** un secret (mot de passe, jeton d'API) par `ARG` ou `ENV` dans un Dockerfile : il resterait lisible dans l'image, par exemple avec `docker image inspect` ou `docker history`. Le module 4 présente les bonnes méthodes.

## LABEL : des métadonnées

Les labels sont des paires clé-valeur libres. Les clés `org.opencontainers.image.*` sont des conventions standard (titre, auteurs, version, source…) que reconnaissent de nombreux outils.

```bash
docker image inspect --format '{{json .Config.Labels}}' smkcours-salut:1.0
```

```text
{"org.opencontainers.image.authors":"formation@exemple.fr","org.opencontainers.image.title":"smkcours-salut"}
```

Les conteneurs héritent des labels de leur image, ce qui permet de les filtrer, y compris pour un ménage ciblé :

```bash
docker run --name smkcours-salut-1 smkcours-salut:1.0 Yanis
docker container prune -f --filter label=org.opencontainers.image.title=smkcours-salut
```

```text
Bonjour, Yanis ! (promo 2026, utilisateur nobody)
Deleted Containers:
088d1e4449b8c67f08e6391df2f45e0c364d4ad11965f18756e8c940a4850f00

Total reclaimed space: 4.096kB
```

## USER : ne pas tourner en root

Par défaut, le processus d'un conteneur s'exécute en `root`. L'isolation limite les dégâts, mais une faille dans l'application donnerait tout de même à un attaquant les pleins pouvoirs **dans** le conteneur, et faciliterait une éventuelle évasion. L'instruction `USER` change d'utilisateur pour la suite de la construction et pour l'exécution : ici `nobody`, un compte sans privilège présent dans la plupart des images. Dans vos propres images, vous pouvez créer un utilisateur dédié (`RUN useradd …` sur Debian ou Ubuntu) ou indiquer simplement un identifiant numérique (`USER 65534:65534`), ce qui fonctionne même dans une image sans fichier `/etc/passwd`.

Placez `USER` après les instructions qui ont besoin de `root` (installation de paquets, copie de fichiers système).

## À retenir

- Au démarrage, Docker exécute `ENTRYPOINT` + `CMD` ; les arguments de `docker run` remplacent `CMD`, et `--entrypoint` remplace `ENTRYPOINT`.
- Forme **exec** (`["prog", "arg"]`) pour `CMD`/`ENTRYPOINT` : pas de shell intermédiaire, les signaux arrivent à votre programme.
- `ARG` sert à la construction (`--build-arg`), `ENV` à l'exécution (`-e` la remplace).
- Jamais de secret dans `ARG`, `ENV` ou un fichier copié dans l'image.
- `LABEL` documente l'image ; `USER` évite d'exécuter l'application en `root`.

## Exercices

### Exercice 1 — Prévoir l'affichage

Avec l'image `smkcours-salut:1.0`, que produit `docker run --rm -e PROMO=2028 smkcours-salut:1.0 "Karim"` ? Et `docker run --rm smkcours-salut:1.0 Karim Emma` ?

```solution-text
1. Bonjour, Karim ! (promo 2028, utilisateur nobody)
   -e remplace la valeur de PROMO enregistrée dans l'image ; "Karim" remplace CMD.
2. Bonjour, Karim ! (promo 2026, utilisateur nobody)
   Les deux arguments remplacent CMD, mais le script n'utilise que le premier ($1).
```

### Exercice 2 — Corriger un Dockerfile

Ce Dockerfile pose trois problèmes. Lesquels ? Proposez une version corrigée.

```dockerfile
FROM python:latest
ENV API_TOKEN=abc123
ADD app.py /app/app.py
CMD python /app/app.py
```

```solution-dockerfile
# 1. Version fixée au lieu de latest ; 2. secret retiré (fourni au lancement) ;
# 3. COPY plutôt qu'ADD et forme exec pour CMD (+ utilisateur non root).
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
USER nobody
CMD ["python", "app.py"]
```

Le jeton sera passé au lancement, par exemple avec `docker run -e API_TOKEN=… image`, ou mieux par un mécanisme de secrets (modules 3 et 5).

### Exercice 3 — Un outil en ligne de commande

Vous voulez une image `smkcours-compter` telle que `docker run --rm -i smkcours-compter < fichier.txt` affiche le nombre de lignes du fichier, et que `docker run --rm -i smkcours-compter -w < fichier.txt` affiche le nombre de mots. Écrivez le Dockerfile à partir de `ubuntu:24.04` (qui contient la commande `wc`).

```solution-dockerfile
FROM ubuntu:24.04
USER nobody
ENTRYPOINT ["wc"]
CMD ["-l"]
```

`ENTRYPOINT` fixe le programme `wc` ; `CMD` fournit l'option par défaut `-l` (lignes), remplacée par `-w` (mots) quand on la passe après le nom de l'image. L'option `-i` de `docker run` transmet l'entrée standard au conteneur.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Qu'est-ce qui distingue fondamentalement un conteneur d'une machine virtuelle ?", None,
     ["Le conteneur partage le noyau de la machine hôte", "Le conteneur embarque son propre noyau",
      "Le conteneur ne fonctionne que sous Windows", "Le conteneur ne peut pas avoir de réseau"], [0],
     "Un conteneur est un processus isolé (namespaces, cgroups) qui utilise le noyau de l'hôte ; une machine virtuelle émule un ordinateur complet avec son propre noyau. C'est ce qui rend les conteneurs si légers."),
    ("single", "Quelle phrase décrit correctement le lien entre image et conteneur ?", None,
     ["Un conteneur est une image compressée", "Une image est une instance en cours d'exécution d'un conteneur",
      "Un conteneur est une instance d'une image, avec une couche inscriptible", "Image et conteneur sont deux noms de la même chose"], [2],
     "L'image est un modèle en lecture seule ; chaque conteneur créé à partir d'elle reçoit sa propre couche inscriptible. On peut lancer plusieurs conteneurs à partir d'une même image."),
    ("multiple", "Quels éléments font partie de l'architecture de Docker ?", None,
     ["Le client docker, qui envoie les commandes", "Le démon dockerd, qui gère images et conteneurs",
      "Un registre, qui stocke et distribue les images", "Un noyau Linux complet embarqué dans chaque image"], [0, 1, 2],
     "Le client transmet vos ordres au démon, qui télécharge les images depuis un registre et crée les conteneurs (via containerd et runc). Les images n'embarquent pas de noyau : les conteneurs utilisent celui de l'hôte."),
    ("single", "Que fait l'option --rm de docker run ?", "docker run --rm ubuntu:24.04 echo Bonjour",
     ["Elle supprime l'image après usage", "Elle supprime le conteneur dès qu'il s'arrête",
      "Elle lance le conteneur en arrière-plan", "Elle supprime tous les conteneurs arrêtés"], [1],
     "--rm supprime automatiquement le conteneur à la fin de son processus principal. L'image reste disponible en cache ; seuls les conteneurs arrêtés ne s'accumulent plus."),
    ("single", "Dans docker run -d -p 8080:80 nginx, que signifie 8080:80 ?", None,
     ["Le port 80 de la machine est relié au port 8080 du conteneur",
      "Le port 8080 de la machine est relié au port 80 du conteneur",
      "Le conteneur écoute sur les ports 8080 et 80", "Nginx est limité à 8080 connexions sur 80 secondes"], [1],
     "Le format est toujours PORT_HÔTE:PORT_CONTENEUR. Les connexions vers le port 8080 de votre machine sont transmises au port 80, celui où nginx écoute dans le conteneur."),
    ("true_false", "Un conteneur s'arrête dès que son processus principal se termine.", None,
     ["Vrai", "Faux"], [0],
     "La durée de vie d'un conteneur est celle de son processus principal. C'est pourquoi docker run -d ubuntu:24.04, sans commande qui dure, s'arrête aussitôt."),
    ("single", "Quelle commande affiche aussi les conteneurs arrêtés ?", None,
     ["docker ps", "docker ps -a", "docker images", "docker logs"], [1],
     "docker ps ne montre que les conteneurs en marche ; -a (all) inclut ceux qui sont arrêtés et qui existent toujours jusqu'à leur suppression avec docker rm."),
    ("single", "Que désigne le nom court python:3.12-slim ?", None,
     ["docker.io/library/python:3.12-slim", "python.org/python:3.12-slim",
      "docker.io/python/3.12:slim", "La dernière version de Python, variante slim"], [0],
     "Sans registre ni espace de noms, Docker utilise docker.io (Docker Hub) et library (images officielles). Le tag 3.12-slim désigne la branche 3.12 en variante Debian allégée."),
    ("multiple", "Pourquoi éviter le tag latest dans un projet ?", None,
     ["Il peut désigner une autre image d'un jour à l'autre", "Il rend les constructions moins reproductibles",
      "Il est interdit par Docker Hub", "Il est simplement le tag par défaut, sans garantie de version"], [0, 1, 3],
     "latest n'est qu'une étiquette mobile utilisée par défaut ; son contenu change au fil des versions, ce qui nuit à la reproductibilité. Il n'est pas interdit, mais il vaut mieux fixer une version précise."),
    ("single", "À quoi sert le digest sha256:… d'une image ?", None,
     ["À chiffrer l'image", "À identifier un contenu précis de façon immuable",
      "À compresser les couches", "À signer le Dockerfile"], [1],
     "Le digest est l'empreinte du contenu de l'image. Contrairement à un tag, qui peut être déplacé, il désigne toujours exactement les mêmes octets."),
]

QUIZ_M2 = [
    ("single", "Quelle est la différence entre RUN et CMD ?", None,
     ["RUN s'exécute au démarrage, CMD à la construction",
      "RUN s'exécute à la construction de l'image, CMD au démarrage de chaque conteneur",
      "Il n'y a aucune différence", "CMD ne peut apparaître qu'une fois, RUN jamais"], [1],
     "RUN produit une couche de l'image pendant docker build (installer, compiler…). CMD indique la commande par défaut lancée à chaque démarrage d'un conteneur."),
    ("single", "Dans docker build -t smkcours-notes:1.0 ., que représente le point final ?", None,
     ["Le dossier où l'image sera enregistrée", "Le contexte de construction envoyé au démon",
      "Le nom du Dockerfile", "La version de l'image"], [1],
     "Le point désigne le contexte : le dossier dont le contenu est envoyé au démon. COPY ne peut copier que des fichiers situés dans ce contexte."),
    ("true_false", "EXPOSE 8080 dans un Dockerfile suffit à rendre l'application accessible depuis le port 8080 de la machine hôte.", None,
     ["Vrai", "Faux"], [1],
     "EXPOSE ne fait que documenter le port utilisé par l'application. Pour le rendre accessible depuis l'hôte, il faut le publier au lancement avec -p (ou -P)."),
    ("single", "Que se passe-t-il par défaut lors de docker stop ?", None,
     ["Docker envoie SIGKILL immédiatement", "Docker envoie SIGTERM, puis SIGKILL après 10 secondes si nécessaire",
      "Docker met le conteneur en pause", "Docker supprime le conteneur"], [1],
     "docker stop laisse à l'application l'occasion de s'arrêter proprement avec SIGTERM ; passé le délai (10 secondes par défaut, réglable avec -t), il force l'arrêt avec SIGKILL."),
    ("single", "Un conteneur affiche le statut Exited (137). Que s'est-il probablement passé ?", None,
     ["Il s'est terminé normalement", "Il a été tué par SIGKILL, par exemple après le délai de docker stop",
      "Il n'a jamais démarré", "Il attend une entrée clavier"], [1],
     "137 = 128 + 9, et 9 est le numéro de SIGKILL. C'est typique d'un programme qui ignore SIGTERM et que docker stop finit par tuer."),
    ("multiple", "Quelles affirmations sur docker exec sont exactes ?", None,
     ["Il lance une commande supplémentaire dans un conteneur en marche",
      "Il ne peut lancer que des programmes présents dans l'image",
      "Taper exit dans un shell ouvert par docker exec -it arrête le conteneur",
      "Il est utile pour diagnostiquer un conteneur"], [0, 1, 3],
     "docker exec ajoute un processus dans un conteneur en marche, à condition que le programme existe dans l'image. Quitter ce shell ne termine que ce processus : le processus principal continue."),
    ("single", "Avec ENTRYPOINT [\"salut\"] et CMD [\"le monde\"], que lance docker run --rm image Amina ?", None,
     ["salut \"le monde\"", "Amina", "salut Amina", "salut \"le monde\" Amina"], [2],
     "Les arguments placés après l'image remplacent CMD, pas ENTRYPOINT. Docker lance donc ENTRYPOINT suivi des nouveaux arguments : salut Amina."),
    ("single", "Pourquoi préférer la forme exec CMD [\"prog\", \"arg\"] à la forme shell CMD prog arg ?", None,
     ["Elle est plus courte", "Le programme est le processus principal et reçoit directement les signaux comme SIGTERM",
      "Elle remplace automatiquement les variables d'environnement", "Elle est la seule acceptée par Docker"], [1],
     "La forme shell lance /bin/sh -c, qui devient le processus principal et peut ne pas transmettre SIGTERM. Avec la forme exec, votre programme est lancé directement. En contrepartie, aucune variable n'est remplacée sans shell."),
    ("multiple", "Quelles affirmations sur ARG et ENV sont exactes ?", None,
     ["ARG n'existe que pendant la construction", "ENV est visible dans les conteneurs lancés à partir de l'image",
      "--build-arg modifie une ARG, -e modifie une variable d'environnement au lancement",
      "ARG et ENV sont de bons endroits pour stocker un mot de passe"], [0, 1, 2],
     "ARG sert à paramétrer la construction, ENV est enregistrée dans l'image et visible à l'exécution. Ni l'une ni l'autre ne convient à un secret, qui resterait lisible dans l'image."),
    ("true_false", "L'instruction USER permet d'exécuter l'application avec un compte non privilégié plutôt qu'en root.", None,
     ["Vrai", "Faux"], [0],
     "Par défaut, le processus d'un conteneur tourne en root. USER change d'utilisateur pour la suite de la construction et pour l'exécution, ce qui limite les conséquences d'une faille."),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir Docker",
        "description": "Comprendre conteneurs et images, installer Docker, lancer et gérer ses premiers conteneurs.",
        "status": "published",
        "lessons": [
            ("conteneurs-et-images", "Conteneurs, images et architecture de Docker",
             "Pourquoi Docker, conteneur ou VM, image ou conteneur, installation et vérification.", M1_L1, 25),
            ("premiers-conteneurs", "Lancer vos premiers conteneurs",
             "docker run et ses options -it, -d, --name, -p, --rm ; lister, journaux, arrêt.", M1_L2, 30),
            ("images-et-registres", "Images, tags et registres",
             "Nom complet, tags et digests, couches, Docker Hub, architectures, nettoyage.", M1_L3, 25),
        ],
        "quiz": ("Quiz — Découvrir Docker", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Construire des images",
        "description": "Écrire un Dockerfile, gérer le cycle de vie des conteneurs et maîtriser les instructions essentielles.",
        "status": "published",
        "lessons": [
            ("premier-dockerfile", "Écrire votre premier Dockerfile",
             "L'API fil rouge, FROM, WORKDIR, COPY, RUN, CMD, docker build et premier lancement.", M2_L1, 30),
            ("cycle-de-vie", "Gérer le cycle de vie des conteneurs",
             "États, logs, stop et signaux, start, rm, exec et inspect.", M2_L2, 30),
            ("instructions-dockerfile", "ENTRYPOINT, CMD, ARG, ENV, LABEL et USER",
             "Arguments par défaut, forme exec ou shell, paramètres de construction, métadonnées, utilisateur.", M2_L3, 30),
        ],
        "quiz": ("Quiz — Construire des images", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Réseau, données et configuration",
        "description": "Publier des ports, relier des conteneurs, conserver les données et configurer les conteneurs.",
        "status": "published",
        "lessons": [
            ("ports-et-reseaux", "Publier des ports et relier des conteneurs",
             "Options -p et -P, localhost dans un conteneur, réseaux bridge et résolution par nom.", _m35.M3_L1, 30),
            ("volumes", "Persister les données : volumes et bind mounts",
             "Volumes nommés, montages de dossiers, lecture seule, tmpfs et sauvegarde.", _m35.M3_L2, 30),
            ("configuration", "Configurer : environnement, santé et ressources",
             "Variables et fichiers d'environnement, healthcheck, redémarrage automatique, limites.", _m35.M3_L3, 25),
        ],
        "quiz": ("Quiz — Réseau, données et configuration", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Des images pour la production",
        "description": "Exploiter le cache, réduire la taille avec les builds multi-étapes, sécuriser et publier ses images.",
        "status": "published",
        "lessons": [
            ("cache-et-couches", "Couches, cache de construction et .dockerignore",
             "Ordre des instructions, invalidation du cache, contexte allégé, cache de compilation.", _m35.M4_L1, 25),
            ("multi-stage", "Les builds multi-étapes",
             "Compiler dans une étape, livrer une image minimale FROM scratch, choisir son image de base.", _m35.M4_L2, 30),
            ("securite-publication", "Sécuriser et publier une image",
             "Utilisateur non root, conteneur en lecture seule, secrets, analyse, tags et registres.", _m35.M4_L3, 25),
        ],
        "quiz": ("Quiz — Des images pour la production", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Orchestrer avec Docker Compose",
        "description": "Décrire une application multi-conteneurs dans un fichier, la lancer, la faire évoluer et la sécuriser.",
        "status": "published",
        "lessons": [
            ("compose-premiers-pas", "Premiers pas avec Docker Compose",
             "Le fichier compose.yaml, up, ps, logs, exec, config, down et volumes.", _m35.M5_L1, 30),
            ("compose-multi-services", "Plusieurs services, dépendances et base de données",
             "Résolution par nom de service, depends_on et santé, fichier .env, exemple PostgreSQL.", _m35.M5_L2, 30),
            ("mini-projet", "Mini-projet : une application complète avec Compose",
             "Réseaux séparés, durcissement, limites, persistance, vérifications et nettoyage.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — Orchestrer avec Docker Compose", _m35.QUIZ_M5),
    },
]
