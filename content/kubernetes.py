"""Contenu de la formation « Kubernetes » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content kubernetes`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Fil rouge : les images de la formation Docker (prérequis), l'API « notes » (`smkcours-notes`, port 8080,
route /sante) et le « tableau » (`smkcours-tableau`, port 8000), déployées dans le namespace `smkcours`
d'un cluster local (kind ou minikube). Le mini-projet utilise une version 3.0 de l'API, décrite par son
contrat (variables d'environnement et routes), qui stocke ses notes dans PostgreSQL.

Vérification : aucun cluster n'était disponible pendant la rédaction. Chaque manifeste YAML a été analysé
avec yaml.safe_load_all et soumis à des contrôles de cohérence (sélecteurs, ports, références de
ConfigMap/Secret/PVC/ServiceAccount). Les sorties de kubectl sont des exemples illustratifs, annoncés comme
tels dans le texte. Les blocs ```python suivis de ```text ont été exécutés.

Markdown : ```bash pour les commandes, ```yaml pour les manifestes, ```text pour les sorties,
```solution-<langage> pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("kubernetes_m3_m5", _Path(__file__).with_name("kubernetes_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "kubernetes",
    "title": "Kubernetes",
    "subtitle": "Orchestrer des conteneurs à grande échelle.",
    "description": (
        "Apprenez à faire tourner des applications conteneurisées sur un cluster Kubernetes : décrire "
        "l'état souhaité dans des manifestes YAML, puis laisser l'orchestrateur le maintenir. Vous "
        "déploierez les images de la formation Docker avec des Pods, des Deployments et des Services, "
        "gérerez configuration, secrets et stockage persistant, fiabiliserez vos applications avec des "
        "sondes, des ressources et la mise à l'échelle automatique, puis les sécuriserez et apprendrez à "
        "les dépanner. Chaque leçon propose des exercices corrigés, chaque module un quiz noté sur 20, et "
        "un mini-projet final réunit une application web et sa base de données."
    ),
    "category": "Cloud et DevOps",
    "category_slug": "cloud-devops",
    "topic": "Kubernetes",
    "cover_label": "K8s",
    "level": "avance",
    "duration_minutes": 600,
    "objectives": [
        "Déployer pods et services",
        "Gérer configuration et secrets",
        "Mettre à l'échelle une application",
    ],
    "prerequisites": [
        "Docker",
    ],
    "status": "published",
    "is_premium": False,
    "position": 43,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir Kubernetes
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Là où Docker Compose s'arrête

Dans la formation Docker, vous avez livré l'application **notes + tableau** avec Docker Compose : deux images durcies, un réseau interne, un volume, des healthchecks et un redémarrage automatique. Pour une machine, c'est une excellente solution. Mais tôt ou tard, des questions nouvelles apparaissent :

- **La machine tombe en panne.** Compose relance les conteneurs qui s'arrêtent, mais pas la machine elle-même : tout le service disparaît.
- **La charge augmente.** Il faut répartir l'API sur plusieurs machines et diriger le trafic vers les copies disponibles.
- **Une nouvelle version sort.** Il faut remplacer les conteneurs un par un, sans couper le service, et pouvoir revenir en arrière si la version est défectueuse.
- **Plusieurs équipes partagent les serveurs.** Il faut isoler leurs applications, limiter ce que chacune consomme et contrôler qui a le droit de modifier quoi.

Répondre à la main à ces questions (scripts, connexions SSH, tableaux de suivi des machines) devient vite ingérable. C'est le rôle d'un **orchestrateur** de conteneurs.

## Ce que fait un orchestrateur

Un orchestrateur gère un **cluster**, c'est-à-dire un ensemble de machines (physiques ou virtuelles) vues comme une seule grande réserve de ressources. Vous ne dites plus « lance ce conteneur sur le serveur 3 », mais « je veux trois copies de l'API, chacune avec 128 Mio de mémoire ». L'orchestrateur :

| Besoin | Réponse de l'orchestrateur |
|---|---|
| placer les conteneurs | choisit une machine qui a assez de ressources libres |
| survivre aux pannes | recrée ailleurs les conteneurs d'une machine perdue |
| absorber la charge | ajoute ou retire des copies, à la main ou automatiquement |
| trouver les services | donne un nom DNS stable et répartit le trafic entre les copies |
| mettre à jour | remplace progressivement les anciennes versions et sait revenir en arrière |
| configurer | injecte configuration et secrets sans reconstruire les images |

**Kubernetes** (souvent abrégé **K8s** : un K, huit lettres, un s) est l'orchestrateur le plus répandu. Il est issu de l'expérience de Google en matière d'orchestration interne et a été confié en 2015 à la **CNCF** (*Cloud Native Computing Foundation*), une fondation qui héberge des projets libres. Il est aujourd'hui proposé par tous les grands fournisseurs de cloud et fonctionne aussi sur vos propres serveurs ou sur votre ordinateur.

## L'idée centrale : l'état souhaité

Avec `docker run`, vous donnez des **ordres** : « démarre », « arrête », « supprime ». Kubernetes fonctionne autrement : vous décrivez l'**état souhaité** (*desired state*) dans un fichier, et Kubernetes travaille en permanence pour que l'**état réel** lui corresponde.

Ce travail est fait par des **contrôleurs** qui exécutent une **boucle de réconciliation** :

1. observer l'état réel (combien de copies de l'API tournent ?) ;
2. le comparer à l'état souhaité (trois copies demandées) ;
3. agir pour réduire l'écart (en créer une si l'une a disparu), puis recommencer.

> Conséquence pratique : si vous supprimez à la main un conteneur géré par Kubernetes, il réapparaît quelques secondes plus tard. Ce n'est pas un bug, c'est le contrôleur qui rétablit l'état souhaité. Pour réellement arrêter une application, on modifie l'état souhaité (par exemple zéro copie), pas l'état réel.

Cette approche est dite **déclarative** : on décrit le résultat, pas les étapes. Elle a un gros avantage : les fichiers de description peuvent être versionnés avec Git, relus et rejoués à l'identique sur un autre cluster.

## Le vocabulaire de base

Vous rencontrerez ces termes dans toute la formation ; chacun sera détaillé dans sa leçon.

| Terme | Définition courte | Équivalent approximatif côté Docker |
|---|---|---|
| **Nœud** (*node*) | une machine du cluster qui exécute des conteneurs | l'hôte Docker |
| **Pod** | la plus petite unité déployable : un ou plusieurs conteneurs qui partagent réseau et volumes | un conteneur (ou un petit groupe soudé) |
| **Deployment** | décrit une application sans état et le nombre de copies voulues ; gère les mises à jour | un service Compose avec `replicas` |
| **Service** | une adresse et un nom DNS stables devant un groupe de Pods | le nom d'un service sur un réseau Compose |
| **Namespace** | un espace de noms qui isole les ressources d'un projet ou d'une équipe | un projet Compose (`name:`) |
| **Manifeste** | fichier YAML qui décrit une ressource | `compose.yaml` |

Tout ce que vous savez de Docker reste valable : Kubernetes exécute les **mêmes images**. Vos images `smkcours-notes:2.0` et `smkcours-tableau:1.0` vont tourner telles quelles dans le cluster.

## Ce que Kubernetes ne fait pas

Kubernetes est puissant, mais ce n'est pas une plateforme clés en main :

- il ne construit pas vos images (c'est le travail de Docker ou d'un pipeline d'intégration continue) ;
- il ne fournit pas de base de données managée, de messagerie ou de supervision prête à l'emploi : on les installe à côté ;
- il ajoute une complexité réelle (concepts, sécurité, mises à jour du cluster lui-même).

> Kubernetes n'est pas toujours le bon choix. Pour une petite application sur un seul serveur, Docker Compose suffit souvent. Kubernetes devient intéressant quand plusieurs machines, la haute disponibilité, des déploiements fréquents ou plusieurs équipes entrent en jeu.

## Conventions de cette formation

- **Version visée.** Les manifestes n'utilisent que des API stables (`v1`, `apps/v1`, `batch/v1`, `networking.k8s.io/v1`, `autoscaling/v2`, `policy/v1`, `rbac.authorization.k8s.io/v1`), disponibles depuis Kubernetes 1.27 et toujours présentes dans les versions suivantes. Un cluster récent convient donc.
- **Sorties de commandes.** Les sorties de `kubectl` présentées sont des **exemples illustratifs**, cohérents avec les manifestes : les noms générés (suffixes aléatoires des Pods), les adresses IP, les âges et l'ordre des lignes varient d'un cluster à l'autre.
- **Fil rouge.** Les ressources sont créées dans le namespace `smkcours` et portent les noms `notes`, `tableau`, `postgres`… pour être faciles à retrouver et à supprimer.

## À retenir

- Un **orchestrateur** gère un cluster de machines : placement, redémarrage après panne, mise à l'échelle, découverte de services et mises à jour.
- Kubernetes est **déclaratif** : vous décrivez l'état souhaité, des **contrôleurs** le rétablissent en boucle.
- Le **Pod** est la plus petite unité déployable ; le **Deployment** gère des copies de Pods ; le **Service** leur donne une adresse stable.
- Kubernetes exécute les mêmes images que Docker, mais ne remplace ni la construction d'images ni les services annexes.
- Compose suffit souvent sur une seule machine ; Kubernetes se justifie avec plusieurs machines, la haute disponibilité ou plusieurs équipes.

## Exercices

### Exercice 1 — Impératif ou déclaratif ?

Classez chaque phrase : (a) « Démarre un conteneur de l'API sur le serveur 2. » (b) « Il doit toujours y avoir trois copies de l'API. » (c) « Arrête le conteneur abc123. » (d) « L'API doit disposer de 128 Mio de mémoire et répondre sur le port 8080. »

```solution-text
(a) Impératif : un ordre ponctuel, avec en plus le choix de la machine.
(b) Déclaratif : un état souhaité que le système doit maintenir dans le temps.
(c) Impératif : une action sur un objet précis.
(d) Déclaratif : une description de l'état voulu, sans dire comment l'obtenir.
Kubernetes s'utilise surtout de façon déclarative : (b) et (d) sont exactement ce qu'on écrit dans un manifeste.
```

### Exercice 2 — La boucle de réconciliation

Un Deployment demande 3 copies de l'API. Un nœud tombe en panne et emporte une copie. Décrivez ce que fait le contrôleur, étape par étape.

```solution-text
1. Observer : il constate que seules 2 copies sont en fonctionnement.
2. Comparer : l'état souhaité en demande 3, il manque donc 1 copie.
3. Agir : il crée un nouveau Pod, que le planificateur (scheduler) place sur un nœud disponible.
4. Recommencer : à l'observation suivante, 3 copies tournent, l'écart est nul, il n'y a rien à faire.
Personne n'a eu besoin d'intervenir : c'est l'intérêt de l'état souhaité.
```

### Exercice 3 — Compose ou Kubernetes ?

Pour chaque situation, indiquez l'outil le plus adapté et pourquoi : (a) un blog personnel sur un petit serveur ; (b) une boutique en ligne qui doit rester disponible même si une machine tombe ; (c) l'environnement de développement d'un développeur sur son portable.

```solution-text
(a) Docker Compose : une seule machine, peu d'enjeux de disponibilité ; Kubernetes ajouterait surtout de la complexité.
(b) Kubernetes : plusieurs machines, redémarrage automatique ailleurs en cas de panne, mises à jour progressives sans coupure.
(c) Docker Compose dans la plupart des cas. Un cluster local (kind, minikube) est utile si l'on veut tester les manifestes Kubernetes eux-mêmes avant de les déployer.
```
"""

