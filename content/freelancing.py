"""Contenu de la formation « Devenir freelance » (SMK Academy).

Fil rouge : Léa, développeuse web junior formée chez SMK Academy, se lance en freelance à Lille.
Les taux, seuils et montants réglementaires évoluent : la formation renvoie vers les sources officielles
(urssaf.fr, autoentrepreneur.urssaf.fr, service-public.fr, impots.gouv.fr) plutôt que de les figer.
`scripts/build_seed.py --content freelancing --json` produit content/build/freelancing.json.
"""

import importlib.util as _ilu
from pathlib import Path as _Path

_spec = _ilu.spec_from_file_location("freelancing_m3_m5", _Path(__file__).with_name("freelancing_m3_m5.py"))
_m35 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_m35)

COURSE = {
    "slug": "freelancing",
    "title": "Devenir freelance",
    "subtitle": "Trouver ses clients et fixer ses prix.",
    "description": (
        "Lancez votre activité indépendante avec méthode : choisir un statut, construire une offre, "
        "fixer un tarif rentable, trouver des clients, rédiger devis, contrats et factures conformes, "
        "puis gérer sa trésorerie pour durer. Vous suivez Léa, développeuse web junior qui se lance "
        "en freelance. Chaque leçon propose des exercices corrigés et chaque module se termine par un "
        "quiz noté sur 20."
    ),
    "category": "Business et entrepreneuriat",
    "category_slug": "business-entrepreneuriat",
    "topic": "Freelance",
    "cover_label": "Free",
    "level": "debutant",
    "duration_minutes": 300,
    "objectives": [
        "Choisir un statut adapté et accomplir les démarches de création",
        "Construire une offre claire et calculer un tarif journalier rentable",
        "Trouver ses premiers clients par les plateformes, le réseau et la prospection",
        "Rédiger un devis, un contrat et des factures conformes",
        "Gérer sa trésorerie, ses charges et la relation client dans la durée",
    ],
    "prerequisites": ["Une compétence à proposer (développement, design, rédaction, marketing…)"],
    "status": "published",
    "is_premium": True,
    "position": 79,
}

# ---------------------------------------------------------------------------
# Module 1 — Se lancer
# ---------------------------------------------------------------------------
M1_L1 = r"""
## Qu'est-ce qu'un freelance ?

Un **freelance** (ou travailleur indépendant) vend ses compétences à plusieurs clients, sous forme de missions, sans lien de subordination. Il choisit ses clients, ses horaires et ses méthodes, mais il porte aussi les risques : pas de salaire garanti, pas de congés payés, pas d'assurance chômage dans la plupart des cas.

Léa vient de terminer sa formation de développeuse web. Elle a deux options : un premier CDI, ou se lancer en freelance avec un ancien maître de stage qui lui propose déjà une mission. Avant de décider, elle pèse le pour et le contre.

## Avantages et contraintes

| Avantages | Contraintes |
|---|---|
| Liberté de choisir ses projets et ses clients | Revenus irréguliers, surtout au début |
| Rémunération potentiellement plus élevée | Prospection, administratif, comptabilité à gérer soi-même |
| Variété des missions, apprentissage rapide | Protection sociale moins favorable qu'un salarié |
| Organisation du temps | Isolement, risque de travailler trop |

Un freelance ne facture pas 100 % de son temps : une partie est consacrée à **trouver des clients**, à la **gestion** et à la **formation**. C'est la principale erreur des débutants dans le calcul de leur tarif.

## Freelance ou salarié déguisé ?

Si un client impose des horaires, un lieu, donne des ordres comme à un salarié et que le freelance n'a qu'un seul client, la relation peut être **requalifiée en contrat de travail** par un juge. On parle de **salariat déguisé**. C'est un risque pour le client (rappel de cotisations) et une situation fragile pour le freelance. Avoir plusieurs clients et rester maître de son organisation protège les deux parties.

## Les métiers qui se prêtent au freelancing

Développement web et mobile, design graphique, rédaction, traduction, marketing digital, community management, montage vidéo, data, conseil, formation… Les métiers les plus demandés sont ceux où le résultat est **livrable et mesurable** : un site, une maquette, un article, une campagne.

## Se lancer progressivement

Beaucoup commencent en **cumulant** une activité indépendante avec un emploi salarié ou des études, ce qui est généralement possible sous réserve de respecter son contrat de travail (loyauté, clause d'exclusivité éventuelle). D'autres attendent d'avoir une première mission signée. Une réserve de trésorerie de trois à six mois de dépenses personnelles est un repère prudent.

## À retenir

- Le freelance vend ses compétences à plusieurs clients, sans subordination, et porte le risque.
- Une partie du temps n'est pas facturable : prospection, gestion, formation.
- Un seul client qui impose horaires et ordres expose à une requalification en salariat.
- Se lancer progressivement ou avec une réserve de trésorerie limite le risque.

## Exercices

### Exercice 1 — Indépendant ou salarié déguisé ?

Léa travaille cinq jours par semaine dans les locaux d'un unique client, de 9 h à 18 h, sous les ordres d'un chef de projet qui valide ses congés. Est-ce une situation de freelance saine ? Que lui conseillez-vous ?

```solution-text
Non : horaires imposés, lieu imposé, ordres et validation des congés, client unique sont des indices
de subordination. La relation pourrait être requalifiée en contrat de travail.
Conseils : diversifier les clients, définir dans le contrat un livrable et non des horaires, garder
la maîtrise de son organisation (lieu, horaires) et, si le client veut réellement un salarié, discuter
d'un contrat de travail.
```
"""

