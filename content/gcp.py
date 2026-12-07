"""Contenu de la formation « Google Cloud » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content gcp`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Fil rouge : l'organisme fictif SMK publie une petite API « notes » conteneurisée. Tous les exemples
utilisent le projet fictif `mon-projet-exemple` (numéro 123456789012), le domaine `exemple.fr` et la
région `europe-west1`, choisie à titre d'exemple. Le mini-projet déploie l'API sur Cloud Run avec
Cloud SQL, Secret Manager, un compte de service dédié et Terraform.

Vérification : aucun projet Google Cloud ni réseau n'était disponible pendant la rédaction ; aucune
commande gcloud, bq ou terraform n'a été exécutée. Les sorties de gcloud sont des exemples illustratifs,
annoncés comme tels. Les documents JSON et YAML ont été analysés avec Python et soumis à des contrôles
de cohérence ; le HCL a été relu (terraform n'est pas installé). Les blocs ```python suivis de ```text
ont été exécutés. Aucun prix, aucun quota, aucun nom de type de machine n'est donné comme fait certain.

Markdown : ```bash pour les commandes, ```json / ```yaml / ```hcl pour les configurations, ```text pour
les sorties, ```solution-<langage> pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("gcp_m3_m5", _Path(__file__).with_name("gcp_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "gcp",
    "title": "Google Cloud",
    "subtitle": "Les fondamentaux de Google Cloud Platform.",
    "description": (
        "Découvrez Google Cloud de façon structurée : modèle du cloud et responsabilité partagée, "
        "organisation des projets, facturation et budgets, régions et zones, puis gestion des identités "
        "et des accès avec IAM et les comptes de service. Vous apprendrez ensuite à utiliser le calcul "
        "(Compute Engine, Cloud Run), le réseau VPC, le stockage et les bases de données managées, "
        "à observer vos applications et à décrire votre infrastructure avec Terraform. Chaque leçon "
        "propose des exercices corrigés, chaque module un quiz noté sur 20, et un mini-projet final "
        "déploie une API conteneurisée sécurisée sur Cloud Run avec Cloud SQL."
    ),
    "category": "Cloud et DevOps",
    "category_slug": "cloud-devops",
    "topic": "GCP",
    "cover_label": "GCP",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Créer des projets et des ressources",
        "Déployer une application",
        "Utiliser les services de données",
    ],
    "prerequisites": [
        "Notions de réseau conseillées",
    ],
    "status": "published",
    "is_premium": False,
    "position": 46,
}

# ---------------------------------------------------------------------------
# Module 1 — Découvrir Google Cloud
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que le cloud ?

Le **cloud computing** (informatique en nuage) consiste à louer à la demande des ressources informatiques (serveurs, stockage, bases de données, réseau) plutôt que de les acheter et de les installer soi-même. Le fournisseur gère des centres de données dans le monde entier ; vous créez des ressources en quelques minutes, par une console web, une ligne de commande ou du code, et vous les supprimez quand vous n'en avez plus besoin.

Cinq caractéristiques reviennent dans toutes les définitions :

| Caractéristique | Ce que cela signifie concrètement |
|---|---|
| Libre-service à la demande | vous créez une machine virtuelle sans appeler personne |
| Accès par le réseau | tout se pilote par Internet, via des API |
| Mutualisation | le matériel physique est partagé entre de nombreux clients, isolés les uns des autres |
| Élasticité | vous ajoutez ou retirez des ressources selon la charge |
| Service mesuré | vous payez ce que vous consommez (temps de calcul, volume stocké, requêtes…) |

**Google Cloud** (souvent abrégé GCP, pour *Google Cloud Platform*) est l'offre cloud de Google, au même titre qu'AWS chez Amazon et Azure chez Microsoft. Les concepts de cette formation sont largement transposables d'un fournisseur à l'autre ; lorsque c'est utile, une équivalence est signalée.

> Les services cloud évoluent vite : noms, interfaces, options et tarifs changent. Cette formation présente les **concepts durables** ; vérifiez toujours les détails dans la documentation officielle au moment de vous lancer.

## Les modèles de service : IaaS, PaaS, serverless, SaaS

Plus le fournisseur prend en charge de couches, moins vous avez à administrer, mais moins vous avez de contrôle.

| Modèle | Vous gérez | Le fournisseur gère | Exemple Google Cloud |
|---|---|---|---|
| **IaaS** (*Infrastructure as a Service*) | système d'exploitation, mises à jour, application, données | matériel, réseau physique, virtualisation | Compute Engine (machines virtuelles) |
| **PaaS / conteneurs managés** | code ou image de conteneur, configuration, données | OS, mise à l'échelle, correctifs de la plateforme | Cloud Run, App Engine, GKE Autopilot |
| **Serverless** (sans serveur) | une fonction ou un conteneur sans état | tout le reste, y compris le passage à zéro instance | Cloud Run, Cloud Run functions |
| **SaaS** (*Software as a Service*) | vos données et vos utilisateurs | l'application entière | Google Workspace |

« Serverless » ne veut pas dire qu'il n'y a pas de serveurs : cela veut dire que vous ne les voyez pas et que vous ne les administrez pas.

## Le modèle de responsabilité partagée

La sécurité dans le cloud est une **responsabilité partagée**. Google sécurise l'infrastructure : bâtiments, matériel, réseau mondial, hyperviseurs. Vous restez responsable de ce que vous y mettez et de la façon dont vous le configurez.

| Couche | Compute Engine (IaaS) | Cloud Run (serverless) |
|---|---|---|
| Données et leur classification | vous | vous |
| Identités et droits d'accès (IAM) | vous | vous |
| Code de l'application et dépendances | vous | vous |
| Système d'exploitation, correctifs | **vous** | Google |
| Mise à l'échelle, disponibilité des instances | **vous** (avec des outils fournis) | Google |
| Matériel, réseau physique, centres de données | Google | Google |

La plupart des incidents de sécurité dans le cloud ne viennent pas d'une faille du fournisseur, mais d'une **mauvaise configuration** du client : un bucket rendu public, une clé de compte de service publiée sur un dépôt Git, un rôle trop large accordé « pour aller vite ». Toute cette formation insiste sur ces points.

## Régions et zones

L'infrastructure de Google Cloud est découpée géographiquement :

- une **région** est une zone géographique indépendante (par exemple `europe-west1` en Belgique ou `europe-west9` à Paris) ;
- chaque région contient plusieurs **zones**, nommées par une lettre : `europe-west1-b`, `europe-west1-c`, `europe-west1-d`. Une zone est un domaine de défaillance : une panne de courant ou de réseau dans une zone ne doit pas toucher les autres ;
- certains services proposent des emplacements **multirégionaux** (par exemple `EU` ou `US` pour Cloud Storage et BigQuery).

Les ressources ont donc une **portée** :

| Portée | Exemples | Conséquence |
|---|---|---|
| **Zonale** | machine virtuelle, disque persistant standard | tombe avec sa zone |
| **Régionale** | sous-réseau, Cloud Run, Cloud SQL en haute disponibilité, groupe d'instances régional | survit à la perte d'une zone |
| **Multirégionale** | bucket multirégional, jeu de données BigQuery `EU` | survit à la perte d'une région |
| **Globale** | réseau VPC, règles de pare-feu, images, équilibreur de charge global | indépendante des régions |

> La liste des régions et des zones s'agrandit régulièrement et tous les services ne sont pas disponibles partout. Consultez-la avec `gcloud compute regions list` ou sur la page « Emplacements » de la documentation. Les noms de région de cette formation sont des exemples.

## Choisir une région

Quatre critères guident le choix :

1. **Conformité et souveraineté** : certaines données (santé, données personnelles) doivent rester dans un pays ou dans l'Union européenne. C'est souvent le critère qui tranche.
2. **Latence** : placez les ressources près de vos utilisateurs.
3. **Disponibilité des services** : le service ou le type de machine voulu existe-t-il dans cette région ?
4. **Coût** : les tarifs varient d'une région à l'autre ; comparez-les avec le simulateur officiel, sans vous fier à un chiffre retenu de mémoire.

Placez aussi ensemble les ressources qui communiquent beaucoup (l'API et sa base de données) : le trafic entre régions est plus lent et peut être facturé.

## Équivalences avec les autres clouds

Si vous connaissez déjà AWS ou Azure, ce tableau vous aidera à vous repérer (les équivalences sont approximatives, chaque service a ses particularités) :

| Google Cloud | AWS | Azure |
|---|---|---|
| Projet | Compte | Abonnement + groupe de ressources |
| Compute Engine | EC2 | Machines virtuelles |
| Cloud Storage | S3 | Blob Storage |
| Cloud SQL | RDS | Azure Database (PostgreSQL, MySQL) |
| Cloud Run | App Runner, ECS sur Fargate | Container Apps |
| Cloud Run functions | Lambda | Azure Functions |
| GKE | EKS | AKS |
| BigQuery | Redshift, Athena | Synapse Analytics |
| Secret Manager | Secrets Manager | Key Vault |
| Cloud Logging, Cloud Monitoring | CloudWatch | Azure Monitor |

Une différence notable : chez Google Cloud, un **réseau VPC est global** et ses sous-réseaux sont régionaux, alors qu'un VPC AWS est régional.

## À retenir

- Le cloud fournit des ressources à la demande, élastiques et facturées à l'usage.
- IaaS, PaaS, serverless et SaaS se distinguent par ce que vous administrez vous-même.
- La sécurité est partagée : Google protège l'infrastructure, vous protégez vos données, vos accès et votre configuration.
- Une région contient plusieurs zones ; chaque ressource a une portée zonale, régionale, multirégionale ou globale.
- On choisit une région d'abord pour la conformité, puis la latence, la disponibilité des services et le coût.

## Exercices

### Exercice 1 — Qui est responsable ?

Pour chaque situation, dites si la responsabilité incombe à Google ou au client : (a) un correctif de sécurité du noyau Linux d'une machine Compute Engine n'a pas été appliqué ; (b) un disque dur tombe en panne dans un centre de données ; (c) un bucket contenant des factures est lisible par tout Internet ; (d) le système d'exploitation sous-jacent d'un service Cloud Run doit être mis à jour.

```solution-text
(a) Le client : sur une VM (IaaS), le système d'exploitation et ses correctifs sont à sa charge.
(b) Google : le matériel physique fait partie de l'infrastructure qu'il gère.
(c) Le client : la configuration des accès (IAM, accès public) est toujours de sa responsabilité.
(d) Google : sur Cloud Run, la plateforme et son système sous-jacent sont gérés par le fournisseur ;
    le client reste responsable de son image de conteneur et de ses dépendances.
```

### Exercice 2 — Portée des ressources

Une application tourne sur une seule machine virtuelle dans `europe-west1-b`, avec une base Cloud SQL configurée en haute disponibilité dans `europe-west1`. La zone `europe-west1-b` subit une panne. Que se passe-t-il pour chaque composant ? Quel est le maillon faible ?

```solution-text
- La machine virtuelle est une ressource zonale : elle devient indisponible avec sa zone.
- Cloud SQL en haute disponibilité est régional : si l'instance principale était dans la zone
  touchée, il bascule automatiquement sur son instance de secours située dans une autre zone.
- Le maillon faible est donc la VM unique. Il faudrait au moins deux instances dans deux zones
  différentes derrière un équilibreur de charge (module 3), ou un service régional comme Cloud Run.
```

### Exercice 3 — Choisir une région

Une mutuelle française déploie un portail destiné à ses adhérents en France. Les données de santé doivent rester dans l'Union européenne. Classez les critères de choix et proposez une démarche.

```solution-text
1. Conformité : seules les régions situées dans l'UE sont envisageables (et, selon les exigences
   applicables, éventuellement une région en France).
2. Latence : parmi celles-ci, privilégier une région proche de la France.
3. Disponibilité : vérifier que tous les services prévus (Cloud Run, Cloud SQL…) y sont proposés.
4. Coût : comparer les régions restantes avec le simulateur de prix officiel.
Les juristes et le délégué à la protection des données valident le choix final.
```
"""

