"""Contenu de la formation « AWS » (SMK Academy).

Source de vérité du contenu pédagogique. `scripts/build_seed.py --content aws`
le transforme en migration SQL idempotente (ou en JSON avec --json).

Fil rouge : l'application web fictive « SMK Notes » (prise de notes pour une équipe), que l'on
déploie pas à pas sur AWS : réseau (VPC), calcul (EC2, équilibreur de charge, Auto Scaling),
base de données (RDS), stockage (S3), puis automatisation avec CloudFormation.

AVERTISSEMENT DE RÉDACTION : aucune commande n'a été exécutée contre AWS (pas de compte, pas de
réseau). Les sorties de l'AWS CLI sont des exemples illustratifs (compte fictif 123456789012,
identifiants inventés) et sont signalées comme telles dans le texte. Les politiques IAM (JSON) et
les modèles CloudFormation (YAML) ont été validés syntaxiquement et par des contrôles de cohérence
écrits pour l'occasion. Les blocs Python suivis d'un bloc ```text ont été exécutés localement.
Aucun prix n'est cité ; les noms de types d'instances sont donnés comme exemples.

Markdown : ```bash pour les commandes, ```json et ```yaml pour les documents, ```text pour les
sorties, ```solution-<langage> pour les corrections (affichées repliées).
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("aws_m3_m5", _Path(__file__).with_name("aws_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "aws",
    "title": "AWS",
    "subtitle": "Les services essentiels d'Amazon Web Services.",
    "description": (
        "Découvrez Amazon Web Services à partir des concepts durables du cloud : modèle de responsabilité "
        "partagée, régions et zones de disponibilité, sécurité du compte et maîtrise des coûts. Vous "
        "apprendrez à gérer les identités et les accès avec IAM, à utiliser l'AWS CLI, puis à assembler "
        "réseau (VPC), calcul (EC2, Auto Scaling), stockage (S3), bases managées, serverless et conteneurs. "
        "La formation se termine par l'observabilité, le chiffrement, l'infrastructure as code avec "
        "CloudFormation et un mini-projet d'application à trois niveaux ; chaque leçon propose des "
        "exercices corrigés et chaque module un quiz noté sur 20."
    ),
    "category": "Cloud et DevOps",
    "category_slug": "cloud-devops",
    "topic": "AWS",
    "cover_label": "AWS",
    "level": "intermediaire",
    "duration_minutes": 600,
    "objectives": [
        "Comprendre le modèle cloud",
        "Utiliser calcul, stockage et réseau",
        "Sécuriser un compte",
    ],
    "prerequisites": [
        "Notions de réseau conseillées",
    ],
    "status": "published",
    "is_premium": False,
    "position": 44,
}

# ---------------------------------------------------------------------------
# Module 1 — Fondamentaux du cloud AWS
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce que le cloud ?

Avant le cloud, une entreprise qui voulait mettre en ligne une application achetait des serveurs, les installait dans une salle machine ou chez un hébergeur, puis les gérait pendant des années. Il fallait prévoir la capacité longtemps à l'avance : trop de serveurs coûtent cher, pas assez font tomber l'application au premier pic de trafic.

Le **cloud computing** (« informatique en nuage ») consiste à louer ces ressources à la demande, par Internet, auprès d'un fournisseur comme **Amazon Web Services (AWS)**, Microsoft Azure ou Google Cloud. Ses caractéristiques essentielles :

| Caractéristique | Ce que cela signifie concrètement |
|---|---|
| Libre-service à la demande | Vous créez un serveur en quelques minutes, depuis une console web ou une commande, sans intervention humaine du fournisseur. |
| Élasticité | Vous ajoutez ou retirez des ressources selon la charge, y compris automatiquement. |
| Paiement à l'usage | Vous payez ce que vous consommez (temps de calcul, gigaoctets stockés, données transférées), pas un investissement initial. |
| Mutualisation | Le matériel est partagé entre de nombreux clients, isolés les uns des autres. |
| Accès réseau | Tout se pilote à distance, par une interface web, une ligne de commande ou une API. |

> Le cloud n'est pas « gratuit » ni automatiquement moins cher : il transforme un investissement en dépense variable. Une ressource oubliée continue d'être facturée. La maîtrise des coûts fait partie du métier dès le premier jour (leçon suivante).

## IaaS, PaaS et SaaS

On classe les services cloud selon la part de travail que le fournisseur prend en charge.

| Modèle | Vous gérez | Le fournisseur gère | Exemples sur AWS |
|---|---|---|---|
| **IaaS** (*Infrastructure as a Service*) | Système d'exploitation, logiciels, données, configuration réseau | Matériel, virtualisation, centres de données | Amazon EC2 (machines virtuelles), Amazon VPC (réseau), Amazon EBS (disques) |
| **PaaS** (*Platform as a Service*) | Votre code et vos données | Aussi le système, les mises à jour, la mise à l'échelle de la plateforme | AWS Elastic Beanstalk, Amazon RDS (base managée), AWS Lambda |
| **SaaS** (*Software as a Service*) | Vos données et vos utilisateurs | L'application entière | Une messagerie ou un CRM en ligne ; sur AWS, par exemple Amazon WorkMail |

Une analogie courante : l'IaaS, c'est louer une cuisine équipée ; le PaaS, c'est commander un plat que vous assemblez ; le SaaS, c'est aller au restaurant. Plus vous montez, moins vous avez de contrôle, et moins vous avez de travail d'exploitation.

On parle aussi de **services managés** : AWS opère le logiciel pour vous (sauvegardes, correctifs, haute disponibilité). Amazon RDS est une base de données managée : vous ne vous connectez jamais au serveur qui l'héberge.

## Le modèle de responsabilité partagée

C'est la notion la plus importante de toute la formation. AWS la résume ainsi :

- **AWS est responsable de la sécurité *du* cloud** : bâtiments, matériel, réseau mondial, couche de virtualisation, et le fonctionnement des services managés.
- **Vous êtes responsable de la sécurité *dans* le cloud** : qui a accès à quoi (IAM), la configuration de vos ressources, vos données, leur chiffrement, les règles réseau, et le système d'exploitation de vos machines virtuelles.

La frontière se déplace selon le type de service :

| Tâche | EC2 (IaaS) | RDS (managé) | S3 (stockage managé) |
|---|---|---|---|
| Sécurité physique des serveurs | AWS | AWS | AWS |
| Correctifs du système d'exploitation | **Vous** | AWS | AWS |
| Correctifs du moteur de base de données | **Vous** (si vous l'installez) | AWS (selon la fenêtre de maintenance que vous choisissez) | — |
| Règles réseau (groupes de sécurité) | **Vous** | **Vous** | — |
| Qui peut lire les données | **Vous** | **Vous** | **Vous** |
| Chiffrement des données | **Vous** (à activer et configurer) | **Vous** (à activer) | **Vous** (paramètres, clés) |

> La plupart des incidents de sécurité dans le cloud ne viennent pas d'une faille du fournisseur, mais d'une mauvaise configuration côté client : un compartiment de stockage rendu public, une clé d'accès publiée sur un dépôt de code, un port d'administration ouvert à tout Internet.

## L'infrastructure mondiale d'AWS

### Régions

Une **région** est une zone géographique où AWS exploite plusieurs centres de données : par exemple `eu-west-3` (Paris), `eu-west-1` (Irlande) ou `us-east-1` (Virginie du Nord). Chaque région est indépendante des autres. Vos ressources sont créées **dans une région que vous choisissez**, et elles y restent tant que vous ne les copiez pas ailleurs.

Pour choisir une région, on pèse quatre critères :

1. **Conformité et localisation des données** : certaines données doivent rester dans un pays ou dans l'Union européenne.
2. **Latence** : plus la région est proche des utilisateurs, plus l'application répond vite.
3. **Disponibilité des services** : tous les services, et toutes les nouveautés, ne sont pas présents dans toutes les régions.
4. **Coût** : les tarifs varient d'une région à l'autre. Comparez-les avec le calculateur officiel plutôt que de vous fier à une idée reçue.

### Zones de disponibilité

Une **zone de disponibilité** (*Availability Zone*, AZ) est un ensemble d'un ou plusieurs centres de données d'une région, avec son alimentation électrique, son refroidissement et son réseau propres. Les zones d'une même région sont séparées physiquement, mais reliées entre elles par un réseau à faible latence. Une région en compte plusieurs (le plus souvent trois ou plus).

Les zones portent des noms comme `eu-west-3a`, `eu-west-3b`, `eu-west-3c`. Attention : la correspondance entre ces noms et les zones physiques peut différer d'un compte à l'autre. Pour désigner une zone physique précise entre plusieurs comptes, AWS fournit des **identifiants de zone** (*AZ ID*, de la forme `euw3-az1`).

Le principe de conception qui en découle : **une application importante doit fonctionner sur au moins deux zones de disponibilité**. Si une zone subit une panne, l'autre continue de servir les utilisateurs. Nous l'appliquerons au module 3.

### Points de présence

AWS dispose aussi de nombreux **points de présence** (*edge locations*) dans le monde, bien plus nombreux que les régions. Ils servent notamment au réseau de diffusion de contenu **Amazon CloudFront** (mise en cache de fichiers au plus près des utilisateurs) et au DNS **Amazon Route 53**.

### Services régionaux et services globaux

| Portée | Exemples | Conséquence |
|---|---|---|
| Zone de disponibilité | Une instance EC2, un volume EBS, un sous-réseau | La ressource vit dans **une** zone ; si la zone tombe, elle est indisponible. |
| Région | Un VPC, une base RDS (éventuellement répartie sur deux zones), une fonction Lambda, un compartiment S3 | La ressource est créée dans une région et peut s'appuyer sur plusieurs zones. |
| Globale | IAM (identités et accès), Route 53, CloudFront | La configuration est la même dans toutes les régions. |

> Erreur classique du débutant : « mes serveurs ont disparu ! ». Le plus souvent, la console affiche simplement une autre région. Vérifiez toujours la région sélectionnée en haut à droite de la console.

## Les ARN : nommer une ressource sans ambiguïté

Chaque ressource AWS possède un **ARN** (*Amazon Resource Name*), un identifiant unique de la forme :

```text
arn:partition:service:region:compte:ressource
```

Quelques exemples, avec le numéro de compte fictif 123456789012 utilisé dans toute la formation :

```text
arn:aws:iam::123456789012:user/amina
arn:aws:s3:::smk-notes-fichiers-exemple
arn:aws:ec2:eu-west-3:123456789012:instance/i-0abc123def4567890
arn:aws:lambda:eu-west-3:123456789012:function:smk-notes-api
```

- `aws` est la partition standard (il en existe d'autres, par exemple pour la Chine).
- Pour IAM, service global, la région est vide (`::`).
- Pour S3, la région et le compte sont vides : le nom du compartiment suffit, car il est unique.

Vous retrouverez les ARN partout, en particulier dans les politiques d'accès du module 2.

## À retenir

- Le cloud fournit des ressources à la demande, élastiques et payées à l'usage ; une ressource oubliée coûte de l'argent.
- **IaaS** : vous gérez le système ; **PaaS/managé** : vous gérez le code et les données ; **SaaS** : vous utilisez l'application.
- **Responsabilité partagée** : AWS sécurise *le* cloud, vous sécurisez ce que vous mettez *dans* le cloud (accès, configuration, données).
- Une **région** contient plusieurs **zones de disponibilité** isolées ; une application critique s'étend sur au moins deux zones.
- Certains services sont globaux (IAM), la plupart sont régionaux ; vérifiez toujours la région active.
- Un **ARN** identifie une ressource de façon unique.

## Exercices

### Exercice 1 — Qui est responsable ?

Pour chaque tâche, indiquez si elle revient à AWS ou au client : (a) remplacer un disque défaillant dans un centre de données ; (b) appliquer les correctifs de sécurité d'Ubuntu sur une instance EC2 ; (c) empêcher qu'un compartiment S3 contenant des factures soit lisible par tous ; (d) appliquer les correctifs du moteur PostgreSQL d'une base RDS.

```solution-text
(a) AWS : sécurité physique et matériel (sécurité « du » cloud).
(b) Le client : sur EC2 (IaaS), le système d'exploitation est sous votre responsabilité.
(c) Le client : les permissions et la configuration des données sont toujours de votre ressort.
(d) AWS : c'est l'intérêt d'un service managé. Vous choisissez toutefois la fenêtre de maintenance
    et la version majeure, et vous décidez quand passer à une nouvelle version majeure.
```

### Exercice 2 — Choisir une région

Une association lyonnaise lance une application de réservation pour ses adhérents, tous en France. Elle doit garder les données personnelles dans l'Union européenne. Quels critères appliquez-vous, et quelle(s) région(s) envisagez-vous ?

```solution-text
Critères : conformité (données dans l'UE), latence (utilisateurs en France), disponibilité des services
utilisés, coût (à comparer avec le calculateur officiel AWS).
Candidates naturelles : eu-west-3 (Paris), puis d'autres régions européennes comme eu-west-1 (Irlande)
ou eu-central-1 (Francfort) si un service nécessaire n'est pas disponible à Paris ou si le coût
y est plus intéressant. On vérifie ensuite que chaque service prévu existe dans la région retenue.
```

### Exercice 3 — Lire un ARN

Décomposez l'ARN `arn:aws:lambda:eu-west-3:123456789012:function:smk-notes-api`. Pourquoi l'ARN d'un compartiment S3 ne contient-il ni région ni compte ?

```solution-text
arn | aws (partition) | lambda (service) | eu-west-3 (région) | 123456789012 (compte)
| function:smk-notes-api (type et nom de la ressource).
Pour S3, le nom d'un compartiment est unique dans toute la partition : il suffit à l'identifier,
d'où les champs région et compte laissés vides (arn:aws:s3:::nom-du-compartiment).
```
"""

