"""Contenu de la formation « Automatiser sans coder » (SMK Academy).

Fil rouge : Léa, office manager de « Studio Kanoa », agence de communication de 12 personnes à Bordeaux.
Elle automatise les tâches répétitives de l'agence : demandes de devis, relances, reporting, onboarding.
Les outils (Zapier, Make, n8n) évoluent vite : la formation enseigne des principes valables quel que
soit l'outil, et les noms de menus peuvent différer selon les versions.
`scripts/build_seed.py --content automatisation_no_code --json` produit content/build/automatisation-no-code.json.
"""

COURSE = {
    "slug": "automatisation-no-code",
    "title": "Automatiser sans coder",
    "subtitle": "Zapier, Make et n8n.",
    "description": (
        "Reliez vos outils et automatisez vos processus sans écrire de code : repérer les tâches à "
        "automatiser, comprendre déclencheurs et actions, manipuler les données, ajouter des conditions et "
        "des boucles, connecter formulaires, tableurs, emails et messageries, intégrer l'IA, puis "
        "surveiller, sécuriser et documenter vos scénarios. Vous suivez Léa, office manager d'une agence "
        "de communication. Chaque leçon propose des exercices corrigés et chaque module se termine par un "
        "quiz noté sur 20."
    ),
    "category": "Bureautique et IA au travail",
    "category_slug": "bureautique-ia",
    "topic": "No-code",
    "cover_label": "NoCode",
    "level": "debutant",
    "duration_minutes": 360,
    "objectives": [
        "Repérer les tâches à automatiser et concevoir un scénario",
        "Comprendre déclencheurs, actions et transformation des données",
        "Connecter formulaires, tableurs, emails et messageries",
        "Ajouter conditions, boucles et étapes d'IA",
        "Surveiller, sécuriser et maintenir une automatisation",
    ],
    "prerequisites": ["Utiliser couramment un tableur et une messagerie"],
    "status": "published",
    "is_premium": True,
    "position": 72,
}

M1_L1 = r"""
## Pourquoi automatiser ?

Chaque semaine, Léa recopie les demandes de devis reçues par le formulaire du site dans un tableur, envoie un email de confirmation, prévient le commercial sur la messagerie de l'équipe et crée une tâche dans l'outil de gestion de projet. Quatre gestes, dix minutes par demande, quarante demandes par mois : près de sept heures de copier-coller, avec des oublis et des fautes de frappe.

L'**automatisation no-code** consiste à relier des applications entre elles pour qu'une tâche répétitive s'exécute toute seule, sans écrire de code, grâce à des outils visuels comme **Zapier**, **Make** ou **n8n**.

## Les bénéfices

- **Du temps libéré** pour les tâches à valeur ajoutée.
- **Moins d'erreurs** : pas de faute de recopie, pas d'oubli.
- **De la réactivité** : le client reçoit une confirmation en quelques secondes, même le week-end.
- **De la traçabilité** : chaque exécution est enregistrée.
- **Des processus homogènes** : tout le monde suit la même procédure.

## Ce qu'on peut automatiser

| Domaine | Exemples chez Studio Kanoa |
|---|---|
| Ventes | Formulaire de devis → tableur, email, notification, tâche |
| Administration | Facture reçue par email → enregistrée dans un dossier partagé et dans le tableau des dépenses |
| Communication interne | Nouveau projet → canal de messagerie créé, équipe prévenue |
| RH | Arrivée d'un salarié → comptes créés, email de bienvenue, rendez-vous planifiés |
| Reporting | Chaque lundi → chiffres de la semaine compilés et envoyés |
| Réseaux sociaux | Nouvel article de blog → publication programmée |

## Les limites

L'automatisation n'est pas une solution miracle :

- un **processus confus** automatisé reste confus, et ses erreurs se multiplient plus vite ;
- certaines tâches demandent du **jugement humain** (répondre à une réclamation délicate) ;
- une automatisation se **maintient** : une application change, un champ est renommé, et le scénario casse ;
- les outils ont un **coût** (abonnements au nombre d'exécutions ou d'opérations) ;
- les **données personnelles** circulent entre plusieurs services : il faut respecter le RGPD.

## Les trois outils de référence

| Outil | Points forts | À savoir |
|---|---|---|
| **Zapier** | Très simple, des milliers d'applications connectées | Tarification selon le nombre de tâches ; scénarios complexes plus limités |
| **Make** | Éditeur visuel puissant, logique fine (routeurs, itérateurs), bon rapport qualité-prix | Un peu plus technique |
| **n8n** | Open source, auto-hébergeable, très flexible | Demande davantage de compétences, surtout en auto-hébergement |

Les principes de cette formation s'appliquent aux trois. Léa commence avec Make, que l'agence a choisi.

## À retenir

- L'automatisation no-code relie des applications pour exécuter des tâches répétitives sans code.
- Elle fait gagner du temps, réduit les erreurs et améliore la réactivité.
- Elle a des limites : processus clair indispensable, jugement humain, maintenance, coût, données personnelles.
- Zapier, Make et n8n reposent sur les mêmes principes.

## Exercices

### Exercice 1 — Estimer le gain

Une tâche prend 6 minutes et se répète 25 fois par semaine. L'automatiser demande 4 heures de mise en place. Au bout de combien de semaines l'investissement est-il rentabilisé ?

```solution-text
Temps hebdomadaire : 6 x 25 = 150 minutes, soit 2,5 heures par semaine.
Rentabilisation : 4 / 2,5 = 1,6 semaine, soit environ deux semaines (hors coût de l'abonnement et temps
de maintenance, à prendre en compte dans le calcul complet).
```
"""

M1_L2 = r"""
## Repérer les bonnes tâches

Toutes les tâches ne méritent pas d'être automatisées. Les meilleures candidates sont :

- **répétitives** : elles reviennent souvent ;
- **régulières** : elles suivent toujours les mêmes étapes ;
- **basées sur des règles** : « si… alors… », sans jugement complexe ;
- **numériques** : les données sont déjà dans des applications ;
- **chronophages** ou **sources d'erreurs**.

## La matrice fréquence / effort

Léa liste les tâches répétitives de l'agence et les classe :

| Tâche | Fréquence | Temps | Règles claires | Priorité |
|---|---|---|---|---|
| Traitement des demandes de devis | 40/mois | 10 min | Oui | Haute |
| Classement des factures fournisseurs | 60/mois | 3 min | Oui | Haute |
| Reporting hebdomadaire | 4/mois | 45 min | Oui | Moyenne |
| Réponse aux réclamations clients | 5/mois | 30 min | Non (jugement) | À ne pas automatiser entièrement |

Elle commence par une tâche **simple** et **visible** : un premier succès convainc l'équipe.

## Cartographier le processus

Avant d'ouvrir l'outil, Léa décrit le processus actuel, étape par étape :

```text
Processus « demande de devis » (actuel)
1. Un prospect remplit le formulaire du site (nom, email, entreprise, besoin, budget)
2. Léa reçoit un email de notification
3. Elle copie les informations dans le tableur « Prospects »
4. Elle envoie un email de confirmation au prospect
5. Elle prévient le commercial sur la messagerie de l'équipe
6. Elle crée une tâche « Rappeler sous 48 h » dans l'outil de gestion de projet
```

Elle en profite pour **améliorer** le processus avant de l'automatiser : faut-il vraiment l'email intermédiaire ? Peut-on attribuer automatiquement le commercial selon le type de besoin ?

## Les questions à se poser

- **Quel événement** déclenche le processus ?
- **Quelles données** circulent, d'où viennent-elles, où vont-elles ?
- **Quelles décisions** sont prises (si le budget dépasse 10 000 €, prévenir aussi la directrice) ?
- **Quelles exceptions** peuvent survenir (email invalide, champ vide, doublon) ?
- **Qui** doit être informé si quelque chose échoue ?

## Le schéma du scénario

Léa dessine le scénario cible sur une feuille avant de le construire :

```text
[Formulaire soumis]
      ↓
[Ajouter une ligne au tableur]
      ↓
[Envoyer l'email de confirmation]
      ↓
[Budget > 10 000 € ?] ── oui ──→ [Notifier aussi la directrice]
      ↓
[Notifier le commercial]
      ↓
[Créer la tâche de rappel]
```

Ce schéma sert de référence, de documentation et de base de discussion avec l'équipe.

## À retenir

- Les bonnes candidates sont répétitives, régulières, basées sur des règles, numériques et chronophages.
- On priorise selon la fréquence, le temps gagné et la clarté des règles ; on commence simple.
- On cartographie et on améliore le processus avant de l'automatiser.
- On identifie déclencheur, données, décisions, exceptions et alertes, puis on dessine le scénario.

## Exercices

### Exercice 1 — Évaluer des tâches

Indiquez si chaque tâche est une bonne candidate à l'automatisation : (a) envoyer chaque vendredi le planning de la semaine suivante ; (b) choisir le concept créatif d'une campagne ; (c) enregistrer dans un dossier les pièces jointes des emails contenant « facture ».

```solution-text
(a) Oui : tâche régulière, à date fixe, avec des données déjà numériques.
(b) Non : décision créative qui demande du jugement humain (l'IA peut aider à générer des idées, mais le
    choix reste humain).
(c) Oui : règle claire (mot-clé, pièce jointe), tâche répétitive et chronophage. Prévoir un contrôle des
    cas ambigus (emails mal classés).
```
"""