M1_L2 = r"""
## Vue d'ensemble d'un cluster

Un cluster Kubernetes se compose de deux parties :

- le **plan de contrôle** (*control plane*) : le « cerveau » qui stocke l'état souhaité, prend les décisions et surveille le cluster ;
- les **nœuds de travail** (*worker nodes*) : les machines qui exécutent réellement vos conteneurs.

```text
                    Plan de contrôle
  ┌───────────────────────────────────────────────┐
  │  kube-apiserver  ◄──►  etcd                   │
  │       ▲                                       │
  │       ├── kube-scheduler                      │
  │       └── kube-controller-manager             │
  └───────┼───────────────────────────────────────┘
          │  (tout passe par l'API)
  ┌───────┴──────────────┐   ┌──────────────────────┐
  │ Nœud 1               │   │ Nœud 2               │
  │  kubelet             │   │  kubelet             │
  │  runtime (containerd)│   │  runtime (containerd)│
  │  kube-proxy          │   │  kube-proxy          │
  │  [Pod] [Pod]         │   │  [Pod]               │
  └──────────────────────┘   └──────────────────────┘
```

Dans un cluster de production, le plan de contrôle est généralement **répliqué** sur plusieurs machines (souvent trois) pour survivre à la perte de l'une d'elles. Sur un cluster local, tout peut tenir sur une seule machine.

## Le plan de contrôle

### kube-apiserver : la porte d'entrée

Le **serveur d'API** expose l'API REST de Kubernetes. C'est le **seul** composant qui parle directement à la base de données du cluster ; tous les autres (vous avec `kubectl`, le planificateur, les contrôleurs, les kubelets) passent par lui. À chaque requête, il :

1. **authentifie** l'appelant (qui êtes-vous ?) ;
2. vérifie ses **autorisations** (avez-vous le droit ? c'est le rôle de RBAC, vu au module 5) ;
3. applique les **contrôles d'admission** (la ressource respecte-t-elle les règles du cluster ?) ;
4. **valide** et enregistre l'objet.

### etcd : la mémoire du cluster

**etcd** est une base clé-valeur distribuée qui contient **tout l'état** du cluster : chaque Deployment, Service, Secret… Elle utilise un algorithme de consensus (Raft) : avec trois membres, le cluster tolère la perte d'un membre ; avec cinq, de deux.

> etcd est le composant le plus précieux : le perdre, c'est perdre la description de tout le cluster. Il doit être sauvegardé régulièrement et son accès strictement limité, car il contient aussi les Secrets (module 3).

### kube-scheduler : le placement

Le **planificateur** surveille les Pods qui n'ont pas encore de nœud et choisit pour chacun le nœud le plus adapté. Il procède en deux temps :

- **filtrage** : élimine les nœuds qui ne conviennent pas (pas assez de mémoire ou de processeur libres par rapport aux demandes du Pod, contraintes de placement non respectées…) ;
- **notation** : classe les nœuds restants (équilibrage de la charge, préférences…) et retient le meilleur.

Le planificateur ne démarre rien lui-même : il se contente d'**écrire** dans l'objet Pod le nom du nœud choisi.

### kube-controller-manager : les boucles de réconciliation

Ce processus regroupe de nombreux **contrôleurs**, chacun responsable d'un type d'objet : le contrôleur de Deployments, celui des ReplicaSets, celui des nœuds (qui détecte les nœuds qui ne répondent plus), celui des Jobs… Chacun applique la boucle « observer, comparer, agir » vue à la leçon précédente.

Sur un cloud, un composant supplémentaire, le **cloud-controller-manager**, fait le lien avec le fournisseur : créer un répartiteur de charge, attacher un disque, détecter la suppression d'une machine virtuelle.

## Les nœuds

### kubelet : l'agent du nœud

Le **kubelet** tourne sur chaque nœud. Il demande au serveur d'API quels Pods lui sont attribués, les fait démarrer, exécute leurs **sondes** de santé (module 4) et remonte leur état. C'est lui qui redémarre un conteneur qui s'est arrêté.

### Le runtime de conteneurs

Le kubelet ne lance pas les conteneurs lui-même : il délègue à un **runtime** compatible avec l'interface **CRI** (*Container Runtime Interface*), le plus souvent **containerd** ou **CRI-O**. Docker Engine n'est plus utilisé directement comme runtime par Kubernetes, mais cela ne change rien pour vous : les images construites avec Docker respectent le format standard **OCI** et fonctionnent avec tous ces runtimes.

### kube-proxy et le réseau

**kube-proxy** programme sur chaque nœud les règles réseau qui permettent de joindre un **Service** : quand un Pod contacte l'adresse d'un Service, le trafic est redirigé vers l'un des Pods qui se trouvent derrière. Certains plugins réseau remplacent kube-proxy par leur propre mécanisme.

Le réseau des Pods lui-même est fourni par un **plugin réseau** conforme à l'interface **CNI** (*Container Network Interface*), par exemple Calico, Cilium ou Flannel. Kubernetes impose un modèle simple : **chaque Pod reçoit sa propre adresse IP**, et tous les Pods peuvent se joindre directement, quel que soit leur nœud, sans traduction d'adresses.

### Les composants complémentaires

Un cluster utilisable comprend aussi des **modules complémentaires** (*add-ons*) qui tournent eux-mêmes sous forme de Pods, notamment **CoreDNS**, le serveur DNS interne qui permet d'appeler un Service par son nom.

## Ce qui se passe quand vous déployez

Suivons la création d'un Deployment de trois copies de l'API, du clavier au conteneur :

| Étape | Composant | Action |
|---|---|---|
| 1 | `kubectl` | envoie le manifeste au serveur d'API |
| 2 | kube-apiserver | authentifie, autorise, valide, enregistre le Deployment dans etcd |
| 3 | contrôleur de Deployments | voit le nouveau Deployment et crée un ReplicaSet |
| 4 | contrôleur de ReplicaSets | voit qu'il faut 3 Pods et crée 3 objets Pod (sans nœud) |
| 5 | kube-scheduler | attribue un nœud à chaque Pod |
| 6 | kubelet de chaque nœud concerné | voit le Pod qui lui est attribué, demande au runtime de télécharger l'image et de démarrer le conteneur |
| 7 | kubelet | remonte l'état (`Running`, prêt ou non) au serveur d'API |

Remarquez qu'aucun composant n'appelle directement un autre : chacun **surveille** le serveur d'API (mécanisme de *watch*) et réagit aux changements. Cette architecture rend le système robuste : si le planificateur redémarre, il reprend simplement les Pods encore sans nœud.

> Si le plan de contrôle devient indisponible, les conteneurs déjà démarrés **continuent de tourner** sur les nœuds. En revanche, plus rien ne change : pas de nouveau déploiement, pas de remplacement des Pods d'un nœud qui tombe.

## À retenir

- Le **plan de contrôle** décide ; les **nœuds** exécutent.
- **kube-apiserver** est l'unique point d'entrée ; il authentifie, autorise, valide et enregistre dans **etcd**.
- **etcd** contient tout l'état du cluster : à sauvegarder et à protéger.
- **kube-scheduler** choisit un nœud pour chaque Pod ; **kube-controller-manager** fait tourner les boucles de réconciliation.
- Sur chaque nœud, le **kubelet** pilote le **runtime** (containerd, CRI-O) ; **kube-proxy** et le plugin **CNI** assurent le réseau.

## Exercices

### Exercice 1 — Qui fait quoi ?

Associez chaque action au composant responsable : (a) choisir le nœud d'un nouveau Pod ; (b) redémarrer un conteneur arrêté sur un nœud ; (c) conserver la liste de tous les Deployments ; (d) vérifier que vous avez le droit de supprimer un Service ; (e) recréer un Pod manquant d'un ReplicaSet.

```solution-text
(a) kube-scheduler.
(b) kubelet du nœud (qui s'appuie sur le runtime).
(c) etcd (on y accède toujours par le kube-apiserver).
(d) kube-apiserver, lors de l'étape d'autorisation (RBAC).
(e) le contrôleur de ReplicaSets, dans kube-controller-manager.
```

### Exercice 2 — Panne du plan de contrôle

Le plan de contrôle d'un cluster est indisponible pendant dix minutes. (1) L'API notes déjà déployée continue-t-elle de répondre ? (2) Pouvez-vous déployer une nouvelle version ? (3) Un nœud tombe pendant ces dix minutes : ses Pods sont-ils recréés ailleurs ?

```solution-text
(1) Oui : les conteneurs tournent sur les nœuds, gérés localement par le kubelet ; le trafic entre Pods continue.
(2) Non : kubectl parle au kube-apiserver, qui est indisponible.
(3) Non : il faut le contrôleur des nœuds pour détecter la panne, puis les contrôleurs et le planificateur pour recréer et placer les Pods. Ils reprendront le travail au retour du plan de contrôle.
C'est pourquoi le plan de contrôle est répliqué en production.
```

### Exercice 3 — Pourquoi trois membres etcd ?

Pourquoi un cluster etcd compte-t-il habituellement 3 ou 5 membres plutôt que 2 ou 4 ?

```solution-text
etcd a besoin d'une majorité (quorum) pour accepter une écriture.
- 3 membres : majorité = 2, on tolère 1 panne.
- 4 membres : majorité = 3, on tolère toujours 1 seule panne, avec une machine de plus.
- 5 membres : majorité = 3, on tolère 2 pannes.
Un nombre pair n'apporte donc pas de tolérance supplémentaire ; avec 2 membres, la perte d'un seul bloque les écritures.
```
"""