M1_L2 = r"""
## Le compte AWS : l'unité de base

Tout ce que vous créez sur AWS appartient à un **compte AWS**, identifié par un numéro à 12 chiffres (dans cette formation : 123456789012, un numéro fictif). Le compte est à la fois :

- une **frontière de sécurité** : par défaut, les ressources d'un compte sont invisibles et inaccessibles depuis un autre ;
- une **frontière de facturation** : chaque compte reçoit sa facture (ou la remonte à une organisation).

Les entreprises utilisent souvent **plusieurs comptes** (développement, test, production, journalisation…), regroupés dans **AWS Organizations**. Un incident ou une erreur dans le compte de test ne touche alors pas la production. Pour vos essais personnels, un seul compte suffit.

## Le compte racine : à protéger et à ne (presque) jamais utiliser

À la création du compte, vous fournissez une adresse e-mail et un mot de passe. Cette identité est l'**utilisateur racine** (*root user*). Il a **tous les droits** sur le compte, sans restriction possible par les politiques IAM ordinaires : il peut tout supprimer, changer les moyens de paiement ou fermer le compte.

Les bonnes pratiques sont unanimes :

1. **Activez l'authentification multifacteur (MFA)** sur le compte racine immédiatement. AWS a d'ailleurs commencé à la rendre obligatoire pour les utilisateurs racine.
2. **Ne créez jamais de clé d'accès** (identifiants de programmation) pour le compte racine ; supprimez-en une si elle existe.
3. Utilisez une adresse e-mail **de groupe** (par exemple `aws-racine@exemple.fr`) plutôt qu'une boîte personnelle, pour ne pas perdre l'accès au départ d'un collaborateur.
4. Créez une **identité d'administration distincte** (leçon suivante) et utilisez-la au quotidien. Le compte racine ne sert qu'aux rares tâches qui l'exigent : modifier certains paramètres du compte, changer le plan de support, fermer le compte, restaurer des permissions perdues.
5. Renseignez les **contacts alternatifs** (facturation, opérations, sécurité) pour recevoir les alertes importantes.

> Un compte racine sans MFA, dont le mot de passe fuite, signifie la perte totale du compte et une facture potentiellement énorme (des pirates y lancent souvent des serveurs de minage de cryptomonnaie).

## L'authentification multifacteur

La **MFA** ajoute une seconde preuve d'identité au mot de passe : quelque chose que vous **possédez**. AWS accepte plusieurs types de dispositifs :

| Type | Principe | Remarque |
|---|---|---|
| Clé d'accès / clé de sécurité (FIDO2, *passkey*) | Clé physique USB/NFC ou clé gérée par le téléphone ou le gestionnaire de mots de passe | Résistante à l'hameçonnage : recommandée quand c'est possible |
| Application d'authentification (TOTP) | Code à 6 chiffres qui change toutes les 30 secondes (applications d'authentification courantes) | Simple et gratuite ; gardez une sauvegarde |
| Jeton matériel TOTP | Petit boîtier affichant un code | Pratique pour un coffre-fort d'entreprise |

Vous pouvez enregistrer plusieurs dispositifs pour le même utilisateur : c'est une bonne idée pour ne pas être bloqué si vous perdez votre téléphone. Notez aussi l'emplacement où sont rangés les dispositifs de secours du compte racine.

## La console de gestion

La **console de gestion AWS** est l'interface web. Trois repères à garder en tête :

- le **sélecteur de région**, en haut à droite : il détermine où vous créez et voyez les ressources régionales ;
- le **menu du compte**, qui indique sous quelle identité vous êtes connecté (racine, utilisateur, rôle) ;
- la **barre de recherche** des services.

L'interface évolue souvent : les captures d'écran d'un tutoriel peuvent ne plus correspondre exactement. Raisonnez sur les **concepts** (région, identité, ressource), qui eux sont stables. Pour l'automatisation, on préfère l'AWS CLI (module 2) et l'infrastructure as code (module 5).

## Maîtriser les coûts dès le premier jour

### Comment AWS facture

Chaque service a son propre modèle : à l'heure ou à la seconde de fonctionnement (instances), au gigaoctet-mois (stockage), à la requête (Lambda, API Gateway, S3), au gigaoctet transféré (sortie de données vers Internet). Les tarifs dépendent de la région et changent dans le temps : **consultez toujours la page de tarification officielle et le calculateur de prix AWS** avant de lancer une architecture. Cette formation ne cite volontairement aucun prix.

AWS propose une **offre gratuite** (*Free Tier*) pour découvrir les services. Ses conditions (durée, montants, services couverts) ont changé au fil du temps et dépendent de la date de création du compte : lisez la page officielle et ne supposez jamais qu'une ressource est gratuite.

### Les budgets et les alertes

**AWS Budgets** vous prévient quand vos dépenses réelles ou **prévues** dépassent un seuil. Configurez-le avant de créer la moindre ressource :

1. Ouvrez la console de facturation (*Billing and Cost Management*), rubrique *Budgets*.
2. Créez un budget de coût mensuel avec un montant adapté à votre usage (par exemple un petit montant pour un compte d'apprentissage).
3. Ajoutez des alertes : par exemple à 50 % et 80 % du réel, et à 100 % du **prévisionnel**, envoyées par e-mail ou vers une rubrique Amazon SNS.

L'alerte sur le prévisionnel est précieuse : elle vous prévient en milieu de mois que la tendance mènera au dépassement.

> Un budget **prévient**, il n'arrête rien. Les *Budget actions* peuvent appliquer automatiquement une politique restrictive ou arrêter certaines instances, mais la responsabilité de supprimer les ressources reste la vôtre.

Autres outils utiles :

- **Cost Explorer** : graphiques des coûts par service, par région, par étiquette ;
- **Cost Anomaly Detection** : détection des hausses inhabituelles ;
- la **facture détaillée**, à consulter chaque mois.

### Les étiquettes

Une **étiquette** (*tag*) est une paire clé/valeur attachée à une ressource : `Projet=smk-notes`, `Environnement=dev`, `Proprietaire=amina`. Elles servent à :

- retrouver toutes les ressources d'un projet (et donc les supprimer) ;
- répartir les coûts : une fois **activées comme étiquettes de répartition des coûts** dans la console de facturation, elles apparaissent dans Cost Explorer ;
- écrire des règles d'accès (« seul le propriétaire peut arrêter cette instance »).

Définissez une convention dès le début et appliquez-la partout ; l'infrastructure as code rend cela automatique.

### Arrêter et supprimer les ressources

Un réflexe de fin de séance : **tout ce qui n'est plus utile est supprimé**. Attention aux nuances :

| Ressource | « Arrêter » suffit-il ? |
|---|---|
| Instance EC2 | Arrêtée, elle n'est plus facturée au temps de calcul, mais ses **volumes EBS** restent facturés. Résiliez-la (*terminate*) si elle ne sert plus. |
| Volumes EBS et instantanés | Facturés tant qu'ils existent, même détachés. |
| Passerelle NAT, équilibreur de charge | Facturés à l'heure dès leur création, même sans trafic : à supprimer. |
| Adresses IPv4 publiques et IP Elastic | Facturées ; libérez celles qui ne servent plus. |
| Base RDS | Arrêtable temporairement, mais le stockage reste facturé et elle redémarre automatiquement au bout d'un certain délai. Supprimez-la (avec un instantané final si besoin). |
| Compartiment S3 | Facturé au volume stocké et aux requêtes : videz-le puis supprimez-le. |

> Les « frais fantômes » les plus fréquents chez les débutants : une passerelle NAT oubliée, un volume EBS détaché, une IP Elastic non associée, des instantanés accumulés.

## À retenir

- Le **compte** AWS est une frontière de sécurité et de facturation ; les entreprises en utilisent plusieurs via AWS Organizations.
- L'**utilisateur racine** a tous les droits : MFA obligatoire, aucune clé d'accès, usage exceptionnel.
- La **MFA** résistante à l'hameçonnage (clé de sécurité, *passkey*) est le meilleur choix ; enregistrez un dispositif de secours.
- Créez un **budget avec alertes** (réel et prévisionnel) avant toute ressource ; un budget prévient, il n'arrête pas.
- **Étiquetez** chaque ressource et supprimez ce qui ne sert plus : arrêter n'est pas toujours suffisant.

## Exercices

### Exercice 1 — Check-list d'ouverture de compte

Vous venez de créer un compte pour une petite équipe. Listez, dans l'ordre, les actions de sécurité et de coûts à faire avant de créer la première ressource.

```solution-text
1. Activer la MFA sur l'utilisateur racine (idéalement une clé de sécurité + un dispositif de secours).
2. Vérifier qu'aucune clé d'accès racine n'existe.
3. Renseigner les contacts alternatifs (facturation, opérations, sécurité).
4. Créer un budget mensuel avec alertes (par exemple 50 % et 80 % du réel, 100 % du prévisionnel).
5. Créer une identité d'administration distincte (IAM Identity Center ou, à défaut, un utilisateur IAM)
   protégée par MFA, puis se déconnecter du compte racine.
6. Définir une convention d'étiquettes (Projet, Environnement, Proprietaire) et l'activer pour la
   répartition des coûts.
```

### Exercice 2 — La facture qui ne baisse pas

Un étudiant a « tout arrêté » à la fin d'un TP : il a arrêté son instance EC2. Sa facture continue pourtant d'augmenter légèrement chaque jour. Il avait aussi créé une passerelle NAT et une IP Elastic. Proposez trois causes possibles et les actions correspondantes.

```solution-text
- Le volume EBS de l'instance arrêtée reste facturé : résilier l'instance (terminate) si elle ne sert
  plus, et supprimer les volumes et instantanés inutiles.
- La passerelle NAT est facturée à l'heure, même sans trafic : la supprimer.
- L'IP Elastic (adresse IPv4 publique) est facturée : la libérer (release).
Pour éviter cela : étiqueter les ressources du TP, puis rechercher par étiquette (Resource Groups /
Tag Editor) avant de partir, et garder un budget avec alertes.
```
"""