M1_L2 = r"""
## Plusieurs façons d'exercer

En France, un freelance peut exercer sous plusieurs formes. Les plus courantes :

| Forme | Principe | Pour qui ? |
|---|---|---|
| **Micro-entreprise** | Entreprise individuelle au régime simplifié : cotisations proportionnelles au chiffre d'affaires | Démarrage, chiffre d'affaires modeste, peu de frais |
| **Entreprise individuelle au réel** | Imposition sur le bénéfice (recettes moins charges) | Frais importants à déduire |
| **Société (EURL, SASU)** | Une personne morale distincte, avec ses propres règles | Activité plus importante, besoin de protéger son patrimoine, d'associés |
| **Portage salarial** | Une société de portage facture le client et verse un salaire au freelance | Garder une protection de salarié, en échange de frais de gestion |

## La micro-entreprise en pratique

C'est le choix de la majorité des débutants, dont Léa :

- **création gratuite** en ligne ;
- **cotisations sociales** calculées en pourcentage du chiffre d'affaires encaissé, déclarées chaque mois ou chaque trimestre (si vous n'encaissez rien, vous ne payez pas de cotisations) ;
- **comptabilité simplifiée** : un livre des recettes, et un registre des achats pour certaines activités ;
- un **plafond de chiffre d'affaires** annuel, au-delà duquel on sort du régime ;
- une **franchise de TVA** sous certains seuils : on facture alors sans TVA, avec une mention spécifique.

Les **taux de cotisation, les plafonds et les seuils de TVA changent régulièrement**. Vérifiez toujours les valeurs en vigueur sur **autoentrepreneur.urssaf.fr** et **impots.gouv.fr** avant de faire vos calculs.

## Le principal inconvénient

En micro-entreprise, **on ne déduit pas ses charges** : les cotisations portent sur le chiffre d'affaires, pas sur le bénéfice. Si Léa achète un ordinateur à 2 000 € et des logiciels, ces dépenses ne réduisent pas ses cotisations. Quand les frais deviennent importants, le régime réel ou une société peut devenir plus intéressant : c'est le moment de consulter un expert-comptable.

## Les aides au démarrage

Selon votre situation (demandeur d'emploi, moins de 26 ans…), des dispositifs existent, par exemple une exonération partielle de cotisations la première année (ACRE) ou le maintien d'une partie des allocations chômage. Les conditions évoluent : renseignez-vous auprès de France Travail et de l'URSSAF.

## À retenir

- Micro-entreprise, entreprise individuelle au réel, société ou portage salarial : chaque forme a ses avantages.
- La micro-entreprise est simple : cotisations proportionnelles au chiffre d'affaires encaissé.
- Ses charges ne sont pas déductibles ; quand les frais sont élevés, un autre régime peut être préférable.
- Taux, plafonds et seuils évoluent : vérifiez-les sur les sites officiels.

## Exercices

### Exercice 1 — Choisir une forme

Trois profils : (a) Léa, développeuse, peu de frais, premier chiffre d'affaires attendu modeste ; (b) Thomas, photographe, 15 000 € de matériel à acheter dès la première année ; (c) Nadia, consultante senior, veut garder une protection proche du salariat sans gérer l'administratif. Quelle forme suggérez-vous à chacun ?

```solution-text
(a) Micro-entreprise : simple, peu de frais à déduire, cotisations proportionnelles à ce qu'elle encaisse.
(b) Entreprise individuelle au réel ou société : ses frais importants seraient déductibles ; à étudier
    avec un expert-comptable.
(c) Portage salarial : statut de salariée, gestion administrative déléguée, en échange de frais de gestion.
```
"""

