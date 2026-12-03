"""Modules 3 à 5 de « Linux » (importé par content/linux.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Utilisateurs, groupes et droits
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Un système multi-utilisateurs

Linux a été conçu dès l'origine pour que plusieurs personnes et plusieurs programmes partagent la même machine sans se gêner. Chaque fichier appartient à un **utilisateur** et à un **groupe**, et chaque programme s'exécute **au nom** d'un utilisateur. C'est la base de toute la sécurité du système.

On distingue trois sortes de comptes :

| Type de compte | Exemple | Rôle |
|---|---|---|
| l'administrateur | `root` | tous les droits sur tout le système ; son identifiant numérique (UID) vaut 0 |
| les comptes de service | `www-data`, `syslog` | utilisés par des programmes (serveur web, journalisation…) ; on ne s'y connecte pas |
| les utilisateurs « humains » | `sophie` | les personnes ; sur Ubuntu, leurs UID commencent en général à 1000 |

> Faire tourner chaque service sous son propre compte limite les dégâts en cas de faille : un serveur web piraté n'obtient que les droits de `www-data`, pas ceux de `root`. C'est le **principe du moindre privilège**.

## Qui suis-je ?

```bash
whoami
```

```text
sophie
```

La commande `id` donne plus de détails : votre UID, votre groupe principal et la liste de vos groupes. Sur un Ubuntu fraîchement installé, la sortie du premier utilisateur ressemble à ceci (extrait simplifié : les numéros et la liste exacte varient) :

```text
uid=1000(sophie) gid=1000(sophie) groups=1000(sophie),4(adm),27(sudo)
```

Chaque utilisateur possède un **groupe principal** portant son nom, et peut appartenir à d'autres groupes. L'appartenance au groupe `sudo` autorise, sur Ubuntu, à exécuter des commandes d'administration ; le groupe `adm` permet de lire de nombreux journaux de `/var/log`. La commande `groups` affiche seulement la liste des groupes.

## Le fichier /etc/passwd

Les comptes sont décrits dans `/etc/passwd`, un fichier texte lisible par tous (il ne contient **pas** les mots de passe, malgré son nom) :

```bash
head -n 3 /etc/passwd
```

```text
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
```

Chaque ligne compte sept champs séparés par `:` :

| N° | Champ | Exemple (`root`) |
|---|---|---|
| 1 | nom d'utilisateur | `root` |
| 2 | mot de passe : `x` signifie « stocké ailleurs » | `x` |
| 3 | UID | `0` |
| 4 | GID du groupe principal | `0` |
| 5 | description | `root` |
| 6 | dossier personnel | `/root` |
| 7 | shell de connexion | `/bin/bash` |

Les comptes de service ont pour shell `/usr/sbin/nologin` : on ne peut pas ouvrir de session avec eux. Vous pouvez extraire des champs avec les outils du module 2 :

```bash
grep "^root:" /etc/passwd | cut -d ":" -f 1,3,7
```

```text
root:0:/bin/bash
```

## Les mots de passe : /etc/shadow

Les empreintes des mots de passe (jamais les mots de passe en clair) sont rangées dans `/etc/shadow`, lisible seulement par `root` et le groupe `shadow` :

```bash
ls -l /etc/passwd /etc/shadow
cat /etc/shadow
```

```text
-rw-r--r-- 1 root root   3389 Dec  2 10:44 /etc/passwd
-rw-r----- 1 root shadow 1399 Dec  2 10:44 /etc/shadow
cat: /etc/shadow: Permission denied
```

Les tailles et les dates varient d'une machine à l'autre. Remarquez la différence de droits (`-rw-r--r--` contre `-rw-r-----`) : vous apprendrez à les lire dans la leçon suivante. Le refus d'accès est le comportement attendu pour un utilisateur ordinaire.

## Les groupes : /etc/group

`/etc/group` décrit les groupes, sur le même principe : `nom:x:GID:membres`. Pour voir qui appartient au groupe `sudo` :

```bash
grep "^sudo:" /etc/group
```

La sortie ressemble à `sudo:x:27:sophie` : le quatrième champ liste les membres, séparés par des virgules. Sur votre machine, vous y verrez le nom du compte créé à l'installation.

## Devenir administrateur le temps d'une commande : `sudo`

Travailler en permanence sous `root` est dangereux : la moindre erreur touche tout le système. Sur Ubuntu, le compte `root` n'a d'ailleurs pas de mot de passe utilisable par défaut. On utilise **sudo** (*superuser do*) pour exécuter **une** commande avec les droits d'administration :

```bash
sudo cat /etc/shadow
```

`sudo` demande **votre** mot de passe (pas celui de `root`), le garde en mémoire quelques minutes, et enregistre chaque utilisation dans les journaux du système : on sait qui a fait quoi. Seuls les utilisateurs autorisés (membres du groupe `sudo` sur Ubuntu) peuvent l'utiliser.

| Commande | Effet |
|---|---|
| `sudo commande` | exécute une commande en tant que `root` |
| `sudo -l` | liste ce que vous avez le droit de faire avec sudo |
| `sudo -i` | ouvre un shell `root` complet (à réserver aux longues interventions) |
| `su - nom` | ouvre une session sous un autre compte (demande **son** mot de passe) |

> Les commandes de cette leçon précédées de `sudo` modifient le système : exécutez-les uniquement sur une machine d'entraînement (machine virtuelle, WSL), jamais sur un serveur de production sans autorisation.

## Gérer les comptes

Ces commandes demandent les droits d'administration. Sur Ubuntu et Debian, `adduser` est un assistant interactif (il crée le dossier personnel, demande le mot de passe) ; `useradd` est la commande de bas niveau, disponible sur toutes les distributions.

```bash
sudo adduser karim
sudo useradd -m -s /bin/bash emma
sudo passwd emma
```

`-m` crée le dossier personnel et `-s` choisit le shell. `passwd` (sans argument) change votre propre mot de passe ; avec un nom et `sudo`, celui d'un autre compte.

Pour les groupes :

```bash
sudo groupadd comptabilite
sudo usermod -aG comptabilite karim
```

> Dans `usermod -aG`, le `-a` (*append*) est crucial : sans lui, `-G` **remplace** la liste des groupes secondaires, et l'utilisateur peut perdre, par exemple, son appartenance au groupe `sudo`. Le changement prend effet à la **prochaine connexion** de l'utilisateur.

Enfin, pour supprimer un compte :

```bash
sudo deluser karim
sudo userdel -r emma
```

`userdel -r` supprime aussi le dossier personnel : vérifiez d'abord qu'aucune donnée utile ne s'y trouve.

## À retenir

- Chaque fichier appartient à un utilisateur et à un groupe ; chaque programme s'exécute au nom d'un utilisateur.
- `root` (UID 0) a tous les droits ; les comptes de service isolent les programmes.
- `/etc/passwd` décrit les comptes (7 champs), `/etc/shadow` contient les empreintes de mots de passe, `/etc/group` les groupes.
- `sudo` exécute une commande avec les droits d'administration, avec votre mot de passe, et laisse une trace.
- `adduser`/`useradd`, `usermod -aG`, `passwd`, `deluser`/`userdel` gèrent les comptes ; n'oubliez jamais le `-a` de `usermod -aG`.

## Exercices

### Exercice 1 — Lire /etc/passwd

Affichez, pour chaque compte de `/etc/passwd`, uniquement le nom et le shell de connexion, puis comptez les comptes dont le shell est `/usr/sbin/nologin`.

```solution-bash
cut -d ":" -f 1,7 /etc/passwd
grep -c ":/usr/sbin/nologin$" /etc/passwd
# Le nombre dépend de votre machine : chaque logiciel installé peut ajouter son compte de service.
```

### Exercice 2 — Créer un compte de stagiaire

Écrivez (sans forcément les exécuter) les commandes qui créent l'utilisateur `stagiaire` avec un dossier personnel et le shell Bash, lui donnent un mot de passe, puis l'ajoutent au groupe existant `web` sans lui retirer ses autres groupes.

```solution-text
sudo useradd -m -s /bin/bash stagiaire
sudo passwd stagiaire
sudo usermod -aG web stagiaire

Sur Ubuntu, « sudo adduser stagiaire » remplace les deux premières commandes.
Le -a de usermod conserve les groupes existants ; le stagiaire doit se reconnecter pour en bénéficier.
```

### Exercice 3 — Analyser une ligne

Que vous apprend cette ligne de `/etc/passwd` ? `www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin`

```solution-text
- Le compte s'appelle www-data, son UID et son GID valent 33.
- Son dossier personnel est /var/www (le dossier habituel des sites web).
- Son shell est /usr/sbin/nologin : c'est un compte de service, utilisé par le serveur web,
  avec lequel personne ne peut ouvrir de session.
- Le x indique que l'empreinte du mot de passe (s'il y en a une) est dans /etc/shadow.
```
"""