M1_L3 = r"""
## IAM : qui peut faire quoi ?

**IAM** (*Identity and Access Management*) est le service qui contrôle l'accès à votre compte. C'est un service **global** : les identités et les politiques sont les mêmes dans toutes les régions. Chaque appel à AWS (un clic dans la console, une commande CLI, une ligne de code) est une **requête signée** que AWS évalue avec deux questions :

1. **Authentification** : qui est l'auteur de la requête ? (un utilisateur, un rôle…)
2. **Autorisation** : cette identité a-t-elle le droit de faire cette **action** sur cette **ressource** ?

Par défaut, **tout est refusé**. Une identité nouvellement créée ne peut rien faire tant qu'une politique ne lui accorde pas explicitement des droits.

## Les types d'identités

| Identité | Ce que c'est | Identifiants | Usage recommandé |
|---|---|---|---|
| Utilisateur racine | Le propriétaire du compte | E-mail + mot de passe + MFA | Tâches exceptionnelles uniquement |
| **Utilisateur IAM** | Une personne ou une application avec des identifiants **permanents** | Mot de passe console et/ou clés d'accès | Cas particuliers ; à éviter pour les humains si une fédération est possible |
| **Groupe IAM** | Un ensemble d'utilisateurs IAM qui partagent des politiques | Aucun (ce n'est pas une identité qui se connecte) | Attribuer les droits par métier |
| **Rôle IAM** | Une identité **sans identifiants permanents**, que l'on « endosse » temporairement | Identifiants **temporaires** délivrés par AWS STS | Applications, services AWS, accès entre comptes, humains fédérés |

### Utilisateurs et groupes

Un utilisateur IAM représente une personne (ou, historiquement, une application). Il peut avoir :

- un **mot de passe** pour la console ;
- jusqu'à deux **clés d'accès** (un identifiant `AKIA…` et une clé secrète) pour la CLI et les SDK.

Les droits ne s'attribuent pas utilisateur par utilisateur : on crée des **groupes** par fonction (`Developpeurs`, `Lecteurs-Facturation`, `Admins`) et on y attache des politiques. Arrivée d'une développeuse : on l'ajoute au groupe. Départ : on la retire et on désactive ses identifiants. Un utilisateur peut appartenir à plusieurs groupes ; un groupe ne peut pas contenir d'autres groupes.

> Les clés d'accès permanentes sont la première source de fuites : copiées dans un script, publiées par erreur sur un dépôt Git public, elles donnent accès au compte jusqu'à leur désactivation. Préférez systématiquement les identifiants temporaires (rôles, IAM Identity Center).

### Rôles

Un **rôle** possède des permissions, comme un utilisateur, mais personne ne « se connecte » avec. Une identité autorisée l'**endosse** (*assume role*) et reçoit pour une durée limitée des identifiants temporaires : un identifiant `ASIA…`, une clé secrète et un **jeton de session**. Ils expirent automatiquement (la durée se compte en minutes ou en heures, selon la configuration).

Un rôle a deux politiques bien distinctes :

1. la **politique d'approbation** (*trust policy*) : **qui** a le droit d'endosser le rôle ;
2. les **politiques de permissions** : **ce que** le rôle permet de faire.

Exemple de politique d'approbation qui autorise le service EC2 à endosser le rôle (pour que le code tournant sur une instance obtienne des droits sans aucune clé stockée) :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": { "Service": "ec2.amazonaws.com" },
      "Action": "sts:AssumeRole"
    }
  ]
}
```

Usages typiques des rôles :

| Situation | Qui endosse le rôle |
|---|---|
| Une application sur EC2 lit un compartiment S3 | Le service EC2 (via un **profil d'instance**) |
| Une fonction Lambda écrit dans DynamoDB | Le service Lambda (**rôle d'exécution**) |
| Un administrateur du compte A intervient dans le compte B | Une identité du compte A (rôle entre comptes) |
| Les salariés se connectent avec l'annuaire de l'entreprise | Des utilisateurs fédérés (IAM Identity Center, SAML, OIDC) |
| Une chaîne CI/CD (par exemple GitHub Actions) déploie | Un fournisseur OIDC, sans clé stockée dans la CI |

## IAM Identity Center : l'accès recommandé pour les humains

**AWS IAM Identity Center** (anciennement *AWS SSO*) centralise l'accès des personnes à un ou plusieurs comptes. Les utilisateurs sont gérés dans son annuaire intégré ou dans un annuaire externe (Microsoft Entra ID, Okta, Google Workspace…). Chaque personne se connecte à un **portail d'accès**, choisit un compte et un **ensemble d'autorisations** (*permission set*), et obtient des identifiants temporaires, pour la console comme pour la CLI.

Avantages : un seul mot de passe et une seule MFA par personne, aucune clé permanente, départ d'un salarié traité en un point. C'est l'option que AWS recommande pour les accès humains ; les utilisateurs IAM restent utiles pour quelques cas (comptes de secours, outils qui ne gèrent pas la fédération).

## Le principe du moindre privilège

Le **moindre privilège** consiste à n'accorder **que les permissions nécessaires**, sur **les seules ressources nécessaires**, **le temps nécessaire**. En pratique :

1. Commencez par des politiques gérées par AWS assez larges pour **explorer** dans un compte de test, jamais en production.
2. Restreignez ensuite : actions précises, ressources désignées par leur ARN, conditions (région, MFA, adresse IP, étiquette).
3. Vérifiez avec les outils d'IAM : les informations de **dernier accès** (quels services une identité utilise vraiment), **IAM Access Analyzer** (accès externes, génération de politiques à partir de l'activité réelle).
4. Révisez régulièrement et retirez ce qui ne sert plus.

### Les catégories de politiques

| Type | Description |
|---|---|
| Politique **gérée par AWS** | Fournie et maintenue par AWS (par exemple `ReadOnlyAccess`, `AmazonS3ReadOnlyAccess`). Pratique, mais souvent plus large que nécessaire. |
| Politique **gérée par le client** | Créée par vous, réutilisable, versionnée. Le bon choix pour le moindre privilège. |
| Politique **en ligne** (*inline*) | Intégrée à une seule identité, supprimée avec elle. Pour un cas strictement individuel. |
| Politique **basée sur une ressource** | Attachée à la ressource elle-même (politique de compartiment S3, politique de clé KMS, politique d'approbation d'un rôle) et contenant un `Principal`. |

Il existe aussi des garde-fous qui **limitent** les permissions maximales sans en accorder : les **limites de permissions** (*permissions boundaries*) sur une identité et, dans une organisation, les **SCP** (*Service Control Policies*). Nous détaillerons l'écriture et l'évaluation des politiques au module 2.

## Le fil rouge : les identités de SMK Notes

L'équipe de SMK Notes compte une administratrice (Amina), deux développeurs (Lucas, Sofia) et une comptable (Emma). L'application tourne sur EC2 et doit lire et écrire des fichiers dans un compartiment S3. Organisation proposée :

| Besoin | Solution |
|---|---|
| Amina administre le compte | Ensemble d'autorisations « Administration » dans IAM Identity Center, MFA obligatoire |
| Lucas et Sofia déploient l'application | Ensemble « Developpeur », limité aux services du projet |
| Emma consulte les coûts | Ensemble « Facturation-Lecture » |
| L'application lit et écrit dans S3 | Un **rôle** endossé par EC2, avec une politique limitée au compartiment `smk-notes-fichiers` |
| Le compte racine | MFA, rangé dans un coffre, jamais utilisé au quotidien |

## À retenir

- IAM est global ; par défaut **tout est refusé** jusqu'à ce qu'une politique autorise explicitement.
- **Utilisateurs** : identifiants permanents ; **groupes** : attribuer des droits par fonction ; **rôles** : identifiants **temporaires** endossés par un service, un autre compte ou un humain fédéré.
- Un rôle a une **politique d'approbation** (qui peut l'endosser) et des **politiques de permissions** (ce qu'il permet).
- Pour les humains, préférez **IAM Identity Center** ; pour les applications, des **rôles** ; évitez les clés d'accès permanentes.
- **Moindre privilège** : actions, ressources et durée strictement nécessaires, révisées régulièrement.

## Exercices

### Exercice 1 — Utilisateur, groupe ou rôle ?

Pour chaque besoin, choisissez l'identité adaptée : (a) un script exécuté par une fonction Lambda qui écrit dans une table DynamoDB ; (b) dix développeurs qui doivent avoir les mêmes droits ; (c) un auditeur externe qui doit consulter votre compte depuis le compte AWS de son cabinet ; (d) un serveur EC2 qui télécharge des fichiers depuis S3.

```solution-text
(a) Un rôle d'exécution Lambda, avec une politique limitée à la table concernée.
(b) Un groupe (ou un ensemble d'autorisations IAM Identity Center) partagé, plutôt que dix
    attributions individuelles.
(c) Un rôle entre comptes : sa politique d'approbation désigne le compte du cabinet, ses
    permissions sont en lecture seule.
(d) Un rôle endossé par EC2, attaché à l'instance via un profil d'instance : aucune clé à stocker.
```

### Exercice 2 — Lire une politique d'approbation

Que permet la politique d'approbation ci-dessous ? Que manque-t-il pour que le code d'une fonction Lambda puisse effectivement lire un compartiment S3 ?

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": { "Service": "lambda.amazonaws.com" },
      "Action": "sts:AssumeRole"
    }
  ]
}
```

```solution-text
Elle autorise le service Lambda à endosser le rôle : c'est la politique d'approbation typique d'un
rôle d'exécution. Elle ne donne aucun droit sur S3. Il faut attacher au rôle une politique de
permissions, par exemple s3:GetObject sur arn:aws:s3:::nom-du-compartiment/*, puis configurer la
fonction pour qu'elle utilise ce rôle.
```

### Exercice 3 — Repérer les mauvaises pratiques

Une équipe vous décrit son organisation : « Nous partageons tous l'identifiant racine pour aller vite ; le serveur de production contient un fichier `credentials` avec la clé d'accès d'un administrateur ; chaque nouveau développeur reçoit `AdministratorAccess` en production. » Proposez une correction pour chaque point.

```solution-text
- Identifiant racine partagé : activer la MFA, changer le mot de passe, ne plus l'utiliser ; créer
  une identité nominative par personne (IAM Identity Center de préférence).
- Clé d'administrateur sur le serveur : la désactiver puis la supprimer, et attacher à l'instance un
  rôle (profil d'instance) limité à ce dont l'application a besoin.
- AdministratorAccess pour tous : créer des groupes ou ensembles d'autorisations par fonction, au
  moindre privilège ; réserver l'administration à quelques personnes avec MFA ; séparer les comptes
  de développement et de production.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Accès, outils et réseau
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Anatomie d'une politique IAM

Une **politique** (*policy*) est un document **JSON** qui décrit des permissions. Voici celle que l'application SMK Notes utilisera pour lire et écrire ses fichiers :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LireEtEcrireLesFichiers",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject"],
      "Resource": "arn:aws:s3:::smk-notes-fichiers/*"
    },
    {
      "Sid": "ListerLeCompartiment",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::smk-notes-fichiers"
    }
  ]
}
```

| Élément | Rôle |
|---|---|
| `Version` | Version du **langage** de politique. Écrivez toujours `"2012-10-17"` : ce n'est pas une date à mettre à jour, c'est la version actuelle du langage. L'ancienne version ne prend pas en charge les variables de politique. |
| `Statement` | Une ou plusieurs **déclarations** (une liste, ou un objet seul). |
| `Sid` | Identifiant facultatif de la déclaration, pour la documenter. |
| `Effect` | `Allow` (autoriser) ou `Deny` (refuser). |
| `Action` | Les opérations visées, sous la forme `service:Operation` (`s3:GetObject`, `ec2:StartInstances`). |
| `Resource` | Les ressources visées, par leur **ARN**. |
| `Condition` | Facultatif : conditions supplémentaires (MFA, région, étiquette, adresse IP…). |
| `Principal` | Uniquement dans les politiques **basées sur une ressource** : à qui s'applique la déclaration. |

Remarquez le piège classique de S3 : `s3:ListBucket` porte sur le **compartiment** (`arn:aws:s3:::smk-notes-fichiers`), alors que `s3:GetObject` et `s3:PutObject` portent sur les **objets** (`arn:aws:s3:::smk-notes-fichiers/*`). Inverser les deux ARN donne une politique valide… qui ne fonctionne pas.

## Les caractères génériques

Le caractère `*` remplace n'importe quelle suite de caractères :

- `"Action": "s3:Get*"` : toutes les actions S3 qui commencent par Get ;
- `"Action": "s3:*"` : toutes les actions S3 ;
- `"Resource": "arn:aws:s3:::smk-notes-fichiers/factures/*"` : les objets sous le préfixe `factures/`.

`"Action": "*"` avec `"Resource": "*"` équivaut à un **administrateur complet**. C'est exactement ce que contient la politique gérée `AdministratorAccess` : à réserver à de très rares identités.

> Certaines actions, en particulier les actions de consultation comme `ec2:DescribeInstances`, ne prennent pas en charge les permissions au niveau de la ressource : elles exigent `"Resource": "*"`. La référence des autorisations de service (*Service Authorization Reference*) indique, action par action, les ressources et conditions possibles.

## Comment AWS évalue une requête

Pour une requête donnée, AWS rassemble toutes les politiques applicables (celles de l'identité, de ses groupes, de la ressource, les limites et SCP éventuelles), puis applique cette logique simplifiée pour un compte unique :

1. Par défaut, la requête est **refusée** (refus implicite).
2. Si une déclaration **`Deny`** correspond, la requête est **refusée**, quoi que disent les autres politiques : **un refus explicite l'emporte toujours**.
3. Sinon, si une déclaration **`Allow`** correspond, la requête est **autorisée**.
4. Sinon, le refus implicite s'applique.

| Situation | Résultat |
|---|---|
| Aucune politique ne mentionne l'action | Refusé (implicite) |
| Une politique autorise | Autorisé |
| Une politique autorise, une autre refuse | **Refusé** (explicite) |
| Une politique autorise, mais une SCP ou une limite de permissions ne l'inclut pas | Refusé |

Pour tester une politique sans risque, utilisez le **simulateur de politiques IAM** ou la fonction de vérification d'**IAM Access Analyzer**, qui signale aussi les erreurs et les permissions trop larges.

## Les conditions

Le bloc `Condition` affine une déclaration avec des **opérateurs** (`StringEquals`, `StringLike`, `Bool`, `IpAddress`, `ArnLike`…) et des **clés de contexte** (`aws:MultiFactorAuthPresent`, `aws:RequestedRegion`, `aws:SourceIp`, `aws:ResourceTag/...`, `aws:PrincipalTag/...`).

### Autoriser seulement les instances du projet

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "VoirLesInstances",
      "Effect": "Allow",
      "Action": "ec2:DescribeInstances",
      "Resource": "*"
    },
    {
      "Sid": "DemarrerArreterSmkNotes",
      "Effect": "Allow",
      "Action": ["ec2:StartInstances", "ec2:StopInstances"],
      "Resource": "arn:aws:ec2:eu-west-3:123456789012:instance/*",
      "Condition": {
        "StringEquals": { "aws:ResourceTag/Projet": "smk-notes" }
      }
    }
  ]
}
```

Les développeurs voient toutes les instances, mais ne peuvent démarrer ou arrêter que celles étiquetées `Projet=smk-notes`. C'est le **contrôle d'accès par attributs** (ABAC) : les étiquettes servent aussi à la sécurité.

### Exiger la MFA pour une action sensible

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PasDeSuppressionSansMFA",
      "Effect": "Deny",
      "Action": "ec2:TerminateInstances",
      "Resource": "*",
      "Condition": {
        "BoolIfExists": { "aws:MultiFactorAuthPresent": "false" }
      }
    }
  ]
}
```

C'est un `Deny` : même si une autre politique autorise la résiliation des instances, elle sera refusée sans MFA. `BoolIfExists` traite aussi le cas où la clé est absente (requête signée avec des clés d'accès permanentes, sans session MFA).

### Les variables de politique

`${aws:username}` est remplacé par le nom de l'utilisateur IAM qui fait la requête. Une seule politique, attachée à un groupe, donne à chacun son propre espace :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "MonDossierPersonnel",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::smk-notes-espaces/${aws:username}/*"
    }
  ]
}
```

## Vérifier une politique avec un petit programme

Les outils d'AWS (Access Analyzer, simulateur) restent la référence. Pour comprendre la structure d'une politique, on peut tout de même écrire un contrôle simple en Python, par exemple dans une chaîne d'intégration continue, avant tout déploiement :

```python
import json

def en_liste(valeur):
    return valeur if isinstance(valeur, list) else [valeur]

def verifier(politique):
    problemes = []
    if politique.get("Version") != "2012-10-17":
        problemes.append("Version absente ou ancienne")
    for i, st in enumerate(en_liste(politique.get("Statement", [])), start=1):
        for cle in ("Effect", "Action", "Resource"):
            if cle not in st:
                problemes.append(f"déclaration {i} : {cle} manquant")
        actions = en_liste(st.get("Action", []))
        ressources = en_liste(st.get("Resource", []))
        if st.get("Effect") == "Allow" and "*" in actions and "*" in ressources:
            problemes.append(f"déclaration {i} : Action * sur Resource * (administrateur complet)")
        elif st.get("Effect") == "Allow" and any(a.endswith(":*") for a in actions):
            problemes.append(f"déclaration {i} : toutes les actions d'un service ({', '.join(actions)})")
    return problemes or ["aucun problème détecté"]

texte = '''
{
  "Version": "2012-10-17",
  "Statement": [
    {"Effect": "Allow", "Action": ["s3:GetObject", "s3:PutObject"],
     "Resource": "arn:aws:s3:::smk-notes-fichiers/*"},
    {"Effect": "Allow", "Action": "s3:*", "Resource": "*"},
    {"Effect": "Allow", "Action": "dynamodb:GetItem"}
  ]
}
'''
for probleme in verifier(json.loads(texte)):
    print("-", probleme)
print(verifier({"Version": "2012-10-17",
                "Statement": {"Effect": "Allow", "Action": "*", "Resource": "*"}}))
```

```text
- déclaration 2 : toutes les actions d'un service (s3:*)
- déclaration 3 : Resource manquant
['déclaration 1 : Action * sur Resource * (administrateur complet)']
```

Ce contrôle ne remplace pas une relecture : il ne connaît pas les ARN valides ni les actions qui exigent `"Resource": "*"`. Il attrape néanmoins les erreurs les plus fréquentes avant qu'elles n'atteignent un compte.

## À retenir

- Une politique est un JSON : `Version` `"2012-10-17"`, puis des déclarations `Effect` / `Action` / `Resource` (et `Condition` facultative).
- Par défaut tout est refusé ; un `Allow` autorise ; un **`Deny` explicite l'emporte toujours**.
- Les ARN doivent viser le bon niveau : compartiment pour `s3:ListBucket`, objets (`/*`) pour `s3:GetObject`.
- Les **conditions** (MFA, étiquettes, région) et les **variables** (`${aws:username}`) rendent les politiques précises et réutilisables.
- Évitez `"Action": "*"` sur `"Resource": "*"` ; testez avec le simulateur ou Access Analyzer.

## Exercices

### Exercice 1 — Lecture seule d'un préfixe

Écrivez une politique qui permet de lister le compartiment `smk-notes-fichiers` et de télécharger uniquement les objets situés sous le préfixe `rapports/`.

```solution-json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "Lister",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::smk-notes-fichiers"
    },
    {
      "Sid": "LireLesRapports",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::smk-notes-fichiers/rapports/*"
    }
  ]
}
```

On peut restreindre aussi la liste au préfixe avec une condition `"StringLike": {"s3:prefix": "rapports/*"}` sur la déclaration `Lister`.

### Exercice 2 — Autorisé ou refusé ?

Lucas appartient au groupe `Developpeurs`, qui a `AmazonEC2FullAccess`. Une autre politique attachée à son utilisateur contient la déclaration `Deny` de résiliation sans MFA vue plus haut. Il exécute une commande CLI avec ses clés d'accès permanentes, sans MFA, pour résilier une instance. Que se passe-t-il, et pourquoi ?

```solution-text
La requête est refusée. AmazonEC2FullAccess l'autorise, mais la déclaration Deny correspond :
l'action est ec2:TerminateInstances, et la clé aws:MultiFactorAuthPresent est absente avec des
clés permanentes, ce que BoolIfExists traite comme vrai. Un refus explicite l'emporte toujours
sur une autorisation.
```

### Exercice 3 — Trouver les erreurs

Cette politique devait permettre de lire les objets du compartiment `smk-notes-fichiers`. Relevez les problèmes.

```json
{
  "Version": "2008-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::smk-notes-fichiers"
    }
  ]
}
```

```solution-text
1. Version ancienne : utiliser "2012-10-17".
2. "s3:*" accorde toutes les actions S3 (y compris supprimer le compartiment ou changer sa politique) :
   limiter à "s3:GetObject" (et "s3:ListBucket" si la liste est nécessaire).
3. La ressource désigne le compartiment, pas les objets : pour GetObject, il faut
   "arn:aws:s3:::smk-notes-fichiers/*".
```
"""

