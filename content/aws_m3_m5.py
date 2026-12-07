"""Formation « AWS » : leçons des modules 3 à 5 et leurs quiz (importés par content/aws.py).

Aucune commande n'a été exécutée contre AWS : les sorties de la CLI sont des exemples illustratifs
(compte fictif 123456789012), signalés comme tels. Les documents JSON et YAML ont été validés
localement (syntaxe et cohérence) ; les blocs Python suivis d'un bloc ```text ont été exécutés.
"""

# ---------------------------------------------------------------------------
# Module 3 — Calcul, haute disponibilité et stockage
# ---------------------------------------------------------------------------
M3_L1 = r"""
## Amazon EC2 : des machines virtuelles à la demande

**Amazon EC2** (*Elastic Compute Cloud*) fournit des **instances**, c'est-à-dire des machines virtuelles que vous lancez en quelques minutes et payez pendant qu'elles fonctionnent. C'est le service IaaS par excellence : vous choisissez le système d'exploitation, vous l'administrez, vous y installez votre application.

Pour lancer une instance, il faut prendre six décisions :

| Décision | Question |
|---|---|
| **AMI** | Quel système et quels logiciels au démarrage ? |
| **Type d'instance** | Combien de processeurs virtuels et de mémoire ? |
| **Réseau** | Quel VPC, quel sous-réseau (donc quelle zone), IP publique ou non ? |
| **Groupes de sécurité** | Quel trafic entrant autoriser ? |
| **Accès** | Paire de clés SSH, ou Session Manager sans port ouvert ? |
| **Stockage** | Quelle taille et quel type de volume EBS ? |

## Les AMI

Une **AMI** (*Amazon Machine Image*) est le modèle à partir duquel l'instance démarre : système d'exploitation, configuration, éventuellement logiciels préinstallés. Il en existe plusieurs sources :

- les AMI fournies par AWS (Amazon Linux) et par les éditeurs de distributions (Ubuntu, Debian, Red Hat, Windows Server…) ;
- les AMI de l'**AWS Marketplace**, proposées par des éditeurs (parfois payantes) ;
- **vos propres AMI**, créées à partir d'une instance configurée (pratique pour démarrer vite des serveurs identiques).

Une AMI est **régionale** : son identifiant (`ami-0123…`) change d'une région à l'autre et au fil des mises à jour. Plutôt que de coder un identifiant en dur, on peut interroger les **paramètres publics de Systems Manager**, que AWS tient à jour pour Amazon Linux :

```bash
aws ssm get-parameter \
  --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
  --query Parameter.Value --output text
```

> Méfiez-vous des AMI communautaires d'origine inconnue : elles peuvent contenir des logiciels malveillants. Préférez les éditeurs vérifiés.

## Les types d'instances

Un type d'instance combine une **famille** (l'équilibre processeur/mémoire/stockage/réseau) et une **taille**. Les noms suivent un schéma du genre `famille + génération + options . taille`, par exemple `m7g.large` : famille M, 7e génération, option `g` (processeur AWS Graviton, architecture ARM), taille `large`. Les noms précis évoluent à chaque génération ; retenez la logique plutôt que les noms.

| Famille (lettres courantes) | Usage typique |
|---|---|
| Usage général (M, T) | Serveurs web, applications d'entreprise ; les T sont « à performance extensible » (des crédits processeur permettent des pointes ponctuelles) |
| Optimisée calcul (C) | Calcul intensif, encodage, serveurs de jeux |
| Optimisée mémoire (R, X) | Bases de données en mémoire, caches, analyses |
| Optimisée stockage (I, D) | Fort débit disque local |
| Calcul accéléré (P, G, et d'autres) | GPU et accélérateurs : apprentissage automatique, rendu graphique |

Méthode : commencez petit, mesurez avec CloudWatch (module 5), puis ajustez. Changer de type ne demande qu'un arrêt et un redémarrage de l'instance (avec quelques contraintes de compatibilité, par exemple l'architecture du processeur).

Les **options d'achat** influencent le coût, sans changer la machine : à la demande (*On-Demand*), engagements (*Savings Plans*, instances réservées) pour les charges stables, et **instances Spot** (capacité inutilisée, nettement moins chère, mais qu'AWS peut reprendre avec un court préavis) pour les traitements interruptibles.

## Les paires de clés et l'accès aux instances

Pour une instance Linux, une **paire de clés** permet la connexion SSH : AWS conserve la **clé publique** et l'injecte dans l'instance ; vous téléchargez une seule fois la **clé privée**.

```bash
aws ec2 create-key-pair --key-name smk-notes-cle --key-type ed25519 \
  --query KeyMaterial --output text > smk-notes-cle.pem
chmod 400 smk-notes-cle.pem
ssh -i smk-notes-cle.pem ec2-user@<adresse-ip-publique>
```

Le nom d'utilisateur dépend de l'AMI (`ec2-user` pour Amazon Linux, `ubuntu` pour Ubuntu). Perdre la clé privée, c'est perdre l'accès SSH ; la divulguer, c'est donner l'accès.

Une alternative recommandée : **AWS Systems Manager Session Manager**. L'agent SSM (préinstallé sur Amazon Linux) ouvre une session depuis la console ou la CLI, **sans port 22 ouvert, sans clé SSH et sans IP publique**, avec des accès contrôlés par IAM et journalisés. L'instance a seulement besoin d'un rôle comportant la politique gérée `AmazonSSMManagedInstanceCore` et d'un chemin réseau vers le service (NAT ou points de terminaison de VPC).

```bash
aws ssm start-session --target i-0abc123def4567890
```

## Lancer une instance depuis la CLI

```bash
aws ec2 run-instances \
  --image-id resolve:ssm:/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
  --instance-type t3.micro \
  --subnet-id subnet-0aaa1111bbbb22223 \
  --security-group-ids sg-0123456789abcdef0 \
  --iam-instance-profile Name=smk-notes-app \
  --metadata-options HttpTokens=required \
  --user-data file://demarrage.sh \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Projet,Value=smk-notes},{Key=Environnement,Value=dev}]'
```

*(Identifiants fictifs ; `t3.micro` est un exemple de petit type, vérifiez les types disponibles dans votre région.)*

- `--iam-instance-profile` attache le **rôle** de l'application (leçon IAM) : le code obtient des identifiants temporaires, sans clé stockée.
- `HttpTokens=required` impose **IMDSv2**, la version protégée du service de métadonnées de l'instance, qui complique le vol d'identifiants par une faille de type SSRF.
- `--user-data` fournit les **données utilisateur** : un script exécuté au premier démarrage.

Exemple de `demarrage.sh` :

```bash
#!/bin/bash
dnf -y update
dnf -y install nginx
echo "<h1>SMK Notes - $(hostname)</h1>" > /usr/share/nginx/html/index.html
systemctl enable --now nginx
```

Le cycle de vie d'une instance : `pending` → `running` → (`stopping` → `stopped` → `pending` → `running`) → `shutting-down` → `terminated`. Une instance **résiliée** (*terminated*) disparaît définitivement. Activez la **protection contre la résiliation** sur les instances importantes.

## Les groupes de sécurité d'une instance

Vu au module 2 : un groupe de sécurité est un pare-feu avec état, attaché à l'interface réseau. Pour un serveur web de test public :

```bash
aws ec2 authorize-security-group-ingress \
  --group-id sg-0123456789abcdef0 \
  --protocol tcp --port 80 --cidr 0.0.0.0/0
```

> N'ouvrez jamais SSH (22) ou RDP (3389) à `0.0.0.0/0`. Des robots balaient en permanence Internet à la recherche de ces ports. Utilisez Session Manager, ou limitez la source à votre adresse IP.

## Le stockage : Amazon EBS et stockage d'instance

Un **volume EBS** (*Elastic Block Store*) est un disque réseau attaché à une instance. Ses propriétés essentielles :

- il vit dans **une zone de disponibilité** et ne peut être attaché qu'à une instance de cette zone ;
- il **persiste** indépendamment de l'instance : on peut le détacher et le rattacher ailleurs dans la même zone ;
- on peut l'agrandir et changer son type sans le recréer ;
- il se sauvegarde par **instantanés** (*snapshots*), incrémentaux, stockés de façon durable au niveau de la région ; un instantané peut être copié dans une autre région et servir à créer un nouveau volume dans n'importe quelle zone.

| Catégorie | Exemples de types | Usage |
|---|---|---|
| SSD usage général | gp3, gp2 | Volume racine, la plupart des applications |
| SSD IOPS provisionnées | io2, io1 | Bases de données exigeantes |
| HDD | st1 (débit), sc1 (froid) | Gros fichiers lus séquentiellement, archives |

Le volume racine est, par défaut, supprimé avec l'instance ; un volume attaché ensuite ne l'est pas par défaut. Vérifiez l'attribut `DeleteOnTermination` pour éviter les volumes orphelins facturés.

Le **stockage d'instance** (*instance store*), disponible sur certains types, est un disque physiquement attaché à l'hôte : très rapide, mais **éphémère**. Son contenu est perdu à l'arrêt ou à la résiliation de l'instance. On l'utilise pour des caches ou des données temporaires.

> Chiffrement : activez le **chiffrement par défaut des volumes EBS** dans les paramètres EC2 de chaque région utilisée. Les nouveaux volumes et instantanés seront chiffrés avec une clé KMS (module 5), sans changement pour l'application.

## À retenir

- Une instance EC2 se définit par une **AMI**, un **type d'instance**, un **sous-réseau**, des **groupes de sécurité**, un **mode d'accès** et des **volumes**.
- Les types d'instances se regroupent par famille (usage général, calcul, mémoire, stockage, accéléré) ; commencez petit et ajustez après mesure.
- Préférez **Session Manager** à SSH ouvert ; si vous utilisez une paire de clés, protégez la clé privée et limitez le port 22.
- Attachez un **rôle** via un profil d'instance, imposez **IMDSv2**, automatisez la configuration avec les **données utilisateur**.
- Un volume **EBS** est persistant, lié à une zone, sauvegardé par instantanés ; le **stockage d'instance** est éphémère.

## Exercices

### Exercice 1 — Diagnostiquer une connexion impossible

Une instance Amazon Linux est dans un sous-réseau public, avec une IP publique. `ssh -i cle.pem ubuntu@<ip>` échoue avec « Permission denied (publickey) ». Le groupe de sécurité autorise le port 22 depuis votre IP. Quelle est la cause la plus probable ?

```solution-text
Le nom d'utilisateur : sur Amazon Linux, il s'agit de ec2-user, pas ubuntu. Le message
« Permission denied (publickey) » montre que la connexion réseau fonctionne (sinon on aurait un
délai dépassé) : c'est l'authentification qui échoue. Autres causes possibles : mauvaise clé
privée (paire différente) ou droits trop ouverts sur le fichier .pem (chmod 400).
```

### Exercice 2 — Choisir le stockage

Associez chaque besoin à EBS gp3, EBS io2, stockage d'instance ou instantané EBS : (a) volume racine d'un serveur web ; (b) cache temporaire très rapide, reconstructible ; (c) sauvegarde quotidienne d'un volume de données ; (d) base de données transactionnelle très exigeante en entrées/sorties, installée sur EC2.

```solution-text
(a) EBS gp3 : SSD usage général, persistant.
(b) Stockage d'instance : très rapide, mais éphémère, acceptable car le cache se reconstruit.
(c) Instantané EBS : sauvegarde incrémentale durable, restaurable dans n'importe quelle zone.
(d) EBS io2 : IOPS provisionnées pour les charges transactionnelles exigeantes
    (ou mieux, envisager une base managée RDS, module 4).
```

### Exercice 3 — Une instance sans port ouvert

Vous voulez administrer une instance placée dans un sous-réseau privé, sans IP publique ni port 22 ouvert. Que faut-il mettre en place ?

```solution-text
Session Manager (AWS Systems Manager) :
- un rôle attaché à l'instance (profil d'instance) avec la politique AmazonSSMManagedInstanceCore ;
- l'agent SSM sur l'instance (préinstallé sur Amazon Linux) ;
- un chemin réseau vers le service : passerelle NAT, ou points de terminaison de VPC pour SSM ;
- une permission IAM pour l'administrateur (ssm:StartSession sur cette instance).
Connexion : aws ssm start-session --target <id-instance>. Les sessions sont journalisables.
```
"""

