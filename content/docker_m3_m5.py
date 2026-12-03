"""Modules 3 à 5 de « Docker » (importé par content/docker.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Réseau, données et configuration
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Publier un port : les variantes de `-p`

Un conteneur a sa propre interface réseau : sans publication, ses ports ne sont pas joignables depuis votre machine. L'option `-p` (ou `--publish`) crée le pont entre un port de l'hôte et un port du conteneur.

| Option | Effet |
|---|---|
| `-p 8080:8080` | port 8080 de **toutes** les interfaces de l'hôte → port 8080 du conteneur |
| `-p 127.0.0.1:8081:8080` | seulement depuis la machine elle-même (`localhost`) |
| `-p 8080` | port de l'hôte choisi par Docker → port 8080 du conteneur |
| `-P` | publie **tous** les ports déclarés par `EXPOSE`, sur des ports choisis par Docker |

Essayons deux variantes avec l'image `smkcours-notes:1.0` du module 2 :

```bash
docker run -d --name smkcours-local -p 127.0.0.1:8081:8080 smkcours-notes:1.0
docker run -d --name smkcours-auto -P smkcours-notes:1.0
docker port smkcours-local
docker port smkcours-auto
```

```text
8080/tcp -> 127.0.0.1:8081
8080/tcp -> 0.0.0.0:32768
```

Le port choisi par Docker (ici 32768) sera sans doute différent chez vous, et une ligne `[::]` (IPv6) peut s'ajouter selon votre configuration. `curl http://localhost:8081/` répond bien `Bonjour depuis un conteneur Docker !`.

`0.0.0.0` signifie « toutes les interfaces » : le service est joignable depuis les autres machines du réseau. C'est ce qu'on veut pour un serveur web public, pas pour une base de données ou un outil d'administration.

> Sous Linux, Docker installe ses propres règles de pare-feu pour publier les ports : un port publié sur `0.0.0.0` peut rester joignable de l'extérieur même si votre pare-feu habituel (ufw, par exemple) semble le bloquer. Publiez sur `127.0.0.1` tout ce qui ne doit pas être exposé.

## Piège : `localhost` dans un conteneur

Lancez l'API normalement, puis essayez de la joindre **depuis un autre conteneur** avec `localhost`. L'API sait faire office de petit client HTTP avec `notes -get URL` (l'image ne contient pas `curl`) :

```bash
docker run -d --name smkcours-api -p 8080:8080 smkcours-notes:1.0
docker run --rm smkcours-notes:1.0 notes -get http://localhost:8080/
```

```text
Get "http://localhost:8080/": dial tcp 127.0.0.1:8080: connect: connection refused
```

Dans un conteneur, `localhost` désigne **le conteneur lui-même**, pas votre machine ni les autres conteneurs. Le second conteneur n'a aucun serveur sur son port 8080, d'où le refus de connexion. Pour qu'un conteneur en joigne un autre, il faut un réseau commun et un nom.

## Le réseau `bridge` par défaut

À l'installation, Docker crée trois réseaux : `bridge`, `host` et `none`. Sans option `--network`, un conteneur rejoint le réseau `bridge` par défaut et reçoit une adresse IP privée. Mais ce réseau historique ne propose **pas de résolution de noms** entre conteneurs :

```bash
docker run --rm smkcours-notes:1.0 notes -get http://smkcours-api:8080/
```

```text
Get "http://smkcours-api:8080/": dial tcp: lookup smkcours-api on 8.8.8.8:53: no such host
```

Le nom `smkcours-api` est inconnu (l'adresse du serveur DNS affichée dépend de votre machine). On pourrait utiliser l'adresse IP du conteneur, mais elle change à chaque recréation : ce n'est pas une solution.

## Un réseau défini par l'utilisateur

Créez votre propre réseau de type `bridge` : Docker y fournit un **DNS interne** qui résout le nom de chaque conteneur.

```bash
docker network create smkcours-reseau
docker network connect smkcours-reseau smkcours-api
docker run --rm --network smkcours-reseau smkcours-notes:1.0 notes -get http://smkcours-api:8080/
```

```text
436c722fa3ce10be3a90439837d757293008ee9c84e07e4e7203971bc79cce9f
Bonjour depuis un conteneur Docker !
```

La première ligne est l'identifiant du réseau créé. `docker network connect` ajoute un conteneur existant à un réseau (un conteneur peut appartenir à plusieurs réseaux) ; pour un nouveau conteneur, on utilise directement `--network` au lancement. Le client, placé sur le même réseau, joint l'API **par son nom**, sans connaître son adresse IP.

> Règle pratique : dès que des conteneurs doivent communiquer, créez un réseau dédié. Docker Compose (module 5) le fait automatiquement pour chaque projet.

## Un service interne, non publié

Un conteneur n'a pas besoin de publier un port pour être joint **par les autres conteneurs du même réseau** : la publication ne sert qu'à l'accès depuis l'hôte ou l'extérieur. Recréons l'API sans `-p`, uniquement sur le réseau :

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api --network smkcours-reseau smkcours-notes:1.0
docker run --rm --network smkcours-reseau smkcours-notes:1.0 notes -get http://smkcours-api:8080/sante
docker ps --filter name=smkcours --format 'table {{.Names}}\t{{.Ports}}\t{{.Networks}}'
```

```text
smkcours-api
ok
NAMES            PORTS                      NETWORKS
smkcours-auto    0.0.0.0:32768->8080/tcp    bridge
smkcours-local   127.0.0.1:8081->8080/tcp   bridge
smkcours-api     8080/tcp                   smkcours-reseau
```

La colonne `PORTS` de `smkcours-api` affiche `8080/tcp` sans flèche : le port est exposé mais **pas publié**. C'est la bonne configuration pour une base de données ou une API interne : seuls les conteneurs du réseau peuvent la joindre.

## Les alias réseau

Un conteneur peut recevoir des noms supplémentaires sur un réseau avec `--network-alias`. C'est utile pour qu'un client utilise un nom stable (`notes`, `db`…) quel que soit le nom du conteneur :

```bash
docker run -d --name smkcours-api2 --network smkcours-reseau --network-alias notes smkcours-notes:1.0
docker run --rm --network smkcours-reseau smkcours-notes:1.0 notes -get http://notes:8080/
```

```text
Bonjour depuis un conteneur Docker !
```

## Inspecter les réseaux

```bash
docker network ls --filter name=smkcours
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' smkcours-api
```

```text
NETWORK ID     NAME              DRIVER    SCOPE
436c722fa3ce   smkcours-reseau   bridge    local
172.18.0.2
```

L'identifiant et l'adresse IP varient. `docker network inspect smkcours-reseau` affiche le détail du réseau : sous-réseau, passerelle et conteneurs connectés.

## Les autres pilotes réseau

| Pilote | Usage |
|---|---|
| `bridge` | réseau privé sur une machine ; le cas général |
| `host` | le conteneur utilise directement le réseau de l'hôte, sans isolation ni `-p` (surtout utile sous Linux) |
| `none` | aucun réseau : pour un traitement qui ne doit rien contacter |
| `overlay` | réseau réparti sur plusieurs machines (Docker Swarm) |

## Nettoyage

```bash
docker rm -f smkcours-local smkcours-auto smkcours-api2 smkcours-api
docker network rm smkcours-reseau
```

```text
smkcours-local
smkcours-auto
smkcours-api2
smkcours-api
smkcours-reseau
```

Un réseau ne peut être supprimé que lorsqu'aucun conteneur n'y est plus connecté.

## À retenir

- `-p HÔTE:CONTENEUR` publie un port ; `127.0.0.1:` en limite l'accès à la machine locale ; `-P` publie les ports de `EXPOSE`.
- Dans un conteneur, `localhost` désigne le conteneur lui-même.
- Le réseau `bridge` par défaut ne résout pas les noms ; un réseau créé avec `docker network create` le fait.
- Les conteneurs d'un même réseau communiquent sans publier de port : ne publiez que ce qui doit être joint depuis l'extérieur.
- `--network-alias` donne un nom supplémentaire et stable à un conteneur.

## Exercices

### Exercice 1 — Réseau privé

Créez le réseau `smkcours-ex`, lancez-y l'API sous le nom `smkcours-ex-api` sans publier de port, puis vérifiez depuis un conteneur temporaire du même réseau que `/sante` répond. Nettoyez ensuite.

```solution-bash
docker network create smkcours-ex
docker run -d --name smkcours-ex-api --network smkcours-ex smkcours-notes:1.0
docker run --rm --network smkcours-ex smkcours-notes:1.0 notes -get http://smkcours-ex-api:8080/sante
# affiche : ok
docker rm -f smkcours-ex-api
docker network rm smkcours-ex
```

### Exercice 2 — Diagnostiquer

Une application dans le conteneur `web` doit joindre une base de données dans le conteneur `db`. Sa configuration indique `localhost:5432` et la connexion est refusée. Les deux conteneurs ont été lancés sans option `--network`. Expliquez les deux problèmes et la correction.

```solution-text
1. Dans le conteneur web, localhost désigne web lui-même : il faut utiliser le nom du conteneur, db.
2. Sans --network, les deux conteneurs sont sur le réseau bridge par défaut, qui ne résout pas les
   noms : « db » serait inconnu.
Correction : créer un réseau (docker network create), y connecter les deux conteneurs
(docker network connect ou --network au lancement) et configurer l'application avec db:5432.
Inutile de publier le port 5432 sur l'hôte : la base reste ainsi inaccessible de l'extérieur.
```

### Exercice 3 — Choisir la publication

Pour chaque service, choisissez l'option la plus adaptée : (a) un site web public sur le port 80 du serveur ; (b) une interface d'administration consultée uniquement depuis le serveur, via un tunnel SSH ; (c) une base de données utilisée seulement par l'API, dans le même réseau.

```solution-text
(a) -p 80:80 (ou -p 80:8080 si l'application écoute sur 8080 dans le conteneur) : accessible de partout.
(b) -p 127.0.0.1:9000:9000 : joignable seulement depuis la machine elle-même.
(c) Aucune option -p : l'API la joint par son nom sur le réseau commun.
```
"""

