"""Modules 3 à 5 de « Microsoft Azure » (importé par content/azure.py)."""

# ---------------------------------------------------------------------------
# Module 3 — Réseau, calcul et stockage
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Un réseau privé dans le cloud

Un **réseau virtuel** (*virtual network*, VNet) est votre réseau privé dans Azure. Les ressources qui y sont branchées (machines virtuelles, points de terminaison privés, applications intégrées) communiquent entre elles avec des adresses IP privées, isolées des autres clients.

Un VNet :

- appartient à **une région** et à **un abonnement** ;
- possède un ou plusieurs **espaces d'adressage** en notation CIDR, choisis de préférence dans les plages privées (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) ;
- est découpé en **sous-réseaux** (*subnets*), chacun avec une partie de l'espace d'adressage.

> Équivalence AWS : un VNet correspond à un VPC. Différence notable : dans Azure, un sous-réseau couvre toute la région (il n'est pas lié à une zone de disponibilité), alors qu'un sous-réseau AWS appartient à une seule zone.

## Planifier les adresses

Le plan d'adressage est la décision la plus difficile à corriger plus tard. Deux règles :

1. **Pas de chevauchement** entre les VNets qui devront communiquer (peering, VPN vers vos bureaux) : deux réseaux en `10.0.0.0/16` ne pourront jamais être reliés directement.
2. **Prévoyez large** : un `/16` pour le VNet, des `/24` pour les sous-réseaux, laissent de la place pour grandir.

Azure **réserve 5 adresses** dans chaque sous-réseau : la première (adresse du réseau), les trois suivantes (passerelle par défaut et DNS d'Azure) et la dernière. Le module `ipaddress` de Python aide à préparer un plan :

```python
import ipaddress

vnet = ipaddress.ip_network("10.10.0.0/16")
noms = ["snet-web", "snet-donnees", "snet-points-prives"]
for nom, sn in zip(noms, vnet.subnets(new_prefix=24)):
    print(f"{nom:<20} {str(sn):<14} {sn.num_addresses - 5} adresses utilisables")

sn = ipaddress.ip_network("10.10.1.0/24")
print("Réservées :", ", ".join(str(a) for a in [sn[0], sn[1], sn[2], sn[3], sn[-1]]))
print("Première adresse attribuable :", sn[4])

autre = ipaddress.ip_network("10.10.128.0/17")
print("Chevauchement avec 10.10.128.0/17 :", vnet.overlaps(autre))
```

```text
snet-web             10.10.0.0/24   251 adresses utilisables
snet-donnees         10.10.1.0/24   251 adresses utilisables
snet-points-prives   10.10.2.0/24   251 adresses utilisables
Réservées : 10.10.1.0, 10.10.1.1, 10.10.1.2, 10.10.1.3, 10.10.1.255
Première adresse attribuable : 10.10.1.4
Chevauchement avec 10.10.128.0/17 : True
```

## Créer un VNet et ses sous-réseaux

```bash
az network vnet create --name vnet-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --location francecentral --address-prefixes 10.10.0.0/16 \
  --subnet-name snet-web --subnet-prefixes 10.10.0.0/24

az network vnet subnet create --name snet-donnees --resource-group rg-smkacademy-dev-frc \
  --vnet-name vnet-smkacademy-dev-frc --address-prefixes 10.10.1.0/24
```

Certains services exigent un sous-réseau **dédié** et parfois un **nom imposé** : `GatewaySubnet` pour une passerelle VPN, `AzureBastionSubnet` pour Azure Bastion. D'autres demandent une **délégation** du sous-réseau (intégration réseau d'App Service, environnements Container Apps).

## Les groupes de sécurité réseau (NSG)

Un **groupe de sécurité réseau** (*network security group*, NSG) filtre le trafic avec une liste de règles. On l'associe à un **sous-réseau** (recommandé) ou à une **interface réseau** de machine virtuelle.

Chaque règle comporte : une **priorité** (de 100 à 4096, le **plus petit nombre** est évalué en premier), une direction (entrant ou sortant), une source et une destination (adresses, plages ou **étiquettes de service** comme `Internet`, `VirtualNetwork`, `AzureLoadBalancer`), des ports, un protocole et une action (`Allow` ou `Deny`). La première règle qui correspond s'applique et l'évaluation s'arrête.

Tout NSG contient des **règles par défaut** (priorités 65000 et plus) : le trafic interne au réseau virtuel et celui de l'équilibreur de charge Azure sont autorisés en entrée, **tout le reste est refusé**. En sortie, le trafic vers le VNet et vers Internet est autorisé par défaut.

```bash
az network nsg create --name nsg-web --resource-group rg-smkacademy-dev-frc

az network nsg rule create --nsg-name nsg-web --resource-group rg-smkacademy-dev-frc \
  --name autoriser-https --priority 100 --direction Inbound --access Allow \
  --protocol Tcp --source-address-prefixes Internet --destination-port-ranges 443

az network vnet subnet update --name snet-web --vnet-name vnet-smkacademy-dev-frc \
  --resource-group rg-smkacademy-dev-frc --network-security-group nsg-web
```

Les NSG sont **avec état** (*stateful*) : la réponse à une connexion autorisée repasse automatiquement, sans règle sortante dédiée.

> Équivalence AWS : un NSG ressemble à un groupe de sécurité (lui aussi avec état), mais il accepte des règles `Deny` et des priorités ; il peut aussi s'appliquer à un sous-réseau entier, comme une liste ACL réseau.

> N'ouvrez jamais SSH (22) ou RDP (3389) à `Internet` : utilisez Azure Bastion, l'accès juste-à-temps de Microsoft Defender pour le cloud, ou un VPN. C'est l'une des premières causes d'intrusion.

## Relier des réseaux : le peering

Le **peering** de réseaux virtuels relie deux VNets (même région ou régions différentes, même abonnement ou non) par le réseau dorsal de Microsoft, sans passer par Internet. Les machines communiquent comme sur un seul réseau.

```bash
az network vnet peering create --name dev-vers-partage --resource-group rg-smkacademy-dev-frc \
  --vnet-name vnet-smkacademy-dev-frc --remote-vnet "$ID_VNET_PARTAGE" --allow-vnet-access
```

Points clés :

- un peering se crée **dans les deux sens** (un lien dans chaque VNet) ;
- les espaces d'adressage ne doivent **pas se chevaucher** ;
- il est **non transitif** : si A est relié à B et B à C, A ne joint pas C sans peering direct (ou sans routage via un pare-feu ou une appliance dans B). C'est la base de l'architecture **hub and spoke** (moyeu et rayons) : un VNet central partagé (pare-feu, passerelle) et des VNets applicatifs reliés au centre.

## Passerelles et connexions hybrides

| Besoin | Service |
|---|---|
| Relier vos bureaux à Azure par Internet chiffré | **Passerelle VPN** (VPN site à site) |
| Permettre à un poste nomade de rejoindre le VNet | Passerelle VPN en mode point à site |
| Lien privé dédié, sans Internet, via un opérateur | **ExpressRoute** |
| Sortie Internet avec adresses IP publiques fixes pour un sous-réseau | **NAT Gateway** |
| Administrer des VM en SSH/RDP depuis le navigateur sans IP publique | **Azure Bastion** |

## Accéder aux services PaaS en privé

Par défaut, Azure SQL Database, un compte de stockage ou Key Vault ont un **point de terminaison public**. Deux mécanismes permettent de rester sur le réseau privé :

- **Point de terminaison privé** (*private endpoint*, technologie Private Link) : une interface réseau avec une **IP privée de votre VNet** représente le service. On désactive ensuite l'accès public du service. Il faut une zone DNS privée (par exemple `privatelink.blob.core.windows.net`) pour que le nom du service se résolve vers l'IP privée.
- **Point de terminaison de service** (*service endpoint*) : le trafic d'un sous-réseau vers le service emprunte le réseau Microsoft, et le pare-feu du service peut n'autoriser que ce sous-réseau. Le service garde une adresse publique.

Le point de terminaison privé est aujourd'hui l'option recommandée pour les données sensibles.

## À retenir

- Un VNet est régional ; ses sous-réseaux couvrent toute la région.
- Espaces d'adressage sans chevauchement ; 5 adresses réservées par sous-réseau.
- Un NSG filtre par priorité croissante ; les règles par défaut refusent l'entrant venu d'Internet.
- Le peering est bidirectionnel à configurer et non transitif.
- VPN, ExpressRoute et Bastion relient ou administrent ; les points de terminaison privés amènent les services PaaS dans le VNet.

## Exercices

### Exercice 1 — Plan d'adressage

Le VNet partagé de l'entreprise utilise `10.0.0.0/16` et le réseau des bureaux `192.168.0.0/16`. Proposez un espace pour le VNet de SMK Academy et trois sous-réseaux, sachant qu'il sera relié aux deux.

```solution-text
VNet : 10.10.0.0/16 (ne chevauche ni 10.0.0.0/16 ni 192.168.0.0/16).
Sous-réseaux : snet-web 10.10.0.0/24, snet-donnees 10.10.1.0/24, snet-points-prives 10.10.2.0/24.
Chacun offre 251 adresses utilisables (256 - 5 réservées par Azure), et il reste
de la place pour d'autres sous-réseaux.
```

### Exercice 2 — Lire des règles NSG

Un NSG entrant contient : priorité 100 `Deny` TCP 22 depuis `Internet` ; priorité 200 `Allow` TCP 22 depuis `203.0.113.10`. Une connexion SSH arrive depuis `203.0.113.10`, adresse publique, donc couverte par l'étiquette `Internet`. Passe-t-elle ? Comment corriger ?

```solution-text
Non : la règle 100 est évaluée en premier, elle correspond (l'adresse est sur Internet) et refuse ;
l'évaluation s'arrête. Il faut donner à la règle d'autorisation une priorité plus petite
(par exemple 90) que la règle de refus. Mieux encore : supprimer l'accès SSH public et
passer par Azure Bastion.
```

### Exercice 3 — Peering non transitif

Les VNets `spoke-a` et `spoke-b` sont chacun reliés au VNet `hub`. Une VM de `spoke-a` ne joint pas une VM de `spoke-b`. Pourquoi, et quelles sont deux solutions ?

```solution-text
Le peering n'est pas transitif : spoke-a ↔ hub et hub ↔ spoke-b ne créent pas spoke-a ↔ spoke-b.
Solutions : (1) créer un peering direct entre spoke-a et spoke-b (dans les deux sens) ;
(2) faire transiter le trafic par un pare-feu ou une appliance réseau du hub, avec des tables de
routage (routes définies par l'utilisateur) dans les spokes.
```
"""

M3_L2 = r"""
## Quand choisir une machine virtuelle ?

Une **machine virtuelle** (VM) Azure est un serveur virtuel dont vous gérez tout ce qui est au-dessus de l'hyperviseur : système d'exploitation, correctifs, logiciels, sécurité. C'est le service le plus souple, mais aussi celui qui demande le plus d'exploitation.

Choisissez une VM quand vous avez besoin d'un contrôle total (logiciel ancien, configuration système spécifique, licence liée au serveur) ; préférez App Service, Functions ou Container Apps (module 4) quand votre application s'y prête.

> Équivalence AWS : une VM Azure correspond à une instance EC2 ; une image à une AMI ; un groupe de machines identiques (*scale set*) à un groupe Auto Scaling.

## Les ressources qui composent une VM

Créer une VM crée en réalité plusieurs ressources liées :

| Ressource | Rôle |
|---|---|
| Machine virtuelle | Processeur et mémoire, selon la **taille** choisie |
| Disque du système d'exploitation | Disque managé contenant le système |
| Disques de données (facultatifs) | Disques managés pour les données |
| Interface réseau (NIC) | Branche la VM sur un sous-réseau, avec une IP privée |
| Adresse IP publique (facultative) | Accès depuis Internet, à éviter si possible |
| NSG (facultatif) | Filtrage au niveau de l'interface |

## Les images

Une **image** est le modèle de départ : système d'exploitation et éventuellement logiciels préinstallés. Sources possibles : la **Place de marché** (*Marketplace*) d'Azure (Ubuntu, Debian, Red Hat, Windows Server…), vos **images personnalisées**, ou une **Azure Compute Gallery** pour les partager et les versionner.

Une image de la Place de marché est désignée par un URN `éditeur:offre:référence:version`. La CLI propose aussi des **alias** courts pour les images courantes ; leur liste dépend de votre version de la CLI :

```bash
az vm image list --output table      # alias disponibles dans votre version de la CLI
az vm image list --publisher Canonical --all --output table   # recherche complète (longue)
```

## Les tailles

La **taille** fixe le nombre de processeurs virtuels (vCPU), la mémoire et certaines capacités (débit disque et réseau, GPU). Les tailles sont regroupées en **familles** :

| Famille (usage) | Profil |
|---|---|
| Usage général | Équilibre processeur/mémoire : serveurs web, petites bases |
| Optimisée pour le calcul | Plus de processeur que de mémoire : traitements, serveurs applicatifs chargés |
| Optimisée pour la mémoire | Beaucoup de mémoire : bases de données, caches |
| Optimisée pour le stockage | Débit disque élevé |
| GPU | Calcul graphique, apprentissage automatique |
| Extensible (*burstable*) | Petit processeur de base avec des crédits pour absorber des pointes |

Les noms de tailles, leur disponibilité par région et leurs tarifs évoluent : listez ce qui est disponible pour votre abonnement plutôt que de vous fier à une liste figée.

```bash
az vm list-skus --location francecentral --resource-type virtualMachines --output table
```

Commencez petit et mesurez : changer de taille (**redimensionner**) est possible, au prix d'un redémarrage.

## Les disques managés

Les **disques managés** sont des ressources Azure à part entière : Azure gère leur stockage et leur réplication. On choisit un **type** selon les performances voulues (HDD standard, SSD standard, SSD premium, et des types plus performants comme SSD premium v2 ou Ultra Disk), puis une taille.

- Les disques sont **chiffrés au repos** par défaut, avec des clés gérées par Microsoft ; vous pouvez utiliser vos propres clés stockées dans Key Vault.
- Un **instantané** (*snapshot*) copie un disque à un instant donné.
- Beaucoup de tailles de VM ont aussi un **disque temporaire** local : rapide, mais **son contenu peut être perdu** (redimensionnement, maintenance, désallocation). Jamais de données importantes dessus.

## Créer une VM Linux sécurisée

```bash
az vm create --resource-group rg-smkacademy-dev-frc --name vm-outils-dev \
  --image Ubuntu2404 --size <taille> \
  --admin-username azureuser --generate-ssh-keys \
  --vnet-name vnet-smkacademy-dev-frc --subnet snet-web \
  --public-ip-address "" --nsg "" \
  --assign-identity --zone 1 \
  --custom-data cloud-init.yaml
```

- `--generate-ssh-keys` crée (ou réutilise) une paire de clés SSH : **pas de mot de passe** ;
- `--public-ip-address ""` et `--nsg ""` : ni IP publique, ni NSG sur l'interface (le NSG du sous-réseau s'applique) ;
- `--assign-identity` active l'identité managée système ;
- `--zone 1` épingle la VM dans une zone de disponibilité ;
- `--custom-data` transmet un fichier **cloud-init** exécuté au premier démarrage :