M3_L2 = r"""
## Le problème du serveur unique

Une seule instance EC2, c'est un **point de défaillance unique** : si elle plante, si sa zone de disponibilité subit une panne ou si le trafic dépasse sa capacité, l'application devient indisponible. La **haute disponibilité** repose sur trois idées :

1. **Plusieurs instances**, réparties sur **plusieurs zones de disponibilité** ;
2. un **équilibreur de charge** devant elles, qui n'envoie le trafic qu'aux instances en bonne santé ;
3. un **groupe d'Auto Scaling** qui remplace les instances défaillantes et ajuste leur nombre à la charge.

```text
                 Internet
                    |
        [ Application Load Balancer ]   (sous-réseaux publics, zones a et b)
            /                  \
   [ instance zone a ]   [ instance zone b ]   (sous-réseaux privés)
            \                  /
         groupe d'Auto Scaling (min 2, max 4)
```

## Elastic Load Balancing

**Elastic Load Balancing** (ELB) propose plusieurs types d'équilibreurs, tous managés et redondants :

| Type | Couche | Usage |
|---|---|---|
| **Application Load Balancer** (ALB) | 7 (HTTP/HTTPS) | Sites et API web : routage selon le chemin (`/api/*`), l'en-tête `Host`, redirection HTTP → HTTPS, terminaison TLS |
| **Network Load Balancer** (NLB) | 4 (TCP, UDP, TLS) | Très hautes performances, protocoles non HTTP, adresses IP fixes par zone |
| **Gateway Load Balancer** | 3 | Insertion d'appliances réseau (pare-feu, inspection) |

Pour SMK Notes, application web, on choisit un **ALB**. Ses composants :

- l'**équilibreur** lui-même, placé dans au moins deux **sous-réseaux publics** de zones différentes, avec le groupe de sécurité `sg-alb` ;
- un ou plusieurs **écouteurs** (*listeners*) : un port et un protocole (HTTPS 443, HTTP 80) et des **règles** qui décident où envoyer la requête ;
- des **groupes cibles** (*target groups*) : l'ensemble des instances (ou adresses IP, ou fonctions Lambda) qui reçoivent le trafic, avec leur port et leur **contrôle de santé**.

### Les contrôles de santé

L'équilibreur interroge régulièrement chaque cible, par exemple `GET /sante` sur le port 8080. Une cible qui échoue plusieurs fois de suite est marquée **non saine** (*unhealthy*) et ne reçoit plus de trafic ; elle redevient saine après plusieurs réussites consécutives. Les seuils, l'intervalle et les codes HTTP attendus sont configurables.

> Prévoyez dans l'application une route de santé **légère** : elle vérifie que le processus répond (et éventuellement qu'une dépendance essentielle est joignable) sans faire de traitement coûteux.

Quand une instance est retirée du groupe cible, l'ALB attend la fin des requêtes en cours pendant un **délai de désenregistrement** (*deregistration delay*) avant de la couper : les utilisateurs ne voient pas d'erreur.

### HTTPS

Pour servir HTTPS, on attache à l'écouteur 443 un **certificat** obtenu auprès d'**AWS Certificate Manager** (ACM) pour votre nom de domaine. L'écouteur 80 se contente alors de **rediriger** vers HTTPS. Le trafic entre l'ALB et les instances peut rester en HTTP dans le VPC, ou être chiffré lui aussi selon vos exigences.

## Les groupes d'Auto Scaling

Un **groupe d'Auto Scaling** (*Auto Scaling group*, ASG) maintient un nombre d'instances entre un **minimum** et un **maximum**, autour d'une **capacité souhaitée** (*desired capacity*).

| Paramètre | SMK Notes | Effet |
|---|---|---|
| Minimum | 2 | Jamais moins de deux instances (une par zone) |
| Capacité souhaitée | 2 | Nombre visé à l'instant présent |
| Maximum | 4 | Plafond, qui borne aussi le coût |
| Sous-réseaux | prive-a, prive-b | L'ASG répartit les instances entre les zones |
| Type de contrôle de santé | ELB | Une instance jugée non saine par l'ALB est remplacée |

### Le modèle de lancement

L'ASG crée les instances à partir d'un **modèle de lancement** (*launch template*) qui reprend tout ce que vous passiez à `run-instances` : AMI, type, groupes de sécurité, profil d'instance, IMDSv2, données utilisateur, étiquettes. Les modèles sont **versionnés** : pour déployer une nouvelle AMI, on crée une nouvelle version, puis on lance une **actualisation des instances** (*instance refresh*) qui remplace progressivement les anciennes.

```bash
aws autoscaling create-auto-scaling-group \
  --auto-scaling-group-name smk-notes-asg \
  --launch-template LaunchTemplateName=smk-notes-lt,Version='$Latest' \
  --min-size 2 --max-size 4 --desired-capacity 2 \
  --vpc-zone-identifier "subnet-0aaa1111bbbb22223,subnet-0ccc3333dddd44445" \
  --target-group-arns arn:aws:elasticloadbalancing:eu-west-3:123456789012:targetgroup/smk-notes-tg/0123456789abcdef \
  --health-check-type ELB --health-check-grace-period 120
```

*(Identifiants et ARN fictifs.)* Le **délai de grâce** laisse à une nouvelle instance le temps de démarrer avant que ses contrôles de santé ne comptent.

### Les politiques de mise à l'échelle

| Politique | Principe | Exemple |
|---|---|---|
| **Suivi de cible** (*target tracking*) | Vous fixez une valeur cible pour une métrique ; l'ASG ajoute ou retire des instances pour s'en approcher | Processeur moyen à 50 % |
| **Par paliers** (*step scaling*) | Des alarmes CloudWatch déclenchent des ajouts ou retraits selon l'ampleur du dépassement | +1 instance au-delà de 70 %, +2 au-delà de 85 % |
| **Planifiée** | Changement de capacité à heure fixe | Minimum à 4 en semaine de 8 h à 19 h |
| **Prédictive** | Anticipation à partir de l'historique | Trafic quotidien régulier |

Le suivi de cible est le plus simple et convient dans la plupart des cas. Fichier `cible-cpu.json` :

```json
{
  "TargetValue": 50.0,
  "PredefinedMetricSpecification": {
    "PredefinedMetricType": "ASGAverageCPUUtilization"
  }
}
```

```bash
aws autoscaling put-scaling-policy \
  --auto-scaling-group-name smk-notes-asg \
  --policy-name cpu-50 \
  --policy-type TargetTrackingScaling \
  --target-tracking-configuration file://cible-cpu.json
```

On peut aussi suivre le nombre de requêtes par cible de l'ALB (`ALBRequestCountPerTarget`), souvent plus représentatif pour une application web.

## Concevoir des instances jetables

Avec l'Auto Scaling, une instance peut être créée ou supprimée à tout moment. L'application doit donc être **sans état** (*stateless*) :

- pas de fichiers importants sur le disque local : les fichiers téléversés vont dans **S3** ;
- pas de sessions en mémoire locale : elles vont dans la base, dans un cache partagé (ElastiCache) ou dans un jeton signé ;
- la configuration vient des **données utilisateur**, de Parameter Store ou de Secrets Manager, pas d'une modification manuelle.

> Une règle simple : si vous vous êtes connecté en SSH pour corriger une instance à la main, cette correction disparaîtra à la prochaine création d'instance. Corrigez le modèle de lancement ou l'AMI.

## Tester la haute disponibilité

1. Résiliez volontairement une instance : l'ALB arrête de lui envoyer du trafic, l'ASG en lance une nouvelle.
2. Générez de la charge (en environnement de test) : observez l'ASG augmenter la capacité, puis la réduire.
3. Simulez la perte d'une zone en retirant temporairement un sous-réseau du groupe : l'application doit continuer à répondre.

## À retenir

- La haute disponibilité combine **plusieurs instances**, **plusieurs zones**, un **équilibreur de charge** et un **groupe d'Auto Scaling**.
- L'**ALB** (couche 7) route HTTP/HTTPS vers des **groupes cibles** et n'envoie du trafic qu'aux cibles qui réussissent leurs **contrôles de santé**.
- L'**ASG** maintient la capacité entre un minimum et un maximum, remplace les instances non saines et s'appuie sur un **modèle de lancement** versionné.
- La politique de **suivi de cible** (par exemple processeur moyen à 50 %) est la plus simple.
- Les instances doivent être **sans état** : fichiers dans S3, sessions et données dans des services partagés.

## Exercices

### Exercice 1 — ALB ou NLB ?

Choisissez le type d'équilibreur : (a) une API REST avec routage `/v1/*` et `/v2/*` vers deux groupes de serveurs ; (b) un serveur de jeu en UDP ; (c) un site web qui doit rediriger HTTP vers HTTPS.

```solution-text
(a) ALB : le routage par chemin est une fonctionnalité de couche 7.
(b) NLB : l'ALB ne gère pas UDP ; le NLB travaille en couche 4 (TCP/UDP).
(c) ALB : il sait répondre par une redirection HTTP → HTTPS et terminer TLS avec un certificat ACM.
```

### Exercice 2 — Pourquoi l'instance est-elle remplacée en boucle ?

Après déploiement, l'ASG lance une instance, la marque non saine au bout de quelques minutes, la résilie et en relance une, sans fin. Le contrôle de santé de l'ALB vise `GET /sante` sur le port 8080. Citez trois causes possibles.

```solution-text
1. L'application n'écoute pas sur 8080 ou ne répond pas sur /sante (erreur dans les données
   utilisateur, service non démarré, mauvais chemin).
2. Le groupe de sécurité des instances n'autorise pas le port 8080 depuis le groupe de l'ALB.
3. Le délai de grâce est trop court : l'instance est évaluée avant la fin de son installation.
Diagnostic : état des cibles dans le groupe cible (motif de l'échec), journaux de l'instance
(Session Manager, CloudWatch Logs), puis correction du modèle de lancement.
```

### Exercice 3 — Dimensionner un groupe

SMK Notes doit survivre à la perte d'une zone (deux zones utilisées) tout en servant le trafic normal, qui exige deux instances. Le pic de rentrée exige quatre instances. Proposez minimum, capacité souhaitée et maximum.

```solution-text
Si une zone tombe, il doit rester au moins deux instances dans l'autre : il faut donc quatre
instances au total en temps normal (deux par zone). Minimum 4, capacité souhaitée 4, maximum 8
pour absorber le pic même après la perte d'une zone. C'est plus coûteux qu'un minimum de 2 :
c'est un choix entre disponibilité et coût, à faire avec le métier. Avec un minimum de 2, la
perte d'une zone laisse une seule instance le temps que l'ASG en relance.
```
"""

M3_L3 = r"""
## Amazon S3 : un stockage d'objets

**Amazon S3** (*Simple Storage Service*) stocke des **objets** (fichiers de toute nature : images, PDF, sauvegardes, journaux, sites statiques) dans des **compartiments** (*buckets*). Ce n'est pas un disque que l'on monte comme un volume EBS : on y accède par des requêtes HTTP (via la console, la CLI, les SDK), en déposant et en lisant des objets entiers. S3 est conçu pour une très grande durabilité, en répliquant les données sur plusieurs zones de disponibilité de la région (sauf pour les classes « une zone »).

| Notion | Description |
|---|---|
| **Compartiment** | Conteneur d'objets, créé dans une région. Son nom doit être unique au niveau mondial (dans la partition AWS), en minuscules, sans espaces. |
| **Objet** | Les données, plus des métadonnées (type de contenu, étiquettes…). Taille maximale d'un objet : 5 To d'après la documentation actuelle ; au-delà d'une certaine taille, l'envoi se fait en plusieurs parties (*multipart upload*). |
| **Clé** | Le nom complet de l'objet dans le compartiment, par exemple `rapports/2026/novembre.pdf`. |
| **Préfixe** | Le début d'une clé (`rapports/2026/`), utilisé pour ranger et filtrer. |

## Il n'y a pas vraiment de dossiers

S3 est un espace **plat** : `rapports/2026/novembre.pdf` est une seule clé. La console affiche des « dossiers » en découpant les clés sur le caractère `/`, grâce au paramètre **délimiteur** de l'API de liste. Ce petit programme imite ce comportement :

```python
cles = [
    "index.html",
    "rapports/2026/novembre.pdf",
    "rapports/2026/decembre.pdf",
    "rapports/synthese.xlsx",
    "utilisateurs/amina/avatar.png",
]

def lister(cles, prefixe="", delimiteur="/"):
    objets, prefixes_communs = [], set()
    for cle in cles:
        if not cle.startswith(prefixe):
            continue
        reste = cle[len(prefixe):]
        if delimiteur in reste:
            prefixes_communs.add(prefixe + reste.split(delimiteur)[0] + delimiteur)
        else:
            objets.append(cle)
    return objets, sorted(prefixes_communs)

print(lister(cles))
print(lister(cles, prefixe="rapports/"))
```

```text
(['index.html'], ['rapports/', 'utilisateurs/'])
(['rapports/synthese.xlsx'], ['rapports/2026/'])
```

Les « dossiers » sont des **préfixes communs** calculés à la volée. Conséquence pratique : les permissions IAM et les règles de cycle de vie s'expriment par préfixe (`rapports/*`).

## Manipuler S3 avec la CLI

La commande `aws s3` offre des opérations de haut niveau, `aws s3api` donne accès à toute l'API.

```bash
aws s3 mb s3://smk-notes-fichiers-exemple --region eu-west-3
aws s3 cp rapport.pdf s3://smk-notes-fichiers-exemple/rapports/2026/novembre.pdf
aws s3 ls s3://smk-notes-fichiers-exemple/rapports/ --recursive
aws s3 sync ./site s3://smk-notes-fichiers-exemple/site/ --delete
aws s3 rm s3://smk-notes-fichiers-exemple/rapports/ --recursive
```

`sync` ne copie que les différences ; avec `--delete`, il supprime aussi côté S3 ce qui n'existe plus localement. Relisez toujours une commande `--delete` ou `--recursive` avant de la lancer (l'option `--dryrun` affiche ce qui serait fait).

## Les classes de stockage

Chaque objet a une **classe de stockage**, qui arbitre entre coût de stockage, coût d'accès et délai de récupération. Les principales :

| Classe | Pour quelles données ? |
|---|---|
| S3 Standard | Données fréquemment consultées (valeur par défaut) |
| S3 Intelligent-Tiering | Accès imprévisible : S3 déplace automatiquement les objets entre niveaux selon leur usage |
| S3 Standard-IA (*Infrequent Access*) | Rarement lues mais à récupérer immédiatement ; frais de récupération et durée minimale facturée |
| S3 One Zone-IA | Comme Standard-IA, mais dans une seule zone : pour des données reproductibles |
| S3 Glacier Instant Retrieval | Archives consultées rarement, mais à lire en millisecondes |
| S3 Glacier Flexible Retrieval | Archives ; récupération en minutes ou en heures |
| S3 Glacier Deep Archive | Archivage à long terme le moins coûteux ; récupération en heures |

Les écarts de prix sont importants, mais les classes « froides » ajoutent des frais de récupération et des durées minimales de stockage : consultez la page de tarification avant de choisir.

### Les règles de cycle de vie

Une **règle de cycle de vie** fait évoluer automatiquement les objets : transition vers une classe moins chère, puis suppression. Exemple pour les rapports de SMK Notes (`cycle-de-vie.json`) :

```json
{
  "Rules": [
    {
      "ID": "archiver-rapports",
      "Status": "Enabled",
      "Filter": { "Prefix": "rapports/" },
      "Transitions": [
        { "Days": 30, "StorageClass": "STANDARD_IA" },
        { "Days": 180, "StorageClass": "GLACIER" }
      ],
      "Expiration": { "Days": 730 }
    }
  ]
}
```

```bash
aws s3api put-bucket-lifecycle-configuration \
  --bucket smk-notes-fichiers-exemple \
  --lifecycle-configuration file://cycle-de-vie.json
```

(`GLACIER` est le nom technique de la classe Glacier Flexible Retrieval.)

## Gestion des versions

Avec la **gestion des versions** (*versioning*) activée, chaque écrasement ou suppression conserve l'ancienne version : on peut restaurer un fichier supprimé ou écrasé par erreur. Les anciennes versions sont facturées : combinez avec une règle de cycle de vie qui expire les versions non courantes au bout de quelques semaines.

```bash
aws s3api put-bucket-versioning --bucket smk-notes-fichiers-exemple \
  --versioning-configuration Status=Enabled
```

## Sécuriser un compartiment

### Bloquer l'accès public

Le **blocage de l'accès public** (*Block Public Access*) empêche, au niveau du compartiment ou du compte entier, toute politique ou liste de contrôle d'accès de rendre des objets publics. Il est activé par défaut sur les nouveaux compartiments ; gardez-le activé, et activez-le aussi au niveau du compte.

```bash
aws s3api put-public-access-block --bucket smk-notes-fichiers-exemple \
  --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

Pour publier un site statique, la bonne pratique n'est pas de rendre le compartiment public, mais de le servir via **CloudFront** avec un contrôle d'accès d'origine (OAC), le compartiment restant privé.

### Chiffrement

Tous les nouveaux objets sont chiffrés au repos par défaut avec des clés gérées par S3 (**SSE-S3**). Vous pouvez choisir **SSE-KMS** pour utiliser une clé KMS (module 5) : vous contrôlez alors qui peut utiliser la clé, et chaque utilisation est journalisée. En transit, imposez HTTPS avec une politique de compartiment :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "RefuserSansTLS",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::smk-notes-fichiers-exemple",
        "arn:aws:s3:::smk-notes-fichiers-exemple/*"
      ],
      "Condition": { "Bool": { "aws:SecureTransport": "false" } }
    }
  ]
}
```

C'est une politique **basée sur une ressource** : elle contient un `Principal`. Le `Deny` s'applique à toute requête non chiffrée, quelle que soit l'identité.

Enfin, les **ACL** (listes de contrôle d'accès, ancien mécanisme) sont désactivées par défaut sur les nouveaux compartiments (paramètre *Object Ownership* « propriétaire du compartiment imposé ») : gérez les accès uniquement par IAM et politiques de compartiment.

## Les URL présignées

Comment permettre à un utilisateur de SMK Notes de télécharger **un** fichier privé, sans lui donner d'accès AWS ? Avec une **URL présignée** : une URL qui contient une signature générée avec les identifiants de l'application, valable pour un objet, une opération et une durée limitée.

```bash
aws s3 presign s3://smk-notes-fichiers-exemple/rapports/2026/novembre.pdf --expires-in 600
```

```text
https://smk-notes-fichiers-exemple.s3.eu-west-3.amazonaws.com/rapports/2026/novembre.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=...&X-Amz-Date=...&X-Amz-Expires=600&X-Amz-SignedHeaders=host&X-Amz-Signature=...
```

*(Sortie illustrative, abrégée.)* Points importants :

- l'URL donne exactement les droits de l'identité qui l'a signée, pour cet objet et cette opération : si l'identité perd le droit, l'URL cesse de fonctionner ;
- elle expire au plus tard à la fin de la durée demandée, et aussi quand les identifiants temporaires qui l'ont signée expirent ;
- les SDK peuvent aussi générer des URL présignées pour **déposer** un fichier (`PUT`) : le navigateur envoie directement le fichier à S3, sans passer par vos serveurs ;
- traitez-la comme un secret le temps de sa validité : quiconque possède l'URL peut l'utiliser.

## À retenir

- S3 stocke des **objets** identifiés par une **clé** dans des **compartiments** au nom unique ; les « dossiers » ne sont que des **préfixes**.
- Les **classes de stockage** et les **règles de cycle de vie** optimisent le coût selon la fréquence d'accès.
- La **gestion des versions** protège contre les suppressions et écrasements accidentels.
- Gardez le **blocage de l'accès public** activé, chiffrez (SSE-S3 par défaut, SSE-KMS pour plus de contrôle) et imposez HTTPS.
- Les **URL présignées** donnent un accès temporaire à un objet précis sans rendre le compartiment public.

## Exercices

### Exercice 1 — Choisir une classe de stockage

Proposez une classe pour : (a) les images affichées sur la page d'accueil ; (b) les sauvegardes mensuelles de la base, gardées sept ans et presque jamais lues ; (c) des fichiers dont personne ne sait à quelle fréquence ils seront consultés ; (d) des miniatures d'images régénérables à partir des originaux.

```solution-text
(a) S3 Standard : accès fréquent.
(b) S3 Glacier Deep Archive : conservation longue, récupération rare et non urgente
    (avec une règle de cycle de vie qui expire après sept ans).
(c) S3 Intelligent-Tiering : S3 ajuste automatiquement le niveau d'accès.
(d) S3 One Zone-IA (si l'accès est peu fréquent) : la perte d'une zone n'est pas grave puisque
    les miniatures se régénèrent.
```

### Exercice 2 — Un lien de partage temporaire

Un client doit télécharger sa facture `factures/2026/F-0042.pdf` pendant une heure. Écrivez la commande et citez deux limites de cette solution.

```solution-bash
aws s3 presign s3://smk-notes-fichiers-exemple/factures/2026/F-0042.pdf --expires-in 3600
# Limites :
# - quiconque obtient le lien peut télécharger la facture pendant sa validité ;
# - si le lien a été signé avec des identifiants temporaires expirant avant une heure,
#   il cessera de fonctionner plus tôt ; si l'identité signataire perd le droit s3:GetObject,
#   le lien ne fonctionne plus non plus.
```

### Exercice 3 — Audit d'un compartiment

Un compartiment contient des pièces d'identité de clients. Les ACL rendent quelques objets publics, la gestion des versions est désactivée et rien n'impose HTTPS. Listez les corrections.

```solution-text
1. Activer le blocage de l'accès public (compartiment et compte) et désactiver les ACL
   (Object Ownership : propriétaire du compartiment imposé).
2. Vérifier la politique de compartiment et les accès IAM (moindre privilège).
3. Activer la gestion des versions, avec une règle d'expiration des anciennes versions.
4. Passer le chiffrement en SSE-KMS avec une clé dédiée pour contrôler et journaliser l'usage.
5. Ajouter une politique Deny si aws:SecureTransport = false.
6. Activer la journalisation des accès (CloudTrail data events ou journaux d'accès S3).
```
"""