M3_L2 = r"""
## Préparer le dossier d'exercice

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/partage && cd ~/atelier
echo "Bilan confidentiel" > bilan.txt
echo 'echo "Sauvegarde lancée"' > sauvegarde.sh
touch partage/planning.txt
```

## Lire les droits avec `ls -l`

```bash
cd ~/atelier
ls -l
```

```text
total 12
-rw-rw-r-- 1 sophie sophie   19 Dec  3 13:19 bilan.txt
drwxrwxr-x 2 sophie sophie 4096 Dec  3 13:19 partage
-rw-rw-r-- 1 sophie sophie   26 Dec  3 13:19 sauvegarde.sh
```

Le premier bloc de dix caractères, par exemple `-rw-rw-r--`, se lit ainsi :

| Position | Exemple | Signification |
|---|---|---|
| 1 | `-` | type : `-` fichier, `d` dossier, `l` lien |
| 2 à 4 | `rw-` | droits du **propriétaire** (*user*, `u`) |
| 5 à 7 | `rw-` | droits du **groupe** (*group*, `g`) |
| 8 à 10 | `r--` | droits des **autres** (*others*, `o`) |

Viennent ensuite le nombre de liens, le **propriétaire** (`sophie`), le **groupe** (`sophie`), la taille, la date et le nom.

## Les trois droits : r, w, x

Leur sens diffère selon qu'ils s'appliquent à un fichier ou à un dossier :

| Droit | Sur un fichier | Sur un dossier |
|---|---|---|
| `r` (*read*) | lire le contenu | lister les noms qu'il contient |
| `w` (*write*) | modifier le contenu | créer, renommer, supprimer des fichiers dedans |
| `x` (*execute*) | exécuter le fichier comme un programme | **entrer** dans le dossier (`cd`) et accéder à son contenu |
| `-` | droit absent | droit absent |

Pour décider, Linux regarde **une seule** catégorie : si vous êtes le propriétaire, ce sont les droits du propriétaire qui s'appliquent ; sinon, si vous êtes membre du groupe, ceux du groupe ; sinon, ceux des autres.

> Supprimer un fichier dépend des droits sur le **dossier** qui le contient (droit `w`), pas des droits du fichier lui-même.

## Modifier les droits : `chmod` en mode symbolique

`chmod` (*change mode*) modifie les droits. En mode symbolique, on indique **qui** (`u`, `g`, `o`, ou `a` pour tous), **l'opération** (`+` ajouter, `-` retirer, `=` fixer exactement) et **les droits** :

```bash
cd ~/atelier
chmod u+x sauvegarde.sh
chmod o-r bilan.txt
chmod g=r bilan.txt
ls -l bilan.txt sauvegarde.sh
```

```text
-rw-r----- 1 sophie sophie 19 Dec  3 13:19 bilan.txt
-rwxrw-r-- 1 sophie sophie 26 Dec  3 13:19 sauvegarde.sh
```

- `u+x` rend le script exécutable par son propriétaire ;
- `o-r` retire la lecture aux autres ;
- `g=r` fixe les droits du groupe à « lecture seule ».

Plusieurs changements peuvent se combiner avec une virgule : `chmod u+x,go-w fichier`.

## Le mode octal

Chaque droit vaut un nombre : `r` = 4, `w` = 2, `x` = 1. On additionne pour chaque catégorie, ce qui donne trois chiffres (propriétaire, groupe, autres) :

| Droits | Calcul | Chiffre |
|---|---|---|
| `rwx` | 4 + 2 + 1 | 7 |
| `rw-` | 4 + 2 | 6 |
| `r-x` | 4 + 1 | 5 |
| `r--` | 4 | 4 |
| `---` | 0 | 0 |

Les combinaisons les plus courantes :

| Octal | Droits | Usage typique |
|---|---|---|
| `644` | `rw-r--r--` | fichier ordinaire lisible par tous |
| `600` | `rw-------` | fichier privé (clé SSH, mot de passe) |
| `755` | `rwxr-xr-x` | script ou dossier accessible à tous, modifiable par le propriétaire |
| `700` | `rwx------` | dossier privé |
| `640` | `rw-r-----` | fichier lisible par le groupe seulement |

La commande `stat` affiche les droits sous les deux formes :

```bash
cd ~/atelier
chmod 600 bilan.txt
chmod 755 sauvegarde.sh
stat -c "%A %a %n" bilan.txt sauvegarde.sh
```

```text
-rw------- 600 bilan.txt
-rwxr-xr-x 755 sauvegarde.sh
```

> N'utilisez jamais `chmod 777` (tout le monde peut tout faire) pour « régler » un problème d'accès : vous ouvrez le fichier à n'importe quel compte de la machine, y compris un service piraté. Cherchez plutôt quel utilisateur ou quel groupe a réellement besoin de l'accès.

## Quand un droit manque

Voici ce que voit un utilisateur à qui un droit manque. Retirons à nous-mêmes la lecture de `bilan.txt`, puis l'exécution du script :

```bash
cd ~/atelier
chmod u-r bilan.txt
cat bilan.txt
chmod u-x sauvegarde.sh
./sauvegarde.sh
chmod u+rx bilan.txt sauvegarde.sh
./sauvegarde.sh
```

```text
cat: bilan.txt: Permission denied
bash: ./sauvegarde.sh: Permission denied
Sauvegarde lancée
```

`./sauvegarde.sh` signifie « le programme `sauvegarde.sh` du dossier courant » : le module 5 y reviendra.

> L'utilisateur `root` ignore la plupart de ces restrictions de lecture et d'écriture : c'est pour cela qu'on évite de travailler sous `root`.

## Les droits sur un dossier

Sur un dossier, `x` permet d'y entrer et `w` d'y créer des fichiers :

```bash
cd ~/atelier
chmod u-x partage
cd partage
chmod u+x,u-w partage
touch partage/notes.txt
chmod u+w partage
touch partage/notes.txt
ls partage
```

```text
bash: cd: partage: Permission denied
touch: cannot touch 'partage/notes.txt': Permission denied
notes.txt  planning.txt
```

Sans `x`, impossible d'entrer dans le dossier ; sans `w`, impossible d'y créer un fichier. Une fois les droits rétablis, tout fonctionne.

## Les droits par défaut : `umask`

Quand vous créez un fichier, ses droits ne sont pas tirés au hasard : ils partent d'un maximum (`666` pour un fichier, `777` pour un dossier) auquel on retire le **masque** `umask`.

```bash
umask
```

```text
0002
```

Avec un masque de `0002` (valeur habituelle pour les utilisateurs d'Ubuntu), un nouveau fichier reçoit `664` (`rw-rw-r--`) et un nouveau dossier `775` (`rwxrwxr-x`), comme dans la sortie de `ls -l` du début de leçon. Avec `0022`, fréquent sur d'autres distributions et pour `root`, on obtiendrait `644` et `755`. La commande `umask 077` (valable jusqu'à la fermeture du terminal) rendrait les nouveaux fichiers privés.

## À retenir

- `ls -l` affiche le type puis trois triplets de droits : propriétaire, groupe, autres.
- `r`, `w`, `x` : lire, écrire, exécuter (sur un dossier : lister, modifier le contenu, entrer).
- `chmod u+x`, `g-w`, `o=r`… en mode symbolique ; `chmod 640` en octal (r = 4, w = 2, x = 1).
- `644`/`755` pour les fichiers et scripts partagés, `600`/`700` pour le privé ; jamais `777`.
- `umask` retire des droits aux fichiers nouvellement créés.

## Exercices

### Exercice 1 — Traduire des droits

Donnez l'écriture octale de `rwxr-x---` et de `rw-r--r--`, puis l'écriture symbolique de `750` et `600`.

```solution-text
- rwxr-x--- = 7 (4+2+1), 5 (4+1), 0 → 750
- rw-r--r-- = 6, 4, 4 → 644
- 750 = rwxr-x--- (le propriétaire fait tout, le groupe lit et exécute, les autres rien)
- 600 = rw------- (lecture et écriture pour le propriétaire seulement)
```

### Exercice 2 — Protéger un fichier sensible

Créez `~/atelier/motdepasse-wifi.txt` et donnez-lui des droits tels que seul son propriétaire puisse le lire et le modifier. Vérifiez avec `stat`.

```solution-bash
cd ~/atelier
touch motdepasse-wifi.txt
chmod 600 motdepasse-wifi.txt
stat -c "%A %a %n" motdepasse-wifi.txt
# -rw------- 600 motdepasse-wifi.txt
# (Un vrai mot de passe se range plutôt dans un gestionnaire de mots de passe.)
```

### Exercice 3 — Diagnostic

Un collègue n'arrive pas à faire `cd /srv/projet` alors que `ls -ld /srv/projet` affiche `drw-r--r-- 2 admin dev 4096 …` et qu'il est membre du groupe `dev`. Expliquez le problème et proposez une correction.

```solution-text
Le groupe dev a seulement le droit r (r--) sur le dossier : il peut lister les noms, mais sans x
il ne peut pas y entrer ni accéder aux fichiers. Il manque aussi x au propriétaire.
Correction (par le propriétaire admin ou avec sudo) : chmod 750 /srv/projet
→ drwxr-x--- : admin fait tout, le groupe dev peut entrer et lire, les autres n'ont aucun accès.
```
"""