M2_L2 = r"""
## Pourquoi la ligne de commande ?

La console convient pour découvrir. Dès qu'il faut **répéter**, **documenter** ou **automatiser** une opération, on passe à l'**AWS CLI** (*Command Line Interface*) : chaque commande est un appel à l'API d'AWS, que l'on peut copier dans un script, relire et rejouer. Les SDK (boto3 pour Python, AWS SDK pour JavaScript, Java, Go…) appellent exactement les mêmes API depuis le code.

> Avertissement : cette formation a été rédigée sans compte AWS. Les sorties de commandes montrées dans les leçons sont des **exemples illustratifs** (compte fictif 123456789012, identifiants inventés). Leur structure correspond à celle que renvoie la CLI, mais les valeurs seront différentes chez vous.

## Installer et vérifier

Installez la **version 2** de l'AWS CLI en suivant le guide officiel pour votre système (installateur pour Windows et macOS, archive pour Linux). Vérifiez ensuite :

```bash
aws --version
```

```text
aws-cli/2.x.x Python/3.x.x Linux/6.x exe/x86_64
```

*(Exemple illustratif : les numéros de version dépendent de votre installation.)*

Vous pouvez aussi utiliser **AWS CloudShell**, un terminal disponible dans la console : la CLI y est préinstallée et utilise l'identité avec laquelle vous êtes connecté.

## La forme d'une commande

```bash
aws <service> <operation> [options]
aws s3api list-buckets
aws ec2 describe-instances --region eu-west-3
aws iam list-users --output table
```

Options globales utiles :

| Option | Rôle |
|---|---|
| `--region` | Région de la requête (prioritaire sur la configuration) |
| `--profile` | Profil de configuration à utiliser |
| `--output` | Format : `json` (défaut), `table`, `text`, `yaml` |
| `--query` | Filtre la réponse avec une expression **JMESPath** |
| `--dry-run` | Pour EC2 notamment : vérifie les permissions sans rien créer |

L'aide intégrée est complète : `aws ec2 help`, `aws ec2 run-instances help`.

## Qui suis-je ? La première commande à connaître

```bash
aws sts get-caller-identity
```

```json
{
  "UserId": "AIDAEXEMPLE0000000001",
  "Account": "123456789012",
  "Arn": "arn:aws:iam::123456789012:user/amina"
}
```

*(Sortie illustrative.)* Cette commande ne nécessite aucune permission particulière et dit **quelle identité** et **quel compte** la CLI utilise. Lancez-la avant toute commande destructive : elle évite de supprimer des ressources dans le mauvais compte.

## Les fichiers de configuration et les profils

La CLI lit deux fichiers dans le dossier `~/.aws/` :

- `~/.aws/config` : régions, format de sortie, profils IAM Identity Center, rôles à endosser ;
- `~/.aws/credentials` : clés d'accès éventuelles (à éviter autant que possible).

Un **profil** est un jeu de paramètres nommé. On en crée un par compte ou par rôle. Exemple de `~/.aws/config` :

```text
[default]
region = eu-west-3
output = json

[profile dev]
sso_session = smk
sso_account_id = 123456789012
sso_role_name = Developpeur
region = eu-west-3

[profile prod-admin]
role_arn = arn:aws:iam::210987654321:role/Admin
source_profile = dev
mfa_serial = arn:aws:iam::123456789012:mfa/lucas
region = eu-west-3

[sso-session smk]
sso_start_url = https://exemple.awsapps.com/start
sso_region = eu-west-3
```

- Dans `config`, les profils autres que `default` s'écrivent `[profile nom]` ; dans `credentials`, simplement `[nom]`.
- Le profil `dev` obtient des identifiants **temporaires** via IAM Identity Center.
- Le profil `prod-admin` **endosse un rôle** dans un autre compte, en partant des identifiants du profil `dev`, et demande un code MFA.

Ce fichier est au format INI. Le petit programme suivant résume chaque profil, ce qui aide à comprendre comment la CLI le lit :

```python
import configparser

config = configparser.ConfigParser()
config.read_string('''
[default]
region = eu-west-3
output = json

[profile dev]
sso_session = smk
sso_account_id = 123456789012
sso_role_name = Developpeur
region = eu-west-3

[profile prod-admin]
role_arn = arn:aws:iam::210987654321:role/Admin
source_profile = dev
mfa_serial = arn:aws:iam::123456789012:mfa/lucas
region = eu-west-3

[sso-session smk]
sso_start_url = https://exemple.awsapps.com/start
sso_region = eu-west-3
''')

for section in config.sections():
    if section.startswith("profile ") or section == "default":
        nom = section.removeprefix("profile ")
        options = config[section]
        if "role_arn" in options:
            mode = f"endosse {options['role_arn']} via {options['source_profile']}"
        elif "sso_session" in options:
            mode = f"IAM Identity Center, rôle {options['sso_role_name']}"
        else:
            mode = "identifiants par défaut"
        print(f"{nom:<11} {options.get('region', '?'):<10} {mode}")
```

```text
default     eu-west-3  identifiants par défaut
dev         eu-west-3  IAM Identity Center, rôle Developpeur
prod-admin  eu-west-3  endosse arn:aws:iam::210987654321:role/Admin via dev
```

## Se connecter avec IAM Identity Center

```bash
aws configure sso          # assistant qui écrit le profil dans ~/.aws/config
aws sso login --profile dev
aws sts get-caller-identity --profile dev
```

`aws sso login` ouvre le navigateur ; vous vous authentifiez (avec MFA) et la CLI met en cache des identifiants temporaires. Quand ils expirent, relancez simplement `aws sso login`. Aucune clé permanente n'est stockée sur le poste.

Pour éviter de répéter `--profile`, définissez la variable d'environnement le temps d'une session de terminal :

```bash
export AWS_PROFILE=dev
aws s3 ls
```

## L'ordre de recherche des identifiants

Quand plusieurs sources existent, la CLI et les SDK les consultent dans un ordre défini. En simplifiant :

1. les options de la commande (`--profile`, `--region`) ;
2. les **variables d'environnement** (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `AWS_PROFILE`, `AWS_REGION`…) ;
3. les fichiers `~/.aws/credentials` et `~/.aws/config` ;
4. les identifiants fournis par l'environnement d'exécution : rôle de tâche d'un conteneur, **profil d'instance** sur EC2.

> Si une commande utilise « mystérieusement » la mauvaise identité, cherchez une variable d'environnement oubliée (`env | grep AWS`) et vérifiez avec `aws sts get-caller-identity`.

## Les accès temporaires avec AWS STS

**AWS STS** (*Security Token Service*) délivre les identifiants temporaires. Endosser un rôle à la main :

```bash
aws sts assume-role \
  --role-arn arn:aws:iam::210987654321:role/Audit \
  --role-session-name lucas-audit \
  --duration-seconds 3600
```

```json
{
  "Credentials": {
    "AccessKeyId": "ASIAEXEMPLE000000001",
    "SecretAccessKey": "exemple-de-cle-secrete-fictive",
    "SessionToken": "exemple-de-jeton-de-session-fictif",
    "Expiration": "2026-12-06T15:00:00+00:00"
  },
  "AssumedRoleUser": {
    "AssumedRoleId": "AROAEXEMPLE000000001:lucas-audit",
    "Arn": "arn:aws:sts::210987654321:assumed-role/Audit/lucas-audit"
  }
}
```

*(Sortie illustrative, valeurs fictives.)* Les trois éléments (identifiant `ASIA…`, clé secrète, jeton de session) doivent être utilisés **ensemble**, et ils cessent de fonctionner à l'heure d'`Expiration`. La durée maximale dépend de la configuration du rôle. Dans la pratique, un profil avec `role_arn` et `source_profile` fait tout cela automatiquement.

Le nom de session (`lucas-audit`) apparaît dans les journaux CloudTrail (module 5) : on sait **qui** a utilisé le rôle.

## Filtrer et mettre en forme les résultats

`--query` utilise la syntaxe JMESPath pour extraire les champs utiles, et `--filters` restreint la requête côté AWS :

```bash
aws ec2 describe-instances \
  --filters "Name=tag:Projet,Values=smk-notes" "Name=instance-state-name,Values=running" \
  --query "Reservations[].Instances[].{Id:InstanceId,Type:InstanceType,Zone:Placement.AvailabilityZone}" \
  --output table
```

```text
-------------------------------------------------------
|                  DescribeInstances                  |
+----------------------+------------+-----------------+
|          Id          |   Type     |      Zone       |
+----------------------+------------+-----------------+
|  i-0abc123def4567890 |  t3.micro  |  eu-west-3a     |
|  i-0def456abc7890123 |  t3.micro  |  eu-west-3b     |
+----------------------+------------+-----------------+
```

*(Sortie illustrative ; la mise en page exacte du tableau peut varier.)* Avec `--output text`, le résultat se combine facilement avec les outils Unix dans un script Bash.

## Les bonnes pratiques

- Pas de clés d'accès permanentes si l'on peut l'éviter ; si vous en avez, faites-les **tourner** régulièrement et ne les mettez **jamais** dans un dépôt Git.
- Un profil par compte et par rôle, avec la région explicite.
- `aws sts get-caller-identity` avant toute opération sensible.
- `--dry-run` pour tester les permissions EC2 sans rien créer.

## À retenir

- L'**AWS CLI** appelle les mêmes API que la console et les SDK ; elle rend les opérations reproductibles.
- `aws sts get-caller-identity` indique l'identité et le compte utilisés.
- Les **profils** de `~/.aws/config` décrivent comptes, rôles et régions ; `AWS_PROFILE` évite de répéter `--profile`.
- **IAM Identity Center** (`aws sso login`) et **STS** (`assume-role`) fournissent des identifiants **temporaires**, à préférer aux clés permanentes.
- `--query`, `--filters` et `--output` extraient et présentent les informations utiles.

## Exercices

### Exercice 1 — Un profil pour la production

Ajoutez au fichier `~/.aws/config` un profil `prod-lecture` qui endosse le rôle `LectureSeule` du compte fictif 210987654321 à partir du profil `dev`, dans la région Paris.

```solution-text
[profile prod-lecture]
role_arn = arn:aws:iam::210987654321:role/LectureSeule
source_profile = dev
region = eu-west-3

Utilisation : aws s3 ls --profile prod-lecture
La politique d'approbation du rôle LectureSeule doit autoriser l'identité du profil dev
(ou son compte) à l'endosser.
```

### Exercice 2 — La mauvaise identité

`aws sts get-caller-identity --profile dev` affiche bien le rôle Developpeur, mais `aws sts get-caller-identity` (sans option) affiche un utilisateur IAM `ancien-script`. Le fichier `~/.aws/config` n'a pas de section `[default]`. Quelle est l'explication la plus probable, et comment la vérifier ?

```solution-text
Des identifiants sont définis ailleurs : très probablement des variables d'environnement
AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY (ou un profil [default] dans ~/.aws/credentials)
appartenant à l'utilisateur ancien-script. Vérification : env | grep AWS et lecture de
~/.aws/credentials. Correction : supprimer ces variables et ce fichier, désactiver la clé de
ancien-script si elle ne sert plus, puis utiliser export AWS_PROFILE=dev.
```

### Exercice 3 — Extraire des noms

Écrivez une commande qui affiche, au format texte, uniquement le nom de chaque compartiment S3 du compte (l'opération `aws s3api list-buckets` renvoie une liste `Buckets` d'objets ayant un champ `Name`).

```solution-bash
aws s3api list-buckets --query "Buckets[].Name" --output text
```
"""

