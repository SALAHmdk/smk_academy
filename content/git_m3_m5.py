"""Modules 3 à 5 de « Git et GitHub » (importé par content/git.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Travailler avec des branches
# ---------------------------------------------------------------------------
M3_L1 = r"""
## À quoi sert une branche ?

Jusqu'ici, tous vos commits se sont enchaînés sur une seule ligne, la branche `main`. Imaginez maintenant que vous commenciez une page « Contact » qui demandera plusieurs jours de travail, et qu'entre-temps on vous demande de corriger d'urgence une faute sur la page d'accueil. Si tout est sur `main`, la correction partira avec une page Contact à moitié finie.

Une **branche** est une ligne de développement indépendante. Vous créez une branche pour la page Contact, vous y travaillez tranquillement, et `main` reste stable : la correction urgente peut s'y faire sans attendre. Quand la page Contact est prête, vous **fusionnez** la branche dans `main` (leçon suivante).

Techniquement, une branche est très légère : c'est une simple **étiquette mobile** qui pointe vers un commit. À chaque nouveau commit sur la branche, l'étiquette avance. **HEAD** indique la branche sur laquelle vous vous trouvez.

## Lister et créer des branches

```bash
cd ~/site-smk
git branch
```

```text
* main
```

L'astérisque marque la branche courante. Créez une branche `page-contact` :

```bash
git branch page-contact
git branch
```

```text
* main
  page-contact
```

La branche existe, mais vous êtes toujours sur `main`. Pour changer de branche, utilisez `git switch` :

```bash
git switch page-contact
```

```text
Switched to branch 'page-contact'
```

> Le raccourci `git switch -c nom` crée la branche **et** s'y place. Dans d'anciens tutoriels, vous rencontrerez `git checkout nom` et `git checkout -b nom` : ces commandes font la même chose, `git switch` étant plus récente et plus explicite.

## Travailler sur la branche

Créez la page de contact et ajoutez un lien vers elle sur la page d'accueil, juste après `<body>` :

```bash
cat > contact.html <<'EOF'
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Contact - SMK Formation</title>
</head>
<body>
  <h1>Nous contacter</h1>
  <p>Écrivez-nous à contact@exemple.fr</p>
</body>
</html>
EOF
cat > index.html <<'EOF'
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>SMK Formation</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <nav><a href="contact.html">Contact</a></nav>
  <h1>Bienvenue chez SMK Formation</h1>
  <p>Des formations en informatique, à votre rythme.</p>
</body>
</html>
EOF
git add contact.html index.html
git commit -m "Ajoute la page contact et son lien"
```

```text
[page-contact 9517b99] Ajoute la page contact et son lien
 2 files changed, 12 insertions(+)
 create mode 100644 contact.html
```

## Changer de branche change vos fichiers

Revenez sur `main` et regardez le dossier :

```bash
git switch main
ls
```

```text
Switched to branch 'main'
README.md      css	   notes-perso.txt  serveur.log
brouillon.txt  index.html  pied.html
```

`contact.html` a disparu ! Rassurez-vous : il n'est pas perdu. En changeant de branche, Git a remis le répertoire de travail dans l'état du dernier commit de `main`, où la page de contact n'existe pas encore. Revenez sur `page-contact` et elle réapparaîtra.

Pour visualiser les branches, utilisez `git log` avec `--graph` (dessine les lignes) et `--all` (toutes les branches, pas seulement la courante) :

```bash
git log --oneline --graph --all -n 4
```

```text
* 9517b99 (page-contact) Ajoute la page contact et son lien
* 9b24c9d (HEAD -> main) Revert "Ajoute un bandeau promotionnel"
* 95e3ecd Ajoute un bandeau promotionnel
* 62e8ca5 Ajoute le pied de page et son style
```

`page-contact` a un commit d'avance sur `main` ; `HEAD -> main` indique que vous êtes sur `main`.

## Mettre de côté avec git stash

Sur `main`, vous commencez à retoucher la phrase d'accueil (avec votre éditeur, ou la commande ci-dessous, qui remplace « à votre rythme » par « à Paris et à Lyon ») :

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
  <p>Des formations en informatique, à Paris et à Lyon.</p>
</body>
</html>
EOF
```

… quand un collègue vous demande de vérifier quelque chose sur `page-contact`. Essayez de changer de branche :

```bash
git switch page-contact
```

```text
error: Your local changes to the following files would be overwritten by checkout:
	index.html
Please commit your changes or stash them before you switch branches.
Aborting
```

Git refuse : `index.html` est différent sur les deux branches, et changer de branche écraserait votre modification en cours. Plutôt que de faire un commit inachevé, mettez la modification **de côté** avec `git stash` (*stash* : « réserve, cachette ») :

```bash
git stash
git status -s
```

```text
Saved working directory and index state WIP on main: 9b24c9d Revert "Ajoute un bandeau promotionnel"
```

Le répertoire de travail est propre, la modification est en réserve. Vous pouvez changer de branche, faire votre vérification, puis revenir :

```bash
git switch page-contact
git switch main
git stash list
```

```text
Switched to branch 'page-contact'
Switched to branch 'main'
stash@{0}: WIP on main: 9b24c9d Revert "Ajoute un bandeau promotionnel"
```

`git stash pop` réapplique la dernière modification mise de côté et la retire de la réserve :

```bash
git stash pop
```

```text
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   index.html

no changes added to commit (use "git add" and/or "git commit -a")
Dropped refs/stash@{0} (f40f3fe70eb6391e231410bb7fcf8a0509080cb5)
```

| Commande | Effet |
|---|---|
| `git stash` | met de côté les modifications des fichiers suivis |
| `git stash -u` | idem, en incluant les fichiers non suivis |
| `git stash list` | liste la réserve |
| `git stash pop` | réapplique la dernière entrée et la supprime de la réserve |
| `git stash apply` | réapplique sans supprimer |
| `git stash drop` | supprime la dernière entrée sans l'appliquer |

> Lorsqu'un changement de branche n'entre pas en conflit avec vos modifications (fichier identique sur les deux branches), Git vous laisse changer de branche et emporte simplement les modifications avec vous. Un `git status` après chaque `git switch` évite les surprises.

La retouche est terminée : validez-la sur `main`.

```bash
git commit -am "Précise les villes sur la page d'accueil"
```

```text
[main b7c2be3] Précise les villes sur la page d'accueil
 1 file changed, 1 insertion(+), 1 deletion(-)
```

## À retenir

- Une branche est une ligne de développement indépendante ; techniquement, une étiquette mobile qui pointe vers un commit.
- `git branch` liste les branches, `git branch nom` en crée une, `git switch nom` s'y place, `git switch -c nom` fait les deux.
- Changer de branche remet les fichiers dans l'état de cette branche : rien n'est perdu.
- `git log --oneline --graph --all` dessine l'ensemble des branches.
- `git stash` met de côté des modifications en cours ; `git stash pop` les réapplique.

## Exercices

### Exercice 1 — Une branche en une commande

Depuis `main`, créez une branche `page-equipe` et placez-vous dessus en une seule commande, puis vérifiez sur quelle branche vous êtes.

```solution-bash
cd ~/site-smk
git switch -c page-equipe
git branch
```

```text
Switched to a new branch 'page-equipe'
  main
  page-contact
* page-equipe
```

### Exercice 2 — Où est passé mon fichier ?

Un collègue a créé `contact.html` sur la branche `page-contact`. Sur `main`, il ne voit plus le fichier et pense l'avoir perdu. Que lui répondez-vous ?

```solution-text
Le fichier n'existe que dans les commits de la branche page-contact. Sur main, Git affiche l'état
de main, où le fichier n'a pas encore été ajouté. Un git switch page-contact le fera réapparaître ;
une fois la branche fusionnée dans main, il sera aussi présent sur main.
```

### Exercice 3 — Mettre de côté, y compris un nouveau fichier

Vous avez modifié `README.md` et créé `brouillon-tarifs.html` (non suivi). Quelle commande met **les deux** de côté ? Vérifiez.

```solution-bash
cd ~/site-smk
echo "En construction" >> README.md
echo "<p>Tarifs à venir</p>" > brouillon-tarifs.html
git stash -u
git status -s
git stash pop
git status -s
```

```text
Saved working directory and index state WIP on main: b7c2be3 Précise les villes sur la page d'accueil
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	brouillon-tarifs.html

no changes added to commit (use "git add" and/or "git commit -a")
Dropped refs/stash@{0} (7597a042f50567175a79aff174bc1ce21af2afe9)
 M README.md
?? brouillon-tarifs.html
```

```solution-text
git stash seul n'aurait mis de côté que README.md ; l'option -u inclut les fichiers non suivis.
Après git stash, git status -s n'affiche rien ; après git stash pop, les deux changements sont revenus.
```
"""

M3_L2 = r"""
## Fusionner : git merge

**Fusionner** (*merge*), c'est intégrer dans la branche courante les commits d'une autre branche. La règle à retenir : placez-vous d'abord sur la branche qui **reçoit** les changements, puis nommez la branche à intégrer.

```text
git switch main          # la branche qui reçoit
git merge page-contact   # la branche à intégrer
```

Selon l'historique des deux branches, Git procède de deux manières.

## Cas 1 : l'avance rapide (fast-forward)

Créez une petite branche de correction à partir de `main`, et faites-y un commit :

```bash
cd ~/site-smk
git switch -c correction-readme
echo "Site réalisé avec HTML et CSS." >> README.md
git commit -am "Précise les technologies dans le README"
git switch main
```

```text
Switched to a new branch 'correction-readme'
[correction-readme 9703e8a] Précise les technologies dans le README
 1 file changed, 1 insertion(+)
Switched to branch 'main'
```

Depuis la création de `correction-readme`, `main` n'a pas bougé : la branche de correction est simplement « en avance » sur `main`. Fusionnez :

```bash
git merge correction-readme
```

```text
Updating b7c2be3..9703e8a
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
```

*Fast-forward* (avance rapide) : Git n'a rien eu à combiner, il a simplement avancé l'étiquette `main` jusqu'au commit de `correction-readme`. Aucun nouveau commit n'a été créé.

```text
Avant :   A---B  main
               \
                C  correction-readme

Après :   A---B---C  main, correction-readme
```

## Cas 2 : le commit de fusion

Avec `page-contact`, la situation est différente : depuis sa création, `main` a reçu deux commits (les villes sur la page d'accueil, puis la correction du README). Les deux branches ont **divergé** :

```bash
git log --oneline --graph --all -n 5
```

```text
* 9703e8a (HEAD -> main, correction-readme) Précise les technologies dans le README
* b7c2be3 Précise les villes sur la page d'accueil
| * 9517b99 (page-contact) Ajoute la page contact et son lien
|/
* 9b24c9d Revert "Ajoute un bandeau promotionnel"
* 95e3ecd Ajoute un bandeau promotionnel
```

Git doit cette fois combiner les deux lignes de développement. Il crée un **commit de fusion** (*merge commit*), qui a deux parents :

```bash
git merge page-contact
```

```text
Auto-merging index.html
Merge made by the 'ort' strategy.
 contact.html | 11 +++++++++++
 index.html   |  1 +
 2 files changed, 12 insertions(+)
 create mode 100644 contact.html
```

> Pour un commit de fusion, Git ouvre votre éditeur avec un message déjà rempli (`Merge branch 'page-contact'`). Enregistrez et fermez le fichier pour l'accepter. Pour éviter l'éditeur, vous pouvez taper `git merge --no-edit page-contact` ou donner votre message avec `-m`.

*ort* est le nom de l'algorithme de fusion utilisé par défaut par les versions récentes de Git. La page d'accueil contient maintenant les **deux** modifications : le lien vers la page contact (venu de `page-contact`) et la phrase sur les villes (venue de `main`). Elles touchaient des lignes différentes : Git les a combinées seul.

```bash
cat index.html
```

```text
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>SMK Formation</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <nav><a href="contact.html">Contact</a></nav>
  <h1>Bienvenue chez SMK Formation</h1>
  <p>Des formations en informatique, à Paris et à Lyon.</p>