```yaml
#cloud-config
package_update: true
packages:
  - nginx
runcmd:
  - systemctl enable --now nginx
```

Sortie illustrative (identifiants fictifs) ; l'adresse privée `10.10.0.4` est bien la première attribuable du sous-réseau :

```json
{
  "fqdns": "",
  "id": "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc/providers/Microsoft.Compute/virtualMachines/vm-outils-dev",
  "location": "francecentral",
  "powerState": "VM running",
  "privateIpAddress": "10.10.0.4",
  "publicIpAddress": "",
  "resourceGroup": "rg-smkacademy-dev-frc",
  "zones": "1"
}
```

Sans IP publique, on administre la VM par **Azure Bastion**, par un VPN, ou ponctuellement avec `az vm run-command invoke`, qui exécute un script via l'agent de la VM :

```bash
az vm run-command invoke --resource-group rg-smkacademy-dev-frc --name vm-outils-dev \
  --command-id RunShellScript --scripts "systemctl is-active nginx"
```

## Arrêter n'est pas désallouer

| Commande | État | Calcul facturé ? |
|---|---|---|
| `az vm stop` (ou arrêt depuis le système) | Arrêtée | **Oui** : la capacité reste réservée |
| `az vm deallocate` (ou « Arrêter » dans le portail) | Arrêtée (désallouée) | Non ; les disques restent facturés |
| `az vm delete` | Supprimée | Non ; vérifiez les disques, NIC et IP restants |

Pour les VM de développement, programmez un **arrêt automatique** :

```bash
az vm auto-shutdown --resource-group rg-smkacademy-dev-frc --name vm-outils-dev --time 1900
```

L'heure est exprimée en UTC, au format HHMM.

## Ajouter un disque et maintenir la VM

```bash
az vm disk attach --resource-group rg-smkacademy-dev-frc --vm-name vm-outils-dev \
  --name disk-donnees-01 --new --size-gb 64
```

Le disque doit ensuite être partitionné, formaté et monté dans le système. Pensez aussi aux **mises à jour** du système (Azure Update Manager aide à les planifier) et à la **sauvegarde** (module 5).

## À retenir

- Une VM = calcul + disques managés + interface réseau (+ IP publique et NSG facultatifs).
- Image (Place de marché ou personnalisée) et taille (famille) se choisissent séparément.
- Clés SSH, pas d'IP publique, Bastion ou VPN pour administrer, identité managée pour accéder à Azure.
- Le disque temporaire n'est pas persistant ; les disques managés sont chiffrés par défaut.
- Seule une VM **désallouée** cesse d'être facturée pour le calcul.

## Exercices

### Exercice 1 — Corriger une commande

Relevez les problèmes de sécurité : `az vm create -g rg-test -n vm1 --image Ubuntu2404 --admin-username admin --admin-password "Azerty123!" --public-ip-address ip-vm1 --nsg-rule SSH`.

```solution-text
1. Mot de passe en clair dans la commande (historique du shell) et faible :
   utiliser --generate-ssh-keys (ou --ssh-key-values) à la place.
2. IP publique + règle NSG SSH ouverte à Internet : supprimer l'IP publique
   (--public-ip-address "") et administrer via Azure Bastion ou un VPN.
3. Aucune zone, aucune identité managée, aucune étiquette : ajouter --zone, --assign-identity
   et --tags selon les besoins.
```

### Exercice 2 — Facturation

Une VM de développement est arrêtée chaque soir avec `sudo shutdown -h now`. La facture de calcul ne baisse pas. Pourquoi, et que faire ?

```solution-text
Un arrêt depuis le système laisse la VM « arrêtée » mais toujours allouée : la capacité reste
réservée et le calcul est facturé. Il faut la désallouer (az vm deallocate, ou le bouton
« Arrêter » du portail), par exemple avec l'arrêt automatique programmé :
az vm auto-shutdown -g <groupe> -n <vm> --time 1900
```

### Exercice 3 — Choisir le type de disque et l'emplacement

Une application écrit des fichiers de cache reconstructibles et une base de données. Où placer chacun ?

```solution-text
Le cache reconstructible peut aller sur le disque temporaire local (rapide, mais non persistant).
La base de données va sur un disque managé de données, d'un type SSD adapté aux performances
voulues, sauvegardé régulièrement. Jamais de données importantes sur le disque temporaire.
```
"""

M3_L3 = r"""
## Le compte de stockage

Un **compte de stockage** (*storage account*) est le conteneur de premier niveau du stockage Azure. Il regroupe plusieurs services de données :

| Service | Pour | Équivalent AWS courant |
|---|---|---|
| **Blob Storage** | Objets : fichiers, images, vidéos, sauvegardes, journaux | S3 |
| **Azure Files** | Partages de fichiers SMB ou NFS | EFS / FSx |
| **Queue Storage** | Files de messages simples | SQS |
| **Table Storage** | Données clé-valeur NoSQL simples | (DynamoDB, en plus simple) |

Le type recommandé pour la plupart des usages est **StorageV2** (usage général v2). Le nom du compte : de 3 à 24 caractères, lettres minuscules et chiffres, **unique dans tout Azure** ; il forme l'adresse `https://<nom>.blob.core.windows.net`.

## La redondance

Les données sont **toujours** copiées plusieurs fois. Vous choisissez où :

| Option | Copies | Survit à |
|---|---|---|
| **LRS** (stockage localement redondant) | 3 copies dans un centre de données | Panne d'un disque ou d'un serveur |
| **ZRS** (redondant interzone) | Copies réparties sur 3 zones de la région | Perte d'une zone |
| **GRS** (géoredondant) | LRS + copie asynchrone dans la région associée | Perte de la région principale |
| **GZRS** (géoredondant interzone) | ZRS + copie asynchrone dans la région associée | Perte d'une zone, puis de la région |

Les variantes **RA-GRS** et **RA-GZRS** permettent en plus de **lire** dans la région secondaire. La réplication géographique est asynchrone : en cas de basculement, les dernières écritures peuvent manquer.

## Blob Storage : conteneurs et objets

Les blobs sont rangés dans des **conteneurs** (équivalent d'un bucket S3, mais à l'intérieur du compte). Le nom d'un blob peut contenir des `/` qui simulent des dossiers : `supports-cours/azure/m1.pdf`. Il existe trois types de blobs : **blocs** (*block*, le cas général), **ajout** (*append*, journaux) et **pages** (*page*, disques).

```bash
az storage account create --name stsmkacademydevfrc01 --resource-group rg-smkacademy-dev-frc \
  --location francecentral --kind StorageV2 --sku Standard_ZRS \
  --min-tls-version TLS1_2 --https-only true \
  --allow-blob-public-access false --allow-shared-key-access false

# Les commandes de données utilisent votre identité Entra ID (--auth-mode login)
az storage container create --account-name stsmkacademydevfrc01 --name supports-cours --auth-mode login
az storage blob upload --account-name stsmkacademydevfrc01 --container-name supports-cours \
  --name azure/m1.pdf --file ./m1.pdf --auth-mode login
```

> Avec `--auth-mode login`, même le propriétaire de l'abonnement reçoit un refus s'il n'a pas de rôle de **données** (par exemple *Storage Blob Data Contributor*) : c'est le plan de données vu au module 2. Le nom de l'option `--sku` pour la redondance (`Standard_LRS`, `Standard_ZRS`…) peut être vérifié avec `az storage account create --help`.

## Les niveaux d'accès

Pour les blobs de blocs, le **niveau d'accès** (*access tier*) arbitre entre coût de stockage et coût d'accès :

| Niveau | Pour | Remarque |
|---|---|---|
| **Chaud** (*Hot*) | Données lues souvent | Stockage le plus cher, accès le moins cher |
| **Froid** (*Cool*) | Données lues rarement | Durée minimale de conservation |
| **Très froid** (*Cold*) | Données lues très rarement | Durée minimale plus longue |
| **Archive** | Conservation longue, presque jamais lue | **Hors ligne** : il faut une **réhydratation** (plusieurs heures) avant de lire |

Supprimer ou déplacer un blob avant la durée minimale de son niveau entraîne des frais de suppression anticipée. Les durées exactes et les tarifs figurent dans la documentation et peuvent évoluer.

Plutôt que de déplacer les blobs à la main, définissez une **stratégie de gestion du cycle de vie** :

```json
{
  "rules": [
    {
      "enabled": true,
      "name": "archiver-anciens-supports",
      "type": "Lifecycle",
      "definition": {
        "actions": {
          "baseBlob": {
            "tierToCool": { "daysAfterModificationGreaterThan": 30 },
            "tierToArchive": { "daysAfterModificationGreaterThan": 180 },
            "delete": { "daysAfterModificationGreaterThan": 730 }
          }
        },
        "filters": {
          "blobTypes": ["blockBlob"],
          "prefixMatch": ["supports-cours/archives/"]
        }
      }
    }
  ]
}
```

```bash
az storage account management-policy create --account-name stsmkacademydevfrc01 \
  --resource-group rg-smkacademy-dev-frc --policy @cycle-de-vie.json
```

## Contrôler l'accès aux données

Par ordre de préférence :

1. **Entra ID + RBAC** (identités managées, utilisateurs) : aucun secret, droits fins, révocation immédiate.
2. **SAS de délégation d'utilisateur** (*user delegation SAS*) : une URL signée temporaire, signée avec une clé obtenue via Entra ID.
3. **SAS de service ou de compte**, signées avec la **clé du compte**.
4. **Clé d'accès du compte** : accès total à tout le compte, comme un mot de passe administrateur. À éviter.

