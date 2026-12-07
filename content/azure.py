"""Contenu de la formation « Microsoft Azure » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content azure`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Aucune commande n'a été exécutée contre Azure : les sorties de la CLI sont des exemples
illustratifs, avec des identifiants fictifs (GUID 00000000-0000-0000-0000-000000000000).
Les documents JSON (rôles, stratégies, modèles ARM) ont été validés par un script de
cohérence ; les modèles Bicep ont été relus à la main (outil bicep non disponible).
Les blocs ```python suivis d'un bloc ```text ont été exécutés (scripts/check_code_blocks.py).

Markdown : ```bash pour la CLI, ```json, ```bicep, ```kusto, ```text pour les sorties,
```solution-<langage> pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("azure_m3_m5", _Path(__file__).with_name("azure_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "azure",
    "title": "Microsoft Azure",
    "subtitle": "Les fondamentaux du cloud Microsoft.",
    "description": (
        "Découvrez Microsoft Azure par la pratique : organisation d'un locataire Microsoft Entra ID, "
        "abonnements et groupes de ressources, contrôle d'accès RBAC, identités managées et Key Vault. "
        "Vous déployez ensuite réseaux, machines virtuelles, stockage, bases de données managées, "
        "App Service, Functions et conteneurs, puis vous automatisez avec Bicep et gouvernez avec "
        "Azure Policy, la supervision et la maîtrise des coûts. Un mini-projet complet clôt la formation."
    ),
    "category": "Cloud et DevOps",
    "category_slug": "cloud-devops",
    "topic": "Azure",
    "cover_label": "Az",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Créer et gérer des ressources (portail, Azure CLI, Bicep)",
        "Déployer une application web avec sa base de données et son stockage",
        "Gérer identités et accès (Entra ID, RBAC, identités managées, Key Vault)",
    ],
    "prerequisites": [
        "Notions de réseau conseillées (adresses IP, ports, DNS)",
    ],
    "status": "published",
    "is_premium": False,
    "position": 45,
}

# ---------------------------------------------------------------------------
# Module 1 — Fondamentaux d'Azure
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Pourquoi le cloud ?

Avant le cloud, une entreprise qui lançait une application achetait des serveurs, les installait dans une salle machine, les câblait, les assurait et les remplaçait tous les quelques années. Il fallait prévoir la capacité **à l'avance** : trop de serveurs coûtent cher, pas assez font tomber le service au premier pic de trafic.

Le **cloud computing** (informatique en nuage) inverse la logique : vous louez à la demande des ressources (calcul, stockage, réseau, bases de données…) hébergées dans les centres de données d'un fournisseur, et vous payez selon l'usage. Microsoft Azure est l'un des grands fournisseurs de cloud public, aux côtés d'Amazon Web Services (AWS) et de Google Cloud.

| Caractéristique | Ce que cela signifie concrètement |
|---|---|
| Libre-service à la demande | Vous créez une machine virtuelle en quelques minutes, sans ticket ni achat |
| Élasticité | Vous augmentez ou réduisez la capacité selon la charge |
| Paiement à l'usage | Les dépenses d'investissement (CapEx) deviennent des dépenses de fonctionnement (OpEx) |
| Mutualisation | Le matériel est partagé entre clients, avec une isolation logique |
| Portée mondiale | Vous déployez près de vos utilisateurs, dans de nombreuses régions |

> Le cloud n'est pas « moins cher » par nature : il est **plus flexible**. Une ressource oubliée continue d'être facturée. La maîtrise des coûts est une compétence à part entière, que vous travaillerez dans le module 2.

## Trois modèles de déploiement

- **Cloud public** : les ressources appartiennent au fournisseur et sont partagées entre clients (Azure, AWS…).
- **Cloud privé** : une infrastructure dédiée à une seule organisation, dans ses locaux ou chez un hébergeur.
- **Cloud hybride** : une combinaison des deux, reliée par le réseau. Azure propose par exemple **Azure Arc** pour gérer depuis Azure des serveurs situés ailleurs.

## IaaS, PaaS, SaaS

On classe les services selon ce que le fournisseur gère pour vous.

| Modèle | Vous gérez | Exemple Azure | Équivalent AWS courant |
|---|---|---|---|
| **IaaS** (Infrastructure as a Service) | Système d'exploitation, mises à jour, logiciels, données | Machines virtuelles | EC2 |
| **PaaS** (Platform as a Service) | Votre code, sa configuration, vos données | App Service, Azure SQL Database | Elastic Beanstalk, RDS |
| **Serverless** (une forme de PaaS) | Uniquement vos fonctions | Azure Functions | Lambda |
| **SaaS** (Software as a Service) | Vos données et vos utilisateurs | Microsoft 365 | (logiciels prêts à l'emploi) |

Plus vous montez vers le SaaS, moins vous avez de travail d'exploitation, mais moins vous avez de contrôle fin.

## Le modèle de responsabilité partagée

La sécurité dans le cloud est **partagée** entre Microsoft et vous. La frontière se déplace selon le modèle :

| Responsabilité | Sur site | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Données, comptes et identités, appareils des utilisateurs | Vous | Vous | Vous | Vous |
| Application et configuration | Vous | Vous | Vous | Partagée |
| Système d'exploitation, correctifs | Vous | Vous | Microsoft | Microsoft |
| Réseau virtuel, contrôles réseau | Vous | Vous | Partagée | Microsoft |
| Hôtes physiques, réseau physique, centre de données | Vous | Microsoft | Microsoft | Microsoft |

Trois éléments restent **toujours** de votre ressort, quel que soit le modèle : vos **données**, vos **comptes et identités**, et les **appareils** qui accèdent au service.

> Exemple : si un compte de stockage est rendu public par erreur et qu'un fichier client fuit, la faute est de votre côté, même si Microsoft exploite le matériel. Le fournisseur sécurise le cloud ; vous sécurisez ce que vous mettez dedans.

## Régions, zones de disponibilité et paires de régions

Azure est réparti dans le monde en **régions** : une région est une zone géographique qui contient un ou plusieurs centres de données proches, reliés par un réseau à faible latence. Chaque région a un nom d'affichage (« France Central ») et un nom technique utilisé par la CLI (`francecentral`).

Choisir une région, c'est arbitrer entre :

- la **latence** (proximité des utilisateurs) ;
- la **conformité** et la résidence des données (certaines données doivent rester dans un pays ou dans l'Union européenne) ;
- la **disponibilité des services** : tous les services et toutes les tailles de machines ne sont pas proposés partout ;
- le **coût**, qui peut varier d'une région à l'autre.

Dans beaucoup de régions, Azure propose des **zones de disponibilité** (*availability zones*) : des emplacements physiquement séparés au sein de la région, chacun avec son alimentation, son refroidissement et son réseau indépendants. Une panne qui touche une zone n'atteint pas les autres.

| Déploiement | Principe | Résiste à |
|---|---|---|
| Régional, sans zone | Azure place la ressource où il veut dans la région | Pannes d'un serveur ou d'un rack (selon le service) |
| **Zonal** | Vous épinglez la ressource dans une zone (1, 2 ou 3) | Rien de plus : la zone est un point unique de défaillance |
| **Redondant interzone** | Le service réplique automatiquement sur plusieurs zones | La perte d'une zone entière |
| Multirégion | Vous déployez dans deux régions | La perte d'une région entière |

Beaucoup de régions sont aussi associées en **paires de régions** (par exemple France Central et France South) : certaines réplications géographiques (stockage géoredondant notamment) utilisent la région associée, et Microsoft évite de mettre à jour les deux régions d'une paire en même temps. Les régions récentes n'ont pas toujours de paire ; vérifiez dans la documentation de la région choisie.

> La liste des régions, celles qui offrent des zones et les services proposés dans chacune évoluent régulièrement. Consultez la documentation officielle ou la commande `az account list-locations` plutôt qu'une liste apprise par cœur.

## Azure et AWS : un vocabulaire à traduire

Si vous connaissez AWS (une formation lui est consacrée), ce tableau vous aidera ; les correspondances sont approximatives, chaque service a ses particularités.

| Azure | AWS (équivalent courant) |
|---|---|
| Microsoft Entra ID | IAM Identity Center (et en partie IAM) |
| Abonnement (*subscription*) | Compte AWS |
| Groupe d'administration | Unité d'organisation (AWS Organizations) |
| Groupe de ressources | Pas d'équivalent direct (étiquettes, piles CloudFormation) |
| Réseau virtuel (VNet) | VPC |
| Blob Storage | S3 |
| Bicep / ARM | CloudFormation |

## À retenir

- Le cloud apporte libre-service, élasticité et paiement à l'usage ; il impose de surveiller les coûts.
- IaaS, PaaS, serverless et SaaS se distinguent par ce que le fournisseur gère à votre place.
- Dans la responsabilité partagée, les données, les identités et les appareils restent **toujours** à votre charge.
- Une région regroupe des centres de données ; les zones de disponibilité sont des emplacements isolés dans une région.
- Zonal signifie « dans une zone » ; redondant interzone signifie « réparti sur plusieurs zones ».

## Exercices

### Exercice 1 — Classer les services

Classez en IaaS, PaaS, serverless ou SaaS : (a) une machine virtuelle Linux sur laquelle vous installez PostgreSQL ; (b) Azure SQL Database ; (c) une fonction déclenchée à chaque dépôt de fichier ; (d) une messagerie Outlook hébergée.

```solution-text
(a) IaaS : vous gérez le système d'exploitation, les correctifs et PostgreSQL vous-même.
(b) PaaS : Microsoft gère le moteur, les correctifs et les sauvegardes automatiques ; vous gérez schéma, données et accès.
(c) Serverless (Azure Functions) : vous ne fournissez que le code de la fonction.
(d) SaaS : le logiciel est prêt à l'emploi, vous gérez seulement vos données et vos utilisateurs.
```

### Exercice 2 — Qui est responsable ?

Sur une application déployée dans App Service (PaaS), qui doit : (a) appliquer les correctifs du système d'exploitation ; (b) choisir qui peut publier une nouvelle version ; (c) protéger le mot de passe de la base de données ?

```solution-text
(a) Microsoft : en PaaS, le système d'exploitation sous-jacent est géré par le fournisseur.
(b) Vous : les identités et les droits d'accès sont toujours de votre responsabilité.
(c) Vous : la configuration de l'application et ses secrets vous appartiennent
    (idéalement, on supprime ce mot de passe grâce à une identité managée, vue au module 2).
```

### Exercice 3 — Choisir un déploiement

Une base de données ne doit pas s'arrêter si un centre de données entier tombe en panne, mais elle peut rester dans une seule région. Quel type de déploiement visez-vous ?

```solution-text
Un déploiement redondant interzone : le service réplique les données sur plusieurs zones de
disponibilité de la région, et survit à la perte d'une zone. Un déploiement zonal ne suffit pas
(la zone choisie reste un point unique de défaillance) ; un déploiement multirégion irait au-delà
du besoin exprimé, pour un coût et une complexité supérieurs.
```
"""