M3_L3 = r"""
## Préparer le dossier d'exercice

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/site ~/atelier/cles && cd ~/atelier
echo "<h1>Accueil</h1>" > site/index.html
echo "cle-de-demonstration" > cles/serveur.key
chmod 666 site/index.html
chmod 644 cles/serveur.key
```

## Changer de propriétaire : `chown` et `chgrp`

Seul `root` peut donner un fichier à un autre utilisateur : ces commandes s'utilisent donc avec `sudo`.

```bash
sudo chown karim rapport.txt
sudo chown karim:comptabilite rapport.txt
sudo chgrp www-data /var/www/site/index.html
sudo chown -R www-data:www-data /var/www/site
```

| Commande | Effet |
|---|---|
| `chown utilisateur fichier` | change le propriétaire |
| `chown utilisateur:groupe fichier` | change le propriétaire et le groupe |
| `chgrp groupe fichier` | change seulement le groupe |
| `-R` | applique le changement à tout le contenu d'un dossier |

> `chown -R` et `chmod -R` agissent sur des milliers de fichiers d'un coup : une erreur de chemin (par exemple `/` au lieu de `./`) peut rendre un système inutilisable. Relisez la commande avant de valider.

Un utilisateur ordinaire peut tout de même changer le groupe de **ses** fichiers vers un groupe dont il est membre, avec `chgrp`.

## Partager un dossier avec un groupe

Cas classique : l'équipe `dev` doit pouvoir lire et modifier les fichiers de `/srv/projet`, et personne d'autre ne doit y accéder. La recette :

```bash
sudo groupadd dev
sudo usermod -aG dev sophie
sudo mkdir /srv/projet
sudo chgrp dev /srv/projet
sudo chmod 2770 /srv/projet
```

Le `2` en tête du mode active le **setgid** sur le dossier, expliqué ci-dessous : les fichiers créés dedans appartiendront au groupe `dev` et non au groupe principal de leur créateur.

## Les droits spéciaux

Trois droits supplémentaires complètent `rwx`. En octal, ils forment un quatrième chiffre placé **devant** les trois autres.

| Droit | Octal | Sur un fichier exécutable | Sur un dossier | Affichage |
|---|---|---|---|---|
| setuid | 4000 | s'exécute avec les droits du **propriétaire** du fichier | (sans effet sous Linux) | `s` à la place du `x` du propriétaire |
| setgid | 2000 | s'exécute avec les droits du **groupe** du fichier | les nouveaux fichiers héritent du groupe du dossier | `s` à la place du `x` du groupe |
| sticky bit | 1000 | (sans effet) | seul le propriétaire d'un fichier peut le supprimer | `t` à la place du `x` des autres |

### Le setuid : l'exemple de `passwd`

Comment un utilisateur ordinaire peut-il changer son mot de passe, alors que `/etc/shadow` n'est modifiable que par `root` ? Grâce au setuid de la commande `passwd` :

```bash
ls -l /usr/bin/passwd
```

```text
-rwsr-xr-x 1 root root 64152 May 30  2024 /usr/bin/passwd
```

Le `s` signale que le programme s'exécute avec les droits de son propriétaire, `root`. La taille et la date dépendent de la version installée.

> Un programme setuid `root` mal écrit permet à n'importe qui de devenir administrateur : c'est une cible privilégiée des attaquants. Lors d'un audit, on liste ces fichiers et on vérifie que chacun est légitime.

```bash
find /usr/bin -perm -4000 2>/dev/null | sort
```

```text
/usr/bin/chfn
/usr/bin/chsh
/usr/bin/fusermount3
/usr/bin/gpasswd
/usr/bin/mount
/usr/bin/newgrp
/usr/bin/passwd
/usr/bin/su
/usr/bin/sudo
/usr/bin/umount
```

`-perm -4000` signifie « au moins le bit setuid ». Cette liste a été obtenue sur un Ubuntu minimal : la vôtre dépend des logiciels installés.

### Le sticky bit : l'exemple de `/tmp`

Tout le monde peut écrire dans `/tmp`, mais personne ne doit pouvoir y supprimer les fichiers des autres :

```bash
ls -ld /tmp
```

```text
drwxrwxrwt 3601 root root 131072 Dec  3 13:17 /tmp
```

Le `t` final est le sticky bit. Le nombre de liens et la taille du dossier varient beaucoup d'une machine à l'autre.

### Les poser vous-même

Vous pouvez poser ces droits sur vos propres dossiers :

```bash
cd ~/atelier
mkdir equipe depot
chmod 2775 equipe
chmod 1777 depot
ls -ld equipe depot
```

```text
drwxrwxrwt 2 sophie sophie 4096 Dec  3 13:19 depot
drwxrwsr-x 2 sophie sophie 4096 Dec  3 13:19 equipe
```

On retrouve le `s` dans le triplet du groupe de `equipe` et le `t` à la fin de `depot`. Si le droit `x` sous-jacent est absent, la lettre s'affiche en majuscule (`S`, `T`) : c'est généralement le signe d'une erreur de configuration.

## Auditer les droits avec `find`

`find -perm` repère les fichiers dont les droits posent problème. Deux formes à connaître :

| Écriture | Sens |
|---|---|
| `-perm -o=w` (ou `-perm -002`) | **tous** les droits indiqués sont présents : ici, écriture pour les autres |
| `-perm /g=r,o=r` (ou `-perm /044`) | **au moins un** des droits indiqués est présent |

Dans l'atelier, `site/index.html` est modifiable par tout le monde (`666`) et la clé `cles/serveur.key` est lisible par tous (`644`) : deux erreurs classiques.

```bash
cd ~/atelier
find . -type f -perm -o=w
find cles -name "*.key" -perm /g=r,o=r
```

```text
./site/index.html
cles/serveur.key
```

Corrigeons, puis vérifions que les deux recherches ne trouvent plus rien :

```bash
cd ~/atelier
chmod 644 site/index.html
chmod 600 cles/serveur.key
find . -type f -perm -o=w
find cles -name "*.key" -perm /g=r,o=r
stat -c "%A %n" site/index.html cles/serveur.key
```

```text
-rw-r--r-- site/index.html
-rw------- cles/serveur.key
```

## La configuration de sudo

Les autorisations de `sudo` sont définies dans `/etc/sudoers` et dans les fichiers de `/etc/sudoers.d/`. On ne les modifie **jamais** avec un éditeur ordinaire, mais avec `visudo`, qui vérifie la syntaxe avant d'enregistrer : une erreur dans ce fichier peut bloquer tout accès administrateur.

```bash
sudo visudo -f /etc/sudoers.d/sauvegarde
```

Sur Ubuntu, la ligne `%sudo ALL=(ALL:ALL) ALL` du fichier `/etc/sudoers` donne tous les droits aux membres du groupe `sudo` (le `%` désigne un groupe). On peut accorder des droits beaucoup plus restreints, par exemple une seule commande à un seul utilisateur.

## Les bonnes pratiques

- **Moindre privilège** : donnez à chaque compte et à chaque service le minimum nécessaire.
- Utilisez `sudo` commande par commande plutôt qu'une session `root` permanente.
- Partagez par **groupes** (`chgrp` + `chmod 2770`) plutôt qu'en ouvrant les droits aux « autres ».
- Fichiers secrets (clés, configurations avec mots de passe) en `600`, dossier `~/.ssh` en `700`.
- Jamais de `chmod 777` ni de `chmod -R` lancé sans relecture.
- Auditez régulièrement : fichiers modifiables par tous, programmes setuid, membres du groupe `sudo`.

## À retenir

- `chown utilisateur:groupe` et `chgrp` changent le propriétaire et le groupe (avec `sudo`).
- setuid (`4000`, `s` chez le propriétaire) : le programme s'exécute avec les droits de son propriétaire.
- setgid (`2000`) sur un dossier : les nouveaux fichiers héritent de son groupe.
- sticky bit (`1000`, `t`) : dans un dossier partagé, chacun ne supprime que ses fichiers.
- `find -perm` audite les droits ; `visudo` est le seul moyen sûr de modifier la configuration de sudo.

## Exercices

### Exercice 1 — Lire des droits spéciaux

Que signifient `-rwsr-xr-x` sur un programme, `drwxrwsr-x` et `drwxrwxrwt` sur des dossiers ? Donnez le mode octal de chacun.

```solution-text
- -rwsr-xr-x (4755) : programme setuid, il s'exécute avec les droits de son propriétaire.
- drwxrwsr-x (2775) : dossier setgid, les fichiers créés dedans héritent de son groupe.
- drwxrwxrwt (1777) : dossier ouvert à tous avec sticky bit (comme /tmp) : chacun ne peut supprimer
  que ses propres fichiers.
```

### Exercice 2 — Préparer un dossier d'équipe

Écrivez les commandes qui créent `/srv/compta`, le confient au groupe `comptabilite`, permettent aux membres du groupe de tout y faire en héritant du groupe, et interdisent tout accès aux autres.

```solution-text
sudo mkdir /srv/compta
sudo chgrp comptabilite /srv/compta
sudo chmod 2770 /srv/compta

2 = setgid (héritage du groupe), 7 = rwx pour le propriétaire, 7 = rwx pour le groupe, 0 = rien pour les autres.
```

### Exercice 3 — Mini-audit

Dans `~/atelier`, créez un fichier `public.txt` en `666`, puis écrivez la commande qui retrouve tous les fichiers modifiables par les autres et corrigez-les en `644`.

```solution-bash
cd ~/atelier
touch public.txt
chmod 666 public.txt
find . -type f -perm -o=w
# ./public.txt
find . -type f -perm -o=w -exec chmod 644 {} +
find . -type f -perm -o=w
# (plus aucun résultat)
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Processus, paquets et système
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Qu'est-ce qu'un processus ?

Un **programme** est un fichier sur le disque (`/usr/bin/sleep`, par exemple). Lorsqu'on le lance, le système crée un **processus** : le programme en cours d'exécution, avec sa mémoire et son état. Le même programme peut tourner dans plusieurs processus à la fois.

Chaque processus possède :

- un **PID** (*process identifier*), numéro unique tant qu'il tourne ;
- un **PPID**, le PID de son processus **parent** (celui qui l'a lancé) : quand vous tapez une commande, le parent est votre shell ;
- un **utilisateur** propriétaire, dont il a les droits ;
- un **état** : en cours d'exécution, endormi, arrêté…

Au démarrage, le noyau lance un premier processus (PID 1, `systemd` sur Ubuntu), ancêtre de tous les autres.

## Lister les processus : `ps`

Sans option, `ps` affiche les processus lancés depuis votre terminal :

```bash
ps
```

```text
  PID TTY          TIME CMD
26361 pts/0    00:00:00 bash
26363 pts/0    00:00:00 ps
```

Les PID sont attribués par le système : les vôtres seront différents. On y voit le shell `bash` et la commande `ps` elle-même. L'option `-o` choisit les colonnes, et `$$` désigne le PID du shell courant :

```bash
ps -o pid,ppid,stat,comm
echo $$
```

```text
  PID  PPID STAT COMMAND
26367 26366 Ss+  bash
26370 26367 R+   ps
26367
```

Le PPID de `ps` est bien le PID de `bash` : c'est le shell qui l'a lancé. Dans la colonne `STAT`, `S` signifie endormi (*sleeping*, en attente), `R` en cours d'exécution (*running*) ; d'autres lettres précisent l'état.

Pour voir **tous** les processus du système, on utilise `ps aux` (syntaxe héritée de BSD, sans tiret) :

```bash
ps aux | head -n 5
ps aux | grep sshd
```

| Colonne | Sens |
|---|---|
| `USER` | propriétaire du processus |
| `PID` | identifiant |
| `%CPU`, `%MEM` | part du processeur et de la mémoire utilisés |
| `STAT` | état |
| `START`, `TIME` | heure de lancement, temps processeur consommé |
| `COMMAND` | commande complète |

La sortie dépend entièrement de la machine. `pgrep nom` affiche directement les PID des processus dont le nom correspond.

## Surveiller en direct : `top` et `htop`

`top` affiche les processus en temps réel, triés par consommation du processeur, avec en en-tête la charge du système et l'utilisation de la mémoire. Touches utiles : `M` trie par mémoire, `P` par processeur, `k` envoie un signal à un processus, `q` quitte.

```bash
top
```

`htop` offre la même chose en plus lisible (couleurs, souris) ; il s'installe avec `sudo apt install htop` (leçon suivante).

## Premier plan et arrière-plan

Une commande lancée normalement occupe le terminal jusqu'à sa fin : elle est au **premier plan** (*foreground*). Ajoutez `&` à la fin pour la lancer en **arrière-plan** (*background*) et garder la main :

```bash
sleep 300 &
jobs
```

```text
[1]+  Running                 sleep 300 &
```

Dans un terminal interactif, le shell affiche aussi, au lancement, une ligne du type `[1] 12345` : le numéro de **tâche** (*job*) entre crochets, puis le PID.

| Commande | Effet |
|---|---|
| `commande &` | lance en arrière-plan |
| `jobs` | liste les tâches du terminal |
| `Ctrl` + `Z` | suspend la tâche au premier plan |
| `bg %1` | relance la tâche 1 en arrière-plan |
| `fg %1` | ramène la tâche 1 au premier plan |
| `Ctrl` + `C` | interrompt la tâche au premier plan |

> Les tâches d'arrière-plan sont liées au terminal : en le fermant, vous les arrêtez en général aussi. Pour un traitement long qui doit survivre à la déconnexion, on utilise `nohup commande &`, un multiplexeur comme `tmux`, ou mieux un service (leçon suivante).

## Envoyer un signal : `kill`

Malgré son nom, `kill` **envoie un signal** à un processus. Les plus importants :

| Signal | Numéro | Effet |
|---|---|---|
| `SIGTERM` | 15 | demande poliment de s'arrêter (défaut de `kill`) ; le programme peut faire le ménage |
| `SIGKILL` | 9 | arrêt immédiat et forcé par le noyau, impossible à ignorer |
| `SIGINT` | 2 | interruption, envoyé par `Ctrl` + `C` |
| `SIGHUP` | 1 | « fin de terminal » ; beaucoup de services l'utilisent pour relire leur configuration |
| `SIGSTOP` / `SIGCONT` | 19 / 18 | suspendre / reprendre (sur Linux x86) |

`kill -l` traduit un numéro en nom :

```bash
kill -l 15
kill -l 9
```

```text
TERM
KILL
```

On désigne la cible par son PID ou, dans le même terminal, par son numéro de tâche. Arrêtons la tâche `sleep 300` lancée plus haut ; `jobs -l` affiche aussi son PID (le vôtre sera différent) :

```bash
jobs -l
kill %1
sleep 1
jobs
```

```text
[1]+ 28456 Running                 sleep 300 &
```

`kill %1` a envoyé SIGTERM à la tâche 1, qui s'est terminée : le second `jobs` n'affiche plus rien. Dans un terminal interactif, le shell signale en outre la fin de la tâche juste avant l'invite suivante, par une ligne du type `[1]+  Terminated  sleep 300`. Avec un PID, on écrit `kill 12345` (SIGTERM), puis, si le processus ne répond pas, `kill -9 12345`.

> Commencez toujours par `SIGTERM` : `SIGKILL` coupe le programme sans lui laisser le temps d'enregistrer ses données ni de fermer ses fichiers. Et vous ne pouvez envoyer un signal qu'à **vos** processus ; ceux des autres utilisateurs demandent `sudo`.

`pkill nom` et `killall nom` envoient un signal à tous les processus portant ce nom : pratique mais risqué si le nom est trop général.

## Priorités : `nice`

Chaque processus a une **priorité** réglable, la valeur *nice*, de -20 (le plus prioritaire) à 19 (le plus « gentil » envers les autres). Un utilisateur ordinaire peut seulement baisser la priorité de ses processus :

```bash
nice -n 10 tar czf ~/atelier.tar.gz -C ~ atelier
```

Cette commande archive le dossier d'exercice avec une priorité abaissée : le reste du système reste fluide pendant la compression.

Les valeurs négatives et `renice` sur les processus des autres demandent `sudo`.

## À retenir

- Un processus est un programme en cours d'exécution, identifié par son PID ; son parent est désigné par le PPID.
- `ps` (votre terminal), `ps aux` (tout le système), `pgrep`, `top`/`htop` (temps réel).
- `&` lance en arrière-plan ; `jobs`, `fg`, `bg` et `Ctrl` + `Z` gèrent les tâches du terminal.
- `kill` envoie un signal : SIGTERM (15) d'abord, SIGKILL (9) en dernier recours.
- `nice` abaisse la priorité d'un traitement lourd.

## Exercices

### Exercice 1 — Identifier son shell

Affichez le PID de votre shell, puis lancez `ps -o pid,ppid,comm` et vérifiez que le PPID de `ps` correspond.

```solution-bash
echo $$
ps -o pid,ppid,comm
# Le PPID de la ligne ps est égal au nombre affiché par echo $$ : le shell a lancé ps.
```

### Exercice 2 — Gérer une tâche

Lancez `sleep 600` au premier plan, suspendez-le, relancez-le en arrière-plan, vérifiez avec `jobs`, puis arrêtez-le proprement.

```solution-text
sleep 600          (le terminal est occupé)
Ctrl + Z           → [1]+  Stopped   sleep 600
bg %1              → la tâche repart en arrière-plan
jobs               → [1]+  Running   sleep 600 &
kill %1            → envoie SIGTERM ; le shell signale ensuite Terminated
```

### Exercice 3 — Un processus récalcitrant

Un programme `rapport` ne répond plus. Décrivez la démarche pour l'arrêter.

```solution-text
1. Trouver son PID : pgrep -l rapport (ou ps aux | grep rapport).
2. Demander l'arrêt : kill PID (SIGTERM), puis attendre quelques secondes.
3. Vérifier : pgrep rapport. S'il tourne encore : kill -9 PID (SIGKILL), en sachant
   que les données non enregistrées seront perdues.
4. Si le processus appartient à un autre utilisateur ou à un service : sudo kill PID,
   ou mieux sudo systemctl restart <service> pour un service.
```
"""