M1_L3 = r"""
## Créer son activité

La création d'une micro-entreprise se fait en ligne sur le **guichet unique** des formalités d'entreprises, géré par l'INPI (formalites.entreprises.gouv.fr). Il faut indiquer :

- son identité et son adresse (le domicile est possible) ;
- l'**activité exercée**, décrite précisément ;
- l'option pour le versement libératoire de l'impôt sur le revenu, si l'on y a droit ;
- la date de début d'activité.

Quelques jours à quelques semaines plus tard, on reçoit son **numéro SIREN** (identifiant de l'entreprise) et son **SIRET** (identifiant de l'établissement), indispensables pour facturer.

## Activité libérale ou commerciale ?

L'activité déterminée à la création fixe le régime social et fiscal. Le développement web, le design, le conseil ou la rédaction relèvent en général des **professions libérales non réglementées** (bénéfices non commerciaux, BNC). L'achat-revente de marchandises est une activité **commerciale** (BIC). Une erreur de catégorie se corrige, mais il vaut mieux bien décrire son activité dès le départ.

## Les indispensables après la création

1. **Un compte bancaire dédié** : obligatoire en micro-entreprise dès que le chiffre d'affaires dépasse un certain montant deux années de suite, et vivement conseillé dès le premier jour pour séparer vie professionnelle et personnelle.
2. **Une assurance responsabilité civile professionnelle** : pas toujours obligatoire, mais fortement recommandée. Si une erreur de Léa fait perdre des données ou des ventes à un client, l'assurance couvre les dommages.
3. **Un espace sur autoentrepreneur.urssaf.fr** pour déclarer son chiffre d'affaires et payer ses cotisations.
4. **Un outil de facturation** conforme (de nombreux logiciels proposent une offre adaptée aux indépendants).
5. **Un calendrier** des échéances : déclarations URSSAF, impôts, cotisation foncière des entreprises (CFE) due à partir de la deuxième année en général.

## La facturation électronique

La France généralise progressivement la **facture électronique** entre entreprises : obligation de pouvoir en recevoir, puis d'en émettre, selon un calendrier qui dépend de la taille de l'entreprise. Les micro-entrepreneurs sont concernés. Suivez le calendrier sur impots.gouv.fr et choisissez dès maintenant un outil de facturation qui s'y prépare.

## À retenir

- La création se fait en ligne sur le guichet unique ; on obtient un SIREN et un SIRET.
- La catégorie d'activité (libérale, commerciale) fixe le régime ; décrivez-la précisément.
- Compte dédié, assurance RC pro, espace URSSAF, outil de facturation et calendrier des échéances sont indispensables.
- La facturation électronique devient progressivement obligatoire entre entreprises.

## Exercices

### Exercice 1 — Checklist de lancement

Léa a obtenu son SIRET. Rédigez sa liste des cinq actions à faire dans la semaine, dans l'ordre.

```solution-text
1. Ouvrir un compte bancaire dédié à l'activité.
2. Souscrire une assurance responsabilité civile professionnelle.
3. Activer son espace sur autoentrepreneur.urssaf.fr et noter la périodicité de déclaration.
4. Choisir un outil de facturation conforme (et compatible avec la facturation électronique).
5. Créer un calendrier des échéances (déclarations, CFE) et un tableau de suivi des recettes.
```
"""