M1_L2 = r"""
## Pourquoi une hiérarchie ?

Dans une entreprise, des dizaines d'équipes créent des ressources cloud. Sans organisation, impossible de savoir qui paie quoi, qui a accès à quoi, ni d'imposer des règles communes. Google Cloud range donc toutes les ressources dans une **hiérarchie** à quatre niveaux :

```text
Organisation (exemple.fr)
├── Dossier « Production »
│   ├── Projet smk-notes-prod
│   └── Projet smk-site-prod
├── Dossier « Hors production »
│   ├── Dossier « Développement »
│   │   └── Projet smk-notes-dev
│   └── Projet smk-bac-a-sable
└── Projet smk-facturation-analyses
```

| Niveau | Rôle |
|---|---|
| **Organisation** | racine, liée à un domaine géré par Google Workspace ou Cloud Identity ; une par entreprise en général |
| **Dossiers** (*folders*) | regroupent des projets par département, environnement ou équipe ; peuvent s'imbriquer |
| **Projets** | conteneur de base : chaque ressource appartient à exactement un projet |
| **Ressources** | machines virtuelles, buckets, bases de données, services Cloud Run… |

Un compte personnel (adresse Gmail) n'a pas d'organisation : ses projets sont « sans organisation ». C'est suffisant pour apprendre, mais une entreprise doit disposer d'une organisation pour gouverner ses projets.

## Le projet : l'unité de base

Le **projet** est l'unité centrale de Google Cloud. Il regroupe des ressources, les API activées, les droits IAM, la facturation et les quotas. Il possède trois identifiants :

| Identifiant | Exemple (fictif) | Propriétés |
|---|---|---|
| Nom du projet | `Notes SMK - production` | libre, modifiable, pour les humains |
| **ID du projet** | `mon-projet-exemple` | **unique au monde, définitif** : il apparaît dans les commandes et les URL |
| Numéro du projet | `123456789012` | attribué par Google, utilisé par certains comptes de service |

L'ID du projet ne peut pas être changé après la création : choisissez-le avec soin (6 à 30 caractères, lettres minuscules, chiffres et tirets, commençant par une lettre). Une convention comme `<entreprise>-<application>-<environnement>` évite bien des confusions.

> Séparez les environnements dans des **projets différents** (développement, recette, production). Une erreur dans le projet de développement ne peut alors pas toucher la production, et les droits se gèrent simplement projet par projet.

## L'héritage des politiques

Les règles posées à un niveau s'appliquent à tout ce qui se trouve en dessous :

- une **politique IAM** (qui a quel rôle) accordée sur un dossier vaut pour tous les projets et ressources de ce dossier. Un rôle accordé en haut ne peut pas être retiré plus bas par une politique d'autorisation : accordez donc les droits au niveau le plus bas possible (voir module 2) ;
- une **politique d'organisation** (*Organization Policy*) impose des contraintes : interdire la création de clés de compte de service, limiter les régions utilisables, interdire les adresses IP externes sur les VM, empêcher l'accès public aux buckets…

Les politiques d'organisation sont un garde-fou : même un propriétaire de projet ne peut pas les contourner.

## Les étiquettes (labels)

Une **étiquette** (*label*) est une paire clé-valeur attachée à une ressource, par exemple `env=prod`, `equipe=pedagogie`, `application=notes`. Elles servent surtout à **ventiler les coûts** dans les rapports de facturation et à filtrer les ressources dans la console ou en ligne de commande.

```bash
# Exemple : étiqueter un bucket (identifiants fictifs)
gcloud storage buckets update gs://smk-notes-exports \
  --update-labels=env=prod,equipe=pedagogie,application=notes
```

Google Cloud propose aussi des **tags** de gestion des ressources, distincts des labels, qui servent à conditionner des politiques (IAM, pare-feu). Ne confondez pas les deux.

## La facturation

Un **compte de facturation** (*Cloud Billing account*) porte le moyen de paiement. Chaque projet qui consomme des ressources payantes doit être **associé** à un compte de facturation ; un même compte peut financer de nombreux projets.

```bash
# Associer un projet à un compte de facturation (identifiants fictifs)
gcloud billing projects link mon-projet-exemple \
  --billing-account=012345-6789AB-CDEF01
```

Quelques notions à connaître :

- les **rôles de facturation** sont distincts des rôles de projet : « Administrateur du compte de facturation », « Utilisateur du compte de facturation » (autorisé à y associer des projets), « Lecteur » ;
- l'**offre gratuite** et les éventuels crédits d'essai évoluent : consultez la page officielle plutôt qu'un chiffre trouvé sur un forum ;
- les rapports de la console ventilent les coûts par projet, service, SKU et étiquette ;
- l'**export de la facturation vers BigQuery** permet d'analyser finement les dépenses avec SQL (module 4).

> Aucun prix n'est donné dans cette formation : ils varient selon la région, le volume, les remises et ils changent. Pour estimer un coût, utilisez le **simulateur de prix** officiel (*Pricing Calculator*) et les rapports de facturation.

## Budgets et alertes

Un **budget** surveille les dépenses d'un compte de facturation (ou d'un sous-ensemble de projets, de services ou d'étiquettes) et déclenche des **alertes** à des seuils choisis, par exemple 50 %, 90 % et 100 % du montant prévu, sur la dépense réelle ou prévisionnelle.

```bash
# Exemple : budget mensuel avec trois seuils d'alerte (montant et identifiants fictifs).
# La devise doit être celle du compte de facturation.
gcloud billing budgets create \
  --billing-account=012345-6789AB-CDEF01 \
  --display-name="Budget formation GCP" \
  --budget-amount=50EUR \
  --threshold-rule=percent=0.5 \
  --threshold-rule=percent=0.9 \
  --threshold-rule=percent=1.0
```

Point essentiel, souvent mal compris :

> **Un budget n'arrête pas les dépenses.** Il envoie des alertes (e-mail, notification Pub/Sub). Pour plafonner réellement, il faut automatiser une action, par exemple une fonction qui reçoit la notification et désactive la facturation du projet, ce qui arrête ses ressources. C'est une mesure radicale, à réserver aux projets de test.

Autres réflexes pour maîtriser les coûts :

- supprimez les ressources inutilisées (disques orphelins, adresses IP réservées non utilisées, instances oubliées) ;
- pour un projet d'apprentissage, supprimez le projet entier à la fin : c'est le moyen le plus sûr de tout arrêter ;
- les **quotas** limitent la quantité de ressources par projet et par région ; ils protègent aussi contre une création accidentelle massive. Ils sont visibles dans la console (« IAM et administration > Quotas ») et leurs valeurs varient selon le projet.

## À retenir

- Hiérarchie : organisation → dossiers → projets → ressources.
- L'ID du projet est unique au monde et définitif ; séparez les environnements dans des projets distincts.
- Politiques IAM et politiques d'organisation s'héritent de haut en bas.
- Les étiquettes ventilent les coûts ; un projet payant doit être lié à un compte de facturation.
- Un budget alerte mais ne bloque pas les dépenses ; aucun prix n'est fixe, utilisez le simulateur officiel.

## Exercices

### Exercice 1 — Concevoir une hiérarchie

L'organisme SMK a trois applications (site, notes, paiements) et trois environnements (dev, recette, prod). L'équipe sécurité doit voir tous les projets de production. Proposez une hiérarchie et des ID de projet.

```solution-text
Organisation exemple.fr
├── Dossier Production   ← l'équipe sécurité reçoit un rôle de lecture ICI, hérité par les 3 projets
│   ├── smk-site-prod
│   ├── smk-notes-prod
│   └── smk-paiements-prod
├── Dossier Recette
│   └── smk-site-rec, smk-notes-rec, smk-paiements-rec
└── Dossier Développement
    └── smk-site-dev, smk-notes-dev, smk-paiements-dev
Un projet par application et par environnement isole les erreurs et les droits.
(Les ID réels doivent être uniques au monde : un suffixe peut être nécessaire.)
```

### Exercice 2 — Vrai ou faux ?

(a) On peut renommer l'ID d'un projet si l'on s'est trompé. (b) Un budget à 100 % coupe automatiquement les ressources. (c) Un rôle accordé sur un dossier s'applique aux projets de ce dossier. (d) Les étiquettes permettent de ventiler la facture par équipe.

```solution-text
(a) Faux : seul le nom d'affichage est modifiable ; l'ID est définitif.
(b) Faux : un budget envoie des alertes. Couper les ressources demande une automatisation explicite.
(c) Vrai : les politiques IAM s'héritent vers le bas de la hiérarchie.
(d) Vrai : les rapports de facturation peuvent être filtrés et regroupés par étiquette.
```

### Exercice 3 — Budget d'un projet de formation

Vous créez un projet pour suivre cette formation. Écrivez la liste des précautions à prendre pour éviter une mauvaise surprise sur la facture.

```solution-text
- Créer un budget avec des alertes à 50 %, 90 % et 100 %, envoyées à une adresse lue régulièrement.
- Étiqueter les ressources (formation=gcp) pour les retrouver dans les rapports.
- Préférer les services qui passent à zéro (Cloud Run) et arrêter les VM après usage.
- Vérifier chaque semaine le rapport de facturation et la liste des ressources.
- À la fin, supprimer le projet entier (gcloud projects delete mon-projet-exemple) :
  il passe en attente de suppression puis ses ressources sont arrêtées.
```
"""