# ---------------------------------------------------------------------------
# Module 4 — Bases de données, serverless et conteneurs
# ---------------------------------------------------------------------------
M4_L1 = r"""
## Pourquoi une base de données managée ?

Vous pourriez installer PostgreSQL sur une instance EC2. Il faudrait alors gérer vous-même l'installation, les correctifs, les sauvegardes, la réplication, la bascule en cas de panne, la surveillance du disque… Une **base managée** confie ces tâches à AWS : vous gardez la maîtrise du schéma, des données, des accès et des paramètres, mais vous ne vous connectez jamais au serveur sous-jacent.

AWS propose de nombreuses bases managées. Cette leçon couvre les deux plus courantes :

| Service | Modèle | Usage typique |
|---|---|---|
| **Amazon RDS** | Relationnel (SQL) : PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, Db2 ; et **Amazon Aurora**, compatible MySQL et PostgreSQL | Applications métier, données structurées, transactions, jointures |
| **Amazon DynamoDB** | Clé-valeur et documents (NoSQL), serverless | Très fort volume, accès par clé, latence faible et régulière |

## Amazon RDS

### Les éléments d'une instance RDS

- **Moteur et version** : par exemple PostgreSQL dans une version majeure récente. AWS applique les mises à jour mineures (si vous l'autorisez) pendant la **fenêtre de maintenance** que vous choisissez.
- **Classe d'instance** : processeur et mémoire, sur le même principe que les types EC2 (les noms commencent par `db.`, par exemple `db.t4g.micro` pour une petite instance ; vérifiez les classes proposées pour votre moteur et votre région).
- **Stockage** : taille et type, avec l'option d'**augmentation automatique**.
- **Groupe de sous-réseaux de base de données** (*DB subnet group*) : les sous-réseaux, dans au moins deux zones, où RDS peut placer la base. Pour SMK Notes : `base-a` et `base-b`, privés.
- **Groupe de sécurité** : `sg-base`, qui n'accepte le port 5432 que depuis `sg-app`.
- **Accès public** : à laisser **désactivé**. La base n'a pas à être joignable depuis Internet.

### Haute disponibilité et lecture

| Fonction | Fonctionnement | À quoi ça sert |
|---|---|---|
| **Multi-AZ** | Une instance de secours dans une autre zone, alimentée par réplication **synchrone** ; bascule automatique en cas de panne, le point de terminaison DNS restant le même | **Disponibilité** (la secours ne sert pas les lectures dans le déploiement Multi-AZ classique à une instance de secours) |
| **Réplicas en lecture** | Copies alimentées par réplication **asynchrone**, éventuellement dans une autre région | **Performance en lecture** (rapports, tableaux de bord) et reprise après sinistre |

### Sauvegardes

- Les **sauvegardes automatiques** sont conservées pendant une période de rétention que vous fixez, et permettent la **restauration à un instant donné** (*point-in-time recovery*) dans cette période.
- Les **instantanés manuels** sont conservés jusqu'à leur suppression : faites-en un avant une opération risquée.
- Une restauration crée **une nouvelle instance** : l'application doit ensuite pointer vers son nouveau point de terminaison.

### Créer la base de SMK Notes

```bash
aws rds create-db-subnet-group \
  --db-subnet-group-name smk-notes-base \
  --db-subnet-group-description "Sous-réseaux privés de la base SMK Notes" \
  --subnet-ids subnet-0eee5555ffff66667 subnet-0ggg7777hhhh88889

aws rds create-db-instance \
  --db-instance-identifier smk-notes-db \
  --engine postgres \
  --db-instance-class db.t4g.micro \
  --allocated-storage 20 \
  --master-username smkadmin \
  --manage-master-user-password \
  --db-subnet-group-name smk-notes-base \
  --vpc-security-group-ids sg-0base0000000000001 \
  --no-publicly-accessible \
  --multi-az \
  --storage-encrypted \
  --backup-retention-period 7 \
  --deletion-protection \
  --tags Key=Projet,Value=smk-notes
```

*(Identifiants fictifs ; classe d'instance donnée à titre d'exemple.)* Remarquez `--manage-master-user-password` : aucun mot de passe n'apparaît dans la commande ni dans l'historique du terminal. RDS génère le mot de passe et le range dans **AWS Secrets Manager**.

> Multi-AZ augmente nettement le coût, puisqu'une instance de secours est facturée en plus. En développement, on s'en passe souvent ; en production, c'est la norme.

## AWS Secrets Manager

Un mot de passe de base de données ne doit **jamais** figurer dans le code, dans un fichier de configuration versionné ou dans les données utilisateur d'une instance. **AWS Secrets Manager** stocke les secrets chiffrés (avec KMS), contrôle leur accès par IAM, journalise chaque lecture dans CloudTrail et peut les faire **tourner** automatiquement (changer régulièrement le mot de passe, en mettant à jour la base et le secret ensemble).

L'application lit le secret au démarrage, avec les identifiants de son rôle :

```bash
aws secretsmanager get-secret-value --secret-id smk-notes/db --query SecretString --output text
```

```json
{"username": "smkadmin", "password": "exemple-fictif-ne-pas-utiliser"}
```

*(Sortie illustrative.)* La politique du rôle de l'application n'autorise que ce secret :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LireLeSecretDeLaBase",
      "Effect": "Allow",
      "Action": "secretsmanager:GetSecretValue",
      "Resource": "arn:aws:secretsmanager:eu-west-3:123456789012:secret:smk-notes/db-AbCdEf"
    }
  ]
}
```

Les ARN de secrets se terminent par six caractères aléatoires ajoutés par AWS. Pour des paramètres de configuration simples (non secrets ou peu sensibles), **Systems Manager Parameter Store** est une alternative.

## Amazon DynamoDB

DynamoDB est une base **NoSQL serverless** : pas d'instance à choisir, pas de serveur, pas de version à mettre à jour. Une **table** contient des **éléments** (*items*), sortes de documents JSON. Chaque élément est identifié par sa **clé primaire** :

- une **clé de partition** (*partition key*) seule ;
- ou une clé de partition et une **clé de tri** (*sort key*) : les éléments d'une même partition sont rangés par clé de tri.

Le point essentiel : **on conçoit la table à partir des requêtes** que l'application fera. Les requêtes efficaces (`Query`) ciblent une partition et, éventuellement, une plage de clés de tri. Parcourir toute la table (`Scan`) est lent et coûteux sur de gros volumes. Il n'y a pas de jointures.

Pour stocker des notes par équipe et les lister par date, on choisit `equipe` comme clé de partition et `note_id` (date + identifiant) comme clé de tri. Ce petit programme imite le fonctionnement d'une requête :

```python
table = {}

def put_item(item):
    table[(item["equipe"], item["note_id"])] = item

def query(equipe, prefixe=""):
    resultats = [item for (pk, sk), item in table.items()
                 if pk == equipe and sk.startswith(prefixe)]
    return sorted(resultats, key=lambda item: item["note_id"])

put_item({"equipe": "smk", "note_id": "2026-12-01#a1", "titre": "Réunion de lancement"})
put_item({"equipe": "smk", "note_id": "2026-11-28#b7", "titre": "Idées de formation"})
put_item({"equipe": "smk", "note_id": "2026-12-03#c2", "titre": "Budget AWS"})
put_item({"equipe": "exemplia", "note_id": "2026-12-02#d4", "titre": "Inventaire"})

for item in query("smk", prefixe="2026-12"):
    print(item["note_id"], "-", item["titre"])
print(len(query("smk")), "notes pour smk,", len(table), "éléments dans la table")
```

```text
2026-12-01#a1 - Réunion de lancement
2026-12-03#c2 - Budget AWS
3 notes pour smk, 4 éléments dans la table
```

Le même accès avec la CLI :

```bash
aws dynamodb create-table \
  --table-name smk-notes \
  --attribute-definitions AttributeName=equipe,AttributeType=S AttributeName=note_id,AttributeType=S \
  --key-schema AttributeName=equipe,KeyType=HASH AttributeName=note_id,KeyType=RANGE \
  --billing-mode PAY_PER_REQUEST

aws dynamodb query --table-name smk-notes \
  --key-condition-expression "equipe = :e AND begins_with(note_id, :mois)" \
  --expression-attribute-values '{":e": {"S": "smk"}, ":mois": {"S": "2026-12"}}'
```

Notions complémentaires :

- **Modes de capacité** : *à la demande* (facturation par requête, rien à prévoir) ou *provisionnée* (capacité réservée, éventuellement ajustée automatiquement).
- **Index secondaires globaux** (GSI) : interroger la table par un autre attribut.
- **Cohérence** : lectures à cohérence éventuelle par défaut, lectures fortement cohérentes sur demande.
- La taille d'un élément est limitée (400 Ko d'après la documentation actuelle) : les gros fichiers vont dans S3, l'élément ne garde que la clé de l'objet.

## RDS ou DynamoDB ?

| Critère | RDS | DynamoDB |
|---|---|---|
| Requêtes | SQL complet, jointures, requêtes ad hoc | Accès par clé, requêtes prévues à l'avance |
| Schéma | Défini par des tables et contraintes | Souple, seule la clé est imposée |
| Exploitation | Instance à dimensionner, fenêtre de maintenance | Serverless |
| Montée en charge | Verticale (classe plus grosse) et réplicas en lecture | Horizontale, automatique |

SMK Notes, avec ses utilisateurs, équipes, droits et rapports, est naturellement relationnelle : on retient **RDS PostgreSQL** pour le mini-projet.

## À retenir

- Une base **managée** délègue à AWS installation, correctifs, sauvegardes et bascule ; vous gérez schéma, données et accès.
- **RDS** : placez la base dans des **sous-réseaux privés**, sans accès public, avec un groupe de sécurité restreint ; **Multi-AZ** pour la disponibilité, **réplicas** pour la lecture.
- Sauvegardes automatiques avec **restauration à un instant donné** ; une restauration crée une nouvelle instance.
- **Secrets Manager** stocke et fait tourner les mots de passe ; `--manage-master-user-password` évite tout mot de passe en clair.
- **DynamoDB** : clé de partition (+ clé de tri), conception guidée par les requêtes, `Query` plutôt que `Scan`.

## Exercices

### Exercice 1 — Multi-AZ ou réplica ?

Pour chaque besoin, choisissez Multi-AZ, réplica en lecture, ou les deux : (a) l'application doit rester disponible si une zone tombe ; (b) les tableaux de bord de la direction ralentissent la base principale ; (c) un plan de reprise dans une autre région.

```solution-text
(a) Multi-AZ : bascule automatique vers l'instance de secours dans une autre zone.
(b) Réplica en lecture : les requêtes de reporting sont dirigées vers le réplica.
(c) Réplica en lecture inter-régions (que l'on peut promouvoir en base autonome), ou copie des
    instantanés dans l'autre région ; en production, on combine souvent Multi-AZ + réplica.
```

### Exercice 2 — Modéliser une table DynamoDB

Une application enregistre les connexions des utilisateurs et doit afficher « les connexions d'un utilisateur donné, des plus récentes aux plus anciennes ». Proposez la clé primaire.

```solution-text
Clé de partition : utilisateur_id. Clé de tri : horodatage de connexion au format ISO 8601
(par exemple 2026-12-06T14:03:00Z), qui se trie correctement comme une chaîne.
Requête : Query sur utilisateur_id avec ScanIndexForward = false pour obtenir l'ordre décroissant
(option --no-scan-index-forward dans la CLI), et une limite pour la pagination.
```

### Exercice 3 — Le mot de passe dans le dépôt

Un développeur a écrit le mot de passe de la base dans `config.py`, versionné dans Git. Que faites-vous ?

```solution-text
1. Considérer le mot de passe comme compromis : le changer immédiatement (rotation).
2. Le ranger dans Secrets Manager (ou utiliser le secret géré par RDS) et donner au rôle de
   l'application le seul droit secretsmanager:GetSecretValue sur ce secret.
3. Modifier le code pour lire le secret au démarrage, sans valeur en dur.
4. Nettoyer l'historique Git n'efface pas les copies existantes : la rotation est indispensable.
5. Ajouter un outil de détection de secrets dans la chaîne d'intégration continue.
```
"""