M2_L3 = r"""
## Le VPC : votre réseau privé dans AWS

Un **VPC** (*Virtual Private Cloud*) est un réseau virtuel isolé, créé dans **une région**, dans lequel vous placez vos instances, bases de données, équilibreurs de charge… Vous en choisissez la plage d'adresses IP privées, le découpage en sous-réseaux, les routes et les règles de filtrage.

Chaque région contient un **VPC par défaut**, prêt à l'emploi, dont les sous-réseaux sont publics. Il convient pour un premier essai ; pour une vraie application, on crée un VPC dédié, dont on maîtrise chaque élément.

## Le bloc d'adresses CIDR

On décrit la plage d'adresses du VPC en **notation CIDR** : `10.0.0.0/16` signifie que les 16 premiers bits sont fixes, soit 2^16 = 65 536 adresses (de `10.0.0.0` à `10.0.255.255`). AWS accepte pour un bloc IPv4 de VPC une taille comprise entre `/16` (le plus grand) et `/28` (le plus petit).

Choisissez une plage **privée** (RFC 1918 : `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) qui **ne chevauche pas** celles de vos autres VPC ni de votre réseau d'entreprise : sinon, vous ne pourrez pas les relier plus tard.

## Les sous-réseaux

Un **sous-réseau** (*subnet*) est une portion du bloc du VPC, située dans **une seule zone de disponibilité**. Pour une application hautement disponible, on crée donc les mêmes types de sous-réseaux dans au moins deux zones.

On distingue :

- les **sous-réseaux publics** : leur table de routage envoie le trafic Internet vers une **passerelle Internet**. On y place ce qui doit être joignable depuis Internet : équilibreurs de charge, passerelles NAT, éventuellement un bastion ;
- les **sous-réseaux privés** : aucune route directe depuis Internet. On y place les serveurs d'application et les bases de données.

Dans chaque sous-réseau, AWS **réserve 5 adresses** : les quatre premières (adresse du réseau, routeur du VPC, serveur DNS, usage futur) et la dernière. Le programme suivant planifie le réseau de SMK Notes avec le module `ipaddress` de Python :

```python
import ipaddress

vpc = ipaddress.ip_network("10.0.0.0/16")
print("VPC :", vpc, "-", vpc.num_addresses, "adresses")

noms = ["public-a", "public-b", "prive-a", "prive-b", "base-a", "base-b"]
for nom, sous_reseau in zip(noms, vpc.subnets(new_prefix=24)):
    utilisables = sous_reseau.num_addresses - 5   # AWS réserve 5 adresses par sous-réseau
    print(f"{nom:<9} {str(sous_reseau):<14} {utilisables} adresses utilisables")

reseau = ipaddress.ip_network("10.0.1.0/24")
adresses = list(reseau)
print("Réservées :", [str(a) for a in adresses[:4]] + [str(adresses[-1])])
print(ipaddress.ip_address("10.0.1.25") in reseau, ipaddress.ip_address("10.0.2.25") in reseau)
```

```text
VPC : 10.0.0.0/16 - 65536 adresses
public-a  10.0.0.0/24    251 adresses utilisables
public-b  10.0.1.0/24    251 adresses utilisables
prive-a   10.0.2.0/24    251 adresses utilisables
prive-b   10.0.3.0/24    251 adresses utilisables
base-a    10.0.4.0/24    251 adresses utilisables
base-b    10.0.5.0/24    251 adresses utilisables
Réservées : ['10.0.1.0', '10.0.1.1', '10.0.1.2', '10.0.1.3', '10.0.1.255']
True False
```

Le plan de SMK Notes : deux sous-réseaux publics, deux sous-réseaux privés pour l'application et deux sous-réseaux privés pour la base, répartis sur les zones `a` et `b`. Il reste de la place dans le `/16` pour grandir.

## Les tables de routage

Chaque sous-réseau est associé à une **table de routage** qui indique où envoyer les paquets selon leur destination. Toute table contient une route **locale** (le bloc du VPC), qui permet aux sous-réseaux de communiquer entre eux.

Table des sous-réseaux **publics** :

| Destination | Cible |
|---|---|
| 10.0.0.0/16 | local |
| 0.0.0.0/0 | igw-0abc… (passerelle Internet) |

Table des sous-réseaux **privés d'application** (une par zone, voir plus bas) :

| Destination | Cible |
|---|---|
| 10.0.0.0/16 | local |
| 0.0.0.0/0 | nat-0def… (passerelle NAT de la même zone) |

Table des sous-réseaux **de base de données** : seulement la route locale. La base n'a aucun besoin de joindre Internet.

`0.0.0.0/0` signifie « toute destination qui ne correspond à aucune route plus précise ». C'est **la route vers une passerelle Internet qui rend un sous-réseau public**, pas son nom.

## La passerelle Internet

La **passerelle Internet** (*Internet Gateway*, IGW) relie le VPC à Internet. Elle est attachée au VPC (une seule par VPC), redondante et gérée par AWS. Pour qu'une instance soit joignable depuis Internet, il faut à la fois :

1. qu'elle soit dans un sous-réseau dont la table route `0.0.0.0/0` vers l'IGW ;
2. qu'elle ait une **adresse IP publique** (attribuée au lancement ou IP Elastic) ;
3. que ses **groupes de sécurité** autorisent le trafic entrant voulu.

## La passerelle NAT

Les serveurs d'un sous-réseau privé ont souvent besoin de **sortir** vers Internet (mises à jour du système, appel d'une API externe) sans être **joignables** depuis Internet. C'est le rôle de la **passerelle NAT** (*NAT Gateway*) :

- elle est créée **dans un sous-réseau public**, avec une IP Elastic ;
- la table de routage des sous-réseaux privés envoie `0.0.0.0/0` vers elle ;
- elle traduit les adresses privées en son adresse publique pour le trafic sortant et n'accepte pas de connexion entrante initiée depuis Internet.

Une passerelle NAT vit dans **une** zone. Pour la haute disponibilité, on en crée une par zone, chaque sous-réseau privé utilisant celle de sa zone. Pour un environnement d'apprentissage, une seule suffit, en acceptant le risque.

> Une passerelle NAT est facturée à l'heure et au volume de données traité. C'est l'un des postes de coût les plus souvent sous-estimés : supprimez-la après vos essais. Pour l'accès à S3 et DynamoDB, un **point de terminaison de VPC** de type passerelle évite de passer par la NAT.

## Filtrer le trafic : groupes de sécurité et ACL réseau

| | Groupe de sécurité (*Security Group*) | ACL réseau (*Network ACL*) |
|---|---|---|
| S'applique à | Une interface réseau (instance, base, équilibreur…) | Un sous-réseau entier |
| Règles | Autorisations uniquement | Autorisations **et** refus, numérotées, évaluées dans l'ordre |
| État | **Avec état** (*stateful*) : la réponse à une connexion autorisée est automatiquement permise | **Sans état** (*stateless*) : il faut autoriser explicitement l'aller et le retour |
| Par défaut | Tout le sortant autorisé, aucun entrant | ACL par défaut : tout autorisé |
| Usage courant | Le filtre principal, au plus près de la ressource | Garde-fou supplémentaire au niveau du sous-réseau |

Le grand atout des groupes de sécurité : une règle peut désigner **un autre groupe de sécurité** comme source. Pour SMK Notes :

| Groupe | Entrant autorisé |
|---|---|
| `sg-alb` (équilibreur) | HTTPS 443 (et HTTP 80 pour rediriger) depuis `0.0.0.0/0` |
| `sg-app` (serveurs) | Port 8080 **depuis `sg-alb`** uniquement |
| `sg-base` (PostgreSQL) | Port 5432 **depuis `sg-app`** uniquement |

Aucune adresse IP à maintenir : si de nouveaux serveurs démarrent dans `sg-app`, ils accèdent automatiquement à la base.

## Pour aller plus loin

- **Points de terminaison de VPC** : accès privé aux services AWS (type passerelle pour S3 et DynamoDB, type interface pour de nombreux autres services).
- **Appairage de VPC** et **AWS Transit Gateway** : relier plusieurs VPC ou un réseau d'entreprise.
- **Journaux de flux** (*VPC Flow Logs*) : enregistrer les connexions acceptées ou rejetées, précieux pour diagnostiquer.

## À retenir

- Un **VPC** est un réseau isolé dans une région ; choisissez un bloc CIDR privé qui ne chevauche pas vos autres réseaux.
- Un **sous-réseau** est dans **une** zone ; AWS y réserve 5 adresses.
- Un sous-réseau est **public** si sa table de routage envoie `0.0.0.0/0` vers une **passerelle Internet**.
- Les sous-réseaux **privés** sortent vers Internet par une **passerelle NAT** placée dans un sous-réseau public (une par zone pour la haute disponibilité).
- Les **groupes de sécurité** (avec état, autorisations uniquement) peuvent se référencer entre eux ; les **ACL réseau** sont sans état et s'appliquent au sous-réseau.

## Exercices

### Exercice 1 — Public ou privé ?

Un sous-réseau nommé `public-c` est associé à une table qui ne contient que la route locale et `0.0.0.0/0 → nat-0123…`. Une instance qui y est lancée avec une IP publique est-elle joignable depuis Internet ? Pourquoi ?

```solution-text
Non. Le nom ne compte pas : c'est la table de routage qui décide. Sans route vers une passerelle
Internet, le sous-réseau est privé. La passerelle NAT ne permet que le trafic sortant initié
depuis le sous-réseau ; les connexions entrantes depuis Internet n'atteignent pas l'instance,
même si elle possède une adresse publique.
```

### Exercice 2 — Planifier un VPC

Vous disposez du bloc `10.20.0.0/16`. Proposez des sous-réseaux `/24` publics et privés sur trois zones (a, b, c), et calculez le nombre d'adresses utilisables par sous-réseau.

```solution-text
Publics  : 10.20.0.0/24 (a), 10.20.1.0/24 (b), 10.20.2.0/24 (c)
Privés   : 10.20.10.0/24 (a), 10.20.11.0/24 (b), 10.20.12.0/24 (c)
Un /24 contient 256 adresses ; AWS en réserve 5, il en reste 251 utilisables.
Laisser des « trous » (10.20.3.x à 10.20.9.x) permet d'ajouter plus tard des sous-réseaux
du même type sans casser la logique de numérotation.
```

### Exercice 3 — Règles de groupes de sécurité

Les serveurs d'application de SMK Notes doivent joindre PostgreSQL (port 5432). Un collègue propose d'ouvrir le port 5432 du groupe `sg-base` à `0.0.0.0/0` « puisque la base est dans un sous-réseau privé ». Que lui répondez-vous et quelle règle proposez-vous ?

```solution-text
Le sous-réseau privé est une première barrière, mais la défense en profondeur exige de filtrer
aussi au niveau de la ressource : toute machine du VPC (ou d'un réseau relié plus tard) pourrait
atteindre la base. Règle proposée sur sg-base : entrant TCP 5432 avec pour source le groupe sg-app
uniquement. Seuls les serveurs d'application, quel que soit leur nombre, pourront se connecter.
```
"""