M1_L2 = r"""
## La hiérarchie d'Azure en un coup d'œil

Avant de créer la moindre ressource, il faut comprendre **où** elle va vivre. Azure organise tout en niveaux emboîtés :

```text
Locataire Microsoft Entra ID (l'annuaire de l'organisation)
└── Groupe d'administration racine
    ├── Groupe d'administration « Production »
    │   └── Abonnement « smk-prod »
    │       ├── Groupe de ressources « rg-site-prod »
    │       │   ├── App Service, base de données, compte de stockage…
    │       └── Groupe de ressources « rg-reseau-prod »
    └── Groupe d'administration « Hors production »
        └── Abonnement « smk-dev »
            └── Groupe de ressources « rg-site-dev »
```

Chaque niveau sert à **appliquer quelque chose une seule fois** pour tout ce qui se trouve en dessous : des droits d'accès (RBAC), des règles de conformité (Azure Policy), des budgets.

## Microsoft Entra ID et le locataire

**Microsoft Entra ID** (anciennement **Azure Active Directory**, ou Azure AD, renommé en 2023) est le service d'identité de Microsoft dans le cloud. C'est un annuaire qui contient :

- les **utilisateurs** (salariés, invités externes) ;
- les **groupes** (« Équipe web », « Administrateurs base de données ») ;
- les **inscriptions d'applications** et leurs **principaux de service** (*service principals*), c'est-à-dire les identités des applications ;
- les **identités managées**, identités gérées automatiquement par Azure pour vos ressources (module 2).

Une instance d'Entra ID s'appelle un **locataire** (*tenant*). Une organisation possède en général un locataire, identifié par un GUID (identifiant unique) et un domaine comme `smktech.onmicrosoft.com`, auquel on ajoute souvent son propre domaine (`smktech.fr`).

Entra ID gère l'**authentification** (prouver qui l'on est : mot de passe, authentification multifacteur, MFA) ; Azure RBAC gère l'**autorisation** sur les ressources Azure (ce que l'on a le droit de faire). Entra ID sert aussi à se connecter à Microsoft 365 et à de nombreuses applications tierces.

> Entra ID n'est pas l'Active Directory Domain Services installé sur des serveurs Windows. Ce dernier repose sur des protocoles comme Kerberos et LDAP ; Entra ID utilise les protocoles du web (OAuth 2.0, OpenID Connect, SAML). Les deux peuvent être synchronisés.

Quelques fonctions de sécurité à connaître, dont la disponibilité dépend de votre licence Entra ID :

| Fonction | Rôle |
|---|---|
| Authentification multifacteur (MFA) | Exiger un second facteur (application, clé de sécurité) |
| Accès conditionnel | Autoriser ou bloquer une connexion selon des conditions (lieu, appareil, risque) |
| Privileged Identity Management (PIM) | Rôles d'administration activés « juste à temps », pour une durée limitée |

## Les abonnements

Un **abonnement** (*subscription*) est à la fois :

- une **limite de facturation** : chaque abonnement reçoit sa facture, ou sa ligne de facture ;
- une **limite d'accès** : on peut donner des droits sur un abonnement entier ;
- une **limite d'échelle** : certains quotas (nombre de cœurs de processeur par région, par exemple) s'appliquent par abonnement.

Un abonnement fait confiance à **un seul** locataire Entra ID ; un locataire peut avoir **plusieurs** abonnements. Une pratique courante consiste à séparer les environnements : un abonnement de production, un abonnement de développement, voire un abonnement par équipe ou par projet.

## Les groupes d'administration

Quand on a beaucoup d'abonnements, on les range dans des **groupes d'administration** (*management groups*). Ce sont des dossiers d'abonnements, organisables en arborescence sous un **groupe d'administration racine** propre au locataire. Une stratégie Azure Policy affectée au groupe « Production » s'applique à tous les abonnements qu'il contient, présents et futurs.

> Équivalence AWS : un groupe d'administration ressemble à une unité d'organisation (OU) d'AWS Organizations, et un abonnement à un compte AWS.

## Les groupes de ressources

Un **groupe de ressources** (*resource group*) est un conteneur logique de ressources qui partagent le **même cycle de vie** : on les crée, on les met à jour et on les supprime ensemble.

Règles essentielles :

1. Toute ressource appartient à **exactement un** groupe de ressources.
2. Un groupe de ressources ne peut pas contenir d'autres groupes de ressources.
3. Le groupe a une région, qui détermine où sont stockées ses **métadonnées** ; ses ressources peuvent être dans d'autres régions.
4. Supprimer un groupe de ressources **supprime toutes ses ressources**.
5. On peut déplacer la plupart des ressources d'un groupe à un autre (certains types ne le permettent pas).

Comment découper ? Une règle simple : **ce qui naît et meurt ensemble va ensemble**. Par exemple `rg-site-dev` pour l'application web de développement, et `rg-reseau-prod` pour le réseau partagé par plusieurs applications de production.

## Conventions de nommage

Les noms sont difficiles à changer : la plupart des ressources ne peuvent pas être renommées, il faut les recréer. Fixez une convention dès le départ, par exemple `<type>-<application>-<environnement>-<région>-<numéro>` :

| Ressource | Exemple |
|---|---|
| Groupe de ressources | `rg-smkacademy-dev-frc` |
| Réseau virtuel | `vnet-smkacademy-dev-frc` |
| Application web | `app-smkacademy-dev-frc` |
| Compte de stockage | `stsmkacademydevfrc01` |

Le compte de stockage n'a pas de tirets : son nom ne doit contenir que des lettres minuscules et des chiffres, et être **unique dans tout Azure**, car il fait partie d'une adresse publique. Chaque type de ressource a ses propres règles de longueur et de caractères autorisés.

## Les verrous de ressources

Un **verrou** (*lock*) protège contre une erreur humaine, même pour un utilisateur qui a tous les droits :

| Verrou | Effet |
|---|---|
| `CanNotDelete` (« Supprimer » dans le portail) | Lecture et modification permises, suppression interdite |
| `ReadOnly` (« Lecture seule ») | Lecture seule : aucune modification ni suppression |

Un verrou s'hérite : posé sur un groupe de ressources, il protège toutes les ressources du groupe. Il faut le retirer explicitement (ce qui demande des droits particuliers) avant de supprimer.

> Attention au verrou `ReadOnly` : certaines opérations qui semblent être des lectures sont en réalité des écritures côté Azure (par exemple lister les clés d'un compte de stockage). Il peut donc bloquer des usages inattendus.

## À retenir

- Le **locataire** Entra ID est l'annuaire de l'organisation : utilisateurs, groupes, applications, identités managées.
- Entra ID authentifie ; Azure RBAC autorise l'accès aux ressources.
- Hiérarchie : groupes d'administration → abonnements → groupes de ressources → ressources.
- Un abonnement est une limite de facturation, d'accès et de quotas ; il fait confiance à un seul locataire.
- Un groupe de ressources rassemble ce qui partage le même cycle de vie ; le supprimer supprime tout son contenu.
- Une convention de nommage et des verrous évitent bien des erreurs.

## Exercices

### Exercice 1 — Organiser SMK Academy

SMK Academy veut un environnement de développement et un environnement de production, une facture séparée pour chacun, et des règles de conformité plus strictes en production. Proposez une organisation.

```solution-text
- Un locataire Entra ID unique (celui de SMKTECH).
- Deux groupes d'administration sous la racine : « Production » et « Hors production ».
- Un abonnement par environnement (smk-prod dans « Production », smk-dev dans « Hors production ») :
  chacun a sa facturation, et les stratégies plus strictes sont affectées au groupe « Production ».
- Dans chaque abonnement, des groupes de ressources par cycle de vie, par exemple
  rg-smkacademy-prod-frc (application) et rg-reseau-prod-frc (réseau partagé).
```

### Exercice 2 — Vrai ou faux ?

(a) Une ressource peut appartenir à deux groupes de ressources. (b) Les ressources d'un groupe de ressources situé en France Central peuvent être en West Europe. (c) Supprimer un groupe de ressources laisse ses ressources orphelines.

```solution-text
(a) Faux : une ressource appartient à exactement un groupe de ressources.
(b) Vrai : la région du groupe concerne ses métadonnées ; ses ressources peuvent être ailleurs.
(c) Faux : supprimer le groupe supprime toutes ses ressources. D'où l'intérêt des verrous.
```

### Exercice 3 — Nommer

Proposez des noms pour un coffre de clés (Key Vault) et un compte de stockage du projet « catalogue », en production, région France Central, en respectant la convention de la leçon.

```solution-text
Coffre de clés : kv-catalogue-prod-frc (les tirets sont permis pour Key Vault ; son nom est,
lui aussi, globalement unique car il forme l'adresse https://kv-catalogue-prod-frc.vault.azure.net).
Compte de stockage : stcatalogueprodfrc01 (lettres minuscules et chiffres uniquement).
Vérifiez toujours les règles de longueur propres à chaque type de ressource.
```
"""