</body>
</html>
```

L'historique montre la fusion des deux lignes :

```bash
git log --oneline --graph -n 6
```

```text
*   d7bd226 (HEAD -> main) Merge branch 'page-contact'
|\
| * 9517b99 (page-contact) Ajoute la page contact et son lien
* | 9703e8a (correction-readme) Précise les technologies dans le README
* | b7c2be3 Précise les villes sur la page d'accueil
|/
* 9b24c9d Revert "Ajoute un bandeau promotionnel"
* 95e3ecd Ajoute un bandeau promotionnel
```

## Faire le ménage : supprimer les branches fusionnées

Une fois fusionnée, une branche n'est plus utile : ses commits font désormais partie de `main`. `git branch --merged` liste les branches déjà intégrées dans la branche courante :

```bash
git branch --merged
```

```text
  correction-readme
* main
  page-contact
```

Supprimez-les avec `git branch -d` :

```bash
git branch -d page-contact correction-readme
```

```text
Deleted branch page-contact (was 9517b99).
Deleted branch correction-readme (was 9703e8a).
```

Supprimer une branche ne supprime **aucun commit** : seule l'étiquette disparaît. Par sécurité, `-d` refuse de supprimer une branche dont les commits ne sont pas fusionnés ; `-D` (majuscule) force la suppression. Utilisez-le seulement si vous voulez vraiment abandonner ce travail.

## Fusion ou avance rapide ?

| Situation | Résultat de `git merge` |
|---|---|
| La branche courante n'a pas bougé depuis la création de l'autre | avance rapide, pas de nouveau commit |
| Les deux branches ont reçu des commits | commit de fusion à deux parents |
| Les deux branches ont modifié les mêmes lignes | **conflit** à résoudre (leçon suivante) |

L'option `--no-ff` force la création d'un commit de fusion même quand une avance rapide est possible. Certaines équipes l'utilisent pour garder une trace visible de chaque fonctionnalité intégrée. À l'inverse, `--ff-only` refuse la fusion si une avance rapide est impossible.

> Une autre façon d'intégrer une branche, `git rebase`, recopie ses commits au-dessus de l'autre branche pour obtenir un historique linéaire. Elle réécrit l'historique : réservez-la à vos branches locales, et découvrez-la une fois `merge` bien maîtrisé.

## À retenir

- Placez-vous sur la branche qui reçoit (`git switch main`), puis `git merge autre-branche`.
- Si la branche courante n'a pas bougé, Git fait une **avance rapide** (*fast-forward*) : il déplace l'étiquette.
- Si les branches ont divergé, Git crée un **commit de fusion** à deux parents.
- `git branch --merged` liste les branches intégrées ; `git branch -d` les supprime sans toucher aux commits.
- `--no-ff` force un commit de fusion ; `-D` force la suppression d'une branche non fusionnée.

## Exercices

### Exercice 1 — Prévoir le résultat

Vous êtes sur `main`. Vous créez `doc`, y faites deux commits, revenez sur `main` sans rien y changer et tapez `git merge doc`. Avance rapide ou commit de fusion ?

```solution-text
Avance rapide : main n'a reçu aucun commit depuis la création de doc. Git déplace simplement
l'étiquette main sur le dernier commit de doc, sans créer de commit de fusion.
```

### Exercice 2 — Une fonctionnalité complète

Dans `site-smk`, créez une branche `page-equipe`, ajoutez-y un fichier `equipe.html`, validez, puis fusionnez-la dans `main` et supprimez-la.

```solution-bash
cd ~/site-smk
git switch -c page-equipe
echo "<h1>Notre équipe</h1>" > equipe.html
git add equipe.html
git commit -m "Ajoute la page équipe"
git switch main
git merge page-equipe
git branch -d page-equipe
```

```text
Switched to a new branch 'page-equipe'
[page-equipe eb6c506] Ajoute la page équipe
 1 file changed, 1 insertion(+)
 create mode 100644 equipe.html
Switched to branch 'main'
Updating d7bd226..eb6c506
Fast-forward
 equipe.html | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 equipe.html
Deleted branch page-equipe (was eb6c506).
```

### Exercice 3 — Supprimer une branche non fusionnée

Vous avez commencé une branche `essai-couleurs`, fait un commit, et décidez d'abandonner l'idée. Que répond `git branch -d essai-couleurs` depuis `main`, et comment supprimer la branche ?

```solution-bash
cd ~/site-smk
git switch -c essai-couleurs
echo "body { background: pink; }" >> css/style.css
git commit -am "Essaie un fond rose"
git switch main
git branch -d essai-couleurs
git branch -D essai-couleurs
```

```text
Switched to a new branch 'essai-couleurs'
[essai-couleurs e1bb25a] Essaie un fond rose
 1 file changed, 1 insertion(+)
Switched to branch 'main'
error: the branch 'essai-couleurs' is not fully merged.
If you are sure you want to delete it, run 'git branch -D essai-couleurs'
Deleted branch essai-couleurs (was e1bb25a).
```
"""

M3_L3 = r"""
## Quand Git ne peut pas décider

Lors d'une fusion, Git combine automatiquement les modifications qui touchent des endroits différents. Mais si les deux branches ont modifié **les mêmes lignes** d'un même fichier, il ne peut pas deviner quelle version garder : c'est un **conflit de fusion**. Il s'arrête alors et vous demande de trancher.

Un conflit n'est ni une erreur ni une catastrophe : c'est une situation normale du travail en équipe, qui se règle en quelques minutes.

## Provoquer un conflit

Ajoutez un fichier d'horaires sur `main` :

```bash
cd ~/site-smk
echo "Ouvert du lundi au vendredi, de 9 h à 18 h." > horaires.txt
git add horaires.txt
git commit -m "Ajoute les horaires"
```

```text
[main 4ca0152] Ajoute les horaires
 1 file changed, 1 insertion(+)
 create mode 100644 horaires.txt
```

Sur une branche `horaires-ete`, une collègue adapte les horaires pour l'été :

```bash
git switch -c horaires-ete
echo "Ouvert du lundi au vendredi, de 8 h 30 à 17 h 30." > horaires.txt
git commit -am "Passe aux horaires d'été"
```

```text
Switched to a new branch 'horaires-ete'
[horaires-ete 20dd1c6] Passe aux horaires d'été
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Pendant ce temps, sur `main`, on décide d'ouvrir le samedi :

```bash
git switch main
echo "Ouvert du lundi au samedi, de 9 h à 18 h." > horaires.txt
git commit -am "Ouvre le samedi"
```

```text
Switched to branch 'main'
[main 4148abb] Ouvre le samedi
 1 file changed, 1 insertion(+), 1 deletion(-)
```

La même ligne a été modifiée différemment des deux côtés. Fusionnez :

```bash
git merge horaires-ete
```

```text
Auto-merging horaires.txt
CONFLICT (content): Merge conflict in horaires.txt
Automatic merge failed; fix conflicts and then commit the result.
```

## Comprendre l'état du dépôt

La fusion est **en cours**, suspendue. `git status` explique la situation :

```bash
git status
```

```text
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   horaires.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

*both modified* : le fichier a été modifié par les deux branches. Ouvrez-le :

```bash
cat horaires.txt
```

```text
<<<<<<< HEAD
Ouvert du lundi au samedi, de 9 h à 18 h.
=======
Ouvert du lundi au vendredi, de 8 h 30 à 17 h 30.
>>>>>>> horaires-ete
```

Git a écrit les deux versions dans le fichier, encadrées par des **marqueurs de conflit** :

| Marqueur | Signification |
|---|---|
| `<<<<<<< HEAD` | début de **votre** version (la branche courante, ici `main`) |
| `=======` | séparation entre les deux versions |
| `>>>>>>> horaires-ete` | fin de la version de la branche **fusionnée** |

## Résoudre le conflit

Résoudre, c'est éditer le fichier pour lui donner son contenu final, **puis supprimer les trois marqueurs**. Vous pouvez garder l'une des versions, l'autre, ou, comme souvent, combiner les deux. Ici, l'équipe décide d'ouvrir le samedi **avec** les horaires d'été. Dans votre éditeur, remplacez les cinq lignes par une seule (la commande ci-dessous fait la même chose) :

```bash
echo "Ouvert du lundi au samedi, de 8 h 30 à 17 h 30." > horaires.txt
```

> Les éditeurs de code comme Visual Studio Code repèrent les marqueurs et proposent des boutons « accepter la version actuelle », « accepter la version entrante » ou « accepter les deux ». Relisez toujours le résultat : il doit être correct, pas seulement débarrassé de ses marqueurs.

Signalez ensuite à Git que le conflit est résolu, en ajoutant le fichier à l'index :

```bash
git add horaires.txt
git status
```

```text
On branch main
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
	modified:   horaires.txt
```

Terminez la fusion par un commit :

```bash
git commit --no-edit
```

```text
[main 221e56e] Merge branch 'horaires-ete'
```

Sans `--no-edit`, Git ouvre l'éditeur avec le message proposé, `Merge branch 'horaires-ete'`, que vous pouvez compléter pour expliquer la résolution choisie.

```bash
git log --oneline --graph -n 4
```

```text
*   221e56e (HEAD -> main) Merge branch 'horaires-ete'
|\
| * 20dd1c6 (horaires-ete) Passe aux horaires d'été
* | 4148abb Ouvre le samedi
|/
* 4ca0152 Ajoute les horaires
```

La branche `horaires-ete` est fusionnée ; supprimez-la :

```bash
git branch -d horaires-ete
```

```text
Deleted branch horaires-ete (was 20dd1c6).
```

## Renoncer à une fusion : git merge --abort

Si le conflit est plus compliqué que prévu, ou si vous avez lancé la fusion par erreur, `git merge --abort` annule la fusion en cours et remet le dépôt exactement dans son état d'avant. Vous pourrez réessayer plus tard, par exemple après en avoir parlé avec la personne qui a écrit l'autre version.

## Limiter les conflits

Les conflits ne s'évitent pas totalement, mais on peut les rendre rares et petits :

- fusionnez **souvent** et gardez des branches **courtes** : plus une branche vit longtemps, plus elle diverge ;
- intégrez régulièrement `main` dans votre branche de travail, pour régler les conflits au fil de l'eau ;
- faites des commits ciblés et évitez de reformater tout un fichier sans raison (changer l'indentation de toutes les lignes provoque des conflits partout) ;
- communiquez : si deux personnes doivent modifier le même fichier, mieux vaut le savoir.

## À retenir

- Un conflit survient quand deux branches modifient les mêmes lignes ; Git suspend alors la fusion.
- `git status` liste les fichiers en conflit (*both modified*).
- Entre `<<<<<<< HEAD` et `=======` : votre version ; entre `=======` et `>>>>>>>` : celle de la branche fusionnée.
- Pour résoudre : éditer le fichier, supprimer les marqueurs, `git add`, puis `git commit`.
- `git merge --abort` annule une fusion en cours et restaure l'état précédent.

## Exercices

### Exercice 1 — Lire un conflit

Vous êtes sur `main` et fusionnez `traduction`. Que contenait chaque branche pour cette ligne ?

```text
<<<<<<< HEAD
<h1>Bienvenue</h1>
=======
<h1>Welcome</h1>
>>>>>>> traduction
```

```solution-text
Sur main (HEAD, la branche courante) : <h1>Bienvenue</h1>.
Sur traduction (la branche fusionnée) : <h1>Welcome</h1>.
Il faut choisir (ou combiner), supprimer les trois marqueurs, puis git add et git commit.
```

### Exercice 2 — Abandonner une fusion

Dans `site-smk`, provoquez un conflit sur `horaires.txt` avec une branche `horaires-hiver`, puis annulez la fusion et vérifiez que le dépôt est propre.

```solution-bash
cd ~/site-smk
git switch -c horaires-hiver
echo "Ouvert du lundi au vendredi, de 9 h 30 à 17 h." > horaires.txt
git commit -am "Passe aux horaires d'hiver"
git switch main
echo "Ouvert tous les jours, de 9 h à 18 h." > horaires.txt
git commit -am "Ouvre tous les jours"
git merge horaires-hiver
git merge --abort
git status
```

```text
Switched to a new branch 'horaires-hiver'
[horaires-hiver e1d2755] Passe aux horaires d'hiver
 1 file changed, 1 insertion(+), 1 deletion(-)
Switched to branch 'main'
[main 9b3c7ab] Ouvre tous les jours
 1 file changed, 1 insertion(+), 1 deletion(-)