Une **SAS** (*shared access signature*, signature d'accès partagé) est une URL qui donne un accès **limité** : quelles permissions (`r` lecture, `w` écriture, `l` liste…), sur quelle ressource, jusqu'à quand, éventuellement depuis quelles IP, en HTTPS uniquement.

```bash
az storage blob generate-sas --account-name stsmkacademydevfrc01 --container-name supports-cours \
  --name azure/m1.pdf --permissions r --expiry 2027-01-15T18:00Z --https-only \
  --as-user --auth-mode login --full-uri
```

Sortie illustrative, abrégée (la signature et les paramètres sont fictifs) :

```text
"https://stsmkacademydevfrc01.blob.core.windows.net/supports-cours/azure/m1.pdf?skoid=...&se=2027-01-15T18%3A00%3A00Z&sr=b&sp=r&spr=https&sig=EXEMPLE"
```

Bonnes pratiques SAS : durée **courte**, permissions **minimales**, HTTPS obligatoire, préférer la délégation d'utilisateur (sa validité est bornée, quelques jours au plus selon la documentation actuelle). Une SAS signée par clé ne se révoque qu'en régénérant la clé, sauf si elle s'appuie sur une **stratégie d'accès stockée**. Désactiver l'accès par clé partagée (`--allow-shared-key-access false`) rend inutilisables les SAS signées par clé.

## Accès public désactivé : deux réglages différents

Ne confondez pas :

| Réglage | Question | Valeur sûre |
|---|---|---|
| `allowBlobPublicAccess` | Un conteneur peut-il être lu **anonymement**, sans aucune authentification ? | `false` |
| `publicNetworkAccess` | Le compte est-il joignable depuis **Internet** (même avec authentification) ? | `Disabled` + point de terminaison privé, en production |

Le premier évite la fuite classique d'un conteneur public ; le second retire le compte d'Internet. En production, on combine souvent les deux, plus le pare-feu du compte.

## Chiffrement et protection des données

- **Chiffrement au repos** : toujours actif (*Storage Service Encryption*), avec des clés gérées par Microsoft par défaut, ou vos clés dans Key Vault (*customer-managed keys*).
- **Chiffrement en transit** : HTTPS obligatoire, version minimale de TLS.
- **Suppression réversible** des blobs et des conteneurs : récupérer après une suppression accidentelle.
- **Contrôle de version** des blobs : conserver les versions précédentes après écrasement.
- **Stockage immuable** (WORM, *write once, read many*) pour les exigences réglementaires.

## À retenir

- Un compte de stockage StorageV2 regroupe Blob, Files, Queue et Table ; son nom est global.
- LRS, ZRS, GRS, GZRS : choisissez selon la panne à laquelle vous devez survivre.
- Chaud, froid, très froid, archive ; l'archive exige une réhydratation ; automatisez avec le cycle de vie.
- Préférez Entra ID et la SAS de délégation d'utilisateur ; évitez les clés de compte.
- `allowBlobPublicAccess=false` interdit l'anonyme ; `publicNetworkAccess=Disabled` retire le compte d'Internet.

## Exercices

### Exercice 1 — Choisir la redondance

Des sauvegardes doivent survivre à la perte complète de la région principale, et l'équipe veut pouvoir les lire depuis la région secondaire sans attendre un basculement. Quelle option ?

```solution-text
RA-GRS (ou RA-GZRS si l'on veut aussi survivre à la perte d'une zone sans basculer) :
la copie géographique protège contre la perte de la région, et « RA » (read access) permet
de lire dans la région secondaire à tout moment.
```

### Exercice 2 — Partager un fichier

Un formateur externe doit télécharger `azure/m1.pdf` pendant 2 heures, sans compte dans votre locataire. Écrivez la commande, en respectant les bonnes pratiques.

```solution-bash
az storage blob generate-sas --account-name stsmkacademydevfrc01 \
  --container-name supports-cours --name azure/m1.pdf \
  --permissions r --expiry <date-UTC-dans-2-heures, ex. 2027-01-15T18:00Z> \
  --https-only --as-user --auth-mode login --full-uri
# Lecture seule, sur un seul blob, HTTPS, durée courte, SAS de délégation d'utilisateur.
```

### Exercice 3 — Stratégie de cycle de vie

Écrivez une règle qui supprime les blobs de blocs sous le préfixe `journaux/` 90 jours après leur dernière modification.

```solution-json
{
  "rules": [
    {
      "enabled": true,
      "name": "supprimer-vieux-journaux",
      "type": "Lifecycle",
      "definition": {
        "actions": {
          "baseBlob": {
            "delete": { "daysAfterModificationGreaterThan": 90 }
          }
        },
        "filters": {
          "blobTypes": ["blockBlob"],
          "prefixMatch": ["journaux/"]
        }
      }
    }
  ]
}
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Applications et données
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi une base managée ?

Installer PostgreSQL ou SQL Server sur une VM, c'est gérer soi-même correctifs, sauvegardes, haute disponibilité et supervision. Une **base de données managée** (PaaS) confie ces tâches à Azure : vous gardez le schéma, les données, les requêtes et les accès.

| Option | Modèle | Pour |
|---|---|---|
| **Azure SQL Database** | PaaS, base par base | Nouvelles applications SQL Server |
| Azure SQL Managed Instance | PaaS, instance quasi complète | Migrer des applications qui utilisent des fonctions d'instance |
| SQL Server sur une VM | IaaS | Contrôle total du système et du moteur |
| Azure Database for PostgreSQL / MySQL | PaaS | Applications PostgreSQL ou MySQL |
| **Azure Cosmos DB** | PaaS NoSQL distribué | Données semi-structurées, très faible latence, distribution mondiale |

> Équivalence AWS : Azure SQL Database et Azure Database for PostgreSQL correspondent à Amazon RDS ; Cosmos DB se compare à DynamoDB.

## Azure SQL Database : serveur logique et bases

Une base Azure SQL Database vit dans un **serveur logique** : un point de connexion (`<nom>.database.windows.net`) qui porte l'administration, le pare-feu et les paramètres d'authentification. Ce n'est pas une machine que vous gérez.

Côté capacité, deux **modèles d'achat** existent : le modèle **vCore** (vous choisissez des cœurs virtuels et un niveau de service ; c'est le modèle recommandé pour la plupart des nouveaux projets) et le modèle **DTU** (unités groupées, plus ancien). Les niveaux de service du modèle vCore portent les noms *General Purpose*, *Business Critical* et *Hyperscale* à la date de rédaction. Une option **serverless** ajuste automatiquement la capacité et peut mettre la base en pause en l'absence d'activité ; les **pools élastiques** partagent des ressources entre plusieurs bases à charge variable.

Les combinaisons exactes, leurs limites et leurs tarifs évoluent : listez-les pour votre région.

```bash
az sql db list-editions --location francecentral --output table
```

## Créer un serveur avec authentification Entra ID uniquement

La pratique recommandée : **désactiver l'authentification SQL** (identifiant + mot de passe) et n'accepter que des identités Entra ID. L'administrateur du serveur est alors un **groupe** Entra ID.

```bash
GROUPE_SQL_ID=$(az ad group show --group "Admins-SQL" --query id --output tsv)

az sql server create --name sql-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --location francecentral --enable-ad-only-auth \
  --external-admin-principal-type Group --external-admin-name "Admins-SQL" \
  --external-admin-sid "$GROUPE_SQL_ID" --minimal-tls-version 1.2

az sql db create --resource-group rg-smkacademy-dev-frc --server sql-smkacademy-dev-frc \
  --name sqldb-smkacademy --service-objective <objectif-de-service> \
  --backup-storage-redundancy Zone
```

## Le pare-feu et l'accès réseau

Par défaut, le serveur refuse les connexions. Trois options :

- des **règles de pare-feu** par plage d'adresses IP (votre poste d'administration) ;
- l'option « autoriser les services Azure », pratique mais large : elle laisse passer des connexions venant de **n'importe quel** abonnement Azure, pas seulement le vôtre ;
- un **point de terminaison privé**, avec l'accès public désactivé : la solution recommandée en production.

```bash
az sql server firewall-rule create --resource-group rg-smkacademy-dev-frc \
  --server sql-smkacademy-dev-frc --name poste-admin \
  --start-ip-address 203.0.113.10 --end-ip-address 203.0.113.10
```

## Donner accès à une application par identité managée

Le **plan de contrôle** (créer la base) passe par RBAC ; l'accès aux **données** passe par des utilisateurs de base de données. Un membre du groupe administrateur se connecte (avec l'éditeur de requêtes du portail, SQL Server Management Studio, ou `sqlcmd` avec authentification Entra ID) et crée un utilisateur pour l'identité managée de l'application, désignée par son nom :

```sql
CREATE USER [app-smkacademy-dev-frc] FROM EXTERNAL PROVIDER;
ALTER ROLE db_datareader ADD MEMBER [app-smkacademy-dev-frc];
ALTER ROLE db_datawriter ADD MEMBER [app-smkacademy-dev-frc];
```

L'application se connecte ensuite sans mot de passe : le pilote (ODBC, JDBC, Microsoft.Data.SqlClient…) obtient un jeton Entra ID avec l'identité managée. Le mot-clé exact de la chaîne de connexion dépend du pilote : consultez sa documentation.

> Moindre privilège : `db_datareader` et `db_datawriter` suffisent à la plupart des applications ; évitez `db_owner`. Les migrations de schéma peuvent utiliser une autre identité, réservée au déploiement.

## Sécurité et sauvegardes intégrées

- **Chiffrement transparent des données** (TDE) : activé par défaut sur les nouvelles bases.
- **Audit** et **Microsoft Defender pour SQL** : journaliser les accès, détecter les comportements suspects.
- **Sauvegardes automatiques** : complètes, différentielles et journaux de transactions, sans action de votre part. Elles permettent la **restauration à un instant donné** (*point-in-time restore*, PITR) pendant une période de rétention configurable.
- **Rétention longue durée** (LTR) : conserver des sauvegardes hebdomadaires, mensuelles ou annuelles plus longtemps.
- **Géorestauration**, **géoréplication active** et **groupes de basculement** pour résister à la perte d'une région (module 5).

```bash
az sql db restore --resource-group rg-smkacademy-dev-frc --server sql-smkacademy-dev-frc \
  --name sqldb-smkacademy --dest-name sqldb-smkacademy-restauree \
  --time "2027-01-15T09:30:00Z"
```

Une restauration crée **une nouvelle base** : l'originale n'est pas écrasée.

## Aperçu de Cosmos DB

**Azure Cosmos DB** est une base NoSQL distribuée, multimodèle. Son API principale, **NoSQL**, stocke des documents JSON ; d'autres API offrent une compatibilité avec MongoDB, Cassandra, Gremlin (graphes) ou Table.

Hiérarchie : **compte** → **base de données** → **conteneur** → **éléments** (documents JSON).

Notions essentielles :

- **Clé de partition** : chaque conteneur a une clé de partition (par exemple `/etudiant`) qui répartit les données. Elle doit avoir **beaucoup de valeurs distinctes** et répartir lectures et écritures uniformément ; elle ne peut pas être changée sans migrer les données.
- **Unités de requête** (RU) : la monnaie de performance ; chaque opération consomme des RU. Modes **provisionné** (avec ou sans mise à l'échelle automatique) et **serverless**.
- **Cinq niveaux de cohérence** : fort (*strong*), obsolescence limitée (*bounded staleness*), session (*session*, par défaut), préfixe cohérent (*consistent prefix*) et éventuel (*eventual*).
- **Distribution mondiale** : réplication dans plusieurs régions, éventuellement avec écritures multirégions.

Voici pourquoi le choix de la clé compte : sur un jeu d'inscriptions, une clé `/formation` concentre presque tout sur une valeur (partition « chaude »), alors que `/etudiant` répartit bien.

```python
from collections import Counter

inscriptions = [
    {"etudiant": "amina", "formation": "python"},
    {"etudiant": "lucas", "formation": "python"},
    {"etudiant": "sofia", "formation": "python"},
    {"etudiant": "yanis", "formation": "python"},
    {"etudiant": "ines", "formation": "python"},
    {"etudiant": "hugo", "formation": "python"},
    {"etudiant": "lea", "formation": "azure"},
    {"etudiant": "nora", "formation": "sql"},
]
par_formation = Counter(i["formation"] for i in inscriptions)
par_etudiant = Counter(i["etudiant"] for i in inscriptions)
print("Clé /formation :", dict(par_formation))
print("Valeur la plus chargée :", par_formation.most_common(1)[0])
print("Clé /etudiant  :", len(par_etudiant), "valeurs, max", max(par_etudiant.values()), "élément par valeur")
```

```text
Clé /formation : {'python': 6, 'azure': 1, 'sql': 1}
Valeur la plus chargée : ('python', 6)
Clé /etudiant  : 8 valeurs, max 1 élément par valeur
```

Le choix dépend aussi des requêtes : si l'on lit surtout « les inscriptions d'un étudiant », `/etudiant` permet de lire une seule partition par requête.

## À retenir

- Azure SQL Database : un serveur logique, des bases ; modèle vCore recommandé, serverless et pools élastiques en option.
- Authentification Entra ID uniquement, administrateur = groupe, pare-feu restreint ou point de terminaison privé.
- Une identité managée devient un utilisateur de base avec `CREATE USER … FROM EXTERNAL PROVIDER`.
- Sauvegardes automatiques, restauration à un instant donné (vers une nouvelle base), TDE par défaut.
- Cosmos DB : clé de partition à forte cardinalité, unités de requête, cinq niveaux de cohérence.

## Exercices

### Exercice 1 — Donner un accès en lecture seule

L'identité managée de l'application de reporting `app-rapports-prod` doit seulement lire la base. Écrivez les instructions T-SQL.

```solution-sql
CREATE USER [app-rapports-prod] FROM EXTERNAL PROVIDER;
ALTER ROLE db_datareader ADD MEMBER [app-rapports-prod];
-- À exécuter par un administrateur Entra ID du serveur, connecté à la base concernée.
```

### Exercice 2 — Erreur de manipulation

À 10 h 05, un développeur a exécuté un `DELETE` sans `WHERE` sur une table de production. Que faites-vous ?

```solution-text
Restauration à un instant donné juste avant l'erreur (par exemple 10 h 04) vers une NOUVELLE base
(az sql db restore ... --dest-name ... --time "<10 h 04 en UTC>"). On récupère ensuite les lignes
supprimées depuis la base restaurée vers la base de production, puis on supprime la copie.
Attention : l'heure de --time est exprimée en UTC.
```

### Exercice 3 — Clé de partition

Un conteneur Cosmos DB stocke les événements de connexion des étudiants ; la requête principale est « les 50 dernières connexions d'un étudiant ». Entre `/date` (jour de connexion) et `/etudiantId`, que choisissez-vous ?

```solution-text
/etudiantId : forte cardinalité (beaucoup d'étudiants), répartition équilibrée, et la requête
principale ne lit qu'une partition. Avec /date, toutes les écritures du jour iraient dans la
même partition (partition chaude) et la requête par étudiant traverserait de nombreuses partitions.
```
"""

M4_L2 = r"""
## App Service : héberger une application web sans gérer de serveur

**Azure App Service** héberge des applications web et des API (Python, Node.js, .NET, Java, PHP, ou un conteneur personnalisé) sur Linux ou Windows. Microsoft gère le système, les correctifs et l'équilibrage de charge ; vous déployez votre code.

Deux ressources :

| Ressource | Rôle |
|---|---|
| **Plan App Service** (*App Service plan*) | Les machines qui exécutent les applications : système, région, **niveau** (taille et fonctionnalités), nombre d'instances. C'est lui qui est facturé |
| **Application web** (*web app*) | Votre application, hébergée sur un plan ; plusieurs applications peuvent partager un plan |

> Équivalence AWS : App Service se rapproche d'Elastic Beanstalk (ou d'App Runner pour les conteneurs).

Les fonctionnalités disponibles (emplacements de déploiement, mise à l'échelle automatique, intégration réseau…) dépendent du **niveau** du plan. Les noms des niveaux et leurs tarifs évoluent : consultez la documentation au moment de choisir.

```bash
az appservice plan create --name asp-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --location francecentral --is-linux --sku <niveau>

az webapp list-runtimes --os linux --output table     # piles disponibles (ex. PYTHON:3.12)

az webapp create --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --plan asp-smkacademy-dev-frc --runtime "PYTHON:3.12"
```

L'application est servie à l'adresse `https://app-smkacademy-dev-frc.azurewebsites.net` (le nom doit donc être globalement unique ; le format de ce nom d'hôte par défaut peut varier pour les applications récentes).

## Configurer en sécurité

```bash
az webapp update --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc --https-only true
az webapp config set --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --ftps-state Disabled --min-tls-version 1.2 --always-on true
az webapp identity assign --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc

az webapp config appsettings set --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --settings ENVIRONNEMENT=dev \
  "CLE_PARTENAIRE=@Microsoft.KeyVault(SecretUri=https://kv-smkacademy-dev-frc.vault.azure.net/secrets/api-partenaire/)"
```

Les **paramètres d'application** (*app settings*) deviennent des **variables d'environnement** du processus : votre code lit `os.environ["ENVIRONNEMENT"]`. Les valeurs sensibles passent par des références Key Vault (module 2). `--always-on` évite que l'application soit déchargée après une période d'inactivité (non disponible sur tous les niveaux).

## Déployer

Plusieurs méthodes, de la plus simple à la plus industrielle :

```bash
# Archive ZIP du code (les dépendances Python peuvent être installées lors du déploiement)
az webapp deploy --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --src-path app.zip --type zip

# Suivre les journaux en direct
az webapp log tail --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc
```

En équipe, on déploie depuis un pipeline (GitHub Actions, Azure Pipelines) qui s'authentifie auprès d'Azure par **fédération d'identité** (OpenID Connect) plutôt qu'avec un secret stocké.

## Emplacements de déploiement et mise à l'échelle

Un **emplacement de déploiement** (*deployment slot*) est une copie de l'application avec sa propre adresse, par exemple `staging`. On déploie et on teste dans `staging`, puis on **permute** (*swap*) avec la production : la bascule se fait sans interruption et se défait par une nouvelle permutation.

```bash
az webapp deployment slot create --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc --slot staging
az webapp deployment slot swap --name app-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --slot staging --target-slot production
```

Mise à l'échelle :

- **verticale** (*scale up*) : changer le niveau du plan, pour des instances plus puissantes ;
- **horizontale** (*scale out*) : augmenter le nombre d'instances, manuellement ou par des règles automatiques (processeur, mémoire, file d'attente…).

Une application mise à l'échelle horizontalement doit être **sans état** : pas de session ni de fichier stockés sur l'instance ; utilisez une base, un cache ou Blob Storage.

Réseau : l'**intégration au réseau virtuel** permet à l'application de joindre des ressources privées (sortant) ; un **point de terminaison privé** rend l'application elle-même privée (entrant). App Service propose aussi une **authentification intégrée** (Entra ID, autres fournisseurs) sans code.

## Azure Functions : le serverless piloté par les événements

**Azure Functions** exécute du code en réponse à des **déclencheurs** (*triggers*) : requête HTTP, minuteur, nouveau blob, message dans une file, modification dans Cosmos DB… Vous n'écrivez que la fonction ; la plateforme gère l'exécution et la mise à l'échelle.

> Équivalence AWS : Azure Functions correspond à AWS Lambda.

| Notion | Rôle |
|---|---|
| **Déclencheur** | Ce qui lance la fonction (exactement un par fonction) |
| **Liaison d'entrée** (*input binding*) | Donnée lue automatiquement (un blob, un document…) |
| **Liaison de sortie** (*output binding*) | Donnée écrite automatiquement (message, blob…) |
| **Application de fonctions** (*function app*) | Unité de déploiement et de configuration, qui contient une ou plusieurs fonctions |

Plusieurs **plans d'hébergement** existent : des plans serverless facturés à l'usage (Microsoft met en avant le plan **Flex Consumption** pour les nouvelles applications), un plan Premium (instances préchauffées, réseau privé), l'exécution sur un plan App Service dédié ou dans Container Apps. Les caractéristiques de chaque plan (démarrage à froid, durée maximale d'exécution, réseau) évoluent : comparez-les dans la documentation.