M1_L3 = r"""
## Un cluster sur votre machine

Pour apprendre, un cluster local suffit. Deux outils sont très répandus :

| Outil | Principe | Points forts |
|---|---|---|
| **kind** (*Kubernetes in Docker*) | chaque nœud est un conteneur Docker | léger, plusieurs nœuds faciles, apprécié en intégration continue |
| **minikube** | un nœud dans une machine virtuelle ou un conteneur | nombreux modules complémentaires activables (`minikube addons`) |

Il en existe d'autres (k3d, ou le cluster intégré à Docker Desktop). Ce sont des environnements d'**apprentissage et de test**, pas de production.

Avec kind, un fichier de configuration décrit les nœuds ; créons un cluster d'un plan de contrôle et de deux nœuds de travail :

```yaml
# kind-smkcours.yaml : configuration de kind (ce n'est pas un manifeste Kubernetes)
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
  - role: control-plane
  - role: worker
  - role: worker
```

```bash
kind create cluster --name smkcours --config kind-smkcours.yaml
kind load docker-image smkcours-notes:2.0 smkcours-tableau:1.0 --name smkcours
```

La seconde commande copie vos images locales (formation Docker) dans les nœuds : un cluster kind ne voit pas les images de votre Docker. Avec minikube, l'équivalent est `minikube start` puis `minikube image load smkcours-notes:2.0`.

## kubectl et le fichier kubeconfig

**kubectl** est l'outil en ligne de commande qui parle au serveur d'API. Il lit l'adresse du cluster et vos identifiants dans un fichier **kubeconfig** (par défaut `~/.kube/config`), que kind et minikube remplissent pour vous. Ce fichier peut décrire plusieurs clusters ; un **contexte** associe un cluster, un utilisateur et un namespace par défaut.

```bash
kubectl config get-contexts
kubectl config use-context kind-smkcours
kubectl get nodes
```

Exemple de sortie (illustratif ; âges et versions varient) :

```text
NAME                     STATUS   ROLES           AGE   VERSION
smkcours-control-plane   Ready    control-plane   2m    v1.xx.x
smkcours-worker          Ready    <none>          2m    v1.xx.x
smkcours-worker2         Ready    <none>          2m    v1.xx.x
```

> Le fichier kubeconfig donne accès au cluster : protégez-le comme un mot de passe, et vérifiez **toujours** le contexte courant avant une commande destructrice. Se tromper de contexte, c'est agir sur la production au lieu du cluster de test.

## Les commandes essentielles

| Commande | Rôle |
|---|---|
| `kubectl get <type>` | lister des ressources (`pods`, `deployments`, `services`…) |
| `kubectl describe <type> <nom>` | détail lisible d'une ressource, avec ses **événements** |
| `kubectl apply -f <fichier>` | créer ou mettre à jour à partir d'un manifeste |
| `kubectl delete -f <fichier>` | supprimer ce que décrit le manifeste |
| `kubectl logs <pod>` | journal d'un conteneur |
| `kubectl exec <pod> -- <commande>` | exécuter une commande dans un conteneur |
| `kubectl explain <type>.<champ>` | documentation d'un champ, directement depuis le cluster |

Les types ont des abréviations : `po` (pods), `deploy`, `svc`, `ns`, `cm` (configmaps)… L'option `-o wide` ajoute des colonnes, `-o yaml` affiche l'objet complet, `-w` (*watch*) suit les changements en direct.

## Les namespaces

Un **namespace** est un espace de noms qui regroupe des ressources : deux ressources peuvent porter le même nom dans deux namespaces différents. Un cluster neuf en contient déjà quelques-uns : `default` (utilisé quand on ne précise rien), `kube-system` (composants du cluster), `kube-public` et `kube-node-lease`.

Créons le namespace de la formation et faisons-en le namespace par défaut du contexte :

```bash
kubectl create namespace smkcours
kubectl config set-context --current --namespace=smkcours
```

Sans cette seconde commande, il faudrait ajouter `-n smkcours` à chaque commande. L'option `-A` (`--all-namespaces`) liste les ressources de tous les namespaces. Le module 5 revient sur les namespaces comme frontière de sécurité et de quotas.

## Anatomie d'un manifeste

Un **manifeste** est un fichier YAML qui décrit un objet. Tous suivent la même structure :

```yaml
apiVersion: v1          # groupe et version de l'API qui définit ce type
kind: Pod               # le type d'objet
metadata:               # identité : nom, namespace, labels, annotations
  name: notes
  namespace: smkcours
  labels:
    app: notes
spec:                   # l'état souhaité : son contenu dépend du type
  containers:
    - name: notes
      image: smkcours-notes:2.0
      ports:
        - containerPort: 8080
```

| Champ | Contenu |
|---|---|
| `apiVersion` | `v1` pour les types de base (Pod, Service, ConfigMap…), `apps/v1` pour Deployment, `batch/v1` pour Job… |
| `kind` | le type, avec sa majuscule (`Pod`, `Deployment`) |
| `metadata` | `name` obligatoire ; `namespace`, `labels`, `annotations` facultatifs |
| `spec` | ce que **vous** voulez |
| `status` | ce que **Kubernetes** constate ; vous ne l'écrivez jamais, il est rempli par le cluster |

Un même fichier peut contenir plusieurs objets séparés par une ligne `---`. Rappels YAML, déjà vus avec Compose : l'indentation se fait avec des **espaces** (jamais de tabulations), un tiret introduit un élément de liste, et certaines valeurs doivent être mises entre guillemets (`"true"`, `"8080"`) quand on veut une chaîne et non un booléen ou un nombre.

## Impératif ou déclaratif avec kubectl

Kubectl permet les deux styles :

```bash
# Impératif : rapide pour un essai, mais rien n'est gardé
kubectl run essai --image=smkcours-notes:2.0
# Générer un manifeste sans rien créer, pour partir d'une base correcte
kubectl create deployment notes --image=smkcours-notes:2.0 --dry-run=client -o yaml > notes.yaml
# Déclaratif : le manifeste est la source de vérité, versionnée avec Git
kubectl apply -f notes.yaml
kubectl diff -f notes.yaml     # voir ce que changerait un nouvel apply
```

`kubectl apply` est **idempotent** : relancé sur un manifeste inchangé, il ne modifie rien (il répond `unchanged`). Il crée ce qui n'existe pas et met à jour le reste (`configured`). `kubectl diff` montre l'écart entre le fichier et le cluster avant de l'appliquer.

## Valider un manifeste avant de l'envoyer

Le serveur d'API refuse un manifeste invalide, mais il est plus confortable de détecter les erreurs avant, par exemple dans un pipeline. Il existe des outils dédiés (`kubectl apply --dry-run=server`, qui fait valider par le cluster sans rien enregistrer, ou des validateurs hors ligne comme kubeconform). Un script Python suffit déjà à repérer les fautes les plus fréquentes, comme un sélecteur qui ne correspond pas aux labels des Pods :

```python
import yaml

manifeste = '''
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notes
spec:
  replicas: 2
  selector:
    matchLabels:
      app: notes
  template:
    metadata:
      labels:
        app: note
    spec:
      containers:
        - name: notes
          image: smkcours-notes:2.0
'''

for objet in yaml.safe_load_all(manifeste):
    print(objet["kind"], objet["metadata"]["name"])
    attendus = objet["spec"]["selector"]["matchLabels"]
    reels = objet["spec"]["template"]["metadata"]["labels"]
    for cle, valeur in attendus.items():
        if reels.get(cle) != valeur:
            print(f"  erreur : le sélecteur veut {cle}={valeur}, le template porte {cle}={reels.get(cle)}")
```

```text
Deployment notes
  erreur : le sélecteur veut app=notes, le template porte app=note
```

Une simple faute de frappe (`note` au lieu de `notes`) : le serveur d'API refuserait ce Deployment, car son sélecteur doit correspondre aux labels de son modèle de Pod. Vous comprendrez ces notions à la leçon sur les labels.

## À retenir

- **kind** et **minikube** créent un cluster local d'apprentissage ; pensez à y charger vos images locales.
- **kubectl** lit le fichier **kubeconfig** ; vérifiez le **contexte** avant toute action.
- Un **namespace** regroupe et isole des ressources ; `-n` le précise, `-A` les parcourt tous.
- Un manifeste contient `apiVersion`, `kind`, `metadata` et `spec` ; `status` est rempli par le cluster.
- `kubectl apply -f` est idempotent ; `--dry-run=client -o yaml` génère un squelette, `kubectl diff` prévisualise.

## Exercices

### Exercice 1 — Corriger un manifeste

Trouvez les trois erreurs de ce manifeste :

```yaml
apiVersion: apps/v1
kind: pod
metadata:
  labels:
    app: tableau
spec:
  containers:
    - name: tableau
      image: smkcours-tableau:1.0
```

```solution-yaml
# 1. Le type Pod appartient au groupe de base : apiVersion: v1 (apps/v1 sert aux Deployments, ReplicaSets…).
# 2. kind s'écrit avec une majuscule : Pod.
# 3. metadata.name est obligatoire.
# En bonus : préciser le namespace et documenter le port de l'application (8000).
apiVersion: v1
kind: Pod
metadata:
  name: tableau
  namespace: smkcours
  labels:
    app: tableau
spec:
  containers:
    - name: tableau
      image: smkcours-tableau:1.0
      ports:
        - containerPort: 8000
```

### Exercice 2 — Choisir la commande

Quelle commande utilisez-vous pour : (a) voir pourquoi un Pod ne démarre pas ; (b) connaître les champs disponibles sous `spec.containers` ; (c) savoir ce que changerait l'application d'un manifeste modifié ; (d) lister les Pods de tous les namespaces ?

```solution-bash
kubectl describe pod <nom>          # (a) les événements en bas de la sortie donnent la cause
kubectl explain pod.spec.containers # (b)
kubectl diff -f manifeste.yaml      # (c)
kubectl get pods -A                 # (d)
```

### Exercice 3 — Le bon contexte

Vous avez deux contextes, `kind-smkcours` et `production`. Écrivez les commandes qui affichent le contexte courant, basculent sur `kind-smkcours`, puis fixent `smkcours` comme namespace par défaut.

```solution-bash
kubectl config current-context
kubectl config use-context kind-smkcours
kubectl config set-context --current --namespace=smkcours
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Exécuter des applications
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Le Pod, unité de base

Kubernetes ne manipule jamais un conteneur isolé : il manipule des **Pods**. Un Pod regroupe un ou plusieurs conteneurs qui :

- sont toujours placés **sur le même nœud** ;
- partagent la **même adresse IP** et les mêmes ports (ils se joignent par `localhost`) ;
- peuvent partager des **volumes**.

Dans l'immense majorité des cas, un Pod contient **un seul conteneur applicatif**. On n'ajoute un second conteneur que s'il est intimement lié au premier (voir plus bas).

## Votre premier Pod

Reprenons l'API notes de la formation Docker. Créez `pod-notes.yaml` :

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: notes
  namespace: smkcours
  labels:
    app: notes
spec:
  containers:
    - name: notes
      image: smkcours-notes:2.0
      ports:
        - name: http
          containerPort: 8080
      env:
        - name: MESSAGE
          value: "Bonjour depuis Kubernetes"
        - name: APP_VERSION
          value: "2.0"
```

Comparez avec `docker run -e MESSAGE=… smkcours-notes:2.0` : on retrouve l'image, les variables d'environnement et le port. `containerPort` **documente** le port sur lequel l'application écoute, comme `EXPOSE` ; le nommer (`http`) permettra d'y faire référence plus tard.

```bash
kubectl apply -f pod-notes.yaml
kubectl get pods -o wide
```

Exemple de sortie (illustratif) :

```text
pod/notes created
NAME    READY   STATUS    RESTARTS   AGE   IP           NODE              NOMINATED NODE   READINESS GATES
notes   1/1     Running   0          8s    10.244.1.5   smkcours-worker   <none>           <none>
```

`READY 1/1` signifie qu'un conteneur sur un est prêt. Le Pod a reçu sa propre adresse IP, interne au cluster, et le planificateur l'a placé sur `smkcours-worker`.

> Avec kind, si l'image n'a pas été chargée par `kind load docker-image`, le Pod reste en `ErrImagePull` puis `ImagePullBackOff` : le nœud cherche l'image sur un registre public où elle n'existe pas. Le module 5 détaille ce diagnostic.

## Observer et interagir

```bash
kubectl logs notes
kubectl exec notes -- /notes -get http://127.0.0.1:8080/sante
kubectl port-forward pod/notes 8080:8080
```

Exemple de sortie des deux premières commandes (illustratif, d'après le code de l'API) :

```text
API notes 2.0 à l'écoute sur le port 8080
ok
```

- `kubectl logs` affiche la sortie standard du conteneur, comme `docker logs` ; `-f` suit le journal en direct.
- `kubectl exec` lance une commande dans le conteneur. L'image 2.0 est construite `FROM scratch` : elle ne contient **ni shell ni curl**, d'où l'utilisation du petit client `/notes -get` intégré à l'API. `kubectl exec -it notes -- sh` échouerait.
- `kubectl port-forward` relie temporairement un port de votre machine au Pod : pendant qu'il tourne, `curl http://localhost:8080/` répond `Bonjour depuis Kubernetes` dans un autre terminal. C'est un outil de **mise au point**, pas une façon d'exposer un service (ce sera le rôle des Services, module 3).

## Le cycle de vie d'un Pod

La colonne `STATUS` reflète la **phase** du Pod et, parfois, une raison plus précise :

| Phase | Signification |
|---|---|
| `Pending` | accepté par le cluster mais pas encore démarré : en attente d'un nœud ou du téléchargement de l'image |
| `Running` | placé sur un nœud, au moins un conteneur tourne |
| `Succeeded` | tous les conteneurs se sont terminés avec succès (cas des tâches) |
| `Failed` | tous les conteneurs sont terminés et au moins un a échoué |
| `Unknown` | l'état ne peut pas être obtenu, en général parce que le nœud ne répond plus |

Le champ `restartPolicy` du Pod (`Always` par défaut, `OnFailure` ou `Never`) indique au kubelet s'il doit redémarrer un conteneur terminé. Un conteneur qui plante en boucle est redémarré avec un délai croissant : c'est l'état `CrashLoopBackOff`, que vous apprendrez à diagnostiquer au module 5.

## Les Pods sont éphémères

Un Pod n'est **jamais réparé** ni déplacé : si son nœud tombe ou s'il est supprimé, il disparaît. Faites l'essai :

```bash
kubectl delete pod notes
kubectl get pods
```

Le Pod a disparu, et rien ne le recrée : personne ne le surveille. C'est pourquoi on ne crée presque jamais de Pod directement en production. On utilise un **contrôleur** (ReplicaSet, Deployment, StatefulSet, Job…) qui crée les Pods à partir d'un **modèle** (*template*) et les remplace quand ils disparaissent : c'est l'objet des deux leçons suivantes.

Conséquences importantes :

- l'**adresse IP** d'un Pod change à chaque recréation : ne la notez jamais dans une configuration ;
- les **fichiers** écrits dans le conteneur sont perdus avec lui. L'API notes enregistre ses notes dans `/data/notes.txt` : sans volume persistant (module 4), elles disparaissent avec le Pod.

## Plusieurs conteneurs dans un Pod

Un Pod peut contenir plusieurs conteneurs quand ils forment un tout indissociable :

- un **conteneur d'initialisation** (*init container*) s'exécute **avant** les conteneurs principaux et doit se terminer avec succès (préparer un fichier, attendre une dépendance…) ;
- un **conteneur auxiliaire** (*sidecar*) tourne **à côté** du conteneur principal (proxy, collecte de journaux…).

Exemple : un conteneur d'initialisation prépare un fichier de bienvenue dans un volume partagé `emptyDir` (un dossier vide créé avec le Pod et supprimé avec lui) :

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: notes-init
  namespace: smkcours
  labels:
    app: notes-init
spec:
  initContainers:
    - name: preparer
      image: busybox:1.36
      command: ["sh", "-c", "echo 'Note de bienvenue' > /data/notes.txt"]
      volumeMounts:
        - name: donnees
          mountPath: /data
  containers:
    - name: notes
      image: smkcours-notes:2.0
      ports:
        - containerPort: 8080
      volumeMounts:
        - name: donnees
          mountPath: /data
  volumes:
    - name: donnees
      emptyDir: {}
```

L'image `busybox` fournit un shell minimal ; elle doit être téléchargeable depuis un registre public (ou chargée dans kind). Le conteneur principal ne démarre qu'une fois `preparer` terminé ; `GET /notes` renvoie alors `Note de bienvenue`.

> Un piège : le conteneur `preparer` tourne en root et crée le fichier avec ce propriétaire ; l'API, qui tourne avec l'utilisateur 65534, pourra le lire mais pas y ajouter de notes. Le module 4 montre comment régler la propriété des volumes avec `fsGroup`.

## À retenir

- Un **Pod** regroupe un ou plusieurs conteneurs qui partagent nœud, adresse IP et volumes ; le plus souvent un seul.
- `kubectl logs`, `kubectl exec` et `kubectl port-forward` servent à observer et mettre au point.
- Les phases : `Pending`, `Running`, `Succeeded`, `Failed`, `Unknown`.
- Un Pod est **éphémère** : il n'est ni réparé ni recréé seul ; son IP et ses fichiers disparaissent avec lui.
- Conteneurs d'**initialisation** (avant) et **auxiliaires** (à côté) complètent le conteneur principal.

## Exercices

### Exercice 1 — Le Pod du tableau

Écrivez le manifeste d'un Pod `tableau` (namespace `smkcours`, label `app: tableau`) qui exécute `smkcours-tableau:1.0` sur le port nommé `http` 8000, avec la variable `TITRE` valant `Tableau de la promo`.

```solution-yaml
apiVersion: v1
kind: Pod
metadata:
  name: tableau
  namespace: smkcours
  labels:
    app: tableau
spec:
  containers:
    - name: tableau
      image: smkcours-tableau:1.0
      ports:
        - name: http
          containerPort: 8000
      env:
        - name: TITRE
          value: "Tableau de la promo"
```

### Exercice 2 — Interpréter un état

Un collègue voit `notes 0/1 Pending 0 3m`. Citez deux causes possibles et la commande qui permet de trancher.

```solution-text
Causes possibles :
- aucun nœud n'a assez de ressources libres pour ce Pod (le planificateur ne trouve pas de place) ;
- l'image est en cours de téléchargement, ou une contrainte de placement n'est satisfaite par aucun nœud.
Commande : kubectl describe pod notes. La section Events en bas de la sortie indique la raison
(par exemple FailedScheduling avec le détail des nœuds écartés).
```

### Exercice 3 — Pourquoi pas de shell ?

`kubectl exec -it notes -- sh` échoue. Expliquez pourquoi et donnez deux façons de vérifier malgré tout que l'API répond.

```solution-text
L'image smkcours-notes:2.0 est construite FROM scratch : elle ne contient que l'exécutable /notes, sans shell.
1. Utiliser le client intégré : kubectl exec notes -- /notes -get http://127.0.0.1:8080/sante
2. Ouvrir un tunnel : kubectl port-forward pod/notes 8080:8080, puis curl http://localhost:8080/sante
   depuis un autre terminal.
(Le module 5 présente aussi kubectl debug, qui ajoute un conteneur d'outillage temporaire au Pod.)
```
"""