M1_L3 = r"""
## Déclencheurs et actions

Tout scénario d'automatisation repose sur deux briques :

- le **déclencheur** (trigger) : l'événement qui lance le scénario ;
- les **actions** : ce que le scénario fait ensuite, dans une ou plusieurs applications.

```text
Déclencheur : « Nouvelle réponse au formulaire »
Action 1 : « Ajouter une ligne dans le tableur »
Action 2 : « Envoyer un email »
Action 3 : « Publier un message dans un canal »
```

Selon l'outil, on parle de **Zap** (Zapier), de **scénario** (Make) ou de **workflow** (n8n). Chaque brique s'appelle une étape, un module ou un nœud.

## Les types de déclencheurs

| Type | Fonctionnement | Exemple |
|---|---|---|
| **Instantané (webhook)** | L'application prévient l'outil dès que l'événement se produit | Formulaire soumis, paiement reçu |
| **Par interrogation (polling)** | L'outil vérifie régulièrement s'il y a du nouveau (toutes les 1 à 15 minutes selon l'offre) | Nouvel email, nouvelle ligne dans un tableur |
| **Planifié** | Le scénario s'exécute à heure fixe | Chaque lundi à 8 h |
| **Manuel** | On lance le scénario d'un clic | Générer un rapport à la demande |

Un déclencheur par interrogation introduit un **délai** : pour des notifications urgentes, on préfère un déclencheur instantané si l'application le permet.

## Les connexions

Pour agir dans une application, l'outil a besoin d'une **connexion** autorisée : Léa se connecte à son compte (souvent via une fenêtre d'autorisation OAuth) ou fournit une **clé d'API**. Bonnes pratiques :

- utiliser un **compte de service** de l'agence plutôt qu'un compte personnel, pour que le scénario ne s'arrête pas quand quelqu'un quitte l'entreprise ;
- n'accorder que les **autorisations nécessaires** ;
- ne jamais partager une clé d'API par email ou dans un document public.

## Construire et tester le premier scénario

Dans Make, Léa :

1. crée un nouveau scénario et ajoute le module déclencheur du formulaire ;
2. soumet une **réponse de test** pour que l'outil récupère un exemple de données ;
3. ajoute le module « tableur – ajouter une ligne » et associe chaque colonne au champ correspondant du formulaire (c'est le **mapping**) ;
4. ajoute l'envoi d'email en insérant le prénom du prospect dans le texte ;
5. exécute le scénario **une fois** pour vérifier chaque étape ;
6. contrôle le résultat : ligne ajoutée, email reçu, message publié ;
7. **active** le scénario.

## Le mapping des données

Le **mapping** consiste à indiquer, pour chaque champ d'une action, quelle donnée issue d'une étape précédente utiliser. Les données apparaissent sous forme de « variables » ou de « pilules » à glisser : `Prénom`, `Email`, `Budget`. Un mapping incorrect (l'email du commercial au lieu de celui du prospect) est l'erreur la plus fréquente : on vérifie toujours avec une donnée de test réaliste.

## À retenir

- Un scénario = un déclencheur + des actions ; le vocabulaire varie selon l'outil.
- Déclencheurs instantanés, par interrogation, planifiés ou manuels ; l'interrogation crée un délai.
- Les connexions utilisent de préférence un compte de service et des autorisations minimales.
- On teste avec une donnée réaliste, on vérifie le mapping, puis on active.

## Exercices

### Exercice 1 — Décomposer un scénario

Décomposez en déclencheur et actions : « Quand un client signe un devis dans l'outil de signature électronique, créer le projet dans l'outil de gestion de projet, prévenir l'équipe et envoyer la facture d'acompte. »

```solution-text
Déclencheur : « Document signé » dans l'outil de signature électronique (idéalement instantané, par
webhook).
Action 1 : créer un projet dans l'outil de gestion de projet avec le nom du client et le montant.
Action 2 : publier un message dans le canal de l'équipe.
Action 3 : créer et envoyer la facture d'acompte dans l'outil de facturation.
Avant d'activer, Léa teste avec un document signé fictif et vérifie chaque mapping.
```
"""

M2_L1 = r"""
## Les données qui circulent

Un scénario fait circuler des **données** d'une étape à l'autre. Les comprendre permet d'éviter la plupart des erreurs.

## Les types de données

| Type | Exemples | Pièges |
|---|---|---|
| Texte | Nom, email, description | Espaces en trop, majuscules incohérentes |
| Nombre | Budget, quantité | « 10 000 € » est un texte, pas un nombre |
| Date et heure | Date de la demande | Formats différents (25/12/2026 ou 2026-12-25), fuseaux horaires |
| Booléen | Vrai / faux (case cochée) | Représenté parfois par « oui », « true », « 1 » |
| Tableau (liste) | Plusieurs pièces jointes, plusieurs lignes de commande | Nécessite une boucle pour traiter chaque élément |
| Objet (collection) | Un contact avec ses champs | Accès aux champs imbriqués |

## Le format JSON

Les applications échangent souvent leurs données au format **JSON**, que les outils no-code affichent de façon lisible :

```json
{
  "prenom": "Marc",
  "email": "marc@exemple.fr",
  "entreprise": "Boulangerie Dupin",
  "budget": 8500,
  "services": ["Logo", "Site web"]
}
```

Ici, `budget` est un nombre et `services` est un tableau de deux éléments. Savoir lire ce format aide à comprendre ce que contient chaque étape.

## Inspecter les exécutions

Chaque outil permet de voir, pour chaque exécution, les **données d'entrée et de sortie** de chaque étape. C'est le premier réflexe en cas de problème : Léa ouvre l'historique, clique sur l'étape et vérifie ce qui est réellement passé.

## Les fonctions de transformation

Les outils proposent des **fonctions** pour transformer les données sans code. Exemples typiques (la syntaxe exacte varie selon l'outil) :

```text
Mettre en majuscule la première lettre :   capitalize(prenom)        → « Marc »
Mettre en minuscules :                     lower(email)              → « marc@exemple.fr »
Supprimer les espaces en trop :            trim(entreprise)
Formater une date :                        formatDate(date; "DD/MM/YYYY")
Additionner :                              budget * 1.2              → montant TTC
Remplacer :                                replace(telephone; " "; "")
Valeur par défaut si vide :                ifempty(entreprise; "Particulier")
```

Zapier propose des étapes « Formatter » dédiées ; Make et n8n offrent des fonctions directement dans les champs, et n8n permet aussi des expressions plus avancées.

## Nettoyer les données en entrée

Les données saisies par des humains sont souvent imparfaites : majuscules aléatoires, espaces, numéros de téléphone sous différents formats. Léa nettoie les données **dès le début** du scénario, pour que toutes les étapes suivantes reçoivent des valeurs propres. Elle ajoute aussi des **validations** au formulaire lui-même (champ email au bon format, budget numérique).

## Les dates et les fuseaux horaires

Les dates sont une source fréquente d'erreurs : une demande envoyée le 31 décembre à 23 h 30 en France peut apparaître le 31 à 22 h 30 en temps universel (UTC). On vérifie le **fuseau horaire** paramétré dans l'outil et dans chaque application connectée (Europe/Paris).

## À retenir

- Les données ont des types (texte, nombre, date, booléen, tableau, objet) aux pièges différents.
- Le format JSON structure les données échangées ; l'historique des exécutions montre ce qui passe réellement.
- Les fonctions de transformation nettoient, formatent et calculent sans code.
- On nettoie les données dès l'entrée et on vérifie les fuseaux horaires.

## Exercices

### Exercice 1 — Nettoyer des données

Un prospect a saisi « mARC », « Marc@Exemple.FR » et « 06 12 34 56 78 ». Indiquez les transformations à appliquer pour obtenir un prénom, un email et un téléphone propres.

```solution-text
Prénom : passer en minuscules puis mettre la première lettre en majuscule → « Marc ».
Email : supprimer les espaces et passer en minuscules → « marc@exemple.fr ».
Téléphone : supprimer les espaces → « 0612345678 » (ou le convertir au format international « +33612345678 »
si l'outil de destination l'exige).
```
"""

M2_L2 = r"""
## Les conditions et les filtres

Un scénario ne doit pas toujours faire la même chose. Les **filtres** et les **conditions** permettent d'adapter le comportement selon les données.

## Les filtres

Un **filtre** laisse passer les données seulement si une condition est remplie ; sinon, le scénario s'arrête (pour cette exécution).

```text
Filtre : « Budget est supérieur ou égal à 2 000 »
→ Les demandes inférieures ne sont pas transmises au commercial
```

Les opérateurs courants : égal à, différent de, contient, ne contient pas, commence par, supérieur, inférieur, existe, est vide, et pour les dates : avant, après.

On combine les conditions avec **ET** (toutes doivent être vraies) et **OU** (au moins une doit être vraie) :

```text
(Type de projet = « Site web » ET Budget ≥ 5 000) OU Client existant = vrai
```

## Les chemins et routeurs

Pour faire des choses **différentes** selon les cas, on crée plusieurs branches :

- Zapier : les **Paths** ;
- Make : le **Router**, avec un filtre sur chaque route ;
- n8n : les nœuds **IF** et **Switch**.

```text
[Formulaire soumis]
       ↓
   [Routeur]
   ├── Route 1 : Type = « Identité visuelle » → notifier Inès (directrice artistique)
   ├── Route 2 : Type = « Site web » → notifier Hugo (chef de projet web)
   ├── Route 3 : Type = « Réseaux sociaux » → notifier Sarah (social media)
   └── Route de repli : autre → notifier Léa pour attribution manuelle
```

La **route de repli** (fallback) traite les cas imprévus : sans elle, une demande atypique serait silencieusement ignorée.

## Éviter les doublons

Un prospect peut remplir deux fois le formulaire. Avant d'ajouter une ligne, Léa **recherche** si l'email existe déjà dans le tableur :

```text
[Rechercher une ligne où Email = email du formulaire]
    ├── Trouvée → mettre à jour la ligne (nouvelle date, nouveau besoin)
    └── Non trouvée → ajouter une nouvelle ligne
```

Ce motif « rechercher puis créer ou mettre à jour » (parfois appelé upsert) est l'un des plus utiles en automatisation.

## Les données manquantes

Que se passe-t-il si un champ facultatif est vide ? Une action peut échouer ou produire un résultat étrange (« Bonjour , »). Léa prévoit :

- des **valeurs par défaut** (« Bonjour » sans prénom si le champ est vide) ;
- des **filtres** « existe » avant les étapes qui exigent une donnée ;
- des champs **obligatoires** dans le formulaire.

## Tester tous les cas

Chaque branche doit être testée avec une donnée qui l'active, y compris la route de repli et les cas limites (budget exactement égal à 2 000, champ vide, caractères spéciaux dans le nom).

## À retenir

- Un filtre laisse passer les données si une condition est remplie ; ET et OU combinent les conditions.
- Routeurs, Paths, IF et Switch créent des branches ; une route de repli traite les cas imprévus.
- Le motif « rechercher puis créer ou mettre à jour » évite les doublons.
- On prévoit les données manquantes et on teste chaque branche et chaque cas limite.

## Exercices

### Exercice 1 — Écrire une condition

Léa veut prévenir la directrice uniquement pour les demandes de plus de 10 000 € ou provenant d'un client existant, à condition que le formulaire ne soit pas marqué « test ». Écrivez la condition.

```solution-text
(Budget > 10 000 OU Client existant = vrai) ET Formulaire de test = faux.
Les parenthèses sont essentielles : sans elles, la condition « ET Formulaire de test = faux » ne
s'appliquerait qu'à une partie de l'expression, selon l'outil.
```
"""