M3_L2 = r"""
## Le problème : des données éphémères

Les fichiers écrits par un conteneur vont dans sa **couche inscriptible**, qui disparaît avec lui. Vérifions-le avec l'API :

```bash
docker run -d --name smkcours-api -p 8080:8080 smkcours-notes:1.0
curl -X POST -d "Note éphémère" http://localhost:8080/notes
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 smkcours-notes:1.0
curl http://localhost:8080/notes
docker rm -f smkcours-api
```

Le premier `curl` répond `note enregistrée`, le second `(aucune note)`. C'est normal : un conteneur est conçu pour être **jetable**. On le supprime et on le recrée à chaque mise à jour de l'image. Les données qui doivent survivre (base de données, fichiers déposés par les utilisateurs) doivent donc être stockées **en dehors** de la couche inscriptible.

Docker propose trois types de montages :

| Type | Où sont les données ? | Usage typique |
|---|---|---|
| **volume** | espace géré par Docker | données d'application, bases de données |
| **bind mount** | dossier de votre choix sur l'hôte | code source en développement, fichiers de configuration |
| **tmpfs** | mémoire vive, jamais sur disque | fichiers temporaires ou sensibles |

## Les volumes nommés

Un **volume** est un espace de stockage créé et géré par Docker, indépendant de tout conteneur.

```bash
docker volume create smkcours-donnees
docker run -d --name smkcours-api -p 8080:8080 -v smkcours-donnees:/data smkcours-notes:1.0
curl -X POST -d "Note conservée dans un volume" http://localhost:8080/notes
```

```text
smkcours-donnees
note enregistrée
```

`-v smkcours-donnees:/data` monte le volume dans le dossier `/data` du conteneur, là où l'API écrit son fichier. Supprimons le conteneur, puis recréons-le avec le même volume :

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 -v smkcours-donnees:/data smkcours-notes:1.0
curl http://localhost:8080/notes
```

```text
smkcours-api
Note conservée dans un volume
```

La note a survécu au conteneur. Si le volume n'existe pas encore, `docker run -v nom:/chemin` le crée automatiquement ; `docker volume create` rend simplement l'opération explicite.

## Gérer les volumes

```bash
docker volume ls --filter name=smkcours
docker volume inspect smkcours-donnees
```

```text
DRIVER    VOLUME NAME
local     smkcours-donnees
[
    {
        "CreatedAt": "2026-12-03T14:38:51+01:00",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/smkcours-donnees/_data",
        "Name": "smkcours-donnees",
        "Options": null,
        "Scope": "local"
    }
]
```

`Mountpoint` indique où Docker stocke les fichiers sur l'hôte Linux (avec Docker Desktop, ce chemin se trouve dans la machine virtuelle et n'est pas directement accessible). Ne modifiez pas ce dossier à la main : passez par un conteneur.

Un volume utilisé par un conteneur ne peut pas être supprimé :

```bash
docker volume rm smkcours-donnees
```

```text
Error response from daemon: remove smkcours-donnees: volume is in use - [50e3d9a67294a6ba220a43c89cc70b0aa1356cd0694fdfa02557c89b0fdf6a9c]
```

Supprimez d'abord le conteneur (`docker rm -f smkcours-api`), puis le volume. Attention : `docker volume rm` détruit **définitivement** les données, et `docker volume prune` supprime tous les volumes inutilisés de la machine.

## Les bind mounts : monter un dossier de l'hôte

Un **bind mount** monte un dossier existant de votre machine dans le conteneur. Les deux côtés voient **les mêmes fichiers**, en temps réel. Depuis le dossier `smkcours/notes` :

```bash
mkdir -p donnees
docker run -d --name smkcours-api -p 8080:8080 -v "$(pwd)/donnees:/data" smkcours-notes:1.0
curl -X POST -d "Écrite depuis le conteneur" http://localhost:8080/notes
cat donnees/notes.txt
echo "Ajoutée depuis l'hôte" >> donnees/notes.txt
curl http://localhost:8080/notes
```

```text
note enregistrée
Écrite depuis le conteneur
Écrite depuis le conteneur
Ajoutée depuis l'hôte
```

La note écrite par le conteneur apparaît dans votre dossier, et la ligne ajoutée depuis l'hôte est lue par l'API. Le chemin de gauche doit être **absolu** : `$(pwd)` insère le dossier courant (sous PowerShell, utilisez `${PWD}`). Un nom sans `/` serait interprété comme un nom de volume.

Sous Linux, les fichiers créés par le conteneur appartiennent à l'utilisateur du conteneur, ici `root` :

```bash
ls -l donnees
```

```text
total 4
-rw-r--r-- 1 root root 52 Dec  3 14:39 notes.txt
```

C'est une source fréquente de problèmes de droits ; la leçon sur la sécurité y revient.

## La syntaxe `--mount` et la lecture seule

`--mount` est plus verbeuse que `-v`, mais plus explicite : chaque paramètre est nommé.

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 \
  --mount type=bind,source="$(pwd)/donnees",target=/data,readonly smkcours-notes:1.0
curl http://localhost:8080/notes
curl -X POST -d "Interdit" http://localhost:8080/notes
```

```text
smkcours-api
Écrite depuis le conteneur
Ajoutée depuis l'hôte
écriture impossible : open /data/notes.txt: read-only file system
```

Le montage en **lecture seule** (`readonly`, ou `:ro` avec `-v`) permet de fournir des fichiers (configuration, certificats) sans que le conteneur puisse les modifier.

| Syntaxe `-v` | Équivalent `--mount` |
|---|---|
| `-v smkcours-donnees:/data` | `--mount type=volume,source=smkcours-donnees,target=/data` |
| `-v "$(pwd)/donnees:/data:ro"` | `--mount type=bind,source="$(pwd)/donnees",target=/data,readonly` |

Différence notable : avec `-v`, un dossier source inexistant est créé automatiquement ; `--mount` signale une erreur, ce qui évite les fautes de frappe silencieuses.

## tmpfs : en mémoire seulement

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 --tmpfs /data smkcours-notes:1.0
curl -X POST -d "En mémoire" http://localhost:8080/notes
curl http://localhost:8080/notes
```

```text
smkcours-api
note enregistrée
En mémoire
```

Le contenu d'un tmpfs n'est jamais écrit sur le disque et disparaît à l'arrêt du conteneur (`stop` compris). Il convient aux fichiers temporaires ou sensibles. Cette option n'existe que pour les conteneurs Linux.

## Sauvegarder un volume

Pour sauvegarder un volume, on lance un conteneur temporaire qui monte **à la fois** le volume et un dossier de l'hôte, puis crée une archive avec `tar` :

```bash
docker run --rm -v smkcours-donnees:/data:ro -v "$(pwd):/sauvegarde" ubuntu:24.04 \
  tar czf /sauvegarde/donnees.tar.gz -C /data .
```

La restauration suit le même principe dans l'autre sens (`tar xzf` vers un volume monté en écriture). Arrêtez l'application avant une sauvegarde pour obtenir des fichiers cohérents ; pour une base de données, préférez son outil d'export dédié (par exemple `pg_dump` pour PostgreSQL).

## Nettoyage

```bash
docker rm -f smkcours-api
docker volume rm smkcours-donnees
```

## À retenir

- La couche inscriptible disparaît avec le conteneur : les données durables vont dans un **volume** ou un **bind mount**.
- Volume nommé : `-v nom:/chemin`, géré par Docker, idéal pour les données d'application.
- Bind mount : `-v /chemin/absolu:/chemin`, partage un dossier de l'hôte, idéal en développement.
- `:ro` ou `readonly` monte en lecture seule ; `--tmpfs` garde les données en mémoire.
- `docker volume rm` et `docker volume prune` détruisent les données : vérifiez avant de valider.

## Exercices

### Exercice 1 — Deux conteneurs, un volume

Lancez deux API (`smkcours-a` sur le port 8081, `smkcours-b` sur le port 8082) qui partagent le volume `smkcours-partage`. Ajoutez une note via la première et lisez-la via la seconde. Nettoyez ensuite (conteneurs et volume).

```solution-bash
docker run -d --name smkcours-a -p 8081:8080 -v smkcours-partage:/data smkcours-notes:1.0
docker run -d --name smkcours-b -p 8082:8080 -v smkcours-partage:/data smkcours-notes:1.0
curl -X POST -d "Partagée" http://localhost:8081/notes
curl http://localhost:8082/notes      # affiche : Partagée
docker rm -f smkcours-a smkcours-b
docker volume rm smkcours-partage
```

Un même volume peut être monté par plusieurs conteneurs. Notre API ajoute simplement des lignes à un fichier, ce qui reste sûr ici ; une vraie base de données, en revanche, ne doit jamais partager ses fichiers entre deux serveurs.

### Exercice 2 — Choisir le bon montage

Choisissez volume, bind mount ou tmpfs : (a) les fichiers d'une base PostgreSQL en production ; (b) le code source que vous modifiez dans votre éditeur et que le conteneur de développement doit voir immédiatement ; (c) un fichier de configuration `nginx.conf` à fournir au conteneur sans qu'il puisse le modifier ; (d) des fichiers temporaires contenant des données personnelles, qui ne doivent jamais être écrits sur disque.

```solution-text
(a) Volume nommé : géré par Docker, indépendant de l'arborescence de l'hôte, performant.
(b) Bind mount du dossier du projet : les modifications de l'éditeur sont visibles en temps réel.
(c) Bind mount en lecture seule (:ro ou readonly) du fichier de configuration.
(d) tmpfs : les données restent en mémoire et disparaissent à l'arrêt du conteneur.
```

### Exercice 3 — Où est passée ma note ?

Un collègue lance `docker run -d -p 8080:8080 -v donnees:/data smkcours-notes:1.0` en pensant utiliser le dossier `donnees` de son projet, mais ce dossier reste vide. Pourquoi ?

```solution-text
« donnees » ne commence pas par / (ni par ./) : Docker l'interprète comme le nom d'un volume nommé.
Il a donc créé (ou réutilisé) un volume appelé donnees, géré par Docker, et non monté le dossier du
projet. Pour un bind mount, il faut un chemin absolu : -v "$(pwd)/donnees:/data".
```
"""