Auto-merging horaires.txt
CONFLICT (content): Merge conflict in horaires.txt
Automatic merge failed; fix conflicts and then commit the result.
On branch main
nothing to commit, working tree clean
```

### Exercice 3 — Vrai ou faux ?

« Une fois le fichier corrigé dans l'éditeur, la fusion est terminée. »

```solution-text
Faux. Il faut encore indiquer à Git que le conflit est résolu (git add fichier),
puis créer le commit de fusion (git commit). Tant que ce n'est pas fait, git status
indique que la fusion est en cours.
```
"""

QUIZ_M3 = [
    ("single", "Qu'est-ce qu'une branche dans Git ?", None,
     ["Une copie complète du dossier du projet", "Une étiquette mobile qui pointe vers un commit et avance avec les nouveaux commits",
      "Un dépôt distant", "Une sauvegarde automatique"], [1],
     "Une branche est très légère : une simple référence vers un commit. À chaque commit sur la branche, elle avance vers le nouveau commit."),
    ("single", "Quelle commande crée la branche page-faq et s'y place ?", None,
     ["git branch page-faq", "git merge page-faq", "git switch -c page-faq", "git stash page-faq"], [2],
     "git switch -c crée la branche et s'y place. git branch page-faq la crée seulement, sans changer de branche."),
    ("true_false", "Après git switch main, un fichier créé uniquement sur une autre branche disparaît du dossier, mais il n'est pas perdu.", None,
     ["Vrai", "Faux"], [0],
     "Changer de branche remet le répertoire de travail dans l'état de la branche choisie. Le fichier est toujours dans les commits de l'autre branche et réapparaît quand on y revient."),
    ("single", "Git refuse de changer de branche car une modification en cours serait écrasée. Quelle commande permet de la mettre de côté ?", None,
     ["git stash", "git reset --hard", "git branch -D", "git restore ."], [0],
     "git stash range les modifications en cours dans une réserve et nettoie le répertoire de travail ; git stash pop les réapplique ensuite. Les autres commandes effaceraient le travail ou ne concernent pas ce problème."),
    ("single", "Vous êtes sur main et voulez y intégrer la branche page-contact. Quelle commande tapez-vous ?", None,
     ["git merge main", "git merge page-contact", "git switch page-contact --merge", "git branch -m page-contact"], [1],
     "On se place sur la branche qui reçoit les changements (main), puis on nomme la branche à intégrer : git merge page-contact."),
    ("single", "Depuis la création de la branche doc, main n'a reçu aucun commit. Que fait git merge doc depuis main ?", None,
     ["Il crée un commit de fusion à deux parents", "Il provoque un conflit",
      "Il fait une avance rapide : main est déplacée sur le dernier commit de doc", "Il supprime la branche doc"], [2],
     "Quand la branche courante n'a pas divergé, Git n'a rien à combiner : il avance simplement l'étiquette (fast-forward), sans nouveau commit."),
    ("multiple", "Après git merge horaires-ete, Git signale un conflit dans horaires.txt. Quelles étapes permettent de terminer la fusion ?", None,
     ["Éditer horaires.txt et supprimer les marqueurs de conflit", "git add horaires.txt",
      "git commit", "git branch -D horaires-ete"], [0, 1, 2],
     "On édite le fichier pour lui donner son contenu final sans marqueurs, on le marque comme résolu avec git add, puis git commit crée le commit de fusion. Supprimer la branche ne résout rien."),
    ("single", "Dans un fichier en conflit, que contient la partie située entre <<<<<<< HEAD et ======= ?", None,
     ["La version de la branche que l'on fusionne", "La version commune d'origine",
      "La version de la branche courante", "Un message d'erreur de Git"], [2],
     "HEAD désigne la branche courante : la première partie est votre version, la seconde (jusqu'à >>>>>>>) celle de la branche fusionnée."),
    ("single", "Que fait git merge --abort pendant une fusion en conflit ?", None,
     ["Il garde automatiquement la version de la branche courante", "Il annule la fusion et rétablit l'état d'avant",
      "Il supprime la branche fusionnée", "Il valide la fusion avec les marqueurs"], [1],
     "--abort abandonne la fusion en cours : le dépôt revient exactement dans l'état où il était avant git merge."),
    ("multiple", "Quelles pratiques réduisent les conflits ?", None,
     ["Garder des branches courtes et fusionner souvent", "Intégrer régulièrement main dans sa branche de travail",
      "Reformater tout un fichier à chaque commit", "Prévenir l'équipe quand on modifie un fichier très partagé"], [0, 1, 3],
     "Moins une branche diverge, moins il y a de conflits ; la communication évite les modifications simultanées. Reformater tout un fichier touche toutes ses lignes et provoque au contraire des conflits."),
]

# ---------------------------------------------------------------------------
# Module 4 — Dépôts distants et GitHub
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi un dépôt distant ?

Votre dépôt `site-smk` n'existe que sur votre ordinateur. Pour le sauvegarder ailleurs et, surtout, pour travailler à plusieurs, il faut une copie **partagée**, hébergée sur une machine accessible à toute l'équipe : un **dépôt distant** (*remote*).

Le principe est simple :

- vous **envoyez** (*push*) vos commits vers le dépôt distant ;
- vos collègues **récupèrent** (*fetch* ou *pull*) ces commits dans leur propre copie ;
- chacun travaille en local, et la synchronisation se fait quand il le décide.

Le dépôt distant est le plus souvent hébergé sur une plateforme comme GitHub, GitLab ou Bitbucket (leçon suivante). Mais Git ne fait aucune différence : un dépôt distant peut aussi être un simple dossier sur un serveur, ou même sur votre propre disque. C'est ce que vous allez utiliser dans cette leçon, pour comprendre le fonctionnement sans créer de compte.

## Un « serveur » local : le dépôt nu

Sur un serveur, on utilise un **dépôt nu** (*bare repository*) : il contient l'historique (l'équivalent du dossier `.git`) mais pas de répertoire de travail, puisque personne n'y modifie de fichiers directement. Par convention, son nom se termine par `.git`.

```bash
cd ~
git init --bare serveur/site-smk.git
```

```text
Initialized empty Git repository in /home/camille/serveur/site-smk.git/
```

Ce dossier `~/serveur/site-smk.git` joue désormais le rôle de « serveur » de l'équipe.

## Déclarer le dépôt distant : git remote

Dans votre dépôt, déclarez ce dépôt distant sous le nom `origin`, le nom donné par convention au dépôt distant principal :

```bash
cd ~/site-smk
git remote add origin ~/serveur/site-smk.git
git remote -v
```

```text
origin	/home/camille/serveur/site-smk.git (fetch)
origin	/home/camille/serveur/site-smk.git (push)
```

`git remote -v` affiche, pour chaque dépôt distant, l'adresse utilisée pour récupérer (*fetch*) et pour envoyer (*push*). Avec GitHub, l'adresse ressemblerait à `https://github.com/compte/site-smk.git`.

## Envoyer ses commits : git push

```bash
git push -u origin main
```

```text
Enumerating objects: 62, done.
Counting objects: 100% (62/62), done.
Delta compression using up to 2 threads
Compressing objects: 100% (52/52), done.
Writing objects: 100% (62/62), 6.25 KiB | 3.12 MiB/s, done.
Total 62 (delta 21), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

Que s'est-il passé ?

- Git a compté et compressé les objets (fichiers, commits) absents du dépôt distant, puis les a envoyés ; ces lignes de progression (nombre d'objets, taille, débit, nombre de *threads*) varient d'un projet et d'une machine à l'autre ;
- `* [new branch] main -> main` : la branche `main` a été créée sur le dépôt distant ;
- l'option `-u` (`--set-upstream`) a relié votre branche `main` locale à `origin/main` : c'est sa **branche de suivi** (*upstream*). Désormais, un simple `git push` ou `git pull` sur `main` saura avec quoi se synchroniser.

`git branch -vv` montre ce lien :

```bash
git branch -vv
```

```text
* main 221e56e [origin/main] Merge branch 'horaires-ete'
```

## Les branches de suivi à distance

`origin/main` est une **branche de suivi à distance** (*remote-tracking branch*) : une copie locale, en lecture seule, de l'état de `main` sur `origin` lors de votre dernière synchronisation. Elle apparaît dans l'historique :

```bash
git log --oneline -n 2
```

```text
221e56e (HEAD -> main, origin/main) Merge branch 'horaires-ete'
4148abb Ouvre le samedi
```

`HEAD -> main, origin/main` : votre branche et celle du dépôt distant pointent sur le même commit, vous êtes synchronisé. Attention, `origin/main` ne se met **pas** à jour toute seule : seules les commandes réseau (`fetch`, `pull`, `push`) la rafraîchissent.

## Rejoindre un projet : git clone

Lucas rejoint le projet. Il ne crée pas de dépôt : il **clone** le dépôt distant, c'est-à-dire qu'il en récupère une copie complète, historique compris. Pour simuler son ordinateur, travaillez dans un dossier `~/lucas` :

```bash
mkdir ~/lucas
cd ~/lucas
git clone ~/serveur/site-smk.git
```

```text
Cloning into 'site-smk'...
done.
```

`git clone` a créé le dossier `site-smk`, téléchargé tout l'historique, déclaré automatiquement le dépôt distant sous le nom `origin`, et créé la branche `main` reliée à `origin/main`.

```bash
cd site-smk
git log --oneline -n 3
git remote -v
```

```text
221e56e (HEAD -> main, origin/main, origin/HEAD) Merge branch 'horaires-ete'
4148abb Ouvre le samedi
20dd1c6 Passe aux horaires d'été
origin	/home/camille/serveur/site-smk.git (fetch)
origin	/home/camille/serveur/site-smk.git (push)
```

`origin/HEAD` désigne la branche par défaut du dépôt distant, ici `main`. Lucas configure son identité **dans ce dépôt uniquement** (sans `--global`), puisqu'ici vous simulez deux personnes sur la même machine :

```bash
git config user.name "Lucas Bernard"
git config user.email "lucas@exemple.fr"
```

> Sur un vrai projet, chaque personne travaille sur son propre ordinateur avec sa propre configuration globale : ce réglage local n'est nécessaire ici que pour la simulation.

## Le vocabulaire des dépôts distants

| Commande | Rôle |
|---|---|
| `git remote add nom adresse` | déclarer un dépôt distant |
| `git remote -v` | lister les dépôts distants |
| `git clone adresse` | copier un dépôt distant (crée `origin` automatiquement) |
| `git push -u origin branche` | envoyer une branche et la relier à sa branche de suivi |
| `git push` | envoyer la branche courante vers sa branche de suivi |
| `git branch -vv` | voir le lien entre branches locales et distantes |

## À retenir

- Un dépôt distant est une copie partagée du dépôt ; `origin` est le nom conventionnel du dépôt distant principal.
- Un serveur héberge des dépôts **nus** (`git init --bare`), sans répertoire de travail.
- `git remote add origin adresse` déclare le dépôt distant ; `git push -u origin main` envoie `main` et la relie à `origin/main`.
- `origin/main` est la photo de `main` sur le serveur lors de la dernière synchronisation.
- `git clone` copie un dépôt complet et configure `origin` automatiquement.

## Exercices

### Exercice 1 — Un deuxième dépôt distant

Créez un dépôt nu `~/sauvegarde/site-smk.git`, déclarez-le dans `site-smk` sous le nom `sauvegarde`, envoyez-y `main`, puis listez les dépôts distants.

```solution-bash
git init --bare ~/sauvegarde/site-smk.git
cd ~/site-smk
git remote add sauvegarde ~/sauvegarde/site-smk.git
git push sauvegarde main
git remote -v
```

```text
Initialized empty Git repository in /home/camille/sauvegarde/site-smk.git/
Enumerating objects: 62, done.
Counting objects: 100% (62/62), done.
Delta compression using up to 2 threads
Compressing objects: 100% (52/52), done.
Writing objects: 100% (62/62), 6.25 KiB | 2.08 MiB/s, done.
Total 62 (delta 21), reused 0 (delta 0), pack-reused 0
To /home/camille/sauvegarde/site-smk.git
 * [new branch]      main -> main