M2_L2 = r"""
## Les labels : étiqueter les objets

Un **label** est une paire clé-valeur attachée à un objet, dans `metadata.labels`. Kubernetes ne lui donne aucun sens par lui-même : c'est **vous** qui choisissez les clés et les valeurs, pour pouvoir ensuite **sélectionner** des groupes d'objets.

```yaml
metadata:
  name: notes-7d9c
  labels:
    app: notes
    tier: backend
    environment: recette
```

Kubernetes recommande un jeu de labels communs préfixés par `app.kubernetes.io/` (`app.kubernetes.io/name`, `app.kubernetes.io/version`, `app.kubernetes.io/component`, `app.kubernetes.io/part-of`, `app.kubernetes.io/managed-by`). Les outils de l'écosystème les reconnaissent. Dans cette formation, pour garder les manifestes lisibles, nous utiliserons surtout la clé courte `app`.

Quelques règles de syntaxe : une clé peut avoir un préfixe de type nom de domaine suivi d'une barre oblique (`app.kubernetes.io/name`), puis un nom court ; les valeurs sont des chaînes courtes, sans espaces. Mettez entre guillemets les valeurs qui ressemblent à des nombres ou des booléens (`version: "2"`).

## Les sélecteurs

Un **sélecteur de labels** désigne tous les objets dont les labels correspondent. Deux formes existent :

| Forme | Exemple en ligne de commande | Sens |
|---|---|---|
| égalité | `-l app=notes` | label `app` égal à `notes` |
| différence | `-l environment!=production` | label absent ou différent |
| ensemble | `-l 'tier in (backend, cache)'` | valeur parmi une liste |
| exclusion | `-l 'tier notin (frontend)'` | valeur hors de la liste |
| existence | `-l tier` / `-l '!tier'` | label présent / absent |

Plusieurs conditions séparées par une virgule doivent **toutes** être vraies : `-l app=notes,tier=backend`.

```bash
kubectl get pods -l app=notes
kubectl get pods -L app,tier          # affiche ces labels en colonnes
kubectl label pod notes tier=backend  # ajoute un label à un objet existant
```

Dans les manifestes, les sélecteurs s'écrivent avec `matchLabels` (égalités) et, si besoin, `matchExpressions` (opérateurs `In`, `NotIn`, `Exists`, `DoesNotExist`) :

```yaml
selector:
  matchLabels:
    app: notes
  matchExpressions:
    - key: environment
      operator: In
      values: ["recette", "production"]
```

Les labels et les sélecteurs sont le **ciment** de Kubernetes : un ReplicaSet retrouve « ses » Pods par sélecteur, un Service choisit les Pods vers lesquels envoyer le trafic par sélecteur, une NetworkPolicy désigne les Pods qu'elle protège par sélecteur.

## Les annotations

Les **annotations** (`metadata.annotations`) sont aussi des paires clé-valeur, mais elles ne servent **pas** à sélectionner. Elles portent des informations destinées aux humains ou aux outils : description, contact de l'équipe, lien vers le dépôt, paramètres d'un contrôleur d'Ingress… Leurs valeurs peuvent être longues.

```yaml
metadata:
  annotations:
    smkcours.exemple.fr/equipe: "plateforme@exemple.fr"
    smkcours.exemple.fr/depot: "https://git.exemple.fr/smkcours/notes"
```

Règle simple : si vous devez **filtrer** sur une information, c'est un label ; sinon, c'est une annotation.

## Le ReplicaSet : maintenir N copies

Un **ReplicaSet** garantit qu'un nombre donné de Pods identiques tourne à tout moment. Il contient trois éléments essentiels :

- `replicas` : le nombre de copies voulues ;
- `selector` : comment reconnaître ses Pods ;
- `template` : le modèle de Pod à créer quand il en manque (un Pod sans `apiVersion` ni `kind`).

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: notes
  namespace: smkcours
spec:
  replicas: 3
  selector:
    matchLabels:
      app: notes
  template:
    metadata:
      labels:
        app: notes
    spec:
      containers:
        - name: notes
          image: smkcours-notes:2.0
          ports:
            - name: http
              containerPort: 8080
```

> Règle impérative : les labels du `template` doivent satisfaire le `selector`. Sinon, le ReplicaSet créerait des Pods qu'il ne reconnaîtrait pas, et en créerait à l'infini : le serveur d'API refuse donc un tel manifeste.

```bash
kubectl apply -f rs-notes.yaml
kubectl get rs,pods -l app=notes
```

Exemple de sortie (illustratif ; les suffixes sont aléatoires) :

```text
NAME                    DESIRED   CURRENT   READY   AGE
replicaset.apps/notes   3         3         3       15s

NAME              READY   STATUS    RESTARTS   AGE
pod/notes-4xkzp   1/1     Running   0          15s
pod/notes-9tq2m   1/1     Running   0          15s
pod/notes-wd7rc   1/1     Running   0          15s
```

Chaque Pod reçoit le nom du ReplicaSet suivi d'un suffixe aléatoire.

## L'auto-réparation en action

Supprimez un Pod et observez :

```bash
kubectl delete pod notes-4xkzp
kubectl get pods -l app=notes
```

Exemple de sortie (illustratif) :

```text
pod "notes-4xkzp" deleted
NAME          READY   STATUS    RESTARTS   AGE
notes-9tq2m   1/1     Running   0          2m
notes-j8b5x   1/1     Running   0          3s
notes-wd7rc   1/1     Running   0          2m
```

Le contrôleur a constaté qu'il n'y avait plus que deux Pods correspondant au sélecteur et en a créé un troisième. Pour changer le nombre de copies :

```bash
kubectl scale rs notes --replicas=5
```

Mieux encore : modifiez `replicas` dans le manifeste et relancez `kubectl apply`, pour que le fichier reste la source de vérité.

## Le sélecteur fonctionne dans les deux sens

Le ReplicaSet compte **tous** les Pods qui correspondent à son sélecteur, même ceux qu'il n'a pas créés. Deux expériences instructives :

- **Retirer un Pod du groupe** : `kubectl label pod notes-9tq2m app=debug --overwrite`. Le Pod ne correspond plus au sélecteur : le ReplicaSet en crée un nouveau pour revenir à 3, et le Pod « débranché » reste disponible pour une enquête tranquille.
- **Ajouter un intrus** : un Pod créé à la main avec le label `app: notes` est compté parmi les copies ; si le ReplicaSet en a déjà assez, il en supprime un.

> D'où l'importance de labels **précis** : deux applications qui partagent le même label `app: web` dans un même namespace finiraient par se marcher dessus.

## Pourquoi on n'utilise presque jamais un ReplicaSet seul

Modifiez l'image du template (`smkcours-notes:2.1`) et appliquez : il ne se passe rien pour les Pods existants. Un ReplicaSet ne fait que **compter** ; il ne remplace pas les Pods déjà conformes au sélecteur. Seuls les nouveaux Pods utiliseraient la nouvelle image.

Pour gérer les mises à jour, on utilise un **Deployment**, qui pilote des ReplicaSets à votre place : c'est la leçon suivante. Retenez que le ReplicaSet reste le mécanisme qui maintient le nombre de copies.

## À retenir

- Les **labels** sont des paires clé-valeur libres qui servent à **sélectionner** ; les **annotations** portent des informations non sélectionnables.
- Sélecteurs : égalité (`app=notes`), ensembles (`in`, `notin`), existence ; dans les manifestes, `matchLabels` et `matchExpressions`.
- Un **ReplicaSet** maintient `replicas` Pods créés à partir d'un `template`, reconnus par un `selector`.
- Les labels du template doivent satisfaire le sélecteur ; des labels trop génériques provoquent des collisions.
- Un ReplicaSet ne met pas à jour les Pods existants : on lui préfère le **Deployment**.

## Exercices

### Exercice 1 — Écrire des sélecteurs

Écrivez les commandes qui listent : (a) les Pods de l'application `tableau` ; (b) les Pods dont le label `tier` vaut `backend` ou `cache` ; (c) les Pods qui n'ont pas de label `environment`.

```solution-bash
kubectl get pods -l app=tableau
kubectl get pods -l 'tier in (backend, cache)'
kubectl get pods -l '!environment'
```

### Exercice 2 — Trouver l'erreur

Ce ReplicaSet est refusé par le serveur d'API. Pourquoi ? Corrigez-le.

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: tableau
  namespace: smkcours
spec:
  replicas: 2
  selector:
    matchLabels:
      app: tableau
      tier: frontend
  template:
    metadata:
      labels:
        app: tableau
    spec:
      containers:
        - name: tableau
          image: smkcours-tableau:1.0
```

```solution-yaml
# Le sélecteur exige app=tableau ET tier=frontend, mais le template ne porte que app=tableau :
# les Pods créés ne seraient pas reconnus. On ajoute le label manquant au template.
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: tableau
  namespace: smkcours
spec:
  replicas: 2
  selector:
    matchLabels:
      app: tableau
      tier: frontend
  template:
    metadata:
      labels:
        app: tableau
        tier: frontend
    spec:
      containers:
        - name: tableau
          image: smkcours-tableau:1.0
```

### Exercice 3 — Label ou annotation ?

Pour chaque information, choisissez label ou annotation : (a) l'environnement (`recette`, `production`) ; (b) l'adresse email de l'équipe responsable ; (c) le composant (`api`, `base`) ; (d) la description en une phrase de l'application.

```solution-text
(a) Label : on veut filtrer par environnement.
(b) Annotation : on ne filtre pas sur un email, et il contient des caractères non autorisés dans une valeur de label.
(c) Label : utile pour sélectionner, par exemple dans un Service ou une NetworkPolicy.
(d) Annotation : texte long avec des espaces, destiné aux humains.
```
"""