M1_L3 = r"""
## Trois façons de piloter Google Cloud

| Outil | Pour quoi faire |
|---|---|
| **Console** web | découvrir, visualiser, configurer ponctuellement |
| **gcloud CLI** | automatiser, documenter, reproduire des actions en ligne de commande |
| **Infrastructure as code** (Terraform, module 5) | décrire toute l'infrastructure dans des fichiers versionnés |

Toutes passent par les mêmes **API** de Google Cloud : ce que vous faites dans la console peut être fait en ligne de commande, et inversement. La console affiche d'ailleurs souvent la commande gcloud équivalente.

## La gcloud CLI

La **gcloud CLI** (anciennement *Cloud SDK*) regroupe plusieurs outils :

- `gcloud` : l'outil principal, organisé en groupes (`gcloud compute`, `gcloud run`, `gcloud iam`, `gcloud storage`…) ;
- `bq` : l'outil de BigQuery ;
- `gsutil` : l'ancien outil de Cloud Storage, remplacé par `gcloud storage` pour les nouveaux usages.

La structure d'une commande est toujours la même : `gcloud <groupe> <sous-groupe> <action> <ressource> --options`.

```bash
gcloud compute instances list --project=mon-projet-exemple
gcloud run services describe api-notes --region=europe-west1
gcloud help compute instances create     # documentation détaillée d'une commande
```

## Installer et s'authentifier

Après l'installation (paquet de votre système ou archive officielle), initialisez l'outil :

```bash
gcloud init                    # assistant : connexion, choix du projet et de la région par défaut
gcloud auth login              # connecte VOTRE compte utilisateur à gcloud
gcloud auth list               # comptes connus et compte actif
```

Il existe une deuxième authentification, distincte, pour les **programmes** et outils (bibliothèques clientes, Terraform) exécutés sur votre poste : les **identifiants par défaut de l'application** (*Application Default Credentials*, ADC).

```bash
gcloud auth application-default login   # identifiants utilisés par le code et Terraform
```

Retenez la différence : `gcloud auth login` sert à gcloud lui-même ; `gcloud auth application-default login` sert aux programmes. Le module 2 montre comment, en production, le code utilise plutôt l'identité d'un compte de service, sans aucun fichier de clé.

## Les configurations

gcloud mémorise des **propriétés** (compte, projet, région, zone par défaut) dans une **configuration**. Vous pouvez en avoir plusieurs et passer de l'une à l'autre, par exemple une par environnement :

```bash
gcloud config set project mon-projet-exemple
gcloud config set compute/region europe-west1
gcloud config set compute/zone europe-west1-b
gcloud config list
```

```text
[compute]
region = europe-west1
zone = europe-west1-b
[core]
account = amina@exemple.fr
disable_usage_reporting = True
project = mon-projet-exemple

Your active configuration is: [default]
```

*(Sortie illustrative : identifiants fictifs, le contenu exact dépend de votre installation.)*

```bash
gcloud config configurations create prod      # nouvelle configuration, devient active
gcloud config set project smk-notes-prod
gcloud config configurations activate default # revenir à la configuration précédente
```

> Avant toute commande qui modifie ou supprime, vérifiez le projet actif (`gcloud config get-value project`) ou passez `--project` explicitement. Se tromper de projet est une erreur classique et coûteuse.

## Activer les API

Chaque service doit être **activé** dans le projet avant usage. C'est une sécurité (un projet n'expose que ce dont il a besoin) et une source fréquente d'erreurs « API not enabled » chez les débutants.

```bash
gcloud services enable run.googleapis.com sqladmin.googleapis.com secretmanager.googleapis.com
gcloud services list --enabled
```

## Cloud Shell

**Cloud Shell** est un terminal accessible directement depuis la console (icône en haut à droite). Il s'exécute dans une petite machine temporaire gérée par Google :

- gcloud, `bq`, `kubectl`, Terraform, Git, Python, Node.js et un éditeur de code sont généralement préinstallés ;
- vous êtes déjà authentifié avec le compte de la console ;
- votre répertoire personnel est conservé entre les sessions, mais pas le reste du système ;
- la session se ferme après une période d'inactivité.

C'est l'outil idéal pour apprendre ou dépanner sans rien installer. Pour un travail quotidien, la gcloud CLI installée sur votre poste reste plus confortable.

## Formats de sortie et filtres

Par défaut, gcloud affiche des tableaux lisibles par un humain. Pour les scripts, demandez un format structuré et filtrez côté serveur :

```bash
# Tableau personnalisé, VM d'une seule zone
gcloud compute instances list \
  --filter="zone:europe-west1-b AND status=RUNNING" \
  --format="table(name, zone.basename(), status)"

# Une seule valeur, pratique dans un script
gcloud config get-value project

# JSON complet, à traiter avec un programme
gcloud projects list --format=json
```

Le JSON se traite facilement en Python. Voici un extrait (fictif) de `gcloud projects list --format=json`, analysé pour lister les projets de production et leurs étiquettes :

```python
import json

sortie = '''[
  {"projectId": "smk-notes-prod", "projectNumber": "123456789012",
   "lifecycleState": "ACTIVE", "labels": {"env": "prod", "equipe": "pedagogie"}},
  {"projectId": "smk-notes-dev", "projectNumber": "210987654321",
   "lifecycleState": "ACTIVE", "labels": {"env": "dev"}},
  {"projectId": "smk-ancien", "projectNumber": "111122223333",
   "lifecycleState": "DELETE_REQUESTED"}
]'''

projets = json.loads(sortie)
for p in projets:
    labels = p.get("labels", {})
    if p["lifecycleState"] == "ACTIVE" and labels.get("env") == "prod":
        print(p["projectId"], "équipe :", labels.get("equipe", "?"))
actifs = [p["projectId"] for p in projets if p["lifecycleState"] == "ACTIVE"]
print("Projets actifs :", len(actifs))
```

```text
smk-notes-prod équipe : pedagogie
Projets actifs : 2
```

Notez l'usage de `p.get("labels", {})` : un projet sans étiquette n'a pas de clé `labels` dans le JSON.

## À retenir

- Console, gcloud et Terraform utilisent les mêmes API.
- `gcloud auth login` authentifie gcloud ; `gcloud auth application-default login` authentifie les programmes (ADC).
- Les configurations gcloud mémorisent projet, région et zone ; vérifiez toujours le projet actif.
- Un service doit être activé (`gcloud services enable`) avant usage.
- Cloud Shell offre un terminal prêt à l'emploi ; `--format` et `--filter` rendent gcloud scriptable.

## Exercices

### Exercice 1 — Deux environnements

Écrivez les commandes qui créent une configuration gcloud `dev` pointant vers `smk-notes-dev` en région `europe-west1`, puis reviennent à la configuration `default`.

```solution-bash
gcloud config configurations create dev
gcloud config set project smk-notes-dev
gcloud config set compute/region europe-west1
gcloud config configurations activate default
# Vérification à tout moment :
gcloud config configurations list
```

### Exercice 2 — Diagnostiquer une erreur

Un collègue lance `gcloud run deploy …` dans un projet tout neuf et obtient une erreur indiquant que l'API Cloud Run n'est pas activée. Que doit-il faire ? Et si son script Python local échoue ensuite avec « could not find default credentials » ?

```solution-text
1. Activer l'API : gcloud services enable run.googleapis.com (il faut un rôle qui l'autorise,
   par exemple Administrateur Service Usage ou propriétaire du projet).
2. Le script Python utilise les identifiants par défaut de l'application (ADC), distincts de
   gcloud auth login. Sur un poste de développement : gcloud auth application-default login.
   En production, le code utilisera l'identité du compte de service attaché à la ressource.
```

### Exercice 3 — Traiter une sortie JSON

À partir de la variable `projets` de l'exemple ci-dessus, écrivez le code Python qui affiche les projets sans étiquette `env`.

```solution-python
projets = [
    {"projectId": "smk-notes-prod", "labels": {"env": "prod", "equipe": "pedagogie"}},
    {"projectId": "smk-notes-dev", "labels": {"env": "dev"}},
    {"projectId": "smk-ancien"},
]
sans_env = [p["projectId"] for p in projets if "env" not in p.get("labels", {})]
print(sans_env)
```

```text
['smk-ancien']
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Identités et accès (IAM)
# ---------------------------------------------------------------------------
M2_L1 = r"""
## La question à laquelle répond IAM