M1_L3 = r"""
## Trois façons de piloter Azure

Toutes les actions sur Azure passent par la même porte : **Azure Resource Manager** (ARM), le service qui reçoit les demandes, vérifie l'identité et les droits, puis transmet aux fournisseurs de ressources (`Microsoft.Compute` pour les machines virtuelles, `Microsoft.Storage` pour le stockage…). Que vous cliquiez dans le portail ou tapiez une commande, ARM applique les mêmes contrôles.

| Outil | Pour quoi faire | Point fort |
|---|---|---|
| **Portail Azure** (portal.azure.com) | Découvrir, visualiser, diagnostiquer | Visuel, assistants guidés |
| **Azure CLI** (`az`) | Scripter, automatiser, aller vite | Multiplateforme, sortie JSON |
| **Azure PowerShell** (`Az`) | Même usage, en PowerShell | Objets PowerShell |
| **Infrastructure as Code** (Bicep, Terraform) | Décrire l'infrastructure dans des fichiers versionnés | Reproductible (module 5) |

Cette formation utilise surtout la CLI, plus facile à reproduire et à relire qu'une suite de captures d'écran. L'interface du portail évolue souvent : si un menu a changé de nom, utilisez la barre de recherche en haut du portail.

> **Azure Cloud Shell** est un terminal (Bash ou PowerShell) ouvert dans le navigateur depuis l'icône `>_` du portail. La CLI y est déjà installée et connectée à votre compte. Pour conserver vos fichiers entre les sessions, il peut vous proposer d'associer un compte de stockage.

## Se connecter et choisir l'abonnement

Tous les exemples de cette formation sont **illustratifs** : ils n'ont pas été exécutés contre un véritable abonnement, et les identifiants sont fictifs.

```bash
az login                      # ouvre le navigateur (ou propose un code à saisir)
az account show --output table
az account list --output table
az account set --subscription "smk-dev"
```

Sortie illustrative de `az account show --output table` (identifiants fictifs) :

```text
EnvironmentName    HomeTenantId                          IsDefault    Name     State    TenantId
-----------------  ------------------------------------  -----------  -------  -------  ------------------------------------
AzureCloud         00000000-0000-0000-0000-000000000000  True         smk-dev  Enabled  00000000-0000-0000-0000-000000000000
```

> Prenez l'habitude de vérifier l'abonnement actif avant toute création ou suppression : une commande lancée dans le mauvais abonnement est une erreur classique.

## Anatomie d'une commande `az`

Les commandes suivent le schéma `az <groupe> [<sous-groupe>] <action> --paramètres` :

```bash
az group create --name rg-smkacademy-dev-frc --location francecentral --tags env=dev projet=smkacademy
az group list --output table
az group show --name rg-smkacademy-dev-frc
```

Sortie illustrative de `az group create` (abonnement fictif) :

```json
{
  "id": "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc",
  "location": "francecentral",
  "managedBy": null,
  "name": "rg-smkacademy-dev-frc",
  "properties": {
    "provisioningState": "Succeeded"
  },
  "tags": {
    "env": "dev",
    "projet": "smkacademy"
  },
  "type": "Microsoft.Resources/resourceGroups"
}
```

Toute commande accepte `--help` (ou `-h`) ; c'est la documentation la plus fiable, car elle correspond exactement à votre version de la CLI. `az find "créer une machine virtuelle"` propose aussi des exemples.

## Formats de sortie et requêtes JMESPath

L'option `--output` (ou `-o`) choisit le format : `json` (par défaut), `jsonc` (JSON coloré), `table`, `tsv`, `yaml`, `none`. L'option `--query` filtre la sortie avec le langage **JMESPath** :

```bash
# Noms et régions de tous les groupes de ressources
az group list --query "[].{nom:name, region:location}" --output table

# Uniquement les groupes étiquetés env=dev
az group list --query "[?tags.env=='dev'].name" --output tsv

# Récupérer une valeur dans une variable shell
RG_ID=$(az group show --name rg-smkacademy-dev-frc --query id --output tsv)
```

`tsv` est idéal pour récupérer une valeur brute dans un script : pas de guillemets, pas d'accolades.

## L'identifiant de ressource

Chaque ressource possède un **identifiant de ressource** (*resource ID*) unique, construit toujours de la même façon :

```text
/subscriptions/<id-abonnement>/resourceGroups/<groupe>/providers/<espace-de-noms>/<type>/<nom>
```

Par exemple, pour un compte de stockage :

```text
/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc/providers/Microsoft.Storage/storageAccounts/stsmkacademydevfrc01
```

Cet identifiant sert partout : pour donner un droit à une **étendue** précise (module 2), pour cibler une alerte ou pour référencer une ressource dans un modèle Bicep.

## Exploiter la sortie JSON avec Python

La CLI produit du JSON : n'importe quel langage peut le traiter. Voici un script qui analyse une sortie de `az group list` (enregistrée dans une chaîne pour l'exemple) et repère les groupes sans étiquette `env` :

```python
import json

sortie_cli = '''[
  {"name": "rg-smkacademy-dev-frc", "location": "francecentral", "tags": {"env": "dev"}},
  {"name": "rg-test-paul", "location": "westeurope", "tags": null},
  {"name": "rg-reseau-prod-frc", "location": "francecentral", "tags": {"env": "prod"}}
]'''

groupes = json.loads(sortie_cli)
for g in groupes:
    tags = g["tags"] or {}
    statut = tags.get("env", "ÉTIQUETTE MANQUANTE")
    print(f"{g['name']:<24} {g['location']:<14} {statut}")
```

```text
rg-smkacademy-dev-frc    francecentral  dev
rg-test-paul             westeurope     ÉTIQUETTE MANQUANTE
rg-reseau-prod-frc       francecentral  prod
```

Notez que `tags` vaut `null` (donc `None` en Python) quand un groupe n'a aucune étiquette : `g["tags"] or {}` évite une erreur.

## Valeurs par défaut, verrous et nettoyage

```bash
# Groupe et région par défaut pour les commandes suivantes
az config set defaults.group=rg-smkacademy-dev-frc defaults.location=francecentral

# Poser un verrou contre la suppression
az lock create --name ne-pas-supprimer --lock-type CanNotDelete --resource-group rg-smkacademy-dev-frc

# Supprimer un groupe de ressources et TOUT son contenu (après avoir retiré le verrou)
az group delete --name rg-test-paul --yes --no-wait
```

Certains services exigent que leur **fournisseur de ressources** soit inscrit dans l'abonnement avant la première utilisation : `az provider register --namespace Microsoft.App` (Container Apps, par exemple). Le portail le fait souvent automatiquement.

> `--yes` supprime la demande de confirmation : à réserver aux scripts relus. Dans un abonnement d'apprentissage, supprimer le groupe de ressources à la fin de chaque séance est le meilleur moyen de ne pas payer des ressources oubliées.

## À retenir

- Portail, CLI, PowerShell et Bicep passent tous par Azure Resource Manager, qui applique les mêmes contrôles d'accès.
- Vérifiez l'abonnement actif avec `az account show` avant toute action.
- `--output table|tsv|json` choisit le format ; `--query` filtre avec JMESPath.
- L'identifiant de ressource `/subscriptions/…/resourceGroups/…/providers/…` désigne une ressource de façon unique.
- `az group delete` supprime tout le contenu du groupe : verrouillez ce qui est précieux.

## Exercices

### Exercice 1 — Créer et étiqueter

Écrivez les commandes qui créent le groupe `rg-formation-azure` en France Central avec les étiquettes `env=formation` et `proprietaire=amina`, puis affichent uniquement son état de provisionnement.

```solution-bash
az group create --name rg-formation-azure --location francecentral \
  --tags env=formation proprietaire=amina
az group show --name rg-formation-azure --query properties.provisioningState --output tsv
# Succeeded
```

### Exercice 2 — Lire un identifiant

Dans l'identifiant `/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-web/providers/Microsoft.Web/sites/app-catalogue`, identifiez l'abonnement, le groupe, le fournisseur, le type et le nom.

```solution-text
Abonnement : 00000000-0000-0000-0000-000000000000 (fictif)
Groupe de ressources : rg-web
Fournisseur (espace de noms) : Microsoft.Web
Type : sites (une application App Service)
Nom : app-catalogue
```

### Exercice 3 — Lister proprement

Écrivez une commande qui affiche, sous forme de tableau, le nom et la région des groupes de ressources situés en France Central uniquement.

```solution-bash
az group list --query "[?location=='francecentral'].{nom:name, region:location}" --output table
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Identités, sécurité et gouvernance
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Qui peut faire quoi, et où ?

**Azure RBAC** (*role-based access control*, contrôle d'accès en fonction du rôle) répond à trois questions, qui forment une **affectation de rôle** (*role assignment*) :

| Question | Élément | Exemple |
|---|---|---|
| **Qui ?** | Le principal de sécurité | Un utilisateur, un groupe, un principal de service, une identité managée |
| **Quoi ?** | La définition de rôle | « Lecteur », « Contributeur de données Blob du stockage » |
| **Où ?** | L'étendue (*scope*) | Un groupe d'administration, un abonnement, un groupe de ressources, une ressource |

Sans affectation, un utilisateur, même présent dans le locataire, ne voit **aucune** ressource Azure. RBAC fonctionne par **autorisations additives** : les droits de toutes vos affectations s'additionnent.

## Les rôles intégrés fondamentaux

Azure fournit des centaines de rôles intégrés. Quatre sont à connaître par cœur :

| Rôle (nom anglais) | Peut | Ne peut pas |
|---|---|---|
| **Owner** (Propriétaire) | Tout faire, y compris donner des droits | — |
| **Contributor** (Contributeur) | Créer, modifier, supprimer des ressources | Donner des droits à d'autres |
| **Reader** (Lecteur) | Tout voir | Modifier quoi que ce soit |
| **User Access Administrator** | Gérer les affectations de rôle | Gérer les ressources elles-mêmes |

À côté, des rôles **spécialisés** ciblent un service : *Virtual Machine Contributor*, *Storage Account Contributor*, *Key Vault Secrets User*, *AcrPull*… Préférez-les aux rôles généraux.

## Plan de contrôle et plan de données

Une distinction essentielle :

- le **plan de contrôle** (*control plane*) gère les ressources : créer un compte de stockage, changer sa configuration ;
- le **plan de données** (*data plane*) accède au contenu : lire un blob, lire un secret, interroger une base.

Le rôle **Contributor** sur un compte de stockage permet de le configurer, mais pas, à lui seul, de lire les blobs avec une identité Entra ID : il faut pour cela un rôle de données comme **Storage Blob Data Reader**. Dans une définition de rôle, les permissions de contrôle sont dans `Actions`, celles de données dans `DataActions`.

> Piège : le rôle Contributor permet aussi de lister les **clés d'accès** du compte de stockage, qui donnent un accès complet aux données. C'est une raison de plus pour désactiver l'accès par clé partagée quand c'est possible (module 3).

## L'étendue et l'héritage

Les étendues forment une hiérarchie, et **une affectation s'hérite vers le bas** :

```text
Groupe d'administration        ← affectation ici = vaut pour tous les abonnements dessous
└── Abonnement                 ← affectation ici = vaut pour tous ses groupes de ressources
    └── Groupe de ressources   ← affectation ici = vaut pour toutes ses ressources
        └── Ressource          ← affectation la plus ciblée
```

Une affectation ne « remonte » jamais : être Contributor sur `rg-site-dev` ne donne aucun droit sur l'abonnement ni sur `rg-site-prod`. Et puisque les droits s'additionnent, on ne peut pas retirer à un niveau inférieur un droit hérité d'un niveau supérieur avec une simple affectation (seules les **affectations de refus**, créées par certains mécanismes d'Azure, bloquent une action).

## Le principe du moindre privilège

Donnez **le rôle le plus restreint, à l'étendue la plus petite, pour la durée la plus courte** :

1. Commencez par **Reader**, ou par un rôle spécialisé.
2. Ciblez le **groupe de ressources** ou la ressource, pas l'abonnement.
3. Affectez les rôles à des **groupes** Entra ID plutôt qu'à des personnes : l'arrivée ou le départ d'un collègue se gère dans le groupe.
4. Limitez le nombre de **Owner** ; utilisez PIM, si votre licence le permet, pour les rôles sensibles activés à la demande.
5. Révisez régulièrement les affectations.

## Créer une affectation avec la CLI

```bash
# Identifiant (object ID) du groupe Entra ID « Equipe-Web »
GROUPE_ID=$(az ad group show --group "Equipe-Web" --query id --output tsv)

# Donner le rôle Lecteur sur un groupe de ressources
az role assignment create \
  --assignee-object-id "$GROUPE_ID" \
  --assignee-principal-type Group \
  --role "Reader" \
  --scope "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc"

# Lister les affectations sur ce groupe de ressources
az role assignment list --resource-group rg-smkacademy-dev-frc --output table
```

Préciser `--assignee-object-id` et `--assignee-principal-type` évite une recherche dans l'annuaire et fonctionne même juste après la création du principal. Extrait illustratif de la réponse (identifiants fictifs ; l'identifiant de définition de rôle est celui du rôle intégré Reader, identique dans tous les locataires) :

```json
{
  "id": "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc/providers/Microsoft.Authorization/roleAssignments/00000000-0000-0000-0000-000000000000",
  "name": "00000000-0000-0000-0000-000000000000",
  "principalId": "00000000-0000-0000-0000-000000000000",
  "principalType": "Group",
  "resourceGroup": "rg-smkacademy-dev-frc",
  "roleDefinitionId": "/subscriptions/00000000-0000-0000-0000-000000000000/providers/Microsoft.Authorization/roleDefinitions/acdd72a7-3385-48ef-bd42-f606fba81ae7",
  "scope": "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc",
  "type": "Microsoft.Authorization/roleAssignments"
}
```

> Une nouvelle affectation peut mettre quelques minutes à prendre effet. Si un accès est refusé juste après l'avoir accordé, patientez avant de chercher une autre cause.

## Les rôles personnalisés

Si aucun rôle intégré ne convient, créez un **rôle personnalisé**, décrit en JSON. Voici un rôle d'opérateur qui peut voir, démarrer, redémarrer et désallouer des machines virtuelles, sans pouvoir les créer ni les supprimer :

```json
{
  "Name": "Operateur VM SMK",
  "IsCustom": true,
  "Description": "Voir, démarrer, redémarrer et désallouer les machines virtuelles.",
  "Actions": [
    "Microsoft.Compute/virtualMachines/read",
    "Microsoft.Compute/virtualMachines/start/action",
    "Microsoft.Compute/virtualMachines/restart/action",
    "Microsoft.Compute/virtualMachines/deallocate/action",
    "Microsoft.Resources/subscriptions/resourceGroups/read"
  ],
  "NotActions": [],
  "DataActions": [],
  "NotDataActions": [],
  "AssignableScopes": [
    "/subscriptions/00000000-0000-0000-0000-000000000000"
  ]
}
```

```bash
az role definition create --role-definition @operateur-vm.json
```

Les permissions suivent le format `<fournisseur>/<type>/<opération>` ; le caractère `*` sert de joker (`Microsoft.Compute/*/read`). `NotActions` **soustrait** des permissions à `Actions` : ce n'est pas un refus, un autre rôle peut toujours les accorder. `AssignableScopes` limite les étendues où le rôle peut être affecté.

> Équivalence AWS : une définition de rôle ressemble à une politique IAM, mais le modèle est différent : dans Azure, on affecte le rôle à une étendue, et les droits ne s'appliquent qu'en dessous.

## À retenir

- Une affectation de rôle = **qui** (principal) + **quoi** (rôle) + **où** (étendue).
- Owner, Contributor, Reader, User Access Administrator : les quatre rôles de base ; préférez les rôles spécialisés.
- Le plan de contrôle gère les ressources (`Actions`) ; le plan de données accède au contenu (`DataActions`).
- Les affectations s'héritent vers le bas et s'additionnent ; `NotActions` n'est pas un refus.
- Moindre privilège : rôle restreint, étendue réduite, affecté à des groupes.

## Exercices

### Exercice 1 — Choisir le rôle et l'étendue

Une stagiaire doit consulter (sans rien modifier) les ressources du groupe `rg-smkacademy-dev-frc` uniquement. Écrivez l'affectation, sachant que son object ID est dans la variable `$STAGIAIRE_ID`.

```solution-bash
az role assignment create \
  --assignee-object-id "$STAGIAIRE_ID" \
  --assignee-principal-type User \
  --role "Reader" \
  --resource-group rg-smkacademy-dev-frc
# Mieux encore : l'ajouter à un groupe Entra ID « Stagiaires » qui possède cette affectation.
```

### Exercice 2 — Analyser des droits

Paul est Reader sur l'abonnement et Contributor sur `rg-site-dev`. Peut-il (a) supprimer une application de `rg-site-dev` ; (b) voir les ressources de `rg-site-prod` ; (c) modifier une ressource de `rg-site-prod` ; (d) donner le rôle Reader à un collègue sur `rg-site-dev` ?

```solution-text
(a) Oui : Contributor sur rg-site-dev permet de supprimer.
(b) Oui : Reader sur l'abonnement s'hérite sur tous ses groupes de ressources.
(c) Non : il n'a que Reader à ce niveau.
(d) Non : Contributor ne permet pas de gérer les affectations de rôle
    (il faudrait Owner, User Access Administrator ou un rôle équivalent).
```

### Exercice 3 — Rôle personnalisé

Écrivez la liste `Actions` d'un rôle personnalisé qui permet seulement de lire les comptes de stockage et de lister leurs conteneurs Blob via le plan de contrôle.

```solution-json
{
  "Actions": [
    "Microsoft.Storage/storageAccounts/read",
    "Microsoft.Storage/storageAccounts/blobServices/containers/read"
  ]
}
```
"""