# ---------------------------------------------------------------------------
# Module 2 — Construire son offre
# ---------------------------------------------------------------------------
M2_L1 = r"""
## Pourquoi se spécialiser

« Je fais des sites web » : des milliers de freelances disent la même chose. Un client choisit plus facilement quelqu'un qui **répond précisément à son problème**. Se spécialiser ne veut pas dire refuser tout le reste ; cela veut dire **être identifiable**.

Léa hésite entre trois positionnements :

| Positionnement | Concurrence | Valeur perçue |
|---|---|---|
| « Développeuse web » | Très forte | Faible |
| « Développeuse React » | Forte | Moyenne |
| « Sites de réservation en ligne pour restaurants et hôtels » | Faible | Élevée |

Le troisième parle directement aux restaurateurs, avec leur vocabulaire et leurs problèmes : tables vides, commissions des plateformes, réservations par téléphone.

## Trouver sa niche

Une bonne niche se trouve au croisement de :

1. ce que vous **savez faire** (compétences) ;
2. ce que vous **aimez** faire (pour durer) ;
3. ce pour quoi des clients **paient** (un vrai besoin, un budget).

Sources d'idées : vos expériences passées (Léa a été serveuse pendant ses études), vos réseaux, les secteurs où vous avez déjà des contacts.

## Formuler son offre

Une offre claire répond à quatre questions :

```text
Pour qui : restaurants et petits hôtels indépendants des Hauts-de-France
Problème : trop de réservations perdues ou payées cher aux plateformes
Solution : un site rapide avec réservation en ligne intégrée, géré par le restaurateur
Résultat : plus de réservations directes, moins de commissions
```

## Proposer des offres packagées

Plutôt que de facturer uniquement au temps, Léa propose des **forfaits** :

| Offre | Contenu | Prix |
|---|---|---|
| Essentiel | Site vitrine 3 pages + réservation | 1 800 € |
| Complet | Site 6 pages, réservation, menu modifiable, référencement local | 3 200 € |
| Maintenance | Mises à jour, sauvegardes, petites modifications | 90 € par mois |

Les forfaits rassurent le client (prix connu) et récompensent l'efficacité du freelance. La maintenance mensuelle crée un **revenu récurrent**, précieux pour la trésorerie.

## À retenir

- Se spécialiser rend identifiable et augmente la valeur perçue.
- Une niche croise compétences, envie et besoin solvable.
- Une offre claire dit pour qui, quel problème, quelle solution, quel résultat.
- Des forfaits et une offre récurrente rassurent les clients et stabilisent les revenus.

## Exercices

### Exercice 1 — Formuler une offre

Un graphiste qui a travaillé dans une salle de sport veut se spécialiser. Formulez son offre en quatre lignes (pour qui, problème, solution, résultat).

```solution-text
Pour qui : salles de sport et coachs indépendants.
Problème : une image vieillotte et des réseaux sociaux qui n'attirent pas de nouveaux adhérents.
Solution : identité visuelle et kit de publications prêtes à l'emploi pour Instagram.
Résultat : une marque reconnaissable et des publications régulières qui attirent des essais gratuits.
```
"""