M2_L3 = r"""
## Le Deployment : la ressource du quotidien

Un **Deployment** décrit une application **sans état** (*stateless*) : le nombre de copies voulues et le modèle de Pod. Il crée et pilote des ReplicaSets à votre place et sait faire ce que le ReplicaSet ne fait pas : **mettre à jour** les Pods progressivement et **revenir en arrière**.

```text
Deployment notes
 └── ReplicaSet notes-6b8f9c7d5   (modèle actuel, 3 Pods)
      ├── Pod notes-6b8f9c7d5-4xkzp
      ├── Pod notes-6b8f9c7d5-9tq2m
      └── Pod notes-6b8f9c7d5-wd7rc
```

Le manifeste ressemble beaucoup à celui d'un ReplicaSet :

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notes
  namespace: smkcours
  labels:
    app: notes
spec:
  replicas: 3
  revisionHistoryLimit: 5
  selector:
    matchLabels:
      app: notes
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: notes
    spec:
      containers:
        - name: notes
          image: smkcours-notes:2.0
          ports:
            - name: http
              containerPort: 8080
          env:
            - name: APP_VERSION
              value: "2.0"
```

Si vous avez gardé le ReplicaSet de la leçon précédente, supprimez-le d'abord (`kubectl delete rs notes`) pour que ses Pods, qui portent le même label, ne soient pas comptés à tort.

```bash
kubectl apply -f deploy-notes.yaml
kubectl get deploy,rs,pods -l app=notes
```

Exemple de sortie (illustratif) :

```text
NAME                    READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/notes   3/3     3            3           20s

NAME                              DESIRED   CURRENT   READY   AGE
replicaset.apps/notes-6b8f9c7d5   3         3         3       20s

NAME                         READY   STATUS    RESTARTS   AGE
pod/notes-6b8f9c7d5-4xkzp    1/1     Running   0          20s
pod/notes-6b8f9c7d5-9tq2m    1/1     Running   0          20s
pod/notes-6b8f9c7d5-wd7rc    1/1     Running   0          20s
```

Le suffixe du ReplicaSet (`6b8f9c7d5`) est une empreinte calculée à partir du modèle de Pod : chaque modèle différent donne un ReplicaSet différent.

## La mise à jour progressive (rolling update)

Toute modification du **template** (image, variable d'environnement, ressources…) déclenche un **déploiement** (*rollout*). Avec la stratégie `RollingUpdate`, la stratégie par défaut, le Deployment :

1. crée un **nouveau** ReplicaSet avec le nouveau modèle ;
2. augmente progressivement ses Pods tout en réduisant ceux de l'ancien ;
3. s'arrête quand l'ancien ReplicaSet est à zéro (il est conservé, vide, pour un éventuel retour arrière).

Deux paramètres règlent la cadence :

| Paramètre | Sens | Défaut |
|---|---|---|
| `maxSurge` | combien de Pods **en plus** de `replicas` peuvent exister pendant la mise à jour | 25 % |
| `maxUnavailable` | combien de Pods **en moins** que `replicas` peuvent être indisponibles | 25 % |

Exprimés en pourcentage, `maxSurge` est arrondi **au supérieur** et `maxUnavailable` **à l'inférieur**. Les deux ne peuvent pas valoir zéro en même temps (la mise à jour ne pourrait jamais avancer). Voici le calcul pour quelques tailles :

```python
import math

def bornes(replicas, surge=0.25, indispo=0.25):
    plus = math.ceil(replicas * surge)
    moins = math.floor(replicas * indispo)
    return plus, moins, replicas + plus, replicas - moins

for n in (1, 3, 4, 10):
    plus, moins, maxi, mini = bornes(n)
    print(f"replicas={n:>2} : maxSurge={plus} maxUnavailable={moins} -> entre {mini} et {maxi} Pods")
```

```text
replicas= 1 : maxSurge=1 maxUnavailable=0 -> entre 1 et 2 Pods
replicas= 3 : maxSurge=1 maxUnavailable=0 -> entre 3 et 4 Pods
replicas= 4 : maxSurge=1 maxUnavailable=1 -> entre 3 et 5 Pods
replicas=10 : maxSurge=3 maxUnavailable=2 -> entre 8 et 13 Pods
```

Notre manifeste fixe `maxSurge: 1` et `maxUnavailable: 0` : la capacité ne descend jamais sous 3 Pods prêts. C'est le réglage typique d'une mise à jour **sans interruption**, à condition que Kubernetes sache quand un nouveau Pod est réellement prêt : ce sera le rôle de la **sonde de disponibilité** (*readiness probe*, module 4).

> L'autre stratégie, `Recreate`, supprime d'abord **tous** les anciens Pods puis crée les nouveaux : il y a une coupure. Elle sert quand deux versions ne doivent jamais tourner en même temps (par exemple un accès exclusif à un fichier ou une migration incompatible).

## Déclencher et suivre un déploiement

Supposons que vous ayez construit une image `smkcours-notes:2.1` (et chargée dans kind). Modifiez le manifeste (`image: smkcours-notes:2.1` et `APP_VERSION` à `"2.1"`), ajoutez une annotation qui explique le changement, puis appliquez :

```yaml
metadata:
  name: notes
  annotations:
    kubernetes.io/change-cause: "Passage à la version 2.1"
```

```bash
kubectl apply -f deploy-notes.yaml
kubectl rollout status deployment/notes
```

Exemple de sortie (illustratif) :

```text
deployment.apps/notes configured
Waiting for deployment "notes" rollout to finish: 1 out of 3 new replicas have been updated...
Waiting for deployment "notes" rollout to finish: 2 out of 3 new replicas have been updated...
Waiting for deployment "notes" rollout to finish: 1 old replicas are pending termination...
deployment "notes" successfully rolled out
```

L'annotation `kubernetes.io/change-cause` est reprise dans l'historique. Pour un essai rapide, `kubectl set image deployment/notes notes=smkcours-notes:2.1` fait la même chose en impératif, mais le manifeste ne serait plus à jour : préférez modifier le fichier.

## Historique et retour arrière

```bash
kubectl rollout history deployment/notes
```

Exemple de sortie (illustratif) :

```text
deployment.apps/notes
REVISION  CHANGE-CAUSE
1         <none>
2         Passage à la version 2.1
```

Si la version 2.1 pose problème, revenez à la précédente :

```bash
kubectl rollout undo deployment/notes                  # révision précédente
kubectl rollout undo deployment/notes --to-revision=1  # révision précise
```

Le retour arrière est lui-même un déploiement progressif : le Deployment remonte l'ancien ReplicaSet (toujours présent, à zéro) et réduit le nouveau. Le nombre d'anciens ReplicaSets conservés est fixé par `revisionHistoryLimit` (10 par défaut, 5 dans notre manifeste).

> Après un `rollout undo`, votre fichier indique toujours 2.1 alors que le cluster exécute 2.0. Remettez le manifeste en cohérence (et dans Git), sinon le prochain `kubectl apply` redéploiera la version défectueuse.

D'autres commandes utiles :

| Commande | Effet |
|---|---|
| `kubectl rollout pause deployment/notes` | suspend le déploiement (pour grouper plusieurs changements) |
| `kubectl rollout resume deployment/notes` | le reprend |
| `kubectl rollout restart deployment/notes` | recrée tous les Pods progressivement, sans changer l'image (utile après une modification de configuration, module 3) |

## Quand une mise à jour échoue

Si les nouveaux Pods ne démarrent pas (image introuvable, application qui plante), le déploiement **se bloque** au lieu de tout casser : avec `maxUnavailable: 0`, les anciens Pods restent en service. Le champ `progressDeadlineSeconds` (600 secondes par défaut) fixe le délai au-delà duquel le Deployment est marqué comme n'ayant pas progressé ; `kubectl rollout status` se termine alors en erreur, ce qui permet à un pipeline de détecter l'échec. Kubernetes ne revient **pas** en arrière tout seul : c'est à vous (ou à votre outil de déploiement) de lancer `rollout undo`.

## À retenir

- Un **Deployment** pilote des ReplicaSets : un ReplicaSet par version du modèle de Pod.
- Toute modification du **template** déclenche un déploiement ; changer `replicas` n'en déclenche pas.
- `RollingUpdate` remplace progressivement les Pods selon `maxSurge` (arrondi supérieur) et `maxUnavailable` (arrondi inférieur) ; `Recreate` provoque une coupure.
- `kubectl rollout status`, `history` et `undo` suivent, listent et annulent les déploiements.
- Après un retour arrière, remettez le manifeste en cohérence avec le cluster.

## Exercices

### Exercice 1 — Le Deployment du tableau

Écrivez le Deployment `tableau` (2 copies, image `smkcours-tableau:1.0`, port nommé `http` 8000, variable `API_URL` valant `http://notes:8080`) avec une mise à jour qui ne réduit jamais la capacité.

```solution-yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: tableau
  namespace: smkcours
  labels:
    app: tableau
spec:
  replicas: 2
  selector:
    matchLabels:
      app: tableau
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  template:
    metadata:
      labels:
        app: tableau
    spec:
      containers:
        - name: tableau
          image: smkcours-tableau:1.0
          ports:
            - name: http
              containerPort: 8000
          env:
            - name: API_URL
              value: "http://notes:8080"
```

### Exercice 2 — Calculer les bornes

Un Deployment de 8 copies utilise `maxSurge: 50%` et `maxUnavailable: 10%`. Combien de Pods au maximum et combien de Pods disponibles au minimum pendant la mise à jour ?

```solution-text
maxSurge = 50 % de 8 = 4 (arrondi supérieur, déjà entier) : jusqu'à 8 + 4 = 12 Pods.
maxUnavailable = 10 % de 8 = 0,8, arrondi à l'inférieur = 0 : au moins 8 Pods disponibles.
La mise à jour est donc rapide (4 nouveaux Pods à la fois) et ne réduit jamais la capacité,
au prix de ressources supplémentaires temporaires.
```

### Exercice 3 — Revenir en arrière proprement

La révision 3 (image 2.2) d'un Deployment provoque des erreurs. Donnez les commandes pour consulter l'historique, revenir à la révision 2 et suivre le retour arrière, puis indiquez ce qu'il reste à faire.

```solution-bash
kubectl rollout history deployment/notes
kubectl rollout undo deployment/notes --to-revision=2
kubectl rollout status deployment/notes
# Ensuite : remettre l'image de la révision 2 dans le manifeste (et le valider dans Git),
# sinon le prochain kubectl apply redéploierait la version 2.2.
```
"""