**IAM** (*Identity and Access Management*) répond à une question : **qui** peut faire **quoi** sur **quelle ressource** ?

- **Qui** : un **principal** (anciennement appelé *membre*) ;
- **Quoi** : un **rôle**, c'est-à-dire un ensemble de **permissions** ;
- **Quelle ressource** : l'organisation, un dossier, un projet ou une ressource précise (un bucket, un secret, un service Cloud Run…).

L'association « principal + rôle » sur une ressource s'appelle une **liaison** (*binding*). L'ensemble des liaisons d'une ressource forme sa **politique d'autorisation** (*allow policy*).

## Les principaux

| Type | Préfixe dans une politique | Exemple fictif |
|---|---|---|
| Compte Google d'une personne | `user:` | `user:amina@exemple.fr` |
| Groupe Google | `group:` | `group:devs-notes@exemple.fr` |
| Compte de service (identité d'un programme) | `serviceAccount:` | `serviceAccount:api-notes@mon-projet-exemple.iam.gserviceaccount.com` |
| Tout un domaine Workspace / Cloud Identity | `domain:` | `domain:exemple.fr` |
| Tout le monde, même anonyme | `allUsers` | — |
| Tout compte Google authentifié | `allAuthenticatedUsers` | — |

> `allUsers` et `allAuthenticatedUsers` rendent une ressource **publique**. « Authentifié » ne veut pas dire « de mon entreprise » : n'importe qui avec un compte Google gratuit en fait partie. Ne les utilisez que pour du contenu volontairement public.

**Accordez les rôles à des groupes plutôt qu'à des personnes.** Quand Lucas rejoint l'équipe, on l'ajoute au groupe ; quand il part, on l'en retire. Les politiques IAM ne changent pas et restent lisibles.

## Permissions et rôles

Une **permission** a la forme `service.ressource.verbe` : `storage.objects.get`, `run.services.create`, `compute.instances.start`. On n'accorde jamais une permission isolée : on accorde un **rôle** qui en contient un ensemble.

| Type de rôle | Exemples | Usage |
|---|---|---|
| **De base** (*basic*) | `roles/owner`, `roles/editor`, `roles/viewer` | très larges, à éviter en production |
| **Prédéfinis** | `roles/storage.objectViewer`, `roles/run.invoker`, `roles/cloudsql.client` | maintenus par Google, ciblés par service : le choix par défaut |
| **Personnalisés** | `projects/mon-projet-exemple/roles/lecteurNotes` | quand aucun rôle prédéfini ne convient |

Les rôles de base datent d'avant IAM. `roles/editor` permet de modifier presque toutes les ressources d'un projet : l'accorder à une application, c'est lui donner les clés de la maison. Préférez toujours un rôle prédéfini adapté.

```bash
# Quelles permissions contient un rôle ?
gcloud iam roles describe roles/storage.objectViewer

# Accorder un rôle prédéfini à un groupe sur le projet
gcloud projects add-iam-policy-binding mon-projet-exemple \
  --member="group:devs-notes@exemple.fr" \
  --role="roles/run.developer"
```

## Les rôles personnalisés

Un **rôle personnalisé** regroupe exactement les permissions voulues. Il se crée au niveau d'une organisation ou d'un projet :

```bash
gcloud iam roles create lecteurNotes \
  --project=mon-projet-exemple \
  --title="Lecteur des exports de notes" \
  --description="Lire et lister les objets, rien d'autre" \
  --permissions=storage.objects.get,storage.objects.list \
  --stage=GA
```

C'est vous qui devez ensuite le maintenir : quand un service ajoute des permissions utiles, un rôle prédéfini est mis à jour par Google, pas votre rôle personnalisé. N'en créez que si c'est nécessaire.

## Lire une politique d'autorisation

```bash
gcloud projects get-iam-policy mon-projet-exemple --format=json
```

Voici une politique fictive, au format JSON renvoyé par cette commande :

```json
{
  "bindings": [
    {
      "role": "roles/owner",
      "members": ["group:admins-cloud@exemple.fr"]
    },
    {
      "role": "roles/run.developer",
      "members": ["group:devs-notes@exemple.fr"]
    },
    {
      "role": "roles/editor",
      "members": ["serviceAccount:api-notes@mon-projet-exemple.iam.gserviceaccount.com"]
    },
    {
      "role": "roles/storage.objectViewer",
      "members": ["allUsers"]
    }
  ],
  "etag": "BwYExempleE=",
  "version": 1
}
```

L'`etag` protège contre les modifications concurrentes : si quelqu'un a changé la politique entre votre lecture et votre écriture, l'écriture est refusée. C'est pourquoi on préfère `add-iam-policy-binding` et `remove-iam-policy-binding` à la réécriture complète de la politique.

Cette politique contient deux problèmes. Un petit script peut les détecter automatiquement :

```python
politique = {
    "bindings": [
        {"role": "roles/owner", "members": ["group:admins-cloud@exemple.fr"]},
        {"role": "roles/run.developer", "members": ["group:devs-notes@exemple.fr"]},
        {"role": "roles/editor",
         "members": ["serviceAccount:api-notes@mon-projet-exemple.iam.gserviceaccount.com"]},
        {"role": "roles/storage.objectViewer", "members": ["allUsers"]},
    ],
    "version": 1,
}

ROLES_DE_BASE = {"roles/owner", "roles/editor", "roles/viewer"}
PUBLICS = {"allUsers", "allAuthenticatedUsers"}

for liaison in politique["bindings"]:
    role = liaison["role"]
    for membre in liaison["members"]:
        if membre in PUBLICS:
            print(f"PUBLIC   : {role} accordé à {membre}")
        elif role in ROLES_DE_BASE and membre.startswith("serviceAccount:"):
            print(f"TROP LARGE : {role} pour {membre.split('@')[0]}")
        elif role in ROLES_DE_BASE and membre.startswith("user:"):
            print(f"À REVOIR : {role} accordé à une personne ({membre})")
```

```text
TROP LARGE : roles/editor pour serviceAccount:api-notes
PUBLIC   : roles/storage.objectViewer accordé à allUsers
```

Le groupe d'administrateurs propriétaire n'est pas signalé : c'est un choix assumé, limité à un groupe restreint.

## L'héritage et la politique effective

La politique **effective** d'une ressource est l'union de sa propre politique et de celles de ses parents (projet, dossiers, organisation). Si `group:auditeurs@exemple.fr` a `roles/viewer` sur l'organisation, il peut lire tous les projets, même si leurs politiques ne le mentionnent pas.

Google Cloud propose aussi des **politiques de refus** (*deny policies*), évaluées avant les autorisations, pour interdire certaines permissions quoi qu'accordent les rôles. Elles servent de garde-fou à l'échelle d'une organisation ou d'un dossier.

## À retenir

- IAM : un **principal** reçoit un **rôle** (ensemble de permissions) sur une **ressource** ; les liaisons forment une politique.
- Principaux : utilisateurs, groupes, comptes de service, domaines ; `allUsers` rend public.
- Préférez les rôles **prédéfinis** ; évitez les rôles de base ; rôles personnalisés seulement si nécessaire.
- Accordez les rôles à des groupes, au niveau le plus bas possible.
- Les politiques s'héritent : la politique effective est l'union de toute la hiérarchie.

## Exercices

### Exercice 1 — Lire une liaison

Dans la politique ci-dessus, qui peut déployer des révisions Cloud Run ? Qui peut lire les objets des buckets du projet ? Pourquoi la liaison `roles/editor` est-elle dangereuse ?

```solution-text
- Les membres du groupe devs-notes@exemple.fr (roles/run.developer), ainsi que le groupe
  admins-cloud (roles/owner) et le compte de service api-notes (roles/editor, très large).
- Tout le monde : allUsers a roles/storage.objectViewer au niveau du PROJET, donc sur tous les
  buckets du projet, hérité. C'est une fuite de données potentielle.
- roles/editor permet au compte de service de modifier presque toutes les ressources : si
  l'application est compromise, l'attaquant hérite de ces droits. Il faut le remplacer par les
  rôles strictement nécessaires (par exemple roles/cloudsql.client).
```

### Exercice 2 — Corriger par commandes

Écrivez les commandes gcloud qui retirent l'accès public et le rôle Éditeur du compte de service.

```solution-bash
gcloud projects remove-iam-policy-binding mon-projet-exemple \
  --member="allUsers" --role="roles/storage.objectViewer"

gcloud projects remove-iam-policy-binding mon-projet-exemple \
  --member="serviceAccount:api-notes@mon-projet-exemple.iam.gserviceaccount.com" \
  --role="roles/editor"
# Puis accorder au compte de service uniquement les rôles prédéfinis dont il a besoin.
```

### Exercice 3 — Étendre le script

Ajoutez au script une vérification qui signale les rôles accordés directement à un utilisateur (`user:`) plutôt qu'à un groupe, quel que soit le rôle.

```solution-python
politique = {"bindings": [
    {"role": "roles/owner", "members": ["group:admins-cloud@exemple.fr"]},
    {"role": "roles/logging.viewer", "members": ["user:lucas@exemple.fr", "group:devs-notes@exemple.fr"]},
]}
for liaison in politique["bindings"]:
    for membre in liaison["members"]:
        if membre.startswith("user:"):
            print(f"Préférez un groupe : {liaison['role']} accordé à {membre}")
```

```text
Préférez un groupe : roles/logging.viewer accordé à user:lucas@exemple.fr
```

Sur la politique de la leçon, rien ne s'afficherait : tous les humains y passent par des groupes.
"""

M2_L2 = r"""
## L'identité des programmes

Une application qui lit un bucket ou se connecte à Cloud SQL doit, elle aussi, s'authentifier. Elle ne doit pas utiliser le compte d'une personne : quand cette personne part, l'application tombe, et ses droits sont bien trop larges. On utilise un **compte de service** (*service account*) : une identité destinée à un programme, sans mot de passe ni connexion interactive.

Un compte de service est à la fois :

- un **principal**, à qui l'on accorde des rôles (« l'API peut lire ce secret ») ;
- une **ressource**, sur laquelle on accorde des rôles (« Lucas peut utiliser ce compte de service »).