M2_L2 = r"""
## Le tarif journalier moyen (TJM)

Beaucoup de freelances raisonnent en **TJM** : le prix d'une journée de travail. Pour le calculer, on part de ses **besoins**, pas de ce que facturent les autres.

## Étape 1 : combien de jours facturables ?

```text
Jours dans l'année                    365
- Week-ends                          -104
- Congés (5 semaines)                 -25
- Jours fériés                        -10
= Jours ouvrés                        226
- Prospection, gestion, formation    -66  (environ 30 %)
= Jours facturables                  160
```

160 jours facturables est un ordre de grandeur réaliste au début. Compter 220 jours facturables est l'erreur classique qui mène à des tarifs trop bas.

## Étape 2 : quel chiffre d'affaires viser ?

Léa veut un revenu net d'environ **2 000 € par mois**, soit 24 000 € par an. Elle doit ajouter :

- les **cotisations sociales**, qui en micro-entreprise représentent un pourcentage du chiffre d'affaires (vérifiez le taux de votre activité sur autoentrepreneur.urssaf.fr) ; prenons pour l'exemple une hypothèse de 25 % ;
- ses **frais professionnels** : matériel, logiciels, assurance, comptabilité, formation, soit environ 3 000 € par an ;
- une **marge de sécurité** pour les mois creux.

```text
Chiffre d'affaires nécessaire = (revenu net + frais) / (1 - taux de cotisation)
= (24 000 + 3 000) / 0,75 = 36 000 € par an
TJM minimum = 36 000 / 160 = 225 € par jour
```

Ce calcul donne un **plancher**. L'impôt sur le revenu s'ajoute selon la situation de chacun.

## Étape 3 : confronter au marché

Léa regarde ensuite les tarifs pratiqués par des profils comparables (plateformes, réseaux, échanges avec d'autres freelances). Si le marché est à 300 € pour un développeur junior spécialisé, elle peut viser 280-320 €. Si son plancher dépassait nettement le marché, il faudrait revoir l'offre, la niche ou les dépenses.

## Prix au temps ou au forfait ?

| Méthode | Avantage | Risque |
|---|---|---|
| Au temps (jour, heure) | Simple, couvre les imprévus | Le client craint une facture qui s'envole |
| Au forfait | Prix rassurant, valorise l'efficacité | Dépassements à la charge du freelance si le périmètre est flou |

Le forfait exige un **périmètre très précis** (voir le module 4). Sinon, chaque demande supplémentaire réduit la rentabilité.

## À retenir

- Le TJM se calcule à partir des besoins : jours facturables, revenu visé, cotisations, frais.
- 160 jours facturables par an est un repère prudent pour débuter.
- Le résultat est un plancher, à confronter aux tarifs du marché.
- Le forfait rassure le client mais exige un périmètre précis.

## Exercices

### Exercice 1 — Calculer un TJM

Une rédactrice vise 1 800 € net par mois, a 2 400 € de frais annuels et 150 jours facturables. Avec une hypothèse de cotisations de 25 % du chiffre d'affaires, calculez son chiffre d'affaires annuel nécessaire et son TJM minimum.

```solution-text
Revenu net annuel = 1 800 x 12 = 21 600 €.
Chiffre d'affaires nécessaire = (21 600 + 2 400) / 0,75 = 24 000 / 0,75 = 32 000 €.
TJM minimum = 32 000 / 150 ≈ 213 € par jour.
Elle vérifie ensuite le taux de cotisation réel de son activité et les tarifs du marché.
```
"""