M4_L2 = r"""
## Le serverless : du code sans serveur à gérer

Avec EC2, vous louez des machines qui tournent en permanence, que vous administrez et dont vous payez le temps de fonctionnement, qu'elles travaillent ou non. Le modèle **serverless** (« sans serveur ») va plus loin : il y a bien des serveurs, mais vous ne les voyez jamais. Vous fournissez du code ; AWS l'exécute **en réponse à des événements**, ajuste automatiquement le nombre d'exécutions et facture à l'usage (nombre d'invocations et durée × mémoire).

Les briques serverless les plus courantes sur AWS : **AWS Lambda** (calcul), **Amazon API Gateway** (API HTTP), **DynamoDB** et **S3** (données), **Amazon SQS** et **Amazon EventBridge** (messages et événements).

## AWS Lambda

Une **fonction Lambda** se compose :

- d'un **code** et de ses dépendances, déployés sous forme d'archive ZIP ou d'**image de conteneur** ;
- d'un **environnement d'exécution** (*runtime*) : Python, Node.js, Java, .NET, Ruby, ou un environnement personnalisé (Go et Rust, par exemple, s'exécutent ainsi) ;
- d'un **gestionnaire** (*handler*) : la fonction appelée à chaque événement ;
- d'une **configuration** : mémoire (la puissance processeur augmente avec elle), délai d'expiration (au maximum 15 minutes d'après la documentation actuelle), variables d'environnement ;
- d'un **rôle d'exécution** IAM, qui définit ce que le code a le droit de faire.

Lambda convient bien aux traitements **courts et événementiels** : API, traitement de fichiers déposés dans S3, tâches planifiées, consommation de files de messages. Pour un calcul très long ou un service qui doit garder des connexions ouvertes en permanence, préférez des conteneurs ou EC2.

### Le gestionnaire et l'événement

En Python, le gestionnaire reçoit deux arguments : `event` (un dictionnaire décrivant l'événement, dont la forme dépend de la source) et `context` (informations sur l'exécution : temps restant, identifiant de requête…). Voici une petite API de SMK Notes, prévue pour une **API HTTP** d'API Gateway (format d'événement 2.0). L'intérêt de Lambda : ce code se **teste localement** en lui passant un événement fabriqué à la main.

```python
import json

NOTES = {"1": "Réunion de lancement", "2": "Budget AWS"}

def lambda_handler(event, context):
    methode = event["requestContext"]["http"]["method"]
    note_id = (event.get("pathParameters") or {}).get("id")
    if methode == "GET" and note_id in NOTES:
        return {"statusCode": 200,
                "headers": {"content-type": "application/json"},
                "body": json.dumps({"id": note_id, "titre": NOTES[note_id]}, ensure_ascii=False)}
    if methode == "GET":
        return {"statusCode": 404, "body": json.dumps({"erreur": "note introuvable"})}
    return {"statusCode": 405, "body": json.dumps({"erreur": "méthode non autorisée"}, ensure_ascii=False)}

def evenement(methode, note_id):
    return {"version": "2.0", "rawPath": f"/notes/{note_id}",
            "requestContext": {"http": {"method": methode}},
            "pathParameters": {"id": note_id}}

for methode, note_id in [("GET", "2"), ("GET", "9"), ("DELETE", "1")]:
    reponse = lambda_handler(evenement(methode, note_id), None)
    print(methode, note_id, "->", reponse["statusCode"], reponse["body"])
```

```text
GET 2 -> 200 {"id": "2", "titre": "Budget AWS"}
GET 9 -> 404 {"erreur": "note introuvable"}
DELETE 1 -> 405 {"erreur": "méthode non autorisée"}
```

L'événement fabriqué ne contient que les champs utilisés ; un véritable événement d'API HTTP en contient beaucoup d'autres (en-têtes, paramètres de requête, corps, informations sur l'appelant). La réponse suit le format attendu par API Gateway : `statusCode`, `headers`, `body` (une **chaîne**, d'où `json.dumps`).

> Le dictionnaire `NOTES` est défini en dehors du gestionnaire : il est créé une fois par environnement d'exécution et réutilisé tant que celui-ci reste « chaud ». C'est l'endroit idéal pour initialiser des clients de SDK ou des connexions. Mais ne comptez jamais sur cette mémoire pour stocker des données : un environnement peut disparaître à tout moment, et plusieurs s'exécutent en parallèle.

### Déployer et invoquer

```bash
zip fonction.zip app.py
aws lambda create-function \
  --function-name smk-notes-api \
  --runtime python3.13 \
  --handler app.lambda_handler \
  --role arn:aws:iam::123456789012:role/smk-notes-lambda \
  --zip-file fileb://fonction.zip \
  --timeout 10 --memory-size 256

aws lambda invoke --function-name smk-notes-api \
  --payload fileb://evenement.json reponse.json
```

*(ARN fictif ; vérifiez la liste des environnements d'exécution pris en charge, elle évolue avec les versions de Python.)*

Le rôle `smk-notes-lambda` a la politique d'approbation vue au module 1 (`lambda.amazonaws.com`) et, au minimum, le droit d'écrire ses journaux (politique gérée `AWSLambdaBasicExecutionRole`). Chaque fonction écrit dans le groupe de journaux CloudWatch `/aws/lambda/<nom-de-la-fonction>` : tout ce que le code affiche avec `print` s'y retrouve.

### Les sources d'événements

| Source | Exemple |
|---|---|
| API Gateway ou URL de fonction | Une requête HTTP appelle la fonction |
| S3 | Un fichier déposé déclenche la création d'une miniature |
| SQS | Les messages d'une file sont traités par lots |
| EventBridge | Une tâche planifiée chaque nuit, ou une réaction à un événement AWS |
| DynamoDB Streams | Une modification de table déclenche un traitement |

Selon la source, l'invocation est **synchrone** (l'appelant attend la réponse, comme API Gateway) ou **asynchrone** (l'événement est mis en file, avec nouvelles tentatives en cas d'erreur). Le code doit donc souvent être **idempotent** : traiter deux fois le même événement ne doit pas créer deux fois la même donnée.

### Points d'attention

- **Démarrage à froid** (*cold start*) : la première invocation d'un nouvel environnement est plus lente (chargement du code et de l'initialisation). Gardez le paquet léger.
- **Concurrence** : chaque requête simultanée occupe un environnement. Il existe une limite de concurrence par compte et par région ; une fonction très sollicitée peut saturer une base relationnelle, d'où des solutions comme **RDS Proxy**.
- **Accès au VPC** : une fonction peut être rattachée à des sous-réseaux privés pour joindre une base RDS ; elle n'a alors accès à Internet que via une passerelle NAT.
- **Secrets** : pas de mot de passe dans les variables d'environnement en clair ; lisez Secrets Manager.

## Amazon API Gateway

**API Gateway** expose des API HTTP managées devant Lambda (ou d'autres services). Il gère TLS, le routage, l'authentification, la limitation du débit (*throttling*), CORS et la journalisation. Trois types d'API :

| Type | Usage |
|---|---|
| **API HTTP** | Le plus simple, présenté par AWS comme le moins coûteux ; suffisant pour la plupart des API vers Lambda, avec autorisation JWT |
| **API REST** | Plus de fonctionnalités : clés d'API et plans d'utilisation, validation des requêtes, transformations, intégration avec AWS WAF… |
| **API WebSocket** | Communications bidirectionnelles (discussion en temps réel, notifications) |

Une **route** associe une méthode et un chemin (`GET /notes/{id}`) à une **intégration** (ici la fonction Lambda). L'intégration de type « proxy » transmet la requête entière à la fonction et renvoie sa réponse telle quelle. Les **étapes** (*stages*, par exemple `dev` et `prod`) publient des versions distinctes de l'API.

API Gateway doit avoir le droit d'invoquer la fonction. Ce droit est une **politique basée sur une ressource**, attachée à la fonction :

```bash
aws lambda add-permission \
  --function-name smk-notes-api \
  --statement-id api-gateway-invoke \
  --action lambda:InvokeFunction \
  --principal apigateway.amazonaws.com \
  --source-arn "arn:aws:execute-api:eu-west-3:123456789012:a1b2c3d4e5/*"
```

`--source-arn` limite l'autorisation à **votre** API (`a1b2c3d4e5` est un identifiant fictif) : sans lui, n'importe quelle API Gateway pourrait, en théorie, appeler la fonction si elle connaissait son ARN.

### Une architecture serverless complète

```text
Navigateur --HTTPS--> API Gateway (API HTTP, autorisation JWT)
                           |
                           v
                     Lambda smk-notes-api ----> DynamoDB (table smk-notes)
                           |
                           +----> S3 (pièces jointes, via URL présignées)
```

Aucun serveur à corriger, une montée en charge automatique et un coût faible quand l'application n'est pas sollicitée (le stockage reste facturé). En contrepartie : un modèle de programmation événementiel, des limites (durée, taille des événements) et une dépendance plus forte aux services AWS. Pour décrire ces architectures en code, AWS propose **AWS SAM** (*Serverless Application Model*), une extension de CloudFormation (module 5).

## À retenir

- Le **serverless** exécute du code en réponse à des événements, sans serveur à administrer, avec une facturation à l'usage.
- Une **fonction Lambda** = code + environnement d'exécution + gestionnaire + configuration (mémoire, délai maximal) + **rôle d'exécution**.
- Le gestionnaire reçoit `event` et `context` ; il se teste localement avec un événement fabriqué.
- **API Gateway** (API HTTP, REST ou WebSocket) route des requêtes vers Lambda ; la permission d'invocation est une politique basée sur la ressource, à restreindre avec `--source-arn`.
- Attention au démarrage à froid, à la concurrence (bases relationnelles) et à l'idempotence.

## Exercices

### Exercice 1 — Ajouter une route

Modifiez le gestionnaire pour que `GET` sans identifiant (événement sans `pathParameters`) renvoie la liste des notes sous la forme `{"notes": [...]}`, puis testez-le localement.

```solution-python
import json

NOTES = {"1": "Réunion de lancement", "2": "Budget AWS"}

def lambda_handler(event, context):
    methode = event["requestContext"]["http"]["method"]
    note_id = (event.get("pathParameters") or {}).get("id")
    if methode == "GET" and note_id is None:
        liste = [{"id": k, "titre": v} for k, v in NOTES.items()]
        return {"statusCode": 200, "body": json.dumps({"notes": liste}, ensure_ascii=False)}
    if methode == "GET" and note_id in NOTES:
        return {"statusCode": 200, "body": json.dumps({"id": note_id, "titre": NOTES[note_id]}, ensure_ascii=False)}
    if methode == "GET":
        return {"statusCode": 404, "body": json.dumps({"erreur": "note introuvable"})}
    return {"statusCode": 405, "body": json.dumps({"erreur": "méthode non autorisée"}, ensure_ascii=False)}

reponse = lambda_handler({"requestContext": {"http": {"method": "GET"}}}, None)
print(reponse["statusCode"], reponse["body"])
```

```text
200 {"notes": [{"id": "1", "titre": "Réunion de lancement"}, {"id": "2", "titre": "Budget AWS"}]}
```

### Exercice 2 — Lambda ou EC2 ?

Choisissez : (a) redimensionner chaque image déposée dans un compartiment ; (b) un traitement vidéo qui dure environ une heure ; (c) envoyer chaque nuit un récapitulatif par e-mail ; (d) un serveur de jeu qui garde des connexions TCP ouvertes en permanence.

```solution-text
(a) Lambda déclenchée par S3 : traitement court et événementiel.
(b) Pas Lambda (durée maximale de 15 minutes) : conteneur (ECS/Fargate, AWS Batch) ou EC2.
(c) Lambda planifiée par EventBridge.
(d) EC2 ou conteneurs : un service qui maintient des connexions longues ne correspond pas au
    modèle d'invocations courtes de Lambda.
```

### Exercice 3 — Politique du rôle d'exécution

La fonction `smk-notes-api` doit lire et écrire des éléments dans la table DynamoDB `smk-notes` (région eu-west-3, compte 123456789012). Écrivez la politique de permissions minimale à ajouter au rôle (en plus des droits de journalisation).

```solution-json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "TableSmkNotes",
      "Effect": "Allow",
      "Action": [
        "dynamodb:GetItem",
        "dynamodb:PutItem",
        "dynamodb:UpdateItem",
        "dynamodb:DeleteItem",
        "dynamodb:Query"
      ],
      "Resource": "arn:aws:dynamodb:eu-west-3:123456789012:table/smk-notes"
    }
  ]
}
```
"""

M4_L3 = r"""
## Pourquoi des conteneurs sur AWS ?

Un **conteneur** empaquette une application et toutes ses dépendances dans une **image**, qui s'exécute de la même façon sur le poste du développeur et en production (voir la formation Docker de SMK Academy). Sur AWS, trois services couvrent l'essentiel du besoin :

| Service | Rôle |
|---|---|
| **Amazon ECR** (*Elastic Container Registry*) | Registre privé où stocker vos images |
| **Amazon ECS** (*Elastic Container Service*) | Orchestrateur de conteneurs propre à AWS, simple à prendre en main |
| **Amazon EKS** (*Elastic Kubernetes Service*) | Kubernetes managé, pour les équipes qui utilisent l'écosystème Kubernetes |

Et pour faire tourner les conteneurs, deux modes :

- sur des **instances EC2** que vous gérez (capacité, correctifs, mise à l'échelle des machines) ;
- sur **AWS Fargate**, un moteur **serverless** : vous déclarez le processeur et la mémoire de chaque tâche, AWS fournit la capacité. Plus de machines à administrer.

## Amazon ECR : stocker les images

Un **dépôt** ECR contient les versions (étiquettes) d'une image. Créons celui de SMK Notes, avec analyse de vulnérabilités à l'envoi et étiquettes immuables (une étiquette `1.4.0` ne pourra pas être écrasée par une autre image) :

```bash
aws ecr create-repository --repository-name smk-notes \
  --image-scanning-configuration scanOnPush=true \
  --image-tag-mutability IMMUTABLE
```

Pour envoyer une image, Docker s'authentifie auprès d'ECR avec un mot de passe temporaire fourni par la CLI :

```bash
aws ecr get-login-password --region eu-west-3 \
  | docker login --username AWS --password-stdin 123456789012.dkr.ecr.eu-west-3.amazonaws.com

docker build -t smk-notes:1.4.0 .
docker tag smk-notes:1.4.0 123456789012.dkr.ecr.eu-west-3.amazonaws.com/smk-notes:1.4.0
docker push 123456789012.dkr.ecr.eu-west-3.amazonaws.com/smk-notes:1.4.0
```

*(Compte fictif.)* L'adresse du registre suit le schéma `<compte>.dkr.ecr.<région>.amazonaws.com`. Pensez à une **politique de cycle de vie** du dépôt pour supprimer les vieilles images : elles occupent du stockage facturé.

## Amazon ECS : les notions clés

| Notion | Description |
|---|---|
| **Cluster** | Regroupement logique où s'exécutent tâches et services |
| **Définition de tâche** (*task definition*) | La « recette » versionnée : images, processeur, mémoire, ports, variables, secrets, journaux, rôles |
| **Tâche** | Une exécution d'une définition de tâche (un ou plusieurs conteneurs lancés ensemble) |
| **Service** | Maintient un nombre voulu de tâches, les remplace si elles s'arrêtent, les enregistre auprès d'un équilibreur de charge, gère les déploiements progressifs |

### Une définition de tâche Fargate

```json
{
  "family": "smk-notes-web",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512",
  "executionRoleArn": "arn:aws:iam::123456789012:role/smk-notes-execution",
  "taskRoleArn": "arn:aws:iam::123456789012:role/smk-notes-tache",
  "containerDefinitions": [
    {
      "name": "web",
      "image": "123456789012.dkr.ecr.eu-west-3.amazonaws.com/smk-notes:1.4.0",
      "essential": true,
      "portMappings": [{ "containerPort": 8080, "protocol": "tcp" }],
      "environment": [{ "name": "APP_ENV", "value": "prod" }],
      "secrets": [
        {
          "name": "DB_SECRET",
          "valueFrom": "arn:aws:secretsmanager:eu-west-3:123456789012:secret:smk-notes/db-AbCdEf"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/smk-notes",
          "awslogs-region": "eu-west-3",
          "awslogs-stream-prefix": "web"
        }
      }
    }
  ]
}
```

Points à remarquer :

- `cpu` et `memory` s'expriment en unités ECS (`256` = un quart de processeur virtuel) et en Mio ; Fargate n'accepte que certaines combinaisons, listées dans la documentation.
- Le mode réseau `awsvpc`, obligatoire avec Fargate, donne à **chaque tâche sa propre interface réseau** dans vos sous-réseaux, avec ses groupes de sécurité : on applique exactement les règles vues au module 2.
- Les **secrets** sont injectés comme variables d'environnement au démarrage, depuis Secrets Manager : ils n'apparaissent pas dans la définition.
- Le pilote `awslogs` envoie la sortie des conteneurs vers CloudWatch Logs.

### Deux rôles à ne pas confondre

| Rôle | Utilisé par | Pour |
|---|---|---|
| **Rôle d'exécution de tâche** (`executionRoleArn`) | L'agent ECS / Fargate | Télécharger l'image depuis ECR, écrire les journaux, lire les secrets référencés |
| **Rôle de tâche** (`taskRoleArn`) | **Votre code** dans le conteneur | Appeler les services AWS (S3, DynamoDB…) avec des identifiants temporaires |

C'est l'équivalent, pour les conteneurs, du profil d'instance d'EC2 : aucune clé d'accès dans l'image.

### Créer un service derrière l'ALB

```bash
aws ecs register-task-definition --cli-input-json file://tache.json

aws ecs create-service \
  --cluster smk-notes \
  --service-name web \
  --task-definition smk-notes-web \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-0aaa1111bbbb22223,subnet-0ccc3333dddd44445],securityGroups=[sg-0app0000000000001],assignPublicIp=DISABLED}" \
  --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:eu-west-3:123456789012:targetgroup/smk-notes-ip/0123456789abcdef,containerName=web,containerPort=8080"
```

*(Identifiants fictifs.)* Avec `awsvpc`, le groupe cible de l'ALB doit être de type **ip** (et non instance). Le service répartit les tâches dans les deux sous-réseaux privés, donc sur deux zones. Pour déployer une nouvelle version : nouvelle révision de la définition de tâche, puis mise à jour du service ; ECS remplace progressivement les tâches et peut revenir en arrière si les nouvelles échouent (disjoncteur de déploiement). L'**Auto Scaling d'application** ajuste le nombre de tâches selon le processeur ou le nombre de requêtes, comme pour EC2.

## Amazon EKS en aperçu

**Kubernetes** est l'orchestrateur de conteneurs open source le plus répandu (pods, déploiements, services, Ingress…). **EKS** en fournit une version managée :

- AWS gère le **plan de contrôle** (serveur d'API, base etcd), réparti sur plusieurs zones ;
- vous choisissez où tournent les pods : **groupes de nœuds managés** (instances EC2), **Fargate**, ou des modes plus automatisés proposés par AWS ;
- vous pilotez le cluster avec les outils standard (`kubectl`, Helm), après avoir configuré l'accès :

```bash
aws eks update-kubeconfig --region eu-west-3 --name smk-cluster
kubectl get nodes
```

EKS s'intègre à IAM (des rôles IAM associés aux comptes de service Kubernetes), aux équilibreurs de charge et à CloudWatch. Le cluster lui-même est facturé en plus des ressources de calcul.

### ECS ou EKS ?

| Critère | ECS | EKS |
|---|---|---|
| Courbe d'apprentissage | Douce : concepts peu nombreux, intégrés à AWS | Plus raide : tout l'écosystème Kubernetes |
| Portabilité | Propre à AWS | Kubernetes fonctionne aussi ailleurs (autres clouds, sur site) |
| Écosystème | Outils AWS | Très riche (opérateurs, Helm, outils de la CNCF) |
| Cas typique | Petite équipe, applications web et tâches sur AWS | Équipe qui maîtrise déjà Kubernetes ou vise le multi-cloud |

Pour SMK Notes, petite équipe, ECS avec Fargate serait le choix naturel si l'application était conteneurisée. Le mini-projet utilise des instances EC2 pour réutiliser le module 3, mais l'architecture réseau serait identique.

## À retenir

- **ECR** stocke les images privées ; activez l'analyse à l'envoi, des étiquettes immuables et une politique de cycle de vie.
- **ECS** orchestre des **tâches** décrites par des **définitions de tâche** versionnées ; un **service** maintient le nombre de tâches et les relie à un équilibreur.
- **Fargate** exécute les conteneurs sans gérer de serveurs ; le mode `awsvpc` donne à chaque tâche son interface réseau et ses groupes de sécurité.
- Le **rôle d'exécution** sert à ECS (image, journaux, secrets), le **rôle de tâche** sert à votre code.
- **EKS** fournit Kubernetes managé : plus puissant et portable, mais plus complexe qu'ECS.

## Exercices

### Exercice 1 — Quel rôle corriger ?

Une tâche Fargate reste bloquée au démarrage avec une erreur indiquant qu'elle ne peut pas télécharger l'image depuis ECR. Une autre tâche démarre bien, mais l'application reçoit `AccessDenied` en lisant un objet S3. Quel rôle corriger dans chaque cas ?

```solution-text
1. Téléchargement de l'image impossible : le rôle d'exécution de tâche (executionRoleArn) doit
   avoir les droits ECR (par exemple via la politique gérée AmazonECSTaskExecutionRolePolicy) ;
   vérifier aussi le chemin réseau vers ECR (NAT ou points de terminaison de VPC).
2. AccessDenied sur S3 depuis le code : c'est le rôle de tâche (taskRoleArn) qui doit autoriser
   s3:GetObject sur le compartiment concerné.
```

### Exercice 2 — Publier une nouvelle version

Vous avez construit la version 1.5.0 de l'image. Décrivez les étapes pour la déployer sur le service ECS `web`, sachant que le dépôt a des étiquettes immuables.

```solution-text
1. docker tag puis docker push de smk-notes:1.5.0 vers le dépôt ECR (une nouvelle étiquette,
   l'immuabilité interdit seulement de réécrire 1.4.0).
2. Enregistrer une nouvelle révision de la définition de tâche avec l'image :1.5.0
   (aws ecs register-task-definition).
3. Mettre à jour le service : aws ecs update-service --cluster smk-notes --service-name web
   --task-definition smk-notes-web (dernière révision).
4. Suivre le déploiement (événements du service, état des cibles de l'ALB, journaux CloudWatch) ;
   le disjoncteur de déploiement peut revenir automatiquement à la révision précédente.
```

### Exercice 3 — ECS, EKS ou Lambda ?

Une start-up de trois développeurs, sans expérience de Kubernetes, veut faire tourner deux API web conteneurisées et une tâche nocturne de trente minutes. Que recommandez-vous ?

```solution-text
ECS avec Fargate : peu de concepts, pas de serveurs à gérer, intégration directe avec l'ALB,
IAM et CloudWatch. Les deux API deviennent deux services ECS ; la tâche nocturne une tâche ECS
planifiée par EventBridge. EKS ajouterait la complexité de Kubernetes sans besoin identifié.
Lambda conviendrait pour la tâche nocturne seulement si elle restait sous la limite de 15 minutes.
```
"""