M2_L3 = r"""
## Les boucles et les listes

Certaines données arrivent sous forme de **listes** : plusieurs pièces jointes dans un email, plusieurs lignes dans un tableur, plusieurs produits dans une commande. Pour traiter chaque élément, on utilise une **boucle**.

## Itérer sur une liste

- Make : l'**Iterator** découpe un tableau en éléments traités un par un ; l'**Aggregator** les rassemble ensuite.
- Zapier : l'étape **Looping**.
- n8n : traite nativement chaque élément ; le nœud **Loop Over Items** (ou Split in Batches) gère les lots.

```text
[Email reçu avec pièces jointes]
       ↓
[Itérateur sur les pièces jointes]
       ↓  (pour chaque pièce jointe)
[Filtre : type = PDF]
       ↓
[Enregistrer dans le dossier « Factures / 2027 »]
       ↓
[Agrégateur : liste des fichiers enregistrés]
       ↓
[Envoyer un récapitulatif à la comptabilité]
```

## Les opérations groupées

Les opérations comptent dans la facturation des outils : traiter 500 lignes une par une peut coûter cher et dépasser les limites des applications (**quotas d'API**). Quand c'est possible, on utilise des actions **groupées** (ajouter plusieurs lignes en une fois) ou on traite par **lots**.

## Les scénarios planifiés sur des listes

Le reporting hebdomadaire de Léa fonctionne ainsi :

```text
[Chaque lundi à 8 h]
       ↓
[Rechercher les lignes du tableur « Prospects » créées depuis 7 jours]
       ↓
[Agréger : nombre de demandes, budget total, répartition par type]
       ↓
[Mettre en forme un message]
       ↓
[Envoyer dans le canal « direction »]
```

Le message obtenu :

```text
Bilan de la semaine
- 11 demandes de devis (budget total : 63 500 €)
- Identité visuelle : 4 / Site web : 5 / Réseaux sociaux : 2
- 3 demandes > 10 000 €
```

## Les délais et la planification

Certaines actions doivent attendre : relancer un prospect **trois jours** après l'envoi d'un devis s'il n'a pas répondu. Les outils proposent des étapes de **délai** (Delay, Sleep, Wait). Pour des délais longs, il est souvent plus robuste d'enregistrer une **date de relance** dans le tableur et d'utiliser un scénario planifié quotidien qui traite les relances du jour : si le scénario est modifié entre-temps, aucune relance n'est perdue.

## Les sous-scénarios

Quand une même séquence est utilisée dans plusieurs scénarios (envoyer une notification formatée, journaliser une erreur), on peut la placer dans un **sous-scénario** appelé par les autres (via un webhook ou une fonction dédiée de l'outil). Les modifications se font alors en un seul endroit.

## Les limites de volume

Les outils limitent souvent la durée d'une exécution, la taille des fichiers et le nombre d'opérations. Les applications connectées limitent aussi le nombre de requêtes par minute. Pour les gros volumes, on découpe le traitement en lots et on surveille la consommation.

## À retenir

- Une boucle traite chaque élément d'une liste ; un agrégateur rassemble les résultats.
- Les actions groupées et le traitement par lots réduisent les coûts et respectent les quotas.
- Pour les délais longs, une date enregistrée et un scénario planifié quotidien sont plus robustes.
- Les sous-scénarios mutualisent les séquences répétées ; on surveille les limites de volume.

## Exercices

### Exercice 1 — Concevoir une relance

Concevez un scénario qui relance par email les prospects ayant reçu un devis il y a au moins 5 jours sans réponse, une seule fois.

```solution-text
1. Lors de l'envoi du devis, enregistrer dans le tableur la date d'envoi et le statut « Devis envoyé ».
2. Scénario planifié chaque jour à 9 h : rechercher les lignes où statut = « Devis envoyé », date d'envoi
   ≤ aujourd'hui - 5 jours et colonne « Relancé » vide.
3. Itérer sur les lignes trouvées : envoyer l'email de relance personnalisé.
4. Mettre à jour chaque ligne : « Relancé » = date du jour (ce qui garantit une seule relance).
5. Agréger et envoyer au commercial la liste des prospects relancés.
```
"""

M3_L1 = r"""
## Formulaires et tableurs

Les **formulaires** (Google Forms, Typeform, Tally, formulaires du site) et les **tableurs** (Google Sheets, Excel en ligne, Airtable) sont au cœur de la plupart des automatisations de petites structures : le formulaire collecte, le tableur stocke.

## Bien concevoir le formulaire

Un formulaire bien conçu facilite l'automatisation :

- des **champs structurés** (liste déroulante pour le type de projet plutôt qu'un champ libre) ;
- des **validations** (format email, nombre pour le budget) ;
- des champs **obligatoires** pour les données indispensables ;
- un **identifiant** caché éventuel (source de la campagne) ;
- une **case de consentement** et un lien vers la politique de confidentialité, conformément au RGPD.

## Structurer le tableur comme une base

Un tableur qui sert de base de données doit respecter quelques règles :

```text
- Une ligne = un enregistrement (un prospect)
- Une colonne = un champ, avec un titre unique et stable sur la première ligne
- Pas de cellules fusionnées, pas de lignes vides, pas de totaux au milieu des données
- Une colonne identifiant unique (email ou numéro)
- Une colonne date de création et une colonne statut
- Les calculs et graphiques dans un autre onglet
```

Renommer ou déplacer une colonne utilisée par un scénario peut le **casser** : Léa protège la ligne de titres et prévient l'équipe.

## Airtable et les bases no-code

Des outils comme **Airtable** (ou des équivalents) combinent la simplicité d'un tableur et la rigueur d'une base de données : types de champs (date, email, liste, pièce jointe), liens entre tables (un client a plusieurs projets), vues filtrées, formulaires intégrés et automatisations natives. Pour des données plus structurées, Léa migre son suivi des prospects vers une base de ce type.

## Les opérations courantes

| Opération | Usage |
|---|---|
| Ajouter une ligne | Enregistrer une nouvelle demande |
| Rechercher une ligne | Vérifier l'existence d'un prospect |
| Mettre à jour une ligne | Changer un statut, ajouter une date |
| Déclencher sur nouvelle ligne | Lancer un scénario quand une ligne est ajoutée |
| Déclencher sur ligne modifiée | Réagir au passage d'un statut à « Gagné » |

## Le déclencheur « ligne modifiée »

C'est un déclencheur puissant mais délicat : une modification manuelle anodine peut relancer le scénario. Léa ajoute un **filtre** précis (le statut vient de passer à « Gagné » et la colonne « Projet créé » est vide) et met à jour cette colonne à la fin du scénario, pour ne pas créer deux projets.

## Exemple complet

```text
[Nouvelle réponse au formulaire « Demande de devis »]
   ↓
[Nettoyer prénom, email, téléphone]
   ↓
[Rechercher dans « Prospects » par email]
   ├── trouvé → mettre à jour (date, besoin, budget)
   └── non trouvé → créer la ligne (statut « Nouveau »)
   ↓
[Routeur selon le type de projet → notifier le bon responsable]
```

## À retenir

- Le formulaire collecte, le tableur stocke : ils sont au cœur des automatisations simples.
- Un formulaire structuré et validé facilite l'automatisation ; le consentement RGPD est recueilli.
- Le tableur suit les règles d'une base : une ligne par enregistrement, titres stables, identifiant unique.
- Le déclencheur « ligne modifiée » exige des filtres précis pour éviter les exécutions en double.

## Exercices

### Exercice 1 — Corriger un tableur

Le tableur de suivi de l'agence contient des cellules fusionnées par mois, des totaux en bas de chaque mois et des titres de colonnes qui changent selon les onglets. Proposez une structure adaptée à l'automatisation.

```solution-text
Un seul onglet « Données » avec une ligne par prospect et des colonnes fixes : ID, date de création,
prénom, nom, email, entreprise, type de projet, budget, statut, responsable, date de relance.
Pas de fusion ni de totaux dans cet onglet ; le mois se déduit de la date de création.
Un onglet « Synthèse » séparé calcule les totaux par mois avec des formules ou un tableau croisé
dynamique. La ligne de titres est protégée.
```
"""