M2_L3 = r"""
## Le portfolio, votre meilleure preuve

Un client ne prend pas le risque d'un inconnu. Le **portfolio** montre ce que vous savez faire. Pour un débutant sans clients, trois solutions :

1. présenter les **projets de formation** (Léa a réalisé un site de réservation dans son mini-projet SMK) ;
2. réaliser un ou deux **projets fictifs mais réalistes** pour sa niche (« refonte du site d'un restaurant lillois ») ;
3. proposer une première mission à prix réduit à une **association** ou à un proche, en échange d'un témoignage.

## Présenter un projet

Chaque projet du portfolio suit la même structure :

```text
Client : Bistrot des Halles (Lille), 40 couverts
Problème : 30 % des réservations perdues au téléphone pendant le service
Ce que j'ai fait : site rapide, module de réservation, menu modifiable par l'équipe
Résultat : 120 réservations en ligne le premier mois, téléphone libéré pendant le service
Témoignage : « Nous ne perdons plus de clients pendant le coup de feu. » - Paul, gérant
```

Le **résultat** et le **témoignage** comptent plus que la description technique.

## Les profils en ligne

Le client cherchera votre nom. Il doit trouver une image cohérente :

- un **profil LinkedIn** avec un titre orienté client (« Je crée des sites de réservation pour restaurants et hôtels ») plutôt qu'un intitulé générique ;
- un **site personnel** simple, même d'une page : offre, portfolio, témoignages, contact ;
- un profil sur une ou deux **plateformes de freelances** adaptées à votre métier (module 3) ;
- une **photo professionnelle** et les mêmes informations partout.

## La preuve sociale

Les **témoignages**, les **logos** de clients (avec leur accord), les **notes** sur les plateformes et les **recommandations** LinkedIn rassurent. Demandez systématiquement un témoignage à la fin de chaque mission réussie : c'est le moment où le client est le plus satisfait.

## Les certifications et formations

Une attestation de réussite, une certification reconnue dans votre domaine ou une formation récente montrent que vous êtes à jour. Elles complètent le portfolio mais ne le remplacent pas : le client achète d'abord des **résultats**.

## À retenir

- Le portfolio est la preuve principale ; un débutant peut s'appuyer sur ses projets de formation et des projets fictifs réalistes.
- Chaque projet présente client, problème, réalisation, résultat et témoignage.
- LinkedIn, site personnel et plateformes doivent donner une image cohérente et orientée client.
- Demandez un témoignage à la fin de chaque mission réussie.

## Exercices

### Exercice 1 — Réécrire un titre LinkedIn

Le titre LinkedIn de Léa est : « Développeuse web junior | HTML CSS JavaScript React | Ouverte aux opportunités ». Proposez un titre orienté client.

```solution-text
« J'aide les restaurants et hôtels indépendants à recevoir plus de réservations directes grâce
à un site rapide | Développeuse web freelance à Lille »
Le titre dit pour qui, quel résultat, et ensuite seulement le métier ; les technologies peuvent figurer
dans la section « Infos » ou « Compétences ».
```
"""

QUIZ_M1 = [
    ("single", "Qu'est-ce qui caractérise un freelance ?", None,
     ["Un salaire fixe", "La vente de ses compétences à plusieurs clients sans subordination",
      "Un seul employeur", "Des congés payés garantis"], [1],
     "Le freelance travaille pour plusieurs clients, maître de son organisation, et porte le risque économique."),
    ("single", "Pourquoi un freelance ne facture-t-il pas 100 % de son temps ?", None,
     ["Par choix de confort", "Il consacre du temps à la prospection, la gestion et la formation",
      "La loi l'interdit", "Les clients refusent"], [1],
     "Une part importante du temps n'est pas facturable ; l'oublier conduit à des tarifs trop bas."),
    ("multiple", "Quels indices peuvent faire requalifier une mission en contrat de travail ?", None,
     ["Horaires imposés", "Ordres et contrôle comme un salarié", "Client unique", "Plusieurs clients et un livrable défini"], [0, 1, 2],
     "Subordination, horaires et lieu imposés, client unique sont des indices de salariat déguisé."),
    ("single", "En micro-entreprise, les cotisations sociales sont calculées :", None,
     ["Sur le bénéfice", "En pourcentage du chiffre d'affaires encaissé", "Selon un forfait fixe", "Sur le patrimoine"], [1],
     "Elles sont proportionnelles au chiffre d'affaires encaissé ; sans encaissement, pas de cotisations."),
    ("single", "Quel est le principal inconvénient de la micro-entreprise ?", None,
     ["La création est payante", "Les charges ne sont pas déductibles", "On ne peut pas facturer", "Elle est réservée aux commerçants"], [1],
     "Les cotisations portent sur le chiffre d'affaires : les frais professionnels ne les réduisent pas."),
    ("single", "Qu'est-ce que le portage salarial ?", None,
     ["Un prêt bancaire", "Une société qui facture le client et verse un salaire au freelance",
      "Une plateforme de missions", "Un contrat d'apprentissage"], [1],
     "Le freelance garde un statut de salarié ; la société de portage prélève des frais de gestion."),
    ("single", "Où vérifier les taux de cotisation et plafonds de la micro-entreprise ?", None,
     ["Sur un forum", "Sur autoentrepreneur.urssaf.fr et impots.gouv.fr", "Dans un ancien livre", "Auprès d'un client"], [1],
     "Ces valeurs évoluent régulièrement ; les sites officiels font foi."),
    ("single", "Quel numéro est indispensable pour facturer ?", None,
     ["Le numéro de sécurité sociale", "Le SIRET", "Le numéro fiscal du client", "Le numéro de carte bancaire"], [1],
     "Le SIRET identifie l'établissement et doit figurer sur les factures."),
    ("multiple", "Que faut-il mettre en place juste après la création ?", None,
     ["Un compte bancaire dédié", "Une assurance RC professionnelle", "Un outil de facturation conforme", "Un bail commercial obligatoire"], [0, 1, 2],
     "Compte dédié, assurance, espace URSSAF et outil de facturation ; le bail commercial n'est pas nécessaire pour travailler chez soi."),
    ("true_false", "Les micro-entrepreneurs ne sont pas concernés par la facturation électronique.", None,
     ["Vrai", "Faux"], [1],
     "Faux : la généralisation progressive de la facture électronique entre entreprises les concerne aussi."),
]