Son adresse a la forme `NOM@ID_PROJET.iam.gserviceaccount.com` :

```bash
gcloud iam service-accounts create api-notes \
  --project=mon-projet-exemple \
  --display-name="API notes (Cloud Run)" \
  --description="Identité de l'API notes en production"
```

Le compte créé est `api-notes@mon-projet-exemple.iam.gserviceaccount.com`.

## Un compte de service par application

Règle d'or : **un compte de service dédié par application** (et par environnement), avec uniquement les rôles dont elle a besoin.

| À éviter | À faire |
|---|---|
| un compte « app » partagé par toutes les applications | `api-notes`, `job-exports`, `site-web` : un compte chacun |
| le compte de service par défaut de Compute Engine | un compte dédié, attaché explicitement |
| `roles/editor` sur le projet | `roles/cloudsql.client` sur le projet, `roles/secretmanager.secretAccessor` sur **un** secret |

Certains services créent des **comptes de service par défaut**, comme celui de Compute Engine (`NUMERO_PROJET-compute@developer.gserviceaccount.com`). Historiquement, il recevait automatiquement le rôle Éditeur sur le projet ; selon l'ancienneté de votre organisation et ses politiques, ce n'est plus forcément le cas. Dans tous les cas, ne vous reposez pas dessus en production : créez un compte dédié.

## Attacher un compte de service à une ressource

La bonne façon de donner une identité à un programme hébergé sur Google Cloud est d'**attacher** le compte de service à la ressource qui l'exécute :

```bash
# Une VM qui s'exécute avec l'identité api-notes
gcloud compute instances create vm-notes \
  --zone=europe-west1-b \
  --service-account=api-notes@mon-projet-exemple.iam.gserviceaccount.com \
  --scopes=cloud-platform

# Un service Cloud Run qui s'exécute avec cette identité
gcloud run deploy api-notes \
  --image=europe-west1-docker.pkg.dev/mon-projet-exemple/smk/api-notes:1.0 \
  --region=europe-west1 \
  --service-account=api-notes@mon-projet-exemple.iam.gserviceaccount.com
```

Le code obtient alors des jetons temporaires automatiquement, grâce aux **ADC** vus au module 1 : les bibliothèques clientes interrogent le **serveur de métadonnées** de la ressource, qui fournit des jetons de courte durée, renouvelés sans intervention. Aucun secret n'est stocké dans l'application.

Pour attacher un compte de service, il faut avoir sur ce compte le rôle **Utilisateur du compte de service** (`roles/iam.serviceAccountUser`). C'est une protection : sans elle, n'importe quel développeur pourrait lancer une VM avec un compte de service très privilégié et récupérer ses droits.

> Sur Compute Engine, les **niveaux d'accès** (*scopes*) sont un ancien mécanisme. La recommandation actuelle est le niveau `cloud-platform` et un contrôle fin par les rôles IAM du compte de service.

## Pourquoi éviter les clés de compte de service

Il est possible de télécharger une **clé** (un fichier JSON contenant une clé privée) pour s'authentifier en tant que compte de service depuis n'importe où. C'est la pratique la plus risquée d'IAM :

- la clé est un secret à longue durée de vie : elle reste valable jusqu'à sa suppression ;
- elle finit souvent dans un dépôt Git, un poste de travail, une image Docker, un ticket ou un e-mail ;
- quiconque la possède agit avec tous les droits du compte, depuis n'importe où dans le monde.

Les alternatives couvrent presque tous les cas :

| Situation | Alternative sans clé |
|---|---|
| Code exécuté sur Google Cloud (VM, Cloud Run, GKE…) | compte de service **attaché** à la ressource |
| Développeur sur son poste | ses propres ADC (`gcloud auth application-default login`), éventuellement avec **usurpation d'identité** |
| CI/CD externe (GitHub Actions, GitLab…), autre cloud, serveur sur site | **fédération d'identité de charge de travail** (*Workload Identity Federation*) |
| Pods GKE | fédération d'identité de charge de travail pour GKE |

Beaucoup d'organisations appliquent la politique d'organisation qui **interdit la création de clés** (contrainte `iam.disableServiceAccountKeyCreation`) ; les organisations récentes l'ont souvent activée par défaut. Si une clé est vraiment indispensable, stockez-la dans un gestionnaire de secrets, faites-la tourner régulièrement et surveillez son utilisation.

## L'usurpation d'identité (impersonation)

L'**usurpation d'identité de compte de service** permet à une personne autorisée d'agir temporairement **en tant que** compte de service, avec des jetons de courte durée, sans clé. Il faut le rôle **Créateur de jetons du compte de service** (`roles/iam.serviceAccountTokenCreator`) sur ce compte.

```bash
# Autoriser le groupe des administrateurs Terraform à usurper le compte "terraform"
gcloud iam service-accounts add-iam-policy-binding \
  terraform@mon-projet-exemple.iam.gserviceaccount.com \
  --member="group:admins-cloud@exemple.fr" \
  --role="roles/iam.serviceAccountTokenCreator"

# Exécuter une commande ponctuelle en tant que ce compte
gcloud storage ls --impersonate-service-account=terraform@mon-projet-exemple.iam.gserviceaccount.com
```