M3_L3 = r"""
## Configurer sans reconstruire

Une même image doit pouvoir tourner en développement, en test et en production, avec des réglages différents (message, niveau de journalisation, adresse de la base de données…). On ne reconstruit pas l'image pour cela : on la **configure au lancement**, principalement par des **variables d'environnement**. C'est l'un des principes des applications dites « Twelve-Factor » : la configuration vit dans l'environnement, pas dans le code.

## L'option `-e`

```bash
docker run -d --name smkcours-api -p 8080:8080 \
  -e MESSAGE="Bienvenue dans la promo 2026" -e APP_VERSION=1.0 smkcours-notes:1.0
curl http://localhost:8080/
docker logs smkcours-api
```

```text
Bienvenue dans la promo 2026
API notes 1.0 à l'écoute sur le port 8080
```

Chaque `-e CLÉ=VALEUR` définit une variable (et remplace celle de l'image si elle existe). `-e CLÉ` sans valeur reprend la valeur de la variable du même nom dans votre terminal, ce qui évite d'écrire une valeur sensible dans la commande.

## Un fichier d'environnement : `--env-file`

Quand les variables se multiplient, regroupez-les dans un fichier. Créez `config.env` :

```text
# Configuration de l'API notes
MESSAGE=Bonjour depuis le fichier config.env
APP_VERSION=1.1
PORT=9000
```

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:9000 --env-file config.env smkcours-notes:1.0
curl http://localhost:8080/
docker logs smkcours-api
```

```text
smkcours-api
Bonjour depuis le fichier config.env
API notes 1.1 à l'écoute sur le port 9000
```

L'API écoute maintenant sur le port 9000 **dans le conteneur** : la publication devient donc `-p 8080:9000`. Les lignes qui commencent par `#` sont des commentaires.

> Piège : `--env-file` prend chaque valeur **telle quelle**, guillemets compris. La ligne `MESSAGE="Avec des guillemets"` donne une variable qui contient réellement les guillemets : `MESSAGE="Avec des guillemets"`. N'en mettez pas, même si la valeur contient des espaces.

## Et les secrets ?

Les variables d'environnement sont pratiques, mais pas confidentielles : elles apparaissent dans `docker inspect`, sont héritées par tous les processus du conteneur et finissent parfois dans des journaux d'erreur. Quelques règles :

- ne mettez **jamais** de secret dans le Dockerfile ni dans l'image ;
- ne versionnez **jamais** un fichier `.env` contenant des secrets (ajoutez-le au `.gitignore` et fournissez un `exemple.env` sans valeurs réelles) ;
- pour des secrets sensibles, préférez des fichiers montés en lecture seule ou les **secrets** de Docker Compose et des orchestrateurs, que l'application lit dans un fichier (souvent sous `/run/secrets/`).

## Vérifier la santé : le healthcheck

Un conteneur « en marche » n'est pas forcément **fonctionnel** : l'application peut être bloquée ou ne pas répondre. Un **healthcheck** est une commande que Docker exécute périodiquement **dans** le conteneur ; un code de sortie 0 signifie « en bonne santé ». Notre API fournit pour cela `/sante` et le client `notes -get` :

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 \
  --health-cmd "notes -get http://127.0.0.1:8080/sante" \
  --health-interval 5s --health-timeout 2s --health-retries 3 smkcours-notes:1.0
docker ps --filter name=smkcours-api --format '{{.Names}}  {{.Status}}'
```

```text
smkcours-api
smkcours-api  Up Less than a second (health: starting)
```

Quelques secondes plus tard :

```text
smkcours-api  Up 7 seconds (healthy)
```

| Option | Rôle |
|---|---|
| `--health-cmd` | commande à exécuter (elle doit exister dans l'image) |
| `--health-interval` | délai entre deux vérifications |
| `--health-timeout` | durée maximale d'une vérification |
| `--health-retries` | nombre d'échecs consécutifs avant l'état `unhealthy` |
| `--health-start-period` | délai de grâce au démarrage, pendant lequel les échecs ne comptent pas |

L'historique des vérifications se lit avec `docker inspect` :

```bash
docker inspect -f '{{.State.Health.Status}}' smkcours-api
```

```text
healthy
```

Si la vérification échoue (ici, on interroge volontairement un mauvais port), l'état passe à `unhealthy` :

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api --health-cmd "notes -get http://127.0.0.1:9999/sante" \
  --health-interval 2s --health-retries 2 smkcours-notes:1.0
docker ps --filter name=smkcours-api --format '{{.Names}}  {{.Status}}'
docker inspect -f '{{(index .State.Health.Log 0).ExitCode}} {{(index .State.Health.Log 0).Output}}' smkcours-api
```

```text
smkcours-api
smkcours-api  Up 8 seconds (unhealthy)
1 Get "http://127.0.0.1:9999/sante": dial tcp 127.0.0.1:9999: connect: connection refused
```

> Docker seul ne redémarre **pas** un conteneur `unhealthy` : l'état sert d'information, en particulier à Docker Compose (module 5) et aux orchestrateurs. On peut aussi déclarer le healthcheck directement dans l'image avec l'instruction `HEALTHCHECK` (module 4).

## Redémarrer automatiquement

L'option `--restart` indique ce que Docker doit faire quand le processus principal s'arrête :

| Politique | Comportement |
|---|---|
| `no` | jamais (par défaut) |
| `on-failure[:N]` | seulement si le code de sortie n'est pas 0, éventuellement N fois au plus |
| `always` | toujours, y compris au redémarrage du démon Docker |
| `unless-stopped` | toujours, sauf si vous l'avez arrêté vous-même avec `docker stop` |

`unless-stopped` est un bon choix pour un service sur un serveur : il redémarre après un plantage ou un redémarrage de la machine, mais respecte un arrêt volontaire.

## Limiter les ressources

Sans limite, un conteneur peut consommer toute la mémoire et tout le processeur de la machine. Fixez des plafonds :

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api --memory 128m --cpus 0.5 --restart unless-stopped smkcours-notes:1.0
docker inspect -f '{{.HostConfig.Memory}} {{.HostConfig.NanoCpus}} {{.HostConfig.RestartPolicy.Name}}' smkcours-api
```

```text
smkcours-api
134217728 500000000 unless-stopped
```

`--memory 128m` correspond à 134 217 728 octets (128 × 1 024 × 1 024) ; un conteneur qui dépasse sa limite de mémoire est arrêté par le noyau. `--cpus 0.5` autorise au plus la moitié d'un cœur (Docker l'enregistre en milliardièmes de processeur). `docker stats` affiche la consommation en direct ; `--no-stream` en donne une seule mesure :

```bash
docker stats --no-stream --format 'table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}' smkcours-api
```

```text
NAME           CPU %     MEM USAGE / LIMIT
smkcours-api   0.00%     1.355MiB / 128MiB
```

Les valeurs mesurées varient d'une machine et d'un instant à l'autre. Nettoyez ensuite avec `docker rm -f smkcours-api`.

## À retenir

- On configure une image au lancement avec `-e CLÉ=VALEUR` ou `--env-file fichier`, sans la reconstruire.
- `--env-file` ne retire pas les guillemets ; les variables d'environnement ne sont pas un coffre-fort à secrets.
- Un **healthcheck** vérifie périodiquement que l'application répond : états `starting`, `healthy`, `unhealthy`.
- `--restart unless-stopped` relance un service après un plantage ou un redémarrage de la machine.
- `--memory` et `--cpus` plafonnent les ressources d'un conteneur.

## Exercices

### Exercice 1 — Configuration de recette

Créez un fichier `recette.env` qui fixe le message `Environnement de recette` et la version `1.2`, puis lancez l'API `smkcours-recette` sur le port 8083 avec ce fichier. Vérifiez le message et le journal de démarrage.

```solution-bash
cat > recette.env <<'EOF'
MESSAGE=Environnement de recette
APP_VERSION=1.2
EOF
docker run -d --name smkcours-recette -p 8083:8080 --env-file recette.env smkcours-notes:1.0
curl http://localhost:8083/          # Environnement de recette
docker logs smkcours-recette         # API notes 1.2 à l'écoute sur le port 8080
docker rm -f smkcours-recette
```

### Exercice 2 — Un service robuste

Écrivez une commande qui lance l'API `smkcours-prod` en arrière-plan sur le port 8080 avec : un volume `smkcours-prod-donnees`, un healthcheck toutes les 10 secondes, un redémarrage automatique sauf arrêt volontaire, 256 Mo de mémoire et un cœur au maximum.

```solution-bash
docker run -d --name smkcours-prod -p 8080:8080 \
  -v smkcours-prod-donnees:/data \
  --health-cmd "notes -get http://127.0.0.1:8080/sante" --health-interval 10s \
  --restart unless-stopped --memory 256m --cpus 1 \
  smkcours-notes:1.0
```

### Exercice 3 — Healthy ou pas ?

Le healthcheck d'un conteneur est `curl -f http://localhost/` et il reste `unhealthy`, alors que le site répond parfaitement depuis votre navigateur. Donnez deux causes possibles.

```solution-text
1. curl n'est pas installé dans l'image : la commande échoue avec « executable file not found ».
   (C'est pour cela que notre API embarque son propre client, notes -get.)
2. L'application n'écoute pas sur le port 80 dans le conteneur (par exemple sur 8080) : le navigateur
   passe par le port publié, alors que le healthcheck, exécuté DANS le conteneur, interroge le port 80.
Autres pistes : délai --health-timeout trop court, ou URL qui renvoie une erreur (curl -f échoue
alors sur un code HTTP 4xx ou 5xx).
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Des images pour la production
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le cache de construction

Chaque instruction d'un Dockerfile produit une étape, et Docker garde le résultat de chaque étape en **cache**. Lors d'une reconstruction, il réutilise une étape si :

1. l'instruction est identique à celle de la construction précédente ;
2. pour `COPY` et `ADD`, le **contenu** des fichiers copiés n'a pas changé ;
3. toutes les étapes précédentes ont elles-mêmes été réutilisées.

La troisième règle est la plus importante : **dès qu'une étape est invalidée, toutes les suivantes sont refaites**. L'ordre des instructions détermine donc la vitesse de vos constructions.

## Ordonner les instructions : du plus stable au plus changeant

Voici une version améliorée de notre Dockerfile, `smkcours-notes:1.1` :

```dockerfile
FROM golang:1.24
WORKDIR /src
COPY go.mod ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o /usr/local/bin/notes .
EXPOSE 8080
CMD ["notes"]
```

On copie d'abord **la liste des dépendances** (`go.mod`), on télécharge les dépendances, puis seulement on copie le code. Notre API n'a aucune dépendance externe (Go affiche d'ailleurs `go: no module dependencies to download`), mais le schéma est universel :

| Langage | D'abord | Puis |
|---|---|---|
| Go | `COPY go.mod go.sum ./` + `RUN go mod download` | `COPY . .` + `RUN go build …` |
| Python | `COPY requirements.txt .` + `RUN pip install -r requirements.txt` | `COPY . .` |
| Node.js | `COPY package*.json ./` + `RUN npm ci` | `COPY . .` |

Vous modifiez votre code bien plus souvent que vos dépendances : avec cet ordre, l'installation des dépendances, souvent longue, reste en cache.

## Observer le cache

L'option `--progress=plain` affiche le détail de chaque étape. Construisons deux fois de suite sans rien changer ; voici un extrait de la seconde construction :

```bash
docker build --progress=plain -t smkcours-notes:1.1 .
```

```text
#6 [2/6] WORKDIR /src
#6 CACHED
#7 [3/6] COPY go.mod ./
#7 CACHED
#8 [4/6] RUN go mod download
#8 CACHED
#9 [5/6] COPY . .
#9 CACHED
#10 [6/6] RUN CGO_ENABLED=0 go build -o /usr/local/bin/notes .
#10 CACHED
```

Tout est `CACHED` : la construction est quasi instantanée. Modifions maintenant une ligne de `main.go` et reconstruisons (extrait) :

```text
#6 [2/6] WORKDIR /src
#6 CACHED
#7 [3/6] COPY go.mod ./
#7 CACHED
#8 [4/6] RUN go mod download
#8 CACHED
#9 [5/6] COPY . .
#9 DONE 0.2s
#10 [6/6] RUN CGO_ENABLED=0 go build -o /usr/local/bin/notes .
#10 DONE 32.5s
```

Les étapes avant `COPY . .` restent en cache ; à partir de la copie du code modifié, tout est refait. Les numéros d'étapes et les durées varient d'une machine à l'autre. Si `COPY . .` avait été placé avant `RUN go mod download`, chaque modification du code aurait aussi relancé le téléchargement des dépendances.

## Le fichier `.dockerignore`

`COPY . .` copie **tout** le contexte : y compris des fichiers inutiles (dépôt Git, données locales) ou dangereux (fichiers `.env` contenant des secrets). Le fichier `.dockerignore`, placé à la racine du contexte, exclut des fichiers, sur le modèle de `.gitignore` :

```text
donnees/
*.env
.git
Dockerfile
```

Trois bénéfices :

1. **sécurité** : les secrets locaux n'entrent pas dans l'image ;
2. **cache** : modifier un fichier ignoré n'invalide plus `COPY . .` ;
3. **vitesse** : un contexte plus petit est envoyé plus vite au démon (pensez aux dossiers `node_modules` ou `.venv`, souvent volumineux).

## Moins de couches inutiles avec `RUN`

Chaque `RUN` crée une couche. Un fichier supprimé dans une couche ultérieure **reste présent** dans la couche où il a été créé : l'image ne rétrécit pas. Regroupez donc dans un même `RUN` l'installation et le nettoyage :

```dockerfile
# À éviter : le cache d'apt reste dans la première couche
RUN apt-get update
RUN apt-get install -y curl
RUN rm -rf /var/lib/apt/lists/*

# Préférable : une seule couche, déjà nettoyée
RUN apt-get update \
 && apt-get install -y --no-install-recommends curl \
 && rm -rf /var/lib/apt/lists/*
```

Regrouper `apt-get update` et `apt-get install` évite aussi un piège de cache : un `RUN apt-get update` seul, mis en cache, ne serait plus jamais réexécuté, et l'installation utiliserait une liste de paquets périmée.

## Le cache de compilation : `RUN --mount=type=cache`

Même en cache, une modification du code relance la compilation **complète** (environ 30 secondes sur la machine de rédaction). Le moteur de construction BuildKit, utilisé par défaut, peut conserver un dossier de cache **entre** les constructions, sans qu'il fasse partie de l'image :

```dockerfile
RUN --mount=type=cache,target=/root/.cache/go-build \
    CGO_ENABLED=0 go build -o /usr/local/bin/notes .
```

`/root/.cache/go-build` est le dossier où Go garde ses résultats de compilation. Après une modification de `main.go`, la reconstruction n'a plus pris qu'environ une seconde sur la même machine. Le même mécanisme existe pour les autres langages (par exemple `target=/root/.cache/pip` pour pip ou `target=/root/.npm` pour npm).

## Forcer une reconstruction

| Option | Effet |
|---|---|
| `--no-cache` | ignore tout le cache et refait chaque étape |
| `--pull` | vérifie s'il existe une version plus récente de l'image de base (`FROM`) |

Utilisez-les ensemble, régulièrement, pour intégrer les correctifs de sécurité de l'image de base : sinon le cache peut réutiliser indéfiniment une ancienne version.

## À retenir

- Une étape est réutilisée si son instruction et ses fichiers sont inchangés **et** si toutes les étapes précédentes l'ont été.
- Copiez les fichiers de dépendances et installez-les **avant** de copier le code.
- `.dockerignore` exclut les fichiers inutiles ou secrets du contexte et protège le cache.
- Un fichier supprimé dans un `RUN` ultérieur occupe toujours de la place : nettoyez dans le même `RUN`.
- `RUN --mount=type=cache` accélère les compilations ; `--no-cache --pull` rafraîchit tout.

## Exercices

### Exercice 1 — Réordonner

Réorganisez ce Dockerfile Node.js pour que modifier `server.js` ne relance pas `npm ci`.

```dockerfile
FROM node:22-slim
WORKDIR /app
COPY . .
RUN npm ci --omit=dev
CMD ["node", "server.js"]
```

```solution-dockerfile
FROM node:22-slim
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY . .
CMD ["node", "server.js"]
```

Les dépendances ne sont réinstallées que si `package.json` ou `package-lock.json` changent. Ajoutez aussi `node_modules` au `.dockerignore`, pour ne pas écraser les dépendances installées dans l'image avec celles de votre machine.

### Exercice 2 — Prévoir le cache

Avec le Dockerfile 1.1 de la leçon, vous modifiez uniquement le fichier `README.md` du dossier (non listé dans `.dockerignore`), puis vous reconstruisez. Quelles étapes sont refaites ? Comment l'éviter ?

```solution-text
README.md fait partie du contexte et de COPY . . : son contenu a changé, donc l'étape COPY . . est
invalidée, ainsi que toutes les suivantes (la compilation). WORKDIR, COPY go.mod et go mod download
restent en cache. Pour l'éviter, ajoutez README.md (ou *.md) au .dockerignore.
```

### Exercice 3 — Une image qui ne rétrécit pas

Un collègue ajoute `RUN rm -rf /tmp/archive.tar` à la fin de son Dockerfile pour supprimer une archive de 300 Mo copiée plus haut avec `COPY archive.tar /tmp/`. L'image fait toujours 300 Mo de plus. Pourquoi, et que proposer ?

```solution-text
Les couches sont empilées : la couche créée par COPY contient toujours l'archive, la suppression ne
fait qu'ajouter une couche qui la masque. Il faut que l'archive n'entre jamais dans l'image finale :
la traiter dans un même RUN (télécharger, extraire et supprimer dans une seule instruction), utiliser
un montage temporaire (RUN --mount=type=bind,…) ou un build multi-étapes (leçon suivante), qui ne
copie dans l'image finale que le résultat utile.
```
"""