## Une fonction en Python

Avec le modèle de programmation Python v2, les déclencheurs se déclarent par des décorateurs. Ce code nécessite le paquet `azure-functions` et le runtime Functions (non exécuté ici) :

```python
import logging
import azure.functions as func

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="bonjour", methods=["GET"])
def bonjour(req: func.HttpRequest) -> func.HttpResponse:
    nom = req.params.get("nom", "visiteur")
    return func.HttpResponse(f"Bonjour {nom} !", status_code=200)

@app.timer_trigger(schedule="0 0 2 * * *", arg_name="minuteur")
def nettoyage_nocturne(minuteur: func.TimerRequest) -> None:
    logging.info("Nettoyage des fichiers temporaires")
```

L'expression du minuteur est au format **NCRONTAB** à six champs : seconde, minute, heure, jour, mois, jour de la semaine. `0 0 2 * * *` signifie « tous les jours à 2 h 00 » (en UTC par défaut). `AuthLevel.FUNCTION` exige une **clé de fonction** dans l'appel ; pour une API exposée, préférez une authentification Entra ID ou une passerelle comme API Management.

Outils de développement (Azure Functions Core Tools) :

```bash
func init smk-fonctions --python
func new --name bonjour --template "HTTP trigger"
func start                                   # exécution locale
func azure functionapp publish func-smkacademy-dev-frc
```

Une application de fonctions a besoin d'un **compte de stockage** (paramètre `AzureWebJobsStorage`), auquel elle peut accéder par identité managée. Le fichier `local.settings.json`, qui contient la configuration locale, ne doit **jamais** être commité.

## App Service ou Functions ?

| Critère | App Service | Functions |
|---|---|---|
| Forme du code | Application web complète | Fonctions courtes déclenchées par des événements |
| Charge | Continue | Intermittente, par pics |
| Facturation | Plan (instances) | À l'exécution (plans serverless) ou plan dédié |
| Exemple SMK | Le site de la plateforme | Générer un certificat PDF quand un quiz est réussi |

## À retenir

- App Service = plan (machines, niveau, instances) + applications web hébergées dessus.
- HTTPS uniquement, TLS minimal, FTPS désactivé, identité managée, paramètres via variables d'environnement et références Key Vault.
- Emplacements de déploiement et permutation pour des mises en production sans interruption.
- Functions : un déclencheur par fonction, des liaisons d'entrée et de sortie, plusieurs plans d'hébergement.
- Ne commitez jamais `local.settings.json` ; préférez Entra ID aux clés de fonction pour les API sensibles.

## Exercices

### Exercice 1 — Durcir une application

Écrivez les commandes qui imposent HTTPS, désactivent FTP/FTPS et fixent TLS 1.2 minimum sur `app-catalogue-prod`, dans le groupe `rg-catalogue-prod`.

```solution-bash
az webapp update --name app-catalogue-prod --resource-group rg-catalogue-prod --https-only true
az webapp config set --name app-catalogue-prod --resource-group rg-catalogue-prod \
  --ftps-state Disabled --min-tls-version 1.2
```

### Exercice 2 — Expression de minuteur

Écrivez l'expression NCRONTAB d'une fonction qui s'exécute toutes les 15 minutes, puis celle d'une fonction qui s'exécute du lundi au vendredi à 7 h 30.

```solution-text
Toutes les 15 minutes : 0 */15 * * * *
Du lundi au vendredi à 7 h 30 : 0 30 7 * * 1-5
(six champs : seconde, minute, heure, jour, mois, jour de la semaine ; fuseau UTC par défaut)
```

### Exercice 3 — Mise en production sûre

Décrivez une mise en production d'App Service qui permet un retour arrière immédiat.

```solution-text
1. Déployer la nouvelle version dans l'emplacement « staging ».
2. Tester l'adresse de staging (tests automatiques, vérification manuelle).
3. Permuter staging et production (az webapp deployment slot swap) : bascule sans interruption.
4. En cas de problème, permuter à nouveau : l'ancienne version, restée dans staging, revient en production.
Attention aux paramètres « collants » à un emplacement (slot settings) qui ne suivent pas la permutation.
```
"""

M4_L3 = r"""
## Pourquoi des conteneurs sur Azure ?

Un **conteneur** emballe une application avec ses dépendances dans une **image** portable : ce qui tourne sur le poste du développeur tourne à l'identique dans le cloud. Azure propose plusieurs façons d'exécuter des conteneurs, du plus simple au plus complet :

| Service | Pour | Vous gérez | Équivalent AWS courant |
|---|---|---|---|
| **Azure Container Instances** (ACI) | Un conteneur ponctuel, une tâche | Presque rien | ECS sur Fargate (tâche isolée) |
| **App Service** (conteneur) | Une application web en conteneur | L'image | App Runner |
| **Azure Container Apps** | Microservices, API, tâches, mise à l'échelle à zéro | Images, règles d'échelle | App Runner / ECS sur Fargate |
| **Azure Kubernetes Service** (AKS) | Plateforme Kubernetes complète | Charges Kubernetes, pools de nœuds, mises à jour | EKS |

Dans tous les cas, il faut un endroit où stocker les images : **Azure Container Registry**.

## Azure Container Registry (ACR)

**ACR** est un registre privé d'images de conteneurs (et d'autres artefacts OCI). Son nom (de 5 à 50 caractères alphanumériques) est global : `acrsmkacademydev.azurecr.io`.

```bash
az acr create --name acrsmkacademydev --resource-group rg-smkacademy-dev-frc \
  --location francecentral --sku <niveau>

# Construire l'image DANS Azure à partir du Dockerfile local (pas besoin de Docker sur le poste)
az acr build --registry acrsmkacademydev --image catalogue:1.0.0 .

az acr repository list --name acrsmkacademydev --output table
az acr repository show-tags --name acrsmkacademydev --repository catalogue --output table
```

Un Dockerfile minimal pour une API Python (les images de base et leurs versions sont à adapter) :

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
USER 1000
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
```

Sécurité du registre :

- laissez l'**utilisateur administrateur** désactivé (c'est le réglage par défaut) : il partage un mot de passe unique ;
- donnez le rôle **AcrPull** à l'identité managée de l'application qui tire les images, **AcrPush** au pipeline qui les publie ;
- utilisez des **étiquettes immuables** et explicites (`1.0.0`, ou l'empreinte du commit) plutôt que `latest` ;
- activez l'analyse des vulnérabilités (Microsoft Defender pour les conteneurs) ;
- certains niveaux du registre offrent la géoréplication et les points de terminaison privés.

## Azure Container Apps

**Container Apps** exécute des conteneurs sans gérer Kubernetes (le service repose sur Kubernetes, KEDA et Envoy, mais les masque). Concepts :

| Notion | Rôle |
|---|---|
| **Environnement** | Frontière commune (réseau, journaux) pour un groupe d'applications |
| **Application de conteneur** | Votre service, défini par une image et une configuration |
| **Révision** | Instantané immuable de la configuration ; chaque modification significative en crée une |
| **Entrée** (*ingress*) | Exposition HTTP(S) externe (Internet) ou interne (environnement seulement) |
| **Règles d'échelle** | Nombre de réplicas selon le trafic HTTP, une file de messages, le processeur… avec possibilité de descendre à **zéro** |
| **Tâches** (*jobs*) | Conteneurs qui s'exécutent jusqu'à la fin : manuellement, sur planning ou sur événement |

```bash
az extension add --name containerapp --upgrade
az provider register --namespace Microsoft.App
az provider register --namespace Microsoft.OperationalInsights

az containerapp env create --name cae-smkacademy-dev --resource-group rg-smkacademy-dev-frc \
  --location francecentral

az containerapp create --name ca-catalogue --resource-group rg-smkacademy-dev-frc \
  --environment cae-smkacademy-dev \
  --image acrsmkacademydev.azurecr.io/catalogue:1.0.0 \
  --registry-server acrsmkacademydev.azurecr.io --registry-identity system \
  --target-port 8000 --ingress external \
  --cpu 0.5 --memory 1.0Gi --min-replicas 0 --max-replicas 5 \
  --scale-rule-name http-charge --scale-rule-type http --scale-rule-http-concurrency 50
```

`--registry-identity system` fait tirer l'image par l'identité managée système de l'application, sans mot de passe : la CLI active l'identité et tente de lui accorder AcrPull sur le registre ; si vous n'avez pas le droit de créer des affectations de rôle, un administrateur doit le faire. Les combinaisons processeur/mémoire autorisées sont listées dans la documentation.

> `--min-replicas 0` réduit les coûts d'une application peu utilisée, mais la première requête après une période d'inactivité subit un **démarrage à froid**. Pour une API sensible à la latence, gardez au moins un réplica.

## Révisions et déploiement progressif

```bash
# Nouvelle version : crée une nouvelle révision
az containerapp update --name ca-catalogue --resource-group rg-smkacademy-dev-frc \
  --image acrsmkacademydev.azurecr.io/catalogue:1.1.0

az containerapp revision list --name ca-catalogue --resource-group rg-smkacademy-dev-frc --output table

# En mode « révisions multiples » : répartir le trafic entre deux révisions
az containerapp ingress traffic set --name ca-catalogue --resource-group rg-smkacademy-dev-frc \
  --revision-weight ca-catalogue--v1=80 ca-catalogue--v2=20

az containerapp logs show --name ca-catalogue --resource-group rg-smkacademy-dev-frc --follow
```

Les noms de révision ci-dessus sont des exemples : affichez les vôtres avec `revision list`. En mode révision unique (par défaut), la nouvelle révision remplace l'ancienne dès qu'elle est prête.

Les **secrets** de l'application peuvent référencer Key Vault via l'identité managée ; les variables d'environnement référencent les secrets par leur nom (`secretref:`).

## Aperçu d'AKS

**Azure Kubernetes Service** fournit un cluster Kubernetes dont le **plan de contrôle** (serveur d'API, etcd, planificateur) est géré par Azure. Vous gérez les **pools de nœuds** (des groupes de machines virtuelles identiques qui exécutent vos pods), les mises à niveau de version, et toutes les ressources Kubernetes (déploiements, services, entrées…).

```bash
az aks create --name aks-smkacademy-dev --resource-group rg-smkacademy-dev-frc \
  --node-count 2 --enable-managed-identity --generate-ssh-keys \
  --attach-acr acrsmkacademydev --zones 1 2 3