M4_L2 = r"""
## Installer des logiciels : les paquets

Sous Linux, on installe rarement un logiciel en téléchargeant un fichier sur un site web. On passe par le **gestionnaire de paquets** de la distribution. Un **paquet** contient le logiciel, ses fichiers de configuration et la liste de ses **dépendances** (les autres paquets dont il a besoin). Les paquets proviennent de **dépôts** (*repositories*) : des serveurs maintenus par la distribution, dont le contenu est signé numériquement.

| Famille | Distributions | Gestionnaire | Format |
|---|---|---|---|
| Debian | Debian, Ubuntu, Mint, Kali | `apt` (et `dpkg` en bas niveau) | `.deb` |
| Red Hat | Fedora, RHEL, Rocky Linux | `dnf` (et `rpm` en bas niveau) | `.rpm` |
| Arch | Arch Linux | `pacman` | |

> Installer depuis les dépôts officiels est aussi une mesure de sécurité : les paquets sont vérifiés et les mises à jour de sécurité arrivent par le même canal. Méfiez-vous des scripts d'installation trouvés en ligne, à copier-coller avec `sudo`.

Toutes les commandes `apt` de cette leçon qui modifient le système demandent `sudo`. Elles n'ont pas été exécutées pour préparer cette leçon (elles modifieraient la machine et demandent un accès réseau) : leur effet est décrit, sans reproduire de sortie.

## Les commandes `apt` essentielles

```bash
sudo apt update
sudo apt upgrade
```

- `apt update` **télécharge la liste** des paquets disponibles depuis les dépôts. Il n'installe rien.
- `apt upgrade` **installe les nouvelles versions** des paquets déjà présents, d'après cette liste.

On les lance donc toujours dans cet ordre. Pour installer, supprimer ou chercher :

```bash
sudo apt install htop tree
sudo apt remove tree
sudo apt purge tree
sudo apt autoremove
apt search "disk usage"
apt show htop
```

| Commande | Effet |
|---|---|
| `apt install paquet` | installe le paquet et ses dépendances (confirmation demandée) |
| `apt remove paquet` | désinstalle en gardant les fichiers de configuration |
| `apt purge paquet` | désinstalle **et** supprime la configuration |
| `apt autoremove` | supprime les dépendances devenues inutiles |
| `apt search mot` | cherche dans les noms et descriptions (sans `sudo`) |
| `apt show paquet` | affiche la description, la version, les dépendances (sans `sudo`) |
| `apt list --installed` | liste les paquets installés |

Pour savoir quel programme se cache derrière une commande, ou si elle est installée, `command -v` est un réflexe simple :

```bash
command -v bash
command -v commande-inexistante || echo "Non installée"
```

```text
/usr/bin/bash
Non installée
```

Et pour connaître la distribution et sa version, lisez `/etc/os-release` :

```bash
head -n 2 /etc/os-release
```

```text
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
```

Cette sortie provient de la machine utilisée pour préparer la leçon ; la vôtre indique votre propre version.

## Les services et `systemctl`

Un **service** (ou *démon*, *daemon*) est un programme qui tourne en arrière-plan sans interface : serveur web, serveur SSH, planificateur de tâches… Sur Ubuntu comme sur la plupart des distributions actuelles, ils sont gérés par **systemd**, que l'on pilote avec `systemctl`.

```bash
systemctl status ssh
sudo systemctl restart ssh
sudo systemctl enable --now nginx
systemctl list-units --type=service --state=running
```

| Commande | Effet |
|---|---|
| `systemctl status nom` | état du service (actif ou non, PID, dernières lignes de journal) |
| `start` / `stop` | démarre / arrête maintenant |
| `restart` | arrête puis redémarre (après une modification de configuration) |
| `reload` | relit la configuration sans couper le service, si le service le permet |
| `enable` / `disable` | active / désactive le démarrage automatique au boot |
| `enable --now` | active au démarrage **et** démarre tout de suite |
| `is-active nom` | répond simplement `active` ou `inactive` |

> `start` et `enable` sont indépendants : un service démarré mais non activé ne redémarrera pas après un redémarrage de la machine ; un service activé mais non démarré ne tourne pas encore.

Le nom exact d'un service dépend de la distribution : le serveur SSH s'appelle `ssh` sur Ubuntu et `sshd` sur Fedora, par exemple.

## Les journaux : `journalctl` et `/var/log`

systemd centralise les messages des services dans un **journal**, consulté avec `journalctl` :

```bash
journalctl -u ssh
journalctl -u ssh --since "1 hour ago"
journalctl -p err -b
journalctl -f
```

| Option | Effet |
|---|---|
| `-u nom` | messages d'un seul service (*unit*) |
| `--since`, `--until` | fenêtre de temps (`"2026-11-02 08:00"`, `"yesterday"`, `"1 hour ago"`) |
| `-p err` | seulement les messages de priorité « erreur » ou plus grave |
| `-b` | depuis le dernier démarrage |
| `-f` | suivi en direct, comme `tail -f` |
| `-n 50` | les 50 dernières lignes |

Beaucoup de journaux existent aussi sous forme de fichiers texte dans `/var/log`. Sur Ubuntu, on y trouve notamment `syslog` (messages généraux) et `auth.log` (connexions, utilisations de `sudo`), dont la lecture demande en général d'appartenir au groupe `adm` ou d'utiliser `sudo`. Tous les outils du module 2 s'y appliquent :

```bash
sudo grep "Failed password" /var/log/auth.log | tail -n 5
```

Cette commande montre les derniers échecs de connexion SSH par mot de passe : un réflexe de base pour repérer une attaque par force brute.

## Planifier des tâches : `cron`

Le service **cron** exécute des commandes à heure fixe. Chaque utilisateur édite sa table de tâches avec `crontab -e` et la consulte avec `crontab -l`. Une ligne comporte cinq champs de date, puis la commande :

```text
# minute  heure  jour-du-mois  mois  jour-de-semaine  commande
30 2 * * * /home/sophie/bin/sauvegarde.sh
*/15 * * * * /home/sophie/bin/verifier.sh
0 8 * * 1-5 /home/sophie/bin/rapport.sh
```

| Champ | Valeurs | Exemple |
|---|---|---|
| minute | 0–59 | `30` |
| heure | 0–23 | `2` |
| jour du mois | 1–31 | `*` (tous) |
| mois | 1–12 | `*` |
| jour de la semaine | 0–7 (0 et 7 = dimanche) | `1-5` (lundi à vendredi) |

Ces trois lignes signifient : chaque nuit à 2 h 30 ; toutes les 15 minutes ; à 8 h 00 du lundi au vendredi.

> Une tâche cron s'exécute sans terminal et avec un environnement minimal : utilisez des **chemins absolus** et redirigez la sortie vers un fichier (`>> /home/sophie/cron.log 2>&1`) pour pouvoir diagnostiquer les erreurs.

Sur les systèmes récents, les **timers systemd** offrent une alternative à cron, mieux intégrée au journal ; cron reste très répandu et plus simple pour débuter.

## À retenir

- Les logiciels s'installent depuis les dépôts signés de la distribution, via le gestionnaire de paquets.
- `apt update` (liste) puis `apt upgrade` (mises à jour) ; `install`, `remove`, `purge`, `autoremove`, `search`, `show`.
- `systemctl status/start/stop/restart/enable` gère les services systemd ; `start` ≠ `enable`.
- `journalctl -u service`, `-p err`, `--since`, `-f` ; les fichiers de `/var/log` complètent le journal.
- `crontab -e` planifie des tâches : cinq champs de date, puis la commande avec des chemins absolus.

## Exercices

### Exercice 1 — Installer et vérifier

Écrivez la suite de commandes qui met à jour la liste des paquets, installe `htop`, vérifie que la commande est disponible, puis la désinstalle avec sa configuration.

```solution-text
sudo apt update
sudo apt install htop
command -v htop        → /usr/bin/htop si l'installation a réussi
sudo apt purge htop
sudo apt autoremove    (supprime les éventuelles dépendances devenues inutiles)
```

### Exercice 2 — Un service web

Vous venez d'installer le serveur web `nginx` et de modifier sa configuration. Quelles commandes permettent de l'activer au démarrage, de le démarrer immédiatement, de prendre en compte la nouvelle configuration et de consulter ses erreurs de la dernière heure ?

```solution-text
sudo systemctl enable --now nginx                  (activation au démarrage + démarrage)
sudo systemctl reload nginx                        (relit la configuration sans coupure ; restart sinon)
systemctl status nginx                             (vérifier qu'il est active (running))
journalctl -u nginx -p err --since "1 hour ago"    (erreurs de la dernière heure)
```

### Exercice 3 — Lire une crontab

Que font ces lignes ? `0 3 * * 0 /opt/outils/nettoyage.sh` et `*/10 9-18 * * 1-5 /opt/outils/ping.sh`

```solution-text
- 0 3 * * 0 : tous les dimanches à 3 h 00, lance nettoyage.sh.
- */10 9-18 * * 1-5 : toutes les 10 minutes, de 9 h à 18 h 59, du lundi au vendredi, lance ping.sh
  (la plage d'heures 9-18 inclut toute l'heure 18 : 18:00, 18:10… 18:50).
```
"""