QUIZ_M2 = [
    ("single", "Pourquoi se spécialiser ?", None,
     ["Pour travailler moins", "Pour être identifiable et augmenter la valeur perçue", "Parce que c'est obligatoire",
      "Pour éviter de facturer"], [1],
     "Un client choisit plus facilement un spécialiste de son problème qu'un généraliste parmi des milliers."),
    ("multiple", "Une bonne niche croise :", None,
     ["Ce que vous savez faire", "Ce que vous aimez faire", "Un besoin pour lequel des clients paient", "La mode du moment uniquement"], [0, 1, 2],
     "Compétences, envie et besoin solvable : sans l'un des trois, la niche ne tient pas dans la durée."),
    ("single", "Quel est l'intérêt d'une offre de maintenance mensuelle ?", None,
     ["Elle évite les contrats", "Elle crée un revenu récurrent", "Elle remplace le devis", "Elle supprime les impôts"], [1],
     "Un revenu récurrent stabilise la trésorerie entre deux grandes missions."),
    ("single", "Combien de jours facturables par an est un repère prudent pour débuter ?", None,
     ["Environ 160", "365", "Environ 260", "Environ 50"], [0],
     "Après week-ends, congés, fériés et temps non facturable, environ 160 jours restent facturables."),
    ("single", "Revenu net 24 000 €, frais 3 000 €, cotisations 25 % : quel chiffre d'affaires viser ?", None,
     ["27 000 €", "30 000 €", "36 000 €", "24 000 €"], [2],
     "(24 000 + 3 000) / 0,75 = 36 000 € de chiffre d'affaires annuel."),
    ("single", "36 000 € de chiffre d'affaires sur 160 jours : quel TJM minimum ?", None,
     ["150 €", "225 €", "300 €", "360 €"], [1],
     "36 000 / 160 = 225 € par jour : c'est un plancher à confronter au marché."),
    ("single", "Quel est le risque du prix au forfait ?", None,
     ["Le client ne connaît pas le prix", "Les dépassements sont à la charge du freelance si le périmètre est flou",
      "Il est interdit en micro-entreprise", "Il oblige à facturer à l'heure"], [1],
     "Le forfait exige un périmètre précis ; sinon chaque demande supplémentaire réduit la rentabilité."),
    ("single", "Sans client, comment construire un portfolio ?", None,
     ["Copier les travaux d'autres freelances", "Présenter ses projets de formation et des projets fictifs réalistes",
      "Attendre d'avoir des clients", "Inventer des clients"], [1],
     "Projets de formation, projets fictifs présentés comme tels et missions associatives sont des preuves honnêtes."),
    ("single", "Dans la présentation d'un projet, qu'est-ce qui compte le plus ?", None,
     ["La liste des technologies", "Le résultat obtenu et le témoignage", "La durée du projet", "Le prix payé"], [1],
     "Le client achète des résultats : le bénéfice obtenu et la parole d'un client convainquent davantage."),
    ("single", "Quand demander un témoignage ?", None,
     ["Avant la mission", "À la fin d'une mission réussie", "Un an après", "Jamais"], [1],
     "C'est le moment où le client est le plus satisfait et se souvient du travail."),
]