az aks get-credentials --name aks-smkacademy-dev --resource-group rg-smkacademy-dev-frc
kubectl get nodes
```

Fonctions importantes : **pool système** (composants critiques) et **pools utilisateur** (vos applications), **mise à l'échelle automatique du cluster**, intégration Entra ID pour l'accès au cluster, **Workload ID** (identité de charge de travail) pour que les pods utilisent une identité managée, choix du modèle réseau (Azure CNI…).

AKS est puissant mais exigeant : il suppose de maîtriser Kubernetes (formation dédiée sur SMK Academy). Pour la plupart des API et microservices, **Container Apps** est un meilleur point de départ.

## À retenir

- ACR stocke les images ; `az acr build` construit dans Azure ; AcrPull pour l'identité de l'application.
- Pas d'utilisateur administrateur sur le registre, des étiquettes de version explicites plutôt que `latest`.
- Container Apps : environnement, applications, révisions, entrée, règles d'échelle jusqu'à zéro.
- Les révisions permettent un déploiement progressif par répartition du trafic.
- AKS gère le plan de contrôle Kubernetes ; vous gérez nœuds, mises à niveau et charges.

## Exercices

### Exercice 1 — Choisir le service

Pour chaque cas, quel service de conteneurs ? (a) Un script de migration de données exécuté une fois par mois. (b) Trois microservices HTTP avec un trafic très variable, sans équipe Kubernetes. (c) Une plateforme existante de 40 services déjà décrite en manifestes Kubernetes, avec des opérateurs spécifiques.

```solution-text
(a) Une tâche Container Apps planifiée (ou Azure Container Instances) : le conteneur s'exécute
    jusqu'à la fin puis s'arrête.
(b) Azure Container Apps : mise à l'échelle automatique (jusqu'à zéro), révisions, sans gérer Kubernetes.
(c) AKS : les manifestes et opérateurs Kubernetes existants exigent un cluster Kubernetes complet.
```

### Exercice 2 — Tirer une image sans mot de passe

L'application `ca-catalogue` a une identité managée système dont l'object ID est dans `$PRINCIPAL_ID`. Écrivez l'affectation qui lui permet de tirer les images de `acrsmkacademydev`, et seulement cela.

```solution-bash
ACR_ID=$(az acr show --name acrsmkacademydev --query id --output tsv)
az role assignment create --assignee-object-id "$PRINCIPAL_ID" \
  --assignee-principal-type ServicePrincipal --role AcrPull --scope "$ACR_ID"
```

### Exercice 3 — Déploiement progressif

Vous voulez envoyer 10 % du trafic vers la nouvelle révision `ca-catalogue--v3`, le reste restant sur `ca-catalogue--v2`. Écrivez la commande et dites quel prérequis est nécessaire.

```solution-bash
# Prérequis : l'application doit être en mode « révisions multiples »
# (az containerapp revision set-mode --name ca-catalogue --resource-group <groupe> --mode multiple)
az containerapp ingress traffic set --name ca-catalogue --resource-group rg-smkacademy-dev-frc \
  --revision-weight ca-catalogue--v2=90 ca-catalogue--v3=10
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Automatiser et exploiter
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Pourquoi l'infrastructure as code ?

Créer des ressources à la main dans le portail ou avec des commandes isolées pose trois problèmes : on ne sait plus **exactement** ce qui a été fait, on ne peut pas **reproduire** l'environnement (développement identique à la production), et chaque modification est un risque.

L'**infrastructure as code** (IaC) décrit l'infrastructure dans des fichiers texte, **versionnés** dans Git, **relus** en revue de code et **déployés** automatiquement. Azure propose deux langages natifs :

- **ARM templates** (modèles Azure Resource Manager) : du JSON, verbeux mais universel ;
- **Bicep** : un langage plus concis, compilé en ARM. C'est l'option recommandée par Microsoft pour écrire de nouveaux modèles.

Terraform (HashiCorp) est une alternative multicloud répandue. Équivalence AWS : Bicep et ARM correspondent à CloudFormation.

> L'outil `bicep` n'est pas disponible dans l'environnement où cette formation a été rédigée : les modèles ont été relus attentivement mais pas compilés. Compilez-les vous-même (`az bicep build`) et lancez `what-if` avant tout déploiement.

## Déclaratif et idempotent

Un modèle est **déclaratif** : il décrit l'**état voulu**, pas les étapes. Azure Resource Manager compare avec l'existant et ne fait que ce qui est nécessaire. Déployer deux fois le même modèle ne crée pas de doublon : le déploiement est **idempotent**.

## Un premier fichier Bicep

```bicep
@description('Région de déploiement')
param location string = resourceGroup().location

@allowed([
  'dev'
  'prod'
])
param env string = 'dev'

@minLength(3)
@maxLength(7)
param prefixe string = 'stsmk'

var nomStockage = '${prefixe}${env}${uniqueString(resourceGroup().id)}'

resource stockage 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: nomStockage
  location: location
  sku: {
    name: env == 'prod' ? 'Standard_ZRS' : 'Standard_LRS'
  }
  kind: 'StorageV2'
  tags: {
    env: env
    projet: 'smkacademy'
  }
  properties: {
    minimumTlsVersion: 'TLS1_2'
    allowBlobPublicAccess: false
    allowSharedKeyAccess: false
    supportsHttpsTrafficOnly: true
  }
}

output idStockage string = stockage.id
output pointBlob string = stockage.properties.primaryEndpoints.blob
```

Lecture ligne par ligne :

- `param` déclare un **paramètre**, avec un type et une valeur par défaut facultative. Les **décorateurs** (`@description`, `@allowed`, `@minLength`, `@maxLength`, `@secure`) documentent et valident.
- `var` déclare une **variable** calculée. `'${...}'` est une **interpolation** de chaîne ; les chaînes Bicep s'écrivent entre **apostrophes**.
- `uniqueString(resourceGroup().id)` produit une chaîne de 13 caractères, toujours la même pour un même groupe de ressources : pratique pour les noms globaux. Ici le nom fait au plus 7 + 4 + 13 = 24 caractères, la limite d'un compte de stockage, d'où le `@maxLength(7)`.
- `resource <nom-symbolique> '<type>@<version-d-API>'` déclare une ressource. Le **nom symbolique** (`stockage`) sert à y faire référence dans le fichier ; le vrai nom Azure est la propriété `name`.
- `env == 'prod' ? ... : ...` est une expression conditionnelle.
- `output` expose des valeurs après le déploiement.

Les **versions d'API** (`2023-01-01`) fixent le schéma des propriétés. Elles évoluent ; l'extension Bicep de Visual Studio Code propose les versions disponibles et signale les propriétés invalides.

## Références et dépendances

Bicep déduit l'**ordre de déploiement** des références : si une ressource utilise `stockage.id` ou `stockage.properties…`, elle sera déployée après `stockage`, sans déclaration explicite.

```bicep
resource serviceBlob 'Microsoft.Storage/storageAccounts/blobServices@2023-01-01' = {
  parent: stockage
  name: 'default'
}

resource conteneur 'Microsoft.Storage/storageAccounts/blobServices/containers@2023-01-01' = {
  parent: serviceBlob
  name: 'supports-cours'
  properties: {
    publicAccess: 'None'
  }
}

// Ressource déjà existante, non gérée par ce fichier : on la référence avec « existing »
resource coffre 'Microsoft.KeyVault/vaults@2023-07-01' existing = {
  name: 'kv-smkacademy-dev-frc'
}
```

`parent` déclare une ressource enfant ; `existing` référence une ressource sans la créer ni la modifier.

## Affectation de rôle en Bicep

Le nom d'une affectation de rôle doit être un GUID. La fonction `guid(...)` en génère un, déterministe, à partir de chaînes : redéployer ne crée pas de doublon.

```bicep
param principalIdApp string

// Identifiant du rôle intégré « Storage Blob Data Contributor » (identique dans tous les locataires)
var roleBlobContributor = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')

resource accesBlob 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(stockage.id, principalIdApp, roleBlobContributor)
  scope: stockage
  properties: {
    roleDefinitionId: roleBlobContributor
    principalId: principalIdApp
    principalType: 'ServicePrincipal'
  }
}
```

`scope: stockage` place l'affectation sur le compte de stockage seul : moindre privilège.

## Boucles, conditions et modules

```bicep
param conteneurs array = [
  'supports-cours'
  'certificats'
]
param activerJournaux bool = false

resource lesConteneurs 'Microsoft.Storage/storageAccounts/blobServices/containers@2023-01-01' = [for nom in conteneurs: {
  parent: serviceBlob
  name: nom
}]

resource journaux 'Microsoft.OperationalInsights/workspaces@2022-10-01' = if (activerJournaux) {
  name: 'log-smkacademy-${env}'
  location: location
}
```

Un **module** est un fichier Bicep réutilisé par un autre, avec ses paramètres et ses sorties :

```bicep
module reseau './modules/reseau.bicep' = {
  name: 'deploiement-reseau'
  params: {
    location: location
    plageAdresses: '10.10.0.0/16'
  }
}

output idSousReseauWeb string = reseau.outputs.idSousReseauWeb
```

## Fichiers de paramètres et déploiement

Un fichier `.bicepparam` fournit les valeurs d'un environnement :

```bicep
using './main.bicep'

param env = 'prod'
param prefixe = 'stsmk'
```

```bash
# 1. Prévisualiser les changements, sans rien modifier
az deployment group what-if --resource-group rg-smkacademy-dev-frc \
  --template-file main.bicep --parameters main.dev.bicepparam

# 2. Déployer
az deployment group create --resource-group rg-smkacademy-dev-frc \
  --template-file main.bicep --parameters main.dev.bicepparam

# Compiler en ARM JSON (pour inspection) ; décompiler un modèle ARM existant en Bicep
az bicep build --file main.bicep
az bicep decompile --file modele.json
```

`az deployment group` déploie dans un groupe de ressources ; `az deployment sub` (avec `targetScope = 'subscription'` dans le fichier) déploie au niveau de l'abonnement, par exemple pour créer des groupes de ressources ou affecter des stratégies.

Deux **modes** : **incrémentiel** (par défaut) ajoute et met à jour, sans supprimer ce qui n'est pas dans le modèle ; **complet** supprime du groupe de ressources tout ce que le modèle ne décrit pas. Le mode complet est dangereux : préférez les **piles de déploiement** (*deployment stacks*) si vous voulez que les ressources retirées du modèle soient supprimées de façon contrôlée.

## Aperçu des modèles ARM

`az bicep build` transforme le premier fichier de la leçon en un modèle ARM proche de celui-ci (version simplifiée : la sortie réelle ajoute des métadonnées) :

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "location": {
      "type": "string",
      "defaultValue": "[resourceGroup().location]",
      "metadata": { "description": "Région de déploiement" }
    },
    "env": {
      "type": "string",
      "defaultValue": "dev",
      "allowedValues": ["dev", "prod"]
    },
    "prefixe": {
      "type": "string",
      "defaultValue": "stsmk",
      "minLength": 3,
      "maxLength": 7
    }
  },
  "variables": {
    "nomStockage": "[format('{0}{1}{2}', parameters('prefixe'), parameters('env'), uniqueString(resourceGroup().id))]"
  },
  "resources": [
    {
      "type": "Microsoft.Storage/storageAccounts",
      "apiVersion": "2023-01-01",
      "name": "[variables('nomStockage')]",
      "location": "[parameters('location')]",
      "sku": { "name": "[if(equals(parameters('env'), 'prod'), 'Standard_ZRS', 'Standard_LRS')]" },
      "kind": "StorageV2",
      "tags": { "env": "[parameters('env')]", "projet": "smkacademy" },
      "properties": {
        "minimumTlsVersion": "TLS1_2",
        "allowBlobPublicAccess": false,
        "allowSharedKeyAccess": false,
        "supportsHttpsTrafficOnly": true
      }
    }
  ],
  "outputs": {
    "idStockage": {
      "type": "string",
      "value": "[resourceId('Microsoft.Storage/storageAccounts', variables('nomStockage'))]"
    },
    "pointBlob": {
      "type": "string",
      "value": "[reference(resourceId('Microsoft.Storage/storageAccounts', variables('nomStockage')), '2023-01-01').primaryEndpoints.blob]"
    }
  }
}
```

Les expressions ARM s'écrivent entre crochets (`[parameters('env')]`). Vous rencontrerez ce format dans les exports du portail (« Exporter le modèle ») et dans d'anciens projets ; écrivez les nouveaux en Bicep.

## À retenir

- L'IaC rend l'infrastructure reproductible, relisible et versionnée ; Bicep se compile en ARM JSON.
- `param`, `var`, `resource 'type@version'`, `output` ; chaînes entre apostrophes, interpolation `${}`.
- Les références créent les dépendances ; `parent` pour les enfants, `existing` pour référencer.
- `guid()` donne des noms d'affectation de rôle déterministes ; `uniqueString()` des suffixes stables.
- Toujours `what-if` avant `create` ; mode incrémentiel par défaut, mode complet à manier avec prudence.

## Exercices

### Exercice 1 — Paramètre sécurisé

Déclarez un paramètre `cleApiPartenaire` de type chaîne qui ne doit jamais apparaître dans l'historique des déploiements, puis expliquez pourquoi il vaut mieux encore éviter ce paramètre.

```solution-bicep
@secure()
@description('Clé API du partenaire (préférez une référence Key Vault)')
param cleApiPartenaire string
```

```solution-text
@secure() masque la valeur dans l'historique des déploiements et les journaux.
Mieux encore : stocker la clé une seule fois dans Key Vault, et ne passer au modèle que
le nom du secret (référence Key Vault dans les paramètres de l'application) ;
la valeur ne transite alors jamais par le pipeline de déploiement.
```

### Exercice 2 — Lire un what-if

Un `what-if` affiche `- Delete` pour un compte de stockage alors que vous vouliez seulement ajouter une étiquette. Quelle peut être la cause ?

```solution-text
Le déploiement est probablement en mode complet (--mode Complete) et le compte de stockage n'est
pas décrit dans le modèle : Azure supprimerait tout ce qui n'y figure pas. Autre cause possible :
le nom calculé a changé (paramètre ou uniqueString différent), ce qui crée une nouvelle ressource.
Dans tous les cas, ne pas déployer : corriger le mode ou le modèle, puis relancer what-if.
```

### Exercice 3 — Écrire une ressource

Écrivez en Bicep un espace de travail Log Analytics nommé `log-smkacademy-dev`, dans la région du paramètre `location`, avec une rétention de 30 jours.

```solution-bicep
resource espaceJournaux 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: 'log-smkacademy-dev'
  location: location
  properties: {
    retentionInDays: 30
  }
}
```
"""

M5_L2 = r"""
## Superviser : savoir avant les utilisateurs

Une application en production doit être **observée** : est-elle disponible ? lente ? qui a supprimé cette ressource ? **Azure Monitor** est la plateforme qui collecte et analyse ces données. Elle manipule deux grandes familles :

| Données | Nature | Exemples | Où |
|---|---|---|---|
| **Métriques** | Valeurs numériques horodatées, légères | Pourcentage de processeur, requêtes par seconde | Base de métriques d'Azure Monitor |
| **Journaux** (*logs*) | Événements riches, interrogeables | Requêtes HTTP, erreurs, journaux d'audit | Espace de travail **Log Analytics** |

> Équivalence AWS : Azure Monitor joue le rôle de CloudWatch (métriques, journaux, alarmes) ; le journal d'activité correspond à CloudTrail.

## Les sources de données

- Le **journal d'activité** (*activity log*) : les opérations du plan de contrôle sur l'abonnement (qui a créé, modifié, supprimé quoi, et quand).
- Les **journaux de ressource** : ce qui se passe **dans** la ressource (accès aux secrets de Key Vault, requêtes SQL, accès aux blobs). Ils ne sont pas collectés par défaut : il faut créer des **paramètres de diagnostic** (*diagnostic settings*).
- **Application Insights** : la supervision applicative (requêtes, dépendances, exceptions, traces) instrumentée par un SDK ou OpenTelemetry, ou activée sans code sur App Service pour certains langages.
- L'**agent Azure Monitor** sur les VM, configuré par des règles de collecte de données.

```bash
az monitor log-analytics workspace create --workspace-name log-smkacademy-dev \
  --resource-group rg-smkacademy-dev-frc --location francecentral