M3_L2 = r"""
## Emails et messageries

L'**email** et les **messageries d'équipe** (Slack, Microsoft Teams, Google Chat) sont les canaux les plus utilisés dans les automatisations : pour notifier, confirmer, relancer ou collecter des informations.

## Envoyer des emails automatiques

Pour les emails envoyés aux clients, Léa veille à :

- **personnaliser** : prénom, nom de l'entreprise, détails de la demande ;
- utiliser une **adresse d'expédition** professionnelle et cohérente (par exemple contact@studiokanoa.fr) ;
- soigner le **contenu** : clair, poli, avec les prochaines étapes ;
- éviter l'aspect « robot » : ton humain, signature réelle ;
- respecter le **RGPD** : les emails transactionnels (confirmation d'une demande) sont légitimes ; les emails de prospection obéissent à des règles de consentement.

```text
Objet : Votre demande de devis – Studio Kanoa

Bonjour {{prénom}},

Merci pour votre demande concernant {{type de projet}} pour {{entreprise}}.
{{responsable}} vous contactera d'ici 48 heures ouvrées pour échanger sur votre projet.

En attendant, vous pouvez découvrir nos réalisations : https://studiokanoa.fr/projets

Bien cordialement,
Léa Martin – Studio Kanoa
```

## La délivrabilité

Pour que les emails ne finissent pas en indésirables :

- envoyer depuis le **domaine** de l'agence, correctement configuré (enregistrements SPF, DKIM et DMARC, à paramétrer avec le prestataire de messagerie) ;
- passer par un service d'envoi adapté pour les volumes importants ;
- éviter les envois massifs depuis une boîte personnelle ;
- limiter les liens et les pièces jointes lourdes.

## Traiter les emails entrants

Un scénario peut **surveiller une boîte** ou un libellé et agir sur les emails reçus :

```text
[Nouvel email dans la boîte « factures@ » avec pièce jointe]
   ↓
[Itérer sur les pièces jointes PDF]
   ↓
[Enregistrer dans « Comptabilité / Factures fournisseurs / {{année}}-{{mois}} »]
   ↓
[Ajouter une ligne dans le tableau des dépenses : date, expéditeur, nom du fichier]
   ↓
[Appliquer le libellé « Traité »]
```

Une adresse **dédiée** (factures@) simplifie énormément le tri.

## Notifier l'équipe sur la messagerie

Les notifications dans un canal d'équipe sont efficaces… tant qu'elles ne sont pas trop nombreuses. Léa applique quelques règles :

- un **canal dédié** par type de notification (#prospects, #alertes-automatisations) ;
- des messages **courts et actionnables** : qui, quoi, lien direct vers l'élément ;
- **mentionner** la bonne personne uniquement quand une action est attendue ;
- regrouper les informations non urgentes dans un **récapitulatif** quotidien plutôt qu'un message par événement.

```text
Nouvelle demande de devis
Boulangerie Dupin – Site web – 8 500 €
Responsable : @Hugo – à rappeler avant jeudi
Voir la fiche : https://...
```

## Les messages interactifs

Certaines messageries permettent des **boutons** (« Accepter », « Refuser ») qui déclenchent un autre scénario : une note de frais soumise est validée d'un clic par la responsable. Cela crée des **processus d'approbation** simples.

## À retenir

- Les emails automatiques sont personnalisés, professionnels, humains et conformes au RGPD.
- La délivrabilité repose sur un domaine bien configuré (SPF, DKIM, DMARC) et des envois adaptés.
- Un scénario peut traiter les emails entrants ; une adresse dédiée simplifie le tri.
- Les notifications d'équipe sont ciblées, courtes et actionnables ; les boutons permettent des approbations.

## Exercices

### Exercice 1 — Améliorer une notification

Réécrivez cette notification envoyée dans le canal général à chaque nouvelle ligne : « Nouvelle ligne ajoutée dans le tableur ».

```solution-text
Envoyer la notification dans un canal dédié (#prospects) avec les informations utiles et l'action :
« Nouvelle demande : Boulangerie Dupin – Site web – 8 500 €. @Hugo, à rappeler avant jeudi.
Fiche : [lien] ». Pour les demandes non prioritaires, regrouper plutôt les informations dans un
récapitulatif quotidien.
```
"""

M3_L3 = r"""
## Webhooks et API

Quand une application n'a pas d'intégration prête à l'emploi dans l'outil no-code, on peut souvent la connecter grâce aux **webhooks** et aux **API**. Ces notions paraissent techniques, mais leur usage reste accessible sans programmer.

## L'API

Une **API** (interface de programmation) permet à deux logiciels de communiquer. L'application publie une documentation qui indique les **requêtes** possibles :

| Méthode | Usage | Exemple |
|---|---|---|
| GET | Lire des données | Récupérer la liste des clients |
| POST | Créer | Créer une facture |
| PUT / PATCH | Modifier | Mettre à jour un contact |
| DELETE | Supprimer | Supprimer une tâche |

Une requête comporte une **adresse** (URL de l'endpoint), une **méthode**, des **en-têtes** (dont l'authentification, souvent une clé d'API) et parfois un **corps** en JSON.

## Le module HTTP

Les trois outils proposent un module **HTTP** (« Webhooks by Zapier » / « HTTP request », module HTTP de Make, nœud HTTP Request de n8n) qui permet d'appeler n'importe quelle API :

```text
Méthode : POST
URL : https://api.outil-facturation.example/v1/invoices
En-têtes : Authorization: Bearer {{clé API stockée dans les connexions}}
           Content-Type: application/json
Corps :
{
  "client": "{{entreprise}}",
  "montant": {{montant}},
  "description": "Acompte 30 % – {{nom du projet}}"
}
```

La réponse de l'API (par exemple l'identifiant de la facture créée) peut être utilisée dans les étapes suivantes.

## Le webhook

Un **webhook** est une URL fournie par l'outil no-code, à laquelle une autre application **envoie** des données quand un événement se produit. C'est le principe des déclencheurs instantanés.

```text
1. Dans Make, Léa crée un module « Webhook personnalisé » → l'outil génère une URL unique.
2. Dans l'outil de signature électronique, elle colle cette URL dans les paramètres de notification.
3. À chaque document signé, l'outil envoie les données au webhook, ce qui lance le scénario.
```

## La sécurité des webhooks

Toute personne qui connaît l'URL d'un webhook peut lui envoyer des données. Précautions :

- garder l'URL **confidentielle** ;
- vérifier une **signature** ou un **secret** envoyé par l'application émettrice quand elle le propose ;
- **valider** les données reçues (champs attendus, valeurs plausibles) avant d'agir.

## Lire une documentation d'API

Léa apprend à repérer dans une documentation : l'URL de base, la méthode d'**authentification**, les **endpoints** utiles, les champs obligatoires, les **limites** de requêtes, et les exemples de requêtes et de réponses. Elle teste d'abord ses requêtes sur des données fictives ou dans un environnement de test si l'application en propose un.

## Les codes de réponse

| Code | Signification |
|---|---|
| 200, 201 | Succès (201 : ressource créée) |
| 400 | Requête incorrecte (champ manquant, format invalide) |
| 401, 403 | Authentification refusée ou droits insuffisants |
| 404 | Ressource introuvable (mauvaise URL ou identifiant) |
| 429 | Trop de requêtes (limite atteinte) : attendre et réessayer |
| 500 et plus | Erreur du serveur de l'application |

## À retenir

- Une API permet à deux logiciels de communiquer par des requêtes (GET, POST, PUT/PATCH, DELETE).
- Le module HTTP appelle n'importe quelle API documentée, avec authentification et corps JSON.
- Un webhook reçoit les données envoyées par une application lors d'un événement.
- URL confidentielle, vérification de signature et validation des données sécurisent les webhooks ; les codes de réponse aident à diagnostiquer.

## Exercices

### Exercice 1 — Diagnostiquer une erreur d'API

Le module HTTP de Léa renvoie successivement les codes 401, puis (après correction) 400 avec le message « field 'amount' is required ». Que doit-elle corriger à chaque étape ?

```solution-text
401 : l'authentification est refusée ; vérifier la clé d'API (expirée, mal copiée, mauvais format de
l'en-tête Authorization) et ses droits.
400 « field 'amount' is required » : la requête est incomplète ; le champ s'appelle « amount » dans
l'API (et non « montant ») ; renommer le champ dans le corps JSON et vérifier qu'il contient bien un
nombre.
```
"""