M2_L2 = r"""
## Le problème des secrets

Une application web doit se connecter à sa base de données, lire des fichiers dans un compte de stockage, appeler une API. La solution naïve consiste à mettre des mots de passe ou des clés dans la configuration. Problèmes : ces secrets fuient (dépôt Git, journaux, capture d'écran), il faut les changer régulièrement, et l'on ne sait plus qui les utilise.

Azure propose deux outils complémentaires :

- les **identités managées** : l'application **n'a plus de secret du tout** pour accéder aux services Azure compatibles avec Entra ID ;
- **Azure Key Vault** : un coffre sécurisé pour les secrets qui restent indispensables (clé d'API d'un partenaire, chaîne de connexion d'un service externe), ainsi que les clés de chiffrement et les certificats.

## Les identités managées

Une **identité managée** (*managed identity*) est une identité Entra ID créée et gérée par Azure pour une ressource (application App Service, fonction, machine virtuelle, conteneur…). Azure s'occupe des informations d'identification et de leur renouvellement ; votre code demande simplement un **jeton d'accès** à la plateforme.

| Type | Cycle de vie | Usage typique |
|---|---|---|
| **Affectée par le système** (*system-assigned*) | Liée à la ressource : créée avec elle, supprimée avec elle | Une application qui accède à ses propres dépendances |
| **Affectée par l'utilisateur** (*user-assigned*) | Ressource Azure indépendante, attachable à plusieurs ressources | Plusieurs instances partageant les mêmes droits ; identité créée avant l'application |

Le principe est toujours le même, en trois étapes :

1. **Activer** l'identité sur la ressource ;
2. **Donner un rôle RBAC** à cette identité sur la ressource cible (compte de stockage, coffre de clés…) ;
3. Dans le code, **utiliser une bibliothèque Azure** qui récupère automatiquement le jeton.

```bash
# 1. Identité affectée par le système sur une application App Service
PRINCIPAL_ID=$(az webapp identity assign --name app-smkacademy-dev-frc \
  --resource-group rg-smkacademy-dev-frc --query principalId --output tsv)

# 2. Droit de lecture/écriture sur les blobs d'un compte de stockage
STORAGE_ID=$(az storage account show --name stsmkacademydevfrc01 \
  --resource-group rg-smkacademy-dev-frc --query id --output tsv)
az role assignment create --assignee-object-id "$PRINCIPAL_ID" \
  --assignee-principal-type ServicePrincipal \
  --role "Storage Blob Data Contributor" --scope "$STORAGE_ID"

# Variante : identité affectée par l'utilisateur
az identity create --name id-smkacademy-dev --resource-group rg-smkacademy-dev-frc
```

Une identité managée apparaît dans Entra ID comme un principal de service : d'où `--assignee-principal-type ServicePrincipal`.

> Équivalence AWS : une identité managée joue le rôle d'un rôle IAM attaché à une instance EC2 ou à une fonction Lambda.

## Côté code : `DefaultAzureCredential`

Les bibliothèques Azure (SDK) pour Python, .NET, Java, JavaScript et Go proposent une classe `DefaultAzureCredential` qui essaie successivement plusieurs sources d'identité : variables d'environnement, identité managée, session de la CLI Azure du développeur… Le **même code** fonctionne donc sur votre poste (avec `az login`) et en production (avec l'identité managée).

Exemple en Python, qui nécessite les paquets `azure-identity` et `azure-storage-blob` (non exécuté ici, faute d'abonnement) :

```python
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient

credential = DefaultAzureCredential()   # aucun mot de passe, aucune clé
client = BlobServiceClient(
    account_url="https://stsmkacademydevfrc01.blob.core.windows.net",
    credential=credential,
)
for blob in client.get_container_client("supports-cours").list_blobs():
    print(blob.name)
```

En production, il est recommandé de remplacer `DefaultAzureCredential` par une classe plus précise (`ManagedIdentityCredential`) pour éviter les tentatives inutiles et rendre le comportement prévisible.

## Azure Key Vault

**Key Vault** stocke trois types d'objets :

| Objet | Exemple | Ce que fait Key Vault |
|---|---|---|
| **Secret** | Clé d'API d'un prestataire, mot de passe d'un service externe | Stocke et restitue la valeur, avec historique des versions |
| **Clé** | Clé RSA de chiffrement | Chiffre, déchiffre, signe **sans jamais exposer** la clé privée |
| **Certificat** | Certificat TLS d'un domaine | Stocke et peut renouveler le certificat auprès d'autorités partenaires |

Deux modèles d'autorisation existent pour le plan de données : les anciennes **stratégies d'accès** (*access policies*) et **Azure RBAC**, recommandé aujourd'hui car il unifie la gestion des droits avec le reste d'Azure. Rôles RBAC utiles :

| Rôle | Pour |
|---|---|
| Key Vault Administrator | Gérer tout le contenu du coffre |
| Key Vault Secrets Officer | Créer et gérer les secrets |
| Key Vault Secrets User | **Lire** la valeur des secrets (idéal pour une application) |
| Key Vault Crypto User | Utiliser les clés pour chiffrer, signer… |

## Protection contre la suppression

- La **suppression réversible** (*soft delete*) conserve un coffre ou un secret supprimé pendant une période de rétention configurable (entre 7 et 90 jours) : on peut le **récupérer**. Elle est activée par défaut et ne peut plus être désactivée sur les nouveaux coffres.
- La **protection contre le vidage** (*purge protection*) interdit de supprimer définitivement avant la fin de la rétention, même pour un administrateur. Indispensable si le coffre contient des clés de chiffrement de données : perdre la clé, c'est perdre les données.

```bash
az keyvault create --name kv-smkacademy-dev-frc --resource-group rg-smkacademy-dev-frc \
  --location francecentral --enable-rbac-authorization true \
  --enable-purge-protection true --retention-days 90

# Donner à l'application le droit de lire les secrets de ce coffre
KV_ID=$(az keyvault show --name kv-smkacademy-dev-frc --query id --output tsv)
az role assignment create --assignee-object-id "$PRINCIPAL_ID" \
  --assignee-principal-type ServicePrincipal --role "Key Vault Secrets User" --scope "$KV_ID"

# Stocker un secret à partir d'un fichier (évite qu'il apparaisse dans l'historique du shell)
az keyvault secret set --vault-name kv-smkacademy-dev-frc --name api-partenaire --file ./cle.txt
```

> Même avec le rôle Owner sur l'abonnement, vous ne pouvez pas lire un secret d'un coffre en mode RBAC sans un rôle de **données** Key Vault : le plan de données est séparé.

## Lire un secret depuis l'application

Deux options :

1. **Références Key Vault** d'App Service et d'Azure Functions : une variable d'application vaut `@Microsoft.KeyVault(SecretUri=https://kv-smkacademy-dev-frc.vault.azure.net/secrets/api-partenaire/)` ; la plateforme résout la valeur avec l'identité managée et l'expose comme variable d'environnement. Le code ne change pas.
2. **SDK** : `SecretClient` du paquet `azure-keyvault-secrets` avec `DefaultAzureCredential` (non exécuté ici) :

```python
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

client = SecretClient(vault_url="https://kv-smkacademy-dev-frc.vault.azure.net",
                      credential=DefaultAzureCredential())
cle_api = client.get_secret("api-partenaire").value  # ne jamais l'afficher ni la journaliser
```

## Bonnes pratiques

- **Préférez une identité managée à un secret** chaque fois que le service cible accepte l'authentification Entra ID (Storage, SQL Database, Key Vault, Service Bus, Cosmos DB…).
- Un coffre par application et par environnement : on limite ainsi la portée d'une fuite et les droits nécessaires.
- Activez la protection contre le vidage en production, et l'envoi des journaux du coffre vers Log Analytics (module 5).
- Restreignez l'accès réseau du coffre (pare-feu, point de terminaison privé) en production.

## À retenir

- Une identité managée donne une identité Entra ID à une ressource, sans secret à gérer.
- Système : liée au cycle de vie de la ressource ; utilisateur : ressource indépendante et partageable.
- Activer l'identité, lui donner un rôle RBAC, utiliser `DefaultAzureCredential` dans le code.
- Key Vault stocke secrets, clés et certificats ; le modèle RBAC est recommandé.
- Suppression réversible et protection contre le vidage évitent les pertes définitives.

## Exercices

### Exercice 1 — Système ou utilisateur ?

Cinq instances de Container Apps doivent toutes lire les mêmes blobs, et l'équipe veut préparer les droits avant de créer les applications. Quel type d'identité choisir et pourquoi ?

```solution-text
Une identité affectée par l'utilisateur : c'est une ressource indépendante, créée à l'avance,
à laquelle on donne une seule fois le rôle Storage Blob Data Reader. On l'attache ensuite aux
cinq applications. Avec des identités système, il faudrait cinq affectations, à refaire
à chaque recréation d'application.
```

### Exercice 2 — Diagnostiquer un refus

Une application avec identité managée reçoit « 403 Forbidden » en lisant un secret. Le coffre est en mode RBAC et l'identité a le rôle Contributor sur le coffre. Expliquez et corrigez.

```solution-text
Contributor agit sur le plan de contrôle (configuration du coffre), pas sur le plan de données.
Lire la valeur d'un secret exige un rôle de données : on affecte « Key Vault Secrets User »
à l'identité, à l'étendue du coffre (ou du secret), puis on retire Contributor, inutile ici.
```

### Exercice 3 — Référence Key Vault

Écrivez la valeur d'une variable d'application App Service `CLE_PARTENAIRE` qui pointe vers le secret `api-partenaire` du coffre `kv-catalogue-prod-frc`.

```solution-text
@Microsoft.KeyVault(SecretUri=https://kv-catalogue-prod-frc.vault.azure.net/secrets/api-partenaire/)

Sans numéro de version à la fin de l'URI, la dernière version du secret est utilisée.
L'identité managée de l'application doit avoir le rôle Key Vault Secrets User sur le coffre.
```
"""