origin	/home/camille/serveur/site-smk.git (fetch)
origin	/home/camille/serveur/site-smk.git (push)
sauvegarde	/home/camille/sauvegarde/site-smk.git (fetch)
sauvegarde	/home/camille/sauvegarde/site-smk.git (push)
```

```solution-text
Un dépôt peut avoir plusieurs dépôts distants, chacun avec son nom. Sans -u, la branche main
reste reliée à origin/main : git push seul continue d'envoyer vers origin.
```

### Exercice 2 — Push, clone ou remote ?

Associez chaque situation à une commande : (a) vous arrivez dans une équipe dont le code est déjà sur un serveur ; (b) vous avez fait trois commits et voulez les partager ; (c) vous voulez vérifier l'adresse du serveur.

```solution-text
(a) git clone adresse : on récupère une copie complète du dépôt existant.
(b) git push : on envoie ses commits vers le dépôt distant.
(c) git remote -v : on affiche les dépôts distants et leurs adresses.
```
"""

M4_L2 = r"""
## GitHub en quelques mots

**GitHub** est une plateforme en ligne qui héberge des dépôts Git. Pour chaque dépôt, elle offre une page web où l'on peut parcourir les fichiers et l'historique, et des outils de collaboration : *pull requests* (module 5), *issues* (tickets pour signaler un bug ou proposer une idée), wiki, automatisations (GitHub Actions)…

GitHub n'est pas indispensable pour utiliser Git, et ce n'est pas la seule plateforme : GitLab et Bitbucket offrent des services comparables, avec des noms parfois différents (GitLab parle de *merge requests*). Les commandes Git de cette leçon sont les mêmes partout.

> L'interface de GitHub, ses offres et ses limites évoluent régulièrement. Cette leçon décrit les étapes durables ; si un bouton a changé de nom ou de place, la documentation de GitHub vous guidera. Les commandes qui contactent GitHub sont présentées sans sortie : leur affichage dépend de votre compte et de votre configuration.

## Créer un compte et un dépôt

1. Créez un compte sur le site de GitHub (une offre gratuite existe). Choisissez un **nom d'utilisateur** sobre : il apparaîtra dans l'adresse de tous vos dépôts.
2. Activez l'**authentification à deux facteurs** dans les paramètres de sécurité : votre compte donnera accès à votre code, protégez-le.
3. Créez un nouveau dépôt (bouton *New repository*). Indiquez son nom (`site-smk`), une description, et sa **visibilité** :
   - **public** : visible par tous, idéal pour un portfolio ou un projet libre ;
   - **privé** : visible seulement par vous et les personnes que vous invitez.
4. GitHub propose d'initialiser le dépôt avec un README, un `.gitignore` ou une licence. **Si vous avez déjà un dépôt local** (comme `site-smk`), laissez le dépôt GitHub **vide** : vous allez y pousser votre historique existant, et un premier commit créé côté GitHub entrerait en conflit avec lui.

## S'authentifier : HTTPS ou SSH

Pour lire un dépôt public, aucune authentification n'est nécessaire. Mais pour **envoyer** des commits, GitHub doit savoir qui vous êtes. Deux méthodes existent, chacune avec son type d'adresse :

| | HTTPS | SSH |
|---|---|---|
| Adresse | `https://github.com/compte/site-smk.git` | `git@github.com:compte/site-smk.git` |
| Identification | un gestionnaire d'identifiants ou un jeton d'accès personnel | une paire de clés SSH |
| Mise en place | simple | quelques étapes, une fois par ordinateur |

**Le mot de passe de votre compte ne sert pas** à pousser en HTTPS : GitHub l'a remplacé par d'autres mécanismes.

- **En HTTPS**, le plus simple est d'utiliser un **gestionnaire d'identifiants** : *Git Credential Manager*, fourni avec Git for Windows, ou l'outil en ligne de commande officiel de GitHub, `gh` (`gh auth login`). Au premier `git push`, une fenêtre de connexion s'ouvre dans votre navigateur, puis l'accès est mémorisé. À défaut, vous pouvez créer un **jeton d'accès personnel** (*personal access token*) dans les paramètres de développeur de GitHub et le saisir à la place du mot de passe.
- **En SSH**, vous générez une paire de clés : une clé **privée**, qui ne quitte jamais votre ordinateur, et une clé **publique**, que vous déposez dans les paramètres SSH de votre compte GitHub.

```bash
ssh-keygen -t ed25519 -C "<votre-email>"
cat ~/.ssh/id_ed25519.pub
```

La première commande crée la paire de clés dans `~/.ssh` (acceptez l'emplacement proposé et choisissez une phrase de passe) ; la seconde affiche la clé **publique** (extension `.pub`), à copier dans GitHub. Testez ensuite la connexion avec `ssh -T git@github.com` : GitHub répond par un message de bienvenue qui cite votre nom d'utilisateur.

> Un jeton d'accès ou une clé privée **donne accès à votre compte**. Ne les copiez jamais dans un fichier du projet, un commit, une capture d'écran ou un message. Si cela arrive, révoquez-les immédiatement dans les paramètres de GitHub et créez-en de nouveaux.

## Envoyer un dépôt existant sur GitHub

Après la création d'un dépôt vide, GitHub affiche les commandes à taper. Pour un dépôt local existant, elles reviennent à ceci (avec votre nom d'utilisateur à la place de `camille-exemple`) :

```bash
cd ~/site-smk
git remote add github https://github.com/camille-exemple/site-smk.git
git push -u github main
```

Si votre dépôt n'a pas encore de dépôt distant, nommez-le plutôt `origin`, comme le fait GitHub dans ses instructions. Ici, `origin` est déjà pris par le « serveur » local de la leçon précédente : on choisit donc un autre nom, `github`. Pour remplacer l'adresse d'un dépôt distant existant, utilisez `git remote set-url origin nouvelle-adresse`.

Rechargez la page du dépôt sur GitHub : vos fichiers et votre historique y sont, et le contenu de `README.md` s'affiche sous la liste des fichiers.

## Cloner un dépôt GitHub

Pour récupérer un dépôt existant, copiez son adresse depuis le bouton *Code* de sa page, puis :

```bash
git clone https://github.com/camille-exemple/site-smk.git
```

`git clone` fonctionne avec n'importe quel dépôt public, sans compte. Vous pouvez ainsi lire le code de milliers de projets libres, l'exécuter et étudier leur historique avec `git log`.

## Le README, vitrine du projet

Le fichier `README.md` est la première chose que voient les visiteurs. Un bon README répond à quelques questions :

- **Quoi ?** Ce que fait le projet, en deux ou trois phrases.
- **Comment l'installer et le lancer ?** Les commandes exactes.
- **Comment contribuer ?** Les règles de l'équipe, ou un lien vers un fichier `CONTRIBUTING.md`.
- **Sous quelle licence ?** Sans licence, un dépôt public est visible mais, juridiquement, personne n'a le droit de réutiliser le code. Le fichier `LICENSE` précise ce qui est permis.

Le format Markdown permet des titres (`#`), des listes (`-`), du code entre accents graves et des liens. Voici un exemple de README pour le site :

```text
# Site de SMK Formation

Site vitrine statique de l'organisme SMK Formation (HTML et CSS).

## Lancer le site
Ouvrez index.html dans un navigateur : aucune installation n'est nécessaire.

## Contribuer
Créez une branche, puis ouvrez une pull request vers main.
```

## Ce que GitHub ajoute à Git

| Fonction | À quoi elle sert |
|---|---|
| Pull requests | proposer, relire et discuter des modifications avant de les fusionner (module 5) |
| Issues | signaler un bug, proposer une idée, suivre les tâches |
| Forks | copier le dépôt de quelqu'un d'autre sur son compte pour y contribuer (module 5) |
| Releases | publier des versions du projet à partir d'étiquettes Git (module 5) |
| GitHub Actions | lancer automatiquement des tests ou des déploiements à chaque push |
| GitHub Pages | publier un site statique directement depuis un dépôt |

## À retenir

- GitHub héberge des dépôts Git et ajoute des outils de collaboration ; GitLab et Bitbucket sont des alternatives.
- Pour pousser un dépôt local existant, créez sur GitHub un dépôt **vide**, puis `git remote add` et `git push -u`.
- Authentification : HTTPS avec un gestionnaire d'identifiants ou un jeton d'accès personnel, ou SSH avec une paire de clés.
- Jetons et clés privées sont des secrets : jamais dans un commit ; révoquez-les en cas de fuite.
- Un bon README explique le projet, son lancement, les contributions et la licence.

## Exercices

### Exercice 1 — Choisir l'adresse

Que signifient ces deux adresses, et laquelle demande une clé SSH ? `https://github.com/smk-exemple/catalogue.git` et `git@github.com:smk-exemple/catalogue.git`.

```solution-text
Les deux désignent le même dépôt « catalogue » du compte smk-exemple.
La première passe par HTTPS (gestionnaire d'identifiants ou jeton d'accès personnel pour pousser).
La seconde passe par SSH : elle nécessite une paire de clés, dont la clé publique est enregistrée sur GitHub.
```

### Exercice 2 — Le dépôt refusé

Camille crée sur GitHub un dépôt en cochant « Ajouter un README », puis tente d'y pousser son dépôt local existant : le push est refusé. Pourquoi, et comment l'éviter la prochaine fois ?

```solution-text
GitHub a créé un premier commit (le README) que le dépôt local ne possède pas : les deux historiques
n'ont aucun point commun, et Git refuse d'écraser le commit distant. Pour un dépôt local existant,
il faut créer le dépôt GitHub vide (sans README, .gitignore ni licence), puis pousser.
```

### Exercice 3 — Une fuite de jeton

Un collègue a commité par erreur un fichier contenant son jeton d'accès personnel GitHub et l'a poussé sur un dépôt public. Quelles actions recommandez-vous, dans quel ordre ?

```solution-text
1. Révoquer immédiatement le jeton dans les paramètres de GitHub : il faut le considérer comme compromis,
   car il reste lisible dans l'historique et a pu être copié.
2. Créer un nouveau jeton, stocké hors du dépôt (gestionnaire d'identifiants).
3. Retirer le fichier du dépôt et l'ajouter au .gitignore.
Supprimer le fichier sans révoquer le jeton ne protège rien.
```
"""

M4_L3 = r"""
## Trois commandes pour se synchroniser

| Commande | Effet |
|---|---|
| `git fetch` | **télécharge** les nouveaux commits du dépôt distant et met à jour `origin/main`, sans toucher à vos branches ni à vos fichiers |
| `git pull` | `git fetch`, **puis** intègre `origin/main` dans votre branche courante |
| `git push` | **envoie** vos commits sur le dépôt distant |

Vous allez simuler le travail de deux personnes : Camille dans `~/site-smk` et Lucas dans `~/lucas/site-smk`, toutes deux reliées au « serveur » `~/serveur/site-smk.git`.

## Lucas publie un commit

```bash
cd ~/lucas/site-smk
echo "<h1>Nos formations</h1>" > formations.html
git add formations.html
git commit -m "Ajoute la page des formations"
git push
```

```text
[main 0c5d05e] Ajoute la page des formations
 1 file changed, 1 insertion(+)
 create mode 100644 formations.html
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 2 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 310 bytes | 310.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   221e56e..0c5d05e  main -> main
```

## Camille récupère : git fetch

De son côté, Camille ne voit encore rien. `git fetch` télécharge les nouveautés :

```bash
cd ~/site-smk
git fetch
```

```text
remote: Enumerating objects: 4, done.
remote: Counting objects: 100% (4/4), done.
remote: Compressing objects: 100% (2/2), done.
remote: Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), 290 bytes | 290.00 KiB/s, done.
From /home/camille/serveur/site-smk
   221e56e..0c5d05e  main       -> origin/main
```

`origin/main` a avancé, mais la branche `main` de Camille et ses fichiers sont intacts. `git status` compare les deux :

```bash
git status
```

```text
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

Avant d'intégrer, Camille peut examiner ce qui arrive. La notation `main..origin/main` désigne les commits présents dans `origin/main` mais pas dans `main` :

```bash
git log --oneline main..origin/main
```

```text
0c5d05e (origin/main) Ajoute la page des formations
```

## Intégrer : git pull

```bash
git pull
```

```text
Updating 221e56e..0c5d05e
Fast-forward
 formations.html | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 formations.html