M4_L2 = r"""
## Le problème : des outils de construction en production

Notre image `smkcours-notes:1.1` contient le compilateur Go, le code source, les caches… alors que l'application n'a besoin, pour **s'exécuter**, que de son fichier exécutable. Résultat : une image de plusieurs centaines de mégaoctets, plus lente à télécharger, et une **surface d'attaque** inutile (chaque outil présent peut contenir une faille exploitable).

Le **build multi-étapes** (*multi-stage build*) résout ce problème : un même Dockerfile contient plusieurs `FROM`. Les premières étapes **construisent**, la dernière **livre**, en ne copiant que le strict nécessaire.

## Le Dockerfile multi-étapes de l'API

```dockerfile
# Étape 1 : compilation
FROM golang:1.24 AS build
WORKDIR /src
COPY go.mod ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -ldflags="-s -w" -o /out/notes . \
 && mkdir /out/data

# Étape 2 : image finale minimale
FROM scratch
COPY --from=build /out/notes /notes
COPY --from=build --chown=65534:65534 /out/data /data
USER 65534:65534
ENV DATA_DIR=/data
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
  CMD ["/notes", "-get", "http://127.0.0.1:8080/sante"]
ENTRYPOINT ["/notes"]
```

Les nouveautés :

| Élément | Rôle |
|---|---|
| `FROM … AS build` | nomme l'étape pour pouvoir y faire référence |
| `-ldflags="-s -w"` | retire les informations de débogage : exécutable plus petit |
| `mkdir /out/data` | prépare le dossier des données (l'image finale n'aura pas de `mkdir`) |
| `FROM scratch` | part d'une image **vide** : aucun fichier, aucun shell |
| `COPY --from=build` | copie un fichier depuis l'étape `build`, et non depuis le contexte |
| `--chown=65534:65534` | donne le dossier à l'utilisateur non privilégié |
| `HEALTHCHECK` | inscrit le healthcheck dans l'image elle-même |
| `ENTRYPOINT ["/notes"]` | l'image est « le programme notes » |

`scratch` est possible ici parce que l'exécutable est **statique** (`CGO_ENABLED=0`) : il ne dépend d'aucune bibliothèque du système. L'utilisateur est indiqué par son numéro (65534, traditionnellement `nobody`), car `scratch` ne contient même pas de fichier `/etc/passwd`.

## Construire et comparer

```bash
docker build -t smkcours-notes:2.0 .
```

La sortie montre les étapes préfixées par leur nom, `[build 2/6] WORKDIR /src`… puis `[stage-1 1/2] COPY --from=build /out/notes /notes` et `[stage-1 2/2] COPY --from=build --chown=65534:65534 /out/data /data` : la dernière étape, sans nom, s'appelle `stage-1`.

```bash
docker image ls smkcours-notes:2.0
```

```text
IMAGE                ID             DISK USAGE   CONTENT SIZE   EXTRA
smkcours-notes:2.0   e97454b2a3d3       8.64MB         2.58MB
```

Moins de 9 Mo sur le disque, contre plusieurs centaines pour la version 1.x : seules les couches de la **dernière étape** composent l'image finale. Les tailles exactes dépendent de la version de Go et de Docker (et les colonnes de l'affichage, de la version de Docker). `docker history` confirme qu'il ne reste que nos instructions :

```bash
docker history smkcours-notes:2.0
```

```text
IMAGE          CREATED          CREATED BY                                      SIZE      COMMENT
e97454b2a3d3   13 seconds ago   ENTRYPOINT ["/notes"]                           0B        buildkit.dockerfile.v0
<missing>      13 seconds ago   HEALTHCHECK {Test:[CMD /notes -get http://12…   0B        buildkit.dockerfile.v0
<missing>      13 seconds ago   EXPOSE [8080/tcp]                               0B        buildkit.dockerfile.v0
<missing>      13 seconds ago   ENV DATA_DIR=/data                              0B        buildkit.dockerfile.v0
<missing>      13 seconds ago   USER 65534:65534                                0B        buildkit.dockerfile.v0
<missing>      13 seconds ago   COPY --chown=65534:65534 /out/data /data # b…   8.19kB    buildkit.dockerfile.v0
<missing>      13 seconds ago   COPY /out/notes /notes # buildkit               6.05MB    buildkit.dockerfile.v0
```

L'exécutable pèse environ 6 Mo ; les instructions de configuration (`ENV`, `USER`…) ne créent que des métadonnées, de taille nulle.

## Lancer l'image 2.0

```bash
docker run -d --name smkcours-api -p 8080:8080 -v smkcours-donnees:/data smkcours-notes:2.0
curl http://localhost:8080/
curl -X POST -d "Image de production" http://localhost:8080/notes
curl http://localhost:8080/notes
```

```text
Bonjour depuis un conteneur Docker !
note enregistrée
Image de production
```

Le volume `smkcours-donnees` est créé automatiquement. Comme il est **vide**, Docker l'initialise avec le contenu du dossier `/data` de l'image, **propriétaire compris** : l'utilisateur 65534 peut donc y écrire.

Grâce à l'instruction `HEALTHCHECK`, l'état de santé est suivi sans aucune option au lancement ; une dizaine de secondes plus tard :

```bash
docker ps --filter name=smkcours-api --format '{{.Names}}  {{.Image}}  {{.Status}}'
```

```text
smkcours-api  smkcours-notes:2.0  Up 12 seconds (healthy)
```

## Une image sans shell

La contrepartie de `scratch` : il n'y a **rien** d'autre que votre programme.

```bash
docker exec smkcours-api sh
```

```text
OCI runtime exec failed: exec failed: unable to start container process: exec: "sh": executable file not found in $PATH
```

Seul notre exécutable est disponible, ce qui suffit pour un diagnostic simple :

```bash
docker exec smkcours-api /notes -get http://127.0.0.1:8080/sante
```

```text
ok
```

Pour un diagnostic plus poussé, on lance un conteneur d'outils **à côté** (sur le même réseau, ou partageant l'espace réseau du conteneur avec `--network container:smkcours-api`), plutôt que d'alourdir l'image de production.

Enfin, avec `ENTRYPOINT ["/notes"]`, les arguments de `docker run` sont transmis au programme : `docker run --rm --network … smkcours-notes:2.0 -get http://…` utilise l'image comme simple client HTTP.

## Construire une seule étape : `--target`

`--target` arrête la construction à une étape donnée, par exemple pour inspecter le résultat de la compilation ou lancer des tests :

```bash
docker build --target build -t smkcours-notes:build .
docker run --rm smkcours-notes:build ls /out
```

```text
data
notes
```

## Choisir l'image de la dernière étape

| Image finale | Contenu | Pour quels programmes ? |
|---|---|---|
| `scratch` | rien | exécutables statiques (Go, Rust compilé en statique) |
| images « distroless » | bibliothèques d'exécution, certificats, sans shell ni gestionnaire de paquets | Go, Java, Python, Node.js… selon la variante |
| `alpine` | système minimal avec shell (musl) | quand un shell et quelques outils sont utiles |
| `-slim` (Debian) | système réduit avec shell (glibc) | la plupart des langages interprétés |

Pour un langage interprété, le multi-étapes reste utile : on installe les outils de compilation (compilateur C pour certaines dépendances, par exemple) dans la première étape, puis on ne copie que les dépendances installées. Exemple en Python :

```dockerfile
FROM python:3.12-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=build /install /usr/local
COPY . .
USER nobody
CMD ["python", "app.py"]
```

> Pensez aux **certificats** : un programme qui appelle des API en HTTPS a besoin des certificats racines (`/etc/ssl/certs/`). L'image `scratch` n'en contient pas : copiez-les depuis l'étape de construction ou choisissez une image distroless qui les inclut. Notre API, qui ne fait que de l'HTTP local, n'en a pas besoin.

## À retenir

- Un build multi-étapes enchaîne plusieurs `FROM` ; seule la **dernière** étape forme l'image finale.
- `COPY --from=étape` récupère un fichier construit dans une étape précédente.
- `FROM scratch` donne une image vide, idéale pour un exécutable statique : petite et sans outils exploitables.
- Sans shell, le diagnostic passe par le programme lui-même ou par un conteneur d'outils à côté.
- `--target` construit une étape intermédiaire ; choisissez l'image finale (scratch, distroless, alpine, slim) selon les besoins du programme.

## Exercices

### Exercice 1 — Lire un Dockerfile multi-étapes

Dans le Dockerfile de l'API 2.0, citez trois éléments présents dans l'étape `build` qui ne se retrouvent pas dans l'image finale, puis expliquez pourquoi le dossier `/data` est créé dans l'étape `build`.

```solution-text
Absents de l'image finale : le compilateur Go (et toute l'image golang), le code source dans /src,
le fichier go.mod, les caches de compilation, le shell et les outils système.
Le dossier /data est créé dans l'étape build parce que l'image finale part de scratch : elle n'a ni
shell ni commande mkdir, donc aucune instruction RUN n'y est possible. On crée le dossier là où les
outils existent, puis on le copie avec le bon propriétaire (--chown=65534:65534).
```

### Exercice 2 — Version distroless

Adaptez la dernière étape pour utiliser une image distroless statique (`gcr.io/distroless/static-debian12:nonroot`), qui fournit déjà un utilisateur non privilégié et les certificats racines.

```solution-dockerfile
FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=build /out/notes /notes
COPY --from=build --chown=nonroot:nonroot /out/data /data
ENV DATA_DIR=/data
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
  CMD ["/notes", "-get", "http://127.0.0.1:8080/sante"]
ENTRYPOINT ["/notes"]
```

Le tag `nonroot` exécute déjà le conteneur avec un utilisateur non privilégié : `USER` n'est plus nécessaire. Vérifiez sur la page de l'image le nom exact des tags disponibles, qui évoluent avec les versions de Debian.

### Exercice 3 — Pourquoi ça ne démarre pas ?

Un collègue retire `CGO_ENABLED=0` de la compilation et garde `FROM scratch`. Le conteneur s'arrête aussitôt avec une erreur du type `no such file or directory`, alors que `/notes` est bien présent. Expliquez.

```solution-text
Sans CGO_ENABLED=0, Go peut produire un exécutable dynamique, qui dépend de la bibliothèque C
(glibc) et de son chargeur (par exemple /lib64/ld-linux-x86-64.so.2). L'image scratch ne contient
aucun de ces fichiers : le noyau ne trouve pas le chargeur indiqué dans l'exécutable et renvoie
« no such file or directory », ce qui est trompeur puisque /notes existe. Solutions : remettre
CGO_ENABLED=0 (exécutable statique) ou choisir une image finale qui contient la glibc
(distroless « base », debian slim).
```
"""