M4_L3 = r"""
## Préparer le dossier d'exercice

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/site/images ~/atelier/sauvegardes && cd ~/atelier
echo "<h1>Accueil</h1>" > site/index.html
echo "<h1>Contact</h1>" > site/contact.html
head -c 20000 /dev/zero > site/images/logo.png
```

`/dev/zero` est un fichier spécial qui produit des octets nuls à l'infini : `head -c 20000` en garde 20 000 pour simuler une image.

## L'espace disque : `df` et `du`

`df` (*disk free*) affiche l'espace occupé et disponible sur chaque système de fichiers monté ; `-h` donne des tailles lisibles :

```bash
df -h
df -h /home
```

La sortie dépend évidemment de votre machine. Les colonnes : `Size` (taille), `Used` (occupé), `Avail` (disponible), `Use%` (taux d'occupation) et `Mounted on` (point de montage). Un disque plein à 100 % provoque des pannes en cascade (journaux qui ne s'écrivent plus, bases de données bloquées) : c'est l'une des premières vérifications en cas d'incident.

`du` (*disk usage*) mesure la place occupée par des fichiers et dossiers :

```bash
cd ~/atelier
du -sh site
du -h site
```

```text
36K     site
24K     site/images
36K     site
```

`-s` donne seulement le total, `-h` des tailles lisibles. Les tailles affichées sont la place réellement occupée sur le disque, qui se compte par blocs (souvent 4 Kio) : un fichier de 17 octets occupe tout de même 4.0K. Les valeurs peuvent légèrement différer selon le système de fichiers.

Pour trouver ce qui remplit un disque, combinez `du` et `sort` :

```bash
du -sh /var/* 2>/dev/null | sort -h | tail -n 5
```

`sort -h` sait trier les tailles lisibles (`4.0K` < `12M` < `2G`).

## Les archives : `tar`

`tar` regroupe des fichiers et dossiers dans une seule **archive**, souvent compressée avec gzip (extension `.tar.gz` ou `.tgz`). C'est l'outil standard des sauvegardes et des échanges de fichiers sous Linux.

| Option | Sens |
|---|---|
| `c` | créer une archive (*create*) |
| `t` | lister le contenu |
| `x` | extraire (*extract*) |
| `z` | compresser / décompresser avec gzip |
| `f fichier` | nom de l'archive (toujours en dernier dans le groupe d'options) |
| `v` | afficher les fichiers traités (*verbose*) |
| `-C dossier` | se placer dans ce dossier avant d'agir |

Créer une archive compressée du site :

```bash
cd ~/atelier
tar czf sauvegardes/site.tar.gz site
ls sauvegardes
```

```text
site.tar.gz
```

Lister son contenu sans l'extraire (`sort` rend l'ordre indépendant du système) :

```bash
cd ~/atelier
tar tzf sauvegardes/site.tar.gz | sort
```

```text
site/
site/contact.html
site/images/
site/images/logo.png
site/index.html
```

Les 20 000 octets nuls de `logo.png` se compressent extrêmement bien : l'archive est beaucoup plus petite que les fichiers d'origine (vérifiez avec `ls -l sauvegardes`). Une vraie image, déjà compressée, ne gagnerait presque rien.

Restaurer dans un autre dossier avec `-C` :

```bash
cd ~/atelier
mkdir restauration
tar xzf sauvegardes/site.tar.gz -C restauration
ls -R restauration
```

```text
restauration:
site

restauration/site:
contact.html  images  index.html

restauration/site/images:
logo.png
```

> Testez vos sauvegardes : une archive qui n'a jamais été restaurée n'est pas une sauvegarde fiable. Lister son contenu (`tar tzf`) ou la restaurer dans un dossier de test ne coûte que quelques secondes.

`zip` et `unzip` existent aussi sous Linux, surtout pour échanger avec Windows ; ils ne sont pas toujours installés par défaut.

## Les bases du réseau

Les commandes de cette section interrogent ou modifient la configuration réseau ; elles n'ont pas été exécutées pour préparer la leçon et leur sortie dépend entièrement de votre machine.

### Adresses et connectivité

```bash
ip a
ip route
ping -c 4 exemple.fr
```

- `ip a` (*address*) liste les interfaces réseau et leurs adresses IP : `lo` est l'interface locale (`127.0.0.1`), les autres portent des noms comme `eth0`, `enp0s3` ou `wlp2s0`.
- `ip route` affiche les routes, dont la **passerelle par défaut** (`default via …`), le routeur vers Internet.
- `ping -c 4` envoie quatre paquets de test et mesure le temps de réponse. Sans `-c`, il tourne jusqu'à `Ctrl` + `C`. Certains serveurs ne répondent pas au ping par choix : une absence de réponse ne prouve pas qu'ils sont hors ligne.

Les noms d'hôtes sont traduits en adresses par le DNS ; le fichier `/etc/hosts` permet de forcer localement une correspondance.

### Qui écoute sur la machine ? `ss`

```bash
ss -tuln
sudo ss -tulnp
```

`ss` liste les connexions et les **ports en écoute** : `-t` TCP, `-u` UDP, `-l` en écoute (*listening*), `-n` numéros au lieu de noms, `-p` programme concerné (avec `sudo` pour tous les voir). Un port en écoute sur `0.0.0.0` ou `[::]` est accessible depuis le réseau ; sur `127.0.0.1`, seulement depuis la machine elle-même. Repérer un port ouvert inattendu est un réflexe de sécurité essentiel.

### Récupérer une page : `curl`

```bash
curl -I https://exemple.fr
curl -o page.html https://exemple.fr
```

`-I` affiche seulement les en-têtes de la réponse HTTP (code, type de contenu) ; `-o` enregistre la réponse dans un fichier.

## Se connecter à distance : SSH

**SSH** (*Secure Shell*) ouvre un terminal chiffré sur une machine distante. C'est ainsi qu'on administre la quasi-totalité des serveurs Linux.

```bash
ssh sophie@203.0.113.10
ssh-keygen -t ed25519
ssh-copy-id sophie@203.0.113.10
scp rapport.pdf sophie@203.0.113.10:/home/sophie/
```

- `ssh utilisateur@machine` se connecte (port 22 par défaut, `-p` pour un autre port). À la première connexion, SSH affiche l'**empreinte** de la clé du serveur : vérifiez-la auprès de l'administrateur avant d'accepter.
- `ssh-keygen -t ed25519` crée une **paire de clés** : la clé privée (`~/.ssh/id_ed25519`, à garder secrète, en `600`, protégée par une phrase de passe) et la clé publique (`~/.ssh/id_ed25519.pub`, que l'on peut diffuser).
- `ssh-copy-id` installe votre clé publique sur le serveur (dans `~/.ssh/authorized_keys`) : vous vous connectez ensuite sans mot de passe.
- `scp` copie des fichiers à travers SSH (`rsync` fait de même, en ne transférant que les différences).

> Sur un serveur exposé à Internet, la configuration recommandée est l'authentification par clés uniquement, sans connexion directe de `root` (réglages `PasswordAuthentication no` et `PermitRootLogin no` du fichier `/etc/ssh/sshd_config`). Gardez une session ouverte pendant que vous testez la nouvelle configuration, pour ne pas vous enfermer dehors.

## Un pare-feu simple : `ufw`

Ubuntu fournit **ufw** (*Uncomplicated Firewall*), une interface simplifiée au pare-feu du noyau :

```bash
sudo ufw allow OpenSSH
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
```

L'ordre compte : autorisez **SSH avant d'activer** le pare-feu, sinon vous risquez de couper votre propre connexion à un serveur distant. La politique par défaut d'ufw bloque les connexions entrantes non autorisées et laisse passer les sortantes.

## À retenir

- `df -h` : place libre par système de fichiers ; `du -sh` : taille d'un dossier ; `sort -h` trie les tailles lisibles.
- `tar czf` crée, `tar tzf` liste, `tar xzf … -C dossier` extrait une archive compressée.
- `ip a`, `ip route`, `ping -c`, `ss -tuln` et `curl` pour diagnostiquer le réseau.
- `ssh`, `ssh-keygen`, `ssh-copy-id`, `scp` : administration à distance, de préférence par clés.
- `ufw allow` puis `ufw enable` : autorisez SSH avant d'activer le pare-feu.

## Exercices

### Exercice 1 — Archiver avec la date

Créez dans `~/atelier/sauvegardes` une archive compressée du dossier `site` dont le nom contient la date du jour, par exemple `site-2026-11-02.tar.gz`, puis listez son contenu.

```solution-bash
cd ~/atelier
tar czf "sauvegardes/site-$(date +%F).tar.gz" site
ls sauvegardes
tar tzf "sauvegardes/site-$(date +%F).tar.gz"
# $(date +%F) est remplacé par la date du jour au format AAAA-MM-JJ (module 5).
```

### Exercice 2 — Le disque est plein

Un serveur signale « No space left on device ». Quelles commandes lancez-vous pour trouver la cause ?

```solution-text
1. df -h : quel système de fichiers est plein (Use% à 100 %) ?
2. sudo du -sh /var/* 2>/dev/null | sort -h | tail : quel dossier est le plus gros ?
   Recommencer dans le dossier trouvé (souvent /var/log, /var/lib, /home ou /tmp).
3. Identifier les fichiers en cause (journaux qui ont grossi, vieilles sauvegardes),
   puis les archiver ou les supprimer en connaissance de cause, jamais au hasard.
```

### Exercice 3 — Sécuriser un nouveau serveur

Listez, dans l'ordre, les étapes pour accéder à un nouveau serveur Ubuntu par clé SSH et n'y laisser ouverts que SSH et HTTPS.

```solution-text
1. Sur votre poste : ssh-keygen -t ed25519 (avec une phrase de passe).
2. ssh-copy-id sophie@serveur, puis ssh sophie@serveur : la connexion se fait par clé.
3. Sur le serveur : sudo ufw allow OpenSSH, puis sudo ufw allow 443/tcp.
4. sudo ufw enable, puis sudo ufw status verbose pour vérifier.
5. Désactiver l'authentification par mot de passe et la connexion root dans /etc/ssh/sshd_config,
   redémarrer le service SSH, et tester depuis une seconde session avant de fermer la première.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Scripts Bash
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi écrire des scripts ?

Un **script** Bash est un fichier texte qui contient une suite de commandes, exécutées les unes après les autres comme si vous les tapiez. Dès qu'une tâche se répète (sauvegarde, analyse de journaux, création de comptes, vérifications de sécurité), l'écrire dans un script la rend rapide, reproductible et planifiable avec cron. Tout ce que vous avez appris jusqu'ici s'utilise tel quel dans un script.

## Préparer le dossier d'exercice

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/scripts ~/atelier/donnees && cd ~/atelier/scripts
cat > ~/atelier/donnees/contacts.csv <<'FIN'
nom;ville;service
Benali;Paris;Support
Martin;Lyon;Ventes
Rossi;Paris;Technique
Haddad;Marseille;Support
Dubois;Lille;Ventes
FIN
```

## Votre premier script

Ouvrez un nouveau fichier avec `nano ~/atelier/scripts/bonjour.sh` et saisissez :

**Fichier `bonjour.sh`** :

```bash
#!/usr/bin/env bash
# Mon premier script : il salue l'utilisateur.
echo "Bonjour $USER !"
echo "Vous êtes dans le dossier : $(pwd)"
```

- La première ligne, le **shebang** (`#!`), indique quel interpréteur doit exécuter le fichier. `#!/usr/bin/env bash` cherche `bash` dans le `PATH` ; `#!/bin/bash` est aussi très courant.
- Les lignes commençant par `#` sont des **commentaires**, ignorés par Bash. Utilisez-les pour expliquer le rôle du script.
- `$USER` contient votre nom d'utilisateur et `$(pwd)` est remplacé par le résultat de la commande `pwd` (nous y revenons plus bas).

## Exécuter un script

Deux façons de le lancer :

```bash
cd ~/atelier/scripts
bash bonjour.sh
./bonjour.sh
chmod +x bonjour.sh
./bonjour.sh
```

```text
Bonjour sophie !
Vous êtes dans le dossier : /home/sophie/atelier/scripts
bash: ./bonjour.sh: Permission denied
Bonjour sophie !
Vous êtes dans le dossier : /home/sophie/atelier/scripts
```

- `bash bonjour.sh` demande explicitement à Bash de lire le fichier : aucun droit d'exécution n'est nécessaire.
- `./bonjour.sh` exécute le fichier comme un programme : il faut d'abord le rendre exécutable avec `chmod +x` (module 3). Le `./` est indispensable, car par sécurité le shell ne cherche pas les commandes dans le dossier courant, seulement dans les dossiers listés par la variable `PATH`.

> Écrivez vos scripts sous Linux, ou réglez votre éditeur sur des fins de ligne « LF ». Un fichier enregistré sous Windows (fins de ligne « CRLF ») provoque des erreurs déroutantes du type `$'\r': command not found`.

## Les variables

On crée une variable avec `nom=valeur`, **sans espace** autour du `=`, et on lit sa valeur avec `$nom` :

```bash
prenom="Sophie"
ville="Lyon"
echo "Bonjour $prenom, vous habitez à $ville."
```

```text
Bonjour Sophie, vous habitez à Lyon.
```

Avec des espaces (`prenom = "Sophie"`), Bash croirait que vous lancez une commande nommée `prenom` et afficherait une erreur « command not found ».

Quand le nom de la variable est collé à d'autres caractères, entourez-le d'accolades :

```bash
fichier="rapport"
echo "$fichier_2026.txt"
echo "${fichier}_2026.txt"
```

```text
.txt
rapport_2026.txt
```

La première ligne cherche une variable `fichier_2026`, qui n'existe pas : elle affiche seulement `.txt`. Une variable inexistante vaut une chaîne vide, sans erreur, ce qui peut avoir des conséquences graves (leçon suivante).

## Guillemets doubles, simples et échappement

| Écriture | Effet |
|---|---|
| `"…"` | les variables et `$(…)` sont remplacées ; les espaces sont préservés |
| `'…'` | tout est pris **littéralement**, sans aucun remplacement |
| `\` | rend littéral le caractère suivant (`\$`, `\"`) |

```bash
prenom="Sophie"
echo "Bonjour $prenom"
echo 'Bonjour $prenom'
echo "Le prix est de 10 \$"
```

```text
Bonjour Sophie
Bonjour $prenom
Le prix est de 10 $
```

> Règle d'or : entourez **toujours** vos variables de guillemets doubles (`"$fichier"`). Sans eux, un nom de fichier contenant une espace est découpé en plusieurs mots, et un `rm $fichier` peut supprimer autre chose que prévu.

## Récupérer le résultat d'une commande : `$(…)`

La **substitution de commande** `$(commande)` est remplacée par ce que la commande affiche. On peut la stocker dans une variable :

```bash
cd ~/atelier/donnees
nb=$(tail -n +2 contacts.csv | wc -l)
echo "Le fichier contient $nb contacts."
echo "Le premier est : $(sed -n 2p contacts.csv | cut -d ";" -f 1)"
```

```text
Le fichier contient 5 contacts.
Le premier est : Benali
```

`sed -n 2p` affiche uniquement la 2ᵉ ligne d'un fichier. Une autre utilisation courante est de dater un fichier : `"rapport-$(date +%F).txt"` donne par exemple `rapport-2026-11-02.txt`.

## Calculer : `$(( … ))`

Bash calcule sur des **nombres entiers** avec `$(( … ))`. À l'intérieur, le `$` devant les variables est facultatif :

```bash
a=17
b=5
echo "Somme : $((a + b))"
echo "Produit : $((a * b))"
echo "Quotient entier : $((a / b)), reste : $((a % b))"
```

```text
Somme : 22
Produit : 85
Quotient entier : 3, reste : 2
```

La division est **entière** : `17 / 5` donne `3`. Pour des calculs décimaux, on fait appel à d'autres outils (`awk`, `bc`, Python).

## Les arguments d'un script

Les mots tapés après le nom du script sont ses **arguments**, accessibles par des variables spéciales :

| Variable | Contenu |
|---|---|
| `$0` | le nom du script tel qu'il a été appelé |
| `$1`, `$2`… | le 1er, le 2ᵉ… argument |
| `$#` | le nombre d'arguments |
| `$@` | tous les arguments (à écrire `"$@"`) |

**Fichier `args.sh`** :

```bash
#!/usr/bin/env bash
echo "Script : $0"
echo "Nombre d'arguments : $#"
echo "Premier : $1"
echo "Deuxième : $2"
echo "Tous : $@"
```

```bash
cd ~/atelier/scripts
chmod +x args.sh
./args.sh rapport "mon fichier.txt" 42
```

```text
Script : ./args.sh
Nombre d'arguments : 3
Premier : rapport
Deuxième : mon fichier.txt
Tous : rapport mon fichier.txt 42
```

Les guillemets autour de `"mon fichier.txt"` en font **un seul** argument, malgré l'espace.

## Lire une saisie : `read`

`read` lit une ligne sur l'entrée standard et la range dans une variable ; `-p` affiche une question et `-r` conserve les barres obliques inverses telles quelles (à mettre systématiquement) :

**Fichier `question.sh`** :

```bash
#!/usr/bin/env bash
read -r -p "Votre prénom : " prenom
echo "Enchanté, $prenom !"
```

Lancé dans un terminal, le script affiche la question et attend votre saisie. On peut aussi lui fournir la réponse par un pipe, par exemple dans un test automatique ; la question n'est alors pas affichée, car `read -p` ne l'écrit que si l'entrée vient d'un terminal :

```bash
cd ~/atelier/scripts
echo "Karim" | bash question.sh
```

```text
Enchanté, Karim !
```

## Le code de retour : `$?`

Toute commande se termine par un **code de retour** (*exit status*) : `0` signifie succès, toute autre valeur (1 à 255) un échec. La variable `$?` contient le code de la dernière commande :

```bash
cd ~/atelier/donnees
grep -q Lyon contacts.csv
echo "Code de grep (trouvé) : $?"
grep -q Nantes contacts.csv
echo "Code de grep (non trouvé) : $?"
ls fichier-absent 2>/dev/null
echo "Code de ls : $?"
```

```text
Code de grep (trouvé) : 0
Code de grep (non trouvé) : 1
Code de ls : 2
```

Ce sont ces codes qu'utilisent `&&` et `||` (module 2) et les conditions `if` (leçon suivante). Dans vos scripts, l'instruction `exit n` termine le script avec le code `n` : `exit 0` en cas de succès, `exit 1` (ou plus) en cas d'erreur.

## À retenir

- Un script commence par le shebang `#!/usr/bin/env bash` ; `chmod +x` puis `./script.sh` pour le lancer.
- `nom=valeur` sans espace ; `"$nom"` toujours entre guillemets doubles ; `${nom}` quand il est collé à du texte.
- `$(commande)` récupère une sortie, `$(( … ))` calcule sur des entiers.
- `$1`, `$2`, `$#`, `"$@"` donnent accès aux arguments ; `read -r -p` lit une saisie.
- `$?` contient le code de retour : 0 = succès ; `exit n` termine un script avec le code `n`.

## Exercices

### Exercice 1 — Carte de visite

Écrivez un script `carte.sh` qui reçoit un prénom et une ville en arguments et affiche « Sophie habite à Lyon. ». Testez-le.

```solution-bash
cd ~/atelier/scripts
cat > carte.sh <<'FIN'
#!/usr/bin/env bash
echo "$1 habite à $2."
FIN
chmod +x carte.sh
./carte.sh Sophie Lyon
# Sophie habite à Lyon.
```

### Exercice 2 — Compter les lignes d'un fichier

Écrivez un script `compter.sh` qui affiche « FICHIER contient N lignes » pour le fichier passé en premier argument.

```solution-bash
cd ~/atelier/scripts
cat > compter.sh <<'FIN'
#!/usr/bin/env bash
nb=$(wc -l < "$1")
echo "$1 contient $nb lignes"
FIN
chmod +x compter.sh
./compter.sh ../donnees/contacts.csv
# ../donnees/contacts.csv contient 6 lignes
```

### Exercice 3 — Convertir des minutes

Écrivez un script `duree.sh` qui reçoit un nombre de minutes et affiche la conversion en heures et minutes : `./duree.sh 135` doit afficher `135 minutes = 2 h 15 min`.

```solution-bash
cd ~/atelier/scripts
cat > duree.sh <<'FIN'
#!/usr/bin/env bash
minutes="$1"
echo "$minutes minutes = $((minutes / 60)) h $((minutes % 60)) min"
FIN
chmod +x duree.sh
./duree.sh 135
# 135 minutes = 2 h 15 min
```
"""