M4_L1 = r"""
## Intégrer l'IA dans les automatisations

Les outils no-code proposent des modules pour appeler des **modèles d'IA générative** (comme Claude, GPT ou Gemini, via leur API ou des intégrations dédiées). L'IA peut traiter ce que les règles classiques gèrent mal : du **texte libre**.

## Ce que l'IA apporte

| Usage | Exemple chez Studio Kanoa |
|---|---|
| **Classer** | Déterminer le type de projet d'après la description libre d'un prospect |
| **Extraire** | Récupérer le montant, la date et le fournisseur d'une facture |
| **Résumer** | Résumer un long brief client en cinq points |
| **Rédiger** | Proposer un brouillon de réponse personnalisée |
| **Traduire** | Traduire un message d'un client étranger |
| **Analyser le ton** | Repérer un email mécontent pour le traiter en priorité |

## Un exemple de classement

```text
[Nouvelle demande du formulaire, champ « Décrivez votre projet » en texte libre]
   ↓
[Module IA – consigne :]
   « Classe la demande suivante dans une seule catégorie parmi : Identité visuelle,
   Site web, Réseaux sociaux, Autre. Réponds uniquement par le nom de la catégorie.
   Demande : {{description}} »
   ↓
[Routeur selon la réponse de l'IA → responsable adapté ; route de repli si réponse inattendue]
```

## Obtenir des réponses exploitables

Pour qu'une étape d'IA s'intègre dans un scénario, sa réponse doit être **prévisible** :

- donner une **consigne précise** et le contexte nécessaire ;
- imposer un **format de sortie** : une catégorie parmi une liste, ou du JSON avec des champs définis ;
- donner des **exemples** de réponses attendues ;
- demander de répondre « Inconnu » quand l'information n'est pas présente, plutôt que d'inventer ;
- utiliser, quand l'outil le permet, les fonctions de **sortie structurée** qui garantissent un JSON valide.

```text
Consigne d'extraction :
« Extrais de la facture ci-dessous les informations suivantes et réponds uniquement en JSON :
{"fournisseur": texte, "date": "AAAA-MM-JJ", "montant_ttc": nombre, "numero": texte}.
Si une information est absente, mets null. Ne devine pas. »
```

## Garder l'humain dans la boucle

L'IA peut se tromper ou inventer (« halluciner »). Léa applique une règle : **plus l'enjeu est élevé, plus le contrôle humain est fort**.

- Classement d'une demande : automatique, avec route de repli et vérification hebdomadaire.
- Extraction de montants de factures : vérifiée par la comptabilité avant paiement.
- Réponse à un client : l'IA rédige un **brouillon**, un humain relit et envoie.

## Données et confidentialité

Envoyer des données à un service d'IA, c'est les transmettre à un tiers. Léa vérifie les **conditions d'utilisation** du fournisseur (conservation des données, utilisation pour l'entraînement des modèles, localisation), privilégie les offres professionnelles adaptées, ne transmet que les données **nécessaires** et respecte le RGPD et la confidentialité des clients.

## Le coût

Les appels aux modèles d'IA sont généralement facturés selon le volume de texte traité. Léa choisit un modèle adapté à la tâche (un modèle léger suffit souvent pour classer) et surveille la consommation.

## À retenir

- L'IA traite le texte libre : classer, extraire, résumer, rédiger, traduire, analyser le ton.
- Consignes précises, formats imposés, exemples et sorties structurées rendent les réponses exploitables.
- Plus l'enjeu est élevé, plus le contrôle humain est fort ; l'IA peut se tromper.
- On vérifie les conditions du fournisseur, on minimise les données transmises et on surveille les coûts.

## Exercices

### Exercice 1 — Écrire une consigne d'IA

Rédigez une consigne qui analyse un email client et renvoie un JSON indiquant s'il est urgent, son sujet et un résumé en une phrase.

```solution-text
« Analyse l'email client ci-dessous. Réponds uniquement avec un objet JSON de la forme :
{"urgent": true ou false, "sujet": une valeur parmi "devis", "projet en cours", "facturation",
"réclamation", "autre", "resume": une phrase de 20 mots maximum}.
Considère comme urgent un email qui signale un problème bloquant, une échéance de moins de 48 heures ou un
mécontentement fort. Si tu hésites, mets "urgent": true. Email : {{corps de l'email}} »
Dans le scénario, prévoir une route de repli si le JSON est invalide ou le sujet inattendu.
```
"""

M4_L2 = r"""
## Les erreurs et leur gestion

Une automatisation finit toujours par rencontrer une erreur : application indisponible, données inattendues, connexion expirée. Un bon scénario **anticipe** les erreurs et **prévient** quand quelque chose ne va pas.

## Les erreurs fréquentes

| Erreur | Cause typique | Prévention |
|---|---|---|
| Connexion expirée | Mot de passe changé, autorisation révoquée | Compte de service, surveillance des connexions |
| Champ manquant | Donnée vide en entrée | Validation, valeurs par défaut, filtres |
| Format invalide | Texte au lieu d'un nombre, date mal formatée | Transformation et nettoyage |
| Ressource introuvable | Élément supprimé, mauvais identifiant | Recherche préalable, gestion du « non trouvé » |
| Limite atteinte | Trop de requêtes, quota dépassé | Lots, délais, offre adaptée |
| Indisponibilité | Panne temporaire du service | Nouvelles tentatives automatiques |

## Les mécanismes de gestion d'erreurs

Les outils proposent des mécanismes pour traiter les erreurs (les noms varient) :

- **Nouvelles tentatives** (retry) : réessayer automatiquement après un délai, utile pour les pannes temporaires.
- **Gestionnaire d'erreur** : une branche spécifique qui s'exécute en cas d'échec d'une étape (Make : error handlers ; n8n : workflow d'erreur et sorties d'erreur ; Zapier : options de gestion des erreurs et alertes).
- **Ignorer** l'erreur et continuer, si l'étape est facultative.
- **Arrêter** le scénario et enregistrer l'exécution incomplète pour la relancer plus tard.

## Être alerté

Léa configure une **alerte** systématique :

```text
En cas d'erreur dans un scénario :
→ message dans le canal #alertes-automatisations avec :
   nom du scénario, étape en échec, message d'erreur, lien vers l'exécution, données concernées
→ email à Léa si l'erreur concerne un client (confirmation de devis non envoyée)
```

Une erreur silencieuse est la pire situation : un prospect n'a pas reçu de réponse et personne ne le sait.

## Rendre le scénario idempotent

Un scénario relancé après une erreur ne doit pas **créer de doublons** (deux factures, deux emails). On parle de scénario **idempotent** : l'exécuter deux fois produit le même résultat qu'une fois. Techniques : rechercher avant de créer, enregistrer un identifiant de traitement, mettre à jour un statut « traité ».

## Les journaux

Pour les processus importants, Léa tient un **journal** dans un tableur : date, scénario, élément traité, résultat. Il complète l'historique de l'outil (souvent conservé pendant une durée limitée selon l'offre) et facilite les vérifications.

## Diagnostiquer une erreur

```text
1. Lire le message d'erreur et identifier l'étape en échec
2. Ouvrir l'exécution et comparer les données d'entrée avec ce qui est attendu
3. Vérifier la connexion et les droits
4. Reproduire avec une donnée de test
5. Corriger (mapping, transformation, filtre) et retester
6. Relancer les exécutions en échec, en vérifiant l'absence de doublons
7. Noter la cause et la correction dans la documentation
```

## À retenir

- Les erreurs sont inévitables : connexions, données manquantes ou invalides, limites, pannes.
- Nouvelles tentatives, gestionnaires d'erreur, alertes et arrêts contrôlés les traitent.
- Une alerte systématique évite les erreurs silencieuses.
- Un scénario idempotent ne crée pas de doublons lorsqu'on le relance ; on diagnostique avec méthode.

## Exercices

### Exercice 1 — Concevoir une gestion d'erreur

Le scénario de facturation d'acompte échoue parfois car l'outil de facturation est momentanément indisponible. Proposez une gestion d'erreur complète.

```solution-text
1. Activer des nouvelles tentatives automatiques sur l'étape de création de facture (par exemple trois
   essais espacés de 5 minutes).
2. En cas d'échec définitif : branche d'erreur qui publie une alerte dans #alertes-automatisations avec le
   client, le montant et le lien vers l'exécution, et qui envoie un email à Léa.
3. Enregistrer le projet dans le tableur avec le statut « Facture à créer » pour un traitement manuel ou
   une relance.
4. Avant de créer la facture, rechercher si une facture d'acompte existe déjà pour ce projet, pour éviter
   un doublon lors d'une relance.
```
"""

M4_L3 = r"""
## Sécurité et conformité

Les automatisations manipulent des **accès** à de nombreuses applications et des **données** parfois sensibles (clients, salariés, factures). Une mauvaise configuration peut exposer ces données ou permettre des actions non souhaitées.

## Gérer les accès

- Utiliser des **comptes de service** ou des comptes partagés de l'entreprise pour les connexions, avec une **authentification forte** (double facteur).
- Appliquer le **moindre privilège** : n'accorder que les droits nécessaires (lecture seule si l'automatisation ne fait que lire).
- Stocker les clés d'API dans les **connexions** ou le **coffre de secrets** de l'outil, jamais en clair dans un champ de texte ou un document.
- Limiter le nombre de personnes qui peuvent **modifier** les scénarios.
- **Révoquer** les accès d'un collaborateur qui quitte l'entreprise et vérifier que les scénarios ne dépendent pas de son compte personnel.

## Le RGPD

Dès qu'une automatisation traite des **données personnelles**, le RGPD s'applique :

- **finalité** : chaque traitement a un objectif légitime et défini (répondre à une demande de devis) ;
- **minimisation** : ne faire circuler que les données nécessaires (pas besoin d'envoyer le téléphone dans la notification d'équipe) ;
- **durée de conservation** : prévoir la suppression ou l'anonymisation des données anciennes (prospects non convertis après un délai défini) ;
- **sous-traitants** : les outils no-code et les applications connectées traitent des données pour le compte de l'agence ; vérifier leurs engagements (accord de traitement des données, localisation, transferts hors Union européenne et garanties associées) ;
- **registre des traitements** : documenter les traitements automatisés ;
- **droits des personnes** : pouvoir retrouver et supprimer les données d'une personne dans toutes les applications.

## Les décisions automatisées

Le RGPD encadre les décisions **fondées exclusivement** sur un traitement automatisé qui produisent des effets importants sur les personnes (refuser une candidature, un crédit). Léa n'automatise pas ce type de décision sans intervention humaine.

## Choisir les outils

Critères de sécurité et de conformité :

- localisation des données et possibilité d'hébergement dans l'Union européenne ;
- certifications et pratiques de sécurité publiées ;
- gestion des rôles et des permissions ;
- journal d'audit des modifications ;
- possibilité d'**auto-hébergement** (n8n), qui garde les données en interne mais transfère la responsabilité de la sécurité et des mises à jour à l'entreprise.

## L'automatisation fantôme

Quand chacun crée ses propres scénarios sans coordination, l'entreprise perd la visibilité : on parle d'**automatisation fantôme** (shadow IT). Léa met en place un **inventaire** des automatisations, des règles de création et une validation des scénarios qui touchent aux données clients ou financières.

## À retenir

- Comptes de service, double facteur, moindre privilège et secrets protégés sécurisent les accès.
- Le RGPD impose finalité, minimisation, durée de conservation, maîtrise des sous-traitants et respect des droits.
- Les décisions importantes ne sont pas laissées entièrement à un traitement automatisé.
- On choisit les outils selon leurs garanties et on tient un inventaire pour éviter l'automatisation fantôme.

## Exercices

### Exercice 1 — Auditer un scénario

Un scénario créé par un ancien stagiaire utilise son compte personnel, envoie l'intégralité des données des prospects (y compris téléphone et budget) dans le canal général de la messagerie, et conserve tout indéfiniment dans un tableur partagé avec un lien public. Listez les corrections.

```solution-text
1. Remplacer les connexions par un compte de service de l'agence et révoquer les accès du stagiaire.
2. Minimiser les données de la notification (entreprise, type de projet, responsable, lien vers la fiche)
   et la publier dans un canal restreint.
3. Supprimer le lien public du tableur et limiter l'accès aux personnes concernées.
4. Définir une durée de conservation et un scénario qui supprime ou anonymise les prospects anciens.
5. Inscrire le scénario dans l'inventaire et le registre des traitements, et le documenter.
```
"""