WS_ID=$(az monitor log-analytics workspace show --workspace-name log-smkacademy-dev \
  --resource-group rg-smkacademy-dev-frc --query id --output tsv)

# Envoyer tous les journaux et métriques du coffre de clés vers l'espace de travail
az monitor diagnostic-settings create --name vers-log-analytics --resource "$KV_ID" \
  --workspace "$WS_ID" \
  --logs '[{"categoryGroup": "allLogs", "enabled": true}]' \
  --metrics '[{"category": "AllMetrics", "enabled": true}]'
```

## Interroger avec KQL

Log Analytics s'interroge en **KQL** (*Kusto Query Language*) : on part d'une table et on enchaîne des opérateurs avec `|`.

```kusto
AppRequests
| where TimeGenerated > ago(1h)
| summarize requetes = count(), echecs = countif(Success == false), p95_ms = percentile(DurationMs, 95)
    by bin(TimeGenerated, 5m)
| order by TimeGenerated asc
```

```kusto
AzureActivity
| where TimeGenerated > ago(1d)
| where OperationNameValue endswith "/DELETE" and ActivityStatusValue == "Success"
| project TimeGenerated, Caller, OperationNameValue, ResourceGroup
```

La première requête trace le volume, les échecs et le 95e centile de durée des requêtes d'une application (table d'Application Insights basé sur un espace de travail) ; la seconde liste les suppressions réussies de la journée et leur auteur. Les tables disponibles et leurs colonnes dépendent des sources connectées : explorez le schéma dans l'éditeur de requêtes avant d'écrire.

## Alertes et groupes d'actions

Une **règle d'alerte** surveille une condition ; quand elle est remplie, elle déclenche un **groupe d'actions** (e-mail, SMS, webhook, fonction, runbook d'automatisation…).

| Type d'alerte | Surveille | Exemple |
|---|---|---|
| Métrique | Une métrique dépasse un seuil | Processeur moyen > 80 % pendant 5 minutes |
| Recherche dans les journaux | Le résultat d'une requête KQL | Plus de 10 réponses 5xx en 5 minutes |
| Journal d'activité | Une opération du plan de contrôle | Suppression d'un groupe de ressources |
| Intégrité des services | Un incident Azure dans votre région | Dégradation du service SQL Database |

```bash
az monitor action-group create --name ag-equipe-web --resource-group rg-smkacademy-dev-frc \
  --short-name equipeweb --action email astreinte astreinte@exemple.fr

az monitor metrics alert create --name cpu-eleve --resource-group rg-smkacademy-dev-frc \
  --scopes "$VM_ID" --condition "avg Percentage CPU > 80" \
  --window-size 5m --evaluation-frequency 1m --severity 2 --action ag-equipe-web
```

> Une alerte utile est **actionnable** : quelqu'un sait quoi faire en la recevant. Trop d'alertes non pertinentes finissent ignorées (« fatigue d'alerte »).

## Haute disponibilité : mesurer l'objectif

Deux indicateurs guident la conception :

- **RTO** (*recovery time objective*) : durée maximale acceptable d'interruption ;
- **RPO** (*recovery point objective*) : quantité maximale de données que l'on accepte de perdre, exprimée en temps.

Les engagements de disponibilité (SLA) de chaque service figurent dans la documentation de Microsoft et dépendent souvent de la configuration (zones, nombre d'instances) ; vérifiez-les plutôt que de les retenir. Le calcul suivant, avec des valeurs **hypothétiques**, montre deux principes : des composants **en série** multiplient leurs disponibilités (l'ensemble est moins disponible que chacun), des instances **en parallèle** se compensent.

```python
def serie(*dispos):
    total = 1.0
    for d in dispos:
        total *= d
    return total

def parallele(d, n):
    return 1 - (1 - d) ** n

app, base = 0.999, 0.9995          # valeurs hypothétiques, pas des SLA réels
chaine = serie(app, base)
print(f"Application + base en série : {chaine:.4%}")
print(f"Indisponibilité annuelle : {(1 - chaine) * 365 * 24:.1f} h")
deux_instances = parallele(app, 2)
print(f"Deux instances de l'application en parallèle : {deux_instances:.4%}")
print(f"Avec la base : {serie(deux_instances, base):.4%}")
```

```text
Application + base en série : 99.8500%
Indisponibilité annuelle : 13.1 h
Deux instances de l'application en parallèle : 99.9999%
Avec la base : 99.9499%
```

Le maillon le plus faible (ici la base) limite l'ensemble : la redondance doit couvrir **chaque** composant critique. Ce calcul suppose aussi des pannes indépendantes, ce qui n'est vrai que si les instances sont dans des zones différentes.

## Les briques de la haute disponibilité

| Besoin | Service ou fonction |
|---|---|
| Plusieurs VM identiques, mise à l'échelle automatique | **Groupes de machines virtuelles identiques** (*virtual machine scale sets*), répartis sur les zones |
| Répartir le trafic TCP/UDP dans une région | **Azure Load Balancer** (couche 4) |
| Répartir le trafic HTTP(S) dans une région, pare-feu applicatif | **Application Gateway** (couche 7, WAF) |
| Point d'entrée mondial, CDN, WAF, bascule entre régions | **Azure Front Door** |
| Répartition par DNS entre régions | **Traffic Manager** |
| Base SQL qui survit à la perte d'une zone ou d'une région | Redondance interzone ; **groupes de basculement** entre régions |
| Stockage qui survit à une zone ou une région | ZRS, GRS, GZRS (module 3) |

Pour les services PaaS, la haute disponibilité passe souvent par une simple option (redondance interzone d'App Service, de SQL Database, de Container Apps selon le niveau choisi).

## Sauvegarde et reprise après sinistre

La haute disponibilité protège contre les pannes ; elle ne protège **pas** contre une suppression ou une corruption, qui sont répliquées instantanément. Il faut aussi des **sauvegardes**.

- **Azure Backup** sauvegarde VM, disques, partages Azure Files, bases SQL Server ou SAP HANA dans des VM, blobs… dans un **coffre Recovery Services** ou un **coffre de sauvegarde**, selon des **stratégies** (fréquence, rétention). La suppression réversible et l'immuabilité des sauvegardes protègent contre un attaquant qui voudrait effacer vos sauvegardes.
- **Azure Site Recovery** réplique des VM vers une autre région pour une **reprise après sinistre** avec un faible RPO.
- **SQL Database** : sauvegardes automatiques, restauration à un instant donné, géorestauration (module 4).
- **Stockage** : suppression réversible, contrôle de version, restauration à un instant donné pour les blobs de blocs.

```bash
az backup vault create --name rsv-smkacademy-dev --resource-group rg-smkacademy-dev-frc \
  --location francecentral

az backup protection enable-for-vm --resource-group rg-smkacademy-dev-frc \
  --vault-name rsv-smkacademy-dev --vm vm-outils-dev --policy-name DefaultPolicy
```

> Une sauvegarde qui n'a jamais été restaurée n'est qu'une hypothèse. Planifiez des **tests de restauration** réguliers et mesurez le temps réel : c'est votre RTO effectif.

Le **Well-Architected Framework** de Microsoft regroupe ces bonnes pratiques en cinq piliers : fiabilité, sécurité, optimisation des coûts, excellence opérationnelle, efficacité des performances.

## À retenir

- Azure Monitor : métriques (numériques, légères) et journaux (Log Analytics, KQL).
- Les journaux de ressource exigent des paramètres de diagnostic ; le journal d'activité trace le plan de contrôle.
- Règle d'alerte + groupe d'actions ; des alertes peu nombreuses et actionnables.
- RTO = durée d'interruption tolérée, RPO = perte de données tolérée ; en série les disponibilités se multiplient.
- Zones, équilibreurs de charge, groupes de basculement pour la disponibilité ; Azure Backup et tests de restauration contre la perte de données.

## Exercices

### Exercice 1 — Requête KQL

Écrivez une requête qui compte, sur les 24 dernières heures, les requêtes en échec de la table `AppRequests` par code de résultat (`ResultCode`), de la plus fréquente à la moins fréquente.

```solution-kusto
AppRequests
| where TimeGenerated > ago(24h)
| where Success == false
| summarize nombre = count() by ResultCode
| order by nombre desc
```

### Exercice 2 — RPO et RTO

La base de SMK Academy est sauvegardée toutes les 12 heures et sa restauration prend environ 2 heures. Quels sont le RPO et le RTO effectifs ? L'équipe exige de ne pas perdre plus de 15 minutes de données : que proposez-vous ?

```solution-text
RPO effectif : jusqu'à 12 heures de données perdues (une panne juste avant la sauvegarde suivante).
RTO effectif : environ 2 heures (plus le temps de détection et de décision).
Pour un RPO de 15 minutes, des sauvegardes toutes les 12 heures ne suffisent pas : avec Azure SQL
Database, la restauration à un instant donné s'appuie sur les sauvegardes du journal des
transactions, et la géoréplication ou un groupe de basculement réduisent encore la perte
en cas de sinistre régional. Vérifier les garanties exactes dans la documentation et tester.
```

### Exercice 3 — Disponibilité composée

Avec des disponibilités hypothétiques de 99,9 % pour l'application et 99,9 % pour la base, en série, quelle est la disponibilité de l'ensemble ? Calculez-la en Python.

```solution-python
print(f"{0.999 * 0.999:.4%}")
```

```text
99.8001%
```
"""

M5_L3 = r"""
## Le projet

Vous allez déployer la **version de démonstration** de la plateforme SMK Academy sur Azure, en mobilisant toute la formation :

- une **application web** Python sur **App Service**, avec une **identité managée** ;
- une base **Azure SQL Database** avec authentification **Entra ID uniquement** ;
- un **compte de stockage** privé pour les supports de cours ;
- un **coffre Key Vault** pour la seule clé qui reste (l'API d'un partenaire) ;
- la **supervision** (Log Analytics, Application Insights, diagnostic du coffre) ;
- un **budget** avec alertes ;
- le tout décrit dans un **modèle Bicep**, suivi d'une **checklist sécurité et coûts**.

> Ce projet n'a pas été déployé : aucun abonnement n'était disponible lors de la rédaction, et l'outil `bicep` n'était pas installé. Le modèle a été relu ligne par ligne. Compilez-le (`az bicep build`), lancez `what-if`, et adaptez les versions d'API si l'outil le suggère. Déployez dans un abonnement de test et supprimez le groupe de ressources à la fin.

## Architecture

```text
Utilisateurs ──HTTPS──▶ App Service (app-smkacademy-dev-xxxxx)
                           │  identité managée système
                           ├──jeton Entra ID──▶ Azure SQL Database (Entra ID uniquement)
                           ├──jeton Entra ID──▶ Compte de stockage (Blob, sans accès anonyme ni clé)
                           ├──référence Key Vault──▶ Key Vault (RBAC, protection contre le vidage)
                           └──télémétrie──▶ Application Insights ──▶ Log Analytics
Key Vault ──paramètres de diagnostic──▶ Log Analytics
Budget du groupe de ressources ──alertes──▶ e-mail de l'équipe
```

## Étape 1 — Préparer

```bash
az login
az account set --subscription "smk-dev"
az group create --name rg-smkacademy-demo --location francecentral \
  --tags env=dev projet=smkacademy proprietaire=equipe-web