QUIZ_M1 = [
    ("single", "Quelle est l'idée centrale du fonctionnement de Kubernetes ?", None,
     ["Maintenir en permanence l'état réel conforme à un état souhaité déclaré", "Exécuter des commandes dans l'ordre où on les tape", "Remplacer Docker pour construire les images", "Attribuer manuellement chaque conteneur à une machine"], [0],
     "Kubernetes est déclaratif : vous décrivez l'état souhaité et des contrôleurs comparent sans cesse l'état réel à cet objectif pour corriger les écarts. Il ne construit pas d'images et choisit lui-même les machines."),
    ("single", "Quel composant est le seul à lire et écrire directement dans etcd ?", None,
     ["kube-scheduler", "kubelet", "kube-apiserver", "kube-proxy"], [2],
     "Tous les composants passent par le serveur d'API ; lui seul parle à etcd. Cela centralise l'authentification, l'autorisation et la validation de chaque changement."),
    ("multiple", "Quels composants font partie du plan de contrôle ?", None,
     ["kube-scheduler", "kubelet", "etcd", "kube-controller-manager"], [0, 2, 3],
     "Le planificateur, etcd et le gestionnaire de contrôleurs (avec le serveur d'API) forment le plan de contrôle. Le kubelet est l'agent présent sur chaque nœud qui exécute les Pods."),
    ("single", "Que fait exactement le kube-scheduler quand un nouveau Pod apparaît ?", None,
     ["Il télécharge l'image et démarre le conteneur", "Il attribue une adresse IP au Pod", "Il crée le ReplicaSet correspondant", "Il choisit un nœud adapté et l'inscrit dans l'objet Pod"], [3],
     "Le planificateur filtre puis note les nœuds et écrit le nœud retenu dans le Pod. C'est ensuite le kubelet de ce nœud qui demande au runtime de télécharger l'image et de démarrer les conteneurs."),
    ("true_false", "Si le plan de contrôle devient indisponible, tous les conteneurs du cluster s'arrêtent immédiatement.", None,
     ["Vrai", "Faux"], [1],
     "Les conteneurs déjà démarrés continuent de tourner, gérés localement par les kubelets. En revanche, aucun changement n'est possible (déploiement, remplacement de Pods) tant que le plan de contrôle ne revient pas."),
    ("single", "Pourquoi un cluster etcd compte-t-il habituellement 3 membres plutôt que 2 ?", None,
     ["Parce qu'etcd ne démarre qu'avec un nombre impair de disques",
      "Pour tolérer la perte d'un membre tout en gardant une majorité",
      "Pour tripler la vitesse d'écriture",
      "Parce que chaque membre stocke un tiers des données"], [1],
     "etcd n'accepte une écriture qu'avec une majorité de membres. Avec 3 membres, 2 suffisent : on tolère une panne. Avec 2, la perte d'un seul bloque les écritures. Chaque membre stocke toutes les données."),
    ("single", "Quelle commande génère le manifeste d'un Deployment sans rien créer dans le cluster ?", None,
     ["kubectl apply -f notes.yaml", "kubectl get deployment notes", "kubectl create deployment notes --image=smkcours-notes:2.0 --dry-run=client -o yaml", "kubectl run notes --image=smkcours-notes:2.0"], [2],
     "--dry-run=client simule la création localement et -o yaml affiche le manifeste correspondant : un bon point de départ à enregistrer dans un fichier. Les autres commandes créent ou lisent des objets."),
    ("multiple", "Quels champs trouve-t-on au premier niveau d'un manifeste que vous écrivez ?", None,
     ["apiVersion", "kind", "metadata", "status"], [0, 1, 2],
     "Vous écrivez apiVersion, kind, metadata et, en général, spec. Le champ status est rempli par le cluster pour décrire l'état constaté ; on ne l'écrit pas."),
    ("single", "Avec kind, un Pod qui utilise l'image locale smkcours-notes:2.0 reste en ImagePullBackOff. Quelle est la cause la plus probable ?", None,
     ["L'image n'a pas été chargée dans les nœuds avec kind load docker-image", "Le namespace smkcours n'existe pas", "Le port 8080 est déjà utilisé sur votre machine", "kubectl n'est pas à jour"], [0],
     "Les nœuds kind sont des conteneurs qui ne voient pas les images de votre Docker local : ils cherchent l'image sur un registre public, où elle n'existe pas. kind load docker-image la copie dans les nœuds."),
    ("true_false", "Relancer kubectl apply -f sur un manifeste inchangé crée une seconde copie des objets.", None,
     ["Vrai", "Faux"], [1],
     "kubectl apply est idempotent : il compare le manifeste à l'objet existant et ne change rien s'ils correspondent (réponse « unchanged »). C'est ce qui permet de rejouer les mêmes fichiers sans risque."),
]