M5_L1 = r"""
## Surveiller et maintenir

Une automatisation n'est pas terminée quand elle fonctionne : elle doit être **surveillée** et **maintenue** dans la durée. Les applications évoluent, les besoins changent, les volumes augmentent.

## Le tableau de bord des automatisations

Léa suit chaque mois :

| Indicateur | Usage |
|---|---|
| Nombre d'exécutions par scénario | Repérer une hausse anormale ou un arrêt |
| Taux d'erreur | Identifier les scénarios fragiles |
| Consommation d'opérations ou de tâches | Anticiper le dépassement de l'offre |
| Temps gagné estimé | Mesurer la valeur créée |
| Coût (abonnements, appels d'IA) | Vérifier la rentabilité |

Un scénario qui ne s'exécute plus depuis dix jours alors qu'il traitait trois demandes par jour signale un problème : le déclencheur ne fonctionne peut-être plus.

## La maintenance préventive

- **Vérifier les connexions** régulièrement (certaines autorisations expirent).
- **Suivre les annonces** des applications connectées (changements d'API, fin de support d'une version).
- **Tester** les scénarios critiques après toute modification d'une application ou d'un tableur.
- **Nettoyer** : désactiver puis supprimer les scénarios inutilisés, qui consomment des ressources et compliquent la vision d'ensemble.

## Modifier un scénario en production

Modifier un scénario actif comporte un risque. Léa suit une procédure :

```text
1. Dupliquer le scénario (ou utiliser l'environnement de test / le versionnage de l'outil)
2. Modifier la copie et la tester avec des données fictives
3. Désactiver l'ancienne version pendant la bascule, si nécessaire
4. Activer la nouvelle version et surveiller les premières exécutions
5. Conserver l'ancienne version désactivée quelques semaines avant de la supprimer
6. Mettre à jour la documentation
```

## Optimiser

Avec le temps, Léa améliore ses scénarios :

- réduire le nombre d'opérations (filtres placés tôt, actions groupées) ;
- remplacer un déclencheur par interrogation par un webhook ;
- fusionner des scénarios redondants ;
- recueillir les retours de l'équipe : l'automatisation répond-elle toujours au besoin ?

## Mesurer la valeur

```text
Scénario « demandes de devis » : 42 exécutions ce mois, 10 minutes gagnées par exécution
Temps gagné : 420 minutes, soit 7 heures
Délai de réponse moyen aux prospects : passé de 6 heures à moins d'une minute pour la confirmation
```

Ces chiffres aident à justifier les abonnements et à prioriser les prochaines automatisations.

## À retenir

- Une automatisation se surveille : exécutions, erreurs, consommation, temps gagné, coût.
- La maintenance préventive vérifie les connexions, suit les évolutions des applications et nettoie.
- Toute modification se teste sur une copie avant la mise en production, puis on surveille.
- On optimise régulièrement et on mesure la valeur créée.

## Exercices

### Exercice 1 — Interpréter des indicateurs

Le scénario de classement des factures, qui traitait environ 60 factures par mois, n'a enregistré que 4 exécutions ce mois-ci, sans aucune erreur. Que vérifier ?

```solution-text
L'absence d'erreur ne signifie pas que tout va bien. Léa vérifie : le déclencheur (la boîte factures@
reçoit-elle toujours les emails ? Le filtre sur le libellé ou l'expéditeur a-t-il changé ?), la
connexion à la messagerie (autorisation expirée ?), un changement dans les habitudes des fournisseurs
(factures envoyées à une autre adresse ou via un portail), et l'historique des emails reçus pour comparer.
```
"""

M5_L2 = r"""
## Documenter et partager

Une automatisation non documentée devient une **boîte noire** : si Léa part en congé ou quitte l'agence, personne ne sait comment elle fonctionne ni comment la réparer. La documentation est indispensable.

## La fiche d'un scénario

Pour chaque scénario, Léa rédige une fiche courte :

```text
Nom : Traitement des demandes de devis
Objectif : enregistrer chaque demande, confirmer au prospect, notifier le responsable
Propriétaire : Léa Martin (suppléant : Hugo)
Outil : Make – dossier « Ventes »
Déclencheur : nouvelle réponse au formulaire du site (webhook)
Étapes : nettoyage → recherche du prospect → création ou mise à jour → email de confirmation
         → classement par type → notification du responsable
Applications et comptes : formulaire du site, tableur « Prospects », messagerie contact@,
                          canal #prospects (compte de service automatisations@)
Données personnelles : nom, email, téléphone, entreprise, budget – conservation 3 ans
Gestion des erreurs : 3 tentatives, alerte #alertes-automatisations
Points d'attention : ne pas renommer les colonnes du tableur
Historique : v1 mars 2027, v2 mai 2027 (classement par IA)
```

## Nommer clairement

Des noms explicites facilitent la gestion : `[Ventes] Demande de devis → tableur + notification` plutôt que `Scénario 7`. Léa nomme aussi chaque étape (« Rechercher le prospect par email »), ce qui rend le schéma lisible.

## L'inventaire

L'inventaire de toutes les automatisations de l'agence tient dans un tableur : nom, objectif, propriétaire, outil, applications connectées, données sensibles, criticité, date de dernière vérification. Il sert pour la maintenance, la sécurité et le RGPD.

## Former l'équipe

Léa organise de courtes sessions pour que l'équipe :

- sache **quelles tâches** sont automatisées (pour ne pas les refaire à la main) ;
- connaisse les **règles** à respecter (ne pas modifier la structure des tableurs, utiliser les bonnes adresses) ;
- sache **signaler** un problème ;
- puisse proposer de nouvelles idées d'automatisation.

Elle forme aussi un **suppléant** capable de diagnostiquer et de corriger les scénarios principaux.

## Faire évoluer la démarche

Avec le succès des premiers scénarios, d'autres collègues veulent automatiser. Léa met en place une démarche simple :

1. Toute idée est proposée dans un tableau commun avec le temps estimé gagné.
2. Les idées sont priorisées chaque mois.
3. Les scénarios qui touchent aux données clients, financières ou RH sont validés par Léa.
4. Chaque nouveau scénario est documenté et ajouté à l'inventaire.

## À retenir

- Sans documentation, une automatisation devient une boîte noire fragile.
- Chaque scénario a une fiche : objectif, propriétaire, étapes, comptes, données, erreurs, historique.
- Des noms explicites et un inventaire facilitent la gestion.
- L'équipe est formée, un suppléant est désigné, et les nouvelles idées suivent une démarche claire.

## Exercices

### Exercice 1 — Rédiger une fiche

Rédigez la fiche du scénario de reporting hebdomadaire (rassembler les demandes de la semaine et envoyer un bilan à la direction le lundi).

```solution-text
Nom : [Direction] Bilan hebdomadaire des demandes de devis.
Objectif : informer la direction du volume et du budget des demandes de la semaine.
Propriétaire : Léa (suppléant : Hugo). Outil : Make – dossier « Reporting ».
Déclencheur : planifié chaque lundi à 8 h (fuseau Europe/Paris).
Étapes : rechercher les lignes créées depuis 7 jours → agréger (nombre, budget total, répartition par
type, demandes > 10 000 €) → mettre en forme → envoyer dans #direction.
Données : agrégées, sans données personnelles dans le message.
Erreurs : alerte dans #alertes-automatisations ; en cas d'échec, relance manuelle.
Point d'attention : dépend des colonnes « Date de création », « Type » et « Budget » du tableur.
```
"""