# ---------------------------------------------------------------------------
# Module 5 — Exploiter, sécuriser et automatiser
# ---------------------------------------------------------------------------
M5_L1 = r"""
## Exploiter, c'est voir, tracer et protéger

Une application en production pose trois questions permanentes :

1. **Fonctionne-t-elle bien ?** Charge, erreurs, lenteurs : c'est l'**observabilité**, avec **Amazon CloudWatch**.
2. **Qui a fait quoi ?** Création, modification, suppression de ressources : c'est l'**audit**, avec **AWS CloudTrail**.
3. **Les données sont-elles protégées ?** Chiffrement et contrôle des clés : c'est le rôle d'**AWS KMS**.

## Amazon CloudWatch

### Les métriques

Une **métrique** est une série de valeurs horodatées : utilisation processeur d'une instance, nombre de requêtes d'un ALB, erreurs d'une fonction Lambda. Elle est identifiée par :

- un **espace de noms** (*namespace*) : `AWS/EC2`, `AWS/ApplicationELB`, `AWS/Lambda`, ou le vôtre pour vos métriques personnalisées ;
- un **nom** : `CPUUtilization`, `HTTPCode_Target_5XX_Count`, `Errors` ;
- des **dimensions** : `InstanceId=i-0abc…`, `FunctionName=smk-notes-api`.

Les services AWS publient automatiquement leurs métriques. Pour EC2, la surveillance de base fournit des points toutes les 5 minutes, la surveillance détaillée (en option) toutes les minutes. Attention : **la mémoire et l'occupation du disque d'une instance ne font pas partie des métriques fournies par défaut**, car elles sont visibles uniquement depuis le système d'exploitation. Il faut installer l'**agent CloudWatch** sur l'instance pour les collecter (ainsi que les fichiers journaux).

Vous pouvez aussi publier vos propres métriques métier :

```bash
aws cloudwatch put-metric-data --namespace SMKNotes \
  --metric-name NotesCreees --value 1 --unit Count
```

### Les journaux

**CloudWatch Logs** centralise les journaux : ceux de Lambda (automatiquement), des conteneurs ECS (pilote `awslogs`), des instances (agent CloudWatch), de CloudTrail, des journaux de flux VPC… Ils sont rangés en **groupes de journaux** (un par application ou composant) contenant des **flux** (un par instance, conteneur ou environnement d'exécution).

> Par défaut, un groupe de journaux **conserve les événements indéfiniment**, ce qui finit par coûter cher. Fixez une durée de rétention adaptée dès la création.

```bash
aws logs put-retention-policy --log-group-name /aws/lambda/smk-notes-api --retention-in-days 30
```

**CloudWatch Logs Insights** permet d'interroger les journaux avec un langage de requête dédié. Les 20 dernières erreurs de l'API :

```text
fields @timestamp, @message
| filter @message like /ERROR/
| sort @timestamp desc
| limit 20
```

Un **filtre de métrique** transforme des lignes de journal en métrique (par exemple, compter les lignes contenant `ERROR`), sur laquelle on pourra poser une alarme.

### Les alarmes

Une **alarme** surveille une métrique et change d'état selon un seuil : `OK`, `ALARM` ou `INSUFFICIENT_DATA` (pas assez de données). Lors d'un changement d'état, elle peut déclencher une action : notification via **Amazon SNS** (e-mail, SMS, outil d'astreinte), politique d'Auto Scaling, action EC2 (redémarrage, récupération).

```bash
aws cloudwatch put-metric-alarm \
  --alarm-name smk-notes-erreurs-5xx \
  --namespace AWS/ApplicationELB \
  --metric-name HTTPCode_Target_5XX_Count \
  --dimensions Name=LoadBalancer,Value=app/smk-notes-alb/0123456789abcdef \
  --statistic Sum --period 300 \
  --evaluation-periods 3 --datapoints-to-alarm 2 \
  --threshold 10 --comparison-operator GreaterThanThreshold \
  --treat-missing-data notBreaching \
  --alarm-actions arn:aws:sns:eu-west-3:123456789012:smk-notes-astreinte
```

*(Identifiants fictifs.)* Les paramètres `--evaluation-periods 3 --datapoints-to-alarm 2` signifient : « passer en alarme si au moins 2 des 3 dernières périodes dépassent le seuil ». Cela évite d'être réveillé par un pic isolé. La simulation simplifiée suivante illustre ce mécanisme (le vrai service gère en plus les données manquantes selon `--treat-missing-data`) :

```python
def etat_alarme(valeurs, seuil, periodes, points_pour_alarme):
    if len(valeurs) < periodes:
        return "INSUFFICIENT_DATA"
    fenetre = valeurs[-periodes:]
    depassements = sum(1 for v in fenetre if v > seuil)
    return "ALARM" if depassements >= points_pour_alarme else "OK"

cpu = [35, 42, 91, 38, 88, 93, 40, 37, 36]   # moyenne du processeur, une valeur par 5 minutes
for minute in range(1, len(cpu) + 1):
    etat = etat_alarme(cpu[:minute], seuil=80, periodes=3, points_pour_alarme=2)
    print(f"t={minute * 5:>2} min  cpu={cpu[minute - 1]:>2} %  {etat}")
```

```text
t= 5 min  cpu=35 %  INSUFFICIENT_DATA
t=10 min  cpu=42 %  INSUFFICIENT_DATA
t=15 min  cpu=91 %  OK
t=20 min  cpu=38 %  OK
t=25 min  cpu=88 %  ALARM
t=30 min  cpu=93 %  ALARM
t=35 min  cpu=40 %  ALARM
t=40 min  cpu=37 %  OK
t=45 min  cpu=36 %  OK
```

Le pic isolé à 15 minutes ne déclenche rien ; deux dépassements dans la fenêtre de trois périodes, si.

Les **tableaux de bord** CloudWatch rassemblent métriques et alarmes sur une page : un pour l'équipe d'exploitation de SMK Notes (requêtes, erreurs 5xx, latence de l'ALB, processeur, connexions à la base).

## AWS CloudTrail

**CloudTrail** enregistre les **appels d'API** effectués dans le compte : qui (identité, rôle, nom de session), quoi (action), sur quoi (ressource), quand, d'où (adresse IP, outil). C'est l'outil d'audit et d'investigation par excellence.

- L'**historique des événements** (*Event history*) affiche les événements de gestion des 90 derniers jours (d'après la documentation actuelle), région par région.
- Pour conserver plus longtemps et centraliser, créez un **journal de suivi** (*trail*) **multirégion**, qui dépose les événements dans un compartiment S3 (et éventuellement dans CloudWatch Logs pour des alarmes). Dans une organisation, un journal d'organisation couvre tous les comptes.
- Activez la **validation de l'intégrité des fichiers journaux** pour prouver qu'ils n'ont pas été modifiés, et protégez le compartiment (accès restreint, idéalement dans un compte dédié à la journalisation).
- Les **événements de données** (lecture d'objets S3, invocations Lambda…) ne sont pas enregistrés par défaut : activez-les de façon ciblée, car leur volume peut être important.

Extrait d'un événement CloudTrail (exemple illustratif, simplifié) :

```json
{
  "eventTime": "2026-12-06T09:42:17Z",
  "eventSource": "ec2.amazonaws.com",
  "eventName": "TerminateInstances",
  "awsRegion": "eu-west-3",
  "sourceIPAddress": "203.0.113.25",
  "userIdentity": {
    "type": "AssumedRole",
    "arn": "arn:aws:sts::123456789012:assumed-role/Developpeur/lucas",
    "accountId": "123456789012"
  },
  "requestParameters": {
    "instancesSet": { "items": [{ "instanceId": "i-0abc123def4567890" }] }
  }
}
```

On lit immédiatement que Lucas, via le rôle `Developpeur`, a résilié l'instance `i-0abc123def4567890` le 6 décembre à 9 h 42 (UTC). L'adresse `203.0.113.25` appartient à une plage réservée à la documentation.

> Combinez CloudTrail et CloudWatch : un filtre de métrique sur les journaux CloudTrail peut déclencher une alarme à chaque connexion du compte racine ou à chaque modification d'une politique IAM. Le service **Amazon GuardDuty** analyse aussi ces journaux pour détecter automatiquement des comportements suspects.

## AWS KMS : les clés de chiffrement

**AWS KMS** (*Key Management Service*) crée et protège des **clés KMS** utilisées pour chiffrer vos données dans de nombreux services : EBS, S3, RDS, DynamoDB, Secrets Manager, CloudWatch Logs… Les clés sont conservées dans des modules matériels de sécurité et **ne sortent jamais de KMS en clair** : on demande à KMS de chiffrer ou de déchiffrer, on ne récupère pas la clé.

| Type de clé | Gestion | Quand l'utiliser |
|---|---|---|
| **Clé détenue par AWS** | Entièrement par AWS, invisible dans votre compte | Chiffrement par défaut de certains services |
| **Clé gérée par AWS** (`aws/s3`, `aws/ebs`, `aws/rds`…) | Créée par un service dans votre compte ; politique non modifiable | Chiffrement simple, sans contrôle fin |
| **Clé gérée par le client** | Créée par vous : politique de clé, rotation, désactivation, suppression | Contrôler précisément qui peut utiliser la clé, séparer les données sensibles |

### Le chiffrement d'enveloppe

KMS ne chiffre directement que de petites quantités de données (quelques kilo-octets). Pour les gros volumes, les services utilisent le **chiffrement d'enveloppe** :

1. le service demande à KMS une **clé de données** ; KMS renvoie cette clé en clair **et** chiffrée par la clé KMS ;
2. le service chiffre les données avec la clé de données en clair, puis l'efface de la mémoire ;
3. il stocke la clé de données **chiffrée** à côté des données ;
4. pour lire, il demande à KMS de déchiffrer la clé de données, ce qui exige d'avoir le droit `kms:Decrypt` sur la clé KMS.

Conséquence très utile : **retirer à quelqu'un le droit d'utiliser la clé KMS lui retire l'accès aux données**, même s'il a encore les droits S3 ou EBS. Et chaque utilisation de la clé apparaît dans CloudTrail.

### Les bonnes pratiques

- Chaque clé gérée par le client a une **politique de clé** (politique basée sur la ressource) : elle décide qui administre la clé et qui peut l'utiliser. Séparez ces deux rôles.
- Activez la **rotation automatique** des clés gérées par le client : KMS génère périodiquement un nouveau matériel cryptographique en conservant les anciens pour déchiffrer les données existantes.
- La suppression d'une clé est **planifiée** avec un délai d'attente (de 7 à 30 jours) : pendant ce délai, on peut l'annuler. Une fois la clé supprimée, les données chiffrées avec elle sont **irrécupérables**. Préférez désactiver une clé si vous avez un doute.

## À retenir

- **CloudWatch** : métriques (espace de noms, nom, dimensions), journaux (groupes et flux, rétention à fixer), alarmes (états OK, ALARM, INSUFFICIENT_DATA ; actions SNS ou Auto Scaling) et tableaux de bord.
- La mémoire et le disque d'une instance EC2 nécessitent l'**agent CloudWatch**.
- **CloudTrail** enregistre les appels d'API : historique de 90 jours, journal de suivi multirégion vers S3 pour conserver et protéger les traces.
- **KMS** protège les clés de chiffrement ; le **chiffrement d'enveloppe** et la **politique de clé** permettent de contrôler l'accès aux données par la clé.
- Supprimer une clé KMS rend les données chiffrées irrécupérables : délai d'attente, désactivation d'abord.

## Exercices

### Exercice 1 — Une alarme utile

Écrivez la commande qui crée une alarme `smk-notes-cpu-eleve` sur la moyenne du processeur de l'instance `i-0abc123def4567890`, en alarme si elle dépasse 80 % pendant 3 périodes de 5 minutes consécutives, avec notification sur la rubrique SNS `smk-notes-astreinte`.

```solution-bash
aws cloudwatch put-metric-alarm \
  --alarm-name smk-notes-cpu-eleve \
  --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=i-0abc123def4567890 \
  --statistic Average --period 300 \
  --evaluation-periods 3 --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --alarm-actions arn:aws:sns:eu-west-3:123456789012:smk-notes-astreinte
# Sans --datapoints-to-alarm, il faut 3 périodes sur 3 en dépassement.
```

### Exercice 2 — L'enquête

Un compartiment S3 a été rendu public hier soir. Avec quels outils retrouvez-vous qui l'a fait, et quel événement cherchez-vous ?

```solution-text
CloudTrail : historique des événements (ou le journal de suivi dans S3 / CloudWatch Logs),
filtré sur la source s3.amazonaws.com et le nom du compartiment. Événements à chercher :
PutBucketPolicy, PutBucketAcl, DeletePublicAccessBlock ou PutPublicAccessBlock. Le champ
userIdentity donne l'identité (et le nom de session si un rôle a été utilisé), sourceIPAddress
l'origine. Ensuite : corriger, puis créer une alarme (filtre de métrique) sur ces événements.
```

### Exercice 3 — Clé gérée par AWS ou par le client ?

Les pièces jointes des clients de SMK Notes doivent être lisibles par l'application, mais pas par les développeurs, même s'ils ont des droits de lecture S3 étendus. Quelle solution de chiffrement proposez-vous ?

```solution-text
SSE-KMS avec une clé gérée par le client, dédiée aux pièces jointes. Sa politique de clé
n'accorde kms:Decrypt (et kms:GenerateDataKey pour l'écriture) qu'au rôle de l'application,
et l'administration de la clé à un petit groupe distinct. Les développeurs peuvent lister les
objets, mais pas les déchiffrer. Chaque usage de la clé est journalisé dans CloudTrail.
Une clé gérée par AWS (aws/s3) ne permet pas ce contrôle, car sa politique n'est pas modifiable.
```
"""