M2_L3 = r"""
## Gouverner : des règles plutôt que des rappels

RBAC décide **qui** peut agir. Mais un Contributor légitime peut encore créer une ressource dans une région interdite, oublier les étiquettes ou rendre un stockage public. La **gouvernance** fixe des règles qui s'appliquent automatiquement à tous. Trois outils : Azure Policy, les étiquettes et la gestion des coûts.

## Azure Policy

**Azure Policy** évalue les ressources par rapport à des règles. Une **définition de stratégie** contient une condition (`if`) et un **effet** (`then`). On l'**affecte** ensuite à une étendue (groupe d'administration, abonnement, groupe de ressources) ; elle s'applique en dessous, avec d'éventuelles exclusions.

Principaux effets :

| Effet | Ce qu'il fait |
|---|---|
| `audit` | Laisse faire, mais marque la ressource **non conforme** |
| `deny` | **Refuse** la création ou la modification non conforme |
| `modify` | Ajoute, remplace ou supprime des propriétés ou des étiquettes |
| `append` | Ajoute des champs lors de la création ou de la mise à jour |
| `auditIfNotExists` | Signale l'absence d'une ressource liée (ex. paramètres de diagnostic) |
| `deployIfNotExists` | Déploie la ressource liée manquante |
| `disabled` | Désactive la stratégie (utile pour tester un paramètre d'effet) |

Microsoft fournit de nombreuses **définitions intégrées** (régions autorisées, étiquette obligatoire, stockage sans accès public…). Plusieurs définitions groupées forment une **initiative** (*policy set*), par exemple un référentiel de sécurité.

> Équivalence AWS : Azure Policy couvre à la fois une partie de ce que font les règles AWS Config (évaluation de conformité) et les SCP d'AWS Organizations (refus préventif).

## Écrire une définition : étiquette obligatoire

Cette stratégie refuse toute ressource qui n'a pas l'étiquette indiquée en paramètre :

```json
{
  "properties": {
    "displayName": "Exiger une étiquette sur les ressources",
    "policyType": "Custom",
    "mode": "Indexed",
    "description": "Refuse la création d'une ressource sans l'étiquette indiquée.",
    "parameters": {
      "tagName": {
        "type": "String",
        "metadata": {
          "displayName": "Nom de l'étiquette",
          "description": "Par exemple : env"
        }
      }
    },
    "policyRule": {
      "if": {
        "field": "[concat('tags[', parameters('tagName'), ']')]",
        "exists": "false"
      },
      "then": {
        "effect": "deny"
      }
    }
  }
}
```

- `mode: "Indexed"` limite l'évaluation aux types de ressources qui acceptent étiquettes et région ; `All` inclut aussi les groupes de ressources et les abonnements.
- `field` désigne une propriété de la ressource (ici une étiquette) ; les expressions entre crochets `[...]` sont évaluées comme dans les modèles ARM.
- Les conditions se combinent avec `allOf` (ET), `anyOf` (OU) et `not`.

## Régions autorisées et stockage privé

Deux règles très courantes, écrites ici sous forme de `policyRule` seule :

```json
{
  "if": {
    "not": {
      "field": "location",
      "in": "[parameters('allowedLocations')]"
    }
  },
  "then": {
    "effect": "[parameters('effect')]"
  }
}
```

```json
{
  "if": {
    "allOf": [
      { "field": "type", "equals": "Microsoft.Storage/storageAccounts" },
      { "field": "Microsoft.Storage/storageAccounts/allowBlobPublicAccess", "notEquals": "false" }
    ]
  },
  "then": {
    "effect": "deny"
  }
}
```

La seconde utilise un **alias** (`Microsoft.Storage/storageAccounts/allowBlobPublicAccess`) : un chemin stable vers une propriété d'un type de ressource. `az provider show --namespace Microsoft.Storage --expand "resourceTypes/aliases"` les liste. Passer l'effet en paramètre (`[parameters('effect')]`) permet de commencer en `audit`, d'observer, puis de basculer en `deny`.

## Affecter et suivre la conformité

```bash
az policy definition create --name exiger-etiquette \
  --display-name "Exiger une étiquette sur les ressources" \
  --rules regle.json --params parametres.json --mode Indexed

az policy assignment create --name exiger-env-dev \
  --policy exiger-etiquette \
  --scope "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-smkacademy-dev-frc" \
  --params '{"tagName": {"value": "env"}}'

az policy state summarize --resource-group rg-smkacademy-dev-frc
```

Une affectation n'agit pas rétroactivement : `deny` bloque les **nouvelles** opérations ; les ressources existantes non conformes sont seulement signalées. Pour corriger l'existant avec `modify` ou `deployIfNotExists`, on lance une **tâche de correction** (*remediation task*), et l'affectation a besoin d'une identité managée avec les droits nécessaires.

## Les étiquettes

Une **étiquette** (*tag*) est une paire nom/valeur attachée à une ressource, un groupe de ressources ou un abonnement : `env=prod`, `projet=smkacademy`, `centre-de-cout=formation`, `proprietaire=equipe-web`. Elles servent à filtrer les coûts, automatiser (arrêt des VM `env=dev` le soir), retrouver un responsable.

Points importants :

- les étiquettes **ne s'héritent pas** automatiquement du groupe de ressources : une stratégie `modify` intégrée (« hériter d'une étiquette du groupe de ressources ») le fait pour vous ;
- elles sont en clair dans les métadonnées : **jamais de données sensibles** ;
- chaque type de ressource a ses limites (nombre, longueur) : consultez la documentation.

```bash
az tag update --resource-id "$STORAGE_ID" --operation Merge --tags centre-de-cout=formation
az resource list --tag env=dev --query "[].{nom:name, type:type}" --output table
```

## Vérifier les étiquettes avec un script

Ce script Python repère les ressources d'un inventaire (format proche de la sortie de `az resource list`) auxquelles il manque des étiquettes obligatoires :

```python
OBLIGATOIRES = {"env", "projet", "proprietaire"}

inventaire = [
    {"name": "app-smkacademy-dev-frc", "tags": {"env": "dev", "projet": "smkacademy", "proprietaire": "web"}},
    {"name": "stsmkacademydevfrc01", "tags": {"env": "dev"}},
    {"name": "vm-test-paul", "tags": None},
]

for r in inventaire:
    manquantes = sorted(OBLIGATOIRES - set(r["tags"] or {}))
    if manquantes:
        print(f"{r['name']} : manque {', '.join(manquantes)}")
conformes = sum(1 for r in inventaire if OBLIGATOIRES <= set(r["tags"] or {}))
print(f"Conformes : {conformes}/{len(inventaire)}")
```

```text
stsmkacademydevfrc01 : manque projet, proprietaire
vm-test-paul : manque env, projet, proprietaire
Conformes : 1/3
```

En pratique, une stratégie Azure Policy en `audit` donne le même résultat à l'échelle d'un abonnement entier, en continu.

## Maîtriser les coûts

Les tarifs Azure varient selon la région, la taille, le volume et les engagements, et ils évoluent : cette formation ne cite **aucun prix**. Utilisez la **calculatrice de prix** officielle avant de déployer, puis les outils suivants.

| Outil | Rôle |
|---|---|
| **Cost Management** – analyse des coûts | Visualiser les dépenses par service, groupe de ressources, étiquette |
| **Budgets** | Définir un montant sur une période et recevoir des **alertes** à des seuils (coûts réels ou prévus) |
| **Azure Advisor** | Recommandations personnalisées : coûts (VM sous-utilisées…), fiabilité, sécurité, performances, excellence opérationnelle |
| Réservations, plans d'économies | Remise contre un engagement d'usage dans la durée |
| VM Spot | Capacité inutilisée à prix réduit, qui peut être reprise à tout moment |

```bash
# Budget mensuel sur l'abonnement actif (montant dans la devise de facturation)
az consumption budget create --budget-name budget-dev --amount 100 \
  --category cost --time-grain monthly --start-date 2027-01-01 --end-date 2027-12-31

# Recommandations de coûts d'Azure Advisor
az advisor recommendation list --category Cost --output table
```

> Un budget **n'arrête pas** les ressources : il envoie des alertes (et peut déclencher un groupe d'actions qui lance une automatisation). La commande `az consumption budget` peut être signalée comme en préversion selon votre version de la CLI ; le portail (Cost Management > Budgets) offre les mêmes réglages.

Gestes simples : supprimer les groupes de ressources de test, arrêter (et **désallouer**) les VM de développement la nuit, choisir la plus petite taille suffisante, adopter le serverless pour les charges intermittentes, appliquer des politiques de cycle de vie au stockage (module 3).

## À retenir

- Azure Policy évalue les ressources : une définition (`if`/`then`) affectée à une étendue.
- `audit` signale, `deny` refuse, `modify` corrige ; commencez en audit, passez en deny.
- Les étiquettes organisent et refacturent ; elles ne s'héritent pas sans stratégie.
- Budgets et alertes préviennent, Advisor recommande ; un budget n'arrête rien.
- Aucun prix n'est stable : utilisez la calculatrice officielle et Cost Management.

## Exercices

### Exercice 1 — Choisir l'effet

Pour chaque besoin, quel effet choisir ? (a) Voir quelles ressources existantes sont hors des régions autorisées sans rien bloquer. (b) Empêcher la création de comptes de stockage autorisant l'accès public. (c) Copier automatiquement l'étiquette `projet` du groupe de ressources sur les ressources.

```solution-text
(a) audit : la stratégie marque les ressources non conformes sans bloquer.
(b) deny : la requête de création non conforme est refusée.
(c) modify (stratégie intégrée « hériter d'une étiquette du groupe de ressources »),
    avec une tâche de correction pour les ressources déjà existantes.
```

### Exercice 2 — Écrire une règle

Écrivez un `policyRule` qui audite les machines virtuelles (`Microsoft.Compute/virtualMachines`) dépourvues d'étiquette `proprietaire`.

```solution-json
{
  "if": {
    "allOf": [
      { "field": "type", "equals": "Microsoft.Compute/virtualMachines" },
      { "field": "tags['proprietaire']", "exists": "false" }
    ]
  },
  "then": {
    "effect": "audit"
  }
}
```

### Exercice 3 — Budget

Votre équipe a reçu un e-mail d'alerte de budget à 100 %, mais les dépenses continuent d'augmenter. Expliquez pourquoi et proposez deux actions.

```solution-text
Un budget ne fait qu'alerter : il n'arrête aucune ressource. Actions possibles :
1. Ouvrir l'analyse des coûts filtrée par groupe de ressources ou par étiquette pour trouver
   la ressource responsable, puis l'arrêter, la réduire ou la supprimer.
2. Associer au budget un groupe d'actions qui déclenche une automatisation (par exemple
   l'arrêt des VM étiquetées env=dev), et consulter les recommandations de coûts d'Advisor.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Dans le modèle de responsabilité partagée, qu'est-ce qui reste toujours à la charge du client, même en SaaS ?", None,
     ["Les correctifs du système d'exploitation", "La sécurité physique des centres de données",
      "Les données, les comptes et identités, et les appareils des utilisateurs", "Le réseau physique entre régions"], [2],
     "Quel que soit le modèle (IaaS, PaaS ou SaaS), le client reste responsable de ses données, de ses identités et des appareils qui accèdent au service. Le physique relève toujours du fournisseur."),
    ("single", "Une application déployée sur une machine virtuelle Azure dont vous gérez le système d'exploitation relève de quel modèle ?", None,
     ["SaaS", "IaaS", "PaaS", "Serverless"], [1],
     "Sur une machine virtuelle, vous gérez le système d'exploitation, ses correctifs et les logiciels : c'est de l'infrastructure en tant que service (IaaS)."),
    ("single", "Qu'est-ce qu'une zone de disponibilité ?", None,
     ["Un pays dans lequel Azure est présent", "Un emplacement physiquement séparé au sein d'une région, avec alimentation, refroidissement et réseau indépendants",
      "Un groupe de ressources répliqué", "Une paire de régions"], [1],
     "Une zone de disponibilité est un ou plusieurs centres de données isolés des autres zones de la même région ; la panne de l'une n'affecte pas les autres."),
    ("true_false", "Une ressource déployée de façon zonale (épinglée dans la zone 2) survit à la perte de la zone 2.", None,
     ["Vrai", "Faux"], [1],
     "Une ressource zonale vit dans une seule zone : si cette zone tombe, la ressource est indisponible. Il faut un déploiement redondant interzone, ou plusieurs instances zonales réparties sur plusieurs zones."),
    ("multiple", "Quelles affirmations sur les groupes de ressources sont exactes ?", None,
     ["Une ressource appartient à exactement un groupe de ressources",
      "Supprimer un groupe de ressources supprime toutes ses ressources",
      "Les ressources doivent être dans la même région que leur groupe",
      "Un groupe de ressources peut contenir d'autres groupes de ressources"], [0, 1],
     "Chaque ressource appartient à un seul groupe, et la suppression du groupe emporte tout son contenu. La région du groupe ne concerne que ses métadonnées, et les groupes ne s'imbriquent pas."),
    ("single", "Quel est l'ancien nom de Microsoft Entra ID ?", None,
     ["Azure Arc", "Active Directory Domain Services", "Azure Active Directory (Azure AD)", "Azure Policy"], [2],
     "Microsoft Entra ID est le nouveau nom d'Azure Active Directory. Il ne faut pas le confondre avec Active Directory Domain Services, l'annuaire installé sur des serveurs Windows."),
    ("single", "Un abonnement Azure peut faire confiance à combien de locataires Entra ID à la fois ?", None,
     ["Un seul", "Deux au maximum", "Autant qu'on veut", "Aucun : les abonnements sont indépendants d'Entra ID"], [0],
     "Un abonnement est associé à un seul locataire Entra ID, qui authentifie les utilisateurs ayant accès à ses ressources. Un locataire, lui, peut posséder plusieurs abonnements."),
    ("single", "Quelle option de la CLI renvoie une valeur brute, sans guillemets, pratique dans une variable shell ?", None,
     ["--output json", "--output table", "--output tsv", "--output jsonc"], [2],
     "Le format tsv produit des valeurs séparées par des tabulations, sans guillemets ni accolades, ce qui convient pour RG_ID=$(az ... --query id -o tsv)."),
    ("single", "Que fait le verrou CanNotDelete posé sur un groupe de ressources ?", None,
     ["Il interdit toute modification des ressources", "Il interdit la suppression du groupe et de ses ressources, mais permet de les modifier",
      "Il chiffre les ressources", "Il empêche seulement les utilisateurs Reader d'agir"], [1],
     "CanNotDelete autorise lecture et modification mais bloque la suppression, pour tous les utilisateurs, propriétaires compris. ReadOnly bloquerait en plus les modifications."),
    ("multiple", "Quels éléments font partie d'un identifiant de ressource Azure ?", "/subscriptions/…/resourceGroups/rg-web/providers/Microsoft.Web/sites/app-catalogue",
     ["L'identifiant de l'abonnement", "Le nom du groupe de ressources", "Le mot de passe de la ressource", "L'espace de noms du fournisseur et le type de ressource"], [0, 1, 3],
     "Un identifiant de ressource contient l'abonnement, le groupe de ressources, le fournisseur (Microsoft.Web), le type (sites) et le nom. Il ne contient jamais de secret."),
]

QUIZ_M2 = [
    ("single", "Quels sont les trois éléments d'une affectation de rôle Azure ?", None,
     ["Un utilisateur, un mot de passe, une région", "Un principal de sécurité, une définition de rôle, une étendue",
      "Une stratégie, un effet, une exclusion", "Un abonnement, un budget, une alerte"], [1],
     "Une affectation de rôle répond à « qui » (principal), « quoi » (définition de rôle) et « où » (étendue). Stratégie et effet relèvent d'Azure Policy."),
    ("single", "Quel rôle intégré permet de créer et supprimer des ressources, mais pas d'accorder des droits à d'autres ?", None,
     ["Owner", "Reader", "User Access Administrator", "Contributor"], [3],
     "Contributor gère les ressources mais ne peut pas créer d'affectations de rôle. Owner peut tout faire ; User Access Administrator gère les droits sans gérer les ressources."),
    ("true_false", "Une affectation Contributor sur un groupe de ressources donne aussi des droits sur l'abonnement parent.", None,
     ["Vrai", "Faux"], [1],
     "Les affectations s'héritent uniquement vers le bas (vers les ressources du groupe), jamais vers le haut."),
    ("single", "Une identité managée a le rôle Contributor sur un compte de stockage. Pourquoi peut-elle ne pas lire les blobs avec son jeton Entra ID ?", None,
     ["Parce que Contributor est un rôle du plan de contrôle ; il faut un rôle de données comme Storage Blob Data Reader",
      "Parce que les identités managées ne fonctionnent pas avec le stockage", "Parce que Contributor est réservé aux groupes",
      "Parce qu'il faut d'abord activer un verrou ReadOnly"], [0],
     "L'accès au contenu (plan de données) via Entra ID exige un rôle avec des DataActions, comme Storage Blob Data Reader ou Contributor. Contributor ne couvre que la gestion de la ressource."),
    ("multiple", "Quelles pratiques respectent le principe du moindre privilège ?", None,
     ["Affecter les rôles à des groupes Entra ID plutôt qu'à des personnes",
      "Donner Owner sur l'abonnement à toute l'équipe pour gagner du temps",
      "Cibler un groupe de ressources plutôt que l'abonnement",
      "Préférer un rôle spécialisé (Key Vault Secrets User) à un rôle général"], [0, 2, 3],
     "Le moindre privilège consiste à choisir le rôle le plus restreint, à la plus petite étendue, affecté à des groupes faciles à réviser. Distribuer Owner largement va à l'encontre de ce principe."),
    ("single", "Quelle différence principale y a-t-il entre une identité managée affectée par le système et une identité affectée par l'utilisateur ?", None,
     ["Seule la seconde peut recevoir des rôles RBAC", "La première est liée au cycle de vie de la ressource ; la seconde est une ressource indépendante, partageable",
      "La première nécessite un mot de passe", "La seconde ne fonctionne qu'avec les machines virtuelles"], [1],
     "L'identité système naît et disparaît avec sa ressource. L'identité utilisateur est créée séparément et peut être attachée à plusieurs ressources ; les deux reçoivent des rôles RBAC."),
    ("single", "Avec un coffre Key Vault en mode RBAC, quel rôle donner à une application qui doit seulement lire des secrets ?", None,
     ["Key Vault Administrator", "Owner", "Key Vault Secrets User", "Contributor"], [2],
     "Key Vault Secrets User permet de lire la valeur des secrets, sans pouvoir les gérer : c'est le rôle minimal. Owner et Contributor agissent sur le plan de contrôle et ne donnent pas, à eux seuls, l'accès aux secrets."),
    ("true_false", "La protection contre le vidage (purge protection) empêche la suppression définitive d'un coffre supprimé avant la fin de la période de rétention.", None,
     ["Vrai", "Faux"], [0],
     "Avec la protection contre le vidage, un coffre ou un objet supprimé reste récupérable pendant toute la rétention : personne ne peut le purger avant, administrateurs compris."),
    ("single", "Que fait l'effet deny d'Azure Policy ?", None,
     ["Il supprime les ressources non conformes existantes", "Il refuse la création ou la modification d'une ressource non conforme",
      "Il envoie un e-mail à l'administrateur", "Il retire les droits RBAC de l'utilisateur"], [1],
     "deny bloque la requête non conforme au moment de la création ou de la mise à jour. Il ne supprime pas les ressources existantes, qui sont seulement signalées comme non conformes."),
    ("multiple", "Quelles affirmations sur les étiquettes et les budgets sont exactes ?", None,
     ["Les étiquettes d'un groupe de ressources sont héritées automatiquement par ses ressources",
      "Un budget envoie des alertes mais n'arrête pas les ressources",
      "Les étiquettes permettent de filtrer l'analyse des coûts",
      "Une étiquette est un bon endroit pour stocker un mot de passe"], [1, 2],
     "Un budget alerte sans arrêter ; les étiquettes servent à filtrer les coûts. Elles ne s'héritent pas sans stratégie modify, et elles sont lisibles en clair : jamais de secret."),
]

MODULES = [
    {
        "position": 1,
        "title": "Fondamentaux d'Azure",
        "description": "Modèle du cloud, responsabilité partagée, régions et zones, organisation d'Azure, portail et Azure CLI.",
        "status": "published",
        "lessons": [
            ("modele-cloud-regions", "Le cloud, la responsabilité partagée et les régions",
             "IaaS, PaaS, SaaS, responsabilité partagée, régions, zones de disponibilité et équivalences AWS.", M1_L1, 40),
            ("organisation-entra-id", "Entra ID et l'organisation des ressources",
             "Locataire, groupes d'administration, abonnements, groupes de ressources, nommage et verrous.", M1_L2, 40),
            ("portail-et-azure-cli", "Le portail, Cloud Shell et Azure CLI",
             "Se connecter, créer un groupe de ressources, formats de sortie, --query et identifiants de ressource.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Fondamentaux d'Azure", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Identités, sécurité et gouvernance",
        "description": "Contrôle d'accès RBAC, identités managées, Key Vault, Azure Policy, étiquettes et maîtrise des coûts.",
        "status": "published",
        "lessons": [
            ("rbac", "Le contrôle d'accès RBAC",
             "Rôles intégrés, étendue, héritage, plan de données, rôles personnalisés et moindre privilège.", M2_L1, 40),
            ("identites-managees-key-vault", "Identités managées et Key Vault",
             "Supprimer les secrets du code, DefaultAzureCredential, coffres de clés et références Key Vault.", M2_L2, 45),
            ("policy-etiquettes-couts", "Azure Policy, étiquettes et coûts",
             "Définitions et effets de stratégie, étiquettes, budgets, alertes et Azure Advisor.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Identités, sécurité et gouvernance", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Réseau, calcul et stockage",
        "description": "Réseaux virtuels et groupes de sécurité réseau, machines virtuelles, comptes de stockage et Blob.",
        "status": "published",
        "lessons": [
            ("reseaux-virtuels", "Les réseaux virtuels",
             "Plans d'adressage, sous-réseaux, NSG, peering, passerelles et points de terminaison privés.", _m35.M3_L1, 40),
            ("machines-virtuelles", "Les machines virtuelles",
             "Images, familles de tailles, disques managés, accès SSH sécurisé et arrêt automatique.", _m35.M3_L2, 40),
            ("stockage", "Le stockage Azure",
             "Comptes de stockage, redondance, Blob, niveaux d'accès, SAS, chiffrement et accès public désactivé.", _m35.M3_L3, 40),
        ],
        "quiz": ("Quiz — Réseau, calcul et stockage", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Applications et données",
        "description": "Azure SQL Database et Cosmos DB, App Service et Azure Functions, conteneurs avec ACR, Container Apps et AKS.",
        "status": "published",
        "lessons": [
            ("bases-de-donnees-managees", "Les bases de données managées",
             "Azure SQL Database, authentification Entra ID, sauvegardes, et aperçu de Cosmos DB.", _m35.M4_L1, 40),
            ("app-service-functions", "App Service et Azure Functions",
             "Plans App Service, emplacements de déploiement, mise à l'échelle, déclencheurs et liaisons.", _m35.M4_L2, 40),
            ("conteneurs", "Les conteneurs sur Azure",
             "Azure Container Registry, Container Apps et aperçu d'AKS.", _m35.M4_L3, 40),
        ],
        "quiz": ("Quiz — Applications et données", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Automatiser et exploiter",
        "description": "Infrastructure as code avec Bicep, supervision, haute disponibilité, sauvegarde et mini-projet complet.",
        "status": "published",
        "lessons": [
            ("bicep-arm", "L'infrastructure as code avec Bicep",
             "Paramètres, ressources, modules, what-if et aperçu des modèles ARM.", _m35.M5_L1, 40),
            ("supervision-haute-disponibilite", "Supervision, haute disponibilité et sauvegarde",
             "Azure Monitor, Log Analytics, alertes, RPO/RTO, équilibrage de charge et Azure Backup.", _m35.M5_L2, 40),
            ("mini-projet-application-web", "Mini-projet : une application web complète",
             "Application, base de données, stockage, identités managées, Key Vault, Bicep et checklist.", _m35.M5_L3, 45),
        ],
        "quiz": ("Quiz — Automatiser et exploiter", _m35.QUIZ_M5),
    },
]