M4_L3 = r"""
## Ne pas exécuter en root

L'image 2.0 tourne avec l'utilisateur 65534. `docker top` montre les processus d'un conteneur vus depuis l'hôte, avec leur utilisateur :

```bash
docker top smkcours-api
```

```text
UID                 PID                 PPID                C                   STIME               TTY                 TIME                CMD
nobody              2969                2944                2                   14:42               ?                   00:00:00            /notes
```

Le processus s'exécute en `nobody` (les numéros et l'heure varient). Si une faille permettait de prendre le contrôle de l'API, l'attaquant n'aurait pas les droits d'administration, ni dans le conteneur ni sur les fichiers montés.

Revers de la médaille : un utilisateur non root ne peut écrire que là où il en a le droit. Avec un **bind mount** d'un dossier appartenant à `root` sur l'hôte, l'écriture échoue :

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 -v "$(pwd)/donnees:/data" smkcours-notes:2.0
curl -X POST -d "test" http://localhost:8080/notes
```

```text
smkcours-api
écriture impossible : open /data/notes.txt: permission denied
```

Solutions : utiliser un **volume nommé** (initialisé avec le bon propriétaire, comme à la leçon précédente), ou donner le dossier de l'hôte à l'utilisateur du conteneur (`sudo chown 65534:65534 donnees` sous Linux). Ne revenez pas à `root` pour contourner le problème.

## Réduire les privilèges au lancement

Plusieurs options de `docker run` durcissent un conteneur :

| Option | Effet |
|---|---|
| `--read-only` | système de fichiers du conteneur en lecture seule (seuls les volumes et tmpfs sont inscriptibles) |
| `--cap-drop ALL` | retire toutes les *capabilities* Linux, ces privilèges fins que root possède (modifier le réseau, changer le propriétaire des fichiers…) |
| `--security-opt no-new-privileges` | interdit au processus d'acquérir de nouveaux privilèges (par exemple via un programme setuid) |
| `--memory`, `--cpus` | limitent la consommation (module 3) |

```bash
docker rm -f smkcours-api
docker run -d --name smkcours-api -p 8080:8080 \
  --read-only --cap-drop ALL --security-opt no-new-privileges \
  -v smkcours-donnees:/data smkcours-notes:2.0
curl -X POST -d "Conteneur durci" http://localhost:8080/notes
curl http://localhost:8080/notes
```

```text
smkcours-api
note enregistrée
Image de production
Conteneur durci
```

L'API fonctionne normalement : elle n'écrit que dans son volume. Un attaquant, lui, ne pourrait ni modifier l'exécutable ni déposer de fichier ailleurs. Si une application a besoin d'un dossier temporaire inscriptible, ajoutez `--tmpfs /tmp`. N'utilisez jamais `--privileged`, qui donne au conteneur un accès quasi complet à l'hôte, sauf besoin très particulier et parfaitement compris.

## Les secrets pendant la construction

Il arrive qu'une construction ait besoin d'un secret, par exemple un jeton pour télécharger une dépendance privée. Ni `ARG`, ni `ENV`, ni `COPY` ne conviennent : le secret resterait dans l'image ou son historique. BuildKit fournit des **montages de secrets**, visibles uniquement pendant l'instruction `RUN` concernée :

```dockerfile
RUN --mount=type=secret,id=jeton \
    JETON="$(cat /run/secrets/jeton)" ./telecharger-dependances.sh
```

```bash
docker build --secret id=jeton,src=./jeton.txt -t smkcours-app .
```

Le fichier `jeton.txt` (exclu du contexte par `.dockerignore` et du dépôt par `.gitignore`) est monté sous `/run/secrets/jeton` le temps de l'instruction, sans jamais être écrit dans une couche.

## Analyser les vulnérabilités

Une image hérite des failles connues de tout ce qu'elle contient : paquets du système de base, bibliothèques, environnement d'exécution. Des **scanners** comparent ce contenu aux bases de vulnérabilités publiques (CVE) : Docker Scout (intégré à Docker Desktop et à la ligne de commande), Trivy ou Grype, entre autres. Les commandes et les offres évoluent ; consultez la documentation de l'outil choisi.

Les bonnes habitudes comptent davantage que l'outil :

- partir d'images officielles, petites et récentes ; moins de contenu signifie moins de failles possibles ;
- reconstruire régulièrement avec `--pull` pour intégrer les correctifs de l'image de base ;
- intégrer l'analyse dans l'intégration continue, pour être prévenu automatiquement.

## Nommer et publier une image

Pour partager une image, on la **pousse** (*push*) vers un registre. Son nom doit alors indiquer le registre et l'espace de noms. `docker tag` ajoute un nom à une image existante, sans la copier :

```bash
docker tag smkcours-notes:2.0 registry.exemple.fr/smkcours/notes:2.0
docker image ls --format '{{.Repository}}:{{.Tag}} {{.ID}}' | grep -E 'smkcours-notes:2.0|exemple'
```

```text
smkcours-notes:2.0 e97454b2a3d3
registry.exemple.fr/smkcours/notes:2.0 e97454b2a3d3
```

Les deux noms désignent la même image : même identifiant. La publication se fait ensuite en deux commandes :

```bash
docker login registry.exemple.fr
docker push registry.exemple.fr/smkcours/notes:2.0
```

Pour Docker Hub, le nom prend la forme `utilisateur/depot:tag` (par exemple `amina/notes:2.0`) ; pour GitHub Container Registry, `ghcr.io/utilisateur/depot:tag`. `docker login` enregistre vos identifiants localement : sur une machine partagée, pensez à `docker logout`, et préférez des **jetons d'accès** à votre mot de passe.

## Une stratégie de tags

| Tag | Usage |
|---|---|
| `2.0.1` | version précise, **jamais réutilisée** pour un autre contenu |
| `2.0`, `2` | déplacés vers la dernière version correspondante |
| identifiant de commit Git (`a1b2c3d`) | traçabilité exacte entre le code et l'image |
| `latest` | facultatif, à ne pas utiliser pour déployer |

En production, déployez une version précise (ou un digest) : vous savez exactement ce qui tourne, et revenir en arrière consiste à redéployer le tag précédent.

## Transporter une image sans registre

`docker save` exporte une image dans une archive, `docker load` l'importe sur une autre machine, ce qui est utile pour un serveur sans accès à Internet :

```bash
docker save -o smkcours-notes-2.0.tar smkcours-notes:2.0
docker load -i smkcours-notes-2.0.tar
```

```text
Loaded image: smkcours-notes:2.0
```

L'archive de notre image fait environ 2,5 Mo. Nettoyez ensuite l'étiquette d'exemple et le conteneur :

```bash
docker image rm registry.exemple.fr/smkcours/notes:2.0
docker rm -f smkcours-api
```

`docker image rm` sur un **nom** supplémentaire retire seulement cette étiquette (`Untagged: …`) : l'image reste disponible sous `smkcours-notes:2.0`.

## Liste de contrôle d'une image de production

- version de l'image de base fixée, image officielle et minimale ;
- build multi-étapes, `.dockerignore` à jour ;
- aucun secret dans l'image (ni `ARG`, ni `ENV`, ni fichier copié) ;
- utilisateur non root (`USER`) ;
- `HEALTHCHECK` défini ; journaux sur la sortie standard ; arrêt propre sur SIGTERM ;
- tag de version précis ; analyse de vulnérabilités ; reconstruction régulière.

## À retenir

- Exécutez l'application avec un utilisateur non root ; réglez les droits des dossiers montés en conséquence.
- `--read-only`, `--cap-drop ALL` et `--security-opt no-new-privileges` limitent ce qu'un attaquant pourrait faire ; évitez `--privileged`.
- Les secrets de construction passent par `RUN --mount=type=secret`, jamais par l'image.
- `docker tag` ajoute un nom ; `docker login` puis `docker push` publient vers un registre.
- Déployez des tags de version précis ; `docker save`/`docker load` transportent une image sans registre.

## Exercices

### Exercice 1 — Publier sur Docker Hub

Votre compte Docker Hub s'appelle `amina`. Écrivez les commandes qui publient l'image `smkcours-notes:2.0` sous les tags `2.0.0` et `2.0` du dépôt `notes`.

```solution-bash
docker tag smkcours-notes:2.0 amina/notes:2.0.0
docker tag smkcours-notes:2.0 amina/notes:2.0
docker login
docker push amina/notes:2.0.0
docker push amina/notes:2.0
```

Le second envoi est très rapide : les couches sont déjà sur le registre, seul le nouveau tag est ajouté.

### Exercice 2 — Durcir un lancement

Écrivez la commande qui lance l'API 2.0 sous le nom `smkcours-durci`, port 8084, avec le volume `smkcours-donnees`, système de fichiers en lecture seule, sans capabilities, sans acquisition de privilèges, 64 Mo de mémoire maximum et redémarrage automatique sauf arrêt volontaire.

```solution-bash
docker run -d --name smkcours-durci -p 8084:8080 \
  -v smkcours-donnees:/data \
  --read-only --cap-drop ALL --security-opt no-new-privileges \
  --memory 64m --restart unless-stopped \
  smkcours-notes:2.0
```

### Exercice 3 — Trouver les fuites

Relevez les problèmes de sécurité de ce Dockerfile.

```dockerfile
FROM node:latest
COPY . /app
WORKDIR /app
ARG NPM_TOKEN
RUN echo "//registry.npmjs.org/:_authToken=${NPM_TOKEN}" > .npmrc && npm ci
CMD node server.js
```

```solution-text
- node:latest : version non fixée et image complète, plus grosse et plus exposée qu'une variante slim.
- COPY . /app sans .dockerignore : risque de copier .env, .git, des clés, le node_modules local…
- Le jeton NPM passé par ARG est visible dans l'historique de l'image (docker history), et le fichier
  .npmrc qui le contient reste dans la couche créée par RUN : il faut un montage de secret
  (RUN --mount=type=secret,id=npmrc,target=/app/.npmrc npm ci).
- Le conteneur tourne en root : ajouter USER node (utilisateur fourni par l'image officielle node).
- Forme shell de CMD : préférer CMD ["node", "server.js"] pour que SIGTERM atteigne Node.js.
- Bonus : copier package*.json et lancer npm ci avant COPY . . pour profiter du cache.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Orchestrer avec Docker Compose
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi Compose ?

Les commandes `docker run` des modules précédents s'allongent vite : nom, ports, volume, variables, healthcheck, limites… Et une vraie application compte plusieurs conteneurs (une API, une interface web, une base de données), avec leurs réseaux et leurs volumes. Les retaper à la main est fastidieux et source d'erreurs.

**Docker Compose** décrit toute l'application dans **un fichier YAML**, versionné avec le code, et la pilote avec quelques commandes : `up` pour tout créer et démarrer, `down` pour tout arrêter et supprimer.

Compose est intégré à la ligne de commande sous la forme `docker compose` (avec une espace). L'ancien outil séparé `docker-compose` (avec un tiret) n'est plus maintenu. Vérifiez votre installation :

```bash
docker compose version
```

```text
Docker Compose version v5.6.1
```

Votre numéro de version sera sans doute différent.

## Un premier fichier `compose.yaml`

Dans le dossier `smkcours/notes`, à côté du Dockerfile 2.0, créez `compose.yaml` :

```yaml
name: smkcours

services:
  api:
    build: .
    image: smkcours-notes:2.0
    ports:
      - "8080:8080"
    environment:
      MESSAGE: "Bonjour depuis Docker Compose"
      APP_VERSION: "2.0"
    volumes:
      - donnees:/data

volumes:
  donnees:
```

Le YAML structure les données par **indentation** (des espaces, jamais de tabulations) ; un tiret introduit un élément de liste.

| Clé | Équivalent `docker run` |
|---|---|
| `name: smkcours` | nom du projet, préfixe de toutes les ressources créées |
| `services:` → `api:` | un conteneur (ou plusieurs exemplaires) nommé `api` |
| `build: .` | `docker build .` (dossier contenant le Dockerfile) |
| `image:` | nom donné à l'image construite (ou image à télécharger s'il n'y a pas de `build`) |
| `ports:` | `-p 8080:8080` |
| `environment:` | `-e MESSAGE=…` |
| `volumes:` (dans le service) | `-v donnees:/data` |
| `volumes:` (à la racine) | déclare le volume nommé `donnees` |

> Mettez les ports entre guillemets : `"8080:8080"`. Certaines valeurs de la forme `nombre:nombre` peuvent être mal interprétées par un analyseur YAML si elles ne sont pas citées.

L'ancienne clé `version: "3.8"`, en tête de fichier, n'est plus utile : Compose affiche un avertissement (`the attribute version is obsolete, it will be ignored`) et l'ignore. Le nom de fichier `compose.yaml` est le nom recommandé ; `docker-compose.yml` reste reconnu.

## Démarrer : `docker compose up`

```bash
docker compose up -d --build
```

`-d` lance en arrière-plan, `--build` (re)construit les images. Compose affiche sa progression : construction de l'image, création du réseau `smkcours_default`, du volume `smkcours_donnees`, puis du conteneur `smkcours-api-1`, qui démarre.

Observez les noms : Compose préfixe tout par le **nom du projet**. Le conteneur s'appelle `projet-service-numéro`, ce qui permet de lancer plusieurs exemplaires d'un service. Et Compose crée automatiquement un **réseau dédié** au projet : les services s'y joignent par leur nom (leçon suivante).

```bash
docker compose ps
```

```text
NAME             IMAGE                COMMAND    SERVICE   CREATED        STATUS                           PORTS
smkcours-api-1   smkcours-notes:2.0   "/notes"   api       1 second ago   Up 1 second (health: starting)   0.0.0.0:8080->8080/tcp
```

Le healthcheck défini dans l'image est bien actif. Testons :

```bash
curl http://localhost:8080/
curl -X POST -d "Première note Compose" http://localhost:8080/notes
```

```text
Bonjour depuis Docker Compose
note enregistrée
```

## Journaux, commandes et processus

```bash
docker compose logs
```

```text
api-1  | API notes 2.0 à l'écoute sur le port 8080
api-1  | POST /notes
```

Chaque ligne est préfixée par le service qui l'a produite, ce qui devient précieux avec plusieurs services. `docker compose logs -f api` suit un seul service en direct ; `--tail 20` limite l'affichage.

`docker compose exec` fonctionne comme `docker exec`, mais on désigne le **service** plutôt que le conteneur :

```bash
docker compose exec api /notes -get http://127.0.0.1:8080/sante
docker compose top
```

```text
ok
SERVICE  #   UID     PID   PPID  C   STIME  TTY  TIME      CMD
api      1   nobody  4685  4659  1   14:43  ?    00:00:00  /notes
```

(Les PID et l'heure varient.)

## Vérifier la configuration : `docker compose config`

`docker compose config` affiche le fichier **tel que Compose le comprend** : valeurs par défaut ajoutées, chemins rendus absolus, variables remplacées. C'est le premier réflexe quand un fichier ne fait pas ce que vous attendez.

```bash
docker compose config
```

```text
name: smkcours
services:
  api:
    environment:
      APP_VERSION: "2.0"
      MESSAGE: Bonjour depuis Docker Compose
    image: smkcours-notes:2.0
    networks:
      default: null
    volumes:
      - type: volume
        source: donnees
        target: /data
        volume: {}
    build:
      context: /tmp/smkcours/run/notes
      dockerfile: Dockerfile
    ports:
      - mode: ingress
        target: 8080
        published: "8080"
        protocol: tcp
networks:
  default:
    name: smkcours_default
volumes:
  donnees:
    name: smkcours_donnees
```

Le chemin `context` est celui de votre dossier. On y voit le réseau `default` ajouté automatiquement et le nom réel du volume, `smkcours_donnees`. En cas d'erreur de syntaxe, la commande l'indique précisément ; `docker compose config --quiet` ne fait que valider le fichier.

## Arrêter : `down` et `down -v`

```bash
docker compose down
```

```text
 Container smkcours-api-1 Stopping
 Container smkcours-api-1 Stopped
 Container smkcours-api-1 Removing
 Container smkcours-api-1 Removed
 Network smkcours_default Removing
 Network smkcours_default Removed
```

`down` supprime conteneurs et réseau, mais **conserve les volumes** : après un nouveau `docker compose up -d`, `curl http://localhost:8080/notes` affiche toujours `Première note Compose`. Pour tout effacer, données comprises, ajoutez `-v` :

```bash
docker compose down -v
```

La sortie se termine alors par `Volume smkcours_donnees Removed` : la note est définitivement perdue.

## Les commandes essentielles

| Commande | Effet |
|---|---|
| `docker compose up -d` | crée et démarre tout ce qui manque ou a changé |
| `docker compose up -d --build` | idem, en reconstruisant les images |
| `docker compose ps` | état des services |
| `docker compose logs -f [service]` | journaux |
| `docker compose exec service commande` | commande dans un conteneur en marche |
| `docker compose run --rm service commande` | nouveau conteneur ponctuel du service |
| `docker compose stop` / `start` / `restart` | arrête ou démarre sans supprimer |
| `docker compose down [-v]` | supprime conteneurs et réseaux (et volumes avec `-v`) |
| `docker compose config` | affiche la configuration résolue |

Toutes ces commandes s'exécutent dans le dossier du fichier `compose.yaml` (ou avec `-f chemin/compose.yaml`).

## À retenir

- Compose décrit services, réseaux et volumes dans `compose.yaml` ; on le pilote avec `docker compose`.
- `up -d --build` construit et démarre ; `down` supprime conteneurs et réseau ; `down -v` supprime aussi les volumes.
- Les ressources sont préfixées par le nom du projet ; un réseau dédié est créé automatiquement.
- `logs`, `exec`, `ps` et `top` désignent les **services** par leur nom.
- `docker compose config` montre la configuration telle que Compose la comprend.

## Exercices

### Exercice 1 — Traduire une commande

Traduisez en `compose.yaml` (projet `smkcours`, service `api`) la commande suivante, qui utilise l'image déjà construite :

`docker run -d -p 127.0.0.1:8085:8080 -e MESSAGE="Version Compose" -v smkcours-donnees:/data --restart unless-stopped smkcours-notes:2.0`

```solution-yaml
name: smkcours

services:
  api:
    image: smkcours-notes:2.0
    ports:
      - "127.0.0.1:8085:8080"
    environment:
      MESSAGE: "Version Compose"
    volumes:
      - donnees:/data
    restart: unless-stopped

volumes:
  donnees:
```

Sans clé `build`, Compose utilise l'image existante (ou la télécharge). Notez que le volume s'appellera `smkcours_donnees` : pour réutiliser exactement le volume `smkcours-donnees` créé à la main, il faudrait le déclarer avec `external: true` et `name: smkcours-donnees`.

### Exercice 2 — Garder ou perdre les données

Pour chaque commande, dites si la note `Première note Compose` est encore lisible après un `docker compose up -d` : (a) `docker compose stop` ; (b) `docker compose down` ; (c) `docker compose down -v` ; (d) `docker compose up -d --build` après modification du code.

```solution-text
(a) Oui : stop arrête les conteneurs sans les supprimer.
(b) Oui : down supprime conteneurs et réseau, mais conserve les volumes nommés.
(c) Non : -v supprime aussi le volume smkcours_donnees, et donc le fichier des notes.
(d) Oui : le conteneur est recréé avec la nouvelle image, mais le volume est réattaché.
```

### Exercice 3 — Trouver l'erreur

Ce fichier est refusé par Compose. Pourquoi ?

```yaml
services:
  api:
    image: smkcours-notes:2.0
    ports:
      - 8080:80:80
```

```solution-text
La valeur 8080:80:80 n'est pas un port valide. Avec trois parties, la première doit être une adresse
IP (par exemple 127.0.0.1:8080:8080). Compose interprète donc 8080 comme une adresse et signale
« invalid IP address: 8080 ». Corrigez en "8080:8080" (notre API écoute sur 8080), entre guillemets.
```
"""