M5_L2 = r"""
## Pourquoi l'infrastructure as code ?

Jusqu'ici, vous avez créé les ressources à la console ou à la CLI. Pour un vrai projet, cette approche montre vite ses limites : impossible de savoir exactement ce qui a été créé, difficile de reproduire l'environnement de test en production, oublis lors du nettoyage. L'**infrastructure as code** (IaC) consiste à **décrire l'infrastructure dans des fichiers texte**, versionnés avec Git, relus en revue de code, puis appliqués par un outil.

Bénéfices : environnements **reproductibles** (dev, test, prod identiques), **historique** des changements, **revue** avant application, **suppression complète** en une commande, et documentation toujours à jour.

Deux outils dominent sur AWS : **AWS CloudFormation**, le service natif, et **Terraform**, outil indépendant multi-fournisseurs.

## CloudFormation : modèles et piles

- Un **modèle** (*template*) est un fichier YAML ou JSON qui décrit les ressources souhaitées.
- Une **pile** (*stack*) est l'ensemble des ressources créées à partir d'un modèle. CloudFormation crée les ressources dans le bon ordre, les met à jour quand le modèle change et les supprime toutes avec la pile.
- Si une création ou une mise à jour échoue, CloudFormation **revient automatiquement en arrière** (*rollback*) vers l'état précédent.

Sections d'un modèle :

| Section | Rôle |
|---|---|
| `AWSTemplateFormatVersion` | Version du format : `"2010-09-09"` (la seule valeur existante) |
| `Description` | Texte libre |
| `Parameters` | Valeurs fournies au déploiement (type d'instance, bloc CIDR…) |
| `Mappings`, `Conditions` | Tables de correspondance et ressources conditionnelles |
| `Resources` | **Obligatoire** : les ressources, chacune avec un nom logique, un `Type` et des `Properties` |
| `Outputs` | Valeurs à afficher ou à **exporter** vers d'autres piles |

## Les fonctions intrinsèques

CloudFormation fournit des fonctions pour relier les ressources entre elles. En YAML, elles ont une forme courte précédée de `!` :

| Fonction | Rôle | Exemple |
|---|---|---|
| `!Ref` | Valeur d'un paramètre, ou identifiant principal d'une ressource | `!Ref Vpc` → `vpc-0abc…` |
| `!GetAtt` | Un attribut particulier d'une ressource | `!GetAtt IpNat.AllocationId` |
| `!Sub` | Substitution de variables dans une chaîne | `!Sub "${AWS::StackName}-vpc"` |
| `!Select`, `!GetAZs` | Choisir un élément d'une liste ; liste des zones de la région | `!Select [0, !GetAZs ""]` |
| `!Join`, `!Split` | Assembler ou découper des chaînes | `!Join [",", [a, b]]` |
| `Fn::ImportValue` | Lire une valeur exportée par une autre pile | voir le mini-projet |

Les **pseudo-paramètres** `AWS::Region`, `AWS::AccountId` et `AWS::StackName` sont toujours disponibles : le modèle ne contient ainsi ni région ni numéro de compte en dur.

Ce que renvoie `!Ref` dépend du type de ressource (un identifiant pour un VPC ou un sous-réseau, un ARN pour un équilibreur de charge…) : la documentation de chaque type le précise dans sa section « Return values ».

## Le modèle réseau de SMK Notes

Voici le réseau conçu au module 2, entièrement décrit en code : VPC, passerelle Internet, six sous-réseaux sur deux zones, tables de routage, une passerelle NAT et un point de terminaison de passerelle pour S3. Fichier `reseau.yaml` :

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Description: Reseau SMK Notes - VPC, sous-reseaux publics, prives et base sur deux zones

Parameters:
  CidrVpc:
    Type: String
    Default: 10.0.0.0/16
    Description: Bloc d'adresses du VPC

Resources:
  Vpc:
    Type: AWS::EC2::VPC
    Properties:
      CidrBlock: !Ref CidrVpc
      EnableDnsSupport: true
      EnableDnsHostnames: true
      Tags:
        - Key: Name
          Value: !Sub "${AWS::StackName}-vpc"
        - Key: Projet
          Value: smk-notes

  PasserelleInternet:
    Type: AWS::EC2::InternetGateway

  AttachementPasserelle:
    Type: AWS::EC2::VPCGatewayAttachment
    Properties:
      VpcId: !Ref Vpc
      InternetGatewayId: !Ref PasserelleInternet

  PublicA:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref Vpc
      CidrBlock: 10.0.0.0/24
      AvailabilityZone: !Select [0, !GetAZs ""]
      MapPublicIpOnLaunch: true
  PublicB:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref Vpc
      CidrBlock: 10.0.1.0/24
      AvailabilityZone: !Select [1, !GetAZs ""]
      MapPublicIpOnLaunch: true
  PriveA:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref Vpc
      CidrBlock: 10.0.2.0/24
      AvailabilityZone: !Select [0, !GetAZs ""]
  PriveB:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref Vpc
      CidrBlock: 10.0.3.0/24
      AvailabilityZone: !Select [1, !GetAZs ""]
  BaseA:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref Vpc
      CidrBlock: 10.0.4.0/24
      AvailabilityZone: !Select [0, !GetAZs ""]
  BaseB:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref Vpc
      CidrBlock: 10.0.5.0/24
      AvailabilityZone: !Select [1, !GetAZs ""]

  TablePublique:
    Type: AWS::EC2::RouteTable
    Properties:
      VpcId: !Ref Vpc
  RouteInternet:
    Type: AWS::EC2::Route
    DependsOn: AttachementPasserelle
    Properties:
      RouteTableId: !Ref TablePublique
      DestinationCidrBlock: 0.0.0.0/0
      GatewayId: !Ref PasserelleInternet
  AssocPublicA:
    Type: AWS::EC2::SubnetRouteTableAssociation
    Properties:
      SubnetId: !Ref PublicA
      RouteTableId: !Ref TablePublique
  AssocPublicB:
    Type: AWS::EC2::SubnetRouteTableAssociation
    Properties:
      SubnetId: !Ref PublicB
      RouteTableId: !Ref TablePublique

  IpNat:
    Type: AWS::EC2::EIP
    DependsOn: AttachementPasserelle
    Properties:
      Domain: vpc
  PasserelleNat:
    Type: AWS::EC2::NatGateway
    Properties:
      AllocationId: !GetAtt IpNat.AllocationId
      SubnetId: !Ref PublicA

  TablePrivee:
    Type: AWS::EC2::RouteTable
    Properties:
      VpcId: !Ref Vpc
  RouteNat:
    Type: AWS::EC2::Route
    Properties:
      RouteTableId: !Ref TablePrivee
      DestinationCidrBlock: 0.0.0.0/0
      NatGatewayId: !Ref PasserelleNat
  AssocPriveA:
    Type: AWS::EC2::SubnetRouteTableAssociation
    Properties:
      SubnetId: !Ref PriveA
      RouteTableId: !Ref TablePrivee
  AssocPriveB:
    Type: AWS::EC2::SubnetRouteTableAssociation
    Properties:
      SubnetId: !Ref PriveB
      RouteTableId: !Ref TablePrivee

  TableBase:
    Type: AWS::EC2::RouteTable
    Properties:
      VpcId: !Ref Vpc
  AssocBaseA:
    Type: AWS::EC2::SubnetRouteTableAssociation
    Properties:
      SubnetId: !Ref BaseA
      RouteTableId: !Ref TableBase
  AssocBaseB:
    Type: AWS::EC2::SubnetRouteTableAssociation
    Properties:
      SubnetId: !Ref BaseB
      RouteTableId: !Ref TableBase

  PointTerminaisonS3:
    Type: AWS::EC2::VPCEndpoint
    Properties:
      VpcId: !Ref Vpc
      ServiceName: !Sub "com.amazonaws.${AWS::Region}.s3"
      VpcEndpointType: Gateway
      RouteTableIds:
        - !Ref TablePrivee

Outputs:
  VpcId:
    Value: !Ref Vpc
    Export:
      Name: !Sub "${AWS::StackName}-VpcId"
  PublicA:
    Value: !Ref PublicA
    Export:
      Name: !Sub "${AWS::StackName}-PublicA"
  PublicB:
    Value: !Ref PublicB
    Export:
      Name: !Sub "${AWS::StackName}-PublicB"
  PriveA:
    Value: !Ref PriveA
    Export:
      Name: !Sub "${AWS::StackName}-PriveA"
  PriveB:
    Value: !Ref PriveB
    Export:
      Name: !Sub "${AWS::StackName}-PriveB"
  BaseA:
    Value: !Ref BaseA
    Export:
      Name: !Sub "${AWS::StackName}-BaseA"
  BaseB:
    Value: !Ref BaseB
    Export:
      Name: !Sub "${AWS::StackName}-BaseB"
```

Quelques remarques de lecture :

- Les **noms logiques** (`Vpc`, `PublicA`, `TablePrivee`…) servent uniquement dans le modèle ; AWS attribue les identifiants réels.
- CloudFormation déduit l'ordre de création des références (`!Ref`, `!GetAtt`). `DependsOn` force une dépendance invisible autrement : la route vers Internet et l'IP Elastic attendent que la passerelle soit attachée au VPC.
- Une seule passerelle NAT, dans la zone A, pour limiter les coûts d'un environnement d'apprentissage. En production, on en créerait une par zone, avec une table privée par zone.
- Les sous-réseaux de base n'ont que la route locale : aucune sortie vers Internet.
- Les **sorties exportées** (`Export`) seront importées par la pile applicative du mini-projet. Une valeur exportée ne peut pas être supprimée tant qu'une autre pile l'importe : c'est une protection.

## Déployer et faire évoluer une pile

```bash
aws cloudformation validate-template --template-body file://reseau.yaml

aws cloudformation deploy \
  --template-file reseau.yaml \
  --stack-name smk-reseau \
  --tags Projet=smk-notes Environnement=dev

aws cloudformation describe-stacks --stack-name smk-reseau --query "Stacks[0].Outputs"
```

`validate-template` ne vérifie que la syntaxe générale. L'outil libre **cfn-lint** va plus loin (propriétés inconnues, types incorrects, bonnes pratiques) : intégrez-le à votre chaîne d'intégration continue. Les étiquettes passées à `deploy` sont propagées aux ressources qui les acceptent.

### Les jeux de modifications

Avant de modifier une pile de production, créez un **jeu de modifications** (*change set*) : CloudFormation affiche ce qu'il va ajouter, modifier ou **remplacer**, sans rien appliquer.

```bash
aws cloudformation deploy --template-file reseau.yaml --stack-name smk-reseau --no-execute-changeset
aws cloudformation describe-change-set --stack-name smk-reseau --change-set-name <nom-affiché>
```

Regardez particulièrement la colonne `Replacement` : changer certaines propriétés (par exemple le bloc CIDR d'un sous-réseau) impose de **détruire et recréer** la ressource, avec ce qu'elle contient.

### Protéger les données

- `DeletionPolicy: Retain` ou `Snapshot` sur une ressource : à la suppression de la pile, la ressource est conservée, ou un instantané final est pris (bases RDS, volumes). `UpdateReplacePolicy` fait de même lors d'un remplacement.
- La **protection contre la résiliation** de la pile empêche sa suppression accidentelle.
- La **détection de dérive** (*drift detection*) signale les ressources modifiées à la main en dehors de CloudFormation.

> Règle d'or : une ressource gérée par CloudFormation ne se modifie plus à la console. Toute modification passe par le modèle, sinon la pile et la réalité divergent.

### Les capacités IAM

Si un modèle crée des rôles ou des politiques IAM, le déploiement exige un accord explicite : `--capabilities CAPABILITY_IAM` (ou `CAPABILITY_NAMED_IAM` si les rôles ont un nom fixe). C'est un garde-fou : quelqu'un qui déploie un modèle reconnaît qu'il crée des permissions.

## Terraform en bref

**Terraform** (société HashiCorp) décrit l'infrastructure dans le langage **HCL** et s'appuie sur des **fournisseurs** (*providers*) : AWS, mais aussi d'autres clouds, des DNS, GitHub… Le même VPC s'écrirait ainsi :

```text
provider "aws" {
  region = "eu-west-3"
}

resource "aws_vpc" "principal" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  tags = { Projet = "smk-notes" }
}

resource "aws_subnet" "public_a" {
  vpc_id                  = aws_vpc.principal.id
  cidr_block              = "10.0.0.0/24"
  map_public_ip_on_launch = true
}
```

Le cycle de travail : `terraform init` (télécharge les fournisseurs), `terraform plan` (affiche les changements, l'équivalent du jeu de modifications), `terraform apply`, `terraform destroy`. Différence majeure : Terraform conserve l'état de l'infrastructure dans un **fichier d'état** (*state*), à stocker de façon partagée et protégée (par exemple dans un compartiment S3 chiffré avec verrouillage), car il peut contenir des valeurs sensibles. CloudFormation, lui, garde l'état côté AWS. Notez aussi que la licence de Terraform a changé en 2023 et qu'un projet dérivé libre, **OpenTofu**, en est issu ; vérifiez les conditions qui s'appliquent à votre usage.

| | CloudFormation | Terraform |
|---|---|---|
| Fournisseur | AWS uniquement | Multi-fournisseurs |
| Langage | YAML / JSON | HCL |
| État | Géré par AWS | Fichier d'état à héberger |
| Aperçu des changements | Jeu de modifications | `terraform plan` |

Les deux sont de bons choix ; l'essentiel est d'en choisir un et de ne plus créer de ressources à la main. AWS propose aussi le **CDK** (*Cloud Development Kit*), qui génère des modèles CloudFormation à partir de code TypeScript, Python, Java…

## À retenir

- L'**IaC** décrit l'infrastructure dans des fichiers versionnés : reproductible, relue, supprimable d'un coup.
- Un **modèle** CloudFormation contient au minimum `Resources` ; une **pile** est l'ensemble des ressources créées, avec retour arrière automatique en cas d'échec.
- `!Ref`, `!GetAtt`, `!Sub` relient les ressources ; les **pseudo-paramètres** évitent région et compte en dur ; les **exports** partagent des valeurs entre piles.
- Prévisualisez avec un **jeu de modifications**, protégez les données avec `DeletionPolicy`, ne modifiez plus les ressources à la main.
- **Terraform** (HCL, multi-fournisseurs, fichier d'état) est l'alternative la plus répandue.

## Exercices

### Exercice 1 — Lire une référence

Dans le modèle réseau, que renvoient `!Ref PublicA`, `!GetAtt IpNat.AllocationId` et `!Sub "com.amazonaws.${AWS::Region}.s3"` lorsque la pile est déployée à Paris ?

```solution-text
!Ref PublicA : l'identifiant du sous-réseau créé (subnet-…).
!GetAtt IpNat.AllocationId : l'identifiant d'allocation de l'IP Elastic (eipalloc-…), attendu par
la passerelle NAT.
!Sub "com.amazonaws.${AWS::Region}.s3" : "com.amazonaws.eu-west-3.s3", le nom du service S3 de la
région, utilisé par le point de terminaison de VPC.
```

### Exercice 2 — Une NAT par zone

Indiquez les ressources à ajouter ou modifier dans le modèle pour avoir une passerelle NAT dans chaque zone.

```solution-text
Ajouter : IpNatB (AWS::EC2::EIP, DependsOn AttachementPasserelle), PasserelleNatB
(AWS::EC2::NatGateway dans PublicB), TablePriveeB (AWS::EC2::RouteTable), RouteNatB
(0.0.0.0/0 vers PasserelleNatB).
Modifier : AssocPriveB associe PriveB à TablePriveeB au lieu de TablePrivee ; ajouter
TablePriveeB aux RouteTableIds du point de terminaison S3.
Chaque zone conserve ainsi sa sortie Internet si l'autre zone tombe (au prix d'une seconde NAT).
```

### Exercice 3 — Un changement risqué

Un collègue veut passer le `CidrBlock` de `BaseA` de `10.0.4.0/24` à `10.0.4.0/23` sur la pile de production où la base RDS tourne. Que conseillez-vous ?

```solution-text
Créer d'abord un jeu de modifications : changer le bloc CIDR d'un sous-réseau impose son
remplacement, impossible tant que la base y a des interfaces réseau (la mise à jour échouerait,
puis reviendrait en arrière). De plus, 10.0.4.0/23 chevaucherait BaseB (10.0.5.0/24).
Mieux : créer de nouveaux sous-réseaux avec des blocs libres, les ajouter au groupe de
sous-réseaux de la base, puis migrer, en planifiant l'opération.
```
"""