```

`main` n'avait pas bougé depuis la dernière synchronisation : Git a fait une avance rapide. Le fichier `formations.html` est maintenant dans le dossier de Camille.

> `git fetch` est toujours sans risque : il ne modifie que les branches de suivi `origin/…`. Prenez l'habitude de faire un `git fetch` puis un `git status` pour savoir où vous en êtes avant de commencer à travailler.

## Quand le push est refusé

Le lendemain, Lucas et Camille travaillent en même temps. Lucas publie une modification du README :

```bash
cd ~/lucas/site-smk
echo "Équipe : Camille et Lucas." >> README.md
git commit -am "Présente l'équipe dans le README"
git push
```

```text
[main 163dc75] Présente l'équipe dans le README
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 342 bytes | 342.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   0c5d05e..163dc75  main -> main
```

Camille, qui n'a pas récupéré ce commit, modifie la page de contact et tente de publier :

```bash
cd ~/site-smk
echo "<p>Téléphone : 01 23 45 67 89</p>" >> contact.html
git commit -am "Ajoute le téléphone sur la page contact"
git push
```

```text
[main e076a51] Ajoute le téléphone sur la page contact
 1 file changed, 1 insertion(+)
To /home/camille/serveur/site-smk.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '/home/camille/serveur/site-smk.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

Le dépôt distant contient un commit que Camille n'a pas (*fetch first*). Si Git acceptait ce push, le commit de Lucas serait perdu : il refuse donc, et suggère de faire d'abord un `git pull`.

## Branches divergentes

```bash
git pull
```

```text
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), 322 bytes | 161.00 KiB/s, done.
From /home/camille/serveur/site-smk
   0c5d05e..163dc75  main       -> origin/main
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint:
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint:
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
```

Les versions récentes de Git ne choisissent pas à votre place quand les deux branches ont divergé : elles demandent comment combiner les historiques. Les commits de Lucas ont bien été téléchargés (`origin/main` est à jour), mais rien n'a été intégré. Trois réglages sont possibles :

| Réglage | Comportement de `git pull` en cas de divergence |
|---|---|
| `pull.rebase false` | **fusion** : crée un commit de fusion (comportement historique) |
| `pull.rebase true` | **rebase** : recopie vos commits locaux au-dessus de ceux du serveur, pour un historique linéaire |
| `pull.ff only` | refuse tout ce qui n'est pas une avance rapide |

Ce choix relève des habitudes de l'équipe. Cette formation utilise la fusion, que vous maîtrisez déjà ; réglez-la une fois pour tous vos dépôts :

```bash
git config --global pull.rebase false
git pull
```

```text
Merge made by the 'ort' strategy.
 README.md | 1 +
 1 file changed, 1 insertion(+)
```

Comme pour toute fusion, Git ouvre l'éditeur avec un message proposé ; enregistrez et fermez pour l'accepter. Les deux modifications touchaient des fichiers différents : pas de conflit. S'il y en avait eu un, vous le résoudriez exactement comme au module 3, puis vous termineriez par `git commit`.

```bash
git log --oneline --graph -n 4
```

```text
*   875b69e (HEAD -> main) Merge branch 'main' of /home/camille/serveur/site-smk
|\
| * 163dc75 (origin/main) Présente l'équipe dans le README
* | e076a51 Ajoute le téléphone sur la page contact
|/
* 0c5d05e Ajoute la page des formations
```

Camille peut maintenant publier, puisque son historique contient celui du serveur :

```bash
git push
```

```text
Enumerating objects: 9, done.
Counting objects: 100% (8/8), done.
Delta compression using up to 2 threads
Compressing objects: 100% (5/5), done.
Writing objects: 100% (5/5), 614 bytes | 614.00 KiB/s, done.
Total 5 (delta 3), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   163dc75..875b69e  main -> main
```

Et Lucas récupère le tout :

```bash
cd ~/lucas/site-smk
git pull
```

```text
remote: Enumerating objects: 9, done.
remote: Counting objects: 100% (8/8), done.
remote: Compressing objects: 100% (5/5), done.
remote: Total 5 (delta 3), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (5/5), 594 bytes | 297.00 KiB/s, done.
From /home/camille/serveur/site-smk
   163dc75..875b69e  main       -> origin/main
Updating 163dc75..875b69e
Fast-forward
 contact.html | 1 +
 1 file changed, 1 insertion(+)
```

## Une routine qui évite les ennuis

1. **Avant de commencer** : `git pull` (ou `git fetch` puis `git status`).
2. **Pendant** : des commits petits et fréquents.
3. **Avant de publier** : `git pull` pour intégrer le travail des autres, vérifiez que tout fonctionne, puis `git push`.

> N'utilisez jamais `git push --force` sur une branche partagée pour « passer en force » après un refus : vous effaceriez les commits de vos collègues sur le serveur. Le refus est une protection.

## À retenir

- `git fetch` télécharge sans rien modifier localement ; `git pull` = `fetch` + intégration ; `git push` envoie.
- `git status` après un `fetch` indique si vous êtes en avance, en retard ou en divergence avec `origin/main`.
- `git log main..origin/main` liste les commits qui vont arriver.
- Un push est refusé si le serveur contient des commits que vous n'avez pas : faites `git pull`, puis `git push`.
- En cas de divergence, `git pull` fusionne ou rebase selon le réglage `pull.rebase` ; ne forcez jamais un push sur une branche partagée.

## Exercices

### Exercice 1 — En avance ou en retard ?

Que signifie le message `Your branch is ahead of 'origin/main' by 2 commits.` et que faut-il faire ?

```solution-text
Votre branche main contient 2 commits que le dépôt distant n'a pas encore (d'après la dernière
synchronisation). Il faut les publier avec git push (après un git pull si d'autres ont pu publier entre-temps).
```

### Exercice 2 — Fetch avant tout

Lucas publie une page `faq.html`. Côté Camille, récupérez son commit sans l'intégrer, affichez-le, puis intégrez-le.

```solution-bash
cd ~/lucas/site-smk
echo "<h1>Questions fréquentes</h1>" > faq.html
git add faq.html
git commit -m "Ajoute la FAQ"
git push
cd ~/site-smk
git fetch
git log --oneline main..origin/main
git pull
```

```text
[main b90e41c] Ajoute la FAQ
 1 file changed, 1 insertion(+)
 create mode 100644 faq.html
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 2 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 301 bytes | 301.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   875b69e..b90e41c  main -> main
remote: Enumerating objects: 4, done.
remote: Counting objects: 100% (4/4), done.
remote: Compressing objects: 100% (2/2), done.
remote: Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), 281 bytes | 281.00 KiB/s, done.
From /home/camille/serveur/site-smk
   875b69e..b90e41c  main       -> origin/main
b90e41c (origin/main) Ajoute la FAQ
Updating 875b69e..b90e41c
Fast-forward
 faq.html | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 faq.html
```

### Exercice 3 — Le push refusé

Après un push refusé avec le message `! [rejected] main -> main (fetch first)`, un collègue propose `git push --force`. Que répondez-vous ?

