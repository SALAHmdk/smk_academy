"""Modules 3 à 5 de « Google Cloud » (importé par content/gcp.py).

Identifiants fictifs : projet mon-projet-exemple (numéro 123456789012), domaine exemple.fr,
région europe-west1 (exemple). Les sorties de gcloud sont des exemples illustratifs.
"""

# ---------------------------------------------------------------------------
# Module 3 — Calcul et réseau
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Compute Engine en bref

**Compute Engine** fournit des **machines virtuelles** (VM) qui tournent sur l'infrastructure de Google. C'est le service IaaS de Google Cloud : vous choisissez le processeur, la mémoire, le disque, le système d'exploitation, et vous administrez tout ce qui tourne dessus.

Quand choisir une VM plutôt qu'un service managé comme Cloud Run ?

| Choisissez une VM si… | Préférez Cloud Run ou un service managé si… |
|---|---|
| le logiciel exige un système particulier, un pilote ou un accès bas niveau | l'application est un service HTTP ou un traitement par lots conteneurisé |
| vous migrez un serveur existant tel quel (*lift and shift*) | vous voulez ne payer que pendant le traitement des requêtes |
| le processus doit tourner en continu avec un état local | vous ne voulez pas gérer de système d'exploitation |

## Les types de machines

Un **type de machine** fixe le nombre de **vCPU** (processeurs virtuels) et la quantité de mémoire. Les types sont regroupés en **familles** selon leur usage :

| Famille | Pour quoi faire |
|---|---|
| **Usage général** | serveurs web, applications, petites bases : bon équilibre prix/performances |
| **Optimisée pour le calcul** | calcul intensif, encodage, jeux, calcul scientifique |
| **Optimisée pour la mémoire** | grosses bases en mémoire, analyses volumineuses |
| **Optimisée pour l'accélérateur** | apprentissage automatique, rendu, avec GPU |
| **Optimisée pour le stockage** | débit disque local très élevé |

Chaque famille contient des séries (désignées par des noms courts) et des tailles prédéfinies ; on peut aussi créer des **types personnalisés** (nombre de vCPU et mémoire au choix, dans certaines limites). Les séries évoluent avec les générations de processeurs et leur disponibilité varie selon la zone : consultez la liste actuelle plutôt que de retenir des noms.

```bash
# Types de machines proposés dans une zone (la liste change avec le temps)
gcloud compute machine-types list --filter="zone:europe-west1-b" --limit=20
```

Deux options influencent fortement le coût :

- les **VM Spot** utilisent de la capacité inutilisée à prix réduit, mais Google peut les **arrêter à tout moment** avec un très court préavis. Elles conviennent aux traitements interruptibles (calculs par lots, rendu), jamais à une base de données unique ;
- les **remises sur engagement** et les remises automatiques liées à l'usage dépendent de règles qui évoluent : vérifiez-les dans la documentation de tarification.

## Images

Une **image** contient le système d'exploitation de départ du disque de démarrage :

- **images publiques**, maintenues par Google ou les éditeurs (Debian, Ubuntu, Rocky Linux, Windows Server…), regroupées en **familles** : `--image-family=debian-12 --image-project=debian-cloud` désigne la dernière image de la famille ;
- **images personnalisées**, créées à partir d'un disque que vous avez préparé (logiciels préinstallés), pour démarrer plus vite des VM identiques.

Utiliser une **famille** plutôt qu'un nom d'image précis vous donne toujours la version la plus récente et corrigée.

## Disques et instantanés

| Stockage | Caractéristiques |
|---|---|
| **Disque persistant / Hyperdisk** | stockage en réseau, indépendant de la vie de la VM, redimensionnable ; plusieurs niveaux de performance |
| **Disque persistant régional** | répliqué de façon synchrone dans **deux zones** d'une même région : survit à la perte d'une zone |
| **SSD local** | attaché physiquement à l'hôte : très rapide mais **éphémère**, perdu si la VM est arrêtée ou déplacée |

Un **instantané** (*snapshot*) est une sauvegarde incrémentale d'un disque. Il peut être programmé (**planification d'instantanés**) et sert à restaurer un disque ou à en créer un nouveau, y compris dans une autre zone.

```bash
gcloud compute resource-policies create snapshot-schedule sauvegarde-quotidienne \
  --region=europe-west1 --daily-schedule --start-time=02:00 --max-retention-days=14

gcloud compute disks add-resource-policies vm-notes \
  --zone=europe-west1-b --resource-policies=sauvegarde-quotidienne
```