# ---------------------------------------------------------------------------
# Quiz : (kind, prompt, code, [options], [indices des bonnes réponses], explication)
# ---------------------------------------------------------------------------
QUIZ_M1 = [
    ("single", "Dans le modèle de responsabilité partagée, qui applique les correctifs du système d'exploitation d'une instance EC2 ?", None,
     ["AWS", "Le client", "AWS et le client à parts égales", "Personne : EC2 se met à jour seul"], [1],
     "EC2 est un service IaaS : AWS gère le matériel et la virtualisation, mais le système d'exploitation de l'instance relève du client, comme les logiciels installés et leur configuration."),
    ("single", "Quel service correspond le mieux au modèle PaaS / service managé ?", None,
     ["Amazon EC2", "Amazon VPC", "Amazon RDS", "Un volume Amazon EBS"], [2],
     "Avec RDS, AWS gère le système, le moteur de base de données, les sauvegardes et les correctifs ; vous gérez vos données et vos accès. EC2, VPC et EBS sont des briques d'infrastructure (IaaS)."),
    ("multiple", "Quelles affirmations sur les zones de disponibilité sont exactes ?", None,
     ["Une région contient plusieurs zones de disponibilité", "Les zones d'une région partagent la même alimentation électrique",
      "Une application critique devrait s'étendre sur au moins deux zones", "Un sous-réseau peut couvrir plusieurs zones"], [0, 2],
     "Chaque zone a son alimentation, son refroidissement et son réseau propres, ce qui permet de survivre à la panne de l'une d'elles si l'application est répartie. Un sous-réseau, lui, appartient à une seule zone."),
    ("single", "Un collègue ne retrouve plus ses instances dans la console alors qu'il ne les a pas supprimées. Quelle est la première chose à vérifier ?", None,
     ["Le mot de passe du compte racine", "La région sélectionnée dans la console", "Le budget mensuel", "La version de l'AWS CLI"], [1],
     "Les instances EC2 sont des ressources régionales : la console n'affiche que celles de la région sélectionnée. C'est la cause la plus fréquente de ressources « disparues »."),
    ("single", "Que faut-il faire de l'utilisateur racine d'un compte AWS ?", None,
     ["L'utiliser au quotidien car il a tous les droits", "Lui créer des clés d'accès pour les scripts",
      "Activer la MFA, ne pas lui créer de clé d'accès et le réserver aux tâches exceptionnelles", "Le supprimer après avoir créé un administrateur"], [2],
     "L'utilisateur racine a des droits illimités : on le protège par MFA, on ne lui crée aucune clé d'accès et on utilise une identité d'administration distincte. Il ne peut pas être supprimé, c'est le propriétaire du compte."),
    ("true_false", "Un budget AWS Budgets arrête automatiquement toutes les ressources lorsque le montant est atteint.", None,
     ["Vrai", "Faux"], [1],
     "Un budget envoie des alertes (réel ou prévisionnel). Des actions de budget peuvent appliquer certaines mesures configurées, mais rien n'est supprimé automatiquement : la suppression des ressources reste de votre responsabilité."),
    ("single", "Une instance EC2 est arrêtée (stopped). Qu'est-ce qui peut encore être facturé ?", None,
     ["Rien du tout", "Ses volumes EBS", "Le temps de calcul de l'instance", "Les requêtes DNS de l'instance"], [1],
     "Une instance arrêtée n'est plus facturée au temps de calcul, mais ses volumes EBS continuent d'exister et d'être facturés, tout comme une éventuelle IP Elastic. Pour tout arrêter, il faut résilier l'instance et supprimer les volumes inutiles."),
    ("single", "Pourquoi utiliser un rôle IAM plutôt que des clés d'accès pour une application sur EC2 ?", None,
     ["Les rôles donnent automatiquement tous les droits", "Le rôle fournit des identifiants temporaires renouvelés automatiquement, sans clé stockée sur le serveur",
      "Les clés d'accès ne fonctionnent pas sur EC2", "Un rôle évite d'écrire des politiques"], [1],
     "Un rôle n'a pas d'identifiants permanents : l'instance obtient des identifiants temporaires via son profil d'instance. Aucune clé ne peut fuiter depuis un fichier de configuration, et les droits restent ceux des politiques attachées au rôle."),
    ("multiple", "Quels éléments composent un rôle IAM ?", None,
     ["Une politique d'approbation indiquant qui peut l'endosser", "Un mot de passe de console",
      "Des politiques de permissions indiquant ce qu'il permet", "Deux clés d'accès permanentes"], [0, 2],
     "Un rôle associe une politique d'approbation (le « qui ») et des politiques de permissions (le « quoi »). Il n'a ni mot de passe ni clé permanente : ses identifiants sont temporaires, délivrés par STS."),
    ("single", "Quel est l'intérêt principal des étiquettes (tags) comme Projet=smk-notes ?", None,
     ["Accélérer les instances", "Retrouver, répartir les coûts et contrôler l'accès par ressource",
      "Chiffrer automatiquement les données", "Remplacer les groupes de sécurité"], [1],
     "Les étiquettes servent à retrouver les ressources d'un projet, à ventiler les coûts (une fois activées pour la répartition des coûts) et à écrire des conditions d'accès (ABAC). Elles n'ont aucun effet sur les performances ni le chiffrement."),
]