# Groupe Entra ID qui administrera le serveur SQL
az ad group create --display-name "Admins-SQL-SMK" --mail-nickname admins-sql-smk
az ad group show --group "Admins-SQL-SMK" --query id --output tsv
```

Ajoutez-vous au groupe (`az ad group member add`) pour pouvoir créer l'utilisateur de base de données à l'étape 4.

## Étape 2 — Le modèle `main.bicep`

```bicep
@description('Nom court de l\'application (lettres minuscules, 10 caractères au plus)')
@maxLength(10)
param appli string = 'smkacademy'

@allowed([
  'dev'
  'prod'
])
param env string = 'dev'

param location string = resourceGroup().location

@description('Niveau du plan App Service (consultez la documentation)')
param skuPlan string

@description('Objectif de service de la base (az sql db list-editions)')
param skuBase string

@description('Pile d\'exécution Linux, par exemple PYTHON|3.12')
param pileLinux string

@description('Nom et object ID du groupe Entra ID administrateur SQL')
param nomGroupeAdminSql string
param idGroupeAdminSql string

@description('Budget mensuel du groupe de ressources, dans la devise de facturation')
param montantBudget int
param debutBudget string
param emailAlertes string

var suffixe = take(uniqueString(resourceGroup().id), 5)
var nomBase = '${appli}-${env}-${suffixe}'
var etiquettes = {
  env: env
  projet: appli
  proprietaire: 'equipe-web'
}
// Rôles intégrés (identifiants identiques dans tous les locataires)
var roleBlobContributor = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
var roleSecretsUser = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')

// ---------- Supervision ----------
resource journaux 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: 'log-${nomBase}'
  location: location
  tags: etiquettes
  properties: {
    retentionInDays: 30
  }
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'appi-${nomBase}'
  location: location
  tags: etiquettes
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: journaux.id
  }
}

// ---------- Stockage ----------
resource stockage 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: 'st${replace(nomBase, '-', '')}'
  location: location
  tags: etiquettes
  sku: {
    name: env == 'prod' ? 'Standard_ZRS' : 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    minimumTlsVersion: 'TLS1_2'
    supportsHttpsTrafficOnly: true
    allowBlobPublicAccess: false
    allowSharedKeyAccess: false
  }
}

resource serviceBlob 'Microsoft.Storage/storageAccounts/blobServices@2023-01-01' = {
  parent: stockage
  name: 'default'
  properties: {
    deleteRetentionPolicy: {
      enabled: true
      days: 14
    }
    containerDeleteRetentionPolicy: {
      enabled: true
      days: 14
    }
  }
}

resource supports 'Microsoft.Storage/storageAccounts/blobServices/containers@2023-01-01' = {
  parent: serviceBlob
  name: 'supports-cours'
  properties: {
    publicAccess: 'None'
  }
}

// ---------- Key Vault ----------
resource coffre 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: 'kv-${nomBase}'
  location: location
  tags: etiquettes
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard'
    }
    enableRbacAuthorization: true
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
    enablePurgeProtection: true
  }
}

resource diagCoffre 'Microsoft.Insights/diagnosticSettings@2021-05-01-preview' = {
  name: 'vers-log-analytics'
  scope: coffre
  properties: {
    workspaceId: journaux.id
    logs: [
      {
        categoryGroup: 'allLogs'
        enabled: true
      }
    ]
    metrics: [
      {
        category: 'AllMetrics'
        enabled: true
      }
    ]
  }
}

// ---------- Base de données ----------
resource serveurSql 'Microsoft.Sql/servers@2021-11-01' = {
  name: 'sql-${nomBase}'
  location: location
  tags: etiquettes
  properties: {
    minimalTlsVersion: '1.2'
    administrators: {
      administratorType: 'ActiveDirectory'
      azureADOnlyAuthentication: true
      login: nomGroupeAdminSql
      sid: idGroupeAdminSql
      principalType: 'Group'
      tenantId: tenant().tenantId
    }
  }
}

// Démonstration uniquement : autorise les connexions venant de services Azure (tous abonnements).
// En production : publicNetworkAccess désactivé + point de terminaison privé + intégration réseau.
resource regleServicesAzure 'Microsoft.Sql/servers/firewallRules@2021-11-01' = {
  parent: serveurSql
  name: 'AllowAllWindowsAzureIps'
  properties: {
    startIpAddress: '0.0.0.0'
    endIpAddress: '0.0.0.0'
  }
}

resource base 'Microsoft.Sql/servers/databases@2021-11-01' = {
  parent: serveurSql
  name: 'sqldb-${appli}'
  location: location
  tags: etiquettes
  sku: {
    name: skuBase
  }
}

// ---------- Application web ----------
resource plan 'Microsoft.Web/serverfarms@2022-09-01' = {
  name: 'asp-${nomBase}'
  location: location
  tags: etiquettes
  kind: 'linux'
  sku: {
    name: skuPlan
  }
  properties: {
    reserved: true
  }
}

resource app 'Microsoft.Web/sites@2022-09-01' = {
  name: 'app-${nomBase}'
  location: location
  tags: etiquettes
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    serverFarmId: plan.id
    httpsOnly: true
    siteConfig: {
      linuxFxVersion: pileLinux
      minTlsVersion: '1.2'
      ftpsState: 'Disabled'
      appSettings: [
        {
          name: 'APPLICATIONINSIGHTS_CONNECTION_STRING'
          value: appInsights.properties.ConnectionString
        }
        {
          name: 'SQL_SERVEUR'
          value: serveurSql.properties.fullyQualifiedDomainName
        }
        {
          name: 'SQL_BASE'
          value: base.name
        }
        {
          name: 'STOCKAGE_URL'
          value: stockage.properties.primaryEndpoints.blob
        }
        {
          name: 'CLE_PARTENAIRE'
          value: '@Microsoft.KeyVault(SecretUri=${coffre.properties.vaultUri}secrets/api-partenaire/)'
        }
      ]
    }
  }
}

// ---------- Droits de l'identité managée (moindre privilège, à l'étendue de chaque ressource) ----------
resource accesBlob 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(stockage.id, app.id, roleBlobContributor)
  scope: stockage
  properties: {
    roleDefinitionId: roleBlobContributor
    principalId: app.identity.principalId
    principalType: 'ServicePrincipal'
  }
}

resource accesSecrets 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(coffre.id, app.id, roleSecretsUser)
  scope: coffre
  properties: {
    roleDefinitionId: roleSecretsUser
    principalId: app.identity.principalId
    principalType: 'ServicePrincipal'
  }
}

// ---------- Budget ----------
resource budget 'Microsoft.Consumption/budgets@2023-05-01' = {
  name: 'budget-${nomBase}'
  properties: {
    category: 'Cost'
    amount: montantBudget
    timeGrain: 'Monthly'
    timePeriod: {
      startDate: debutBudget
    }
    notifications: {
      prevision80: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        thresholdType: 'Forecasted'
        contactEmails: [
          emailAlertes
        ]
      }
      reel100: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        thresholdType: 'Actual'
        contactEmails: [
          emailAlertes
        ]
      }
    }
  }
}

output urlApplication string = 'https://${app.properties.defaultHostName}'
output nomApplication string = app.name
output nomCoffre string = coffre.name
output nomStockage string = stockage.name
output serveurSql string = serveurSql.properties.fullyQualifiedDomainName
```

Points à remarquer : suffixe stable pour les noms globaux (`appli` limité à 10 caractères garde stockage et coffre sous 24) ; aucun secret en paramètre ; une affectation de rôle par ressource ; niveaux de service passés en paramètres, car leurs noms et tarifs évoluent.

> La règle de pare-feu `AllowAllWindowsAzureIps` (0.0.0.0) ouvre le serveur à tout service hébergé sur Azure, y compris dans d'autres abonnements ; l'authentification Entra ID reste exigée, mais en production on la remplace par un point de terminaison privé.

## Étape 3 — Paramètres et déploiement

Fichier `main.dev.bicepparam` (remplacez les valeurs entre chevrons) :

```bicep
using './main.bicep'

param env = 'dev'
param skuPlan = '<niveau-du-plan>'
param skuBase = '<objectif-de-service>'
param pileLinux = 'PYTHON|3.12'
param nomGroupeAdminSql = 'Admins-SQL-SMK'
param idGroupeAdminSql = '00000000-0000-0000-0000-000000000000'
param montantBudget = 50
param debutBudget = '2027-01-01'
param emailAlertes = 'equipe-web@exemple.fr'
```

```bash
az bicep build --file main.bicep                      # vérifie la syntaxe
az deployment group what-if --resource-group rg-smkacademy-demo \
  --template-file main.bicep --parameters main.dev.bicepparam
az deployment group create --resource-group rg-smkacademy-demo \
  --template-file main.bicep --parameters main.dev.bicepparam \
  --query properties.outputs
```

Le montant du budget est un exemple, à fixer selon votre propre estimation (calculatrice de prix) ; la date de début doit être le premier jour d'un mois.

## Étape 4 — Ce que Bicep ne fait pas

1. **Le secret du partenaire** : un membre de l'équipe ayant le rôle *Key Vault Secrets Officer* sur le coffre le dépose une fois :

```bash
az keyvault secret set --vault-name <nomCoffre> --name api-partenaire --file ./cle-partenaire.txt
```

2. **L'utilisateur de base de données** de l'identité managée, créé par un membre du groupe administrateur SQL connecté à la base :

```sql
CREATE USER [app-smkacademy-dev-xxxxx] FROM EXTERNAL PROVIDER;
ALTER ROLE db_datareader ADD MEMBER [app-smkacademy-dev-xxxxx];
ALTER ROLE db_datawriter ADD MEMBER [app-smkacademy-dev-xxxxx];
```

3. **Le code** : déployez l'archive de l'application, puis suivez les journaux.

```bash
az webapp deploy --name <nomApplication> --resource-group rg-smkacademy-demo --src-path app.zip --type zip
az webapp log tail --name <nomApplication> --resource-group rg-smkacademy-demo
```

Le code lit ces quatre variables d'environnement et s'authentifie par identité managée (`DefaultAzureCredential` pour le stockage, mode identité managée du pilote SQL pour la base).

## Étape 5 — Vérifier

```bash
# La référence Key Vault est-elle résolue ? (le portail affiche un statut par paramètre)
az webapp config appsettings list --name <nomApplication> --resource-group rg-smkacademy-demo \
  --query "[?name=='CLE_PARTENAIRE']"

# Le stockage refuse-t-il l'accès anonyme ?
az storage account show --name <nomStockage> --query "{anonyme:allowBlobPublicAccess, cle:allowSharedKeyAccess}"

# Les affectations de rôle sont-elles limitées aux bonnes ressources ?
az role assignment list --assignee <principalId-de-l-application> --all --output table