```solution-text
Non : le refus signifie que le serveur contient des commits que vous n'avez pas. Un push forcé
remplacerait l'historique du serveur par le vôtre et effacerait ces commits. Il faut faire git pull
(résoudre les éventuels conflits), puis git push.
```
"""

QUIZ_M4 = [
    ("single", "Que désigne habituellement le nom origin ?", None,
     ["La première branche du dépôt", "Le premier commit", "Le dépôt distant principal, celui dont on a cloné le projet",
      "Le dossier .git"], [2],
     "origin est le nom donné par convention au dépôt distant principal ; git clone le crée automatiquement. Ce n'est qu'un nom : on peut en choisir un autre."),
    ("single", "Que fait l'option -u dans git push -u origin main ?", None,
     ["Elle relie la branche locale main à origin/main, pour que git push et git pull fonctionnent ensuite sans argument",
      "Elle force l'envoi", "Elle met à jour Git", "Elle envoie uniquement les fichiers modifiés"], [0],
     "-u (--set-upstream) définit la branche de suivi : les git push et git pull suivants sur main sauront avec quelle branche distante se synchroniser."),
    ("multiple", "Que fait git clone ?", None,
     ["Il copie tout l'historique du dépôt distant", "Il déclare le dépôt distant sous le nom origin",
      "Il crée une branche locale main reliée à origin/main", "Il supprime le dépôt distant"], [0, 1, 2],
     "git clone récupère une copie complète du dépôt (historique compris), configure origin et crée la branche principale locale, reliée à sa branche de suivi."),
    ("single", "Quelle est la différence entre git fetch et git pull ?", None,
     ["Aucune, ce sont des synonymes", "git fetch envoie, git pull reçoit",
      "git fetch télécharge sans modifier vos branches ; git pull télécharge puis intègre dans la branche courante",
      "git fetch ne fonctionne qu'avec GitHub"], [2],
     "git fetch met seulement à jour les branches de suivi (origin/main). git pull enchaîne fetch et une intégration (fusion ou rebase) dans votre branche."),
    ("single", "Votre git push est refusé avec le message « [rejected] main -> main (fetch first) ». Que faut-il faire ?", None,
     ["git push --force", "git pull, puis git push", "Supprimer le dépôt et le recloner", "git reset --hard origin/main"], [1],
     "Le serveur contient des commits que vous n'avez pas. git pull les intègre (en résolvant d'éventuels conflits), puis git push peut réussir. Forcer effacerait le travail des autres."),
    ("true_false", "Pour pousser en HTTPS sur GitHub, on saisit le mot de passe de son compte GitHub.", None,
     ["Vrai", "Faux"], [1],
     "GitHub n'accepte pas le mot de passe du compte pour les opérations Git : on utilise un gestionnaire d'identifiants ou un jeton d'accès personnel (ou SSH avec une paire de clés)."),
    ("single", "Vous avez un dépôt local avec plusieurs commits et créez un dépôt sur GitHub pour l'y envoyer. Que faut-il faire à la création ?", None,
     ["Cocher « Ajouter un README »", "Ajouter une licence et un .gitignore",
      "Laisser le dépôt GitHub vide", "Choisir obligatoirement la visibilité publique"], [2],
     "Un dépôt GitHub initialisé contient déjà un commit sans rapport avec votre historique, et le push serait refusé. Pour un dépôt local existant, on crée un dépôt vide."),
    ("multiple", "Lesquels de ces éléments sont des secrets à ne jamais commiter ?", None,
     ["Une clé SSH privée (id_ed25519)", "Un jeton d'accès personnel GitHub", "Une clé SSH publique (id_ed25519.pub)", "Le fichier README.md"], [0, 1],
     "La clé privée et le jeton donnent accès à votre compte. La clé publique est faite pour être partagée (on la dépose sur GitHub) et le README est public par nature."),
    ("single", "Que montre git log --oneline main..origin/main ?", None,
     ["Les commits présents dans origin/main mais pas encore dans main", "Tous les commits du dépôt",
      "Les commits de main qui ne sont pas sur le serveur", "Les différences de fichiers entre main et origin/main"], [0],
     "A..B désigne les commits accessibles depuis B mais pas depuis A : ici, ce qui arrivera dans main lors de la prochaine intégration."),
    ("single", "Après un git fetch, git status affiche « Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded. » Que va faire git pull ?", None,
     ["Créer un commit de fusion", "Une avance rapide de main jusqu'à origin/main",
      "Provoquer un conflit", "Envoyer votre commit sur le serveur"], [1],
     "Vous n'avez aucun commit local que le serveur n'a pas : il suffit d'avancer main jusqu'à origin/main, sans commit de fusion."),
]

# ---------------------------------------------------------------------------
# Module 5 — Collaborer avec des pull requests
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Qu'est-ce qu'une pull request ?

Jusqu'ici, Camille et Lucas poussaient directement sur `main`. Dans une équipe, on préfère presque toujours un autre fonctionnement : chaque changement est développé sur une **branche**, puis **proposé** à l'équipe avant d'entrer dans `main`. Cette proposition s'appelle une **pull request** (souvent abrégée PR ; GitLab parle de *merge request*).

Une pull request est une fonction de la plateforme (GitHub, GitLab…), pas une commande Git. Elle réunit sur une page web :

- la description du changement : quoi, pourquoi, comment le tester ;
- le **diff** de tous les commits de la branche ;
- une **discussion** : commentaires généraux ou ligne par ligne ;
- le résultat des vérifications automatiques éventuelles (tests lancés à chaque push) ;
- le bouton de **fusion**, une fois la proposition acceptée.

Avantages : chaque changement est relu par au moins une autre personne, `main` reste toujours stable, et l'historique des discussions documente les décisions.

## Le flux de travail en six étapes

1. Mettre `main` à jour (`git switch main`, `git pull`).
2. Créer une branche de fonctionnalité (`git switch -c nom-explicite`).
3. Faire des commits sur cette branche.
4. Pousser la branche (`git push -u origin nom-explicite`).
5. Ouvrir la pull request sur la plateforme ; l'équipe relit, vous corrigez si besoin.
6. Fusionner, puis supprimer la branche et mettre `main` à jour.

Les étapes Git (1 à 4 et 6) s'exécutent exactement comme ci-dessous ; les étapes sur la plateforme (5 et le bouton de fusion) sont décrites, puis simulées avec Git sur le « serveur » local.

## Étapes 1 à 4 : préparer et pousser la branche

Camille doit ajouter une page de tarifs.

```bash
cd ~/site-smk
git switch main
git pull
git switch -c page-tarifs
```

```text
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
Switched to a new branch 'page-tarifs'
```

> Donnez à vos branches des noms courts et explicites, en minuscules avec des tirets : `page-tarifs`, `correction-lien-contact`. Certaines équipes ajoutent un préfixe (`feature/…`, `fix/…`) ou le numéro d'une issue.

```bash
cat > tarifs.html <<'EOF'
<h1>Nos tarifs</h1>
<p>Formation Git : 49 euros</p>
EOF
git add tarifs.html
git commit -m "Ajoute la page des tarifs"
git push -u origin page-tarifs
```

```text
[page-tarifs 937231b] Ajoute la page des tarifs
 1 file changed, 2 insertions(+)
 create mode 100644 tarifs.html
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 335 bytes | 335.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
 * [new branch]      page-tarifs -> page-tarifs
branch 'page-tarifs' set up to track 'origin/page-tarifs'.
```

La branche `page-tarifs` existe maintenant sur le serveur. Sur GitHub, le terminal afficherait en plus un message `remote:` contenant un lien pour créer la pull request.

## Étape 5 : ouvrir la pull request et la faire relire

Sur la page du dépôt GitHub, un bandeau propose d'ouvrir une pull request pour la branche récemment poussée (sinon : onglet *Pull requests*, bouton *New pull request*). Choisissez :

- la branche **de base** (*base*), qui recevra les changements : `main` ;
- la branche **à comparer** (*compare*), qui contient le travail : `page-tarifs`.

Donnez un titre clair et une description : ce que fait la PR, pourquoi, et comment vérifier. Vous pouvez désigner des relecteurs (*reviewers*).

Lucas relit. Il peut aussi récupérer la branche chez lui pour l'essayer :

```bash
cd ~/lucas/site-smk
git fetch
git switch page-tarifs
```

```text
remote: Enumerating objects: 4, done.
remote: Counting objects: 100% (4/4), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), 315 bytes | 157.00 KiB/s, done.
From /home/camille/serveur/site-smk
 * [new branch]      page-tarifs -> origin/page-tarifs
branch 'page-tarifs' set up to track 'origin/page-tarifs'.
Switched to a new branch 'page-tarifs'
```

Comme `origin/page-tarifs` existe, `git switch page-tarifs` a créé une branche locale du même nom, reliée à la branche distante. Lucas remarque qu'il manque le lien de retour vers l'accueil et laisse un commentaire dans la PR, en demandant une modification (*Request changes*).

## Mettre à jour la pull request

Pour corriger, Camille n'ouvre pas de nouvelle PR : elle ajoute simplement des commits **sur la même branche** et les pousse. La pull request se met à jour automatiquement.

```bash
cd ~/site-smk
echo '<p><a href="index.html">Retour à l'"'"'accueil</a></p>' >> tarifs.html
git commit -am "Ajoute le lien de retour vers l'accueil"
git push
```

```text
[page-tarifs 94780b5] Ajoute le lien de retour vers l'accueil
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 374 bytes | 374.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   937231b..94780b5  page-tarifs -> page-tarifs
```

> La commande `echo` ci-dessus utilise une astuce de guillemets pour écrire une apostrophe ; avec votre éditeur, ajoutez simplement la ligne `<p><a href="index.html">Retour à l'accueil</a></p>` à la fin de `tarifs.html`.

Lucas relit à nouveau et **approuve** (*Approve*).

## Étape 6 : fusionner

Sur GitHub, le bouton de fusion propose trois méthodes :

| Méthode | Résultat dans `main` |
|---|---|
| *Create a merge commit* | les commits de la branche + un commit de fusion (comme `git merge --no-ff`) |
| *Squash and merge* | **un seul** commit regroupant tous les changements de la branche |
| *Rebase and merge* | les commits de la branche recopiés un par un au bout de `main`, sans commit de fusion |

L'équipe choisit une convention (l'administrateur du dépôt peut n'autoriser que certaines méthodes). Pour simuler le bouton *Create a merge commit* sur le serveur local, Camille fusionne elle-même avec `--no-ff`, puis pousse `main` :

```bash
git switch main
git merge --no-ff -m "Fusionne la pull request : page des tarifs" page-tarifs
git push
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Merge made by the 'ort' strategy.
 tarifs.html | 3 +++
 1 file changed, 3 insertions(+)
 create mode 100644 tarifs.html
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 235 bytes | 235.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   875b69e..873ef94  main -> main
```

## Après la fusion : faire le ménage

La branche a rempli son rôle. Sur GitHub, un bouton *Delete branch* apparaît après la fusion ; en ligne de commande, `git push origin --delete` supprime une branche distante :

```bash
git branch -d page-tarifs
git push origin --delete page-tarifs
```

```text
Deleted branch page-tarifs (was 94780b5).
To /home/camille/serveur/site-smk.git
 - [deleted]         page-tarifs
```

Lucas met à jour son `main` et supprime sa copie locale de la branche. L'option `--prune` de `git fetch` supprime aussi les branches de suivi dont la branche distante a disparu :

```bash
cd ~/lucas/site-smk
git switch main
git pull
git branch -d page-tarifs
git fetch --prune
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
remote: Enumerating objects: 7, done.
remote: Counting objects: 100% (7/7), done.
remote: Compressing objects: 100% (4/4), done.
remote: Total 4 (delta 2), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (4/4), 501 bytes | 250.00 KiB/s, done.
From /home/camille/serveur/site-smk
   875b69e..873ef94  main       -> origin/main
Updating 875b69e..873ef94
Fast-forward
 tarifs.html | 3 +++
 1 file changed, 3 insertions(+)
 create mode 100644 tarifs.html
Deleted branch page-tarifs (was 937231b).
From /home/camille/serveur/site-smk
 - [deleted]         (none)     -> origin/page-tarifs
```

## Bien relire une pull request

- Lisez d'abord la description : savez-vous ce que la PR doit faire, et pourquoi ?
- Vérifiez que le changement fait ce qui est annoncé, **et seulement cela**.
- Commentez le code, pas la personne ; proposez une solution plutôt que de signaler seulement un problème.
- Distinguez ce qui est bloquant de ce qui relève du goût personnel.
- Une PR courte (quelques dizaines de lignes) se relit bien ; une PR énorme se relit mal. Découpez.

## À retenir

- Une pull request propose de fusionner une branche dans une autre ; c'est une fonction de la plateforme, pas une commande Git.
- Flux : `main` à jour → branche → commits → `git push -u origin branche` → PR → relecture → fusion → nettoyage.
- Pour corriger une PR, on pousse de nouveaux commits sur la même branche : elle se met à jour.
- Trois méthodes de fusion : commit de fusion, *squash* (un seul commit), *rebase* (historique linéaire).
- Après la fusion : supprimer la branche (`git branch -d`, `git push origin --delete`) et `git fetch --prune`.

## Exercices

### Exercice 1 — Remettre les étapes dans l'ordre

Remettez dans l'ordre : (a) ouvrir la PR ; (b) `git switch -c correction-titre` ; (c) `git pull` sur `main` ; (d) `git push -u origin correction-titre` ; (e) fusionner après approbation ; (f) `git commit`.

```solution-text
c, b, f, d, a, e : on part d'un main à jour, on crée la branche, on fait les commits,
on pousse la branche, on ouvre la pull request, puis on fusionne après relecture et approbation.
```

### Exercice 2 — Une pull request complète

Dans `site-smk`, réalisez le cycle complet pour ajouter une page `partenaires.html` : branche, commit, push de la branche, fusion simulée avec `--no-ff`, push de `main`, suppression locale et distante de la branche.

```solution-bash
cd ~/site-smk
git switch -c page-partenaires
echo "<h1>Nos partenaires</h1>" > partenaires.html
git add partenaires.html
git commit -m "Ajoute la page des partenaires"
git push -u origin page-partenaires
git switch main
git merge --no-ff -m "Fusionne la pull request : page des partenaires" page-partenaires
git push
git branch -d page-partenaires
git push origin --delete page-partenaires
```

```text
Switched to a new branch 'page-partenaires'
[page-partenaires 41bdf0c] Ajoute la page des partenaires
 1 file changed, 1 insertion(+)
 create mode 100644 partenaires.html
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 2 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 315 bytes | 315.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
 * [new branch]      page-partenaires -> page-partenaires
branch 'page-partenaires' set up to track 'origin/page-partenaires'.
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Merge made by the 'ort' strategy.
 partenaires.html | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 partenaires.html
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 238 bytes | 238.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   873ef94..1ff7165  main -> main
Deleted branch page-partenaires (was 41bdf0c).
To /home/camille/serveur/site-smk.git
 - [deleted]         page-partenaires
```

### Exercice 3 — Squash ou pas ?

La branche `page-tarifs` contient trois commits : « Ajoute la page des tarifs », « typo », « oups, encore une typo ». Quelle méthode de fusion donne l'historique le plus lisible dans `main` ?

```solution-text
« Squash and merge » : les trois commits sont regroupés en un seul commit dans main, avec un message
propre (par exemple « Ajoute la page des tarifs »). Les petits commits de correction n'encombrent pas
l'historique principal.
```
"""