QUIZ_M2 = [
    ("single", "Quelle valeur faut-il écrire dans le champ Version d'une politique IAM ?", None,
     ["La date du jour", "2012-10-17", "1.0", "La version de l'AWS CLI"], [1],
     "\"2012-10-17\" est la version actuelle du langage de politique. Ce n'est pas une date à mettre à jour ; l'ancienne version 2008-10-17 ne prend pas en charge certaines fonctionnalités comme les variables de politique."),
    ("single", "Une politique autorise s3:GetObject sur un compartiment ; une autre politique de la même identité contient un Deny sur s3:GetObject pour ce compartiment. Quel est le résultat ?", None,
     ["Autorisé, car un Allow existe", "Refusé, car un refus explicite l'emporte toujours",
      "Cela dépend de l'ordre d'attachement des politiques", "Une erreur de configuration bloque l'identité"], [1],
     "La logique d'évaluation est indépendante de l'ordre : un Deny explicite qui correspond à la requête l'emporte sur tous les Allow."),
    ("single", "Une politique accorde s3:ListBucket sur arn:aws:s3:::smk-notes-fichiers/* et l'utilisateur ne parvient pas à lister le compartiment. Pourquoi ?", None,
     ["s3:ListBucket n'existe pas", "s3:ListBucket porte sur le compartiment : l'ARN doit être arn:aws:s3:::smk-notes-fichiers",
      "Il manque Version", "Il faut toujours Resource \"*\" avec S3"], [1],
     "ListBucket est une action sur le compartiment lui-même, alors que GetObject et PutObject portent sur les objets (ARN se terminant par /*). Une ressource au mauvais niveau ne correspond jamais à la requête."),
    ("multiple", "Quelles sources d'identifiants fournissent des identifiants temporaires ?", None,
     ["aws sso login avec IAM Identity Center", "Les clés d'accès d'un utilisateur IAM", "aws sts assume-role", "Le profil d'instance d'une instance EC2"], [0, 2, 3],
     "IAM Identity Center, l'endossement de rôle via STS et le profil d'instance délivrent des identifiants qui expirent. Les clés d'accès d'un utilisateur IAM sont permanentes jusqu'à leur désactivation."),
    ("single", "Quelle commande indique l'identité et le compte utilisés par la CLI ?", None,
     ["aws iam whoami", "aws configure list-accounts", "aws sts get-caller-identity", "aws account current"], [2],
     "aws sts get-caller-identity renvoie UserId, Account et Arn de l'identité courante, sans nécessiter de permission particulière. Les autres commandes proposées n'existent pas sous cette forme."),
    ("single", "Dans ~/.aws/config, comment s'écrit l'en-tête d'un profil nommé dev ?", None,
     ["[dev]", "[profile dev]", "profile: dev", "<dev>"], [1],
     "Dans le fichier config, les profils autres que default s'écrivent [profile nom]. Dans le fichier credentials, en revanche, on écrit simplement [nom]."),
    ("true_false", "Dans un VPC, un sous-réseau est public parce que son nom contient le mot « public ».", None,
     ["Vrai", "Faux"], [1],
     "Le nom n'a aucun effet. Un sous-réseau est public lorsque sa table de routage envoie 0.0.0.0/0 vers une passerelle Internet."),
    ("single", "Où place-t-on une passerelle NAT ?", None,
     ["Dans un sous-réseau privé", "Dans un sous-réseau public", "En dehors du VPC", "Dans chaque instance"], [1],
     "La passerelle NAT doit elle-même joindre Internet via la passerelle Internet : elle se place dans un sous-réseau public. Les tables de routage des sous-réseaux privés envoient ensuite 0.0.0.0/0 vers elle."),
    ("single", "Combien d'adresses IP sont utilisables pour des ressources dans un sous-réseau /24 d'un VPC ?", None,
     ["256", "254", "251", "250"], [2],
     "Un /24 contient 256 adresses ; AWS en réserve 5 dans chaque sous-réseau (les quatre premières et la dernière), il en reste 251."),
    ("multiple", "Quelles affirmations sur les groupes de sécurité sont exactes ?", None,
     ["Ils sont avec état : la réponse à une connexion autorisée est permise", "Ils peuvent contenir des règles de refus",
      "Une règle peut avoir pour source un autre groupe de sécurité", "Ils s'appliquent à tout un sous-réseau"], [0, 2],
     "Les groupes de sécurité sont avec état, ne contiennent que des autorisations et peuvent référencer un autre groupe comme source. Ils s'appliquent aux interfaces réseau ; ce sont les ACL réseau qui s'appliquent au sous-réseau et acceptent les refus."),
]