Avantages : les personnes n'ont pas elles-mêmes les droits élevés, chaque usurpation est tracée dans les journaux d'audit, et il n'y a aucun fichier à protéger. C'est aussi un excellent moyen de **tester** les droits d'un compte de service avant de déployer.

## La fédération d'identité de charge de travail

La **fédération d'identité de charge de travail** permet à une charge de travail hors de Google Cloud (un pipeline GitHub Actions, une application sur AWS ou Azure, un serveur interne compatible OIDC ou SAML) d'échanger le jeton émis par **sa propre** plateforme contre un jeton Google Cloud de courte durée. Vous configurez un **pool** d'identités, un **fournisseur** (l'émetteur de confiance) et des conditions (« seulement le dépôt `smk/notes`, branche `main` »). Plus aucune clé ne circule dans les secrets de la CI.

Les détails de configuration dépendent de la plateforme externe et évoluent : suivez le guide officiel correspondant au moment de la mise en place.

## À retenir

- Un compte de service est l'identité d'un programme ; c'est à la fois un principal et une ressource.
- Un compte dédié par application, avec les seuls rôles nécessaires ; n'utilisez pas les comptes par défaut en production.
- Attachez le compte à la ressource : les ADC obtiennent des jetons temporaires via le serveur de métadonnées.
- `roles/iam.serviceAccountUser` permet d'attacher un compte ; `roles/iam.serviceAccountTokenCreator` permet de l'usurper.
- Évitez les clés : compte attaché, usurpation d'identité ou fédération d'identité de charge de travail.

## Exercices

### Exercice 1 — Choisir la bonne méthode

Pour chaque cas, indiquez comment l'application doit s'authentifier : (a) un job Cloud Run qui exporte des données vers Cloud Storage ; (b) un pipeline GitHub Actions qui déploie sur Cloud Run ; (c) une développeuse qui teste en local un script lisant un secret ; (d) un serveur Linux dans les locaux de l'entreprise, sans fournisseur d'identité compatible.

```solution-text
(a) Compte de service dédié attaché au job Cloud Run ; jetons obtenus automatiquement.
(b) Fédération d'identité de charge de travail avec GitHub comme fournisseur OIDC, limitée au dépôt
    et à la branche voulus ; le pipeline usurpe un compte de service de déploiement.
(c) Ses propres ADC (gcloud auth application-default login), éventuellement en usurpant le compte
    de service de l'application pour tester exactement ses droits.
(d) Cas où une clé peut être envisagée en dernier recours : stockée de façon sûre, rotation
    régulière, surveillance. Mieux vaut d'abord étudier la fédération (via un fournisseur OIDC
    interne) ou déplacer la charge de travail.
```

### Exercice 2 — Les bons rôles au bon endroit

Le compte `api-notes` doit lire **un seul** secret (`db-password`) et se connecter à Cloud SQL. Lucas doit pouvoir déployer le service Cloud Run avec ce compte. Écrivez les liaisons nécessaires (rôle, membre, ressource).

```solution-text
1. roles/secretmanager.secretAccessor — serviceAccount:api-notes@… — sur le SECRET db-password
   (pas sur le projet : il ne doit pas lire les autres secrets).
2. roles/cloudsql.client — serviceAccount:api-notes@… — sur le projet (portée de ce rôle).
3. roles/run.developer — user:lucas@exemple.fr (idéalement via un groupe) — sur le projet.
4. roles/iam.serviceAccountUser — lucas (ou son groupe) — sur le COMPTE DE SERVICE api-notes,
   pour pouvoir l'attacher au service lors du déploiement.
```

### Exercice 3 — Réagir à une fuite

Un fichier `cle-api-notes.json` (clé de compte de service) a été publié par erreur sur un dépôt Git public. Décrivez les actions, dans l'ordre.

```solution-text
1. Désactiver puis supprimer immédiatement la clé (gcloud iam service-accounts keys disable /
   delete … --iam-account=api-notes@…) : retirer le fichier du dépôt ne suffit pas, il reste
   dans l'historique et a pu être copié.
2. Examiner les journaux d'audit pour repérer les actions faites avec cette clé.
3. Révoquer ou réparer ce qui a pu être modifié ; faire tourner les secrets auxquels le compte
   avait accès.
4. Supprimer le besoin de clé (compte attaché, fédération) et appliquer la contrainte
   iam.disableServiceAccountKeyCreation pour éviter que cela se reproduise.
```
"""

M2_L3 = r"""
## Le principe du moindre privilège

Le **moindre privilège** consiste à n'accorder à chaque principal que les permissions strictement nécessaires, sur le périmètre le plus petit possible, pour la durée nécessaire. Trois questions à se poser pour chaque liaison :

1. **Quel rôle ?** Le plus restreint qui couvre le besoin : `roles/storage.objectViewer` plutôt que `roles/storage.admin`.
2. **Quelle portée ?** La ressource précise plutôt que le projet, le projet plutôt que le dossier.
3. **Pour combien de temps ?** Un accès temporaire peut être borné par une condition.

Google Cloud aide à appliquer ce principe :

- le **recommandeur de rôles** (*IAM Recommender*) analyse les permissions réellement utilisées et propose de remplacer un rôle trop large par un rôle plus restreint ;
- l'**outil de dépannage des politiques** (*Policy Troubleshooter*) explique pourquoi un principal a, ou n'a pas, une permission ;
- les **politiques d'organisation** posent des limites globales.

## Les conditions IAM

Une **condition** restreint une liaison selon des attributs : date, nom ou type de ressource, etc. Elle s'écrit en **CEL** (*Common Expression Language*). Exemple : un prestataire peut lire les objets du dossier `exports/` du bucket, jusqu'au 31 janvier 2027 seulement.

```json
{
  "bindings": [
    {
      "role": "roles/storage.objectViewer",
      "members": ["user:prestataire@exemple.fr"],
      "condition": {
        "title": "exports-jusqu-a-fin-janvier",
        "description": "Accès temporaire aux exports",
        "expression": "request.time < timestamp('2027-02-01T00:00:00Z') && resource.name.startsWith('projects/_/buckets/smk-notes-exports/objects/exports/')"
      }
    }
  ],
  "version": 3
}
```

Une politique contenant des conditions doit utiliser la **version 3** du format. Tous les services et tous les rôles ne prennent pas en charge toutes les conditions : vérifiez la documentation du service concerné.

## Secret Manager : ranger les secrets

Un mot de passe de base de données, une clé d'API tierce ou un jeton ne doivent jamais se trouver dans le code, dans une image de conteneur ni dans une variable d'environnement écrite en clair dans un fichier versionné. **Secret Manager** les stocke de façon centralisée :

- un **secret** est un conteneur nommé (`db-password`) ;
- il contient des **versions** numérotées (1, 2, 3…), immuables ; l'alias `latest` désigne la plus récente ;
- chaque accès est contrôlé par IAM et peut être tracé dans les journaux d'audit ;
- les versions peuvent être désactivées puis détruites, ce qui facilite la **rotation**.

```bash
# Créer le secret (réplication gérée par Google)
gcloud secrets create db-password --replication-policy=automatic

# Ajouter une version depuis l'entrée standard, sans écrire le secret dans un fichier
# ni dans l'historique du shell (read -s ne l'affiche pas)
read -s -p "Mot de passe : " MDP && printf '%s' "$MDP" | \
  gcloud secrets versions add db-password --data-file=- && unset MDP

# Autoriser UNIQUEMENT le compte de service de l'API à lire CE secret
gcloud secrets add-iam-policy-binding db-password \
  --member="serviceAccount:api-notes@mon-projet-exemple.iam.gserviceaccount.com" \
  --role="roles/secretmanager.secretAccessor"
```

Le rôle `roles/secretmanager.secretAccessor` accordé sur le secret, et non sur le projet, respecte le moindre privilège. Cloud Run sait injecter un secret dans une variable d'environnement ou le monter comme fichier (module 5).

> `gcloud secrets versions access latest --secret=db-password` affiche le secret en clair dans le terminal : ne le faites pas sur un écran partagé, et jamais dans un journal de CI.

## Le chiffrement

Google Cloud **chiffre par défaut toutes les données au repos**, sans action de votre part, avec des clés gérées par Google. Les données en transit entre vos clients et les services Google passent par TLS. Plusieurs niveaux de contrôle existent :

| Option | Qui gère la clé | Quand l'envisager |
|---|---|---|
| Clés gérées par Google (par défaut) | Google | la plupart des cas |
| **CMEK** (*Customer-Managed Encryption Keys*) | vous, dans **Cloud KMS** | exigence de contrôle : rotation, désactivation, journalisation de l'usage de la clé |
| Clés fournies par le client (CSEK), gestionnaires de clés externes | vous, hors de Google Cloud | exigences réglementaires fortes, pour certains services seulement |

Avec CMEK, désactiver ou détruire la clé rend les données illisibles : c'est un pouvoir réel, mais aussi un risque de perte définitive en cas d'erreur. Le compte de service du service concerné (Cloud Storage, Cloud SQL…) doit avoir le droit d'utiliser la clé (`roles/cloudkms.cryptoKeyEncrypterDecrypter`).

