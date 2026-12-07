# AWS — rapport de rédaction
- Modules / leçons / questions : 5 / 15 / 50 (35 `single`, 10 `multiple`, 5 `true_false`). Durée cumulée des leçons : 635 min pour 600 annoncées.
- Métadonnées reprises de `missions2.json` (clé `aws`) : slug `aws`, niveau `intermediaire`, position 44, catégorie `cloud-devops`. La description a été rédigée ; objectifs et prérequis sont inchangés.
- Contrôles exécutés :
  - `validate_course.py content/build/aws.json` : **OK**.
  - `check_code_blocks.py` : **8 blocs vérifiés, 0 avertissement, 0 échec**. Ce sont tous des blocs Python exécutés localement, dont les sorties sont copiées telles quelles : vérificateur de politiques IAM, résumé des profils `~/.aws/config` avec configparser, plan d'adressage VPC avec ipaddress, simulation des préfixes S3, simulation de requête DynamoDB, gestionnaire Lambda testé avec un événement fabriqué (et sa correction), simulation d'alarme « 2 sur 3 ».
  - Documents JSON et YAML : un script de contrôle écrit pour l'occasion, hors dépôt (`/tmp/awsw/check_docs.py`), a examiné **21 documents, 0 erreur non attendue**. Il vérifie :
    - la syntaxe JSON, et la syntaxe YAML avec les balises CloudFormation `!Ref`, `!GetAtt`, `!Sub`, etc. ;
    - pour les politiques IAM : `Version` égale à 2012-10-17, présence d'`Effect` et d'`Action`, présence de `Resource` (ou de `Principal` pour une politique d'approbation), et aucune `Action` `*` sur `Resource` `*` ;
    - pour les 2 modèles CloudFormation (réseau, 23 ressources ; application, 14 ressources) : section `Resources` présente ; chaque `!Ref` et chaque variable `${}` de `!Sub` désigne une ressource, un paramètre ou un pseudo-paramètre ; chaque `!GetAtt` et chaque `DependsOn` désigne une ressource définie ; les politiques IAM imbriquées sont contrôlées avec les mêmes règles.

    Le script a aussi été testé sur des cas d'erreur volontaires (référence inconnue, `*`/`*`), qu'il a bien détectés. La seule erreur relevée est voulue : la politique de M2 « politiques-iam », exercice 3, que l'apprenant doit corriger (Version 2008-10-17).
- Non exécuté (ni compte AWS ni réseau) :
  - aucune commande `aws …`, `docker`, `kubectl` ou `terraform` n'a été lancée. Les sorties CLI (sts get-caller-identity, assume-role, describe-instances en tableau, s3 presign, get-secret-value, `aws --version`) et l'événement CloudTrail sont des **exemples illustratifs**, signalés comme tels dans le texte, avec des identifiants fictifs (compte 123456789012, `ASIAEXEMPLE…`, IP de documentation 203.0.113.25) ;
  - les modèles n'ont été passés ni à `cloudformation validate-template` ni à cfn-lint (non installé) : leurs propriétés sont relues à la main mais n'ont pas été validées par AWS ;
  - boto3 n'est pas installé : aucun code SDK n'est montré ;
  - le bloc Terraform est en ```text (pas de coloration HCL), relu à la main ;
  - la requête Logs Insights est également en ```text.
- Points d'attention pour la relecture :
  - Les faits susceptibles d'évoluer sont formulés avec prudence (« d'après la documentation actuelle », « exemple ») : objet S3 de 5 To au maximum, délai Lambda de 15 min au maximum, élément DynamoDB de 400 Ko, historique CloudTrail de 90 jours, délai de suppression KMS de 7 à 30 jours. Il en va de même pour les noms de types (`t3.micro`, `db.t4g.micro`, `m7g.large`), le runtime `python3.13`, l'obligation progressive de la MFA pour l'utilisateur racine et le changement de licence de Terraform en 2023 (OpenTofu). Aucun prix n'est cité.
  - Modèles CloudFormation, à confirmer par un déploiement réel : les attributs `!GetAtt Base.MasterUserSecret.SecretArn` et `${Base.Endpoint.Address}` dans `!Sub` ; le paramètre SSM `/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64` ; `Fn::ImportValue` écrit sous sa forme longue à cause de la restriction sur `!ImportValue` + `!Sub` ; l'ARN de secret géré par RDS de la forme `rds!db-…`.
  - Le script d'installation de l'application elle-même (port 8080, route `/sante`) n'est volontairement pas fourni : le texte le dit. Le mini-projet décrit l'infrastructure, pas le code de SMK Notes.
  - Il n'y a pas de leçon dédiée à Secrets Manager : il est traité dans M4 L1, avec RDS. De même, KMS et CloudTrail sont traités avec CloudWatch dans M5 L1, et les coûts avec la sécurité du compte dans M1 L2. Ces regroupements permettent de tenir en 15 leçons.
  - Longueur des leçons : M5 L2 (CloudFormation, environ 14 900 caractères) et M5 L3 (mini-projet, environ 15 800) dépassent la fourchette recommandée de 6 000 à 11 000 caractères, à cause des modèles YAML complets. Elles restent sous la limite de 16 000 du validateur. Plusieurs autres leçons font entre 11 000 et 12 500 caractères.
  - Le mini-projet n'a pas d'exercices corrigés, comme pour les autres formations. Il comprend un plan de tests de recette, une checklist et une procédure de nettoyage.