M5_L2 = r"""
## Contribuer à un projet qui n'est pas le vôtre

Pour pousser une branche sur un dépôt, il faut y avoir accès **en écriture**. C'est le cas de Camille et Lucas sur `site-smk`, mais pas de Nadia, une développeuse extérieure qui voudrait proposer une amélioration. De même, vous n'avez pas le droit d'écrire dans les dépôts des grands projets libres.

La solution s'appelle un **fork** (« bifurcation ») : une **copie du dépôt sous votre propre compte**, créée en un clic par le bouton *Fork* de GitHub. Vous avez tous les droits sur votre fork ; vous y poussez vos branches, puis vous ouvrez une pull request **du fork vers le dépôt d'origine**. Les responsables du projet relisent et décident de fusionner ou non.

| | Branche dans le même dépôt | Fork |
|---|---|---|
| Qui ? | membres de l'équipe | n'importe qui |
| Droits nécessaires | écriture sur le dépôt | lecture seule (dépôt public) |
| La PR va de… | une branche vers `main` | une branche du fork vers `main` du dépôt d'origine |

## Simuler un fork

Un fork n'est, au fond, qu'une copie du dépôt sur le serveur. Pour le simuler, clonez le dépôt nu du projet en un autre dépôt nu, qui représentera le fork de Nadia :

```bash
cd ~
git clone --bare ~/serveur/site-smk.git serveur/fork-nadia.git
```

```text
Cloning into bare repository 'serveur/fork-nadia.git'...
done.
```

Nadia clone **son fork** (et non le dépôt d'origine) sur son ordinateur, puis configure son identité :

```bash
mkdir ~/nadia
cd ~/nadia
git clone ~/serveur/fork-nadia.git site-smk
cd site-smk
git config user.name "Nadia Benali"
git config user.email "nadia@exemple.fr"
```

```text
Cloning into 'site-smk'...
done.
```

## Le dépôt upstream

Pour rester à jour avec le projet d'origine, Nadia le déclare comme second dépôt distant. Par convention, on le nomme **`upstream`** (« amont ») :

```bash
git remote add upstream ~/serveur/site-smk.git
git remote -v
```

```text
origin	/home/camille/serveur/fork-nadia.git (fetch)
origin	/home/camille/serveur/fork-nadia.git (push)
upstream	/home/camille/serveur/site-smk.git (fetch)
upstream	/home/camille/serveur/site-smk.git (push)
```

| Dépôt distant | Désigne | Droits de Nadia |
|---|---|---|
| `origin` | son fork | lecture et écriture |
| `upstream` | le dépôt d'origine | lecture seule |

## Proposer une contribution

Nadia crée une branche, fait son commit et le pousse **sur son fork** (`origin`) :

```bash
git switch -c guide-contribution
cat > CONTRIBUTING.md <<'EOF'
# Contribuer

1. Créez une branche à partir de main.
2. Faites des commits courts aux messages explicites.
3. Ouvrez une pull request vers main.
EOF
git add CONTRIBUTING.md
git commit -m "Ajoute un guide de contribution"
git push -u origin guide-contribution
```

```text
Switched to a new branch 'guide-contribution'
[guide-contribution 37e224f] Ajoute un guide de contribution
 1 file changed, 5 insertions(+)
 create mode 100644 CONTRIBUTING.md
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 405 bytes | 405.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/fork-nadia.git
 * [new branch]      guide-contribution -> guide-contribution
branch 'guide-contribution' set up to track 'origin/guide-contribution'.
```

Sur GitHub, elle ouvrirait ensuite une pull request avec comme base `main` **du dépôt d'origine** et comme branche comparée `guide-contribution` **de son fork**. GitHub propose ce choix automatiquement lorsqu'on ouvre une PR depuis un fork.

> Avant de contribuer à un projet libre, lisez son README et son fichier `CONTRIBUTING.md` s'il existe : ils indiquent les règles (style, tests, format des messages). Pour un changement important, ouvrez d'abord une *issue* pour en discuter : vous éviterez de travailler sur une idée qui serait refusée. Dans la description de la PR, une formule comme `Closes #12` permet à GitHub de fermer automatiquement l'issue n° 12 lors de la fusion.

## Garder son fork à jour

Pendant ce temps, le projet d'origine avance. Camille publie une modification :

```bash
cd ~/site-smk
echo "Licence : contenu sous droits SMK Formation." >> README.md
git commit -am "Précise la licence dans le README"
git push
```

```text
[main 1746a68] Précise la licence dans le README
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 358 bytes | 358.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   873ef94..1746a68  main -> main
```

Le fork de Nadia, lui, ne bouge pas tout seul. Pour le mettre à jour, elle récupère `upstream`, intègre `upstream/main` dans son `main`, puis pousse le résultat sur son fork :

```bash
cd ~/nadia/site-smk
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

```text
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (3/3), 338 bytes | 169.00 KiB/s, done.
From /home/camille/serveur/site-smk
 * [new branch]      main       -> upstream/main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Updating 873ef94..1746a68
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 358 bytes | 358.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/fork-nadia.git
   873ef94..1746a68  main -> main
```

> GitHub propose aussi un bouton de synchronisation (*Sync fork*) sur la page du fork. Il met à jour le fork sur le serveur ; il reste ensuite à faire un `git pull` en local.

## Marquer une version : les étiquettes (tags)

Une **étiquette** (*tag*) donne un nom fixe à un commit précis, typiquement une version publiée : `v1.0`, `v1.1`, `v2.0`. Contrairement à une branche, une étiquette **ne bouge pas**.

Le site de SMK Formation est prêt pour sa mise en ligne. Camille crée une étiquette **annotée** (`-a`), qui enregistre aussi un message, son auteur et sa date :

```bash
cd ~/site-smk
git tag -a v1.0 -m "Première version en ligne du site"
git tag
```

```text
v1.0
```

```bash
git show --no-patch v1.0
```

```text
tag v1.0
Tagger: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 11:57:00 2026 +0100

Première version en ligne du site

commit 1746a68d5a2a0dc079fb3bbfa00d59d4d4c16fba (HEAD -> main, tag: v1.0, origin/main)
Author: Camille Martin <camille@exemple.fr>
Date:   Mon Nov 2 11:51:00 2026 +0100

    Précise la licence dans le README
```

Les étiquettes ne sont **pas** envoyées par un simple `git push` : il faut les pousser explicitement.

```bash
git push origin v1.0
```

```text
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 182 bytes | 182.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
 * [new tag]         v1.0 -> v1.0
```

Sur GitHub, une étiquette peut servir de base à une **release** : une page qui présente la version, ses nouveautés et, éventuellement, des fichiers à télécharger.

| Commande | Effet |
|---|---|
| `git tag` | lister les étiquettes |
| `git tag -a v1.0 -m "message"` | créer une étiquette annotée sur HEAD |
| `git tag -a v0.9 <commit> -m "…"` | étiqueter un commit plus ancien |
| `git push origin v1.0` | envoyer une étiquette |
| `git push origin --tags` | envoyer toutes les étiquettes |
| `git switch --detach v1.0` | examiner le code de cette version |

> De nombreux projets numérotent leurs versions selon le principe du **versionnage sémantique** : `MAJEUR.MINEUR.CORRECTIF`. On augmente le correctif pour une correction de bug, le mineur pour une nouveauté compatible, le majeur pour un changement qui casse la compatibilité.

## À retenir

- Un **fork** est une copie d'un dépôt sous votre compte : il permet de contribuer sans droits d'écriture sur le projet d'origine.
- Par convention, `origin` désigne votre fork et `upstream` le dépôt d'origine.
- La pull request part d'une branche de votre fork vers `main` du dépôt d'origine.
- Pour mettre un fork à jour : `git fetch upstream`, `git merge upstream/main`, puis `git push origin main`.
- Une étiquette (`git tag -a v1.0 -m "…"`) nomme une version ; elle se pousse explicitement (`git push origin v1.0`).

## Exercices

### Exercice 1 — origin ou upstream ?

Nadia veut (a) envoyer sa branche `correction-faq` ; (b) récupérer les derniers commits du projet d'origine. Quelles commandes tape-t-elle ?

```solution-text
(a) git push -u origin correction-faq : on pousse sur son fork (origin), le seul où l'on peut écrire.
(b) git fetch upstream (puis git merge upstream/main sur main) : upstream est le dépôt d'origine.
```

### Exercice 2 — Une version corrective

Après la mise en ligne, Camille précise la durée de validité des tarifs. Créez le commit, puis l'étiquette annotée `v1.0.1` et poussez les deux.

```solution-bash
cd ~/site-smk
echo "<p>Tarifs valables jusqu'au 31 décembre.</p>" >> tarifs.html
git commit -am "Précise la validité des tarifs"
git tag -a v1.0.1 -m "Version corrective : validité des tarifs"
git push
git push origin v1.0.1
git tag
```

```text
[main d7050bb] Précise la validité des tarifs
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 2 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 348 bytes | 348.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
   1746a68..d7050bb  main -> main
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 188 bytes | 188.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/serveur/site-smk.git
 * [new tag]         v1.0.1 -> v1.0.1
v1.0
v1.0.1
```

### Exercice 3 — Pourquoi un fork ?

Vous voulez corriger une faute dans la documentation d'un projet libre très utilisé. Pourquoi ne pouvez-vous pas simplement cloner le dépôt, créer une branche et la pousser ?

```solution-text
Vous n'avez pas le droit d'écrire dans le dépôt du projet : le push serait refusé. Il faut forker
le dépôt (copie sous votre compte, où vous pouvez écrire), y pousser votre branche, puis ouvrir une
pull request vers le dépôt d'origine, que les responsables du projet accepteront ou non.
```
"""