M5_L3 = r"""
## Le mini-projet

Vous allez concevoir, documenter et (si vous disposez d'un compte gratuit sur l'un des outils) construire une automatisation complète pour Studio Kanoa ou pour votre propre activité. Comptez deux à trois heures.

## Le cas : l'arrivée d'un nouveau collaborateur

Aujourd'hui, l'arrivée d'un salarié chez Studio Kanoa demande une douzaine d'actions manuelles, souvent oubliées : créer les comptes, prévenir l'équipe, préparer le poste, planifier les rendez-vous, envoyer les informations pratiques.

## Étape 1 : cartographier

- Listez toutes les étapes actuelles de l'arrivée d'un collaborateur.
- Identifiez celles qui sont automatisables, celles qui demandent une action humaine et celles qui doivent être validées.

## Étape 2 : concevoir

- Choisissez le **déclencheur** (par exemple une nouvelle ligne dans le tableau « Arrivées » remplie par la direction).
- Dessinez le scénario : actions, conditions (CDI ou stage, poste), délais (email de bienvenue une semaine avant), boucles éventuelles.
- Indiquez les **données** qui circulent et leur nettoyage.

## Étape 3 : fiabiliser

- Prévoyez la gestion des **erreurs** et les alertes.
- Rendez le scénario **idempotent** (pas de doublon si on le relance).
- Vérifiez la **sécurité** (comptes, droits) et le **RGPD** (données minimales, conservation).

## Étape 4 : intégrer l'IA (facultatif)

Proposez une étape d'IA utile (par exemple générer un message de bienvenue personnalisé à partir du poste et des centres d'intérêt indiqués, relu avant envoi).

## Étape 5 : documenter

Rédigez la fiche du scénario et l'entrée correspondante dans l'inventaire.

## Étape 6 : mesurer

Estimez le temps gagné par arrivée et la fréquence des arrivées, et calculez le gain annuel.

## À retenir

- Une bonne automatisation part d'un processus cartographié et amélioré.
- Elle combine déclencheur, actions, conditions, délais, gestion des erreurs et sécurité.
- Documentation et mesure de la valeur complètent le travail.

## Corrigé indicatif

```solution-text
Déclencheur : nouvelle ligne « Arrivées » avec statut « Validé » (filtre pour ignorer les brouillons).
Actions : nettoyer les données → créer le compte de messagerie et l'accès aux outils (ou créer des tâches
pour l'administrateur si la création automatique n'est pas possible) → message dans #equipe → créer les
rendez-vous d'intégration dans l'agenda → enregistrer une date d'envoi du message de bienvenue
(J-7) traitée par un scénario planifié quotidien → créer la checklist de préparation du poste.
Conditions : routeur selon le type de contrat (stage : convention et tuteur ; CDI : mutuelle et visite
médicale) et selon le poste (accès spécifiques).
Fiabilité : colonne « Traité le » mise à jour en fin de scénario (idempotence), nouvelles tentatives,
alertes en cas d'échec, compte de service avec droits limités, données minimales.
IA : brouillon de message de bienvenue personnalisé, validé par la direction avant envoi.
Documentation : fiche complète et inventaire. Mesure : par exemple 1 h 30 gagnée par arrivée x 8 arrivées
par an = 12 heures, sans compter la réduction des oublis.
```

Bravo : vous savez concevoir, construire et maintenir des automatisations utiles et fiables, sans coder.
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce que l'automatisation no-code ?", None,
     ["Programmer une application", "Relier des applications avec des outils visuels pour exécuter des tâches répétitives", "Supprimer des applications", "Recruter un développeur"], [1],
     "Zapier, Make et n8n permettent d'automatiser sans écrire de code."),
    ("multiple", "Quels sont des bénéfices de l'automatisation ?", None,
     ["Du temps libéré", "Moins d'erreurs de recopie", "Une meilleure réactivité", "L'absence totale de maintenance"], [0, 1, 2],
     "Une automatisation doit toujours être surveillée et maintenue."),
    ("single", "Que se passe-t-il si l'on automatise un processus confus ?", None,
     ["Il devient clair", "Il reste confus et ses erreurs se multiplient plus vite", "Il disparaît", "Il devient gratuit"], [1],
     "On clarifie et on améliore le processus avant de l'automatiser."),
    ("single", "Quel outil est open source et auto-hébergeable ?", None,
     ["Zapier", "n8n", "Un tableur", "Une messagerie"], [1],
     "L'auto-hébergement transfère toutefois la responsabilité de la sécurité à l'entreprise."),
    ("single", "Quelle tâche se prête mal à une automatisation complète ?", None,
     ["Classer des factures reçues par email", "Répondre à une réclamation délicate", "Envoyer un rapport hebdomadaire", "Enregistrer un formulaire"], [1],
     "Elle demande du jugement humain ; l'automatisation peut seulement aider."),
    ("single", "Par quoi commencer pour réussir sa première automatisation ?", None,
     ["Le scénario le plus complexe", "Une tâche simple et visible", "Toutes les tâches à la fois", "Aucune tâche"], [1],
     "Un premier succès convainc l'équipe."),
    ("single", "Que faire avant d'ouvrir l'outil d'automatisation ?", None,
     ["Rien", "Cartographier le processus et dessiner le scénario", "Acheter l'offre la plus chère", "Supprimer le tableur"], [1],
     "Le schéma sert aussi de documentation."),
    ("single", "Qu'est-ce qu'un déclencheur ?", None,
     ["Une action finale", "L'événement qui lance le scénario", "Un tableur", "Une erreur"], [1],
     "Les actions s'exécutent ensuite, dans une ou plusieurs applications."),
    ("single", "Quel est l'inconvénient d'un déclencheur par interrogation ?", None,
     ["Il est impossible à configurer", "Il introduit un délai", "Il coûte toujours plus cher", "Il ne fonctionne que la nuit"], [1],
     "L'outil vérifie à intervalles réguliers ; un webhook réagit instantanément."),
    ("true_false", "Il vaut mieux connecter les applications avec un compte de service de l'entreprise plutôt qu'un compte personnel.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : le scénario ne s'arrête pas quand une personne quitte l'entreprise."),
]

QUIZ_M2 = [
    ("single", "« 10 000 € » saisi dans un champ texte est :", None,
     ["Un nombre", "Un texte qu'il faut convertir avant de calculer", "Une date", "Un booléen"], [1],
     "Les types de données sont une source fréquente d'erreurs."),
    ("single", "Quel est le premier réflexe en cas de problème dans un scénario ?", None,
     ["Le supprimer", "Inspecter les données d'entrée et de sortie de l'exécution", "Changer d'outil", "Attendre"], [1],
     "L'historique montre ce qui est réellement passé à chaque étape."),
    ("single", "Pourquoi nettoyer les données dès le début du scénario ?", None,
     ["Par esthétique", "Pour que toutes les étapes suivantes reçoivent des valeurs propres", "Par obligation légale", "Pour ralentir le scénario"], [1],
     "Majuscules, espaces et formats variés sont fréquents dans les saisies humaines."),
    ("single", "Que fait un filtre ?", None,
     ["Il supprime des données", "Il laisse passer les données seulement si une condition est remplie", "Il traduit le texte", "Il crée un tableur"], [1],
     "Sinon, le scénario s'arrête pour cette exécution."),
    ("single", "Avec l'opérateur ET :", None,
     ["Une seule condition suffit", "Toutes les conditions doivent être vraies", "Aucune condition ne compte", "Les conditions s'annulent"], [1],
     "Avec OU, au moins une condition doit être vraie."),
    ("single", "À quoi sert une route de repli dans un routeur ?", None,
     ["À accélérer le scénario", "À traiter les cas imprévus", "À supprimer les données", "À rien"], [1],
     "Sans elle, une donnée atypique serait silencieusement ignorée."),
    ("single", "Comment éviter les doublons dans un tableur ?", None,
     ["Ajouter systématiquement une ligne", "Rechercher d'abord, puis créer ou mettre à jour", "Supprimer le tableur chaque jour", "Désactiver le scénario"], [1],
     "C'est le motif « rechercher puis créer ou mettre à jour »."),
    ("single", "Qu'est-ce qu'un itérateur ?", None,
     ["Un déclencheur", "Un module qui traite un par un les éléments d'une liste", "Un tableur", "Une alerte"], [1],
     "Un agrégateur rassemble ensuite les résultats."),
    ("single", "Pour une relance à 5 jours, quelle approche est la plus robuste ?", None,
     ["Une étape d'attente de 5 jours", "Enregistrer une date de relance et utiliser un scénario planifié quotidien", "Relancer à la main", "Ne jamais relancer"], [1],
     "Si le scénario est modifié entre-temps, aucune relance n'est perdue."),
    ("multiple", "Comment réduire la consommation d'opérations ?", None,
     ["Placer les filtres tôt", "Utiliser des actions groupées", "Traiter par lots", "Multiplier les étapes inutiles"], [0, 1, 2],
     "Les opérations comptent dans la facturation et les quotas d'API."),
]

QUIZ_M3 = [
    ("single", "Pourquoi utiliser une liste déroulante plutôt qu'un champ libre dans un formulaire ?", None,
     ["Pour décorer", "Pour obtenir des données structurées faciles à traiter", "Par obligation légale", "Pour ralentir la saisie"], [1],
     "Les validations et champs obligatoires facilitent aussi l'automatisation."),
    ("single", "Dans un tableur utilisé comme base, une ligne correspond à :", None,
     ["Un mois", "Un enregistrement", "Un total", "Un commentaire"], [1],
     "Les titres de colonnes doivent rester uniques et stables."),
    ("single", "Que risque-t-on en renommant une colonne utilisée par un scénario ?", None,
     ["Rien", "Casser le scénario", "Accélérer le scénario", "Doubler les données"], [1],
     "On protège la ligne de titres et on prévient l'équipe."),
    ("single", "Pourquoi le déclencheur « ligne modifiée » est-il délicat ?", None,
     ["Il n'existe pas", "Une modification anodine peut relancer le scénario", "Il est payant", "Il ne lit pas les dates"], [1],
     "Des filtres précis et une colonne de suivi évitent les doublons."),
    ("multiple", "Qu'est-ce qui améliore la délivrabilité des emails automatiques ?", None,
     ["Un domaine configuré avec SPF, DKIM et DMARC", "Un service d'envoi adapté aux volumes", "Des emails moins chargés en liens et pièces jointes", "Des envois massifs depuis une boîte personnelle"], [0, 1, 2],
     "Les envois massifs depuis une boîte personnelle finissent souvent en indésirables."),
    ("single", "Qu'est-ce qu'une bonne notification d'équipe ?", None,
     ["Un message par événement dans le canal général", "Un message court et actionnable dans un canal dédié", "Un long rapport", "Une notification à tout le monde"], [1],
     "On mentionne la bonne personne uniquement quand une action est attendue."),
    ("single", "Quelle méthode HTTP sert à créer une ressource ?", None,
     ["GET", "POST", "DELETE", "HEAD"], [1],
     "GET lit, PUT/PATCH modifie, DELETE supprime."),
    ("single", "Qu'est-ce qu'un webhook ?", None,
     ["Un tableur", "Une URL qui reçoit les données envoyées par une application lors d'un événement", "Un mot de passe", "Un type de graphique"], [1],
     "C'est le principe des déclencheurs instantanés."),
    ("single", "Que signifie le code de réponse 429 ?", None,
     ["Succès", "Trop de requêtes : attendre et réessayer", "Ressource créée", "Authentification réussie"], [1],
     "La limite de requêtes de l'application est atteinte."),
    ("single", "Comment sécuriser un webhook ?", None,
     ["Publier son URL", "Garder l'URL confidentielle, vérifier la signature et valider les données", "Le désactiver", "Ne rien faire"], [1],
     "Toute personne qui connaît l'URL pourrait lui envoyer des données."),
]

QUIZ_M4 = [
    ("single", "Qu'apporte l'IA dans une automatisation ?", None,
     ["Elle remplace toutes les règles", "Elle traite le texte libre : classer, extraire, résumer, rédiger", "Elle supprime les erreurs", "Elle est toujours gratuite"], [1],
     "Les règles classiques gèrent mal le texte libre."),
    ("multiple", "Comment obtenir des réponses d'IA exploitables ?", None,
     ["Une consigne précise", "Un format de sortie imposé", "Des exemples", "Laisser l'IA deviner les informations absentes"], [0, 1, 2],
     "On demande « Inconnu » ou null plutôt qu'une invention."),
    ("single", "Quelle règle de contrôle humain appliquer ?", None,
     ["Jamais de contrôle", "Plus l'enjeu est élevé, plus le contrôle humain est fort", "Contrôler uniquement le week-end", "Tout vérifier deux fois quelle que soit la tâche"], [1],
     "Une réponse à un client peut être rédigée par l'IA mais relue par un humain."),
    ("single", "Que vérifier avant d'envoyer des données à un service d'IA ?", None,
     ["Rien", "Ses conditions d'utilisation, la conservation et l'usage des données", "Sa couleur", "Le nombre de ses employés"], [1],
     "On ne transmet que les données nécessaires, dans le respect du RGPD."),
    ("single", "Qu'est-ce qu'une erreur silencieuse ?", None,
     ["Une erreur bruyante", "Une erreur dont personne n'est averti", "Une erreur corrigée", "Un message vide"], [1],
     "C'est la pire situation : une alerte systématique l'évite."),
    ("single", "À quoi servent les nouvelles tentatives automatiques ?", None,
     ["À doubler les données", "À surmonter les pannes temporaires", "À supprimer le scénario", "À éviter les tests"], [1],
     "Elles réessaient après un délai."),
    ("single", "Un scénario idempotent :", None,
     ["Ne s'exécute qu'une fois dans sa vie", "Produit le même résultat qu'on l'exécute une ou deux fois", "Est toujours en erreur", "N'a pas de déclencheur"], [1],
     "Il ne crée pas de doublons lorsqu'on le relance."),
    ("single", "Où stocker une clé d'API ?", None,
     ["Dans un document partagé", "Dans les connexions ou le coffre de secrets de l'outil", "Dans un email", "Dans le nom du scénario"], [1],
     "Une clé en clair peut être copiée et utilisée par n'importe qui."),
    ("single", "Que signifie le principe de minimisation du RGPD ?", None,
     ["Réduire la taille des fichiers", "Ne faire circuler que les données nécessaires", "Supprimer toutes les données", "Limiter le nombre de scénarios"], [1],
     "Une notification d'équipe n'a pas besoin du téléphone du prospect."),
    ("single", "Qu'est-ce que l'automatisation fantôme ?", None,
     ["Un scénario invisible", "Des automatisations créées sans coordination ni visibilité", "Un outil gratuit", "Une automatisation nocturne"], [1],
     "Un inventaire et des règles de création la limitent."),
]

QUIZ_M5 = [
    ("single", "Un scénario qui ne s'exécute plus depuis dix jours sans erreur :", None,
     ["Va parfaitement bien", "Signale peut-être un déclencheur qui ne fonctionne plus", "Est plus rapide", "Est terminé"], [1],
     "L'absence d'erreur ne prouve pas le bon fonctionnement."),
    ("multiple", "Quels indicateurs suivre pour les automatisations ?", None,
     ["Nombre d'exécutions", "Taux d'erreur", "Consommation d'opérations", "Nombre de couleurs utilisées"], [0, 1, 2],
     "Le temps gagné et le coût complètent le tableau de bord."),
    ("single", "Comment modifier un scénario actif ?", None,
     ["Directement, sans test", "Sur une copie testée avant la mise en production", "En le supprimant d'abord", "Le vendredi soir sans surveillance"], [1],
     "On surveille ensuite les premières exécutions."),
    ("single", "Pourquoi supprimer les scénarios inutilisés ?", None,
     ["Par superstition", "Ils consomment des ressources et compliquent la vision d'ensemble", "Par obligation légale", "Pour accélérer Internet"], [1],
     "On les désactive d'abord, puis on les supprime."),
    ("single", "Qu'est-ce qu'une automatisation non documentée ?", None,
     ["Une automatisation rapide", "Une boîte noire fragile", "Une automatisation sécurisée", "Une automatisation gratuite"], [1],
     "Personne ne sait la réparer en l'absence de son créateur."),
    ("single", "Que contient la fiche d'un scénario ?", None,
     ["Uniquement son nom", "Objectif, propriétaire, déclencheur, étapes, comptes, données, erreurs, historique", "Le mot de passe des comptes", "Le salaire du propriétaire"], [1],
     "Les secrets ne figurent jamais dans la documentation."),
    ("single", "Lequel est un nom de scénario explicite ?", None,
     ["Scénario 7", "[Ventes] Demande de devis → tableur + notification", "Test final final", "Nouveau"], [1],
     "Des noms explicites facilitent la gestion et la maintenance."),
    ("single", "Pourquoi former un suppléant ?", None,
     ["Pour remplacer définitivement le créateur", "Pour pouvoir diagnostiquer et corriger en son absence", "Par obligation légale", "Pour réduire les coûts d'abonnement"], [1],
     "La continuité de service ne doit pas dépendre d'une seule personne."),
    ("single", "Comment mesurer la valeur d'un scénario ?", None,
     ["Impossible", "Exécutions x temps gagné par exécution, et effets sur la qualité", "Par le nombre d'étapes", "Par la couleur des modules"], [1],
     "Ces chiffres justifient les abonnements et guident les priorités."),
    ("true_false", "Les scénarios qui touchent aux données clients ou financières méritent une validation avant leur mise en service.", None,
     ["Vrai", "Faux"], [0],
     "Vrai : leur impact en cas d'erreur ou de fuite est plus important."),
]

MODULES = [
    {"position": 1, "title": "Penser automatisation", "status": "published",
     "description": "Enjeux, choix des tâches et premiers scénarios.",
     "lessons": [
         ("pourquoi", "Pourquoi automatiser ?", "Bénéfices, limites, outils.", M1_L1, 20),
         ("reperer", "Repérer et cartographier", "Choisir les tâches, dessiner le scénario.", M1_L2, 25),
         ("declencheurs", "Déclencheurs et actions", "Types de déclencheurs, connexions, mapping.", M1_L3, 25),
     ], "quiz": ("Quiz — Penser automatisation", QUIZ_M1)},
    {"position": 2, "title": "Manipuler les données", "status": "published",
     "description": "Types de données, conditions, routeurs et boucles.",
     "lessons": [
         ("donnees", "Les données qui circulent", "Types, JSON, transformations.", M2_L1, 25),
         ("conditions", "Conditions et filtres", "Filtres, routeurs, doublons.", M2_L2, 25),
         ("boucles", "Boucles et listes", "Itérateurs, agrégateurs, délais.", M2_L3, 25),
     ], "quiz": ("Quiz — Manipuler les données", QUIZ_M2)},
    {"position": 3, "title": "Connecter ses outils", "status": "published",
     "description": "Formulaires, tableurs, emails, messageries, webhooks et API.",
     "lessons": [
         ("formulaires", "Formulaires et tableurs", "Structurer, déclencher, mettre à jour.", M3_L1, 25),
         ("emails", "Emails et messageries", "Envois, délivrabilité, notifications.", M3_L2, 25),
         ("api", "Webhooks et API", "Module HTTP, webhooks, codes de réponse.", M3_L3, 25),
     ], "quiz": ("Quiz — Connecter ses outils", QUIZ_M3)},
    {"position": 4, "title": "IA, erreurs et sécurité", "status": "published",
     "description": "Étapes d'IA, gestion des erreurs, sécurité et RGPD.",
     "lessons": [
         ("ia", "Intégrer l'IA", "Classer, extraire, rédiger avec contrôle humain.", M4_L1, 25),
         ("erreurs", "Gérer les erreurs", "Tentatives, alertes, idempotence.", M4_L2, 25),
         ("securite", "Sécurité et conformité", "Accès, RGPD, inventaire.", M4_L3, 25),
     ], "quiz": ("Quiz — IA, erreurs et sécurité", QUIZ_M4)},
    {"position": 5, "title": "Faire vivre ses automatisations", "status": "published",
     "description": "Surveillance, maintenance, documentation et mini-projet.",
     "lessons": [
         ("maintenir", "Surveiller et maintenir", "Indicateurs, maintenance, optimisation.", M5_L1, 20),
         ("documenter", "Documenter et partager", "Fiches, inventaire, formation.", M5_L2, 20),
         ("mini-projet", "Mini-projet : l'arrivée d'un collaborateur", "Concevoir un scénario complet.", M5_L3, 40),
     ], "quiz": ("Quiz — Faire vivre ses automatisations", QUIZ_M5)},
]