M5_L2 = r"""
## Préparer le dossier d'exercice

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/scripts ~/atelier/donnees && cd ~/atelier/scripts
cat > ~/atelier/donnees/contacts.csv <<'FIN'
nom;ville;service
Benali;Paris;Support
Martin;Lyon;Ventes
Rossi;Paris;Technique
Haddad;Marseille;Support
Dubois;Lille;Ventes
FIN
echo "Ordre du jour" > ~/atelier/donnees/reunion.txt
```

## Les conditions : `if`

```text
if condition; then
    commandes si vrai
elif autre_condition; then
    commandes sinon, si l'autre condition est vraie
else
    commandes sinon
fi
```

La « condition » est en réalité **une commande** : elle est considérée comme vraie si son code de retour vaut 0. On utilise le plus souvent la commande de test `[[ … ]]` (les espaces après `[[` et avant `]]` sont obligatoires) :

```bash
cd ~/atelier/donnees
if grep -q Lyon contacts.csv; then
    echo "Nous avons un contact à Lyon"
fi
nb=$(wc -l < contacts.csv)
if [[ $nb -gt 5 ]]; then
    echo "Plus de 5 lignes ($nb)"
else
    echo "5 lignes ou moins"
fi
```

```text
Nous avons un contact à Lyon
Plus de 5 lignes (6)
```

## Les tests disponibles

| Test | Vrai si… |
|---|---|
| `-e chemin` | le chemin existe |
| `-f chemin` | c'est un fichier ordinaire |
| `-d chemin` | c'est un dossier |
| `-r` / `-w` / `-x chemin` | vous pouvez le lire / l'écrire / l'exécuter |
| `-s chemin` | le fichier existe et n'est pas vide |
| `-z "$v"` / `-n "$v"` | la chaîne est vide / non vide |
| `"$a" == "$b"`, `"$a" != "$b"` | chaînes égales / différentes |
| `$a -eq $b` | nombres égaux (`-ne`, `-lt` <, `-le` ≤, `-gt` >, `-ge` ≥) |
| `! test` | inverse le test |
| `test1 && test2`, `test1 \|\| test2` | et / ou |

> Attention au piège : dans `[[ … ]]`, `<` et `>` comparent des **chaînes** dans l'ordre alphabétique (`"10" < "9"` est vrai !). Pour des nombres, utilisez `-lt`, `-gt`… ou la forme arithmétique `(( a > b ))`.

Un script complet qui examine le chemin reçu en argument :

**Fichier `verifier.sh`** :

```bash
#!/usr/bin/env bash
# Indique si le chemin reçu est un dossier, un fichier ou s'il n'existe pas.
if [[ $# -ne 1 ]]; then
    echo "Usage : $0 CHEMIN" >&2
    exit 1
fi

chemin="$1"
if [[ -d "$chemin" ]]; then
    echo "$chemin est un dossier"
elif [[ -f "$chemin" ]]; then
    echo "$chemin est un fichier de $(wc -c < "$chemin") octets"
else
    echo "$chemin n'existe pas" >&2
    exit 2
fi
```

```bash
cd ~/atelier/scripts
chmod +x verifier.sh
./verifier.sh
echo "Code : $?"
./verifier.sh ../donnees
./verifier.sh ../donnees/reunion.txt
./verifier.sh ../donnees/absent.txt
echo "Code : $?"
```

```text
Usage : ./verifier.sh CHEMIN
Code : 1
../donnees est un dossier
../donnees/reunion.txt est un fichier de 14 octets
../donnees/absent.txt n'existe pas
Code : 2
```

Remarquez deux bonnes pratiques : le script **vérifie ses arguments** et affiche un message d'usage, et il écrit ses erreurs sur la sortie d'erreur (`>&2`) avec un code de retour non nul, ce qui permet à d'autres scripts de réagir.

## Choisir parmi plusieurs cas : `case`

Quand une même variable doit être comparée à plusieurs valeurs, `case` est plus lisible qu'une série de `elif` :

**Fichier `menu.sh`** :

```bash
#!/usr/bin/env bash
case "$1" in
    start|demarrer)
        echo "Démarrage du service" ;;
    stop|arreter)
        echo "Arrêt du service" ;;
    *.log)
        echo "Analyse du journal $1" ;;
    *)
        echo "Usage : $0 {start|stop|FICHIER.log}" >&2
        exit 1 ;;
esac
```

```bash
cd ~/atelier/scripts
chmod +x menu.sh
./menu.sh demarrer
./menu.sh acces.log
./menu.sh pause
```

```text
Démarrage du service
Analyse du journal acces.log
Usage : ./menu.sh {start|stop|FICHIER.log}
```

Chaque cas se termine par `;;`. Les motifs acceptent les jokers (`*.log`) et l'alternative `|` ; le cas `*` attrape tout le reste.

## Les boucles `for`

`for` répète des commandes pour chaque élément d'une liste :

```bash
for ville in Paris Lyon Lille; do
    echo "Agence de $ville"
done
for i in {1..3}; do
    echo "Essai n°$i"
done
```

```text
Agence de Paris
Agence de Lyon
Agence de Lille
Essai n°1
Essai n°2
Essai n°3
```

La liste peut venir d'un joker. Les fichiers sont alors traités un par un, même si leur nom contient des espaces (à condition de mettre `"$f"` entre guillemets) :

```bash
cd ~/atelier/donnees
for f in *.csv *.txt; do
    echo "$f : $(wc -l < "$f") ligne(s)"
done
```

```text
contacts.csv : 6 ligne(s)
reunion.txt : 1 ligne(s)
```

> N'écrivez pas `for f in $(ls)` : la sortie de `ls` est découpée à chaque espace et les noms de fichiers particuliers sont mal traités. Utilisez directement un joker (`for f in *.txt`).

## Lire un fichier ligne par ligne : `while read`

`while` répète tant qu'une condition est vraie. Combiné à `read`, c'est la façon standard de traiter un fichier ligne par ligne. Avec `IFS=";"`, `read` découpe chaque ligne aux points-virgules et range les morceaux dans plusieurs variables :

```bash
cd ~/atelier/donnees
tail -n +2 contacts.csv | while IFS=";" read -r nom ville service; do
    echo "$nom travaille au service $service ($ville)"
done
```

```text
Benali travaille au service Support (Paris)
Martin travaille au service Ventes (Lyon)
Rossi travaille au service Technique (Paris)
Haddad travaille au service Support (Marseille)
Dubois travaille au service Ventes (Lille)
```

`IFS` (*Internal Field Separator*) est la variable qui définit les séparateurs ; la placer devant `read` ne la modifie que pour cette commande.

Un `while` peut aussi servir de compteur :

```bash
n=3
while [[ $n -gt 0 ]]; do
    echo "Décollage dans $n"
    n=$((n - 1))
done
echo "Décollage !"
```

```text
Décollage dans 3
Décollage dans 2
Décollage dans 1
Décollage !
```

`break` sort immédiatement d'une boucle et `continue` passe directement au tour suivant.

## Les fonctions

Une **fonction** regroupe des commandes sous un nom, pour les réutiliser. Elle reçoit ses arguments comme un script (`$1`, `$2`, `$#`) ; le mot-clé `local` limite une variable à la fonction :

```bash
saluer() {
    local nom="$1"
    echo "Bonjour $nom"
}

est_pair() {
    (( $1 % 2 == 0 ))
}

saluer Amina
for n in 4 7; do
    if est_pair "$n"; then
        echo "$n est pair"
    else
        echo "$n est impair"
    fi
done
```

```text
Bonjour Amina
4 est pair
7 est impair
```

Une fonction « renvoie » un résultat de deux façons : en l'**affichant** (on le récupère avec `$(fonction)`), ou par son **code de retour** (`return n`, ou le code de sa dernière commande), utilisable directement dans un `if` comme `est_pair`.

## Le mode strict : `set -euo pipefail`

Par défaut, un script continue après une erreur, ce qui peut être dangereux. Beaucoup d'administrateurs placent cette ligne juste après le shebang de leurs scripts (et non dans leur terminal interactif, qui se fermerait à la première erreur) :

```text
set -euo pipefail
```

| Option | Effet |
|---|---|
| `-e` | arrête le script dès qu'une commande échoue |
| `-u` | considère l'utilisation d'une variable non définie comme une erreur |
| `-o pipefail` | un pipeline échoue si **l'une** de ses commandes échoue (et pas seulement la dernière) |

**Fichier `strict.sh`** :

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "Début"
cp fichier-absent.txt copie.txt
echo "Cette ligne ne s'affiche jamais"
```

```bash
cd ~/atelier/scripts
bash strict.sh
echo "Code : $?"
```

```text
Début
cp: cannot stat 'fichier-absent.txt': No such file or directory
Code : 1
```

Le `-u` évite une catastrophe classique : `rm -rf "$dossier/"*` avec une variable `dossier` mal orthographiée ou vide deviendrait `rm -rf /*`. Avec `set -u`, le script s'arrête avant.

> `set -e` a des exceptions : il ne s'applique pas aux commandes testées par `if`, `while`, `&&` ou `||`. C'est un filet de sécurité, pas une dispense de vérifier vous-même les cas d'erreur importants.

## À retenir

- `if commande; then … elif … else … fi` : la condition est vraie si la commande renvoie 0.
- `[[ -f … ]]`, `-d`, `-z`, `==`, `-eq`, `-lt`… ; `(( … ))` pour les comparaisons numériques.
- `case "$var" in motif) … ;; esac` pour choisir parmi plusieurs valeurs.
- `for x in liste`, `for f in *.txt`, `while IFS=";" read -r a b c` pour les boucles.
- Les fonctions utilisent `$1`, `local` et un code de retour ; `set -euo pipefail` rend les scripts plus sûrs.

## Exercices

### Exercice 1 — Pair ou impair

Écrivez un script `parite.sh` qui affiche une erreur et renvoie le code 1 s'il ne reçoit pas exactement un argument, et sinon indique si le nombre est pair ou impair.

```solution-bash
cd ~/atelier/scripts
cat > parite.sh <<'FIN'
#!/usr/bin/env bash
if [[ $# -ne 1 ]]; then
    echo "Usage : $0 NOMBRE" >&2
    exit 1
fi
if (( $1 % 2 == 0 )); then
    echo "$1 est pair"
else
    echo "$1 est impair"
fi
FIN
chmod +x parite.sh
./parite.sh 42
./parite.sh 7
# 42 est pair / 7 est impair
```

### Exercice 2 — Sauvegarder chaque fichier texte

Écrivez une boucle qui crée, dans `~/atelier/donnees`, une copie `.bak` de chaque fichier `.txt` et affiche « Copie de X ».

```solution-bash
cd ~/atelier/donnees
for f in *.txt; do
    cp -- "$f" "$f.bak"
    echo "Copie de $f"
done
ls
# Le -- indique à cp que ce qui suit n'est pas une option, même si un nom commence par un tiret.
```

### Exercice 3 — Contacts par service

Écrivez une fonction `contacts_du_service` qui reçoit un nom de service et affiche les noms des contacts de ce service, à partir de `~/atelier/donnees/contacts.csv`. Appelez-la pour « Support ».

```solution-bash
contacts_du_service() {
    local recherche="$1"
    tail -n +2 ~/atelier/donnees/contacts.csv | while IFS=";" read -r nom ville service; do
        if [[ "$service" == "$recherche" ]]; then
            echo "$nom"
        fi
    done
}
contacts_du_service Support
# Benali
# Haddad
```
"""