QUIZ_M2 = [
    ("single", "Que partagent les conteneurs d'un même Pod ?", None,
     ["Le nœud, l'adresse IP et les volumes déclarés", "Uniquement l'image", "Rien, ils sont totalement isolés", "Le même système de fichiers racine"], [0],
     "Les conteneurs d'un Pod sont placés sur le même nœud, partagent l'adresse IP (ils se joignent par localhost) et peuvent monter les mêmes volumes. Chacun garde le système de fichiers de sa propre image."),
    ("true_false", "Un Pod créé directement (sans contrôleur) est recréé automatiquement s'il est supprimé.", None,
     ["Vrai", "Faux"], [1],
     "Un Pod seul n'est surveillé par aucun contrôleur : supprimé, il disparaît définitivement. C'est pourquoi on passe par un Deployment, un StatefulSet ou un Job, qui recréent les Pods à partir d'un modèle."),
    ("single", "Que signifie la phase Pending d'un Pod ?", None,
     ["Le Pod s'est terminé avec succès", "Le nœud du Pod ne répond plus", "Le Pod est accepté mais pas encore démarré (en attente d'un nœud ou de l'image)", "Le conteneur redémarre en boucle"], [2],
     "Pending signifie que le Pod existe dans le cluster mais que ses conteneurs ne tournent pas encore : il attend un nœud (ressources insuffisantes, contraintes) ou le téléchargement de l'image."),
    ("single", "Quelle commande sélectionne les Pods dont le label tier vaut backend ou cache ?", None,
     ["kubectl get pods -l tier=backend,cache", "kubectl get pods -l tier!=frontend", "kubectl get pods --tier backend --tier cache", "kubectl get pods -l 'tier in (backend, cache)'"], [3],
     "La forme ensembliste « in » accepte une liste de valeurs. Une virgule entre deux conditions signifie ET ; « tier=backend,cache » n'est pas une liste de valeurs. tier!=frontend inclurait aussi les Pods sans label tier."),
    ("multiple", "Quelles informations doivent plutôt être des annotations que des labels ?", None,
     ["L'adresse email de l'équipe responsable", "Le nom de l'application, utilisé par un Service",
      "Une longue description de l'application", "L'environnement (recette ou production) sur lequel on filtre"], [0, 2],
     "Les annotations portent des informations non sélectionnables, éventuellement longues ou avec des caractères spéciaux. Ce qui sert à filtrer ou à relier des objets (application, environnement) doit être un label."),
    ("single", "Pourquoi le serveur d'API refuse-t-il un ReplicaSet dont le sélecteur ne correspond pas aux labels du template ?", None,
     ["Parce que les labels sont limités à un seul par objet",
      "Parce que le contrôleur créerait des Pods qu'il ne reconnaîtrait jamais comme les siens",
      "Parce que le sélecteur doit être vide",
      "Parce que le template doit avoir un nom fixe"], [1],
     "Le ReplicaSet compte ses Pods grâce au sélecteur. Si les Pods créés ne correspondent pas, il croirait toujours en manquer et en créerait indéfiniment : Kubernetes interdit donc cette incohérence."),
    ("single", "Un Deployment de 4 copies utilise les valeurs par défaut (maxSurge et maxUnavailable à 25 %). Entre combien de Pods oscille-t-il pendant une mise à jour ?", None,
     ["Entre 4 et 4", "Entre 2 et 6", "Entre 3 et 5", "Entre 0 et 8"], [2],
     "25 % de 4 vaut exactement 1 : au plus 1 Pod en plus (5) et au plus 1 indisponible (3). Pour des valeurs non entières, maxSurge est arrondi au supérieur et maxUnavailable à l'inférieur."),
    ("multiple", "Quelles modifications d'un Deployment déclenchent un nouveau déploiement (nouveau ReplicaSet) ?", None,
     ["Changer l'image du conteneur", "Changer le nombre de replicas",
      "Ajouter une variable d'environnement au conteneur", "Modifier les labels du template"], [0, 2, 3],
     "Toute modification du template de Pod (image, environnement, labels du template…) crée un nouveau ReplicaSet. Changer replicas ajuste seulement le nombre de Pods du ReplicaSet actuel."),
    ("single", "Après kubectl rollout undo deployment/notes, que faut-il encore faire ?", None,
     ["Remettre le manifeste (et Git) en cohérence avec la version restaurée", "Rien, le manifeste est mis à jour automatiquement", "Supprimer manuellement l'ancien ReplicaSet", "Redémarrer le plan de contrôle"], [0],
     "rollout undo agit sur le cluster, pas sur vos fichiers. Si le manifeste indique toujours la version défectueuse, le prochain kubectl apply la redéploiera."),
    ("true_false", "La stratégie Recreate supprime tous les anciens Pods avant de créer les nouveaux, ce qui provoque une interruption de service.", None,
     ["Vrai", "Faux"], [0],
     "Recreate ramène l'ancien ReplicaSet à zéro avant de démarrer le nouveau : pendant ce temps, aucun Pod ne répond. Elle est réservée aux cas où deux versions ne doivent jamais tourner ensemble."),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir Kubernetes",
        "description": "Pourquoi un orchestrateur, architecture d'un cluster, kubectl, namespaces et manifestes YAML.",
        "status": "published",
        "lessons": [
            ("pourquoi-orchestrateur", "Pourquoi un orchestrateur ?",
             "Limites d'une seule machine, état souhaité, réconciliation et vocabulaire de base.", M1_L1, 35),
            ("architecture-cluster", "Architecture d'un cluster",
             "Plan de contrôle, etcd, serveur d'API, planificateur, contrôleurs, kubelet et réseau.", M1_L2, 40),
            ("kubectl-manifestes", "Cluster local, kubectl et manifestes YAML",
             "kind, minikube, kubeconfig, commandes essentielles, namespaces et structure d'un manifeste.", M1_L3, 45),
        ],
        "quiz": ("Quiz — Découvrir Kubernetes", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Exécuter des applications",
        "description": "Pods, labels et sélecteurs, ReplicaSets, Deployments, mises à jour progressives et retour arrière.",
        "status": "published",
        "lessons": [
            ("pods", "Les Pods",
             "Premier Pod, logs, exec, port-forward, cycle de vie et conteneurs d'initialisation.", M2_L1, 40),
            ("labels-replicasets", "Labels, sélecteurs et ReplicaSets",
             "Étiqueter, sélectionner, annoter, et maintenir N copies d'un Pod.", M2_L2, 40),
            ("deployments", "Deployments, mises à jour et retour arrière",
             "Rolling update, maxSurge, maxUnavailable, rollout status, history et undo.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Exécuter des applications", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Réseau et configuration",
        "description": "Services, DNS interne, Ingress, ConfigMaps et Secrets, et leurs limites de sécurité.",
        "status": "published",
        "lessons": [
            ("services", "Les Services : ClusterIP, NodePort, LoadBalancer",
             "Adresse stable, DNS interne, ports, EndpointSlices et types de Services.", _m35.M3_L1, 40),
            ("ingress", "Exposer en HTTP avec un Ingress",
             "Contrôleur d'Ingress, règles d'hôte et de chemin, TLS et Gateway API.", _m35.M3_L2, 35),
            ("configmaps-secrets", "ConfigMaps et Secrets",
             "Injecter la configuration, gérer les secrets et connaître leurs limites.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Réseau et configuration", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Données, tâches et fiabilité",
        "description": "Volumes et stockage persistant, StatefulSets, Jobs et CronJobs, sondes, ressources et mise à l'échelle.",
        "status": "published",
        "lessons": [
            ("volumes-stockage", "Volumes, PersistentVolumes et PVC",
             "emptyDir, volumes de configuration, PV, PVC, StorageClass et modes d'accès.", _m35.M4_L1, 40),
            ("statefulsets-jobs", "StatefulSets, Jobs et CronJobs",
             "Applications avec état, identité stable, tâches ponctuelles et planifiées.", _m35.M4_L2, 45),
            ("sondes-ressources-hpa", "Sondes, ressources et mise à l'échelle",
             "Liveness, readiness, startup, requêtes et limites, classes QoS et HPA.", _m35.M4_L3, 45),
        ],
        "quiz": ("Quiz — Données, tâches et fiabilité", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Exploiter en production",
        "description": "Namespaces, RBAC et sécurité, Helm, observabilité, dépannage, services managés et mini-projet.",
        "status": "published",
        "lessons": [
            ("securite-rbac", "Namespaces, RBAC et sécurité",
             "Quotas, comptes de service, Role et RoleBinding, Pod Security et NetworkPolicy.", _m35.M5_L1, 45),
            ("helm-depannage", "Helm, observabilité et dépannage",
             "Charts Helm, journaux et métriques, CrashLoopBackOff, ImagePullBackOff, Pending, clusters managés.", _m35.M5_L2, 45),
            ("mini-projet", "Mini-projet : une application web et sa base de données",
             "Configuration, secrets, sondes, mise à l'échelle et mise à jour sans interruption.", _m35.M5_L3, 55),
        ],
        "quiz": ("Quiz — Exploiter en production", _m35.QUIZ_M5),
    },
]