M5_L3 = r"""
## Le projet

Vous allez réunir toute la formation pour déployer **SMK Notes**, une application web à **trois niveaux** :

1. **Présentation / entrée** : un Application Load Balancer public ;
2. **Application** : des instances EC2 dans un groupe d'Auto Scaling, en sous-réseaux privés ;
3. **Données** : une base RDS PostgreSQL Multi-AZ en sous-réseaux isolés, et un compartiment S3 pour les pièces jointes.

Deux piles CloudFormation : la pile **réseau** de la leçon précédente (`smk-reseau`) et une pile **application** qui importe ses sorties. Livrables : architecture, politiques IAM minimales, modèle, checklist de coûts et de sécurité.

> Ce projet crée des ressources facturées (NAT, équilibreur, instances, base Multi-AZ) : budget avec alertes avant de commencer, essais courts, nettoyage à la fin.

## Étape 1 — L'architecture

```text
                        Internet
                           |
                 [ Passerelle Internet ]
                           |
   +--------------------- VPC 10.0.0.0/16 (eu-west-3) ----------------------+
   |   Zone A                                     Zone B                     |
   |   public-a 10.0.0.0/24                       public-b 10.0.1.0/24       |
   |     [ ALB (sg-alb : 80 depuis Internet) ]  <-- réparti sur les deux --> |
   |     [ Passerelle NAT ]                                                  |
   |   prive-a 10.0.2.0/24                        prive-b 10.0.3.0/24        |
   |     [ EC2 app ]  <---- groupe d'Auto Scaling (2 à 4) ---->  [ EC2 app ] |
   |     (sg-app : 8080 depuis sg-alb)                                       |
   |   base-a 10.0.4.0/24                         base-b 10.0.5.0/24         |
   |     [ RDS principale ]  <--- réplication synchrone --->  [ RDS secours ]|
   |     (sg-base : 5432 depuis sg-app)                                      |
   +-------------------------------------------------------------------------+
        S3 (compartiment privé, chiffré) via le point de terminaison de VPC
        Secrets Manager (mot de passe de la base géré par RDS)
        CloudWatch (métriques, journaux, alarmes) et CloudTrail (audit)
```

Décisions et justification :

| Décision | Pourquoi |
|---|---|
| Deux zones par niveau | Survivre à la panne d'une zone |
| Pas d'IP publique, Session Manager | Aucun port d'administration exposé |
| Groupes chaînés alb → app → base | Chaque niveau n'accepte que le précédent |
| Base sans route Internet | Elle n'a aucune raison de sortir |
| Mot de passe géré par RDS (Secrets Manager) | Aucun secret dans le code ni le modèle |
| Fichiers dans S3, application sans état | Instances jetables (Auto Scaling) |
| Une seule NAT | Compromis de coût assumé ; une par zone en production |

## Étape 2 — Les politiques IAM minimales

Le **rôle de l'application**, endossé par EC2 via un profil d'instance, n'a besoin que de trois choses : lire et écrire les objets du compartiment, lister ce compartiment, lire le secret de la base. Écrite avec des ARN d'exemple, la politique est la suivante (dans le modèle, les ARN sont calculés par `!GetAtt` et `!Sub`) :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ObjetsDuCompartiment",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject"],
      "Resource": "arn:aws:s3:::smk-notes-fichiers-exemple/*"
    },
    {
      "Sid": "ListerLeCompartiment",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::smk-notes-fichiers-exemple"
    },
    {
      "Sid": "SecretDeLaBase",
      "Effect": "Allow",
      "Action": "secretsmanager:GetSecretValue",
      "Resource": "arn:aws:secretsmanager:eu-west-3:123456789012:secret:rds!db-exemple-AbCdEf"
    }
  ]
}
```

S'y ajoutent deux politiques gérées par AWS : `AmazonSSMManagedInstanceCore` (Session Manager) et `CloudWatchAgentServerPolicy` (agent CloudWatch). Pas de `s3:DeleteObject` : l'application n'en a pas besoin aujourd'hui ; on l'ajoutera le jour où la fonctionnalité existera. Le compartiment utilise la clé gérée par AWS `aws/s3` ; avec une clé gérée par le client, il faudrait ajouter `kms:Decrypt` et `kms:GenerateDataKey` sur cette clé.

Pour les **humains** (module 1) : les développeurs déploient via CloudFormation avec un ensemble d'autorisations limité au projet ; seule l'administratrice modifie IAM. CloudFormation peut aussi utiliser un **rôle de service** : la personne qui déploie n'a alors besoin que des droits CloudFormation et de `iam:PassRole` sur ce rôle.

## Étape 3 — Le modèle CloudFormation de l'application

Fichier `application.yaml` :

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Description: SMK Notes - application a trois niveaux (ALB, Auto Scaling, RDS PostgreSQL, S3)

Parameters:
  PileReseau:
    Type: String
    Default: smk-reseau
  TypeInstance:
    Type: String
    Default: t3.micro
    Description: Exemple de petit type ; verifiez la disponibilite dans votre region
  ClasseBase:
    Type: String
    Default: db.t4g.micro
    Description: Exemple de petite classe RDS
  ImageAmi:
    Type: AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>
    Default: /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64

Resources:
  GroupeAlb:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: Entree HTTP publique de l'ALB
      VpcId:
        Fn::ImportValue: !Sub "${PileReseau}-VpcId"
      SecurityGroupIngress:
        - IpProtocol: tcp
          FromPort: 80
          ToPort: 80
          CidrIp: 0.0.0.0/0
  GroupeApp:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: Serveurs d'application, joignables par l'ALB seulement
      VpcId:
        Fn::ImportValue: !Sub "${PileReseau}-VpcId"
      SecurityGroupIngress:
        - IpProtocol: tcp
          FromPort: 8080
          ToPort: 8080
          SourceSecurityGroupId: !GetAtt GroupeAlb.GroupId
  GroupeBase:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: PostgreSQL, joignable par les serveurs d'application seulement
      VpcId:
        Fn::ImportValue: !Sub "${PileReseau}-VpcId"
      SecurityGroupIngress:
        - IpProtocol: tcp
          FromPort: 5432
          ToPort: 5432
          SourceSecurityGroupId: !GetAtt GroupeApp.GroupId

  Fichiers:
    Type: AWS::S3::Bucket
    DeletionPolicy: Retain
    UpdateReplacePolicy: Retain
    Properties:
      BucketEncryption:
        ServerSideEncryptionConfiguration:
          - ServerSideEncryptionByDefault:
              SSEAlgorithm: aws:kms
      PublicAccessBlockConfiguration:
        BlockPublicAcls: true
        IgnorePublicAcls: true
        BlockPublicPolicy: true
        RestrictPublicBuckets: true
      VersioningConfiguration:
        Status: Enabled

  GroupeSousReseauxBase:
    Type: AWS::RDS::DBSubnetGroup
    Properties:
      DBSubnetGroupDescription: Sous-reseaux prives de la base
      SubnetIds:
        - Fn::ImportValue: !Sub "${PileReseau}-BaseA"
        - Fn::ImportValue: !Sub "${PileReseau}-BaseB"
  Base:
    Type: AWS::RDS::DBInstance
    DeletionPolicy: Snapshot
    UpdateReplacePolicy: Snapshot
    Properties:
      Engine: postgres
      DBInstanceClass: !Ref ClasseBase
      AllocatedStorage: "20"
      MasterUsername: smkadmin
      ManageMasterUserPassword: true
      DBSubnetGroupName: !Ref GroupeSousReseauxBase
      VPCSecurityGroups:
        - !GetAtt GroupeBase.GroupId
      PubliclyAccessible: false
      MultiAZ: true
      StorageEncrypted: true
      BackupRetentionPeriod: 7
      DeletionProtection: true

  RoleApp:
    Type: AWS::IAM::Role
    Properties:
      AssumeRolePolicyDocument:
        Version: "2012-10-17"
        Statement:
          - Effect: Allow
            Principal:
              Service: ec2.amazonaws.com
            Action: sts:AssumeRole
      ManagedPolicyArns:
        - arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore
        - arn:aws:iam::aws:policy/CloudWatchAgentServerPolicy
      Policies:
        - PolicyName: smk-notes-app
          PolicyDocument:
            Version: "2012-10-17"
            Statement:
              - Sid: ObjetsDuCompartiment
                Effect: Allow
                Action:
                  - s3:GetObject
                  - s3:PutObject
                Resource: !Sub "${Fichiers.Arn}/*"
              - Sid: ListerLeCompartiment
                Effect: Allow
                Action: s3:ListBucket
                Resource: !GetAtt Fichiers.Arn
              - Sid: SecretDeLaBase
                Effect: Allow
                Action: secretsmanager:GetSecretValue
                Resource: !GetAtt Base.MasterUserSecret.SecretArn
  ProfilApp:
    Type: AWS::IAM::InstanceProfile
    Properties:
      Roles:
        - !Ref RoleApp

  ModeleLancement:
    Type: AWS::EC2::LaunchTemplate
    Properties:
      LaunchTemplateData:
        ImageId: !Ref ImageAmi
        InstanceType: !Ref TypeInstance
        IamInstanceProfile:
          Arn: !GetAtt ProfilApp.Arn
        SecurityGroupIds:
          - !GetAtt GroupeApp.GroupId
        MetadataOptions:
          HttpTokens: required
        UserData:
          Fn::Base64: !Sub |
            #!/bin/bash
            echo "BUCKET=${Fichiers}" >> /etc/smk-notes.env
            echo "DB_HOST=${Base.Endpoint.Address}" >> /etc/smk-notes.env
            echo "DB_SECRET_ARN=${Base.MasterUserSecret.SecretArn}" >> /etc/smk-notes.env
        TagSpecifications:
          - ResourceType: instance
            Tags:
              - Key: Projet
                Value: smk-notes

  Alb:
    Type: AWS::ElasticLoadBalancingV2::LoadBalancer
    Properties:
      Type: application
      Scheme: internet-facing
      SecurityGroups:
        - !GetAtt GroupeAlb.GroupId
      Subnets:
        - Fn::ImportValue: !Sub "${PileReseau}-PublicA"
        - Fn::ImportValue: !Sub "${PileReseau}-PublicB"
  GroupeCible:
    Type: AWS::ElasticLoadBalancingV2::TargetGroup
    Properties:
      VpcId:
        Fn::ImportValue: !Sub "${PileReseau}-VpcId"
      Protocol: HTTP
      Port: 8080
      TargetType: instance
      HealthCheckPath: /sante
  Ecouteur:
    Type: AWS::ElasticLoadBalancingV2::Listener
    Properties:
      LoadBalancerArn: !Ref Alb
      Port: 80
      Protocol: HTTP
      DefaultActions:
        - Type: forward
          TargetGroupArn: !Ref GroupeCible

  GroupeAutoScaling:
    Type: AWS::AutoScaling::AutoScalingGroup
    Properties:
      MinSize: "2"
      MaxSize: "4"
      DesiredCapacity: "2"
      LaunchTemplate:
        LaunchTemplateId: !Ref ModeleLancement
        Version: !GetAtt ModeleLancement.LatestVersionNumber
      VPCZoneIdentifier:
        - Fn::ImportValue: !Sub "${PileReseau}-PriveA"
        - Fn::ImportValue: !Sub "${PileReseau}-PriveB"
      TargetGroupARNs:
        - !Ref GroupeCible
      HealthCheckType: ELB
      HealthCheckGracePeriod: 180
  PolitiqueCpu:
    Type: AWS::AutoScaling::ScalingPolicy
    Properties:
      AutoScalingGroupName: !Ref GroupeAutoScaling
      PolicyType: TargetTrackingScaling
      TargetTrackingConfiguration:
        PredefinedMetricSpecification:
          PredefinedMetricType: ASGAverageCPUUtilization
        TargetValue: 50

Outputs:
  AdresseSite:
    Value: !Sub "http://${Alb.DNSName}"
```

Points à vérifier en le lisant :

- `Fn::ImportValue` est écrit sous sa forme longue, car la forme courte `!ImportValue` ne peut pas contenir directement un `!Sub` en forme courte.
- Le paramètre `ImageAmi`, de type paramètre SSM, récupère au déploiement la dernière AMI Amazon Linux 2023 publiée par AWS : aucun identifiant d'AMI en dur.
- `DeletionPolicy: Snapshot` sur la base et `Retain` sur le compartiment : supprimer la pile ne détruit pas les données sans le vouloir. `DeletionProtection: true` empêche aussi la suppression directe de la base.
- Les données utilisateur écrivent la configuration (compartiment, adresse de la base, ARN du secret) ; l'installation de l'application elle-même (port 8080, route `/sante`) dépend de votre code et n'est pas montrée.
- `ObjectOwnership: BucketOwnerEnforced` n'est pas précisé : c'est déjà le réglage par défaut des nouveaux compartiments.
- L'écouteur est en HTTP pour rester simple. En production : écouteur HTTPS 443 avec un certificat ACM et redirection du port 80.

## Étape 4 — Déployer et tester

```bash
aws sts get-caller-identity
aws cloudformation deploy --template-file reseau.yaml --stack-name smk-reseau \
  --tags Projet=smk-notes Environnement=dev
aws cloudformation deploy --template-file application.yaml --stack-name smk-app \
  --capabilities CAPABILITY_IAM \
  --tags Projet=smk-notes Environnement=dev
aws cloudformation describe-stacks --stack-name smk-app --query "Stacks[0].Outputs"
```

Tests de recette :

1. L'URL `AdresseSite` répond ; les deux cibles sont saines.
2. Une instance résiliée est écartée par l'ALB et remplacée par l'Auto Scaling.
3. Depuis Session Manager : lire un objet du compartiment réussit, en supprimer un renvoie `AccessDenied` (moindre privilège).
4. La base n'est joignable que depuis les instances.
5. CloudTrail montre les créations avec l'identité qui a déployé.

## Étape 5 — La checklist de coûts et de sécurité

**Coûts**

- [ ] Budget mensuel avec alertes (réel et prévisionnel) créé avant le déploiement.
- [ ] Étiquettes `Projet` et `Environnement` sur les deux piles, activées pour la répartition des coûts.
- [ ] Postes horaires identifiés : NAT, ALB, instances, base Multi-AZ, IPv4 publiques.
- [ ] Rétention des journaux fixée ; cycle de vie S3 pour les anciennes versions.
- [ ] Tailles modestes, ajustées après mesure ; Multi-AZ désactivable en développement.
- [ ] Procédure de nettoyage écrite et testée.

**Sécurité**

- [ ] Compte racine avec MFA, sans clé d'accès ; identités humaines nominatives avec MFA.
- [ ] Rôle d'application au moindre privilège ; aucune clé d'accès sur les instances ; IMDSv2 imposé.
- [ ] Aucun port d'administration ouvert ; Session Manager uniquement.
- [ ] Groupes de sécurité chaînés ; base non publique, en sous-réseaux sans route Internet.
- [ ] Chiffrement : S3 (SSE-KMS), base (`StorageEncrypted`), volumes EBS (chiffrement par défaut activé dans la région).
- [ ] Blocage de l'accès public S3, ACL désactivées, gestion des versions active.
- [ ] Secret de la base dans Secrets Manager, jamais dans le code.
- [ ] Journal de suivi CloudTrail multirégion ; alarmes CloudWatch sur les erreurs 5xx et le processeur.
- [ ] HTTPS avant toute mise en production.

## Étape 6 — Nettoyer

1. Passer `DeletionProtection` à `false` dans le modèle, redéployer, puis supprimer la pile `smk-app` ; supprimer l'instantané final de la base s'il est inutile.
2. Vider (anciennes versions comprises) puis supprimer le compartiment conservé (`Retain`).
3. Supprimer la pile `smk-reseau` (impossible tant que `smk-app` importe ses exports).
4. Vérifier avec l'éditeur d'étiquettes qu'il ne reste rien de `Projet=smk-notes`, et surveiller la facture.

## Pour aller plus loin

HTTPS avec ACM et Route 53, une NAT par zone, un service ECS Fargate à la place des instances, des alarmes et une rubrique SNS dans le modèle, et un pipeline (cfn-lint, jeu de modifications relu, application).

## À retenir

- Une architecture à trois niveaux sépare **entrée** (ALB public), **application** (Auto Scaling privé) et **données** (RDS isolée, S3 privé), chacun sur deux zones.
- Les groupes de sécurité chaînés et les sous-réseaux sans route Internet appliquent la défense en profondeur.
- Le rôle de l'application n'accorde que les actions et ressources nécessaires ; aucun secret ni clé dans le code.
- Deux piles CloudFormation reliées par des exports rendent l'ensemble reproductible et supprimable.
- La checklist de coûts et de sécurité, et la procédure de nettoyage, font partie du livrable au même titre que le modèle.
"""

# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------
QUIZ_M3 = [
    ("single", "Qu'est-ce qu'une AMI ?", None,
     ["Un type d'instance optimisé pour la mémoire", "Le modèle (système et logiciels) à partir duquel une instance démarre",
      "Une adresse IP fixe", "Un volume de sauvegarde"], [1],
     "Une Amazon Machine Image contient le système d'exploitation et la configuration de départ d'une instance. Elle est régionale : son identifiant diffère d'une région à l'autre."),
    ("multiple", "Quelles pratiques améliorent la sécurité d'accès à une instance EC2 ?", None,
     ["Utiliser Session Manager plutôt qu'un port SSH ouvert", "Ouvrir le port 22 à 0.0.0.0/0 pour ne jamais être bloqué",
      "Imposer IMDSv2", "Attacher un rôle IAM via un profil d'instance plutôt que copier des clés d'accès"], [0, 2, 3],
     "Session Manager évite d'exposer un port d'administration, IMDSv2 protège le service de métadonnées contre le vol d'identifiants, et le rôle fournit des identifiants temporaires. Ouvrir SSH à tout Internet expose l'instance aux attaques automatisées."),
    ("single", "Un volume EBS créé dans la zone eu-west-3a peut-il être attaché directement à une instance de eu-west-3b ?", None,
     ["Oui, les volumes EBS sont régionaux", "Non : il faut passer par un instantané pour créer un volume dans l'autre zone",
      "Oui, à condition qu'il soit chiffré", "Non, il faut copier le volume dans une autre région"], [1],
     "Un volume EBS est lié à sa zone de disponibilité. Pour le « déplacer », on crée un instantané (stocké au niveau de la région) puis un nouveau volume dans la zone voulue."),
    ("true_false", "Les données du stockage d'instance (instance store) sont conservées quand l'instance est arrêtée puis redémarrée.", None,
     ["Vrai", "Faux"], [1],
     "Le stockage d'instance est éphémère : son contenu est perdu à l'arrêt ou à la résiliation de l'instance. Pour des données persistantes, on utilise EBS, S3 ou une base de données."),
    ("single", "Quel est le rôle des contrôles de santé d'un groupe cible ?", None,
     ["Mesurer le coût de chaque instance", "N'envoyer le trafic qu'aux cibles qui répondent correctement",
      "Mettre à jour le système des instances", "Chiffrer le trafic entre l'ALB et les instances"], [1],
     "L'équilibreur interroge chaque cible (par exemple GET /sante) ; une cible qui échoue plusieurs fois est retirée du trafic jusqu'à ce qu'elle redevienne saine. Avec le type de contrôle ELB, l'Auto Scaling la remplace."),
    ("single", "Quel équilibreur de charge choisir pour router /api/* et /admin/* vers deux groupes de serveurs différents ?", None,
     ["Network Load Balancer", "Gateway Load Balancer", "Application Load Balancer", "Une passerelle NAT"], [2],
     "Le routage selon le chemin de l'URL est une fonctionnalité de couche 7 (HTTP), propre à l'Application Load Balancer. Le NLB travaille en couche 4 et ne lit pas les chemins HTTP."),
    ("single", "Un groupe d'Auto Scaling a min 2, souhaité 2, max 6, avec une politique de suivi de cible à 50 % de processeur moyen. Le processeur moyen monte à 90 % de façon durable. Que se passe-t-il ?", None,
     ["Rien, la capacité souhaitée est fixe", "L'ASG ajoute des instances, sans dépasser 6",
      "L'ASG remplace les instances par un type plus gros", "L'ASG ajoute des instances sans limite"], [1],
     "Le suivi de cible augmente la capacité souhaitée pour ramener la métrique vers 50 %, dans la limite du maximum (6). L'ASG ne change pas le type des instances : il en ajoute."),
    ("single", "Pourquoi une application derrière un groupe d'Auto Scaling doit-elle être « sans état » ?", None,
     ["Pour consommer moins de mémoire", "Parce que les instances peuvent être créées ou supprimées à tout moment",
      "Parce que l'ALB refuse les cookies", "Pour éviter de payer le stockage EBS"], [1],
     "Une instance peut disparaître (réduction de capacité, remplacement) : les fichiers et sessions stockés localement seraient perdus. On les place dans S3, une base ou un cache partagé."),
    ("multiple", "Quelles affirmations sur Amazon S3 sont exactes ?", None,
     ["Les « dossiers » sont des préfixes de clés", "Le nom d'un compartiment doit être unique au niveau mondial",
      "Un compartiment se monte comme un disque EBS", "Le blocage de l'accès public est activé par défaut sur les nouveaux compartiments"], [0, 1, 3],
     "S3 est un stockage d'objets à espace de noms plat : la console affiche les préfixes comme des dossiers. Les noms de compartiments sont uniques dans la partition, et le blocage de l'accès public est activé par défaut. S3 n'est pas un disque bloc : on y accède par des requêtes HTTP."),
    ("single", "Comment permettre à un client de télécharger une facture privée pendant 10 minutes, sans lui donner d'identité AWS ?", None,
     ["Rendre le compartiment public pendant 10 minutes", "Lui envoyer les clés d'accès de l'application",
      "Générer une URL présignée valable 600 secondes", "Désactiver le chiffrement de l'objet"], [2],
     "Une URL présignée autorise une opération précise sur un objet précis, pour une durée limitée, avec les droits de l'identité qui l'a signée. Le compartiment reste privé et aucune clé n'est partagée."),
]

QUIZ_M4 = [
    ("single", "Quelle option RDS fournit une instance de secours dans une autre zone avec bascule automatique ?", None,
     ["Réplica en lecture", "Multi-AZ", "Instantané manuel", "Stockage à augmentation automatique"], [1],
     "Le déploiement Multi-AZ maintient une instance de secours, alimentée par réplication synchrone, et bascule automatiquement en cas de panne. Les réplicas en lecture, asynchrones, servent surtout à répartir les lectures."),
    ("multiple", "Quelles bonnes pratiques s'appliquent à une base RDS de production ?", None,
     ["Accès public désactivé", "Placement dans des sous-réseaux privés", "Groupe de sécurité ouvert à 0.0.0.0/0 sur le port de la base",
      "Mot de passe principal géré dans Secrets Manager"], [0, 1, 3],
     "La base doit rester privée, joignable seulement depuis les serveurs d'application (groupe de sécurité source), et son mot de passe ne doit apparaître ni dans le code ni dans les commandes. Ouvrir le port à tout Internet est une faille majeure."),
    ("single", "Que crée une restauration RDS à un instant donné ?", None,
     ["Elle écrase la base existante", "Une nouvelle instance de base de données", "Un réplica en lecture", "Un fichier SQL dans S3"], [1],
     "La restauration crée une nouvelle instance avec son propre point de terminaison ; l'application doit ensuite être reconfigurée pour l'utiliser. La base d'origine n'est pas modifiée."),
    ("single", "Dans DynamoDB, quelle opération est à privilégier pour lire les notes d'une équipe donnée ?", None,
     ["Scan avec un filtre sur l'équipe", "Query sur la clé de partition equipe", "Une jointure avec la table des équipes", "GetItem sans clé"], [1],
     "Query cible directement une partition (et éventuellement une plage de clés de tri) : c'est efficace. Scan lit toute la table avant de filtrer, ce qui est lent et coûteux ; DynamoDB n'a pas de jointures."),
    ("true_false", "Le délai d'exécution maximal d'une fonction Lambda permet d'y faire tourner un traitement d'une heure.", None,
     ["Vrai", "Faux"], [1],
     "Le délai maximal d'une invocation Lambda est de 15 minutes d'après la documentation actuelle. Un traitement d'une heure relève plutôt de conteneurs (ECS/Fargate, AWS Batch) ou d'EC2."),
    ("single", "À quoi sert le rôle d'exécution d'une fonction Lambda ?", None,
     ["À choisir la mémoire de la fonction", "À définir les services AWS que le code de la fonction peut appeler",
      "À autoriser les utilisateurs à modifier la fonction", "À déclencher la fonction toutes les heures"], [1],
     "Le rôle d'exécution, endossé par le service Lambda, fournit au code des identifiants temporaires limités à ses politiques (par exemple écrire ses journaux et lire une table DynamoDB)."),
    ("single", "Que doit renvoyer un gestionnaire Lambda derrière une API HTTP d'API Gateway pour répondre « 404 » ?", None,
     ["print(404)", "{\"statusCode\": 404, \"body\": \"...\"}", "raise Exception(404)", "return 404"], [1],
     "Avec l'intégration proxy, la fonction renvoie un dictionnaire comprenant statusCode, éventuellement headers, et body sous forme de chaîne. API Gateway le transforme en réponse HTTP."),
    ("single", "Pourquoi préciser --source-arn dans aws lambda add-permission pour API Gateway ?", None,
     ["Pour accélérer l'invocation", "Pour que seule votre API puisse invoquer la fonction",
      "Pour activer la journalisation", "Parce que le principal est inconnu sans cela"], [1],
     "La permission est une politique basée sur la ressource. Sans condition sur l'ARN source, le principal apigateway.amazonaws.com serait autorisé de façon trop large ; --source-arn la limite à votre API."),
    ("multiple", "Dans ECS, quelles affirmations sur les rôles sont exactes ?", None,
     ["Le rôle d'exécution de tâche permet de télécharger l'image depuis ECR et d'écrire les journaux",
      "Le rôle de tâche fournit les identifiants utilisés par le code de l'application",
      "Il faut copier des clés d'accès dans l'image pour accéder à S3",
      "Le rôle d'exécution permet de lire les secrets référencés dans la définition de tâche"], [0, 1, 3],
     "ECS distingue le rôle d'exécution (utilisé par l'agent : image, journaux, secrets injectés) et le rôle de tâche (utilisé par votre code). Aucune clé d'accès ne doit figurer dans une image."),
    ("single", "Quel est l'intérêt principal d'AWS Fargate ?", None,
     ["Il remplace Kubernetes", "Il exécute les conteneurs sans que vous gériez les serveurs sous-jacents",
      "Il stocke les images de conteneurs", "Il rend les conteneurs gratuits"], [1],
     "Avec Fargate, vous déclarez processeur et mémoire par tâche, et AWS fournit la capacité : plus d'instances à dimensionner ni à corriger. Les images sont stockées dans ECR ; Fargate fonctionne avec ECS et EKS."),
]

QUIZ_M5 = [
    ("single", "Quelle métrique d'une instance EC2 n'est PAS fournie par défaut par CloudWatch ?", None,
     ["CPUUtilization", "NetworkIn", "L'utilisation de la mémoire", "StatusCheckFailed"], [2],
     "La mémoire et l'occupation des disques ne sont visibles que depuis le système d'exploitation : il faut installer l'agent CloudWatch pour les collecter. Processeur, réseau et contrôles d'état sont fournis par l'hyperviseur."),
    ("single", "Une alarme a --evaluation-periods 3 et --datapoints-to-alarm 2. Quand passe-t-elle en ALARM ?", None,
     ["Dès le premier dépassement", "Quand au moins 2 des 3 dernières périodes dépassent le seuil",
      "Après 3 dépassements consécutifs uniquement", "Après 2 heures"], [1],
     "La règle « M sur N » déclenche l'alarme si M points (2) parmi les N dernières périodes (3) dépassent le seuil. Elle filtre les pics isolés sans exiger des dépassements consécutifs."),
    ("single", "Par défaut, combien de temps un groupe de journaux CloudWatch Logs conserve-t-il les événements ?", None,
     ["7 jours", "30 jours", "90 jours", "Indéfiniment"], [3],
     "Sans politique de rétention, les journaux sont conservés indéfiniment, ce qui augmente le coût de stockage. Il faut fixer une rétention adaptée à chaque groupe."),
    ("multiple", "Quelles informations trouve-t-on dans un événement CloudTrail ?", None,
     ["L'identité qui a fait l'appel", "Le nom de l'action d'API", "Le contenu des fichiers lus dans S3", "L'adresse IP source"], [0, 1, 3],
     "CloudTrail enregistre qui (userIdentity), quoi (eventName, eventSource), quand, d'où (sourceIPAddress) et avec quels paramètres. Il ne contient pas le contenu des données lues."),
    ("true_false", "Les événements de données (par exemple la lecture d'objets S3) sont enregistrés par défaut par CloudTrail.", None,
     ["Vrai", "Faux"], [1],
     "Par défaut, CloudTrail enregistre les événements de gestion. Les événements de données doivent être activés explicitement dans un journal de suivi, de façon ciblée car ils peuvent être très nombreux."),
    ("single", "Dans le chiffrement d'enveloppe avec KMS, qu'est-ce qui est stocké à côté des données chiffrées ?", None,
     ["La clé KMS en clair", "La clé de données chiffrée", "Le mot de passe de l'utilisateur", "Rien du tout"], [1],
     "Le service chiffre les données avec une clé de données, puis conserve uniquement la version chiffrée de cette clé. Pour lire, il faut demander à KMS de la déchiffrer, ce qui exige kms:Decrypt sur la clé KMS."),
    ("single", "Que se passe-t-il pour les données chiffrées avec une clé KMS une fois cette clé supprimée ?", None,
     ["Elles sont automatiquement rechiffrées avec une autre clé", "Elles deviennent irrécupérables",
      "Elles sont déchiffrées et restent lisibles", "AWS les restaure sur demande"], [1],
     "Sans la clé, les clés de données chiffrées ne peuvent plus être déchiffrées : les données sont perdues. C'est pourquoi la suppression est planifiée avec un délai d'attente pendant lequel on peut l'annuler."),
    ("single", "Dans un modèle CloudFormation, quelle section est obligatoire ?", None,
     ["Parameters", "Outputs", "Resources", "Mappings"], [2],
     "Resources est la seule section obligatoire : elle décrit les ressources à créer. Les autres sections sont facultatives."),
    ("single", "Que renvoie !GetAtt IpNat.AllocationId dans le modèle réseau ?", None,
     ["Le nom logique de la ressource", "L'attribut AllocationId de l'IP Elastic créée",
      "L'ARN de la pile", "Une erreur : !GetAtt ne s'applique qu'aux paramètres"], [1],
     "!GetAtt lit un attribut d'une ressource du modèle. La passerelle NAT a besoin de l'identifiant d'allocation de l'IP Elastic, qu'elle obtient ainsi."),
    ("multiple", "Quelles pratiques protègent les données d'une pile CloudFormation ?", None,
     ["DeletionPolicy: Snapshot sur la base RDS", "Créer un jeu de modifications avant une mise à jour",
      "Modifier les ressources à la console pour aller plus vite", "DeletionPolicy: Retain sur le compartiment S3"], [0, 1, 3],
     "DeletionPolicy conserve ou sauvegarde les ressources à la suppression de la pile, et le jeu de modifications révèle les remplacements avant qu'ils n'aient lieu. Les modifications manuelles créent une dérive entre la pile et la réalité."),
]