M5_L3 = r"""
## Le projet

Pour terminer, vous allez mener de bout en bout un petit projet d'équipe : le **carnet de recettes** partagé de l'association fictive *Les Toques du quartier*. Deux personnes y travaillent, Camille et Lucas, avec un dépôt partagé. Vous mobiliserez toute la formation : dépôt et commits, `.gitignore`, branches, dépôt distant, pull requests, conflit et étiquette de version.

Toutes les commandes se tapent dans un terminal ; comme au module 4, un dossier par personne simule deux ordinateurs, et un dépôt nu joue le rôle de GitHub. Les sorties les plus utiles sont reproduites ; pour les autres, vérifiez vous-même avec `git status` et `git log --oneline --graph`.

## Étape 1 — Créer le dépôt (Camille)

```bash
mkdir -p ~/toques/camille ~/toques/lucas ~/toques/serveur
cd ~/toques/camille
mkdir carnet-recettes
cd carnet-recettes
git init
cat > README.md <<'EOF'
# Carnet de recettes

Les recettes de l'association Les Toques du quartier.

## Recettes
EOF
cat > .gitignore <<'EOF'
# Fichiers de l'éditeur et du système
.DS_Store
*.tmp
EOF
git add README.md .gitignore
git commit -m "Crée le carnet de recettes"
```

```text
Initialized empty Git repository in /home/camille/toques/camille/carnet-recettes/.git/
[main (root-commit) c132de2] Crée le carnet de recettes
 2 files changed, 8 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 README.md
```

Première recette, dans un dossier dédié :

```bash
mkdir recettes
cat > recettes/crepes.md <<'EOF'
# Crêpes

- 250 g de farine
- 4 œufs
- 50 cl de lait
EOF
echo "- [Crêpes](recettes/crepes.md)" >> README.md
git add recettes/crepes.md README.md
git commit -m "Ajoute la recette des crêpes"
git log --oneline
```

```text
[main a9bb7f7] Ajoute la recette des crêpes
 2 files changed, 6 insertions(+)
 create mode 100644 recettes/crepes.md
a9bb7f7 (HEAD -> main) Ajoute la recette des crêpes
c132de2 Crée le carnet de recettes
```

## Étape 2 — Publier sur le dépôt partagé

Sur GitHub, Camille créerait un dépôt **vide** `carnet-recettes` et inviterait Lucas comme collaborateur. Ici, le dépôt nu le remplace :

```bash
git init --bare ~/toques/serveur/carnet-recettes.git
git remote add origin ~/toques/serveur/carnet-recettes.git
git push -u origin main
```

```text
Initialized empty Git repository in /home/camille/toques/serveur/carnet-recettes.git/
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 2 threads
Compressing objects: 100% (8/8), done.
Writing objects: 100% (9/9), 840 bytes | 840.00 KiB/s, done.
Total 9 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/toques/serveur/carnet-recettes.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

## Étape 3 — Lucas rejoint le projet

```bash
cd ~/toques/lucas
git clone ~/toques/serveur/carnet-recettes.git
cd carnet-recettes
git config user.name "Lucas Bernard"
git config user.email "lucas@exemple.fr"
git log --oneline
```

```text
Cloning into 'carnet-recettes'...
done.
a9bb7f7 (HEAD -> main, origin/main, origin/HEAD) Ajoute la recette des crêpes
c132de2 Crée le carnet de recettes
```

## Étape 4 — Deux branches en parallèle

Chacun prend une recette, **sur sa propre branche**, et l'ajoute à la liste du README. Lucas commence la soupe :

```bash
cd ~/toques/lucas/carnet-recettes
git switch -c recette-soupe
cat > recettes/soupe.md <<'EOF'
# Soupe de légumes

- 3 carottes
- 2 poireaux
- 1 litre d'eau
EOF
echo "- [Soupe de légumes](recettes/soupe.md)" >> README.md
git add recettes/soupe.md README.md
git commit -m "Ajoute la recette de la soupe"
git push -u origin recette-soupe
```

Pendant ce temps, Camille ajoute la quiche :

```bash
cd ~/toques/camille/carnet-recettes
git switch -c recette-quiche
cat > recettes/quiche.md <<'EOF'
# Quiche aux poireaux

- 1 pâte brisée
- 3 poireaux
- 3 œufs
EOF
echo "- [Quiche aux poireaux](recettes/quiche.md)" >> README.md
git add recettes/quiche.md README.md
git commit -m "Ajoute la recette de la quiche"
git push -u origin recette-quiche
```

Tous deux ouvrent une pull request vers `main`. Vous voyez venir le problème : les deux branches ont ajouté une ligne **au même endroit** du README.

## Étape 5 — Première pull request fusionnée

Camille relit la PR de Lucas, l'approuve et la fusionne (simulation du bouton *Create a merge commit*) :

```bash
git switch main
git fetch
git merge --no-ff -m "Fusionne la pull request : recette de la soupe" origin/recette-soupe
git push
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
remote: Enumerating objects: 8, done.
remote: Counting objects: 100% (8/8), done.
remote: Compressing objects: 100% (5/5), done.
remote: Total 5 (delta 1), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (5/5), 523 bytes | 261.00 KiB/s, done.
From /home/camille/toques/serveur/carnet-recettes
 * [new branch]      recette-soupe -> origin/recette-soupe
Merge made by the 'ort' strategy.
 README.md         | 1 +
 recettes/soupe.md | 5 +++++
 2 files changed, 6 insertions(+)
 create mode 100644 recettes/soupe.md
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 235 bytes | 235.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/toques/serveur/carnet-recettes.git
   a9bb7f7..4bd032c  main -> main
```

## Étape 6 — Mettre à jour sa branche et résoudre le conflit

La PR de Camille est maintenant en conflit avec `main` (GitHub l'indiquerait sur la page de la PR). La bonne pratique : intégrer `main` dans sa branche, résoudre le conflit **chez soi**, puis pousser.

```bash
git switch recette-quiche
git merge main
```

```text
Switched to branch 'recette-quiche'
Your branch is up to date with 'origin/recette-quiche'.
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

```bash
cat README.md
```

```text
# Carnet de recettes

Les recettes de l'association Les Toques du quartier.

## Recettes
- [Crêpes](recettes/crepes.md)
<<<<<<< HEAD
- [Quiche aux poireaux](recettes/quiche.md)
=======
- [Soupe de légumes](recettes/soupe.md)
>>>>>>> main
```

Les deux lignes sont légitimes : on garde **les deux**, sans les marqueurs. Avec votre éditeur, supprimez les trois lignes de marqueurs ; la commande ci-dessous réécrit le fichier dans son état final :

```bash
cat > README.md <<'EOF'
# Carnet de recettes

Les recettes de l'association Les Toques du quartier.

## Recettes
- [Crêpes](recettes/crepes.md)
- [Soupe de légumes](recettes/soupe.md)
- [Quiche aux poireaux](recettes/quiche.md)
EOF
git add README.md
git commit --no-edit
git push
```

```text
[recette-quiche 34cd03a] Merge branch 'main' into recette-quiche
Enumerating objects: 10, done.
Counting objects: 100% (10/10), done.
Delta compression using up to 2 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (4/4), 566 bytes | 566.00 KiB/s, done.
Total 4 (delta 1), reused 0 (delta 0), pack-reused 0
To /home/camille/toques/serveur/carnet-recettes.git
   0571fcb..34cd03a  recette-quiche -> recette-quiche
```

La PR est à jour et sans conflit. Lucas l'approuve, et elle est fusionnée :

```bash
git switch main
git merge --no-ff -m "Fusionne la pull request : recette de la quiche" recette-quiche
git push
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Merge made by the 'ort' strategy.
 README.md          | 1 +
 recettes/quiche.md | 5 +++++
 2 files changed, 6 insertions(+)
 create mode 100644 recettes/quiche.md
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 238 bytes | 238.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/toques/serveur/carnet-recettes.git
   4bd032c..47a6050  main -> main
```

## Étape 7 — Nettoyer et publier la version 1.0

```bash
git branch -d recette-quiche
git push origin --delete recette-quiche recette-soupe
git tag -a v1.0 -m "Première version du carnet : trois recettes"
git push origin v1.0
```

```text
Deleted branch recette-quiche (was 34cd03a).
To /home/camille/toques/serveur/carnet-recettes.git
 - [deleted]         recette-quiche
 - [deleted]         recette-soupe
Enumerating objects: 1, done.
Counting objects: 100% (1/1), done.
Writing objects: 100% (1/1), 188 bytes | 188.00 KiB/s, done.
Total 1 (delta 0), reused 0 (delta 0), pack-reused 0
To /home/camille/toques/serveur/carnet-recettes.git
 * [new tag]         v1.0 -> v1.0
```

Lucas se met à jour et fait le ménage de son côté :

```bash
cd ~/toques/lucas/carnet-recettes
git switch main
git pull
git branch -d recette-soupe
git fetch --prune --tags
git log --oneline --graph
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
remote: Enumerating objects: 18, done.
remote: Counting objects: 100% (18/18), done.
remote: Compressing objects: 100% (12/12), done.
remote: Total 12 (delta 4), reused 0 (delta 0), pack-reused 0
Unpacking objects: 100% (12/12), 1.39 KiB | 710.00 KiB/s, done.
From /home/camille/toques/serveur/carnet-recettes
   a9bb7f7..47a6050  main       -> origin/main
 * [new tag]         v1.0       -> v1.0
Updating a9bb7f7..47a6050
Fast-forward
 README.md          | 2 ++
 recettes/quiche.md | 5 +++++
 recettes/soupe.md  | 5 +++++
 3 files changed, 12 insertions(+)
 create mode 100644 recettes/quiche.md
 create mode 100644 recettes/soupe.md
Deleted branch recette-soupe (was 64d98ea).
From /home/camille/toques/serveur/carnet-recettes
 - [deleted]         (none)     -> origin/recette-soupe
*   47a6050 (HEAD -> main, tag: v1.0, origin/main, origin/HEAD) Fusionne la pull request : recette de la quiche
|\
| *   34cd03a Merge branch 'main' into recette-quiche
| |\
| |/
|/|
* |   4bd032c Fusionne la pull request : recette de la soupe
|\ \
| * | 64d98ea Ajoute la recette de la soupe
|/ /
| * 0571fcb Ajoute la recette de la quiche
|/
* a9bb7f7 Ajoute la recette des crêpes
* c132de2 Crée le carnet de recettes
```

Lisez ce graphe de bas en haut : la création du carnet, les crêpes, puis les deux branches parallèles (soupe et quiche), la fusion de la soupe, l'intégration de `main` dans la branche quiche pour résoudre le conflit, et enfin la fusion de la quiche, étiquetée `v1.0`.

## Pour aller plus loin

Prolongez le projet, seul ou à deux, en appliquant le même flux de travail :

1. **Une issue, une branche, une PR** : ajoutez une recette de dessert sur une branche `recette-dessert`, avec un message de commit explicite, puis fusionnez-la avec `--no-ff`.
2. **Un retour en arrière propre** : une recette publiée contient une erreur de quantité ; corrigez-la avec un nouveau commit, ou annulez le commit fautif avec `git revert`, mais sans réécrire l'historique partagé.
3. **Une contribution extérieure** : simulez un fork (`git clone --bare`) pour une troisième personne, déclarez `upstream`, proposez une recette et synchronisez le fork après la fusion.
4. **Une version corrective** : publiez `v1.0.1` après une correction, et vérifiez avec `git tag` et `git log --oneline --graph --all`.

## Liste de vérification de l'équipe

| Moment | Réflexe |
|---|---|
| Avant de commencer | `git switch main`, `git pull` |
| Pour chaque changement | une branche au nom explicite |
| Pendant le travail | `git status` souvent, des commits courts aux messages clairs |
| Avant de proposer | intégrer `main` dans sa branche, résoudre les conflits, vérifier le résultat |
| Pour partager | `git push -u origin branche`, puis une pull request décrite |
| Après la fusion | supprimer la branche, `git fetch --prune`, mettre `main` à jour |
| À chaque version | une étiquette annotée, poussée explicitement |
| Toujours | jamais de secret dans un commit, jamais de `push --force` sur une branche partagée |

## À retenir

- Le flux d'équipe : `main` à jour, une branche par changement, des commits clairs, une pull request relue, une fusion, du ménage.
- Un conflit dans une PR se résout **dans sa branche** : on y intègre `main`, on corrige, on valide, on pousse.
- `git merge --no-ff` reproduit localement le bouton *Create a merge commit* de GitHub.
- Une étiquette annotée marque chaque version publiée ; elle se pousse explicitement.
- `git log --oneline --graph --all` raconte toute l'histoire du projet : relisez-le souvent.
"""

QUIZ_M5 = [
    ("single", "Qu'est-ce qu'une pull request ?", None,
     ["Une commande Git qui télécharge des commits", "Une proposition, sur la plateforme, de fusionner une branche dans une autre, avec relecture et discussion",
      "Une copie d'un dépôt sous son propre compte", "Un synonyme de git pull"], [1],
     "La pull request est une fonction de GitHub (merge request sur GitLab) : elle présente le diff d'une branche, permet de le discuter, puis de le fusionner. Malgré son nom, elle n'a rien à voir avec la commande git pull."),
    ("single", "La relectrice demande une correction dans votre pull request. Que faites-vous ?", None,
     ["Vous fermez la PR et en ouvrez une nouvelle", "Vous poussez un nouveau commit sur la même branche : la PR se met à jour",
      "Vous poussez directement sur main", "Vous supprimez la branche distante"], [1],
     "Une PR suit une branche : tout commit poussé sur cette branche apparaît automatiquement dans la PR, qui garde ainsi tout l'historique de la discussion."),
    ("single", "Quelle commande envoie la nouvelle branche page-tarifs sur origin et la relie à sa branche distante ?", None,
     ["git push", "git push origin main", "git push -u origin page-tarifs", "git pull origin page-tarifs"], [2],
     "-u relie la branche locale à origin/page-tarifs ; les git push suivants sur cette branche n'auront plus besoin d'arguments. git push seul échouerait, la branche n'ayant pas encore de branche de suivi."),
    ("single", "Quelle méthode de fusion regroupe tous les commits d'une pull request en un seul commit dans main ?", None,
     ["Create a merge commit", "Rebase and merge", "Fast-forward", "Squash and merge"], [3],
     "Squash and merge combine les changements de tous les commits de la branche en un commit unique, ce qui garde l'historique de main concis."),
    ("multiple", "Que faut-il faire après la fusion d'une pull request ?", None,
     ["Supprimer la branche locale (git branch -d)", "Supprimer la branche distante (bouton Delete branch ou git push origin --delete)",
      "Mettre à jour son main local (git pull)", "Supprimer le dépôt et le recloner"], [0, 1, 2],
     "La branche n'est plus utile : on la supprime localement et sur le serveur, puis on met main à jour pour récupérer la fusion. Recloner le dépôt est inutile."),
    ("single", "À quoi sert un fork ?", None,
     ["À fusionner deux branches", "À copier un dépôt sous son compte pour y contribuer sans droits d'écriture sur l'original",
      "À annuler un commit", "À créer une étiquette de version"], [1],
     "Le fork est une copie du dépôt sous votre compte, où vous pouvez pousser vos branches ; la contribution passe ensuite par une pull request vers le dépôt d'origine."),
    ("single", "Dans un clone de votre fork, que désigne par convention le dépôt distant upstream ?", None,
     ["Votre fork", "Le dépôt d'origine du projet", "Votre branche main", "Le dernier commit"], [1],
     "origin est votre fork (où vous écrivez) et upstream le dépôt d'origine (en lecture), dont on récupère les nouveautés pour rester à jour."),
    ("multiple", "Quelles commandes mettent à jour la branche main de votre fork avec le projet d'origine ?", None,
     ["git fetch upstream", "git merge upstream/main (sur main)", "git push origin main", "git push upstream main"], [0, 1, 2],
     "On récupère le dépôt d'origine, on intègre upstream/main dans son main, puis on pousse le résultat sur son fork. Pousser sur upstream est impossible sans droits d'écriture."),
    ("true_false", "Un simple git push envoie aussi les étiquettes (tags) créées localement.", None,
     ["Vrai", "Faux"], [1],
     "Les étiquettes se poussent explicitement : git push origin v1.0 pour une étiquette, ou git push origin --tags pour toutes."),
    ("single", "Votre pull request est en conflit avec main. Quelle est la démarche recommandée ?", None,
     ["Forcer la fusion sur GitHub", "Intégrer main dans votre branche, résoudre le conflit, valider puis pousser",
      "Supprimer le fichier en conflit", "Pousser votre branche avec --force sur main"], [1],
     "En intégrant main dans votre branche (git merge main ou origin/main), vous résolvez le conflit chez vous ; une fois la résolution poussée, la PR redevient fusionnable."),
]