# Conformité aux stratégies affectées au groupe
az policy state summarize --resource-group rg-smkacademy-demo
```

Dans Log Analytics, vérifiez que les accès au coffre et les requêtes de l'application (`AppRequests`) arrivent bien.

## Checklist sécurité

| Contrôle | Où dans le projet |
|---|---|
| Aucun secret dans le code, les paramètres Bicep ou Git | Identité managée + référence Key Vault |
| Authentification SQL par mot de passe désactivée | `azureADOnlyAuthentication: true` |
| Administrateur SQL = groupe Entra ID, pas une personne | `principalType: 'Group'` |
| Stockage sans accès anonyme ni clé partagée | `allowBlobPublicAccess` et `allowSharedKeyAccess` à `false` |
| HTTPS uniquement, TLS 1.2 minimum, FTPS désactivé | `httpsOnly`, `minTlsVersion`, `ftpsState` |
| Rôles minimaux, à l'étendue de la ressource | Deux affectations ciblées |
| Coffre protégé contre la suppression définitive | `enablePurgeProtection: true` |
| Journaux d'accès aux secrets conservés | Paramètres de diagnostic du coffre |
| En production : accès réseau privé | Points de terminaison privés, `publicNetworkAccess` désactivé (à ajouter) |
| Suppression réversible des blobs | `deleteRetentionPolicy` |

## Checklist coûts

| Contrôle | Action |
|---|---|
| Estimation avant déploiement | Calculatrice de prix pour le plan, la base, le stockage, les journaux |
| Budget et alertes | Ressource `budget` : seuil prévisionnel à 80 %, réel à 100 % |
| Niveaux adaptés à l'environnement | `skuPlan`, `skuBase` plus petits en dev ; LRS en dev, ZRS en prod |
| Rétention des journaux maîtrisée | `retentionInDays` de l'espace de travail ; ne collecter que l'utile |
| Étiquettes pour l'analyse des coûts | `env`, `projet`, `proprietaire` sur chaque ressource |
| Recommandations | `az advisor recommendation list --category Cost` chaque mois |
| Ressources de test supprimées | `az group delete --name rg-smkacademy-demo` en fin de séance |

## Étape 6 — Nettoyer

```bash
az group delete --name rg-smkacademy-demo --yes
```

Avec la protection contre le vidage, le coffre supprimé reste récupérable pendant la rétention et son nom n'est pas réutilisable avant la fin de celle-ci : c'est voulu.

## Pour aller plus loin

- Réseau virtuel, points de terminaison privés pour SQL, le stockage et le coffre, intégration réseau d'App Service, `publicNetworkAccess` à `Disabled`.
- Emplacement `staging` et pipeline GitHub Actions avec fédération d'identité.
- Stratégies Azure Policy du module 2 affectées au groupe, alerte sur les erreurs 5xx, découpage en modules Bicep.

## À retenir

- Une application complète se décrit en un modèle Bicep : supervision, stockage, coffre, base, application, droits et budget.
- L'identité managée remplace tous les mots de passe ; Key Vault garde le seul secret externe.
- Ce que Bicep ne fait pas (secret, utilisateur SQL, code) se scripte et se documente.
- Vérifiez après le déploiement : références Key Vault, accès anonyme, rôles, conformité, journaux.
- Une checklist sécurité et coûts, relue à chaque évolution, évite les régressions.
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Combien d'adresses IP Azure réserve-t-il dans chaque sous-réseau ?", None,
     ["Aucune", "2", "5", "10"], [2],
     "Azure réserve la première adresse, les trois suivantes (passerelle et DNS) et la dernière de chaque sous-réseau : un /24 offre donc 251 adresses utilisables."),
    ("single", "Dans un NSG, une règle Deny de priorité 100 et une règle Allow de priorité 200 correspondent toutes deux au trafic. Que se passe-t-il ?", None,
     ["Le trafic est autorisé, car Allow l'emporte toujours", "Le trafic est refusé, car la règle de plus petit numéro est évaluée en premier",
      "Les deux règles s'annulent", "Azure renvoie une erreur de configuration"], [1],
     "Les règles sont évaluées par priorité croissante et l'évaluation s'arrête à la première qui correspond : la règle 100 (Deny) s'applique."),
    ("true_false", "Le peering de réseaux virtuels est transitif : si A est relié à B et B à C, A peut joindre C.", None,
     ["Vrai", "Faux"], [1],
     "Le peering n'est pas transitif. Il faut un peering direct entre A et C, ou faire transiter le trafic par une appliance ou un pare-feu dans B avec des routes définies par l'utilisateur."),
    ("single", "Quel mécanisme donne à un compte de stockage une adresse IP privée dans votre réseau virtuel ?", None,
     ["Un point de terminaison privé (Private Link)", "Un NSG", "Une passerelle VPN", "Une adresse IP publique statique"], [0],
     "Un point de terminaison privé crée une interface réseau avec une IP privée du VNet qui représente le service ; on peut ensuite désactiver l'accès public du compte."),
    ("single", "Une VM est arrêtée depuis son système d'exploitation (shutdown). Que se passe-t-il pour la facturation du calcul ?", None,
     ["Elle s'arrête immédiatement", "Elle continue : la VM reste allouée tant qu'elle n'est pas désallouée",
      "Elle est divisée par deux", "La VM est supprimée"], [1],
     "Seule une VM désallouée (az vm deallocate ou « Arrêter » dans le portail) cesse d'être facturée pour le calcul ; les disques restent facturés dans tous les cas."),
    ("multiple", "Quelles pratiques améliorent la sécurité d'une VM Linux ?", None,
     ["Authentification par clé SSH plutôt que par mot de passe", "Ouvrir le port 22 à Internet pour administrer facilement",
      "Administrer via Azure Bastion sans IP publique", "Activer une identité managée pour accéder aux services Azure"], [0, 2, 3],
     "Clés SSH, absence d'IP publique avec Bastion ou VPN, et identité managée réduisent la surface d'attaque. Exposer SSH à Internet est une cause fréquente d'intrusion."),
    ("single", "Quelle option de redondance du stockage survit à la perte d'une zone de disponibilité sans copie dans une autre région ?", None,
     ["LRS", "ZRS", "GRS", "Aucune"], [1],
     "ZRS copie les données sur plusieurs zones de la même région. LRS reste dans un seul centre de données ; GRS ajoute une copie dans une autre région mais sa copie principale est en LRS."),
    ("single", "Que faut-il faire avant de lire un blob placé dans le niveau Archive ?", None,
     ["Rien, il est lisible immédiatement", "Le réhydrater vers un niveau en ligne (chaud, froid…), ce qui peut prendre plusieurs heures",
      "Le déchiffrer avec la clé du compte", "Créer un point de terminaison privé"], [1],
     "Le niveau Archive est hors ligne : il faut réhydrater le blob vers un niveau en ligne avant de le lire, une opération qui prend du temps."),
    ("multiple", "Quelles affirmations sur les SAS sont exactes ?", None,
     ["Une SAS de délégation d'utilisateur est signée avec une clé obtenue via Entra ID",
      "Une SAS doit avoir une durée courte et des permissions minimales",
      "Une SAS signée par clé se révoque facilement sans changer la clé ni utiliser de stratégie d'accès stockée",
      "Désactiver l'accès par clé partagée rend inutilisables les SAS signées par la clé du compte"], [0, 1, 3],
     "La SAS de délégation d'utilisateur repose sur Entra ID ; toute SAS doit être courte et minimale. Une SAS signée par clé ne se révoque qu'en régénérant la clé ou via une stratégie d'accès stockée, et elle cesse de fonctionner si l'accès par clé partagée est désactivé."),
    ("single", "Quelle est la différence entre allowBlobPublicAccess=false et publicNetworkAccess=Disabled ?", None,
     ["Aucune, ce sont deux noms du même réglage",
      "Le premier interdit la lecture anonyme des conteneurs ; le second rend le compte injoignable depuis Internet, même avec authentification",
      "Le premier désactive le chiffrement ; le second l'active", "Le premier concerne les VM, le second le stockage"], [1],
     "allowBlobPublicAccess contrôle l'accès anonyme (sans authentification) ; publicNetworkAccess contrôle l'accès réseau depuis Internet. En production, on combine souvent les deux."),
]

QUIZ_M4 = [
    ("single", "Quel est le rôle du serveur logique d'Azure SQL Database ?", None,
     ["C'est une VM que vous administrez", "C'est un point de connexion et d'administration (pare-feu, authentification) pour des bases",
      "C'est un compte de stockage dédié", "C'est une sauvegarde automatique"], [1],
     "Le serveur logique regroupe des bases et porte le nom de connexion, le pare-feu et les paramètres d'authentification ; il ne correspond à aucune machine que vous gérez."),
    ("single", "Quelle instruction crée un utilisateur de base pour l'identité managée d'une application ?", None,
     ["CREATE LOGIN [app] WITH PASSWORD = '...';", "CREATE USER [app-smkacademy-dev-frc] FROM EXTERNAL PROVIDER;",
      "GRANT ALL TO PUBLIC;", "az role assignment create --role db_owner"], [1],
     "FROM EXTERNAL PROVIDER crée un utilisateur rattaché à une identité Entra ID (ici l'identité managée), sans mot de passe. Les rôles de base comme db_datareader s'attribuent ensuite avec ALTER ROLE."),
    ("true_false", "Une restauration à un instant donné (PITR) d'Azure SQL Database écrase la base d'origine.", None,
     ["Vrai", "Faux"], [1],
     "La restauration crée une nouvelle base ; la base d'origine reste intacte, ce qui permet de récupérer des données de façon sélective."),
    ("single", "Quelle est une bonne clé de partition pour un conteneur Cosmos DB ?", None,
     ["Une propriété à faible cardinalité, comme un booléen", "Une propriété à forte cardinalité qui répartit uniformément lectures et écritures",
      "La date du jour, pour regrouper les écritures", "Aucune : Cosmos DB n'utilise pas de partitions"], [1],
     "Une clé de partition à forte cardinalité répartit les données et la charge ; une clé à peu de valeurs, ou la date du jour, crée des partitions chaudes."),
    ("multiple", "Quels réglages durcissent une application App Service ?", None,
     ["HTTPS uniquement", "FTPS désactivé", "Mot de passe de la base dans un paramètre d'application en clair", "TLS 1.2 minimum"], [0, 1, 3],
     "HTTPS obligatoire, FTPS désactivé et TLS minimal réduisent la surface d'attaque. Un mot de passe en clair dans les paramètres est à remplacer par une identité managée ou une référence Key Vault."),
    ("single", "À quoi sert un emplacement de déploiement (slot) App Service ?", None,
     ["À héberger une base de données", "À déployer et tester une version, puis la permuter avec la production sans interruption",
      "À stocker les journaux", "À augmenter la taille des instances"], [1],
     "Un emplacement est une copie de l'application avec sa propre adresse ; la permutation bascule la production sans interruption et se défait par une nouvelle permutation."),
    ("single", "Que signifie l'expression NCRONTAB « 0 0 2 * * * » d'un déclencheur minuteur Azure Functions ?", None,
     ["Toutes les 2 minutes", "Tous les jours à 2 h 00", "Le 2 de chaque mois", "Toutes les 2 secondes"], [1],
     "Les six champs sont seconde, minute, heure, jour, mois, jour de la semaine : seconde 0, minute 0, heure 2, chaque jour, soit tous les jours à 2 h 00 (UTC par défaut)."),
    ("single", "Quel rôle donner à l'identité managée d'une application qui doit seulement tirer des images d'Azure Container Registry ?", None,
     ["Owner", "AcrPush", "Contributor", "AcrPull"], [3],
     "AcrPull autorise uniquement le téléchargement des images : c'est le rôle minimal. AcrPush sert au pipeline qui publie, et Owner ou Contributor accordent bien plus que nécessaire."),
    ("multiple", "Quelles affirmations sur Azure Container Apps sont exactes ?", None,
     ["Une application peut descendre à zéro réplica", "Chaque modification significative crée une nouvelle révision",
      "Il faut gérer soi-même le plan de contrôle Kubernetes", "Le trafic peut être réparti entre plusieurs révisions"], [0, 1, 3],
     "Container Apps gère Kubernetes à votre place ; il propose la mise à l'échelle jusqu'à zéro, des révisions immuables et la répartition du trafic entre révisions (mode révisions multiples)."),
    ("true_false", "Dans AKS, le plan de contrôle Kubernetes (serveur d'API, etcd) est géré par Azure, tandis que vous gérez les pools de nœuds et vos charges.", None,
     ["Vrai", "Faux"], [0],
     "AKS fournit un plan de contrôle managé ; vous restez responsable des pools de nœuds, des mises à niveau de version et des ressources Kubernetes de vos applications."),
]

QUIZ_M5 = [
    ("single", "Que signifie qu'un déploiement Bicep est idempotent ?", None,
     ["Il ne peut être exécuté qu'une fois", "Le redéployer sans changement ne crée pas de doublon : Azure ne fait que ce qui diffère de l'état voulu",
      "Il supprime toujours les ressources existantes", "Il s'exécute sans droits"], [1],
     "Un modèle déclaratif décrit l'état voulu ; Azure Resource Manager compare avec l'existant et applique seulement les différences, si bien que redéployer est sans effet s'il n'y a rien à changer."),
    ("single", "Dans Bicep, comment s'écrit une chaîne avec interpolation ?", None,
     ["\"st${env}\"", "'st${env}'", "`st${env}`", "'st' + env"], [1],
     "Les chaînes Bicep s'écrivent entre apostrophes et l'interpolation utilise ${...}. Les guillemets doubles ne sont pas acceptés pour les chaînes."),
    ("multiple", "Quels éléments Bicep sont exacts ?", None,
     ["`existing` référence une ressource sans la créer", "`parent` déclare une ressource enfant",
      "`guid()` produit un nom différent à chaque déploiement", "Une référence comme `stockage.id` crée une dépendance implicite"], [0, 1, 3],
     "existing, parent et les dépendances implicites par référence sont des notions clés de Bicep. guid() est déterministe : les mêmes entrées donnent toujours le même GUID, ce qui évite les doublons d'affectation."),
    ("single", "Quelle commande prévisualise les changements d'un déploiement sans rien modifier ?", None,
     ["az deployment group create --dry", "az bicep build", "az deployment group what-if", "az group show"], [2],
     "what-if affiche les créations, modifications et suppressions prévues. az bicep build compile seulement le fichier en ARM JSON, sans comparer avec Azure."),
    ("true_false", "En mode de déploiement complet, les ressources du groupe qui ne figurent pas dans le modèle sont supprimées.", None,
     ["Vrai", "Faux"], [0],
     "Le mode complet aligne le groupe de ressources exactement sur le modèle, en supprimant le reste ; le mode incrémentiel, par défaut, ne supprime rien."),
    ("single", "Que faut-il configurer pour envoyer les journaux d'accès d'un Key Vault vers Log Analytics ?", None,
     ["Rien, c'est automatique", "Un paramètre de diagnostic sur le coffre", "Une règle NSG", "Un verrou ReadOnly"], [1],
     "Les journaux de ressource ne sont pas collectés par défaut : un paramètre de diagnostic les envoie vers un espace de travail Log Analytics, un compte de stockage ou un hub d'événements."),
    ("single", "Que mesure le RPO ?", None,
     ["La durée maximale d'interruption acceptable", "La perte de données maximale acceptable, exprimée en temps",
      "Le nombre de régions utilisées", "Le coût d'une panne"], [1],
     "Le RPO (recovery point objective) est la quantité de données que l'on accepte de perdre ; la durée d'interruption tolérée est le RTO."),
    ("single", "Deux composants en série ont chacun une disponibilité hypothétique de 99,9 %. Quelle est la disponibilité de l'ensemble ?", None,
     ["99,9 %", "Environ 99,8 %", "99,99 %", "100 %"], [1],
     "En série, les disponibilités se multiplient : 0,999 × 0,999 ≈ 0,998, soit environ 99,8 %. L'ensemble est moins disponible que chacun de ses composants."),
    ("multiple", "Dans le mini-projet, quelles mesures évitent tout mot de passe dans l'application ?", None,
     ["L'identité managée système de l'application", "azureADOnlyAuthentication sur le serveur SQL",
      "Une référence Key Vault pour la clé du partenaire", "Le mot de passe SQL passé en paramètre Bicep non sécurisé"], [0, 1, 2],
     "L'identité managée obtient des jetons Entra ID pour SQL et le stockage, l'authentification SQL par mot de passe est désactivée, et le seul secret externe reste dans Key Vault. Un mot de passe en paramètre irait à l'encontre du projet."),
    ("true_false", "Une base répliquée sur plusieurs zones n'a pas besoin de sauvegardes, puisqu'elle survit à la panne d'une zone.", None,
     ["Vrai", "Faux"], [1],
     "La réplication protège contre les pannes matérielles, mais une suppression ou une corruption est répliquée immédiatement sur toutes les copies : seules des sauvegardes (testées) permettent de revenir en arrière."),
]