M5_L2 = r"""
## Un second service : le tableau d'affichage

Ajoutons à notre application un **tableau d'affichage** : un petit service web qui interroge l'API et présente les notes. Lui seul sera publié ; l'API, elle, ne sera plus accessible que depuis le réseau du projet.

Organisez le projet ainsi (le dossier `notes` reprend les fichiers de l'API, Dockerfile 2.0 compris) :

```text
smkcours/projet/
├── .env
├── compose.yaml
├── notes/
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── go.mod
│   └── main.go
└── tableau/
    ├── .dockerignore
    ├── Dockerfile
    ├── go.mod
    └── main.go
```

Le fichier `tableau/go.mod` contient `module smkcours/tableau` et `go 1.24`, et `tableau/main.go` le code suivant (ici encore, inutile de connaître Go) :

```go
// Tableau d'affichage : interroge l'API « notes » par son nom de service.
package main

import (
	"fmt"
	"io"
	"log"
	"net/http"
	"net/http/httputil"
	"net/url"
	"os"
	"strings"
)

func env(nom, defaut string) string {
	if v := os.Getenv(nom); v != "" {
		return v
	}
	return defaut
}

func main() {
	// « tableau -get URL » : client HTTP minimal pour le HEALTHCHECK.
	if len(os.Args) == 3 && os.Args[1] == "-get" {
		rep, err := http.Get(os.Args[2])
		if err != nil || rep.StatusCode != http.StatusOK {
			os.Exit(1)
		}
		return
	}

	api := env("API_URL", "http://api:8080")
	cible, err := url.Parse(api)
	if err != nil {
		log.Fatal(err)
	}
	log.SetFlags(0)

	http.HandleFunc("/sante", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "ok")
	})
	// Les requêtes /notes sont transmises telles quelles à l'API.
	http.Handle("/notes", httputil.NewSingleHostReverseProxy(cible))
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		rep, err := http.Get(api + "/notes")
		if err != nil {
			http.Error(w, "API injoignable : "+err.Error(), http.StatusBadGateway)
			return
		}
		defer rep.Body.Close()
		corps, _ := io.ReadAll(rep.Body)
		fmt.Fprintf(w, "== %s ==\n", env("TITRE", "Tableau de la promo"))
		for _, ligne := range strings.Split(strings.TrimSpace(string(corps)), "\n") {
			fmt.Fprintln(w, "- "+ligne)
		}
	})

	log.Printf("tableau à l'écoute sur le port 8000, API : %s", api)
	log.Fatal(http.ListenAndServe(":8000", nil))
}
```

Retenez seulement deux choses : le tableau écoute sur le port **8000**, et il joint l'API à l'adresse donnée par la variable `API_URL`, par défaut `http://api:8080`, où `api` est **le nom du service** dans Compose. Les requêtes `/notes` qu'il reçoit sont relayées à l'API (c'est un *reverse proxy*).

Son `Dockerfile` suit le modèle multi-étapes du module 4 :

```dockerfile
FROM golang:1.24 AS build
WORKDIR /src
COPY go.mod ./
COPY *.go ./
RUN CGO_ENABLED=0 go build -ldflags="-s -w" -o /out/tableau .

FROM scratch
COPY --from=build /out/tableau /tableau
USER 65534:65534
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
  CMD ["/tableau", "-get", "http://127.0.0.1:8000/sante"]
ENTRYPOINT ["/tableau"]
```

## Le fichier `compose.yaml` à deux services

```yaml
name: smkcours

services:
  api:
    build: ./notes
    image: smkcours-notes:2.0
    environment:
      MESSAGE: ${MESSAGE:-Bonjour depuis Docker Compose}
    volumes:
      - donnees:/data
    healthcheck:
      test: ["CMD", "/notes", "-get", "http://127.0.0.1:8080/sante"]
      interval: 5s
      timeout: 3s
      retries: 3
      start_period: 5s

  tableau:
    build: ./tableau
    image: smkcours-tableau:1.0
    ports:
      - "${PORT_TABLEAU:-8000}:8000"
    environment:
      API_URL: http://api:8080
      TITRE: ${TITRE:-Tableau de la promo}
    depends_on:
      api:
        condition: service_healthy

volumes:
  donnees:
```

Trois nouveautés :

1. **L'API n'a plus de `ports`** : elle n'est joignable que par les autres services du projet, sous le nom `api`.
2. **`healthcheck`** dans Compose : il remplace celui de l'image (on peut ainsi l'adapter sans reconstruire). Les options correspondent à celles de `docker run`.
3. **`depends_on` avec `condition: service_healthy`** : Compose ne démarre le tableau qu'une fois l'API **en bonne santé**, et pas seulement démarrée.

> Sans condition, `depends_on` garantit seulement l'**ordre de démarrage** des conteneurs, pas que l'application soit prête. Une base de données met souvent plusieurs secondes à accepter des connexions : c'est le healthcheck qui permet d'attendre ce moment.

## Les variables et le fichier `.env`

La syntaxe `${VARIABLE:-défaut}` est **remplacée par Compose** au moment de lire le fichier, avec la valeur de la variable si elle est définie et non vide, sinon la valeur par défaut. Compose lit automatiquement le fichier `.env` situé à côté de `compose.yaml` :

```text
# Variables lues automatiquement par docker compose
TITRE=Tableau de la promo 2026
PORT_TABLEAU=8000
```

Ne confondez pas : `.env` sert à **remplacer les `${…}` du fichier Compose** ; la clé `environment:` (ou `env_file:`) définit les variables **à l'intérieur des conteneurs**. Les variables de votre terminal sont prioritaires sur celles de `.env`.

## Lancer et observer

```bash
docker compose up -d --build
```

La fin de la sortie montre l'attente de la condition :

```text
 Container smkcours-api-1 Starting
 Container smkcours-api-1 Started
 Container smkcours-api-1 Waiting
 Container smkcours-api-1 Healthy
 Container smkcours-tableau-1 Starting
 Container smkcours-tableau-1 Started
```

```bash
docker compose ps --format 'table {{.Name}}\t{{.Service}}\t{{.Status}}\t{{.Ports}}'
```

```text
NAME                 SERVICE   STATUS                            PORTS
smkcours-api-1       api       Up 8 seconds (healthy)            8080/tcp
smkcours-tableau-1   tableau   Up 3 seconds (health: starting)   0.0.0.0:8000->8000/tcp
```

Ajoutons des notes **via le tableau**, qui les relaie à l'API, puis affichons le tableau :

```bash
curl -X POST -d "Installer Docker" http://localhost:8000/notes
curl -X POST -d "Écrire un Dockerfile" http://localhost:8000/notes
curl http://localhost:8000/
```

```text
note enregistrée
note enregistrée
== Tableau de la promo 2026 ==
- Installer Docker
- Écrire un Dockerfile
```

Le titre vient du fichier `.env`. L'API, elle, n'est pas joignable depuis la machine : `curl http://localhost:8080/` échoue (`Failed to connect`), car aucun port n'est publié. Depuis le tableau, en revanche, le nom `api` est résolu par le DNS du réseau du projet :

```bash
docker compose exec tableau /tableau -get http://api:8080/sante
echo $?
docker compose logs api
```

```text
0
api-1  | API notes dev à l'écoute sur le port 8080
api-1  | GET /notes
api-1  | POST /notes
api-1  | POST /notes
api-1  | GET /notes
```

`echo $?` affiche le code de sortie de la commande précédente : 0, la requête a réussi. Le journal de l'API montre les requêtes relayées par le tableau.

## Faire évoluer la configuration

Modifiez le titre dans `.env` (`TITRE=Promo 2026 — groupe du soir`) et relancez simplement `up` :

```bash
docker compose up -d
```

```text
 Container smkcours-api-1 Running
 Container smkcours-tableau-1 Recreate
 Container smkcours-tableau-1 Recreated
 Container smkcours-api-1 Waiting
 Container smkcours-api-1 Healthy
 Container smkcours-tableau-1 Starting
 Container smkcours-tableau-1 Started
```

Compose compare l'état souhaité (le fichier) à l'état réel : seul le **tableau**, dont la configuration a changé, est recréé ; l'API continue de tourner (`Running`). `curl http://localhost:8000/` affiche désormais `== Promo 2026 — groupe du soir ==` suivi des mêmes notes.

Pour une commande ponctuelle, `docker compose run --rm` crée un conteneur temporaire du service, sur le réseau du projet. Comme l'image de l'API a `/notes` pour `ENTRYPOINT`, on lui passe directement les arguments :

```bash
docker compose run --rm api -get http://api:8080/notes
```

```text
Installer Docker
Écrire un Dockerfile
```

## Avec une vraie base de données : PostgreSQL

Notre API stocke ses notes dans un fichier, pour rester simple. Une application réelle utilise plutôt une base de données, et le schéma Compose est le même. Voici un exemple avec l'image officielle `postgres` et une application web (`web`) qui l'utilise :

```yaml
name: smkcours-pg

services:
  db:
    image: postgres:17
    environment:
      POSTGRES_USER: smk
      POSTGRES_DB: smk
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?définissez POSTGRES_PASSWORD dans .env}
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U smk -d smk"]
      interval: 5s
      timeout: 3s
      retries: 5

  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgres://smk:${POSTGRES_PASSWORD}@db:5432/smk
    depends_on:
      db:
        condition: service_healthy

volumes:
  pgdata:
```

Points à retenir :

- `POSTGRES_PASSWORD` est obligatoire pour cette image ; la syntaxe `${VAR:?message}` fait **échouer** Compose avec ce message si la variable manque, au lieu de démarrer avec un mot de passe vide. Le mot de passe est dans `.env`, jamais dans le fichier versionné ;
- le volume `pgdata` conserve la base entre deux `down` ; vérifiez sur la page de l'image le chemin à monter, qui a changé à partir de la version 18 de l'image ;
- `pg_isready`, fourni dans l'image, teste si PostgreSQL accepte les connexions ; `CMD-SHELL` exécute la commande via un shell ;
- l'application se connecte à l'hôte `db` (le nom du service), et le port 5432 n'est **pas** publié.

## À retenir

- Dans un projet Compose, chaque service est joignable par **son nom** sur le réseau du projet.
- Ne publiez (`ports`) que les services qui doivent être accessibles depuis l'extérieur.
- `depends_on` + `condition: service_healthy` attend qu'un service soit réellement prêt.
- `${VAR:-défaut}` est remplacé à partir du terminal ou du fichier `.env` ; `${VAR:?message}` rend une variable obligatoire.
- `up -d` ne recrée que les services dont la configuration a changé.

## Exercices

### Exercice 1 — Un message personnalisé

Sans modifier `compose.yaml`, faites afficher le message `API de la promo 2026` par l'API, puis vérifiez-le depuis le réseau du projet (l'API n'étant pas publiée, utilisez `docker compose run`).

```solution-bash
echo "MESSAGE=API de la promo 2026" >> .env
docker compose up -d                          # seule l'API est recréée (sa variable a changé)
docker compose run --rm api -get http://api:8080/
# affiche : API de la promo 2026
```

### Exercice 2 — Ordre ou disponibilité ?

Un service `web` déclare `depends_on: [db]` (sans condition). Au premier démarrage, il plante avec « connection refused » vers la base, puis fonctionne si on le redémarre. Expliquez et corrigez.

```solution-text
Sans condition, depends_on ne garantit que l'ORDRE de démarrage : le conteneur db est lancé avant web,
mais PostgreSQL met quelques secondes à accepter des connexions. Pendant ce temps, web tente de se
connecter et échoue ; au redémarrage, la base est prête, d'où le succès.
Correction : ajouter un healthcheck au service db (par exemple pg_isready) et écrire
  depends_on:
    db:
      condition: service_healthy
Une application robuste doit aussi savoir réessayer sa connexion, car une base peut redémarrer à tout moment.
```

### Exercice 3 — Lire un fichier Compose

Dans l'exemple PostgreSQL, que se passe-t-il si vous lancez `docker compose up -d` sans fichier `.env` ni variable `POSTGRES_PASSWORD` ? Pourquoi est-ce préférable à `${POSTGRES_PASSWORD}` seul ?

```solution-text
Compose refuse de démarrer et affiche le message « définissez POSTGRES_PASSWORD dans .env », grâce à
la syntaxe ${POSTGRES_PASSWORD:?…}. Avec ${POSTGRES_PASSWORD} seul, la variable absente serait
remplacée par une chaîne vide (avec un simple avertissement) : la base refuserait de s'initialiser
ou, pire, l'application serait configurée avec un mot de passe vide. Mieux vaut un échec clair
et immédiat.
```
"""