## Les journaux d'audit

**Cloud Audit Logs** enregistre « qui a fait quoi, où et quand » sur vos ressources. Il existe quatre familles de journaux :

| Type | Contenu | Activé ? |
|---|---|---|
| **Activité d'administration** (*Admin Activity*) | modifications de configuration ou de métadonnées : création d'une VM, changement de politique IAM | toujours, ne peut pas être désactivé |
| **Accès aux données** (*Data Access*) | lecture de configuration ou de données utilisateur : lecture d'un objet, d'un secret | désactivé par défaut pour la plupart des services (sauf BigQuery) ; à activer selon vos besoins, car volumineux |
| **Événements système** | actions de Google sur vos ressources (migration à chaud d'une VM…) | toujours |
| **Refus de politique** (*Policy Denied*) | accès refusés à cause d'une politique de sécurité | généré par défaut, peut être exclu |

```bash
# Qui a modifié des politiques IAM récemment ? (filtre du langage de requête de Cloud Logging)
gcloud logging read \
  'logName:"cloudaudit.googleapis.com%2Factivity" AND protoPayload.methodName="SetIamPolicy"' \
  --project=mon-projet-exemple --freshness=7d --limit=10 \
  --format="table(timestamp, protoPayload.authenticationInfo.principalEmail, protoPayload.resourceName)"
```

Les journaux d'audit sont conservés dans des buckets de journaux dont la durée de conservation est fixée par Google ou configurable selon le bucket (consultez la documentation de Cloud Logging pour les valeurs actuelles). Pour une conservation longue ou une analyse centralisée, on les **exporte** vers Cloud Storage ou BigQuery à l'aide d'un récepteur (*sink*, module 5), idéalement dans un projet de sécurité séparé.

## Les politiques d'organisation utiles

Quelques contraintes de politique d'organisation très répandues :

| Contrainte | Effet |
|---|---|
| `iam.disableServiceAccountKeyCreation` | interdit la création de clés de compte de service |
| `storage.publicAccessPrevention` | empêche de rendre publics les buckets |
| `storage.uniformBucketLevelAccess` | impose l'accès uniforme aux buckets (module 4) |
| `compute.vmExternalIpAccess` | limite les VM autorisées à avoir une IP externe |
| `gcp.resourceLocations` | limite les régions où l'on peut créer des ressources |
| `iam.allowedPolicyMemberDomains` | limite les domaines dont les identités peuvent recevoir des rôles (bloque notamment `allUsers`) |

Leur nom et leur comportement exact peuvent évoluer (Google propose aussi des contraintes « gérées » plus récentes) : vérifiez la liste dans la console de votre organisation.

## À retenir

- Moindre privilège : le rôle le plus restreint, sur la portée la plus petite, pour la durée nécessaire.
- Les conditions IAM (CEL, version 3 de la politique) limitent une liaison dans le temps ou à certaines ressources.
- Secret Manager stocke les secrets en versions ; accordez `secretAccessor` sur le secret, pas sur le projet.
- Tout est chiffré au repos par défaut ; CMEK via Cloud KMS donne le contrôle des clés.
- Les journaux d'activité d'administration sont toujours actifs ; les journaux d'accès aux données sont à activer selon le besoin.

## Exercices

### Exercice 1 — Réduire un accès

Un script de reporting a `roles/storage.admin` sur le projet alors qu'il ne fait que lire les objets du bucket `smk-notes-exports`. Proposez une liaison conforme au moindre privilège.

```solution-bash
# Retirer le rôle trop large au niveau projet
gcloud projects remove-iam-policy-binding mon-projet-exemple \
  --member="serviceAccount:reporting@mon-projet-exemple.iam.gserviceaccount.com" \
  --role="roles/storage.admin"

# Accorder la lecture des objets sur CE bucket seulement
gcloud storage buckets add-iam-policy-binding gs://smk-notes-exports \
  --member="serviceAccount:reporting@mon-projet-exemple.iam.gserviceaccount.com" \
  --role="roles/storage.objectViewer"
```

### Exercice 2 — Écrire une condition

Écrivez l'expression CEL d'une condition qui n'autorise un accès que jusqu'au 1er mars 2027 à 00:00 UTC. Quelle version de politique faut-il utiliser ?

```solution-text
Expression : request.time < timestamp('2027-03-01T00:00:00Z')
La politique doit être en version 3, obligatoire dès qu'une liaison contient une condition.
Avec gcloud, on passe la condition par --condition="expression=...,title=..." lors de l'ajout
de la liaison.
```

### Exercice 3 — Enquête

Un bucket a été rendu public hier. Quels journaux consulter pour savoir qui l'a fait, et pourquoi les trouverez-vous même si personne n'a rien configuré ?

```solution-text
Le changement de la politique IAM du bucket (ajout de allUsers) est une modification de
configuration : il figure dans les journaux d'audit d'ACTIVITÉ D'ADMINISTRATION (méthode
SetIamPolicy), toujours activés et impossibles à désactiver. On y lit le principal
(principalEmail), l'heure et la ressource. Pour éviter la récidive : appliquer la prévention de
l'accès public au bucket et la contrainte d'organisation storage.publicAccessPrevention.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Sur Compute Engine, qui est responsable d'appliquer les correctifs du système d'exploitation de la VM ?", None,
     ["Google, toujours", "Le fournisseur de l'image", "Personne : les VM se mettent à jour seules", "Le client"], [3],
     "Compute Engine est un service IaaS : le client administre le système d'exploitation et ses mises à jour. Google gère le matériel et la virtualisation."),
    ("single", "Quelle ressource a une portée zonale ?", None,
     ["Un réseau VPC", "Un sous-réseau", "Une machine virtuelle Compute Engine", "Un bucket multirégional"], [2],
     "Une VM vit dans une zone précise et devient indisponible si cette zone tombe. Le VPC est global, le sous-réseau régional, le bucket multirégional."),
    ("multiple", "Quels critères sont pertinents pour choisir une région ?", None,
     ["Les contraintes de conformité sur la localisation des données",
      "La proximité avec les utilisateurs (latence)",
      "La disponibilité des services nécessaires",
      "L'ordre alphabétique du nom de la région"], [0, 1, 2],
     "Conformité, latence, disponibilité des services et coût guident le choix. Le nom d'une région n'a évidemment aucune importance."),
    ("single", "Quelle affirmation sur l'ID d'un projet est exacte ?", None,
     ["Il est unique au monde et définitif", "Il peut être modifié à tout moment",
      "Il est attribué au hasard par Google", "Il est identique au numéro du projet"], [0],
     "L'ID du projet est choisi à la création, doit être unique parmi tous les projets Google Cloud et ne peut plus changer. Le nom d'affichage, lui, est modifiable ; le numéro est attribué par Google."),
    ("true_false", "Lorsqu'un budget atteint 100 %, Google Cloud arrête automatiquement les ressources du projet.", None,
     ["Vrai", "Faux"], [1],
     "Un budget déclenche des alertes (e-mail, Pub/Sub) mais n'arrête rien. Pour plafonner, il faut automatiser une action, par exemple désactiver la facturation du projet."),
    ("single", "Un groupe reçoit le rôle Lecteur sur un dossier. Que se passe-t-il pour les projets de ce dossier ?", None,
     ["Rien : il faut accorder le rôle projet par projet", "Le rôle n'est valable que pour les nouveaux projets",
      "Le groupe devient propriétaire des projets", "Le groupe peut lire tous les projets du dossier, par héritage"], [3],
     "Les politiques IAM s'héritent de haut en bas dans la hiérarchie : un rôle accordé sur un dossier s'applique à tous les projets et ressources qu'il contient, existants ou futurs."),
    ("single", "À quoi servent principalement les étiquettes (labels) ?", None,
     ["À chiffrer les ressources", "À accorder des droits IAM",
      "À ventiler les coûts et filtrer les ressources", "À choisir la région d'une ressource"], [2],
     "Les labels sont des paires clé-valeur qui permettent de regrouper la facturation par équipe, application ou environnement et de filtrer les ressources."),
    ("single", "Quelle commande authentifie les programmes et Terraform exécutés sur votre poste ?", None,
     ["gcloud auth login", "gcloud init", "gcloud auth application-default login", "gcloud config set account"], [2],
     "gcloud auth application-default login crée les identifiants par défaut de l'application (ADC), utilisés par les bibliothèques clientes et Terraform. gcloud auth login authentifie l'outil gcloud lui-même."),
    ("multiple", "Quelles affirmations sur Cloud Shell sont exactes ?", None,
     ["Il est accessible depuis la console, sans rien installer",
      "Vous y êtes déjà authentifié avec votre compte de la console",
      "Tout le système de fichiers est conservé indéfiniment",
      "gcloud y est préinstallé"], [0, 1, 3],
     "Cloud Shell est un terminal dans le navigateur, déjà authentifié, avec gcloud et d'autres outils. Seul le répertoire personnel est conservé entre les sessions, pas le reste du système."),
    ("single", "Un projet tout neuf renvoie une erreur indiquant que l'API Cloud Run n'est pas activée. Que faire ?", None,
     ["Réinstaller gcloud", "Changer de région", "Lancer gcloud services enable run.googleapis.com", "Créer un nouveau compte de facturation"], [2],
     "Chaque service doit être activé dans le projet avant usage. gcloud services enable active l'API demandée (il faut un rôle qui l'autorise)."),
]

QUIZ_M2 = [
    ("single", "Dans IAM, qu'est-ce qu'un rôle ?", None,
     ["Un utilisateur particulier", "Un mot de passe", "Un projet", "Un ensemble de permissions"], [3],
     "Un rôle regroupe des permissions (par exemple storage.objects.get). On accorde un rôle à un principal sur une ressource : c'est une liaison."),
    ("single", "Pourquoi éviter d'accorder roles/editor au compte de service d'une application ?", None,
     ["Il est trop large : une compromission donnerait presque tous les droits sur le projet", "Il ne permet pas de lire les données",
      "Il est payant", "Il expire au bout d'une heure"], [0],
     "roles/editor permet de modifier presque toutes les ressources du projet. Le moindre privilège impose des rôles prédéfinis ciblés, comme roles/cloudsql.client."),
    ("multiple", "Quels principaux rendent une ressource accessible au-delà de votre entreprise ?", None,
     ["allUsers", "allAuthenticatedUsers", "group:devs-notes@exemple.fr", "domain:exemple.fr"], [0, 1],
     "allUsers inclut les anonymes ; allAuthenticatedUsers inclut tout détenteur d'un compte Google, même gratuit. Un groupe ou le domaine de l'entreprise restent internes."),
    ("single", "Quelle méthode d'authentification privilégier pour une application exécutée sur Cloud Run ?", None,
     ["Une clé JSON de compte de service copiée dans l'image", "Le compte Google du développeur",
      "Un compte de service dédié attaché au service", "Un mot de passe dans une variable d'environnement"], [2],
     "Attacher un compte de service dédié permet au code d'obtenir des jetons temporaires via les ADC et le serveur de métadonnées, sans aucun secret à stocker."),
    ("single", "Quel rôle faut-il sur un compte de service pour pouvoir l'attacher à une VM ou un service Cloud Run ?", None,
     ["roles/iam.serviceAccountUser", "roles/viewer", "roles/iam.serviceAccountKeyAdmin", "roles/run.invoker"], [0],
     "roles/iam.serviceAccountUser autorise à exécuter des ressources avec l'identité du compte. Cette exigence empêche un développeur de s'approprier les droits d'un compte privilégié."),
    ("true_false", "Une clé de compte de service téléchargée expire automatiquement au bout de quelques minutes.", None,
     ["Vrai", "Faux"], [1],
     "Une clé de compte de service reste valable jusqu'à sa désactivation ou sa suppression, sauf politique qui impose une expiration. C'est ce qui la rend dangereuse, contrairement aux jetons de courte durée."),
    ("single", "Un pipeline GitHub Actions doit déployer sur Google Cloud sans clé. Quelle solution utiliser ?", None,
     ["La fédération d'identité de charge de travail", "Un compte utilisateur partagé",
      "Le compte de service par défaut de Compute Engine", "Une clé stockée dans le dépôt"], [0],
     "La fédération d'identité de charge de travail échange le jeton OIDC émis par GitHub contre un jeton Google Cloud de courte durée, avec des conditions sur le dépôt et la branche."),
    ("single", "Une politique IAM contient une liaison avec une condition. Quelle version du format doit-elle utiliser ?", None,
     ["1", "2", "3", "Peu importe"], [2],
     "Les conditions IAM exigent la version 3 du format de politique ; sinon la condition n'est pas prise en compte correctement."),
    ("multiple", "Quelles affirmations sur Secret Manager sont exactes ?", None,
     ["Un secret contient des versions immuables", "L'alias latest désigne la version la plus récente",
      "Il vaut mieux accorder secretAccessor sur le secret que sur tout le projet",
      "Les secrets doivent aussi être copiés dans le code par sécurité"], [0, 1, 2],
     "Les versions sont immuables et latest pointe la plus récente. Accorder l'accès sur un secret précis respecte le moindre privilège. Copier un secret dans le code annulerait tout l'intérêt du service."),
    ("single", "Quels journaux d'audit sont toujours actifs et ne peuvent pas être désactivés ?", None,
     ["Les journaux d'accès aux données", "Aucun",
      "Les journaux d'application", "Les journaux d'activité d'administration"], [3],
     "Les journaux d'activité d'administration (modifications de configuration, de politiques IAM…) sont toujours enregistrés. Les journaux d'accès aux données sont désactivés par défaut pour la plupart des services."),
]

MODULES = [
    {
        "position": 1,
        "title": "Découvrir Google Cloud",
        "description": "Modèle du cloud, responsabilité partagée, régions et zones, projets, facturation et outils.",
        "status": "published",
        "lessons": [
            ("modele-cloud-regions", "Le cloud, la responsabilité partagée, les régions et les zones",
             "Modèles de service, qui sécurise quoi, portée des ressources et choix d'une région.", M1_L1, 35),
            ("hierarchie-facturation", "Hiérarchie des ressources, facturation et budgets",
             "Organisation, dossiers, projets, étiquettes, comptes de facturation et alertes de budget.", M1_L2, 40),
            ("gcloud-cloud-shell", "La gcloud CLI et Cloud Shell",
             "Authentification, configurations, activation des API, formats de sortie et filtres.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Découvrir Google Cloud", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Identités, accès et sécurité",
        "description": "IAM, comptes de service sans clé, moindre privilège, secrets, chiffrement et journaux d'audit.",
        "status": "published",
        "lessons": [
            ("iam-principaux-roles", "IAM : principaux, rôles et politiques",
             "Qui peut faire quoi : rôles de base, prédéfinis et personnalisés, héritage.", M2_L1, 40),
            ("comptes-de-service", "Les comptes de service",
             "Identité des programmes, attachement, usurpation d'identité et alternatives aux clés.", M2_L2, 40),
            ("moindre-privilege-secrets-audit", "Moindre privilège, secrets, chiffrement et audit",
             "Conditions IAM, Secret Manager, Cloud KMS, journaux d'audit et politiques d'organisation.", M2_L3, 40),
        ],
        "quiz": ("Quiz — Identités, accès et sécurité", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Calcul et réseau",
        "description": "Compute Engine, réseau VPC, pare-feu, Cloud NAT, équilibrage de charge et haute disponibilité.",
        "status": "published",
        "lessons": [
            ("compute-engine", "Compute Engine : machines virtuelles",
             "Familles de machines, images, disques, instantanés, scripts de démarrage et accès SSH.", _m35.M3_L1, 40),
            ("reseau-vpc", "Le réseau VPC",
             "Sous-réseaux régionaux, routes, règles de pare-feu, accès privé et Cloud NAT.", _m35.M3_L2, 45),
            ("equilibrage-haute-disponibilite", "Équilibrage de charge et haute disponibilité",
             "Groupes d'instances gérés, vérifications d'état, équilibreurs et conception multizone.", _m35.M3_L3, 40),
        ],
        "quiz": ("Quiz — Calcul et réseau", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Stockage et données",
        "description": "Cloud Storage, Cloud SQL, Firestore et un aperçu de BigQuery pour l'analyse.",
        "status": "published",
        "lessons": [
            ("cloud-storage", "Cloud Storage",
             "Buckets, classes de stockage, cycle de vie, accès uniforme, URL signées et accès public.", _m35.M4_L1, 45),
            ("cloud-sql-firestore", "Bases managées : Cloud SQL et Firestore",
             "Choisir une base, haute disponibilité, sauvegardes et connexion sécurisée.", _m35.M4_L2, 40),
            ("bigquery-apercu", "Aperçu de BigQuery",
             "Entrepôt de données serverless, partitionnement, coûts des requêtes et bonnes pratiques.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Stockage et données", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Applications, exploitation et mini-projet",
        "description": "Cloud Run, fonctions, conteneurs, observabilité, Terraform et déploiement complet d'une API.",
        "status": "published",
        "lessons": [
            ("cloud-run-conteneurs", "Cloud Run, fonctions et conteneurs",
             "Services et jobs Cloud Run, Cloud Run functions, Artifact Registry et aperçu de GKE.", _m35.M5_L1, 45),
            ("observabilite-terraform", "Observabilité et infrastructure as code",
             "Cloud Logging, Cloud Monitoring, alertes, puis Terraform avec le fournisseur Google.", _m35.M5_L2, 45),
            ("mini-projet-api-cloud-run", "Mini-projet : une API sur Cloud Run avec Cloud SQL",
             "Terraform, compte de service dédié, Secret Manager, déploiement et checklist sécurité/coûts.", _m35.M5_L3, 50),
        ],
        "quiz": ("Quiz — Applications, exploitation et mini-projet", _m35.QUIZ_M5),
    },
]