MODULES = [
    {
        "position": 1,
        "title": "Fondamentaux du cloud AWS",
        "description": "Modèle cloud, responsabilité partagée, infrastructure mondiale, sécurité du compte, coûts et identités IAM.",
        "status": "published",
        "lessons": [
            ("cloud-et-infrastructure-aws", "Le cloud et l'infrastructure mondiale d'AWS",
             "IaaS, PaaS, SaaS, responsabilité partagée, régions, zones de disponibilité et ARN.", M1_L1, 40),
            ("compte-securite-et-couts", "Sécuriser son compte et maîtriser les coûts",
             "Compte racine, MFA, console, budgets, alertes, étiquettes et arrêt des ressources.", M1_L2, 40),
            ("iam-identites", "IAM : utilisateurs, groupes et rôles",
             "Identités, rôles et identifiants temporaires, IAM Identity Center, moindre privilège.", M1_L3, 40),
        ],
        "quiz": ("Quiz — Fondamentaux du cloud AWS", QUIZ_M1),
    },
    {
        "position": 2,
        "title": "Politiques, outils et réseau",
        "description": "Écrire des politiques IAM, utiliser l'AWS CLI et ses profils, concevoir un VPC.",
        "status": "published",
        "lessons": [
            ("politiques-iam", "Écrire des politiques IAM",
             "Structure JSON, évaluation des requêtes, conditions, variables et vérification.", M2_L1, 45),
            ("aws-cli-et-acces-temporaires", "AWS CLI, profils et accès temporaires",
             "Commandes, profils, IAM Identity Center, STS assume-role, --query et --output.", M2_L2, 40),
            ("vpc", "Le réseau avec Amazon VPC",
             "CIDR, sous-réseaux publics et privés, tables de routage, passerelles Internet et NAT, filtrage.", M2_L3, 45),
        ],
        "quiz": ("Quiz — Politiques, outils et réseau", QUIZ_M2),
    },
    {
        "position": 3,
        "title": "Calcul, haute disponibilité et stockage",
        "description": "Lancer des instances EC2 avec EBS, les rendre hautement disponibles et stocker des objets dans S3.",
        "status": "published",
        "lessons": [
            ("ec2-et-ebs", "Amazon EC2 et les volumes EBS",
             "Types d'instances, AMI, paires de clés, groupes de sécurité, données utilisateur et EBS.", _m35.M3_L1, 45),
            ("haute-disponibilite", "Équilibreur de charge et Auto Scaling",
             "Application Load Balancer, groupes cibles, contrôles de santé, modèles de lancement, Auto Scaling.", _m35.M3_L2, 40),
            ("s3", "Le stockage d'objets avec Amazon S3",
             "Compartiments, objets, classes de stockage, chiffrement, blocage de l'accès public, URL présignées.", _m35.M3_L3, 45),
        ],
        "quiz": ("Quiz — Calcul, haute disponibilité et stockage", _m35.QUIZ_M3),
    },
    {
        "position": 4,
        "title": "Bases de données, serverless et conteneurs",
        "description": "Bases managées RDS et DynamoDB, secrets, fonctions Lambda avec API Gateway, conteneurs sur ECR, ECS et EKS.",
        "status": "published",
        "lessons": [
            ("bases-de-donnees-managees", "Bases de données managées : RDS et DynamoDB",
             "RDS Multi-AZ, sauvegardes, réplicas, DynamoDB, clés de partition et Secrets Manager.", _m35.M4_L1, 40),
            ("lambda-et-api-gateway", "Serverless avec Lambda et API Gateway",
             "Fonctions, événements, rôle d'exécution, API HTTP et test local d'un gestionnaire.", _m35.M4_L2, 40),
            ("conteneurs", "Les conteneurs sur AWS : ECR, ECS, Fargate et EKS",
             "Registre d'images, définitions de tâches, services, Fargate et aperçu d'EKS.", _m35.M4_L3, 35),
        ],
        "quiz": ("Quiz — Bases de données, serverless et conteneurs", _m35.QUIZ_M4),
    },
    {
        "position": 5,
        "title": "Exploiter, sécuriser et automatiser",
        "description": "Surveiller avec CloudWatch, auditer avec CloudTrail, chiffrer avec KMS, décrire l'infrastructure avec CloudFormation, puis mini-projet.",
        "status": "published",
        "lessons": [
            ("surveiller-auditer-chiffrer", "Surveiller, auditer et chiffrer : CloudWatch, CloudTrail et KMS",
             "Métriques, journaux, alarmes, traces d'audit et clés de chiffrement.", _m35.M5_L1, 45),
            ("cloudformation", "L'infrastructure as code avec CloudFormation",
             "Modèles, piles, fonctions intrinsèques, jeux de modifications ; présentation de Terraform.", _m35.M5_L2, 45),
            ("mini-projet-trois-niveaux", "Mini-projet : une application web à trois niveaux",
             "Architecture, politiques IAM minimales, modèle CloudFormation, checklist de coûts et de sécurité.", _m35.M5_L3, 50),
        ],
        "quiz": ("Quiz — Exploiter, sécuriser et automatiser", _m35.QUIZ_M5),
    },
]