M5_L3 = r"""
## L'objectif

Ce mini-projet assemble tout ce que vous avez appris : vous allez livrer l'application **notes + tableau** dans une configuration digne d'un serveur, puis vérifier point par point qu'elle se comporte comme prévu.

Cahier des charges :

1. deux images multi-étapes, minimales et non root (modules 2 et 4) ;
2. l'API n'est joignable que par le tableau, sur un réseau **interne** sans accès extérieur (module 3) ;
3. seul le tableau est publié, et uniquement sur `127.0.0.1` (un reverse proxy ou un pare-feu exposerait ensuite le service) ;
4. les notes survivent aux recréations (volume nommé) ;
5. conteneurs durcis : système de fichiers en lecture seule, aucune capability, pas d'élévation de privilèges ;
6. ressources limitées, redémarrage automatique, healthchecks, démarrage ordonné ;
7. configuration par fichier `.env`, sans rien coder en dur.

Reprenez l'arborescence de la leçon précédente (`smkcours/projet`, avec les dossiers `notes` et `tableau`).

## Étape 1 — Vérifier les images

Les deux Dockerfile multi-étapes sont déjà prêts (`notes/Dockerfile` du module 4 et `tableau/Dockerfile` de la leçon précédente). Relisez-les avec la liste de contrôle du module 4 :

| Critère | API (`notes`) | Tableau |
|---|---|---|
| version de base fixée | `golang:1.24` | `golang:1.24` |
| image finale minimale | `scratch` | `scratch` |
| utilisateur non root | `USER 65534:65534` | `USER 65534:65534` |
| healthcheck dans l'image | `/notes -get …/sante` | `/tableau -get …/sante` |
| forme exec | `ENTRYPOINT ["/notes"]` | `ENTRYPOINT ["/tableau"]` |
| `.dockerignore` | oui | oui |

Les deux `.dockerignore` excluent au moins `.git` et le `Dockerfile` ; celui de l'API exclut aussi `donnees/` et `*.env`.

## Étape 2 — Le fichier `compose.yaml` final

```yaml
name: smkcours

services:
  api:
    build: ./notes
    image: smkcours-notes:2.0
    environment:
      MESSAGE: ${MESSAGE:-Bonjour depuis Docker Compose}
      APP_VERSION: ${VERSION:-dev}
    volumes:
      - donnees:/data
    networks:
      - back
    read_only: true
    cap_drop: [ALL]
    security_opt: ["no-new-privileges:true"]
    mem_limit: 128m
    cpus: 0.5
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "/notes", "-get", "http://127.0.0.1:8080/sante"]
      interval: 5s
      timeout: 3s
      retries: 3
      start_period: 5s

  tableau:
    build: ./tableau
    image: smkcours-tableau:1.0
    ports:
      - "127.0.0.1:${PORT_TABLEAU:-8000}:8000"
    environment:
      API_URL: http://api:8080
      TITRE: ${TITRE:-Tableau de la promo}
    networks:
      - front
      - back
    read_only: true
    cap_drop: [ALL]
    security_opt: ["no-new-privileges:true"]
    mem_limit: 64m
    restart: unless-stopped
    depends_on:
      api:
        condition: service_healthy

networks:
  front:
  back:
    internal: true

volumes:
  donnees:
```

Correspondance avec le cahier des charges :

| Exigence | Clés Compose |
|---|---|
| réseau interne pour l'API | réseau `back` avec `internal: true` ; l'API n'est que sur `back` |
| seul le tableau publié, en local | `ports: "127.0.0.1:…:8000"` sur le tableau, qui est sur `front` **et** `back` |
| persistance | volume nommé `donnees` monté sur `/data` |
| durcissement | `read_only`, `cap_drop: [ALL]`, `security_opt: no-new-privileges` |
| ressources et résilience | `mem_limit`, `cpus`, `restart: unless-stopped` |
| démarrage ordonné | `healthcheck` + `depends_on … service_healthy` |

Un réseau `internal: true` n'a **aucune sortie** vers l'extérieur : même compromise, l'API ne pourrait ni télécharger un outil ni envoyer des données vers Internet. Le tableau, présent sur les deux réseaux, fait le pont. Les clés `mem_limit` et `cpus` correspondent aux options `--memory` et `--cpus` de `docker run`.

Et le fichier `.env` :

```text
# Variables lues automatiquement par docker compose
TITRE=Tableau de la promo 2026
PORT_TABLEAU=8000
VERSION=2.0
```

## Étape 3 — Valider puis lancer

Validez d'abord le fichier, puis lancez le projet :

```bash
docker compose config --quiet && echo "configuration valide"
docker compose up -d --build
```

```text
configuration valide
```

Après la construction, Compose crée les réseaux `smkcours_back` et `smkcours_front`, le volume `smkcours_donnees`, démarre l'API, attend qu'elle soit `Healthy`, puis démarre le tableau. Quelques secondes plus tard :

```bash
docker compose ps --format 'table {{.Name}}\t{{.Status}}\t{{.Ports}}'
```

```text
NAME                 STATUS                            PORTS
smkcours-api-1       Up 11 seconds (healthy)           8080/tcp
smkcours-tableau-1   Up 6 seconds (health: starting)   127.0.0.1:8000->8000/tcp
```

Le tableau n'est publié que sur `127.0.0.1`, l'API pas du tout.

## Étape 4 — Vérifier le fonctionnement

```bash
curl -X POST -d "Projet : conteneuriser l'API" http://localhost:8000/notes
curl -X POST -d "Projet : ajouter le tableau" http://localhost:8000/notes
curl http://localhost:8000/
docker compose logs api
```

```text
note enregistrée
note enregistrée
== Tableau de la promo 2026 ==
- Projet : conteneuriser l'API
- Projet : ajouter le tableau
api-1  | API notes 2.0 à l'écoute sur le port 8080
api-1  | POST /notes
api-1  | POST /notes
api-1  | GET /notes
```

La version `2.0` du journal vient de la variable `VERSION` du fichier `.env`.

## Étape 5 — Vérifier la sécurité et les réseaux

Vérifiez que les réglages sont réellement appliqués, plutôt que de le supposer :

```bash
docker network ls --filter name=smkcours
docker inspect smkcours-api-1 -f '{{.HostConfig.ReadonlyRootfs}} {{.HostConfig.CapDrop}} {{.HostConfig.Memory}} {{.HostConfig.NanoCpus}} {{.HostConfig.RestartPolicy.Name}}'
```

```text
NETWORK ID     NAME             DRIVER    SCOPE
adfa27c38c3b   smkcours_back    bridge    local
1413939ab4fc   smkcours_front   bridge    local
true [ALL] 134217728 500000000 unless-stopped
```

Lecture seule, aucune capability, 128 Mo, un demi-cœur, redémarrage automatique : tout y est. Les deux services partagent le réseau `back`, ils se joignent donc dans les deux sens :

```bash
docker compose exec tableau /tableau -get http://api:8080/sante && echo "tableau -> api : OK"
```

```text
tableau -> api : OK
```

Depuis la machine, l'API reste injoignable (aucun port publié) : `curl http://localhost:8080/` échoue.

## Étape 6 — Vérifier la persistance

```bash
docker compose down
docker compose up -d
curl http://localhost:8000/
```

Après quelques secondes (le temps que l'API redevienne `healthy`), le tableau affiche toujours :

```text
== Tableau de la promo 2026 ==
- Projet : conteneuriser l'API
- Projet : ajouter le tableau
```

`down` a supprimé conteneurs et réseaux, mais pas le volume `smkcours_donnees`.

## Étape 7 — Nettoyer

Quand vous avez terminé, supprimez tout ce que le projet a créé, données comprises, ainsi que les images de la formation :

```bash
docker compose down -v
docker image rm smkcours-notes:2.0 smkcours-tableau:1.0
docker image ls --filter reference='smkcours-*'
```

La sortie de `down -v` se termine par la suppression du volume et des deux réseaux (`Volume smkcours_donnees Removed`, `Network smkcours_front Removed`, `Network smkcours_back Removed`). Supprimez de la même façon les autres images `smkcours-*` construites pendant la formation (`smkcours-notes:1.0`, `smkcours-salut:1.0`…), ainsi que les volumes et réseaux restants : `docker volume ls --filter name=smkcours` et `docker network ls --filter name=smkcours` doivent n'afficher que leur ligne d'en-tête.

## Pour aller plus loin

- **Base de données** : remplacez le fichier de notes par PostgreSQL en vous inspirant de l'exemple de la leçon précédente (service `db` sur le réseau `back`, healthcheck `pg_isready`, mot de passe dans `.env`, volume dédié).
- **Développement** : un second fichier `compose.override.yaml`, lu automatiquement par Compose, peut monter le code source en bind mount et publier l'API pour le débogage, sans toucher au fichier de production.
- **Intégration continue** : faites construire les images, lancer `docker compose up -d`, tester avec `curl`, puis analyser les images à chaque modification du code.
- **Plusieurs machines** : quand une seule machine ne suffit plus (haute disponibilité, montée en charge), des orchestrateurs comme Kubernetes prennent le relais ; les images que vous avez construites y fonctionnent telles quelles.

## À retenir

- Un projet Compose bien conçu sépare les réseaux : seul le service d'entrée est publié, les services internes restent sur un réseau `internal`.
- Le durcissement (`read_only`, `cap_drop`, `no-new-privileges`, utilisateur non root) se combine avec un volume pour les seules données à écrire.
- Healthchecks et `depends_on … service_healthy` garantissent un démarrage dans le bon ordre.
- Vérifiez toujours la configuration appliquée (`docker compose config`, `docker inspect`) plutôt que de la supposer.
- `docker compose down -v` et la suppression des images `smkcours-*` remettent la machine dans son état initial.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Que permet l'option -p 127.0.0.1:8081:8080 ?", None,
     ["Rendre le port 8080 du conteneur accessible depuis tout le réseau sur le port 8081",
      "Rendre le port 8080 du conteneur accessible uniquement depuis la machine hôte, sur le port 8081",
      "Rediriger le port 8081 du conteneur vers le port 8080 de l'hôte",
      "Interdire tout accès au conteneur"], [1],
     "Le préfixe 127.0.0.1 limite la publication à l'interface locale : seuls les programmes de la machine hôte peuvent joindre le port 8081, transmis au port 8080 du conteneur."),
    ("single", "Un conteneur appelle http://localhost:8080 pour joindre une API qui tourne dans un autre conteneur. Que se passe-t-il ?", None,
     ["La requête atteint l'API grâce à Docker", "La requête atteint le port 8080 du conteneur appelant lui-même",
      "La requête atteint toujours la machine hôte", "Docker redirige automatiquement vers le bon conteneur"], [1],
     "Dans un conteneur, localhost désigne le conteneur lui-même. Pour joindre un autre conteneur, il faut un réseau commun et son nom (ou son alias)."),
    ("true_false", "Sur le réseau bridge par défaut, les conteneurs peuvent se joindre par leur nom.", None,
     ["Vrai", "Faux"], [1],
     "Le réseau bridge par défaut ne fournit pas de résolution de noms entre conteneurs. Il faut créer un réseau avec docker network create (ou laisser Compose le faire) pour bénéficier du DNS interne."),
    ("multiple", "Quelles affirmations sur un réseau créé avec docker network create sont exactes ?", None,
     ["Les conteneurs connectés se joignent par leur nom", "Un conteneur peut être connecté à plusieurs réseaux",
      "Il faut publier un port avec -p pour qu'un autre conteneur du réseau puisse le joindre",
      "--network-alias donne un nom supplémentaire à un conteneur sur ce réseau"], [0, 1, 3],
     "Un réseau défini par l'utilisateur offre un DNS interne, accepte plusieurs réseaux par conteneur et des alias. La publication -p ne concerne que l'accès depuis l'hôte : entre conteneurs du même réseau, elle est inutile."),
    ("single", "Pourquoi les notes disparaissent-elles quand on supprime puis recrée le conteneur de l'API sans volume ?", None,
     ["Parce que l'image est réinitialisée à chaque arrêt", "Parce qu'elles étaient dans la couche inscriptible du conteneur supprimé",
      "Parce que Docker vide /data au démarrage", "Parce que curl ne sauvegarde rien"], [1],
     "Les écritures d'un conteneur vont dans sa couche inscriptible, supprimée avec lui. Un nouveau conteneur repart de l'image ; seules les données placées dans un volume ou un bind mount survivent."),
    ("single", "Dans -v donnees:/data, comment Docker interprète-t-il « donnees » ?", None,
     ["Comme le dossier donnees du répertoire courant", "Comme le nom d'un volume nommé",
      "Comme un tmpfs", "Comme une erreur de syntaxe"], [1],
     "Une source qui n'est pas un chemin (pas de / initial) est le nom d'un volume nommé, créé automatiquement s'il n'existe pas. Pour un bind mount, il faut un chemin absolu, par exemple \"$(pwd)/donnees\"."),
    ("multiple", "Quels usages conviennent à un bind mount ?", None,
     ["Partager le code source en développement pour voir les modifications immédiatement",
      "Fournir un fichier de configuration en lecture seule",
      "Garder en mémoire des fichiers qui ne doivent jamais toucher le disque",
      "Échanger des fichiers entre l'hôte et le conteneur"], [0, 1, 3],
     "Un bind mount partage un dossier ou un fichier de l'hôte, éventuellement en lecture seule. Les données qui ne doivent jamais être écrites sur disque relèvent d'un tmpfs."),
    ("single", "Avec --env-file, la ligne MESSAGE=\"Bonjour\" donne quelle valeur à MESSAGE dans le conteneur ?", None,
     ["Bonjour", "\"Bonjour\", guillemets compris", "Une chaîne vide", "Une erreur de lecture du fichier"], [1],
     "--env-file prend les valeurs telles quelles, sans retirer les guillemets. Il faut donc écrire MESSAGE=Bonjour, même si la valeur contient des espaces."),
    ("single", "Que signifie l'état (unhealthy) d'un conteneur ?", None,
     ["Le conteneur est arrêté", "La commande de healthcheck a échoué plusieurs fois de suite",
      "Le conteneur dépasse sa limite de mémoire", "L'image est corrompue"], [1],
     "Un conteneur passe à unhealthy quand sa commande de healthcheck échoue le nombre de fois fixé par retries. Il continue de tourner : Docker seul ne le redémarre pas, mais Compose et les orchestrateurs exploitent cet état."),
    ("single", "Quelle politique redémarre un conteneur après un plantage ou un redémarrage de la machine, mais respecte un docker stop volontaire ?", None,
     ["no", "on-failure", "always", "unless-stopped"], [3],
     "unless-stopped redémarre le conteneur dans tous les cas sauf s'il a été arrêté volontairement. always le relancerait aussi au redémarrage du démon, même après un docker stop ; on-failure ne réagit qu'aux codes de sortie non nuls."),
]

QUIZ_M4 = [
    ("single", "Après modification d'une instruction au milieu d'un Dockerfile, quelles étapes sont refaites ?", None,
     ["Seulement l'étape modifiée", "L'étape modifiée et toutes les suivantes",
      "Toutes les étapes, depuis FROM", "Aucune, le cache est toujours utilisé"], [1],
     "Une étape n'est réutilisée que si elle et toutes les précédentes sont inchangées. Dès qu'une étape est invalidée, toutes celles qui la suivent sont reconstruites."),
    ("single", "Pourquoi copier requirements.txt (ou package.json) avant le reste du code ?", None,
     ["Parce que Docker l'exige", "Pour que l'installation des dépendances reste en cache quand seul le code change",
      "Pour réduire la taille de l'image", "Pour que les dépendances soient installées en dernier"], [1],
     "Le code change bien plus souvent que la liste des dépendances. En installant les dépendances avant de copier le code, cette étape souvent longue reste en cache à chaque modification du code."),
    ("multiple", "Quels sont les intérêts d'un fichier .dockerignore ?", None,
     ["Éviter que des secrets locaux (.env) n'entrent dans l'image", "Éviter d'invalider le cache quand un fichier ignoré change",
      "Envoyer un contexte plus petit au démon", "Ignorer certaines instructions du Dockerfile"], [0, 1, 2],
     ".dockerignore exclut des fichiers du contexte : ils ne peuvent plus être copiés (sécurité), ne modifient plus le cache de COPY et ne sont plus transférés. Il n'a aucun effet sur les instructions du Dockerfile."),
    ("true_false", "Supprimer un gros fichier avec un RUN rm placé à la fin du Dockerfile réduit la taille de l'image.", None,
     ["Vrai", "Faux"], [1],
     "Les couches s'empilent : le fichier reste dans la couche qui l'a créé, la suppression ne fait que le masquer. Il faut le supprimer dans le même RUN, ou utiliser un build multi-étapes."),
    ("single", "Dans un build multi-étapes, qu'est-ce qui compose l'image finale ?", None,
     ["Toutes les étapes fusionnées", "Seulement les couches de la dernière étape (ou de celle visée par --target)",
      "Seulement la première étape", "Les étapes nommées avec AS"], [1],
     "Seule l'étape finale (la dernière, ou celle choisie avec --target) forme l'image. Les étapes précédentes servent à produire des fichiers récupérés avec COPY --from."),
    ("single", "Que fait l'instruction COPY --from=build /out/notes /notes ?", None,
     ["Elle copie /out/notes depuis le contexte de construction", "Elle copie /out/notes depuis l'étape nommée build",
      "Elle télécharge l'image build", "Elle copie le fichier vers l'hôte"], [1],
     "--from désigne une étape précédente (ou une image) comme source : le fichier est pris dans le système de fichiers de l'étape build, et non dans le contexte."),
    ("multiple", "Pourquoi l'image FROM scratch de l'API fonctionne-t-elle ?", None,
     ["L'exécutable est statique grâce à CGO_ENABLED=0", "Le dossier /data est préparé dans l'étape de construction",
      "scratch contient un shell minimal", "L'utilisateur est désigné par un numéro, sans besoin de /etc/passwd"], [0, 1, 3],
     "scratch est vide : il faut un exécutable sans dépendance, des dossiers préparés ailleurs et un utilisateur numérique. Il n'y a aucun shell, ce que montre l'échec de docker exec … sh."),
    ("single", "Comment transmettre un jeton nécessaire pendant la construction sans qu'il reste dans l'image ?", None,
     ["ARG JETON puis --build-arg JETON=…", "ENV JETON=… dans le Dockerfile",
      "RUN --mount=type=secret,id=jeton avec docker build --secret id=jeton,src=…", "COPY jeton.txt puis RUN rm jeton.txt"], [2],
     "Le montage de secret n'est visible que pendant l'instruction RUN et n'est écrit dans aucune couche. ARG et ENV restent lisibles dans l'image ou son historique, et un fichier copié reste dans sa couche."),
    ("multiple", "Quelles options de docker run réduisent les privilèges d'un conteneur ?", None,
     ["--read-only", "--cap-drop ALL", "--security-opt no-new-privileges", "--privileged"], [0, 1, 2],
     "Les trois premières limitent ce que le processus peut modifier ou acquérir. --privileged fait exactement l'inverse : il donne au conteneur un accès étendu à l'hôte."),
    ("single", "Que fait docker tag smkcours-notes:2.0 amina/notes:2.0 ?", None,
     ["Il copie l'image et double l'espace disque utilisé", "Il ajoute un second nom à la même image",
      "Il publie l'image sur Docker Hub", "Il renomme l'image et supprime l'ancien nom"], [1],
     "docker tag ajoute un nom qui pointe vers la même image (même identifiant). La publication nécessite ensuite docker push, après docker login."),
]

QUIZ_M5 = [
    ("single", "Que fait docker compose up -d --build ?", None,
     ["Il construit les images sans lancer les conteneurs", "Il (re)construit les images puis crée et démarre les services en arrière-plan",
      "Il supprime puis recrée tous les volumes", "Il publie les images sur un registre"], [1],
     "up crée et démarre ce qui manque ou a changé ; --build force la reconstruction des images déclarées avec build ; -d rend la main immédiatement."),
    ("single", "Quelle commande supprime conteneurs et réseaux d'un projet tout en conservant les données des volumes nommés ?", None,
     ["docker compose down", "docker compose down -v", "docker compose rm -v", "docker volume prune"], [0],
     "down supprime conteneurs et réseaux mais conserve les volumes ; -v les supprime aussi. docker volume prune supprimerait tous les volumes inutilisés de la machine."),
    ("multiple", "Quelles affirmations sur le réseau créé par Compose sont exactes ?", None,
     ["Compose crée un réseau par défaut pour chaque projet", "Les services s'y joignent par leur nom de service",
      "Il faut publier un port pour qu'un service en joigne un autre", "Son nom est préfixé par le nom du projet"], [0, 1, 3],
     "Chaque projet reçoit un réseau (par exemple smkcours_default) avec résolution par nom de service. La publication de ports ne sert qu'à l'accès depuis l'extérieur des réseaux du projet."),
    ("single", "Que garantit depends_on avec condition: service_healthy ?", None,
     ["Que les deux services utilisent la même image", "Que le service dépendant ne démarre qu'une fois l'autre en bonne santé",
      "Que les services redémarrent ensemble", "Que l'autre service n'a pas de port publié"], [1],
     "Avec cette condition, Compose attend que le healthcheck du service requis réussisse avant de démarrer le service dépendant. Sans condition, depends_on ne règle que l'ordre de démarrage."),
    ("single", "Dans compose.yaml, que donne ${PORT_TABLEAU:-8000} si PORT_TABLEAU n'est défini ni dans le terminal ni dans .env ?", None,
     ["Une erreur", "Une chaîne vide", "8000", "PORT_TABLEAU"], [2],
     "La syntaxe ${VAR:-défaut} utilise la valeur par défaut quand la variable est absente ou vide. Pour rendre une variable obligatoire, on utilise ${VAR:?message}."),
    ("true_false", "Le fichier .env placé à côté de compose.yaml définit automatiquement des variables d'environnement à l'intérieur de tous les conteneurs.", None,
     ["Vrai", "Faux"], [1],
     ".env sert à remplacer les ${…} du fichier Compose. Les variables des conteneurs sont celles déclarées par environment (ou env_file) pour chaque service."),
    ("single", "Après modification du seul TITRE du tableau dans .env, que fait docker compose up -d ?", None,
     ["Il recrée tous les services", "Il recrée seulement le service tableau, l'API reste en marche",
      "Il ne fait rien tant qu'on n'a pas lancé down", "Il reconstruit les deux images"], [1],
     "Compose compare la configuration souhaitée à l'état réel et ne recrée que les services dont la configuration a changé : la sortie indique « Running » pour l'API et « Recreate » pour le tableau."),
    ("multiple", "Dans le mini-projet, quels choix limitent l'exposition de l'API ?", None,
     ["Aucune clé ports sur le service api", "Le réseau back déclaré avec internal: true",
      "read_only: true et cap_drop: [ALL]", "Le volume nommé donnees"], [0, 1, 2],
     "Sans port publié, l'API n'est joignable que par le tableau ; le réseau interne coupe toute sortie vers l'extérieur ; le durcissement limite ce qu'un attaquant pourrait faire. Le volume sert à la persistance, pas à la sécurité."),
    ("single", "Quelle commande affiche la configuration telle que Compose la comprend, variables remplacées ?", None,
     ["docker compose ps", "docker compose config", "docker compose logs", "docker compose top"], [1],
     "docker compose config résout le fichier (valeurs par défaut, chemins absolus, variables) et signale les erreurs de syntaxe ; --quiet se contente de valider."),
    ("single", "Dans l'exemple PostgreSQL, comment l'application web doit-elle désigner la base de données ?", None,
     ["localhost:5432", "Le nom du service, db:5432", "L'adresse IP de la machine hôte", "Le port publié 5432 de l'hôte"], [1],
     "Sur le réseau du projet, chaque service est joignable par son nom. localhost désignerait le conteneur web lui-même, et il n'est pas nécessaire de publier le port de la base."),
]