M5_L3 = r"""
## Le projet

Vous êtes administrateur d'un petit serveur web. Chaque matin, vous voulez :

1. **analyser le journal d'accès** : volume de requêtes, codes de réponse, adresses les plus actives et adresses qui accumulent les échecs de connexion ;
2. **sauvegarder** le dossier des données dans une archive datée, en ne gardant que les plus récentes ;
3. **auditer les droits** des fichiers pour repérer les erreurs de sécurité.

Vous allez écrire un script pour chaque tâche, dans `~/atelier/outils`. Ce mini-projet mobilise toute la formation : navigation et fichiers (module 1), filtres et pipes (module 2), droits (module 3), archives et planification (module 4), scripts (module 5).

## Préparer l'environnement

```bash
rm -rf ~/atelier && mkdir -p ~/atelier/outils ~/atelier/donnees/site ~/atelier/donnees/cles ~/atelier/sauvegardes
cd ~/atelier
cat > donnees/acces.log <<'FIN'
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
echo "<h1>Accueil</h1>" > donnees/site/index.html
echo "cle-de-demonstration" > donnees/cles/serveur.key
```

## Script 1 — Analyser le journal

Enregistrez ce script sous `~/atelier/outils/analyse_log.sh` :

**Fichier `outils/analyse_log.sh`** :

```bash
#!/usr/bin/env bash
# Analyse un journal d'accès web : volume, codes de réponse, IP actives et échecs de connexion.
# Usage : analyse_log.sh JOURNAL [SEUIL]   (SEUIL : nombre d'échecs déclenchant une alerte, 3 par défaut)
set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
    echo "Usage : $0 JOURNAL [SEUIL]" >&2
    exit 1
fi

journal="$1"
seuil="${2:-3}"

if [[ ! -r "$journal" ]]; then
    echo "Erreur : impossible de lire $journal" >&2
    exit 2
fi
if [[ ! "$seuil" =~ ^[0-9]+$ ]]; then
    echo "Erreur : le seuil doit être un nombre entier" >&2
    exit 1
fi

echo "=== Rapport pour $journal ==="
echo "Requêtes : $(wc -l < "$journal")"

echo "--- Codes de réponse ---"
cut -d " " -f 6 "$journal" | sort | uniq -c | sort -nr

echo "--- Top 3 des adresses IP ---"
cut -d " " -f 3 "$journal" | sort | uniq -c | sort -nr | head -n 3

echo "--- Échecs de connexion (seuil : $seuil) ---"
alertes=0
while read -r nombre ip; do
    if (( nombre >= seuil )); then
        echo "ALERTE : $ip a échoué $nombre fois"
        alertes=$((alertes + 1))
    fi
done < <(grep "POST /login 401" "$journal" | cut -d " " -f 3 | sort | uniq -c)

if (( alertes == 0 )); then
    echo "Aucune adresse au-dessus du seuil."
fi
```

Trois notions nouvelles :

- `${2:-3}` vaut `$2` s'il est fourni et non vide, sinon `3` : c'est une **valeur par défaut**.
- `[[ "$seuil" =~ ^[0-9]+$ ]]` teste la variable avec une **expression régulière** (module 2) : uniquement des chiffres.
- `done < <(commande)` fournit à la boucle la sortie d'une commande (**substitution de processus**). On n'utilise pas `commande | while …` ici, car avec un pipe la boucle s'exécute dans un sous-shell : la variable `alertes`, modifiée dans la boucle, serait perdue à la sortie.

Vérifiez d'abord la syntaxe sans rien exécuter avec `bash -n`, puis testez avec le seuil par défaut, un seuil plus bas et une erreur :

```bash
cd ~/atelier
chmod +x outils/analyse_log.sh
bash -n outils/analyse_log.sh && echo "Syntaxe correcte"
./outils/analyse_log.sh donnees/acces.log
```

```text
Syntaxe correcte
=== Rapport pour donnees/acces.log ===
Requêtes : 12
--- Codes de réponse ---
      6 200
      4 401
      1 404
      1 403
--- Top 3 des adresses IP ---
      4 203.0.113.42
      3 198.51.100.7
      3 192.0.2.10
--- Échecs de connexion (seuil : 3) ---
ALERTE : 203.0.113.42 a échoué 3 fois
```

```bash
cd ~/atelier
./outils/analyse_log.sh donnees/acces.log 1 | tail -n 3
./outils/analyse_log.sh donnees/absent.log
echo "Code : $?"
./outils/analyse_log.sh donnees/acces.log beaucoup
echo "Code : $?"
```

```text
--- Échecs de connexion (seuil : 1) ---
ALERTE : 192.0.2.10 a échoué 1 fois
ALERTE : 203.0.113.42 a échoué 3 fois
Erreur : impossible de lire donnees/absent.log
Code : 2
Erreur : le seuil doit être un nombre entier
Code : 1
```

Avec un seuil de 1, l'adresse `192.0.2.10` (un seul échec) apparaît aussi. Les erreurs de saisie sont détectées et signalées par un code de retour non nul.

## Script 2 — Sauvegarder avec rotation

Ce script crée une archive datée d'un dossier puis supprime les plus anciennes pour n'en garder que `N`. Il utilise une notion nouvelle, le **tableau** (*array*) : `archives=(motif*)` range dans une liste tous les fichiers correspondant au joker, `${#archives[@]}` donne leur nombre et `${archives[i]}` l'élément n° `i` (on compte à partir de 0). Les noms contiennent la date au format `AAAA-MM-JJ_HH-MM-SS` : l'ordre alphabétique, celui du joker, est donc aussi l'ordre chronologique.

**Fichier `outils/sauvegarde.sh`** :

```bash
#!/usr/bin/env bash
# Sauvegarde un dossier dans une archive datée et ne conserve que les N plus récentes.
# Usage : sauvegarde.sh SOURCE DESTINATION [NOMBRE_A_GARDER]   (5 par défaut)
set -euo pipefail

if [[ $# -lt 2 || $# -gt 3 ]]; then
    echo "Usage : $0 SOURCE DESTINATION [NOMBRE_A_GARDER]" >&2
    exit 1
fi

source_dir="${1%/}"
dest_dir="$2"
garder="${3:-5}"

if [[ ! -d "$source_dir" ]]; then
    echo "Erreur : $source_dir n'est pas un dossier" >&2
    exit 2
fi
if [[ ! "$garder" =~ ^[1-9][0-9]*$ ]]; then
    echo "Erreur : le nombre d'archives à garder doit être un entier positif" >&2
    exit 1
fi
mkdir -p "$dest_dir"

nom=$(basename "$source_dir")
archive="$dest_dir/sauvegarde-$nom-$(date +%F_%H-%M-%S).tar.gz"
tar czf "$archive" -C "$(dirname "$source_dir")" "$nom"
echo "Archive créée : $archive ($(du -h "$archive" | cut -f 1))"

archives=("$dest_dir"/sauvegarde-"$nom"-*.tar.gz)
total=${#archives[@]}
if (( total > garder )); then
    for (( i = 0; i < total - garder; i++ )); do
        rm -- "${archives[i]}"
        echo "Ancienne archive supprimée : ${archives[i]}"
    done
fi
echo "Archives conservées : $(( total > garder ? garder : total ))"
```

Quelques détails : `${1%/}` retire une éventuelle barre oblique finale (`donnees/` devient `donnees`) ; `basename` et `dirname` découpent un chemin en nom final et dossier parent ; `tar -C` évite d'enregistrer le chemin complet dans l'archive ; `du -h … | cut -f 1` affiche la taille seule.

Pour tester la rotation sans attendre plusieurs jours, créons trois fausses archives plus anciennes (des fichiers vides suffisent), puis lançons le script en ne gardant que 3 archives :

```bash
cd ~/atelier
chmod +x outils/sauvegarde.sh
bash -n outils/sauvegarde.sh && echo "Syntaxe correcte"
touch sauvegardes/sauvegarde-donnees-2026-10-30_02-30-00.tar.gz
touch sauvegardes/sauvegarde-donnees-2026-10-31_02-30-00.tar.gz
touch sauvegardes/sauvegarde-donnees-2026-11-01_02-30-00.tar.gz
./outils/sauvegarde.sh donnees/ sauvegardes 3
ls sauvegardes
```

```text
Syntaxe correcte
Archive créée : sauvegardes/sauvegarde-donnees-2026-12-03_13-25-30.tar.gz (4.0K)
Ancienne archive supprimée : sauvegardes/sauvegarde-donnees-2026-10-30_02-30-00.tar.gz
Archives conservées : 3
sauvegarde-donnees-2026-10-31_02-30-00.tar.gz
sauvegarde-donnees-2026-11-01_02-30-00.tar.gz
sauvegarde-donnees-2026-12-03_13-25-30.tar.gz
```

La date et l'heure de l'archive créée sont évidemment celles de votre exécution, et sa taille peut légèrement varier. La plus ancienne archive a été supprimée. Vérifiez enfin que la nouvelle sauvegarde est exploitable :

```bash
cd ~/atelier
derniere=$(ls sauvegardes | tail -n 1)
echo "Contenu de $derniere :"
tar tzf "sauvegardes/$derniere" | sort
```

```text
Contenu de sauvegarde-donnees-2026-12-03_13-25-30.tar.gz :
donnees/
donnees/acces.log
donnees/cles/
donnees/cles/serveur.key
donnees/site/
donnees/site/index.html
```

`ls` trie les noms par ordre alphabétique, donc chronologique : `tail -n 1` désigne la plus récente. `sort` rend l'ordre du listing indépendant du système.

## Script 3 — Auditer les droits

Le troisième script réutilise les recherches `find -perm` du module 3, dans une fonction appelée une fois par type de problème. Il renvoie le code 0 si tout va bien et 3 si des problèmes sont trouvés, ce qui permet de l'enchaîner avec d'autres commandes.

**Fichier `outils/audit_droits.sh`** :

```bash
#!/usr/bin/env bash
# Signale les fichiers dont les droits posent un problème de sécurité.
# Usage : audit_droits.sh [DOSSIER]   Code de retour : 0 = rien à signaler, 3 = problèmes trouvés.
set -euo pipefail

dossier="${1:-.}"
if [[ ! -d "$dossier" ]]; then
    echo "Erreur : $dossier n'est pas un dossier" >&2
    exit 2
fi

problemes=0

# signaler TITRE CRITÈRES_FIND… : affiche les fichiers trouvés et met à jour le compteur.
signaler() {
    local titre="$1"
    shift
    local resultats
    resultats=$(find "$dossier" "$@" 2>/dev/null | sort)
    if [[ -n "$resultats" ]]; then
        echo "[!] $titre"
        while IFS= read -r ligne; do
            echo "    $ligne"
        done <<< "$resultats"
        problemes=$((problemes + $(wc -l <<< "$resultats")))
    fi
}

echo "Audit des droits : $dossier"
signaler "Fichiers modifiables par tous" -type f -perm -o=w
signaler "Dossiers modifiables par tous sans sticky bit" -type d -perm -o=w ! -perm -1000
signaler "Programmes setuid ou setgid" -type f -perm /6000
signaler "Clés privées lisibles par d'autres" -type f -name "*.key" -perm /044

if (( problemes == 0 )); then
    echo "Aucun problème détecté."
    exit 0
fi
echo "Total : $problemes élément(s) à corriger."
exit 3
```

Nouveautés : `shift` décale les arguments (`$2` devient `$1`…), ce qui permet de transmettre tous les critères restants à `find` avec `"$@"` ; `<<< "$texte"` (*here string*) fournit une chaîne comme entrée standard ; `-perm /6000` signifie « setuid **ou** setgid ».

Créons volontairement quatre erreurs, puis lançons l'audit :

```bash
cd ~/atelier
chmod +x outils/audit_droits.sh
bash -n outils/audit_droits.sh && echo "Syntaxe correcte"
chmod 666 donnees/site/index.html
mkdir donnees/depot && chmod 777 donnees/depot
cp outils/analyse_log.sh donnees/outil-suspect && chmod 4755 donnees/outil-suspect
chmod 644 donnees/cles/serveur.key
./outils/audit_droits.sh donnees
echo "Code : $?"
```

```text
Syntaxe correcte
Audit des droits : donnees
[!] Fichiers modifiables par tous
    donnees/site/index.html
[!] Dossiers modifiables par tous sans sticky bit
    donnees/depot
[!] Programmes setuid ou setgid
    donnees/outil-suspect
[!] Clés privées lisibles par d'autres
    donnees/cles/serveur.key
Total : 4 élément(s) à corriger.
Code : 3
```

Corrigeons chaque problème avec les bonnes pratiques du module 3, puis relançons :

```bash
cd ~/atelier
chmod 644 donnees/site/index.html
chmod 1777 donnees/depot
chmod 755 donnees/outil-suspect
chmod 600 donnees/cles/serveur.key
./outils/audit_droits.sh donnees && echo "Audit réussi"
```

```text
Audit des droits : donnees
Aucun problème détecté.
Audit réussi
```

> Comme le script s'exécute avec vos droits, il ne voit que ce que vous pouvez lire. Pour auditer tout un système, il faudrait le lancer avec `sudo` : relisez alors attentivement son code, car un script exécuté par `root` peut tout modifier.

## Tout automatiser

Les trois outils sont prêts. Pour les lancer chaque matin, on les ajoute à la crontab (`crontab -e`, module 4), avec des chemins absolus et la sortie redirigée vers un fichier de journal :

```text
15 6 * * * /home/sophie/atelier/outils/analyse_log.sh /home/sophie/atelier/donnees/acces.log >> /home/sophie/atelier/rapport.log 2>&1
30 6 * * * /home/sophie/atelier/outils/sauvegarde.sh /home/sophie/atelier/donnees /home/sophie/atelier/sauvegardes 7 >> /home/sophie/atelier/rapport.log 2>&1
45 6 * * 1 /home/sophie/atelier/outils/audit_droits.sh /home/sophie/atelier/donnees >> /home/sophie/atelier/rapport.log 2>&1
```

Analyse à 6 h 15 et sauvegarde à 6 h 30 chaque jour (7 archives conservées, soit une semaine), audit le lundi à 6 h 45. Remplacez `/home/sophie` par votre propre dossier personnel.

> Si l'outil **ShellCheck** est disponible sur votre machine (`sudo apt install shellcheck` sur Ubuntu), lancez `shellcheck outils/*.sh` : il repère les erreurs courantes (guillemets oubliés, variables mal utilisées) et explique comment les corriger. C'est l'équivalent, pour Bash, d'un relecteur attentif.

## Pour aller plus loin

- Ajoutez au script d'analyse une option qui écrit le rapport dans un fichier daté (`rapport-$(date +%F).txt`) en plus de l'afficher, avec `tee`.
- Faites vérifier à `sauvegarde.sh` que l'archive créée est lisible (`tar tzf "$archive" > /dev/null`) avant de supprimer les anciennes.
- Ajoutez à l'audit la recherche des fichiers sans propriétaire connu (`find … -nouser`) et des fichiers `id_*` (clés SSH) trop ouverts.
- Écrivez un script `outils.sh` qui, avec un `case`, lance l'un des trois outils selon son premier argument (`analyse`, `sauvegarde`, `audit`).

## À retenir

- Un bon script d'administration vérifie ses arguments, affiche un usage clair, écrit ses erreurs sur stderr et renvoie un code de retour significatif.
- `set -euo pipefail`, des guillemets autour de chaque variable et `bash -n` avant la première exécution évitent la plupart des accidents.
- Testez sur des données jetables (fausses archives, erreurs volontaires) avant de lancer un script sur des données réelles.
- Les pipes du module 2 (`cut | sort | uniq -c | sort -nr`) suffisent à produire des rapports utiles à partir d'un journal.
- cron rend ces outils automatiques : chemins absolus et sortie redirigée vers un journal.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Quel est l'UID de l'administrateur root ?", None,
     ["0", "1", "1000", "65534"], [0],
     "root a toujours l'UID 0 : c'est ce numéro, et non le nom, qui donne tous les droits. Sur Ubuntu, les comptes humains commencent en général à 1000."),
    ("single", "Que contient le fichier /etc/shadow ?", None,
     ['La liste des groupes', 'Les clés SSH des utilisateurs', 'Les mots de passe en clair', 'Les empreintes des mots de passe'], [3],
     "/etc/shadow stocke les empreintes (hachages) des mots de passe, jamais les mots de passe en clair. Il n'est lisible que par root et le groupe shadow, contrairement à /etc/passwd."),
    ("single", "Pourquoi le -a est-il indispensable dans sudo usermod -aG docker sophie ?", None,
     ['Il ajoute le groupe sans retirer les groupes secondaires existants', 'Il active immédiatement le groupe', "Il crée le groupe s'il n'existe pas", 'Il applique la modification à tous les utilisateurs'], [0],
     "Sans -a (append), -G remplace toute la liste des groupes secondaires : l'utilisateur pourrait perdre par exemple le groupe sudo. Le changement prend effet à la prochaine connexion."),
    ("single", "Que signifient les droits -rw-r----- ?", None,
     ["Tout le monde peut lire, le propriétaire peut écrire",
      "Le propriétaire lit et écrit, le groupe lit, les autres n'ont aucun droit",
      "Le propriétaire lit, le groupe écrit", "Le fichier est exécutable par le groupe"], [1],
     "Après le type (-), les triplets se lisent propriétaire (rw-), groupe (r--), autres (---). C'est le mode 640."),
    ("single", "Quel mode octal correspond à rwxr-xr-x ?", None,
     ["644", "711", "755", "775"], [2],
     "r = 4, w = 2, x = 1 : rwx = 7, r-x = 5, r-x = 5, soit 755, le mode habituel des scripts et des dossiers partagés en lecture."),
    ("multiple", "Sur un dossier, que permettent les droits suivants ?", None,
     ["x : entrer dans le dossier (cd) et accéder à son contenu", "r : lister les noms des fichiers qu'il contient",
      "w : créer, renommer ou supprimer des fichiers dedans", "x : exécuter tous les fichiers du dossier"], [0, 1, 2],
     "Sur un dossier, r liste les noms, w modifie la liste des fichiers et x permet d'y entrer. Le droit x d'un dossier ne rend pas ses fichiers exécutables : chaque fichier a ses propres droits."),
    ("single", "Un développeur propose chmod 777 pour régler un problème d'accès à un fichier de configuration. Que répondez-vous ?", None,
     ["C'est la solution standard", 'Il suffit de renommer le fichier', 'Il faut plutôt utiliser chmod 000', "Il vaut mieux identifier le compte ou le groupe qui a besoin de l'accès et lui donner seulement ce droit"], [3],
     "777 donne tous les droits à tous les comptes de la machine, y compris un service compromis. Le principe du moindre privilège impose de cibler le bon propriétaire ou le bon groupe."),
    ("single", "Que permet le bit setuid sur /usr/bin/passwd ?", None,
     ["D'empêcher sa suppression", 'De le rendre invisible', "D'exécuter le programme avec les droits de son propriétaire, root", 'De partager le fichier avec un groupe'], [2],
     "Le setuid (s à la place du x du propriétaire) fait tourner le programme avec les droits du propriétaire du fichier, root : c'est ainsi qu'un utilisateur peut modifier son mot de passe dans /etc/shadow."),
    ("true_false", "Dans /tmp (drwxrwxrwt), tout utilisateur peut supprimer les fichiers des autres.", None,
     ["Vrai", "Faux"], [1],
     "Le t final est le sticky bit : dans un dossier ouvert en écriture à tous, seul le propriétaire d'un fichier (ou root) peut le supprimer ou le renommer."),
    ("single", "Avec umask 0002, quels droits reçoit un nouveau fichier ?", None,
     ["rw-rw-r-- (664)", "rw-r--r-- (644)", "rwxrwxr-x (775)", "rw------- (600)"], [0],
     "Un fichier part de 666 auquel on retire le masque 002 : 664. Un dossier part de 777 et reçoit 775. Avec 0022, on obtiendrait 644 et 755."),
]

QUIZ_M4 = [
    ("single", "Que désigne le PPID d'un processus ?", None,
     ['Le PID de son processus parent', 'Sa priorité', 'Son propriétaire', 'Le temps processeur consommé'], [0],
     "Le PPID (parent process ID) est le PID du processus qui l'a lancé ; pour une commande tapée dans un terminal, c'est le shell."),
    ("single", "Quel signal kill envoie-t-il par défaut ?", None,
     ["SIGKILL (9)", "SIGINT (2)", "SIGTERM (15)", "SIGHUP (1)"], [2],
     "Sans option, kill envoie SIGTERM, une demande d'arrêt que le programme peut traiter proprement. SIGKILL (kill -9) est réservé aux processus qui ne répondent pas."),
    ("multiple", "Quelles affirmations sur les tâches du terminal sont exactes ?", None,
     ["Le & final lance une commande en arrière-plan", "Ctrl + Z suspend la tâche au premier plan",
      "fg %1 ramène la tâche 1 au premier plan", "jobs liste tous les processus du système"], [0, 1, 2],
     "&, Ctrl + Z, bg et fg gèrent les tâches d'un terminal ; jobs ne liste que les tâches de ce terminal. Pour tout le système, on utilise ps aux ou top."),
    ("single", "Quelle est la différence entre apt update et apt upgrade ?", None,
     ['Aucune', 'upgrade met à jour Ubuntu vers la version suivante', 'update installe les mises à jour de sécurité, upgrade celles des logiciels', 'update met à jour la liste des paquets disponibles, upgrade installe les nouvelles versions'], [3],
     "apt update télécharge la liste des paquets depuis les dépôts sans rien installer ; apt upgrade installe ensuite les nouvelles versions des paquets présents. On les lance dans cet ordre."),
    ("single", "Un service doit démarrer automatiquement au prochain redémarrage. Quelle commande utiliser ?", None,
     ["systemctl start nom", "systemctl enable nom", "systemctl status nom", "systemctl reload nom"], [1],
     "enable active le démarrage automatique au boot ; start démarre seulement maintenant. enable --now fait les deux."),
    ("single", "Quelle commande affiche les erreurs du service nginx depuis une heure ?", None,
     ["journalctl -u nginx -p err --since \"1 hour ago\"", "systemctl errors nginx",
      "tail -f nginx", "journalctl -f"], [0],
     "-u filtre sur un service (unit), -p err garde les messages de priorité erreur ou plus grave, --since limite la période. journalctl -f suit tout le journal en direct."),
    ("single", "Que signifie la ligne de crontab suivante ?", "0 2 * * 1-5 /home/sophie/bin/sauvegarde.sh",
     ['Toutes les 2 minutes', 'Le 2 de chaque mois', 'À 2 h 00 du lundi au vendredi', 'À 0 h 02 chaque jour'], [2],
     "Les champs sont minute (0), heure (2), jour du mois (*), mois (*), jour de la semaine (1-5, du lundi au vendredi)."),
    ("single", "Quelle commande crée une archive compressée du dossier site ?", None,
     ["tar xzf site.tar.gz site", "tar czf site.tar.gz site", "tar tzf site site.tar.gz", "gzip -r site"], [1],
     "c crée l'archive, z la compresse avec gzip, f indique son nom. x extrait et t liste le contenu ; gzip -r compresse les fichiers un par un sans les regrouper."),
    ("multiple", "Quelles commandes aident à comprendre pourquoi un disque est plein ?", None,
     ["df -h", "du -sh /var/* | sort -h", "free -h", "ip a"], [0, 1],
     "df -h montre quel système de fichiers est plein, du -sh mesure la taille des dossiers. free concerne la mémoire vive et ip a les interfaces réseau."),
    ("single", "Avant d'activer ufw sur un serveur administré à distance, que faut-il faire ?", None,
     ['Désinstaller SSH', 'Rien de particulier', 'Redémarrer le serveur', 'Autoriser SSH (ufw allow OpenSSH)'], [3],
     "La politique par défaut d'ufw bloque les connexions entrantes : sans règle autorisant SSH, l'activation couperait votre propre accès au serveur."),
]

QUIZ_M5 = [
    ("single", "À quoi sert la première ligne #!/usr/bin/env bash d'un script ?", None,
     ["Elle indique l'interpréteur qui doit exécuter le fichier", "C'est un commentaire sans effet", 'Elle rend le fichier exécutable', 'Elle active le mode strict'], [0],
     "Le shebang indique au système quel programme doit interpréter le script lancé avec ./script.sh. Le droit d'exécution, lui, se donne avec chmod +x."),
    ("single", "Quelle affectation est correcte en Bash ?", None,
     ["nom = \"Sophie\"", "$nom=\"Sophie\"", "nom=\"Sophie\"", "set nom \"Sophie\""], [2],
     "L'affectation s'écrit sans espace autour du = et sans $ devant le nom. Avec des espaces, Bash chercherait une commande nommée nom."),
    ("single", "Qu'affiche ce code ?", "prenom=\"Karim\"\necho 'Bonjour $prenom'",
     ['Bonjour $prenom', 'Bonjour Karim', 'Bonjour', 'Une erreur'], [0],
     "Entre apostrophes, rien n'est remplacé : la variable s'affiche littéralement. Avec des guillemets doubles, on obtiendrait Bonjour Karim."),
    ("single", "Le script est lancé par ./copie.sh a.txt \"b c.txt\". Que vaut $# ?", None,
     ["1", "2", "3", "4"], [1],
     "Les guillemets font de \"b c.txt\" un seul argument : il y a donc 2 arguments, a.txt et b c.txt."),
    ("single", "Que vaut $? juste après une commande grep -q qui n'a rien trouvé ?", None,
     ["0", "1", "2", "La ligne trouvée"], [1],
     "grep renvoie 0 s'il trouve, 1 s'il ne trouve rien et 2 en cas d'erreur (fichier absent…). $? contient le code de retour de la dernière commande."),
    ("single", "Quel test vérifie qu'un chemin est un dossier ?", None,
     ['[[ -f "$chemin" ]]', '[[ -x "$chemin" ]]', '[[ -z "$chemin" ]]', '[[ -d "$chemin" ]]'], [3],
     "-d teste un dossier, -f un fichier ordinaire, -z une chaîne vide et -x le droit d'exécution."),
    ("multiple", "Quelles boucles affichent chaque fichier .txt du dossier courant, même si son nom contient une espace ?", None,
     ["for f in *.txt; do echo \"$f\"; done", "for f in $(ls *.txt); do echo \"$f\"; done",
      "find . -maxdepth 1 -name \"*.txt\" | while IFS= read -r f; do echo \"$f\"; done", "for f in \"*.txt\"; do echo $f; done"], [0, 2],
     "Le joker non entouré de guillemets et la lecture ligne par ligne avec read -r préservent les espaces. $(ls) découpe les noms à chaque espace ; \"*.txt\" entre guillemets n'est pas développé en noms de fichiers."),
    ("single", "Que fait set -u dans un script ?", None,
     ['Il exécute le script en tant que root', 'Il met les variables en majuscules', "Il traite l'utilisation d'une variable non définie comme une erreur", 'Il ignore les erreurs'], [2],
     "Avec -u, une variable non définie arrête le script au lieu de valoir une chaîne vide, ce qui évite par exemple qu'un rm -rf \"$dossier/\"* devienne rm -rf /*."),
    ("true_false", "Dans « commande | while read … », une variable modifiée dans la boucle garde sa valeur après la boucle.", None,
     ["Vrai", "Faux"], [1],
     "Avec un pipe, la boucle s'exécute dans un sous-shell : ses modifications sont perdues à la sortie. On utilise done < fichier ou done < <(commande) pour conserver la variable."),
    ("single", "Que vaut ${2:-5} si le script n'a reçu qu'un seul argument ?", None,
     ["Une chaîne vide", "2", "5", "Une erreur"], [2],
     "${variable:-défaut} renvoie la valeur par défaut quand la variable est absente ou vide : ici $2 n'existe pas, le résultat vaut 5."),
]