> Supprimer une VM peut supprimer son disque de démarrage (option « supprimer le disque avec l'instance »). À l'inverse, les disques détachés et les instantanés oubliés continuent d'être facturés : faites-en l'inventaire régulièrement.

## Créer une VM

```bash
gcloud compute instances create vm-notes \
  --project=mon-projet-exemple \
  --zone=europe-west1-b \
  --machine-type="$TYPE_MACHINE" \
  --image-family=debian-12 --image-project=debian-cloud \
  --boot-disk-size=20GB \
  --subnet=sn-web-europe-west1 \
  --no-address \
  --service-account=vm-notes@mon-projet-exemple.iam.gserviceaccount.com \
  --scopes=cloud-platform \
  --tags=web,ssh-iap \
  --labels=env=dev,application=notes \
  --shielded-secure-boot \
  --metadata-from-file=startup-script=demarrage.sh
```

- `$TYPE_MACHINE` : un type choisi dans la liste de la zone (variable volontaire, pour ne pas figer un nom) ;
- `--no-address` : pas d'adresse IP externe, la VM n'est pas joignable directement depuis Internet (nous verrons comment l'administrer et lui donner un accès sortant à la leçon suivante) ;
- `--service-account` : un compte de service dédié, avec les seuls rôles nécessaires (module 2) ;
- `--tags` : des **tags réseau**, utilisés par les règles de pare-feu ;
- `--shielded-secure-boot` : démarrage sécurisé de **Shielded VM**, qui vérifie l'intégrité du chargeur de démarrage.

## Le script de démarrage

Les **métadonnées** de la VM peuvent contenir un **script de démarrage** (clé `startup-script`), exécuté à chaque démarrage :

```bash
#!/bin/bash
# demarrage.sh : installe et démarre un serveur web (exemple pour Debian)
set -euo pipefail
apt-get update
apt-get install -y nginx
echo "Serveur $(hostname) prêt" > /var/www/html/index.html
systemctl enable --now nginx
```

Le script s'exécute en tant que root et doit être **idempotent** (sans effet indésirable s'il est rejoué). Ne mettez jamais de secret dans les métadonnées : elles sont lisibles par tout ce qui tourne sur la VM et par les personnes qui peuvent consulter l'instance. Lisez les secrets depuis Secret Manager.

## Se connecter en SSH

```bash
gcloud compute ssh vm-notes --zone=europe-west1-b --tunnel-through-iap
```

- **OS Login** relie les comptes Linux aux identités IAM : l'accès est accordé par des rôles (`roles/compute.osLogin`, ou `roles/compute.osAdminLogin` pour sudo) et révoqué en retirant le rôle. Il s'active avec la métadonnée `enable-oslogin=TRUE`, idéalement au niveau du projet ;
- `--tunnel-through-iap` passe par **IAP** (*Identity-Aware Proxy*), qui permet de se connecter à une VM **sans IP externe** après vérification de l'identité et du rôle `roles/iap.tunnelResourceAccessor`.

## Maintenance et cycle de vie

Google effectue la maintenance de ses hôtes en **migrant à chaud** la plupart des VM vers un autre hôte, sans redémarrage. Une VM peut être arrêtée (`stop`), elle conserve alors ses disques persistants, facturés, et ne consomme plus de vCPU ni de mémoire. Pour un service qui doit survivre à la perte d'une VM ou d'une zone, une VM seule ne suffit jamais : il faut un **groupe d'instances** (leçon 3).

## À retenir

- Compute Engine fournit des VM : vous gérez le système d'exploitation et les logiciels.
- Les types de machines sont regroupés en familles (usage général, calcul, mémoire, accélérateur, stockage) ; vérifiez la liste actuelle de la zone.
- VM Spot : moins chères mais interruptibles à tout moment.
- Images publiques par familles, images personnalisées ; disques persistants (zonaux ou régionaux) et instantanés programmés.
- Bonnes pratiques : compte de service dédié, pas d'IP externe, OS Login, IAP, aucun secret dans les métadonnées.

## Exercices

### Exercice 1 — Le bon stockage

Associez chaque besoin à un type de stockage : (a) un cache temporaire très rapide, reconstructible ; (b) le disque de données d'une base qui doit survivre à la perte d'une zone ; (c) une sauvegarde quotidienne conservée deux semaines.

```solution-text
(a) SSD local : très rapide, mais perdu à l'arrêt de la VM — acceptable pour un cache reconstructible.
(b) Disque persistant régional : réplication synchrone dans deux zones de la région.
(c) Planification d'instantanés quotidiens avec une rétention de 14 jours.
```

### Exercice 2 — Revoir une commande

Relevez les problèmes de sécurité de cette création de VM.

```bash
gcloud compute instances create vm-test --zone=europe-west1-b \
  --metadata=startup-script='export DB_PASSWORD=Secret123; ./lancer.sh' \
  --tags=ssh
```

```solution-text
- Un mot de passe en clair dans les métadonnées : lisible par toute personne pouvant consulter
  l'instance et par tout processus de la VM. Il faut le lire depuis Secret Manager.
- Aucun --service-account : la VM utilise le compte de service par défaut de Compute Engine,
  potentiellement très privilégié. Il faut un compte dédié au moindre privilège.
- Aucun --no-address : la VM reçoit une IP externe. Combinée à une règle SSH ouverte à tous
  (souvent associée au tag « ssh »), elle est exposée sur Internet. Préférer IAP et OS Login.
```

### Exercice 3 — Spot ou pas Spot ?

Pour chaque charge, dites si une VM Spot est adaptée : (a) le rendu d'images d'une vidéo, découpé en milliers de petites tâches ; (b) l'unique serveur de base de données de production ; (c) des tests automatisés relancés en cas d'échec.

```solution-text
(a) Oui : chaque tâche est courte et peut être relancée ailleurs si la VM est arrêtée.
(b) Non : une interruption à tout moment provoquerait une panne de production.
(c) Oui : des tests relançables tolèrent l'interruption, et le gain peut être important.
```
"""

M3_L2 = r"""
## Le réseau VPC

Un **réseau VPC** (*Virtual Private Cloud*) est un réseau privé virtuel isolé, dans lequel vivent vos VM, vos bases à IP privée, vos clusters GKE… Chez Google Cloud :

- le **VPC est global** : un seul réseau peut couvrir toutes les régions ;
- les **sous-réseaux** (*subnets*) sont **régionaux** : chacun a une plage d'adresses IP privées (notation CIDR) et couvre toutes les zones de sa région ;
- deux VM du même VPC communiquent par leurs IP privées, même dans deux régions différentes, sans passer par Internet (si le pare-feu l'autorise).

## Mode automatique ou personnalisé

| Mode | Fonctionnement | Usage |
|---|---|---|
| **Automatique** | un sous-réseau est créé d'office dans chaque région, avec des plages prédéfinies | découverte, tests |
| **Personnalisé** | vous créez chaque sous-réseau, dans les régions et avec les plages de votre choix | **production** |

Chaque nouveau projet possède souvent un réseau `default` en mode automatique, avec des règles de pare-feu permissives (SSH, RDP et ICMP ouverts depuis n'importe où). Pour la production, créez votre propre réseau en mode personnalisé et supprimez ou n'utilisez pas `default`. Une politique d'organisation peut d'ailleurs empêcher sa création.

```bash
gcloud compute networks create reseau-smk --subnet-mode=custom

gcloud compute networks subnets create sn-web-europe-west1 \
  --network=reseau-smk --region=europe-west1 \
  --range=10.10.0.0/24 \
  --enable-private-ip-google-access
```

## Planifier les plages d'adresses

Les plages des sous-réseaux ne doivent pas se chevaucher, ni entre elles, ni avec les réseaux auxquels vous vous connecterez plus tard (réseau de l'entreprise via VPN, autres VPC appairés). Google Cloud réserve **4 adresses** dans la plage principale de chaque sous-réseau (adresse réseau, passerelle, avant-dernière et dernière adresse). Le module `ipaddress` de Python permet de vérifier un plan d'adressage avant de le créer :

```python
import ipaddress

plan = {
    "sn-web-europe-west1": "10.10.0.0/24",
    "sn-donnees-europe-west1": "10.10.1.0/24",
    "sn-web-europe-west9": "10.20.0.0/24",
    "sn-test": "10.10.0.128/25",
}

reseaux = {nom: ipaddress.ip_network(plage) for nom, plage in plan.items()}
for nom, net in reseaux.items():
    # Google Cloud réserve 4 adresses par plage principale de sous-réseau
    print(f"{nom:24} {str(net):16} {net.num_addresses - 4} adresses utilisables")

noms = list(reseaux)
for i, a in enumerate(noms):
    for b in noms[i + 1:]:
        if reseaux[a].overlaps(reseaux[b]):
            print("CHEVAUCHEMENT :", a, "et", b)
```

```text
sn-web-europe-west1      10.10.0.0/24     252 adresses utilisables
sn-donnees-europe-west1  10.10.1.0/24     252 adresses utilisables
sn-web-europe-west9      10.20.0.0/24     252 adresses utilisables
sn-test                  10.10.0.128/25   124 adresses utilisables
CHEVAUCHEMENT : sn-web-europe-west1 et sn-test
```

`sn-test` est inclus dans `sn-web-europe-west1` : Google Cloud refuserait de le créer dans le même VPC. Prévoyez large : agrandir une plage est possible, la réduire non.

## Les routes

Les **routes** indiquent où envoyer le trafic sortant d'une VM :

- des **routes de sous-réseau** sont créées automatiquement pour chaque plage : tout le VPC est joignable ;
- une **route par défaut** `0.0.0.0/0` vers la **passerelle Internet par défaut** est créée avec le réseau ;
- vous pouvez ajouter des **routes personnalisées** (vers un tunnel VPN, une appliance réseau…), ou en apprendre dynamiquement via **Cloud Router** (protocole BGP).

Attention : la route par défaut ne suffit pas pour sortir sur Internet. Une VM **sans IP externe** ne peut joindre Internet que par **Cloud NAT** (plus bas).

## Les règles de pare-feu VPC

Les **règles de pare-feu VPC** filtrent le trafic entrant et sortant des VM. Elles s'appliquent au niveau du réseau mais sont appliquées à chaque instance. Leurs propriétés :

| Propriété | Valeurs |
|---|---|
| Direction | `INGRESS` (entrant) ou `EGRESS` (sortant) |
| Action | `ALLOW` ou `DENY` |
| Priorité | de 0 à 65535 ; **le plus petit nombre l'emporte** |
| Cible | toutes les instances, un **tag réseau**, ou un **compte de service** |
| Source / destination | plages IP, tags ou comptes de service sources |
| Protocoles et ports | `tcp:80,443`, `udp:53`, `icmp`… |

Deux **règles implicites**, de priorité la plus faible, existent toujours : **refuser tout le trafic entrant** et **autoriser tout le trafic sortant**. Par défaut, rien n'entre donc dans une VM. Les règles sont **avec état** (*stateful*) : la réponse à une connexion autorisée est autorisée automatiquement.

```bash
# SSH uniquement depuis la plage utilisée par IAP pour le transfert TCP
gcloud compute firewall-rules create autoriser-ssh-iap \
  --network=reseau-smk --direction=INGRESS --action=ALLOW \
  --rules=tcp:22 --source-ranges=35.235.240.0/20 \
  --target-tags=ssh-iap --priority=1000

# HTTP vers les serveurs web, depuis les plages des vérifications d'état et équilibreurs Google
gcloud compute firewall-rules create autoriser-lb-web \
  --network=reseau-smk --direction=INGRESS --action=ALLOW \
  --rules=tcp:80 --source-ranges=35.191.0.0/16,130.211.0.0/22 \
  --target-tags=web
```

> Les plages ci-dessus sont celles documentées par Google pour IAP et pour les vérifications d'état ; vérifiez-les dans la documentation au moment de les utiliser. Évitez `--source-ranges=0.0.0.0/0` pour SSH ou RDP : c'est l'une des causes d'intrusion les plus fréquentes.

Cibler par **compte de service** est plus sûr que par tag : n'importe qui pouvant modifier une VM peut lui ajouter un tag, alors qu'attacher un compte de service exige un rôle IAM. Google Cloud propose aussi des **politiques de pare-feu** hiérarchiques (au niveau de l'organisation ou d'un dossier) et réseau, pour imposer des règles communes.

## Accès privé à Google et Cloud NAT

Deux besoins courants pour une VM sans IP externe :

| Besoin | Solution |
|---|---|
| appeler les API Google (Cloud Storage, Secret Manager…) | **Accès privé à Google** (*Private Google Access*), activé par sous-réseau (`--enable-private-ip-google-access`) |
| télécharger des mises à jour sur Internet | **Cloud NAT** : traduction d'adresses gérée, régionale, **sortante uniquement** |

```bash
gcloud compute routers create routeur-europe-west1 \
  --network=reseau-smk --region=europe-west1

gcloud compute routers nats create nat-europe-west1 \
  --router=routeur-europe-west1 --region=europe-west1 \
  --auto-allocate-nat-external-ips \
  --nat-all-subnet-ip-ranges
```

Cloud NAT ne permet **aucune connexion entrante** : les VM peuvent sortir, mais Internet ne peut pas les joindre. C'est exactement ce que l'on veut pour des serveurs d'application placés derrière un équilibreur de charge.

## Relier des réseaux

- **Appairage de réseaux VPC** (*VPC Network Peering*) : relie deux VPC (même d'organisations différentes) par IP privées, sans transitivité ;
- **VPC partagé** (*Shared VPC*) : un projet « hôte » possède le réseau, géré par l'équipe réseau, et des projets « de service » y placent leurs ressources ;
- **Cloud VPN** et **Cloud Interconnect** : relient le VPC au réseau de l'entreprise.

## À retenir

- Le VPC est global, les sous-réseaux sont régionaux ; préférez le mode personnalisé en production.
- Planifiez des plages sans chevauchement ; 4 adresses sont réservées par sous-réseau.
- Pare-feu : priorité la plus basse gagnante, règles implicites « refus entrant » et « autorisation sortante », règles avec état.
- Ciblez de préférence par compte de service ; jamais de SSH ouvert à `0.0.0.0/0`, utilisez IAP.
- Accès privé à Google pour les API, Cloud NAT pour la sortie Internet sans IP externe.

## Exercices

### Exercice 1 — Lire des règles

Trois règles existent sur le réseau : (A) priorité 1000, ALLOW tcp:22 depuis `35.235.240.0/20` vers le tag `ssh-iap` ; (B) priorité 500, DENY tcp:22 depuis `0.0.0.0/0` vers toutes les instances ; (C) règle implicite. Une connexion SSH via IAP vers une VM taguée `ssh-iap` est-elle acceptée ?

```solution-text
Non. Les deux règles A et B correspondent, et c'est la priorité la plus basse (500, règle B) qui
l'emporte : la connexion est refusée. Pour autoriser IAP, il faut donner à A une priorité plus
petite que celle de B (par exemple 400), ou restreindre B.
```

### Exercice 2 — Plan d'adressage

Ajoutez au plan Python un sous-réseau `sn-donnees-europe-west9` qui ne chevauche aucun autre, puis indiquez combien d'adresses utilisables offre un `/26`.

```solution-python
import ipaddress

plan = {
    "sn-web-europe-west1": "10.10.0.0/24",
    "sn-donnees-europe-west1": "10.10.1.0/24",
    "sn-web-europe-west9": "10.20.0.0/24",
    "sn-donnees-europe-west9": "10.20.1.0/24",
}
nets = [ipaddress.ip_network(p) for p in plan.values()]
print(any(a.overlaps(b) for i, a in enumerate(nets) for b in nets[i + 1:]))   # False
print(ipaddress.ip_network("10.30.0.0/26").num_addresses - 4)                  # 60
```

### Exercice 3 — Sortie Internet sans exposition

Des VM sans IP externe dans `europe-west1` doivent télécharger des paquets Debian et lire un bucket Cloud Storage. Que configurez-vous ?

```solution-text
- Cloud Router + Cloud NAT dans europe-west1 : sortie vers les dépôts Debian, aucune entrée possible.
- Accès privé à Google activé sur le sous-réseau : accès aux API Google (dont Cloud Storage)
  sans IP externe.
- Les droits de lecture du bucket se donnent par IAM au compte de service des VM.
```
"""

M3_L3 = r"""
## Haute disponibilité : de quoi parle-t-on ?

Une application est **hautement disponible** si elle continue de répondre malgré la panne d'un composant. On l'obtient en **éliminant les points uniques de défaillance** : plusieurs instances, dans plusieurs zones, derrière un point d'entrée qui détecte et contourne les pannes.

Deux indicateurs guident la conception d'un plan de reprise :

| Indicateur | Question | Exemple |
|---|---|---|
| **RTO** (*Recovery Time Objective*) | combien de temps peut durer l'interruption ? | « service rétabli en moins de 15 minutes » |
| **RPO** (*Recovery Point Objective*) | combien de données récentes peut-on perdre ? | « au plus 5 minutes de saisies » |

Plus ces objectifs sont exigeants, plus l'architecture est complexe et coûteuse. Ils se décident avec le métier, pas seulement par l'équipe technique. Les fournisseurs publient des engagements de service (SLA) par service : consultez-les directement, ils évoluent.

## Calculer une disponibilité composée

Deux règles simples aident à raisonner, en supposant les pannes indépendantes :

- composants **en série** (tous nécessaires) : on **multiplie** leurs disponibilités ;
- composants **en parallèle** (un seul suffit) : on multiplie leurs **probabilités de panne**.

```python
# Disponibilités HYPOTHÉTIQUES, pour illustrer le calcul (pas des engagements de service)
def serie(*dispos):
    '''Tous les composants sont nécessaires : les disponibilités se multiplient.'''
    total = 1.0
    for d in dispos:
        total *= d
    return total

def parallele(d, n):
    '''n copies indépendantes, une seule suffit : on multiplie les probabilités de panne.'''
    return 1 - (1 - d) ** n

vm = 0.995
base = 0.999
print(f"1 VM + base      : {serie(vm, base):.4%}")
print(f"2 VM (2 zones)   : {parallele(vm, 2):.4%}")
print(f"2 VM + base      : {serie(parallele(vm, 2), base):.4%}")
minutes_par_mois = 30 * 24 * 60
for nom, d in [("1 VM + base", serie(vm, base)), ("2 VM + base", serie(parallele(vm, 2), base))]:
    print(f"{nom} : environ {round((1 - d) * minutes_par_mois)} min d'indisponibilité sur 30 jours")
```

```text
1 VM + base      : 99.4005%
2 VM (2 zones)   : 99.9975%
2 VM + base      : 99.8975%
1 VM + base : environ 259 min d'indisponibilité sur 30 jours
2 VM + base : environ 44 min d'indisponibilité sur 30 jours
```

Leçon : doubler les VM dans deux zones améliore beaucoup la disponibilité, mais la base unique devient le maillon faible. Une chaîne n'est jamais plus disponible que son composant le plus fragile.

## Les groupes d'instances gérés

Un **groupe d'instances géré** (*Managed Instance Group*, MIG) crée et maintient des VM identiques à partir d'un **modèle d'instance** (*instance template*). Il apporte :

| Fonction | Rôle |
|---|---|
| **Autoréparation** (*autohealing*) | recrée une VM qui échoue à la vérification d'état |
| **Autoscaling** | ajoute ou retire des VM selon l'usage CPU, la charge de l'équilibreur ou une métrique |
| **Mises à jour progressives** | remplace les VM par lots lors d'un changement de modèle, avec retour arrière possible |
| **Groupe régional** | répartit les VM entre plusieurs zones de la région |

```bash
# 1. Modèle d'instance (le type de machine est une variable à choisir)
gcloud compute instance-templates create modele-web-v1 \
  --machine-type="$TYPE_MACHINE" \
  --image-family=debian-12 --image-project=debian-cloud \
  --network=reseau-smk --subnet=sn-web-europe-west1 --region=europe-west1 \
  --no-address --tags=web \
  --service-account=vm-web@mon-projet-exemple.iam.gserviceaccount.com --scopes=cloud-platform \
  --metadata-from-file=startup-script=demarrage.sh

# 2. Vérification d'état HTTP
gcloud compute health-checks create http hc-web --port=80 --request-path=/sante

# 3. Groupe RÉGIONAL de 2 VM, avec autoréparation
gcloud compute instance-groups managed create mig-web \
  --region=europe-west1 --template=modele-web-v1 --size=2 \
  --health-check=hc-web --initial-delay=120

# 4. Autoscaling entre 2 et 6 VM, cible 60 % de CPU
gcloud compute instance-groups managed set-autoscaling mig-web \
  --region=europe-west1 --min-num-replicas=2 --max-num-replicas=6 \
  --target-cpu-utilization=0.6
```

Les VM d'un MIG sont **interchangeables** : elles ne doivent stocker aucun état important localement (sessions, fichiers déposés). Placez cet état dans Cloud SQL, Cloud Storage ou Memorystore.

## L'équilibrage de charge

**Cloud Load Balancing** répartit le trafic entre des **backends** sains. Google Cloud propose plusieurs familles d'équilibreurs ; leurs noms commerciaux ont changé ces dernières années, retenez surtout les critères de choix :

| Critère | Options |
|---|---|
| Couche | **Équilibreur d'application** (couche 7 : HTTP/HTTPS, routage par URL, TLS) ou **équilibreur réseau** (couche 4 : TCP/UDP) |
| Exposition | **externe** (Internet) ou **interne** (dans le VPC) |
| Portée | **global** (une IP anycast unique, backends dans plusieurs régions) ou **régional** |

Un équilibreur d'application externe est composé de plusieurs ressources : une **règle de transfert** (l'IP et le port publics), un **proxy cible** (avec le certificat TLS), un **mappage d'URL** (quelle URL va vers quel backend) et des **services de backend** (MIG, groupes de points de terminaison, dont les **NEG serverless** qui pointent vers Cloud Run), associés à une vérification d'état.

Avantages pour la disponibilité :

- le trafic n'est envoyé qu'aux backends **sains** ;
- avec un équilibreur global, si toute une région devient indisponible, le trafic part vers les backends d'une autre région ;
- des services complémentaires s'y greffent : **Cloud CDN** (cache), **Cloud Armor** (pare-feu applicatif et protection contre les attaques par déni de service), certificats TLS gérés par Google.

> Pensez aux règles de pare-feu : les vérifications d'état et l'équilibreur contactent les VM depuis des plages Google documentées (leçon précédente). Sans règle d'autorisation, tous les backends apparaissent « non sains ».

## Concevoir pour la haute disponibilité

| Composant | Choix haute disponibilité |
|---|---|
| Calcul | MIG **régional** sur plusieurs zones, ou service régional (Cloud Run, GKE régional) |
| Base de données | Cloud SQL avec **haute disponibilité** (instance de secours dans une autre zone, bascule automatique) |
| Disques | disque persistant **régional** si une VM unique doit survivre à une zone |
| Fichiers | Cloud Storage **birégional** ou **multirégional** si nécessaire |
| Point d'entrée | équilibreur de charge avec vérifications d'état |
| Sauvegardes | automatiques, testées, conservées hors de la ressource protégée |

Et surtout : **testez**. Arrêtez une VM, simulez la perte d'une zone, restaurez une sauvegarde. Un plan de reprise jamais testé n'est qu'une hypothèse.

## À retenir

- La haute disponibilité supprime les points uniques de défaillance ; RTO et RPO fixent les objectifs.
- En série, les disponibilités se multiplient : le maillon le plus faible limite l'ensemble.
- Un MIG régional apporte autoréparation, autoscaling et répartition sur plusieurs zones ; les VM doivent être sans état.
- Les équilibreurs se choisissent par couche (application ou réseau), exposition (externe ou interne) et portée (global ou régional).
- Autorisez les plages des vérifications d'état dans le pare-feu, et testez vos scénarios de panne.

## Exercices

### Exercice 1 — Calcul de disponibilité

Avec les mêmes hypothèses que l'exemple, calculez la disponibilité de trois VM dans trois zones suivies d'une base à 0,999. Le gain par rapport à deux VM est-il important ?

```solution-python
def parallele(d, n):
    return 1 - (1 - d) ** n

trois = parallele(0.995, 3) * 0.999
deux = parallele(0.995, 2) * 0.999
print(f"{trois:.4%} contre {deux:.4%}")
# 99.9000% contre 99.8975% : le gain est minime, car la base (0,999) limite l'ensemble.
# Pour progresser, il faut rendre la base hautement disponible.
```

### Exercice 2 — Backends non sains

Un équilibreur d'application vient d'être créé devant un MIG ; tous les backends sont « non sains », mais `curl http://localhost/sante` répond correctement depuis chaque VM. Quelles causes vérifier ?

```solution-text
1. Le pare-feu : une règle doit autoriser tcp:80 depuis les plages des vérifications d'état
   (35.191.0.0/16 et 130.211.0.0/22) vers les VM (tag web ou compte de service).
2. Le port et le chemin de la vérification d'état (port 80, /sante) correspondent-ils au serveur ?
3. Le serveur écoute-t-il sur toutes les interfaces et pas seulement sur 127.0.0.1 ?
4. Le délai initial (--initial-delay) laisse-t-il le temps au script de démarrage de finir ?
```

### Exercice 3 — Fixer RTO et RPO

Pour le service de notes de SMK, le métier accepte 30 minutes d'interruption mais aucune perte de note validée de plus de 5 minutes. Traduisez en RTO/RPO et proposez des choix techniques pour la base.

```solution-text
RTO = 30 minutes ; RPO = 5 minutes.
- Cloud SQL avec haute disponibilité : bascule automatique sur une autre zone, généralement bien
  en deçà de 30 minutes, sans perte de transactions validées (réplication synchrone).
- Sauvegardes automatiques + récupération à un instant donné (PITR) pour revenir avant une
  erreur humaine, avec une granularité compatible avec le RPO.
- Exercice de restauration programmé pour vérifier que le RTO est tenable.
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Stockage et données
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Le stockage d'objets

**Cloud Storage** stocke des **objets** (fichiers de toute taille : images, exports CSV, sauvegardes, journaux) dans des **buckets**. Ce n'est pas un disque : on ne modifie pas un objet en place, on le remplace entièrement ; il n'y a pas de vrais dossiers, seulement des noms d'objets qui contiennent des `/` (`exports/2026/novembre.csv`).

| Notion | Détail |
|---|---|
| **Bucket** | conteneur d'objets ; son nom est **unique au monde** et visible dans les URL |
| **Objet** | données + métadonnées (type de contenu, date, métadonnées personnalisées) |
| **Emplacement** | **région**, **birégion** ou **multirégion**, choisi à la création, définitif |
| **Classe de stockage** | compromis entre coût de stockage et coût d'accès |

```bash
gcloud storage buckets create gs://smk-notes-exports \
  --project=mon-projet-exemple \
  --location=europe-west1 \
  --default-storage-class=STANDARD \
  --uniform-bucket-level-access \
  --public-access-prevention

gcloud storage cp releve-2026-11.csv gs://smk-notes-exports/exports/
gcloud storage ls --long gs://smk-notes-exports/exports/
```

> N'utilisez pas d'informations sensibles dans les noms de buckets ou d'objets : ils peuvent apparaître dans des URL, des journaux ou des messages d'erreur.

## Les classes de stockage

| Classe | Usage typique | Durée minimale de stockage facturée |
|---|---|---|
| **Standard** | données consultées souvent : site, fichiers d'application | aucune |
| **Nearline** | consultées environ une fois par mois au plus | 30 jours |
| **Coldline** | consultées environ une fois par trimestre au plus | 90 jours |
| **Archive** | conservées longtemps, rarement relues : archives légales | 365 jours |

Plus la classe est « froide », moins le stockage coûte, mais plus la lecture coûte (frais de récupération) et plus la durée minimale est longue : supprimer un objet Coldline au bout de 10 jours est facturé comme s'il était resté 90 jours. Toutes les classes offrent un accès immédiat (en millisecondes) : ce n'est pas une bande magnétique. Les durées minimales ci-dessus sont celles en vigueur au moment de la rédaction ; vérifiez-les, ainsi que les tarifs.

L'option **Autoclass** peut déplacer automatiquement les objets entre classes selon leur usage réel, si vous ne connaissez pas à l'avance les schémas d'accès.

## La gestion du cycle de vie

Une **configuration de cycle de vie** applique automatiquement des actions aux objets selon des conditions : changer de classe après un certain âge, supprimer après un an, supprimer les anciennes versions…

```json
{
  "lifecycle": {
    "rule": [
      {
        "action": {"type": "SetStorageClass", "storageClass": "NEARLINE"},
        "condition": {"age": 30, "matchesStorageClass": ["STANDARD"]}
      },
      {
        "action": {"type": "SetStorageClass", "storageClass": "COLDLINE"},
        "condition": {"age": 90, "matchesStorageClass": ["NEARLINE"]}
      },
      {
        "action": {"type": "Delete"},
        "condition": {"age": 365}
      }
    ]
  }
}
```

```bash
gcloud storage buckets update gs://smk-notes-exports --lifecycle-file=cycle-de-vie.json
gcloud storage buckets describe gs://smk-notes-exports --format="json(lifecycle_config)"
```

L'**âge** se compte depuis la **création** de l'objet, pas depuis son dernier changement de classe. Les actions sont appliquées de façon asynchrone, parfois avec un délai. Pour bien comprendre ces règles, on peut les simuler en Python sur quelques objets fictifs :

```python
import json

config = json.loads('''
{
  "lifecycle": {
    "rule": [
      {"action": {"type": "SetStorageClass", "storageClass": "NEARLINE"},
       "condition": {"age": 30, "matchesStorageClass": ["STANDARD"]}},
      {"action": {"type": "SetStorageClass", "storageClass": "COLDLINE"},
       "condition": {"age": 90, "matchesStorageClass": ["NEARLINE"]}},
      {"action": {"type": "Delete"},
       "condition": {"age": 365}}
    ]
  }
}
''')

def action_pour(classe, age, regles):
    '''Version simplifiée : Delete l'emporte sur un changement de classe.'''
    retenues = []
    for r in regles:
        c = r["condition"]
        if age >= c.get("age", 0) and classe in c.get("matchesStorageClass", [classe]):
            retenues.append(r["action"])
    if any(a["type"] == "Delete" for a in retenues):
        return "supprimer"
    if retenues:
        return "passer en " + retenues[0]["storageClass"]
    return "rien"

regles = config["lifecycle"]["rule"]
for nom, classe, age in [("releve-2026-11.csv", "STANDARD", 12),
                         ("releve-2026-09.csv", "STANDARD", 75),
                         ("releve-2026-03.csv", "NEARLINE", 260),
                         ("releve-2025-06.csv", "COLDLINE", 520)]:
    print(f"{nom} ({classe}, {age} j) : {action_pour(classe, age, regles)}")
```

```text
releve-2026-11.csv (STANDARD, 12 j) : rien
releve-2026-09.csv (STANDARD, 75 j) : passer en NEARLINE
releve-2026-03.csv (NEARLINE, 260 j) : passer en COLDLINE
releve-2025-06.csv (COLDLINE, 520 j) : supprimer
```

Ce simulateur est volontairement simplifié (il ne gère que `age` et `matchesStorageClass`) ; le service réel prend en charge d'autres conditions, comme le nombre de versions plus récentes ou la date de création.

## Protéger les données : versions et rétention

- La **gestion des versions des objets** (*Object Versioning*) conserve l'ancienne version quand un objet est remplacé ou supprimé : protection contre les erreurs, à combiner avec une règle de cycle de vie qui supprime les versions anciennes (sinon elles s'accumulent et sont facturées).
- La **suppression réversible** (*soft delete*) garde les objets supprimés pendant une durée configurable.
- Une **règle de conservation** (*retention policy*) interdit de supprimer ou de remplacer un objet avant une durée donnée ; **verrouillée**, elle ne peut plus être raccourcie, même par un administrateur (archives légales).

## Contrôler l'accès : accès uniforme et accès public

Deux systèmes d'autorisation coexistent historiquement : IAM (au niveau du bucket) et les **ACL** (listes de contrôle d'accès, objet par objet). L'**accès uniforme au niveau du bucket** (*uniform bucket-level access*) désactive les ACL : seules les politiques IAM s'appliquent. C'est beaucoup plus simple à auditer, c'est le choix recommandé.

La **prévention de l'accès public** (*public access prevention*) interdit d'accorder un accès à `allUsers` ou `allAuthenticatedUsers` sur le bucket et ses objets, même par erreur. Elle peut être imposée à toute l'organisation par la contrainte `storage.publicAccessPrevention` (module 2).

```bash
gcloud storage buckets update gs://smk-notes-exports \
  --uniform-bucket-level-access --public-access-prevention

gcloud storage buckets add-iam-policy-binding gs://smk-notes-exports \
  --member="serviceAccount:reporting@mon-projet-exemple.iam.gserviceaccount.com" \
  --role="roles/storage.objectViewer"
```

Pour un site web public, utilisez un **bucket dédié** contenant uniquement des fichiers publics, idéalement derrière un équilibreur de charge avec Cloud CDN, jamais un bucket qui mélange contenu public et privé.

## Les URL signées

Comment permettre à un étudiant de télécharger **son** relevé de notes sans lui donner de compte Google Cloud ni rendre le bucket public ? Avec une **URL signée** : une URL qui donne un accès **limité dans le temps** (7 jours au maximum avec la signature V4) à **un** objet, pour **une** méthode (lecture ou dépôt).

```bash
# Exemple : signer avec l'identité d'un compte de service, sans fichier de clé
gcloud storage sign-url gs://smk-notes-exports/exports/releve-amina.pdf \
  --duration=15m \
  --impersonate-service-account=signature-urls@mon-projet-exemple.iam.gserviceaccount.com
```

En pratique, l'application génère ces URL avec une bibliothèque cliente, en signant au nom de son compte de service (qui doit avoir le droit de signer pour lui-même, via `roles/iam.serviceAccountTokenCreator`). Toute personne qui possède l'URL peut l'utiliser pendant sa durée de validité : choisissez des durées courtes et ne journalisez pas les URL complètes.

## À retenir

- Cloud Storage stocke des objets dans des buckets au nom unique au monde ; l'emplacement est définitif.
- Classes Standard, Nearline, Coldline, Archive : plus froid = stockage moins cher mais lecture plus chère et durée minimale plus longue.
- Le cycle de vie automatise changements de classe et suppressions ; l'âge part de la création de l'objet.
- Activez l'accès uniforme au niveau du bucket et la prévention de l'accès public.
- Les URL signées donnent un accès temporaire à un objet précis, sans rendre le bucket public.

## Exercices

### Exercice 1 — Choisir une classe

Choisissez une classe pour : (a) les images affichées sur le site toute la journée ; (b) les sauvegardes mensuelles d'une base, relues seulement en cas d'incident, conservées un an ; (c) des archives comptables conservées dix ans et presque jamais relues.

```solution-text
(a) Standard : accès fréquent, aucune durée minimale.
(b) Coldline (ou Nearline si les restaurations sont plus fréquentes) : rarement lues, conservées
    bien au-delà de la durée minimale.
(c) Archive : stockage le moins cher, durée minimale d'un an largement dépassée ; éventuellement
    avec une règle de conservation verrouillée si la loi l'exige.
```

### Exercice 2 — Règle de cycle de vie

Écrivez une configuration de cycle de vie qui supprime les versions non actuelles d'un objet lorsqu'il existe au moins 3 versions plus récentes.

```solution-json
{
  "lifecycle": {
    "rule": [
      {
        "action": {"type": "Delete"},
        "condition": {"isLive": false, "numNewerVersions": 3}
      }
    ]
  }
}
```

### Exercice 3 — Partager un fichier en sécurité

Un formateur demande de rendre public le bucket `smk-notes-exports` « juste une heure » pour qu'un étudiant récupère son relevé. Que proposez-vous et pourquoi ?

```solution-text
Refuser l'accès public : il exposerait TOUS les relevés de tous les étudiants, et la prévention
de l'accès public l'interdit d'ailleurs. Générer une URL signée pour le seul fichier de
l'étudiant, valable quelques minutes, en lecture (GET). L'étudiant n'a besoin d'aucun compte
Google Cloud et l'accès expire de lui-même.
```
"""

M4_L2 = r"""
## Pourquoi une base managée ?

Installer PostgreSQL sur une VM est possible, mais il faut alors gérer soi-même les correctifs, les sauvegardes, la réplication, la bascule en cas de panne, la surveillance du disque… Une **base managée** confie ces tâches au fournisseur : vous gardez la responsabilité du schéma, des requêtes, des accès et des données.

Google Cloud propose plusieurs bases managées. Ce tableau donne une première orientation :

| Besoin | Service |
|---|---|
| Base relationnelle classique (PostgreSQL, MySQL, SQL Server) | **Cloud SQL** |
| Base relationnelle compatible PostgreSQL, très performante | AlloyDB |
| Base relationnelle distribuée mondialement, très grande échelle | Spanner |
| Documents JSON, applications web et mobiles, serverless | **Firestore** |
| Très gros volumes clé-valeur, séries temporelles | Bigtable |
| Cache en mémoire (Redis, Memcached) | Memorystore |
| Analyse de gros volumes en SQL (entrepôt de données) | **BigQuery** (leçon suivante) |

Cette leçon détaille Cloud SQL et Firestore, les deux plus courants pour une application.

## Cloud SQL

**Cloud SQL** fournit des instances **MySQL**, **PostgreSQL** ou **SQL Server** managées. Vous choisissez la version du moteur, la taille de l'instance (vCPU, mémoire), le stockage, la région et les options de disponibilité.

```bash
# Exemple : instance PostgreSQL (version et taille à choisir dans les listes actuelles)
gcloud sql instances create smk-pg \
  --project=mon-projet-exemple \
  --database-version=POSTGRES_16 \
  --region=europe-west1 \
  --tier="$TAILLE_INSTANCE" \
  --availability-type=REGIONAL \
  --backup-start-time=02:00 \
  --enable-point-in-time-recovery \
  --storage-auto-increase \
  --deletion-protection

gcloud sql databases create notes --instance=smk-pg
```

- `--availability-type=REGIONAL` active la **haute disponibilité** : une instance de secours est maintenue dans une autre zone, avec une réplication **synchrone** du stockage. En cas de panne de la zone principale, Cloud SQL **bascule automatiquement** ; l'adresse de connexion reste la même ;
- les **sauvegardes automatiques** et la **récupération à un instant donné** (PITR) permettent de revenir à l'état d'une minute précise, par exemple juste avant un `DELETE` malheureux ;
- `--deletion-protection` empêche la suppression accidentelle de l'instance.

Ne confondez pas haute disponibilité et **réplicas en lecture** :

| | Instance de secours (HA) | Réplica en lecture |
|---|---|---|
| But | survivre à une panne de zone | répartir les lectures, rapprocher les données |
| Réplication | synchrone | asynchrone (léger retard possible) |
| Accepte des requêtes ? | non, en attente | oui, en lecture seule |

## Se connecter à Cloud SQL en sécurité

La connexion est le point délicat. Les options, de la plus simple à la plus isolée :

| Méthode | Principe |
|---|---|
| **Connecteurs Cloud SQL** (Cloud SQL Auth Proxy, bibliothèques de connexion) | connexion chiffrée et autorisée par IAM (`roles/cloudsql.client`), sans liste d'adresses IP autorisées |
| Intégration **Cloud Run** | Cloud Run monte un socket Unix `/cloudsql/PROJET:REGION:INSTANCE` géré par la plateforme |
| **IP privée** | l'instance n'a qu'une adresse dans votre VPC (accès aux services privés) ; aucune exposition à Internet |

Le **nom de connexion** de l'instance a la forme `PROJET:REGION:INSTANCE`, par exemple `mon-projet-exemple:europe-west1:smk-pg`.

```bash
# Sur votre poste : le proxy ouvre un port local chiffré vers l'instance
# (vos ADC doivent avoir roles/cloudsql.client)
cloud-sql-proxy mon-projet-exemple:europe-west1:smk-pg --port=5432
# Dans un autre terminal :
psql "host=127.0.0.1 port=5432 dbname=notes user=app"
```

> N'ajoutez jamais `0.0.0.0/0` aux réseaux autorisés d'une instance à IP publique. Sans réseau autorisé, l'IP publique n'est utilisable que par les connecteurs, qui vérifient l'identité IAM.

Côté identifiants de base : stockez le mot de passe dans **Secret Manager**, ou utilisez l'**authentification IAM de la base**, qui permet à un compte de service de se connecter sans mot de passe (selon le moteur et la configuration). Dans l'application, utilisez toujours des **requêtes paramétrées**.

## Firestore

**Firestore** est une base **NoSQL orientée documents**, entièrement serverless : pas d'instance à dimensionner, facturation à l'usage (lectures, écritures, stockage).

- Les données sont des **documents** (des ensembles de champs, proches du JSON), rangés dans des **collections** ;
- un document peut contenir des **sous-collections** ;
- les requêtes s'appuient sur des **index** : simples créés automatiquement, composites à déclarer ;
- les applications web et mobiles peuvent y accéder directement, protégées par des **règles de sécurité** Firestore ; les serveurs y accèdent avec IAM ;
- il existe deux modes : **mode natif** (recommandé pour les nouvelles applications) et **mode Datastore** (compatibilité avec l'ancien service).

Voici à quoi pourrait ressembler un document de la collection `etudiants`, avec une sous-collection `inscriptions` (représentation JSON illustrative) :

```json
{
  "collection": "etudiants",
  "id": "amina-benali",
  "champs": {
    "prenom": "Amina",
    "ville": "Paris",
    "email": "amina@exemple.fr",
    "competences": ["python", "sql"]
  },
  "sous_collections": {
    "inscriptions": [
      {"id": "python-debutant", "champs": {"note": 16, "statut": "terminee"}},
      {"id": "gcp", "champs": {"statut": "en_cours"}}
    ]
  }
}
```

```bash
# Créer la base Firestore (mode natif) du projet, dans une région choisie
gcloud firestore databases create --location=europe-west1
```

## Cloud SQL ou Firestore ?

| Critère | Cloud SQL | Firestore |
|---|---|---|
| Modèle | tables, schéma, jointures, SQL | documents, schéma souple, pas de jointure |
| Transactions | complètes (ACID) | transactions possibles, sur un périmètre plus limité |
| Dimensionnement | une instance à choisir et à payer en continu | serverless, à l'usage |
| Accès direct depuis un navigateur/mobile | non (passer par une API) | oui, avec règles de sécurité |
| Idéal pour | données relationnelles, rapports, intégrité forte | profils, catalogues, applications temps réel |

La formation SQL de SMK Academy vous sera directement utile avec Cloud SQL ; la formation MongoDB, pour raisonner en documents avec Firestore.

## À retenir

- Une base managée délègue correctifs, sauvegardes et bascule ; vous restez responsable du schéma, des accès et des données.
- Cloud SQL : MySQL, PostgreSQL, SQL Server ; haute disponibilité régionale avec bascule automatique ; sauvegardes et PITR.
- La haute disponibilité (secours synchrone) n'est pas un réplica en lecture (asynchrone).
- Connectez-vous via les connecteurs Cloud SQL ou une IP privée ; jamais de réseau autorisé `0.0.0.0/0`.
- Firestore : documents et collections, serverless, règles de sécurité pour les accès directs.

## Exercices

### Exercice 1 — Choisir une base

Quel service proposez-vous pour : (a) le catalogue de formations et les inscriptions, avec des rapports par jointure ; (b) les préférences d'affichage de chaque utilisateur d'une application mobile, synchronisées en temps réel ; (c) un cache de sessions ?

```solution-text
(a) Cloud SQL (PostgreSQL ou MySQL) : données relationnelles, jointures, intégrité.
(b) Firestore : documents par utilisateur, accès direct depuis le mobile avec des règles de
    sécurité, synchronisation en temps réel.
(c) Memorystore (Redis) : cache en mémoire, très faible latence.
```

### Exercice 2 — HA ou réplica ?

L'équipe veut que la base survive à la perte d'une zone **et** décharger l'instance principale des requêtes de reporting. Que configurez-vous ?

```solution-text
- Haute disponibilité (--availability-type=REGIONAL) pour la survie à la perte d'une zone :
  instance de secours synchrone, bascule automatique.
- Un réplica en lecture pour le reporting : il accepte les requêtes en lecture seule. Les
  rapports doivent tolérer un léger retard de réplication.
Les deux sont complémentaires ; le réplica ne remplace pas la haute disponibilité.
```

### Exercice 3 — Connexion sécurisée

Un développeur propose d'ajouter son adresse IP domestique, puis `0.0.0.0/0` « pour simplifier », aux réseaux autorisés de l'instance. Que lui recommandez-vous ?

```solution-text
Ne pas ouvrir l'instance à Internet. Utiliser le Cloud SQL Auth Proxy (ou un connecteur) depuis
son poste : la connexion est chiffrée et autorisée par son identité IAM (roles/cloudsql.client),
sans liste d'IP. En production, préférer l'IP privée ou l'intégration Cloud SQL de Cloud Run.
Le mot de passe de la base reste dans Secret Manager.
```
"""

M4_L3 = r"""
## BigQuery : un entrepôt de données serverless

**BigQuery** est l'entrepôt de données (*data warehouse*) de Google Cloud. Il sert à **analyser** de gros volumes de données avec SQL : des millions ou des milliards de lignes, en quelques secondes, sans serveur à gérer.

Ce n'est pas une base pour une application transactionnelle (une inscription, une mise à jour de note à la fois) : c'est le rôle de Cloud SQL. BigQuery répond à des questions analytiques : « combien d'étudiants ont terminé chaque formation, par mois, sur trois ans ? »

| | Cloud SQL | BigQuery |
|---|---|---|
| Usage | transactions de l'application (OLTP) | analyse (OLAP) |
| Requête typique | lire ou modifier quelques lignes | agréger des millions de lignes |
| Stockage | par lignes | **en colonnes** |
| Infrastructure | une instance dimensionnée | serverless, calcul séparé du stockage |

Cette leçon est un **aperçu** : BigQuery mérite à lui seul une formation.

## Organisation : projets, jeux de données, tables

- Un **jeu de données** (*dataset*) regroupe des tables ; il a un **emplacement** (région ou multirégion comme `EU`) fixé à la création ;
- une **table** a un schéma (colonnes typées) ;
- les tables se désignent par `projet.jeu_de_donnees.table`, par exemple `mon-projet-exemple.analyses.evenements`.

```bash
bq --location=EU mk --dataset mon-projet-exemple:analyses
bq load --source_format=CSV --skip_leading_rows=1 --autodetect \
  analyses.inscriptions gs://smk-notes-exports/exports/inscriptions.csv
```

Les données arrivent par chargement de fichiers (depuis Cloud Storage), par flux en continu, par export d'autres services (journaux, facturation) ou sont lues sur place (tables externes).

## Interroger avec GoogleSQL

BigQuery utilise **GoogleSQL**, un dialecte SQL standard. Tout ce que vous savez de `SELECT`, `WHERE`, `GROUP BY` et des jointures s'applique.

```sql
SELECT
  formation_id,
  DATE_TRUNC(DATE(horodatage), MONTH) AS mois,
  COUNT(DISTINCT etudiant_id) AS etudiants_actifs
FROM `mon-projet-exemple.analyses.evenements`
WHERE evenement = 'lecon_terminee'
  AND DATE(horodatage) >= '2026-01-01'
GROUP BY formation_id, mois
ORDER BY mois, formation_id;
```

Notez les **accents graves** autour du nom complet de la table : ils sont nécessaires car l'ID du projet contient des tirets.

## Comprendre le coût d'une requête

BigQuery propose deux grands modèles de facturation du calcul, dont les détails et les tarifs évoluent :

- **à la demande** : facturé selon le **volume de données lues** par chaque requête ;
- **en capacité** : vous réservez une capacité de calcul (des *slots*) pour une durée.

Le stockage est facturé à part. Dans le modèle à la demande, réduire les octets lus réduit directement le coût. Comme le stockage est **en colonnes**, une requête ne lit que les colonnes qu'elle mentionne. Le calcul suivant, sur une table fictive, montre l'effet de `SELECT *` et du partitionnement :

```python
# Table fictive de 50 millions de lignes ; taille moyenne de chaque colonne, en octets
taille_colonne = {"etudiant_id": 8, "formation_id": 8, "horodatage": 8,
                  "evenement": 20, "page": 60, "agent_utilisateur": 180}
lignes = 50_000_000

def lisible(octets):
    if octets >= 10**9:
        return f"{octets / 10**9:.1f} Go"
    return f"{octets / 10**6:.0f} Mo"

tout = sum(taille_colonne.values()) * lignes
utile = (taille_colonne["formation_id"] + taille_colonne["evenement"]) * lignes
print("SELECT *                 :", lisible(tout))
print("2 colonnes               :", lisible(utile))
# Table partitionnée par jour : la requête ne lit que 7 partitions sur 365
print("2 colonnes, 7 j sur 365  :", lisible(utile * 7 / 365))
```

```text
SELECT *                 : 14.2 Go
2 colonnes               : 1.4 Go
2 colonnes, 7 j sur 365  : 27 Mo
```

Attention : `LIMIT 10` ne réduit pas les octets lus d'une requête `SELECT *` : toutes les colonnes sont tout de même parcourues. Utilisez l'aperçu de table de la console pour regarder quelques lignes gratuitement.

## Partitionnement et clustering

- Une table **partitionnée** est découpée, en général par date (une partition par jour). Une requête qui filtre sur la colonne de partition ne lit que les partitions concernées ;
- le **clustering** trie les données au sein des partitions selon une ou plusieurs colonnes, ce qui réduit encore les données lues lors des filtres sur ces colonnes.

```sql
CREATE TABLE `mon-projet-exemple.analyses.evenements`
(
  etudiant_id INT64,
  formation_id INT64,
  horodatage TIMESTAMP,
  evenement STRING,
  page STRING
)
PARTITION BY DATE(horodatage)
CLUSTER BY formation_id, evenement
OPTIONS (require_partition_filter = TRUE);
```

`require_partition_filter` refuse toute requête qui ne filtre pas sur la date : un excellent garde-fou contre les requêtes qui parcourent toute la table.

## Estimer avant d'exécuter

```bash
# Simulation : affiche le volume qui serait lu, sans exécuter ni facturer la requête
bq query --use_legacy_sql=false --dry_run \
  'SELECT formation_id, evenement FROM `mon-projet-exemple.analyses.evenements`
   WHERE DATE(horodatage) BETWEEN "2026-11-01" AND "2026-11-07"'

# Garde-fou : la requête échoue si elle devait lire plus que la limite (en octets)
bq query --use_legacy_sql=false --maximum_bytes_billed=1000000000 '…'
```

La console affiche aussi l'estimation en haut à droite de l'éditeur, avant l'exécution. Combinez-la avec un **budget** et, en modèle à la demande, avec des quotas personnalisés de volume de requêtes par jour.

## Autour de BigQuery

- **Export de la facturation** : la facturation Cloud peut être exportée dans BigQuery pour analyser vos coûts en SQL (module 1) ;
- **récepteurs de journaux** : Cloud Logging peut y envoyer des journaux (module 5) ;
- **BigQuery ML** : entraîner certains modèles d'apprentissage automatique en SQL ;
- **Looker Studio** et d'autres outils de visualisation se connectent à BigQuery pour les tableaux de bord ;
- **contrôle d'accès** : IAM au niveau du projet, du jeu de données ou de la table (`roles/bigquery.dataViewer`, `roles/bigquery.jobUser` pour lancer des requêtes), et même au niveau des lignes et des colonnes.

## À retenir

- BigQuery est un entrepôt de données serverless pour l'analyse en SQL, pas une base transactionnelle.
- Organisation : projet → jeu de données (avec un emplacement) → table.
- À la demande, le coût dépend des octets lus : évitez `SELECT *`, `LIMIT` ne réduit pas la lecture.
- Partitionnement (par date) et clustering réduisent les données lues ; `require_partition_filter` sert de garde-fou.
- `--dry_run` estime le volume ; `--maximum_bytes_billed` plafonne une requête.

## Exercices

### Exercice 1 — Optimiser une requête

Cette requête tourne chaque matin sur la table `evenements` partitionnée par jour. Réécrivez-la pour lire le moins de données possible.

```sql
SELECT * FROM `mon-projet-exemple.analyses.evenements`
WHERE evenement = 'inscription'
LIMIT 100;
```

```solution-sql
-- Ne lire que les colonnes utiles et seulement la partition de la veille.
SELECT etudiant_id, formation_id, horodatage
FROM `mon-projet-exemple.analyses.evenements`
WHERE DATE(horodatage) = DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY)
  AND evenement = 'inscription';
-- LIMIT ne réduisait pas les octets lus ; le filtre sur la partition, si.
```

### Exercice 2 — OLTP ou OLAP ?

Pour chaque besoin, choisissez Cloud SQL ou BigQuery : (a) enregistrer la note d'un quiz dès que l'étudiant le termine ; (b) calculer le taux de réussite par formation sur trois ans d'historique ; (c) analyser les coûts Google Cloud par étiquette.

```solution-text
(a) Cloud SQL : écriture transactionnelle d'une ligne, en temps réel, par l'application.
(b) BigQuery : agrégation analytique sur un gros historique.
(c) BigQuery : grâce à l'export de la facturation, interrogeable en SQL par étiquette.
```

### Exercice 3 — Estimer le gain

Avec le calcul Python de la leçon, combien d'octets lirait une requête sur les colonnes `etudiant_id` et `horodatage`, limitée à 30 jours sur 365 ?

```solution-python
lignes = 50_000_000
octets = (8 + 8) * lignes * 30 / 365
print(f"{octets / 10**6:.0f} Mo")
# 66 Mo, contre 14.2 Go pour SELECT * sur toute la table.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Applications, exploitation et mini-projet
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Cloud Run : des conteneurs sans serveur

**Cloud Run** exécute des **conteneurs** sans que vous gériez de serveur ni de cluster. Vous fournissez une image ; Cloud Run la démarre à la demande, ajoute des instances quand le trafic augmente et peut redescendre à **zéro instance** quand il n'y a plus de requêtes. Le service est **régional** : Google répartit les instances dans les zones de la région.

Deux types de ressources :

| Ressource | Pour quoi faire | Exemple |
|---|---|---|
| **Service** | répondre à des requêtes HTTP (API, site, webhook) | l'API notes |
| **Job** | exécuter un traitement jusqu'à la fin, puis s'arrêter | export nocturne des relevés |

## Le contrat du conteneur

Pour fonctionner sur Cloud Run, un conteneur de service doit respecter quelques règles simples :

- écouter les requêtes HTTP sur le port fourni par la variable d'environnement **`PORT`** (8080 par défaut) ;
- être **sans état** : une instance peut être arrêtée à tout moment ; tout ce qui doit durer va dans une base, Cloud Storage ou un cache ;
- démarrer rapidement : le premier appel après un passage à zéro subit un **démarrage à froid** (*cold start*) ;
- écrire ses journaux sur la **sortie standard** et la sortie d'erreur : Cloud Logging les collecte automatiquement.

Une image construite dans la formation Docker de SMK Academy convient, si elle respecte ce contrat.

## Déployer un service

```bash
gcloud run deploy api-notes \
  --image=europe-west1-docker.pkg.dev/mon-projet-exemple/smk/api-notes:1.0 \
  --region=europe-west1 \
  --service-account=api-notes@mon-projet-exemple.iam.gserviceaccount.com \
  --no-allow-unauthenticated \
  --ingress=all \
  --min-instances=0 --max-instances=3 \
  --cpu=1 --memory=512Mi \
  --set-env-vars=DB_NAME=notes \
  --set-secrets=DB_PASSWORD=db-password:latest \
  --labels=env=dev,application=notes
```

| Option | Effet |
|---|---|
| `--service-account` | identité du service (compte dédié, module 2) |
| `--no-allow-unauthenticated` | seuls les principaux ayant `roles/run.invoker` peuvent appeler le service |
| `--ingress` | d'où le service est joignable : `all`, `internal`, `internal-and-cloud-load-balancing` |
| `--min-instances` / `--max-instances` | instances gardées chaudes / plafond (qui borne aussi les coûts et la charge sur la base) |
| `--set-secrets` | injecte un secret de Secret Manager comme variable d'environnement (ou comme fichier monté) |

Chaque déploiement crée une **révision** immuable. Vous pouvez répartir le trafic entre révisions pour un déploiement progressif (*canary*) et revenir en arrière instantanément :

```bash
gcloud run deploy api-notes --image=…/api-notes:1.1 --region=europe-west1 --no-traffic --tag=candidate
gcloud run services update-traffic api-notes --region=europe-west1 --to-tags=candidate=10
gcloud run services update-traffic api-notes --region=europe-west1 --to-latest
```

Le service peut aussi se décrire en **YAML** (format dérivé de Knative), pratique pour le versionner :

```yaml
apiVersion: serving.knative.dev/v1
kind: Service
metadata:
  name: api-notes
  labels:
    application: notes
  annotations:
    run.googleapis.com/ingress: all
spec:
  template:
    metadata:
      annotations:
        autoscaling.knative.dev/minScale: "0"
        autoscaling.knative.dev/maxScale: "3"
    spec:
      serviceAccountName: api-notes@mon-projet-exemple.iam.gserviceaccount.com
      containerConcurrency: 80
      timeoutSeconds: 60
      containers:
        - image: europe-west1-docker.pkg.dev/mon-projet-exemple/smk/api-notes:1.0
          ports:
            - containerPort: 8080
          env:
            - name: DB_NAME
              value: notes
          resources:
            limits:
              cpu: "1"
              memory: 512Mi
```

```bash
gcloud run services replace service.yaml --region=europe-west1
```

`containerConcurrency` fixe le nombre maximal de requêtes traitées **simultanément** par une instance : contrairement à certaines plateformes de fonctions, une instance Cloud Run sert plusieurs requêtes en parallèle.

## Les jobs Cloud Run

```bash
gcloud run jobs create export-releves \
  --image=europe-west1-docker.pkg.dev/mon-projet-exemple/smk/export:1.0 \
  --region=europe-west1 \
  --service-account=job-exports@mon-projet-exemple.iam.gserviceaccount.com \
  --tasks=1 --max-retries=2

gcloud run jobs execute export-releves --region=europe-west1
```

Pour une exécution planifiée (chaque nuit), on déclenche le job avec **Cloud Scheduler**.

## Cloud Run functions

**Cloud Run functions** (le service longtemps appelé **Cloud Functions** ; la documentation et la console peuvent employer l'un ou l'autre nom) déploie une **fonction** : quelques lignes de code dans un langage pris en charge, sans écrire de Dockerfile. La plateforme construit le conteneur pour vous. Une fonction est déclenchée :

- par une requête **HTTP** ;
- par un **événement**, via Eventarc : nouvel objet dans un bucket, message Pub/Sub, entrée de journal d'audit…

```python
# main.py : fonction HTTP avec le Functions Framework de Google (exemple non exécuté ici)
import functions_framework


@functions_framework.http
def saluer(request):
    nom = request.args.get("nom", "inconnu")
    return f"Bonjour {nom} !"
```

```bash
# Exemple : le nom de l'environnement d'exécution (runtime) évolue,
# consultez la liste actuelle avec : gcloud functions runtimes list --region=europe-west1
gcloud functions deploy saluer \
  --gen2 --region=europe-west1 --runtime="$RUNTIME_PYTHON" \
  --source=. --entry-point=saluer --trigger-http \
  --service-account=fn-saluer@mon-projet-exemple.iam.gserviceaccount.com \
  --no-allow-unauthenticated
```

Fonction ou service ? Une fonction convient à une petite logique déclenchée par un événement (redimensionner une image déposée, réagir à une alerte de budget). Dès que le code grossit, qu'il faut un framework web ou des dépendances système, un service Cloud Run à partir d'une image est plus souple.

## Artifact Registry et Cloud Build

**Artifact Registry** stocke vos **images de conteneurs** (et d'autres paquets : Maven, npm, Python…). Il remplace l'ancien Container Registry. Une image s'y désigne par `REGION-docker.pkg.dev/PROJET/DEPOT/IMAGE:ETIQUETTE`.

```bash
gcloud artifacts repositories create smk \
  --repository-format=docker --location=europe-west1 \
  --description="Images de l'organisme SMK"

# Option 1 : construire dans le cloud avec Cloud Build (aucun Docker local nécessaire)
gcloud builds submit --tag=europe-west1-docker.pkg.dev/mon-projet-exemple/smk/api-notes:1.0 .

# Option 2 : construire localement puis pousser
gcloud auth configure-docker europe-west1-docker.pkg.dev
docker push europe-west1-docker.pkg.dev/mon-projet-exemple/smk/api-notes:1.0
```

Bonnes pratiques : un dépôt dans la même région que les services qui l'utilisent, des étiquettes de version explicites (pas seulement `latest`), l'**analyse des vulnérabilités** proposée par Artifact Analysis, des règles de nettoyage des anciennes images, et l'accès en lecture limité aux identités qui déploient.

## GKE en aperçu

**Google Kubernetes Engine** (GKE) fournit des clusters **Kubernetes** managés. Il convient quand vous avez besoin de toute la puissance de Kubernetes : nombreux services, contrôle fin du réseau, charges avec état, écosystème d'outils (la formation Kubernetes de SMK Academy en présente les concepts).

| Mode | Vous gérez | Google gère |
|---|---|---|
| **Autopilot** | vos charges de travail (manifestes) | plan de contrôle **et** nœuds, facturation par ressources des pods |
| **Standard** | les pools de nœuds (taille, type, mises à jour) | le plan de contrôle |

```bash
gcloud container clusters create-auto smk-autopilot --region=europe-west1
gcloud container clusters get-credentials smk-autopilot --region=europe-west1
kubectl get nodes
```

Côté identité, les pods utilisent la **fédération d'identité de charge de travail pour GKE** pour agir avec un compte de service, sans clé. Règle pratique : commencez par Cloud Run ; passez à GKE quand ses limites vous gênent réellement.

## À retenir

- Cloud Run exécute des conteneurs sans état, régionaux, qui peuvent passer à zéro ; services HTTP et jobs.
- Le conteneur écoute sur `$PORT`, journalise sur la sortie standard et ne garde aucun état local.
- Sécurité : compte de service dédié, `--no-allow-unauthenticated` et `roles/run.invoker`, secrets injectés depuis Secret Manager.
- Cloud Run functions pour de petites logiques événementielles ; Artifact Registry pour les images.
- GKE (Autopilot ou Standard) quand Kubernetes est vraiment nécessaire.

## Exercices

### Exercice 1 — Diagnostiquer un déploiement

Le déploiement d'une image échoue : la révision ne démarre pas et les journaux indiquent que le conteneur écoute sur `127.0.0.1:5000`. Quelle est la cause et comment corriger ?

```solution-text
Cloud Run envoie les requêtes sur le port indiqué par la variable PORT (8080 par défaut) et sur
toutes les interfaces. Le serveur doit écouter sur 0.0.0.0 et sur le port $PORT, par exemple
gunicorn --bind "0.0.0.0:${PORT}" … Sinon, la vérification de démarrage échoue et la révision
n'est jamais prête.
```

### Exercice 2 — Appeler un service privé

Le service `api-notes` est déployé avec `--no-allow-unauthenticated`. Comment le groupe `testeurs@exemple.fr` peut-il l'appeler avec curl ?

```solution-bash
# 1. Autoriser le groupe à invoquer CE service
gcloud run services add-iam-policy-binding api-notes --region=europe-west1 \
  --member="group:testeurs@exemple.fr" --role="roles/run.invoker"

# 2. Chaque testeur présente un jeton d'identité (OIDC) de son compte
URL=$(gcloud run services describe api-notes --region=europe-west1 --format="value(status.url)")
curl -H "Authorization: Bearer $(gcloud auth print-identity-token)" "$URL/sante"
```

### Exercice 3 — Choisir la plateforme

Choisissez entre Cloud Run (service ou job), Cloud Run functions et GKE : (a) créer une miniature à chaque dépôt d'image dans un bucket ; (b) une API REST de quelques routes, au trafic irrégulier ; (c) quarante microservices avec un maillage de services et des opérateurs Kubernetes ; (d) un calcul de statistiques chaque nuit.

```solution-text
(a) Cloud Run functions déclenchée par l'événement de création d'objet (via Eventarc).
(b) Service Cloud Run : passage à zéro quand il n'y a pas de trafic, mise à l'échelle automatique.
(c) GKE : ce niveau de complexité et l'écosystème Kubernetes justifient un cluster.
(d) Job Cloud Run déclenché par Cloud Scheduler.
```
"""

M5_L2 = r"""
## Observer ses applications

Une application en production doit pouvoir répondre à trois questions : **que se passe-t-il ?** (journaux), **comment se porte-t-elle ?** (métriques), **dois-je intervenir ?** (alertes). Google Cloud regroupe ces outils sous le nom **Google Cloud Observability** (anciennement *Stackdriver*, appellation encore présente dans de vieux articles) :

| Outil | Rôle |
|---|---|
| **Cloud Logging** | collecte, recherche, routage et conservation des journaux |
| **Cloud Monitoring** | métriques, tableaux de bord, tests de disponibilité, alertes |
| Error Reporting | regroupe les erreurs et exceptions des applications |
| Cloud Trace | suit le parcours et la latence d'une requête entre services |

## Cloud Logging

Les services managés (Cloud Run, Cloud SQL, équilibreurs…) envoient leurs journaux automatiquement. Sur Compute Engine, on installe l'**agent Ops** (*Ops Agent*) pour collecter les journaux et métriques du système et des applications.

Sur Cloud Run, une ligne écrite sur la sortie standard au **format JSON** devient un **journal structuré** : le champ `severity` fixe la gravité et `message` le texte principal ; les autres champs deviennent consultables et filtrables.

```python
import json

def journal(severite, message, **champs):
    '''Écrit une ligne JSON sur la sortie standard, comprise par Cloud Logging.'''
    print(json.dumps({"severity": severite, "message": message, **champs}, ensure_ascii=False))

journal("INFO", "Démarrage de l'API", port=8080)
journal("WARNING", "Requête lente", route="/notes", duree_ms=1840)
journal("ERROR", "Connexion à la base refusée", base="notes", tentative=3)
```

```text
{"severity": "INFO", "message": "Démarrage de l'API", "port": 8080}
{"severity": "WARNING", "message": "Requête lente", "route": "/notes", "duree_ms": 1840}
{"severity": "ERROR", "message": "Connexion à la base refusée", "base": "notes", "tentative": 3}
```

Ne journalisez jamais de secret, de mot de passe, de jeton ni de donnée personnelle inutile : les journaux sont lus par beaucoup de monde et conservés longtemps.

Le **langage de requête de journaux** permet de filtrer, dans l'**Explorateur de journaux** de la console ou en ligne de commande :

```bash
gcloud logging read \
  'resource.type="cloud_run_revision" AND resource.labels.service_name="api-notes" AND severity>=ERROR' \
  --project=mon-projet-exemple --freshness=1h --limit=20 \
  --format="table(timestamp, severity, jsonPayload.message)"
```

## Le routage des journaux

Tous les journaux passent par le **routeur de journaux** (*Log Router*), qui les dirige vers des destinations grâce à des **récepteurs** (*sinks*) :

- des **buckets de journaux** : `_Required` (journaux d'audit d'administration, conservation fixée par Google) et `_Default` (le reste, durée configurable), ou vos propres buckets ;
- **Cloud Storage** pour l'archivage longue durée ;
- **BigQuery** pour l'analyse en SQL ;
- **Pub/Sub** pour alimenter un outil externe (SIEM…).

```bash
# Envoyer les journaux d'erreur de Cloud Run dans un jeu de données BigQuery
gcloud logging sinks create erreurs-vers-bq \
  bigquery.googleapis.com/projects/mon-projet-exemple/datasets/journaux \
  --log-filter='resource.type="cloud_run_revision" AND severity>=ERROR'
```

La commande affiche l'identité du récepteur (un compte de service géré par Google) : il faut lui accorder le droit d'écrire dans la destination (`roles/bigquery.dataEditor` sur le jeu de données). Des **filtres d'exclusion** permettent d'écarter les journaux inutiles, dont le volume ingéré est facturé.

## Cloud Monitoring et les alertes

**Cloud Monitoring** collecte automatiquement des **métriques** des services : nombre de requêtes et latence de Cloud Run, CPU des VM, connexions de Cloud SQL… Vous pouvez créer des **tableaux de bord**, des **métriques basées sur les journaux** (compter les lignes correspondant à un filtre) et des **tests de disponibilité** (*uptime checks*) qui appellent votre URL depuis plusieurs endroits du monde.

Une **règle d'alerte** (*alerting policy*) combine :

1. une **condition** : une métrique, un seuil et une durée (« plus de 5 erreurs 5xx par minute pendant 5 minutes ») ;
2. des **canaux de notification** : e-mail, SMS, application mobile, Pub/Sub, outils de messagerie ou d'astreinte ;
3. une **documentation** : ce que doit faire la personne alertée.

Pour éviter la fatigue d'alerte, alertez sur les **symptômes** visibles par les utilisateurs (erreurs, latence) plutôt que sur chaque cause possible, et définissez des **objectifs de niveau de service** (SLO). Un SLO fixe un **budget d'erreurs** :

```python
objectif = 0.995          # objectif de disponibilité (SLO) : 99,5 % des requêtes réussies
requetes = 2_000_000      # requêtes sur 30 jours (fictif)
erreurs = 6_400           # réponses 5xx constatées

budget = round((1 - objectif) * requetes)
print("Budget d'erreurs        :", budget, "requêtes")
print("Erreurs constatées      :", erreurs)
print(f"Budget consommé         : {erreurs / budget:.0%}")
print("Disponibilité mesurée   :", f"{1 - erreurs / requetes:.2%}")
```

```text
Budget d'erreurs        : 10000 requêtes
Erreurs constatées      : 6400
Budget consommé         : 64%
Disponibilité mesurée   : 99.68%
```

Tant que le budget n'est pas épuisé, l'équipe peut livrer ; s'il l'est, elle donne la priorité à la fiabilité. Cloud Monitoring sait suivre un SLO et alerter sur la vitesse de consommation du budget.

## L'infrastructure as code avec Terraform

Créer des ressources à la main dans la console est rapide une fois, mais impossible à relire, à reproduire et à auditer. L'**infrastructure as code** (IaC) décrit l'infrastructure dans des fichiers texte, versionnés dans Git et revus comme du code.

**Terraform** (de HashiCorp) est l'outil d'IaC le plus répandu sur Google Cloud. Ses fichiers `.tf` sont écrits en **HCL** (*HashiCorp Configuration Language*). Google propose aussi **Infrastructure Manager**, un service managé qui exécute des configurations Terraform.

```hcl
terraform {
  required_version = ">= 1.5"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
  backend "gcs" {
    bucket = "mon-projet-exemple-tfstate"
    prefix = "formation"
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

variable "project_id" {
  type        = string
  description = "ID du projet Google Cloud"
}

variable "region" {
  type    = string
  default = "europe-west1"
}

resource "google_storage_bucket" "exports" {
  name                        = "${var.project_id}-exports"
  location                    = var.region
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  labels = {
    env         = "dev"
    application = "notes"
  }

  lifecycle_rule {
    condition {
      age = 365
    }
    action {
      type = "Delete"
    }
  }
}
```

> La contrainte de version du fournisseur (`~> 6.0`) est un exemple : utilisez la version majeure actuelle, après avoir lu son guide de mise à niveau, et figez-la pour que tout le monde obtienne le même comportement.

Le cycle de travail :

```bash
terraform init        # télécharge le fournisseur, configure l'état distant
terraform fmt         # met en forme les fichiers
terraform validate    # vérifie la syntaxe et la cohérence
terraform plan        # montre ce qui sera créé, modifié ou détruit — À LIRE
terraform apply       # applique après confirmation
terraform destroy     # détruit ce que la configuration a créé
```

Quelques points essentiels :

- **L'état** (*state*) mémorise la correspondance entre vos fichiers et les ressources réelles. Stockez-le dans un **bucket Cloud Storage** dédié, avec gestion des versions et accès restreint : il peut contenir des valeurs sensibles. Ne le commitez jamais dans Git ;
- **l'authentification** : Terraform utilise les ADC ; en équipe ou en CI, faites-lui usurper un compte de service de déploiement (attribut `impersonate_service_account` du fournisseur, ou fédération d'identité en CI) ;
- **les ressources IAM** existent en trois variantes, à ne pas confondre :

| Ressource | Comportement |
|---|---|
| `google_project_iam_member` | **ajoute** un membre à un rôle, sans toucher au reste : le choix le plus sûr |
| `google_project_iam_binding` | fixe **toute** la liste des membres d'un rôle : retire les membres non listés |
| `google_project_iam_policy` | remplace **toute** la politique du projet : peut retirer vos propres accès, à éviter |

- **pas de modification manuelle** des ressources gérées par Terraform : la différence (la *dérive*) serait annulée au prochain `apply`.

## À retenir

- Cloud Logging collecte et route les journaux ; écrivez des journaux structurés en JSON, sans secret.
- Les récepteurs envoient les journaux vers des buckets de journaux, Cloud Storage, BigQuery ou Pub/Sub.
- Cloud Monitoring : métriques, tableaux de bord, tests de disponibilité, règles d'alerte avec canaux de notification.
- Alertez sur les symptômes ; un SLO définit un budget d'erreurs.
- Terraform décrit l'infrastructure en HCL ; état dans un bucket protégé ; lisez toujours le `plan` ; préférez `iam_member`.

## Exercices

### Exercice 1 — Filtre de journaux

Écrivez un filtre de journaux qui affiche les journaux de gravité `WARNING` ou plus du service Cloud Run `api-notes` dont le champ structuré `route` vaut `/notes`.

```solution-text
resource.type="cloud_run_revision"
AND resource.labels.service_name="api-notes"
AND severity>=WARNING
AND jsonPayload.route="/notes"
```

### Exercice 2 — Concevoir une alerte

Proposez une règle d'alerte utile pour l'API notes : condition, durée, canal, documentation.

```solution-text
- Condition : nombre de requêtes Cloud Run du service api-notes de classe de réponse 5xx
  supérieur à un seuil (par exemple 5 par minute), pendant 5 minutes consécutives.
- Canal : l'adresse ou l'outil d'astreinte de l'équipe (pas la boîte personnelle d'une seule
  personne).
- Documentation : liens vers le tableau de bord et l'Explorateur de journaux filtré sur les
  erreurs, étapes de diagnostic (base joignable ? dernière révision déployée ?) et procédure de
  retour à la révision précédente.
On peut compléter par un test de disponibilité sur /sante et une alerte sur la latence.
```

### Exercice 3 — Corriger du Terraform

Un collègue a écrit ce code pour donner un rôle à un compte de service. Quel est le danger ?

```hcl
resource "google_project_iam_binding" "lecteurs_logs" {
  project = var.project_id
  role    = "roles/logging.viewer"
  members = ["serviceAccount:reporting@mon-projet-exemple.iam.gserviceaccount.com"]
}
```

```solution-hcl
# google_project_iam_binding est AUTORITAIRE pour le rôle : tous les autres membres qui avaient
# roles/logging.viewer sur le projet (accordés à la main ou par un autre module) seraient retirés.
# Utiliser la ressource additive :
resource "google_project_iam_member" "reporting_lecteur_logs" {
  project = var.project_id
  role    = "roles/logging.viewer"
  member  = "serviceAccount:reporting@mon-projet-exemple.iam.gserviceaccount.com"
}
```
"""

M5_L3 = r"""
## Objectif du mini-projet

Vous allez déployer l'**API notes** de l'organisme SMK sur Google Cloud, en mobilisant toute la formation :

un conteneur dans **Artifact Registry** exécuté par **Cloud Run**, une base **Cloud SQL**, un mot de passe dans **Secret Manager**, un **compte de service dédié**, une infrastructure décrite avec **Terraform**, puis journaux, alerte et **checklist sécurité/coûts**.

> Tout ce qui suit s'exécute dans **votre** projet de formation et peut engendrer des coûts. Créez d'abord un budget avec alertes (module 1), et terminez par le nettoyage. Aucune commande de cette leçon n'a été exécutée pendant la rédaction : les sorties montrées sont illustratives et les identifiants fictifs.

## Architecture

```text
appelants autorisés (roles/run.invoker) ──HTTPS──► Cloud Run « api-notes » (europe-west1)
  identité : compte de service api-notes
  ├── image        ◄── Artifact Registry « smk »
  ├── DB_PASSWORD  ◄── Secret Manager « db-password » (secretAccessor)
  └── /cloudsql    ──► Cloud SQL « smk-pg » (cloudsql.client)
État Terraform : bucket « …-tfstate » privé et versionné ; journaux et alertes : Cloud Observability
```

## Le contrat de l'API

Vous pouvez utiliser l'API de la formation Docker ou toute API qui respecte ce contrat (l'image `api-notes` est **fictive** dans cette leçon) :

| Élément | Valeur |
|---|---|
| Port | celui de la variable `PORT` (8080 par défaut), sur `0.0.0.0` |
| Base de données | `DB_HOST` (chemin du socket `/cloudsql/…`), `DB_NAME`, `DB_USER`, `DB_PASSWORD` |
| Routes | `GET /sante` renvoie `ok` sans toucher à la base ; `GET /notes` lit la base |
| Journaux | une ligne JSON par événement sur la sortie standard (`severity`, `message`) |
| Sécurité | utilisateur non root, requêtes SQL paramétrées, aucun secret dans l'image |

Avec PostgreSQL, un `DB_HOST` qui commence par `/` est interprété par la plupart des pilotes comme un **répertoire de socket Unix** : c'est ainsi que l'application rejoint l'instance via l'intégration Cloud SQL de Cloud Run.

## Étape 1 — Préparer le projet

```bash
gcloud config set project mon-projet-exemple
gcloud services enable cloudresourcemanager.googleapis.com serviceusage.googleapis.com

# Bucket de l'état Terraform, créé une fois à la main (Terraform en a besoin avant de démarrer)
gcloud storage buckets create gs://mon-projet-exemple-tfstate \
  --location=europe-west1 --uniform-bucket-level-access --public-access-prevention
gcloud storage buckets update gs://mon-projet-exemple-tfstate --versioning

gcloud auth application-default login   # identifiants utilisés par Terraform
```

## Étape 2 — La configuration Terraform

Organisez le dossier `infra/` en quatre fichiers. Le service Cloud Run n'est créé que lorsque `deployer_api = true` : il faut d'abord que le dépôt Artifact Registry existe pour y pousser l'image.

**`versions.tf`**

```hcl
terraform {
  required_version = ">= 1.5"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
  backend "gcs" {
    bucket = "mon-projet-exemple-tfstate"
    prefix = "api-notes"
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}
```

**`variables.tf`**

```hcl
variable "project_id" {
  type    = string
}

variable "region" {
  type    = string
  default = "europe-west1"
}

variable "sql_tier" {
  type        = string
  description = "Taille de l'instance Cloud SQL, à choisir dans la liste actuelle"
}

variable "sql_haute_dispo" {
  type    = bool
  default = false
}

variable "deployer_api" {
  type    = bool
  default = false
}

variable "image" {
  type    = string
  default = ""
}

variable "max_instances" {
  type    = number
  default = 3
}

variable "invocateurs" {
  type    = list(string)
  default = []
}
```

**`main.tf`**

```hcl
locals {
  apis = [
    "run.googleapis.com",
    "sqladmin.googleapis.com",
    "secretmanager.googleapis.com",
    "artifactregistry.googleapis.com",
    "cloudbuild.googleapis.com",
  ]
  labels = {
    application = "notes"
    env         = "formation"
  }
}

resource "google_project_service" "apis" {
  for_each           = toset(local.apis)
  service            = each.value
  disable_on_destroy = false
}

resource "google_artifact_registry_repository" "smk" {
  location      = var.region
  repository_id = "smk"
  format        = "DOCKER"
  labels        = local.labels
  depends_on    = [google_project_service.apis]
}

resource "google_service_account" "api" {
  account_id   = "api-notes"
  display_name = "API notes (Cloud Run)"
}

resource "google_project_iam_member" "api_cloudsql" {
  project = var.project_id
  role    = "roles/cloudsql.client"
  member  = "serviceAccount:${google_service_account.api.email}"
}

resource "google_sql_database_instance" "pg" {
  name                = "smk-pg"
  region              = var.region
  database_version    = "POSTGRES_16"
  deletion_protection = true

  settings {
    edition           = "ENTERPRISE"
    tier              = var.sql_tier
    availability_type = var.sql_haute_dispo ? "REGIONAL" : "ZONAL"
    user_labels       = local.labels

    backup_configuration {
      enabled                        = true
      point_in_time_recovery_enabled = true
    }

    ip_configuration {
      ipv4_enabled = true # aucun réseau autorisé : accès par les connecteurs uniquement
    }
  }

  depends_on = [google_project_service.apis]
}

resource "google_sql_database" "notes" {
  name     = "notes"
  instance = google_sql_database_instance.pg.name
}

resource "random_password" "db" {
  length  = 32
  special = false
}

resource "google_sql_user" "app" {
  name     = "app"
  instance = google_sql_database_instance.pg.name
  password = random_password.db.result
}

resource "google_secret_manager_secret" "db_password" {
  secret_id = "db-password"
  labels    = local.labels

  replication {
    auto {}
  }

  depends_on = [google_project_service.apis]
}

resource "google_secret_manager_secret_version" "db_password" {
  secret      = google_secret_manager_secret.db_password.id
  secret_data = random_password.db.result
}

resource "google_secret_manager_secret_iam_member" "api_lit_secret" {
  secret_id = google_secret_manager_secret.db_password.id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${google_service_account.api.email}"
}

resource "google_cloud_run_v2_service" "api" {
  count    = var.deployer_api ? 1 : 0
  name     = "api-notes"
  location = var.region
  ingress  = "INGRESS_TRAFFIC_ALL"
  labels   = local.labels

  template {
    service_account = google_service_account.api.email

    scaling {
      min_instance_count = 0
      max_instance_count = var.max_instances
    }

    volumes {
      name = "cloudsql"
      cloud_sql_instance {
        instances = [google_sql_database_instance.pg.connection_name]
      }
    }

    containers {
      image = var.image

      ports {
        container_port = 8080
      }

      env {
        name  = "DB_HOST"
        value = "/cloudsql/${google_sql_database_instance.pg.connection_name}"
      }
      env {
        name  = "DB_NAME"
        value = google_sql_database.notes.name
      }
      env {
        name  = "DB_USER"
        value = google_sql_user.app.name
      }
      env {
        name = "DB_PASSWORD"
        value_source {
          secret_key_ref {
            secret  = google_secret_manager_secret.db_password.secret_id
            version = "latest"
          }
        }
      }

      volume_mounts {
        name       = "cloudsql"
        mount_path = "/cloudsql"
      }
    }
  }

  depends_on = [
    google_project_iam_member.api_cloudsql,
    google_secret_manager_secret_iam_member.api_lit_secret,
    google_secret_manager_secret_version.db_password,
  ]
}

resource "google_cloud_run_v2_service_iam_member" "invocateurs" {
  for_each = var.deployer_api ? toset(var.invocateurs) : toset([])
  project  = var.project_id
  location = var.region
  name     = google_cloud_run_v2_service.api[0].name
  role     = "roles/run.invoker"
  member   = each.value
}
```

**`outputs.tf`**

```hcl
output "depot_images" {
  value = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.smk.repository_id}"
}

output "compte_de_service" {
  value = google_service_account.api.email
}

output "connexion_sql" {
  value = google_sql_database_instance.pg.connection_name
}

output "url" {
  value = one(google_cloud_run_v2_service.api[*].uri)
}
```

Et un fichier de valeurs, `terraform.tfvars` (il ne contient aucun secret, il peut être versionné) :

```hcl
project_id      = "mon-projet-exemple"
region          = "europe-west1"
sql_tier        = "db-custom-1-3840" # exemple de notation ; vérifiez les tailles proposées
sql_haute_dispo = false
invocateurs     = ["group:testeurs@exemple.fr"]
```

Quelques choix à comprendre :

- **aucun mot de passe écrit** : `random_password` le génère pour Cloud SQL et Secret Manager. Il figure en revanche dans l'**état** Terraform, d'où un bucket d'état privé et versionné ;
- le compte de service n'a que **deux** droits : `cloudsql.client` sur le projet et `secretAccessor` sur **un** secret. Cloud Run tire l'image d'un dépôt du même projet avec son propre agent de service ;
- l'API n'est **pas publique** : seuls les `invocateurs` reçoivent `roles/run.invoker` ;
- `max_instance_count` borne les coûts et le nombre de connexions à la base.

> `edition`, `tier`, la version de PostgreSQL et la version du fournisseur sont des valeurs d'exemple : les éditions et tailles de Cloud SQL proposées évoluent. Lisez le `plan` et la documentation avant d'appliquer.

## Étape 3 — Première application : tout sauf Cloud Run

```bash
cd infra
terraform init
terraform fmt -check && terraform validate
terraform plan -out=plan.tfplan     # lisez la liste : environ une quinzaine de ressources
terraform apply plan.tfplan
```

La création de l'instance Cloud SQL prend plusieurs minutes.

## Étape 4 — Construire et pousser l'image

```bash
DEPOT=$(terraform output -raw depot_images)
cd ../api                           # dossier contenant le Dockerfile de l'API
gcloud builds submit --tag="${DEPOT}/api-notes:1.0" .
```

## Étape 5 — Déployer l'API

```bash
cd ../infra
terraform plan -out=plan.tfplan \
  -var="deployer_api=true" \
  -var="image=${DEPOT}/api-notes:1.0"
terraform apply plan.tfplan
```

Pour éviter de répéter ces options, ajoutez `deployer_api` et `image` dans `terraform.tfvars`. Pour chaque nouvelle version : construire `api-notes:1.1`, changer `image`, `plan`, `apply` ; Cloud Run crée une nouvelle révision.

## Étape 6 — Tester

```bash
URL=$(terraform output -raw url)
curl -s -H "Authorization: Bearer $(gcloud auth print-identity-token)" "$URL/sante"
curl -s -o /dev/null -w "%{http_code}\n" "$URL/sante"     # sans jeton
```

```text
ok
403
```

*(Sortie illustrative.)* Avec un jeton d'un membre de `testeurs@exemple.fr`, l'API répond ; sans jeton, la requête est refusée avant même d'atteindre le conteneur. Testez aussi `GET /notes` pour vérifier la connexion à la base.

Si la révision ne démarre pas, filtrez les journaux du service (leçon précédente). Causes fréquentes : image absente ou mauvaise étiquette, conteneur qui n'écoute pas sur `$PORT`, droit manquant sur le secret, nom de connexion Cloud SQL erroné.

## Étape 7 — Observer

Mettez en place l'alerte imaginée à l'exercice 2 de la leçon précédente (réponses 5xx de `api-notes`, canal d'équipe, documentation), un test de disponibilité sur `/sante` et un tableau de bord (requêtes, latence, instances). Créez-les dans la console, qui génère les filtres de métrique, puis décrivez-les en Terraform (`google_monitoring_alert_policy`, `google_monitoring_notification_channel`). Provoquez quelques erreurs pour tester la notification.

## Étape 8 — La checklist sécurité et coûts

| Domaine | Point de contrôle |
|---|---|
| Identité | compte de service dédié, ni Éditeur ni Propriétaire ; aucune clé créée par l'utilisateur |
| Accès | `run.invoker` limité aux groupes prévus, pas `allUsers` |
| Secrets | mot de passe uniquement dans Secret Manager et dans l'état Terraform protégé |
| Base | aucun réseau autorisé, sauvegardes et PITR actifs, protection contre la suppression |
| État | bucket d'état privé, versionné, réservé aux administrateurs |
| Observabilité | journaux structurés sans donnée sensible, alerte testée |
| Coûts | budget et alertes, `max_instances` borné, `min_instances = 0`, étiquettes, petite taille Cloud SQL sans HA en formation |
| Nettoyage | procédure de destruction connue et testée (étape 9) |

Une partie s'automatise : résumez la configuration (à la main ou depuis `gcloud … --format=json`) et contrôlez-la :

```python
resume = {
    "roles_api": ["roles/cloudsql.client"],
    "invocateurs": ["group:testeurs@exemple.fr"],
    "cles_api": 0,
    "sql": {"reseaux_autorises": [], "sauvegardes": True, "pitr": True, "protection": True},
    "max_instances": 3,
    "budget_actif": True,
}

controles = [
    ("compte de service sans rôle de base",
     not set(resume["roles_api"]) & {"roles/owner", "roles/editor", "roles/viewer"}),
    ("API non publique", not {"allUsers", "allAuthenticatedUsers"} & set(resume["invocateurs"])),
    ("aucune clé de compte de service", resume["cles_api"] == 0),
    ("base sans réseau autorisé", resume["sql"]["reseaux_autorises"] == []),
    ("sauvegardes, PITR et protection", all(resume["sql"][k] for k in ("sauvegardes", "pitr", "protection"))),
    ("instances bornées", 0 < resume["max_instances"] <= 10),
    ("budget actif", resume["budget_actif"]),
]
for libelle, ok in controles:
    print("OK " if ok else "KO ", libelle)
print(sum(ok for _, ok in controles), "/", len(controles), "contrôles réussis")
```

```text
OK  compte de service sans rôle de base
OK  API non publique
OK  aucune clé de compte de service
OK  base sans réseau autorisé
OK  sauvegardes, PITR et protection
OK  instances bornées
OK  budget actif
7 / 7 contrôles réussis
```


## Étape 9 — Nettoyer

```bash
cd infra
# 1. Lever la protection de Cloud SQL : passer deletion_protection à false dans main.tf, puis
terraform apply
# 2. Tout détruire
terraform destroy
# 3. Supprimer les images et, si le projet ne sert plus, le projet entier
gcloud projects delete mon-projet-exemple
```

Selon la version du fournisseur, d'autres ressources peuvent avoir une protection contre la suppression : si `destroy` le signale, procédez de la même façon. Supprimer le projet reste le moyen le plus sûr de ne plus rien payer.

## Pour aller plus loin

- Cloud SQL en IP privée avec sortie VPC directe depuis Cloud Run, puis IP publique désactivée.
- Authentification IAM de la base à la place du mot de passe.
- CI/CD sans clé (fédération d'identité) avec revue obligatoire du `plan`.
- Équilibreur d'application global avec Cloud Armor et un nom de domaine.
- Production : `sql_haute_dispo = true`, `min_instances = 1`, SLO, un projet par environnement.

## À retenir

- Une application cloud sérieuse combine calcul, données, secrets, identité, observabilité et IaC.
- Un compte de service dédié avec deux rôles ciblés suffit à l'API : moindre privilège appliqué.
- Les secrets ne vivent que dans Secret Manager (et dans un état Terraform protégé), jamais dans le code ni l'image.
- Terraform rend l'infrastructure relisible, reproductible et destructible ; lisez chaque `plan`.
- Budget, plafonds d'instances, étiquettes et nettoyage font partie du projet, pas d'une étape facultative.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Pour quelle charge une VM Spot est-elle adaptée ?", None,
     ["L'unique base de données de production", "Un serveur qui ne doit jamais redémarrer",
      "Le contrôleur de domaine de l'entreprise", "Un calcul par lots découpé en tâches relançables"], [3],
     "Une VM Spot peut être arrêtée à tout moment par Google. Elle convient aux traitements interruptibles et relançables, jamais à un composant unique et critique."),
    ("single", "Quel stockage est perdu lorsque la VM est arrêtée ?", None,
     ["Un disque persistant zonal", "Un disque persistant régional", "Un SSD local", "Un instantané"], [2],
     "Le SSD local est attaché physiquement à l'hôte : très rapide, mais éphémère. Les disques persistants et les instantanés survivent à l'arrêt de la VM."),
    ("multiple", "Quelles pratiques améliorent la sécurité d'une VM ?", None,
     ["Créer la VM sans IP externe et l'administrer via IAP",
      "Lui attacher un compte de service dédié au moindre privilège",
      "Mettre le mot de passe de la base dans le script de démarrage",
      "Activer OS Login"], [0, 1, 3],
     "Sans IP externe, la VM n'est pas exposée ; IAP et OS Login contrôlent l'accès par IAM ; un compte dédié limite les droits. Les métadonnées sont lisibles : aucun secret ne doit s'y trouver."),
    ("single", "Quelle est la portée d'un sous-réseau dans Google Cloud ?", None,
     ["Régionale", "Zonale", "Globale", "Multirégionale"], [0],
     "Le réseau VPC est global, mais chaque sous-réseau est régional : il couvre toutes les zones de sa région."),
    ("single", "Deux règles de pare-feu correspondent au même trafic : ALLOW priorité 1000 et DENY priorité 900. Que se passe-t-il ?", None,
     ["Le trafic est autorisé", "Les deux s'annulent : la règle implicite s'applique", "La règle la plus récente l'emporte", "Le trafic est refusé"], [3],
     "Le plus petit nombre de priorité l'emporte : 900 est prioritaire sur 1000, donc la règle DENY s'applique."),
    ("true_false", "Sans aucune règle de pare-feu créée par vous, un VPC personnalisé accepte tout le trafic entrant vers les VM.", None,
     ["Vrai", "Faux"], [1],
     "Les règles implicites refusent tout le trafic entrant et autorisent tout le trafic sortant. Il faut créer explicitement les autorisations entrantes."),
    ("single", "Des VM sans IP externe doivent télécharger des mises à jour sur Internet, sans être joignables depuis Internet. Que configurer ?", None,
     ["Une IP externe éphémère", "Une règle de pare-feu INGRESS depuis 0.0.0.0/0", "Cloud NAT avec Cloud Router", "L'appairage de réseaux VPC"], [2],
     "Cloud NAT fournit une sortie Internet gérée, sans permettre de connexion entrante. Une IP externe exposerait les VM ; l'appairage relie deux VPC privés."),
    ("multiple", "Qu'apporte un groupe d'instances géré régional ?", None,
     ["La recréation des VM qui échouent à la vérification d'état",
      "L'ajout ou le retrait automatique de VM selon la charge",
      "La répartition des VM sur plusieurs zones",
      "La conservation garantie des fichiers écrits sur chaque VM"], [0, 1, 2],
     "Autoréparation, autoscaling et répartition multizone sont les apports d'un MIG régional. Les VM sont interchangeables : leurs fichiers locaux peuvent disparaître, l'état doit être externalisé."),
    ("single", "Avec des disponibilités hypothétiques de 0,99 pour l'application et 0,99 pour la base, toutes deux nécessaires, quelle est la disponibilité de l'ensemble ?", None,
     ["0,99", "0,9801", "0,9999", "1,98"], [1],
     "Des composants en série multiplient leurs disponibilités : 0,99 × 0,99 = 0,9801. L'ensemble est moins disponible que chacun de ses composants."),
    ("single", "Tous les backends d'un nouvel équilibreur sont « non sains », alors que les VM répondent localement. Quelle cause vérifier en premier ?", None,
     ["La classe de stockage du bucket", "Une règle de pare-feu autorisant les plages des vérifications d'état",
      "Le compte de facturation", "La version de gcloud"], [1],
     "Les vérifications d'état proviennent de plages Google documentées. Sans règle de pare-feu les autorisant, elles échouent et tous les backends sont marqués non sains."),
]

QUIZ_M4 = [
    ("single", "Quelle affirmation sur les noms de buckets est exacte ?", None,
     ["Ils sont uniques dans chaque projet seulement", "Ils sont générés automatiquement",
      "Ils peuvent être modifiés à tout moment", "Ils sont uniques au monde"], [3],
     "Le nom d'un bucket est unique parmi tous les buckets de Cloud Storage et apparaît dans les URL : évitez d'y mettre des informations sensibles."),
    ("single", "Des sauvegardes sont relues environ une fois par trimestre et gardées deux ans. Quelle classe est la plus adaptée ?", None,
     ["Coldline", "Standard", "Nearline", "Il faut un disque persistant"], [0],
     "Coldline vise les données lues au plus une fois par trimestre ; la durée de conservation dépasse largement sa durée minimale facturée."),
    ("true_false", "Dans une règle de cycle de vie, la condition age se compte depuis la création de l'objet.", None,
     ["Vrai", "Faux"], [0],
     "L'âge d'un objet part de sa création, pas de son dernier changement de classe. Une règle « age 90 » vise donc des objets créés il y a au moins 90 jours."),
    ("multiple", "Quelles mesures empêchent l'exposition accidentelle d'un bucket ?", None,
     ["La prévention de l'accès public", "L'accès uniforme au niveau du bucket",
      "La contrainte d'organisation storage.publicAccessPrevention", "Choisir la classe Archive"], [0, 1, 2],
     "La prévention de l'accès public bloque allUsers et allAuthenticatedUsers ; l'accès uniforme supprime les ACL objet par objet, difficiles à auditer ; la contrainte l'impose à toute l'organisation. La classe de stockage n'a aucun rapport avec l'accès."),
    ("single", "Comment permettre à un étudiant de télécharger son relevé, sans compte Google Cloud ni bucket public ?", None,
     ["Lui donner roles/storage.admin", "Lui envoyer la clé du compte de service",
      "Rendre le bucket public quelques minutes", "Une URL signée de courte durée sur son seul fichier"], [3],
     "Une URL signée donne un accès limité dans le temps à un objet précis pour une méthode donnée. Les autres options exposent beaucoup trop de données ou de droits."),
    ("single", "Que fait l'option de haute disponibilité de Cloud SQL ?", None,
     ["Elle crée un réplica en lecture dans une autre région",
      "Elle double la taille du disque",
      "Elle maintient une instance de secours synchrone dans une autre zone, avec bascule automatique", "Elle sauvegarde la base toutes les minutes dans un bucket public"], [2],
     "La configuration régionale maintient une instance de secours dans une autre zone de la région, avec réplication synchrone et bascule automatique. Un réplica en lecture, asynchrone, ne joue pas ce rôle."),
    ("single", "Quelle méthode de connexion à Cloud SQL est déconseillée ?", None,
     ["Le Cloud SQL Auth Proxy", "L'IP privée dans le VPC", "Ajouter 0.0.0.0/0 aux réseaux autorisés", "L'intégration Cloud SQL de Cloud Run"], [2],
     "0.0.0.0/0 ouvre l'instance à tout Internet. Les connecteurs vérifient l'identité IAM et chiffrent la connexion ; l'IP privée évite toute exposition."),
    ("multiple", "Quelles affirmations sur Firestore sont exactes ?", None,
     ["Les données sont des documents rangés dans des collections",
      "C'est un service serverless, sans instance à dimensionner",
      "Des applications mobiles peuvent y accéder directement, protégées par des règles de sécurité",
      "Il impose un schéma relationnel avec jointures"], [0, 1, 2],
     "Firestore est une base NoSQL de documents, serverless, accessible directement depuis le web ou le mobile grâce aux règles de sécurité. Il ne propose pas de jointures relationnelles."),
    ("single", "Pourquoi LIMIT 10 ne réduit-il pas le coût d'un SELECT * en BigQuery à la demande ?", None,
     ["Parce que LIMIT est interdit dans BigQuery", "Parce que la facturation dépend des colonnes lues, toutes parcourues malgré LIMIT",
      "Parce que BigQuery facture au nombre de lignes renvoyées", "Parce que LIMIT désactive le cache"], [1],
     "En modèle à la demande, le coût dépend des octets lus. SELECT * parcourt toutes les colonnes ; LIMIT ne tronque que le résultat. Il faut sélectionner les colonnes utiles et filtrer sur la partition."),
    ("single", "Quel besoin relève de BigQuery plutôt que de Cloud SQL ?", None,
     ["Enregistrer une inscription dès qu'un étudiant valide le formulaire",
      "Mettre à jour le mot de passe d'un utilisateur",
      "Calculer des taux de réussite sur plusieurs années d'historique",
      "Servir la page de profil d'un étudiant"], [2],
     "BigQuery est conçu pour l'analyse de gros volumes (OLAP). Les écritures et lectures unitaires de l'application (OLTP) relèvent de Cloud SQL."),
]

QUIZ_M5 = [
    ("single", "Sur quel port un conteneur de service Cloud Run doit-il écouter ?", None,
     ["Toujours 80", "22", "Un port choisi au hasard par le conteneur", "Celui de la variable d'environnement PORT"], [3],
     "Cloud Run fournit le port dans la variable PORT (8080 par défaut). Le serveur doit écouter sur ce port et sur toutes les interfaces (0.0.0.0)."),
    ("multiple", "Quelles options sécurisent un service Cloud Run ?", None,
     ["--service-account avec un compte dédié", "--no-allow-unauthenticated",
      "--set-secrets pour injecter un secret de Secret Manager", "--set-env-vars=DB_PASSWORD=MotDePasse123"], [0, 1, 2],
     "Un compte dédié limite les droits, --no-allow-unauthenticated exige roles/run.invoker et --set-secrets évite d'écrire le secret en clair. Une variable d'environnement en clair expose le mot de passe."),
    ("single", "Que crée chaque déploiement d'un service Cloud Run ?", None,
     ["Une nouvelle révision immuable", "Un nouveau projet", "Une nouvelle VM permanente", "Un nouveau compte de service"], [0],
     "Chaque déploiement crée une révision immuable. On peut répartir le trafic entre révisions et revenir instantanément à une révision précédente."),
    ("single", "Un traitement doit s'exécuter chaque nuit, puis s'arrêter. Quelle ressource choisir ?", None,
     ["Un service Cloud Run avec min-instances à 1", "Une VM toujours allumée",
      "Un cluster GKE Standard dédié", "Un job Cloud Run déclenché par Cloud Scheduler"], [3],
     "Un job Cloud Run exécute une tâche jusqu'à son terme puis s'arrête ; Cloud Scheduler le déclenche à heure fixe. Les autres solutions consomment des ressources en permanence."),
    ("single", "Où stocker les images de conteneurs déployées sur Cloud Run ?", None,
     ["Dans Artifact Registry", "Dans Secret Manager", "Dans BigQuery", "Dans les métadonnées d'une VM"], [0],
     "Artifact Registry est le registre d'images (et d'autres paquets) de Google Cloud ; une image s'y désigne par REGION-docker.pkg.dev/PROJET/DEPOT/IMAGE:ETIQUETTE."),
    ("single", "Quelle ligne écrite sur la sortie standard devient un journal structuré de gravité ERROR sur Cloud Run ?", None,
     ["ERROR: connexion refusée", "<error>Connexion refusée</error>",
      "{\"severity\": \"ERROR\", \"message\": \"Connexion refusée\"}", "print(ERROR)"], [2],
     "Une ligne JSON contenant le champ severity est interprétée par Cloud Logging comme un journal structuré, avec la gravité indiquée et les autres champs filtrables."),
    ("true_false", "Un récepteur (sink) de journaux peut envoyer des journaux vers BigQuery.", None,
     ["Vrai", "Faux"], [0],
     "Le routeur de journaux envoie les journaux, selon des filtres, vers des buckets de journaux, Cloud Storage, BigQuery ou Pub/Sub. L'identité du récepteur doit avoir le droit d'écrire dans la destination."),
    ("single", "Quelle ressource Terraform ajoute un membre à un rôle sans retirer les autres membres ?", None,
     ["google_project_iam_policy", "google_project_iam_binding", "google_project_iam_member", "google_project_service"], [2],
     "google_project_iam_member est additive. iam_binding est autoritaire pour la liste des membres d'un rôle, et iam_policy remplace toute la politique du projet."),
    ("multiple", "Quelles affirmations sur l'état Terraform sont exactes ?", None,
     ["Il peut contenir des valeurs sensibles", "Il doit être stocké dans un backend partagé et protégé, comme un bucket privé versionné",
      "Il doit être commité dans Git avec le code", "Il fait le lien entre la configuration et les ressources réelles"], [0, 1, 3],
     "L'état associe les fichiers aux ressources réelles et peut contenir des secrets (par exemple un mot de passe généré). On le place dans un bucket privé, versionné, jamais dans Git."),
    ("single", "Dans le mini-projet, de quels rôles le compte de service api-notes a-t-il besoin ?", None,
     ["roles/editor sur le projet", "roles/owner sur le projet",
      "roles/cloudsql.client sur le projet et roles/secretmanager.secretAccessor sur le secret db-password",
      "roles/storage.admin et roles/run.admin"], [2],
     "L'API doit seulement se connecter à Cloud SQL et lire un secret : deux rôles ciblés, dont l'un limité à un seul secret. C'est l'application directe du moindre privilège."),
]