MODULES = [
    {
        "position": 1, "title": "Se lancer", "status": "published",
        "description": "Le métier de freelance, le choix du statut et les démarches de création.",
        "lessons": [
            ("etre-freelance", "Être freelance", "Avantages, contraintes, salariat déguisé.", M1_L1, 20),
            ("choisir-statut", "Choisir son statut", "Micro-entreprise, réel, société, portage.", M1_L2, 25),
            ("creer-activite", "Créer son activité", "Guichet unique, SIRET, indispensables.", M1_L3, 20),
        ],
        "quiz": ("Quiz — Se lancer", QUIZ_M1),
    },
    {
        "position": 2, "title": "Construire son offre", "status": "published",
        "description": "Niche, offre packagée, calcul du tarif et portfolio.",
        "lessons": [
            ("niche-offre", "Trouver sa niche et son offre", "Spécialisation, forfaits, récurrence.", M2_L1, 20),
            ("fixer-prix", "Fixer son prix", "Calcul du TJM, forfait ou temps passé.", M2_L2, 25),
            ("portfolio-profils", "Portfolio et profils en ligne", "Preuves, LinkedIn, témoignages.", M2_L3, 20),
        ],
        "quiz": ("Quiz — Construire son offre", QUIZ_M2),
    },
    {
        "position": 3, "title": "Trouver des clients", "status": "published",
        "description": "Plateformes, réseau, LinkedIn, prospection et proposition commerciale.",
        "lessons": [
            ("plateformes", "Les plateformes de freelances", "Choisir, se démarquer, répondre.", _m35.M3_L1, 20),
            ("reseau-prospection", "Réseau et prospection", "Bouche-à-oreille, LinkedIn, messages.", _m35.M3_L2, 25),
            ("proposition", "De l'appel à la proposition", "Entretien de découverte, proposition commerciale.", _m35.M3_L3, 20),
        ],
        "quiz": ("Quiz — Trouver des clients", _m35.QUIZ_M3),
    },
    {
        "position": 4, "title": "Devis, contrat et facturation", "status": "published",
        "description": "Cadrer une mission, se protéger et se faire payer.",
        "lessons": [
            ("devis", "Le devis", "Périmètre, mentions, acompte.", _m35.M4_L1, 20),
            ("contrat", "Contrat et conditions générales", "Clauses essentielles, propriété intellectuelle.", _m35.M4_L2, 25),
            ("factures-relances", "Factures et relances", "Mentions obligatoires, délais, impayés.", _m35.M4_L3, 20),
        ],
        "quiz": ("Quiz — Devis, contrat et facturation", _m35.QUIZ_M4),
    },
    {
        "position": 5, "title": "Durer en freelance", "status": "published",
        "description": "Relation client, gestion, trésorerie et plan de lancement.",
        "lessons": [
            ("relation-client", "La relation client", "Communication, imprévus, fidélisation.", _m35.M5_L1, 20),
            ("gestion-tresorerie", "Gestion et trésorerie", "Déclarations, réserve, organisation.", _m35.M5_L2, 25),
            ("mini-projet", "Mini-projet : votre plan de lancement", "30 jours pour signer votre première mission.", _m35.M5_L3, 40),
        ],
        "quiz": ("Quiz — Durer en freelance", _m35.QUIZ_M5),
    },
]
